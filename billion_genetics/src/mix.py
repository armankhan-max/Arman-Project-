"""music (Kevin MacLeod CC BY 4.0) + synthesised SFX + ducking -> mix.wav (-14 LUFS)"""
import json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.ndimage import uniform_filter1d as uf
import synth as A
SR = 44100; A.SR = SR
import engine, shots
F = engine.finalize(); TL = {q['id']: q for q in engine.TL}; TOT = engine.TOTAL; N = int(TOT * SR) + SR; rg = np.random.default_rng(5)
def sh(id, k=0): return [q for q in F if q['id'] == id][k]
def flt(x, lo=None, hi=None): 
    if lo: x = sosfilt(butter(2, lo, 'high', fs=SR, output='sos'), x)
    if hi: x = sosfilt(butter(2, hi, 'low', fs=SR, output='sos'), x)
    return x
def nz(d): return rg.standard_normal(int(d * SR))
def T(d): return np.arange(int(d * SR)) / SR
def ex(d, k): return np.exp(-T(d) * k)
# ---- sounds
def ring(n=2, g=.16):
    out = np.zeros(int(n * 1.5 * SR) + SR)
    for r in range(n):
        for i, m in enumerate((76, 79, 83, 79, 76, 79, 83, 88)): f = A.midi(m); y = (np.sin(2 * np.pi * f * T(.4)) + .35 * np.sin(4 * np.pi * f * T(.4))) * ex(.4, 11); s = int((r * 1.5 + i * .11) * SR); out[s:s + len(y)] += y
        b = np.sign(np.sin(2 * np.pi * 150 * T(.8))) * .12; b = flt(b, None, 500); s = int(r * 1.5 * SR); out[s:s + len(b)] += b
    return out * g
def beeps(d, bpm=62, g=.05, f=880, flat=0):
    out = np.zeros(int(d * SR)); t = 0
    while t < d - .2 - flat: y = np.sin(2 * np.pi * f * T(.09)) * np.hanning(int(.09 * SR)) ** .4; s = int(t * SR); out[s:s + len(y)] += y[:len(out) - s]; t += 60 / bpm
    if flat: y = np.sin(2 * np.pi * f * T(flat)); y[:400] *= np.linspace(0, 1, 400); y *= np.linspace(1, .0, len(y)); out[-len(y):] += y * .7
    return out * g
def hb(d, bpm=66, g=.5):
    out = np.zeros(int(d * SR) + SR); t = 0
    while t < d:
        for o, a in ((0, 1), (.2, .7)): y = np.sin(2 * np.pi * (52 + 26 * ex(.22, 30)) * T(.22)) * ex(.22, 17) * a; s = int((t + o) * SR); out[s:s + len(y)] += y[:max(0, len(out) - s)]
        t += 60 / bpm
    return out[:int(d * SR)] * g
def birds(d, g=.05):
    out = np.zeros(int(d * SR)); t = .3
    while t < d - 1:
        f = rg.uniform(2600, 4600); 
        for i in range(rg.integers(2, 6)):
            y = np.sin(2 * np.pi * np.cumsum(f * (1 + .12 * np.sin(np.linspace(0, 5, int(.09 * SR))))) / SR) * np.hanning(int(.09 * SR)); s = int((t + i * .12) * SR); 
            if s + len(y) < len(out): out[s:s + len(y)] += y * rg.uniform(.3, 1)
        t += rg.uniform(.7, 2.4)
    return out * g + flt(nz(d), 200, 900) * .004
def wh(d=.55, g=.13): y = flt(nz(d), 300, 2600); return y * np.hanning(len(y)) ** 1.5 * g
def boom(g=.5): return np.sin(2 * np.pi * (38 + 45 * ex(1.6, 9)) * T(1.6)) * ex(1.6, 2.6) * g
def crash(g=.5): y = flt(nz(.9), 120, 5000) * ex(.9, 9); [y.__setitem__(slice(int(o * SR), int(o * SR) + 2000), y[int(o * SR):int(o * SR) + 2000] + flt(nz(.0454), 600, 3500)[:2000] * ex(.0454, 90)[:2000] * 1.4) for o in (.05, .12, .21, .3)]; return (y + .8 * np.pad(boom(1), (0, 0))[:len(y)]) * g * .5
def splash(g=.4): y = flt(nz(1.6), 400, 6000) * np.minimum(T(1.6) / .03, 1) * ex(1.6, 3.4); return y * g * .45
def bub(d, g=.12):
    out = np.zeros(int(d * SR))
    for _ in range(int(d * 9)): s = rg.integers(0, max(1, len(out) - 5000)); f = rg.uniform(280, 700); y = np.sin(2 * np.pi * (f + 2400 * T(.09)) * T(.09)) * ex(.09, 34); out[s:s + len(y)] += y * rg.uniform(.3, 1)
    return out * g + flt(nz(d), 60, 320) * .03
