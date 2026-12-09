"""Cold open, promise, half-life explainer, rules."""
import math

import numpy as np

from engine import scene
from fx import *  # noqa: F401,F403
from kit import tag


# ------------------------------------------------------------------ cold open
@scene("budapest",
       cam=lambda S: [(0, 0.01, 960, 470, 1.6, 0), (0.2, 3.2, 960, 540, 1.0, 0),
                      (S.c(1) + 0.6, 3.6, 1180, 560, 1.12, 0), (S.c(2) - 0.4, 0.9, 960, 540, 1.0, 0),
                      (S.c(4) - 0.2, 1.2, 960, 540, 1.1, 0), (S.w(4, "died"), 2.4, 960, 540, 1.24, -1.6)],
       events=lambda S: [(S.w(1, "runs"), "hit", 0.7), (S.w(2, "half"), "pop", 1), (S.w(3, "third"), "pop", 1),
                         (S.w(4, "died") - 1.2, "riser", 1.0), (S.w(4, "died"), "glitch", 1.2),
                         (S.w(4, "died"), "boom", 1.0), (S.w(4, "died"), "beep", 1.0)],
       accent=GOLD)
def sc_budapest(cv, t, S):
    c1, c2, c3, c4 = S.c(1), S.c(2), S.c(3), S.c(4)
    died = S.w(4, "died")
    # skyline + day arc
    sky_a = 1.0 if t < c1 else (0.35 if t < c2 - 0.3 else (0.16 if t < c4 else 0.16 * (1 - smooth(prog(t, c4, 0.6)))))
    skyline(cv, 260, 800, 1400, PURPLE, sky_a, t=ease_out(prog(t, 0.1, 2.6)))
    if t < c2:
        sun_f = lerp(0.0, 0.12, smooth(prog(t, 0.3, 3.0)))
    elif t < c3:
        sun_f = lerp(0.12, 0.999, ease_io(prog(t, c2 + 0.3, 3.0)))
    else:
        sun_f = 1.0 + lerp(0.0, 0.999, ease_io(prog(t, c3 - 0.6, 2.4)))
    sun_a = fade(t, 0.4, 0.8, c4 + 0.2, 0.5)
    sun_arc(cv, 960, 800, 560, sun_f, sun_a)
    if t < c1 + 0.5:
        text(cv, "JULY 1946", 960, 960, 44, WHITE, fade(t, 1.0, 0.5, c1 + 0.4), "xbold", glow=0.3)
    # the run
    ra = fade(t, c1 - 0.1, 0.4, c2 + 0.2)
    if ra > 0:
        u = prog(t, S.w(1, "runs") - 0.4, 3.2)
        x = lerp(380, 1460, ease_io(u))
        running = 0 < u < 1
        figure(cv, x, 790, 190, WHITE, ra, "run" if running else "stand", t)
        if running:
            for k in range(4):
                yy = 640 + k * 34
                line(cv, (x - 70 - k * 18, yy), (x - 150 - k * 18 - 40 * math.sin(t * 9 + k), yy), GREY, 2,
                     ra * 0.6, False)
        bob = 8 * math.sin(t * 6)
        mini_note(cv, x + 10, 540 + bob, 110, -8, 1.0, GOLD, ra, glow=True)
        text(cv, "wage", x + 10, 490 + bob, 26, GOLD, ra, "semibold")
        # shop
        house = (1640, 790)
        rrect(cv, house[0] - 120, house[1] - 210, 240, 210, 8, CYAN, 3, ra, True, fill=CYAN, fill_a=0.05)
        polyline(cv, [(house[0] - 140, house[1] - 200), (house[0], house[1] - 290), (house[0] + 140,
                                                                                   house[1] - 200)], CYAN, 3, ra)
        text(cv, "SHOP", house[0], house[1] - 150, 34, CYAN, ra, "bold")
        rrect(cv, house[0] - 40, house[1] - 110, 80, 110, 6, CYAN, 2, ra, False)
    # buying power panel
    pa = fade(t, c2 - 0.1, 0.4, c4 + 0.3, 0.4)
    if pa > 0:
        if t < c3:
            v = lerp(1.0, 0.5, ease_io(prog(t, S.w(2, "late"), 2.8)))
        else:
            v = lerp(0.5, 0.33, ease_io(prog(t, S.w(3, "morning"), 1.2)))
        x0, y0, bw, bh = 560, 600, 800, 70
        text(cv, "WHAT HIS WAGE BUYS", x0, y0 - 40, 30, GREY, pa, "bold", align="left")
        rrect(cv, x0, y0, bw, bh, 12, WHITE, 2.5, pa, False)
        col = mixc(GOLD, RED, (1 - v) * 1.6)
        rect_fill(cv, x0 + 6, y0 + 6, (bw - 12) * v, bh - 12, col, pa * 0.85, r=8, glow=0.0)
        txt = "100%" if v > 0.97 else ("½" if abs(v - 0.5) < 0.02 else ("⅓" if v < 0.34 else
                                                                            f"{int(v * 100)}%"))
        text(cv, txt, x0 + bw + 40, y0 + 52, 60, col, pa, "xbold", align="left", glow=0.5)
        lab = "morning" if t < S.w(2, "late") else ("that night" if t < c3 else "next morning")
        text(cv, lab, x0, y0 + bh + 48, 30, WHITE, pa, "semibold", align="left")
        k = 1 / max(v, 0.3)
        tag(cv, 1660, 640, "×" + (f"{k:.1f}" if k < 2.95 else "3"), PINK, pa, 44)
        text(cv, "prices", 1660, 720, 28, PINK, pa, "semibold")
    # flatline
    ea = fade(t, c4 - 0.1, 0.5)
    if ea > 0:
        col = GREEN if t < died else RED
        rrect(cv, 300, 380, 1320, 420, 20, DIM, 2, ea, False)
        ecg(cv, 340, 640, 1240, t, died, col, ea, h=150, span=3.2)
        mini_note(cv, 420, 440, 120, 0, 1.0, GOLD, ea, glow=True)
        text(cv, "pengő", 500, 452, 30, GOLD, ea, "bold", align="left")
        if t > died:
            pop_text(cv, "— — —", 1450, 455, 40, RED, t, died, ea, "bold", 0.4)


