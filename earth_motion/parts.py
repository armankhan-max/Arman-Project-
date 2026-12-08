"""Reusable 2D pieces: icons, cards, gauges, bars, ship, galaxy points."""
import math

import numpy as np

from engine import (W, H, CYAN, GOLD, MAG, LILAC, WHITE, GREY, DIM, RED, GREEN, BLUE, clamp, prog, smooth, ease_out,
                    back_out, fmt_int)


class T2:
    """local 2D coords -> screen: (x*s + ox, y*s + oy)"""

    def __init__(self, ox, oy, s=1.0):
        self.ox, self.oy, self.s = ox, oy, s

    def __call__(self, x, y):
        return self.ox + x * self.s, self.oy + y * self.s

    def pts(self, xs, ys):
        return self.ox + np.asarray(xs) * self.s, self.oy + np.asarray(ys) * self.s


def poly_local(fr, T, xs, ys, color, w=2.0, a=1.0, glow=0.5, closed=False, dash=None):
    X, Y = T.pts(xs, ys)
    if closed:
        X, Y = np.append(X, X[0]), np.append(Y, Y[0])
    fr.poly2(X, Y, color, w, a, glow, dash)


def arc_pts(cx, cy, r, a0, a1, n=60, ry=None):
    th = np.linspace(a0, a1, n)
    return cx + r * np.cos(th), cy + (ry if ry is not None else r) * np.sin(th)


# ------------------------------------------------------------------ text cards
def name_card(fr, name, sub, t, t0, t1, y=470, size=46, color=WHITE, sub_color=GREY, x=None):
    a = clamp((t - t0) / 0.5) * clamp((t1 - t) / 0.5)
    if a <= 0:
        return
    dy = (1 - ease_out((t - t0) / 0.6)) * 14
    x = W / 2 if x is None else x
    fr.text(x, y + dy, name, size, color, a, "light")
    fr.text(x, y + size * 0.95 + dy, sub, size * 0.42, sub_color, a * 0.9, "med")


def big_number(fr, x, y, value, unit, t, t0, dur=1.2, size=86, color=GOLD, a=1.0, start=0.0, decimals=0, unit_size=None):
    p = ease_out((t - t0) / dur)
    if t < t0:
        return
    v = start + (value - start) * p
    s = f"{v:,.{decimals}f}" if decimals else fmt_int(v)
    w1 = fr.tw(s, size, "bold")
    us = unit_size or size * 0.42
    w2 = fr.tw(" " + unit, us, "med") if unit else 0
    x0 = x - (w1 + w2) / 2
    al = a * clamp((t - t0) / 0.3)
    fr.text(x0, y, s, size, color, al, "bold", "left", glow=0.35)
    if unit:
        fr.text(x0 + w1, y + size * 0.18, " " + unit, us, WHITE, al * 0.85, "med", "left")


def label_pop(fr, x, y, s, t, t0, size=28, color=WHITE, fnt="med", t1=None, align="center", glow=0.0):
    if t < t0:
        return
    a = clamp((t - t0) / 0.35)
    if t1 is not None:
        a *= clamp((t1 - t) / 0.35)
    dy = (1 - ease_out((t - t0) / 0.45)) * 10
    fr.text(x, y + dy, s, size, color, a, fnt, align, glow)


# ------------------------------------------------------------------ gauge & bars
def gauge(fr, x, y, r, v01, label, sub, color=CYAN, a=1.0, max_label="", min_label="0"):
    th0, th1 = math.pi, 2 * math.pi
    X, Y = arc_pts(x, y, r, th0, th1, 80)
    fr.poly2(X, Y, GREY, 2, a * 0.5, 0)
    X, Y = arc_pts(x, y, r, th0, th0 + (th1 - th0) * clamp(v01), 80)
    fr.poly2(X, Y, color, 4, a, 0.9)
    for k in range(11):
        th = th0 + (th1 - th0) * k / 10
        fr.line2(x + math.cos(th) * (r - 10), y + math.sin(th) * (r - 10), x + math.cos(th) * (r - 2),
                 y + math.sin(th) * (r - 2), GREY, 1.5, a * 0.6, 0)
    th = th0 + (th1 - th0) * clamp(v01)
    fr.disc2(x + math.cos(th) * r, y + math.sin(th) * r, 6, color, a, 1.0)
    fr.text(x, y - 8, label, 34, color, a, "semi", glow=0.25)
    fr.text(x, y + 26, sub, 18, WHITE, a * 0.75)
    fr.text(x - r, y + 18, min_label, 16, GREY, a * 0.8)
    if max_label:
        fr.text(x + r, y + 18, max_label, 16, GREY, a * 0.8)


