"""Shots part A: hook, the wish, the swap, the power reversal (lines 0-50)."""
import math

import skia

from core import (W, H, C, P, INK, clamp, lerp, ease_out, ease_io, back_out, prog, win, mix, text, rrect, rect,
                  circle, ellipse, glow, line, path_poly, shader_paint, radial, linear)
from stage import (S, E, WT, WE, mk, kc, snap, follow, shake, stage, shot, ots_head, grade, DUR)
from sets import door, frame_pic
import ui
from rig import draw_head, STYLES, glove

SFX = []


def sfx(t, name, gain=1.0):
    SFX.append((t, name, gain))


# =============================================================== 1. HOOK
# -- 0: title question: both of you + two souls swapping
m0 = mk("mom", 640, 960, 1.15, 1, "point", "rage")
l0 = mk("lea", 1300, 960, 1.0, -1, "cover", "scared")
l0.at(S(0) + 2.6, "shock", "shock")
cam0 = kc((0, 960, 560, 1.25), (E(0), 960, 520, 1.55, -1.5))


@shot(0.0)
def _(c, t):
    def bg(c, t):
        glow(c, 500, 500, 700, "#c0284a", 0.35)
        glow(c, 1400, 500, 700, "#17a394", 0.35)

    def fg(c, t):
        k = clamp((t - 1.4) / 2.2)
        e = ease_io(k)
        for col, a0, b0 in (("#ff3b5c", (640, 420), (1300, 470)), ("#25e0c8", (1300, 470), (640, 420))):
            x = lerp(a0[0], b0[0], e)
            y = lerp(a0[1], b0[1], e) - math.sin(e * math.pi) * 260 * (1 if col == "#ff3b5c" else -0.6)
            ui.soul(c, x, y, 26, col, t, a=clamp((t - 1.0) / 0.4))

    def u(c, t):
        ui.kicker(c, t, 0.35, E(0) + 0.3, "WAS WÄRE, WENN …", 120, 54)
        ui.slam(c, t, WT(0, "Körper"), "KÖRPERTAUSCH", W / 2, 960, 120, "#ffffff", "#e0405a", -3)
    stage(c, t, "void", [m0, l0], cam0, before=bg, fg=fg, ui=u, vig=0.6)


sfx(0.05, "riser_long", 0.7)
sfx(WT(0, "Körper"), "boom", 0.9)
shake(WT(0, "Körper"), 14)

# -- 1: 06:58


@shot(S(1), "flash")
def _(c, t):
    k = clamp((t - S(1)) / (S(2) - S(1)))
    stage(c, t, "lea_room", [], kc((S(1), 1240, 650, 2.2), (S(2), 1240, 660, 2.6)), blur=12, grade_kind="night",
          grade_a=0.35)
    ui.alarm_clock(c, W / 2, H / 2, 1.5 + 0.15 * k, "06:58", t)


sfx(S(1), "tick_loop", 0.5)

# -- 2: in two minutes... (Lea awake on the bed, staring at the door)
l2 = mk("lea", 1600, 832, 1.0, -1, "sit", "worried").at(S(2) + 1.2, look=(-1, 0))


@shot(S(2))
def _(c, t):
    stage(c, t, "lea_room", [l2], kc((S(2), 960, 560, 1.05), (S(3), 1350, 560, 1.55)), grade_kind="night",
          grade_a=0.25,
          ui=lambda c, t: ui.kicker(c, t, WT(2, "zwei"), E(2), "IN 2 MINUTEN", 130, 50, "#ffffff", "#c0284a"))


# -- 3: you learned to count her steps (ECU)
l3 = mk("lea", 1600, 832, 1.0, -1, "sit", "worried").at(S(3), look=(-1, 0))


@shot(S(3))
def _(c, t):
    hx, hy = l3.head_world(S(3))
    stage(c, t, "lea_room", [l3], kc((S(3), hx, hy + 30, 2.6), (S(4), hx - 30, hy + 10, 3.0)), grade_kind="night",
          grade_a=0.25)


# -- 4: three slow steps = good mood
m4 = mk("mom", 960, 760, 0.62, 1, "stand", "smile")
m4.walk(S(4), S(5), 960, 900)


@shot(S(4), "whip")
def _(c, t):
    def u(c, t):
        ui.footprints(c, t, [(WT(4, "Drei"), False), (WT(4, "Drei") + 0.45, False), (WT(4, "Drei") + 0.9, False)],
                      640, 880, 120, 1.0)
        ui.kicker(c, t, WT(4, "gute"), S(5), "GUTE LAUNE  🙂".replace("  🙂", ""), 980, 56, "#1b1736", "#ffd23f")
    stage(c, t, "hallway", [m4], kc((S(4), 960, 560, 1.0), (S(5), 960, 600, 1.12)), ui=u)


for k in range(3):
    sfx(WT(4, "Drei") + k * 0.45, "step_soft", 0.8)

# -- 5: five fast steps = hide
m5 = mk("mom", 960, 720, 0.55, 1, "fists", "angry")
m5.walk(S(5), S(6), 960, 1000)


@shot(S(5), "flash")
def _(c, t):
    def u(c, t):
        st = WT(5, "Fünf")
        ui.footprints(c, t, [(st + k * 0.22, True) for k in range(5)], 560, 880, 100, 0.95, "#ffb3b3")
        ui.kicker(c, t, WT(5, "Versteck"), S(6), "VERSTECK DICH!", 980, 60, "#ffffff", "#d7263d")
    stage(c, t, "hallway", [m5], kc((S(5), 960, 560, 1.05, -2), (S(6), 960, 640, 1.3, 2)), ui=u, grade_kind="red",
          grade_a=0.45)


