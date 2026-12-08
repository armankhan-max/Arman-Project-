"""Scenes: hook, axes, spin."""
import math

import numpy as np

from engine import *  # noqa
from engine import points2, shake
from parts import *  # noqa
from tl import S, E, NX, wt

_rng = np.random.default_rng(9)
DUST = np.column_stack([_rng.uniform(-30, 520, 1400), _rng.uniform(-7, 7, 1400), _rng.uniform(-5, 5, 1400)])


def dust(fr, a=1.0, color=(170, 185, 220)):
    x, y, z = fr.cam.project(DUST)
    ok = (z > 0.3) & (x > -20) & (x < W + 20) & (y > -20) & (y < H + 20)
    if not ok.any():
        return
    zz = z[ok]
    near = zz < 14
    points2(fr, x[ok][near], y[ok][near], color, 2.6, a * 0.8)
    points2(fr, x[ok][~near], y[ok][~near], color, 1.6, a * 0.5)


def spin_icon(fr, x, y, r, a, t):
    X, Y = arc_pts(x, y, r, 0.3, 2 * math.pi - 0.3, 60, ry=r * 0.45)
    fr.poly2(X, Y, CYAN, 2.4, a, 0.8)
    fr.arrow2(X[-4], Y[-4], X[-1], Y[-1], CYAN, 2.4, a, 12, 0.8)
    earth_icon(fr, x, y - 2, r * 0.42, a, t)


def orbit_icon(fr, x, y, r, a, t):
    X, Y = arc_pts(x, y, r, 0, 2 * math.pi, 80, ry=r * 0.5)
    fr.poly2(X, Y, GOLD, 1.6, a * 0.6, 0.3)
    sun_icon(fr, x, y, r * 0.22, a, t, rays=False)
    th = t * 0.9
    fr.disc2(x + r * math.cos(th), y + r * 0.5 * math.sin(th), 6, CYAN, a, 1)


def wobble_icon(fr, x, y, r, a, t):
    th = t * 1.2
    tx, ty = x + r * 0.45 * math.cos(th), y - r * 0.9 + r * 0.18 * math.sin(th)
    X, Y = arc_pts(x, y - r * 0.9, r * 0.45, 0, 2 * math.pi, 60, ry=r * 0.18)
    fr.poly2(X, Y, MAG, 1.4, a * 0.5, 0.2, dash=(5, 5))
    fr.line2(x, y + r * 0.5, tx, ty, MAG, 2.6, a, 0.8)
    fr.line2(x - r * 0.45, y + r * 0.5, x + r * 0.45, y + r * 0.5, GREY, 1.5, a * 0.5, 0)
    fr.disc2(tx, ty, 5, MAG, a, 1)


