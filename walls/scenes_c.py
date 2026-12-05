"""Scenes: never touching, dying stars, neutrinos, tunnelling, recap, outro."""
import math
import random

from engine import *  # noqa
from elements import *  # noqa

CX, CY = W / 2, 590


def never_touch(g, t, S):
    a = S.p(t, 0, 0.8)
    f3 = 1 - S.p(t, 3, 0.5)
    for j in range(4):
        y = 360 + j * 130
        for i in range(3):
            atom_cloud(g, 330 + i * 170, y, 80, t, a * f3, c=CYAN, seed=i + j * 3, dots=8, nr=5)
            atom_cloud(g, 1250 + i * 170, y, 80, t, a * f3, c=ORANGE, seed=40 + i + j * 3, dots=8, nr=5)
    g.label("your hand", 500, 900, CYAN, 26, a * f3)
    g.label("the wall", 1420, 900, ORANGE, 26, a * f3)
    p = S.p(t, 1, 0.8)
    if p:
        g.dashed(670, 750, 1250, 750, GOLD, 2, p * f3)
        g.arrow(900, 750, 670, 750, GOLD, 2, p * f3)
        g.arrow(1020, 750, 1250, 750, GOLD, 2, p * f3)
        g.label("nuclei never meet", CX, 800, GOLD, 28, p * f3)
    q = S.p(t, 2, 0.8)
    if q:
        for y in (360, 490, 620):
            g.ellipse(CX, y, 160, 50, VIOLET, 2, q * f3, fill=VIOLET, fill_a=0.15)
        g.label("electron clouds pushing", CX, 290, VIOLET, 26, q * f3)
    r = S.p(t, 3, 0.8)
    if r:
        arm_hand(g, 900, 650, 0.7, r)
        g.line(905, 520, 905, 780, ORANGE, 3, r)
        pts = [(780 - k * 14, 640 + 30 * math.sin(k * 0.9)) for k in range(26)]
        g.partial(pts, S.p(t, 3, 1.5, off=0.6), c=PINK, w=2.5, a=r)
        # brain
        g.ellipse(300, 420, 120, 85, PINK, 2.5, r)
        g.poly([(220, 410), (260, 380), (300, 420), (340, 380), (380, 410)], PINK, 1.5, r * 0.7)
        g.partial([(430, 640), (330, 520)], S.p(t, 3, 0.8, off=2.0), c=PINK, w=2.5, a=r)
        g.text("SOLID", 300, 300, 44, WHITE, S.p(t, 3, 0.5, off=2.8), weight=700, glow=0.6)


def touch_meaning(g, t, S):
    a = S.p(t, 0, 0.8)
    g.text("have you ever touched anything?", CX, 330, 50, WHITE, a, weight=600)
    for k, (title, ans, c, ok) in enumerate([("atoms meeting atoms", "never", PINK, False),
                                             ("electron clouds pressing", "always", CYAN, True)]):
        p = S.p(t, 1 + k, 0.7)
        x = 620 + k * 680
        g.rect(x - 280, 450, 560, 400, c, 2.5, p, r=24, fill=c, fill_a=0.05)
        g.label(title, x, 520, c, 30, p)
        if ok:
            atom_cloud(g, x - 70, 660, 80, t, p, c=CYAN, seed=1, dots=20)
            atom_cloud(g, x + 70, 660, 80, t, p, c=ORANGE, seed=2, dots=20)
            check(g, x, 790, 1.2, GREEN, p, S.p(t, 2, 0.6, off=0.8))
        else:
            nucleus(g, x - 40, 660, 10, p)
            nucleus(g, x + 40, 660, 10, p)
            cross(g, x, 790, 1.0, PINK, p, S.p(t, 1, 0.6, off=0.8))
        g.text(ans, x, 760, 46, c, S.p(t, 1 + k, 0.6, off=1.5), weight=600, glow=0.5)


