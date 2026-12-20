#!/usr/bin/env python3
# Procedural music + SFX, ducked under the voice, mixed to a final stereo track.
import json, sys, os, subprocess, numpy as np
S = os.path.dirname(os.path.abspath(__file__)); B = f'{S}/build'
SR = 48000
tl = json.load(open(f'{B}/timeline.json')); cues = json.load(open(f'{B}/cues.json'))
DUR = tl['dur']; N = int(DUR * SR) + SR
rng = np.random.default_rng(7)
lt = lambda i, f=0: tl['lines'][i]['t0'] + (tl['lines'][i]['t1'] - tl['lines'][i]['t0']) * f

def load(f):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(a, dtype=np.int16).astype(np.float32) / 32768

def tt(d): return np.arange(int(d * SR)) / SR
def env_ad(d, a=0.005, dec=None):
    t = tt(d); e = np.minimum(1, t / max(a, 1e-4))
    if dec: e *= np.exp(-t / dec)
    r = int(0.01 * SR); e[-r:] *= np.linspace(1, 0, r); return e
def lp(x, a):  # one-pole lowpass, a in (0,1)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def lpf(x, fc):  # fast FFT lowpass
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (f / fc) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)
def hpf(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (fc / np.maximum(f, 1)) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)
def bpf(x, lo, hi): return hpf(lpf(x, hi), lo)
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, t, g=1.0):
    a = int(t * SR)
    if a < 0: x = x[-a:]; a = 0
    b = min(len(buf), a + len(x)); buf[a:b] += x[:b - a] * g

# ---------------- instruments ----------------
def marimba(m, d=0.6):
    f = mtof(m); t = tt(d)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.35) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.05) + 0.1 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.015)
    return (x * env_ad(d, 0.002)).astype(np.float32)
def pizz(m, d=0.35):
    f = mtof(m); n = int(SR / f); t = tt(d)
    buf = rng.uniform(-1, 1, n).astype(np.float32); out = np.zeros(len(t), np.float32)
    for i in range(len(out)):
        out[i] = buf[i % n]; buf[i % n] = 0.5 * (buf[i % n] + buf[(i + 1) % n]) * 0.996
    return lpf(out * env_ad(d, 0.002, 0.18), 3000)
def bass(m, d=0.4):
    f = mtof(m); t = tt(d)
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) + 0.1 * np.sign(np.sin(2 * np.pi * f * t))
    return (x * env_ad(d, 0.004, 0.25)).astype(np.float32)
def piano(m, d=1.6, vel=1.0):
    f = mtof(m); t = tt(d); x = np.zeros(len(t))
    for k, (a, dc) in enumerate([(1, 1.2), (0.45, 0.7), (0.25, 0.4), (0.12, 0.25), (0.06, 0.15)], 1):
        x += a * np.sin(2 * np.pi * f * k * 1.0008 ** k * t) * np.exp(-t / dc)
    return (x * env_ad(d, 0.003) * vel).astype(np.float32)
def pad(ms, d, cutoff=1400):
    t = tt(d); x = np.zeros(len(t))
    for m in ms:
        for det in (-0.08, 0.0, 0.07):
            f = mtof(m + det); x += 2 * ((f * t) % 1) - 1
    x /= (len(ms) * 3)
    e = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    return lpf((x * e).astype(np.float32), cutoff)
def bell(m, d=1.2):
    f = mtof(m); t = tt(d); x = np.zeros(len(t))
    for r, a, dc in [(1, 1, 0.9), (2.76, 0.5, 0.5), (5.4, 0.25, 0.25), (8.93, 0.12, 0.12)]:
        x += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / dc)
    return (x * env_ad(d, 0.001)).astype(np.float32)
def kick():
    t = tt(0.3); f = 50 + 90 * np.exp(-t / 0.04); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t / 0.12)).astype(np.float32)
def snare(): return (bpf(noise(0.18), 900, 6000) * env_ad(0.18, 0.001, 0.05) + 0.3 * np.sin(2 * np.pi * 190 * tt(0.18)) * np.exp(-tt(0.18) / 0.04)).astype(np.float32)
def hat(): return (hpf(noise(0.05), 7000) * env_ad(0.05, 0.001, 0.012)).astype(np.float32)
def shaker(): return (bpf(noise(0.08), 4000, 11000) * env_ad(0.08, 0.02, 0.02)).astype(np.float32)

