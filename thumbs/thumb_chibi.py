"""Split-screen 'AGE 0 vs NOW' thumbnails, both halves in the chunky chibi style of the reference thumbnail.

python thumb_chibi.py   -> writes lucia_* and tommy_* thumbnails (1280x720 and 1920x1080)
"""
import math
import os
import sys

import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "gta6"))
sys.path.insert(0, os.path.join(HERE, "..", "video"))
from gfx import P, xf, linear, radial, fill_shader, mixhex  # noqa: E402
from g6fx import F, LUCKY, palm  # noqa: E402

W, H = 1920, 1080
INK = "#141010"
OW = 10


def path_oval(x, y, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect(x - rx, y - ry, x + rx, y + ry))
    return p


def fill(c, path, col, ow=OW, a=1.0):
    c.drawPath(path, P(col, a=a))
    if ow:
        c.drawPath(path, P(INK, ow))


def grad(c, x, y, w, h, cols, pos=None):
    fill_shader(c, skia.Rect.MakeXYWH(x, y, w, h), linear(x, y, x, y + h, cols, pos))


# ------------------------------------------------------------------ chibi face kit (thumbnail scale)
def eyes(c, cx, cy, r, look=0.0, angry=True, lashes=False):
    for sx in (-1, 1):
        ex, ey = cx + sx * r * 0.36, cy + r * 0.08
        c.drawPath(path_oval(ex, ey, r * 0.15, r * 0.19), P(INK))
        c.drawCircle(ex - r * 0.05 + look, ey - r * 0.07, r * 0.065, P("#ffffff"))
        c.drawCircle(ex + r * 0.05 + look, ey + r * 0.07, r * 0.03, P("#ffffff"))
        if lashes:
            c.drawLine(ex + sx * r * 0.1, ey - r * 0.15, ex + sx * r * 0.2, ey - r * 0.22, P(INK, 7))
        # angry brow
        if angry:
            b = skia.Path()
            b.moveTo(ex - sx * r * 0.2, ey - r * 0.2)
            b.lineTo(ex + sx * r * 0.16, ey - r * 0.36)
            c.drawPath(b, P(INK, r * 0.075))
    for sx in (-1, 1):
        c.drawPath(path_oval(cx + sx * r * 0.55, cy + r * 0.38, r * 0.15, r * 0.09), P("#ff7a7a", a=0.55))


def frown(c, cx, cy, r):
    m = skia.Path()
    m.moveTo(cx - r * 0.1, cy + r * 0.55)
    m.quadTo(cx, cy + r * 0.47, cx + r * 0.1, cy + r * 0.55)
    c.drawPath(m, P(INK, r * 0.04))


def smirk(c, cx, cy, r, lip="#b0504a"):
    m = skia.Path()
    m.moveTo(cx - r * 0.12, cy + r * 0.55)
    m.quadTo(cx + r * 0.04, cy + r * 0.58, cx + r * 0.16, cy + r * 0.49)
    c.drawPath(m, P(lip, r * 0.06))
    c.drawPath(m, P(INK, r * 0.03))


def nose(c, cx, cy, r):
    n = skia.Path()
    n.moveTo(cx - r * 0.03, cy + r * 0.33)
    n.quadTo(cx, cy + r * 0.36, cx + r * 0.04, cy + r * 0.33)
    c.drawPath(n, P(INK, r * 0.025, a=0.5))


def anger_vein(c, x, y, s, col="#e8202a"):
    with xf(c, x, y, s=s):
        for ang in (0, 90, 180, 270):
            with xf(c, rot=ang):
                p = skia.Path()
                p.moveTo(14, -48)
                p.quadTo(14, -14, 48, -14)
                c.drawPath(p, P(INK, 24))
                c.drawPath(p, P(col, 14))


def ears(c, cx, cy, r, skin):
    for sx in (-1, 1):
        fill(c, path_oval(cx + sx * r * 0.98, cy + r * 0.12, r * 0.16, r * 0.2), skin)
        c.drawPath(path_oval(cx + sx * r * 0.98, cy + r * 0.12, r * 0.07, r * 0.1), P("#d48a6a", a=0.6))


