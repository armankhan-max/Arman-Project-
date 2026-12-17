"""Ambient cinematic score + SFX, synthesized in numpy, mixed under the voiceover."""
import subprocess

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
rng = np.random.default_rng(42)


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, "low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, "high", fs=SR, output="sos"), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "band", fs=SR, output="sos"), x)


def reverb_ir(sec=3.2, decay=3.0, seed=1):
    r = np.random.default_rng(seed)
    n = int(sec * SR)
    t = np.arange(n) / SR
    ir = r.standard_normal((2, n)) * np.exp(-decay * t)
    ir[:, : int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    ir = lp(ir, 6000)
    return ir / np.abs(ir).sum(axis=1, keepdims=True) * 40


def reverb(x, wet=0.35, sec=3.2, decay=3.0):
    """x: (2,n) -> (2,n)"""
    ir = reverb_ir(sec, decay)
    y = np.stack([fftconvolve(x[c], ir[c])[: x.shape[1]] for c in range(2)])
    return x * (1 - wet) + y * wet


def env_from_keys(keys, n):
    t = np.arange(n) / SR
    kt = np.array([k[0] for k in keys])
    kv = np.array([k[1] for k in keys])
    return np.interp(t, kt, kv)


# ------------------------------------------------------------------ score

PROG = [(57, 60, 64, 69), (53, 57, 60, 65), (48, 55, 60, 64), (55, 59, 62, 67)]  # Am F C G


def score(total, keys):
    n = int(total * SR) + SR
    t = np.arange(n) / SR
    out = np.zeros((2, n))
    chord_len = 8.0
    # pad: additive, detuned, slow crossfade
    for ci in range(int(total / chord_len) + 2):
        notes = PROG[ci % len(PROG)]
        st = ci * chord_len - 1.5
        a, b = max(0, int(st * SR)), min(n, int((st + chord_len + 3.0) * SR))
        if a >= b:
            continue
        tt = t[a:b] - st
        e = np.clip(tt / 2.5, 0, 1) * np.clip((chord_len + 3.0 - tt) / 2.5, 0, 1)
        e = e ** 1.5
        for nn in notes:
            f = midi(nn - 12)
            for ch, det in ((0, -0.18), (1, 0.21)):
                w = (np.sin(2 * np.pi * (f + det) * tt) + 0.28 * np.sin(2 * np.pi * 2 * (f + det) * tt + 0.3)
                     + 0.1 * np.sin(2 * np.pi * 3 * (f - det) * tt))
                out[ch, a:b] += 0.05 * e * w * (1 + 0.15 * np.sin(2 * np.pi * 0.11 * tt + nn))
    # sub drone
    drone = 0.06 * np.sin(2 * np.pi * 55 * t) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t))
    out += drone
    # soft piano-ish arpeggio notes
    inten = env_from_keys(keys, n)
    step = 0.8
    k = 0
    tt0 = 0.0
    while tt0 < total:
        ci = int(tt0 / chord_len)
        notes = PROG[ci % len(PROG)]
        nn = notes[[0, 2, 1, 3, 2, 1][k % 6]] + 12
        lvl = np.interp(tt0, [x[0] for x in keys], [x[1] for x in keys])
        if lvl > 0.3 and (k % 2 == 0 or lvl > 0.55):
            a = int(tt0 * SR)
            L = int(2.6 * SR)
            b = min(n, a + L)
            tt = np.arange(b - a) / SR
            f = midi(nn)
            tone = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 3)
                    + 0.12 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt * 6))
            tone *= np.exp(-tt * 1.6) * np.clip(tt / 0.004, 0, 1)
            pan = 0.5 + 0.3 * np.sin(k)
            out[0, a:b] += 0.06 * lvl * tone * (1 - pan) * 2
            out[1, a:b] += 0.06 * lvl * tone * pan * 2
        tt0 += step
        k += 1
    out = lp(out, 5200)
    out *= (0.25 + 0.75 * inten)
    out = reverb(out, wet=0.45, sec=4.0, decay=2.2)
    return out[:, : int(total * SR)]


# ------------------------------------------------------------------ sfx

def _st(x, pan=0.5):
    return np.stack([x * (1 - pan) * 2 ** 0.5, x * pan * 2 ** 0.5])


