"""Music + original waltz motif + SFX under the voice."""
import os,sys,json,subprocess,random,re,numpy as np,soundfile as sf
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,W+'/src')
import audio as A,audio_bh as B,shots
from audio import *
from scipy.signal import resample_poly
TL=json.load(open(W+'/tl.json'));SH=TL['shots'];T=TL['total'];AT={s['id']:s for s in SH};N=int(T*SR)
a=lambda i:AT[i]['a']; b=lambda i:AT[i]['b']; ln=lambda i,j:AT[i]['lt'][j][0]; le=lambda i,j:AT[i]['lt'][j][1]
mus=np.zeros((N+SR*8,2),np.float32)
def dec(f,ss=0,sr=SR):
    x=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f,'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(x,np.float32).reshape(-1,2).copy()
def rms(x): return float(np.sqrt((x**2).mean())+1e-9)
def track(name,t0,t1,db=0,ss=0,fi=.3,fo=1.0):
    x=dec(f'{W}/music/{name}.mp3',ss);nz=np.nonzero(np.abs(x).max(1)>.02)[0];x=x[nz[0]:];n=int((t1-t0+fo)*SR)
    while len(x)<n: x=np.concatenate([x[:-SR],x])
    x=x[:n]/rms(x[:n])*.1*10**(db/20);g=np.ones(n,np.float32);f=int(fi*SR);g[:f]=np.linspace(0,1,f);o=int(fo*SR);g[-o:]*=np.linspace(1,0,o)
    i=int(t0*SR);j=min(len(mus),i+n);mus[i:j]+=(x*g[:,None])[:j-i]
# ---- original waltz (the lullaby Grandpa hums): melody note,beats
MEL=[('E5',2),('D5',1),('C5',2),('G4',1),('A4',2),('C5',1),('G4',3),('F4',1),('A4',1),('C5',1),('E5',2),('D5',1),('D5',3),('B4',3),
     ('E5',2),('D5',1),('C5',2),('G4',1),('A4',2),('C5',1),('F5',3),('E5',1),('D5',1),('C5',1),('B4',2),('D5',1),('C5',6)]
HAR=['C','C','F','C','F','C','G','G','C','C','F','F','C','G','C','C'];CH={'C':('C3',['E3','G3','C4']),'F':('F2',['F3','A3','C4']),'G':('G2',['F3','G3','B3'])}
def hum(f,d,g=1,form=(500,1100)):
    t=tt(d);v=1+.012*np.sin(2*np.pi*5.2*t)*np.clip(t*2,0,1);ph=2*np.pi*np.cumsum(f*v)/SR;x=sum(np.sin(k*ph)/k**1.5 for k in range(1,9))
    x=lp(x,900)+.4*bp(x,form[0]*.8,form[1]);return x*env_adsr(len(t),.09,.1,.85,min(.18,d*.4))*.3*g
def waltz(t0,bpm,bars,layers,db=0,pan=0,shift=0,start=0):
    tr=Track(bars*3*60/bpm+6);q=60/bpm;p=0;t=0;lim=(start+bars)*3
    for n,d in MEL*3:
        if t>=lim: break
        if t>=start*3:
            f=midi(nm(n)+shift);at=(t-start*3)*q
            if 'box' in layers: tr.add(bell_tone(f*2,2.4),at,.5,.1)
            if 'pno' in layers: tr.add(pluck(f,2.6,.55,1.4),at,.75,-.1);tr.add(pluck(f/2,2.6,.5,1.4),at,.25,-.1)
            if 'str' in layers: tr.add(pad([f,f*2],d*q+.35,.14,.4,.8,1),at,.42,.15)
            if 'hum' in layers: tr.add(hum(f/4,d*q*.97),at,.9)
            if 'boy' in layers: tr.add(hum(f/2,d*q*.95),at,.55)
            if 'baby' in layers:
                for k in range(5): tr.add(hum(f*(1+.006*(k-2)),d*q*.95,1,(900,2200)),at+.03*k+.02*rng.random(),.16,(k-2)*.35)
        t+=d
    for k in range(bars):
        root,cs=CH[HAR[(start+k)%16]];at=k*3*q
        if 'oom' in layers: tr.add(bass(midi(nm(root)+shift),q*1.2),at,.5);[tr.add(pluck(midi(nm(c)+shift),.8,.6,4),at+j*q,.28,.2) for j in(1,2) for c in cs]
        if 'pad' in layers: tr.add(pad([midi(nm(c)+shift) for c in cs]+[midi(nm(root)+shift)],3*q+.8,.5,.8,.5,1),at,.5)
    x=tr.stereo(len(tr.L)).astype(np.float32);x=x/rms(x[:int(bars*3*q*SR)])*.1*10**(db/20);i=int(t0*SR);j=min(len(mus),i+len(x));mus[i:j]+=x[:j-i]
    return t0+bars*3*q
