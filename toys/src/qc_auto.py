"""automated still QC: render 2 stills per shot, report low-detail / near-black / exceptions (no visual review)"""
import sys, os, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import edl, render
from core import S
from PIL import Image
shots = edl.build()
out = f'{S}/build/qc'; os.makedirs(out, exist_ok=True)
ts = []
for i, s in enumerate(shots):
    d = s['end'] - s['start']
    for fr in (0.12, 0.8):
        ts.append((i, round(s['start'] + max(0.06, min(d * fr, d - 0.1)), 2), s))
render.stills([t for _, t, _ in ts], out=out, scale=0.25)
bad = 0
for i, t, s in ts:
    f = f'{out}/f_{t:07.2f}.jpg'
    if not os.path.exists(f): print('NOFRAME', i, t, s['type']); bad += 1; continue
    a = np.asarray(Image.open(f).convert('L'), np.float32)
    st, mn = a.std(), a.mean()
    # edge density: fraction of pixels with strong gradient
    g = np.abs(np.diff(a, axis=1)).mean()
    if st < 10 or mn < 8 or (g < 0.35 and st < 20):
        print(f'LOW {i:3d} t={t:7.2f} {s["type"]:12s} std={st:5.1f} mean={mn:5.1f} grad={g:4.2f} {str(s.get("clip") or s.get("img") or s.get("title") or "")[-40:]}'); bad += 1
    os.remove(f)
print('checked', len(ts), 'flagged', bad)
