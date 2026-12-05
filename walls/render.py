"""Render the video frames (skia) and pipe them to ffmpeg.

python render.py TIMELINE --png t1,t2,...  OUTDIR     -> stills for checking
python render.py TIMELINE --seg F0 F1 OUT.mp4         -> render frames [F0, F1) to a video segment
"""
import json
import math
import subprocess
import sys

import skia

import engine
from engine import W, H, FPS, G, STARS, split_caption, draw_caption, ramp, clamp, ease_in_out
from elements import Sc
import scenes_a, scenes_b, scenes_c

MODS = [scenes_c, scenes_b, scenes_a]


def find(name):
    for m in MODS:
        for key in (name + "_scene", name):
            fn = getattr(m, key, None)
            if callable(fn) and fn.__module__ == m.__name__:
                return fn
    print("MISSING scene", name, file=sys.stderr)
    return lambda g, t, S: None


class Timeline:
    def __init__(self, path):
        d = json.load(open(path))
        self.duration = d["duration"]
        sc = d["scenes"]
        self.scenes = []
        for i, s in enumerate(sc):
            start = 0.0 if i == 0 else s["sents"][0]["start"] - 0.35
            end = sc[i + 1]["sents"][0]["start"] - 0.35 if i + 1 < len(sc) else self.duration
            starts = [x["start"] - start for x in s["sents"]]
            ends = [x["end"] - start for x in s["sents"]]
            self.scenes.append((start, end, find(s["scene"]), Sc(end - start, starts, ends), s["scene"]))
        caps = []
        for s in sc:
            for x in s["sents"]:
                caps += split_caption(x["text"], x["start"], x["end"])
        self.caps = []
        for i, (txt, a, b) in enumerate(caps):
            nxt = caps[i + 1][1] if i + 1 < len(caps) else None
            # captions hold through pauses but vanish at scene changes handled by next start
            self.caps.append((txt, a, b, nxt))

    def frames(self):
        return int(math.ceil(self.duration * FPS))


VIG = None


def vignette(c):
    shader = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75,
                                            [skia.Color4f(0, 0, 0, 0).toColor(), skia.Color4f(0, 0, 0, 0.0).toColor(),
                                             skia.Color4f(0, 0, 0, 0.75).toColor()], [0.0, 0.55, 1.0])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=shader))


def draw_frame(canvas, tl, t):
    canvas.clear(skia.Color4f(0.008, 0.008, 0.016, 1).toColor())
    g = G(canvas)
    STARS.draw(g, t)
    for (a, b, fn, S, name) in tl.scenes:
        if a - 0.01 <= t < b:
            lt = t - a
            fade = ramp(lt, 0, 0.45) * (1 - ramp(lt, S.dur - 0.35, 0.35, lambda x: clamp(x)))
            g.alpha = fade
            z = 1.0 + 0.03 * ease_in_out(lt / max(1, S.dur))
            g.push(scale=z, cx=W / 2, cy=H / 2 + 60)
            fn(g, lt, S)
            g.pop()
            g.alpha = 1.0
            break
    for cap in tl.caps:
        if cap[1] - 0.01 <= t and (cap[3] is None or t < cap[3]):
            if t < cap[2] + 4.0:  # don't hold captions forever in long pauses
                draw_caption(g, cap, t)
    vignette(canvas)


def main():
    tl = Timeline(sys.argv[1])
    surface = skia.Surface(W, H)
    if sys.argv[2] == "--png":
        times = [float(x) for x in sys.argv[3].split(",")]
        for tt in times:
            with surface as c:
                draw_frame(c, tl, tt)
            surface.makeImageSnapshot().save(f"{sys.argv[4]}/f_{tt:07.2f}.png", skia.kPNG)
        return
    if sys.argv[2] == "--seg":
        f0, f1, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        f1 = min(f1, tl.frames())
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
               "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
               "-threads", "2", out]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(f0, f1):
            with surface as c:
                draw_frame(c, tl, f / FPS)
            arr = surface.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
            p.stdin.write(arr.tobytes())
            if f % 300 == 0:
                print(f"{out}: {f}/{f1}", flush=True)
        p.stdin.close()
        p.wait()


if __name__ == "__main__":
    main()
