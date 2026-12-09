"""Why money dies (feedback loop), mid-roll, #3 Yugoslavia, #2 Zimbabwe."""
import math

import numpy as np

from engine import scene
from fx import *  # noqa: F401,F403
from kit import tag, particles_from_rect
from scenes_b import intro, intro_cam, intro_events, reveal, reveal_events


# ------------------------------------------------------------------ feedback
def octagon(cv, x, y, r, c, a):
    pts = [(x + r * math.cos(math.radians(22.5 + k * 45)), y + r * math.sin(math.radians(22.5 + k * 45)))
           for k in range(9)]
    draw_path(cv, poly(pts, True), c, 5, a, True, fill=c, fill_a=0.15)
    text(cv, "STOP", x, y + r * 0.2, r * 0.55, WHITE, a, "xbold")


@scene("feedback", trans="whip",
       cam=lambda S: [(S.c(2) - 0.3, 0.8, 960, 600, 1.08, 0), (S.w(3, "scream") - 0.6, 0.8, 960, 600, 1.2, 0),
                      (S.w(3, "feedback"), 0.4, 960, 560, 1.0, 0)],
       events=lambda S: [(S.w(0, "none"), "pop", 1), (S.w(1, "stop"), "hit", 0.8), (S.w(1, "physics"), "sparkle", 1),
                         (S.w(2, "tiny"), "blip", 0.5), (S.w(2, "louder", 0), "blip", 0.8),
                         (S.w(2, "louder", 1), "blip", 1.1),
                         (S.w(3, "whisper"), "screech", S.w(3, "scream", end=True) - S.w(3, "whisper") + 0.25),
                         (S.w(3, "feedback"), "slam", 1.0), (S.w(3, "feedback"), "glitch", 0.6)],
       accent=CYAN)
