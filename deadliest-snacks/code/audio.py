import sys, os, json, math, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
S = os.environ.get('SCR', '/tmp/claude-0/s/564541579254/scratchpad')
sys.path.insert(0, S + '/code')
import build, render2, render3
import render as R
SR = 48000
P, T = build.plan()
N = int((T + 1) * SR)
rng = np.random.default_rng(1)
voice = np.zeros(N, np.float32); music = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32)

def add(buf, sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N and j > i: buf[i:j] += sig[:j - i] * g

def env(n, a, r):
    e = np.ones(n, np.float32); na = int(a * SR); nr = int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x).astype(np.float32)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x).astype(np.float32)

def boom(dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 30 + 70 * np.exp(-t * 9); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 2.2)
    nz = lp(rng.normal(0, 1, n).astype(np.float32), 900) * np.exp(-t * 7) * 0.6
    return (s + nz).astype(np.float32)

def hit():
    n = int(0.9 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 20)) * t) * np.exp(-t * 6)
    nz = bp(rng.normal(0, 1, n).astype(np.float32), 300, 4000) * np.exp(-t * 18)
    return (s * 0.9 + nz * 0.7).astype(np.float32)

def whoosh(dur=0.55, up=True):
    n = int(dur * SR); t = np.arange(n) / SR
    nz = rng.normal(0, 1, n).astype(np.float32)
    out = np.zeros(n, np.float32); seg = 2048
    for k in range(0, n, seg):
        fr = k / n; fc = 300 + 5000 * (fr if up else 1 - fr) ** 1.5
        out[k:k + seg] = bp(nz[max(0, k - 512):k + seg], fc * 0.6, min(fc * 1.4, 20000))[-len(out[k:k + seg]):]
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return out * e * 0.6

def riser(dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    nz = hp(rng.normal(0, 1, n).astype(np.float32), 2000) * (t / dur) ** 2.5 * 0.35
    f = 80 + 500 * (t / dur) ** 2; tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / dur) ** 2 * 0.25
    return (nz + tone).astype(np.float32)

def click():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (bp(rng.normal(0, 1, n).astype(np.float32), 1500, 7000) * np.exp(-t * 120) * 0.8).astype(np.float32)

def beep(dur=0.12, f=1000):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * env(n, 0.005, 0.02) * 0.3).astype(np.float32)

def shutter():
    n = int(0.25 * SR); t = np.arange(n) / SR
    a = bp(rng.normal(0, 1, n).astype(np.float32), 800, 8000) * (np.exp(-t * 60) + 0.6 * np.exp(-np.clip(t - 0.08, 0, None) * 60) * (t > 0.08))
    return a.astype(np.float32)

def tick():
    n = int(0.03 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 200) * 0.25).astype(np.float32)

# ---------------- voice
for p in P:
    fn = f"{S}/vo/{p['i']:03d}.wav"
    if os.path.exists(fn) and p['beat']['say']:
        a, sr = sf.read(fn, dtype='float32')
        a = resample_poly(a, 2, 1).astype(np.float32)
        add(voice, a, p['start'] + build.VO_OFF)
voice = hp(voice, 70)
# gentle presence + compression-ish
pk = np.max(np.abs(voice)) + 1e-9; voice = voice / pk
voice = np.tanh(voice * 1.6) / np.tanh(1.6)

# ---------------- music bed
t_all = np.arange(N) / SR
case_cards = [p for p in P if p['beat']['v'] in ('case_card', 'case3d')]
def in_card(t):
    return any(c['start'] - 0.2 <= t < c['start'] + c['d'] for c in case_cards)
drone = np.zeros(N, np.float32)
lfo = 0.6 + 0.4 * np.sin(2 * np.pi * t_all / 13.0)
for f, g in [(55, 0.5), (55.3, 0.4), (82.4, 0.25), (110, 0.12)]:
    drone += (np.sin(2 * np.pi * f * t_all + rng.uniform(0, 6)) * g).astype(np.float32)
# detuned saws pad Am -> F -> Am -> E cycling every 8s
pad = np.zeros(N, np.float32)
chords = [(110, 130.81, 164.81), (87.31, 110, 130.81), (110, 130.81, 164.81), (82.41, 103.83, 123.47)]
seglen = 8.0
for ci in range(int(T / seglen) + 2):
    ch = chords[ci % 4]; st = int(ci * seglen * SR); en = min(N, int((ci + 1) * seglen * SR) + SR)
    if st >= N: break
    tt = np.arange(en - st) / SR
    s = np.zeros(en - st, np.float32)
    for f in ch:
        for det in (-0.25, 0.25):
            s += (2 * ((tt * (f + det)) % 1) - 1).astype(np.float32) * 0.15
    e = np.clip(np.minimum(tt / 2.0, (seglen + 1 - tt) / 1.5), 0, 1).astype(np.float32)
    pad[st:en] += s * e
pad = lp(pad, 700, 4)
music += drone * lfo.astype(np.float32) * 0.5 + pad * 0.35
# pulse (thump + tick) at 92 bpm except during cards/cold open
bp_ = 60 / 88.0; k = 0
tb = P[1]['start']
while tb < T - 6:
    if not in_card(tb):
        n = int(0.3 * SR); tt = np.arange(n) / SR
        th = (np.sin(2 * np.pi * (48 + 30 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14)).astype(np.float32)
        add(music, th, tb, 0.9 if k % 2 == 0 else 0.5)
        add(music, tick(), tb + bp_ / 2, 0.5)
    tb += bp_; k += 1
# eerie bell motif every 16s
for kk, tb in enumerate(np.arange(4.0, T - 8, 16.0)):
    for j, f in enumerate([659.25, 523.25, 440.0, 493.88] if kk % 2 == 0 else [659.25, 587.33, 523.25, 392.0]):
        n = int(3.0 * SR); tt = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.01 * tt)) * np.exp(-tt * 1.6)
        add(music, s.astype(np.float32), tb + j * 0.65, 0.12)
