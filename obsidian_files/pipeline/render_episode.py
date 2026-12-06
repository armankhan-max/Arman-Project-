"""Render an OBSIDIAN FILES episode from its script + narration timeline.

Usage:
  python render_episode.py <episode_dir> --still 123.4 out.png
  python render_episode.py <episode_dir> --out video_noaudio.mp4 [--jobs 4]
"""
import argparse
import bisect
import glob
import importlib.util
import json
import math
import os
import subprocess
import sys
import time

import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dossier as D  # noqa: E402

FPS = 30
XF = 0.45  # crossfade seconds
STRONG = {"stat", "quote", "compare", "timeline", "grid", "doc", "dial", "depth", "section", "subscribe", "hand", "title", "end"}


class Episode:
    def __init__(self, ep):
        self.ep = os.path.abspath(ep)
        path = sorted(glob.glob(os.path.join(self.ep, "script_*.py")))[0]
        spec = importlib.util.spec_from_file_location("script", path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        self.m = m
        tl = json.load(open(os.path.join(self.ep, "timeline.json")))
        self.duration = tl["duration"]
        self.starts, self.durs, self.shots = [], [], []
        beats = tl["beats"]
        for i, b in enumerate(beats):
            st = 0.0 if i == 0 else b["start"]
            en = beats[i + 1]["start"] if i + 1 < len(beats) else self.duration
            self.starts.append(st)
            self.durs.append(en - st)
            self.shots.append(m.BEATS[i][1])
        for v, (lat, lon, z, name) in getattr(m, "SATMAPS", {}).items():
            D.SATVIEWS[v] = (lat, lon, z, os.path.join(self.ep, "assets", "sat", name + ".jpg"), 2400, 1350)
        logo = os.path.join(HERE, "..", "branding", "logo_512.png")
        self.logo = D.image(logo) if os.path.exists(logo) else None

    def asset(self, bg):
        kind, _, name = bg.partition(":")
        if kind == "sat":
            return os.path.join(self.ep, "assets", "sat", name + ".jpg")
        if kind == "night":
            return os.path.join(self.ep, "assets", "sat", "night_" + name + ".jpg")
        if kind == "render":
            return os.path.join(self.ep, "assets", "renders", name + ".png")
        return None

    def draw_shot(self, c, i, t):
        shot, dur = self.shots[i], self.durs[i]
        bg = shot["bg"]
        kinds = {e["k"] for e in shot["fg"]}
        strong = bool(kinds & STRONG)
        if isinstance(bg, tuple) or isinstance(bg, list):
            D.draw_map(c, bg[1], t, dur, seed=i)
            if kinds:
                D.shade(c, 0.45 if strong else 0.35, "all" if strong else "bl")
        elif bg in ("dark", "paper"):
            D.dark_bg(c, t, seed=i, tone=0.7 if bg == "paper" else 1.0)
        else:
            img = D.image(self.asset(bg))
            if img is None:
                D.dark_bg(c, t, seed=i)
            else:
                c.clear(D.col((0, 0, 0)))
                D.draw_cover(c, img, t, dur, seed=i, push=shot.get("push", 1.0))
                if kinds:
                    D.shade(c, 0.62 if strong else 0.55, "all" if strong else "bl")
        for e in shot["fg"]:
            k = e["k"]
            if k == "title":
                D.draw_title(c, e, t, dur, self.m.TITLE)
            elif k == "end":
                D.draw_end(c, e, t, dur, self.logo)
            else:
                D.FG[k](c, e, t, dur)
        D.draw_tag(c, shot.get("tag"), t)
        D.draw_date(c, shot.get("date"), t)

    def frame(self, c, t):
        i = max(0, bisect.bisect_right(self.starts, t) - 1)
        lt = t - self.starts[i]
        if i > 0 and lt < XF:
            self.draw_shot(c, i - 1, t - self.starts[i - 1])
            c.saveLayerAlpha(None, int(D.ease_io(lt / XF) * 255))
            self.draw_shot(c, i, lt)
            c.restore()
        else:
            self.draw_shot(c, i, lt)
        # global fade in/out
        if t < 0.6:
            c.drawRect(skia.Rect(0, 0, D.W, D.H), D.paint((0, 0, 0), 1 - t / 0.6))
        if t > self.duration - 1.2:
            c.drawRect(skia.Rect(0, 0, D.W, D.H), D.paint((0, 0, 0), (t - self.duration + 1.2) / 1.2))
        D.vignette(c, 0.7)
        D.grain(c, t, 0.08)


def render_range(ep, f0, f1, out):
    E = Episode(ep)
    s = skia.Surface(D.W, D.H)
    c = s.getCanvas()
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{D.W}x{D.H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        E.frame(c, f / FPS)
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        if (f - f0) % 900 == 0:
            print(f"[{os.path.basename(out)}] {f - f0}/{f1 - f0} {time.time() - t0:.0f}s", flush=True)
    ff.stdin.close()
    ff.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--still", nargs=2)
    ap.add_argument("--out", default="video_noaudio.mp4")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--range", nargs=3)
    a = ap.parse_args()
    if a.still:
        E = Episode(a.ep)
        s = skia.Surface(D.W, D.H)
        E.frame(s.getCanvas(), float(a.still[0]))
        s.makeImageSnapshot().save(a.still[1], skia.kPNG)
        return
    if a.range:
        render_range(a.ep, int(a.range[0]), int(a.range[1]), a.range[2])
        return
    E = Episode(a.ep)
    total = int(math.ceil(E.duration * FPS))
    per = math.ceil(total / a.jobs)
    tmp = os.path.join(a.ep, "_parts")
    os.makedirs(tmp, exist_ok=True)
    procs, parts = [], []
    for j in range(a.jobs):
        f0, f1 = j * per, min(total, (j + 1) * per)
        part = os.path.join(tmp, f"part{j}.mp4")
        parts.append(part)
        procs.append(subprocess.Popen([sys.executable, __file__, a.ep, "--range", str(f0), str(f1), part]))
    for p in procs:
        if p.wait() != 0:
            sys.exit("worker failed")
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as fh:
        for p in parts:
            fh.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", a.out])
    print("wrote", a.out)


if __name__ == "__main__":
    main()
