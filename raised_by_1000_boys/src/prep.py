import glob,os,json,numpy as np,soundfile as sf
S='./work/'; os.makedirs(S+'vt',exist_ok=True); n=0; bad=[]
for f in sorted(glob.glob(S+'vo/*.wav')):
    k=os.path.basename(f)[:-4]; x,sr=sf.read(f,dtype='float32'); h=sr//100; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); on=np.where(e>max(.004,np.percentile(e,95)*.04))[0]
    a=max(0,on[0]*h-int(.04*sr)); b=min(len(x),on[-1]*h+int(.11*sr)); y=x[a:b]
    # squeeze dead air longer than 0.95 s inside a take
    e2=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1)); on2=np.where(e2>max(.004,np.percentile(e,95)*.04))[0]; cuts=[(on2[i]*h+int(.45*sr),on2[i+1]*h-int(.45*sr)) for i in range(len(on2)-1) if (on2[i+1]-on2[i])*.01>.95] if k not in('g12','j4','i14') else []
    J=None; jf=f[:-4]+'.json'
    if os.path.exists(jf): J=json.load(open(jf)); J['words']=[[w,max(0,s-a/sr),max(0,t-a/sr)] for w,s,t in J['words']]
    for p,q in reversed(cuts):
        if q>p:
            y=np.concatenate([y[:p],y[q:]]); d=(q-p)/sr
            if J: J['words']=[[w,s-d if s>q/sr else s,t-d if t>q/sr else t] for w,s,t in J['words']]
    sf.write(S+f'vt/{k}.wav',y,sr); n+=1
    if J: json.dump(J,open(S+f'vt/{k}.json','w'))
print(n)
