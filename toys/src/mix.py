"""Build the final audio: voiceover lines placed on the timeline + ducked Kevin MacLeod music bed."""
import sys, os, subprocess, json
import numpy as np
from scipy.ndimage import maximum_filter1d
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
sys.path.insert(0, f'{S}/tools/vr')
import timing as T

SR = 48000
N = int(round(T.TOTAL * SR))

def decode(path, ss=0.0, dur=None, ch=2):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', path]
    if dur: cmd += ['-t', str(dur)]
    cmd += ['-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-']
    a = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)
    return a.reshape(-1, ch).copy()

def rms(x):
    return float(np.sqrt(np.mean(np.square(x)) + 1e-12))

# ---------------------------------------------------------------- voice
voice = np.zeros(N, np.float32)
for i, st in enumerate(T.starts):
    a = decode(f'{S}/build/vo/l{i:03d}.wav', ch=1)[:, 0]
    s0 = int(round(st * SR)); s1 = min(N, s0 + len(a))
    voice[s0:s1] += a[:s1 - s0]
# gentle high-pass to clean rumble, done later in ffmpeg chain
v_rms = rms(voice[np.abs(voice) > 1e-4])

# voice activity gate (10 ms frames)
hop = SR // 100
fr = np.sqrt(np.add.reduceat(voice ** 2, np.arange(0, N, hop)) / hop)
act = (fr > 0.02 * fr.max()).astype(np.float32)
act = maximum_filter1d(act, size=70, origin=0)          # hold 0.7 s: short gaps stay ducked
# smooth: attack 60 ms, release 500 ms
env = np.zeros_like(act); g = 0.0
for k, a in enumerate(act):
    g = g + (a - g) * (0.17 if a > g else 0.02)
    env[k] = g
env = np.repeat(env, hop)[:N]
if len(env) < N: env = np.pad(env, (0, N - len(env)), mode='edge')

# ---------------------------------------------------------------- music
_IT = lambda i: T.line_start(i) - 0.35   # item-card line starts (phone chargers script)
SECTIONS = [  # (start, track, offset into track)
    (0.0, 'I Can Feel it Coming', 0.0),
    (_IT(5), 'Hard Boiled', 0.0),          # 1 lawn darts
    (_IT(28), 'Envision', 0.0),            # 2 atomic energy lab
    (_IT(49), 'Half Mystery', 0.0),        # 3 clackers
    (_IT(66), 'Twisting', 0.0),            # 4 snacktime doll
    (_IT(83), 'River of Io', 0.0),         # 5 sky dancers
    (_IT(103), 'Morgana Rides', 0.0),      # 6 magnetix
    (_IT(123), 'Rising Tide', 0.0),        # 7 easy-bake
    (_IT(139), 'Crypto', 0.0),             # 8 lead paint toys
    (_IT(157), 'Half Mystery', 95.0),      # 9 aqua dots
    (_IT(175), 'Hard Boiled', 100.0),      # 10 buckyballs
    (_IT(194), 'Envision', 30.0),          # 11 hoverboards
    (_IT(215), 'Stay the Course', 0.0),    # 12 water beads + outro
]
# shift each section a hair earlier so the new bed lands with the item-card hit
music = np.zeros((N, 2), np.float32)
FI, FO = 0.25, 1.2
for k, (st, name, off) in enumerate(SECTIONS):
    en = SECTIONS[k + 1][0] if k + 1 < len(SECTIONS) else T.TOTAL
    s0 = int(round(st * SR)); s1 = min(N, int(round((en + FO) * SR)))
    seg = decode(f'{S}/assets/music/{name}.mp3', off, (s1 - s0) / SR + 0.5)
    # skip leading near-silence of the track
    lead = 0
    pk = np.abs(seg).max(axis=1)
    nz = np.nonzero(pk > 0.02)[0]
    if len(nz): lead = int(nz[0])
    seg = seg[lead:]
    assert len(seg), f'empty music segment {name} @ {off}'
    while len(seg) < s1 - s0:          # loop if the track is short
        seg = np.concatenate([seg, seg])
    seg = seg[:s1 - s0]
    seg = seg / max(rms(seg), 1e-6)     # normalise loudness per track
    gain = np.ones(len(seg), np.float32)
    fi = int(FI * SR) if k else int(1.5 * SR)
    gain[:fi] = np.linspace(0, 1, fi)
    if k + 1 < len(SECTIONS):
        fo = int(FO * SR); gain[-fo:] *= np.linspace(1, 0, fo)
    else:
        fo = int(3.5 * SR); gain[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    music[s0:s1] += seg * gain[:, None]

# duck: music 19 dB under voice while talking, 10 dB under in the gaps
db_talk, db_gap = -19.0, -10.0
mg = v_rms * 10 ** ((db_gap + (db_talk - db_gap) * env) / 20)
mix = music * mg[:, None] + voice[:, None]
peak = np.abs(mix).max()
if peak > 0.98: mix *= 0.98 / peak
import soundfile as sf
os.makedirs(f'{S}/build/audio', exist_ok=True)
sf.write(f'{S}/build/audio/mix_raw.wav', mix, SR, subtype='FLOAT')
sf.write(f'{S}/build/audio/voice.wav', voice, SR, subtype='FLOAT')
print('raw mix written', N / SR, 's; voice rms', v_rms)

# loudness normalise to -14 LUFS (two-pass loudnorm)
raw = f'{S}/build/audio/mix_raw.wav'
pre = 'highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2'
r = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', pre + ',loudnorm=I=-14:TP=-1.0:LRA=9:print_format=json', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
js = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
ln = (f"loudnorm=I=-14:TP=-1.0:LRA=9:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
      f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', pre + ',' + ln, '-ar', '48000', '-c:a', 'pcm_s16le',
                f'{S}/build/audio/mix.wav'], check=True)
print('final mix ->', f'{S}/build/audio/mix.wav', js['input_i'])
