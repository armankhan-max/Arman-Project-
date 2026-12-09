"""New visual pieces for 'The Deadliest Money Ever Printed' (neon line-art, heavier motion)."""
import math

import numpy as np
import skia

from gfx import *  # noqa: F401,F403
from gfx import (W, H, CX, CY, WHITE, GREY, DIM, FAINT, GOLD, ORANGE, RED, PINK, CYAN, BLUE, PURPLE, GREEN, text,
                 text_w, rrect, rect_fill, circle, arc, line, dot, poly, draw_path, polyline, clamp, lerp, smooth,
                 ease_out, ease_in, ease_io, back_out, prog, fade, fillp, stroke, mixc, glow_blob, figure, arrow,
                 color)

# ------------------------------------------------------------------ dot globe
_N = 2200
_i = np.arange(_N) + 0.5
_phi = np.arccos(1 - 2 * _i / _N)
_th = math.pi * (1 + 5 ** 0.5) * _i
GLAT = 90 - np.degrees(_phi)
GLON = (np.degrees(_th) + 180) % 360 - 180
_LAND = [  # (lat, lon, rlat, rlon)
    (50, 15, 11, 22), (60, 40, 10, 30), (57, 95, 14, 45), (35, 105, 14, 22), (22, 78, 10, 9), (28, 47, 10, 13),
    (64, 140, 9, 30), (14, 102, 9, 8), (40, 70, 8, 22), (46, 2, 6, 6), (40, -4, 5, 6), (54, -2, 4, 3),
    (9, 18, 22, 22), (-14, 26, 15, 13), (5, -1, 8, 14), (47, -100, 17, 30), (60, -110, 12, 30), (20, -100, 8, 10),
    (68, -150, 8, 18), (-14, -58, 20, 14), (5, -65, 8, 14), (-38, -66, 12, 6), (-25, 134, 9, 16), (73, -40, 8, 14),
    (-2, 115, 5, 12), (37, 138, 5, 4), (-19, 47, 6, 3), (64, 18, 6, 8),
]


def _land_mask():
    m = np.zeros(_N, bool)
    for la, lo, rla, rlo in _LAND:
        dlo = (GLON - lo + 180) % 360 - 180
        m |= ((GLAT - la) / rla) ** 2 + (dlo / rlo) ** 2 < 1
    return m


GLAND = _land_mask()


def _proj(lat, lon, lat0, lon0):
    la, lo = np.radians(lat), np.radians(lon - lon0)
    x = np.cos(la) * np.sin(lo)
    y = np.sin(la)
    z = np.cos(la) * np.cos(lo)
    c, s = math.cos(math.radians(lat0)), math.sin(math.radians(lat0))
    y2 = y * c - z * s
    z2 = y * s + z * c
    return x, y2, z2


def _points(cv, xs, ys, r, c, a):
    if len(xs) == 0 or a <= 0.003:
        return
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=r * 2,
                   StrokeCap=skia.Paint.kRound_Cap)
    p.setColor4f(color(c, a))
    cv.drawPoints(skia.Canvas.kPoints_PointMode, [skia.Point(float(x), float(y)) for x, y in zip(xs, ys)], p)


def globe(cv, x, y, r, lat0, lon0, a=1.0, land=CYAN, pins=(), t=0.0):
    if a <= 0.003:
        return
    glow_blob(cv, x, y, r * 1.35, land, 0.10 * a)
    circle(cv, x, y, r, land, 2.0, a * 0.55, True)
    gx, gy, gz = _proj(GLAT, GLON, lat0, lon0)
    vis = gz > 0
    sx, sy = x + r * gx, y - r * gy
    for lo, hi in ((0.0, 0.35), (0.35, 0.7), (0.7, 1.01)):
        sel = vis & (gz >= lo) & (gz < hi)
        al = a * (0.35 + 0.65 * (lo + hi) / 2)
        _points(cv, sx[sel & GLAND], sy[sel & GLAND], r * 0.0085 + 1.1, land, al)
        _points(cv, sx[sel & ~GLAND], sy[sel & ~GLAND], r * 0.004 + 0.6, GREY, al * 0.35)
    for pin in pins:
        plat, plon, pc, pa, label = pin[:5]
        sd = pin[5] if len(pin) > 5 else 1
        if pa <= 0.003:
            continue
        px, py, pz = _proj(np.array([plat]), np.array([plon]), lat0, lon0)
        if pz[0] <= 0.05:
            continue
        X, Y = x + r * px[0], y - r * py[0]
        for k in range(3):
            u = ((t * 0.9 + k / 3) % 1.0)
            circle(cv, X, Y, 6 + u * r * 0.16, pc, 2, a * pa * (1 - u) * 0.8, False)
        dot(cv, (X, Y), 7, pc, a * pa)
        if label:
            line(cv, (X, Y), (X + 40 * sd, Y - 50), pc, 2, a * pa, False)
            text(cv, label, X + 48 * sd, Y - 54, 30, pc, a * pa, "bold", align="left" if sd > 0 else "right",
                 glow=0.4)


