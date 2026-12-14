import sys, os, json, time, subprocess, math
import numpy as np, skia
sys.path.insert(0, os.path.dirname(__file__))
from core import *
import scenes, toons, neuro
from video import Reader
import timing

SCENES = {k[3:]: v for k, v in vars(scenes).items() if k.startswith('sc_')}
SCENES.update({k: v for k, v in vars(toons).items() if k.startswith('toon_')})
SCENES.update({k: v for k, v in vars(neuro).items() if k.startswith('toon_')})

WORDS = timing.all_words()
NO_CAM = {'vid', 'vcard', 'teaser'}

class Ctx:
    def __init__(self, shot):
        self.shot = shot
        self.readers = {}
        s, e = shot['start'], shot['end']
        self.words = [(a - s, b - s, w) for a, b, w, li in WORDS if s - 0.05 <= a < e - 0.05]
        # words for sync lookups include a little before/after
        self.words_all = [(a - s, b - s, w) for a, b, w, li in WORDS if s - 0.3 <= a < e + 0.5]

    def reader(self, key, clip, ss=0.0, speed=1.0, grade=None, hflip=False, crop=None, size=(W, H)):
        if key not in self.readers:
            self.readers[key] = Reader(clip, ss, self.shot['end'] - self.shot['start'] + 0.2, size, speed, grade, hflip, crop)
        return self.readers[key]

    def close(self):
        for r in self.readers.values(): r.close()

def load_shots():
    import importlib
    import edl
    importlib.reload(edl)
    return edl.build()

def render_shot_frames(shot, c, surf, emit, f0=None, f1=None):
    X = Ctx(shot)
    fn = SCENES[shot['type']]
    d = shot['end'] - shot['start']
    fa = int(round(shot['start'] * FPS)); fb = int(round(shot['end'] * FPS))
    if f0 is not None: fa = max(fa, f0)
    if f1 is not None: fb = min(fb, f1)
    for fi in range(int(round(shot['start'] * FPS)), fb):
        t = fi / FPS - shot['start']
        if fi < fa:
            # advance video readers without drawing (keeps sync when starting mid-shot)
            for r in X.readers.values(): r.next()
            continue
        c.save()
        c.clear(C('#000000'))
        cam = shot['type'] not in NO_CAM and not shot.get('cap')
        if cam:
            # constant slow push-in + drift so graphics never sit still
            zz = 1 + min(0.014 * t, 0.08)
            if not shot.get('nopunch'):
                zz *= 1 + 0.045 * (1 - e_out(clamp(t / 0.28)))   # entry punch-in
            dx = (1 if int(shot['start'] * 7) % 2 else -1) * 6.0 * t
            c.translate(W / 2 + dx, H / 2); c.scale(zz, zz); c.translate(-W / 2, -H / 2)
            CAM['on'] = True; CAM['pending'].clear()
        try:
            fn(c, t, d, shot, X)
        except Exception as e:
            import traceback; traceback.print_exc()
            raise
        finally:
            CAM['on'] = False
        c.restore()
        if shot.get('flash') and t < 0.18:
            c.drawRect(skia.Rect.MakeWH(W, H), paint('#FFFFFF', 210 * (1 - t / 0.18) ** 1.5))
        for s_, a_ in CAM['pending']:
            credit(c, s_, a_)
        CAM['pending'].clear()
        # fade from black at very start / to black at very end
        gt = fi / FPS
        if gt < 0.35:
            c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 255 * (1 - gt / 0.35)))
        if gt > timing.TOTAL - 1.0:
            c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 255 * clamp((gt - (timing.TOTAL - 1.0)) / 1.0)))
        emit(fi, surf)
    X.close()

def worker(args):
    wid, shots, outpath = args
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p', '-threads', '2', outpath]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = [0]
    t0 = time.time()
    def emit(fi, surf):
        a = surf.toarray(colorType=skia.kRGBA_8888_ColorType)
        p.stdin.write(a.tobytes())
        n[0] += 1
        if n[0] % 300 == 0:
            print(f'[w{wid}] {n[0]} frames {n[0] / (time.time() - t0):.1f} fps', flush=True)
    for sh in shots:
        render_shot_frames(sh, c, surf, emit)
    p.stdin.close(); p.wait()
    return outpath

def full(nproc=4, outdir=None):
    shots = load_shots()
    outdir = outdir or f'{S}/build/seg'
    os.makedirs(outdir, exist_ok=True)
    total_frames = int(round(timing.TOTAL * FPS))
    # balance by frames (vid shots cost a bit more)
    costs = [(sh['end'] - sh['start']) * (1.25 if sh['type'] in ('vid',) else 1.0) for sh in shots]
    tot = sum(costs); target = tot / nproc
    groups, cur, acc = [], [], 0
    for sh, cst in zip(shots, costs):
        cur.append(sh); acc += cst
        if acc >= target and len(groups) < nproc - 1:
            groups.append(cur); cur, acc = [], 0
    if cur: groups.append(cur)
    from multiprocessing import Pool
    jobs = [(i, g, f'{outdir}/seg{i:02d}.mp4') for i, g in enumerate(groups)]
    with Pool(len(jobs)) as pool:
        outs = pool.map(worker, jobs)
    with open(f'{outdir}/list.txt', 'w') as f:
        for o in outs: f.write(f"file '{o}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{outdir}/list.txt', '-c', 'copy', f'{S}/build/video_noaudio.mp4'], check=True)
    print('done video')

def stills(times, out=f'{S}/build/preview', scale=0.5):
    """render single frames at given global times (seconds) -> png"""
    os.makedirs(out, exist_ok=True)
    shots = load_shots()
    surf = skia.Surface(W, H); c = surf.getCanvas()
    for gt in times:
        fi = int(round(gt * FPS))
        sh = next((s for s in shots if s['start'] * FPS <= fi < s['end'] * FPS + 0.5), shots[-1])
        res = {}
        def emit(fj, surf):
            if fj == fi:
                a = surf.toarray(colorType=skia.kRGBA_8888_ColorType)
                res['a'] = a
        render_shot_frames(sh, c, surf, emit, f0=fi, f1=fi + 1)
        a = res.get('a')
        if a is None: continue
        import cv2
        im = cv2.cvtColor(a, cv2.COLOR_RGBA2BGR)
        if scale != 1: im = cv2.resize(im, (int(W * scale), int(H * scale)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{out}/f_{gt:07.2f}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 88])
    return out

def clip(t0, t1, out):
    """render a time range to mp4 (single process) for checking motion"""
    shots = load_shots()
    surf = skia.Surface(W, H); c = surf.getCanvas()
    f0, f1 = int(t0 * FPS), int(t1 * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-vf', 'scale=960:540', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    def emit(fi, surf): p.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    for sh in shots:
        a, b = sh['start'] * FPS, sh['end'] * FPS
        if b <= f0 or a >= f1: continue
        render_shot_frames(sh, c, surf, emit, f0=f0, f1=f1)
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'full':
        full(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif cmd == 'stills':
        stills([float(x) for x in sys.argv[2:]])
    elif cmd == 'clip':
        clip(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
