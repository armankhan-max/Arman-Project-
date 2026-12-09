"""Music + SFX mix for 'The Deadliest Money Ever Printed'.

Music: chord pads / arps by mood per section, with a driving beat under the countdown.
SFX: generated from the same EVENTS list the picture uses (camera shakes, flashes), so sound and picture hit together.
Writes build/mix.wav (voice + music + sfx, peak-normalised; loudness is set at mux time).
"""
import argparse
import importlib.util
import math
import os
import sys

import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
INF = os.path.join(HERE, "..", "inflation")
sys.path.insert(0, HERE)
sys.path.append(INF)
import engine  # noqa: E402

engine.load()
_spec = importlib.util.spec_from_file_location("inf_audio", os.path.join(INF, "audio.py"))
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)
if sys.path and os.path.abspath(sys.path[0]) == os.path.abspath(INF):
    sys.path.pop(0)

SR = A.SR
Track, tt, env, lp, hp, bp, noise = A.Track, A.tt, A.env, A.lp, A.hp, A.bp, A.noise
rng = np.random.default_rng(11)
BY = {s.id: s for s in engine.SCENES}


def T(sid, line=None):
    s = BY[sid]
    return s.start if line is None else s.start + s.c(line)


# ------------------------------------------------------------------ drums
def k_drum(gain=1.0):
    d = 0.42
    t = tt(d)
    f = 45 + 95 * np.exp(-t * 30)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5)
    click_ = hp(noise(0.01), 2500) * np.exp(-tt(0.01) * 400) * 0.25
    body[: len(click_)] += click_
    return body * gain


def snare(gain=1.0):
    d = 0.3
    t = tt(d)
    n = bp(noise(d), 1200, 7000) * np.exp(-t * 20)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 35) * 0.6
    return (n * 0.8 + tone) * gain


def hat(gain=1.0, open_=False):
    d = 0.18 if open_ else 0.05
    t = tt(d)
    return hp(noise(d), 7500) * np.exp(-t * (18 if open_ else 95)) * gain


def drums(tr, a, b, bpm, gain=1.0, kick_on=True, snare_on=True, hats=True, fill=True):
    beat = 60.0 / bpm
    nb = int((b - a) / beat)
    for k in range(nb):
        at = a + k * beat
        g = gain * min(1.0, 0.35 + k / 8)  # fade in over 2 bars
        pos = k % 4
        bar = k // 4
        last_bar = k >= nb - 4
        if kick_on and (pos in (0, 2) or (pos == 3 and bar % 2 == 1)):
            tr.add(k_drum(0.9), at + (beat / 2 if pos == 3 else 0), g)
        if snare_on and pos in (1, 3):
            tr.add(snare(0.45), at, g, pan=0.05)
        if hats:
            for h in range(2):
                tr.add(hat(0.16 if h else 0.24, open_=(h == 1 and pos == 3)), at + h * beat / 2, g,
                       pan=0.25)
        if fill and last_bar and snare_on and pos >= 2:
            for r in range(2):
                tr.add(snare(0.22), at + (r + 0.5) * beat / 2, g, pan=-0.1)