for k in range(5):
    sfx(WT(5, "Fünf") + k * 0.22, "step_hard", 0.9)

# -- 6: one, two, three, four (door close, Lea in the foreground)
l6 = mk("lea", 1500, 980, 1.25, -1, "cover", "scared")
l6.extra["back"] = False
nums6 = [WT(6, w) for w in ("Eins", "Zwei", "Drei", "Vier")]


@shot(S(6))
def _(c, t):
    def bef(c, t):
        door(c, -160, 250, 240, 510, open_=0.0)
        # door rattles on each step
        for n in nums6:
            if n <= t < n + 0.25:
                pass

    def u(c, t):
        ots_head(c, 1560, 760, 300, "lea", 7, t)
        cur = None
        for i, n in enumerate(nums6):
            if t >= n:
                cur = (i, n)
        if cur:
            ui.slam(c, t, cur[1], str(cur[0] + 1), 960, 600, 300, "#ffffff", None, 0)
    cam = kc((S(6), 300, 520, 1.5), (S(7), 200, 520, 1.85))
    stage(c, t, "lea_room", [l6], cam, before=bef, ui=u, grade_kind="night", grade_a=0.3)


for i, n in enumerate(nums6):
    sfx(n, "step_hard", 0.9 + i * 0.1)
    sfx(n, "heartbeat", 0.6 + i * 0.1)
    shake(n, 4 + i * 2)

# -- 7: FÜNF (ECU eyes)
l7 = mk("lea", 960, 900, 1.0, 1, "cover", "scared")
l7.extra["front_face"] = True


@shot(S(7), "flash")
def _(c, t):
    hx, hy = l7.head_world(S(7))
    stage(c, t, "lea_room", [l7], kc((S(7), hx, hy + 20, 3.4), (S(8), hx, hy + 20, 4.2)), grade_kind="red",
          grade_a=0.6, ui=lambda c, t: ui.slam(c, t, S(7), "5", 1600, 300, 300, "#ff3b4e", None, 8))


sfx(S(7), "step_hard", 1.2)
sfx(S(7), "boom", 0.6)
shake(S(7), 16)

# -- 8: LEA! Was ist DAS?  (door bursts open, low angle)
m8 = mk("mom", 120, 900, 1.2, 1, "holdup", "rage")
m8.hold_item = None


@shot(S(8))
def _(c, t):
    k = ease_out(prog(t, S(8), 0.18))

    def bef(c, t):
        door(c, -160, 250, 240, 510, open_=k)

    def fg(c, t):
        sk = m8.skeleton(t)
        hx, hy = m8.pos_raw(t)
        ui.math_test(c, hx + 200, hy - 560, 0.42, 8, t)

    def u(c, t):
        ui.speech(c, t, S(8) + 0.1, E(8) + 0.2, "MAMA", "LEA! Was ist DAS?", 1300, 330, (-1, 1))
    stage(c, t, "lea_room", [m8], kc((S(8), 420, 470, 1.35, -6), (S(9), 400, 500, 1.5, -4)), before=bef, fg=fg,
          ui=u)


sfx(S(8), "door_slam", 1.0)
shake(S(8), 26)

# -- 9: she holds up your math test: a FIVE


@shot(S(9))
def _(c, t):
    k = clamp((t - S(9)) / (S(10) - S(9)))

    def u(c, t):
        sc = 1.25 + 0.1 * k
        if t >= WT(9, "Fünf"):
            sc *= lerp(1, 1.35, ease_out(prog(t, WT(9, "Fünf"), 0.15)))
        c.save()
        c.translate(W / 2 + 80 * (sc - 1.25), H / 2 + 20 + 60 * (sc - 1.25))
        ui.math_test(c, 0, 0, sc, -4, t)
        c.restore()
    stage(c, t, "lea_room", [mk("mom", 900, 1000, 1.6, 1, "holdup", "angry")], kc((S(9), 960, 440, 1.2)), blur=14,
          ui=u)


sfx(WT(9, "Fünf"), "sting", 0.9)
shake(WT(9, "Fünf"), 8)

# -- 10: "Eine Fünf?! ..."  medium on mom, OTS from Lea
m10 = mk("mom", 760, 920, 1.2, 1, "shout", "shout")


@shot(S(10))
def _(c, t):
    def fg(c, t):
        pass

    def u(c, t):
        ots_head(c, 1560, 780, 260, "lea", 7, t)
        ui.speech(c, t, S(10) + 0.05, E(10) + 0.2, "MAMA", "Eine Fünf?! Weißt du eigentlich, wie peinlich das ist?",
                  1180, 300, (-1, 1))
    stage(c, t, "lea_room", [m10], kc((S(10), 820, 460, 1.55, 3), (S(11), 800, 430, 1.75, 1)), ui=u)


# -- 11: she rips the paper, slowly
@shot(S(11))
def _(c, t):
    r0 = WT(11, "zerreißt")
    rip = ease_io(clamp((t - r0) / 3.2))

    def u(c, t):
        ui.math_test(c, W / 2, H / 2 + 40, 1.35, -3, t, rip=rip)
    stage(c, t, "lea_room", [mk("mom", 960, 1100, 1.8, 1, "hold", "angry")], kc((S(11), 960, 420, 1.3),
                                                                              (S(12), 960, 440, 1.45)), blur=14,
          ui=u, grade_kind="red", grade_a=0.25)


sfx(WT(11, "zerreißt"), "paper_rip", 1.0)

# -- 12: "Du bist genau wie dein Vater. Nutzlos."  ECU mom low angle
m12 = mk("mom", 960, 980, 1.0, 1, "point", "rage")
m12.extra["front_face"] = True


