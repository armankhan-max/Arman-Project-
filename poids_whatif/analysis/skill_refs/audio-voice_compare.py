# voice_compare.py - compare candidate TTS voices to the reference narrator (system python + librosa)
# run: python voice_compare.py voice_tests stems\vocals.wav
import sys, glob, os
import numpy as np, librosa

d, ref = sys.argv[1], sys.argv[2]
REF_SPANS = [(0.04, 4.93), (43.88, 48.12), (53.29, 56.04)]
TARGET = {1: 4.89, 13: 4.24, 16: 2.75}


def feats(y, sr):
    yt, _ = librosa.effects.trim(y, top_db=35)
    f0, vf, _ = librosa.pyin(yt, fmin=65, fmax=400, sr=sr, hop_length=320)
    f = f0[vf]
    m = librosa.feature.mfcc(y=yt, sr=sr, n_mfcc=20)[1:].mean(1)
    c = np.median(librosa.feature.spectral_centroid(y=yt, sr=sr)[0])
    return len(yt) / sr, np.median(f), np.percentile(f, 90) / np.percentile(f, 10), m, c


yr, sr = librosa.load(ref, sr=16000)
rf = [feats(yr[int(a * sr):int(b * sr)], sr) for a, b in REF_SPANS]
rF0 = np.mean([x[1] for x in rf]); rRange = np.mean([x[2] for x in rf]); rM = np.mean([x[3] for x in rf], 0); rC = np.mean([x[4] for x in rf])
print(f"REF  F0 {rF0:.0f} Hz  range x{rRange:.2f}  centroid {rC:.0f}")
for v in sorted({os.path.basename(p).rsplit('_', 1)[0] for p in glob.glob(os.path.join(d, '*.wav'))}):
    rows = []
    for k in (1, 13, 16):
        y, _ = librosa.load(os.path.join(d, f"{v}_{k}.wav"), sr=16000)
        rows.append((k,) + feats(y, sr))
    F0 = np.mean([r[2] for r in rows]); rg = np.mean([r[3] for r in rows]); M = np.mean([r[4] for r in rows], 0); C = np.mean([r[5] for r in rows])
    fit = " ".join(f"L{r[0]}:{r[1]:.2f}/{TARGET[r[0]]:.2f}" for r in rows)
    print(f"{v:34s} F0 {F0:.0f} Hz range x{rg:.2f} centroid {C:.0f}  mfcc-dist {np.linalg.norm(M - rM):.1f}  dur {fit}")
