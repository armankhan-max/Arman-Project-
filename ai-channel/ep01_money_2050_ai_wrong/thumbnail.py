"""Thumbnails for Episode 01 (1280x720 for upload, plus 1920x1080 masters).

Style rules (see ../CHANNEL_GUIDE.md): starry navy sky, one warm glow, 2-4 huge condensed words on the left,
one simple symbol on the right, a tiny lone figure for scale. Scary version = red glow instead of gold.

Usage: python ep01_money_2050_ai_wrong/thumbnail.py
"""
import math
import os
import sys

EP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(EP_DIR, "..", "engine"))
from gfx import *  # noqa
from town import VPX  # noqa


def night_sky(c, glow_col="#ff4b3e", gx=1400, gy=700):
    vgrad(c, 0, 0, W, H, "#0a1030", "#1c2a63")
    glow(c, gx, gy, 1100, glow_col, 0.28)
    stars(c, 0.0, 160, seed=4, y1=900, a=0.9)
    skyline(c, 1010, "#121a40", seed=12, x0=0, x1=W, hmin=40, hmax=160, wmin=30, wmax=80, lights="#7fd0ff")
    hills(c, 1040, 20, "#0c1230", seed=3)


def big_words(c, rows, x=90, y0=300, size=210, gap=0.98):
    for i, (s, col) in enumerate(rows):
        y = y0 + i * size * gap
        text(c, s, x, y, size, col, "cond", "left", shadow=0.8, stroke=("#0a0f24", 10))
        text(c, s, x, y, size, col, "cond", "left")


def thumb_a(c):
    """YOUR MONEY IN 2050 + empty cracked wallet + red AI orb."""
    night_sky(c, "#ff4b3e", 1450, 520)
    # red AI orb behind
    orb(c, 1450, 360, 70, 0.6, "#ff4b3e")
    # the data centre on the horizon
    datacenter(c, 1450, 1000, 0.9, 0.4, 1.0, red=1.0)
    # cracked empty wallet, tilted, falling coins turning to dust
    with xf(c, 1420, 700, 1.25, -10):
        shadow_rrect(c, -170, -110, 340, 220, 26, 0.6, 40, 20)
        rrect(c, -170, -110, 340, 220, 26, "#7a4630")
        shade_rect(c, -170, -110, 340, 220, linear(0, -110, 0, 110, ["#ffffff", "#000000"], None, [0.15, 0.3]), r=26)
        rrect(c, -150, -90, 300, 180, 18, "#4a2a1c", 1.0, stroke=4)
        poly(c, [(-120, -70), (-80, -30), (-104, 0), (-70, 40)], "#1a0a05", stroke=6)
        poly(c, [(60, -90), (40, -40), (78, 10)], "#1a0a05", stroke=5)
        rrect(c, 60, -30, 110, 60, 14, "#5a3322")
        circle(c, 140, 0, 9, "#c9a46a")
    text(c, "$0", 1420, 560, 120, "#ff6b5b", "cond", shadow=0.9, stroke=("#0a0f24", 8))
    text(c, "$0", 1420, 560, 120, "#ff6b5b", "cond")
    # tiny figure
    person(c, 980, 1000, 1.6, coat="#e0483e", skin="#8a5a3c", hair="#d9d4cc", t=0, cane=True)
    big_words(c, [("YOUR MONEY", "#ffffff"), ("IN 2050", "#ff5a4a")], 80, 380, 230)


def thumb_b(c):
    """BROKE BY 2050 + cracked piggy-less jar with a red glow."""
    night_sky(c, "#ff4b3e", 1450, 600)
    orb(c, 1450, 300, 60, 0.2, "#ff4b3e")
    with xf(c, 1450, 700, 1.4):
        rrect(c, -120, -170, 240, 300, 40, "#cfe6ff", 0.12)
        rect(c, -112, 90, 224, 34, "#e0a93a")
        rrect(c, -120, -170, 240, 300, 40, "#dfefff", 0.9, stroke=6)
        rrect(c, -90, -200, 180, 34, 10, "#8a93ad")
        poly(c, [(-60, -140), (-20, -80), (-50, -30), (0, 30)], "#ffffff", stroke=4)
        rrect(c, -80, -40, 160, 50, 6, "#f4ecdc")
        text(c, "SAVINGS", 0, -6, 22, "#1b2140", "sans_b", spacing=0.12)
    person(c, 990, 1000, 1.6, coat="#e0483e", skin="#8a5a3c", hair="#d9d4cc", t=0, cane=True)
    big_words(c, [("AI ATE", "#ffffff"), ("YOUR", "#ffffff"), ("SAVINGS", "#ff5a4a")], 80, 300, 210)


def save(fn, name):
    s = skia.Surface(W, H)
    c = s.getCanvas()
    fn(c)
    finish(c, 0, 0.35, 0.03)
    img = s.makeImageSnapshot()
    img.save(os.path.join(EP_DIR, f"thumbnail_{name}_1920x1080.png"), skia.kPNG)
    small = skia.Surface(1280, 720)
    small.getCanvas().drawImageRect(img, skia.Rect.MakeWH(1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear))
    small.makeImageSnapshot().save(os.path.join(EP_DIR, f"thumbnail_{name}_1280x720.png"), skia.kPNG)


if __name__ == "__main__":
    save(thumb_a, "A_your_money_2050")
    save(thumb_b, "B_ai_ate_your_savings")
    print("ok")