def bassline(tr, a, b, bpm, mood, gain=1.0):
    beat = 60.0 / bpm
    chords = A.MOODS[mood]
    bar = beat * 4
    k = 0
    at = a
    while at < b - beat:
        root = chords[(k // 2) % len(chords)][0]
        while root > 90:
            root /= 2
        while root < 45:
            root *= 2
        for s in (0, 1.5, 2, 3.5):
            st = at + s * beat
            if st >= b:
                break
            d = beat * 0.9
            t = tt(d)
            x = (np.sin(2 * np.pi * root * t) + 0.3 * np.sin(2 * np.pi * root * 2 * t)) * env(len(t), 0.005, 0.12)
            tr.add(lp(x, 400), st, 0.32 * gain)
        at += bar
        k += 1


# ------------------------------------------------------------------ extra sfx
def glitch_sfx(gain=0.2):
    d = 0.32
    out = np.zeros(int(d * SR))
    i = 0
    while i < len(out):
        seg = int(rng.uniform(0.012, 0.04) * SR)
        kind = rng.integers(0, 3)
        t = tt(seg / SR)
        if kind == 0:
            x = np.sign(np.sin(2 * np.pi * rng.uniform(200, 1800) * t))
        elif kind == 1:
            x = hp(noise(seg / SR), 2000)
        else:
            x = np.zeros(seg)
        x = x[: min(len(x), len(out) - i)]
        out[i:i + len(x)] = x * rng.uniform(0.3, 1.0)
        seg = max(len(x), 1)
        i += seg
    return out * gain


def beep(gain=0.15, f=1000):
    d = 0.14
    t = tt(d)
    return np.sin(2 * np.pi * f * t) * env(len(t), 0.004, 0.03) * gain


def ping(gain=0.2):
    d = 2.2
    t = tt(d)
    x = np.sin(2 * np.pi * 1480 * t) * np.exp(-t * 3.2) + 0.3 * np.sin(2 * np.pi * 2960 * t) * np.exp(-t * 6)
    x = x * env(len(t), 0.003, 0.2)
    echo = np.zeros_like(x)
    j = int(0.28 * SR)
    echo[j:] = x[:-j] * 0.35
    return (x + echo) * gain


def ticks(d, gain=0.22, rate0=6.0, rate1=14.0):
    out = np.zeros(int((d + 0.1) * SR))
    t = 0.0
    k = 0
    while t < d:
        c = A.tick(1.0, 3600 if k % 2 else 2600)
        j = int(t * SR)
        out[j:j + len(c)] += c[: len(out) - j]
        t += 1.0 / (rate0 + (rate1 - rate0) * t / max(d, 0.1))
        k += 1
    return out * gain


def screech(d, gain=0.12):
    t = tt(d)
    f = 1400 * (0.35 ** (t / d))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + bp(noise(d), 1500, 5000) * 0.5
    return x * np.sin(np.pi * t / d) * gain


def fire(d, gain=0.1):
    t = tt(d)
    base = lp(noise(d), 900) * 0.4
    out = base * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t))
    for k in range(int(d * 22)):
        c = A.crack(1.0)[: int(0.06 * SR)]
        j = int(rng.uniform(0, d - 0.06) * SR)
        out[j:j + len(c)] += c * rng.uniform(0.1, 0.5)
    return out * env(len(t), 0.3, 0.6) * gain


def flap(d, gain=0.2):
    return A.geiger(d, 34, 6, 1.0) * gain


def down(gain=0.15):
    d = 0.7
    t = tt(d)
    f = 900 * (0.16 ** (t / d))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.5)
    return x * env(len(t), 0.005, 0.1) * gain + A.kick(d, 80, 40, 0.5) * gain


def bell_ding(gain=0.22):
    out = np.zeros(int(2.0 * SR))
    for i, f in enumerate((1318.5, 1760.0)):
        b = A.bell(f, 1.6, 1.0)
        j = int(i * 0.13 * SR)
        out[j:j + len(b)] += b[: len(out) - j]
    return out * gain


def heart(d, gain=0.5):
    out = np.zeros(int((d + 0.7) * SR))
    t = 0.0
    while t < d:
        h = A.heartbeat(1.0)
        j = int(t * SR)
        out[j:j + len(h)] += h[: len(out) - j]
        t += 0.82
    return out * gain


def wind(d, gain=0.08):
    t = tt(d)
    n = noise(d)
    x = bp(n, 250, 1300) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * t + 1)) + hp(n, 3000) * 0.1
    return x * env(len(t), min(0.8, d / 3), min(1.0, d / 3)) * gain


def slide(gain=0.18):
    w = A.whoosh(0.5, False, 1.0)
    c = A.slam(0.4)
    out = np.zeros(len(w) + len(c))
    out[: len(w)] += w
    out[int(0.42 * SR):int(0.42 * SR) + len(c)] += c
    return out * gain


