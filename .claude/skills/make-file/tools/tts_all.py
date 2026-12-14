import re, json, soundfile as sf, numpy as np, sys, os
from kokoro_onnx import Kokoro
S = os.environ.get('VIDEO_WORK')
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED = float(sys.argv[1]) if len(sys.argv) > 1 else 1.04
REPL = [
 (r"Kuh-e Kolang Gaz La", "Kooh-eh Koh-lahng Gaz Lah"), (r"Kolang", "Koh-lahng"), (r"GBU-57s", "G B U fifty-sevens"), (r"GBU-57", "G B U fifty-seven"),
 (r"B-2s", "B twos"), (r"B-2", "B two"), (r"Fordow", "Fordo"), (r"Natanz", "Natahnz"), (r"Isfahan", "Isfahahn"), (r"Al Udeid", "Al Oo-dayd"),
 (r"Eisenkot", "Eye-zen-kot"), (r"Hormuz", "Hor-mooz"), (r"George H\. W\. Bush", "George H W Bush"), (r"\bUS\b", "U S"), (r"\bUN\b", "U N"),
 (r"Hanukkah", "Hahnukah"), (r"non-essential", "non essential"), (r"GPS", "G P S"), (r"Gadi", "Gah-dee"),
]
def norm(t):
    for a, b in REPL: t = re.sub(a, b, t)
    return t
lines = []; sec = None
for raw in open(f'{S}/notes/script.txt'):
    raw = raw.strip()
    if not raw: continue
    if raw.startswith('##'): sec = raw[2:].strip(); continue
    lines.append({'sec': sec, 'text': raw, 'tts': norm(raw)})
only = set(sys.argv[2:])
old = {}
if only and os.path.exists(f'{S}/build/lines.json'):
    old = {i: l for i, l in enumerate(json.load(open(f'{S}/build/lines.json')))}
for i, l in enumerate(lines):
    fn = f'{S}/build/vo/l{i:03d}.wav'; l['wav'] = fn
    if only and str(i) not in only:
        if i in old: l['dur'] = old[i].get('dur'); l['words'] = old[i].get('words')
        continue
    a, sr = k.create(l['tts'], voice=voice, speed=SPEED, lang='en-us')
    e = np.abs(a); nz = np.where(e > 0.01)[0]
    a = a[max(0, nz[0]-240):min(len(a), nz[-1]+1200)]
    sf.write(fn, a, sr); l['dur'] = len(a)/sr
    print(i, l['sec'], round(l['dur'], 2), l['tts'][:70], flush=True)
json.dump(lines, open(f'{S}/build/lines.json', 'w'), indent=1)
