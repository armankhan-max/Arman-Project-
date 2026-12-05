"""Scenes: scale, electron clouds, electric force, Pauli."""
import math
import random

from engine import *  # noqa
from elements import *  # noqa

CX, CY = W / 2, 590


def blueberry(g, t, S):
    a = S.p(t, 0, 0.8)
    f1 = 1 - S.p(t, 2, 0.6)
    if f1 > 0:
        g.text("how empty?", CX, 380, 60, WHITE, a * f1 * (1 - S.p(t, 1, 0.5)), weight=600)
        p = S.p(t, 1, 0.8)
        atom_cloud(g, CX, 620, 230, t, p * f1, seed=2)
        nucleus(g, CX, 620, 7, p * f1)
        g.label("hydrogen: 1 proton, 1 electron", CX, 900, WHITE, 28, p * f1)
    p = S.p(t, 2, 0.8)
    if p:
        y = 640
        g.glow_dot(260, y, 12, VIOLET, p, halo=3)
        g.label("nucleus = a blueberry", 260, y + 70, VIOLET, 26, p)
        d = S.p(t, 2, 2.5, off=1.0, fn=ease_in_out)
        x1 = lerp(260, 1660, d)
        g.line(260, y, x1, y, WHITE, 1.5, p * 0.6, glow=0)
        electron(g, x1, y, 8, d)
        g.label("electron ~ 300 m away", 1660, y + 70, CYAN, 26, ramp(t, S.s(2) + 3.5, 0.6))
    q = S.p(t, 3, 0.8)
    if q:
        for k in range(3):
            x0 = 320 + k * 450
            pp = clamp(q * 3 - k)
            g.rect(x0, 420, 440, 140, GREEN, 2, pp * 0.8)
            g.line(x0 + 220, 420, x0 + 220, 560, GREEN, 1.5, pp * 0.6, glow=0)
            g.circle(x0 + 220, 490, 32, GREEN, 1.5, pp * 0.6, glow=0)
        g.label("three football pitches", CX, 395, GREEN, 26, q)
    n = S.p(t, 4, 0.8)
    if n:
        g.text("nothing", CX, 780, 54, WHITE, n, weight=600, glow=0.4)
        g.label("no air · no material · just empty space", CX, 830, GREY, 26, S.p(t, 4, 0.6, off=1.5))


def empty_percent(g, t, S):
    a = S.p(t, 0, 0.8)
    g.circle(620, 600, 260, CYAN, 2, a * 0.6, fill=CYAN, fill_a=0.04)
    g.glow_dot(620, 600, 1.2, GOLD, a, halo=5)
    g.label("atom", 620, 900, CYAN, 26, a)
    g.label("nucleus: one millionth of a billionth of the volume", 620, 950, GOLD, 24, a)
    p = S.p(t, 1, 0.5)
    digits = "99.9999999999999%"
    n = int(len(digits) * clamp((t - S.s(1)) / 4.0))
    g.text(digits[:max(0, n)], 1320, 520, 72, WHITE, p, weight=600, glow=0.5)
    g.label("empty", 1320, 575, GREY, 30, p)
    q = S.p(t, 2, 0.8)
    if q:
        g.label("mass", 1320, 690, WHITE, 28, q)
        g.rect(1070, 720, 500 * 0.999 * q, 40, GOLD, 2, q, fill=GOLD, fill_a=0.35)
        g.rect(1570, 720, 3, 40, CYAN, 2, q)
        g.label("nucleus 99.9%+", 1070, 800, GOLD, 24, q, align="left")
        g.label("electrons", 1575, 800, CYAN, 24, q, align="right")


