"""Channel branding (Monetum) and thumbnails, drawn in the same neon line style as the video.

Usage: python branding.py OUT_DIR
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gfx import *  # noqa: F401,F403,E402
from kit import tag, particles_from_rect  # noqa: E402
from scenes4 import logo, wordmark  # noqa: E402


def backdrop(cv, w, h, seed=1, stars=220, glow=None):
    cv.clear(color(BG))
    rng = np.random.default_rng(seed)
    for _ in range(stars):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        c = [(200, 205, 220), GOLD, CYAN][rng.integers(0, 3)]
        cv.drawCircle(x, y, rng.uniform(0.6, 2.0), fillp(c, rng.uniform(0.08, 0.35)))
    if glow:
        for (x, y, r, c, a) in glow:
            glow_blob(cv, x, y, r, c, a)


def vignette(cv, w, h, strength=0.8):
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w * 0.6)) ** 2 + ((yy - h / 2) / (h * 0.6)) ** 2)
    v = np.clip((d - 0.55) / 0.8, 0, 1) ** 1.5 * strength
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = (v * 255).astype(np.uint8)
    cv.drawImage(skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType), 0, 0)


def save(surface, path):
    surface.makeImageSnapshot().save(path, skia.kPNG)


def profile(out):
    s = skia.Surface(800, 800)
    cv = s.getCanvas()
    backdrop(cv, 800, 800, 3, 90, glow=[(400, 400, 380, GOLD, 0.10)])
    logo(cv, 400, 400, 210, 1.0, t=1.0, draw=1.0)
    vignette(cv, 800, 800, 0.6)
    save(s, os.path.join(out, "monetum_logo_800.png"))


def logo_full(out):
    s = skia.Surface(1600, 900)
    cv = s.getCanvas()
    backdrop(cv, 1600, 900, 4, 160, glow=[(800, 330, 420, GOLD, 0.08)])
    logo(cv, 800, 330, 150, 1.0, t=1.0, draw=1.0)
    wordmark(cv, 800, 640, 120)
    text(cv, "THE PHYSICS OF MONEY", 800, 715, 34, GOLD, 1.0, "semibold")
    vignette(cv, 1600, 900, 0.6)
    save(s, os.path.join(out, "monetum_logo_wordmark.png"))


def banner(out):
    w, h = 2560, 1440
    s = skia.Surface(w, h)
    cv = s.getCanvas()
    backdrop(cv, w, h, 5, 400, glow=[(1280, 720, 700, GOLD, 0.06), (600, 720, 500, CYAN, 0.04),
                                     (1960, 720, 500, RED, 0.04)])
    # faint decay + growth curves across the banner
    ax = Axes(200, 1150, 2160, 860, (0, 60), (0, 1.05))
    xs = np.linspace(0, 60, 240)
    ax.curve(cv, xs, 1.03 ** -xs, GOLD, 3, 0.25, head=False)
    ax.curve(cv, xs, (1.03 ** xs - 1) / (1.03 ** 60 - 1), RED, 3, 0.18, head=False)
    # safe area content (1546 x 423 centred)
    logo(cv, 1280 - 520, 720, 120, 1.0, t=1.0, draw=1.0)
    wordmark(cv, 1280 + 130, 735, 130)
    text(cv, "THE PHYSICS OF MONEY", 1280 + 130, 815, 38, GOLD, 1.0, "semibold")
    vignette(cv, w, h, 0.5)
    save(s, os.path.join(out, "monetum_banner_2560x1440.png"))


def thumb_a(out):
    """The $100 that melted: dissolving bill + -97%."""
    w, h = 1920, 1080
    s = skia.Surface(w, h)
    cv = s.getCanvas()
    backdrop(cv, w, h, 6, 260, glow=[(560, 560, 600, GOLD, 0.16), (1420, 520, 600, RED, 0.14)])
    # bill, right half dissolving: draw into a layer and fade it out with a gradient mask
    cv.saveLayer()
    banknote(cv, 560, 560, 760, GOLD, 1.0, "$100", label_size=64)
    mask = skia.Paint(BlendMode=skia.BlendMode.kDstIn)
    mask.setShader(skia.GradientShader.MakeLinear([(640, 0), (900, 0)],
                                                  [skia.Color4f(0, 0, 0, 1), skia.Color4f(0, 0, 0, 0)]))
    cv.drawRect(skia.Rect.MakeLTRB(0, 0, w, h), mask)
    cv.restore()
    rng = np.random.default_rng(3)
    for i in range(520):
        u = rng.uniform(0, 1) ** 0.8
        x = 680 + u * 520
        y = rng.uniform(370, 750) - u * rng.uniform(0, 260)
        r = rng.uniform(1.5, 6.0) * (1.15 - u)
        dot(cv, (x, y), max(1.0, r), GOLD, rng.uniform(0.35, 1.0) * (1.1 - u * 0.7))
    text(cv, "−97%", 1440, 640, 300, RED, 1.0, "xbold", glow=0.9)
    parts = [("1913", 92, PURPLE, 0.5), ("  \u2192  ", 72, WHITE, 0.0), ("TODAY", 80, WHITE, 0.2)]
    tw = sum(text_w(p_[0], p_[1], "xbold") for p_ in parts)
    xx = 1440 - tw / 2
    for s_, sz, cc, g in parts:
        text(cv, s_, xx, 300, sz, cc, 1.0, "xbold", align="left", glow=g)
        xx += text_w(s_, sz, "xbold")
    text(cv, "NO ONE STOLE IT.", 1440, 840, 74, WHITE, 1.0, "xbold", glow=0.3)
    vignette(cv, w, h, 0.7)
    save(s, os.path.join(out, "thumbnail_1920x1080.png"))


def thumb_b(out):
    """Alternative: balance scale - inflation outweighs debt."""
    w, h = 1920, 1080
    s = skia.Surface(w, h)
    cv = s.getCanvas()
    backdrop(cv, w, h, 8, 240, glow=[(480, 420, 520, CYAN, 0.12), (1440, 700, 640, RED, 0.18)])
    px, py = 960, 560
    ang = math.radians(16)
    L = 640
    l_end = (px - L * math.cos(ang), py - L * math.sin(ang))
    r_end = (px + L * math.cos(ang), py + L * math.sin(ang))
    polyline(cv, [(px - 70, py + 140), (px, py), (px + 70, py + 140), (px - 70, py + 140)], GREY, 5)
    line(cv, l_end, r_end, WHITE, 7)
    dot(cv, (px, py), 12, WHITE)
    for (ex, ey), lab, cc, size, bw in ((l_end, "DEBT", CYAN, 96, 380), (r_end, "INFLATION", RED, 104, 620)):
        line(cv, (ex, ey), (ex, ey + 70), GREY, 3)
        rrect(cv, ex - bw / 2, ey + 70, bw, 200, 18, cc, 5, 1.0, True, fill=cc, fill_a=0.12)
        text(cv, lab, ex, ey + 210, size, cc, 1.0, "xbold", glow=0.7)
    text(cv, "THE SCARIER ONE", 1360, 220, 88, WHITE, 1.0, "xbold", glow=0.3)
    arrow(cv, (1500, 260), (1600, 620), RED, 6, 1.0, head=34)
    vignette(cv, w, h, 0.7)
    save(s, os.path.join(out, "thumbnail_alt_scale_1920x1080.png"))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "branding")
    os.makedirs(out, exist_ok=True)
    profile(out)
    logo_full(out)
    banner(out)
    thumb_a(out)
    thumb_b(out)
    from PIL import Image
    for name in ("thumbnail_1920x1080.png", "thumbnail_alt_scale_1920x1080.png"):
        im = Image.open(os.path.join(out, name)).convert("RGB")
        im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, name.replace("1920x1080", "1280x720")),
                                                   optimize=True)
    print("ok")


if __name__ == "__main__":
    main()
