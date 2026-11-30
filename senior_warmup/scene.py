"""Frame renderer: first-person rhythm corridor, targets, hit physics, HUD,
guide panel and full-screen title cards."""
import math
import os
import random
import numpy as np
import skia

from timeline import (BEAT, BAR, W, H, SPEED, SECTIONS, LEVELS, LEVEL_SEC, LEVEL_EVENTS,
                      PREVIEW_OFFSET, WINDOWS, MOVES, TOTAL_TIME, TOTAL_MOVES, section_at,
                      window_index_at_beat)
import character as CHR

HERE = os.path.dirname(os.path.abspath(__file__))

LCOL = (60, 185, 255)
RCOL = (255, 140, 45)
GOLD = (255, 214, 90)
WHITE = (255, 255, 255)

THEMES = {
    'amber': dict(top=(9, 5, 3), hor=(70, 32, 10), neon=(255, 176, 58), neon2=(255, 112, 36),
                  floor=(16, 12, 10), lane=(52, 42, 34), side=(24, 17, 12), hazard=(255, 92, 64), sky='rays'),
    'teal': dict(top=(2, 7, 11), hor=(8, 52, 62), neon=(40, 232, 210), neon2=(70, 150, 255),
                 floor=(9, 15, 19), lane=(30, 46, 52), side=(10, 22, 28), hazard=(255, 84, 124), sky='aurora'),
    'sunset': dict(top=(12, 3, 22), hor=(96, 16, 72), neon=(255, 72, 172), neon2=(255, 150, 60),
                   floor=(17, 9, 21), lane=(50, 30, 56), side=(26, 12, 32), hazard=(255, 178, 40), sky='sun'),
    'night': dict(top=(2, 3, 11), hor=(18, 24, 64), neon=(120, 150, 255), neon2=(185, 120, 255),
                  floor=(9, 10, 19), lane=(28, 32, 54), side=(12, 14, 30), hazard=(150, 140, 255), sky='stars'),
}

CAM_H = 1.55
PITCH0 = 0.14
F0 = 800.0
NEAR = 0.12
LANES = [-0.69, -0.23, 0.23, 0.69]
LANE_W = 0.42
PAD_Z = 2.1
Z_HIT = {'card': 1.35, 'cardhi': 1.35, 'knee': 1.55, 'ring': 1.75, 'tile': PAD_Z, 'heel': PAD_Z,
         'wall': 0.35, 'wallsoft': 0.35, 'bar': 0.35}
FAR = 64.0
WALL_X = 3.0
WALL_H = 3.4

TIERS = [(0, 'GOOD', (110, 230, 120)), (16, 'GREAT', (70, 210, 255)), (40, 'SUPER', (255, 222, 70)),
         (80, 'EXCELLENT', (255, 150, 50)), (130, 'CHAMPION', (255, 90, 190))]


def C(rgb, a=1.0):
    return skia.Color(int(rgb[0]), int(rgb[1]), int(rgb[2]), int(max(0, min(1, a)) * 255))


def mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def s5(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (x * 6 - 15) + 10)


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def fog(z):
    f = 1.0 if z < 6 else math.exp(-(z - 6) / 24.0)
    return f * s5((FAR - z) / 14.0)


def pop_scale(a):
    if a < 0:
        return 0.0
    return 1 - 0.45 * math.exp(-8 * a) * math.cos(20 * a)


# ----------------------------------------------------------------------------
class Cam:
    def __init__(self, x, y, pitch, roll, f):
        sp, cp = math.sin(pitch), math.cos(pitch)
        cr, sr = math.cos(roll), math.sin(roll)
        # right = (1,0,0), up = (0,cp,sp), fwd = (0,-sp,cp)
        self.r = (cr, cp * sr, sp * sr)
        self.u = (-sr, cp * cr, sp * cr)
        self.fw = (0.0, -sp, cp)
        self.x, self.y = x, y
        self.f = f
        self.vp = (W / 2 + f * (sp * sr) / cp, H / 2 - f * (sp * cr) / cp)

    def to_cam(self, X, Y, Z):
        dx, dy, dz = X - self.x, Y - self.y, Z
        r, u, w = self.r, self.u, self.fw
        return (dx * r[0] + dy * r[1] + dz * r[2], dx * u[0] + dy * u[1] + dz * u[2],
                dx * w[0] + dy * w[1] + dz * w[2])

    def vec(self, X, Y, Z):
        r, u, w = self.r, self.u, self.fw
        return (X * r[0] + Y * r[1] + Z * r[2], X * u[0] + Y * u[1] + Z * u[2],
                X * w[0] + Y * w[1] + Z * w[2])

    def proj(self, X, Y, Z):
        xc, yc, zc = self.to_cam(X, Y, Z)
        if zc < NEAR:
            zc = NEAR
        return W / 2 + self.f * xc / zc, H / 2 - self.f * yc / zc, zc

    def plane(self, O, U, V):
        p0 = self.to_cam(*O)
        uc = self.vec(*U)
        vc = self.vec(*V)
        f = self.f
        M = skia.Matrix.MakeAll(
            f * uc[0] + W / 2 * uc[2], f * vc[0] + W / 2 * vc[2], f * p0[0] + W / 2 * p0[2],
            -f * uc[1] + H / 2 * uc[2], -f * vc[1] + H / 2 * vc[2], -f * p0[1] + H / 2 * p0[2],
            uc[2], vc[2], p0[2])
        return M, p0[2], uc[2], vc[2]


def clip_poly(poly, zf):
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        za, zb = zf(a), zf(b)
        ina, inb = za >= NEAR, zb >= NEAR
        if ina:
            out.append(a)
        if ina != inb:
            t = (NEAR - za) / (zb - za)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def poly_path(pts, close=True):
    p = skia.Path()
    p.moveTo(pts[0][0], pts[0][1])
    for q in pts[1:]:
        p.lineTo(q[0], q[1])
    if close:
        p.close()
    return p


def draw_plane(cv, cam, O, U, V, w, h, fn):
    """Draw fn(canvas) in a local metric frame (u right, v down) of size w x h."""
    M, z0, zu, zv = cam.plane(O, U, V)
    zf = lambda p: z0 + p[0] * zu + p[1] * zv
    poly = [(0, 0), (w, 0), (w, h), (0, h)]
    zs = [zf(p) for p in poly]
    if max(zs) < NEAR:
        return False
    clipped = min(zs) < NEAR
    if clipped:
        poly = clip_poly(poly, zf)
        if len(poly) < 3:
            return False
    cv.save()
    cv.concat(M)
    if clipped:
        cv.clipPath(poly_path(poly), doAntiAlias=True)
    fn(cv)
    cv.restore()
    return True


def world_poly(cv, cam, pts, paint):
    """Draw a world-space planar polygon with near clipping."""
    cpts = [cam.to_cam(*p) for p in pts]
    out = []
    n = len(cpts)
    for i in range(n):
        a, b = cpts[i], cpts[(i + 1) % n]
        if a[2] >= NEAR:
            out.append(a)
        if (a[2] >= NEAR) != (b[2] >= NEAR):
            t = (NEAR - a[2]) / (b[2] - a[2])
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, NEAR))
    if len(out) < 3:
        return
    f = cam.f
    sp = [(W / 2 + f * x / z, H / 2 - f * y / z) for x, y, z in out]
    cv.drawPath(poly_path(sp), paint)


def world_line(cv, cam, a, b, paint, width_m=None):
    ca, cb = cam.to_cam(*a), cam.to_cam(*b)
    if ca[2] < NEAR and cb[2] < NEAR:
        return
    if ca[2] < NEAR or cb[2] < NEAR:
        if ca[2] < NEAR:
            ca, cb = cb, ca
        t = (NEAR - ca[2]) / (cb[2] - ca[2])
        cb = tuple(ca[i] + (cb[i] - ca[i]) * t for i in range(3))
    f = cam.f
    if width_m is not None:
        zc = min(ca[2], cb[2])
        paint.setStrokeWidth(max(1.0, f * width_m / max(zc, 0.3)))
    cv.drawLine(W / 2 + f * ca[0] / ca[2], H / 2 - f * ca[1] / ca[2],
                W / 2 + f * cb[0] / cb[2], H / 2 - f * cb[1] / cb[2], paint)


# ----------------------------------------------------------------------------
# icons drawn in a unit box (0..1)
def icon_fist(cv, col, dark):
    p = skia.Paint(AntiAlias=True, Color=col)
    d = skia.Paint(AntiAlias=True, Color=dark, Style=skia.Paint.kStroke_Style, StrokeWidth=0.022)
    cv.drawRoundRect(skia.Rect(0.27, 0.42, 0.73, 0.70), 0.09, 0.09, p)
    cv.drawRect(skia.Rect(0.37, 0.66, 0.63, 0.80), p)
    for i in range(4):
        x0 = 0.27 + i * 0.117
        r = skia.Rect(x0, 0.27 + (0.02 if i in (0, 3) else 0), x0 + 0.112, 0.50)
        cv.drawRoundRect(r, 0.05, 0.05, p)
        cv.drawRoundRect(r, 0.05, 0.05, d)
    th = skia.Rect(0.25, 0.50, 0.60, 0.61)
    cv.drawRoundRect(th, 0.05, 0.05, p)
    cv.drawRoundRect(th, 0.05, 0.05, d)


