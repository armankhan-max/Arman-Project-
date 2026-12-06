"""Thumbnail C: painterly night-glow style (big cream glowing title, robot + figures, warm horizon)."""
import math
import os
import sys

EP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(EP_DIR, "..", "engine"))
from gfx import *  # noqa
import numpy as np


def soft(c, x, y, r, color, a, blur):
    p = P(color, a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    p.setBlendMode(skia.BlendMode.kScreen)
    c.drawCircle(x, y, r, p)


def grad_shape(c, path_, x0, x1, col_l, col_r):
    p = skia.Paint(AntiAlias=True)
    p.setShader(linear(x0, 0, x1, 0, [col_l, col_r]))
    c.drawPath(path_, p)


def rr(x, y, w, h, r):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r))
    return p


def limb(c, x1, y1, x2, y2, w, col):
    line(c, x1, y1, x2, y2, col, w)


def robot(c, x, y, s=1.0):
    """Robot walking away to the right, sack of gold on its shoulder. (x, y) = feet."""
    WL, WR = "#c9d3ea", "#fff4dc"
    J = "#1c2550"
    with xf(c, x, y, s):
        # legs (back leg darker)
        limb(c, -6, -250, -40, -120, 34, "#aeb8d4")
        limb(c, -40, -120, -30, -8, 30, "#aeb8d4")
        rrect(c, -58, -18, 56, 22, 10, J)
        limb(c, 10, -250, 40, -125, 36, WR)
        limb(c, 40, -125, 70, -10, 32, WR)
        rrect(c, 46, -20, 62, 24, 10, J)
        circle(c, -40, -120, 15, J)
        circle(c, 40, -125, 16, J)
        # pelvis
        grad_shape(c, rr(-40, -290, 80, 60, 24), -40, 40, WL, WR)
        # torso
        grad_shape(c, rr(-62, -470, 124, 190, 50), -62, 62, WL, WR)
        rrect(c, -30, -420, 46, 90, 18, J, 0.85)
        circle(c, -8, -380, 8, "#ffb347")
        # back arm
        limb(c, -50, -440, -80, -350, 26, "#aeb8d4")
        limb(c, -80, -350, -70, -270, 24, "#aeb8d4")
        circle(c, -50, -440, 18, J)
        # neck + head
        rect(c, -10, -500, 20, 34, J)
        grad_shape(c, rr(-48, -580, 96, 84, 42), -48, 48, WL, WR)
        rrect(c, 4, -556, 46, 34, 16, J)
        soft(c, 34, -540, 22, "#ffb347", 0.7, 10)
        circle(c, 34, -540, 8, "#fff1c9")
        # sack of gold over the front shoulder
        sack = skia.Path()
        sack.moveTo(30, -470)
        sack.cubicTo(150, -560, 230, -470, 200, -380)
        sack.cubicTo(180, -320, 70, -330, 40, -390)
        sack.close()
        grad_shape(c, sack, 30, 210, "#6b4a2e", "#b07a45")
        text(c, "$", 128, -390, 90, "#f7d27a", "serif_b")
        for (cx, cy) in ((110, -500), (140, -510), (165, -496), (95, -488), (128, -478)):
            circle(c, cx, cy, 15, "#ffd56b")
            circle(c, cx, cy, 10, "#d9a03a", stroke=3)
        # front arm holding the sack
        limb(c, 44, -445, 110, -470, 26, WR)
        circle(c, 44, -445, 18, J)
        circle(c, 116, -472, 14, J)


def figure(c, x, y, s, coat, coat2, skin, hair=None, beanie=None, arm_up=False, wallet=False):
    """Person from behind. (x, y) = feet."""
    with xf(c, x, y, s):
        limb(c, -10, -110, -14, -6, 18, "#1b2140")
        limb(c, 10, -110, 14, -6, 18, "#151a36")
        coat_p = skia.Path()
        coat_p.moveTo(-26, -230)
        coat_p.cubicTo(-40, -180, -52, -120, -56, -84)
        coat_p.lineTo(56, -84)
        coat_p.cubicTo(52, -120, 40, -180, 26, -230)
        coat_p.close()
        grad_shape(c, coat_p, -56, 56, coat2, coat)
        circle(c, 0, -236, 24, coat)  # hood/shoulders
        circle(c, 0, -262, 22, skin if hair is None and beanie is None else (hair or skin))
        if beanie:
            circle(c, 0, -262, 22, "#3a2a22")
            c.drawArc(skia.Rect.MakeXYWH(-23, -290, 46, 46), 180, 180, True, P(beanie))
        if arm_up:
            limb(c, 22, -210, 54, -290, 14, coat)
            if wallet:
                with xf(c, 60, -312, 1.0, -12):
                    rrect(c, -30, -20, 60, 40, 6, "#7a4630")
                    rrect(c, -24, -14, 48, 28, 5, "#4a2a1c", stroke=2)
        else:
            limb(c, -24, -212, -34, -140, 14, coat2)