# ---------------- music sequencer ----------------
music = np.zeros(N, np.float32)
cache = {}
def C(key, fn):
    if key not in cache: cache[key] = fn()
    return cache[key]
CH = {  # chord tones (midi) per symbol
    'C': [60, 64, 67], 'Am': [57, 60, 64], 'F': [53, 57, 60], 'G': [55, 59, 62], 'Dm': [50, 53, 57], 'Em': [52, 55, 59], 'E': [52, 56, 59],
    'D': [50, 54, 57], 'Bm': [47, 50, 54], 'Bb': [46, 50, 53], 'Gm': [55, 58, 62], 'Cm': [48, 51, 55], 'Ab': [44, 48, 51], 'Eb': [51, 55, 58], 'A': [57, 61, 64],
}
def section(t0, t1, bpm, prog, style, gain=1.0, key=0):
    beat = 60 / bpm; bar = beat * 4; t = t0; bi = 0
    while t < t1 - 0.05:
        ch = [m + key for m in CH[prog[bi % len(prog)]]]; root = ch[0] - 12
        for b in range(4):
            tb = t + b * beat
            if tb >= t1: break
            fade = min(1, (t1 - tb) / 1.0, (tb - t0 + 0.4) / 0.6)
            g = gain * max(0, fade)
            if style == 'bouncy':
                add(music, C(('bass', root if b % 2 == 0 else root + 7), lambda: bass(root if b % 2 == 0 else root + 7)), tb, 0.55 * g)
                for k, off in enumerate([0, 0.5]):
                    n = ch[(b * 2 + k + bi) % 3] + 12
                    add(music, C(('mar', n), lambda: marimba(n)), tb + off * beat, 0.32 * g)
                add(music, C('shk', shaker), tb + 0.5 * beat, 0.16 * g); add(music, C('hat', hat), tb, 0.1 * g)
                if b in (0, 2): add(music, C('kick', kick), tb, 0.35 * g)
                if b in (1, 3): add(music, C('snare', snare), tb, 0.12 * g)
            elif style == 'sneaky':  # pizzicato mystery
                n = [root + 12, root + 15 if 'm' in prog[bi % len(prog)] else root + 16, root + 19, root + 15][b]
                add(music, C(('pz', n), lambda: pizz(n)), tb, 0.5 * g)
                if b % 2 == 0: add(music, C(('pz', n - 12), lambda: pizz(n - 12)), tb + 0.5 * beat, 0.35 * g)
                add(music, C('hat', hat), tb + 0.5 * beat, 0.07 * g)
                if b == 0: add(music, C(('bass', root), lambda: bass(root)), tb, 0.45 * g)
            elif style == 'tense':
                if b == 0: add(music, pad(ch + [root], bar, 1800), tb, 0.3 * g)
                add(music, C(('bass', root), lambda: bass(root, 0.25)), tb, 0.5 * g); add(music, C(('bass', root), lambda: bass(root, 0.25)), tb + 0.5 * beat, 0.35 * g)
                add(music, C('kick', kick), tb, 0.3 * g); add(music, C('hat', hat), tb + 0.25 * beat, 0.06 * g); add(music, C('hat', hat), tb + 0.75 * beat, 0.06 * g)
            elif style == 'piano':
                if b == 0: add(music, pad(ch, bar, 900), tb, 0.18 * g); add(music, C(('pn', root), lambda: piano(root, 2.4)), tb, 0.35 * g)
                n = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12][b]
                add(music, C(('pn', n), lambda: piano(n)), tb, 0.3 * g)
            elif style == 'happy':
                add(music, C(('bass', root), lambda: bass(root)), tb, 0.5 * g)
                n = ch[(b + bi) % 3] + 12
                add(music, C(('pz', n), lambda: pizz(n)), tb, 0.35 * g); add(music, C(('mar', n + 12), lambda: marimba(n + 12, 0.4)), tb + 0.5 * beat, 0.22 * g)
                if b in (0, 2): add(music, C('kick', kick), tb, 0.3 * g)
                if b in (1, 3): add(music, C('snare', snare), tb, 0.1 * g); add(music, C('shk', shaker), tb, 0.12 * g)
        t += bar; bi += 1

