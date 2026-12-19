import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Take-Two's", "Take Two's"), (r"Take-Two", "Take Two"), (r"\bGTA\b", "Gee Tee Ay"), (r"\bDMA\b", "D M A"), (r"\bCJ\b", "C J"), (r"\bDS\b", "D S"), (r"\bPC\b", "P C"),
 (r"Vercetti", "Ver-chetti"), (r"Robina", "Roh-bee-na"), (r"Gravano", "Gra-vah-no"), (r"Lohan", "Lo-han"), (r"Mealer", "Meeler"), (r"Houser", "Howser"), (r"Bellic", "Bellick"),
 (r"Fayette", "Fay-et"), (r"Clifford", "Clifford"), (r"vid game", "vid game"),
 (r"1980s", "nineteen-eighties"), (r"24\.5 million", "twenty-four point five million"), (r"40,000", "forty thousand"),
 (r"800 million", "eight hundred million"), (r"600 million", "six hundred million"), (r"20 million", "twenty million"), (r"35 dollars", "thirty-five dollars"),
 (r"July 20th", "July twentieth"), (r"October 22nd", "October twenty-second"), (r"June 7th", "June seventh"), (r"December 3rd", "December third"), (r"September 11th", "September eleventh"),
 (r"\b2013\b", "twenty thirteen"), (r"\b2014\b", "twenty fourteen"), (r"\b2016\b", "twenty sixteen"), (r"\b2018\b", "twenty eighteen"), (r"\b2021\b", "twenty twenty-one"),
 (r"\b2001\b", "two thousand one"), (r"\b2002\b", "two thousand two"), (r"\b2003\b", "two thousand three"), (r"\b2004\b", "two thousand four"),
 (r"\b2005\b", "two thousand five"), (r"\b2008\b", "two thousand eight"), (r"\b2009\b", "two thousand nine"), (r"\b1997\b", "nineteen ninety-seven"),
 (r"60 Minutes", "Sixty Minutes"),
]
def norm(t):
    for a,b in REPL: t=re.sub(a,b,t)
    return t
lines=[]; sec=None
for raw in open(f'{S}/notes/script.txt'):
    raw=raw.strip()
    if not raw: continue
    if raw.startswith('##'): sec=raw[2:].strip(); continue
    lines.append({'sec':sec,'text':raw,'tts':norm(raw)})
only=set(sys.argv[2:])
for i,l in enumerate(lines):
    fn=f'{S}/build/vo/l{i:03d}.wav'; l['wav']=fn
    if only and str(i) not in only: continue
    a,sr=k.create(l['tts'],voice=voice,speed=SPEED,lang='en-us')
    # trim leading/trailing silence
    e=np.abs(a); thr=0.01; nz=np.where(e>thr)[0]
    a=a[max(0,nz[0]-240):min(len(a),nz[-1]+1200)]
    sf.write(fn,a,sr); l['dur']=len(a)/sr
    print(i,l['sec'],round(l['dur'],2),l['tts'][:70],flush=True)
json.dump(lines,open(f'{S}/build/lines.json','w'),indent=1)
