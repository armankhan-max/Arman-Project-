"""Drawing kit for the AI-future channel: flat, soft-gradient storybook illustration
(town streets, people, glowing AI orbs, cream "Back in the twenties" cards, navy data boards).

Everything is vector art drawn with skia, so frame N always renders the same.
"""
import math
import os
from contextlib import contextmanager

import numpy as np
import skia

W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")

# ------------------------------------------------------------------ palette
PAL = dict(
    navy="#111a3d", navy2="#1d2c5f", navy3="#26387a", ink="#1b2140", paper="#f4ecdc", paper2="#e9dfca",
    red="#e0483e", red2="#ff6b5b", amber="#f2b84b", gold="#ffd27a", blue="#7fd0ff", cyan="#56c8ff",
    slate="#5b6478", mauve="#8c7f9c", sand="#cbb79a", rust="#b5462f", teal="#2a7f83", orange="#e57b2e",
    grass="#7c8f6a", road="#6f7180", white="#ffffff", grey="#9aa0b2", dark="#0a0f24",
)

_tf, _fonts = {}, {}
FACES = dict(
    sans="Inter-Medium.otf", sans_r="Inter-Regular.otf", sans_sb="Inter-SemiBold.otf", sans_b="Inter-Bold.otf",
    sans_k="Inter-Black.otf", serif="PlayfairDisplay-Regular.ttf", serif_i="PlayfairDisplay-Italic.ttf",
    serif_b="PlayfairDisplay-Bold.ttf", cond="Anton-Regular.ttf",
)


def font(size, face="sans"):
    key = (face, round(size, 1))
    if key not in _fonts:
        if face not in _tf:
            _tf[face] = skia.Typeface.MakeFromFile(os.path.join(FONT_DIR, FACES[face]))
        f = skia.Font(_tf[face], size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _fonts[key] = f
    return _fonts[key]


# ------------------------------------------------------------------ math / easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in(t):
    t = clamp(t)
    return t * t * t


def ease_io(t):
    t = clamp(t)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def back_out(t, k=1.70158):
    t = clamp(t)
    return 1 + (k + 1) * (t - 1) ** 3 + k * (t - 1) ** 2


def prog(t, start, dur=0.5):
    """0 -> 1 progress of an animation that starts at `start` and lasts `dur`."""
    return clamp((t - start) / max(1e-6, dur))


def win(t, a, b, fade=0.35):
    """1 inside [a, b], fading in/out over `fade` seconds."""
    return smooth((t - a) / fade) * smooth((b - t) / fade)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def C(h, a=1.0):
    r, g, b = hexrgb(h)
    return skia.Color(r, g, b, int(clamp(a) * 255))


def mix(h1, h2, t):
    a, b = hexrgb(h1), hexrgb(h2)
    t = clamp(t)
    return "#%02x%02x%02x" % tuple(int(lerp(x, y, t)) for x, y in zip(a, b))


def P(color, a=1.0, stroke=None, cap=True):
    p = skia.Paint(AntiAlias=True, Color=C(color, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


@contextmanager
def xf(c, x=0, y=0, s=1.0, rot=0.0, alpha=1.0, sx=None, sy=None):
    if alpha < 1.0:
        c.saveLayerAlpha(None, int(clamp(alpha) * 255))
    else:
        c.save()
    c.translate(x, y)
    if rot:
        c.rotate(rot)
    if sx is not None or sy is not None:
        c.scale(sx if sx is not None else s, sy if sy is not None else s)
    elif s != 1.0:
        c.scale(s, s)
    try:
        yield
    finally:
        c.restore()


# ------------------------------------------------------------------ shapes
def rect(c, x, y, w, h, color, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(color, a))


def rrect(c, x, y, w, h, r, color, a=1.0, stroke=None):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), P(color, a, stroke))


def circle(c, x, y, r, color, a=1.0, stroke=None):
    c.drawCircle(x, y, r, P(color, a, stroke))


def line(c, x1, y1, x2, y2, color, w=3, a=1.0):
    c.drawLine(x1, y1, x2, y2, P(color, a, w))


def path(points, close=True):
    p = skia.Path()
    p.moveTo(*points[0])
    for q in points[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def poly(c, points, color, a=1.0, stroke=None):
    c.drawPath(path(points, stroke is None), P(color, a, stroke))


def linear(x1, y1, x2, y2, colors, pos=None, alphas=None):
    cols = [C(h, alphas[i] if alphas else 1.0) for i, h in enumerate(colors)]
    return skia.GradientShader.MakeLinear([skia.Point(x1, y1), skia.Point(x2, y2)], cols, pos)


def radial(x, y, r, colors, pos=None, alphas=None):
    cols = [C(h, alphas[i] if alphas else 1.0) for i, h in enumerate(colors)]
    return skia.GradientShader.MakeRadial(skia.Point(x, y), max(1, r), cols, pos)


def shade_rect(c, x, y, w, h, shader, a=1.0, r=0):
    p = skia.Paint(AntiAlias=True)
    p.setShader(shader)
    p.setAlphaf(clamp(a))
    if r:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), p)
    else:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), p)


