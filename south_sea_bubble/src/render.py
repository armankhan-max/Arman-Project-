import sys, os, json, subprocess, time, bisect, math
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, cv2
from core import *
import scenes

D = json.load(open(f'{WK}/build/shots.json'))
SH = D['shots']; TOTAL = D['total']
T0S = [s['t0'] for s in SH]
XF = 0.32  # crossfade
FIRST = {}


def shot_at(t):
    i = bisect.bisect_right(T0S, t) - 1
    return max(0, min(i, len(SH) - 1))


_LEAK = None
def leak(lt):
    global _LEAK
    if _LEAK is None:
        y, x = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
        def blob(cx, cy, r): return np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * r * r)))
        m = blob(30, 60, 90) * 1.0 + blob(160, 20, 70) * 0.6 + blob(460, 250, 110) * 0.5
        col = np.array([255, 150, 60], np.float32)
        _LEAK = np.clip(m[..., None] * col, 0, 255).astype(np.uint8)
    dx = int(lt * 60)
    sm = np.roll(_LEAK, dx, axis=1)
    return cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)


def frame(t, fi):
    i = shot_at(t)
    s = SH[i]
    dur = s['t1'] - s['t0']
    fr = scenes.render_shot(s, t - s['t0'], dur, fi)
    # crossfade into next shot
    if i + 1 < len(SH) and t > s['t1'] - XF:
        n = SH[i + 1]
        k = (t - (s['t1'] - XF)) / XF
        if i + 1 not in FIRST:
            FIRST.clear(); FIRST[i + 1] = scenes.render_shot(n, 0.0, n['t1'] - n['t0'], fi)
        nf = FIRST[i + 1]
        fr = cv2.addWeighted(fr, 1 - k, nf, k, 0)
    # warm light-leak flash at the start of every chapter card
    if s.get('chap') or s.get('k') == 'title':
        lt = t - s['t0']
        if lt < 1.4:
            kk = math.sin(math.pi * min(1, lt / 1.4)) ** 2 * 0.85
            fr = cv2.add(fr, cv2.convertScaleAbs(leak(lt), alpha=kk))
    f = finish(np.ascontiguousarray(fr), fi)
    if t < 1.0: f = cv2.convertScaleAbs(f, alpha=t)
    if t > TOTAL - 2.0: f = cv2.convertScaleAbs(f, alpha=max(0, (TOTAL - t) / 2.0))
    return f


def render_range(fa, fb, out):
    cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for fi in range(fa, fb):
        fr = frame(fi / FPS, fi)
        p.stdin.write(fr.tobytes())
        if (fi - fa) % 900 == 0:
            print(out, fi - fa, '/', fb - fa, round(time.time() - t0), 's', flush=True)
    p.stdin.close(); p.wait()


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        os.makedirs(f'{WK}/build/stills', exist_ok=True)
        for a in sys.argv[2:]:
            t = float(a)
            cv2.imwrite(f'{WK}/build/stills/s_{t:07.2f}.jpg', cv2.cvtColor(frame(t, int(t * FPS)), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
    elif mode == 'seg':
        k, n = int(sys.argv[2]), int(sys.argv[3])
        NF = int(TOTAL * FPS)
        fa, fb = NF * k // n, NF * (k + 1) // n
        render_range(fa, fb, f'{WK}/build/seg_{k:02d}.mp4')
