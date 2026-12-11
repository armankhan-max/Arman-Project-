import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("af_heart") + 0.5*k.get_voice_style("af_bella")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Note 7", "Note Seven"), (r"BL-5C", "B L five C"), (r"Pixel 6a", "Pixel six A"), (r"Pixel 4a", "Pixel four A"), (r"PowerCore 10000", "PowerCore ten thousand"),
 (r"Kyocera", "Kyo-sera"), (r"Romoss", "Roh-moss"), (r"Ma Ailun", "Mah Eye-loon"), (r"Busan", "Boo-sahn"), (r"Xiaomi", "Shao-mee"), (r"Matsushita", "Mahtsoo-shta"),
 (r"Anker", "Anker"), (r"\bUPS\b", "U P S"), (r"\bUN's", "U N's"), (r"\bUAE's", "U A E's"), (r"\bFBI\b", "F B I"), (r"\bFAA\b", "F A A"), (r"U\.S\.", "U.S."), (r"D\.C\.", "D C"),
 (r"Boeing 747", "Boeing seven forty-seven"), (r"A321", "A three twenty-one"), (r"Flight 391", "Flight three ninety-one"), (r"Flight 6", "Flight six"),
 (r"3,500 milliamp-hour", "thirty-five hundred milliamp-hour"), (r"8 millimeters", "eight millimeters"), (r"2\.5 million", "two and a half million"), (r"5\.3 billion", "five point three billion"), (r"1\.1 million", "one point one million"),
 (r"81,000", "eighty-one thousand"), (r"710,000", "seven hundred ten thousand"), (r"490,000", "four hundred ninety thousand"), (r"60,000", "sixty thousand"),
 (r"23-year-old", "twenty-three-year-old"), (r"2000s", "two-thousands"),
 (r"September 2nd", "September second"), (r"October 5th", "October fifth"), (r"September 3rd, 2010", "September third, twenty ten"), (r"January 28th, 2025", "January twenty-eighth, twenty twenty-five"),
 (r"March 20th, 2025", "March twentieth, twenty twenty-five"), (r"June 28th", "June twenty-eighth"),
 (r"\b2016\b", "twenty sixteen"), (r"\b2017\b", "twenty seventeen"), (r"\b2025\b", "twenty twenty-five"), (r"\b2022\b", "twenty twenty-two"), (r"\b2013\b", "twenty thirteen"),
 (r"\b2010\b", "twenty ten"), (r"\b2007\b", "two thousand seven"), (r"\b2006\b", "two thousand six"), (r"\b2005\b", "two thousand five"), (r"\b2004\b", "two thousand four"),
 (r"\b500 million", "five hundred million"), (r"\b113 million", "a hundred and thirteen million"), (r"\b176\b", "a hundred seventy-six"), (r"\b150\b", "a hundred and fifty"), (r"\b100\b", "a hundred"),
 (r"\b400\b", "four hundred"), (r"\b46\b", "forty-six"), (r"\b92\b", "ninety-two"), (r"\b55\b", "fifty-five"), (r"\b90\b", "ninety"), (r"\b79\b", "seventy-nine"), (r"\b29\b", "twenty-nine"),
 (r"\b28\b", "twenty-eight"), (r"\b27\b", "twenty-seven"), (r"\b26\b", "twenty-six"), (r"\b33\b", "thirty-three"), (r"\b30\b", "thirty"), (r"\b40\b", "forty"), (r"\b19\b", "nineteen"),
 (r"\b1 million", "one million"),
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