def sc_feedback(cv, t, S):
    c1, c2, c3 = S.c(1), S.c(2), S.c(3)
    a0 = fade(t, 0.2, 0.5, c1 + 0.1, 0.35)
    if a0 > 0:
        for i, (x, yr) in enumerate(((520, "China"), (960, "Germany"), (1400, "Hungary"))):
            u = prog(t, 0.3 + i * 0.25, 0.4)
            bank(cv, x, 640, 210, WHITE, a0 * smooth(u))
            text(cv, yr, x, 820, 32, GREY, a0 * smooth(u), "semibold")
            if t > S.w(0, "none"):
                pop_text(cv, "?", x + 6 * math.sin(t * 5 + i), 420 + 10 * math.sin(t * 4 + i), 110, RED, t,
                         S.w(0, "none") + i * 0.12, a0, "xbold", 0.6)
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        u = prog(t, S.w(1, "stop") - 0.2, 0.35)
        if u > 0:
            cv.save()
            cv.translate(700, 600)
            k = back_out(u)
            cv.scale(k, k)
            cv.rotate(4 * math.sin(t * 9) * math.exp(-(t - S.w(1, "stop")) * 1.5))
            octagon(cv, 0, 0, 170, RED, a1)
            cv.restore()
        u = prog(t, S.w(1, "physics") - 0.2, 0.4)
        if u > 0:
            atom(cv, 1240, 600, 150 * back_out(u), CYAN, a1, t)
            text(cv, "physics", 1240, 830, 40, CYAN, a1 * smooth(u), "bold")
    a2 = fade(t, c2 - 0.1, 0.5, c3 + 0.3, 0.4)
    if a2 > 0:
        lvl = 0.15 + 0.85 * prog(t, c2, c3 - c2 + 1.0) ** 1.6
        mic(cv, 520, 640, 300, WHITE, a2)
        speaker(cv, 1400, 640, 340, WHITE, a2, pulse=math.sin(t * 30) * lvl)
        rings(cv, 1400, 600, t, CYAN, a2 * (0.4 + 0.6 * lvl), 5, 40, 200 + 500 * lvl, 0.8 + 1.5 * lvl, 3,
              dir_=180)
        # path mic -> speaker (cable) and speaker -> mic (sound)
        cab = [(520, 790), (520, 860), (1400, 860), (1400, 810)]
        polyline(cv, cab, GREY, 2.5, a2, glow=False)
        for k in range(3):
            ph = (t * (0.4 + 1.2 * lvl) + k / 3) % 1.0
            p = cab[1] if ph < 0.05 else None
            x = lerp(520, 1400, ph)
            dot(cv, (x, 860), 6 + 8 * lvl, GOLD, a2)
            x2 = lerp(1400, 520, ph)
            y2 = 380 - 120 * math.sin(ph * math.pi)
            dot(cv, (x2, y2), 6 + 10 * lvl, CYAN, a2)
        text(cv, "louder", 960, 930, 30, GOLD, a2, "bold")
        # level meter
        for k in range(12):
            on = k / 12 < lvl
            cc = mixc(GREEN, RED, k / 11)
            rect_fill(cv, 820 + k * 24, 300, 18, 44, cc if on else FAINT, a2 * (1 if on else 0.6), r=3)
    a3 = fade(t, c3 - 0.1, 0.4)
    if a3 > 0:
        tw, ts = S.w(3, "whisper"), S.w(3, "scream")
        g = 8 * math.exp(math.log(320 / 8) * clamp((t - tw) / max(0.3, ts - tw)))
        g = min(g, 320)
        col = mixc(GREEN, RED, clamp((t - tw) / max(0.3, ts - tw)))
        pts = []
        for i in range(240):
            x = 260 + i * 1400 / 239
            env = 0.6 + 0.4 * math.sin(i / 239 * math.pi)
            v = math.sin(i * 0.55 + t * 40) * g * env
            v = max(-260, min(260, v))
            pts.append((x, 620 + v))
        polyline(cv, pts, col, 3, a3 * (1 - 0.6 * prog(t, S.w(3, "feedback") - 0.2, 0.3)))
        if t > ts:
            line(cv, (260, 360), (1660, 360), RED, 2, a3 * 0.6, False)
            line(cv, (260, 880), (1660, 880), RED, 2, a3 * 0.6, False)
            text(cv, "CLIPPING", 1660, 345, 26, RED, a3, "bold", align="right")
        tf = S.w(3, "feedback")
        if t > tf:
            cv.save()
            cv.translate(960, 640)
            k = lerp(2.0, 1.0, ease_out(prog(t, tf, 0.25)))
            cv.scale(k, k)
            text(cv, "FEEDBACK LOOP", 0, 0, 110, WHITE, a3 * smooth(prog(t, tf, 0.15)), "xbold", glow=0.6)
            cv.restore()
            rings(cv, 960, 600, t, CYAN, a3 * 0.6, 4, 200, 700, 0.5, 2)


# ------------------------------------------------------------------ the money loop
NODES = [(-90, "PRINT", GOLD), (0, "PRICES ↑", PINK), (90, "SPEND FASTER", ORANGE), (180, "BIGGER BILLS", CYAN)]


@scene("loop", trans="zoom",
       cam=lambda S: [(S.c(4) - 0.2, 1.0, 1100, 600, 1.0, 0), (S.c(5) - 0.3, 1.0, 960, 560, 1.0, 0),
                      (S.w(5, "back"), 0.5, 960, 580, 1.06, -1.5)],
       events=lambda S: [(S.w(1, "prints"), "pop", 1), (S.w(1, "rise"), "pop", 1), (S.w(2, "spend"), "pop", 1),
                         (S.w(3, "bills"), "pop", 1), (S.w(3, "more"), "hit", 0.7),
                         (S.w(4, "late"), "stamp", 1.0), (S.w(4, "fraction"), "down", 1.0),
                         (S.w(5, "louder") - 0.5, "riser", 1.0), (S.w(5, "back"), "slam", 1.2),
                         (S.w(5, "back"), "glitch", 0.7)],
       accent=PINK)
