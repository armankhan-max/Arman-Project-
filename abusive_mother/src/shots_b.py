"""Shots part B: adult life, office, school, Oma, diaries, the milk, the talk, swap back, ending (lines 51-150)."""
import math

import skia

from core import (W, H, C, P, INK, clamp, lerp, ease_out, ease_io, back_out, prog, win, mix, text, rrect, rect,
                  circle, ellipse, glow, line, path_poly, shader_paint, radial, linear, grad_rect)
from stage import (S, E, WT, WE, mk, kc, snap, follow, shake, stage, shot, ots_head, grade, DUR)
from sets import door, frame_pic, desk
import ui
from rig import draw_head, STYLES, draw_actor

SFX = []


def sfx(t, name, gain=1.0):
    SFX.append((t, name, gain))


def table_front(c, t, x=360, y=800, w=1200, col="#c99a6b"):
    rrect(c, x, y, w, 34, 8, col, stroke=INK, sw=5)
    rect(c, x + 20, y + 34, w - 40, 300, mix(col, "#000000", 0.18))
    c.drawRect(skia.Rect.MakeXYWH(x + 20, y + 34, w - 40, 300), P(INK, 5))


def school_desk(c, x, y, w=420):
    rrect(c, x - w / 2, y, w, 26, 6, "#e7c18f", stroke=INK, sw=5)
    rect(c, x - w / 2 + 16, y + 26, w - 32, 260, "#8aa0b8")
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 16, y + 26, w - 32, 260), P(INK, 5))


def office_desk(c, x, y, w=760, screen=True, glow_a=0.5):
    if screen:
        rrect(c, x - 170, y - 260, 340, 220, 12, "#20283a", stroke=INK, sw=5)
        rect(c, x - 152, y - 242, 304, 184, "#dff1ff")
        for k in range(6):
            rect(c, x - 140, y - 230 + k * 28, 280, 18, "#ffd0d5" if k % 2 else "#ffffff")
        rect(c, x - 14, y - 40, 28, 40, "#20283a")
    rrect(c, x - w / 2, y, w, 30, 8, "#e9edf3", stroke=INK, sw=5)
    rect(c, x - w / 2 + 20, y + 30, w - 40, 300, "#b7c2d3")
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 20, y + 30, w - 40, 300), P(INK, 5))


def heads_chain(c, t, items, y=540, size=110, t_arrows=None, broken_at=None, t_break=None):
    """items: list of (style_key, expr, label). Arrows between them light up in sequence."""
    n = len(items)
    xs = [W / 2 + (i - (n - 1) / 2) * 520 for i in range(n)]
    for i in range(n - 1):
        ta = t_arrows[i] if t_arrows else 0
        k = clamp((t - ta) / 0.5)
        x1, x2 = xs[i] + size * 1.2, xs[i + 1] - size * 1.2
        broken = broken_at is not None and i >= broken_at and t_break is not None and t >= t_break
        if k > 0 and not broken:
            col = "#ff3b4e"
            p = skia.Path()
            p.moveTo(x1, y)
            for j in range(1, 9):
                p.lineTo(lerp(x1, x1 + (x2 - x1) * k, j / 8), y + 18 * math.sin(j * math.pi / 2 + t * 7 + i))
            c.drawPath(p, P(col, 12))
            if k >= 1:
                c.drawPath(path_poly([(x2, y), (x2 - 40, y - 30), (x2 - 40, y + 30)]), P(col))
        if broken:
            kb = clamp((t - t_break) / 0.6)
            for j in range(6):
                ang = j * 1.05
                circle(c, (x1 + x2) / 2 + math.cos(ang) * 160 * kb, y + math.sin(ang) * 120 * kb, 10 * (1 - kb) + 2,
                       "#ff3b4e", 1 - kb)
    for i, (who, expr, label) in enumerate(items):
        st = STYLES[who]
        c.save()
        bob = 9 * math.sin(t * 2.3 + i * 1.7)
        c.translate(xs[i], y + bob)
        c.rotate(3 * math.sin(t * 1.7 + i * 2.1))
        sc = size / st["r"] * (1 + 0.025 * math.sin(t * 3.1 + i))
        c.scale(sc, sc)
        if broken_at is not None and t_break is not None and t >= t_break and i == broken_at:
            glow(c, 0, 0, 260, "#ffd23f", 0.6)
        draw_head(c, st, 0, 0, st["r"], expr, t)
        c.restore()
        text(c, label, xs[i], y + size * 1.75, 54, "#ffffff", "Inter-Black", "center", 1, stroke=INK, sw=10)


# =============================================================== 5. ADULT LIFE
mm51 = mk("mom_l", 860, 900, 1.0, 1, "sit", "smug")
mm51.at(WT(51, "Niemand"), expr="joy")


@shot(S(51), "whip")
def _(c, t):
    def u(c, t):
        ui.kicker(c, t, WT(51, "super"), S(52), "KEINE REGELN!", 150, 60, "#1b1736", "#ffd23f")
        if t > WT(51, "super"):
            for i in range(8):
                k = ((t - WT(51, "super")) * 0.5 + i / 8) % 1
                ui.glow(c, 300 + i * 190, 900 - 700 * k, 30, "#ffd23f", 0.6 * (1 - k))
    stage(c, t, "kitchen", [mm51], kc((S(51), 960, 560, 1.15), (S(52), 900, 520, 1.45)),
          fg=lambda c, t: table_front(c, t, 460, 800, 900), ui=u, grade_kind="warm", grade_a=0.6)


sfx(WT(51, "super"), "sparkle", 0.8)

# -- 52: then her phone vibrates


@shot(S(52))
def _(c, t):
    vib = math.sin(t * 90) * 8 if t > S(52) + 0.3 else 0

    def u(c, t):
        ui.phone(c, W / 2 + vib, H / 2 + 40, 1.1, 82 + vib * 0.3,
                 lambda c, x, y, w, h, tt: ui.scr_messages(c, x, y, w, h, tt, S(53) + 99), t)
    stage(c, t, "kitchen", [], kc((S(52), 960, 680, 2.2)), blur=14, ui=u)


sfx(S(52) + 0.3, "vibrate", 1.0)

# -- 53/54: 47 unread messages from Krüger


@shot(S(53))
def _(c, t):
    k = clamp((t - S(53)) / (S(55) - S(53)))

    def u(c, t):
        ui.phone(c, W / 2, H / 2 + 40, 1.55 + 0.25 * k, 0,
                 lambda c, x, y, w, h, tt: ui.scr_messages(c, x, y, w, h, tt, S(54) - 0.3), t)
        ui.slam(c, t, WT(53, "Siebenundvierzig"), "47", 1500, 330, 200, "#ffffff", "#ff3b4e", 8)
    stage(c, t, "kitchen", [], kc((S(53), 960, 600, 2.4)), blur=16, ui=u, grade_kind="cold", grade_a=0.3)


sfx(WT(53, "Siebenundvierzig"), "ding_many", 0.9)
for k in range(6):
    sfx(S(54) - 0.3 + k * 0.25, "msg_pop", 0.6)

# -- 55: then a message from the bank
mm55 = mk("mom_l", 960, 960, 1.0, 1, "phone_look", "worried")


@shot(S(55))
def _(c, t):
    hx, hy = mm55.head_world(S(55))

    def u(c, t):
        k = back_out(prog(t, S(55) + 0.2, 0.35))
        c.save()
        c.translate(W / 2, 110 * k - 20)
        rrect(c, -380, -50, 760, 110, 26, "#ffffff", 0.96, stroke=INK, sw=4)
        text(c, "MEINE BANK  ·  Kontowarnung", -340, 0, 30, "#0f2a4a", "Inter-Black", "left")
        text(c, "Ihr Konto ist überzogen.", -340, 42, 26, "#d7263d", "Inter-Bold", "left")
        c.restore()
    stage(c, t, "kitchen", [mm55], kc((S(55), hx, hy + 120, 1.7), (S(56), hx, hy + 100, 1.9)), ui=u,
          grade_kind="cold", grade_a=0.3)


sfx(S(55) + 0.2, "notif", 0.9)

# -- 56: balance -1,240 €


@shot(S(56))
def _(c, t):
    def u(c, t):
        ui.phone(c, W / 2, H / 2 + 40, 1.6, 0, lambda c, x, y, w, h, tt: ui.scr_bank(c, x, y, w, h, tt, WT(56, "minus")),
                 t)
    stage(c, t, "kitchen", [], kc((S(56), 960, 600, 2.4)), blur=16, ui=u, grade_kind="red", grade_a=0.25)


sfx(WT(56, "minus"), "error", 0.8)

# -- 57: letter from the landlord: LAST REMINDER


@shot(S(57))
def _(c, t):
    k = clamp((t - S(57)) / (S(58) - S(57)))
    stage(c, t, "kitchen", [], kc((S(57), 960, 820, 2.2)), blur=16,
          ui=lambda c, t: ui.letter(c, W / 2, H / 2 + 30, 1.25 + 0.1 * k, t, WT(57, "Letzte")))


sfx(WT(57, "Letzte"), "stamp", 1.0)
shake(WT(57, "Letzte"), 12)

# -- 58: you didn't know mom could be scared
mm58 = mk("mom_l", 960, 900, 1.0, 1, "sit_cover", "scared")
mm58.at(S(58), "sit_slump", "scared", 0.01)


@shot(S(58), "dip")
def _(c, t):
    hx, hy = mm58.head_world(S(58))

    def fg(c, t):
        table_front(c, t, 460, 800, 1000)
        for k in range(6):
            rrect(c, 520 + k * 140, 770 - (k % 2) * 8, 120, 40, 4, "#fffdf6" if k % 2 else "#ffe3e3", stroke=INK,
                  sw=2)
    stage(c, t, "kitchen_n", [mm58], kc((S(58), hx, hy + 150, 1.5), (S(59), hx, hy + 60, 2.3)), fg=fg,
          grade_kind="night", grade_a=0.7, vig=0.75)


# =============================================================== 6. OFFICE
# -- 59: three steps in heels, then you're on the floor
mm59 = mk("mom_l", 300, 930, 1.0, 1, "shock", "scared")
mm59.walk(S(59) + 0.6, WT(59, "Dann"), 900)
mm59.tremble(S(59) + 0.6, WT(59, "Dann"), 5)
tf59 = WT(59, "liegst")
mm59.at(tf59 - 0.5, "fallen", "shock", 0.2)


@shot(S(59))
def _(c, t):
    if t >= tf59 - 0.5:
        k = ease_out(clamp((t - tf59 + 0.5) / 0.35))
        mm59.lie = 90 * k
    else:
        mm59.lie = None

    def u(c, t):
        ws = [S(59) + 0.8, S(59) + 1.3, S(59) + 1.8]
        ui.footprints(c, t, [(w, False) for w in ws], 700, 880, 120, 0.8)
        if t > tf59 - 0.2:
            ui.slam(c, t, tf59 - 0.2, "AUTSCH!", 1400, 300, 120, "#ffffff", "#d7263d", 8)
    stage(c, t, "front", [mm59], kc((S(59), 760, 560, 1.15), (tf59, 900, 640, 1.25)), ui=u)