def chair_hover(g, t, S):
    a = S.p(t, 0, 0.8)
    stick(g, 760, 800, 1.6, CYAN, a, sit=True)
    chair(g, 754, 800, 1.6, GOLD, a)
    g.line(500, 802, 1050, 802, GREY, 2, a)
    p = S.p(t, 1, 0.8)
    if p:
        g.circle(890, 688, 50, WHITE, 2, p)
        g.line(925, 655, 1180, 430, WHITE, 1.5, p * 0.6, glow=0)
        g.circle(1360, 430, 220, WHITE, 2, p)
        g.label("zoom", 1360, 690, GREY, 24, p)
        for i in range(6):
            x = 1200 + i * 64
            g.glow_dot(x, 380 + 6 * math.sin(t * 3 + i), 5, CYAN, p)
            g.glow_dot(x, 500, 5, GOLD, p)
            g.arrow(x, 485, x, 405 + 6 * math.sin(t * 3 + i), VIOLET, 2, S.p(t, 2, 0.6))
        g.label("you", 1360, 330, CYAN, 22, p)
        g.label("chair", 1360, 550, GOLD, 22, p)
    g.label("held up by trillions of electrons", CX, 960, VIOLET, 30, S.p(t, 2, 0.6))


def push_harder(g, t, S):
    a = S.p(t, 0, 0.8)
    gx, gy = 760, 640
    g.arc(gx, gy, 220, 180, 360, GREY, 3, a)
    g.arc(gx, gy, 220, 315, 360, RED, 5, a)
    lvl = 0.15 + 0.85 * S.p(t, 1, 3.0, fn=ease_in_out)
    ang = math.radians(180 + 180 * lvl) + 0.03 * math.sin(t * 40) * lvl
    g.line(gx, gy, gx + 190 * math.cos(ang), gy + 190 * math.sin(ang), WHITE, 4, a)
    g.fill_circle(gx, gy, 10, WHITE, a)
    g.label("pressure", gx, gy + 60, WHITE, 28, a)
    q = S.p(t, 2, 0.8)
    if q:
        sun(g, 1360, 600, 110 * (1 - 0.2 * S.p(t, 2, 3.0)), t, q, ORANGE)
        g.label("inside dying stars", 1360, 820, ORANGE, 28, q)


def star_balance(g, t, S):
    a = S.p(t, 0, 0.8)
    shrink = S.p(t, 2, 4.0, off=1.5, fn=ease_in_out)
    R = 220 * (1 - 0.35 * shrink)
    sun(g, CX, 600, R, t, a)
    p = S.p(t, 1, 0.8)
    if p:
        for k in range(8):
            ang = k * math.pi / 4 + 0.2
            cx_, cy_ = math.cos(ang), math.sin(ang)
            gin = 1 + 0.6 * shrink
            g.arrow(CX + cx_ * (R + 150), 600 + cy_ * (R + 150), CX + cx_ * (R + 150 - 90 * gin), 600 + cy_ * (R + 150 - 90 * gin), WHITE, 3, p)
            out = 1 - shrink
            if out > 0.05:
                g.arrow(CX + cx_ * (R - 20), 600 + cy_ * (R - 20), CX + cx_ * (R - 20 + 70 * out), 600 + cy_ * (R - 20 + 70 * out), GOLD, 3, p)
        g.label("gravity pulls in", 1460, 420, WHITE, 28, p, align="left")
        g.label("fusion pushes out", 1460, 470, GOLD, 28, p, align="left")
    q = S.p(t, 2, 0.6)
    if q:
        bar(g, 300, 930, 400, 1 - S.p(t, 2, 2.5), GOLD, q, label=None)
        g.label("fuel", 300, 900, GOLD, 24, q, align="left")


def white_dwarf(g, t, S):
    a = S.p(t, 0, 0.8)
    col_ = S.p(t, 0, 3.0, fn=ease_in_out)
    R = lerp(220, 70, col_)
    x = lerp(CX, 700, S.p(t, 3, 1.2, fn=ease_in_out))
    g.radial(x, 600, R * 2.2, WHITE, 0.3 * a)
    g.circle(x, 600, R, WHITE, 2.5, a, fill=(200, 220, 255), fill_a=0.25)
    for k in range(int(30 * col_)):
        r_ = random.Random(k)
        ang, rr = r_.uniform(0, 6.28), R * math.sqrt(r_.random())
        g.fill_circle(x + rr * math.cos(ang), 600 + rr * math.sin(ang), 2, CYAN, a * 0.8)
    p = S.p(t, 2, 0.8)
    if p:
        for k in range(8):
            ang = k * math.pi / 4
            g.arrow(x + math.cos(ang) * R * 0.7, 600 + math.sin(ang) * R * 0.7, x + math.cos(ang) * (R + 60),
                    600 + math.sin(ang) * (R + 60), VIOLET, 3, p)
        g.label("electrons refuse to share → push back", CX, 930, VIOLET, 28, p * (1 - S.p(t, 3, 0.4)))
    q = S.p(t, 3, 0.8)
    if q:
        g.label("white dwarf", 700, 760, WHITE, 30, q)
        g.label("~ mass of the Sun", 700, 800, GREY, 24, q)
        earth(g, 1220, 600, 72, q, t)
        g.label("Earth", 1220, 760, CYAN, 30, q)
        g.label("same size", 960, 600, GREY, 24, q)
    r = S.p(t, 4, 0.8)
    if r:
        g.label("1 teaspoon ≈ 5 tonnes ≈ an elephant", CX, 930, GOLD, 32, r)


