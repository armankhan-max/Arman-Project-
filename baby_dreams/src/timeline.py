import os,json,re,numpy as np,soundfile as sf
from story import S
from shots import SH
W=os.environ['VIDEO_WORK'];FPS=25;GAP=1.6;LEAD=2.4;TAIL=3.0
WHO={'M':'mila','G':'gbaby','Y':'noah','J':'june','E':'mum','R':'nan','U':'nurse','V':'voss','BR':'bruno'}
BB={'b3':'b1','b5':'b2','b7':'b3','b8':'b4','b9':'b4','c3':'b1','c9':'b3','c12':'b4'}
def build():
    L={};t=LEAD
    for id,sp,x,g in S:
        d=sf.info(f'{W}/build/vo/{id}.wav').duration if sp!='X' else .9
        L[id]=dict(id=id,sp=sp,text=x,t0=t,d=d,end=t+d+g*GAP);t+=d+g*GAP
    total=t+TAIL
    return L,total
def frac(text,cue):
    """time fraction of a cue inside a spoken line, from character + punctuation weights"""
    i=text.lower().find(cue.lower());assert i>=0,(cue,text)
    def w(s):return len(s)+9*len(re.findall(r'\.\.\.',s))+7*len(re.findall(r'(?<!\.)[.?!](?!\.)',s))+3.5*s.count(',')
    return w(text[:i])/w(text)
def shots(L,total):
    out=[]
    for s in SH:
        l=L[s['line']];c=s['cue'];s=dict(s)
        s['t0']=l['t0']+(l['d']*frac(l['text'],c)-.12 if isinstance(c,str) else c*(l['d']))
        out.append(s)
    out[0]['t0']=0
    for x,y in zip(out,out[1:]):assert y['t0']>x['t0'],(x['line'],x['cue'],y['line'],y['cue']);x['t1']=y['t0']
    out[-1]['t1']=total
    for i,s in enumerate(out):s['i']=i;s['f0']=round(s['t0']*FPS);s['f1']=round(s['t1']*FPS)
    return out
def envelopes(L,total):
    """mouth openness per frame per line"""
    E={}
    for l in L.values():
        if l['sp'] in('N','X') or l['sp'].startswith('H'):continue
        a,sr=sf.read(f"{W}/build/vo/{l['id']}.wav");n=int(len(a)/sr*FPS)+1;e=np.array([np.sqrt(np.mean(a[int(i*sr/FPS):int((i+1)*sr/FPS)]**2)+1e-9) for i in range(n)]);e=np.clip(e/np.percentile(e,88),0,1)
        e=np.clip(e*1.15-.12,0,1);w=.62+.38*np.abs(np.sin(np.arange(n)*1.9+1));E[l['id']]=e*w
    return E
if __name__=='__main__':
    L,T=build();s=shots(L,T);d=[x['t1']-x['t0'] for x in s];print('total',T,T/60,'shots',len(s),'mean',np.mean(d),'min',min(d),'max',max(d))
    for x in s:
        q=x['t1']-x['t0']
        if q<1.0 or q>6.2:print(round(q,2),x['line'],x['cue'],x['plate'])