def big_text(c, s, x, y, size, col, rot=0.0):
    f = F(LUCKY, size)
    w = f.measureText(s)
    with xf(c, x, y, rot=rot):
        c.drawString(s, -w / 2 + size * 0.05, size * 0.08, f, P("#000000", a=0.55))
        c.drawString(s, -w / 2, 0, f, P(INK, size * 0.2))
        c.drawString(s, -w / 2, 0, f, P(col))
        sh = skia.Paint(AntiAlias=True, Shader=linear(0, -size * 0.75, 0, 0, [("#ffffff", 0.35), ("#ffffff", 0.0)]))
        c.drawString(s, -w / 2, 0, f, sh)


# ------------------------------------------------------------------ left half: AGE 0 baby in a crib
def left_baby(c, skin="#f2c49a", onesie="#7fb6e8", hair="#5a3a24", wall="#f1e6d2", band="#2f4a6e", window_col="#8fd0f2"):
    c.drawRect(skia.Rect(0, 0, W, H), P(wall))
    c.drawRect(skia.Rect(0, 150, W, 186), P(band))
    c.drawLine(0, 150, W, 150, P(INK, 4))
    c.drawLine(0, 186, W, 186, P(INK, 4))
    # window
    fill(c, _rect(-30, 380, 250, 380), "#ffffff")
    grad(c, -20, 392, 226, 356, [window_col, "#d6f0fb"])
    c.drawRect(skia.Rect(-20, 392, 206, 748), P(INK, 8))
    c.save()
    c.clipRect(skia.Rect(-20, 392, 206, 748))
    c.drawPath(path_oval(80, 640, 160, 26), P("#ffffff", a=0.9))
    c.restore()
    fill(c, _rect(-40, 748, 280, 30), "#c9935a", ow=6)
    cx, cy, r = 560, 600, 290
    # onesie body behind rail
    fill(c, path_oval(cx, cy + r * 1.05, r * 0.75, r * 0.6), onesie)
    # head
    ears(c, cx, cy, r, skin)
    head = path_oval(cx, cy, r, r * 0.95)
    fill(c, head, skin, ow=12)
    c.save()
    c.clipPath(head, skia.ClipOp.kIntersect, True)
    c.drawPath(path_oval(cx + r * 0.35, cy + r * 0.4, r * 0.9, r * 0.8), P("#c98a5e", a=0.12))
    c.restore()
    # hair: little tuft + top swoosh
    hp = skia.Path()
    hp.moveTo(cx - r * 0.6, cy - r * 0.72)
    hp.cubicTo(cx - r * 0.3, cy - r * 1.02, cx + r * 0.35, cy - r * 1.02, cx + r * 0.62, cy - r * 0.72)
    hp.cubicTo(cx + r * 0.3, cy - r * 0.84, cx - r * 0.3, cy - r * 0.84, cx - r * 0.6, cy - r * 0.72)
    fill(c, hp, hair, ow=8)
    curl = skia.Path()
    curl.moveTo(cx - r * 0.05, cy - r * 0.95)
    curl.cubicTo(cx - r * 0.1, cy - r * 1.25, cx + r * 0.25, cy - r * 1.25, cx + r * 0.15, cy - r * 1.02)
    c.drawPath(curl, P(INK, 18))
    c.drawPath(curl, P(hair, 9))
    eyes(c, cx, cy, r)
    frown(c, cx, cy, r)
    anger_vein(c, cx + r * 1.2, cy - r * 0.75, 1.25)
    # crib
    rail_y = cy + r * 0.82
    fill(c, _rect(-20, rail_y, 1100, 56), "#e0b07a", ow=8)
    for x in range(10, 1100, 78):
        fill(c, _rect(x, rail_y + 56, 46, H - rail_y), "#e8bd8a", ow=7)
        c.drawLine(x + 12, rail_y + 70, x + 12, H, P("#ffffff", 5, a=0.35))
    # hands over the rail
    for sx in (-1, 1):
        hx = cx + sx * r * 0.62
        fill(c, path_oval(hx, rail_y + 6, 62, 46), skin, ow=9)
        for k in range(3):
            c.drawLine(hx - 22 + k * 22, rail_y + 22, hx - 22 + k * 22, rail_y + 46, P(INK, 6))