@scene("still", trans="whip",
       cam=lambda S: [(S.w(1, "falling") - 0.3, 1.0, 960, 560, 1.15, 0), (S.w(1, "zero") - 0.1, 0.25, 960, 600, 1.3,
                                                                         0), (S.w(1, "zero") + 0.6, 1.8, 960, 560,
                                                                              1.05, 0)],
       events=lambda S: [(S.w(1, "faster", 0), "hit", 0.5), (S.w(1, "faster", 1), "hit", 0.8),
                         (S.w(1, "zero") - 1.4, "riser", 1.0), (S.w(1, "zero"), "slam", 1.3),
                         (S.w(1, "zero"), "glitch", 0.8)])
def sc_still(cv, t, S):
    tf, tz = S.w(1, "falling"), S.w(1, "zero")
    # orbiting prices around a fixed coin
    oa = fade(t, 0.1, 0.6) * (1 - smooth(prog(t, tf, 0.8)))
    if t < tz:
        v = 100.0 if t < tf else 100 * (1 - prog(t, tf, tz - tf) ** 2.4)
    else:
        v = 0.0
    if oa > 0:
        labels = [("$2", PINK), ("rent", CYAN), ("bread", ORANGE), ("wages", GREEN), ("oil", PURPLE),
                  ("$9", PINK)]
        for i, (lab, c) in enumerate(labels):
            R = 230 + 70 * (i % 3)
            an = t * (0.35 + 0.07 * i) + i * 1.05
            fly = prog(t, tf, 1.2)
            R += fly * 900
            px, py = 960 + R * math.cos(an), 560 + R * 0.55 * math.sin(an)
            arc_c = c
            circle(cv, 960, 560, R, FAINT, 1, oa * 0.6, False)
            tag(cv, px, py, lab, arc_c, oa, 28)
    # the fixed coin / falling coin with scrolling value scale
    ca = fade(t, 0.2, 0.6)
    K = 7.0
    sa = fade(t, tf - 0.3, 0.5)
    if sa > 0:
        for m in range(0, 101, 10):
            y = 560 - (m - v) * K
            if 230 < y < 1130:
                line(cv, (560, y), (620 if m % 50 else 660, y), GREY, 2, sa, False)
                text(cv, f"{m}%", 540, y + 10, 28, GREY if m else RED, sa, "semibold", align="right")
        y0 = 560 + v * K
        if y0 < 1130:
            line(cv, (520, y0), (1400, y0), RED, 4, sa, True)
            text(cv, "ZERO", 1400, y0 - 20, 40, RED, sa, "xbold", align="right", glow=0.5)
        # speed lines
        sp = (prog(t, tf, tz - tf) ** 1.4) * sa if t < tz else 0
        for k in range(10):
            xx = 860 + k * 22
            yy = (t * 1600 * (0.6 + sp) + k * 137) % 900 + 100
            line(cv, (xx, yy), (xx, yy - 80 * sp), WHITE, 2, 0.4 * sp, False)
    squash = 1.0
    if t > tz:
        squash = 1 - 0.35 * math.exp(-(t - tz) * 8) * math.cos((t - tz) * 30)
    cv.save()
    cv.translate(960, 560)
    cv.scale(1 / squash, squash)
    circle(cv, 0, 0, 110, GOLD, 6, ca, True, fill=GOLD, fill_a=0.12)
    text(cv, "$", 0, 40, 120, GOLD, ca, "xbold", glow=0.4)
    cv.restore()
    text(cv, f"value {int(round(v))}%", 960, 730, 34, GOLD if v > 30 else RED, ca * sa, "bold")
    if t > tz:
        for k in range(14):
            an = -math.pi + k / 13 * math.pi
            u = clamp((t - tz) / 0.9)
            dot(cv, (960 + math.cos(an) * 300 * ease_out(u), 670 + math.sin(an) * 140 * ease_out(u)), 5, GOLD,
                (1 - u))
        cross(cv, 960, 560, 70, RED, 8, fade(t, tz + 0.1, 0.3), t=ease_out(prog(t, tz + 0.1, 0.3)))
    pop_text(cv, "FASTER", 1450, 420, 64, ORANGE, t, S.w(1, "faster", 0), fade(t, 0, 1, tz, 0.3), glow=0.6)
    pop_text(cv, "FASTER", 1450, 520, 84, RED, t, S.w(1, "faster", 1), fade(t, 0, 1, tz, 0.3), glow=0.6)