# ---- score
track('Run Amok',0,a('s011')-.05,0,fi=.05,fo=.15)
track('Scheming Weasel faster',a('s012'),b('s014b'),-3)
track('Investigations',a('s015'),a('s020')-.1,-2,fo=.2)
track('Enchanted Valley',a('s023'),a('s029')-.1,-1,fo=.15)
track('Fluffing a Duck',a('s030'),a('s039')-.2,-2,fo=.8)
waltz(a('s042')+.2,96,16,['pno','pad'],-2,start=0) if False else track('Bittersweet',a('s039'),b('s043')-.4,-1,fi=1)
track('Long Note Two',a('s044'),b('s053')-.2,1,ss=20,fi=1)
track('Sneaky Adventure',a('s054'),b('s056d'),-2)
track('Dark Fog',a('s057'),a('s065')-.05,1,ss=8,fi=1.5,fo=.3)
waltz(ln('s065',0)+1.6,92,int((a('s069')-ln('s065',0)-1.6)*92/180)+1,['hum'],-9)
track('Long Note Two',a('s066'),a('s069')-.2,-2,ss=60,fi=1)
track('Heartbreaking',a('s069')+.6,b('s077'),0,fi=1.2)
track('Echoes of Time',a('s078'),a('s084')-.1,0,fi=.8,fo=.2)
track('Hidden Agenda',a('s084'),b('s085c'),-1,fi=.1)
track('Clash Defiant',a('s086')+.4,a('s099')+1.0,1,fi=.6,fo=1.8)
track('Volatile Reaction',a('s101')-.1,a('s106')-.02,2,fi=.1,fo=.05)
track('Scheming Weasel faster',a('s110')+.2,a('s114')-.1,-4,fo=.4)
waltz(a('s114')+.1,88,int((b('s119')-a('s114'))*88/180),['pno','pad'],-1)
q=waltz(ln('s122',0)+.6,104,max(2,int((a('s124')-ln('s122',0)-.6)*104/180)),['boy'],-4)
waltz(a('s124')+.1,104,int((a('s127')-a('s124'))*104/180)+1,['baby','box','pno','pad','oom','str'],2,start=4)
track('At Rest',a('s130')+.3,b('s137')-.5,0,fi=1.5,fo=1.5)
e0=le('s139',0)+.35
waltz(e0,100,int((b('s147')-.6-e0)*100/180),['box','pno','pad','oom','str'],3)
waltz(a('s148'),84,int((b('s149')-a('s148'))*84/180)+1,['pno','pad'],-1)
waltz(a('s150')+.2,80,int((a('s153')-a('s150'))*80/180),['box','pad'],-2)
waltz(a('s154')+.2,84,int((a('s157')-a('s154'))*84/180)+1,['box','pno','pad'],0,start=0)
waltz(a('s157')+.1,108,int((T-a('s157')-1)*108/180)+1,['box','pno','pad','oom','str'],2,start=8)
# ---- sfx
fxb=Track(T+6);R=random.Random(4)
def S(t,x,g=1,p=0): fxb.add(np.asarray(x),max(0,t),g,p)
def nz(d,f1,f2,at=.02,rl=.3,g=.4): x=bp(noise(d),f1,f2);return x*env_adsr(len(x),at,.05,1,min(rl,d*.8))*g
def swish(g=.3): return whoosh(.38,True,g)
def steps(t0,t1,r=5.2,g=.35):
    t=t0
    while t<t1: S(t,nz(.09,120,900,.003,.07,g),1,R.uniform(-.2,.2));t+=1/r+R.uniform(-.01,.01)
