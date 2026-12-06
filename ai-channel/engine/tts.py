"""Generate the narration for an episode with Kokoro (open-source, Apache-2.0, runs offline on CPU).

Reads <episode>/script.py, renders one clip per line, joins them with the pauses written in the script,
and writes:
  <episode>/build/voice.wav        the full narration (24 kHz mono)
  <episode>/build/timeline.json    start/end of every line and scene (drives visuals + subtitles)

Usage: python engine/tts.py ep01_money_2050_ai_wrong [--voice am_michael] [--speed 0.96]
Model files (download once, ~350 MB) go in engine/models/ (git-ignored):
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
"""
import argparse
import importlib.util
import json
import os

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_PAUSE = 0.35
SCENE_GAP = 0.6
LEAD_IN = 0.6


def load_script(ep_dir):
    spec = importlib.util.spec_from_file_location("script", os.path.join(ep_dir, "script.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def split_pause(s):
    if "|p=" in s:
        a, b = s.rsplit("|p=", 1)
        return a, float(b)
    return s, None


def parse_line(line):
    if isinstance(line, tuple):
        disp, tts = line
    else:
        disp, tts = line, line
    disp, p1 = split_pause(disp)
    tts, p2 = split_pause(tts)
    pause = p2 if p2 is not None else (p1 if p1 is not None else DEFAULT_PAUSE)
    return disp.strip(), tts.strip(), pause


def trim(a, sr, thr=0.004):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(0.02 * sr))
    e = min(len(a), idx[-1] + int(0.06 * sr))
    return a[s:e]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--voice", default="am_michael")
    ap.add_argument("--speed", type=float, default=0.96)
    ap.add_argument("--models", default=os.path.join(HERE, "models"))
    args = ap.parse_args()

    from kokoro_onnx import Kokoro
    ep_dir = os.path.join(ROOT, args.episode) if not os.path.isabs(args.episode) else args.episode
    out_dir = os.path.join(ep_dir, "build")
    os.makedirs(out_dir, exist_ok=True)
    clip_dir = os.path.join(out_dir, "clips")
    os.makedirs(clip_dir, exist_ok=True)

    k = Kokoro(os.path.join(args.models, "kokoro-v1.0.onnx"), os.path.join(args.models, "voices-v1.0.bin"))
    script = load_script(ep_dir)
    lang = "en-gb" if args.voice.startswith("b") else "en-us"

    sr = 24000
    chunks = [np.zeros(int(LEAD_IN * sr), np.float32)]
    t = LEAD_IN
    scenes = []
    n = 0
    for sc in script.SCENES:
        scene = dict(id=sc["id"], hud=list(sc.get("hud", ("", ""))), start=t, lines=[])
        for li, line in enumerate(sc["lines"]):
            disp, tts, pause = parse_line(line)
            cache = os.path.join(clip_dir, f"{sc['id']}_{li:02d}.wav")
            key = f"{args.voice}|{args.speed}|{tts}"
            meta = cache + ".txt"
            if os.path.exists(cache) and os.path.exists(meta) and open(meta).read() == key:
                a, sr = sf.read(cache, dtype="float32")
            else:
                a, sr = k.create(tts, voice=args.voice, speed=args.speed, lang=lang)
                a = trim(a.astype(np.float32), sr)
                sf.write(cache, a, sr)
                open(meta, "w").write(key)
            dur = len(a) / sr
            scene["lines"].append(dict(text=disp, start=round(t, 3), end=round(t + dur, 3)))
            chunks.append(a)
            t += dur
            if li == len(sc["lines"]) - 1:
                pause += SCENE_GAP
            chunks.append(np.zeros(int(pause * sr), np.float32))
            t += pause
            n += 1
        scene["end"] = round(t, 3)
        scenes.append(scene)
        print(f"{sc['id']:16s} {scene['start']:7.2f} -> {scene['end']:7.2f}")
    voice = np.concatenate(chunks)
    voice = voice / max(1e-6, np.abs(voice).max()) * 0.89
    sf.write(os.path.join(out_dir, "voice.wav"), voice, sr)
    json.dump(dict(duration=round(t, 3), scenes=scenes, title=script.TITLE),
              open(os.path.join(out_dir, "timeline.json"), "w"), indent=1)
    print(f"{n} lines, {t:.1f} s total")


if __name__ == "__main__":
    main()
