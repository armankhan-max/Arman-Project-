import json, os, soundfile as sf, numpy as np
S=os.environ['VIDEO_WORK']
L=json.load(open(f'{S}/build/lines.json'))
cache=json.load(open(f'{S}/build/align_cache.json')) if os.path.exists(f'{S}/build/align_cache.json') else {}
for l in L:
    a,sr=sf.read(l['wav'],dtype='float32'); l['dur']=len(a)/sr
    ck=os.path.basename(l['wav'])+'|'+l['text']
    if ck in cache: l['words']=cache[ck]['words']; continue
    ws=l['text'].split()
    wts=[len(w)+1.5+(3 if w[-1] in '.,?;:' else 0) for w in ws]
    tot=sum(wts); t0=0.05; span=l['dur']-0.15; out=[]; acc=0
    for w,wt in zip(ws,wts):
        s=t0+span*acc/tot; acc+=wt; e=t0+span*acc/tot; out.append([round(s,3),round(e,3),w])
    l['words']=out
json.dump(L,open(f'{S}/build/lines.json','w'),indent=1)
print('ok', sum(l['dur'] for l in L)/60)
