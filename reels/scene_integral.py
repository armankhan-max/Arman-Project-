"""Visuals for 'The Integral and the +C'. Synced to the voice timeline T."""
import math

import numpy as np

from gfx import (CX, CY, Particles, arrow, caption, clamp, dashed, dot, draw_tex, ease_io,
                 ease_out, glow_spot, lerp, lerp2, pulse, ramp, ring, smooth, tex_points, window)

INT = r"$\int\ dx$"
DDX = r"$\frac{d}{dx}$"
ONEX = r"$\frac{1}{x}$"
LNX = r"$\ln|x|$"
LN = r"$\ln$"
PC = r"$+\ C$"
F1 = r"$\int x^{n}\,dx\ =\ \frac{x^{n+1}}{n+1}$"
F3 = r"$\int x^{-1}\,dx\ =\ \frac{x^{0}}{0}$"
NM1 = r"$n = -1$"
ORIG = r"$\frac{d}{dx}\,(\ln x)\ =\ \frac{1}{x}$"
EX = r"$e^{x}$"

BUILD = [("b0", r"$0$", r"$C$", 70), ("b1", r"$2$", r"$2x$", 78),
         ("b2", r"$2x$", r"$x^{2}$", 88), ("b3", r"$3x^{2}$", r"$x^{3}$", 110)]
GHOSTS = [r"$7$", r"$-3$", r"$\pi$", r"$12$", r"$\sqrt{2}$", r"$\frac{1}{2}$", r"$-9$", r"$e$"]


