"""Neon line-art style kit (skia): colours, glowing strokes, text, icons and graph helpers.

Style: near-black background, thin glowing lines, Sora font, one accent colour per idea:
  GOLD  = money / buying power      CYAN = debt          RED/CORAL = inflation
  PINK  = prices                     PURPLE = history     GREEN = good / growth
"""
import math
from functools import lru_cache

import numpy as np
import skia

W, H = 1920, 1080
CX, CY = W / 2, H / 2

WHITE = (238, 240, 245)
GREY = (140, 145, 158)
DIM = (70, 74, 88)
FAINT = (38, 40, 50)
GOLD = (245, 196, 82)
ORANGE = (247, 150, 64)
RED = (255, 88, 88)
PINK = (240, 80, 160)
CYAN = (70, 210, 230)
BLUE = (92, 142, 255)
PURPLE = (160, 120, 245)
GREEN = (90, 225, 150)
BG = (4, 4, 7)

FONT_DIR = "/usr/share/fonts/opentype/sora/"
FONTS = {
    "light": FONT_DIR + "Sora-Light.otf",
    "regular": FONT_DIR + "Sora-Regular.otf",
    "semibold": FONT_DIR + "Sora-SemiBold.otf",
    "bold": FONT_DIR + "Sora-Bold.otf",
    "xbold": FONT_DIR + "Sora-ExtraBold.otf",
    "mono": "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf",
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "serifi": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
}


# ------------------------------------------------------------------ math / easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def lerp2(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def mixc(c1, c2, t):
    return tuple(int(lerp(c1[i], c2[i], clamp(t))) for i in range(3))


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in(t):
    t = clamp(t)
    return t ** 3


def ease_io(t):
    t = clamp(t)
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def back_out(t, s=1.7):
    t = clamp(t)
    t -= 1
    return t * t * ((s + 1) * t + s) + 1


def prog(t, start, dur):
    """0..1 progress of an animation that starts at `start` and lasts `dur`."""
    if dur <= 0:
        return 1.0 if t >= start else 0.0
    return clamp((t - start) / dur)


def fade(t, start, dur=0.4, end=None, out=0.35):
    """Fade in at start, optionally fade out ending at `end`."""
    a = prog(t, start, dur)
    if end is not None:
        a = min(a, clamp((end - t) / out))
    return smooth(a)


# ------------------------------------------------------------------ paints
def color(c, a=1.0):
    return skia.Color4f(c[0] / 255, c[1] / 255, c[2] / 255, clamp(a))


_blur_cache = {}


def blur(sigma):
    if sigma not in _blur_cache:
        _blur_cache[sigma] = skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma)
    return _blur_cache[sigma]


def stroke(c, w=3, a=1.0, glow=0.0, cap=True):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
    p.setColor4f(color(c, a))
    if cap:
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if glow:
        p.setMaskFilter(blur(glow))
    return p


def fillp(c, a=1.0, glow=0.0):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kFill_Style)
    p.setColor4f(color(c, a))
    if glow:
        p.setMaskFilter(blur(glow))
    return p


def draw_path(cv, path, c, w=3, a=1.0, glow=True, fill=None, fill_a=0.12):
    if a <= 0.003:
        return
    if fill is not None:
        cv.drawPath(path, fillp(fill, a * fill_a))
    if glow:
        cv.drawPath(path, stroke(c, w * 2.6, a * 0.42 * (glow if isinstance(glow, float) else 1.0), glow=7))
    cv.drawPath(path, stroke(c, w, a))


def line(cv, p0, p1, c, w=3, a=1.0, glow=True):
    path = skia.Path()
    path.moveTo(*p0)
    path.lineTo(*p1)
    draw_path(cv, path, c, w, a, glow)


def poly(pts, closed=False):
    path = skia.Path()
    if len(pts) == 0:
        return path
    path.moveTo(*pts[0])
    for p in pts[1:]:
        path.lineTo(*p)
    if closed:
        path.close()
    return path


def partial(pts, t):
    """First fraction t (by length) of a polyline."""
    t = clamp(t)
    if t >= 1 or len(pts) < 2:
        return list(pts)
    arr = np.asarray(pts, dtype=float)
    seg = np.hypot(*(arr[1:] - arr[:-1]).T)
    total = seg.sum()
    target = total * t
    cum = np.concatenate([[0], np.cumsum(seg)])
    k = int(np.searchsorted(cum, target, side="right")) - 1
    k = max(0, min(k, len(seg) - 1))
    f = (target - cum[k]) / seg[k] if seg[k] > 0 else 0
    out = [tuple(p) for p in arr[: k + 1]]
    out.append(tuple(arr[k] + (arr[k + 1] - arr[k]) * f))
    return out


def polyline(cv, pts, c, w=3, a=1.0, t=1.0, glow=True, closed=False, head=False):
    if a <= 0.003 or t <= 0:
        return None
    pp = partial(pts, t) if t < 1 else list(pts)
    draw_path(cv, poly(pp, closed and t >= 1), c, w, a, glow)
    if head and t < 1 and len(pp):
        dot(cv, pp[-1], 5, c, a)
    return pp[-1] if pp else None


def circle(cv, x, y, r, c, w=3, a=1.0, glow=True, fill=None, fill_a=0.12):
    path = skia.Path()
    path.addCircle(x, y, r)
    draw_path(cv, path, c, w, a, glow, fill, fill_a)


