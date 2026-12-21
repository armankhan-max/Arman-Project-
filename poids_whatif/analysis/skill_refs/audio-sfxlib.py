# sfxlib.py - numpy/scipy sound-effect synthesis toolkit (extends the sfx_v6.py techniques)
# Layered, filtered, enveloped, panned sources + a synthetic stereo reverb bus.
import numpy as np
from scipy import signal

SR = 48000
rng = np.random.default_rng(7)


def tt(d, sr=SR):
    return np.arange(int(sr * d)) / sr


def env(n, a, r, shape=3.0):
    e = np.ones(n)
    na, nr = max(1, min(n, int(a * SR))), max(1, min(n, int(r * SR)))
    e[:na] = np.linspace(0, 1, na) ** 1.5
    e[-nr:] *= np.linspace(1, 0, nr) ** shape
    return e


def edecay(d, k, a=0.002):
    t = tt(d)
    e = np.exp(-t * k)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def _sos(kind, f, order=2, sr=SR):
    ny = sr / 2
    if kind == "band":
        lo, hi = max(10, f[0]), min(ny * 0.98, f[1])
        return signal.butter(order, [lo / ny, hi / ny], "band", output="sos")
    return signal.butter(order, min(ny * 0.98, max(10, f)) / ny, kind, output="sos")


def bp(x, lo, hi, order=2, sr=SR):
    return signal.sosfilt(_sos("band", (lo, hi), order, sr), x, axis=0)


def lp(x, f, order=2, sr=SR):
    return signal.sosfilt(_sos("low", f, order, sr), x, axis=0)


def hp(x, f, order=2, sr=SR):
    return signal.sosfilt(_sos("high", f, order, sr), x, axis=0)


def noise(d, sr=SR):
    return rng.standard_normal(int(sr * d))


def pink(d, sr=SR):
    n = int(sr * d)
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / sr)
    f[0] = f[1]
    y = np.fft.irfft(X / np.sqrt(f), n)
    return y / (np.std(y) + 1e-12)


def brown(d, sr=SR):
    y = np.cumsum(rng.standard_normal(int(sr * d)))
    y = hp(y, 20, 1, sr)
    return y / (np.std(y) + 1e-12)


