"""Generate the narration with Kokoro (local, offline) using a custom blended British voice.

The voice is a blend of two British male voices (george 60% + fable 40%), so it is not a stock voice
any other channel uses. A light "studio" chain (warmth EQ, gentle compression, a touch of room)
makes it sit like a recorded narrator rather than raw TTS.

Usage: python tts.py --model DIR --out build/   -> build/voice.wav + build/timeline.json
"""
import argparse, json, os, sys, glob
import numpy as np
import soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from script import L  # noqa: E402

SR_OUT = 48000
BLEND = {"bm_george": 0.6, "bm_fable": 0.4}


def studio(x, sr):
    # warmth: gentle low-shelf-ish boost around 140 Hz, tame harshness ~6.5 kHz, remove rumble
    b, a = signal.butter(2, 70 / (sr / 2), "high"); x = signal.lfilter(b, a, x)
    b, a = signal.butter(2, [100 / (sr / 2), 220 / (sr / 2)], "band"); x = x + 0.18 * signal.lfilter(b, a, x)
    b, a = signal.butter(2, [5500 / (sr / 2), 8000 / (sr / 2)], "band"); x = x - 0.15 * signal.lfilter(b, a, x)
    # soft compression
    env = np.sqrt(signal.lfilter([0.002], [1, -0.998], x * x) + 1e-9)
    thr = np.percentile(env, 90) * 0.7
    gain = np.where(env > thr, (thr / env) ** 0.35, 1.0)
    x = x * gain
    # small room: short synthetic impulse response, mostly dry
    n = int(0.35 * sr)
    rng = np.random.default_rng(7)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.06 * sr))
    b, a = signal.butter(2, 3500 / (sr / 2)); ir = signal.lfilter(b, a, ir)
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = signal.fftconvolve(x, ir)[: len(x)]
    return x + 0.07 * wet


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    from kokoro_onnx import Kokoro
    vs = {os.path.basename(f)[:-4]: np.fromfile(f, dtype=np.float32).reshape(510, 1, 256)
          for f in glob.glob(os.path.join(a.model, "voices", "*.bin"))}
    np.savez(os.path.join(a.model, "voices.npz"), **vs)
    k = Kokoro(os.path.join(a.model, "model.onnx"), os.path.join(a.model, "voices.npz"))
    style = sum(w * vs[n] for n, w in BLEND.items()).astype(np.float32)
    rng = np.random.default_rng(11)
    lead = 0.7
    pieces = [np.zeros(int(lead * SR_OUT))]
    t = lead
    tl = []
    for i, (lid, cap, say, pause) in enumerate(L):
        text = say or cap
        speed = 0.87 + rng.uniform(-0.012, 0.012)
        audio, sr = k.create(text, voice=style, speed=speed, lang="en-gb", sentence_pause=0.38, clause_pause=0.14)
        audio = signal.resample_poly(audio, SR_OUT, sr).astype(np.float64)
        # trim residual silence
        thr = 0.01 * np.max(np.abs(audio))
        nz = np.nonzero(np.abs(audio) > thr)[0]
        audio = audio[max(0, nz[0] - 480): nz[-1] + 2400]
        d = len(audio) / SR_OUT
        tl.append({"id": lid, "start": round(t, 3), "end": round(t + d, 3), "cap": cap})
        pieces.append(audio)
        gap = pause + rng.uniform(-0.05, 0.08)
        pieces.append(np.zeros(int(gap * SR_OUT)))
        t += d + gap
        print(f"{lid:5s} {t:7.2f}s", flush=True)
    pieces.append(np.zeros(int(2.5 * SR_OUT)))
    x = np.concatenate(pieces)
    x = studio(x, SR_OUT)
    x = x / np.max(np.abs(x)) * 0.89
    sf.write(os.path.join(a.out, "voice.wav"), x.astype(np.float32), SR_OUT, subtype="PCM_24")
    json.dump({"duration": round(len(x) / SR_OUT, 3), "lines": tl}, open(os.path.join(a.out, "timeline.json"), "w"), indent=1)
    print("total", len(x) / SR_OUT)


if __name__ == "__main__":
    main()
