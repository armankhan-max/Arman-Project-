#!/usr/bin/env python3
"""Free local voiceover (Kokoro-82M ONNX, CPU) when the user wants Claude to make the voice.

    pip install kokoro-onnx soundfile
    python3 tools/tts_kokoro.py script.txt out.wav [voice] [speed]

script.txt: one paragraph per line. Default voice jf_gongitsune = Japanese woman speaking
English (calm, low ~220 Hz, sounds older) - approved for the "Midori" car-wash video.
Other voices: jf_alpha, jf_nezumi, jf_tebukuro (higher), af_heart/af_bella (American).
Model + voices download from huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX into ./_kokoro.
Japanese words are respelled so the English phonemiser says them naturally.
"""
import os, re, subprocess, sys
import numpy as np, soundfile as sf

script, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "jf_gongitsune"
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 0.95
GAP, PGAP = 0.12, 0.3        # short pauses (user: no long silences)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_kokoro"); os.makedirs(D, exist_ok=True)
B = "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main"
if not os.path.exists(f"{D}/model.onnx"):
    subprocess.run(["curl", "-sL", "-o", f"{D}/model.onnx", f"{B}/onnx/model.onnx"], check=True)
vb = f"{D}/{voice}.bin"
if not os.path.exists(vb):
    subprocess.run(["curl", "-sL", "-o", vb, f"{B}/voices/{voice}.bin"], check=True)
np.savez(f"{D}/voices.npz", **{voice: np.fromfile(vb, dtype=np.float32).reshape(-1, 1, 256)})

from kokoro_onnx import Kokoro
k = Kokoro(f"{D}/model.onnx", f"{D}/voices.npz")
FIX = {"mottainai": "moh-tie-nigh", "kirei": "kee-ray", "Ganbatte": "Gahn-bah-teh", "Midori": "Mee-doh-ree"}
parts = []
for para in [p.strip() for p in open(script).read().split("\n") if p.strip()]:
    for a, b in FIX.items():
        para = para.replace(a, b)
    for s in re.split(r"(?<=[.!?])\s+", para):
        a, sr = k.create(s, voice=voice, speed=speed, lang="en-us")
        # trim TTS lead/tail silence so sentences flow without dead air
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz):
            a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        parts += [a, np.zeros(int(GAP * sr), np.float32)]
    parts.append(np.zeros(int(PGAP * sr), np.float32))
sf.write(out, np.concatenate(parts), sr)
print("duration", sum(len(p) for p in parts) / sr)
