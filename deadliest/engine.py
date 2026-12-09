"""Scene engine v2: camera moves, varied transitions, impact events (shake/flash/glitch),
word-pop captions with highlights, countdown HUD, parallax dust."""
import json
import math
import os
import re
import sys
from functools import lru_cache

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.append(os.path.join(os.path.dirname(HERE), "inflation"))

from gfx import (W, H, CX, CY, WHITE, GOLD, GREY, DIM, RED, CYAN, PINK, PURPLE, GREEN, ORANGE, BG, text, text_w,
                 clamp, lerp, smooth, ease_out, ease_in, ease_io, back_out, prog, fillp, stroke, color,
                 rrect, dot)  # noqa: E402

TL = json.load(open(os.path.join(HERE, "build", "timeline.json")))
DURATION = TL["duration"]
SCENE_FUNCS = {}
META = {}   # id -> dict(trans, cam, events, accent)


def scene(name, trans="dip", cam=None, events=None, accent=GOLD):
    def deco(fn):
        SCENE_FUNCS[name] = fn
        META[name] = dict(trans=trans, cam=cam, events=events, accent=accent)
        return fn
    return deco


class S:
    def __init__(self, sc, idx):
        self.id = sc["id"]
        self.idx = idx
        self.start = sc["start"]
        self.end = sc["end"]
        self.dur = self.end - self.start
        self.lines = sc["lines"]
        self.chapter = sc["chapter"]

    def c(self, i):
        i = min(i, len(self.lines) - 1)
        return self.lines[i]["start"] - self.start

    def e(self, i):
        i = min(i, len(self.lines) - 1)
        return self.lines[i]["end"] - self.start

    def w(self, i, word, nth=0, frac=0.5, end=False):
        ln = self.lines[min(i, len(self.lines) - 1)]
        k = 0
        for wd in ln["words"]:
            s = wd["w"].strip().lower().strip(".,!?;:\"'“”")
            if s.startswith(word.lower()):
                if k == nth:
                    return (wd["e"] if end else wd["s"]) - self.start
                k += 1
        return ln["start"] + (ln["end"] - ln["start"]) * frac - self.start


SCENES = [S(sc, i) for i, sc in enumerate(TL["scenes"])]
BYID = {s.id: s for s in SCENES}
CHAPTERS = []
_cur = None
for s_ in SCENES:
    if s_.chapter:
        _cur = s_.chapter
    CHAPTERS.append(_cur)

RANKS = {"china": 6, "greece": 5, "germany": 4, "yugo": 3, "zim": 2, "hungary": 1, "zeros": 1}
RANK_COL = {6: GOLD, 5: CYAN, 4: ORANGE, 3: PURPLE, 2: GREEN, 1: RED}
HUD_SCENES = ["china", "greece", "germany", "feedback", "loop", "subscribe", "yugo", "zim", "hungary", "zeros"]

_loaded = False
EVENTS = []  # (abs_time, kind, strength)


def load():
    global _loaded
    if _loaded:
        return
    import scenes  # noqa: F401
    for sc in SCENES:
        m = META.get(sc.id)
        if m and m["events"]:
            for ev in m["events"](sc):
                t, kind = ev[0], ev[1]
                st = ev[2] if len(ev) > 2 else 1.0
                EVENTS.append((sc.start + t, kind, st))
        # transitions make their own whoosh/flash events (audio uses these too)
        if sc.idx > 0 and m:
            tr = m["trans"]
            if tr in ("whip", "zoom"):
                EVENTS.append((sc.start - 0.18, "whoosh", 0.8))
            elif tr == "flash":
                EVENTS.append((sc.start, "flashcut", 1.0))
    EVENTS.sort()
    _loaded = True


def find_scene(T):
    lo, hi = 0, len(SCENES) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if SCENES[mid].start <= T:
            lo = mid
        else:
            hi = mid - 1
    return SCENES[lo]


