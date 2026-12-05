"""Soundtrack: ambient synth score + soft transition whooshes + a few impact hits, ducked under the narrator.

python audio_walls.py TIMELINE VOICE.wav OUT.wav
"""
import json
import os
import sys

import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "video"))
from audio import (SR, Track, tt, lp, hp, noise, midi, nm, pad, bell_tone, whoosh, pop, ding, CHORDS, fz,  # noqa
                   envelope, edge_env)

rng = np.random.default_rng(11)

_orig_add = Track.add


def _safe_add(self, x, at, gain=1.0, pan=0.0):
    if int(at * SR) >= len(self.L) - 1:
        return
    _orig_add(self, x, at, gain, pan)


Track.add = _safe_add


def sub_hit(gain=0.6, dur=2.2):
    t = tt(dur)
    f = 32 + 50 * np.exp(-t * 4)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    return lp(x + 0.25 * lp(noise(dur), 200) * np.exp(-t * 4), 260) * gain


def shimmer(gain=0.2):
    out = np.zeros(int(2.5 * SR))
    for i, m in enumerate((76, 79, 83, 88)):
        b = bell_tone(midi(m), 2.0) * (0.8 ** i)
        s = int(i * 0.09 * SR)
        out[s:s + len(b)] += b[: len(out) - s]
    return out * gain


SECTIONS = [  # (scene name where it starts, chord loop)
    ("hand_wall", ["Am", "F", "C", "G"]),
    ("electron_1897", ["Dm", "Am", "F", "C"]),
    ("blueberry", ["Am", "F", "C", "G"]),
    ("solar_atom", ["Em", "C", "G", "D"]),
    ("repel", ["Dm", "Bb", "F", "C"]),
    ("pauli_1925", ["Am", "F", "C", "G"]),
    ("push_harder", ["Cm", "Ab", "Eb", "Bb"]),
    ("glass_light", ["Em", "C", "G", "D"]),
    ("recap", ["F", "C", "G", "Am"]),
]


def build(timeline, voice):
    dur = timeline["duration"]
    n = int(dur * SR)
    mus = Track(dur)
    starts = {s["scene"]: s["start"] for s in timeline["scenes"]}
    secs = [(starts[name], ch) for name, ch in SECTIONS]
    chord_len = 7.5
    for si, (a, chords) in enumerate(secs):
        b = secs[si + 1][0] if si + 1 < len(secs) else dur
        t = a
        k = 0
        while t < b - 1:
            L = min(chord_len, b - t) + 1.5
            freqs = fz(CHORDS[chords[k % 4]])
            mus.add(pad(freqs[:4], L, attack=2.0, release=1.8, bright=0.35, vib=0.5), t, 0.5)
            mus.add(pad([f * 2 for f in freqs[3:]], L, attack=2.5, release=2.0, bright=0.2), t, 0.16, pan=0.3)
            # sparse bell arpeggio, a soft 'curious' pulse
            for j in range(6):
                f = freqs[(j * 2 + k) % len(freqs)] * 2
                mus.add(bell_tone(f, 1.6) * 0.12, t + j * chord_len / 6 + 0.2, 1.0, pan=(-0.4 if j % 2 else 0.4))
            t += chord_len
            k += 1
    music = np.stack([lp(mus.L[:n], 6000), lp(mus.R[:n], 6000)], 1)

    sfx = Track(dur)
    for s in timeline["scenes"][1:]:
        sfx.add(whoosh(0.9, up=True, gain=0.10), s["start"] - 0.55, 1.0, pan=rng.uniform(-0.3, 0.3))
    sc = {s["scene"]: s for s in timeline["scenes"]}

    def at(name, i, off=0.0):
        ss = sc[name]["sents"]
        return ss[min(i, len(ss) - 1)]["start"] + off

    hits = [("foil_bounce", 1, 0.8), ("spiral_death", 2, 4.0), ("overlap", 3, 0.0), ("neutron_star", 2, 0.0),
            ("sugar_callback", 2, 0.0), ("white_dwarf", 0, 2.5), ("tissue_paper", 1, 3.9), ("collapse_matter", 3, 0.5)]
    for name, i, off in hits:
        sfx.add(sub_hit(0.45), at(name, i, off), 1.0)
    for name, i in [("electron_1897", 1), ("manchester_1909", 0), ("nucleus_reveal", 0), ("pauli_1925", 0),
                    ("dyson_1967", 0), ("chandrasekhar", 0), ("spiral_death", 0)]:
        sfx.add(ding(1046.5, 0.10), at(name, i, 0.1), 1.0)
    for name, i in [("teaser", 0), ("empty_percent", 1), ("pauli_1925", 1), ("outro", 3), ("electron_cloud", 1)]:
        sfx.add(shimmer(0.14), at(name, i), 1.0)
    sfx.add(pop(700, 0.35), at("subscribe", 1, 3.0), 1.0)
    sfx.add(pop(700, 0.35), at("outro", 4, 2.5), 1.0)
    fx = np.stack([sfx.L[:n], sfx.R[:n]], 1)

    # duck music under the voice
    env = envelope(np.abs(voice), attack=0.08, release=0.6)
    env = env / max(1e-6, env.max())
    duck = 1.0 - 0.55 * np.clip(env * 3, 0, 1)
    music *= duck[:, None]
    music *= 0.10 / max(1e-6, np.abs(music).max())
    fx *= 0.5 / max(1e-6, np.abs(fx).max())
    v = np.stack([voice, voice], 1)
    mix = v * 0.92 + music + fx * 0.45
    # fade out end
    fo = int(4 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    mix /= max(1.0, np.abs(mix).max() / 0.97)
    return mix


def main():
    tl = json.load(open(sys.argv[1]))
    sr, v = wavfile.read(sys.argv[2]) if sys.argv[2].endswith(".wav") else (None, None)
    v = v.astype(np.float32)
    if v.dtype != np.float32 or np.abs(v).max() > 2:
        v = v / 32768.0
    v = signal.resample_poly(v, 147, 80) if sr == 24000 else v
    n = int(tl["duration"] * SR)
    voice = np.zeros(n, np.float32)
    voice[: min(n, len(v))] = v[:n]
    mix = build(tl, voice)
    wavfile.write(sys.argv[3], SR, (mix * 32767).astype(np.int16))
    print("wrote", sys.argv[3], mix.shape[0] / SR)


if __name__ == "__main__":
    main()