# ------------------------------------------------------------------ rank slam + element card
def rank_slam(cv, t, t0, rank, c, x=CX, y=CY + 90, size=330, a=1.0):
    u = clamp((t - t0) / 0.3)
    if u <= 0 or a <= 0.003:
        return
    s = lerp(2.6, 1.0, ease_out(u))
    cv.save()
    cv.translate(x, y)
    cv.scale(s, s)
    text(cv, "#" + str(rank), 0, 0, size, c, a * min(1, u * 2), "xbold", glow=0.8)
    cv.restore()
    if t > t0 + 0.3:
        v = clamp((t - t0 - 0.3) / 0.7)
        circle(cv, x, y - size * 0.35, 120 + v * 520, c, 4 * (1 - v) + 0.5, a * (1 - v) * 0.8, True)


def elem_card(cv, x, y, s, rank, sym, name, half, c, a=1.0, flip=0.0, year=None):
    """Periodic-table style tile. flip: 0 = front, 1 = back (rotated about the vertical axis)."""
    if a <= 0.003:
        return
    k = math.cos(flip * math.pi)
    cv.save()
    cv.translate(x, y)
    cv.scale(max(abs(k), 0.02), 1)
    w, h = s, s * 1.22
    if k < 0:
        rrect(cv, -w / 2, -h / 2, w, h, s * 0.08, c, 3, a, True, fill=c, fill_a=0.10)
        text(cv, "?", 0, s * 0.16, s * 0.5, c, a * 0.8, "xbold", glow=0.5)
        cv.restore()
        return
    rrect(cv, -w / 2, -h / 2, w, h, s * 0.08, c, 3.5, a, True, fill=c, fill_a=0.10)
    rrect(cv, -w / 2 + s * 0.05, -h / 2 + s * 0.05, w - s * 0.1, h - s * 0.1, s * 0.05, c, 1.2, a * 0.4, False)
    text(cv, str(rank), -w / 2 + s * 0.12, -h / 2 + s * 0.2, s * 0.13, c, a, "bold", align="left")
    if year:
        text(cv, str(year), w / 2 - s * 0.12, -h / 2 + s * 0.2, s * 0.1, WHITE, a * 0.8, "semibold", align="right")
    text(cv, sym, 0, s * 0.12, s * 0.42, WHITE, a, "xbold", glow=0.35)
    text(cv, name, 0, s * 0.31, s * 0.095, GREY, a, "semibold")
    text(cv, half, 0, h / 2 - s * 0.1, s * 0.115, c, a, "bold", glow=0.4)
    cv.restore()


def timer_ring(cv, x, y, r, frac, c, a=1.0, value="", unit="", top="half-life", t=0.0):
    if a <= 0.003:
        return
    glow_blob(cv, x, y, r * 1.5, c, 0.12 * a)
    for i in range(60):
        an = -math.pi / 2 + i / 60 * 2 * math.pi
        on = i / 60 < frac
        ln = 16 if i % 5 == 0 else 8
        p0 = (x + math.cos(an) * (r - ln), y + math.sin(an) * (r - ln))
        p1 = (x + math.cos(an) * r, y + math.sin(an) * r)
        line(cv, p0, p1, c if on else DIM, 3 if i % 5 == 0 else 2, a * (1.0 if on else 0.6), False)
    arc(cv, x, y, r + 14, -90, 360 * frac, c, 5, a, True)
    if frac > 0:
        an = -math.pi / 2 + frac * 2 * math.pi
        dot(cv, (x + math.cos(an) * (r + 14), y + math.sin(an) * (r + 14)), 8, WHITE, a)
    text(cv, "t½", x, y - r * 0.36, r * 0.17, GREY, a, "semibold")
    text(cv, value, x, y + r * 0.16, r * 0.42, c, a, "xbold", glow=0.6)
    text(cv, unit, x, y + r * 0.44, r * 0.15, WHITE, a, "bold")


