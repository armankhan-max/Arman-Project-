import sys,os,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build
from build import *
SR=48000; R=np.random.RandomState(4); T,END=timeline(); D={l['id']:l for l in L}; NS=int((END+.5)*SR)
def bus(): return np.zeros((NS,2),np.float32)
def db(x): return 10**(x/20)
def filt(x,lo=None,hi=None):
    if lo: x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x,axis=0)
    return x.astype(np.float32)
def ir(sec,seed,lo=250,hi=5000):
    r=np.random.RandomState(seed); n=int(sec*SR); e=np.exp(-6.9*np.arange(n)/n)[:,None]; q=filt(r.randn(n,2)*e,lo,hi); return q/np.sqrt((q**2).sum(0))
IRS=dict(small=ir(.35,1),room=ir(.7,2),big=ir(1.4,3,300,4000),out=ir(2.4,5,300,2600))
def wet(x,k,mix,pre=.012):
    if x.ndim==1: x=np.stack([x,x],1)
    p=int(pre*SR); w=np.stack([fftconvolve(x[:,c],IRS[k][:,c]) for c in(0,1)],1); o=np.zeros((len(w)+p,2),np.float32); o[:len(x)]+=x; o[p:]+=w*mix; return o
def pan(x,p): 
    if x.ndim==2: x=x.mean(1)
    a=(p+1)*np.pi/4; return np.stack([x*np.cos(a),x*np.sin(a)],1)*1.414**.5
def add(b,x,t,g=0):
    if x.ndim==1: x=np.stack([x,x],1)
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),NS-i)
    if n>0: b[i:i+n]+=x[:n]*db(g)
def rate(x,r): 
    n=int(len(x)/r); q=np.arange(n)*r; i=np.minimum(q.astype(int),len(x)-2); f=(q-i).astype(np.float32); f=f[:,None] if x.ndim==2 else f; return (x[i]*(1-f)+x[i+1]*f).astype(np.float32)
def tempo(x,k):
    if abs(k-1)<.004: return x
    p=subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={k}','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout; return np.frombuffer(p,np.float32).copy()
def loud(x):   # speech level: rms of active 20 ms frames
    h=960; e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1)); a=e[e>e.max()*.12]; return 20*np.log10(np.sqrt((a**2).mean())+1e-6)
def comp(x,th=-20,ratio=2.5):
    h=240; n=len(x)//h+1; y=np.pad(x,(0,n*h-len(x))).reshape(n,h); e=np.sqrt((y**2).mean(1))+1e-6; s=np.zeros(n); v=0
    for i in range(n): v=max(e[i],v*.93); s[i]=v
    g=np.minimum(0,(th-20*np.log10(s))*(1-1/ratio)); return x*np.interp(np.arange(len(x)),np.arange(n)*h,10**(g/20)).astype(np.float32)
def voice(fn,sp):
    f=S+f'vt/{fn}.wav'
    if not os.path.exists(f): return None
    x,sr=sf.read(f,dtype='float32'); x=x if x.ndim==1 else x.mean(1); x=filt(x,75)
    x=tempo(x,SPD.get(sp,1)); x=rate(x,PITCH.get(sp,1)) if sp in PITCH else x
    n=240; x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    x=x*db(-20-loud(x)); return comp(x)*db(1.5)
