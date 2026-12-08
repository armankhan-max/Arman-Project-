"""Scene engine: timeline lookup, transitions, slow push-in, top captions, chapter tag."""
import json
import math
import os

import skia

from gfx import (W, H, CX, CY, WHITE, GOLD, GREY, Background, text, wrap, clamp, smooth, prog)

HERE = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(HERE, "build", "timeline.json")))
DURATION = TL["duration"]
SCENE_FUNCS = {}
WAVES = set()  # scenes that show the faint wavy-line backdrop


def scene(name, waves=False):
    def deco(fn):
        SCENE_FUNCS[name] = fn
        if waves:
            WAVES.add(name)
        return fn
    return deco


class S:
    """Timing helper for one scene. All times are local (seconds since scene start)."""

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
        """Local time of `word` (case-insensitive prefix match) in line i."""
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
CHAPTERS = []
_cur = None
for s_ in SCENES:
    if s_.chapter:
        _cur = s_.chapter
    CHAPTERS.append(_cur)

BG = None


def find_scene(T):
    lo, hi = 0, len(SCENES) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if SCENES[mid].start <= T:
            lo = mid
        else:
            hi = mid - 1
    return SCENES[lo]


def draw_caption(cv, sc, t, a):
    k = -1
    for i in range(len(sc.lines)):
        if sc.c(i) <= t + 0.02:
            k = i
    if k < 0:
        return
    cap = sc.lines[k]["cap"]
    if not cap:
        return
    t0 = sc.c(k)
    nxt = sc.c(k + 1) if k + 1 < len(sc.lines) else None
    al = a
    if nxt is not None and sc.lines[k + 1]["cap"] != cap:
        al *= clamp((nxt - 0.02 - t) / 0.22)
    lines = wrap(cap, 40, "semibold", 1560)
    total = sum(len(s) for s in lines)
    ldur = sc.e(k) - t0
    tdur = clamp(total * 0.026, 0.45, max(0.45, min(1.5, ldur * 0.55)))
    shown = (t - t0) / tdur * total
    y = 128 if len(lines) == 1 else 108
    for s in lines:
        text(cv, s, CX, y, 40, WHITE, al, "semibold", chars=shown)
        shown -= len(s)
        y += 54


def render_frame(cv, T):
    global BG
    if BG is None:
        BG = Background()
        import scenes  # noqa: F401  (registers all scenes)
    sc = find_scene(T)
    t = T - sc.start
    a = smooth(clamp(t / 0.4)) * smooth(clamp((sc.dur - t) / 0.32))
    if sc.idx == 0:
        a = smooth(clamp(t / 1.2)) * smooth(clamp((sc.dur - t) / 0.32))
    if T > DURATION - 2.5:
        a *= clamp((DURATION - T) / 2.0)
    BG.draw(cv, T, 1.0, waves=1.0 if sc.id in WAVES else 0.0)
    fn = SCENE_FUNCS.get(sc.id)
    if fn is not None and a > 0.003:
        cv.save()
        z = 1.0 + 0.028 * smooth(t / max(sc.dur, 1))
        cv.translate(CX, CY)
        cv.scale(z, z)
        cv.translate(-CX, -CY)
        if a < 0.999:
            cv.saveLayerAlpha(None, int(a * 255))
        fn(cv, t, sc)
        if a < 0.999:
            cv.restore()
        cv.restore()
    draw_caption(cv, sc, t, a)
    ch = CHAPTERS[sc.idx]
    if ch:
        # chapter tag top-left: bright when a chapter begins, then settles dim
        first = next(s for s in SCENES if CHAPTERS[s.idx] == ch)
        since = T - first.start
        ca = 0.5 + 0.4 * clamp(1 - (since - 4) / 2)
        if T > DURATION - 2.5:
            ca *= clamp((DURATION - T) / 2.0)
        text(cv, ch, 64, 66, 22, GOLD, ca * smooth(clamp(since / 0.8)), "semibold", align="left")
    BG.vignette(cv)