def sc_hook(fr, t):
    h2, h3, h4, h5, h6, h7, h8, h9 = (S[k] for k in ("h2", "h3", "h4", "h5", "h6", "h7", "h8", "h9"))
    end = NX("h9")
    # ---------------- part 1: you, moving (0 .. h5)
    if t < h5 + 0.5:
        a1 = clamp((h5 + 0.4 - t) / 0.5)
        tm = max(0.0, t - (wt("h2", "million") - 0.6))
        x = 2.0 * tm ** 1.5 if tm > 0 else 0.0
        el = 18 + 6 * smooth((t - h3) / 4)
        dist = lerp(9, 14, smooth((t - h2) / 5))
        fr.cam = Cam(target=(x, 0, 0), dist=dist, az=-75 + 10 * smooth(t / 12), el=el, fov=38,
                     shift=(0, -60 * smooth((t - h3 + 0.3) / 1.0)))
        stars(fr, a1, t)
        dust(fr, a1)
        # trail
        if x > 0:
            xs = np.linspace(max(-30, x - 40), x, 60)
            P = np.column_stack([xs, 0.25 * np.sin(xs * 0.4) * 0, np.zeros_like(xs)])
            fr.poly3(P, GOLD, 2.2, a1 * 0.6, 0.6)
        pulse = 1 + 0.15 * math.sin(t * 3)
        fr.dot3((x, 0, 0), 8 * pulse, GOLD, a1 * clamp(t / 0.6), 1.2)
        fr.text3((x, 0, 0), "you", 24, WHITE, a1 * clamp((t - 0.5) / 0.5), dy=36)
        tc = wt("h2", "million") - 0.3
        if t > tc:
            cx, cy = fr.cam.p2((x, 0, 0))
            big_number(fr, cx, cy + 120, 1_300_000, "km/h", t, tc, dur=1.6, size=64, a=a1)
        # four motions
        if h3 - 0.2 < t < h5 + 0.5:
            a3 = clamp((h4 + 1.2 - t) / 0.5) if t < h5 else 0
            a3 = a3 * a1
            for i, (word, lab, fn) in enumerate((("spinning", "spinning", spin_icon), ("circling", "circling", orbit_icon),
                                                 ("wobbling", "wobbling", wobble_icon),
                                                 ("falling", "falling through the galaxy", galaxy_icon))):
                ta = wt("h3", word) - 0.15
                if t < ta:
                    continue
                aa = a3 * clamp((t - ta) / 0.4)
                xx = 420 + i * 360
                yy = 800 + (1 - ease_out((t - ta) / 0.5)) * 14
                if fn is galaxy_icon:
                    fn(fr, xx, yy, 46, aa, t)
                else:
                    fn(fr, xx, yy, 46, aa, t)
                fr.text(xx, yy + 82, lab, 22, WHITE, aa * 0.9)
        if h4 - 0.2 < t < h5 + 0.5:
            ag = clamp((t - h4 - 0.6) / 0.5) * a1
            gauge(fr, 1460, 760, 110, 0.0, "0", "what you feel", MAG, ag)
    # ---------------- part 2: the familiar picture (h5 .. h7)
    if h5 - 0.2 < t < h7 + 0.4:
        a2 = clamp((t - h5 + 0.1) / 0.6) * clamp((h7 + 0.3 - t) / 0.5)
        fr.cam = cam_keys(t, [(h5 - 0.5, dict(target=(0, 0, 0), dist=19, az=-70, el=32, fov=36, shift=(0, 40))),
                              (h7, dict(dist=15.5, az=-40, el=24))])
        stars(fr, a2, t)
        fr.dot3((0, 0, 0), 22, GOLD, a2, 1.3, halo=2.2)
        fr.circle3((0, 0, 0), (0, 0, 1), 4.6, GOLD, 1.4, a2 * 0.45, 0.3)
        th = (t - h5) * 0.35 + 0.8
        ep = np.array([4.6 * math.cos(th), 4.6 * math.sin(th), 0])
        globe(fr, ep, 0.8, earth_matrix(t * 1.6, 23.4, 0), a=a2, grid_a=0.3, sun_dir=-ep, lw=1.3)
        fr.text3(ep, "Earth", 20, CYAN, a2 * 0.8, dy=-(0.8 * fr.cam.scale_at(ep) + 22))
        if t > h6 - 0.2:
            a6 = a2 * clamp((t - h6 + 0.1) / 0.4)
            ta = wt("h6", "seeing") - 0.1
            fr.text(W / 2 - 220, 920, "knowing it", 34, WHITE, a6, "med")
            fr.text(W / 2 + 220, 920, "seeing it", 34, GOLD, a6 * clamp((t - ta) / 0.4), "semi", glow=0.3)
            fr.line2(W / 2 + 140, 950, W / 2 + 140 + 160 * ease_out((t - ta) / 0.6), 950, GOLD, 2, a6, 0.6)
    # ---------------- part 3: questions (h7 .. h8)
    if h7 - 0.2 < t < h8 + 0.4:
        a3 = clamp((t - h7) / 0.5) * clamp((h8 + 0.3 - t) / 0.4)
        fr.cam = Cam(dist=14, az=-60 + (t - h7) * 2, el=20)
        stars(fr, a3, t)
        qs = (("Which way?", "which"), ("How fast?", "how fast"), ("Why no dizziness?", "dizzy"))
        for i, (q, w) in enumerate(qs):
            ta = wt("h7", w) - 0.2
            aa = a3 * clamp((t - ta) / 0.4)
            x = 520 + i * 440
            y = 560 + (1 - ease_out((t - ta) / 0.5)) * 14
            if i == 0:
                fr.arrow2(x - 40, y - 70, x + 40, y - 130, CYAN, 2.6, aa, 14, 0.8)
            elif i == 1:
                gauge(fr, x, y - 70, 52, 0.85 * ease_out((t - ta) / 1.2), "", "", GOLD, aa)
            else:
                th = np.linspace(0, 4 * math.pi, 120)
                rr = 4 + th * 4
                fr.poly2(x + rr * np.cos(th + t * 3), y - 100 + rr * np.sin(th + t * 3) * 0.9, MAG, 2, aa, 0.7)
            fr.text(x, y, q, 34, WHITE, aa, "semi")
    # ---------------- part 4: three straight lines (h8 .. h9)
    if h8 - 0.2 < t < h9 + 0.4:
        a4 = clamp((t - h8) / 0.5) * clamp((h9 + 0.3 - t) / 0.4)
        fr.cam = Cam(dist=13, az=-55 + (t - h8) * 3.5, el=22, shift=(0, 50))
        stars(fr, a4, t)
        ta = wt("h8", "three straight") - 0.4
        p = [prog(t, ta + k * 0.35, ta + k * 0.35 + 0.8) for k in range(3)]
        axes3(fr, L=3.6, p=p, colors=(CYAN, GOLD, MAG), a=a4, ticks=False)
        ta2 = wt("h8", "one piece")
        if t > ta2:
            M = earth_matrix(t * 0.8, 0, 0)
            globe(fr, (0, 0, 0), 1.4 * back_out((t - ta2) / 0.8), M, a=a4 * clamp((t - ta2) / 0.4), grid_a=0.3)
    # ---------------- part 5: the question (h9 ..)
    if t > h9 - 0.2:
        a5 = clamp((t - h9) / 0.5) * clamp((end - 0.2 - t) / 0.4)
        fr.cam = Cam(dist=14, az=-40, el=20)
        stars(fr, a5, t)
        tq = wt("h9", "how fast")
        aq = a5 * clamp((t - tq) / 0.4)
        fr.text(W / 2, 500, "How fast is Earth moving?", 64, WHITE, aq, "light")
        tn = wt("h9", "doesn't")
        an = a5 * clamp((t - tn) / 0.4)
        fr.text(W / 2, 600, "there's no single answer", 30, MAG, an, "med", glow=0.4)
        fr.line2(W / 2 - 180, 640, W / 2 - 180 + 360 * ease_out((t - tn) / 0.8), 640, MAG, 2, an * 0.8, 0.5)


