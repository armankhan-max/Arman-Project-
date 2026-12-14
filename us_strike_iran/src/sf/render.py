import sys, os, json, time, subprocess, math
import numpy as np, skia
sys.path.insert(0, os.path.dirname(__file__))
from core import *
import style
from style import tag_tl, tag_tr, tag_bl, grain, vignette
import scenes_sf
import timing

SCENES = {k[3:]: v for k, v in vars(scenes_sf).items() if k.startswith('sc_')}
CAM_TYPES = {'text', 'stat', 'bars', 'checklist', 'grid', 'quote', 'bomb', 'layers', 'profile'}

class Ctx:
    def __init__(self, shot): self.shot = shot
    def close(self): pass

def load_shots():
    import importlib, edl
    importlib.reload(edl)
    return edl.build()

def render_shot_frames(shot, c, surf, emit, f0=None, f1=None):
    X = Ctx(shot)
    fn = SCENES[shot['type']]
    d = shot['end'] - shot['start']
    fa = int(round(shot['start'] * FPS)); fb = int(round(shot['end'] * FPS))
    if f0 is not None: fa = max(fa, f0)
    if f1 is not None: fb = min(fb, f1)
    for fi in range(fa, fb):
        t = fi / FPS - shot['start']
        c.save(); c.clear(C('#000000'))
        if shot['type'] in CAM_TYPES and not shot.get('nocam'):
            zz = 1 + min(0.008 * t, 0.05)
            dx = (1 if int(shot['start'] * 7) % 2 else -1) * 3.0 * t
            c.translate(W / 2 + dx, H / 2); c.scale(zz, zz); c.translate(-W / 2, -H / 2)
        fn(c, t, d, shot, X)
        c.restore()
        ta = 255 * clamp((t - 0.1) / 0.3)
        if shot.get('tl'): tag_tl(c, shot['tl'], ta)
        if shot.get('tr'): tag_tr(c, shot['tr'], ta, shot.get('tr_color', style.RED))
        if shot.get('bl'): tag_bl(c, shot['bl'], ta)
        vignette(c, shot.get('vig', 0.9))
        grain(c, fi / FPS, shot.get('grain', 14))
        gt = fi / FPS
        if gt < 0.6: c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 255 * (1 - gt / 0.6)))
        if gt > timing.TOTAL - 1.2: c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 255 * clamp((gt - (timing.TOTAL - 1.2)) / 1.2)))
        if shot.get('fadein'):
            c.drawRect(skia.Rect.MakeWH(W, H), paint('#000000', 255 * (1 - clamp(t / shot['fadein']))))
        emit(fi, surf)
    X.close()

def worker(args):
    wid, shots, outpath = args
    surf = skia.Surface(W, H); c = surf.getCanvas()
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-threads', '1', outpath]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = [0]; t0 = time.time()
    def emit(fi, surf):
        p.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        n[0] += 1
        if n[0] % 600 == 0: print(f'[w{wid}] {n[0]} frames {n[0] / (time.time() - t0):.1f} fps', flush=True)
    for sh in shots: render_shot_frames(sh, c, surf, emit)
    p.stdin.close(); p.wait()
    return outpath

def full(nproc=4):
    shots = load_shots()
    outdir = f'{S}/build/seg'; os.makedirs(outdir, exist_ok=True)
    # many small chunks, balanced dynamically
    chunks, cur, acc = [], [], 0
    for sh in shots:
        cur.append(sh); acc += sh['end'] - sh['start']
        if acc > 25: chunks.append(cur); cur, acc = [], 0
    if cur: chunks.append(cur)
    from multiprocessing import Pool
    jobs = [(i, g, f'{outdir}/seg{i:03d}.mp4') for i, g in enumerate(chunks)]
    with Pool(nproc) as pool:
        outs = pool.map(worker, jobs, chunksize=1)
    with open(f'{outdir}/list.txt', 'w') as f:
        for o in outs: f.write(f"file '{o}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{outdir}/list.txt', '-c', 'copy', f'{S}/build/video_noaudio.mp4'], check=True)
    print('done video')

def stills(times, out=None, scale=0.5):
    out = out or f'{S}/build/preview'
    os.makedirs(out, exist_ok=True)
    shots = load_shots()
    surf = skia.Surface(W, H); c = surf.getCanvas()
    import cv2
    for gt in times:
        fi = int(round(gt * FPS))
        sh = next((s for s in shots if s['start'] * FPS <= fi < s['end'] * FPS), shots[-1])
        res = {}
        def emit(fj, surf): res['a'] = surf.toarray(colorType=skia.kRGBA_8888_ColorType)
        render_shot_frames(sh, c, surf, emit, f0=fi, f1=fi + 1)
        if 'a' not in res: continue
        im = cv2.cvtColor(res['a'], cv2.COLOR_RGBA2BGR)
        if scale != 1: im = cv2.resize(im, (int(W * scale), int(H * scale)), interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'{out}/f_{gt:07.2f}.jpg', im, [cv2.IMWRITE_JPEG_QUALITY, 85])
    return out

def clip(t0, t1, out):
    shots = load_shots()
    surf = skia.Surface(W, H); c = surf.getCanvas()
    f0, f1 = int(t0 * FPS), int(t1 * FPS)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-vf', 'scale=960:540', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    def emit(fi, surf): p.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    for sh in shots:
        if sh['end'] * FPS <= f0 or sh['start'] * FPS >= f1: continue
        render_shot_frames(sh, c, surf, emit, f0=f0, f1=f1)
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'full': full(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif cmd == 'stills': stills([float(x) for x in sys.argv[2:]])
    elif cmd == 'mid':   # one still at the middle of every shot
        shots = load_shots(); stills([(s['start'] + s['end']) / 2 for s in shots])
    elif cmd == 'clip': clip(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
