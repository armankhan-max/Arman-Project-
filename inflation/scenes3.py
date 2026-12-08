"""Debt vs inflation head-to-head, chain reaction, 1970s, 2022, where debt hides, hyperinflations."""
import math

import numpy as np

from engine import scene
from gfx import *  # noqa: F401,F403
from kit import *  # noqa: F401,F403


def mist(cv, x, y, w_, h_, t, c=RED, n=40, a=1.0, seed=2):
    rng = np.random.default_rng(seed)
    px = rng.uniform(-w_ / 2, w_ / 2, n)
    py = rng.uniform(-h_ / 2, h_ / 2, n)
    ph = rng.uniform(0, 6.28, n)
    for i in range(n):
        dot(cv, (x + px[i] + 14 * math.sin(t * 0.7 + ph[i]), y + py[i] + 10 * math.cos(t * 0.6 + ph[i])), 2.2, c,
            a * (0.35 + 0.3 * math.sin(t * 1.5 + ph[i])))


@scene("versus")
def sc_versus(cv, t, S):
    a = fade(t, 0, 0.4)
    la = fade(t, S.w(0, "debt") - 0.3, 0.4)
    ra = fade(t, S.w(0, "inflation") - 0.3, 0.4)
    d = ease_out(prog(t, 0.2, 0.8))
    line(cv, (960, 540 - 380 * d), (960, 540 + 380 * d), (90, 95, 110), 2, a, False)
    text(cv, "DEBT", 480, 560, 110, CYAN, a * la, "xbold", glow=0.6)
    text(cv, "INFLATION", 1440, 560, 110, RED, a * ra, "xbold", glow=0.6)
    va = fade(t, S.w(0, "scare") - 0.4, 0.4)
    circle(cv, 960, 530, 50, WHITE, 2, a * va, fill=BG, fill_a=1.0)
    text(cv, "vs", 960, 545, 40, WHITE, a * va, "bold")
    mist(cv, 1440, 520, 700, 300, t, RED, 50, a * ra * 0.8)
    for k in range(4):
        text(cv, f"{k + 1}", 780 + k * 120, 820, 34, GREY, a * va * 0.7, "bold")
        circle(cv, 780 + k * 120, 808, 32, GREY, 2, a * va * 0.5, False)


def side_score(cv, t, start, left, right, a):
    sa = fade(t, start, 0.5)
    if sa <= 0:
        return
    chip(cv, left, 480, 960, CYAN, a * sa, 28)
    chip(cv, right, 1440, 960, RED, a * sa, 28)


@scene("round1")
def sc_round1(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4)
    headers(cv, a)
    # debt side: a clear statement
    da = fade(t, c[0] + 0.2, 0.5)
    if da > 0:
        ea = fade(t, S.w(1, "letter") - 0.3, 0.4)
        envelope(cv, 480, 400, 150, CYAN, a * ea)
        rrect(cv, 250, 480, 460, 300, 12, CYAN, 3, a * da, True, fill=CYAN, fill_a=0.05)
        rows = [("number", "amount", "$10,000"), ("rate", "interest", "5% a year"), ("date", "due", "2030")]
        for k, (w0, lab, val) in enumerate(rows):
            ra = fade(t, S.w(1, w0) - 0.2, 0.4)
            y = 550 + k * 80
            text(cv, lab, 290, y, 30, GREY, a * ra, align="left")
            text(cv, val, 670, y, 34, WHITE, a * ra, "bold", align="right")
            line(cv, (290, y + 22), (670, y + 22), FAINT, 1.5, a * ra, False)
        if t < c[1]:
            magnifier(cv, 480 + 90 * math.sin(t * 1.2), 640, 160, WHITE, a * fade(t, c[0] + 0.3, 0.4))
    # inflation side: nothing arrives
    ia = fade(t, c[2] - 0.1, 0.5)
    if ia > 0:
        envelope(cv, 1440, 420, 150, DIM, a * ia)
        cross(cv, 1440, 420, 80, RED, 4, a * ia, t=prog(t, S.w(2, "letter"), 0.4))
        ga = fade(t, S.w(2, "savings") - 0.2, 0.5)
        flick = 0.25 + 0.2 * math.sin(t * 3.1) * math.sin(t * 1.7)
        text(cv, "your savings: −2% this year", 1440, 640, 34, RED, a * ga * flick, "semibold")
        wa = fade(t, S.w(2, "work") - 0.3, 0.5)
        if wa > 0:
            magnifier(cv, 1300 + 260 * ease_io(prog(t, S.w(2, "work"), 2.0)), 640, 150, WHITE, a * wa * 0.9)
        mist(cv, 1440, 640, 700, 360, t, RED, 40, a * ia * 0.7)
    side_score(cv, t, c[2] + 0.5, "visible", "invisible", a)


