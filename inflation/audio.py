"""Procedural soundtrack: ambient music cues + timed sound effects, mixed under the voiceover.

Everything is synthesized here (no samples), so the soundtrack is original and royalty-free.

Usage:
  python audio.py --voice build/voice.wav --out build/mix.wav
"""
import argparse
import math
import os
import sys

import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import SCENES, DURATION  # noqa: E402

SR = 44100
rng = np.random.default_rng(7)


# ------------------------------------------------------------------ basics
def tt(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.01, r=0.2):
    e = np.ones(n)
    A, R = min(int(a * SR), n), min(int(r * SR), n)
    if A:
        e[:A] = np.linspace(0, 1, A)
    if R:
        e[-R:] *= np.linspace(1, 0, R)
    return e


def lp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), "low")
    return signal.lfilter(b, a, x)


def hp(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), "high")
    return signal.lfilter(b, a, x)


def bp(x, f1, f2, order=2):
    b, a = signal.butter(order, [f1 / (SR / 2), min(f2 / (SR / 2), 0.99)], "band")
    return signal.lfilter(b, a, x)


def noise(d):
    return rng.standard_normal(int(d * SR))


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}
NOTE.update({"Db": 1, "Eb": 3, "Gb": 6, "Ab": 8, "Bb": 10})


def nm(name):
    return NOTE[name[:-1]] + 12 * (int(name[-1]) + 1)


class Track:
    def __init__(self, dur):
        self.L = np.zeros(int(dur * SR) + SR * 6)
        self.R = np.zeros_like(self.L)

    def add(self, x, at, gain=1.0, pan=0.0):
        i = int(at * SR)
        if i < 0:
            x = x[-i:]
            i = 0
        j = min(i + len(x), len(self.L))
        if j <= i:
            return
        x = x[: j - i] * gain
        self.L[i:j] += x * math.sqrt(0.5 * (1 - pan))
        self.R[i:j] += x * math.sqrt(0.5 * (1 + pan))


# ------------------------------------------------------------------ instruments
def epiano(f, d=2.5, vel=1.0):
    """Soft electric-piano-ish tone (FM bell + sine body)."""
    t = tt(d)
    mod = np.sin(2 * np.pi * f * 2 * t) * 1.2 * np.exp(-t * 3)
    x = np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 1.6)
    x += 0.25 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t * 4)
    return x * env(len(t), 0.004, 0.3) * 0.35 * vel


def pluck(f, d=1.4, vel=1.0):
    t = tt(d)
    x = np.zeros_like(t)
    for k in range(1, 7):
        if f * k > 9000:
            break
        x += (0.6 ** (k - 1)) * np.sin(2 * np.pi * f * k * t + k) * np.exp(-t * (2.5 + k * 1.4))
    return x * env(len(t), 0.003, 0.08) * 0.32 * vel


def pad(freqs, d, attack=2.0, release=2.0, bright=0.4):
    t = tt(d)
    x = np.zeros_like(t)
    for f in freqs:
        for det in (-0.0035, 0.0, 0.0035):
            ph = rng.uniform(0, 6.28)
            ff = f * (1 + det)
            for k, amp in ((1, 1.0), (2, 0.45 * bright), (3, 0.22 * bright), (4, 0.1 * bright)):
                x += amp * np.sin(2 * np.pi * ff * k * t + ph * k)
    x /= max(1, len(freqs) * 3)
    lfo = 1 + 0.08 * np.sin(2 * np.pi * 0.13 * t + rng.uniform(0, 6))
    return x * env(len(t), attack, release) * lfo * 0.55


def sub(f, d):
    t = tt(d)
    x = np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2 * f * t)
    return x * env(len(t), 0.8, 1.2) * 0.45


def kick(d=0.35, f0=95, f1=40, gain=1.0):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 10) * gain


def heartbeat(gain=1.0):
    a = lp(kick(0.25, 70, 38), 180)
    out = np.zeros(int(0.6 * SR))
    out[: len(a)] += a
    i = int(0.22 * SR)
    out[i:i + len(a)] += a * 0.65
    return out * gain


def tick(gain=0.25, f=3200):
    d = 0.025
    return bp(noise(d), f * 0.7, f * 1.4) * np.exp(-tt(d) * 220) * gain


def bell(f, d=2.5, gain=0.3):
    t = tt(d)
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.2) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 3.5)
         + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 6))
    return x * env(len(t), 0.002, 0.1) * gain


