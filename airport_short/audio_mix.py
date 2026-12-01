"""Soundtrack for the airport short: playful score, timed SFX and room tone, ducked under the voice.

Everything is synthesized (no samples) with the helpers from ../video/audio.py.
Usage: python audio_mix.py --voice audio/voice.wav --out audio/mix.wav
"""
import argparse
import os
import sys

import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "video"))
from audio import (SR, Track, tt, lp, hp, bp, noise, midi, nm, pad, pluck, marimba, bell_tone, bass, kick, hat,  # noqa
                   shaker, clap, whoosh, pop, click, ding, chime_sparkle, tape_stop, hit, riser, tick, crickets,
                   engine_hum, fz, CHORDS, final_chord, load_audio, envelope, edge_env, error_beep, drop_plink)

DUR = 56.6
CUTS = [3.55, 6.95, 8.5, 10.0, 11.65, 13.45, 15.35, 17.4, 19.4, 20.95, 24.7, 26.95, 29.3, 31.25, 32.95, 35.75,
        38.75, 41.9, 43.95, 45.75, 48.0, 50.6]
rng = np.random.default_rng(5)


# ------------------------------------------------------------------ extra sounds
def thud(gain=0.6):
    d = 0.35
    t = tt(d)
    return (kick(d, 120, 50) * 0.8 + lp(noise(d), 400) * np.exp(-t * 25) * 0.5) * gain


def flutter(dur=0.5, gain=0.2):
    t = tt(dur)
    x = bp(noise(dur), 1500, 6000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t)))
    return lp(x, 7000) * np.sin(np.pi * t / dur) * gain


def murmur(dur, gain=0.2, seed=1):
    r = np.random.default_rng(seed)
    t = tt(dur)
    x = np.zeros_like(t)
    for k in range(6):
        n = r.standard_normal(len(t))
        f0 = 300 + k * 140
        syl = 0.5 + 0.5 * np.sin(2 * np.pi * (3 + k * 0.7) * t + k) * np.sin(2 * np.pi * (0.9 + k * 0.3) * t)
        x += bp(n, f0, f0 * 2.2) * np.clip(syl, 0, 1)
    return x * edge_env(len(x), 0.3) * gain


def hum(dur, f=60, gain=0.1):
    t = tt(dur)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) + 0.3 * lp(noise(dur), 200)
    return x * edge_env(len(x), 0.2) * gain


def rumble_wheels(dur, gain=0.1):
    t = tt(dur)
    x = lp(noise(dur), 300) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) + 0.2 * bp(noise(dur), 900, 1600) * (np.sin(2 * np.pi * 4.5 * t) > 0.8)
    return x * edge_env(len(x), 0.25) * gain


def jet(dur, gain=0.3):
    t = tt(dur)
    f = 2400 - 1200 * t / dur
    whine = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    roar = lp(noise(dur), 900) * 1.4 + bp(noise(dur), 1500, 4000) * 0.4
    return (whine + roar) * edge_env(len(t), 0.25) * (1 - 0.5 * t / dur) * gain


def step(gain=0.2):
    d = 0.08
    return (bp(noise(d), 200, 1800) * np.exp(-tt(d) * 60) + kick(d, 160, 80) * 0.3) * gain


def boing(f=220, gain=0.35):
    d = 0.45
    t = tt(d)
    ff = f * (1 + 0.6 * np.exp(-t * 9)) * (1 + 0.06 * np.sin(2 * np.pi * 18 * t))
    return np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-t * 7) * gain


def pizz(f, gain=0.3):
    return pluck(f, 0.35, 0.5, 9.0) * gain


def beep2(gain=0.25):
    d = 0.14
    t = tt(d)
    x = np.sign(np.sin(2 * np.pi * 1250 * t)) * 0.4
    out = np.zeros(int(0.42 * SR))
    out[:len(x)] += x
    out[int(0.24 * SR):int(0.24 * SR) + len(x)] += x
    return lp(out, 5000) * gain