def bars(fr, x, y, items, t, maxv, width=640, gap=64, a=1.0, log=False, label_w=250):
    """items: (label, value, color, t_appear, value_text)"""
    for i, (lab, v, colr, ta, vt) in enumerate(items):
        if t < ta:
            continue
        p = ease_out((t - ta) / 0.9)
        al = a * clamp((t - ta) / 0.3)
        yy = y + i * gap
        fr.text(x + label_w - 18, yy, lab, 22, WHITE, al * 0.85, "med", "right")
        frac = (math.log10(max(v, 1)) / math.log10(maxv)) if log else v / maxv
        L = max(3, width * frac * p)
        fr.line2(x + label_w, yy, x + label_w + width, yy, DIM, 1.2, al * 0.6, 0)
        fr.line2(x + label_w, yy, x + label_w + L, yy, colr, 5, al, 0.9)
        fr.disc2(x + label_w + L, yy, 5, colr, al, 1)
        fr.text(x + label_w + L + 20, yy, vt, 22, colr, al * clamp((t - ta - 0.3) / 0.4), "semi", "left")


# ------------------------------------------------------------------ icons
def sun_icon(fr, x, y, r, a=1.0, t=0.0, rays=True, color=GOLD):
    fr.circle2(x, y, r, color, 2.4, a, 1.0, fill=(40, 26, 4), fill_a=a)
    fr.disc2(x, y, r * 0.55, color, a * 0.5, 1.2, halo=2.2)
    if rays:
        for k in range(12):
            th = k * math.pi / 6 + t * 0.15
            r0, r1 = r * 1.35, r * (1.7 + 0.12 * math.sin(t * 2 + k))
            fr.line2(x + math.cos(th) * r0, y + math.sin(th) * r0, x + math.cos(th) * r1, y + math.sin(th) * r1,
                     color, 2, a * 0.8, 0.7)


def earth_icon(fr, x, y, r, a=1.0, t=0.0, color=CYAN):
    fr.circle2(x, y, r, color, 2.2, a, 0.8, fill=(2, 8, 14), fill_a=a)
    for k in range(3):
        ph = (t * 0.4 + k / 3) % 1.0
        sx = math.cos(ph * math.pi)
        X, Y = arc_pts(x, y, r, -math.pi / 2, math.pi / 2, 30)
        fr.poly2(x + (X - x) * sx, Y, color, 1.3, a * 0.5, 0)
    fr.line2(x - r, y, x + r, y, color, 1.3, a * 0.5, 0)


def chair_icon(fr, x, y, s, a=1.0, color=WHITE):
    T = T2(x, y, s)
    poly_local(fr, T, [-0.5, -0.5, 0.5, 0.5], [-1.1, 0.1, 0.1, 1.0], color, 2.2, a)
    poly_local(fr, T, [-0.5, -0.5], [0.1, 1.0], color, 2.2, a)
    poly_local(fr, T, [-0.5, 0.5], [-0.05, -0.05], color, 2.2, a)
    fr.disc2(*T(0.05, -0.45), 6, GOLD, a, 1)


def galaxy_icon(fr, x, y, r, a=1.0, t=0.0, color=LILAC):
    for arm in range(2):
        th = np.linspace(0, 3.6, 70)
        rr = r * 0.12 * np.exp(0.6 * th)
        rr = np.minimum(rr, r)
        ang = th + arm * math.pi + t * 0.2
        fr.poly2(x + rr * np.cos(ang), y + rr * np.sin(ang) * 0.55, color, 2, a * 0.9, 0.8)
    fr.disc2(x, y, r * 0.12, WHITE, a, 1.2)


def cmb_icon(fr, x, y, r, a=1.0):
    X, Y = arc_pts(x, y, r, 0, 2 * math.pi, 80, ry=r * 0.5)
    fr.poly2(X, Y, WHITE, 1.6, a * 0.7, 0.3)
    for k, cl in ((-1, CYAN), (1, MAG)):
        for j in range(1, 4):
            X, Y = arc_pts(x + k * r * 0.45, y, r * 0.13 * j, 0, 2 * math.pi, 40, ry=r * 0.09 * j)
            fr.poly2(X, Y, cl, 1.5, a * (0.9 - j * 0.2), 0.5)


def dino_icon(fr, x, y, s, a=1.0, color=GREEN):
    # sauropod silhouette outline
    pts = [(-1.6, 0.2), (-1.1, 0.0), (-0.7, -0.35), (0.0, -0.5), (0.6, -0.35), (0.95, -0.9), (1.05, -1.45),
           (1.25, -1.6), (1.45, -1.5), (1.3, -1.35), (1.15, -0.85), (1.0, -0.15), (0.9, 0.15), (0.75, 0.75),
           (0.55, 0.75), (0.55, 0.25), (-0.2, 0.25), (-0.25, 0.75), (-0.45, 0.75), (-0.5, 0.2), (-1.1, 0.15),
           (-1.6, 0.2)]
    xs, ys = zip(*pts)
    poly_local(fr, T2(x, y, s), xs, ys, color, 2.4, a, 0.7)