def _rect(x, y, w, h):
    p = skia.Path()
    p.addRect(skia.Rect.MakeXYWH(x, y, w, h))
    return p


# ------------------------------------------------------------------ right half: grown-up, same chibi style
def vice_bg(c, x0):
    grad(c, x0, 0, W - x0, H, ["#5a2a7a", "#b04a8a", "#ff8a5a", "#ffc46a"], [0, 0.4, 0.75, 1])
    c.drawCircle(x0 + 520, 820, 180, P("#ffd88a", a=0.95))
    for k in range(6):
        c.drawRect(skia.Rect(x0, 790 + k * 26, W, 802 + k * 26), P("#ff9a6a", a=0.8))
    import random
    rnd = random.Random(3)
    x = x0 - 20
    while x < W:
        w = rnd.uniform(50, 120)
        h = rnd.uniform(140, 420)
        c.drawRect(skia.Rect(x, 860 - h, x + w, 1080), P("#6a2a6a", a=0.85))
        for wy in range(int(860 - h + 16), 860, 30):
            for wx in range(int(x + 10), int(x + w - 12), 22):
                if rnd.random() < 0.35:
                    c.drawRect(skia.Rect.MakeXYWH(wx, wy, 9, 12), P("#ffd36b", a=0.7))
        x += w + rnd.uniform(4, 16)
    c.drawRect(skia.Rect(x0, 860, W, H), P("#3a1a4a"))
    for px, s in ((x0 + 70, 1.15), (x0 + 250, 0.8), (W - 90, 1.25), (W - 280, 0.85)):
        palm(c, px, 920, s, col="#3a1240")


