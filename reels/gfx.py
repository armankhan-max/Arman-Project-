"""Minimal dark 'glowing math' renderer (cairo + matplotlib mathtext).

Look matched to the reference reel: near-black background with faint dot grid
and dust, white Computer-Modern math, thin glowing circles that draw on with a
leading dot, soft radial glows, dashed connectors, spaced-caps captions.
"""
import io
import math
import random
from functools import lru_cache

import cairo
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageFilter

W, H, FPS = 1920, 1080, 30
CX, CY = W / 2, H / 2
matplotlib.rcParams["mathtext.fontset"] = "cm"

# ------------------------------------------------------------------ easing

def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ramp(t, a, b):
    """0 before a, 1 after b, smooth in between."""
    if b <= a:
        return 1.0 if t >= a else 0.0
    return smooth((t - a) / (b - a))


def window(t, a, b, fin=0.6, fout=0.6):
    """fade in at a, fade out ending at b."""
    return ramp(t, a, a + fin) * (1 - ramp(t, b - fout, b))


def lerp(a, b, s):
    return a + (b - a) * s


def lerp2(p, q, s):
    return (lerp(p[0], q[0], s), lerp(p[1], q[1], s))


def pulse(t, at, dur=0.6):
    """quick bump 0->1->0 starting at `at`."""
    x = (t - at) / dur
    if x < 0 or x > 1:
        return 0.0
    return math.sin(math.pi * x) * (1 - x) ** 0.5

# ------------------------------------------------------------------ textures

def _to_surface(img):
    """PIL RGBA -> premultiplied cairo ImageSurface."""
    arr = np.asarray(img.convert("RGBA")).astype(np.float32)
    a = arr[..., 3:4] / 255.0
    rgb = arr[..., :3] * a
    bgra = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], arr[..., 3]]).astype(np.uint8)
    h, w = bgra.shape[:2]
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8)
    buf[:, :w] = bgra
    surf = cairo.ImageSurface.create_for_data(memoryview(buf).cast("B"), cairo.FORMAT_ARGB32, w, h, stride)
    _KEEP.append(buf)
    return surf


_KEEP = []
BASE = 120  # math rendered at this font size (px per em ~ BASE*1.39)


@lru_cache(maxsize=None)
def tex(s):
    """Render math string to (surface, glow_surface, w, h, pil_alpha) at BASE size."""
    fig = plt.figure(figsize=(0.01, 0.01), dpi=100)
    fig.text(0, 0, s, fontsize=BASE, color="white")
    buf = io.BytesIO()
    fig.savefig(buf, dpi=100, transparent=True, bbox_inches="tight", pad_inches=0.35)
    plt.close(fig)
    buf.seek(0)
    img = Image.open(buf).convert("RGBA")
    # pure white glyphs, alpha from coverage
    a = img.split()[3]
    white = Image.new("RGBA", img.size, (255, 255, 255, 0))
    white.putalpha(a)
    glow = Image.new("RGBA", img.size, (255, 255, 255, 0))
    glow.putalpha(a.filter(ImageFilter.GaussianBlur(14)))
    return _to_surface(white), _to_surface(glow), img.size[0], img.size[1], np.asarray(a)


def tex_points(s, n=500, seed=1):
    """Random points sampled on the glyph ink (for dissolve effects), centered, BASE units."""
    _, _, w, h, a = tex(s)
    ys, xs = np.nonzero(a > 128)
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(xs), size=min(n, len(xs)), replace=False)
    return np.stack([xs[idx] - w / 2, ys[idx] - h / 2], 1)


def draw_tex(ctx, s, x, y, size, alpha=1.0, glow=0.0, angle=0.0):
    """Draw math centered at (x,y). size = rendered font px."""
    if alpha <= 0.003:
        return
    surf, gsurf, w, h, _ = tex(s)
    k = size / BASE
    ctx.save()
    ctx.translate(x, y)
    if angle:
        ctx.rotate(angle)
    ctx.scale(k, k)
    ctx.translate(-w / 2, -h / 2)
    if glow > 0:
        ctx.set_source_surface(gsurf, 0, 0)
        ctx.paint_with_alpha(clamp(alpha * glow))
        ctx.set_source_surface(gsurf, 0, 0)
        ctx.paint_with_alpha(clamp(alpha * glow * 0.6))
    ctx.set_source_surface(surf, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(clamp(alpha))
    ctx.restore()


def tex_size(s, size):
    _, _, w, h, _ = tex(s)
    k = size / BASE
    return w * k, h * k

# ------------------------------------------------------------------ primitives

def glow_spot(ctx, x, y, r, alpha):
    if alpha <= 0.003:
        return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.11 * alpha)
    g.add_color_stop_rgba(0.45, 1, 1, 1, 0.05 * alpha)
    g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