# ------------------------------------------------------------------ camera
def cam_pose(sc, t):
    m = META.get(sc.id) or {}
    x, y, z, r = CX, CY, 1.0, 0.0
    kfs = m.get("cam")
    if kfs:
        for kf in kfs(sc):
            t0, d, kx, ky, kz, kr = kf
            u = ease_io(clamp((t - t0) / max(d, 1e-3)))
            if u <= 0:
                break
            x, y, z, r = lerp(x, kx, u), lerp(y, ky, u), lerp(z, kz, u), lerp(r, kr, u)
    z *= 1.0 + 0.03 * smooth(clamp(t / max(sc.dur, 1)))
    return x, y, z, r


def drift(T):
    dx = 5.5 * math.sin(T * 0.29) + 3.0 * math.sin(T * 0.71 + 1.3)
    dy = 4.0 * math.sin(T * 0.37 + 2.0) + 2.5 * math.sin(T * 0.83)
    rot = 0.16 * math.sin(T * 0.21) + 0.07 * math.sin(T * 0.53 + 1)
    return dx, dy, rot


def impacts(T):
    sx = sy = rot = zp = flash = glitch = 0.0
    for te, kind, s in EVENTS:
        if te > T:
            break
        dt = T - te
        if dt > 1.2:
            continue
        if kind in ("hit", "slam", "boom", "stamp"):
            k = s * math.exp(-dt * 7.5) * (1.6 if kind in ("slam", "boom") else 1.0)
            sx += 15 * k * math.sin(dt * 61 + te)
            sy += 11 * k * math.cos(dt * 53 + te * 2)
            rot += 0.45 * k * math.sin(dt * 37 + te)
            zp += 0.03 * s * math.exp(-dt * 9)
            if kind in ("slam", "boom"):
                flash = max(flash, 0.32 * s * math.exp(-dt * 11))
        elif kind == "flashcut":
            flash = max(flash, 0.75 * math.exp(-dt * 8))
        elif kind == "glitch":
            if dt < 0.32 * s:
                glitch = max(glitch, 1 - dt / (0.32 * s))
    return sx, sy, rot, zp, flash, glitch


# ------------------------------------------------------------------ background with parallax
class Dust:
    def __init__(self, seed=5):
        rng = np.random.default_rng(seed)
        self.layers = []
        for n, rr, par, al in ((160, (0.5, 1.3), 0.15, 0.35), (70, (1.0, 2.2), 0.35, 0.45), (22, (2.0, 3.6), 0.7, 0.3)):
            self.layers.append(dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H, n), r=rng.uniform(*rr, n),
                                    vx=rng.uniform(-5, 5, n), vy=rng.uniform(-9, -2, n), ph=rng.uniform(0, 6.3, n),
                                    a=rng.uniform(0.3, 1.0, n) * al, col=rng.integers(0, 5, n), par=par))
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - CX) / (W * 0.62)) ** 2 + ((yy - CY) / (H * 0.62)) ** 2)
        v = np.clip((d - 0.5) / 0.75, 0, 1) ** 1.5 * 0.9
        img = np.zeros((H, W, 4), np.uint8)
        img[..., 3] = (v * 255).astype(np.uint8)
        self.vign = skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType)

    def draw(self, cv, T, camx, camy, zoom):
        cv.clear(color(BG))
        cols = [(200, 205, 220), (200, 205, 220), (200, 205, 220), GOLD, CYAN]
        for L in self.layers:
            ox = -(camx - CX) * L["par"]
            oy = -(camy - CY) * L["par"]
            for i in range(len(L["x"])):
                x = (L["x"][i] + L["vx"][i] * T + ox) % W
                y = (L["y"][i] + L["vy"][i] * T + oy) % H
                al = L["a"][i] * (0.6 + 0.4 * math.sin(T * 0.8 + L["ph"][i]))
                cv.drawCircle(x, y, L["r"][i] * (1 + (zoom - 1) * L["par"]), fillp(cols[L["col"][i]], al))

    def vignette(self, cv):
        cv.drawImage(self.vign, 0, 0)


