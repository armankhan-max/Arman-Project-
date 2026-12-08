"""Soundtrack for "How Earth Moves": ambient score, subtle SFX, voice mix.

Everything is synthesized (no samples), so the soundtrack is original and royalty-free.
Reuses the small synth toolkit in ../video/audio.py.

Usage:
  python audio_em.py --voice build/voice.wav --out build/mix.wav [--stems build/stems]
"""
import argparse
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "video"))
import audio as A  # noqa: E402

A.SR = 48000                     # synth at the voice's sample rate
SR = A.SR
from audio import (Track, tt, lp, hp, bp, noise, midi, nm, pad, pluck, bell_tone, bass, kick,  # noqa: E402
                   whoosh, pop, click, ding, chime_sparkle, tick, riser, fz, CHORDS, load_audio, envelope)
from scipy.io import wavfile  # noqa: E402

sys.path.insert(0, HERE)
from tl import S, NX, wt, DUR  # noqa: E402

rng = np.random.default_rng(23)


def W(i, word, off=0.0):
    try:
        return wt(i, word) + off
    except KeyError:
        print("  (word not found, using line start)", i, word)
        return S[i] + off


def edge(n, fade):
    t = np.arange(n) / SR
    return np.clip(np.minimum(t / fade, (n / SR - t) / fade), 0, 1)


# ------------------------------------------------------------------ extra sounds
def sub_boom(gain=0.8, dur=3.0):
    t = tt(dur)
    f = 30 + 36 * np.exp(-t * 2.5)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.3)
    return lp(x + 0.25 * lp(noise(dur), 140) * np.exp(-t * 1.8), 220) * gain


def rumble(dur, gain=0.25):
    x = lp(noise(dur), 70) * 3 + 0.35 * np.sin(2 * np.pi * 33 * tt(dur))
    return x * edge(len(x), 0.4) * gain


def soft_whoosh(gain=0.25, dur=0.7, up=True):
    return lp(whoosh(dur, up, 1.0), 5000) * gain


def line_draw(gain=0.2, dur=0.9):
    """Airy rising swish for an axis being drawn."""
    t = tt(dur)
    f = 500 * 2 ** (t / dur * 1.5)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15
    x = bp(noise(dur), 1800, 6500) * 0.5 + tone
    return x * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5 * gain


def soft_pop(f=880, gain=0.18):
    return lp(pop(f, 1.0), 4000) * gain


def glass(f=1760, gain=0.12):
    return bell_tone(f, 2.5) * gain


def space_air(dur, gain=0.05, seed=0):
    """Slowly moving band of filtered noise: the 'sound' of space."""
    r = np.random.default_rng(seed)
    n = r.standard_normal(int(dur * SR))
    seg = SR // 2
    out = np.zeros_like(n)
    ph = r.uniform(0, 6.28)
    for i in range(0, len(n), seg):
        c = 500 + 350 * np.sin(ph + i / SR * 0.11)
        lo = max(0, i - 4096)
        out[i:i + seg] = bp(n[lo:i + seg], c * 0.6, c * 1.6)[i - lo:i - lo + len(n[i:i + seg])]
    return out * edge(len(out), 3.0) * gain


def strike(gain=0.3):
    """Quick marker-scratch for crossing something out."""
    d = 0.35
    t = tt(d)
    x = bp(noise(d), 1200, 5000) * (0.6 + 0.4 * np.sin(2 * np.pi * 38 * t))
    return x * np.sin(np.pi * t / d) * gain


# ------------------------------------------------------------------ score
def amb(tr, a, b, prog, bar=6.0, gain=0.45, bright=0.25, arp=None, arp_gain=0.08, inst="bell", oct_=12,
        bass_g=0.0, pulse=0.0, swell=0.0):
    """Ambient cue: long pads per chord, optional arpeggio, optional soft bass and heartbeat pulse."""
    t, i = a, 0
    while t < b - 0.2:
        ch = prog[i % len(prog)]
        notes = CHORDS[ch]
        g = 1.0 + swell * (t - a) / max(1.0, b - a)
        d = min(bar, b - t)
        tr.add(pad(fz(notes[:4]), d + 3.0, 2.2, 3.0, bright, vib=0.6), t, gain * g)
        if bass_g > 0:
            tr.add(bass(midi(nm(notes[0]) - 12), d * 0.98, 0.6, 1.2), t, bass_g * g)
        if arp:
            step = bar / len(arp)
            for k, idx in enumerate(arp):
                nt = t + k * step + 0.04 * rng.standard_normal()
                if nt >= b - 0.3:
                    break
                if idx is None:
                    continue
                f = midi(nm(notes[idx]) + oct_)
                s = bell_tone(f, 2.4) if inst == "bell" else pluck(f, 1.6, 0.5, 2.4)
                tr.add(s, nt, arp_gain * g * (0.85 + 0.3 * rng.random()), pan=0.35 * np.sin(k * 1.7 + i))
        if pulse > 0:
            beat = bar / 4
            for k in range(4):
                nt = t + k * beat
                if nt < b - 0.1:
                    tr.add(lp(kick(0.45, 70, 38), 180), nt, pulse * g * (1.0 if k % 2 == 0 else 0.55))
        t += bar
        i += 1


