"""python dubcheck.py LANG : listens to every spoken group again (whisper) and compares it with the text; prints groups that do not match"""
import sys,json,unicodedata,difflib,subprocess,os,re,numpy as np
from faster_whisper import WhisperModel
l=sys.argv[1]; R='/root/glassgirl/films/dub/'; W={'cmn':'zh','fr_fr':'fr','pt_br':'pt'}.get(l,l)
nz=lambda s:''.join(c for c in unicodedata.normalize('NFKC',s.lower()) if unicodedata.category(c)[0] in 'LMN')
T=[x.split('|',1) for x in open(f'{R}tx/{l}.txt').read().splitlines()]; T=[t for t in T if os.path.exists(f'{R}raw/{l}/{t[0]}.wav')]
if len(sys.argv)>2: T=[t for t in T if t[0] in sys.argv[2].split(',')]
ld=lambda k:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{R}raw/{l}/{k}.wav','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4')
m=WhisperModel('deepdml/faster-whisper-large-v3-turbo-ct2',compute_type='int8',cpu_threads=int(os.environ.get('TH','2')))
if os.environ.get("TAKES"):       # every take of the given groups is heard; the best one is kept
    import shutil
    def hear(f):
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout,"f4"); s,_=m.transcribe(np.r_[x,np.zeros(8000,"f4")],language=W,beam_size=2,condition_on_previous_text=False); return ' '.join(q.text for q in s),len(x)/16000
    for k,t in T:
        A=[]; q=nz(t); e=max(2,min(7,len(q)//3)) if l not in('ja','cmn') else 3
        for f in [f"{R}raw/{l}/{k}.wav"]+sorted(f"{R}takes/{l}/{g}" for g in os.listdir(f"{R}takes/{l}") if g.startswith(k+"_")):
            h,d=hear(f); H=nz(h); ok=np.zeros(len(q))
            for i,j,c in difflib.SequenceMatcher(None,q,H,autojunk=False).get_matching_blocks(): ok[i:i+c]=1
            A.append((round(float(ok.mean()+.5*ok[-e:].mean()-.5*max(0,len(H)/len(q)-1.1)),3),f,round(d,2),h))
        b=max(A,key=lambda z:z[0]); w=b if b[0]>A[0][0]+.02 else A[0]
        if w is not A[0]: shutil.copy(w[1],f"{R}raw/{l}/{k}.wav")
        print('PICK',k,'new' if w is not A[0] else 'kept',[(z[0],z[2]) for z in A],'|',t[-40:],'|',w[3][-44:],flush=True)
    sys.exit()
P=[]; cur=[]; n=0
for k,t in T:
    x=ld(k)
    if n+len(x)>27*16000 and cur: P.append(cur); cur=[]; n=0
    cur.append((k,t,x)); n+=len(x)+9000
P.append(cur); bad=[]; ends=[]; tot=[0,0]
for p in P:
    a=np.concatenate([np.r_[x,np.zeros(9000,'f4')] for _,_,x in p]).astype('f4'); s,_=m.transcribe(a,language=W,beam_size=2,condition_on_previous_text=False); h=' '.join(x.text for x in s); H=nz(h); ref=''; sp=[]
    for k,t,_ in p: q=nz(t); sp.append((k,len(ref),len(ref)+len(q),t)); ref+=q
    ok=np.zeros(len(ref))
    for i,j,c in difflib.SequenceMatcher(None,ref,H,autojunk=False).get_matching_blocks(): ok[i:i+c]=1
    tot[0]+=ok.sum(); tot[1]+=len(ok); w=[(k,round(float(ok[a_:b_].mean()),2)) for k,a_,b_,_ in sp if ok[a_:b_].mean()<(.72 if l in('ja','cmn','hi','tl') else .85)]; bad+=w
    for k,a_,b_,tx in sp:
        n_=max(3,min(7,(b_-a_)//3)) if l not in('ja','cmn') else 3
        if ok[b_-n_:b_].mean()<.5: ends.append(k); print('END?',k,'...'+tx[-26:],flush=True)
    if w or len(H)>1.25*len(ref): print(w,'| extra' if len(H)>1.25*len(ref) else '','\n  T:',' / '.join(t for k,_,_,t in sp if k in dict(w)),'\n  H:',h,flush=True)
print('ENDS',l,','.join(ends)); print('CHECK',l,'match',round(tot[0]/tot[1],3),'groups',len(T),'bad',','.join(k for k,_ in bad))
