import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"Dr\.", "Doctor"), (r"minus 320", "minus three hundred twenty"), (r"minus 196", "minus one ninety-six"), (r"minus 78", "minus seventy-eight"),
 (r"chiki ngebul", "cheeky neh-bool"), (r"Bekasi", "Beh-kah-see"), (r"\bpaan\b", "pahn"), (r"Bengaluru", "Benga-loo-roo"), (r"Gurugram", "Goo-roo-gram"),
 (r"Chhattisgarh", "Chuh-tees-gar"), (r"Tamil Nadu", "Tah-mil Nah-doo"), (r"Karnataka", "Kar-nah-tuh-kuh"), (r"Piura", "Pyoo-rah"), (r"piraguas", "pee-rah-gwas"),
 (r"kakigori", "kah-kee-goh-ree"), (r"raspados", "rah-spah-dohs"), (r"golas", "goh-las"), (r"[Mm]amey", "mah-may"), (r"batido", "bah-tee-doh"), (r"Marchiony", "Mar-kee-oh-nee"),
 (r"Italo", "Ee-tah-lo"), (r"o che poco", "oh kay poh-koh"), (r"tyrotoxicon", "tie-ro-toxic-on"), (r"Schwan's", "Shwahn's"), (r"Big Olaf", "Big Oh-loff"), (r"Doyle", "Doyle"),
 (r"U\.S\.", "U.S."), (r"\bFDA\b", "F D A"), (r"\bCDC\b", "C D C"), (r"E\. coli", "E coli"), (r"\bUK's", "U K's"), (r"\bUK\b", "U K"),
 (r"March 2nd, 2024", "March second, twenty twenty-four"), (r"October 7th, 1994", "October seventh, nineteen ninety-four"), (r"April 16th, 1984", "April sixteenth, nineteen eighty-four"),
 (r"late 1800s", "late eighteen-hundreds"), (r"1800s", "eighteen-hundreds"), (r"1990s", "nineteen-nineties"), (r"1980s", "nineteen-eighties"),
 (r"2,909", "two thousand, nine hundred and nine"), (r"320,000", "three hundred twenty thousand"), (r"100,000", "one hundred thousand"), (r"224,000", "two hundred twenty-four thousand"),
 (r"\b1901\b", "nineteen oh one"), (r"\b1902\b", "nineteen oh two"), (r"\b1903\b", "nineteen oh three"), (r"\b1854\b", "eighteen fifty-four"), (r"\b1886\b", "eighteen eighty-six"),
 (r"\b1894\b", "eighteen ninety-four"), (r"\b1898\b", "eighteen ninety-eight"), (r"\b1991\b", "nineteen ninety-one"), (r"\b1993\b", "nineteen ninety-three"), (r"\b1994\b", "nineteen ninety-four"),
 (r"\b2004\b", "two thousand four"), (r"\b2010\b", "twenty ten"), (r"\b2012\b", "twenty twelve"), (r"\b2018\b", "twenty eighteen"), (r"\b2021\b", "twenty twenty-one"),
 (r"\b2022\b", "twenty twenty-two"), (r"\b2023\b", "twenty twenty-three"), (r"\b2024\b", "twenty twenty-four"), (r"\b2025\b", "twenty twenty-five"),
 (r"\b18th\b", "eighteenth"), (r"\b9-year-old", "nine-year-old"), (r"\b12-year-old", "twelve-year-old"), (r"\b593\b", "five hundred ninety-three"), (r"\b700\b", "seven hundred"),
 (r"\b410\b", "four hundred and ten"), (r"\b400\b", "four hundred"), (r"\b96\b", "ninety-six"), (r"\b80\b", "eighty"), (r"\b28\b", "twenty-eight"), (r"\b27\b", "twenty-seven"),
 (r"\b24\b", "twenty-four"), (r"\b21\b", "twenty-one"), (r"\b20\b", "twenty"), (r"\b18\b", "eighteen"), (r"\b17\b", "seventeen"), (r"\b16\b", "sixteen"), (r"\b15\b", "fifteen"),
 (r"\b14\b", "fourteen"), (r"\b11\b", "eleven"),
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
SH=os.environ.get('SHARD'); only=set(sys.argv[2:])
for i,l in enumerate(lines):
    fn=f'{S}/build/vo/l{i:03d}.wav'; l['wav']=fn
    if only and str(i) not in only: continue
    if SH and i%4!=int(SH): continue
    a,sr=k.create(l['tts'],voice=voice,speed=SPEED,lang='en-us')
    # trim leading/trailing silence
    e=np.abs(a); thr=0.01; nz=np.where(e>thr)[0]
    a=a[max(0,nz[0]-240):min(len(a),nz[-1]+1200)]
    sf.write(fn,a,sr); l['dur']=len(a)/sr
    print(i,l['sec'],round(l['dur'],2),l['tts'][:70],flush=True)
if not SH: json.dump(lines,open(f'{S}/build/lines.json','w'),indent=1)
