"""Narration for an OBSIDIAN FILES episode (channel voice = Kokoro `am_michael`, see channel_config.json).

Usage: python tts.py <episode_dir> [--speed 1.12] [--only N]
Reads <episode_dir>/script_*.py (BEATS, SAY), writes voice.wav + timeline.json there.

Each beat's sentences are synthesized separately so every beat has exact start/end times.
Silent beats (a number instead of text) become holds of that many seconds.
"""
import argparse
import glob
import importlib.util
import json
import os
import re

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "..", "channel_config.json")))
SR = 24000


def load_script(ep):
    path = sorted(glob.glob(os.path.join(ep, "script_*.py")))[0]
    spec = importlib.util.spec_from_file_location("script", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sentences(text):
    parts = re.split(r"(?<=[.?!])\s+(?=[A-Z0-9“\"'])", text.strip())
    return [p for p in parts if p.strip()]


def apply_say(text, say):
    for k in sorted(say, key=len, reverse=True):
        text = re.sub(r"(?<![\w-])" + re.escape(k) + r"(?![\w-])", say[k], text)
    return text


def trim(a, thr=0.004):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s, e = max(0, idx[0] - int(0.02 * SR)), min(len(a), idx[-1] + int(0.06 * SR))
    return a[s:e]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep")
    ap.add_argument("--speed", type=float, default=CFG["voice"]["speed"])
    a = ap.parse_args()
    from kokoro_onnx import Kokoro
    v = CFG["voice"]
    k = Kokoro(v["model_path"], v["voices_path"])
    m = load_script(a.ep)
    say = getattr(m, "SAY", {})
    out, tl, t = [], [], 0.6
    out.append(np.zeros(int(0.6 * SR), np.float32))
    gap_s, gap_b = v["sentence_gap"], v["beat_gap"]
    for i, (txt, shot) in enumerate(m.BEATS):
        if not isinstance(txt, str):
            n = int(float(txt) * SR)
            out.append(np.zeros(n, np.float32))
            tl.append(dict(i=i, start=t, end=t + n / SR, text=None, sents=[]))
            t += n / SR
            continue
        st = t
        sl = []
        for j, s in enumerate(sentences(txt)):
            audio, sr = k.create(apply_say(s, say), voice=v["voice"], speed=a.speed, lang=v["lang"])
            audio = trim(audio.astype(np.float32))
            sl.append(dict(start=t, end=t + len(audio) / SR, text=s))
            out.append(audio)
            t += len(audio) / SR
            g = np.zeros(int(gap_s * SR), np.float32)
            out.append(g)
            t += gap_s
        t += gap_b - gap_s
        out.append(np.zeros(int((gap_b - gap_s) * SR), np.float32))
        tl.append(dict(i=i, start=st, end=t, text=txt, sents=sl))
        print(f"{i:3d} {st:7.1f}s  {txt[:60]}", flush=True)
    out.append(np.zeros(int(1.0 * SR), np.float32))
    wav = np.concatenate(out)
    sf.write(os.path.join(a.ep, "voice.wav"), wav, SR)
    json.dump(dict(duration=len(wav) / SR, beats=tl), open(os.path.join(a.ep, "timeline.json"), "w"), indent=1)
    print("duration", len(wav) / SR / 60, "min")


if __name__ == "__main__":
    main()
