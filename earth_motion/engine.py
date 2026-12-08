"""Tiny 3D line-art engine on top of skia: camera, glowing lines, globe, axes, graphs, text.

Look: pure black, thin neon strokes with a soft bloom, small clean labels, math in Latin Modern.
Everything is drawn as a list of ops so we can render a half-resolution bloom pass first and the
crisp strokes on top.
"""
import math
import os

import numpy as np
import skia

W, H = 1920, 1080
HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ palette
CYAN = (96, 226, 232)
GOLD = (246, 186, 66)
MAG = (236, 96, 158)
LILAC = (160, 146, 255)
WHITE = (236, 240, 246)
GREY = (128, 138, 150)
DIM = (70, 78, 90)
RED = (255, 98, 92)
GREEN = (112, 232, 160)
BLUE = (86, 146, 255)
OCEAN = (60, 150, 220)
LAND = (110, 225, 175)

# ------------------------------------------------------------------ fonts
_INTER = "/usr/share/fonts/opentype/inter/"
_LM = "/usr/share/texmf/fonts/opentype/public/lm/"
_TF = {}


def tf(name):
    if name not in _TF:
        files = {"reg": _INTER + "Inter-Regular.otf", "med": _INTER + "Inter-Medium.otf",
                 "semi": _INTER + "Inter-SemiBold.otf", "bold": _INTER + "InterDisplay-Bold.otf",
                 "light": _INTER + "InterDisplay-Light.otf", "black": _INTER + "InterDisplay-Black.otf",
                 "math": _LM + "lmroman10-italic.otf", "mathr": _LM + "lmroman10-regular.otf",
                 "greek": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"}
        _TF[name] = skia.Typeface.MakeFromFile(files[name])
    return _TF[name]


_FONTS = {}


def font(name, size):
    k = (name, round(size, 1))
    if k not in _FONTS:
        f = skia.Font(tf(name), size)
        f.setSubpixel(True)
        f.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
        _FONTS[k] = f
    return _FONTS[k]


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def smoother(x):
    x = clamp(x)
    return x * x * x * (x * (6 * x - 15) + 10)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = clamp(x)
    return x ** 3


def back_out(x, s=1.7):
    x = clamp(x)
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def prog(t, a, b, ease=smoother):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return ease((t - a) / (b - a))


def fade(t, a, b, d=0.35):
    """1 inside [a, b], fading in over d after a and out over d before b."""
    return clamp((t - a) / d) * clamp((b - t) / d)


def lerp(a, b, x):
    return a + (b - a) * x


def lerpv(a, b, x):
    return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * x


def fmt_int(v):
    return f"{int(round(v)):,}"


# ------------------------------------------------------------------ rotations
def rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) + 1e-12)


# ------------------------------------------------------------------ camera
class Cam:
    """Orbit camera, z-up. az/el in degrees. shift moves the image centre (px)."""

    def __init__(self, target=(0, 0, 0), dist=10.0, az=-60.0, el=22.0, fov=38.0, shift=(0.0, 0.0), roll=0.0):
        self.target = np.asarray(target, float)
        self.dist, self.az, self.el, self.fov = dist, az, el, fov
        self.shift = shift
        self.roll = roll
        self._setup()

    def _setup(self):
        az, el = math.radians(self.az), math.radians(self.el)
        d = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        self.pos = self.target + self.dist * d
        fwd = -d
        up0 = np.array([0, 0, 1.0]) if abs(d[2]) < 0.999 else np.array([0, 1.0, 0])
        right = unit(np.cross(fwd, up0))
        up = np.cross(right, fwd)
        if self.roll:
            r = math.radians(self.roll)
            right, up = right * math.cos(r) + up * math.sin(r), up * math.cos(r) - right * math.sin(r)
        self.fwd, self.right, self.up = fwd, right, up
        self.f = (H / 2) / math.tan(math.radians(self.fov) / 2)
        self.cx = W / 2 + self.shift[0]
        self.cy = H / 2 + self.shift[1]

    def project(self, P):
        P = np.asarray(P, float)
        d = P - self.pos
        z = d @ self.fwd
        zz = np.maximum(z, 1e-4)
        x = self.cx + self.f * (d @ self.right) / zz
        y = self.cy - self.f * (d @ self.up) / zz
        return x, y, z

    def p2(self, P):
        x, y, z = self.project(P)
        return float(x), float(y)

    def scale_at(self, P):
        """pixels per world unit at point P"""
        z = (np.asarray(P, float) - self.pos) @ self.fwd
        return self.f / max(z, 1e-4)

    def project_dir(self, D):
        """directions at infinity (stars)"""
        D = np.asarray(D, float)
        z = D @ self.fwd
        zz = np.maximum(z, 1e-4)
        return self.cx + self.f * (D @ self.right) / zz, self.cy - self.f * (D @ self.up) / zz, z


