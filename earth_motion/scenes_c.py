"""Scenes: combined path, wobble, galaxy, adding the arrows, the twist, recap + end card."""
import math

import numpy as np

from engine import *  # noqa
from engine import points2
from parts import *  # noqa
from tl import S, E, NX, wt
from scenes_a import R_E, SPIN_W, spin_ang, spin_icon, orbit_icon, wobble_icon
from scenes_b import sun3, TILT


# ====================================================================== LOGO
def logo(fr, x, y, s, a=1.0, t=0.0, ring=True):
    """Frame Zero mark: an origin with three axes, inside a thin orbit ring."""
    if ring:
        fr.circle2(x, y, s, (120, 200, 255), 2.2 * s / 120, a * 0.7, 0.8)
        X, Y = arc_pts(x, y, s * 0.78, 0, 2 * math.pi, 120, ry=s * 0.30)
        c, sn = math.cos(-0.45), math.sin(-0.45)
        Xr = x + (X - x) * c - (Y - y) * sn
        Yr = y + (X - x) * sn + (Y - y) * c
        fr.poly2(Xr, Yr, GOLD, 2.0 * s / 120, a * 0.55, 0.6)
        th = t * 0.8
        px, py = x + s * 0.78 * math.cos(th), y + s * 0.30 * math.sin(th)
        fr.disc2(x + (px - x) * c - (py - y) * sn, y + (px - x) * sn + (py - y) * c, 5 * s / 120, CYAN, a, 1.2)
    k = s / 120
    fr.arrow2(x, y, x + 78 * k, y + 30 * k, CYAN, 3.2 * k, a, 16 * k, 0.8)
    fr.arrow2(x, y, x - 66 * k, y + 38 * k, GOLD, 3.2 * k, a, 16 * k, 0.8)
    fr.arrow2(x, y, x, y - 84 * k, MAG, 3.2 * k, a, 16 * k, 0.8)
    fr.disc2(x, y, 7 * k, WHITE, a, 1.4, halo=3)


# ====================================================================== COMBINED PATH
def _trochoid(p, x0, x1, y, r, turns, phase=0.0, n=600):
    u = np.linspace(0, p, max(2, int(n * p)))
    cx = x0 + (x1 - x0) * u
    th = 2 * math.pi * turns * u + phase
    return cx + r * np.cos(th), y - r * np.sin(th), cx[-1]


