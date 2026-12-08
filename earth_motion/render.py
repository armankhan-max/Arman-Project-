"""Render the video.

  python render.py --still 12.5 out.png
  python render.py --out video_noaudio.mp4 --jobs 4
"""
import argparse
import math
import os
import subprocess
import sys
import time

import cv2
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import W, H  # noqa: E402
from scenes import render_frame  # noqa: E402
from tl import DUR  # noqa: E402


def still(t, out):
    s = skia.Surface(W, H)
    cv2.imwrite(out, render_frame(s, t))


def render_range(f0, f1, fps, out):
    s = skia.Surface(W, H)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps),
           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-tune", "animation",
           "-pix_fmt", "yuv420p", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        ff.stdin.write(render_frame(s, f / fps).tobytes())
        if (f - f0) % 600 == 0:
            print(f"[{os.path.basename(out)}] {f - f0}/{f1 - f0}  {time.time() - t0:.0f}s", flush=True)
    ff.stdin.close()
    ff.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", nargs=2)
    ap.add_argument("--out", default="build/video_noaudio.mp4")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--t0", type=float, default=0.0)
    ap.add_argument("--t1", type=float, default=None)
    ap.add_argument("--range", nargs=3)
    a = ap.parse_args()
    if a.still:
        still(float(a.still[0]), a.still[1])
        return
    if a.range:
        render_range(int(a.range[0]), int(a.range[1]), a.fps, a.range[2])
        return
    t1 = a.t1 if a.t1 is not None else DUR
    F0, F1 = int(a.t0 * a.fps), int(math.ceil(t1 * a.fps))
    # interleave chunks so every worker gets a mix of heavy and light scenes
    chunk = 450
    chunks = [(f, min(F1, f + chunk)) for f in range(F0, F1, chunk)]
    tmp = os.path.splitext(a.out)[0] + "_parts"
    os.makedirs(tmp, exist_ok=True)
    parts = [os.path.join(tmp, f"c{k:04d}.mp4") for k in range(len(chunks))]
    running = []
    todo = list(range(len(chunks)))
    while todo or running:
        while todo and len(running) < a.jobs:
            k = todo.pop(0)
            running.append(subprocess.Popen([sys.executable, __file__, "--fps", str(a.fps), "--range",
                                             str(chunks[k][0]), str(chunks[k][1]), parts[k]]))
        time.sleep(1.0)
        for p in list(running):
            if p.poll() is not None:
                if p.returncode != 0:
                    sys.exit("worker failed")
                running.remove(p)
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w") as fh:
        for p in parts:
            fh.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", a.out])
    print("wrote", a.out)


if __name__ == "__main__":
    main()