def vgrad(c, x, y, w, h, top, bottom, a=1.0, r=0):
    shade_rect(c, x, y, w, h, linear(0, y, 0, y + h, [top, bottom]), a, r)


def glow(c, x, y, r, color, a=0.6):
    if a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True)
    p.setShader(radial(x, y, r, [color, color, color], [0, 0.35, 1], [a, a * 0.35, 0]))
    c.drawCircle(x, y, r, p)


def shadow_rrect(c, x, y, w, h, r, a=0.35, blur=24, dy=14):
    p = skia.Paint(AntiAlias=True, Color=C("#000000", a))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur / 2))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y + dy, w, h), r, r), p)


def blur_circle(c, x, y, r, color, a=0.5, blur=20):
    p = P(color, a)
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawCircle(x, y, r, p)


# ------------------------------------------------------------------ text
def text_w(s, size, face="sans"):
    return font(size, face).measureText(s)


def text(c, s, x, y, size, color="#ffffff", face="sans", align="center", a=1.0, spacing=0.0,
         shadow=0.0, stroke=None):
    if a <= 0.003 or not s:
        return
    f = font(size, face)
    if spacing:
        widths = [f.measureText(ch) + spacing * size for ch in s]
        total = sum(widths) - spacing * size
        x0 = x - total / 2 if align == "center" else x - total if align == "right" else x
        for ch, wd in zip(s, widths):
            text(c, ch, x0, y, size, color, face, "left", a, 0, shadow)
            x0 += wd
        return
    wdt = f.measureText(s)
    x0 = x - wdt / 2 if align == "center" else x - wdt if align == "right" else x
    blob = skia.TextBlob.MakeFromString(s, f)
    if shadow:
        sp = P("#000000", a * shadow)
        sp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.08))
        c.drawTextBlob(blob, x0, y + size * 0.05, sp)
    if stroke:
        c.drawTextBlob(blob, x0, y, P(stroke[0], a, stroke[1]))
    c.drawTextBlob(blob, x0, y, P(color, a))


def wrap(s, size, maxw, face="sans"):
    words, rows, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, size, face) <= maxw or not cur:
            cur = t
        else:
            rows.append(cur)
            cur = w_
    if cur:
        rows.append(cur)
    return rows


def para(c, s, x, y, size, maxw, color="#ffffff", face="sans", align="center", a=1.0, lh=1.25, shadow=0.0):
    rows = wrap(s, size, maxw, face)
    for i, r in enumerate(rows):
        text(c, r, x, y + i * size * lh, size, color, face, align, a, shadow=shadow)
    return len(rows) * size * lh


def typewriter(s, p):
    n = int(round(len(s) * clamp(p)))
    return s[:n]


def fmt_int(v):
    return f"{int(round(v)):,}"


# ------------------------------------------------------------------ skies & settings
SKIES = {
    "dawn": ("#2b3352", "#6b6d86", "#c3a99b"),
    "morning": ("#5f7697", "#9fb0c3", "#ddd5c6"),
    "noon": ("#7f97b4", "#b7c4cf", "#e6ddcb"),
    "grey": ("#5d6577", "#8d93a0", "#c9c4bb"),
    "dusk": ("#2c2b55", "#8a5a77", "#f0a066"),
    "night": ("#0b1130", "#18224d", "#2e3a6a"),
}


def sky(c, tod, y1=H, x=0, w=W):
    a, b, d = SKIES[tod]
    shade_rect(c, x, 0, w, y1, linear(0, 0, 0, y1, [a, b, d], [0, 0.55, 1]))


def stars(c, t, n=90, seed=3, y1=600, a=1.0):
    rng = np.random.default_rng(seed)
    xs, ys, rs, ph = rng.uniform(0, W, n), rng.uniform(0, y1, n) ** 1.0, rng.uniform(0.8, 2.4, n), rng.uniform(0, 6.3, n)
    for i in range(n):
        tw = 0.55 + 0.45 * math.sin(t * 1.3 + ph[i])
        circle(c, xs[i], ys[i] * (ys[i] / y1) ** 0.3, rs[i], "#ffffff", a * tw * (1 - ys[i] / y1 * 0.6))


def sun(c, x, y, r, color="#ffe3a8", a=1.0, halo="#ffd79a"):
    glow(c, x, y, r * 5, halo, 0.35 * a)
    glow(c, x, y, r * 2.2, halo, 0.5 * a)
    circle(c, x, y, r, color, a)


def moon(c, x, y, r, a=1.0, bg="#18224d"):
    glow(c, x, y, r * 4, "#9fb7ff", 0.25 * a)
    circle(c, x, y, r, "#e9ecf5", a)
    circle(c, x + r * 0.42, y - r * 0.18, r * 0.92, bg, a)


