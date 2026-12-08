"""Scenes: why we don't feel it, Foucault, subscribe, orbit, tilt."""
import math

import numpy as np

from engine import *  # noqa
from engine import points2, shake
from parts import *  # noqa
from tl import S, E, NX, wt
from scenes_a import R_E, SPIN_W, spin_ang

# ====================================================================== FEEL


def sc_feel(fr, t):
    f2, f3, f6, f7, f8, f11, f13 = (S[k] for k in ("f2", "f3", "f6", "f7", "f8", "f11", "f13"))
    end = NX("f13")
    if t < f3 - 0.1:
        _feel_intro(fr, t, f2, f3)
    elif t < f6 - 0.1:
        _feel_ship(fr, t)
    elif t < f8 - 0.1:
        _feel_graph(fr, t)
    elif t < f11 - 0.1:
        _feel_scales(fr, t)
    else:
        _feel_stop(fr, t, end)


def _feel_intro(fr, t, f2, f3):
    f1 = S["f1"]
    a = clamp((f3 - 0.1 - t) / 0.4)
    fr.cam = Cam(dist=12, az=-60 + (t - f1) * 1.5, el=22, shift=(-420, 70), target=(0, 0, 0.3))
    stars(fr, a, t)
    globe(fr, (0, 0, 0), R_E, earth_matrix(spin_ang(t), 0, 0), a=a * clamp((f2 + 0.6 - t) / 0.6 + 0.35), grid_a=0.3)
    ag = a * clamp((t - f1 - 0.6) / 0.5) * clamp((f2 + 0.3 - t) / 0.4)
    big_number(fr, 1330, 380, 1670, "km/h", t, f1 + 0.6, dur=1.0, size=70, a=ag)
    gauge(fr, 1330, 640, 120, 0.0, "0", "what you feel", MAG, ag)
    name_card(fr, "Galileo Galilei", "Italian scientist  ·  Dialogue, 1632", t, f2 + 0.2, f3 - 0.2, y=470, size=54)


SHIP_FOCUS = (-0.1, 0.8)