@shot(S(12))
def _(c, t):
    hx, hy = m12.head_world(S(12))

    def u(c, t):
        ui.speech(c, t, S(12) + 0.05, E(12) + 0.3, "MAMA", "Du bist genau wie dein Vater. Nutzlos.", 500, 330,
                  (1, 1), maxw=480)
        ui.slam(c, t, WT(12, "Nutzlos"), "NUTZLOS.", 1350, 930, 130, "#ff3b4e", None, -6)
    stage(c, t, "lea_room", [m12], kc((S(12), hx, hy + 40, 2.5, -8), (E(12), hx, hy + 30, 2.9, -5)), ui=u,
          grade_kind="red", grade_a=0.35)


shake(WT(12, "Nutzlos"), 20)
sfx(WT(12, "Nutzlos"), "boom", 0.8)

# -- 13: the word doesn't hurt anymore (Lea close, echoes)
l13 = mk("lea", 1600, 832, 1.0, -1, "sit_slump", "tired")


@shot(S(13))
def _(c, t):
    hx, hy = l13.head_world(S(13))

    def bg(c, t):
        pass

    def u(c, t):
        for i in range(7):
            ts = S(13) + 0.3 + i * 0.55
            a = clamp((t - ts) / 0.3) * 0.22
            text(c, "nutzlos", 200 + (i * 263) % 1500, 150 + (i * 137) % 800, 60 + (i % 3) * 20, "#ffffff",
                 "Inter-Black", "center", a)
    stage(c, t, "lea_room", [l13], kc((S(13), hx, hy + 40, 2.4), (S(14), hx - 120, hy + 120, 1.6)), ui=u,
          grade_kind="cold", grade_a=0.6)


# -- 14: "Handy. Sofort."
m14 = mk("mom", 700, 920, 1.2, 1, "handsout", "angry")


@shot(S(14))
def _(c, t):
    def u(c, t):
        ots_head(c, 1540, 790, 250, "lea", 7, t)
        ui.speech(c, t, S(14), E(14) + 0.2, "MAMA", "Handy. Sofort.", 1150, 360, (-1, 1))
    stage(c, t, "lea_room", [m14], kc((S(14), 760, 470, 1.6), (S(15), 760, 450, 1.8)), ui=u)


# -- 15: you give it to her. She throws it against the wall.
m15 = mk("mom", 760, 900, 1.0, 1, "handsout", "angry")
m15.at(WT(15, "wirft") - 0.25, "stand", dur=0.15).at(WT(15, "wirft"), "throw", "rage", dur=0.12)
l15 = mk("lea", 1180, 900, 0.95, -1, "hold", "scared")
l15.at(WT(15, "wirft"), "flinch", "scared", dur=0.15)


@shot(S(15))
def _(c, t):
    tw = WT(15, "wirft")

    def fg(c, t):
        if t < tw:
            k = clamp((t - S(15)) / 0.8)
            x = lerp(1120, 860, ease_io(k))
            ui.phone(c, x, 640, 0.16, -10, ui.scr_lock, t)
        else:
            k = clamp((t - tw) / 0.35)
            x = lerp(900, 1660, k)
            y = lerp(560, 430, k) - math.sin(k * math.pi) * 120
            if k < 1:
                ui.phone(c, x, y, 0.16, k * 720, ui.scr_lock, t)
            else:
                kk = clamp((t - tw - 0.35) / 0.5)
                ui.phone(c, 1660 - 60 * kk, 430 + 470 * ease_io(kk) ** 1.4, 0.16, 720 + 200 * kk, ui.scr_lock, t,
                         cracked=True)
                if t - tw - 0.35 < 0.25:
                    glow(c, 1680, 430, 160, "#ffffff", 0.8 * (1 - (t - tw - 0.35) / 0.25))
    stage(c, t, "lea_room", [m15, l15], kc((S(15), 980, 600, 1.25), (tw, 1000, 600, 1.3), (E(15), 1200, 560, 1.35)),
          fg=fg)


sfx(WT(15, "wirft"), "whoosh", 0.8)
sfx(WT(15, "wirft") + 0.35, "glass_crack", 1.0)
shake(WT(15, "wirft") + 0.35, 22)

# -- 16: lock screen with a crack right through you and Emma


@shot(S(16))
def _(c, t):
    k = clamp((t - S(16)) / (S(17) - S(16)))

    def u(c, t):
        ui.phone(c, W / 2, H / 2 + 30, 1.45 + 0.12 * k, 8 - 4 * k, ui.scr_lock, t, cracked=True)
    stage(c, t, "lea_room", [], kc((S(16), 1600, 950, 2.4)), blur=16, ui=u, grade_kind="cold", grade_a=0.3)


# -- 17: no breakfast. You know why.
m17 = mk("mom", 200, 900, 1.15, 1, "cross", "angry")


@shot(S(17))
def _(c, t):
    def bef(c, t):
        door(c, -160, 250, 240, 510, open_=1.0)

    def u(c, t):
        ui.speech(c, t, S(17), E(17) + 0.3, "MAMA", "Und kein Frühstück. Du weißt, warum.", 1150, 330, (-1, 1))
    stage(c, t, "lea_room", [m17], kc((S(17), 330, 480, 1.55), (S(18), 300, 470, 1.65)), before=bef, ui=u)


# -- 18: you don't know why. You never do. (alone, pull out)
l18 = mk("lea", 1600, 832, 1.0, -1, "sit_slump", "sad")


@shot(S(18), "dip")
def _(c, t):
    stage(c, t, "lea_room", [l18], kc((S(18), 1500, 520, 2.0), (S(19), 1100, 540, 1.1)), grade_kind="cold",
          grade_a=0.5, vig=0.75)


sfx(S(18), "door_slam", 0.5)