def hills(c, base, amp, color, seed=1, a=1.0, x0=0, x1=W, step=20):
    rng = np.random.default_rng(seed)
    f = rng.uniform(0.002, 0.006, 3)
    ph = rng.uniform(0, 6.3, 3)
    pts = [(x0, H + 10)]
    for x in range(int(x0), int(x1) + step, step):
        y = base - amp * (0.5 * math.sin(x * f[0] + ph[0]) + 0.3 * math.sin(x * f[1] + ph[1]) + 0.2 * math.sin(x * f[2] + ph[2]))
        pts.append((x, y))
    pts.append((x1, H + 10))
    poly(c, pts, color, a)


def skyline(c, base, color, seed=7, a=1.0, hmin=30, hmax=140, wmin=26, wmax=70, x0=0, x1=W, lights=None, t=0.0):
    rng = np.random.default_rng(seed)
    x = x0
    while x < x1:
        w_ = rng.uniform(wmin, wmax)
        h_ = rng.uniform(hmin, hmax)
        rect(c, x, base - h_, w_ - 3, h_ + 2, color, a)
        if lights:
            for yy in np.arange(base - h_ + 10, base - 8, 14):
                for xx in np.arange(x + 6, x + w_ - 9, 11):
                    v = rng.uniform()
                    if v < 0.33:
                        rect(c, xx, yy, 4, 6, lights, a * (0.5 + 0.5 * v * 3))
        x += w_


# ------------------------------------------------------------------ town pieces
HOUSE_COLS = ["#8d8fa6", "#a69aa8", "#b9ab95", "#7e8ea0", "#a3988a", "#9c8faa", "#b6a58e", "#8b9aa4"]
ROOF_COLS = ["#3f4660", "#4b3f55", "#5a4a48", "#36475a"]


def house(c, x, y, w, h, body="#8d8fa6", roof="#3f4660", win="#7fd0ff", win_a=1.0, door="#3a3550", t=0.0,
          seed=0, roof_h=None, lit=1.0, flat=False):
    """House whose bottom-left corner is (x, y)."""
    rh = roof_h if roof_h is not None else h * 0.45
    # body with subtle side shade
    rect(c, x, y - h, w, h, body)
    shade_rect(c, x, y - h, w, h, linear(x, 0, x + w, 0, ["#000000", "#000000"], None, [0.0, 0.14]))
    if flat:
        rect(c, x - w * 0.03, y - h - h * 0.06, w * 1.06, h * 0.08, roof)
    else:
        poly(c, [(x - w * 0.06, y - h), (x + w / 2, y - h - rh), (x + w * 1.06, y - h)], roof)
    # windows
    rng = np.random.default_rng(seed)
    cols = 2 if w > 60 else 1
    rows = 2 if h > 90 else 1
    ww, wh = w * 0.2, h * 0.2
    for r_ in range(rows):
        for k in range(cols):
            wx = x + w * (0.18 + 0.44 * k) if cols == 2 else x + w * 0.4
            wy = y - h + h * (0.14 + 0.42 * r_)
            if r_ == rows - 1 and k == 0 and rows > 1:
                continue  # door goes here
            flick = 0.85 + 0.15 * math.sin(t * (1.5 + rng.uniform()) + seed)
            if win_a * lit > 0.02:
                glow(c, wx + ww / 2, wy + wh / 2, ww * 1.6, win, 0.35 * win_a * lit * flick)
            rect(c, wx, wy, ww, wh, mix("#2b3148", win, win_a * lit * flick))
            rect(c, wx + ww / 2 - 1, wy, 2, wh, "#2b3148", 0.5)
    # door
    dx = x + w * (0.16 if cols == 2 else 0.12)
    rect(c, dx, y - h * 0.38, w * 0.2, h * 0.38, door)


def tree(c, x, y, s=1.0, color="#5e7454", trunk="#4a3b35", bare=False, a=1.0, fruit=None, sway=0.0):
    rect(c, x - 4 * s, y - 60 * s, 8 * s, 60 * s, trunk, a)
    if bare:
        for ang, ln in ((-35, 40), (30, 44), (-5, 52), (55, 30), (-60, 28)):
            r = math.radians(ang - 90 + sway)
            line(c, x, y - 52 * s, x + math.cos(r) * ln * s, y - 52 * s + math.sin(r) * ln * s, trunk, 4 * s, a)
        return
    cx, cy = x + sway * 0.6 * s, y - 92 * s
    circle(c, cx, cy, 42 * s, color, a)
    circle(c, cx - 24 * s, cy + 14 * s, 28 * s, mix(color, "#000000", 0.12), a)
    circle(c, cx + 18 * s, cy - 14 * s, 24 * s, mix(color, "#ffffff", 0.08), a)
    if fruit:
        for dx, dy in ((-14, -10), (12, 8), (22, -20), (-26, 14), (4, -28)):
            circle(c, cx + dx * s, cy + dy * s, 4 * s, fruit, a)