def chandrasekhar(g, t, S):
    a = S.p(t, 0, 0.8)
    f2 = 1 - S.p(t, 2, 0.5)
    if f2 > 0:
        year(g, "1930", CX, 300, a * f2)
        pts = [(320 + k * 13, 720 - 120 * math.sin(k / 100 * math.pi)) for k in range(101)]
        g.dashed(320, 720, 1620, 720, DIM, 1, a * f2)
        g.partial(pts, 1, c=GREY, w=1.5, a=a * f2 * 0.5, glow=0)
        g.glow_dot(320, 720, 6, ORANGE, a * f2); g.label("India", 320, 770, ORANGE, 26, a * f2)
        g.glow_dot(1620, 720, 6, CYAN, a * f2); g.label("England", 1620, 770, CYAN, 26, a * f2)
        u = clamp(t / max(1, S.s(2)))
        k = int(u * 100)
        sx, sy = pts[k]
        g.poly([(sx - 40, sy - 10), (sx + 40, sy - 10), (sx + 25, sy + 12), (sx - 25, sy + 12)], WHITE, 2.5, a * f2, close=True)
        g.line(sx, sy - 10, sx, sy - 60, WHITE, 2, a * f2)
        g.poly([(sx, sy - 58), (sx + 26, sy - 24), (sx, sy - 24)], WHITE, 2, a * f2, close=True)
        g.label("Subrahmanyan Chandrasekhar, 19", CX, 900, GOLD, 30, a * f2)
    p = S.p(t, 2, 0.8)
    if p:
        ox, oy = 420, 820
        g.arrow(ox, oy, ox + 1080, oy, WHITE, 2, p, glow=0.3)
        g.label("mass of the dead star's core (in Suns)", ox + 1080, oy + 85, WHITE, 24, p, align="right")
        for m in range(4):
            g.label(str(m), ox + m * 330, oy + 40, GREY, 22, p)
        lx = ox + 1.4 * 330
        g.line(lx, oy, lx, 330, PINK, 3, p)
        g.text("1.4", lx, 310, 54, PINK, p, weight=600, glow=0.6)
        g.label("the Chandrasekhar limit", lx, 240, PINK, 26, S.p(t, 3, 0.6))
        g.rect(ox, 420, lx - ox - 10, 360, GREEN, 1.5, p * 0.6, fill=GREEN, fill_a=0.06)
        g.label("electrons hold it up", (ox + lx) / 2, 610, GREEN, 26, S.p(t, 3, 0.6))
        g.rect(lx + 10, 420, ox + 1060 - lx - 10, 360, PINK, 1.5, S.p(t, 3, 0.6) * 0.6, fill=PINK, fill_a=0.06)
        g.label("they can't", (lx + ox + 1060) / 2, 610, PINK, 26, S.p(t, 3, 0.6))
    q = S.p(t, 4, 0.8)
    if q:
        g.circle(1640, 300, 60, GOLD, 3, q, fill=GOLD, fill_a=0.15)
        g.label("Nobel Prize", 1640, 395, GOLD, 24, q)
        g.label("1983", 1640, 312, GOLD, 30, q)