# ------------------------------------------------------------------ captions
@lru_cache(maxsize=512)
def cap_layout(cap, size=40, maxw=1560):
    toks = []
    for m in re.finditer(r"\*([^*]+)\*(\S*)|(\S+)", cap):
        if m.group(1):
            ws = m.group(1).split()
            ws[-1] += m.group(2) or ""
            for wd in ws:
                toks.append((wd, True))
        else:
            toks.append((m.group(3), False))
    sp = text_w(" ", size, "semibold")
    lines, cur, cw = [], [], 0
    for wd, hl in toks:
        ww = text_w(wd, size, "bold" if hl else "semibold")
        if cur and cw + sp + ww > maxw:
            lines.append((cur, cw))
            cur, cw = [], 0
        cur.append((wd, hl, ww))
        cw += (sp if cw else 0) + ww
    if cur:
        lines.append((cur, cw))
    out = []
    y = 128 if len(lines) == 1 else 106
    k = 0
    for ln, lw in lines:
        x = CX - lw / 2
        for wd, hl, ww in ln:
            out.append((wd, hl, x, y, k))
            x += ww + sp
            k += 1
        y += 54
    return tuple(out)


def draw_caption(cv, sc, t, a, accent):
    k = -1
    for i in range(len(sc.lines)):
        if sc.c(i) <= t + 0.02:
            k = i
    if k < 0:
        return
    cap = sc.lines[k]["cap"]
    if not cap:
        return
    # caption appears when its line starts; reuse the start of the first line that had this caption
    k0 = k
    while k0 > 0 and sc.lines[k0 - 1]["cap"] == cap:
        k0 -= 1
    t0 = sc.c(k0)
    nxt = sc.c(k + 1) if k + 1 < len(sc.lines) else None
    al = a
    if nxt is not None and sc.lines[k + 1]["cap"] != cap:
        al *= clamp((nxt - 0.02 - t) / 0.2)
    for wd, hl, x, y, i in cap_layout(cap):
        u = clamp((t - t0 - i * 0.045) / 0.16)
        if u <= 0:
            continue
        e = ease_out(u)
        yy = y + (1 - e) * 16
        if hl:
            text(cv, wd, x, yy, 40, accent, al * e, "bold", align="left", glow=0.55)
        else:
            text(cv, wd, x, yy, 40, WHITE, al * e, "semibold", align="left")


# ------------------------------------------------------------------ HUD
def draw_hud(cv, sc, T, a):
    if sc.id not in HUD_SCENES or a <= 0.01:
        return
    cur = RANKS.get(sc.id)
    # which ranks are already revealed
    done = set()
    for sid, r in RANKS.items():
        s2 = BYID.get(sid)
        if s2 and s2.start + 3.0 <= T:
            done.add(r)
    x0 = W - 64 - 5 * 46
    for i, r in enumerate((6, 5, 4, 3, 2, 1)):
        x = x0 + i * 46
        c = RANK_COL[r]
        if r == cur:
            rrect(cv, x - 19, 40, 38, 38, 10, c, 2.5, a, True, fill=c, fill_a=0.22)
            text(cv, str(r), x, 68, 24, c, a, "xbold", glow=0.5)
        elif r in done:
            rrect(cv, x - 17, 42, 34, 34, 9, c, 1.5, a * 0.55, False, fill=c, fill_a=0.08)
            text(cv, str(r), x, 67, 20, c, a * 0.6, "bold")
        else:
            rrect(cv, x - 17, 42, 34, 34, 9, DIM, 1.5, a * 0.6, False)
            text(cv, "?", x, 67, 20, GREY, a * 0.5, "bold")


# ------------------------------------------------------------------ glitch (RGB split + slices)
_CM = {}


def _chan(k):
    if k not in _CM:
        m = [0.0] * 20
        m[k * 5 + k] = 1.0
        m[18] = 1.0
        _CM[k] = skia.ColorFilters.Matrix(m)
    return _CM[k]


def apply_glitch(cv, surface, g, T):
    img = surface.makeImageSnapshot()
    cv.save()
    cv.resetMatrix()
    cv.clear(color(BG))
    off = 14 * g
    for k, dx in ((0, -off), (1, 0), (2, off)):
        p = skia.Paint(ColorFilter=_chan(k), BlendMode=skia.BlendMode.kPlus)
        cv.drawImage(img, dx, 0, skia.SamplingOptions(), p)
    rng = np.random.default_rng(int(T * 30))
    for _ in range(int(6 * g) + 1):
        y = rng.uniform(0, H)
        h = rng.uniform(8, 60)
        dx = rng.uniform(-60, 60) * g
        cv.drawImageRect(img, skia.Rect.MakeXYWH(0, y, W, h), skia.Rect.MakeXYWH(dx, y, W, h))
    cv.restore()


