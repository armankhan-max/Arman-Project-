import sys, os, json, math, subprocess, numpy as np
S = os.environ.get('SCR', '/tmp/claude-0/s/564541579254/scratchpad')
sys.path.insert(0, S + '/code')
from script import B
import render2, render3
import render as R

durs = json.load(open(S + '/vo/durs.json'))
VO_OFF = 0.12

def plan():
    out = []; t = 0.0
    for i, b in enumerate(B):
        vd = durs[i]
        if b['say']:
            d = vd + VO_OFF + 0.42
            if b['v'] in ('stamp', 'verdict'): d = max(d, 2.6)
            if b['v'] == 'next': d += 0.4
            if b['v'] == 'end': d = vd + 3.4
            if b['v'] == 'board': d = max(d, 4.0)
            if b['v'] == 'flatline': d = max(d, 4.2)
        else:
            d = b['dur']
        d = round(d * R.FPS) / R.FPS
        bb = dict(b); bb['_vd'] = vd; bb['_i'] = i
        out.append(dict(i=i, start=t, d=d, beat=bb, vd=vd)); t += d
    return out, t

def stills(which=None, frac=0.7):
    from PIL import Image
    P, T = plan(); os.makedirs(S + '/stills', exist_ok=True)
    for p in P:
        if which and p['i'] not in which: continue
        tt = p['d'] * frac
        fr = R.render_frame(p['beat'], tt, p['d'], int(tt * 30))
        Image.fromarray(fr).resize((640, 360)).save(f"{S}/stills/{p['i']:03d}_{p['beat']['v']}.jpg")
    print('total', T)

def video(jobs=4):
    from multiprocessing import Pool
    P, T = plan(); os.makedirs(S + '/seg', exist_ok=True)
    args = []; fi = 0
    for p in P:
        outp = f"{S}/seg/{p['i']:03d}.mp4"
        if not os.path.exists(outp + '.ok'): args.append((p['i'], p['beat'], p['d'], outp, int(p['start'] * 30)))
    args.sort(key=lambda a: -a[2])
    with Pool(jobs) as pool:
        for i, n in pool.imap_unordered(R.render_beat, args):
            print('done', i, n, flush=True)
    with open(S + '/seg/list.txt', 'w') as f:
        for p in P: f.write(f"file '{S}/seg/{p['i']:03d}.mp4'\n")
    print('TOTAL', T)

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        w = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 and sys.argv[2] != 'all' else None
        stills(w, float(sys.argv[3]) if len(sys.argv) > 3 else 0.7)
    elif sys.argv[1] == 'plan':
        P, T = plan(); json.dump([dict(i=p['i'], start=p['start'], d=p['d'], vd=p['vd'], v=p['beat']['v'], beat={k: v for k, v in p['beat'].items() if isinstance(v, (int, float, str, list, tuple, type(None)))}) for p in P], open(S + '/plan.json', 'w')); print(T)
    elif sys.argv[1] == 'video':
        video(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
