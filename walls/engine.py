"""Neon line-art rendering engine (skia) for Quarklight videos.

Look: pure black space with faint stars, thin glowing strokes in cyan / gold / pink / violet,
small lowercase labels, a sentence caption at the top. Everything eases, nothing is static.
"""
import math
import os
import random

import numpy as np
import skia

W, H, FPS = 1920, 1080, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.environ.get("QL_FONTS", os.path.join(HERE, "fonts"))

CYAN = (90, 225, 245)
GOLD = (248, 200, 80)
PINK = (255, 85, 145)
VIOLET = (165, 130, 255)
ORANGE = (255, 145, 60)
GREEN = (110, 240, 150)
RED = (255, 70, 70)
WHITE = (240, 240, 245)
GREY = (120, 125, 140)
DIM = (60, 64, 78)

_tf = {}


def face(weight=500, serif=False):
    key = ("serif" if serif else weight)
    if key not in _tf:
        fn = "DMSerif.ttf" if serif else f"SpaceGrotesk-{weight}.ttf"
        _tf[key] = skia.Typeface.MakeFromFile(os.path.join(FONT_DIR, fn))
    return _tf[key]


def fallback_face():
    if "fb" not in _tf:
        _tf["fb"] = skia.Typeface.MakeFromFile(os.path.join(FONT_DIR, "DejaVuSans.ttf"))
    return _tf["fb"]


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    t = clamp(t)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def back_out(t, s=1.7):
    t = clamp(t) - 1
    return 1 + t * t * ((s + 1) * t + s)


def ramp(t, a, d=0.6, fn=ease_out):
    """progress 0..1 starting at time a lasting d."""
    return fn((t - a) / d) if d > 0 else (1.0 if t >= a else 0.0)


def mix(c1, c2, t):
    return tuple(int(lerp(a, b, clamp(t))) for a, b in zip(c1, c2))


def col(c, a=1.0):
    return skia.Color4f(c[0] / 255, c[1] / 255, c[2] / 255, clamp(a))


