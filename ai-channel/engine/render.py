"""Render an episode: scenes + camera + HUD + burned-in subtitles + finish, in parallel chunks.

Usage:
  python engine/render.py EPISODE --still 12.5 [--out frame.png]   # preview one frame
  python engine/render.py EPISODE --contact 30                       # contact sheet, one frame every 30 s
  python engine/render.py EPISODE [--jobs 4] [--fps 30]              # full render -> EPISODE/build/video_silent.mp4
"""
import argparse
import importlib.util
import json
import math
import os
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import skia  # noqa: E402
import gfx  # noqa: E402

EP = None
TL = None
SC = None


def load(ep):
    global EP, TL, SC
    EP = os.path.join(ROOT, ep)
    TL = json.load(open(os.path.join(EP, "build", "timeline.json")))
    spec = importlib.util.spec_from_file_location("scenes", os.path.join(EP, "scenes.py"))
    SC = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(SC)


class X:
    def __init__(self, scene, t):
        self.t = t
        self.s = scene
        self.dur = scene["end"] - scene["start"]

    def L(self, i):
        return self.s["lines"][i]["start"] - self.s["start"]

    def E(self, i):
        return self.s["lines"][i]["end"] - self.s["start"]


def subtitle_at(t):
    for sc in TL["scenes"]:
        for ln in sc["lines"]:
            if ln["start"] - 0.05 <= t <= ln["end"] + 0.25:
                rows = gfx.wrap(ln["text"], 40, 1300, "sans")
                if len(rows) <= 2:
                    return ln["text"], ln
                # split long lines into 2-row pages, timed by character count
                pages = [" ".join(rows[i:i + 2]) for i in range(0, len(rows), 2)]
                total = sum(len(p) for p in pages)
                u = (t - ln["start"]) / max(0.01, ln["end"] - ln["start"])
                acc = 0
                for p in pages:
                    acc += len(p) / total
                    if u <= acc:
                        return p, ln
                return pages[-1], ln
    return None, None


def render_frame(c, t):
    scenes = TL["scenes"]
    idx = 0
    for i, sc in enumerate(scenes):
        if t >= sc["start"]:
            idx = i
    if t < scenes[0]["start"]:
        idx = 0
    sc = scenes[idx]
    lt = t - sc["start"]
    x = X(sc, lt)
    s0, s1, fx, fy = SC.CAMERA.get(sc["id"], SC.DEFAULT_CAMERA)
    u = gfx.clamp(lt / max(0.1, x.dur))
    s = s0 + (s1 - s0) * gfx.ease_io(u)
    dx = math.sin(t * 0.37) * 3
    dy = math.cos(t * 0.29) * 2
    c.clear(gfx.C("#000000"))
    c.save()
    c.translate(fx * (1 - s) + dx, fy * (1 - s) + dy)
    c.scale(s, s)
    SC.SCENE_FUNCS[sc["id"]](c, x)
    c.restore()
    # transitions: short dip at scene boundaries
    a_in = 1 - gfx.smooth(lt / 0.28) if idx > 0 else 1 - gfx.smooth((t - 0.0) / 0.8)
    a_out = 1 - gfx.smooth((sc["end"] - t) / 0.18) if idx < len(scenes) - 1 else 0
    a = max(a_in * 0.85, a_out * 0.6)
    if a > 0.003:
        c.drawRect(skia.Rect.MakeWH(gfx.W, gfx.H), gfx.P("#05070f", a))
    gfx.finish(c, t)
    l1, l2 = sc.get("hud", ["", ""])
    if l1:
        gfx.hud(c, lt, l1, l2, a=1.0 - gfx.smooth((t - (TL["duration"] - 1.5)) / 1.0))
    sub, ln = subtitle_at(t)
    if sub:
        fa = gfx.smooth((t - ln["start"] + 0.05) / 0.12) * gfx.smooth((ln["end"] + 0.25 - t) / 0.12)
        gfx.subtitle(c, sub, fa)


def still(t, out):
    s = skia.Surface(gfx.W, gfx.H)
    render_frame(s.getCanvas(), t)
    s.makeImageSnapshot().save(out, skia.kPNG)


def contact(every, out, cols=4):
    import numpy as np
    ts = []
    t = 1.0
    while t < TL["duration"]:
        ts.append(t)
        t += every
    tw, th = 480, 270
    rows = (len(ts) + cols - 1) // cols
    sheet = skia.Surface(tw * cols, th * rows)
    sc = sheet.getCanvas()
    s = skia.Surface(gfx.W, gfx.H)
    for i, t in enumerate(ts):
        render_frame(s.getCanvas(), t)
        img = s.makeImageSnapshot()
        sc.drawImageRect(img, skia.Rect.MakeXYWH((i % cols) * tw, (i // cols) * th, tw, th),
                         skia.SamplingOptions(skia.FilterMode.kLinear))
        gfx.text(sc, f"{t:.1f}s", (i % cols) * tw + 8, (i // cols) * th + 24, 20, "#ffff00", "sans_b", "left")
    sheet.makeImageSnapshot().save(out, skia.kPNG)


def render_range(args):
    ep, f0, f1, fps, out = args
    load(ep)
    surface = skia.Surface(gfx.W, gfx.H)
    c = surface.getCanvas()
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{gfx.W}x{gfx.H}",
           "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-tune", "animation",
           "-pix_fmt", "yuv420p", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        render_frame(c, f / fps)
        arr = surface.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
        ff.stdin.write(arr.tobytes())
        if (f - f0) % 600 == 0:
            print(f"  chunk {f0}: {f - f0}/{f1 - f0} ({time.time() - t0:.0f}s)", flush=True)
    ff.stdin.close()
    ff.wait()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--still", type=float)
    ap.add_argument("--contact", type=float)
    ap.add_argument("--out")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--end", type=float)
    args = ap.parse_args()
    load(args.episode)
    build = os.path.join(EP, "build")
    if args.still is not None:
        still(args.still, args.out or os.path.join(build, f"still_{args.still:.1f}.png"))
        return
    if args.contact:
        contact(args.contact, args.out or os.path.join(build, "contact.png"))
        return
    end = args.end or TL["duration"]
    nf0, nf1 = int(args.start * args.fps), int(math.ceil(end * args.fps))
    parts = os.path.join(build, "parts")
    os.makedirs(parts, exist_ok=True)
    nchunks = args.jobs * 3
    step = math.ceil((nf1 - nf0) / nchunks)
    jobs = [(args.episode, a, min(nf1, a + step), args.fps, os.path.join(parts, f"p{i:03d}.mp4"))
            for i, a in enumerate(range(nf0, nf1, step))]
    t0 = time.time()
    with Pool(args.jobs) as pool:
        outs = pool.map(render_range, jobs, chunksize=1)
    lst = os.path.join(parts, "list.txt")
    with open(lst, "w") as f:
        for o in outs:
            f.write(f"file '{o}'\n")
    out = args.out or os.path.join(build, "video_silent.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out],
                   check=True)
    print(f"rendered {nf1 - nf0} frames in {time.time() - t0:.0f}s -> {out}")


if __name__ == "__main__":
    main()
