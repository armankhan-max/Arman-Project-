"""Music score + SFX + ambience for 'What If You Swapped Bodies With an Abusive Mother?' (German).

Reuses the synth instruments/cues from video/audio.py. Every SFX event comes from scenes.SFX,
whip transitions get a whoosh automatically. Output: 44.1 kHz stereo wav (not loudness-normalised;
the mux step does a two-pass loudnorm to -14 LUFS).
"""
import os
import subprocess
import sys

import numpy as np
from scipy import signal
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "..", "..", "video"))
import audio as A  # noqa: E402  (video/audio.py synth toolkit)
from audio import (SR, Track, tt, noise, lp, hp, bp, midi, nm, fz, env_adsr, pluck, marimba, bell_tone, pad, bass,
                   kick, clap, heartbeat, whoosh, pop, click, ding, chime_sparkle, buzzer, error_beep, tape_rewind,
                   crunch, tick, hit, riser, bulb_buzz, crickets, wind, cue_tense, cue_curious, cue_night, cue_warm,
                   cue_tension, cue_hope, cue_roadtrip, final_chord, fade_region, load_audio, envelope)  # noqa: E402

WORK = os.environ.get("VIDEO_WORK", "/tmp/claude-0/s/431173109263/scratchpad/work")
rng = np.random.default_rng(7)


# ------------------------------------------------------------------ extra SFX
def step(hard=False):
    d = 0.22
    t = tt(d)
    th = lp(kick(d, 95 if hard else 75, 45), 400) * (1.0 if hard else 0.7)
    sc = bp(noise(d), 700, 3500) * np.exp(-t * (45 if hard else 60)) * (0.5 if hard else 0.25)
    if hard:
        sc += bp(noise(d), 2500, 7000) * np.exp(-t * 120) * 0.6
    return (th + sc) * 0.8


def heel():
    d = 0.18
    t = tt(d)
    x = bp(noise(d), 2200, 8000) * np.exp(-t * 140) * 1.2 + np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 90) * 0.3
    return x + lp(kick(d, 120, 60), 500) * 0.25


def run_steps():
    out = np.zeros(int(2.2 * SR))
    for k in range(9):
        s = step(k % 2 == 0) * (0.6 + 0.4 * k / 9)
        j = int(k * 0.22 * SR)
        out[j:j + len(s)] += s[: len(out) - j]
    return out


def door_slam():
    d = 1.0
    t = tt(d)
    x = hit(1.0)[: len(t)] * 1.2 + lp(noise(d), 2500) * np.exp(-t * 18) * 0.8
    rattle = bp(noise(d), 1500, 5000) * np.exp(-t * 9) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t)) * 0.25
    return x + rattle


def locker_slam():
    d = 1.4
    t = tt(d)
    metal = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dk) * g
                for f, dk, g in ((523, 4, 0.5), (1187, 6, 0.35), (1764, 8, 0.25), (2711, 11, 0.2), (311, 3, 0.3)))
    return np.pad(door_slam(), (0, len(t)))[: len(t)] * 0.9 + metal * 0.5


def sting(kind="tense"):
    d = 3.0
    if kind == "tense":
        names = ["A2", "C3", "D#3", "F#3", "A3", "C4"]
    elif kind == "low":
        names = ["C2", "C#2", "G2", "C3"]
    else:
        names = ["D3", "F#3", "A3", "D4", "F#4", "A4"]
    x = pad(fz(names), d, 0.02, 2.6, 0.9 if kind != "low" else 0.4)
    x[: int(1.2 * SR)] += hit(0.8)[: int(1.2 * SR)] * (0.9 if kind != "hope" else 0.3)
    if kind == "hope":
        x[: int(1.4 * SR)] += chime_sparkle(0.6)[: int(1.4 * SR)]
    return x


def boom():
    d = 2.2
    t = tt(d)
    sub = np.sin(2 * np.pi * np.cumsum(55 * np.exp(-t * 1.5) + 28) / SR) * np.exp(-t * 2.0)
    return hit(1.0)[: len(t)] * 0.9 if False else sub * 0.9 + np.pad(hit(1.0), (0, len(t)))[: len(t)] * 0.8 + \
        lp(noise(d), 900) * np.exp(-t * 4) * 0.4


