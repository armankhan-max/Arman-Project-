"""Render one story in one language: frames (parallel) + score/SFX mix + mux.

usage: python3 render.py story_integral scene_integral hi [--preview t1,t2,...]
"""
import importlib
import json
import os
import subprocess
import sys
from multiprocessing import Pool

import cairo

import gfx
from gfx import CX, CY, FPS, H, W

HERE = os.path.dirname(os.path.abspath(__file__))


def load(story_name, scene_name, lang):
    story = importlib.import_module(story_name)
    tl = json.load(open(os.path.join(HERE, "build", story_name, f"timeline_{lang}.json")))
    T = {ln["key"]: (ln["start"], ln["end"]) for ln in tl["lines"]}
    total = tl["total"] + 1.5  # room for the end card
    tl["total"] = total
    scene = importlib.import_module(scene_name).Scene(T, total)
    scene.card = story.END_CARD
    return story, tl, scene


class Frame:
    def __init__(self, scene):
        self.scene = scene
        self.bg = gfx.Background()
        self.vig = gfx.vignette_surface()
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.ctx = cairo.Context(self.surf)

    def render(self, t):
        ctx, sc = self.ctx, self.scene
        ctx.set_operator(cairo.OPERATOR_OVER)
        self.bg.draw(ctx, t)
        z, dx, dy = sc.camera(t)
        ctx.save()
        ctx.translate(CX + dx, CY + dy)
        ctx.scale(z, z)
        ctx.translate(-CX, -CY)
        keep = sc.draw(ctx, t)
        ctx.restore()
        ctx.set_source_surface(self.vig, 0, 0)
        ctx.paint()
        if keep < 1:
            ctx.set_source_rgba(0, 0, 0, 0.88 * (1 - keep))
            ctx.paint()
        sc.end_card(ctx, t)
        a = max(1 - t / 0.6, (t - (sc.total - 0.5)) / 0.5, 0)
        if a > 0:
            ctx.set_source_rgba(0, 0, 0, min(1, a))
            ctx.paint()
        self.surf.flush()
        return self.surf


def _chunk(args):
    story_name, scene_name, lang, i0, i1, path = args
    _, _, scene = load(story_name, scene_name, lang)
    fr = Frame(scene)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", path],
                         stdin=subprocess.PIPE)
    for i in range(i0, i1):
        s = fr.render(i / FPS)
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    p.wait()
    return path


def main():
    story_name, scene_name, lang = sys.argv[1:4]
    story, tl, scene = load(story_name, scene_name, lang)
    bdir = os.path.join(HERE, "build", story_name)
    if "--preview" in sys.argv:
        times = [float(x) for x in sys.argv[sys.argv.index("--preview") + 1].split(",")]
        fr = Frame(scene)
        for t in times:
            fr.render(t).write_to_png(os.path.join(bdir, f"prev_{lang}_{t:06.2f}.png"))
        return
    nfr = int(tl["total"] * FPS)
    workers = int(os.environ.get("WORKERS", os.cpu_count() or 4))
    step = (nfr + workers - 1) // workers
    jobs = [(story_name, scene_name, lang, i, min(nfr, i + step), os.path.join(bdir, f"part_{lang}_{k}.mp4"))
            for k, i in enumerate(range(0, nfr, step))]
    with Pool(len(jobs)) as pool:
        parts = pool.map(_chunk, jobs)
    lst = os.path.join(bdir, f"parts_{lang}.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    vid = os.path.join(bdir, f"video_{lang}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid],
                   check=True)
    # audio
    import audio
    mix = os.path.join(bdir, f"mix_{lang}.wav")
    audio.build_mix(os.path.join(bdir, f"voice_{lang}.wav"), tl, scene.sfx(), scene.music(), mix)
    out_dir = os.path.join(HERE, "output")
    os.makedirs(out_dir, exist_ok=True)
    name = {"hi": "Hindi", "en": "English"}[lang]
    out = os.path.join(out_dir, f"{story.TITLE}_reel_{name}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                   check=True)
    print("done", out)


if __name__ == "__main__":
    main()