def wall_atoms(g, t, S):
    a = S.p(t, 0, 0.8)
    z = S.p(t, 0, 3.0, off=1.0, fn=ease_in_out)
    wall(g, lerp(760, 200, z), lerp(380, 240, z), lerp(400, 1520, z), lerp(420, 700, z), a * (1 - z * 0.85), brick=lerp(60, 220, z))
    k2 = S.p(t, 1, 0.8)
    m = 1 - S.p(t, 2, 0.5)
    if z > 0.3:
        za = clamp((z - 0.3) / 0.5) * m
        for i in range(9):
            for j in range(5):
                x = 290 + i * 168 + (j % 2) * 84
                y = 330 + j * 130
                atom_cloud(g, x, y, 55, t, za * 0.8, c=ORANGE, seed=i * 9 + j, dots=4, nr=3)
        g.label("tiny specks of mass, enormous gaps", CX, 1000, ORANGE, 26, k2 * m)
    p3 = S.p(t, 2, 0.8)
    if p3:
        f4 = 1 - S.p(t, 4, 0.5)
        sugar_cube(g, 700, 560, 80, p3 * f4)
        g.label("the sugar cube", 700, 720, WHITE, 26, p3 * f4)
        p4 = S.p(t, 3, 0.8)
        if p4:
            g.radial(1220, 560, 160, VIOLET, 0.5 * p4 * f4)
            g.glow_dot(1220, 560, 30, mix(VIOLET, WHITE, 0.3), p4 * f4, halo=2.5)
            g.label("crushed matter, out in space", 1220, 720, VIOLET, 26, p4 * f4)
    p5 = S.p(t, 4, 0.8)
    if p5:
        g.text("so why does anything feel solid?", CX, 560, 52, WHITE, p5, weight=600, glow=0.4)


def solar_atom(g, t, S):
    a = S.p(t, 1, 0.8)
    g.text("the picture in your head", CX, 300, 44, WHITE, S.p(t, 0, 0.8) * (1 - a), weight=600)
    atom_orbits(g, 680, 600, 230, t, max(a, S.p(t, 0, 0.8) * 0.5))
    if a:
        sun(g, 1300, 600, 40, t, a)
        for k, R in enumerate((110, 170, 230)):
            g.circle(1300, 600, R, GREY, 1, a * 0.35, glow=0)
            ang = t * (0.6 - k * 0.12) + k * 2
            g.fill_circle(1300 + R * math.cos(ang), 600 + R * math.sin(ang), 8 - k, [CYAN, ORANGE, GREEN][k], a)
        g.label("an atom?", 680, 900, CYAN, 28, a)
        g.label("a solar system", 1300, 900, GOLD, 28, a)
    w = S.p(t, 2, 0.6, off=1.4)
    if w:
        cross(g, 680, 600, 7, PINK, w, w)
        g.text("wrong", 680, 380, 52, PINK, w, weight=600, glow=0.6)


def spiral_death(g, t, S):
    a = S.p(t, 0, 0.8)
    g.label("1910s · the problem", CX, 230, GOLD, 30, a)
    cx, cy = 760, 600
    nucleus(g, cx, cy, 12, a)
    ts = S.s(2) + 1.0
    if t < ts:
        ang = t * 3
        R = 250
    else:
        u = clamp((t - ts) / 3.0)
        R = 250 * (1 - u) ** 0.8
        ang = 3 * ts + (t - ts) * (3 + 30 * u)
    ex, ey = cx + R * math.cos(ang), cy + R * math.sin(ang)
    if R > 5:
        electron(g, ex, ey, 8, a)
        if t < ts:
            g.circle(cx, cy, R, CYAN, 1, a * 0.3, glow=0)
        else:
            pts = []
            for k in range(80):
                tt = t - k * 0.03
                if tt < ts:
                    break
                u = clamp((tt - ts) / 3.0)
                RR = 250 * (1 - u) ** 0.8
                aa = 3 * ts + (tt - ts) * (3 + 30 * u)
                pts.append((cx + RR * math.cos(aa), cy + RR * math.sin(aa)))
            g.poly(pts, CYAN, 1.5, a * 0.5, glow=0.3)
    else:
        fl = clamp(1 - (t - ts - 3.0) / 1.0)
        g.radial(cx, cy, 160, WHITE, fl)
        g.label("collapsed", cx, cy + 90, PINK, 30, ramp(t, ts + 3.0, 0.5))
    p = S.p(t, 1, 0.6)
    if p and R > 5:
        for k in range(3):
            ph = ((t * 0.8) + k / 3) % 1.0
            d = 30 + ph * 220
            wavy(g, ex + d * math.cos(ang - 1.2), ey + d * math.sin(ang - 1.2), ex + (d + 60) * math.cos(ang - 1.2),
                 ey + (d + 60) * math.sin(ang - 1.2), 6, 3, PINK, 2, p * (1 - ph))
        g.label("gives off light", 1150, 420, PINK, 26, p, align="left")
    q = S.p(t, 2, 0.6)
    if q:
        e = 1 - clamp((t - ts) / 3.0)
        bar(g, 1200, 600, 380, e, GOLD, q, value=None)
        g.label("energy", 1200, 570, GOLD, 26, q, align="left")
    r = S.p(t, 3, 0.6)
    if r:
        g.text("0.00000000001 s", 1390, 760, 52, WHITE, r, weight=600, glow=0.4)
        g.label("a tiny fraction of a billionth of a second", 1390, 810, GREY, 24, r)


