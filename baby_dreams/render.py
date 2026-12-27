"""python render.py out.mp4 : renders every shot in parallel segments, checks frame count, muxes the mix"""
import os, sys, json, subprocess, copy, multiprocessing as mp
os.environ.setdefault('PLATES', '/tmp/claude-0/s/479561631047/scratchpad/work/pl')
from engine import *; import edl
W_ = os.environ.get('WORK', '/tmp/claude-0/s/479561631047/scratchpad/work'); TL = json.load(open(f'{W_}/timeline.json')); NF = int(round(TL['total'] * FPS)); MAXLEN = 3.1
def plan():
    out = []; c = 0
    for l, shots in zip(TL['lines'], edl.E):
        e = min(NF, int(round(l['end'] * FPS))); n = e - c; k = len(shots)
        while k > 1 and n / k < 13: k -= 1; 
        shots = shots[:k]
        for sh in shots:   # whoever is speaking uses their hands
            for it in sh.items:
                if not it.prop and it.who == l['who'] and not it.k.get('hold') and isinstance(it.pose, str): it.pose = {'stand': 'talk', 'bsit': 'btalk', 'sit': 'sittalk'}.get(it.pose, it.pose)
        b = [c + round(n * j / k) for j in range(k + 1)]
        for j, sh in enumerate(shots):
            a, z = b[j], b[j + 1]; m = max(1, math.ceil((z - a) / FPS / MAXLEN))
            for q in range(m):   # long beat: cut in closer so something changes every few seconds
                s = copy.copy(sh); s0 = a + (z - a) * q // m; s1 = a + (z - a) * (q + 1) // m
                if q: s.zoom = sh.zoom * (1.32 if q % 2 else 1.); s.flash = 0; f = [it for it in sh.items if not it.prop]; s.focus = (.5 + (val(f[0].u, .5) * .5 if f else 0) * .8, .44)
                out.append((l['i'], s, s0, s1, a, z))
        c = e
    return out
def talk_at(i, f):
    l = TL['lines'][i]
    if l['who'] == 'N': return {}
    k = f - int(l['t'] * FPS); e = TL['env'][i]; return {l['who']: e[k] if 0 <= k < len(e) else 0.}
def frames(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip(); return int(r) if r.isdigit() else 0
def seg(n):
    part = JOBS[n]; f = f'{W_}/seg/{n:03d}.mp4'
    if '--resume' in sys.argv and frames(f) == sum(p[3] - p[2] for p in part): return f
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '50', f], stdin=subprocess.PIPE)
    for i, sh, s0, s1, a0, z0 in part:
        for k in range(s0, s1):
            s = render(sh, (k - s0) / FPS, (s1 - s0) / FPS, talk_at(i, k), t0=s0 / FPS); p.stdin.write(s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(n, flush=True); return f
if __name__ == '__main__':
    P = plan(); os.makedirs(f'{W_}/seg', exist_ok=True); lens = [(s1 - s0) / FPS for _, _, s0, s1, _, _ in P]; print('shots', len(P), 'avg', sum(lens) / len(lens), 'max', max(lens), 'frames', NF, P[-1][3])
    if '--plan' in sys.argv: sys.exit()
    BD = f'{W_}/bounds.json'   # fixed segment borders in frames, so one fixed shot never forces a full render
    if not os.path.exists(BD): json.dump([P[k][2] for k in range(0, len(P), 12)], open(BD, 'w'))
    bd = json.load(open(BD)) + [NF]; J = [(n, [p for p in P if a <= p[2] < z]) for n, (a, z) in enumerate(zip(bd, bd[1:]))]
    if '--only' in sys.argv: w = set(map(int, sys.argv[sys.argv.index('--only') + 1].split(','))); J2 = [j for j in J if any(p[0] in w for p in j[1])]
    else: J2 = J
    JOBS = dict(J); J2 = [j[0] for j in J2]
    with mp.get_context('fork').Pool(int(os.environ.get('PROCS', 4)), maxtasksperchild=6) as pool: pool.map(seg, J2, chunksize=1)
    open(f'{W_}/seg.txt', 'w').write(''.join(f"file '{W_}/seg/{n:03d}.mp4'\n" for n, _ in J)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W_}/seg.txt', '-i', f'{W_}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', sys.argv[1]], check=True)
