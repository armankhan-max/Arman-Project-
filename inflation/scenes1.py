"""Cold open, intro and Berlin 1923."""
import math

import numpy as np

from engine import scene
from gfx import *  # noqa: F401,F403
from kit import *  # noqa: F401,F403


# ------------------------------------------------------------------ COLD OPEN
@scene("mattress")
def sc_mattress(cv, t, S):
    c0, c1, c2, c3, c4, c5 = (S.c(i) for i in range(6))
    # banknote position: centre -> under mattress -> out again -> left
    p_in = ease_io(prog(t, c1 + 1.6, 1.6))
    p_out = ease_io(prog(t, c3 + 0.1, 1.2))
    p_left = ease_io(prog(t, c4 + 0.2, 1.0))
    x, y, w = 960, 520, 560
    x, y, w = lerp(x, 960, p_in), lerp(y, 735, p_in), lerp(w, 300, p_in)
    x, y, w = lerp(x, 960, p_out), lerp(y, 500, p_out), lerp(w, 520, p_out)
    x, y, w = lerp(x, 600, p_left), lerp(y, 540, p_left), lerp(w, 470, p_left)
    dissolve = prog(t, S.w(5, "evaporated") - 0.3, 2.4)
    na = 1 - smooth(dissolve)
    glow_blob(cv, x, y, w * 0.9, GOLD, 0.10 * na)
    banknote(cv, x, y, w, GOLD, na, "$100", t=ease_out(prog(t, c0 + 0.2, 1.6)))
    particles_from_rect(cv, x, y, w, w * 0.46, dissolve, GOLD, n=140, seed=4)
    # mattress (occludes the note when it is underneath)
    ma = fade(t, c1 + 0.4, 0.6) * (1 - smooth(prog(t, c3 + 0.3, 0.9)))
    if ma > 0:
        rect_fill(cv, 960 - 400, 740 - 75, 800, 150, BG, ma, r=50)
        mattress(cv, 960, 740, 800, 150, PURPLE, ma, t=ease_out(prog(t, c1 + 0.4, 1.2)))
        if t < c3 + 0.6:
            text(cv, "under the mattress", 960, 885, 26, GREY, ma * fade(t, c1 + 1.5, 0.5))
    # year counter
    ya = fade(t, S.w(1, "nineteen") , 0.5) * (1 - smooth(prog(t, c4 + 0.2, 0.5)))
    yr = lerp(1913, 2026, ease_io(prog(t, c2 + 0.2, max(1.0, c3 + 0.6 - c2 - 0.2))))
    if ya > 0:
        year_label(cv, 960, 330, yr, ya, PURPLE, 72)
        clock(cv, 960 + 150, 305, 30, (t - c2) * 1.5 if t > c2 else 0, GREY, ya * 0.8)
    # comparison meters
    ma2 = fade(t, c4 + 0.6, 0.6)
    if ma2 > 0:
        bx = 1020
        text(cv, "face value", bx, 450, 28, GREY, ma2, align="left")
        line(cv, (bx, 480), (bx + 520, 480), FAINT, 2, ma2, False)
        line(cv, (bx, 480), (bx + 520, 480), WHITE, 6, ma2)
        text(cv, "$100", bx + 545, 490, 30, WHITE, ma2, "semibold", align="left")
        p = ease_io(prog(t, S.w(4, "buys"), 2.4))
        bp_ = lerp(520, 520 * 0.03, p)
        text(cv, "buying power (in 1913 money)", bx, 580, 28, GOLD, ma2, align="left")
        line(cv, (bx, 610), (bx + 520, 610), FAINT, 2, ma2, False)
        line(cv, (bx, 610), (bx + bp_, 610), GOLD, 6, ma2)
        text(cv, f"${lerp(100, 3, p):.0f}", bx + 545, 620, 30, GOLD, ma2, "semibold", align="left")
    ra = fade(t, S.w(5, "ninety"), 0.4)
    if ra > 0:
        sc_ = back_out(prog(t, S.w(5, "ninety"), 0.5))
        cv.save()
        cv.translate(1280, 790)
        cv.scale(sc_, sc_)
        text(cv, "−97%", 0, 0, 120, RED, ra, "bold", glow=0.6)
        cv.restore()


