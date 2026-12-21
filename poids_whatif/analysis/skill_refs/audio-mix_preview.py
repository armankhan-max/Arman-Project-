# mix_preview.py - VO (-16 LUFS) + SFX + music (low, ducked under the VO) -> mix_preview.wav
# run: .venv\Scripts\python.exe mix_preview.py
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.ndimage import maximum_filter1d, uniform_filter1d

SR = 48000
vo, _ = sf.read("vo.wav")
fx, _ = sf.read("sfx.wav")
mu, _ = sf.read("music.wav")
n = int(round(70.2 * SR))
vo, fx, mu = (np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n] for x in (vo, fx, mu))
meter = pyln.Meter(SR)


def to_lufs(x, target):
    return x * 10 ** ((target - meter.integrated_loudness(x)) / 20)


vo = to_lufs(vo, -16.0)
fx = to_lufs(fx, -24.0)
mu = to_lufs(mu, -27.0)            # music bed sits low
# sidechain: VO envelope -> duck music by ~7 dB (and SFX beds by ~3 dB), 40 ms attack / 300 ms release
e = np.abs(vo).mean(1)
hop = 480
fr = maximum_filter1d(e[: len(e) // hop * hop].reshape(-1, hop).max(1), 3)
on = (20 * np.log10(fr + 1e-9) > -40).astype(float)
on = maximum_filter1d(on, 25)                     # hold 250 ms
on = uniform_filter1d(on, 12)                     # smooth ramps
g = np.repeat(on, hop)
g = np.pad(g, (0, n - len(g)), mode="edge")[:n]
mu *= (1 - g * (1 - 10 ** (-7 / 20)))[:, None]
fx *= (1 - g * (1 - 10 ** (-3 / 20)))[:, None]
mix = vo + fx + mu
pk = np.max(np.abs(mix))
if pk > 0.95:                                      # soft-limit peaks only
    mix = np.where(np.abs(mix) > 0.8, np.sign(mix) * (0.8 + 0.15 * np.tanh((np.abs(mix) - 0.8) / 0.15)), mix)
sf.write("mix_preview.wav", mix.astype(np.float32), SR, subtype="PCM_24")
print("VO LUFS", round(meter.integrated_loudness(vo), 1), "mix LUFS", round(meter.integrated_loudness(mix), 1),
      "peak", round(float(np.max(np.abs(mix))), 3), "dur", len(mix) / SR)