# =============================================================== 2. THE WISH
# -- 19: old photo in the hallway (push in)
l19 = mk("lea", 620, 1040, 1.2, -1, "stand", "sad").at(S(19), look=(-1, -0.6))
l19.extra["back"] = False


@shot(S(19), "dip")
def _(c, t):
    stage(c, t, "hallway", [l19], kc((S(19), 760, 560, 1.15), (S(19) + 2.5, 400, 470, 2.2),
                                    (S(20), 335, 440, 3.6)), dof=False)


# -- 20: where did that woman go? (Lea close, photo reflection)
l20 = mk("lea", 960, 920, 1.0, -1, "stand", "sad").at(S(20) + 1.5, look=(-1, -0.4))


@shot(S(20))
def _(c, t):
    hx, hy = l20.head_world(S(20))
    stage(c, t, "hallway", [l20], kc((S(20), hx, hy + 60, 2.2), (S(21), hx + 40, hy + 40, 2.5)), grade_kind="warm",
          grade_a=0.5)


# -- 21: that night you lie awake
l21 = mk("lea", 1700, 700, 0.9, 1, "stand", "tired")
l21.lie = -90
l21.extra["no_shadow"] = True


def blanket(c, t, col="#25b8a8", x0=1430, x1=1880, y=690):
    p = skia.Path()
    p.moveTo(x0, y)
    p.quadTo((x0 + x1) / 2, y - 40 - 4 * math.sin(t * 2.0), x1, y - 10)
    p.lineTo(x1 + 10, y + 120)
    p.lineTo(x0 - 10, y + 120)
    p.close()
    c.drawPath(p, shader_paint(linear(x0, y - 40, x0, y + 120, [mix(col, "#ffffff", 0.15), col])))
    c.drawPath(p, P(INK, 5))


@shot(S(21), "dip")
def _(c, t):
    stage(c, t, "lea_room_n", [l21], kc((S(21), 1300, 600, 1.2), (S(22), 1450, 620, 1.8)),
          fg=lambda c, t: blanket(c, t), grade_kind="night", grade_a=1.0)


# -- 22: whisper: I wish she knew how it feels
l22 = mk("lea", 1700, 700, 0.9, 1, "stand", "cry")
l22.lie = -90
l22.extra["no_shadow"] = True


@shot(S(22))
def _(c, t):
    hx, hy = l22.head_world(S(22))

    def u(c, t):
        ui.speech(c, t, S(22), E(22) + 0.3, "DU", "Ich wünschte, sie wüsste nur ein einziges Mal, wie sich das anfühlt.",
                  1250, 300, (1, 1), maxw=560, size=36)
    stage(c, t, "lea_room_n", [l22], kc((S(22), hx + 60, hy, 2.6), (S(23), hx + 40, hy, 3.0)),
          fg=lambda c, t: blanket(c, t), ui=u, grade_kind="night", grade_a=0.9)


# -- 23: one room over: mom on her bed with bills
m23 = mk("mom", 760, 840, 1.0, 1, "sit_hold", "tired")


def bills_hold(c, t, a):
    sk = a.skeleton(t)
    x = a.pos_raw(t)[0] + (sk["hdA"][0] + sk["hdB"][0]) / 2 * a.s
    y = a.pos_raw(t)[1] + (sk["hdA"][1] + sk["hdB"][1]) / 2 * a.s
    for k in range(3):
        rrect(c, x - 80 + k * 18, y - 60 - k * 10, 150, 110, 4, "#fffdf6" if k != 1 else "#ffe3e3", stroke=INK, sw=3)
    text(c, "MAHNUNG", x + 10, y, 22, "#d7263d", "Inter-Black")


@shot(S(23), "whip")
def _(c, t):
    stage(c, t, "mom_room", [m23], kc((S(23), 1300, 540, 1.2), (WT(23, "Bett"), 800, 560, 1.5),
                                     (S(24), 760, 520, 1.8)),
          fg=lambda c, t: bills_hold(c, t, m23), grade_kind="night", grade_a=0.55)


# -- 24: "Ich wünschte, ich wäre wieder vierzehn..."
m24 = mk("mom", 760, 840, 1.0, 1, "sit_slump", "sad")


@shot(S(24))
def _(c, t):
    hx, hy = m24.head_world(S(24))

    def u(c, t):
        ui.speech(c, t, S(24), E(24) + 0.3, "MAMA", "Ich wünschte, ich wäre wieder vierzehn. Ohne all das hier.", 1350,
                  330, (-1, 1), maxw=520)
    stage(c, t, "mom_room", [m24], kc((S(24), hx, hy + 50, 2.4), (S(25), hx, hy + 30, 2.8)), ui=u, grade_kind="night",
          grade_a=0.55)


# -- 25: at 3:33 the lights flicker
@shot(S(25), "dip")
def _(c, t):
    fl = 1.0 if (t > WT(25, "flackert") and int(t * 12) % 3 == 0) else 0.0
    stage(c, t, "lea_room_n", [], kc((S(25), 1240, 660, 2.4)), blur=14, grade_kind="night", grade_a=1.0)
    ui.alarm_clock(c, W / 2, H / 2, 1.6, "03:33", t)
    grade(c, "dark", fl * 0.8)


sfx(S(25), "hum", 0.6)
sfx(WT(25, "flackert"), "flicker", 0.8)

