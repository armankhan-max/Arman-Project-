"""Countdown #6 China, #5 Greece, #4 Germany (+ shared intro / timer reveal)."""
import math

import numpy as np

from engine import scene
from fx import *  # noqa: F401,F403
from kit import tag, particles_from_rect


# ------------------------------------------------------------------ shared pieces
def intro(cv, t, S, rank, col, country, year, lat, lon, city, big=False, t_name=None, t_tag=None):
    t0 = max(0.05, S.c(0) - 0.1)
    tn = t_name if t_name is not None else t0 + 0.9
    end = S.c(1) - 0.15
    a = 1 - smooth(prog(t, end - 0.5, 0.5))
    if a <= 0.003:
        return
    mv = ease_io(prog(t, tn - 0.15, 0.6))
    x, y = lerp(960, 500, mv), lerp(660, 470, mv)
    cv.save()
    cv.translate(x, y)
    k = lerp(1.0, 0.6, mv)
    cv.scale(k, k)
    if big and t > t0 + 0.3:
        jit = 5 * math.sin(t * 47) * (1 - mv)
        cv.translate(jit, 0)
    rank_slam(cv, t, t0, rank, col, 0, 0, 330, a)
    cv.restore()
    ta = a * smooth(prog(t, tn, 0.3))
    if ta > 0:
        digits_reveal(cv, country.upper(), 500, 640, 96 if len(country) < 9 else 80, WHITE, t, tn, per=0.04,
                      a=ta, weight="xbold")
        pop_text(cv, str(year), 500, 740, 66, PURPLE, t, tn + 0.4, ta, "xbold", 0.5)
    if big and t_tag is not None:
        pop_text(cv, "THE DEADLIEST MONEY EVER PRINTED", 960 if t < tn - 0.2 else 500,
                 900 if t < tn - 0.2 else 820, 44 if t < tn - 0.2 else 30, RED, t, t_tag, a, "xbold", 0.6)
    ga = a * smooth(prog(t, tn - 0.3, 0.6))
    if ga > 0:
        u = ease_io(prog(t, tn - 0.3, 1.7))
        pa = smooth(prog(t, tn + 1.2, 0.3))
        globe(cv, 1300, 580, 300, lerp(0, lat - 8, u), lon - 150 * (1 - u), ga, col,
              pins=[(lat, lon, col, pa, city)], t=t)


def intro_cam(S, x=1300, y=540):
    return [(S.c(1) - 0.95, 0.85, x, y, 2.3, 0), (S.c(1) - 0.12, 0.01, 960, 540, 1.0, 0)]


def intro_events(S, big=False, t_name=None):
    t0 = max(0.05, S.c(0) - 0.1)
    tn = t_name if t_name is not None else t0 + 0.9
    ev = [(t0, "slam", 1.3 if big else 1.0), (S.c(1) - 0.95, "whoosh", 0.7), (tn + 1.2, "ping", 1.0)]
    if big:
        ev += [(max(0.05, S.c(0) - 0.1), "glitch", 1.0), (max(0.05, S.c(0) - 0.1) + 0.55, "boom", 1.0)]
    return ev


def reveal(cv, t, t0, tv, t_end, value, unit, col, rank, sym, name, year):
    """Timer ring sweeps (t0..tv), value slams at tv, then turns into the element card until t_end."""
    a = fade(t, t0 - 0.2, 0.4, t_end, 0.4)
    if a <= 0.003:
        return
    tc = tv + 1.3
    ring_k = 1 - ease_in(prog(t, tc - 0.25, 0.3))
    if ring_k > 0.01:
        cv.save()
        cv.translate(960, 600)
        cv.scale(ring_k, ring_k)
        fr = ease_io(prog(t, t0, tv - t0)) if t < tv else 1.0
        if t < tv:
            val = str(int(t * 31) % 90 + 10)
            vc = GREY
        else:
            val = value
            vc = col
        timer_ring(cv, 0, 0, 210, fr, col if t >= tv else WHITE, a, val, unit if t >= tv else "")
        if t >= tv:
            u = prog(t, tv, 0.6)
            circle(cv, 0, 0, 230 + u * 300, col, 5 * (1 - u) + 0.5, a * (1 - u), True)
        cv.restore()
    if t > tc - 0.1:
        fl = 1 - ease_out(prog(t, tc - 0.1, 0.55))
        bob = 6 * math.sin(t * 2)
        elem_card(cv, 960, 590 + bob, 280, rank, sym, name, f"t½ {value} {unit.lower()}", col, a, flip=fl,
                  year=year)