def bubbles(d, gain=0.1):
    out = np.zeros(int((d + 0.2) * SR))
    for k in range(int(d * 16)):
        f = rng.uniform(300, 900)
        p = A.pop(f, 1.0)
        j = int(rng.uniform(0, d) * SR)
        out[j:j + len(p)] += p[: len(out) - j] * rng.uniform(0.3, 1.0)
    return out * gain


def flutter(d, gain=0.09):
    t = tt(d)
    x = bp(noise(d), 1800, 6500) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t + 3 * np.sin(2 * np.pi * 1.3 * t))))
    return x * env(len(t), 0.1, 0.5) * gain


def crumple(gain=0.25):
    out = np.zeros(int(0.8 * SR))
    for k in range(3):
        c = A.crack(1.0)
        j = int(k * 0.16 * SR)
        out[j:j + len(c)] += c[: len(out) - j]
    return out * gain


def boom(gain=0.55):
    h = A.hit(1.0)
    s = A.slam(0.5)
    h[: len(s)] += s
    return h * gain


def flashcut(gain=0.25):
    s = A.slam(0.6)
    n = hp(noise(0.25), 2500) * np.exp(-tt(0.25) * 14) * 0.5
    s[: len(n)] += n
    return s * gain


def stamp_sfx(gain=0.35):
    s = A.slam(0.9)
    k = A.kick(0.3, 140, 60, 0.6)
    s[: len(k)] += k
    return s * gain


# ------------------------------------------------------------------ sfx from events
def build_sfx(dur):
    tr = Track(dur)
    ev = engine.EVENTS

    def next_hit(t, within=4.0):
        for te, k, _ in ev:
            if t + 0.2 < te <= t + within and k in ("hit", "slam", "boom", "stamp"):
                return te
        return None

    for t, kind, s in ev:
        pan = float(rng.uniform(-0.2, 0.2))
        if kind == "hit":
            tr.add(A.hit(0.42 * s), t - 0.02)
        elif kind == "slam":
            tr.add(A.slam(0.38 * s), t - 0.02, pan=pan)
        elif kind == "boom":
            tr.add(boom(0.5 * s), t - 0.02)
        elif kind == "pop":
            tr.add(A.pop(float(rng.uniform(620, 980)), 0.2 * s), t - 0.01, pan=pan)
        elif kind == "riser":
            nh = next_hit(t)
            d = max(0.8, (nh - t) if nh else 1.6)
            tr.add(A.riser(d, 0.17), t)
        elif kind == "glitch":
            tr.add(glitch_sfx(0.16 * s), t, pan=pan)
        elif kind == "beep":
            tr.add(beep(0.14 * s), t)
        elif kind == "whoosh":
            tr.add(A.whoosh(0.65, True, 0.2 * s), t - 0.32, pan=pan)
        elif kind == "flashcut":
            tr.add(flashcut(0.28 * s), t - 0.02)
        elif kind == "ticks":
            nh = next_hit(t)
            d = s if s != 1.0 else ((nh - t) if nh else 1.0)
            tr.add(ticks(max(0.3, min(d, 4.0)), 0.2), t)
        elif kind == "stamp":
            tr.add(stamp_sfx(0.36 * s), t - 0.02)
        elif kind == "tick":
            tr.add(A.tick(0.3 * s), t)
        elif kind == "screech":
            tr.add(screech(max(0.4, s), 0.12), t)
        elif kind == "coins":
            tr.add(A.coins(12, 1.0, 0.2 * s), t, pan=pan)
        elif kind == "press":
            tr.add(A.press(max(0.5, s), 4.0, 0.14, 2.2), t)
        elif kind == "crack":
            tr.add(A.crack(0.32 * s), t, pan=pan)
        elif kind == "sparkle":
            tr.add(A.sparkle(0.17 * s), t, pan=pan)
        elif kind == "dissolve":
            tr.add(A.dissolve(2.0, 0.22 * s), t)
        elif kind == "ping":
            tr.add(ping(0.15 * s), t, pan=pan)
        elif kind == "fire":
            tr.add(fire(max(0.6, s), 0.1), t)
        elif kind == "flap":
            tr.add(flap(max(0.4, s), 0.2), t, pan=0.1)
        elif kind == "down":
            tr.add(down(0.16 * s), t)
        elif kind == "blip":
            tr.add(A.pop(1250, 0.13 * s), t, pan=pan)
        elif kind == "click":
            tr.add(A.click(0.32 * s), t)
        elif kind == "bell":
            tr.add(bell_ding(0.22 * s), t, pan=0.2)
        elif kind == "heart":
            tr.add(heart(max(0.8, s), 0.45), t)
        elif kind == "wind":
            tr.add(wind(max(1.0, s), 0.09), t)
        elif kind == "slide":
            tr.add(slide(0.2 * s), t - 0.4, pan=pan)
        elif kind == "bubbles":
            tr.add(bubbles(max(0.5, s), 0.1), t)
        elif kind == "flutter":
            tr.add(flutter(max(0.5, s), 0.1), t)
        elif kind == "crumple":
            tr.add(crumple(0.25 * s), t)
        else:
            print("unmapped event", kind)
    n = int(dur * SR)
    return np.stack([tr.L[:n], tr.R[:n]], axis=1)


