import json, re, difflib, soundfile as sf, numpy as np, scipy.signal as ss
from faster_whisper import WhisperModel
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
L=json.load(open(f'{S}/build/lines.json'))
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=1)
def nt(w): return re.sub(r"[^a-z0-9]","",w.lower())
bad=[]
SH=int(os.environ.get('SHARD','-1'))
for i,l in enumerate(L):
    if SH>=0 and i%4!=SH: continue
    a,sr=sf.read(l['wav'],dtype='float32'); l['dur']=len(a)/sr
    a16=ss.resample_poly(a,2,3).astype('float32')
    segs,_=m.transcribe(a16, word_timestamps=True, beam_size=5, language='en')
    W=[(w.start,w.end,w.word.strip()) for s in segs for w in s.words]
    disp=l['text'].split()
    A=[nt(x) for x in disp]; B=[nt(w[2]) for w in W]
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    tim=[None]*len(disp)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): tim[blk.a+j]=(W[blk.b+j][0],W[blk.b+j][1])
    # interpolate missing
    known=[j for j,t in enumerate(tim) if t]
    for j in range(len(disp)):
        if tim[j] is None:
            prev=max([k for k in known if k<j],default=None); nxt=min([k for k in known if k>j],default=None)
            s0=tim[prev][1] if prev is not None else 0.0; e0=tim[nxt][0] if nxt is not None else l['dur']
            # spread evenly among run
            run=[k for k in range(len(disp)) if tim[k] is None and (prev is None or k>prev) and (nxt is None or k<nxt)]
            n=len(run); idx=run.index(j)
            tim[j]=(s0+(e0-s0)*idx/n, s0+(e0-s0)*(idx+1)/n)
    l['words']=[[round(t[0],3),round(t[1],3),w] for t,w in zip(tim,disp)]
    ratio=sm.ratio(); l['asr']=" ".join(w[2] for w in W); l['ratio']=round(ratio,3)
    if ratio<0.85: bad.append(i)
    print(i, round(ratio,2), l['asr'][:90], flush=True)
json.dump(L if SH<0 else {i:l for i,l in enumerate(L) if i%4==SH},open(f'{S}/build/lines.json' if SH<0 else f'{S}/build/al{SH}.json','w'),indent=1)
print('BAD',bad)