for k in range(3):
    sfx(S(59) + 0.8 + k * 0.5, "heel", 0.9)
sfx(tf59 - 0.2, "fall_thud", 1.0)
shake(tf59 - 0.15, 24)

# -- 60: 12 minutes late to the office
mm60 = mk("mom_l", -100, 960, 1.0, 1, "stand", "scared")
mm60.walk(S(60), S(60) + 2.2, 760)
w60a = mk("work1", 1250, 900, 0.85, -1, "type", "neutral", talk=False)
w60b = mk("work2", 1600, 900, 0.85, -1, "type", "neutral", talk=False)


@shot(S(60), "whip")
def _(c, t):
    def fg(c, t):
        office_desk(c, 1400, 800, 700)

    def u(c, t):
        ui.slam(c, t, WT(60, "zwölf"), "+12 MIN", 600, 250, 110, "#ffffff", "#d7263d", -6)
    stage(c, t, "office", [mm60, w60a, w60b], kc((S(60), 760, 540, 1.1), (S(61), 820, 540, 1.2)), fg=fg, ui=u)


# -- 61: boss: "Sabine! Late again! Do you know how embarrassing that is?"
b61 = mk("boss", 820, 960, 1.15, 1, "shout", "rage")


@shot(S(61))
def _(c, t):
    hx, hy = b61.head_world(S(61))

    def u(c, t):
        ots_head(c, 1580, 800, 260, "mom", 7, t)
        ui.speech(c, t, S(61), E(61) + 0.3, "CHEF", "Sabine! Schon wieder zu spät! Weißt du eigentlich, wie peinlich das ist?",
                  1250, 290, (-1, 1), maxw=560, size=36)
    stage(c, t, "office", [b61], kc((S(61), hx + 100, hy + 200, 1.5, -5), (S(62), hx + 100, hy + 180, 1.65, -4)),
          ui=u)


shake(S(61) + 0.1, 12)

# -- 62: wait. you know that sentence. exactly that one. (flashback picture-in-picture)
mm62 = mk("mom_l", 960, 960, 1.0, 1, "stand", "shock")
mm62.extra["front_face"] = True
fb_m = mk("mom", 700, 960, 1.15, 1, "shout", "shout", talk=False)
fb_l = mk("lea", 1250, 960, 1.0, -1, "cover", "scared", talk=False)


@shot(S(62))
def _(c, t):
    hx, hy = mm62.head_world(S(62))

    def u(c, t):
        k = back_out(prog(t, WT(62, "kennst"), 0.35))
        if k <= 0:
            return
        c.save()
        c.translate(1420, 330)
        c.scale(k, k)
        c.rotate(3)
        rrect(c, -330, -200, 660, 400, 18, "#ffffff", stroke=INK, sw=8)
        c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-312, -182, 624, 364), 10, 10), doAntiAlias=True)
        c.translate(-312, -182)
        c.scale(624 / 1920 * 1.4, 364 / 1080 * 1.4)
        c.translate(-300, -250)
        from sets import draw_set
        draw_set(c, "lea_room", 0)
        draw_actor(c, fb_m, t)
        draw_actor(c, fb_l, t)
        c.restore()
        grade(c, "sepia", 0.0)
        text(c, "„Weißt du, wie peinlich das ist?“", 1420, 590, 34, "#ffffff", "Inter-Black", "center",
             clamp((t - WT(62, "Genau")) / 0.3), stroke=INK, sw=8)
    stage(c, t, "office", [mm62], kc((S(62), hx, hy + 60, 2.4), (S(63), hx - 60, hy + 40, 2.7)), ui=u,
          grade_kind="cold", grade_a=0.25)


sfx(WT(62, "kennst"), "rewind", 0.8)

# -- 63: boss: "You're good for nothing. One more mistake and you're out."
b63 = mk("boss", 900, 960, 1.15, 1, "point", "angry")
w63 = mk("work2", 1650, 900, 0.8, -1, "stand", "worried", talk=False)


@shot(S(63))
def _(c, t):
    hx, hy = b63.head_world(S(63))

    def u(c, t):
        ui.speech(c, t, S(63), E(63) + 0.3, "CHEF", "Du bist echt zu nichts zu gebrauchen. Noch ein Fehler, und du bist raus.",
                  1350, 300, (-1, 1), maxw=520, size=36)
    stage(c, t, "office", [b63, w63], kc((S(63), hx + 80, hy + 160, 1.6, 4), (S(64), hx + 60, hy + 120, 1.85, 3)),
          ui=u, grade_kind="red", grade_a=0.2)


# -- 64: he yells at her every day, in front of everyone (calendar strip)
b64 = mk("boss", 600, 960, 1.0, 1, "shout", "shout", talk=False)
mm64 = mk("mom_l", 1000, 960, 1.0, -1, "slump", "sad")
w64a = mk("work1", 1450, 920, 0.85, -1, "stand", "worried", talk=False)
w64b = mk("work2", 1720, 920, 0.85, -1, "stand", "worried", talk=False)
w64a.at(WT(64, "allen"), look=(-1, 0))
w64b.at(WT(64, "allen") + 0.2, look=(-1, 0))


@shot(S(64))
def _(c, t):
    def u(c, t):
        days = ["MO", "DI", "MI", "DO", "FR"]
        t0 = WT(64, "Jeden")
        for i, d in enumerate(days):
            k = back_out(prog(t, t0 + i * 0.18, 0.25))
            if k <= 0:
                continue
            c.save()
            c.translate(560 + i * 200, 170)
            c.scale(k, k)
            rrect(c, -80, -70, 160, 140, 18, "#ffffff", stroke=INK, sw=6)
            rect(c, -80, -70, 160, 40, "#d7263d")
            text(c, d, 0, -38, 30, "#ffffff", "Inter-Black")
            text(c, "😠".replace("😠", "!!"), 0, 48, 64, "#d7263d", "Inter-Black")
            c.restore()
    stage(c, t, "office", [b64, mm64, w64a, w64b], kc((S(64), 1100, 560, 1.05), (S(65), 1000, 540, 1.18)), ui=u)


for i in range(5):
    sfx(WT(64, "Jeden") + i * 0.18, "pop", 0.6)

# -- 65: you go cold. because you suddenly know where she gets her sentences from.


@shot(S(65))
def _(c, t):
    def u(c, t):
        heads_chain(c, t, [("boss", "shout", "CHEF"), ("mom", "angry", "MAMA"), ("lea", "scared", "DU")], 520, 120,
                    [WT(65, "woher"), WT(65, "Sätze")])
    stage(c, t, "void", [], kc((S(65), 960, 540, 1.0), (S(66), 960, 540, 1.1)), ui=u, grade_kind="cold",
          grade_a=0.6)


sfx(WT(65, "woher"), "zap", 0.8)
sfx(WT(65, "Sätze"), "zap", 0.9)

# -- 66/67: the spreadsheet, broken. every cell says ERROR.


@shot(S(66), "whip")
def _(c, t):
    k = clamp((t - S(66)) / (S(68) - S(66)))

    def u(c, t):
        z = 1.0 + 0.07 * clamp((t - S(66)) / (S(67) - S(66))) + 0.5 * ease_io(clamp((t - S(67)) / 1.5))
        c.save()
        c.translate(W / 2 + 14 * math.sin(t * 0.6), H / 2 + 8 * math.sin(t * 0.45))
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        rrect(c, 160, 70, 1600, 940, 24, "#20283a", stroke=INK, sw=8)
        ui.spreadsheet(c, 190, 100, 1540, 880, t)
        c.restore()
        ui.slam(c, t, WT(66, "dreitausend"), "3.000 ZEILEN", 1400, 960, 90, "#ffffff", "#1f7a4c", -4, t1=S(67))
        ui.slam(c, t, WT(66, "Kaputt"), "KAPUTT", 520, 960, 100, "#ffffff", "#d7263d", 5, t1=S(67))
    stage(c, t, "office", [], kc((S(66), 960, 540, 1.0)), blur=14, ui=u)


sfx(WT(66, "Kaputt"), "error", 1.0)
sfx(WT(67, "Fehler"), "buzzer", 0.8)

# -- 68: mom would have needed 3 hours. at least.
mm68 = mk("mom_l", 700, 960, 1.0, 1, "sit", "worried")


@shot(S(68))
def _(c, t):
    def fg(c, t):
        office_desk(c, 1180, 840, 1100)

    def u(c, t):
        ui.slam(c, t, WT(68, "drei"), "3 STUNDEN", W / 2, 230, 120, "#ffffff", "#5d6ee8", -3)
    stage(c, t, "office", [mm68], kc((S(68), 960, 520, 1.3), (S(69), 960, 520, 1.45)), fg=fg, ui=u)


# -- 69: but you're the one who's "always on her phone". you taught yourself everything. (SMUG)
mm69 = mk("mom_l", 960, 960, 1.0, 1, "sit", "neutral").at(WT(69, "selbst"), "fists", "smug", 0.25)
mm69.extra["front_face"] = True


@shot(S(69))
def _(c, t):
    hx, hy = mm69.head_world(S(69))

    def fg(c, t):
        office_desk(c, 960, 840, 900, screen=False)

    def u(c, t):
        ui.kicker(c, t, WT(69, "Handy"), WT(69, "selbst"), "„IMMER NUR AM HANDY“", 150, 52, "#ffffff", "#c0284a")
    stage(c, t, "office", [mm69], kc((S(69), hx, hy + 150, 1.6), (WT(69, "selbst"), hx, hy + 80, 2.3),
                                    (S(70), hx, hy + 70, 2.5)), fg=fg, ui=u)


sfx(WT(69, "selbst"), "smug_sting", 1.0)

# -- 70: a formula. a filter. a chart that builds itself.


@shot(S(70), "whip")
def _(c, t):
    def u(c, t):
        rrect(c, 160, 70, 1600, 940, 24, "#20283a", stroke=INK, sw=8)
        ui.spreadsheet(c, 190, 100, 1540, 880, t, t_fix=WT(70, "Formel"), t_chart=WT(70, "Diagramm"))
        labels = [("=SVERWEIS(A2;Q4!A:F;3)", WT(70, "Formel")), ("FILTER ✓".replace(" ✓", " OK"), WT(70, "Filter")),
                  ("DIAGRAMM", WT(70, "Diagramm"))]
        for i, (lb, ts) in enumerate(labels):
            ui.slam(c, t, ts, lb, 560 + i * 120, 300 + i * 160, 64, "#ffffff", "#1f7a4c", -4 + i * 3)
    stage(c, t, "office", [], kc((S(70), 960, 540, 1.0)), blur=14, ui=u)


