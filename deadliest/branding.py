"""Thumbnails for 'The Deadliest Money Ever Printed', in the video's neon line style.

Usage: python branding.py [OUT_DIR]
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.append(os.path.join(HERE, "..", "inflation"))
import engine  # noqa: E402,F401
from fx import *  # noqa: F401,F403,E402


def backdrop(cv, w, h, seed=1, stars=240, glow=()):
    cv.clear(color(BG))
    rng = np.random.default_rng(seed)
    for _ in range(stars):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        c = [(200, 205, 220), GOLD, RED][rng.integers(0, 3)]
        cv.drawCircle(x, y, rng.uniform(0.6, 2.0), fillp(c, rng.uniform(0.08, 0.35)))
    for (x, y, r, c, a) in glow:
        glow_blob(cv, x, y, r, c, a)


def vignette(cv, w, h, strength=0.75):
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w * 0.6)) ** 2 + ((yy - h / 2) / (h * 0.6)) ** 2)
    v = np.clip((d - 0.55) / 0.8, 0, 1) ** 1.5 * strength
    img = np.zeros((h, w, 4), np.uint8)
    img[..., 3] = (v * 255).astype(np.uint8)
    cv.drawImage(skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType), 0, 0)


def thumb_main(out):
    """#1 card on fire-red glow + '15 HOURS'."""
    w, h = 1920, 1080
    s = skia.Surface(w, h)
    cv = s.getCanvas()
    backdrop(cv, w, h, 4, 260, glow=[(560, 560, 640, RED, 0.22), (1420, 520, 620, GOLD, 0.10)])
    # notes flying out of the card
    rng = np.random.default_rng(9)
    for i in range(26):
        an = rng.uniform(-math.pi, math.pi)
        d = rng.uniform(380, 640)
        x, y = 500 + math.cos(an) * d * 0.9, 560 + math.sin(an) * d * 0.75
        mini_note(cv, x, y, rng.uniform(70, 130), rng.uniform(-40, 40), math.cos(i * 1.7), RED,
                  rng.uniform(0.25, 0.6))
    cv.save()
    cv.translate(500, 560)
    cv.rotate(-6)
    elem_card(cv, 0, 0, 500, 1, "Pg", "pengő", "", RED, 1.0, year=1946)
    cv.restore()
    # crack across the card
    pts = [(300, 320), (410, 450), (380, 530), (500, 610), (480, 700), (620, 850)]
    polyline(cv, pts, WHITE, 5, 0.9)
    text(cv, "#1", 1400, 300, 150, RED, 1.0, "xbold", glow=0.8)
    text(cv, "15 HOURS", 1400, 590, 180, WHITE, 1.0, "xbold", glow=0.5)
    text(cv, "to lose half", 1400, 720, 92, GOLD, 1.0, "xbold", glow=0.4)
    arrow(cv, (960, 790), (800, 700), RED, 10, 1.0, head=46)
    vignette(cv, w, h, 0.7)
    s.makeImageSnapshot().save(os.path.join(out, "thumbnail_1920x1080.png"), skia.kPNG)


def thumb_alt(out):
    """Alternative: six cards, red one pulled out with 'worthless.'"""
    w, h = 1920, 1080
    s = skia.Surface(w, h)
    cv = s.getCanvas()
    backdrop(cv, w, h, 7, 240, glow=[(1450, 560, 600, RED, 0.2)])
    cols = (GOLD, CYAN, ORANGE, PURPLE, GREEN)
    syms = ("GY", "Dr", "Pm", "Dn", "Z$")
    for i in range(5):
        x = 170 + i * 205
        elem_card(cv, x, 640, 180, 6 - i, syms[i], "", "", cols[i], 0.75)
    cv.save()
    cv.translate(1450, 560)
    cv.rotate(8)
    elem_card(cv, 0, 0, 480, 1, "Pg", "pengő", "15 h", RED, 1.0, year=1946)
    cv.restore()
    text(cv, "worthless.", 560, 330, 170, WHITE, 1.0, "xbold", glow=0.4)
    arrow(cv, (1050, 380), (1220, 470), RED, 10, 1.0, head=44)
    vignette(cv, w, h, 0.7)
    s.makeImageSnapshot().save(os.path.join(out, "thumbnail_alt_1920x1080.png"), skia.kPNG)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "branding")
    os.makedirs(out, exist_ok=True)
    thumb_main(out)
    thumb_alt(out)
    from PIL import Image
    for name in ("thumbnail_1920x1080.png", "thumbnail_alt_1920x1080.png"):
        im = Image.open(os.path.join(out, name)).convert("RGB")
        im.resize((1280, 720), Image.LANCZOS).save(os.path.join(out, name.replace("1920x1080", "1280x720")),
                                                   optimize=True)
    print("ok")


if __name__ == "__main__":
    main()
