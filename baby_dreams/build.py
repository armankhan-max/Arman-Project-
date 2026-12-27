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
SND = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sounds'); SX = json.load(open(f'{SND}/index.json')); T_ = {}
def rec(n, a=0, z=None, hi=None, lo=60, fi=.004, fo=.06, pitch=1.):
    """a real recorded sound (CC0), stereo, scaled so that its loudest 100 ms has level 1"""
    c, s0, L = SX[n]
    if c not in T_: T_[c] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{SND}/{c}.ogg', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'float32').reshape(-1, 2)
    x = T_[c][s0:s0 + L][int(a * SR):None if z is None else int(z * SR)].astype('float64')
    if pitch != 1: q = np.arange(int(len(x) / pitch)) * pitch; x = np.stack([np.interp(q, np.arange(len(x)), x[:, k]) for k in (0, 1)], 1)
    x = ss.sosfilt(ss.butter(2, lo, 'hp', fs=SR, output='sos'), x, axis=0)
    if hi: x = ss.sosfilt(ss.butter(2, hi, 'lp', fs=SR, output='sos'), x, axis=0)
    A, B = max(1, int(fi * SR)), max(1, min(int(fo * SR), len(x) // 2)); x[:A] *= np.linspace(0, 1, A)[:, None]; x[-B:] *= np.linspace(1, 0, B)[:, None]
    m = (x ** 2).mean(1); w = min(SR // 10, len(m)); return x / (np.sqrt(np.convolve(m, np.ones(w) / w, 'valid').max()) + 1e-9)
VO = .125
def effects(b, st, TL, N):
    def add(t, x, g, pan=0):
        i = int(t * SR); x = x[-i:] if i < 0 else x; i = max(0, i); n = min(len(x), N - i)
        if n > 0: b[i:i + n] += (x[:n] * VO * 10 ** (g / 20) * [1 - max(0, pan) * .5, 1 + min(0, pan) * .5]).astype('float32')
    def bed(t0, t1, n, g, fi=.5, fo=.5, env=None, hi=None, lo=90):
        x = rec(n, hi=hi, lo=lo, fi=.001, fo=.001); x /= np.sqrt((x ** 2).mean()) + 1e-9; X = int(.7 * SR); L = int((t1 - t0) * SR); y = np.zeros((L + 2 * len(x), 2)); r = np.sqrt(np.linspace(0, 1, X))[:, None]; z = x.copy(); z[:X] *= r; z[-X:] *= r[::-1]; p = -X
        while p < L:
            q = z[max(0, -p):]; k = max(0, p); y[k:k + len(q)] += q; p += len(z) - X
        y = y[:L]; A, B = min(L // 2, int(fi * SR)), min(L // 2, int(fo * SR)); y[:A] *= np.linspace(0, 1, A)[:, None]; y[-B:] *= np.linspace(1, 0, B)[:, None]
        if env: y *= (10 ** (np.interp(t0 + np.arange(L) / SR, *zip(*env)) / 20))[:, None]
        i = int(t0 * SR); k = min(L, N - i); b[i:i + k] += (y[:k] * VO * 10 ** (g / 20)).astype('float32')
    en = lambda i: TL[i]['t'] + TL[i]['d']; STEP = [('footsteps_1', .4, .62), ('footsteps_1', 1.38, 1.62), ('footsteps_1', 2.83, 3.05), ('footsteps_1', 3.68, 3.95)]
    def H(i, o, n, g, pan=0, **k): add((en(i) + o[0]) if isinstance(o, tuple) else st(i) + o, rec(n, **k), g, pan)   # o: seconds from the start of the line, (seconds,) from its end
    def run(t0, t1, dt=.23, g=-17, hi=2600):
        t = t0; j = 0
        while t < t1: n, a, z = STEP[j % 4]; add(t, rec(n, a, z, hi=hi, pitch=1 + .05 * ((j * 7) % 3 - 1)), g - j % 2, .2 * (-1) ** j); t += dt; j += 1
    # places: one soft bed each
    bed(0, st(37), 'chirping_birds_2', -31); bed(st(41), st(48), 'wind_2', -27); bed(st(52), st(67), 'chirping_birds_1', -33); bed(st(110), st(140), 'chirping_birds_3', -34)
    bed(st(97), st(104) + 1.6, 'pouring_water_2', -34, hi=2500); bed(st(144), st(170), 'crickets_2', -37); bed(st(165), st(166), 'clock_tick_1', -26); bed(st(181), st(185), 'chirping_birds_1', -33, fo=.05); bed(st(198), st(203), 'crickets_1', -37)
    bed(st(203), st(276), 'rain_4', -22, 1.2, 2.5, [(st(203), 0), (st(205) - .2, 0), (st(205) + .3, -9), (st(212) - .1, -9), (st(212) + .3, 1), (st(221) - .1, 1), (st(221) + .4, -8), (st(224), -8), (st(224) + .4, 1), (st(238), 0), (st(241), -11), (st(276), -15)])
    bed(st(217), st(221), 'wind_3', -21); bed(st(224), st(238), 'wind_3', -22); bed(st(282), st(293), 'chirping_birds_2', -29); bed(st(291), st(304), 'wind_2', -30); bed(st(305), TL[-1]['end'], 'chirping_birds_1', -33, fo=1.4)
    # the duck
    H(3, .7, 'props-splash', -13, hi=3500); H(8, .3, 'swish-soft', -20); H(11, .8, 'foley-fabric-slide', -20); H(12, 0, 'click-snap-firm', -3); H(12, .02, 'swish-hard', -9); H(13, .2, 'transform-inflate', -11); H(14, .3, 'whoosh-slow-medium', -15)
    H(16, .75, 'glass_breaking_3', -11, .3); run(st(18), en(18)); run(st(19), en(19) - .3, .26, -19); H(19, (-.8,), 'foley-plastic-touch', -11); H(19, (-.5,), 'impact-medium-soft', -11); H(20, .5, 'swish-medium', -15); H(20, 1.8, 'swish-medium', -15); H(20, (-.25,), 'impact-heavy-soft', -7); H(20, (-.2,), 'props-splash', -12, hi=3000); H(21, (-.6,), 'foley-fabric-slide', -17)
    H(24, .9, 'whoosh-fast-hard', -9, .6); H(28, .4, 'impact-medium-firm', -11); H(28, 1.3, 'engine_8', -17, z=1.6, fi=.2, fo=.5); H(28, 1.7, 'whoosh-medium-hard', -9); H(31, .2, 'move-spring', -13); H(31, 1.2, 'move-spring', -13, pitch=1.15); H(31, (-.35,), 'whoosh-slow-soft', -12); H(32, .5, 'foley-plastic-slide', -17); H(32, (-.5,), 'foley-fabric-touch', -10)
    H(35, 1.7, 'impact-light-soft', -16); H(35, 2.4, 'faller-2s-soft', -21); H(43, (-.5,), 'pop-medium-bubble', -10); H(44, 0, 'whoosh-slow-hard', -13); H(45, .3, 'whoosh-slow-hard', -9); H(45, .3, 'engine_9', -21); H(47, .4, 'whoosh-slow-hard', -12, -.5); H(47, 1.6, 'whoosh-slow-hard', -13, .5); H(48, .9, 'transform-deflate', -11); H(48, (-.7,), 'faller-1s-strong', -11)
    H(49, .9, 'move-bounce', -9); H(49, 1.9, 'impact-deep-soft', -8); H(49, (-.45,), 'impact-deep-hard', -3); H(49, (-.3,), 'transform-deflate', -12); H(51, .5, 'pop-small-out', -10); H(53, 1.2, 'move-bounce', -20, pitch=1.6)
    # Milo, the shed, the pool
    H(67, .7, 'foley-glass-touch', -9, pitch=1.4); H(67, 1., 'foley-glass-touch', -14, pitch=1.7); H(76, .9, 'pop-small-bubble', -12); H(81, .4, 'foley-glass-touch', -16, pitch=1.2); H(85, (-.9,), 'glass_breaking_3', -3); H(88, 1.3, 'writing-pencil-draw', -21); H(89, .4, 'writing-wipe', -14); run(en(89) - 1.4, en(89), .4, -20, 1800); run(st(90) + .5, en(90), .42, -23, 1800); H(92, .8, 'foley-wood-touch', -12); H(93, .6, 'door_wood_creaks_5', -19)
    H(97, .1, 'props-splash', -13); H(101, (-1.2,), 'clapping_5', -19, z=1.8); H(104, (-.9,), 'props-splash', -9); H(108, .7, 'foley-paper-slide', -14); H(110, .6, 'props-doorbell', -19); H(111, .7, 'impact-light-firm', -12); H(121, (-1.1,), 'swish-soft', -13); H(121, (-.5,), 'whoosh-medium-soft', -13); H(122, .2, 'celebration-applause-small', -17); H(123, 0, 'props-shop-bell', -20); H(124, 0, 'props-shop-bell', -20); H(125, 0, 'props-shop-bell', -22)
    H(134, (-.7,), 'phone-keypad', -21); H(135, .1, 'phone-ring-classic', -17, z=1.5, hi=3400); H(136, 0, 'click-tap-firm', -15)
    # the investigation
    H(148, 0, 'door_wood_creaks_5', -7, pitch=1.5); H(151, .1, 'appear-dissolve', -22); H(157, .1, 'appear-dissolve', -22); H(160, .2, 'sea_waves_2', -24, z=4.8, fi=.4, fo=.8); H(162, .1, 'appear-dissolve', -22); H(166, .1, 'appear-materialise', -21)
    H(180, .8, 'mechanical-lock-light', -13); H(180, 2., 'mechanical-lock-light', -13); H(180, (-.6,), 'mechanical-lock-heavy', -13); H(193, .1, 'impact-medium-soft', -13)
    # the storm
    for i, o, n, g in ((203, .2, 'cinematic-thunder-big', -7), (204, .8, 'cinematic-thunder-massive', -5), (210, .05, 'cinematic-thunder-big', -7), (217, .1, 'thunderstorm_4', -14), (229, 2.2, 'cinematic-thunder-big', -8), (233, .1, 'thunderstorm_7', -15), (251, .2, 'thunderstorm_7', -25)): H(i, o, n, g, fo=.8, lo=40)
    H(204, (-.5,), 'foley-fabric-slide', -17); H(206, .4, 'foley-fabric-slide', -18); H(209, .2, 'foley-fabric-slide', -16); H(209, 1.7, 'door_wood_creaks_5', -15); H(210, (-.7,), 'foley-plastic-slide', -14); H(210, (-.2,), 'foley-plastic-slide', -17, pitch=1.1); run(st(212) + .1, en(212), .22, -14); run(st(213), st(213) + .5, .24, -17)
    H(217, .4, 'mechanical-ratchet-heavy', -8); H(217, 1.2, 'mechanical-ratchet-heavy', -8, pitch=.9); H(218, (-1.1,), 'glass_breaking_1', -30); H(218, (-1.1,), 'impact-deep-firm', -4); H(218, (-1.,), 'door_wood_creaks_1', -6, z=1.3, pitch=1.3); run(st(219), en(219) - .4, .2, -13)
    m = TL[220]['end'] / 2 - TL[220]['t'] / 2; H(220, m - .05, 'impact-deep-hard', 2, lo=40); H(220, m - .04, 'click-snap-firm', 0, pitch=.6); H(220, m, 'boom-hit-soft', -5); H(221, 0, 'door_wood_creaks_5', -11, pitch=.85); H(224, .3, 'wind_4', -13, z=2.5, fi=.2, fo=.7); H(225, .3, 'foley-paper-slide', -9, pitch=.7); H(225, 1.3, 'swish-soft', -11); H(228, .4, 'whoosh-slow-hard', -5); H(229, .3, 'foley-wood-slide', -9)
    run(st(230), en(230), .21, -13); H(230, .75, 'impact-heavy-soft', -7); H(230, .78, 'props-splash', -12, hi=3000); H(234, .1, 'whoosh-slow-medium', -8); H(235, .1, 'foley-fabric-touch', -5); H(235, .9, 'foley-paper-slide', -13, pitch=.8); H(236, .2, 'foley-wood-slide', -11, pitch=.7); H(236, 1., 'foley-wood-slide', -11, pitch=.65); H(237, .0, 'props-drip', -16)
    # the family
    H(241, .8, 'foley-fabric-slide', -19); H(269, 0, 'door_wood_creaks_5', -9); H(280, .7, 'impact-heavy-soft', -15); H(280, 1.6, 'foley-fabric-touch', -16); H(281, (-.7,), 'foley-fabric-slide', -17); H(282, .1, 'rooster_1', -30, hi=3500); run(st(283) + .2, en(283), .42, -22); H(284, .7, 'props-tape', -12); H(284, 1.9, 'props-tape', -14, pitch=1.2); H(289, .4, 'mechanical-ratchet-light', -16)
    H(298, .2, 'shimmer-long-soft', -17); H(303, (-.4,), 'shimmer-medium-soft', -18)
    run(st(291), st(291) + 1., .22, -14); run(st(292), en(292), .21, -15); H(292, (-.9,), 'whoosh-slow-medium', -9); H(293, .1, 'foley-paper-slide', -9, pitch=.7); H(293, .4, 'whoosh-slow-soft', -10); H(293, 1.3, 'whoosh-slow-soft', -12); H(319, .1, 'swish-soft', -16)
if __name__ == '__main__': main()
