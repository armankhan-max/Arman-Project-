"""Builds English subtitles (SRT) and chapter timestamps from build/timeline.json."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(HERE, "build", "timeline.json")))
OUT = os.path.join(HERE, "release")
os.makedirs(OUT, exist_ok=True)

MAX_CHARS = 42 * 2
MAX_DUR = 6.0


def ts(t, sep=","):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def split_two(s):
    if len(s) <= 42:
        return s
    words = s.split()
    best, cut = None, 1
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        score = max(len(a), len(b))
        if best is None or score < best:
            best, cut = score, i
    return " ".join(words[:cut]) + "\n" + " ".join(words[cut:])


cues = []
for sc in TL["scenes"]:
    for ln in sc["lines"]:
        toks = ln["text"].split()
        ws = ln["words"]
        assert len(toks) == len(ws)
        # sentences/clauses first, then split long ones into even parts (no orphan words)
        groups, cur = [], []
        for k, tk in enumerate(toks):
            cur.append(k)
            glen = len(" ".join(toks[c] for c in cur))
            if re.search(r"[.!?]$", tk) or (re.search(r"[,;:\u2014]$", tk) and glen > 45):
                groups.append(cur)
                cur = []
        if cur:
            groups.append(cur)
        merged = []
        for g in groups:
            if merged and len(" ".join(toks[c] for c in merged[-1] + g)) <= 60:
                merged[-1] = merged[-1] + g
            else:
                merged.append(g)
        for g in merged:
            glen = len(" ".join(toks[c] for c in g))
            dur = ws[g[-1]]["e"] - ws[g[0]]["s"]
            n = max(1, -(-glen // MAX_CHARS), int(-(-dur // MAX_DUR)))
            n = min(n, len(g))
            target = glen / n
            parts, cur, acc = [], [], 0
            for c in g:
                cur.append(c)
                acc += len(toks[c]) + 1
                if len(parts) < n - 1 and acc >= target * (len(parts) + 1):
                    parts.append(cur)
                    cur = []
            if cur:
                parts.append(cur)
            for pp in parts:
                cues.append([ws[pp[0]]["s"], ws[pp[-1]]["e"], " ".join(toks[c] for c in pp)])

with open(os.path.join(OUT, "captions_en.srt"), "w") as f:
    for k, (s, e, txt) in enumerate(cues, 1):
        if k < len(cues):
            e = min(max(e + 0.25, s + 1.0), cues[k][0] - 0.02)
        f.write(f"{k}\n{ts(s)} --> {ts(e)}\n{split_two(txt)}\n\n")

chap = []
for sc in TL["scenes"]:
    if sc["chapter"]:
        t = 0 if not chap else int(sc["start"] + 0.5)
        chap.append(f"{t // 60}:{t % 60:02d} {sc['chapter']}")
open(os.path.join(OUT, "chapters.txt"), "w").write("\n".join(chap) + "\n")
print(len(cues), "cues")
print("\n".join(chap))
