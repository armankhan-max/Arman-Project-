"""Board templates: each returns a list of Elements (drawn in order). Element.key enables continuity
between consecutive beats (same key = already on the board, shown instantly, no slide transition)."""
import math
import os
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from engine import (COL, INK, W, H, ASSETS, Sketch, wobble, rect_strokes, ellipse_pts, bezier, text_size, fit_size,
                    font)

CX, CY = W // 2, H // 2


def C(c):
    return COL.get(c, c) if isinstance(c, str) else c


def el(sk, key=None, **kw):
    e = sk.build(**kw)
    e.key = key
    return e


def underline(sk, x0, x1, y, color=INK, width=6):
    sk.stroke(wobble((x0, y), (x1, y), 2.5, overshoot=10), width, color)


def arrow(sk, p0, p1, color=INK, width=6, curve=0.0, head=26):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ctrl = (mx - dy * curve, my + dx * curve)
    pts = bezier(p0, ctrl, p1, 40)
    sk.stroke(pts, width, color)
    ex, ey = pts[-1]
    px, py = pts[-4]
    a = math.atan2(ey - py, ex - px)
    for s in (+1, -1):
        sk.stroke([(ex, ey), (ex - head * math.cos(a + s * 0.5), ey - head * math.sin(a + s * 0.5))], width, color)


def tbox(sk, s, x, y, size, color=INK, fname="hand", anchor="mm", maxw=None):
    if maxw:
        size = fit_size(s, size, maxw, fname)
    sk.text(s, x, y, size, C(color), fname, anchor)
    return size


def block(sk, x, y, w, h, color, label=None, size=76, tcol=(255, 255, 255)):
    for s in rect_strokes(x, y, w, h, 1.6):
        sk.stroke(s, 6, INK)
    sk.fill([(x + 5, y + 5), (x + w - 5, y + 6), (x + w - 6, y + h - 5), (x + 6, y + h - 6)], C(color), 0.92)
    if label:
        size = fit_size(label, size, w - 40)
        sk.text(label, x + w / 2, y + h / 2 + 2, size, tcol, "hand", "mm")