for w in ("Formel", "Filter", "Diagramm"):
    sfx(WT(70, w), "typing", 0.8)
    sfx(WT(70, w), "pop", 0.7)

# -- 71: eleven minutes.


@shot(S(71), "flash")
def _(c, t):
    def bg(c, t):
        glow(c, 960, 540, 800, "#1f7a4c", 0.5)
    stage(c, t, "void", [], kc((S(71), 960, 540, 1.0), (S(72), 960, 540, 1.1)), bg_extra=bg)
    ui.slam(c, t, S(71), "11:00", W / 2, H / 2 + 60, 260, "#ffffff", None, -3)
    ui.kicker(c, t, S(71) + 0.2, S(72), "MINUTEN", 800, 56, "#ffffff", "#1f7a4c")


sfx(S(71), "ding", 1.0)

# -- 72: 9 o'clock meeting room. Krüger clicks through the slides.
mm72 = mk("mom_l", 1520, 960, 1.0, -1, "point", "determined")
b72 = mk("boss", 600, 980, 1.0, 1, "sit", "angry")
w72 = mk("work1", 300, 980, 0.95, 1, "sit", "neutral", talk=False)


@shot(S(72))
def _(c, t):
    def bg(c, t):
        n = int(clamp((t - WT(72, "klickt")) / 0.8, 0, 3))
        x, y, w, h = 545, 115, 830, 450
        rect(c, x, y, w, h, "#f7f9fc")
        text(c, ["Q4 Bericht", "Umsatz je Filiale", "Trend", "Fazit: +38 %"][n], x + w / 2, y + 70, 44, "#1f7a4c",
             "Inter-Black")
        for i in range(6):
            hh = (60 + i * 45) * (0.5 + 0.5 * (n / 3))
            rect(c, x + 120 + i * 105, y + h - 40 - hh, 70, hh, ["#25b8a8", "#5d6ee8", "#f4b942", "#e94f64",
                                                                 "#8d6aa8", "#2ecc71"][i])

    def fg(c, t):
        rrect(c, 140, 800, 1100, 70, 20, "#8a5a3c", stroke=INK, sw=5)
    stage(c, t, "meeting", [mm72, b72, w72], kc((S(72), 960, 520, 1.05), (S(73), 900, 500, 1.15)), bg_extra=bg,
          fg=fg)


for k in range(3):
    sfx(WT(72, "klickt") + k * 0.8, "click", 0.7)

# -- 73: then he goes quiet.
b73 = mk("boss", 960, 980, 1.0, 1, "sit", "angry").at(S(73) + 0.4, expr="shock")
b73.extra["front_face"] = True


@shot(S(73))
def _(c, t):
    hx, hy = b73.head_world(S(73))
    stage(c, t, "meeting", [b73], kc((S(73), hx, hy + 30, 2.4), (S(74), hx, hy + 20, 2.8)),
          fg=lambda c, t: rrect(c, 300, 800, 1300, 70, 20, "#8a5a3c", stroke=INK, sw=5))


# -- 74: "Sabine... this is... this is really good."
b74 = mk("boss", 760, 980, 1.05, 1, "sit", "shock").at(S(74) + 1.0, "stand", "happy", 0.4)


@shot(S(74))
def _(c, t):
    hx, hy = b74.head_world(S(74))

    def u(c, t):
        ui.speech(c, t, S(74), E(74) + 0.3, "CHEF", "Sabine … Das ist … das ist richtig gut.", 1300, 300, (-1, 1))
    stage(c, t, "meeting", [b74], kc((S(74), hx + 100, hy + 120, 1.7), (S(75), hx + 100, hy + 60, 1.8)), ui=u,
          fg=lambda c, t: rrect(c, 140, 800, 1300, 70, 20, "#8a5a3c", stroke=INK, sw=5))


# -- 75: first time in 11 years he praises her
mm75 = mk("mom_l", 960, 960, 1.0, 1, "stand", "proud")


@shot(S(75))
def _(c, t):
    hx, hy = mm75.head_world(S(75))

    def u(c, t):
        ui.slam(c, t, WT(75, "elf"), "11 JAHRE", 1450, 280, 110, "#ffffff", "#5d6ee8", 6)
        if t > WT(75, "lobt"):
            for i in range(14):
                k = ((t - WT(75, "lobt")) * 0.7 + i / 14) % 1
                rect(c, 100 + i * 130, -40 + k * 1150, 18, 30, ["#ffd23f", "#25b8a8", "#e94f64", "#5d6ee8"][i % 4],
                     0.9)
    stage(c, t, "meeting", [mm75], kc((S(75), hx, hy + 140, 1.7), (S(76), hx, hy + 100, 1.9)), ui=u)


sfx(WT(75, "lobt"), "applause", 0.6)

# -- 76: and you realise: she's never heard that either.
mm76 = mk("mom_l", 960, 960, 1.0, 1, "stand", "soft").at(S(76) + 1.5, expr="sad")
mm76.extra["front_face"] = True


@shot(S(76))
def _(c, t):
    hx, hy = mm76.head_world(S(76))
    stage(c, t, "meeting", [mm76], kc((S(76), hx, hy + 60, 2.2), (S(77), hx, hy + 40, 2.8)), grade_kind="warm",
          grade_a=0.8)


# =============================================================== 7. SCHOOL (mom inside Lea)
lm77 = mk("lea_m", 960, 940, 1.0, 1, "sit", "determined")
k77a = mk("kid1", 520, 940, 0.95, 1, "sit", "neutral", talk=False)
k77b = mk("kid2", 1400, 940, 0.95, -1, "sit", "confused", talk=False)


@shot(S(77), "whip")
def _(c, t):
    def fg(c, t):
        for x in (520, 960, 1400):
            school_desk(c, x, 830)

    def u(c, t):
        ui.kicker(c, t, S(77), S(78), "WÄHRENDDESSEN …", 140, 58, "#ffffff", "#c0284a")
    stage(c, t, "classroom", [k77a, lm77, k77b], kc((S(77), 960, 540, 1.05), (S(78), 960, 560, 1.25)), fg=fg, ui=u)


sfx(S(77), "school_bell", 0.6)

# -- 78: Emma: "Lea? Why are you wearing lipstick? And why are you sitting like a bank clerk?"
lm78 = mk("lea_m", 760, 940, 1.0, 1, "sit", "determined").at(WT(78, "Bankberaterin"), expr="confused")
e78 = mk("emma", 1230, 940, 1.0, -1, "sit", "confused")


@shot(S(78))
def _(c, t):
    def fg(c, t):
        school_desk(c, 760, 830)
        school_desk(c, 1230, 830)

    def u(c, t):
        ui.speech(c, t, S(78), E(78) + 0.3, "EMMA", "Lea? Warum trägst du Lippenstift? Und warum sitzt du wie eine Bankberaterin?",
                  1300, 290, (-1, 1), maxw=560, size=36)
    base = kc((S(78), 1000, 600, 1.5), (WT(78, "Lippenstift"), 760, 640, 1.9))
    stage(c, t, "classroom", [lm78, e78], snap(base, WT(78, "Lippenstift"), 1.25, x=760, y=650), fg=fg, ui=u)


sfx(WT(78, "Lippenstift"), "sting", 0.7)

# -- 79/80: sitting in your body, at your desk, in front of your math problem... and she can't solve it.
lm79 = mk("lea_m", 960, 940, 1.0, 1, "sit", "determined").at(S(80), "think", "confused", 0.3).at(
    WT(80, "angeschrien"), expr="worried")


@shot(S(79))
def _(c, t):
    hx, hy = lm79.head_world(S(79))

    def fg(c, t):
        school_desk(c, 960, 830, 520)
        c.save()
        c.translate(960, 815)
        c.scale(1, 0.35)
        ui.math_test(c, 0, 0, 0.6, 0, t)
        c.restore()

    def u(c, t):
        if t > S(80):
            for i in range(3):
                k = back_out(prog(t, S(80) + 0.3 + i * 0.25, 0.3))
                text(c, "?", 1150 + i * 90, 330 - i * 40, 120 * k, "#ffd23f", "Inter-Black", "center", 1, stroke=INK,
                     sw=10)
        ui.kicker(c, t, WT(80, "Aufgabe"), S(81), "DIE AUFGABE, FÜR DIE SIE DICH ANGESCHRIEN HAT.", 960, 44, "#ffffff",
                  "#c0284a")
    stage(c, t, "classroom", [lm79], kc((S(79), hx, hy + 200, 1.5), (S(80), hx, hy + 120, 1.8),
                                       (S(81), hx, hy + 70, 2.0)), fg=fg, ui=u)


sfx(S(80) + 0.3, "boing", 0.6)

# -- 81: then a locker slams behind her
lm81 = mk("lea_m", 900, 990, 1.05, 1, "stand", "neutral")
k81 = mk("kid1", 1450, 960, 1.0, -1, "stand", "angry", talk=False).at(WT(81, "knallt"), "throw", dur=0.1)
tk81 = WT(81, "knallt")


@shot(S(81), "whip")
def _(c, t):
    def u(c, t):
        if t > tk81:
            ui.slam(c, t, tk81, "KNALL!", 1400, 260, 140, "#ffffff", "#d7263d", 8)
    stage(c, t, "school_hall", [lm81, k81], kc((S(81), 1100, 540, 1.2), (S(82), 1050, 540, 1.3)), ui=u)


sfx(tk81, "locker_slam", 1.0)
shake(tk81, 26)

# -- 82: and your body flinches. shoulders up. arms in front of the face. (slow-mo, gray)
lm82 = mk("lea_m", 960, 990, 1.05, 1, "stand", "shock").at(S(82) + 0.3, "flinch", "scared", 0.6)


@shot(S(82))
def _(c, t):
    hx, hy = lm82.head_world(S(82))

    def u(c, t):
        ui.kicker(c, t, WT(82, "Schultern"), WT(82, "Arme"), "SCHULTERN HOCH", 160, 54, "#ffffff", "#1b1736")
        ui.kicker(c, t, WT(82, "Arme"), E(82) + 0.3, "ARME VORS GESICHT", 160, 54, "#ffffff", "#1b1736")
    stage(c, t, "school_hall", [lm82], kc((S(82), hx, hy + 140, 1.45), (S(83), hx, hy + 120, 1.7)), ui=u,
          grade_kind="gray", grade_a=1.0)


sfx(S(82), "heartbeat", 0.9)
sfx(S(82) + 1.0, "heartbeat", 0.9)

# -- 83: she didn't do that. your body did it on its own.
lm83 = mk("lea_m", 960, 990, 1.05, 1, "facetouch", "scared").at(S(83), "handsout", "scared", 0.4)


