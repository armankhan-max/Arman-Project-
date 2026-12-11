import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Nestlé", "Nessley"), (r"O'Bryan", "Oh-Bryan"), (r"Ferrero", "Fer-rare-oh"), (r"Arlon", "Ar-lon"), (r"Haribo", "Hari-bo"),
 (r"konjac", "kon-yak"), (r"maltitol", "mall-tih-tol"), (r"Spiegelman", "Speegel-man"), (r"Pixy Stix", "Pixie Sticks"),
 (r"\bFDA\b", "F D A"), (r"\bTHC\b", "T H C"), (r"\bIQ\b", "I Q"), (r"e-liquid", "e liquid"), (r"Kinder", "Kinder"),
 (r"70s", "seventies"), (r"1950s", "nineteen-fifties"), (r"1900s", "nineteen-hundreds"), (r"1990s", "nineteen-nineties"), (r"1980s", "nineteen-eighties"),
 (r"3,054", "three thousand and fifty-four"), (r"2,500", "twenty-five hundred"), (r"60,000", "sixty thousand"), (r"8,000", "eight thousand"),
 (r"100,000", "a hundred thousand"), (r"1,300", "thirteen hundred"), (r"0\.1", "zero point one"), (r"21-inch", "twenty-one inch"),
 (r"\b1938\b", "nineteen thirty-eight"), (r"\b1974\b", "nineteen seventy-four"), (r"\b1975\b", "nineteen seventy-five"), (r"\b1977\b", "nineteen seventy-seven"),
 (r"\b1979\b", "nineteen seventy-nine"), (r"\b1984\b", "nineteen eighty-four"), (r"\b1985\b", "nineteen eighty-five"), (r"\b1987\b", "nineteen eighty-seven"),
 (r"\b1953\b", "nineteen fifty-three"), (r"\b1967\b", "nineteen sixty-seven"), (r"\b1970\b", "nineteen seventy"), (r"\b1991\b", "nineteen ninety-one"),
 (r"\b1997\b", "nineteen ninety-seven"), (r"\b1922\b", "nineteen twenty-two"), (r"\b2000\b", "two thousand"), (r"\b2001\b", "two thousand one"),
 (r"\b2004\b", "two thousand four"), (r"\b2007\b", "two thousand seven"), (r"\b2011\b", "twenty eleven"), (r"\b2012\b", "twenty twelve"),
 (r"\b2014\b", "twenty fourteen"), (r"\b2017\b", "twenty seventeen"), (r"\b2018\b", "twenty eighteen"), (r"\b2020\b", "twenty twenty"),
 (r"\b2021\b", "twenty twenty-one"), (r"\b2022\b", "twenty twenty-two"), (r"\b2023\b", "twenty twenty-three"),
 (r"\b164\b", "a hundred and sixty-four"), (r"\b150\b", "a hundred and fifty"), (r"\b207\b", "two hundred and seven"),
 (r"\b30\b", "thirty"), (r"\b25\b", "twenty-five"), (r"\b13\b", "thirteen"),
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
