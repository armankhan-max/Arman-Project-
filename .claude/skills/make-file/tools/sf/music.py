"""Original procedural score for the 'Special File' style: dark drones, slow minor pads,
a muted heartbeat pulse in tense sections and soft low hits on chapter cards. 100% generated here."""
import numpy as np, os, sys
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, os.path.dirname(__file__))
import timing as T

SR = 48000
N = int(T.TOTAL * SR) + SR
rng = np.random.default_rng(42)
t = np.arange(N) / SR

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

def reverb(x, secs=3.5, mix=0.35):
    n = int(secs * SR)
    ir = rng.normal(0, 1, n) * np.exp(-np.linspace(0, 7, n))
    ir = lp(ir, 5000)
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = fftconvolve(x, ir)[:len(x)]
    return x * (1 - mix) + wet * mix

# ---- section map: (start, end, name)
marks = [0.0] + [T.CH_START[s] for s in T.CHAPTERS] + [T.TOTAL]
names = ['intro'] + list(T.CHAPTERS)
SECS = list(zip(marks[:-1], marks[1:], names))
INTENS = {'intro': 0.8, 'c1': 0.75, 'c2': 0.6, 'c3': 0.7, 'c4': 0.95, 'c5': 0.85, 'outro': 0.6}
PULSE = {'intro': 1, 'c1': 1, 'c2': 0, 'c3': 0, 'c4': 1, 'c5': 1, 'outro': 0}
# chord progressions (MIDI roots, minor), changes every 8 s
PROG = {'intro': [50, 46, 43, 45], 'c1': [50, 48, 46, 45], 'c2': [43, 46, 50, 48], 'c3': [45, 41, 43, 40],
        'c4': [50, 46, 41, 45], 'c5': [43, 39, 46, 45], 'outro': [50, 46, 43, 50]}

def env_section(a, b, fade=1.6):
    e = np.zeros(N)
    i0, i1 = int(a * SR), min(N, int(b * SR))
    e[i0:i1] = 1
    f = int(fade * SR)
    if i0 > 0: e[i0:i0 + f] *= np.linspace(0, 1, min(f, i1 - i0))
    e[max(i0, i1 - f):i1] *= np.linspace(1, 0, i1 - max(i0, i1 - f))
    return e

drone = np.zeros(N); pad = np.zeros(N); pulse = np.zeros(N); tick = np.zeros(N)
# continuous low drone (D)
for f0, amp in [(midi(26), 0.5), (midi(38), 0.35), (midi(38) * 1.004, 0.25), (midi(45), 0.12)]:
    drone += amp * np.sin(2 * np.pi * f0 * t + rng.uniform(0, 6))
drone *= 0.6 + 0.4 * np.sin(2 * np.pi * t / 11.0) ** 2
noise_bed = lp(rng.normal(0, 1, N), 420) * 0.25
drone = drone + noise_bed

for a, b, nm in SECS:
    es = env_section(a, b)
    chords = PROG[nm]
    seg_t = np.arange(int(a * SR), min(N, int(b * SR)))
    tt = seg_t / SR - a
    x = np.zeros(len(seg_t))
    for k, root in enumerate(chords * 40):
        c0 = k * 8.0
        if c0 > b - a + 2: break
        m = (tt >= c0 - 1.5) & (tt < c0 + 9.5)
        if not m.any(): continue
        lt = tt[m] - c0
        e = np.clip((lt + 1.5) / 3.0, 0, 1) * np.clip((9.5 - lt) / 3.0, 0, 1)
        for n_, amp in [(root, 0.5), (root + 3, 0.35), (root + 7, 0.35), (root + 12, 0.2), (root - 12, 0.3)]:
            f = midi(n_)
            for det in (-0.004, 0.0, 0.0045):
                ph = 2 * np.pi * f * (1 + det) * lt + rng.uniform(0, 6)
                x[m] += amp * e * (np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph))
    pad[seg_t] += x * INTENS[nm]
    if PULSE[nm]:
        bpm = 64 if nm != 'c4' else 72
        beat = 60 / bpm
        for bt in np.arange(a + 0.5, b - 0.5, beat):
            for off, g in ((0.0, 1.0), (0.24, 0.55)):     # heartbeat double
                i0 = int((bt + off) * SR); L_ = int(0.35 * SR)
                if i0 + L_ >= N: continue
                lt = np.arange(L_) / SR
                f = 55 * np.exp(-lt * 9) + 38
                pulse[i0:i0 + L_] += g * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-lt * 11)
        if nm in ('c4', 'intro'):
            for bt in np.arange(a + 0.5, b - 0.5, beat / 2):
                i0 = int(bt * SR); L_ = int(0.05 * SR)
                if i0 + L_ >= N: continue
                tick[i0:i0 + L_] += rng.normal(0, 1, L_) * np.exp(-np.arange(L_) / SR * 90)
pad = lp(pad, 1400, 2)
pad = reverb(pad / (np.abs(pad).max() + 1e-9), 4.0, 0.45)
tick = bp(tick, 3000, 9000) * 0.15

# soft low hits + reverse swells at chapter cards and title
hits = np.zeros(N)
hit_times = [T.CH_START[s] for s in T.CHAPTERS] + [T.line_start(12) - 0.1]
for ht in hit_times:
    i0 = int(ht * SR); L_ = int(2.8 * SR)
    if i0 + L_ >= N: continue
    lt = np.arange(L_) / SR
    f = 70 * np.exp(-lt * 3) + 30
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-lt * 2.2)
    boom += lp(rng.normal(0, 1, L_), 900) * np.exp(-lt * 6) * 0.25
    hits[i0:i0 + L_] += boom
    # reverse swell into the hit
    Ls = int(1.4 * SR)
    if i0 - Ls > 0:
        sw = lp(rng.normal(0, 1, Ls), 2500) * np.linspace(0, 1, Ls) ** 3
        hits[i0 - Ls:i0] += sw * 0.35
hits = reverb(hits, 3.0, 0.3)

def norm(x): return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
mix = 0.55 * norm(lp(drone, 300)) + 0.8 * norm(pad) + 0.45 * norm(lp(pulse, 200)) + 0.12 * norm(tick + 1e-9) + 0.9 * norm(hits)
# stereo: small decorrelation
L_ch = mix + 0.08 * np.roll(norm(pad), 480)
R_ch = mix + 0.08 * np.roll(norm(pad), -480)
st = np.stack([L_ch, R_ch], 1)
fade = int(3 * SR); st[:int(1.0 * SR)] *= np.linspace(0, 1, int(1.0 * SR))[:, None]
st[-fade:] *= np.linspace(1, 0, fade)[:, None]
st /= np.abs(st).max() + 1e-9
st *= 0.9
import soundfile as sf
os.makedirs(f'{T.S}/build/audio', exist_ok=True)
sf.write(f'{T.S}/build/audio/score.wav', st[:int(T.TOTAL * SR)].astype(np.float32), SR, subtype='FLOAT')
print('score written', T.TOTAL)
