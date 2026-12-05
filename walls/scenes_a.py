"""Scenes 1-18: hook, Rutherford, scale."""
import math
import random

from engine import *  # noqa
from elements import *  # noqa

CX, CY = W / 2, 590


def hand_wall(g, t, S):
    wall(g, 1180, 230, 260, 720, a=S.p(t, 0, 1.0))
    g.label("wall", 1310, 990, ORANGE, 26, S.p(t, 0, 1.0))
    reach = ease_in_out((t - 0.4) / 2.2)
    shake = 0
    if S.s(1) < t < S.s(1) + 0.5:
        shake = 4 * math.sin((t - S.s(1)) * 60) * (1 - (t - S.s(1)) / 0.5)
    tip = lerp(520, 1178, reach) + shake
    arm_hand(g, tip, 600, 1.1, S.p(t, 0, 0.8))
    g.label("your hand", tip - 380, 740, CYAN, 26, S.p(t, 0, 1.2))
    pa = S.p(t, 1, 0.6)
    if pa > 0:
        for k, yy in enumerate((470, 600, 720)):
            g.arrow(tip - 230, yy, tip - 140 + 60 * pa, yy, CYAN, 3, pa * 0.9)
            g.arrow(1390, yy, 1390 - 150 * pa, yy, PINK, 3, pa)
        g.label("push", tip - 200, 430, CYAN, 26, pa)
        g.label("pushes back", 1560, 610, PINK, 28, pa, align="left")
    q = S.p(t, 2, 1.0)
    g.label("completely ordinary", CX, 1010, GREY, 26, q)


def zoom_atoms(g, t, S):
    z = ease_in_out(t / 2.5)
    # magnifier circle growing from contact point
    R = lerp(40, 470, z)
    cx, cy = lerp(1180, CX, z), lerp(600, CY, z)
    g.circle(cx, cy, R, WHITE, 2, 0.7)
    empt = S.p(t, 2, 1.5)
    for i in range(7):
        for j in range(7):
            x = cx + (i - 3) * R * 0.27
            y = cy + (j - 3) * R * 0.27
            if math.dist((x, y), (cx, cy)) > R * 0.93:
                continue
            left = i < 3 or (i == 3 and j % 2 == 0)
            c = CYAN if left else ORANGE
            atom_cloud(g, x, y, R * 0.13 * (1 - 0.55 * empt), t, z * (1 - 0.4 * empt), c=c, seed=i * 7 + j, dots=6)
    g.label("your hand", cx - R * 0.5, cy + R + 50, CYAN, 26, S.p(t, 1, 0.8))
    g.label("the wall", cx + R * 0.5, cy + R + 50, ORANGE, 26, S.p(t, 1, 0.8))
    if empt > 0:
        g.text("almost completely empty", cx, cy + 12, 44, WHITE, empt, weight=600, glow=0.5)


def salt_grain(g, t, S):
    a = S.p(t, 0, 0.8)
    shrink = ease_in_out((t - S.s(1) - 1.5) / 3.0)
    # person made of dots collapsing
    r = random.Random(3)
    px, py = 700, 600
    for k in range(260):
        u = r.random()
        if u < 0.15:
            ang = r.uniform(0, 6.28); x0, y0 = px + 45 * math.cos(ang), py - 230 + 45 * math.sin(ang)
        elif u < 0.6:
            x0, y0 = px + r.uniform(-30, 30), py + r.uniform(-180, 60)
        elif u < 0.8:
            s_ = r.choice((-1, 1)); v = r.random(); x0, y0 = px + s_ * v * 110, py - 150 + v * 120
        else:
            s_ = r.choice((-1, 1)); v = r.random(); x0, y0 = px + s_ * v * 60, py + 60 + v * 220
        x = lerp(x0, px, shrink); y = lerp(y0, py, shrink)
        g.fill_circle(x, y, 2.4 * (1 - shrink) + 0.6, CYAN, a * (1 - 0.6 * shrink))
    g.label("your body", px, 920, CYAN, 26, a * (1 - shrink))
    if shrink > 0.9:
        g.glow_dot(px, py, 1.5, CYAN, 1.0, halo=6)
        g.label("you, without the empty space", px, py + 70, CYAN, 26, ramp(t, S.s(1) + 4.3, 0.6))
    sa = S.p(t, 1, 1.0, off=2.0)
    # salt grain: a small cube
    sugar_cube(g, 1260, 560, 60, sa, WHITE)
    g.label("a grain of salt", 1260, 700, WHITE, 26, sa)
    q = S.p(t, 2, 0.6)
    if q > 0:
        g.circle(px, py, lerp(120, 26, q), PINK, 2, q)
        g.label("too small to see", px, py - 90, PINK, 30, q)