def kf(t, keys):
    """keyframes [(time, value)] with ease in/out; value may be number or tuple."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            s = ease_io((t - t0) / max(1e-6, t1 - t0))
            if isinstance(v0, tuple):
                return tuple(lerp(a, b, s) for a, b in zip(v0, v1))
            return lerp(v0, v1, s)
    return keys[-1][1]


class Scene:
    def __init__(self, T, total):
        self.T, self.total = T, total
        S = lambda k: T[k][0]
        E = lambda k: T[k][1]
        self.S, self.E = S, E
        self.f3_parts = Particles(tex_points(F3, 700, 5), seed=5, speed=70)
        self.ex_parts = Particles(tex_points(EX, 300, 6), seed=6, speed=60)
        self.R = (1270, 560)
        rng = np.random.default_rng(11)
        self.ghost_off = []
        for j in range(len(GHOSTS)):
            ang = 2 * math.pi * j / len(GHOSTS) + rng.uniform(-0.3, 0.3)
            d = rng.uniform(170, 240)
            self.ghost_off.append((d * math.cos(ang), d * math.sin(ang) * 0.8,
                                   30 * math.cos(ang), 24 * math.sin(ang)))
        # main integral node keyframes
        self.ipos = [(S("intro"), (CX, CY)), (S("contrast") + 0.2, (CX, CY)),
                     (S("contrast") + 1.4, (1220, CY)), (S("wherever"), (1220, CY)),
                     (S("wherever") + 1.2, (620, 560)), (S("oneday"), (620, 560)),
                     (S("oneday") + 1.4, (640, 560)), (S("touch") - 0.2, (640, 560)),
                     (S("touch") + 1.2, (1010, 560)), (S("whole"), (1010, 560)),
                     (S("whole") + 0.8, (1270, 560))]
        self.irad = [(S("intro"), 230), (S("contrast") + 0.2, 230), (S("contrast") + 1.4, 165),
                     (S("wherever"), 165), (S("wherever") + 1.2, 118), (S("oneday"), 118),
                     (S("oneday") + 1.4, 132), (S("touch"), 132), (S("touch") + 1.2, 110)]

    # ------------------------------------------------------------------
    def camera(self, t):
        S, E = self.S, self.E
        z = 1.0 + 0.012 * math.sin(t * 0.21) + 0.07 * ramp(t, S("life1"), self.total)
        shake = 0.0
        b = S("broke")
        if b + 0.2 < t < b + 1.4:
            shake = 7 * (1 - (t - b - 0.2) / 1.2)
        dx = shake * math.sin(t * 61.0)
        dy = shake * math.cos(t * 47.0)
        return z, dx, dy

    def draw(self, ctx, t):
        S, E = self.S, self.E
        T = self.T
        # ---------------- global fade
        fade_end = 1 - ramp(t, self.total - 2.4, self.total - 0.6)

        # ---------------- d/dx (contrast)
        a_d = window(t, S("contrast") + 0.4, S("wherever") + 0.9, 0.8, 0.9) * 0.45
        ring(ctx, 640, CY, 150, a_d, 2.4, progress=ramp(t, S("contrast") + 0.4, S("contrast") + 1.4),
             glow=0.3)
        draw_tex(ctx, DDX, 640, CY, 68, a_d)

        # ---------------- the integral node
        p = kf(t, self.ipos)
        r = kf(t, self.irad)
        a_i = ramp(t, S("intro") - 0.4, S("intro") + 0.8)
        a_i *= 1 - 0.55 * ramp(t, S("broke") + 0.4, S("apart") + 1.0) * (1 - ramp(t, S("touch") - 0.6, S("touch") + 0.6))
        a_i *= 1 - ramp(t, S("whole") + 0.2, S("whole") + 1.0)
        # flicker while broken
        if S("broke") + 0.3 < t < S("touch"):
            n = math.sin(t * 37) * math.sin(t * 13.3)
            a_i *= 0.75 + 0.25 * (1 if n > -0.6 else 0.2)
        prog = ramp(t, S("intro") + 0.6, S("intro") + 2.4)
        spread = ramp(t, S("broke") + 0.3, E("apart")) * (1 - ramp(t, S("touch") - 0.6, S("touch") + 0.8))
        bump = (pulse(t, S("name"), 0.9) + pulse(t, S("contrast") + 2.6, 0.7) +
                sum(pulse(t, S(k) + 0.7, 0.5) * 0.6 for k, *_ in BUILD) + pulse(t, S("touch") + 1.2, 0.7))
        rr = r * (1 + 0.05 * bump)
        glow_spot(ctx, p[0], p[1], rr * 2.1, a_i * (0.9 + 1.2 * bump))
        if spread > 0.01:
            ring(ctx, p[0], p[1], rr, a_i, 3.0, glow=0.5 + bump, gaps=7, gap_spread=spread)
        else:
            ring(ctx, p[0], p[1], rr, a_i, 3.0, progress=prog, glow=0.5 + bump)
        draw_tex(ctx, INT, p[0], p[1], rr * 0.54, a_i * (1 - 0.35 * spread), glow=0.25 + 0.6 * bump)

        # ---------------- build steps
        R = self.R
        build_out = 1 - ramp(t, S("oneday") - 0.2, S("oneday") + 1.0)
        glow_spot(ctx, R[0], R[1], 260, window(t, S("wherever") + 0.8, S("oneday") + 1.0, 1.0, 1.0) * 1.2)
        for i, (k, old, new, size) in enumerate(BUILD):
            s0 = S(k)
            nxt = S(BUILD[i + 1][0]) if i + 1 < len(BUILD) else None
            # old (broken) piece
            a_old = window(t, s0 - 0.15, s0 + 1.1, 0.3, 0.35) * 0.55
            draw_tex(ctx, old, R[0], R[1], size * 0.62, a_old * build_out)
            # travelling spark from node to R
            u = (t - (s0 + 0.2)) / 0.55
            if 0 <= u <= 1:
                q = lerp2((p[0] + r, p[1]), (R[0] - 70, R[1]), ease_io(u))
                dot(ctx, q[0], q[1], 3.5, build_out, glow=True)
            # new (built) piece
            a_new = ramp(t, s0 + 0.8, s0 + 1.2) * build_out
            grow = ease_out((t - s0 - 0.8) / 0.5)
            if nxt is not None:
                # retire to the history row
                mv = ramp(t, nxt - 0.1, nxt + 0.6)
                pos = lerp2(R, (1020 + i * 150, 330), mv)
                sz = lerp(size, 44, mv)
                draw_tex(ctx, new, pos[0], pos[1], sz * (0.85 + 0.15 * grow), a_new * lerp(1, 0.35, mv),
                         glow=0.5 * (1 - mv) + 0.6 * pulse(t, s0 + 0.8, 0.6))
            else:
                draw_tex(ctx, new, R[0], R[1], size * (0.85 + 0.15 * grow), a_new,
                         glow=0.5 + 0.8 * pulse(t, s0 + 0.8, 0.7))
        # + C mark
        mark_t = S("mark") + 0.72 * (E("mark") - S("mark"))
        a_pc = ramp(t, mark_t - 0.2, mark_t + 0.6) * build_out
        draw_tex(ctx, PC, R[0] + 175, R[1] + 4, 64, a_pc * 0.75, glow=0.6 + 0.8 * pulse(t, mark_t, 0.9))
        # lost constants (ghosts) drifting away from +C
        for j, g in enumerate(GHOSTS):
            st = S("lost") + 0.25 * j
            u = (t - st) / 4.0
            if 0 <= u <= 1:
                ox, oy, vx, vy = self.ghost_off[j]
                gx = R[0] + 175 + ox * 0.8 + vx * u * 3
                gy = R[1] + oy * 0.8 + vy * u * 3
                draw_tex(ctx, g, gx, gy, 38, 0.32 * math.sin(math.pi * u) * build_out)

        # ---------------- 1/x node
        o_in = ramp(t, S("oneday") + 0.6, S("oneday") + 2.4)
        opos = kf(t, [(S("oneday") + 0.6, (2150, 560)), (S("oneday") + 2.4, (1270, 560)),
                      (S("whole") + 0.6, (1270, 560)), (S("whole") + 2.2, (CX, CY))])
        orad = kf(t, [(S("whole") + 0.6, 132), (S("whole") + 2.2, 190)])
        obump = pulse(t, S("onex"), 0.8) + pulse(t, S("whole") + 0.2, 1.0) * 1.4 + pulse(t, S("piece") + 0.5, 0.9) * 0.6
        a_o = o_in * (1 - 0.55 * ramp(t, S("life1") + 0.5, S("life2") + 1.0) * (1 - ramp(t, S("life4") - 0.3, S("life4") + 0.8)))
        a_ring_o = a_o * (1 - ramp(t, S("life3") + 0.4, S("life3") + 1.6) * 0.0)
        oprog = ramp(t, S("oneday") + 1.2, S("oneday") + 2.8)
        glow_spot(ctx, opos[0], opos[1], orad * 2.2, a_o * (0.8 + 1.4 * obump))
        ring(ctx, opos[0], opos[1], orad * (1 + 0.05 * obump), a_ring_o, 3.0, progress=oprog,
             glow=0.5 + obump)
        morph = ramp(t, S("whole") + 0.1, S("whole") + 0.9)
        lab_fade = 1 - ramp(t, S("life3") + 0.2, S("life3") + 1.4)
        draw_tex(ctx, ONEX, opos[0], opos[1], orad * 0.62, a_o * (1 - morph), glow=0.3 + obump * 0.5)
        draw_tex(ctx, LNX, opos[0], opos[1], orad * 0.5, a_o * morph * lab_fade,
                 glow=0.3 + obump * 0.6)

        # ---------------- the formula & its breaking
        fy = 205
        a_f1 = window(t, S("formula") + 0.3, S("answer") + 1.4, 0.8, 0.7)
        draw_tex(ctx, F1, CX, fy, 58, a_f1 * 0.9, glow=0.2)
        a_f3 = ramp(t, S("answer") + 1.0, S("answer") + 1.8) * (1 - ramp(t, S("broke") + 0.2, S("broke") + 0.5))
        if S("answer") + 1.8 < t < S("broke") + 0.5:  # nervous flicker
            a_f3 *= 0.75 + 0.25 * math.sin(t * 29)
        draw_tex(ctx, F3, CX, fy, 58, a_f3 * 0.95, glow=0.35)
        self.f3_parts.draw(ctx, CX, fy, 58 / 120, t - (S("broke") + 0.3), 2.6, 0.9)
        a_nm = window(t, S("nminus") + 0.1, S("broke") + 0.4, 0.5, 0.4)
        draw_tex(ctx, NM1, CX, fy + 105, 40, a_nm * 0.7)
        # connector integral -> 1/x while trying
        a_con = window(t, S("formula") + 0.2, S("broke") + 0.6, 0.6, 0.4) * 0.45
        dashed(ctx, (p[0] + r + 12, p[1]), (opos[0] - 132 - 12, opos[1]), a_con,
               progress=ramp(t, S("formula") + 0.2, S("formula") + 1.2), offset=-t * 20)

        # powers that are NOT its parent
        for j, pw in enumerate([r"$x^{2}$", r"$x^{3}$", r"$x^{4}$", r"$x^{5}$"]):
            st = S("notpower") + 0.3 + 0.3 * j
            u = (t - st) / 2.6
            if 0 <= u <= 1:
                ang = -2.3 + j * 0.55
                d = 220 + 60 * u
                draw_tex(ctx, pw, 1270 + d * math.cos(ang), 560 + d * math.sin(ang), 40,
                         0.4 * math.sin(math.pi * u))

        # ---------------- ln returns
        LNP = (CX - 40, 250)
        a_lnspot = window(t, S("remember") + 0.5, S("whole") + 1.0, 1.2, 0.8)
        glow_spot(ctx, LNP[0], LNP[1], 170, a_lnspot * (1.2 + 1.5 * pulse(t, S("ln"), 1.0)))
        lnmove = ramp(t, S("whole"), S("whole") + 0.9)
        lnpos = lerp2(LNP, (1270, 560), lnmove)
        a_ln = ramp(t, S("ln") - 0.1, S("ln") + 0.5) * (1 - lnmove)
        draw_tex(ctx, LN, lnpos[0], lnpos[1], 92, a_ln, glow=0.6 + 1.2 * pulse(t, S("ln"), 1.0))
        # ghost of e^x (callback)
        exp_ = (LNP[0] - 360, LNP[1] + 10)
        a_ex = window(t, S("defeated") + 0.3, S("defeated") + 2.0, 0.6, 0.25) * 0.5
        ring(ctx, exp_[0], exp_[1], 78, a_ex, 2.2, glow=0.3)
        draw_tex(ctx, EX, exp_[0], exp_[1], 60, a_ex)
        self.ex_parts.draw(ctx, exp_[0], exp_[1], 60 / 120, t - (S("defeated") + 1.75), 2.2, 0.6)
        dashed(ctx, (LNP[0] - 50, LNP[1]), (exp_[0] + 85, exp_[1]), a_ex * 0.8,
               progress=ramp(t, S("defeated") + 0.3, S("defeated") + 0.9))
        # origin link ln -> 1/x
        a_or = window(t, S("origin") + 0.3, S("whole") + 0.8, 0.6, 0.6)
        q0, q1 = (LNP[0] + 30, LNP[1] + 45), (1270 - 95, 560 - 95)
        dashed(ctx, q0, q1, a_or * 0.5, progress=ramp(t, S("origin") + 0.3, S("origin") + 1.4), offset=-t * 25)
        ang = math.atan2(q1[1] - q0[1], q1[0] - q0[0])
        mid = lerp2(q0, q1, 0.5)
        caption(ctx, "ORIGIN", mid[0] + 24, mid[1] - 28, 21, a_or * 0.8 * ramp(t, S("origin") + 1.0, S("origin") + 1.6),
                spacing=0.3, weight="SemiBold", angle=ang)
        draw_tex(ctx, ORIG, CX, 92, 38, window(t, S("origin") + 1.0, S("whole") + 1.0, 0.8, 0.8) * 0.75)
        # touch spark
        u = (t - (S("touch") + 1.0)) / 0.6
        if 0 <= u <= 1:
            q = lerp2((p[0] + 110, p[1]), (1270 - 132, 560), ease_io(u))
            dot(ctx, q[0], q[1], 4, 1, glow=True)
        if S("whole") < t < S("whole") + 2.5:
            glow_spot(ctx, 1270 if t < S("whole") + 0.6 else opos[0], opos[1], 420,
                      1.8 * pulse(t, S("whole") + 0.2, 1.6))

        # ---------------- + C (forever)
        pc_a = ramp(t, S("notfully") + 0.3, S("notfully") + 1.1)
        go_c = ramp(t, S("life3") + 0.3, S("life3") + 2.0)
        pcpos = lerp2((CX + 345, CY + 4), (CX, CY + 4), go_c)
        pcsize = lerp(78, 120, go_c)
        pcglow = 0.5 + 1.0 * pulse(t, S("always") + 0.4, 1.0) + 0.4 * go_c + 0.6 * ramp(t, S("life4"), E("life4"))
        hb = 0.04 * math.sin(t * 2.4) * pc_a
        draw_tex(ctx, PC, pcpos[0], pcpos[1], pcsize * (1 + hb), pc_a * lerp(0.7, 1.0, go_c), glow=pcglow)
        # floating lost constants during the lesson
        for j, g in enumerate(GHOSTS):
            st = S("life1") + 0.6 * j
            u = (t - st) / 6.0
            if 0 <= u <= 1:
                ox, oy, vx, vy = self.ghost_off[j]
                draw_tex(ctx, g, CX + ox * 1.75 + vx * u * 2, CY + oy * 1.75 + vy * u * 2 - 30 * u, 34,
                         0.22 * math.sin(math.pi * u))
        # final ring completes around +C
        a_fr = ramp(t, S("life4") - 0.3, S("life4") + 0.4)
        glow_spot(ctx, CX, CY, 520, a_fr * (0.6 + 1.2 * ramp(t, S("life4"), E("life4") + 0.6)))
        return fade_end

    def end_card(self, ctx, t):
        a = window(t, self.total - 3.6, self.total - 0.3, 1.0, 0.8)
        caption(ctx, self.card, CX, 880, 19, a * 0.75, spacing=0.9, weight="SemiBold")

    # ------------------------------------------------------------------
    def sfx(self):
        S, E = self.S, self.E
        ev = [(S("intro") + 0.5, "whoosh"), (S("name") - 0.05, "impact"),
              (S("contrast") + 0.4, "whoosh_soft"), (S("wherever") + 0.6, "whoosh_soft")]
        for k, *_ in BUILD:
            ev += [(S(k) + 0.2, "tick"), (S(k) + 0.8, "chime")]
        mark_t = S("mark") + 0.72 * (E("mark") - S("mark"))
        ev += [(mark_t, "chime_low"), (S("oneday") + 0.6, "whoosh"), (S("onex"), "impact_soft"),
               (S("answer") + 1.0, "tick"), (S("broke") + 0.25, "glitch"), (S("broke") + 0.3, "impact"),
               (S("ln") - 0.05, "impact"), (S("defeated") + 1.75, "dissolve"),
               (S("touch") + 1.0, "tick"), (S("whole") + 0.15, "shimmer"),
               (S("notfully") + 0.3, "chime_low"), (S("life4"), "swell")]
        return ev

    def music(self):
        """intensity keyframes for the ambient score (0..1)."""
        S, E = self.S, self.E
        return [(0, 0.35), (S("name"), 0.55), (S("oneday"), 0.6), (S("broke") + 0.2, 0.75),
                (S("broke") + 0.35, 0.08), (S("remember"), 0.15), (S("ln"), 0.55),
                (S("whole"), 0.85), (S("notfully"), 0.3), (S("life1"), 0.6),
                (E("life4"), 0.9), (self.total, 0.0)]
