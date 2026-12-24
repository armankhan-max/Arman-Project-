"""put the emotional takes (voe) into the old line timing: every sentence starts where it did. -> vof2/<id>.wav, report"""
import json,os,subprocess,numpy as np,soundfile as sf,sys
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=json.load(open(F+'/vof_v1.json' if os.path.exists(F+'/vof_v1.json') else F+'/vof/lines.json')); P=json.load(open(F+'/notes/pauses.json')); os.makedirs(F+'/vof2',exist_ok=True)
N={l['id']:l for l in json.load(open(F+'/voe/lines.json'))}; ENV={}; worst=[]
def sent(ws):
    o=[[]]
    for i,w in enumerate(ws):
        o[-1].append(i)
        if w[0][-1] in '.?!' and i<len(ws)-1: o.append([])
    return o
def tempo(x,sr,t):
    if abs(t-1)<.012: return x
    p=F+f'/vof2/_{os.getpid()}'; sf.write(p+'a.wav',x,sr,subtype='FLOAT'); subprocess.run(['ffmpeg','-v','error','-y','-i',p+'a.wav','-af',f'rubberband=tempo={t:.4f}:transients=smooth:formant=preserved:pitchq=quality:window=standard',p+'b.wav'],check=True); return sf.read(p+'b.wav')[0]
for l in O:
    i=l['id']
    if i not in N: continue
    n=N[i]; x,sr=sf.read(f'{F}/voe/{i}.wav'); x=x if x.ndim==1 else x[:,0]; ow,nw=l['words'],n['words']
    if len(ow)!=len(nw): print('word count',i,len(ow),len(nw)); continue
    S=sent(ow); room=l['dur']+min(.55*P.get(i,.4),.7); ax=np.abs(x); cut=[0]
    for a,b in zip(S,S[1:]):   # quietest point between two sentences
        t0,t1=nw[a[-1]][2],nw[b[0]][1]; t0,t1=max(cut[-1]/sr+.05,min(t0,t1)-.12),max(t0,t1)+.12; t1=min(len(x)/sr,max(t1,t0+.1)); t0=min(t0,t1-.06); k=int(.02*sr); i0=int(t0*sr); seg=np.convolve(ax[i0:int(t1*sr)],np.ones(k)/k,'same'); cut.append(i0+int(seg.argmin()))
    cut.append(len(x)); y=np.zeros(int((room+.6)*sr)); cur=0.; T=[]
    for j,s in enumerate(S):
        g=x[cut[j]:cut[j+1]]; q=np.where(np.abs(g)>.012)[0]
        if len(q): g=g[max(0,q[0]-int(.02*sr)):q[-1]+int(.06*sr)]
        os_=max(0,ow[s[0]][1]-.02); end=(ow[S[j+1][0]][1]-.10) if j+1<len(S) else room; st=max(os_,cur+(.10 if j else 0)); L=len(g)/sr; slot=max(.25,end-st); t=min(1.2,max(1.,L/slot)) if L>slot else max(.94,min(1.,L/(max(.3,ow[s[-1]][2]-ow[s[0]][1]))))
        g=tempo(g,sr,t); f=int(.008*sr); g=g.copy(); g[:f]*=np.linspace(0,1,f); g[-f:]*=np.linspace(1,0,f); a=int(st*sr); g=g[:len(y)-a]; y[a:a+len(g)]+=g; cur=st+len(g)/sr; T.append((round(t,2),round(st-os_,2)))
    e=np.where(np.abs(y)>1e-4)[0][-1]+1; y=y[:max(e,int(l['dur']*sr))]; sf.write(f'{F}/vof2/{i}.wav',y,sr,subtype='PCM_24'); worst.append((round(cur-l['dur'],2),i,T))
    n_=int(np.ceil(l['dur']*24)); import scipy.signal as ss
    b=ss.sosfiltfilt(ss.butter(3,[180,3800],'bp',fs=sr,output='sos'),y); r=np.array([np.sqrt((b[int(k*sr/24):int((k+1)*sr/24)]**2).mean()+1e-12) if int(k*sr/24)<len(b)-9 else 0 for k in range(n_)]); r=np.clip(r/np.percentile(r,92),0,1)**.7; r[r<.12]=0; ENV[i]=[round(float(v),2) for v in r]
json.dump(ENV,open(F+'/vof2/env.json','w')); print(len(worst),'fitted'); print('late starts',[(i,max(d for _,d in T)) for _,i,T in worst if max(d for _,d in T)>.45]); print('overrun',[w[:2] for w in worst if w[0]>.5])
