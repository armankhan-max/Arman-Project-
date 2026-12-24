import numpy as np,soundfile as sf,pyworld as pw
x,sr=sf.read('vo/pizza_12_1.wav');f0,t=pw.harvest(x,sr,f0_floor=90,f0_ceil=700);sp=pw.cheaptrick(x,f0,t,sr);ap=pw.d4c(x,f0,t,sr)
a,b=int(1.27/.005),int(1.62/.005)          # steady open "aah"
def mk(d,shape,seed,out):
    r=np.random.default_rng(seed);n=int(d/.005);u=np.arange(n)/n;src=a+(b-a)*(.5-.5*np.cos(u*np.pi*3))
    i=np.clip(src.astype(int),a,b);S=sp[i].copy();A=ap[i].copy();k=np.arange(S.shape[1]);S=np.array([np.interp(k/1.1,k,s) for s in S])   # smaller head
    tm=np.arange(n)*.005;F=np.interp(u,*shape)*(1+.022*np.sin(2*np.pi*6.3*tm)*np.clip(tm/.3,0,1)+.008*np.convolve(r.standard_normal(n),np.ones(4)/4,'same'))
    A=np.clip(A+.05+.12*u[:,None],0,1);y=pw.synthesize(F.astype(float),np.ascontiguousarray(S),np.ascontiguousarray(A),sr);y/=np.abs(y).max();y=np.tanh(y*2.2)
    e=np.interp(np.arange(len(y))/len(y),[0,.04,.6,.9,1],[0,1,1,.65,0]);sf.write(out,y*e*.8,sr);print(out,len(y)/sr)
mk(1.75,([0,.12,.45,1],[470,690,730,520]),1,'vo/bed1_05_5.wav')
mk(1.5,([0,.1,.5,1],[520,760,790,600]),2,'vo/pizza_12_5.wav')
