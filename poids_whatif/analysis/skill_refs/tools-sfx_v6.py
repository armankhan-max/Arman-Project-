# sfx_v6.py - synthesized sound effects for shot_v6 (no voice). Timed to the edit (seconds).
# run: lemo venv python sfx_v6.py out.wav
import sys, numpy as np
from scipy import signal
import soundfile as sf

SR = 48000
DUR = 14.80
rng = np.random.default_rng(3)
out = np.zeros((int(SR * DUR), 2), np.float32)

def t_(d):
    return np.arange(int(SR * d)) / SR

def env(n, a, r, shape=3.0):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e

def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), hi / (SR / 2)], "band")
    return signal.lfilter(b, a, x)

def lp(x, hi, order=2):
    b, a = signal.butter(order, hi / (SR / 2), "low")
    return signal.lfilter(b, a, x)

def put(x, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= len(out):
        return
    x = x[: len(out) - i] * gain
    out[i:i + len(x), 0] += x * (1 - max(0, pan))
    out[i:i + len(x), 1] += x * (1 + min(0, pan))

def whoosh(d=0.45, lo=300, hi=3000, rise=0.5):
    n = int(SR * d)
    x = rng.standard_normal(n)
    # sweep a band-pass up then down
    y = np.zeros(n)
    seg = 32
    for k in range(seg):
        a, b = k * n // seg, (k + 1) * n // seg
        ph = k / (seg - 1)
        c = lo + (hi - lo) * np.sin(np.pi * min(1, ph / rise if ph < rise else 1 - (ph - rise) / (1 - rise) * 0.7)) ** 1.2
        y[a:b] = bp(x[a:b], max(80, c * 0.6), min(20000, c * 1.4))
    return y * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5 * 1.6

def clank(f0=520, d=0.9):
    t = t_(d)
    partials = [(1.0, 1.0), (2.76, 0.55), (5.40, 0.35), (8.93, 0.2)]
    y = sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t * (6 + 3 * m)) for m, a in partials)
    hit = bp(rng.standard_normal(len(t)), 1500, 7000) * np.exp(-t * 60)
    return (y * 0.6 + hit * 0.8)

def creak(d=0.35):
    t = t_(d)
    pulses = np.zeros(len(t))
    k = 0.0
    while k < d:
        i = int(k * SR)
        pulses[i:i + 40] += np.hanning(40)[: len(pulses[i:i + 40])]
        k += 0.004 + 0.006 * rng.random()
    return bp(pulses, 400, 2500) * env(len(t), 0.03, 0.12) * 2.5

def boom(d=1.4, f0=55):
    t = t_(d)
    f = f0 * (1 + 1.5 * np.exp(-t * 18))
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
    crack = bp(rng.standard_normal(len(t)), 800, 6000) * np.exp(-t * 25)
    return sub * 1.1 + crack * 0.6

def shing(d=0.9, f0=2200):
    t = t_(d)
    y = sum(np.sin(2 * np.pi * f0 * m * t + m) * np.exp(-t * (4 + m)) / m for m in (1, 1.5, 2.01, 3.03))
    air = bp(rng.standard_normal(len(t)), 5000, 12000) * np.exp(-t * 9) * 0.5
    return (y * 0.35 + air) * env(len(t), 0.005, 0.4)

def riser(d=0.6):
    t = t_(d)
    x = rng.standard_normal(len(t))
    y = np.zeros(len(t)); seg = 24
    for k in range(seg):
        a, b = k * len(t) // seg, (k + 1) * len(t) // seg
        c = 300 + 5000 * (k / seg) ** 2
        y[a:b] = bp(x[a:b], c * 0.7, min(20000, c * 1.3))
    return y * (t / d) ** 2 * 1.4

# ---- crowd ambience bed (murmur + occasional cheers), whole video, lower under the title
n = len(out)
mur = bp(rng.standard_normal(n), 250, 2600, 2) * 0.10
mur *= 0.85 + 0.15 * np.sin(2 * np.pi * np.arange(n) / SR * 0.37)
for k in range(2):
    mur2 = bp(rng.standard_normal(n), 400 + 300 * k, 1800 + 600 * k) * 0.05
    out[:, k] += mur + mur2
def cheer(d=1.6):
    t = t_(d)
    return bp(rng.standard_normal(len(t)), 500, 3500) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2 * 0.5
for at in (0.4, 4.2, 10.0, 10.6):
    put(cheer(1.8), at, 0.6 if at != 10.0 else 1.0, rng.uniform(-0.4, 0.4))
fade = np.ones(n); i0 = int(12.6 * SR); fade[i0:] = np.linspace(1, 0.45, n - i0)
out *= fade[:, None]

# ---- shot events
put(whoosh(1.3, 200, 1800, 0.6), 0.0, 0.5)                    # S1 crane down
for at, g in ((0.54, 0.12), (1.71, 0.12), (2.875, 0.12)):     # distant bar clanks (S1)
    put(clank(480), at, g, -0.4)
put(whoosh(0.35, 500, 4000), 2.92, 0.7)                       # cut -> S2
put(whoosh(0.25, 800, 3500), 3.30, 0.35, 0.3)                 # Pip head turn
for at in (3.46, 4.46, 5.46):                                 # Brick curls the bar (S2)
    put(clank(520), at, 0.35, -0.5)
put(creak(0.4), 4.70, 0.6, 0.3)                               # fists clench
put(whoosh(0.35, 500, 4000), 5.92, 0.7)                       # cut -> S3
put(lp(rng.standard_normal(int(SR * 2.0)), 120) * np.sin(np.pi * np.linspace(0, 1, int(SR * 2.0))) * 0.9, 6.0, 0.5)  # tension rumble
put(whoosh(0.3, 600, 4500), 7.92, 0.6)                        # cut -> S4
put(creak(0.45), 8.42, 0.9, 0.2)                              # grip on the cuff
put(clank(900, 0.6), 8.67, 0.45, 0.2)                         # metal clink
put(whoosh(0.3, 600, 4500), 9.42, 0.6)                        # cut -> S5
put(whoosh(0.22, 900, 5000), 9.75, 0.5)                       # wind-up
put(boom(1.4), 9.917, 0.9)                                    # FLEX impact
put(shing(1.0, 1800), 9.917, 0.35)
put(riser(0.5), 11.0, 0.5)                                    # into the flash
put(shing(0.9, 2600), 11.5, 0.6)                              # white flash
put(boom(0.9, 40) * 0.6, 11.583, 0.5)                         # eye close-up hit
put(shing(0.9, 3000), 12.583, 0.55)                           # white flash
put(whoosh(0.4, 400, 3000), 12.62, 0.7)
put(boom(1.6, 48), 12.70, 1.0)                                # title slam
put(clank(300, 1.2), 12.70, 0.25)

# ---- master: gentle limiter + normalize to -1 dBFS peak
peak = np.max(np.abs(out)) or 1.0
out = np.tanh(out / peak * 1.4) / np.tanh(1.4) * 0.89
sf.write(sys.argv[1] if len(sys.argv) > 1 else "sfx_v6.wav", out, SR, subtype="PCM_16")
print("SFX written", out.shape[0] / SR, "s")
