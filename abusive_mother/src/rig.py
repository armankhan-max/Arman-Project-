"""Rigged TOI-style characters: bones (FK spine/head + 2-bone IK arms & legs), spring physics for
ponytails / earrings / hoodie strings, expressions, blinking and audio-driven lip-sync."""
import math

import skia

from core import (C, P, INK, clamp, lerp, smooth, ease_io, ease_out, back_out, noise1, mix, path_poly, ellipse,
                  circle, shader_paint, linear, radial, soft_shadow)

# ------------------------------------------------------------------ character styles
STYLES = {
    "lea": dict(r=82, torso=112, leg=100, hip_w=24, sh_w=40, arm=60, top="hoodie", top_c="#25b8a8", top_d="#178a7e",
                bottom_c="#3d5a9e", shoe_c="#f5f5f8", hair="lea", hair_c="#4b2a26", lips=None, lashes=True),
    "mom": dict(r=80, torso=138, leg=132, hip_w=27, sh_w=46, arm=68, top="blazer", top_c="#3e3b52", top_d="#2a2839",
                inner_c="#8a1f3a", bottom_c="#2c2939", shoe_c="#b3182f", hair="mom", hair_c="#5e1a2b",
                lips="#d02b45", lashes=True, earrings=True),
    "boss": dict(r=84, torso=148, leg=134, hip_w=30, sh_w=50, arm=76, top="suit", top_c="#2f4058", top_d="#1f2c40",
                 inner_c="#f2f2f2", tie="#c0392b", bottom_c="#2f4058", shoe_c="#2a1d18", hair="bald",
                 hair_c="#9c9aa8", glasses=True, mustache=True),
    "oma": dict(r=78, torso=122, leg=112, hip_w=26, sh_w=40, arm=66, top="cardigan", top_c="#8d6aa8",
                top_d="#6b4c86", inner_c="#efe7d8", bottom_c="#5a4a63", shoe_c="#3b2b2b", hair="curls",
                hair_c="#d4cfe0", glasses=True, lips="#b0485e", pearls=True),
    "teacher": dict(r=78, torso=130, leg=126, hip_w=26, sh_w=42, arm=70, top="cardigan", top_c="#e2a450",
                    top_d="#bb8232", inner_c="#fff6e6", bottom_c="#4a5a70", shoe_c="#5a3a2a", hair="bob",
                    hair_c="#e9c46a", glasses=True, lashes=True),
    "emma": dict(r=80, torso=110, leg=100, hip_w=24, sh_w=36, arm=62, top="hoodie", top_c="#f48a2e",
                 top_d="#c86a1c", bottom_c="#454a6e", shoe_c="#ffffff", hair="buns", hair_c="#d9562a", lashes=True),
    "kid1": dict(r=76, torso=110, leg=100, hip_w=24, sh_w=36, arm=62, top="hoodie", top_c="#e94f64",
                 top_d="#b8384a", bottom_c="#3a3f5c", shoe_c="#ffffff", hair="short", hair_c="#2b2b33"),
    "kid2": dict(r=76, torso=110, leg=100, hip_w=24, sh_w=36, arm=62, top="hoodie", top_c="#5d6ee8",
                 top_d="#4150b8", bottom_c="#2f3348", shoe_c="#ffffff", hair="bob", hair_c="#8a5a3c", lashes=True),
    "kid3": dict(r=76, torso=110, leg=100, hip_w=24, sh_w=36, arm=62, top="hoodie", top_c="#7bc96f",
                 top_d="#57a04c", bottom_c="#3a3f5c", shoe_c="#ffffff", hair="short", hair_c="#c9a25e"),
    "work1": dict(r=80, torso=138, leg=128, hip_w=28, sh_w=46, arm=72, top="shirt", top_c="#9fb7d6",
                  top_d="#7891b4", bottom_c="#3a3f52", shoe_c="#2a2222", hair="short", hair_c="#3b2a22"),
    "work2": dict(r=80, torso=134, leg=126, hip_w=26, sh_w=42, arm=70, top="cardigan", top_c="#d9a7b8",
                  top_d="#b3828f", inner_c="#ffffff", bottom_c="#3a3f52", shoe_c="#2a2222", hair="bob",
                  hair_c="#1f1b24", lashes=True),
}

# ------------------------------------------------------------------ poses (hand targets rel. to shoulder, +x outward)
POSES = {
    "stand":   dict(hA=(6, 1.0), hB=(6, 1.0), lean=0, hip_dy=0, tilt=0),
    "relax":   dict(hA=(14, 0.96), hB=(4, 1.0), lean=-1, hip_dy=0, tilt=-3),
    "hips":    dict(hA=(-8, 0.86), hB=(-8, 0.86), eA=1, eB=1, lean=0, hip_dy=0, tilt=0, chest=6),
    "cross":   dict(hA=(-62, 0.5), hB=(-58, 0.56), lean=-2, hip_dy=0, tilt=-4, front=True),
    "point":   dict(hA=(6, 1.0), hB=(1.45, -0.18), lean=3, tilt=0, handB="point"),
    "pointup": dict(hA=(6, 1.0), hB=(0.55, -1.05), lean=0, tilt=-4, handB="point"),
    "shout":   dict(hA=(0.55, 0.62), hB=(1.25, -0.25), lean=8, hip_dy=6, tilt=6, handB="open"),
    "rage":    dict(hA=(0.25, 0.9), hB=(0.25, 0.9), lean=6, hip_dy=10, tilt=4, handA="fist", handB="fist"),
    "shock":   dict(hA=(0.7, -0.95), hB=(0.7, -0.95), lean=-6, hip_dy=-6, tilt=-6, handA="open", handB="open"),
    "cover":   dict(hA=(-0.45, -0.95), hB=(-0.45, -0.95), lean=-4, hip_dy=26, tilt=10, front=True,
                    handA="open", handB="open"),
    "cry":     dict(hA=(-0.62, -0.62), hB=(-0.62, -0.62), lean=6, hip_dy=10, tilt=12, front=True, handA="fist",
                    handB="fist"),
    "shrug":   dict(hA=(0.75, 0.3), hB=(0.75, 0.3), lean=0, tilt=-8, chest=-8, handA="open", handB="open"),
    "think":   dict(hA=(-0.2, 0.58), hB=(-0.55, -0.5), lean=-2, tilt=-8, front=True, handB="fist"),
    "phone":   dict(hA=(6, 1.0), hB=(0.52, -0.5), lean=0, tilt=8, handB="hold", front=True),
    "phone_look": dict(hA=(-0.4, 0.35), hB=(-0.15, 0.28), lean=4, tilt=14, handA="hold", handB="hold", front=True),
    "hold":    dict(hA=(-0.35, 0.45), hB=(-0.35, 0.45), lean=0, tilt=4, handA="hold", handB="hold", front=True),
    "holdup":  dict(hA=(0.05, -0.55), hB=(0.05, -0.55), lean=-3, tilt=-3, handA="hold", handB="hold"),
    "throw":   dict(hA=(0.5, 0.5), hB=(1.4, -0.4), lean=10, tilt=4, handB="open"),
    "wave":    dict(hA=(6, 1.0), hB=(0.75, -0.95), lean=0, tilt=-6, handB="open"),
    "slump":   dict(hA=(-2, 1.02), hB=(-2, 1.02), lean=8, hip_dy=6, tilt=16, chest=-6),
    "fists":   dict(hA=(0.28, 0.92), hB=(0.28, 0.92), lean=2, hip_dy=4, tilt=0, handA="fist", handB="fist"),
    "hairgrab": dict(hA=(6, 1.0), hB=(-0.1, -1.25), lean=-3, tilt=-12, handB="open"),
    "facetouch": dict(hA=(-0.55, -0.3), hB=(-0.55, -0.3), lean=-2, tilt=0, front=True, handA="open", handB="open"),
    "handsout": dict(hA=(-0.3, 0.32), hB=(-0.3, 0.32), lean=4, tilt=6, handA="open", handB="open", front=True),
    "type":    dict(hA=(-0.3, 0.6), hB=(-0.3, 0.6), lean=6, hip_dy=0, tilt=8, handA="fist", handB="fist", front=True),
    "hug":     dict(hA=(0.95, 0.0), hB=(0.95, 0.0), lean=4, tilt=-4, handA="open", handB="open"),
    "kneel":   dict(hA=(-0.1, 0.85), hB=(0.35, 1.05), lean=18, hip_dy=1.0, tilt=16, kneel=True, handB="open"),
    "sit":     dict(hA=(-0.25, 0.7), hB=(-0.25, 0.7), lean=0, hip_dy=0, tilt=4, sit=True, front=True),
    "sit_slump": dict(hA=(-0.1, 0.92), hB=(-0.1, 0.92), lean=10, tilt=18, sit=True, chest=-6),
    "sit_cover": dict(hA=(-0.45, -0.95), hB=(-0.45, -0.95), lean=6, tilt=10, sit=True, front=True,
                      handA="open", handB="open"),
    "sit_hold": dict(hA=(-0.4, 0.35), hB=(-0.4, 0.35), lean=6, tilt=14, sit=True, front=True,
                     handA="hold", handB="hold"),
    "sit_phone": dict(hA=(-0.4, 0.35), hB=(-0.2, -0.62), lean=2, tilt=8, sit=True, front=True,
                      handB="hold"),
    "flinch":  dict(hA=(-0.55, -0.85), hB=(-0.5, -0.95), lean=-10, hip_dy=34, tilt=-12, front=True,
                    handA="open", handB="open", chest=-10),
    "fallen":  dict(hA=(1.1, -0.2), hB=(1.1, 0.3), lean=0, tilt=0, handA="open", handB="open"),
    "proud":   dict(hA=(-8, 0.86), hB=(0.2, -0.85), lean=-4, tilt=-8, eA=1, handB="point"),
}

