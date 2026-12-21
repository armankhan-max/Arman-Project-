# separate.py - demucs htdemucs stem split of the reference audio (analysis only)
# run: audio\.venv\Scripts\python.exe separate.py ref_audio.wav stems
import sys, os
import numpy as np, soundfile as sf, torch
from scipy.signal import resample_poly
from demucs.pretrained import get_model
from demucs.apply import apply_model

src, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
x, sr = sf.read(src, dtype="float32")
m = get_model("htdemucs")
m.eval()
xr = resample_poly(x, 441, 480, axis=0).astype(np.float32) if sr == 48000 else x
wav = torch.from_numpy(xr.T.copy())
ref = wav.mean(0)
wav = (wav - ref.mean()) / ref.std()
with torch.no_grad():
    est = apply_model(m, wav[None], device="cpu", shifts=1, split=True, overlap=0.25, progress=False)[0]
est = est * ref.std() + ref.mean()
for name, s in zip(m.sources, est):
    y = resample_poly(s.numpy().T, 480, 441, axis=0)[: len(x)]
    sf.write(os.path.join(outdir, f"{name}.wav"), y, 48000, subtype="PCM_16")
    print(name, float(np.sqrt((y ** 2).mean())))