# ------------------------------------------------------------------ banknotes in motion
def mini_note(cv, x, y, w, rot=0.0, flipx=1.0, c=GOLD, a=1.0, glow=False, label=None):
    if a <= 0.003:
        return
    h = w * 0.46
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    cv.scale(max(abs(flipx), 0.05), 1)
    rrect(cv, -w / 2, -h / 2, w, h, w * 0.04, c, max(1.2, w * 0.018), a, glow, fill=c, fill_a=0.10)
    circle(cv, 0, 0, h * 0.26, c, max(1.0, w * 0.012), a * 0.8, False)
    if label and w > 60:
        text(cv, label, -w * 0.3, -h * 0.16, h * 0.2, c, a, "semibold")
    cv.restore()


def note_burst(cv, t, x, y, n=40, seed=1, c=GOLD, a=1.0, spread=900, up=700, g=900, size=(40, 90), life=2.2,
               rate=None, t_end=None, right=False):
    """Notes shot out of (x, y). rate=None: all at once at t=0; else continuous stream (notes/sec)."""
    rng = np.random.default_rng(seed)
    if rate is None:
        births = np.zeros(n)
    else:
        n = int(min((t_end if t_end is not None else t), t) * rate) + 1
        n = min(n, 400)
        births = np.arange(n) / rate
    vx = rng.uniform(-1, 1, 400)[:n] * spread
    if right:
        vx = np.abs(vx) * 0.8 + spread * 0.2
    vy = -rng.uniform(0.4, 1.0, 400)[:n] * up
    spin = rng.uniform(-4, 4, 400)[:n]
    flip = rng.uniform(2, 7, 400)[:n]
    sz = rng.uniform(*size, 400)[:n]
    for i in range(n):
        age = t - births[i]
        if age < 0 or age > life:
            continue
        px = x + vx[i] * age
        py = y + vy[i] * age + 0.5 * g * age * age
        al = a * clamp((life - age) / 0.5) * clamp(age / 0.08)
        mini_note(cv, px, py, sz[i], spin[i] * age * 40, math.cos(flip[i] * age + i), c, al)


def note_rain(cv, t, n=30, seed=2, c=GOLD, a=1.0, speed=160, x0=0, x1=W, size=(40, 80)):
    rng = np.random.default_rng(seed)
    xs = rng.uniform(x0, x1, n)
    ys = rng.uniform(0, H + 200, n)
    sp = rng.uniform(0.6, 1.4, n) * speed
    fl = rng.uniform(1.5, 4, n)
    sz = rng.uniform(*size, n)
    for i in range(n):
        y = (ys[i] + sp[i] * t) % (H + 240) - 120
        x = xs[i] + 30 * math.sin(t * 1.3 + i)
        mini_note(cv, x, y, sz[i], 20 * math.sin(t * 1.1 + i), math.cos(fl[i] * t + i), c, a)


def press(cv, x, y, s, t, speed=1.0, c=WHITE, a=1.0):
    """Rotary printing press, sheet exits to the right at (x + s*0.62, y)."""
    if a <= 0.003:
        return
    rrect(cv, x - s * 0.55, y - s * 0.45, s * 1.1, s * 0.9, 14, c, 3, a, True, fill=c, fill_a=0.04)
    for k, (dx, dy, rr) in enumerate(((-0.2, -0.12, 0.2), (0.2, -0.12, 0.2), (0.0, 0.18, 0.13))):
        px, py, r = x + dx * s, y + dy * s, rr * s
        circle(cv, px, py, r, c, 3, a, True)
        an = t * speed * 7 * (1 if k % 2 else -1)
        for j in range(4):
            b = an + j * math.pi / 2
            line(cv, (px, py), (px + math.cos(b) * r * 0.85, py + math.sin(b) * r * 0.85), c, 2, a * 0.7, False)
        dot(cv, (px, py), 4, c, a, False)
    line(cv, (x - s * 0.62, y + s * 0.0), (x + s * 0.62, y + s * 0.0), GOLD, 2, a * 0.6, False)
    line(cv, (x - s * 0.4, y + s * 0.45), (x - s * 0.45, y + s * 0.62), c, 3, a)
    line(cv, (x + s * 0.4, y + s * 0.45), (x + s * 0.45, y + s * 0.62), c, 3, a)