def arc(cv, x, y, r, a0, sweep, c, w=3, a=1.0, glow=True):
    """Angles in degrees, 0 = east, positive = clockwise (screen)."""
    path = skia.Path()
    path.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), a0, sweep)
    draw_path(cv, path, c, w, a, glow)


def rrect(cv, x, y, w_, h_, r, c, w=3, a=1.0, glow=True, fill=None, fill_a=0.10):
    path = skia.Path()
    path.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w_, h_), r, r))
    draw_path(cv, path, c, w, a, glow, fill, fill_a)


def rect_fill(cv, x, y, w_, h_, c, a=1.0, r=0, glow=0.0):
    if a <= 0.003 or w_ <= 0 or h_ <= 0:
        return
    if r:
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w_, h_), r, r), fillp(c, a, glow))
    else:
        cv.drawRect(skia.Rect.MakeXYWH(x, y, w_, h_), fillp(c, a, glow))


def dot(cv, p, r, c, a=1.0, glow=True):
    if a <= 0.003:
        return
    if glow:
        cv.drawCircle(p[0], p[1], r * 2.8, fillp(c, a * 0.35, glow=r * 1.6 + 2))
    cv.drawCircle(p[0], p[1], r, fillp(c, a))


def glow_blob(cv, x, y, r, c, a=0.3):
    if a <= 0.003:
        return
    sh = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [color(c, a), color(c, a * 0.35), color(c, 0)],
                                        [0.0, 0.4, 1.0])
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    cv.drawCircle(x, y, r, p)


def arrow(cv, p0, p1, c, w=3, a=1.0, t=1.0, head=16, glow=True):
    if t <= 0 or a <= 0.003:
        return
    q = lerp2(p0, p1, t)
    line(cv, p0, q, c, w, a, glow)
    ang = math.atan2(q[1] - p0[1], q[0] - p0[0])
    l1 = (q[0] - head * math.cos(ang - 0.45), q[1] - head * math.sin(ang - 0.45))
    l2 = (q[0] - head * math.cos(ang + 0.45), q[1] - head * math.sin(ang + 0.45))
    path = poly([l1, q, l2])
    draw_path(cv, path, c, w, a, glow)


def dashed(cv, p0, p1, c, w=2, a=1.0, dash=10, gap=8, t=1.0):
    if a <= 0.003 or t <= 0:
        return
    q = lerp2(p0, p1, t)
    L = math.hypot(q[0] - p0[0], q[1] - p0[1])
    if L < 1:
        return
    ux, uy = (q[0] - p0[0]) / L, (q[1] - p0[1]) / L
    s = 0
    path = skia.Path()
    while s < L:
        e = min(L, s + dash)
        path.moveTo(p0[0] + ux * s, p0[1] + uy * s)
        path.lineTo(p0[0] + ux * e, p0[1] + uy * e)
        s += dash + gap
    cv.drawPath(path, stroke(c, w, a))


def cross(cv, x, y, s, c=RED, w=4, a=1.0, t=1.0):
    """Big X drawn on (two strokes)."""
    if t <= 0:
        return
    t1, t2 = clamp(t * 2), clamp(t * 2 - 1)
    line(cv, (x - s, y - s), lerp2((x - s, y - s), (x + s, y + s), ease_out(t1)), c, w, a)
    if t2 > 0:
        line(cv, (x + s, y - s), lerp2((x + s, y - s), (x - s, y + s), ease_out(t2)), c, w, a)


def check(cv, x, y, s, c=GREEN, w=4, a=1.0, t=1.0):
    pts = [(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)]
    polyline(cv, pts, c, w, a, t=ease_out(t))


# ------------------------------------------------------------------ text
@lru_cache(maxsize=256)
def font(weight="regular", size=36):
    tf = skia.Typeface.MakeFromFile(FONTS[weight])
    f = skia.Font(tf, size)
    f.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
    f.setSubpixel(True)
    return f


FALLBACK = {"light": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "regular": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"}
_FB_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


@lru_cache(maxsize=256)
def fb_font(weight, size):
    tf = skia.Typeface.MakeFromFile(FALLBACK.get(weight, _FB_BOLD))
    f = skia.Font(tf, size * 0.92)
    f.setSubpixel(True)
    return f


@lru_cache(maxsize=4096)
def runs(s, weight, size):
    """Split text into runs: main font where it has the glyph, DejaVu fallback otherwise."""
    f = font(weight, size)
    out = []
    for ch in s:
        ok = ord(ch) < 128 or f.unicharToGlyph(ord(ch)) != 0
        ff = f if ok else fb_font(weight, size)
        if out and out[-1][1] is ff:
            out[-1][0] += ch
        else:
            out.append([ch, ff])
    return tuple((r, ff, ff.measureText(r)) for r, ff in out)


def text_w(s, size=36, weight="regular"):
    return sum(w_ for _, _, w_ in runs(s, weight, size))


def text(cv, s, x, y, size=36, c=WHITE, a=1.0, weight="regular", align="center", glow=0.0, chars=None):
    """Draw text; y is the baseline. chars = number of characters to show (typewriter)."""
    if a <= 0.003 or not s:
        return 0
    full_w = text_w(s, size, weight)
    if chars is not None:
        s = s[: max(0, int(chars))]
        if not s:
            return full_w
    if align == "center":
        x0 = x - full_w / 2
    elif align == "right":
        x0 = x - full_w
    else:
        x0 = x
    for r, ff, rw in runs(s, weight, size):
        if glow:
            cv.drawString(r, x0, y, ff, fillp(c, a * glow, glow=size * 0.22))
        cv.drawString(r, x0, y, ff, fillp(c, a))
        x0 += rw
    return full_w


def text_lines(cv, lines, x, y, size=36, c=WHITE, a=1.0, weight="regular", align="center", lh=1.35, glow=0.0):
    for i, s in enumerate(lines):
        text(cv, s, x, y + i * size * lh, size, c, a, weight, align, glow)


def wrap(s, size, weight, maxw):
    words = s.split(" ")
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, size, weight) > maxw and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def fmt_int(n):
    return f"{int(round(n)):,}"