def reveal_events(t0, tv):
    return [(t0, "ticks", 1.0), (tv, "slam", 1.1), (tv + 1.25, "whoosh", 0.4)]


def balance(cv, x, y, tilt, a, left_fn, right_fn):
    """Beam scale; left_fn/right_fn(cv, px, py) draw pan contents."""
    line(cv, (x, y), (x, y + 330), WHITE, 4, a)
    line(cv, (x - 80, y + 330), (x + 80, y + 330), WHITE, 4, a)
    dot(cv, (x, y), 9, WHITE, a)
    L = 360
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    pl = (x - L * ca, y - L * sa)
    pr = (x + L * ca, y + L * sa)
    line(cv, pl, pr, WHITE, 5, a)
    for (px, py), fn in ((pl, left_fn), (pr, right_fn)):
        line(cv, (px, py), (px - 90, py + 150), GREY, 2, a, False)
        line(cv, (px, py), (px + 90, py + 150), GREY, 2, a, False)
        arc(cv, px, py + 150, 110, 0, 180, WHITE, 3, a)
        line(cv, (px - 110, py + 150), (px + 110, py + 150), WHITE, 3, a)
        fn(cv, px, py + 145)


# ------------------------------------------------------------------ #6 China
@scene("china", trans="zoom",
       cam=lambda S: intro_cam(S) + [(S.c(2) - 0.2, 0.8, 960, 560, 1.08, 0), (S.c(3) - 0.2, 0.6, 900, 560, 1.15, -1),
                                     (S.c(4) - 0.3, 0.6, 960, 560, 1.0, 0), (S.c(5) - 0.2, 0.8, 960, 580, 1.1, 0)],
       events=lambda S: intro_events(S) + reveal_events(S.w(4, "doubling") - 0.3, S.w(4, "five")) +
       [(S.w(1, "gold"), "sparkle", 1), (S.c(2) + 0.6, "coins", 1.0), (S.c(3) + 0.3, "press", 5.0),
        (S.w(3, "printed"), "slam", 0.9), (S.w(5, "country") - 0.3, "dissolve", 1.0)],
       accent=GOLD)