def ding(m=84, g=.14): f = A.midi(m); return sum(np.sin(2 * np.pi * f * r * T(1.6)) * ex(1.6, 3.2 * r) / r for r in (1, 2.01, 3.02)) * g
def spark(g=.06): out = np.zeros(int(1.8 * SR)); [out.__setitem__(slice(int(i * .07 * SR), int(i * .07 * SR) + int(.8 * SR)), out[int(i * .07 * SR):int(i * .07 * SR) + int(.8 * SR)] + np.sin(2 * np.pi * A.midi(m) * T(.8)) * ex(.8, 6)) for i, m in enumerate((84, 88, 91, 96, 100, 103))]; return out * g
def fire(d, g=.14): y = flt(nz(d), 200, 1400) * .25; k = np.zeros(int(d * SR)); k[rg.integers(0, len(k), int(d * 16))] = rg.uniform(1, 5, int(d * 16)); y += flt(fftconvolve(k, ex(.01, 500), 'same'), 700, 6000) * 1.2; return y * np.hanning(len(y)) ** .3 * g
def alarm(d, g=.05): return flt(np.sin(2 * np.pi * np.cumsum(700 + 260 * np.sign(np.sin(2 * np.pi * 2 * T(d)))) / SR), 300, 2600) * g
def tickc(g=.16): return flt(nz(.04), 1500, 6000) * ex(.04, 140) * g
def ticks(d, r=2, g=.13, acc=0):
    out = np.zeros(int(d * SR) + 4000); t = 0
    while t < d: y = tickc(g); s = int(t * SR); out[s:s + len(y)] += y; t += 1 / (r + acc * t)
    return out
def bike(d, g=.05): out = np.zeros(int(d * SR) + 4000); t = 0; y = flt(nz(d), 300, 1500) * .012; out[:len(y)] += y; return out + ticks(d, 13, g * .5)[:len(out)]
def crowdn(d, g=.09): y = flt(nz(d), 500, 2600); m = 1 + .5 * np.interp(T(d), np.linspace(0, d, int(d * 9) + 2), rg.uniform(-1, 1, int(d * 9) + 2)); return y * m * np.hanning(len(y)) ** .4 * g
def cricket(d, g=.012): y = np.sin(2 * np.pi * 4300 * T(d)) * (np.sin(2 * np.pi * 28 * T(d)) > 0) * (np.sin(2 * np.pi * .9 * T(d)) > .1); return flt(y, 3000, 6500) * g
def carn(d, g=.12): t = T(d); y = sum(np.sin(2 * np.pi * 47 * k * t + 2 * np.sin(2 * np.pi * .3 * t)) / k for k in range(1, 7)) * .3 + flt(nz(d), 60, 500) * .5; return y * np.hanning(len(y)) ** .5 * g
def raind(d, g=.07): return flt(nz(d), 900, 7000) * g * np.hanning(int(d * SR)) ** .25
def wind(d, g=.05): return flt(nz(d), 150, 700) * (1 + .6 * np.sin(2 * np.pi * .23 * T(d))) * g * np.hanning(int(d * SR)) ** .3
def drops(d, g=.12):
    out = np.zeros(int(d * SR) + SR); t = .2
    while t < d: y = np.sin(2 * np.pi * (900 + 1700 * T(.12)) * T(.12)) * ex(.12, 40); s = int(t * SR); out[s:s + len(y)] += y; t += 1 / .9
    return out * g