# ------------------------------------------------------------------ frame
DUST = None


def render_frame(cv, T, surface=None):
    global DUST
    load()
    if DUST is None:
        DUST = Dust()
    sc = find_scene(T)
    t = T - sc.start
    m = META.get(sc.id) or {}
    nxt = SCENES[sc.idx + 1] if sc.idx + 1 < len(SCENES) else None
    tin = m.get("trans", "dip")
    tout = (META.get(nxt.id) or {}).get("trans", "dip") if nxt else "dip"
    a, ox, zmul, bl = 1.0, 0.0, 1.0, 0.0
    if sc.idx == 0:
        a *= smooth(clamp(t / 1.0))
    elif tin == "dip":
        a *= smooth(clamp(t / 0.38))
    elif tin == "whip":
        q = clamp(t / 0.34)
        ox += (1 - ease_out(q)) * W * 0.55
        bl += (1 - q) * 46
        a *= smooth(clamp(t / 0.12))
    elif tin == "zoom":
        q = clamp(t / 0.5)
        zmul *= lerp(0.72, 1.0, ease_out(q))
        a *= smooth(clamp(t / 0.3))
        bl += (1 - q) * 10
    r = sc.dur - t
    if nxt is None:
        a *= clamp((DURATION - T) / 2.0) if T > DURATION - 2.5 else 1.0
    elif tout == "dip":
        a *= smooth(clamp(r / 0.3))
    elif tout == "whip":
        q = clamp(1 - r / 0.26)
        ox -= ease_in(q) * W * 0.55
        bl += q * 46
    elif tout == "zoom":
        q = clamp(1 - r / 0.32)
        zmul *= lerp(1.0, 1.45, ease_in(q))
        a *= 1 - smooth(q)
        bl += q * 10
    cx, cy, z, rot = cam_pose(sc, t)
    dx, dy, drot = drift(T)
    sx, sy, srot, zp, flash, glitch = impacts(T)
    z = z * zmul * (1 + zp)
    DUST.draw(cv, T, cx, cy, z)
    fn = SCENE_FUNCS.get(sc.id)
    if fn is not None and a > 0.003:
        cv.save()
        if bl > 0.5 or a < 0.999:
            p = skia.Paint()
            p.setAlphaf(a)
            if bl > 0.5:
                p.setImageFilter(skia.ImageFilters.Blur(bl, bl * 0.08))
            cv.saveLayer(None, p)
        cv.translate(CX + ox + dx + sx, CY + dy + sy)
        cv.rotate(rot + drot + srot)
        cv.scale(z, z)
        cv.translate(-cx, -cy)
        fn(cv, t, sc)
        if bl > 0.5 or a < 0.999:
            cv.restore()
        cv.restore()
    draw_caption(cv, sc, t, a if tin != "whip" else min(a, smooth(clamp(t / 0.3))), m.get("accent", GOLD))
    ch = CHAPTERS[sc.idx]
    if ch:
        first = next(s for s in SCENES if CHAPTERS[s.idx] == ch)
        since = T - first.start
        ca = 0.5 + 0.45 * clamp(1 - (since - 4) / 2)
        if T > DURATION - 2.5:
            ca *= clamp((DURATION - T) / 2.0)
        text(cv, ch, 64, 66, 22, GOLD, ca * smooth(clamp(since / 0.8)), "semibold", align="left")
    draw_hud(cv, sc, T, smooth(clamp(t / 0.5)) if sc.id == "china" else 1.0)
    DUST.vignette(cv)
    if flash > 0.003:
        cv.drawRect(skia.Rect.MakeWH(W, H), fillp(WHITE, flash))
    if glitch > 0.02 and surface is not None:
        apply_glitch(cv, surface, glitch, T)