@scene("questions", trans="whip",
       cam=lambda S: [(0, 0.01, 520, 560, 1.18, -1), (S.c(1) - 0.3, 0.7, 960, 560, 1.18, 0),
                      (S.c(2) - 0.3, 0.7, 1400, 560, 1.18, 1), (S.e(2) + 0.1, 0.8, 960, 560, 0.95, 0)],
       events=lambda S: [(S.c(0), "pop", 1), (S.c(1), "pop", 1), (S.c(2), "pop", 1)], accent=RED)
def sc_questions(cv, t, S):
    xs = (520, 960, 1400)
    for i in range(3):
        u = prog(t, S.c(i) - 0.2, 0.45)
        if u <= 0:
            continue
        a = smooth(u)
        k = back_out(u)
        x, y = xs[i], 590
        cv.save()
        cv.translate(x, y)
        cv.scale(k, k)
        rrect(cv, -190, -220, 380, 440, 26, (RED, PURPLE, GOLD)[i], 3, a, True, fill=(RED, PURPLE, GOLD)[i],
              fill_a=0.07)
        text(cv, str(i + 1), -150, -160, 44, (RED, PURPLE, GOLD)[i], a, "xbold", align="left")
        if i == 0:
            mini_note(cv, 0, -40, 220, 0, 1.0, GOLD, a, glow=True)
            ecg(cv, -140, 100, 280, t, S.c(0) + 1.0, RED, a, h=60, span=2.0)
        elif i == 1:
            for j in range(3):
                pts = [(-130 + x_, 90 - (x_ / 260) ** 4 * 220 - j * 6) for x_ in np.linspace(0, 260, 30)]
                polyline(cv, pts, (RED, ORANGE, PINK)[j], 3, a * 0.9, t=ease_out(prog(t, S.c(1) + j * 0.2, 0.8)))
            line(cv, (-140, 95), (140, 95), GREY, 2, a, False)
        else:
            figure(cv, -30, 140, 210, WHITE, a, "stand", t)
            mini_note(cv, 40, -10 + 6 * math.sin(t * 3), 120, -20, 1.0, GOLD, a, glow=True)
            text(cv, "?", 110, -90, 80, GOLD, a, "xbold", glow=0.5)
        cv.restore()


