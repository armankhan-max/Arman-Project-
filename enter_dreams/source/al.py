"""word timings of the final clips -> words.json (script text kept, whisper only supplies the times)"""
import json,os,re,sys,numpy as np,soundfile as sf,difflib
from faster_whisper import WhisperModel
from scipy import signal
L=json.load(open('lines.json'));m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
W=json.load(open('words.json')) if os.path.exists('words.json') else {};st=json.load(open('vcstate.json'));T=json.load(open('wst.json')) if os.path.exists('wst.json') else {}
n1=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
for l in L:
    i=l['id'];f=f'voc/{i}.wav'
    if not os.path.exists(f) or T.get(i)==st[i]:continue
    x,sr=sf.read(f);D=len(x)/sr;y=signal.resample_poly(x,2,3).astype(np.float32);y=np.concatenate([np.zeros(4000,np.float32),y/(np.abs(y).max()+1e-6)*.8,np.zeros(6000,np.float32)])
    sg,_=m.transcribe(y,language='en',word_timestamps=True,beam_size=3,condition_on_previous_text=False,initial_prompt=l['text']);h=[(n1(w.word),max(0,w.start-.25),min(D,w.end-.25)) for s in sg for w in s.words]
    t=l['text'].split();a=[n1(q) for q in t];sm=difflib.SequenceMatcher(None,a,[q[0] for q in h]);out=[None]*len(t)
    for bl in sm.get_matching_blocks():
        for k in range(bl.size):out[bl.a+k]=[h[bl.b+k][1],h[bl.b+k][2]]
    k=0
    while k<len(t):
        if out[k] is None:
            j=k
            while j<len(t) and out[j] is None:j+=1
            s=out[k-1][1] if k else 0.;e=out[j][0] if j<len(t) else D-.05;e=max(e,s+.05*(j-k));tot=sum(len(q)+1 for q in t[k:j]);c=0
            for q in range(k,j):out[q]=[s+(e-s)*c/tot,s+(e-s)*(c+len(t[q]))/tot];c+=len(t[q])+1
            k=j
        else:k+=1
    W[i]=[[q,round(o[0],3),round(max(o[1],o[0]+.05),3)] for q,o in zip(t,out)];T[i]=st[i]
    json.dump(W,open('words.json','w'));json.dump(T,open('wst.json','w'))
print(len(W))