def chord_hit(tr, at, ch, gain=0.5, dur=6.0):
    tr.add(pad(fz(CHORDS[ch][:5]), dur, 0.04, dur * 0.85, 0.55), at, gain)
    for k, n in enumerate(CHORDS[ch][2:6]):
        tr.add(bell_tone(midi(nm(n) + 12), 3.0), at + k * 0.05, 0.12)


def gate(x, a, b, fade_in=0.15, fade_out=0.6):
    """Silence the stereo buffer between a and b (ramps at both ends)."""
    n = len(x)
    t = np.arange(n) / SR
    g = np.ones(n)
    g[(t > a) & (t < b)] = 0.0
    r1 = (t > a - fade_in) & (t <= a)
    g[r1] = (a - t[r1]) / fade_in
    r2 = (t >= b) & (t < b + fade_out)
    g[r2] = (t[r2] - b) / fade_out
    return x * g[:, None]


def build_music(dur):
    m = Track(dur)
    # hook: mysterious, building towards the question
    amb(m, 0.0, 52.6, ["Dm", "Bb", "Gm", "A"], bar=6.5, gain=0.42, bright=0.15, arp=[3, 5, 4, None],
        arp_gain=0.06, swell=0.5)
    m.add(pad(fz(["D2", "A2"]), 54.0, 3.0, 2.0, 0.1), 0.0, 0.25)
    m.add(riser(3.6, 1.0), S["h9"] + 4.0, 0.22)
    # axes: light and curious
    amb(m, 52.6, 84.1, ["F", "C", "Dm", "Bb"], bar=4.8, gain=0.32, bright=0.3, arp=[0, 2, 4, 2, 3, 5, 4, 2],
        arp_gain=0.05, inst="pluck")
    # spin: wonder, a gentle pulse during the speed numbers
    amb(m, 84.1, 138.3, ["Dm", "Bb", "F", "C"], bar=6.0, gain=0.4, bright=0.25, arp=[3, 5, 4, 2], arp_gain=0.07)
    amb(m, 138.3, 155.7, ["Bb", "F", "C", "Dm"], bar=4.4, gain=0.42, bright=0.35, arp=[0, 2, 4, 5, 4, 2],
        arp_gain=0.06, inst="pluck", bass_g=0.12, pulse=0.12)
    amb(m, 155.7, 179.9, ["Gm", "Dm", "Bb", "A"], bar=6.0, gain=0.38, bright=0.2, arp=[3, 4], arp_gain=0.06)
    # why we don't feel it: warm storytelling (Galileo's ship)
    t_stop = W("f12", "halt", -0.1)
    amb(m, 179.9, t_stop, ["C", "G", "Am", "F"], bar=5.6, gain=0.36, bright=0.3, arp=[0, 2, 4, 3, 5, 4],
        arp_gain=0.05, inst="pluck")
    amb(m, S["f13"] - 0.3, 272.4, ["Am", "F"], bar=4.0, gain=0.34, bright=0.2, arp=[3, 4], arp_gain=0.05)
    # Foucault: night in the Pantheon
    amb(m, 272.4, 313.4, ["Am", "F", "C", "G"], bar=6.4, gain=0.38, bright=0.15, arp=[3, None, 5, 4],
        arp_gain=0.07)
    # subscribe: light
    amb(m, 313.4, 327.1, ["F", "C"], bar=6.8, gain=0.3, bright=0.3)
    # orbit: pull back, hopeful build
    amb(m, 327.1, 366.4, ["D", "A", "Bm", "G"], bar=5.2, gain=0.4, bright=0.35, arp=[0, 2, 4, 5, 4, 2, 3, 4],
        arp_gain=0.05, inst="pluck", bass_g=0.12, pulse=0.1, swell=0.5)
    amb(m, 366.4, 395.9, ["G", "D", "Em", "Bm"], bar=6.0, gain=0.36, bright=0.25, arp=[3, 5, 4, 2], arp_gain=0.06)
    # tilt and seasons
    amb(m, 395.9, 458.0, ["Em", "C", "G", "D"], bar=6.2, gain=0.36, bright=0.25, arp=[3, 5, 4, 2, 4, 3],
        arp_gain=0.05)
    # combined path: curious
    amb(m, 458.0, 502.2, ["Am", "F", "C", "G"], bar=4.8, gain=0.34, bright=0.3, arp=[0, 2, 4, 2, 3, 5, 4, 2],
        arp_gain=0.05, inst="pluck", bass_g=0.08)
    amb(m, 502.2, 506.5, ["F"], bar=6.0, gain=0.34, bright=0.2, arp=[3, 5, 4], arp_gain=0.08)
    # wobble: very slow, deep
    amb(m, 506.5, 546.4, ["Dm", "Gm", "Bb", "A"], bar=8.0, gain=0.4, bright=0.12, arp=[3, None, 5, None],
        arp_gain=0.07)
    m.add(pad(fz(["D2", "A2"]), 42.0, 4.0, 3.0, 0.1), 505.0, 0.22)
    # galaxy: the big zoom
    m.add(riser(2.0, 1.0), S["g1"] - 0.2, 0.2)
    amb(m, 547.8, 579.8, ["F", "C", "Dm", "Bb"], bar=8.0, gain=0.46, bright=0.35, arp=[3, 5, 4, 2, 4, 5],
        arp_gain=0.07, bass_g=0.1)
    amb(m, 579.8, 607.9, ["Bb", "F", "C", "Dm"], bar=7.0, gain=0.42, bright=0.3, arp=[0, 2, 4, 5, 4, 2],
        arp_gain=0.05, inst="pluck", bass_g=0.1)
    # vectors: building
    amb(m, 607.9, 667.4, ["Dm", "Bb", "F", "A"], bar=5.6, gain=0.38, bright=0.3, arp=[0, 2, 4, 2, 3, 5, 4, 2],
        arp_gain=0.05, inst="pluck", bass_g=0.12, pulse=0.11, swell=0.6)
    chord_hit(m, W("v10", "three hundred", -0.2), "D", 0.45, 9.0)
    amb(m, 674.0, 684.0, ["Bm", "G"], bar=5.0, gain=0.34, bright=0.25)
    # the twist: drop out on "not quite", then sparse, then the big line
    amb(m, 689.7, 729.7, ["Am", "F", "C", "Em"], bar=7.0, gain=0.3, bright=0.12, arp=[3, None, 4, None],
        arp_gain=0.07)
    amb(m, 729.7, 747.3, ["F", "G", "Am", "C"], bar=4.4, gain=0.38, bright=0.3, arp=[0, 2, 4, 5, 4, 2],
        arp_gain=0.05, inst="pluck", bass_g=0.1, swell=0.7)
    chord_hit(m, S["r11"], "D", 0.55, 7.5)
    # recap: hopeful, then a quiet night, then the end card
    amb(m, 753.9, 784.8, ["D", "A", "Bm", "G"], bar=5.4, gain=0.38, bright=0.35, arp=[0, 2, 4, 5, 4, 2, 3, 4],
        arp_gain=0.05, inst="pluck", bass_g=0.1, pulse=0.08)
    amb(m, 784.8, 801.9, ["Bm", "G", "D", "A"], bar=6.0, gain=0.36, bright=0.2, arp=[3, 5, 4, 2], arp_gain=0.07)
    chord_hit(m, S["e9"], "D", 0.45, 10.0)
    x = m.stereo(int(dur * SR))
    x = gate(x, t_stop - 0.05, S["f13"] - 0.4, 0.08, 1.2)
    x = gate(x, W("r2", "not quite", -0.1), 689.4, 0.1, 1.5)
    # final fade
    t = np.arange(len(x)) / SR
    x *= np.clip((dur - t) / 6.0, 0, 1)[:, None]
    return x