# ------------------------------------------------------------------ sfx
def whoosh(d=0.7, up=True, gain=0.3):
    n = noise(d)
    out = np.zeros_like(n)
    seg = 1024
    for i in range(0, len(n), seg):
        p = i / len(n)
        fc = 250 + 3500 * (p if up else 1 - p)
        chunk = bp(n[max(0, i - 2048):i + seg], fc * 0.7, fc * 1.5)
        out[i:i + seg] = chunk[-len(n[i:i + seg]):]
    e = np.sin(np.pi * np.clip(tt(d) / d, 0, 1)) ** 2
    return out * e * gain


def pop(f=700, gain=0.22):
    d = 0.12
    t = tt(d)
    ff = f * (1 + 1.2 * np.exp(-t * 40))
    return np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-t * 32) * gain


def click(gain=0.25):
    d = 0.03
    return bp(noise(d), 1800, 7000) * np.exp(-tt(d) * 220) * gain


def hit(gain=0.5):
    """Deep cinematic impact."""
    d = 2.5
    t = tt(d)
    body = kick(d, 70, 30, 1.0)
    rumble = lp(noise(d), 140) * np.exp(-t * 2.0) * 0.7
    air = hp(noise(d), 3000) * np.exp(-t * 9) * 0.08
    return (body + rumble + air) * gain


def riser(d=3.0, gain=0.2):
    n = noise(d)
    t = tt(d)
    out = np.zeros_like(n)
    seg = 2048
    for i in range(0, len(n), seg):
        p = i / len(n)
        fc = 300 + 5000 * p ** 2
        chunk = bp(n[max(0, i - 4096):i + seg], fc * 0.8, fc * 1.3)
        out[i:i + seg] = chunk[-len(n[i:i + seg]):]
    tone = np.sin(2 * np.pi * np.cumsum(110 + 330 * (t / d) ** 2) / SR) * 0.25
    return (out + tone) * (t / d) ** 2 * gain


def sparkle(gain=0.2):
    out = np.zeros(int(1.6 * SR))
    for i, m in enumerate((84, 88, 91, 96, 100)):
        b = bell(midi(m), 1.2, 0.5) * (0.85 ** i)
        j = int(i * 0.07 * SR)
        out[j:j + len(b)] += b[: len(out) - j]
    return out * gain


def dissolve(d=2.4, gain=0.25):
    out = np.zeros(int(d * SR))
    for k in range(60):
        f = rng.uniform(1500, 5000)
        b = bell(f, 0.4, 0.12)
        j = int(rng.uniform(0, d - 0.4) * SR)
        out[j:j + len(b)] += b
    t = tt(d)
    return (out + hp(noise(d), 4000) * 0.05 * np.sin(np.pi * t / d)) * gain


def coins(n=12, d=1.2, gain=0.2):
    out = np.zeros(int((d + 0.4) * SR))
    for k in range(n):
        f = rng.uniform(2500, 4200)
        x = (np.sin(2 * np.pi * f * tt(0.25)) + 0.6 * np.sin(2 * np.pi * f * 1.48 * tt(0.25))) * np.exp(
            -tt(0.25) * 25)
        j = int((k / n) * d * SR + rng.uniform(0, 0.03) * SR)
        out[j:j + len(x)] += x * rng.uniform(0.4, 1.0)
    return out * gain


def scribble(gain=0.18):
    d = 0.35
    t = tt(d)
    x = bp(noise(d), 1500, 6000) * (0.5 + 0.5 * np.sin(2 * np.pi * 22 * t)) * np.sin(np.pi * t / d)
    return x * gain


def geiger(d, rate0=18, rate1=2, gain=0.22):
    out = np.zeros(int(d * SR))
    t = 0.0
    while t < d:
        r = rate0 * (rate1 / rate0) ** (t / d)
        t += rng.exponential(1 / r)
        if t >= d:
            break
        c = click(1.0)
        j = int(t * SR)
        out[j:j + len(c)] += c[: len(out) - j]
    return out * gain


def press(d, rate=4.0, gain=0.15, accel=1.0):
    out = np.zeros(int(d * SR))
    t = 0.0
    k = 0
    while t < d:
        x = lp(kick(0.12, 300, 120, 1.0), 900) * 0.6 + click(0.6)[: int(0.03 * SR)].sum() * 0
        c = click(0.9)
        j = int(t * SR)
        seg = x[: len(out) - j]
        out[j:j + len(seg)] += seg
        out[j:j + len(c[: len(out) - j])] += c[: len(out) - j]
        rr = rate * (1 + (accel - 1) * t / d)
        t += 1 / rr
        k += 1
    return out * gain


