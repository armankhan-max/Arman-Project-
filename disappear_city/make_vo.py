"""Build the multi-character voice-over for one language.

python3 make_vo.py de|es OUTDIR
Writes: <title>_<lang>_FULL.wav/.mp3, stems/<CHAR>.wav (same length, for lip-sync per character),
timings_<lang>.json (lines + word timings), <lang>.srt, script_<lang>.txt (cast + dialogue).
"""
import asyncio
import json
import os
import re
import subprocess
import sys

import certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import edge_tts  # noqa: E402
import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402
from scipy import signal  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib  # noqa: E402
_mod = importlib.import_module(sys.argv[3] if len(sys.argv) > 3 else "script")
CAST, L, TITLE = _mod.CAST, _mod.L, _mod.TITLE

SR = 48000
STYLE = {  # rate delta %, pitch delta Hz, volume %, gain dB after normalising
    "n": (0, 0, 0, 0.0),
    "shout": (10, 14, 30, 3.5),
    "sarc": (-8, 4, 0, 0.0),
    "whisper": (-6, -6, -20, -6.0),
    "scared": (10, 10, 0, 0.0),
    "sad": (-10, -6, 0, -1.5),
    "cold": (-6, -6, 0, 0.0),
    "radio": (0, 0, 0, -1.0),
    "tree": (0, -4, 0, 0.0),
    "kid": (4, 0, 0, 0.0),
    "happy": (6, 8, 0, 1.0),
}


def pct(s):
    return int(re.sub(r"[^-\d]", "", s))


def params(sp, style, lang):
    v = CAST[sp][3 if lang == "de" else 4]
    dr, dp, vol, _ = STYLE[style]
    r = pct(v[1]) + dr
    p = pct(v[2]) + dp
    return v[0], f"{r:+d}%", f"{p:+d}Hz", f"{vol:+d}%"


async def gen(i, sp, style, text, lang, out, sem):
    mp3 = os.path.join(out, f"{i:03d}.mp3")
    js = os.path.join(out, f"{i:03d}.json")
    if os.path.exists(js) and os.path.exists(mp3) and os.path.getsize(mp3) > 1000:
        return
    voice, rate, pitch, vol = params(sp, style, lang)
    async with sem:
        for attempt in range(5):
            try:
                c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, volume=vol, boundary="WordBoundary")
                wb = []
                with open(mp3, "wb") as f:
                    async for ch in c.stream():
                        if ch["type"] == "audio":
                            f.write(ch["data"])
                        elif ch["type"] == "WordBoundary":
                            wb.append([ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]])
                json.dump(wb, open(js, "w"), ensure_ascii=False)
                return
            except Exception as e:  # network hiccups
                print("retry", i, e, flush=True)
                await asyncio.sleep(2 + 2 * attempt)