L = tl['lines']; endt = L[-1]['t1']
plan = [
    (0.0, lt(8, 0.4), 104, ['Am', 'F', 'Dm', 'E'], 'sneaky', 0.9, 0),
    (lt(9, 0), lt(27, 0), 122, ['C', 'Am', 'F', 'G'], 'bouncy', 0.85, 0),
    (lt(27, 0), lt(31, 0), 132, ['Dm', 'Bb', 'Gm', 'A'], 'tense', 1.0, 0),
    (lt(32, 0) + 0.4, lt(47, 0), 100, ['Dm', 'Gm', 'Bb', 'A'], 'sneaky', 0.85, 0),
    (lt(47, 0), lt(54, 0), 124, ['F', 'Dm', 'Bb', 'C'], 'bouncy', 0.8, 0),
    (lt(54, 0), lt(70, 0), 116, ['C', 'G', 'Am', 'F'], 'bouncy', 0.8, 2),
    (lt(70, 0), lt(82, 0), 124, ['F', 'Dm', 'Bb', 'C'], 'bouncy', 0.8, 0),
    (lt(82, 0), lt(98, 0), 126, ['G', 'Em', 'C', 'D'], 'happy', 0.8, 0),
    (lt(98, 0), lt(103, 0), 100, ['Am', 'F', 'Dm', 'E'], 'sneaky', 0.85, 3),
    (lt(103, 0), lt(115, 0), 126, ['C', 'G', 'Am', 'F'], 'happy', 0.8, 3),
    (lt(115, 0), lt(117, 0), 120, ['Am', 'F', 'Dm', 'E'], 'tense', 0.7, 0),
    (lt(117, 0), lt(124, 0), 118, ['C', 'G', 'Am', 'F'], 'happy', 0.75, 2),
    (lt(124, 0), lt(127, 0), 128, ['Dm', 'Bb', 'Gm', 'A'], 'tense', 0.7, 0),
    (lt(127, 0), lt(131, 0), 100, ['Dm', 'Gm', 'Bb', 'A'], 'sneaky', 0.75, 5),
    (lt(131, 0), lt(135, 0), 70, ['F', 'C', 'Dm', 'Bb'], 'piano', 0.9, 0),
    (lt(135, 0), lt(139, 0.5), 132, ['Dm', 'Bb', 'Gm', 'A'], 'tense', 0.85, 2),
    (lt(139, 0.5), lt(142, 0), 126, ['G', 'Em', 'C', 'D'], 'happy', 0.8, 0),
    (lt(142, 0), lt(152, 0), 122, ['C', 'Am', 'F', 'G'], 'bouncy', 0.8, 0),
    (lt(152, 0), lt(154, 0), 140, ['Dm', 'Bb', 'Gm', 'A'], 'tense', 0.8, 0),
    (lt(154, 0), lt(157, 0), 104, ['Am', 'F', 'Dm', 'E'], 'sneaky', 0.75, 0),
    (lt(157, 0), lt(161, 0), 128, ['Dm', 'Bb', 'Gm', 'A'], 'tense', 0.8, 4),
    (lt(161, 0), lt(165, 0), 130, ['G', 'Em', 'C', 'D'], 'happy', 0.85, 2),
    (lt(165, 0), lt(175, 0), 68, ['C', 'Am', 'F', 'G'], 'piano', 0.8, 0),
    (lt(175, 0), lt(191, 0), 120, ['C', 'G', 'Am', 'F'], 'happy', 0.75, 0),
    (lt(191, 0), lt(201, 0), 72, ['Am', 'F', 'C', 'G'], 'piano', 1.0, 0),
    (lt(201, 0), lt(209, 0), 104, ['Am', 'F', 'Dm', 'E'], 'sneaky', 0.75, 2),
    (lt(209, 0), lt(219, 0), 70, ['F', 'C', 'Dm', 'Bb'], 'piano', 1.0, 0),
    (lt(220, 0) + 0.3, endt + 3.5, 124, ['C', 'G', 'Am', 'F'], 'happy', 0.85, 0),
]
for p in plan: section(*p)
# stingers
def riser(d):
    t = tt(d); f = 200 * 2 ** (t / d * 3); ph = 2 * np.pi * np.cumsum(f) / SR
    return ((np.sin(ph) * 0.3 + 0.5 * hpf(noise(d), 2000)) * (t / d) ** 2).astype(np.float32)