def lamp(c, x, y, s=1.0, on=1.0, color="#ffd9a0"):
    rect(c, x - 2.5 * s, y - 150 * s, 5 * s, 150 * s, "#2c3148")
    rrect(c, x - 9 * s, y - 162 * s, 18 * s, 14 * s, 4 * s, "#2c3148")
    if on > 0:
        glow(c, x, y - 150 * s, 90 * s, color, 0.45 * on)
        circle(c, x, y - 150 * s, 5 * s, color, on)


def datacenter(c, x, y, s=1.0, t=0.0, pulse=1.0, color="#4a5064", light="#56c8ff", red=0.0):
    """Windowless AI building. (x, y) = bottom centre."""
    w, h = 360 * s, 150 * s
    lc = mix(light, "#ff4b3e", red)
    glow(c, x, y - h * 0.6, 420 * s, lc, 0.18 * pulse)
    poly(c, [(x - w / 2 - 40 * s, y + 46 * s), (x - w / 2 - 6 * s, y - 6 * s), (x + w / 2 + 6 * s, y - 6 * s),
             (x + w / 2 + 40 * s, y + 46 * s)], mix(color, "#000000", 0.35))
    rect(c, x - w / 2, y - h, w, h, color)
    shade_rect(c, x - w / 2, y - h, w, h, linear(0, y - h, 0, y, ["#ffffff", "#000000"], None, [0.06, 0.18]))
    rect(c, x - w / 2 - 8 * s, y - h - 10 * s, w + 16 * s, 12 * s, mix(color, "#000000", 0.25))
    # cooling units on roof
    for k in range(5):
        rx = x - w / 2 + 30 * s + k * 66 * s
        rect(c, rx, y - h - 34 * s, 40 * s, 24 * s, mix(color, "#000000", 0.18))
        circle(c, rx + 20 * s, y - h - 22 * s, 8 * s, mix(color, "#000000", 0.4))
    # light strips
    for k in range(9):
        lx = x - w / 2 + 22 * s + k * 38 * s
        ph = 0.5 + 0.5 * math.sin(t * 3.1 + k * 0.9)
        rect(c, lx, y - h * 0.62, 20 * s, 4 * s, lc, 0.35 + 0.65 * ph * pulse)
        rect(c, lx, y - h * 0.36, 20 * s, 4 * s, lc, 0.35 + 0.65 * (1 - ph) * pulse)
    # antenna + beacon
    line(c, x + w * 0.38, y - h - 10 * s, x + w * 0.38, y - h - 90 * s, "#2b3044", 4 * s)
    b = 0.5 + 0.5 * math.sin(t * 4)
    glow(c, x + w * 0.38, y - h - 92 * s, 40 * s, "#ff4b3e", 0.6 * b)
    circle(c, x + w * 0.38, y - h - 92 * s, 5 * s, "#ff6b5b", 0.6 + 0.4 * b)


def orb(c, x, y, r, t=0.0, color="#56c8ff", a=1.0, core="#e8f8ff"):
    """The glowing superintelligence orb (rings + core)."""
    if a <= 0.003:
        return
    glow(c, x, y, r * 5.5, color, 0.32 * a)
    glow(c, x, y, r * 2.4, color, 0.55 * a)
    for k in range(3):
        rr = r * (1.25 + 0.35 * k + 0.08 * math.sin(t * 2 + k))
        circle(c, x, y, rr, color, a * (0.45 - 0.12 * k), stroke=2)
    circle(c, x, y, r, mix(color, core, 0.65), a)
    glow(c, x, y, r * 0.9, "#ffffff", 0.8 * a)


# ------------------------------------------------------------------ people
SKIN = ["#8a5a3c", "#c48a62", "#6b4430", "#e0b08a", "#a06a48"]


