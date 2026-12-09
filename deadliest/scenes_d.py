"""#1 Hungary, the zeros, the catch, the twist, recap, ending."""
import math

import numpy as np

from engine import scene
from fx import *  # noqa: F401,F403
from kit import tag, particles_from_rect
from scenes_b import intro, intro_cam, intro_events, reveal, reveal_events


def stamp(cv, x, y, label, c, a, st, rot=-12, size=56):
    if st <= 0:
        return
    cv.save()
    cv.translate(x, y)
    cv.rotate(rot)
    k = lerp(2.1, 1.0, ease_out(st))
    cv.scale(k, k)
    w = text_w(label, size, "xbold") + 60
    rrect(cv, -w / 2, -size * 0.85, w, size * 1.7, 12, c, 4, a * st, True)
    text(cv, label, 0, size * 0.36, size, c, a * st, "xbold")
    cv.restore()


def factory(cv, x, y, s, c, a):
    pts = [(x - s * 0.6, y), (x - s * 0.6, y - s * 0.4), (x - s * 0.3, y - s * 0.6), (x - s * 0.3, y - s * 0.4),
           (x, y - s * 0.6), (x, y - s * 0.4), (x + s * 0.25, y - s * 0.4), (x + s * 0.25, y - s * 1.0),
           (x + s * 0.4, y - s * 1.0), (x + s * 0.4, y - s * 0.4), (x + s * 0.6, y - s * 0.4), (x + s * 0.6, y)]
    polyline(cv, pts, c, 3, a)
    line(cv, (x - s * 0.7, y), (x + s * 0.7, y), c, 3, a)


def rails(cv, x, y, s, c, a, broken=0.0):
    for dy in (-s * 0.12, s * 0.12):
        line(cv, (x - s * 0.7, y + dy), (x - s * 0.1, y + dy), c, 3, a)
        cv.save()
        cv.translate(x + s * 0.1, y + dy)
        cv.rotate(-25 * broken)
        line(cv, (0, 0), (s * 0.6, 0), c, 3, a)
        cv.restore()
    for k in range(7):
        xx = x - s * 0.65 + k * s * 0.2
        line(cv, (xx, y - s * 0.2), (xx, y + s * 0.2), c, 2, a * 0.6, False)


# ------------------------------------------------------------------ #1 Hungary
@scene("hungary", trans="zoom",
       cam=lambda S: intro_cam(S) + [(S.w(1, "bridges") - 0.3, 0.8, 960, 640, 1.15, 0),
                                     (S.c(2) - 0.3, 0.8, 960, 560, 1.0, 0),
                                     (S.c(3) - 0.2, 4.0, 960, 520, 1.12, 0), (S.c(4) - 0.2, 0.5, 960, 560, 1.0, 0)],
       events=lambda S: intro_events(S, True, S.w(0, "hungary") - 0.1) +
       [(S.w(0, "deadliest"), "hit", 1.0)] +
       reveal_events(S.w(4, "doubled") - 0.3, S.w(4, "fifteen")) +
       [(S.w(4, "fifteen"), "glitch", 0.8), (S.w(4, "fifteen"), "boom", 1.0),
        (S.w(1, "factories"), "pop", 1), (S.w(1, "railways"), "pop", 1), (S.w(1, "bridges"), "crack", 1.2),
        (S.w(1, "bridges") + 0.4, "boom", 0.8), (S.w(1, "reparations"), "stamp", 1.0),
        (S.w(2, "printed"), "press", 2.5), (S.w(2, "fall"), "down", 1.0), (S.c(3) + 0.3, "ticks", 2.0),
        (S.w(3, "tripling"), "slam", 1.0)],
       accent=RED)
