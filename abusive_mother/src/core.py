"""Core drawing helpers, easing, text and the camera for the body-swap video."""
import math
import os

import skia

W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "..", ".claude", "skills", "make-video", "fonts")
INTER = "/usr/share/fonts/opentype/inter/"
INK = "#2a2350"          # TOI-style deep indigo outline

_tf, _fc = {}, {}


def typeface(name):
    if name not in _tf:
        if name.startswith("Inter"):
            _tf[name] = skia.Typeface.MakeFromFile(INTER + name + ".otf")
        else:
            _tf[name] = skia.Typeface.MakeFromFile(os.path.join(FONTS, name + ".ttf"))
    return _tf[name]


def font(size, face="Inter-Black"):
    k = (face, round(size, 1))
    if k not in _fc:
        f = skia.Font(typeface(face), size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        _fc[k] = f
    return _fc[k]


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


def back_out(t, s=1.70158):
    t = clamp(t)
    return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2


def elastic_out(t):
    t = clamp(t)
    if t in (0, 1):
        return t
    return 2 ** (-10 * t) * math.sin((t * 10 - 0.75) * (2 * math.pi) / 3) + 1


def prog(t, start, dur=0.4):
    return clamp((t - start) / dur) if dur > 0 else (1.0 if t >= start else 0.0)


def win(t, a, b, fade=0.25):
    return clamp((t - a) / fade) * clamp((b - t) / fade)


def noise1(x, seed=0):
    """Smooth deterministic 1D noise from summed sines."""
    s = seed * 1.7
    return (math.sin(x * 1.13 + s) * 0.5 + math.sin(x * 2.31 + s * 2.1) * 0.3 + math.sin(x * 4.7 + s * 0.3) * 0.2)


# ------------------------------------------------------------------ colours / paints
def hexrgb(h):
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def C(h, a=1.0):
    r, g, b = hexrgb(h)
    return skia.ColorSetARGB(int(clamp(a) * 255), r, g, b)


def mix(h1, h2, t):
    a, b = hexrgb(h1), hexrgb(h2)
    t = clamp(t)
    return "#%02x%02x%02x" % tuple(int(round(lerp(a[i], b[i], t))) for i in range(3))


def P(color, stroke=None, a=1.0, cap=True, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color=C(color, a))
    if stroke is not None:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur > 0:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def linear(x1, y1, x2, y2, colors, pos=None, a=1.0):
    return skia.GradientShader.MakeLinear([skia.Point(x1, y1), skia.Point(x2, y2)], [C(c, a) for c in colors], pos)


def radial(x, y, r, colors, pos=None, alphas=None):
    if alphas is None:
        alphas = [1.0] * len(colors)
    return skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 1), [C(c, al) for c, al in zip(colors, alphas)], pos)


def shader_paint(shader, a=1.0):
    p = skia.Paint(AntiAlias=True)
    p.setShader(shader)
    if a < 1:
        p.setAlphaf(a)
    return p


# ------------------------------------------------------------------ shapes
def path_poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def rrect(c, x, y, w, h, r, color, a=1.0, stroke=None, sw=4):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    c.drawRRect(rr, P(color, a=a))
    if stroke:
        c.drawRRect(rr, P(stroke, sw, a))


def rect(c, x, y, w, h, color, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(color, a=a))


def grad_rect(c, x, y, w, h, top, bottom, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), shader_paint(linear(x, y, x, y + h, [top, bottom]), a))


def circle(c, x, y, r, color, a=1.0, stroke=None, sw=4):
    c.drawCircle(x, y, r, P(color, a=a))
    if stroke:
        c.drawCircle(x, y, r, P(stroke, sw, a))


def ellipse(c, x, y, rx, ry, color, a=1.0, stroke=None, sw=4, blur=0.0):
    r = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)
    c.drawOval(r, P(color, a=a, blur=blur))
    if stroke:
        c.drawOval(r, P(stroke, sw, a))


def line(c, x1, y1, x2, y2, color, w, a=1.0):
    c.drawLine(x1, y1, x2, y2, P(color, w, a))


def soft_shadow(c, x, y, rx, ry, a=0.28):
    ellipse(c, x, y, rx, ry, "#1a1030", a, blur=ry * 0.6 + 2)


def glow(c, x, y, r, color, a=0.6):
    c.drawCircle(x, y, r, shader_paint(radial(x, y, r, [color, color], [0, 1], [a, 0])))


# ------------------------------------------------------------------ text
def text_width(s, size, face="Inter-Black"):
    return font(size, face).measureText(s)


def text(c, s, x, y, size, color="#ffffff", face="Inter-Black", align="center", a=1.0, stroke=None, sw=0,
         shadow=False):
    f = font(size, face)
    w = f.measureText(s)
    if align == "center":
        x -= w / 2
    elif align == "right":
        x -= w
    blob = skia.TextBlob.MakeFromString(s, f)
    if blob is None:
        return w
    if shadow:
        c.drawTextBlob(blob, x + size * 0.04, y + size * 0.07, P("#000000", a=0.45 * a, blur=size * 0.05))
    if stroke:
        p = P(stroke, sw, a)
        c.drawTextBlob(blob, x, y, p)
    c.drawTextBlob(blob, x, y, P(color, a=a))
    return w


def wrap(s, size, maxw, face="Inter-Black"):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_width(t, size, face) > maxw and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ camera
class Cam:
    """World->screen transform. (cx, cy) is the world point at screen centre."""

    def __init__(self, cx=W / 2, cy=H / 2, z=1.0, rot=0.0):
        self.cx, self.cy, self.z, self.rot = cx, cy, z, rot

    def apply(self, c, par=1.0):
        cx = W / 2 + (self.cx - W / 2) * par
        cy = H / 2 + (self.cy - H / 2) * par
        z = 1 + (self.z - 1) * par
        c.translate(W / 2, H / 2)
        if self.rot:
            c.rotate(self.rot)
        c.scale(z, z)
        c.translate(-cx, -cy)

    def to_screen(self, x, y):
        dx, dy = (x - self.cx) * self.z, (y - self.cy) * self.z
        r = math.radians(self.rot)
        return W / 2 + dx * math.cos(r) - dy * math.sin(r), H / 2 + dx * math.sin(r) + dy * math.cos(r)
