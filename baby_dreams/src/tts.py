import sys,os,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
from story import S
W=os.environ['VIDEO_WORK'];SR=24000
# speaker: ([(voice,weight)], speed, pitch-ratio, lang)
V={'N':([('bm_george',.65),('bm_lewis',.35)],.93,1.0,'en-gb'),
'M':([('bf_lily',.5),('af_heart',.5)],.80,1.42,'en-gb'),
'G':([('bf_emma',.5),('af_heart',.5)],.74,1.40,'en-gb'),
'B1':([('af_sky',1)],.84,1.38,'en-us'),'B2':([('bf_alice',1)],.82,1.36,'en-gb'),
'B3':([('af_bella',1)],.84,1.40,'en-us'),'B4':([('bf_isabella',1)],.80,1.34,'en-gb'),
'Y':([('bf_lily',.5),('am_puck',.5)],.90,1.20,'en-gb'),'J':([('af_nova',.5),('bf_emma',.5)],.96,1.16,'en-gb'),
'E':([('bf_emma',1)],.92,1.0,'en-gb'),'R':([('bf_isabella',.6),('af_nicole',.1),('bf_emma',.3)],.80,.94,'en-gb'),
'U':([('bf_alice',1)],.94,1.0,'en-gb'),'V':([('bm_daniel',1)],.86,.96,'en-gb'),
'BR':([('am_fenrir',1)],.82,.93,'en-us'),'T':([('bm_fable',.5),('am_onyx',.5)],.84,.95,'en-gb')}
D5,B4,A4,G4,Fs,E4,D4=587.33,493.88,440,392,369.99,329.63,293.66
P1=[(D4,1),(G4,1),(A4,1),(B4,2),(D5,1),(B4,1.6),(A4,3)]
P2=[(D4,1),(G4,1),(A4,1),(B4,2),(A4,1),(Fs,1.4),(G4,3.6)]
HUM={'HM':(P1,.36,1,'af_heart',1.35),'HY':(P1,.27,.5,'am_puck',1.18),'HT':(P1+P2,.46,.25,'am_onyx',1),
 'HR':(P2,.5,.5,'bf_emma',1),'HL':(P1,.44,.5,'bf_emma',1)}
def hum(k,key):
    import pyworld as pw
    notes,beat,octv,voice,fr=HUM[key]
    a,_=k.create("Mmmmmmmmmmm, hmmmmmmmm.",voice=voice,speed=.6,lang='en-us');a=a.astype(float)
    f0,t=pw.harvest(a,SR);sp=pw.cheaptrick(a,f0,t,SR);ap=pw.d4c(a,f0,t,SR)
    e=np.log(sp.sum(1)+1e-12);good=np.where((f0>0)&(e>np.percentile(e,65)))[0]
    msp=np.exp(np.log(sp[good]).mean(0));map_=ap[good].mean(0)
    if fr!=1:
        n=len(msp);x=np.arange(n)/fr;msp=np.interp(x,np.arange(n),msp);map_=np.interp(x,np.arange(n),map_)
    fz=[];am=[]
    for i,(f,b) in enumerate(notes):
        n=int(b*beat/.005);u=np.arange(n)*.005
        prev=notes[i-1][0] if i else f*.94
        g=np.minimum(1,u/.09);g=g*g*(3-2*g);cur=np.exp(np.log(prev)*(1-g)+np.log(f)*g)*octv
        vib=1+.010*np.sin(2*np.pi*5.1*u)*np.clip((u-.25)/.4,0,1);fz.append(cur*vib)
        env=np.minimum(1,.45+u/.12)*np.clip((n*.005-u)/.10,.35 if i<len(notes)-1 else 0,1);am.append(env)
    f=np.concatenate(fz);am=np.convolve(np.concatenate(am),np.ones(9)/9,'same');n=len(f)
    rng=np.random.default_rng(1);wob=np.exp(np.convolve(rng.normal(0,.5,n),np.ones(20)/20,'same'))[:,None]
    y=pw.synthesize(np.ascontiguousarray(f),np.ascontiguousarray(msp[None]*(am[:,None]**2)*wob),np.ascontiguousarray(np.repeat(np.clip(map_[None],0,1),n,0)),SR)
    return y/np.abs(y).max()*.5
def trim(a):
    m=np.abs(a)>.008;i=np.where(m)[0];return a[max(0,i[0]-480):i[-1]+1400]
def main(p,n,only):
    from kokoro_onnx import Kokoro
    import onnxruntime as ort
    o=ort.SessionOptions();o.intra_op_num_threads=1
    k=Kokoro.from_session(ort.InferenceSession(f'{W}/tts/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),f'{W}/tts/voices-v1.0.bin')
    os.makedirs(f'{W}/build/vo',exist_ok=True)
    items=[s for s in S if s[1]!='X' and (not only or s[0] in only)]
    items=sorted(items,key=lambda s:-len(s[2]))[p::n]
    for id,sp,text,_ in items:
        if sp in HUM:y=hum(k,sp)
        else:
            vs,spd,pr,lang=V[sp];st=sum(k.get_voice_style(v)*w for v,w in vs)
            y,_=k.create(text,voice=st,speed=spd/pr if pr>1 else spd,lang=lang);y=trim(y)
            if pr!=1:y=resample_poly(y,100,int(round(100*pr)))
            y=y/np.sqrt(np.mean(y[np.abs(y)>.02]**2))*.11
        if sp in('T','HT'):
            y=sosfilt(butter(3,[260,3400],'band',fs=SR,output='sos'),y);y=np.tanh(y*2.4)*.35
            y=y+np.random.default_rng(0).normal(0,.004,len(y))
        f=240;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
        sf.write(f'{W}/build/vo/{id}.wav',np.clip(y,-.98,.98),SR)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3:])