VOL={'N':0,'GLEN':-.5,'MOM':0}
LOUDL={'a6':2,'b12':2,'c19':2.5,'c26':2,'e6':2.5,'g4':-2,'g6':1,'i10':2,'i11':2,'k10':2,'n2':1.5,'o12':2,'p5':3,'a2':-1.5,'j4':-2,'h8':-1,'h11':-1.5,'i14':-1.5,'i3':-1,'m14':-1.5,'p10':-1,'i6':-2,'i8':-1.5,'h10':-1,'g12':-.5,'k18':-1,'o4':-.5,'n4':-1.5}
INT=set('a1 a2 b15 b16 c2 c4 c23 d2 e2 e4 b7 b8 b10'.split())
def voices():
    V=bus(); far=bus()
    for l in L:
        t=T[l['id']][0]; sp=l['sp']; g=VOL.get(sp,0)+LOUDL.get(l['id'],0)
        if sp=='ALL':
            for q in CROWD:
                x=voice(f"{l['id']}_{q}",q)
                if x is None: continue
                add(V,wet(pan(x,R.uniform(-.6,.6)),'room',.18),t,g-7)
                for k in range(5): add(V,wet(pan(filt(rate(x,R.uniform(.88,1.16)),150,5500),R.uniform(-1,1)),'big',.5),t+R.uniform(0,.09),g-14.5)
            continue
        x=voice(l['id'],sp)
        if x is None: continue
        if l['id'] in('h4','h5','h6','h9','g4'):
            p={'h4':-.45,'h5':.5,'h6':-.2,'h9':0,'g4':.1}[l['id']]; add(V,wet(pan(filt(x,250,4200),p),'out',.75,.05),t,g-1); continue
        if sp=='N': add(V,wet(x,'small',.035),t,g)
        elif l['id'] in INT: add(V,wet(pan(x,R.uniform(-.12,.12)),'room',.14),t,g)
        elif l['id'][0]=='j' or l['id'] in('g1','g2'): add(V,wet(pan(x,R.uniform(-.12,.12)),'big',.16),t,g)
        elif l['id']=='p5': add(V,wet(x,'out',.35,.06),t,g)
        elif l['id']=='a8': add(V,wet(pan(filt(x,200,5500),.4),'out',.4),t,g-2)
        elif l['id'] in('e8','o13'): add(V,wet(pan(filt(x,180,6000),.35),'out',.35),t,g-1)
        else: add(V,wet(pan(x,R.uniform(-.12,.12)),'small',.08),t,g)
    # bed of a thousand mothers calling, from "it's moms" to the reveal
    pool=[y for y in (voice(i,D[i]['sp']) for i in('h4','h5','h6','h9')) if y is not None]
    if pool:
        a,b=T['h6'][0]-.2,T['h8'][0]+.4; t=a
        while t<b:
            y=pool[R.randint(len(pool))]; y=rate(y,R.uniform(.86,1.2)); add(far,wet(pan(filt(y,350,2300),R.uniform(-1,1)),'out',1.6,.08),t,-17-6*(1-min(1,(t-a)/2))); t+=R.uniform(.16,.42)
        for a in('d4','d5','h1','h2'):   # the wind already carries them
            for k in range(5): y=rate(pool[k%4],R.uniform(.7,.86)); add(far,wet(pan(filt(y,300,900),R.uniform(-1,1)),'out',2.5,.1),T[a][0]+1.6+k*.9 if a in('d4','h2') else T[a][0]+k*.35,-27 if a!='h2' else -23)
    return V,far
_s={}
def sfx(n,off=None,dur=None,r=1,fo=.05):
    k=(n,off,dur,r,fo)
    if k in _s: return _s[k]
    if n in SYN: x=SYN[n]()
    else:
        x,sr=sf.read(S+f'sfx/{n}.wav',dtype='float32'); x=x if x.ndim==2 else np.stack([x,x],1)
        if sr!=SR: x=resample_poly(x,SR//np.gcd(SR,sr),sr//np.gcd(SR,sr),axis=0).astype(np.float32)
    m=np.abs(x).max(1); e=np.convolve(m,np.ones(480)/480,'same')
    if off is None: off=max(0,np.argmax(e>e.max()*.09)/SR-.012)
    x=x[int(off*SR):]
    if dur: x=x[:int(dur*SR)]
    if r!=1: x=rate(x,r)
    x=filt(x,45); x=x/(np.abs(x).max()+1e-6)*.7; n1=min(len(x),int(fo*SR)); x[-n1:]*=np.linspace(1,0,n1)[:,None]; x[:96]*=np.linspace(0,1,96)[:,None]; _s[k]=x; return x
def tone(f,d,a=.004,dec=6,h=((1,1),)):
    t=np.arange(int(d*SR))/SR; x=sum(g*np.sin(2*np.pi*f*k*t)*np.exp(-dec*(1+.35*(k-1))*t) for k,g in h); return (x*np.minimum(1,t/a)).astype(np.float32)
def syn_boing():
    t=np.arange(int(.7*SR))/SR; f=190+170*np.exp(-5*t)*np.sin(2*np.pi*13*t); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-5*t)+.35*np.sin(4*np.pi*np.cumsum(f)/SR)*np.exp(-7*t); return np.stack([x,x],1).astype(np.float32)
def syn_screw():
    o=np.zeros(int(.62*SR),np.float32); r=np.random.RandomState(8)
    for i in range(16): p=int((.03+.55*i/16)*SR); y=tone(1500+r.uniform(-120,260)+i*22,.035,.001,90,((1,1),(2.3,.5))); o[p:p+len(y)][:len(o)-p]+=y[:len(o)-p]*(.5+.5*r.rand())
    n=filt(r.randn(len(o)),2200,6500)*np.sin(np.pi*np.arange(len(o))/len(o))**.7*.25; x=o*.5+n; return np.stack([x,x*.9],1).astype(np.float32)
