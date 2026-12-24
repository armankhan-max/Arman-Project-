"""Nora's lullaby: sung vowel synthesis + pads/choir/piano, timed to the script. writes music/nora_d.wav, nora_i.wav, nora_ipad.wav, nora_k.wav"""
import sys,os,json,numpy as np,soundfile as sf,scipy.signal as ss
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,W+'/anim')
SR=48000; rng=np.random.default_rng(5)
MEL=[(60,1),(65,1.5),(67,.5),(69,2),(65,1),(70,1.5),(69,.5),(67,1),(69,3),(60,1),(65,1.5),(67,.5),(69,1.5),(72,1.5),(70,1),(69,1),(67,1),(65,3)]
CH=[(53,57,60,65),(50,57,62,65),(46,58,62,65),(53,57,60,65),(53,57,60,65),(50,57,62,69),(48,55,58,64),(53,57,60,65)]
FORM=dict(hum=[(280,60,1.),(900,140,.10),(2300,250,.02)],ou=[(340,70,1.),(780,100,.32),(2350,220,.05),(3300,300,.02)],ah=[(720,90,1.),(1180,110,.62),(2750,180,.22),(3500,240,.14)])
def f0curve(bpm,rep,tr=0,vib=1.,seed=0,flat=0.):
    r=np.random.default_rng(seed); b=60/bpm; T=sum(d for _,d in MEL)*b*rep; n=int(T*SR); t=np.arange(n)/SR; m=np.zeros(n); amp=np.zeros(n); p=0; prev=None
    N=MEL*rep
    for i,(k,d) in enumerate(N):
        a,e=int(p*SR),min(n,int((p+d*b)*SR)); L=e-a; u=np.arange(L)/SR; g=.07 if prev is not None else .02; s=np.clip(u/g,0,1); s=s*s*(3-2*s); k0=prev if prev is not None else k-1.2; m[a:e]=k0+(k-k0)*s; von=np.clip((u-.35)/.5,0,1); m[a:e]+=vib*von*.28*np.sin(2*np.pi*(5.2+.3*r.uniform(-1,1))*u+r.uniform(0,6)); 
        end=(i%9==8); env=np.minimum(1,u/.09)*(1-.25*np.clip(u/(d*b),0,1)); tail=.45 if end else .05; env*=np.clip((d*b-u)/tail,0 if end else .55,1); amp[a:e]=env*(.8+.2*min(1,d/2)); prev=k; p+=d*b
        if end: prev=None
    w=np.cumsum(r.normal(size=n//480+2)); w=(w-np.convolve(w,np.ones(40)/40,'same'))*.02; m+=np.interp(np.arange(n)/480,np.arange(len(w)),w)+flat
    k=int(.02*SR); amp=np.convolve(amp,np.ones(k)/k,'same'); return 440*2**((m+tr-69)/12),amp
def sing(bpm,rep,vow='ou',tr=0,seed=0,breath=.02,vib=1.,flat=0.):
    f,amp=f0curve(bpm,rep,tr,vib,seed,flat); ph=2*np.pi*np.cumsum(f)/SR; y=np.zeros(len(f)); r=np.random.default_rng(seed+9)
    for h in range(1,26):
        fh=f*h; ok=fh<9000; g=sum(A/np.sqrt(1+((fh-c)/bw)**2) for c,bw,A in FORM[vow]); y+=ok*g*h**-1.15*np.sin(h*ph+r.uniform(0,6)*.2)
    nz=ss.sosfilt(ss.butter(2,[700,5200],'band',fs=SR,output='sos'),r.normal(size=len(y))); y=y/np.abs(y).max()*amp**1.3+breath*nz*np.sqrt(amp)
    return y
def verb(x,d=2.4,m=.35,c=4200,seed=1):
    r=np.random.default_rng(seed); n=int(d*SR); o=[]
    for ch in range(2): ir=ss.sosfilt(ss.butter(1,[180,c],'band',fs=SR,output='sos'),r.normal(size=n))*np.exp(-np.arange(n)/SR*6.2/d); ir[:int(.018*SR)]=0; ir/=np.sqrt((ir**2).sum()); y=x if x.ndim==1 else x[:,ch]; o.append(np.concatenate([y,np.zeros(n)])+m*ss.fftconvolve(np.concatenate([y,np.zeros(n)]),ir)[:len(y)+n])
    return np.stack(o,1)
def pad(bpm,rep,bright=1.,seed=3):
    b=60/bpm*3; n=int(b*8*rep*SR); y=np.zeros((n,2)); r=np.random.default_rng(seed)
    for i in range(8*rep):
        for k in CH[i%8]+(CH[i%8][0]-12,CH[i%8][2]+12):
            a=int(i*b*SR); L=min(n-a,int((b+.7)*SR)); 
            if L<100: continue
            u=np.arange(L)/SR; env=np.minimum(1,u/.55)*np.clip((b+.7-u)/.7,0,1); f=440*2**((k-69)/12)
            for ch in range(2):
                for dt in(-.05,.06): ff=f*2**((dt+r.uniform(-.02,.02))/12); p=2*np.pi*ff*u+r.uniform(0,6); y[a:a+L,ch]+=env*sum(np.sin(h*p+.4*np.sin(5*u))*bright**(h-1)/h**1.7 for h in range(1,7))*.05
    return y
def piano(bpm,rep,patt=(0,1,2,3,2,1),seed=4):
    b=60/bpm; n=int(b*24*rep*SR)+SR*3; y=np.zeros((n,2)); r=np.random.default_rng(seed)
    for i in range(8*rep):
        for j,q in enumerate(patt):
            k=CH[i%8][q]; a=int((i*3+j*.5)*b*SR+r.uniform(0,.012)*SR); u=np.arange(int(2.4*SR))/SR; f=440*2**((k-69)/12); v=(1. if j==0 else .62)*r.uniform(.85,1.05)
            x=v*sum(np.sin(2*np.pi*f*h*(1+.0003*h*h)*u)*np.exp(-u*(1.1+.55*h))/h**1.4 for h in range(1,8))*np.minimum(1,u/.004); pn=.5+(k-58)/60; y[a:a+len(u),0]+=x*(1-pn)*.2; y[a:a+len(u),1]+=x*pn*.2
    return y
def add(a,b,g=1.): 
    n=max(len(a),len(b)); o=np.zeros((n,2)); o[:len(a)]+=a; o[:len(b)]+=b*g; return o
def norm(x,pk=.7): return (x/np.abs(x).max()*pk).astype('float32')
def main():
    from stage import when
    BPM=66
    sf.write(W+'/music/nora_d.wav',norm(verb(sing(BPM,1,'hum',seed=1),2.,.28)),SR)
    v=sing(BPM,3,'ou',seed=2,breath=.03); T0=when('i19:chanter'); sf.write(W+'/music/nora_i.wav',norm(verb(v,2.2,.30),.6),SR)
    # the light rises: strings + choir join the same song, then stop dead
    a,b=when('i20:lumiere')-T0,when('j01:arrete')-T0; P=add(pad(BPM,3,1.05),piano(BPM,3),1.1)
    for s_,(tr,fl) in enumerate(((0,.05),(0,-.06),(-12,.04),(12,.0),(-5,.03))): 
        if tr==-5: continue
        P=add(P,verb(sing(BPM,3,'ah',tr=tr,seed=20+s_,vib=.8,flat=fl),2.6,.5),.30 if tr!=12 else .13)
    t=np.arange(len(P))/SR; e=np.clip((t-a)/max(2,(b-a)*.8),0,1)**1.3*(t<b); e=np.convolve(e,np.ones(1200)/1200,'same'); P=P*e[:,None]; sf.write(W+'/music/nora_ipad.wav',norm(P[:int((b+2.5)*SR)],.8),SR)
    B2=84; K=add(pad(B2,3,1.1),piano(B2,3),1.); K=add(K,verb(sing(B2,3,'ah',seed=3,breath=.02),2.6,.42),1.15)
    for s_,(tr,fl) in enumerate(((0,.05),(0,-.05),(-12,.03),(-12,-.04),(12,.02))): K=add(K,verb(sing(B2,3,'ah',tr=tr,seed=40+s_,vib=.8,flat=fl),3.,.6),.26 if tr!=12 else .1)
    lp=K; sf.write(W+'/music/nora_k.wav',norm(lp,.85),SR); print('ok',a,b,len(K)/SR)
main()