def neutron_star(g, t, S):
    a = S.p(t, 0, 0.8)
    f2 = 1 - S.p(t, 2, 0.5)
    if f2 > 0:
        u = S.p(t, 0, 2.5, off=1.0, fn=ease_in_out)
        electron(g, lerp(700, 940, u), 560, 10, a * f2 * (1 - u))
        g.text("e⁻", lerp(700, 940, u), 520, 30, CYAN, a * f2 * (1 - u))
        g.glow_dot(lerp(1220, 980, u), 560, 14, PINK, a * f2 * (1 - u))
        g.text("p⁺", lerp(1220, 980, u), 520, 30, PINK, a * f2 * (1 - u))
        g.glow_dot(CX, 560, 16, GREY, a * f2 * u, halo=3)
        g.label("neutron", CX, 630, WHITE, 28, a * f2 * u)
        g.label("the empty space is squeezed out", CX, 800, WHITE, 30, S.p(t, 1, 0.6) * f2)
    p = S.p(t, 2, 0.8)
    f4 = 1 - S.p(t, 4, 0.5)
    if p:
        g.radial(700, 600, 220, VIOLET, 0.6 * p)
        g.glow_dot(700, 600, 60, mix(VIOLET, WHITE, 0.5), p, halo=2.2)
        g.label("neutron star", 700, 780, VIOLET, 30, p)
        g.label("> 1 Sun of mass · ~20 km across", 700, 820, GREY, 24, p)
        cp = S.p(t, 2, 0.8, off=3.5) * f4
        bx = 1150
        for k, (w_, h_) in enumerate([(50, 120), (40, 180), (60, 90), (45, 230), (55, 140), (40, 100), (60, 170)]):
            g.rect(bx, 700 - h_, w_, h_, CYAN, 2, cp)
            bx += w_ + 8
        g.line(1130, 700, bx + 20, 700, CYAN, 2, cp)
        g.label("the size of a city", 1300, 760, CYAN, 26, cp)
    q = S.p(t, 3, 0.8)
    if q:
        g.label("1 teaspoon ≈ billions of tonnes", 1300, 400, GOLD, 32, q * f4)
    r = S.p(t, 4, 0.8)
    if r:
        for k in range(3):
            y = 520 + k * 100
            g.rect(1200, y - 35, 90, 70, WHITE, 2, r, r=6)
            g.glow_dot(1230, y, 7, GREY, r, halo=2.5)
            g.glow_dot(1262, y, 7, GREY, r, halo=2.5)
        g.label("neutrons obey Pauli too", 1245, 860, VIOLET, 28, r)


def sugar_callback(g, t, S):
    a = S.p(t, 0, 0.8)
    f2 = 1 - S.p(t, 2, 0.5)
    sugar_cube(g, 640, 580, 90, a * f2)
    g.label("the sugar cube", 640, 760, WHITE, 26, a * f2)
    g.text("=", CX, 610, 70, GREY, a * f2)
    g.radial(1280, 600, 200, VIOLET, 0.5 * a * f2)
    g.glow_dot(1280, 600, 55, mix(VIOLET, WHITE, 0.5), a * f2, halo=2.2)
    g.label("matter without the emptiness", 1280, 760, VIOLET, 26, S.p(t, 1, 0.6) * f2)
    p = S.p(t, 2, 1.0)
    if p:
        black_hole(g, CX, 600, 110 * back_out(p), t, p)
        g.label("black hole", CX, 860, ORANGE, 32, p)


def glass_light(g, t, S):
    a = S.p(t, 0, 0.8)
    g.rect(940, 280, 40, 620, CYAN, 2.5, a, fill=CYAN, fill_a=0.10)
    g.label("glass", 960, 950, CYAN, 26, a)
    for k in range(14):
        ph = (t * 0.45 + k / 14) % 1.0
        y = 320 + (k * 41) % 560
        g.glow_dot(lerp(300, 1650, ph), y, 4, GOLD, a)
    g.label("visible light passes straight through", CX, 230, GOLD, 28, S.p(t, 1, 0.6))