@scene("nothief")
def sc_nothief(cv, t, S):
    c0, c1 = S.c(0), S.c(1)
    ia = 1 - smooth(prog(t, c1 + 0.1, 0.5))
    items = [("thief", 560, "no thief", mask), ("bank", 960, "no bank collapse", bank), ("bill", 1360, "no bill",
                                                                                           envelope)]
    for word, x, lab, fn in items:
        tw = S.w(0, word)
        a = fade(t, tw - 0.25, 0.4) * ia
        if a <= 0:
            continue
        y = 480 if fn is not bank else 560
        fn(cv, x, y, 190, GREY, a)
        text(cv, lab, x, 690, 28, GREY, a)
        cross(cv, x, 480, 95, RED, 5, a, t=prog(t, tw + 0.35, 0.4))
    # purchasing power of $1 since 1913
    ga = fade(t, c1 + 0.3, 0.5)
    if ga <= 0:
        return
    ax = Axes(360, 880, 1220, 580, (1913, 2026), (0, 1.05))
    ax.draw(cv, ga, t=prog(t, c1 + 0.3, 0.8), xticks=[(1913, "1913"), (1950, "1950"), (1980, "1980"), (2026, "today")],
            yticks=[(1.0, "100%"), (0.5, "50%"), (0.0, "0%")], ylabel="what $1 from 1913 buys")
    ys, v = cpi_series()
    pp = 9.9 / v
    p = ease_io(prog(t, c1 + 0.6, S.dur - c1 - 1.6))
    head = ax.curve(cv, ys, pp, GOLD, 4, ga, t=p)
    if head is not None and p > 0:
        k = min(len(ys) - 1, int(p * (len(ys) - 1)))
        text(cv, f"{int(ys[k])}", head[0] + 16, head[1] - 46, 26, PURPLE, ga, "semibold", align="left")
        text(cv, f"{pp[k] * 100:.0f}%", head[0] + 16, head[1] - 16, 30, GOLD, ga, "bold", align="left")


@scene("debtfear")
def sc_debtfear(cv, t, S):
    c0, c1, c2 = S.c(0), S.c(1), S.c(2)
    shake = 0
    if t > c2:
        shake = 4 * math.sin(t * 43) * (1 - prog(t, c2 + 0.2, 1.2))
    cv.save()
    cv.translate(shake, 0)
    mv = ease_io(prog(t, c1 - 0.1, 0.8))
    y = lerp(540, 320, mv)
    size = lerp(170, 90, mv)
    a = fade(t, c0 - 0.1, 0.5)
    sc_ = 0.9 + 0.1 * ease_out(prog(t, c0 - 0.1, 0.8))
    glow_blob(cv, 960, y - size * 0.3, 420, CYAN, 0.08 * a)
    cv.save()
    cv.translate(960, y)
    cv.scale(sc_, sc_)
    text(cv, "DEBT", 0, 0, size, CYAN, a, "xbold", glow=0.6 + 0.3 * prog(t, c2, 0.3))
    cv.restore()
    items = [("credit", 470, "credit cards", lambda x, y, a: card(cv, x, y, 170, CYAN, a)),
             ("loans", 790, "loans", lambda x, y, a: document(cv, x, y, 160, CYAN, a, title="LOAN")),
             ("mortgages", 1110, "mortgages", lambda x, y, a: house(cv, x, y + 70, 170, CYAN, a)),
             ("national", 1440, "national debts", None)]
    for word, x, lab, fn in items:
        tw = S.w(1, word)
        ia = fade(t, tw - 0.2, 0.35)
        if ia <= 0:
            continue
        pop_ = back_out(prog(t, tw - 0.2, 0.45))
        if fn:
            cv.save()
            cv.translate(x, 560)
            cv.scale(pop_, pop_)
            cv.translate(-x, -560)
            fn(x, 560, ia)
            cv.restore()
            text(cv, lab, x, 700, 28, GREY, ia)
        else:
            text(cv, lab, x, 700, 28, GREY, ia)
    na = fade(t, S.w(1, "national"), 0.4)
    if na > 0:
        digits_spin(cv, 960, 860, 15, t, 62, CYAN, na, lock=0.0, seed=3)
        text(cv, "so many zeros the numbers stop meaning anything", 960, 920, 24, GREY,
             na * fade(t, S.w(1, "zeros"), 0.5))
    cv.restore()