def _feel_ship(fr, t):
    f3, f4, f5 = S["f3"], S["f4"], S["f5"]
    end = S["f6"] - 0.1
    a = clamp((t - f3 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=14, az=-60, el=20)
    stars(fr, a * 0.5, t)
    # zoom in on the cabin during f4, back out for f5
    zin = prog(t, wt("f3", "cabin"), f4 + 0.2)
    zout = prog(t, f5 - 0.3, f5 + 1.2)
    if zout <= 0:
        s = lerp(150, 440, zin)
        fx, fy = lerpv((0.0, -0.3), SHIP_FOCUS, zin)
        T = T2(960 - fx * s, 600 - fy * s, s)
        ship(fr, T, a * clamp((t - f3) / 0.6), t, moving=True, sea_a=clamp(1 - zin * 1.6))
        if zin > 0.5:
            ai = a * clamp((zin - 0.5) * 3)
            show = (clamp((t - wt("f4", "butterflies") + 0.2) / 0.4), clamp((t - wt("f4", "water")) / 0.4),
                    clamp((t - wt("f4", "ball")) / 0.4))
            cabin_scene(fr, T, t, ai, show)
            if show[0] > 0:
                fr.text(*T(-1.1, 0.42), "butterflies", 18, LILAC, ai * show[0] * 0.8)
            if show[1] > 0:
                fr.text(*T(0.25, 0.36), "drips", 18, CYAN, ai * show[1] * 0.8)
            if show[2] > 0:
                fr.text(*T(1.05, 0.55), "a tossed ball", 18, GOLD, ai * show[2] * 0.8)
    else:
        ao = a * zout
        for k, (cx, lab, moving) in enumerate(((520, "tied up at the dock", False), (1400, "gliding at sea", True))):
            T = T2(cx, 620, 105)
            ship(fr, T, ao, t, moving=moving)
            cabin_scene(fr, T, t, ao, (1, 1, 1))
            fr.text(cx, 860, lab, 26, WHITE if not moving else CYAN, ao, "semi")
            if not moving:
                for px in (-3.9, -4.4):
                    poly_local(fr, T, [px, px], [-0.4, 2.2], GREY, 3, ao * 0.8, 0)
                poly_local(fr, T, [-4.8, -3.4], [-0.3, -0.3], GREY, 2, ao * 0.8, 0)
        tn = wt("f5", "nothing inside")
        an = a * clamp((t - tn) / 0.4)
        fr.text(960, 600, "=", 80, GOLD, an, "light", glow=0.3)
        fr.text(960, 940, "inside, you can't tell the difference", 26, GOLD, an, "med")


def _feel_graph(fr, t):
    f6, f7 = S["f6"], S["f7"]
    end = S["f8"] - 0.1
    a = clamp((t - f6 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=12, az=-60 + (t - f7) * 2, el=22, shift=(-470, 80))
    stars(fr, a * 0.6, t)
    a1 = a * clamp((f7 + 0.2 - t) / 0.4)
    if a1 > 0:
        tp, tb, tt_ = wt("f6", "push"), wt("f6", "brake"), wt("f6", "turn")
        T0, T1 = f6 - 0.2, f7
        g1 = Graph(260, 250, 1300, 250, (T0, T1), (0, 1.3))
        g2 = Graph(260, 620, 1300, 220, (T0, T1), (-1, 1))
        g1.axes(fr, a1, prog(t, f6, f6 + 0.6), "time", "speed")
        g2.axes(fr, a1, prog(t, f6, f6 + 0.6), "", "what you feel", y0=0)
        ts = np.linspace(T0, T1, 500)

        def step(x, t0_, h):
            u = np.clip((x - t0_ + 0.15) / 0.3, 0, 1)
            return h * u * u * (3 - 2 * u)
        sp = 0.5 + step(ts, tp, 0.4) + step(ts, tb, -0.3)
        feel = np.zeros_like(ts)
        for tk, sgn in ((tp, 1), (tb, -1), (tt_, 0.8)):
            feel += sgn * np.exp(-((ts - tk) / 0.12) ** 2)
        upto = np.clip((t - T0) / (T1 - T0), 0, 1)
        g1.curve(fr, ts, sp, CYAN, 3, a1, 0.9, upto)
        g2.curve(fr, ts, feel, MAG, 3, a1, 0.9, upto)
        fr.text(float(g1.X(T0 + 0.18 * (T1 - T0))), float(g1.Y(0.5)) - 30, "steady speed", 20, CYAN, a1 * clamp(upto * 8))
        fr.text(float(g2.X(T0 + 0.18 * (T1 - T0))), float(g2.Y(0)) - 26, "you feel nothing", 20, MAG, a1 * clamp(upto * 8))
        for tk, lab in ((tp, "a push"), (tb, "a brake"), (tt_, "a turn")):
            if t > tk:
                fr.text(float(g2.X(tk)), float(g2.Y(1)) - 16, lab, 22, WHITE, a1 * clamp((t - tk) / 0.3), "semi")
    a2 = a * clamp((t - f7) / 0.5)
    if a2 > 0:
        globe(fr, (0, 0, 0), R_E, earth_matrix(spin_ang(t), 0, 0), a=a2, grid_a=0.3)
        g = Graph(1080, 360, 640, 300, (0, 10), (23.9, 24.1))
        g.axes(fr, a2, prog(t, f7 + 0.3, f7 + 1.0), "centuries", "length of a day")
        xs = np.linspace(0, 10, 100)
        g.curve(fr, xs, 24.0 + 0.0000006 * xs, GOLD, 3, a2, 0.9, prog(t, f7 + 0.6, f7 + 3))
        fr.text(float(g.X(5)), float(g.Y(24.04)), "changes by about 2 thousandths", 22, GOLD, a2 * clamp((t - f7 - 2.5) / 0.4))
        fr.text(float(g.X(5)), float(g.Y(24.04)) + 30, "of a second per century", 22, GOLD, a2 * clamp((t - f7 - 2.5) / 0.4))


def _feel_scales(fr, t):
    f8, f9, f10 = S["f8"], S["f9"], S["f10"]
    end = S["f11"] - 0.1
    a = clamp((t - f8 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = cam_keys(t, [(f8 - 0.3, dict(dist=12, az=-90, el=8, shift=(-420, 80))), (end, dict(dist=10.5, az=-90, el=12))],
                      drift=0.3)
    stars(fr, a, t)
    M = earth_matrix(spin_ang(t), 0, 0)
    globe(fr, (0, 0, 0), R_E, M, a=a, grid_a=0.3)
    # you on the equator facing the camera's right limb
    p = np.array([R_E, 0, 0])
    ty = wt("f9", "equator") - 0.3
    ay = a * clamp((t - ty) / 0.4)
    fr.dot3(p, 8, GOLD, ay, 1.2)
    fr.arrow3(p, p * (1 - 0.9 / R_E), WHITE, 3, ay, 14)
    fr.text3(p * 0.62, "gravity", 20, WHITE, ay * 0.9, dy=-22)
    tf_ = wt("f9", "flings")
    af = a * clamp((t - tf_) / 0.4)
    fr.arrow3(p, p * (1 + 0.32 / R_E), MAG, 3, af, 14, prog_=ease_out((t - tf_) / 0.6))
    fr.text3(p * (1 + 0.5 / R_E), "spin flings you out", 20, MAG, af, dx=90)
    # scales
    for k, (lab, val, ta) in enumerate((("at the poles", "100.00 kg", ty), ("at the equator", "99.65 kg", wt("f9", "lighter")))):
        x = 1170 + k * 330
        aa = a * clamp((t - ta) / 0.4)
        fr.rect2(x - 110, 520, 220, 120, WHITE, 2, aa, 0.3, r=14, fill=(8, 10, 14), fill_a=1)
        fr.rect2(x - 80, 545, 160, 46, CYAN if k == 0 else MAG, 1.6, aa, 0.4, r=8)
        fr.text(x, 568, val, 26, CYAN if k == 0 else MAG, aa, "semi", glow=0.3)
        fr.text(x, 615, "scale reading", 16, GREY, aa)
        fr.text(x, 680, lab, 24, WHITE, aa)
    tl_ = wt("f9", "third")
    fr.text(1335, 420, "about 0.35% lighter", 34, GOLD, a * clamp((t - tl_) / 0.4), "semi", glow=0.3)
    tm = wt("f10", "sensitive")
    fr.text(1335, 760, "too small to feel, big enough to measure", 22, WHITE, a * clamp((t - tm) / 0.4) * 0.85)


_rng = np.random.default_rng(4)
_N = 160
_LAT = _rng.uniform(-55, 60, _N)
_LON = _rng.uniform(0, 360, _N)
_HGT = _rng.uniform(1.01, 1.08, _N)
_COL = _rng.integers(0, 3, _N)


def _feel_stop(fr, t, end):
    f11, f12, f13 = S["f11"], S["f12"], S["f13"]
    a = clamp((t - f11 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    t_stop = wt("f12", "halt") - 0.1
    t_go = f13 + 0.2
    dx, dy = shake(t, t_stop, 0.9, 14)
    fr.cam = cam_keys(t, [(f11 - 0.3, dict(dist=12, az=-90, el=22, shift=(0 + dx, 70 + dy), target=(0, 0, 0.3))),
                          (t_stop, dict(dist=11)), (t_stop + 4, dict(dist=15, az=-80)),
                          (f13, dict(dist=12, az=-70))], drift=0.2)
    if dx:
        fr.cam.shift = (dx, 70 + dy)
        fr.cam._setup()
    stars(fr, a, t)
    if t < t_stop:
        ang = spin_ang(t)
    elif t < t_go:
        ang = spin_ang(t_stop)
    else:
        ang = spin_ang(t_stop) + SPIN_W * (t - t_go) * smooth((t - t_go) / 1.5)
    M = earth_matrix(ang, 0, 0)
    globe(fr, (0, 0, 0), R_E, M, a=a, grid_a=0.3)
    # loose things: air, oceans, you
    if t < t_go:
        Ms = earth_matrix(min(spin_ang(t), spin_ang(t_stop)), 0, 0)
        loc = np.array([latlon(la, lo) * h for la, lo, h in zip(_LAT, _LON, _HGT)]) * R_E
        P = loc @ Ms.T
        if t > t_stop:
            omega = np.array([0, 0, SPIN_W])
            V = np.cross(omega, P) * 3.2
            P = P + V * (t - t_stop)
        cam = fr.cam
        front = (P @ (cam.pos / np.linalg.norm(cam.pos))) > -0.2 * R_E
        dist_c = np.linalg.norm(P, axis=1)
        vis = front | (dist_c > R_E * 1.15)
        al = a * clamp((t_go - t) / 0.5) * clamp((t - f11 - 0.3) / 0.6)
        for ci, cl in enumerate((CYAN, WHITE, BLUE)):
            m = vis & (_COL == ci)
            x, y, z = cam.project(P[m])
            points2(fr, x, y, cl, 3.0, al * 0.9, 0.6)
        if t > t_stop + 0.4:
            ak = a * clamp((t - t_stop - 0.4) / 0.4) * clamp((t_go - t) / 0.4)
            fr.text(W / 2, 880, "the ground stops  ·  everything else keeps going", 28, WHITE, ak, "med")
            fr.arrow2(1250, 520, 1520, 520, MAG, 3, ak, 16)
            fr.text(1385, 490, "1,600+ km/h east", 24, MAG, ak, "semi", glow=0.3)
    if t > f13:
        ag = a * clamp((t - wt("f13", "sign")) / 0.5)
        fr.rich(W / 2, 975, [("smooth", GOLD, "semi"), ("  ≠  ", WHITE, "light"), ("still", WHITE, "semi")], 52, ag, glow=0.3)


# ====================================================================== FOUCAULT
def pantheon(fr, cx, base_y, s, a, t, swing=True):
    T = T2(cx, base_y, s)
    # portico
    poly_local(fr, T, [-3.2, 3.2], [0, 0], LILAC, 2, a, 0.4)
    poly_local(fr, T, [-3.0, 3.0, 3.0, -3.0, -3.0], [0, 0, -0.25, -0.25, 0], LILAC, 1.8, a, 0.3)
    for k in range(7):
        x = -2.7 + k * 0.9
        poly_local(fr, T, [x, x], [-0.25, -2.0], LILAC, 1.6, a * 0.8, 0.2)
    poly_local(fr, T, [-3.1, 3.1, 0, -3.1], [-2.0, -2.0, -2.9, -2.0], LILAC, 2, a, 0.4)
    # drum + dome + lantern
    poly_local(fr, T, [-1.6, -1.6, 1.6, 1.6], [-2.9, -4.1, -4.1, -2.9], LILAC, 1.8, a, 0.3)
    X, Y = arc_pts(0, -4.1, 1.75, math.pi, 2 * math.pi, 60)
    poly_local(fr, T, X, Y, LILAC, 2.2, a, 0.5)
    poly_local(fr, T, [-0.25, -0.25, 0.25, 0.25], [-5.85, -6.4, -6.4, -5.85], LILAC, 1.6, a, 0.3)
    if swing:
        th = 0.22 * math.sin(t * 2 * math.pi / 8.2)
        px, py = 0, -5.7
        L = 5.4
        bx, by = px + L * math.sin(th), py + L * math.cos(th)
        poly_local(fr, T, [px, bx], [py, by], WHITE, 1.4, a, 0.3)
        fr.disc2(*T(bx, by), 0.13 * s, GOLD, a, 1.1)
    return T


def sc_foucault(fr, t):
    p1, p2, p3, p6 = S["p1"], S["p2"], S["p3"], S["p6"]
    end = NX("p6")
    if t < p2 - 0.1:
        a = clamp((p2 - 0.1 - t) / 0.4)
        fr.cam = Cam(dist=12, az=-60 + (t - p1) * 2, el=22, shift=(-200, 70), target=(0, 0, 0.3))
        stars(fr, a, t)
        globe(fr, (0, 0, 0), R_E, earth_matrix(spin_ang(t), 0, 0), a=a, grid_a=0.3)
        fr.text(1340, 540, "?", 200, MAG, a * clamp((t - p1 - 0.5) / 0.5), "light", glow=0.5)
    elif t < p3 - 0.1:
        a = clamp((t - p2 + 0.1) / 0.4) * clamp((p3 - 0.1 - t) / 0.4)
        fr.cam = Cam(dist=12, az=-60, el=20)
        stars(fr, a * 0.6, t)
        T = pantheon(fr, 640, 930, 100, a, t)
        tl_ = wt("p2", "sixty-seven")
        al = a * clamp((t - tl_) / 0.4)
        x0 = T(2.2, 0)[0]
        fr.arrow2(x0, T(0, -0.1)[1], x0, T(0, -5.7)[1], WHITE, 1.6, al, 10)
        fr.arrow2(x0, T(0, -5.7)[1], x0, T(0, -0.1)[1], WHITE, 1.6, al, 10)
        fr.text(x0 + 16, T(0, -2.9)[1], "67 m wire", 24, WHITE, al, "semi", "left")
        name_card(fr, "Léon Foucault", "Panthéon, Paris  ·  1851", t, wt("p2", "french") - 0.2, p3 - 0.2, y=460, size=54, x=1380)
        tb = wt("p2", "heavy ball")
        fr.text(1380, 600, "a 28 kg ball on a 67 m wire", 24, GOLD, a * clamp((t - tb) / 0.4), "med")
    elif t < p6 - 0.1:
        _foucault_pend(fr, t)
    else:
        a = clamp((t - p6 + 0.1) / 0.4) * clamp((end - t) / 0.4)
        lat, lon = 48.85, 2.35
        fr.cam = cam_keys(t, [(p6 - 0.3, dict(dist=12, az=-30, el=30, shift=(0, 80), target=(0, 0, 0.4))),
                              (end, dict(dist=8.5, az=-5, el=40))], drift=0.3)
        stars(fr, a, t)
        ang = spin_ang(t) * 0.4
        M = earth_matrix(ang, 0, 0)
        globe(fr, (0, 0, 0), R_E, M, a=a, grid_a=0.3)
        pp = M @ latlon(lat, lon) * R_E
        fr.dot3(pp, 7, GOLD, a, 1.3)
        fr.line3(pp, pp * 1.18, WHITE, 1.6, a, 0.3)
        fr.text3(pp, "Paris", 22, GOLD, a, "semi", dx=50, dy=-10)


def _foucault_pend(fr, t):
    p3, p4, p5, p6 = S["p3"], S["p4"], S["p5"], S["p6"]
    a = clamp((t - p3 + 0.1) / 0.4) * clamp((p6 - 0.1 - t) / 0.4)
    fr.cam = cam_keys(t, [(p3 - 0.3, dict(dist=12.5, az=-60, el=32, shift=(0, 60), target=(0, 0, 1.2))),
                          (p6, dict(dist=12, az=-75, el=38))], drift=0.4)
    stars(fr, a * 0.5, t)
    # precession angle of the swing (in the floor's frame) and floor rotation (space frame)
    t4a, t4b = p4 + 0.3, p5
    phi_end = math.radians(80)
    phi = phi_end * clamp((t - t4a) / (t4b - t4a))
    psi = 0.0
    if t > p5:
        psi = -phi_end * smooth((t - p5) / (p6 - p5)) * 1.0
    # in p5 we switch to the space frame: swing fixed at its final angle, floor (and marks) rotate back
    floor_rot = 0.0
    swing_ang = phi
    if t > p5:
        floor_rot = psi
        swing_ang = phi_end + psi
    Rf = rz(floor_rot)
    # floor rings
    for r, al in ((3.0, 0.9), (2.55, 0.6)):
        fr.circle3((0, 0, 0), (0, 0, 1), r, LILAC, 1.8, a * al, 0.4)
    for k in range(36):
        th = k * math.pi / 18
        d = Rf @ np.array([math.cos(th), math.sin(th), 0])
        fr.line3(d * 3.0, d * 3.15, LILAC, 1.3, a * 0.6, 0)
    # marks in the sand
    if t > t4a:
        n = int((min(t, t4b) - t4a) / 0.35)
        for k in range(n + 1):
            ph = phi_end * clamp(k * 0.35 / (t4b - t4a))
            for sg in (1, -1):
                d = Rf @ np.array([math.cos(ph) * sg, math.sin(ph) * sg, 0])
                fr.line3(d * 2.6, d * 2.95, GOLD, 2, a * 0.85, 0.6)
    # pendulum
    period = 3.2
    amp = 2.7
    sw = amp * math.sin(2 * math.pi * (t - p3) / period)
    dvec = np.array([math.cos(swing_ang), math.sin(swing_ang), 0])
    bob = dvec * sw + np.array([0, 0, 0.45])
    pivot = np.array([0, 0, 11.0])
    wire = np.array([lerpv(bob, pivot, k) for k in np.linspace(0, 1, 12)])
    fr.poly3(wire[:4], WHITE, 1.5, a * 0.8, 0.2)
    fr.poly3(wire[3:6], WHITE, 1.3, a * 0.35, 0)
    fr.line3(-dvec * amp, dvec * amp, WHITE, 1.2, a * 0.35, 0, dash=(6, 6))
    fr.dot3(bob, 12, GOLD, a, 1.2)
    fr.dot3((0, 0, 0), 3, WHITE, a * 0.6, 0.3)
    # labels
    a3 = a * clamp((t - p3 - 0.5) / 0.4) * clamp((p4 + 0.2 - t) / 0.4)
    fr.text(W / 2, 960, "the swing keeps one direction in space", 26, WHITE, a3)
    if p4 < t < p5 + 0.3:
        a4 = a * clamp((t - p4) / 0.4) * clamp((p5 + 0.3 - t) / 0.3)
        hours = 8 * clamp((t - t4a) / (t4b - t4a))
        fr.text(W / 2, 960, f"hour {hours:0.1f}  ·  the swing seems to turn", 26, GOLD, a4)
    if t > p5:
        a5 = a * clamp((t - p5 - 0.3) / 0.4)
        fr.text(W / 2 - 300, 960, "pendulum: fixed", 28, WHITE, a5, "semi")
        fr.text(W / 2 + 300, 960, "floor: turning", 28, LILAC, a5 * clamp((t - wt("p5", "floor was")) / 0.4), "semi", glow=0.3)
        P = circle_pts((0, 0, 0.02), (0, 0, 1), 3.45, 60, start_vec=(math.cos(floor_rot + 1), math.sin(floor_rot + 1), 0),
                       a0=0, a1=-1.4)
        fr.poly3(P, LILAC, 2.4, a5, 0.7)
        fr.arrow3(P[-5], P[-1], LILAC, 2.4, a5, 14)


# ====================================================================== SUBSCRIBE
def sc_sub(fr, t):
    s0 = S["sub"]
    end = NX("sub")
    a = clamp((t - s0 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=14, az=-60 + (t - s0) * 1.5, el=20)
    stars(fr, a, t)
    tb = wt("sub", "subscribing")
    wob = 0.35 * math.sin((t - tb) * 14) * math.exp(-max(0, t - tb) * 1.6) if t > tb else 0.0
    bell_icon(fr, 760, 540, 82, a, wob)
    if t > tb:
        k = max(0, t - tb)
        for j in range(3):
            r = 96 + j * 26
            ar = a * clamp(1 - k * 0.4) * (0.8 - j * 0.2)
            X, Y = arc_pts(760, 540, r, -0.5, 0.5, 20)
            fr.poly2(X, Y, GOLD, 2, ar, 0.6)
            X, Y = arc_pts(760, 540, r, math.pi - 0.5, math.pi + 0.5, 20)
            fr.poly2(X, Y, GOLD, 2, ar, 0.6)
    tp = wt("sub", "genuinely")
    pressed = t > tp
    sc = 1.0 - 0.08 * math.exp(-((t - tp) / 0.08) ** 2) if t > tp - 0.3 else 1.0
    pill(fr, 1160, 540, "Subscribed" if pressed else "Subscribe", GREY if pressed else MAG, a, sc * 1.4)
    fr.text(960, 720, "the strangest parts of physics, made simple", 26, GREY, a * clamp((t - s0 - 2) / 0.5))


# ====================================================================== ORBIT
A_ORB = 6.0


def orbit_pos(th, a_=A_ORB, e=0.0167, w=math.radians(100)):
    r = a_ * (1 - e * e) / (1 + e * math.cos(th - w))
    return np.array([r * math.cos(th), r * math.sin(th), 0.0])


def kepler_theta(M, e, w=0.0):
    Ea = M
    for _ in range(12):
        Ea = Ea - (Ea - e * math.sin(Ea) - M) / (1 - e * math.cos(Ea))
    nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(Ea / 2), math.sqrt(1 - e) * math.cos(Ea / 2))
    return nu + w


def orbit_curve(e=0.0167, a_=A_ORB, w=math.radians(100), n=240):
    th = np.linspace(0, 2 * math.pi, n)
    r = a_ * (1 - e * e) / (1 + e * np.cos(th - w))
    return np.column_stack([r * np.cos(th), r * np.sin(th), np.zeros(n)])


def sun3(fr, a, t, r=14):
    fr.dot3((0, 0, 0), r, GOLD, a, 1.4, halo=2.4)
    x, y = fr.cam.p2((0, 0, 0))
    sun_icon(fr, x, y, r * 1.05, a * 0.8, t, rays=True)


def sc_orbit(fr, t):
    o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11 = (S[k] for k in ("o1", "o2", "o3", "o4", "o5", "o6", "o7", "o8", "o9",
                                                                    "o10", "o11"))
    end = NX("o11")
    th = 1.2 + (t - o1) * 0.16
    if t > o10:
        e_k = 0.42
        Mn = (t - o10) * 0.55 + 2.6
        th_k = kepler_theta(Mn, e_k, math.radians(100))
    ep = orbit_pos(th)
    ep_k = None
    ecc_vis = 0.0167 + (0.42 - 0.0167) * prog(t, o8 + 0.6, o8 + 2.5) if t < o10 + 0.3 else 0.42
    if t > o10:
        ep_k = orbit_pos(th_k, e=0.42)
    E_now = ep if ep_k is None else ep_k
    close = dict(target=tuple(ep), dist=3.2, az=-70, el=24, fov=36, shift=(0, 60))
    wide = dict(target=(0, 0, 0), dist=24, az=-75, el=38, fov=36, shift=(0, 70))
    right = dict(wide, shift=(-330, 70), dist=24.5, az=-70, el=42)
    top = dict(target=(0, 0, 0), dist=33, az=-90, el=72, fov=36, shift=(-330, 90))
    fr.cam = cam_keys(t, [(o1 - 0.4, close), (o1 + 0.3, close), (o2 + 0.6, wide), (o4 - 0.3, wide), (o4 + 0.8, right),
                          (o8, right), (o8 + 1.5, top), (end, dict(top, az=-80, el=66))], drift=0.6)
    a = clamp((end - t) / 0.4)
    stars(fr, a, t)
    sun3(fr, a, t)
    # axes at the Sun
    tax = wt("o2", "origin")
    pa = prog(t, tax, tax + 1.4)
    if pa > 0:
        axes3(fr, L=7.6, p=(pa, pa, pa), colors=(CYAN, GOLD, MAG), a=a * 0.55 * clamp((o8 + 0.5 - t) / 0.5 + 0.3), ticks=False, Lz=4.0)
        fr.text3((0, 0, 0), "origin: centre of the Sun", 22, GOLD, a * clamp((t - tax - 0.5) / 0.4) * clamp((o3 + 2 - t) / 0.5),
                 dy=60)
    # orbit
    to = o1 + 1.6
    if t > to:
        oc = orbit_curve(0.0167)
        fr.poly3(oc, GOLD, 2.2 if t < o3 else 2.8, a * (0.55 if t < o3 else 0.85), 0.6, prog(t, to, to + 2.4))
        if t > o3:
            fr.text3(orbit_pos(4.3) * 1.08, "orbit", 26, GOLD, a * clamp((t - o3 - 0.3) / 0.4) * clamp((o8 - t) / 0.4), "semi")
    if t > o8 + 0.4:
        ek = orbit_curve(ecc_vis)
        fr.poly3(ek, MAG, 2.2, a * 0.85, 0.6, dash=(10, 8) if t < o10 else None)
        fr.text3(orbit_pos(math.radians(280), e=ecc_vis) * 1.05, "exaggerated", 20, MAG, a * clamp((t - o8 - 1.5) / 0.4), dy=30)
        fr.text3(orbit_pos(math.radians(250)) * 0.86, "true shape: almost a circle", 20, GOLD,
                 a * clamp((t - o8 - 2.5) / 0.4) * clamp((o10 - t) / 0.4))
    # perihelion / aphelion
    if o9 < t < o10 + 0.3:
        a9 = a * clamp((t - o9) / 0.4) * clamp((o10 + 0.3 - t) / 0.3)
        per = orbit_pos(math.radians(100), e=ecc_vis)
        aph = orbit_pos(math.radians(280), e=ecc_vis)
        tj, tjul = wt("o9", "january"), wt("o9", "july")
        aj = a9 * clamp((t - tj) / 0.4)
        aju = a9 * clamp((t - tjul) / 0.4)
        fr.line3((0, 0, 0), per, CYAN, 2, aj, 0.5)
        fr.dot3(per, 7, CYAN, aj)
        fr.text3(per, "early January: 147 million km", 22, CYAN, aj, "semi", dy=-30)
        fr.line3((0, 0, 0), aph, LILAC, 2, aju, 0.5)
        fr.dot3(aph, 7, LILAC, aju)
        fr.text3(aph, "early July: 152 million km", 22, LILAC, aju, "semi", dy=36)
    # Earth
    if ep_k is None:
        globe(fr, ep, 0.45, earth_matrix(t * 1.3, 23.4, 180), a=a, grid_a=0.3, sun_dir=-ep, lw=1.2, rim=True)
        fr.text3(ep, "Earth", 20, CYAN, a * clamp((t - o2) / 0.5) * clamp((o4 - t) / 0.5), dy=-46)
    else:
        globe(fr, ep_k, 0.45, earth_matrix(t * 1.3, 23.4, 180), a=a, grid_a=0.3, sun_dir=-ep_k, lw=1.2)
        r = np.linalg.norm(ep_k)
        v = math.sqrt(2 / r - 1 / A_ORB)
        vmin, vmax = math.sqrt(2 / (A_ORB * 1.42) - 1 / A_ORB), math.sqrt(2 / (A_ORB * 0.58) - 1 / A_ORB)
        kms = 29.3 + (v - vmin) / (vmax - vmin) * 1.0
        x, y = fr.cam.p2(ep_k)
        fr.text(x, y - 50, f"{kms:.1f} km/s", 24, WHITE, a * clamp((t - o10 - 0.5) / 0.4), "semi")
    # right-hand panel
    px = 1450
    if o4 - 0.3 < t < o8:
        ap = a * clamp((t - o4) / 0.4) * clamp((o8 - t) / 0.4)
        t4 = wt("o4", "nine hundred")
        fr.text(px, 250, "each year", 22, GREY, ap * clamp((t - t4 + 0.4) / 0.4))
        big_number(fr, px, 300, 940_000_000, "km", t, t4 - 0.2, 1.4, 52, GOLD, ap)
        t5 = wt("o5", "divide")
        a5 = ap * clamp((t - t5) / 0.4)
        fr.text(px, 380, "÷ 8,766 hours in a year", 26, WHITE, a5, "med")
        t5b = wt("o5", "one hundred and seven")
        if t > t5b - 0.3:
            big_number(fr, px, 450, 107_000, "km/h", t, t5b - 0.3, 1.2, 72, GOLD, ap)
        if t > o6 - 0.3:
            items = [("the spin", 1670, CYAN, o6, "1,670 km/h"),
                     ("the orbit", 107_000, GOLD, o6 + 0.5, "107,000 km/h")]
            bars(fr, px - 400, 570, items, t, 107_000, width=420, gap=58, a=ap, label_w=170)
            t6 = wt("o6", "thirty kilometres")
            fr.text(px, 720, "= 30 km every second", 30, GOLD, ap * clamp((t - t6) / 0.4), "semi", glow=0.3)
        if t > o7:
            a7 = ap * clamp((t - o7) / 0.4)
            km = 30.0 * max(0.0, t - o7)
            fr.text(px, 800, "travelled since this sentence began", 20, GREY, a7)
            fr.text(px, 845, f"{km:,.0f} km", 44, WHITE, a7, "bold", glow=0.2)
    if t > o10 - 0.3:
        name_card(fr, "Johannes Kepler", "planets speed up near the Sun  ·  1609", t, o10, o11 - 0.2, y=760, size=44, x=1480)
    if t > o11 - 0.2:
        a11 = a * clamp((t - o11) / 0.5)
        g = Graph(1250, 330, 520, 300, (0, 12), (29.0, 30.6))
        g.axes(fr, a11, prog(t, o11, o11 + 0.6), "month", "speed (km/s)")
        mo = np.linspace(0, 12, 200)
        sp = 29.8 + 0.5 * np.cos(2 * math.pi * (mo - 0.1) / 12)
        g.curve(fr, mo, sp, GOLD, 3, a11, 0.9, prog(t, o11 + 0.4, o11 + 2.4))
        for m, lab in ((0, "Jan"), (6, "Jul"), (12, "Jan")):
            fr.text(float(g.X(m)), float(g.Y(29.0)) + 24, lab, 18, GREY, a11)
        fr.text(float(g.X(0.3)), float(g.Y(30.3)) - 26, "30.3", 20, CYAN, a11 * clamp((t - o11 - 1) / 0.4), "semi", "left")
        fr.text(float(g.X(6)), float(g.Y(29.3)) + 34, "29.3", 20, LILAC, a11 * clamp((t - o11 - 2) / 0.4), "semi")


# ====================================================================== TILT
TILT = 23.44
AXIS = np.array([0, math.sin(math.radians(TILT)), math.cos(math.radians(TILT))])
POS = {"June": math.radians(270), "September": 0.0, "December": math.radians(90), "March": math.radians(180)}


def sc_tilt(fr, t):
    t1, t2, t3, t4, t5, t6, t7, t8, t9 = (S[k] for k in ("t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8", "t9"))
    end = NX("t9")
    if t < t4 - 0.1:
        a = clamp((t - t1 + 0.1) / 0.4) * clamp((t4 - 0.1 - t) / 0.4)
        fr.cam = Cam(dist=24, az=-80 + (t - t1) * 0.8, el=48, shift=(-300, 80))
        stars(fr, a, t)
        sun3(fr, a, t)
        fr.poly3(orbit_curve(0.0167), GOLD, 2.2, a * 0.6, 0.5)
        ep = orbit_pos(math.radians(100))
        globe(fr, ep, 0.45, earth_matrix(t * 1.3, TILT, 180), a=a, grid_a=0.3, sun_dir=-ep, lw=1.2)
        fr.text3(ep, "January: closest", 22, CYAN, a, "semi", dy=-48)
        at = a * clamp((t - t1 - 0.3) / 0.4)
        fr.text(1480, 420, "closer  =  summer?", 40, WHITE, at, "light")
        if t > t2:
            tw_ = wt("t2", "winter")
            cross_mark(fr, 1480, 420, 70, a, prog(t, tw_ - 0.6, tw_ + 0.2))
            ax = a * clamp((t - tw_) / 0.4)
            snowflake(fr, 1340, 560, 22, ax)
            fr.text(1500, 560, "northern winter", 32, CYAN, ax, "semi")
        if t > t3:
            a3 = a * clamp((t - wt("t3", "tilt")) / 0.4)
            fr.text(1480, 720, "the tilt", 72, GOLD, a3, "bold", glow=0.4)
        return
    if t < t8 - 0.1:
        _tilt_orbit(fr, t)
        return
    a = clamp((t - t8 + 0.1) / 0.4) * clamp((end - t) / 0.4)
    fr.cam = Cam(dist=14, az=-60, el=20)
    stars(fr, a * 0.5, t)
    g = Graph(300, 300, 1300, 480, (0, 365), (6, 18))
    g.axes(fr, a, prog(t, t8, t8 + 0.6), "", "hours of daylight in London")
    d = np.linspace(0, 365, 366)
    phi = math.radians(51.5)
    dec = np.radians(-23.44 * np.cos(2 * math.pi * (d + 10) / 365))
    cosw = (math.sin(math.radians(-0.833)) - math.sin(phi) * np.sin(dec)) / (math.cos(phi) * np.cos(dec))
    hrs = 2 * np.degrees(np.arccos(np.clip(cosw, -1, 1))) / 15
    g.curve(fr, d, hrs, GOLD, 3.2, a, 1.0, prog(t, t8 + 0.6, t8 + 4.0))
    for k, m in enumerate("JFMAMJJASOND"):
        fr.text(float(g.X(15 + k * 30.4)), float(g.Y(6)) + 26, m, 20, GREY, a)
    for h in (8, 12, 16):
        fr.text(float(g.X(0)) - 16, float(g.Y(h)), f"{h}h", 18, GREY, a, align="right")
    tdec, tjun = wt("t9", "december"), wt("t9", "june")
    imin, imax = int(np.argmin(hrs[300:])) + 300, int(np.argmax(hrs))
    ad = a * clamp((t - tdec) / 0.4)
    aj = a * clamp((t - tjun) / 0.4)
    fr.disc2(float(g.X(d[imin])), float(g.Y(hrs[imin])), 8, CYAN, ad, 1.2)
    fr.text(float(g.X(d[imin])), float(g.Y(hrs[imin])) + 36, "7 h 50 min", 24, CYAN, ad, "semi")
    fr.disc2(float(g.X(d[imax])), float(g.Y(hrs[imax])), 8, GOLD, aj, 1.2)
    fr.text(float(g.X(d[imax])), float(g.Y(hrs[imax])) - 34, "16 h 38 min", 24, GOLD, aj, "semi")


def _tilt_orbit(fr, t):
    t4, t5, t6, t7, t8 = (S[k] for k in ("t4", "t5", "t6", "t7", "t8"))
    a = clamp((t - t4 + 0.1) / 0.4) * clamp((t8 - 0.1 - t) / 0.4)
    # Earth position along the orbit: starts at June-ish for the close-up, travels during t5
    th = POS["June"] + 2 * math.pi * prog(t, t5 + 0.6, t6 - 0.4, smooth)
    if t > t6 - 0.4:
        th = POS["June"] + 2 * math.pi
    if t > t7 - 0.2:
        th = POS["June"] + 2 * math.pi + math.pi * prog(t, t7 - 0.2, t7 + 1.2)
    ep = orbit_pos(th, e=0.0)
    june = orbit_pos(POS["June"], e=0.0)
    dec = orbit_pos(POS["December"], e=0.0)
    close = dict(target=tuple(june + np.array([0, 0, 0.2])), dist=6.5, az=-20, el=10, fov=36, shift=(-250, 90))
    wide = dict(target=(0, 0, 0), dist=26, az=-35, el=30, fov=36, shift=(-200, 90))
    jun_c = dict(target=tuple(june * 0.75), dist=11, az=-55, el=14, fov=36, shift=(-250, 90))
    dec_c = dict(target=tuple(dec * 0.75), dist=11, az=125, el=14, fov=36, shift=(-250, 90))
    fr.cam = cam_keys(t, [(t4 - 0.3, close), (t5 + 0.2, close), (t5 + 2.0, wide), (t6 - 0.3, wide), (t6 + 1.4, jun_c),
                          (t7 - 0.3, jun_c), (t7 + 1.6, dec_c)], drift=0.4)
    stars(fr, a, t)
    sun3(fr, a, t, 16)
    fr.poly3(orbit_curve(0.0, n=200), GOLD, 1.8, a * 0.5, 0.4)
    R = 0.9 if t < t5 + 1.0 else lerp(0.9, 0.75, prog(t, t5 + 1, t5 + 2))
    # ghosts at the four seasons
    if t > t5 + 1.6:
        ag = a * clamp((t - t5 - 1.6) / 0.6) * 0.5
        for name, thg in POS.items():
            pg = orbit_pos(thg, e=0.0)
            if np.linalg.norm(pg - ep) < 1.0:
                continue
            globe(fr, pg, R, earth_matrix(0.3, TILT, 180), a=ag, grid_a=0.2, coast_a=0.5, sun_dir=-pg, lw=1.0, glow=0.2)
            fr.line3(pg - AXIS * R * 1.6, pg + AXIS * R * 1.6, MAG, 2, ag * 1.6, 0.4)
            fr.text3(pg, name, 20, WHITE, ag * 1.6, dy=60)
    M = earth_matrix(t * 1.0, TILT, 180)
    globe(fr, ep, R, M, a=a, grid_a=0.3, sun_dir=-ep, lw=1.3)
    # axis + vertical + angle
    ta = wt("t4", "leans")
    pa = prog(t, ta - 0.6, ta + 0.6)
    fr.line3(ep - AXIS * R * 1.7, ep + AXIS * R * 1.7, MAG, 3, a, 0.9)
    fr.text3(ep + AXIS * R * 1.9, "spin axis", 20, MAG, a * clamp((t - t4) / 0.4) * clamp((t5 + 1.5 - t) / 0.4), dx=50)
    if t < t5 + 1.5:
        av = a * clamp((t - t4 - 0.6) / 0.4) * clamp((t5 + 1.5 - t) / 0.4)
        fr.line3(ep - np.array([0, 0, R * 1.7]), ep + np.array([0, 0, R * 1.7]), WHITE, 1.6, av, 0.2, dash=(6, 6))
        arc = [ep + R * 1.35 * unit(lerpv([0, 0, 1], AXIS, k)) for k in np.linspace(0, 1, 30)]
        fr.poly3(arc, GOLD, 2.4, av * pa, 0.6)
        fr.text3(arc[15], "23.4°", 30, GOLD, av * pa, "semi", dx=-56, glow=0.3)
        grid_plane(fr, origin=ep, L=2.4, step=0.6, plane="xy", color=BLUE, a=0.18 * av)
        fr.text3(ep + np.array([2.4, 0, 0]), "orbit plane", 18, BLUE, av, dy=20)
    # north star direction
    if t > t5:
        ap = a * clamp((t - wt("t5", "north star")) / 0.5)
        x, y, z = fr.cam.project_dir(AXIS)
        if z > 0:
            fr.disc2(float(x), float(y), 5, WHITE, ap, 1.5, halo=4)
            fr.text(float(x), float(y) - 30, "towards the North Star", 22, WHITE, ap)
    # seasons labels
    if t > t6 + 0.3:
        a6 = a * clamp((t - t6 - 0.3) / 0.4) * clamp((t7 - 0.1 - t) / 0.4)
        fr.text(1460, 880, "June", 28, GOLD, a6, "semi")
        fr.text(1460, 925, "north leans towards the Sun", 24, WHITE, a6)
        fr.text(1460, 990, "SUMMER", 54, GOLD, a6 * clamp((t - wt("t6", "summer")) / 0.4), "bold", glow=0.4)
    if t > t7 + 0.4:
        a7 = a * clamp((t - t7 - 0.4) / 0.4)
        fr.text(1460, 880, "December", 28, CYAN, a7, "semi")
        fr.text(1460, 925, "north leans away from the Sun", 24, WHITE, a7)
        fr.text(1460, 990, "WINTER", 54, CYAN, a7 * clamp((t - wt("t7", "winter")) / 0.4), "bold", glow=0.4)


SCENES = [("f1", sc_feel), ("p1", sc_foucault), ("sub", sc_sub), ("o1", sc_orbit), ("t1", sc_tilt)]
