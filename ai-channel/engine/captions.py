"""Write YouTube captions (.srt) from an episode's timeline.json.

Usage: python engine/captions.py EPISODE   -> EPISODE/captions_en.srt
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    ep = os.path.join(ROOT, sys.argv[1])
    tl = json.load(open(os.path.join(ep, "build", "timeline.json")))
    out, n = [], 1
    for sc in tl["scenes"]:
        for ln in sc["lines"]:
            out.append(f"{n}\n{ts(ln['start'])} --> {ts(ln['end'] + 0.2)}\n{ln['text']}\n")
            n += 1
    open(os.path.join(ep, "captions_en.srt"), "w").write("\n".join(out))
    print(n - 1, "captions")


if __name__ == "__main__":
    main()