def tick_loop(dur=7.0):
    out = np.zeros(int(dur * SR))
    k = 0
    tt_ = 0.0
    while tt_ < dur - 0.1:
        s = marimba(2100 if k % 2 == 0 else 1600, 0.05) * 0.5 + click(0.4)[: int(0.03 * SR)].sum() * 0
        j = int(tt_ * SR)
        out[j:j + len(s)] += s[: len(out) - j]
        tt_ += 0.5
        k += 1
    e = np.minimum(1, (dur - tt(dur)) / 1.5)
    return out * e


def paper_rip():
    d = 1.4
    t = tt(d)
    crackle = (rng.random(len(t)) < 0.02).astype(float)
    crackle = lp(crackle, 5000) * 4
    x = bp(noise(d), 1200, 7000) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * t))) * 0.6 + crackle
    return x * np.minimum(1, np.minimum(t / 0.05, (d - t) / 0.3))


def glass_crack():
    d = 1.0
    t = tt(d)
    ping = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 14) for f in (3100, 4410, 5230)) * 0.15
    return crunch(1.0)[: len(t)] if False else np.pad(crunch(1.2), (0, len(t)))[: len(t)] + ping + \
        np.pad(hit(0.5), (0, len(t)))[: len(t)] * 0.4


def flicker():
    d = 1.2
    t = tt(d)
    gate = (np.sin(2 * np.pi * 9 * t + 3 * np.sin(2 * np.pi * 2.3 * t)) > 0.2).astype(float)
    gate = lp(gate, 200)
    x = bulb_buzz(d, 1.0) * gate * 0.5
    for c0 in (0.05, 0.42, 0.8):
        j = int(c0 * SR)
        cl = click(1.0)
        x[j:j + len(cl)] += cl
    return x


def swoosh_magic():
    d = 2.2
    out = np.zeros(int(d * SR))
    w = whoosh(1.2, True, 0.7)
    out[: len(w)] += w
    ch = chime_sparkle(0.8)
    j = int(0.8 * SR)
    out[j:j + len(ch)] += ch[: len(out) - j]
    r = riser(1.0, 0.4)
    out[: len(r)] += r
    return out


def birds(dur=5.0):
    out = np.zeros(int(dur * SR))
    tt_ = 0.2
    while tt_ < dur - 0.5:
        n = rng.integers(2, 5)
        f0 = rng.uniform(2800, 4200)
        for k in range(n):
            d = rng.uniform(0.05, 0.11)
            t = tt(d)
            f = f0 * (1 + 0.35 * np.sin(np.pi * t / d)) * rng.uniform(0.95, 1.08)
            ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
            j = int((tt_ + k * 0.13) * SR)
            out[j:j + len(ch)] += ch[: len(out) - j] * 0.4
        tt_ += rng.uniform(0.5, 1.2)
    return out * np.minimum(1, np.minimum(tt(dur) / 0.5, (dur - tt(dur)) / 1.0))


def smug_sting():
    out = np.zeros(int(1.6 * SR))
    for k, m in enumerate((72, 76, 79, 84)):
        s = marimba(midi(m), 0.6) * 0.55
        j = int(k * 0.07 * SR)
        out[j:j + len(s)] += s
    p = pop(900, 0.4)
    out[int(0.32 * SR):int(0.32 * SR) + len(p)] += p
    return out


def stomp():
    return np.pad(hit(1.0), (0, 0)) * 1.0 + np.pad(step(True), (0, len(hit(1.0)) - len(step(True)))) * 0.8


def vibrate():
    d = 1.8
    t = tt(d)
    gate = ((t % 0.6) < 0.4).astype(float)
    gate = lp(gate, 80)
    x = signal.square(2 * np.pi * 165 * t) * 0.4 + np.sin(2 * np.pi * 82 * t) * 0.6
    return lp(x, 900) * gate * 0.7


