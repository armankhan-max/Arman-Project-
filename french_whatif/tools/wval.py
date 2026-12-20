import sys, glob, json, subprocess, numpy as np, re, difflib, unicodedata
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
lines = [l.rstrip('\n') for l in open(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith('.txt') else '/home/user/Arman-Project-/french_whatif/script_fr.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9 ]', ' ', s).split()
res = {}
idx = [int(a) for a in sys.argv[1:] if not a.endswith('.txt')] or range(len(lines))
for i in idx:
    sp, text = lines[i].lstrip('+').split('|', 1)
    f = f'tts/raw/{i:03d}_{sp}.wav'
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(a, dtype=np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(x, language='fr', beam_size=1)
    hyp = ' '.join(s.text for s in segs)
    r = difflib.SequenceMatcher(None, norm(text), norm(hyp)).ratio()
    res[i] = [round(r, 2), round(len(x) / 16000, 2), hyp]
    print(i, round(r, 2), round(len(x)/16000, 1), '|', hyp[:90], flush=True)
json.dump(res, open('tts/wval.json', 'w'), ensure_ascii=False)