def sugar_cube_scene(g, t, S):
    earth(g, 560, CY, 210, S.p(t, 0, 1), t)
    g.label("8,000,000,000 people", 560, CY + 290, CYAN, 28, S.p(t, 0, 1))
    flow = clamp((t - 1.5) / (S.dur - 3))
    r = random.Random(9)
    for k in range(120):
        ph = (k / 120 + t * 0.25) % 1.0
        if ph > flow * 1.2:
            continue
        ang = r.uniform(0, 6.28)
        sx, sy = 560 + 180 * math.cos(ang), CY + 180 * math.sin(ang)
        x, y = lerp(sx, 1330, ph), lerp(sy, CY, ph) - math.sin(ph * math.pi) * 120
        g.fill_circle(x, y, 2.2, CYAN, 0.8 * (1 - ph))
    ca = ramp(t, 1.5, 1.2)
    sugar_cube(g, 1330, CY - 20, 85, ca, WHITE)
    g.radial(1330, CY, 200, WHITE, 0.15 * ca * flow)
    g.label("all of us", 1330, CY + 150, WHITE, 28, ca)
    g.label("≈ one sugar cube", 1330, CY + 190, GOLD, 30, ramp(t, S.dur - 3.5, 0.8))


def questions(g, t, S):
    a = S.p(t, 0, 0.8)
    g.text("nothing", 640, 430, 56, CYAN, a, weight=600)
    g.text("+", 860, 430, 56, GREY, a)
    g.text("nothing", 1080, 430, 56, ORANGE, a, weight=600)
    g.text("= ?", 1300, 430, 56, PINK, S.p(t, 0, 0.8, off=3.0), weight=600, glow=0.6)
    items = [("hand stops?", 1), ("don't sink through the floor?", 2), ("chair doesn't swallow you?", 3)]
    for k, (txt, i) in enumerate(items):
        p = S.p(t, i, 0.6)
        x = 420 + k * 540
        y = 720
        if k == 0:
            wall(g, x + 40, y - 90, 40, 180, p)
            arm_hand(g, x + 38, y, 0.4, p)
        elif k == 1:
            stick(g, x, y + 80, 0.8, CYAN, p)
            g.line(x - 120, y + 82, x + 120, y + 82, ORANGE, 3, p)
        else:
            stick(g, x - 20, y + 80, 0.8, CYAN, p, sit=True)
            chair(g, x - 25, y + 80, 0.8, GOLD, p)
        g.label(txt, x, y + 150, WHITE, 26, p)
        g.text("?", x + 110, y - 70, 60, PINK, p, weight=600, glow=0.5)


def school_answer(g, t, S):
    a = S.p(t, 0, 0.8)
    sep = lerp(90, 220, S.p(t, 0, 1.6, off=1.5))
    for s_ in (-1, 1):
        x = CX + s_ * sep
        electron(g, x, 520, 12, a)
        g.text("−", x, 480, 34, CYAN, a)
        g.arrow(x + s_ * 30, 520, x + s_ * 130, 520, PINK, 3, S.p(t, 0, 0.6, off=1.5))
    g.label("electrons repel", CX, 640, PINK, 30, S.p(t, 0, 0.6, off=1.5))
    p = S.p(t, 1, 1.2)
    bar(g, 760, 800, 400, 0.5 * p, GOLD, S.p(t, 1, 0.5), label="the whole truth", value=f"{int(50 * p)}%")
    g.label("only part of the story", CX, 870, GOLD, 26, ramp(t, S.s(1) + 1.8, 0.6))