def cam_keys(t, keys, drift=1.0):
    """keys: list of (time, dict). Each param is eased between keys. Missing params carry over."""
    keys = sorted(keys, key=lambda k: k[0])
    state = {}
    full = []
    for tk, d in keys:
        state = {**state, **d}
        full.append((tk, dict(state)))
    if t <= full[0][0]:
        cur = full[0][1]
    elif t >= full[-1][0]:
        cur = full[-1][1]
    else:
        for (t0, a), (t1, b) in zip(full[:-1], full[1:]):
            if t0 <= t <= t1:
                x = smoother((t - t0) / (t1 - t0))
                cur = {}
                for k in b:
                    va, vb = a.get(k, b[k]), b[k]
                    if isinstance(vb, (tuple, list, np.ndarray)):
                        cur[k] = tuple(lerpv(va, vb, x))
                    else:
                        cur[k] = lerp(va, vb, x)
                break
    cur = dict(cur)
    cur["az"] = cur.get("az", -60) + drift * 2.2 * math.sin(t * 0.11)
    cur["el"] = cur.get("el", 22) + drift * 1.0 * math.sin(t * 0.07 + 1.0)
    return Cam(**cur)


# ------------------------------------------------------------------ colour / paint helpers
def col(c, a=1.0):
    return skia.Color4f(c[0] / 255, c[1] / 255, c[2] / 255, clamp(a))


def stroke_paint(c, a, w, cap=True, dash=None):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color4f=col(c, a))
    if cap:
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
    return p


def fill_paint(c, a):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kFill_Style, Color4f=col(c, a))


def path_from(xs, ys):
    p = skia.Path()
    n = len(xs)
    if n == 0:
        return p
    p.moveTo(float(xs[0]), float(ys[0]))
    for i in range(1, n):
        p.lineTo(float(xs[i]), float(ys[i]))
    return p


def partial(P, x):
    """first fraction x of a polyline (by arc length)."""
    P = np.asarray(P, float)
    if x >= 1 or len(P) < 2:
        return P
    if x <= 0:
        return P[:1]
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    cum = np.concatenate([[0], np.cumsum(seg)])
    L = cum[-1] * x
    i = int(np.searchsorted(cum, L)) - 1
    i = max(0, min(i, len(P) - 2))
    f = (L - cum[i]) / (seg[i] + 1e-12)
    return np.vstack([P[: i + 1], P[i] + (P[i + 1] - P[i]) * f])


# ------------------------------------------------------------------ the frame
_GS = []