# -- 26: once. twice. (hallway night, souls rising)
@shot(S(26))
def _(c, t):
    w1, w2 = WT(26, "Einmal"), WT(26, "Zweimal")
    fl = 0.0
    for w in (w1, w2):
        if w <= t < w + 0.25:
            fl = 0.85

    def fg(c, t):
        k = clamp((t - S(26)) / (E(27) - S(26)))
        ui.soul(c, 300 + 200 * k, 600 - 200 * k, 24, "#25e0c8", t, clamp(k * 3))
        ui.soul(c, 1620 - 200 * k, 600 - 200 * k, 24, "#ff3b5c", t, clamp(k * 3))
    stage(c, t, "hallway", [], kc((S(26), 960, 520, 1.1), (S(27), 960, 480, 1.25)), fg=fg, grade_kind="night",
          grade_a=1.0)
    grade(c, "dark", fl)


sfx(WT(26, "Einmal"), "flicker", 0.9)
sfx(WT(26, "Zweimal"), "flicker", 1.0)

# -- 27: then everything goes black (souls swap!)


@shot(S(27))
def _(c, t):
    def fg(c, t):
        k = ease_io(clamp((t - S(27)) / 1.1))
        x1, y1 = lerp(500, 1420, k), 400 - math.sin(k * math.pi) * 200
        x2, y2 = lerp(1420, 500, k), 400 + math.sin(k * math.pi) * 120
        ui.soul(c, x1, y1, 26, "#25e0c8", t)
        ui.soul(c, x2, y2, 26, "#ff3b5c", t)
        if 0.45 < k < 0.6:
            glow(c, 960, 400, 700, "#ffffff", 0.9)
    stage(c, t, "hallway", [], kc((S(27), 960, 480, 1.25), (E(27), 960, 440, 1.6)), fg=fg, grade_kind="night")
    grade(c, "dark", clamp((t - E(27) + 0.1) / 0.3))


sfx(S(27), "swoosh_magic", 1.0)
sfx(S(27) + 0.6, "boom", 0.8)

# =============================================================== 3. THE SWAP
# -- 28: next morning you wake up (in mom's bed)
mm28 = mk("mom_l", 1060, 690, 0.95, 1, "stand", "sleep")
mm28.lie = -90
mm28.at(WT(28, "wachst"), expr="tired").at(WT(28, "stimmt"), expr="confused")
mm28.extra["no_shadow"] = True


@shot(S(28), "dip")
def _(c, t):
    hx, hy = mm28.head_world(S(28))
    stage(c, t, "mom_room_d", [mm28], kc((S(28), hx + 80, hy, 2.6), (S(29), hx + 120, hy - 20, 2.2)),
          fg=lambda c, t: blanket(c, t, "#8a1f3a", 660, 1150, 700), grade_kind="warm", grade_a=0.6)


sfx(S(28), "birds", 0.6)

# -- 29: your bed is too big. Smells like mom's perfume.
mm29 = mk("mom_l", 820, 840, 1.0, 1, "sit", "confused")
mm29.at(WT(29, "Decke"), "think", "worried", dur=0.3)


@shot(S(29))
def _(c, t):
    def u(c, t):
        if t >= WT(29, "Parfüm"):
            for i in range(6):
                k = ((t - WT(29, "Parfüm")) * 0.6 + i / 6) % 1
                glow(c, 760 + 80 * math.sin(i * 2 + t * 2), 520 - 260 * k, 30, "#ff9fd0", 0.5 * (1 - k))
            ui.kicker(c, t, WT(29, "Parfüm"), S(30), "MAMAS PARFÜM?!", 150, 50, "#ffffff", "#c0284a")
    stage(c, t, "mom_room_d", [mm29], kc((S(29), 760, 560, 1.0), (S(30), 800, 540, 1.3)), ui=u, grade_kind="warm",
          grade_a=0.5)


# -- 30: you reach for your ponytail... it's a BUN
mm30 = mk("mom_l", 960, 900, 1.0, -1, "stand", "confused")
mm30.at(WT(30, "greifst"), "hairgrab", dur=0.3).at(WT(30, "Dutt"), expr="shock")


@shot(S(30))
def _(c, t):
    hx, hy = mm30.head_world(S(30))
    base = kc((S(30), hx, hy + 120, 1.9), (WT(30, "Dutt"), hx, hy + 40, 2.3))

    def u(c, t):
        ui.slam(c, t, WT(30, "Dutt"), "DUTT?!", 1450, 300, 130, "#ffffff", "#5e1a2b", 6)
    stage(c, t, "mom_room_d", [mm30], snap(base, WT(30, "Dutt"), 1.3, y=hy - 60), ui=u, grade_kind="warm", grade_a=0.4)


sfx(WT(30, "Dutt"), "sting", 0.9)
shake(WT(30, "Dutt"), 10)

# -- 31: and your fingernails? red. long. pointy.


@shot(S(31))
def _(c, t):
    words = [WT(31, "Rot"), WT(31, "Lang"), WT(31, "Spitz")]

    def u(c, t):
        k = 1.0
        for w in words:
            if t >= w:
                k += 0.18 * ease_out(prog(t, w, 0.15))
        c.save()
        c.translate(W / 2, H / 2 + 80)
        c.scale(2.6 * k, 2.6 * k)
        c.rotate(-8)
        ellipse(c, 0, 0, 110, 95, "#ffffff", stroke=INK, sw=6)
        for i in range(4):
            fx = -70 + i * 46
            rrect(c, fx - 20, -190 - (i % 2) * 20, 40, 150, 20, "#ffffff", stroke=INK, sw=6)
            nl = 34 + 24 * clamp((t - words[1]) / 0.3)
            p = path_poly([(fx - 16, -170 - (i % 2) * 20), (fx + 16, -170 - (i % 2) * 20),
                           (fx, -170 - (i % 2) * 20 - nl * (1.6 if t >= words[2] else 1.0))])
            c.drawPath(p, P("#d0213d"))
            c.drawPath(p, P(INK, 4))
        ellipse(c, -120, -10, 40, 60, "#ffffff", stroke=INK, sw=6)
        c.restore()
        labels = ["ROT.", "LANG.", "SPITZ."]
        for i, w in enumerate(words):
            ui.slam(c, t, w, labels[i], 1500, 250 + i * 150, 90, "#ffffff", "#d0213d", -4 + i * 3)
    stage(c, t, "mom_room_d", [], kc((S(31), 900, 500, 1.6)), blur=16, ui=u, grade_kind="warm", grade_a=0.4)