# ------------------------------------------------------------------ misc icons
def ecg(cv, x0, y, w, T, flat_at, c=GREEN, a=1.0, h=120, span=3.0):
    """Scrolling heartbeat trace; the newest part goes flat after flat_at (local time)."""
    if a <= 0.003:
        return
    pts = []
    n = 160
    for i in range(n + 1):
        u = i / n
        tt = T - span * (1 - u)
        ph = (tt * 1.25) % 1.0
        v = 0.0
        if 0.10 < ph < 0.16:
            v = math.sin((ph - 0.10) / 0.06 * math.pi) * 0.18
        elif 0.20 < ph < 0.23:
            v = -(ph - 0.20) / 0.03 * 0.25
        elif 0.23 < ph < 0.27:
            v = -0.25 + (ph - 0.23) / 0.04 * 1.25
        elif 0.27 < ph < 0.31:
            v = 1.0 - (ph - 0.27) / 0.04 * 1.3
        elif 0.31 < ph < 0.34:
            v = -0.3 + (ph - 0.31) / 0.03 * 0.3
        elif 0.45 < ph < 0.55:
            v = math.sin((ph - 0.45) / 0.10 * math.pi) * 0.25
        if tt > flat_at:
            v = 0.0
        pts.append((x0 + u * w, y - v * h))
    polyline(cv, pts, c, 3.5, a)
    dot(cv, pts[-1], 7, WHITE, a)


def skyline(cv, x0, base, w, c=PURPLE, a=1.0, t=1.0, dome=True):
    """City silhouette with a parliament-like dome in the middle."""
    rng = np.random.default_rng(4)
    pts = [(x0, base)]
    x = x0
    mid = x0 + w / 2
    while x < x0 + w:
        bw = rng.uniform(40, 110)
        if dome and abs(x + bw / 2 - mid) < 150:
            # dome block
            pts += [(mid - 170, base - 120), (mid - 120, base - 120), (mid - 120, base - 160), (mid - 70, base - 160)]
            for k in range(13):
                an = math.pi + k / 12 * math.pi
                pts.append((mid + 70 * math.cos(an), base - 160 + 70 * math.sin(an)))
            pts += [(mid, base - 230), (mid, base - 270), (mid, base - 230), (mid + 70, base - 160),
                    (mid + 120, base - 160), (mid + 120, base - 120), (mid + 170, base - 120)]
            x = mid + 170
            continue
        bh = rng.uniform(50, 150)
        pts += [(x, base - bh), (x + bw, base - bh)]
        x += bw
    pts.append((x0 + w, base))
    polyline(cv, pts, c, 2.5, a, t=t)
    line(cv, (x0 - 40, base), (x0 + w + 40, base), c, 2, a * 0.6 * t, False)


def bridge(cv, x0, y, w, c=PURPLE, a=1.0, broken=0.0, t=0.0):
    """Suspension bridge; broken 0..1 drops the middle of the deck."""
    if a <= 0.003:
        return
    t1, t2 = x0 + w * 0.22, x0 + w * 0.78
    for tx in (t1, t2):
        rrect(cv, tx - 14, y - 190, 28, 230, 4, c, 3, a, True)
    for side in (0, 1):
        pts = []
        xa, xb = (x0, t1) if side == 0 else (t2, x0 + w)
        pts = [(xa, y - 10), (xb, y - 190)] if side == 0 else [(xa, y - 190), (xb, y - 10)]
        polyline(cv, pts, c, 2.5, a)
    mid_pts = []
    for k in range(21):
        u = k / 20
        xx = lerp(t1, t2, u)
        mid_pts.append((xx, y - 190 + 170 * (1 - (2 * u - 1) ** 2)))
    if broken < 0.5:
        polyline(cv, mid_pts, c, 2.5, a)
    gap0, gap1 = x0 + w * 0.42, x0 + w * 0.58
    fall = ease_in(clamp(broken)) * 260
    line(cv, (x0, y), (gap0, y), c, 4, a)
    line(cv, (gap1, y), (x0 + w, y), c, 4, a)
    if broken < 1:
        cv.save()
        cv.translate((gap0 + gap1) / 2, y + fall)
        cv.rotate(broken * 25)
        line(cv, (-(gap1 - gap0) / 2, 0), ((gap1 - gap0) / 2, 0), c, 4, a * (1 - broken))
        cv.restore()
    for k in range(1, 20):
        xx = lerp(t1, t2, k / 20)
        if gap0 < xx < gap1 and broken > 0:
            continue
        line(cv, (xx, mid_pts[k][1]), (xx, y), c, 1.2, a * 0.5, False)
    # water
    for k in range(3):
        pts = [(xx, y + 60 + k * 26 + 6 * math.sin(xx / 60 + t * 1.5 + k)) for xx in range(int(x0) - 40,
                                                                                    int(x0 + w) + 60, 30)]
        polyline(cv, pts, BLUE, 1.5, a * (0.5 - k * 0.12), glow=False)


