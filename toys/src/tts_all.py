import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"\bCPSC's\b", "C P S C's"), (r"\bCPSC\b", "C P S C"), (r"\bGHB\b", "G H B"), (r"\bUL 2272", "U L twenty-two seventy-two"),
 (r"U-238", "U two thirty-eight"), (r"A\.C\. Gilbert", "A C Gilbert"), (r"1,5-pentanediol", "one five pentane-dye-ol"),
 (r"1,4-butanediol", "one four byoo-tane-dye-ol"), (r"Jarts", "Jahrts"), (r"Galoob", "Guh-loob"), (r"Bindeez", "Bin-deez"),
 (r"Zhang Shuhong", "Jahng Shoo-hong"), (r"Zucker", "Zucker"), (r"DeVoe", "Dee-voe"), (r"Michele", "Michelle"),
 (r"spinthariscope", "spin-thair-ih-scope"), (r"Lee Der", "Lee Durr"), (r"Ashanti", "Ah-shahn-tee"),
 (r"April 5th, 1987", "April fifth, nineteen eighty-seven"), (r"August 1st", "August first"), (r"August 14th", "August fourteenth"),
 (r"November 7th, 2007", "November seventh, two thousand seven"), (r"March 10th, 2017", "March tenth, twenty seventeen"),
 (r"49 dollars and 50 cents", "forty-nine dollars and fifty cents"), (r"10,000 dollar", "ten thousand dollar"),
 (r"400,000 dollar", "four hundred thousand dollar"), (r"40 dollar", "forty dollar"), (r"17 and 30 dollars", "seventeen and thirty dollars"),
 (r"1\.3 million", "one point three million"), (r"2\.3 million", "two point three million"), (r"2\.4 million", "two point four million"),
 (r"3\.8 million", "three point eight million"), (r"4\.2 million", "four point two million"), (r"8\.9 million", "eight point nine million"),
 (r"985,000", "nine hundred eighty-five thousand"), (r"967,000", "nine hundred sixty-seven thousand"), (r"700,000", "seven hundred thousand"),
 (r"500,000", "five hundred thousand"), (r"7,800", "seven thousand eight hundred"), (r"6,100", "six thousand one hundred"),
 (r"5,000", "five thousand"), (r"2,900", "twenty-nine hundred"), (r"81 percent", "eighty-one percent"),
 (r"\b1960s\b", "nineteen sixties"), (r"\b1990s\b", "nineties"),
 (r"\b19(\d\d)\b", lambda m: "nineteen "+_Y(int(m.group(1)))), (r"\b200(\d)\b", lambda m: "two thousand "+W(int(m.group(1)))),
 (r"\b20(1\d|2\d)\b", lambda m: "twenty "+W(int(m.group(1)))),
 (r"\b(\d{1,3})\b", lambda m: W(int(m.group(1)))),
]
_O="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_T="_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
def W(n):
    if n<20: return _O[n]
    if n<100: return _T[n//10]+('' if n%10==0 else '-'+_O[n%10])
    return _O[n//100]+' hundred'+('' if n%100==0 else ' '+W(n%100))
def _Y(n): return 'oh '+_O[n] if 0<n<10 else ('hundred' if n==0 else W(n))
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