for w in ("Rot", "Lang", "Spitz"):
    sfx(WT(31, w), "pop", 0.9)

# -- 32: you run to the bathroom
mm32 = mk("mom_l", -100, 1000, 1.05, 1, "stand", "scared")
mm32.walk(S(32), S(32) + 1.6, 900)
mm32.at(S(32) + 1.6, look=(0, -0.5))


@shot(S(32), "whip")
def _(c, t):
    stage(c, t, "bathroom", [mm32], kc((S(32), 500, 560, 1.15), (S(33), 900, 520, 1.3)))


sfx(S(32), "run_steps", 0.8)

# -- 33: your mother looks back (the reflection)
refl = mk("mom", 960, 1150, 1.25, 1, "stand", "shock", talk=False)
refl.extra["front_face"] = True


@shot(S(33))
def _(c, t):
    def bg(c, t):
        c.save()
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(590, 150, 740, 580), 26, 26), doAntiAlias=True)
        rect(c, 590, 150, 740, 580, "#bfe0ec")
        from rig import draw_actor
        draw_actor(c, refl, t)
        p = skia.Path()
        p.moveTo(700, 150)
        p.lineTo(820, 150)
        p.lineTo(640, 730)
        p.lineTo(590, 730)
        c.drawPath(p, P("#ffffff", a=0.25))
        c.restore()
    stage(c, t, "bathroom", [], kc((S(33), 960, 460, 1.4), (S(34), 960, 400, 2.0)), bg_extra=bg, dof=False)


sfx(S(33), "sting_low", 1.0)

# -- 34: "Was zum...?!"  (voice = mom's)
mm34 = mk("mom_l", 960, 1000, 1.0, 1, "shock", "shock")
mm34.extra["front_face"] = True


@shot(S(34))
def _(c, t):
    hx, hy = mm34.head_world(S(34))

    def u(c, t):
        ui.speech(c, t, S(34), E(34) + 0.4, "DU (IN MAMAS KÖRPER)", "Was zum …?!", 1400, 330, (-1, 1))
    stage(c, t, "bathroom", [mm34], kc((S(34), hx, hy + 60, 2.3), (S(35), hx, hy + 50, 2.5)), ui=u)


shake(S(34), 12)

# -- 35: her voice. out of your mouth.
mm35 = mk("mom_l", 960, 1000, 1.0, 1, "facetouch", "shock")
mm35.extra["front_face"] = True


@shot(S(35))
def _(c, t):
    hx, hy = mm35.head_world(S(35))
    base = kc((S(35), hx, hy + 80, 2.0), (S(36), hx, hy + 60, 2.2))
    stage(c, t, "bathroom", [mm35], snap(base, WT(35, "Mund"), 1.4, y=hy + 60),
          ui=lambda c, t: ui.kicker(c, t, WT(35, "Stimme"), S(36), "IHRE STIMME", 150, 50, "#ffffff", "#c0284a"))


sfx(WT(35, "Mund"), "sting", 0.8)

# -- 36: a scream from your room. with YOUR voice.
mm36 = mk("mom_l", 1300, 1040, 1.15, -1, "stand", "scared").at(WT(36, "Schrei"), "shock", "shock", dur=0.15)


@shot(S(36), "whip")
def _(c, t):
    def u(c, t):
        if t >= WT(36, "Schrei"):
            for i in range(3):
                a = clamp((t - WT(36, "Schrei") - i * 0.12) / 0.2)
                text(c, "AAAAH!", 960 + 6 * math.sin(t * 50 + i), 380 + i * 6, 110 - i * 20, "#25b8a8", "Inter-Black",
                     "center", a * (1 - i * 0.3), stroke=INK, sw=10)
    stage(c, t, "hallway", [mm36], kc((S(36), 1100, 560, 1.2), (S(37), 1000, 520, 1.35)), ui=u)


sfx(WT(36, "Schrei"), "scream_l", 1.0)
shake(WT(36, "Schrei"), 10)

# -- 37: you rip the door open. on your bed sits... you.
lm37 = mk("lea_m", 1600, 832, 1.0, -1, "sit", "shock")


@shot(S(37))
def _(c, t):
    def bef(c, t):
        door(c, -160, 250, 240, 510, open_=1.0)

    def u(c, t):
        ots_head(c, 330, 800, 300, "mom", 8, t)
    base = kc((S(37), 1100, 560, 1.15), (WT(37, "sitzt"), 1450, 500, 1.6))
    stage(c, t, "lea_room", [lm37], snap(base, WT(37, "du", 2) if WT(37, "du", 2) > S(37) else E(37) - 0.4, 1.45,
                                         x=1600, y=430), before=bef, ui=u)


sfx(S(37), "door_slam", 0.9)
sfx(E(37) - 0.4, "sting", 0.9)

# -- 38: "Was hast du mit mir gemacht?!"
lm38 = mk("lea_m", 1150, 950, 1.05, -1, "point", "rage")


@shot(S(38))
def _(c, t):
    hx, hy = lm38.head_world(S(38))

    def u(c, t):
        ui.speech(c, t, S(38), E(38) + 0.3, "MAMA (IN DEINEM KÖRPER)", "Was hast du mit mir gemacht?!", 640, 330,
                  (1, 1))
    stage(c, t, "lea_room", [lm38], kc((S(38), hx - 100, hy + 80, 1.9, 4), (S(39), hx - 100, hy + 60, 2.1, 2)), ui=u,
          grade_kind="red", grade_a=0.3)


