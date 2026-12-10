import json, re
S = '/tmp/claude-0/s/630872329378/scratchpad'
L = json.load(open(f'{S}/build/lines.json'))

LEAD = 0.45
TITLE_AFTER = 3        # title card after this line
TITLE_DUR = 3.2
# extra pause AFTER line i (dramatic beats)
EXTRA = {
    3: 0.0, 10: 0.15, 26: 0.35, 31: 0.15, 35: 0.25, 42: 0.25, 43: 0.55, 45: 0.2, 47: 0.35, 49: 0.1,
    55: 0.35, 58: 0.15, 61: 0.15, 65: 0.35, 71: 0.2, 81: 0.25, 83: 0.35, 88: 0.1, 92: 0.2, 99: 0.35,
    107: 0.2, 108: 0.55, 111: 0.35, 119: 0.3, 124: 0.2, 126: 0.35, 128: 0.15, 131: 0.15, 136: 0.35,
    140: 0.15, 146: 0.2, 149: 0.35, 151: 0.1, 159: 0.2, 166: 0.35, 169: 0.15, 180: 0.35, 181: 0.1,
    187: 0.15, 191: 0.2, 193: 0.2, 195: 0.6, 197: 0.15, 198: 0.2, 200: 0.0,
}

def gap_after(i):
    s = L[i]['text'].strip()
    g = 0.16
    if s.endswith(','): g = 0.06
    elif s.endswith('?'): g = 0.26
    elif s.endswith('.'): g = 0.18
    if i + 1 < len(L) and L[i + 1]['sec'] != L[i]['sec']:
        g += 0.4
    return g + EXTRA.get(i, 0.0)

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
