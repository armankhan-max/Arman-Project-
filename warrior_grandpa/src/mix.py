"""vo/ + words.json -> mix.wav : voice, ducked music (Kevin MacLeod, CC BY 4.0), synthesised SFX and ambience.  Run in the work dir after timing.py"""
import json, os, re, subprocess, numpy as np, soundfile as sf
from scipy import signal
from scipy.ndimage import maximum_filter1d
SR = 48000; J = json.load(open('words.json')); LN = {l['id']: l for l in J['lines']}; TOT = J['total']; N = int(TOT * SR); rng = np.random.default_rng(5)
nrm = lambda w: re.sub('[^a-z0-9]', '', w.lower())
def T(k):
    """'e9' | 'e9:COME' | 'e9:COME+.2' | 'j3:Block2' | 'e9:end'"""
    off = 0; m = re.match(r"^([^+\-]+)([+\-][\d.]+)?$", k); k = m[1]; off = float(m[2] or 0); i, _, w = k.partition(':'); l = LN[i]
    if not w: return l['start'] + off
    if w == 'end': return l['start'] + l['dur'] + off
    n = 1
    if w[-1].isdigit(): n = int(w[-1]); w = w[:-1]
    h = [s for s, e, x in l['words'] if nrm(x) == nrm(w)]; return l['start'] + h[n - 1] + off
# ------------------------------------------------------------ synth
tt = lambda d: np.arange(int(d * SR)) / SR
nz = lambda d: rng.standard_normal(int(d * SR))
def fil(x, lo=None, hi=None, o=2):
    b = signal.butter(o, [lo, hi] if lo and hi else (lo or hi), 'band' if lo and hi else ('high' if lo else 'low'), fs=SR, output='sos'); return signal.sosfilt(b, x)
E = lambda d, a=.003, k=6: np.minimum(tt(d) / a, 1) * np.exp(-tt(d) * k / d)
ph = lambda f: 2 * np.pi * np.cumsum(f) / SR
def bonk(): t = tt(.35); return np.sin(ph(420 * np.exp(-t * 7) + 150)) * E(.35, k=7) + .35 * fil(nz(.35), 500, 3000) * E(.35, k=30)
def tok(f=620): t = tt(.16); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.63 * t)) * E(.16, .001, 9) + .4 * fil(nz(.16), 900, 5000) * E(.16, .001, 30)
def clang(): t = tt(1.1); return sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t * d) for i, (f, a, d) in enumerate([(410, 1, 6), (763, .8, 7), (1187, .7, 8), (1931, .5, 11), (2870, .4, 14), (4230, .25, 20)])) * .45 + .4 * fil(nz(1.1), 1500, 8000) * E(1.1, .001, 60)
def ting(): t = tt(.9); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(2350, .6, 6), (3920, .5, 8), (6110, .3, 11)]) * .6
def honk(n=2):
    o = np.zeros(int((.26 * n + .1) * SR))
    for i in range(n): d = .2; t = tt(d); f = (430 if i % 2 == 0 else 370) * (1 + .12 * np.sin(np.pi * t / d)); s = signal.sawtooth(ph(f)) + .5 * signal.sawtooth(ph(f * 1.012)); s = fil(s, 700, 2600) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .5; k = int(i * .26 * SR); o[k:k + len(s)] += s
    return o * .8
