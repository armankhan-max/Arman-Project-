"""captions_en.srt from the aligned narration (script words + whisper timings)"""
import sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import timing as T

def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

subs = []
for i, ln in enumerate(T.L):
    ws = ln['words']; t0 = T.line_start(i)
    cur = []
    def flush():
        if cur:
            subs.append([t0 + cur[0][0], t0 + cur[-1][1], ' '.join(w[2] for w in cur)])
    for k, w in enumerate(ws):
        cur.append(w)
        txt = ' '.join(x[2] for x in cur)
        end_punct = w[2][-1] in ',.?!;:'
        if len(txt) >= 34 or (end_punct and len(txt) >= 16) or k == len(ws) - 1:
            flush(); cur = []
for a, b in zip(subs, subs[1:]):
    a[1] = min(max(a[1] + 0.25, a[1]), b[0] - 0.01)
subs[-1][1] += 0.4
out = sys.argv[1] if len(sys.argv) > 1 else 'captions_en.srt'
with open(out, 'w') as f:
    for n, (a, b, t) in enumerate(subs, 1):
        f.write(f'{n}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
print(len(subs), 'subs ->', out)