def switch(g=.4): return np.concatenate([tickc(1), np.zeros(1200), tickc(.6)]) * g
def door(g=.3): y = np.concatenate([switch(1.5), flt(nz(.5), 80, 600) * np.hanning(int(.5 * SR)) * .8]); return y * g
def fall(g=.12): return np.sin(2 * np.pi * np.cumsum(1300 * np.exp(-T(.8) * 1.5)) / SR) * np.hanning(int(.8 * SR)) ** .5 * g
fxb = np.zeros((N, 2))
def put(at, y, pan=0., rev=0.):
    if rev: ir = nz(1.6) * ex(1.6, 3.6); y = np.concatenate([y, np.zeros(SR)]); y = y + rev * fftconvolve(y, ir)[:len(y)] / 60
    f = min(200, len(y) // 4); y = y.copy(); y[-f:] *= np.linspace(1, 0, f); s = int(max(0, at) * SR); y = y[:N - s]; fxb[s:s + len(y), 0] += y * min(1, 1 - pan); fxb[s:s + len(y), 1] += y * min(1, 1 + pan)
def on(id, k, fn, off=0., pan=0., rev=0.): q = sh(id, k); put(q['a'] + off, fn(q['b'] - q['a']), pan, rev)
c_ = lambda y: (lambda d: y)
on('000', 0, lambda d: cricket(d + 4)); put(1.4, ring(1, .15), .2, .25); on('000', 1, c_(ring(2, .13)), .1, .1, .2)
on('001', 1, lambda d: beeps(d)); on('006', 1, c_(wh(.8)), -.35); on('006', 1, c_(spark()), .1, 0, .3); on('008', 0, lambda d: fire(d)); on('010', 0, lambda d: hb(d)); on('011', 0, c_(ding(84, .08)))
on('013', 0, lambda d: beeps(d, 52, .06, 880, 1.6)); on('013', 1, lambda d: hb(d, 104, .5)); on('014', 0, lambda d: ticks(d, 4, .13, 5)); on('014', 0, c_(wh(1.4, .16)), 1.6)
on('015', 0, lambda d: birds(d + 6)); on('017', 0, c_(ding(79, .05)), .9); on('021', 1, c_(wh(.9, .12)), -.4); on('025', 0, c_(spark(.07)), 0, 0, .3)
for i in range(5): q = sh('026'); put(q['a'] + (q['b'] - q['a']) * (.14 + i * .14), ding(79 + (0, 2, 4, 7, 12)[i], .09), -.4 + i * .2, .2)
on('028', 0, lambda d: fire(d, .09)); on('030', 0, lambda d: fire(d, .16)); on('031', 0, c_(boom(.4))); on('034', 0, lambda d: birds(d + 3, .035)); on('036', 0, c_(switch(.5)), 1.5)
q = sh('036', 1); put(q['a'] + .6, ticks(1.8, 7, .16)); q = sh('038'); d = q['b'] - q['a']; put(q['a'] + d * .32, alarm(d * .6)); on('039', 0, lambda d: wind(d, .06)); on('039', 0, lambda d: fire(d, .1))
on('044', 0, lambda d: birds(d)); on('044', 1, c_(fall()), .1); on('045', 0, c_(boom(.3))); on('046', 0, c_(crash(.55)), -.12); on('047', 1, c_(ding(72, .07)), 0, 0, .4); on('050', 0, lambda d: birds(d + 2, .035)); on('051', 1, lambda d: ticks(d, 11, .05))
on('052', 0, lambda d: birds(d + 2, .03)); q = sh('053', 1); put(q['a'] + (q['b'] - q['a']) * .5, splash(.6)); on('054', 0, lambda d: bub(d)); on('056', 1, lambda d: bub(d, .09)); on('057', 0, lambda d: bub(d, .1))
on('059', 0, lambda d: bike(d)); on('060', 0, lambda d: bike(d)); on('060', 1, lambda d: bike(d)); on('061', 0, lambda d: hb(d, 96, .35)); on('062', 0, lambda d: wind(d, .06))
for i in range(7): q = sh('062', 1); put(q['a'] + (q['b'] - q['a']) * (.25 + i * .08), ding(76 + (0, 2, 4, 5, 7, 9, 12)[i], .08), -.5 + i * .16, .2)
on('065', 0, lambda d: crowdn(d + .4)); on('066', 0, c_(boom(.3))); on('068', 1, c_(ding(67, .07)), .1, 0, .4); on('074', 1, lambda d: birds(d, .03)); on('076', 0, lambda d: ticks(d * .45, 3, .12, 6))
for i in range(5): q = sh('076'); put(q['a'] + (q['b'] - q['a']) * (.42 + i * .08), ding(76 + 3 * i, .08), -.4 + i * .2, .2)
on('077', 0, lambda d: cricket(d * 2)); on('088', 1, lambda d: hb(d, 80, .4)); on('090', 0, c_(spark(.05)), .4, 0, .3); on('092', 0, c_(spark(.06)), 2.2, 0, .3); on('093', 0, c_(wh(.8, .12)), -.3)
on('098', 0, c_(ring(2, .13)), 0, .1, .2); on('101', 0, lambda d: carn(d + 1.5)); on('101', 1, lambda d: carn(d + 1, .1)); on('103', 0, lambda d: beeps(d, 70, .03)); on('105', 0, lambda d: drops(d), 0, 0, .3); on('105', 1, lambda d: beeps(d, 74, .035)); on('106', 0, lambda d: birds(d + 5, .035)); on('109', 0, lambda d: carn(d, .09)); on('109', 1, lambda d: birds(d, .035))
on('111', 1, lambda d: hb(d, 58, .35)); on('114', 0, lambda d: birds(d + 1, .03)); on('123', 0, lambda d: wind(d + 5, .045)); on('123', 0, lambda d: birds(d + 7, .035)); on('124', 0, lambda d: birds(d, .035)); on('126', 1, c_(switch(.6)), .2); on('128', 1, lambda d: hb(d, 56, .5)); on('128', 2, lambda d: fire(d, .1))
on('129', 0, c_(boom(.5))); on('130', 0, lambda d: hb(d, 112, .3)); on('132', 0, lambda d: beeps(d, 96, .045)); on('133', 0, lambda d: beeps(d, 104, .035)); on('134', 1, c_(boom(.35)), .3)
for i in range(3): q = sh('135'); put(q['a'] + (q['b'] - q['a']) * (.38 + i * .16), ring(2 if i < 2 else 1, .09), (-.6, 0, .6)[i], .15)
q = sh('136', 1); put(sh('136')['a'], ring(2, .13), 0, .2); put(q['a'] + (q['b'] - q['a']) * .6, switch(.6)); on('140', 0, c_(door(.45)), 0, 0, .4); on('143', 0, lambda d: drops(d), 0, 0, .3); on('143', 1, lambda d: beeps(d, 64, .035)); on('144', 0, lambda d: birds(d + 5, .03)); on('149', 0, lambda d: fire(d, .1)); on('149', 1, lambda d: hb(d, 60, .4)); on('153', 0, c_(spark(.06)), 0, 0, .3); on('155', 0, lambda d: birds(d * 1.8, .025)); on('155', 2, lambda d: raind(d)); on('156', 0, c_(spark(.05)), .1, 0, .3); on('159', 0, c_(spark(.08)), 1.6, 0, .3); on('160', 0, lambda d: birds(d + 9, .035)); on('162', 0, lambda d: birds(d, .035))
# ---- music: (from id, to id, track, offset s, level dB, fade in, fade out)
M = [('000', '006', 'Long Note Two', 29, -1, 2.5, 1.5), ('006', '013', 'Deep Haze', 0, 0, 1.2, 1.0), ('013', '015', 'Long Note Two', 108, 0, 1, 1.2), ('015', '021', 'Frost Waltz', 4, -1, 1.2, 2), ('021', '028', 'Dreamy Flashback', 0, 0, 1.5, 1.5),
 ('028', '032', 'Sneaky Adventure', 0, -1, .6, .8), ('032', '034', 'Water Lily', 40, 0, 1, 1.5), ('034', '038', 'Magic Scout - Cottages', 0, 0, 1, 1.5), ('038', '040', 'Lost Time', 0, 0, 1, 1.5), ('040', '044', 'Touching Moments One - Pulse', 0, 1, 1, 2),
 ('044', '049', 'Investigations', 0, 0, .5, 1.2), ('049', '052', 'Magic Scout - Cottages', 60, 0, 1, 1.2), ('052', '059', 'Carefree', 0, -1, .6, 1), ('059', '066', 'Inspired', 0, -1, .4, 1.2), ('066', '070', 'Impact Lento', 10, 0, .8, 1.8), ('070', '074', 'Touching Moments Four - Melody', 0, 1, 1.2, 2),
 ('074', '079', 'Wholesome', 0, 0, .6, 1), ('079', '084', 'Easy Lemon', 0, -1, .8, 1.4), ('084', '088', 'Comfortable Mystery 4', 0, -1, .8, 1.2), ('088', '091', 'Dreamy Flashback', 30, 0, 1, 1.4), ('091', '094', 'Echoes of Time v2', 10, 0, 1, 1.4), ('094', '098', 'Mesmerize', 20, 1, 1.4, 2),
 ('098', '102', 'Teller of the Tales', 60, 0, .8, 1.6), ('102', '110', 'Touching Moments Two - Higher', 0, 1, 1.5, 1.2), ('112', '114', 'Heartbreaking', 0, 1, .4, 1.4), ('114', '118', 'Enchanted Valley', 10, 0, 1.2, 1.6), ('118', '124', 'Bittersweet', 0, 0, 1.2, 2.4),
 ('124', '126', 'Wholesome', 60, -1, 1, 1.5), ('127', '129', 'Long Note Two', 100, 0, .8, .8), ('129', '135', 'Anxiety', 0, 0, .4, 1), ('135', '140', 'The Descent', 60, -1, .6, 1.4), ('140', '147', 'Eternal Hope', 78, 1, .8, 2.2), ('147', '151', 'Comfortable Mystery 4', 0, -1, 1, 1.4), ('151', '157', 'Echoes of Time v2', 60, 0, 1, 1.6), ('157', '162', 'Reawakening', 60, 1, 1.4, 1.5), ('162', None, 'Heartwarming', 0, 1, .8, 3)]
def dec(p, off, d): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(off), '-t', str(d), '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').reshape(-1, 2).astype(float)
mus = np.zeros((N, 2)); used = []
for a, b, n, off, g, fi, fo in M:
    s = TL[a]['a'] - .5 if a != '000' else 0; e = (TL[b]['a'] - .1 if b else TOT) + fo * .4; d = e - s; x = dec(f'mus/{n}.mp3', off, d)
    if len(x) / SR < d - .5: print('short', n, len(x) / SR, d); y = dec(f'mus/{n}.mp3', 0, d); x = np.concatenate([x, y])[:int(d * SR)]
    k = SR // 2; r = np.sqrt(np.maximum(uf((x ** 2).mean(1), k)[::2205], 0)); tgt = .085 * 10 ** (g / 20); w = np.clip(tgt / (np.percentile(r, 75) + 1e-5), .05, 14); x = x * w
    # slow leveller for very dynamic piano tracks
    k = SR * 3; r = np.interp(np.arange(len(x)), np.arange(len(r)) * 2205, np.convolve(r * w, np.ones(60) / 60, 'same')); x *= np.clip((tgt / (r + 1e-4)) ** .5, .5, 2)[:, None]
    f = int(fi * SR); x[:f] *= (np.linspace(0, 1, f) ** 1.4)[:, None]; f = int(fo * SR); x[-f:] *= (np.linspace(1, 0, f) ** 1.4)[:, None]; s = int(s * SR); x = x[:N - s]; mus[s:s + len(x)] += x; used.append(n)