# duck music during case cards (cards get boom instead), fade in/out
gate = np.ones(N, np.float32)
for c in case_cards:
    i0 = int((c['start'] - 0.15) * SR); i1 = int((c['start'] + c['d']) * SR)
    gate[i0:i1] = 0.35
gate = lp(gate, 3)
music *= gate
music *= np.clip(t_all / 3.0, 0, 1).astype(np.float32)
music *= np.clip((T + 0.5 - t_all) / 3.0, 0, 1).astype(np.float32)
music = music / (np.max(np.abs(music)) + 1e-9)

# ---------------- sfx
for p in P:
    b = p['beat']; v = b['v']; s0 = p['start']; d = p['d']
    if v in ('case_card', 'case3d'):
        add(sfx, riser(1.6), s0 - 1.6, 0.9); add(sfx, boom(), s0, 1.0); add(sfx, hit(), s0 + 0.25, 0.5)
    elif v in ('title', 'title3'):
        add(sfx, boom(), s0 + 0.35, 1.0); add(sfx, whoosh(0.5), s0, 0.6)
    elif v == 'next':
        add(sfx, whoosh(0.6, False), s0, 0.9); add(sfx, hit(), s0 + 0.25, 0.5)
    elif v == 'cold_open':
        for li, ln in enumerate(b['lines']):
            t0 = 0.2 + li * 1.3
            for c in range(len(ln)):
                if ln[c] != ' ': add(sfx, click(), s0 + t0 + 0.9 * c / len(ln), 0.45)
    else:
        add(sfx, whoosh(0.45), s0 - 0.1, 0.35)
    if v == 'stamp': add(sfx, hit(), s0 + R.stamp_time(b, d), 1.0)
    if v == 'doc':
        vd = p['vd']; per = min(vd * 0.7, 6) / len(b['lines'])
        for li, ln in enumerate(b['lines']):
            t0 = 0.4 + li * per
            for c in range(0, len(ln), 2): add(sfx, click(), s0 + t0 + per * 0.85 * c / len(ln), 0.28)
        if b.get('stamp'): add(sfx, hit(), s0 + R.doc_stamp_time(b, d), 0.9)
    if v == 'verdict': add(sfx, hit(), s0 + 0.3, 1.0); add(sfx, boom(1.2), s0 + 0.3, 0.5)
    if v == 'end': add(sfx, hit(), s0 + 0.5, 0.8); add(sfx, click(), s0 + 2.55, 1.0)
    if v in ('mugshot', 'mugshot2'): add(sfx, shutter(), s0 + 0.5, 0.9)
    if v == 'ekg':
        k = 0
        while (k + 0.33) / 1.1 < d: add(sfx, beep(), s0 + (k + 0.33) / 1.1, 1.0); k += 1
    if v == 'flatline':
        k = 0
        while (k + 0.33) / 1.1 < d * 0.4: add(sfx, beep(), s0 + (k + 0.33) / 1.1, 1.0); k += 1
        add(sfx, beep(d * 0.55, 1000), s0 + d * 0.42, 1.0)
    if v in ('stat', 'stat3'):
        for k in range(10): add(sfx, tick(), s0 + 0.2 + k * 0.2, 0.6)
    if v == 'kinetic':
        add(sfx, hit(), s0 + 0.1, 0.18)
    if v == 'paper_spin':
        add(sfx, whoosh(0.8), s0, 0.8); add(sfx, hit(), s0 + 0.75, 0.8)
    if v == 'counter':
        for k in range(14): add(sfx, tick(), s0 + 0.2 + k * 0.1, 0.7)
        add(sfx, hit(), s0 + 1.5, 0.35)
    if v == 'email':
        vd = p['vd']; n = len(b['text']); dur = min(2.4, vd * 0.45)
        for c in range(0, n, 2): add(sfx, click(), s0 + 0.6 + dur * c / n, 0.3)
        add(sfx, hit(), s0 + 0.6 + dur + 0.25, 0.4)
    if v == 'evidence':
        for k in range(len(b['items'])): add(sfx, click(), s0 + k * 0.12 + 0.3, 0.9)
        if b.get('final'): add(sfx, hit(), s0 + max(1.6, p['vd'] * 0.7) + 0.2, 0.9)
    if v == 'tags_burst3':
        vd = p['vd']
        for i in range(len(b['items'])): add(sfx, hit(), s0 + 0.3 + i * min(0.7, vd * 0.75 / len(b['items'])) + 0.1, 0.22)
    if v == 'hero':
        add(sfx, riser(0.8), s0, 0.4)

mix = voice * 0.89 + music * 0.11 + sfx * 0.22
# second pass: duck music slightly more when voice present
env_v = lp(np.abs(voice), 5) * 3
mix = voice * 0.89 + music * 0.13 * (1 - np.clip(env_v, 0, 0.45)) + sfx * 0.22
mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.95
st = np.stack([mix, mix], 1)
# small stereo width for music/sfx
st[:, 0] += np.roll(music, 240) * 0.02; st[:, 1] -= np.roll(music, 240) * 0.02
sf.write(S + '/mix.wav', st[:int((T) * SR)], SR, subtype='PCM_16')
print('audio', T)