@shot(S(83))
def _(c, t):
    hx, hy = lm83.head_world(S(83))
    stage(c, t, "school_hall", [lm83], kc((S(83), hx, hy + 150, 1.5), (S(84), hx, hy + 140, 1.6)),
          grade_kind="gray", grade_a=0.7)


# -- 84: because it learned it. from her. (giant shadow of mom behind)
lm84 = mk("lea_m", 960, 990, 1.05, 1, "flinch", "scared")
lm84.extra["front_face"] = True


@shot(S(84))
def _(c, t):
    hx, hy = lm84.head_world(S(84))

    def bg(c, t):
        k = clamp((t - WT(84, "ihr")) / 0.6)
        if k > 0:
            c.save()
            sh = mk("mom", 960, 1300, 2.6, 1, "shout", "rage", talk=False)
            p = skia.Paint()
            p.setColorFilter(skia.ColorFilters.Blend(C("#1a0f2a", 0.85 * k), skia.BlendMode.kSrcIn))
            c.saveLayer(None, p)
            draw_actor(c, sh, t)
            c.restore()
            c.restore()
    stage(c, t, "school_hall", [lm84], kc((S(84), hx, hy + 120, 1.45), (S(85), hx, hy + 100, 1.6)), bg_extra=bg,
          grade_kind="gray", grade_a=0.8, vig=0.8)


sfx(WT(84, "ihr"), "sting_low", 1.0)

# -- 85: teacher: "Lea? Is everything ok at home? You look so tired. For months."
t85 = mk("teacher", 700, 990, 1.05, 1, "handsout", "worried")
lm85 = mk("lea_m", 1250, 990, 0.95, -1, "slump", "tired")


@shot(S(85))
def _(c, t):
    hx, hy = t85.head_world(S(85))

    def u(c, t):
        ui.speech(c, t, S(85), E(85) + 0.3, "FRAU BERGER",
                  "Lea? Ist zu Hause alles in Ordnung? Du siehst so müde aus. Schon seit Monaten.", 1050, 260, (-1, 1),
                  maxw=560, size=36)
    stage(c, t, "school_hall", [t85, lm85], kc((S(85), 960, 520, 1.3), (S(86), 980, 520, 1.42)), ui=u)


# -- 86: your mother opens her mouth. and says exactly what you always say.
lm86 = mk("lea_m", 960, 990, 1.05, 1, "slump", "worried")
lm86.extra["front_face"] = True


@shot(S(86))
def _(c, t):
    hx, hy = lm86.head_world(S(86))
    stage(c, t, "school_hall", [lm86], kc((S(86), hx, hy + 80, 2.2), (S(87), hx, hy + 50, 2.6)))


# -- 87: "Yes. Everything's fine."
lm87 = mk("lea_m", 960, 990, 1.05, 1, "stand", "smile")
lm87.extra["front_face"] = True


@shot(S(87))
def _(c, t):
    hx, hy = lm87.head_world(S(87))

    def u(c, t):
        ui.speech(c, t, S(87), E(87) + 0.5, "MAMA (IN DEINEM KÖRPER)", "Ja. Alles gut.", 1400, 320, (-1, 1))
    stage(c, t, "school_hall", [lm87], kc((S(87), hx, hy + 60, 2.5)), ui=u)


# -- 88: for the first time she feels how heavy that sentence is (a block falls on her)
lm88 = mk("lea_m", 960, 990, 1.05, 1, "stand", "sad").at(WT(88, "schwer"), "slump", "cry", 0.12)
tb88 = WT(88, "schwer") - 0.35


@shot(S(88))
def _(c, t):
    def fg(c, t):
        if t < tb88:
            return
        k = clamp((t - tb88) / 0.35)
        hx, hy = lm88.head_world(t)
        y = lerp(-300, hy - 130, k * k)
        if k >= 1:
            dt = t - tb88 - 0.35
            y = hy - 130 - abs(math.sin(dt * 14)) * 30 * math.exp(-dt * 6)
        rrect(c, hx - 230, y - 90, 460, 150, 14, "#6c6a7d", stroke=INK, sw=7)
        text(c, "„ALLES GUT.“", hx, y + 12, 62, "#ffffff", "Inter-Black")
    stage(c, t, "school_hall", [lm88], kc((S(88), 960, 520, 1.3), (S(89), 960, 560, 1.1)), fg=fg,
          grade_kind="gray", grade_a=0.6)


sfx(tb88 + 0.35, "thud_heavy", 1.0)
shake(tb88 + 0.35, 20)

# =============================================================== 8. OMA
mm89 = mk("mom_l", 960, 960, 1.0, 1, "phone_look", "worried")


@shot(S(89), "dip")
def _(c, t):
    hx, hy = mm89.head_world(S(89))

    def u(c, t):
        if t > WT(89, "Oma") - 0.3:
            vib = math.sin(t * 80) * 6
            ui.phone(c, 1450 + vib, 560, 0.9, 6, lambda c, x, y, w, h, tt: ui.scr_call(c, x, y, w, h, tt), t)
    stage(c, t, "kitchen_n", [mm89], kc((S(89), hx - 100, hy + 160, 1.5), (S(90), hx - 100, hy + 140, 1.6)), ui=u,
          grade_kind="night", grade_a=0.7)


sfx(S(89) + 0.3, "ringtone", 0.8)

# -- 90/91: Oma on the phone (split screen)
o90 = mk("oma", 480, 1000, 1.1, 1, "phone", "angry")
mm90 = mk("mom_l", 1440, 1000, 1.05, -1, "phone", "worried").at(WT(91, "Wunder"), expr="sad").at(
    WT(91, "Enttäuschung"), "phone", "cry")


@shot(S(90))
def _(c, t):
    def u(c, t):
        # left: Oma in her warm living room, right: you in the dark kitchen (split with a jagged line)
        pass

    cam = kc((S(90), 960, 560, 1.0), (S(92), 960, 560, 1.08))

    def bg(c, t):
        c.save()
        c.clipPath(path_poly([(-400, -300), (980, -300), (940, 1400), (-400, 1400)]), doAntiAlias=True)
        grad_rect(c, -400, -300, 1500, 1700, "#d9a07a", "#8a5a48")
        glow(c, 300, 300, 500, "#ffd59a", 0.5)
        for k in range(6):
            rect(c, -200 + k * 160, 200, 120, 160, "#a8784e", 0.4)
        c.restore()
        c.drawPath(path_poly([(980, -300), (1000, 200), (950, 500), (990, 800), (940, 1400)], close=False),
                   P(INK, 14))

    def say(c, t):
        ui.speech(c, t, S(90), E(90) + 0.2, "OMA", "Sabine. Du hast wieder zugenommen, oder? Das hört man an deiner Stimme.",
                  560, 250, (-1, 1), maxw=500, size=34)
        ui.speech(c, t, S(91), E(91) + 0.3, "OMA",
                  "Kein Wunder, dass dein Mann gegangen ist. Du warst schon als Kind eine Enttäuschung.", 560, 250,
                  (-1, 1), maxw=500, size=34)
    stage(c, t, "kitchen_n", [o90, mm90], cam, bg_extra=bg, ui=say, grade_kind="night", grade_a=0.35)


shake(WT(91, "Enttäuschung"), 10)
sfx(WT(91, "Enttäuschung"), "sting_low", 0.9)

# -- 92: she hangs up. just like that.


@shot(S(92))
def _(c, t):
    def u(c, t):
        ui.phone(c, W / 2, H / 2 + 30, 1.4, 0, lambda c, x, y, w, h, tt: ui.scr_call(c, x, y, w, h, tt, "Oma",
                                                                                     "Anruf beendet"), t)
    stage(c, t, "kitchen_n", [], kc((S(92), 960, 600, 2.4)), blur=16, ui=u, grade_kind="night", grade_a=0.6)


sfx(S(92) + 0.2, "hangup", 1.0)

# -- 93: you sit on the kitchen floor. in mom's body. mom's hands are shaking.
mm93 = mk("mom_l", 960, 1095, 1.0, 1, "sit_cover", "cry")
mm93.tremble(S(93), S(94), 2.5)


@shot(S(93), "dip")
def _(c, t):
    hx, hy = mm93.head_world(S(93))
    stage(c, t, "kitchen_n", [mm93], kc((S(93), 960, 620, 1.2), (S(94), hx, hy + 120, 2.0)), grade_kind="night",
          grade_a=0.9, vig=0.8)


# -- 94: way up in the cupboard a box: "Sabine, 1998"
mm94 = mk("mom_l", 600, 960, 1.0, 1, "pointup", "worried")


@shot(S(94))
def _(c, t):
    k = clamp((t - WT(94, "Karton")) / 0.5)

    def u(c, t):
        if t > WT(94, "Darauf"):
            ui.box(c, W / 2 + 200, H / 2 + 60, 1.4, "Sabine, 1998")
    base = kc((S(94), 700, 400, 1.3), (WT(94, "Darauf"), 700, 380, 1.45))
    stage(c, t, "kitchen_n", [mm94], base,
          fg=lambda c, t: ui.box(c, 400, 260 + 120 * ease_out(k), 0.4, "") if t < WT(94, "Darauf") else None,
          ui=u, grade_kind="night", grade_a=0.6)


# -- 95: old report cards. straight A's. and a diary.


@shot(S(95))
def _(c, t):
    def u(c, t):
        ui.box(c, W / 2, H - 120, 1.6, "Sabine, 1998", open_=1.0)
        k = back_out(prog(t, WT(95, "Zeugnisse"), 0.4))
        if k > 0:
            ui.report_card(c, 700, 470 + (1 - k) * 400, 1.0 * k, -8)
        k2 = back_out(prog(t, WT(95, "Tagebuch"), 0.4))
        if k2 > 0:
            c.save()
            c.translate(1250, 480 + (1 - k2) * 400)
            c.rotate(6)
            rrect(c, -190, -250, 380, 500, 20, "#c9a25e", stroke=INK, sw=6)
            text(c, "TAGEBUCH", 0, -150, 44, "#3a2b1a", ui.MARK)
            text(c, "privat!", 0, 0, 40, "#8a1f3a", ui.HAND)
            c.restore()
        ui.slam(c, t, WT(95, "Einsen"), "LAUTER EINSEN", 700, 880, 70, "#ffffff", "#1f7a4c", -5, t1=WT(95, "Tagebuch"))
    stage(c, t, "kitchen_n", [], kc((S(95), 960, 560, 1.6)), blur=16, ui=u, grade_kind="warm", grade_a=0.5)


# -- 96/97: first page, child handwriting: "I swear: if I ever have a child, I'll never be like my mother."


