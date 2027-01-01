"""python dubjoin.py LANG : puts the spoken groups on the film's time, no holes inside a sentence; writes blinkN/vo/dub_LANG.wav
Every group may be read up to 12 percent faster or 10 percent slower and may start a little before or after its picture."""
import sys,json,subprocess,os,numpy as np,soundfile as sf
from scipy.optimize import lsq_linear
sys.argv=[sys.argv[0]]+sys.argv[1:]; l=sys.argv[1]; R='/root/glassgirl/films/'; sr=48000
T=[x.split('|',1)[0] for x in open(f'{R}dub/tx/{l}.txt').read().splitlines()]; rep=[]
def ld(p,r=1.):
    f=f'rubberband=tempo={1/r:.5f}:transients=smooth:formant=preserved:pitchq=quality' if abs(r-1)>.006 else 'anull'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',f,'-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True).stdout,'f4').copy()
def rms(x): e=np.convolve(x*x,np.ones(960)/960,'same')[::480]; return np.sqrt(e[e>np.percentile(e,95)*1e-3].mean())
for n in ([int(c) for c in sys.argv[2]] if len(sys.argv)>2 else range(1,8)):
    ks=[k for k in T if k[0]==str(n)]; L=json.load(open(f'{R}blink{n}/vo/lines.json')); A={d['id']:d['at'] for d in L}; dur=sf.info(f'{R}blink{n}/vo/clean.wav').duration
    F=[f'{R}dub/raw/{l}/{k}.wav' for k in ks]; D=np.array([sf.info(f).duration for f in F]); at=np.array([A[k[1:]] for k in ks]); m=len(ks); M=2*m; a=[]; z=[]; s0=at[0]
    st=lambda i:np.r_[D[:i],np.zeros(m-i),np.ones(i),np.zeros(m-i)]
    for i in range(m):
        a.append(st(i)*1.3); z.append((at[i]-s0)*1.3)
        v=np.zeros(M); v[i]=1; w=3.2*np.sqrt(D[i]); a.append(v*w); z.append(w); v=np.zeros(M); v[m+i]=1; a.append(v*1.8); z.append(.32*1.8)
    a.append(st(m-1)*4+np.r_[np.zeros(m-1),D[-1],np.zeros(m)]*4); z.append((dur-.12-s0)*4) if 0 else z.append(min((dur-.12-s0),(at[-1]-s0)+D[-1]*1.05)*4)
    x=lsq_linear(np.array(a),np.array(z),bounds=(np.r_[np.full(m,.87),np.full(m,.14)],np.r_[np.full(m,1.11),np.full(m,3.)])).x; r,g=x[:m],x[m:]
    out=np.zeros(int((dur+.45)*sr)); t=s0; dr=[]
    for i in range(m):
        y=ld(F[i],r[i]); y*=.148/rms(y); f=int(.008*sr); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); k=int(t*sr); y=y[:max(0,len(out)-k)]; out[k:k+len(y)]+=y; dr.append(t-at[i]); e=k+len(y); t+=D[i]*r[i]+g[i]
    pk=np.abs(out).max(); out=np.tanh(out/.9)*.9 if pk>.9 else out; sf.write(f'{R}blink{n}/vo/dub_{l}.wav',out.astype('f4'),sr); dr=np.array(dr)
    print(l,n,f'drift max {abs(dr).max():.2f} at {ks[int(abs(dr).argmax())]} mean {abs(dr).mean():.2f} | rate {r.min():.2f}-{r.max():.2f} | end {e/sr:.1f}/{dur:.1f} | gaps>.9 {[(k,round(float(v),1)) for k,v in zip(ks[:-1],g[:-1]) if v>.9]}')
