import torch,time,soundfile as sf,sys,os,json,re,difflib,numpy as np
torch.jit.script=getattr(torch.jit,"script",lambda f:f)
torch.set_num_threads(4)
import scipy.signal as ss
from voxcpm import VoxCPM
from faster_whisper import WhisperModel
S='./work/'
sys.path.insert(0,S+'src')
from script import L
from voices import V
from check_ref import f0
m=VoxCPM.from_pretrained(S+"tts/voxcpm2",load_denoiser=False,optimize=False); SR=m.tts_model.sample_rate
_b=m.tts_model.build_prompt_cache; _cc={}
def _bc(**k):
    q=repr(k)
    if q not in _cc: _cc[q]=_b(**k)
    return dict(_cc[q])
m.tts_model.build_prompt_cache=_bc
w=None
os.makedirs(S+'vo',exist_ok=True)
def ref(k,seeds=(1,),lo=0,hi=999):
    best=None
    for s in seeds:
        f=f'{S}tts/ref/{k}_{s}.wav'
        if not os.path.exists(f):
            d,t=V[k]; torch.manual_seed(s*100); x=m.generate(text=f"({d}){t}",cfg_value=2.2,inference_timesteps=10,max_len=70); sf.write(f,x,SR)
        x,sr=sf.read(f); p=f0(x,sr)[0]; print('REF',k,s,round(p),flush=True); c=max(0,lo-p,p-hi)
        if best is None or c<best[0]: best=(c,f)
        if c==0: break
    return best[1]
REF={k:f'{S}tts/ref/{k}_1.wav' for k in V}
REF['OTINY']=S+'tts/ref/OTINY_1.wav'; REF['OPROF']=S+'tts/ref/OPROF_5.wav'; REF['ODEX']=S+'tts/ref/ODEX_5.wav'
json.dump(REF,open(S+'tts/refs.json','w'))
N1={'okay':'ok','gonna':'goingto','ya':'you','999':'ninehundredandninetynine','998':'ninehundredandninetyeight','1952':'nineteenfiftytwo','1985':'nineteeneightyfive','742':'sevenfortytwo','1000':'athousand','1001':'athousandandone','40':'forty','400':'fourhundred','11':'eleven','6':'six','5':'five','2':'two','4':'four','80':'eighty','10':'ten','3':'three'}
def norm(t):
    t=t.lower().replace('7.42','742').replace('7:42','742').replace(',000','000').replace('-',' ').replace('$',''); return ''.join(N1.get(q,q) for q in re.sub(r"[^a-z0-9 ]",'',t).split())
def trim(x):
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')); th=max(.006,e.max()*.022); i=np.where(e>th)[0]
    if len(i)==0: return x
    a=max(0,i[0]-int(.03*SR)); b=min(len(x),i[-1]+int(.14*SR)); y=x[a:b].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); n=int(.07*SR); y[-n:]*=np.linspace(1,0,n); return y
def synth(sp,style,text,k):
    nw=len(text.split()); torch.manual_seed(1000+k*77+len(text)); cfg=[2.0,2.3,1.8,2.6][k%4]
    x=m.generate(text=(f"({style}){text}" if k<3 else text),reference_wav_path=REF[sp],cfg_value=cfg,inference_timesteps=8,max_len=int((nw*.62+3)*6.2)); return trim(np.asarray(x,dtype=np.float32).squeeze())
def check(x,text):
    nw=len(text.split()); y=ss.resample_poly(x,16000,SR).astype(np.float32)
    seg,_=w.transcribe(np.pad(y,(1600,4800)),beam_size=2,word_timestamps=True,condition_on_previous_text=False); W=[(q.word.strip(),q.start-.1,q.end-.1) for s in seg for q in s.words]; hy=' '.join(q[0] for q in W)
    r=difflib.SequenceMatcher(None,norm(text),norm(hy)).ratio(); d=len(x)/SR
    return r-(0.25 if d<nw*.14 or d>nw*.75+1.6 else 0),W,hy,d
if __name__=='__main__':
    t=time.time(); J=[]
    for l in L:
        if l['sp']=='ALL': J+=[(f"{l['id']}_{q}",q,'kid '+l['style'],l['text']) for q in ('DEX','STICK','PROF','TINY','CAP')]
        else: J.append((l['id'],l['sp'],l['style'],l['text']))
    for n,sp,st,tx in J:
        f=f'{S}vo/{n}.wav'
        if os.path.exists(f): continue
        x=synth(sp,st,tx,0); sf.write(f,x,SR); print('LINE',n,sp,round(len(x)/SR,2),round(time.time()-t),flush=True)
    print('PASS1',flush=True)
    w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4); bad=[]
    def save(n,sp,tx,r): sc,W,hy,d=r; json.dump(dict(words=W,dur=d,score=sc,hyp=hy,sp=sp,text=tx),open(f'{S}vo/{n}.json','w'))
    for n,sp,st,tx in J:
        if os.path.exists(f'{S}vo/{n}.json') and json.load(open(f'{S}vo/{n}.json'))['score']>.9: continue
        x,_=sf.read(f'{S}vo/{n}.wav',dtype='float32'); r=check(x,tx); save(n,sp,tx,r); print('CHK',n,round(r[0],2),round(r[3],2),'|',r[2],flush=True)
        if r[0]<.92 and not(len(tx.split())<=2 and r[0]>.7): bad.append((n,sp,st,tx,r[0]))
    print('BAD',len(bad),flush=True)
    for n,sp,st,tx,b in bad:
        for k in range(1,4):
            x=synth(sp,st,tx,k); r=check(x,tx)
            if r[0]>b: b=r[0]; sf.write(f'{S}vo/{n}.wav',x,SR); save(n,sp,tx,r)
            if b>.92: break
        print('FIX',n,round(b,2),'|',r[2],flush=True)
    print('GENDONE',time.time()-t,flush=True)