@shot(S(96))
def _(c, t):
    k = clamp((t - S(96)) / (S(98) - S(96)))
    vow = "Ich schwöre: Wenn ich mal ein Kind habe, werde ich NIEMALS so wie meine Mutter."

    def u(c, t):
        ui.diary(c, W / 2, H / 2 + 20, 1.05 + 0.25 * ease_io(k), t, [vow], [S(97)], title="Sabine, 14", kind="mom")
    stage(c, t, "kitchen_n", [], kc((S(96), 960, 560, 1.6)), blur=18, ui=u, grade_kind="warm", grade_a=0.6)


sfx(S(97), "pencil", 0.8)

# -- 98: she swore it. at 14. your age. (young Sabine appears next to mom's body)
mm98 = mk("mom_l", 700, 980, 1.0, 1, "sit_hold", "cry")
s98 = mk("sab14", 1300, 980, 0.95, -1, "hold", "sad", talk=False)


@shot(S(98))
def _(c, t):
    a = clamp((t - WT(98, "vierzehn")) / 0.6)

    def fg(c, t):
        pass

    def u(c, t):
        ui.slam(c, t, WT(98, "vierzehn"), "14", 1300, 260, 160, "#ffffff", "#8a1f3a", 6)
    s98.extra["swapglow"] = ("#ffd59a", 0.6 * a)
    acts = [mm98] + ([s98] if a > 0 else [])
    stage(c, t, "kitchen_n", acts, kc((S(98), 900, 600, 1.15), (S(99), 1000, 580, 1.3)), ui=u, grade_kind="warm",
          grade_a=0.7)


sfx(WT(98, "vierzehn"), "chime", 0.8)

# =============================================================== 9. LEA'S DIARY (mom reads it)
lm99 = mk("lea_m", 1600, 832, 1.0, -1, "sit_hold", "worried")


@shot(S(99), "whip")
def _(c, t):
    hx, hy = lm99.head_world(S(99))

    def fg(c, t):
        sk = lm99.skeleton(t)
        x = 1600 + (sk["hdA"][0] + sk["hdB"][0]) / 2
        y = 832 + (sk["hdA"][1] + sk["hdB"][1]) / 2
        rrect(c, x - 70, y - 50, 140, 100, 10, "#25b8a8", stroke=INK, sw=4)
        text(c, "privat!!", x, y + 10, 26, "#ffffff", ui.HAND)
    stage(c, t, "lea_room_n", [lm99], kc((S(99), 1300, 560, 1.2), (S(100), hx, hy + 150, 1.9)), fg=fg,
          grade_kind="night", grade_a=0.8)


entries = ["Tag 214: Heute nicht geweint. Neuer Rekord.", "Tag 215: Fünf Schritte. Ich hab mich im Schrank versteckt.",
           "Tag 216: Ich glaube, Mama hat mich nicht mehr lieb."]


@shot(S(100))
def _(c, t):
    k = clamp((t - S(100)) / (S(103) - S(100)))
    yfocus = [220, 330, 450]
    idx = 0 if t < S(101) else 1 if t < S(102) else 2

    def u(c, t):
        c.save()
        sc = 1.15 + 0.35 * ease_io(k)
        c.translate(W / 2, H / 2)
        c.scale(sc, sc)
        c.translate(-W / 2 - 300 * ease_io(k), -H / 2 + (-120 * ease_io(k)))
        ui.diary(c, W / 2, H / 2, 1.0, t, entries, [S(100), S(101), S(102)], kind="lea")
        c.restore()
    stage(c, t, "lea_room_n", [], kc((S(100), 1300, 560, 1.8)), blur=18, ui=u, grade_kind="warm", grade_a=0.5)


for i in range(3):
    sfx(S(100 + i), "pencil", 0.7)

# -- 103: she reads that sentence three times (highlight passes)


@shot(S(103))
def _(c, t):
    def u(c, t):
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(2.3, 2.3)
        c.translate(-W / 2 - 330, -H / 2 + 30)
        ui.diary(c, W / 2, H / 2, 1.0, t, entries, [S(100) - 10, S(101) - 10, S(102) - 10], kind="lea")
        c.restore()
        for i in range(3):
            k = clamp((t - (S(103) + i * 0.6)) / 0.5)
            if k > 0:
                rect(c, 380, 640 - 40, 1300 * k, 92, "#ffd23f", 0.25)
        ui.slam(c, t, S(103) + 0.2, "3×", 1700, 200, 130, "#ffffff", "#d7263d", 8)
    stage(c, t, "lea_room_n", [], kc((S(103), 1300, 560, 1.8)), blur=18, ui=u, grade_kind="warm", grade_a=0.5)


# -- 104: then she cries. with your eyes. and it doesn't stop.
lm104 = mk("lea_m", 1600, 832, 1.0, -1, "sit_cover", "sob")


@shot(S(104))
def _(c, t):
    hx, hy = lm104.head_world(S(104))

    def bg(c, t):
        # rain on the window
        for i in range(40):
            x = 660 + (i * 37) % 350
            y = 180 + ((t * 300 + i * 53) % 320)
            line(c, x, y, x - 4, y + 16, "#9fc7ff", 2, 0.6)
    stage(c, t, "lea_room_n", [lm104], kc((S(104), hx, hy + 60, 2.3), (S(105), 1300, 560, 1.15)), bg_extra=bg,
          grade_kind="night", grade_a=0.85, vig=0.8)


sfx(S(104), "rain", 0.7)

# =============================================================== 10. THE MILK
@shot(S(105), "flash")
def _(c, t):
    def bg(c, t):
        glow(c, 960, 540, 900, "#17a394", 0.4)
        glow(c, 960, 540, 500, "#c0284a", 0.3)
    stage(c, t, "void", [], kc((S(105), 960, 540, 1.0), (S(106), 960, 540, 1.12)), bg_extra=bg)
    ui.slam(c, t, S(105) + 0.02, "TAG 2", W / 2, H / 2 + 50, 220, "#ffffff", None, -3)


sfx(S(105), "boom", 1.0)

lm106 = mk("lea_m", 760, 940, 0.95, 1, "sit", "tired").at(WT(106, "Milch"), "point", "neutral", 0.4)
mm106 = mk("mom_l", 1300, 960, 1.0, -1, "stand", "neutral")


def kitchen_table(c, t, glass_state=None):
    table_front(c, t, 420, 820, 1080)
    ui.pancakes(c, 600, 800, 0.0001)
    rrect(c, 660, 790, 120, 24, 8, "#ffffff", stroke=INK, sw=3)


@shot(S(106))
def _(c, t):
    def fg(c, t):
        table_front(c, t, 420, 820, 1080)
        ui.milk_glass(c, 1000, 822, 1.0, 0, 0.8)
    stage(c, t, "kitchen", [lm106, mm106], kc((S(106), 1000, 560, 1.2), (S(107), 960, 600, 1.35)), fg=fg,
          grade_kind="warm", grade_a=0.4)


# -- 107: your hands are smaller than she thinks. the glass slips.
tr107 = WT(107, "rutscht")


@shot(S(107))
def _(c, t):
    def u(c, t):
        pass

    def fg(c, t):
        table_front(c, t, 420, 820, 1080)
        if t < tr107:
            x = 1000 - 60 * clamp((t - S(107)) / 1.5)
            glove(c, x + 40, 760, 34, "open", 180)
            ui.milk_glass(c, 1000, 822, 1.6, 0, 0.8)
        else:
            k = clamp((t - tr107) / 0.5)
            ui.milk_glass(c, 1000 + 160 * k, 822 + 520 * k * k, 1.6, 100 * k, 0.8 * (1 - 0.5 * k))
    stage(c, t, "kitchen", [], kc((S(107), 1000, 720, 2.2), (tr107, 1000, 720, 2.4), (S(108), 1080, 820, 2.0)),
          fg=fg, grade_kind="warm", grade_a=0.4)


from rig import glove  # noqa: E402

sfx(tr107, "glass_slide", 0.8)

# -- 108: milk. everywhere.


@shot(S(108))
def _(c, t):
    k = ease_out(clamp((t - S(108)) / 0.8))

    def fg(c, t):
        ui.milk_puddle(c, 960, 940, k, t)
        for i in range(10):
            kk = clamp((t - S(108)) / 0.5)
            ang = i * 0.6 + 3.4
            circle(c, 960 + math.cos(ang) * 300 * kk, 900 + math.sin(ang) * 200 * kk - 200 * kk * (1 - kk) * 2, 10,
                   "#ffffff", 1 - kk)
        ui.milk_glass(c, 1200, 960, 1.4, 95, 0.1)
    stage(c, t, "kitchen", [], kc((S(108), 960, 840, 1.6), (S(109), 960, 860, 1.8)), fg=fg,
          ui=lambda c, t: ui.slam(c, t, WT(108, "Überall"), "ÜBERALL.", W / 2, 260, 120, "#ffffff", "#5d6ee8", -4))


sfx(S(108), "splash", 1.0)
shake(S(108), 16)

# -- 109: something strange happens inside you
mm109 = mk("mom_l", 960, 980, 1.0, 1, "stand", "neutral").at(S(109) + 1.2, "fists", "angry", 0.4)
mm109.extra["front_face"] = True


@shot(S(109))
def _(c, t):
    hx, hy = mm109.head_world(S(109))
    stage(c, t, "kitchen", [mm109], kc((S(109), hx, hy + 80, 2.0), (S(110), hx, hy + 50, 2.6)),
          grade_kind="red", grade_a=lambda t: clamp((t - S(109)) / 2.0) * 0.5)


sfx(S(109), "heartbeat", 1.0)
sfx(S(109) + 0.9, "heartbeat", 1.0)

# -- 110: rage. hot and fast. (meter rises, face goes red)
mm110 = mk("mom_l", 760, 980, 1.0, 1, "fists", "angry").at(WT(110, "Hals"), "rage", "rage", 0.3)
mm110.tremble(S(110), E(110), 2)


@shot(S(110))
def _(c, t):
    hx, hy = mm110.head_world(S(110))
    frac = clamp((t - S(110)) / (E(110) - S(110)))

    def u(c, t):
        ui.meter(c, 1500, 800, 560, frac, "WUT", t)
        if t > WT(110, "Hals"):
            for i in range(5):
                k = ((t - WT(110, "Hals")) * 1.2 + i / 5) % 1
                ellipse(c, 780 + (i - 2) * 60, 330 - 220 * k, 40 * (1 + k), 26 * (1 + k), "#ffffff", 0.5 * (1 - k))
    stage(c, t, "kitchen", [mm110], kc((S(110), hx + 200, hy + 160, 1.6), (S(111), hx + 200, hy + 120, 1.8)), ui=u,
          grade_kind="red", grade_a=lambda t: 0.5 + 0.5 * frac)


sfx(S(110), "riser", 0.9)
sfx(WT(110, "Hals"), "steam", 0.8)

# -- 111: when you're the bigger one, yelling is so easy (low angle, giant shadow)
mm111 = mk("mom_l", 820, 1040, 1.25, 1, "rage", "rage")
lm111 = mk("lea_m", 1360, 1000, 0.8, -1, "flinch", "scared")