def thunder(g=.7): x=lp(noise(2.6),160)*np.exp(-tt(2.6)*1.4)*g*3;x[:2000]+=hp(noise(2000/SR),500)[:2000]*g*.3;return x
def boom(g=.9): return B.sub_boom(g,1.6)
def amb(t0,t1,x_fn,g,fi=.4):
    d=t1-t0;x=x_fn(d);n=len(x);f=int(fi*SR);e=np.ones(n);e[:f]=np.linspace(0,1,f);e[-f:]=np.linspace(1,0,f);S(t0,x*e,g)
def birds(d):
    x=np.zeros(int(d*SR));t=.3
    while t<d-.5:
        for k in range(R.randint(2,4)):
            f=R.uniform(2800,4600);l=.07;u=tt(l);s=np.sin(2*np.pi*(f*u+R.choice([-1,1])*5000*u*u))*np.hanning(len(u));i=int((t+k*.1)*SR)
            if i+len(s)<len(x): x[i:i+len(s)]+=s*.09
        t+=R.uniform(.9,2.4)
    return x+lp(noise(d),500)[:len(x)]*.012
rain=lambda d:hp(noise(d),1800)*.05+bp(noise(d),300,1200)*.05
wind=lambda d:A.wind(d,.12)
fire=lambda d:lp(noise(d),500)*.12+np.where(rng.random(int(d*SR))>.9994,1,0)*rng.standard_normal(int(d*SR))*.5
# cuts: soft swish on energetic cuts only
last=-9
for s in SH:
    t=s['a']
    if s['mood']in('act','fun') and t-last>2.2 and t>1: S(t-.12,swish(.16 if s['mood']=='fun' else .26));last=t
    for c in s['cuts']:
        if s['mood']=='act': S(c-.08,swish(.14))
    p=next(q['p'] for q in shots.load() if q['id']==s['id']) if False else ''
for t in TL['iris']: S(t-.45,whoosh(.7,False,.3))
D=lambda i,o=0:a(i)+o
amb(a('s001'),b('s004'),birds,.8);S(D('s004',.35),B.slide_whistle(.2));S(D('s004',1.0),squish(.5));S(D('s005_2',.0),hit(.5));amb(a('s005_2'),b('s006_1'),fire,.4)
for k in range(8): S(D('s006',.1+k*.19),B.thud(.45))
S(D('s007',.15),B.thud(1));S(D('s007',.2),B.snap(.5));S(D('s007',.3),ding(1800,.3));S(D('s008',.3),whoosh(.6,True,.4));S(le('s008',0)-.5,squish(.7))
amb(a('s009'),b('s010'),fire,1.3);S(D('s009'),boom(.8));S(le('s010',0)-.25,nz(1.6,900,7000,.03,.5,.5));S(D('s011',.1),drop_plink(.3));S(D('s011_1',.1),drop_plink(.3))
S(D('s013',.6),pop(500,.3));S(D('s013_1',.1),B.boing(.2));S(D('s014b',.1),nz(2.2,200,2500,.1,.9,.5));S(D('s014b',.4),squish(.5));S(ln('s015',0)-.2,B.lower_swoosh(.2))
S(D('s017',.2),B.thud(.4));S(D('s018',.1),chime_sparkle(.4));S(ln('s018',0)+2.6,ding(1568,.3));S(D('s019'),chime_sparkle(.4));S(D('s020',.1),hit(.6));S(D('s022',.12),B.thud(.8));S(D('s022',.3),B.boing(.3));S(D('s023'),ding(1318,.2))
S(D('s024'),chime_sparkle(.35));S(D('s025',.5),chime_sparkle(.3));S(D('s027_1',.1),B.sub_boom(.35));S(D('s029',.15),B.slide_whistle(.22));S(D('s029',1.2),B.thud(.4));S(D('s026a'),pop(700,.3));S(D('s026b',.2),A.crunch(.5))
amb(a('s030'),b('s043'),birds,.6)
for i in('s033','s035','s037','s038e'): S(D(i,.1),ding(1568,.3))
S(D('s038',.1),B.slide_whistle(.2));steps(D('s038',.2),b('s038'),9,.3);S(D('s038a',.1),B.rimshot(.0));S(D('s038b'),B.boing(.25));S(D('s038d',.1),pop(400,.4));S(D('s038e'),chime_sparkle(.4))
S(D('s044',.1),B.lower_swoosh(.2));amb(a('s044'),b('s048'),wind,.8);S(D('s046'),B.space_pad and chime_sparkle(.15));S(D('s047',.05),hit(.9));S(D('s047',.05),boom(.8))
for i in('s049','s050','s051'): S(D(i,.05),pop(450,.3))
for k in range(6): S(D('s052',.3+k*.32),B.thud(.3))
S(D('s053',.1),boom(.5));S(D('s055'),whoosh(.5,True,.3));steps(D('s055',.2),b('s055'),7,.3);S(D('s056',.9),B.boing(.3));S(D('s056a'),riser(b('s056a')-a('s056a'),.25))
for k in range(26): S(D('s056b',.05+k*.06+R.random()*.04),nz(.09,500,3000,.01,.07,.4),1,R.uniform(-.8,.8))
S(D('s056d',1.6),A.crunch(.5));S(D('s058'),boom(1));S(D('s058'),B.rumble(b('s058')-a('s058')+.3,.5));S(D('s059'),B.creak(.8,.2))
for k in range(5): S(le('s059',0)-1.3+k*.22,click(.4),1,(k-2)*.4)
amb(a('s061'),b('s077'),lambda d:crickets(d,.05),.45)
for i in('s063','s064','s065','s066','s067'):
    t=a(i)
    while t<b(i): S(t,heartbeat(.55));t+=.95
