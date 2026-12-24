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
    src=''.join(inspect.getsourcelines(d['fn'])[0]); f=open(inspect.getsourcefile(d['fn'])).read().split('@shot')[0]; eng=''.join(open(f'{W}/anim/{x}.py').read() for x in('rig','props','stage','zero')); T=json.dumps([dict(v,start=round(v['start']-d['f0']/FPS,1),end=round(v['end']-d['f0']/FPS,1),sig=0,file=0) for k,v in timeline().items() if k!='_end' and v['start']<d['t1'] and v['end']>d['t0']]); h=hashlib.md5((src+f+eng+T+f"{d['f1']-d['f0']} {scale}").encode())
    import re
    Q=set(re.findall(r"'([a-z]+_\w+)'",src)); Q|={'wag_'+n for n in Q}|{n for k_,n in(('mir(','wag_f_nite'),('drv(s,','wag_f_nite'),('pair(','wag_f_nite'),('out(','lot_wide'),('ph(','suds_phone'),('two(','lot_wide'),('beachcall(','suds_mural'),('rosy(','kitchen_noon'),('chair(','house_wide')) if k_ in src}
    for n in sorted(Q):
        if not os.path.exists(f'{W}/plates/{n}.png'): continue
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
def audio():
    D=timeline(); N=int((D['_end'])*SR)+SR; vo=np.zeros((N,2),'float32'); fx=np.zeros((N,2),'float32'); mu=np.zeros((N,2),'float32')
    def put(b,x,t,g): i=int(t*SR); 
    for k,l in D.items():
        if k=='_end': continue
        p=f'{W}/vof/{k}.wav'
        if os.path.exists(p): x=rd(p); i=int(l['start']*SR); vo[i:i+len(x)]+=x[:N-i]
        else: print('no vo',k)
    I={e['name']:e for e in json.load(open(f'{W}/sfx/INDEX.json'))}; miss=set(); C=json.load(open(f'{W}/notes/cues.json')) if os.path.exists(f'{W}/notes/cues.json') else {}
    def add(b,p,t,g,fi=0.,fo=0.,length=None,loop=False):
        x=rd(p)
        if length:
            n=int(length*SR)
            if loop and len(x)<n: x=np.concatenate([x]*(n//len(x)+1))
            x=x[:n].copy()
        if fi: n=min(len(x),int(fi*SR)); x[:n]*=np.linspace(0,1,n)[:,None]**1.3
        if fo: n=min(len(x),int(fo*SR)); x[-n:]*=np.linspace(1,0,n)[:,None]**1.3
        i=max(0,int(t*SR)); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*10**(g/20)
    for d in load_shots():
        for t,n,g in stage.Shot(d,d['f0']/FPS,d['f1']/FPS).sfxs:
            if n not in I: miss.add(n); continue
            p=I[n]['file']; p=p if os.path.isabs(p) else f'{W}/sfx/{os.path.basename(p)}'; L=sf.info(p).duration
            t-=.38 if n=='crinkle_100' else .2 if n.startswith('crinkle') else 0 # snap lands on the cue
            add(fx,p,t,g-9,length=min(L,d['t1']-t+(.5 if L>4 else 9)) if L>4 else None,fo=.5 if L>4 else 0,fi=.2 if L>8 else 0)
    print('missing sfx',miss)
    for a in C.get('ambience',[]): add(fx,f"{W}/sfx/{a['name']}.wav",when(a['from']),a.get('gain',-24),1.,1.2,when(a['to'])-when(a['from']),True)
    MI={}
    for m in C.get('music',[]): t0,t1=when(m['from']),when(m['to']); p=f"{W}/music/{m['name']}.wav"; x_off=m.get('offset',0); 
    for m in C.get('music',[]):
        t0,t1=when(m['from']),when(m['to']); p=f"{W}/music/{m['name']}.wav"; x=rd(p)[int(m.get('offset',0)*SR):]; n=int((t1-t0)*SR); xf=int(2*SR)
        while len(x)<n: y=rd(p); k=min(xf,len(x),len(y)); r=np.linspace(0,1,k)[:,None]; x=np.concatenate([x[:-k],x[-k:]*(1-r)+y[:k]*r,y[k:]])
        x=x[:n].copy(); a,b=int(m.get('in',1.)*SR),int(m.get('out',1.5)*SR); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]**1.4; i=int(t0*SR); x=x[:N-i]; mu[i:i+len(x)]+=x*10**(m.get('gain',0)/20)
    # duck music under the voice
    e=np.abs(vo).max(1); hop=480; e=e[:len(e)//hop*hop].reshape(-1,hop).max(1); e=(e>.02).astype(float); k=np.ones(25)/25; e=np.convolve(e,np.ones(17),'same')>0; g=np.convolve(e.astype(float),k,'same'); g=np.repeat(g,hop); g=np.pad(g,(0,N-len(g)),'edge')[:N]
    duck=C.get('duck',-9); base=C.get('bed',-7); mu*=(10**((base+duck*g)/20))[:,None].astype('float32')
    mix=vo+fx+mu; sf.write(f'{W}/build/mix_raw.wav',mix,SR,subtype='FLOAT'); sf.write(f'{W}/build/vo_only.wav',vo,SR,subtype='FLOAT'); sf.write(f'{W}/build/fx_only.wav',fx,SR,subtype='FLOAT'); sf.write(f'{W}/build/mu_only.wav',mu,SR,subtype='FLOAT')
    import re as _re
    cp='acompressor=threshold=-18dB:ratio=1.8:attack=10:release=200'
    e=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',f'{W}/build/mix_raw.wav','-af',cp+',ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; I=float(_re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]); g=-14.3-I
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/build/mix_raw.wav','-af',f'{cp},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:level=disabled:attack=3:release=80,aresample=48000','-ar','48000',f'{W}/build/mix.wav'],check=True); print('audio ok',N/SR,'gain',round(g,1))
def mux(out,scale=1.):
    ds=load_shots(); open(f'{W}/build/list.txt','w').write(''.join(f"file '{SEG}/{scale}_{d['name']}.mp4'\n" for d in ds)); T=ds[-1]['f1']/FPS
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/build/list.txt','-c','copy',f'{W}/build/v.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/build/v.mp4','-i',f'{W}/build/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-t',f'{T:.3f}','-movflags','+faststart',out],check=True); print(out)
if __name__=='__main__':
    import build as B; a=sys.argv
    if a[1]=='render': B.render(float(a[2]) if len(a)>2 else 1.,int(a[3]) if len(a)>3 else 4,a[4] if len(a)>4 else None)
    elif a[1]=='audio': B.audio()
    elif a[1]=='mux': B.mux(a[2],float(a[3]) if len(a)>3 else 1.)