def sun_arc(cv, x, y, R, frac, a=1.0):
    """Day/night arc. frac 0..1 = morning..night (sun), 1..2 = night..morning (moon)."""
    if a <= 0.003:
        return
    pts = [(x + R * math.cos(math.pi + k / 40 * math.pi), y + R * math.sin(math.pi + k / 40 * math.pi))
           for k in range(41)]
    polyline(cv, pts, DIM, 2, a, glow=False)
    f = frac % 1.0
    an = math.pi + f * math.pi
    px, py = x + R * math.cos(an), y + R * math.sin(an)
    if frac < 1:
        glow_blob(cv, px, py, 90, GOLD, 0.35 * a)
        circle(cv, px, py, 30, GOLD, 3, a, True, fill=GOLD, fill_a=0.3)
        for k in range(8):
            b = k / 8 * 2 * math.pi + frac * 2
            line(cv, (px + math.cos(b) * 40, py + math.sin(b) * 40), (px + math.cos(b) * 54, py + math.sin(b) * 54),
                 GOLD, 2.5, a, False)
    else:
        glow_blob(cv, px, py, 70, BLUE, 0.3 * a)
        path = skia.Path()
        path.addCircle(px, py, 28)
        cut = skia.Path()
        cut.addCircle(px + 13, py - 8, 24)
        path = skia.Op(path, cut, skia.PathOp.kDifference_PathOp)
        draw_path(cv, path, (200, 210, 255), 3, a, True, fill=(200, 210, 255), fill_a=0.25)


def mic(cv, x, y, s, c=WHITE, a=1.0):
    rrect(cv, x - s * 0.18, y - s * 0.5, s * 0.36, s * 0.55, s * 0.18, c, 3, a, True, fill=c, fill_a=0.06)
    for k in range(3):
        yy = y - s * 0.35 + k * s * 0.12
        line(cv, (x - s * 0.12, yy), (x + s * 0.12, yy), c, 1.5, a * 0.6, False)
    path = skia.Path()
    path.addArc(skia.Rect.MakeLTRB(x - s * 0.28, y - s * 0.3, x + s * 0.28, y + s * 0.2), 0, 180)
    draw_path(cv, path, c, 3, a)
    line(cv, (x, y + s * 0.2), (x, y + s * 0.5), c, 3, a)
    line(cv, (x - s * 0.18, y + s * 0.5), (x + s * 0.18, y + s * 0.5), c, 3, a)


def speaker(cv, x, y, s, c=WHITE, a=1.0, pulse=0.0):
    rrect(cv, x - s * 0.35, y - s * 0.5, s * 0.7, s, 12, c, 3, a, True, fill=c, fill_a=0.05)
    circle(cv, x, y + s * 0.12, s * 0.22 * (1 + 0.08 * pulse), c, 3, a, True)
    circle(cv, x, y + s * 0.12, s * 0.07, c, 2, a, False)
    circle(cv, x, y - s * 0.3, s * 0.08, c, 2, a, False)


def rings(cv, x, y, t, c, a=1.0, n=4, r0=20, r1=260, speed=1.0, w=3, dir_=None):
    for k in range(n):
        u = (t * speed + k / n) % 1.0
        r = lerp(r0, r1, u)
        if dir_ is None:
            circle(cv, x, y, r, c, w, a * (1 - u), False)
        else:
            arc(cv, x, y, r, dir_ - 35, 70, c, w, a * (1 - u), False)


def flames(cv, x, y, s, t, a=1.0, c=ORANGE):
    for k in range(5):
        ph = t * 7 + k * 1.7
        hh = s * (0.6 + 0.25 * math.sin(ph) + 0.15 * math.sin(ph * 2.3))
        xx = x + (k - 2) * s * 0.18
        pts = [(xx - s * 0.12, y), (xx - s * 0.06 + 6 * math.sin(ph), y - hh * 0.55), (xx + 3 * math.sin(ph * 1.3),
                                                                                         y - hh),
               (xx + s * 0.08 + 5 * math.sin(ph * 0.7), y - hh * 0.45), (xx + s * 0.12, y)]
        polyline(cv, pts, c if k % 2 else RED, 2.5, a * 0.9)
    glow_blob(cv, x, y - s * 0.3, s * 0.9, ORANGE, 0.25 * a)


