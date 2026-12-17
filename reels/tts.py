"""Voiceover generator (Kokoro-82M, offline ONNX).

Each story line is synthesized separately so every line can get its own
speed (emotion / pacing) and its own pause before it. Returns a timeline
that the renderer uses to sync visuals to the voice.
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

ASSETS = os.environ.get("KOKORO_ASSETS", "/tmp/claude-0/s/457407590653/scratchpad/tts")
SR = 24000

VOICES = {
    # Hindi: deep male storyteller
    "hi": dict(lang="hi", blend={"hm_omega": 1.0}, pitch=0.955),
    # English: warm deep male narrator (blend of two male voices)
    "en": dict(lang="en-us", blend={"am_michael": 0.6, "am_onyx": 0.4}, pitch=0.96),
}

_k = None
HI_SPEED = 1.08
EN_SPEED = 1.02


def kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(ASSETS, "onnx/model.onnx"), os.path.join(ASSETS, "voices.npz"))
    return _k


def style(blend):
    k = kokoro()
    return sum(w * k.get_voice_style(n) for n, w in blend.items())


def trim(a, thr=0.012, pad=0.04):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(pad * SR))
    e = min(len(a), idx[-1] + int(pad * 1.6 * SR))
    return a[s:e]


def synth_story(lines, lang, outdir, lead_in=0.9, tail=3.5):
    """lines: list of dicts {key, hi, en, speed?, gap?}"""
    os.makedirs(outdir, exist_ok=True)
    v = VOICES[lang]
    sty = style(v["blend"])
    k = kokoro()
    t = lead_in
    timeline = []
    clips = []
    for ln in lines:
        text = ln[lang]
        say = text
        if lang == "hi":  # espeak-ng reads nukta flaps as 'r'; plain letters sound closer
            for a, b in (("ड़", "ड"), ("ढ़", "ढ"), ("ख़", "ख")):
                say = say.replace(a, b)
        speed = ln.get("speed", 0.92) * (HI_SPEED if lang == "hi" else EN_SPEED)
        gap = ln.get("gap", 0.35)
        t += gap
        a, sr = k.create(say.replace("।", "."), voice=sty, speed=speed, lang=v["lang"],
                         sentence_pause=0.42, clause_pause=0.16)
        assert sr == SR
        a = trim(a.astype(np.float32))
        dur = len(a) / SR
        timeline.append(dict(key=ln["key"], start=round(t, 3), end=round(t + dur, 3), text=text))
        clips.append((t, a))
        t += dur
    total = t + tail
    track = np.zeros(int(total * SR) + 1, np.float32)
    for st, a in clips:
        i = int(st * SR)
        track[i:i + len(a)] += a
    raw = os.path.join(outdir, f"voice_{lang}_raw.wav")
    sf.write(raw, track, SR)
    # deeper, warmer narrator: slight pitch drop, EQ, gentle compression, small room
    p = v["pitch"]
    out = os.path.join(outdir, f"voice_{lang}.wav")
    af = (f"asetrate={int(SR*p)},atempo={1/p:.5f},aresample=48000,"
          "highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3500:t=q:w=1.2:g=1.5,"
          "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,"
          "aecho=0.8:0.5:45|90:0.18|0.10")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", af, "-ac", "1", out], check=True)
    # atempo/asetrate keep duration, so the timeline is unchanged
    meta = dict(lang=lang, total=round(total, 3), lines=timeline)
    with open(os.path.join(outdir, f"timeline_{lang}.json"), "w") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return meta


if __name__ == "__main__":
    import importlib
    story = importlib.import_module(sys.argv[1])
    for lang in sys.argv[2:] or ["hi", "en"]:
        m = synth_story(story.LINES, lang, os.path.join(os.path.dirname(__file__), "build", sys.argv[1]))
        print(lang, m["total"])
