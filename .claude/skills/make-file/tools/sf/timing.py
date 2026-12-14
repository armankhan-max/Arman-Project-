import json, re, os
S = os.environ.get('VIDEO_WORK')
L = json.load(open(f'{S}/build/lines.json'))
LEAD = 0.7
CH_GAP = 2.1           # silence before a new chapter (chapter card)
CHAPTERS = ('c1', 'c2', 'c3', 'c4', 'c5', 'outro')
EXTRA = {}             # extra pause after line i
def gap_after(i):
    s = L[i]['text'].strip()
    g = 0.30
    if s.endswith(','): g = 0.12
    elif s.endswith('?'): g = 0.45
    elif s.endswith('.'): g = 0.32
    return g + EXTRA.get(i, 0.0)
starts = []; CH_START = {}
t = LEAD
for i, l in enumerate(L):
    if i > 0 and l['sec'] != L[i - 1]['sec']:
        if l['sec'] in CHAPTERS:
            CH_START[l['sec']] = t
            t += CH_GAP
        else:
            t += 0.3
    starts.append(t)
    t += l['dur'] + gap_after(i)
TOTAL = t + 4.5
def line_start(i): return starts[i]
def line_end(i): return starts[i] + L[i]['dur']
def nw(w): return re.sub(r"[^a-z0-9$%.]", '', w.lower()).strip('.')
def word_time(i, key, occ=0):
    ws = L[i]['words']
    if isinstance(key, int): return starts[i] + ws[key][0]
    k = nw(key); n = 0
    for w in ws:
        if nw(w[2]).startswith(k):
            if n == occ: return starts[i] + w[0]
            n += 1
    raise KeyError(f'word {key!r} not in line {i}: {L[i]["text"]}')
def all_words():
    return [(starts[i] + a, starts[i] + b, w, i) for i, l in enumerate(L) for a, b, w in l['words']]
if __name__ == '__main__':
    print('total', round(TOTAL, 1), round(TOTAL / 60, 2), CH_START)