def collapse_universe(g, t, S):
    a = S.p(t, 0, 0.8)
    col_ = S.p(t, 0, 1.5, off=1.2, fn=ease_in_out) * (1 - S.p(t, 2, 1.5, fn=ease_in_out))
    for i in range(8):
        for j in range(4):
            x, y = 330 + i * 180, 360 + j * 150
            R = lerp(48, 3, col_)
            if R > 6:
                atom_cloud(g, x, y, R, t, a, seed=i + j * 10, dots=5, nr=3)
            else:
                g.glow_dot(x, y, 3, GOLD, a)
    p = S.p(t, 1, 0.5)
    f2 = 1 - S.p(t, 2, 0.4)
    for k, w in enumerate(["no chemistry", "no planets", "no you"]):
        pk = clamp((t - S.s(1) - k * 0.8) / 0.5)
        x = 560 + k * 400
        g.rect(x - 150, 870, 300, 70, PINK, 2, pk * f2, r=12, fill=(0, 0, 0), fill_a=0.7)
        g.label(w, x, 915, PINK, 28, pk * f2)
    q = S.p(t, 2, 0.6)
    if q:
        g.label("stable for billions of years", CX, 940, GREEN, 30, q * (1 - S.p(t, 3, 0.4)))
        g.text("?", CX, 940, 70, PINK, S.p(t, 3, 0.5), weight=600, glow=0.6)


def electron_cloud(g, t, S):
    a = S.p(t, 0, 0.8)
    m = S.p(t, 1, 2.0, fn=ease_in_out)
    g.label("quantum mechanics", CX, 250, VIOLET, 34, a)
    atom_orbits(g, CX, 610, 260, t, a * (1 - m))
    if m:
        atom_cloud(g, CX, 610, 330, t, m, seed=5, dots=180)
    p = S.p(t, 2, 0.6)
    g.label("a spread-out wave of probability", CX, 990, CYAN, 28, p)
    q = S.p(t, 3, 0.6)
    if q:
        g.label("orbital", CX + 300, 400, CYAN, 34, q, align="left")
        g.radial(1560, 560, 40, CYAN, q * 0.9)
        g.label("likely", 1560, 630, WHITE, 24, q)
        g.radial(1560, 760, 40, CYAN, q * 0.2)
        g.label("unlikely", 1560, 830, GREY, 24, q)


