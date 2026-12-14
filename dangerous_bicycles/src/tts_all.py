import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Sur-Ron", "Sir-Ron"), (r"Dura-Ace", "Dura Ace"), (r"Hollowtech", "Hollow-tech"), (r"Shimano", "Shimahno"), (r"Ultegra", "Ultegra"),
 (r"Karl Drais", "Karl Dryce"), (r"Drais", "Dryce"), (r"Mannheim", "Mann-hime"), (r"Sting-Ray Krate", "Sting Ray Crate"), (r"Lyft", "Lift"),
 (r"Sinclair C5", "Sinclair C Five"), (r"\bC5\b", "C Five"), (r"Washington DC", "Washington D C"), (r"Raleigh", "Rally"),
 (r"\be-bikes", "ee-bikes"), (r"\be-bike", "ee-bike"), (r"\be-motos", "ee-motos"), (r"\be-moto", "ee-moto"), (r"US Consumer", "U.S. Consumer"),
 (r"\bUS\b", "U.S."), (r"lithium-ion", "lithium ion"), (r"head-first", "head first"),
 (r"1\.65 billion", "one point six five billion"), (r"13\.2 million", "thirteen point two million"), (r"11\.5 million", "eleven point five million"),
 (r"2\.2 million", "two point two million"), (r"19 million", "nineteen million"),
 (r"900,000", "nine hundred thousand"), (r"98,000", "ninety-eight thousand"), (r"833,000", "eight hundred thirty-three thousand"),
 (r"760,000", "seven hundred sixty thousand"), (r"680,000", "six hundred eighty thousand"), (r"4,519", "four thousand, five hundred nineteen"),
 (r"3,000", "three thousand"), (r"\b405\b", "four hundred and five"), (r"\b399 pounds", "three hundred ninety-nine pounds"),
 (r"\b268\b", "two hundred sixty-eight"), (r"\b220\b", "two hundred twenty"), (r"\b104\b", "a hundred and four"),
 (r"1870s", "eighteen-seventies"), (r"2000s", "two-thousands"), (r"18-year-old", "eighteen-year-old"), (r"44-year-old", "forty-four-year-old"),
 (r"\b1817\b", "eighteen seventeen"), (r"\b1818\b", "eighteen eighteen"), (r"\b1819\b", "eighteen nineteen"), (r"\b1861\b", "eighteen sixty-one"),
 (r"\b1885\b", "eighteen eighty-five"), (r"\b1969\b", "nineteen sixty-nine"), (r"\b1972\b", "nineteen seventy-two"), (r"\b1973\b", "nineteen seventy-three"),
 (r"\b1975\b", "nineteen seventy-five"), (r"\b1985\b", "nineteen eighty-five"), (r"\b2000\b", "two thousand"), (r"\b2013\b", "twenty thirteen"),
 (r"\b2015\b", "twenty fifteen"), (r"\b2016\b", "twenty sixteen"), (r"\b2018\b", "twenty eighteen"), (r"\b2019\b", "twenty nineteen"),
 (r"\b2020\b", "twenty twenty"), (r"\b2021\b", "twenty twenty-one"), (r"\b2022\b", "twenty twenty-two"), (r"\b2023\b", "twenty twenty-three"),
 (r"\b2024\b", "twenty twenty-four"), (r"\b2025\b", "twenty twenty-five"), (r"\b2026\b", "twenty twenty-six"),
 (r"\b100 pounds", "a hundred pounds"), (r"\b98 miles", "ninety-eight miles"), (r"\b88 percent", "eighty-eight percent"),
 (r"\b45 miles", "forty-five miles"), (r"\b44\b", "forty-four"), (r"\b35\b", "thirty-five"), (r"\b31\b", "thirty-one"), (r"\b28\b", "twenty-eight"),
 (r"\b20\b", "twenty"), (r"\b18\b", "eighteen"), (r"\b15\b", "fifteen"), (r"\b14\b", "fourteen"), (r"\b13\b", "thirteen"), (r"\b12\b", "twelve"),
 (r"\b11\b", "eleven"), (r"\b10\b", "ten"), (r"\b6\b", "six"),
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