def sc_loop(cv, t, S):
    c1, c2, c3, c4, c5 = (S.c(i) for i in range(1, 6))
    appear = [S.w(1, "prints"), S.w(1, "rise"), S.w(2, "spend"), S.w(3, "bills")]
    side = smooth(prog(t, c4 - 0.2, 0.9)) * (1 - smooth(prog(t, c5 - 0.3, 0.9)))
    cx, cy, k = lerp(960, 560, side), 610, lerp(1.0, 0.72, side)
    la = fade(t, 0.2, 0.5)
    tl = max(0.0, t - c1)
    phase = 0.32 * tl + 0.012 * tl * tl
    heat = clamp(tl / (S.dur - c1))
    cv.save()
    cv.translate(cx, cy)
    cv.scale(k, k)
    R = 300
    ring_c = mixc(WHITE, RED, heat * 0.9)
    circle(cv, 0, 0, R, DIM, 2, la * 0.6)
    ta0 = fade(t, 0.3, 0.5, c1 - 0.3, 0.4)
    if ta0 > 0:
        pop_text(cv, "THE MONEY LOOP", 0, 20, 62, PINK, t, 0.35, ta0, "xbold", 0.6)
        b0 = t * 1.4 - math.pi / 2
        dot(cv, (R * math.cos(b0), R * math.sin(b0)), 12, GOLD, ta0)
        glow_blob(cv, R * math.cos(b0), R * math.sin(b0), 70, GOLD, 0.25 * ta0)
    for i in range(4):
        a0 = NODES[i][0]
        u = prog(t, appear[(i + 1) % 4] - 0.2, 0.7) if i < 3 else prog(t, appear[0] + 0.1, 0.01) * prog(t,
                                                                                                        appear[3], 0.7)
        if u > 0:
            arc(cv, 0, 0, R, a0 + 14, 62 * ease_out(u), ring_c, 4 + 3 * heat, la, True)
            if u >= 1:
                b = math.radians(a0 + 76)
                hx, hy = R * math.cos(b), R * math.sin(b)
                arrow(cv, (hx - 2 * math.sin(b) * -1, hy - 2 * math.cos(b)), (hx - 14 * math.sin(b), hy +
                                                                               14 * math.cos(b)), ring_c, 4, la,
                      head=20)
    if t > c1:
        b = phase * 2 * math.pi - math.pi / 2
        for j in range(6):
            bb = b - j * 0.06
            dot(cv, (R * math.cos(bb), R * math.sin(bb)), (10 + 14 * heat) * (1 - j * 0.13), mixc(GOLD, RED, heat),
                la * (1 - j * 0.15))
        glow_blob(cv, R * math.cos(b), R * math.sin(b), 80 + 120 * heat, RED, 0.25 * heat * la)
    glow_blob(cv, 0, 0, 260, RED, 0.18 * heat * la)
    text(cv, "laps", 0, -20, 30, GREY, la * smooth(prog(t, c1, 0.5)), "semibold")
    text(cv, str(int(phase)), 0, 50, 76, mixc(WHITE, RED, heat), la * smooth(prog(t, c1, 0.5)), "xbold", glow=0.5)
    for i, (ang, lab, c) in enumerate(NODES):
        u = prog(t, appear[i] - 0.15, 0.35)
        if u <= 0:
            continue
        b = math.radians(ang)
        nx, ny = R * math.cos(b), R * math.sin(b)
        cv.save()
        cv.translate(nx, ny)
        kk = back_out(u)
        cv.scale(kk, kk)
        hit = max(0.0, 1 - abs(((phase * 360 - 90 - ang + 180) % 360) - 180) / 25) if t > c1 else 0
        rrect(cv, -125, -44, 250, 88, 22, c, 3 + 2 * hit, la, True, fill=c, fill_a=0.12 + 0.25 * hit)
        text(cv, lab, 0, 12, 30, c, la, "xbold", glow=0.3 + 0.5 * hit)
        cv.restore()
    cv.restore()
    # taxes arrive late
    ta = fade(t, c4 - 0.1, 0.5, c5 + 0.1, 0.4)
    if ta > 0:
        bank(cv, 1600, 660, 220, WHITE, ta)
        text(cv, "TREASURY", 1600, 830, 32, WHITE, ta, "bold")
        u = ease_io(prog(t, c4 + 1.0, S.w(4, "fraction") - c4))
        ex = lerp(1000, 1480, u)
        envelope(cv, ex, 470, 110, GREEN, ta)
        val = 100 * (0.12 ** u)
        tag(cv, ex, 380, f"${val:.0f}", mixc(GREEN, RED, u), ta, 34)
        text(cv, "TAX", ex, 540, 26, GREEN, ta, "bold")
        if t > S.w(4, "late"):
            st = prog(t, S.w(4, "late"), 0.15)
            cv.save()
            cv.translate(1250, 300)
            cv.rotate(-10)
            kk = lerp(2.2, 1.0, ease_out(st))
            cv.scale(kk, kk)
            rrect(cv, -100, -40, 200, 80, 10, RED, 4, ta * st, True)
            text(cv, "LATE", 0, 20, 50, RED, ta * st, "xbold")
            cv.restore()
        if t > S.w(4, "prints"):
            note_burst(cv, t - S.w(4, "prints"), 1600, 560, n=30, seed=4, c=GOLD, a=ta, spread=420, up=700, g=900)
    # brakes vs loop
    ba = fade(t, c5 - 0.1, 0.5)
    if ba > 0:
        lv = lerp(0.35, 1.0, ease_in(prog(t, c5, S.w(5, "brakes") - c5 + 0.4)))
        for j, (lab, v, c) in enumerate((("LOOP", lv, RED), ("BRAKES", 0.55, GREEN))):
            y = 560 + j * 110
            text(cv, lab, 120, y - 30, 32, c, ba, "xbold", align="left")
            rrect(cv, 120, y - 18, 340, 40, 10, DIM, 1.5, ba, False)
            rect_fill(cv, 124, y - 14, 332 * v, 32, c, ba * 0.8, r=7)
        if t > S.w(5, "back"):
            pop_text(cv, "NO WAY BACK", 960, 1000, 54, RED, t, S.w(5, "back"), ba, "xbold", 0.6)