# ------------------------------------------------------------------ canvas wrapper
class G:
    def __init__(self, canvas):
        self.c = canvas
        self.alpha = 1.0   # global scene alpha (fade)

    # paints
    def _stroke(self, c, w, a, blur=0.0, cap=skia.Paint.kRound_Cap):
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=cap,
                       StrokeJoin=skia.Paint.kRound_Join)
        p.setColor4f(col(c, a * self.alpha))
        if blur > 0:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        return p

    def _fill(self, c, a, blur=0.0):
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kFill_Style)
        p.setColor4f(col(c, a * self.alpha))
        if blur > 0:
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        return p

    def _glowdraw(self, fn, c, w, a, glow):
        if a <= 0.003:
            return
        if glow > 0:
            fn(self._stroke(c, w * 3.2, 0.45 * a * glow, blur=w * 2.2 + 3))
        fn(self._stroke(c, w, a))

    # primitives
    def line(self, x1, y1, x2, y2, c=WHITE, w=3, a=1.0, glow=1.0):
        self._glowdraw(lambda p: self.c.drawLine(x1, y1, x2, y2, p), c, w, a, glow)

    def poly(self, pts, c=WHITE, w=3, a=1.0, glow=1.0, close=False, fill=None, fill_a=0.0):
        if len(pts) < 2:
            return
        path = skia.Path()
        path.moveTo(*pts[0])
        for p in pts[1:]:
            path.lineTo(*p)
        if close:
            path.close()
        if fill is not None and fill_a > 0:
            self.c.drawPath(path, self._fill(fill, fill_a * a))
        self._glowdraw(lambda p: self.c.drawPath(path, p), c, w, a, glow)

    def partial(self, pts, frac, **kw):
        """draw a polyline only up to fraction frac of its length (for 'draw-on' animation)."""
        frac = clamp(frac)
        if frac <= 0:
            return
        seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        total = sum(seg) * frac
        out = [pts[0]]
        for i, L in enumerate(seg):
            if total >= L:
                out.append(pts[i + 1]); total -= L
            else:
                t = total / L if L else 0
                out.append((lerp(pts[i][0], pts[i + 1][0], t), lerp(pts[i][1], pts[i + 1][1], t)))
                break
        self.poly(out, **kw)

    def circle(self, x, y, r, c=WHITE, w=3, a=1.0, glow=1.0, fill=None, fill_a=0.0):
        if r <= 0:
            return
        if fill is not None and fill_a > 0:
            self.c.drawCircle(x, y, r, self._fill(fill, fill_a * a))
        self._glowdraw(lambda p: self.c.drawCircle(x, y, r, p), c, w, a, glow)

    def arc(self, x, y, r, a0, a1, c=WHITE, w=3, a=1.0, glow=1.0):
        """angles in degrees, clockwise from +x (screen coords)."""
        rect = skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r)
        self._glowdraw(lambda p: self.c.drawArc(rect, a0, a1 - a0, False, p), c, w, a, glow)

    def ellipse(self, x, y, rx, ry, c=WHITE, w=3, a=1.0, glow=1.0, rot=0.0, fill=None, fill_a=0.0):
        self.c.save()
        self.c.translate(x, y)
        self.c.rotate(rot)
        rect = skia.Rect.MakeLTRB(-rx, -ry, rx, ry)
        if fill is not None and fill_a > 0:
            self.c.drawOval(rect, self._fill(fill, fill_a * a))
        self._glowdraw(lambda p: self.c.drawOval(rect, p), c, w, a, glow)
        self.c.restore()

    def rect(self, x, y, w_, h_, c=WHITE, w=3, a=1.0, glow=1.0, r=0, fill=None, fill_a=0.0):
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w_, h_), r, r)
        if fill is not None and fill_a > 0:
            self.c.drawRRect(rr, self._fill(fill, fill_a * a))
        self._glowdraw(lambda p: self.c.drawRRect(rr, p), c, w, a, glow)

    def fill_circle(self, x, y, r, c, a=1.0, blur=0.0):
        self.c.drawCircle(x, y, r, self._fill(c, a, blur))

    def glow_dot(self, x, y, r=6, c=CYAN, a=1.0, halo=4.0):
        """a glowing particle: soft halo + bright core."""
        a *= self.alpha
        if a <= 0.003:
            return
        R = r * halo
        shader = skia.GradientShader.MakeRadial(
            (x, y), R, [col(c, 0.55 * a).toColor(), col(c, 0.18 * a).toColor(), col(c, 0).toColor()],
            [0.0, 0.35, 1.0])
        p = skia.Paint(AntiAlias=True, Shader=shader)
        self.c.drawCircle(x, y, R, p)
        core = mix(c, (255, 255, 255), 0.65)
        p2 = skia.Paint(AntiAlias=True)
        p2.setColor4f(col(core, a))
        self.c.drawCircle(x, y, r, p2)

    def radial(self, x, y, R, c, a=1.0, stops=(0.0, 1.0), alphas=(1.0, 0.0)):
        a *= self.alpha
        if a <= 0.003 or R <= 0:
            return
        shader = skia.GradientShader.MakeRadial((x, y), R, [col(c, a * al).toColor() for al in alphas], list(stops))
        self.c.drawCircle(x, y, R, skia.Paint(AntiAlias=True, Shader=shader))

    def arrow(self, x1, y1, x2, y2, c=WHITE, w=3, a=1.0, head=16, glow=1.0):
        self.line(x1, y1, x2, y2, c, w, a, glow)
        ang = math.atan2(y2 - y1, x2 - x1)
        for s in (-1, 1):
            hx = x2 - head * math.cos(ang + s * 0.45)
            hy = y2 - head * math.sin(ang + s * 0.45)
            self.line(x2, y2, hx, hy, c, w, a, glow)

    def dashed(self, x1, y1, x2, y2, c=GREY, w=2, a=1.0, dash=10, gap=8):
        L = math.dist((x1, y1), (x2, y2))
        if L == 0:
            return
        n = int(L // (dash + gap)) + 1
        for i in range(n):
            t0 = i * (dash + gap) / L
            t1 = min(1, (i * (dash + gap) + dash) / L)
            self.line(lerp(x1, x2, t0), lerp(y1, y2, t0), lerp(x1, x2, t1), lerp(y1, y2, t1), c, w, a, glow=0)

    # text
    def text(self, s, x, y, size=30, c=WHITE, a=1.0, align="center", weight=500, serif=False, glow=0.0,
             spacing=0.0):
        a *= self.alpha
        if a <= 0.003 or not s:
            return 0
        font = skia.Font(face(weight, serif), size)
        font.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
        font.setSubpixel(True)
        wdt = font.measureText(s) + spacing * (len(s) - 1)
        if align == "center":
            x0 = x - wdt / 2
        elif align == "right":
            x0 = x - wdt
        else:
            x0 = x
        if glow > 0:
            pg = skia.Paint(AntiAlias=True)
            pg.setColor4f(col(c, 0.55 * a * glow))
            pg.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.22))
            self._draw_text(s, x0, y, font, pg, spacing)
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(col(c, a))
        self._draw_text(s, x0, y, font, p, spacing)
        return wdt

    def _draw_text(self, s, x0, y, font, p, spacing):
        if spacing == 0 and all(font.unicharToGlyph(ord(ch)) for ch in s if ch != " "):
            self.c.drawString(s, x0, y, font, p)
        elif spacing == 0:
            fb = skia.Font(fallback_face(), font.getSize())
            x = x0
            for ch in s:
                f = font if (ch == " " or font.unicharToGlyph(ord(ch))) else fb
                self.c.drawString(ch, x, y, f, p)
                x += f.measureText(ch)
        else:
            x = x0
            for ch in s:
                self.c.drawString(ch, x, y, font, p)
                x += font.measureText(ch) + spacing

    def measure(self, s, size, weight=500, serif=False):
        return skia.Font(face(weight, serif), size).measureText(s)

    def label(self, s, x, y, c=GREY, size=22, a=1.0, align="center", weight=500):
        return self.text(s, x, y, size, c, a, align, weight)

    # transforms
    def push(self, tx=0, ty=0, scale=1.0, rot=0.0, cx=None, cy=None):
        self.c.save()
        if cx is not None:
            self.c.translate(cx, cy)
            self.c.scale(scale, scale)
            self.c.rotate(rot)
            self.c.translate(-cx, -cy)
        self.c.translate(tx, ty)
        if cx is None and scale != 1.0:
            self.c.scale(scale, scale)

    def pop(self):
        self.c.restore()


