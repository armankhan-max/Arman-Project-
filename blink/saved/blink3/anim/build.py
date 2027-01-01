"""build.py render [scale] [jobs] [sections] | audio | mux out.mp4 | all"""
import sys,os,json,hashlib,subprocess,time,inspect,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stage; from stage import *
from concurrent.futures import ProcessPoolExecutor
import soundfile as sf
from scipy.signal import resample_poly
SEG=f'{W}/build/seg'
def job(a):
    i,scale=a; stage.load_shots(); d=stage.SHOTS[i]; p=f"{SEG}/{scale}_{d['name']}.mp4"; t=time.time(); stage.PREV.clear(); fx=stage.render_shot(d,p,scale); pickle.dump(fx,open(f"{SEG}/{d['name']}.fx",'wb')); return d['name'],d['f1']-d['f0'],time.time()-t,list(stage.PREV)
def key(d,scale):
    src=''.join(inspect.getsourcelines(d['fn'])[0]); f=open(inspect.getsourcefile(d['fn'])).read().split('@shot')[0]+open(f'{W}/shots/_pp.py').read(); eng=''.join(open(f'{W}/anim/{x}.py').read() for x in('rig','props','stage')); T=json.dumps([v for k,v in timeline().items() if k!='_end' and v['start']<d['t1'] and v['end']>d['t0']]); h=hashlib.md5((src+f+eng+T+f"{d['f0']} {d['f1']} {scale}").encode())
    import re
    for n in re.findall(r"plate\(\s*f?'([\w{}]+)'",src): 
        p=f'{W}/plates/{n}.png'; h.update(str(os.path.getmtime(p) if os.path.exists(p) else 0).encode())
    return h.hexdigest()
def render(scale=1.,jobs=4,secs=None):
    os.makedirs(SEG,exist_ok=True); ds=stage.load_shots(); todo=[]
    for i,d in enumerate(ds):
        if secs and d['name'][0] not in secs: continue
        k=key(d,scale); kp=f"{SEG}/{scale}_{d['name']}.key"
        if not(os.path.exists(f"{SEG}/{scale}_{d['name']}.mp4") and os.path.exists(f"{SEG}/{d['name']}.fx") and os.path.exists(kp) and open(kp).read()==k): todo.append((i,k,kp,d['f1']-d['f0']))
    todo.sort(key=lambda x:-x[3]); print(len(ds),'shots,',len(todo),'to render,',sum(x[3] for x in todo),'frames',flush=True); bad=0
    with ProcessPoolExecutor(jobs) as ex:
        F=[(ex.submit(job,(i,scale)),k,kp) for i,k,kp,_ in todo]
        for n,(f,k,kp) in enumerate(F):
            try: r=f.result(); open(kp,'w').write('preview' if r[3] else k); print(f'{n+1}/{len(F)} {r[0]} {r[1]}f {r[2]:.0f}s',r[3] or '',flush=True)
            except Exception as e: bad+=1; print('FAILED',kp,repr(e),flush=True)
    print('render done, failed:',bad)
SR=48000
def rd(p):
    x,r=sf.read(p,dtype='float32',always_2d=True)
    if r!=SR: x=resample_poly(x,SR,r,axis=0).astype('float32')
    return np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]
