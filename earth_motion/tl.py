"""Timeline: sentence times from build/timeline.json; word-time estimates for sync."""
import json
import os

from script import L

HERE = os.path.dirname(os.path.abspath(__file__))
_D = json.load(open(os.path.join(HERE, "build", "timeline.json")))
DUR = _D["duration"]
LINES = _D["lines"]
ORDER = [l["id"] for l in LINES]
S = {l["id"]: l["start"] for l in LINES}
E = {l["id"]: l["end"] for l in LINES}
CAP = {l["id"]: l["cap"] for l in LINES}
SAY = {i: (s or c) for i, c, s, _ in L}


def NX(i):
    k = ORDER.index(i)
    return S[ORDER[k + 1]] if k + 1 < len(ORDER) else DUR


def wt(i, word, occ=0):
    """estimated time the narrator starts saying `word` in line i (char-proportional)."""
    s = SAY[i]
    low = s.lower()
    pos = -1
    for _ in range(occ + 1):
        pos = low.find(word.lower(), pos + 1)
    if pos < 0:
        raise KeyError(f"{word!r} not in {i}")
    return S[i] + (E[i] - S[i]) * pos / len(s)