# ------------------------------------------------------------------ SFX
SCENE_STARTS = ["a1", "s1", "f1", "p1", "sub", "o1", "t1", "c1", "w1", "g1", "v1", "r1", "e1"]


def build_sfx(dur):
    s = Track(dur)
    # scene changes: soft air whooshes, alternating sides
    for k, i in enumerate(SCENE_STARTS):
        s.add(soft_whoosh(0.22, 0.8, up=k % 2 == 0), S[i] - 0.55, 1.0, pan=-0.3 if k % 2 else 0.3)
    # hook
    s.add(soft_whoosh(0.18, 1.2), 0.3, 1.0)
    s.add(glass(1568, 0.1), W("h2", "million", -0.1), 1.0)
    for k, w in enumerate(["spinning", "circling", "wobbling", "falling"]):
        s.add(soft_pop(700 + 120 * k, 0.16), W("h3", w, -0.05), 1.0, pan=-0.45 + 0.3 * k)
    s.add(sub_boom(0.35, 2.4), S["a1"] - 0.1, 1.0)
    # axes being drawn
    for i, f in (("a2", 1.0), ("a3", 1.2), ("a4", 1.45)):
        s.add(line_draw(0.2, 0.9), S[i] + 0.25, 1.0)
        s.add(soft_pop(660 * f, 0.12), W(i, "call it", 0.2), 1.0)
    s.add(soft_whoosh(0.2, 1.0, up=False), S["a7"] + 0.5, 1.0)
    # spin
    s.add(soft_pop(900, 0.14), W("s3", "here you are", 0.0), 1.0)
    s.add(glass(1318, 0.09), W("s11", "sixteen hundred", -0.1), 1.0)
    for w, f in (("jet", 660), ("sound", 880)):
        s.add(soft_pop(f, 0.12), W("s12", w, -0.05), 1.0)
    s.add(soft_pop(740, 0.12), W("s15", "delhi", 0.0), 1.0, pan=-0.3)
    s.add(soft_pop(820, 0.12), W("s15", "london", 0.0), 1.0, pan=0.3)
    # Galileo's ship
    s.add(soft_whoosh(0.18, 1.4, up=False), S["f3"] + 0.6, 1.0)
    for w in ("push", "brake", "turn"):
        s.add(soft_pop(600, 0.13), W("f6", w, -0.05), 1.0)
    s.add(tick(0.35), W("f10", "scales", 0.1), 1.0)
    # Earth stops
    t_stop = W("f12", "halt", -0.1)
    s.add(sub_boom(0.9, 3.5), t_stop, 1.0)
    s.add(rumble(3.2, 0.5), t_stop - 0.05, 1.0)
    s.add(whoosh(1.6, True, 0.35), t_stop + 0.2, 1.0, pan=0.6)
    s.add(soft_whoosh(0.2, 1.2, up=False), S["f13"] - 0.2, 1.0)
    # Foucault
    s.add(glass(1046, 0.1), W("p2", "eighteen fifty", 0.0), 1.0)
    s.add(soft_whoosh(0.16, 1.4), S["p5"] + 0.3, 1.0)
    # subscribe
    s.add(ding(1318.5, 0.3), W("sub", "subscribing", 0.0), 1.0)
    s.add(click(0.35), W("sub", "genuinely", 0.0), 1.0)
    s.add(soft_pop(990, 0.14), W("sub", "genuinely", 0.05), 1.0)
    # orbit
    s.add(sub_boom(0.45, 3.0), S["o2"] + 0.2, 1.0)
    s.add(glass(1568, 0.09), W("o4", "nine hundred", -0.1), 1.0)
    s.add(glass(1760, 0.1), W("o5", "one hundred and seven", -0.1), 1.0)
    s.add(soft_pop(700, 0.12), W("o9", "january", 0.0), 1.0, pan=-0.3)
    s.add(soft_pop(880, 0.12), W("o9", "july", 0.0), 1.0, pan=0.3)
    # tilt
    s.add(strike(0.25), S["t2"] + 1.4, 1.0)
    s.add(soft_pop(780, 0.13), W("t4", "twenty-three", -0.05), 1.0)
    s.add(soft_pop(700, 0.12), W("t6", "summer", 0.0), 1.0)
    s.add(soft_pop(560, 0.12), W("t7", "winter", 0.0), 1.0)
    # path
    s.add(strike(0.22), W("c3", "never", 0.2), 1.0)
    s.add(soft_pop(880, 0.13), W("c5", "midnight", 0.0), 1.0)
    s.add(soft_pop(660, 0.13), W("c6", "noon", 0.0), 1.0)
    s.add(chime_sparkle(0.16), W("c8", "fast lane", -0.1), 1.0)
    # wobble
    s.add(soft_pop(700, 0.12), W("w5", "thoo-ban", 0.0), 1.0)
    s.add(soft_pop(940, 0.12), W("w6", "vega", 0.0), 1.0)
    # galaxy zoom
    s.add(sub_boom(0.8, 4.0), S["g1"] + 1.4, 1.0)
    s.add(space_air(30.0, 0.05, 1), S["g1"], 1.0)
    s.add(glass(1568, 0.1), W("g3", "two hundred", -0.1), 1.0)
    s.add(soft_pop(500, 0.14), W("g5", "dinosaurs", 0.0), 1.0)
    s.add(soft_whoosh(0.2, 2.5), W("g8", "each year", -0.5), 1.0)
    # vectors
    for w, f, p in (("spin", 660, -0.4), ("orbit", 780, -0.15), ("galaxy", 880, 0.15)):
        s.add(soft_pop(f, 0.13), W("v5", w, -0.05), 1.0, pan=p)
    s.add(soft_whoosh(0.2, 0.9), W("v6", "single arrow", 0.0), 1.0)
    s.add(space_air(24.0, 0.04, 2), S["v8"], 1.0)
    # twist
    s.add(strike(0.35), W("r2", "not quite", 0.0), 1.0)
    s.add(sub_boom(0.4, 2.0), W("r2", "not quite", 0.0), 1.0)
    for i, w in (("r4", "chair"), ("r5", "centre of the earth"), ("r6", "at the sun"), ("r6", "galaxy"),
                 ("r6", "afterglow")):
        s.add(soft_pop(700 + 60 * len(w) % 400, 0.14), W(i, w, -0.05), 1.0)
    for k in range(5):
        s.add(tick(0.4), S["r7"] + 0.5 + 0.18 * k, 1.0, pan=-0.5 + 0.25 * k)
    s.add(soft_pop(600, 0.12), W("r9", "galileo", 0.0), 1.0)
    s.add(soft_pop(900, 0.12), W("r9", "einstein", 0.0), 1.0)
    s.add(soft_whoosh(0.18, 1.6), S["r10"] + 1.0, 1.0)
    s.add(sub_boom(0.6, 3.5), S["r11"], 1.0)
    # recap
    for k, i in enumerate(["e2", "e3", "e4", "e5", "e6"]):
        s.add(soft_pop(660 + 70 * k, 0.13), S[i] + 0.1, 1.0, pan=-0.5 + 0.25 * k)
    s.add(soft_whoosh(0.16, 1.6, up=False), S["e7"] - 0.4, 1.0)
    s.add(chime_sparkle(0.2), S["e9"] + 0.1, 1.0)
    return s.stereo(int(dur * SR))