def person(c, x, y, s=1.0, coat="#b5462f", skin="#8a5a3c", hair="#d9d4cc", t=0.0, walk=0.0, a=1.0,
           pants="#262a3d", face=1, kid=False, arm_up=0.0, hold=None, cane=False, bob=True, beanie=None,
           sit=False):
    """Flat storybook person. (x, y) = feet on ground. face=1 right, -1 left."""
    if a <= 0.003:
        return
    with xf(c, x, y, s, alpha=a):
        c.scale(face, 1)
        ph = t * 7.5
        sw = math.sin(ph) * walk
        b = (abs(math.cos(ph)) * 4 * walk) if bob else 0
        c.translate(0, -b)
        H_ = 150 if not kid else 100
        leg = H_ * 0.36
        if sit:
            # thighs forward, shins down
            line(c, -4, -leg, 30, -leg, pants, 13)
            line(c, 30, -leg, 32, -4, pants, 12)
            line(c, 8, -leg, 40, -leg + 2, pants, 13)
            line(c, 40, -leg, 42, -4, pants, 12)
        else:
            for k, sgn in ((0, 1), (1, -1)):
                dx = sgn * sw * 18
                line(c, sgn * 5, -leg, sgn * 5 + dx, -2, mix(pants, "#000000", 0.15 * k), 12 if not kid else 10)
                rrect(c, sgn * 5 + dx - 6, -8, 20, 8, 4, "#15182a")
        # coat
        body_top = -H_ * 0.78
        coat_pts = [(-17, body_top + 8), (17, body_top + 8), (22 + (0 if kid else 4), -leg + (12 if not kid else 6)),
                    (-22 - (0 if kid else 4), -leg + (12 if not kid else 6))]
        c.drawPath(_round_poly(coat_pts, 9), P(coat))
        shade = _round_poly(coat_pts, 9)
        p = skia.Paint(AntiAlias=True)
        p.setShader(linear(-20, 0, 22, 0, ["#ffffff", "#000000"], None, [0.10, 0.18]))
        c.drawPath(shade, p)
        # arms
        arm_c = mix(coat, "#000000", 0.18)
        ang_b = -sw * 0.5
        sx_, sy_ = 8, body_top + 14
        if arm_up > 0:
            ex, ey = 26 + 10 * arm_up, sy_ - 30 * arm_up + 20 * (1 - arm_up)
            line(c, sx_, sy_, ex, ey, arm_c, 11)
            circle(c, ex, ey, 6, skin)
        else:
            ex, ey = sx_ + math.sin(ang_b) * 34 + (14 if hold else 4), sy_ + math.cos(ang_b) * 34 - (8 if hold else 0)
            line(c, sx_, sy_, ex, ey, arm_c, 11)
            circle(c, ex, ey, 6, skin)
        if hold == "wallet":
            rrect(c, ex - 2, ey - 14, 26, 18, 3, "#6b3f2a")
            rect(c, ex + 2, ey - 18, 16, 6, "#e8e0c8")
        elif hold == "phone":
            rrect(c, ex - 2, ey - 22, 14, 24, 3, "#1b2140")
            rect(c, ex, ey - 20, 10, 18, "#7fd0ff")
        elif hold == "note":
            rrect(c, ex - 4, ey - 26, 34, 20, 2, "#cfe3c2")
        if cane:
            line(c, ex, ey, ex + 10, -2, "#4a3b35", 5)
        # head
        hy = body_top - (16 if not kid else 13)
        hr = 15 if not kid else 13
        rect(c, -5, body_top - 6, 10, 10, skin)
        if hair and not beanie:
            circle(c, -2, hy - 2, hr + 1.5, hair)
            circle(c, 2.5, hy + 2.5, hr - 1.5, skin)
        else:
            circle(c, 0, hy, hr, skin)
        circle(c, hr * 0.45, hy - 1, 1.8, "#1b1b22")
        if beanie:
            c.drawPath(_round_poly([(-hr - 1, hy - 2), (hr + 1, hy - 2), (hr - 2, hy - hr - 6), (-hr + 2, hy - hr - 6)], 6), P(beanie))
            rect(c, -hr - 2, hy - 4, hr * 2 + 4, 6, mix(beanie, "#000000", 0.2))


def _round_poly(pts, r):
    p = skia.Path()
    n = len(pts)
    p.moveTo((pts[-1][0] + pts[0][0]) / 2, (pts[-1][1] + pts[0][1]) / 2)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        p.arcTo(a[0], a[1], b[0], b[1], r)
    p.close()
    return p


def crowd_person(c, x, y, s, seed, t, walk=1.0, a=1.0, face=1):
    rng = np.random.default_rng(seed)
    coats = ["#5b6a8a", "#7a5a7a", "#4f7a78", "#8a6a4a", "#6a6f8a", "#9a5a50", "#5a7a5a"]
    person(c, x, y, s, coat=coats[int(rng.integers(len(coats)))], skin=SKIN[int(rng.integers(len(SKIN)))],
           hair=["#1b1b22", "#3a2a22", "#d9d4cc", "#5a3a2a"][int(rng.integers(4))], t=t + rng.uniform(0, 3),
           walk=walk, a=a, face=face)


# ------------------------------------------------------------------ UI pieces
def card(c, x, y, w, h, a=1.0, bg="#f4ecdc", r=10, shadow=True):
    if a <= 0.003:
        return
    if shadow:
        shadow_rrect(c, x, y, w, h, r, 0.35 * a, 30, 16)
    rrect(c, x, y, w, h, r, bg, a)
    rrect(c, x + 10, y + 10, w - 20, h - 20, r * 0.6, "#c9b99a", a * 0.6, stroke=1.2)


