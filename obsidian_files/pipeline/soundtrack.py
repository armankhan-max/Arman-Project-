"""Original synthesized score + sound design for an OBSIDIAN FILES episode.

Usage: python soundtrack.py <episode_dir>   -> <episode_dir>/mix.wav (voice + music + sfx, ducked)

Score: low dark drones in a minor key that change per chapter, a slow sub pulse under tense
chapters, sparse "piano" motif notes, airy high texture. Music ducks ~9 dB under the narrator.
SFX are keyed to the same timings the renderer uses (stat counts, typewriter, stamps, map pings).
"""
import glob
import importlib.util
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy import signal

SR = 48000
rng = np.random.default_rng(7)


def tt(d):
    return np.arange(int(d * SR)) / SR


def lp(x, f, o=2):
    b, a = signal.butter(o, min(f / (SR / 2), 0.99), "low")
    return signal.lfilter(b, a, x)


def hp(x, f, o=2):
    b, a = signal.butter(o, f / (SR / 2), "high")
    return signal.lfilter(b, a, x)


def bp(x, f1, f2, o=2):
    b, a = signal.butter(o, [f1 / (SR / 2), min(f2 / (SR / 2), 0.99)], "band")
    return signal.lfilter(b, a, x)


def noise(d):
    return rng.standard_normal(int(d * SR))


def midi(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def add(buf, at, x, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= buf.shape[0] or i + len(x) <= 0:
        return
    j = min(buf.shape[0], i + len(x))
    x = x[: j - i] * g
    buf[i:j, 0] += x * (1 - max(0, pan))
    buf[i:j, 1] += x * (1 + min(0, pan))


# ------------------------------------------------------------------ instruments
def drone(freqs, d, bright=600):
    t = tt(d)
    x = np.zeros(len(t))
    for f in freqs:
        for det in (-0.12, 0.0, 0.13):
            ph = rng.random() * 6.28
            x += signal.sawtooth(2 * np.pi * f * (1 + det / 100) * t + ph) * 0.3
    x = lp(x, bright, 2)
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * t + rng.random() * 6)
    return x * lfo / max(1, len(freqs))


def sub_pulse(d, bpm=64, f=41.2):
    out = np.zeros(int(d * SR))
    beat = 60 / bpm
    k = 0.0
    while k < d - 0.6:
        n = int(0.6 * SR)
        tk = tt(0.6)
        fk = f * (1 + 0.8 * np.exp(-tk * 30))
        hit = np.sin(2 * np.pi * np.cumsum(fk) / SR) * np.exp(-tk * 6)
        i = int(k * SR)
        out[i:i + n] += hit[: len(out[i:i + n])]
        k += beat
    return out


def piano(f, d=3.5):
    t = tt(d)
    x = sum(np.sin(2 * np.pi * f * h * t) * (0.6 / h ** 1.6) * np.exp(-t * (1.4 + h * 0.5)) for h in (1, 2, 3, 4))
    return x * (1 - np.exp(-t * 300))


def air(d):
    x = bp(noise(d), 3000, 9000) * 0.05
    return x * (0.6 + 0.4 * np.sin(2 * np.pi * 0.05 * tt(d)))


# ------------------------------------------------------------------ sfx
def whoosh(d=0.7, up=True, g=1.0):
    t = tt(d)
    x = noise(d)
    out = np.zeros_like(x)
    seg = 256
    for s in range(0, len(x), seg):
        u = s / len(x)
        fc = 300 + 3500 * (u if up else 1 - u)
        out[s:s + seg] = bp(x[max(0, s - 512):s + seg], fc * 0.7, fc * 1.4)[-len(x[s:s + seg]):]
    e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return out * e * 0.5 * g


def boom(g=1.0, d=3.0):
    t = tt(d)
    f = 30 + 50 * np.exp(-t * 4)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.3)
    x += lp(noise(d), 180) * np.exp(-t * 2.5) * 0.6
    return x * g


def hit(g=1.0):
    d = 1.4
    t = tt(d)
    x = np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t * 18)) / SR) * np.exp(-t * 4)
    x += bp(noise(d), 200, 2500) * np.exp(-t * 14) * 0.4
    return x * g


def tick(g=1.0, f=2400):
    d = 0.05
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) * 0.5 + hp(noise(d), 3000) * 0.5) * np.exp(-t * 120) * g


def blip(g=1.0, f=1200):
    d = 0.25
    t = tt(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 18) * g


def typekey(g=1.0):
    d = 0.06
    t = tt(d)
    return (bp(noise(d), 1500, 6000) * np.exp(-t * 90) + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60) * 0.5) * g