@scene("backwards")
def sc_backwards(cv, t, S):
    c0, c1, c2, c3 = (S.c(i) for i in range(4))
    sa = fade(t, c0, 0.5) * (1 - smooth(prog(t, c2 - 0.1, 0.5)))
    if sa > 0:
        # balance beam: tilts toward the heavier idea
        tilt = lerp(-9, 12, back_out(prog(t, S.w(1, "terrifying") - 0.2, 0.9), 1.2))
        px, py = 960, 690
        polyline(cv, [(px - 50, py + 90), (px, py), (px + 50, py + 90), (px - 50, py + 90)], GREY, 3, sa)
        ang = math.radians(tilt)
        L = 430
        r_end = (px + L * math.cos(ang), py + L * math.sin(ang))
        l_end = (px - L * math.cos(ang), py - L * math.sin(ang))
        line(cv, l_end, r_end, WHITE, 4, sa)
        dot(cv, (px, py), 7, WHITE, sa)
        for (ex, ey), lab, cc, extra in ((l_end, "DEBT", CYAN, 0), (r_end, "?", RED, 1)):
            line(cv, (ex, ey), (ex, ey + 60), GREY, 2, sa, False)
            bw = 230
            ra = sa if not extra else sa * fade(t, c0 + 1.0, 0.6)
            rrect(cv, ex - bw / 2, ey + 60, bw, 150, 14, cc, 3, ra, True, fill=cc, fill_a=0.08)
            text(cv, lab, ex, ey + 158, 60 if extra else 48, cc, ra, "bold", glow=0.5)
    ia = fade(t, c2, 0.4) * (1 - smooth(prog(t, c3 - 0.5, 0.4)))
    if ia > 0:
        items = [("statement", 520, "no statement", lambda x, a: envelope(cv, x, 520, 180, GREY, a)),
                 ("signature", 960, "no signature", lambda x, a: document(cv, x, 520, 190, GREY, a, sign=1.0)),
                 ("borrowed", 1400, "borrowed: $0", lambda x, a: figure(cv, x, 620, 210, GREY, a))]
        for word, x, lab, fn in items:
            tw = S.w(2, word)
            a = fade(t, tw - 0.3, 0.4) * ia
            if a <= 0:
                continue
            fn(x, a)
            text(cv, lab, x, 720, 28, GREY, a)
            if word != "borrowed":
                cross(cv, x, 520, 90, RED, 5, a, t=prog(t, tw + 0.3, 0.4))
            else:
                glow_blob(cv, x, 520, 200, RED, 0.15 * a * prog(t, tw + 0.3, 1.0))
    fa = fade(t, c3 - 0.15, 0.3)
    if fa > 0:
        word = "INFLATION"
        f_w = text_w(word, 190, "xbold")
        x = 960 - f_w / 2
        glow_blob(cv, 960, 520, 700, RED, 0.12 * fa)
        for i, ch in enumerate(word):
            cw = text_w(ch, 190, "xbold")
            la = fade(t, c3 - 0.15 + i * 0.05, 0.25)
            melt = max(0.0, t - c3 - 0.8) * (3 + 4 * ((i * 37) % 5))
            text(cv, ch, x, 600 + melt, 190, mixc(ORANGE, RED, i / 8), la * fa * (1 - clamp(melt / 400)), "xbold",
                 align="left", glow=0.7)
            x += cw