@scene("promise", trans="zoom",
       cam=lambda S: [(S.c(2) - 0.2, 1.4, 1460, 590, 1.55, 0)],
       events=lambda S: [(0.4 + i * 0.28, "pop", 1) for i in range(6)] +
       [(S.w(1, "half"), "hit", 0.6), (S.w(2, "extreme"), "hit", 1.0), (S.w(2, "numbers") - 0.6, "ticks", 1.0)],
       accent=RED)
def sc_promise(cv, t, S):
    cols = (GOLD, CYAN, ORANGE, PURPLE, GREEN, RED)
    th = S.w(1, "half")
    for i in range(6):
        u = prog(t, 0.4 + i * 0.28, 0.5)
        if u <= 0:
            continue
        x = 960 + (i - 2.5) * 280
        y = 600 + (1 - ease_out(u)) * 600
        rot_shake = 0
        if i == 5 and t > S.w(2, "extreme"):
            rot_shake = 3 * math.sin(t * 40) * math.exp(-(t - S.w(2, "extreme")) * 2) + 1.2 * math.sin(t * 23)
        cv.save()
        cv.translate(x, y)
        cv.rotate(rot_shake)
        elem_card(cv, 0, 0, 230, 6 - i, "", "", "", cols[i], smooth(u), flip=1.0)
        cv.restore()
        text(cv, "#" + str(6 - i), x, y + 195, 38, cols[i], smooth(u), "xbold")
        # timer chips
        ha = fade(t, th - 0.2 + i * 0.08, 0.3)
        if ha > 0:
            hourglass(cv, x, y - 215, 70, (t * 0.4 + i * 0.13) % 1.0, t, cols[i], ha)
    # zeros spilling out of #1
    tn = S.w(2, "numbers") - 0.8
    if t > tn:
        rng = np.random.default_rng(5)
        for k in range(60):
            b = tn + k * 0.05
            age = t - b
            if age < 0 or age > 2.4:
                continue
            vx, vy = rng.uniform(-220, 220), rng.uniform(-620, -320)
            px = 960 + 2.5 * 280 + vx * age
            py = 520 + vy * age + 380 * age * age
            sz = int(rng.integers(36, 70))
            if py < 300:
                continue
            text(cv, "0", px, py, sz, RED, clamp(2.4 - age) * clamp((py - 300) / 80), "mono", glow=0.5)


# ------------------------------------------------------------------ half-life explainer
_SPH = None


def _sphere(n=170):
    global _SPH
    if _SPH is None:
        i = np.arange(n) + 0.5
        ph = np.arccos(1 - 2 * i / n)
        th = math.pi * (1 + 5 ** 0.5) * i
        rng = np.random.default_rng(9)
        _SPH = (np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph), rng.exponential(2.3 / math.log(2), n))
    return _SPH


@scene("halflife", trans="zoom",
       cam=lambda S: [(S.c(1) - 0.3, 0.8, 960, 560, 1.06, 0), (S.c(3) - 0.3, 1.0, 960, 590, 1.15, 0),
                      (S.w(4, "hours"), 0.4, 960, 590, 1.3, 1.5)],
       events=lambda S: [(S.w(1, "four"), "pop", 1), (S.w(1, "less"), "pop", 1), (S.w(2, "double"), "hit", 0.6),
                         (S.w(3, "thirty"), "pop", 1), (S.w(4, "days"), "hit", 0.8), (S.w(4, "hours"), "slam", 1.0),
                         (S.w(4, "hours"), "glitch", 0.6)],
       accent=CYAN)