# ====================================================================== AXES
P_PT = np.array([3.0, 2.0, 2.0])


def path_pt(u):
    return np.array([3.0 * math.cos(u * 0.9), 2.0 + 1.2 * math.sin(u * 1.4), 2.0 + 0.6 * math.sin(u * 0.7)])


def sc_axes(fr, t):
    a1, a2, a3, a4, a5, a6, a7 = (S[k] for k in ("a1", "a2", "a3", "a4", "a5", "a6", "a7"))
    end = NX("a7")
    fr.cam = cam_keys(t, [(a1 - 0.5, dict(dist=17.5, az=-35, el=18, fov=36, shift=(0, 95))),
                          (a5, dict(az=-50, el=24, dist=18)),
                          (a7, dict(az=-62, el=22, dist=17)),
                          (end, dict(az=-70, el=18, dist=14.5))])
    stars(fr, 1, t)
    tx = wt("a2", "draw") + 0.2
    ty = wt("a3", "draw") + 0.2
    tz = wt("a4", "one more")
    p = (prog(t, tx, tx + 1.6), prog(t, ty, ty + 1.6), prog(t, tz, tz + 1.4))
    fr.dot3((0, 0, 0), 5, WHITE, clamp((t - a1) / 0.5), 1)
    gp = prog(t, a5, a5 + 2.0)
    fade_obj = clamp((wt("a7", "earth") + 1.0 - t) / 0.6)
    if gp > 0:
        grid_plane(fr, L=4, a=0.16 * fade_obj + 0.06, p=gp)
    axes3(fr, L=4.0, p=p, colors=(CYAN, GOLD, MAG), a=1.0, lab_size=40)
    # a point and its three numbers
    tp = wt("a5", "any position")
    if t > tp and t < end:
        ap = clamp((t - tp) / 0.4) * fade_obj
        u = max(0.0, t - (wt("a6", "changing") - 0.2))
        P = P_PT if u == 0 else path_pt(u * 0.9)
        if u > 0:
            # trail of motion
            us = np.linspace(max(0, u * 0.9 - 6), u * 0.9, 80)
            trail = np.array([path_pt(k) for k in us])
            fr.poly3(trail, GOLD, 2.2, ap * 0.7, 0.6)
        foot = np.array([P[0], P[1], 0])
        fr.poly3([P, foot], WHITE, 1.4, ap * 0.6, 0, dash=(6, 6))
        fr.poly3([foot, (P[0], 0, 0)], CYAN, 1.4, ap * 0.6, 0, dash=(6, 6))
        fr.poly3([foot, (0, P[1], 0)], GOLD, 1.4, ap * 0.6, 0, dash=(6, 6))
        fr.dot3(P, 8, GOLD, ap, 1.2)
        tn = wt("a5", "three numbers") - 0.2
        an = ap * clamp((t - tn) / 0.4)
        lab = f"({P[0]:.1f}, {P[1]:.1f}, {P[2]:.1f})"
        x, y = fr.cam.p2(P)
        fr.rich(x, y - 42, [("(", WHITE, "mathr"), (f"{P[0]:.1f}", CYAN, "mathr"), (", ", WHITE, "mathr"),
                            (f"{P[1]:.1f}", GOLD, "mathr"), (", ", WHITE, "mathr"), (f"{P[2]:.1f}", MAG, "mathr"),
                            (")", WHITE, "mathr")], size=32, a=an)
        _ = lab
        if u > 0:
            fr.text(x, y + 40, "motion", 22, GOLD, ap * clamp(u / 0.6) * 0.9)
    # the Earth arrives
    te = wt("a7", "earth") - 0.2
    if t > te:
        s = back_out((t - te) / 0.9)
        globe(fr, (0, 0, 0), 2.1 * s, earth_matrix((t - te) * 0.5, 0, 0), a=clamp((t - te) / 0.3), grid_a=0.32)