def syn_on():
    t=np.arange(int(3.2*SR))/SR; x=sum(np.sin(2*np.pi*f*t+p)*np.exp(-1.0*t)*g for f,g,p in((523.25,.5,0),(784,.35,1),(1046.5,.4,2),(1318.5,.25,.5),(1568,.2,1.2),(2093,.1,.3)))*np.minimum(1,t/.02); c=np.zeros_like(t); c[:480]=np.random.RandomState(1).randn(480)*np.exp(-np.arange(480)/60); return np.stack([x+c*.8,np.roll(x,300)+c*.8],1).astype(np.float32)
def syn_sparkle():
    o=np.zeros((int(1.4*SR),2),np.float32); r=np.random.RandomState(3)
    for i,f in enumerate((1568,2093,2637,3136,4186)): y=tone(f,.9,.002,6,((1,1),(2.76,.25))); p=int(i*.055*SR); pn=pan(y,r.uniform(-.7,.7)); o[p:p+len(y)]+=pn
    return o
def syn_pop():
    t=np.arange(int(.12*SR))/SR; x=np.sin(2*np.pi*np.cumsum(420+900*t/.12)/SR)*np.exp(-26*t); return np.stack([x,x],1).astype(np.float32)
def syn_flick():
    o=np.zeros((int(1.3*SR),2),np.float32); r=np.random.RandomState(6)
    for p in (.02,.11,.17,.34,.41,.62,.68,.74,.95):
        n=int(.03*SR); y=(np.sign(np.sin(2*np.pi*120*np.arange(n)/SR))*.25+r.randn(n)*.4)*np.exp(-np.arange(n)/400); i=int(p*SR); o[i:i+n]+=filt(y,600,7000)[:,None]
    return o
SYN=dict(boing=syn_boing,screw=syn_screw,on=syn_on,sparkle=syn_sparkle,pop=syn_pop,flick=syn_flick)
# "Pop Goes the Weasel" (public domain) for the truck, music box with a tired speaker
def jingle(dur,warble=.004,stop=None):
    n=dict(C=523.25,D=587.33,E=659.25,F=698.46,G=783.99,A=880,B=987.77,c=1046.5,d=1174.66); q=[('C',2),('C',1),('D',2),('D',1),('E',1),('G',1),('E',1),('C',3),('C',2),('C',1),('D',2),('D',1),('E',3),('C',3),('C',2),('C',1),('D',2),('D',1),('E',1),('G',1),('E',1),('C',3),('A',3),('D',2),('F',1),('E',3),('C',3)]
    u=.165; tot=sum(b for _,b in q)*u; o=np.zeros(int((tot+1.5)*SR),np.float32); p=0
    for i,(a,b) in enumerate(q):
        y=tone(n[a],1.2,.002,4.2,((1,1),(2,.35),(4.1,.2),(6.8,.08))); k=int(p*SR); o[k:k+len(y)]+=y[:len(o)-k]
        if i%2==0: y=tone(n[a]/2 if a!='G' else 392,.9,.002,5,((1,.5),(2,.2))); o[k:k+len(y)]+=y[:len(o)-k]
        p+=b*u
    lp=int(tot*SR); m=int(dur*SR)+lp; out=np.zeros(m+len(o),np.float32); k=0
    while k<m: out[k:k+len(o)]+=o; k+=lp
    t=np.arange(int(dur*SR)); sp=1+warble*np.sin(2*np.pi*.9*t/SR)
    if stop: sp*=np.clip((dur-t/SR)/stop,0.02,1)**.8
    ps=np.cumsum(sp); i=ps.astype(int); f=ps-i; x=out[i]*(1-f)+out[i+1]*f; return filt(np.tanh(x*.9),420,3400)
def w(id,word): return word_t(D[id],word,T)
def at(id,a):
    if isinstance(a,(int,float)): return T[id][0]+a
    if a.startswith('end') : return T[id][1]+float(a[3:] or 0)
    return w(id,a)