def news_card(c, cx, cy, w, tag, headline, source, a=1.0, t_in=1.0, size=46, tag_col="#c0392b", rot=0.0,
              face="serif"):
    """'Back in the twenties' cream card. Returns its height."""
    if a <= 0.003:
        return 0
    rows = wrap(headline, size, w - 110, face)
    h = 120 + len(rows) * size * 1.22 + 70
    k = ease_out(t_in)
    with xf(c, cx, cy + (1 - k) * 60, 0.96 + 0.04 * k, rot, a * k):
        card(c, -w / 2, -h / 2, w, h)
        text(c, tag.upper(), -w / 2 + 55, -h / 2 + 72, 22, tag_col, "sans_b", "left", spacing=0.12)
        line(c, -w / 2 + 55, -h / 2 + 92, w / 2 - 55, -h / 2 + 92, "#c9b99a", 1.5)
        for i, r_ in enumerate(rows):
            text(c, r_, -w / 2 + 55, -h / 2 + 150 + i * size * 1.22, size, "#1b2140", face, "left")
        text(c, source, -w / 2 + 55, h / 2 - 42, 20, "#7d7466", "sans_r", "left")
    return h


def pill(c, x, y, label, size=26, bg="#ffffff", fg="#1b2140", a=1.0, face="sans_b", pad=22, spacing=0.06,
         stroke=None):
    if a <= 0.003:
        return 0
    tw = text_w(label, size, face) + spacing * size * (len(label) - 1)
    w, h = tw + pad * 2, size * 1.9
    if stroke:
        rrect(c, x - w / 2, y - h / 2, w, h, h / 2, bg, a, stroke=stroke)
    else:
        rrect(c, x - w / 2, y - h / 2, w, h, h / 2, bg, a)
    text(c, label, x, y + size * 0.36, size, fg, face, "center", a, spacing=spacing)
    return w


def stamp(c, x, y, label, t_in, color="#e0483e", size=64, rot=-12, a=1.0):
    k = back_out(prog(t_in, 0, 0.35)) if t_in >= 0 else 0
    if k <= 0:
        return
    s = 1.6 - 0.6 * k
    with xf(c, x, y, s, rot, a * clamp(k * 1.5)):
        tw = text_w(label, size, "cond") + 60
        rrect(c, -tw / 2, -size * 0.85, tw, size * 1.5, 8, color, 0.95, stroke=6)
        text(c, label, 0, size * 0.33, size, color, "cond", spacing=0.04)


def navy_board(c, t, top="#0f173a", bottom="#1c2a5c", dots=True):
    vgrad(c, 0, 0, W, H, top, bottom)
    glow(c, W / 2, H * 0.45, 900, "#3a5bbd", 0.18)
    if dots:
        for yy in range(60, H, 60):
            for xx in range(60, W, 60):
                circle(c, xx, yy, 1.4, "#ffffff", 0.06)


def donut(c, x, y, r, frac, color, bg="#2a3a72", width=36, a=1.0):
    p = P(bg, a, width, cap=False)
    c.drawCircle(x, y, r, p)
    if frac > 0:
        p2 = P(color, a, width)
        p2.setStrokeCap(skia.Paint.kButt_Cap)
        c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 360 * clamp(frac), False, p2)


def phone(c, x, y, s=1.0, a=1.0, screen="#101633", rot=0.0):
    """Phone, centre (x, y). Returns nothing; draw screen content inside xf(c, x, y, s) at [-150..150]x[-290..290]."""
    with xf(c, x, y, s, rot, a):
        shadow_rrect(c, -170, -320, 340, 640, 46, 0.4, 40, 20)
        rrect(c, -170, -320, 340, 640, 46, "#1a1d2a")
        rrect(c, -155, -305, 310, 610, 36, screen)
        rrect(c, -45, -296, 90, 20, 10, "#1a1d2a")


def notif(c, x, y, w, title, body, a=1.0, icon_col="#e0483e", k=1.0):
    if a <= 0.003:
        return
    with xf(c, x, y + (1 - ease_out(k)) * -40, 1.0, 0, a * clamp(k * 2)):
        shadow_rrect(c, -w / 2, -60, w, 120, 26, 0.3, 30, 10)
        rrect(c, -w / 2, -60, w, 120, 26, "#f6f3ee")
        rrect(c, -w / 2 + 22, -36, 48, 48, 12, icon_col)
        text(c, "!", -w / 2 + 46, 2, 34, "#ffffff", "sans_k")
        text(c, title, -w / 2 + 92, -14, 26, "#1b2140", "sans_b", "left")
        text(c, body, -w / 2 + 92, 22, 23, "#4d5168", "sans_r", "left")


