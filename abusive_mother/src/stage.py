"""Shot framework: timeline anchors, talk curves, camera rigs, stage compositing, grades, transitions."""
import json
import math
import os
import random

import numpy as np
import skia

from core import (W, H, C, P, INK, Cam, clamp, lerp, smooth, ease_io, ease_out, back_out, prog, win, noise1, mix,
                  shader_paint, linear, radial, rect, text, glow)
from rig import Actor, draw_actor, STYLES
from sets import draw_set

WORK = os.environ.get("VIDEO_WORK", "/tmp/claude-0/s/431173109263/scratchpad/work")
D = json.load(open(os.path.join(WORK, "build", "lines.json")))
LN = D["lines"]
DUR = D["dur"]
FPS = 30

# ------------------------------------------------------------------ anchors


def S(i):
    return LN[i]["s"]


def E(i):
    return LN[i]["e"]


def _norm(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def WT(i, word, occ=1):
    n = 0
    for (s, e, w) in LN[i]["words"]:
        if _norm(w).startswith(_norm(word)):
            n += 1
            if n == occ:
                return s
    return S(i)


def WE(i, word, occ=1):
    n = 0
    for (s, e, w) in LN[i]["words"]:
        if _norm(w).startswith(_norm(word)):
            n += 1
            if n == occ:
                return e
    return E(i)


# ------------------------------------------------------------------ lip-sync curves per speaking body
NFR = int(DUR * FPS) + 10
TALK = {}
for code in "NLMBOTE":
    arr = np.zeros(NFR, dtype=np.float32)
    for l in LN:
        if l["sp"] != code:
            continue
        f0 = int(l["s"] * FPS)
        env = l["env"]
        for k, v in enumerate(env):
            if f0 + k < NFR:
                arr[f0 + k] = v
    # smooth a little so mouths don't flicker
    arr = np.convolve(arr, np.array([0.25, 0.5, 0.25]), mode="same")
    TALK[code] = arr


def talkf(code):
    arr = TALK[code]

    def f(t):
        k = int(t * FPS)
        return float(arr[k]) if 0 <= k < NFR else 0.0
    return f


BODY = {"lea": "L", "mom": "M", "boss": "B", "oma": "O", "teacher": "T", "emma": "E", "sab14": "X"}

STYLES["lea_m"] = dict(STYLES["lea"], lips="#d02b45")          # Lea's body with Mom inside (lipstick!)
STYLES["sab14"] = dict(STYLES["lea"], hair_c="#5e1a2b", top_c="#8a1f3a", top_d="#661528", bottom_c="#3b3550")
STYLES["mom_l"] = dict(STYLES["mom"])                           # Mom's body with Lea inside


def mk(who, x, y=900, s=1.0, f=1, pose="stand", expr="neutral", swapped=False, talk=True, z=0):
    st_key = who
    a = Actor("lea" if who == "lea_m" else who if who in STYLES and who != "mom_l" else "mom", x, y, s, f, pose,
              expr, z=z)
    if who == "lea_m":
        a.st = STYLES["lea_m"]
        a.extra["swapglow"] = ("#e0405a", 0.45)
    elif who == "mom_l":
        a.st = STYLES["mom_l"]
        a.extra["swapglow"] = ("#25d0bd", 0.45)
    elif who == "sab14":
        a.st = STYLES["sab14"]
    base = {"lea_m": "lea", "mom_l": "mom"}.get(who, who)
    if talk and base in BODY and BODY[base] in TALK:
        a.talk_fn = talkf(BODY[base])
    return a


# ------------------------------------------------------------------ cameras
def kc(*keys):
    """Keyframed camera. keys: (t, x, y, z[, rot])."""
    ks = [k if len(k) == 5 else (*k, 0.0) for k in keys]

    def f(t):
        if t <= ks[0][0]:
            return ks[0][1:]
        for a, b in zip(ks, ks[1:]):
            if a[0] <= t < b[0]:
                k = ease_io((t - a[0]) / max(1e-3, b[0] - a[0]))
                return tuple(lerp(a[i], b[i], k) for i in range(1, 5))
        return ks[-1][1:]
    return f


def snap(base, t_snap, z_mul=1.35, dur=0.18, x=None, y=None):
    """Snap-zoom on top of a camera at t_snap."""
    def f(t):
        cx, cy, z, r = base(t)
        if t >= t_snap:
            k = ease_out((t - t_snap) / dur)
            z *= lerp(1, z_mul, k)
            if x is not None:
                cx = lerp(cx, x, k)
            if y is not None:
                cy = lerp(cy, y, k)
        return cx, cy, z, r
    return f


def follow(actor, z, t0, t1, z1=None, dx=0, dy=40):
    def f(t):
        hx, hy = actor.head_world(t)
        k = ease_io((t - t0) / max(1e-3, t1 - t0))
        return hx + dx, hy + dy, lerp(z, z1 if z1 else z, k), 0.0
    return f


SHAKES = []      # (t, amp, decay)


def shake(t0, amp=18, decay=7):
    SHAKES.append((t0, amp, decay))


def shake_off(t):
    dx = dy = dr = 0.0
    for (t0, amp, dec) in SHAKES:
        if t0 <= t < t0 + 1.2:
            k = math.exp(-(t - t0) * dec) * amp
            dx += k * math.sin((t - t0) * 70)
            dy += k * 0.7 * math.cos((t - t0) * 83)
            dr += k * 0.03 * math.sin((t - t0) * 50)
    return dx, dy, dr


def cam_at(camf, t, hand=1.0):
    cx, cy, z, r = camf(t)
    sx, sy, sr = shake_off(t)
    cx += (7 * noise1(t * 0.55, 1) + sx) / max(z, 0.5) * hand
    cy += (5 * noise1(t * 0.47, 2) + sy) / max(z, 0.5) * hand
    r += 0.35 * noise1(t * 0.33, 3) * hand + sr
    return Cam(cx, cy, z, r)


# ------------------------------------------------------------------ grades
def grade(c, kind, a=1.0, t=0.0):
    if a <= 0 or not kind:
        return
    if kind == "night":
        p = P("#283a7a", a=0.5 * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
        p2 = P("#1a2356", a=0.25 * a)
        c.drawRect(skia.Rect.MakeWH(W, H), p2)
    elif kind == "warm":
        p = P("#ffb46b", a=0.16 * a)
        p.setBlendMode(skia.BlendMode.kSoftLight)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
        glow(c, W * 0.2, H * 0.1, 900, "#ffd59a", 0.18 * a)
    elif kind == "cold":
        p = P("#4d8fe0", a=0.32 * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    elif kind == "red":
        p = P("#ff1e3c", a=0.38 * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
        c.drawRect(skia.Rect.MakeWH(W, H), shader_paint(radial(W / 2, H / 2, 1100, ["#ff0000", "#ff0000"],
                                                                [0.5, 1], [0.0, 0.45 * a])))
    elif kind == "gray":
        p = skia.Paint()
        p.setColor(C("#808080", a * 0.6))
        p.setBlendMode(skia.BlendMode.kSaturation)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    elif kind == "sepia":
        p = skia.Paint()
        p.setColor(C("#808080", a))
        p.setBlendMode(skia.BlendMode.kSaturation)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
        p = P("#c08a4a", a=0.35 * a)
        p.setBlendMode(skia.BlendMode.kMultiply)
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    elif kind == "dark":
        c.drawRect(skia.Rect.MakeWH(W, H), P("#05030c", a=a))


def vignette(c, a=0.55):
    c.drawRect(skia.Rect.MakeWH(W, H), shader_paint(radial(W / 2, H / 2, 1250, ["#0b0716", "#0b0716"],
                                                            [0.45, 1.0], [0.0, a])))


_grain = []


def grain(c, t, a=0.05):
    if not _grain:
        rng = np.random.default_rng(7)
        for k in range(4):
            arr = (rng.random((256, 256)) * 255).astype(np.uint8)
            rgba = np.dstack([arr, arr, arr, np.full_like(arr, 255)])
            img = skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)
            _grain.append(img)
    img = _grain[int(t * 30) % 4]
    p = skia.Paint()
    p.setShader(img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions()))
    p.setAlphaf(a)
    p.setBlendMode(skia.BlendMode.kOverlay)
    c.drawRect(skia.Rect.MakeWH(W, H), p)


# ------------------------------------------------------------------ stage
def stage(c, t, set_name, actors, camf, before=None, fg=None, ui=None, grade_kind=None, grade_a=1.0, blur=None,
          par=0.97, light=None, hand=1.0, vig=0.5, dof=True, bg_extra=None):
    cam = cam_at(camf, t, hand)
    if set_name and set_name != "void":
        # keep the visible area inside the painted set (set image spans -MX..W+MX, -MY..H+MY)
        from sets import MX, MY
        zp = 1 + (cam.z - 1) * par
        if zp > 0.9:
            sl = 18 + abs(cam.rot) * 9
            for attr, half, m, full in (("cy", H / 2, MY, H), ("cx", W / 2, MX, W)):
                lo = -m + half / zp + sl / zp
                hi = full + m - half / zp - sl / zp
                if lo < hi:
                    v = getattr(cam, attr)
                    vp = full / 2 + (v - full / 2) * par
                    vp2 = clamp(vp, lo, hi)
                    if vp2 != vp:
                        setattr(cam, attr, full / 2 + (vp2 - full / 2) / par)
    if set_name:
        c.save()
        cam.apply(c, par)
        b = blur if blur is not None else (clamp((cam.z - 1.0) * 3.2, 0, 9) if dof else 0)
        draw_set(c, set_name, round(b * 2) / 2)
        if bg_extra:
            bg_extra(c, t)
        c.restore()
    else:
        c.clear(C("#0b0716"))
    c.save()
    cam.apply(c, 1.0)
    if before:
        before(c, t)
    for a in sorted(actors, key=lambda a: a.z):
        draw_actor(c, a, t, light)
    if fg:
        fg(c, t)
    c.restore()
    if grade_kind:
        ga = grade_a(t) if callable(grade_a) else grade_a
        grade(c, grade_kind, ga, t)
    vignette(c, vig)
    if ui:
        ui(c, t)
    return cam


def ots_head(c, x, y, r, who="lea", blur=7.0, t=0.0, f=1):
    """Big out-of-focus back of a head + shoulders in the foreground (over-the-shoulder shot)."""
    from rig import draw_head
    st = STYLES[who]
    sc = r / st["r"]
    p = skia.Paint()
    p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    c.saveLayer(None, p)
    c.translate(x, y)
    c.scale(sc, sc)
    R = st["r"]
    sh = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-R * 1.7, R * 0.75, R * 1.7, R * 3.4), R * 0.8, R * 0.8)
    c.drawRRect(sh, P(st["top_c"]))
    c.drawRRect(sh, P(INK, 6))
    if st["hair"] == "lea":
        pp = skia.Path()
        pp.moveTo(-R * 0.1, -R * 0.8)
        pp.quadTo(R * 0.9 + 12 * math.sin(t * 2), -R * 0.2, R * 0.55 + 10 * math.sin(t * 2.3), R * 0.9)
        pp.quadTo(R * 0.4, -R * 0.1, -R * 0.1, -R * 0.55)
        c.drawPath(pp, P(st["hair_c"]))
        c.drawPath(pp, P(INK, 5))
    draw_head(c, st, 0, 0, R, "neutral", t, back=True)
    c.restore()