EXPRS = {
    #          open  lid  brow  brow_y mouth     pupil blush red
    "neutral": (1.0, 0.25, 0, 0, "flat", 1.0, 0.0, 0),
    "smug":    (1.0, 0.55, -8, 0, "smirk", 1.0, 0.5, 0),
    "happy":   (0.9, 0.15, -6, -4, "smile", 1.0, 0.7, 0),
    "joy":     (0.0, 0.0, -10, -6, "grin", 1.0, 0.9, 0),
    "soft":    (0.85, 0.35, -10, -2, "smile", 1.0, 0.6, 0),
    "sad":     (0.9, 0.4, -16, -2, "frown", 1.0, 0.2, 0),
    "cry":     (0.55, 0.5, -20, -4, "wobble", 1.0, 0.5, 0),
    "sob":     (0.0, 0.0, -22, -4, "wail", 1.0, 0.6, 0),
    "angry":   (0.9, 0.45, 22, 4, "frown", 0.9, 0.0, 0.25),
    "rage":    (1.0, 0.4, 30, 6, "shout", 0.7, 0.0, 0.85),
    "shout":   (1.0, 0.25, 24, 4, "shout", 0.8, 0.0, 0.45),
    "shock":   (1.25, 0.0, -14, -10, "o", 0.55, 0.0, 0),
    "scared":  (1.15, 0.0, -20, -8, "wobble", 0.5, 0.0, 0),
    "worried": (1.0, 0.25, -18, -4, "flat", 0.85, 0.1, 0),
    "tired":   (0.8, 0.62, -6, 2, "flat", 1.0, 0.0, 0),
    "determined": (1.0, 0.45, 14, 2, "flat", 1.0, 0.0, 0),
    "sleep":   (0.0, 0.0, 0, 0, "flat", 1.0, 0.2, 0),
    "confused": (1.0, 0.2, -10, -4, "squiggle", 0.9, 0.0, 0),
    "smile":   (1.0, 0.3, -6, -2, "smile", 1.0, 0.6, 0),
    "proud":   (0.9, 0.5, -8, -2, "grin_closed", 1.0, 0.6, 0),
}


def blend_pose(p1, p2, k):
    out = {}
    for key in set(p1) | set(p2):
        a, b = p1.get(key, POSES["stand"].get(key, 0)), p2.get(key, POSES["stand"].get(key, 0))
        if isinstance(a, tuple) and isinstance(b, tuple):
            out[key] = tuple(lerp(x, y, k) for x, y in zip(a, b))
        elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
            out[key] = lerp(a, b, k)
        else:
            out[key] = b if k > 0.5 else a
    return out


def _hand_target(h, arm):
    """Hand targets: values < 3 in magnitude are in arm lengths, bigger ones are pixels."""
    x, y = h
    if abs(x) <= 3:
        x = x * arm * 2
    if abs(y) <= 3:
        y = y * arm * 2
    return x, y


def ik2(sx, sy, tx, ty, l1, l2, bend):
    dx, dy = tx - sx, ty - sy
    d = math.hypot(dx, dy)
    d = max(1e-3, d)
    reach = l1 + l2
    if d > reach:  # cartoon stretch
        k = min(1.25, d / reach)
        l1, l2 = l1 * k, l2 * k
        reach = l1 + l2
        if d > reach:
            tx, ty = sx + dx / d * reach * 0.999, sy + dy / d * reach * 0.999
            dx, dy, d = tx - sx, ty - sy, reach * 0.999
    a = math.atan2(dy, dx)
    cosb = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)
    b = math.acos(cosb)
    ang = a + bend * b
    ex, ey = sx + l1 * math.cos(ang), sy + l1 * math.sin(ang)
    return (ex, ey), (tx, ty)