# ------------------------------------------------------------------ mid-roll
@scene("subscribe", trans="whip",
       events=lambda S: [(S.w(0, "subscribing") + 0.5, "click", 1.0), (S.w(0, "subscribing") + 0.9, "bell", 1.0),
                         (S.w(0, "overnight"), "dissolve", 0.8), (S.c(1) + 0.2, "whoosh", 0.6),
                         (S.w(1, "days"), "glitch", 0.7), (S.w(1, "days"), "hit", 0.9)],
       accent=RED)
def sc_subscribe(cv, t, S):
    c1 = S.c(1)
    a0 = fade(t, 0.2, 0.5, c1 + 0.1, 0.4)
    ts = S.w(0, "subscribing")
    if a0 > 0:
        pressed = smooth(prog(t, ts + 0.45, 0.2))
        subscribe_button(cv, 1060, 560, 190, a0, pressed)
        cu = ease_io(prog(t, ts - 0.4, 0.85))
        cursor(cv, lerp(1500, 1120, cu), lerp(860, 590, cu), 40, a0)
        bell(cv, 1420, 560, 130, WHITE, a0, swing=math.sin((t - ts) * 14) * math.exp(-max(0, t - ts - 0.9) * 2)
             if t > ts + 0.9 else 0)
        to = S.w(0, "overnight")
        mini_note(cv, 520, 560, 330, 0, 1.0, GOLD, a0 * (1 - smooth(prog(t, to - 0.2, 0.8))), glow=True)
        particles_from_rect(cv, 520, 560, 330, 150, prog(t, to - 0.2, 2.2), GOLD, 160, 6, a0, 260)
        text(cv, "loses value overnight", 520, 760, 34, GREY, a0 * smooth(prog(t, to - 0.6, 0.5)), "semibold")
        text(cv, "free", 1060, 760, 40, GREEN, a0 * smooth(prog(t, ts + 0.6, 0.4)), "bold")
    a1 = fade(t, c1 - 0.1, 0.5)
    if a1 > 0:
        for i, (r, c) in enumerate(((3, PURPLE), (2, GREEN), (1, RED))):
            u = prog(t, c1 + 0.2 + i * 0.2, 0.5)
            x = 960 + (i - 1) * 340
            y = 600 + (1 - ease_out(u)) * 500 + 8 * math.sin(t * 2 + i)
            elem_card(cv, x, y, 240, r, "", "", "", c, a1 * smooth(u), flip=1.0)
            text(cv, "#" + str(r), x, y + 210, 44, c, a1 * smooth(u), "xbold", glow=0.4)
        td = S.w(1, "days")
        if t > td:
            cv.save()
            cv.translate(960, 380)
            k = lerp(1.8, 1.0, ease_out(prog(t, td, 0.25)))
            cv.scale(k, k)
            text(cv, "HOURS", 0, 0, 96, RED, a1 * smooth(prog(t, td, 0.12)), "xbold", glow=0.7)
            cv.restore()