def _glow_surface():
    if not _GS:
        _GS.append(skia.Surface(W // 2, H // 2))
    return _GS[0]


class Fr:
    def __init__(self, canvas, t, cam=None):
        self.c = canvas
        self.t = t
        self.cam = cam or Cam()
        self.ops = []          # (fn(canvas, glow_mode), glow_strength)

    # --- recording
    def op(self, fn, glow):
        self.ops.append((fn, glow))

    def finish(self, surface, bloom=1.0, fade_=1.0):
        """Draw crisp ops on the surface, add a half-res bloom with OpenCV; returns HxWx3 uint8 (BGR)."""
        import cv2
        c = surface.getCanvas()
        for fn, g in self.ops:
            fn(c, 0)
        base = surface.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]
        out = base.astype(np.float32)
        if bloom > 0 and any(g > 0 for _, g in self.ops):
            gs = _glow_surface()
            gc = gs.getCanvas()
            gc.clear(skia.ColorTRANSPARENT)
            gc.save()
            gc.scale(0.5, 0.5)
            for fn, g in self.ops:
                if g > 0 or getattr(fn, "occluder", False):
                    fn(gc, g if g > 0 else -1)
            gc.restore()
            g = gs.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType,
                                               alphaType=skia.kPremul_AlphaType)[..., :3].astype(np.float32)
            b1 = cv2.GaussianBlur(g, (0, 0), 2.2)
            q = cv2.resize(g, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            b2 = cv2.resize(cv2.GaussianBlur(q, (0, 0), 4.5), (W // 2, H // 2), interpolation=cv2.INTER_LINEAR)
            b = cv2.resize(b1 * 0.9 + b2 * 0.8, (W, H), interpolation=cv2.INTER_LINEAR)
            out += b * bloom
        if fade_ < 1:
            out *= max(0.0, fade_)
        self.ops = []
        return np.clip(out, 0, 255).astype(np.uint8)

    # --- 2D primitives
    def poly2(self, xs, ys, color, w=2.0, a=1.0, glow=0.6, dash=None, closed=False):
        if a <= 0.003 or len(xs) < 2:
            return
        path = path_from(xs, ys)
        if closed:
            path.close()

        def fn(c, g):
            if g:
                c.drawPath(path, stroke_paint(color, a * g, w * 1.8, dash=dash))
            else:
                c.drawPath(path, stroke_paint(color, a, w, dash=dash))
        self.op(fn, glow)

    def line2(self, x0, y0, x1, y1, color, w=2.0, a=1.0, glow=0.6, dash=None):
        self.poly2([x0, x1], [y0, y1], color, w, a, glow, dash)

    def circle2(self, x, y, r, color, w=2.0, a=1.0, glow=0.6, fill=None, fill_a=1.0, dash=None):
        if a <= 0.003:
            return

        def fn(c, g):
            if fill is not None and g < 0:
                p = fill_paint(fill, fill_a)
                p.setBlendMode(skia.BlendMode.kDstOut)
                c.drawCircle(x, y, r, p)
                return
            if fill is not None and not g:
                c.drawCircle(x, y, r, fill_paint(fill, fill_a))
            if w > 0 and g >= 0:
                if g:
                    c.drawCircle(x, y, r, stroke_paint(color, a * g, w * 1.8, dash=dash))
                else:
                    c.drawCircle(x, y, r, stroke_paint(color, a, w, dash=dash))
        fn.occluder = fill is not None and fill_a > 0.5
        self.op(fn, glow)

    def disc2(self, x, y, r, color, a=1.0, glow=1.0, halo=2.5):
        if a <= 0.003:
            return

        def fn(c, g):
            if g:
                c.drawCircle(x, y, r * halo, fill_paint(color, a * g * 0.8))
            else:
                c.drawCircle(x, y, r, fill_paint(color, a))
        self.op(fn, glow)

    def rect2(self, x, y, w_, h_, color, w=2.0, a=1.0, glow=0.5, r=0.0, fill=None, fill_a=1.0):
        if a <= 0.003:
            return
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w_, h_), r, r)

        def fn(c, g):
            if fill is not None and g < 0:
                p = fill_paint(fill, fill_a * a)
                p.setBlendMode(skia.BlendMode.kDstOut)
                c.drawRRect(rr, p)
                return
            if fill is not None and not g:
                c.drawRRect(rr, fill_paint(fill, fill_a * a))
            if w > 0:
                c.drawRRect(rr, stroke_paint(color, a * (g or 1), w * (1.8 if g else 1)))
        fn.occluder = fill is not None and fill_a * a > 0.5
        self.op(fn, glow)

    def tri2(self, pts, color, a=1.0, glow=0.6):
        path = skia.Path()
        path.moveTo(*pts[0])
        for p in pts[1:]:
            path.lineTo(*p)
        path.close()

        def fn(c, g):
            c.drawPath(path, fill_paint(color, a * (g if g else 1)))
        self.op(fn, glow)

    def arrow2(self, x0, y0, x1, y1, color, w=2.0, a=1.0, head=14.0, glow=0.6, open_head=False, dash=None):
        if a <= 0.003:
            return
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        if L < 1e-3:
            return
        ux, uy = dx / L, dy / L
        hh = min(head, L * 0.6)
        bx, by = x1 - ux * hh, y1 - uy * hh
        if open_head:
            self.line2(x0, y0, x1, y1, color, w, a, glow, dash)
            self.poly2([bx - uy * hh * 0.5, x1, bx + uy * hh * 0.5], [by + ux * hh * 0.5, y1, by - ux * hh * 0.5],
                       color, w, a, glow)
        else:
            self.line2(x0, y0, bx + ux * 1.5, by + uy * 1.5, color, w, a, glow, dash)
            self.tri2([(x1, y1), (bx - uy * hh * 0.42, by + ux * hh * 0.42), (bx + uy * hh * 0.42, by - ux * hh * 0.42)],
                      color, a, glow)

    def text(self, x, y, s, size=28, color=WHITE, a=1.0, fnt="med", align="center", glow=0.0, rot=0.0):
        if a <= 0.003 or not s:
            return
        f = font(fnt, size)
        wdt = f.measureText(s)
        ox = {"center": -wdt / 2, "left": 0, "right": -wdt}[align]
        blob = skia.TextBlob(s, f)

        def fn(c, g):
            if rot:
                c.save()
                c.translate(x, y)
                c.rotate(rot)
                c.drawTextBlob(blob, ox, size * 0.35, fill_paint(color, a * (g if g else 1)))
                c.restore()
            else:
                c.drawTextBlob(blob, x + ox, y + size * 0.35, fill_paint(color, a * (g if g else 1)))
        self.op(fn, glow)
        return wdt

    def tw(self, s, size=28, fnt="med"):
        return font(fnt, size).measureText(s)

    def rich(self, x, y, parts, size=28, a=1.0, align="center", glow=0.0):
        """parts: list of (text, color, fontname)"""
        widths = [font(p[2] if len(p) > 2 else "med", size).measureText(p[0]) for p in parts]
        total = sum(widths)
        cx = {"center": x - total / 2, "left": x, "right": x - total}[align]
        for (p, wd) in zip(parts, widths):
            self.text(cx, y, p[0], size, p[1], a, p[2] if len(p) > 2 else "med", "left", glow)
            cx += wd

    # --- 3D primitives
    def poly3(self, P, color, w=2.0, a=1.0, glow=0.6, prog_=1.0, dash=None, depth_fade=None):
        P = np.asarray(P, float)
        if prog_ < 1:
            P = partial(P, prog_)
        if len(P) < 2 or a <= 0.003:
            return
        x, y, z = self.cam.project(P)
        ok = z > 0.05
        if ok.all():
            self.poly2(x, y, color, w, a, glow, dash)
            return
        # split at points behind the camera
        start = None
        for i in range(len(P) + 1):
            good = i < len(P) and ok[i]
            if good and start is None:
                start = i
            elif not good and start is not None:
                if i - start >= 2:
                    self.poly2(x[start:i], y[start:i], color, w, a, glow, dash)
                start = None

    def line3(self, p0, p1, color, w=2.0, a=1.0, glow=0.6, dash=None):
        self.poly3([p0, p1], color, w, a, glow, dash=dash)

    def dot3(self, P, r=7.0, color=GOLD, a=1.0, glow=1.0, halo=2.6):
        x, y, z = self.cam.project(P)
        if z <= 0.05:
            return
        self.disc2(float(x), float(y), r, color, a, glow, halo)

    def arrow3(self, p0, p1, color, w=2.5, a=1.0, head=16.0, glow=0.6, prog_=1.0, dash=None):
        p0 = np.asarray(p0, float)
        p1 = np.asarray(p1, float)
        p1 = p0 + (p1 - p0) * prog_
        x0, y0, z0 = self.cam.project(p0)
        x1, y1, z1 = self.cam.project(p1)
        if z0 <= 0.05 or z1 <= 0.05:
            return
        self.arrow2(float(x0), float(y0), float(x1), float(y1), color, w, a, head, glow, dash=dash)

    def text3(self, P, s, size=26, color=WHITE, a=1.0, fnt="med", dx=0.0, dy=0.0, align="center", glow=0.0):
        x, y, z = self.cam.project(P)
        if z <= 0.05:
            return
        self.text(float(x) + dx, float(y) + dy, s, size, color, a, fnt, align, glow)

    def circle3(self, center, normal, r, color, w=2.0, a=1.0, glow=0.6, prog_=1.0, n=160, start_vec=None, dash=None):
        P = circle_pts(center, normal, r, n, start_vec)
        self.poly3(P, color, w, a, glow, prog_, dash)


def circle_pts(center, normal, r, n=160, start_vec=None, a0=0.0, a1=2 * math.pi):
    nrm = unit(normal)
    u = unit(start_vec if start_vec is not None else (np.cross(nrm, [0, 0, 1]) if abs(nrm[2]) < 0.9 else np.cross(nrm, [1, 0, 0])))
    u = unit(u - nrm * (u @ nrm))
    v = np.cross(nrm, u)
    th = np.linspace(a0, a1, n)
    return np.asarray(center, float) + r * (np.outer(np.cos(th), u) + np.outer(np.sin(th), v))


# ------------------------------------------------------------------ stars
_rng = np.random.default_rng(42)
_SD = _rng.standard_normal((900, 3))
_SD /= np.linalg.norm(_SD, axis=1)[:, None]
_SB = _rng.uniform(0.15, 1.0, 900) ** 2.2
_SP = _rng.uniform(0, 6.28, 900)


def stars(fr, a=1.0, t=0.0):
    if a <= 0.01:
        return
    x, y, z = fr.cam.project_dir(_SD)
    ok = (z > 0.05) & (x > -10) & (x < W + 10) & (y > -10) & (y < H + 10)
    xs, ys, bs, ps = x[ok], y[ok], _SB[ok], _SP[ok]

    def fn(c, g):
        if g:
            return
        p = fill_paint(WHITE, 1)
        for xx, yy, b, ph in zip(xs, ys, bs, ps):
            tw = 0.75 + 0.25 * math.sin(t * 1.3 + ph)
            p.setColor4f(col((210, 220, 255), a * b * 0.55 * tw))
            c.drawCircle(float(xx), float(yy), 0.6 + 1.0 * b, p)
    fr.op(fn, 0)


# ------------------------------------------------------------------ globe
_COAST = None


def coast():
    global _COAST
    if _COAST is None:
        d = np.load(os.path.join(HERE, "coast.npz"))
        _COAST = [d[k].astype(float) for k in d.files]
    return _COAST


def _grid_lines():
    out = []
    lat = np.radians(np.linspace(-90, 90, 73))
    for lo in range(0, 360, 30):
        L = math.radians(lo)
        out.append(("mer", np.stack([np.cos(lat) * math.cos(L), np.cos(lat) * math.sin(L), np.sin(lat)], 1)))
    lon = np.radians(np.linspace(0, 360, 121))
    for la in (-60, -30, 0, 30, 60):
        A = math.radians(la)
        out.append(("eq" if la == 0 else "par",
                    np.stack([math.cos(A) * np.cos(lon), math.cos(A) * np.sin(lon), np.full_like(lon, math.sin(A))], 1)))
    return out


_GRID = _grid_lines()


def earth_matrix(spin, tilt_deg=0.0, tilt_az_deg=0.0):
    """Earth-fixed -> world. Spin about Earth's own z, then lean the axis by tilt toward azimuth."""
    return rz(math.radians(tilt_az_deg)) @ rx(math.radians(tilt_deg)) @ rz(spin)


def globe(fr, center, R, M, a=1.0, coast_a=1.0, grid_a=0.35, sun_dir=None, glow=0.5, rim=True,
          color_grid=OCEAN, color_land=LAND, lw=1.6, back=0.10):
    """Wireframe Earth. M: 3x3 Earth->world rotation."""
    if a <= 0.01:
        return
    center = np.asarray(center, float)
    cx, cy, cz = fr.cam.project(center)
    if cz <= 0.1:
        return
    rpx = R * fr.cam.f / cz
    # occluding disc
    fr.circle2(float(cx), float(cy), rpx, CYAN, w=0, a=a, glow=0, fill=(2, 6, 12), fill_a=a)
    campos = fr.cam.pos
    sun = None if sun_dir is None else unit(sun_dir)

    def draw_set(lines, colr, alpha, width, gl):
        for kind, V in lines:
            Pw = (V @ M.T)
            P = center + R * Pw
            view = campos - P
            front = np.einsum("ij,ij->i", Pw, view) > 0
            lit = np.ones(len(P)) if sun is None else np.clip(Pw @ sun * 3 + 0.6, 0.22, 1.0)
            x, y, z = fr.cam.project(P)
            # split into runs of equal visibility
            idx = np.flatnonzero(np.diff(front.astype(np.int8))) + 1
            bounds = np.concatenate([[0], idx, [len(P)]])
            for s, e in zip(bounds[:-1], bounds[1:]):
                e2 = min(e + 1, len(P))
                if e2 - s < 2:
                    continue
                if front[s]:
                    la = float(np.mean(lit[s:e2]))
                    fr.poly2(x[s:e2], y[s:e2], colr, width, alpha * la, gl)
                elif back > 0:
                    fr.poly2(x[s:e2], y[s:e2], colr, width * 0.8, alpha * back, 0)

    grid = [(k, v) for k, v in _GRID]
    draw_set([g for g in grid if g[0] != "eq"], color_grid, a * grid_a, lw * 0.8, glow * 0.4)
    draw_set([g for g in grid if g[0] == "eq"], color_grid, a * grid_a * 1.4, lw * 0.9, glow * 0.4)
    if coast_a > 0:
        draw_set([("c", c) for c in coast()], color_land, a * coast_a, lw, glow)
    if rim:
        fr.circle2(float(cx), float(cy), rpx, (120, 200, 255), w=1.6, a=a * 0.55, glow=0.9)
    if sun is not None:
        # terminator: great circle perpendicular to the sun direction (front half only)
        P = circle_pts(center, sun, R * 1.002, 180)
        view = campos - P
        front = np.einsum("ij,ij->i", P - center, view) > 0
        x, y, z = fr.cam.project(P)
        idx = np.flatnonzero(np.diff(front.astype(np.int8))) + 1
        bounds = np.concatenate([[0], idx, [len(P)]])
        for s, e in zip(bounds[:-1], bounds[1:]):
            if front[s] and e - s > 1:
                fr.poly2(x[s:e], y[s:e], GOLD, 1.4, a * 0.35, 0.3, dash=(6, 6))


def latlon(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])