@scene("round2")
def sc_round2(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4)
    headers(cv, a)
    da = fade(t, c[0] + 0.3, 0.5)
    if da > 0:
        document(cv, 400, 560, 260, CYAN, a * da, sign=ease_out(prog(t, S.w(1, "signed") - 0.3, 1.0)),
                 title="AGREEMENT")
        ha = fade(t, S.w(1, "house") - 0.3, 0.4)
        house(cv, 640, 600, 150, CYAN, a * ha)
        ea = fade(t, S.w(1, "education") - 0.3, 0.4)
        # graduation cap
        polyline(cv, [(560, 760), (640, 725), (720, 760), (640, 795), (560, 760)], CYAN, 3, a * ea)
        polyline(cv, [(590, 775), (590, 815), (690, 815), (690, 775)], CYAN, 3, a * ea)
    ia = fade(t, c[2] - 0.1, 0.5)
    if ia > 0:
        mist(cv, 1440, 620, 760, 420, t, RED, 55, a * ia * 0.8)
        ca = fade(t, S.w(2, "child") - 0.3, 0.4)
        figure(cv, 1170, 820, 170, WHITE, a * ca)
        piggy(cv, 1240, 760, 90, PINK, a * ca)
        text(cv, "a child", 1190, 870, 24, GREY, a * ca)
        pa = fade(t, S.w(2, "pensioner") - 0.3, 0.4)
        figure(cv, 1440, 820, 230, WHITE, a * pa, "sad")
        line(cv, (1480, 700), (1500, 820), WHITE, 3, a * pa)
        text(cv, "a pensioner", 1440, 870, 24, GREY, a * pa)
        na = fade(t, S.w(2, "never") - 0.3, 0.4)
        figure(cv, 1700, 820, 230, WHITE, a * na)
        text(cv, "never borrowed", 1700, 870, 24, GREY, a * na)
    side_score(cv, t, c[2] + 1.0, "chosen", "imposed on everyone", a)


@scene("round3")
def sc_round3(cv, t, S):
    c = [S.c(i) for i in range(8)]
    a0 = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a0 > 0:
        for k in range(3):
            figure(cv, 420 + k * 90, 760, 200, GOLD, a0)
        text(cv, "savers", 510, 820, 30, GOLD, a0, "semibold")
        for k in range(2):
            figure(cv, 1380 + k * 110, 760, 200, CYAN, a0, "arms_up" if t > S.w(0, "rewards") else "stand")
        text(cv, "borrowers", 1435, 820, 30, CYAN, a0, "semibold")
        check(cv, 1435, 440, 40, GREEN, 5, a0, t=prog(t, S.w(0, "rewards"), 0.5))
        text(cv, "?", 510, 470, 70, GOLD, a0 * fade(t, S.w(0, "strange"), 0.4), "bold")
    # loan + chart (lines 1-3)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    if b > 0:
        sh = ease_io(prog(t, c[2] - 0.3, 0.8))
        hx, hy, hs = lerp(860, 330, sh), lerp(700, 330, sh), lerp(260, 120, sh)
        house(cv, hx, hy, hs, CYAN, b)
        if sh < 0.5:
            document(cv, 1160, 560, 230, CYAN, b * (1 - sh * 2), title="HOME LOAN")
            text(cv, "fixed rate · 25 years", 1160, 740, 28, CYAN, b * (1 - sh * 2) *
                 fade(t, S.w(1, "fixed") - 0.2, 0.4), "semibold")
        ca = fade(t, c[2] - 0.2, 0.5)
        if ca > 0:
            ax = Axes(470, 880, 1150, 470, (0, 26), (0, 1.1))
            ax.draw(cv, b * ca, t=prog(t, c[2] - 0.2, 0.6), xlabel="year",
                    xticks=[(1, "1"), (5, "5"), (10, "10"), (15, "15"), (20, "20"), (25, "25")], arrows=True)
            nb = (t - (S.w(2, "every") - 0.5)) / 3.2 * 25
            for y in range(1, 26):
                if y > nb:
                    break
                ba = clamp(nb - y + 1)
                x = ax.X(y)
                bw = 30
                real = 1.04 ** -(y - 1)
                rect_fill(cv, x - bw / 2, ax.Y(real), bw, ax.Y(0) - ax.Y(real), GOLD, b * ca * ba * 0.55)
                draw_path(cv, poly([(x - bw / 2, ax.Y(0)), (x - bw / 2, ax.Y(1)), (x + bw / 2, ax.Y(1)),
                                    (x + bw / 2, ax.Y(0))]), CYAN, 2, b * ca * ba, False)
            text(cv, "each payment, in dollars", 640, 360, 28, CYAN, b * ca, "semibold", align="left")
            text(cv, "what it's really worth", 640, 400, 28, GOLD, b * ca * fade(t, S.w(2, "worth") - 0.4, 0.5),
                 "semibold", align="left")
            la = fade(t, S.w(3, "third") - 0.4, 0.5)
            if la > 0:
                text(cv, "37%", ax.X(25), ax.Y(0.375) - 20, 44, GOLD, b * la, "bold", glow=0.5)
                arrow(cv, (ax.X(25) + 90, ax.Y(1) + 10), (ax.X(25) + 90, ax.Y(0.375)), GOLD, 3, b * la,
                      t=ease_out(prog(t, S.w(3, "third") - 0.4, 0.6)))
            sa = fade(t, S.w(3, "shrinks") - 0.3, 0.4)
            text(cv, "your debt shrinks by itself", 1080, 300, 32, CYAN, b * sa, "bold")
    # who pays (lines 4-5)
    d = fade(t, c[4] - 0.1, 0.5) * (1 - smooth(prog(t, c[6] - 0.2, 0.5)))
    if d > 0:
        sa = fade(t, S.w(4, "savers") - 0.3, 0.4)
        for k in range(3):
            figure(cv, 300 + k * 85, 760, 190, GOLD, d * sa)
        text(cv, "savers", 385, 820, 28, GOLD, d * sa, "semibold")
        la = fade(t, S.w(4, "lender") - 0.3, 0.4)
        bank(cv, 960, 760, 200, WHITE, d * la)
        text(cv, "lender", 960, 820, 28, WHITE, d * la, "semibold")
        figure(cv, 1560, 760, 220, CYAN, d, "arms_up")
        text(cv, "borrower", 1560, 820, 28, CYAN, d, "semibold")
        fa = fade(t, c[5] - 0.2, 0.5)
        if fa > 0:
            arrow(cv, (500, 560), (1450, 560), GOLD, 4, d * fa, t=ease_out(prog(t, c[5] - 0.2, 1.0)), head=22)
            text(cv, "value", 960, 520, 30, GOLD, d * fa, "semibold")
            for k in range(26):
                u = ((t - c[5]) * 0.35 + k / 26) % 1
                dot(cv, (lerp(500, 1440, u), 560 + 18 * math.sin(k * 2.1 + t * 2)), 3, GOLD, d * fa * 0.8)
    e = fade(t, c[6] - 0.1, 0.5)
    if e > 0:
        y = 480
        text(cv, "real interest rate", 960, y, 60, WHITE, e, "bold", glow=0.3)
        text(cv, "=  the interest you earn  −  inflation", 960, y + 80, 44, GREY, e * fade(t, S.w(6, "interest", 1) - 0.3, 0.4),
             "semibold")
        na = fade(t, c[7] - 0.1, 0.5)
        if na > 0:
            parts = [("1%", GREEN, "one"), ("−", WHITE, "four"), ("4%", PINK, "four"), ("=", WHITE, "minus"),
                     ("−3%", RED, "minus")]
            for (s_, col_, w0), x in zip(parts, (560, 730, 900, 1080, 1290)):
                pa = fade(t, S.w(7, w0) - 0.25, 0.3)
                text(cv, s_, x, 760, 90, col_, e * pa, "xbold", glow=0.5 if col_ == RED else 0.2)
            ya = fade(t, S.w(7, "every") - 0.3, 0.5)
            text(cv, "of buying power, every year, for being careful", 960, 850, 30, RED, e * ya)