def icon_chevrons(cv, col, up=True, n=2, y0=0.25, size=0.2):
    p = skia.Paint(AntiAlias=True, Color=col, Style=skia.Paint.kStroke_Style, StrokeWidth=0.075,
                   StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
    for i in range(n):
        y = y0 + i * size * 0.85
        if up:
            cv.drawPath(poly_path([(0.5 - size, y + size * 0.8), (0.5, y), (0.5 + size, y + size * 0.8)], False), p)
        else:
            cv.drawPath(poly_path([(0.5 - size, y), (0.5, y + size * 0.8), (0.5 + size, y)], False), p)


def icon_foot(cv, col, mirror=False, heel=False):
    cv.save()
    if mirror:
        cv.translate(1, 0)
        cv.scale(-1, 1)
    p = skia.Paint(AntiAlias=True, Color=col)
    sole = skia.Path()
    sole.moveTo(0.50, 0.30)
    sole.cubicTo(0.66, 0.30, 0.70, 0.48, 0.64, 0.62)
    sole.cubicTo(0.60, 0.72, 0.64, 0.86, 0.52, 0.90)
    sole.cubicTo(0.40, 0.92, 0.36, 0.82, 0.39, 0.70)
    sole.cubicTo(0.42, 0.58, 0.32, 0.46, 0.36, 0.38)
    sole.cubicTo(0.38, 0.32, 0.44, 0.30, 0.50, 0.30)
    cv.drawPath(sole, p)
    toes = [(0.37, 0.235, 0.050), (0.46, 0.20, 0.044), (0.545, 0.205, 0.040), (0.62, 0.23, 0.035), (0.675, 0.28, 0.030)]
    for x, y, r in toes:
        cv.drawOval(skia.Rect(x - r, y - r * 1.15, x + r, y + r * 1.15), p)
    if heel:
        h = skia.Paint(AntiAlias=True, Color=col, Style=skia.Paint.kStroke_Style, StrokeWidth=0.03)
        cv.drawCircle(0.52, 0.82, 0.13, h)
    cv.restore()


def icon_knee(cv, col):
    icon_chevrons(cv, col, True, 3, 0.20, 0.2)


# ----------------------------------------------------------------------------
class Renderer:
    def __init__(self, poses):
        self.poses = CHR.PoseTrack(poses)
        self.surf = skia.Surface(W, H)
        self.half = skia.Surface(W // 2, H // 2)
        self.q = skia.Surface(W // 4, H // 4)
        self.qb = skia.Surface(W // 4, H // 4)
        self.e = skia.Surface(W // 8, H // 8)
        self.eb = skia.Surface(W // 8, H // 8)
        self.fonts = self._fonts()
        rng = random.Random(7)
        self.dust = [(rng.uniform(-3, 3), rng.uniform(0.1, 4.0), rng.uniform(0, FAR), rng.uniform(0.012, 0.03))
                     for _ in range(110)]
        self.stars = [(rng.uniform(0, W), rng.uniform(0, H * 0.55), rng.uniform(0.6, 2.2), rng.uniform(0, 6.28))
                      for _ in range(160)]
        self.block_h = [rng.uniform(0.25, 1.0) for _ in range(512)]
        self.speed = [(rng.uniform(0, 2 * math.pi), rng.uniform(0, 1), rng.uniform(0.18, 0.5),
                       rng.uniform(2, 7), rng.uniform(0.3, 0.9)) for _ in range(110)]
        self.view = CHR.FigureView()
        thr = 0.42
        k = 1.0 / (1 - thr)
        self.thresh = skia.ColorFilters.Matrix([k, 0, 0, 0, -thr * k,
                                                0, k, 0, 0, -thr * k,
                                                0, 0, k, 0, -thr * k,
                                                0, 0, 0, 1, 0])

    def _fonts(self):
        self._keep = []
        def var(path, wght):
            tf = skia.Typeface.MakeFromFile(os.path.join(HERE, path))
            c = skia.FontArguments.VariationPosition.Coordinate(0x77676874, wght)
            coords = skia.FontArguments.VariationPosition.Coordinates([c])
            vp = skia.FontArguments.VariationPosition(coords)
            fa = skia.FontArguments()
            fa.setVariationDesignPosition(vp)
            out = tf.makeClone(fa)
            self._keep.append((c, coords, vp, fa, tf))
            return out
        return {
            'blackit': var('MontserratItalic.ttf', 900),
            'boldit': var('MontserratItalic.ttf', 800),
            'bold': var('Montserrat.ttf', 800),
            'semi': var('Montserrat.ttf', 600),
            'med': var('Montserrat.ttf', 500),
            'title': skia.Typeface.MakeFromFile(os.path.join(HERE, 'RussoOne-Regular.ttf')),
        }

    # ------------------------------------------------------------------ text
    def font(self, name, size):
        f = skia.Font(self.fonts[name], size)
        f.setEdging(skia.Font.Edging.kAntiAlias)
        f.setSubpixel(True)
        return f

    def text(self, cv, s, x, y, name, size, color, align='center', alpha=1.0, stroke=None,
             shadow=True, spacing=0.0, maxw=None, grad=None):
        f = self.font(name, size)
        wdt = f.measureText(s) + spacing * size * (len(s) - 1)
        if maxw and wdt > maxw:
            sc = maxw / wdt
            f = self.font(name, size * sc)
            wdt = maxw
            size = size * sc
        if align == 'center':
            x0 = x - wdt / 2
        elif align == 'right':
            x0 = x - wdt
        else:
            x0 = x

        def draw(paint, dx=0, dy=0):
            if spacing == 0:
                cv.drawString(s, x0 + dx, y + dy, f, paint)
            else:
                xx = x0
                for ch in s:
                    cv.drawString(ch, xx + dx, y + dy, f, paint)
                    xx += f.measureText(ch) + spacing * size
        if shadow:
            sp = skia.Paint(AntiAlias=True, Color=C((0, 0, 0), 0.55 * alpha),
                            MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.06))
            draw(sp, size * 0.02, size * 0.05)
        if stroke:
            sp = skia.Paint(AntiAlias=True, Color=C(stroke[0], alpha), Style=skia.Paint.kStroke_Style,
                            StrokeWidth=stroke[1], StrokeJoin=skia.Paint.kRound_Join)
            draw(sp)
        p = skia.Paint(AntiAlias=True, Color=C(color, alpha))
        if grad:
            p.setShader(skia.GradientShader.MakeLinear(
                [skia.Point(0, y - size * 0.8), skia.Point(0, y + size * 0.1)],
                [C(grad[0], alpha), C(grad[1], alpha)]))
        draw(p)
        return wdt

    def local_text(self, c, s, x, y, size, color):
        f = self.font('bold', 100)
        tw = f.measureText(s)
        c.save()
        c.translate(x, y)
        k = size / 100.0
        c.scale(k, k)
        c.drawString(s, -tw / 2, 0, f, skia.Paint(AntiAlias=True, Color=color))
        c.restore()

    # ------------------------------------------------------------------ main
    def frame(self, t):
        cv = self.surf.getCanvas()
        sec = section_at(t)
        kind = sec['kind']
        a_sec = t - sec['start'] * BAR
        if kind in ('level', 'preview'):
            gt = t + (PREVIEW_OFFSET if kind == 'preview' else 0.0)
            lvl = 2 if kind == 'preview' else sec['level']
            lsec = LEVEL_SEC[lvl]
            self.render_game(cv, gt, lvl, lsec, a_sec if kind == 'level' else 10.0)
            if kind == 'preview':
                self.preview_overlay(cv, t)
        else:
            self.render_card(cv, t, sec, a_sec)
        # flashes at every section start
        if sec['start'] > 0 and a_sec < 0.5:
            fl = 0.55 * math.exp(-a_sec * 9)
            cv.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C(WHITE, fl)))
        if t < 0.5:
            cv.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C((0, 0, 0), 1 - s5(t / 0.5))))
        end = TOTAL_TIME - t
        if end < 2.2:
            cv.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Color=C((0, 0, 0), s5((2.2 - end) / 2.0))))
        return self.surf

    # ================================================================ GAME
    def render_game(self, cv, t, lvl, lsec, a_sec):
        th = THEMES[LEVELS[lvl]['theme']]
        v = self.poses.at(t)
        g = lambda c: float(v[CHR.IX[c]])
        warp = 1.0 - 0.28 * math.exp(-max(a_sec, 0) * 3.5) if a_sec < 5 else 1.0
        cam = Cam(g('cx'), CAM_H + g('cy'), PITCH0 + g('cpitch'), g('croll'), F0 * warp)
        beat = t / BEAT
        kp = math.exp(-((beat % 1.0)) * 4.5)
        self.cam, self.t, self.th, self.kp, self.beat = cam, t, th, kp, beat
        self.draw_background(cv, cam, th, t, kp)
        self.draw_env(cv, cam, th, t, kp)
        evs = LEVEL_EVENTS[lvl]
        self.draw_pads(cv, cam, th, t, evs)
        self.draw_objects(cv, cam, th, t, evs)
        self.bloom(cv, 0.85)
        self.vignette(cv)
        self.hud(cv, t, lvl, lsec, evs, th, v)

    # ---------------------------------------------------------- background
    def draw_background(self, cv, cam, th, t, kp):
        vx, vy = cam.vp
        p = skia.Paint()
        p.setShader(skia.GradientShader.MakeLinear(
            [skia.Point(0, 0), skia.Point(0, H)],
            [C(th['top']), C(th['hor']), C(th['floor'])], [0, clamp(vy / H, 0.05, 0.95), clamp(vy / H, 0.05, 0.95) + 0.001]))
        cv.drawPaint(p)
        sky = th['sky']
        if sky == 'stars':
            for x, y, r, ph in self.stars:
                a = 0.35 + 0.35 * math.sin(t * 1.3 + ph)
                cv.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C((220, 230, 255), a)))
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(vx, vy), 760,
                                                   [C(th['neon'], 0.42 + 0.1 * kp), C(th['neon'], 0.12), C(th['neon'], 0)],
                                                   [0, 0.35, 1]))
        cv.drawCircle(vx, vy, 760, g)
        if sky == 'sun':
            r = 230
            cv.save()
            cv.clipRect(skia.Rect(0, 0, W, vy + 6))
            sp = skia.Paint(AntiAlias=True)
            sp.setShader(skia.GradientShader.MakeLinear(
                [skia.Point(0, vy - r), skia.Point(0, vy)], [C((255, 226, 110)), C((255, 70, 150))]))
            path = skia.Path()
            path.addCircle(vx, vy - r * 0.25, r)
            for i in range(7):
                yy = vy - r * 0.25 + i * 26 - 10
                hgt = 3 + i * 2.2
                path.addRect(skia.Rect(vx - r - 5, yy, vx + r + 5, yy + hgt), skia.PathDirection.kCW)
            path.setFillType(skia.PathFillType.kEvenOdd)
            cv.drawPath(path, sp)
            cv.restore()
        if sky in ('rays', 'aurora', 'sun'):
            n = 9
            for i in range(n):
                ang = -math.pi / 2 + (i - (n - 1) / 2) * 0.33 + 0.12 * math.sin(t * 0.25 + i * 1.7)
                wdt = 0.07 + 0.03 * math.sin(t * 0.6 + i)
                L = 1500
                pts = [(vx, vy), (vx + L * math.cos(ang - wdt), vy + L * math.sin(ang - wdt)),
                       (vx + L * math.cos(ang + wdt), vy + L * math.sin(ang + wdt))]
                rp = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
                rp.setShader(skia.GradientShader.MakeRadial(skia.Point(vx, vy), L,
                                                            [C(th['neon'], 0.10 + 0.05 * kp), C(th['neon'], 0)]))
                cv.drawPath(poly_path(pts), rp)

    # ---------------------------------------------------------- environment
    def beat_z(self, k, t, period=BEAT):
        return PAD_Z + SPEED * (k * period - t)

    def draw_env(self, cv, cam, th, t, kp):
        neon, neon2 = th['neon'], th['neon2']
        # base floor
        fp = skia.Paint(AntiAlias=True, Color=C(th['floor']))
        world_poly(cv, cam, [(-WALL_X, 0, 0.0), (WALL_X, 0, 0.0), (WALL_X, 0, FAR), (-WALL_X, 0, FAR)], fp)
        # side walls (dark)
        for sx in (-1, 1):
            wp = skia.Paint(AntiAlias=True)
            world_poly(cv, cam, [(sx * WALL_X, 0, 0.0), (sx * WALL_X, WALL_H, 0.0),
                                 (sx * WALL_X, WALL_H, FAR), (sx * WALL_X, 0, FAR)],
                       skia.Paint(AntiAlias=True, Color=C(th['side'])))
        # lane tiles (quarter beat rows)
        q = BEAT / 2
        k0 = math.floor((t - (PAD_Z - 0.0) / SPEED) / q) - 1
        rows = []
        k = k0
        while True:
            z = PAD_Z + SPEED * (k * q - t)
            if z > 46:
                break
            rows.append((k, z))
            k += 1
        L = SPEED * q
        for k, z in reversed(rows):
            z0, z1 = z + 0.08, z + L - 0.08
            if z1 < 0.05:
                continue
            fz = fog(max(z0, 0.5))
            for li, lx in enumerate(LANES):
                col = mix(th['floor'], th['lane'], fz)
                world_poly(cv, cam, [(lx - LANE_W / 2 + 0.02, 0.001, z0), (lx + LANE_W / 2 - 0.02, 0.001, z0),
                                     (lx + LANE_W / 2 - 0.02, 0.001, z1), (lx - LANE_W / 2 + 0.02, 0.001, z1)],
                           skia.Paint(AntiAlias=True, Color=C(col)))
        # beat lines across the lanes
        kb0 = math.floor(t / BEAT - 1)
        for k in range(kb0, kb0 + 13):
            z = self.beat_z(k, t)
            if z < 0.2 or z > 56:
                continue
            down = (k % 4 == 0)
            a = fog(z) * (0.55 if down else 0.25)
            lp = skia.Paint(AntiAlias=True, Color=C(neon, a), Style=skia.Paint.kStroke_Style)
            world_line(cv, cam, (-0.95, 0.003, z), (0.95, 0.003, z), lp, 0.035 if down else 0.02)
        # long neon edge lines
        for x in (-0.95, 0.95, -WALL_X, WALL_X):
            segs = [0.3, 2, 4, 7, 11, 16, 23, 32, 44, 60]
            for i in range(len(segs) - 1):
                za, zb = segs[i], segs[i + 1]
                a = fog((za + zb) / 2) * (0.85 if abs(x) < 1 else 0.6)
                lp = skia.Paint(AntiAlias=True, Color=C(neon, a), Style=skia.Paint.kStroke_Style,
                                StrokeCap=skia.Paint.kRound_Cap)
                world_line(cv, cam, (x, 0.004, za), (x, 0.004, zb), lp, 0.03)
        for sx in (-1, 1):
            segs = [0.3, 3, 7, 12, 19, 28, 40, 60]
            for i in range(len(segs) - 1):
                za, zb = segs[i], segs[i + 1]
                a = fog((za + zb) / 2) * 0.55
                lp = skia.Paint(AntiAlias=True, Color=C(neon2, a), Style=skia.Paint.kStroke_Style)
                world_line(cv, cam, (sx * WALL_X, WALL_H, za), (sx * WALL_X, WALL_H, zb), lp, 0.04)
        # pillars + arches on every beat
        for k in range(kb0, kb0 + 14):
            z = self.beat_z(k, t) - 1.0
            if z < 0.15 or z > FAR - 2:
                continue
            fz = fog(z)
            down = (k % 4 == 0)
            a = fz * (0.45 + 0.55 * kp)
            for sx in (-1, 1):
                pp = skia.Paint(AntiAlias=True, Color=C(neon, a), Style=skia.Paint.kStroke_Style,
                                StrokeCap=skia.Paint.kRound_Cap)
                world_line(cv, cam, (sx * WALL_X, 0, z), (sx * WALL_X, WALL_H, z), pp, 0.07)
                # dark panel light strips
                sp2 = skia.Paint(AntiAlias=True, Color=C(neon2, fz * 0.35), Style=skia.Paint.kStroke_Style)
                world_line(cv, cam, (sx * WALL_X, 1.2, z + 1.2), (sx * WALL_X, 2.2, z + 1.2), sp2, 0.05)
            if down:
                ap = skia.Paint(AntiAlias=True, Color=C(neon2, fz * (0.5 + 0.5 * kp)),
                                Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
                world_line(cv, cam, (-WALL_X, WALL_H, z), (WALL_X, WALL_H, z), ap, 0.08)
                for sx in (-1, 1):
                    world_line(cv, cam, (sx * WALL_X, WALL_H - 0.9, z), (sx * (WALL_X - 0.9), WALL_H, z), ap, 0.05)
        # equalizer blocks along both sides
        hb = BEAT / 2
        kb = math.floor(t / hb) - 2
        blocks = []
        for k in range(kb, kb + 32):
            z = PAD_Z + SPEED * (k * hb - t) - 0.5
            if z < -2 or z > 50:
                continue
            blocks.append((k, z))
        for k, z in reversed(blocks):
            for sx in (-1, 1):
                hh = 0.10 + 0.42 * self.block_h[(k * 2 + (sx > 0)) % 512] * (0.6 + 0.4 * kp)
                x0, x1 = sx * 1.85, sx * 2.75
                z0, z1 = z, z + SPEED * hb - 1.2
                fz = fog(max(z0, 0.5))
                body = mix(th['floor'], mix(th['side'], th['lane'], 0.6), fz)
                world_poly(cv, cam, [(x0, 0, z0), (x0, hh, z0), (x0, hh, z1), (x0, 0, z1)],
                           skia.Paint(AntiAlias=True, Color=C(mix(body, (0, 0, 0), 0.25))))
                world_poly(cv, cam, [(x0, 0, z0), (x1, 0, z0), (x1, hh, z0), (x0, hh, z0)],
                           skia.Paint(AntiAlias=True, Color=C(body)))
                if cam.y > hh:
                    world_poly(cv, cam, [(x0, hh, z0), (x1, hh, z0), (x1, hh, z1), (x0, hh, z1)],
                               skia.Paint(AntiAlias=True, Color=C(mix(body, th['neon'], 0.25 * fz))))
                ep = skia.Paint(AntiAlias=True, Color=C(th['neon'], fz * (0.5 + 0.4 * kp)), Style=skia.Paint.kStroke_Style)
                world_line(cv, cam, (x0, hh, z0), (x1, hh, z0), ep, 0.025)
        # floating dust
        for x, y, z0, r in self.dust:
            z = (z0 - SPEED * 0.6 * t) % FAR
            if z < 2.5:
                continue
            sx, sy, zc = cam.proj(x, y, z)
            a = fog(z) * 0.7
            cv.drawCircle(sx, sy, max(0.8, cam.f * r / zc), skia.Paint(AntiAlias=True, Color=C(mix(th['neon'], WHITE, 0.5), a)))

    # ---------------------------------------------------------- player pads
    def draw_pads(self, cv, cam, th, t, evs):
        flash = [0.0] * 4
        warn = [0.0] * 4
        for e in evs:
            if e['kind'] in ('tile', 'heel'):
                dt = t - e['t']
                if 0 <= dt < 0.6:
                    flash[e['p']] = max(flash[e['p']], math.exp(-dt * 6))
                elif -0.45 < dt < 0:
                    warn[e['p']] = max(warn[e['p']], 1 + dt / 0.45)
        for i, lx in enumerate(LANES):
            col = LCOL if i < 2 else RCOL
            x0, x1 = lx - LANE_W / 2 + 0.015, lx + LANE_W / 2 - 0.015
            z0, z1 = 1.80, 2.40
            base = mix((58, 58, 64), col, 0.12 + 0.25 * warn[i])
            base = mix(base, mix(col, WHITE, 0.3), flash[i])

            def fn(c, base=base, col=col, i=i):
                p = skia.Paint(AntiAlias=True, Color=C(base))
                c.drawRoundRect(skia.Rect(0, 0, x1 - x0, z1 - z0), 0.05, 0.05, p)
                bp = skia.Paint(AntiAlias=True, Color=C(mix(col, WHITE, 0.2), 0.35 + 0.65 * max(flash[i], warn[i] * 0.6)),
                                Style=skia.Paint.kStroke_Style, StrokeWidth=0.018)
                c.drawRoundRect(skia.Rect(0, 0, x1 - x0, z1 - z0), 0.05, 0.05, bp)
            draw_plane(cv, cam, (x0, 0.004, z1), (1, 0, 0), (0, 0, -1), x1 - x0, z1 - z0, fn)

    # ---------------------------------------------------------- objects
    def draw_objects(self, cv, cam, th, t, evs):
        items = []
        for e in evs:
            dt = e['t'] - t
            if dt > 8.5 or dt < -1.4:
                continue
            z = Z_HIT[e['kind']] + SPEED * dt
            if z > FAR:
                continue
            items.append((z if dt >= 0 else Z_HIT[e['kind']] + 0.3, e, dt))
        items.sort(key=lambda it: -it[0])
        for z, e, dt in items:
            k = e['kind']
            if k in ('wall', 'wallsoft', 'bar'):
                zz = Z_HIT[k] + SPEED * dt
                if k == 'bar':
                    self.draw_bar(cv, cam, th, e, zz)
                else:
                    self.draw_wall(cv, cam, th, e, zz)
                continue
            if dt >= 0:
                if k in ('card', 'cardhi', 'knee'):
                    self.draw_card(cv, cam, e, Z_HIT[k] + SPEED * dt, dt)
                elif k in ('tile', 'heel'):
                    self.draw_tile(cv, cam, e, Z_HIT[k] + SPEED * dt, dt)
                elif k == 'ring':
                    self.draw_ring(cv, cam, e, Z_HIT[k] + SPEED * dt, dt, 1.0, 1.0)
            else:
                a = -dt
                if k in ('card', 'cardhi', 'knee'):
                    self.fx_card(cv, cam, e, a)
                elif k in ('tile', 'heel'):
                    self.fx_tile(cv, cam, e, a)
                elif k == 'ring':
                    self.fx_ring(cv, cam, e, a)

    def card_pos(self, e):
        side = -1 if e['p'] == 'L' else 1
        if e['kind'] == 'card':
            return side * 0.30, 1.32
        if e['kind'] == 'cardhi':
            return side * 0.27, 1.96
        return side * 0.22, 0.70

    def draw_card(self, cv, cam, e, z, dt):
        if z < 0.5:
            return
        x, y = self.card_pos(e)
        col = LCOL if e['p'] == 'L' else RCOL
        a = fog(z) * s5((FAR - 2 - z) / 6)
        S = 0.40 if e['kind'] != 'knee' else 0.36
        near = clamp(1 - dt / 0.35)
        S *= 1 + 0.06 * near
        ang = 0.09 * math.sin(1.7 * self.t + e['id'] * 1.3) * (1 - near)
        ca, sa = math.cos(ang), math.sin(ang)
        U = (ca, sa, 0)
        V = (sa, -ca, 0)
        O = (x - (U[0] + V[0]) * S / 2, y - (U[1] + V[1]) * S / 2, z)
        dark = mix(col, (0, 0, 0), 0.72)
        kind = e['kind']

        def fn(c):
            c.scale(S, S)
            for i, (g, al) in enumerate(((0.10, 0.18), (0.05, 0.30))):
                c.drawRoundRect(skia.Rect(-g, -g, 1 + g, 1 + g), 0.2 + g, 0.2 + g,
                                skia.Paint(AntiAlias=True, Color=C(col, al * a * (1 + near))))
            body = skia.Paint(AntiAlias=True)
            body.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1)],
                                                          [C(mix(col, WHITE, 0.35), a), C(col, a)]))
            c.drawRoundRect(skia.Rect(0, 0, 1, 1), 0.17, 0.17, body)
            c.drawRoundRect(skia.Rect(0.085, 0.085, 0.915, 0.915), 0.11, 0.11,
                            skia.Paint(AntiAlias=True, Color=C(dark, a * 0.92)))
            ic = C(mix(col, WHITE, 0.55), a)
            if kind == 'knee':
                icon_knee(c, ic)
                self.local_text(c, 'KNEE', 0.5, 0.84, 0.15, ic)
            else:
                if kind == 'cardhi':
                    c.save()
                    c.translate(0, 0.08)
                    icon_fist(c, ic, C(dark, a))
                    c.restore()
                    icon_chevrons(c, ic, True, 1, 0.12, 0.13)
                else:
                    icon_fist(c, ic, C(dark, a))
            c.drawRoundRect(skia.Rect(0, 0, 1, 1), 0.17, 0.17,
                            skia.Paint(AntiAlias=True, Color=C(mix(col, WHITE, 0.6), a * (0.7 + 0.3 * near)),
                                       Style=skia.Paint.kStroke_Style, StrokeWidth=0.035 + 0.03 * near))
        draw_plane(cv, self.cam, O, U, V, S, S, fn)

    def draw_tile(self, cv, cam, e, z, dt):
        lane = e['p']
        lx = LANES[lane]
        col = LCOL if lane < 2 else RCOL
        a = fog(z) * s5((FAR - 2 - z) / 6)
        wd, ln = 0.40, 0.56
        dark = mix(col, (0, 0, 0), 0.7)
        heel = e['kind'] == 'heel'

        def fn(c):
            c.drawRoundRect(skia.Rect(-0.03, -0.03, wd + 0.03, ln + 0.03), 0.08, 0.08,
                            skia.Paint(AntiAlias=True, Color=C(col, 0.25 * a)))
            c.drawRoundRect(skia.Rect(0, 0, wd, ln), 0.06, 0.06, skia.Paint(AntiAlias=True, Color=C(col, a)))
            c.drawRoundRect(skia.Rect(0.03, 0.03, wd - 0.03, ln - 0.03), 0.04, 0.04,
                            skia.Paint(AntiAlias=True, Color=C(dark, a * 0.9)))
            c.save()
            c.translate(wd / 2 - 0.22, ln / 2 - 0.25)
            c.scale(0.44, 0.50)
            icon_foot(c, C(mix(col, WHITE, 0.6), a), mirror=(lane >= 2), heel=heel)
            c.restore()
        draw_plane(cv, cam, (lx - wd / 2, 0.006, z + ln / 2), (1, 0, 0), (0, 0, -1), wd, ln, fn)

    def draw_ring(self, cv, cam, e, z, dt, scale, alpha):
        if z < 0.6:
            return
        a = fog(z) * s5((FAR - 2 - z) / 6) * alpha
        R = 0.44 * scale
        cx, cy = 0.0, 2.02
        near = clamp(1 - dt / 0.4) if dt >= 0 else 1

        def fn(c):
            c.translate(R, R)
            for wdt, al in ((0.16, 0.16), (0.09, 0.3)):
                c.drawCircle(0, 0, R * 0.86, skia.Paint(AntiAlias=True, Color=C(GOLD, al * a * (1 + near)),
                                                        Style=skia.Paint.kStroke_Style, StrokeWidth=wdt))
            c.drawCircle(0, 0, R * 0.86, skia.Paint(AntiAlias=True, Color=C(GOLD, a), Style=skia.Paint.kStroke_Style,
                                                    StrokeWidth=0.055))
            c.drawCircle(0, 0, R * 0.86, skia.Paint(AntiAlias=True, Color=C(WHITE, a * 0.9),
                                                    Style=skia.Paint.kStroke_Style, StrokeWidth=0.015))
            rot = self.t * 90
            dp = skia.Paint(AntiAlias=True, Color=C(mix(GOLD, WHITE, 0.5), a), Style=skia.Paint.kStroke_Style,
                            StrokeWidth=0.03, StrokeCap=skia.Paint.kRound_Cap)
            rr = R * 1.02
            for i in range(8):
                c.drawArc(skia.Rect(-rr, -rr, rr, rr), rot + i * 45, 16, False, dp)
            c.save()
            c.translate(-R * 0.5, -R * 0.55)
            c.scale(R, R)
            icon_chevrons(c, C(mix(GOLD, WHITE, 0.4), a * 0.95), True, 2, 0.12, 0.2)
            c.restore()
            self.local_text(c, 'REACH UP', 0, R * 0.42, 0.085, C(WHITE, a))
        draw_plane(cv, cam, (cx - R, cy + R, z), (1, 0, 0), (0, -1, 0), 2 * R, 2 * R, fn)

    def hazard_fill(self, c, w, h, col, a, base_dark=0.72, stripe=0.36, chevron=None):
        c.drawRect(skia.Rect(0, 0, w, h), skia.Paint(AntiAlias=True, Color=C(mix(col, (0, 0, 0), base_dark), a)))
        sp = skia.Paint(AntiAlias=True, Color=C(col, a * 0.9))
        k = -int(h / stripe) - 2
        while k * stripe < w + h:
            x = k * stripe
            c.drawPath(poly_path([(x, 0), (x + stripe * 0.5, 0), (x + stripe * 0.5 + h, h), (x + h, h)]), sp)
            k += 1
        c.drawRect(skia.Rect(0, 0, w, h), skia.Paint(AntiAlias=True, Color=C(mix(col, WHITE, 0.5), a),
                                                     Style=skia.Paint.kStroke_Style, StrokeWidth=0.06))

    def draw_wall(self, cv, cam, th, e, zc):
        soft = e['kind'] == 'wallsoft'
        col = th['hazard']
        side = 1 if e['p'] == 'R' else -1
        depth = 0.7
        zf, zb = zc - depth / 2, zc + depth / 2
        if zb < 0.05 or zf > FAR:
            return
        a = fog(max(zf, 0.5)) * s5((FAR - 2 - zf) / 6) * (0.85 if soft else 1.0)
        xi = side * 0.10
        xo = side * WALL_X
        x0, x1 = min(xi, xo), max(xi, xo)
        hgt = WALL_H

        # inner side face
        def side_fn(c):
            self.hazard_fill(c, depth, hgt, mix(col, (0, 0, 0), 0.25), a, stripe=0.36)
        draw_plane(cv, cam, (xi, hgt, zf), (0, 0, 1), (0, -1, 0), depth, hgt, side_fn)

        def front_fn(c):
            wdt = x1 - x0
            self.hazard_fill(c, wdt, hgt, col, a)
            # big arrow pointing to the free side
            ax = 0.55 if side > 0 else wdt - 0.55
            dirn = -side
            ap = skia.Paint(AntiAlias=True, Color=C(WHITE, a))
            sp = skia.Paint(AntiAlias=True, Color=C((0, 0, 0), a * 0.8))
            c.drawRoundRect(skia.Rect(ax - 0.42, hgt * 0.42 - 0.38, ax + 0.42, hgt * 0.42 + 0.38), 0.12, 0.12, sp)
            pts = [(ax + dirn * 0.28, hgt * 0.42), (ax - dirn * 0.06, hgt * 0.42 - 0.27),
                   (ax - dirn * 0.06, hgt * 0.42 - 0.11), (ax - dirn * 0.30, hgt * 0.42 - 0.11),
                   (ax - dirn * 0.30, hgt * 0.42 + 0.11), (ax - dirn * 0.06, hgt * 0.42 + 0.11),
                   (ax - dirn * 0.06, hgt * 0.42 + 0.27)]
            c.drawPath(poly_path(pts), ap)
            self.local_text(c, 'LEAN', ax, hgt * 0.42 + 0.62, 0.17, C(WHITE, a))
        if zf > NEAR:
            draw_plane(cv, cam, (x0, hgt, zf), (1, 0, 0), (0, -1, 0), x1 - x0, hgt, front_fn)

    def draw_bar(self, cv, cam, th, e, zc):
        col = th['hazard']
        depth = 0.5
        zf, zb = zc - depth / 2, zc + depth / 2
        if zb < 0.05:
            return
        a = fog(max(zf, 0.5)) * s5((FAR - 2 - zf) / 6)
        y0, y1 = 1.42, 1.80
        # posts
        for sx in (-1, 1):
            world_poly(cv, cam, [(sx * 2.75, 0, zf), (sx * 2.95, 0, zf), (sx * 2.95, y1, zf), (sx * 2.75, y1, zf)],
                       skia.Paint(AntiAlias=True, Color=C(mix(col, (0, 0, 0), 0.5), a)))
        if cam.y < y0:
            def bot(c):
                self.hazard_fill(c, 2 * WALL_X, depth, mix(col, (0, 0, 0), 0.35), a, stripe=0.3)
            draw_plane(cv, cam, (-WALL_X, y0, zf), (1, 0, 0), (0, 0, 1), 2 * WALL_X, depth, bot)

        def front(c):
            wdt = 2 * WALL_X
            self.hazard_fill(c, wdt, y1 - y0, col, a, stripe=0.3)
            for cxm in (wdt / 2 - 1.3, wdt / 2, wdt / 2 + 1.3):
                c.drawRoundRect(skia.Rect(cxm - 0.22, 0.04, cxm + 0.22, y1 - y0 - 0.04), 0.06, 0.06,
                                skia.Paint(AntiAlias=True, Color=C((0, 0, 0), a * 0.8)))
                c.save()
                c.translate(cxm - 0.17, 0.05)
                c.scale(0.34, 0.34)
                icon_chevrons(c, C(WHITE, a), False, 2, 0.15, 0.28)
                c.restore()
        if zf > NEAR:
            draw_plane(cv, cam, (-WALL_X, y1, zf), (1, 0, 0), (0, -1, 0), 2 * WALL_X, y1 - y0, front)

    # ---------------------------------------------------------- hit effects
    def particles(self, e, n, a, p0, vlo, vhi, bias, g=6.0, kdrag=1.6):
        rng = random.Random(e['id'] * 7919 + 13)
        out = []
        for i in range(n):
            th = rng.uniform(0, 2 * math.pi)
            ph = math.acos(rng.uniform(-1, 1))
            sp = rng.uniform(vlo, vhi)
            v0 = (sp * math.sin(ph) * math.cos(th) + bias[0], sp * math.cos(ph) + bias[1],
                  sp * math.sin(ph) * math.sin(th) * 0.6 + bias[2])
            ex = (1 - math.exp(-kdrag * a)) / kdrag
            vt = -g / kdrag
            pos = (p0[0] + v0[0] * ex, p0[1] + vt * a + (v0[1] - vt) * ex, p0[2] + v0[2] * ex)
            out.append((pos, rng.uniform(0.022, 0.06), rng.uniform(-8, 8), rng.random(), rng.random()))
        return out

    def fx_card(self, cv, cam, e, a):
        x, y = self.card_pos(e)
        z = Z_HIT[e['kind']]
        col = LCOL if e['p'] == 'L' else RCOL
        if a < 0.2:
            s = 1 + 0.5 * a / 0.2
            S = 0.40 * s
            al = (1 - a / 0.2) ** 1.5

            def ghost(c):
                c.drawRoundRect(skia.Rect(0, 0, S, S), 0.07 * s, 0.07 * s,
                                skia.Paint(AntiAlias=True, Color=C(mix(col, WHITE, 0.7), al * 0.85)))
            draw_plane(cv, cam, (x - S / 2, y + S / 2, z), (1, 0, 0), (0, -1, 0), S, S, ghost)
        if a < 0.4:
            sx, sy, zc = cam.proj(x, y, z)
            r = cam.f * (0.2 + 0.32 * s5(a / 0.4)) / zc
            cv.drawCircle(sx, sy, r, skia.Paint(AntiAlias=True, Color=C(mix(col, WHITE, 0.5), 1 - a / 0.4),
                                                Style=skia.Paint.kStroke_Style,
                                                StrokeWidth=cam.f * 0.04 * (1 - a / 0.4) / zc + 1))
        life = 1.1
        if a < life:
            fade = (1 - a / life) ** 1.4
            for pos, size, rot, r1, r2 in self.particles(e, 26, a, (x, y, z), 1.0, 3.2, (0, 0.9, 1.6)):
                if pos[2] < NEAR + 0.05:
                    continue
                sx, sy, zc = cam.proj(*pos)
                px = cam.f * size * (1 - 0.4 * a / life) / zc
                cc = mix(col, WHITE, 0.6) if r1 < 0.3 else col
                cv.save()
                cv.translate(sx, sy)
                cv.rotate(math.degrees(rot * a) + r2 * 90)
                cv.drawRect(skia.Rect(-px / 2, -px / 2, px / 2, px / 2), skia.Paint(AntiAlias=True, Color=C(cc, fade)))
                cv.restore()

    def fx_tile(self, cv, cam, e, a):
        lane = e['p']
        lx = LANES[lane]
        col = LCOL if lane < 2 else RCOL
        if a < 0.55:
            r = 0.2 + 0.55 * s5(a / 0.55)
            al = 1 - a / 0.55

            def ring(c):
                c.drawCircle(1, 1, r, skia.Paint(AntiAlias=True, Color=C(mix(col, WHITE, 0.4), al),
                                                 Style=skia.Paint.kStroke_Style, StrokeWidth=0.05 * al + 0.005))
            draw_plane(cv, cam, (lx - 1, 0.01, PAD_Z + 1), (1, 0, 0), (0, 0, -1), 2, 2, ring)
        life = 0.9
        if a < life:
            fade = (1 - a / life) ** 1.3
            for pos, size, rot, r1, r2 in self.particles(e, 14, a, (lx, 0.05, PAD_Z), 0.4, 1.4, (0, 2.6, 0.5), g=7):
                if pos[1] < 0:
                    continue
                sx, sy, zc = cam.proj(*pos)
                px = cam.f * size * 0.6 / zc
                cc = mix(col, WHITE, 0.5) if r1 < 0.4 else col
                cv.drawRect(skia.Rect(sx - px / 2, sy - px / 2, sx + px / 2, sy + px / 2),
                            skia.Paint(AntiAlias=True, Color=C(cc, fade)))

    def fx_ring(self, cv, cam, e, a):
        if a < 0.45:
            self.draw_ring(cv, cam, e, Z_HIT['ring'], -a, 1 + 0.6 * s5(a / 0.45), (1 - a / 0.45) ** 1.2)
        life = 1.2
        if a < life:
            rng = random.Random(e['id'] * 31 + 5)
            fade = (1 - a / life) ** 1.2
            for i in range(30):
                ang = i / 30 * 2 * math.pi + rng.uniform(-0.1, 0.1)
                sp = rng.uniform(1.0, 2.6)
                d = 0.38 + sp * (1 - math.exp(-2.2 * a)) / 2.2
                pos = (math.cos(ang) * d, 2.02 + math.sin(ang) * d - 0.6 * a * a, Z_HIT['ring'] + 0.3 * a)
                sx, sy, zc = cam.proj(*pos)
                r = cam.f * rng.uniform(0.018, 0.035) / zc * (0.6 + 0.4 * math.sin(a * 20 + i))
                cc = mix(GOLD, WHITE, rng.random() * 0.7)
                star = [(sx, sy - r * 2), (sx + r * 0.45, sy - r * 0.45), (sx + r * 2, sy), (sx + r * 0.45, sy + r * 0.45),
                        (sx, sy + r * 2), (sx - r * 0.45, sy + r * 0.45), (sx - r * 2, sy), (sx - r * 0.45, sy - r * 0.45)]
                cv.drawPath(poly_path(star), skia.Paint(AntiAlias=True, Color=C(cc, fade)))

    # ---------------------------------------------------------- post
    def bloom(self, cv, strength):
        img = self.surf.makeImageSnapshot()
        samp = skia.SamplingOptions(skia.FilterMode.kLinear)
        hc = self.half.getCanvas()
        hc.drawImageRect(img, skia.Rect(0, 0, W // 2, H // 2), samp)
        qc = self.q.getCanvas()
        qc.drawImageRect(self.half.makeImageSnapshot(), skia.Rect(0, 0, W // 4, H // 4), samp,
                         skia.Paint(ColorFilter=self.thresh))
        qi = self.q.makeImageSnapshot()
        qbc = self.qb.getCanvas()
        qbc.clear(skia.ColorBLACK)
        qbc.drawImage(qi, 0, 0, samp, skia.Paint(ImageFilter=skia.ImageFilters.Blur(5, 5)))
        ec = self.e.getCanvas()
        ec.drawImageRect(qi, skia.Rect(0, 0, W // 8, H // 8), samp)
        ebc = self.eb.getCanvas()
        ebc.clear(skia.ColorBLACK)
        ebc.drawImage(self.e.makeImageSnapshot(), 0, 0, samp, skia.Paint(ImageFilter=skia.ImageFilters.Blur(7, 7)))
        cv.drawImageRect(self.qb.makeImageSnapshot(), skia.Rect(0, 0, W, H), samp,
                         skia.Paint(BlendMode=skia.BlendMode.kPlus, Alphaf=0.75 * strength))
        cv.drawImageRect(self.eb.makeImageSnapshot(), skia.Rect(0, 0, W, H), samp,
                         skia.Paint(BlendMode=skia.BlendMode.kPlus, Alphaf=0.6 * strength))

    def vignette(self, cv):
        p = skia.Paint()
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), W * 0.62,
                                                   [C((0, 0, 0), 0), C((0, 0, 0), 0.0), C((0, 0, 0), 0.62)],
                                                   [0, 0.55, 1]))
        cv.drawPaint(p)

    # ================================================================ HUD
    def hud(self, cv, t, lvl, lsec, evs, th, v):
        lv = LEVELS[lvl]
        t0 = lsec['start'] * BAR
        a_lvl = t - t0
        # combo
        n = 0
        last_t = -10
        for e in evs:
            if e['t'] <= t:
                n = e['combo']
                last_t = e['t']
            else:
                break
        self.panel(cv, t, th, v, lvl)
        # top centre level title + progress
        prog = clamp(a_lvl / (lsec['n'] * BAR))
        self.text(cv, '%s  •  %s' % (lv['name'], lv['sub']), W / 2, 58, 'bold', 26, WHITE,
                  spacing=0.08, alpha=0.92)
        bw = 520
        cv.drawRoundRect(skia.Rect(W / 2 - bw / 2, 76, W / 2 + bw / 2, 84), 4, 4,
                         skia.Paint(AntiAlias=True, Color=C(WHITE, 0.16)))
        cv.drawRoundRect(skia.Rect(W / 2 - bw / 2, 76, W / 2 - bw / 2 + bw * prog, 84), 4, 4,
                         skia.Paint(AntiAlias=True, Color=C(th['neon'], 0.95)))
        # combo counter
        if n > 0:
            pop = 1 + 0.16 * math.exp(-(t - last_t) * 11)
            cv.save()
            cv.translate(W - 90, 175)
            cv.scale(pop, pop)
            self.text(cv, str(n), 0, 0, 'blackit', 118, WHITE, align='right', stroke=((0, 0, 0), 10))
            cv.restore()
            self.text(cv, 'COMBO', W - 96, 212, 'bold', 22, WHITE, align='right', spacing=0.3, alpha=0.85)
            tier = 0
            for i, (thr, _, _) in enumerate(TIERS):
                if n >= thr:
                    tier = i
            tthr, tname, tcol = TIERS[tier]
            tier_t = None
            for e in evs:
                if e['combo'] == max(tthr, 1):
                    tier_t = e['t']
                    break
            bp = 1 + 0.45 * math.exp(-(t - tier_t) * 7) * abs(math.cos((t - tier_t) * 14)) if tier_t else 1
            cv.save()
            cv.translate(W - 205, 280)
            cv.rotate(-6)
            cv.scale(bp, bp)
            f = self.font('blackit', 36)
            tw = f.measureText(tname)
            r = skia.Rect(-tw / 2 - 20, -30, tw / 2 + 20, 18)
            cv.drawRoundRect(r, 10, 10, skia.Paint(AntiAlias=True, Color=C(tcol, 0.2)))
            cv.drawRoundRect(r, 10, 10, skia.Paint(AntiAlias=True, Color=C(tcol), Style=skia.Paint.kStroke_Style,
                                                   StrokeWidth=4))
            self.text(cv, tname, 0, 5, 'blackit', 36, tcol, shadow=False)
            cv.restore()
        # pop words for dodges / squats / reaches
        for e in evs:
            dt = t - e['t']
            if 0 <= dt < 0.8 and e['kind'] in ('wall', 'wallsoft', 'bar', 'ring'):
                word = {'wall': 'NICE DODGE!', 'wallsoft': 'GOOD STRETCH!', 'bar': 'GREAT SQUAT!',
                        'ring': 'BEAUTIFUL!'}[e['kind']]
                s = pop_scale(dt)
                al = 1 - s5((dt - 0.5) / 0.3)
                cv.save()
                cv.translate(W / 2 + 60, 330)
                cv.scale(s, s)
                self.text(cv, word, 0, 0, 'blackit', 64, mix(th['neon'], WHITE, 0.35), alpha=al,
                          stroke=((0, 0, 0), 9))
                cv.restore()
        # level intro + countdown
        if lvl < 3:
            if a_lvl < BAR * 1.5 and a_lvl >= 0:
                s = pop_scale(a_lvl - 0.05)
                al = 1 - s5((a_lvl - BAR * 1.15) / (BAR * 0.35))
                cv.save()
                cv.translate(W / 2, 470)
                cv.scale(s, s)
                self.text(cv, lv['name'], 0, 0, 'title', 140, WHITE, alpha=al, stroke=((0, 0, 0), 12),
                          grad=(mix(th['neon'], WHITE, 0.6), th['neon']))
                self.text(cv, lv['sub'], 0, 78, 'blackit', 54, mix(th['neon'], WHITE, 0.3), alpha=al,
                          stroke=((0, 0, 0), 8))
                cv.restore()
            cb = a_lvl / BEAT - 4
            if 0 <= cb < 4:
                i = int(cb)
                word = ['3', '2', '1', 'GO!'][i]
                d = (cb - i) * BEAT
                s = 1.5 - 0.5 * s5(d / 0.18)
                al = 1 - s5((d - 0.32) / 0.2)
                cv.save()
                cv.translate(W / 2 + 60, 520)
                cv.scale(s, s)
                self.text(cv, word, 0, 0, 'blackit', 170, WHITE if i < 3 else mix(th['neon'], WHITE, 0.3),
                          alpha=al, stroke=((0, 0, 0), 12))
                cv.restore()
        else:
            if 0 <= a_lvl < BAR * 1.6:
                s = pop_scale(a_lvl - 0.05)
                al = 1 - s5((a_lvl - BAR * 1.2) / (BAR * 0.4))
                cv.save()
                cv.translate(W / 2 + 60, 470)
                cv.scale(s, s)
                self.text(cv, lv['name'], 0, 0, 'title', 130, WHITE, alpha=al, stroke=((0, 0, 0), 12),
                          grad=(mix(th['neon'], WHITE, 0.6), th['neon']))
                self.text(cv, lv['sub'], 0, 75, 'blackit', 50, mix(th['neon'], WHITE, 0.3), alpha=al,
                          stroke=((0, 0, 0), 8))
                cv.restore()

    def panel(self, cv, t, th, v, lvl):
        x0, y0, pw, ph = 46, 150, 370, 640
        r = skia.Rect(x0, y0, x0 + pw, y0 + ph)
        bg = skia.Paint(AntiAlias=True)
        bg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y0 + ph)],
                                                    [C((14, 14, 20), 0.86), C((4, 4, 8), 0.9)]))
        cv.drawRoundRect(r, 26, 26, bg)
        # floor glow inside panel
        fl = skia.Paint(AntiAlias=True)
        fl.setShader(skia.GradientShader.MakeRadial(skia.Point(x0 + pw / 2, y0 + ph - 62), 170,
                                                    [C(th['neon'], 0.28), C(th['neon'], 0)]))
        cv.drawOval(skia.Rect(x0 + 15, y0 + ph - 100, x0 + pw - 15, y0 + ph - 24), fl)
        cv.drawRoundRect(r, 26, 26, skia.Paint(AntiAlias=True, Color=C(th['neon'], 0.55),
                                               Style=skia.Paint.kStroke_Style, StrokeWidth=2.5))
        self.text(cv, 'FOLLOW ME', x0 + pw / 2, y0 + 42, 'bold', 22, mix(th['neon'], WHITE, 0.35), spacing=0.25,
                  shadow=False)
        cv.save()
        cv.clipRRect(skia.RRect.MakeRectXY(r, 26, 26), doAntiAlias=True)
        CHR.draw_figure(cv, v, x0 + pw / 2, y0 + ph - 62, 488, glow_color=th['neon'], view=self.view)
        cv.restore()
        # current move label
        beat = t / BEAT
        i = window_index_at_beat(beat + CHR.WIN_LEAD * 0.5)
        w = CHR.WINDOWS[i]
        name = MOVES[w['move']][0]
        ly = y0 + ph + 58
        if name:
            self.text(cv, name, x0 + pw / 2, ly, 'blackit', 40, WHITE, stroke=((0, 0, 0), 7), maxw=pw + 30)
        segp = clamp((beat - w['seg_start']) / max(1, w['seg_end'] - w['seg_start']))
        cv.drawRoundRect(skia.Rect(x0 + 20, ly + 20, x0 + pw - 20, ly + 28), 4, 4,
                         skia.Paint(AntiAlias=True, Color=C(WHITE, 0.16)))
        cv.drawRoundRect(skia.Rect(x0 + 20, ly + 20, x0 + 20 + (pw - 40) * segp, ly + 28), 4, 4,
                         skia.Paint(AntiAlias=True, Color=C(th['neon'])))
        # next move preview
        j = i
        while j + 1 < len(WINDOWS) and WINDOWS[j + 1]['seg'] == w['seg']:
            j += 1
        if j + 1 < len(WINDOWS) and WINDOWS[j + 1]['level'] == lvl:
            nxt = WINDOWS[j + 1]
            rem = nxt['start'] - beat
            if 0 < rem <= 4.6 and MOVES[nxt['move']][0] and nxt['move'] != 'IDLE':
                al = s5((4.6 - rem) / 0.5)
                self.text(cv, 'NEXT:  ' + MOVES[nxt['move']][0], x0 + pw / 2, ly + 66, 'bold', 26,
                          mix(th['neon'], WHITE, 0.4), alpha=al, maxw=pw + 20, stroke=((0, 0, 0), 5))

    def preview_overlay(self, cv, t):
        s = pop_scale(t - 0.2)
        cv.save()
        cv.translate(W / 2 + 60, 150)
        cv.scale(s, s)
        self.text(cv, 'SNEAK PEEK', 0, 0, 'title', 84, (255, 230, 60), stroke=((0, 0, 0), 10))
        cv.restore()
        al = s5((t - 0.8) / 0.4)
        self.text(cv, 'THE FULL WARM-UP STARTS IN A MOMENT', W / 2 + 60, 205, 'bold', 26, WHITE, alpha=al,
                  spacing=0.08, stroke=((0, 0, 0), 5))

    # ================================================================ CARDS
    def speed_lines(self, cv, t, col=(255, 255, 255), cx=W / 2, cy=H / 2, inner=330, amt=1.0):
        R = 1250
        for ang, r0, ln, sp, al in self.speed:
            rr = ((r0 + t * sp * 0.25) % 1.0)
            r1 = inner + rr * (R - inner)
            r2 = r1 + ln * 700 * (0.4 + rr)
            wdt = 0.004 + 0.01 * rr
            ca, sa = math.cos(ang), math.sin(ang)
            pts = [(cx + ca * r1, cy + sa * r1), (cx + math.cos(ang + wdt) * r2, cy + math.sin(ang + wdt) * r2),
                   (cx + math.cos(ang - wdt) * r2, cy + math.sin(ang - wdt) * r2)]
            cv.drawPath(poly_path(pts), skia.Paint(AntiAlias=True, Color=C(col, al * amt * min(1, rr * 3))))

    def card_bg(self, cv, t, tint):
        cv.clear(skia.ColorBLACK)
        g = skia.Paint()
        g.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 900,
                                                   [C(mix(tint, (0, 0, 0), 0.75)), C((0, 0, 0))]))
        cv.drawPaint(g)
        self.speed_lines(cv, t, mix(tint, WHITE, 0.75))

    def card_figure(self, cv, t, x, y, h, col):
        v = self.poses.at(t)
        CHR.draw_figure(cv, v, x, y, h, glow_color=col, view=self.view)

    def render_card(self, cv, t, sec, a):
        kind = sec['kind']
        beat_in = a / BEAT
        nxt_theme = None
        for s in SECTIONS:
            if s['start'] >= sec['start'] + sec['n'] and s['kind'] == 'level':
                nxt_theme = THEMES[LEVELS[s['level']]['theme']]
                break
        tint = nxt_theme['neon'] if nxt_theme else GOLD
        if kind == 'title':
            self.card_bg(cv, t, (255, 170, 60))
            s = pop_scale(a - 0.1)
            cv.save()
            cv.translate(W / 2 + 170, 450)
            cv.scale(s, s)
            self.text(cv, 'WELCOME TO', 0, -150, 'bold', 34, (255, 225, 160), spacing=0.35)
            self.text(cv, 'GOLDEN', 0, -30, 'title', 150, WHITE, stroke=((40, 15, 0), 14),
                      grad=((255, 242, 170), (255, 160, 40)))
            self.text(cv, 'GROOVE', 0, 120, 'title', 150, WHITE, stroke=((40, 15, 0), 14),
                      grad=((255, 242, 170), (255, 120, 40)))
            cv.restore()
            al = s5((beat_in - 2) / 1.0)
            self.text(cv, 'IMMERSIVE CARDIO WARM-UP', W / 2 + 170, 680, 'blackit', 50, WHITE, alpha=al,
                      stroke=((0, 0, 0), 6))
            al2 = s5((beat_in - 4) / 1.0)
            self.text(cv, 'FOR SENIORS & BEGINNERS  •  LOW IMPACT  •  8 MINUTES', W / 2 + 170, 740,
                      'semi', 30, (255, 220, 160), alpha=al2, spacing=0.05)
            self.card_figure(cv, t, 470, 900, 560, (255, 170, 60))
        elif kind == 'tutorial':
            self.card_bg(cv, t, (90, 170, 255))
            s = pop_scale(a - 0.05)
            cv.save()
            cv.translate(W / 2, 250)
            cv.scale(s, s)
            self.text(cv, 'PUNCH, STEP, REACH & LEAN', 0, 0, 'title', 84, WHITE, stroke=((0, 0, 0), 10))
            cv.restore()
            labels = [('PUNCH', 'the cards'), ('STEP', 'on the tiles'), ('REACH', 'through rings'),
                      ('LEAN & SQUAT', 'away from walls')]
            for i, (big, small) in enumerate(labels):
                d = a - (1 + i * 1.6) * BEAT
                if d < 0:
                    continue
                sc = pop_scale(d)
                cx = W / 2 + (i - 1.5) * 400
                cy = 560
                cv.save()
                cv.translate(cx, cy)
                cv.scale(sc, sc)
                self.tut_icon(cv, i, t)
                cv.restore()
                al = s5(d / 0.3)
                self.text(cv, big, cx, cy + 210, 'blackit', 44, WHITE, alpha=al, stroke=((0, 0, 0), 6))
                self.text(cv, small.upper(), cx, cy + 252, 'semi', 26, (200, 220, 255), alpha=al, spacing=0.08)
        elif kind == 'safety':
            self.card_bg(cv, t, (90, 220, 160))
            s = pop_scale(a - 0.05)
            cv.save()
            cv.translate(W / 2, 250)
            cv.scale(s, s)
            self.text(cv, 'BEFORE WE START', 0, 0, 'title', 96, WHITE, stroke=((0, 0, 0), 10),
                      grad=((210, 255, 230), (90, 220, 160)))
            cv.restore()
            lines = ['Keep a sturdy chair nearby for balance', 'Move at your own comfortable pace',
                     'Breathe naturally – never hold your breath', 'Stop if you feel pain or dizziness']
            for i, s_ in enumerate(lines):
                d = a - (2 + i * 2.2) * BEAT
                if d < 0:
                    continue
                al = s5(d / 0.35)
                dx = (1 - s5(d / 0.35)) * 60
                y = 420 + i * 100
                x = 560
                cv.drawCircle(x + dx, y - 14, 26, skia.Paint(AntiAlias=True, Color=C((90, 220, 160), al)))
                ck = skia.Paint(AntiAlias=True, Color=C((0, 0, 0), al), Style=skia.Paint.kStroke_Style,
                                StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
                cv.drawPath(poly_path([(x + dx - 11, y - 14), (x + dx - 3, y - 5), (x + dx + 12, y - 24)], False), ck)
                self.text(cv, s_, x + 50 + dx, y, 'semi', 44, WHITE, align='left', alpha=al)
        elif kind in ('letsgo', 'card'):
            self.card_bg(cv, t, tint)
            s = pop_scale(a - 0.05)
            cv.save()
            cv.translate(W / 2, 330)
            cv.scale(s, s)
            self.text(cv, sec['title'], 0, 0, 'title', 112, WHITE, stroke=((0, 0, 0), 12),
                      grad=(mix(tint, WHITE, 0.75), mix(tint, WHITE, 0.15)), maxw=1700)
            cv.restore()
            al = s5((a - 0.35) / 0.3)
            self.text(cv, sec['sub'], W / 2, 420, 'blackit', 52, mix(tint, WHITE, 0.4), alpha=al,
                      stroke=((0, 0, 0), 7))
            self.card_figure(cv, t, W / 2, 990, 470, tint)
        elif kind == 'outro':
            self.card_bg(cv, t, (255, 190, 70))
            s = pop_scale(a - 0.05)
            cv.save()
            cv.translate(W / 2 + 170, 330)
            cv.scale(s, s)
            self.text(cv, 'WELL DONE!', 0, 0, 'title', 150, WHITE, stroke=((40, 15, 0), 14),
                      grad=((255, 242, 170), (255, 150, 40)))
            cv.restore()
            items = [(2, "THAT WAS YOUR WARM-UP :)", 'blackit', 54, WHITE),
                     (4, '%d MOVES  •  8 MINUTES  •  HAPPY HEART' % TOTAL_MOVES, 'bold', 36, (255, 220, 150)),
                     (7, 'Drink some water & keep moving!', 'semi', 40, (220, 235, 255)),
                     (10, 'SEE YOU IN THE NEXT SESSION', 'bold', 32, (255, 200, 120))]
            for i, (bt, s_, fn, sz, col) in enumerate(items):
                d = a - bt * BEAT
                if d < 0:
                    continue
                al = s5(d / 0.35)
                self.text(cv, s_, W / 2 + 170, 450 + i * 95 + (1 - al) * 30, fn, sz, col, alpha=al,
                          stroke=((0, 0, 0), 6), spacing=0.04)
            self.card_figure(cv, t, 400, 930, 560, (255, 190, 70))
        self.vignette(cv)

    def tut_icon(self, cv, i, t):
        sz = 230
        if i == 0:
            cv.save()
            cv.translate(-sz / 2, -sz / 2)
            cv.rotate(-6 + 4 * math.sin(t * 2))
            cv.scale(sz, sz)
            col = LCOL
            dark = mix(col, (0, 0, 0), 0.72)
            body = skia.Paint(AntiAlias=True)
            body.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 1)],
                                                          [C(mix(col, WHITE, 0.35)), C(col)]))
            cv.drawRoundRect(skia.Rect(0, 0, 1, 1), 0.17, 0.17, body)
            cv.drawRoundRect(skia.Rect(0.085, 0.085, 0.915, 0.915), 0.11, 0.11, skia.Paint(AntiAlias=True, Color=C(dark)))
            icon_fist(cv, C(mix(col, WHITE, 0.55)), C(dark))
            cv.restore()
        elif i == 1:
            cv.save()
            cv.translate(-sz * 0.38, -sz * 0.52)
            cv.scale(sz * 0.76, sz * 1.04)
            col = RCOL
            dark = mix(col, (0, 0, 0), 0.7)
            cv.drawRoundRect(skia.Rect(0, 0, 1, 1), 0.12, 0.1, skia.Paint(AntiAlias=True, Color=C(col)))
            cv.drawRoundRect(skia.Rect(0.06, 0.05, 0.94, 0.95), 0.08, 0.07, skia.Paint(AntiAlias=True, Color=C(dark)))
            icon_foot(cv, C(mix(col, WHITE, 0.6)), mirror=True)
            cv.restore()
        elif i == 2:
            rr = sz * 0.48
            for wdt, al in ((30, 0.18), (16, 0.35)):
                cv.drawCircle(0, 0, rr, skia.Paint(AntiAlias=True, Color=C(GOLD, al), Style=skia.Paint.kStroke_Style,
                                                   StrokeWidth=wdt))
            cv.drawCircle(0, 0, rr, skia.Paint(AntiAlias=True, Color=C(GOLD), Style=skia.Paint.kStroke_Style,
                                               StrokeWidth=11))
            cv.save()
            cv.translate(-rr * 0.55, -rr * 0.6)
            cv.scale(rr * 1.1, rr * 1.1)
            icon_chevrons(cv, C(mix(GOLD, WHITE, 0.4)), True, 2, 0.15, 0.22)
            cv.restore()
        else:
            cv.save()
            cv.translate(-sz / 2, -sz / 2)
            cv.scale(sz / 2.0, sz / 2.0)
            self.hazard_fill(cv, 2.0, 2.0, (255, 84, 124), 1.0, stripe=0.4)
            ap = skia.Paint(AntiAlias=True, Color=C(WHITE))
            cv.drawRoundRect(skia.Rect(0.45, 0.55, 1.55, 1.45), 0.15, 0.15, skia.Paint(AntiAlias=True, Color=C((0, 0, 0), 0.8)))
            cx, cy = 1.0, 1.0
            pts = [(cx - 0.38, cy), (cx + 0.05, cy - 0.33), (cx + 0.05, cy - 0.13), (cx + 0.40, cy - 0.13),
                   (cx + 0.40, cy + 0.13), (cx + 0.05, cy + 0.13), (cx + 0.05, cy + 0.33)]
            cv.drawPath(poly_path(pts), ap)
            cv.restore()