def uncertainty(g, t, S):
    a = S.p(t, 1, 0.8)
    f4 = 1 - S.p(t, 3, 0.5)
    g.text("the uncertainty principle", CX, 300, 46, VIOLET, a * f4, weight=600, glow=0.5)
    sq = S.p(t, 2, 4.0, fn=ease_in_out)
    if f4 > 0:
        wbox = lerp(600, 120, sq)
        x0 = CX - wbox / 2
        g.rect(x0, 480, wbox, 220, WHITE, 2.5, a * f4)
        sp = lerp(1.0, 7.0, sq)
        ph = (t * sp * 0.6) % 2
        px = x0 + 15 + (wbox - 30) * (ph if ph < 1 else 2 - ph)
        py = 590 + math.sin(t * sp * 2.3) * 80
        g.glow_dot(px, py, 8, CYAN, a * f4)
        if sq > 0:
            g.arrow(x0 - 140, 590, x0 - 20, 590, PINK, 3, S.p(t, 2, 0.5) * f4)
            g.arrow(x0 + wbox + 140, 590, x0 + wbox + 20, 590, PINK, 3, S.p(t, 2, 0.5) * f4)
            g.label("squeeze", CX, 760, PINK, 28, S.p(t, 2, 0.5) * f4)
            g.label("moves more wildly", CX, 800, CYAN, 28, ramp(t, S.s(2) + 2.5, 0.6) * f4)
    # energy curve
    q = S.p(t, 3, 0.8)
    if q:
        ox, oy = 560, 860
        g.arrow(ox, oy, ox + 820, oy, WHITE, 2, q, glow=0.3)
        g.arrow(ox, oy, ox, oy - 520, WHITE, 2, q, glow=0.3)
        g.label("size of electron cloud", ox + 820, oy + 45, WHITE, 24, q, align="right")
        g.label("energy", ox - 20, oy - 530, WHITE, 24, q, align="left")
        rs = [0.32 + x * 0.04 for x in range(100)]
        k1 = [(ox + 20 + k * 8, max(oy - 500, oy - 60 - 110 * (1 / r ** 2))) for k, r in enumerate(rs)]
        g.partial(k1, q, c=CYAN, w=2.5, a=q * 0.7)
        g.label("squeezed: energy of motion soars", ox + 60, oy - 470, CYAN, 22, q, align="left")
        k2 = S.p(t, 4, 1.0)
        tot = [(ox + 20 + k * 8, max(oy - 500, oy - 250 - 110 * (1 / r ** 2 - 2 / r))) for k, r in enumerate(rs)]
        g.partial(tot, k2, c=GOLD, w=3.5, a=k2)
        g.label("total energy", ox + 800, oy - 290, GOLD, 22, k2, align="right")
        mn = min(tot, key=lambda p: -p[1])
        if k2 > 0.95:
            g.glow_dot(mn[0], mn[1], 8, GOLD, S.p(t, 4, 0.5, off=1.0))
            g.dashed(mn[0], mn[1], mn[0], oy, GOLD, 2, S.p(t, 4, 0.5, off=1.0))
            g.label("balance point", mn[0], mn[1] + 45, GOLD, 26, S.p(t, 4, 0.5, off=1.0))
        g.label("= the size of the atom", mn[0] if k2 else CX, oy + 90, GOLD, 30, S.p(t, 5, 0.6))


def fuzzy_question(g, t, S):
    a = S.p(t, 0, 0.8)
    atom_cloud(g, 1060, 600, 300, t, a, seed=8, dots=140)
    g.dashed(1060 - 300, 300, 1060 - 300, 900, PINK, 2, a * 0.7)
    cross(g, 1060 - 300, 250, 1.0, PINK, a, a)
    g.label("no hard shell", 1060 - 300, 960, PINK, 26, a)
    p = S.p(t, 2, 1.5, fn=ease_in_out)
    arm_hand(g, lerp(300, 640, p), 600, 0.7, S.p(t, 1, 0.8))
    g.text("?", 700, 420, 90, PINK, S.p(t, 2, 0.5), weight=600, glow=0.6)


def _charges(g, x, y, R, sign, c, a):
    for k in range(8):
        ang = k * math.pi / 4
        g.text(sign, x + R * math.cos(ang), y + R * math.sin(ang) + 10, 30, c, a, weight=600)