# ------------------------------------------------------------------ actor
class Actor:
    """who: style key. body_of: whose mind is inside (for labels only)."""

    def __init__(self, who, x, y, s=1.0, face=1, pose="stand", expr="neutral", seed=None, z=0):
        self.who, self.st = who, STYLES[who]
        self.xk = [(-1e9, x, y)]
        self.s, self.face, self.z = s, face, z
        self.pk = [(-1e9, pose, 0.0)]
        self.ek = [(-1e9, expr)]
        self.lk = [(-1e9, (0.0, 0.0), 0.0)]
        self.fk = [(-1e9, face)]
        self.talk_fn = None
        self.seed = seed if seed is not None else (abs(hash(who)) % 97)
        self.walks = []       # (t0, t1, x0, x1, y0, y1)
        self.hops = []        # (t, height, dur)
        self.shakes = []      # (t0, t1, amp)  trembling
        self.extra = {}       # flags: back, tears, swapglow, lipstick (on lea), nails, ...
        self.hold_item = None  # callable(c, x, y, s, t) drawn at hand B
        self.hold_item_a = None
        self.lie = None        # (angle) lying in bed
        self.squash = []       # (t, amount)

    # ---- keyframing helpers (chainable)
    def at(self, t, pose=None, expr=None, dur=0.35, look=None, lookdur=0.25, face=None):
        if pose:
            self.pk.append((t, pose, dur))
        if expr:
            self.ek.append((t, expr))
        if look is not None:
            self.lk.append((t, look, lookdur))
        if face is not None:
            self.fk.append((t, face))
        return self

    def walk(self, t0, t1, x1, y1=None):
        x0, y0 = self.pos_raw(t0)
        self.walks.append((t0, t1, x0, x1, y0, y0 if y1 is None else y1))
        self.xk.append((t1, x1, y0 if y1 is None else y1))
        return self

    def hop(self, t, h=60, dur=0.45):
        self.hops.append((t, h, dur))
        return self

    def tremble(self, t0, t1, amp=3.0):
        self.shakes.append((t0, t1, amp))
        return self

    # ---- evaluation
    def pos_raw(self, t):
        x, y = self.xk[0][1], self.xk[0][2]
        for (tt_, xx, yy) in self.xk:
            if t >= tt_:
                x, y = xx, yy
        for (t0, t1, x0, x1, y0, y1) in self.walks:
            if t0 <= t < t1:
                k = ease_io((t - t0) / (t1 - t0)) * 0.15 + (t - t0) / (t1 - t0) * 0.85
                return lerp(x0, x1, k), lerp(y0, y1, k)
        return x, y

    def walking(self, t):
        for (t0, t1, x0, x1, y0, y1) in self.walks:
            if t0 <= t < t1:
                return (t - t0), (1 if x1 >= x0 else -1), abs(x1 - x0) / max(0.1, t1 - t0)
        return None

    def pose(self, t):
        cur = POSES[self.pk[0][1]]
        for (tt_, name, dur) in self.pk[1:]:
            if t < tt_:
                break
            k = 1.0 if dur <= 0 else ease_io((t - tt_) / dur)
            cur = blend_pose(cur, POSES[name], k) if k < 1 else POSES[name]
        return cur

    def expr(self, t):
        e = self.ek[0][1]
        for (tt_, name) in self.ek:
            if t >= tt_:
                e = name
        return e

    def look(self, t):
        cur = self.lk[0][1]
        for (tt_, lv, dur) in self.lk[1:]:
            if t < tt_:
                break
            k = 1.0 if dur <= 0 else ease_out((t - tt_) / dur)
            cur = (lerp(cur[0], lv[0], k), lerp(cur[1], lv[1], k))
        return cur

    def facing(self, t):
        f = self.fk[0][1]
        for (tt_, ff) in self.fk:
            if t >= tt_:
                f = ff
        w = self.walking(t)
        if w:
            f = w[1]
        return f

    # ---- skeleton
    def skeleton(self, t):
        st, s = self.st, self.s
        ps = self.pose(t)
        x, y = self.pos_raw(t)
        sd = self.seed
        lean = ps.get("lean", 0) + 1.6 * noise1(t * 0.7, sd)
        hip_dy = ps.get("hip_dy", 0)
        if 0 < hip_dy <= 1.0:
            hip_dy = hip_dy * st["leg"] * 1.25
        breath = math.sin(t * 2.3 + sd) * 2.2
        talk = self.talk_fn(t) if self.talk_fn else 0.0
        bob = 0.0
        w = self.walking(t)
        stepph = 0.0
        if w:
            el, dirn, spd = w
            freq = 2.2 if spd < 400 else 3.2
            stepph = el * freq * 2 * math.pi
            bob = -abs(math.sin(stepph)) * 12
            lean += 4 * dirn * self.face
        hop = 0.0
        for (th, hh, dur) in self.hops:
            if th <= t < th + dur:
                k = (t - th) / dur
                hop = -4 * hh * k * (1 - k)
        shk = (0.0, 0.0)
        for (t0, t1, amp) in self.shakes:
            if t0 <= t < t1:
                shk = (amp * math.sin(t * 71 + sd), amp * 0.6 * math.cos(t * 63 + sd))
        x += shk[0]
        y += shk[1]
        leg = st["leg"]
        hip_y = -2 * leg * 0.992 + hip_dy + bob + hop
        if ps.get("sit"):
            hip_y = -leg * 1.0
        if ps.get("kneel"):
            hip_y = -leg * 0.95
        L = math.radians(lean)
        torso = st["torso"] * (1 + 0.012 * math.sin(t * 2.3 + sd))
        hipx = 0.0
        chest = (hipx + math.sin(L) * torso, hip_y - math.cos(L) * torso + breath * 0.3)
        # secondary: head lags + talking nods
        nod = (math.sin(t * 9.0) * 2.5 + math.sin(t * 5.3) * 1.5) * talk
        tilt = ps.get("tilt", 0) + nod + 2.0 * noise1(t * 0.9, sd + 3)
        T = math.radians(tilt * 0.6 + lean)
        r = st["r"]
        neck = 0.88 * r
        head = (chest[0] + math.sin(T) * neck, chest[1] - math.cos(T) * neck)
        sh_w = st["sh_w"] + ps.get("chest", 0) * 0.3
        shA = (chest[0] - sh_w * math.cos(L), chest[1] + 10 - sh_w * math.sin(L) * 0.3)
        shB = (chest[0] + sh_w * math.cos(L), chest[1] + 10 + sh_w * math.sin(L) * 0.3)
        arm = st["arm"]
        # hands (targets rel. to shoulder, +x outward)
        hA = _hand_target(ps.get("hA", (6, 1.0)), arm)
        hB = _hand_target(ps.get("hB", (6, 1.0)), arm)
        swing = 0.0
        if w:
            swing = math.sin(stepph) * 22
        gest = talk * 10 * math.sin(t * 4.1 + sd)
        tA = (shA[0] - hA[0] - swing * 0.3, shA[1] + hA[1] + swing * 0.2)
        tB = (shB[0] + hB[0] + swing * 0.3 + gest * 0.4, shB[1] + hB[1] - swing * 0.2 - abs(gest) * 0.6)
        if self.extra.get("wave_b") and self.extra["wave_b"][0] <= t < self.extra["wave_b"][1]:
            tB = (tB[0] + 18 * math.sin(t * 14), tB[1])
        eA = ps.get("eA", 1)
        eB = ps.get("eB", 1)
        elA, hdA = ik2(shA[0], shA[1], tA[0], tA[1], arm, arm, eA)
        elB, hdB = ik2(shB[0], shB[1], tB[0], tB[1], arm, arm, -eB)
        # legs
        hipA = (hipx - st["hip_w"], hip_y)
        hipB = (hipx + st["hip_w"], hip_y)
        if ps.get("sit"):
            ftA = (hipA[0] - 6, 0.0)
            ftB = (hipB[0] + 6, 0.0)
        elif ps.get("kneel"):
            ftA = (hipA[0] - 10, -4.0)
            ftB = (hipB[0] + 10, -4.0)
        else:
            ftA, ftB = (hipA[0] - 4, 0.0), (hipB[0] + 4, 0.0)
        if w:
            a = math.sin(stepph)
            ftA = (ftA[0] + a * 26 * w[1], -max(0, math.cos(stepph)) * 18)
            ftB = (ftB[0] - a * 26 * w[1], -max(0, -math.cos(stepph)) * 18)
        knA, ftA = ik2(hipA[0], hipA[1], ftA[0], ftA[1], leg, leg, 1)
        knB, ftB = ik2(hipB[0], hipB[1], ftB[0], ftB[1], leg, leg, -1)
        sk = dict(x=x, y=y, s=s, chest=chest, hip=(hipx, hip_y), head=head, tilt=tilt, lean=lean, shA=shA, shB=shB,
                  elA=elA, elB=elB, hdA=hdA, hdB=hdB, hipA=hipA, hipB=hipB, knA=knA, knB=knB, ftA=ftA, ftB=ftB,
                  pose=ps, talk=talk, r=r)
        return sk

    def head_world(self, t):
        sk = self.skeleton(t)
        hx, hy = sk["head"]
        if self.lie is not None:
            a = math.radians(self.lie)
            hx, hy = hx * math.cos(a) - hy * math.sin(a), hx * math.sin(a) + hy * math.cos(a)
        return sk["x"] + hx * self.s, sk["y"] + hy * self.s

    def anchor_world(self, t, which="pony"):
        sk = self.skeleton(t)
        r = sk["r"]
        hx, hy = sk["head"]
        f = self.facing(t)
        tl = math.radians(sk["tilt"])
        if which == "pony":
            ax, ay = -0.62 * r * f, -0.78 * r
        elif which == "earA":
            ax, ay = -0.98 * r, 0.22 * r
        elif which == "earB":
            ax, ay = 0.98 * r, 0.22 * r
        else:
            ax, ay = 0, 0
        rx = ax * math.cos(tl) - ay * math.sin(tl)
        ry = ax * math.sin(tl) + ay * math.cos(tl)
        return sk["x"] + (hx + rx) * self.s, sk["y"] + (hy + ry) * self.s


