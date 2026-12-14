"""re-render a time range [t0,t1) at full res -> mp4 (same encoder as workers)"""
import sys, subprocess, skia
import render
from core import W, H
t0, t1, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
FPS = render.FPS
shots = render.load_shots()
surf = skia.Surface(W, H); c = surf.getCanvas()
f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', out]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
def emit(fi, surf): p.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
for sh in shots:
    a, b = sh['start'] * FPS, sh['end'] * FPS
    if b <= f0 or a >= f1: continue
    render.render_shot_frames(sh, c, surf, emit, f0=f0, f1=f1)
p.stdin.close(); p.wait()
print('ok', f1 - f0)
