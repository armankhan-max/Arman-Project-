"""python dubgen.py LANG [keys] : speaks films/dub/tx/LANG.txt, one wav per line group into films/dub/raw/LANG/ ; keeps to the time each group has in the film"""
import torch,time,sys,json,os,re,subprocess,soundfile as sf,numpy as np
from transformers import AutoModel
R='/root/glassgirl/films/'; S='/tmp/claude-0/s/506201262042/scratchpad/dub/'; l=sys.argv[1]; torch.set_num_threads(int(os.environ.get('TH','2')))
T=[x.split('|',1) for x in open(f'{R}dub/tx/{l}.txt').read().splitlines()]; O=f'{R}dub/raw/{l}/'; os.makedirs(O,exist_ok=True)
V=json.load(open(R+'dub/voices.json'))[l]
def slots():
    A={}; 
    for n in range(1,8):
        L=json.load(open(f'{R}blink{n}/vo/lines.json')); at={d['id']:d['at'] for d in L}; end=sf.info(f'{R}blink{n}/vo/clean.wav').duration; ks=[k for k,_ in T if k[0]==str(n)]
        for i,k in enumerate(ks): a=at[k[1:]]; b=at[ks[i+1][1:]] if i+1<len(ks) else end+.35; A[k]=(a,b-a)
    return A
SL=slots()
def trim(x,sr):
    h=sr//100; e=np.sqrt(np.convolve(x*x,np.ones(2*h)/(2*h),'same')[::h]+1e-12); q=e>np.percentile(e,95)*10**(-34/20); i=np.nonzero(q)[0]; a=max(0,i[0]*h-int(.02*sr)); b=min(len(x),i[-1]*h+int(.07*sr)); x=x[a:b]; q=q[a//h:b//h+1]
    o=[]; i=0; P=[]
    while i<len(q):       # no long silences inside a group
        j=i
        while j<len(q) and not q[j]: j+=1
        if (j-i)/100>.42: P.append((i*h+int(.17*sr),j*h-int(.15*sr)))
        i=max(j,i+1)
    n=sr//100
    for a,b in reversed(P):
        if b-a>n: u=np.linspace(0,1,n); x=np.concatenate([x[:a],x[a:a+n]*(1-u)+x[b:b+n]*u,x[b+n:]]) if b+n<len(x) else x
    return x.astype('float32')
if __name__=='__main__':
    m=AutoModel.from_pretrained("Zyphra/ZONOS3-Mini-hf",trust_remote_code=True,dtype=torch.bfloat16).eval(); kw={}
    if 'voice' in V: kw=dict(voice=V['voice'],speaker_mode=V.get('mode','reference'))
    else: w,sr=sf.read(S+V['ref'],dtype='float32'); kw=dict(speaker_embedding=m.embed_speaker(torch.tensor(w)[None],sr))
    only=sys.argv[2].split(',') if len(sys.argv)>2 else None; seed0=int(os.environ.get('SEED','0')); t00=time.time(); tot=0
    for n,(k,t) in enumerate(T):
        p=f'{O}{k}.wav'
        if only and k not in only or (not only and os.path.exists(p)): continue
        slot=SL[k][1]; by=len(t.encode()); best=None; cv=None
        for a in range(3):
            o=m.generate(t,language=l,seed=seed0*100+n+a*1000,condition_values=cv,max_new_frames=int(15*(slot*2+4)),**kw); sr=o.sampling_rate; x=trim(o.waveform.numpy(),sr); d=len(x)/sr; over=d/(slot-.10); c=max(0,over-1.12)*3+max(0,.86-over)
            if best is None or c<best[0]: best=(c,x,d,a)
            if .76<=over<=1.2: break
            nat=d if a==0 else nat
            r=by/d; tgt=by/max(.5,slot-.14); cv=dict(speaking_rate=float(min(tgt*(1.04+.04*a if over>1 else .97),by/nat*1.13)))      # never much faster than natural: the last word gets lost
        sf.write(p,best[1],sr); tot+=best[2]; print(k,f'slot {slot:.2f} dur {best[2]:.2f} x{best[2]/(slot-.1):.2f} tries {a+1}',flush=True)
    print('DONE',l,round(tot),'s speech in',round(time.time()-t00),flush=True)
