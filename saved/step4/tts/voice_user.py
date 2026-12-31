"""The person's own voice-over -> film timing.   (run inside FILM with env/listen)
python tts/voice_user.py IN.mp3 [--lang en] [--keep-pauses]
Reads notes/src.txt if it exists (one line each: id | SPEAKER | words, ids a01 a02 ... b01); without it the script is made from the recording.
Writes vo/clean.wav (noise removed, tone kept, pauses over 1.3 s shortened), vo/lines.json (word times and mouth opening), notes/script.txt, notes/pauses.json."""
import sys,os,json,re,subprocess,difflib,numpy as np,soundfile as sf
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; A_=sys.argv[1:]; lang=A_[A_.index('--lang')+1] if '--lang' in A_ else 'en'; os.makedirs(F+'vo',exist_ok=True)
af='highpass=f=75:p=2,adeclick=t=3,afftdn=nr=8:nf=-62:tn=1,equalizer=f=260:t=q:w=1.1:g=-1.6,equalizer=f=3400:t=q:w=1.0:g=1.8,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-24dB:ratio=2.2:attack=8:release=140:makeup=1.6,loudnorm=I=-17:TP=-2:LRA=8:linear=true'
subprocess.run(['ffmpeg','-v','error','-y','-i',A_[0],'-af',af,'-ar','48000','-ac','1',F+'vo/clean.wav'],check=True); x,sr=sf.read(F+'vo/clean.wav')
def pauses(x,mn):
    h=sr//50; e=np.sqrt(np.convolve(x*x,np.ones(h)/h,'same')[::h]+1e-12); q=20*np.log10(e/np.percentile(e,95))<-32; o=[]; i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)/50>mn: o.append((i/50,j/50))
        i=max(j,i+1)
    return o
if '--keep-pauses' not in A_:
    for a,b in reversed(pauses(x,1.3)):
        a2=a+.40 if a>.02 else a; b2=b-.35; 
        if b2-a2<.2: continue
        n=sr//100; i,j=int(a2*sr),int(b2*sr); u=np.linspace(0,1,n); x=np.concatenate([x[:i],x[i:i+n]*(1-u)+x[j:j+n]*u,x[j+n:]]); print(f'pause at {a:.1f}s: {b-a:.1f}s shortened')
    sf.write(F+'vo/clean.wav',x,sr)
from faster_whisper import WhisperModel
subprocess.run(['ffmpeg','-v','error','-y','-i',F+'vo/clean.wav','-ar','16000',F+'vo/in16.wav'],check=True)
m=WhisperModel('small.en' if lang=='en' else 'medium',compute_type='int8',cpu_threads=os.cpu_count()); s,_=m.transcribe(sf.read(F+'vo/in16.wav',dtype='float32')[0],language=lang,word_timestamps=True,beam_size=5,condition_on_previous_text=False); s=list(s); os.remove(F+'vo/in16.wav')
W=[(w.word.strip(),w.start,w.end) for q in s for w in q.words]; norm=lambda q:re.sub(r'[\W_]','',q.lower())
if not os.path.exists(F+'notes/src.txt'):      # no script given: lines at sentence ends, a new section about every 12 lines
    L=[]; cur=[]
    for w,a,b in W:
        cur.append(w)
        if re.search(r'[.!?।…]$',w) or (re.search(r'[,;—:]$',w) and len(cur)>9): L.append(' '.join(cur)); cur=[]
    if cur: L.append(' '.join(cur))
    open(F+'notes/src.txt','w').write(''.join(f"{chr(97+min(25,i//12))}{i%12+1 if i<312 else i-299:02d} | NARR | {t}\n" for i,t in enumerate(L))); print('script made from the recording: correct spelling and speakers in notes/src.txt, then run again')
L=[tuple(q.strip() for q in l.split('|',2)) for l in open(F+'notes/src.txt') if l.strip() and l[0]!='#']
al={'alright':['all','right'],'okay':['ok']}; A=[(k,n) for k,w in enumerate(w for _,_,t in L for w in t.split() if norm(w)) for n in al.get(norm(w),[norm(w)])]
B=[(n,a,b) for w,a,b in W for n in al.get(norm(w),[norm(w)]) if n]; T=[None]*len(A); bad=0
for op,i0,i1,j0,j1 in difflib.SequenceMatcher(None,[q[1] for q in A],[q[0] for q in B],False).get_opcodes():
    if op=='equal':
        for k in range(i1-i0): T[i0+k]=B[j0+k][1:]
    elif i1>i0 and j1>j0:
        a,e=B[j0][1],B[j1-1][2]; n=i1-i0
        for k in range(n): T[i0+k]=(a+(e-a)*k/n,a+(e-a)*(k+1)/n)
        if n>1 or j1-j0>1: print('CHECK, heard differently:',[q[1] for q in A[i0:i1]],[q[0] for q in B[j0:j1]],f'{a:.1f}s')
    elif i1>i0: bad+=i1-i0; print('CHECK, not found in the recording:',[q[1] for q in A[i0:i1]])
k=0                                            # words that were not heard share the gap between their neighbours
while k<len(T):
    if T[k] is None:
        j=k
        while j<len(T) and T[j] is None: j+=1
        a=T[k-1][1] if k else 0.; e=T[j][0] if j<len(T) else len(x)/sr; e=max(e,a+.05*(j-k))
        for q in range(k,j): T[q]=(a+(e-a)*(q-k)/(j-k),a+(e-a)*(q-k+1)/(j-k))
        k=j
    else: k+=1
tw={}
for (w,_),t in zip(A,T): tw[w]=(tw[w][0],t[1]) if w in tw else t
e=np.sqrt(np.convolve(x*x,np.ones(1200)/1200,'same')); pk=np.percentile(e[e>.004],92); k=0; out=[]
for i,sp,tx in L:
    ws=[w for w in tx.split() if norm(w)]; t=[tw[k+q] for q in range(len(ws))]; k+=len(ws)
    if not ws: continue
    at,en=t[0][0],t[-1][1]; env=[round(float(np.clip(e[min(len(e)-1,int((at+f/24)*sr))]/pk,0,1)**.8),3) for f in range(int((en-at)*24)+2)]
    out.append(dict(id=i,spk=sp,text=tx,note='',at=round(at,3),dur=round(en-at,3),words=[[w,round(p-at,3),round(q-at,3)] for w,(p,q) in zip(ws,t)],env=env)); print(f'{i} {sp:7} {at:7.2f}-{en:7.2f} {tx[:70]}')
json.dump(out,open(F+'vo/lines.json','w'),ensure_ascii=False); o=''; sec=''
for l in out:
    if l['id'][0]!=sec: sec=l['id'][0]; o+=f'## {sec.upper()}\n'
    o+=f"{l['id']} | {l['spk']} | | {l['text']}\n"
open(F+'notes/script.txt','w').write(o); json.dump(dict(_start=0,_same=.1,_change=.1,_section=.1,_tail=max(.6,round(len(x)/sr-out[-1]['at']-out[-1]['dur'],2))),open(F+'notes/pauses.json','w')); print('length',round(len(x)/sr,2),'s, words not heard',bad)
