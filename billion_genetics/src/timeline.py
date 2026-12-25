"""vo/*.wav -> cleaned lines, tl.json, vis.npy (24 Hz mouth), voice.wav, captions_fr.srt"""
import json, os, subprocess, numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import butter, sosfilt, resample_poly
from script import L
from cast import CAST
SR = 44100; FPS = 24; T0 = 2.4
TEMPO = dict(N=.955, K=.9, L=.9, T=.97, P=.96)
CUT = json.load(open('cut.json')) if os.path.exists('cut.json') else {}   # id -> [start, end] seconds in raw file
def trim(x, sr, th=-42):
    k = int(sr * .01); e = np.sqrt(np.maximum(uf(x ** 2, k), 0)); r = 20 * np.log10(e / (np.percentile(e, 97) + 1e-9) + 1e-9); i = np.where(r > th)[0]; a, b = max(0, i[0] - int(.04 * sr)), min(len(x), i[-1] + int(.10 * sr)); return x[a:b]
def squeeze(x, sr, mx=.62):
    """shorten over-long pauses inside a line"""
    k = int(sr * .02); n = len(x) // k; e = np.sqrt((x[:n * k].reshape(n, k) ** 2).mean(1)); q = e < np.percentile(e, 95) * .012; out = []; i = 0
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        seg = x[i * k:j * k]
        if q[i] and len(seg) > mx * sr and i > 0 and j < n: h = int(mx * sr / 2); seg = np.concatenate([seg[:h], seg[-h:]])
        out.append(seg); i = j
    return np.concatenate(out + [x[n * k:]])
def load(l):
    p = f"vo/{l['id']}.wav"
    if not os.path.exists(p): return None
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if l['id'] in CUT: a, b = CUT[l['id']]; x = x[int(a * sr):int(b * sr) if b else None].copy(); f = int(.03 * sr); x[-f:] *= np.linspace(1, 0, f)
    x = squeeze(trim(x, sr), sr); sf.write('/tmp/claude-0/s/854852166748/scratchpad/w/_a.wav', x, sr); hpv = 75 if l['spk'] in 'NGPORT' else 130
    af = f"highpass=f={hpv},equalizer=f=260:t=q:w=1:g=-1.5,equalizer=f=3600:t=q:w=1.2:g=2,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=140:makeup=1,atempo={TEMPO.get(l['spk'], .98)}"
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '_a.wav', '-af', af, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4').astype(float)
    k = int(SR * .03); e = np.sqrt(np.maximum(uf(y ** 2, k), 0)); y *= .115 / np.sqrt((e[e > e.max() * .12] ** 2).mean()); f = int(.012 * SR); y[:f] *= np.linspace(0, 1, f); y[-f * 3:] *= np.linspace(1, 0, f * 3); return y
def main():
    tl, parts, t = [], [], T0
    for l in L:
        y = load(l)
        if y is None: y = np.zeros(int(SR * max(.7, len(l['tts']) / 15.5)))
        g = l['gap']; tl.append(dict(id=l['id'], spk=l['spk'], a=round(t, 3), b=round(t + len(y) / SR, 3), sec=l['sec'])); parts.append(y); t += len(y) / SR + g
    tot = tl[-1]['b'] + 4.5; v = np.zeros(int(tot * SR) + SR); vis = np.zeros((int(tot * FPS) + 48, 2), 'f4')
    for q, y in zip(tl, parts):
        i = int(q['a'] * SR); v[i:i + len(y)] += y; pk = None
        fr = [];
        for f in range(int(q['a'] * FPS), int(q['b'] * FPS) + 1):
            s = v[int((f - .6) / FPS * SR):int((f + 1.1) / FPS * SR)]
            r = np.sqrt((s ** 2).mean()); X = np.abs(np.fft.rfft(s * np.hanning(len(s)))); fq = np.fft.rfftfreq(len(s), 1 / SR); m = (fq > 200) & (fq < 4000); c = (X[m] * fq[m]).sum() / (X[m].sum() + 1e-9); fr.append((f, r, c))
        R = np.array([z[1] for z in fr]); p = np.percentile(R, 90) + 1e-6
        for f, r, c in fr: vis[f] = (np.clip((r / p) ** .8 * .95 - .06, 0, 1), np.clip(1.25 - c / 1300, 0, 1))
    np.save('vis.npy', vis); json.dump(tl, open('tl.json', 'w')); sf.write('voice.wav', v.astype('f4'), SR, subtype='FLOAT')
    ts = lambda s: '%02d:%02d:%02d,%03d' % (s // 3600, s % 3600 // 60, s % 60, s * 1000 % 1000); n = 0
    with open('captions_fr.srt', 'w') as h:
        for q, l in zip(tl, L):
            w = l['text'].split(); ch, cur = [], ''
            for z in w:
                if len(cur) + len(z) > 74: ch.append(cur); cur = ''
                cur = (cur + ' ' + z).strip()
            ch.append(cur); N = sum(map(len, ch)); a = q['a']
            for c in ch: b = a + (q['b'] - q['a']) * len(c) / N; n += 1; h.write(f'{n}\n{ts(a)} --> {ts(b)}\n{c}\n\n'); a = b
    print('total', tot, tot / 60)
if __name__ == '__main__': main()