def teaser(g, t, S):
    g.text("one strange rule", CX, 300, 64, VIOLET, S.p(t, 0, 1.0), weight=600, glow=0.7)
    x0 = [500, 960, 1420]
    p1, p2, p3 = S.p(t, 1, 0.8), S.p(t, 2, 0.8), S.p(t, 3, 0.8)
    if p1:
        sun(g, x0[0], 600, 70 - 10 * math.sin(t), t, p1, ORANGE)
        g.label("holds up dying stars", x0[0], 760, ORANGE, 26, p1)
    if p2:
        arm_hand(g, x0[1] - 10, 600, 0.35, p2)
        g.line(x0[1] + 10, 540, x0[1] + 10, 660, ORANGE, 3, p2)
        g.label("you've never touched anything", x0[1], 760, CYAN, 26, p2)
    if p3:
        sugar_cube(g, x0[2], 580, 60, p3, GOLD)
        g.label("why matter takes up space", x0[2], 760, GOLD, 26, p3)
    for k, p in enumerate((p1, p2, p3)):
        if p:
            g.line(CX, 330, x0[k], 500, VIOLET, 1.5, p * 0.4, glow=0)


def promise(g, t, S):
    steps = ["atoms", "electrons", "the rule", "stars", "your hand"]
    a = S.p(t, 0, 0.8)
    prog = clamp((t - S.s(0)) / max(1, S.e(1) - S.s(0)))
    x0, x1, y = 360, 1560, 560
    g.line(x0, y, x1, y, DIM, 2, a, glow=0)
    g.line(x0, y, lerp(x0, x1, prog), y, CYAN, 3, a)
    for k, s_ in enumerate(steps):
        x = lerp(x0, x1, k / 4)
        on = prog >= k / 4 - 0.01
        g.circle(x, y, 14, CYAN if on else GREY, 2.5, a, fill=CYAN if on else None, fill_a=0.5 if on else 0)
        g.label(s_, x, y + 60, WHITE if on else GREY, 26, a)
    p = S.p(t, 2, 0.8)
    if p:
        g.rect(CX - 8, 700, 16, 200, GOLD, 2.5, p, fill=GOLD, fill_a=0.3)
        for k in range(5):
            yy = 720 + k * 40
            ph = ((t - S.s(2)) * 1.2 + k * 0.2) % 1.0
            g.glow_dot(lerp(CX - 400, CX - 20, ph), yy, 4, PINK, p)
        g.label("gold", CX + 50, 810, GOLD, 26, p, align="left")


def electron_1897(g, t, S):
    a = S.p(t, 0, 0.8)
    g.text("inside an atom?", CX, 360, 56, WHITE, a * (1 - S.p(t, 1, 0.5)), weight=600)
    g.circle(CX, 600, 170, GREY, 2, a * (1 - S.p(t, 1, 0.5)))
    g.text("?", CX, 640, 120, GREY, a * (1 - S.p(t, 1, 0.5)), weight=600)
    p = S.p(t, 1, 0.8)
    if p:
        year(g, "1897", 620, 470, p, "electron discovered")
        electron(g, 620, 680, 14, p)
        g.text("−", 620, 640, 40, CYAN, p)
        g.label("negative charge", 620, 760, CYAN, 26, p)
    q = S.p(t, 2, 0.8)
    if q:
        g.text("+ ?", 1300, 500, 90, PINK, q, weight=600, glow=0.6)
        g.label("something positive to balance it", 1300, 580, PINK, 26, q)
        g.line(1100, 720, 1500, 720 + 0 * q, WHITE, 3, q)
        g.poly([(1280, 760), (1300, 720), (1320, 760)], WHITE, 3, q, close=True)
        g.label("neutral overall", 1300, 800, WHITE, 26, q)


def plum_pudding(g, t, S):
    a = S.p(t, 0, 0.8)
    g.text("the plum pudding model", CX, 260, 44, PINK, a, weight=600)
    pudding(g, CX, 600, 230 * back_out(S.p(t, 1, 1.0)), t, S.p(t, 1, 0.8))
    p = S.p(t, 1, 0.8, off=2)
    g.label("soft positive 'pudding'", CX + 330, 520, PINK, 26, p, align="left")
    g.label("electrons like raisins", CX + 330, 700, CYAN, 26, p, align="left")
    q = S.p(t, 2, 0.6)
    if q:
        g.label("solid, all the way through", CX, 900, WHITE, 30, q)


