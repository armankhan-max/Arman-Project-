"""python retime.py blinkN : English voice without pauses inside a sentence, same length as the finished picture.
The voice is tightened, then read a touch slower (at most 9 percent) so every line still meets its picture. Writes vo/fixed.wav, build/retime.json"""
import json,sys,os,subprocess,numpy as np,soundfile as sf
from scipy.optimize import lsq_linear
N=sys.argv[1]; F=f'/root/glassgirl/films/{N}/'; K=F+'old/before_tight/'
L0=json.load(open(K+'lines.json')); cut=json.load(open(F+'notes/tight_cuts.json')); x,sr=sf.read(K+'clean.wav'); dur=len(x)/sr
g=lambda t:t-sum(max(0,min(t,b)-a) for a,b in cut); y=x; n=sr//100
for a,b in reversed(cut):
    i,j=int(a*sr),int(b*sr); u=np.linspace(0,1,n); y=np.concatenate([y[:i],y[i:i+n]*(1-u)+y[j:j+n]*u,y[j+n:]])
# real silences of the tight voice; a chunk is a run of lines between two of them
e=np.sqrt(np.convolve(y*y,np.ones(960)/960,'same')[::480]+1e-12); q=20*np.log10(e/np.percentile(e,95))<-34; S=[]; i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]: j+=1
    if j-i>=9: S.append((i/100,j/100))
    i=max(j,i+1)
B=[]      # boundary silence for every line start
T=len(y)/sr; starts=[(l['id'],l['at'],g(l['at']),l['spk']) for l in L0]; C=[]
for k,(i,at,t,sp) in enumerate(starts):
    if k==0: a=S[0][1] if S and S[0][0]<.05 else 0.; C.append([a,at-t+a if a else at,i,sp]); continue
    c=[s for s in S if abs((s[0]+s[1])/2-t)<.28]
    if not c: continue            # no silence here: stays one chunk with the line before
    s=min(c,key=lambda s:abs(s[1]-t))
    if s[1]<=C[-1][0]+.15: continue     # same silence as the line before
    C[-1].append(s[0]); C.append([s[1],None,i,sp])
e_=[s for s in S if s[1]>T-.06]; C[-1].append(e_[0][0] if e_ else T)
inv=lambda u:(lambda: u+sum((b-a) for a,b in cut if g(a)<=u-1e-4))()   # tight time -> picture time
ch=[dict(a=max(0,c[0]-.03),b=min(T,c[4]+.05),id=c[2],spk=c[3],at=inv(c[0])-.03) for c in C]; n_=len(ch); D=np.array([c['b']-c['a'] for c in ch]); at=np.array([c['at'] for c in ch])
# unknown: rate r_i (1..1.09) and gap after each chunk
Gmin,Gpref=.10,.26; A=[]; z=[]; M=2*n_
def start(i): v=np.zeros(M); v[:i]=D[:i]; v[n_:n_+i]=1; return v
s0=at[0]
for i in range(n_):
    w=3. if ch[i]['spk']!='NARR' else 1.6
    A.append(start(i)*w); z.append((at[i]-s0)*w)
    v=np.zeros(M); v[i]=1; A.append(v*3.*np.sqrt(D[i])); z.append(1.02*3.*np.sqrt(D[i]))
    v=np.zeros(M); v[n_+i]=1; A.append(v*2.2); z.append(Gpref*2.2)
r=lsq_linear(np.array(A),np.array(z),bounds=(np.r_[np.full(n_,.97),np.full(n_,Gmin)],np.r_[np.full(n_,1.09),np.full(n_,3.)])).x; R,G=r[:n_],r[n_:]; out=np.zeros(int(dur*sr)+sr); st=s0; drift=[]; W=[]
for i,c in enumerate(ch):
    p=f'/tmp/rt_{N}_{i}.wav'; sf.write(p,y[int(c['a']*sr):int(c['b']*sr)],sr,subtype='FLOAT')
    o=subprocess.run(['ffmpeg','-v','error','-i',p,'-af',f'rubberband=tempo={1/R[i]:.5f}:transients=smooth:formant=preserved:pitchq=quality:window=long' if abs(R[i]-1)>.004 else 'anull','-ar',str(sr),'-f','f32le','-'],capture_output=True); w=np.frombuffer(o.stdout,'f4').copy(); os.remove(p); assert len(w)>100,o.stderr
    f=int(.012*sr); w[:f]*=np.linspace(0,1,f); w[-f:]*=np.linspace(1,0,f); k=max(0,int(st*sr)); w=w[:len(out)-k]; out[k:k+len(w)]+=w; drift.append(st-at[i]); W.append((c['id'],round(st,2),round(R[i],3),round(G[i],2))); st+=D[i]*R[i]+G[i]
end=(k+len(w))/sr; sf.write(F+'vo/fixed.wav',out[:int((dur+.45)*sr)],sr); d=np.array(drift)
json.dump(W,open(F+'build/retime.json','w')); print(N,'chunks',n_,'len',round(dur,2),'voice ends',round(end,2),'| drift max',round(abs(d).max(),2),'mean',round(abs(d).mean(),2),'| rate mean',round((R*D).sum()/D.sum(),3),'max',round(R.max(),3),'| gaps >.6:',[(w[0],w[3]) for w in W[:-1] if w[3]>.6])
