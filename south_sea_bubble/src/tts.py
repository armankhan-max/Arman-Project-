import re, json, sys, os, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
S='/tmp/claude-0/s/318970908325/scratchpad/work2'
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def w99(n):
    if n<20: return ONES[n]
    return TENS[n//10]+('' if n%10==0 else '-'+ONES[n%10])
def w999(n):
    h,r=divmod(n,100); out=[]
    if h: out.append(ONES[h]+' hundred')
    if r: out.append(('and ' if h else '')+w99(r))
    return ' '.join(out) if out else 'zero'
def words(n):
    if n==0: return 'zero'
    parts=[]
    for val,name in ((10**9,'billion'),(10**6,'million'),(1000,'thousand')):
        if n>=val: parts.append(w999(n//val)+' '+name); n%=val
    if n: parts.append(('and ' if parts and n<100 else '')+w999(n))
    return ' '.join(parts)
def year(n):
    a,b=divmod(n,100)
    if 2000<=n<2010: return 'two thousand'+('' if b==0 else ' and '+ONES[b])
    if b==0: return w99(a)+' hundred'
    if b<10: return w99(a)+' oh '+ONES[b]
    return w99(a)+' '+w99(b)
def num(s):
    s=s.replace(',','')
    if '.' in s:
        a,b=s.split('.'); return words(int(a))+' point '+' '.join(ONES[int(c)] for c in b)
    return words(int(s))
REPL=[(r"Aislabie","Ayz-luh-bee"),(r"Quincampoix","Kan-kom-pwah"),(r"Asiento","Ass-ee-en-toe"),(r"Utrecht","Yoo-trekt"),(r"\blivres\b","lee-vruhs"),(r"Southwark","Suthark"),(r"Potosi","Potto-see"),(r"Skreen-Master","Screen-Master"),(r"Montagu\b","Montag-yoo"),(r"Orleans","Or-lay-on"),(r"Chandos","Shandoss"),(r"Portobelo","Porto Bello"),(r"Garraway","Garra-way"),(r"Leeson","Leeson"),(r"\bSIMEX\b","Simex"),(r"\bING\b","I N G"),(r"88888","eight eight eight eight eight"),
 (r"Lidderdale","Lidder-dale"),(r"Revelstoke","Revel-stoke"),(r"Nikkei","Nickay"),(r"Kinabalu","Kinna-balloo"),(r"Tanah Merah","Tah-nah Meh-rah"),
 (r"Duc de Richelieu","Duke de Reesh-uh-lyuh"),(r"Vowler","Vowler"),(r"Bishopsgate","Bishops-gate"),(r"Hanshin","Hahn-sheen"),(r"Galway","Gallway"),
 (r"\bMr\.","Mister"),(r"5:46","five forty-six")]
def norm(t):
    for a,b in REPL: t=re.sub(a,b,t)
    t=re.sub(r'(\d+)(st|nd|rd|th) of', lambda m:{'1':'first','2':'second','15':'fifteenth','17':'seventeenth','23':'twenty-third','25':'twenty-fifth','26':'twenty-sixth','27':'twenty-seventh'}.get(m.group(1),m.group(1)+m.group(2))+' of',t)
    t=re.sub(r'\b(1[0-9]{3})s\b', lambda m: year(int(m.group(1))).replace('ty','ties').replace('tieses','ties') if m.group(1).endswith('0') else m.group(0), t)
    t=re.sub(r'\b(1[0-9]{3}|20[0-2][0-9])\b(?!,\d)(?!\d)', lambda m: year(int(m.group(1))), t)
    t=re.sub(r'\b\d[\d,]*(\.\d+)?\b', lambda m: num(m.group(0)), t)
    t=re.sub(r'(\d+) percent', r'\1 percent', t)
    return t
if __name__=='__main__':
    k=Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
    vname=os.environ.get('VOICE','bm_george:0.6,bm_fable:0.4')
    voice=sum(float(w)*k.get_voice_style(v) for v,w in (x.split(':') for x in vname.split(',')))
    lang=os.environ.get('LANG_TTS','en-gb'); SPEED=float(sys.argv[1])
    lines=[];sec=None
    for raw in open(f'{S}/notes/script.txt'):
        raw=raw.strip()
        if not raw: continue
        if raw.startswith('##'): sec=raw[2:].strip(); continue
        lines.append({'sec':sec,'text':raw,'tts':norm(raw)})
    only=set(sys.argv[2:]); out=os.environ.get('OUT',f'{S}/build/vo')
    os.makedirs(out,exist_ok=True)
    for i,l in enumerate(lines):
        fn=f'{out}/l{i:03d}.wav'; l['wav']=fn
        if only and str(i) not in only:
            if os.path.exists(fn): l['dur']=sf.info(fn).duration
            continue
        a,sr=k.create(l['tts'],voice=voice,speed=SPEED,lang=lang)
        e=np.abs(a); nz=np.where(e>0.01)[0]
        a=a[max(0,nz[0]-240):min(len(a),nz[-1]+1500)]
        sf.write(fn,a,sr); l['dur']=len(a)/sr
        print(i,l['sec'],round(l['dur'],2),l['tts'][:80],flush=True)
    if not only: json.dump(lines,open(f'{S}/build/lines.json','w'),indent=1)