def manchester_1909(g, t, S):
    a = S.p(t, 0, 0.8)
    fade1 = 1 - S.p(t, 1, 0.6)
    if fade1 > 0:
        year(g, "1909", CX, 330, a * fade1, "Manchester")
        names = ["Geiger", "Marsden", "Rutherford"]
        for k, n in enumerate(names):
            x = 620 + k * 340
            p = S.p(t, 0, 0.6, off=2.0 + k * 0.9)
            stick(g, x, 830, 1.0, GOLD if k == 2 else CYAN, p * fade1)
            g.label(n, x, 880, GOLD if k == 2 else CYAN, 28, p * fade1)
    p = S.p(t, 1, 0.8)
    if p:
        g.rect(1150, 300, 18, 520, GOLD, 2.5, p, fill=GOLD, fill_a=0.35)
        g.label("gold foil", 1159, 870, GOLD, 28, p)
        zp = S.p(t, 1, 0.8, off=1.5)
        g.circle(1500, 560, 170, WHITE, 2, zp)
        g.line(1168, 560, 1330, 560, WHITE, 1.2, zp * 0.6, glow=0)
        for i in range(6):
            for j in range(7):
                x = 1430 + i * 28
                y = 470 + j * 28
                if math.dist((x, y), (1500, 560)) < 160:
                    g.fill_circle(x, y, 8, GOLD, zp * 0.6)
        g.label("a few hundred atoms thick", 1500, 770, WHITE, 24, zp)
    q = S.p(t, 2, 0.8)
    if q:
        g.rect(300, 500, 110, 120, GREY, 2.5, q)
        g.text("☢", 355, 578, 50, ORANGE, q)
        g.label("radioactive source", 355, 670, GREY, 24, q)
        for k in range(10):
            ph = ((t - S.s(2)) * 1.4 + k / 10) % 1.0
            g.glow_dot(lerp(420, 1140, ph), 560 + (k % 3 - 1) * 12, 4, PINK, q)
        g.label("alpha particles · ~15,000 km/s", 780, 480, PINK, 26, q)


def _foil_setup(g, t, a):
    g.rect(240, 520, 100, 100, GREY, 2.5, a)
    g.label("source", 290, 670, GREY, 22, a)
    g.rect(951, 330, 18, 460, GOLD, 2.5, a, fill=GOLD, fill_a=0.3)
    g.label("gold foil", 960, 840, GOLD, 24, a)
    g.arc(960, 570, 520, -60, 60, CYAN, 2, a * 0.6)
    g.arc(960, 570, 520, 120, 240, CYAN, 2, a * 0.35)
    g.label("detector screen", 1520, 860, CYAN, 22, a)


def foil_pass(g, t, S):
    a = S.p(t, 0, 0.8)
    _foil_setup(g, t, a)
    r = random.Random(1)
    n = 40
    hits = 0
    for k in range(n):
        off = r.uniform(-12, 12)
        defl = r.gauss(0, 4)
        ph = ((t * 0.55) + k / n) % 1.0
        x = lerp(345, 1470, ph)
        y = 570 + off + (max(0, x - 960) * math.tan(math.radians(defl)))
        g.glow_dot(x, y, 3.5, PINK, a * 0.9)
    cnt = int(clamp(t / max(1, S.dur)) * 7999)
    p = S.p(t, 1, 0.8)
    g.label("passed straight through", 1450, 330, PINK, 28, p, align="center")
    g.text(f"{cnt:,}", 1450, 290, 44, WHITE, p, weight=600)


