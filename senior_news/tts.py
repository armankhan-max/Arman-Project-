"""Narration with Kokoro-82M (local, CPU). Voice = blend of two male voices for a distinct, warm news-anchor tone.

python tts.py --out build/voice   ->  build/voice/beat_###.wav + durations.json
"""
import argparse
import json
import os
import hashlib
import re

import numpy as np
import soundfile as sf
import torch

from beats import BEATS

SR = 24000
FIX = [
    (r"\bIRMAA\b", "[IRMAA](/ˈɜɹmə/)"), (r"\bRoth\b", "[Roth](/ɹˈɔθ/)"), (r"\bCOLA\b", "Cola"), (r"\bIRAs\b", "I R A's"), (r"\bIRA\b", "I R A"),
    (r"\bIRS\b", "I R S"), (r"\bRMDs\b", "R M D's"), (r"\bQCDs\b", "Q C D's"), (r"R M Ds", "R M D's"), (r"Q C Ds", "Q C D's"),
    (r"four oh one ks", "four oh one K's"), (r"four oh one k", "four oh one K"),
]


def vkey(text):
    return hashlib.md5(text.encode()).hexdigest()[:12]


def norm(t):
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="build/voice")
    ap.add_argument("--speed", type=float, default=0.94)
    ap.add_argument("--only", type=int, default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    from kokoro import KPipeline
    torch.set_num_threads(4)
    p = KPipeline(lang_code="a")
    v = 0.65 * p.load_voice("am_michael") + 0.35 * p.load_voice("am_fenrir")
    durs = {}
    path = os.path.join(a.out, "durations.json")
    if os.path.exists(path):
        durs = json.load(open(path))
    for i, b in enumerate(BEATS):
        if a.only is not None and i != a.only:
            continue
        key = vkey(b["vo"])
        f = os.path.join(a.out, key + ".wav")
        if os.path.exists(f) and key in durs and a.only is None:
            continue
        chunks = [r.audio.numpy() for r in p(norm(b["vo"]), voice=v, speed=a.speed)]
        gap = np.zeros(int(0.12 * SR), np.float32)
        aud = np.concatenate([np.concatenate([c, gap]) for c in chunks])
        # trim leading/trailing silence
        nz = np.nonzero(np.abs(aud) > 0.01)[0]
        aud = aud[max(0, nz[0] - 600): nz[-1] + 2400]
        sf.write(f, aud, SR)
        durs[key] = len(aud) / SR
        json.dump(durs, open(path, "w"), indent=1)
        print(i, round(durs[key], 2), flush=True)
    print("total", sum(durs[vkey(b["vo"])] for b in BEATS) / 60)


if __name__ == "__main__":
    main()