def sc_halflife(cv, t, S):
    c1, c2, c3, c4 = S.c(1), S.c(2), S.c(3), S.c(4)
    # atoms decaying + curve
    aa = fade(t, 0.2, 0.6, c1 + 0.2, 0.5)
    if aa > 0:
        X, Y, Z, life = _sphere()
        t0 = 1.6
        rot = t * 0.45
        cr, sr = math.cos(rot), math.sin(rot)
        x = X * cr + Z * sr
        z = -X * sr + Z * cr
        left = 0
        for i in range(len(X)):
            age = t - t0
            dead = age > life[i]
            if not dead:
                left += 1
            px, py = 600 + 230 * x[i], 600 - 230 * Y[i]
            depth = 0.55 + 0.45 * (z[i] + 1) / 2
            if dead:
                since = age - life[i]
                if since < 0.35:
                    circle(cv, px, py, 6 + since * 60, WHITE, 2, aa * (1 - since / 0.35), False)
                dot(cv, (px, py), 3, DIM, aa * depth, False)
            else:
                dot(cv, (px, py), 5 * depth + 1, CYAN, aa * depth, depth > 0.85)
        frac = left / len(X)
        text(cv, f"atoms left: {int(round(frac * 100))}%", 600, 900, 34, CYAN, aa, "bold")
        ax = Axes(1060, 840, 620, 400, (0, 8), (0, 1.05))
        ax.draw(cv, aa, ease_out(prog(t, 0.4, 0.8)), xlabel="time", yticks=((1, "100%"), (0.5, "50%"), (0.25, "25%")))
        ts = np.linspace(0, clamp(t - t0, 0, 8), 60)
        if len(ts) > 1 and t > t0:
            ax.curve(cv, ts, 0.5 ** (ts / 2.3), CYAN, 3.5, aa, head=True)
        for k, (hx, lab) in enumerate(((2.3, "t\u00bd"), (4.6, "2 t\u00bd"))):
            if t - t0 > hx:
                dashed(cv, ax.P(hx, 0), ax.P(hx, 0.5 ** (k + 1)), GREY, 2, aa)
                text(cv, lab, ax.X(hx), 880, 26, GOLD, aa, "bold")
    # hourglasses
    ha = fade(t, c1 - 0.1, 0.5, c2 + 0.1, 0.4)
    if ha > 0:
        u1 = prog(t, S.w(1, "four") - 0.2, 0.4)
        u2 = prog(t, S.w(1, "less") - 0.2, 0.4)
        if u1 > 0:
            hourglass(cv, 620, 560, 300, 0.5, t, GREEN, ha * smooth(u1))
            text(cv, "uranium-238", 620, 790, 34, WHITE, ha * smooth(u1), "semibold")
            text(cv, "4.5 billion years", 620, 850, 48, GREEN, ha * smooth(u1), "xbold", glow=0.4)
        if u2 > 0:
            flip = (t * 2.2) % 1.0
            cv.save()
            cv.translate(1300, 560)
            if flip > 0.85:
                cv.rotate((flip - 0.85) / 0.15 * 180)
            hourglass(cv, 0, 0, 300, min(1, flip / 0.85), t, RED, ha * smooth(u2))
            cv.restore()
            text(cv, "some isotopes", 1300, 790, 34, WHITE, ha * smooth(u2), "semibold")
            text(cv, "< 1 second", 1300, 850, 48, RED, ha * smooth(u2), "xbold", glow=0.4)
    # money: prices double -> buys half
    ma = fade(t, c2 - 0.1, 0.5, c3 + 0.1, 0.4)
    if ma > 0:
        td = S.w(2, "double")
        k = 1 + ease_io(prog(t, td, 0.8))
        sc_ = 1 / math.sqrt(k)
        mini_note(cv, 680, 560, 360 * sc_, 0, 1.0, GOLD, ma, glow=True, label="$100")
        text(cv, "your money", 680, 420, 30, GOLD, ma, "semibold")
        bw = 360
        rrect(cv, 500, 720, bw, 40, 10, WHITE, 2, ma, False)
        rect_fill(cv, 506, 726, (bw - 12) / k, 28, GOLD, ma * 0.8, r=6)
        text(cv, "buys", 470, 752, 28, GREY, ma, "semibold", align="right")
        tag(cv, 1300, 560, "\u00d7" + f"{k:.1f}".rstrip("0").rstrip("."), PINK, ma, 64)
        text(cv, "prices", 1300, 680, 34, PINK, ma, "semibold")
        if t > S.w(2, "half", 1):
            pop_text(cv, "\u00bd", 680, 900, 110, GOLD, t, S.w(2, "half", 1), ma)
    # dial: 35 years -> days -> hours
    da = fade(t, c3 - 0.1, 0.5)
    if da > 0:
        tdays, thours = S.w(4, "days"), S.w(4, "hours")
        if t < tdays:
            val, unit, col, fr = "35", "YEARS", GOLD, 0.25 * prog(t, c3, 6)
        elif t < thours:
            val, unit, col, fr = "5", "DAYS", ORANGE, (t - tdays) * 1.2 % 1.0
            if t < tdays + 0.35:
                val = str(int(t * 37) % 90 + 10)
        else:
            val, unit, col, fr = "15", "HOURS", RED, (t - thours) * 3.0 % 1.0
            if t < thours + 0.35:
                val = str(int(t * 41) % 90 + 10)
        timer_ring(cv, 960, 590, 230, fr, col, da, val, unit)
        text(cv, "2% a year", 960, 920, 34, GOLD, da * (1 - smooth(prog(t, tdays - 0.3, 0.3))), "semibold")


