"""Island, supply, shrinking ruler, money illusion, subscribe, half-life, dial, ratchet."""
import math

import numpy as np

from engine import scene
from gfx import *  # noqa: F401,F403
from kit import *  # noqa: F401,F403

COCO = (190, 135, 80)


def grid_pts(cx, cy, n_cols, n_rows, sp):
    w_ = (n_cols - 1) * sp
    h_ = (n_rows - 1) * sp
    return [(cx - w_ / 2 + (k % n_cols) * sp, cy - h_ / 2 + (k // n_cols) * sp) for k in range(n_cols * n_rows)]


@scene("island", waves=True)
def sc_island(cv, t, S):
    c = [S.c(i) for i in range(8)]
    # island: big at first, then small at the bottom
    sh = ease_io(prog(t, c[1] - 0.2, 1.0))
    ia = fade(t, 0, 0.4) * (1 - 0.65 * sh) * (1 - smooth(prog(t, c[5] - 0.2, 0.6)))
    iy, iw = lerp(800, 960, sh), lerp(900, 520, sh)
    island(cv, 960, iy, iw, ia, t)
    palm(cv, 960, iy - iw * 0.08, lerp(320, 180, sh), GREEN, ia, 0.05 * math.sin(t * 1.3))
    if t < c[1] + 0.3:
        ca = fade(t, S.w(0, "coconuts") - 0.2, 0.4) * (1 - sh)
        for k in range(3):
            coconut(cv, 1180 + k * 70, 690, 26, COCO, ca * back_out(prog(t, S.w(0, "coconuts") + k * 0.12, 0.4)))
    ga = 1 - 0.9 * smooth(prog(t, c[7] - 0.1, 0.6))
    # coconut grid
    cgx, cgy = 450, 470
    tw = S.w(1, "coconuts")
    nco = int(100 * ease_out(prog(t, tw - 0.3, 1.2)))
    pulse = 0.0
    if t > c[4]:
        pulse = 0.5 + 0.5 * math.sin((t - c[4]) * 6) if t < c[4] + 3 else 0
    for i, (x, y) in enumerate(grid_pts(cgx, cgy, 10, 10, 27)):
        if i >= nco:
            break
        coconut(cv, x, y, 10 + 1.5 * pulse, COCO, ga, glow=False)
    if nco:
        lab = "100 coconuts" if t < c[4] else "still 100 coconuts"
        text(cv, lab, cgx, 660, 30, COCO, ga * fade(t, tw, 0.4), "semibold")
    # coins: block A (then block B from the chief)
    tw2 = S.w(1, "coins")
    ncoin = int(100 * ease_out(prog(t, tw2 - 0.3, 1.2)))
    split = ease_io(prog(t, S.w(3, "creates") - 0.4, 0.8))
    ax_ = lerp(1450, 1310, split)
    for i, (x, y) in enumerate(grid_pts(ax_, cgy, 10, 10, 25)):
        if i >= ncoin:
            break
        coin(cv, x, y, 9.5, GOLD, ga, glow=False)
    nb = int(100 * ease_out(prog(t, S.w(3, "another") - 0.1, 1.4)))
    for i, (x, y) in enumerate(grid_pts(1590, cgy, 10, 10, 25)):
        if i >= nb:
            break
        coin(cv, x, y, 9.5, GOLD, ga, glow=False)
        if i > nb - 8:
            dot(cv, (x, y), 4, WHITE, 0.8 * ga)
    if ncoin:
        lab = "100 coins" if nb == 0 else f"{100 + nb} coins"
        text(cv, lab, lerp(1450, 1450, split), 660, 30, GOLD, ga * fade(t, tw2, 0.4), "semibold")
    # chief
    cha = fade(t, S.w(3, "chief") - 0.3, 0.5) * (1 - smooth(prog(t, c[5] - 0.2, 0.6)))
    if cha > 0:
        figure(cv, 960, 880, 200, WHITE, cha, "arms_up" if t > S.w(3, "creates") else "stand")
        hd = (960, 880 - 200 * 0.78 - 200 * 0.11 * 1.15)
        polyline(cv, [(hd[0] - 24, hd[1] - 22), (hd[0] - 24, hd[1] - 46), (hd[0] - 12, hd[1] - 34),
                      (hd[0], hd[1] - 50), (hd[0] + 12, hd[1] - 34), (hd[0] + 24, hd[1] - 46),
                      (hd[0] + 24, hd[1] - 22), (hd[0] - 24, hd[1] - 22)], GOLD, 2.5, cha)
        text(cv, "the chief", 960, 930, 26, GREY, cha)
    # equation in the middle
    ea = fade(t, S.w(2, "sells") - 0.3, 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.4)))
    ea2 = fade(t, S.w(5, "rises") - 0.3, 0.5) * (1 - smooth(prog(t, c[7] - 0.2, 0.5)))
    for a, n in ((ea, 1), (ea2, 2)):
        if a <= 0:
            continue
        coconut(cv, 850, 470, 30, COCO, a)
        text(cv, "=", 920, 490, 56, WHITE, a, "bold")
        for k in range(n):
            coin(cv, 990 + k * 74, 470, 30, GOLD, a * back_out(prog(t, S.w(5, "rises") + k * 0.25, 0.4)) if n == 2
                 else a, label="1")
        text(cv, "1 coconut = " + ("1 coin" if n == 1 else "2 coins"), 960, 560, 28, WHITE, a, "semibold")
    # chasing arrows
    ca = fade(t, S.w(5, "chasing") - 0.2, 0.4) * (1 - smooth(prog(t, c[6] - 0.2, 0.5)))
    if ca > 0:
        for k in range(3):
            y = 380 + k * 90
            arrow(cv, (1150, y), (640, y), GOLD, 2.5, ca * 0.8, t=ease_out(prog(t, S.w(5, "chasing") + k * 0.15, 0.6)))
    # buys half as much
    ha = fade(t, S.w(6, "every") - 0.3, 0.5) * (1 - smooth(prog(t, c[7] - 0.2, 0.5)))
    if ha > 0:
        coin(cv, 690, 820, 34, GOLD, ha, label="1")
        text(cv, "one coin buys", 750, 790, 26, GREY, ha, align="left")
        p = ease_io(prog(t, S.w(6, "half"), 1.2))
        line(cv, (750, 830), (1250, 830), FAINT, 2, ha, False)
        line(cv, (750, 830), (750 + 500 * lerp(1, 0.5, p), 830), GOLD, 6, ha)
        text(cv, f"{lerp(1, 0.5, p):.1f} coconut".replace("1.0 coconut", "1 coconut"), 1280, 840, 28, WHITE, ha,
             "semibold", align="left")
    fa = fade(t, c[7] + 0.4, 0.5)
    if fa > 0:
        text(cv, "too much money", 960, 520, 84, GOLD, fa, "xbold", glow=0.5)
        text(cv, "chasing", 960, 600, 34, GREY, fa * fade(t, S.w(7, "chasing") - 0.1, 0.3))
        text(cv, "too few goods", 960, 700, 84, COCO, fa * fade(t, S.w(7, "few") - 0.2, 0.3), "xbold", glow=0.4)


@scene("supply")
def sc_supply(cv, t, S):
    c0, c1 = S.c(0), S.c(1)
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c1 - 0.2, 0.5)))
    if a > 0:
        oa = fade(t, S.w(0, "oil") - 0.4, 0.4)
        oil_drop(cv, 640, 540, 220, ORANGE, a * oa)
        chip(cv, "war cuts off oil", 640, 760, ORANGE, a * oa, 28)
        wa = fade(t, S.w(0, "drought") - 0.4, 0.4)
        wheat(cv, 1280, 660, 260, GOLD, a * wa)
        chip(cv, "drought ruins a harvest", 1280, 760, GOLD, a * wa, 28)
        for x, w0 in ((640, "oil"), (1280, "drought")):
            pa = fade(t, S.w(0, w0) + 0.3, 0.4)
            arrow(cv, (x + 170, 620), (x + 170, 480), PINK, 4, a * pa, t=ease_out(prog(t, S.w(0, w0) + 0.3, 0.5)))
            text(cv, "prices", x + 170, 455, 24, PINK, a * pa)
        text(cv, "scarcity", 960, 360, 36, GREY, a * fade(t, S.w(0, "scarce") - 0.2, 0.4), "semibold")
        # 'real economies are complicated': a web of buyers and sellers
        wa = fade(t, 0.2, 0.6) * (1 - smooth(prog(t, S.w(0, "oil") - 0.8, 0.6)))
        if wa > 0:
            rng = np.random.default_rng(8)
            P = [(960 + 520 * math.cos(k * 2.4) * (0.35 + 0.65 * ((k * 0.37) % 1)),
                  600 + 260 * math.sin(k * 2.4) * (0.35 + 0.65 * ((k * 0.37) % 1))) for k in range(22)]
            for i in range(22):
                for j in (i + 3, i + 7):
                    if j < 22:
                        u = prog(t, 0.2 + i * 0.08, 0.6)
                        line(cv, P[i], lerp2(P[i], P[j], ease_out(u)), GREY, 1.2, a * wa * 0.5, False)
            cols = [GOLD, CYAN, PINK, GREEN, ORANGE]
            for i, p in enumerate(P):
                pp = (p[0] + 6 * math.sin(t * 1.3 + i), p[1] + 6 * math.cos(t * 1.1 + i))
                dot(cv, pp, 7, cols[i % 5], a * wa * fade(t, 0.2 + i * 0.06, 0.3))
    b = fade(t, c1, 0.5)
    if b > 0:
        ax = Axes(420, 880, 1080, 560, (0, 10), (0, 10))
        ax.draw(cv, b, t=prog(t, c1, 0.6), xlabel="time")
        xs = np.linspace(0, 10, 120)
        money = 1 + 9 * (np.exp(xs * 0.42) - 1) / (math.exp(4.2) - 1)
        goods = 1 + 0.18 * xs
        p = ease_io(prog(t, c1 + 0.6, 5.0))
        ax.curve(cv, xs, goods, GREEN, 4, b, t=p)
        hm = ax.curve(cv, xs, money, GOLD, 4, b, t=p)
        if p > 0.35:
            k = int(p * 119)
            text(cv, "money", ax.X(xs[k]) + 14, ax.Y(money[k]) - 12, 30, GOLD, b, "semibold", align="left")
            text(cv, "stuff to buy", ax.X(xs[k]) + 14, ax.Y(goods[k]) + 10, 30, GREEN, b, "semibold", align="left")
        if p > 0.6:
            k = int(p * 119)
            xg = ax.X(xs[k]) - 60
            arrow(cv, (xg, ax.Y(goods[k - 6])), (xg, ax.Y(money[k - 6]) + 14), PINK, 3, b * prog(p, 0.6, 0.2))
            text(cv, "prices", xg - 16, (ax.Y(goods[k - 6]) + ax.Y(money[k - 6])) / 2, 28, PINK,
                 b * prog(p, 0.6, 0.2), "semibold", align="right")


