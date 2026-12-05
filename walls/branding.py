"""Thumbnail, channel logo and banner for Quarklight (same neon look as the video).

python branding.py OUTDIR
"""
import math
import os
import random
import sys

import skia

import engine
from engine import G, CYAN, GOLD, PINK, VIOLET, ORANGE, WHITE, GREY, RED, col, mix
from elements import arm_hand, atom_cloud, nucleus
from scenes_c import draw_logo


def bg(c, w, h, stars=260, seed=3):
    c.clear(skia.Color4f(0.01, 0.01, 0.02, 1).toColor())
    r = random.Random(seed)
    p = skia.Paint(AntiAlias=True)
    for _ in range(stars):
        p.setColor4f(col((200, 210, 255), r.uniform(0.1, 0.6)))
        c.drawCircle(r.uniform(0, w), r.uniform(0, h), r.uniform(0.6, 1.8), p)


def vignette(c, w, h, k=0.8):
    sh = skia.GradientShader.MakeRadial((w / 2, h / 2), w * 0.72, [skia.Color4f(0, 0, 0, 0).toColor(),
                                        skia.Color4f(0, 0, 0, k).toColor()], [0.5, 1.0])
    c.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(Shader=sh))


def thumbnail(out):
    W, H = 1920, 1080
    s = skia.Surface(W, H)
    with s as c:
        bg(c, W, H)
        g = G(c)
        # perspective grid floor (like the reference thumbnails)
        for k in range(-14, 15):
            g.line(960 + k * 40, 700, 960 + k * 260, 1080, (40, 90, 220), 2, 0.35, glow=0.6)
        for j in range(8):
            y = 700 + (j ** 1.6) * 14
            g.line(0, y, W, y, (40, 90, 220), 2, 0.3, glow=0.6)
        # wall of glowing atoms on the right
        g.radial(1390, 560, 520, ORANGE, 0.35)
        for i in range(5):
            for j in range(6):
                x, y = 1180 + i * 125 + (j % 2) * 60, 250 + j * 120
                atom_cloud(g, x, y, 70, 0.3, 1.0, c=ORANGE, nc=GOLD, seed=i * 6 + j, dots=22, nr=7)
        # contact flash
        g.radial(1130, 600, 330, WHITE, 0.55)
        g.radial(1130, 600, 140, mix(CYAN, WHITE, 0.6), 0.9)
        for k in range(18):
            ang = k * math.pi / 9 + 0.1
            L = 120 + 90 * (k % 3)
            g.line(1130 + 40 * math.cos(ang), 600 + 40 * math.sin(ang), 1130 + L * math.cos(ang),
                   600 + L * math.sin(ang), mix(GOLD, WHITE, 0.4), 3, 0.8)
        # neon hand
        g.push(scale=1.0)
        for _ in range(2):
            arm_hand(g, 1100, 600, 1.35, 1.0, CYAN)
        g.pop()
        # title
        g.text("Why can't you", 560, 170, 118, WHITE, 1.0, serif=True, glow=0.25)
        w = g.text("walk through walls?", 800, 300, 118, WHITE, 1.0, serif=True, glow=0.25)
        # red underline under 'walls?'
        x0 = 800 - w / 2 + g.measure("walk through ", 118, serif=True)
        g.line(x0, 330, 800 + w / 2 - 10, 330, RED, 9, 1.0, glow=0.6)
        # badge
        g.text("99.9999% EMPTY", 1440, 1010, 86, GOLD, 1.0, weight=700, glow=0.9)
        g.arrow(1640, 935, 1560, 800, GOLD, 6, 1.0, head=30)
        vignette(c, W, H, 0.55)
    img = s.makeImageSnapshot()
    img.save(os.path.join(out, "thumbnail_1920x1080.png"), skia.kPNG)
    small = img.resize(1280, 720, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    small.save(os.path.join(out, "thumbnail_1280x720.png"), skia.kPNG)


def logo(out, size=1200):
    s = skia.Surface(size, size)
    with s as c:
        bg(c, size, size, stars=120, seed=5)
        g = G(c)
        g.radial(size / 2, size / 2, size * 0.48, VIOLET, 0.25)
        draw_logo(g, size / 2, size / 2 - 70, 2.35, 0.8)
        g.text("QUARKLIGHT", size / 2, size / 2 + 330, 104, WHITE, 1.0, weight=700, spacing=10, glow=0.35)
        vignette(c, size, size, 0.5)
    s.makeImageSnapshot().save(os.path.join(out, "logo_1200.png"), skia.kPNG)
    s2 = skia.Surface(size, size)
    with s2 as c:
        bg(c, size, size, stars=120, seed=5)
        g = G(c)
        g.radial(size / 2, size / 2, size * 0.48, VIOLET, 0.25)
        draw_logo(g, size / 2, size / 2, 2.9, 0.8)
        vignette(c, size, size, 0.5)
    s2.makeImageSnapshot().save(os.path.join(out, "logo_icon_only_1200.png"), skia.kPNG)


def banner(out):
    W, H = 2560, 1440
    s = skia.Surface(W, H)
    with s as c:
        bg(c, W, H, stars=500, seed=8)
        g = G(c)
        # everything important inside the 1546x423 safe area in the middle
        for k in range(12):
            ph = k / 12
            x = 500 + ph * 1560
            g.glow_dot(x, 720 + 60 * math.sin(ph * 6.28 * 2), 3, [CYAN, GOLD, PINK, VIOLET][k % 4], 0.6)
        draw_logo(g, 790, 720, 1.25, 0.8)
        g.text("QUARKLIGHT", 1000, 735, 120, WHITE, 1.0, weight=700, spacing=10, glow=0.35, align="left")
        g.text("the strangest parts of physics, explained simply", 1006, 800, 40, CYAN, 1.0, align="left")
        vignette(c, W, H, 0.5)
    s.makeImageSnapshot().save(os.path.join(out, "banner_2560x1440.png"), skia.kPNG)


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    thumbnail(out)
    logo(out)
    banner(out)
    print("done")