def neutrinos(g, t, S):
    a = S.p(t, 0, 0.8)
    sun(g, 160, 600, 90, t, a)
    g.label("the Sun", 160, 760, GOLD, 26, a)
    r = random.Random(5)
    streams = [(r.uniform(330, 1000), r.random()) for _ in range(70)]
    for k, (y, ph0) in enumerate(streams):
        ph = (t * 0.35 + ph0) % 1.0
        g.fill_circle(lerp(260, 1850, ph), y, 2.2, mix(GREEN, WHITE, 0.3), a * 0.8)
    f2 = 1 - S.p(t, 2, 0.5)
    p = S.p(t, 1, 0.8)
    stick(g, 900, 850, 2.0, CYAN, p * f2)
    if p:
        g.text("60,000,000,000", 1400, 360, 54, GREEN, p * f2, weight=600, glow=0.5)
        g.label("per cm² of your body, every second", 1400, 410, WHITE, 26, p * f2)
    q = S.p(t, 2, 0.8)
    if q:
        earth(g, 1100, 640, 260, q, t)
        g.label("straight through the entire Earth", 1100, 970, GREEN, 28, q)
    s3 = S.p(t, 3, 0.6)
    if s3:
        g.label("no electric charge → electron clouds mean nothing", CX, 280, WHITE, 28, s3 * (1 - S.p(t, 4, 0.4)))
        g.label("for a neutrino, a wall is almost empty", CX, 280, GREEN, 30, S.p(t, 4, 0.6))


def who_asks(g, t, S):
    a = S.p(t, 0, 0.8)
    wall(g, 900, 300, 120, 560, a)
    rows = [(420, CYAN, "your hand", False), (600, GOLD, "light", False), (780, GREEN, "neutrino", True)]
    for k, (y, c, name, through) in enumerate(rows):
        p = clamp((t - 0.6 - k * 0.7) / 0.5)
        ph = ((t - 0.6 - k * 0.7) * 0.4) % 1.0
        x = lerp(300, 1650, ph)
        if not through:
            x = min(x, 880)
        g.glow_dot(x, y, 8, c, p)
        g.label(name, 230, y + 8, c, 28, p, align="right")
        if through:
            check(g, 1120, y, 1.0, GREEN, p, p)
            g.label("passes", 1180, y + 8, GREEN, 24, p, align="left")
        else:
            cross(g, 1120, y, 0.8, PINK, p, p)
            g.label("stopped", 1180, y + 8, PINK, 24, p, align="left")
    g.text("solid depends on who's asking", CX, 970, 42, WHITE, S.p(t, 1, 0.6), weight=600, glow=0.4)


def _barrier(g, a, x=960, w=90, top=380, base=820):
    g.poly([(260, base), (x - w / 2, base), (x - w / 2, top), (x + w / 2, top), (x + w / 2, base), (1660, base)], WHITE, 2.5, a)
    g.label("barrier", x, top - 25, WHITE, 24, a)


def tunnel_intro(g, t, S):
    a = S.p(t, 0, 0.8)
    g.text("could you walk through a wall?", CX, 300, 46, WHITE, a * (1 - S.p(t, 1, 0.4)), weight=600)
    p = S.p(t, 1, 0.8)
    if p:
        g.text("quantum tunnelling", CX, 300, 50, VIOLET, p, weight=600, glow=0.6)
        _barrier(g, p)
        ph = ((t - S.s(1)) * 0.25) % 1.0
        cx_ = lerp(380, 860, min(1, ph * 2))
        amp = 1.0
        if ph < 0.5:
            pts = [(cx_ + dx, 760 - 90 * math.exp(-(dx / 60) ** 2) * math.cos(dx / 12 - t * 8)) for dx in range(-160, 161, 4)]
            g.poly(pts, CYAN, 2.5, p)
        else:
            v = (ph - 0.5) * 2
            pts = [(860 - v * 300 + dx, 760 - 70 * math.exp(-(dx / 60) ** 2) * math.cos(dx / 12 - t * 8)) for dx in range(-160, 161, 4)]
            g.poly(pts, CYAN, 2.5, p * (1 - v * 0.3))
            pts2 = [(1060 + v * 380 + dx, 760 - 25 * math.exp(-(dx / 60) ** 2) * math.cos(dx / 12 - t * 8)) for dx in range(-160, 161, 4)]
            g.poly(pts2, VIOLET, 2.5, p)
            g.label("a small chance: on the other side", 1300, 650, VIOLET, 24, S.p(t, 2, 0.6))
        g.label("not enough energy to climb over", 560, 650, CYAN, 24, S.p(t, 2, 0.6))