def sticks(cv, x0, y, length, unit, c, a, vertical=False):
    """Lay metre sticks end to end along a length; returns count."""
    n = length / unit
    k = 0
    pos = 0.0
    while pos < length - 0.5:
        seg = min(unit, length - pos)
        if vertical:
            rrect(cv, x0 - 12, y - pos - seg, 24, seg, 4, c, 2, a, False, fill=c, fill_a=0.12)
            for q in range(1, 10):
                yy = y - pos - unit * q / 10
                if yy > y - pos - seg:
                    line(cv, (x0 - 12, yy), (x0 - 4, yy), c, 1.2, a * 0.7, False)
        else:
            rrect(cv, x0 + pos, y - 12, seg, 24, 4, c, 2, a, False, fill=c, fill_a=0.12)
            for q in range(1, 10):
                xx = x0 + pos + unit * q / 10
                if xx < x0 + pos + seg:
                    line(cv, (xx, y - 12), (xx, y - 4), c, 1.2, a * 0.7, False)
        pos += unit
        k += 1
    return n


@scene("ruler")
def sc_ruler(cv, t, S):
    c = [S.c(i) for i in range(5)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    shrink = ease_io(prog(t, c[2] + 0.4, max(2.0, c[3] + 4.0 - c[2])))
    unit = lerp(260, 180, shrink)
    if a > 0:
        # one metre stick on top
        ma = fade(t, 0.3, 0.5)
        rrect(cv, 960 - unit / 2, 330, unit, 34, 5, GOLD, 3, a * ma, True, fill=GOLD, fill_a=0.15)
        for q in range(1, 10):
            xx = 960 - unit / 2 + unit * q / 10
            line(cv, (xx, 330), (xx, 342 + (6 if q == 5 else 0)), GOLD, 1.5, a * ma, False)
        text(cv, "1 metre", 960, 300, 28, GOLD, a * ma, "semibold")
        if t > c[2]:
            yr = 1 + int(prog(t, c[2] + 0.4, max(2.0, c[3] + 4.0 - c[2])) * 6)
            text(cv, f"year {yr}", 960 + 330, 355, 26, PURPLE, a * fade(t, c[2], 0.4), "semibold")
        # table
        ta = fade(t, c[1] - 0.2, 0.6)
        tx0, tx1, ty = 360, 880, 760
        line(cv, (tx0, ty), (tx1, ty), WHITE, 4, a * ta)
        line(cv, (tx0 + 30, ty), (tx0 + 30, ty + 170), WHITE, 4, a * ta)
        line(cv, (tx1 - 30, ty), (tx1 - 30, ty + 170), WHITE, 4, a * ta)
        sticks(cv, tx0, ty - 40, tx1 - tx0, unit, GOLD, a * ta)
        val = (tx1 - tx0) / unit
        text(cv, f"table: {val:.1f} m", (tx0 + tx1) / 2, ty - 80, 36, WHITE, a * ta, "bold")
        # door
        da = fade(t, S.w(3, "door") - 0.4, 0.5) if t > c[3] else fade(t, c[1] + 1.0, 0.6) * 0.0
        da = max(da, fade(t, c[1] + 0.6, 0.6))
        dx, dyb, dh = 1350, 930, 520
        rrect(cv, dx - 120, dyb - dh, 240, dh, 4, CYAN, 3, a * da)
        dot(cv, (dx + 85, dyb - dh / 2), 6, CYAN, a * da)
        sticks(cv, dx - 175, dyb, dh, unit, GOLD, a * da, vertical=True)
        text(cv, f"door: {dh / unit:.1f} m", dx + 290, dyb - dh / 2, 36, WHITE, a * da, "bold")
        if t > c[3]:
            ga = fade(t, S.w(3, "nothing") - 0.3, 0.5)
            text(cv, "same table, same door", 960, 1010, 28, GREEN, a * ga, "semibold")
    b = fade(t, c[4] - 0.1, 0.5)
    if b > 0:
        p = ease_io(prog(t, S.w(4, "shrinking") - 2.5, 3.0))
        bread(cv, 640, 620, 340, ORANGE, b)
        tag(cv, 1180, 560, f"${lerp(2.0, 2.9, p):.2f}", PINK, b, 64)
        text(cv, "the bread didn't change", 640, 800, 28, GREY, b * fade(t, S.w(4, "valuable") - 0.3, 0.5))
        coin(cv, 1180, 780, lerp(60, 41, p), GOLD, b, label="$1")
        text(cv, "the dollar did", 1180, 880, 28, GOLD, b * fade(t, S.w(4, "ruler") - 0.3, 0.5), "semibold")


@scene("illusion")
def sc_illusion(cv, t, S):
    c = [S.c(i) for i in range(3)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[1] - 0.2, 0.5)))
    if a > 0:
        items = [(480, "bread", 2.00, 2.60), (960, "rent", 900, 1170), (1440, "fuel", 1.50, 1.95)]
        p = ease_io(prog(t, 0.5, c[1] - 1.0))
        for x, lab, v0, v1 in items:
            v = lerp(v0, v1, p)
            s = f"${v:,.0f}" if v0 > 100 else f"${v:.2f}"
            tag(cv, x, 520, s, PINK, a, 54)
            text(cv, lab, x, 640, 30, GREY, a)
        ra = fade(t, S.w(0, "ruler") - 0.3, 0.5)
        rrect(cv, 960 - lerp(130, 90, p), 780, lerp(260, 180, p), 30, 5, GOLD, 2, a * ra * 0.6, False,
              fill=GOLD, fill_a=0.1)
        text(cv, "the ruler (barely noticed)", 960, 850, 24, GREY, a * ra * 0.8)
    b = fade(t, c[1] - 0.1, 0.5) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if b > 0:
        name_card(cv, 960, 430, "1928", "Irving Fisher", "American economist", b, PURPLE)
        ia = fade(t, S.w(1, "illusion") - 0.2, 0.5)
        text(cv, "the money illusion", 960, 720, 72, GOLD, b * ia, "xbold", glow=0.5)
    d = fade(t, c[2] - 0.1, 0.5)
    if d > 0:
        base = 720
        bar(cv, 640, base, 170, 5 * 50, GREEN, d, t=prog(t, S.w(2, "five") - 0.2, 0.8), label="your pay",
            value="+5%", size=34)
        pa = prog(t, S.w(2, "seven") - 0.2, 0.8)
        bar(cv, 960, base, 170, 7 * 50, PINK, d * fade(t, S.w(2, "seven") - 0.3, 0.3), t=pa, label="prices",
            value="+7%", size=34)
        ra = fade(t, S.w(2, "poorer") - 0.4, 0.4)
        if ra > 0:
            hh = 2 * 50 * ease_out(prog(t, S.w(2, "poorer") - 0.4, 0.6))
            rect_fill(cv, 1280 - 85, base, 170, hh, RED, d * ra * 0.25)
            draw_path(cv, poly([(1195, base), (1195, base + hh), (1365, base + hh), (1365, base)]), RED, 2.5, d * ra)
            text(cv, "−2%", 1280, base + hh + 50, 40, RED, d * ra, "bold", glow=0.5)
            text(cv, "what it really buys", 1280, base - 30, 26, GREY, d * ra)
        line(cv, (480, base), (1440, base), GREY, 2, d)