def spec_sweep(x, fc, bw_oct=1.0, sr=SR):
    """time-varying band-pass via STFT mask. fc: array of centre freqs sampled over x's duration."""
    nper = 1024
    f, t, Z = signal.stft(x, sr, nperseg=nper, noverlap=nper * 3 // 4)
    fcv = np.interp(t, np.linspace(0, len(x) / sr, len(fc)), fc)
    bw = np.atleast_1d(bw_oct)
    bwv = np.interp(t, np.linspace(0, len(x) / sr, len(bw)), bw) if len(bw) > 1 else np.full(len(t), bw[0])
    lf = np.log2(np.maximum(f, 10))[:, None]
    M = np.exp(-0.5 * ((lf - np.log2(fcv)[None, :]) / (bwv[None, :] / 2.0)) ** 2)
    _, y = signal.istft(Z * M, sr, nperseg=nper, noverlap=nper * 3 // 4)
    y = y[: len(x)]
    if len(y) < len(x):
        y = np.pad(y, (0, len(x) - len(y)))
    return y


def norm(x, peak=1.0):
    m = np.max(np.abs(x))
    return x * (peak / m) if m > 0 else x


# ------------------------------------------------------------------ mixer
class Bus:
    def __init__(self, dur):
        self.n = int(round(SR * dur))
        self.dry = np.zeros((self.n, 2))
        self.wet = np.zeros((self.n, 2))   # reverb send

    def put(self, x, at, gain=1.0, pan=0.0, rev=0.15, width=0.0):
        """x mono or (n,2). pan scalar or array (-1..1) over x. constant power."""
        i = int(round(at * SR))
        if i >= self.n or len(x) == 0:
            return
        if i < 0:
            x = x[-i:]
            i = 0
        x = x[: self.n - i]
        if x.ndim == 1:
            p = np.interp(np.arange(len(x)), np.linspace(0, len(x) - 1, len(np.atleast_1d(pan))), np.atleast_1d(pan)) \
                if np.ndim(pan) else np.full(len(x), pan)
            th = (p + 1) * np.pi / 4
            st = np.stack([x * np.cos(th), x * np.sin(th)], 1) * np.sqrt(2)
            if width > 0:   # tiny haas-ish decorrelation
                d = int(0.0007 * SR * width) + 1
                st[d:, 1] = st[d:, 1] * (1 - 0.3 * width) + st[:-d, 1] * 0.3 * width
        else:
            st = x
        st = st * gain
        self.dry[i:i + len(st)] += st
        if rev > 0:
            self.wet[i:i + len(st)] += st * rev

    def bed(self, x, t0, t1, gain=1.0, fade_in=0.6, fade_out=0.6, rev=0.1):
        """place a stereo bed from t0 to t1 (x long enough), with fades."""
        n = int((t1 - t0) * SR)
        y = x[:n].copy()
        e = np.ones(n)
        fi, fo = int(fade_in * SR), int(fade_out * SR)
        if fi:
            e[:fi] = np.sin(np.linspace(0, np.pi / 2, fi)) ** 2
        if fo:
            e[-fo:] *= np.cos(np.linspace(0, np.pi / 2, fo)) ** 2
        self.put(y * e[:, None], t0, gain, rev=rev)

    def render(self, rt60=1.4, rev_gain=0.5, predelay=0.02, slap=(0.19, 0.12)):
        ir = make_ir(rt60, predelay)
        wet = np.stack([signal.fftconvolve(self.wet[:, c], ir[:, c])[: self.n] for c in range(2)], 1)
        if slap:   # open-stadium slap echo off the stands
            d = int(slap[0] * SR)
            e = lp(self.wet, 2500)
            wet[d:, 0] += e[:-d, 1] * slap[1]
            wet[d + 240:, 1] += e[:-(d + 240), 0] * slap[1]
        return self.dry + wet * rev_gain


def make_ir(rt60=1.4, predelay=0.02, sr=SR):
    n = int(sr * (rt60 * 1.2 + predelay))
    t = np.arange(n) / sr
    ir = np.zeros((n, 2))
    pd = int(predelay * sr)
    for c in range(2):
        nz = rng.standard_normal(n)
        # frequency-dependent decay: split into bands that decay at different rates
        lo = lp(nz, 900) * np.exp(-6.9 * t / rt60)
        mid = bp(nz, 900, 4000) * np.exp(-6.9 * t / (rt60 * 0.7))
        hi = hp(nz, 4000) * np.exp(-6.9 * t / (rt60 * 0.35))
        y = lo + 0.8 * mid + 0.5 * hi
        y[:pd] = 0
        # a few early reflections
        for k in range(8):
            j = pd + int(sr * rng.uniform(0.004, 0.06))
            ir[j, c] += rng.uniform(0.2, 0.5) * rng.choice([-1, 1])
        ir[:, c] += y * 0.12
    return ir / np.sqrt((ir ** 2).sum(0).mean())


def limiter(x, ceiling=0.89, drive=1.2):
    pk = np.max(np.abs(x)) or 1.0
    return np.tanh(x / pk * drive) / np.tanh(drive) * ceiling


# ------------------------------------------------------------------ sources
def whoosh(d=0.5, lo=250, hi=3500, peak=0.55, bw=1.2, doppler=True):
    """swept band noise, swell to `peak` fraction of d, two decorrelated layers"""
    n = int(SR * d)
    ph = np.linspace(0, 1, 64)
    shape = np.where(ph < peak, (np.clip(ph, 0, peak) / peak) ** 1.4, 1 - (np.clip(ph - peak, 0, 1) / (1 - peak)) ** 0.9 * (0.75 if doppler else 0.3))
    fc = lo * (hi / lo) ** np.clip(shape, 0, 1)
    y = spec_sweep(noise(d), fc, bw) + 0.5 * spec_sweep(pink(d), fc * 0.5, bw * 1.5)
    u = np.linspace(0, 1, n)
    a = np.where(u < peak, (np.minimum(u, peak) / peak) ** 2, np.clip(1 - (u - peak) / (1 - peak), 0, 1) ** 1.6)
    return norm(y * a, 0.9)


def swish(d=0.22, f=2500):
    """short, thin air swish (hand swipe, flag, javelin passes)"""
    return whoosh(d, f * 0.4, f, 0.45, 0.8)


def thump(d=0.5, f0=60, k=9, click=0.4):
    t = tt(d)
    f = f0 * (1 + 2.0 * np.exp(-t * 35))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * k)
    c = lp(noise(d), 2500) * np.exp(-t * 60) * click
    return norm(s + c, 0.9) * env(len(t), 0.001, 0.05)


def impact(d=1.6, f0=48, crack=0.6, body=0.6):
    t = tt(d)
    f = f0 * (1 + 1.8 * np.exp(-t * 16))
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.0)
    bd = bp(noise(d), 120, 900) * np.exp(-t * 14) * body
    cr = bp(noise(d), 1200, 9000) * np.exp(-t * 30) * crack
    tail = lp(brown(d), 300) * np.exp(-t * 2.2) * 0.25
    return norm(sub * 1.1 + bd + cr + tail, 0.95) * env(len(t), 0.001, 0.2)