@shot(S(111))
def _(c, t):
    def bg(c, t):
        c.save()
        sh = mk("mom", 1100, 1500, 2.6, 1, "rage", "rage", talk=False)
        p = skia.Paint()
        p.setColorFilter(skia.ColorFilters.Blend(C("#2a0a14", 0.55), skia.BlendMode.kSrcIn))
        c.saveLayer(None, p)
        draw_actor(c, sh, t)
        c.restore()
        c.restore()
    stage(c, t, "kitchen", [mm111, lm111], kc((S(111), 1000, 640, 1.15, -6), (S(112), 1000, 600, 1.3, -8)),
          bg_extra=bg, grade_kind="red", grade_a=0.9)


# -- 112: "Are you too stupid to..."
mm112 = mk("mom_l", 900, 1040, 1.2, 1, "shout", "rage")


@shot(S(112))
def _(c, t):
    hx, hy = mm112.head_world(S(112))

    def u(c, t):
        ui.speech(c, t, S(112), E(112) + 0.5, "DU (IN MAMAS KÖRPER)", "Bist du eigentlich zu blöd, um …", 1400, 300,
                  (-1, 1))
    stage(c, t, "kitchen", [mm112], kc((S(112), hx + 80, hy + 80, 2.0, 6), (S(113), hx + 80, hy + 80, 2.3, 8)), ui=u,
          grade_kind="red", grade_a=1.0)


shake(S(112), 18)

# -- 113: then you see it. your own face. flinching. making itself small.
lm113 = mk("lea_m", 1150, 1000, 0.9, -1, "stand", "scared").at(S(113) + 1.2, "flinch", "scared", 0.5)
lm113.extra["front_face"] = True


@shot(S(113))
def _(c, t):
    hx, hy = lm113.head_world(S(113) + 2)

    def u(c, t):
        ots_head(c, 380, 760, 300, "mom", 8, t)
    stage(c, t, "kitchen", [lm113], kc((S(113), 1050, 560, 1.35), (WT(113, "Gesicht"), hx, hy + 60, 2.0),
                                     (S(114), hx, hy + 40, 2.6)), ui=u,
          grade_kind="gray", grade_a=lambda t: 0.4 + 0.5 * clamp((t - S(113)) / 3))


sfx(S(113), "heartbeat", 1.0)
sfx(S(113) + 1.0, "heartbeat", 0.9)
sfx(S(113) + 2.0, "heartbeat", 0.8)
sfx(S(113) + 3.0, "heartbeat", 0.7)

# -- 114: and you stop.
mm114 = mk("mom_l", 960, 980, 1.0, 1, "rage", "rage").at(S(114) + 0.3, "stand", "sad", 0.6)
mm114.extra["front_face"] = True


@shot(S(114))
def _(c, t):
    hx, hy = mm114.head_world(S(114))
    stage(c, t, "kitchen", [mm114], kc((S(114), hx, hy + 60, 2.6), (S(115), hx, hy + 50, 2.4)),
          grade_kind="red", grade_a=lambda t: 1 - clamp((t - S(114)) / 1.0))


# -- 115: you get a cloth. and kneel down.
mm115 = mk("mom_l", 900, 980, 1.0, 1, "stand", "soft").at(WT(115, "kniest"), "kneel", "soft", 0.5)
lm115 = mk("lea_m", 1400, 980, 0.9, -1, "cover", "scared")


@shot(S(115))
def _(c, t):
    def bef(c, t):
        ui.milk_puddle(c, 1050, 960, 1.0, t)
    stage(c, t, "kitchen", [mm115, lm115], kc((S(115), 1100, 640, 1.2), (S(116), 1100, 660, 1.35)), before=bef,
          grade_kind="warm", grade_a=0.5)


# -- 116: "It's just milk."
mm116 = mk("mom_l", 900, 980, 1.0, 1, "kneel", "soft")


@shot(S(116))
def _(c, t):
    hx, hy = mm116.head_world(S(116))

    def u(c, t):
        ui.speech(c, t, S(116), E(116) + 0.3, "DU (IN MAMAS KÖRPER)", "Ist doch nur Milch.", 1350, 330, (-1, 1))
    stage(c, t, "kitchen", [mm116], kc((S(116), hx + 100, hy + 120, 1.8)), before=lambda c, t: ui.milk_puddle(
        c, 1050, 960, 1.0, t), ui=u, grade_kind="warm", grade_a=0.6)


# -- 117: "No... punishment?"
lm117 = mk("lea_m", 960, 980, 0.95, 1, "cover", "scared").at(S(117) + 0.4, "facetouch", "worried", 0.5)
lm117.extra["front_face"] = True


@shot(S(117))
def _(c, t):
    hx, hy = lm117.head_world(S(117))

    def u(c, t):
        ui.speech(c, t, S(117), E(117) + 0.3, "MAMA (IN DEINEM KÖRPER)", "Keine … Strafe?", 1380, 330, (-1, 1))
    stage(c, t, "kitchen", [lm117], kc((S(117), hx, hy + 80, 2.2)), ui=u, grade_kind="warm", grade_a=0.5)


# -- 118: "No. It's just milk."
mm118 = mk("mom_l", 820, 980, 1.0, 1, "kneel", "smile")
lm118 = mk("lea_m", 1320, 980, 0.92, -1, "facetouch", "worried")


@shot(S(118))
def _(c, t):
    def u(c, t):
        ui.speech(c, t, S(118), E(118) + 0.3, "DU (IN MAMAS KÖRPER)", "Nein. Es ist nur Milch.", 560, 260, (1, 1))
    stage(c, t, "kitchen", [mm118, lm118], kc((S(118), 1060, 600, 1.35), (S(119), 1060, 590, 1.45)),
          before=lambda c, t: ui.milk_puddle(c, 1050, 960, 1.0, t), ui=u, grade_kind="warm", grade_a=0.8)


# -- 119: your mother stares at you. then starts to cry.
lm119 = mk("lea_m", 960, 980, 0.95, 1, "stand", "shock").at(WT(119, "weinen") - 0.4, "cry", "sob", 0.5)
lm119.extra["front_face"] = True


@shot(S(119))
def _(c, t):
    hx, hy = lm119.head_world(S(119))
    stage(c, t, "kitchen", [lm119], kc((S(119), hx, hy + 80, 2.3), (S(120), hx, hy + 60, 2.6)), grade_kind="warm",
          grade_a=0.7)


sfx(WT(119, "weinen"), "sad_piano", 0.6)

# -- 120: "That's how I should have done it. Every single time."
lm120 = mk("lea_m", 1150, 980, 0.95, -1, "cry", "cry")
mm120 = mk("mom_l", 700, 980, 1.0, 1, "kneel", "soft")


@shot(S(120))
def _(c, t):
    def u(c, t):
        ui.speech(c, t, S(120), E(120) + 0.4, "MAMA (IN DEINEM KÖRPER)",
                  "So hätte ich das machen müssen. Jedes einzelne Mal.", 1350, 280, (-1, 1), maxw=520)
    stage(c, t, "kitchen", [mm120, lm120], kc((S(120), 1000, 600, 1.4), (S(121), 960, 580, 1.55)), ui=u,
          grade_kind="warm", grade_a=0.8)


# =============================================================== 11. THE TALK
mm121 = mk("mom_l", 760, 1095, 1.0, 1, "sit", "soft")
lm121 = mk("lea_m", 1150, 1090, 0.92, -1, "sit", "sad")


@shot(S(121), "dip")
def _(c, t):
    def bg(c, t):
        glow(c, 960, 300, 900, "#ffb46b", 0.35)
    stage(c, t, "kitchen", [mm121, lm121], kc((S(121), 960, 620, 1.1), (S(122), 960, 640, 1.35)), bg_extra=bg,
          grade_kind="warm", grade_a=1.0)


# -- 122: "My mother yelled at me every day..."
lm122 = mk("lea_m", 1150, 1090, 0.92, -1, "sit", "sad")
o122 = mk("oma", 760, 980, 1.1, 1, "point", "rage", talk=False)
s122 = mk("sab14", 1180, 980, 0.95, -1, "cover", "scared", talk=False)


@shot(S(122))
def _(c, t):
    hx, hy = lm122.head_world(S(122))

    def u(c, t):
        k = back_out(prog(t, S(122) + 0.6, 0.4))
        if k > 0:
            c.save()
            c.translate(560, 380)
            c.scale(k, k)
            c.drawCircle(0, 0, 300, P("#fff3dc"))
            c.clipPath(skia.Path().addCircle(0, 0, 290), doAntiAlias=True)
            c.translate(-960 * 0.5, -760 * 0.5)
            c.scale(0.5, 0.5)
            from sets import draw_set
            draw_set(c, "kitchen", 0)
            draw_actor(c, o122, t)
            draw_actor(c, s122, t)
            c.restore()
            c.drawCircle(560, 380, 300 * k, P(INK, 10))
            grade(c, "sepia", 0.0)
        ui.speech(c, t, S(122), E(122) + 0.2, "MAMA (IN DEINEM KÖRPER)",
                  "Meine Mutter hat mich jeden Tag angeschrien. Ich hab mir geschworen, anders zu sein.", 1380, 300,
                  (-1, 1), maxw=480, size=34)
    stage(c, t, "kitchen", [lm122], kc((S(122), hx - 100, hy + 120, 1.6)), ui=u, grade_kind="warm", grade_a=0.8)


# -- 123: "And then I was tired. And broke. And alone..."
lm123 = mk("lea_m", 1150, 1090, 0.92, -1, "sit", "cry")


@shot(S(123))
def _(c, t):
    hx, hy = lm123.head_world(S(123))

    def u(c, t):
        for i, (w, lb, col) in enumerate((("müde", "MÜDE", "#5d6ee8"), ("pleite", "PLEITE", "#d7263d"),
                                         ("allein", "ALLEIN", "#1b1736"))):
            ts = WT(123, w)
            k = back_out(prog(t, ts, 0.3))
            if k > 0 and t < WT(123, "Einzige") - 0.4:
                ui.slam(c, t, ts, lb, 420, 260 + i * 170, 90, "#ffffff", col, -6 + i * 4)
        ui.speech(c, t, WT(123, "Einzige") - 0.8, E(123) + 0.3, "MAMA (IN DEINEM KÖRPER)",
                  "… und du warst die Einzige, die nicht zurückschreien konnte.", 1300, 280, (-1, 1), maxw=500, size=34)
    stage(c, t, "kitchen", [lm123], kc((S(123), hx - 200, hy + 140, 1.5), (S(124), hx - 120, hy + 100, 1.8)), ui=u,
          grade_kind="warm", grade_a=0.8)