def tunnel_real(g, t, S):
    a = S.p(t, 0, 0.8)
    g.text("this happens all the time", CX, 300, 46, WHITE, a * (1 - S.p(t, 1, 0.4)), weight=600)
    p = S.p(t, 1, 0.8)
    if p:
        sun(g, 600, 620, 210, t, p)
        u = ((t - S.s(1)) * 0.4) % 1.0
        d = lerp(140, 18, ease_in_out(min(1, u * 1.5)))
        g.glow_dot(600 - d, 620, 12, PINK, p)
        g.glow_dot(600 + d, 620, 12, PINK, p)
        if u > 0.66:
            g.radial(600, 620, 120, WHITE, (1 - (u - 0.66) * 3) * p)
        g.label("protons tunnel close enough to fuse", 600, 900, GOLD, 26, p)
    q = S.p(t, 2, 0.8)
    if q:
        g.rect(1180, 470, 380, 300, CYAN, 2.5, q, r=10)
        for k in range(7):
            g.line(1160, 500 + k * 40, 1180, 500 + k * 40, CYAN, 2, q, glow=0)
            g.line(1560, 500 + k * 40, 1580, 500 + k * 40, CYAN, 2, q, glow=0)
        g.rect(1360, 500, 20, 240, WHITE, 2, q, fill=WHITE, fill_a=0.2)
        for k in range(4):
            ph = ((t - S.s(2)) * 0.6 + k / 4) % 1.0
            x = lerp(1210, 1530, ph)
            g.glow_dot(x, 540 + k * 55, 5, CYAN, q * (0.4 if 1350 < x < 1390 else 1))
        g.label("memory chip", 1370, 830, CYAN, 26, q)


def tunnel_you(g, t, S):
    a = S.p(t, 0, 0.8)
    f3 = 1 - S.p(t, 3, 0.5)
    if f3 > 0:
        ox, oy = 420, 860
        g.arrow(ox, oy, ox + 1100, oy, WHITE, 2, a * f3, glow=0.3)
        g.arrow(ox, oy, ox, oy - 520, WHITE, 2, a * f3, glow=0.3)
        g.label("chance of tunnelling", ox - 20, oy - 530, WHITE, 24, a * f3, align="left")
        g.label("heavier · thicker barrier", ox + 1100, oy + 45, WHITE, 24, a * f3, align="right")
        pts = [(ox + x * 11, oy - 500 * math.exp(-x / 9)) for x in range(100)]
        g.partial(pts, S.p(t, 0, 2.5), c=VIOLET, w=3.5, a=a * f3)
        marks = [(5, "an electron", CYAN, 1), (35, "an atom", GOLD, 0), (60, "a molecule", ORANGE, 0), (98, "you", PINK, 2)]
        for xi, name, c, si in marks:
            pk = S.p(t, si, 0.6, off=1.5 if si == 0 else 0)
            x, y = ox + xi * 11, oy - 500 * math.exp(-xi / 9)
            g.glow_dot(x, y, 7, c, pk * f3)
            g.label(name, x, y - 30, c, 24, pk * f3)
        g.label("octillions of particles, all at once", 1350, 600, PINK, 26, S.p(t, 2, 0.6) * f3)
    p = S.p(t, 3, 0.8)
    if p:
        wall(g, 1150, 330, 100, 520, p)
        cyc = (t * 1.5) % 1.0
        x = lerp(700, 1050, min(1, cyc * 1.5))
        stick(g, x, 850, 1.2, CYAN, p)
        if cyc > 0.66:
            g.radial(1120, 560, 70, PINK, (1 - (cyc - 0.66) * 3) * p)
        n = int(max(0, t - S.s(3)) * 1.5)
        g.text(f"attempts: {n:,}", 520, 400, 40, WHITE, p, weight=600, align="left")
        g.label("one every second since the Big Bang…", 520, 450, GREY, 26, p, align="left")
        g.text("passed through: 0", 520, 520, 40, PINK, S.p(t, 3, 0.5, off=3.0), weight=600, align="left")
    q = S.p(t, 4, 0.6)
    if q:
        g.text("not zero. but never.", CX, 980, 46, VIOLET, q, weight=600, glow=0.5)