def splat(): return (fil(nz(.3), 200, 1800) * E(.3, .002, 9) + .8 * np.sin(ph(170 * np.exp(-tt(.3) * 9) + 60)) * E(.3, .002, 8))
def whoosh(d=.45, f=1400): t = tt(d); x = nz(d); a = fil(x, 300, f) ; b = fil(x, f, f * 4); w = np.sin(np.pi * t / d) ** 2; return (a * (1 - t / d) + b * (t / d)) * w
def slap(): return fil(nz(.18), 700, 6000) * E(.18, .001, 14) + .6 * bonk()[:int(.18 * SR)]
def boom(d=1.6): t = tt(d); return np.sin(ph(95 * np.exp(-t * 5) + 34)) * E(d, .003, 5) * 1.3 + fil(nz(d), None, 380) * E(d, .002, 7) * 1.6
def thunder(d=3.2): t = tt(d); x = fil(nz(d), None, 260) * (np.exp(-t * 1.3) * (1 + .6 * np.sin(t * 23) * np.exp(-t))) * 3; x[:int(.5 * SR)] += fil(nz(.5), 600, 5000) * E(.5, .002, 9) * .7; return x
def crack(): o = np.zeros(int(.9 * SR)); [o.__setitem__(slice(k, k + len(s)), o[k:k + len(s)] + s) for i, (k, s) in enumerate([(int(q * SR), fil(nz(.12), 500, 7000) * E(.12, .0005, 12) * a) for q, a in ((0, 1), (.05, .7), (.13, 1.1), (.2, .5), (.31, .8), (.5, .4))])]; return o
def rumble(d): t = tt(d); x = fil(nz(d), 28, 170) * 2.6; x *= .7 + .3 * np.abs(np.sin(t * 7.5)); return x * np.minimum(t / .6, 1) * np.minimum((d - t) / .35, 1).clip(0)
def scrape(d): t = tt(d); return fil(nz(d), 700, 3200) * (.6 + .4 * np.abs(np.sin(t * 31))) * np.minimum(t / .05, 1) * np.minimum((d - t) / .3, 1).clip(0) * .6
def pop(f=700): t = tt(.09); return np.sin(ph(f * (1 + 6 * t))) * E(.09, .002, 5)
def boing(): t = tt(.5); return np.sin(ph(210 + 90 * np.sin(t * 38) * np.exp(-t * 5) + 120 * t)) * E(.5, .004, 5)
def sparkle(): o = np.zeros(int(1.2 * SR)); [o.__setitem__(slice(int(i * .06 * SR), int(i * .06 * SR) + int(.5 * SR)), o[int(i * .06 * SR):int(i * .06 * SR) + int(.5 * SR)] + np.sin(2 * np.pi * f * tt(.5)) * E(.5, .003, 6)) for i, f in enumerate((1568, 1976, 2349, 3136, 3951, 4699))]; return o * .4
def moo(d=1.3, p=1): t = tt(d); f = p * (118 + 38 * np.sin(np.pi * np.clip(t / d, 0, 1)) - 12 * t); s = signal.sawtooth(ph(f)); s = fil(s, 180, 900) + .3 * fil(s, 900, 1700); return s * np.sin(np.pi * t / d) ** .6 * 1.2
def cheer(d, n=26):
    """crowd: many detuned 'aah' voices + breath noise"""
    t = tt(d); o = np.zeros(len(t))
    for i in range(n): f = rng.uniform(170, 460) * (1 + .03 * np.sin(2 * np.pi * rng.uniform(4, 7) * t + i) + .12 * np.sin(np.pi * np.clip(t / d, 0, 1))); s = signal.sawtooth(ph(f) + rng.uniform(0, 6)); st = rng.uniform(0, .5); o += fil(s, 600, 1500) * np.clip((t - st) / .25, 0, 1) * rng.uniform(.4, 1)
    o = o / n * 4 + fil(nz(d), 900, 5000) * .35
    for _ in range(int(d * 26)): k = int(rng.uniform(.15, d - .1) * SR); s = fil(nz(.03), 900, 4500) * E(.03, .0005, 7) * rng.uniform(.5, 1.6); o[k:k + len(s)] += s[:len(o) - k]
    return o * np.minimum(1, (d - t) / (d * .5)).clip(0) * .8