def repel(g, t, S):
    a = S.p(t, 0, 0.8)
    p = S.p(t, 1, 0.8)
    gap = lerp(360, 250, S.p(t, 3, 2.0, fn=ease_in_out))
    for s_, c in ((-1, CYAN), (1, ORANGE)):
        x = CX + s_ * gap
        atom_cloud(g, x, 600, 190, t, a, c=c, seed=3 + s_, dots=60)
        if p:
            _charges(g, x, 600, 165, "−", CYAN, p)
    g.label("your hand", CX - gap, 860, CYAN, 26, a)
    g.label("the wall", CX + gap, 860, ORANGE, 26, a)
    q = S.p(t, 2, 0.6)
    if q:
        g.text("like charges repel", CX, 300, 46, PINK, q, weight=600, glow=0.5)
    r = S.p(t, 3, 0.6)
    if r:
        for yy in (520, 600, 680):
            g.arrow(CX - 40, yy, CX - 40 - 70 * r, yy, PINK, 3, r)
            g.arrow(CX + 40, yy, CX + 40 + 70 * r, yy, PINK, 3, r)


def magnet_strength(g, t, S):
    a = S.p(t, 0, 0.8)
    p = S.p(t, 1, 0.8)
    f3 = 1 - S.p(t, 2, 0.5)
    if f3 > 0:
        g.glow_dot(700, 420, 12, PINK, p * f3); g.text("+", 700, 380, 30, PINK, p * f3)
        g.glow_dot(1220, 420, 12, PINK, p * f3); g.text("+", 1220, 380, 30, PINK, p * f3)
        g.label("two protons", CX, 430, WHITE, 26, p * f3)
        bar(g, 700, 600, 600, 0.002, GREY, p * f3, label="gravity", lc=GREY)
        g.fill_circle(700, 600, 3, GREY, p * f3)
        bar(g, 700, 690, 600, S.p(t, 1, 2.0, off=0.6), PINK, p * f3, label="electric")
        g.text("10³⁶ ×", 1420, 700, 46, PINK, S.p(t, 1, 0.5, off=2.6) * f3, weight=600, align="left")
        g.label("a trillion trillion trillion times stronger", CX, 820, WHITE, 28, S.p(t, 1, 0.6, off=2.6) * f3)
    q = S.p(t, 2, 0.8)
    if q:
        g.rect(820, 260, 320, 600, WHITE, 2.5, q, r=18)
        g.line(820, 470, 1140, 470, WHITE, 2, q)
        g.label("fridge", 980, 900, WHITE, 24, q)
        g.rect(900, 560, 160, 200, WHITE, 1.5, q * 0.7, fill=WHITE, fill_a=0.06)
        g.rect(950, 545, 60, 36, PINK, 3, q, r=6, fill=PINK, fill_a=0.4)
        g.label("paper", 980, 730, GREY, 22, q)
        g.label("magnet", 1060, 520, PINK, 24, q, align="left")
        earth(g, 980, 1250, 300, q * 0.8, t)
        g.arrow(1300, 560, 1300, 760, CYAN, 3, q)
        g.label("the whole Earth pulling", 1320, 670, CYAN, 24, q, align="left")
        g.label("…and the magnet wins", 1320, 710, PINK, 24, S.p(t, 2, 0.5, off=2.0), align="left")


