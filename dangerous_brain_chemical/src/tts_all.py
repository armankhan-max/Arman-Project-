import re, json, soundfile as sf, numpy as np, sys
from kokoro_onnx import Kokoro
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1]) if len(sys.argv)>1 else 1.18
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2(n):
    if n<20: return ONES[n]
    return TENS[n//10]+('' if n%10==0 else '-'+ONES[n%10])
def n3(n):
    if n<100: return n2(n)
    return ONES[n//100]+' hundred'+('' if n%100==0 else ' '+n2(n%100))
def num(n):
    if n<1000: return n3(n)
    if n<1000000: return n3(n//1000)+' thousand'+('' if n%1000==0 else ' '+n3(n%1000))
    return str(n)
def year(y):
    if 2000<=y<=2009: return 'two thousand' + ('' if y==2000 else ' '+ONES[y-2000])
    hi,lo=divmod(y,100)
    if lo==0: return n2(hi)+' hundred'
    if lo<10: return n2(hi)+' oh '+ONES[lo]
    return n2(hi)+' '+n2(lo)
def decade(m):
    y=int(m.group(1)); hi,lo=divmod(y,100)
    if y==2000: return 'two-thousands'
    w=n2(lo); w=w[:-1]+'ies' if w.endswith('y') else w+'s'
    return n2(hi)+'-'+w
REPL = [
 (r"1,500", "fifteen hundred"), (r"Dr\. ", "Doctor "), (r"L-DOPA", "L dopa"), (r"MPTP", "M P T P"), (r"B-19", "B nineteen"), (r"B\.F\. Skinner", "B F Skinner"),
 (r"Requip", "Ree-kwip"), (r"Mirapex", "Mira-pex"), (r"Palihapitiya", "Pally-happy-tiya"), (r"Jambart", "Zhahm-bar"),
 (r"Di Chiara", "Dee Kee-ahra"), (r"Imperato", "Impeh-rah-toe"), (r"Lembke", "Lemm-kee"), (r"reserpine", "reh-SER-peen"),
 (r"GlaxoSmithKline", "Glaxo Smith Kline"), (r"Ewens", "Yoo-ens"), (r"Barger", "Bar-jer"), (r"Montagu", "Montagyoo"),
 (r"Carlsson's", "Carl-sons"), (r"Carlsson", "Carl-son"), (r"Seeman", "See-man"), (r"Palmiter's", "Palmitter's"), (r"Palmiter", "Palmitter"),
 (r"Berridge", "Berridge"), (r"Olds", "Oalds"), (r"Langston's", "Langston's"),
 (r"1980s and 90s", "nineteen-eighties and nineties"),
 (r"\b(1[0-9]{3}|20[0-9]{2})s\b", decade),
 (r"\b(1[0-9]{3}|20[0-9]{2})\b", lambda m: year(int(m.group(1)))),
 (r"\b(\d{1,3}(?:,\d{3})+)\b", lambda m: num(int(m.group(1).replace(',','')))),
 (r"(\d+)-year-old", lambda m: num(int(m.group(1)))+'-year-old'),
 (r"\b(\d+)\b", lambda m: num(int(m.group(1)))),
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