for w in ("müde", "pleite", "allein"):
    sfx(WT(123, w), "thud", 0.6)

# -- 124: you've rehearsed this moment a thousand times in your head.
mm124 = mk("mom_l", 960, 1095, 1.0, 1, "sit", "determined")
mm124.extra["front_face"] = True


@shot(S(124))
def _(c, t):
    hx, hy = mm124.head_world(S(124))

    def u(c, t):
        for i in range(9):
            ts = S(124) + 0.2 + i * 0.3
            a = clamp((t - ts) / 0.4) * 0.28
            if a > 0:
                rrect(c, 150 + (i * 410) % 1500, 120 + (i * 230) % 760, 300, 90, 20, "#ffffff", a)
    stage(c, t, "kitchen", [mm124], kc((S(124), hx, hy + 80, 2.2), (S(125), hx, hy + 50, 2.6)), ui=u,
          grade_kind="warm", grade_a=0.6)


# -- 125: "That explains it, Mom. But it doesn't excuse it."
mm125 = mk("mom_l", 960, 1095, 1.0, 1, "sit", "determined")
mm125.extra["front_face"] = True


@shot(S(125))
def _(c, t):
    hx, hy = mm125.head_world(S(125))

    def u(c, t):
        ui.speech(c, t, S(125), E(125) + 0.4, "DU (IN MAMAS KÖRPER)", "Das erklärt es, Mama. Aber es entschuldigt es nicht.",
                  1380, 300, (-1, 1), maxw=480)
        ui.slam(c, t, WT(125, "entschuldigt"), "ERKLÄRT ≠ ENTSCHULDIGT", W / 2, 960, 80, "#ffffff", "#1b1736", -2)
    stage(c, t, "kitchen", [mm125], kc((S(125), hx - 80, hy + 80, 2.2), (S(126), hx - 80, hy + 60, 2.5)), ui=u,
          grade_kind="warm", grade_a=0.4)


sfx(WT(125, "entschuldigt"), "boom", 0.6)

# -- 126: she nods. slowly.
lm126 = mk("lea_m", 960, 1090, 0.95, 1, "sit", "cry")
lm126.extra["front_face"] = True


@shot(S(126))
def _(c, t):
    hx, hy = lm126.head_world(S(126))
    stage(c, t, "kitchen", [lm126], kc((S(126), hx, hy + 60, 2.5), (S(127), hx, hy + 40, 2.8)), grade_kind="warm",
          grade_a=0.6)


# -- 127: "I know. No. It doesn't."
mm127 = mk("mom_l", 760, 1095, 1.0, 1, "sit", "soft")
lm127 = mk("lea_m", 1150, 1090, 0.92, -1, "sit", "cry")


@shot(S(127))
def _(c, t):
    def u(c, t):
        ui.speech(c, t, S(127), E(127) + 0.4, "MAMA (IN DEINEM KÖRPER)", "Ich weiß. Nein. Das tut es nicht.", 1350, 300,
                  (-1, 1))
    stage(c, t, "kitchen", [mm127, lm127], kc((S(127), 960, 600, 1.5), (S(128), 960, 620, 1.15)), ui=u,
          grade_kind="warm", grade_a=1.0)


# =============================================================== 12. SWAP BACK
@shot(S(128), "dip")
def _(c, t):
    fl = 1.0 if (int(t * 12) % 3 == 0 and t < WT(128, "Licht") + 0.8) else 0.0

    def fg(c, t):
        k = ease_io(clamp((t - WT(128, "Licht")) / 1.4))
        ui.soul(c, lerp(1420, 500, k), 400 - math.sin(k * math.pi) * 200, 26, "#25e0c8", t)
        ui.soul(c, lerp(500, 1420, k), 400 + math.sin(k * math.pi) * 120, 26, "#ff3b5c", t)
        if 0.45 < k < 0.6:
            glow(c, 960, 400, 700, "#ffffff", 0.9)
    stage(c, t, "hallway", [], kc((S(128), 960, 480, 1.25), (S(129), 960, 440, 1.5)), fg=fg, grade_kind="night")
    grade(c, "dark", fl * 0.7)
    ui.kicker(c, t, WT(128, "drei"), WT(128, "Licht") + 0.5, "03:33", 160, 70, "#ff3b4e", "#0d0b18")


sfx(S(128), "flicker", 0.9)
sfx(WT(128, "Licht"), "swoosh_magic", 1.0)

# -- 129: you wake up in your own bed. your ponytail. your hands.
l129 = mk("lea", 1600, 832, 1.0, -1, "sit", "confused").at(WT(129, "Zopf"), "hairgrab", "happy", 0.3).at(
    WT(129, "Händen"), "facetouch", "joy", 0.3)


@shot(S(129), "flash")
def _(c, t):
    hx, hy = l129.head_world(S(129))
    stage(c, t, "lea_room", [l129], kc((S(129), 1300, 560, 1.2), (WT(129, "Zopf"), hx, hy + 120, 1.9),
                                      (S(130), hx, hy + 100, 2.1)), grade_kind="warm", grade_a=0.6)


sfx(S(129), "birds", 0.6)
sfx(WT(129, "Zopf"), "sparkle", 0.8)

# -- 130: 6:58. steps in the hall.


@shot(S(130))
def _(c, t):
    stage(c, t, "lea_room", [], kc((S(130), 1240, 650, 2.2), (S(131), 1240, 660, 2.5)), blur=12)
    ui.alarm_clock(c, W / 2, H / 2, 1.5, "06:58", t)


# -- 131/132: one. two. three. ... slowly.
l131 = mk("lea", 1600, 832, 1.0, -1, "sit", "worried").at(S(132), expr="soft")


@shot(S(131))
def _(c, t):
    def u(c, t):
        ws = [WT(131, "Eins"), WT(131, "Zwei"), WT(131, "Drei")]
        ui.footprints(c, t, [(w, False) for w in ws], 360, 860, 120, 1.0)
        ui.kicker(c, t, S(132), S(133), "LANGSAM.", 150, 64, "#1b1736", "#ffd23f")
    stage(c, t, "lea_room", [l131], kc((S(131), 1250, 560, 1.15), (S(133), 1350, 540, 1.3)), ui=u, grade_kind="warm",
          grade_a=0.4)


for w in ("Eins", "Zwei", "Drei"):
    sfx(WT(131, w), "step_soft", 0.8)

# -- 133/134: something that never happened before... she KNOCKS.


@shot(S(133))
def _(c, t):
    kn = WT(134, "klopft")
    rattle = math.sin(t * 60) * 4 if (kn <= t < kn + 0.5) else 0

    def bef(c, t):
        c.save()
        c.translate(rattle, 0)
        door(c, -160, 250, 240, 510, open_=0.0)
        c.restore()

    def u(c, t):
        ots_head(c, 1560, 790, 300, "lea", 7, t)
        if t >= kn:
            ui.slam(c, t, kn, "KLOPF", 760, 330, 120, "#ffffff", "#17a394", -8)
            ui.slam(c, t, kn + 0.3, "KLOPF", 900, 480, 120, "#ffffff", "#17a394", 6)
    stage(c, t, "lea_room", [], kc((S(133), 400, 520, 1.3), (S(134), 200, 520, 1.7)), before=bef, ui=u)


sfx(WT(134, "klopft"), "knock", 1.0)
sfx(WT(134, "klopft") + 0.3, "knock", 1.0)

# -- 135: "May I come in?"
m135 = mk("mom", 120, 900, 1.15, 1, "stand", "soft")


@shot(S(135))
def _(c, t):
    k = ease_io(clamp((t - S(135)) / 0.8)) * 0.8

    def bef(c, t):
        door(c, -160, 250, 240, 510, open_=k)

    def u(c, t):
        ui.speech(c, t, S(135), E(135) + 0.4, "MAMA", "Darf ich reinkommen?", 1100, 330, (-1, 1))
    stage(c, t, "lea_room", [m135], kc((S(135), 380, 480, 1.4), (S(136), 360, 470, 1.5)), before=bef, ui=u,
          grade_kind="warm", grade_a=0.5)


# -- 136: pancakes. and your phone. with a new screen.
m136 = mk("mom", 900, 960, 1.05, 1, "hold", "soft")
l136 = mk("lea", 1450, 960, 0.92, -1, "stand", "shock").at(WT(136, "Handy"), expr="happy")


@shot(S(136))
def _(c, t):
    def fg(c, t):
        sk = m136.skeleton(t)
        x = 900 + (sk["hdA"][0] + sk["hdB"][0]) / 2 * 1.05
        y = 960 + (sk["hdA"][1] + sk["hdB"][1]) / 2 * 1.05
        ui.pancakes(c, x, y - 10, 0.8)
        if t > WT(136, "Handy"):
            k = back_out(prog(t, WT(136, "Handy"), 0.3))
            ui.phone(c, x + 150, y - 120, 0.22 * k, 10, ui.scr_lock, t)

    def u(c, t):
        ui.kicker(c, t, WT(136, "neuem"), S(137), "NEUES DISPLAY ✓".replace(" ✓", ""), 150, 54, "#ffffff", "#17a394")
    stage(c, t, "lea_room", [m136, l136], kc((S(136), 1150, 560, 1.25), (S(137), 1150, 560, 1.35)), fg=fg, ui=u,
          grade_kind="warm", grade_a=0.6)


# -- 137: therapist appointment. for me.
m137 = mk("mom", 1250, 840, 1.0, 1, "sit", "sad").at(WT(137, "allein"), expr="soft")
l137 = mk("lea", 1650, 832, 0.95, -1, "sit", "shock").at(WT(137, "mich"), expr="soft")


@shot(S(137))
def _(c, t):
    def u(c, t):
        k = back_out(prog(t, WT(137, "Therapeutin"), 0.35))
        if k > 0:
            c.save()
            c.translate(420, 380)
            c.scale(k, k)
            c.rotate(-4)
            rrect(c, -230, -170, 460, 340, 22, "#ffffff", stroke=INK, sw=7)
            rect(c, -230, -170, 460, 70, "#17a394")
            text(c, "DONNERSTAG", 0, -122, 34, "#ffffff", "Inter-Black")
            text(c, "16:00", 0, 0, 90, "#1b1736", "Inter-Black")
            text(c, "Therapie – für mich", 0, 90, 34, "#17a394", "Inter-Black")
            c.restore()
        ui.speech(c, t, S(137), E(137) + 0.3, "MAMA",
                  "Ich hab einen Termin gemacht. Bei einer Therapeutin. Für mich. Weil ich es allein nicht schaffe.",
                  1300, 280, (-1, 1), maxw=520, size=34)
    stage(c, t, "lea_room", [m137, l137], kc((S(137), 1300, 560, 1.3), (S(138), 1350, 560, 1.4)), ui=u,
          grade_kind="warm", grade_a=0.6)


sfx(WT(137, "Therapeutin"), "pop", 0.8)