# ------------------------------------------------------------------ axes & graphs
def axes3(fr, origin=(0, 0, 0), L=4.0, p=(1, 1, 1), labels=("x", "y", "z"), colors=(WHITE, WHITE, WHITE),
          a=1.0, ticks=True, neg=True, w=2.2, tick_step=1.0, label_a=1.0, lab_size=34, Lz=None):
    o = np.asarray(origin, float)
    E = np.eye(3)
    L0 = L
    for i in range(3):
        if p[i] <= 0:
            continue
        L = L0 if (i < 2 or Lz is None) else Lz
        s = -L if neg else 0.0
        a0 = o + E[i] * s
        a1 = o + E[i] * L
        end = a0 + (a1 - a0) * p[i]
        fr.line3(a0, end, colors[i], w, a * 0.9, 0.5)
        if p[i] > 0.97:
            # arrowhead
            x0, y0 = fr.cam.p2(o + E[i] * (L - 0.35))
            x1, y1 = fr.cam.p2(a1)
            fr.arrow2(x0, y0, x1, y1, colors[i], w, a, head=16, glow=0.6)
            if labels and labels[i]:
                fr.text3(o + E[i] * (L + 0.45), labels[i], lab_size, colors[i], a * label_a * clamp((p[i] - 0.97) * 30),
                         "math", glow=0.3)
        if ticks:
            n = int(L / tick_step)
            for k in range(-n if neg else 1, n):
                if k == 0:
                    continue
                q = o + E[i] * k * tick_step
                if (k * tick_step - s) / (L - s) > p[i]:
                    continue
                j = (i + 1) % 3 if i != 2 else 0
                d = E[j] * 0.09
                fr.line3(q - d, q + d, colors[i], 1.5, a * 0.6, 0.2)


