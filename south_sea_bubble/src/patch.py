import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from render import frame, W, H, FPS, WK, TOTAL
k, n = int(sys.argv[1]), int(sys.argv[2])
NF = int(TOTAL * FPS)
fa, fb = NF * k // n, NF * (k + 1) // n
R = json.load(open(f'{WK}/build/patch_ranges.json'))
need = set()
for a, b in R:
    need.update(range(max(a, fa), min(b, fb)))
src = f'{WK}/build/seg_{k:02d}.mp4'
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', f'{WK}/build/segp_{k:02d}.mp4'], stdin=subprocess.PIPE)
sz = W * H * 3
for fi in range(fa, fb):
    buf = dec.stdout.read(sz)
    assert len(buf) == sz, fi
    if fi in need:
        buf = frame(fi / FPS, fi).tobytes()
    enc.stdin.write(buf)
enc.stdin.close(); enc.wait(); dec.wait()
print('ok', k, len(need))