# ----------------------------------------------------------------- icons
def icon(sk, name, cx, cy, s=1.0, color="B"):
    c = C(color)
    r = 95 * s
    if name == "ss":
        x, y, w, h = cx - 1.3 * r, cy - 0.85 * r, 2.6 * r, 1.7 * r
        block(sk, x, y, w, h, (120, 170, 235))
        sk.text("SOCIAL SECURITY", cx, y + 0.35 * r, int(30 * s), INK, "hand", "mm")
        sk.stroke(wobble((x + 0.3 * r, cy + 0.15 * r), (x + w - 0.3 * r, cy + 0.15 * r), 1.0), 5, INK)
        sk.stroke(wobble((x + 0.3 * r, cy + 0.5 * r), (x + w - 0.9 * r, cy + 0.5 * r), 1.0), 5, INK)
        sk.fill_ellipse(x + w - 0.45 * r, cy + 0.45 * r, 0.25 * r, 0.25 * r, c)
    elif name == "medical":
        x, y = cx - r, cy - r
        sk.fill([(x + 6, y + 6), (x + 2 * r - 6, y + 6), (x + 2 * r - 6, y + 2 * r - 6), (x + 6, y + 2 * r - 6)], (255, 255, 255), 1.0, shade=False)
        for st in rect_strokes(x, y, 2 * r, 2 * r):
            sk.stroke(st, 7, INK)
        a, b = 0.28 * r, 0.75 * r
        cross = [(cx - a, cy - b), (cx + a, cy - b), (cx + a, cy - a), (cx + b, cy - a), (cx + b, cy + a), (cx + a, cy + a),
                 (cx + a, cy + b), (cx - a, cy + b), (cx - a, cy + a), (cx - b, cy + a), (cx - b, cy - a), (cx - a, cy - a)]
        sk.stroke(cross + [cross[0]], 6, INK)
        sk.fill(cross, c)
    elif name == "stairs":
        pts = []
        x0, y0 = cx - 1.2 * r, cy + 0.9 * r
        st = 0.48 * r
        x, y = x0, y0
        pts.append((x, y))
        for i in range(5):
            y -= st * 0.75
            pts.append((x, y))
            x += st
            pts.append((x, y))
        sk.stroke(pts, 7, INK)
        sk.fill(pts + [(x, y0)], c, 0.8)
        arrow(sk, (cx - 1.1 * r, cy - 0.4 * r), (cx + 0.6 * r, cy - 1.2 * r), C("R"), 6, -0.1)
    elif name == "person":
        sk.stroke(ellipse_pts(cx, cy - 0.6 * r, 0.35 * r, 0.38 * r), 7, INK)
        body = bezier((cx - 0.75 * r, cy + 0.95 * r), (cx - 0.7 * r, cy - 0.15 * r), (cx + 0.7 * r, cy - 0.15 * r), 40, (cx + 0.75 * r, cy + 0.95 * r))
        sk.stroke(body, 7, INK)
        sk.fill(body, c, 0.85)
        sk.fill_ellipse(cx, cy - 0.6 * r, 0.33 * r, 0.36 * r, (245, 214, 186), 0.9)
        sk.stroke(bezier((cx - 0.36 * r, cy - 0.78 * r), (cx, cy - 1.15 * r), (cx + 0.36 * r, cy - 0.78 * r)), 6, (150, 150, 150))
    elif name == "eye":
        top = bezier((cx - 1.2 * r, cy), (cx, cy - 1.0 * r), (cx + 1.2 * r, cy))
        bot = bezier((cx + 1.2 * r, cy), (cx, cy + 1.0 * r), (cx - 1.2 * r, cy))
        sk.stroke(top, 7, INK)
        sk.stroke(bot, 7, INK)
        sk.stroke(ellipse_pts(cx, cy, 0.42 * r, 0.42 * r), 6, INK)
        sk.fill_ellipse(cx, cy, 0.40 * r, 0.40 * r, c)
        sk.fill_ellipse(cx, cy, 0.16 * r, 0.16 * r, INK, 0.95)
    elif name == "plus":
        a, b = 0.3 * r, 0.95 * r
        cross = [(cx - a, cy - b), (cx + a, cy - b), (cx + a, cy - a), (cx + b, cy - a), (cx + b, cy + a), (cx + a, cy + a),
                 (cx + a, cy + b), (cx - a, cy + b), (cx - a, cy + a), (cx - b, cy + a), (cx - b, cy - a), (cx - a, cy - a)]
        sk.stroke(cross + [cross[0]], 7, INK)
        sk.fill(cross, c)
    elif name == "doc":
        x, y, w, h = cx - 0.75 * r, cy - r, 1.5 * r, 2 * r
        f = 0.4 * r
        pts = [(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h), (x, y)]
        sk.fill(pts[:-1], (255, 255, 255), 1.0, shade=False)
        sk.stroke(pts, 7, INK)
        sk.stroke([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], 6, INK)
        for i in range(4):
            yy = y + 0.65 * r + i * 0.33 * r
            sk.stroke(wobble((x + 0.25 * r, yy), (x + w - 0.25 * r - (0.3 * r if i == 3 else 0), yy), 1.0, overshoot=2), 6, c)
    elif name == "chart":
        x0, y0 = cx - 1.1 * r, cy + 0.9 * r
        sk.stroke(wobble((x0, cy - r), (x0, y0), 1.2), 7, INK)
        sk.stroke(wobble((x0, y0), (cx + 1.2 * r, y0), 1.2), 7, INK)
        for i, hh in enumerate([0.5, 0.9, 1.3]):
            bx = x0 + 0.25 * r + i * 0.65 * r
            sk.fill([(bx, y0 - 4), (bx + 0.45 * r, y0 - 4), (bx + 0.45 * r, y0 - hh * r), (bx, y0 - hh * r)], c)
        arrow(sk, (x0 + 0.1 * r, y0 - 0.5 * r), (cx + 1.1 * r, cy - 1.0 * r), C("G"), 7, -0.05)
    elif name == "house":
        x0, x1 = cx - 0.85 * r, cx + 0.85 * r
        yb, yw = cy + 0.95 * r, cy - 0.1 * r
        roof = [(cx - 1.15 * r, yw + 0.05 * r), (cx, cy - 1.0 * r), (cx + 1.15 * r, yw + 0.05 * r)]
        sk.fill(roof, C("R"))
        sk.stroke(roof + [roof[0]], 7, INK)
        walls = [(x0, yw), (x0, yb), (x1, yb), (x1, yw)]
        sk.fill(walls, (250, 240, 220), 1.0, shade=False)
        sk.stroke(walls, 7, INK)
        sk.fill([(cx - 0.2 * r, yb), (cx - 0.2 * r, cy + 0.35 * r), (cx + 0.2 * r, cy + 0.35 * r), (cx + 0.2 * r, yb)], c)
        sk.stroke([(cx - 0.2 * r, yb), (cx - 0.2 * r, cy + 0.35 * r), (cx + 0.2 * r, cy + 0.35 * r), (cx + 0.2 * r, yb)], 6, INK)
    elif name == "check":
        sk.stroke(ellipse_pts(cx, cy, r, r), 7, INK)
        sk.fill_ellipse(cx, cy, 0.95 * r, 0.95 * r, c, 0.85)
        sk.stroke([(cx - 0.5 * r, cy), (cx - 0.12 * r, cy + 0.42 * r), (cx + 0.55 * r, cy - 0.45 * r)], 16, (255, 255, 255))
    elif name == "shield":
        pts = [(cx, cy - 1.05 * r), (cx + 0.9 * r, cy - 0.7 * r)] + bezier((cx + 0.9 * r, cy - 0.7 * r), (cx + 0.9 * r, cy + 0.5 * r), (cx, cy + 1.05 * r), 20)[1:] + \
              bezier((cx, cy + 1.05 * r), (cx - 0.9 * r, cy + 0.5 * r), (cx - 0.9 * r, cy - 0.7 * r), 20)[1:] + [(cx, cy - 1.05 * r)]
        sk.fill(pts, c)
        sk.stroke(pts, 7, INK)
        sk.stroke([(cx - 0.4 * r, cy), (cx - 0.08 * r, cy + 0.35 * r), (cx + 0.45 * r, cy - 0.35 * r)], 14, (255, 255, 255))
    elif name == "down":
        pts = [(cx - 0.35 * r, cy - r), (cx + 0.35 * r, cy - r), (cx + 0.35 * r, cy + 0.1 * r), (cx + 0.8 * r, cy + 0.1 * r),
               (cx, cy + r), (cx - 0.8 * r, cy + 0.1 * r), (cx - 0.35 * r, cy + 0.1 * r)]
        sk.fill(pts, c)
        sk.stroke(pts + [pts[0]], 7, INK)
    elif name == "mail":
        x, y, w, h = cx - 1.2 * r, cy - 0.75 * r, 2.4 * r, 1.5 * r
        sk.fill([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], (255, 236, 180), 1.0)
        for st in rect_strokes(x, y, w, h):
            sk.stroke(st, 7, INK)
        sk.stroke([(x, y), (cx, cy + 0.15 * r), (x + w, y)], 7, INK)
        sk.fill_ellipse(cx, cy + 0.15 * r, 0.2 * r, 0.2 * r, C("R"))
    elif name == "bank":
        roof = [(cx - 1.2 * r, cy - 0.45 * r), (cx, cy - 1.1 * r), (cx + 1.2 * r, cy - 0.45 * r)]
        sk.fill(roof, c)
        sk.stroke(roof + [roof[0]], 7, INK)
        for i in range(4):
            px = cx - 0.8 * r + i * 0.53 * r
            sk.stroke(wobble((px, cy - 0.3 * r), (px, cy + 0.7 * r), 0.8, overshoot=1), 9, INK)
        sk.stroke(wobble((cx - 1.2 * r, cy + 0.85 * r), (cx + 1.2 * r, cy + 0.85 * r), 1.0), 9, INK)
    elif name == "calendar":
        x, y, w, h = cx - r, cy - r, 2 * r, 2 * r
        sk.fill([(x, y + 0.5 * r), (x + w, y + 0.5 * r), (x + w, y + h), (x, y + h)], (255, 255, 255), 1.0, shade=False)
        sk.fill([(x, y), (x + w, y), (x + w, y + 0.5 * r), (x, y + 0.5 * r)], C("R"))
        for st in rect_strokes(x, y, w, h):
            sk.stroke(st, 7, INK)
        for i in range(3):
            for j in range(3):
                sk.fill_ellipse(x + 0.45 * r + j * 0.55 * r, y + 0.85 * r + i * 0.4 * r, 0.1 * r, 0.1 * r, INK, 0.8)
    elif name == "coins":
        for i in range(4):
            yy = cy + 0.6 * r - i * 0.32 * r
            sk.fill_ellipse(cx, yy, 0.8 * r, 0.3 * r, C("Y"))
            sk.stroke(ellipse_pts(cx, yy, 0.8 * r, 0.3 * r, n=36), 6, INK)


