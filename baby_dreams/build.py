"""voice clean-up, timing, score, effects and mix -> timeline.json + mix.wav"""
import os, sys, json, math, random, re, numpy as np, soundfile as sf, scipy.signal as ss, subprocess
W = os.environ.get('WORK', '/tmp/claude-0/s/479561631047/scratchpad/work'); SR = 48000; FPS = 25; TARGET = float(os.environ.get('TARGET', 900))
from lines import load
Q = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.txt')); R = np.random.default_rng(5)
def voice(l):
    f = f"{W}/vo/{l['i']:03d}.wav"
    if not os.path.exists(f): return np.zeros(int(SR * (1.3 if l['text'].startswith('Pss') else .32 * len(l['text'].split()) + .2)), 'float32')
    a, sr = sf.read(f, dtype='float32'); a = ss.resample_poly(a, SR, sr).astype('float32'); a = ss.sosfilt(ss.butter(2, 75, 'hp', fs=SR, output='sos'), a)
    e = np.sqrt(np.convolve(a ** 2, np.ones(960) / 960, 'same')); th = max(.006, e.max() * .035); nz = np.where(e > th)[0]; a = a[max(0, nz[0] - 1200):nz[-1] + 2600].copy(); n = 480; a[:n] *= np.linspace(0, 1, n); a[-1900:] *= np.linspace(1, 0, 1900)
    # shorten dead air inside a line
    e = np.sqrt(np.convolve(a ** 2, np.ones(960) / 960, 'same')); q = e < th; out = []; i = 0; mx = int(.30 * SR)
    while i < len(a):
        j = i
        while j < len(a) and q[j] == q[i]: j += 1
        out.append(a[i:j] if not q[i] or j - i <= mx else np.concatenate([a[i:i + mx // 2] * np.linspace(1, .2, mx // 2), a[j - mx // 2:j] * np.linspace(.2, 1, mx // 2)])); i = j
    a = np.concatenate(out); act = np.abs(a) > .02; rms = np.sqrt((a[act] ** 2).mean()) if act.any() else .05
    tgt = {'n': .125, '!': .165, '~': .098}[l['mood']] * (.92 if l['who'] == 'N' and l['sec'] == 'truth' else 1); a = a * tgt / rms
    b = ss.sosfilt(ss.butter(1, [2200, 5200], 'bp', fs=SR, output='sos'), a); a = a + .22 * b   # presence: keeps every word clear
    return np.tanh(a * 1.25) / 1.25
def tempo(a, k):
    if abs(k - 1) < .01 or not a.any(): return a
    sf.write(f'{W}/_t.wav', a, SR); subprocess.run(['rubberband', '-q', '-3', '-T', str(k), f'{W}/_t.wav', f'{W}/_u.wav'], check=True, stderr=subprocess.DEVNULL); return sf.read(f'{W}/_u.wav', dtype='float32')[0]
BEAT = {50: .7, 56: .3, 61: .35, 77: .3, 85: .35, 93: .35, 131: .4, 142: .3, 172: .4, 177: .4, 185: .5, 186: .4, 195: .5, 196: .4, 202: .7, 205: .3, 206: .35, 239: .3, 240: .7, 243: .3, 245: .4, 246: .8, 249: .3, 252: .5, 257: .5, 263: .5, 264: .3, 265: .7, 267: .4, 268: .5, 276: .6, 277: .5, 279: .5, 281: .7, 288: .4, 289: .25, 296: .5, 297: .4, 298: .4, 303: .4, 304: .9, 311: .3, 316: .5, 317: .5, 318: .5, 319: .3}
def gap(l):
    g = {'n': .22, '!': .13, '~': .3}[l['mood']]
    if l['sec'] in ('duck', 'storm'): g *= .7
    if l['sec'] == 'truth': g *= 1.35
    return g + BEAT.get(l['i'], 0)
def main():
    V = [voice(l) for l in Q]; G = [gap(l) for l in Q]; tot = sum(map(len, V)) / SR; g = sum(G); k = min(1.22, max(.92, tot / (TARGET - g - 2.5))); print('voice', round(tot), 'gaps', round(g), 'tempo', round(k, 3))
    from concurrent.futures import ThreadPoolExecutor
    def T(a_i):
        i, a = a_i
        if abs(k - 1) < .01 or not a.any(): return a
        p, o = f'{W}/_t{i}.wav', f'{W}/_u{i}.wav'; sf.write(p, a, SR); subprocess.run(['rubberband', '-q', '-3', '-T', str(k), p, o], check=True, stderr=subprocess.DEVNULL); b = sf.read(o, dtype='float32')[0]; os.remove(p); os.remove(o); return b
    with ThreadPoolExecutor(4) as ex: V = list(ex.map(T, enumerate(V)))
    t = .25; TL = []
    for l, a, g in zip(Q, V, G): d = len(a) / SR; TL.append(dict(i=l['i'], who=l['who'], sec=l['sec'], t=t, d=d, end=t + d + g)); t += d + g
    TL[0]['t0'] = 0; total = t + 1.6; TL[-1]['end'] = total; N = int(total * SR); vo = np.zeros(N, 'float32'); env = []
    for l, a in zip(TL, V):
        s = int(l['t'] * SR); vo[s:s + len(a)] += a[:N - s]; n = int(len(a) / SR * FPS) + 1; h = SR // FPS; e = np.array([np.sqrt((a[j * h:(j + 1) * h] ** 2).mean()) if j * h < len(a) else 0 for j in range(n)]); m = np.percentile(e, 92) + 1e-6; env.append([round(float(min(1, (x / m)) ** .8 if x > .13 * m else 0), 2) for x in e])
    json.dump(dict(total=total, lines=TL, env=env), open(f'{W}/timeline.json', 'w')); print('total', total)
    st = lambda i: TL[i]['t']; mus = np.zeros((N, 2), 'float32'); fx = np.zeros((N, 2), 'float32'); score(mus, st, total); effects(fx, st, TL, N)
    # duck music under speech, gentle room on the voice
    e = np.sqrt(ss.sosfiltfilt(ss.butter(1, 3, 'lp', fs=SR, output='sos'), vo ** 2).clip(0)); duck = 1 - .62 * np.clip(e / .05, 0, 1); ir = R.standard_normal(int(.22 * SR)) * np.exp(-np.linspace(0, 9, int(.22 * SR))); ir /= np.sqrt((ir ** 2).sum()); wet = ss.fftconvolve(vo, ir)[:N] * .045
    out = np.stack([vo + wet, vo + np.roll(wet, 400)], 1) + mus * duck[:, None] * .85 + fx * (1 - .25 * (1 - duck[:, None])); f = int(1.4 * SR); out[-f:] *= np.linspace(1, 0, f)[:, None]
    sf.write(f'{W}/pre.wav', out / max(1, np.abs(out).max() / .97), SR); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{W}/pre.wav', '-af', 'loudnorm=I=-15:TP=-1.2:LRA=9', '-ar', '48000', f'{W}/mix.wav'], check=True)
# ------------------------------------------------------------ instruments
C_ = {}
def pluck(m, d=1.2, br=.5, soft=0):
    key = ('p', m, round(d, 1), br, soft)
    if key not in C_:
        f = 440 * 2 ** ((m - 69) / 12); n = int(d * SR); P = SR / f; Ni = int(P - .5); x = np.zeros(n); b = R.uniform(-1, 1, Ni); 
        for _ in range(1 + int(4 * (1 - br))): b = .5 * (b + np.roll(b, 1))
        x[:Ni] = b / (np.abs(b).max() + 1e-6); a = np.zeros(Ni + 2); a[0] = 1; g = .5 * (.996 if d > 1 else .985); fr = P - .5 - Ni; a[Ni] -= g * (1 + (1 - fr) * 0); a[Ni + 1] -= g; y = ss.lfilter([1], a, x); y *= np.exp(-np.linspace(0, 4.5, n)); C_[key] = (y / (np.abs(y).max() + 1e-6)).astype('float32')
    return C_[key]
def piano(m, d=2.6):
    key = ('k', m, round(d, 1))
    if key not in C_: f = 440 * 2 ** ((m - 69) / 12); t = np.arange(int(d * SR)) / SR; y = sum(a * np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.1 + .55 * h) * (f / 260) ** .4) for h, a in ((1, 1), (2, .42), (3, .2), (4, .1), (5, .05))); y *= np.minimum(1, t / .006); C_[key] = (y / 1.5 * np.minimum(1, (d - t) / .2)).astype('float32')
    return C_[key]
def bell(m, d=2.2): f = 440 * 2 ** ((m - 69) / 12); t = np.arange(int(d * SR)) / SR; return ((np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)) * np.exp(-t * 2.6) * .7).astype('float32')
def pad(ms, d, br=900):
    t = np.arange(int(d * SR)) / SR; y = np.zeros_like(t)
    for m in ms:
        f = 440 * 2 ** ((m - 69) / 12)
        for dt in (-.6, .6): y += ss.sawtooth(2 * np.pi * (f + dt) * t + m)
    y = ss.sosfilt(ss.butter(2, br, 'lp', fs=SR, output='sos'), y) / (2 * len(ms)); a = min(.9, d / 3); return (y * np.minimum(1, t / a) * np.minimum(1, (d - t) / a)).astype('float32')
def put(b, t, y, g=1., pan=0.):
    i = int(t * SR); n = min(len(y), len(b) - i)
    if i < 0 or n <= 0: return
    b[i:i + n, 0] += y[:n] * g * math.sqrt((1 - pan) / 2) * 1.4; b[i:i + n, 1] += y[:n] * g * math.sqrt((1 + pan) / 2) * 1.4
def noise(d, lo, hi): y = R.standard_normal(int(d * SR)); return ss.sosfilt(ss.butter(2, [lo, hi], 'bp', fs=SR, output='sos'), y).astype('float32')
def hat(): y = noise(.05, 6000, 14000); return y * np.exp(-np.linspace(0, 7, len(y)))
def kick(): t = np.arange(int(.22 * SR)) / SR; return (np.sin(2 * np.pi * (48 * t + 5.5 * (1 - np.exp(-t * 32)))) * np.exp(-t * 15)).astype('float32')
def snap(): y = noise(.12, 900, 5200); return y * np.exp(-np.linspace(0, 8, len(y)))
MAJ = [[60, 64, 67], [67, 71, 74], [69, 72, 76], [65, 69, 72]]; MIN = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 56, 59]]; SAD = [[57, 60, 64], [53, 57, 60], [60, 64, 67], [55, 59, 62]]
def section(b, t0, t1, mood):
    L = np.zeros_like(b[int(t0 * SR):int(t1 * SR)]); D = t1 - t0; rnd = random.Random(int(t0)); K = hat(), kick(), snap()
    if mood in ('cute', 'chase', 'sneaky', 'uplift'):
        bpm = dict(cute=112, chase=152, sneaky=98, uplift=126)[mood]; bt = 60 / bpm; pr = dict(cute=MAJ, chase=MIN, sneaky=MIN, uplift=MAJ)[mood]; n = int(D / bt)
        for i in range(n + 1):
            c = pr[(i // 4) % 4]; t = i * bt; put(L, t, pluck(c[0] - 24 + (7 if i % 4 == 2 else 0), .7, .3), .30)
            if mood == 'chase':
                for h in range(2): put(L, t + h * bt / 2, pluck(c[(i * 2 + h) % 3] + 12 * ((i + h) % 2), .5, .7), .19, .3 * (-1) ** h); put(L, t + h * bt / 2, K[0], .035)
                put(L, t, K[1], .30 if i % 2 == 0 else .1)
                if i % 2: put(L, t, K[2], .06)
            elif mood == 'sneaky':
                if rnd.random() < .75: put(L, t + (bt / 2 if i % 2 else 0), pluck(c[rnd.randrange(3)] + 12, .35, .6), .20, .3)
                if i % 4 == 3: put(L, t + bt / 2, pluck(c[2] + 13, .3, .6), .13, -.3)
            else:
                put(L, t + bt / 2, pluck(c[1], .8, .6), .13, -.3); put(L, t + bt / 2, pluck(c[2], .8, .6), .13, .3)
                if rnd.random() < .6: put(L, t, (bell if i % 8 < 4 else lambda m: pluck(m, 1., .8))(c[rnd.randrange(3)] + 12), .10, .15)
                put(L, t + bt / 2, K[0], .02)
                if mood == 'uplift':
                    put(L, t, K[1], .22)
                    if i % 2: put(L, t, K[2], .06)
                    if i % 4 == 0: put(L, t, pad([x for x in c] + [c[0] - 12], bt * 4.3, 1500), .30); put(L, t, piano(c[2] + 12, 2.), .13)
    elif mood in ('piano', 'warm', 'dream', 'sad'):
        bt = dict(piano=.82, warm=.74, dream=.7, sad=1.05)[mood]; pr = SAD if mood in ('piano', 'sad') else MAJ; n = int(D / bt)
        for i in range(n + 1):
            c = pr[(i // 4) % 4]; t = i * bt; put(L, t, piano([c[0] - 12, c[1], c[2], c[1]][i % 4], 3.), .20, -.15)
            if i % 4 == 0: put(L, t, pad(c, bt * 4.5, 620 if mood != 'dream' else 1300), .16 if mood == 'sad' else .24)
            if i % 4 in (0, 3) and mood != 'sad': put(L, t + (bt / 2 if i % 4 == 3 else 0), (piano if mood != 'dream' else bell)(c[rnd.randrange(3)] + 12, 2.8), .15, .2)
    elif mood in ('mystery', 'storm'):
        bt = 2.6 if mood == 'mystery' else .43; n = int(D / bt)
        for i in range(n + 1):
            t = i * bt; c = MIN[(i // (1 if mood == 'mystery' else 8)) % 4]
            if mood == 'mystery': put(L, t, pad([c[0] - 12, c[1], c[2]], bt * 1.5, 480), .30); put(L, t + bt * .5, bell(c[rnd.randrange(3)] + 12, 2.4), .10, .3); put(L, t + bt * .75, bell(c[rnd.randrange(3)] + 13, 2.), .05, -.3)
            else:
                put(L, t, pluck(c[0] - 24, .5, .5), .32); put(L, t, K[1], .34 if i % 2 == 0 else .14); put(L, t + bt / 2, pluck(c[i % 3], .4, .5), .14, .3 * (-1) ** i)
                if i % 8 == 0: put(L, t, pad([c[0] - 12, c[2] - 12, c[1]], bt * 8.6, 760), .40)
    f = min(int(.35 * SR), len(L) // 3); L[:f] *= np.linspace(0, 1, f)[:, None]; L[-f:] *= np.linspace(1, 0, f)[:, None]; i = int(t0 * SR); b[i:i + len(L)] += L
def score(b, st, total):
    P_ = [(0, 'cute'), (12, 'chase'), (36, 'mystery'), (39, 'chase'), (50, 'cute'), (54, 'mystery'), (57, 'cute'), (77, 'mystery'), (96, 'cute'), (125, 'piano'), (140, 'mystery'), (144, 'sneaky'), (165, 'mystery'), (179, 'cute'), (182, 'mystery'), (193, 'sad'), (203, 'storm'), (238, 'warm'), (243, 'piano'), (276, 'piano'), (280, 'warm'), (282, 'cute'), (288, 'mystery'), (290, 'uplift'), (297, 'dream'), (305, 'cute'), (315, 'warm'), (319, 'uplift')]
    for (i, m), nx in zip(P_, P_[1:] + [(None, None)]): section(b, 0 if i == 0 else st(i) - .05, st(nx[0]) - .02 if nx[0] is not None else total, m)
def effects(b, st, TL, N):
    def env(y, a, r): n = len(y); return y * np.minimum(1, np.arange(n) / (a * SR + 1)) * np.exp(-np.arange(n) / (r * SR))
    def whoosh(d=.45, f=900): n = int(d * SR); y = R.standard_normal(n); w = np.sin(np.linspace(0, np.pi, n)) ** 2; return (ss.sosfilt(ss.butter(1, [f * .5, f * 3], 'bp', fs=SR, output='sos'), y) * w * .8).astype('float32')
    boom = lambda d=.5: env(kick_long(d), .002, d * .4) + .4 * env(noise(d, 100, 1800), .002, d * .2)
    def kick_long(d): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (42 * t + 6 * (1 - np.exp(-t * 20)))).astype('float32')
    def crash(d=.8): return env(noise(d, 1500, 9000), .001, .16) + sum(env(np.sin(2 * np.pi * f * np.arange(int(d * SR)) / SR), .001, .09) * .2 for f in (2300, 3170, 4120))
    def pop(): t = np.arange(int(.09 * SR)) / SR; return (np.sin(2 * np.pi * (500 * t + 2600 * t * t)) * np.exp(-t * 40)).astype('float32')
    def thunder(d=3.2): y = noise(d, 35, 420); return env(y, .02, 1.) * 2.2 + env(noise(d, 300, 3000), .001, .07) * .8
    def splat(): return env(noise(.25, 200, 2600), .002, .05)
    e = lambda i: TL[i]['t'] + TL[i]['d']
    for i, y, g, o in ((3, splat(), .5, .9), (12, env(noise(.16, 700, 7000), .001, .03), 1.1, .0), (13, whoosh(.9, 500), .5, .2), (16, crash(.6), .22, .9), (20, whoosh(), .4, .3), (24, whoosh(.35, 1700), .55, .9), (28, whoosh(.7, 420), .6, .9), (31, pop(), .4, .4), (31, whoosh(.8, 700), .4, 1.9), (45, whoosh(.9, 700), .5, .3), (47, whoosh(.9, 600), .45, .2), (49, boom(.5), .6, 1.), (49, boom(.6), .6, 2.4), (67, pop(), .3, .5), (85, crash(1.), .55, .9), (122, whoosh(.5, 900), .3, 0), (148, env(np.sin(2 * np.pi * (1500 * np.arange(int(.35 * SR)) / SR + 25 * np.sin(np.arange(int(.35 * SR)) / SR * 40))).astype('float32'), .05, .2), .12, .0), (192, boom(.5), .5, -.05), (218, crash(.9), .5, .9), (220, boom(.7), .8, TL[220]['end'] / 2 - TL[220]['t'] / 2 - .06), (220, crash(.7), .45, TL[220]['end'] / 2 - TL[220]['t'] / 2 - .04), (228, whoosh(.8, 500), .5, .2), (234, whoosh(.7, 700), .5, .1), (235, boom(.35), .5, .1), (291, whoosh(.6, 700), .35, 0), (293, whoosh(1.2, 500), .4, .2)): put(b, st(i) + o, y, g)
    # the leaking duck
    t0 = st(43); d = e(44) - st(44) + 2.6; y = noise(d, 2500, 9500) * (1 + .5 * np.sin(np.arange(int(d * SR)) / SR * 90)); put(b, st(43) + TL[43]['d'] * .0 + 0 if 0 else st(44), env(y, .02, 1.6), .42)
    for i in (134, 135): put(b, st(i), sum(env(np.sin(2 * np.pi * f * np.arange(int(.8 * SR)) / SR), .01, .5) for f in (440, 480)).astype('float32'), .06)
    # storm bed
    a, z = st(203), st(276); n = int((z - a) * SR); rain = ss.sosfilt(ss.butter(1, [500, 7500], 'bp', fs=SR, output='sos'), R.standard_normal((n, 2)), axis=0) * .034; lv = np.ones(n); k = int((st(241) - a) * SR); lv[k:] = .30; k0 = int((st(205) - a) * SR); k1 = int((st(212) - a) * SR); lv[k0:k1] = .4; lv = ss.sosfiltfilt(ss.butter(1, 2, 'lp', fs=SR, output='sos'), lv); f = int(1.2 * SR); lv[:f] *= np.linspace(0, 1, f); lv[-f:] *= np.linspace(1, 0, f); i0 = int(a * SR); b[i0:i0 + n] += (rain * lv[:, None])[:len(b) - i0]
    for i, o in ((203, .3), (204, .9), (210, .15), (218, 0), (229, 2.5), (233, .1), (251, .2)): put(b, st(i) + o, thunder(), .42 if i < 240 else .16)
    # birds on the green lawn
    for a, z in ((0, 12), (282, 297), (316, 319)):
        t = st(a); r = random.Random(a)
        while t < st(z): f = r.uniform(2600, 4200); q = np.arange(int(.11 * SR)) / SR; [put(b, t + j * .13, (np.sin(2 * np.pi * (f * q + 2600 * q * q * r.choice([-1, 1]))) * np.sin(np.pi * q / .11)).astype('float32'), .028, r.uniform(-.7, .7)) for j in range(r.randint(2, 4))]; t += r.uniform(.9, 2.6)
if __name__ == '__main__': main()