shake(S(38), 10)

# -- 39: you both scream. for quite a while.
mm39 = mk("mom_l", 700, 940, 1.05, 1, "shock", "shout")
lm39 = mk("lea_m", 1260, 940, 0.95, -1, "shock", "shout")
mm39.tremble(S(39), E(39), 3)
lm39.tremble(S(39), E(39), 3)


@shot(S(39))
def _(c, t):
    def u(c, t):
        a = 1.0
        text(c, "AAAAAAAH!", 960 + 5 * math.sin(t * 60), 200, 120, "#ffffff", "Inter-Black", "center", a,
             stroke=INK, sw=12)
        if t >= WT(39, "Ziemlich"):
            secs = int((t - WT(39, "Ziemlich")) * 23) + 1
            ui.kicker(c, t, WT(39, "Ziemlich"), S(40), f"⏱ 00:{min(59, secs):02d}".replace("⏱ ", ""), 960, 60,
                      "#ffffff", "#1b1736")
    stage(c, t, "lea_room", [mm39, lm39], kc((S(39), 960, 560, 1.25), (S(40), 960, 540, 1.4)), ui=u)


sfx(S(39), "scream_both", 1.0)

# -- 40: DAY ONE


@shot(S(40), "flash")
def _(c, t):
    def bg(c, t):
        glow(c, 960, 540, 900, "#17a394", 0.4)
        glow(c, 960, 540, 500, "#c0284a", 0.3)
    stage(c, t, "void", [], kc((S(40), 960, 540, 1.0), (S(41), 960, 540, 1.12)), bg_extra=bg)
    ui.slam(c, t, S(40) + 0.02, "TAG 1", W / 2, H / 2 + 50, 220, "#ffffff", None, -3)


sfx(S(40), "boom", 1.0)

# =============================================================== 4. POWER REVERSAL
# -- 41: "Give me my body back, young lady!"
lm41 = mk("lea_m", 1150, 960, 0.92, -1, "hips", "angry")


@shot(S(41))
def _(c, t):
    hx, hy = lm41.head_world(S(41))

    def u(c, t):
        ots_head(c, 330, 800, 300, "mom", 8, t)
        ui.speech(c, t, S(41), E(41) + 0.3, "MAMA (IN DEINEM KÖRPER)", "Gib mir sofort meinen Körper zurück, junge Dame!",
                  1300, 300, (-1, 1), maxw=560)
    stage(c, t, "lea_room", [lm41], kc((S(41), hx - 150, hy + 140, 1.6, -3), (S(42), hx - 150, hy + 120, 1.75, -2)),
          ui=u)


# -- 42: hands on hips... with your skinny arms it's cute
lm42 = mk("lea_m", 1150, 960, 0.92, -1, "hips", "angry")


@shot(S(42))
def _(c, t):
    hx, hy = lm42.head_world(S(42))

    def u(c, t):
        if t >= WT(42, "süß"):
            for i in range(5):
                k = ((t - WT(42, "süß")) * 0.8 + i / 5) % 1
                x = 900 + i * 90
                y = 600 - 300 * k
                text(c, "♥", x, y, 70, "#ff6f96", "Inter-Black", "center", 1 - k)
            ui.kicker(c, t, WT(42, "süß"), S(43), "SÜSS.", 160, 60, "#ffffff", "#ff6f96")
    stage(c, t, "lea_room", [lm42], kc((S(42), hx, hy + 200, 1.5), (S(43), hx, hy + 180, 1.65)), ui=u)


sfx(WT(42, "süß"), "aww", 0.6)

# -- 43: and then you realise something (smug face push-in)
mm43 = mk("mom_l", 960, 960, 1.0, 1, "stand", "neutral").at(S(43) + 0.8, expr="smug")
mm43.extra["front_face"] = True


@shot(S(43))
def _(c, t):
    hx, hy = mm43.head_world(S(43))
    stage(c, t, "lea_room", [mm43], kc((S(43), hx, hy + 120, 1.7), (S(44), hx, hy + 40, 2.9)))


sfx(S(43) + 0.8, "smug_sting", 0.9)

# -- 44: you are a whole head taller now
mm44 = mk("mom_l", 820, 960, 1.0, 1, "cross", "smug")
lm44 = mk("lea_m", 1180, 960, 0.92, -1, "hips", "angry").at(WT(44, "größer"), "shock", "shock", dur=0.2)


@shot(S(44))
def _(c, t):
    def fg(c, t):
        k = ease_out(prog(t, WT(44, "Kopf"), 0.4))
        if k > 0:
            hm = mm44.head_world(t)[1] - 80
            hl = lm44.head_world(t)[1] - 82 * 0.92
            line(c, 700, hm, 1340, hm, "#ffd23f", 6, k)
            line(c, 1060, hl, 1340, hl, "#ffd23f", 6, k)
            line(c, 1320, hm, 1320, hl, "#ffd23f", 8, k)
            text(c, "+1 KOPF", 1450, (hm + hl) / 2 + 20, 60, "#ffd23f", "Inter-Black", "center", k, stroke=INK, sw=10)
    stage(c, t, "lea_room", [mm44, lm44], kc((S(44), 1000, 560, 1.3), (S(45), 1020, 540, 1.38)), fg=fg)


sfx(WT(44, "Kopf"), "pop", 0.8)

# -- 45: "Young lady? You re-sit a math test in 20 minutes. Go. Get dressed."
mm45 = mk("mom_l", 820, 960, 1.0, 1, "cross", "smug").at(WT(45, "Los"), "point", "smug", dur=0.2)