# ------------------------------------------------------------------ shot registry + render
SHOTS = []


def shot(t0, trans=None):
    def deco(fn):
        SHOTS.append((t0, fn, trans))
        return fn
    return deco


def render_frame(c, t):
    if not SHOTS:
        return
    order = sorted(SHOTS, key=lambda s: s[0])
    cur = order[0]
    for sh in order:
        if t >= sh[0]:
            cur = sh
    t0, fn, trans = cur
    dt = t - t0
    if trans == "whip" and dt < 0.22:
        k = 1 - ease_out(dt / 0.22)
        p = skia.Paint()
        p.setImageFilter(skia.ImageFilters.Blur(70 * k + 0.1, 0.1))
        c.saveLayer(None, p)
        c.translate(W * 0.35 * k, 0)
        fn(c, t)
        c.restore()
    else:
        fn(c, t)
    if trans == "flash" and dt < 0.35:
        c.drawRect(skia.Rect.MakeWH(W, H), P("#ffffff", a=1 - dt / 0.35))
    if trans == "dip" and dt < 0.35:
        c.drawRect(skia.Rect.MakeWH(W, H), P("#000000", a=1 - dt / 0.35))
    grain(c, t, 0.045)
    # global fade in/out
    if t < 0.4:
        c.drawRect(skia.Rect.MakeWH(W, H), P("#000000", a=1 - t / 0.4))
    if t > DUR - 1.2:
        c.drawRect(skia.Rect.MakeWH(W, H), P("#000000", a=clamp((t - (DUR - 1.2)) / 1.0)))