# ------------------------------------------------------------------ physics (deterministic per frame)
def chain_sim(anchor_fn, t, n=6, seg=18.0, hist=1.1, dt=1 / 60, grav=900.0, damp=0.9, stiff=0.0,
              rest_dir=(0.0, 1.0), wind=0.0):
    t0 = t - hist
    ax, ay = anchor_fn(t0)
    pts = [[ax + rest_dir[0] * seg * i, ay + rest_dir[1] * seg * i] for i in range(n)]
    prev = [p[:] for p in pts]
    steps = int(hist / dt)
    for k in range(steps + 1):
        tk = t0 + k * dt
        ax, ay = anchor_fn(tk)
        pts[0] = [ax, ay]
        for i in range(1, n):
            vx = (pts[i][0] - prev[i][0]) * damp
            vy = (pts[i][1] - prev[i][1]) * damp
            prev[i] = pts[i][:]
            pts[i][0] += vx + (wind * math.sin(tk * 3 + i)) * dt * dt
            pts[i][1] += vy + grav * dt * dt
            if stiff:
                pts[i][0] += rest_dir[0] * stiff * dt
                pts[i][1] += rest_dir[1] * stiff * dt
        for _ in range(2):
            for i in range(1, n):
                dx = pts[i][0] - pts[i - 1][0]
                dy = pts[i][1] - pts[i - 1][1]
                d = math.hypot(dx, dy) or 1e-3
                k_ = (d - seg) / d
                if i == 1:
                    pts[i][0] -= dx * k_
                    pts[i][1] -= dy * k_
                else:
                    pts[i][0] -= dx * k_ * 0.5
                    pts[i][1] -= dy * k_ * 0.5
                    pts[i - 1][0] += dx * k_ * 0.5
                    pts[i - 1][1] += dy * k_ * 0.5
    return pts


# ------------------------------------------------------------------ drawing
def limb(c, a, b, col, w, outline=INK, ow=5.0):
    c.drawLine(a[0], a[1], b[0], b[1], P(outline, w + ow * 2))
    c.drawLine(a[0], a[1], b[0], b[1], P(col, w))


def limb2(c, a, m, b, col, w, shade=None):
    p = skia.Path()
    p.moveTo(*a)
    p.lineTo(*m)
    p.lineTo(*b)
    c.drawPath(p, P(INK, w + 10))
    c.drawPath(p, P(col, w))
    if shade:
        q = skia.Path()
        q.moveTo(a[0] + w * 0.22, a[1])
        q.lineTo(m[0] + w * 0.22, m[1])
        q.lineTo(b[0] + w * 0.22, b[1])
        c.drawPath(q, P(shade, w * 0.32, 0.55))


def glove(c, x, y, r, kind="open", ang=0.0, col="#ffffff"):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    if kind == "fist":
        circle(c, 0, 0, r * 0.95, col, stroke=INK, sw=4.5)
        c.drawArc(skia.Rect.MakeLTRB(-r * 0.5, -r * 0.3, r * 0.6, r * 0.6), 200, 120, False, P(INK, 3))
    elif kind == "point":
        circle(c, 0, 0, r * 0.9, col, stroke=INK, sw=4.5)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(r * 0.4, -r * 0.32, r * 1.9, r * 0.28), r * 0.3, r * 0.3)
        c.drawRRect(rr, P(col))
        c.drawRRect(rr, P(INK, 4.5))
        circle(c, 0, 0, r * 0.78, col)
    else:
        # mitten palm + thumb + finger lines
        ellipse(c, r * 0.15, 0, r * 1.05, r * 0.92, col, stroke=INK, sw=4.5)
        ellipse(c, -r * 0.62, -r * 0.42, r * 0.38, r * 0.3, col, stroke=INK, sw=4)
        ellipse(c, r * 0.15, 0, r * 0.98, r * 0.85, col)
        for k in (-0.3, 0.1, 0.5):
            c.drawLine(r * 0.55, r * k, r * 1.05, r * k * 1.05, P(INK, 2.6))
    c.restore()


def _eye(c, x, y, rx, ry, open_, lid, brow, pupil, look, side, lashes, blink, face_col, rage=False):
    op = open_ * (1 - blink)
    if op < 0.08:
        # closed: a curved lash line (happy-closed arc)
        p = skia.Path()
        p.moveTo(x - rx, y)
        p.quadTo(x, y + ry * (0.5 if open_ == 0 else 0.25), x + rx, y)
        c.drawPath(p, P(INK, 6))
        if lashes:
            c.drawLine(x + side * rx, y, x + side * rx * 1.35, y - ry * 0.25, P(INK, 4))
        return
    hy = ry * min(1.2, op)
    oval = skia.Rect.MakeLTRB(x - rx, y - hy, x + rx, y + hy)
    c.drawOval(oval, P("#ffffff"))
    c.save()
    c.clipPath(skia.Path().addOval(oval), doAntiAlias=True)
    pr = rx * 0.62 * pupil
    px, py = x + look[0] * rx * 0.35, y + look[1] * hy * 0.3 + hy * 0.12
    ellipse(c, px, py, pr, pr * 1.22, "#2c1f63")
    ellipse(c, px, py + pr * 0.2, pr * 0.62, pr * 0.7, "#4a3796")
    circle(c, px - pr * 0.35, py - pr * 0.45, pr * 0.28, "#ffffff")
    if rage:
        c.drawOval(oval, P("#ff2a2a", a=0.25))
    # upper lid (TOI half-lid look): fill skin above the lid line
    ang = math.radians(brow * 0.55) * side
    lid_y = y - hy + 2 * hy * lid
    lp = skia.Path()
    x1, x2 = x - rx * 1.3, x + rx * 1.3
    y1 = lid_y + (x1 - x) * math.tan(ang) * -1
    y2 = lid_y + (x2 - x) * math.tan(ang) * -1
    lp.moveTo(x1, y - hy * 2)
    lp.lineTo(x2, y - hy * 2)
    lp.lineTo(x2, y2)
    lp.lineTo(x1, y1)
    lp.close()
    c.drawPath(lp, P(face_col))
    c.restore()
    c.drawOval(oval, P(INK, 4.5))
    if lid > 0.05:
        c.save()
        c.clipPath(skia.Path().addOval(skia.Rect.MakeLTRB(x - rx - 4, y - hy - 4, x + rx + 4, y + hy + 4)),
                   doAntiAlias=True)
        c.drawLine(x1, y1, x2, y2, P(INK, 7))
        c.restore()
    else:
        c.drawArc(oval, 200, 140, False, P(INK, 7))
    if lashes:
        ex = x + side * rx * 0.92
        ey = y - hy * 0.55 + (2 * hy * lid if lid > 0.05 else 0) * 0.6
        c.drawLine(ex, ey, ex + side * rx * 0.45, ey - ry * 0.32, P(INK, 4.5))