def stove(cv, x, y, s, t, a=1.0, c=WHITE, burn=1.0):
    rrect(cv, x - s * 0.5, y - s * 0.6, s, s * 0.6, 10, c, 3, a, True, fill=c, fill_a=0.04)
    rrect(cv, x - s * 0.3, y - s * 0.5, s * 0.6, s * 0.36, 8, c, 2, a, False)
    line(cv, (x + s * 0.3, y - s * 0.6), (x + s * 0.3, y - s * 1.3), c, 3, a)
    line(cv, (x + s * 0.18, y - s * 0.6), (x + s * 0.18, y - s * 1.3), c, 3, a)
    if burn > 0:
        cv.save()
        cv.clipRect(skia.Rect.MakeLTRB(x - s * 0.3, y - s * 0.5, x + s * 0.3, y - s * 0.14))
        flames(cv, x, y - s * 0.14, s * 0.45, t, a * burn)
        cv.restore()


def split_flap(cv, x, y, s, target, t, t_change, c=WHITE, a=1.0, seed=0, align="center"):
    """Departure-board characters. Characters spin between t_change and t_change+0.5."""
    if a <= 0.003:
        return
    cw = s * 0.72
    n = len(target)
    x0 = x - n * cw / 2 if align == "center" else x
    chars = "0123456789"
    for i, ch in enumerate(target):
        cx = x0 + i * cw + cw / 2
        rrect(cv, cx - cw * 0.45, y - s * 0.62, cw * 0.9, s * 1.0, 6, DIM, 1.5, a, False, fill=(20, 22, 30),
              fill_a=0.9)
        line(cv, (cx - cw * 0.45, y - s * 0.12), (cx + cw * 0.45, y - s * 0.12), (10, 10, 14), 2, a, False)
        u = (t - t_change - i * 0.035) / 0.5
        shown = ch
        if 0 < u < 1 and ch.isdigit():
            shown = chars[int(t * 30 + i * 7 + seed) % 10]
        text(cv, shown, cx, y + s * 0.22, s * 0.72, c, a, "mono" if ch.isdigit() else "bold")


def reactor(cv, x, y, s, rods_in, t, a=1.0):
    """Reactor core: heat glow falls as rods go in (rods_in 0..1)."""
    heat = 1 - rods_in
    glow_blob(cv, x, y + s * 0.1, s * 0.9, mixc(CYAN, RED, heat), (0.12 + 0.3 * heat) * a)
    rrect(cv, x - s * 0.5, y - s * 0.45, s, s * 1.0, 26, WHITE, 3, a, True, fill=WHITE, fill_a=0.03)
    for k in range(5):
        fx = x - s * 0.32 + k * s * 0.16
        rrect(cv, fx - 9, y - s * 0.15, 18, s * 0.5, 6, mixc(CYAN, ORANGE, heat), 2.5, a, True,
              fill=mixc(CYAN, ORANGE, heat), fill_a=0.2 + 0.3 * heat)
    for k in range(4):
        rx = x - s * 0.24 + k * s * 0.16
        top = y - s * 0.7 + rods_in * s * 0.5
        rrect(cv, rx - 7, top, 14, s * 0.55, 4, GREY, 2.5, a, False, fill=GREY, fill_a=0.25)
    rng = np.random.default_rng(3)
    n = int(14 + 30 * heat)
    for i in range(n):
        ph = rng.uniform(0, 6.28)
        sp = rng.uniform(0.6, 1.4) * (0.5 + 2.5 * heat)
        px = x + math.sin(t * sp + ph) * s * 0.4 * rng.uniform(0.3, 1)
        py = y + 0.1 * s + math.cos(t * sp * 1.3 + ph * 2) * s * 0.3 * rng.uniform(0.3, 1)
        dot(cv, (px, py), 3, WHITE, a * (0.4 + 0.5 * heat), False)