def neutral_atoms(g, t, S):
    a = S.p(t, 0, 0.8)
    f4 = 1 - S.p(t, 4, 0.5)
    if f4 > 0:
        g.text("case closed?", CX, 320, 52, WHITE, a * (1 - S.p(t, 1, 0.4)), weight=600)
        g.text("but...", CX, 320, 52, PINK, S.p(t, 1, 0.4) * (1 - S.p(t, 2, 0.4)), weight=600)
        p = S.p(t, 2, 0.8)
        atom_cloud(g, CX, 620, 210, t, p * f4, seed=11, dots=70)
        g.glow_dot(CX, 620, 14, PINK, p * f4); g.text("+", CX, 595, 28, PINK, p * f4, weight=700)
        _charges(g, CX, 620, 180, "−", CYAN, p * f4)
        q = S.p(t, 3, 0.6)
        g.text("+ and − cancel", CX, 920, 34, WHITE, q * f4, weight=600)
        g.label("net charge: 0", CX, 965, GREY, 26, q * f4)
    r = S.p(t, 4, 0.8)
    if r:
        d = lerp(330, 130, S.p(t, 4, 3.0, fn=ease_in_out))
        for s_ in (-1, 1):
            x = CX + s_ * d
            atom_cloud(g, x, 620, 150, t, r, seed=12 + s_, dots=50)
            g.glow_dot(x, 620, 10, PINK, r)
            g.arrow(x - s_ * 80, 560, CX - s_ * d * 0.1 - s_ * 20, 560, GOLD, 2.5, r * 0.8)
        g.label("electrons pulled toward the other nucleus", CX, 420, GOLD, 26, r)
        m = S.p(t, 5, 0.8)
        g.text("→ a molecule", CX, 900, 44, GREEN, m, weight=600, glow=0.4)


def collapse_matter(g, t, S):
    a = S.p(t, 0, 0.8)
    g.label("electric forces only", CX, 250, PINK, 32, S.p(t, 1, 0.6))
    sq = S.p(t, 2, 6.0, fn=ease_in_out)
    for i in range(10):
        for j in range(5):
            x0, y0 = 330 + i * 140, 380 + j * 120
            x = lerp(x0, CX + (x0 - CX) * 0.12, sq)
            y = lerp(y0, 620 + (y0 - 620) * 0.12, sq)
            atom_cloud(g, x, y, lerp(45, 6, sq), t, a, seed=i * 5 + j, dots=3, nr=3)
    if sq > 0.6:
        g.radial(CX, 620, 140, ORANGE, (sq - 0.6) * 2)
    p = S.p(t, 4, 0.5)
    for k, w in enumerate(["walls", "hands", "planets"]):
        pk = clamp((t - S.s(4) - k * 0.6) / 0.4)
        g.label(w, 640 + k * 320, 950, ORANGE, 30, pk * (1 - S.p(t, 5, 0.4)))
    q = S.p(t, 5, 0.6)
    g.text("something else must be stopping it", CX, 950, 40, VIOLET, q, weight=600, glow=0.5)


def subscribe(g, t, S):
    a = S.p(t, 0, 0.8)
    p = S.p(t, 1, 0.8)
    bell(g, 820, 600, 1.4, GOLD, p, swing=12 * math.sin(t * 6) * math.exp(-max(0, t - S.s(1) - 4) * 0.8))
    press = ramp(t, S.s(1) + 3.0, 0.3)
    c = mix(PINK, WHITE, 0) if press < 1 else PINK
    g.rect(960, 555, 280, 80, PINK, 3, p, r=40, fill=PINK, fill_a=0.08 + 0.5 * press)
    g.text("Subscribe" if press < 1 else "Subscribed ✓", 1100, 607, 34, WHITE, p, weight=600)
    g.label("quarklight", CX, 760, CYAN, 30, p)
    q = S.p(t, 3, 0.6)
    g.label("okay, let's meet the rule", CX, 900, VIOLET, 30, q)