def draw_face(c, st, r, expr, t, look, turn, talk, seed, extra, blink_off=0.0):
    e = EXPRS.get(expr, EXPRS["neutral"])
    open_, lid, brow, brow_y, mouth, pupil, blush, red = e
    blink = 0.0
    ph = (t + seed * 0.731 + blink_off) % 4.1
    if ph < 0.13 and open_ > 0:
        blink = math.sin(ph / 0.13 * math.pi)
    face_col = "#ffffff"
    if red > 0:
        face_col = mix("#ffffff", "#ff5a4e", red)
    fx = turn * 0.32 * r
    ey = 0.06 * r
    sp = 0.36 * r
    rx, ry = 0.19 * r, 0.25 * r
    for side in (-1, 1):
        squ = 1 - 0.35 * max(0, -turn * side)
        ex = fx + side * sp * (1 - 0.25 * abs(turn)) * (0.85 if side * turn < 0 else 1.0)
        _eye(c, ex, ey, rx * squ, ry, open_, lid, brow, pupil, look, side, st.get("lashes", False), blink,
             face_col, rage=(expr == "rage"))
        # brows
        by = ey - ry * 1.25 + brow_y
        a = math.radians(brow) * side
        bx1, bx2 = ex - rx * 0.9 * squ, ex + rx * 0.9 * squ
        if side < 0:
            yy1, yy2 = by - math.tan(-a) * rx * 0.9, by + math.tan(-a) * rx * 0.9
        else:
            yy1, yy2 = by + math.tan(a) * rx * 0.9, by - math.tan(a) * rx * 0.9
        if expr not in ("neutral", "happy", "smile", "soft", "proud", "smug", "sleep") or brow != 0:
            c.drawLine(bx1, yy1 if side > 0 else yy2, bx2, yy2 if side > 0 else yy1, P(INK, 6))
    # blush (TOI: pink outlined ovals)
    if blush > 0:
        for side in (-1, 1):
            bx = fx + side * 0.56 * r * (1 - 0.2 * abs(turn))
            ellipse(c, bx, 0.36 * r, 0.14 * r, 0.1 * r, "#ff9fb8", a=0.75 * blush)
            ellipse(c, bx, 0.36 * r, 0.14 * r, 0.1 * r, "#ff6f96", a=0.6 * blush, stroke=None)
            c.drawOval(skia.Rect.MakeLTRB(bx - 0.14 * r, 0.26 * r, bx + 0.14 * r, 0.46 * r), P("#e8577f", 2.5,
                                                                                                0.7 * blush))
    # mouth
    mx, my = fx * 1.05, 0.5 * r
    lipc = st.get("lips") or INK
    tk = clamp(talk)
    if mouth in ("shout", "o", "wail") or tk > 0.08:
        if mouth == "shout":
            h_ = 0.2 * r + 0.08 * r * tk
            w_ = 0.26 * r
        elif mouth == "o":
            h_ = 0.13 * r + 0.06 * r * tk
            w_ = 0.1 * r
        elif mouth == "wail":
            h_ = 0.16 * r + 0.05 * r * tk
            w_ = 0.2 * r
        else:
            h_ = 0.035 * r + 0.15 * r * tk
            w_ = 0.1 * r + 0.05 * r * tk
            if mouth in ("smile", "grin", "smirk", "grin_closed"):
                w_ *= 1.25
        my2 = my + (0.02 * r if mouth in ("frown", "wobble", "wail") else 0)
        o = skia.Rect.MakeLTRB(mx - w_, my2 - h_ * 0.5, mx + w_, my2 + h_ * 0.8)
        c.drawOval(o, P("#5a1e3c"))
        c.save()
        c.clipPath(skia.Path().addOval(o), doAntiAlias=True)
        ellipse(c, mx, my2 + h_ * 0.75, w_ * 0.7, h_ * 0.45, "#ff7c95")
        if mouth == "shout":
            c.drawRect(skia.Rect.MakeLTRB(mx - w_, my2 - h_ * 0.5, mx + w_, my2 - h_ * 0.2), P("#ffffff"))
        c.restore()
        c.drawOval(o, P(lipc if st.get("lips") else INK, 4.5))
    elif mouth == "smile" or mouth == "grin_closed":
        p = skia.Path()
        p.moveTo(mx - 0.17 * r, my - 0.03 * r)
        p.quadTo(mx, my + 0.15 * r, mx + 0.17 * r, my - 0.03 * r)
        c.drawPath(p, P(lipc, 6))
    elif mouth == "grin":
        p = skia.Path()
        p.moveTo(mx - 0.22 * r, my - 0.05 * r)
        p.quadTo(mx, my + 0.32 * r, mx + 0.22 * r, my - 0.05 * r)
        p.close()
        c.drawPath(p, P("#5a1e3c"))
        c.save()
        c.clipPath(p, doAntiAlias=True)
        ellipse(c, mx, my + 0.22 * r, 0.12 * r, 0.08 * r, "#ff7c95")
        c.restore()
        c.drawPath(p, P(INK, 5))
    elif mouth == "smirk":
        p = skia.Path()
        p.moveTo(mx - 0.14 * r, my + 0.02 * r)
        p.quadTo(mx + 0.02 * r, my + 0.08 * r, mx + 0.17 * r, my - 0.06 * r)
        c.drawPath(p, P(lipc, 6))
    elif mouth == "frown":
        p = skia.Path()
        p.moveTo(mx - 0.15 * r, my + 0.07 * r)
        p.quadTo(mx, my - 0.07 * r, mx + 0.15 * r, my + 0.07 * r)
        c.drawPath(p, P(lipc, 6))
    elif mouth == "wobble":
        p = skia.Path()
        p.moveTo(mx - 0.16 * r, my + 0.04 * r)
        for k in range(1, 5):
            p.lineTo(mx - 0.16 * r + k * 0.08 * r, my + (0.04 if k % 2 == 0 else -0.02) * r)
        c.drawPath(p, P(lipc, 5))
    elif mouth == "squiggle":
        p = skia.Path()
        p.moveTo(mx - 0.13 * r, my)
        p.cubicTo(mx - 0.05 * r, my - 0.07 * r, mx + 0.03 * r, my + 0.07 * r, mx + 0.13 * r, my)
        c.drawPath(p, P(lipc, 5))
    else:
        c.drawLine(mx - 0.1 * r, my + 0.02 * r, mx + 0.1 * r, my + 0.02 * r, P(lipc, 5.5))
    # tears / sweat / anger
    if expr in ("cry", "sob") or extra.get("tears"):
        for side in (-1, 1):
            tx = fx + side * sp * 0.95
            for k in range(3):
                ph2 = ((t * 1.4 + k / 3 + (0.5 if side > 0 else 0)) % 1.0)
                yy = ey + ry + ph2 * 0.9 * r
                ellipse(c, tx + side * ph2 * 6, yy, 0.05 * r, 0.075 * r, "#7fd3ff", a=1 - ph2 * 0.6)
            p = skia.Path()
            p.moveTo(tx - 0.04 * r, ey + ry * 0.8)
            p.lineTo(tx + 0.04 * r, ey + ry * 0.8)
            p.lineTo(tx + 0.03 * r + side * 4, ey + 0.95 * r)
            p.lineTo(tx - 0.03 * r + side * 4, ey + 0.95 * r)
            c.drawPath(p, P("#9fe0ff", a=0.65))
    if expr in ("scared", "worried", "shock") or extra.get("sweat"):
        sx_, sy_ = 0.72 * r, -0.35 * r + ((t * 0.6) % 1) * 0.25 * r
        p = skia.Path()
        p.moveTo(sx_, sy_ - 0.14 * r)
        p.quadTo(sx_ + 0.1 * r, sy_ + 0.02 * r, sx_, sy_ + 0.07 * r)
        p.quadTo(sx_ - 0.1 * r, sy_ + 0.02 * r, sx_, sy_ - 0.14 * r)
        c.drawPath(p, P("#8fdcff"))
        c.drawPath(p, P(INK, 3))
    if expr in ("rage", "angry", "shout"):
        ax_, ay_ = -0.6 * r, -0.62 * r
        pul = 1 + 0.12 * math.sin(t * 12)
        for k in range(4):
            a_ = math.radians(45 + 90 * k)
            c.drawLine(ax_ + math.cos(a_) * 0.06 * r * pul, ay_ + math.sin(a_) * 0.06 * r * pul,
                       ax_ + math.cos(a_) * 0.17 * r * pul, ay_ + math.sin(a_) * 0.17 * r * pul, P("#e8213a", 7))