def metal(f0=520, d=1.0, bright=1.0, damp=1.0):
    """inharmonic struck-bar modes (free-free beam ratios) + strike noise"""
    t = tt(d)
    modes = [(1.0, 1.0), (2.756, 0.6), (5.404, 0.38 * bright), (8.933, 0.22 * bright), (13.34, 0.12 * bright)]
    y = np.zeros(len(t))
    for m, a in modes:
        det = 1 + rng.uniform(-0.004, 0.004)
        beat = 1 + 0.15 * np.sin(2 * np.pi * rng.uniform(2, 6) * t)
        y += a * np.sin(2 * np.pi * f0 * m * det * t + rng.uniform(0, 6.28)) * np.exp(-t * (3 + 2.2 * m) * damp) * beat
    hit = bp(noise(d), 1800, 9000) * np.exp(-t * 80)
    return norm(y * 0.7 + hit * 0.6, 0.9)


def clank(f0=420, d=0.9):
    """heavy plate / barbell clank: two detuned metal hits + low body"""
    y = metal(f0, d, 0.8) + 0.6 * metal(f0 * 1.37, d, 0.6, 1.3)
    y[: len(thump(d, 90, 14))] += thump(d, 90, 14) * 0.6
    return norm(y, 0.9)


def latch(d=0.6):
    """cuff snapping shut: two quick clicks + bright ring"""
    a = bp(noise(0.012), 2000, 9000) * np.hanning(int(0.012 * SR))
    y = np.zeros(int(d * SR))
    y[: len(a)] += a
    j = int(0.035 * SR)
    y[j:j + len(a)] += a * 1.3
    r = metal(1150, d - 0.035, 1.2, 1.8) * 0.5
    y[j:j + len(r)] += r
    y[j:j + int(0.3 * SR)] += thump(0.3, 140, 25, 0.2) * 0.5
    return norm(y, 0.9)


def strap(d=0.5):
    """velcro / leather strap pull: crackly granular rip"""
    t = tt(d)
    g = np.zeros(len(t))
    k = 0
    while k < len(t):
        g[k] = rng.uniform(0.3, 1.0) * rng.choice([-1, 1])
        k += int(rng.uniform(0.0008, 0.004) * SR)
    y = bp(g, 900, 6000) + bp(noise(d), 2000, 7000) * 0.15
    return norm(y * env(len(t), 0.03, 0.12, 1.5), 0.9)