# ----------------------------------------------------------------- templates
def t_hero(top, big, sub, color="R"):
    out = []
    bx, by, bw, bh = 520, 170, 880, 560
    sk = Sketch()
    for i, n in enumerate("123"):
        x = 590 + i * 120
        sk.strokes(rect_strokes(x, 50, 90, 84, 1.2), 6)
        sk.text(n, x + 45, 94, 70, C("B"), "hand", "mm")
    out.append(el(sk, "hero-123"))
    sk = Sketch()
    sk.strokes(rect_strokes(bx, by, bw, bh, 2.2), 9)
    sk.text(top, CX, by + 160, 230, INK, "hand", "mm")
    out.append(el(sk, "hero-box"))
    sk = Sketch()
    sk.text(big, CX, by + 395, 250, C(color), "hand", "mm")
    for i in range(3):
        x0 = CX - 300 + i * 200
        sk.stroke(wobble((x0, by + 500), (x0 + 120, by + 500), 1.0, overshoot=3), 5, C(color))
    out.append(el(sk, "hero-big"))
    sk = Sketch()
    s = tbox(sk, sub, CX, by + bh + 95, 92, "B", maxw=1300)
    tw = text_size(sub, s)[0]
    underline(sk, CX - tw / 2, CX + tw / 2, by + bh + 160, C("B"), 7)
    out.append(el(sk, "hero-sub"))
    return out


def card(sk, cx, cy, title, val, color, w=640, h=250):
    tbox(sk, title, cx, cy - h / 2 - 70, 64, INK, maxw=w + 60)
    block(sk, cx - w / 2, cy - h / 2, w, h, color, val, 150)


def t_compare(left, right):
    out = []
    for i, (t, v, c) in enumerate([left, right]):
        sk = Sketch()
        card(sk, 520 + i * 880, 600, t, v, c)
        out.append(el(sk))
    sk = Sketch()
    sk.text("VS", CX, 600, 90, C("R"), "marker", "mm")
    out.insert(1, el(sk))
    return out


def t_split(left, right):
    out = []
    sk = Sketch()
    sk.stroke(wobble((CX, 200), (CX, 900), 3), 6, (150, 150, 150))
    out.append(el(sk))
    for i, (t, v, c) in enumerate([left, right]):
        cx = 500 + i * 920
        sk = Sketch()
        s = tbox(sk, t, cx, 330, 72, INK, maxw=720)
        tw = text_size(t, s)[0]
        underline(sk, cx - tw / 2, cx + tw / 2, 385, C(c), 6)
        out.append(el(sk))
        sk = Sketch()
        tbox(sk, v, cx, 600, 190, c, maxw=760)
        out.append(el(sk))
    return out


def load_photo(name, w, h):
    p = os.path.join(ASSETS, "photos", name + ".png")
    im = Image.open(p).convert("RGB")
    # cover-crop to w:h
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def photo_panel(name, w, h):
    """Photo with thin white border and soft drop shadow -> RGBA PIL image."""
    ph = load_photo(name, w, h)
    pad = 40
    canvas = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(sh).rectangle([pad + 10, pad + 16, pad + w + 10, pad + h + 16], fill=110)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    canvas.paste((0, 0, 0, 255), (0, 0), sh)
    canvas.paste(ph, (pad, pad))
    return canvas, pad


def t_photo(img, caption, side="right"):
    out = []
    pw, ph = 940, 640
    panel, pad = photo_panel(img, pw, ph)
    if side == "right":
        px, py = W - pw - 90 - pad, (H - ph) // 2 - pad + 20
        tx = 470
    else:
        px, py = 90 - pad, (H - ph) // 2 - pad + 20
        tx = W - 470
    sk = Sketch()
    sk.image(panel, px, py)
    e = el(sk, None, mode="slide", hand=False)
    out.append(e)
    # caption, wrapped into <=3 lines
    words = caption.split()
    lines, cur = [], ""
    for wd in words:
        if text_size((cur + " " + wd).strip(), 96)[0] > 700 and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    y0 = CY - (len(lines) - 1) * 62 + 10
    for i, ln in enumerate(lines):
        sk = Sketch()
        s = fit_size(ln, 96, 720)
        tw, th = text_size(ln, s)
        y = y0 + i * 124
        sk.fill([(tx - tw / 2 - 18, y - 30), (tx + tw / 2 + 18, y - 38), (tx + tw / 2 + 14, y + 44), (tx - tw / 2 - 14, y + 40)], C("Y"), 0.75)
        sk.text(ln, tx, y, s, INK, "hand", "mm")
        out.append(el(sk))
    return out


