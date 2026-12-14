# re-TTS + re-align selected line indices, merging into build/lines.json
import re, json, sys, os, difflib, numpy as np, soundfile as sf, scipy.signal as ss
S = os.environ['VIDEO_WORK']
src = open(f'{S}/tools/tts_all.py').read()
ns = {}; exec(src[src.index('REPL = ['):src.index('def norm')], ns); REPL = ns['REPL']
def norm(t):
    for a, b in REPL: t = re.sub(a, b, t)
    return t
from kokoro_onnx import Kokoro
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
texts = []; sec = None
for raw in open(f'{S}/notes/script.txt'):
    raw = raw.strip()
    if not raw: continue
    if raw.startswith('##'): sec = raw[2:].strip(); continue
    texts.append((sec, raw))
L = json.load(open(f'{S}/build/lines.json'))
assert len(L) == len(texts)
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
def nt(w): return re.sub(r"[^a-z0-9]", "", w.lower())
for i in map(int, sys.argv[1:]):
    l = L[i]; l['text'] = texts[i][1]; l['tts'] = norm(l['text'])
    a, sr = k.create(l['tts'], voice=voice, speed=1.18, lang='en-us')
    e = np.abs(a); nz = np.where(e > 0.01)[0]; a = a[max(0, nz[0]-240):min(len(a), nz[-1]+1200)]
    sf.write(l['wav'], a, sr); l['dur'] = len(a)/sr
    a16 = ss.resample_poly(a, 2, 3).astype('float32')
    segs, _ = m.transcribe(a16, word_timestamps=True, beam_size=5, language='en')
    W = [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]
    disp = l['text'].split(); A = [nt(x) for x in disp]; B = [nt(w[2]) for w in W]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False); tim = [None]*len(disp)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): tim[blk.a+j] = (W[blk.b+j][0], W[blk.b+j][1])
    known = [j for j, t in enumerate(tim) if t]
    for j in range(len(disp)):
        if tim[j] is None:
            prev = max([q for q in known if q < j], default=None); nxt = min([q for q in known if q > j], default=None)
            s0 = tim[prev][1] if prev is not None else 0.0; e0 = tim[nxt][0] if nxt is not None else l['dur']
            run = [q for q in range(len(disp)) if q not in known and (prev is None or q > prev) and (nxt is None or q < nxt)]
            tim[j] = (s0+(e0-s0)*run.index(j)/len(run), s0+(e0-s0)*(run.index(j)+1)/len(run))
    l['words'] = [[round(t[0], 3), round(t[1], 3), w] for t, w in zip(tim, disp)]
    l['asr'] = " ".join(w[2] for w in W); l['ratio'] = round(sm.ratio(), 3)
    print(i, l['ratio'], round(l['dur'], 2), l['asr'])
json.dump(L, open(f'{S}/build/lines.json', 'w'), indent=1)