def creak(d=0.4, lo=300, hi=2200):
    t = tt(d)
    pulses = np.zeros(len(t))
    k, rate = 0.0, 0.006
    while k < d:
        i = int(k * SR)
        w = np.hanning(48)[: len(pulses[i:i + 48])]
        pulses[i:i + 48] += w
        k += rate * rng.uniform(0.7, 1.3)
        rate = np.clip(rate + rng.uniform(-0.0006, 0.0006), 0.003, 0.012)
    return norm(bp(pulses, lo, hi) * env(len(t), 0.03, 0.12), 0.9)


def glass_shatter(d=1.6, n_shards=140):
    t = tt(d)
    y = bp(noise(d), 2500, 12000) * np.exp(-t * 9) * 0.4
    for _ in range(n_shards):
        at = abs(rng.normal(0, 0.18)) + rng.exponential(0.12)
        if at > d - 0.1:
            continue
        f = rng.uniform(2500, 9000)
        dd = rng.uniform(0.03, 0.15)
        s = np.sin(2 * np.pi * f * tt(dd) + rng.uniform(0, 6)) * np.exp(-tt(dd) * rng.uniform(30, 80))
        i = int(at * SR)
        y[i:i + len(s)] += s * rng.uniform(0.1, 0.5) * np.exp(-at * 2)
    return norm(y, 0.9)


def debris(d=1.4, density=60, lo=300, hi=3000):
    """grass / dirt / pebble debris rain-down"""
    t = tt(d)
    y = np.zeros(len(t))
    for _ in range(int(density * d)):
        at = rng.uniform(0, d - 0.06) ** 1.3 / d ** 0.3
        g = bp(noise(0.03), rng.uniform(lo, hi * 0.6), hi) * np.hanning(int(0.03 * SR))
        i = int(at * SR)
        y[i:i + len(g)] += g * rng.uniform(0.2, 1.0) * (1 - at / d)
    return norm(y, 0.9)


def sparkle(d=1.0, base=2600, n=7):
    """magic glint: quick ascending bell partials + air"""
    y = np.zeros(int(d * SR))
    for k in range(n):
        at = k * d * 0.06
        f = base * 2 ** (rng.choice([0, 4, 7, 12, 16, 19]) / 12)
        tb = tt(d - at)
        s = (np.sin(2 * np.pi * f * tb) + 0.4 * np.sin(2 * np.pi * f * 2.76 * tb)) * np.exp(-tb * 7)
        i = int(at * SR)
        y[i:i + len(s)] += s * (0.6 + 0.4 * rng.random())
    y += bp(noise(d), 6000, 14000) * np.exp(-tt(d) * 6) * 0.25
    return norm(y * env(len(y), 0.003, 0.3), 0.8)


def glint(d=0.7, f=3200):
    t = tt(d)
    y = sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * (6 + 4 * m)) / m for m in (1, 1.5, 2.0, 3.01))
    return norm(y * env(len(t), 0.004, 0.3), 0.7)


def drip(f0=900, d=0.12):
    """water drop / sweat plip: Minnaert-style rising sine"""
    t = tt(d)
    f = f0 * (1 + 2.2 * t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45) * env(len(t), 0.001, 0.02)


def splash_step(d=0.22, wet=1.0):
    """footstep on a wet track: heel thud + water splash"""
    t = tt(d)
    th = lp(noise(d), 280) * np.exp(-t * 45) * 1.2
    sp = bp(noise(d), 1200, 7000) * np.exp(-t * 22) * wet
    gr = np.zeros(len(t))
    for _ in range(int(12 * wet)):
        i = int(rng.uniform(0.005, d * 0.6) * SR)
        dp = drip(rng.uniform(1200, 3500), 0.05) * rng.uniform(0.1, 0.35)
        gr[i:i + len(dp)] += dp[: len(gr) - i]
    return norm(th + sp * 0.5 + gr, 0.8)


def step_dry(d=0.15):
    t = tt(d)
    return norm(lp(noise(d), 400) * np.exp(-t * 55) + bp(noise(d), 2000, 6000) * np.exp(-t * 90) * 0.25, 0.8)


