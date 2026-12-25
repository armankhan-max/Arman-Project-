import sys,os,json,re,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, soundfile as sf
from script import L
S='./work/'; FPS=24
SPD={'N':1.05}
PITCH={'OTINY':.74,'OPROF':.80,'ODEX':.70}
CROWD=('DEX','STICK','PROF','TINY','CAP')
NM=dict(bug='BUG',cap='CAP',stick='STICK',cereal='CER',dex='DEX',tiny='TINY',prof='PROF',glen='GLEN',mom='MOM',mom2='MOM2',mom3='MOM3',mom4='MOM4',ostick='OSTICK',odex='ODEX',oprof='OPROF',otiny='OTINY',ALL='ALL')
GAPK=.84
def files(l): return [f"{l['id']}_{q}" for q in CROWD] if l['sp']=='ALL' else [l['id']]
def dur_of(l):
    f=S+f"vt/{files(l)[0]}.wav"
    if not os.path.exists(f): return max(.7,len(l['text'].split())*.36+.3)/SPD.get(l['sp'],1)
    d=max(sf.info(S+f'vt/{q}.wav').duration for q in files(l) if os.path.exists(S+f'vt/{q}.wav')); return d/SPD.get(l['sp'],1)/PITCH.get(l['sp'],1)
def timeline():
    t=.9; T={}
    for l in L: d=dur_of(l); T[l['id']]=(t,t+d); t+=d+l['gap']*GAPK
    return T,t+1.2
def nrm(x): return re.sub(r"[^a-z0-9']",'',x.lower())
AL=dict(seven=('742',),fifty=('1952',),eighty=('1985',),nine=('999','998','9'),five=('5',),one=('1',),forty=('40',),two=('2',),thousand=('1000',),eleven=('11',),six=('6',),hundred=('400','999'))
FB=[]
def word_t(l,w,T):
    a,b=T[l['id']]; w,_,k=w.partition('#'); k=int(k or 1); j=S+f"vt/{files(l)[0]}.json"; w=nrm(w)
    if os.path.exists(j):
        J=json.load(open(j)); n=0
        for q,s0,e0 in J['words']:
            if nrm(q).startswith(w) or (len(w)>4 and nrm(q)[:5]==w[:5]) or nrm(q) in AL.get(w,()):
                n+=1
                if n==k: return a+max(0,s0)/SPD.get(l['sp'],1)/PITCH.get(l['sp'],1)
    FB.append((l['id'],w,k))
    ws=[nrm(x) for y in l['text'].split() for x in [y]]; n=0
    for i,q in enumerate(ws):
        if q.startswith(w):
            n+=1
            if n==k: return a+(b-a)*sum(len(x)+1 for x in ws[:i])/sum(len(x)+1 for x in ws)
    raise KeyError((l['id'],w,l['text']))
def shot_times(SH):
    T,end=timeline(); D={l['id']:l for l in L}; o=[]
    for q in SH:
        a,b=T[q.at]
        if isinstance(q.off,str): t=b+float(q.off[3:] or 0) if q.off.startswith('end') and q.off!='end' else word_t(D[q.at],q.off,T)-.06
        else: t=a+q.off
        o.append(max(0,t))
    return o,T,end
_env=None
def talk_env():
    """per-speaker mouth openness at 48 Hz"""
    global _env
    if _env is None:
        T,end=timeline(); _env={}; n=int(end*48)+100
        for l in L:
            for q in files(l)[:1]:
                f=S+f'vt/{q}.wav'
                if not os.path.exists(f): continue
                x,sr=sf.read(f,dtype='float32'); h=sr//48; m=len(x)//h; e=np.sqrt((x[:m*h].reshape(m,h)**2).mean(1)); p=np.percentile(e,92)+1e-5; e=np.clip(e/p,0,1.15); zc=(np.abs(np.diff(np.sign(x[:m*h].reshape(m,h)),axis=1))>0).mean(1)
                k=SPD.get(l['sp'],1)*PITCH.get(l['sp'],1); M=int(m/k); ix=np.minimum((np.arange(M)*k).astype(int),m-1); e=e[ix]; zc=zc[ix]
                E,W_=_env.setdefault(l['sp'],(np.zeros(n,np.float32),np.zeros(n,np.float32))); a=int(T[l['id']][0]*48); e=np.convolve(e,[.2,.6,.2],'same'); E[a:a+M]=np.where(e<.1,0,e**.8); W_[a:a+M]=np.clip(zc*4,0,1)
    return _env
def talkf(sp,t):
    s=NM.get(sp)
    if s is None or s not in talk_env(): return 0,.5
    E,W_=talk_env()[s]; i=int(t*48)
    if i<0 or i+2>=len(E): return 0,.5
    return float(E[i:i+2].mean()),float(W_[i])
if __name__=='__main__':
    T,e=timeline(); print('total',round(e/60,2),'min')