def draw(c):
    # sky
    gx, gy = 1250, 680
    sk = skia.Paint(AntiAlias=True)
    sk.setShader(skia.GradientShader.MakeRadial(skia.Point(gx, gy - 40), 1500,
        [C("#fff1c0"), C("#ffd66a"), C("#f7c24c"), C("#e9d6a6"), C("#5f86d8"), C("#2a4aa6"), C("#0c1a50"), C("#08113a")],
        [0.0, 0.10, 0.17, 0.22, 0.30, 0.45, 0.75, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), sk)
    stars(c, 0, 140, seed=8, y1=700, a=0.9)
    # far city silhouettes (with the data centre tower)
    rng = np.random.default_rng(3)
    x = 560
    while x < W:
        w_ = rng.uniform(50, 120)
        h_ = rng.uniform(60, 260)
        a_ = 0.55 + 0.25 * rng.uniform()
        rect(c, x, 790 - h_, w_ - 6, h_ + 10, mix("#22346f", "#3a4f96", (x - 560) / 1400), a_)
        for yy in np.arange(800 - h_ + 14, 780, 26):
            if rng.uniform() < 0.3:
                rect(c, x + 12, yy, 8, 12, "#ffcf7a", 0.8)
        x += w_
    soft(c, gx, gy - 40, 260, "#ffd27a", 0.55, 60)
    circle(c, gx, gy - 40, 150, "#ffe7a6", 0.97)
    soft(c, gx, gy - 40, 150, "#fff0cc", 0.5, 30)
    # big windowless AI tower right of the sun, red beacon
    rect(c, 1560, 380, 150, 420, "#1a2a66")
    for k in range(8):
        rect(c, 1578, 420 + k * 44, 114, 5, "#ffd27a", 0.7)
    soft(c, 1635, 360, 16, "#ffd27a", 0.9, 8)
    # near buildings left and right (blocky, warm windows)
    for bx, by, bw, bh in ((-40, 540, 330, 600), (250, 640, 260, 500), (1760, 560, 220, 600)):
        vgrad(c, bx, by, bw, bh, "#1b2c6e", "#0f1a48")
        for yy in range(by + 40, 1000, 70):
            for xx in range(bx + 30, bx + bw - 30, 70):
                if (xx * 7 + yy) % 5 < 2:
                    rect(c, xx, yy, 22, 34, "#ffc56b", 0.9)
                    soft(c, xx + 11, yy + 17, 26, "#ffb347", 0.25, 14)
        # rooftop plants
        for k in range(4):
            pass
    # ground + road glowing toward the horizon
    vgrad(c, 0, 800, W, 280, "#1c2f78", "#0b1640")
    p = skia.Paint(AntiAlias=True)
    p.setShader(linear(0, 800, 0, H, ["#ffe39a", "#f2c45a", "#4a6cc4", "#1c3484"], [0, 0.25, 0.7, 1]))
    p.setAlphaf(0.8)
    c.drawPath(path([(1300, 800), (1500, 800), (1900, H), (700, H)]), p)
    soft(c, 1400, 820, 300, "#ffd27a", 0.4, 60)
    # long shadows
    for sx, sw in ((690, 80), (820, 60), (1330, 150)):
        poly(c, [(sx - sw / 2, 1010), (sx + sw / 2, 1010), (sx + sw * 0.8 - 160, H), (sx - sw * 0.8 - 200, H)],
             "#081238", 0.55)
    # characters
    robot(c, 1330, 1010, 1.0)
    figure(c, 690, 1010, 1.25, "#f2b53a", "#a8701c", "#8a5a3c", hair="#d9d4cc")
    figure(c, 815, 1010, 0.85, "#d9772e", "#8f4418", "#6b4430", beanie="#1d2c6a", arm_up=True, wallet=True)
    # floating dust/sparkles in the glow
    for k in range(70):
        sx, sy = rng.uniform(900, 1900), rng.uniform(150, 900)
        circle(c, sx, sy, rng.uniform(1, 3.2), "#ffe3a8", rng.uniform(0.3, 0.9))
    # falling coins behind the robot
    for k, (cx, cy) in enumerate(((1240, 660), (1210, 760), (1250, 870))):
        soft(c, cx, cy, 20, "#ffd56b", 0.5, 10)
        circle(c, cx, cy, 11, "#ffd56b")
    # title with glow
    for s_, y_, size in (("YOUR MONEY", 270, 190), ("IN 2050", 500, 250)):
        p2 = P("#ffd27a", 0.55)
        p2.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 28))
        blob = skia.TextBlob.MakeFromString(s_, font(size, "cond"))
        c.drawTextBlob(blob, 90, y_, p2)
        text(c, s_, 90, y_, size, "#fff3dc", "cond", "left")
    # painterly texture: fine grain + speckle
    tex = np.random.default_rng(1).integers(0, 255, (H, W), dtype=np.uint8)
    img = skia.Image.fromarray(np.dstack([tex, tex, tex, np.full_like(tex, 255)]), colorType=skia.kRGBA_8888_ColorType)
    gp = skia.Paint()
    gp.setAlphaf(0.10)
    gp.setBlendMode(skia.BlendMode.kOverlay)
    c.drawImage(img, 0, 0, skia.SamplingOptions(), gp)
    finish(c, 0, 0.3, 0.0)


if __name__ == "__main__":
    s = skia.Surface(W, H)
    draw(s.getCanvas())
    img = s.makeImageSnapshot()
    img.save(os.path.join(EP_DIR, "thumbnail_C_glow_1920x1080.png"), skia.kPNG)
    sm = skia.Surface(1280, 720)
    sm.getCanvas().drawImageRect(img, skia.Rect.MakeWH(1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear))
    sm.makeImageSnapshot().save(os.path.join(EP_DIR, "thumbnail_C_glow_1280x720.png"), skia.kPNG)
