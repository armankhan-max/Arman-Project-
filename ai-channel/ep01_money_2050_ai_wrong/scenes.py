"""Visuals for Episode 01: "Your Money in 2050 If We Get AI Wrong".

Every scene function gets (c, x) where x.t is the time inside the scene, x.L(i)/x.E(i) are the start/end of
narrated line i (scene-local seconds), x.dur the scene length. Camera push, HUD, subtitles, transitions and
film finish are added by engine/render.py.
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine"))

from gfx import *  # noqa
import town  # noqa
from town import VPX, VPY, street_y  # noqa

YOU = dict(coat="#b5462f", skin="#8a5a3c", hair="#d9d4cc")          # you, 2050: grey hair, rust coat
KID = dict(coat="#2a7f83", skin="#6b4430", hair=None, beanie="#e57b2e", kid=True)  # your grandson


def you(c, x, y, s, t, **kw):
    d = dict(YOU)
    d.update(kw)
    person(c, x, y, s, t=t, **d)


def kid(c, x, y, s, t, **kw):
    d = dict(KID)
    d.update(kw)
    person(c, x, y, s, t=t, **d)


def dim(c, a, color="#0a0f24"):
    if a > 0.003:
        rect(c, 0, 0, W, H, color, a)


def label(c, x, y, s, a=1.0, size=22, color="#ffffff", face="sans_b", spacing=0.12):
    text(c, s, x, y, size, color, face, "center", a, spacing=spacing, shadow=0.4)


def source(c, s, a=1.0, y=H - 160):
    text(c, s, W / 2, y, 19, "#aab3d6", "sans_r", "center", a, spacing=0.04)


def big_num(c, s, x, y, size, color="#ffffff", a=1.0, face="cond"):
    text(c, s, x, y, size, color, face, "center", a, shadow=0.3)


def bubble(c, x, y, s, a=1.0, size=34, k=1.0):
    if a <= 0.003:
        return
    kk = back_out(k)
    tw = text_w(s, size, "sans_b") + 50
    with xf(c, x, y, kk, alpha=a):
        shadow_rrect(c, -tw / 2, -size * 1.6, tw, size * 2.1, 22, 0.25, 20, 6)
        rrect(c, -tw / 2, -size * 1.6, tw, size * 2.1, 22, "#f6f3ee")
        poly(c, [(-14, size * 0.5 - 2), (0, size * 1.2), (14, size * 0.5 - 2)], "#f6f3ee")
        text(c, s, 0, -size * 0.18, size, "#1b2140", "sans_b")


def flow_dots(c, pts_fn, t, n=18, speed=0.35, color="#ffd27a", r=6, a=1.0, seed=0):
    """Particles moving along a parametric path pts_fn(u) -> (x, y), u in [0, 1]."""
    rng = np.random.default_rng(seed)
    offs = rng.uniform(0, 1, n)
    jit = rng.uniform(-1, 1, (n, 2))
    for i in range(n):
        u = (t * speed + offs[i]) % 1.0
        x, y = pts_fn(u)
        fade = smooth(u / 0.1) * smooth((1 - u) / 0.1)
        glow(c, x + jit[i, 0] * 6, y + jit[i, 1] * 6, r * 3, color, 0.35 * a * fade)
        circle(c, x + jit[i, 0] * 6, y + jit[i, 1] * 6, r, color, a * fade)


def bez(p0, p1, p2):
    def f(u):
        return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
                (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])
    return f


def wallet(c, x, y, s=1.0, rot=0.0, open_=0.0, a=1.0, bills=True):
    with xf(c, x, y, s, rot, a):
        shadow_rrect(c, -170, -110, 340, 220, 26, 0.35, 30, 14)
        if bills:
            for k, col in enumerate(("#cfe3c2", "#d9e8cd", "#e8e0c8")):
                with xf(c, -40 + k * 30, -112 - k * 8, 1.0, -8 + k * 7):
                    rrect(c, -110, -40, 220, 80, 4, col)
                    rrect(c, -100, -30, 200, 60, 3, "#7d9a72", 0.8, stroke=2)
                    text(c, "$", 0, 12, 36, "#5a7a50", "serif_b")
        rrect(c, -170, -110, 340, 220, 26, "#6b3f2a")
        rrect(c, -170, -110, 340, 220, 26, "#000000", 0.0)
        shade_rect(c, -170, -110, 340, 220, linear(0, -110, 0, 110, ["#ffffff", "#000000"], None, [0.10, 0.25]), r=26)
        rrect(c, -150, -90, 300, 180, 18, "#4a2a1c", 0.9, stroke=3)
        # cracks
        poly(c, [(-120, -60), (-96, -42), (-104, -20)], "#2a160e", stroke=3)
        poly(c, [(90, 40), (110, 58), (100, 78)], "#2a160e", stroke=3)
        rrect(c, 60, -30, 110, 60, 14, "#5a3322")
        circle(c, 140, 0, 9, "#c9a46a")


def banknote(c, x, y, s=1.0, rot=0.0, a=1.0, name=None, cursor=0.0):
    with xf(c, x, y, s, rot, a):
        shadow_rrect(c, -330, -150, 660, 300, 10, 0.4, 40, 18)
        rrect(c, -330, -150, 660, 300, 10, "#d7e3c8")
        rrect(c, -310, -130, 620, 260, 8, "#6f8f62", 1, stroke=3)
        circle(c, 0, -6, 84, "#c2d4b0")
        circle(c, 0, -6, 84, "#6f8f62", stroke=3)
        text(c, "100", -250, -78, 48, "#4f6f45", "serif_b", "left")
        text(c, "100", 250, 110, 48, "#4f6f45", "serif_b", "right")
        text(c, "ONE HUNDRED", 0, 104, 22, "#4f6f45", "sans_b", spacing=0.3)
        text(c, "$", 0, 22, 90, "#4f6f45", "serif_b")
        if name is not None:
            text(c, "PAY TO:", -250, 40, 20, "#4f6f45", "sans_b", "left", spacing=0.2)
            line(c, -160, 46, 120, 46, "#4f6f45", 2)
            if name:
                text(c, name, -150, 38, 30, "#1b2140", "serif_i", "left")
            if cursor > 0 and int(cursor * 2.2) % 2 == 0:
                rect(c, -150 + (text_w(name, 30, "serif_i") if name else 0) + 4, 12, 3, 32, "#1b2140")


def jar(c, x, y, fill, t, a=1.0, label_=None, coins=True):
    with xf(c, x, y, 1.0, alpha=a):
        # glass
        rrect(c, -120, -170, 240, 300, 40, "#cfe6ff", 0.10)
        level = 130 - 270 * clamp(fill)
        if fill > 0:
            c.save()
            c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-112, -162, 224, 286), 34, 34))
            rect(c, -120, level, 240, 140 - level + 10, "#e0a93a")
            rng = np.random.default_rng(3)
            for i in range(int(90 * clamp(fill))):
                cx_, cy_ = rng.uniform(-100, 100), rng.uniform(level + 8, 125)
                circle(c, cx_, cy_, 13, "#f2c35b")
                circle(c, cx_, cy_, 9, "#d9a03a", stroke=2)
            c.restore()
        rrect(c, -120, -170, 240, 300, 40, "#dfefff", 0.8, stroke=5)
        rrect(c, -90, -200, 180, 34, 10, "#8a93ad")
        line(c, -80, -120, -80, 60, "#ffffff", 6, 0.35)
        if label_:
            rrect(c, -80, -40, 160, 50, 6, "#f4ecdc")
            text(c, label_, 0, -6, 22, "#1b2140", "sans_b", spacing=0.12)


def coin_drop(c, x, y0, y1, t, period=0.5, a=1.0):
    u = (t % period) / period
    yy = lerp(y0, y1, ease_in(u))
    circle(c, x, yy, 16, "#f2c35b", a)
    circle(c, x, yy, 11, "#d9a03a", a, stroke=2)


def gauge(c, x, y, r, val, vmax=1000, a=1.0, color="#ffd27a"):
    p = P("#2a3a72", a, 30, cap=False)
    c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 150, 240, False, p)
    p2 = P(color, a, 30)
    p2.setStrokeCap(skia.Paint.kButt_Cap)
    c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 150, 240 * clamp(val / vmax), False, p2)
    ang = math.radians(150 + 240 * clamp(val / vmax))
    circle(c, x + math.cos(ang) * r, y + math.sin(ang) * r, 22, "#ffffff", a)


# ====================================================================== scenes
def open_title(c, x):
    t = x.t
    c.drawImage(town.street("dawn", 1.0), 0, 0)
    # the orb rises from behind the building on the hill
    k = ease_io(prog(t, x.L(2) - 0.3, 2.6))
    red = smooth(prog(t, x.L(3), 0.8))
    ox, oy = VPX + 200, lerp(VPY + 10, 300, k)
    if k > 0:
        orb(c, ox, oy, 30 + 10 * k, t, mix("#56c8ff", "#ff4b3e", red), a=k)
    # windows go cold, the town darkens on "just not for you"
    dim(c, 0.38 * red)
    # you, walking into frame
    wk = prog(t, x.L(1) - 0.4, 6.0)
    walking = 1.0 if wk < 1 else 0.0
    you(c, 960, lerp(1150, 990, ease_out(wk)), 2.0, t, walk=walking * (1 - red), cane=True, face=1)
    # title
    a = smooth(prog(t, 0.2, 1.2)) * (1 - smooth(prog(t, x.L(2) - 0.4, 0.8)))
    text(c, "2050", W / 2, 330, 210, "#ffffff", "serif", a=a, shadow=0.5)
    a2 = smooth(prog(t, 2.0, 0.6)) * (1 - smooth(prog(t, x.L(2) - 0.4, 0.8)))
    text(c, "IF WE GET AI WRONG", W / 2, 410, 34, "#ff6b5b", "sans_b", a=a2, spacing=0.32, shadow=0.6)
    # "just not for you"
    a3 = smooth(prog(t, x.L(3), 0.5))
    text(c, "Just not for you.", W / 2, 230, 64, "#ffffff", "serif_i", a=a3 * 0.95, shadow=0.6)


def open_room(c, x):
    t = x.t
    c.drawImage(town.room("dawn"), 0, 0)
    # phone on the table buzzes
    buzz = win(t, 0.9, x.E(1) + 0.3, 0.1)
    jx = math.sin(t * 90) * 3 * buzz
    rrect(c, 820 + jx, 682, 110, 18, 6, "#15182a")
    rrect(c, 826 + jx, 684, 98, 12, 4, mix("#15182a", "#ff6b5b", buzz))
    if buzz > 0:
        glow(c, 875, 690, 120, "#ff6b5b", 0.3 * buzz)
    kn = prog(t, x.L(1) - 0.1, 0.5)
    notif(c, W / 2, 170, 640, "PAYMENT DUE · RENT", "Auto-adjusted overnight: 1,064 credits",
          a=1 - smooth(prog(t, x.L(2) + 0.5, 0.5)), k=kn, icon_col="#e0483e")
    # grandson walks in with the wallet; you stand by the window
    kw = prog(t, x.L(2) - 0.6, 2.2)
    laugh = win(t, x.L(6), x.E(6) + 0.3, 0.2)
    gx = lerp(-80, 700, ease_out(kw))
    kid(c, gx, 862 - abs(math.sin(t * 14)) * 6 * laugh, 2.3, t, walk=1.0 if kw < 1 else 0.0, hold="wallet", face=1)
    you(c, 1120, 862, 2.6, t, face=-1, cane=True)
    # close-up of the wallet
    kc = win(t, x.L(3) - 0.1, x.L(5) - 0.2, 0.3)
    if kc > 0:
        dim(c, 0.55 * kc)
        wallet(c, W / 2, 520, 1.25 * (0.9 + 0.1 * kc), -4, a=kc)
        pill(c, W / 2, 300, "CASH · BACK IN THE TWENTIES", 22, "#f4ecdc", "#1b2140", a=kc)
    # "What was this for?"
    bubble(c, gx + 30, 470, "?", a=win(t, x.L(4) + 0.1, x.E(4) + 0.6, 0.2), size=54,
           k=prog(t, x.L(4) + 0.1, 0.35))
    # the payslip
    kp = win(t, x.L(5) + 1.0, x.E(5) + 0.4, 0.3)
    if kp > 0:
        with xf(c, 0, 0, alpha=kp):
            card(c, 1250, 190, 520, 330)
            text(c, "PAYSLIP", 1290, 250, 22, "#c0392b", "sans_b", "left", spacing=0.2)
            text(c, "MARCH 2026", 1730, 250, 20, "#7d7466", "sans_sb", "right", spacing=0.1)
            line(c, 1290, 270, 1730, 270, "#c9b99a", 1.5)
            for i, (a_, b_) in enumerate((("Hours worked", "160"), ("Gross pay", "$4,350.00"), ("Tax", "−$937.50"))):
                text(c, a_, 1290, 320 + i * 44, 24, "#4d5168", "sans_r", "left")
                text(c, b_, 1730, 320 + i * 44, 24, "#1b2140", "sans_sb", "right")
            line(c, 1290, 440, 1730, 440, "#c9b99a", 1.5)
            text(c, "NET PAY", 1290, 488, 26, "#1b2140", "sans_b", "left", spacing=0.1)
            text(c, "$3,412.50", 1730, 488, 34, "#1b2140", "serif_b", "right")
    bubble(c, gx + 30, 470, "haha", a=laugh, size=34, k=prog(t, x.L(6), 0.35))
    # "never met anyone who earns money from a job"
    kj = win(t, x.L(7) + 0.4, x.E(7) + 0.5, 0.3)
    pill(c, W / 2, 210, "PEOPLE ON THIS STREET WITH A JOB:  0", 26, "#1b2140", "#ffffff", a=kj)
    # "he isn't rich either"
    kb = win(t, x.L(9), x.E(11) + 0.4, 0.3)
    if kb > 0:
        with xf(c, gx + 20, 420, back_out(prog(t, x.L(9), 0.4)), alpha=kb):
            rrect(c, -150, -46, 300, 92, 18, "#1b2140")
            text(c, "HIS BALANCE", 0, -10, 18, "#aab3d6", "sans_b", spacing=0.2)
            text(c, "34 credits", 0, 28, 34, "#ff6b5b", "sans_b")
    # follow the money
    kf = smooth(prog(t, x.L(11), 0.6))
    if kf > 0:
        dim(c, 0.35 * kf)
        text(c, "Follow the money.", W / 2, 560, 84, "#ffffff", "serif_i", a=kf, shadow=0.6)


def street_morning(c, x):
    t = x.t
    c.drawImage(town.street("morning", 1.0), 0, 0)
    # you walk up the street
    k = prog(t, 0.2, 14)
    you(c, lerp(980, 960, k), lerp(1080, 820, ease_out(k)), lerp(2.2, 1.3, ease_out(k)), t, walk=1.0, cane=True,
        face=1)
    # blue screens
    kb = win(t, x.L(2), x.E(3) + 0.4, 0.4)
    if kb > 0:
        glow(c, W / 2, VPY + 160, 900, "#56c8ff", 0.16 * kb * (0.8 + 0.2 * math.sin(t * 3)))
        pill(c, 430, 380, "SCREENS ON", 20, "#1b2140", "#7fd0ff", a=kb)
        pill(c, 1490, 380, "NOBODY LEAVING", 20, "#1b2140", "#7fd0ff", a=kb * smooth(prog(t, x.L(2) + 1.5, 0.4)))
    # payday vs stipend day calendar
    kc = win(t, x.L(4), x.E(5) + 0.3, 0.35)
    if kc > 0:
        with xf(c, 360, 420, 0.9 + 0.1 * ease_out(prog(t, x.L(4), 0.4)), -3, kc):
            card(c, -170, -150, 340, 300)
            rect(c, -170, -150, 340, 70, "#c0392b")
            text(c, "END OF THE MONTH", 0, -104, 22, "#ffffff", "sans_b", spacing=0.12)
            sw = smooth(prog(t, x.L(5), 0.4))
            text(c, "PAYDAY", 0, 20, 52, "#1b2140", "cond", a=1 - sw)
            if sw > 0:
                line(c, -110, 4, lerp(-110, 110, sw), 4, "#e0483e", 6)
                text(c, "STIPEND DAY", 0, 90, 40, "#c0392b", "cond", a=sw)
    # +1,100 on every house
    ks = prog(t, x.L(6) - 0.2, 0.01)
    if ks > 0:
        for i, kk in enumerate((0.3, 0.4, 0.53, 0.7, 0.92)):
            for side in (-1, 1):
                d = prog(t, x.L(6) + 0.12 * i + (0.06 if side > 0 else 0), 0.5)
                xx = VPX + side * (560 * kk + 160 * kk) + (0 if side > 0 else -40 * kk)
                yy = street_y(kk) - 300 * kk - 40 * ease_out(d)
                a_ = smooth(d) * (1 - smooth(prog(t, x.E(7) + 0.2, 0.4)))
                pill(c, xx, yy, "+1,100", 16 + 14 * kk, "#ffd27a", "#1b2140", a=a_, face="sans_k", pad=14)
    # what it covers
    kf = win(t, x.L(7) - 0.1, x.dur, 0.3)
    if kf > 0:
        with xf(c, 0, 0, alpha=kf):
            rrect(c, 1330, 160, 470, 210, 20, "#111a3d", 0.92)
            text(c, "YOUR STIPEND", 1370, 210, 18, "#aab3d6", "sans_b", "left", spacing=0.2)
            text(c, "1,100", 1760, 210, 26, "#ffffff", "sans_b", "right")
            rrect(c, 1370, 240, 390, 34, 8, "#26387a")
            ff = 0.89 * ease_out(prog(t, x.L(7), 1.2))
            rrect(c, 1370, 240, 390 * ff, 34, 8, "#e0483e")
            text(c, "FOOD", 1384, 264, 18, "#ffffff", "sans_b", "left", spacing=0.1)
            text(c, f"LEFT OVER: {int(1100 - 1100 * ff)}", 1370, 330, 22, "#ffd27a", "sans_b", "left", spacing=0.06)


JOBS = [("doc", "PAPERWORK"), ("headset", "CUSTOMER CALLS"), ("code", "CODE"), ("contract", "CONTRACTS"),
        ("stetho", "DIAGNOSES")]


def jobs_taken(c, x):
    t = x.t
    navy_board(c, t)
    ox, oy = 1640, 470
    ko = smooth(prog(t, x.L(1) - 0.4, 0.6))
    orb(c, ox, oy, 46, t, a=ko)
    if ko > 0:
        label(c, ox, oy + 150, "THE MACHINES", ko, 20, "#7fd0ff")
    step = (x.E(0) - x.L(0)) / 5.0
    for i, (ic, lab) in enumerate(JOBS):
        kin = back_out(prog(t, x.L(0) + i * step, 0.45))
        if kin <= 0:
            continue
        x0, y0 = 220 + i * 270, 470
        kf = ease_io(prog(t, x.L(1) + 0.15 * i, 1.0))
        xx, yy = lerp(x0, ox, kf), lerp(y0, oy, kf) - math.sin(math.pi * kf) * 160
        s = kin * (1 - 0.8 * kf)
        a_ = clamp(kin) * (1 - smooth(prog(kf, 0.8, 0.2)))
        with xf(c, xx, yy, s, alpha=a_):
            circle(c, 0, 0, 92, "#26387a")
            icon(c, ic, 0, 0, 1.0, "#ffffff")
        label(c, x0, y0 + 140, lab, a_ * (1 - kf), 20)
        pill(c, x0, y0 - 140, "$$$", 22, "#ffd27a", "#1b2140", a=a_ * (1 - kf) * smooth(prog(t, x.L(2) - 1.0, 0.4)))
    # not the hard jobs
    kh = smooth(prog(t, x.L(2), 0.5))
    if kh > 0:
        for i, ic in enumerate(("wrench", "broom")):
            with xf(c, 520 + i * 260, 470, back_out(prog(t, x.L(2) + 0.1 * i, 0.4))):
                circle(c, 0, 0, 92, "#3b4466")
                icon(c, ic, 0, 0, 1.0, "#cfd5e8")
        label(c, 650, 640, "THE HARD JOBS: STILL HUMAN", kh, 22, "#cfd5e8")
        kw = smooth(prog(t, x.L(2) + 1.3, 0.5))
        label(c, ox, oy - 140, "THE WELL-PAID ONES", kw, 22, "#ffd27a")


def warnings(c, x):
    t = x.t
    if t < x.L(5) - 0.2:
        navy_board(c, t)
        kh = win(t, 0.1, x.L(1) - 0.1, 0.35)
        if kh > 0:
            for i in range(3):
                k_ = ease_out(prog(t, 0.3 + 0.25 * i, 0.6))
                with xf(c, W / 2 + (i - 1) * 60, 560 + (1 - k_) * 300, 1.0, (i - 1) * 6, kh * k_):
                    card(c, -230, -150, 460, 300)
                    for r_ in range(5):
                        line(c, -180, -80 + r_ * 36, 160 - (r_ % 2) * 60, -80 + r_ * 36, "#b9ab95", 6)
            text(c, "Back in the twenties", W / 2, 290, 74, "#ffffff", "serif", a=kh, shadow=0.5)
        # IMF donuts
        kd = win(t, x.L(1), x.L(3) - 0.1, 0.35)
        if kd > 0:
            f1 = 0.40 * ease_out(prog(t, x.L(1) + 1.6, 1.6))
            donut(c, 640, 480, 170, f1, "#ff6b5b", a=kd)
            big_num(c, f"{int(round(f1 * 100))}%", 640, 515, 104, "#ffffff", kd)
            label(c, 640, 730, "OF ALL JOBS ON EARTH", kd, 22)
            label(c, 640, 762, "EXPOSED TO AI", kd, 22, "#ff6b5b")
            k2 = smooth(prog(t, x.L(2), 0.4))
            f2 = 0.60 * ease_out(prog(t, x.L(2) + 0.2, 1.4))
            donut(c, 1280, 480, 170, f2, "#ff6b5b", a=kd * k2)
            big_num(c, f"{int(round(f2 * 100))}%", 1280, 515, 104, "#ffffff", kd * k2)
            label(c, 1280, 730, "IN ADVANCED ECONOMIES", kd * k2, 22)
            label(c, 1280, 762, "EXPOSED TO AI", kd * k2, 22, "#ff6b5b")
            source(c, "Source: International Monetary Fund, January 2024", kd)
        # Goldman Sachs 300 million
        kg = win(t, x.L(3), x.L(4) - 0.1, 0.35)
        if kg > 0:
            n = 300_000_000 * ease_out(prog(t, x.L(3) + 0.3, 3.2))
            big_num(c, fmt_int(n), W / 2, 330, 150, "#ffffff", kg)
            label(c, W / 2, 400, "FULL-TIME JOBS EXPOSED TO AUTOMATION", kg, 24, "#ff6b5b")
            lit = int(300 * ease_out(prog(t, x.L(3) + 0.3, 3.2)))
            for i in range(300):
                cx_, cy_ = 470 + (i % 50) * 20, 480 + (i // 50) * 34
                person_dot = "#ff6b5b" if i < lit else "#3b4c8f"
                circle(c, cx_, cy_ - 8, 5, person_dot, kg)
                rrect(c, cx_ - 5, cy_ - 1, 10, 14, 4, person_dot, kg)
            label(c, W / 2, 720, "EACH FIGURE = 1 MILLION JOBS", kg * 0.8, 18, "#aab3d6")
            source(c, "Source: Goldman Sachs Economics Research, March 2023", kg)
        # the lab chief's warning
        kq = win(t, x.L(4), x.L(5) + 0.1, 0.35)
        if kq > 0:
            news_card(c, W / 2, 500, 1100, "Back in the twenties · May 2025",
                      "Half of all entry-level white-collar jobs could disappear within five years.",
                      "Warning by Anthropic CEO Dario Amodei, reported by Axios", a=kq,
                      t_in=prog(t, x.L(4), 0.6), size=54)
            stamp(c, 1450, 330, "WARNING", t - (x.L(4) + 4.0), "#e0483e", 50, -10, kq)
    else:
        # people go back to work... for a while
        c.drawImage(town.street("morning", 1.0), 0, 0)
        for i in range(9):
            d = (t - x.L(5) + i * 1.7) * 0.07
            kk = 1.0 - (d % 1.0) * 0.75
            side = -1 if i % 2 else 1
            xx = VPX + side * (60 + 40 * kk) * kk * 3
            crowd_person(c, xx, street_y(kk) - 10 * kk, 1.6 * kk, i, t, 1.0, a=smooth((d % 1.0) / 0.1), face=1)
        kn = win(t, x.L(6), x.dur, 0.3)
        good = 1 - smooth(prog(t, x.L(8), 0.4))
        pill(c, W / 2, 300, "NEW JOBS ✓" if good > 0.5 else "FOR A WHILE", 30,
             mix("#e0483e", "#3fa36b", good), "#ffffff", a=kn * smooth(prog(t, x.L(7), 0.4)))
        dim(c, 0.45 * smooth(prog(t, x.L(8), 1.0)))


def gigs(c, x):
    t = x.t
    navy_board(c, t)
    # WEF bars
    kb = win(t, 0.1, x.L(3) - 0.1, 0.35)
    if kb > 0:
        text(c, "The forecasts were hopeful", W / 2, 230, 62, "#ffffff", "serif", a=kb, shadow=0.4)
        g = ease_out(prog(t, x.L(1) + 1.0, 1.8))
        r = ease_out(prog(t, x.L(1) + 4.5, 1.6))
        rrect(c, 360, 380, 1200 * g, 110, 14, "#3fa36b", kb)
        rrect(c, 360, 540, 1200 * (92 / 170) * r, 110, 14, "#e0483e", kb)
        text(c, f"+{int(170 * g)} MILLION NEW JOBS", 390, 450, 40, "#ffffff", "cond", "left", kb * clamp(g * 4))
        text(c, f"−{int(92 * r)} MILLION LOST", 390, 610, 40, "#ffffff", "cond", "left", kb * clamp(r * 4))
        kn = smooth(prog(t, x.L(2), 0.4))
        pill(c, 1380, 610, "NET: +78 MILLION", 30, "#ffd27a", "#1b2140", a=kb * kn)
        source(c, "Source: World Economic Forum, Future of Jobs Report 2025 (forecast to 2030)", kb, y=780)
    # new jobs get copied
    kc = win(t, x.L(3), x.L(6) - 0.1, 0.35)
    if kc > 0:
        line(c, 200, 600, 1720, 600, "#3b4c8f", 4, kc)
        for i, (ic, lab) in enumerate((("pen", "NEW JOB"), ("palette", "NEW JOB"), ("box", "NEW JOB"))):
            t0 = x.L(3) + 0.3 + i * 2.2
            kj = back_out(prog(t, t0, 0.4))
            jx = 420 + i * 520
            if kj > 0:
                with xf(c, jx, 480, kj, alpha=kc):
                    circle(c, 0, 0, 80, "#3fa36b")
                    icon(c, ic, 0, 0, 0.9)
                label(c, jx, 600 - 30, lab, kc * clamp(kj), 18, "#9fe0b8")
            kr = ease_out(prog(t, t0 + 1.2, 0.8))
            if kr > 0:
                with xf(c, jx + lerp(-200, 0, kr), 730, 1.0, alpha=kc * clamp(kr * 2)):
                    circle(c, 0, 0, 70, "#26387a")
                    icon(c, "robot", 0, 0, 0.9, "#7fd0ff")
                label(c, jx, 850, "+ A FEW MONTHS", kc * clamp(kr * 2), 18, "#7fd0ff")
        kl = smooth(prog(t, x.L(5), 0.3))
        if kl > 0:
            with xf(c, W / 2, 270, back_out(prog(t, x.L(5), 0.4)), alpha=kc * kl):
                rrect(c, -260, -60, 520, 120, 18, "#f4ecdc")
                text(c, "$40/hr", -110, 22, 54, "#7d7466", "cond")
                line(c, -190, 0, -30, 0, "#e0483e", 6)
                text(c, "→  $0.40/hr", 110, 22, 54, "#e0483e", "cond")
    # gigs around you
    kg = win(t, x.L(6), x.L(8) - 0.1, 0.35)
    if kg > 0:
        you(c, W / 2, 800, 2.6, t, cane=False, a=kg)
        step = (x.E(7) - x.L(7)) / 4
        for i, (ic, lab) in enumerate((("car", "DRIVING"), ("box", "DELIVERING"), ("pen", "WRITING"),
                                       ("palette", "DESIGNING"))):
            k_ = back_out(prog(t, x.L(7) + i * step, 0.4))
            ang = math.radians(-160 + i * 47)
            xx, yy = W / 2 + math.cos(ang) * 470, 560 + math.sin(ang) * 300
            if k_ > 0:
                with xf(c, xx, yy, k_, alpha=kg):
                    circle(c, 0, 0, 74, "#26387a")
                    icon(c, ic, 0, 0, 0.85)
                label(c, xx, yy + 110, lab, kg * clamp(k_), 18)
    # the invisible bidder
    ka = win(t, x.L(8), x.L(10) - 0.1, 0.35)
    if ka > 0:
        with xf(c, W / 2, 540, 1.0, alpha=ka):
            card(c, -420, -260, 840, 500)
            text(c, "GIG #20931 · LOGO DESIGN", -360, -180, 24, "#c0392b", "sans_b", "left", spacing=0.12)
            line(c, -360, -158, 360, -158, "#c9b99a", 1.5)
            text(c, "You", -360, -80, 36, "#1b2140", "sans_sb", "left")
            text(c, "$25.00", 360, -80, 40, "#1b2140", "serif_b", "right")
            kb2 = smooth(prog(t, x.L(9), 0.4))
            text(c, "Bidder #8812 (model)", -360, 20, 36, "#1b2140", "sans_sb", "left", a=kb2)
            text(c, "$0.003", 360, 20, 40, "#e0483e", "serif_b", "right", a=kb2)
            text(c, "available 24/7 · delivers in 4 seconds", -360, 64, 22, "#7d7466", "sans_r", "left", a=kb2)
        stamp(c, W / 2 + 180, 690, "OUTBID", t - (x.L(9) + 2.0), "#e0483e", 70, -8, ka)
    # income steps down
    ki = win(t, x.L(10), x.dur, 0.35)
    if ki > 0:
        text(c, "YOUR MONTHLY INCOME", 300, 220, 22, "#aab3d6", "sans_b", "left", ki, spacing=0.2)
        steps = [4200, 3900, 3300, 3100, 2400, 2000, 1300, 900, 500, 120, 0]
        p_ = ease_io(prog(t, x.L(10) + 0.3, 4.2))
        nseg = p_ * (len(steps) - 1)
        pts = []
        for i in range(len(steps)):
            if i > nseg + 1:
                break
            xx = 300 + i * 130
            val = steps[i] if i <= nseg else lerp(steps[i - 1], steps[i], nseg - (i - 1))
            yy = 820 - val / 4200 * 520
            if i > 0:
                pts.append((xx, pts[-1][1]))
            pts.append((xx, yy))
        if len(pts) > 1:
            poly(c, pts, "#e0483e", ki, stroke=7)
        cur = lerp(4200, 0, 0) if not pts else (820 - pts[-1][1]) / 520 * 4200
        big_num(c, f"${fmt_int(max(0, cur))}", 1600, 360, 110, "#ff6b5b", ki)
        label(c, 1600, 430, "A FEW DOLLARS AT A TIME", ki * smooth(prog(t, x.L(11), 0.4)), 20, "#ffd27a")


def datacenter_scene(c, x):
    t = x.t
    zoom = ease_io(prog(t, x.L(1) - 0.2, 3.0))
    s = 1.0 + 0.35 * zoom
    fx, fy = 1380, 380
    with xf(c, fx * (1 - s), fy * (1 - s) - 0 * zoom, s):
        c.drawImage(town.wide_town("morning", 1.0), 0, 0)
        datacenter(c, 1380, 472, 1.0, t, 1.0)
        for k, hx in enumerate((200, 700, 1700)):
            p_ = skia.Path()
            p_.moveTo(1380 + (k - 1) * 120, 470)
            p_.quadTo((hx + 1380) / 2, 620, hx, 700)
            c.drawPath(p_, P("#2b3044", 0.7, 3))
        # hum rings
        kr = smooth(prog(t, x.L(2), 0.4))
        for i in range(3):
            u = ((t * 0.5) + i / 3) % 1
            circle(c, 1380, 400, 120 + 280 * u, "#7fd0ff", 0.4 * (1 - u) * kr, stroke=3)
        # money flows up the hill
        kf = smooth(prog(t, x.L(5), 0.8))
        if kf > 0:
            for i, hx in enumerate((120, 420, 760, 1060, 1700)):
                flow_dots(c, bez((hx, 800), ((hx + 1380) / 2, 380), (1380, 410)), t, 10, 0.28, "#ffd27a", 6, kf, i)
        ko = smooth(prog(t, x.L(6), 0.6))
        if ko > 0:
            flow_dots(c, bez((1460, 380), (1700, 200), (2100, 260)), t, 18, 0.4, "#ffd27a", 7, ko, 9)
    kl = win(t, x.L(2), x.L(3) - 0.1, 0.3)
    pill(c, 1380, 160, "NO WINDOWS · RUNS ALL NIGHT", 22, "#1b2140", "#7fd0ff", a=kl)
    ke = win(t, x.L(3), x.L(5) - 0.1, 0.3)
    if ke > 0:
        with xf(c, 0, 0, alpha=ke):
            rrect(c, 140, 170, 560, 340, 22, "#111a3d", 0.94)
            text(c, "EMPLOYEES", 190, 240, 20, "#aab3d6", "sans_b", "left", spacing=0.2)
            text(c, "11", 650, 250, 60, "#ffffff", "cond", "right")
            kk = smooth(prog(t, x.L(4), 0.3))
            text(c, "EARNS PER MONTH", 190, 320, 20, "#aab3d6", "sans_b", "left", kk, spacing=0.2)
            rrect(c, 190, 350, 460 * 0.18 * ease_out(prog(t, x.L(4), 0.8)), 40, 8, "#7d87a8", kk)
            text(c, "THE WHOLE TOWN", 200, 378, 18, "#ffffff", "sans_b", "left", kk)
            rrect(c, 190, 410, 460 * ease_out(prog(t, x.L(4) + 0.4, 1.0)), 40, 8, "#ffd27a", kk)
            text(c, "THIS BUILDING", 200, 438, 18, "#1b2140", "sans_b", "left", kk)
    ko = smooth(prog(t, x.L(6) + 0.6, 0.5))
    pill(c, 1700, 300, "→  WHOEVER OWNS IT", 24, "#ffd27a", "#1b2140", a=ko)


def owners(c, x):
    t = x.t
    navy_board(c, t)
    # workers vs owners
    kw = win(t, 0.0, x.L(3) - 0.1, 0.35)
    if kw > 0:
        with xf(c, 400, 540, 1.0, alpha=kw):
            circle(c, 0, 0, 120, "#26387a")
            icon(c, "robot", 0, 0, 1.4, "#7fd0ff")
        label(c, 400, 720, "THE WORK", kw, 22, "#7fd0ff")
        kx = smooth(prog(t, x.L(1), 0.4))
        for i in range(3):
            crowd_person(c, 1270 + i * 100, 430, 1.7, i + 4, 0, 0, a=kw * kx * (1 - 0.6 * smooth(prog(t, x.L(1) + 2.0, 0.6))))
        label(c, 1370, 480, "WORKERS", kw * kx, 22)
        ko = smooth(prog(t, x.L(2), 0.4))
        with xf(c, 1370, 760, back_out(prog(t, x.L(2), 0.4)), alpha=kw * ko):
            circle(c, 0, -40, 70, "#ffd27a", 0.25)
            icon(c, "bank", 0, -40, 1.2, "#ffd27a")
        label(c, 1370, 860, "OWNERS", kw * ko, 26, "#ffd27a")
        if kx > 0:
            dest = 1 - smooth(prog(t, x.L(1) + 1.6, 0.8))
            if dest > 0.02:
                flow_dots(c, bez((520, 520), (900, 320), (1300, 360)), t, 14, 0.5, "#ffd27a", 6, kw * dest, 1)
            if dest < 0.98:
                flow_dots(c, bez((520, 560), (900, 800), (1300, 720)), t, 22, 0.5, "#ffd27a", 7, kw * (1 - dest), 2)
            if dest < 0.5:
                cross_a = kw * (1 - dest * 2)
                line(c, 1200, 250, 1540, 470, "#e0483e", 9, cross_a)
    # 10% hold 90%
    ks = win(t, x.L(3), x.L(5) - 0.1, 0.35)
    if ks > 0:
        text(c, "Who owned the stocks", W / 2, 210, 60, "#ffffff", "serif", a=ks, shadow=0.4)
        hl = smooth(prog(t, x.L(4) + 0.6, 0.6))
        for i in range(100):
            cx_, cy_ = 420 + (i % 20) * 42, 330 + (i // 20) * 56
            rich = i < 10
            col = mix("#5b6a9a", "#ffd27a", hl) if rich else "#5b6a9a"
            icon(c, "house", cx_, cy_, 0.42, col, ks * clamp(prog(t, x.L(3) + 0.01 * i, 0.3)))
        label(c, 610, 650, "100 AMERICAN HOUSEHOLDS", ks, 18, "#aab3d6")
        kb = ease_out(prog(t, x.L(4) + 1.6, 1.4))
        rrect(c, 1340, 330, 140, 300, 10, "#26387a", ks)
        rrect(c, 1340, 330 + 300 * (1 - 0.9 * kb), 140, 300 * 0.9 * kb, 10, "#ffd27a", ks)
        big_num(c, f"{int(90 * kb)}%", 1600, 460, 96, "#ffd27a", ks)
        label(c, 1600, 510, "OF ALL STOCKS", ks * clamp(kb * 3), 20)
        label(c, 1600, 545, "HELD BY THE RICHEST 10%", ks * clamp(kb * 3), 20, "#ffd27a")
        source(c, "Source: U.S. Federal Reserve, Distributional Financial Accounts (2020s: roughly 87–93%)", ks)
    # labour share sliding
    kl = win(t, x.L(5), x.L(6) - 0.1, 0.35)
    if kl > 0:
        text(c, "Workers' share of U.S. income", W / 2, 210, 56, "#ffffff", "serif", a=kl, shadow=0.4)
        rng = np.random.default_rng(5)
        pts = []
        n = 52
        pp = ease_io(prog(t, x.L(5) + 0.3, 3.0))
        for i in range(int(n * pp) + 1):
            u = i / n
            v = 64 - 7 * u ** 1.4 + rng.normal(0, 0.45)
            pts.append((360 + u * 1200, 820 - (v - 50) * 30))
        line(c, 360, 820, 1560, 820, "#3b4c8f", 3, kl)
        if len(pts) > 1:
            poly(c, pts, "#ff6b5b", kl, stroke=6)
        text(c, "≈64%", 340, 820 - 14 * 30 - 20, 30, "#ffffff", "sans_b", "right", kl)
        text(c, "1970", 360, 870, 22, "#aab3d6", "sans_sb", "center", kl)
        text(c, "2020s", 1560, 870, 22, "#aab3d6", "sans_sb", "center", kl)
        if pp > 0.95:
            text(c, "≈57%", 1590, 820 - 7 * 30 + 10, 30, "#ff6b5b", "sans_b", "left", kl)
        source(c, "Source: U.S. Bureau of Labor Statistics, labor share, nonfarm business sector (approximate)", kl,
               y=940)
    # four trillion
    kt = win(t, x.L(6), x.L(8) - 0.1, 0.35)
    if kt > 0:
        n = 4e12 * ease_out(prog(t, x.L(6) + 1.2, 2.4))
        big_num(c, "$" + fmt_int(n), W / 2, 560, 140, "#ffd27a", kt)
        label(c, W / 2, 640, "ONE CHIP COMPANY'S MARKET VALUE", kt, 24)
        pill(c, W / 2, 380, "JULY 2025 · FIRST COMPANY IN HISTORY", 24, "#e0483e", "#ffffff",
             a=kt * smooth(prog(t, x.L(7), 0.4)))
        source(c, "Nvidia became the first public company valued at $4 trillion, July 2025", kt)
    # the permanent line
    kp = win(t, x.L(8), x.dur, 0.35)
    if kp > 0:
        k_ = ease_io(prog(t, x.L(9), 1.6))
        for i in range(6):
            house(c, 230 + i * 120, 760, 100, 110, body="#5b6a9a", roof="#2a3460", win="#7fd0ff", win_a=0.5, seed=i)
        for i in range(2):
            house(c, 1250 + i * 300, 760, 240, 300, body=mix("#5b6a9a", "#c9a24a", 0.6), roof="#5a4020",
                  win="#ffd27a", win_a=1.0, seed=i + 9)
        rect(c, 0, 760, W, 8, "#3b4c8f", kp)
        glow(c, 1080, 520, 380 * k_, "#ff4b3e", 0.35 * k_)
        line(c, 1080, 300, 1080, 300 + 560 * k_, "#ff6b5b", 8, kp)
        label(c, 600, 840, "EVERYBODY ELSE", kp, 22)
        label(c, 1520, 840, "OWNERS", kp, 22, "#ffd27a")
        stamp(c, 1080, 220, "PERMANENT", t - (x.L(9) + 2.2), "#e0483e", 60, -6, kp)


def rent(c, x):
    t = x.t
    navy_board(c, t, "#0e1430", "#1a2350")
    kp = win(t, 0.0, x.L(6) - 0.1, 0.4)
    if kp > 0:
        phone(c, W / 2, 560, 1.15, kp)
        with xf(c, W / 2, 560, 1.15, alpha=kp):
            text(c, "RENT · TODAY", 0, -200, 20, "#aab3d6", "sans_b", spacing=0.2)
            # price changes every morning; later converges to the max you can pay
            if t < x.L(5):
                v = 1000 + int(40 * math.sin(t * 2.3) + 25 * math.sin(t * 5.1))
                v = int(v / 3) * 3
            else:
                v = 1032
            col = "#ffffff" if t < x.L(5) else "#ff6b5b"
            text(c, fmt_int(v), 0, -110, 86, col, "cond")
            text(c, "credits / month", 0, -66, 20, "#aab3d6", "sans_r")
            ka = smooth(prog(t, x.L(2), 0.4))
            if ka > 0:
                for i in range(6):
                    yy = -10 + ((t * 120 + i * 60) % 330)
                    line(c, -120, yy, 120, yy, "#56c8ff", 2, 0.4 * ka)
                text(c, "PRICED BY ALGORITHM", 0, 40, 18, "#7fd0ff", "sans_b", a=ka, spacing=0.12)
            ks = smooth(prog(t, x.L(3), 0.4))
            rrect(c, -125, 80, 250, 70, 12, "#1b2650", ks)
            text(c, "YOUR STIPEND", -110, 110, 14, "#aab3d6", "sans_b", "left", ks, spacing=0.15)
            text(c, "1,100", 110, 134, 26, "#ffffff", "sans_b", "right", ks)
            km = smooth(prog(t, x.L(4), 0.4))
            rrect(c, -125, 160, 250, 70, 12, "#3a1d2f", km)
            text(c, "MOST YOU CAN PAY", -110, 190, 14, "#ffb3ab", "sans_b", "left", km, spacing=0.15)
            text(c, "1,032", 110, 214, 26, "#ff6b5b", "sans_b", "right", km)
        stamp(c, W / 2 + 330, 420, "MATCHED", t - x.L(5) - 0.2, "#e0483e", 56, 8, kp)
    # everything priced that way
    ke = win(t, x.L(6), x.L(7) - 0.1, 0.35)
    if ke > 0:
        step = (x.E(6) - x.L(6) - 1.5) / 3
        for i, (ic, lab, a_, b_) in enumerate((("cart", "GROCERIES", "41", "63"), ("shield", "INSURANCE", "88", "140"),
                                              ("car", "THE BUS", "2", "5"))):
            k_ = back_out(prog(t, x.L(6) + 1.3 + i * step, 0.4))
            xx = 480 + i * 480
            if k_ <= 0:
                continue
            with xf(c, xx, 520, k_, alpha=ke):
                card(c, -170, -200, 340, 400)
                circle(c, 0, -90, 66, "#1b2140")
                icon(c, ic, 0, -90, 0.8)
                text(c, lab, 0, 20, 24, "#1b2140", "sans_b", spacing=0.12)
                text(c, "YOUR PRICE", 0, 80, 16, "#7d7466", "sans_b", spacing=0.2)
                text(c, b_, 0, 150, 60, "#e0483e", "cond")
    kc = win(t, x.L(7), x.dur, 0.35)
    if kc > 0:
        with xf(c, 0, 0, alpha=kc):
            text(c, "WHAT IT COSTS", 620, 380, 26, "#aab3d6", "sans_b", spacing=0.15)
            big_num(c, "12", 620, 600, 220, "#7d87a8")
            ka = smooth(prog(t, x.L(8), 0.4))
            text(c, "WHAT YOU CAN BEAR", 1300, 380, 26, "#ff6b5b", "sans_b", a=ka, spacing=0.15)
            big_num(c, "87", 1300, 600, 220, "#ff6b5b", ka)


def rent_fact(c, x):
    t = x.t
    navy_board(c, t)
    ka = win(t, 0.0, x.dur, 0.35)
    slide = ease_io(prog(t, x.L(4), 0.6))
    news_card(c, W / 2 - 160 * slide, 470, 1100, "Back in the twenties · August 2024",
              "The U.S. Justice Department sued RealPage, a company whose software helped landlords set rents.",
              "Antitrust lawsuit: U.S. Department of Justice v. RealPage, Inc.", a=ka, t_in=prog(t, x.L(1) - 0.6, 0.7),
              size=50)
    kc = win(t, x.L(2), x.dur, 0.3)
    pill(c, W / 2 - 160 * slide, 800, "THE CHARGE: HELPING LANDLORDS PUSH RENTS UP TOGETHER", 22, "#1b2140", "#ffd27a",
         a=kc)
    stamp(c, 1420 - 160 * slide, 300, "LAWSUIT", t - x.L(3), "#e0483e", 64, -10, ka * (1 - slide))
    stamp(c, 1520, 300, "STANDARD PRACTICE", t - x.L(4) - 0.4, "#56c8ff", 54, -8, ka)


def savings(c, x):
    t = x.t
    navy_board(c, t)
    kj = win(t, 0.0, x.L(3) - 0.1, 0.35)
    if kj > 0:
        fill = 0.08 + 0.62 * ease_io(prog(t, 0.4, x.L(2)))
        jar(c, W / 2, 600, fill, t, kj, "SAVINGS")
        if t < x.L(2):
            coin_drop(c, W / 2 + 10, 250, 600 - 270 * fill + 140, t, 0.45, kj)
        text(c, "A careful little pile", W / 2, 240, 60, "#ffffff", "serif_i", a=kj * smooth(prog(t, x.L(1), 0.5)))
    kt = win(t, x.L(3), x.L(7) - 0.1, 0.35)
    if kt > 0:
        text(c, "What machines can't make", W / 2, 220, 58, "#ffffff", "serif", a=kt, shadow=0.4)
        step = (x.E(4) - x.L(4)) / 4
        for i, (ic, lab, up) in enumerate((("land", "LAND", "+340%"), ("drop", "WATER", "+210%"),
                                            ("bolt", "POWER", "+180%"), ("server", "THE BUILDING", "+900%"))):
            k_ = back_out(prog(t, x.L(4) + i * step, 0.4))
            xx = 390 + i * 380
            if k_ <= 0:
                continue
            with xf(c, xx, 520, k_, alpha=kt):
                circle(c, 0, 0, 110, "#26387a")
                icon(c, ic, 0, 0, 1.3, "#ffd27a")
            label(c, xx, 690, lab, kt * clamp(k_), 22)
            pill(c, xx, 360, up, 22, "#3fa36b", "#ffffff", a=kt * smooth(prog(t, x.L(4) + i * step + 0.4, 0.3)))
            stamp(c, xx, 520, "OWNED", t - (x.L(5) + 0.15 * i), "#ffd27a", 40, -12, kt)
        kx = smooth(prog(t, x.L(6), 0.4))
        if kx > 0:
            jar(c, W / 2, 900, 0.3, t, kt * kx * 0.0)
            pill(c, W / 2, 830, "YOUR SAVINGS ACCOUNT:  NOT ON THIS LIST", 24, "#e0483e", "#ffffff", a=kt * kx)
    kc = win(t, x.L(7), x.dur, 0.35)
    if kc > 0:
        p_ = ease_io(prog(t, x.L(7), 3.0))
        line(c, 300, 820, 1620, 820, "#3b4c8f", 3, kc)
        pts_a, pts_c = [], []
        for i in range(int(60 * p_) + 1):
            u = i / 60
            pts_a.append((300 + u * 1320, 820 - 520 * u ** 2.2 - 20 * u))
            pts_c.append((300 + u * 1320, 780))
        if len(pts_a) > 1:
            fillp = path(pts_a + pts_c[::-1])
            pp = P("#ffd27a", 0.12 * kc)
            c.drawPath(fillp, pp)
            poly(c, pts_a, "#ffd27a", kc, stroke=7)
            poly(c, pts_c, "#9aa0b2", kc, stroke=7)
        text(c, "2026", 300, 870, 22, "#aab3d6", "sans_sb", "center", kc)
        text(c, "2050", 1620, 870, 22, "#aab3d6", "sans_sb", "center", kc)
        if p_ > 0.9:
            text(c, "THINGS WORTH OWNING", 1600, 250, 24, "#ffd27a", "sans_b", "right", kc, spacing=0.1)
            text(c, "YOUR CASH", 1600, 760, 24, "#cfd5e8", "sans_b", "right", kc, spacing=0.1)
        text(c, "Illustration of the 2050 scenario, not a forecast", W / 2, 960, 18, "#7d87a8", "sans_r", "center",
             kc)


def pension(c, x):
    t = x.t
    navy_board(c, t)
    kp = win(t, 0.0, x.L(4) - 0.1, 0.35)
    if kp > 0:
        text(c, "The pension promise", W / 2, 200, 60, "#ffffff", "serif", a=kp, shadow=0.4)
        tilt = smooth(prog(t, x.L(3), 0.8))
        with xf(c, W / 2, 560, 1.0, 14 * tilt, kp):
            rrect(c, -330, -20, 660, 26, 8, "#7d87a8")
            you(c, 0, -20, 1.6, t)
        for i in range(4):
            gone = smooth(prog(t, x.L(2) + 0.45 * i, 0.5)) if i > 0 else 0
            crowd_person(c, W / 2 - 270 + i * 180, 790 + 100 * tilt * (i / 3), 1.5, i + 20, 0, 0, a=kp * (1 - gone))
            line(c, W / 2 - 270 + i * 180, 640 + 40 * tilt * (i / 3) * 0, W / 2 - 270 + i * 180, 580 + 60 * tilt * (i / 3),
                 "#cfd5e8", 6, kp * (1 - gone) * 0.6)
        label(c, W / 2, 900, "YOUNG WORKERS PAY FOR OLD ONES", kp * (1 - tilt), 22)
        kg = smooth(prog(t, x.L(3), 0.4))
        if kg > 0:
            lev = 1 - ease_out(prog(t, x.L(3), 1.2))
            rrect(c, 1560, 380, 120, 360, 16, "#26387a", kp * kg)
            rrect(c, 1560, 380 + 360 * (1 - lev), 120, 360 * lev, 16, "#3fa36b", kp * kg)
            label(c, 1620, 790, "PENSION FUND", kp * kg, 20)
            label(c, 1620, 350, "EMPTY" if lev < 0.05 else "", kp * kg, 22, "#ff6b5b")
    kb = win(t, x.L(4), x.dur, 0.35)
    if kb > 0:
        with xf(c, 0, 0, alpha=kb):
            rect(c, 260, 160, 1400, 720, "#5a4038")
            vgrad(c, 280, 180, 1360, 680, "#2f4a3c", "#26402f")
            text(c, "HISTORY · UNIT 7", 330, 260, 30, "#e6e2d0", "sans_b", "left", spacing=0.2)
            line(c, 330, 280, 900, 280, "#e6e2d0", 2, 0.6)
            ks = smooth(prog(t, x.L(5), 0.6))
            text(c, "salary", 330, 450, 110, "#ffffff", "serif_i", "left", ks)
            text(c, "(n.) money paid regularly for doing a job.", 330, 530, 38, "#e6e2d0", "serif", "left", ks)
            text(c, "In use c. 1800 – 2040.", 330, 600, 38, "#e6e2d0", "serif", "left",
                 ks * smooth(prog(t, x.L(5) + 1.0, 0.5)))
            stamp(c, 1400, 470, "OBSOLETE", t - (x.L(5) + 1.6), "#ff6b5b", 60, -10, 1.0)


def subscribe_mid(c, x):
    t = x.t
    c.drawImage(town.street("noon", 0.6), 0, 0)
    dim(c, 0.35)
    orb(c, W / 2, 330, 40, t, a=smooth(prog(t, 0.2, 0.8)))
    k = smooth(prog(t, x.L(3) - 0.4, 0.3))
    pressed = smooth(prog(t, x.L(3) + 0.35, 0.15))
    s = 1.0 - 0.06 * win(t, x.L(3) + 0.3, x.L(3) + 0.5, 0.08)
    with xf(c, W / 2, 620, s * back_out(prog(t, x.L(2), 0.5)), alpha=smooth(prog(t, x.L(2), 0.3))):
        col = mix("#e0483e", "#4b5270", pressed)
        rrect(c, -230, -56, 460, 112, 56, col)
        text(c, "SUBSCRIBED" if pressed > 0.5 else "SUBSCRIBE", 0, 16, 40, "#ffffff", "sans_k", spacing=0.08)
    if k > 0:
        cx_ = lerp(W / 2 + 420, W / 2 + 60, ease_out(k))
        cy_ = lerp(860, 640, ease_out(k))
        poly(c, [(cx_, cy_), (cx_ + 34, cy_ + 50), (cx_ + 14, cy_ + 48), (cx_ + 26, cy_ + 76), (cx_ + 16, cy_ + 80),
                 (cx_ + 4, cy_ + 52), (cx_ - 10, cy_ + 64)], "#ffffff")


def score(c, x):
    t = x.t
    navy_board(c, t)
    kg = win(t, 0.0, x.L(4) - 0.1, 0.35)
    val = 612
    if t > x.L(5):
        val = lerp(612, 548, ease_out(prog(t, x.L(5) + 0.4, 1.2)))
    if kg > 0:
        gauge(c, W / 2, 600, 250, 612 * ease_out(prog(t, 0.3, 1.5)), a=kg)
        big_num(c, str(int(612 * ease_out(prog(t, 0.3, 1.5)))), W / 2, 640, 140, "#ffffff", kg)
        label(c, W / 2, 700, "YOUR NUMBER", kg, 22)
        kn = smooth(prog(t, x.L(1), 0.4))
        pill(c, W / 2, 230, "NOT A CREDIT SCORE", 26, "#1b2140", "#ffffff", a=kg * kn * (1 - smooth(prog(t, x.L(1) + 1.2, 0.3))))
        pill(c, W / 2, 230, "SOMETHING BIGGER", 26, "#e0483e", "#ffffff", a=kg * smooth(prog(t, x.L(1) + 1.2, 0.3)))
        kd = smooth(prog(t, x.L(2), 0.5))
        if kd > 0:
            for i, (ic, sx_, sy_) in enumerate((("cart", 300, 380), ("speech", 260, 700), ("search", 1660, 520))):
                with xf(c, sx_, sy_, 1.0, alpha=kg * kd):
                    circle(c, 0, 0, 70, "#26387a")
                    icon(c, ic, 0, 0, 0.9)
                flow_dots(c, bez((sx_, sy_), ((sx_ + W / 2) / 2, sy_ - 120), (W / 2, 560)), t, 10, 0.6, "#7fd0ff", 5,
                          kg * kd, i + 3)
        label(c, W / 2, 330, "THEN IT DECIDES WHAT YOU'RE WORTH", kg * win(t, x.L(3), x.L(4), 0.3), 24, "#ffd27a")
    kdoor = win(t, x.L(4), x.L(8) - 0.1, 0.35)
    if kdoor > 0:
        gauge(c, W / 2, 470, 170, val, a=kdoor, color=mix("#ffd27a", "#e0483e", prog(t, x.L(5), 1)))
        big_num(c, str(int(val)), W / 2, 500, 100, mix("#ffffff", "#ff6b5b", prog(t, x.L(5), 1)), kdoor)
        for i, (ic, lab, need) in enumerate((("bank", "LENDER", 600), ("shield", "INSURER", 580),
                                             ("house", "LANDLORD", 560))):
            k_ = back_out(prog(t, x.L(4) + 0.8 * i, 0.4))
            xx = 520 + i * 440
            if k_ <= 0:
                continue
            with xf(c, xx, 820, k_, alpha=kdoor):
                rrect(c, -150, -90, 300, 180, 16, "#26387a")
                icon(c, ic, -80, 0, 0.8)
                text(c, lab, 30, -8, 24, "#ffffff", "sans_b", "left")
                text(c, f"needs {need}+", 30, 30, 20, "#aab3d6", "sans_r", "left")
            if val < need:
                stamp(c, xx + 110, 712, "DENIED", t - (x.L(5) + 1.0 + 0.3 * i), "#e0483e", 34, -10, kdoor)
        kw = win(t, x.L(6), x.L(8), 0.3)
        if kw > 0:
            with xf(c, 1540, 300, 1.0, alpha=kdoor * kw):
                rrect(c, -230, -80, 460, 170, 16, "#f4ecdc")
                text(c, "Why did my number drop?", -200, -26, 24, "#1b2140", "sans_sb", "left")
                k2 = smooth(prog(t, x.L(7), 0.3))
                text(c, "Model decision.", -200, 24, 26, "#e0483e", "sans_b", "left", k2)
                text(c, "No explanation available.", -200, 60, 22, "#7d7466", "sans_r", "left", k2)
    ke = win(t, x.L(8), x.dur, 0.35)
    if ke > 0:
        with xf(c, 0, 0, alpha=ke):
            rect(c, 560, 700, 800, 24, "#5a4038")
            rect(c, 600, 724, 20, 180, "#4a3430")
            rect(c, 1300, 724, 20, 180, "#4a3430")
            rrect(c, 880, 520, 160, 180, 18, "#3b4466")
            rect(c, 940, 700, 40, 10, "#3b4466")
            pill(c, W / 2, 380, "NEXT AVAILABLE HUMAN:  NONE", 30, "#e0483e", "#ffffff",
                 a=smooth(prog(t, x.L(9), 0.4)))


def helpline(c, x):
    t = x.t
    navy_board(c, t, "#0e1430", "#1a2350")
    kp = win(t, 0.0, x.L(1) - 0.1, 0.35) + win(t, x.L(3), x.dur, 0.35)
    if kp > 0:
        phone(c, W / 2, 560, 1.15, kp)
        with xf(c, W / 2, 560, 1.15, alpha=kp):
            circle(c, 0, -170, 54, "#26387a")
            icon(c, "robot", 0, -170, 0.8, "#7fd0ff")
            text(c, "Customer Service", 0, -80, 26, "#ffffff", "sans_sb")
            text(c, "AI agent · 00:" + f"{int(t * 3) % 60:02d}", 0, -46, 20, "#aab3d6", "sans_r")
            for i in range(24):
                h_ = 10 + 40 * abs(math.sin(t * 6 + i * 0.7)) * abs(math.sin(i * 1.3))
                rrect(c, -120 + i * 10.5, 30 - h_ / 2, 6, h_, 3, "#7fd0ff")
            kh = smooth(prog(t, x.L(3) + 0.5, 0.4))
            rrect(c, -120, 140, 240, 64, 32, "#3b4466", kh)
            text(c, "TALK TO A HUMAN", 0, 180, 18, "#8a93ad", "sans_b", a=kh, spacing=0.1)
            text(c, "unavailable", 0, 232, 18, "#ff6b5b", "sans_sb", a=kh)
    kc = win(t, x.L(1), x.L(3) - 0.1, 0.35)
    if kc > 0:
        news_card(c, W / 2, 330, 1150, "Back in the twenties · February 2024",
                  "A payments company said its AI assistant was doing the work of 700 customer service agents.",
                  "Klarna, company announcement", a=kc, t_in=prog(t, x.L(1), 0.6), size=46)
        lit = ease_out(prog(t, x.L(1) + 3.5, 3.0))
        for i in range(700):
            cx_, cy_ = 300 + (i % 70) * 19, 640 + (i // 70) * 24
            on = i / 700 < lit
            circle(c, cx_, cy_, 6, "#e0483e" if on else "#5b6a9a", kc)
        label(c, W / 2, 920, "700 JOBS · ONE AI ASSISTANT", kc * lit, 22, "#ff6b5b")
        pill(c, W / 2, 580, "IN ITS FIRST MONTH", 22, "#ffd27a", "#1b2140", a=kc * smooth(prog(t, x.L(2), 0.3)))


def other_town(c, x):
    t = x.t
    c.drawImage(town.river("dusk"), 0, 0)
    # you and your grandson, from behind
    ka = 1 - smooth(prog(t, x.L(5) - 0.3, 0.4)) + smooth(prog(t, x.L(8), 0.4))
    ka = clamp(ka)
    you(c, 300, 1010, 2.2, t, face=1, a=ka)
    kid(c, 400, 1010, 2.0, t, face=1, a=ka)
    # dividend day across the river
    kd = smooth(prog(t, x.L(3), 0.8))
    if kd > 0:
        rng = np.random.default_rng(7)
        for i in range(40):
            u = ((t * 0.15) + rng.uniform()) % 1
            cx_ = rng.uniform(1020, 1880)
            cy_ = 630 - u * 380
            glow(c, cx_, cy_, 24, "#ffd27a", 0.4 * kd * (1 - u))
            circle(c, cx_, cy_, 6, "#ffd27a", kd * (1 - u))
        glow(c, 1450, 600, 600, "#ffd27a", 0.18 * kd)
        pill(c, 1450, 330, "DIVIDEND DAY", 28, "#ffd27a", "#1b2140", a=kd * smooth(prog(t, x.L(4), 0.4)) *
             (1 - smooth(prog(t, x.L(5) - 0.3, 0.3))))
    # the 2021 proposal
    kc = win(t, x.L(5), x.L(8) - 0.1, 0.35)
    if kc > 0:
        dim(c, 0.5 * kc)
        news_card(c, W / 2, 470, 1150, "Back in the twenties · March 2021",
                  "An AI lab chief proposed a fund giving every adult a yearly share of big companies and land.",
                  "Sam Altman, “Moore’s Law for Everything” (the American Equity Fund idea)", a=kc,
                  t_in=prog(t, x.L(5) + 0.3, 0.6), size=50)
        pill(c, W / 2, 790, "PAID OUT EVERY YEAR", 24, "#ffd27a", "#1b2140", a=kc * smooth(prog(t, x.L(7), 0.3)))
    kl = win(t, x.L(8), x.L(10) + 0.2, 0.3)
    pill(c, 1450, 330, "LISTENED", 30, "#ffd27a", "#1b2140", a=kl)
    pill(c, 520, 560, "ARGUED", 30, "#26387a", "#cfd5e8", a=kl * smooth(prog(t, x.L(9), 0.3)))
    kw = smooth(prog(t, x.L(11), 0.6))
    if kw > 0:
        dim(c, 0.45 * kw)
        text(c, "The difference was a decision.", W / 2, 420, 60, "#ffffff", "serif", a=kw, shadow=0.6)
        k2 = smooth(prog(t, x.L(12), 0.5))
        text(c, "Who owns them.", W / 2, 560, 110, "#ffd27a", "serif_i", a=k2, shadow=0.6)


def ending(c, x):
    t = x.t
    c.drawImage(town.street("night", 0.8), 0, 0)
    moon(c, 1600, 180, 46, 1.0)
    # bench
    rect(c, 640, 900, 640, 22, "#4a3430")
    rect(c, 640, 830, 640, 16, "#4a3430")
    rect(c, 670, 922, 16, 80, "#3a2a28")
    rect(c, 1230, 922, 16, 80, "#3a2a28")
    you(c, 820, 1000, 2.4, t, sit=True, face=1)
    kid(c, 1080, 1000, 2.1, t, sit=True, face=-1, hold="wallet")
    bubble(c, 1060, 640, "Why didn't you do anything?", a=win(t, x.L(1), x.E(1) + 0.8, 0.25), size=32,
           k=prog(t, x.L(1), 0.35))
    for i, (wd, xx, yy) in enumerate((("busy", 560, 520), ("far away", 820, 440), ("science fiction", 640, 330))):
        k_ = win(t, x.L(3 + i), x.L(6) - 0.2, 0.3)
        if k_ > 0:
            with xf(c, xx, yy, 0.9 + 0.1 * back_out(prog(t, x.L(3 + i), 0.4)), alpha=k_ * 0.9):
                tw = text_w(wd, 34, "serif_i") + 60
                rrect(c, -tw / 2, -46, tw, 80, 40, "#e9ecf5", 0.92)
                text(c, wd, 0, 8, 34, "#1b2140", "serif_i")
            circle(c, 760 + i * 10, 640 - i * 30, 10 - i * 2, "#e9ecf5", k_ * 0.8)
    # the flood vignette
    kf = win(t, x.L(6), x.dur, 0.4)
    if kf > 0:
        dim(c, 0.5 * kf)
        with xf(c, W / 2, 480, 0.95 + 0.05 * kf, alpha=kf):
            rrect(c, -420, -250, 840, 500, 20, "#e9ecf5")
            c.save()
            c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-400, -230, 800, 460), 14, 14))
            vgrad(c, -400, -230, 800, 460, "#6d7da0", "#b8c2d2")
            for i in range(4):
                house(c, -330 + i * 170, 120, 110, 120, body=HOUSE_COLS[i], roof=ROOF_COLS[i % 4], win="#ffd27a",
                      win_a=0.6, seed=i)
                kb = ease_out(prog(t, x.L(6) + 0.6 + i * 0.5, 0.8))
                if kb > 0:
                    rect(c, -330 + i * 170 - 30, 160 - 170 * kb, 12, 170 * kb, "#7a5a3a")
            lv = 0.5 + 0.5 * ease_io(prog(t, x.L(6), 6.5))
            yy = 230 - 200 * lv
            pts = [(-400, 240)] + [(xx, yy + 6 * math.sin(xx * 0.03 + t * 3)) for xx in range(-400, 410, 20)] + [(400, 240)]
            poly(c, pts, "#3f6fa8", 0.85)
            c.restore()


def not_yet(c, x):
    t = x.t
    navy_board(c, t, "#121a40", "#22306a")
    k1 = win(t, 0.0, x.L(2) - 0.1, 0.3)
    if k1 > 0:
        flip = smooth(prog(t, x.L(1) - 0.1, 0.25))
        with xf(c, W / 2, 560, 1.0, sy=abs(1 - 2 * flip) if flip < 1 else 1.0, alpha=k1):
            card(c, -320, -260, 640, 520)
            rect(c, -320, -260, 640, 110, "#e0483e")
            text(c, "YEAR", 0, -192, 30, "#ffffff", "sans_b", spacing=0.3)
            if flip < 0.5:
                text(c, "2050", 0, 120, 220, "#1b2140", "serif")
            else:
                text(c, "NOW", 0, 120, 220, "#e0483e", "serif_b")
    k2 = win(t, x.L(2), x.L(5) - 0.1, 0.3)
    if k2 > 0:
        items = ["IMF · 40% of jobs exposed", "Goldman Sachs · 300 million jobs", "WEF · 92 million jobs lost",
                 "DOJ · algorithm-set rents", "Klarna · AI did 700 jobs", "Fed · top 10% own ~90% of stocks"]
        for i, s in enumerate(items):
            k_ = ease_out(prog(t, x.L(2) + 0.3 + 0.25 * i, 0.5))
            yy = 270 + i * 100
            with xf(c, W / 2, yy + (1 - k_) * 40, 1.0, alpha=k2 * k_):
                rrect(c, -420, -38, 840, 76, 12, "#f4ecdc")
                text(c, s, -380, 12, 28, "#1b2140", "sans_sb", "left")
                ck = prog(t, x.L(4) + 0.15 * i, 0.3)
                if ck > 0:
                    circle(c, 370, 0, 24, "#3fa36b", ck)
                    poly(c, [(358, 0), (367, 10), (384, -10)], "#ffffff", ck, stroke=5)
        label(c, W / 2, 200, "EVERY WARNING WAS REAL", k2, 26, "#ff6b5b")
    k3 = win(t, x.L(5), x.L(8) - 0.1, 0.3)
    if k3 > 0:
        for i, (ic, lab) in enumerate((("book", "LEARN"), ("share", "OWN"), ("ballot", "VOTE"))):
            k_ = back_out(prog(t, x.L(5 + i), 0.45))
            xx = 520 + i * 440
            if k_ > 0:
                with xf(c, xx, 500, k_, alpha=k3):
                    glow(c, 0, 0, 240, "#ffd27a", 0.2)
                    circle(c, 0, 0, 130, "#26387a")
                    icon(c, ic, 0, 0, 1.6, "#ffd27a")
                big_num(c, lab, xx, 740, 70, "#ffffff", k3 * clamp(k_))
        label(c, 1400, 820, "EVEN A SMALL PIECE", k3 * smooth(prog(t, x.L(6) + 1.0, 0.3)), 20, "#ffd27a")
    k4 = win(t, x.L(8), x.dur, 0.35)
    if k4 > 0:
        banknote(c, W / 2, 520, 1.3, -2, k4 * ease_out(prog(t, x.L(8), 0.6)), name="", cursor=t)
        label(c, W / 2, 860, "WHOSE NAME IS ON IT?", k4 * smooth(prog(t, x.L(9) + 1.0, 0.4)), 30, "#ffd27a")


def outro(c, x):
    t = x.t
    c.drawImage(town.street("night", 0.8), 0, 0)
    moon(c, 1600, 180, 46, 1.0)
    ks = win(t, 0.2, x.L(2) - 0.2, 0.3)
    if ks > 0:
        dim(c, 0.3 * ks)
        pressed = smooth(prog(t, x.L(1) + 1.2, 0.15))
        with xf(c, W / 2, 540, back_out(prog(t, 0.2, 0.5)), alpha=ks):
            rrect(c, -230, -56, 460, 112, 56, mix("#e0483e", "#4b5270", pressed))
            text(c, "SUBSCRIBED" if pressed > 0.5 else "SUBSCRIBE", 0, 16, 40, "#ffffff", "sans_k", spacing=0.08)
        text(c, "So the answer is: everybody's.", W / 2, 380, 56, "#ffffff", "serif_i", a=ks, shadow=0.5)
    kw = smooth(prog(t, x.L(2), 0.5))
    if kw > 0:
        dim(c, 0.55 * kw)
        op = ease_io(prog(t, x.L(2) + 0.8, 0.8))
        rise = ease_io(prog(t, x.L(4), 2.2))
        wallet(c, W / 2, 760 + 160 * rise, 1.4, 0, a=kw * (1 - rise), bills=False)
        if op > 0:
            ny = lerp(700, 420, rise) - 80 * op
            light = smooth(prog(t, x.L(4) + 0.6, 1.5))
            glow(c, W / 2, ny - 260, 700, "#ffe3a8", 0.45 * light)
            banknote(c, W / 2, ny, lerp(0.7, 1.05, rise), lerp(-6, 0, rise), kw * op)
            glow(c, W / 2, ny, 500, "#ffe3a8", 0.25 * light)
        kt = smooth(prog(t, x.L(5), 0.6))
        text(c, "To him, it is.", W / 2, 900, 60, "#ffffff", "serif_i", a=kt * (1 - smooth(prog(t, x.dur - 1.2, 1.0))),
             shadow=0.6)
    dim(c, smooth(prog(t, x.dur - 1.0, 1.0)), "#000000")


SCENE_FUNCS = dict(open_title=open_title, open_room=open_room, street_morning=street_morning, jobs_taken=jobs_taken,
                   warnings=warnings, gigs=gigs, datacenter=datacenter_scene, owners=owners, rent=rent, rent_fact=rent_fact,
                   savings=savings, pension=pension, subscribe_mid=subscribe_mid, score=score, helpline=helpline,
                   other_town=other_town, ending=ending, not_yet=not_yet, outro=outro)

# camera push per scene: (start scale, end scale, focus x, focus y)
CAMERA = dict(open_title=(1.0, 1.08, 960, 560), open_room=(1.0, 1.05, 900, 700), street_morning=(1.0, 1.1, 960, 560),
              datacenter=(1.0, 1.0, 960, 540), other_town=(1.0, 1.06, 1300, 600), ending=(1.0, 1.06, 960, 800),
              outro=(1.0, 1.04, 960, 600))
DEFAULT_CAMERA = (1.0, 1.035, 960, 540)
