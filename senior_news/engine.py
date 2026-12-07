"""Whiteboard engine: hand-drawn marker sketches revealed stroke by stroke, with a hand + pen.

Every Element = an RGBA layer + an "order map" (when each pixel appears, 0..1) + a pen path.
At progress p the element shows pixels with order <= p, and the pen tip sits on path(p).
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FONTS = os.path.join(ASSETS, "fonts")

INK = (28, 28, 30)
COL = {
    "B": (38, 96, 205),
    "R": (214, 44, 40),
    "G": (34, 156, 78),
    "Y": (250, 204, 36),
    "K": INK,
    "O": (240, 130, 30),
    "LB": (120, 170, 235),
}
PAPER = (253, 253, 251)


def font(name, size):
    path = {
        "hand": "Kalam-Bold.ttf",
        "marker": "PermanentMarker-Regular.ttf",
        "anton": "Anton-Regular.ttf",
        "bebas": "BebasNeue-Regular.ttf",
        "patrick": "PatrickHand-Regular.ttf",
        "gochi": "GochiHand-Regular.ttf",
    }[name]
    return ImageFont.truetype(os.path.join(FONTS, path), size)


RNG = np.random.default_rng(7)

# ----------------------------------------------------------------- textures
_tex_cache = {}


def paper_grain(w, h, seed=0):
    key = (w, h, seed)
    if key not in _tex_cache:
        r = np.random.default_rng(seed)
        n = r.random((h // 4 + 2, w // 4 + 2)).astype(np.float32)
        im = Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        _tex_cache[key] = np.asarray(im, np.float32) / 255.0
    return _tex_cache[key]


# ----------------------------------------------------------------- geometry helpers
def wobble(p0, p1, amp=2.2, seed=None, overshoot=6):
    """Hand-drawn line from p0 to p1: low-frequency wobble + slight overshoot."""
    r = np.random.default_rng(seed) if seed is not None else RNG
    x0, y0 = p0
    x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0) + 1e-6
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    ov0, ov1 = r.uniform(0, overshoot), r.uniform(0, overshoot)
    n = max(6, int(L / 14))
    ts = np.linspace(0, 1, n)
    ph = r.uniform(0, 6.28, 2)
    off = amp * (np.sin(ts * math.pi * 1.3 + ph[0]) * 0.7 + np.sin(ts * math.pi * 3.1 + ph[1]) * 0.3)
    off *= np.sin(ts * math.pi) * 0.9 + 0.1
    pts = []
    for t, o in zip(ts, off):
        d = -ov0 + t * (L + ov0 + ov1)
        pts.append((x0 + ux * d + nx * o, y0 + uy * d + ny * o))
    return pts


def rect_strokes(x, y, w, h, amp=2.0, seed=None):
    return [wobble((x, y), (x + w, y), amp, seed), wobble((x + w, y), (x + w, y + h), amp, None if seed is None else seed + 1),
            wobble((x + w, y + h), (x, y + h), amp, None if seed is None else seed + 2),
            wobble((x, y + h), (x, y), amp, None if seed is None else seed + 3)]


def ellipse_pts(cx, cy, rx, ry, a0=0.0, a1=2 * math.pi, n=None, jitter=1.5, close_over=0.25):
    n = n or max(24, int((rx + ry) * abs(a1 - a0) / 10))
    a1 = a1 + (close_over if abs(a1 - a0 - 2 * math.pi) < 1e-3 else 0)
    ts = np.linspace(a0, a1, n)
    r = RNG.uniform(-jitter, jitter)
    return [(cx + (rx + r * math.sin(3 * t)) * math.cos(t), cy + (ry + r * math.cos(2 * t)) * math.sin(t)) for t in ts]


def bezier(p0, p1, p2, n=40, p3=None):
    pts = []
    for t in np.linspace(0, 1, n):
        if p3 is None:
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
        else:
            x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0]
            y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1]
        pts.append((x, y))
    return pts


def plen(pts):
    return sum(math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)) + 1e-6


# ----------------------------------------------------------------- Sketch -> Element
SS = 2  # supersampling for strokes


class Sketch:
    """Collects ops in drawing order. Coordinates are board pixels (1920x1080)."""

    def __init__(self):
        self.ops = []  # (kind, data)

    def stroke(self, pts, width=6, color=INK):
        self.ops.append(("stroke", dict(pts=pts, width=width, color=color)))
        return self

    def strokes(self, list_of_pts, width=6, color=INK):
        for p in list_of_pts:
            self.stroke(p, width, color)
        return self

    def fill(self, poly, color, alpha=0.88, direction=(1, 0.35), shade=True):
        self.ops.append(("fill", dict(poly=poly, color=color, alpha=alpha, dir=direction, shade=shade)))
        return self

    def fill_ellipse(self, cx, cy, rx, ry, color, alpha=0.88):
        poly = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)]
        return self.fill(poly, color, alpha)

    def text(self, s, x, y, size=70, color=INK, fname="hand", anchor="la", stroke_w=0):
        self.ops.append(("text", dict(s=s, x=x, y=y, size=size, color=color, fname=fname, anchor=anchor, sw=stroke_w)))
        return self

    def image(self, im, x, y):
        self.ops.append(("image", dict(im=im, x=x, y=y)))
        return self

    def rect(self, x, y, w, h, width=6, color=INK, fillc=None, alpha=0.9):
        for s in rect_strokes(x, y, w, h):
            self.stroke(s, width, color)
        if fillc is not None:
            self.fill([(x + 3, y + 3), (x + w - 3, y + 3), (x + w - 3, y + h - 3), (x + 3, y + h - 3)], fillc, alpha)
        return self

    def build(self, **kw):
        return Element.from_sketch(self, **kw)


def text_size(s, size, fname="hand"):
    f = font(fname, size)
    b = f.getbbox(s)
    return b[2] - b[0], b[3] - b[1]


def fit_size(s, size, maxw, fname="hand"):
    while size > 18 and text_size(s, size, fname)[0] > maxw:
        size -= 2
    return size


class Element:
    """Raster layer + order map + pen path, located at (x0, y0) on the board."""

    def __init__(self, rgba, order, x0, y0, path, weight=1.0, mode="draw", hand=True):
        self.rgba = rgba  # float32 (h,w,4), straight alpha 0..1
        self.order = order  # float32 (h,w) 0..1, >1 for empty
        self.x0, self.y0 = x0, y0
        self.path = path  # list of (p, x, y) samples, p in 0..1
        self.weight = weight
        self.mode = mode  # draw | wipe | pop | fade | slide
        self.hand = hand
        self.t0 = self.t1 = 0.0

    @property
    def h(self):
        return self.rgba.shape[0]

    @property
    def w(self):
        return self.rgba.shape[1]

    def pen_at(self, p):
        if not self.path:
            return None
        ps = self.path
        if p <= ps[0][0]:
            return ps[0][1], ps[0][2]
        lo, hi = 0, len(ps) - 1
        while hi - lo > 1:
            m = (lo + hi) // 2
            if ps[m][0] <= p:
                lo = m
            else:
                hi = m
        a, b = ps[lo], ps[hi]
        f = 0 if b[0] == a[0] else (p - a[0]) / (b[0] - a[0])
        return a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f

    # ------------------------------------------------------------- build
    @staticmethod
    def from_sketch(sk, pad=30, weight=None, mode="draw", hand=True, speed=1.0):
        # bbox of everything
        xs, ys = [], []
        for kind, d in sk.ops:
            if kind == "stroke":
                xs += [p[0] for p in d["pts"]]
                ys += [p[1] for p in d["pts"]]
            elif kind == "fill":
                xs += [p[0] for p in d["poly"]]
                ys += [p[1] for p in d["poly"]]
            elif kind == "text":
                f = font(d["fname"], d["size"])
                bb = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((d["x"], d["y"]), d["s"], font=f, anchor=d["anchor"])
                xs += [bb[0], bb[2]]
                ys += [bb[1], bb[3]]
                d["bb"] = bb
            elif kind == "image":
                xs += [d["x"], d["x"] + d["im"].width]
                ys += [d["y"], d["y"] + d["im"].height]
        x0 = int(math.floor(min(xs))) - pad
        y0 = int(math.floor(min(ys))) - pad
        x1 = int(math.ceil(max(xs))) + pad
        y1 = int(math.ceil(max(ys))) + pad
        w, h = x1 - x0, y1 - y0

        # cost (time share) of each op
        costs = []
        for kind, d in sk.ops:
            if kind == "stroke":
                costs.append(plen(d["pts"]) / 900.0 + 0.04)
            elif kind == "fill":
                pxs = [p[0] for p in d["poly"]]
                pys = [p[1] for p in d["poly"]]
                area = (max(pxs) - min(pxs)) * (max(pys) - min(pys))
                costs.append(0.12 + area / 260000.0)
            elif kind == "text":
                bb = d["bb"]
                costs.append(0.10 + (bb[2] - bb[0]) / 700.0 * (d["size"] / 90.0) ** 0.3)
            else:
                costs.append(0.3)
        total = sum(costs)
        starts = np.cumsum([0] + costs[:-1]) / total
        spans = np.array(costs) / total

        rgb = np.zeros((h, w, 3), np.float32)
        rgb[:] = 1.0
        alpha = np.zeros((h, w), np.float32)
        order = np.full((h, w), 9.0, np.float32)
        path = []

        def comp(layer_rgb, layer_a, layer_order):
            nonlocal rgb, alpha
            a = layer_a[..., None]
            rgb = rgb * (1 - a) + layer_rgb * a  # paint over
            alpha = alpha + layer_a * (1 - alpha)
            m = layer_a > 0.02
            order[m] = np.minimum(order[m], layer_order[m])

        grain = paper_grain(W + 400, H + 400, seed=3)

        for (kind, d), st, sp in zip(sk.ops, starts, spans):
            if kind == "stroke":
                pts = [((px - x0) * SS, (py - y0) * SS) for px, py in d["pts"]]
                L = plen(pts)
                A = Image.new("L", (w * SS, h * SS), 0)
                O = Image.new("F", (w * SS, h * SS), 9.0)
                da, do = ImageDraw.Draw(A), ImageDraw.Draw(O)
                lw = int(d["width"] * SS)
                da.line(pts, fill=255, width=lw, joint="curve")
                r = lw / 2
                for p in (pts[0], pts[-1]):
                    da.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=255)
                # order: draw segments from last to first so earliest value wins
                cum = [0.0]
                for i in range(len(pts) - 1):
                    cum.append(cum[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
                for i in range(len(pts) - 2, -1, -1):
                    v = st + sp * (cum[i] / L)
                    do.line([pts[i], pts[i + 1]], fill=float(v), width=lw + 2)
                    do.ellipse([pts[i][0] - r - 1, pts[i][1] - r - 1, pts[i][0] + r + 1, pts[i][1] + r + 1], fill=float(v))
                a = np.asarray(A.resize((w, h), Image.LANCZOS), np.float32) / 255.0
                o = np.asarray(O, np.float32).reshape(h, SS, w, SS).min(axis=(1, 3))
                col = np.array(d["color"], np.float32) / 255.0
                lay = np.empty((h, w, 3), np.float32)
                lay[:] = col
                comp(lay, a * 0.97, o)
                for i in range(0, len(pts), max(1, len(pts) // 40)):
                    path.append((st + sp * cum[i] / L, pts[i][0] / SS + x0, pts[i][1] / SS + y0))
                path.append((st + sp, pts[-1][0] / SS + x0, pts[-1][1] / SS + y0))
            elif kind == "fill":
                poly = [(px - x0, py - y0) for px, py in d["poly"]]
                M = Image.new("L", (w, h), 0)
                ImageDraw.Draw(M).polygon(poly, fill=255)
                m = np.asarray(M.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255.0
                # watercolor-marker texture: grain + diagonal streaks + darker rim
                g = grain[y0 + 200:y0 + 200 + h, x0 + 200:x0 + 200 + w] if (y0 + 200 >= 0 and x0 + 200 >= 0) else np.full((h, w), 0.5, np.float32)
                if g.shape != (h, w):
                    g = np.full((h, w), 0.5, np.float32)
                yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
                streak = 0.5 + 0.5 * np.sin((xx * 0.9 + yy * 0.45) / 7.0 + g * 3.0)
                rim = np.clip(m - np.asarray(M.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255.0, 0, 1) * 2.2
                col = np.array(d["color"], np.float32) / 255.0
                shade = (0.90 + 0.10 * g[..., None] - 0.06 * streak[..., None] - 0.18 * rim[..., None]) if d["shade"] else 1.0
                lay = np.clip(col[None, None, :] * shade + (1 - col) * 0.10 * (1 - streak[..., None]) * g[..., None], 0, 1)
                a = m * d["alpha"] * (0.86 + 0.14 * g)
                # coloring order: diagonal sweep across the polygon bbox
                pxs = [p[0] for p in poly]
                pys = [p[1] for p in poly]
                bx0, bx1, by0, by1 = min(pxs), max(pxs), min(pys), max(pys)
                dx, dy = d["dir"]
                proj = (xx - bx0) * dx + (yy - by0) * dy
                pmax = (bx1 - bx0) * abs(dx) + (by1 - by0) * abs(dy) + 1e-3
                o = st + sp * np.clip(proj / pmax, 0, 1)
                comp(lay.astype(np.float32), a.astype(np.float32), o.astype(np.float32))
                # pen zig-zag path for coloring
                n = 14
                for i in range(n + 1):
                    f = i / n
                    px = bx0 + (bx1 - bx0) * f
                    py = by0 + (by1 - by0) * (0.25 if i % 2 == 0 else 0.75)
                    path.append((st + sp * f, px + x0, py + y0))
            elif kind == "text":
                f = font(d["fname"], d["size"])
                M = Image.new("L", (w, h), 0)
                dr = ImageDraw.Draw(M)
                dr.text((d["x"] - x0, d["y"] - y0), d["s"], font=f, fill=255, anchor=d["anchor"],
                        stroke_width=d["sw"], stroke_fill=255)
                a = np.asarray(M, np.float32) / 255.0
                bb = d["bb"]
                tx0, tx1 = bb[0] - x0, bb[2] - x0
                xx = np.arange(w, dtype=np.float32)[None, :].repeat(h, 0)
                o = st + sp * np.clip((xx - tx0) / max(1, tx1 - tx0), 0, 1)
                col = np.array(d["color"], np.float32) / 255.0
                lay = np.empty((h, w, 3), np.float32)
                lay[:] = col
                comp(lay, a, o.astype(np.float32))
                n = max(8, int((tx1 - tx0) / 18))
                ymid = (bb[1] + bb[3]) / 2
                hh = (bb[3] - bb[1]) * 0.32
                for i in range(n + 1):
                    fr = i / n
                    path.append((st + sp * fr, bb[0] + (bb[2] - bb[0]) * fr, ymid + hh * math.sin(i * 2.4)))
            elif kind == "image":
                im = d["im"].convert("RGBA")
                arr = np.asarray(im, np.float32) / 255.0
                ix, iy = int(d["x"] - x0), int(d["y"] - y0)
                lay = np.ones((h, w, 3), np.float32)
                la = np.zeros((h, w), np.float32)
                lay[iy:iy + im.height, ix:ix + im.width] = arr[..., :3]
                la[iy:iy + im.height, ix:ix + im.width] = arr[..., 3]
                xx = np.arange(w, dtype=np.float32)[None, :].repeat(h, 0)
                o = st + sp * np.clip((xx - ix) / max(1, im.width), 0, 1)
                comp(lay, la, o.astype(np.float32))
                for i in range(9):
                    fr = i / 8
                    path.append((st + sp * fr, d["x"] + im.width * fr, d["y"] + im.height * (0.3 + 0.4 * (i % 2))))

        path.sort(key=lambda t: t[0])
        rgba = np.dstack([rgb, alpha]).astype(np.float32)
        wt = weight if weight is not None else total * speed
        return Element(rgba, order, x0, y0, path, wt, mode, hand)


# ----------------------------------------------------------------- hand
class Hand:
    def __init__(self, path, tip):
        im = Image.open(path).convert("RGBA")
        self.im = np.asarray(im, np.float32) / 255.0
        self.tip = tip  # pixel of pen tip in hand image
        sh = Image.fromarray((self.im[..., 3] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))
        self.shadow = np.asarray(sh, np.float32) / 255.0 * 0.22

    def draw(self, frame, x, y):
        """frame float32 HxWx3. Place tip at (x,y)."""
        hx, hy = int(round(x - self.tip[0])), int(round(y - self.tip[1]))
        # shadow offset down-right
        blit_alpha(frame, None, self.shadow, hx + 22, hy + 30, color=(0.0, 0.0, 0.0))
        blit_alpha(frame, self.im[..., :3], self.im[..., 3], hx, hy)


def blit_alpha(frame, rgb, a, x, y, color=None):
    fh, fw = frame.shape[:2]
    h, w = a.shape
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(fw, x + w), min(fh, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    sa = a[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    if rgb is None:
        src = np.array(color, np.float32)[None, None, :]
    else:
        src = rgb[y0 - y:y1 - y, x0 - x:x1 - x]
    reg = frame[y0:y1, x0:x1]
    reg *= (1 - sa)
    reg += src * sa


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def ease_out_back(t, s=1.4):
    t = min(1.0, max(0.0, t)) - 1
    return t * t * ((s + 1) * t + s) + 1