# ------------------------------------------------------------------ mix
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stems")
    a = ap.parse_args()

    voice = load_audio(a.voice)
    dur = len(voice) / SR
    music = build_music(dur)
    fx = build_sfx(dur)
    n = min(len(voice), len(music), len(fx))
    voice, music, fx = voice[:n], music[:n], fx[:n]

    def norm(x, peak):
        m = np.max(np.abs(x)) or 1.0
        return x / m * peak

    music = hp(norm(music, 1.0).T, 45).T
    env = envelope(voice)
    env = env / (np.percentile(env, 95) + 1e-9)
    duck = lp(1.0 - 0.55 * np.clip(env, 0, 1), 4, 1)
    music *= (0.24 * duck)[:, None]
    fx = norm(fx, 0.42)
    v = voice / (np.max(np.abs(voice)) or 1.0) * 0.9
    mix = np.stack([v, v], axis=1) + music + fx
    mix = np.tanh(mix * 1.05) / np.tanh(1.05)
    if a.stems:
        os.makedirs(a.stems, exist_ok=True)
        for name, x in (("music", music), ("sfx", fx)):
            wavfile.write(os.path.join(a.stems, f"{name}.wav"), SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    wavfile.write(a.out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    print("wrote", a.out, round(n / SR, 2), "s")


if __name__ == "__main__":
    main()
