import json, re
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
L = json.load(open(f'{S}/build/lines.json'))

LEAD = 0.45
TITLE_AFTER = 4        # title card after this line
TITLE_DUR = 3.2
# extra pause AFTER line i (dramatic beats)
EXTRA = {9: 0.3, 13: 0.25, 16: 0.35, 35: 0.25, 43: 0.2, 58: 0.25, 65: 0.3, 73: 0.25, 87: 0.2, 94: 0.2, 109: 0.2, 114: 0.35, 133: 0.2, 134: 0.25, 148: 0.3, 167: 0.3, 171: 0.2, 181: 0.2, 206: 0.25, 209: 0.3, 211: 0.3, 221: 0.25, 228: 0.25}

def gap_after(i):
    s = L[i]['text'].strip()
    g = 0.16
    if s.endswith(','): g = 0.06
    elif s.endswith('?'): g = 0.26
    elif s.endswith('.'): g = 0.18
    if i + 1 < len(L) and L[i + 1]['sec'] != L[i]['sec']:
        g += 0.4
    return 0.7 * g + EXTRA.get(i, 0.0)   # 0.7 = faster pacing than the baby-products video

starts = []
t = LEAD
for i, l in enumerate(L):
    starts.append(t)
    t += l['dur'] + gap_after(i)
    if i == TITLE_AFTER:
        TITLE_START = t - gap_after(i) + 0.25
        t = TITLE_START + TITLE_DUR
TOTAL = t + 2.5   # tail on outro

def line_start(i): return starts[i]
def line_end(i): return starts[i] + L[i]['dur']

def nw(w): return re.sub(r"[^a-z0-9$%.]", '', w.lower()).strip('.')

def word_time(i, key, occ=0):
    ws = L[i]['words']
    if isinstance(key, int):
        return starts[i] + ws[key][0]
    k = nw(key)
    n = 0
    for w in ws:
        if nw(w[2]).startswith(k):
            if n == occ: return starts[i] + w[0]
            n += 1
    raise KeyError(f'word {key!r} not in line {i}: {L[i]["text"]}')

def all_words():
    out = []
    for i, l in enumerate(L):
        for a, b, w in l['words']:
            out.append((starts[i] + a, starts[i] + b, w, i))
    return out

if __name__ == '__main__':
    print('total', TOTAL, TOTAL / 60, 'title at', TITLE_START)
