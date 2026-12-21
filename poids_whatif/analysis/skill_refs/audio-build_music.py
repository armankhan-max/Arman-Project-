# build_music.py - original synthesized score bed (Bb minor / Gb major), following the reference's
# structure and tempi (analysis: cinematic hits 0-17.4, ~172 bpm build 17.4-25.6, 180 bpm driving
# pulse 26.3-40.2, sparse ~68 bpm pads 41-53.5, slow warm ~65 bpm sunset 53.5-70.2; dropouts at
# 17.22-17.33 and 25.63-26.28). Own chords/motif, no melody copied.
# run: .venv\Scripts\python.exe build_music.py
import numpy as np, soundfile as sf
from scipy import signal
import sfxlib as L
from sfxlib import SR

DUR = 70.2
N = int(round(DUR * SR))
out = np.zeros((N, 2))
rng = np.random.default_rng(11)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def put(x, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N:
        return
    x = x[: N - i] * g
    th = (pan + 1) * np.pi / 4
    if x.ndim == 1:
        out[i:i + len(x), 0] += x * np.cos(th) * 1.414
        out[i:i + len(x), 1] += x * np.sin(th) * 1.414
    else:
        out[i:i + len(x)] += x


def pad(notes, d, cutoff=1800, att=0.8, rel=1.2, bright=0.0):
    t = L.tt(d)
    y = np.zeros((len(t), 2))
    for m in notes:
        for v in range(4):
            det = 1 + (v - 1.5) * 0.004
            s = signal.sawtooth(2 * np.pi * hz(m) * det * t + rng.uniform(0, 6))
            y[:, v % 2] += s
    lfo = cutoff * (1 + 0.25 * np.sin(2 * np.pi * 0.2 * t))
    y = L.lp(y, cutoff, 2) * 0.7 + L.lp(y, cutoff * (2 + bright), 1) * 0.15
    e = L.env(len(t), att, rel, 1.5)
    return y * e[:, None] / (len(notes) * 4)


def bass(m, d, cutoff=400):
    t = L.tt(d)
    s = np.sin(2 * np.pi * hz(m) * t) + 0.35 * L.lp(signal.sawtooth(2 * np.pi * hz(m) * t), cutoff)
    return s * L.env(len(t), 0.005, min(0.08, d * 0.4), 1.5) * 0.5


def kick(d=0.35, f0=50, g=1.0):
    t = L.tt(d)
    f = f0 * (1 + 3 * np.exp(-t * 40))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * g


def hat(d=0.05):
    return L.hp(L.noise(d), 7000) * L.edecay(d, 70) * 0.25


def pluck(m, d=0.6, cutoff=3000):
    t = L.tt(d)
    s = signal.sawtooth(2 * np.pi * hz(m) * t) * 0.6 + np.sin(2 * np.pi * hz(m) * 2 * t) * 0.3
    return L.lp(s, cutoff) * np.exp(-t * 6) * L.env(len(t), 0.003, 0.05)


def taiko(d=1.2, g=1.0):
    t = L.tt(d)
    f = 70 * (1 + 0.6 * np.exp(-t * 25))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5)
    s += L.bp(L.noise(d), 150, 900) * np.exp(-t * 18) * 0.5
    return s * g


def boom(d=2.0, g=1.0):
    return L.impact(d, 36, 0.15, 0.3) * g


Bb1, Bb2 = 34, 46
CH = {"Bbm": [58, 61, 65], "Gb": [54, 58, 61], "Db": [53, 56, 61], "Ab": [56, 60, 63], "Ebm": [51, 54, 58],
      "Fsus": [53, 58, 60]}
ROOT = {"Bbm": 34, "Gb": 30, "Db": 37, "Ab": 32, "Ebm": 39, "Fsus": 29}

# ---- S1 0-17.43 cinematic: drone, hits on cuts, quarter pulse at 90 bpm from 9.6
put(pad([Bb2, Bb2 + 7, Bb2 + 12], 9.6, 700, 1.5, 1.0), 0.0, 0.8)
dr = np.sin(2 * np.pi * hz(Bb1) * L.tt(17.3)) * L.env(int(17.3 * SR), 1.0, 0.1) * 0.25
put(dr, 0.0, 1.0)
for at, g in ((0.0, 0.9), (2.43, 0.6), (4.77, 0.5), (5.86, 1.0), (9.84, 0.8), (12.30, 0.7)):
    put(taiko(1.4, g), at, 0.8)
put(boom(2.2), 5.86, 0.6)
beat = 60 / 90
t = 9.6
chords1 = ["Bbm", "Gb", "Db", "Fsus"]
for k, c in enumerate(chords1 * 2):
    at = 9.6 + k * beat * 2
    if at >= 17.2:
        break
    put(pad(CH[c], min(beat * 2 + 0.6, 17.22 - at), 1200, 0.3, 0.4), at, 0.55)
while t < 17.2:
    put(kick(0.3, 48, 0.6), t, 0.8)
    put(bass(ROOT[chords1[int((t - 9.6) / (beat * 2)) % 4]], beat * 0.9), t, 0.55)
    t += beat
put(L.riser(1.6, 200, 5000), 15.62, 0.12)