# ------------------------------------------------------------------ background
class Stars:
    def __init__(self, n=420, seed=7):
        r = random.Random(seed)
        self.s = [(r.uniform(0, W), r.uniform(0, H), r.uniform(0.6, 1.8), r.uniform(0.05, 0.45),
                   r.uniform(0.2, 1.6), r.uniform(0, 6.28)) for _ in range(n)]

    def draw(self, g, t, amount=1.0, drift=(4.0, 1.5)):
        p = skia.Paint(AntiAlias=True)
        for x, y, r, a, f, ph in self.s:
            xx = (x + t * drift[0] * r) % W
            yy = (y + t * drift[1] * r) % H
            tw = 0.65 + 0.35 * math.sin(t * f + ph)
            p.setColor4f(col((200, 210, 255), a * tw * amount))
            g.c.drawCircle(xx, yy, r * 0.8, p)


STARS = Stars()


# ------------------------------------------------------------------ captions
def wrap(g, s, size, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        test = (cur + " " + w_).strip()
        if g.measure(test, size) <= maxw or not cur:
            cur = test
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines


def split_caption(text, start, end, maxlen=78):
    """Split a long sentence into caption chunks timed by character count."""
    if len(text) <= maxlen:
        return [(text, start, end)]
    import re
    parts = re.split(r"(?<=[,.;:?!])\s+", text)
    chunks, cur = [], ""
    for p in parts:
        if cur and len(cur) + len(p) + 1 > maxlen:
            chunks.append(cur); cur = p
        else:
            cur = (cur + " " + p).strip()
    if cur:
        chunks.append(cur)
    # any chunk still too long -> split by words
    final = []
    for c in chunks:
        if len(c) <= maxlen + 25:
            final.append(c)
        else:
            ws = c.split(); half = len(ws) // 2
            final += [" ".join(ws[:half]), " ".join(ws[half:])]
    total = sum(len(c) for c in final)
    out, t = [], start
    for c in final:
        d = (end - start) * len(c) / total
        out.append((c, t, t + d)); t += d
    return out


def draw_caption(g, cap, t):
    """cap = (text, start, end, next_start). Fades in, holds until next caption starts."""
    text, st, en, nxt = cap
    a_in = ramp(t, st, 0.22)
    a_out = 1.0 - ramp(t, nxt - 0.12, 0.12, lambda x: clamp(x)) if nxt else 1.0
    a = a_in * a_out
    if a <= 0:
        return
    size = 36
    lines = wrap(g, text, size, 1500)
    y0 = 92 - (len(lines) - 1) * 22 + (1 - ease_out((t - st) / 0.35)) * 8
    for i, ln in enumerate(lines):
        g.text(ln, W / 2, y0 + i * 46, size, WHITE, a * 0.96, weight=500)