def beaker(cv, x, y, s, temp, boil, t, a=1.0, label=None):
    """Beaker of water; temp 0..1 sets jiggle, boil 0..1 bubbles and steam."""
    if a <= 0.003:
        return
    w, h = s * 0.8, s
    pts = [(x - w / 2, y - h / 2), (x - w / 2, y + h / 2 - 14), (x - w / 2 + 14, y + h / 2), (x + w / 2 - 14,
                                                                                           y + h / 2),
           (x + w / 2, y + h / 2 - 14), (x + w / 2, y - h / 2)]
    polyline(cv, pts, WHITE, 3, a)
    wl = y - h * 0.25
    wave = [(xx, wl + (3 + 10 * boil) * math.sin(xx / 20 + t * (3 + 9 * boil))) for xx in
            np.linspace(x - w / 2 + 3, x + w / 2 - 3, 30)]
    polyline(cv, wave, BLUE, 2.5, a)
    rng = np.random.default_rng(1)
    for i in range(34):
        px0, py0 = rng.uniform(-w / 2 + 16, w / 2 - 16), rng.uniform(-h * 0.2, h / 2 - 16)
        j = 2 + 14 * temp + 20 * boil
        px = x + px0 + j * math.sin(t * (4 + 8 * temp) + i)
        py = y + py0 + j * math.cos(t * (5 + 9 * temp) + i * 2)
        dot(cv, (px, py), 4, BLUE, a * 0.8, False)
    if boil > 0:
        for i in range(20):
            u = (t * 0.9 + i / 20) % 1.0
            bx = x + rng.uniform(-w / 2 + 20, w / 2 - 20)
            by = y + h / 2 - 10 - u * (h * 0.72)
            circle(cv, bx, by, 4 + 8 * u, WHITE, 2, a * boil * (1 - u) * 0.8, False)
        for i in range(5):
            u = (t * 0.5 + i / 5) % 1.0
            sxp = x - w * 0.3 + i * w * 0.15
            pts = [(sxp + 12 * math.sin(u * 8 + k), wl - 20 - k * 22 - u * 80) for k in range(5)]
            polyline(cv, pts, GREY, 2, a * boil * (1 - u) * 0.6, glow=False)
    if label:
        text(cv, label, x, y + h / 2 + 50, 30, WHITE, a, "semibold")


def thermometer(cv, x, y, h, frac, c=RED, a=1.0, label=None):
    rrect(cv, x - 14, y - h / 2, 28, h, 14, WHITE, 2.5, a, True)
    circle(cv, x, y + h / 2 + 10, 26, WHITE, 2.5, a, True, fill=c, fill_a=0.5)
    fh = (h - 20) * clamp(frac)
    rect_fill(cv, x - 6, y + h / 2 - 6 - fh, 12, fh + 10, c, a, r=6, glow=0.0)
    if label:
        text(cv, label, x + 44, y + h / 2 - 6 - fh + 12, 34, c, a, "bold", align="left", glow=0.4)


def hourglass(cv, x, y, s, frac, t, c=GOLD, a=1.0):
    """frac 0..1 = sand fallen."""
    w, h = s * 0.6, s
    pts = [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + 8, y), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2),
           (x - 8, y), (x - w / 2, y - h / 2)]
    polyline(cv, pts, WHITE, 3, a)
    top = 1 - frac
    if top > 0.01:
        th = (h / 2 - 20) * top
        yy = y - 8 - th
        ww = (w / 2 - 10) * (th / (h / 2 - 8)) + 6
        path = poly([(x - ww, yy), (x + ww, yy), (x + 6, y - 6), (x - 6, y - 6)], True)
        cv.drawPath(path, fillp(c, a * 0.6))
    if 0 < frac < 1:
        line(cv, (x, y), (x, y + h / 2 - 10), c, 2, a, False)
    bh = (h / 2 - 16) * frac
    if bh > 1:
        path = poly([(x - w / 2 + 8, y + h / 2 - 6), (x + w / 2 - 8, y + h / 2 - 6), (x + 10, y + h / 2 - 6 - bh),
                     (x - 10, y + h / 2 - 6 - bh)], True)
        cv.drawPath(path, fillp(c, a * 0.6))


def pop_text(cv, s, x, y, size, c, t, t0, a=1.0, weight="xbold", glow=0.5, dur=0.32, align="center"):
    """Text that pops in with overshoot."""
    u = clamp((t - t0) / dur)
    if u <= 0 or a <= 0.003:
        return
    k = back_out(u)
    cv.save()
    cv.translate(x, y)
    cv.scale(k, k)
    text(cv, s, 0, 0, size, c, a * min(1, u * 2.5), weight, align=align, glow=glow)
    cv.restore()