@scene("subscribe")
def sc_subscribe(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[3] - 0.3, 0.5)))
    if a > 0:
        tw = S.w(1, "subscribing")
        pressed = smooth(prog(t, tw + 0.1, 0.25))
        bs = 150 * (1 - 0.06 * math.sin(math.pi * prog(t, tw, 0.3)))
        subscribe_button(cv, 880, 560, bs, a * fade(t, c[1] - 0.2, 0.5), pressed)
        mv = ease_io(prog(t, tw - 1.2, 1.1))
        cx_, cy_ = lerp(1300, 900, mv), lerp(860, 575, mv)
        nw = S.w(1, "notifications")
        mv2 = ease_io(prog(t, nw - 0.9, 0.8))
        cx_, cy_ = lerp(cx_, 1235, mv2), lerp(cy_, 580, mv2)
        cursor(cv, cx_, cy_, 40, a * fade(t, c[1] + 0.3, 0.4))
        ring = prog(t, nw, 1.4)
        bell(cv, 1200, 560, 80, WHITE if ring == 0 else GOLD, a * fade(t, c[1] - 0.2, 0.5),
             swing=math.sin(ring * 25) * (1 - ring) if ring > 0 else 0)
        ga = fade(t, c[2] - 0.2, 0.5)
        if ga > 0:
            ax = Axes(760, 900, 400, 160, (0, 10), (0, 10))
            xs = np.linspace(0, 10, 50)
            ax.curve(cv, xs, 0.5 + 9 * (xs / 10) ** 2.2, GREEN, 3.5, a * ga, t=ease_out(prog(t, c[2], 2.0)))
            text(cv, "the channel", 960, 950, 24, GREY, a * ga)
    b = fade(t, c[3] - 0.1, 0.5)
    if b > 0:
        u = lerp(320, 220, ease_io(prog(t, c[3] + 0.2, 1.6)))
        rrect(cv, 960 - u / 2, 520, u, 40, 5, GOLD, 3, b, True, fill=GOLD, fill_a=0.15)
        for q in range(1, 10):
            xx = 960 - u / 2 + u * q / 10
            line(cv, (xx, 520), (xx, 534), GOLD, 1.5, b, False)


