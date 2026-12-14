"""Build the final audio: voiceover lines placed on the timeline + ducked original score."""
import sys, os, subprocess, json
import numpy as np
from scipy.ndimage import maximum_filter1d
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
sys.path.insert(0, f'{S}/tools/sf')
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

# ---------------------------------------------------------------- music (original score from sf/music.py)
import soundfile as sf
sc, sr_ = sf.read(f'{S}/build/audio/score.wav', dtype='float32')
assert sr_ == SR
music = np.zeros((N, 2), np.float32)
n = min(N, len(sc)); music[:n] = sc[:n]
music /= max(rms(music), 1e-6)

# duck: music 19 dB under voice while talking, 10 dB under in the gaps
db_talk, db_gap = -20.0, -9.5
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