def airport_chime(gain=0.35):
    out = np.zeros(int(2.6 * SR))
    for i, m in enumerate((79, 76, 72)):
        b = bell_tone(midi(m), 1.6)
        j = int(i * 0.42 * SR)
        out[j:j + len(b)] += b
    return out * gain


def record_scratch(gain=0.35):
    d = 0.35
    t = tt(d)
    f = 1800 * np.exp(-t * 6) + 200
    x = bp(noise(d), 600, 5000) * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(f / 30) / SR * 30))
    return x * np.exp(-t * 6) * gain


# ------------------------------------------------------------------ music cues
def cue_playful(tr, a, b, bpm=108, gain=1.0, prog=("F", "Dm", "Bb", "C")):
    beat = 60 / bpm
    bar = beat * 4
    motif = [0, None, 3, 4, None, 3, 5, 4]
    t, i = a, 0
    while t < b - 0.05:
        ch = prog[i % len(prog)]
        notes = [nm(n) for n in CHORDS[ch]]
        for k, idx in enumerate(motif):
            nt = t + k * beat / 2
            if idx is not None and nt < b:
                tr.add(marimba(midi(notes[idx] + 12)), nt, 0.26 * gain, pan=-0.25)
        for k in range(4):
            bt = t + k * beat
            if bt >= b:
                continue
            tr.add(pizz(midi(notes[0] - 12 + (7 if k % 2 else 0))), bt, 0.55 * gain)
            if k in (0, 2):
                tr.add(lp(kick(0.25, 100, 45), 400), bt, 0.25 * gain)
            else:
                tr.add(clap(0.22), bt, 0.5 * gain, pan=0.1)
            tr.add(shaker(), bt + beat / 2, 0.35 * gain, pan=0.45)
        tr.add(pad(fz(CHORDS[ch][1:4]), min(bar, b - t) + 0.8, 0.4, 0.8, 0.25), t, 0.13 * gain)
        t += bar
        i += 1


def cue_sneaky(tr, a, b, bpm=100, gain=1.0):
    beat = 60 / bpm
    line = ["D3", "F3", "G#3", "A3", "D3", "F3", "G#3", "G3"]
    t, k = a, 0
    while t < b - 0.05:
        n = line[k % len(line)]
        tr.add(pizz(midi(nm(n))), t, 0.55 * gain, pan=-0.2)
        if k % 2 == 0:
            tr.add(pizz(midi(nm(n) + 12)), t + beat / 2, 0.25 * gain, pan=0.3)
        tr.add(tick(0.6), t + beat / 2, 0.35 * gain, pan=0.4)
        t += beat
        k += 1


def cue_drive(tr, a, b, bpm=118, gain=1.0):
    cue_playful(tr, a, b, bpm=bpm, gain=gain, prog=("C", "G", "Am", "F"))
    beat = 60 / bpm
    t = a
    while t < b:
        tr.add(hat(0.05, 0.25), t + beat / 2, 0.5 * gain, pan=-0.3)
        t += beat


def cue_soft(tr, a, b, bpm=80, gain=1.0):
    prog = ["F", "C", "Dm", "Bb"]
    beat = 60 / bpm
    bar = beat * 4
    t, i = a, 0
    while t < b - 0.05:
        ch = prog[i % 4]
        notes = [nm(n) for n in CHORDS[ch]]
        tr.add(pad(fz(CHORDS[ch][:4]), min(bar, b - t) + 1.5, 0.8, 1.5, 0.3), t, 0.3 * gain)
        for k, idx in enumerate([3, 4, 5, 4]):
            nt = t + k * beat
            if nt < b:
                tr.add(pluck(midi(notes[idx] + 12), 1.4, 0.5, 2.5), nt, 0.16 * gain)
        tr.add(bass(midi(notes[0] - 12), bar * 0.9, 0.05, 0.5), t, 0.25 * gain)
        t += bar
        i += 1