def count_text(v0, v1, t, fmtf=fmt_int):
    return fmtf(lerp(v0, v1, ease_out(t)))


# ------------------------------------------------------------------ background
class Background:
    def __init__(self, seed=3, n=170):
        rng = np.random.default_rng(seed)
        self.x = rng.uniform(0, W, n)
        self.y = rng.uniform(0, H, n)
        self.r = rng.uniform(0.6, 2.0, n)
        self.vx = rng.uniform(-6, 6, n)
        self.vy = rng.uniform(-9, -2, n)
        self.ph = rng.uniform(0, 6.28, n)
        self.a = rng.uniform(0.15, 0.55, n)
        self.col = [rng.choice([0, 0, 0, 1, 2]) for _ in range(n)]
        # vignette image
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - CX) / (W * 0.62)) ** 2 + ((yy - CY) / (H * 0.62)) ** 2)
        v = np.clip((d - 0.55) / 0.75, 0, 1) ** 1.6 * 0.85
        img = np.zeros((H, W, 4), np.uint8)
        img[..., 3] = (v * 255).astype(np.uint8)
        self.vign = skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType)

    def draw(self, cv, t, a=1.0, waves=0.0):
        cv.clear(color(BG))
        cols = [(200, 205, 220), GOLD, CYAN]
        for i in range(len(self.x)):
            x = (self.x[i] + self.vx[i] * t) % W
            y = (self.y[i] + self.vy[i] * t) % H
            al = self.a[i] * (0.6 + 0.4 * math.sin(t * 0.8 + self.ph[i])) * a * 0.55
            cv.drawCircle(x, y, self.r[i], fillp(cols[self.col[i]], al))
        if waves > 0:
            for k in range(14):
                y0 = 40 + k * 78
                pts = [(x, y0 + 10 * math.sin(x / 210 + k * 1.3 + t * 0.15) + 6 * math.sin(x / 90 + k))
                       for x in range(-20, W + 40, 40)]
                cv.drawPath(poly(pts), stroke((150, 155, 170), 1.2, 0.07 * waves))

    def vignette(self, cv):
        cv.drawImage(self.vign, 0, 0)


# ------------------------------------------------------------------ icons (line art, centred at x,y)
def banknote(cv, x, y, w, c=GOLD, a=1.0, label="$100", t=1.0, glow=True, fill_a=0.06, label_size=None, sym=None):
    h = w * 0.46
    if t < 1:
        pts = [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2),
               (x - w / 2, y - h / 2)]
        polyline(cv, pts, c, 3, a, t=t, glow=glow)
        return
    rrect(cv, x - w / 2, y - h / 2, w, h, w * 0.03, c, 3, a, glow, fill=c, fill_a=fill_a)
    rrect(cv, x - w / 2 + w * 0.05, y - h / 2 + h * 0.1, w * 0.9, h * 0.8, w * 0.02, c, 1.5, a * 0.5, False)
    circle(cv, x, y, h * 0.27, c, 2, a * 0.8, glow)
    if label:
        ls = label_size or h * 0.2
        text(cv, label, x - w * 0.31, y - h * 0.18, ls, c, a, "semibold")
        text(cv, label, x + w * 0.31, y + h * 0.32, ls, c, a, "semibold")
    if sym is None:
        sym = label[0] if label and label[0] in "$\u00a3\u20ac" else "\u00a4"
    text(cv, sym, x, y + h * 0.1, h * 0.28, c, a, "bold")


def coin(cv, x, y, r, c=GOLD, a=1.0, glow=True, label=None):
    circle(cv, x, y, r, c, 2.5, a, glow, fill=c, fill_a=0.15)
    circle(cv, x, y, r * 0.72, c, 1.4, a * 0.6, False)
    if label:
        text(cv, label, x, y + r * 0.32, r * 0.85, c, a, "bold")


def coconut(cv, x, y, r, c=(170, 120, 70), a=1.0, glow=True):
    circle(cv, x, y, r, c, 2.5, a, glow, fill=c, fill_a=0.18)
    for k in range(3):
        ang = -math.pi / 2 + (k - 1) * 0.5
        cv.drawCircle(x + r * 0.35 * math.cos(ang), y - r * 0.15 + r * 0.35 * math.sin(ang) * 0.3, r * 0.1,
                      fillp(c, a))


def palm(cv, x, y, h, c=GREEN, a=1.0, sway=0.0):
    trunk = [(x + math.sin(k / 10 * 1.4) * h * 0.12, y - h * k / 10) for k in range(11)]
    polyline(cv, trunk, (170, 120, 70), 4, a)
    top = trunk[-1]
    for k in range(6):
        ang = -math.pi / 2 + (k - 2.5) * 0.55 + sway
        pts = []
        for j in range(9):
            s = j / 8
            px = top[0] + math.cos(ang) * h * 0.55 * s
            py = top[1] + math.sin(ang) * h * 0.55 * s + (s ** 2) * h * 0.28
            pts.append((px, py))
        polyline(cv, pts, c, 3, a)
    for k in range(3):
        coconut(cv, top[0] - 12 + k * 12, top[1] + 12 + (k % 2) * 6, 8, a=a, glow=False)