def sc_hungary(cv, t, S):
    intro(cv, t, S, 1, RED, "Hungary", 1946, 47.5, 19.0, "Budapest", big=True, t_name=S.w(0, "hungary") - 0.1,
          t_tag=S.w(0, "deadliest"))
    c1, c2, c3, c4 = (S.c(i) for i in range(1, 5))
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        tb = S.w(1, "bridges")
        bridge(cv, 460, 700, 1000, PURPLE, a1, broken=prog(t, tb, 1.2), t=t)
        u = prog(t, S.w(1, "factories") - 0.2, 0.4)
        if u > 0:
            factory(cv, 300, 420, 160, WHITE, a1 * smooth(u))
            cross(cv, 300, 360, 50, RED, 6, a1, t=ease_out(prog(t, S.w(1, "factories") + 0.2, 0.3)))
        u = prog(t, S.w(1, "railways") - 0.2, 0.4)
        if u > 0:
            rails(cv, 1620, 400, 220, WHITE, a1 * smooth(u), broken=smooth(prog(t, S.w(1, "railways"), 0.6)))
        u = prog(t, S.w(1, "reparations") - 0.4, 0.5)
        if u > 0:
            document(cv, 1600, 760 - (1 - ease_out(u)) * 400, 160, WHITE, a1, 5, sign=1.0, title="REPARATIONS")
            stamp(cv, 1610, 800, "OWED", RED, a1, prog(t, S.w(1, "reparations") + 0.15, 0.15), size=40)
        if t > tb:
            for k in range(10):
                ph = clamp((t - tb) / 1.6)
                dot(cv, (900 + k * 14 + 40 * math.sin(k), 700 + ph * 300 * (0.6 + 0.04 * k)), 4, PURPLE,
                    a1 * (1 - ph), False)
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        press(cv, 560, 620, 300, t, 3.0, WHITE, a2)
        note_burst(cv, t - S.w(2, "printed"), 740, 620, seed=12, c=RED, a=a2, spread=360, up=360, g=520,
                   size=(50, 80), life=1.8, rate=9)
        ax = Axes(1000, 860, 620, 420, (0, 10), (0, 1.05))
        ax.draw(cv, a2, ease_out(prog(t, c2, 0.6)), ylabel="value of 1 pengő", xlabel="time")
        tf = S.w(2, "fall")
        m = 10 * prog(t, c2 + 0.5, tf - c2 + 1.6)
        xs = np.linspace(0, m, 50)
        ys = [1.0 if x < 4 else max(0.0, 1 - ((x - 4) / 6) ** 1.6) for x in xs]
        if m > 0.05:
            ax.curve(cv, xs, ys, RED, 4, a2, head=True)
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        d = int(clamp((t - c3 - 0.3) / 0.55, 0, 13)) + 1
        rrect(cv, 330, 360, 330, 380, 24, WHITE, 3, a3, True, fill=WHITE, fill_a=0.04)
        rect_fill(cv, 333, 363, 324, 80, RED, a3 * 0.5, r=20)
        text(cv, "JULY 1946", 495, 418, 32, WHITE, a3, "xbold")
        text(cv, str(d), 495, 640, 170, WHITE, a3, "xbold", glow=0.3)
        text(cv, "day", 495, 700, 30, GREY, a3, "semibold")
        mult = 3 ** d
        s = f"×{mult:,}"
        size = 110 if len(s) < 9 else (84 if len(s) < 13 else 64)
        text(cv, "prices", 1220, 420, 40, PINK, a3, "bold")
        text(cv, s, 1220, 600, size, RED, a3, "xbold", glow=0.6)
        for k in range(min(d, 13)):
            h = (k + 1) * 14
            rect_fill(cv, 960 + k * 40, 900 - h, 28, h, mixc(PINK, RED, k / 12), a3 * 0.8, r=4)
        tt = S.w(3, "tripling")
        if t > tt:
            stamp(cv, 1220, 290, "×3 EVERY DAY", RED, a3, prog(t, tt, 0.15), rot=-6, size=48)
    reveal(cv, t, S.w(4, "doubled") - 0.3, S.w(4, "fifteen"), S.dur + 1, "15", "HOURS", RED, 1, "Pg", "pengő",
           1946)


# ------------------------------------------------------------------ the zeros
@scene("zeros", trans="flash",
       cam=lambda S: [(S.c(1) - 0.2, 0.6, 960, 560, 1.0, 0), (S.c(3) + 1.0, 0.01, 760, 600, 1.45, 0),
                      (S.w(3, "four") - 0.2, S.w(3, "zeros") - S.w(3, "four") + 0.4, 1460, 620, 1.45, 0),
                      (S.w(3, "zeros") + 0.4, 1.2, 960, 580, 1.0, 0)],
       events=lambda S: [(S.w(0, "milp"), "pop", 1.0), (S.w(0, "bilp"), "pop", 1.0),
                         (S.w(1, "that"), "ticks", 2.0), (S.w(1, "twenty"), "hit", 0.9),
                         (S.c(2) + 0.2, "wind", 3.5), (S.c(3) + 0.3, "coins", 0.6),
                         (S.w(3, "four"), "ticks", 3.0), (S.w(3, "zeros"), "slam", 1.2),
                         (S.w(3, "zeros"), "glitch", 0.6)],
       accent=RED)