@scene("atoms")
def sc_atoms(cv, t, S):
    c = [S.c(i) for i in range(4)]
    rng = np.random.default_rng(5)
    order = rng.permutation(32)
    pts = grid_pts(960, 560, 8, 4, 130)
    hl = 2.0
    td = t - (S.w(1, "decay") - 0.2)
    gone_n = 0
    if td > 0:
        halvings = td / hl
        remaining = 32 * 0.5 ** halvings
        gone_n = int(round(32 - remaining))
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    morph = smooth(prog(t, S.w(2, "money") - 0.3, 0.8))
    if a > 0:
        for i, (x, y) in enumerate(pts):
            rank = int(np.where(order == i)[0][0])
            dec = 1.0 if rank < gone_n else 0.0
            if morph < 1:
                atom(cv, x, y, 40, CYAN, a * (1 - morph), t + i, decayed=dec)
            if morph > 0:
                coin(cv, x, y, 34, mixc(GOLD, DIM, dec), a * morph * (1 - 0.55 * dec), glow=dec < 1)
        chip(cv, "half-life", 960, 300, CYAN if morph < 0.5 else GOLD, a * fade(t, S.w(0, "half") - 0.3, 0.4), 32)
        if td > 0:
            rem = 32 - gone_n
            text(cv, f"remaining: {rem} of 32", 960, 860, 32, WHITE, a * (1 - morph), "semibold")
            if morph > 0:
                text(cv, "value remaining", 960, 860, 32, GOLD, a * morph, "semibold")
    b = fade(t, c[3] - 0.1, 0.5)
    if b > 0:
        xs = np.linspace(0, 30, 90)
        ax1 = Axes(300, 820, 560, 380, (0, 30), (0, 2.6))
        ax1.draw(cv, b, t=prog(t, c[3], 0.6), xlabel="years", ylabel="prices")
        ax1.curve(cv, xs, 1.03 ** xs, PINK, 4, b, t=ease_io(prog(t, S.w(3, "rise"), 2.0)))
        text(cv, "+3% every year", 560, 400, 30, PINK, b * fade(t, S.w(3, "percentage") - 0.3, 0.4), "semibold")
        ax2 = Axes(1080, 820, 560, 380, (0, 30), (0, 1.1))
        ax2.draw(cv, b, t=prog(t, c[3] + 0.3, 0.6), xlabel="years", ylabel="buying power")
        ax2.curve(cv, xs, 1.03 ** -xs, GOLD, 4, b, t=ease_io(prog(t, S.w(3, "shrinks"), 2.0)))
        text(cv, "−3% of what's left, every year", 1360, 400, 30, GOLD, b * fade(t, S.w(3, "fraction") - 0.3, 0.4),
             "semibold")