def sc_china(cv, t, S):
    intro(cv, t, S, 6, GOLD, "China", 1949, 32, 118.8, "Nanjing")
    c1, c2, c3, c4, c5 = (S.c(i) for i in range(1, 6))
    # the gold yuan is born
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        dr = ease_out(prog(t, c1, 1.0))
        banknote(cv, 960, 600, 680, GOLD, a1, "GY", t=dr if dr < 1 else 1.0, label_size=40, sym="¥")
        pop_text(cv, "AUG 1948", 960, 330, 40, PURPLE, t, c1 + 0.3, a1, "xbold", 0.4)
        if t > S.w(1, "gold"):
            pop_text(cv, "GOLD YUAN", 960, 860, 64, GOLD, t, S.w(1, "gold"), a1, "xbold", 0.7)
            rng = np.random.default_rng(2)
            for k in range(16):
                ph = (t * 0.7 + k / 16) % 1.0
                px, py = 960 + rng.uniform(-420, 420), 600 + rng.uniform(-200, 200)
                dot(cv, (px, py - ph * 60), 3 * (1 - ph) + 1, GOLD, a1 * (1 - ph))
    # exchange: gold in, paper out
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        bank(cv, 960, 640, 300, WHITE, a2)
        n = 10
        for k in range(n):
            ph = (t * 0.45 + k / n) % 1.0
            x = lerp(140, 780, ph)
            y = 640 + 70 * math.sin(k * 2.1) * (1 - ph)
            al = a2 * clamp(ph / 0.1) * clamp((1 - ph) / 0.12)
            kind = k % 3
            if kind == 0:
                coin(cv, x, y, 42, GOLD, al, True, "Au")
            elif kind == 1:
                coin(cv, x, y, 38, (200, 205, 220), al, False, "Ag")
            else:
                mini_note(cv, x, y, 110, 0, 1.0, GREEN, al, label="$")
            ph2 = (t * 0.6 + k / n) % 1.0
            x2 = lerp(1140, 1790, ph2)
            y2 = 640 + 90 * math.sin(k * 1.7) * ph2
            mini_note(cv, x2, y2, 120, 10 * math.sin(k + t), math.cos(t * 2 + k), GOLD,
                      a2 * clamp(ph2 / 0.1) * clamp((1 - ph2) / 0.15))
        text(cv, "gold · silver · dollars", 500, 860, 34, GOLD, a2, "bold")
        text(cv, "paper", 1420, 860, 34, WHITE, a2, "bold")
        arrow(cv, (420, 930), (820, 930), GOLD, 3, a2, head=14)
        arrow(cv, (1100, 930), (1560, 930), WHITE, 3, a2, head=14)
    # war + printing press
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        sp = 1 + 3 * prog(t, c3, 5)
        press(cv, 700, 620, 330, t, sp, WHITE, a3)
        note_burst(cv, t - c3, 905, 620, seed=3, c=GOLD, a=a3, spread=420, up=380, g=500, size=(50, 90), life=2.0,
                   rate=6 + 12 * prog(t, c3, 5), t_end=None, right=True)
        # war: crossed swords + flashes
        wx, wy = 1430, 470
        for sgn in (-1, 1):
            line(cv, (wx - 110 * sgn, wy + 110), (wx + 110 * sgn, wy - 110), RED, 6, a3)
            line(cv, (wx - 70 * sgn - 25, wy + 70 - 25 * sgn), (wx - 70 * sgn + 25, wy + 70 + 25 * sgn), RED, 5, a3)
        text(cv, "CIVIL WAR", wx, wy + 200, 50, RED, a3, "xbold", glow=0.5)
        for k in range(5):
            ph = (t * 1.3 + k * 0.37) % 1.0
            circle(cv, wx + 200 * math.cos(k * 2.3), wy + 120 * math.sin(k * 1.7), 10 + ph * 70, ORANGE, 2,
                   a3 * (1 - ph), False)
        if t > S.w(3, "printed"):
            pop_text(cv, "PRINT", 700, 360, 90, GOLD, t, S.w(3, "printed"), a3, "xbold", 0.8)
    reveal(cv, t, S.w(4, "doubling") - 0.3, S.w(4, "five"), c5 - 0.1, "5.3", "DAYS", GOLD, 6, "GY", "gold yuan",
           1949)
    # under a year
    a5 = fade(t, c5 - 0.1, 0.5)
    if a5 > 0:
        x0, x1, y = 420, 1500, 640
        u = ease_io(prog(t, c5 + 0.2, 2.6))
        line(cv, (x0, y), (x1, y), DIM, 6, a5, False)
        line(cv, (x0, y), (lerp(x0, x1, u), y), GOLD, 6, a5, True)
        dot(cv, (lerp(x0, x1, u), y), 10, WHITE, a5)
        text(cv, "AUG 1948", x0, y + 70, 34, GOLD, a5, "bold")
        text(cv, "JUL 1949", x1, y + 70, 34, RED, a5, "bold")
        pop_text(cv, "< 1 YEAR", (x0 + x1) / 2, y - 90, 70, WHITE, t, c5 + 1.0, a5, "xbold", 0.5)
        tc = S.w(5, "country") - 0.3
        na = a5 * (1 - smooth(prog(t, tc, 0.6)))
        mini_note(cv, x1 + 130, y, 170, 0, 1.0, GOLD, na, glow=True, label="GY")
        particles_from_rect(cv, x1 + 130, y, 170, 80, prog(t, tc, 2.0), GOLD, 120, 4, a5, 300)


# ------------------------------------------------------------------ #5 Greece
def _boat(cv, x, y, s, c, a, t):
    yy = y + 6 * math.sin(t * 2)
    polyline(cv, [(x - s * 0.6, yy), (x - s * 0.45, yy + s * 0.25), (x + s * 0.45, yy + s * 0.25), (x + s * 0.6, yy),
                  (x - s * 0.6, yy)], c, 3, a)
    line(cv, (x, yy), (x, yy - s * 0.7), c, 3, a)
    polyline(cv, [(x, yy - s * 0.65), (x + s * 0.4, yy - s * 0.15), (x, yy - s * 0.15)], c, 3, a)


