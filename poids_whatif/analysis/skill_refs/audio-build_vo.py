# build_vo.py - line-by-line edge-tts narration, time-fitted to the reference line starts/lengths.
# Fit: 1) edge-tts `rate` brings the line near its slot, 2) ffmpeg atempo 0.85-1.15 fine-tunes, 3) else pad.
# run: .venv\Scripts\python.exe build_vo.py [voice] [pitch]
import sys, os, json, asyncio, subprocess
import numpy as np, soundfile as sf
import edge_tts
from vo_lines import line_times

VOICE = sys.argv[1] if len(sys.argv) > 1 else "en-US-AndrewMultilingualNeural"
PITCH = sys.argv[2] if len(sys.argv) > 2 else "+6Hz"
SR, DUR = 48000, 70.2
TMP = "vo_tmp"
os.makedirs(TMP, exist_ok=True)


def synth(text, rate, path):
    import time
    for attempt in range(6):   # the service rate-limits bursts; back off and retry
        try:
            asyncio.run(edge_tts.Communicate(text, VOICE, rate=f"{rate:+d}%", pitch=PITCH).save(path + ".mp3"))
            break
        except Exception as ex:
            print("  retry", attempt, type(ex).__name__)
            time.sleep(4 + 6 * attempt)
    else:
        raise RuntimeError("edge-tts failed")
    time.sleep(0.8)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path + ".mp3", "-ac", "1", "-ar", str(SR), path + ".wav"], check=True)
    y, _ = sf.read(path + ".wav")
    a = np.abs(y)
    thr = a.max() * 0.02
    idx = np.where(a > thr)[0]
    y = y[max(0, idx[0] - int(0.01 * SR)): idx[-1] + int(0.04 * SR)]
    return y


def atempo(y, f, path):
    sf.write(path + "_in.wav", y, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path + "_in.wav", "-filter:a", f"atempo={f:.4f}", path + "_at.wav"], check=True)
    return sf.read(path + "_at.wav")[0]


lines = line_times("words_hi.json", "stems/vocals.wav")
out = np.zeros(int(SR * DUR))
log = []
for k, L in enumerate(lines):
    nxt = lines[k + 1]["start"] if k + 1 < len(lines) else DUR
    # target = original length; a line may spill up to 0.35 s into the following pause (never past the
    # next line) so the neural rate stays <= +60% and the delivery is not rushed
    slot = min(L["end"] - L["start"] + 0.35, nxt - L["start"] - 0.12)
    slot = max(slot, L["end"] - L["start"])
    p = os.path.join(TMP, f"l{L['n']:02d}")
    rate = 0
    y = synth(L["text"], rate, p)
    for _ in range(3):   # converge the neural rate so atempo stays near 1.0
        ratio = len(y) / SR / slot
        if 0.97 <= ratio <= 1.06:
            break
        new = int(np.clip((1 + rate / 100) * ratio * 100 - 100, -25, 60))
        if new == rate:
            break
        rate = new
        y = synth(L["text"], rate, p)
    f = float(np.clip(len(y) / SR / slot, 0.85, 1.15))
    if abs(f - 1) > 0.01:
        y = atempo(y, f, p)
    room = (nxt - L["start"]) - 0.03
    if len(y) / SR > room:   # last resort, never overlap the next line
        y = y[: int(room * SR)]
        y[-int(0.03 * SR):] *= np.linspace(1, 0, int(0.03 * SR))
    i = int(L["start"] * SR)
    y = y[: len(out) - i]
    out[i:i + len(y)] += y
    log.append({"n": L["n"], "start": L["start"], "slot": round(slot, 2), "edge_rate": rate, "atempo": round(f, 3),
                "final_len": round(len(y) / SR, 2), "pad": round(max(0, slot - len(y) / SR), 2)})
    print(log[-1])
peak = np.max(np.abs(out))
out = out / peak * 0.89
sf.write("vo.wav", np.stack([out, out], 1), SR, subtype="PCM_24")
json.dump({"voice": VOICE, "pitch": PITCH, "lines": log}, open("vo_fit_log.json", "w"), indent=1)
print("vo.wav", len(out) / SR)