def t_warning(title, lines):
    out = []
    sk = Sketch()
    cx, cy, r = 470, 540, 230
    tri = [(cx, cy - r), (cx + r * 1.05, cy + r * 0.8), (cx - r * 1.05, cy + r * 0.8)]
    sk.stroke(tri + [tri[0]], 9, INK)
    sk.fill(tri, C("R"))
    sk.text("!", cx, cy + 40, 260, (255, 255, 255), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    s = tbox(sk, title, 1220, 330, 120, "R", maxw=900)
    tw = text_size(title, s)[0]
    underline(sk, 1220 - tw / 2, 1220 + tw / 2, 400, C("R"), 8)
    out.append(el(sk))
    for i, ln in enumerate(lines):
        sk = Sketch()
        sk.fill_ellipse(820, 540 + i * 140, 16, 16, INK, 0.95)
        s = fit_size(ln, 84, 820)
        sk.text(ln, 860, 540 + i * 140, s, INK, "hand", "lm")
        out.append(el(sk))
    return out


def t_icons(items):
    out = []
    n = len(items)
    xs = [CX + (i - (n - 1) / 2) * 580 for i in range(n)]
    for x, (name, label, c) in zip(xs, items):
        sk = Sketch()
        icon(sk, name, x, 450, 1.9, c)
        out.append(el(sk))
        sk = Sketch()
        s = tbox(sk, label, x, 800, 76, c, maxw=540)
        out.append(el(sk))
    return out


def t_book(title, sub):
    out = []
    sk = Sketch()
    x, y, w, h = 330, 170, 560, 720
    pages = [(x + 20, y - 20), (x + w + 20, y - 20), (x + w + 20, y + h - 20)]
    sk.stroke(pages, 7, INK)
    sk.fill([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], C("B"))
    sk.strokes(rect_strokes(x, y, w, h, 1.5), 8)
    sk.stroke(wobble((x + 50, y), (x + 50, y + h), 1.0, overshoot=0), 6, INK)
    sk.fill([(x + 90, y + 60), (x + w - 50, y + 60), (x + w - 50, y + 400), (x + 90, y + 400)], (235, 242, 255), 0.95)
    for i, t in enumerate(title):
        sk.text(t, x + 90 + (w - 140) / 2, y + 140 + i * 120, fit_size(t, 100, w - 180), INK, "hand", "mm")
    sk.stroke(wobble((x + 110, y + 350), (x + w - 70, y + 350), 1.0), 7, C("R"))
    for j in range(2):
        sk.fill([(x + 70, y + 560 + j * 60), (x + w - 30, y + 560 + j * 60), (x + w - 30, y + 590 + j * 60), (x + 70, y + 590 + j * 60)], C("R"))
    scx, scy, R1, R2 = x + w / 2 + 20, y + 605, 46, 19
    star = [(scx + (R1 if k % 2 == 0 else R2) * math.cos(-math.pi / 2 + k * math.pi / 5), scy + (R1 if k % 2 == 0 else R2) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]
    sk.fill(star, (255, 255, 255), 1.0, shade=False)
    sk.stroke(star + [star[0]], 4, INK)
    out.append(el(sk))
    for i, c in enumerate("BRY"):
        sk = Sketch()
        sk.fill([(x + w + 50, y + 120 + i * 130), (x + w + 110, y + 120 + i * 130), (x + w + 110, y + 210 + i * 130), (x + w + 50, y + 210 + i * 130)], C(c))
        sk.strokes(rect_strokes(x + w + 50, y + 120 + i * 130, 60, 90, 1.0), 5)
        out.append(el(sk))
    sk = Sketch()
    s = tbox(sk, sub, 1460, 540, 110, "R", maxw=700)
    tw = text_size(sub, s)[0]
    underline(sk, 1460 - tw / 2, 1460 + tw / 2, 615, C("B"), 8)
    out.append(el(sk))
    return out


def t_numlist(items, start=1):
    out = []
    n = len(items)
    gap = min(150, 760 / max(1, n))
    y0 = CY - (n - 1) * gap / 2
    for i, it in enumerate(items):
        y = y0 + i * gap
        sk = Sketch()
        c = ["B", "R", "G", "B", "R"][(start + i - 1) % 5]
        sk.fill_ellipse(560, y, 52, 52, C(c))
        sk.stroke(ellipse_pts(560, y, 54, 54), 6, INK)
        sk.text(str(start + i), 560, y + 3, 70, (255, 255, 255), "hand", "mm")
        sk.text(it, 650, y + 2, fit_size(it, 84, 900), INK, "hand", "lm")
        out.append(el(sk))
    return out


def t_checklist(title, items, stamp=None):
    out = []
    x, y, w = 420, 300, 1080
    rh = 150
    sk = Sketch()
    sk.text(title, x, 200, 96, INK, "hand", "lm")
    out.append(el(sk, "cl-title-" + title))
    sk = Sketch()
    n = len(items)
    sk.strokes(rect_strokes(x, y, w, rh * n, 1.6), 8)
    for i in range(1, n):
        sk.stroke(wobble((x, y + i * rh), (x + w, y + i * rh), 1.2, overshoot=2), 6)
    sk.stroke(wobble((x + 150, y), (x + 150, y + rh * n), 1.2, overshoot=2), 6)
    for i in range(n):
        sk.strokes(rect_strokes(x + 45, y + i * rh + 40, 70, 70, 1.0), 6)
    out.append(el(sk, f"cl-grid-{n}"))
    if stamp:
        sk = Sketch()
        sx, sy = x + w + 110, 190
        sk.fill([(sx - 140, sy - 20), (sx + 120, sy - 55), (sx + 135, sy + 40), (sx - 125, sy + 75)], (255, 255, 255), 1.0, shade=False)
        sk.stroke([(sx - 140, sy - 20), (sx + 120, sy - 55), (sx + 135, sy + 40), (sx - 125, sy + 75), (sx - 140, sy - 20)], 8, C("R"))
        sk.text(stamp, sx, sy + 12, 74, C("R"), "marker", "mm")
        out.append(el(sk, "cl-stamp-" + stamp))
    for i, it in enumerate(items):
        if not it:
            continue
        sk = Sketch()
        cy = y + i * rh + rh / 2
        sk.stroke([(x + 50, cy - 2), (x + 78, cy + 30), (x + 130, cy - 45)], 12, C("G"))
        sk.text(it, x + 190, cy + 4, fit_size(it, 74, w - 230), INK, "hand", "lm")
        out.append(el(sk, f"cl-item-{i}-{it}"))
    return out


def t_doc(title, sub, stamp):
    out = []
    sk = Sketch()
    x, y, w, h = 560, 120, 800, 860
    f = 120
    pts = [(x, y), (x + w - f, y), (x + w, y + f), (x + w, y + h), (x, y + h), (x, y)]
    sk.fill(pts[:-1], (255, 255, 255), 1.0, shade=False)
    sk.stroke(pts, 8, INK)
    sk.stroke([(x + w - f, y), (x + w - f, y + f), (x + w, y + f)], 7, INK)
    out.append(el(sk))
    sk = Sketch()
    sk.text(title, x + w / 2 - 30, y + 150, fit_size(title, 120, w - 200), INK, "hand", "mm")
    sk.text(sub, x + w / 2, y + 290, fit_size(sub, 110, w - 120), C("B"), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    for i in range(5):
        yy = y + 420 + i * 70
        sk.stroke(wobble((x + 80, yy), (x + w - 80 - (200 if i == 4 else 0), yy), 1.0, overshoot=2), 6, (140, 140, 140))
    out.append(el(sk))
    sk = Sketch()
    sx, sy = x + w - 140, y + h - 150
    box = [(sx - 260, sy - 10), (sx + 210, sy - 90), (sx + 235, sy + 30), (sx - 235, sy + 110)]
    sk.stroke(box + [box[0]], 9, C("R"))
    sk.text(stamp, sx - 12, sy + 12, fit_size(stamp, 80, 420, "marker"), C("R"), "marker", "mm")
    out.append(el(sk))
    return out


def t_bignum(value, label, color="B", note=None):
    out = []
    sk = Sketch()
    s = tbox(sk, label, CX, 300, 76, INK, maxw=1500)
    out.append(el(sk))
    sk = Sketch()
    s = fit_size(value, 260, 1600)
    tw, th = text_size(value, s)
    sk.text(value, CX, 560, s, C(color), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.stroke(bezier((CX - tw / 2 - 20, 720), (CX, 690), (CX + tw / 2 + 20, 712), 40), 9, C(color))
    sk.stroke(bezier((CX - tw / 2 + 40, 750), (CX, 726), (CX + tw / 2 - 30, 744), 40), 6, C(color))
    out.append(el(sk))
    if note:
        sk = Sketch()
        tbox(sk, note, CX, 850, 62, (90, 90, 90), maxw=1500)
        out.append(el(sk))
    return out


def t_timeline(points, labels):
    out = []
    n = len(points)
    x0, x1, y = 260, 1660, 600
    sk = Sketch()
    arrow(sk, (x0 - 60, y), (x1 + 120, y), INK, 8, 0.0, 34)
    out.append(el(sk, f"tl-axis"))
    xs = [x0 + (x1 - x0) * (i / (n - 1)) for i in range(n)]
    for i, ((a, b), x) in enumerate(zip(points, xs)):
        sk = Sketch()
        c = C("R") if i == n - 1 else C("B")
        sk.fill_ellipse(x, y, 26, 26, c)
        sk.stroke(ellipse_pts(x, y, 28, 28), 6)
        sk.text(a, x, y + 100, fit_size(a, 80, 380), INK, "hand", "mm")
        if b:
            sk.text(b, x, y + 185, fit_size(b, 62, 380), c, "hand", "mm")
        out.append(el(sk, f"tl-pt-{a}-{b}-{i}"))
    if labels and labels[0]:
        a_end = xs[-1] if (len(labels) < 2 or not labels[1]) else xs[-2]
        sk = Sketch()
        sk.stroke(bezier((xs[0], y - 60), (xs[0], y - 120), ((xs[0] + a_end) / 2, y - 120), 20) +
                  bezier(((xs[0] + a_end) / 2, y - 120), (a_end, y - 120), (a_end, y - 60), 20)[1:], 7, C("B"))
        lw = (a_end - xs[0] + 200) if (len(labels) < 2 or not labels[1]) else (a_end - xs[0] - 40)
        sk.text(labels[0], (xs[0] + a_end) / 2, y - 190, fit_size(labels[0], 80, lw), C("B"), "hand", "mm")
        out.append(el(sk, "tl-lab0-" + labels[0]))
    if len(labels) > 1 and labels[1]:
        a0, a1 = xs[-2], xs[-1]
        sk = Sketch()
        sk.stroke(bezier((a0 + 20, y - 60), (a0 + 20, y - 120), ((a0 + a1) / 2, y - 120), 20) +
                  bezier(((a0 + a1) / 2, y - 120), (a1, y - 120), (a1, y - 60), 20)[1:], 7, C("R"))
        sk.text(labels[1], (a0 + a1) / 2 + 10, y - 190, fit_size(labels[1], 70, a1 - a0 - 40), C("R"), "hand", "mm")
        out.append(el(sk, "tl-lab1-" + labels[1]))
    return out


def t_ceiling(old, new, pct):
    out = []
    sk = Sketch()
    icon(sk, "person", 560, 800, 1.7, "B")
    out.append(el(sk))
    sk = Sketch()
    for i in range(8):
        xa = 260 + i * 160
        sk.stroke([(xa, 620), (xa + 90, 620)], 7, (150, 150, 150))
    sk.text(old, 1640, 620, 80, (150, 150, 150), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.stroke(wobble((240, 400), (1500, 400), 2.0), 10, C("B"))
    sk.text(new, 1640, 400, 90, C("B"), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    arrow(sk, (1150, 605), (1150, 420), C("G"), 8, 0, 30)
    sk.text(pct, 1300, 510, 100, C("G"), "hand", "mm")
    out.append(el(sk))
    return out


def t_title(n, text, color="B"):
    out = []
    sk = Sketch()
    sk.fill_ellipse(CX, 360, 130, 130, C(color))
    sk.stroke(ellipse_pts(CX, 360, 134, 134), 9)
    sk.text(n, CX, 368, 190, (255, 255, 255), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    s = fit_size(text, 150, 1600)
    tw = text_size(text, s)[0]
    sk.text(text, CX, 640, s, INK, "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.stroke(bezier((CX - tw / 2, 745), (CX, 715), (CX + tw / 2, 740), 40), 10, C(color))
    out.append(el(sk))
    return out


def t_table(head, rows, hl=None):
    out = []
    cols = [k for k, h in enumerate(head)]
    ncol = len([h for h in head if h]) or len(head)
    widths = [520, 460, 460][:len(head)]
    if not head[-1] and all(not r[-1] for r in rows):
        widths = widths[:-1]
        head = head[:-1]
        rows = [r[:-1] for r in rows]
    tw = sum(widths)
    x0 = CX - tw / 2
    rh = 150
    y0 = 230
    sk = Sketch()
    sk.fill([(x0, y0), (x0 + tw, y0), (x0 + tw, y0 + rh), (x0, y0 + rh)], (225, 232, 245), 1.0)
    sk.strokes(rect_strokes(x0, y0, tw, rh, 1.4), 8)
    xx = x0
    for wdt, h in zip(widths, head):
        sk.text(h, xx + wdt / 2, y0 + rh / 2 + 4, fit_size(h, 72, wdt - 40), INK, "hand", "mm")
        xx += wdt
    out.append(el(sk, "tbl-" + "|".join(head)))
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        sk = Sketch()
        if hl == i:
            sk.fill([(x0 + 8, y + 10), (x0 + tw - 8, y + 6), (x0 + tw - 6, y + rh - 8), (x0 + 6, y + rh - 10)], C("Y"), 0.55)
        sk.stroke(wobble((x0, y + rh), (x0 + tw, y + rh), 1.0, overshoot=2), 6)
        sk.stroke(wobble((x0, y), (x0, y + rh), 1.0, overshoot=1), 6)
        sk.stroke(wobble((x0 + tw, y), (x0 + tw, y + rh), 1.0, overshoot=1), 6)
        xx = x0
        for j, (wdt, c) in enumerate(zip(widths, r)):
            colr = INK if j == 0 else (C("B") if j == 1 else C("R"))
            sk.text(c, xx + wdt / 2, y + rh / 2 + 4, fit_size(c, 84, wdt - 40), colr, "hand", "mm")
            xx += wdt
        key = f"tbl-row-{i}-{'|'.join(r)}" + ("-hl" if hl == i else "")
        out.append(el(sk, key))
    return out


def t_pie(pct, label, color="B"):
    out = []
    cx, cy, r = 640, 540, 300
    sk = Sketch()
    sk.stroke(ellipse_pts(cx, cy, r, r), 9)
    out.append(el(sk))
    sk = Sketch()
    a0 = -math.pi / 2
    a1 = a0 + 2 * math.pi * pct
    wedge = [(cx, cy)] + [(cx + (r - 8) * math.cos(t), cy + (r - 8) * math.sin(t)) for t in np.linspace(a0, a1, 80)]
    sk.fill(wedge, C(color), direction=(0.3, 1))
    sk.stroke([(cx, cy - r), (cx, cy), (cx + r * math.cos(a1), cy + r * math.sin(a1))], 7)
    out.append(el(sk))
    sk = Sketch()
    sk.text(f"{int(round(pct * 100))}%", 1360, 420, 230, C(color), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    words = label.split()
    half = (len(words) + 1) // 2
    for i, ln in enumerate([" ".join(words[:half]), " ".join(words[half:])]):
        sk.text(ln, 1360, 640 + i * 100, fit_size(ln, 78, 820), INK, "hand", "mm")
    out.append(el(sk))
    return out


def t_stack(blocks, ghost=None, total=None, tag=None):
    out = []
    bw, bh = 660, 165
    bx = 470 if total else CX - bw / 2
    nb = len(blocks) + len(ghost or [])
    ybase = min(960, CY + nb * bh / 2 + 60)
    if tag:
        sk = Sketch()
        tbox(sk, tag, bx + bw / 2, ybase - bh * (len(blocks) + len(ghost or [])) - 90, 76, "B", maxw=900)
        out.append(el(sk, "stk-tag-" + tag))
    for i, (lab, c) in enumerate(blocks):
        sk = Sketch()
        y = ybase - bh * (i + 1)
        block(sk, bx, y, bw, bh - 8, c, lab, 112)
        out.append(el(sk, f"stk-{i}-{lab}"))
    for j, g in enumerate(ghost or []):
        i = len(blocks) + j
        y = ybase - bh * (i + 1)
        sk = Sketch()
        for k in range(7):
            xa = bx + k * (bw / 7)
            sk.stroke([(xa, y), (xa + bw / 14, y)], 6, (150, 150, 150))
            sk.stroke([(xa, y + bh - 8), (xa + bw / 14, y + bh - 8)], 6, (150, 150, 150))
        sk.stroke([(bx, y), (bx, y + bh - 8)], 6, (150, 150, 150))
        sk.stroke([(bx + bw, y), (bx + bw, y + bh - 8)], 6, (150, 150, 150))
        sk.text(g, bx + bw / 2, y + bh / 2, 90, (150, 150, 150), "hand", "mm")
        out.append(el(sk))
    if total:
        sk = Sketch()
        ty = ybase - bh * len(blocks) / 2
        sk.stroke(bezier((bx + bw + 60, ybase - bh * len(blocks) + 10), (bx + bw + 130, ty), (bx + bw + 60, ybase - 10), 30), 7)
        sk.text("= " + total, bx + bw + 160, ty, 170, C("G"), "hand", "lm")
        out.append(el(sk))
    return out


def t_equation(parts, result, color="B"):
    out = []
    sizes = 120
    widths = [text_size(p, sizes)[0] + 50 for p in parts]
    tot = sum(widths)
    if tot > 1700:
        sizes = int(sizes * 1700 / tot)
        widths = [text_size(p, sizes)[0] + 40 for p in parts]
        tot = sum(widths)
    x = CX - tot / 2
    for p, wdt in zip(parts, widths):
        sk = Sketch()
        sk.text(p, x + wdt / 2, 420, sizes, INK if p not in "+-x=" else C("R"), "hand", "mm")
        out.append(el(sk))
        x += wdt
    sk = Sketch()
    s = fit_size(result, 250, 1400)
    tw = text_size(result, s)[0]
    sk.text(result, CX, 680, s, C(color), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.stroke(wobble((CX - tw / 2 - 20, 820), (CX + tw / 2 + 20, 815), 2), 9, C(color))
    sk.stroke(wobble((CX - tw / 2, 845), (CX + tw / 2, 842), 2), 6, C(color))
    out.append(el(sk))
    return out


def t_calendar(month, day, note):
    out = []
    sk = Sketch()
    x, y, w, h = 300, 200, 560, 640
    sk.fill([(x, y + 160), (x + w, y + 160), (x + w, y + h), (x, y + h)], (255, 255, 255), 1.0, shade=False)
    sk.fill([(x, y), (x + w, y), (x + w, y + 160), (x, y + 160)], C("R"))
    sk.strokes(rect_strokes(x, y, w, h, 1.5), 9)
    sk.stroke(wobble((x, y + 160), (x + w, y + 160), 1.0, overshoot=1), 7)
    for i in range(2):
        rx = x + 150 + i * 260
        sk.stroke(ellipse_pts(rx, y - 10, 20, 40, -math.pi / 2 - 0.3, math.pi / 2 + 0.3), 7)
    sk.text(month, x + w / 2, y + 85, 110, (255, 255, 255), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.text(day, x + w / 2, y + 410, fit_size(day, 280, w - 80), INK, "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.stroke(ellipse_pts(x + w / 2, y + 410, 230, 150), 7, C("R"))
    out.append(el(sk))
    words = note.split()
    lines, cur = [], ""
    for wd in words:
        if text_size((cur + " " + wd).strip(), 80)[0] > 760 and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    lines.append(cur)
    for i, ln in enumerate(lines):
        sk = Sketch()
        sk.text(ln, 1000, 540 - (len(lines) - 1) * 55 + i * 110, fit_size(ln, 80, 820), C("B") if i == 0 else INK, "hand", "lm")
        out.append(el(sk))
    return out


def t_rules(items, show):
    out = []
    sk = Sketch()
    sk.text("3 RULES", CX, 190, 120, C("R"), "hand", "mm")
    sk.stroke(wobble((CX - 220, 262), (CX + 220, 258), 2), 8, C("R"))
    out.append(el(sk, "rules-title"))
    for i, it in enumerate(items[:show]):
        sk = Sketch()
        y = 400 + i * 190
        sk.fill_ellipse(470, y, 60, 60, C(["B", "G", "R"][i]))
        sk.stroke(ellipse_pts(470, y, 62, 62), 7)
        sk.text(str(i + 1), 470, y + 4, 84, (255, 255, 255), "hand", "mm")
        sk.text(it, 580, y + 4, fit_size(it, 92, 1150), INK, "hand", "lm")
        out.append(el(sk, f"rule-{i}-{it}"))
    return out


def t_bar(start, end, label, color="R", fill=0.0):
    out = []
    x0, x1, y0, y1 = 300, 1620, 430, 650
    sk = Sketch()
    sk.text("$6,000", x0, y0 - 70, 90, C("G"), "hand", "mm")
    sk.text("$0", x1, y0 - 70, 90, (150, 150, 150), "hand", "mm")
    out.append(el(sk, "bar-top"))
    sk = Sketch()
    sk.strokes(rect_strokes(x0, y0, x1 - x0, y1 - y0, 1.8), 8)
    out.append(el(sk, "bar-box"))
    sk = Sketch()
    sk.text(start, x0, y1 + 90, 84, INK, "hand", "mm")
    sk.text(end, x1, y1 + 90, 84, INK, "hand", "mm")
    sk.stroke([(x0, y1), (x0, y1 + 30)], 7)
    sk.stroke([(x1, y1), (x1, y1 + 30)], 7)
    out.append(el(sk, "bar-ends"))
    if fill > 0:
        sk = Sketch()
        sk.fill([(x0 + 6, y0 + 6), (x1 - 6, y1 - 6), (x0 + 6, y1 - 6)], C("G"), 0.9, direction=(1, 0))
        sk.stroke(wobble((x0, y0), (x1, y1), 2.0), 8, C("R"))
        out.append(el(sk))
    sk = Sketch()
    tbox(sk, label, CX, 880, 84, color, maxw=1500)
    out.append(el(sk, "bar-lab-" + label))
    return out


def t_calc(lines, result=None):
    out = []
    x0, x1 = 520, 1400
    y = 230
    for i, ln in enumerate(lines):
        parts = re.split(r"\s{2,}", ln.strip())
        sk = Sketch()
        if len(parts) >= 2:
            sk.text(parts[0], x0, y, 88, INK, "hand", "lm")
            sk.text(parts[-1], x1, y, 88, C("B"), "hand", "rm")
        else:
            sk.text(parts[0], x0, y, 88, INK, "hand", "lm")
        out.append(el(sk))
        y += 130
    if result:
        sk = Sketch()
        sk.stroke(wobble((x0 - 20, y - 50), (x1 + 20, y - 54), 1.5), 8)
        out.append(el(sk))
        sk = Sketch()
        sk.text("= " + result, x1, y + 80, 170, C("G"), "hand", "rm")
        out.append(el(sk))
    return out


def t_stairs(steps, note):
    out = []
    n = len(steps)
    x0, y0 = 260, 860
    sw, sh = 200, 88
    cols = [(60, 120, 220), (40, 98, 205), (120, 90, 190), (170, 70, 150), (200, 60, 90), (214, 50, 50), (190, 30, 30)]
    sk = Sketch()
    pts = [(x0, y0)]
    x, y = x0, y0
    for i in range(n):
        y -= sh
        pts.append((x, y))
        x += sw
        pts.append((x, y))
    sk.stroke(pts, 9)
    sk.stroke(wobble((x0, y0), (x, y0), 1.5), 8)
    sk.stroke(wobble((x, y0), (x, y), 1.5), 8)
    out.append(el(sk, "stairs"))
    for i, s in enumerate(steps):
        sk = Sketch()
        sx = x0 + i * sw
        sy = y0 - (i + 1) * sh
        sk.fill([(sx + 6, sy + 6), (sx + sw - 6, sy + 6), (sx + sw - 6, y0 - 6), (sx + 6, y0 - 6)], cols[i % len(cols)], 0.85, direction=(0, 1))
        sk.text(s, sx + sw / 2, sy - 46, 70, cols[i % len(cols)], "hand", "mm")
        out.append(el(sk, f"step-{i}"))
    sk = Sketch()
    tbox(sk, note, CX, 960, 60, INK, maxw=1500)
    out.append(el(sk))
    return out


def t_range(rate, lo, hi, who, color="B"):
    out = []
    x0, x1, y = 300, 1620, 560
    sk = Sketch()
    sk.text(rate, CX, 300, 170, C(color), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    sk.fill([(x0, y - 45), (x1, y - 45), (x1, y + 45), (x0, y + 45)], C(color), 0.9)
    sk.strokes(rect_strokes(x0, y - 45, x1 - x0, 90, 1.4), 8)
    if lo:
        sk.fill_ellipse(x0 + 260, y, 34, 34, (255, 255, 255))
        sk.stroke(ellipse_pts(x0 + 260, y, 34, 34), 6)
    out.append(el(sk))
    sk = Sketch()
    sk.text(lo or "$0", x0 + (260 if lo else 0), y + 130, 90, INK, "hand", "mm")
    sk.text(hi, x1, y + 130, 100, C("R"), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    a = x0 + (260 if lo else 0)
    sk.stroke(bezier((a, y + 220), (a, y + 260), ((a + x1) / 2, y + 260), 20) + bezier(((a + x1) / 2, y + 260), (x1, y + 260), (x1, y + 220), 20)[1:], 7, C("G"))
    sk.text(who, (a + x1) / 2, y + 340, fit_size(who, 84, 1100), C("G") if lo else INK, "hand", "mm")
    out.append(el(sk))
    return out


def t_arrowto(a, b):
    out = []
    for i, t in enumerate([a, b]):
        sk = Sketch()
        cx = 470 + i * 980
        c = "B" if i == 0 else "G"
        s = fit_size(t, 90, 600)
        tw, th = text_size(t, s)
        block(sk, cx - tw / 2 - 50, 470, tw + 100, 180, c, t, s)
        out.append(el(sk))
        if i == 0:
            sk = Sketch()
            arrow(sk, (cx + tw / 2 + 80, 520), (1450 - 340, 520), C("R"), 9, -0.25, 36)
            out.append(el(sk))
    return out


def t_lookback(a, b):
    out = []
    for i, t in enumerate([a, b]):
        sk = Sketch()
        cx = 480 + i * 960
        icon(sk, "doc" if i == 0 else "medical", cx, 560, 1.7, "B" if i == 0 else "R")
        sk.text(t, cx, 820, fit_size(t, 84, 640), INK, "hand", "mm")
        out.append(el(sk))
    sk = Sketch()
    arrow(sk, (1300, 330), (640, 330), C("R"), 9, 0.25, 36)
    sk.text("2-YEAR LOOKBACK", CX, 160, 96, C("R"), "hand", "mm")
    out.insert(1, el(sk))
    return out


def cylinder(sk, cx, cy, w, h, color, label):
    top = ellipse_pts(cx, cy - h / 2, w / 2, 34, n=50)
    body = [(cx - w / 2, cy - h / 2)] + [(cx + w / 2 * math.cos(t), cy + h / 2 + 34 * math.sin(t)) for t in np.linspace(math.pi, 0, 40)] + [(cx + w / 2, cy - h / 2)]
    sk.fill(body, C(color))
    sk.stroke(body, 8)
    sk.stroke(top, 8)
    sk.fill_ellipse(cx, cy - h / 2, w / 2 - 4, 30, (235, 240, 250), 0.95)
    s = fit_size(label, 80, w - 30)
    sk.text(label, cx, cy + 30, s, (255, 255, 255), "hand", "mm")


def t_flow(a, b, label):
    out = []
    sk = Sketch()
    cylinder(sk, 470, 580, 460, 300, "B", a)
    out.append(el(sk))
    sk = Sketch()
    arrow(sk, (760, 580), (1150, 580), C("R"), 12, 0.0, 40)
    tbox(sk, label, 955, 330, 64, "R", maxw=700)
    out.append(el(sk))
    sk = Sketch()
    cylinder(sk, 1450, 580, 460, 300, "G", b)
    out.append(el(sk))
    return out


def t_rates(items, note):
    out = []
    n = len(items)
    for i, (r, c) in enumerate(items):
        sk = Sketch()
        cx = CX + (i - (n - 1) / 2) * 480
        sk.fill_ellipse(cx, 500, 170, 170, C(c))
        sk.stroke(ellipse_pts(cx, 500, 174, 174), 9)
        sk.text(r, cx, 508, 140, (255, 255, 255), "hand", "mm")
        out.append(el(sk))
    sk = Sketch()
    tbox(sk, note, CX, 820, 84, INK, maxw=1500)
    out.append(el(sk))
    return out


def t_gifts(amount, n=3):
    out = []
    sk = Sketch()
    s = tbox(sk, amount, CX, 190, 110, "B", maxw=1200)
    sk.fill([(CX - 160, 270), (CX + 160, 270), (CX + 160, 380), (CX - 160, 380)], C("B"))
    sk.strokes(rect_strokes(CX - 160, 270, 320, 110, 1.4), 7)
    sk.text("PER PERSON", CX, 327, 52, (255, 255, 255), "hand", "mm")
    out.append(el(sk))
    for i in range(n):
        cx = CX + (i - (n - 1) / 2) * 520
        sk = Sketch()
        sk.stroke(wobble((CX, 380), (cx, 640), 1.5), 6, C("R"))
        sk.fill([(cx - 120, 680), (cx + 120, 680), (cx + 120, 860), (cx - 120, 860)], C("Y"))
        sk.strokes(rect_strokes(cx - 120, 680, 240, 180, 1.0), 7)
        sk.fill([(cx - 140, 640), (cx + 140, 640), (cx + 140, 690), (cx - 140, 690)], C("R"))
        sk.strokes(rect_strokes(cx - 140, 640, 280, 50, 1.0), 7)
        sk.fill([(cx - 18, 690), (cx + 18, 690), (cx + 18, 860), (cx - 18, 860)], C("R"))
        sk.stroke(bezier((cx, 640), (cx - 70, 560), (cx - 10, 640)), 6, C("R"))
        sk.stroke(bezier((cx, 640), (cx + 70, 560), (cx + 10, 640)), 6, C("R"))
        out.append(el(sk))
    return out


def t_never(items):
    out = []
    sk = Sketch()
    sk.text("THE IRS WILL NEVER:", CX, 200, 110, C("R"), "hand", "mm")
    sk.stroke(wobble((CX - 560, 272), (CX + 560, 268), 2), 8, C("R"))
    out.append(el(sk))
    for i, it in enumerate(items):
        sk = Sketch()
        y = 420 + i * 190
        sk.stroke([(430, y - 45), (520, y + 45)], 14, C("R"))
        sk.stroke([(520, y - 45), (430, y + 45)], 14, C("R"))
        sk.text(it, 600, y + 4, fit_size(it, 96, 1100), INK, "hand", "lm")
        out.append(el(sk))
    return out


def t_end(title, sub):
    out = []
    sk = Sketch()
    tbox(sk, title, CX, 300, 170, "B", maxw=1500)
    out.append(el(sk))
    sk = Sketch()
    bx, by, bw, bh = CX - 330, 470, 660, 170
    sk.fill([(bx, by), (bx + bw, by), (bx + bw, by + bh), (bx, by + bh)], C("R"), 0.95)
    sk.strokes(rect_strokes(bx, by, bw, bh, 1.2), 8)
    sk.text("SUBSCRIBE", CX, by + bh / 2 + 4, 110, (255, 255, 255), "hand", "mm")
    out.append(el(sk))
    sk = Sketch()
    bc = (CX + 470, 555)
    bell = bezier((bc[0] - 60, bc[1] + 50), (bc[0] - 60, bc[1] - 90), (bc[0] + 60, bc[1] - 90), 30, (bc[0] + 60, bc[1] + 50))
    sk.fill(bell, C("Y"))
    sk.stroke(bell + [bell[0]], 8)
    sk.stroke(wobble((bc[0] - 80, bc[1] + 52), (bc[0] + 80, bc[1] + 52), 1), 8)
    sk.fill_ellipse(bc[0], bc[1] + 72, 16, 16, INK)
    out.append(el(sk))
    sk = Sketch()
    tbox(sk, sub, CX, 790, 80, INK, maxw=1500)
    out.append(el(sk))
    return out


TEMPLATES = {
    "hero": t_hero, "compare": t_compare, "split": t_split, "photo": t_photo, "warning": t_warning, "icons": t_icons,
    "book": t_book, "numlist": t_numlist, "checklist": t_checklist, "doc": t_doc, "bignum": t_bignum,
    "timeline": t_timeline, "ceiling": t_ceiling, "title": t_title, "table": t_table, "pie": t_pie, "stack": t_stack,
    "equation": t_equation, "calendar": t_calendar, "rules": t_rules, "bar": t_bar, "calc": t_calc, "stairs": t_stairs,
    "range": t_range, "arrowto": t_arrowto, "lookback": t_lookback, "flow": t_flow, "rates": t_rates, "gifts": t_gifts,
    "never": t_never, "end": t_end,
}


def build(v):
    kind, kw = v
    els = TEMPLATES[kind](**kw)
    for e in els:
        if not hasattr(e, "key"):
            e.key = None
    return els
