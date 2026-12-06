"""Soundtrack for Episode 01: dark ambient score + SFX, ducked under the narration.

Music follows the story: cold dread (open), uneasy pulse (jobs, gigs), heavy low drone (owners, rent),
fragile music box (savings, pension), cold digital pulse (score), dusk warmth across the river,
silence before "It's now", then a hopeful lift for the ending.

Usage: python ep01_money_2050_ai_wrong/sound.py   (reads build/voice.wav + build/timeline.json, writes build/mix.wav)
"""
import json
import os
import sys

import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "engine"))
from synth import (SR, Track, tt, lp, hp, noise, midi, nm, pad, pluck, bell_tone, bass, kick, heartbeat, whoosh,  # noqa
                   pop, tick, hit, riser, wind, ding, fz, CHORDS, final_chord, load_audio, envelope, edge_env)

TL = json.load(open(os.path.join(HERE, "build", "timeline.json")))
SC = {s["id"]: s for s in TL["scenes"]}
DUR = TL["duration"] + 0.5


def S(i):
    return SC[i]["start"]


def E(i):
    return SC[i]["end"]


def L(i, k):
    return SC[i]["lines"][k]["start"]


def LE(i, k):
    return SC[i]["lines"][k]["end"]


rng = np.random.default_rng(5)


# ------------------------------------------------------------------ instruments
def sub_boom(gain=0.9, dur=3.0):
    t = tt(dur)
    f = 30 + 45 * np.exp(-t * 3)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.3)
    return lp(x + 0.25 * lp(noise(dur), 140) * np.exp(-t * 2), 220) * gain


def drone(root_midi, dur, gain=0.3, bright=0.2):
    t = tt(dur)
    f = midi(root_midi)
    x = np.zeros_like(t)
    for det in (-0.003, 0, 0.003):
        x += np.sin(2 * np.pi * f * (1 + det) * t + rng.uniform(0, 6))
        x += 0.5 * np.sin(2 * np.pi * f * 1.5 * (1 + det) * t + rng.uniform(0, 6))
        x += bright * np.sin(2 * np.pi * f * 2 * (1 + det) * t)
    x *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.08 * t))
    return lp(x / 6, 900) * edge_env(len(x), 2.0) * gain


def music_box(f, dur=2.2):
    t = tt(dur)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 3) + 0.3 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 9)
    return x * 0.35


def digital_blip(f=1800, gain=0.3):
    t = tt(0.09)
    return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 40) * gain * 0.4


def stamp_thud(gain=0.7):
    x = lp(kick(0.4, 140, 45), 500) * gain
    n = hp(noise(0.08), 1500) * np.exp(-tt(0.08) * 60) * 0.25 * gain
    x[: len(n)] += n
    return x


def phone_buzz(dur=1.2, gain=0.4):
    t = tt(dur)
    x = np.sin(2 * np.pi * 170 * t)
    gate = ((t * 4) % 1.0) < 0.55
    return lp(np.sign(x) * 0.5 + x * 0.5, 600) * gate * gain


def coin(gain=0.3):
    f = rng.uniform(2600, 3400)
    t = tt(0.5)
    x = (np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * f * 1.48 * t)) * np.exp(-t * 12)
    return x * gain


def typing(dur, gain=0.15):
    out = np.zeros(int(dur * SR))
    t = 0.0
    while t < dur - 0.05:
        i = int(t * SR)
        c = hp(noise(0.03), 2500) * np.exp(-tt(0.03) * 120)
        out[i:i + len(c)] += c[: len(out) - i]
        t += rng.uniform(0.06, 0.16)
    return out * gain


# ------------------------------------------------------------------ score
def cue_dread(tr, a, b, chords=("Am", "F", "Dm", "E"), bar=6.0, gain=1.0, bells=True):
    t, i = a, 0
    extra = {"E": ["E2", "G#2", "B2", "E3"]}
    while t < b - 0.1:
        ch = chords[i % len(chords)]
        notes = extra.get(ch, CHORDS.get(ch, CHORDS["Am"]))[:4]
        d = min(bar, b - t) + 2.0
        tr.add(pad(fz(notes), d, 2.0, 2.0, 0.25), t, 0.5 * gain)
        tr.add(lp(bass(midi(nm(notes[0]) - 12), d, 0.8, 1.5), 200), t, 0.35 * gain)
        if bells and i % 2 == 0:
            tr.add(bell_tone(midi(nm(notes[-1]) + 12), 3.0), t + bar * 0.4, 0.07 * gain, pan=0.3)
        t += bar
        i += 1