def ding_many():
    out = np.zeros(int(2.4 * SR))
    tt_ = 0.0
    k = 0
    while tt_ < 1.7:
        d = ding(1568 if k % 2 else 1318.5, 0.35)
        j = int(tt_ * SR)
        out[j:j + len(d)] += d[: len(out) - j]
        tt_ += max(0.05, 0.16 * (0.9 ** k))
        k += 1
    return out


def stamp():
    d = 0.6
    t = tt(d)
    return np.pad(kick(0.4, 140, 50), (0, len(t)))[: len(t)] + lp(noise(d), 3000) * np.exp(-t * 35) * 0.6


def fall_thud():
    d = 1.2
    out = np.pad(hit(1.0), (0, 0))[: int(d * SR)]
    s = step(True)
    j = int(0.18 * SR)
    out[j:j + len(s)] += s * 0.6
    return out


def zap():
    d = 0.5
    t = tt(d)
    f = 120 + 60 * rng.standard_normal(len(t)).cumsum() / np.sqrt(len(t))
    x = signal.sawtooth(2 * np.pi * np.cumsum(np.abs(f) + 80) / SR)
    gate = (rng.random(len(t)) < 0.6).astype(float)
    gate = lp(gate, 400)
    return lp(x * gate + hp(noise(d), 3000) * 0.4, 6000) * np.exp(-t * 3) * 0.7


def typing(dur=2.6):
    out = np.zeros(int(dur * SR))
    tt_ = 0.0
    while tt_ < dur - 0.05:
        c = click(1.0) * rng.uniform(0.4, 1.0)
        th = lp(noise(0.03), 1200) * np.exp(-tt(0.03) * 150) * 0.4
        j = int(tt_ * SR)
        out[j:j + len(c)] += c[: len(out) - j]
        out[j:j + len(th)] += th[: len(out) - j]
        tt_ += rng.uniform(0.06, 0.16)
    return out * 0.8


def applause(dur=4.0):
    out = np.zeros(int(dur * SR))
    for _ in range(int(dur * 60)):
        c = clap(1.0) * rng.uniform(0.2, 0.8)
        j = int(rng.uniform(0, dur - 0.2) * SR)
        out[j:j + len(c)] += c
    out += bp(noise(dur), 800, 5000) * 0.15
    return out * np.minimum(1, np.minimum(tt(dur) / 0.3, (dur - tt(dur)) / 1.5)) * 0.8


def school_bell():
    d = 2.2
    t = tt(d)
    x = signal.square(2 * np.pi * 1050 * t) * (0.5 + 0.5 * signal.square(2 * np.pi * 22 * t))
    return lp(x, 4000) * np.minimum(1, np.minimum(t / 0.02, (d - t) / 0.3)) * 0.25


def boing():
    d = 0.8
    t = tt(d)
    f = 180 + 120 * np.exp(-t * 3) * np.sin(2 * np.pi * 14 * t)
    return np.sin(2 * np.pi * np.cumsum(f + 140) / SR) * np.exp(-t * 4) * 0.7


def ringtone(dur=3.6):
    out = np.zeros(int(dur * SR))
    mel = (76, 79, 84, 79, 76, 72)
    tt_ = 0.0
    while tt_ < dur - 0.3:
        for k, m in enumerate(mel):
            s = marimba(midi(m), 0.25) * 0.5
            j = int((tt_ + k * 0.14) * SR)
            out[j:j + len(s)] += s[: len(out) - j]
        tt_ += 1.2
    return out


def hangup():
    out = np.zeros(int(1.6 * SR))
    for k in range(3):
        t = tt(0.25)
        b = np.sin(2 * np.pi * 425 * t) * env_adsr(len(t), 0.005, 0.01, 1.0, 0.02)
        j = int(k * 0.5 * SR)
        out[j:j + len(b)] += b * 0.35
    c = click(1.0)
    out[: len(c)] += c
    return out


def pencil():
    d = 1.2
    t = tt(d)
    mod = 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 5.5 * t + np.sin(2 * np.pi * 1.3 * t)))
    return bp(noise(d), 2500, 8000) * mod * np.minimum(1, np.minimum(t / 0.05, (d - t) / 0.2)) * 0.35