@scene("greece", trans="zoom",
       cam=lambda S: intro_cam(S) + [(S.w(1, "food") - 0.3, 0.7, 560, 600, 1.2, 0),
                                     (S.w(1, "trade") - 0.2, 0.7, 960, 600, 1.2, 0),
                                     (S.w(1, "forced") - 0.2, 0.7, 1360, 600, 1.2, 0),
                                     (S.c(2) - 0.2, 0.5, 960, 560, 1.05, 0), (S.c(3) - 0.2, 0.6, 960, 560, 1.0, 0),
                                     (S.c(5) - 0.2, 0.8, 960, 600, 1.05, 0)],
       events=lambda S: intro_events(S) + reveal_events(S.w(4, "doubling") - 0.3, S.w(4, "four")) +
       [(S.w(1, "food"), "pop", 1), (S.w(1, "trade"), "pop", 1), (S.w(1, "forced") + 0.3, "stamp", 1.0),
        (S.w(2, "print"), "slam", 1.0), (S.w(3, "hundred"), "ticks", 1.0), (S.c(5) + 0.4, "coins", 0.6)],
       accent=CYAN)
def sc_greece(cv, t, S):
    intro(cv, t, S, 5, CYAN, "Greece", 1944, 38, 23.7, "Athens")
    c1, c2, c3, c4, c5 = (S.c(i) for i in range(1, 6))
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        u = smooth(prog(t, S.w(1, "food") - 0.3, 0.4))
        if u > 0:
            rrect(cv, 400, 420, 320, 360, 24, ORANGE, 2.5, a1 * u, True, fill=ORANGE, fill_a=0.05)
            wheat(cv, 560, 610, 150, GOLD, a1 * u)
            k = prog(t, S.w(1, "food"), 1.6)
            arrow(cv, (600, 560), (600 + 260 * ease_out(k), 480 - 80 * ease_out(k)), RED, 5, a1 * u, head=20)
            text(cv, "FOOD TAKEN", 560, 840, 36, ORANGE, a1 * u, "xbold")
        u = smooth(prog(t, S.w(1, "trade") - 0.3, 0.4))
        if u > 0:
            rrect(cv, 800, 420, 320, 360, 24, BLUE, 2.5, a1 * u, True, fill=BLUE, fill_a=0.05)
            _boat(cv, 960, 600, 170, BLUE, a1 * u, t)
            dashed(cv, (830, 720), (1090, 720), BLUE, 3, a1 * u)
            cross(cv, 960, 720, 40, RED, 6, a1 * u, t=ease_out(prog(t, S.w(1, "cut"), 0.4)))
            text(cv, "TRADE CUT", 960, 840, 36, BLUE, a1 * u, "xbold")
        u = smooth(prog(t, S.w(1, "forced") - 0.3, 0.4))
        if u > 0:
            rrect(cv, 1200, 420, 320, 360, 24, RED, 2.5, a1 * u, True, fill=RED, fill_a=0.05)
            document(cv, 1360, 600, 170, WHITE, a1 * u, 5, sign=prog(t, S.w(1, "forced"), 0.6), title="INVOICE")
            st = prog(t, S.w(1, "forced") + 0.2, 0.15)
            if st > 0:
                cv.save()
                cv.translate(1380, 640)
                cv.rotate(-14)
                k = lerp(2.2, 1.0, ease_out(st))
                cv.scale(k, k)
                rrect(cv, -90, -36, 180, 72, 10, RED, 4, a1 * st, True)
                text(cv, "PAY", 0, 18, 46, RED, a1 * st, "xbold")
                cv.restore()
            text(cv, "OCCUPATION COSTS", 1360, 840, 30, RED, a1 * u, "xbold")
    a2 = fade(t, c2 - 0.1, 0.3, c3 + 0.1, 0.35)
    if a2 > 0:
        press(cv, 960, 620, 330, t, 3.0, WHITE, a2)
        note_burst(cv, t - S.w(2, "print"), 1160, 620, n=46, seed=8, c=CYAN, a=a2, spread=700, up=800, g=1000)
        pop_text(cv, "PRINT", 960, 330, 96, CYAN, t, S.w(2, "print"), a2, "xbold", 0.8)
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        banknote(cv, 960, 520, 760, CYAN, a3, None, t=1.0, sym="Δ")
        text(cv, "ΔΡΑΧΜΑΙ", 960, 420, 34, CYAN, a3, "bold")
        digits_reveal(cv, "100,000,000,000", 960, 860, 88, WHITE, t, S.w(3, "hundred"), per=0.07, a=a3,
                      hl_from=3, hl_c=CYAN)
        text(cv, "drachmas", 960, 930, 34, CYAN, a3 * smooth(prog(t, S.w(3, "drachmas"), 0.4)), "bold")
    reveal(cv, t, S.w(4, "doubling") - 0.3, S.w(4, "four"), c5 - 0.05, "4.3", "DAYS", CYAN, 5, "Dr", "drachma",
           1944)
    a5 = fade(t, c5 - 0.1, 0.5)
    if a5 > 0:
        wob = 18 * math.exp(-max(0, t - c5) * 1.6) * math.sin((t - c5) * 6)

        def left(cv_, px, py):
            bundle_stack(cv_, px, py, 110, min(6, 1 + (t - c5) * 6), CYAN, a5, t)
            text(cv_, "50,000,000,000", px, py + 155, 32, CYAN, a5, "bold")
            text(cv_, "old drachmas", px, py + 195, 26, GREY, a5, "semibold")

        def right(cv_, px, py):
            coin(cv_, px, py - 50, 48, GOLD, a5, True, "1")
            text(cv_, "1", px, py + 155, 32, GOLD, a5, "bold")
            text(cv_, "new drachma", px, py + 195, 26, GREY, a5, "semibold")

        balance(cv, 960, 430, wob, a5, left, right)
        pop_text(cv, "=", 960, 350, 90, WHITE, t, S.w(5, "worth"), a5, "xbold", 0.4)


