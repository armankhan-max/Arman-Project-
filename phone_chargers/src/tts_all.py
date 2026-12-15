import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Ma Ailun", "Mah Eye-loon"), (r"Xinjiang", "Shin-jyahng"), (r"240 volts", "two hundred forty volts"), (r"5 volts", "five volts"),
 (r"AC-3E, AC-3U and AC-4U", "A C three E, A C three U, and A C four U"), (r"\bBYD\b", "B Y D"), (r"\biOS\b", "eye O S"),
 (r"\bCPSC\b", "C P S C"), (r"\bFBI's\b", "F B I's"), (r"\bFBI\b", "F B I"), (r"\bFCC\b", "F C C"), (r"U\.K\.'s", "U K's"),
 (r"A1300", "A thirteen hundred"), (r"iPhone 3GS", "iPhone three G S"), (r"iPhone 4S", "iPhone four S"), (r"iPhone 4\b", "iPhone four"),
 (r"USB-C", "U S B C"), (r"\bUSB\b", "U S B"), (r"Surjtech", "Surge-tech"), (r"Leung", "Lyoong"), (r"AmazonBasics", "Amazon Basics"),
 (r"O\.MG", "O M G"), (r"\bMG\b", "M G"), (r"DEF CON", "Def Con"), (r"Hak5", "Hack Five"), (r"ÅSKSTORM", "Osk-storm"),
 (r"PowerCore 10000", "PowerCore ten thousand"), (r"Note 7", "Note seven"), (r"Flight 391", "Flight three ninety-one"), (r"\b3C\b", "three C"),
 (r"Busan", "Boo-sahn"), (r"Wi-Fi", "why-fye"), (r"\bUL\b", "U L"),
 (r"January 28th, 2025", "January twenty-eighth, twenty twenty-five"), (r"April 6th, 2023", "April sixth, twenty twenty-three"),
 (r"September 2nd", "September second"), (r"October 5th", "October fifth"), (r"October 14th", "October fourteenth"),
 (r"4\.95 dollars", "four ninety-five"), (r"2\.5 million", "two point five million"), (r"1\.16 million", "one point one six million"),
 (r"814,000", "eight hundred fourteen thousand"), (r"260,000", "two hundred sixty thousand"), (r"200,000", "two hundred thousand"),
 (r"481,000", "four hundred eighty-one thousand"), (r"22,600", "twenty-two thousand six hundred"), (r"60,000", "sixty thousand"),
 (r"30,000", "thirty thousand"), (r"10,000", "ten thousand"), (r"1,500", "fifteen hundred"),
 (r"\b2003\b", "two thousand three"), (r"\b2009\b", "two thousand nine"), (r"\b2013\b", "twenty thirteen"), (r"\b2014\b", "twenty fourteen"),
 (r"\b2015\b", "twenty fifteen"), (r"\b2016\b", "twenty sixteen"), (r"\b2017\b", "twenty seventeen"), (r"\b2018\b", "twenty eighteen"),
 (r"\b2019\b", "twenty nineteen"), (r"\b2020\b", "twenty twenty"), (r"\b2022\b", "twenty twenty-two"), (r"\b2023\b", "twenty twenty-three"),
 (r"\b2024\b", "twenty twenty-four"), (r"\b2025\b", "twenty twenty-five"),
 (r"23-year-old", "twenty-three-year-old"), (r"28-year-old", "twenty-eight-year-old"), (r"30-year-old", "thirty-year-old"), (r"40-watt", "forty-watt"),
 (r"\b397\b", "three hundred ninety-seven"), (r"\b400\b", "four hundred"), (r"\b700\b", "seven hundred"), (r"\b176\b", "a hundred seventy-six"),
 (r"\b170\b", "a hundred and seventy"), (r"\b99\b", "ninety-nine"), (r"\b97\b", "ninety-seven"), (r"\b90\b", "ninety"), (r"\b70\b", "seventy"),
 (r"\b60\b", "sixty"), (r"\b53\b", "fifty-three"), (r"\b37\b", "thirty-seven"), (r"\b33\b", "thirty-three"), (r"\b27\b", "twenty-seven"),
 (r"\b20\b", "twenty"), (r"\b19\b", "nineteen"), (r"\b17\b", "seventeen"), (r"\b14\b", "fourteen"), (r"\b12\b", "twelve"), (r"\b10\b", "ten"),
 (r"\b30\b", "thirty"), (r"\b8\b", "eight"), (r"\b6\b", "six"), (r"\b5\b", "five"), (r"\b4\b", "four"),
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
