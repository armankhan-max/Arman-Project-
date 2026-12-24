"""raw/ -> vo/ : per-character pitch, emotion loudness, shout grit/echo, breathy whispers. Resumable by mtime."""
import os, subprocess, numpy as np, soundfile as sf
from scipy import signal
SR = 48000; SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.txt'); os.makedirs('vo', exist_ok=True)
L = [l.rstrip('\n').split('|') for l in open(SRC) if l.strip() and l[0] != '#']
PITCH = {'gramps': -2.2, 'teen': 1.6, 'kid': 1.2, 'pip': 1.5, 'narr': 0}                  # semitones, formants move along a little
TEMPO = {'narr': 1.04, 'gramps': 1.0}
STRETCH = {'e9': .86, 'e4': .85, 'e6': .72, 'j5': .66, 'o20': .85}
CAP = {'soft': 15.5, 'slow': 16, 'whisper': 16, 'serious': 16.5}                              # characters per second: hurried takes are slowed down to this
DB = {'n': 0, 'hook': 1, 'dry': -.5, 'slow': -.5, 'soft': -1.5, 'whisper': -4, 'excited': 1.5, 'shout': 3.5, 'scream': 5, 'worried': .5, 'angry': 2.5, 'laugh': 2, 'serious': 0}
def act(a):
    h = SR // 50; n = len(a) // h; e = np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1)); g = e > .12 * np.percentile(e, 95); return np.sqrt((e[g] ** 2).mean())
def whisper(a, k=.6):
    f, t, Z = signal.stft(a, SR, nperseg=1024); rng = np.random.default_rng(3); N = np.abs(Z) * np.exp(2j * np.pi * rng.random(Z.shape)); N *= (np.clip(f / 1500, .1, 1.6))[:, None]
    return signal.istft(Z * (1 - k) + N * k, SR, nperseg=1024)[1][:len(a)]
for id_, who, em, text, _ in L:
    i, o = f'raw/{id_}.wav', f'vo/{id_}.wav'
    if not os.path.exists(i) or (os.path.exists(o) and os.path.getmtime(o) > max(os.path.getmtime(i), os.path.getmtime(__file__))): continue
    p = PITCH.get(who, 0); tp = TEMPO.get(who, 1) * STRETCH.get(id_, 1); hot = em in ('shout', 'scream'); y, ys = sf.read(i, dtype='float32'); v = np.nonzero(np.abs(y) > .012)[0]; rate = len(text) * ys / max(1, v[-1] - v[0]); tp = max(.76, min(tp, CAP.get(em, 19) / rate)) if len(text) > 12 else tp
    af = f'highpass=f=75,rubberband=pitch={2 ** (p / 12):.4f}:tempo={tp}:formant=shifted:pitchq=quality,equalizer=f=220:t=q:w=1:g={-1.5 if who != "gramps" else 1},equalizer=f=3600:t=q:w=.9:g=2.5,equalizer=f=9500:t=q:w=.8:g=2'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', i, '-af', af, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout; a = np.frombuffer(raw, np.float32).copy()
    g = np.nonzero(np.abs(a) > .012)[0]; a = a[max(0, g[0] - 1200):g[-1] + 3600]
    if em == 'whisper': a = whisper(a)
    a /= act(a); e = np.abs(a); q = signal.lfilter([.004], [1, -.996], e); q = np.maximum(q, .3); a *= (1 / q) ** .3; a /= act(a)      # gentle levelling
    if hot: a = np.tanh(a * .55) / .55; a += .08 * signal.lfilter(*signal.butter(2, [900 / 24000, 4200 / 24000], 'band'), np.tanh(a * 3)); a /= act(a)
    a *= .105 * 10 ** (DB[em] / 20); n = len(a); fi, fo = 240, 1400; a[:fi] *= np.linspace(0, 1, fi); a[-fo:] *= np.linspace(1, 0, fo)
    a = np.where(np.abs(a) > .7, np.sign(a) * (.7 + .28 * np.tanh((np.abs(a) - .7) / .28)), a); sf.write(o, a.astype(np.float32), SR, subtype='FLOAT')
print(len(os.listdir('vo')), 'lines')