def pauli_1925(g, t, S):
    a = S.p(t, 0, 0.8)
    f2 = 1 - S.p(t, 2, 0.5)
    year(g, "1925", 620, 420, a * f2)
    stick(g, 620, 820, 1.1, VIOLET, a * f2)
    g.label("Wolfgang Pauli, 25", 620, 880, VIOLET, 28, a * f2)
    p = S.p(t, 1, 0.8)
    g.text("the exclusion principle", 1260, 600, 54, VIOLET, p * f2, weight=600, glow=0.7)
    q = S.p(t, 2, 0.8)
    if q:
        g.text("no two electrons can share the same quantum state", CX, 330, 36, WHITE, q, weight=600)
        g.rect(CX - 110, 480, 220, 220, VIOLET, 3, q, r=16)
        electron(g, CX - 40, 590, 12, q)
        g.arrow(CX - 40, 640, CX - 40, 540, CYAN, 2.5, q)
        u = clamp((t - S.s(2) - 2.0) / 1.5)
        if u > 0:
            x = lerp(CX + 400, CX + 40, min(1, u * 1.6)) if u < 0.62 else lerp(CX + 40, CX + 380, (u - 0.62) / 0.38)
            electron(g, x, 590, 12, q, c=PINK)
            g.arrow(x, 640, x, 540, PINK, 2.5, q)
        if u > 0.6:
            cross(g, CX + 200, 470, 1.2, PINK, 1, clamp((u - 0.6) * 4))
            g.label("same state: forbidden", CX, 780, PINK, 30, clamp((u - 0.6) * 4))


def hotel(g, t, S):
    a = S.p(t, 1, 0.8)
    floors = [(1, 870), (4, 700), (4, 530), (9, 360)]
    order = []
    for fi, (n, y) in enumerate(floors[:3]):
        for r in range(n):
            order.append((fi, r))
    fill = int(clamp((t - S.s(2)) / max(1, S.s(4) - S.s(2) + 2)) * len(order) * 2 + 0.0)
    for fi, (n, y) in enumerate(floors):
        fa = a * clamp((t - S.s(1) - fi * 0.4) / 0.6)
        wr = 110
        x0 = CX - n * (wr + 14) / 2
        for r in range(n):
            x = x0 + r * (wr + 14)
            g.rect(x, y - 60, wr, 90, WHITE, 2, fa * 0.8, r=8)
            idx = order.index((fi, r)) if (fi, r) in order else 999
            ne = clamp(fill - idx * 2, 0, 2)
            if ne >= 1:
                g.arrow(x + 35, y + 15, x + 35, y - 45, CYAN, 3, fa)
            if ne >= 2:
                g.arrow(x + 75, y - 45, x + 75, y + 15, GOLD, 3, fa)
        g.label(["floor 1", "floor 2", "floor 3", "floor 4"][fi], 200, y - 5, GREY, 24, fa, align="left")
    g.arrow(1720, 900, 1720, 330, GOLD, 2.5, S.p(t, 4, 0.6))
    g.label("energy", 1720, 300, GOLD, 26, S.p(t, 4, 0.6))
    g.label("max 2 per room, opposite spins", CX, 990, WHITE, 28, S.p(t, 2, 0.6))