def draw_hair_back(c, st, r, t, turn, back, pony_pts=None):
    h = st["hair"]
    col = st["hair_c"]
    dark = mix(col, "#000000", 0.25)
    if h == "lea" and pony_pts:
        # tapered ponytail polygon along the chain (behind the head)
        left, right = [], []
        n = len(pony_pts)
        for i, (x, y) in enumerate(pony_pts):
            if i == 0:
                dx, dy = pony_pts[1][0] - x, pony_pts[1][1] - y
            else:
                dx, dy = x - pony_pts[i - 1][0], y - pony_pts[i - 1][1]
            d = math.hypot(dx, dy) or 1
            nx, ny = -dy / d, dx / d
            wv = r * (0.2 + 0.1 * math.sin(math.pi * i / (n - 1)) - 0.17 * (i / (n - 1)) ** 2)
            left.append((x + nx * wv, y + ny * wv))
            right.append((x - nx * wv, y - ny * wv))
        pts = left + right[::-1]
        p = skia.Path()
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        c.drawPath(p, P(INK, 9))
        c.drawPath(p, P(col))
        c.drawPath(p, P(dark, 3, 0.5))
    if h == "mom":
        bx, by = -0.05 * r - turn * 0.2 * r, -0.98 * r
        circle(c, bx, by, 0.4 * r, col, stroke=INK, sw=5)
        c.drawArc(skia.Rect.MakeLTRB(bx - 0.28 * r, by - 0.28 * r, bx + 0.28 * r, by + 0.28 * r), 200, 120, False,
                  P(dark, 4))
    if h == "buns":
        for sx_ in (-1, 1):
            circle(c, sx_ * 0.62 * r, -0.78 * r, 0.32 * r, col, stroke=INK, sw=5)
    if h == "bob":
        p = skia.Path()
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-1.12 * r, -1.05 * r, 1.12 * r, 0.62 * r), 0.7 * r,
                                         0.7 * r))
        c.drawPath(p, P(INK, 10))
        c.drawPath(p, P(col))
    if h == "curls":
        for k in range(9):
            a = math.radians(160 + k * 27.5)
            circle(c, math.cos(a) * 0.9 * r, math.sin(a) * 0.82 * r - 0.08 * r, 0.33 * r, col, stroke=INK, sw=5)


def draw_hair_front(c, st, r, t, turn, back):
    h = st["hair"]
    col = st["hair_c"]
    hl = mix(col, "#ffffff", 0.22)
    sh = turn * 0.12 * r
    if back:
        # back of the head: mostly hair
        if h in ("bald",):
            c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 20, 140, False, P(col, 0.35 * r))
            return
        p = skia.Path()
        p.addCircle(0, 0, r * 0.985)
        c.save()
        c.clipPath(p, doAntiAlias=True)
        ellipse(c, 0, -0.1 * r, 1.05 * r, 0.98 * r, col)
        ellipse(c, -0.3 * r, -0.45 * r, 0.35 * r, 0.18 * r, hl, a=0.5)
        c.restore()
        c.drawCircle(0, 0, r, P(INK, 6))
        if h == "lea":
            ellipse(c, -0.0 * r, -0.86 * r, 0.16 * r, 0.12 * r, "#e0303e", stroke=INK, sw=4)
        if h == "mom":
            circle(c, 0, -0.92 * r, 0.4 * r, col, stroke=INK, sw=5)
        return
    if h in ("lea", "mom", "bob", "short", "buns"):
        p = skia.Path()
        if h == "mom":
            # sleek cap with side part
            p.moveTo(-1.02 * r, 0.05 * r)
            p.cubicTo(-1.12 * r, -1.38 * r, 1.08 * r, -1.42 * r, 1.03 * r, 0.05 * r)
            p.quadTo(0.85 * r, -0.4 * r, 0.25 * r + sh, -0.55 * r)
            p.quadTo(-0.35 * r + sh, -0.42 * r, -0.75 * r, -0.2 * r)
            p.quadTo(-0.9 * r, -0.05 * r, -1.02 * r, 0.05 * r)
        elif h == "short":
            p.moveTo(-1.02 * r, -0.05 * r)
            p.cubicTo(-1.12 * r, -1.4 * r, 1.12 * r, -1.4 * r, 1.02 * r, -0.05 * r)
            p.lineTo(0.7 * r, -0.45 * r)
            p.lineTo(0.35 * r + sh, -0.38 * r)
            p.lineTo(0.0 + sh, -0.5 * r)
            p.lineTo(-0.35 * r + sh, -0.4 * r)
            p.lineTo(-0.7 * r, -0.45 * r)
            p.close()
        else:
            # lea / bob / buns: cap with a side-swept fringe
            p.moveTo(-1.03 * r, 0.12 * r)
            p.cubicTo(-1.14 * r, -1.42 * r, 1.14 * r, -1.42 * r, 1.03 * r, 0.12 * r)
            p.quadTo(0.95 * r, -0.28 * r, 0.62 * r + sh, -0.4 * r)
            p.quadTo(0.2 * r + sh, -0.2 * r, -0.18 * r + sh, -0.3 * r)
            p.quadTo(-0.55 * r + sh, -0.42 * r, -0.8 * r, -0.2 * r)
            p.quadTo(-0.95 * r, -0.05 * r, -1.03 * r, 0.12 * r)
        p.close()
        c.save()
        c.clipPath(skia.Path().addCircle(0, 0, r * 1.04), doAntiAlias=True)
        c.drawPath(p, P(col))
        c.drawPath(p, P(INK, 5))
        # glossy highlight
        hp_ = skia.Path()
        hp_.moveTo(-0.55 * r, -0.62 * r)
        hp_.quadTo(-0.1 * r, -0.86 * r, 0.35 * r, -0.72 * r)
        c.drawPath(hp_, P(hl, 0.07 * r, 0.65))
        c.restore()
        c.drawCircle(0, 0, r, P(INK, 6))
    elif h == "bald":
        for sx_ in (-1, 1):
            p = skia.Path()
            p.moveTo(sx_ * 0.98 * r, -0.3 * r)
            p.quadTo(sx_ * 1.15 * r, 0.0, sx_ * 0.95 * r, 0.3 * r)
            p.quadTo(sx_ * 0.8 * r, 0.0, sx_ * 0.98 * r, -0.3 * r)
            c.drawPath(p, P(col))
            c.drawPath(p, P(INK, 4))
        ellipse(c, -0.35 * r, -0.62 * r, 0.22 * r, 0.1 * r, "#ffffff", a=0.9)
    elif h == "curls":
        for k in range(6):
            a = math.radians(200 + k * 28)
            circle(c, math.cos(a) * 0.85 * r, math.sin(a) * 0.78 * r - 0.1 * r, 0.26 * r, col, stroke=INK, sw=4)
        c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 10, 160, False, P(INK, 6))