# ------------------------------------------------------------------ #3 Yugoslavia
@scene("yugo", trans="zoom",
       cam=lambda S: intro_cam(S) + [(S.c(2) - 0.2, 0.7, 960, 580, 1.04, 0), (S.c(3) - 0.2, 0.7, 960, 580, 1.0, 0)],
       events=lambda S: intro_events(S) + reveal_events(S.w(4, "doubling") - 0.3, S.w(4, "thirty")) +
       [(S.w(1, "war"), "slam", 0.8), (S.w(1, "sanctions"), "slam", 0.8), (S.w(1, "printing"), "slam", 0.9),
        (S.w(2, "five"), "ticks", 1.0), (S.w(2, "worthless"), "crack", 1.0), (S.c(3) + 0.4, "flap", 3.0),
        (S.w(3, "deutsche"), "coins", 0.7), (S.w(5, "weekend"), "hit", 0.8)],
       accent=PURPLE)
def sc_yugo(cv, t, S):
    intro(cv, t, S, 3, PURPLE, "Yugoslavia", 1994, 44.8, 20.5, "Belgrade")
    c1, c2, c3, c4, c5 = (S.c(i) for i in range(1, 6))
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        for i, (w_, lab, c) in enumerate((("war", "WAR", RED), ("sanctions", "SANCTIONS", PURPLE),
                                          ("printing", "PRINTING", GOLD))):
            tw = S.w(1, w_)
            u = prog(t, tw - 0.05, 0.25)
            if u <= 0:
                continue
            y = 420 + i * 190
            cv.save()
            cv.translate(1010, y)
            k = lerp(2.2, 1.0, ease_out(u))
            cv.scale(k, k)
            text(cv, lab, 0, 30, 96, c, a1 * smooth(u), "xbold", align="left", glow=0.5)
            cv.restore()
            ia = a1 * smooth(u)
            if i == 0:
                for sgn in (-1, 1):
                    line(cv, (860 - 60 * sgn, y + 60), (860 + 60 * sgn, y - 60), RED, 5, ia)
            elif i == 1:
                lock(cv, 860, y, 110, PURPLE, ia)
            else:
                press(cv, 860, y, 140, t, 4.0, GOLD, ia)
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        tw = S.w(2, "worthless")
        g = smooth(prog(t, tw - 0.1, 0.5))
        c = mixc(PURPLE, GREY, g)
        banknote(cv, 960, 520, 760, c, a2, None, t=1.0, sym="D")
        digits_reveal(cv, "500,000,000,000", 960, 860, 88, WHITE, t, S.w(2, "five"), per=0.07, a=a2 * (1 - 0.5 * g),
                      hl_from=3, hl_c=PURPLE)
        text(cv, "dinars", 960, 930, 34, PURPLE, a2 * smooth(prog(t, S.w(2, "dinar"), 0.4)), "bold")
        if g > 0:
            crk = [(700, 380), (800, 470), (760, 540), (880, 600), (860, 680)]
            polyline(cv, crk, WHITE, 3, a2, t=ease_out(prog(t, tw, 0.3)))
            st = prog(t, tw + 0.1, 0.15)
            cv.save()
            cv.translate(1100, 520)
            cv.rotate(-12)
            k = lerp(2.0, 1.0, ease_out(st))
            cv.scale(k, k)
            rrect(cv, -230, -48, 460, 96, 12, RED, 4, a2 * st, True)
            text(cv, "WORTHLESS", 0, 22, 64, RED, a2 * st, "xbold")
            cv.restore()
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        rrect(cv, 260, 330, 980, 520, 24, WHITE, 2.5, a3, True, fill=WHITE, fill_a=0.03)
        text(cv, "SHOP PRICES (dinars)", 300, 390, 30, GREY, a3, "bold", align="left")
        cyc = int(max(0, t - c3) / 1.3)
        tchg = c3 + cyc * 1.3
        for i, (item, base) in enumerate((("BREAD", 1.8e6), ("MILK", 9.5e5), ("BUS", 4.0e5))):
            y = 500 + i * 120
            text(cv, item, 300, y + 22, 44, WHITE, a3, "bold", align="left")
            val = base * (1.9 ** cyc)
            split_flap(cv, 1180 - 13 * 0.72 * 60, y + 10, 60, f"{int(val):>12,}".replace(" ", " ")[-13:], t, tchg,
                       PINK, a3, seed=i, align="left")
        u = prog(t, S.w(3, "deutsche") - 0.3, 0.4)
        if u > 0:
            coin(cv, 1530, 560, 130 * back_out(u), GOLD, a3, True, "DM")
            text(cv, "the real price", 1530, 760, 32, GOLD, a3 * smooth(u), "bold")
            text(cv, "Deutsche Mark", 1530, 810, 28, GREY, a3 * smooth(u), "semibold")
    reveal(cv, t, S.w(4, "doubling") - 0.3, S.w(4, "thirty"), c5 - 0.05, "34", "HOURS", PURPLE, 3, "Dn", "dinar",
           1994)
    a5 = fade(t, c5 - 0.1, 0.5)
    if a5 > 0:
        x0, w = 600, 1000
        u = ease_out(prog(t, c5 + 0.1, 0.8))
        rect_fill(cv, x0, 470 - 22, w * u, 44, GREY, a5 * 0.25, r=10)
        rrect(cv, x0, 470 - 22, w * u, 44, 10, GREY, 2.5, a5, False)
        for k, d in enumerate(("SAT", "SUN")):
            text(cv, d, x0 + w * (0.25 + 0.5 * k), 430, 28, GREY, a5 * u, "bold")
        text(cv, "a weekend", x0 - 30, 482, 34, GREY, a5, "bold", align="right")
        text(cv, "48 h", x0 + w * u + 20, 482, 34, GREY, a5 * u, "bold", align="left")
        v = ease_out(prog(t, c5 + 0.8, 0.8))
        rect_fill(cv, x0, 640 - 22, w * 34 / 48 * v, 44, PURPLE, a5 * 0.4, r=10)
        rrect(cv, x0, 640 - 22, w * 34 / 48 * v, 44, 10, PURPLE, 3, a5, True)
        text(cv, "half-life", x0 - 30, 652, 34, PURPLE, a5, "bold", align="right")
        text(cv, "34 h", x0 + w * 34 / 48 * v + 20, 652, 34, PURPLE, a5 * v, "xbold", align="left")


