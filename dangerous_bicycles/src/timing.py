import json, re
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
L = json.load(open(f'{S}/build/lines.json'))

LEAD = 0.45
TITLE_AFTER = 3        # title card after this line
TITLE_DUR = 3.2
# extra pause AFTER line i (dramatic beats)
EXTRA = {15: 0.25, 18: 0.3, 30: 0.35, 43: 0.35, 62: 0.25, 76: 0.2, 107: 0.3, 125: 0.35, 128: 0.3, 145: 0.2, 160: 0.3, 168: 0.2, 184: 0.3, 188: 0.3, 191: 0.2, 197: 0.2}   # fill per video: {line_index: extra_pause_seconds}, keep <= 0.35 (fast pacing)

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