def footsteps(t0, t1, interval=0.52, kind="wet", jitter=0.03):
    ev = []
    t = t0
    side = 1
    while t < t1:
        ev.append((t + rng.uniform(-jitter, jitter), side))
        t += interval * rng.uniform(0.95, 1.05)
        side *= -1
    return ev


def pencil(d=0.6, strokes=5, rate=None):
    """graphite scribble: bandpassed noise strokes with grain"""
    t = tt(d)
    y = np.zeros(len(t))
    rate = rate or strokes / d
    for k in range(strokes):
        at = k / rate
        sd = min(d - at, 1 / rate * rng.uniform(0.6, 0.9))
        if sd <= 0.02:
            continue
        n = int(sd * SR)
        g = rng.standard_normal(n) * (1 + 1.5 * (rng.random(n) < 0.02))
        s = bp(g, 2500, 8000) * np.sin(np.pi * np.linspace(0, 1, n)) ** 0.6
        s *= 0.7 + 0.3 * np.sin(2 * np.pi * rng.uniform(25, 45) * tt(sd))
        y[int(at * SR):int(at * SR) + n] += s
    return norm(y, 0.8)


def chalk(d=2.0):
    """line drawing on a wall: long scratchy strokes with gentle squeak"""
    t = tt(d)
    base = bp(noise(d), 1500, 6500) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 1.6 * t + np.sin(2 * np.pi * 0.7 * t))))
    sq = np.sin(2 * np.pi * (2300 + 300 * np.sin(2 * np.pi * 0.9 * t)) * t) * 0.05
    return norm((base + sq) * env(len(t), 0.1, 0.3, 1.5), 0.8)


def shutter(d=0.18):
    """phone camera shutter: click-clack"""
    y = np.zeros(int(d * SR))
    for at, f, g in ((0.0, 3800, 1.0), (0.055, 2600, 0.8)):
        c = bp(noise(0.02), f * 0.5, f * 1.8) * np.exp(-tt(0.02) * 220)
        i = int(at * SR)
        y[i:i + len(c)] += c * g
    y += bp(noise(d), 1500, 5000) * env(len(y), 0.005, 0.1) * 0.08
    return norm(y, 0.8)


def whistle(d=0.8, f0=2900, trill=True):
    """pea whistle: two close tones + air, chaotic AM trill"""
    t = tt(d)
    am = 1.0
    if trill:
        am = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * (28 + 4 * np.sin(2 * np.pi * 3 * t)) * t))
        am = lp(am, 120, 1)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 6 * t)
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
    y = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.6 * np.sin(ph * 1.012)
    y += bp(noise(d), 2000, 7000) * 0.15
    return norm(y * am * env(len(t), 0.02, 0.08, 1.5), 0.7)


def flag_snap(d=0.35):
    """cloth flag flick: flutter of noise + a sharp crack"""
    t = tt(d)
    flut = 0.5 + 0.5 * np.sin(2 * np.pi * (18 + 30 * t) * t) ** 2
    y = bp(noise(d), 400, 4000) * flut * env(len(t), 0.03, 0.15, 2)
    cr = bp(noise(0.03), 800, 6000) * np.exp(-tt(0.03) * 120)
    i = int(0.6 * d * SR)
    y[i:i + len(cr)] += cr * 2.5
    return norm(y, 0.85)


def pistol(d=1.2):
    t = tt(d)
    cr = bp(noise(d), 700, 9000) * np.exp(-t * 70)
    body = lp(noise(d), 500) * np.exp(-t * 25)
    return norm(cr * 1.2 + body * 0.8 + thump(d, 80, 18, 0) * 0.5, 0.95)


def puff(d=0.5):
    t = tt(d)
    y = spec_sweep(pink(d), np.linspace(1800, 500, 16), 1.6) * env(len(t), 0.02, 0.35, 2)
    return norm(y, 0.8)