# ------------------------------------------------------------------ #2 Zimbabwe
@scene("zim", trans="zoom",
       cam=lambda S: intro_cam(S) + [(S.w(2, "economists") - 0.2, 3.0, 960, 540, 1.0, 0),
                                     (S.c(3) - 0.3, 0.8, 960, 560, 1.0, 0),
                                     (S.w(5, "unbelievable"), 1.5, 960, 560, 1.12, 0)],
       events=lambda S: intro_events(S) + reveal_events(S.w(4, "doubled") - 0.3, S.w(4, "twenty")) +
       [(S.w(1, "collapsed"), "down", 1.0), (S.w(1, "shrank"), "down", 0.8), (S.w(1, "printed"), "slam", 0.8),
        (S.w(2, "two"), "pop", 1.0), (S.w(2, "economists"), "riser", 1.0), (S.w(2, "sextillion"), "boom", 1.0),
        (S.w(3, "hundred"), "ticks", 1.4), (S.w(5, "gave"), "stamp", 1.0), (S.w(5, "foreign"), "coins", 0.8),
        (S.w(5, "unbelievable"), "heart", 3.0), (S.w(5, "two", 1, end=True), "slam", 1.1)],
       accent=GREEN)
def sc_zim(cv, t, S):
    intro(cv, t, S, 2, GREEN, "Zimbabwe", 2008, -17.8, 31.0, "Harare")
    c1, c2, c3, c4, c5 = (S.c(i) for i in range(1, 6))
    a1 = fade(t, c1 - 0.1, 0.4, c2 + 0.1, 0.35)
    if a1 > 0:
        wl = smooth(prog(t, S.w(1, "collapsed") - 0.2, 1.2))
        for i in range(7):
            x = 300 + i * 110
            cv.save()
            cv.translate(x, 780)
            cv.rotate(wl * (25 + 8 * (i % 3)) * (1 if i % 2 else -1))
            wheat(cv, 0, -90, 150, mixc(GOLD, (120, 90, 50), wl), a1 * (1 - 0.5 * wl))
            cv.restore()
        line(cv, (240, 790), (1040, 790), (120, 90, 50), 3, a1)
        text(cv, "FARM OUTPUT", 640, 880, 34, GOLD, a1, "bold")
        sh = ease_io(prog(t, S.w(1, "shrank") - 0.2, 1.4))
        bar(cv, 1270, 790, 140, 400 * (1 - 0.45 * sh), GREEN, a1, 1.0, value=None)
        text(cv, "ECONOMY", 1270, 880, 34, GREEN, a1, "bold")
        if sh > 0.05:
            arrow(cv, (1400, 420), (1400, 420 + 200 * sh), RED, 5, a1, head=20)
        u = prog(t, S.w(1, "printed") - 0.2, 0.4)
        if u > 0:
            press(cv, 1640, 560, 220, t, 3.5, GOLD, a1 * smooth(u))
            note_burst(cv, t - S.w(1, "printed"), 1640, 440, n=30, seed=9, c=GREEN, a=a1, spread=380, up=600, g=900,
                       size=(40, 70))
    a2 = fade(t, c2 - 0.1, 0.4, c3 + 0.1, 0.35)
    if a2 > 0:
        te = S.w(2, "economists")
        K = lerp(55.0, 24.0, ease_io(prog(t, te, 3.0)))
        y0 = 900
        AX = 420
        cv.save()
        cv.clipRect(skia.Rect.MakeLTRB(0, 230, W, 1080))
        line(cv, (AX, y0), (AX, y0 - 24 * K - 40), GREY, 2.5, a2, False)
        for p in range(0, 25, 2):
            y = y0 - p * K
            line(cv, (AX - 12, y), (AX, y), GREY, 2, a2, False)
            text(cv, "10" + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)]
                                    for d in str(p)) + "%", AX - 28, y + 10, 26, GREY, a2, "semibold", align="right")
        h1 = math.log10(2.31e8) * K * ease_out(prog(t, S.w(2, "two") - 0.2, 1.0))
        rect_fill(cv, 500, y0 - h1, 150, h1, GREEN, a2 * 0.35)
        rrect(cv, 500, y0 - h1, 150, h1, 4, GREEN, 3, a2, True)
        if h1 > 5:
            text(cv, "231,000,000%", 670, y0 - h1 + 12, 34, GREEN, a2, "xbold", align="left", glow=0.4)
            text(cv, "official", 670, y0 - h1 + 50, 26, GREY, a2, "semibold", align="left")
        h2 = math.log10(8.97e22) * K * ease_io(prog(t, te, 3.0))
        if h2 > 2:
            rect_fill(cv, 960, y0 - h2, 150, h2, RED, a2 * 0.35)
            rrect(cv, 960, y0 - h2, 150, h2, 4, RED, 3, a2, True)
            text(cv, "estimated peak", 1130, y0 - h2 + 50, 26, GREY, a2, "semibold", align="left")
            text(cv, "89,700,000,000,000,000,000,000%", 1130, y0 - h2 + 12, 30, RED, a2, "xbold", align="left",
                 glow=0.4)
        cv.restore()
    a3 = fade(t, c3 - 0.1, 0.4, c4 + 0.1, 0.35)
    if a3 > 0:
        banknote(cv, 960, 500, 760, GREEN, a3, None, t=1.0, sym="Z$")
        text(cv, "ONE HUNDRED TRILLION DOLLARS", 960, 330, 30, GREEN, a3, "bold")
        th = S.w(3, "hundred")
        digits_reveal(cv, "$100,000,000,000,000", 960, 850, 84, WHITE, t, th, per=0.06, a=a3, hl_from=4, hl_c=GREEN)
        s = "$100,000,000,000,000"
        nz = sum(1 for i, ch in enumerate(s) if ch == "0" and t > th + i * 0.06 + 0.05)
        text(cv, f"zeros: {nz}", 960, 940, 36, GREEN if nz < 14 else RED, a3 * smooth(prog(t, th, 0.3)), "xbold")
    reveal(cv, t, S.w(4, "doubled") - 0.3, S.w(4, "twenty"), c5 - 0.05, "24.7", "HOURS", GREEN, 2, "Z$",
           "Zimbabwe dollar", 2008)
    a5 = fade(t, c5 - 0.1, 0.5)
    if a5 > 0:
        tu = S.w(5, "unbelievable")
        b = a5 * (1 - smooth(prog(t, tu - 0.3, 0.6)))
        if b > 0:
            g = smooth(prog(t, S.w(5, "gave"), 0.5))
            mini_note(cv, 640, 560, 380, 0, 1.0, mixc(GREEN, GREY, g), b, glow=True, label="Z$")
            st = prog(t, S.w(5, "gave") + 0.05, 0.15)
            if st > 0:
                cv.save()
                cv.translate(640, 560)
                cv.rotate(-12)
                k = lerp(2.0, 1.0, ease_out(st))
                cv.scale(k, k)
                rrect(cv, -210, -44, 420, 88, 12, RED, 4, b * st, True)
                text(cv, "ABANDONED", 0, 20, 56, RED, b * st, "xbold")
                cv.restore()
            for i, lab in enumerate(("US$", "R", "€")):
                u = prog(t, S.w(5, "foreign") - 0.1 + i * 0.15, 0.5)
                if u > 0:
                    coin(cv, lerp(2100, 1250 + i * 170, ease_out(u)), 560, 70, (GREEN, GOLD, BLUE)[i], b, True, lab)
        if t > tu - 0.3:
            ua = a5 * smooth(prog(t, tu - 0.3, 0.6))
            text(cv, "#2", 620, 680, 260, GREEN, ua, "xbold", glow=0.6)
            hb = 1 + 0.06 * math.exp(-((t * 1.2) % 1.0) * 8)
            cv.save()
            cv.translate(1320, 580)
            cv.scale(hb, hb)
            elem_card(cv, 0, 0, 300, 1, "", "", "", RED, ua, flip=1.0)
            cv.restore()
            glow_blob(cv, 1320, 580, 360, RED, 0.2 * ua * hb)
