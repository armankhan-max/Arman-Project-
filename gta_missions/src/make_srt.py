"""captions_en.srt from the aligned words (build/lines.json) placed on the final timeline (timing.py)."""
import os, sys
S = os.environ['VIDEO_WORK']
sys.path.insert(0, f'{S}/tools/vr')
import timing as T

def fmt(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

cues = []
for i, l in enumerate(T.L):
    st = T.line_start(i); cur = []
    for k, (a, b, w) in enumerate(l['words']):
        cur.append((st + a, st + b, w))
        txt = ' '.join(x[2] for x in cur)
        nxt = l['words'][k + 1][2] if k + 1 < len(l['words']) else None
        brk = (nxt is None or w[-1] in ',.?!;:' and len(txt) > 14 or len(txt + ' ' + (nxt or '')) > 42
               or cur[-1][1] - cur[0][0] > 3.2)
        if brk:
            cues.append([cur[0][0], cur[-1][1], txt]); cur = []
for k in range(len(cues) - 1):
    cues[k][1] = min(cues[k][1] + 0.25, cues[k + 1][0] - 0.01)
with open(sys.argv[1], 'w') as f:
    for n, (a, b, t) in enumerate(cues, 1):
        f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{t}\n\n')
print(len(cues), 'cues')
