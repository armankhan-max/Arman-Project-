"""Original synthesized soundtrack + gameplay SFX, locked to the beat grid.
Everything is generated from scratch with numpy (no samples, no third-party
music), so the soundtrack is fully original and copyright-free."""
import math
import sys
import numpy as np
from scipy import signal
from scipy.io import wavfile

from timeline import (BEAT, BAR, TOTAL_BARS, TOTAL_TIME, SECTIONS, EVENTS, PREVIEW_OFFSET,
                      LEVEL_SEC)

SR = 44100
N = int((TOTAL_TIME + 2.0) * SR)
rng = np.random.default_rng(1234)

CHORDS = [[62, 66, 69], [61, 64, 69], [62, 66, 71], [62, 67, 71]]   # D  A  Bm  G
ROOTS = [38, 33, 35, 31]


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def tsamp(t):
    return int(round(t * SR))


class Bus:
    def __init__(self):
        self.L = np.zeros(N, np.float32)
        self.R = np.zeros(N, np.float32)

    def add(self, t, x, gain=1.0, pan=0.0):
        """pan -1..1 (equal power). x may be mono (n,) or stereo (n,2)."""
        i = tsamp(t)
        if i >= N:
            return
        if x.ndim == 1:
            gl = math.cos((pan + 1) * math.pi / 4) * math.sqrt(2)
            gr = math.sin((pan + 1) * math.pi / 4) * math.sqrt(2)
            xl, xr = x * gl, x * gr
        else:
            xl, xr = x[:, 0], x[:, 1]
        if i < 0:
            xl, xr = xl[-i:], xr[-i:]
            i = 0
        n = min(len(xl), N - i)
        self.L[i:i + n] += gain * xl[:n]
        self.R[i:i + n] += gain * xr[:n]


def polyblep_saw(freq, n, phase0=0.0):
    dt = freq / SR
    t = (phase0 + dt * np.arange(n)) % 1.0
    y = 2 * t - 1
    m1 = t < dt
    x = t[m1] / dt
    y[m1] -= x + x - x * x - 1
    m2 = t > 1 - dt
    x = (t[m2] - 1) / dt
    y[m2] -= x * x + x + x + 1
    return y


def lowpass(x, fc, order=2):
    fc = min(fc, SR * 0.45)
    sos = signal.butter(order, fc, 'low', fs=SR, output='sos')
    return signal.sosfilt(sos, x)


def highpass(x, fc, order=2):
    sos = signal.butter(order, fc, 'high', fs=SR, output='sos')
    return signal.sosfilt(sos, x)


def bandpass(x, lo, hi, order=2):
    sos = signal.butter(order, [lo, hi], 'band', fs=SR, output='sos')
    return signal.sosfilt(sos, x)


def adsr(n, a, d, s, r, hold):
    """hold = seconds before release begins."""
    t = np.arange(n) / SR
    e = np.where(t < a, t / max(a, 1e-4), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rel = t > hold
    e[rel] *= np.exp(-(t[rel] - hold) / max(r, 1e-4))
    return e


_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


# ----------------------------------------------------------------- instruments
def kick():
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 46 + 120 * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 6.5)
    click = rng.standard_normal(n) * np.exp(-t * 400) * 0.35
    return np.tanh((body + highpass(click, 1500)) * 1.6) * 0.9


def clap():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    env = np.zeros(n)
    for k, off in enumerate((0, 0.011, 0.022)):
        m = t >= off
        env[m] += np.exp(-(t[m] - off) * 160) * (0.8 if k < 2 else 1)
    env += np.exp(-t * 18) * 0.35 * (t > 0.022)
    x = bandpass(nz * env, 900, 3200)
    return x / np.max(np.abs(x)) * 0.6


def snare():
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.5
    nz = bandpass(rng.standard_normal(n), 1200, 7000) * np.exp(-t * 22)
    x = tone + nz
    return x / np.max(np.abs(x)) * 0.55


def hat(open_=False):
    n = int((0.25 if open_ else 0.06) * SR)
    t = np.arange(n) / SR
    x = highpass(rng.standard_normal(n), 7500, 4) * np.exp(-t * (14 if open_ else 70))
    return x / np.max(np.abs(x)) * (0.28 if open_ else 0.22)