@scene("decay")
def sc_decay(cv, t, S):
    c = [S.c(i) for i in range(6)]
    a = fade(t, 0, 0.4)
    ax = Axes(300, 900, 1050, 600, (0, 60), (0, 1.05))
    ax.draw(cv, a, t=prog(t, 0, 0.7), xlabel="years", ylabel="what your money buys",
            xticks=[(0, "0"), (10, "10"), (20, "20"), (30, "30"), (40, "40"), (50, "50"), (60, "60")],
            yticks=[(1.0, "100%"), (0.5, "50%"), (0.0, "0%")])
    xs = np.linspace(0, 60, 240)
    curves = [(0.02, GOLD, c[0] + 0.5, 4.5, 35, "2%"), (0.05, ORANGE, c[4] - 0.2, 1.8, 14, "5%"),
              (0.10, RED, c[5] - 0.2, 1.4, 7, "10%")]
    for r, col_, st, du, hl, lab in curves:
        p = ease_io(prog(t, st, du))
        if p <= 0:
            continue
        ys = (1 + r) ** -xs
        head = ax.curve(cv, xs, ys, col_, 4, a, t=p)
        k_ = [0.02, 0.05, 0.10].index(r)
        la = smooth(prog(p, 0.3, 0.3))
        line(cv, (1430, 600 + k_ * 50), (1490, 600 + k_ * 50), col_, 4, a * la)
        text(cv, lab + " inflation", 1510, 610 + k_ * 50, 28, col_, a * la, "bold", align="left")
        # half-life marker
        mt = S.w(2, "thirty") if r == 0.02 else st + du * 0.6
        ma = fade(t, mt - 0.2, 0.4)
        if ma > 0:
            hx = math.log(2) / math.log(1 + r)
            m = ease_out(prog(t, mt - 0.2, 0.8))
            dashed(cv, (ax.X(0), ax.Y(0.5)), (ax.X(hx), ax.Y(0.5)), col_, 2, a * ma * 0.8, t=m)
            dashed(cv, (ax.X(hx), ax.Y(0.5)), (ax.X(hx), ax.Y(0)), col_, 2, a * ma * 0.8, t=m)
            dot(cv, ax.P(hx, 0.5), 7, col_, a * ma)
            lbl = {35: "35 years", 14: "14 years", 7: "~7 years"}[hl]
            text(cv, lbl, ax.X(hx), ax.Y(0) - 18 - (0 if hl == 35 else 30 if hl == 14 else 60), 26, col_, a * ma,
                 "bold")
    # rule of 70 card
    fa = fade(t, c[1] - 0.1, 0.5)
    if fa > 0:
        rrect(cv, 1400, 300, 440, 190, 16, WHITE, 2, a * fa, True, fill=WHITE, fill_a=0.03)
        text(cv, "money's half-life", 1620, 350, 26, GREY, a * fa)
        text(cv, "≈ 70 ÷ inflation", 1620, 420, 44, WHITE, a * fa, "bold", glow=0.3)
        ex = fade(t, S.w(2, "thirty") - 0.5, 0.5)
        text(cv, "70 ÷ 2 = 35 years", 1620, 465, 28, GOLD, a * fa * ex, "semibold")
    # working life bracket
    wa = fade(t, S.w(3, "working") - 0.4, 0.5) * (1 - smooth(prog(t, c[4] - 0.2, 0.4)))
    if wa > 0:
        sa = fade(t, S.w(3, "single") - 0.3, 0.4)
        text(cv, "1 year: −2%  (barely visible)", ax.X(1) + 20, ax.Y(0.98) - 22, 24, GREY, a * sa, align="left")
        y = ax.Y(0) - 110
        line(cv, (ax.X(0), y), (ax.X(40), y), GREEN, 3, a * wa)
        line(cv, (ax.X(0), y - 10), (ax.X(0), y + 10), GREEN, 3, a * wa)
        line(cv, (ax.X(40), y - 10), (ax.X(40), y + 10), GREEN, 3, a * wa)
        text(cv, "a working life", ax.X(20), y - 18, 26, GREEN, a * wa, "semibold")
        dot(cv, ax.P(40, 1.02 ** -40), 8, GOLD, a * wa)
        text(cv, "45% left", ax.X(40) + 16, ax.Y(1.02 ** -40) - 14, 26, GOLD, a * wa, "bold", align="left")
    if t < 1.2:
        pass


