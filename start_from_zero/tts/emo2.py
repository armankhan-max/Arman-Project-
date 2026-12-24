import os,sys,pickle; sys.path.insert(0,'tts')
from engine import *; import qa,librosa,soundfile as sf
A,R=pickle.load(open('tts/emo_c/r.pkl','rb')); b=R[8]; t0=A['wry'][0]; n0=b['emb']; DS="Woman, sixty years old, American, warm husky alto voice, rich and lively. Highly emotional, expressive film acting. "
def keep(k,c,t,w,sr,x): torch.save(c,f'tts/anchor/N_{k}.pt'); open(f'tts/anchor/N_{k}.txt','w').write(t); np.save(f'tts/anchor/N_{k}.npy',qa.emb(x)); sf.write(f'tts/anchor/N_{k}.wav',w,sr)
keep('wry',b['c'],t0,b['w'],b['sr'],b['x'])
e=Engine(); P=[];K=[]
for k in('warm','tender','tense','epic'):
    for i in range(4): P.append(dict(text=A[k][0],instruct=DS+A[k][1]+'.',ref_text=t0+' ',ref_codes=b['c'],max=170)); K.append(k)
cs=e.generate(P,seed=5,temp=1.,max_frames=170); best={}
for i,(k,c) in enumerate(zip(K,cs)):
    w,sr=e.decode(c,b['c'],nctx=12); w=np.asarray(w); x=librosa.resample(w,orig_sr=sr,target_sr=16000); er=qa.wer(A[k][0],qa.asr(x)[0]); s=float(n0@qa.emb(x)); f,q=qa.f0(x); sc=4*s+.5*min(q,6)-6*max(0,er-.05); print(k,i,'wer',round(er,2),'sim',round(s,2),'f0',round(f),'sd',round(q,1),'dur',round(len(w)/sr,1),flush=True)
    if k not in best or sc>best[k][0]: best[k]=(sc,c,w,sr,x)
for k,(sc,c,w,sr,x) in best.items(): keep(k,c,A[k][0],w,sr,x); print('kept',k,round(sc,2))
print('ALLDONE')
