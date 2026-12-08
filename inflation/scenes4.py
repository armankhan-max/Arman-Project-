"""The catch (deflation, Japan), the twist (money is debt), recap and ending."""
import math

import numpy as np

from engine import scene
from gfx import *  # noqa: F401,F403
from kit import *  # noqa: F401,F403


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


@scene("catch")
def sc_catch(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.4)))
    if a > 0:
        p = back_out(prog(t, 0.6, 0.6))
        cv.save()
        cv.translate(960, 560)
        cv.scale(p, p)
        polyline(cv, [(0, -150), (150, 110), (-150, 110), (0, -150)], GOLD, 5, a)
        text(cv, "!", 0, 80, 170, GOLD, a, "xbold", glow=0.5)
        cv.restore()
    b = fade(t, c[1] - 0.1, 0.4) * (1 - smooth(prog(t, c[2] - 0.2, 0.4)))
    if b > 0:
        for k, (w0, s_, col_, y) in enumerate((("evil", "all inflation is evil", RED, 480),
                                               ("harmless", "debt is harmless", CYAN, 660))):
            ka = fade(t, S.w(1, w0) - 0.5, 0.3)
            tw = text(cv, s_, 960, y, 64, col_, b * ka, "bold")
            p = ease_out(prog(t, S.w(1, w0) + 0.1, 0.4))
            if p > 0:
                line(cv, (960 - tw / 2 - 20, y - 22), (960 - tw / 2 - 20 + (tw + 40) * p, y - 22), WHITE, 5, b * ka)
    d = fade(t, c[2] - 0.1, 0.4)
    if d > 0:
        x0, x1, y = 360, 1560, 720
        def X(v):
            return lerp(x0, x1, (v + 4) / 14)
        line(cv, (x0, y), (x1, y), GREY, 3, d)
        for v in range(-4, 11, 2):
            line(cv, (X(v), y - 10), (X(v), y + 10), GREY, 2, d, False)
            text(cv, f"{v}%", X(v), y + 50, 26, GREY, d)
        za = fade(t, S.w(2, "two") - 0.4, 0.4)
        rect_fill(cv, X(1), y - 120, X(3) - X(1), 120, GREEN, d * za * 0.18)
        draw_path(cv, poly([(X(1), y), (X(1), y - 120), (X(3), y - 120), (X(3), y)]), GREEN, 2.5, d * za)
        text(cv, "target ≈ 2%", X(2), y - 140, 32, GREEN, d * za, "bold")
        bank(cv, X(2), y - 230, 110, WHITE, d * fade(t, c[2], 0.4))
        fa = fade(t, S.w(3, "falling") - 0.3, 0.4)
        if fa > 0:
            rect_fill(cv, X(-4), y - 120, X(0) - X(-4), 120, PURPLE, d * fa * 0.18)
            draw_path(cv, poly([(X(-4), y - 120), (X(0), y - 120), (X(0), y)]), PURPLE, 2.5, d * fa)
            text(cv, "falling prices", (X(-4) + X(0)) / 2, y - 140, 32, PURPLE, d * fa, "bold")
            text(cv, "(deflation)", (X(-4) + X(0)) / 2, y + 100, 26, PURPLE, d * fa)


