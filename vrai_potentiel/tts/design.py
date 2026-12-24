"""create one anchor voice per speaker"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *; from voices import V; import qa, soundfile as sf, librosa, time
from make_vo import trim
os.makedirs(W+"/tts/anchor",exist_ok=True); e=Engine(); ks=[k for k in V if not os.path.exists(f"{W}/tts/anchor/{k}.pt")]; n=int(sys.argv[1]) if len(sys.argv)>1 else 3
P=[dict(text=V[k]["ref"],instruct=V[k]["desc"]+" Jeu très naturel, émouvant.",max=230) for k in ks for _ in range(n)]; t=time.time(); cs=e.generate(P,seed=11,max_frames=230); print("gen",time.time()-t,e.stats,flush=True)
for i,k in enumerate(ks):
    best=None
    for j in range(n):
        c=cs[i*n+j]; w,sr=e.decode(c); x=trim(w,sr); x16=librosa.resample(x,orig_sr=sr,target_sr=16000); sf.write(f"{W}/tts/anchor/{k}_{j}.wav",x,sr); h,_=qa.asr(x16); er=qa.wer(V[k]["ref"],h); f,sd=qa.f0(x16); mos=qa.mos(np.tile(x16,2) if len(x16)<9.1*16000 else x16)[0]; lo,hi=V[k]["f"]
        sc=mos+.25*min(sd,4)-5*max(0,er-.05)-(1.5 if not lo<=f<=hi else 0); print(k,j,round(er,2),round(f),round(sd,1),mos,round(len(x)/sr,1),round(sc,2),flush=True)
        if best is None or sc>best[0]: best=(sc,c,x16)
    torch.save(best[1],f"{W}/tts/anchor/{k}.pt"); open(f"{W}/tts/anchor/{k}.txt","w").write(V[k]["ref"]); np.save(f"{W}/tts/anchor/{k}.npy",qa.emb(best[2]))