def load(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def bpf(x, lo, hi):
    b, a = signal.butter(2, [lo / (SR / 2), hi / (SR / 2)], "band")
    return signal.lfilter(b, a, x)


def hpf(x, fc):
    b, a = signal.butter(2, fc / (SR / 2), "high")
    return signal.lfilter(b, a, x)


def env_follow(x, ms=15):
    n = int(SR * ms / 1000)
    return np.sqrt(np.convolve(x ** 2, np.ones(n) / n, mode="same"))


def fx(x, style):
    rng = np.random.default_rng(len(x))
    if style == "shout":
        x = x / (np.max(np.abs(x)) + 1e-9)
        x = np.tanh(x * 2.2) / np.tanh(2.2)
        x = x + 0.35 * hpf(x, 2200)          # presence / edge
    elif style == "whisper":
        x = hpf(x, 320) * 0.8
        e = env_follow(x)
        breath = bpf(rng.standard_normal(len(x)), 1800, 7000) * e * 0.9
        x = x + breath
    elif style == "scared":
        t = np.arange(len(x)) / SR
        x = x * (1 - 0.14 * (0.5 + 0.5 * np.sin(2 * np.pi * 7.5 * t)))
    elif style == "tree":
        # big hollow wood resonance: low-passed multi-tap echo
        b, a = signal.butter(2, 3200 / (SR / 2), "low")
        dry = signal.lfilter(b, a, x)
        out = np.zeros(len(x) + int(0.9 * SR))
        for d, g in ((0.0, 1.0), (0.031, 0.45), (0.067, 0.35), (0.113, 0.28), (0.19, 0.2), (0.29, 0.14),
                     (0.41, 0.09), (0.57, 0.06)):
            j = int(d * SR)
            out[j:j + len(dry)] += dry * g
        x = out
    elif style == "radio":
        x = bpf(x, 320, 3400)
        x = x / (np.max(np.abs(x)) + 1e-9)
        x = np.tanh(x * 1.8) / np.tanh(1.8)
        x = x + bpf(rng.standard_normal(len(x)), 1000, 6000) * 0.012
    return x


def trim(x, thr=0.006):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x, 0.0
    a = max(0, idx[0] - int(0.03 * SR))
    b = min(len(x), idx[-1] + int(0.1 * SR))
    return x[a:b], a / SR


def squeeze(x, wb, max_gap=0.28, thr=0.006):
    hop = int(0.01 * SR)
    n = len(x) // hop
    loud = np.array([np.max(np.abs(x[k * hop:(k + 1) * hop])) > thr for k in range(n)])
    cuts = []
    k = 0
    while k < n:
        if not loud[k]:
            j = k
            while j < n and not loud[j]:
                j += 1
            gap, keep = (j - k) * hop, int(max_gap * SR)
            if gap > keep and k > 0 and j < n:
                cuts.append((k * hop + keep // 2, gap - keep))
            k = j
        else:
            k += 1
    if not cuts:
        return x, wb
    out, pos = [], 0
    for a, r in cuts:
        out.append(x[pos:a])
        pos = a + r
    out.append(x[pos:])

    def mp(ts):
        s = ts * SR
        rem = 0
        for a, r in cuts:
            rem += r if s >= a + r else max(0, s - a)
        return (s - rem) / SR
    return np.concatenate(out), [[mp(w[0]), max(0.02, mp(w[0] + w[1]) - mp(w[0])), w[2]] for w in wb]


def ts(x):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms % 3600000 // 60000:02d}:{ms % 60000 // 1000:02d},{ms % 1000:03d}"


def main():
    lang, outdir = sys.argv[1], sys.argv[2]
    work = os.path.join(outdir, "_lines")
    os.makedirs(work, exist_ok=True)
    os.makedirs(os.path.join(outdir, "stems"), exist_ok=True)
    col = 2 if lang == "de" else 3

    async def run():
        sem = asyncio.Semaphore(4)
        await asyncio.gather(*[gen(i, ln[0], ln[1], ln[col], lang, work, sem) for i, ln in enumerate(L)])
    asyncio.run(run())

    t = 0.4
    pieces, meta = [], []
    for i, ln in enumerate(L):
        sp, style, text, pause = ln[0], ln[1], ln[col], ln[4]
        x = load(os.path.join(work, f"{i:03d}.mp3"))
        x, off = trim(x)
        wb = [[w[0] - off, w[1], w[2]] for w in json.load(open(os.path.join(work, f"{i:03d}.json")))]
        x, wb = squeeze(x, wb, 0.4 if style in ("cold", "sad", "whisper") else 0.28)
        x = fx(x, style)
        rms = np.sqrt(np.mean(x ** 2)) + 1e-9
        x = x * (0.09 / rms) * 10 ** (STYLE[style][3] / 20)
        dur = len(x) / SR
        hop = SR // 30
        env = [float(np.sqrt(np.mean(x[k:k + hop] ** 2))) for k in range(0, len(x), hop)]
        mx = max(env) or 1.0
        meta.append({"i": i, "speaker": sp, "name": CAST[sp][0], "gender": CAST[sp][1], "style": style,
                     "text": text, "start": round(t, 3), "end": round(t + dur, 3),
                     "words": [[round(t + w[0], 3), round(t + w[0] + w[1], 3), w[2]] for w in wb],
                     "mouth_30fps": [round(min(1.0, e / (0.55 * mx)), 3) for e in env]})
        pieces.append((sp, t, x))
        t += dur + pause * 0.6
    total = t + 0.8
    n = int(total * SR)
    full = np.zeros(n)
    stems = {sp: np.zeros(n) for sp in CAST}
    for sp, st, x in pieces:
        a = int(st * SR)
        full[a:a + len(x)] += x
        stems[sp][a:a + len(x)] += x
    pk = np.max(np.abs(full))
    g = 0.89 / pk
    base = TITLE[lang].replace(",", "").replace(" ", "_")
    sf.write(os.path.join(outdir, f"{base}_FULL.wav"), (full * g).astype(np.float32), SR, subtype="PCM_16")
    for sp, x in stems.items():
        nm = CAST[sp][0].split(" / ")[0 if lang == "de" else -1].replace(" ", "_")
        sf.write(os.path.join(outdir, "stems", f"{sp}_{nm}_{CAST[sp][1].split()[0]}.wav"), (x * g).astype(np.float32), SR,
                 subtype="PCM_16")
    # loudness-normalised mp3 for listening/uploading
    wav = os.path.join(outdir, f"{base}_FULL.wav")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
    af = ("loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:"
          "measured_thresh={input_thresh}:offset={target_offset}:linear=true").format(**j)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", af, "-ar", "48000", "-b:a", "192k",
                    os.path.join(outdir, f"{base}_FULL.mp3")], check=True)
    json.dump({"title": TITLE[lang], "duration": round(total, 3), "lines": meta},
              open(os.path.join(outdir, f"timings_{lang}.json"), "w"), ensure_ascii=False, indent=1)
    # subtitles
    srt = []
    for k, m in enumerate(meta):
        lab = CAST[m["speaker"]][0].split(" / ")[0 if lang == "de" else -1]
        srt.append(f"{k + 1}\n{ts(m['start'])} --> {ts(m['end'] + 0.15)}\n"
                   + (f"[{lab}] " if m["speaker"] != "N" else "") + m["text"] + "\n")
    open(os.path.join(outdir, f"{lang}.srt"), "w").write("\n".join(srt))
    # script with cast sheet
    G = {"female": "WEIBLICH / FEMALE" if lang == "de" else "FEMENINA / FEMALE",
         "male": "MÄNNLICH / MALE" if lang == "de" else "MASCULINA / MALE"}
    txt = [TITLE[lang], "=" * len(TITLE[lang]), "", "CAST:"]
    for sp, c in CAST.items():
        v = c[3 if lang == "de" else 4]
        txt.append(f"  {sp:7s} {c[0].split(' / ')[0 if lang == 'de' else -1]:28s} {G[c[1].split()[0]] + (' ' + c[1].split(' ', 1)[1] if ' ' in c[1] else ''):30s} {c[2]}  [{v[0]}]")
    txt += ["", "DIALOG:"]
    for m in meta:
        lab = CAST[m["speaker"]][0].split(" / ")[0 if lang == "de" else -1]
        txt.append(f"[{ts(m['start'])[:8]}] {lab} ({m['style']}): {m['text']}")
    open(os.path.join(outdir, f"script_{lang}.txt"), "w").write("\n".join(txt) + "\n")
    print(lang, "duration", round(total, 1), "s")


if __name__ == "__main__":
    main()