@scene("deflation")
def sc_deflation(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        cx, cy, R = 960, 600, 260
        nodes = [("fall", "prices fall", PURPLE), ("delay", "people wait", WHITE), ("earn", "businesses earn less", GREY),
                 ("cut", "jobs & wages cut", RED), ("debts", "debts get heavier", CYAN)]
        n = len(nodes)
        for k, (w0, lab, col_) in enumerate(nodes):
            th = -math.pi / 2 + k * 2 * math.pi / n
            x, y = cx + R * math.cos(th), cy + R * math.sin(th)
            na = fade(t, S.w(0, w0) - 0.3, 0.4)
            circle(cv, x, y, 54, col_, 3, a * na, fill=col_, fill_a=0.1)
            text(cv, "↓" if k != 4 else "↑", x, y + 20, 56, col_, a * na, "bold")
            lx = x + (90 if math.cos(th) > 0.3 else -90 if math.cos(th) < -0.3 else 0)
            ly = y + (-80 if k == 0 else 95 if abs(math.cos(th)) < 0.9 and math.sin(th) > 0.5 else 8)
            al = "left" if math.cos(th) > 0.3 else "right" if math.cos(th) < -0.3 else "center"
            text(cv, lab, lx, ly, 28, col_, a * na, "semibold", align=al)
            nxt = (k + 1) % n
            th2 = -math.pi / 2 + nxt * 2 * math.pi / n
            la = fade(t, S.w(0, nodes[nxt][0]) - 0.5, 0.4) if nxt else fade(t, S.w(0, "debts") + 0.6, 0.4)
            if la > 0:
                arc_pts = [(cx + R * math.cos(u), cy + R * math.sin(u)) for u in
                           np.linspace(th + 0.25, th + 2 * math.pi / n - 0.25, 16)]
                polyline(cv, arc_pts, GREY, 2, a * la, glow=False)
        if t > S.w(0, "debts"):
            u = (t - S.w(0, "debts")) * 1.2
            th = -math.pi / 2 + u
            dot(cv, (cx + R * math.cos(th), cy + R * math.sin(th)), 7, PURPLE, a)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        yrs = [1929, 1930, 1931, 1932, 1933]
        idx = [100, 97.7, 88.9, 80.1, 76.0]
        ax = Axes(420, 880, 1000, 520, (1929, 1933), (60, 105))
        ax.draw(cv, b, t=prog(t, c[1], 0.6), xticks=[(y, str(y)) for y in yrs], yticks=[(100, "100"), (80, "80"),
                                                                                       (60, "60")],
                grid=True, ylabel="US consumer prices (1929 = 100)")
        xs = np.linspace(1929, 1933, 80)
        p = ease_io(prog(t, c[1] + 0.5, 3.0))
        ax.curve(cv, xs, np.interp(xs, yrs, idx), PURPLE, 4.5, b, t=p)
        if p >= 1:
            text(cv, "−24%", ax.X(1933) + 20, ax.Y(76) + 12, 48, PURPLE, b, "bold", align="left", glow=0.5)
    d = fade(t, c[2] - 0.1, 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if d > 0:
        name_card(cv, 960, 380, "1933", "Irving Fisher", "the debt-deflation theory", d, PURPLE)
        sp = prog(t, c[2] + 1.2, 5.5)
        pts = []
        for k in range(int(200 * sp) + 2):
            u = k / 200
            pts.append((960 + (300 - 200 * u) * math.cos(u * 12), 640 + (80 - 50 * u) * math.sin(u * 12) + u * 260))
        if len(pts) > 1:
            polyline(cv, pts, PURPLE, 2.5, d)
            dot(cv, pts[-1], 7, RED, d)
    e = fade(t, c[3] - 0.1, 0.4)
    if e > 0:
        text(cv, "DEBT + DEFLATION", 960, 540, 96, WHITE, e, "xbold", glow=0.3)
        text(cv, "a nightmare", 960, 650, 50, RED, e * fade(t, S.w(3, "nightmare") - 0.3, 0.4), "bold", glow=0.5)


JP = [(1995, -0.1), (1996, 0.1), (1997, 1.8), (1998, 0.6), (1999, -0.3), (2000, -0.7), (2001, -0.7), (2002, -0.9),
      (2003, -0.3), (2004, 0.0), (2005, -0.3), (2006, 0.2), (2007, 0.1), (2008, 1.4), (2009, -1.4), (2010, -0.7),
      (2011, -0.3), (2012, 0.0), (2013, 0.4), (2014, 2.7), (2015, 0.8), (2016, -0.1), (2017, 0.5), (2018, 1.0),
      (2019, 0.5), (2020, 0.0)]


@scene("japan")
def sc_japan(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        text(cv, "Japan", 520, 300, 44, WHITE, a, "bold")
        base = 860
        bar(cv, 400, base, 170, 100 * 2.0, WHITE, a, t=prog(t, S.w(0, "economy") - 0.4, 0.8), label="economy",
            value="100%", size=30)
        bar(cv, 640, base, 170, 250 * 2.0, CYAN, a, t=prog(t, S.w(0, "twice") - 0.4, 1.0), label="gov. debt",
            value="over 200%", size=30)
        line(cv, (280, base), (760, base), GREY, 2, a)
        ia = fade(t, S.w(0, "prices") - 0.5, 0.5)
        if ia > 0:
            ax = Axes(980, 720, 760, 300, (1995, 2020), (-2, 4))
            ax.draw(cv, a * ia, t=prog(t, S.w(0, "prices") - 0.5, 0.6),
                    xticks=[(1995, "1995"), (2005, "2005"), (2020, "2020")],
                    yticks=[(-2, "−2%"), (0, "0%"), (2, "2%"), (4, "4%")], grid=True, ylabel="inflation")
            xs = np.linspace(1995, 2020, 200)
            ax.curve(cv, xs, np.interp(xs, [p[0] for p in JP], [p[1] for p in JP]), PURPLE, 3.5, a * ia,
                     t=ease_io(prog(t, S.w(0, "prices"), 2.5)))
            text(cv, "prices that refused to rise", 1360, 820, 28, PURPLE, a * ia)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        lc = prog(t, S.w(1, "losing") - 0.2, 1.4)
        wob = 0.15 + 0.02 * math.sin(t * 3)
        frac = lerp(wob, 1.0, ease_in(lc))
        arc(cv, 960, 760, 320, 180, 36, GREEN, 8, b)
        arc(cv, 960, 760, 320, 216, 144, RED, 3, b * 0.5)
        gauge(cv, 960, 760, 300, frac, GREEN if frac < 0.3 else RED, b)
        text(cv, "steady & predictable", 620, 820, 28, GREEN, b * fade(t, S.w(1, "steady") - 0.3, 0.4))
        text(cv, "out of control", 1300, 820, 28, RED, b * fade(t, S.w(1, "control") - 0.3, 0.4), "bold")
    d = fade(t, c[2] - 0.1, 0.5)
    if d > 0:
        pts = [(200, 820), (1100, 700)]
        polyline(cv, pts, GREEN, 4, d, t=ease_out(prog(t, c[2], 1.0)))
        walk = prog(t, c[2] + 0.3, 3.5)
        fx = lerp(300, 820, walk)
        figure(cv, fx, 820 - (fx - 200) * 120 / 900, 150, WHITE, d, "walk", t)
        text(cv, "2%: a gentle slope", 620, 900, 32, GREEN, d, "bold")
        ca = fade(t, S.w(2, "cliff") - 0.6, 0.4)
        polyline(cv, [(1100, 700), (1300, 700), (1320, 980)], RED, 4, d * ca)
        text(cv, "200%: a cliff", 1480, 660, 32, RED, d * ca, "bold", glow=0.4)


@scene("banknote")
def sc_banknote(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, c[0] - 0.2, 0.4) * (1 - smooth(prog(t, c[1] - 0.1, 0.4)))
    if a > 0:
        r = 60 + 600 * ease_out(prog(t, c[0], 1.4))
        circle(cv, 960, 560, r, GOLD, 3, a * (1 - prog(t, c[0], 1.4)))
        text(cv, "the twist", 960, 590, 90, GOLD, a, "xbold", glow=0.6)
    b = fade(t, c[1] - 0.1, 0.4)
    if b > 0:
        nw = 1240
        draw = ease_out(prog(t, S.w(1, "banknote") - 0.6, 1.4))
        nw = 1100
        banknote(cv, 960, 540, nw, GOLD, b, label=None, t=draw, sym="£")
        if draw >= 1:
            text(cv, "£5", 960 - nw * 0.36, 540 - nw * 0.46 * 0.27, 50, GOLD, b, "semibold")
            text(cv, "BANK OF ENGLAND", 960 + nw * 0.22, 540 - nw * 0.46 * 0.29, 26, GOLD, b * 0.8, "semibold")
        ma = fade(t, S.w(1, "look") - 0.4, 0.4) * (1 - smooth(prog(t, c[2] - 0.1, 0.4)))
        if ma > 0:
            mx = lerp(600, 1250, ease_io(prog(t, S.w(1, "look") - 0.4, 2.0)))
            magnifier(cv, mx, 640, 220, WHITE, b * ma)
        if t > S.w(2, "promise") - 0.4:
            words = "I promise to pay the bearer on demand the sum of five pounds"
            p = clamp((t - S.w(2, "promise") + 0.4) / (S.e(2) - S.w(2, "promise") + 0.2))
            hl = smooth(prog(t, c[3] - 0.2, 0.5))
            pa = b * (1 - 0.6 * hl)
            text(cv, "I promise to pay the bearer on demand", 960, 706, 32, WHITE, pa, "serifi",
                 chars=p * len(words))
            text(cv, "the sum of five pounds", 960, 736, 32, WHITE, pa, "serifi",
                 chars=p * len(words) - 38)
            if hl > 0:
                text(cv, "a promise to pay", 960, 250, 56, GOLD, b * hl, "bold", glow=0.5)
                da = fade(t, S.w(3, "debt") - 0.3, 0.4)
                text(cv, "= a debt", 960, 950, 64, CYAN, b * da, "xbold", glow=0.6)


@scene("moneydebt")
def sc_moneydebt(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        ra = fade(t, S.w(0, "wallet") - 0.3, 0.4)
        banknote(cv, 520, 430, 300, GOLD, a * ra, "$20", label_size=26)
        ba = fade(t, S.w(0, "banknotes") - 0.3, 0.4)
        arrow(cv, (720, 430), (1000, 430), WHITE, 3, a * ba, t=ease_out(prog(t, S.w(0, "banknotes") - 0.3, 0.6)))
        text(cv, "a promise from the central bank", 1040, 442, 34, GOLD, a * ba, "semibold", align="left")
        rb = fade(t, S.w(0, "account") - 0.3, 0.4)
        rrect(cv, 370, 640, 300, 170, 14, CYAN, 3, a * rb, True, fill=CYAN, fill_a=0.05)
        text(cv, "balance", 400, 690, 26, GREY, a * rb, align="left")
        text(cv, "$2,450", 640, 770, 48, CYAN, a * rb, "bold", align="right")
        bb = fade(t, S.w(0, "balance") - 0.3, 0.4)
        arrow(cv, (720, 725), (1000, 725), WHITE, 3, a * bb, t=ease_out(prog(t, S.w(0, "balance") - 0.3, 0.6)))
        text(cv, "money your bank owes you", 1040, 737, 34, CYAN, a * bb, "semibold", align="left")
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        figure(cv, 520, 800, 280, GOLD, b, "point")
        text(cv, "you", 520, 860, 32, GOLD, b, "bold")
        la = fade(t, S.w(1, "lender") - 0.3, 0.4)
        text(cv, "the lender", 520, 420, 44, GOLD, b * la, "xbold", glow=0.4)
        bank(cv, 1400, 800, 260, WHITE, b)
        text(cv, "the promise-maker", 1400, 860, 28, WHITE, b)
        ta = fade(t, S.w(1, "trusting") - 0.3, 0.4)
        arrow(cv, (700, 620), (1220, 620), GOLD, 3, b * ta, t=ease_out(prog(t, S.w(1, "trusting") - 0.3, 0.8)))
        text(cv, "trust", 960, 590, 36, GOLD, b * ta, "semibold")
    d = fade(t, c[2] - 0.1, 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if d > 0:
        br = prog(t, S.w(2, "breaks") - 0.8, 2.5)
        banknote(cv, 960, 560, 1000, mixc(GOLD, DIM, br * 0.7), d * (1 - 0.4 * br), "$100", label_size=46)
        words = "I promise to pay"
        text(cv, words, 960, 780, 48, WHITE, d * (1 - 0.85 * br), "serifi")
        if br > 0:
            rng = np.random.default_rng(4)
            for k in range(6):
                x0, y0 = 960 + rng.uniform(-400, 400), 560 + rng.uniform(-200, 200)
                pts = [(x0, y0)]
                for j in range(8):
                    pts.append((pts[-1][0] + rng.uniform(-40, 40), pts[-1][1] + rng.uniform(-35, 35)))
                polyline(cv, pts, RED, 2, d, t=clamp(br * 1.4 - k * 0.08))
    e = fade(t, c[3] - 0.1, 0.5) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    if e > 0:
        ha = fade(t, S.w(3, "headlines") - 0.4, 0.3)
        shake = 5 * math.sin(t * 50) * (1 - prog(t, S.w(3, "headlines") - 0.4, 0.5))
        rrect(cv, 300 + shake, 360, 560, 420, 6, WHITE, 3, e * ha, True, fill=WHITE, fill_a=0.04)
        text(cv, "THE DAILY", 580 + shake, 420, 30, GREY, e * ha, "bold")
        text(cv, "GOVERNMENT", 580 + shake, 520, 54, WHITE, e * ha, "xbold")
        text(cv, "DEFAULTS!", 580 + shake, 590, 54, RED, e * ha, "xbold", glow=0.4)
        for k in range(4):
            line(cv, (340 + shake, 650 + k * 30), (820 + shake, 650 + k * 30), GREY, 2, e * ha * 0.5, False)
        ia = fade(t, S.w(3, "inflation") - 0.3, 0.4)
        if ia > 0:
            p = prog(t, S.w(3, "inflation"), 8.0)
            h = 360 * (1 - 0.45 * p)
            rect_fill(cv, 1220, 780 - h, 220, h, GOLD, e * ia * 0.3)
            draw_path(cv, poly([(1220, 780), (1220, 780 - h), (1440, 780 - h), (1440, 780)]), GOLD, 2.5, e * ia)
            text(cv, "the money everyone holds", 1330, 830, 26, GOLD, e * ia)
            na = fade(t, S.w(3, "announcement") - 0.3, 0.4)
            text(cv, "a little at a time", 1330, 360, 30, WHITE, e * fade(t, S.w(3, "little") - 0.3, 0.4), "semibold")
            text(cv, "no announcement", 1330, 900, 30, RED, e * na, "bold")
    f = fade(t, c[4] - 0.1, 0.5)
    if f > 0:
        text(cv, "not the opposite of debt", 960, 500, 64, CYAN, f * fade(t, S.w(4, "opposite") - 0.4, 0.4), "bold")
        text(cv, "a default nobody announces", 960, 640, 78, RED, f * fade(t, S.w(4, "default") - 0.3, 0.4), "xbold",
             glow=0.6)


@scene("recap")
def sc_recap(cv, t, S):
    n = 8
    k = -1
    for i in range(1, 9):
        if t >= S.c(i) - 0.3:
            k = i - 1
    a0 = fade(t, 0, 0.4)
    # progress dots
    for i in range(n):
        x = 960 + (i - (n - 1) / 2) * 50
        on = i <= k
        dot(cv, (x, 990), 7 if i == k else 5, GOLD if on else DIM, a0 * (1 if on else 0.6), glow=on)
    if k < 0:
        text(cv, "so far", 960, 560, 60, GOLD, a0 * fade(t, 0.3, 0.5), "bold")
        return
    st = S.c(k + 1) - 0.3
    en = S.c(k + 2) - 0.3 if k + 2 < len(S.lines) else S.dur
    a = fade(t, st, 0.4) * (1 - smooth(prog(t, en - 0.35, 0.3)))
    lt = t - st
    if k == 0:
        banknote(cv, 760, 560, 440, GOLD, a * (1 - 0.6 * prog(lt, 1.5, 2.0)), "$100")
        text(cv, "1913 → today", 760, 790, 34, PURPLE, a, "semibold")
        text(cv, "−97%", 1300, 590, 110, RED, a * fade(lt, 1.0, 0.4), "xbold", glow=0.6)
    elif k == 1:
        for i, (x, y) in enumerate([(560 + (q % 5) * 40, 470 + (q // 5) * 40) for q in range(25)]):
            coconut(cv, x, y, 14, (190, 135, 80), a, glow=False)
        for i, (x, y) in enumerate([(1200 + (q % 10) * 38, 470 + (q // 10) * 40) for q in range(50)]):
            if i < 25 + int(25 * prog(lt, 0.5, 1.5)):
                coin(cv, x, y, 14, GOLD, a, glow=False)
        text(cv, "same coconuts", 640, 730, 30, (190, 135, 80), a, "semibold")
        text(cv, "more coins", 1370, 730, 30, GOLD, a, "semibold")
    elif k == 2:
        u = lerp(400, 260, ease_io(prog(lt, 0.3, 3.0)))
        rrect(cv, 960 - u / 2, 520, u, 50, 6, GOLD, 3, a, True, fill=GOLD, fill_a=0.15)
        for q in range(1, 10):
            xx = 960 - u / 2 + u * q / 10
            line(cv, (xx, 520), (xx, 538), GOLD, 1.5, a, False)
        text(cv, "the money illusion", 960, 700, 50, GOLD, a * fade(lt, 2.0, 0.5), "bold", glow=0.4)
    elif k == 3:
        ax = Axes(560, 820, 800, 400, (0, 70), (0, 1.05))
        ax.draw(cv, a, t=prog(lt, 0, 0.5), xlabel="years")
        xs = np.linspace(0, 70, 140)
        ax.curve(cv, xs, 1.02 ** -xs, GOLD, 4, a, t=ease_io(prog(lt, 0.2, 1.8)))
        ax.curve(cv, xs, 1.2 ** -xs, RED, 4, a, t=ease_io(prog(lt, 2.4, 1.2)))
        text(cv, "decades", ax.X(35) + 20, ax.Y(0.5) - 20, 30, GOLD, a * fade(lt, 1.6, 0.4), "bold", align="left")
        text(cv, "hours", ax.X(4) + 20, ax.Y(0.5), 30, RED, a * fade(lt, 3.2, 0.4), "bold", align="left")
    elif k == 4:
        headers(cv, a, y=400)
        for i, s_ in enumerate(("visible", "chosen", "fixed")):
            text(cv, s_, 480, 520 + i * 70, 40, CYAN, a * fade(lt, 0.4 + i * 0.4, 0.3), "semibold")
        for i, s_ in enumerate(("invisible", "imposed on everyone", "savers → borrowers")):
            text(cv, s_, 1440, 520 + i * 70, 40, RED, a * fade(lt, 2.4 + i * 0.7, 0.3), "semibold")
    elif k == 5:
        for g in range(3):
            m = 2 ** g
            for i in range(m):
                y = 560 + (i - (m - 1) / 2) * 140
                la = fade(lt, 0.3 + g * 0.7, 0.3)
                atom(cv, 600 + g * 360, y, 30, ORANGE, a * la, lt + i)
                if g:
                    py = 560 + (i // 2 - (m // 2 - 1) / 2) * 140
                    line(cv, (600 + (g - 1) * 360 + 30, py), (600 + g * 360 - 30, y), ORANGE, 2, a * la, False)
        text(cv, "a chain reaction", 960, 860, 34, ORANGE, a, "semibold")
    elif k == 6:
        op = ease_out(prog(lt, 0.8, 1.2))
        glow_blob(cv, 960, 640, 320, RED, 0.25 * a * (0.4 + op))
        door(cv, 960, 860, 240, 440, RED, a, open_=op, glow_c=RED)
        text(cv, "where debt goes to hide", 960, 930, 34, RED, a, "semibold")
    elif k == 7:
        fd = prog(lt, 1.8, 3.0)
        banknote(cv, 960, 540, 800, mixc(GOLD, DIM, fd), a * (1 - 0.5 * fd), "$100", label_size=40)
        text(cv, "a promise", 960, 820, 56, GOLD, a * (1 - 0.6 * fd), "xbold", glow=0.4)


@scene("ending")
def sc_ending(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, c[1] - 0.3, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if a > 0:
        banknote(cv, 960, 560, 460, GOLD, a, "$100")
        frac = 1 - 0.02 * prog(t, c[1], 9) - 0.001 * math.sin(t)
        arc(cv, 960, 560, 330, -90, 360 * frac, GOLD, 4, a * 0.9)
        arc(cv, 960, 560, 330, -90 + 360 * frac, 360 * (1 - frac), DIM, 4, a * 0.9, False)
        for q in range(60):
            ang = math.radians(q * 6 - 90)
            l_ = 14 if q % 5 == 0 else 7
            line(cv, (960 + 352 * math.cos(ang), 560 + 352 * math.sin(ang)),
                 (960 + (352 + l_) * math.cos(ang), 560 + (352 + l_) * math.sin(ang)), GREY, 1.5, a * 0.6, False)
        hand = math.radians(-90 + (t - c[1]) * 2.0)
        line(cv, (960 + 300 * math.cos(hand), 560 + 300 * math.sin(hand)),
             (960 + 345 * math.cos(hand), 560 + 345 * math.sin(hand)), WHITE, 3, a)
        text(cv, "2% a year", 960, 960, 34, GOLD, a * fade(t, S.w(1, "two") - 0.3, 0.4), "semibold")
    b = fade(t, c[2] - 0.1, 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if b > 0:
        qa = fade(t, S.w(2, "how") - 0.3, 0.4)
        tw = text(cv, "How much money do I have?", 960, 470, 62, GREY, b * qa * (1 - 0.5 * prog(t, S.w(2, "what"), 0.5)),
                  "bold")
        p = ease_out(prog(t, S.w(2, "what") - 0.4, 0.4))
        if p > 0:
            line(cv, (960 - tw / 2 - 20, 448), (960 - tw / 2 - 20 + (tw + 40) * p, 448), RED, 5, b * qa)
        wa = fade(t, S.w(2, "what") - 0.2, 0.4)
        text(cv, "What will it buy?", 960, 660, 96, GOLD, b * wa, "xbold", glow=0.6)
    d = fade(t, c[3] - 0.1, 0.5) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    if d > 0:
        # wireframe room (one-point perspective)
        fr = (660, 330, 1260, 690)
        corners = [((0, 0), (fr[0], fr[1])), ((W, 0), (fr[2], fr[1])), ((0, H), (fr[0], fr[3])),
                   ((W, H), (fr[2], fr[3]))]
        for p0, p1 in corners:
            line(cv, p0, p1, (70, 80, 110), 2, d, False)
        rrect(cv, fr[0], fr[1], fr[2] - fr[0], fr[3] - fr[1], 0, (70, 80, 110), 2, d, False)
        # window on the back wall with the debt monster far away
        rrect(cv, 840, 400, 240, 170, 2, (90, 100, 130), 2, d, False)
        ma = fade(t, S.w(3, "debt") - 0.3, 0.5)
        mx = 960 + 30 * math.sin(t * 0.8)
        circle(cv, mx, 500, 26, CYAN, 2.5, d * ma, fill=CYAN, fill_a=0.15)
        dot(cv, (mx - 9, 495), 3, CYAN, d * ma, False)
        dot(cv, (mx + 9, 495), 3, CYAN, d * ma, False)
        text(cv, "debt: you can see it coming", 960, 620, 24, CYAN, d * ma)
        ra = fade(t, S.w(3, "already") - 0.4, 0.8)
        if ra > 0:
            mist(cv, 960, 760, 1500, 520, t, RED, 120, d * ra)
            glow_blob(cv, 960, 820, 700, RED, 0.12 * d * ra)
            text(cv, "inflation: already in the room", 960, 900, 34, RED, d * ra, "bold", glow=0.4)
    e = fade(t, c[4] - 0.1, 0.6)
    if e > 0:
        logo(cv, 960, 430, 120, e, t, draw=prog(t, c[4], 1.6))
        wordmark(cv, 960, 680, 84, e * fade(t, c[4] + 0.8, 0.6))
        text(cv, "the physics of money", 960, 735, 30, GOLD, e * fade(t, c[4] + 1.2, 0.6), "semibold")
        ca = fade(t, S.w(4, "comments") - 0.4, 0.4)
        rrect(cv, 760, 800, 400, 70, 35, WHITE, 2, e * ca * (1 - smooth(prog(t, S.w(4, "thanks") - 0.2, 0.4))),
              True)
        text(cv, "which money mystery next?", 960, 845, 26, WHITE,
             e * ca * (1 - smooth(prog(t, S.w(4, "thanks") - 0.2, 0.4))))
        sa = fade(t, S.w(4, "thanks") - 0.2, 0.5)
        subscribe_button(cv, 960, 860, 120, e * sa, pressed=smooth(prog(t, S.w(4, "see") - 0.3, 0.3)))


def mist(cv, x, y, w_, h_, t, c=RED, n=40, a=1.0, seed=2):
    rng = np.random.default_rng(seed)
    px = rng.uniform(-w_ / 2, w_ / 2, n)
    py = rng.uniform(-h_ / 2, h_ / 2, n)
    ph = rng.uniform(0, 6.28, n)
    for i in range(n):
        dot(cv, (x + px[i] + 14 * math.sin(t * 0.7 + ph[i]), y + py[i] + 10 * math.cos(t * 0.6 + ph[i])), 2.2, c,
            a * (0.35 + 0.3 * math.sin(t * 1.5 + ph[i])))
