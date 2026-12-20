#!/usr/bin/env python3
# Post-process TTS lines -> processed wavs, voice track and timeline.json
import sys, os, json, subprocess, numpy as np, glob, re
S = os.path.dirname(os.path.abspath(__file__))
SCRIPT = '/home/user/Arman-Project-/french_whatif/script_fr.txt'
RAW = f'{S}/tts/raw'; PROC = f'{S}/tts/proc'; BUILD = f'{S}/build'
os.makedirs(PROC, exist_ok=True); os.makedirs(BUILD, exist_ok=True)
SR = 48000
PITCH = {'T': 1.12, 'L': 1.30, 'S': 1.0, 'O': 0.97, 'P': 0.98, 'K': 1.08, 'I': 1.18}  # pitch ratio
TEMPO = {'N': 1.05}  # others 1.03
DEF_TEMPO = 1.03

lines, sections = [], {}
sec = None
for raw in open(SCRIPT, encoding='utf-8'):
    raw = raw.rstrip('\n')
    if raw.startswith('## '): sec = raw[3:].strip(); continue
    if not raw.strip() or raw.startswith('#'): continue
    plus = raw.startswith('+')
    sp, text = raw.lstrip('+').split('|', 1)
    if sec not in sections: sections[sec] = len(lines)
    lines.append({'i': len(lines), 'sp': sp, 'text': text, 'plus': plus, 'sec': sec})
sec_starts = set(sections.values())

def load(f):
    a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(a, dtype=np.int16).astype(np.float32) / 32768

def trim(x, thr=0.012, pad=0.04):
    w = int(SR * 0.01); n = len(x) // w
    if n == 0: return x
    rms = np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, axis=1))
    on = np.where(rms > thr)[0]
    if len(on) == 0: return x
    a = max(0, on[0] * w - int(pad * SR)); b = min(len(x), (on[-1] + 1) * w + int(pad * SR))
    return x[a:b]

def process(L):
    out = f"{PROC}/{L['i']:03d}.wav"
    src = f"{RAW}/{L['i']:03d}_{L['sp']}.wav"
    if not os.path.exists(src): return None
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src):
        return load(out)
    tempo = TEMPO.get(L['sp'], DEF_TEMPO); pitch = PITCH.get(L['sp'], 1.0)
    af = f"rubberband=tempo={tempo}:pitch={pitch}:formant=preserved,highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-18:TP=-2:LRA=7"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, '-ar', str(SR), '-ac', '1', out + '.tmp.wav'], check=True)
    x = trim(load(out + '.tmp.wav')); os.remove(out + '.tmp.wav')
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', out], input=pcm.tobytes(), check=True)
    return x

def env(x):
    w = SR // 25; n = max(1, len(x) // w)
    r = np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, axis=1)) if len(x) >= w else np.array([0.0])
    m = np.percentile(r, 95) + 1e-6
    return [round(float(min(1, v / m)), 3) for v in r]

audio = {}
for L in lines:
    x = process(L)
    if x is None:  # placeholder estimate
        words = len(L['text'].split()); dur = 0.35 + words / (3.9 if L['sp'] == 'N' else 3.3)
        x = np.zeros(int(dur * SR), dtype=np.float32); L['missing'] = True
    audio[L['i']] = x

# timeline
t = 0.35; prev = None; out = []
for L in lines:
    i = L['i']; x = audio[i]; d = len(x) / SR
    if L['plus'] and prev is not None:
        t0 = prev['t0'] + 0.04
    else:
        if prev is not None:
            gap = 0.2
            if i in sec_starts: gap = 0.6
            if prev['text'].strip().lower().startswith('pouf'): gap = 0.55
            if prev['sp'] != L['sp']: gap = max(gap, 0.26)
            if prev['text'].rstrip().endswith('?') and L['sp'] != 'N': gap = max(gap, 0.3)
            t0 = max(prev['t1'], prev.get('t1o', 0)) + gap
        else: t0 = t
    t1 = t0 + d
    E = {'i': i, 'sp': L['sp'], 'text': L['text'], 't0': round(t0, 3), 't1': round(t1, 3), 'env': env(x)}
    if L.get('missing'): E['missing'] = True
    if prev is not None and L['plus']: E['t1o'] = max(t1, prev['t1'])
    out.append(E); prev = E
# special pauses (dramatic) — applied by shifting following lines
def shift_after(idx, s):
    for E in out:
        if E['i'] >= idx: E['t0'] = round(E['t0'] + s, 3); E['t1'] = round(E['t1'] + s, 3)
for idx, s in [(9, 0.5), (32, 0.3), (98, 0.3), (119, 0.25), (127, 0.3), (143, 0.3), (153, 0.6), (157, 0.3), (162, 1.2), (165, 0.3), (169, 0.5), (175, 0.8), (182, 0.2), (185, 0.2), (191, 5.0), (214, 0.6), (215, 0.3), (220, 0.4)]:
    shift_after(idx, s)
dur = max(E['t1'] for E in out) + 4.0
json.dump({'dur': round(dur, 3), 'lines': out, 'sections': sections}, open(f'{BUILD}/timeline.json', 'w'), ensure_ascii=False)
# voice track
buf = np.zeros(int(dur * SR) + SR, dtype=np.float32)
for E in out:
    x = audio[E['i']]; a = int(E['t0'] * SR); buf[a:a + len(x)] += x
pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{BUILD}/voice.wav'], input=pcm.tobytes(), check=True)
miss = [E['i'] for E in out if E.get('missing')]
print('dur', round(dur, 1), 'lines', len(out), 'missing', len(miss), miss[:10])
