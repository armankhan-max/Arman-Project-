import sys; sys.path.insert(0,'./src')
import gen
from gen import *
from script import L as LL
gen.w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
D={l['id']:l for l in LL}
T=[('i1','BUG','quiet, hurt, slow','Who is Theo?',"Who is Theo?"),('b13','N','firm, flat, deadpan','Nope.','Nope.'),('h3','N','quiet, stunned, slow','And... it\'s not wind.',"And it's not wind."),('j5','TINY','small, worried','Bug? My mom... You heard her. Did she sound mad?','Bug? My mom. You heard her. Did she sound mad?')]
for n,sp,st,tx,chk in T:
    best=None
    for k in (0,1,2,4,5):
        torch.manual_seed(5000+k*31); x=m.generate(text=f"({st}){tx}",reference_wav_path=REF[sp],cfg_value=[2.0,2.3,1.8,2.0,2.4,2.1][k],inference_timesteps=8,max_len=int((len(tx.split())*.62+3)*6.2)); x=trim(np.asarray(x,dtype=np.float32).squeeze()); r=check(x,chk); print('TRY',n,k,round(r[0],2),round(r[3],2),r[2],flush=True)
        if best is None or r[0]>best[0]: best=(r[0],x,r)
        if r[0]>.97: break
    sc,x,r=best; sf.write(f'{S}vo/{n}.wav',x,SR); json.dump(dict(words=r[1],dur=r[3],score=sc,hyp=r[2],sp=sp,text=D[n]['text']),open(f'{S}vo/{n}.json','w')); print('KEEP',n,round(sc,2),flush=True)
print('RETAKEDONE')