@scene("dial")
def sc_dial(cv, t, S):
    c = [S.c(i) for i in range(6)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[4] - 0.2, 0.5)))
    stages = [(0, 0.08, "35 years", "2% a year", GOLD), (S.w(1, "doubled") - 0.4, 0.78, "~3.7 days", "Germany · 1923", ORANGE),
              (S.w(2, "doubled") - 0.4, 0.9, "~25 hours", "Zimbabwe · 2008", RED),
              (S.w(3, "fifteen") - 0.5, 1.0, "15 hours", "Hungary · 1946", PINK)]
    frac, val, lab, col_ = 0.08, "35 years", "2% a year", GOLD
    st_i = 0
    for i, (st, f, v, l_, cc) in enumerate(stages):
        if t >= st:
            st_i = i
    if st_i > 0:
        st0, f0 = stages[st_i - 1][0], stages[st_i - 1][1]
        st1, f1 = stages[st_i][0], stages[st_i][1]
        frac = lerp(f0, f1, back_out(prog(t, st1, 0.8), 1.2))
    else:
        frac = 0.08 * ease_out(prog(t, 0.3, 1.0))
    _, _, val, lab, col_ = stages[st_i]
    if a > 0:
        shake = 3 * math.sin(t * 60) if t > stages[3][0] + 0.4 else 0
        gauge(cv, 620 + shake, 760, 300, frac, mixc(GOLD, RED, frac), a, label=None)
        text(cv, "inflation", 620, 830, 34, GREY, a, "semibold")
        since = t - stages[st_i][0]
        sc_ = 1 + 0.15 * (1 - clamp(since / 0.4)) if st_i else 1
        text(cv, "money's half-life", 1380, 470, 30, GREY, a)
        cv.save()
        cv.translate(1380, 600)
        cv.scale(sc_, sc_)
        text(cv, val, 0, 0, 96, col_, a, "xbold", glow=0.5)
        cv.restore()
        text(cv, lab, 1380, 680, 36, WHITE, a, "semibold")
        if st_i == 3:
            text(cv, "worst ever recorded", 1380, 740, 28, RED, a * fade(t, S.w(3, "worst") - 0.2, 0.4))
    b = fade(t, c[4] - 0.1, 0.5)
    if b > 0:
        diss = prog(t, S.w(5, "evaporating") - 0.4, 2.2)
        na = b * (1 - smooth(diss))
        rrect(cv, 260, 380, 1400, 420, 14, PINK, 3, na, True, fill=PINK, fill_a=0.05)
        rrect(cv, 290, 405, 1340, 370, 10, PINK, 1.5, na * 0.5, False)
        zeros = int(clamp((t - S.w(4, "followed")) / 1.6) * 20) if t > S.w(4, "followed") else 20 * (t > S.w(4, "quintillion"))
        s = "1" + "0" * 20
        s = f"{int(s):,}"
        text(cv, s, 960, 610, 72, PINK, na, "bold", glow=0.4)
        text(cv, "pengő", 960, 690, 40, WHITE, na, "semibold")
        text(cv, "Hungary · 1946", 960, 470, 30, GREY, na)
        if t > S.w(4, "followed") - 0.2:
            fa = fade(t, S.w(4, "followed") - 0.2, 0.4)
            text(cv, f"1 followed by {zeros} zeros", 960, 880, 34, WHITE, na * fa, "semibold")
        particles_from_rect(cv, 960, 590, 1400, 420, diss, PINK, n=220, seed=11, rise=380)


