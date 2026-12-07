"""Final soundtrack: narration + soft news-style music bed (ducked) + marker/pop/whoosh SFX.

python mix.py  -> build/mix.wav  (uses build/plan.json + build/voice/*.wav)
"""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "video"))
from audio import SR, Track, tt, lp, hp, bp, noise, midi, pluck, marimba, pad, bass, kick, hat, whoosh, pop  # noqa: E402
from render import LEAD  # noqa: E402

BUILD = os.path.join(HERE, "build")
rng = np.random.default_rng(5)


def scribble(dur):
    """Marker-on-paper: band-passed noise with stroke rhythm."""
    n = int(dur * SR)
    x = bp(rng.standard_normal(n), 1800, 7000)
    t = np.arange(n) / SR
    f = 7 + 3 * np.sin(t * 1.3)
    am = 0.55 + 0.45 * np.abs(np.sin(np.pi * np.cumsum(f) / SR)) ** 0.7
    am *= 0.8 + 0.2 * lp(rng.standard_normal(n), 4) * 6
    edge = np.minimum(1, np.minimum(t / 0.04, (dur - t) / 0.06 + 1e-9))
    return x * np.clip(am, 0, 1.3) * np.clip(edge, 0, 1) * 0.10


def swish(dur):
    n = int(max(0.15, dur) * SR)
    x = bp(rng.standard_normal(n), 2500, 9000)
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return x * e * 0.035


PROG = [  # (bass root, chord) per bar, gentle "explainer" feel
    [("C3", ["C4", "E4", "G4", "B4"]), ("A2", ["A3", "C4", "E4", "G4"]), ("F2", ["F3", "A3", "C4", "E4"]), ("G2", ["G3", "B3", "D4", "F4"])],
    [("A2", ["A3", "C4", "E4"]), ("F2", ["F3", "A3", "C4"]), ("C3", ["C4", "E4", "G4"]), ("G2", ["G3", "B3", "D4"])],
    [("D3", ["D4", "F4", "A4", "C5"]), ("G2", ["G3", "B3", "D4", "F4"]), ("C3", ["C4", "E4", "G4", "B4"]), ("A2", ["A3", "C4", "E4", "G4"])],
]
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def m(name):
    return NOTE[name[:-1]] + 12 * (int(name[-1]) + 1)


def music(total, sections):
    tr = Track(total)
    bpm = 92
    beat = 60 / bpm
    bar = beat * 4
    t = 0.0
    bi = 0
    while t < total:
        sec = 0
        for k, s0 in enumerate(sections):
            if t >= s0:
                sec = k
        prog = PROG[sec % len(PROG)]
        root, chord = prog[bi % 4]
        tr.add(pad([midi(m(c)) for c in chord], bar + 0.6, 0.4, 0.6, 0.35), t, 0.22)
        tr.add(bass(midi(m(root)), bar * 0.95, 0.02, 0.3), t, 0.30)
        arp = chord + [chord[1]]
        for k in range(8):
            nn = arp[(k * 2 + bi) % len(arp)]
            f = midi(m(nn) + 12)
            tr.add(pluck(f, 0.9, 0.5, 4.5), t + k * beat / 2, 0.10 if k % 2 == 0 else 0.07, pan=0.3 if k % 2 else -0.3)
        if sec % 2 == 1 or bi % 8 >= 4:
            for k in range(4):
                tr.add(kick(0.3, 90, 45, 1.0), t + k * beat, 0.10)
                tr.add(hat(0.05, 1.0), t + k * beat + beat / 2, 0.05)
        t += bar
        bi += 1
    return tr


def main():
    plan = json.load(open(os.path.join(BUILD, "plan.json")))
    total = plan[-1]["start"] + plan[-1]["D"]
    n = int(total * SR)
    # ---- voice
    v = np.zeros(n + SR * 2)
    for b in plan:
        a, sr = sf.read(os.path.join(BUILD, "voice", b["key"] + ".wav"))
        a = signal.resample_poly(a, 147, 80)
        i = int((b["start"] + LEAD) * SR)
        v[i:i + len(a)] += a[: len(v) - i]
    v = hp(v, 75)
    # gentle compression
    env = np.sqrt(np.maximum(lp(v ** 2, 8), 0) + 1e-9)
    g = np.minimum(1.0, (0.12 / (env + 1e-6)) ** 0.35)
    v = v * g
    v = v / (np.percentile(np.abs(v[np.abs(v) > 1e-3]), 99.5) + 1e-9) * 0.62
    # ---- music
    sections = [b["start"] for b in plan if b["kind"] == "title"]
    sections = [0.0] + sections
    mu = music(total, sections).stereo(n + SR * 2)
    duck_env = np.sqrt(np.maximum(lp(v ** 2, 3), 0) + 1e-12)
    duck = 1.0 - 0.55 * np.clip(duck_env / 0.08, 0, 1)
    mu *= duck[:, None]
    fade = np.ones(len(mu))
    fi = int(2 * SR)
    fade[:fi] = np.linspace(0, 1, fi)
    end = int(total * SR)
    fade[end - 4 * SR:end] = np.linspace(1, 0, 4 * SR)
    fade[end:] = 0
    mu *= fade[:, None]
    # ---- sfx
    fx = Track(total + 2)
    for b in plan:
        for ev in b["events"]:
            if ev[0] == "scribble":
                fx.add(scribble(ev[2] - ev[1]), ev[1], 1.0, pan=0.25)
            elif ev[0] == "whoosh":
                fx.add(whoosh(0.5, True, 0.5), ev[1], 0.35)
            elif ev[0] == "slide":
                fx.add(whoosh(0.6, False, 0.5), ev[1], 0.45)
            elif ev[0] == "pop":
                fx.add(pop(520 + rng.uniform(-60, 120), 0.5), ev[1], 0.35)
            elif ev[0] == "swish":
                fx.add(swish(ev[2] - ev[1]), ev[1], 1.0)
    sx = fx.stereo(n + SR * 2)
    print("stats", np.abs(v).max(), np.isnan(v).sum(), np.abs(mu).max(), np.isnan(mu).sum(), np.abs(sx).max(), np.isnan(sx).sum(), flush=True)
    out = v[:, None] * np.array([[1.0, 1.0]]) + mu * 0.55 + sx
    out = out[: int((total + 0.5) * SR)]
    try:
        import pyloudnorm as pyln
        meter = pyln.Meter(SR)
        lufs = meter.integrated_loudness(out)
        out = out * 10 ** ((-14.0 - lufs) / 20)
        print("LUFS before", lufs)
    except Exception as ex:
        print("no loudnorm", ex)
    pk = np.max(np.abs(out))
    if pk > 0.97:
        out = np.tanh(out / pk * 1.1) / np.tanh(1.1) * 0.97
    sf.write(os.path.join(BUILD, "mix.wav"), out.astype(np.float32), SR, subtype="PCM_16")
    print("mix", total)


if __name__ == "__main__":
    main()