def icon(c, kind, x, y, s=1.0, color="#ffffff", a=1.0):
    """Simple line icons used on the navy boards."""
    with xf(c, x, y, s, alpha=a):
        st = 6
        if kind == "doc":
            poly(c, [(-34, -44), (16, -44), (34, -26), (34, 44), (-34, 44)], color, stroke=st)
            for k in range(4):
                line(c, -20, -18 + k * 16, 20, -18 + k * 16, color, 5)
        elif kind == "headset":
            p = P(color, 1, st)
            c.drawArc(skia.Rect.MakeXYWH(-36, -40, 72, 72), 180, 180, False, p)
            rrect(c, -44, -6, 18, 32, 6, color)
            rrect(c, 26, -6, 18, 32, 6, color)
            line(c, 35, 26, 10, 42, color, 5)
        elif kind == "code":
            poly(c, [(-14, -30), (-40, 0), (-14, 30)], color, stroke=st)
            poly(c, [(14, -30), (40, 0), (14, 30)], color, stroke=st)
            line(c, 8, -36, -8, 36, color, 5)
        elif kind == "contract":
            poly(c, [(-34, -44), (34, -44), (34, 44), (-34, 44)], color, stroke=st)
            line(c, -20, -20, 20, -20, color, 5)
            line(c, -20, -4, 20, -4, color, 5)
            p = skia.Path()
            p.moveTo(-22, 26)
            p.cubicTo(-12, 10, -4, 40, 6, 22)
            p.cubicTo(12, 14, 16, 30, 22, 24)
            c.drawPath(p, P(color, 1, 4))
        elif kind == "stetho":
            p = skia.Path()
            p.moveTo(-26, -40)
            p.lineTo(-26, -6)
            p.cubicTo(-26, 22, 26, 22, 26, -6)
            p.lineTo(26, -40)
            c.drawPath(p, P(color, 1, st))
            p2 = skia.Path()
            p2.moveTo(0, 14)
            p2.cubicTo(0, 40, 30, 46, 34, 24)
            c.drawPath(p2, P(color, 1, st))
            circle(c, 34, 18, 9, color, stroke=5)
        elif kind == "wrench":
            line(c, -30, 30, 18, -18, color, 12)
            circle(c, 24, -24, 18, color, stroke=8)
        elif kind == "broom":
            line(c, -20, -40, 10, 20, color, 7)
            poly(c, [(-4, 14), (26, 4), (40, 40), (10, 48)], color)
        elif kind == "car":
            rrect(c, -44, -10, 88, 30, 10, color)
            poly(c, [(-26, -10), (-14, -32), (16, -32), (28, -10)], color)
            circle(c, -24, 22, 10, "#0f173a")
            circle(c, 24, 22, 10, "#0f173a")
            circle(c, -24, 22, 6, color)
            circle(c, 24, 22, 6, color)
        elif kind == "box":
            poly(c, [(-36, -20), (0, -38), (36, -20), (36, 26), (0, 44), (-36, 26)], color, stroke=st)
            line(c, -36, -20, 0, -2, color, 5)
            line(c, 36, -20, 0, -2, color, 5)
            line(c, 0, -2, 0, 44, color, 5)
        elif kind == "pen":
            line(c, -30, 34, 26, -22, color, 12)
            poly(c, [(-30, 34), (-40, 44), (-24, 40)], color)
        elif kind == "palette":
            circle(c, 0, 0, 40, color, stroke=st)
            for dx, dy in ((-14, -16), (10, -20), (22, 2)):
                circle(c, dx, dy, 6, color)
        elif kind == "cart":
            poly(c, [(-44, -30), (-30, -30), (-18, 18), (30, 18), (40, -16), (-24, -16)], color, stroke=st, )
            circle(c, -12, 34, 7, color)
            circle(c, 24, 34, 7, color)
        elif kind == "speech":
            rrect(c, -40, -34, 80, 52, 14, color, stroke=st)
            poly(c, [(-16, 18), (-24, 38), (2, 18)], color)
        elif kind == "search":
            circle(c, -8, -8, 26, color, stroke=st)
            line(c, 12, 12, 36, 36, color, 9)
        elif kind == "book":
            poly(c, [(-40, -30), (0, -20), (40, -30), (40, 34), (0, 44), (-40, 34)], color, stroke=st)
            line(c, 0, -20, 0, 44, color, 5)
        elif kind == "share":
            p = P(color, 1)
            c.drawArc(skia.Rect.MakeXYWH(-40, -40, 80, 80), -90, 300, True, P(color, 0.35))
            c.drawArc(skia.Rect.MakeXYWH(-34, -46, 80, 80), -90, 60, True, p)
        elif kind == "ballot":
            rrect(c, -40, -6, 80, 50, 6, color, stroke=st)
            rect(c, -22, -4, 44, 6, color)
            poly(c, [(-18, -46), (18, -46), (18, -4), (-18, -4)], color, stroke=5)
            poly(c, [(-8, -26), (-2, -18), (10, -34)], color, stroke=4)
        elif kind == "house":
            poly(c, [(-36, -6), (0, -40), (36, -6)], color, stroke=st)
            poly(c, [(-28, -6), (28, -6), (28, 38), (-28, 38)], color, stroke=st)
        elif kind == "shield":
            p = skia.Path()
            p.moveTo(0, -42)
            p.lineTo(34, -30)
            p.cubicTo(34, 10, 20, 32, 0, 44)
            p.cubicTo(-20, 32, -34, 10, -34, -30)
            p.close()
            c.drawPath(p, P(color, 1, st))
        elif kind == "bank":
            poly(c, [(-44, -14), (0, -42), (44, -14)], color)
            for k in range(4):
                rect(c, -34 + k * 22, -8, 10, 40, color)
            rect(c, -46, 34, 92, 8, color)
        elif kind == "drop":
            p = skia.Path()
            p.moveTo(0, -44)
            p.cubicTo(30, -6, 34, 10, 34, 16)
            p.cubicTo(34, 36, 18, 44, 0, 44)
            p.cubicTo(-18, 44, -34, 36, -34, 16)
            p.cubicTo(-34, 10, -30, -6, 0, -44)
            c.drawPath(p, P(color, 1, st))
        elif kind == "bolt":
            poly(c, [(8, -46), (-26, 6), (0, 6), (-8, 46), (28, -8), (2, -8)], color)
        elif kind == "land":
            poly(c, [(-46, 30), (-14, -14), (6, 10), (22, -6), (46, 30)], color, stroke=st)
            circle(c, 24, -30, 8, color)
        elif kind == "server":
            for k in range(3):
                rrect(c, -40, -42 + k * 30, 80, 24, 5, color, stroke=5)
                circle(c, 26, -30 + k * 30, 4, color)
        elif kind == "robot":
            rrect(c, -30, -28, 60, 50, 12, color, stroke=st)
            circle(c, -12, -4, 6, color)
            circle(c, 12, -4, 6, color)
            line(c, 0, -28, 0, -42, color, 5)
            circle(c, 0, -44, 5, color)
            line(c, -14, 34, 14, 34, color, 6)


