import os, sys, json, re
S = os.environ['VIDEO_WORK']; sys.path.insert(0, f'{S}/tools/vr')
import timing2 as T
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
L = T.L
def ts(x, srt=True):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}' if srt else (f'{h}:{m:02d}:{int(s):02d}' if h else f'{m}:{int(s):02d}')
# captions
cues = []
for i, l in enumerate(L):
    ws = l['words']; st = T.starts[i]
    chunk = []
    def flush(ch):
        if ch: cues.append((st + ch[0][0], st + ch[-1][1], ' '.join(w[2] for w in ch)))
    for w in ws:
        cand = ' '.join(x[2] for x in chunk + [w])
        if len(cand) > 84 and chunk: flush(chunk); chunk = []
        chunk.append(w)
        if (re.search(r'[.?!]$', w[2]) and len(' '.join(x[2] for x in chunk)) > 30) or (w[2].endswith(',') and len(' '.join(x[2] for x in chunk)) > 44): flush(chunk); chunk = []
    flush(chunk)
with open(f'{OUT}/captions_en.srt', 'w') as f:
    for k, (a, b, tx) in enumerate(cues):
        if k + 1 < len(cues): b = min(b + 0.25, cues[k + 1][0] - 0.02)
        if len(tx) > 42:
            words = tx.split(); best = None
            for j in range(1, len(words)):
                d = abs(len(' '.join(words[:j])) - len(' '.join(words[j:])))
                if best is None or d < best[0]: best = (d, j)
            tx = ' '.join(words[:best[1]]) + '\n' + ' '.join(words[best[1]:])
        f.write(f'{k+1}\n{ts(a)} --> {ts(b)}\n{tx}\n\n')
# script
NAMES = {'intro': 'COLD OPEN', 'title': 'TITLE'}
import edl2
secs = []
for i, l in enumerate(L):
    if not secs or secs[-1][0] != l['sec']: secs.append((l['sec'], T.starts[i]))
with open(f'{OUT}/script.txt', 'w') as f:
    cur = None
    for i, l in enumerate(L):
        if l['sec'] != cur:
            cur = l['sec']; f.write(f'\n\n[{ts(T.starts[i], False)}] ### {edl2.CHAP.get(cur, cur.upper())}\n\n')
        f.write(l['text'] + '\n')
json.dump([(s, t, edl2.CHAP.get(s, s)) for s, t in secs], open(f'{OUT}/.chapters.json', 'w'))
print(len(cues), 'cues'); [print(ts(t, False), s, edl2.CHAP.get(s, s)) for s, t in secs]