def island(cv, x, y, w, a=1.0, t=0.0):
    # sand mound + water lines
    pts = [(x - w / 2 + w * i / 30, y - math.sin(math.pi * i / 30) ** 0.8 * w * 0.09) for i in range(31)]
    polyline(cv, pts, GOLD, 3, a)
    for k in range(3):
        yy = y + 18 + k * 18
        ww = w * (0.75 + 0.18 * k)
        wpts = [(x - ww / 2 + ww * i / 40, yy + 4 * math.sin(i * 0.9 + t * 2 + k)) for i in range(41)]
        polyline(cv, wpts, CYAN, 2, a * (0.7 - k * 0.18), glow=False)


def mattress(cv, x, y, w, h, c=PURPLE, a=1.0, t=1.0):
    if t < 1:
        pts = [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2),
               (x - w / 2, y - h / 2)]
        polyline(cv, pts, c, 3, a, t=t)
        return
    rrect(cv, x - w / 2, y - h / 2, w, h, h * 0.35, c, 3, a, True, fill=c, fill_a=0.06)
    for k in range(1, 6):
        xx = x - w / 2 + w * k / 6
        circle(cv, xx, y, 3, c, 2, a * 0.7, False)
    line(cv, (x - w / 2 + 20, y + h / 2), (x - w / 2 + 20, y + h / 2 + 22), c, 3, a)
    line(cv, (x + w / 2 - 20, y + h / 2), (x + w / 2 - 20, y + h / 2 + 22), c, 3, a)


def figure(cv, x, y, s, c=WHITE, a=1.0, pose="stand", t=0.0, w=3):
    """Stick figure standing on (x, y) (feet). s = height."""
    head_r = s * 0.11
    hip = (x, y - s * 0.45)
    neck = (x, y - s * 0.78)
    head = (x, y - s * 0.78 - head_r * 1.15)
    sw = math.sin(t * 9) if pose == "run" else math.sin(t * 5) * 0.5 if pose == "walk" else 0
    if pose in ("run", "walk"):
        neck = (x + s * 0.05, neck[1])
        head = (x + s * 0.07, head[1])
        l1 = (x + s * 0.22 * sw, y)
        l2 = (x - s * 0.22 * sw, y)
        a1 = (neck[0] - s * 0.22 * sw, neck[1] + s * 0.25)
        a2 = (neck[0] + s * 0.22 * sw, neck[1] + s * 0.25)
    elif pose == "arms_up":
        l1, l2 = (x - s * 0.13, y), (x + s * 0.13, y)
        a1, a2 = (x - s * 0.2, neck[1] - s * 0.2), (x + s * 0.2, neck[1] - s * 0.2)
    elif pose == "shrug":
        l1, l2 = (x - s * 0.13, y), (x + s * 0.13, y)
        a1, a2 = (x - s * 0.26, neck[1] + s * 0.02), (x + s * 0.26, neck[1] + s * 0.02)
    elif pose == "sad":
        l1, l2 = (x - s * 0.1, y), (x + s * 0.1, y)
        a1, a2 = (x - s * 0.1, neck[1] + s * 0.32), (x + s * 0.1, neck[1] + s * 0.32)
        head = (x + s * 0.03, head[1] + s * 0.04)
    elif pose == "point":
        l1, l2 = (x - s * 0.13, y), (x + s * 0.13, y)
        a1, a2 = (x - s * 0.12, neck[1] + s * 0.3), (x + s * 0.3, neck[1] - s * 0.05)
    else:
        l1, l2 = (x - s * 0.13, y), (x + s * 0.13, y)
        a1, a2 = (x - s * 0.15, neck[1] + s * 0.3), (x + s * 0.15, neck[1] + s * 0.3)
    shoulder = (neck[0], neck[1] + s * 0.04)
    path = skia.Path()
    path.moveTo(*l1)
    path.lineTo(*hip)
    path.lineTo(*l2)
    path.moveTo(*hip)
    path.lineTo(*neck)
    path.moveTo(*a1)
    path.lineTo(*shoulder)
    path.lineTo(*a2)
    path.addCircle(head[0], head[1], head_r)
    draw_path(cv, path, c, w, a, True)
    return {"hand_r": a2, "hand_l": a1, "head": head}


def house(cv, x, y, s, c=CYAN, a=1.0, t=1.0):
    pts = [(x - s * 0.5, y), (x - s * 0.5, y - s * 0.55), (x, y - s * 0.95), (x + s * 0.5, y - s * 0.55),
           (x + s * 0.5, y), (x - s * 0.5, y)]
    polyline(cv, pts, c, 3, a, t=t)
    if t >= 1:
        rrect(cv, x - s * 0.1, y - s * 0.34, s * 0.2, s * 0.34, 3, c, 2.5, a, False)
        rrect(cv, x + s * 0.2, y - s * 0.45, s * 0.16, s * 0.14, 2, c, 2, a * 0.8, False)


def card(cv, x, y, s, c=CYAN, a=1.0):
    w_, h_ = s, s * 0.63
    rrect(cv, x - w_ / 2, y - h_ / 2, w_, h_, s * 0.07, c, 3, a, True, fill=c, fill_a=0.07)
    rect_fill(cv, x - w_ / 2, y - h_ * 0.22, w_, h_ * 0.13, c, a * 0.5)
    rrect(cv, x - w_ * 0.38, y + h_ * 0.02, w_ * 0.16, h_ * 0.18, 3, c, 2, a, False)
    line(cv, (x - w_ * 0.38, y + h_ * 0.33), (x + w_ * 0.05, y + h_ * 0.33), c, 2, a * 0.7, False)