def rain(dur=10.0):
    x = lp(hp(noise(dur), 400), 6000) * 0.25
    drops = (rng.random(int(dur * SR)) < 0.002).astype(float)
    x += bp(drops, 1500, 6000) * 2
    return x * np.minimum(1, np.minimum(tt(dur) / 1.5, (dur - tt(dur)) / 2.0))


def glass_slide():
    d = 0.9
    t = tt(d)
    f = 600 + 900 * t / d
    x = bp(noise(d), 500, 3500) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.1
    return x * np.sin(np.pi * t / d) * 0.8


def splash():
    d = 1.3
    t = tt(d)
    x = lp(noise(d), 2500) * np.exp(-t * 5) * 1.0
    for _ in range(14):
        bd = rng.uniform(0.04, 0.08)
        bt = tt(bd)
        f = rng.uniform(500, 1400) * (1 + 2 * bt / bd)
        b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-bt * 40) * 0.3
        j = int(rng.uniform(0.05, 0.9) * SR)
        x[j:j + len(b)] += b
    return x


def steam():
    d = 2.2
    t = tt(d)
    return hp(noise(d), 2500) * np.minimum(1, np.minimum(t / 0.3, (d - t) / 0.8)) * 0.35


def sad_piano():
    out = np.zeros(int(6.0 * SR))
    seq = [(57, 0.0), (64, 0.45), (69, 0.9), (72, 1.35), (71, 2.2), (67, 2.65), (64, 3.1), (65, 3.6)]
    for m, at in seq:
        s = pluck(midi(m), 2.4, 0.5, 2.0) * 0.5
        s[: int(2.0 * SR)] += bell_tone(midi(m), 2.0) * 0.08
        j = int(at * SR)
        out[j:j + len(s)] += s[: len(out) - j]
    return out


def knock():
    out = np.zeros(int(0.9 * SR))
    for k in range(3):
        d = 0.12
        t = tt(d)
        s = (np.sin(2 * np.pi * 190 * t) * 0.8 + bp(noise(d), 300, 2500) * 0.6) * np.exp(-t * 45)
        j = int(k * 0.22 * SR)
        out[j:j + len(s)] += s
    return out


def record_scratch():
    d = 0.6
    t = tt(d)
    sp = np.where(t < 0.25, 1 - t / 0.25 * 1.6, -0.6 + (t - 0.25) * 2)
    f = 300 + 900 * np.abs(sp)
    x = signal.sawtooth(2 * np.pi * np.cumsum(f) / SR) * 0.3 + bp(noise(d), 1000, 6000) * np.abs(sp) * 0.6
    return lp(x, 5000) * np.exp(-t * 2) * 0.8


def humming(dur=4.0):
    return bulb_buzz(dur, 1.0) * 0.4 + lp(noise(dur), 150) * 0.1


def vo_clip(name, chunks_gap=0.07, pitch_wobble=False):
    path = os.path.join(WORK, "build", "fxvo", name + ".mp3")
    x = load_audio(path)
    # gate: keep voiced parts only, concatenated with short gaps
    fr = 512
    n = len(x) // fr
    r = np.sqrt((x[: n * fr].reshape(n, fr) ** 2).mean(1))
    on = r > 0.012
    segs = []
    i = 0
    while i < n:
        if on[i]:
            j = i
            while j < n and on[j]:
                j += 1
            segs.append(x[max(0, i - 2) * fr:min(n, j + 3) * fr])
            i = j
        else:
            i += 1
    gap = np.zeros(int(chunks_gap * SR))
    y = np.concatenate([np.concatenate([s, gap]) for s in segs]) if segs else x
    return y


def scream(which):
    a = vo_clip("scream_l")
    if which == "both":
        b = vo_clip("scream_m")
        n = max(len(a), len(b) + int(0.12 * SR))
        out = np.zeros(n)
        out[: len(a)] += a
        out[int(0.12 * SR):int(0.12 * SR) + len(b)] += b
        a = out
    # small-room echo
    out = np.zeros(len(a) + int(0.5 * SR))
    for dly, g in ((0.0, 1.0), (0.09, 0.28), (0.17, 0.15), (0.29, 0.07)):
        j = int(dly * SR)
        out[j:j + len(a)] += lp(a, 6000) * g
    return out * 1.6


