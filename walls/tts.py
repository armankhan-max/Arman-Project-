"""Synthesize the narration sentence by sentence with Kokoro (local, offline) and write a timeline."""
import json, os, sys, re
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import BEATS, CAPTIONS
from kokoro_onnx import Kokoro

TTS = sys.argv[1]   # dir with model.onnx + voices.npz
OUT = sys.argv[2]
VOICE, SPEED, SR = "bm_george", 0.92, 24000
k = Kokoro(os.path.join(TTS, "model.onnx"), os.path.join(TTS, "voices.npz"))

def trim(x, thr=0.004):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0: return x
    a, b = max(0, idx[0] - 240), min(len(x), idx[-1] + 1200)
    return x[a:b]

chunks, t, timeline = [], 0.0, []
lead = 0.6
chunks.append(np.zeros(int(lead * SR), np.float32)); t = lead
for si, (scene, sents) in enumerate(BEATS):
    sc = {"scene": scene, "start": t, "sents": []}
    for s in sents:
        para = s.strip().endswith("||")
        spoken = s.replace("||", "").strip()
        cap = CAPTIONS.get(s, CAPTIONS.get(spoken, spoken))
        audio, sr = k.create(spoken, voice=VOICE, speed=SPEED, lang="en-gb")
        audio = trim(np.asarray(audio, np.float32))
        st = t
        chunks.append(audio); t += len(audio) / SR
        sc["sents"].append({"text": cap, "start": st, "end": t})
        gap = 0.85 if para else 0.34
        chunks.append(np.zeros(int(gap * SR), np.float32)); t += gap
        print(f"{st:7.1f} {scene:18s} {spoken[:60]}", flush=True)
    sc["end"] = t
    timeline.append(sc)
chunks.append(np.zeros(int(2.5 * SR), np.float32)); t += 2.5
voice = np.concatenate(chunks)
voice = voice / max(1e-6, np.abs(voice).max()) * 0.89
sf.write(os.path.join(OUT, "voice.wav"), voice, SR)
json.dump({"duration": t, "scenes": timeline}, open(os.path.join(OUT, "timeline.json"), "w"), indent=1)
print("TOTAL", t)