def cue_pulse(tr, a, b, bpm=84, chords=("Am", "Am", "F", "G"), gain=1.0, heart=False):
    beat = 60 / bpm
    bar = beat * 4
    t, i = a, 0
    while t < b - 0.05:
        ch = chords[i % len(chords)]
        notes = [nm(n) for n in CHORDS[ch]]
        tr.add(pad(fz(CHORDS[ch][:4]), min(bar, b - t) + 1.5, 1.0, 1.5, 0.25), t, 0.3 * gain)
        for k in range(8):
            nt = t + k * beat / 2
            if nt < b:
                tr.add(lp(bass(midi(notes[0] - 12), beat * 0.4, 0.005, 0.1), 500), nt, 0.22 * gain)
        for k, idx in enumerate((5, None, 4, None, 3, None, 4, None)):
            nt = t + k * beat / 2
            if idx is not None and nt < b and i % 2 == 1:
                tr.add(pluck(midi(notes[idx]), 1.0, 0.4, 3.0), nt, 0.12 * gain, pan=-0.3 + 0.2 * k / 4)
        if heart:
            for k in (0, 2):
                if t + k * beat < b:
                    tr.add(heartbeat(), t + k * beat, 0.35 * gain)
        t += bar
        i += 1


def cue_music_box(tr, a, b, gain=1.0):
    melody = ["E5", "C5", "A4", "B4", "C5", "A4", "G4", "E4", "F4", "A4", "C5", "B4"]
    t, i = a, 0
    chords = ["Am", "F", "C", "E"]
    while t < b - 0.1:
        tr.add(music_box(midi(nm(melody[i % len(melody)]))), t, 0.18 * gain, pan=0.2 * np.sin(i))
        if i % 4 == 0:
            ch = chords[(i // 4) % 4]
            notes = ["E2", "G#2", "B2", "E3"] if ch == "E" else CHORDS[ch][:4]
            tr.add(pad(fz(notes), 4.2, 1.5, 1.5, 0.15), t, 0.3 * gain)
        t += 0.75
        i += 1


def cue_digital(tr, a, b, gain=1.0):
    beat = 60 / 100
    t, i = a, 0
    while t < b - 0.05:
        tr.add(digital_blip(1600 if i % 4 else 2400, 0.25), t, 0.6 * gain, pan=0.4 if i % 2 else -0.4)
        if i % 8 == 0:
            tr.add(pad(fz(["D3", "F3", "A3", "C4"]), min(beat * 8, b - t) + 1.5, 1.0, 1.5, 0.3), t, 0.3 * gain)
            tr.add(lp(bass(midi(nm("D2")), beat * 8, 0.3, 1.0), 180), t, 0.3 * gain)
        t += beat / 2
        i += 1


def cue_dusk(tr, a, b, gain=1.0):
    chords = ["F", "C", "Dm", "Bb"]
    t, i = a, 0
    bar = 4.4
    while t < b - 0.1:
        ch = chords[i % 4]
        notes = [nm(n) for n in CHORDS[ch]]
        tr.add(pad(fz(CHORDS[ch][:5]), min(bar, b - t) + 2.0, 1.5, 2.0, 0.35, vib=1.0), t, 0.38 * gain)
        for k, idx in enumerate((0, 3, 4, 5)):
            nt = t + k * bar / 4
            if nt < b:
                tr.add(pluck(midi(notes[idx] + 12), 1.6, 0.5, 2.0), nt, 0.13 * gain, pan=-0.3 + 0.2 * k)
        tr.add(bass(midi(notes[0] - 12), bar, 0.2, 0.8), t, 0.22 * gain)
        t += bar
        i += 1


def cue_hope(tr, a, b, gain=1.0):
    chords = ["C", "G", "Am", "F"]
    t, i = a, 0
    bar = 3.6
    while t < b - 0.1:
        g = (t - a) / max(1, b - a)
        ch = chords[i % 4]
        notes = [nm(n) for n in CHORDS[ch]]
        tr.add(pad(fz(CHORDS[ch][:5]), min(bar, b - t) + 2.0, 1.2, 2.0, 0.4 + 0.3 * g, vib=1.0), t, (0.32 + 0.12 * g) * gain)
        for k, idx in enumerate((0, 2, 4, 5, 4, 2)):
            nt = t + k * bar / 6
            if nt < b:
                tr.add(pluck(midi(notes[idx] + 12), 1.2, 0.6, 2.5), nt, (0.08 + 0.1 * g) * gain, pan=-0.3 if k % 2 else 0.3)
        tr.add(bass(midi(notes[0] - 12), bar, 0.1, 0.6), t, (0.2 + 0.1 * g) * gain)
        if g > 0.4:
            tr.add(kick(0.3, 90, 40), t, 0.18 * gain)
            tr.add(kick(0.3, 90, 40), t + bar / 2, 0.12 * gain)
        t += bar
        i += 1


def build_music():
    m = Track(DUR)
    cue_dread(m, 0.0, E("open_room") + 1.0, gain=1.0)
    m.add(drone(nm("A1"), 14, 0.5), 0.0)
    cue_pulse(m, S("street_morning"), E("gigs"), bpm=84, gain=0.9)
    cue_dread(m, S("datacenter"), E("rent_fact"), chords=("Dm", "Bb", "Gm", "A"), bar=5.0, gain=1.0)
    m.add(drone(nm("D1"), E("rent_fact") - S("datacenter"), 0.4), S("datacenter"))
    cue_music_box(m, S("savings"), E("pension"), gain=1.0)
    cue_hope(m, S("subscribe_mid"), E("subscribe_mid") + 0.5, gain=0.6)
    cue_digital(m, S("score"), E("helpline"), gain=1.0)
    cue_dusk(m, S("other_town"), E("other_town") - 3.0, gain=1.0)
    cue_dread(m, S("ending"), E("ending") - 0.6, chords=("Am", "F"), bar=6.0, gain=0.8)
    cue_hope(m, L("not_yet", 1) + 0.1, E("outro") - 1.0, gain=1.0)
    final_chord(m, E("outro") - 4.0, ["C3", "G3", "C4", "E4", "G4"], 0.5, 6.0)
    x = m.stereo(int(DUR * SR))
    # silence before "It's now" and around big beats
    t = np.arange(len(x)) / SR
    g = np.ones(len(x))
    for a, b in ((L("not_yet", 0) - 0.4, L("not_yet", 1) + 0.05), (L("other_town", 12) - 0.2, LE("other_town", 12) + 0.6)):
        g *= 1 - np.clip(np.minimum((t - a) / 0.3, (b - t) / 0.15), 0, 1)
    return x * g[:, None]


# ------------------------------------------------------------------ SFX
def build_sfx():
    s = Track(DUR)
    starts = [sc["start"] for sc in TL["scenes"][1:]]
    for st in starts:
        s.add(whoosh(0.55, True, 0.22), st - 0.32)
    # cold open
    s.add(sub_boom(0.9), 0.4)
    s.add(riser(2.4, 0.25), L("open_title", 2) - 2.0)
    s.add(bell_tone(midi(nm("A5")), 3.0), L("open_title", 2) + 0.6, 0.4)
    s.add(sub_boom(1.0), L("open_title", 3) - 0.05)
    # room
    s.add(phone_buzz(1.6, 0.5), S("open_room") + 0.9)
    s.add(pop(700, 0.4), L("open_room", 1))
    s.add(whoosh(0.4, False, 0.2), L("open_room", 3))
    s.add(pop(500, 0.35), L("open_room", 4) + 0.1)
    s.add(pop(800, 0.3), L("open_room", 5) + 1.0)
    s.add(pop(600, 0.3), L("open_room", 7) + 0.4)
    s.add(ding(660, 0.25), L("open_room", 9))
    s.add(hit(0.5), L("open_room", 11))
    # street
    for k in range(10):
        s.add(coin(0.22), L("street_morning", 6) + 0.12 * k, pan=-0.5 + 0.1 * k)
    s.add(pop(600, 0.3), L("street_morning", 4))
    s.add(stamp_thud(0.4), L("street_morning", 5))
    # jobs
    sc = SC["jobs_taken"]
    step = (LE("jobs_taken", 0) - L("jobs_taken", 0)) / 5
    for i in range(5):
        s.add(pop(500 + 80 * i, 0.35), L("jobs_taken", 0) + i * step)
        s.add(whoosh(0.5, True, 0.18), L("jobs_taken", 1) + 0.15 * i, pan=0.5)
    s.add(riser(1.2, 0.15), L("jobs_taken", 1) - 0.8)
    # warnings
    s.add(whoosh(0.6, True, 0.25), L("warnings", 0) + 0.3)
    for k in range(20):
        s.add(tick(0.12), L("warnings", 1) + 1.6 + k * 0.08)
    for k in range(18):
        s.add(tick(0.12), L("warnings", 2) + 0.2 + k * 0.08)
    for k in range(36):
        s.add(tick(0.10), L("warnings", 3) + 0.3 + k * 0.09)
    s.add(stamp_thud(0.8), L("warnings", 4) + 4.0)
    s.add(sub_boom(0.6), L("warnings", 8))
    # gigs
    s.add(pop(600, 0.3), L("gigs", 1) + 1.0)
    s.add(pop(400, 0.3), L("gigs", 1) + 4.5)
    for i in range(3):
        s.add(pop(700, 0.3), L("gigs", 3) + 0.3 + i * 2.2)
        s.add(digital_blip(2000, 0.3), L("gigs", 3) + 1.5 + i * 2.2)
    s.add(stamp_thud(0.5), L("gigs", 5))
    step = (LE("gigs", 7) - L("gigs", 7)) / 4
    for i in range(4):
        s.add(pop(500 + 100 * i, 0.3), L("gigs", 7) + i * step)
    s.add(typing(2.0, 0.15), L("gigs", 8))
    s.add(stamp_thud(0.8), L("gigs", 9) + 2.0)
    for k in range(10):
        s.add(tick(0.12), L("gigs", 10) + 0.3 + k * 0.42)
    # data centre: hum
    hum = lp(noise(E("datacenter") - S("datacenter")), 90) * 2 + 0.3 * np.sin(2 * np.pi * 60 * tt(E("datacenter") - S("datacenter")))
    s.add(hum * edge_env(len(hum), 1.0) * 0.25, S("datacenter"))
    for k in range(14):
        s.add(coin(0.12), L("datacenter", 5) + 0.3 * k, pan=-0.6 + 0.08 * k)
    # owners
    s.add(sub_boom(0.5), L("owners", 2))
    for k in range(20):
        s.add(tick(0.1), L("owners", 4) + 1.6 + k * 0.07)
    for k in range(30):
        s.add(tick(0.1), L("owners", 6) + 1.2 + k * 0.08)
    s.add(ding(1046, 0.3), L("owners", 7))
    s.add(riser(1.6, 0.2), L("owners", 9) - 0.2)
    s.add(stamp_thud(1.0), L("owners", 9) + 2.2)
    s.add(sub_boom(0.7), L("owners", 9) + 2.2)
    # rent
    for k in range(int((L("rent", 5) - S("rent")) / 1.2)):
        s.add(digital_blip(1400, 0.15), S("rent") + 0.5 + k * 1.2)
    s.add(stamp_thud(0.8), L("rent", 5) + 0.2)
    for i in range(3):
        s.add(pop(600, 0.3), L("rent", 6) + 1.3 + i * (LE("rent", 6) - L("rent", 6) - 1.5) / 3)
    s.add(hit(0.4), L("rent", 8))
    s.add(stamp_thud(0.8), L("rent_fact", 3))
    s.add(stamp_thud(0.8), L("rent_fact", 4) + 0.4)
    # savings
    t0 = S("savings") + 0.4
    while t0 < L("savings", 2):
        s.add(coin(0.18), t0 + 0.35)
        t0 += 0.45
    step = (LE("savings", 4) - L("savings", 4)) / 4
    for i in range(4):
        s.add(pop(500 + 90 * i, 0.3), L("savings", 4) + i * step)
        s.add(stamp_thud(0.45), L("savings", 5) + 0.15 * i)
    s.add(pop(400, 0.3), L("savings", 6))
    s.add(riser(2.5, 0.12), L("savings", 7))
    # pension
    for i in range(1, 4):
        s.add(whoosh(0.35, False, 0.15), L("pension", 2) + 0.45 * i)
    s.add(sub_boom(0.5), L("pension", 3))
    s.add(stamp_thud(0.7), L("pension", 5) + 1.6)
    # subscribe
    s.add(pop(900, 0.5), L("subscribe_mid", 3) + 0.35)
    s.add(ding(1318, 0.3), L("subscribe_mid", 3) + 0.45)
    # score
    for k in range(16):
        s.add(tick(0.1), S("score") + 0.3 + k * 0.09)
    s.add(stamp_thud(0.5), L("score", 1) + 1.2)
    for i in range(3):
        s.add(pop(600, 0.3), L("score", 4) + 0.8 * i)
        s.add(stamp_thud(0.6), L("score", 5) + 1.0 + 0.3 * i)
    s.add(sub_boom(0.6), L("score", 5) + 0.4)
    s.add(pop(500, 0.3), L("score", 6))
    # helpline
    s.add(digital_blip(1200, 0.3), S("helpline") + 0.2)
    s.add(pop(600, 0.3), L("helpline", 1))
    for k in range(30):
        s.add(tick(0.08), L("helpline", 1) + 3.5 + k * 0.1)
    s.add(error_tone(), L("helpline", 3) + 0.5)
    # other town
    w = wind(E("other_town") - S("other_town"), 1.0, seed=3)
    s.add(w * edge_env(len(w), 1.5) * 0.25, S("other_town"))
    s.add(ding(1568, 0.2), L("other_town", 4))
    s.add(pop(600, 0.3), L("other_town", 5) + 0.3)
    s.add(sub_boom(0.6), L("other_town", 12) - 0.05)
    # ending
    cr = night_ambience(E("ending") - S("ending"))
    s.add(cr, S("ending"))
    for i in range(3):
        s.add(pop(500, 0.25), L("ending", 3 + i))
    s.add(riser(3.0, 0.2), L("not_yet", 0) - 2.6)
    s.add(sub_boom(1.0), L("not_yet", 1) - 0.08)
    s.add(hit(0.7), L("not_yet", 1) - 0.08)
    for i in range(6):
        s.add(pop(600 + 50 * i, 0.25), L("not_yet", 2) + 0.3 + 0.25 * i)
        s.add(ding(1318, 0.12), L("not_yet", 4) + 0.15 * i)
    for i in range(3):
        s.add(pop(500, 0.4), L("not_yet", 5 + i))
    s.add(typing(1.5, 0.08), L("not_yet", 9))
    # outro
    s.add(pop(900, 0.5), L("outro", 1) + 1.2)
    s.add(ding(1318, 0.3), L("outro", 1) + 1.3)
    s.add(night_ambience(E("outro") - S("outro")), S("outro"))
    s.add(paper(0.6), L("outro", 2) + 0.8)
    s.add(bell_tone(midi(nm("C6")), 4.0), L("outro", 4) + 0.6, 0.3)
    return s.stereo(int(DUR * SR))


def error_tone():
    t = tt(0.5)
    return (np.sin(2 * np.pi * 440 * t) * (t < 0.2) + np.sin(2 * np.pi * 330 * t) * (t >= 0.25)) * np.exp(-t * 3) * 0.25


def paper(dur=0.6):
    return bp_noise(dur) * np.sin(np.pi * tt(dur) / dur) * 0.4


def bp_noise(dur):
    from synth import bp
    return bp(noise(dur), 1500, 6000)


def night_ambience(dur):
    x = lp(noise(dur), 300) * 0.3
    t = tt(dur)
    k = np.zeros_like(t)
    for c0 in np.arange(0.3, dur - 1, 1.7):
        i = int(c0 * SR)
        ch = np.sin(2 * np.pi * 4300 * tt(0.25)) * (np.sin(2 * np.pi * 30 * tt(0.25)) > 0) * np.exp(-tt(0.25) * 6)
        k[i:i + len(ch)] += ch[: len(k) - i] * 0.06
    return (x * 0.15 + k) * edge_env(len(x), 1.0)


def main():
    voice = load_audio(os.path.join(HERE, "build", "voice.wav"))
    n = int(DUR * SR)
    voice = np.pad(voice, (0, max(0, n - len(voice))))[:n]
    print("music…", flush=True)
    music = build_music()[:n]
    print("sfx…", flush=True)
    fx = build_sfx()[:n]
    # level the score: slow RMS leveller (half-way toward a target), then sit it well under the voice
    mono = music.mean(1)
    win_ = int(3.0 * SR)
    cs = np.concatenate([[0.0], np.cumsum(mono ** 2)])
    idx = np.arange(len(mono))
    lo_, hi_ = np.clip(idx - win_ // 2, 0, len(mono)), np.clip(idx + win_ // 2, 0, len(mono))
    rms = np.sqrt((cs[hi_] - cs[lo_]) / np.maximum(1, hi_ - lo_) + 1e-12)
    target = 10 ** (-37 / 20)
    gain = np.sqrt(target / np.maximum(rms, 1e-4))          # 50 % correction
    gain = np.clip(gain, 0.05, 4.0)
    music = music * lp(gain, 2, 1)[:, None]
    music *= target / (np.sqrt(np.mean(music ** 2)) + 1e-9)
    env = envelope(voice)
    env = env / (np.percentile(env, 95) + 1e-9)
    duck = lp(1.0 - 0.55 * np.clip(env, 0, 1), 5, 1)
    music *= duck[:, None]
    fx = fx / (np.max(np.abs(fx)) + 1e-9) * 0.35
    v = voice / (np.max(np.abs(voice)) + 1e-9) * 0.9
    mix = np.stack([v, v], axis=1) + music + fx
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    out = os.path.join(HERE, "build", "mix_raw.wav")
    wavfile.write(out, SR, (mix * 32767 * 0.95).astype(np.int16))
    print("wrote", out)


if __name__ == "__main__":
    main()