def shaker():
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / 0.09, 0, 1)) ** 2
    x = bandpass(rng.standard_normal(n), 4000, 11000) * env
    return x / np.max(np.abs(x)) * 0.16


def pluck(m, length=0.45, bright=1.0):
    def make():
        n = int(length * SR)
        t = np.arange(n) / SR
        f = mtof(m)
        y = np.zeros(n)
        for k in range(1, 14):
            if f * k > 15000:
                break
            y += (1.0 / k) * np.sin(2 * np.pi * f * k * t + k) * np.exp(-t * (5 + 2.6 * k / bright))
        y *= np.minimum(1, t / 0.003)
        return y * 0.32
    return cached(('pluck', m, length, bright), make)


def bell(m, length=2.0):
    def make():
        n = int(length * SR)
        t = np.arange(n) / SR
        f = mtof(m)
        y = (np.sin(2 * np.pi * f * t) * np.exp(-t * 1.6) +
             0.5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t * 2.5) +
             0.25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 4) +
             0.18 * np.sin(2 * np.pi * f * 4.2 * t) * np.exp(-t * 6))
        y *= np.minimum(1, t / 0.002)
        return y * 0.28
    return cached(('bell', m, length), make)


def bass_note(m, dur):
    def make():
        n = int((dur + 0.08) * SR)
        f = mtof(m)
        saw = polyblep_saw(f, n)
        sub = np.sin(2 * np.pi * f * np.arange(n) / SR)
        env = adsr(n, 0.004, 0.18, 0.75, 0.04, dur)
        x = lowpass(saw * 0.55, 380 + 900 * 0.5) * 0.8 + sub * 0.75
        return np.tanh(x * env * 1.3) * 0.5
    return cached(('bass', m, round(dur, 3)), make)


def pad_chord(notes, dur, bright):
    def make():
        n = int((dur + 1.2) * SR)
        outL = np.zeros(n)
        outR = np.zeros(n)
        for m in notes + [notes[0] - 12]:
            f = mtof(m)
            for det, pan in ((-0.09, -0.8), (0.0, 0.0), (0.085, 0.8)):
                ff = f * 2 ** (det / 12)
                w = polyblep_saw(ff, n, rng.random())
                outL += w * (1 - pan) * 0.5
                outR += w * (1 + pan) * 0.5
        env = adsr(n, 0.35, 1.0, 0.85, 0.5, dur)
        fc = 700 + 2400 * bright
        L = lowpass(outL, fc) * env
        R = lowpass(outR, fc) * env
        return np.stack([L, R], 1) * 0.055
    return cached(('pad', tuple(notes), round(dur, 3), round(bright, 2)), make)


def lead_note(m, dur):
    def make():
        n = int((dur + 0.25) * SR)
        t = np.arange(n) / SR
        f = mtof(m)
        vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.15) / 0.2, 0, 1)
        ph = np.cumsum(f * vib) / SR
        saw = 2 * (ph % 1.0) - 1
        sq = np.sign(np.sin(2 * np.pi * ph)) * 0.6
        saw2 = 2 * ((ph * 1.004) % 1.0) - 1
        x = lowpass(saw * 0.5 + saw2 * 0.4 + sq * 0.35, 2600)
        env = adsr(n, 0.012, 0.3, 0.7, 0.12, dur)
        return x * env * 0.16
    return cached(('lead', m, round(dur, 3)), make)


def riser(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    nz = rng.standard_normal(n)
    out = np.zeros(n)
    blk = 2048
    for i in range(0, n, blk):
        fc = 300 + 7000 * (u[i] ** 2)
        seg = nz[i:i + blk + 512]
        out[i:i + blk] = bandpass(seg, fc * 0.7, min(fc * 1.4, 20000))[:len(out[i:i + blk])]
    f = 150 + 900 * u ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    return (out * 0.5 + tone) * (u ** 1.6) * 0.55


def downlifter(dur):
    return riser(dur)[::-1] * 0.8


def impact(strength=1.0):
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (38 + 40 * np.exp(-t * 8)) * t) * np.exp(-t * 2.2)
    crash = highpass(rng.standard_normal(n), 3500) * np.exp(-t * 2.0) * 0.3
    return (boom * 0.7 + crash) * strength * 0.6


