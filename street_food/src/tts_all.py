import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
REPL = [
 (r"900 poppy", "nine hundred poppy"), (r"about 15 for", "about fifteen for"), (r"18 months", "eighteen months"), (r"1,800", "eighteen hundred"), (r"4,750", "forty-seven fifty"), (r"\b1994\b", "nineteen ninety-four"), (r"\b2002\b", "two thousand two"), (r"golgappa", "gohl-gup-pah"), (r"puchka", "pooch-kah"), (r"Kolkata", "Kohl-kah-tah"),
 (r"76 of them", "seventy-six of them"), (r"300 dollars", "three hundred dollars"), (r"\b20 billion", "twenty billion"),
 (r"In 1680", "In sixteen eighty"), (r"1680", "sixteen eighty"), (r"1669", "sixteen sixty-nine"), (r"\b5,000", "five thousand"),
 (r"1900s", "nineteen-hundreds"), (r"early 2000s", "early two-thousands"), (r"\b1916\b", "nineteen sixteen"), (r"\b1966\b", "nineteen sixty-six"),
 (r"\b1982\b", "nineteen eighty-two"), (r"\b1949\b", "nineteen forty-nine"), (r"\b1999\b", "nineteen ninety-nine"), (r"\b1938\b", "nineteen thirty-eight"),
 (r"\b1972\b", "nineteen seventy-two"), (r"\b1905\b", "nineteen oh five"), (r"\b2004\b", "two thousand four"), (r"\b2013\b", "twenty thirteen"),
 (r"\b2014\b", "twenty fourteen"), (r"\b2015\b", "twenty fifteen"), (r"\b2016\b", "twenty sixteen"), (r"\b2018\b", "twenty eighteen"),
 (r"\b2021\b", "twenty twenty-one"), (r"\b2024\b", "twenty twenty-four"),
 (r"250,000", "two hundred fifty thousand"), (r"150,000", "one hundred fifty thousand"), (r"20,000", "twenty thousand"),
 (r"8\.5 million", "eight and a half million"), (r"5\.2 million", "five point two million"), (r"\b5,500", "fifty-five hundred"), (r"15,000", "fifteen thousand"),
 (r"1\.3 billion", "one point three billion"), (r"4\.90", "four ninety"), (r"7\.5 million", "seven and a half million"), (r"600 million", "six hundred million"),
 (r"\b260\b", "two hundred sixty"), (r"\b41\b", "forty-one"), (r"\b18\b", "eighteen"), (r"50 hertz", "fifty hertz"), (r"26 year old", "twenty-six year old"),
 (r"15 days", "fifteen days"), (r"100 dollars", "a hundred dollars"), (r"\b215\b", "two hundred fifteen"), (r"\b35\b", "thirty-five"),
 (r"vada pav", "vah-dah pahv"), (r"Vaidya", "Vy-dyah"), (r"Dadar", "Dah-der"), (r"Heuwer", "Hoy-ver"), (r"currywurst", "curry-voorst"),
 (r"döner", "dur-ner"), (r"Nurman", "Noor-mahn"), (r"Phibun", "Pee-boon"), (r"pani puri", "pah-nee poo-ree"), (r"Pani puri", "Pah-nee poo-ree"),
 (r"mayak", "mah-yahk"), (r"gimbap", "gim-bahp"), (r"kimbap", "kim-bahp"), (r"Gwangjang", "Gwahng-jahng"), (r"malatang", "mah-lah-tahng"),
 (r"Ma means", "Mah means"), (r"La means", "Lah means"), (r"Tianshui", "Tyen-shway"), (r"Wang Zhihe", "Wahng Jur-huh"), (r"Cixi", "Tsuh-shee"),
 (r"Guizhou", "Gway-joe"), (r"Karnataka", "Kar-nah-tah-kah"), (r"paan", "pahn"), (r"Namur", "Nah-moor"), (r"indole", "in-dole"), (r"Indole", "In-dole"),
 (r"areca", "uh-ree-kuh"), (r"Sichuan", "Sitch-wahn"), (r"Chillup", "Chill-up"), (r"Capsaicin", "Cap-say-uh-sin"),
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
    import hashlib,shutil
    cf=f"{S}/build/vocache/"+hashlib.md5(l['tts'].encode()).hexdigest()+'.wav'
    if os.path.exists(cf):
        shutil.copy(cf,fn); a,sr=sf.read(fn); l['dur']=len(a)/sr; continue
    a,sr=k.create(l['tts'],voice=voice,speed=SPEED,lang='en-us')
    # trim leading/trailing silence
    e=np.abs(a); thr=0.01; nz=np.where(e>thr)[0]
    a=a[max(0,nz[0]-240):min(len(a),nz[-1]+1200)]
    sf.write(fn,a,sr); shutil.copy(fn,cf); l['dur']=len(a)/sr
    print(i,l['sec'],round(l['dur'],2),l['tts'][:70],flush=True)
json.dump(lines,open(f'{S}/build/lines.json','w'),indent=1)
