"""pick_mix.py LANG
For every script line: pick the cleanest of the generated takes (ASR check),
fit it into its slot (pitch-preserving tempo only if needed), get word
timings, then mix over the original SFX bed (bed level untouched)."""
import sys, json, re, os, subprocess, difflib, unicodedata
import numpy as np, soundfile as sf, scipy.signal as ss, pyloudnorm as pyln
from faster_whisper import WhisperModel

lang = sys.argv[1]
B = '/tmp/claude-0/s/206879061992/scratchpad/build'
S = json.load(open(f'{B}/script.json'))
lines, slots = S[lang], S.get('slots_' + lang, S['slots'])
SR = 48000
model = WhisperModel('small.en' if lang == 'en' else 'large-v3', device='cpu', compute_type='int8', cpu_threads=4)


def norm(t):
    t = unicodedata.normalize('NFC', t.lower())
    t = t.replace('़', '').replace('ँ', 'ं')     # nukta / chandrabindu spelling variants
    return re.sub(r"[^\w]", '', t)


def load(path):
    a, sr = sf.read(path, dtype='float32')
    if a.ndim > 1:
        a = a.mean(1)
    if sr != SR:
        a = ss.resample_poly(a, SR, sr).astype('float32')
    return a


def trim(a, thr_db=-45):
    w = int(0.01 * SR)
    e = np.array([np.sqrt(np.mean(a[i:i + w] ** 2) + 1e-12) for i in range(0, len(a) - w, w)])
    db = 20 * np.log10(e)
    on = np.where(db > thr_db)[0]
    if len(on) == 0:
        return a
    s = max(0, on[0] * w - int(0.02 * SR))
    t = min(len(a), (on[-1] + 1) * w + int(0.12 * SR))
    out = a[s:t].copy()
    f = int(0.008 * SR)
    out[:f] *= np.linspace(0, 1, f)
    out[-int(0.04 * SR):] *= np.linspace(1, 0, int(0.04 * SR))
    return out


def asr(a):
    a16 = ss.resample_poly(a, 1, 3).astype('float32')
    segs, _ = model.transcribe(a16, word_timestamps=True, beam_size=5, language=lang,
                               condition_on_previous_text=False)
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]


picked = []
for i, txt in enumerate(lines):
    slot = slots[i][1] - slots[i][0]
    best = None
    for c in range(9):
        p = f'{B}/vo_{lang}/l{i}_c{c}.wav'
        if not os.path.exists(p):
            continue
        a = trim(load(p))
        W = asr(a)
        hyp = ''.join(norm(w[2]) for w in W)
        ref = norm(txt)
        r = difflib.SequenceMatcher(None, ref, hyp, autojunk=False).ratio()
        dur = len(a) / SR
        tempo = max(1.0, dur / slot)
        # a take that needs squeezing or mis-speaks scores lower
        score = r - 0.6 * max(0.0, tempo - 1.0) - (0.3 if tempo > 1.15 else 0)
        print(f'line {i} take {c}: ratio {r:.3f} dur {dur:.2f}/{slot:.2f} tempo {tempo:.3f} score {score:.3f} | {" ".join(w[2] for w in W)}', flush=True)
        if best is None or score > best[0]:
            best = (score, c, a, r, dur, tempo)
    picked.append(best)
    print(f'==> line {i}: take {best[1]} ratio {best[3]:.3f} tempo {best[5]:.3f}', flush=True)

