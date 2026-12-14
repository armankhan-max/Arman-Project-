import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"April 29th, 2022", "April twenty-ninth, twenty twenty-two"), (r"May 1st", "May first"), (r"February 17th", "February seventeenth"),
 (r"March 11th, 2024", "March eleventh, twenty twenty-four"),
 (r"Cheruvathur", "Cheh-roo-vah-toor"), (r"Kasaragod", "Kaasara-gode"), (r"Devananda", "Day-vah-nunda"), (r"Shigella", "Shih-gella"),
 (r"Prathamesh Bhokse", "Prutha-maysh Bhoke-say"), (r"Trombay", "Trom-bay"), (r"He Dongping", "Huh Dong-ping"),
 (r"Zhu Chuanfeng", "Joo Chwan-fung"), (r"Jinan", "Jee-nahn"), (r"Davangere", "Daavun-gerry"), (r"Gaby", "Gabby"),
 (r"pani puri", "paani poori"), (r"\bpuris\b", "pooris"), (r"\bpuri\b", "poori"), (r"golgappa", "gol-guppa"), (r"puchka", "pooch-ka"),
 (r"Vadodara", "Va-doh-dara"), (r"Lalitpur", "Lalit-poor"), (r"Puducherry", "Poodoo-cherry"), (r"Rhodamine", "Roada-meen"),
 (r"gobi manchurian", "go-bee man-choorian"), (r"Wuxi", "Woo-shee"), (r"Jiangsu", "Jyahng-soo"), (r"\byuan\b", "yoo-en"),
 (r"sannakji", "sahn-nahk-jee"), (r"Gwangju", "Gwahng-joo"), (r"Incheon", "In-chun"), (r"\bmochi\b", "moh-chee"),
 (r"AIIMS", "Aims"), (r"Banjara", "Bun-jaara"), (r"Reshma Begum", "Reshma Bay-gum"), (r"ceviche", "seh-vee-chay"),
 (r"Fujimori", "Foo-jee-moree"), (r"Piura", "Pyoo-rah"), (r"koi pla", "koy plah"), (r"\bIsan\b", "Ee-sahn"),
 (r"Narong Khuntikeo", "Nah-rong Koon-tee-kay-oh"), (r"Khon Kaen", "Kon Kan"), (r"\bCT\b", "C T"), (r"\bCDC\b", "C D C"),
 (r"\bFDA\b", "F D A"), (r"U\.S\.", "U.S."), (r"Kerala", "Kay-rala"), (r"Karnataka", "Kar-naataka"), (r"Kathmandu", "Kat-mandoo"),
 (r"momos", "moh-mohs"), (r"\bmomo\b", "moh-moh"), (r"Tamil Nadu", "Tamil Naadu"), (r"tartrazine", "tar-tra-zeen"),
 (r"1970s", "nineteen-seventies"),
 (r"\b2026\b", "twenty twenty-six"), (r"\b2022\b", "twenty twenty-two"), (r"\b2023\b", "twenty twenty-three"), (r"\b2024\b", "twenty twenty-four"),
 (r"\b2018\b", "twenty eighteen"), (r"\b2020\b", "twenty twenty"), (r"\b2017\b", "twenty seventeen"), (r"\b2015\b", "twenty fifteen"),
 (r"\b2014\b", "twenty fourteen"), (r"\b2013\b", "twenty thirteen"), (r"\b2012\b", "twenty twelve"), (r"\b2011\b", "twenty eleven"),
 (r"\b2010\b", "twenty ten"), (r"\b2007\b", "two thousand seven"), (r"\b2001\b", "two thousand one"), (r"\b1991\b", "nineteen ninety-one"),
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