@scene("rules", trans="whip",
       cam=lambda S: [(S.c(2) - 0.2, 1.4, 700, 330, 1.9, 0)],
       events=lambda S: [(S.w(0, "six") + i * 0.2, "pop", 0.8) for i in range(6)] +
       [(S.w(0, "timer"), "ticks", 1.0), (S.w(1, "deadlier"), "hit", 0.8), (S.c(2), "riser", 1.0)],
       accent=RED)
def sc_rules(cv, t, S):
    cols = {6: GOLD, 5: CYAN, 4: ORANGE, 3: PURPLE, 2: GREEN, 1: RED}
    t6 = S.w(0, "six")
    tt = S.w(0, "timer")
    for i, r in enumerate((6, 5, 4, 3, 2, 1)):
        u = prog(t, t6 + i * 0.2, 0.4)
        if u <= 0:
            continue
        y = 330 + i * 105
        x = 520 - (1 - ease_out(u)) * 900
        a = smooth(u)
        if t > S.c(2) and r != 6:
            a *= 1 - 0.75 * smooth(prog(t, S.c(2), 0.5))
        c = cols[r]
        rrect(cv, x, y - 42, 880, 84, 16, c, 2.5, a, r == 6 and t > S.c(2), fill=c, fill_a=0.06)
        text(cv, "#" + str(r), x + 30, y + 16, 44, c, a, "xbold", align="left", glow=0.4)
        text(cv, "? ? ?", x + 190, y + 14, 34, GREY, a, "bold", align="left")
        if t > tt:
            split_flap(cv, x + 720, y + 8, 50, "%02d:%02d" % ((i * 7 + 3) % 60, (i * 13 + 5) % 60), t, tt + i * 0.1,
                       c, a, seed=i)
        else:
            text(cv, "--:--", x + 720, y + 16, 40, DIM, a, "mono")
    da = fade(t, S.c(1) - 0.1, 0.5, S.c(2) + 0.3, 0.4)
    if da > 0:
        x = 1520
        for k in range(30):
            u = k / 29
            line(cv, (x, 300 + u * 520), (x, 300 + (u + 1 / 29) * 520), mixc(GREEN, RED, u), 10, da, False)
        arrow(cv, (x, 830), (x, 860), RED, 10, da, head=26)
        text(cv, "longer timer", x + 50, 320, 30, GREEN, da, "bold", align="left")
        text(cv, "DEADLIER", x + 50, 850, 44, RED, da, "xbold", align="left", glow=0.6)