def whoosh(dur=0.7, up=True):
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    nz = rng.standard_normal(n)
    out = np.zeros(n)
    blk = 1024
    for i in range(0, n, blk):
        uu = u[i] if up else 1 - u[i]
        fc = 500 + 3500 * uu
        out[i:i + blk] = bandpass(nz[i:i + blk + 256], fc * 0.6, fc * 1.6)[:len(out[i:i + blk])]
    env = np.sin(np.pi * u) ** 2
    return out * env * 0.5


# ----------------------------------------------------------------- arrangement
def sec_of_bar(b):
    for s in SECTIONS:
        if s['start'] <= b < s['start'] + s['n']:
            return s
    return SECTIONS[-1]


def arrangement(b):
    s = sec_of_bar(b)
    k = s['kind']
    rel = b - s['start']
    A = dict(kick=0, clap=0, hoff=0, h16=0, bass=0, bass_mode='off8', pad=1.0, arp=0, arp16=False,
             lead=0, shaker=0, bright=0.6, kick_half=False, bell=0)
    if k == 'preview':
        A.update(kick=1, clap=1, hoff=1, h16=0.6, bass=1, arp=0.9, arp16=True, lead=1, bright=0.75 + 0.06 * rel)
    elif k in ('title', 'tutorial', 'safety'):
        A.update(arp=0.65, bright=0.45, bass=0.45, bass_mode='whole', hoff=0.35 if k == 'title' else 0.2)
    elif k == 'letsgo':
        A.update(arp=0.85, arp16=True, bright=0.55 + 0.2 * rel, bass=0.6, bass_mode='quarter',
                 kick=1 if rel == 1 else 0, hoff=0.5)
    elif k == 'level':
        lv = s['level']
        n = s['n']
        if lv == 0:
            A.update(kick=1, bass=0.9, bass_mode='quarter', hoff=1, bright=0.7)
            if rel >= 2:
                A.update(arp=0.8, clap=0.7)
            if rel >= 18:
                A.update(h16=0.4, bass_mode='off8', arp16=True)
            if rel >= n - 2:
                A.update(kick=0, clap=0, h16=0, bass_mode='whole', bright=0.5)
        elif lv in (1, 2):
            A.update(kick=1, clap=1, hoff=1, h16=0.6 if lv == 1 else 0.9, bass=1, arp=0.85, arp16=True,
                     bright=0.8 if lv == 1 else 0.92)
            if rel >= 2:
                if lv == 1 and (rel // 8) % 2 == 1:
                    A['lead'] = 1
                if lv == 2 and ((rel - 2) // 8) % 2 == 0:
                    A['lead'] = 1
            if rel < 2:
                A.update(lead=0, h16=0.3)
            if rel >= n - 2:
                A.update(kick=0, clap=0, h16=0, lead=0, bass_mode='whole', bright=0.55)
        else:
            A.update(pad=0.9, arp=0.55, bright=0.42, shaker=0.5, bass=0.5, bass_mode='whole')
            if rel < 8:
                A.update(kick=0.45, kick_half=True)
    elif k == 'card':
        A.update(arp=0.7, arp16=True, bright=0.5, bass=0.0, hoff=0.4)
        if s['title'].startswith('FANTASTIC'):
            A.update(arp=0.5, arp16=False, hoff=0, bright=0.4)
    elif k == 'outro':
        A.update(arp=0.4, bright=0.45, bass=0.4, bass_mode='whole', bell=1)
    return A


MELODY = [(0, 69, 1), (1.5, 69, .5), (2, 71, 1), (3, 74, 1), (4, 73, 1.5), (5.5, 71, .5), (6, 69, 2),
          (8, 66, 1), (9, 69, 1), (10, 71, 1), (11, 74, 1), (12, 76, 1.5), (13.5, 74, .5), (14, 71, 2),
          (16, 74, 1), (17, 76, .5), (17.5, 78, 1.5), (19, 76, 1), (20, 76, 1), (21, 73, 1), (22, 69, 2),
          (24, 71, 1), (25, 74, 1), (26, 78, 1), (27, 76, 1), (28, 74, 2), (30, 71, 1), (31, 69, 1)]


def build_music():
    drums, music, verb_send = Bus(), Bus(), Bus()
    sidechain = np.ones(N, np.float32)
    K, CL, SN, HC, HO, SH = kick(), clap(), snare(), hat(False), hat(True), shaker()
    duck = (1 - 0.55 * np.exp(-np.arange(int(0.35 * SR)) / SR / 0.11)).astype(np.float32)

    for b in range(TOTAL_BARS):
        A = arrangement(b)
        t0 = b * BAR
        ci = b % 4
        chord = CHORDS[ci]
        root = ROOTS[ci]
        last = b == TOTAL_BARS - 1
        # pad
        if A['pad'] > 0:
            dur = BAR * (2.5 if last else 1.0)
            music.add(t0, pad_chord(chord, dur, A['bright']), A['pad'] * 0.9)
            verb_send.add(t0, pad_chord(chord, dur, A['bright']), A['pad'] * 0.25)
        for beat in range(4):
            tb = t0 + beat * BEAT
            # kick
            if A['kick'] > 0 and (not A['kick_half'] or beat in (0, 2)):
                drums.add(tb, K, A['kick'] * 0.95)
                i = tsamp(tb)
                n = min(len(duck), N - i)
                sidechain[i:i + n] = np.minimum(sidechain[i:i + n], 1 - (1 - duck[:n]) * A['kick'])
            if A['clap'] > 0 and beat in (1, 3):
                drums.add(tb, CL, A['clap'] * 0.75, 0.05)
                verb_send.add(tb, CL, A['clap'] * 0.15)
            if A['hoff'] > 0:
                drums.add(tb + BEAT / 2, HO, A['hoff'] * 0.7, 0.25)
            if A['h16'] > 0:
                for q in range(4):
                    if q == 2:
                        continue
                    drums.add(tb + q * BEAT / 4, HC, A['h16'] * (0.75 if q % 2 else 0.5), 0.3)
            if A['shaker'] > 0:
                for q in range(2):
                    drums.add(tb + q * BEAT / 2, SH, A['shaker'] * (1.0 if q else 0.6), -0.2)
            # bass
            if A['bass'] > 0:
                if A['bass_mode'] == 'off8':
                    music.add(tb + BEAT / 2, bass_note(root, BEAT * 0.42), A['bass'])
                elif A['bass_mode'] == 'quarter':
                    music.add(tb, bass_note(root, BEAT * 0.8), A['bass'])
                elif A['bass_mode'] == 'whole' and beat == 0:
                    music.add(tb, bass_note(root, BAR * 0.95), A['bass'] * 0.8)
        # arp
        if A['arp'] > 0:
            tones = [chord[0], chord[1], chord[2], chord[0] + 12, chord[1] + 12, chord[2] + 12]
            pat16 = [0, 2, 4, 3, 1, 3, 5, 4, 0, 2, 4, 5, 3, 4, 2, 1]
            pat8 = [0, 2, 3, 4, 5, 4, 3, 2]
            pat = pat16 if A['arp16'] else pat8
            step = BEAT / 4 if A['arp16'] else BEAT / 2
            for i, p in enumerate(pat):
                m = tones[p] + 12
                acc = 1.0 if i % 4 == 0 else 0.7
                x = pluck(m, 0.5, 0.6 + 0.8 * A['bright'])
                pan = -0.35 if i % 2 == 0 else 0.35
                music.add(t0 + i * step, x, A['arp'] * acc * 0.55, pan)
                verb_send.add(t0 + i * step, x, A['arp'] * acc * 0.22, -pan)
        # lead melody (8-bar phrase)
        if A['lead'] > 0:
            ph = b % 8
            for off, m, ln in MELODY:
                if ph * 4 <= off < ph * 4 + 4:
                    tt = t0 + (off - ph * 4) * BEAT
                    x = lead_note(m, ln * BEAT * 0.92)
                    music.add(tt, x, A['lead'] * 0.9, 0.08)
                    verb_send.add(tt, x, A['lead'] * 0.4)
        if A['bell'] > 0:
            ph = b % 8
            for off, m, ln in MELODY[::2]:
                if ph * 4 <= off < ph * 4 + 4:
                    tt = t0 + (off - ph * 4) * BEAT
                    x = bell(m + 12, 2.2)
                    music.add(tt, x, 0.5, 0.15)
                    verb_send.add(tt, x, 0.45)

    # transitions: risers / snare rolls / impacts
    for s in SECTIONS:
        t0 = s['start'] * BAR
        if s['kind'] in ('card', 'letsgo') and not s.get('title', '').startswith('FANTASTIC'):
            dur = s['n'] * BAR
            drums.add(t0, riser(dur), 0.55)
            # accelerating snare roll
            tt, k = t0, 0
            while tt < t0 + dur - 0.01:
                u = (tt - t0) / dur
                step = BEAT if u < 0.5 else BEAT / 2 if u < 0.75 else BEAT / 4 if u < 0.9 else BEAT / 8
                drums.add(tt, SN, 0.18 + 0.5 * u)
                tt += step
        if s['kind'] == 'card' and s.get('title', '').startswith('FANTASTIC'):
            drums.add(t0, downlifter(BAR * 1.5), 0.5)
        if s['kind'] in ('level', 'title', 'outro', 'preview'):
            strength = 0.55 if s['kind'] in ('title', 'outro') or s.get('level') == 3 else 1.0
            drums.add(t0, impact(strength), 0.8)
            verb_send.add(t0, impact(strength) * 0.3, 0.5)
    # 8-bar crashes inside levels
    for s in SECTIONS:
        if s['kind'] == 'level' and s['level'] in (1, 2):
            for rb in range(8, s['n'] - 2, 8):
                drums.add((s['start'] + rb) * BAR, highpass(rng.standard_normal(int(1.5 * SR)), 4000) *
                          np.exp(-np.arange(int(1.5 * SR)) / SR * 2.5) * 0.12, 1.0, 0.2)
    return drums, music, verb_send, sidechain


# ----------------------------------------------------------------- SFX
def chord_at(t):
    return CHORDS[int(t / BAR) % 4]


def sfx_card(t, m, lower=False):
    n = int(0.5 * SR)
    tt = np.arange(n) / SR
    f = (150 if lower else 190) * (1 + 0.9 * np.exp(-tt * 40))
    thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * 0.7
    fm = mtof(m)
    chime = (np.sin(2 * np.pi * fm * tt) + 0.4 * np.sin(2 * np.pi * fm * 2 * tt)) * np.exp(-tt * 9) * 0.35
    click = highpass(rng.standard_normal(n), 3000) * np.exp(-tt * 300) * 0.25
    return thump + chime + click


def sfx_step(m):
    n = int(0.25 * SR)
    tt = np.arange(n) / SR
    f = mtof(m) * (1 + 0.3 * np.exp(-tt * 60))
    tock = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * 0.5
    low = np.sin(2 * np.pi * 95 * tt) * np.exp(-tt * 22) * 0.5
    return tock + low


def sfx_ring(t):
    ch = chord_at(t)
    n = int(1.6 * SR)
    out = np.zeros(n)
    for i, m in enumerate([ch[0] + 24, ch[1] + 24, ch[2] + 24, ch[0] + 36]):
        b = bell(m, 1.4)
        o = int(i * 0.055 * SR)
        out[o:o + len(b)] += b[:n - o] * 0.8
    tt = np.arange(n) / SR
    out += highpass(rng.standard_normal(n), 8000) * np.exp(-tt * 4) * 0.05
    return out


def sfx_beep(f, dur=0.16):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9) * np.minimum(1, tt / 0.004) * 0.35


def build_sfx():
    bus = Bus()
    verb = Bus()

    def place(e, t):
        k = e['kind']
        pan = -0.35 if e['p'] in ('L', 0, 1) else 0.35 if e['p'] in ('R', 2, 3) else 0.0
        if k in ('card', 'cardhi', 'knee'):
            ch = chord_at(t)
            m = ch[2] + 24 if e['p'] == 'R' else ch[0] + 24
            x = sfx_card(t, m, k == 'knee')
            bus.add(t, x, 0.42, pan)
            verb.add(t, x, 0.12)
        elif k in ('tile', 'heel'):
            ch = chord_at(t)
            m = ch[0] + 12 if e['p'] in (0, 1) else ch[1] + 12
            bus.add(t, sfx_step(m), 0.42, pan)
        elif k == 'ring':
            x = sfx_ring(t)
            bus.add(t - 0.01, x, 0.5)
            verb.add(t, x, 0.35)
        elif k in ('wall', 'wallsoft', 'bar'):
            w = whoosh(0.8 if k != 'wallsoft' else 1.3)
            bus.add(t - len(w) / SR * 0.55, w, 0.55, 0.5 if e['p'] == 'R' else -0.5 if e['p'] == 'L' else 0)
    for e in EVENTS:
        place(e, e['t'])
        # preview remap
        tp = e['t'] - PREVIEW_OFFSET
        if 0.0 <= tp < 4 * BAR:
            place(e, tp)
    # countdown beeps at level starts
    for lv in (0, 1, 2):
        s = LEVEL_SEC[lv]
        t0 = s['start'] * BAR + 4 * BEAT
        for i in range(4):
            bus.add(t0 + i * BEAT, sfx_beep(880 if i < 3 else 1760, 0.18 if i < 3 else 0.4), 0.5)
    # whooshes on every card / section change
    for s in SECTIONS[1:]:
        bus.add(s['start'] * BAR - 0.35, whoosh(0.5), 0.45)
    return bus, verb


def reverb(L, R, secs=2.4):
    n = int(secs * SR)
    t = np.arange(n) / SR
    env = np.exp(-t * 3.0 / secs * 2.3)
    irL = rng.standard_normal(n) * env
    irR = rng.standard_normal(n) * env
    irL = lowpass(irL, 6000)
    irR = lowpass(irR, 6000)
    irL /= np.sqrt(np.sum(irL ** 2))
    irR /= np.sqrt(np.sum(irR ** 2))
    pre = int(0.018 * SR)
    oL = signal.oaconvolve(L, irL)[:len(L)]
    oR = signal.oaconvolve(R, irR)[:len(R)]
    oL = np.concatenate([np.zeros(pre), oL[:-pre]])
    oR = np.concatenate([np.zeros(pre), oR[:-pre]])
    return oL, oR


def main(out_path):
    drums, music, vsend, sc = build_music()
    sfx, sverb = build_sfx()
    vL = vsend.L.astype(np.float64) + sverb.L
    vR = vsend.R.astype(np.float64) + sverb.R
    rL, rR = reverb(vL, vR)
    L = drums.L + music.L * sc + rL * 0.55 * sc
    R = drums.R + music.R * sc + rR * 0.55 * sc
    # gentle bus glue + limiter
    L = L * 1.0 + sfx.L
    R = R * 1.0 + sfx.R
    mx = np.stack([L, R], 1)
    mx = highpass(mx.T, 28).T
    peak = np.max(np.abs(mx))
    mx = mx / peak * 1.6
    mx = np.tanh(mx) / np.tanh(1.6)
    # loudness target (rough RMS)
    rms = np.sqrt(np.mean(mx ** 2))
    mx *= min(1.0, 0.2 / rms)
    mx = np.clip(mx, -0.98, 0.98)
    # fades
    fi = int(0.4 * SR)
    mx[:fi] *= np.linspace(0, 1, fi)[:, None]
    end = int(TOTAL_TIME * SR)
    fo = int(3.0 * SR)
    mx[end - fo:end] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    mx[end:] = 0
    mx = mx[:end + int(0.1 * SR)]
    wavfile.write(out_path, SR, (mx * 32767).astype(np.int16))
    print('audio written', out_path, mx.shape[0] / SR, 'rms', float(np.sqrt(np.mean(mx ** 2))))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'soundtrack.wav')