@scene("ratchet")
def sc_ratchet(cv, t, S):
    c = [S.c(i) for i in range(4)]
    a = fade(t, 0, 0.4) * (1 - smooth(prog(t, c[2] - 0.2, 0.5)))
    if a > 0:
        ax = Axes(560, 820, 800, 440, (0, 40), (0, 1.05))
        ax.draw(cv, a, t=prog(t, 0, 0.6), xlabel="years", ylabel="buying power")
        xs = np.linspace(0, 40, 160)
        ax.curve(cv, xs, 1.03 ** -xs, GOLD, 4, a, t=ease_io(prog(t, 0.2, 2.0)))
        ua = fade(t, S.w(1, "back") - 0.3, 0.4)
        if ua > 0:
            p = ax.P(40, 1.03 ** -40)
            arrow(cv, (p[0] + 30, p[1]), (p[0] + 30, p[1] - 200), GREEN, 4, a * ua,
                  t=ease_out(prog(t, S.w(1, "back") - 0.3, 0.6)))
            cross(cv, p[0] + 30, p[1] - 100, 55, RED, 5, a * ua, t=prog(t, S.w(1, "up"), 0.4))
    b = fade(t, c[2] - 0.1, 0.5) * (1 - smooth(prog(t, c[3] - 0.2, 0.5)))
    if b > 0:
        ax = Axes(420, 880, 1080, 560, (0, 10), (1, 2.0))
        ax.draw(cv, b, t=prog(t, c[2], 0.6), xlabel="years", ylabel="price level")
        xs1 = np.linspace(0, 5, 60)
        y1 = 1.09 ** xs1
        p1 = ease_io(prog(t, S.w(2, "nine") - 0.3, 1.6))
        ax.curve(cv, xs1, y1, PINK, 4, b, t=p1)
        text(cv, "9% a year", ax.X(2.5) - 40, ax.Y(1.09 ** 2.5) - 30, 28, PINK, b * prog(p1, 0.5, 0.3), "bold",
             align="right")
        xs2 = np.linspace(5, 10, 60)
        y2 = 1.09 ** 5 * 1.03 ** (xs2 - 5)
        p2 = ease_io(prog(t, S.w(2, "three") - 0.3, 1.6))
        ax.curve(cv, xs2, y2, PINK, 4, b, t=p2)
        if p2 > 0.5:
            text(cv, "3% a year: still rising", ax.X(7.5), ax.Y(y2[30]) - 30, 28, PINK, b * prog(p2, 0.5, 0.3),
                 "bold")
        ea = fade(t, S.w(2, "expect") - 0.3, 0.5)
        if ea > 0:
            p0 = ax.P(5, 1.09 ** 5)
            q = ax.P(9, 1.05)
            dashed(cv, p0, q, GREY, 2.5, b * ea, t=ease_out(prog(t, S.w(2, "expect") - 0.3, 1.0)))
            text(cv, "what people expect", q[0] + 10, q[1] + 6, 26, GREY, b * ea, align="left")
            cross(cv, lerp(p0[0], q[0], 0.6), lerp(p0[1], q[1], 0.6), 40, RED, 4, b * ea,
                  t=prog(t, S.w(2, "don't") - 0.1, 0.4))
    d = fade(t, c[3] - 0.1, 0.5)
    if d > 0:
        clicks = (t - c[3]) / 0.7
        ang = -(int(clicks) + ease_out(clicks % 1 * 3)) * (2 * math.pi / 14)
        ratchet(cv, 960, 590, 210, ang, GOLD, d)
        text(cv, "one way only", 960, 900, 40, GOLD, d * fade(t, S.w(3, "ratchet") - 0.2, 0.4), "bold", glow=0.4)
        arc(cv, 960, 590, 270, 200, 120 * ease_out(prog(t, c[3] + 0.3, 1.0)), WHITE, 2, d * 0.6, False)