add(music, riser(lt(31, 0) - lt(30, 0)), lt(30, 0), 0.35)
add(music, riser(1.6), lt(219, 0) - 1.6, 0.3)
add(music, riser(1.2), lt(237, 0) - 1.2, 0.3)
for m in (72, 76, 79, 84): add(music, bell(m, 2.0), endt + 0.8 + (m - 72) * 0.03, 0.25)

# ---------------- SFX ----------------
sfx = np.zeros(N, np.float32)
def whoosh(d=0.4, up=True):
    t = tt(d); x = noise(d); e = np.sin(np.pi * t / d) ** 2
    lo = bpf(x, 300, 1500); hi = bpf(x, 1500, 6000); k = t / d if up else 1 - t / d
    return ((lo * (1 - k) + hi * k) * e).astype(np.float32)
def pop(f=600):
    t = tt(0.12); fr = f * (1 + 2 * np.exp(-t / 0.01)); ph = 2 * np.pi * np.cumsum(fr) / SR
    return (np.sin(ph) * np.exp(-t / 0.03)).astype(np.float32)
def boom():
    t = tt(1.2); f = 40 + 60 * np.exp(-t / 0.1); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t / 0.4) + 0.4 * lpf(noise(1.2), 400) * np.exp(-t / 0.2)).astype(np.float32)
def puff_s():
    t = tt(1.0); x = lpf(noise(1.0), 900) * np.exp(-t / 0.18) * 2
    f = 300 + 500 * np.exp(-t / 0.15); ph = 2 * np.pi * np.cumsum(f) / SR
    return (x + 0.4 * np.sin(ph) * np.exp(-t / 0.2)).astype(np.float32)
def shimmer(d=1.5):
    out = np.zeros(int(d * SR), np.float32)
    for i in range(18):
        m = 84 + (i * 5) % 19; s = bell(m, 0.6) * 0.25; a = int(i / 18 * (d - 0.6) * SR); out[a:a + len(s)] += s[:len(out) - a]
    return out
def door(): return (lpf(noise(0.5), 300) * env_ad(0.5, 0.001, 0.08) * 2).astype(np.float32)
def boing():
    t = tt(0.6); f = 220 + 120 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.3); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t / 0.25)).astype(np.float32)
def tchac(): return np.concatenate([(hpf(noise(0.05), 2000) * env_ad(0.05, 0.001, 0.01)), np.zeros(int(0.03 * SR), np.float32), boing()]).astype(np.float32)
def ting(): return bell(96, 0.8)
def buzz(d=0.45):
    t = tt(d); x = np.sign(np.sin(2 * np.pi * 110 * t)) * 0.5 + np.sign(np.sin(2 * np.pi * 116 * t)) * 0.5
    return lpf((x * env_ad(d, 0.005)).astype(np.float32), 2500)
def okding(): return (bell(84, 0.8) + 0.7 * np.concatenate([np.zeros(int(0.1 * SR)), bell(91, 0.7)])[:int(0.8 * SR)]).astype(np.float32)
def click(): return (hpf(noise(0.03), 2500) * env_ad(0.03, 0.001, 0.006)).astype(np.float32)
def vibrate(d=0.9):
    t = tt(d); x = np.sin(2 * np.pi * 150 * t) * (np.sin(2 * np.pi * 3.2 * t) > -0.2)
    return lpf((x * 0.8).astype(np.float32), 600)
def alarm(d=2.0):
    t = tt(d); g = ((t * 4) % 1) < 0.5; return (np.sign(np.sin(2 * np.pi * 1800 * t)) * g * 0.35 * np.minimum(1, (d - t) / 0.05)).astype(np.float32)
def crickets(d=1.6):
    out = np.zeros(int(d * SR), np.float32)
    for k in range(4):
        for j in range(3):
            a = int((k * 0.4 + j * 0.05) * SR); s = np.sin(2 * np.pi * 4300 * tt(0.03)) * env_ad(0.03, 0.002, 0.01); out[a:a + len(s)] += s.astype(np.float32)
    return out
def wahwah():
    out = np.zeros(int(2.3 * SR), np.float32)
    for k, m in enumerate([58, 57, 56, 55]):
        d = 0.35 if k < 3 else 0.9; t = tt(d); f = mtof(m) * (1 + 0.01 * np.sin(2 * np.pi * 6 * t) * (k == 3))
        ph = 2 * np.pi * np.cumsum(f) / SR; x = (np.sign(np.sin(ph)) * 0.3 + np.sin(ph)) * env_ad(d, 0.02); x = lpf(x.astype(np.float32), 900 + 600 * (k % 2))
        a = int(k * 0.4 * SR); out[a:a + len(x)] += x
    return out