def draw_accessories(c, st, r, turn, t, extra, ear_pts=None):
    fx = turn * 0.32 * r
    if st.get("glasses"):
        for side in (-1, 1):
            ex = fx + side * 0.36 * r
            c.drawCircle(ex, 0.08 * r, 0.27 * r, P(INK, 5))
            c.drawCircle(ex, 0.08 * r, 0.27 * r, P("#bfe6ff", a=0.18))
        c.drawLine(fx - 0.1 * r, 0.04 * r, fx + 0.1 * r, 0.04 * r, P(INK, 5))
    if st.get("mustache"):
        p = skia.Path()
        mx, my = fx, 0.36 * r
        p.moveTo(mx, my)
        p.cubicTo(mx - 0.15 * r, my - 0.12 * r, mx - 0.35 * r, my + 0.02 * r, mx - 0.38 * r, my + 0.1 * r)
        p.cubicTo(mx - 0.25 * r, my + 0.08 * r, mx - 0.1 * r, my + 0.1 * r, mx, my + 0.06 * r)
        p.cubicTo(mx + 0.1 * r, my + 0.1 * r, mx + 0.25 * r, my + 0.08 * r, mx + 0.38 * r, my + 0.1 * r)
        p.cubicTo(mx + 0.35 * r, my + 0.02 * r, mx + 0.15 * r, my - 0.12 * r, mx, my)
        c.drawPath(p, P("#8d8a99"))
        c.drawPath(p, P(INK, 4))
    if st.get("earrings") and ear_pts:
        for (ax, ay), (bx, by) in ear_pts:
            c.drawLine(ax, ay, bx, by, P("#c99a2e", 3))
            c.drawCircle(bx, by + 0.07 * r, 0.08 * r, P("#f1c24b", 4.5))
            c.drawCircle(bx, by + 0.07 * r, 0.08 * r, P(INK, 1.5))


def draw_head(c, st, x, y, r, expr, t, look=(0, 0), turn=0.0, talk=0.0, seed=0, extra=None, back=False,
              tilt=0.0, pony_pts=None, ear_pts=None, light=None):
    extra = extra or {}
    c.save()
    c.translate(x, y)
    if pony_pts:
        pony_local = [(px - x, py - y) for px, py in pony_pts]
    else:
        pony_local = None
    c.rotate(tilt)
    if pony_local:
        tr = math.radians(-tilt)
        pony_local = [(px * math.cos(tr) - py * math.sin(tr), px * math.sin(tr) + py * math.cos(tr))
                      for px, py in pony_local]
    draw_hair_back(c, st, r, t, turn, back, pony_local)
    # head volume: soft radial gradient + outline
    c.drawCircle(0, 0, r, shader_paint(radial(-0.3 * r, -0.35 * r, 1.45 * r, ["#ffffff", "#ffffff", "#ddd6ea"],
                                              [0, 0.55, 1])))
    if light:
        c.save()
        c.clipPath(skia.Path().addCircle(0, 0, r), doAntiAlias=True)
        lx = light.get("dx", 1)
        c.drawCircle(lx * 0.25 * r, 0, r * 1.02, P(light.get("rim", "#ffe9b8"), 0.12 * r, light.get("rim_a", 0.0)))
        c.restore()
    if extra.get("swapglow"):
        g = extra["swapglow"]
        c.drawCircle(0, 0, r * 1.15, P(g[0], 10 + 4 * math.sin(t * 6), g[1], blur=8))
    c.drawCircle(0, 0, r, P(INK, 6))
    if not back:
        draw_face(c, st, r, expr, t, look, turn, talk, seed, extra)
        if extra.get("lipstick_smear"):
            pass
    draw_hair_front(c, st, r, t, turn, back)
    if pony_local and st["hair"] == "lea":
        sx_, sy_ = pony_local[0]
        ellipse(c, sx_, sy_, 0.15 * r, 0.12 * r, "#e0303e", stroke=INK, sw=4)
    if not back:
        draw_accessories(c, st, r, turn, t, extra, ear_pts)
    c.restore()


def draw_torso(c, st, sk, t):
    s_c, d_c = st["top_c"], st.get("top_d", mix(st["top_c"], "#000000", 0.2))
    chest, hip = sk["chest"], sk["hip"]
    sh_w = st["sh_w"]
    hw = st["hip_w"] + 14
    L = math.radians(sk["lean"])
    ux, uy = math.cos(L), math.sin(L)
    top = st["top"]
    p = skia.Path()
    cx_, cy_ = chest
    hx_, hy_ = hip
    tw = sh_w + 20
    p.moveTo(cx_ - tw * ux, cy_ - tw * uy + 4)
    p.quadTo(cx_, cy_ - 16, cx_ + tw * ux, cy_ + tw * uy + 4)
    p.quadTo(hx_ + (hw + 10) * ux + 6, (cy_ + hy_) / 2, hx_ + hw * ux, hy_ + 16 + hw * uy)
    p.quadTo(hx_, hy_ + 26, hx_ - hw * ux, hy_ + 16 - hw * uy)
    p.quadTo(hx_ - (hw + 10) * ux - 6, (cy_ + hy_) / 2, cx_ - tw * ux, cy_ - tw * uy + 4)
    p.close()
    c.drawPath(p, P(INK, 11))
    c.drawPath(p, shader_paint(linear(cx_ - tw, cy_, cx_ + tw, cy_, [mix(s_c, "#ffffff", 0.12), s_c, d_c],
                                      [0, 0.5, 1])))
    c.save()
    c.clipPath(p, doAntiAlias=True)
    if top == "hoodie":
        # hood collar + kangaroo pocket + strings
        ellipse(c, cx_, cy_ + 2, sh_w * 0.95, 22, d_c)
        ellipse(c, cx_, cy_ - 2, sh_w * 0.75, 14, mix(d_c, "#000000", 0.15))
        pk = skia.Path()
        pyy = hy_ - 18
        pk.moveTo(hx_ - hw * 0.7, pyy)
        pk.lineTo(hx_ + hw * 0.7, pyy)
        pk.lineTo(hx_ + hw * 0.85, pyy - 40)
        pk.lineTo(hx_ - hw * 0.85, pyy - 40)
        pk.close()
        c.drawPath(pk, P(d_c, a=0.6))
        c.drawPath(pk, P(INK, 3, 0.5))
    elif top in ("blazer", "suit", "cardigan"):
        inner = st.get("inner_c", "#ffffff")
        v = skia.Path()
        v.moveTo(cx_ - 24, cy_ - 8)
        v.lineTo(cx_ + 24, cy_ - 8)
        v.lineTo(cx_ + 4, cy_ + (hy_ - cy_) * 0.55)
        v.lineTo(cx_ - 4, cy_ + (hy_ - cy_) * 0.55)
        v.close()
        c.drawPath(v, P(inner))
        if st.get("tie"):
            tp = path_poly([(cx_ - 7, cy_ - 4), (cx_ + 7, cy_ - 4), (cx_ + 10, cy_ + 60), (cx_, cy_ + 74),
                            (cx_ - 10, cy_ + 60)])
            c.drawPath(tp, P(st["tie"]))
            c.drawPath(tp, P(INK, 3))
        for sgn in (-1, 1):
            lp = path_poly([(cx_ + sgn * 24, cy_ - 8), (cx_ + sgn * 4, cy_ + (hy_ - cy_) * 0.55),
                            (cx_ + sgn * 30, cy_ + 30)])
            c.drawPath(lp, P(mix(s_c, "#000000", 0.1)))
            c.drawPath(lp, P(INK, 3, 0.7))
        if top != "cardigan":
            circle(c, cx_ + 2, cy_ + (hy_ - cy_) * 0.7, 4, INK)
        if st.get("pearls"):
            for k in range(9):
                a = math.radians(200 + k * 17.5)
                circle(c, cx_ + math.cos(a) * -22, cy_ + 6 + math.sin(a) * -18, 4.5, "#fffaf0", stroke=INK, sw=1.5)
    elif top == "shirt":
        c.drawLine(cx_, cy_, hx_, hy_, P(d_c, 3))
        for k in range(4):
            circle(c, lerp(cx_, hx_, 0.2 + k * 0.2) + 5, lerp(cy_, hy_, 0.2 + k * 0.2), 3, INK)
    c.restore()
    if top == "hoodie" and sk.get("strings"):
        for pts in sk["strings"]:
            pp = skia.Path()
            pp.moveTo(*pts[0])
            for q in pts[1:]:
                pp.lineTo(*q)
            c.drawPath(pp, P("#ffffff", 4))
            c.drawCircle(pts[-1][0], pts[-1][1], 4, P("#ffffff"))
            c.drawCircle(pts[-1][0], pts[-1][1], 4, P(INK, 1.5))