# ====================================================================== SPIN
R_E = 2.2
SPIN_W = 2 * math.pi / 14.0      # one visual "day" = 14 s


def spin_ang(t):
    return SPIN_W * t


def sc_spin(fr, t):
    s1, s2, s3, s4, s5 = (S[k] for k in ("s1", "s2", "s3", "s4", "s5"))
    s9, s10, s13 = S["s9"], S["s10"], S["s13"]
    end = NX("s16")
    if t < s5 + 0.3:
        _spin_globe(fr, t)
    elif t < s9 - 0.1:
        _spin_helix(fr, t)
    elif t < s10 - 0.1:
        _spin_sunrise(fr, t)
    elif t < s13 - 0.1:
        _spin_speed(fr, t)
    else:
        _spin_latitude(fr, t, end)


def _you_pos(t, lat=0.0, lon=10.0, R=R_E, center=(0, 0, 0)):
    M = earth_matrix(spin_ang(t), 0, 0)
    return np.asarray(center) + R * (M @ latlon(lat, lon)), M


def _spin_globe(fr, t):
    s1, s2, s3, s4, s5 = (S[k] for k in ("s1", "s2", "s3", "s4", "s5"))
    a = clamp((s5 + 0.3 - t) / 0.4)
    yp, M = _you_pos(t)
    fr.cam = cam_keys(t, [(s1 - 0.5, dict(dist=14, az=-70, el=20, fov=36, shift=(0, 70), target=(0, 0, 0.5))),
                          (s3, dict(dist=12, az=-62, el=24)),
                          (s4 + 1, dict(dist=11, az=-40, el=28)),
                          (s5 + 0.3, dict(dist=12.5, az=-55, el=32))])
    stars(fr, a, t)
    ta = wt("s2", "invisible line")
    pa = prog(t, ta, ta + 1.2)
    axes3(fr, L=4.0, p=(1, 1, 1), colors=(CYAN, GOLD, MAG), a=a * 0.55, ticks=False, label_a=1)
    if pa > 0:
        fr.poly3([(0, 0, -3.6), (0, 0, -3.6 + 7.2 * pa)], MAG, 3.2, a * pa, 1.0)
    globe(fr, (0, 0, 0), R_E, M, a=a, grid_a=0.32)
    if pa > 0:
        fr.text3((0, 0, R_E + 0.35), "N", 26, MAG, a * pa, "semi", dx=26)
        fr.text3((0, 0, -R_E - 0.35), "S", 26, MAG, a * pa, "semi", dx=26)
        # rotation arrow above the pole
        th0 = spin_ang(t)
        P = circle_pts((0, 0, R_E + 0.9), (0, 0, 1), 0.7, 60, start_vec=(math.cos(th0), math.sin(th0), 0),
                       a0=0, a1=4.6)
        fr.poly3(P, WHITE, 2.2, a * pa * 0.9, 0.5)
        fr.arrow3(P[-6], P[-1], WHITE, 2.2, a * pa * 0.9, 14)
        tz = wt("s2", "zed axis")
        fr.text3((0, 0, 3.9), "spin axis = z", 22, MAG, a * clamp((t - tz) / 0.4), dx=110)
    # you
    if t > s3 + 0.6:
        ay = a * clamp((t - s3 - 0.6) / 0.4)
        # trail of the circle traced
        t_tr = wt("s4", "carried")
        if t > t_tr:
            span = min(2 * math.pi, (t - t_tr) * SPIN_W)
            th = np.linspace(spin_ang(t) - span, spin_ang(t), 120) + math.radians(10)
            P = np.column_stack([R_E * 1.003 * np.cos(th), R_E * 1.003 * np.sin(th), np.zeros_like(th)])
            fr.poly3(P, GOLD, 3, ay * 0.85, 0.9)
        fr.dot3(yp, 8, GOLD, ay, 1.3)
        fr.text3(yp, "you", 22, GOLD, ay, "semi", dy=-30)
        if t > wt("s4", "once every"):
            fr.text3((0, 0, -R_E - 0.9), "one lap = one day", 24, WHITE, ay * clamp((t - wt("s4", "once every")) / 0.4))