def gasp(): t = tt(.5); return fil(nz(.5), 900, 4200) * np.sin(np.pi * t / .5) ** 1.5 * (t / .5)
def scream_far(d=2.2): return cheer(d, 18) * .8
def steps(n, dt=.3): o = np.zeros(int((n * dt + .3) * SR)); [o.__setitem__(slice(int(i * dt * SR), int(i * dt * SR) + int(.09 * SR)), fil(nz(.09), 120, 900) * E(.09, .002, 8)) for i in range(n)]; return o
def gallop(d): o = np.zeros(int((d + .3) * SR)); k = 0; ts = [i * .42 + q for i in range(int(d / .42)) for q in (0, .1, .2)]; [o.__setitem__(slice(int(q * SR), int(q * SR) + int(.1 * SR)), np.sin(ph(180 * np.exp(-tt(.1) * 14) + 70)) * E(.1, .002, 7) + .5 * fil(nz(.1), 200, 1200) * E(.1, .002, 9)) for q in ts]; return o
def snore(): t = tt(1.5); return fil(signal.sawtooth(ph(52 + 12 * np.sin(np.pi * t / 1.5))) * (1 + nz(1.5) * .5), 120, 900) * np.sin(np.pi * t / 1.5) ** 1.3
def creak(d=.9): t = tt(d); return fil(signal.sawtooth(ph(70 + 50 * np.sin(t * 5) + 30 * t)), 500, 2600) * np.sin(np.pi * t / d) * .7
def chomp(): return np.concatenate([fil(nz(.13), 500, 4500) * E(.13, .002, 8), np.zeros(int(.05 * SR)), fil(nz(.16), 300, 3000) * E(.16, .002, 8) * .8])
def scale_die(): t = tt(.9); x = np.sin(ph(900 * np.exp(-t * 2.2) + 80)) * E(.9, .003, 3) * .6; b = boing(); x[:len(b)] += b * .5; return x
def rainamb(d): return fil(nz(d), 900, 7000) * .5 + fil(nz(d), None, 300) * .8 * (.7 + .3 * np.sin(tt(d) * .9))
def windamb(d): t = tt(d); return fil(nz(d), 180, 700) * (.6 + .4 * np.sin(t * .8 + np.sin(t * .37) * 2))
def birds(d):
    t = tt(d); o = np.zeros(len(t))
    for _ in range(int(d / 1.3)):
        k = rng.uniform(0, max(.01, d - .8)); f = rng.uniform(2600, 4600)
        for j in range(rng.integers(2, 6)): u = tt(.07); s = np.sin(ph(f * (1 + .25 * np.sin(np.pi * u / .07)))) * np.sin(np.pi * u / .07); a = int((k + j * .11) * SR); o[a:a + len(s)] += s[:max(0, len(o) - a)] * .5
    return o