@scene("round4")
def sc_round4(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if a > 0:
        # household budgets (illustrative)
        for k, (lab, segs, y, w0) in enumerate((
                ("poorer household", [(0.30, ORANGE, "food"), (0.17, GOLD, "energy"), (0.38, CYAN, "rent"),
                                      (0.15, DIM, "other")], 480, "poorer"),
                ("wealthier household", [(0.12, ORANGE, ""), (0.06, GOLD, ""), (0.22, CYAN, ""),
                                         (0.25, DIM, ""), (0.35, GREEN, "homes & shares")], 760, "wealthier"))):
            ba = fade(t, S.w(1 if k == 0 else 2, w0) - 0.3, 0.5)
            if ba <= 0:
                continue
            text(cv, lab, 400, y - 40, 30, WHITE, a * ba, "semibold", align="left")
            x = 400
            fill_p = ease_out(prog(t, S.w(1 if k == 0 else 2, w0), 1.2))
            for frac, col_, name in segs:
                w_ = 1100 * frac * fill_p
                rect_fill(cv, x, y, max(0, w_ - 4), 60, col_, a * ba * 0.35)
                draw_path(cv, poly([(x, y), (x + w_ - 4, y), (x + w_ - 4, y + 60), (x, y + 60), (x, y)]), col_, 2,
                          a * ba, False)
                if name:
                    text(cv, name, x + w_ / 2, y + 100, 26, col_, a * ba * fill_p)
                x += w_
        ca = fade(t, S.w(1, "cash") - 0.3, 0.4) * (1 - smooth(prog(t, c[2] - 0.3, 0.4)))
        if ca > 0:
            for k in range(4):
                coin(cv, 1580 + (k % 2) * 50, 520 - k * 14, 26, GOLD, a * ca)
            text(cv, "savings in cash", 1600, 610, 24, GOLD, a * ca)
        ga = fade(t, S.w(2, "rise") - 0.4, 0.5)
        if ga > 0:
            arrow(cv, (1660, 860), (1660, 700), GREEN, 4, a * ga, t=ease_out(prog(t, S.w(2, "rise") - 0.4, 0.6)))
        text(cv, "illustrative", 1500, 980, 20, DIM, a * fade(t, c[1], 0.5))
    q = fade(t, c[3] - 0.1, 0.5)
    if q > 0:
        quote_card(cv, 960, 520, ["Inflation is taxation", "without legislation."], "Milton Friedman", q, size=64)
        text(cv, "and it often falls hardest on the people with the least", 960, 820, 30, RED,
             q * fade(t, S.w(3, "hardest") - 0.3, 0.5))


@scene("chain")
def sc_chain(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        ax1 = Axes(260, 820, 560, 380, (0, 10), (0, 10))
        ax1.draw(cv, a * fade(t, S.w(0, "debt") - 0.3, 0.4), t=prog(t, S.w(0, "debt") - 0.3, 0.6))
        xs = np.linspace(0, 10, 60)
        ax1.curve(cv, xs, 1 + 0.45 * xs, CYAN, 4, a, t=ease_io(prog(t, S.w(0, "contract") - 0.8, 1.5)))
        text(cv, "debt: a rate written in a contract", 540, 900, 28, CYAN, a * fade(t, S.w(0, "contract") - 0.3, 0.4))
        ia = fade(t, S.w(0, "speed") - 0.6, 0.4)
        ax2 = Axes(1100, 820, 560, 380, (0, 10), (0, 10))
        ax2.draw(cv, a * ia, t=prog(t, S.w(0, "speed") - 0.6, 0.6))
        ax2.curve(cv, xs, 1 + 9 * (np.exp(xs * 0.5) - 1) / (math.exp(5) - 1), RED, 4, a,
                  t=ease_in(prog(t, S.w(0, "speed") - 0.3, 1.6)))
        text(cv, "inflation: can speed itself up", 1380, 900, 28, RED, a * ia)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        t0 = c[1] + 0.3
        gens = 4
        gen_t = 1.05
        xs_g = [400 + k * 380 for k in range(gens)]
        for g in range(gens):
            n = 2 ** g
            for i in range(n):
                y = 560 + (i - (n - 1) / 2) * min(110, 640 / max(1, n - 1) if n > 1 else 0)
                hit = t - (t0 + g * gen_t)
                if g > 0:
                    pi_ = i // 2
                    pn = 2 ** (g - 1)
                    py = 560 + (pi_ - (pn - 1) / 2) * min(110, 640 / max(1, pn - 1) if pn > 1 else 0)
                    tr = prog(t, t0 + (g - 1) * gen_t + 0.15, gen_t - 0.2)
                    if tr > 0:
                        line(cv, (xs_g[g - 1] + 22, py), lerp2((xs_g[g - 1] + 22, py), (xs_g[g] - 22, y), tr), ORANGE,
                             2, b * 0.7, False)
                        if tr < 1:
                            dot(cv, lerp2((xs_g[g - 1] + 22, py), (xs_g[g] - 22, y), tr), 4, WHITE, b)
                flash = clamp(1 - hit / 0.5) if hit > 0 else 0
                lit = hit > 0
                atom(cv, xs_g[g], y, 24, ORANGE if lit else CYAN, b * (0.4 + 0.6 * (hit > -gen_t)), t + i,
                     decayed=0)
                if flash > 0:
                    glow_blob(cv, xs_g[g], y, 70, ORANGE, 0.5 * flash * b)
        text(cv, "chain reaction", 960, 980, 32, ORANGE, b * fade(t, S.w(1, "chain") - 0.2, 0.4), "semibold")
    d = fade(t, c[2] - 0.1, 0.5)
    if d > 0:
        figure(cv, 760, 860, 300, WHITE, d)
        for k, (bx, by, r) in enumerate(((830, 520, 10), (870, 470, 16))):
            circle(cv, bx, by, r, WHITE, 2, d * fade(t, c[2] + 0.2 + k * 0.15, 0.3), False)
        ba = fade(t, c[2] + 0.5, 0.4)
        rrect(cv, 900, 280, 520, 170, 80, WHITE, 2.5, d * ba, True, fill=WHITE, fill_a=0.03)
        text(cv, "prices next year?", 1160, 350, 36, WHITE, d * ba, "semibold")
        text(cv, "↑ ↑ ↑", 1160, 410, 40, RED, d * ba, "bold")
        text(cv, "expectations", 1160, 520, 44, RED, d * fade(t, S.w(2, "expectations") - 0.3, 0.4), "bold", glow=0.4)


@scene("spiral")
def sc_spiral(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4)
    cx, cy, R = 960, 590, 250
    nodes = [(-90, "expected inflation", RED, S.w(0, "expect") - 0.3),
             (30, "wages", GREEN, S.w(0, "pay") - 0.3),
             (150, "prices", PINK, S.w(1, "raise") - 0.3)]
    pos = []
    for ang, lab, col_, st in nodes:
        x, y = cx + R * math.cos(math.radians(ang)), cy + R * math.sin(math.radians(ang))
        pos.append((x, y))
    # spiral trail grows over time
    sp = prog(t, c[0] + 0.5, c[2] + 3 - c[0])
    if sp > 0:
        pts = []
        turns = 2.6 * sp
        for k in range(int(240 * sp) + 2):
            u = k / 240 * 2.6
            if u > turns:
                break
            rr = 70 + u * 70
            th = -math.pi / 2 + u * 2 * math.pi
            pts.append((cx + rr * math.cos(th), cy + rr * math.sin(th)))
        if len(pts) > 1:
            polyline(cv, pts, RED, 2, a * 0.45, glow=False)
            dot(cv, pts[-1], 6, RED, a)
    links = [(0, 1, S.w(0, "ask") - 0.2), (1, 2, S.w(1, "raise") - 0.2), (2, 0, S.w(1, "expect") - 0.3)]
    for i, j, st in links:
        p = ease_out(prog(t, st, 0.7))
        if p <= 0:
            continue
        a0 = math.atan2(pos[i][1] - cy, pos[i][0] - cx)
        a1 = math.atan2(pos[j][1] - cy, pos[j][0] - cx)
        if a1 < a0:
            a1 += 2 * math.pi
        arc_pts = [(cx + (R + 0) * math.cos(th), cy + (R + 0) * math.sin(th)) for th in
                   np.linspace(a0 + 0.32, a1 - 0.32, 30)]
        arc_pts = partial(arc_pts, p)
        polyline(cv, arc_pts, WHITE, 3, a)
        if p >= 1:
            q, r_ = arc_pts[-1], arc_pts[-3]
            ang = math.atan2(q[1] - r_[1], q[0] - r_[0])
            polyline(cv, [(q[0] - 16 * math.cos(ang - 0.5), q[1] - 16 * math.sin(ang - 0.5)), q,
                          (q[0] - 16 * math.cos(ang + 0.5), q[1] - 16 * math.sin(ang + 0.5))], WHITE, 3, a)
    for (ang, lab, col_, st), (x, y) in zip(nodes, pos):
        na = fade(t, st, 0.4)
        circle(cv, x, y, 62, col_, 3, a * na, fill=BG, fill_a=1.0)
        circle(cv, x, y, 62, col_, 3, a * na, fill=col_, fill_a=0.12)
        text(cv, "↑", x, y + 22, 64, col_, a * na, "bold")
        ly = y - 90 if ang == -90 else y + 110
        text(cv, lab, x, ly, 30, col_, a * na, "semibold")
    ta = fade(t, S.w(2, "spiral") - 0.4, 0.4)
    text(cv, "the wage-price spiral", cx, cy + 15, 34, WHITE, a * ta, "bold", glow=0.3)
    # "10%" tags
    for k, (w0, x, y) in enumerate((("ten", 960, 285), ("ten", 1250, 830))):
        ka = fade(t, S.w(0, w0, nth=k) - 0.2, 0.3)
        text(cv, "+10%", x + 150, y, 30, WHITE, a * ka * (1 - smooth(prog(t, c[1], 0.5))), "bold")


INFL70 = [(1965, 1.6), (1966, 2.9), (1967, 3.1), (1968, 4.2), (1969, 5.5), (1970, 5.7), (1971, 4.4), (1972, 3.2),
          (1973, 6.2), (1973.9, 8.7), (1974.9, 12.3), (1975.5, 9.7), (1976.5, 5.4), (1977.5, 6.7), (1978.5, 7.7),
          (1979.5, 11.3), (1980.2, 14.8), (1980.9, 12.5), (1981.5, 10.0), (1982.3, 6.6), (1982.9, 3.8),
          (1983.5, 2.5), (1984.5, 4.2), (1985, 3.6)]
FED70 = [(1965, 4.1), (1966, 5.1), (1967, 4.2), (1968, 5.7), (1969, 8.2), (1970, 7.2), (1971, 4.7), (1972, 4.4),
         (1973, 8.7), (1974.5, 12.9), (1975, 5.8), (1976, 5.0), (1977, 5.5), (1978, 7.9), (1979, 11.2),
         (1980.25, 17.6), (1980.55, 9.0), (1980.95, 19.0), (1981.5, 19.1), (1981.9, 12.4), (1982.5, 12.6),
         (1982.9, 9.0), (1983.5, 9.4), (1984.5, 11.4), (1985, 8.1)]


def series_upto(data, x1):
    out = [p for p in data if p[0] <= x1]
    if out and out[-1][0] < x1:
        xs = [p[0] for p in data]
        ys = [p[1] for p in data]
        out.append((x1, float(np.interp(x1, xs, ys))))
    return out


@scene("seventies")
def sc_seventies(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, 0, 0.4)
    dim = 1 - 0.9 * smooth(prog(t, c[4] - 0.2, 0.6))
    ax = Axes(300, 880, 1080, 560, (1965, 1985), (0, 21))
    ax.draw(cv, a * dim, t=prog(t, 0, 0.6), xticks=[(1965, "1965"), (1970, "1970"), (1975, "1975"), (1980, "1980"),
                                                     (1985, "1985")],
            yticks=[(0, "0%"), (5, "5%"), (10, "10%"), (15, "15%"), (20, "20%")], grid=True)
    ra = fade(t, c[3] + 0.2, 0.6)
    if ra > 0:
        rect_fill(cv, ax.X(1981.5), ax.Y(21), ax.X(1982.9) - ax.X(1981.5), ax.Y(0) - ax.Y(21), GREY,
                  a * ra * 0.12 * dim)
        text(cv, "recession", (ax.X(1981.5) + ax.X(1982.9)) / 2, ax.Y(21) - 10, 24, GREY, a * ra * dim)
    x_inf = lerp(1965, 1980.2, ease_io(prog(t, c[0] + 0.5, S.w(0, "fifteen") - c[0] - 0.3)))
    x_inf = lerp(x_inf, 1985, ease_io(prog(t, S.w(3, "came") - 0.5, 2.0)))
    pts = series_upto(INFL70, x_inf)
    if len(pts) > 1:
        polyline(cv, [ax.P(*p) for p in pts], PINK, 4, a * dim)
        text(cv, "inflation", ax.X(1974.2), ax.Y(13.2), 28, PINK, a * dim, "semibold", align="right")
    if x_inf >= 1980.2:
        pa = fade(t, S.w(0, "fifteen") - 0.1, 0.4)
        dot(cv, ax.P(1980.2, 14.8), 8, PINK, a * pa * dim)
        text(cv, "14.8%", ax.X(1980.2) - 20, ax.Y(14.8) - 6, 32, PINK, a * pa * dim, "bold", align="right")
    fa = fade(t, c[1] - 0.1, 0.5)
    if fa > 0:
        x_f = lerp(1965, 1981.5, ease_io(prog(t, S.w(1, "raised") - 1.0, 2.0)))
        x_f = lerp(x_f, 1985, ease_io(prog(t, S.w(3, "came") - 0.5, 2.0)))
        fp = series_upto(FED70, x_f)
        if len(fp) > 1:
            polyline(cv, [ax.P(*p) for p in fp], CYAN, 3, a * fa * dim)
            text(cv, "interest rates", ax.X(1966), ax.Y(9.5), 28, CYAN, a * fa * dim, "semibold", align="left")
        if x_f >= 1981.5:
            text(cv, "~20%", ax.X(1981.5), ax.Y(19.1) - 20, 34, CYAN, a * fa * dim, "bold")
        name_card(cv, 1640, 330, "1979", "Paul Volcker", "head of the Federal Reserve", a * fa * dim, CYAN)
    chips_ = [("mortgage", "mortgages 18%+", CYAN, 560), ("businesses", "businesses fail", GREY, 650),
              ("unemployment", "unemployment 10.8%", RED, 740)]
    for w0, lab, col_, y in chips_:
        ca = fade(t, S.w(2, w0) - 0.3, 0.4)
        if ca > 0:
            chip(cv, lab, 1640, y, col_, a * ca * dim, 28)
    ea = fade(t, c[4] - 0.1, 0.5)
    if ea > 0:
        text(cv, "easy to start", 960, 470, 70, GREEN, ea * fade(t, S.w(4, "easy") - 0.3, 0.4), "xbold", glow=0.4)
        text(cv, "brutally expensive to stop", 960, 600, 70, RED, ea * fade(t, S.w(4, "brutally") - 0.3, 0.4),
             "xbold", glow=0.5)


@scene("y2022")
def sc_y2022(cv, t, S):
    c = [S.c(i) for i in range(2)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        base = 820
        sc_ = 38
        bar(cv, 560, base, 180, 2 * sc_, GREEN, a, t=prog(t, 0.4, 0.8), label="target", value="2%", size=34)
        bar(cv, 960, base, 180, 9.1 * sc_, PINK, a * fade(t, S.w(0, "nine") - 0.3, 0.3),
            t=prog(t, S.w(0, "nine") - 0.3, 0.9), label="USA, June 2022", value="9.1%", size=34)
        bar(cv, 1360, base, 180, 11.1 * sc_, RED, a * fade(t, S.w(0, "eleven") - 0.3, 0.3),
            t=prog(t, S.w(0, "eleven") - 0.3, 0.9), label="UK, Oct 2022", value="11.1%", size=34)
        line(cv, (400, base), (1520, base), GREY, 2, a)
        chip(cv, "highest in ~40 years", 1160, 300, GOLD, a * fade(t, S.w(0, "forty") - 0.3, 0.4), 30)
    b = fade(t, c[1] - 0.1, 0.5)
    if b > 0:
        steps = [(2022.0, 0.25), (2022.2, 0.5), (2022.34, 1.0), (2022.46, 1.75), (2022.57, 2.5), (2022.72, 3.25),
                 (2022.84, 4.0), (2022.96, 4.5), (2023.09, 4.75), (2023.22, 5.0), (2023.34, 5.25), (2023.57, 5.5),
                 (2024.0, 5.5)]
        ax = Axes(360, 860, 900, 480, (2022, 2024), (0, 6))
        ax.draw(cv, b, t=prog(t, c[1], 0.6), xticks=[(2022, "2022"), (2023, "2023"), (2024, "2024")],
                yticks=[(0, "0%"), (2, "2%"), (4, "4%"), (6, "6%")], grid=True)
        pts = []
        for k in range(len(steps) - 1):
            pts.append(ax.P(steps[k][0], steps[k][1]))
            pts.append(ax.P(steps[k + 1][0], steps[k][1]))
        polyline(cv, pts, CYAN, 4, b, t=ease_io(prog(t, c[1] + 0.4, 2.8)))
        text(cv, "US interest rates", ax.X(2022.1), ax.Y(5.6), 30, CYAN, b, "semibold", align="left")
        ha = fade(t, S.w(1, "mortgage") - 0.4, 0.5)
        house(cv, 1550, 640, 200, CYAN, b * ha)
        text(cv, "mortgage payments ↑", 1550, 700, 30, RED, b * ha, "semibold")


@scene("doors")
def sc_doors(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        m = ease_io(prog(t, S.w(0, "connected") - 0.5, 1.2))
        xl, xr = lerp(500, 700, m), lerp(1420, 1220, m)
        circle(cv, xl, 560, 150, CYAN, 3, a, fill=CYAN, fill_a=0.08)
        text(cv, "DEBT", xl, 575, 44, CYAN, a, "bold")
        circle(cv, xr, 560, 150, RED, 3, a, fill=RED, fill_a=0.08)
        text(cv, "INFLATION", xr, 575, 36, RED, a, "bold")
        if m > 0:
            for k in range(3):
                cxk = lerp(xl + 150, xr - 150, (k + 0.5) / 3)
                path = skia.Path()
                path.addOval(skia.Rect.MakeXYWH(cxk - 34, 545, 68, 30))
                draw_path(cv, path, WHITE, 3, a * m, True)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        bank(cv, 960, 760, 300, WHITE, b)
        text(cv, "government", 960, 820, 30, WHITE, b, "semibold")
        hp_ = ease_out(prog(t, S.w(1, "enormous") - 0.3, 1.0))
        rrect(cv, 1300, 760 - 460 * hp_, 140, 460 * hp_, 6, CYAN, 3, b, True, fill=CYAN, fill_a=0.15)
        text(cv, "debt", 1370, 790, 28, CYAN, b)
    d = fade(t, c[2] - 0.1, 0.5)
    if d > 0:
        doors = [("grow", 420, "grow", GREEN), ("pay", 800, "pay it back", CYAN), ("default", 1180, "default", GREY)]
        for w0, x, lab, col_ in doors:
            da = fade(t, S.w(2, w0) - 0.3, 0.4)
            door(cv, x, 860, 200, 380, col_, d * da, open_=0.0)
            text(cv, lab, x, 920, 30, col_, d * da, "semibold")
        fa = fade(t, c[3] - 0.1, 0.5)
        if fa > 0:
            op = ease_out(prog(t, S.w(4, "shrink") - 0.6, 1.2))
            glow_blob(cv, 1560, 680, 300, RED, 0.25 * fa * (0.4 + op))
            door(cv, 1560, 860, 200, 380, RED, d * fa, open_=op, glow_c=RED)
            text(cv, "?", 1560, 640, 80, RED, d * fa * (1 - op), "bold", glow=0.6)
            text(cv, "inflation", 1560, 920, 30, RED, d * fa * op, "semibold")
            text(cv, "4", 1560, 440, 34, RED, d * fa, "bold")
        for k, (w0, x, lab, col_) in enumerate(doors):
            text(cv, str(k + 1), x, 440, 34, col_, d * fade(t, S.w(2, w0) - 0.3, 0.4), "bold")


@scene("postwar")
def sc_postwar(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        base = 820
        bar(cv, 760, base, 220, 106 * 4.2, CYAN, a, t=prog(t, S.w(0, "debt") - 0.3, 1.0), label="government debt",
            value="106%", size=34)
        bar(cv, 1160, base, 220, 100 * 4.2, WHITE, a, t=prog(t, S.w(0, "economy") - 0.3, 1.0),
            label="the whole economy (GDP)", value="100%", size=34)
        line(cv, (560, base), (1360, base), GREY, 2, a)
        text(cv, "USA · 1946", 960, 300, 34, PURPLE, a, "semibold")
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if b > 0:
        yrs = [1946, 1950, 1955, 1960, 1965, 1970, 1974]
        debt = [241.9, 219.0, 226.6, 236.8, 260.8, 283.2, 343.7]
        gdp = [228, 279, 406, 535, 709, 1049, 1488]
        cpi = [19.5, 24.1, 26.8, 29.6, 31.5, 38.8, 49.3]
        ax = Axes(360, 880, 1000, 560, (1946, 1974), (0, 7))
        ax.draw(cv, b, t=prog(t, c[1], 0.6), xticks=[(1946, "1946"), (1955, "1955"), (1965, "1965"), (1974, "1974")],
                yticks=[(1, "×1"), (3, "×3"), (5, "×5"), (7, "×7")], grid=True,
                ylabel="growth since 1946")
        xs = np.linspace(1946, 1974, 120)
        for vals, col_, lab, st, du in ((debt, CYAN, "debt, in dollars", S.w(1, "dollars") - 0.6, 1.6),
                                        (gdp, GREEN, "the economy", S.w(2, "economy") - 0.3, 2.0),
                                        (cpi, PINK, "prices", S.w(2, "inflation") - 0.3, 2.0)):
            p = ease_io(prog(t, st, du))
            if p <= 0:
                continue
            ys = np.interp(xs, yrs, [v / vals[0] for v in vals])
            head = ax.curve(cv, xs, ys, col_, 4, b, t=p)
            if p > 0.95:
                text(cv, lab, ax.X(1974) + 16, ax.Y(ys[-1]) + 10, 28, col_, b, "semibold", align="left")
        if t > S.w(1, "grew") - 0.2:
            text(cv, "+42%", ax.X(1974) + 16, ax.Y(1.42) + 46, 26, CYAN, b * fade(t, S.w(1, "grew"), 0.4), "bold",
                 align="left")
    d = fade(t, c[3] - 0.1, 0.5)
    if d > 0:
        yrs = [1946, 1950, 1955, 1960, 1965, 1970, 1974]
        ratio = [106.1, 78.6, 55.8, 44.3, 36.8, 27.0, 23.1]
        ax = Axes(360, 880, 1000, 560, (1946, 1974), (0, 120))
        ax.draw(cv, d, t=prog(t, c[3], 0.6), xticks=[(1946, "1946"), (1955, "1955"), (1965, "1965"), (1974, "1974")],
                yticks=[(0, "0%"), (50, "50%"), (100, "100%")], grid=True, ylabel="debt as a share of the economy")
        xs = np.linspace(1946, 1974, 120)
        ys = np.interp(xs, yrs, ratio)
        p = ease_io(prog(t, c[3] + 0.3, 2.6))
        ax.curve(cv, xs, ys, CYAN, 4.5, d, t=p)
        text(cv, "106%", ax.X(1946) + 20, ax.Y(106) - 14, 34, CYAN, d, "bold", align="left")
        if p > 0.95:
            text(cv, "23%", ax.X(1974) + 16, ax.Y(23) + 10, 40, CYAN, d, "bold", align="left", glow=0.4)
        ga = fade(t, S.w(4, "growth") - 0.3, 0.4)
        ia = fade(t, S.w(4, "inflation") - 0.3, 0.4)
        chip(cv, "growth", 1600, 420, GREEN, d * ga, 32)
        chip(cv, "+ inflation", 1600, 500, PINK, d * ia, 32)
        text(cv, "paid by everyone", 1600, 610, 28, GOLD, d * fade(t, S.w(4, "everyone") - 0.3, 0.4), "semibold")
        text(cv, "holding dollars", 1600, 650, 28, GOLD, d * fade(t, S.w(4, "everyone") - 0.3, 0.4), "semibold")


@scene("keynes")
def sc_keynes(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4)
    na = a * (1 - 0.6 * smooth(prog(t, c[1] - 0.3, 0.5)))
    ny = lerp(480, 300, ease_io(prog(t, c[1] - 0.4, 0.8)))
    sc_ = lerp(1.0, 0.62, ease_io(prog(t, c[1] - 0.4, 0.8)))
    cv.save()
    cv.translate(960, ny)
    cv.scale(sc_, sc_)
    name_card(cv, 0, 0, "1919", "John Maynard Keynes", "British economist", na, GOLD)
    cv.restore()
    qa = fade(t, c[1] - 0.2, 0.4)
    if qa > 0:
        lines = ["By a continuing process of inflation,", "governments can confiscate, secretly and unobserved,",
                 "an important part of the wealth of their citizens."]
        total = sum(len(s) + 1 for s in lines)
        chars = (t - c[1]) / (S.e(1) - c[1] - 0.2) * total
        hl_a = smooth(prog(t, c[2] - 0.2, 0.5))
        quote_card(cv, 960, 620, lines, "John Maynard Keynes, 1919", qa, chars=chars if hl_a == 0 else None,
                   size=50, hl={"secretly", "unobserved"} if hl_a > 0 else None, hl_a=hl_a)


@scene("hyper")
def sc_hyper(cv, t, S):
    c = [S.c(i) for i in range(6)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    cards = [("Germany", "1923", "bread: 200 billion marks", "Germany", ORANGE),
             ("Hungary", "1946", "prices ×2 every 15 hours", "Hungary", PINK),
             ("Zimbabwe", "2008", "a 100 trillion dollar note", "Zimbabwe", RED),
             ("Venezuela", "2018", "inflation over 100,000%", "Venezuela", PURPLE)]
    if a > 0:
        for k, (name, yr, stat, w0, col_) in enumerate(cards):
            x = 330 + k * 420
            ca = fade(t, S.w(1, w0) - 0.3, 0.4) if t < c[2] + 5 else 1.0
            ca = max(ca, fade(t, c[0] + 0.5 + k * 0.15, 0.4) * 0.3)
            if ca <= 0:
                continue
            rrect(cv, x - 180, 330, 360, 400, 16, col_, 3, a * ca, True, fill=col_, fill_a=0.05)
            text(cv, name, x, 420, 40, WHITE, a * ca, "bold")
            text(cv, yr, x, 490, 52, col_, a * ca, "xbold", glow=0.4)
            text(cv, stat, x, 680, 22, GREY, a * ca)
            # printer arrow under each card (line 2)
            pa = fade(t, S.w(2, "printed") - 0.6 + k * 0.15, 0.4)
            if pa > 0:
                printer(cv, x, 860, 140, WHITE, a * pa, t * 3)
                text(cv, "can't pay → print", x, 960, 24, GOLD, a * pa, "semibold")
                arrow(cv, (x, 740), (x, 790), GOLD, 2.5, a * pa)
            ya = fade(t, S.w(2, "pattern") - 0.3, 0.4)
            if ya > 0 and pa <= 0:
                line(cv, (x - 120, 610), (x + 120, 610), GOLD, 2, a * ya)
    # emigration
    b = fade(t, c[3] - 0.1, 0.5) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    if b > 0:
        circle(cv, 560, 590, 230, PURPLE, 3, b, fill=PURPLE, fill_a=0.05)
        text(cv, "Venezuela", 560, 880, 32, PURPLE, b, "semibold")
        rng = np.random.default_rng(3)
        n = 70
        r0 = rng.uniform(0, 200, n) ** 0.9
        th = rng.uniform(0, 6.28, n)
        dl = rng.uniform(0, 3.0, n)
        out = 0
        for i in range(n):
            u = clamp((t - (c[3] + 0.4) - dl[i]) / 2.2)
            x0, y0 = 560 + r0[i] * math.cos(th[i]), 590 + r0[i] * math.sin(th[i]) * 0.9
            x1, y1 = 1300 + (i % 10) * 45, 420 + (i // 10) * 50
            p = ease_io(u)
            out += u >= 1
            dot(cv, lerp2((x0, y0), (x1, y1), p), 5, WHITE, b * 0.9, glow=False)
        if out:
            text(cv, f"{int(out / n * 7_000_000):,}+", 1500, 840, 52, WHITE, b, "bold")
        text(cv, "people left (each dot ≈ 100,000)", 1500, 890, 24, GREY, b * fade(t, S.w(3, "left"), 0.4))
    # infection spread
    d = fade(t, c[4] - 0.1, 0.5)
    if d > 0:
        rng = np.random.default_rng(12)
        n = 90
        px = rng.uniform(-700, 700, n)
        py = rng.uniform(-330, 330, n)
        dist = np.hypot(px, py)
        ring = (t - S.w(4, "spread") + 0.3) * 520 if t > S.w(4, "spread") - 0.3 else -1
        dot(cv, (960, 590), 12, CYAN, d)
        text(cv, "debt", 960, 560, 26, CYAN, d * (1 - smooth(prog(t, c[5], 0.5))), "semibold")
        if ring > 0:
            circle(cv, 960, 590, ring, RED, 2, d * clamp(1 - ring / 900) * 0.8)
        for i in range(n):
            if dist[i] < 60:
                continue
            inf = ring > dist[i]
            col_ = RED if inf else GREY
            dot(cv, (960 + px[i], 590 + py[i]), 6, col_, d * (0.9 if inf else 0.5), glow=inf)
        ea = fade(t, c[5] + 0.5, 0.5)
        if ea > 0:
            circle(cv, 960, 590, 110, CYAN, 3, d * ea * fade(t, S.w(5, "borrowers") - 0.3, 0.4))
            text(cv, "borrowers & lenders", 960, 740, 28, CYAN, d * ea * fade(t, S.w(5, "borrowers") - 0.3, 0.4),
                 "semibold")
            ba = fade(t, S.w(5, "everybody") - 0.3, 0.5)
            rrect(cv, 200, 230, 1520, 720, 40, RED, 3, d * ba, True)
            text(cv, "everybody", 960, 1000, 40, RED, d * ba, "bold", glow=0.5)
