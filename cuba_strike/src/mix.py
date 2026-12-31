# voice + ducked music bed -> audio.wav, plus captions_en.srt and chapters
import os,re,subprocess,numpy as np,soundfile as sf
import render as R
S=os.environ['WORK'];SR=48000;T=R.load();end=T[-1]['t']+T[-1]['d'];N=int(end*SR)+SR//4
def dec(f):
    o=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;return np.frombuffer(o,np.float32).copy()
v=np.zeros(N,np.float32);al=open(os.devnull)
for s in T:
    if s['f']:
        a=dec(s['f']);i=int((s['f0']/R.FPS+.12)*SR);a=a[:N-i];v[i:i+len(a)]+=a
v*=.12/np.sqrt(np.mean(v[np.abs(v)>.01]**2))
env=np.abs(v);k=SR//50;e=env[:N//k*k].reshape(-1,k).max(1)>.02
g=np.zeros(len(e));x=0.
for i,b in enumerate(e): x+= (1-x)*.25 if b else (0-x)*.025;g[i]=x
g=np.interp(np.arange(N),np.arange(len(g))*k,g).astype(np.float32)
CH=[];[CH.append((s['ch'],s['t'])) for s in T if not CH or CH[-1][0]!=s['ch']]
TR=['Long_Note_Two','Half_Mystery','I_Can_Feel_it_Coming','Crypto','Rising_Tide','Twisting','Half_Mystery','Stay_the_Course','Hitman','Long_Note_Two'];TR[8]='I_Can_Feel_it_Coming'
m=np.zeros(N,np.float32);X=2*SR
for j,(c,t) in enumerate(CH):
    a=dec(f'{S}/{TR[j]}.mp3');a*=.1/np.sqrt(np.mean(a**2)+1e-9);i0=max(0,int(t*SR)-X//2);i1=min(N,(int(CH[j+1][1]*SR)+X//2) if j+1<len(CH) else N);n=i1-i0
    if len(a)<n:   # loop with crossfade
        o=np.zeros(n+len(a),np.float32);p=0;f=np.linspace(0,1,X,dtype=np.float32);b=a.copy();b[:X]*=f;b[-X:]*=f[::-1]
        while p<n: q=min(len(b),len(o)-p);o[p:p+q]+=b[:q];p+=len(b)-X
        a=o
    a=a[:n].copy();f=np.linspace(0,1,X,dtype=np.float32);a[:X]*=f;a[-X:]*=f[::-1];m[i0:i1]+=a
mix=v+m*(.42*(1-g)+.13*g);mix[-SR*3:]*=np.linspace(1,0,SR*3);sf.write(S+'/mix.wav',mix,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i',S+'/mix.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2','-c:a','aac','-b:a','128k',S+'/audio.m4a'],check=True)
def ts(t): return f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t%1*1000):03d}'
o=[];n=0
for s in T:
    if not s['n']: continue
    w=s['n'].split();c=[];l=''
    for q in w:
        if len(l)+len(q)>78: c.append(l);l=''
        l=(l+' '+q).strip()
    c.append(l);tot=sum(map(len,c));t=s['t']+.12;D=s['d']-R.GAP
    if s['k']=='X': D-=1.6
    if s['k']=='E': D-=3
    for l in c: n+=1;d=D*len(l)/tot;o.append(f'{n}\n{ts(t)} --> {ts(t+d)}\n{l}\n');t+=d
open(R.HERE+'/../captions_en.srt','w').write('\n'.join(o))
open(S+'/chapters.txt','w').write('\n'.join(f'{int(t//60):02d}:{int(t%60):02d} {c.title()}' for c,t in CH));print(end)