def rewind(d=1.2):
    t = tt(d); f = 400 + 2600 * (t / d) ** 0.5; ph = 2 * np.pi * np.cumsum(f) / SR
    return (lpf(np.sign(np.sin(ph * 3)).astype(np.float32), 3000) * 0.2 + 0.3 * bpf(noise(d), 1000, 5000) * np.sin(2 * np.pi * 12 * t) ** 2).astype(np.float32)
def crunch(): return np.concatenate([bpf(noise(0.12), 1500, 7000) * env_ad(0.12, 0.002, 0.03), np.zeros(int(0.18 * SR), np.float32), bpf(noise(0.12), 1500, 7000) * env_ad(0.12, 0.002, 0.03)]).astype(np.float32)
def gulp(): t = tt(0.25); f = 300 - 200 * t / 0.25; ph = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(ph) * env_ad(0.25, 0.01, 0.08)).astype(np.float32)
def sigh(): return (bpf(noise(1.0), 300, 2500) * np.sin(np.pi * tt(1.0)) ** 2 * 0.5).astype(np.float32)
def paper(): return (bpf(noise(0.3), 1500, 8000) * np.sin(np.pi * tt(0.3)) * 0.6).astype(np.float32)
def wobble(d=1.5):
    t = tt(d); f = 300 + 80 * np.sin(2 * np.pi * 2 * t); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.sin(np.pi * t / d) * 0.4).astype(np.float32)
def flicker_s(d):
    t = tt(d); x = np.sign(np.sin(2 * np.pi * 120 * t)) * ((np.sin(t * 53) + np.sin(t * 31.7) + np.sin(t * 77.1)) / 3 > 0.2)
    return lpf((x * 0.25).astype(np.float32), 1500)

def bark():
    t = tt(0.22); f = 520 * np.exp(-t * 4); ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sign(np.sin(ph)) * 0.5 + bpf(noise(0.22), 400, 3000) * 0.6) * env_ad(0.22, 0.005, 0.06)
    return lpf(x.astype(np.float32), 2500)
def knock(): return (lpf(noise(0.12), 500) * env_ad(0.12, 0.001, 0.025) * 3).astype(np.float32)
def beeps(d, f=3100, on=0.18, off=0.12):
    out = np.zeros(int(d * SR), np.float32); k = 0.0
    while k < d - on:
        t = tt(on); b = (np.sign(np.sin(2 * np.pi * f * t)) * 0.25 * env_ad(on, 0.003, None)).astype(np.float32)
        out[int(k * SR):int(k * SR) + len(b)] += b[:len(out) - int(k * SR)]; k += on + off
    return lpf(out, 5000)
def sizzle(d): return (bpf(noise(d), 2500, 9000) * (0.35 + 0.2 * np.sin(2 * np.pi * 7 * tt(d))) * np.minimum(1, tt(d) / 0.5) * np.minimum(1, (d - tt(d)) / 0.5)).astype(np.float32)
def siren(d=1.4):
    t = tt(d); f = np.where((t * 2.5) % 1 < 0.5, 660, 880); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * 0.3 * np.sin(np.pi * t / d) ** 0.3).astype(np.float32)
def laugh(d=1.2):
    out = np.zeros(int(d * SR), np.float32)
    for k in range(5):
        t = tt(0.16); f = 260 - k * 12 - 120 * t; ph = 2 * np.pi * np.cumsum(f) / SR
        x = (np.sin(ph) + 0.5 * np.sin(2 * ph) + bpf(noise(0.16), 500, 3000) * 0.3) * np.sin(np.pi * t / 0.16) * 0.35
        st = int(k * 0.2 * SR); out[st:st + len(x)] += x.astype(np.float32)[:len(out) - st]
    return out
def ringtone(n=3):
    out = np.zeros(int((n * 0.9) * SR), np.float32)
    for k in range(n):
        for j, m in enumerate((88, 84, 91)):
            b = bell(m, 0.3); st = int((k * 0.9 + j * 0.12) * SR); out[st:st + len(b)] += b[:len(out) - st]
    return out