def crowd_ooh():
    parts = [vo_clip(f"aww{k}") for k in range(1, 6)]
    n = max(len(p) for p in parts) + int(0.3 * SR)
    out = np.zeros(n)
    for k, p in enumerate(parts):
        j = int(k * 0.035 * SR)
        out[j:j + len(p)] += p * 0.45
    return lp(out, 5000) * 1.2


FX = {
    "riser_long": lambda: riser(4.0, 0.6),
    "boom": boom,
    "tick_loop": tick_loop,
    "step_soft": lambda: step(False),
    "step_hard": lambda: step(True),
    "heartbeat": lambda: np.concatenate([heartbeat(1.0), heartbeat(0.8)]),
    "door_slam": door_slam,
    "sting": lambda: sting("tense"),
    "sting_low": lambda: sting("low"),
    "sting_hope": lambda: sting("hope"),
    "paper_rip": paper_rip,
    "whoosh": lambda: whoosh(0.55, True, 0.7),
    "glass_crack": glass_crack,
    "hum": humming,
    "flicker": flicker,
    "swoosh_magic": swoosh_magic,
    "birds": birds,
    "pop": lambda: pop(700, 0.6),
    "run_steps": run_steps,
    "scream_l": lambda: scream("l"),
    "scream_both": lambda: scream("both"),
    "aww": crowd_ooh,
    "smug_sting": smug_sting,
    "stomp": stomp,
    "tap": lambda: tick(1.0) * 0.8 + np.pad(click(0.4), (0, len(tick(1.0)) - len(click(0.4))))
    if len(tick(1.0)) >= len(click(0.4)) else tick(1.0),
    "sparkle": lambda: chime_sparkle(0.6),
    "vibrate": vibrate,
    "ding_many": ding_many,
    "msg_pop": lambda: pop(1000, 0.5),
    "notif": lambda: ding(1568, 0.5),
    "error": lambda: error_beep(0.5),
    "stamp": stamp,
    "heel": heel,
    "fall_thud": fall_thud,
    "rewind": lambda: tape_rewind(1.4, 0.5),
    "zap": zap,
    "buzzer": lambda: buzzer(0.5),
    "typing": typing,
    "ding": lambda: ding(1318.5, 0.6),
    "click": lambda: click(0.8),
    "applause": applause,
    "school_bell": school_bell,
    "boing": boing,
    "locker_slam": locker_slam,
    "thud_heavy": lambda: hit(1.0),
    "ringtone": ringtone,
    "hangup": hangup,
    "pencil": pencil,
    "chime": lambda: chime_sparkle(0.6),
    "rain": rain,
    "glass_slide": glass_slide,
    "splash": splash,
    "riser": lambda: riser(2.0, 0.6),
    "steam": steam,
    "sad_piano": sad_piano,
    "thud": lambda: lp(kick(0.4, 85, 40), 500) * 0.9,
    "knock": knock,
    "swipe": lambda: whoosh(0.3, True, 0.6),
    "record_scratch": record_scratch,
}


LEVEL = {
    "boom": 1.0, "door_slam": 0.95, "locker_slam": 0.95, "stomp": 0.85, "thud_heavy": 0.95, "fall_thud": 0.9,
    "sting": 0.8, "sting_low": 0.85, "sting_hope": 0.7, "smug_sting": 0.6, "riser_long": 0.6, "riser": 0.6,
    "step_soft": 0.45, "step_hard": 0.65, "heel": 0.45, "run_steps": 0.6, "heartbeat": 0.9,
    "pop": 0.45, "msg_pop": 0.45, "tap": 0.4, "click": 0.4, "notif": 0.5, "ding": 0.5, "ding_many": 0.55,
    "error": 0.45, "buzzer": 0.5, "zap": 0.55, "sparkle": 0.5, "chime": 0.5, "swoosh_magic": 0.7,
    "whoosh": 0.5, "swipe": 0.45, "rewind": 0.6, "record_scratch": 0.7, "boing": 0.6,
    "tick_loop": 0.45, "hum": 0.3, "rain": 0.35, "birds": 0.35, "typing": 0.45, "applause": 0.6, "steam": 0.4,
    "pencil": 0.4, "flicker": 0.55, "vibrate": 0.6, "ringtone": 0.6, "hangup": 0.5, "school_bell": 0.5,
    "paper_rip": 0.6, "glass_crack": 0.75, "glass_slide": 0.5, "splash": 0.7, "stamp": 0.8, "thud": 0.7,
    "knock": 0.8, "scream_l": 0.9, "scream_both": 0.95, "aww": 0.8, "sad_piano": 0.7,
}