def ring(ctx, x, y, r, alpha=1.0, width=3.0, progress=1.0, start=-math.pi / 2,
         glow=0.6, head=True, top_dot=True, gaps=None, gap_spread=0.0):
    """Thin circle. progress<1 draws a partial arc with a leading dot (like the ref)."""
    if alpha <= 0.003 or r <= 1:
        return
    # inner soft fill
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r * 1.05)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.035 * alpha)
    g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    segs = []
    end = start + 2 * math.pi * clamp(progress)
    if gaps:  # broken ring: n pieces that drift apart
        n = gaps
        for i in range(n):
            a0 = start + 2 * math.pi * i / n + 0.12 * gap_spread
            a1 = start + 2 * math.pi * (i + 1) / n - 0.12 * gap_spread
            off = gap_spread * 18
            mid = (a0 + a1) / 2
            segs.append((x + off * math.cos(mid), y + off * math.sin(mid), a0, a1))
    else:
        segs.append((x, y, start, end))
    for (sx, sy, a0, a1) in segs:
        if a1 - a0 < 1e-3:
            continue
        for wmul, amul in ((5.5, 0.05 * glow), (3.0, 0.09 * glow), (1.0, 0.85)):
            ctx.set_source_rgba(1, 1, 1, alpha * amul)
            ctx.set_line_width(width * wmul)
            ctx.new_path()
            ctx.arc(sx, sy, r, a0, a1)
            ctx.stroke()
    if top_dot and progress > 0.02 and not gaps:
        dot(ctx, x + r * math.cos(start), y + r * math.sin(start), width * 1.5, alpha)
    if head and 0.02 < progress < 0.999 and not gaps:
        dot(ctx, x + r * math.cos(end), y + r * math.sin(end), width * 2.0, alpha, glow=True)


def dot(ctx, x, y, r, alpha=1.0, glow=False):
    if glow:
        glow_spot(ctx, x, y, r * 8, alpha * 1.5)
    ctx.set_source_rgba(1, 1, 1, alpha)
    ctx.new_path()
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


def dashed(ctx, p, q, alpha=0.5, progress=1.0, width=1.6, dash=(7, 9), offset=0.0):
    if alpha <= 0.003 or progress <= 0:
        return
    x = lerp(p[0], q[0], clamp(progress))
    y = lerp(p[1], q[1], clamp(progress))
    ctx.set_source_rgba(1, 1, 1, alpha)
    ctx.set_line_width(width)
    ctx.set_dash(list(dash), offset)
    ctx.new_path()
    ctx.move_to(*p)
    ctx.line_to(x, y)
    ctx.stroke()
    ctx.set_dash([])


def line(ctx, p, q, alpha=1.0, width=2.0):
    if alpha <= 0.003:
        return
    ctx.set_source_rgba(1, 1, 1, alpha)
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.new_path()
    ctx.move_to(*p)
    ctx.line_to(*q)
    ctx.stroke()


def arrow(ctx, p, q, alpha=1.0, width=3.0, head=16, glow=0.0):
    if alpha <= 0.003:
        return
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    if L < 1:
        dot(ctx, p[0], p[1], width, alpha)
        return
    ux, uy = dx / L, dy / L
    hl = min(head, L * 0.6)
    base = (q[0] - ux * hl * 0.85, q[1] - uy * hl * 0.85)
    if glow > 0:
        for wmul, amul in ((6, 0.05), (3, 0.1)):
            line(ctx, p, base, alpha * amul * glow, width * wmul)
        glow_spot(ctx, q[0], q[1], 60, alpha * glow)
    line(ctx, p, base, alpha, width)
    ctx.set_source_rgba(1, 1, 1, alpha)
    ctx.new_path()
    ctx.move_to(q[0], q[1])
    ctx.line_to(q[0] - ux * hl - uy * hl * 0.45, q[1] - uy * hl + ux * hl * 0.45)
    ctx.line_to(q[0] - ux * hl + uy * hl * 0.45, q[1] - uy * hl - ux * hl * 0.45)
    ctx.close_path()
    ctx.fill()


