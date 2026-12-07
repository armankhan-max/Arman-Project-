"""Render the whiteboard video.

python render.py plan              -> build/plan.json (timing of every beat/element, events for audio)
python render.py seg A B OUT.mp4   -> render beats [A,B) to a video segment
python render.py still I T OUT.png -> one frame of beat I at time T (for checks)
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import engine
from engine import W, H, FPS, PAPER, Hand, blit_alpha, ease, ease_out_back
from beats import BEATS
import templates

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build")
LEAD = 0.30      # silence before narration in each beat (transition happens here)
TAIL = 0.55      # breath after narration
TRANS = 0.38     # slide transition length
HAND_TIP = (100.75, 127.1)

INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def build_beat(i):
    engine.RNG = np.random.default_rng(1000 + i * 7)
    return templates.build(BEATS[i]["v"])


def section_tags():
    tags = []
    cur = "2027 SENIOR TAX UPDATE"
    for b in BEATS:
        k, kw = b["v"]
        if k == "title":
            n = kw["n"]
            cur = ("CHANGE #" + n if n.isdigit() else ("BONUS" if n == "+" else "WATCH OUT")) + "  |  " + kw["text"]
        if "checklist" in b["vo"].lower() and "here is your" in b["vo"].lower():
            cur = "YOUR 2027 CHECKLIST"
        if b["vo"].startswith("And before the checklist"):
            cur = "SCAM WARNING"
        tags.append(cur)
    return tags


# ----------------------------------------------------------------- planning
def nat_dur(e):
    if e.mode == "draw":
        return float(np.clip(e.weight * 1.25, 0.35, 3.6))
    if e.mode == "wipe":
        return float(np.clip(e.weight * 0.6, 0.3, 1.2))
    if e.mode == "pop":
        return 0.45
    if e.mode == "slide":
        return 0.75
    return 0.5


def assign(i, els, prev_keys, D):
    b = BEATS[i]
    pen = b.get("pen", True)
    cont = any(e.key and e.key in prev_keys for e in els)
    for j, e in enumerate(els):
        e.pre = bool(e.key and e.key in prev_keys)
        if e.mode == "slide":
            e.hand = False
            continue
        if not pen:
            e.hand = False
            e.mode = "pop" if (i % 2 == 1 and e.weight < 2.2) else "wipe"
        else:
            e.mode = "draw"
            e.hand = True
    todo = [e for e in els if not e.pre]
    ts = 0.12 if cont or i == 0 else TRANS + 0.05
    avail = max(0.8, D * 0.86 - ts)
    nats = [nat_dur(e) for e in todo]
    travel = [0.22 if e.hand else 0.08 for e in todo]
    need = sum(nats) + sum(travel)
    if need > avail:
        s = avail / need
        nats = [n * s for n in nats]
        travel = [t * s for t in travel]
        extra = 0.0
    else:
        spread = min(avail, need * 2.0)
        extra = (spread - need) / max(1, len(todo))
    t = ts
    for e, n, tr in zip(todo, nats, travel):
        e.t0 = t
        e.t1 = t + n
        t = e.t1 + tr + extra
    for e in els:
        if e.pre:
            e.t0 = e.t1 = -1.0
    return cont


def make_plan():
    import soundfile as sf
    durs = json.load(open(os.path.join(BUILD, "voice", "durations.json")))
    plan = []
    t = 0.0
    prev_keys = set()
    z = 1.0
    for i, b in enumerate(BEATS):
        from tts import vkey
        vd = durs.get(vkey(b["vo"]), 10.0)
        tail = TAIL + (0.35 if b["v"][0] == "title" else 0.0)
        D = LEAD + vd + tail
        els = build_beat(i)
        cont = assign(i, els, prev_keys, D)
        if not cont:
            z = 1.0
        z0 = z
        z1 = min(1.09, z0 + 0.028)
        z = z1
        ev = []
        if i > 0 and not cont:
            ev.append(("whoosh", t + 0.02))
        for e in els:
            if e.pre:
                continue
            if e.mode == "draw" and e.hand:
                ev.append(("scribble", t + e.t0, t + e.t1))
            elif e.mode == "pop":
                ev.append(("pop", t + e.t0))
            elif e.mode == "slide":
                ev.append(("slide", t + e.t0))
            elif e.mode == "wipe":
                ev.append(("swish", t + e.t0, t + e.t1))
        plan.append(dict(i=i, key=vkey(b["vo"]), start=t, D=D, voice=vd, cont=cont, z0=z0, z1=z1, kind=b["v"][0], events=ev,
                         timing=[(e.t0, e.t1, e.mode, e.hand, e.pre) for e in els]))
        prev_keys = {e.key for e in els if e.key}
        t += D
        print(i, round(D, 2), "cont" if cont else "", flush=True)
    json.dump(plan, open(os.path.join(BUILD, "plan.json"), "w"))
    print("TOTAL", t / 60)


# ----------------------------------------------------------------- compositing
def comp_region(frame, e, a_mul=None, dx=0, dy=0, rgba=None):
    rgba = e.rgba if rgba is None else rgba
    a = rgba[..., 3] if a_mul is None else rgba[..., 3] * a_mul
    blit_alpha(frame, rgba[..., :3], a, e.x0 + dx, e.y0 + dy)


def draw_partial(frame, e, p):
    if e.mode in ("draw", "wipe"):
        m = np.clip((p - e.order) * 70.0 + 1.0, 0, 1)
        comp_region(frame, e, m)
    elif e.mode == "pop":
        s = max(0.05, ease_out_back(p, 1.7))
        if not hasattr(e, "_pil"):
            e._pil = Image.fromarray((np.clip(e.rgba, 0, 1) * 255).astype(np.uint8), "RGBA")
        w2, h2 = max(1, int(e.w * s)), max(1, int(e.h * s))
        im = np.asarray(e._pil.resize((w2, h2), Image.BILINEAR), np.float32) / 255.0
        cx, cy = e.x0 + e.w / 2, e.y0 + e.h / 2
        blit_alpha(frame, im[..., :3], im[..., 3] * min(1, p * 3), int(cx - w2 / 2), int(cy - h2 / 2))
    elif e.mode == "slide":
        q = ease_out_back(p, 0.9)
        right = e.x0 + e.w / 2 > W / 2
        off = (1 - q) * (W - e.x0 + 40 if right else -(e.x0 + e.w + 40))
        comp_region(frame, e, None, int(off), 0)
    else:
        comp_region(frame, e, np.full(e.order.shape, p, np.float32))


class HandTrack:
    def __init__(self, els, D):
        self.segs = [e for e in els if e.hand and e.mode == "draw" and not e.pre]
        self.D = D
        self.off = (W + 260, H + 520)

    def pos(self, t):
        s = self.segs
        if not s:
            return None
        if t < s[0].t0:
            k = (t - (s[0].t0 - 0.45)) / 0.45
            if k <= 0:
                return None
            a, b = self.off, s[0].pen_at(0)
            return lerp(a, b, ease(k))
        for j, e in enumerate(s):
            if e.t0 <= t <= e.t1:
                return e.pen_at((t - e.t0) / max(1e-6, e.t1 - e.t0))
            if j + 1 < len(s) and e.t1 < t < s[j + 1].t0:
                a = e.pen_at(1.0)
                b = s[j + 1].pen_at(0.0)
                g = s[j + 1].t0 - e.t1
                k = (t - e.t1) / g
                if g > 1.1:
                    rest = (a[0] + 140, a[1] + 170)
                    if t - e.t1 < 0.4:
                        return lerp(a, rest, ease((t - e.t1) / 0.4))
                    if s[j + 1].t0 - t < 0.4:
                        return lerp(rest, b, ease(1 - (s[j + 1].t0 - t) / 0.4))
                    return rest
                return lerp(a, b, ease(k))
        last = s[-1]
        k = (t - last.t1) / 0.6
        if k >= 1:
            return None
        return lerp(last.pen_at(1.0), self.off, ease(k))


def lerp(a, b, k):
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


def zoom(img_u8, z, cx=W / 2, cy=H / 2):
    if abs(z - 1.0) < 1e-4:
        return img_u8
    im = Image.fromarray(img_u8)
    a = 1 / z
    return np.asarray(im.transform((W, H), Image.AFFINE, (a, 0, cx - a * cx, 0, a, cy - a * cy), Image.BILINEAR))


_tag_cache = {}


def overlay(frame_u8, tag):
    im = Image.fromarray(frame_u8)
    if tag not in _tag_cache:
        f = ImageFont.truetype(INTER_B, 30)
        tw = f.getbbox(tag)[2]
        pill = Image.new("RGBA", (tw + 70, 62), (0, 0, 0, 0))
        d = ImageDraw.Draw(pill)
        d.rounded_rectangle([0, 0, tw + 69, 61], 31, fill=(20, 32, 60, 235))
        d.ellipse([20, 24, 34, 38], fill=(230, 50, 45, 255))
        d.text((46, 31), tag, font=f, fill=(255, 255, 255, 255), anchor="lm")
        _tag_cache[tag] = pill
    im.paste(_tag_cache[tag], (44, 38), _tag_cache[tag])
    if "logo" not in _tag_cache:
        lg = Image.new("RGBA", (190, 150), (0, 0, 0, 0))
        d = ImageDraw.Draw(lg)
        d.rounded_rectangle([0, 0, 189, 149], 14, fill=(200, 40, 40, 215))
        fb = ImageFont.truetype(os.path.join(engine.FONTS, "Anton-Regular.ttf"), 50)
        d.text((95, 52), "SENIOR", font=fb, fill=(255, 255, 255, 255), anchor="mm")
        d.text((95, 104), "NEWS", font=fb, fill=(255, 230, 120, 255), anchor="mm")
        _tag_cache["logo"] = lg
    im.paste(_tag_cache["logo"], (W - 240, H - 196), _tag_cache["logo"])
    return np.asarray(im)


def paper():
    f = np.empty((H, W, 3), np.float32)
    f[:] = np.array(PAPER, np.float32) / 255.0
    g = engine.paper_grain(W, H, seed=11)
    f -= (g[..., None] - 0.5) * 0.012
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = ((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2
    f -= v[..., None] * 0.05
    return f


PAPER_IMG = None


def final_board(i, plan_b):
    els = build_beat(i)
    base = PAPER_IMG.copy()
    for e in els:
        comp_region(base, e)
    return zoom((np.clip(base, 0, 1) * 255).astype(np.uint8), plan_b["z1"])


def beat_frames(i, pb, prev_u8, hand, tags):
    els = build_beat(i)
    for e, (t0, t1, mode, hnd, pre) in zip(els, pb["timing"]):
        e.t0, e.t1, e.mode, e.hand, e.pre = t0, t1, mode, hnd, pre
    D = pb["D"]
    base = PAPER_IMG.copy()
    for e in els:
        if e.pre:
            comp_region(base, e)
    baked = set()
    track = HandTrack(els, D)
    n = int(round((pb["start"] + D) * FPS)) - int(round(pb["start"] * FPS))
    for k in range(n):
        t = k / FPS
        for j, e in enumerate(els):
            if j not in baked and not e.pre and t >= e.t1:
                comp_region(base, e)
                baked.add(j)
        fr = base.copy()
        for j, e in enumerate(els):
            if e.pre or j in baked or t < e.t0:
                continue
            draw_partial(fr, e, (t - e.t0) / max(1e-6, e.t1 - e.t0))
        hp = track.pos(t)
        if hp is not None:
            hand.draw(fr, hp[0], hp[1])
        z = pb["z0"] + (pb["z1"] - pb["z0"]) * ease(t / D)
        u8 = zoom((np.clip(fr, 0, 1) * 255).astype(np.uint8), z)
        if prev_u8 is not None and not pb["cont"] and t < TRANS:
            q = ease(t / TRANS)
            sh = int(W * q)
            out = np.empty_like(u8)
            out[:, :W - sh] = prev_u8[:, sh:]
            out[:, W - sh:] = u8[:, :sh] if sh > 0 else out[:, W - sh:]
            # soft shadow at the seam
            u8 = out
        last = u8
        yield overlay(u8, tags[i]), last


def render_segment(a, b, out):
    global PAPER_IMG
    PAPER_IMG = paper()
    plan = json.load(open(os.path.join(BUILD, "plan.json")))
    hand = Hand(os.path.join(engine.ASSETS, "hand.png"), HAND_TIP)
    tags = section_tags()
    prev = final_board(a - 1, plan[a - 1]) if a > 0 else None
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(a, b):
        last = None
        for fr, last in beat_frames(i, plan[i], prev, hand, tags):
            pr.stdin.write(fr.tobytes())
        prev = last
        print("beat", i, "done", flush=True)
    pr.stdin.close()
    pr.wait()


def still(i, t, out):
    global PAPER_IMG
    PAPER_IMG = paper()
    plan = json.load(open(os.path.join(BUILD, "plan.json")))
    hand = Hand(os.path.join(engine.ASSETS, "hand.png"), HAND_TIP)
    tags = section_tags()
    prev = final_board(i - 1, plan[i - 1]) if i > 0 else None
    for k, (fr, _) in enumerate(beat_frames(i, plan[i], prev, hand, tags)):
        if k / FPS >= t:
            Image.fromarray(fr).save(out)
            return


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "plan":
        make_plan()
    elif cmd == "seg":
        render_segment(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif cmd == "still":
        still(int(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