# ------------------------------------------------------------------ music
def build_music(dur):
    tr = Track(dur)
    beat = Track(dur)
    cues = [
        (0.0, T("still"), "dark", dict(arp=0.5, gain=0.9, bright=0.3, pulse=62, pulse_accel=1.5)),
        (T("still"), T("questions"), "tense", dict(arp=0.36, gain=0.85, inst="pluck")),
        (T("questions"), T("halflife"), "tense", dict(arp=0.3, gain=0.9, pulse=72, pulse_accel=1.4)),
        (T("halflife"), T("rules"), "mystery", dict(arp=0.42, gain=0.85, inst="pluck", bright=0.5)),
        (T("rules"), T("china"), "curious", dict(arp=0.3, gain=0.9, inst="pluck", bright=0.5)),
        (T("china"), T("greece"), "tense", dict(arp=0.3125, gain=0.8, inst="pluck")),
        (T("greece"), T("germany"), "mystery", dict(arp=0.3125, gain=0.8, inst="pluck")),
        (T("germany"), T("feedback"), "dark", dict(arp=0.3125, gain=0.85, inst="pluck")),
        (T("feedback"), T("loop"), "tense", dict(arp=0.0, gain=0.75, bright=0.2)),
        (T("loop"), T("subscribe"), "dark", dict(arp=0.3, gain=0.85, pulse=70, pulse_accel=1.9)),
        (T("subscribe"), T("yugo"), "warm", dict(arp=0.45, gain=0.8, inst="pluck", bright=0.5)),
        (T("yugo"), T("zim"), "tense", dict(arp=0.3, gain=0.8, inst="pluck")),
        (T("zim"), T("hungary"), "mystery", dict(arp=0.3, gain=0.85, inst="pluck")),
        (T("hungary"), T("catch"), "dark", dict(arp=0.288, gain=0.9, inst="pluck", bright=0.5)),
        (T("catch"), T("twist"), "warm", dict(arp=0.55, gain=0.8)),
        (T("twist"), T("recap"), "mystery", dict(arp=0.4, gain=0.85, pulse=66, pulse_accel=1.3)),
        (T("recap"), T("ending"), "curious", dict(arp=0.3, gain=0.85, inst="pluck", bright=0.5)),
        (T("ending"), dur, "warm", dict(arp=0.65, gain=0.85, bright=0.5)),
    ]
    for a, b, mood, kw in cues:
        A.music_cue(tr, a, b + 0.6, mood, **kw)
    # driving beat under the countdown and the big middle sections
    beats = [
        (T("rules", 0) + 2.0, T("china"), 96, "curious", 0.6, dict(snare_on=False)),
        (T("china"), T("feedback"), 96, None, 1.0, {}),
        (T("loop", 1), T("subscribe"), 100, "dark", 0.9, {}),
        (T("yugo"), T("hungary"), 100, None, 1.0, {}),
        (T("hungary"), T("catch") - 0.5, 104, None, 1.1, {}),
        (T("recap", 1), T("ending"), 96, "curious", 0.7, dict(snare_on=False)),
    ]
    for a, b, bpm, mood, g, kw in beats:
        drums(beat, a, b, bpm, g, **kw)
        bassline(beat, a, b, bpm, mood or "tense", g)
    L = lp(tr.L, 7500) + beat.L * 0.9
    R = lp(tr.R, 7500) + beat.R * 0.9
    # final resolving chord under the end card
    end_at = T("ending", 4)
    fin = Track(dur)
    for f in A.ch("F2", "C3", "A3", "C4", "E4", "A4"):
        fin.add(A.epiano(f, 6.0, 0.8), end_at, 0.5)
    L, R = L + fin.L, R + fin.R
    # silences for impact (drops right before the biggest reveals)
    hs = BY["hungary"]
    zs = BY["zim"]
    gaps = [(T("hungary") - 0.45, T("hungary") + 1.1),
            (hs.start + hs.w(4, "fifteen") - 0.7, hs.start + hs.w(4, "fifteen") + 0.05),
            (zs.start + zs.w(2, "sextillion") - 0.6, zs.start + zs.w(2, "sextillion") + 0.05),
            (T("twist", 1) + 7.0, T("twist", 1) + 7.0)]
    for a, b in gaps[:3]:
        L, R = A.fade_region(L, a, b, 0.35), A.fade_region(R, a, b, 0.35)
    n = int(dur * SR)
    m = np.stack([L[:n], R[:n]], axis=1)
    fo = int(3.0 * SR)
    m[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default=os.path.join(HERE, "build", "voice.wav"))
    ap.add_argument("--out", default=os.path.join(HERE, "build", "mix.wav"))
    a = ap.parse_args()
    sr, v = wavfile.read(a.voice)
    v = v.astype(np.float64)
    if v.ndim > 1:
        v = v.mean(axis=1)
    if np.abs(v).max() > 2:
        v /= 32768.0
    g = math.gcd(SR, sr)
    v = signal.resample_poly(v, SR // g, sr // g)
    dur = len(v) / SR
    music = build_music(dur)
    sfx = build_sfx(dur)
    n = len(v)
    music, sfx = music[:n], sfx[:n]
    win = int(0.05 * SR)
    e = np.sqrt(np.convolve(v ** 2, np.ones(win) / win, mode="same"))
    e = e / (np.percentile(e[e > 1e-4], 95) + 1e-9)
    e = np.clip(e, 0, 1)
    b_, a_ = signal.butter(1, 2.0 / (SR / 2))
    e = signal.filtfilt(b_, a_, e)
    e = np.clip(e * 1.6, 0, 1)
    duck = 1.0 - 0.42 * e
    vr = np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2))
    mr = np.sqrt(np.mean(music ** 2)) + 1e-9
    music *= (vr * 0.30) / mr
    music *= duck[:, None]
    sr_ = np.sqrt(np.mean(sfx ** 2)) + 1e-9
    print("rms voice %.4f music %.4f sfx %.4f" % (vr, np.sqrt(np.mean(music ** 2)), sr_))
    # soft-limit the music+sfx bus so booms don't force the whole mix down; the voice stays clean
    bus = music + sfx * 0.85
    kn = vr * 3.2
    bus = np.tanh(bus / kn) * kn
    mix = np.stack([v, v], axis=1) + bus
    peak = np.abs(mix).max()
    mix = mix / peak * 0.95
    wavfile.write(a.out, SR, (mix * 32767).astype(np.int16))
    print("wrote", a.out, round(dur, 2))


if __name__ == "__main__":
    main()