def crickets(d): t = tt(d); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 26 * t) > 0) * (np.sin(2 * np.pi * 1.1 * t) > -.1) * .3
# ------------------------------------------------------------ tables: (when, sound, dB)
B = [('h3:puts', tok(500), -8), ('h5:block', tok(), -3), ('h5:block', whoosh(.3), -10), ('h6:block', tok(700), -3), ('h13:training', sparkle(), -12), ('a6:goose-.05', honk(1), -8), ('a7:hates', honk(3), -6), ('a11-.05', bonk(), -4), ('a11:end-.4', honk(3), -9), ('a13:Lid', clang(), -14), ('a14:shoes', bonk(), -8), ('a14:fall+.35', clang(), -9), ('a14:fall+.95', clang(), -9), ('a17:throws', whoosh(), -10), ('a17:throws+.75', honk(2), -8),
     ('b3:Left', whoosh(.4, 700), -12), ('b3:Right', whoosh(.4, 700), -12), ('b6:throwing', whoosh(), -8), ('b8+.35', splat(), -5), ('b8+.75', splat(), -5), ('b8+1.1', splat(), -5), ('b12:tomato', tok(), -6), ('b12:tomato+.42', splat(), -14), *[(f'b12:three+{i * .1:.1f}', tok(560 + 60 * i), -7) for i in range(3)], *[(f'b12:six+{.3 + i * .16:.2f}', tok(520 + 40 * i), -7) for i in range(6)], *[(f'b13:basket+{.3 + .12 * i:.2f}', tok(480 + (i * 97 % 300)), -7) for i in range(16)], ('b13:basket', whoosh(.5), -10), ('b14', sparkle(), -15), ('c1:mom-.1', boom(1.0), -8), ('c1:mom', honk(2), -7), ('c2:Gerald', pop(), -9),
     ('d1:turkey', boom(.7), -10), ('d6:machine+.25', rumble(2.0), -4), ('d6:machine+.3', clang(), -8), ('d6:machine+.7', clang(), -7), ('d6:machine+1.0', crack(), -6), ('d6:machine+1.15', clang(), -6), ('e7:falls', whoosh(.5, 900), -10), ('e7:falls+.55', bonk(), -10), ('e9:end-.1', boom(1.4), -8), ('e10', rumble(1.6), -7), ('e10:hay', whoosh(.6, 700), -9), ('e10:over', moo(), -7), ('e11', gallop(2.6), -9), ('e11:cows', moo(1.1, 1.12), -10), ('e11:other', moo(1.3, .9), -10),
     ('f2:spins', whoosh(.6), -10), ('f4:push', whoosh(.4), -10), ('f4:spins', whoosh(.7), -9), ('f4:slaps', slap(), -1), ('f7:Push', whoosh(.3), -10), ('f7:Bonk', bonk(), -4), ('f7:Push2', whoosh(.3), -10), ('f7:Bonk2', bonk(), -4), ('f7:Push3', whoosh(.3), -10), ('f7:Duck', whoosh(.5, 2000), -7), *[(f'f8+{i * .5:.1f}', whoosh(.35), -14) for i in range(9)], ('f13:door', snore(), -8), ('f13:end+.05', snore(), -9), ('f17:stretch', creak(), -12),
     ('g4:miss', whoosh(.5), -9), ('g4:miss2', whoosh(.5), -9), ('g4:mailbox', clang(), -3), ('g4:mailbox', boom(.7), -8), ('g5', gallop(4.2), -10), ('g5:nine', sparkle(), -12), ('g7:rolls', creak(.8), -16), ('i1:big', thunder(), -6), ('i1:rips', crack(), -3), ('i1:rips+.1', boom(), -6), ('i3:shoulder', boom(.8), -8), ('i3:throws', boom(1.0), -4), ('i4+.3', thunder(), -9), ('i5+2.2', thunder(), -12), ('i8+.2', thunder(4), -8), ('i9:asleep', snore(), -13), ('i9:Gerald', honk(1), -19),
     ('j3:Block', clang(), -8), ('j3:Block2', clang(), -7), ('j3:Duck', whoosh(.4), -8), ('j3:duck2', whoosh(.5, 2000), -8), ('j6', steps(9, .14), -9), ('j6:falls+.35', splat(), -9), ('j7:eating+.4', chomp(), -10), ('x2+.05', boing(), -12), ('x3:PDF-.2', whoosh(.4), -9), ('x3:sale-.1', ting(), -8), ('x4:subscribe+.3', tok(520), -3), ('x4:subscribe+.4', ting(), -8), ('k3+.2', scale_die(), -4), ('k3+.25', crack(), -7), ('k6:throws', whoosh(.8), -6), *[(f'k7:tray+{.3 + i * .11:.2f}', tok(430 + (i * 71 % 260)), -4) for i in range(12)], ('k10:underlines', scrape(.3), -14), ('k10:underlines+.55', scrape(.3), -14), ('k13:Left', ting(), -8), ('k13:Right', ting(), -8), ('k13:top', ting(), -4), ('k13:top+.05', whoosh(.7), -9), ('k14+.05', boing(), -9),
     ('l1:Gerald', honk(3), -5), ('l2:end', honk(2), -8), ('l4+.62', bonk(), -3), ('l4+.75', honk(2), -7), ('l5:She2-.2', creak(.7), -14), ('l6:pushes', whoosh(.4), -10), ('l6:scarecrow+.55', slap(), -1), ('l12:pulls', whoosh(.8, 900), -12), ('l13:underneath', sparkle(), -9), ('l13:rings', ting(), -12), ('m1:pulls+.2', creak(1.0), -9), ('m1:lever', rumble(2.2), -4), ('m1:lever+.2', scrape(1.8), -11), ('m15:end-.2', ting(), -11), ('m9:end+.05', snore(), -10), ('n5:throw', whoosh(), -8), ('n6:blocks', tok(300), -5), ('n7:He+.5', bonk(), -4), ('n7:He+.5', boom(.6), -8), ('n8', gallop(3.6), -9), *[(f'n10+{q}', tok(300 + i * 40), -8) for i, q in enumerate((.3, .6, .85))], ('n14:crack', crack(), 1), ('n14:crack', boom(.8), -6),
     ('o1', creak(1.2), -10), ('o1:starts', rumble(T('o3') - T('o1:starts')), -5), ('o4', rumble(T('o7') - T('o4')), -9), ('o8:end-.2', boom(2.0), -4), ('o9', rumble(1.6), -5), ('o9:Three', gasp(), -9), ('o9:And', scream_far(2.4), -9), ('o10', rumble(T('o12') - T('o10')), -8), ('o10:Gerald', honk(2), -7), ('o11:rip', crack(), -4), ('o11:plant', boom(.6), -9), ('o12', rumble(T('o13:end+.62') - T('o12')), -7), ('o13:end+.6', boom(2.4), 4), ('o13:end+.62', crack(), -2), ('o14', scrape(T('o22') - T('o14')), -13), ('o14+.1', rumble(T('o22') - T('o14')), -9), ('o14:cracks', crack(), -3), ('o14:catch', sparkle(), -8), *[(f'o19:{w}', boom(.4), -12) for w in ('shoulder', 'Nora', 'Coach', 'mailman', 'pie', 'brass')], ('o22:stops', boom(1.4), -6), ('o22:stops+.1', creak(1.0), -11), ('o24:bites', chomp(), -3), ('o24:end+.1', cheer(5.2), -4),
     ('p1:lying', pop(400), -16), ('r2:bumps', bonk(), -9), ('r2:falls', whoosh(.5, 900), -11), ('r3:catches', tok(420), -3), ('r3:catches', whoosh(.3), -10), ('r6:end+.05', ting(), -9), ('s1:Elbow', whoosh(.3), -14)]