# ---- S2 17.43-25.63 build at ~172 bpm (8th pulse 0.348 s), rising arpeggio motif (original)
put(boom(2.0), 17.35, 0.9)
p = 0.348
motif = [0, 3, 7, 10, 12, 10, 7, 3]   # Bb minor arpeggio cell
chords2 = ["Bbm", "Bbm", "Gb", "Gb", "Db", "Db", "Ab", "Fsus"]
k = 0
t = 17.43
while t < 25.55:
    c = chords2[(k // 8) % len(chords2)]
    put(pluck(ROOT[c] + 36 + motif[k % 8] - (ROOT[c] - 34), 0.4, 2500 + 150 * k / 3), t, 0.16 + 0.10 * (t - 17.4) / 8, 0.3 * np.sin(k))
    if k % 2 == 0:
        put(bass(ROOT[c] + 12, p * 1.6), t, 0.4)
    if k % 4 == 0:
        put(kick(0.3, 50, 0.7), t, 0.7)
    put(hat(), t + p / 2, 0.25 * (t - 17.4) / 8)
    t += p
    k += 1
put(pad(CH["Bbm"] + [70], 8.2, 1500, 1.5, 0.3), 17.43, 0.35)
put(L.riser(2.0, 300, 8000), 23.6, 0.18)

# ---- S3 26.29-40.2 driving 180 bpm pulse (0.333 s): kick every pulse, bass ostinato, chords every 8
p = 1 / 3
chords3 = ["Bbm", "Gb", "Db", "Ab"]
t = 26.29
k = 0
while t < 40.15:
    c = chords3[(k // 8) % 4]
    if k % 8 == 0:
        put(pad(CH[c] + [CH[c][0] + 12], 8 * p + 0.3, 1600, 0.15, 0.3), t, 0.45)
    put(kick(0.25, 52, 0.8 if k % 2 == 0 else 0.55), t, 0.75)
    put(bass(ROOT[c] + (12 if k % 4 == 2 else 0), p * 0.8, 600), t, 0.45)
    put(hat(0.04), t + p / 2, 0.35, 0.3)
    if k % 4 == 2:
        put(L.bp(L.noise(0.18), 900, 5000) * L.edecay(0.18, 25) * 0.4, t, 0.5)   # snare-ish clap
    if k % 16 >= 12:
        put(pluck(CH[c][k % 3] + 12, 0.3, 3500), t, 0.12, -0.3)
    t += p
    k += 1
put(L.riser(1.5, 300, 7000), 38.7, 0.15)
put(boom(2.0), 40.19, 0.6)

# ---- S4 40.2-53.47 sparse emotional pads (~68 bpm), Gb major colour, soft low hits
chords4 = [("Gb", 40.3), ("Db", 43.0), ("Ebm", 45.9), ("Bbm", 48.8), ("Gb", 50.6)]
for i, (c, at) in enumerate(chords4):
    end = chords4[i + 1][1] if i + 1 < len(chords4) else 53.6
    put(pad(CH[c] + [CH[c][1] + 12], end - at + 0.8, 1100, 1.2, 1.0), at, 0.55)
    put(np.sin(2 * np.pi * hz(ROOT[c] + 12) * L.tt(end - at)) * L.env(int((end - at) * SR), 0.5, 0.8) * 0.25, at, 0.6)
for at in (41.06, 42.90, 44.22, 45.92, 46.39, 49.2, 50.2):
    put(kick(0.6, 42, 0.9), at, 0.55)
q = 0.88
t = 41.0
k = 0
while t < 53.2:   # sparse piano-ish notes, own line
    c = [c for c, a in chords4 if a <= t][-1]
    put(pluck(CH[c][[0, 2, 1, 2][k % 4]] + 12, 1.2, 2200), t, 0.10, 0.25)
    t += q * (2 if k % 3 == 2 else 1)
    k += 1
put(L.riser(1.4, 200, 6000), 51.4, 0.14)
put(boom(1.8), 52.70, 0.7)

# ---- S5 53.47-70.2 sunset: warm slow pads (~65 bpm), tension pulse, final swell
chords5 = [("Bbm", 53.47), ("Gb", 57.2), ("Ebm", 61.0), ("Fsus", 63.8), ("Bbm", 65.43), ("Gb", 67.4), ("Db", 68.9)]
for i, (c, at) in enumerate(chords5):
    end = chords5[i + 1][1] if i + 1 < len(chords5) else DUR
    put(pad(CH[c], end - at + 0.8, 1300, 1.0, 0.9), at, 0.5)
    put(np.sin(2 * np.pi * hz(ROOT[c]) * L.tt(end - at)) * L.env(int((end - at) * SR), 0.4, 0.6) * 0.3, at, 0.6)
q = 60 / 65
t = 53.47
while t < 69.5:
    put(kick(0.5, 45, 0.6), t, 0.45)
    put(hat(0.08), t + q / 2, 0.12)
    t += q
for at in (59.0, 61.3):
    put(taiko(1.2, 0.6), at, 0.6)
sw = L.riser(1.4, 150, 5000)
put(sw, 68.4, 0.18)
put(boom(1.8), 69.80, 0.9)
put(pad(CH["Bbm"] + [70, 73], 0.6, 2500, 0.01, 0.5), 69.80, 0.5)

# ---- dropouts like the reference
for t0, t1 in ((17.22, 17.35), (25.63, 26.28)):
    i0, i1 = int(t0 * SR), int(t1 * SR)
    r = int(0.02 * SR)
    out[i0 - r:i0] *= np.linspace(1, 0, r)[:, None]
    out[i0:i1] = 0
out = L.Bus(DUR)  if False else out
# light reverb
ir = L.make_ir(1.8, 0.03)
wet = np.stack([signal.fftconvolve(out[:, c], ir[:, c])[:N] for c in range(2)], 1)
mix = out + wet * 0.25
mix[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
mix = L.limiter(mix, 0.7, 1.1)
sf.write("music.wav", mix.astype(np.float32), SR, subtype="PCM_24")
print("music.wav", mix.shape[0] / SR)
