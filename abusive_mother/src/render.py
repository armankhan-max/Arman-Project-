"""Render the video. Usage:
  python render.py stills OUT.jpg t1 t2 ...        # contact sheet of stills (4 per row, 480px each)
  python render.py full OUT.mp4 [jobs] [t0 t1]     # render frames (no audio)
"""
import math
import os
import subprocess
import sys
import time

import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from core import W, H, C, text  # noqa: E402
from scenes import render_frame, DUR  # noqa: E402

FPS = 30


def stills(out, ts):
    cols = 4
    rows = math.ceil(len(ts) / cols)
    sheet = skia.Surface(cols * 480, rows * 270)
    sc = sheet.getCanvas()
    s = skia.Surface(W, H)
    c = s.getCanvas()
    for i, t in enumerate(ts):
        c.save()
        render_frame(c, t)
        c.restore()
        img = s.makeImageSnapshot()
        x, y = (i % cols) * 480, (i // cols) * 270
        sc.drawImageRect(img, skia.Rect.MakeXYWH(x, y, 480, 270), skia.SamplingOptions(skia.FilterMode.kLinear))
        text(sc, f"{t:.1f}", x + 8, y + 26, 22, "#ffff00", align="left", stroke="#000000", sw=3)
    sheet.makeImageSnapshot().save(out, skia.kJPEG, 80)


def render_range(f0, f1, out):
    surface = skia.Surface(W, H)
    c = surface.getCanvas()
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "faster", "-crf", "18", "-pix_fmt", "yuv420p", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        c.save()
        render_frame(c, f / FPS)
        c.restore()
        arr = surface.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
        ff.stdin.write(arr.tobytes())
        if (f - f0) % 600 == 0:
            print(f"[{os.path.basename(out)}] {f - f0}/{f1 - f0}  {time.time() - t0:.0f}s", flush=True)
    ff.stdin.close()
    ff.wait()


def full(out, jobs=4, ta=0.0, tb=None):
    tb = DUR if tb is None else tb
    fa, fb = int(ta * FPS), int(math.ceil(tb * FPS))
    per = math.ceil((fb - fa) / jobs)
    tmp = os.path.splitext(out)[0] + "_parts"
    os.makedirs(tmp, exist_ok=True)
    procs, parts = [], []
    for j in range(jobs):
        f0, f1 = fa + j * per, min(fb, fa + (j + 1) * per)
        part = os.path.join(tmp, f"part{j}.mp4")
        parts.append(part)
        procs.append(subprocess.Popen([sys.executable, __file__, "range", str(f0), str(f1), part]))
    for p in procs:
        if p.wait() != 0:
            sys.exit("worker failed")
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as fh:
        for p in parts:
            fh.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    print("wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "stills":
        stills(sys.argv[2], [float(x) for x in sys.argv[3:]])
    elif cmd == "range":
        render_range(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif cmd == "full":
        jobs = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        ta = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
        tb = float(sys.argv[5]) if len(sys.argv) > 5 else None
        full(sys.argv[2], jobs, ta, tb)