# ------------------------------------------------------------------ score
def make_remap():
    """Map a time on the original (v1, slower) timeline to the current timeline, via line start/end knots."""
    import json
    bd = os.path.join(WORK, "build")
    old = json.load(open(os.path.join(bd, "lines_v1.json")))
    new = json.load(open(os.path.join(bd, "lines.json")))
    xo, xn = [0.0], [0.0]
    for lo, ln in zip(old["lines"], new["lines"]):
        for ko in ("s", "e"):
            if lo[ko] > xo[-1] + 1e-3:
                xo.append(lo[ko])
                xn.append(ln[ko])
    xo.append(old["dur"])
    xn.append(new["dur"])
    return lambda t: float(np.interp(t, xo, xn))


def build_music(dur, S, E):
    T = make_remap()
    m = Track(dur)
    cue_tense(m, T(0.0), T(22.4), 0.85, bpm=64)
    cue_tension(m, T(27.6), T(46.3), bpm=96, gain=0.8)
    cue_night(m, T(46.3), T(103.2))
    cue_tense(m, T(103.2), T(109.8), 0.9, bpm=76)
    cue_curious(m, T(112.4), T(139.2), bpm=90, gain=0.75)
    cue_tension(m, T(139.2), T(158.1), bpm=112, gain=0.9)
    cue_curious(m, T(158.1), T(207.8), bpm=100, gain=0.85)
    cue_roadtrip(m, T(207.8), T(214.7), bpm=112, gain=0.75)
    cue_tension(m, T(214.7), T(242.1), bpm=92, gain=0.8)
    cue_night(m, T(242.1), T(249.0))
    cue_curious(m, T(249.0), T(263.5), bpm=104, gain=0.8)
    cue_tension(m, T(263.5), T(305.4), bpm=96, gain=0.8)
    cue_roadtrip(m, T(305.4), T(318.0), key_shift=2, bpm=118, gain=0.85)
    cue_hope(m, T(319.5), T(329.5), build=0.6)
    cue_curious(m, T(329.5), T(349.6), bpm=96, gain=0.7)
    cue_tense(m, T(349.6), T(387.0), 0.75, bpm=60)
    cue_tense(m, T(387.0), T(412.4), 1.0, bpm=66)
    cue_night(m, T(412.4), T(470.7))
    cue_curious(m, T(470.7), T(480.8), bpm=88, gain=0.55)
    cue_tension(m, T(483.0), T(498.4), bpm=112, gain=1.0)
    cue_warm(m, T(508.6), T(527.8), bpm=72)
    cue_hope(m, T(527.8), T(562.4), build=0.0)
    cue_tense(m, T(562.4), T(566.7), 0.6, bpm=70)
    cue_hope(m, T(566.7), T(577.2), build=0.3)
    cue_warm(m, T(580.5), T(610.0), bpm=84)
    cue_tense(m, T(610.0), T(613.0), 0.7, bpm=72)
    cue_hope(m, T(613.0), T(655.0), build=0.35)
    final_chord(m, T(655.2), ["D3", "F#3", "A3", "D4"], 0.5, 4.0)
    cue_night(m, T(659.0), dur)
    x = m.stereo(int(dur * SR))
    # hard silences for impact
    x = fade_region(x, T(22.4), T(27.5), 0.4)       # counting the steps: only footsteps
    x = fade_region(x, T(109.8), T(112.4), 0.3)     # 'dann wird alles schwarz'
    x = fade_region(x, T(318.0), T(319.5), 0.2)     # 'dann wird er still'
    x = fade_region(x, T(498.5), T(508.5), 0.25)    # she stops herself
    x = fade_region(x, T(577.2), T(580.5), 0.3)     # counting steps again
    return x