def _helix_pts(u0, u1, R=1.6, k=0.55, n=300):
    u = np.linspace(u0, u1, n)
    return np.column_stack([-5.5 + k * u, R * np.cos(u), R * np.sin(u)])


def _spin_helix(fr, t):
    s5, s6, s7, s8, s9 = (S[k] for k in ("s5", "s6", "s7", "s8", "s9"))
    a = clamp((t - s5) / 0.4) * clamp((s9 - 0.1 - t) / 0.4)
    # camera: oblique -> side (sine) -> top (cosine) -> oblique with shadows
    side = dict(target=(0, 0, 0), dist=60, az=-90, el=0.5, fov=13.5, shift=(0, 40))
    top = dict(target=(0, 0, 0), dist=60, az=-90, el=89.5, fov=13.5, shift=(0, 40))
    obl = dict(target=(0, 0, 0), dist=19, az=-58, el=24, fov=40, shift=(0, 40))
    ts0 = wt("s5", "stretch")
    near = dict(obl, target=(-5.5, 0, 0), dist=8.5, az=-50, el=22)
    fr.cam = cam_keys(t, [(s5, near), (ts0 + 0.3, near), (s6 - 0.3, obl), (s6 + 1.4, side), (s7 - 0.2, side), (s7 + 1.4, top),
                          (s8 + 0.2, top), (s8 + 2.2, dict(obl, az=-50, el=26, dist=20))], drift=0.0)
    stars(fr, a * 0.6, t)
    ts = wt("s5", "stretch")
    grow = prog(t, ts, ts + 3.0, ease_out)
    u_end = 2 * math.pi * 3.2 * grow + 0.0001
    # circle (start)
    th = np.linspace(0, 2 * math.pi, 100)
    circ = np.column_stack([np.full(100, -5.5), 1.6 * np.cos(th), 1.6 * np.sin(th)])
    fr.poly3(circ, GOLD, 1.6, a * 0.5, 0.3, dash=(6, 6))
    # time axis + y/z axes at the circle
    fr.arrow3((-5.5, 0, 0), (-5.5 + 12.2 * prog(t, ts - 0.4, ts + 1.0), 0, 0), WHITE, 2, a, 14)
    fr.text3((6.9, 0, 0), "time", 24, WHITE, a * prog(t, ts + 0.6, ts + 1.2), dy=26)
    fr.line3((-5.5, -2.2, 0), (-5.5, 2.2, 0), GOLD, 1.6, a * 0.6, 0.2)
    fr.line3((-5.5, 0, -2.2), (-5.5, 0, 2.2), MAG, 1.6, a * 0.6, 0.2)
    H_ = _helix_pts(0, u_end)
    fr.poly3(H_, GOLD, 3, a, 1.0)
    fr.dot3(H_[-1], 8, GOLD, a, 1.3)
    # shadows (after s8)
    tsh = S["s8"] + 1.0
    if t > tsh:
        ash = a * prog(t, tsh, tsh + 1.2)
        Hs = _helix_pts(0, 2 * math.pi * 3.2)
        side_ = Hs.copy(); side_[:, 1] = 2.6
        floor = Hs.copy(); floor[:, 2] = -2.6
        fr.poly3(side_, MAG, 2.2, ash, 0.8)
        fr.poly3(floor, CYAN, 2.2, ash, 0.8)
        fr.poly3([(-5.5, 2.6, -2.2), (6.2, 2.6, -2.2)], GREY, 1, ash * 0.4, 0)
        fr.poly3([(-5.5, -2.2, -2.6), (6.2, -2.2, -2.6)], GREY, 1, ash * 0.4, 0)
    # labels for the side view / top view
    a6 = a * clamp((t - (s6 + 1.0)) / 0.4) * clamp((s7 + 0.3 - t) / 0.3)
    if a6 > 0:
        fr.text(W / 2, 820, "height  =  sine wave", 30, MAG, a6, "med", glow=0.3)
        X, Y = fr.cam.project(H_)[:2]
        fr.poly2(X, Y, MAG, 3, a6, 1.0)
    a7 = a * clamp((t - (s7 + 1.1)) / 0.4) * clamp((S["s8"] + 1.4 - t) / 0.4)
    if a7 > 0:
        fr.text(W / 2, 820, "seen from above  =  cosine wave", 30, CYAN, a7, "med", glow=0.3)
        X, Y = fr.cam.project(H_)[:2]
        fr.poly2(X, Y, CYAN, 3, a7, 1.0)
        # ghost of the sine shifted by a quarter turn
        Hg = H_.copy()
        Hg[:, 1] = 1.6 * np.sin(np.linspace(0, u_end, len(Hg)))
        Xg, Yg = fr.cam.project(Hg)[:2]
        fr.poly2(Xg, Yg, MAG, 1.6, a7 * 0.55, 0, dash=(7, 7))
        tq = wt("s7", "quarter")
        aq = a7 * clamp((t - tq) / 0.4)
        x0, y0 = fr.cam.p2((-5.5 + 0.55 * math.pi * 0.5 * 0, 0, 0))
        x1, _ = fr.cam.p2((-5.5 + 0.55 * math.pi / 2, 0, 0))
        fr.text((x0 + x1) / 2, 240, "¼ turn", 24, WHITE, aq)
        fr.arrow2(x0, 270, x1, 270, WHITE, 1.8, aq, 10)
    # formulas
    a8 = a * clamp((t - wt("s8", "sine")) / 0.4)
    if a8 > 0:
        af = a8 * clamp((t - S["s8"] - 1.4) / 0.4)
        fr.rich(1500, 840, [("y", CYAN, "math"), (" = ", WHITE, "mathr"), ("R", WHITE, "math"), (" cos ", WHITE, "mathr"),
                            ("ω", WHITE, "greek"), ("t", WHITE, "math")], 40, af)
        fr.rich(1500, 900, [("z", MAG, "math"), (" = ", WHITE, "mathr"), ("R", WHITE, "math"), (" sin ", WHITE, "mathr"),
                            ("ω", WHITE, "greek"), ("t", WHITE, "math")], 40, af)