def slam(gain=0.4):
    d = 0.6
    t = tt(d)
    return (lp(noise(d), 900) * np.exp(-t * 14) + kick(d, 120, 50, 0.6)) * gain


def crack(gain=0.3):
    d = 0.5
    out = np.zeros(int(d * SR))
    for k in range(9):
        c = bp(noise(0.02), 2000, 9000) * np.exp(-tt(0.02) * 200)
        j = int(rng.uniform(0, 0.35) * SR)
        out[j:j + len(c)] += c * rng.uniform(0.4, 1)
    return out * gain


def glide(d=3.0, f0=600, f1=200, gain=0.08):
    t = tt(d)
    f = f0 * (f1 / f0) ** (t / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) * gain


# ------------------------------------------------------------------ music
def ch(*names):
    return [midi(nm(n)) for n in names]


MOODS = {
    "mystery": [ch("A2", "E3", "B3", "C4", "E4"), ch("F2", "C3", "A3", "E4", "G4"), ch("D2", "A2", "F3", "C4", "E4"),
                ch("E2", "B2", "E3", "G#3", "D4")],
    "curious": [ch("C3", "G3", "D4", "E4", "G4"), ch("A2", "E3", "C4", "E4", "B4"), ch("F2", "C3", "A3", "E4", "G4"),
                ch("G2", "D3", "B3", "D4", "A4")],
    "tense": [ch("D2", "A2", "F3", "A3", "D4"), ch("Bb1", "F2", "D3", "F3", "A3"), ch("G2", "D3", "Bb3", "D4", "G4"),
              ch("A2", "E3", "C#4", "E4", "A4")],
    "warm": [ch("F2", "C3", "A3", "C4", "E4"), ch("D2", "A2", "F3", "C4", "E4"), ch("Bb1", "F2", "D3", "A3", "C4"),
             ch("C2", "G2", "E3", "G3", "D4")],
    "dark": [ch("C2", "G2", "Eb3", "G3", "Bb3"), ch("Ab1", "Eb2", "C3", "Eb3", "G3"), ch("F1", "C2", "Ab2", "C3", "Eb3"),
             ch("G1", "D2", "B2", "D3", "F3")],
}


def scene_t(sid, line=None, word=None, nth=0):
    s = next(x for x in SCENES if x.id == sid)
    if line is None:
        return s.start
    if word is None:
        return s.start + s.c(line)
    return s.start + s.w(line, word, nth)


def scene_end(sid):
    s = next(x for x in SCENES if x.id == sid)
    return s.end


