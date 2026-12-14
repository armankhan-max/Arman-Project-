"""render.py SRC CAPTIONS_JSON|none AUDIO|none OUT [--from T --to T]
Frames of the original video -> new camera path -> captions -> x264."""
import sys, json, subprocess, time
import numpy as np, cv2
sys.path.insert(0, '/tmp/claude-0/s/206879061992/scratchpad/build')
import camera
from captions import Captioner

src, capj, audio, out = sys.argv[1:5]
t_from = float(sys.argv[sys.argv.index('--from') + 1]) if '--from' in sys.argv else 0.0
t_to = float(sys.argv[sys.argv.index('--to') + 1]) if '--to' in sys.argv else 1e9
W, H, FPS = 1080, 1920, 60
cap = None
if capj != 'none':
    d = json.load(open(capj))
    cap = Captioner(d['lines'], d['lang'])

dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t_from), '-i', src, '-t', str(max(0.01, t_to - t_from)),
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc_cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
if audio != 'none':
    enc_cmd += ['-ss', str(t_from), '-i', audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest']
enc_cmd += ['-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '6500k', '-bufsize', '13000k',
            '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', str(FPS), '-movflags', '+faststart',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out]
enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)
n = int(round(t_from * FPS))
t0 = time.time()
fsz = W * H * 3
sharpen = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], np.float32)
while True:
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz:
        break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    t = n / FPS
    M = camera.matrix(t)
    o = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT_101)
    # restore a little of the detail lost to the digital zoom
    s = float(np.hypot(M[0, 0], M[0, 1]))
    amt = min(0.35, max(0.0, (s - 1.0) * 2.5))
    if amt > 0.01:
        blur = cv2.GaussianBlur(o, (0, 0), 1.1)
        o = cv2.addWeighted(o, 1 + amt, blur, -amt, 0)
    if cap:
        o = cap.overlay(np.ascontiguousarray(o), t)
    enc.stdin.write(np.ascontiguousarray(o).tobytes())
    n += 1
    if n % 300 == 0:
        print(f'{n} frames  {time.time() - t0:.0f}s', flush=True)
enc.stdin.close()
enc.wait()
print('done', n, 'frames', f'{time.time() - t0:.0f}s')