def fade_gain(n, segs):
    """segs: list of (a, b, g) gain plateaus with 0.15 s ramps; default 1."""
    t = np.arange(n) / SR
    g = np.ones(n)
    for a, b, v in segs:
        m = (t >= a) & (t < b)
        g[m] = v
    return lp(g, 4, 1)


def build_music():
    m = Track(DUR)
    cue_playful(m, 0.0, 19.45, bpm=108)
    m.add(tape_stop(0.5), 19.42, 0.6)
    cue_sneaky(m, 20.95, 26.95, bpm=100)
    # 26.95-31.25: music gone, only the clock (see SFX)
    cue_drive(m, 32.95, 45.75, bpm=118, gain=1.0)
    cue_soft(m, 45.75, 52.0, bpm=80, gain=0.9)
    cue_playful(m, 52.0, 55.4, bpm=108, gain=0.8, prog=("F", "C", "Bb", "C"))
    final_chord(m, 55.35, ["F3", "A3", "C4", "F4"], 0.45, 3.0)
    x = m.stereo(int(DUR * SR))
    g = fade_gain(len(x), [(10.0, 11.6, 0.0), (19.9, 20.95, 0.0), (26.95, 32.95, 0.0)])
    return x * g[:, None]


def build_sfx():
    s = Track(DUR)
    for ct in CUTS:
        s.add(whoosh(0.45, True, 0.22), ct - 0.25, 1.0)
    # hook: impact, angry crowd, falling complaints, belt hum
    s.add(hit(0.7), 0.0, 1.0)
    s.add(murmur(3.6, 1.0, 2), 0.0, 0.5)
    for i in range(10):
        s.add(flutter(0.45, 1.0), 0.15 + i * 0.32, 0.18, pan=(i % 3 - 1) * 0.5)
    s.add(hum(3.6, 55), 0.0, 0.35)
    # corridor: suitcase wheels + steps
    s.add(rumble_wheels(3.4), 3.55, 0.5)
    for k in range(10):
        s.add(step(), 3.6 + k * 0.33, 0.6, pan=0.1)
    # plane rolls in
    s.add(jet(1.6), 6.95, 0.7)
    s.add(airport_chime(), 7.0, 0.35, pan=0.3)
    # march
    for k in range(10):
        s.add(step(0.3), 8.52 + k * 0.15, 0.7, pan=(k % 2 - 0.5) * 0.4)
    s.add(rumble_wheels(1.5), 8.5, 0.45)
    # stand there: crickets
    s.add(crickets(1.7, 1.0) * edge_env(int(1.7 * SR), 0.2), 10.0, 0.07, pan=0.3)
    # boss
    s.add(ding(1568, 0.5), 12.7, 0.6)
    # handlers pop in + bags land
    for i in range(6):
        s.add(boing(260 + i * 40), 13.5 + i * 0.17, 0.55, pan=-0.5 + i * 0.2)
        s.add(thud(0.4), 13.5 + i * 0.17 + 0.75, 0.6)
    # flap: bags punch through
    s.add(hum(2.1, 50), 15.35, 0.45)
    for i in range(3):
        s.add(thud(0.6), 15.35 + 0.15 + i * 0.75 + 0.3, 0.8)
        s.add(flutter(0.3, 1.0), 15.35 + 0.15 + i * 0.75 + 0.25, 0.2)
    # board
    s.add(chime_sparkle(0.6), 17.55, 0.6)
    # complaints don't stop
    s.add(record_scratch(0.6), 19.45, 0.7)
    for i in range(12):
        s.add(flutter(0.35, 1.0), 19.5 + i * 0.11, 0.25, pan=(i % 3 - 1) * 0.6)
    s.add(thud(0.5), 20.3, 0.5)
    # stopwatch grab
    s.add(pop(900, 0.5), 21.55, 0.6)
    s.add(click(0.7), 22.25, 1.0)
    # sneaking steps (tiptoe)
    for k in range(8):
        s.add(pop(1300 + (k % 2) * 200, 0.15), 22.75 + k * 0.27, 0.6)
    # stopwatch spinning to 1:00
    for k in range(30):
        s.add(tick(0.5), 25.0 + k * 0.05, 0.5)
    s.add(ding(2093, 0.4), 26.5, 0.6)
    # seven minutes: slow clock ticks, a yawn of silence
    for k in range(8):
        s.add(tick(0.6), 27.0 + k * 0.55, 0.5 + (k % 2) * 0.2, pan=0.3 if k % 2 else -0.3)
    s.add(hum(4.3, 50), 26.95, 0.25)
    # the flap twitches
    s.add(drop_plink(0.25), 30.38, 0.4)
    # the idea
    s.add(pop(700, 0.6), 31.3, 0.7)
    s.add(chime_sparkle(0.5), 31.85, 0.5)
    s.add(riser(1.5, 0.5), 31.5, 0.6)
    s.add(hit(0.6), 32.95, 0.8)
    # map: the gate flies to the far end
    s.add(whoosh(2.3, False, 0.6), 33.15, 0.8)
    s.add(ding(1318.5, 0.4), 35.45, 0.6)
    # tug run
    s.add(engine_hum(3.0, 48, 1.0, fade=0.3), 35.75, 0.35)
    s.add(beep2(0.4), 36.0, 0.5)
    s.add(rumble_wheels(3.0), 35.75, 0.6)
    # long walk
    s.add(rumble_wheels(3.15), 38.75, 0.55)
    for k in range(12):
        s.add(step(0.25), 38.8 + k * 0.26, 0.6, pan=(k % 2 - 0.5) * 0.3)
    # bags already rolling
    s.add(hum(2.05, 55), 41.9, 0.4)
    s.add(thud(0.4), 42.3, 0.5)
    s.add(ding(1760, 0.4), 43.3, 0.6)
    # zero complaints
    s.add(flutter(0.6, 1.0), 44.0, 0.2)
    s.add(chime_sparkle(0.6), 44.75, 0.7)
    # never faster / standing still
    s.add(hum(4.8, 52), 45.75, 0.3)
    s.add(thud(0.7), 48.0, 0.7)
    for k in range(6):
        s.add(tick(0.4), 48.1 + k * 0.42, 0.3)
    # final hallway walk
    s.add(rumble_wheels(5.8), 50.6, 0.4)
    for k in range(16):
        s.add(step(0.22), 50.65 + k * 0.36, 0.5, pan=0.15)
    return s.stereo(int(DUR * SR))