def document(cv, x, y, s, c=CYAN, a=1.0, lines=5, sign=0.0, title=None):
    w_, h_ = s * 0.75, s
    rrect(cv, x - w_ / 2, y - h_ / 2, w_, h_, 6, c, 3, a, True, fill=c, fill_a=0.05)
    for k in range(lines):
        ll = w_ * (0.7 if k % 3 else 0.55)
        yy = y - h_ * 0.32 + k * h_ * 0.11
        line(cv, (x - w_ * 0.35, yy), (x - w_ * 0.35 + ll, yy), c, 2, a * 0.55, False)
    if title:
        text(cv, title, x, y - h_ * 0.38, s * 0.1, c, a, "semibold")
    if sign > 0:
        pts = [(x - w_ * 0.3 + w_ * 0.5 * i / 40,
                y + h_ * 0.33 - 10 * math.sin(i * 0.55) * math.exp(-i / 60) - (i % 9) * 0.4) for i in range(41)]
        polyline(cv, pts, WHITE, 2.5, a, t=sign)
        line(cv, (x - w_ * 0.35, y + h_ * 0.38), (x + w_ * 0.3, y + h_ * 0.38), c, 1.5, a * 0.6, False)


def envelope(cv, x, y, s, c=CYAN, a=1.0):
    w_, h_ = s, s * 0.62
    rrect(cv, x - w_ / 2, y - h_ / 2, w_, h_, 5, c, 3, a, True, fill=c, fill_a=0.05)
    polyline(cv, [(x - w_ / 2, y - h_ / 2), (x, y + h_ * 0.08), (x + w_ / 2, y - h_ / 2)], c, 2.5, a)


def bank(cv, x, y, s, c=CYAN, a=1.0):
    polyline(cv, [(x - s * 0.55, y - s * 0.55), (x, y - s * 0.85), (x + s * 0.55, y - s * 0.55),
                  (x - s * 0.55, y - s * 0.55)], c, 3, a)
    for k in range(4):
        xx = x - s * 0.36 + k * s * 0.24
        line(cv, (xx, y - s * 0.48), (xx, y - s * 0.08), c, 3, a)
    line(cv, (x - s * 0.6, y), (x + s * 0.6, y), c, 3, a)
    line(cv, (x - s * 0.5, y - s * 0.04), (x + s * 0.5, y - s * 0.04), c, 2, a * 0.6, False)


def mask(cv, x, y, s, c=GREY, a=1.0):
    """Burglar mask (eye band)."""
    rrect(cv, x - s * 0.5, y - s * 0.16, s, s * 0.32, s * 0.16, c, 3, a, True)
    circle(cv, x - s * 0.2, y, s * 0.08, c, 2.5, a, False)
    circle(cv, x + s * 0.2, y, s * 0.08, c, 2.5, a, False)


def bread(cv, x, y, s, c=ORANGE, a=1.0, t=1.0):
    pts = []
    for i in range(41):
        u = i / 40
        ang = math.pi + math.pi * u
        px = x + math.cos(ang) * s * 0.5
        py = y - s * 0.05 + math.sin(ang) * s * 0.28 - 0.04 * s * math.sin(u * math.pi * 3) ** 2
        pts.append((px, py))
    pts += [(x + s * 0.5, y + s * 0.18), (x - s * 0.5, y + s * 0.18), pts[0]]
    polyline(cv, pts, c, 3, a, t=t)
    if t >= 1:
        for k in range(3):
            xx = x - s * 0.22 + k * s * 0.22
            line(cv, (xx - s * 0.06, y - s * 0.18), (xx + s * 0.06, y - s * 0.28), c, 2.5, a * 0.8, False)


def wheelbarrow(cv, x, y, s, c=WHITE, a=1.0, notes=0.0, wheel_ang=0.0):
    tub = [(x - s * 0.5, y - s * 0.45), (x + s * 0.3, y - s * 0.45), (x + s * 0.15, y - s * 0.15),
           (x - s * 0.4, y - s * 0.15), (x - s * 0.5, y - s * 0.45)]
    polyline(cv, tub, c, 3, a)
    circle(cv, x - s * 0.15, y - s * 0.02, s * 0.13, c, 3, a)
    for k in range(4):
        an = wheel_ang + k * math.pi / 2
        line(cv, (x - s * 0.15, y - s * 0.02),
             (x - s * 0.15 + math.cos(an) * s * 0.12, y - s * 0.02 + math.sin(an) * s * 0.12), c, 1.5, a * 0.7,
             False)
    line(cv, (x + s * 0.3, y - s * 0.45), (x + s * 0.72, y - s * 0.62), c, 3, a)
    line(cv, (x + s * 0.1, y - s * 0.15), (x + s * 0.18, y + s * 0.02), c, 3, a)
    n = int(notes * 14)
    for k in range(n):
        row, col_ = divmod(k, 5)
        bx = x - s * 0.36 + col_ * s * 0.14 + (row % 2) * s * 0.06
        by = y - s * 0.5 - row * s * 0.09
        rrect(cv, bx - s * 0.07, by - s * 0.035, s * 0.14, s * 0.07, 2, GOLD, 2, a, False, fill=GOLD, fill_a=0.25)