def build_ambience(dur):
    T = make_remap()
    a = Track(dur)

    def bed(s0, s1, x, g, pan=0.0):
        n = int((s1 - s0) * SR)
        x = x[:n]
        tx = np.arange(len(x)) / SR
        e = np.clip(np.minimum(tx / 1.0, (len(x) / SR - tx) / 1.0), 0, 1)
        a.add(x * e, s0, g, pan)

    for s0, s1 in ((72.7, 112.4), (403.2, 470.7), (562.4, 566.8)):
        s0, s1 = T(s0), T(s1)
        bed(s0, s1, crickets(s1 - s0 + 0.1), 0.05, 0.3)
    # office hum / murmur
    o0, o1 = T(254.6), T(329.6)
    d = o1 - o0
    murmur = bp(noise(d), 250, 1400) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * tt(d)))
    bed(o0, o1, lp(noise(d), 180) * 0.6 + murmur * 0.25, 0.07)
    # school corridor murmur
    q0, q1 = T(329.6), T(387.0)
    d = q1 - q0
    t = tt(d)
    mur = bp(noise(d), 300, 1800) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 2.7 * t) * np.sin(2 * np.pi * 0.9 * t)))
    bed(q0, q1, mur, 0.08)
    # room tone everywhere else (very low)
    rt = lp(noise(dur), 300) * 0.5
    a.add(rt, 0.0, 0.015)
    return a.stereo(int(dur * SR))


def build_sfx(dur, events, whips):
    s = Track(dur)
    cache = {}
    for (t, name, g) in events:
        fn = FX.get(name)
        if fn is None:
            print("unknown sfx", name, "-> pop")
            fn = FX["pop"]
        x = fn()
        x = x / (np.max(np.abs(x)) or 1.0) * LEVEL.get(name, 0.7)
        pan = float(np.clip(rng.normal(0, 0.15), -0.35, 0.35))
        s.add(x, t, g, pan)
    for t in whips:
        w = whoosh(0.42, True, 0.55)
        s.add(w / (np.max(np.abs(w)) or 1.0) * 0.5, t - 0.18, 0.8, pan=0.2)
    return s.stereo(int(dur * SR))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(WORK, "build", "mix.wav")
    import scenes
    import stage
    voice = load_audio(os.path.join(WORK, "build", "voice.wav"))
    dur = len(voice) / SR
    print("dur", dur, flush=True)
    print("music…", flush=True)
    music = build_music(dur, stage.S, stage.E)
    print("sfx…", flush=True)
    whips = [s[0] for s in stage.SHOTS if s[2] == "whip"]
    flashes = [s[0] for s in stage.SHOTS if s[2] == "flash"]
    ev = list(scenes.SFX) + [(t, "whoosh", 0.35) for t in flashes]
    fx = build_sfx(dur, ev, whips)
    print("ambience…", flush=True)
    amb = build_ambience(dur)
    n = min(len(voice), len(music), len(fx), len(amb))
    voice, music, fx, amb = voice[:n], music[:n], fx[:n], amb[:n]

    def norm(x, peak):
        m = np.max(np.abs(x)) or 1.0
        return x / m * peak

    music = norm(music, 1.0)
    env = envelope(voice)
    env = env / (np.percentile(env, 95) + 1e-9)
    duck = 1.0 - 0.62 * np.clip(env, 0, 1)
    duck = lp(duck, 5, 1)
    music *= (0.36 * duck)[:, None]
    fx = fx * 0.5
    fduck = 1.0 - 0.3 * np.clip(env, 0, 1)
    fx *= lp(fduck, 8, 1)[:, None]
    amb = norm(amb, 0.18)
    vpk = np.max(np.abs(voice)) or 1.0
    v = voice / vpk * 0.9
    mix = np.stack([v, v], axis=1) + music + fx + amb
    mix = np.tanh(mix * 1.05) / np.tanh(1.05)
    wavfile.write(out, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
    print("wrote", out, flush=True)


if __name__ == "__main__":
    main()
