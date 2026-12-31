import json,os,subprocess,numpy as np,soundfile as sf
from scipy.ndimage import maximum_filter1d
from scipy.signal import fftconvolve,butter,sosfilt
S=os.environ['VIDEO_WORK'];SR=48000;A=f'{S}/assets/audio'; tl=json.load(open(f'{S}/build/tl.json'));N=int(tl['total']*SR)
def dec(p,ss=0,ch=2,af=None):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p]+(['-af',af] if af else [])+['-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,ch).copy()
rms=lambda x:float(np.sqrt(np.mean(x**2)+1e-12))
v=np.zeros(N,np.float32)
for l in tl['lines']:
    a,sr=sf.read(l['wav'],dtype='float32'); a=np.interp(np.arange(0,len(a),sr/SR),np.arange(len(a)),a).astype(np.float32); a*=.09/rms(a[np.abs(a)>.01]) ; s=int(l['start']*SR); v[s:s+len(a)]+=a[:N-s]
sf.write(f'{S}/build/v.wav',v,SR,subtype='FLOAT')
# deeper, closer, darker voice
v=dec(f'{S}/build/v.wav',0,1,'asetrate=48000*0.965,aresample=48000,atempo=1/0.965,highpass=f=65,equalizer=f=130:t=q:w=0.9:g=3.5,equalizer=f=420:t=q:w=1:g=-2,equalizer=f=3400:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=3:attack=6:release=110:makeup=2')[:,0]
v=np.pad(v,(0,max(0,N-len(v))))[:N]
r=np.random.RandomState(2);n=int(1.5*SR);ir=r.randn(n,2)*np.exp(-np.arange(n)/SR*4.6)[:,None];ir=sosfilt(butter(2,[250,3800],'band',fs=SR,output='sos'),ir,axis=0);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1).astype(np.float32); vr=rms(v[np.abs(v)>.003]); mix=v[:,None]+wet*.10
hop=480;fr=np.sqrt(np.add.reduceat(v**2,np.arange(0,N,hop))/hop);act=maximum_filter1d((fr>.02*fr.max()).astype(np.float32),60);e=np.zeros_like(act);g=0
for k,a in enumerate(act): g+=(a-g)*(.15 if a>g else .025);e[k]=g
env=np.interp(np.arange(N),np.arange(len(e))*hop,e).astype(np.float32)
plan=json.load(open(f'{S}/build/music.json')); mus=np.zeros((N,2),np.float32)
for i,(st,f,off) in enumerate(plan):
    en=plan[i+1][0] if i+1<len(plan) else tl['total']; s0=int(st*SR);s1=min(N,int((en+2)*SR)); a=dec(f'{A}/music/{f}',off); X=int(3*SR)
    while len(a)<s1-s0: 
        full=dec(f'{A}/music/{f}',0); w=np.linspace(0,1,X)[:,None]; a=np.concatenate([a[:-X],a[-X:]*(1-w)+full[:X]*w,full[X:]])
    a=a[:s1-s0]; a/=rms(a); a=np.clip(a,-4,4); fi=int(1.5*SR); a[:fi]*=np.linspace(0,1,fi)[:,None]; fo=int((2 if i+1<len(plan) else 4)*SR); a[-fo:]*=np.linspace(1,0,fo)[:,None]; mus[s0:s1]+=a
mix+=mus*(vr*10**((-10-9.5*env)/20))[:,None]
C={}
for x in json.load(open(f'{S}/build/sfx_cues.json')):
    n=x['n']
    if n not in C: C[n]=dec(f'{A}/sfx/{n}.wav')
    a=C[n]*10**(x.get('db',-14)/20); 
    if 'dur' in x:
        m=int(x['dur']*SR); a=np.tile(a,(m//len(a)+1,1))[:m].copy(); f=min(int(.8*SR),m//3); a[:f]*=np.linspace(0,1,f)[:,None]; a[-f:]*=np.linspace(1,0,f)[:,None]
    s=int((x['t']-(len(a)/SR if x.get('endat') else 0))*SR)
    if s<0: a=a[-s:]; s=0
    a=a[:max(0,N-s)]; mix[s:s+len(a)]+=a
mix*=.9/np.abs(mix).max(); sf.write(f'{S}/build/mix_raw.wav',mix,SR,subtype='FLOAT')
q=subprocess.run(['ffmpeg','-hide_banner','-i',f'{S}/build/mix_raw.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(q[q.rfind('{'):q.rfind('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{S}/build/mix_raw.wav','-af',f"loudnorm=I=-14:TP=-1.2:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',f'{S}/build/mix.wav'],check=True); print('mix ok',j['input_i'])