def beep(f=1760, d=0.12, square=True):
    t = tt(d)
    y = np.sign(np.sin(2 * np.pi * f * t)) * 0.4 if square else np.sin(2 * np.pi * f * t)
    return lp(y, 6000) * env(len(t), 0.002, 0.01, 1)


def flaps(d=0.8, rate=40):
    """split-flap / scoreboard clatter"""
    y = np.zeros(int(d * SR))
    k = 0.0
    while k < d - 0.01:
        c = bp(noise(0.008), 1500, 6000) * np.exp(-tt(0.008) * 400)
        i = int(k * SR)
        y[i:i + len(c)] += c * rng.uniform(0.5, 1.0)
        k += 1 / rate * rng.uniform(0.8, 1.2)
    return norm(y * env(len(y), 0.01, 0.2, 1.5), 0.8)


def ratchet(d=0.6, r0=18, r1=60):
    """tape-measure reel: accelerating ratchet clicks + zip"""
    y = np.zeros(int(d * SR))
    k = 0.0
    while k < d - 0.01:
        c = bp(noise(0.006), 2000, 8000) * np.exp(-tt(0.006) * 500) + metal(3200, 0.006, 0.4, 6) * 0.2
        i = int(k * SR)
        y[i:i + len(c)] += c
        k += 1 / (r0 + (r1 - r0) * k / d)
    y += bp(noise(d), 3000, 9000) * np.linspace(0, 1, len(y)) * 0.15
    return norm(y * env(len(y), 0.005, 0.1), 0.8)


def bird(d=0.35, f0=None):
    """small bird chirp: fast FM sweep sequence"""
    f0 = f0 or rng.uniform(3000, 4800)
    y = np.zeros(int(d * SR))
    at = 0.0
    while at < d - 0.06:
        cd = rng.uniform(0.035, 0.07)
        t = tt(cd)
        f = f0 * (1 + rng.uniform(-0.3, 0.3) * t / cd + 0.1 * np.sin(2 * np.pi * 60 * t))
        c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / cd) ** 2
        i = int(at * SR)
        y[i:i + len(c)] += c
        at += cd + rng.uniform(0.01, 0.04)
    return y * 0.6