def sfx(kind):
    if kind in ("whoosh", "whoosh_soft"):
        L = 1.4
        tt = np.arange(int(L * SR)) / SR
        nz = rng.standard_normal(len(tt))
        # sweep: crossfade bands
        lo = bp(nz, 200, 900)
        hi_ = bp(nz, 900, 4000)
        s = np.clip(tt / L, 0, 1)
        x = lo * (1 - s) + hi_ * s
        e = np.sin(np.pi * np.clip(tt / L, 0, 1)) ** 2
        g = 0.18 if kind == "whoosh" else 0.09
        return _st(x * e * g, 0.4)
    if kind in ("impact", "impact_soft"):
        L = 3.0
        tt = np.arange(int(L * SR)) / SR
        f = 70 * np.exp(-tt * 2.2) + 32
        ph = 2 * np.pi * np.cumsum(f) / SR
        boom = np.sin(ph) * np.exp(-tt * 2.0)
        click = lp(rng.standard_normal(len(tt)), 1800) * np.exp(-tt * 30) * 0.5
        g = 0.55 if kind == "impact" else 0.3
        return _st((boom + click) * g)
    if kind == "tick":
        L = 0.25
        tt = np.arange(int(L * SR)) / SR
        x = np.sin(2 * np.pi * 2300 * tt) * np.exp(-tt * 60) * 0.12
        return _st(x, 0.6)
    if kind in ("chime", "chime_low"):
        L = 3.5
        tt = np.arange(int(L * SR)) / SR
        f0 = 1318.5 if kind == "chime" else 659.3
        x = sum(a * np.sin(2 * np.pi * f0 * m * tt) * np.exp(-tt * d)
                for a, m, d in ((1, 1, 1.6), (0.4, 2.76, 3.5), (0.2, 5.4, 6), (0.15, 0.5, 1.2)))
        x *= np.clip(tt / 0.003, 0, 1) * (0.06 if kind == "chime" else 0.09)
        return _st(x, 0.55)
    if kind == "glitch":
        L = 0.9
        tt = np.arange(int(L * SR)) / SR
        x = np.zeros_like(tt)
        pos = 0
        while pos < len(tt):
            seg = int(rng.uniform(0.02, 0.07) * SR)
            if rng.random() < 0.65:
                f = rng.uniform(80, 900)
                sq = np.sign(np.sin(2 * np.pi * f * tt[: min(seg, len(tt) - pos)]))
                nz = rng.standard_normal(len(sq))
                x[pos:pos + len(sq)] = (0.5 * sq + 0.5 * nz) * rng.uniform(0.3, 1)
            pos += seg
        x = np.round(x * 6) / 6
        x = lp(x, 5000) * np.exp(-tt * 1.5) * 0.16
        return _st(x)
    if kind == "dissolve":
        L = 2.2
        tt = np.arange(int(L * SR)) / SR
        x = np.zeros_like(tt)
        for _ in range(90):
            a = int(rng.uniform(0, 1.6) ** 1.3 * SR)
            l = int(0.05 * SR)
            if a + l >= len(x):
                continue
            f = rng.uniform(2500, 6500)
            u = np.arange(l) / SR
            x[a:a + l] += np.sin(2 * np.pi * f * u) * np.exp(-u * 80) * rng.uniform(0.2, 1)
        x *= np.exp(-tt * 1.2) * 0.07
        return _st(x)
    if kind == "shimmer":
        L = 4.0
        tt = np.arange(int(L * SR)) / SR
        x = np.zeros_like(tt)
        for i, nn in enumerate((69, 72, 76, 81, 84, 88)):
            d = i * 0.09
            u = np.clip(tt - d, 0, None)
            x += np.sin(2 * np.pi * midi(nn) * u) * np.exp(-u * 1.3) * (tt > d) * np.clip(u / 0.01, 0, 1)
        x *= 0.035
        nz = hp(rng.standard_normal(len(tt)), 6000) * np.exp(-tt * 2) * 0.02
        return _st(x + nz)
    if kind == "swell":
        L = 3.0
        tt = np.arange(int(L * SR)) / SR
        x = bp(rng.standard_normal(len(tt)), 300, 7000) * (tt / L) ** 3 * 0.1
        x[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))
        return _st(x)
    raise ValueError(kind)


def build_mix(voice_wav, timeline, sfx_events, music_keys, out_wav):
    v, sr = sf.read(voice_wav)
    assert sr == SR, sr
    if v.ndim > 1:
        v = v.mean(1)
    total = timeline["total"]
    n = int(total * SR)
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    mus = score(total, music_keys)
    mus = np.pad(mus, ((0, 0), (0, max(0, n - mus.shape[1]))))[:, :n]
    # duck music under the voice
    duck = np.zeros(n)
    for ln in timeline["lines"]:
        a, b = int((ln["start"] - 0.15) * SR), int((ln["end"] + 0.25) * SR)
        duck[max(0, a):b] = 1
    k = int(0.25 * SR)
    duck = np.convolve(duck, np.ones(k) / k, "same")
    mus *= (1 - 0.45 * duck)
    fx = np.zeros((2, n))
    for t0, kind in sfx_events:
        s = sfx(kind)
        a = int(max(0, t0 - (3.0 if kind == "swell" else 0)) * SR)
        b = min(n, a + s.shape[1])
        if a < n:
            fx[:, a:b] += s[:, : b - a]
    fx = reverb(fx, wet=0.3, sec=2.5, decay=2.6)
    mix = mus * 0.55 + fx * 0.8 + np.stack([v, v]) * 0.9
    peak = np.abs(mix).max()
    if peak > 0.98:
        mix *= 0.98 / peak
    tmp = out_wav + ".pre.wav"
    sf.write(tmp, mix.T.astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), out_wav], check=True)
    return out_wav