def piggy(cv, x, y, s, c=PINK, a=1.0):
    path = skia.Path()
    path.addOval(skia.Rect.MakeLTRB(x - s * 0.5, y - s * 0.34, x + s * 0.42, y + s * 0.3))
    draw_path(cv, path, c, 3, a, True, fill=c, fill_a=0.07)
    rrect(cv, x + s * 0.38, y - s * 0.08, s * 0.14, s * 0.16, 4, c, 3, a, False)
    polyline(cv, [(x + s * 0.12, y - s * 0.3), (x + s * 0.22, y - s * 0.46), (x + s * 0.28, y - s * 0.26)], c, 3, a)
    for xx in (-0.3, 0.2):
        line(cv, (x + s * xx, y + s * 0.26), (x + s * xx, y + s * 0.42), c, 3, a)
    line(cv, (x - s * 0.12, y - s * 0.34), (x + s * 0.05, y - s * 0.34), c, 3, a)
    circle(cv, x + s * 0.24, y - s * 0.1, 3, c, 2, a, False)


def ruler(cv, x, y, length, c=GOLD, a=1.0, units=10, label_every=1, h=60, labels=True):
    rrect(cv, x, y - h / 2, length, h, 6, c, 3, a, True, fill=c, fill_a=0.06)
    for k in range(units * 4 + 1):
        xx = x + length * k / (units * 4)
        tl = h * (0.42 if k % 4 == 0 else 0.22 if k % 2 == 0 else 0.14)
        line(cv, (xx, y - h / 2), (xx, y - h / 2 + tl), c, 2, a * 0.85, False)
        if labels and k % 4 == 0 and (k // 4) % label_every == 0 and 0 < k < units * 4:
            text(cv, str(k // 4), xx, y + h * 0.32, h * 0.28, c, a * 0.9, "semibold")


def atom(cv, x, y, r, c=CYAN, a=1.0, t=0.0, decayed=0.0):
    cc = mixc(c, DIM, decayed)
    dot(cv, (x, y), r * 0.28, cc, a * (1 - decayed * 0.6))
    for k in range(2):
        path = skia.Path()
        path.addOval(skia.Rect.MakeLTRB(x - r, y - r * 0.38, x + r, y + r * 0.38))
        m = skia.Matrix.RotateDeg(k * 70 + t * 20, skia.Point(x, y))
        path.transform(m)
        cv.drawPath(path, stroke(cc, 1.5, a * 0.6 * (1 - decayed * 0.7)))


def gauge(cv, x, y, r, frac, c=RED, a=1.0, label=None, sub=None, ticks=10):
    """Half-circle dial. frac 0..1."""
    arc(cv, x, y, r, 180, 180, DIM, 3, a, False)
    arc(cv, x, y, r, 180, 180 * clamp(frac), c, 4, a)
    for k in range(ticks + 1):
        ang = math.pi + math.pi * k / ticks
        line(cv, (x + math.cos(ang) * r * 0.86, y + math.sin(ang) * r * 0.86),
             (x + math.cos(ang) * r * 0.96, y + math.sin(ang) * r * 0.96), GREY, 2, a * 0.7, False)
    ang = math.pi + math.pi * clamp(frac)
    line(cv, (x, y), (x + math.cos(ang) * r * 0.8, y + math.sin(ang) * r * 0.8), c, 3, a)
    dot(cv, (x, y), 6, c, a)
    if label:
        text(cv, label, x, y + r * 0.38, r * 0.3, c, a, "bold", glow=0.5)
    if sub:
        text(cv, sub, x, y + r * 0.62, r * 0.14, GREY, a)


def clock(cv, x, y, r, t_hands, c=WHITE, a=1.0):
    circle(cv, x, y, r, c, 3, a)
    for k in range(12):
        ang = k * math.pi / 6
        line(cv, (x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82),
             (x + math.cos(ang) * r * 0.92, y + math.sin(ang) * r * 0.92), c, 2, a * 0.6, False)
    ang = -math.pi / 2 + t_hands * 2 * math.pi
    line(cv, (x, y), (x + math.cos(ang) * r * 0.75, y + math.sin(ang) * r * 0.75), c, 2.5, a)
    ang2 = -math.pi / 2 + t_hands * 2 * math.pi / 12
    line(cv, (x, y), (x + math.cos(ang2) * r * 0.5, y + math.sin(ang2) * r * 0.5), c, 3.5, a)
    dot(cv, (x, y), 4, c, a, False)


def gear(cv, x, y, r, ang, c=GREY, a=1.0, teeth=12):
    pts = []
    for k in range(teeth * 4 + 1):
        u = k / (teeth * 4)
        th = ang + u * 2 * math.pi
        phase = k % 4
        rr = r if phase in (1, 2) else r * 0.8
        pts.append((x + math.cos(th) * rr, y + math.sin(th) * rr))
    polyline(cv, pts, c, 3, a)
    circle(cv, x, y, r * 0.25, c, 2.5, a, False)


def ratchet(cv, x, y, r, ang, c=GOLD, a=1.0, teeth=14):
    pts = []
    for k in range(teeth):
        th0 = ang + k * 2 * math.pi / teeth
        th1 = ang + (k + 1) * 2 * math.pi / teeth
        pts.append((x + math.cos(th0) * r * 0.78, y + math.sin(th0) * r * 0.78))
        pts.append((x + math.cos(th1) * r, y + math.sin(th1) * r))
        pts.append((x + math.cos(th1) * r * 0.78, y + math.sin(th1) * r * 0.78))
    pts.append(pts[0])
    polyline(cv, pts, c, 3, a)
    circle(cv, x, y, r * 0.2, c, 2.5, a, False)
    # pawl
    px, py = x + r * 1.05, y - r * 0.75
    polyline(cv, [(px + r * 0.35, py - r * 0.2), (px, py), (x + r * 0.86, y - r * 0.42)], WHITE, 3, a)
    dot(cv, (px + r * 0.35, py - r * 0.2), 5, WHITE, a, False)


def bell(cv, x, y, s, c=WHITE, a=1.0, swing=0.0):
    cv.save()
    cv.rotate(swing * 18, x, y - s * 0.45)
    pts = [(x - s * 0.42, y + s * 0.25)]
    for i in range(21):
        u = i / 20
        ang = math.pi - math.pi * u
        pts.append((x + math.cos(ang) * s * 0.3 * (1 + 0.15 * (1 - math.sin(ang))),
                    y - s * 0.12 - math.sin(ang) * s * 0.36 + (0.25 * s if i in (0, 20) else 0) * 0))
    pts.append((x + s * 0.42, y + s * 0.25))
    pts.append((x - s * 0.42, y + s * 0.25))
    polyline(cv, pts, c, 3, a)
    circle(cv, x, y + s * 0.35, s * 0.07, c, 3, a, False)
    cv.restore()


def oil_drop(cv, x, y, s, c=ORANGE, a=1.0):
    pts = []
    for i in range(41):
        u = i / 40 * 2 * math.pi
        rr = s * 0.32
        px = x + rr * math.sin(u)
        py = y + rr * 0.6 - rr * math.cos(u) * (1.0 if math.cos(u) < 0 else 1.6)
        pts.append((px * 1 if True else px, py))
    pts = [(x, y - s * 0.5)] + [(x + s * 0.32 * math.sin(th), y + s * 0.12 - s * 0.32 * math.cos(th)) for th in
                                np.linspace(0.75, 2 * math.pi - 0.75, 30)] + [(x, y - s * 0.5)]
    polyline(cv, pts, c, 3, a)


def wheat(cv, x, y, s, c=GOLD, a=1.0):
    line(cv, (x, y), (x, y - s), c, 3, a)
    for k in range(5):
        yy = y - s * 0.45 - k * s * 0.11
        for sgn in (-1, 1):
            path = skia.Path()
            path.addOval(skia.Rect.MakeXYWH(x + (0 if sgn > 0 else -s * 0.14), yy - s * 0.04, s * 0.14, s * 0.07))
            draw_path(cv, path, c, 2, a, False)


def printer(cv, x, y, s, c=WHITE, a=1.0, t=0.0):
    """Simple printing press: box, rollers, sheet coming out."""
    rrect(cv, x - s * 0.5, y - s * 0.4, s, s * 0.5, 8, c, 3, a, True, fill=c, fill_a=0.04)
    for k in range(2):
        circle(cv, x - s * 0.15 + k * s * 0.3, y - s * 0.15, s * 0.11, c, 2.5, a, False)
        an = t * 6 * (1 if k else -1)
        line(cv, (x - s * 0.15 + k * s * 0.3, y - s * 0.15),
             (x - s * 0.15 + k * s * 0.3 + math.cos(an) * s * 0.1, y - s * 0.15 + math.sin(an) * s * 0.1), c, 2,
             a * 0.7, False)
    line(cv, (x - s * 0.55, y + s * 0.1), (x + s * 0.55, y + s * 0.1), c, 3, a)


def magnifier(cv, x, y, s, c=WHITE, a=1.0):
    circle(cv, x, y, s * 0.3, c, 3, a)
    line(cv, (x + s * 0.21, y + s * 0.21), (x + s * 0.5, y + s * 0.5), c, 5, a)


def lock(cv, x, y, s, c=CYAN, a=1.0, open_=0.0):
    rrect(cv, x - s * 0.35, y - s * 0.1, s * 0.7, s * 0.55, 6, c, 3, a, True, fill=c, fill_a=0.06)
    pts = [(x - s * 0.22, y - s * 0.1)]
    for i in range(21):
        th = math.pi + math.pi * i / 20
        pts.append((x + math.cos(th) * s * 0.22, y - s * 0.3 + math.sin(th) * s * 0.22 - open_ * s * 0.15))
    pts.append((x + s * 0.22, y - s * 0.1 - open_ * s * 0.15))
    polyline(cv, pts, c, 3, a)


def door(cv, x, y, w_, h_, c=WHITE, a=1.0, open_=0.0, glow_c=None):
    rrect(cv, x - w_ / 2, y - h_, w_, h_, 4, c, 3, a, True)
    if glow_c is not None and open_ > 0:
        rect_fill(cv, x - w_ / 2 + 4, y - h_ + 4, (w_ - 8) * open_, h_ - 8, glow_c, a * 0.25 * open_)
    ww = w_ * (1 - open_ * 0.75)
    polyline(cv, [(x - w_ / 2, y - h_), (x - w_ / 2 + ww, y - h_ + open_ * 14), (x - w_ / 2 + ww, y - open_ * 14),
                  (x - w_ / 2, y)], c, 2.5, a, glow=False)
    dot(cv, (x - w_ / 2 + ww * 0.85, y - h_ * 0.5), 4, c, a, False)


def subscribe_button(cv, x, y, s, a=1.0, pressed=0.0):
    w_, h_ = s * 2.7, s * 0.62
    rrect(cv, x - w_ / 2, y - h_ / 2, w_, h_, h_ / 2, RED, 3, a, True, fill=RED, fill_a=0.1 + 0.7 * pressed)
    text(cv, "Subscribe" if pressed < 0.5 else "Subscribed", x, y + s * 0.11, s * 0.3,
         WHITE if pressed > 0.5 else RED, a, "semibold")


def cursor(cv, x, y, s, a=1.0):
    pts = [(x, y), (x, y + s), (x + s * 0.28, y + s * 0.74), (x + s * 0.5, y + s * 1.05),
           (x + s * 0.62, y + s * 0.98), (x + s * 0.4, y + s * 0.68), (x + s * 0.72, y + s * 0.68), (x, y)]
    polyline(cv, pts, WHITE, 2, a, closed=True)


def chip(cv, label, x, y, c, a=1.0, size=26, pad=18):
    w_ = text_w(label, size, "semibold") + pad * 2
    rrect(cv, x - w_ / 2, y - size * 0.95, w_, size * 1.5, size * 0.75, c, 2, a, True, fill=c, fill_a=0.08)
    text(cv, label, x, y + size * 0.05, size, c, a, "semibold")
    return w_


# ------------------------------------------------------------------ graphs
class Axes:
    def __init__(self, x0, y0, w_, h_, xr, yr, logy=False):
        self.x0, self.y0, self.w, self.h = x0, y0, w_, h_  # y0 = bottom
        self.xr, self.yr, self.logy = xr, yr, logy

    def X(self, v):
        return self.x0 + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, v):
        if self.logy:
            v = math.log10(max(v, 1e-12))
            lo, hi = math.log10(self.yr[0]), math.log10(self.yr[1])
        else:
            lo, hi = self.yr
        return self.y0 - (v - lo) / (hi - lo) * self.h

    def P(self, x, y):
        return (self.X(x), self.Y(y))

    def draw(self, cv, a=1.0, t=1.0, xlabel=None, ylabel=None, xticks=(), yticks=(), c=GREY, tick_size=22,
             arrows=True, grid=False):
        tt = ease_out(t)
        x1 = self.x0 + self.w * tt
        y1 = self.y0 - self.h * tt
        if arrows:
            arrow(cv, (self.x0, self.y0), (self.x0 + self.w + 30, self.y0), c, 2.5, a, t=tt, head=12)
            arrow(cv, (self.x0, self.y0), (self.x0, self.y0 - self.h - 30), c, 2.5, a, t=tt, head=12)
        else:
            line(cv, (self.x0, self.y0), (x1, self.y0), c, 2.5, a)
            line(cv, (self.x0, self.y0), (self.x0, y1), c, 2.5, a)
        ta = a * smooth(prog(t, 0.6, 0.4)) if t < 1 else a
        for v, lab in xticks:
            xx = self.X(v)
            line(cv, (xx, self.y0), (xx, self.y0 + 8), c, 2, ta, False)
            text(cv, lab, xx, self.y0 + 36, tick_size, c, ta)
            if grid:
                cv.drawLine(xx, self.y0, xx, self.y0 - self.h, stroke(FAINT, 1, ta))
        for v, lab in yticks:
            yy = self.Y(v)
            line(cv, (self.x0 - 8, yy), (self.x0, yy), c, 2, ta, False)
            text(cv, lab, self.x0 - 16, yy + tick_size * 0.35, tick_size, c, ta, align="right")
            if grid:
                cv.drawLine(self.x0, yy, self.x0 + self.w, yy, stroke(FAINT, 1, ta))
        if xlabel:
            text(cv, xlabel, self.x0 + self.w + 48, self.y0 + 8, tick_size + 2, c, ta, align="left")
        if ylabel:
            text(cv, ylabel, self.x0, self.y0 - self.h - 48, tick_size + 2, c, ta, align="center")

    def curve(self, cv, xs, ys, c, w=3.5, a=1.0, t=1.0, head=True):
        pts = [self.P(x, y) for x, y in zip(xs, ys)]
        return polyline(cv, pts, c, w, a, t=t, head=head)


def bar(cv, x, y_bottom, w_, h_, c, a=1.0, t=1.0, label=None, value=None, size=24, fill_a=0.25):
    hh = h_ * ease_out(t)
    if hh <= 0.5:
        return
    rect_fill(cv, x - w_ / 2, y_bottom - hh, w_, hh, c, a * fill_a)
    path = poly([(x - w_ / 2, y_bottom), (x - w_ / 2, y_bottom - hh), (x + w_ / 2, y_bottom - hh),
                 (x + w_ / 2, y_bottom)])
    draw_path(cv, path, c, 2.5, a, True)
    if value:
        text(cv, value, x, y_bottom - hh - 16, size, c, a * smooth(prog(t, 0.5, 0.5)), "semibold")
    if label:
        text(cv, label, x, y_bottom + size + 12, size * 0.9, GREY, a)


def hbar(cv, x, y, length, c, a=1.0, w=6, label=None, value=None, size=24, label_w=150):
    """Reference-style horizontal meter: label  ———————  value"""
    if label:
        text(cv, label, x - 20, y + size * 0.35, size, c, a, align="right")
    line(cv, (x, y), (x + 420, y), FAINT, 2, a, False)
    if length > 1:
        line(cv, (x, y), (x + length, y), c, w, a)
    else:
        dot(cv, (x, y), 3, c, a, False)
    if value:
        text(cv, value, x + 450, y + size * 0.35, size, WHITE, a, align="left")