def pyramid_icon(fr, x, y, s, a=1.0, color=GOLD):
    T = T2(x, y, s)
    poly_local(fr, T, [-1, 0, 1, -1], [0.6, -0.6, 0.6, 0.6], color, 2.2, a, 0.6)
    poly_local(fr, T, [0, 0.25], [-0.6, 0.6], color, 1.5, a * 0.6, 0)
    poly_local(fr, T, [1.0, 1.7, 2.4, 1.0], [0.6, -0.25, 0.6, 0.6], color, 1.8, a * 0.7, 0.4)


def moon_icon(fr, x, y, r, a=1.0, color=LILAC):
    X, Y = arc_pts(x, y, r, math.pi * 0.35, math.pi * 1.65, 50)
    X2, Y2 = arc_pts(x + r * 0.45, y - r * 0.1, r * 0.8, math.pi * 1.55, math.pi * 0.45, 50)
    fr.poly2(np.concatenate([X, X2]), np.concatenate([Y, Y2]), color, 2.2, a, 0.8)


def bell_icon(fr, x, y, s, a=1.0, wob=0.0, color=GOLD):
    c, sn = math.cos(wob), math.sin(wob)

    def R(px, py):
        return x + (px * c - py * sn) * s, y + (px * sn + py * c) * s
    body = [(-0.75, 0.55), (-0.6, 0.3), (-0.55, -0.25), (-0.35, -0.62), (0, -0.75), (0.35, -0.62), (0.55, -0.25),
            (0.6, 0.3), (0.75, 0.55), (-0.75, 0.55)]
    P = [R(*p) for p in body]
    fr.poly2([p[0] for p in P], [p[1] for p in P], color, 2.6, a, 0.8)
    cx, cy = R(0, 0.72)
    fr.circle2(cx, cy, 0.14 * s, color, 2.4, a, 0.8)
    tx, ty = R(0, -0.88)
    fr.circle2(tx, ty, 0.08 * s, color, 2, a, 0.6)


def pill(fr, x, y, text, color=MAG, a=1.0, scale=1.0, filled=False):
    w = (fr.tw(text, 26, "semi") + 56) * scale
    h = 54 * scale
    fr.rect2(x - w / 2, y - h / 2, w, h, color, 2.4, a, 0.8, r=h / 2, fill=(60, 14, 36) if not filled else color,
             fill_a=0.9)
    fr.text(x, y, text, 26 * scale, WHITE if not filled else (20, 20, 24), a, "semi")


def cross_mark(fr, x, y, r, a=1.0, p=1.0, color=MAG):
    fr.line2(x - r, y - r, x - r + 2 * r * clamp(p * 2), y - r + 2 * r * clamp(p * 2), color, 5, a, 1)
    if p > 0.5:
        q = clamp(p * 2 - 1)
        fr.line2(x + r, y - r, x + r - 2 * r * q, y - r + 2 * r * q, color, 5, a, 1)


def check_mark(fr, x, y, r, a=1.0, p=1.0, color=GREEN):
    P = np.array([[x - r, y], [x - r * 0.3, y + r * 0.7], [x + r, y - r * 0.8]])
    from engine import partial
    Q = partial(P, p)
    fr.poly2(Q[:, 0], Q[:, 1], color, 4, a, 1)


def snowflake(fr, x, y, r, a=1.0, color=CYAN):
    for k in range(3):
        th = k * math.pi / 3
        fr.line2(x - math.cos(th) * r, y - math.sin(th) * r, x + math.cos(th) * r, y + math.sin(th) * r, color, 2, a, 0.6)


def mini_axes(fr, x, y, s, a=1.0):
    fr.arrow2(x, y, x + s, y + s * 0.35, CYAN, 2, a, 9, 0.6)
    fr.arrow2(x, y, x - s * 0.8, y + s * 0.45, GOLD, 2, a, 9, 0.6)
    fr.arrow2(x, y, x, y - s, MAG, 2, a, 9, 0.6)
    fr.disc2(x, y, 4, WHITE, a, 1)


def butterfly(fr, x, y, s, t, a=1.0, color=LILAC):
    flap = 0.35 + 0.65 * abs(math.sin(t * 9))
    for sgn in (-1, 1):
        xs = [0, sgn * 0.9 * flap, sgn * 1.0 * flap, sgn * 0.2, 0]
        ys = [0, -0.9, -0.1, 0.25, 0]
        poly_local(fr, T2(x, y, s), xs, ys, color, 1.8, a, 0.6)
        xs2 = [0, sgn * 0.6 * flap, sgn * 0.45 * flap, 0]
        ys2 = [0.1, 0.25, 0.75, 0.2]
        poly_local(fr, T2(x, y, s), xs2, ys2, color, 1.6, a, 0.5)


