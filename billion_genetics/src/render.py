"""python render.py <w> <h> <part> <nparts> [t0 t1]  -> out/part_k.mp4 (visually lossless intermediate)"""
import sys, subprocess, skia, numpy as np, os
import engine
from engine import frame, TOTAL, FPS
w, h, k, n = map(int, sys.argv[1:5]); t0, t1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, TOTAL); NF = int((t1 - t0) * FPS); a, b = NF * k // n, NF * (k + 1) // n; os.makedirs('out', exist_ok=True); p = f'out/p{k:03d}.mp4'
if os.path.exists(p) and len(sys.argv) <= 6: sys.exit()
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'superfast', '-crf', '12', '-threads', '1', '-pix_fmt', 'yuv420p', '-f', 'mp4', p + '.tmp'], stdin=subprocess.PIPE)
s = skia.Surface(np.zeros((h, w, 4), np.uint8), colorType=skia.kBGRA_8888_ColorType) if 0 else skia.Surface(w, h); c = s.getCanvas()
for i in range(a, b):
    c.save(); c.scale(w / 1920, h / 1080); frame(c, t0 + i / FPS); c.restore(); ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
ff.stdin.close(); assert ff.wait() == 0; os.replace(p + '.tmp', p)