from scipy.signal import butter,sosfilt,sosfiltfilt
# sound effects that are sharp to the ear: (low-pass Hz, extra dB)
SOFT=dict(coin_ding=(2300,-7),clink=(2600,-8),bell=(2400,-6),clock_ticks=(2600,-7),shoe_squeak=(1500,-12),whoosh_fast=(3000,-4),seat_creak=(1800,-9),magic_shimmer=(3200,-5),flash=(2500,-6),crack2=(2500,-6),crinkle1=(2800,-6),crinkle2=(2800,-6),crinkle3=(2800,-6),crinkle_100=(2800,-6),rip_paper=(3000,-6),bills_flutter=(3200,-4),bills_pour=(3200,-4),phone_typing=(2800,-5),metalsqueeze=(1800,-10),metalsnap=(2600,-4),soup_spoon=(2500,-5),sigh_cloth=(3200,-5),splash=(3200,-4),faucet=(3000,-5),heartbeat=(900,-4),thump=(900,-3),pop=(2600,-3),record_scratch=(2400,-5),slip_whistle=(1800,-5),phone_buzz=(1200,-3),clang=(2200,-5),elevator_ding=(2400,-5),message_send=(2800,-4),buzzer=(1400,-6),crowd_cheer=(4500,-3))
def audio():
    D=timeline(); N=int((D['_end'])*SR)+SR; vo=np.zeros((N,2),'float32'); fx=np.zeros((N,2),'float32'); mu=np.zeros((N,2),'float32')
    def put(b,x,t,g): i=int(t*SR); 
    VOX=os.environ.get('VOX','vo/clean.wav'); OUT=os.environ.get('OUTN',''); whole=os.path.exists(f'{W}/{VOX}'); FX0=pickle.load(open(f'{W}/build/fx_orig.pkl','rb')) if os.path.exists(f'{W}/build/fx_orig.pkl') else None
    if whole: x=rd(f'{W}/{VOX}')[:N]; vo[:len(x)]+=x
    for k,l in D.items():
        if k=='_end' or whole: continue
        p=f'{W}/vo/{k}.wav'
        if os.path.exists(p): x=rd(p); i=int(l['start']*SR); vo[i:i+len(x)]+=x[:N-i]
        else: print('no vo',k)
    I={e['name']:e for e in json.load(open(f'{W}/sfx/INDEX.json'))}; miss=set(); C=json.load(open(f'{W}/notes/cues.json')) if os.path.exists(f'{W}/notes/cues.json') else {}
    def add(b,p,t,g,fi=0.,fo=0.,length=None,loop=False):
        x=rd(p); q_=SOFT.get(os.path.basename(p)[:-4])
        x=sosfilt(butter(2,(q_ or (5500,0))[0],'low',fs=SR,output='sos'),x,axis=0).astype('float32') if b is fx else x
        if q_ and b is fx: g+=q_[1]; r_=min(len(x),int(.006*SR)); x[:r_]*=np.linspace(0,1,r_)[:,None]
        if length:
            n=int(length*SR)
            if loop and len(x)<n: x=np.concatenate([x]*(n//len(x)+1))
            x=x[:n].copy()
        if fi: n=min(len(x),int(fi*SR)); x[:n]*=np.linspace(0,1,n)[:,None]**1.3
        if fo: n=min(len(x),int(fo*SR)); x[-n:]*=np.linspace(1,0,n)[:,None]**1.3
        i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*10**(g/20)
    last={}
    for d in load_shots():
        for t,n,g in (FX0[1][d['name']] if FX0 else pickle.load(open(f"{SEG}/{d['name']}.fx",'rb'))):
            if n not in I: miss.add(n); continue
            p=I[n]['file']; p=p if os.path.isabs(p) else f'{W}/sfx/{os.path.basename(p)}'; L=sf.info(p).duration
            t-=.38 if n=='crinkle_100' else .2 if n.startswith('crinkle') else 0 # snap lands on the cue
            g+={'phone_buzz':-13,'coin_ding':-5,'slide':-5,'heartbeat':-3,'splash':-3}.get(n,0)
            if n in('coin_ding','clink','pop','bell','phone_buzz','clock_ticks','rip_paper'):
                k_=last.get(n,(-9,0)); m_=min(4,k_[1]+1) if abs(t-k_[0])<.45 else 0; last[n]=(t,m_); g-=3*m_
            add(fx,p,t,g-9,length=min(L,d['t1']-t+(.5 if L>4 else 9)) if L>4 else None,fo=.5 if L>4 else 0,fi=.2 if L>8 else 0)
    print('missing sfx',miss)
    for a in C.get('ambience',[]): add(fx,f"{W}/sfx/{a['name']}.wav",when(a['from']),a.get('gain',-24),1.,1.2,when(a['to'])-when(a['from']),True)
    MI={}
    for m in C.get('music',[]): t0,t1=when(m['from']),when(m['to']); p=f"{W}/music/{m['name']}.wav"; x_off=m.get('offset',0); 
    for m in C.get('music',[]):
        t0,t1=when(m['from']),when(m['to']); p=f"{W}/music/{m['name']}.wav"; x=rd(p)[int(m.get('offset',0)*SR):]; n=int((t1-t0)*SR); xf=int(2*SR)
        while len(x)<n: y=rd(p); k=min(xf,len(x),len(y)); r=np.linspace(0,1,k)[:,None]; x=np.concatenate([x[:-k],x[-k:]*(1-r)+y[:k]*r,y[k:]])
        x=x[:n].copy(); a,b=int(m.get('in',1.)*SR),int(m.get('out',1.5)*SR); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]**1.4; i=int(t0*SR); x=x[:N-i]; mu[i:i+len(x)]+=x*10**(m.get('gain',0)/20)
    e_=np.sqrt(np.convolve((fx**2).mean(1),np.ones(960)/960,'same')+1e-12); lim=.075; gl=np.minimum(1,lim/np.maximum(e_,1e-6))**.7; gl=np.convolve(np.pad(gl,480,'edge'),np.ones(961)/961,'valid')[:N]; fx*=gl[:,None].astype('float32')
    # duck music under the voice
    e=np.abs(vo).max(1); hop=480; e=e[:len(e)//hop*hop].reshape(-1,hop).max(1); e=(e>.02).astype(float); k=np.ones(25)/25; e=np.convolve(e,np.ones(17),'same')>0; g=np.convolve(e.astype(float),k,'same'); g=np.repeat(g,hop); g=np.pad(g,(0,N-len(g)),'edge')[:N]
    duck=C.get('duck',-9); base=C.get('bed',-7); mu*=(10**((base+duck*g)/20))[:,None].astype('float32')
    fx*=(10**((-3.5*g)/20))[:,None].astype('float32')
    mix=vo+fx+mu; sf.write(f'{W}/build/mix_raw{OUT}.wav',mix,SR,subtype='FLOAT'); sf.write(f'{W}/build/vo_only{OUT}.wav',vo,SR,subtype='FLOAT')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/build/mix_raw{OUT}.wav','-af','acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=13,alimiter=limit=0.80:level=disabled','-ar','48000',f'{W}/build/mix{OUT}.wav'],check=True); print('audio ok',N/SR)
def mux(out,scale=1.):
    ds=load_shots(); open(f'{W}/build/list.txt','w').write(''.join(f"file '{SEG}/{scale}_{d['name']}.mp4'\n" for d in ds)); T=ds[-1]['f1']/FPS
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/build/list.txt','-c','copy',f'{W}/build/v.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/build/v.mp4','-i',f'{W}/build/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-t',f'{T:.3f}','-movflags','+faststart',out],check=True); print(out)
if __name__=='__main__':
    import build as B; a=sys.argv
    if a[1]=='render': B.render(float(a[2]) if len(a)>2 else 1.,int(a[3]) if len(a)>3 else 4,a[4] if len(a)>4 else None)
    elif a[1]=='audio': B.audio()
    elif a[1]=='mux': B.mux(a[2],float(a[3]) if len(a)>3 else 1.)
