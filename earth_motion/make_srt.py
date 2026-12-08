"""Write captions_en.srt from build/timeline.json (sentence-level, split into readable chunks)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "build", "timeline.json")))
MAXC = 84


def ts(x):
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


def chunks(text):
    parts = [p for p in re.split(r"(?<=[.?!:])\s+", text) if p]
    out = []
    for p in parts:
        while len(p) > MAXC:
            cut = p.rfind(", ", 0, MAXC)
            cut = cut + 1 if cut > 20 else p.rfind(" ", 0, MAXC)
            out.append(p[:cut].strip())
            p = p[cut:].strip()
        out.append(p)
    merged = []
    for p in out:
        if merged and len(merged[-1]) + len(p) + 1 <= MAXC // 2:
            merged[-1] += " " + p
        else:
            merged.append(p)
    return merged


def wrap(s):
    if len(s) <= 42:
        return s
    mid = len(s) // 2
    i = s.rfind(" ", 0, mid + 8)
    return s[:i] + "\n" + s[i + 1:]


n = 1
lines = []
for ln in D["lines"]:
    a, b = ln["start"], ln["end"]
    cs = chunks(ln["cap"])
    tot = sum(len(c) for c in cs)
    t = a
    for c in cs:
        d = (b - a) * len(c) / tot
        lines.append(f"{n}\n{ts(t)} --> {ts(t + d)}\n{wrap(c)}\n")
        t += d
        n += 1
open(os.path.join(HERE, "captions_en.srt"), "w").write("\n".join(lines))
print("captions:", n - 1)
