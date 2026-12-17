"""Visuals for 'The Matrix and the Eigenvector'. A = [[1,2],[2,1]]:
eigenvector (1,1) with lambda=3, eigenvector (1,-1) with lambda=-1."""
import math

import numpy as np

from gfx import (CX, CY, Particles, arrow, caption, clamp, dashed, dot, draw_tex, ease_io,
                 ease_out, glow_spot, lerp, lerp2, line, pulse, ramp, ring, smooth, window)

A = np.array([[1.0, 2.0], [2.0, 1.0]])
I = np.eye(2)
A2 = A @ A
A3 = A2 @ A
OX, OY = CX, 610
NODE = (300, 225)
V1 = np.array([1.0, 1.0]) * 0.85
V2 = np.array([1.0, -1.0]) * 0.95


def mlerp(M0, M1, s):
    return M0 * (1 - s) + M1 * s


class Scene:
    def __init__(self, T, total):
        self.T, self.total = T, total
        self.S = lambda k: T[k][0]
        self.E = lambda k: T[k][1]
        angs = [12, 62, 100, 160, 198, 250, 285, 338]
        self.vs = [np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) * 1.55 for a in angs]
        rng = np.random.default_rng(4)
        self.ws = []
        for j in range(16):
            a = rng.uniform(0, 2 * math.pi)
            if min(abs(((a - b + math.pi) % (2 * math.pi)) - math.pi) for b in
                   (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4)) < 0.2:
                a += 0.4
            self.ws.append(np.array([math.cos(a), math.sin(a)]) * rng.uniform(0.9, 1.7))

    # ---------------------------------------------------------------- state
    def osc(self, t):
        S = self.S
        if t < S("world"):
            return 0.0
        s = 0.5 - 0.5 * math.cos(2 * math.pi * (t - S("world") - 0.4) / 4.2)
        s *= ramp(t, S("world"), S("world") + 0.4)
        return s * (1 - ramp(t, S("q2"), S("q2") + 1.4))

    def state(self, t):
        """current transform matrix and unit length (px)."""
        S, E = self.S, self.E
        u = 100.0
        if t < S("noone"):
            M = mlerp(I, A, ease_io((t - S("some") - 0.3) / max(0.5, E("some") - S("some") - 0.3)))
        elif t < S("oneday"):
            M = mlerp(A, I, ramp(t, S("noone"), E("noone")))
        elif t < S("again"):
            M = mlerp(I, A, ramp(t, E("atouch") + 0.1, E("atouch") + 1.7))
        elif t < S("another") - 0.9:
            a1, b1 = S("again") + 0.2, S("again") + 1.3
            a2, b2 = S("again") + 1.5, E("again") + 0.9
            if t < a2:
                M = mlerp(A, A2, ramp(t, a1, b1))
                u = lerp(100, 42, ramp(t, a1, b1))
            else:
                M = mlerp(A2, A3, ramp(t, a2, b2))
                u = lerp(42, 15, ramp(t, a2, b2))
        elif t < S("world"):
            r = ramp(t, S("another") - 0.9, S("another") + 0.1)
            if r < 1:
                M = mlerp(A3, I, r)
                u = lerp(15, 100, r)
            else:
                M = mlerp(I, A, ramp(t, E("another") - 0.9, E("another") + 0.7))
        else:
            M = mlerp(I, A, self.osc(t)) if t < S("q2") + 1.4 else I
            if S("q2") < t < S("q2") + 1.4:
                M = mlerp(I, A, self.osc(t))
        return M, u

    def scr(self, v, M, u):
        w = M @ v
        return (OX + w[0] * u, OY - w[1] * u)

    def camera(self, t):
        z = 1.0 + 0.01 * math.sin(t * 0.23) + 0.05 * ramp(t, self.S("world"), self.total)
        return z, 0.0, 0.0

    # ---------------------------------------------------------------- draw
    def draw_matrix(self, ctx, x, y, s, alpha, glow=0.0):
        ent = [["1", "2"], ["2", "1"]]
        for i in range(2):
            for j in range(2):
                draw_tex(ctx, f"${ent[i][j]}$", x + (j - 0.5) * 0.95 * s, y + (i - 0.5) * 0.78 * s, 0.62 * s,
                         alpha, glow=glow)
        for sgn in (-1, 1):
            bx = x + sgn * 0.98 * s
            h = 0.78 * s
            line(ctx, (bx, y - h), (bx, y + h), alpha * 0.9, 2.2)
            line(ctx, (bx, y - h), (bx - sgn * 0.14 * s, y - h), alpha * 0.9, 2.2)
            line(ctx, (bx, y + h), (bx - sgn * 0.14 * s, y + h), alpha * 0.9, 2.2)

    def grid(self, ctx, M, u, alpha):
        if alpha <= 0.003:
            return
        span = 14 if u > 30 else 40
        for k in range(-span, span + 1):
            a = alpha * (2.0 if k == 0 else 1.0)
            p = self.scr(np.array([k, -span * 1.0]), M, u)
            q = self.scr(np.array([k, span * 1.0]), M, u)
            line(ctx, p, q, a, 1.2)
            p = self.scr(np.array([-span * 1.0, k]), M, u)
            q = self.scr(np.array([span * 1.0, k]), M, u)
            line(ctx, p, q, a, 1.2)

    def span(self, ctx, d, alpha, t):
        d = d / np.linalg.norm(d)
        p = (OX - d[0] * 1400, OY + d[1] * 1400)
        q = (OX + d[0] * 1400, OY - d[1] * 1400)
        dashed(ctx, p, q, alpha, offset=-t * 30)

    def draw(self, ctx, t):
        S, E = self.S, self.E
        M, u = self.state(t)
        keep = 1 - ramp(t, self.total - 2.4, self.total - 0.6)

        # grid
        a_grid = 0.075 * ramp(t, S("touch"), S("touch") + 1.5) * (1 - 0.6 * ramp(t, S("world"), S("world") + 1.5)) \
            * (1 - ramp(t, S("q2"), S("q2") + 1.5) * 0.7)
        self.grid(ctx, M, u, a_grid)
        dot(ctx, OX, OY, 3.5, 0.6 * ramp(t, S("touch"), S("touch") + 1))

        # ---- the matrix node
        intro_p = ramp(t, S("intro") + 0.4, S("intro") + 2.2)
        mv = ramp(t, S("touch") - 0.1, S("touch") + 1.3)
        pos = lerp2((CX, CY), NODE, mv)
        r = lerp(230, 112, mv)
        applies = [S("some") + 0.3, E("atouch") + 0.1, S("again") + 0.2, S("again") + 1.5, E("another") - 0.9]
        bump = pulse(t, S("name"), 0.9) + sum(pulse(t, a - 0.5, 0.6) for a in applies)
        if t > S("world"):
            bump += 0.5 * max(0, math.sin(2 * math.pi * (t - S("world") - 0.4) / 4.2)) * (1 - ramp(t, S("q2"), S("q2") + 1))
        a_n = ramp(t, S("intro"), S("intro") + 1.0) * (1 - 0.5 * ramp(t, S("q2"), S("q2") + 1.5))
        rr = r * (1 + 0.05 * bump)
        glow_spot(ctx, pos[0], pos[1], rr * 2.1, a_n * (0.9 + 1.2 * bump))
        ring(ctx, pos[0], pos[1], rr, a_n, 3.0, progress=intro_p, glow=0.5 + bump)
        self.draw_matrix(ctx, pos[0], pos[1], rr * 0.42, a_n, glow=0.2 + 0.5 * bump)
        a_A = ramp(t, S("name") + 0.6, S("name") + 1.2) * a_n
        apos = (pos[0], pos[1] - rr - lerp(70, 40, mv))
        draw_tex(ctx, r"$A$", apos[0], apos[1], lerp(80, 46, mv), a_A, glow=0.5 + pulse(t, S("name") + 0.6, 0.8))

        # sparks from node to origin each time A is applied
        for a in applies:
            uu = (t - (a - 0.55)) / 0.5
            if 0 <= uu <= 1:
                q = lerp2((pos[0] + rr * 0.7, pos[1] + rr * 0.7), (OX, OY), ease_io(uu))
                dot(ctx, q[0], q[1], 3.5, 1, glow=True)

        # ---- ordinary vectors
        a_vs = window(t, S("touch") + 0.8, E("noone") + 0.2, 0.9, 0.9)
        a_ghost = window(t, S("forgot") + 0.1, E("noone"), 0.6, 0.6)
        for v in self.vs:
            o = self.scr(v, I, u)
            dashed(ctx, (OX, OY), o, a_ghost * 0.35, dash=(5, 7))
            arrow(ctx, (OX, OY), self.scr(v, M, u), a_vs * 0.8, 2.6, 15)

        # ---- eigenvector 1  (lambda = 3)
        a_v1 = ramp(t, S("oneday") + 0.5, S("oneday") + 1.5)
        dimmed = 1 - 0.65 * window(t, S("another") - 0.9, S("still") + 0.2, 0.8, 0.8)
        a_v1 *= dimmed
        grow = 1 + 3.0 * ease_out((t - S("grow") - 0.2) / 2.6) if t > S("grow") + 0.2 else 1
        tip1 = self.scr(V1 * grow, M, u)
        b1 = pulse(t, E("atouch") + 1.6, 0.9) + pulse(t, S("larger") + 0.4, 1.0) + pulse(t, S("q2") + 1.2, 1.2) \
            + 0.8 * ramp(t, S("grow"), self.total)
        self.span(ctx, V1, a_v1 * (0.28 + 0.25 * ramp(t, S("never"), E("never"))
                                   + 0.2 * ramp(t, S("q2"), S("q2") + 1)), t)
        arrow(ctx, (OX, OY), tip1, a_v1, 3.6, 20, glow=0.7 + b1)
        # labels on v1
        d = V1 / np.linalg.norm(V1)
        nrm = (-d[1], -d[0])  # screen-space normal (up-left)
        lab = (tip1[0] + 46 * nrm[0] + 10, tip1[1] + 46 * nrm[1] - 6)
        draw_tex(ctx, r"$\vec{v}$", lab[0], lab[1], 48,
                 a_v1 * window(t, S("oneday") + 1.0, E("atouch") + 0.3, 0.6, 0.4))
        draw_tex(ctx, r"$\lambda = 3$", lab[0] + 10, lab[1], 46,
                 a_v1 * window(t, S("grew") + 0.6, S("again") + 0.25, 0.6, 0.3), glow=0.4)
        draw_tex(ctx, r"$9\,\vec{v}$", lab[0], lab[1], 46,
                 window(t, S("again") + 1.2, S("again") + 1.55, 0.25, 0.2), glow=0.4)
        draw_tex(ctx, r"$27\,\vec{v}$", lab[0] - 30, lab[1] + 40, 52,
                 window(t, E("again") + 0.8, S("another") - 0.6, 0.4, 0.4) * (tip1[1] > 60), glow=0.5)
        draw_tex(ctx, r"$\lambda = 3$", lab[0] + 10, lab[1], 40,
                 window(t, S("still") + 0.4, S("world"), 0.6, 0.6) * 0.8)

        # ---- eigenvector 2  (lambda = -1)
        a_v2 = ramp(t, S("another") + 0.2, S("another") + 1.0) * (1 - ramp(t, S("q2"), S("q2") + 1.2))
        tip2 = self.scr(V2, M, u)
        b2 = pulse(t, E("another") + 0.7, 0.9) + pulse(t, S("still") + 0.6, 1.0)
        self.span(ctx, V2, a_v2 * (0.28 + 0.25 * ramp(t, S("never"), E("never"))), t)
        arrow(ctx, (OX, OY), tip2, a_v2, 3.4, 19, glow=0.6 + b2)
        d2 = np.array(tip2) - np.array([OX, OY])
        n2 = np.linalg.norm(d2)
        if n2 > 5:
            d2 = d2 / n2
            l2 = (tip2[0] + d2[0] * 80 - 25, tip2[1] + d2[1] * 80 - 5)
            draw_tex(ctx, r"$\lambda = -1$", l2[0], l2[1], 40,
                     a_v2 * window(t, S("still") + 0.3, S("world"), 0.6, 0.6) * 0.85, glow=0.3)

        # ---- names
        a_cap = window(t, S("named") + 1.0, S("world") + 0.5, 0.8, 0.8)
        glow_spot(ctx, CX, 955, 300, a_cap * 0.8 * (1 + pulse(t, S("named") + 1.0, 1.0)))
        caption(ctx, "EIGENVECTORS", CX, 950, 40, a_cap, spacing=0.75, weight="SemiBold")
        draw_tex(ctx, r"$\mathit{eigen}\ \ =\ \ \mathit{own}$", CX, 1015, 40,
                 window(t, S("german") + 1.4, S("eq") + 0.2, 0.8, 0.6) * 0.8, glow=0.3)
        a_eq = window(t, S("eq") + 0.1, E("others") + 0.6, 0.8, 0.9)
        draw_tex(ctx, r"$A\,\vec{v}\ =\ \lambda\,\vec{v}$", CX, 120, 74, a_eq, glow=0.4 + pulse(t, S("eq") + 0.1, 1.0))

        # ---- the world (lesson): many vectors swung around by A
        a_w = window(t, S("world") + 0.3, S("q2") + 0.8, 1.0, 1.0) * (1 - 0.45 * ramp(t, S("q1"), S("q1") + 1.0))
        a_w += window(t, S("others") - 0.1, E("others") + 0.9, 0.5, 0.8) * 0.55
        Mw = M if t < S("others") - 0.2 else mlerp(I, A, 0.5 - 0.5 * math.cos(2 * math.pi * (t - S("others")) / 1.8))
        for w in self.ws:
            arrow(ctx, (OX, OY), self.scr(w, Mw, u), a_w * 0.55, 2.2, 13)

        # ---- final: one line, one vector, growing
        a_fin = ramp(t, S("q2") + 0.8, S("q2") + 2.2)
        glow_spot(ctx, tip1[0], tip1[1], 260, a_fin * (0.6 + 1.2 * ramp(t, S("grow"), self.total)))
        return keep

    def end_card(self, ctx, t):
        a = window(t, self.total - 3.6, self.total - 0.3, 1.0, 0.8)
        caption(ctx, self.card, CX, 880, 19, a * 0.75, spacing=0.9, weight="SemiBold")

    # ---------------------------------------------------------------- audio
    def sfx(self):
        S, E = self.S, self.E
        return [(S("intro") + 0.4, "whoosh"), (S("name") - 0.05, "impact"), (S("name") + 0.6, "chime_low"),
                (S("touch") + 0.3, "whoosh_soft"), (S("some") - 0.2, "tick"), (S("some") + 0.3, "whoosh"),
                (S("noone"), "whoosh_soft"), (S("oneday") + 0.5, "chime"), (E("atouch") - 0.4, "tick"),
                (E("atouch") + 0.1, "impact_soft"), (S("again") + 0.2, "impact_soft"),
                (S("again") + 1.5, "impact"), (S("another") - 0.9, "whoosh_soft"),
                (E("another") - 0.9, "whoosh"), (S("still") + 0.5, "chime_low"),
                (S("named") + 1.0, "impact"), (S("german") + 1.4, "chime"), (S("eq") + 0.1, "chime_low"),
                (S("world") + 0.3, "whoosh_soft"), (S("q2") + 1.2, "chime_low"), (S("others"), "whoosh_soft"),
                (S("grow") + 0.2, "swell"), (S("grow") + 0.2, "shimmer")]

    def music(self):
        S, E = self.S, self.E
        return [(0, 0.35), (S("name"), 0.55), (S("some"), 0.7), (S("noone"), 0.35), (S("oneday"), 0.45),
                (S("again"), 0.8), (S("another"), 0.6), (S("named"), 0.85), (S("german"), 0.5),
                (S("world"), 0.65), (S("q2"), 0.25), (S("others"), 0.5), (S("grow"), 0.95), (self.total, 0.0)]