def recap(g, t, S):
    items = [("Rutherford: atoms are empty", GOLD, 1),
             ("electrons are clouds", CYAN, 2),
             ("electric force: not enough", PINK, 3),
             ("Pauli: electrons refuse to share", VIOLET, 4),
             ("white dwarfs → neutron stars", ORANGE, 5)]
    a = S.p(t, 0, 0.8)
    g.text("bringing it together", CX, 250, 40, WHITE, a, weight=600)
    for k, (txt, c, si) in enumerate(items):
        p = S.p(t, si, 0.6)
        y = 360 + k * 120
        g.circle(520, y, 24, c, 2.5, p, fill=c, fill_a=0.25)
        g.text(str(k + 1), 520, y + 10, 26, WHITE, p, weight=600)
        g.text(txt, 580, y + 12, 38, c, p, weight=500, align="left")
        if k:
            g.line(520, y - 96, 520, y - 24, DIM, 2, p, glow=0)
        if si == 1 and p:
            nucleus(g, 1500, y, 5, p)
        if si == 2 and p:
            atom_cloud(g, 1500, y, 50, t, p, seed=3, dots=12)
        if si == 4 and p:
            g.rect(1460, y - 30, 80, 60, VIOLET, 2, p, r=6)
            g.arrow(1485, y + 20, 1485, y - 20, CYAN, 2.5, p)
            g.arrow(1515, y - 20, 1515, y + 20, GOLD, 2.5, p)
        if si == 5 and p:
            g.glow_dot(1500, y, 18, VIOLET, p, halo=2.5)


def outro(g, t, S):
    a = S.p(t, 0, 0.8)
    f3 = 1 - S.p(t, 3, 0.6)
    if f3 > 0:
        g.line(500, 760, 1420, 760, GOLD, 3, a * f3)
        g.label("table", 1460, 768, GOLD, 24, a * f3, align="left")
        p = S.p(t, 1, 1.5, fn=ease_in_out)
        hy = lerp(500, 712, p)
        g.poly([(700, hy - 40), (1150, hy - 40), (1220, hy - 10), (1220, hy + 40), (700, hy + 40)], CYAN, 3, a * f3)
        for k in range(4):
            g.line(1100, hy - 20 + k * 18, 1215, hy - 20 + k * 18, CYAN, 1.5, a * f3 * 0.6, glow=0.3)
        q = S.p(t, 2, 0.8)
        if q:
            for i in range(12):
                x = 720 + i * 42
                g.glow_dot(x, hy + 48 + 3 * math.sin(t * 4 + i), 4, CYAN, q)
                g.glow_dot(x + 20, 752, 4, GOLD, q)
            g.label("clouds of almost nothing, obeying a rule", CX, 880, VIOLET, 30, q)
    r = S.p(t, 3, 1.0)
    f4 = 1 - S.p(t, 4, 0.6)
    if r:
        g.text("It's made of rules.", CX, 590, 96, GOLD, r * f4, serif=True, glow=0.6)
    e = S.p(t, 4, 1.0)
    if e:
        draw_logo(g, CX, 520, 1.0, t, e)
        g.text("QUARKLIGHT", CX, 760, 64, WHITE, e, weight=600, spacing=12, glow=0.3)
        g.label("physics, explained simply", CX, 815, CYAN, 28, e)
        press = ramp(t, S.s(4) + 2.5, 0.3)
        g.rect(CX - 140, 870, 280, 70, PINK, 3, e, r=35, fill=PINK, fill_a=0.08 + 0.5 * press)
        g.text("Subscribe" if press < 1 else "Subscribed ✓", CX, 917, 30, WHITE, e, weight=600)


def draw_logo(g, x, y, s, t, a=1.0):
    """Quarklight mark: three quark orbits (cyan/gold/pink) around a bright light core."""
    cols = [CYAN, GOLD, PINK]
    for k in range(3):
        g.ellipse(x, y, 150 * s, 52 * s, cols[k], 4 * s, a, rot=k * 60 + 15)
    for k in range(3):
        rot = math.radians(k * 60 + 15)
        ph = t * 1.2 + k * 2.09
        ex, ey = 150 * s * math.cos(ph), 52 * s * math.sin(ph)
        g.glow_dot(x + ex * math.cos(rot) - ey * math.sin(rot), y + ex * math.sin(rot) + ey * math.cos(rot), 7 * s, cols[k], a)
    g.radial(x, y, 90 * s, WHITE, 0.6 * a)
    g.glow_dot(x, y, 16 * s, WHITE, a, halo=4)