def periodic(g, t, S):
    a = S.p(t, 0, 0.8)
    rows = [(0, [0, 17]), (1, [0, 1] + list(range(12, 18))), (2, [0, 1] + list(range(12, 18))),
            (3, list(range(18))), (4, list(range(18))), (5, list(range(18))), (6, list(range(18)))]
    grey = S.p(t, 2, 1.5)
    k = 0
    cols = [CYAN, GOLD, PINK, VIOLET, GREEN, ORANGE]
    for r, cs in rows:
        for c_ in cs:
            k += 1
            pk = clamp((t - k * 0.03) / 0.4) * a
            grp = 0 if c_ < 2 else (1 if c_ < 12 else 2 + (c_ - 12) // 2)
            cc = mix(cols[grp % 6], GREY, grey)
            g.rect(420 + c_ * 60, 300 + r * 66, 52, 58, cc, 1.8, pk, r=5, fill=cc, fill_a=0.12 * pk)
    g.label("the periodic table", CX, 820, WHITE, 28, S.p(t, 1, 0.6) * (1 - grey))
    g.label("without the rule: every element almost the same", CX, 820, GREY, 28, grey)


def overlap(g, t, S):
    a = S.p(t, 0, 0.8)
    d = lerp(420, 170, S.p(t, 1, 3.0, fn=ease_in_out))
    for s_, c in ((-1, CYAN), (1, ORANGE)):
        atom_cloud(g, CX + s_ * d, 560, 240, t, a, c=c, seed=20 + s_, dots=70)
    g.label("your hand", CX - d, 860, CYAN, 26, a)
    g.label("the wall", CX + d, 860, ORANGE, 26, a)
    ov = S.p(t, 1, 0.6, off=2.5)
    if ov:
        w_ = max(0, 480 - 2 * d)
        g.ellipse(CX, 560, w_ / 2 + 10, 160, VIOLET, 2.5, ov, fill=VIOLET, fill_a=0.15)
        g.label("overlap", CX, 380, VIOLET, 28, ov)
    p = S.p(t, 2, 0.6)
    if p:
        for k in range(2):
            y = 520 + k * 80
            g.rect(CX - 40, y - 30, 80, 60, WHITE, 2, p, r=6)
            g.arrow(CX - 15, y + 20, CX - 15, y - 20, CYAN, 2.5, p)
            g.arrow(CX + 15, y - 20, CX + 15, y + 20, GOLD, 2.5, p)
    q = S.p(t, 3, 0.4)
    if q:
        s = back_out(q)
        g.rect(CX - 190 * s, 950 - 45 * s, 380 * s, 90 * s, PINK, 4, q, r=10)
        g.text("PAULI SAYS NO", CX, 965, 40 * s, PINK, q, weight=700, glow=0.6)
    r = S.p(t, 4, 0.8)
    if r:
        g.arrow(1540, 820, 1540, 820 - 400 * S.p(t, 4, 4.0), GOLD, 4, r)
        g.label("energy cost", 1540, 860, GOLD, 26, r)


def pauli_push(g, t, S):
    a = S.p(t, 0, 0.8)
    wall(g, 1180, 230, 240, 720, a)
    arm_hand(g, 1178, 600, 1.0, a)
    p = S.p(t, 1, 0.8)
    for yy in (460, 560):
        g.arrow(1400, yy, 1400 - 200 * p, yy, VIOLET, 4, p)
    g.label("Pauli repulsion", 1450, 510, VIOLET, 28, p, align="left")
    q = S.p(t, 2, 0.8)
    for yy in (660, 760):
        g.arrow(1400, yy, 1400 - 200 * q, yy, PINK, 4, q)
    g.label("electric repulsion", 1450, 715, PINK, 28, q, align="left")
    r = S.p(t, 3, 0.6)
    g.text("they refuse to share", 600, 320, 50, VIOLET, r, weight=600, glow=0.6)


def dyson_1967(g, t, S):
    a = S.p(t, 0, 0.8)
    f = 1 - S.p(t, 1, 0.5)
    year(g, "1967", CX, 400, a * f, "Freeman Dyson & Andrew Lenard")
    p = S.p(t, 1, 0.8)
    if p:
        ox, oy = 520, 880
        g.arrow(ox, oy, ox + 900, oy, WHITE, 2, p, glow=0.3)
        g.arrow(ox, oy, ox, oy - 560, WHITE, 2, p, glow=0.3)
        g.label("number of atoms", ox + 900, oy + 45, WHITE, 24, p, align="right")
        g.label("squeeze", ox - 20, oy - 570, WHITE, 24, p, align="left")
        dr = S.p(t, 1, 3.0, off=0.6)
        g.partial([(ox, oy - 20), (ox + 860, oy - 120)], dr, c=GREEN, w=3.5, a=p)
        g.label("with Pauli: stable", ox + 870, oy - 150, GREEN, 26, dr, align="right")
        pts = [(ox + x * 9, oy - 20 - 520 * (x / 95) ** 2.4) for x in range(96)]
        g.partial(pts, dr, c=PINK, w=3.5, a=p)
        g.label("without Pauli: collapse", ox + 600, oy - 470, PINK, 26, dr, align="right")
    q = S.p(t, 2, 0.6)
    if q:
        g.label("not a particle · not a pull or a push", 1500, 330, GREY, 26, q * (1 - S.p(t, 3, 0.4)))
        g.label("a rule about identical particles", 1500, 330, VIOLET, 28, S.p(t, 3, 0.6))