v, _ = sf.read('voice.wav'); v = np.pad(v, (0, max(0, N - len(v))))[:N]
k = int(.05 * SR); env = np.sqrt(np.maximum(uf(v ** 2, k)[::441], 0)); act = np.clip(env / .05, 0, 1); d = np.zeros_like(act); g = 0
for i, a in enumerate(act): g += (a - g) * (.10 if a > g else .012); d[i] = g
duck = np.interp(np.arange(N), np.arange(len(d)) * 441, 1 - .62 * d)
ir = np.stack([nz(1.0) * ex(1.0, 7) for _ in 'ab'], 1); wet = np.stack([fftconvolve(flt(v, 250, 5000), ir[:, i])[:N] for i in (0, 1)], 1) * .0022
mus = np.stack([flt(mus[:, i], 40, None) for i in (0, 1)], 1); m = v[:, None] * 1.0 + wet + mus * duck[:, None] * .55 + fxb * (.75 * (1 - .35 * (1 - duck) / .62))[:, None] * 1.0
m = m[:int(TOT * SR)]; f = int(.8 * SR); m[-f:] *= np.linspace(1, 0, f)[:, None]; sf.write('pre.wav', (m / max(1, np.abs(m).max() / .98)).astype('f4'), SR, subtype='FLOAT'); sf.write('stem_mus.wav', (mus * duck[:, None] * .55).astype('f4'), SR)
j = subprocess.run(['ffmpeg', '-hide_banner', '-i', 'pre.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex('{'):])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'pre.wav', '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,alimiter=limit=.84:level=false", '-ar', '48000', 'mix.wav'], check=True)
json.dump(sorted(set(used)), open('tracks.json', 'w')); print('mix ok', j['input_i'], TOT)