S(D('s063',.1),B.creak(1.2,.15));S(D('s067',.3),B.creak(1.4,.4));S(D('s068',.05),boom(.9));S(D('s068',.05),hit(.4));S(D('s071'),chime_sparkle(.3));S(D('s072'),tape_stop(.3))
S(D('s079a',.2),B.creak(1.3,.35));[S(D('s079b',.1+k*.5),shutter(.3)) for k in range(4)] if False else None
S(D('s081'),ding(1760,.4));[S(D('s082',.2+k*.45),clap(.35)) for k in range(4)];S(D('s084'),riser(max(.8,b('s084')-a('s084')-.2),.35));S(D('s085',.05),B.thud(.8));S(D('s085',.15),squish(.6));S(D('s085',.2),B.snap(.3))
S(D('s085a',.1),B.thud(.8));steps(D('s085a'),D('s085a',1.2),7,.35);S(D('s085b',.3),A.crunch(.35))
S(D('s087',.25),thunder(.9));amb(a('s087'),b('s098'),rain,1.5);amb(a('s088'),b('s098'),wind,.8)
for i in('s090_1','s091','s093','s095a'): S(D(i,.2),thunder(.6))
for i in('s090','s095','s096_2'): steps(a(i),b(i),6,.45)
S(D('s092'),riser(b('s092')-a('s092'),.4));S(D('s093',.08),boom(1.1));S(D('s093',.1),whoosh(1.2,False,.6))
S(ln('s094',0)+1.6,click(.6));S(D('s095',.1),nz(.9,600,5000,.05,.5,.35))
for k in range(9): S(D('s096',.1+k*.28),click(.5),1,R.uniform(-.8,.8));S(D('s096',.12+k*.28),bell_tone(midi(72+[0,2,4,7,9,12,14,16,19][k]),1.2),.22,R.uniform(-.6,.6))
S(D('s095a',.1),nz(1.2,150,900,.05,.7,.5));[S(D('s095b',.2+k*.6),nz(.5,300,1800,.1,.3,.35)) for k in range(5)];S(D('s095c',.1),nz(.9,300,2500,.02,.5,.5));S(D('s095c',1.2),B.boing(.25));S(D('s098',.2),nz(.4,400,2500,.02,.25,.4))
amb(a('s099'),b('s100'),wind,1);amb(a('s099')+.5,b('s100'),birds,.5);S(D('s101'),B.rumble(a('s106')-a('s101'),.6,55));S(D('s101'),boom(1));amb(a('s101'),b('s115_1')-0,lambda d:engine_hum(d,42,.3,.3),1.0)
S(D('s102',.1),B.creak(1.2,.5));S(D('s103',.1),whoosh(.5,True,.4));steps(D('s104'),b('s104'),7,.5);S(D('s105',.05),hit(.9));S(D('s106',.02),boom(1.3));S(D('s106',.02),B.thud(1.1));S(D('s106',.6),drop_plink(.2))
S(D('s110',.1),pop(600,.3));S(D('s112',.1),ding(1318,.25));S(D('s113',.1),B.slide_whistle(.2));S(D('s114'),chime_sparkle(.35));S(D('s116',.35),click(.7));S(D('s116',.4),engine_die(.6))
amb(a('s117'),b('s149'),birds,.45);S(D('s120',.1),B.boing(.15));S(D('s121'),riser(1.6,.2));S(D('s121',1.7),chime_sparkle(.4))
S(D('s127',.05),B.thud(1.1));S(D('s127_1'),B.thud(.6));S(D('s127_1',.12),lp(B.thud(.8),200));[S(D('s128',.1+k*.3),nz(.22,200,1800,.01,.15,.5)) for k in range(7)]
S(D('s129',.1),chime_sparkle(.5));S(D('s130',.1),B.creak(.7,.2));S(D('s131',.3),nz(.35,2000,7000,.03,.2,.12));S(D('s136'),chime_sparkle(.2))
S(D('s146'),lp(engine_hum(b('s146')-a('s146'),50,.25,.5),300));S(D('s153'),chime_sparkle(.35));S(le('s154',0)+.05,B.thud(.7));S(le('s154',0)+.32,B.thud(.7))
S(le('s155',0)+.35,B.thud(.55));S(le('s155',0)+.62,B.thud(.55));amb(a('s150'),b('s156'),lambda d:crickets(d,.05),.35);amb(a('s157'),T-.3,birds,.5);S(ln('s158',0)+2.4,ding(1568,.35));S(ln('s158',0)+2.4,pop(700,.4))
sx=fxb.stereo(N).astype(np.float32)
v,vs=sf.read(W+'/build/voice.wav',dtype='float32');v=resample_poly(v,SR//300,vs//300).astype(np.float32)[:N];v=np.pad(v,(0,N-len(v)))
# duck
h=SR//100;en=np.sqrt(np.add.reduceat(v**2,np.arange(0,N,h))/h);ac=(en>.012).astype(float)
from scipy.ndimage import maximum_filter1d
ac=maximum_filter1d(ac,45);g=0;o=[]
for z in ac: g+=(z-g)*(.2 if z>g else .035);o.append(g)
o=np.interp(np.arange(N)/h,np.arange(len(o)),o).astype(np.float32)
mg=10**((-7.5-7.5*o)/20);sg=10**((-3.5*o)/20)
# presence: slight room verb on dream/letter lines comes from the pads; keep voice dry & loud
mix=v[:,None]*1.0+mus[:N]*mg[:,None]*1.25+np.tanh(sx*.55)*sg[:,None]*.42
sf.write(W+'/build/raw.wav',mix,SR,subtype='FLOAT')
pre='highpass=f=45,acompressor=threshold=-18dB:ratio=2:attack=8:release=140:makeup=1.5'
r=subprocess.run(['ffmpeg','-hide_banner','-i',W+'/build/raw.wav','-af',pre+',loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rfind('{'):r.rfind('}')+1])
subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/build/raw.wav','-af',f"{pre},loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true",'-ar','48000',W+'/build/mix.wav'],check=True)
print('ok',T,j['input_i'],'music/voice dB',round(20*np.log10(rms(mus[:N]*mg[:,None]*1.25)/rms(v)),1))