# ------------------------------------------------------------------ INTRO
@scene("grumble")
def sc_grumble(cv, t, S):
    c0, c1 = S.c(0), S.c(1)
    a = fade(t, c0 - 0.2, 0.4) * (1 - smooth(prog(t, c1 - 0.1, 0.5)))
    if a > 0:
        tu = S.w(0, "up")
        steps = [(0, "$2.00"), (tu, "$2.10"), (tu + 0.45, "$2.25"), (tu + 0.9, "$2.40")]
        lab = steps[0][1]
        bump = 0
        for st, l_ in steps:
            if t >= st:
                lab = l_
                bump = 1 - prog(t, st, 0.25)
        tag(cv, 780, 520, lab, PINK, a, 64, scale=1 + 0.08 * bump)
        arrow(cv, (780, 680), (780, 610), PINK, 3, a * fade(t, tu, 0.3), t=1)
        fa = fade(t, S.w(0, "grumbles") - 0.2, 0.4)
        figure(cv, 1220, 760, 300, WHITE, a * fa, "shrug")
        if fa > 0:
            text(cv, "...", 1290, 430, 50, GREY, a * fa)
    b = fade(t, c1 + 0.1, 0.5)
    if b > 0:
        text(cv, "hearing about it", 620, 540, 54, GREY, b, "semibold")
        text(cv, "≠", 960, 545, 80, WHITE, b * fade(t, S.w(1, "understanding") - 0.4, 0.4), "bold")
        ua = fade(t, S.w(1, "understanding") - 0.2, 0.5)
        text(cv, "understanding it", 1310, 540, 54, GOLD, b * ua, "semibold", glow=0.4)
        line(cv, (1310 - 210, 580), (1310 - 210 + 420 * ease_out(prog(t, S.w(1, "dangerous"), 0.8)), 580), GOLD, 3,
             b * ua)


@scene("questions")
def sc_questions(cv, t, S):
    qs = ["Why do a few percent a year matter so much?", "Why do governments like a little of it?",
          "How did something so quiet destroy countries?"]
    icons = [PINK, CYAN, RED]
    for i, q in enumerate(qs):
        st = S.c(i)
        a = fade(t, st - 0.1, 0.4)
        if a <= 0:
            continue
        active = (i == 2 or t < S.c(i + 1) - 0.1)
        al = a * (1.0 if active else 0.38)
        y = 400 + i * 170
        circle(cv, 330, y - 14, 42, icons[i], 3, al, fill=icons[i], fill_a=0.1)
        text(cv, ["%", "⌂", "!"][i], 330, y + 2, 42, icons[i], al, "bold")
        n = (t - st) / 1.1 * len(q)
        text(cv, q, 410, y, 50, WHITE, al, "semibold", align="left", chars=n)


@scene("promise")
def sc_promise(cv, t, S):
    c0, c1, c2 = S.c(0), S.c(1), S.c(2)
    ia = 1 - smooth(prog(t, c1 - 0.2, 0.5))
    if ia > 0:
        tw = S.w(0, "island")
        a = fade(t, tw - 0.3, 0.5) * ia
        if a > 0:
            island(cv, 470, 650, 380, a, t)
            palm(cv, 470, 610, 210, GREEN, a, 0.05 * math.sin(t * 1.5))
            text(cv, "an island", 470, 760, 30, GREY, a)
        tw = S.w(0, "ruler")
        a = fade(t, tw - 0.3, 0.5) * ia
        if a > 0:
            sh = 1 - 0.25 * smooth(prog(t, tw + 0.3, 3.0))
            ruler(cv, 960 - 200 * sh, 560, 400 * sh, GOLD, a, units=5, h=70)
            text(cv, "a shrinking ruler", 960, 760, 30, GREY, a)
        tw = S.w(0, "curve")
        a = fade(t, tw - 0.3, 0.5) * ia
        if a > 0:
            ax = Axes(1310, 650, 300, 230, (0, 10), (0, 1))
            ax.draw(cv, a * 0.8, t=prog(t, tw - 0.3, 0.6), arrows=True)
            xs = np.linspace(0, 10, 60)
            ax.curve(cv, xs, 0.95 * 0.75 ** xs + 0.02, GOLD, 3.5, a, t=ease_out(prog(t, tw, 1.2)))
            text(cv, "one simple curve", 1460, 760, 30, GREY, a)
    b = fade(t, c1, 0.5) * (1 - smooth(prog(t, c2 - 0.3, 0.5)))
    if b > 0:
        m = ease_io(prog(t, S.w(1, "opposites") - 1.0, 1.6))
        r = 190
        xl, xr = lerp(620, 870, m), lerp(1300, 1050, m)
        circle(cv, xl, 560, r, CYAN, 3, b, fill=CYAN, fill_a=0.07)
        circle(cv, xr, 560, r, RED, 3, b, fill=RED, fill_a=0.07)
        text(cv, "DEBT", xl - 40 * m, 575, 44, CYAN, b, "bold")
        text(cv, "INFLATION", xr + 40 * m, 575, 40, RED, b, "bold")
        text(cv, "?", 960, 580, 70, WHITE, b * m, "bold", glow=0.6)
    d = fade(t, c2 - 0.1, 0.5)
    if d > 0:
        bread(cv, 960, 560, 360, ORANGE, d, t=ease_out(prog(t, c2 - 0.1, 1.2)))