def sc_path(fr, t):
    c1, c2, c3, c4, c5, c6, c7, c8 = (S[k] for k in ("c1", "c2", "c3", "c4", "c5", "c6", "c7", "c8"))
    end = NX("c8")
    fr.cam = Cam(dist=14, az=-60 + (t - c1) * 0.8, el=20)
    if t < c5 - 0.1:
        a = clamp((t - c1 + 0.1) / 0.4) * clamp((c5 - 0.1 - t) / 0.4)
        stars(fr, a * 0.6, t)
        x0, x1, y = 180, 1740, 600
        fr.arrow2(x0, 860, x1, 860, GOLD, 2, a * clamp((t - c1 - 0.5) / 0.5), 14)
        fr.text(960, 900, "direction of the orbit", 22, GOLD, a * clamp((t - c1 - 0.5) / 0.5))
        # c1: earth sliding along with a dot on it
        if t < wt("c2", "loopy") - 0.3:
            a1 = a * clamp((t - c1 - 0.3) / 0.5) * clamp((wt("c2", "loopy") - 0.3 - t) / 0.3)
            ex_ = x0 + 260 + 60 * (t - c1)
            ang = (t - c1) * 1.6
            fr.circle2(ex_, y, 95, CYAN, 2, a1, 0.6, fill=(2, 8, 14))
            fr.disc2(ex_ + 95 * math.cos(ang), y - 95 * math.sin(ang), 8, GOLD, a1, 1.2)
            fr.text(ex_, y + 140, "Earth: spinning", 22, CYAN, a1)
            fr.arrow2(ex_ + 130, y, ex_ + 330, y, GOLD, 2.4, a1, 14)
            fr.text(ex_ + 230, y - 30, "and moving", 22, GOLD, a1)
        # c2: loopy guess
        tl_ = wt("c2", "loopy") - 0.3
        pl = prog(t, tl_, tl_ + 4.0, smooth)
        al_loop = a * (1.0 if t < c3 + 1.2 else lerp(1.0, 0.25, prog(t, c3 + 1.2, c3 + 2.2)))
        if pl > 0:
            X, Y, cx = _trochoid(pl, x0, x1, y, 95, 5.2)
            fr.poly2(X, Y, MAG, 2.4, al_loop, 0.7, dash=(9, 7))
            if t < c3:
                fr.circle2(cx, y, 95, CYAN, 1.8, a * 0.8, 0.5)
                fr.disc2(X[-1], Y[-1], 7, MAG, a, 1.2)
            fr.text(560, 430, "what you might expect", 24, MAG, al_loop * clamp((t - tl_ - 0.5) / 0.4))
        if t > c3:
            a3 = a * clamp((t - c3) / 0.4)
            fr.text(1350, 430, "orbit speed  ≈  64 × spin speed", 28, WHITE, a3, "semi")
            cross_mark(fr, 560, 600, 60, a3 * clamp((c4 + 0.5 - t) / 0.5), prog(t, c3 + 1.2, c3 + 2.0))
        tw_ = c4 - 0.2
        pw = prog(t, tw_, tw_ + 4.2, smooth)
        if pw > 0:
            X, Y, cx = _trochoid(pw, x0, x1, y + 0, 26, 5.2)
            fr.poly2(X, Y, GOLD, 3, a, 1.0)
            fr.circle2(cx, y, 26, CYAN, 1.8, a, 0.6, fill=(2, 8, 14))
            fr.disc2(X[-1], Y[-1], 6, GOLD, a, 1.2)
            fr.text(1350, 700, "your real path  (wobble exaggerated)", 22, GOLD, a * clamp((t - tw_ - 0.6) / 0.4))
        return
    a = clamp((t - c5 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    stars(fr, a * 0.6, t)
    sx, sy = 260, 560
    sun_icon(fr, sx, sy, 46, a, t)
    fr.text(sx, sy + 110, "Sun", 22, GOLD, a)
    ex, ey, R = 1080, 560, 170
    # day / night halves
    X, Y = arc_pts(ex, ey, R, math.pi / 2, 3 * math.pi / 2, 60)
    fr.poly2(X, Y, GOLD, 2.6, a * 0.8, 0.6)
    X, Y = arc_pts(ex, ey, R, -math.pi / 2, math.pi / 2, 60)
    fr.poly2(X, Y, LILAC, 2.6, a * 0.8, 0.6)
    fr.circle2(ex, ey, R, WHITE, 0, a, 0, fill=(3, 8, 14), fill_a=a)
    fr.line2(ex, ey - R, ex, ey + R, GREY, 1.2, a * 0.5, 0, dash=(5, 6))
    fr.text(ex - R * 0.5, ey, "day", 22, GOLD, a * 0.8)
    fr.text(ex + R * 0.5, ey, "night", 22, LILAC, a * 0.8)
    # spin arrow (counter-clockwise seen from the north)
    th = np.linspace(0.3, 1.3, 30)
    fr.poly2(ex + (R + 26) * np.cos(-th), ey + (R + 26) * np.sin(-th), CYAN, 2.2, a, 0.6)
    fr.arrow2(ex + (R + 26) * math.cos(-1.2), ey + (R + 26) * math.sin(-1.2), ex + (R + 26) * math.cos(-1.32),
              ey + (R + 26) * math.sin(-1.32), CYAN, 2.2, a, 12)
    fr.text(ex + R + 90, ey - R + 10, "spin", 20, CYAN, a)
    # orbit arrow from the centre
    fr.arrow2(ex, ey, ex, ey - 250, GOLD, 3, a * clamp((t - c5) / 0.5), 16)
    fr.text(ex + 14, ey - 260, "orbit: 107,000 km/h", 20, GOLD, a * clamp((t - c5) / 0.5), "semi", "left")
    # midnight: speeds add
    tm = wt("c5", "midnight")
    am = a * clamp((t - tm) / 0.4)
    mx, my = ex + R, ey
    fr.disc2(mx, my, 8, WHITE, am, 1.2)
    pm = prog(t, wt("c5", "add together") - 0.3, wt("c5", "add together") + 0.9)
    fr.arrow2(mx + 40, my, mx + 40, my - 250 * min(1, am), GOLD, 3, am, 14)
    fr.arrow2(mx + 40, my - 250, mx + 40, my - 250 - 95 * pm, CYAN, 3, am * clamp(pm * 4), 14)
    fr.text(mx + 70, my + 30, "midnight", 24, WHITE, am, "semi", "left")
    fr.text(mx + 70, my - 300, "107,000 + 1,670", 24, WHITE, am * clamp(pm * 3), "semi", "left")
    fr.arrow2(mx + 95, my, mx + 95, my - 345 * pm, WHITE, 4, am * clamp(pm * 3), 16)
    # noon: they partly cancel
    tn = wt("c6", "noon")
    an = a * clamp((t - tn) / 0.4)
    nx_, ny = ex - R, ey
    fr.disc2(nx_, ny, 8, WHITE, an, 1.2)
    pn = prog(t, wt("c6", "against") - 0.3, wt("c6", "against") + 0.9)
    fr.arrow2(nx_ - 40, ny, nx_ - 40, ny - 250, GOLD, 3, an, 14)
    fr.arrow2(nx_ - 40, ny - 250, nx_ - 40, ny - 250 + 95 * pn, CYAN, 3, an * clamp(pn * 4), 14)
    fr.text(nx_ - 70, ny + 30, "noon", 24, WHITE, an, "semi", "right")
    fr.text(nx_ - 70, ny - 300, "107,000 − 1,670", 24, WHITE, an * clamp(pn * 3), "semi", "right")
    fr.arrow2(nx_ - 95, ny, nx_ - 95, ny - 155 * pn, WHITE, 4, an * clamp(pn * 3), 16)
    if t > c7 - 0.2:
        a7 = a * clamp((t - wt("c7", "three thousand") + 0.3) / 0.4)
        big_number(fr, 1500, 860, 3340, "km/h faster at midnight", t, wt("c7", "three thousand") - 0.3, 1.2, 60, GOLD, a7,
                   unit_size=22)
    if t > c8 - 0.2:
        a8 = a * clamp((t - c8) / 0.5)
        moon_icon(fr, 380, 860, 34, a8)
        for k in range(3):
            fr.text(440 + k * 26, 820 - k * 22, "z", 22 + k * 6, LILAC, a8 * clamp((t - c8 - 0.3 * k) / 0.3), "semi")
        fr.text(520, 890, "the fast lane", 32, GOLD, a8, "semi", "left", glow=0.3)


# ====================================================================== WOBBLE
def _top_icon(fr, x, y, s, a, phi, t):
    tilt = math.radians(18)
    tip = (x, y)
    ax = (math.sin(tilt) * math.cos(phi), math.cos(tilt))
    hx, hy = x + s * 1.9 * ax[0], y - s * 1.9 * ax[1] + s * 0.25 * math.sin(tilt) * math.sin(phi)
    perp = (ax[1], ax[0])
    bx, by = x + s * 1.1 * ax[0], y - s * 1.1 * ax[1]
    w = s * 0.85
    fr.poly2([tip[0], bx - perp[0] * w, bx + perp[0] * w, tip[0]], [tip[1], by - perp[1] * w * 0.2 - 0, by + perp[1] * w * 0.2, tip[1]],
             LILAC, 2.2, a, 0.6)
    X, Y = arc_pts(bx, by, w, 0, 2 * math.pi, 40, ry=w * 0.3)
    fr.poly2(X, Y, LILAC, 2.0, a, 0.6)
    fr.line2(bx, by, hx, hy, LILAC, 3, a, 0.6)
    fr.line2(x - s, y + 2, x + s, y + 2, GREY, 1.5, a * 0.5, 0)


def sc_wobble(fr, t):
    w1, w2, w3, w4, w5, w6 = (S[k] for k in ("w1", "w2", "w3", "w4", "w5", "w6"))
    end = NX("w6")
    if t < w4 - 0.1:
        a = clamp((t - w1 + 0.1) / 0.4) * clamp((w4 - 0.1 - t) / 0.4)
        fr.cam = cam_keys(t, [(w1 - 0.3, dict(dist=12, az=-60, el=18, shift=(-260, 90), target=(0, 0, 0.6))),
                              (w4, dict(dist=11, az=-80, el=24))], drift=0.4)
        stars(fr, a, t)
        tp = wt("w2", "swings")
        phi = 0.0
        if t > tp:
            phi = 0.25 * (t - tp) ** 1.3
        t3a, t3b = wt("w3", "one full") - 0.2, E["w3"]
        if t > t3a:
            phi = 0.25 * (t3a - tp) ** 1.3 + 2 * math.pi * prog(t, t3a, t3b, smooth)
        Rg = 1.9
        M = earth_matrix(t * 3.0, TILT, math.degrees(phi) + 90)
        A = M @ np.array([0, 0, 1.0])
        L = 3.4
        fr.line3((0, 0, -L), (0, 0, L), WHITE, 1.4, a * 0.4, 0, dash=(6, 6))
        if t > tp - 0.5:
            ac = a * clamp((t - tp + 0.5) / 0.6)
            h = L * math.cos(math.radians(TILT))
            rr = L * math.sin(math.radians(TILT))
            fr.circle3((0, 0, h), (0, 0, 1), rr, MAG, 1.6, ac * 0.7, 0.4, dash=(7, 6))
            fr.circle3((0, 0, -h), (0, 0, 1), rr, MAG, 1.2, ac * 0.35, 0, dash=(7, 6))
            for k in range(8):
                q = k * math.pi / 4
                fr.line3((0, 0, 0), (rr * math.cos(q), rr * math.sin(q), h), MAG, 1, ac * 0.18, 0)
        globe(fr, (0, 0, 0), Rg, M, a=a, grid_a=0.3)
        fr.line3(-A * L, A * L, MAG, 3, a, 1.0)
        fr.dot3(A * L, 6, MAG, a, 1.2)
        _top_icon(fr, 1480, 640, 70, a * clamp((t - tp) / 0.5), phi * 3, t)
        fr.text(1480, 720, "like a wobbling top", 22, LILAC, a * clamp((t - wt("w2", "spinning top")) / 0.4))
        if t > w3 - 0.2:
            a3 = a * clamp((t - w3) / 0.4)
            fr.text(1480, 300, "precession", 44, MAG, a3, "light", glow=0.3)
            yrs = 26000 * prog(t, t3a, t3b, smooth)
            fr.text(1480, 380, f"{yrs:,.0f} years", 40, WHITE, a3 * clamp((t - t3a) / 0.3), "bold")
        return
    a = clamp((t - w4 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=14, az=-60 + (t - w4) * 1.2, el=30)
    stars(fr, a * 0.7, t)
    cx, cy, R = 900, 590, 300
    X, Y = arc_pts(cx, cy, R, 0, 2 * math.pi, 160)
    fr.poly2(X, Y, MAG, 1.6, a * 0.6, 0.4, dash=(8, 7))
    fr.disc2(cx, cy, 3, GREY, a)
    fr.text(cx, cy + 26, "the path of the axis across the sky", 18, GREY, a * 0.8)

    def pos(years):
        ang = -math.pi / 2 - 2 * math.pi * years / 25772
        return cx + R * math.cos(ang), cy + R * math.sin(ang)
    starsl = [("Polaris", 0, WHITE, "today"), ("Thuban", -4600, GOLD, "about 2600 BC"), ("Vega", 12000, CYAN, "about AD 14,000")]
    for name, yr, cl, when in starsl:
        x, y = pos(yr)
        x += 26 if yr == 0 else 0
        fr.disc2(x, y, 6 if name != "Vega" else 8, cl, a, 1.6, halo=3.4)
        fr.text(x + 22, y - 14, name, 24, cl, a, "semi", "left")
    # pointer
    t5, t6 = wt("w5", "thoo-ban") - 1.5, wt("w6", "vega") - 1.6
    yr = 0.0
    if t > wt("w5", "four and a half") - 0.2:
        yr = -4600 * prog(t, wt("w5", "four and a half") - 0.2, t5 + 1.6)
    if t > S["w6"]:
        yr = -4600 + 16600 * prog(t, S["w6"], t6 + 1.6)
    px, py = pos(yr)
    fr.circle2(px, py, 22, MAG, 2.6, a, 1.0)
    fr.line2(cx, cy, px, py, MAG, 1.4, a * 0.4, 0, dash=(5, 6))
    label = "today" if abs(yr) < 300 else (f"{-yr:,.0f} years ago" if yr < 0 else f"in {yr:,.0f} years")
    fr.text(1520, 460, "north pole points at:", 22, GREY, a)
    fr.text(1520, 510, label, 36, MAG, a, "semi", glow=0.3)
    if t > wt("w5", "pyramids") - 0.3:
        ap = a * clamp((t - wt("w5", "pyramids") + 0.3) / 0.4) * clamp((S["w6"] + 1.0 - t) / 0.5)
        pyramid_icon(fr, 1480, 680, 44, ap)
        fr.text(1520, 760, "the pyramids of Giza", 22, GOLD, ap)


# ====================================================================== GALAXY
GP, GC = galaxy_points(2600, 10.0)
SUN_R = 6.2
G_COLS = [(150, 140, 255), (110, 210, 235), (235, 230, 255), (255, 214, 150)]


def draw_galaxy(fr, rot, a, center=(0, 0, 0), tilt=None):
    if a <= 0.01:
        return
    P = GP @ rz(rot).T
    if tilt is not None:
        P = P @ tilt.T
    P = P + np.asarray(center)
    x, y, z = fr.cam.project(P)
    ok = z > 0.05
    for ci, cl in enumerate(G_COLS):
        m = ok & (GC == ci)
        points2(fr, x[m], y[m], cl, 2.1 if ci < 3 else 2.6, a * (0.55 if ci < 3 else 0.7), 0.35)
    fr.dot3(center, 16, (255, 230, 190), a * 0.8, 1.5, halo=3.5)


def sc_galaxy(fr, t):
    g1, g2, g3, g4, g5, g6, g7, g8 = (S[k] for k in ("g1", "g2", "g3", "g4", "g5", "g6", "g7", "g8"))
    end = NX("g8")
    if t < g6 - 0.1:
        a = clamp((t - g1 + 0.1) / 0.4) * clamp((g6 - 0.1 - t) / 0.4)
        rot = 0.02 * (t - g1)
        psi = rot + 0.0
        sun = np.array([SUN_R * math.cos(psi), SUN_R * math.sin(psi), 0])
        if t > g3:
            psi = rot + 0.09 * (t - g3)
            sun = np.array([SUN_R * math.cos(psi), SUN_R * math.sin(psi), 0])
        z = prog(t, g1 + 1.4, g2 + 1.2, lambda x: x)
        dist = 0.25 * (30 / 0.25) ** smooth(z)
        tgt = lerpv(sun, (0, 0, 0), smooth(clamp((z - 0.35) / 0.65)))
        fr.cam = Cam(target=tuple(tgt), dist=dist, az=-70 + 20 * smooth(z) + (t - g1) * 0.6, el=lerp(55, 38, smooth(z)),
                     fov=36, shift=(lerp(0, -300, prog(t, g3, g3 + 1.5)), 80))
        stars(fr, a, t)
        # tiny solar system at the start
        asys = a * clamp(1 - z * 1.3)
        fr.dot3(sun, 10, GOLD, a * clamp(1 - z * 1.3), 1.4, halo=2.5)
        if asys > 0:
            fr.circle3(sun, (0, 0.5, 0.86), 0.045, CYAN, 1.4, asys * 0.8, 0.4)
            fr.text3(sun, "the Sun and its planets", 22, GOLD, a * clamp(1 - z * 2.5), dy=60)
        draw_galaxy(fr, rot, a * clamp(0.25 + z * 2.5))
        ay = a * clamp((t - g2) / 0.5)
        fr.dot3(sun, 6, GOLD, ay, 1.6, halo=3.5)
        fr.text3(sun, "you are here", 20, GOLD, ay, "semi", dy=-30)
        fr.text3((0, 0, 0), "Milky Way", 24, WHITE, ay * clamp((g3 + 0.5 - t) / 0.5), dy=330)
        if t > g3:
            a3 = a * clamp((t - g3) / 0.5)
            arc = [np.array([SUN_R * math.cos(q), SUN_R * math.sin(q), 0]) for q in np.linspace(max(rot, psi - 1.4), psi, 40)]
            fr.poly3(arc, GOLD, 2.6, a3, 0.9)
            ts_ = wt("g3", "two hundred")
            fr.text(1500, 360, "the Sun's speed", 22, GREY, a * clamp((t - ts_) / 0.4))
            big_number(fr, 1500, 410, 230, "km/s", t, ts_ - 0.2, 1.0, 64, GOLD, a)
            tk = wt("g3", "eight hundred")
            if t > tk - 0.2:
                big_number(fr, 1500, 490, 828_000, "km/h", t, tk - 0.2, 1.0, 40, WHITE, a)
        if t > g4:
            a4 = a * clamp((t - g4) / 0.4)
            pl = prog(t, g4 + 0.4, g5 - 0.2)
            ring = [np.array([SUN_R * 1.1 * math.cos(q), SUN_R * 1.1 * math.sin(q), 0])
                    for q in np.linspace(psi, psi + 2 * math.pi * pl, 120)]
            fr.poly3(ring, MAG, 2, a4 * 0.8, 0.6, dash=(8, 6))
            fr.text(1500, 620, "one lap", 22, GREY, a4)
            fr.text(1500, 668, f"{230 * pl:,.0f} million years", 40, MAG, a4, "bold", glow=0.2)
        if t > g5:
            a5 = a * clamp((t - g5 - 0.2) / 0.4)
            dino_icon(fr, 1430, 840, 42, a5)
            fr.text(1560, 830, "last time we were here:", 20, GREY, a5, "med", "left")
            fr.text(1560, 862, "the first dinosaurs", 26, GREEN, a5, "semi", "left")
        return
    # ---------- helix
    a = clamp((t - g6 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    stretch = prog(t, wt("g8", "each year") - 0.6, wt("g8", "each year") + 3.0)
    pitch = lerp(3.2, 48.0, stretch)          # forward distance per orbit (orbit radius = 1)
    w_vis = 2 * math.pi / 3.6                 # one orbit per 3.6 s
    tau = (t - g6) * w_vis
    alpha = math.radians(60)
    u = np.array([0, 1.0, 0])
    v = np.array([math.cos(alpha), 0, math.sin(alpha)])

    def sun_at(tt):
        return np.array([pitch * tt / (2 * math.pi), 0, 0])

    def earth_at(tt):
        return sun_at(tt) + np.cos(tt) * u + np.sin(tt) * v
    sun_now = sun_at(tau)
    far = dict(dist=lerp(9, 70, stretch), az=lerp(-60, -88, stretch), el=lerp(24, 14, stretch), fov=36,
               shift=(lerp(0, -200, stretch), 90))
    fr.cam = Cam(target=tuple(sun_now - np.array([lerp(1.2, pitch * 1.6, stretch), 0, 0])), **far)
    stars(fr, a, t)
    turns = 6
    tt = np.linspace(max(0, tau - 2 * math.pi * turns), tau, 700)
    Pe = np.array([earth_at(k) for k in tt])
    Ps = np.array([sun_at(k) for k in tt])
    fr.poly3(Ps, GOLD, 2.2, a * 0.7, 0.6)
    fr.poly3(Pe, CYAN, 2.6, a, 0.9)
    fr.dot3(sun_now, 13, GOLD, a, 1.5, halo=2.8)
    fr.dot3(earth_at(tau), 6, CYAN, a, 1.3)
    fr.arrow3(sun_now + np.array([1.6, 0, 0]), sun_now + np.array([1.6 + 1.6 + stretch * 10, 0, 0]), GOLD, 2.2,
              a * clamp((t - g6 - 0.8) / 0.5), 14)
    fr.text3(sun_now + np.array([2.4 + stretch * 6, 0, 0]), "Sun's direction of travel", 20, GOLD,
             a * clamp((t - g6 - 0.8) / 0.5) * clamp(1 - stretch * 2), dy=-26)
    if t > g7:
        a7 = a * clamp((t - wt("g7", "helix")) / 0.4) * clamp((g8 + 0.6 - t) / 0.5)
        fr.text(W / 2, 950, "a helix: a coil through space", 30, CYAN, a7, "semi")
        fr.text(W / 2, 995, "(this one squashed so you can see it)", 20, GREY, a7)
    if stretch > 0:
        a8 = a * clamp((stretch - 0.6) * 3)
        fr.text(W / 2 - 300, 930, "forward each year", 22, GREY, a8)
        fr.text(W / 2 - 300, 975, "7.3 billion km", 38, GOLD, a8, "bold")
        fr.text(W / 2 + 300, 930, "loop width", 22, GREY, a8)
        fr.text(W / 2 + 300, 975, "0.3 billion km", 38, CYAN, a8, "bold")


# ====================================================================== VECTORS
V_SPIN = np.array([0.0, 0.004, 0.0])
V_ORB = np.array([0.18, 0.12, -0.2])
V_SUN = np.array([0.0, 2.3, 0.0])
V_MW = np.array([-0.295, -4.82, 2.68])
VECS = [("spin", V_SPIN, CYAN, "0.5 km/s"), ("orbit", V_ORB, GREEN, "30 km/s"), ("galaxy", V_SUN, GOLD, "230 km/s"),
        ("Milky Way", V_MW, LILAC, "550 km/s")]


def sc_vectors(fr, t):
    v1, v2, v3, v4, v5, v6, v7, v8, v9, v10 = (S[k] for k in ("v1", "v2", "v3", "v4", "v5", "v6", "v7", "v8", "v9", "v10"))
    end = NX("v10")
    if t < v2 - 0.1:
        a = clamp((t - v1 + 0.1) / 0.4) * clamp((v2 - 0.1 - t) / 0.4)
        fr.cam = Cam(dist=14, az=-60 + (t - v1), el=20)
        stars(fr, a, t)
        galaxy_icon(fr, 560, 560, 90, a, t)
        fr.text(560, 690, "Milky Way", 24, WHITE, a)
        ta = wt("v1", "andromeda")
        aa = a * clamp((t - ta + 0.4) / 0.5)
        galaxy_icon(fr, 1180, 520, 150, aa, -t, color=(180, 160, 255))
        fr.text(1180, 690, "Andromeda", 24, WHITE, aa)
        fr.arrow2(680, 560, 1000, 540, MAG, 2.6, aa, 16)
        fr.text(840, 505, "110 km/s closer", 22, MAG, aa, "semi")
        tc = wt("v1", "larger clusters")
        ac = a * clamp((t - tc) / 0.5)
        for k in range(14):
            rng = np.random.default_rng(k)
            gx, gy = 1580 + rng.normal(0, 60), 560 + rng.normal(0, 120)
            X, Y = arc_pts(gx, gy, rng.uniform(8, 18), 0, 2 * math.pi, 20, ry=rng.uniform(4, 10))
            fr.poly2(X, Y, LILAC, 1.4, ac * 0.8, 0.4)
        fr.arrow2(560, 760, 1450, 760, LILAC, 2.2, ac, 14, dash=(10, 8))
        fr.text(1005, 800, "pulled by even larger clusters of galaxies", 22, LILAC, ac)
        return
    if t < v8 - 0.1:
        a = clamp((t - v2 + 0.1) / 0.4) * clamp((v8 - 0.1 - t) / 0.4)
        if t < v3 - 0.1:
            fr.cam = Cam(dist=14, az=-60, el=20)
            stars(fr, a, t)
            ax = a * clamp((v3 - 0.1 - t) / 0.3)
            icons = (spin_icon, orbit_icon, galaxy_icon, galaxy_icon)
            for k, fn in enumerate(icons):
                x = 480 + k * 320
                fn(fr, x, 540, 52 if k < 3 else 70, ax, t)
                if k < 3:
                    fr.text(x + 160, 540, "+", 54, WHITE, ax, "light")
            fr.text(W / 2, 760, "=  ?", 60, GOLD, ax, "light", glow=0.3)
            return
        fr.cam = cam_keys(t, [(v3 - 0.2, dict(dist=14.5, az=-30, el=18, fov=36, shift=(-120, 100), target=(0, 0, 0.9))),
                              (v6, dict(az=-65, el=22, dist=13.5)), (v8, dict(az=-80, el=24, dist=12.8))], drift=0.4)
        stars(fr, a, t)
        axes3(fr, L=4.2, colors=(CYAN, GOLD, MAG), a=a * 0.45, ticks=False, label_a=0.0)
        # arrows appear, then line up head to tail
        tapp = [wt("v5", "spin") - 0.2, wt("v5", "orbit") - 0.2, wt("v5", "galaxy") - 0.2, wt("v5", "galaxy") + 0.6]
        tapp = [min(x, wt("v3", "arrow") + 0.3 * k) for k, x in enumerate(tapp)]
        ph = prog(t, wt("v4", "head to tail") - 0.4, wt("v4", "head to tail") + 2.4)
        cum = np.zeros(3)
        for k, (name, V, cl, lab) in enumerate(VECS):
            ak = a * clamp((t - tapp[k]) / 0.4)
            tail = cum * ph
            tip = tail + V * ease_out((t - tapp[k]) / 0.8)
            if np.linalg.norm(V) < 0.05:
                fr.dot3(tail, 5, cl, ak, 1.2)
                fr.text3(tail, f"{name}: {lab} (too small to see)", 18, cl, ak, dx=-20, dy=34, align="right")
            else:
                fr.arrow3(tail, tip, cl, 3.2, ak, 18)
                fr.text3((tail + tip) / 2, f"{name}  {lab}", 20, cl, ak, "semi", dx=18, dy=-14, align="left")
            cum = cum + V
        # partial cancel highlight
        if t > v5 + 1.5:
            a5 = a * clamp((t - wt("v5", "cancel") + 0.3) / 0.4) * clamp((v6 + 0.3 - t) / 0.4)
            fr.text(W / 2 + 330, 980, "gold and purple partly cancel", 24, WHITE, a5)
        if t > v6:
            a6 = a * clamp((t - wt("v6", "single arrow") + 0.2) / 0.4)
            tot = V_SPIN + V_ORB + V_SUN + V_MW
            fr.arrow3((0, 0, 0), tot * prog(t, wt("v6", "single arrow"), wt("v6", "single arrow") + 1.2), WHITE, 4.4, a6, 22)
            fr.text3(tot * 0.55, "total  ≈ 370 km/s", 28, WHITE, a6 * clamp((t - v6 - 1.5) / 0.4), "bold", dx=-30, align="right",
                     glow=0.3)
        return
    # ---------- CMB
    a = clamp((t - v8 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=14, az=-60 + (t - v8), el=20)
    stars(fr, a * 0.4, t)
    _cmb_map(fr, t, a)


_grid = None


def _cmb_grid():
    global _grid
    if _grid is None:
        pts = []
        rng = np.random.default_rng(3)
        for uy in np.linspace(-0.98, 0.98, 46):
            for ux in np.linspace(-0.99, 0.99, 92):
                if ux * ux + uy * uy <= 1.0:
                    pts.append((ux + rng.normal(0, 0.004), uy + rng.normal(0, 0.006)))
        P = np.array(pts)
        lam = math.pi * P[:, 0] / np.sqrt(np.clip(1 - P[:, 1] ** 2, 1e-3, 1))
        lat = -P[:, 1] * math.pi / 2
        D = np.column_stack([np.cos(lat) * np.cos(lam), np.cos(lat) * np.sin(lam), np.sin(lat)])
        apex = latlon(48, -96 + 180 - 180)
        dip = D @ unit(apex)
        noise = rng.normal(0, 0.18, len(P))
        _grid = (P, dip, noise)
    return _grid


def _cmb_map(fr, t, a):
    v8, v9, v10 = S["v8"], S["v9"], S["v10"]
    P, dip, noise = _cmb_grid()
    cx, cy, Rx, Ry = 900, 580, 560, 280
    X = cx + P[:, 0] * Rx
    Y = cy + P[:, 1] * Ry
    X2, Y2 = arc_pts(cx, cy, Rx, 0, 2 * math.pi, 160, ry=Ry)
    fr.poly2(X2, Y2, WHITE, 1.6, a * 0.6, 0.3)
    fr.text(cx, cy + Ry + 88, "the whole sky in every direction: the afterglow of the Big Bang", 22, GREY, a)
    md = prog(t, wt("v9", "warmer") - 1.0, wt("v9", "warmer") + 0.8)
    val = (1 - md) * noise * 0.8 + md * (dip + noise * 0.15)
    for sgn, cl in ((1, MAG), (-1, CYAN)):
        for lvl in range(5):
            lo, hi = lvl / 5, (lvl + 1) / 5
            m = (sgn * val > lo) & (sgn * val <= hi + (1 if lvl == 4 else 0))
            points2(fr, X[m], Y[m], cl, 5.0, a * (0.18 + 0.75 * (lvl + 0.5) / 5), 0.4)
    m0 = np.abs(val) <= 0.0
    points2(fr, X[m0], Y[m0], GREY, 4, a * 0.2)
    if md > 0.5:
        a9 = a * clamp((md - 0.5) * 3)
        ap = np.argmax(dip)
        axp, ayp = X[ap], Y[ap]
        fr.arrow2(cx, cy, axp, ayp, WHITE, 3, a9, 18)
        fr.line2(axp, ayp - 8, axp, cy - Ry - 22, MAG, 1.4, a9 * 0.8)
        fr.text(axp, cy - Ry - 34, "heading this way: slightly warmer", 24, MAG, a9, "semi", glow=0.2)
        an = np.argmin(dip)
        fr.line2(X[an], Y[an] + 8, X[an], cy + Ry + 22, CYAN, 1.4, a9 * 0.8)
        fr.text(X[an], cy + Ry + 46, "behind us: slightly cooler", 24, CYAN, a9, "semi", glow=0.2)
        fr.text(1640, 380, "difference:", 20, GREY, a9)
        fr.text(1640, 415, "0.003 °C", 32, WHITE, a9, "bold")
    if t > v10:
        tv = wt("v10", "three hundred") - 0.3
        fr.text(1640, 560, "our speed", 22, GREY, a * clamp((t - tv) / 0.4))
        big_number(fr, 1640, 610, 370, "km/s", t, tv, 1.0, 56, GOLD, a)
        tk = wt("v10", "one point three") - 0.3
        if t > tk:
            big_number(fr, 1640, 690, 1_330_000, "km/h", t, tk, 1.2, 40, WHITE, a)


# ====================================================================== THE TWIST
CARDS = [("your chair", 0, "r4", "chair"), ("Earth's centre", 1670, "r5", "centre of the earth"),
         ("the Sun", 107_000, "r6", "at the sun"), ("galaxy centre", 828_000, "r6", "galaxy"),
         ("Big Bang afterglow", 1_330_000, "r6", "afterglow")]


def _card_icon(fr, k, x, y, a, t):
    if k == 0:
        chair_icon(fr, x, y, 36, a)
    elif k == 1:
        earth_icon(fr, x, y, 38, a, t)
    elif k == 2:
        sun_icon(fr, x, y, 26, a, t)
    elif k == 3:
        galaxy_icon(fr, x, y, 52, a, t)
    else:
        cmb_icon(fr, x, y, 56, a)


def sc_twist(fr, t):
    r1, r2, r3, r4, r7, r8, r9, r10, r11 = (S[k] for k in ("r1", "r2", "r3", "r4", "r7", "r8", "r9", "r10", "r11"))
    end = NX("r11")
    fr.cam = Cam(dist=14, az=-60 + (t - r1) * 0.7, el=20)
    if t < r3 - 0.1:
        a = clamp((t - r1 + 0.1) / 0.4) * clamp((r3 - 0.1 - t) / 0.4)
        stars(fr, a, t)
        big_number(fr, W / 2, 500, 1_330_000, "km/h", t, r1 + 0.2, 1.0, 110, GOLD, a)
        fr.text(W / 2 + 470, 470, "?", 110, WHITE, a * clamp((t - r1 - 1.2) / 0.4), "light")
        if t > r2:
            p2 = prog(t, r2 + 0.2, r2 + 0.9)
            fr.line2(W / 2 - 400, 505, W / 2 - 400 + 800 * p2, 505, MAG, 5, a, 1.0)
            fr.text(W / 2, 660, "not quite", 44, MAG, a * clamp((t - r2 - 0.4) / 0.4), "semi", glow=0.3)
        return
    if t < r8 - 0.1:
        a = clamp((t - r3 + 0.1) / 0.4) * clamp((r8 - 0.1 - t) / 0.4)
        stars(fr, a, t)
        if t < r4 - 0.1:
            fr.cam = Cam(dist=15, az=-50 + (t - r3) * 3, el=22, shift=(0, 90))
            ax = a * clamp((r4 - 0.1 - t) / 0.4)
            axes3(fr, L=3.6, colors=(CYAN, GOLD, MAG), a=ax)
            pulse = (t * 0.8) % 1.0
            x, y = fr.cam.p2((0, 0, 0))
            fr.circle2(x, y, 10 + 60 * pulse, GOLD, 2.4, ax * (1 - pulse), 0.8)
            fr.disc2(x, y, 8, GOLD, ax, 1.4)
            fr.text(x, y + 60, "the origin: what you measure against", 24, GOLD, ax * clamp((t - wt("r3", "origin")) / 0.4))
            return
        # cards
        active = -1
        for k, (name, v, lid, word) in enumerate(CARDS):
            if t > wt(lid, word) - 0.3:
                active = k
        for k, (name, v, lid, word) in enumerate(CARDS):
            x, y = 300 + k * 330, 500
            ta = wt(lid, word) - 0.3
            seen = t > ta
            ak = a * (0.35 + 0.65 * clamp((t - ta) / 0.4))
            on = (k == active) and t < r7
            colr = GOLD if on else (WHITE if seen else DIM)
            fr.rect2(x - 140, y - 150, 280, 300, colr, 2.4 if on else 1.4, ak, 0.6 if on else 0, r=18, fill=(6, 8, 12))
            _card_icon(fr, k, x, y - 40, ak, t)
            fr.text(x, y + 60, name, 22, WHITE, ak)
            if seen:
                fr.text(x, y + 105, f"{v:,} km/h" if v else "0 km/h", 26, GOLD, a * clamp((t - ta - 0.4) / 0.4), "semi")
            if on:
                mini_axes(fr, x, y - 190 + 6 * math.sin(t * 4), 26, a)
            if t > r7:
                check_mark(fr, x + 105, y - 120, 18, a, prog(t, r7 + 0.15 * k, r7 + 0.15 * k + 0.5))
        if active >= 0 and t < r7:
            name, v, lid, word = CARDS[active]
            ta = wt(lid, word) - 0.3
            prev = CARDS[active - 1][1] if active > 0 else 0
            fr.text(W / 2, 800, "your speed", 24, GREY, a)
            big_number(fr, W / 2, 860, v, "km/h", t, ta, 1.0, 70, GOLD, a, start=prev)
        if t > r7:
            fr.text(W / 2, 850, "every one is correct", 46, GREEN, a * clamp((t - r7 - 0.3) / 0.4), "semi", glow=0.3)
        return
    if t < r10 - 0.1:
        a = clamp((t - r8 + 0.1) / 0.4) * clamp((r10 - 0.1 - t) / 0.4)
        stars(fr, a, t)
        if t < r9 - 0.1:
            ab = a * clamp((r9 - 0.1 - t) / 0.4)
            fr.text(W / 2, 470, "speed of an object", 46, WHITE, ab * clamp((t - r8) / 0.4), "light")
            tr = wt("r8", "relationship") - 0.2
            ar = ab * clamp((t - tr) / 0.4)
            opts = ["your chair", "the Earth", "the Sun", "the galaxy", "the Big Bang afterglow"]
            cur = opts[int(max(0, t - tr) / 0.9) % len(opts)]
            fr.rich(W / 2, 560, [("relative to  ", GOLD, "light"), (cur, GOLD, "semi")], 46, ar, glow=0.2)
            fr.line2(W / 2 - 300, 620, W / 2 + 300, 620, GOLD, 1.5, ar * 0.6, 0.4)
            return
        ab = a
        p = prog(t, r9, r9 + 2.0)
        x0, x1, y = 360, 1560, 560
        fr.line2(x0, y, x0 + (x1 - x0) * p, y, WHITE, 2, ab, 0.4)
        for yr, name, sub, cl, ts in ((1632, "Galileo", "the ship's cabin", GOLD, wt("r9", "galileo")),
                                      (1905, "Einstein", "special relativity", CYAN, wt("r9", "einstein"))):
            x = x0 + (x1 - x0) * (yr - 1600) / (1950 - 1600)
            aa = ab * clamp((t - ts + 0.2) / 0.4)
            fr.disc2(x, y, 9, cl, aa, 1.3)
            fr.text(x, y - 60, str(yr), 34, cl, aa, "bold")
            fr.text(x, y + 50, name, 30, WHITE, aa, "semi")
            fr.text(x, y + 88, sub, 20, GREY, aa)
        return
    if t < r11 - 0.1:
        a = clamp((t - r10 + 0.1) / 0.4) * clamp((r11 - 0.1 - t) / 0.4)
        fr.cam = Cam(dist=26, az=-60 + (t - r10) * 4, el=20, shift=(0, 60))
        stars(fr, a, t)
        rng = np.random.default_rng(12)
        for k in range(26):
            c = rng.uniform(-8, 8, 3) * np.array([1.4, 1.0, 0.6])
            Rm = rz(rng.uniform(0, 6.28) + t * 0.2 * rng.choice([-1, 1])) @ rx(rng.uniform(0, 6.28)) @ ry(rng.uniform(0, 6.28))
            ak = a * clamp((t - r10 - k * 0.06) / 0.4) * 0.85
            for i, cl in enumerate((CYAN, GOLD, MAG)):
                fr.arrow3(c, c + Rm[:, i] * 1.3, cl, 2, ak, 10)
            fr.dot3(c, 3, WHITE, ak, 0.8)
        fr.text(W / 2, 980, "no master set of axes", 34, WHITE, a * clamp((t - wt("r10", "master")) / 0.4), "semi")
        return
    a = clamp((t - r11 + 0.1) / 0.5) * clamp((end - t) / 0.4)
    stars(fr, a, t)
    t2 = wt("r11", "it's about")
    fr.text(W / 2, 470, "The speed of Earth was never about Earth.", 60, WHITE, a, "light")
    fr.text(W / 2, 580, "It's about where you choose to stand.", 60, GOLD, a * clamp((t - t2) / 0.5), "semi", glow=0.3)
    logo(fr, W / 2, 760, 40, a * clamp((t - t2 - 1.0) / 0.5), t, ring=False)


# ====================================================================== RECAP + END
def _coil_icon(fr, x, y, r, a, t):
    th = np.linspace(0, 6 * math.pi, 200)
    xs = x - r * 1.3 + th / (6 * math.pi) * r * 2.6
    fr.poly2(xs, y + r * 0.45 * np.sin(th + t * 2), CYAN, 2.2, a, 0.8)
    fr.disc2(xs[-1], y + r * 0.45 * math.sin(6 * math.pi + t * 2), 5, CYAN, a, 1)


def _still_icon(fr, x, y, r, a, t):
    fr.text(x, y, "=", 70, GOLD, a, "light", glow=0.3)


def sc_recap(fr, t):
    e1, e2, e3, e4, e5, e6, e7, e8, e9 = (S[k] for k in ("e1", "e2", "e3", "e4", "e5", "e6", "e7", "e8", "e9"))
    end = NX("e9")
    if t < e7 - 0.1:
        a = clamp((t - e1 + 0.1) / 0.4) * clamp((e7 - 0.1 - t) / 0.4)
        fr.cam = Cam(dist=14, az=-60 + (t - e1) * 0.8, el=20)
        stars(fr, a, t)
        items = [(spin_icon, "spin", "1,670 km/h", e2), (orbit_icon, "orbit + tilt", "107,000 km/h", e3),
                 (wobble_icon, "wobble", "26,000 years", e4), (_coil_icon, "galaxy", "a stretched coil", e5),
                 (_still_icon, "smooth", "feels like still", e6)]
        for k, (fn, lab, val, ts) in enumerate(items):
            x = 300 + k * 330
            seen = t > ts - 0.2
            on = seen and (k == 4 or t < items[k + 1][3] - 0.2)
            ak = a * (0.3 + 0.7 * clamp((t - ts + 0.2) / 0.4)) if t > e1 + 0.5 else a * 0.3 * clamp((t - e1) / 0.5)
            fn(fr, x, 520, 54, ak, t)
            fr.text(x, 640, lab, 26, WHITE if on else GREY, ak, "semi")
            if seen:
                fr.text(x, 685, val, 24, GOLD, a * clamp((t - ts) / 0.4), "med")
            fr.disc2(860 + k * 50, 980, 6, GOLD if seen else DIM, a, 0.8 if seen else 0)
        return
    if t < e9 - 0.1:
        a = clamp((t - e7 + 0.1) / 0.4) * clamp((e9 - 0.1 - t) / 0.4)
        fr.cam = cam_keys(t, [(e7 - 0.2, dict(dist=11, az=-60, el=16, shift=(0, 80), target=(0, 0, 0.2))),
                              (e9, dict(dist=8.5, az=-75, el=12))], drift=0.3)
        stars(fr, a, t)
        cam_dir = unit(fr.cam.pos)
        sun_dir = -cam_dir + np.array([0.35, 0, 0.1])
        M = earth_matrix(spin_ang(t) * 0.3, TILT, 180)
        if t > e8:
            ac = a * clamp((t - e8) / 0.8)
            th = np.linspace(0, 1, 300)
            P = np.column_stack([-th * 30, 0.6 * np.sin(th * 40), 0.25 * np.cos(th * 40)]) + np.array([-2.4, 0, 0])
            fr.poly3(P, CYAN, 2, ac * 0.5, 0.6)
            fr.text(1480, 860, "4.5 billion years", 34, CYAN, ac, "bold")
            fr.text(1480, 905, "and the path has never repeated", 22, WHITE, ac)
        globe(fr, (0, 0, 0), 2.2, M, a=a, grid_a=0.28, sun_dir=sun_dir)
        you = M @ latlon(20, 80) * 2.2
        if (you @ cam_dir) < 0:
            you = M @ latlon(20, 260) * 2.2
        ty = wt("e7", "lie perfectly")
        ay = a * clamp((t - ty) / 0.4)
        fr.dot3(you, 7, GOLD, ay, 1.3)
        x, y = fr.cam.p2(you)
        for k in range(3):
            fr.text(x + 18 + k * 18, y - 20 - k * 18, "z", 18 + k * 5, LILAC, ay * clamp((t - ty - 0.4 - 0.3 * k) / 0.3), "semi")
        tf_ = wt("e8", "faster")
        fr.text(W / 2, 960, "fastest around the Sun at midnight", 26, GOLD, a * clamp((t - tf_) / 0.4) * clamp((e8 + 5 - t) / 0.5))
        return
    a = clamp((t - e9 + 0.1) / 0.5) * clamp((end + 2.0 - t) / 1.0)
    fr.cam = Cam(dist=14, az=-60 + (t - e9), el=20)
    stars(fr, a, t)
    logo(fr, W / 2, 430, 120, a, t)
    fr.text(W / 2, 640, "FRAME ZERO", 64, WHITE, a * clamp((t - e9 - 0.4) / 0.5), "bold")
    fr.text(W / 2, 700, "physics, from where you stand", 24, GREY, a * clamp((t - e9 - 0.8) / 0.5))
    fr.text(W / 2, 860, "Thanks for watching", 30, GOLD, a * clamp((t - wt("e9", "thanks")) / 0.5), "semi")


SCENES = [("c1", sc_path), ("w1", sc_wobble), ("g1", sc_galaxy), ("v1", sc_vectors), ("r1", sc_twist), ("e1", sc_recap)]
