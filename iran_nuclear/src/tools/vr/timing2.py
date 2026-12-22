import json, re, os
S = os.environ.get('VIDEO_WORK')
L = json.load(open(f'{S}/build/lines.json'))
LEAD = 0.5
def gap_after(i):
    s = L[i]['text'].strip()
    g = 0.48
    if s.endswith(','): g = 0.18
    elif s.endswith('?'): g = 0.72
    elif s.endswith('.') or s.endswith('"'): g = 0.58
    if i + 1 < len(L) and L[i + 1]['sec'] != L[i]['sec']:
        g += 1.6
    if i + 1 < len(L) and L[i + 1]['dirs'] and any(d[2].startswith(('chap(', 'night(', 'title(')) for d in L[i + 1]['dirs']):
        g += 0.35
    if L[i]['dirs'] and any(d[2].startswith(('chap(', 'title(')) for d in L[i]['dirs']):
        g += 0.6
    return g
starts = []; t = LEAD
for i, l in enumerate(L):
    starts.append(t); t += l['dur'] + gap_after(i)
TOTAL = t + 3.0
def nw(w): return re.sub(r"[^a-z0-9$%.]", '', w.lower()).strip('.')
def word_time(i, key, occ=0):
    ws = L[i]['words']; k = nw(key); n = 0
    for w in ws:
        if nw(w[2]).startswith(k):
            if n == occ: return starts[i] + w[0]
            n += 1
    raise KeyError(f'word {key!r} not in line {i}: {L[i]["text"]}')
def all_words():
    return [(starts[i] + a, starts[i] + b, w, i) for i, l in enumerate(L) for a, b, w in l['words']]
if __name__ == '__main__': print('total', TOTAL, TOTAL / 60)
