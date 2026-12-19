"""Generate every line with edge-tts (word boundaries), then build voice.wav + lines.json timeline."""
import asyncio, json, os, subprocess, sys
import certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import edge_tts
import numpy as np
import soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import LINES, VOICES

WORK = os.environ.get("VIDEO_WORK", "/tmp/claude-0/s/431173109263/scratchpad/work")
OUT = os.path.join(WORK, "build", "vo")
os.makedirs(OUT, exist_ok=True)
SR = 48000


async def gen(i, sp, text, sem):
    mp3 = os.path.join(OUT, f"{i:03d}.mp3")
    js = os.path.join(OUT, f"{i:03d}.json")
    if os.path.exists(js) and os.path.getsize(mp3) > 1000:
        return
    v, rate, pitch = VOICES[sp]
    async with sem:
        for attempt in range(4):
            try:
                c = edge_tts.Communicate(text, v, rate=rate, pitch=pitch, boundary="WordBoundary")
                wb = []
                with open(mp3, "wb") as f:
                    async for ch in c.stream():
                        if ch["type"] == "audio":
                            f.write(ch["data"])
                        elif ch["type"] == "WordBoundary":
                            wb.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
                json.dump(wb, open(js, "w"), ensure_ascii=False)
                return
            except Exception as e:
                print("retry", i, e, flush=True)
                await asyncio.sleep(2 + attempt * 2)


async def main():
    sem = asyncio.Semaphore(4)
    await asyncio.gather(*[gen(i, sp, tx, sem) for i, (sc, sp, tx, p) in enumerate(LINES)])


def load(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype=np.float32)


def trim(x, thr=0.006):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x, 0.0
    a = max(0, idx[0] - int(0.03 * SR))
    b = min(len(x), idx[-1] + int(0.08 * SR))
    return x[a:b], a / SR


def timeline():
    t = 0.35
    pieces, meta = [], []
    prev_scene = None
    for i, (sc, sp, tx, pause) in enumerate(LINES):
        if prev_scene is not None and sc != prev_scene:
            t += 0.35
        prev_scene = sc
        x = load(os.path.join(OUT, f"{i:03d}.mp3"))
        x, off = trim(x)
        wb = json.load(open(os.path.join(OUT, f"{i:03d}.json")))
        dur = len(x) / SR
        words = [[round(t + w[0] - off, 3), round(t + w[0] - off + w[1], 3), w[2]] for w in wb]
        # lip-sync envelope at 30 fps
        hop = SR // 30
        env = [float(np.sqrt(np.mean(x[k:k + hop] ** 2))) for k in range(0, len(x), hop)]
        mx = max(env) if env else 1
        env = [round(min(1.0, e / (0.55 * mx)), 3) for e in env]
        meta.append({"i": i, "scene": sc, "sp": sp, "text": tx, "s": round(t, 3), "e": round(t + dur, 3),
                     "words": words, "env": env})
        pieces.append((t, x))
        t += dur + pause
    total = t + 1.0
    buf = np.zeros(int(total * SR), dtype=np.float32)
    for st, x in pieces:
        a = int(st * SR)
        buf[a:a + len(x)] += x
    sf.write(os.path.join(WORK, "build", "voice.wav"), buf, SR)
    json.dump({"dur": total, "lines": meta}, open(os.path.join(WORK, "build", "lines.json"), "w"), ensure_ascii=False)
    print("total", round(total, 1), "s")


if __name__ == "__main__":
    asyncio.run(main())
    timeline()