A = [('a1', 'b1', birds, -24), ('e1', 'f1', birds, -25), ('f9', 'f14', crickets, -31), ('f14', 'f17', birds, -26), ('i1', 'i8:end+.3', rainamb, -20), ('i9', 'j1', birds, -23), ('j1', 'x1', windamb, -25), ('x1', 'k1', birds, -26), ('m7', 'm7:Every', crickets, -31), ('q1:up', 'r1', crickets, -31), ('q1:up', 'r1', windamb, -30)]
M = [('h1', 'Sneaky Snitch', 0), ('a1', 'Carefree', 0), ('b1', 'Quirky Dog', 0), ('c1', 'Fluffing a Duck', 0), ('d1', 'Wallpaper', 0), ('e1', 'Merry Go', 0), ('f1', 'Scheming Weasel faster', 0), ('f9', 'Rites', 0), ('f14', 'Hidden Agenda', 0), ('g1', 'Pixel Peeker Polka - faster', 0), ('i1', 'Failing Defense', 0), ('i5', 'Lord of the Land', 0), ('i9', 'Touching Moments Four - Melody', 0), ('j1', 'Monkeys Spinning Monkeys', 0), ('x1', 'Carefree', 30), ('k1', 'Hyperfun', 0), ('l1', 'Investigations', 0), ('l12', 'Teller of the Tales', 0), ('m3', 'Angevin', 0), ('n1', 'Master of the Feast', 0), ('n14', None, 0), ('o1', 'Prelude and Action', 0), ('o5', 'Lord of the Land', 30), ('o6', 'Five Armies', 0), ('o13', None, 0), ('o14', 'Five Armies', 40), ('o16', 'Heroic Age', 0), ('o22', None, 0), ('o24:end+.1', 'Heroic Age', 60), ('p1', 'Touching Moments Two - Higher', 0), ('q1', 'At Rest', 0), ('r1', 'Sneaky Snitch', 0), ('r6', None, 0), ('s1', 'Carefree', 0)]
GAIN = {'Five Armies': 3, 'Heroic Age': 3.5, 'Prelude and Action': 3, 'Failing Defense': 1.5, 'At Rest': 1, 'Touching Moments Two - Higher': 1}
db = lambda x: 10 ** (x / 20); rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12)
def dec(f, ss, d): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f, '-t', str(d), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
# ------------------------------------------------------------ voice
voice = np.zeros((N, 2), np.float32); mono = np.zeros(N, np.float32)
for l in J['lines']:
    a, _ = sf.read(f"vo/{l['id']}.wav", dtype='float32'); s = int(l['start'] * SR); a = a[:N - s]; mono[s:s + len(a)] += a; voice[s:s + len(a)] += a[:, None]
    wet = {'scream': (.2, (.13, .27, .42)), 'shout': (.12, (.09, .19))}.get(l['em']) or ((.14, (.06, .11, .17)) if l['id'][0] == 'm' and l['id'] > 'm2' else None)
    if wet:
        for i, q in enumerate(wet[1]):
            k = s + int(q * SR); b = fil(a, 300, 4000) * wet[0] * .62 ** i; b = b[:max(0, N - k)]; voice[k:k + len(b), i % 2] += b * 1.2; voice[k:k + len(b), 1 - i % 2] += b * .5
