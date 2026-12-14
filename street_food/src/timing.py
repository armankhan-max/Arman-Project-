import json, re
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
L = json.load(open(f'{S}/build/lines.json'))

LEAD = 0.45
TITLE_AFTER = 3        # title card after this line
TITLE_DUR = 3.2
# extra pause AFTER line i (dramatic beats)
EXTRA = {2: 0.3, 12: 0.35, 17: 0.25, 25: 0.35, 26: 0.2, 36: 0.3, 42: 0.25, 45: 0.3, 46: 0.2, 57: 0.25, 61: 0.2, 64: 0.3, 68: 0.35, 80: 0.25, 84: 0.2, 87: 0.2, 97: 0.25, 102: 0.25, 105: 0.3, 115: 0.3, 117: 0.2, 123: 0.35, 124: 0.2, 134: 0.25, 135: 0.3, 141: 0.25, 145: 0.35, 156: 0.25, 160: 0.3, 164: 0.35, 171: 0.35, 177: 0.3, 179: 0.2, 189: 0.25, 194: 0.35, 199: 0.35, 201: 0.2, 211: 0.3, 214: 0.3, 217: 0.35, 219: 0.2, 223: 0.3, 230: 0.2}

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