def stamp(g=1.0):
    d = 0.6
    t = tt(d)
    return (lp(noise(d), 900) * np.exp(-t * 25) * 1.4 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 18)) * g


def paper(g=1.0):
    d = 0.5
    t = tt(d)
    return bp(noise(d), 1500, 7000) * np.sin(np.pi * t / d) ** 2 * 0.5 * g


def riser(d=2.0, g=1.0):
    t = tt(d)
    x = bp(noise(d), 500, 6000) * (t / d) ** 2
    s = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / d) ** 2) / SR) * (t / d) ** 3 * 0.25
    return (x + s) * g * 0.5


def zap(g=1.0):
    d = 0.8
    t = tt(d)
    return (hp(noise(d), 2000) * np.exp(-t * 9) + np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 20) * 0.3) * g


def rumble(d=5.0, g=1.0):
    t = tt(d)
    return lp(noise(d), 90) * 4 * np.exp(-t * 0.6) * np.minimum(1, t * 8) * g


# ------------------------------------------------------------------ build
CHAPTER_KEYS = [  # (root midi, chord intervals, pulse?) per chapter index (0 = cold open)
    (38, (0, 7, 15), True), (38, (0, 7, 12, 15), False), (41, (0, 7, 15), False), (36, (0, 7, 15, 19), True),
    (40, (0, 7, 15), False), (35, (0, 7, 12, 15), True), (38, (0, 3, 7), False), (37, (0, 7, 15), True),
    (34, (0, 7, 13), True), (38, (0, 7, 15), False), (36, (0, 7, 12, 15), True), (38, (0, 7, 15), False),
]
MOTIF = [0, 3, 7, 5, 3, 10, 7, 2]


