# word timing for each line; run as shards
import json,re,difflib,sys,os,soundfile as sf,scipy.signal as ss
from faster_whisper import WhisperModel
S=os.environ['VIDEO_WORK'];k,n=int(sys.argv[1]),int(sys.argv[2])
L=json.load(open(f'{S}/build/raw_lines.json')); m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1)
nt=lambda w:re.sub(r'[^a-z0-9]','',w.lower()); out={}
for i,l in enumerate(L):
    if i%n!=k: continue
    if len(sys.argv)>3 and i!=int(sys.argv[3]): continue
    a,sr=sf.read(l['wav'],dtype='float32'); d=len(a)/sr
    segs,_=m.transcribe(ss.resample_poly(a,2,3).astype('float32'),word_timestamps=True,beam_size=2,language='en',condition_on_previous_text=False)
    w=[(x.start,x.end,x.word) for s in segs for x in s.words]; D=l['text'].split()
    sm=difflib.SequenceMatcher(None,[nt(x) for x in D],[nt(x[2]) for x in w],autojunk=False); T=[None]*len(D)
    for b in sm.get_matching_blocks():
        for j in range(b.size): T[b.a+j]=(w[b.b+j][0],w[b.b+j][1])
    j=0
    while j<len(D):
        if T[j] is None:
            e=j
            while e<len(D) and T[e] is None:e+=1
            s0=T[j-1][1] if j else 0; e0=T[e][0] if e<len(D) else d
            for q in range(j,e): T[q]=(s0+(e0-s0)*(q-j)/(e-j),s0+(e0-s0)*(q-j+1)/(e-j))
            j=e
        else: j+=1
    out[i]=dict(dur=d,ratio=round(sm.ratio(),2),words=[[round(a,2),round(b,2),x] for (a,b),x in zip(T,D)],asr=' '.join(x[2].strip() for x in w))
p=f'{S}/build/al{k}.json'
if len(sys.argv)>3: q=json.load(open(p)); q.update({str(a):b for a,b in out.items()}); out=q
json.dump(out,open(p,'w'))
