# tts_try.py - synthesize test lines with candidate edge-tts voices (audio venv)
# run: .venv\Scripts\python.exe tts_try.py outdir
import sys, os, asyncio, subprocess
import edge_tts
from vo_lines import LINES

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
VOICES = ["hi-IN-MadhurNeural", "en-US-AndrewMultilingualNeural", "en-US-BrianMultilingualNeural"]
TEST = [0, 12, 15]


async def synth(text, voice, path, rate="+0%", pitch="+0Hz"):
    await edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(path)


for v in VOICES:
    for k in TEST:
        mp3 = os.path.join(out, f"{v}_{k + 1}.mp3")
        asyncio.run(synth(LINES[k][2], v, mp3))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "48000", mp3[:-4] + ".wav"], check=True)
        print("ok", v, k + 1)