def grid_plane(fr, origin=(0, 0, 0), L=4.0, step=1.0, plane="xy", color=BLUE, a=0.25, p=1.0, w=1.0):
    o = np.asarray(origin, float)
    i, j = {"xy": (0, 1), "xz": (0, 2), "yz": (1, 2)}[plane]
    E = np.eye(3)
    n = int(round(L / step))
    for k in range(-n, n + 1):
        v = k * step
        fr.poly3([o + E[i] * v - E[j] * L, o + E[i] * v + E[j] * L], color, w, a, 0.15, prog_=p)
        fr.poly3([o + E[j] * v - E[i] * L, o + E[j] * v + E[i] * L], color, w, a, 0.15, prog_=p)


class Graph:
    """2D graph frame in screen space."""

    def __init__(self, x, y, w, h, xr, yr):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.xr, self.yr = xr, yr

    def X(self, v):
        return self.x + (np.asarray(v, float) - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.w

    def Y(self, v):
        return self.y + self.h - (np.asarray(v, float) - self.yr[0]) / (self.yr[1] - self.yr[0]) * self.h

    def axes(self, fr, a=1.0, p=1.0, xlabel="", ylabel="", color=WHITE, y0=None, w=2.0, lab_font="med", lab_size=22):
        yb = self.Y(self.yr[0] if y0 is None else y0)
        xl = self.X(self.xr[0])
        px = p
        fr.arrow2(xl, float(yb), xl + (self.w + 30) * px, float(yb), color, w, a, 12, 0.4)
        fr.arrow2(xl, self.y + self.h, xl, self.y + self.h - (self.h + 30) * px, color, w, a, 12, 0.4)
        if xlabel:
            fr.text(xl + self.w + 40, float(yb) + 26, xlabel, lab_size, color, a * clamp(p * 3 - 2), lab_font, "right")
        if ylabel:
            fr.text(xl + 12, self.y - 22, ylabel, lab_size, color, a * clamp(p * 3 - 2), lab_font, "left")

    def curve(self, fr, xs, ys, color, w=2.6, a=1.0, glow=0.8, prog_=1.0, dash=None):
        X, Y = self.X(xs), self.Y(ys)
        P = np.stack([X, Y], 1)
        if prog_ < 1:
            P = partial(P, prog_)
        if len(P) >= 2:
            fr.poly2(P[:, 0], P[:, 1], color, w, a, glow, dash)
        return P


# ------------------------------------------------------------------ captions (top line, word reveal)
def caption(fr, text, t, t0, t1, t_end, size=36, y=86, maxw=1560, a=1.0):
    """Typed caption: words appear across [t0, t0+0.8*(t1-t0)], hold until t_end, fade out."""
    if t < t0 - 0.05 or t > t_end + 0.3:
        return
    fade_out = clamp((t_end + 0.25 - t) / 0.25)
    words = text.split(" ")
    f = font("med", size)
    space = f.measureText(" ")
    # wrap
    lines, cur, cw = [], [], 0.0
    for wd in words:
        ww = f.measureText(wd)
        if cur and cw + space + ww > maxw:
            lines.append(cur)
            cur, cw = [], 0.0
        cur.append((wd, ww))
        cw += (space if len(cur) > 1 else 0) + ww
    if cur:
        lines.append(cur)
    total = sum(len(wd) + 1 for wd in words)
    span = max(0.4, (t1 - t0) * 0.82)
    k = 0
    lh = size * 1.32
    y0 = y - (len(lines) - 1) * lh / 2
    for li, ln in enumerate(lines):
        lw = sum(w for _, w in ln) + space * (len(ln) - 1)
        x = W / 2 - lw / 2
        for wd, ww in ln:
            ts = t0 + span * k / total
            aw = clamp((t - ts) / 0.22) * fade_out * a
            k += len(wd) + 1
            has_num = any(ch.isdigit() for ch in wd)
            colr = GOLD if has_num else WHITE
            fr.text(x, y0 + li * lh, wd, size, colr, aw * 0.94, "med", "left", glow=0.12 if has_num else 0.0)
            x += ww + space


def points2(fr, xs, ys, color, size=2.0, a=1.0, glow=0.0):
    if a <= 0.003 or len(xs) == 0:
        return
    pts = [skia.Point(float(x), float(y)) for x, y in zip(xs, ys)]

    def fn(c, g):
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap,
                       StrokeWidth=size * (2.2 if g else 1), Color4f=col(color, a * (g if g else 1)))
        c.drawPoints(skia.Canvas.kPoints_PointMode, pts, p)
    fr.op(fn, glow)


def shake(t, t0, dur=0.6, amp=10.0):
    if t < t0 or t > t0 + dur:
        return (0.0, 0.0)
    k = 1 - (t - t0) / dur
    return (amp * k * math.sin(t * 91.0), amp * k * math.cos(t * 77.0))