@shot(S(45))
def _(c, t):
    hx, hy = mm45.head_world(S(45))

    def u(c, t):
        ui.speech(c, t, S(45), E(45) + 0.3, "DU (IN MAMAS KÖRPER)",
                  "Junge Dame? Du schreibst in zwanzig Minuten eine Mathearbeit nach. Los. Anziehen.", 1300, 330, (-1, 1),
                  maxw=560, size=36)
        if t >= WT(45, "zwanzig"):
            left = max(0, 20 * 60 - int((t - WT(45, "zwanzig")) * 60))
            ui.kicker(c, t, WT(45, "zwanzig"), E(45) + 0.3, f"{left // 60:02d}:{left % 60:02d}", 980, 64, "#ffffff",
                      "#d7263d")
    stage(c, t, "lea_room", [mm45], kc((S(45), hx + 120, hy + 150, 1.55), (S(46), hx + 140, hy + 130, 1.7)), ui=u)


# -- 46: "I'm not going to school!"
lm46 = mk("lea_m", 1100, 960, 0.92, -1, "rage", "rage")
lm46.hop(S(46) + 0.1, 40, 0.35)


@shot(S(46))
def _(c, t):
    hx, hy = lm46.head_world(S(46))

    def u(c, t):
        ui.speech(c, t, S(46), E(46) + 0.3, "MAMA (IN DEINEM KÖRPER)", "Ich gehe doch nicht in die Schule!", 620, 330,
                  (1, 1))
    stage(c, t, "lea_room", [lm46], kc((S(46), hx - 120, hy + 120, 1.8, 3), (S(47), hx - 120, hy + 110, 1.9, 3)),
          ui=u, grade_kind="red", grade_a=0.2)


sfx(S(46) + 0.45, "stomp", 0.8)

# -- 47: "If you don't go, the school calls. ME."
mm47 = mk("mom_l", 820, 960, 1.0, 1, "cross", "smug")


@shot(S(47))
def _(c, t):
    hx, hy = mm47.head_world(S(47))

    def u(c, t):
        ots_head(c, 1600, 800, 250, "lea", 7, t)
        ui.speech(c, t, S(47), E(47) + 0.3, "DU (IN MAMAS KÖRPER)",
                  "Wenn du nicht gehst, ruft die Schule an. Bei mir. Und ich bin heute nicht in Stimmung.", 1150, 300,
                  (-1, 1), maxw=560, size=36)
    stage(c, t, "lea_room", [mm47], kc((S(47), hx + 80, hy + 140, 1.7), (S(48), hx + 60, hy + 110, 1.85)), ui=u)


# -- 48: you heard that sentence 1000 times. feels weird. and a little bit good.
mm48 = mk("mom_l", 960, 960, 1.0, 1, "stand", "neutral").at(WT(48, "komisch"), expr="confused").at(
    WT(48, "gut"), expr="smug")
mm48.extra["front_face"] = True


@shot(S(48))
def _(c, t):
    hx, hy = mm48.head_world(S(48))

    def u(c, t):
        for i in range(6):
            ts = S(48) + 0.2 + i * 0.35
            if t > ts and t < WT(48, "komisch"):
                a = clamp((t - ts) / 0.3) * 0.35
                text(c, "…nicht in Stimmung.", 300 + (i * 311) % 1300, 200 + (i * 173) % 700, 44, "#ffffff",
                     "Inter-Black", "center", a)
        ui.kicker(c, t, WT(48, "tausendmal"), WT(48, "komisch"), "1000×", 160, 70, "#ffffff", "#c0284a")
    stage(c, t, "lea_room", [mm48], kc((S(48), hx, hy + 60, 2.2), (WT(48, "gut"), hx, hy + 40, 2.5),
                                      (S(49), hx, hy + 30, 2.9)), ui=u)


sfx(WT(48, "gut"), "smug_sting", 0.8)

# -- 49: she grabs your backpack and stomps out. five fast steps.
lm49 = mk("lea_m", 1150, 1000, 1.05, -1, "fists", "angry")
lm49.walk(S(49) + 1.2, S(50) + 1.5, 960)
lm49.extra["back"] = False


@shot(S(49))
def _(c, t):
    def u(c, t):
        st = WT(49, "Fünf")
        ui.footprints(c, t, [(st + k * 0.22, True) for k in range(5)], 1150, 280, 100, 0.6, "#ffb3b3")
    stage(c, t, "hallway", [lm49], kc((S(49), 1080, 600, 1.35), (S(50), 980, 560, 1.2)), ui=u)


# -- 50: but they sound really quiet now. 40 kilos.
lm50 = mk("lea_m", 1500, 920, 0.8, -1, "fists", "angry")
lm50.walk(S(50), S(50) + 2.6, 1360)


@shot(S(50))
def _(c, t):
    def bef(c, t):
        k = clamp((t - (S(50) + 2.7)) / 0.3)
        door(c, 1250, 230, 280, 530, col="#7a3b52", open_=1 - k if t > S(50) + 2.7 else 1.0)

    def u(c, t):
        ui.footprints(c, t, [(S(50) + 0.2 + k * 0.3, False) for k in range(5)], 380, 760, 90, 0.35)
        ui.slam(c, t, WT(50, "vierzig"), "40 KG", 520, 380, 120, "#ffffff", "#17a394", -5)
    stage(c, t, "front", [lm50], kc((S(50), 1100, 560, 1.15), (S(51), 1150, 560, 1.25)), before=bef, ui=u)


for k in range(5):
    sfx(S(50) + 0.2 + k * 0.3, "tap", 0.6)
sfx(S(50) + 2.7, "door_slam", 0.6)