def wing_flaps(d=0.6, rate=9):
    t = tt(d)
    y = bp(noise(d), 300, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 3
    return norm(y * env(len(t), 0.02, 0.3), 0.6)


def grass(d=0.5):
    t = tt(d)
    y = np.zeros(len(t))
    for _ in range(int(150 * d)):
        i = int(rng.uniform(0, d - 0.02) * SR)
        g = bp(noise(0.015), 2000, 9000) * np.hanning(int(0.015 * SR))
        y[i:i + len(g)] += g * rng.uniform(0.2, 1)
    return norm(y * env(len(t), 0.05, 0.2, 1.5), 0.6)


def body_fall(d=0.5):
    """athlete landing on a foam mat"""
    t = tt(d)
    y = lp(noise(d), 220) * np.exp(-t * 18) * 1.4 + bp(noise(d), 400, 1500) * np.exp(-t * 30) * 0.4
    return norm(y + thump(d, 55, 14, 0.1) * 0.6, 0.9)


def riser(d=0.8, lo=300, hi=6000):
    t = tt(d)
    fc = lo * (hi / lo) ** (np.linspace(0, 1, 32) ** 1.5)
    return norm(spec_sweep(noise(d), fc, 1.0) * (t / d) ** 2, 0.8)


def tension_hit(d=1.4, f0=55):
    """cinematic 'boom' with a short reverse swell into it handled separately"""
    return impact(d, f0, crack=0.35, body=0.4)


def stinger(d=1.2, f=440):
    """bright brass-ish stab for title/board reveals"""
    t = tt(d)
    y = np.zeros(len(t))
    for r in (1, 1.26, 1.5, 2):
        ph = 2 * np.pi * f * r * t
        saw = signal.sawtooth(ph + 0.002 * np.sin(2 * np.pi * 5 * t))
        y += lp(saw, 2500) * 0.25
    return norm(y * edecay(d, 3.2, 0.01), 0.7)


def reverse(x):
    return x[::-1].copy()


def pitch(x, ratio):
    """resample-based pitch/time shift"""
    n = int(len(x) / ratio)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


# ------------------------------------------------------------------ ambience beds
def babble(d, n_voices=36, f0_range=(95, 240), dist_lp=2800, rate=(3.0, 6.0), sr=16000, seed=None):
    """crowd murmur from many synthetic voices: glottal saw -> random vowel formants -> syllable AM.
    Rendered at 16 kHz and returned at SR as stereo."""
    r = np.random.default_rng(seed)
    n = int(d * sr)
    out = np.zeros((n, 2))
    vowels = [(730, 1090, 2440), (270, 2290, 3010), (300, 870, 2240), (530, 1840, 2480), (570, 840, 2410),
              (440, 1020, 2240), (660, 1720, 2410), (490, 1350, 1690)]
    for v in range(n_voices):
        f0 = r.uniform(*f0_range)
        drift = 1 + 0.06 * np.sin(2 * np.pi * r.uniform(0.1, 0.4) * np.arange(n) / sr + r.uniform(0, 6))
        jit = 1 + 0.01 * lp(r.standard_normal(n), 30, 1, sr) * 8
        ph = np.cumsum(f0 * drift * jit) / sr
        src = (ph % 1.0) * 2 - 1
        src = src + 0.15 * r.standard_normal(n)   # breath
        # syllables
        y = np.zeros(n)
        k = int(r.uniform(0, 0.5) * sr)
        while k < n:
            sl = int(r.uniform(1 / rate[1], 1 / rate[0]) * sr)
            seg = src[k:k + sl]
            if len(seg) < 64:
                break
            F = vowels[r.integers(len(vowels))]
            s = sum(bp(seg, f * 0.85, f * 1.15, 1, sr) * g for f, g in zip(F, (1.0, 0.6, 0.25)))
            w = np.sin(np.pi * np.linspace(0, 1, len(seg))) ** 1.2
            y[k:k + len(seg)] += s * w * (r.uniform(0.3, 1.0) if r.random() > 0.15 else 0.0)
            k += sl + (int(r.uniform(0.05, 0.6) * sr) if r.random() < 0.18 else 0)
        y *= r.uniform(0.4, 1.0)
        p = r.uniform(-0.9, 0.9)
        th = (p + 1) * np.pi / 4
        out[:, 0] += y * np.cos(th)
        out[:, 1] += y * np.sin(th)
    out = lp(out, dist_lp, 2, sr)
    out = hp(out, 140, 2, sr)
    up = signal.resample_poly(out, 3, 1, axis=0)
    return up / (np.std(up) + 1e-12)


def applause(d, density=120, lo=900, hi=4500):
    n = int(d * SR)
    out = np.zeros((n, 2))
    m = int(density * d)
    for _ in range(m):
        i = int(rng.uniform(0, d - 0.02) * SR)
        cl = bp(noise(0.012), rng.uniform(lo, lo * 2), rng.uniform(hi * 0.6, hi)) * np.exp(-tt(0.012) * 300)
        p = rng.uniform(-1, 1)
        out[i:i + len(cl), 0] += cl * (1 - max(0, p))
        out[i:i + len(cl), 1] += cl * (1 + min(0, p))
    return out / (np.std(out) + 1e-12)


def cheer(d=2.0, voices=24, sr=16000):
    """crowd 'yeah!' swell: open vowels, rising pitch, synced onset"""
    n = int(d * sr)
    out = np.zeros((n, 2))
    t = np.arange(n) / sr
    r = np.random.default_rng()
    for v in range(voices):
        on = r.uniform(0, 0.25)
        f0 = r.uniform(160, 380) * (1 + 0.25 * np.clip((t - on) / 0.3, 0, 1))
        src = ((np.cumsum(f0) / sr) % 1) * 2 - 1 + 0.25 * r.standard_normal(n)
        F = [(750, 1200, 2600), (650, 1100, 2500), (800, 1300, 2700)][r.integers(3)]
        y = sum(bp(src, f * 0.85, f * 1.15, 1, sr) * g for f, g in zip(F, (1, 0.7, 0.3)))
        a = np.clip((t - on) / 0.15, 0, 1) * np.clip(1 - (t - on - 0.4) / (d - on - 0.4), 0, 1) ** 1.5
        y *= a * r.uniform(0.4, 1)
        p = r.uniform(-0.9, 0.9)
        th = (p + 1) * np.pi / 4
        out[:, 0] += y * np.cos(th)
        out[:, 1] += y * np.sin(th)
    out = lp(out, 3500, 2, sr)
    up = signal.resample_poly(out, 3, 1, axis=0)
    up = up / (np.std(up) + 1e-12)
    up += lp(applause(d, 160), 6000) * 0.5 * np.linspace(0.4, 1, len(up))[:, None]
    return up


def rain_bed(d, intensity=1.0, umbrella=0.0):
    n = int(d * SR)
    out = np.zeros((n, 2))
    for c in range(2):
        hiss = bp(pink(d), 500, 9000) * 0.55
        hiss *= 1 + 0.12 * lp(rng.standard_normal(n), 2, 1)
        rumble = hp(lp(brown(d), 160), 45) * 0.12
        out[:, c] = hiss + rumble
    # droplets (Minnaert bubbles + ticks)
    for _ in range(int(450 * d * intensity)):
        i = int(rng.uniform(0, d - 0.06) * SR)
        if rng.random() < 0.35:
            dp = drip(rng.uniform(1500, 4200), 0.04) * rng.uniform(0.05, 0.3)
        else:
            dp = bp(noise(0.006), 2500, 9000) * np.exp(-tt(0.006) * 600) * rng.uniform(0.05, 0.4)
        p = rng.uniform(-1, 1)
        out[i:i + len(dp), 0] += dp * (1 - max(0, p))
        out[i:i + len(dp), 1] += dp * (1 + min(0, p))
    if umbrella > 0:   # taut-fabric patter: low-mid soft ticks
        for _ in range(int(220 * d * umbrella)):
            i = int(rng.uniform(0, d - 0.02) * SR)
            dp = bp(noise(0.012), 300, 1600) * np.exp(-tt(0.012) * 250) * rng.uniform(0.1, 0.5)
            p = rng.uniform(-0.6, 0.6)
            out[i:i + len(dp), 0] += dp * (1 - max(0, p))
            out[i:i + len(dp), 1] += dp * (1 + min(0, p))
    return out / (np.std(out) + 1e-12)


def wind_bed(d, strength=1.0):
    n = int(d * SR)
    out = np.zeros((n, 2))
    t = np.arange(n) / SR
    for c in range(2):
        gust = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t + c) * np.sin(2 * np.pi * 0.13 * t + 2 * c)
        fc = 350 + 250 * gust[:: max(1, n // 400)]
        out[:, c] = spec_sweep(pink(d), fc, 1.4) * gust * strength
    return out / (np.std(out) + 1e-12)


def crickets(d, density=0.6):
    n = int(d * SR)
    out = np.zeros((n, 2))
    t = np.arange(n) / SR
    for k in range(3):
        f = rng.uniform(4200, 5200)
        rate = rng.uniform(2.0, 3.2)
        pulse = (np.sin(2 * np.pi * rate * t + rng.uniform(0, 6)) > 0.6).astype(float)
        pulse = lp(pulse, 40, 1)
        trill = (0.5 + 0.5 * np.sin(2 * np.pi * 45 * t)) ** 2
        y = np.sin(2 * np.pi * f * t) * pulse * trill
        p = rng.uniform(-0.8, 0.8)
        out[:, 0] += y * (1 - max(0, p))
        out[:, 1] += y * (1 + min(0, p))
    return out * density / (np.std(out) + 1e-12)