# fit, level, place
os.makedirs(f'{B}/fit_{lang}', exist_ok=True)
meter = pyln.Meter(SR)
total = int(33.11 * SR)
vo = np.zeros(total, np.float32)
cap_lines = []
for i, (score, c, a, r, dur, tempo) in enumerate(picked):
    txt = lines[i]
    raw = f'{B}/fit_{lang}/l{i}_raw.wav'
    fit = f'{B}/fit_{lang}/l{i}.wav'
    sf.write(raw, a, SR)
    af = 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1'
    if tempo > 1.0005:
        af = f'rubberband=tempo={min(tempo, 1.2):.4f}:pitchq=quality:transients=smooth:formant=preserved,' + af
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-ar', str(SR), '-ac', '1', fit], check=True)
    b, _ = sf.read(fit, dtype='float32')
    lv = meter.integrated_loudness(b) if len(b) > SR * 0.5 else -20
    b = b * 10 ** ((-16.0 - lv) / 20)          # every line at the same loudness
    st = int(slots[i][0] * SR)
    n = min(len(b), total - st)
    vo[st:st + n] += b[:n]
    W = asr(b)
    # map script words onto ASR word times (character alignment)
    words = txt.split()
    hyp_chars, hyp_t = [], []
    for (s0, e0, w) in W:
        nw = norm(w)
        for k, ch in enumerate(nw):
            hyp_chars.append(ch)
            hyp_t.append(s0 + (e0 - s0) * (k / max(1, len(nw))))
    ref_chars, ref_word = [], []
    for wi, w in enumerate(words):
        for ch in norm(w):
            ref_chars.append(ch)
            ref_word.append(wi)
    sm = difflib.SequenceMatcher(None, ref_chars, hyp_chars, autojunk=False)
    wt = [None] * len(words)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size):
            wi = ref_word[blk.a + j]
            if wt[wi] is None:
                wt[wi] = hyp_t[blk.b + j]
    known = [k for k in range(len(words)) if wt[k] is not None]
    end_line = W[-1][1] if W else len(b) / SR
    for k in range(len(words)):
        if wt[k] is None:
            prv = max([q for q in known if q < k], default=None)
            nxt = min([q for q in known if q > k], default=None)
            t0 = wt[prv] if prv is not None else 0.0
            t1 = wt[nxt] if nxt is not None else end_line
            wt[k] = t0 + (t1 - t0) * 0.5
    for k in range(1, len(words)):           # keep monotonic
        wt[k] = max(wt[k], wt[k - 1] + 0.05)
    off = slots[i][0]
    cw = [[round(off + wt[k], 3), round(off + (wt[k + 1] if k + 1 < len(words) else end_line), 3), words[k]] for k in range(len(words))]
    cap_lines.append({'words': cw, 'end': round(off + end_line, 3)})
    print(f'placed line {i} at {slots[i][0]:.2f} len {len(b)/SR:.2f} (slot ends {slots[i][1]:.2f})', flush=True)

# VO track to the original narration loudness (measured as stereo, like the original stem),
# peaks held by a transparent limiter, then over the untouched SFX bed
def lufs2(x):
    return meter.integrated_loudness(np.stack([x, x], 1))
for it in range(3):
    vo *= 10 ** ((-14.3 - lufs2(vo)) / 20)
    sf.write(f'{B}/_vo_tmp.wav', vo, SR, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{B}/_vo_tmp.wav', '-af',
                    'alimiter=limit=0.70:attack=3:release=60:level=disabled', '-c:a', 'pcm_f32le', f'{B}/_vo_lim.wav'], check=True)
    vo, _ = sf.read(f'{B}/_vo_lim.wav', dtype='float32')
    vo = vo[:total] if len(vo) >= total else np.pad(vo, (0, total - len(vo)))
print('VO LUFS(stereo)', round(lufs2(vo), 2), 'peak', round(float(np.abs(vo).max()), 3))
bed, bsr = sf.read('/tmp/claude-0/s/206879061992/scratchpad/fn/sep/htdemucs_ft/orig44/no_vocals.wav', dtype='float32')
bed = ss.resample_poly(bed, 160, 147, axis=0).astype('float32')[:total]
if len(bed) < total:
    bed = np.pad(bed, ((0, total - len(bed)), (0, 0)))
mix = bed + vo[:, None]
pk = np.abs(mix).max()
print('mix LUFS', round(meter.integrated_loudness(mix), 2), 'peak', round(float(pk), 3))
if pk > 0.95:
    mix *= 0.95 / pk
sf.write(f'{B}/vo_track_{lang}.wav', vo, SR)
sf.write(f'{B}/mix_{lang}.wav', mix, SR, subtype='PCM_24')
json.dump({'lang': lang, 'lines': cap_lines, 'picked': [[p[1], round(p[3], 3), round(p[5], 3)] for p in picked]},
          open(f'{B}/captions_{lang}.json', 'w'), ensure_ascii=False, indent=1)
print('written')