def caption(ctx, s, x, y, size=22, alpha=1.0, spacing=0.55, weight="Medium", angle=0.0, color=(1, 1, 1)):
    """Spaced caps label in Inter, centered at x,y."""
    if alpha <= 0.003:
        return
    ctx.save()
    ctx.translate(x, y)
    if angle:
        ctx.rotate(angle)
    ctx.select_font_face("Inter " + weight if weight != "Regular" else "Inter",
                         cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if weight == "Bold" else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    sp = size * spacing
    widths = [ctx.text_extents(c).x_advance for c in s]
    total = sum(widths) + sp * (len(s) - 1)
    cx = -total / 2
    ctx.set_source_rgba(*color, alpha)
    for c, w in zip(s, widths):
        ctx.move_to(cx, size * 0.36)
        ctx.show_text(c)
        cx += w + sp
    ctx.restore()

# ------------------------------------------------------------------ background

class Background:
    def __init__(self, seed=7):
        rng = random.Random(seed)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(surf)
        c.set_source_rgb(0.012, 0.012, 0.014)
        c.paint()
        g = cairo.RadialGradient(CX, CY, 50, CX, CY, W * 0.75)
        g.add_color_stop_rgba(0, 0.075, 0.075, 0.08, 1)
        g.add_color_stop_rgba(1, 0.0, 0.0, 0.0, 0.0)
        c.set_source(g)
        c.paint()
        # faint dot grid
        step = 46
        c.set_source_rgba(1, 1, 1, 0.022)
        for gx in range(step // 2, W, step):
            for gy in range(step // 2, H, step):
                c.arc(gx, gy, 1.0, 0, 2 * math.pi)
                c.fill()
        self.surf = surf
        self.dust = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.6, 1.8),
                      rng.uniform(0.04, 0.22), rng.uniform(-6, 6), rng.uniform(-4, 4),
                      rng.uniform(0, 6.28)) for _ in range(140)]

    def draw(self, ctx, t):
        ctx.set_source_surface(self.surf, 0, 0)
        ctx.paint()
        for (x, y, r, a, vx, vy, ph) in self.dust:
            px = (x + vx * t) % W
            py = (y + vy * t) % H
            aa = a * (0.6 + 0.4 * math.sin(t * 0.7 + ph))
            ctx.set_source_rgba(1, 1, 1, aa)
            ctx.new_path()
            ctx.arc(px, py, r, 0, 2 * math.pi)
            ctx.fill()


def vignette_surface():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    g = cairo.RadialGradient(CX, CY, H * 0.35, CX, CY, W * 0.72)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
    c.set_source(g)
    c.paint()
    return surf


class Particles:
    """Burst / dissolve of points from a texture or a spot."""

    def __init__(self, pts, seed=3, speed=90.0):
        rng = np.random.default_rng(seed)
        self.p = np.asarray(pts, np.float32)
        ang = rng.uniform(0, 2 * np.pi, len(self.p))
        sp = rng.uniform(0.3, 1.0, len(self.p)) * speed
        self.v = np.stack([np.cos(ang) * sp, np.sin(ang) * sp - speed * 0.25], 1)
        self.r = rng.uniform(0.8, 2.4, len(self.p))
        self.life = rng.uniform(0.6, 1.0, len(self.p))

    def draw(self, ctx, x, y, scale, age, dur=2.0, alpha=1.0):
        if age < 0 or age > dur:
            return
        u = age / dur
        for (px, py), (vx, vy), r, lf in zip(self.p, self.v, self.r, self.life):
            a = alpha * clamp(1 - u / lf)
            if a <= 0.01:
                continue
            k = ease_out(u)
            ctx.set_source_rgba(1, 1, 1, a)
            ctx.new_path()
            ctx.arc(x + px * scale + vx * k * dur, y + py * scale + vy * k * dur, r, 0, 2 * math.pi)
            ctx.fill()