# ------------------------------------------------------------------ chrome (HUD, subtitles, finish)
def hud(c, t_scene, l1, l2, a=1.0):
    if a <= 0.003:
        return
    k = ease_out(prog(t_scene, 0.1, 0.6))
    with xf(c, 0, 0, alpha=a * k):
        text(c, l1, 64, 64, 19, "#ffffff", "sans_sb", "left", 0.85, spacing=0.1, shadow=0.5)
        if l2:
            text(c, l2, 64, 94, 19, "#ffffff", "sans_r", "left", 0.62, spacing=0.1, shadow=0.5)


def subtitle(c, s, a=1.0, y=H - 92, size=40):
    if a <= 0.003 or not s:
        return
    rows = wrap(s, size, 1300, "sans")
    y0 = y - (len(rows) - 1) * size * 1.25
    for i, r in enumerate(rows):
        text(c, r, W / 2, y0 + i * size * 1.25, size, "#ffffff", "sans", "center", a, shadow=0.85,
             stroke=("#0a0f24", 3.0))
        text(c, r, W / 2, y0 + i * size * 1.25, size, "#ffffff", "sans", "center", a)


_grain = []
_vig = None


def finish(c, t, vignette=0.42, grain=0.05):
    global _vig
    if _vig is None:
        _vig = radial(W / 2, H / 2, W * 0.72, ["#000000", "#000000", "#000000"], [0.45, 0.8, 1.0], [0, 0.5, 0.9])
    p = skia.Paint(AntiAlias=True)
    p.setShader(_vig)
    p.setAlphaf(vignette)
    c.drawRect(skia.Rect.MakeWH(W, H), p)
    if grain > 0:
        if not _grain:
            rng = np.random.default_rng(11)
            for _ in range(6):
                n = rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
                rgba = np.dstack([n, n, n, np.full_like(n, 255)])
                _grain.append(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType))
        img = _grain[int(t * 24) % len(_grain)]
        gp = skia.Paint()
        gp.setAlphaf(grain)
        gp.setBlendMode(skia.BlendMode.kOverlay)
        c.drawImageRect(img, skia.Rect.MakeWH(W, H), skia.SamplingOptions(), gp)


def picture(draw_fn, w=W, h=H):
    """Record a static layer once; replay it each frame cheaply."""
    rec = skia.PictureRecorder()
    cc = rec.beginRecording(skia.Rect.MakeWH(w, h))
    draw_fn(cc)
    return rec.finishRecordingAsPicture()


def raster(draw_fn, w=W, h=H):
    s = skia.Surface(w, h)
    draw_fn(s.getCanvas())
    return s.makeImageSnapshot()


def draw_img(c, img, x=0, y=0, a=1.0):
    p = skia.Paint()
    p.setAlphaf(clamp(a))
    c.drawImage(img, x, y, skia.SamplingOptions(skia.FilterMode.kLinear), p)