def chibi_adult(c, cx, cy, r, skin, hair, style, jacket, shirt, extra=None, lip="#b0504a", fem=False):
    # torso / jacket
    body = skia.Path()
    body.moveTo(cx - r * 1.25, H + 20)
    body.cubicTo(cx - r * 1.2, cy + r * 1.05, cx - r * 0.8, cy + r * 0.92, cx, cy + r * 0.92)
    body.cubicTo(cx + r * 0.8, cy + r * 0.92, cx + r * 1.2, cy + r * 1.05, cx + r * 1.25, H + 20)
    body.close()
    fill(c, body, jacket, ow=12)
    v = skia.Path()
    v.moveTo(cx - r * 0.32, cy + r * 0.92)
    v.lineTo(cx, cy + r * 1.5)
    v.lineTo(cx + r * 0.32, cy + r * 0.92)
    v.close()
    fill(c, v, shirt, ow=8)
    if extra:
        extra(c, cx, cy, r)
    # neck
    fill(c, _rect(cx - r * 0.17, cy + r * 0.7, r * 0.34, r * 0.28), skin, ow=8)
    # back hair
    if style == "pony":
        bp = skia.Path()
        bp.moveTo(cx - r * 0.2, cy - r * 0.95)
        bp.cubicTo(cx - r * 0.1, cy - r * 1.55, cx + r * 0.75, cy - r * 1.5, cx + r * 0.55, cy - r * 0.9)
        bp.close()
        fill(c, bp, hair, ow=10)
        for k in range(3):
            c.drawLine(cx + r * (0.0 + k * 0.15), cy - r * 1.35, cx + r * (0.1 + k * 0.15), cy - r * 1.0,
                       P(mixhex(hair, "#000000", 0.4), 6))
        # loose strands at the sides
        for sx in (-1, 1):
            sp = skia.Path()
            sp.moveTo(cx + sx * r * 0.9, cy - r * 0.3)
            sp.cubicTo(cx + sx * r * 1.15, cy + r * 0.2, cx + sx * r * 1.0, cy + r * 0.6, cx + sx * r * 1.12, cy + r * 0.85)
            sp.cubicTo(cx + sx * r * 0.9, cy + r * 0.5, cx + sx * r * 0.88, cy + r * 0.1, cx + sx * r * 0.78, cy - r * 0.2)
            sp.close()
            fill(c, sp, hair, ow=8)
    ears(c, cx, cy, r, skin)
    if fem:
        for sx in (-1, 1):
            c.drawCircle(cx + sx * r * 1.0, cy + r * 0.38, r * 0.1, P("#e8b93a", r * 0.035))
    head = path_oval(cx, cy, r, r * 0.97)
    fill(c, head, skin, ow=12)
    c.save()
    c.clipPath(head, skia.ClipOp.kIntersect, True)
    c.drawPath(path_oval(cx + r * 0.45, cy + r * 0.35, r * 0.85, r * 0.9), P("#8a4a2a", a=0.13))
    c.restore()
    # front hair cap
    fp = skia.Path()
    if style == "pony":
        fp.moveTo(cx - r * 1.0, cy + r * 0.05)
        fp.cubicTo(cx - r * 1.08, cy - r * 1.12, cx + r * 1.08, cy - r * 1.12, cx + r * 1.0, cy + r * 0.05)
        fp.cubicTo(cx + r * 0.88, cy - r * 0.45, cx + r * 0.35, cy - r * 0.62, cx + r * 0.02, cy - r * 0.6)
        fp.cubicTo(cx - r * 0.35, cy - r * 0.62, cx - r * 0.88, cy - r * 0.45, cx - r * 1.0, cy + r * 0.05)
    else:  # slicked back side part (Tommy)
        fp.moveTo(cx - r * 1.0, cy - r * 0.1)
        fp.cubicTo(cx - r * 1.05, cy - r * 1.18, cx + r * 1.05, cy - r * 1.2, cx + r * 1.0, cy - r * 0.1)
        fp.cubicTo(cx + r * 0.75, cy - r * 0.62, cx + r * 0.1, cy - r * 0.7, cx - r * 0.35, cy - r * 0.62)
        fp.cubicTo(cx - r * 0.7, cy - r * 0.52, cx - r * 0.92, cy - r * 0.38, cx - r * 1.0, cy - r * 0.1)
    fp.close()
    fill(c, fp, hair, ow=10)
    c.drawLine(cx - r * 0.5, cy - r * 0.78, cx - r * 0.1, cy - r * 0.92, P("#ffffff", r * 0.04, a=0.3))
    eyes(c, cx, cy, r, look=-r * 0.02, angry=True, lashes=fem)
    nose(c, cx, cy, r)
    smirk(c, cx, cy, r, lip if fem else mixhex(skin, "#6a2a2a", 0.4))


def jacket_extra_lucia(c, cx, cy, r):
    # lapels + zipper + gold necklace
    for sx in (-1, 1):
        lp = skia.Path()
        lp.moveTo(cx + sx * r * 0.32, cy + r * 0.92)
        lp.lineTo(cx + sx * r * 0.75, cy + r * 1.15)
        lp.lineTo(cx + sx * r * 0.45, cy + r * 1.55)
        lp.close()
        fill(c, lp, "#3a2620", ow=7)
        for k in range(5):
            c.drawCircle(cx + sx * r * (0.55 + k * 0.06), cy + r * (1.2 + k * 0.08), r * 0.022, P("#d8d8d8"))
    nk = skia.Path()
    nk.moveTo(cx - r * 0.22, cy + r * 0.95)
    nk.quadTo(cx, cy + r * 1.3, cx + r * 0.22, cy + r * 0.95)
    c.drawPath(nk, P("#e8b93a", r * 0.025))
    fill(c, path_oval(cx, cy + r * 1.3, r * 0.06, r * 0.07), "#e8b93a", ow=5)