def coin(): return (bell(95, 0.25) + np.concatenate([np.zeros(int(0.06 * SR), np.float32), bell(100, 0.19)])[:int(0.25 * SR)]).astype(np.float32)
def brush(d=1.2): return (bpf(noise(d), 2500, 8000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 4 * tt(d)))) * 0.5).astype(np.float32)
SFX_TEXT = {'BAM !': (door, 0.9), 'ZIP !': (lambda: whoosh(0.25), 0.8), 'TCHAC !': (tchac, 0.8), 'CLING': (ting, 0.6), 'GLUPS': (gulp, 0.8),
            '…': (crickets, 0.5), '★ JACKPOT ★': (lambda: okding() + 0, 0.6), 'ZOUM': (lambda: whoosh(0.35), 0.9), '↘ -40 %': (wahwah, 0.5),
            'VERTIGE': (wobble, 0.6), 'DING': (lambda: bell(88, 1.0), 0.6), 'CROC CROC': (crunch, 0.8), '◀◀ REWIND': (rewind, 0.7), 'pffff…': (sigh, 0.0), 'snif': (None, 0),
            'POUF !': (puff_s, 0.7), 'GRRR…': (lambda: lpf(wobble(0.8), 400), 0.6), 'TOC TOC TOC': (lambda: np.concatenate([knock(), np.zeros(int(0.2 * SR), np.float32), knock(), np.zeros(int(0.2 * SR), np.float32), knock()]), 0.9),
            'PIN-PON !': (siren, 0.5), 'BIIIP BIIIP !': (lambda: beeps(1.4), 0.5), 'HA HA HA': (laugh, 0.6), 'FROTT FROTT': (brush, 0.6), 'GLOUPS': (gulp, 0.8),
            'OUPS !': (boing, 0.6), 'VROUM !': (lambda: whoosh(0.5), 0.8), 'PAF PAF PAF': (lambda: np.concatenate([click(), np.zeros(int(0.15 * SR), np.float32)] * 3), 0.9), 'LÉGENDE !': (okding, 0.6),
            'EURÊKA !': (lambda: bell(91, 1.0), 0.5), 'SIGNÉ !': (okding, 0.5), 'DEBOUT !': (lambda: beeps(1.0, 2600), 0.4), 'BEURK': (wahwah, 0.4), '♥': (shimmer, 0.4), '?!': (boing, 0.5)}
prev_set = None; prev_alarm = None
for s in cues['shots']:
    if prev_set is not None and s['set'] != prev_set: add(sfx, whoosh(0.45), s['t0'] - 0.25, 0.35)
    elif s['spin']: add(sfx, whoosh(0.6), s['t0'], 0.4)
    prev_set = s['set']
    if s['puff']: add(sfx, puff_s(), s['t0'], 0.9); add(sfx, shimmer(1.2), s['t0'] + 0.1, 0.35)
    if s['flicker']: add(sfx, flicker_s(s['t1'] - s['t0']), s['t0'], 0.25)
    if s['id'] in ('alarm-0',): add(sfx, alarm(min(2.0, s['t1'] - s['t0'])), s['t0'] + 0.1, 0.35)
    if s['id'] in ('lendemain',): add(sfx, alarm(1.0), s['t0'] + 0.1, 0.25)
    if s['id'] in ('vibre', 'vibre2'): add(sfx, vibrate(), s['t0'], 0.5)
    if s['id'] == 'appel':
        for k in range(3): add(sfx, bell(83, 0.5) + 0, s['t0'] + 0.3 + k * 0.6, 0.3)
    if s['id'] in ('door-open', 'door2', 'cb-door', 'porte-toi', 'chambre-porte'): add(sfx, door(), s['t0'] + 0.1, 0.4)
    if s['id'] in ('jour2-reveil',): add(sfx, alarm(1.0), s['t0'] + 0.1, 0.25)
    if s['id'] in ('split-appel', 'appelle-mere'): add(sfx, ringtone(2), s['t0'] + 0.05, 0.3)
    if s['id'] in ('le-chien', 'chien', 'nom-chien'): add(sfx, bark(), s['t0'] + 0.3, 0.5); add(sfx, bark(), s['t0'] + 0.6, 0.45)
    if s['alarm'] and s['id'] != prev_alarm: add(sfx, beeps(min(3.0, s['t1'] - s['t0'])), s['t0'], 0.3)
    prev_alarm = s['id'] if s['alarm'] else None
    if s['smoke']: add(sfx, sizzle(min(4.0, s['t1'] - s['t0'])), s['t0'], 0.3)