def sc_zeros(cv, t, S):
    c1, c2, c3 = S.c(1), S.c(2), S.c(3)
    a0 = fade(t, 0.2, 0.4, c1 + 0.1, 0.35)
    if a0 > 0:
        rows = [(0.3, "1 pengő", "= 1", 140, GREY),
                (S.w(0, "milp") - 0.1, "1 milpengő", "= 1,000,000 pengő", 260, ORANGE),
                (S.w(0, "bilp") - 0.1, "1 bilpengő", "= 1,000,000,000,000 pengő", 420, RED)]
        for i, (tr, lab, eq, w, c) in enumerate(rows):
            u = prog(t, tr, 0.4)
            if u <= 0:
                continue
            y = 380 + i * 190
            x = 360 - (1 - ease_out(u)) * 600
            rrect(cv, x, y - 60, w, 110, 16, c, 3, a0 * smooth(u), True, fill=c, fill_a=0.12)
            text(cv, lab, x + w / 2, y + 10, 32, c, a0 * smooth(u), "xbold")
            text(cv, eq, x + w + 40, y + 12, 44, WHITE, a0 * smooth(u), "bold", align="left", glow=0.2)
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        banknote(cv, 960, 480, 700, RED, a1, None, t=1.0, sym="P")
        text(cv, "100 MILLIÓ B.-PENGŐ", 960, 290, 34, RED, a1, "xbold")
        th = S.w(1, "that")
        s = "100,000,000,000,000,000,000"
        digits_reveal(cv, s, 960, 820, 70, WHITE, t, th, per=0.055, a=a1, hl_from=3, hl_c=RED)
        nz = sum(1 for i, ch in enumerate(s) if ch == "0" and t > th + i * 0.055 + 0.05) - 2
        text(cv, f"zeros: {max(0, nz)}", 960, 910, 36, RED, a1 * smooth(prog(t, th, 0.3)), "xbold")
        text(cv, "pengő", 960, 960, 30, GREY, a1 * smooth(prog(t, th, 0.3)), "semibold")
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        line(cv, (160, 820), (1760, 820), GREY, 2, a2, False)
        note_rain(cv, t, n=34, seed=3, c=RED, a=a2 * 0.8, speed=140, size=(40, 70))
        u = prog(t, c2, c3 - c2 + 0.4)
        x = lerp(560, 1260, u)
        figure(cv, x, 820, 220, WHITE, a2, "walk", t)
        sw = math.sin(t * 5)
        hx, hy = x + 20, 820 - 220 * 0.55
        bx = x + 110 + 60 * sw
        line(cv, (hx, hy), (bx, 810), (200, 170, 120), 4, a2)
        for k in range(7):
            line(cv, (bx - 30 + k * 10, 812), (bx - 40 + k * 13, 830), (200, 170, 120), 2, a2, False)
        rng = np.random.default_rng(4)
        for k in range(26):
            ph = (t * 0.8 + k / 26) % 1.0
            px = bx + 60 + ph * 260 + rng.uniform(-30, 30)
            py = 805 - math.sin(ph * math.pi) * (60 + rng.uniform(0, 80))
            mini_note(cv, px, py, 50, ph * 400 + k * 40, math.cos(t * 4 + k), RED, a2 * (1 - ph))
        for k in range(18):
            mini_note(cv, 1350 + (k % 6) * 34, 800 - (k // 6) * 16, 60, (k * 37) % 40 - 20, 1.0, RED, a2 * 0.8)
    a3 = fade(t, c3 - 0.1, 0.4)
    if a3 > 0:
        coin(cv, 300, 600, 100, GREEN, a3, True, "1 Ft")
        text(cv, "forint", 300, 760, 34, GREEN, a3, "bold")
        text(cv, "=", 470, 630, 90, WHITE, a3, "xbold")
        s = "400,000,000,000,000,000,000,000,000,000"
        tf = S.w(3, "four")
        per = (S.w(3, "zeros") - tf - 0.2) / len(s)
        digits_reveal(cv, s, 535, 630, 52, WHITE, t, tf, per=per, a=a3, align="left", hl_from=1, hl_c=RED)
        nz = sum(1 for i, ch in enumerate(s) if ch == "0" and t > tf + i * per + 0.05)
        text(cv, f"zeros: {nz}", 1150, 740, 40, RED, a3 * smooth(prog(t, tf, 0.3)), "xbold", glow=0.4)
        text(cv, "pengő", 1150, 800, 32, GREY, a3 * smooth(prog(t, tf, 0.3)), "semibold")


# ------------------------------------------------------------------ the catch
def mini_chart(cv, x, y, w, h, t, t0, dur, stop_frac, c, a, label):
    rrect(cv, x - 20, y - h - 30, w + 40, h + 90, 16, DIM, 1.5, a, False)
    line(cv, (x, y), (x + w, y), GREY, 2, a, False)
    line(cv, (x, y), (x, y - h), GREY, 2, a, False)
    u = prog(t, t0, dur)
    pts = []
    for i in range(61):
        f = i / 60
        if f > u:
            break
        v = (f / stop_frac) ** 4 if f < stop_frac else 1.0
        pts.append((x + f * w, y - v * h * 0.9))
    if len(pts) > 1:
        polyline(cv, pts, c, 3.5, a)
    sx = x + stop_frac * w
    if u > stop_frac:
        dashed(cv, (sx, y), (sx, y - h), GREEN, 2, a)
        line(cv, (sx, y - h * 0.9), (x + w * u, y - h * 0.9), GREEN, 4, a)
    text(cv, label, x + w / 2, y + 44, 28, c, a, "bold")


@scene("catch", trans="dip",
       cam=lambda S: [(S.c(3) - 0.3, 0.8, 960, 580, 1.08, 0), (S.c(4) - 0.3, 0.8, 960, 580, 1.0, 0)],
       events=lambda S: [(S.w(0, "same"), "hit", 0.6), (S.w(1, "august"), "pop", 1.0),
                         (S.w(1, "still"), "sparkle", 1.0), (S.w(2, "weeks"), "pop", 1.0),
                         (S.w(3, "push"), "slide", 1.0), (S.w(4, "stop"), "stamp", 0.8),
                         (S.w(4, "tie"), "stamp", 0.8), (S.w(4, "prove"), "stamp", 0.8)],
       accent=GREEN)
def sc_catch(cv, t, S):
    c1, c2, c3, c4 = (S.c(i) for i in range(1, 5))
    a0 = fade(t, 0.2, 0.4, c1 + 0.1, 0.35)
    if a0 > 0:
        cards = [(6, "GY", GOLD), (5, "Dr", CYAN), (4, "Pm", ORANGE), (3, "Dn", PURPLE), (2, "Z$", GREEN),
                 (1, "Pg", RED)]
        conv = ease_io(prog(t, S.w(0, "same") - 0.3, 1.0))
        for i, (r, sym, c) in enumerate(cards):
            x0 = 960 + (i - 2.5) * 230
            x = lerp(x0, 760 + i * 14, conv)
            y = lerp(560, 600 - i * 10, conv)
            elem_card(cv, x, y, 170, r, sym, "", "", c, a0 * smooth(prog(t, 0.2 + i * 0.1, 0.4)))
        if conv > 0.5:
            arrow(cv, (1000, 600), (1000 + 240 * ease_out(prog(t, S.w(0, "same") + 0.3, 0.5)), 600), GREEN, 5, a0,
                  head=22)
            pop_text(cv, "SAME ENDING", 1430, 616, 60, GREEN, t, S.w(0, "same") + 0.6, a0, "xbold", 0.5)
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        ax = Axes(360, 860, 1100, 480, (0, 10), (0, 1.0))
        ax.draw(cv, a1, ease_out(prog(t, c1, 0.6)), xticks=((2, "1945"), (6, "AUG 1946"), (9, "1947")),
                ylabel="prices (log)")
        m = 10 * prog(t, c1 + 0.3, S.w(1, "weeks") - c1)
        xs = np.linspace(0, m, 80)
        ys = [(x / 6) ** 5 * 0.95 if x < 6 else 0.95 for x in xs]
        if m > 0.05:
            pts = [ax.P(x, y) for x, y in zip(xs, ys)]
            split = sum(1 for x in xs if x < 6)
            polyline(cv, pts[:max(2, split)], RED, 4, a1)
            if split < len(pts):
                polyline(cv, pts[split - 1:], GREEN, 5, a1)
        if t > S.w(1, "august"):
            dashed(cv, ax.P(6, 0), ax.P(6, 1.0), GREEN, 2, a1)
            coin(cv, ax.X(6) + 140, ax.Y(0.95) - 90, 60, GREEN, a1 * smooth(prog(t, S.w(1, "august"), 0.4)), True,
                 "Ft")
        if t > S.w(1, "still"):
            chip(cv, "still in use today", ax.X(8.3), ax.Y(0.95) + 70, GREEN, a1 * smooth(prog(t, S.w(1, "still"),
                                                                                                 0.4)), 28)
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        mini_chart(cv, 300, 780, 560, 380, t, c2, 2.6, 0.62, ORANGE, a2, "Germany 1923")
        mini_chart(cv, 1060, 780, 560, 380, t, S.w(2, "yugoslavia") - 0.6, 2.4, 0.62, PURPLE, a2, "Yugoslavia 1994")
        pop_text(cv, "WEEKS", 960, 330, 80, GREEN, t, S.w(2, "weeks"), a2, "xbold", 0.6)
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        rods = ease_io(prog(t, S.w(3, "push"), 2.2))
        reactor(cv, 960, 560, 420, rods, t, a3)
        text(cv, "CONTROL RODS", 1340, 340, 36, GREY, a3, "bold", align="left")
        arrow(cv, (1330, 330), (1080, 300 + rods * 150), GREY, 2.5, a3, head=14)
        text(cv, "reaction calms" if rods > 0.6 else "chain reaction", 960, 1000, 36,
             GREEN if rods > 0.6 else RED, a3, "bold")
    a4 = fade(t, c4 - 0.1, 0.4)
    if a4 > 0:
        times = (S.w(4, "stop"), S.w(4, "tie"), S.w(4, "prove"))
        rods = sum(ease_io(prog(t, x, 0.8)) for x in times) / 3
        reactor(cv, 960, 600, 420, rods, t, a4)
        text(cv, "¤", 960, 730, 110, GOLD, a4 * (0.4 + 0.6 * rods), "xbold", glow=0.5)
        for i, (lab, x) in enumerate((("STOP PRINTING", 480), ("ANCHOR IT", 960), ("PROVE IT", 1440))):
            u = prog(t, times[i] - 0.1, 0.3)
            if u > 0:
                pop_text(cv, lab, x, 330, 50, (RED, GOLD, GREEN)[i], t, times[i] - 0.1, a4, "xbold", 0.5)


# ------------------------------------------------------------------ the twist
@scene("twist", trans="zoom",
       cam=lambda S: [(S.w(1, "one") - 0.3, 0.6, 960, 600, 1.15, 0), (S.c(2) - 0.3, 0.8, 960, 580, 1.0, 0),
                      (S.w(2, "rid") - 0.2, 0.3, 960, 580, 1.1, 0), (S.c(3) - 0.3, 0.8, 960, 560, 1.0, 0)],
       events=lambda S: [(S.w(0, "leaky"), "pop", 0.7), (S.w(0, "boil"), "pop", 1.0),
                         (S.c(1) + 0.4, "ticks", S.w(1, "ninety") - S.c(1)),
                         (S.w(1, "one") - 1.0, "riser", 1.0), (S.w(1, "everything"), "boom", 1.0),
                         (S.w(1, "everything"), "bubbles", 3.0), (S.w(2, "rid") - 1.2, "riser", 1.0),
                         (S.w(2, "rid"), "slam", 1.0), (S.w(2, "rid"), "flutter", 2.0),
                         (S.w(3, "phase"), "sparkle", 1.0), (S.w(3, "paper"), "crumple", 1.0),
                         (S.w(4, "normal"), "heart", 2.0)],
       accent=BLUE)
def sc_twist(cv, t, S):
    c1, c2, c3, c4 = (S.c(i) for i in range(1, 5))
    a0 = fade(t, 0.2, 0.4, c1 + 0.1, 0.35)
    if a0 > 0:
        u = prog(t, S.w(0, "leaky") - 0.3, 0.4)
        if u > 0:
            circle(cv, 600, 600, 170, WHITE, 4, a0 * smooth(u))
            circle(cv, 600, 600, 90, WHITE, 3, a0 * smooth(u))
            for k in range(16):
                an = k / 16 * 2 * math.pi
                line(cv, (600 + 150 * math.cos(an), 600 + 150 * math.sin(an)),
                     (600 + 170 * math.cos(an), 600 + 170 * math.sin(an)), WHITE, 2, a0 * smooth(u), False)
            for k in range(3):
                ph = (t * 0.5 + k / 3) % 1.0
                dot(cv, (760, 660 + ph * 200), 5, BLUE, a0 * (1 - ph))
            text(cv, "slow leak", 600, 860, 34, GREY, a0 * smooth(u), "bold")
            cross(cv, 600, 600, 140, RED, 8, a0, t=ease_out(prog(t, S.w(0, "boil"), 0.3)))
        u = prog(t, S.w(0, "boil") - 0.4, 0.4)
        if u > 0:
            beaker(cv, 1320, 600, 300, 0.6, 0.6, t, a0 * smooth(u), "boil")
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        t9, t100 = S.w(1, "ninety"), S.w(1, "everything")
        if t < t100:
            temp = lerp(20, 99, ease_out(prog(t, c1 + 0.4, t9 - c1 - 0.2)))
        else:
            temp = 100
        boil = smooth(prog(t, t100, 0.5))
        beaker(cv, 820, 600, 380, (temp - 20) / 80 * 0.5, boil, t, a1)
        thermometer(cv, 1180, 560, 380, (temp - 10) / 95, mixc(BLUE, RED, (temp - 20) / 80), a1,
                    f"{int(temp)}°")
        if boil > 0:
            pop_text(cv, "BOIL", 820, 330, 90, RED, t, t100, a1, "xbold", 0.6)
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        tr = S.w(2, "rid")
        trust = 1 - 0.75 * prog(t, c2 + 1.5, tr - c2 - 1.5) if t < tr else 0.05
        text(cv, "TRUST", 520, 330, 32, GOLD, a2, "bold", align="right")
        rrect(cv, 540, 312, 840, 26, 8, DIM, 1.5, a2, False)
        rect_fill(cv, 544, 316, 832 * trust, 18, mixc(RED, GOLD, trust), a2 * 0.9, r=5)
        for i in range(15):
            r_, c_ = divmod(i, 5)
            x = 560 + c_ * 200 + (r_ % 2) * 60
            y = 600 + r_ * 160
            let = t > tr
            figure(cv, x, y + 60, 130, WHITE, a2 * 0.9, "arms_up" if let else "stand", t)
            if not let:
                mini_note(cv, x + 34, y - 30 + 3 * math.sin(t * 3 + i), 60, -15, 1.0, GOLD, a2)
        if t > tr:
            for i in range(15):
                r_, c_ = divmod(i, 5)
                x = 560 + c_ * 200 + (r_ % 2) * 60
                y = 600 + r_ * 160
                note_burst(cv, t - tr, x + 34, y - 30, n=3, seed=20 + i, c=GOLD, a=a2, spread=300, up=700, g=500,
                           size=(50, 70), life=2.5)
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        rect_fill(cv, 260, 330, 700, 560, GOLD, a3 * 0.06)
        rect_fill(cv, 960, 330, 700, 560, GREY, a3 * 0.06)
        dashed(cv, (960, 330), (960, 890), WHITE, 3, a3)
        text(cv, "MONEY", 610, 400, 48, GOLD, a3, "xbold", glow=0.4)
        text(cv, "PAPER", 1310, 400, 48, GREY, a3, "xbold")
        text(cv, "phase transition", 960, 940, 32, WHITE, a3, "bold")
        tp = S.w(3, "paper")
        u = ease_io(prog(t, S.w(3, "phase"), tp - S.w(3, "phase") + 0.3))
        x = lerp(560, 1360, u)
        cr = smooth(prog(t, tp - 0.1, 0.5))
        if cr < 1:
            mini_note(cv, x, 640, 300, 0, 1.0, mixc(GOLD, GREY, u), a3 * (1 - cr), glow=True, label="100")
        if cr > 0:
            rng = np.random.default_rng(7)
            pts = []
            for k in range(12):
                an = k / 12 * 2 * math.pi
                rr = 110 * (0.65 + 0.35 * rng.random())
                pts.append((x + rr * math.cos(an), 640 + rr * 0.8 * math.sin(an)))
            polyline(cv, pts + [pts[0]], GREY, 3, a3 * cr)
            for k in range(5):
                q0, q1 = pts[k * 2], pts[(k * 2 + 6) % 12]
                line(cv, q0, lerp2(q0, q1, 0.4), GREY, 1.5, a3 * cr * 0.6, False)
    a4 = fade(t, c4 - 0.1, 0.4)
    if a4 > 0:
        cols = (GOLD, CYAN, ORANGE, PURPLE, GREEN, RED)
        tn = S.w(4, "normal")
        for i in range(6):
            x = 960 + (i - 2.5) * 260
            u = prog(t, c4 + 0.2 + i * 0.15, 0.4)
            mini_note(cv, x, 600, 220, 0, 1.0, cols[i], a4 * smooth(u), glow=True)
            text(cv, "#" + str(6 - i), x, 720, 34, cols[i], a4 * smooth(u), "xbold")
            check(cv, x, 470, 34, GREEN, 5, a4 * smooth(prog(t, tn - 0.3 + i * 0.08, 0.3)),
                  t=ease_out(prog(t, tn - 0.3 + i * 0.08, 0.3)))
        if t > tn:
            pulse = math.exp(-((t - tn) * 1.1 % 1.0) * 6)
            glow_blob(cv, 960, 600, 900, RED, 0.12 * pulse * a4)
            pop_text(cv, "looked normal", 960, 860, 50, WHITE, t, tn, a4, "xbold", 0.3)


# ------------------------------------------------------------------ recap
REC = [("china", 6, "GY", GOLD, 127.0, 0, 1), ("greece", 5, "Dr", CYAN, 103.0, 1, 1),
       ("germany", 4, "Pm", ORANGE, 89.0, 0, 1), ("yugo", 3, "Dn", PURPLE, 34.0, 0, 2),
       ("zim", 2, "Z$", GREEN, 24.7, 1, 2), ("hungary", 1, "Pg", RED, 15.0, 0, 2)]


CARD_X = {"hungary": 470, "zim": 690, "yugo": 900, "germany": 1130, "greece": 1340, "china": 1550}


@scene("recap", trans="zoom",
       cam=lambda S: [(0, 0.01, 1120, 560, 1.12, 0), (S.c(2) - 0.4, 4.5, 820, 560, 1.12, 0),
                      (S.c(3) - 0.5, 1.0, 960, 560, 1.0, 0)],
       events=lambda S: [(S.w(1, "china"), "pop", 1), (S.w(1, "greece"), "pop", 1), (S.w(1, "germany"), "pop", 1),
                         (S.w(2, "yugoslavia"), "pop", 1), (S.w(2, "zimbabwe"), "pop", 1),
                         (S.w(2, "hungary"), "hit", 1.0), (S.w(3, "free"), "pop", 1.0),
                         (S.w(4, "loop"), "whoosh", 0.5), (S.w(4, "rods"), "slide", 1.0)],
       accent=GOLD)
def sc_recap(cv, t, S):
    c3, c4 = S.c(3), S.c(4)
    a = fade(t, 0.2, 0.5) * (1 - smooth(prog(t, c3 - 0.3, 0.6)))
    ta = fade(t, 0.3, 0.4, S.c(1) + 0.2, 0.4)
    if ta > 0:
        pop_text(cv, "THE DEADLIEST SIX", 1120, 470, 84, GOLD, t, 0.35, ta, "xbold", 0.7)
        for i, c in enumerate((GOLD, CYAN, ORANGE, PURPLE, GREEN, RED)):
            u = prog(t, 0.5 + i * 0.1, 0.35)
            if u > 0:
                dot(cv, (1120 + (i - 2.5) * 70, 560), 12, c, ta * smooth(u))
    x0, x1, y = 300, 1620, 800

    def X(h):
        return x0 + (math.log10(h) - 1.0) / 1.3 * (x1 - x0)

    if a > 0.003:
        line(cv, (x0, y), (x1, y), GREY, 3, a, False)
        for h, lab in ((12, "12 h"), (24, "1 day"), (48, "2 days"), (96, "4 days"), (192, "8 days")):
            line(cv, (X(h), y - 10), (X(h), y + 10), GREY, 2, a, False)
            text(cv, lab, X(h), y + 50, 28, GREY, a, "semibold")
        text(cv, "← deadlier", x0, y + 100, 30, RED, a, "bold", align="left")
        text(cv, "half-life →", x1, y + 100, 30, GREY, a, "bold", align="right")
        words = {"china": (1, "china"), "greece": (1, "greece"), "germany": (1, "germany"),
                 "yugo": (2, "yugoslavia"), "zim": (2, "zimbabwe"), "hungary": (2, "hungary")}
        for sid, rank, sym, c, h, row, _ in REC:
            li, wd = words[sid]
            tw = S.w(li, wd)
            u = prog(t, tw - 0.35, 0.45)
            if u <= 0:
                continue
            xx = X(h)
            cx_ = CARD_X[sid]
            yy = (450 if row == 0 else 600) - (1 - ease_out(u)) * 300
            line(cv, (cx_, yy + 90), (xx, y), c, 2, a * smooth(u), False)
            dot(cv, (xx, y), 8, c, a * smooth(u))
            hl = f"{h / 24:.1f} d" if h > 48 else f"{h:.0f} h"
            elem_card(cv, cx_, yy, 150, rank, sym, "", hl, c, a * smooth(u), flip=1 - ease_out(prog(t, tw - 0.2, 0.4)))
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        press(cv, 760, 520, 300, t, 2.5, WHITE, a3)
        note_burst(cv, t - c3, 940, 520, seed=31, c=GOLD, a=a3, spread=360, up=360, g=520, size=(50, 80), life=1.8,
                   rate=7)
        if t > S.w(3, "free"):
            tag(cv, 1300, 470, "FREE?", GREEN, a3, 64, scale=back_out(prog(t, S.w(3, "free") - 0.1, 0.35)))
        bank(cv, 1300, 690, 160, WHITE, a3)
        text(cv, "needs more than it has", 1300, 820, 28, GREY, a3, "semibold")
    a4 = fade(t, c4 - 0.1, 0.4)
    if a4 > 0:
        # mini loop
        lx, ly = 620, 600
        for k in range(4):
            arc(cv, lx, ly, 170, -90 + k * 90 + 10, 70, RED, 4, a4, True)
        ph = t * 1.2
        dot(cv, (lx + 170 * math.cos(ph * 2 * math.pi), ly + 170 * math.sin(ph * 2 * math.pi)), 10, GOLD, a4)
        text(cv, "same loop", lx, ly + 260, 40, RED, a4, "xbold")
        rods = ease_io(prog(t, S.w(4, "rods") - 0.4, 1.5))
        reactor(cv, 1300, 600, 300, rods, t, a4)
        text(cv, "control rods", 1300, ly + 260, 40, GREEN, a4, "xbold")


# ------------------------------------------------------------------ ending
@scene("ending", trans="dip",
       cam=lambda S: [(S.c(2) - 0.3, 0.8, 960, 580, 1.0, 0), (S.c(3) - 0.3, 0.8, 960, 560, 1.06, 0),
                      (S.c(4) - 0.3, 1.0, 960, 540, 1.0, 0)],
       events=lambda S: [(S.c(1) + 0.5 + k, "tick", 0.5) for k in range(int(S.c(2) - S.c(1)) - 1)] +
       [(S.w(2, "budapest"), "ping", 0.8), (S.w(2, "berlin"), "ping", 0.8), (S.w(2, "harare"), "ping", 0.8),
        (S.w(3, "breaks"), "crack", 1.2), (S.w(4, "thanks"), "pop", 0.8), (S.w(4, "see") - 0.1, "click", 1.0)],
       accent=GOLD)
def sc_ending(cv, t, S):
    c1, c2, c3, c4 = (S.c(i) for i in range(1, 5))
    a1 = fade(t, 0.3, 0.6, c2 + 0.1, 0.4)
    if a1 > 0:
        rrect(cv, 380, 420, 520, 360, 40, (170, 120, 70), 4, a1, True, fill=(170, 120, 70), fill_a=0.06)
        line(cv, (380, 520), (900, 520), (170, 120, 70), 3, a1, False)
        mini_note(cv, 640, 470 - 20 * smooth(prog(t, c1, 1.0)) + 300 * (1 - ease_out(prog(t, 0.4, 0.8))), 300, -4, 1.0, GOLD, a1, glow=True, label="$100")
        text(cv, "your money", 640, 860, 34, GOLD, a1, "bold")
        fr = max(0.0, t - c1) / 40
        timer_ring(cv, 1330, 600, 200, fr, GOLD, a1, "35", "YEARS")
    a2 = fade(t, c2 - 0.1, 0.5, c3 + 0.1, 0.4)
    if a2 > 0:
        u = ease_io(prog(t, c2, 3.0))
        pins = [(47.5, 19.0, RED, smooth(prog(t, S.w(2, "budapest"), 0.3)), "Budapest"),
                (52.5, 13.4, ORANGE, smooth(prog(t, S.w(2, "berlin"), 0.3)), "Berlin", -1),
                (-17.8, 31.0, GREEN, smooth(prog(t, S.w(2, "harare"), 0.3)), "Harare")]
        globe(cv, 960, 620, 340, lerp(40, 14, u), lerp(-30, 22, u), a2, CYAN, pins=pins, t=t)
    a3 = fade(t, c3 - 0.1, 0.5, c4 + 0.1, 0.4)
    if a3 > 0:
        tb = S.w(3, "breaks")
        figure(cv, 560, 820, 280, WHITE, a3, "stand", t)
        figure(cv, 1360, 820, 280, WHITE, a3, "stand", t)
        p0, p1 = (610, 670), (1310, 670)
        if t < tb:
            line(cv, p0, p1, GOLD, 4, a3, True)
            mini_note(cv, 960, 640 + 6 * math.sin(t * 2), 160, 0, 1.0, GOLD, a3, glow=True)
            text(cv, "AGREEMENT", 960, 560, 40, GOLD, a3 * smooth(prog(t, S.w(3, "agreement") - 0.2, 0.4)), "xbold",
                 glow=0.5)
        else:
            u = ease_out(prog(t, tb, 0.6))
            line(cv, p0, (lerp(960, 760, u), 670 + 60 * u), GOLD, 4, a3 * (1 - 0.5 * u), True)
            line(cv, p1, (lerp(960, 1160, u), 670 + 60 * u), GOLD, 4, a3 * (1 - 0.5 * u), True)
            f = prog(t, tb, 1.4)
            mini_note(cv, 960, 640 + 400 * ease_in(f), 160, f * 120, math.cos(t * 5), GREY, a3 * (1 - f))
            text(cv, "AGREEMENT", 960, 560, 40, RED, a3 * (1 - f), "xbold")
    a4 = fade(t, c4 - 0.2, 0.6)
    if a4 > 0:
        logo(cv, 960, 420, 120, a4, t, draw=prog(t, c4, 1.6))
        wordmark(cv, 960, 670, 84, a4 * fade(t, c4 + 0.8, 0.6))
        text(cv, "the physics of money", 960, 725, 30, GOLD, a4 * fade(t, c4 + 1.2, 0.6), "semibold")
        ca = fade(t, S.w(4, "which") - 0.3, 0.4) * (1 - smooth(prog(t, S.w(4, "thanks") - 0.2, 0.4)))
        chip(cv, "which one shocked you most?", 960, 840, WHITE, a4 * ca, 28)
        sa = fade(t, S.w(4, "thanks") - 0.2, 0.5)
        subscribe_button(cv, 960, 860, 120, a4 * sa, pressed=smooth(prog(t, S.w(4, "see") - 0.1, 0.3)))