# ------------------------------------------------------------------ ship
def ship(fr, T, a=1.0, t=0.0, moving=False, cabin=True, color=WHITE, sea=True, sea_a=1.0):
    """Ship in local coords: hull spans x in [-3, 3], deck at y=0, waterline y=1.1."""
    hull_x = [-3.2, 3.4, 2.6, -2.6, -3.2]
    hull_y = [0.0, 0.0, 1.6, 1.6, 0.0]
    poly_local(fr, T, hull_x, hull_y, color, 2.2, a, 0.4)
    # superstructure + mast
    poly_local(fr, T, [-1.2, -1.2, 0.6, 0.6], [0, -0.9, -0.9, 0], color, 2, a * 0.85, 0.3)
    poly_local(fr, T, [1.8, 1.8], [0, -2.6], color, 2, a * 0.8, 0.3)
    poly_local(fr, T, [1.8, 2.9, 1.8], [-2.5, -1.1, -1.1], GOLD, 1.8, a * 0.8, 0.3)
    if cabin:
        poly_local(fr, T, [-1.8, 1.6, 1.6, -1.8], [0.25, 0.25, 1.35, 1.35], CYAN, 2, a, 0.7, closed=True)
    if sea:
        for k in range(3):
            xs = np.linspace(-6, 6, 120)
            sp = (t * 1.6 if moving else 0.0)
            ys = 1.25 + k * 0.32 + 0.07 * np.sin(xs * 2.2 + sp * 3 + k)
            poly_local(fr, T, xs, ys, BLUE, 1.6, a * sea_a * (0.7 - k * 0.18), 0.3)
        if moving:
            for k in range(4):
                ph = (t * 1.3 + k / 4) % 1.0
                xx = -3.4 - ph * 2.6
                poly_local(fr, T, [xx, xx - 0.7], [1.0 + k * 0.12, 1.0 + k * 0.12], WHITE, 1.5, a * (1 - ph) * 0.7, 0)


def cabin_scene(fr, T, t, a=1.0, show=(1, 1, 1)):
    """contents inside the cabin rect (local -1.8..1.6, 0.25..1.35)."""
    if show[0]:
        for k, (bx, by) in enumerate(((-1.2, 0.65), (-0.6, 0.5))):
            xx = bx + 0.18 * math.sin(t * 1.3 + k * 2)
            yy = by + 0.1 * math.sin(t * 2.1 + k)
            butterfly(fr, *T(xx, yy), T.s * 0.09, t + k, a * show[0])
    if show[1]:
        bx, by = 0.25, 1.25
        poly_local(fr, T, [bx - 0.22, bx - 0.15, bx + 0.15, bx + 0.22], [by - 0.14, by, by, by - 0.14], CYAN, 1.8,
                   a * show[1], 0.4)
        ph = (t * 0.9) % 1.0
        dy = 0.35 + 0.72 * ph ** 2
        fr.disc2(*T(bx, dy), T.s * 0.025, CYAN, a * show[1] * (1 if ph < 0.93 else 0), 0.8)
        poly_local(fr, T, [bx - 0.05, bx + 0.05], [0.3, 0.3], GREY, 1.5, a * show[1], 0)
    if show[2]:
        ph = (t * 0.45) % 1.0
        bx = 0.6 + ph * 0.85
        by = 1.2 - 3.2 * ph * (1 - ph) * 0.75
        fr.disc2(*T(bx, by), T.s * 0.04, GOLD, a * show[2] * clamp((1 - ph) * 8), 0.9)


# ------------------------------------------------------------------ galaxy points (3D)
def galaxy_points(n=2600, R=10.0, seed=5):
    rng = np.random.default_rng(seed)
    pts, cols = [], []
    for i in range(n):
        arm = rng.integers(0, 4)
        rr = R * (rng.uniform(0.08, 1.0) ** 0.8)
        th = math.log(rr / (0.18 * R) + 1e-3) / 0.27 + arm * math.pi / 2 + rng.normal(0, 0.28)
        x, y = rr * math.cos(th), rr * math.sin(th)
        z = rng.normal(0, 0.15 * R * math.exp(-rr / R * 2.5) + 0.02 * R)
        pts.append((x, y, z * 0.35))
        cols.append(rng.integers(0, 3))
    bulge = rng.normal(0, 0.12 * R, (500, 3)) * np.array([1, 1, 0.6])
    P = np.vstack([np.array(pts), bulge])
    C = np.concatenate([np.array(cols), np.full(500, 3)])
    return P, C