for u in cues['ui']:
    ty, t0 = u['type'], u['t0']
    if ty == 'title': add(sfx, boom(), t0, 0.6); add(sfx, pop(500), t0, 0.4)
    elif ty == 'stamp': add(sfx, bell(86, 1.0), t0, 0.4); add(sfx, click(), t0 + 0.3, 0.3); add(sfx, click(), t0 + 0.8, 0.3)
    elif ty == 'rule': add(sfx, paper(), t0, 0.5); add(sfx, pop(520), t0 + 0.05, 0.45)
    elif ty == 'label': add(sfx, pop(760), t0, 0.3)
    elif ty == 'bubble': add(sfx, pop(900), t0, 0.35)
    elif ty == 'sfx':
        fn, g = SFX_TEXT.get(u['text'], (None, 0))
        if fn: add(sfx, fn(), t0, g)
        else: add(sfx, pop(640), t0, 0.35)
    elif ty == 'phone':
        add(sfx, whoosh(0.3), t0, 0.35)
        for a in u['n']: add(sfx, pop(1200), t0 + a, 0.3)
    elif ty in ('note', 'letter'): add(sfx, paper(), t0, 0.6)
    elif ty == 'clock': add(sfx, bell(84, 0.6), t0, 0.3); add(sfx, click(), t0 + 0.05, 0.3)
    elif ty == 'stink': add(sfx, wahwah(), t0, 0.35)
    elif ty == 'split': add(sfx, whoosh(0.3), t0, 0.35)
    elif ty == 'visio':
        add(sfx, ringtone(2), t0, 0.3)
        if u.get('laughAt') is not None: add(sfx, laugh(1.4), t0 + u['laughAt'], 0.55)
        if u.get('signAt') is not None: add(sfx, okding(), t0 + u['signAt'], 0.5)
    elif ty == 'game':
        cd = u.get('countDur') or 2.0; n = int(u.get('cnt') or 20)
        for k in range(n): add(sfx, coin(), t0 + 0.3 + cd * (k / max(1, n - 1)) ** 1.0, 0.22)
        add(sfx, okding(), t0 + 0.3 + cd + 0.1, 0.5)
    elif ty == 'photo': add(sfx, whoosh(0.3), t0, 0.3); add(sfx, paper(), t0 + 0.1, 0.4)
    elif ty == 'flash': add(sfx, boom(), t0, 0.35)
    elif ty == 'swirl': add(sfx, shimmer(min(2.0, u['t1'] - t0)), t0, 0.45)
    elif ty == 'password':
        d = 0.5
        for k in range(int(d / 0.07)): add(sfx, click(), t0 + 0.15 + k * 0.07 + rng.uniform(0, 0.02), 0.35)
        if u['state'] == 'bad': add(sfx, buzz(), t0 + 0.9, 0.35)
        if u['state'] == 'ok': add(sfx, okding(), t0 + 0.9, 0.4)

# ---------------- mix ----------------
voice = load(f'{B}/voice.wav'); voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
# sidechain envelope from voice
w = SR // 50; nb = N // w
ve = np.sqrt(np.mean(voice[:nb * w].reshape(nb, w) ** 2, axis=1)); ve = ve / (np.percentile(ve, 95) + 1e-6)
sm = np.zeros_like(ve); s = 0
for i in range(len(ve)):
    a = 0.5 if ve[i] > s else 0.04; s += a * (ve[i] - s); sm[i] = s
duck = 1 - 0.55 * np.clip(sm * 1.6, 0, 1)
duck = np.repeat(duck, w); duck = np.pad(duck, (0, N - len(duck)), constant_values=1)
def rms(x): return np.sqrt(np.mean(x[np.abs(x) > 1e-4] ** 2)) + 1e-9
vr = rms(voice)
music *= (vr / rms(music)) * 10 ** (-17 / 20)
sfx *= (vr / rms(sfx)) * 10 ** (-8 / 20)
mix = voice + music * duck + sfx
mix /= max(1e-6, np.max(np.abs(mix))) / 0.95
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', f'{B}/mix.wav'], input=pcm.tobytes(), check=True)
print('mix ok', round(N / SR, 1))