# ------------------------------------------------------------------ BERLIN 1923
@scene("bread")
def sc_bread(cv, t, S):
    c = [S.c(i) for i in range(6)]
    # bread + first price tag (lines 0-1)
    a = fade(t, 0, 0.3) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if a > 0:
        bread(cv, 700, 560, 360, ORANGE, a)
        text(cv, "Berlin · end of 1922", 700, 760, 30, GREY, a)
        ta = fade(t, S.w(0, "cost") - 0.2, 0.4)
        tag(cv, 1270, 540, "160 marks", PINK, a * ta, 56, scale=back_out(prog(t, S.w(0, "cost") - 0.2, 0.5)))
        ba = fade(t, c[1] - 0.1, 0.5)
        if ba > 0:
            tag(cv, 1270, 780, "1914", DIM, a * ba, 34)
            text(cv, "before the war: a tiny fraction of that", 1270, 870, 24, GREY, a * ba)
            arrow(cv, (1270, 735), (1270, 610), PINK, 3, a * ba, t=ease_out(prog(t, c[1] + 0.3, 0.6)))
    # war debts and reparations (line 2)
    b = fade(t, c[2], 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if b > 0:
        ax0 = 420
        line(cv, (ax0, 760), (1500, 760), GREY, 2, b)
        for yr, x in ((1914, 420), (1918, 860), (1921, 1190), (1923, 1410)):
            line(cv, (x, 752), (x, 768), GREY, 2, b, False)
            text(cv, str(yr), x, 806, 26, GREY, b)
        wp = ease_out(prog(t, S.w(2, "borrowed"), 2.2))
        rect_fill(cv, 420, 760 - 330 * wp, 440 * min(1, wp * 1.2), 330 * wp, CYAN, b * 0.12)
        rrect(cv, 420, 760 - 330 * wp, 440 * min(1, wp * 1.2), 330 * wp, 4, CYAN, 2.5, b * clamp(wp * 3))
        text(cv, "war debts", 640, 760 - 330 * wp - 24, 32, CYAN, b * clamp(wp * 2), "semibold")
        rp = ease_out(prog(t, S.w(2, "reparations") - 0.2, 1.2))
        if rp > 0:
            rrect(cv, 880, 760 - 430 * rp, 520, 430 * rp, 4, RED, 2.5, b, fill=RED, fill_a=0.1)
            text(cv, "reparations", 1140, 760 - 430 * rp - 24, 32, RED, b * clamp(rp * 2), "semibold")
    # printing press (lines 3-5)
    d = fade(t, c[3] - 0.1, 0.5) * (1 - smooth(prog(t, c[5] - 0.2, 0.5)))
    if d > 0:
        speed = 1 + 2.5 * smooth(prog(t, S.w(4, "printed"), 1.5))
        printer(cv, 560, 620, 300, WHITE, d, t * speed)
        # stream of notes flying right
        rate = 2.5 * speed
        for k in range(36):
            st = c[3] + 0.4 + k / rate * 1.0
            if t < st:
                continue
            u = (t - st) / 2.2
            if u > 1:
                continue
            nx = 720 + u * 900
            ny = 640 - 140 * math.sin(u * math.pi * 0.9) + ((k * 53) % 120) - 60
            rot = (k * 37 % 40 - 20) + u * 60
            cv.save()
            cv.translate(nx, ny)
            cv.rotate(rot)
            rrect(cv, -45, -20, 90, 40, 3, GOLD, 2, d * (1 - u * 0.6), False, fill=GOLD, fill_a=0.2)
            cv.restore()
        ra = fade(t, S.w(4, "occupied") - 0.3, 0.5)
        if ra > 0:
            chip(cv, "1923 · the Ruhr is occupied", 1350, 370, PURPLE, d * ra, 30)
        sa = fade(t, S.w(4, "strike") - 0.3, 0.5)
        if sa > 0:
            for k in range(5):
                figure(cv, 1150 + k * 90, 880, 150, GREY, d * sa * 0.85)
            text(cv, "on strike, paid with new money", 1330, 940, 24, GREY, d * sa)
    e = fade(t, c[5] - 0.1, 0.5)
    if e > 0:
        bread(cv, 700, 560, 320, ORANGE, e)
        v = bread_price(lerp(1922.95, 1923.02, prog(t, c[5] + 0.2, 1.5)))
        tag(cv, 1270, 540, f"{v:,.0f} marks", PINK, e, 56)
        arrow(cv, (1270, 700), (1270, 620), PINK, 3, e, t=ease_out(prog(t, c[5] + 0.3, 0.5)))


@scene("breadclimb")
def sc_breadclimb(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, 0, 0.4)
    ax = Axes(330, 900, 1000, 620, (1922.9, 1923.95), (100, 1e12), logy=True)
    ax.draw(cv, a, t=prog(t, 0, 0.6), xticks=[(1923.0, "Jan 1923"), (1923.5, "Jul"), (1923.7, "Sep"),
                                              (1923.87, "Nov")],
            yticks=[(100, "100"), (1e4, "10 thousand"), (1e6, "1 million"), (1e8, "100 million"),
                    (1e10, "10 billion"), (1e12, "1 trillion")], grid=True, tick_size=20,
            ylabel="price of a loaf (marks, log scale)")
    # progress along time, keyed to lines
    targets = [(0, 1922.95), (c[0] + 0.2, 1923.0), (S.w(0, "thousands"), 1923.5), (S.w(1, "million"), 1923.7),
               (S.w(2, "billion"), 1923.87)]
    xnow = targets[0][1]
    for i in range(1, len(targets)):
        t0, x0 = targets[i - 1]
        t1, x1 = targets[i]
        if t >= t0:
            xnow = lerp(x0, x1, ease_io(prog(t, t0, max(0.3, t1 - t0))))
    xs = np.linspace(1922.95, xnow, 200)
    ys = [bread_price(x) for x in xs]
    head = ax.curve(cv, xs, ys, PINK, 4, a, t=1.0, head=False)
    if head:
        dot(cv, head, 7, PINK, a)
    for (px, pv, lab, word_line) in ((1923.5, 3465, "3,465", 0), (1923.7, 1512000, "1.5 million", 1),
                                     (1923.87, 200e9, "200 billion", 2)):
        if xnow >= px - 1e-6:
            la = fade(t, S.c(word_line) + 0.5, 0.4)
            dot(cv, ax.P(px, pv), 6, WHITE, la)
            text(cv, lab, ax.X(px) - 18, ax.Y(pv) - 2, 24, WHITE, la, "semibold", align="right")
    v = bread_price(xnow)
    bread(cv, 1560, 420, 200, ORANGE, a)
    text(cv, f"{v:,.0f}", 1560, 560, 40 if v < 1e9 else 34, PINK, a, "bold", glow=0.4)
    text(cv, "marks", 1560, 600, 26, GREY, a)
    da = fade(t, c[3] - 0.1, 0.5)
    if da > 0:
        pulse = (t - c[3]) % 0.9
        k = int((t - c[3]) / 0.9)
        text(cv, "×2", 1560, 760, 64 + 10 * (1 - clamp(pulse / 0.3)), RED, da, "bold", glow=0.6)
        text(cv, "every ~3.7 days", 1560, 810, 28, GREY, da)
        clock(cv, 1560, 900, 38, (t - c[3]) * 0.8, GREY, da)


@scene("wheelbarrow")
def sc_wheelbarrow(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        # shop on the right, worker runs toward it
        rrect(cv, 1280, 430, 380, 360, 6, PINK, 3, a)
        text(cv, "BREAD", 1470, 490, 34, PINK, a, "bold")
        rrect(cv, 1420, 640, 100, 150, 4, PINK, 2.5, a, False)
        for k, (lab, cc) in enumerate((("pay #1", GOLD), ("pay #2", GOLD))):
            pa = fade(t, S.w(0, "twice") - 0.3 + k * 0.4, 0.3)
            chip(cv, lab, 380 + k * 170, 400, cc, a * pa, 26)
        run = ease_io(prog(t, S.w(0, "ran") - 0.4, 2.2))
        x = lerp(330, 1250, run)
        figure(cv, x, 790, 230, WHITE, a, "run" if 0 < run < 1 else "stand", t)
        clock(cv, 960, 330, 44, t * 2.4, GREY, a)
        text(cv, "prices rising by the hour", 960, 420, 24, GREY, a)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        wheelbarrow(cv, 720, 760, 420, WHITE, b, notes=prog(t, c[1] + 0.2, 2.5), wheel_ang=t * 0.6)
        figure(cv, 470, 760, 220, WHITE, b)
        ka = fade(t, S.w(1, "children") - 0.2, 0.5)
        if ka > 0:
            nb = int(prog(t, S.w(1, "children"), 3.0) * 12)
            for k in range(nb):
                row, col_ = divmod(k, 4)
                bx = 1230 + col_ * 92 + (row % 2) * 46
                by = 790 - row * 50
                rrect(cv, bx, by, 86, 44, 4, GOLD, 2, b * ka, False, fill=GOLD, fill_a=0.25)
                line(cv, (bx + 40, by), (bx + 40, by + 44), GOLD, 1.5, b * ka * 0.7, False)
            figure(cv, 1640, 840, 140, WHITE, b * ka, "arms_up")
    d = fade(t, c[2] - 0.1, 0.5)
    if d > 0:
        coin(cv, 450, 440, 60, GREEN, d, label="$1")
        text(cv, "=", 600, 460, 60, WHITE, d)
        text(cv, "4.2 marks", 690, 462, 56, GOLD, d, "bold", align="left")
        text(cv, "1914", 450, 360, 30, PURPLE, d, "semibold")
        b2 = fade(t, S.w(2, "now") - 0.2, 0.5)
        if b2 > 0:
            coin(cv, 450, 700, 60, GREEN, d * b2, label="$1")
            text(cv, "=", 600, 720, 60, WHITE, d * b2)
            p = ease_in(prog(t, S.w(2, "now"), 2.0))
            v = 10 ** lerp(math.log10(4.2), math.log10(4.2e12), p)
            text(cv, f"{v:,.0f}", 690, 722, 56, RED, d * b2, "bold", align="left", glow=0.4)
            text(cv, "marks", 690, 776, 30, GREY, d * b2, align="left")
            text(cv, "November 1923", 450, 620, 30, PURPLE, d * b2, "semibold")


@scene("savers")
def sc_savers(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    vanish = prog(t, S.w(2, "vanished"), 0.5)
    if a > 0:
        people = [("teacher", 560, "40 years of savings"), ("widow", 960, "a pension"),
                  ("family", 1360, "war bonds")]
        for k, (word, x, lab) in enumerate(people):
            pa = fade(t, (S.w(1, word) - 0.3) if t < c[2] else 0, 0.5) if t >= c[1] - 0.5 else 0.45 * fade(t, 0, 0.5)
            pa = max(pa, 0.4 * fade(t, 0.2, 0.6))
            pose = "sad" if vanish > 0.5 else "stand"
            if word == "family":
                figure(cv, x - 50, 820, 230, WHITE, a * pa, pose)
                figure(cv, x + 40, 820, 200, WHITE, a * pa, pose)
                figure(cv, x + 110, 820, 120, WHITE, a * pa, pose)
            else:
                figure(cv, x, 820, 240, WHITE, a * pa, pose)
            ba = fade(t, S.w(1, word), 0.4) * a
            if ba > 0:
                h = 260 * ease_out(prog(t, S.w(1, word), 0.9)) * (1 - ease_in(vanish))
                bar(cv, x, 520, 110, h, GOLD, ba, t=1.0)
                text(cv, lab, x, 880, 26, GREY, ba)
                if vanish > 0:
                    particles_from_rect(cv, x, 520 - 130, 110, 260, vanish * 1.3, GOLD, n=40, seed=k + 9, a=ba)
        if vanish > 0.6:
            text(cv, "0", 960, 470, 70, RED, a * fade(t, S.w(2, "vanished") + 0.3, 0.3), "bold", glow=0.6)
    b = fade(t, c[3] - 0.1, 0.5) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    if b > 0:
        house(cv, 600, 720, 250, CYAN, b)
        document(cv, 820, 600, 150, CYAN, b, title="MORTGAGE")
        text(cv, "a whole mortgage", 700, 820, 30, CYAN, b)
        ea = fade(t, S.w(3, "barely") - 0.3, 0.4)
        text(cv, "<", 1000, 640, 90, WHITE, b * ea, "bold")
        # newspaper
        rrect(cv, 1180, 500, 240, 290, 4, GREY, 3, b * ea, fill=GREY, fill_a=0.05)
        text(cv, "DAILY", 1300, 550, 34, GREY, b * ea, "bold")
        for k in range(6):
            line(cv, (1205, 585 + k * 30), (1395, 585 + k * 30), GREY, 2, b * ea * 0.6, False)
        text(cv, "one newspaper", 1300, 840, 30, GREY, b * ea)
    d = fade(t, c[4] - 0.1, 0.5)
    if d > 0:
        text(cv, "DEBT", 640, 520, 90, CYAN, d, "xbold", glow=0.5)
        text(cv, "painless", 640, 610, 40, CYAN, d * fade(t, S.w(4, "painless") - 0.2, 0.4), "semibold")
        sa = fade(t, S.w(4, "savings") - 0.2, 0.4)
        flick = 1 - 0.6 * smooth(prog(t, S.w(4, "worthless"), 0.8))
        text(cv, "SAVINGS", 1290, 520, 90, GOLD, d * sa * flick, "xbold", glow=0.3)
        text(cv, "worthless", 1290, 610, 40, RED, d * fade(t, S.w(4, "worthless") - 0.2, 0.4), "semibold")


@scene("legacy")
def sc_legacy(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if a > 0:
        tl = ease_out(prog(t, S.w(0, "historians"), 2.0))
        x0, x1 = 420, 1500
        line(cv, (x0, 600), (lerp(x0, x1, tl), 600), PURPLE, 3, a)
        for yr, k in ((1923, 0), (1933, 1)):
            xx = lerp(x0, x1, k)
            if tl >= k - 1e-6:
                dot(cv, (xx, 600), 9, RED if k else PINK, a)
                text(cv, str(yr), xx, 660, 38, WHITE, a, "bold")
        text(cv, "hyperinflation", x0, 560, 28, PINK, a * fade(t, 0.3, 0.5))
        text(cv, "extremism", x1, 560, 28, RED, a * fade(t, S.w(0, "extremism") - 0.2, 0.5))
        # glowing crack along the timeline
        if tl > 0:
            pts = [(lerp(x0, x1, k / 30), 600 + (12 * math.sin(k * 2.3) if 0 < k < 30 else 0)) for k in range(31)]
            polyline(cv, pts, RED, 1.5, a * 0.6, t=tl, glow=True)
        ca = fade(t, c[1] - 0.1, 0.5)
        if ca > 0:
            yr = lerp(1923, 2023, ease_io(prog(t, c[1], 2.0)))
            text(cv, f"{int(yr)}", 960, 840, 64, GOLD, a * ca, "bold", glow=0.4)
            text(cv, "a century later, the fear remains", 960, 890, 26, GREY, a * ca)
    b = fade(t, c[2] - 0.1, 0.5)
    if b > 0:
        sc_ = back_out(prog(t, S.w(2, "where") - 0.2, 0.6))
        cv.save()
        cv.translate(960, 600)
        cv.scale(sc_, sc_)
        text(cv, "?", 0, 60, 260, GOLD, b * fade(t, S.w(2, "where") - 0.2, 0.3), "bold", glow=0.6)
        cv.restore()