def build_room():
    a = Track(DUR)
    # soft terminal room tone across everything, slightly louder in the hall
    n = int(DUR * SR)
    tone = lp(noise(DUR), 700) * 0.6 + bp(noise(DUR), 900, 2500) * 0.15
    a.add(tone, 0, 0.05)
    return a.stereo(n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    voice = load_audio(a.voice)
    n = int(DUR * SR)
    v = np.zeros(n)
    v[:min(n, len(voice))] = voice[:n]
    music, fx, room = build_music(), build_sfx(), build_room()

    def norm(x, peak):
        return x / (np.max(np.abs(x)) or 1.0) * peak

    music = norm(music, 1.0)
    env = envelope(v)
    env = env / (np.percentile(env, 95) + 1e-9)
    duck = lp(1.0 - 0.5 * np.clip(env, 0, 1), 6, 1)
    music *= (0.26 * duck)[:, None]
    fx = norm(fx, 0.5)
    room = norm(room, 0.05)
    v = v / (np.max(np.abs(v)) or 1.0) * 0.9
    mix = np.stack([v, v], axis=1) + music + fx + room
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    wavfile.write(a.out, SR, (mix * 32767 * 0.95).astype(np.int16))
    print("wrote", a.out, mix.shape[0] / SR, "s")


if __name__ == "__main__":
    main()
