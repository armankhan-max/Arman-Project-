# Seamless SFX loop: book "thock" + rising Shepard marimba pluck on every impact.
import numpy as np, wave, sys
SR = 48000
LOOP = 7.2
STEP = 0.2
N = int(SR * LOOP)
OFF = 0.91 * STEP          # impact phase inside each step (matches scene.py fall timing)
rng = np.random.default_rng(7)
out = np.zeros((2, N))

def add(sig, t0, pan=0.0):
    i0 = int(round(t0 * SR)) % N
    idx = (np.arange(len(sig)) + i0) % N   # circular -> seamless loop
    gl, gr = np.sqrt(0.5 * (1 - pan)), np.sqrt(0.5 * (1 + pan))
    np.add.at(out[0], idx, sig * gl); np.add.at(out[1], idx, sig * gr)

def bandnoise(n, lo, hi):
    x = rng.standard_normal(n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, n)

hits = int(round(LOOP / STEP))
for j in range(hits):
    t0 = j * STEP + OFF
    # thock: filtered noise click + low body
    n = int(0.12 * SR); tt = np.arange(n) / SR
    click = bandnoise(n, 900, 4200) * np.exp(-tt / 0.012)
    click /= np.abs(click).max() + 1e-9
    body = np.sin(2 * np.pi * (140 + 60 * np.exp(-tt / 0.01)) * tt) * np.exp(-tt / 0.045)
    thock = 0.35 * click + 0.55 * body
    add(thock * (0.9 + 0.2 * rng.random()), t0, pan=rng.uniform(-0.25, 0.25))
    # Shepard pluck: one octave rise per loop
    n = int(1.2 * SR); tt = np.arange(n) / SR
    pos = j / hits
    tone = np.zeros(n)
    for oc in range(-1, 6):
        f = 110.0 * 2 ** (oc + pos)
        lg = (np.log2(f) - np.log2(700)) / 1.4
        w = np.exp(-0.5 * lg * lg)
        if w < 1e-3: continue
        env = np.exp(-tt / 0.32) * (1 - np.exp(-tt / 0.002))
        part = np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 3.98 * f * tt) * np.exp(-tt / 0.06)
        tone += w * part * env
    add(0.22 * tone, t0, pan=0.15 * np.sin(2 * np.pi * pos))

# small room reverb (circular convolution keeps the loop seamless)
ir_n = int(0.9 * SR); ti = np.arange(ir_n) / SR
for c in range(2):
    ir = rng.standard_normal(ir_n) * np.exp(-ti / 0.22); ir[0] = 0
    ir *= 0.18 / np.sqrt((ir ** 2).sum())
    wet = np.fft.irfft(np.fft.rfft(out[c]) * np.fft.rfft(np.pad(ir, (0, N - ir_n))), N)
    out[c] = out[c] + wet

out *= 0.85 / np.abs(out).max()
pcm = (np.clip(out.T, -1, 1) * 32767).astype('<i2')
with wave.open(sys.argv[1] if len(sys.argv) > 1 else "sfx.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
