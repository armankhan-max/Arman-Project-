import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Rock 'n Play", "Rock and Play"), (r"Mrs\.", "Missus"), (r"J&J", "J and J"), (r"Johnson & Johnson", "Johnson and Johnson"),
 (r"Nestlé", "Nessley"), (r"HappyBABY", "Happy Baby"), (r"Beech-Nut", "Beech Nut"), (r"St\. Louis", "Saint Louis"),
 (r"U\.S\.", "U.S."), (r"X's", "exes"), (r"Sanlu", "Sahn-loo"), (r"Spokane", "Spoh-kan"), (r"Reuters", "Royters"),
 (r"4\.7 million", "four point seven million"), (r"4\.69 billion", "four point six nine billion"), (r"2\.1 billion", "two point one billion"),
 (r"15\.99", "fifteen ninety-nine"), (r"99-cent", "ninety-nine cent"), (r"200 million", "two hundred million"),
 (r"1840s", "eighteen-forties"), (r"1800s", "eighteen-hundreds"), (r"1900s", "nineteen-hundreds"), (r"1930s", "nineteen-thirties"),
 (r"1990s", "nineteen-nineties"), (r"1960s and 70s", "nineteen-sixties and seventies"), (r"1400s", "fourteen-hundreds"), (r"2000s", "two-thousands"),
 (r"July 4th, 1977", "July fourth, nineteen seventy-seven"),
 (r"\b2009\b", "two thousand nine"), (r"\b2019\b", "twenty nineteen"), (r"\b2021\b", "twenty twenty-one"), (r"\b2022\b", "twenty twenty-two"),
 (r"\b2023\b", "twenty twenty-three"), (r"\b2018\b", "twenty eighteen"), (r"\b2020\b", "twenty twenty"), (r"\b2025\b", "twenty twenty-five"),
 (r"\b2014\b", "twenty fourteen"), (r"\b2004\b", "two thousand four"), (r"\b2007\b", "two thousand seven"), (r"\b2008\b", "two thousand eight"),
 (r"\b2001\b", "two thousand one"), (r"\b2010\b", "twenty ten"),
 (r"\b1885\b", "eighteen eighty-five"), (r"\b1906\b", "nineteen oh six"), (r"\b1911\b", "nineteen eleven"), (r"\b1930\b", "nineteen thirty"),
 (r"\b1922\b", "nineteen twenty-two"), (r"\b1908\b", "nineteen oh eight"), (r"\b1894\b", "eighteen ninety-four"), (r"\b1971\b", "nineteen seventy-one"),
 (r"\b1990\b", "nineteen ninety"), (r"\b1974\b", "nineteen seventy-four"), (r"\b1981\b", "nineteen eighty-one"),
 (r"230,000", "two hundred thirty thousand"), (r"300,000", "three hundred thousand"), (r"54,000", "fifty-four thousand"), (r"100,000", "one hundred thousand"),
 (r"\b913\b", "nine hundred thirteen"), (r"\b887\b", "eight hundred eighty-seven"), (r"\b641\b", "six hundred forty-one"), (r"\b129\b", "one hundred twenty-nine"),
 (r"118 to 1", "one hundred eighteen to one"), (r"\b300 Swiss", "three hundred Swiss"), (r"6 to 25", "six to twenty-five"), (r"6 to 8", "six to eight"), (r"8 to 16", "eight to sixteen"),
 (r"\b65\b", "sixty-five"), (r"\b100\b", "a hundred"), (r"\b150\b", "a hundred and fifty"), (r"\b80\b", "eighty"), (r"\b90\b", "ninety"), (r"\b30\b", "thirty"),
 (r"\b22\b", "twenty-two"), (r"\b11\b", "eleven"), (r"\b10\b", "ten"), (r"\b15\b", "fifteen"), (r"\b50\b", "fifty"),
 (r"18-month-old", "eighteen-month-old"), (r"7-month-old", "seven-month-old"), (r"\bFDA\b", "F D A"), (r"toothache", "tooth ache"), (r"it won\.", "it, won."),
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