# ------------------------------------------------------------------ #4 Germany
_GB = [(0, 250), (6, 3465), (7, 69000), (8, 1.512e6), (9, 1.743e9), (10, 2.0e11)]


def bread_g(m):
    for (x0, y0), (x1, y1) in zip(_GB, _GB[1:]):
        if m <= x1:
            u = (m - x0) / (x1 - x0)
            return 10 ** lerp(math.log10(y0), math.log10(y1), u)
    return _GB[-1][1]


def fmt_marks(v):
    if v >= 1e9:
        return f"{v / 1e9:,.0f} billion"
    if v >= 1e6:
        return f"{v / 1e6:,.1f} million"
    return f"{v:,.0f}"


@scene("germany", trans="zoom",
       cam=lambda S: intro_cam(S) + [(S.w(1, "january") + 0.3, 2.5, 760, 640, 1.18, 0),
                                     (S.w(1, "november") - 0.6, 1.8, 1260, 400, 1.3, 1),
                                     (S.c(2) - 0.5, 0.9, 960, 560, 1.0, 0),
                                     (S.w(3, "walls") - 0.3, 0.7, 520, 600, 1.25, 0),
                                     (S.w(3, "towers") - 0.3, 0.7, 960, 600, 1.25, 0),
                                     (S.w(3, "burned") - 0.3, 0.7, 1400, 600, 1.25, 0),
                                     (S.w(3, "cheaper") - 0.2, 1.0, 960, 580, 1.0, 0)],
       events=lambda S: intro_events(S) + reveal_events(S.w(4, "doubling") - 0.3, S.w(4, "three")) +
       [(S.w(1, "billion") - 2.6, "riser", 1.0), (S.w(1, "billion"), "hit", 1.0), (S.w(2, "twice"), "hit", 0.7),
        (S.w(3, "walls"), "pop", 1), (S.w(3, "towers"), "pop", 1), (S.w(3, "burned"), "fire", 3.0),
        (S.c(5) + 0.3, "flap", 1.2), (S.w(5, "trillion"), "hit", 0.9)],
       accent=ORANGE)
