"""Synthesize the narration line by line with Kokoro (local, free) and build the timeline.

Output:
  build/voice.wav       24 kHz mono voiceover
  build/timeline.json   scene/line/word timings (absolute seconds)
"""
import json
import os
import re
import sys
import warnings

import numpy as np
import soundfile as sf

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from script import SCENES  # noqa: E402

SR = 24000
VOICE = os.environ.get("VOICE", "af_heart")
SPEED = float(os.environ.get("SPEED", "1.07"))
LEAD = 0.6
GAP_LINE = 0.34
GAP_SCENE = 0.7
GAP_CHAPTER = 1.25
TAIL = 4.5
# extra dramatic pauses after specific lines: (scene_id, line_index) -> seconds
EXTRA = {
    ("budapest", 0): 0.5, ("budapest", 1): 0.15, ("budapest", 4): 0.8,
    ("still", 1): 0.55, ("promise", 2): 0.5, ("halflife", 4): 0.35, ("rules", 2): 0.7,
    ("china", 0): 1.0, ("greece", 0): 1.0, ("germany", 0): 1.0, ("yugo", 0): 1.0, ("zim", 0): 1.0,
    ("hungary", 0): 1.2,
    ("china", 5): 0.3, ("greece", 5): 0.3, ("germany", 5): 0.4, ("feedback", 3): 0.5, ("loop", 5): 0.4,
    ("zim", 5): 0.6, ("hungary", 4): 0.5, ("zeros", 1): 0.6, ("zeros", 3): 0.8,
    ("catch", 4): 0.4, ("twist", 1): 0.4, ("twist", 4): 0.6, ("ending", 3): 0.7,
}


def plain(text):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)


def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a, 0
    s = max(0, idx[0] - int(0.03 * SR))
    e = min(len(a), idx[-1] + int(0.08 * SR))
    return a[s:e], s / SR


def main():
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a")
    os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
    chunks = [np.zeros(int(LEAD * SR), np.float32)]
    t = LEAD
    timeline = []
    for si, (sid, chapter, lines) in enumerate(SCENES):
        if si > 0:
            g = GAP_CHAPTER if chapter else GAP_SCENE
            chunks.append(np.zeros(int(g * SR), np.float32))
            t += int(g * SR) / SR
        scene = {"id": sid, "chapter": chapter, "lines": []}
        for li, (narr, cap) in enumerate(lines):
            if li > 0:
                chunks.append(np.zeros(int(GAP_LINE * SR), np.float32))
                t += int(GAP_LINE * SR) / SR
            audio, words, off = [], [], 0.0
            for r in pipe(narr, voice=VOICE, speed=SPEED):
                a = r.audio.numpy().astype(np.float32)
                for tk in (r.tokens or []):
                    if tk.start_ts is None or not re.search(r"\w", tk.text):
                        continue
                    words.append({"w": tk.text, "s": off + tk.start_ts, "e": off + (tk.end_ts or tk.start_ts)})
                audio.append(a)
                off += len(a) / SR
            a = np.concatenate(audio)
            a, cut = trim(a)
            for w in words:
                w["s"] = round(t + max(0.0, w["s"] - cut), 3)
                w["e"] = round(t + max(0.0, w["e"] - cut), 3)
            d = len(a) / SR
            scene["lines"].append({"start": round(t, 3), "end": round(t + d, 3), "text": plain(narr), "cap": cap,
                                   "words": words})
            chunks.append(a)
            t += d
            ex = EXTRA.get((sid, li), 0.0)
            if ex:
                chunks.append(np.zeros(int(ex * SR), np.float32))
                t += int(ex * SR) / SR
            print(f"{sid}[{li}] {d:5.2f}s  t={t:7.2f}", flush=True)
        timeline.append(scene)
    chunks.append(np.zeros(int(TAIL * SR), np.float32))
    voice = np.concatenate(chunks)
    voice = voice / max(1e-6, np.abs(voice).max()) * 0.89
    sf.write(os.path.join(HERE, "build", "voice.wav"), voice, SR)
    total = len(voice) / SR
    # scene windows: each scene starts a little before its first line
    for i, sc in enumerate(timeline):
        first = sc["lines"][0]["start"]
        prev_end = timeline[i - 1]["lines"][-1]["end"] if i else 0.0
        sc["start"] = 0.0 if i == 0 else round(prev_end + (first - prev_end) * 0.45, 3)
    for i, sc in enumerate(timeline):
        sc["end"] = timeline[i + 1]["start"] if i + 1 < len(timeline) else round(total, 3)
    with open(os.path.join(HERE, "build", "timeline.json"), "w") as fh:
        json.dump({"duration": round(total, 3), "scenes": timeline}, fh, indent=1)
    print("total", total)


if __name__ == "__main__":
    main()