def shirt_extra_tommy(c, cx, cy, r):
    clip = skia.Path()
    clip.moveTo(cx - r * 1.25, H + 20)
    clip.cubicTo(cx - r * 1.2, cy + r * 1.05, cx - r * 0.8, cy + r * 0.92, cx, cy + r * 0.92)
    clip.cubicTo(cx + r * 0.8, cy + r * 0.92, cx + r * 1.2, cy + r * 1.05, cx + r * 1.25, H + 20)
    clip.close()
    c.save()
    c.clipPath(clip, skia.ClipOp.kIntersect, True)
    for yy in range(int(cy + r * 0.95), H, 70):
        for xx in range(int(cx - r * 1.3), int(cx + r * 1.3), 70):
            ox = 35 if ((yy // 70) % 2) else 0
            for k in range(5):
                a = k * math.tau / 5
                c.drawCircle(xx + ox + math.cos(a) * 11, yy + math.sin(a) * 11, 10, P("#fbe7a8"))
            c.drawCircle(xx + ox, yy, 7, P("#e8735a"))
    c.restore()
    for sx in (-1, 1):
        cl = skia.Path()
        cl.moveTo(cx + sx * r * 0.18, cy + r * 0.9)
        cl.lineTo(cx + sx * r * 0.55, cy + r * 1.0)
        cl.lineTo(cx + sx * r * 0.3, cy + r * 1.3)
        cl.close()
        fill(c, cl, "#2fa39a", ow=7)


def compose(out_base, left_kw, right, left_label="AGE 0", right_label="CAGED ALIVE", right_col="#ff5a2a"):
    s = skia.Surface(W, H)
    c = s.getCanvas()
    split = [(1010, 0), (950, H)]
    lp = skia.Path()
    lp.moveTo(0, 0)
    lp.lineTo(*split[0])
    lp.lineTo(*split[1])
    lp.lineTo(0, H)
    lp.close()
    rp = skia.Path()
    rp.moveTo(split[0][0], 0)
    rp.lineTo(W, 0)
    rp.lineTo(W, H)
    rp.lineTo(*split[1])
    rp.close()
    c.save()
    c.clipPath(lp, skia.ClipOp.kIntersect, True)
    left_baby(c, **left_kw)
    big_text(c, left_label, 520, 210, 190, "#ffffff")
    c.restore()
    c.save()
    c.clipPath(rp, skia.ClipOp.kIntersect, True)
    vice_bg(c, 940)
    right(c)
    big_text(c, right_label, 1450, 200, 150 if len(right_label) > 9 else 175, right_col)
    c.restore()
    c.drawLine(split[0][0], split[0][1], split[1][0], split[1][1], P(INK, 22))
    c.drawLine(split[0][0], split[0][1], split[1][0], split[1][1], P("#ffffff", 10))
    fill_shader(c, skia.Rect(0, 0, W, H), radial(W / 2, H / 2, W * 0.8, [("#000000", 0), ("#000000", 0), ("#000000", 0.25)], [0, 0.6, 1]))
    img = s.makeImageSnapshot()
    img.save(out_base + "_1920x1080.png", skia.kPNG)
    s2 = skia.Surface(1280, 720)
    s2.getCanvas().drawImageRect(img, skia.Rect(0, 0, 1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear))
    s2.makeImageSnapshot().save(out_base + "_1280x720.png", skia.kPNG)


def main():
    compose(os.path.join(HERE, "lucia_age0_vs_caged_alive"),
            dict(skin="#f0c09a", onesie="#7fb6e8", hair="#5a3a24"),
            lambda c: chibi_adult(c, 1460, 600, 265, "#d09068", "#3a2418", "pony", "#2a1a16", "#f2eee6",
                                  extra=jacket_extra_lucia, fem=True),
            right_label="CAGED ALIVE")
    compose(os.path.join(HERE, "tommy_age0_vs_15_years"),
            dict(skin="#f2c8a2", onesie="#e8e2d4", hair="#2a1a12", wall="#e6dccb", band="#5a3a2a",
                 window_col="#9aa8b8"),
            lambda c: chibi_adult(c, 1460, 600, 265, "#e8b48a", "#2a1a12", "slick", "#2fa39a", "#f2eee6",
                                  extra=shirt_extra_tommy),
            right_label="15 YEARS", right_col="#ff5a2a")


if __name__ == "__main__":
    main()