def load_script(ep):
    path = sorted(glob.glob(os.path.join(ep, "script_*.py")))[0]
    spec = importlib.util.spec_from_file_location("s", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    ep = sys.argv[1]
    m = load_script(ep)
    tl = json.load(open(os.path.join(ep, "timeline.json")))
    dur = tl["duration"]
    beats = tl["beats"]
    N = int((dur + 1) * SR)
    music = np.zeros((N, 2))
    sfx = np.zeros((N, 2))
    starts = [0.0 if i == 0 else b["start"] for i, b in enumerate(beats)]
    ends = starts[1:] + [dur]
    shots = [b[1] for b in m.BEATS]

    # chapter boundaries = chapter cards
    bounds = [0.0]
    for i, sh in enumerate(shots):
        if any(e["k"] == "chapter" for e in sh["fg"]):
            bounds.append(starts[i])
    bounds.append(dur)
    for ci in range(len(bounds) - 1):
        a, b = bounds[ci], bounds[ci + 1]
        d = b - a + 3.0
        root, iv, pulse = CHAPTER_KEYS[ci % len(CHAPTER_KEYS)]
        fr = [midi(root + k) for k in iv]
        x = drone(fr, d, bright=500 + 150 * (ci % 3)) * env(int(d * SR), 2.5, 3.0)
        add(music, a, x, 0.22, -0.15)
        add(music, a, drone([f * 2 for f in fr[:2]], d, 900) * env(int(d * SR), 4, 3), 0.07, 0.25)
        add(music, a, air(d) * env(int(d * SR), 3, 3), 0.8)
        if pulse:
            add(music, a + 2.0, sub_pulse(d - 3, 60 + ci % 3 * 4, midi(root - 12)) * env(int((d - 3) * SR), 3, 3), 0.3)
        # sparse motif notes
        k = a + 4.0
        j = 0
        while k < b - 4:
            note = midi(root + 24 + MOTIF[(j + ci) % len(MOTIF)])
            add(music, k, piano(note), 0.08, (j % 3 - 1) * 0.4)
            j += 1
            k += 3.2 if j % 4 else 6.4

    # --------------------------------------------------- sfx by shot
    for i, sh in enumerate(shots):
        st, en = starts[i], ends[i]
        sd = en - st
        if i > 0:
            add(sfx, st - 0.25, whoosh(0.7, True), 0.10, rng.uniform(-0.5, 0.5))
        bg = sh["bg"]
        if isinstance(bg, (list, tuple)):
            spec = bg[1]
            for k, _ in enumerate(spec.get("marks", [])):
                add(sfx, st + 0.25 + k * 0.25, blip(1, 900 + 150 * k), 0.12)
            for k, _ in enumerate(spec.get("routes", [])):
                add(sfx, st + 0.5 + k * 0.6, riser(1.8), 0.10)
            if spec.get("flash"):
                add(sfx, st + 1.2, zap(), 0.35)
                add(sfx, st + 1.65, zap(), 0.3)
        for e in sh["fg"]:
            k = e["k"]
            if k == "chapter":
                add(sfx, st - 1.6, riser(1.7), 0.25)
                add(sfx, st + 0.05, boom(), 0.55)
                add(sfx, st + 0.05, hit(), 0.25)
            elif k == "title":
                add(sfx, st, boom(d=4), 0.7)
                add(sfx, st + 0.4, hit(), 0.3)
            elif k == "stat":
                add(sfx, st + 0.15, hit(), 0.22)
                if any(ch.isdigit() for ch in e["num"]):
                    for q in range(14):
                        add(sfx, st + 0.2 + 1.3 * (1 - (1 - q / 14) ** 0.5), tick(1, 2000 + q * 40), 0.05)
            elif k == "quote":
                add(sfx, st + 0.05, paper(), 0.35)
            elif k == "doc":
                add(sfx, st + 0.05, paper(), 0.35)
                nch = sum(len(l) for l in e["lines"])
                for q in range(0, nch, 1):
                    if rng.random() < 0.85:
                        add(sfx, st + 0.5 + q / 38, typekey(), 0.07, rng.uniform(-0.2, 0.2))
                if e.get("stamp"):
                    add(sfx, st + 0.5 + nch / 38 + 0.4, stamp(), 0.5)
            elif k in ("list", "timeline", "compare"):
                n = len(e.get("items", [])) or (len(e.get("litems", [])) + len(e.get("ritems", [])))
                if k == "list":
                    span = max(0.45, min(1.6, (sd * 0.65) / max(n, 1)))
                    times = [0.3 + q * span for q in range(n)]
                elif k == "timeline":
                    span = max(0.9, min(2.4, (sd - 1.5) / max(n, 1)))
                    times = [0.4 + q * span for q in range(n)]
                else:
                    stp = max(1.0, sd * 0.3)
                    times = [0.5 + q * 0.35 for q in range(len(e["litems"]))] + [0.2 + stp + 0.3 + q * 0.35 for q in range(len(e["ritems"]))]
                for q in times:
                    add(sfx, st + q, tick(1, 1700), 0.12)
            elif k == "subscribe":
                add(sfx, st + 2.55, tick(1, 3000), 0.4)
                add(sfx, st + 2.6, blip(1, 1500), 0.2)
            elif k == "depth":
                add(sfx, st + 2.0, whoosh(1.6, False), 0.3)
                add(sfx, st + 3.6, hit(), 0.3)
            elif k == "dial":
                for q in range(4):
                    add(sfx, st + 1.2 + q * 1.1, tick(1, 900), 0.3)
            elif k == "section":
                add(sfx, st + 0.6, whoosh(1.0, False), 0.25)
                add(sfx, st + 2.2, boom(d=5), 0.75)
                add(sfx, st + 2.3, rumble(6), 0.5)
            elif k == "hand":
                for q in range(len(e["lines"])):
                    add(sfx, st + 0.3 + q * max(0.5, (sd * 0.7) / len(e["lines"])), paper(0.5), 0.15)

    # --------------------------------------------------- voice + ducking
    v, vsr = sf.read(os.path.join(ep, "voice.wav"))
    if v.ndim > 1:
        v = v.mean(1)
    v = signal.resample_poly(v, SR, vsr)
    v = v[:N] if len(v) >= N else np.pad(v, (0, N - len(v)))
    envv = np.abs(v)
    win = int(0.25 * SR)
    envv = np.convolve(envv, np.ones(win) / win, mode="same")
    speaking = np.clip(envv / 0.02, 0, 1)
    speaking = lp(speaking, 3)
    duck = 1 - 0.62 * np.clip(speaking, 0, 1)   # about -8.5 dB under speech
    music *= duck[:, None]
    # gentle reverb-ish smear on music
    for dly, g in ((0.031, 0.25), (0.067, 0.18), (0.113, 0.12)):
        d_ = int(dly * SR)
        music[d_:, 0] += music[:-d_, 1] * g
        music[d_:, 1] += music[:-d_, 0] * g
    voice = np.stack([v, v], 1) * 1.0
    mix = voice + music * 0.9 + sfx * 0.9
    mix = np.tanh(mix * 0.95) / 0.95
    sf.write(os.path.join(ep, "mix.wav"), mix.astype(np.float32), SR)
    sf.write(os.path.join(ep, "music_sfx_stem.wav"), (music * 0.9 + sfx * 0.9).astype(np.float32), SR)
    print("wrote mix.wav", dur)


if __name__ == "__main__":
    main()
