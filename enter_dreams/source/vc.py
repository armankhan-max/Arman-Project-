"""pick best take -> clean -> pace -> character FX -> voc/<id>.wav (24k mono)"""
import json,os,re,subprocess,sys,numpy as np,soundfile as sf
from scipy import signal
L=json.load(open('lines.json'));R=json.load(open('qc.json'));os.makedirs('voc',exist_ok=True)
FORCE=json.load(open('force.json')) if os.path.exists('force.json') else {}
SR=24000;st=json.load(open('vcstate.json')) if os.path.exists('vcstate.json') else {}
TEMPO={'N':1.08,'YOU':1.05,'MAX':1.07,'DAD':1.05,'DEREK':1.03,'DOG':1.05,'CRANE':1.06,'LITTLE':1.0,'MONSTER':.9,'DOC':1.08,'MOM':1.04,'MIA':1.}
PITCH={'YOU':1.13,'MAX':1.16,'DEREK':1.1,'LITTLE':1.24,'MIA':1.12,'DOG':1.1}
LV={'N':.118,'MONSTER':.1,'LITTLE':.1,'MIA':.11,'DOC':.1}
def trim(x):
    h=240;r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);th=max(.006,np.percentile(r,95)*.035);on=np.where(r>th)[0]
    if len(on)==0:return x
    a=max(0,on[0]*h-int(.03*SR));b=min(len(x),(on[-1]+1)*h+int(.09*SR));x=x[a:b].copy();r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])
    out=[];i=0;q=r<th
    keep=np.ones(len(x),bool);n=len(q);k=0
    while k<n:
        if q[k]:
            j=k
            while j<n and q[j]:j+=1
            d=(j-k)*h/SR
            if k>0 and j<n and d>.34:
                c=int((d-.30)*SR);m=(k+j)//2*h;keep[max(0,m-c//2):m+c//2]=False
            k=j
        else:k+=1
    y=x[keep];f=int(.008*SR);y[:f]*=np.linspace(0,1,f);y[-f*3:]*=np.linspace(1,0,f*3);return y
def ff(x,af):
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),stdout=subprocess.PIPE,check=True);return np.frombuffer(p.stdout,np.float32).astype(float)
def score(k):
    r=R[k];n=len(r['h'].split());s=r['r'];w=r['wps'];return s-(.25 if w<1.3 else 0)-(.2 if w>4.6 else 0)
miss=[]
for l in L:
    c=[f"{l['id']}_{k}" for k in range(9) if f"{l['id']}_{k}" in R]
    if not c:miss.append(l['id']);continue
    b=FORCE.get(l['id']) or max(c,key=lambda k:score(k)-int(k[-1])*.03)
    if st.get(l['id'])==b and os.path.exists(f"voc/{l['id']}.wav"):continue
    x,sr=sf.read(f'vo/{b}.wav');x=trim(x);sp=l['sp'];af=['highpass=f=70',f"rubberband=tempo={TEMPO.get(sp,1.04)}:pitch={PITCH.get(sp,1)}:pitchq=quality"]
    if sp=='DOC':af+=['highpass=f=380','lowpass=f=3200','acrusher=bits=9:mix=.25']
    if sp=='N':af+=['equalizer=f=180:t=q:w=1:g=1.5','equalizer=f=3400:t=q:w=1.2:g=2']
    af+=['acompressor=threshold=.12:ratio=3:attack=6:release=90:makeup=1.6']
    y=ff(x,','.join(af))
    if sp=='MONSTER':
        lo=ff(x,'rubberband=tempo=.9:pitch=.62');lo2=ff(x,'rubberband=tempo=.9:pitch=.48');n=min(len(lo),len(lo2));y=np.tanh(4*(lo[:n]+.8*lo2[:n]))*.5+.15*signal.lfilter(*signal.butter(2,[.02,.2],'band'),np.random.default_rng(1).standard_normal(n))*np.abs(signal.hilbert(lo[:n]))*6
    g=int(.03*SR);r=np.array([np.sqrt((y[i:i+g]**2).mean()) for i in range(0,len(y)-g,g)]);a=np.sqrt((r[r>np.percentile(r,40)]**2).mean())+1e-6;y=y*(LV.get(sp,.115)*(1.12 if l['ex']>=.9 else 1))/a;pk=np.abs(y).max()
    y=np.where(np.abs(y)>.7,np.sign(y)*(.7+.28*np.tanh((np.abs(y)-.7)/.28)),y)
    sf.write(f"voc/{l['id']}.wav",y,SR);st[l['id']]=b
json.dump(st,open('vcstate.json','w'));print('missing',len(miss),miss[:60])