# (line, anchor, name, dB, options)
CUES=[
('a1','end+.05','spoon',-6,{}),('a1','end+.12','gasp1',-10,dict(dur=1.0)),('a1','end+.95','clink',-9,{}),
('a3',.02,'whoosh1',-14,{}),('a3','burp','burp2',-8,{}),('a3','drive','enginestart',-14,dict(dur=1.6)),('a4','dog\'s','dogbark',-12,dict(off=12.7,dur=.6)),('a4','couch','toycar',-15,dict(dur=2.4)),
('a5','never#2','splash',-9,{}),('a5','lost','splash',-7,dict(r=.85)),('a5','not','whoosh1',-16,{}),('a6',-.12,'swoosh1',-12,{}),
('a7','end+.25','rocket2',-11,{}),('a7','end+.55','crashmetal',-6,{}),('a7','end+.62','crashwood',-8,dict(off=1.6)),('a7','end+.95','metalbang',-15,dict(off=2.9,dur=.8)),('a8','end+.05','coin',-20,{}),
('a10','end+.3','thud3',-8,dict(r=.7)),('b1',0,'swoosh2',-14,{}),('b1','bunk','kidslaugh',-22,{}),('b1','ladders','stepswood',-17,dict(dur=1.2)),('b1','towel','scratch',-13,{}),('b3','except','sparkle',-15,{}),('b3','crayon','scribble',-19,dict(dur=.8)),
('b4','stick#2','swoosh3',-11,{}),('b5','end+.02','gleam',-20,dict(off=1.4)),('b6','cereal','swoosh2',-15,{}),('b6','eat','bite',-13,dict(off=.8,dur=.7)),('b7',-.15,'pop',-14,{}),('b8','end+.05','bite2',-14,dict(dur=.8)),('b9',-.05,'swoosh1',-16,{}),('b9','not#2','pop',-15,{}),('b11',0,'swoosh2',-14,{}),('b12',-.1,'whoosh1',-12,{}),('b13',.05,'scratch',-10,dict(dur=.7)),
('b14',0,'swoosh1',-17,{}),('b14','cuts','cutlery1',-12,{}),('b14','glove','thud3',-14,{}),('b16','end-.1','runwood',-10,dict(off=4.3,dur=1.1)),('b16','end+.0','whoosh1',-10,{}),('b17',.3,'runaway',-15,{}),
('c1','floor','bubbles',-13,dict(off=8.5,dur=6)),('c1','lava','gasp2',-15,dict(dur=.8)),('c1','lava','boing',-14,{}),('c4','end+.02','camera',-11,dict(dur=.3)),('c4','end+.05','bikebell',-13,dict(dur=.9)),('c5','slap','slap1',-9,{}),('c5','slap','slap2',-13,{}),('c5','never','whoosh1',-13,{}),('c5','never','boing',-17,{}),
('c6','stick','harp',-17,dict(dur=3)),('c8','punch','whoosh1',-12,{}),('c9','end+.05','slap2',-9,dict(r=.75)),('c9','end+.06','thud3',-14,{}),('c11','scrape','skate',-13,{}),('c11','scrape','crashwood',-13,dict(off=1.7)),('c15','pokes','pop',-9,{}),('c17','ask','swoosh2',-16,{}),('c20','band','rip',-14,dict(off=1.9,dur=.7)),
('c21','tooth','pop',-12,{}),('c21','turns','sparkle',-14,{}),('c21','dollars','coin',-13,{}),('c21','frog','frog',-9,{}),('c21','different','pop',-12,dict(r=.8)),('c22','hair','swoosh1',-17,{}),('c23','diagram','paper1',-13,dict(dur=.9)),('c24','ladders','stepswood',-18,dict(dur=1)),('c24','zip','zipper',-8,{}),
('c25','looked','cricket1',-99,{}),('c25','built','crashwood',-18,dict(off=.0)),('c25','built','knock',-17,{}),('c25','castle','cheer2',-19,dict(off=2,dur=2.4)),('c26','end-.02','cannon',-6,{}),('c26','end+.35','crashwood',-10,dict(off=1.6)),('c27','dragon','whoosh2',-9,{}),('c27','tower','flick',-99,{}),('c29','rescued','cheer1',-19,dict(off=3,dur=3)),('c29','tired','thud2',-10,{}),
('d1','line','marker',-9,dict(dur=1)),('d3','lines','swoosh1',-20,{}),('d3','moves','marker',-12,dict(dur=.6)),('d4','stop','swoosh1',-25,{}),('d7','race','swoosh2',-14,{}),('d7','end-.1','runaway',-12,{}),
('e1','birthday','cheer2',-17,dict(off=2,dur=1.6)),('e2','one','sparkle',-20,{}),('e2','end+.05','tock',-14,dict(off=4,dur=1.0)),('e5','shopping','skate',-14,{}),('e5','rocket','gleam',-22,{}),('e6',.1,'rocket1',-10,dict(off=5.9,dur=2.9)),('e6','end+.0','explosion',-9,{}),('e6','end+.05','whoosh1',-7,{}),
('e7','fence','crashwood',-7,dict(off=1.65)),('e7',.02,'thud2',-9,{}),('e7','neighbor','crashwood',-8,dict(off=1.65,r=.88)),('e7','cow','cow1',-10,dict(off=.8,dur=1.5)),('e7','surprised','cow2',-8,dict(off=.85,dur=1.4)),('e8',-.25,'crashmetal',-12,{}),
('f1','drives','van',-17,dict(off=1.3,dur=1.2)),('f2',-.1,'coin',-26,{}),('f5','end+.05','coin',-99,{}),('f8','hole','thud3',-15,dict(r=.6)),('f8','baseball','whoosh2',-13,{}),('f9',0,'swoosh1',-20,{}),('f10','same','camera',-18,dict(dur=.3)),('f10','cloud','camera',-18,dict(dur=.3)),('f11','seven','tock',-6,dict(off=2.0,dur=.9)),('f11','seven#2','tock',-5,dict(off=3.0,dur=.9)),('f11','seven#3','tock',-4,dict(off=4.0,dur=1.2)),
('g1','end+.05','gasp2',-15,dict(dur=1)),('g2',-.2,'swoosh1',-20,{}),('g4',-.1,'dooropen',-18,dict(off=2.8,dur=1.2)),('g6','end+.0','kidslaugh2',-15,{}),('g7','once','flick',-13,{}),('g8',0,'swoosh2',-13,{}),('g8','fences','thud2',-14,{}),('g8','hedges','leaves',-13,dict(off=4.8,dur=.9)),('g8','fifty','camera',-13,dict(dur=.4)),('g8','eighty','scratch',-16,dict(dur=.5)),('g8','summer','gleam',-18,dict(off=1.8)),('g8','every','runwood',-17,dict(off=2,dur=3)),('g10','candy','coin',-12,{}),('g12','baby','babylaugh2',-12,dict(off=8.2,dur=1.8)),
('h1','climb','woodcreak',-14,dict(off=1.8,dur=1.2)),('h2',0,'stepswood',-15,dict(dur=3)),('h2','last','woodcreak',-17,dict(off=2.0,dur=1)),('h9',-.4,'dooropen',-20,dict(off=2.8,dur=1.2)),('h10',0,'harp',-23,dict(dur=4)),
('i1',-.6,'thud2',-18,{}),('i4','takes','leaves',-20,dict(off=5,dur=.7)),('i4','ball','thud3',-20,{}),('i5','wagon','squeak',-22,dict(off=6,dur=1.2)),('i5','stop','babycry',-19,dict(off=1.6,dur=2.4)),('i7',-.15,'whoosh1',-9,{}),('i7','end+.05','glass2',-6,{}),('i7','end+.05','bulbsmash',-9,dict(off=12.6,dur=.8)),('i7','end+.7','clink',-22,{}),('i8',-.3,'babylaugh2',-10,dict(off=8.2,dur=2)),('i9','dark','flick',-20,{}),
('j1','meeting','gavel',-9,dict(off=1.15,dur=1.4)),('j1','vote','gavel',-9,dict(off=1.15,dur=1.4)),('j3','end+.1','tock',-14,dict(off=5,dur=1.2)),('j8','picks','clink',-18,{}),('j8','cereal','cereal',-18,dict(dur=.9)),('j11','itchy','scribble',-24,dict(dur=.7)),
('k1','light','flick',-20,{}),('k3',-.1,'squeak',-20,dict(off=6.2,dur=.6)),('k4','boy','thud3',-13,{}),('k4','boy#2','thud3',-12,dict(r=1.12)),('k4','boy#3','thud3',-11,dict(r=1.26)),('k5',-.2,'woodcreak',-18,dict(off=2,dur=1)),('k7','goes','stepswood',-16,dict(dur=1.4)),('k7','reaches','swoosh1',-19,{}),('k7','inch','boing',-20,{}),('k8',0,'woodcreak',-20,dict(off=3.5,dur=1.6)),
('k10','end+.02','sneeze2',-3,{}),('k10','end+.05','thud1',-9,dict(dur=1)),('k10','end+.35','swoosh1',-10,{}),('k10','end+.5','sparkle',-15,{}),('k10','end+.4','crashwood',-13,dict(off=1.5)),('k11',-.1,'gasp2',-12,dict(dur=1.2)),
('k12','dog','boing',-10,{}),('k12','dog','dogbark',-15,dict(off=12.7,dur=.5)),('k12','cast','knock',-9,dict(off=.75,dur=.3)),('k12','cast','boing',-14,dict(r=1.15)),('k12','stick#2','bat',-7,dict(off=.62)),('k12','helmet','clink',-9,{}),('k12','cereal','bite',-13,dict(off=.8,dur=.6)),('k12','pops','pop',-7,{}),('k12','captain','whoosh2',-11,dict(r=.6)),
('k13',-.1,'slap2',-9,dict(r=.7)),('k13',-.1,'thud3',-7,{}),('k13','end-.1','cheer1',-10,dict(off=2.6,dur=3.4,fo=1.4)),('k14','end+.1','clink',-20,{}),('k15',.3,'stepswood',-17,dict(dur=1.4)),
('k18','one','screw',-7,{}),('k18','two','screw',-6,dict(r=1.08)),('k18','end+.45','flick',-9,{}),('k18','end+1.75','on',-7,{}),('k18','end+1.75','hum',-28,dict(off=5,dur=5,fo=2)),('k18','end+1.8','gasp1',-17,dict(dur=1.3)),
('m3','end+.2','sparkle',-17,{}),('m4','home','runaway',-22,{}),('m5',-.2,'clink',-17,{}),('m5','end+.1','bite',-18,dict(off=.8,dur=.6)),('m8','end+.05','sniffg',-16,{}),('m10','end+.18','slap2',-15,dict(r=.8)),('m13','know','kids2',-20,dict(off=19,dur=3)),('m13','anyway','sparkle',-26,{}),
('m15','treehouse','woodcreak',-19,dict(off=2,dur=1.4)),('n1','five','stepswood',-16,dict(dur=1.6)),('n2',-.55,'dooropen',-9,dict(off=2.6,dur=1.4)),('n3','wagon','squeak',-24,dict(off=6,dur=1)),('n3','tie','zipper',-21,{}),('n5','end+.35','sob',-21,dict(off=3.6,dur=1.6)),
('n7','wagon','squeak',-19,dict(off=6,dur=1.5)),('n7','wrote','paper1',-15,dict(dur=1)),('n8','forty','crowdlaugh',-21,{}),('n8','cried','babylaugh',-13,{}),('n10','end+.15','rocket2',-21,{}),('n10','end+.35','crashmetal',-19,{}),('n11',.4,'paper1',-19,dict(dur=.8)),('n11','fork','cutlery3',-13,dict(off=2.9,dur=.6)),('n11','fork','sparkle',-18,{}),
('o2','shorter','boing',-18,dict(r=1.2)),('o3','stick','thud3',-20,{}),('o3','end+.7','stepswood',-15,dict(off=1.6,dur=.7)),('o8','pie','cutlery2',-12,{}),('o8','circled','marker',-9,dict(dur=.9)),('o9','end+.35','leaves',-20,dict(off=5,dur=.8)),
('o10','judge','gavel',-9,dict(off=1.15,dur=1.2)),('o10','nine','cheer1',-14,dict(off=2.6,dur=5,fo=1.5)),('o11','end+.0','splash',-13,{}),('o12','end+.05','rocket1',-9,dict(off=5.9,dur=2.9)),('o12','end+.0','whoosh1',-9,{}),('o12','end+.75','crashwood',-7,dict(off=1.65)),('o12','end+.8','crashmetal',-9,{}),('o14',0,'thud1',-12,dict(dur=.8)),('o14','six','woodcreak',-19,dict(off=2,dur=1)),('o15','end+.1','sparkle',-15,{}),
('p1','play','kidslaugh',-18,{}),('p1','comes','flick',-17,{}),('p1','comes','on',-10,{}),('p2','stop','swoosh1',-25,{}),('p5','end+.1','cheer1',-9,dict(off=2.6,dur=5.5,fo=2)),('p6',0,'runwood',-13,dict(off=3,dur=4)),('p6','canes','knock',-17,{}),('p7','table','plates',-19,dict(off=2.6,dur=1.6)),('p7','forks','cutlery3',-13,dict(off=2.6,dur=1.2)),('p7','june','clink',-12,{}),('p7','june','applause',-19,dict(off=1.4,dur=4,fo=1.5)),('p8','end+.2','slap2',-14,dict(r=.8)),('p8','end+.3','crowdlaugh',-20,{}),
('p9','five','firework2',-13,dict(off=.5)),('p9','five','fworks',-17,dict(off=4,dur=5,fo=1.5)),('p11','end+.35','thud2',-11,{}),('p11','end+.4','sniffg',-99,{}),
]
AMB=[ # name,start,end,dB
('birds','a9','a10',-27),('kids2','b1','b3',-29),('birds','b17','c1',-27),('birds','c11','c20',-27),('kids2','c25','c29',-28),('birds','d4','d4',-30),('windhowl','d4','d7',-19),('birds','e5','f1',-28),('kids2','e5','e8',-31),
('birds','f1','f12',-30),('birds','g3','g8',-28),('windhowl','h1','h11',-17),('leaves','h1','h3',-25),('birds','i5','i9',-30),('birds','k1','k18',-30),('crickets','m1','n5',-25),('leaves','m11','m15',-31),('tock','n6','n11',-26),('birds','o1','o15',-22),('kids2','p1','p1',-27),('crickets','p2','p11',-27)]
MUS=[ # track, start(line,anchor), end(line,anchor), dB, offset
('Monkeys Spinning Monkeys',('a3',-.05),('a7','end+.3'),-19,0,.05,.25),
('Heartwarming',('a9',-.2),('a10','end+.3'),-22,0,.4,.5),
('Carefree',('b1',-.1),('b12','end+.0'),-20,0,.1,.1),
('Wholesome',('b14',-.2),('b17','end+.6'),-22,0,.5,.6),
('Fluffing a Duck',('c1',-.05),('c10','end+.6'),-20.5,0,.1,.6),
('Life of Riley',('c11',-.1),('c24','end+.4'),-22,0,.1,.7),
('Merry Go',('c25',-.05),('c29','end+.9'),-19.5,0,.2,1.0),
('Garden Music',('d1',-.1),('d4','stop'),-22,3,.6,1.0),
('Sneaky Snitch',('e1',-.1),('e2',-.15),-21,0,.2,.2),
('Hidden Agenda',('e4',-.1),('e6',.15),-21,0,.2,.15),
('Scheming Weasel faster',('e6','end+.05'),('e8',-.3),-15,0,.03,.2),
('River of Io',('f8',-.2),('g2',-.2),-21,4,1.5,1.5),
('Dreamy Flashback',('g3',-.2),('g9','end+.5'),-20,0,.3,1.0),
('Gymnopedie No 1',('g10',-.2),('g12','end+.9'),-19,0,.8,1.2),
('Enchanted Valley',('h9','end+.0'),('i1',.3),-18,12,1.2,1.5),
('At Rest',('i4',-.3),('i15','end+1.0'),-19,4,1.2,1.5),
('Frozen Star',('j3',.0),('j5',-.4),-20,4,1.5,1.0),
('Touching Moments Two - Higher',('j6',-.1),('j11','end+1.0'),-18,0,.6,1.2),
('Sneaky Snitch',('k1',.4),('k9',-.1),-21,0,.2,.15),
('Prelude and Action',('k11','end+.3'),('k13',-.12),-19,17,.4,.04),
('Heartwarming',('k14',-.3),('k18','end+.3'),-20,0,.8,.6),
('Enchanted Valley',('k18','end+1.75'),('m4',.2),-18.5,27,.1,2.0),
('Gymnopedie No 1',('m4',.6),('m14',-.9),-18.5,0,1.5,1.0),
('Long Note Two',('m15',-.2),('n2',-.8),-20,8,1.5,1.0),
('Touching Moments Two - Higher',('n3',-.1),('n5',-.2),-20,40,1.5,.8),
('Bittersweet',('n5','end+.2'),('n7','boxes'),-20.5,.2,.5,1.5),
('Porch Swing Days - slower',('n7','end+.0'),('n11','end+1.3'),-22.5,0,1.2,1.6),
('Somewhere Sunny',('o1',.2),('o3','stick'),-20.5,0,.5,1.2),
('Touching Moments Two - Higher',('o7',-.2),('o10',.1),-18,0,1.2,1.0),
('Americana',('o10','dads'),('o12',-.1),-17,33,.5,.2),
('Achaidh Cheide',('o14',-.05),('p1','sky'),-21,0,.3,1.5),
('Wholesome',('p2',-.2),('p5',-.3),-22,0,1.0,.8),
('Heartwarming',('p5','end+.05'),('p9','end+1.4'),-17.5,0,.1,1.6),
]
def music():
    b=bus(); P=json.load(open(S+'mw/l.json'))
    for n,a,z,g,off,fi,fo in MUS:
        t0,t1=at(*a),at(*z); d=t1-t0
        if d<.3: print('MUS short',n,a,z,d); continue
        x,_=sf.read(S+f'mw/{n}.wav',start=int(off*SR),frames=int((d+fo*.5)*SR),dtype='float32'); 
        if len(x)<(d-.5)*SR: x=np.concatenate([x,x,x])[:int(d*SR)]
        i,o=int(fi*SR),int(fo*SR); x=x.copy(); x[:i]*=np.linspace(0,1,i)[:,None]; o=min(o,len(x)); x[-o:]*=np.linspace(1,0,o)[:,None]**1.5
        e=(x[:len(x)//4800*4800].reshape(-1,4800,2)**2).mean((1,2)); lv=10*np.log10(np.mean(e[e>e.max()*.02])+1e-9); add(b,x,t0,-28.5+(g+20)*.9-lv)
    return b
def main(out):
    V,far=voices(); FX=bus(); A=bus(); M=music()
    for id,a,n,g,o in CUES:
        if g<-90: continue
        try: t=at(id,a)
        except KeyError as e: print('CUE?',e); continue
        add(FX,sfx(n,**o),t,g+2.5)
    for n,a,z,g in AMB:
        t0,t1=T[a][0]-.3,T[z][1]+.6; x,sr=sf.read(S+f'sfx/{n}.wav',dtype='float32'); x=x if x.ndim==2 else np.stack([x,x],1)
        if sr!=SR: x=resample_poly(x,SR//np.gcd(SR,sr),sr//np.gcd(SR,sr),axis=0).astype(np.float32)
        x=filt(x,120 if 'wind' not in n else 60); x/=np.sqrt((x**2).mean())+1e-6; f=int(.8*SR); e=x[:-f].copy(); r_=np.linspace(0,1,f)[:,None]; e[:f]=e[:f]*r_+x[-f:]*(1-r_); k=int((t1-t0)*SR); y=np.tile(e,(k//len(e)+1,1))[:k]; y=np.clip(y,-6,6); q=int(.7*SR); y[:q]*=np.linspace(0,1,q)[:,None]; y[-q:]*=np.linspace(1,0,q)[:,None]; add(A,y,t0,g-6 if n!='windhowl' else g-5)
    # the truck
    J=[(T['f1'][0]+1.0,T['f8'][0]+1.2,-25,None),(T['k3'][0]-.2,T['k4'][0]+.5,-29,None),(T['m4'][0]+1.5,T['m14'][0]-.35,-37,1.6),(T['p10'][1]+.45,END-1.0,-19,None)]
    for a,z,g,st in J:
        y=jingle(z-a,stop=st); y/=np.sqrt((y**2).mean()); f=int(.25*SR if a>T['p10'][0] else .8*SR); y[:f]*=np.linspace(0,1,f); 
        if not st: f=int(.8*SR); y[-f:]*=np.linspace(1,0,f)
        if a<T['g1'][0]: y*=np.interp(np.arange(len(y))/SR+a,[T['f1'][0],w('f1','this'),T['f8'][0],T['f8'][0]+1.2],[.25,1,1,.0])
        if a>T['m4'][0] and st: y*=np.interp(np.arange(len(y))/SR+a,[T['m4'][0],T['m13'][0],T['m14'][0]],[.6,1,2.6])
        add(A,wet(y.astype(np.float32),'room',.3),a,g)
    # duck music and ambience under speech
    h=480; e=np.abs(V).max(1); n=NS//h; e=e[:n*h].reshape(n,h).max(1); act=(e>.02).astype(np.float32); act=np.convolve(act,np.ones(25)/25,'same')>.12; s=np.zeros(n); v=0
    for i in range(n): tg=1. if act[i] or (i+12<n and act[i+12]) else 0.; v+=(tg-v)*(.10 if tg>v else .022); s[i]=v
    g=np.interp(np.arange(NS),np.arange(n)*h,s)[:,None].astype(np.float32)
    M*=10**(-(8.5*g-1.0)/20); A*=10**(-(3*g+4.5)/20); FX*=10**(-1.5*g/20)
    ga=g[:,0]>.8
    def r_(b,mk): return 10*np.log10((b[mk]**2).mean()+1e-12)
    print('speech  V %.1f far %.1f M %.1f FX %.1f A %.1f'%tuple(r_(b,ga) for b in(V,far,M,FX,A))); gb=g[:,0]<.2; print('gaps    M %.1f FX %.1f A %.1f'%tuple(r_(b,gb) for b in(M,FX,A)))
    for n,a,z,*_ in MUS:
        i,j=int(at(*a)*SR),int(at(*z)*SR); q=np.zeros(NS,bool); q[i:j]=1; q1=q&ga
        if q1.any(): print(f"{n[:22]:22} {a[0]}-{z[0]} V-M {r_(V,q1)-r_(M,q1):.1f}",end=' | ')
    print(); mix=V+far+FX+M+A
    import pyloudnorm as pl
    m=pl.Meter(SR); lu=m.integrated_loudness(mix); mix*=db(-14.3-lu)
    # lookahead limiter at -1.2 dBFS
    c=db(-1.4); pk=np.abs(mix).max(1); q=48; n=len(pk)//q; p=pk[:n*q].reshape(n,q).max(1); gr=np.minimum(1,c/np.maximum(p,1e-6)); from_=np.minimum.reduce([np.roll(gr,-k) for k in range(5)]+[np.roll(gr,k) for k in range(3)]); y=np.zeros(n); v=1
    for i in range(n): v=min(from_[i],v+(1-v)*.012); y[i]=v
    y=np.convolve(np.pad(y,2,'edge'),np.ones(5)/5,'valid'); mix*=np.interp(np.arange(len(mix)),np.arange(n)*q+q/2,y)[:,None]; mix=np.clip(mix,-c*1.05,c*1.05)
    sf.write(out,mix,SR,subtype='PCM_24'); print('LUFS',round(m.integrated_loudness(mix),2),'peak',round(20*np.log10(np.abs(mix).max()),2),'dur',round(len(mix)/SR/60,2),'min','raw',round(lu,1))
    for nme,b in(('V',V),('FX',FX),('M',M),('A',A)): print(nme,round(m.integrated_loudness(b+1e-9),1))
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else S+'out/mix.wav')