def draw_actor(c, a, t, light=None):
    st = a.st
    sk = a.skeleton(t)
    s = a.s
    x, y = sk["x"], sk["y"]
    f = a.facing(t)
    ps = sk["pose"]
    expr = a.expr(t)
    look = a.look(t)
    turn = clamp(f * 0.35 + look[0] * 0.25, -0.7, 0.7) if not a.extra.get("front_face") else 0
    lk = (look[0] + f * 0.3, look[1])
    back = a.extra.get("back", False)
    # physics: ponytail + earrings + hoodie strings (in world space, simulated over the last second)
    pony = None
    if st["hair"] == "lea" and a.lie is None and not a.extra.get("nopony"):
        pony = chain_sim(lambda tt_: a.anchor_world(tt_, "pony"), t, n=6, seg=15 * s * st["r"] / 80,
                         rest_dir=(-0.85 * f, 0.5), grav=700, damp=0.86, stiff=900 * s)
    ears = None
    if st.get("earrings") and a.lie is None:
        ears = []
        for w_ in ("earA", "earB"):
            pts = chain_sim(lambda tt_, w_=w_: a.anchor_world(tt_, w_), t, n=2, seg=13 * s, hist=0.6, grav=1600,
                            damp=0.86)
            ears.append(pts)
    c.save()
    c.translate(x, y)
    if a.lie is not None:
        c.rotate(a.lie)
    c.scale(s, s)
    # squash & stretch on hops
    for (th, hh, dur) in a.hops:
        if th + dur - 0.02 <= t < th + dur + 0.18:
            k = (t - th - dur) / 0.2
            sq = 0.12 * math.sin(clamp(k) * math.pi)
            c.scale(1 + sq, 1 - sq)
    if not a.extra.get("no_shadow"):
        soft_shadow(c, 0, 0, 70, 14, 0.25)
    # legs
    if not ps.get("sit") or a.extra.get("show_legs"):
        bc = st["bottom_c"]
        if ps.get("kneel"):
            limb(c, sk["hipA"], sk["knA"], bc, 30)
            limb(c, sk["hipB"], sk["knB"], bc, 30)
        else:
            limb2(c, sk["hipA"], sk["knA"], sk["ftA"], bc, 36, mix(bc, "#000000", 0.3))
            limb2(c, sk["hipB"], sk["knB"], sk["ftB"], bc, 36, mix(bc, "#000000", 0.3))
            for ft, sgn in ((sk["ftA"], -1), (sk["ftB"], 1)):
                ellipse(c, ft[0] + sgn * 10, ft[1] - 6, 30, 15, st["shoe_c"], stroke=INK, sw=4.5)
                if st["shoe_c"] == "#b3182f":
                    c.drawLine(ft[0] + sgn * 26, ft[1] - 4, ft[0] + sgn * 30, ft[1] + 8, P(INK, 5))
    else:
        bc = st["bottom_c"]
        hipA, hipB = sk["hipA"], sk["hipB"]
        for hp_, sgn in ((hipA, -1), (hipB, 1)):
            kn = (hp_[0] + sgn * 6, hp_[1] + 30)
            ft = (kn[0] + sgn * 4, -8.0)
            limb2(c, hp_, kn, ft, bc, 36, mix(bc, "#000000", 0.3))
            ellipse(c, ft[0] + sgn * 6, ft[1] - 4, 30, 15, st["shoe_c"], stroke=INK, sw=4.5)
    head_xy = sk["head"]
    # hoodie strings physics
    if st["top"] == "hoodie" and a.lie is None:
        strings = []
        for dx in (-12, 12):
            def anc(tt_, dx=dx):
                s2 = a.skeleton(tt_)
                return s2["x"] / s + s2["chest"][0] + dx, s2["y"] / s + s2["chest"][1] + 14
            pts = chain_sim(anc, t, n=4, seg=11, hist=0.6, grav=1500, damp=0.85)
            strings.append([(px - x / s, py - y / s) for px, py in pts])
        sk["strings"] = strings
    front = ps.get("front", False)

    def arms():
        sc = st["top_c"]
        for sh, el, hd, hk in ((sk["shA"], sk["elA"], sk["hdA"], "handA"), (sk["shB"], sk["elB"], sk["hdB"], "handB")):
            limb2(c, sh, el, hd, sc, 30, st.get("top_d"))
            ang = math.degrees(math.atan2(hd[1] - el[1], hd[0] - el[0]))
            kind = ps.get(hk, "open" if hk == "handB" and ps.get("handB") else "fist" if False else ps.get(hk, "open"))
            if kind == "hold":
                kind = "fist"
            glove(c, hd[0], hd[1], 17, kind, ang if kind == "point" else ang - 90 if hk == "handB" else ang - 90)
            if a.extra.get("nails"):
                c.drawCircle(hd[0], hd[1] + 12, 4, P("#d0213d"))

    if not front:
        arms()
    draw_torso(c, st, sk, t)
    if a.hold_item_a:
        a.hold_item_a(c, sk["hdA"][0], sk["hdA"][1], t)
    if not back:
        pass
    c.restore()
    # head drawn in world space (physics points are world space)
    hx, hy = x + head_xy[0] * s, y + head_xy[1] * s
    if a.lie is not None:
        ang = math.radians(a.lie)
        hx = x + (head_xy[0] * math.cos(ang) - head_xy[1] * math.sin(ang)) * s
        hy = y + (head_xy[0] * math.sin(ang) + head_xy[1] * math.cos(ang)) * s
    c.save()
    c.translate(hx, hy)
    c.scale(s, s)
    pony_l = [((px - hx) / s, (py - hy) / s) for px, py in pony] if pony else None
    ears_l = None
    if ears:
        ears_l = [(((p[0][0] - hx) / s, (p[0][1] - hy) / s), ((p[1][0] - hx) / s, (p[1][1] - hy) / s)) for p in ears]
    draw_head(c, st, 0, 0, st["r"], expr, t, lk, turn, sk["talk"], a.seed, a.extra, back,
              sk["tilt"] + (a.lie or 0), pony_l, ears_l, light)
    c.restore()
    if front:
        c.save()
        c.translate(x, y)
        if a.lie is not None:
            c.rotate(a.lie)
        c.scale(s, s)
        arms()
        c.restore()
    if a.hold_item:
        hdx, hdy = sk["hdB"]
        a.hold_item(c, x + hdx * s, y + hdy * s, s, t)
    return sk
