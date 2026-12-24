"""Places the voice takes on the timeline, aligns words, extracts mouth curves -> words.json, amp.npy, voice_dry list"""
import sys, os, re, json, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.txt'); FPS = 25; VO = 'vo'
L = [l.rstrip('\n').split('|') for l in open(SRC) if l.strip() and l[0] != '#']; nt = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
cache = json.load(open('align.json')) if os.path.exists('align.json') else {}; m = None; out = []; t = .5
for id_, who, em, text, gap in L:
    f = f'{VO}/{id_}.wav'; a, sr = sf.read(f, dtype='float32'); dur = len(a) / sr; key = f'{id_}:{dur:.3f}:{text}'
    if key not in cache:
        m = m or WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=2); import librosa
        W = [(w.start, w.end, w.word.strip()) for s in m.transcribe(librosa.resample(a, orig_sr=sr, target_sr=16000), word_timestamps=True, language='en', initial_prompt=text, temperature=0, beam_size=3, condition_on_previous_text=False)[0] for w in s.words]
        disp = text.split(); A, B = [nt(x) for x in disp], [nt(w[2]) for w in W]; tim = [None] * len(disp)
        for b in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
            for j in range(b.size): tim[b.a + j] = (W[b.b + j][0], W[b.b + j][1])
        n = len(disp); ch = np.cumsum([0] + [len(x) + 2 for x in disp]); est = lambda j: dur * ch[j] / ch[-1]
        for j in range(n):
            if tim[j] is None:
                pv = max([k for k in range(j) if tim[k]], default=None); nx = min([k for k in range(j + 1, n) if tim[k]], default=None); lo = tim[pv][1] if pv is not None else 0; hi = tim[nx][0] if nx is not None else dur; run = (nx if nx is not None else n) - j; tim[j] = (lo, max(lo + .05, lo + (hi - lo) / run))
        cache[key] = [[round(float(x[0]), 3), round(float(x[1]), 3), w] for x, w in zip(tim, disp)]
        if len(cache) % 10 == 0: json.dump(cache, open('align.json', 'w')); print(len(cache), flush=True)
    out.append(dict(id=id_, who=who, em=em, text=text, start=round(t, 3), dur=round(dur, 3), words=cache[key])); t += dur + float(gap) * .92
json.dump(cache, open('align.json', 'w')); total = t + .6; json.dump(dict(total=total, lines=out), open('words.json', 'w'), indent=0)
N = int(total * FPS) + 2; amp = np.zeros(N); wid = np.full(N, .5)
for o in out:
    a, sr = sf.read(f"{VO}/{o['id']}.wav", dtype='float32'); h = sr // FPS; n = len(a) // h; i0 = int(round(o['start'] * FPS)); q = []
    for k in range(n): x = a[k * h:(k + 1) * h]; sp = np.abs(np.fft.rfft(x * np.hanning(h))); fr = np.fft.rfftfreq(h, 1 / sr); q.append((np.sqrt((x ** 2).mean()), (sp * fr).sum() / (sp.sum() + 1e-6)))
    q = np.array(q); e = q[:, 0] / (np.percentile(q[:, 0], 92) + 1e-6); e = np.clip((e - .12) / .8, 0, 1.15) ** .8; e = np.where(np.arange(n) % 2 == 1, e * .86, e); amp[i0:i0 + n] = e; wid[i0:i0 + n] = np.clip((q[:, 1] - 900) / 2600, 0, 1)
np.save('amp.npy', np.stack([amp, wid])); print('total', round(total, 1), 's', len(out), 'lines')
