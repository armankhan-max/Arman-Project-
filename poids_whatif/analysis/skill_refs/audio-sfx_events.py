# sfx_events.py - find SFX-like events in the non-vocal stem (librosa, system python)
# An event = a band envelope rising > THR dB above its 3 s rolling median. Reports attack, length,
# noisiness (flatness), centroid, tonal peak and whether low-end hits with it -> heuristic type.
# run: python sfx_events.py stems\bg.wav sfx_events.json
import sys, json
import numpy as np, librosa
from scipy.ndimage import median_filter, uniform_filter1d

y, sr = librosa.load(sys.argv[1], sr=22050)
HOP = 220   # 10 ms
S = np.abs(librosa.stft(y, n_fft=2048, hop_length=HOP))
f = librosa.fft_frequencies(sr=sr, n_fft=2048)
t = librosa.frames_to_time(np.arange(S.shape[1]), sr=sr, hop_length=HOP)
fps = sr / HOP

def benv(lo, hi):
    m = (f >= lo) & (f < hi)
    e = librosa.amplitude_to_db(np.sqrt((S[m] ** 2).sum(0)) + 1e-9)
    return uniform_filter1d(e, 3)

hi = benv(1500, 11000)
lo = benv(30, 160)
flat = librosa.feature.spectral_flatness(S=S)[0]
cent = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
base = median_filter(hi, size=int(3 * fps), mode="nearest")
base_lo = median_filter(lo, size=int(3 * fps), mode="nearest")
THR = float(sys.argv[3]) if len(sys.argv) > 3 else 7.0
act = hi > base + THR
ev = []
i = 0
while i < len(act):
    if act[i]:
        j = i
        while j < len(act) and (act[j] or (j + 6 < len(act) and act[j:j + 6].any())):
            j += 1
        if j - i >= 3:
            seg = slice(i, j)
            pk = i + int(np.argmax(hi[seg]))
            # dominant frequency in the event (tonal check)
            spec = S[(f > 300), i:j].mean(1)
            fpk = float(f[f > 300][np.argmax(spec)])
            lo_hit = float((lo[i:min(len(lo), j + 5)] - base_lo[i:min(len(lo), j + 5)]).max())
            fl = float(flat[seg].mean())
            dur = (j - i) / fps
            att = (pk - i) / fps
            if lo_hit > 10 and att < 0.05:
                kind = "impact"
            elif fl < 0.01 and fpk > 1500:
                kind = "tonal-high (sparkle/ring/whistle)"
            elif fl < 0.01:
                kind = "tonal (metal/ring/music)"
            elif att > 0.08 and dur > 0.2:
                kind = "swell (whoosh/riser/crowd)"
            elif dur < 0.12:
                kind = "click/tick (shutter/pencil/step)"
            else:
                kind = "noise burst (whoosh/splash/flag)"
            ev.append({"t": round(float(t[i]), 2), "peak": round(float(t[pk]), 2), "dur": round(dur, 2),
                       "attack": round(att, 2), "excess_db": round(float((hi - base)[seg].max()), 1),
                       "lo_hit_db": round(lo_hit, 1), "flat": round(fl, 3), "cent": int(cent[seg].mean()),
                       "fpk": int(fpk), "kind": kind})
        i = j
    else:
        i += 1
# low-only hits (sub drops / booms) not caught above
lo_act = (lo - base_lo) > 12
k = 0
while k < len(lo_act):
    if lo_act[k]:
        j = k
        while j < len(lo_act) and lo_act[j]:
            j += 1
        tk = float(t[k])
        if not any(abs(e["t"] - tk) < 0.15 for e in ev):
            ev.append({"t": round(tk, 2), "peak": round(float(t[k + int(np.argmax(lo[k:j]))]), 2), "dur": round((j - k) / fps, 2),
                       "attack": 0.0, "excess_db": 0.0, "lo_hit_db": round(float((lo - base_lo)[k:j].max()), 1),
                       "flat": round(float(flat[k:j].mean()), 3), "cent": int(cent[k:j].mean()), "fpk": 0, "kind": "low boom/kick"})
        k = j
    else:
        k += 1
ev.sort(key=lambda e: e["t"])
json.dump(ev, open(sys.argv[2], "w"), indent=0)
for e in ev:
    print(f"{e['t']:6.2f} pk{e['peak']:6.2f} d{e['dur']:5.2f} att{e['attack']:5.2f} +{e['excess_db']:4.1f}dB lo{e['lo_hit_db']:5.1f} "
          f"fl{e['flat']:.3f} c{e['cent']:5d} f{e['fpk']:5d}  {e['kind']}")