def sc_germany(cv, t, S):
    intro(cv, t, S, 4, ORANGE, "Germany", 1923, 52.5, 13.4, "Berlin")
    c1, c2, c3, c4, c5 = (S.c(i) for i in range(1, 6))
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        ax = Axes(360, 900, 1140, 600, (0, 10.4), (100, 1e12), logy=True)
        months = "JFMAMJJASON"
        ax.draw(cv, a1, ease_out(prog(t, c1, 0.7)), xticks=[(i, months[i]) for i in range(11)],
                yticks=((100, "100"), (1e4, "10k"), (1e6, "1M"), (1e8, "100M"), (1e10, "10B"), (1e12, "1T")),
                xlabel="1923", grid=True)
        m = 10 * ease_in(prog(t, S.w(1, "january"), S.w(1, "billion") - S.w(1, "january") + 0.1) ** 0.8)
        ms = np.linspace(0, m, 80)
        ax.curve(cv, ms, [bread_g(x) for x in ms], ORANGE, 4.5, a1, head=False)
        px, py = ax.P(m, bread_g(m))
        dot(cv, (px, py), 9, WHITE, a1)
        bread(cv, px - 10, py - 70, 70, ORANGE, a1)
        tag(cv, px + 170, py + 10, fmt_marks(bread_g(m)), PINK, a1, 32)
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        clock(cv, 620, 600, 190, t * 2.2, WHITE, a2)
        for k, an in enumerate((-60, 120)):
            b = math.radians(an - 90)
            pop_text(cv, "PAY", 620 + math.cos(b) * 260, 610 + math.sin(b) * 260, 40, GOLD, t,
                     S.w(2, "paid") + k * 0.35, a2, "xbold", 0.5)
        pop_text(cv, "×2 A DAY", 620, 900, 56, GOLD, t, S.w(2, "twice"), a2, "xbold", 0.6)
        u = prog(t, S.w(2, "rushed") - 0.3, 2.4)
        x = lerp(1060, 1700, ease_io(u))
        figure(cv, x, 800, 200, WHITE, a2, "run" if 0 < u < 1 else "stand", t)
        mini_note(cv, x + 20, 560 + 8 * math.sin(t * 6), 100, -10, 1.0, GOLD, a2, glow=True)
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        # wallpaper
        u = smooth(prog(t, S.w(3, "walls") - 0.3, 0.4))
        if u > 0:
            polyline(cv, [(300, 360), (300, 820), (740, 820), (740, 360)], WHITE, 3, a3 * u)
            k = prog(t, S.w(3, "walls"), 2.2) * 24
            for i in range(int(k) + 1):
                if i >= 24:
                    break
                r_, c_ = divmod(i, 4)
                f = clamp(k - i)
                mini_note(cv, 360 + c_ * 108, 400 + r_ * 70 - (1 - ease_out(f)) * 40, 96, 0, 1.0, ORANGE, a3 * u * f)
            text(cv, "WALLPAPER", 520, 900, 40, ORANGE, a3 * u, "xbold")
        u = smooth(prog(t, S.w(3, "towers") - 0.3, 0.4))
        if u > 0:
            n = prog(t, S.w(3, "towers"), 2.0) * 9
            bundle_stack(cv, 930, 820, 150, n, GOLD, a3 * u, t, wobble=1.0)
            figure(cv, 1080, 820, 120, WHITE, a3 * u, "arms_up", t)
            text(cv, "TOYS", 960, 900, 40, GOLD, a3 * u, "xbold")
        u = smooth(prog(t, S.w(3, "burned") - 0.3, 0.4))
        if u > 0:
            stove(cv, 1400, 820, 300, t, a3 * u, WHITE, burn=smooth(prog(t, S.w(3, "burned"), 0.5)))
            for k in range(4):
                ph = (t * 0.6 + k / 4) % 1.0
                mini_note(cv, 1400 + 30 * math.sin(k * 2), lerp(380, 640, ph), 80, ph * 200, math.cos(t * 3 + k),
                          GOLD, a3 * u * (1 - ph))
            text(cv, "FUEL", 1400, 900, 40, RED, a3 * u, "xbold")
    reveal(cv, t, S.w(4, "doubling") - 0.3, S.w(4, "three"), c5 - 0.05, "3.7", "DAYS", ORANGE, 4, "Pm",
           "papiermark", 1923)
    a5 = fade(t, c5 - 0.1, 0.5)
    if a5 > 0:
        coin(cv, 330, 600, 90, GREEN, a5, True, "$1")
        text(cv, "=", 500, 630, 90, WHITE, a5, "xbold")
        split_flap(cv, 1110, 630, 84, "4,200,000,000,000", t, c5 + 0.3, ORANGE, a5, seed=4)
        pop_text(cv, "MARKS", 1110, 780, 52, ORANGE, t, S.w(5, "marks") - 0.1, a5, "xbold", 0.5)