def _spin_sunrise(fr, t):
    s9 = S["s9"]
    end = S["s10"] - 0.1
    a = clamp((t - s9 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=14, az=-60, el=20)
    stars(fr, a * 0.5, t)
    g = Graph(260, 330, 1400, 460, (0, 4 * math.pi), (-1.25, 1.25))
    g.axes(fr, a, prog(t, s9, s9 + 0.8), "time", "your height above the horizon", y0=0)
    xs = np.linspace(0, 4 * math.pi, 400)
    ys = np.sin(xs)
    p = prog(t, s9 + 0.3, s9 + 3.5, smooth)
    P = g.curve(fr, xs, ys, GOLD, 3, a, 1.0, p)
    # day / night labels
    fr.text(g.X(math.pi / 2), g.Y(1.15), "day", 24, GOLD, a * clamp((p - 0.15) * 5))
    fr.text(g.X(3 * math.pi / 2), g.Y(-1.15), "night", 24, LILAC, a * clamp((p - 0.4) * 5))
    for k, (u, lab) in enumerate(((0.0, "sunrise"), (math.pi, "sunset"), (2 * math.pi, "sunrise"), (3 * math.pi, "sunset"))):
        if p * 4 * math.pi >= u - 0.01:
            aa = a * clamp((p * 4 * math.pi - u) / 0.6 + 0.3)
            x, y = float(g.X(u)), float(g.Y(0))
            sun_icon(fr, x, y, 10, aa, t, rays=True)
            fr.text(x, y + 46, lab, 20, WHITE, aa * 0.8)
    if len(P):
        fr.disc2(P[-1, 0], P[-1, 1], 7, GOLD, a, 1.2)


def _spin_speed(fr, t):
    s10, s11, s12 = S["s10"], S["s11"], S["s12"]
    end = S["s13"] - 0.1
    a = clamp((t - s10 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = cam_keys(t, [(s10 - 0.3, dict(dist=10.5, az=-60, el=24, fov=36, shift=(-380, 60))),
                          (end, dict(dist=10, az=-45, el=20))])
    stars(fr, a, t)
    yp, M = _you_pos(t)
    globe(fr, (0, 0, 0), R_E, M, a=a, grid_a=0.3)
    th = np.linspace(0, 2 * math.pi, 200)
    eq = np.column_stack([R_E * 1.004 * np.cos(th), R_E * 1.004 * np.sin(th), np.zeros_like(th)])
    te = wt("s10", "equator")
    fr.poly3(eq, GOLD, 3, a * prog(t, te, te + 0.4), 0.9, prog(t, te, te + 1.6))
    fr.dot3(yp, 8, GOLD, a, 1.3)
    tk = wt("s10", "forty thousand")
    lab_a = a * clamp((t - tk) / 0.4)
    fr.text(1290, 330, "equator", 22, GREY, lab_a)
    big_number(fr, 1290, 380, 40_075, "km around", t, tk, dur=1.0, size=48, color=GOLD, a=a)
    tsp = wt("s11", "sixteen hundred")
    if t > tsp - 0.3:
        fr.text(1290, 480, "one day", 22, GREY, a * clamp((t - wt("s11", "one day")) / 0.4))
        big_number(fr, 1290, 540, 1670, "km/h", t, tsp - 0.3, dur=1.3, size=86, color=GOLD, a=a)
    if t > s12 - 0.3:
        items = [("passenger jet", 900, WHITE, wt("s12", "passenger") - 0.2, "~900 km/h"),
                 ("speed of sound", 1235, CYAN, wt("s12", "speed of sound") - 0.2, "1,235 km/h"),
                 ("you, at the equator", 1670, GOLD, wt("s12", "speed of sound") + 0.6, "1,670 km/h")]
        bars(fr, 900, 690, items, t, 1800, width=500, gap=62, a=a, label_w=260)


def _spin_latitude(fr, t, end):
    s13, s14, s15, s16 = (S[k] for k in ("s13", "s14", "s15", "s16"))
    a = clamp((t - s13 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    pole = dict(dist=9.0, az=-60, el=60, fov=36, shift=(-380, 110), target=(0, 0, R_E * 0.55))
    fr.cam = cam_keys(t, [(s13 - 0.3, dict(dist=10.5, az=-55, el=26, fov=36, shift=(-380, 60), target=(0, 0, 0))),
                          (s16 + 0.3, dict(dist=10.5, az=-40, el=30)),
                          (s16 + 2.6, pole)], drift=0.4)
    stars(fr, a, t)
    M = earth_matrix(spin_ang(t), 0, 0)
    globe(fr, (0, 0, 0), R_E, M, a=a, grid_a=0.28)
    lats = [(0.0, GOLD, "equator", 1670, s13 - 0.2, 10.0),
            (28.6, CYAN, "Delhi", 1470, wt("s15", "delhi") - 0.2, 77.2),
            (51.5, LILAC, "London", 1040, wt("s15", "london") - 0.2, -0.1),
            (89.0, MAG, "North Pole", 0, wt("s16", "north pole") - 0.2, 0.0)]
    tsm = wt("s14", "smaller")
    for lat, cl, name, v, ta, lon in lats:
        if t < ta and lat > 0 and t < tsm:
            continue
        al = a * clamp((t - min(ta, tsm + 0.5 + lat / 60)) / 0.5)
        r = R_E * math.cos(math.radians(lat))
        z = R_E * math.sin(math.radians(lat))
        if lat < 85:
            fr.circle3((0, 0, z), (0, 0, 1), r * 1.004, cl, 2.6, al * 0.9, 0.8)
        p = M @ latlon(lat, lon) * R_E
        if lat > 85:
            p = np.array([0, 0, R_E])
        fr.dot3(p, 7, cl, al * clamp((t - ta) / 0.4) if lat > 0 else al, 1.2)
    # graph speed vs latitude
    g = Graph(1060, 340, 620, 380, (0, 90), (0, 2150))
    tg = s14 + 0.5
    ag = a * clamp((t - tg) / 0.5)
    if ag > 0:
        g.axes(fr, ag, prog(t, tg, tg + 0.8), "latitude", "speed (km/h)")
        la = np.linspace(0, 90, 120)
        g.curve(fr, la, 1670 * np.cos(np.radians(la)), WHITE, 2.4, ag * 0.8, 0.5, prog(t, tg + 0.4, tg + 2.2))
        for k in (0, 30, 60, 90):
            fr.text(float(g.X(k)), float(g.Y(0)) + 24, f"{k}°", 18, GREY, ag)
        for lat, cl, name, v, ta, lon in lats:
            if t < ta:
                continue
            aa = ag * clamp((t - ta) / 0.4)
            x, y = float(g.X(lat)), float(g.Y(v))
            fr.disc2(x, y, 7, cl, aa, 1.2)
            txt = f"{name}: {v:,} km/h" if v else f"{name}: 0 km/h"
            fr.text(x + 14, y - 26, txt, 21, cl, aa, "semi", "left" if lat < 60 else "right" if lat > 80 else "left")