def music_cue(tr, a, b, mood, arp=0.5, gain=1.0, pulse=0.0, bright=0.4, chord_len=5.0, inst="epiano",
              pulse_accel=1.0, arp_gain=1.0):
    chords = MOODS[mood]
    t = a
    k = 0
    while t < b:
        d = min(chord_len, b - t)
        notes = chords[k % len(chords)]
        tr.add(pad(notes, d + 2.0, attack=1.6, release=2.0, bright=bright), t, 0.5 * gain)
        tr.add(sub(notes[0] / 2 if notes[0] > 70 else notes[0], d + 1.0), t, 0.35 * gain)
        if arp > 0:
            seq = notes[1:] + [notes[2] * 2]
            j = 0
            at = t
            while at < t + d - 0.05:
                f = seq[(j * 3 + (j // 4)) % len(seq)]
                if f < 180:
                    f *= 2
                vel = 0.55 + 0.45 * rng.random()
                x = epiano(f, 2.2, vel) if inst == "epiano" else pluck(f, 1.4, vel)
                tr.add(x, at + rng.uniform(-0.01, 0.01), 0.55 * gain * arp_gain, pan=rng.uniform(-0.4, 0.4))
                at += arp
                j += 1
        if pulse > 0:
            per = 60 / pulse
            at = t
            while at < t + d:
                tr.add(heartbeat(0.5), at, 0.6 * gain)
                frac = (at - a) / max(1, b - a)
                at += per / (1 + (pulse_accel - 1) * frac)
        t += d
        k += 1


def fade_region(x, a, b, fade_=0.8):
    """Fade music to silence between a and b (seconds), with fades at the edges."""
    n = len(x)
    g = np.ones(n)
    ia, ib = int(a * SR), int(b * SR)
    fa = int(fade_ * SR)
    g[max(0, ia - fa):ia] = np.linspace(1, 0, min(fa, ia))
    g[ia:ib] = 0
    g[ib:min(n, ib + fa)] = np.linspace(0, 1, min(fa, n - ib))
    return x * g


def build_music(dur):
    tr = Track(dur)
    T = scene_t
    cues = [
        (0.0, T("grumble"), "mystery", dict(arp=0.75, gain=0.9, bright=0.3)),
        (T("grumble"), T("bread"), "curious", dict(arp=0.5, gain=0.85)),
        (T("bread"), T("breadclimb"), "tense", dict(arp=0.45, gain=0.85, pulse=56)),
        (T("breadclimb"), T("wheelbarrow"), "tense", dict(arp=0.25, gain=1.0, pulse=80, pulse_accel=1.6)),
        (T("wheelbarrow"), T("island"), "tense", dict(arp=0.5, gain=0.8)),
        (T("island"), T("atoms"), "curious", dict(arp=0.36, gain=0.85, inst="pluck", bright=0.5)),
        (T("atoms"), T("dial"), "mystery", dict(arp=0.45, gain=0.85, bright=0.5)),
        (T("dial"), T("ratchet"), "tense", dict(arp=0.3, gain=0.95, pulse=70, pulse_accel=1.8)),
        (T("ratchet"), T("versus"), "mystery", dict(arp=0.6, gain=0.8)),
        (T("versus"), T("chain"), "curious", dict(arp=0.45, gain=0.8, inst="pluck")),
        (T("chain"), T("doors"), "tense", dict(arp=0.35, gain=0.85, pulse=64, pulse_accel=1.4)),
        (T("doors"), T("keynes"), "mystery", dict(arp=0.6, gain=0.8)),
        (T("keynes"), T("hyper"), "dark", dict(arp=0.0, gain=0.7, bright=0.2)),
        (T("hyper"), T("catch"), "dark", dict(arp=0.5, gain=0.9, pulse=60)),
        (T("catch"), T("banknote"), "warm", dict(arp=0.6, gain=0.8)),
        (T("banknote"), T("recap"), "mystery", dict(arp=0.5, gain=0.85, bright=0.5)),
        (T("recap"), T("ending"), "warm", dict(arp=0.42, gain=0.85, inst="pluck", bright=0.5)),
        (T("ending"), dur, "warm", dict(arp=0.7, gain=0.85, bright=0.5)),
    ]
    for a, b, mood, kw in cues:
        music_cue(tr, a, b + 0.6, mood, **kw)
    # final resolving chord under the end card
    end_at = T("ending", 4)
    for f in ch("F2", "C3", "A3", "C4", "E4", "A4"):
        tr.add(epiano(f, 6.0, 0.8), end_at, 0.5)
    L, R = tr.L, tr.R
    # crossfade-ish smoothing: gentle lowpass to keep it soft
    L, R = lp(L, 7000), lp(R, 7000)
    # silences for impact
    for a, b in ((T("backwards", 3) - 0.35, T("backwards", 3) + 1.0),
                 (T("keynes", 2) - 0.1, T("keynes", 2) + 1.4),
                 (T("moneydebt", 4, "default") - 0.6, T("moneydebt", 4, "default") + 1.6)):
        L, R = fade_region(L, a, b, 0.5), fade_region(R, a, b, 0.5)
    n = int(dur * SR)
    m = np.stack([L[:n], R[:n]], axis=1)
    fo = int(3.0 * SR)
    m[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return m


# ------------------------------------------------------------------ sfx timeline
def build_sfx(dur):
    tr = Track(dur)
    T = scene_t
    S = {s.id: s for s in SCENES}

    def at(sid, line, word=None, nth=0, off=0.0):
        return T(sid, line, word, nth) + off

    # scene transitions: soft whooshes
    for s in SCENES[1:]:
        tr.add(whoosh(0.7, True, 0.07), s.start - 0.35, pan=rng.uniform(-0.3, 0.3))
    # cold open
    tr.add(sparkle(0.12), at("mattress", 0, off=0.2))
    tr.add(slam(0.15), at("mattress", 1, "mattress"))
    c2, c3 = at("mattress", 2), at("mattress", 3)
    k = c2 + 0.2
    while k < c3 + 0.6:
        tr.add(tick(0.12), k)
        k += 0.12
    tr.add(pop(500, 0.18), at("mattress", 3, off=0.2))
    tr.add(glide(2.4, 500, 160, 0.06), at("mattress", 4, "buys"))
    tr.add(hit(0.35), at("mattress", 5, "ninety"))
    tr.add(dissolve(2.4, 0.22), at("mattress", 5, "evaporated", off=-0.3))
    for w in ("thief", "bank", "bill"):
        tr.add(scribble(0.16), at("nothief", 0, w, off=0.35))
    tr.add(glide(4.0, 700, 180, 0.05), at("nothief", 1, off=0.6))
    for w in ("credit", "loans", "mortgages", "national"):
        tr.add(pop(650, 0.16), at("debtfear", 1, w, off=-0.2))
    tr.add(geiger(3.0, 25, 25, 0.06), at("debtfear", 1, "national"))
    tr.add(hit(0.25), at("debtfear", 2))
    tr.add(slam(0.18), at("backwards", 1, "terrifying", off=0.1))
    for w in ("statement", "signature"):
        tr.add(scribble(0.15), at("backwards", 2, w, off=0.3))
    tr.add(riser(1.6, 0.12), at("backwards", 3) - 1.7)
    tr.add(hit(0.55), at("backwards", 3, off=-0.1))
    # intro
    tu = at("grumble", 0, "up")
    for k in range(3):
        tr.add(click(0.25), tu + k * 0.45)
    for i in range(3):
        tr.add(pop(520 + i * 120, 0.12), at("questions", i))
    for w in ("island", "ruler", "curve"):
        tr.add(pop(600, 0.14), at("promise", 0, w, off=-0.3))
    # Berlin
    tr.add(pop(700, 0.16), at("bread", 0, "cost", off=-0.2))
    tr.add(press(at("bread", 5) - at("bread", 3), 3.0, 0.11, 2.4), at("bread", 3, off=0.2))
    tr.add(riser(at("breadclimb", 2, "billion") - at("breadclimb", 0), 0.13), at("breadclimb", 0))
    tr.add(hit(0.3), at("breadclimb", 2, "billion"))
    k = at("wheelbarrow", 0)
    while k < at("wheelbarrow", 1):
        tr.add(tick(0.08), k)
        k += 0.25
    tr.add(geiger(2.0, 30, 30, 0.05), at("wheelbarrow", 2, "now"))
    tr.add(whoosh(0.9, False, 0.18), at("savers", 2, "vanished", off=-0.1))
    tr.add(dissolve(1.5, 0.15), at("savers", 2, "vanished"))
    tr.add(crack(0.25), at("legacy", 0, "historians"))
    tr.add(pop(500, 0.15), at("legacy", 2, "where", off=-0.2))
    # island
    tr.add(coins(14, 1.2, 0.08), at("island", 1, "coins", off=-0.2))
    tr.add(sparkle(0.1), at("island", 3, "creates"))
    tr.add(coins(18, 1.4, 0.09), at("island", 3, "another"))
    tr.add(pop(800, 0.15), at("island", 5, "rises", off=-0.2))
    tr.add(glide(2.0, 400, 300, 0.05), at("ruler", 2, off=0.4))
    tr.add(click(0.35), at("subscribe", 1, "subscribing", off=0.1))
    tr.add(bell(1318.5, 2.0, 0.18), at("subscribe", 1, "notifications"))
    # half-life
    tr.add(geiger(at("atoms", 2) - at("atoms", 1, "decay"), 16, 1.5, 0.13), at("atoms", 1, "decay", off=-0.2))
    for w, line in (("thirty", 2),):
        tr.add(pop(600, 0.13), at("decay", line, w))
    tr.add(pop(700, 0.12), at("decay", 4, off=0.6))
    tr.add(pop(800, 0.12), at("decay", 5, off=0.6))
    for line, w in ((1, "doubled"), (2, "doubled"), (3, "fifteen")):
        tr.add(whoosh(0.8, True, 0.14), at("dial", line, w, off=-0.8))
        tr.add(slam(0.14), at("dial", line, w, off=-0.05))
    tr.add(dissolve(2.4, 0.22), at("dial", 5, "evaporating", off=-0.4))
    k = at("ratchet", 3)
    while k < scene_end("ratchet") - 0.3:
        tr.add(click(0.3), k)
        tr.add(tick(0.15, 1800), k + 0.02)
        k += 0.7
    # versus
    tr.add(hit(0.3), at("versus", 0, "scare"))
    tr.add(scribble(0.14), at("round1", 2, "letter"))
    tr.add(slam(0.12), at("round2", 1, "signed"))
    tr.add(hit(0.25), at("round3", 7, "minus", off=-0.1))
    tr.add(coins(10, 1.0, 0.06), at("round3", 5))
    # chain reaction: pops per generation
    s = S["chain"]
    t0 = s.start + s.c(1) + 0.3
    for g in range(4):
        for i in range(2 ** g):
            tr.add(pop(500 + g * 140 + i * 15, 0.08), t0 + g * 1.05 + i * 0.02, pan=rng.uniform(-0.5, 0.5))
    tr.add(hit(0.25), at("seventies", 0, "fifteen"))
    tr.add(slam(0.12), at("seventies", 1, "raised"))
    # doors
    tr.add(riser(2.0, 0.1), at("doors", 4, "shrink", off=-2.2))
    tr.add(hit(0.25), at("doors", 4, "shrink", off=-0.2))
    tr.add(hit(0.3), at("keynes", 2))
    tr.add(press(2.5, 6, 0.08), at("hyper", 2, "printed", off=-0.5))
    tr.add(whoosh(1.4, True, 0.1), at("hyper", 3, off=0.4))
    tr.add(riser(1.4, 0.1), at("hyper", 4, "spread", off=-1.0))
    tr.add(hit(0.25), at("hyper", 5, "everybody", off=-0.2))
    tr.add(slam(0.15), at("catch", 0))
    tr.add(hit(0.25), at("deflation", 3, "nightmare", off=-0.2))
    tr.add(sparkle(0.16), at("banknote", 0))
    tr.add(whoosh(1.2, True, 0.1), at("banknote", 1, "look", off=-0.4))
    tr.add(hit(0.3), at("banknote", 3, "debt", off=-0.2))
    tr.add(slam(0.3), at("moneydebt", 3, "headlines", off=-0.4))
    tr.add(crack(0.25), at("moneydebt", 2, "breaks", off=-0.6))
    tr.add(riser(2.5, 0.12), at("moneydebt", 4, "default", off=-2.6))
    tr.add(hit(0.45), at("moneydebt", 4, "default", off=-0.25))
    for i in range(1, 9):
        tr.add(pop(600, 0.08), at("recap", i, off=-0.25))
    tr.add(sparkle(0.14), at("ending", 4))
    tr.add(click(0.3), at("ending", 4, "see", off=-0.3))
    n = int(dur * SR)
    return np.stack([tr.L[:n], tr.R[:n]], axis=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default=os.path.join(HERE, "build", "voice.wav"))
    ap.add_argument("--out", default=os.path.join(HERE, "build", "mix.wav"))
    a = ap.parse_args()
    sr, v = wavfile.read(a.voice)
    v = v.astype(np.float64)
    if v.ndim > 1:
        v = v.mean(axis=1)
    g = math.gcd(SR, sr)
    v = signal.resample_poly(v, SR // g, sr // g)
    dur = len(v) / SR
    music = build_music(dur)
    sfx = build_sfx(dur)
    n = len(v)
    music, sfx = music[:n], sfx[:n]
    # ducking envelope from the voice
    win = int(0.05 * SR)
    e = np.sqrt(np.convolve(v ** 2, np.ones(win) / win, mode="same"))
    e = e / (np.percentile(e[e > 1e-4], 95) + 1e-9)
    e = np.clip(e, 0, 1)
    # smooth attack/release
    b_, a_ = signal.butter(1, 2.0 / (SR / 2))
    e = signal.filtfilt(b_, a_, e)
    e = np.clip(e * 1.6, 0, 1)
    duck = 1.0 - 0.45 * e
    vr = np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2))
    mr = np.sqrt(np.mean(music ** 2)) + 1e-9
    music *= (vr * 0.27) / mr
    music *= duck[:, None]
    mix = np.stack([v, v], axis=1) * 1.0 + music + sfx * 0.9
    peak = np.abs(mix).max()
    mix = mix / peak * 0.95
    wavfile.write(a.out, SR, (mix * 32767).astype(np.int16))
    wavfile.write(os.path.join(os.path.dirname(a.out), "music_only.wav"), SR,
                  (np.clip(music / peak * 0.95, -1, 1) * 32767).astype(np.int16))
    print("wrote", a.out, dur)


if __name__ == "__main__":
    main()