def foil_bounce(g, t, S):
    a = 1.0
    _foil_setup(g, t, a)
    r = random.Random(1)
    for k in range(40):
        off = r.uniform(-12, 12)
        ph = ((t * 0.55) + k / 40) % 1.0
        g.glow_dot(lerp(345, 1470, ph), 570 + off, 3.5, PINK, 0.35)
    tb = S.s(1)
    u = (t - tb) / 1.6
    if 0 <= u:
        if u < 0.5:
            x, y = lerp(345, 955, u / 0.5), 566
        else:
            v = min(1, (u - 0.5) / 0.5)
            x, y = lerp(955, 520, v), lerp(566, 380, v)
        g.glow_dot(x, y, 7, GOLD, 1.0, halo=5)
        if u > 0.5:
            g.radial(955, 566, 90, WHITE, 0.6 * max(0, 1 - (u - 0.5) * 2))
            g.partial([(955, 566), (520, 380)], min(1, (u - 0.5) * 2), c=GOLD, w=2, a=0.5)
    p = S.p(t, 1, 0.6)
    g.text("1 in 8,000", 1450, 300, 56, GOLD, p, weight=600, glow=0.6)
    g.label("bounced back", 1450, 345, GOLD, 26, p)
    q = S.p(t, 2, 0.6)
    g.label("came flying back towards the source", 600, 300, WHITE, 26, q)


def tissue_paper(g, t, S):
    a = S.p(t, 0, 0.8)
    stick(g, 300, 820, 1.2, GOLD, a)
    g.label("Rutherford", 300, 880, GOLD, 26, a)
    g.text("!", 340, 580, 60, GOLD, a * (0.6 + 0.4 * math.sin(t * 8)), weight=700)
    p = S.p(t, 1, 0.6)
    if p:
        # tissue paper: wavy vertical line
        pts = [(1300 + 6 * math.sin(y / 30 + t * 2), y) for y in range(380, 780, 10)]
        g.poly(pts, WHITE, 2, p * 0.8)
        g.label("tissue paper", 1300, 830, WHITE, 24, p)
        g.rect(560, 545, 70, 70, GREY, 3, p)
        g.label("artillery", 595, 660, GREY, 22, p)
        u = (t - S.s(1) - 2.5) / 3.0
        if u > 0:
            if u < 0.5:
                x = lerp(640, 1290, u / 0.5); dirr = 1
            else:
                x = lerp(1290, 380, min(1, (u - 0.5) / 0.5)); dirr = -1
            g.ellipse(x, 580, 40, 14, GOLD, 3, 1.0, fill=GOLD, fill_a=0.3)
            g.line(x - dirr * 40, 580, x - dirr * 120, 580, GOLD, 2, 0.4)
            if u > 0.5:
                g.radial(1295, 580, 120, WHITE, 0.6 * max(0, 1 - (u - 0.5) * 3))
        g.label("…and it came back and hit you", CX, 960, PINK, 30, ramp(t, S.s(1) + 5.5, 0.6))


def nucleus_reveal(g, t, S):
    a = S.p(t, 0, 0.8)
    year(g, "1911", CX, 330, a * (1 - S.p(t, 1, 0.5)))
    p = S.p(t, 1, 1.0)
    cx, cy = CX, 600
    if p:
        nucleus(g, cx, cy, 8 * back_out(p), p)
        g.label("almost all the mass", cx + 60, cy - 60, GOLD, 26, p, align="left")
        g.label("all the positive charge", cx + 60, cy - 25, GOLD, 26, p, align="left")
        g.label("nucleus", cx, cy + 60, GOLD, 30, S.p(t, 2, 0.6))
    q = S.p(t, 3, 1.0)
    if q:
        g.circle(cx, cy, 380 * q, CYAN, 1.5, q * 0.4)
        for k in range(3):
            ang = t * 0.4 + k * 2.1
            electron(g, cx + 360 * math.cos(ang), cy + 360 * math.sin(ang), 6, q)
        g.label("empty space", cx - 210, cy + 180, GREY, 26, q)
    w = S.p(t, 4, 0.5)
    if w:
        for k in range(9):
            yy = cy - 300 + k * 75
            ph = ((t - S.s(4)) * 0.5 + k * 0.13) % 1.0
            x = lerp(cx - 700, cx + 700, ph)
            dy = yy - cy
            if abs(dy) < 40:
                # close approach: deflect strongly
                if x > cx:
                    back = (x - cx)
                    g.glow_dot(cx - back * 0.8, cy + math.copysign(1, dy or 1) * (30 + back * 0.6), 4, PINK, w)
                    continue
            defl = 0 if x < cx else (x - cx) * 2000 / (dy * dy + 400) * math.copysign(1, dy)
            g.glow_dot(x, yy + defl, 4, PINK, w)