# -- 138: and Krüger wants to promote me. because of you.
m138 = mk("mom", 1250, 840, 1.0, 1, "sit", "happy")
l138 = mk("lea", 1650, 832, 0.95, -1, "sit", "shock").at(WT(138, "dir"), expr="proud")


@shot(S(138))
def _(c, t):
    def u(c, t):
        ui.slam(c, t, WT(138, "befördern"), "BEFÖRDERT!", 520, 300, 110, "#ffffff", "#1f7a4c", -6)
        ui.speech(c, t, S(138), E(138) + 0.3, "MAMA", "Und Krüger will mich befördern. Wegen der Präsentation. Wegen dir.",
                  1300, 280, (-1, 1), maxw=520, size=34)
    stage(c, t, "lea_room", [m138, l138], kc((S(138), 1400, 560, 1.4), (S(139), 1450, 540, 1.55)), ui=u,
          grade_kind="warm", grade_a=0.6)


sfx(WT(138, "befördern"), "ding", 0.9)
sfx(WT(138, "dir"), "smug_sting", 0.7)

# -- 139: you're not useless, Lea. you never were.
m139 = mk("mom", 960, 980, 1.0, 1, "hold", "cry")
m139.extra["front_face"] = True


@shot(S(139))
def _(c, t):
    hx, hy = m139.head_world(S(139))

    def u(c, t):
        ui.speech(c, t, S(139), E(139) + 0.5, "MAMA", "Du bist nicht nutzlos, Lea. Du warst es nie.", 1400, 330, (-1, 1),
                  maxw=480)
        k = clamp((t - WT(139, "nutzlos")) / 0.3)
        if k > 0:
            text(c, "NUTZLOS", 480, 900, 110, "#ffffff", "Inter-Black", "center", k, stroke=INK, sw=12)
            k2 = clamp((t - WT(139, "nie")) / 0.3)
            if k2 > 0:
                line(c, 200, 930, 200 + 560 * k2, 830, "#d7263d", 18)
    stage(c, t, "lea_room", [m139], kc((S(139), hx, hy + 80, 2.2), (S(140), hx, hy + 60, 2.5)), ui=u,
          grade_kind="warm", grade_a=0.7)


sfx(WT(139, "nie"), "swipe", 0.8)

# -- 140: then her phone rings. Oma.
m140 = mk("mom", 960, 980, 1.0, 1, "phone_look", "worried")


@shot(S(140))
def _(c, t):
    hx, hy = m140.head_world(S(140))

    def u(c, t):
        vib = math.sin(t * 80) * 6
        ui.phone(c, 1450 + vib, 560, 0.9, 6, lambda c, x, y, w, h, tt: ui.scr_call(c, x, y, w, h, tt), t)
    stage(c, t, "lea_room", [m140], kc((S(140), hx - 100, hy + 160, 1.5)), ui=u)


sfx(S(140) + 0.2, "ringtone", 0.8)

# -- 141: "No, Mom. You don't talk to me like that anymore. And not to my daughter either."
m141 = mk("mom", 820, 980, 1.05, 1, "phone", "determined")
l141 = mk("lea", 1400, 980, 0.92, -1, "stand", "shock").at(WT(141, "Tochter"), expr="happy")


@shot(S(141))
def _(c, t):
    def u(c, t):
        ui.speech(c, t, S(141), E(141) + 0.3, "MAMA", "Nein, Mama. So redest du nicht mehr mit mir. Und auch nicht mit meiner Tochter.",
                  560, 260, (1, 1), maxw=500, size=34)
    stage(c, t, "lea_room", [m141, l141], kc((S(141), 1000, 560, 1.4), (S(142), 1050, 560, 1.55)), ui=u,
          grade_kind="warm", grade_a=0.4)


sfx(WT(141, "Tochter"), "sting_hope", 0.8)

# -- 142: she hangs up. and smiles. a bit shaky. (hug)
m142 = mk("mom", 900, 980, 1.05, 1, "stand", "smile").at(WT(142, "lächelt"), "hug", "soft", 0.5)
m142.tremble(WT(142, "zittrig") - 0.3, E(142) + 0.5, 2)
l142 = mk("lea", 1300, 980, 0.92, -1, "stand", "happy").at(WT(142, "lächelt") + 0.2, "hug", "joy", 0.5)
l142.walk(WT(142, "lächelt"), WT(142, "lächelt") + 0.6, 1150)


@shot(S(142))
def _(c, t):
    def u(c, t):
        if t > WT(142, "lächelt") + 0.6:
            for i in range(6):
                k = ((t - WT(142, "lächelt")) * 0.5 + i / 6) % 1
                text(c, "♥", 900 + i * 60, 400 - 300 * k, 60, "#ff6f96", "Inter-Black", "center", 1 - k)
    stage(c, t, "lea_room", [m142, l142], kc((S(142), 1050, 560, 1.35), (S(143), 1050, 540, 1.6)), ui=u,
          grade_kind="warm", grade_a=1.0)


sfx(S(142), "hangup", 0.7)

# =============================================================== 13. ENDING
m143 = mk("mom", 760, 980, 1.05, 1, "shout", "shout")
l143 = mk("lea", 1300, 980, 0.92, -1, "stand", "worried")


@shot(S(143), "dip")
def _(c, t):
    def u(c, t):
        ui.slam(c, t, WT(143, "Nein"), "NEIN.", 1450, 260, 140, "#ffffff", "#1b1736", 6)
    stage(c, t, "kitchen", [m143, l143], kc((S(143), 1000, 560, 1.25), (S(144), 1000, 560, 1.35)), ui=u)


# -- 144: sometimes she still gets loud. but then she stops. and says: sorry.
m144 = mk("mom", 900, 980, 1.05, 1, "shout", "shout").at(WT(144, "hält"), "stand", "worried", 0.5).at(
    WT(144, "Entschuldigung") - 0.4, "handsout", "sad", 0.4)
l144 = mk("lea", 1350, 980, 0.92, -1, "stand", "worried").at(WT(144, "Entschuldigung"), expr="soft")


@shot(S(144))
def _(c, t):
    def u(c, t):
        ui.speech(c, t, WT(144, "Entschuldigung") - 0.1, E(144) + 0.4, "MAMA", "Entschuldigung.", 600, 280, (1, 1))
        if WT(144, "hält") <= t < WT(144, "Entschuldigung"):
            ui.kicker(c, t, WT(144, "hält"), WT(144, "Entschuldigung"), "STOPP.", 150, 64, "#ffffff", "#d7263d")
    stage(c, t, "kitchen", [m144, l144], kc((S(144), 1100, 560, 1.3), (S(145), 1100, 560, 1.45)), ui=u,
          grade_kind="warm", grade_a=lambda t: clamp((t - WT(144, "hält")) / 1.0))


sfx(WT(144, "hält"), "record_scratch", 0.8)

# -- 145: a new photo in the hallway. you and mom. both laughing.


def new_photo(c, t):
    frame_pic(c, 520, 330, 160, 190, "family2", col="#c99a5b")


@shot(S(145), "dip")
def _(c, t):
    stage(c, t, "hallway", [], kc((S(145), 960, 520, 1.1), (S(145) + 2.0, 470, 440, 2.2), (S(146), 600, 425, 3.4)),
          bg_extra=new_photo, grade_kind="warm", grade_a=0.8, dof=False)


# -- 146: they say you only understand someone after walking in their shoes.
@shot(S(146))
def _(c, t):
    def bef(c, t):
        # sneakers + red heels side by side
        for x, col, heel in ((820, "#f5f5f8", False), (920, "#f5f5f8", False), (1060, "#b3182f", True),
                             (1160, "#b3182f", True)):
            ellipse(c, x, 940, 46, 24, col, stroke=INK, sw=5)
            if heel:
                line(c, x + 34, 940, x + 40, 975, INK, 8)
    stage(c, t, "front", [], kc((S(146), 990, 900, 2.0), (S(147), 990, 920, 2.6)), before=bef, grade_kind="warm",
          grade_a=0.7)


# -- 147: you walked in her whole body.
mm147 = mk("mom", 700, 960, 1.0, 1, "stand", "smile", talk=False)
l147 = mk("lea", 1220, 960, 0.92, -1, "stand", "smile", talk=False)


@shot(S(147))
def _(c, t):
    def fg(c, t):
        k = ease_io(clamp((t - S(147)) / 2.0))
        ui.soul(c, lerp(700, 1220, k), 360 - math.sin(k * math.pi) * 150, 22, "#25e0c8", t, 0.8)
        ui.soul(c, lerp(1220, 700, k), 360 + math.sin(k * math.pi) * 90, 22, "#ff3b5c", t, 0.8)
    stage(c, t, "void", [mm147, l147], kc((S(147), 960, 560, 1.15), (S(148), 960, 560, 1.25)), fg=fg)


# -- 148: pain gets passed on. mother to daughter. on and on.


@shot(S(148))
def _(c, t):
    def u(c, t):
        heads_chain(c, t, [("oma", "rage", "OMA"), ("mom", "angry", "MAMA"), ("lea", "scared", "DU")], 520, 120,
                    [WT(148, "Mutter"), WT(148, "Tochter")])
    stage(c, t, "void", [], kc((S(148), 960, 540, 1.0), (S(149), 960, 540, 1.1)), ui=u)


sfx(WT(148, "Mutter"), "zap", 0.8)
sfx(WT(148, "Tochter"), "zap", 0.9)

# -- 149: until one of them says: it stops with me.


@shot(S(149))
def _(c, t):
    tb = WT(149, "hört")

    def u(c, t):
        heads_chain(c, t, [("oma", "angry", "OMA"), ("mom", "determined", "MAMA"), ("lea", "happy", "DU")], 480, 120,
                    [0, 0], broken_at=1, t_break=tb)
        ui.slam(c, t, tb, "BEI MIR HÖRT ES AUF.", W / 2, 940, 90, "#ffffff", "#17a394", -2)
    stage(c, t, "void", [], kc((S(149), 960, 540, 1.1), (E(149), 960, 540, 1.2)), ui=u)


sfx(WT(149, "hört"), "glass_crack", 0.9)
sfx(WT(149, "hört") + 0.05, "sting_hope", 0.9)

# -- 150: helpline card over a warm hug
m150 = mk("mom", 860, 980, 1.05, 1, "hug", "soft", talk=False)
l150 = mk("lea", 1080, 980, 0.92, -1, "hug", "joy", talk=False)


@shot(S(150), "dip")
def _(c, t):
    stage(c, t, "hallway", [m150, l150], kc((S(150), 960, 560, 1.2), (DUR, 960, 540, 1.35)), blur=8,
          bg_extra=new_photo, grade_kind="warm", grade_a=1.0,
          ui=lambda c, t: ui.helpline(c, t, WT(150, "Kummer") - 0.6))
