"""Realistic voiceover with Chatterbox Multilingual (Resemble AI, MIT licence).

Every line is generated on its own with an emotion level (exaggeration), then
checked with Whisper; a line that comes out garbled or with a hallucinated
tail is regenerated with another seed and the best take is kept. Lines are
cached in build/<story>/lines_<lang>/ so a rerun only redoes missing lines.

usage: python3 tts_real.py story_integral hi en
"""
import difflib
import json
import os
import re
import subprocess
import sys

import numpy as np
import soundfile as sf
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
REF = {  # narrator reference voices (synthetic male voices, no real person cloned)
    "hi": os.environ.get("REF_HI", "/tmp/claude-0/s/457407590653/scratchpad/cbt/ref_hi.wav"),
    "en": os.environ.get("REF_EN", "/tmp/claude-0/s/457407590653/scratchpad/cbt/ref_en.wav"),
}
OK_SCORE = {"hi": 0.62, "en": 0.82}
TRIES = 3

_m = None
_w = None


def model():
    global _m
    if _m is None:
        torch.set_num_threads(os.cpu_count() or 4)
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        _m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    return _m


def whisper():
    global _w
    if _w is None:
        from faster_whisper import WhisperModel
        _w = WhisperModel("small", device="cpu", compute_type="int8")
    return _w


def norm(s):
    s = s.lower()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def score(a, sr, text, lang):
    a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = whisper().transcribe(a16, language=lang, beam_size=3)
    heard = "".join(s.text for s in segs)
    return difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio(), heard


def trim(a, sr):
    env = np.convolve(np.abs(a), np.ones(int(0.02 * sr)) / int(0.02 * sr), "same")
    thr = max(0.01, env.max() * 0.04)
    idx = np.where(env > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(0.05 * sr))
    e = min(len(a), idx[-1] + int(0.12 * sr))
    a = a[s:e].copy()
    f = int(0.03 * sr)
    a[-f:] *= np.linspace(1, 0, f)
    return a


def emotion(ln):
    """slower (heavier) lines get more expressive delivery."""
    sp = ln.get("speed", 0.92)
    if sp <= 0.8:
        return 0.75, 0.3
    if sp <= 0.86:
        return 0.65, 0.35
    return 0.55, 0.4


def gen_line(ln, lang, path):
    m = model()
    text = ln[lang]
    ex, cfg = emotion(ln)
    best = None
    for k in range(TRIES):
        torch.manual_seed(1234 + 97 * k)
        w = m.generate(text, language_id=lang, audio_prompt_path=REF[lang], exaggeration=ex,
                       cfg_weight=cfg, temperature=0.75)
        a = trim(w.squeeze().cpu().numpy().astype(np.float32), m.sr)
        sc, heard = score(a, m.sr, text, lang)
        # penalise runaway length (hallucinated tails)
        cps = len(norm(text)) / max(0.3, len(a) / m.sr)
        if cps < 4.5:
            sc -= 0.2
        print(f"  [{ln['key']}] try{k} score={sc:.2f} {len(a)/m.sr:.1f}s | {heard.strip()[:70]}", flush=True)
        if best is None or sc > best[0]:
            best = (sc, a)
        if sc >= OK_SCORE[lang]:
            break
    sf.write(path, best[1], m.sr)
    return best[1], m.sr


def synth_story(story_name, lang, lead_in=0.9, tail=3.5):
    import importlib
    story = importlib.import_module(story_name)
    outdir = os.path.join(HERE, "build", story_name)
    ldir = os.path.join(outdir, f"lines_{lang}")
    os.makedirs(ldir, exist_ok=True)
    t = lead_in
    timeline, clips = [], []
    sr = None
    for i, ln in enumerate(story.LINES):
        p = os.path.join(ldir, f"{i:02d}_{ln['key']}.wav")
        if os.path.exists(p):
            a, sr = sf.read(p, dtype="float32")
        else:
            a, sr = gen_line(ln, lang, p)
        t += ln.get("gap", 0.35) * 0.9
        dur = len(a) / sr
        timeline.append(dict(key=ln["key"], start=round(t, 3), end=round(t + dur, 3), text=ln[lang]))
        clips.append((t, a))
        t += dur
    total = t + tail
    track = np.zeros(int(total * sr) + 1, np.float32)
    for st, a in clips:
        j = int(st * sr)
        track[j:j + len(a)] += a
    raw = os.path.join(outdir, f"voice_{lang}_raw.wav")
    sf.write(raw, track, sr)
    out = os.path.join(outdir, f"voice_{lang}.wav")
    # natural broadcast polish only: no pitch shifting, no echo
    af = ("aresample=48000,highpass=f=60,equalizer=f=140:t=q:w=1:g=1.5,"
          "equalizer=f=4200:t=q:w=1.5:g=1.0,acompressor=threshold=-22dB:ratio=2.2:attack=10:release=150:makeup=2")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", af, "-ac", "1", out], check=True)
    meta = dict(lang=lang, total=round(total, 3), lines=timeline, engine="chatterbox-multilingual")
    with open(os.path.join(outdir, f"timeline_{lang}.json"), "w") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    return meta


if __name__ == "__main__":
    for lang in sys.argv[2:] or ["hi", "en"]:
        m = synth_story(sys.argv[1], lang)
        print(sys.argv[1], lang, "total", m["total"], flush=True)
