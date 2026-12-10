import re, json, soundfile as sf, numpy as np, sys, os
from kokoro_onnx import Kokoro
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2w(n):
    n=int(n)
    if n<20: return ONES[n]
    if n<100: return TENS[n//10]+('' if n%10==0 else '-'+ONES[n%10])
    if n<1000: return ONES[n//100]+' hundred'+('' if n%100==0 else ' '+n2w(n%100))
    if n<1000000: return n2w(n//1000)+' thousand'+('' if n%1000==0 else ' '+n2w(n%1000))
    return n2w(n//1000000)+' million'+('' if n%1000000==0 else ' '+n2w(n%1000000))
def year(y):
    y=int(y)
    if 2000<=y<2010: return 'two thousand '+ONES[y-2000] if y>2000 else 'two thousand'
    a,b=divmod(y,100)
    return n2w(a)+' '+(('oh '+ONES[b]) if 0<b<10 else ('hundred' if b==0 else n2w(b)))
ORD={'1':'first','2':'second','15':'fifteenth','19':'nineteenth','21':'twenty-first','24':'twenty-fourth'}
REPL = [
 (r"XO FOUR", "X O Four"), (r"Ear Force", "Ear Force"), (r"\bUSB-C\b", "U S B C"), (r"\bU\.S\.", "U.S."),
 (r"\bBPA\b", "B P A"), (r"\bBPS\b", "B P S"), (r"\bWHO\b", "W H O"), (r"\bEU\b", "E U"), (r"\bPC\b", "P C"), (r"\bVR\b", "V R"),
 (r"\b3D\b", "three D"), (r"Buttigieg", "Boot-edge-edge"), (r"Mo-in", "Moh-in"), (r"Kritsada Supol", "Krit-sah-dah Soo-pol"),
 (r"Chonburi", "Chon-buri"), (r"Arnika", "Ar-nee-ka"), (r"ToxFree", "Tox Free"), (r"\bTemu\b", "Tee-moo"), (r"Sennheiser", "Senn-high-zer"),
 (r"Luckey", "Lucky"), (r"esports", "e-sports"), (r"SoundGuys", "Sound Guys"), (r"GameStop", "Game Stop"), (r"Note 7s", "Note sevens"),
 (r"Note 7", "Note seven"), (r"NerveGear", "Nerve Gear"), (r"post-mortem", "post mortem"), (r"Wirecutter", "Wire-cutter"),
 (r"\bmains\b", "mains"), (r"phthalate", "thal-ate"), (r"Bisphenol", "Bis-feenol"),
 (r"1\.9 million", "one point nine million"), (r"\b180 dollars", "a hundred and eighty dollars"), (r"LIFE for All", "Life for All"),
 (r"(\d+)(st|nd|rd|th)\b", lambda m: ORD.get(m.group(1), m.group(0))),
 (r"\b(19\d\d|20\d\d)\b", lambda m: year(m.group(1))),
 (r"\b\d{1,3}(,\d{3})+\b", lambda m: n2w(m.group(0).replace(',', ''))),
 (r"\b\d+\b", lambda m: n2w(m.group(0))),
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
if 'dry' in sys.argv:
    for l in lines:
        if l['tts']!=l['text']: print(l['tts'])
    sys.exit()
only=set(sys.argv[2:])
old={}
if only and os.path.exists(f'{S}/build/lines.json'):
    old={l['text']:l for l in json.load(open(f'{S}/build/lines.json'))}
for i,l in enumerate(lines):
    fn=f'{S}/build/vo/l{i:03d}.wav'; l['wav']=fn
    if only and str(i) not in only:
        a,sr=sf.read(fn); l['dur']=len(a)/sr; continue
    a,sr=k.create(l['tts'],voice=voice,speed=SPEED,lang='en-us')
    e=np.abs(a); thr=0.01; nz=np.where(e>thr)[0]
    a=a[max(0,nz[0]-240):min(len(a),nz[-1]+1200)]
    sf.write(fn,a,sr); l['dur']=len(a)/sr
    print(i,l['sec'],round(l['dur'],2),l['tts'][:70],flush=True)
json.dump(lines,open(f'{S}/build/lines.json','w'),indent=1)