def digits_reveal(cv, s, x, y, size, c, t, t0, per=0.06, a=1.0, weight="mono", align="center", hl_from=None,
                  hl_c=RED):
    """Characters appear one by one (pop). Returns full width."""
    fw = text_w(s, size, weight)
    x0 = x - fw / 2 if align == "center" else (x - fw if align == "right" else x)
    xx = x0
    for i, ch in enumerate(s):
        cw = text_w(ch, size, weight)
        u = clamp((t - t0 - i * per) / 0.15)
        if u > 0:
            k = back_out(u)
            cc = hl_c if (hl_from is not None and i >= hl_from and ch == "0") else c
            cv.save()
            cv.translate(xx + cw / 2, y)
            cv.scale(k, k)
            text(cv, ch, 0, 0, size, cc, a * min(1, u * 2), weight, glow=0.45)
            cv.restore()
        xx += cw
    return fw


def bundle_stack(cv, x, y, w, n, c=GOLD, a=1.0, t=0.0, wobble=0.0):
    """Stack of cash bundles (n bricks)."""
    bh = w * 0.32
    for i in range(int(n) + 1):
        f = clamp(n - i)
        if f <= 0:
            break
        yy = y - i * bh - (1 - ease_out(f)) * 200
        xo = (6 if i % 2 else -6) + wobble * math.sin(t * 3 + i) * i * 0.6
        rrect(cv, x - w / 2 + xo, yy - bh, w, bh - 3, 4, c, 2, a * f, False, fill=c, fill_a=0.14)
        line(cv, (x + xo - w * 0.12, yy - bh), (x + xo - w * 0.12, yy - 3), c, 1.5, a * f * 0.7, False)


def calendar_bar(cv, x, y, w, hours, c, a=1.0, label=""):
    rect_fill(cv, x, y - 14, w * clamp(hours / 48), 28, c, a * 0.35, r=8)
    rrect(cv, x, y - 14, w * clamp(hours / 48), 28, 8, c, 2.5, a, True)
    text(cv, label, x - 24, y + 10, 28, c, a, "bold", align="right")
def logo(cv, x, y, s, a=1.0, t=0.0, draw=1.0):
    """Monetum mark: a coin whose 'M' is a rising price line, circled by an atom orbit."""
    if a <= 0.003:
        return
    circle(cv, x, y, s, GOLD, s * 0.05, a * smooth(prog(draw, 0, 0.4)), True, fill=GOLD, fill_a=0.06)
    pts = [(-0.52, 0.42), (-0.52, -0.30), (-0.05, 0.16), (0.30, -0.18), (0.56, -0.44)]
    pts = [(x + px * s, y + py * s) for px, py in pts]
    polyline(cv, pts, WHITE, s * 0.075, a, t=ease_out(prog(draw, 0.2, 0.5)))
    if draw > 0.65:
        q, r_ = pts[-1], pts[-2]
        ang = math.atan2(q[1] - r_[1], q[0] - r_[0])
        hs = s * 0.2
        polyline(cv, [(q[0] - hs * math.cos(ang - 0.6), q[1] - hs * math.sin(ang - 0.6)), q,
                      (q[0] - hs * math.cos(ang + 0.6), q[1] - hs * math.sin(ang + 0.6))], WHITE, s * 0.075,
                 a * smooth(prog(draw, 0.65, 0.2)))
    oa = a * smooth(prog(draw, 0.5, 0.5))
    if oa > 0:
        path = skia.Path()
        path.addOval(skia.Rect.MakeLTRB(x - s * 1.45, y - s * 0.42, x + s * 1.45, y + s * 0.42))
        path.transform(skia.Matrix.RotateDeg(-24, skia.Point(x, y)))
        draw_path(cv, path, CYAN, s * 0.035, oa, True)
        th = t * 1.4
        ex, ey = s * 1.45 * math.cos(th), s * 0.42 * math.sin(th)
        ca, sa = math.cos(math.radians(-24)), math.sin(math.radians(-24))
        dot(cv, (x + ex * ca - ey * sa, y + ex * sa + ey * ca), s * 0.07, CYAN, oa)


def wordmark(cv, x, y, size, a=1.0, spacing=0.12):
    s = "MONETUM"
    widths = [text_w(ch, size, "xbold") for ch in s]
    total = sum(widths) + spacing * size * (len(s) - 1)
    xx = x - total / 2
    for ch, w_ in zip(s, widths):
        text(cv, ch, xx, y, size, WHITE, a, "xbold", align="left", glow=0.25)
        xx += w_ + spacing * size