# ------------------------------------------------------------ ducking envelope
h = SR // 100; e = np.sqrt((mono[:N // h * h].reshape(-1, h) ** 2).mean(1)); ac = maximum_filter1d((e > .012).astype(float), 45); g = 0; en = []
for x in ac: g += (x - g) * (.16 if x > g else .035); en.append(g)
en = np.repeat(en, h); en = np.pad(en, (0, N - len(en)), mode='edge')
music = np.zeros((N, 2), np.float32)
for k, (w, tr, ss) in enumerate(M):
    if not tr: continue
    t0 = T(w) - (.1 if k else 0); t0 = max(0, t0); t1 = T(M[k + 1][0]) if k + 1 < len(M) else TOT; fo = .9 if k + 1 < len(M) and M[k + 1][1] else .35; d = t1 - t0 + fo; x = dec(f'music/{tr}.mp3', ss, d + 3); nzr = np.nonzero(np.abs(x).max(1) > .02)[0]; x = x[nzr[0]:]
    while len(x) < d * SR: x = np.concatenate([x, x])
    x = x[:int(d * SR)]; x *= db(-20) * db(GAIN.get(tr, 0)) / rms(x); m = int(fo * SR); fi = int(.12 * SR); x[:fi] *= np.linspace(0, 1, fi)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None] ** 1.4; s = int(t0 * SR); x = x[:N - s]; music[s:s + len(x)] += x
music *= (db(-1.5) * (1 - en) + db(-11) * en)[:, None]
fx = np.zeros((N, 2), np.float32); miss = []
for i, (w, x, q) in enumerate(B):
    try: s = int(max(0, T(w)) * SR)
    except Exception as ex: miss.append(w); continue
    x = np.asarray(x, np.float32); x = x / (np.abs(x).max() + 1e-9) * .5 * db(q); x = x[:N - s]; p = .5 + .16 * np.sin(i * 2.4); fx[s:s + len(x), 0] += x * (1 - p) * 1.4; fx[s:s + len(x), 1] += x * p * 1.4
amb = np.zeros((N, 2), np.float32)
for a, b, f, q in A:
    s, e_ = int(T(a) * SR), min(N, int(T(b) * SR)); d = (e_ - s) / SR
    for c in (0, 1): x = f(d)[:e_ - s]; x = x / (rms(x) + 1e-9) * db(q - 6 if f is birds else q); r_ = int(min(.6, d / 3) * SR); x[:r_] *= np.linspace(0, 1, r_); x[-r_:] *= np.linspace(1, 0, r_); amb[s:s + len(x), c] += x
print('missing cues:', miss); mix = voice + music + fx * (1 - .3 * en)[:, None] + amb * (1 - .35 * en)[:, None]
for n, x in (('voice', voice), ('music', music), ('fx', fx), ('amb', amb)): print(n, round(20 * np.log10(rms(x)), 1), 'dB rms, peak', round(float(np.abs(x).max()), 2))
sf.write('premix.wav', mix, SR, subtype='FLOAT'); sf.write('stem_voice.wav', voice, SR, subtype='FLOAT')
m1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'premix.wav', '-af', 'alimiter=limit=.8:attack=3:release=80:level=0,loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = json.loads(m1[m1.rindex('{'):m1.rindex('}') + 1]); gn = -14 - float(q['input_i']); print('integrated', q['input_i'], 'LRA', q['input_lra'], 'gain', round(gn, 1))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'premix.wav', '-af', f'alimiter=limit=.8:attack=3:release=80:level=0,volume={gn}dB,alimiter=limit=.86:attack=2:release=60:level=0', '-ar', '48000', '-c:a', 'pcm_s16le', 'mix.wav'], check=True)
