"""Voice + original synthesised music + sound effects for "What If You Could Enter Someone Else's Dreams?" """
import json,os,sys,re,numpy as np
REPO=os.environ.get('REPO',os.path.abspath('../..'))
sys.path[:0]=[REPO+'/video',REPO+'/blackhole']
from audio import *  # noqa  (synth toolkit already in this repo)
import audio_bh as B
from scipy import signal
from scipy.io import wavfile
import soundfile as sf
TL=json.load(open('timeline.json'));SC=TL['scenes'];DUR=TL['total']
rg=np.random.default_rng(7)
def st(n):return SC[n]['start']
def en(n):return SC[n]['start']+SC[n]['dur']
def S(n,i,o=0):return st(n)+SC[n]['lines'][i]['s']+o
def Z(n,i,o=0):return st(n)+SC[n]['lines'][i]['e']+o
def W(n,i,w,k=0,o=0):
    l=SC[n]['lines'][i];f=[x for x in l['words'] if re.sub("[^a-z']","",x[0].lower()).startswith(w)]
    if len(f)<=k:print('WARN',n,i,w);return st(n)+(l['s']+l['e'])/2+o
    return st(n)+f[k][1]+o
m=Track(DUR+3);fx=Track(DUR+3);amb=Track(DUR+3)
def ev(t,x,g=1.,pan=0.):fx.add(x,max(0,t),g,pan)
# ------------------------------------------------------------ custom sounds
def boop(g=.5):
    d=.55;t=tt(d);f=520+520*np.minimum(1,t/.07);x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
    y=bell_tone(1568,1.6)*.45;o=np.zeros(int(1.7*SR));o[:len(x)]+=x;o[int(.06*SR):int(.06*SR)+len(y)]+=y[:len(o)-int(.06*SR)];return o*g
def dive(d=1.4,g=.5):
    t=tt(d);n=noise(d);x=sum(bp(n,f,f*2)*w for f,w in((180,1.2),(500,.8),(1500,.4)));f=700*np.exp(-t*1.6)+90
    return (x*np.sin(np.pi*np.minimum(1,t/d))**1.2*1.6+.25*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.2))*g
def thunder(g=.8,d=4.):
    t=tt(d);n=noise(d);c=hp(n,1200)*np.exp(-t*14)*.8;r=lp(n,140)*5*np.exp(-t*.9)*(1+.6*lp(noise(d),6)*20);return (c+r)*g
def rain(d,g=.1):return (bp(noise(d),900,7000)*.5+lp(noise(d),500)*.5)*edge_env(int(d*SR),.5)*g
def waves(d,g=.2,p=4.):
    t=tt(d);return lp(noise(d),700)*(.45+.55*np.sin(2*np.pi*t/p)**2)*edge_env(len(t),.6)*g*2
def crowd(d,g=.3):
    t=tt(d);x=np.zeros(len(t));n=noise(d)
    for f,b in((500,250),(900,300),(1500,400),(2600,600)):x+=bp(noise(d),f-b/2,f+b/2)*(1+.4*np.sin(2*np.pi*(1.3+f/900)*t))
    return x*edge_env(len(t),.4)*g*2
def splash(g=.5):
    d=1.6;t=tt(d);return (bp(noise(d),400,6000)*np.exp(-t*3.2)+lp(noise(d),300)*2*np.exp(-t*5))*g
def crash_glass(g=.5):
    d=1.8;o=np.zeros(int(d*SR));t=tt(d);o+=hp(noise(d),2500)*np.exp(-t*7)
    for i in range(26):
        f=rg.uniform(1800,7000);a=int(rg.uniform(0,.9)*SR);q=np.sin(2*np.pi*f*tt(.35))*np.exp(-tt(.35)*14)*rg.uniform(.1,.4);o[a:a+len(q)]+=q[:len(o)-a]
    return o*g
def quack(g=.6,f0=170):
    d=.42;t=tt(d);f=f0*(1-.25*t/d);x=signal.sawtooth(2*np.pi*np.cumsum(f)/SR);return bp(x,500,1900)*np.sin(np.pi*t/d)**.5*g*2.2
def snore(g=.35):
    d=1.35;t=tt(d);x=signal.sawtooth(2*np.pi*(62+10*np.sin(2*np.pi*t/d))*t);r=bp(noise(d)+.5*x,120,900)*(.5+.5*signal.square(2*np.pi*27*t));w=bp(noise(.9),900,2200)*np.sin(np.pi*tt(.9)/.9)*.12
    o=np.zeros(int(2.35*SR));o[:len(t)]+=r*np.sin(np.pi*t/d)**.7;a=int(1.42*SR);o[a:a+len(w)]+=w[:len(o)-a];return o*g
def footsteps(d,rate=5,g=.3,f=500):
    o=np.zeros(int(d*SR)+SR)
    for k in np.arange(0,d,1/rate):
        q=lp(noise(.09),f)*np.exp(-tt(.09)*45)*6;a=int(k*SR);o[a:a+len(q)]+=q
    return o*g
def sizzle(d,g=.05):return hp(noise(d),3500)*(1+.7*np.abs(lp(noise(d),25)*8))*edge_env(int(d*SR),.3)*g
def ecgb(g=.25):return B.beep(980,.11,1.)*g
def flat(d,g=.14):
    t=tt(d);return np.sin(2*np.pi*980*t)*edge_env(len(t),.03)*g
def roar(d=1.6,g=.9,f=58):
    t=tt(d);x=signal.sawtooth(2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/d)+.06*np.sin(2*np.pi*31*t)))/SR)+.8*signal.sawtooth(2*np.pi*f*1.51*t);x=np.tanh(3*(lp(x,900)+.8*bp(noise(d),200,1200)));return x*np.sin(np.pi*np.minimum(1,t/d))**.6*g
def chain(g=.4):
    o=np.zeros(int(1.6*SR))
    for i in range(22):
        f=rg.uniform(900,4200);q=(np.sin(2*np.pi*f*tt(.16))+.6*np.sin(2*np.pi*f*1.47*tt(.16)))*np.exp(-tt(.16)*28)*rg.uniform(.2,.6);a=int((i*.055+rg.uniform(0,.03))*SR);o[a:a+len(q)]+=q
    return o*g
def phone(d,g=.25):
    t=tt(d);x=(np.sin(2*np.pi*1050*t)+np.sin(2*np.pi*1320*t)+.5*np.sin(2*np.pi*2640*t))*(.5+.5*signal.square(2*np.pi*20*t));return x*((t%1.6)<1.)*edge_env(len(t),.02)*g
def munch(g=.35):return crunch(g)
def bark(g=.5):
    d=.2;t=tt(d);f=420*np.exp(-t*4);return (bp(signal.sawtooth(2*np.pi*np.cumsum(f)/SR),300,1800)+.3*bp(noise(d),500,2500))*np.sin(np.pi*t/d)**.6*g*1.8
def dnote(f,d,g=1.):  # distorted guitar power chord
    t=tt(d);x=sum(signal.sawtooth(2*np.pi*f*r*t+p) for r,p in((1,0),(1.004,1),(1.498,2),(2,.5)));x=np.tanh(2.6*lp(x,2600));return lp(x,3800)*env_adsr(len(t),.004,.08,.8,.06)*g*.35
def snare(g=.4):return (bp(noise(.18),700,6000)*np.exp(-tt(.18)*20)+.5*np.sin(2*np.pi*200*tt(.18))*np.exp(-tt(.18)*28))*g*1.6
def crashc(g=.3):return hp(noise(1.8),4000)*np.exp(-tt(1.8)*2.6)*g
def rock(a,b,g=1.,bpm=148,drums_from=None):
    q=60/bpm/2;seq=[40,40,43,40,45,43,40,38]*1;pr=[0,0,3,3,5,5,-2,-2];i=0;t=a
    while t<b:
        bar=i//8;r=midi(40+pr[bar%8]);
        if i%8 in(0,2,3,5,6):m.add(dnote(r,min(q*(2 if i%8 in(0,3,6) else 1),b-t),.9),t,.5*g,.15)
        if i%4==0:m.add(bass(r/1,q*1.8),t,.45*g)
        if i%8 in(0,5):m.add(kick(),t,.65*g)
        if i%8 in(2,6):m.add(snare(),t,.7*g)
        m.add(hat(),t,.6*g,-.3)
        if i%64==0:m.add(crashc(),t,.8*g)
        t+=q;i+=1
# the pancake song : a tiny original tune that returns through the whole story
TUNE=[(67,1),(69,.5),(71,.5),(74,1),(71,1),(72,.5),(71,.5),(69,1),(67,1),(0,1),(67,1),(69,.5),(71,.5),(74,1),(76,1),(74,.5),(71,.5),(69,.5),(71,.5),(67,2)]
def tune(tr,a,b,inst,g=.3,bpm=112,tr_=0,pan=0.,loop=True):
    t=a
    while t<b-.1:
        for n,l in TUNE:
            d=l*60/bpm
            if t>=b-.05:break
            if n:tr.add(inst(midi(n+tr_),d),t,g,pan)
            t+=d
        if not loop:break
        t+=60/bpm
def hum(f,d):
    d=d*.98;t=tt(d);v=1+.008*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.25);p=2*np.pi*np.cumsum(f*v)/SR;x=np.sin(p)+.42*np.sin(2*p)+.18*np.sin(3*p)+.05*np.sin(4*p);return lp(x,900)*env_adsr(len(t),.06,.05,.85,.09)
def radio_i(f,d):return bp(pluck(f,min(1.1,d+.5),1.),500,3000)*1.6
def box_i(f,d):return bell_tone(f*2,1.6)*.8
def pno(f,d):return pluck(f,1.8,.5,1.8)
# ------------------------------------------------------------ scenes
def tunnel(t,d=1.2):ev(t,dive(d+.4,.55));ev(t,chime_sparkle(.25))
# bed1
a=st('bed1');amb.add(crickets(SC['bed1']['dur'],.05),a);cue_night(m,a,W('bed1',4,'floor'))
for k in range(9):ev(S('bed1',0,1.2)+k*2.45,snore(.2 if k else .12),1,.35)
ev(S('bed1',1),pop(500,.2));ev(W('bed1',2,'poke'),whoosh(.35,True,.2));ev(S('bed1',3),hit(.35));ev(W('bed1',4,'touches',0,.15),boop());ev(W('bed1',4,'skin'),riser(1.1,.3));tunnel(W('bed1',4,'disappears',0,.1),1.5)
# pizza
a,b=st('pizza'),en('pizza');cut=S('pizza',7)-.2;cue_roadtrip(m,a+.1,cut,2,138,.95);amb.add(waves(cut-a,.16,1.6),a);ev(a,splash(.45));ev(S('pizza',0),squish(.4));ev(W('pizza',1,'surfing'),whoosh(1.,True,.25));ev(S('pizza',2),pop(700,.3))
D=S('pizza',4);ev(D,riser(.8,.35));ev(S('pizza',5),quack(1.));ev(S('pizza',5,.35),quack(.8,150));ev(W('pizza',5,'forty'),B.sub_boom(.8));ev(W('pizza',5,'ate'),munch(.6));ev(W('pizza',5,'ate',0,.35),munch(.5));ev(S('pizza',6),rimshot(.25) if 'rimshot' in globals() else B.rimshot(.25))
ev(cut,tape_stop(.35));B.drone(m,cut,b,'A1',.75);ev(W('pizza',7,'coat'),B.sub_boom(.5));ev(W('pizza',7,'hood'),hit(.4))
for k in range(8):
    t=W('pizza',7,'no')+k*1.0
    if t<S('pizza',10):ev(t,heartbeat(.4))
ev(S('pizza',10),riser(2.2,.3));ev(W('pizza',11,'scream'),hit(.6));tunnel(S('pizza',12),1.3)
# bed2
a=st('bed2');ev(a+.3,B.thud(1.));ev(a+.32,hit(.4));cue_curious(m,a+1.2,W('bed2',4,'superpower'),100,.85);ev(W('bed2',0,'max',0,.1),B.boing(.3));ev(S('bed2',2),pop(420,.3));ev(S('bed2',3),B.lower_swoosh(.25));t=W('bed2',4,'superpower',0,-.1);ev(t-.9,riser(.9,.25));ev(t,chime_sparkle(.5));final_chord(m,t,['D3','F#3','A3','D4'],.4,2.2)
# hospital 1
a,b=st('hosp1'),en('hosp1');t=a+.3
while t<b-.2:ev(t,ecgb(.09),1,-.4);t+=1.
cue_night(m,a,b);ev(W('hosp1',2,'eyes',1),B.sub_boom(.3)) if len([1 for w in SC['hosp1']['lines'][2]['words'] if w[0].lower().startswith('eyes')])>1 else None
a,b=st('boop'),en('boop');tune(m,a+.2,b+.6,box_i,.16,96);ev(S('boop',1,.12),boop())
a,b=st('hosp1b'),en('hosp1b');t=a+.3
while t<b-.2:ev(t,ecgb(.09),1,-.4);t+=1.
m.add(pad(fz(['A2','E3','C4']),5.5,1.5,1.5,.2),a,.45);ev(W('hosp1b',1,'nothing'),B.sub_boom(.3));ev(S('hosp1b',2,.05),boop());cue_curious(m,S('hosp1b',2,.4),b,100,.6)
# rules
a,b=st('rules'),en('rules');cue_curious(m,a,b,118,1.);[ev(W('rules',i,'rule'),ding(1318*(1+.12*i),.3)) for i in range(3)];ev(W('rules',0,'touch'),boop(.35));ev(W('rules',1,'fall'),B.slide_whistle(.25));ev(S('rules',3),B.thud(.6));ev(S('rules',4),B.rimshot(.35))
# class1
a,b=st('class1'),en('class1');cue_curious(m,a,W('class1',1,'hold'),104,.8);ev(W('class1',1,'naps'),snore(.16),1,.2)
for k in range(5):ev(W('class1',1,'tiptoe')+k*.24,pluck(midi(60+[0,1,2,3,4][k]),.4),.35)
ev(W('class1',1,'boop',0,.05),boop())
# rock
a,b=st('rock'),en('rock');ev(a,B.sub_boom(1.));ev(a,crashc(.5));q=S('rock',7)-.05;amb.add(crowd(q-a,.34),a);rock(a+.05,S('rock',1),1.);rock(Z('rock',1,.05),S('rock',3),.8);ev(Z('rock',1),crowd(2.2,.7));ev(W('rock',2,'fire'),dive(.8,.4));ev(S('rock',3),hit(.6));ev(S('rock',4),B.boing(.25));cue_tense(m,S('rock',3),S('rock',6),.5,bpm=100)
t0=W('rock',6,'whole') ;rock(S('rock',6),q,1.15,160);t=S('rock',6)
while t<q-.1:ev(t,snare(.32),1,.1);t+=60/160/(2 if int((t-S('rock',6))*2)%4 else 4)
ev(q,tape_stop(.5));B.drone(m,q+.5,S('rock',9),'A1',.85);ev(W('rock',7,'turns'),creak(1.) if 'creak' in globals() else B.creak(1.,.2));ev(W('rock',8,'stands'),B.sub_boom(.7));w=W('rock',8,'walking')
for k in range(8):
    if w+k*.55<S('rock',9):ev(w+k*.55,B.thud(.45+.07*k))
ev(S('rock',9),hit(.6));ev(S('rock',9,.4),whoosh(.7,True,.5));tunnel(en('rock')-.7,.8)
# class2
a=st('class2');ev(a+.28,B.thud(1.));ev(W('class2',0,'opens'),B.creak(.5,.12,300,420));cue_tense(m,a+.8,en('class2'),.5,bpm=70);ev(W('class2',1,'fail'),hit(.5))
# dog
a=st('dog');ev(a+.03,boop(.3));g=W('dog',5,'until',0,.1);cue_roadtrip(m,a+.4,g,5,132,.95);r0=W('dog',1,'raining')
for k in range(26):ev(a+.9+k*.42+rg.uniform(0,.2),pop(rg.uniform(260,420),.13),1,rg.uniform(-.7,.7))
ev(W('dog',1,'ninety'),B.sub_boom(.8));ev(S('dog',2,-.25),bark());ev(S('dog',2,-.05),bark());ev(S('dog',3),pop(420,.25));ev(S('dog',4),B.boing(.3));ev(S('dog',4,.4),B.boing(.3))
ev(g,tape_stop(.45));amb.add(wind(S('dog',11)-g,.18),g);B.drone(m,g+.4,S('dog',7),'G1',.85);ev(S('dog',6),B.sub_boom(.8));cue_tension(m,S('dog',7),W('dog',8,'rolls'),150,.9);[ev(S('dog',7,.9)+k*.28,bark(.45)) for k in range(7)];ev(S('dog',8),footsteps(1.6,8,.4));ev(W('dog',8,'rolls'),B.slide_whistle(.28));ev(W('dog',8,'over'),pop(300,.3))
tune(m,S('dog',9),Z('dog',9,.3),box_i,.1,92);ev(W('dog',9,'exactly'),ding(1568,.25));ev(S('dog',10),hit(.45));cue_curious(m,S('dog',10),S('dog',11),120,.6);ev(W('dog',11,'step'),B.thud(.8));ev(W('dog',11,'step'),riser(1.2,.35));ev(W('dog',11,'already'),dive(1.4,.6))
# promo
a,b=st('promo'),en('promo');cue_curious(m,a,b-1.5,124,1.05);ev(a+.1,tape_rewind(.5,.2));[ev(W('promo',0,'first',0,-.1)+k*.12,pop(600+120*k,.35)) for k in range(3)];ev(W('promo',0,'first',1),pop(800,.3));ev(S('promo',1),chime_sparkle(.35));ev(W('promo',1,'sale'),ding(1760,.4));ev(W('promo',1,'sale',0,.15),ding(2093,.4));ev(W('promo',2,'subscribe',0,.3),click(.7));ev(W('promo',2,'subscribe',0,.4),ding(1568,.45));ev(W('promo',2,'because'),B.sub_boom(.5));B.drone(m,W('promo',2,'because'),b,'A1',.7)
# bus
a,b=st('bus'),en('bus');amb.add(engine_hum(b-a,52,.16),a);cue_tense(m,a,W('bus',1,'revenge'),.55,bpm=84);ev(W('bus',1,'he'),snore(.18));ev(W('bus',1,'revenge'),hit(.5));ev(W('bus',1,'boop',0,.05),boop())
# storm
a,b=st('storm'),en('storm');c=W('storm',5,'flat') if False else W('storm',7-2+2-2+2-2,'flat') if False else None
def Sx(i,o=0):return S('storm',i-2,o)
def Zx(i,o=0):return Z('storm',i-2,o)
def Wx(i,w,k=0,o=0):return W('storm',i-2,w,k,o)
calm=Wx(9,'flat');mr=Sx(14);amb.add(rain(calm-a+.5,.2),a);amb.add(waves(calm-a+.5,.34,3.2),a);amb.add(waves(mr-calm,.07,5),calm);amb.add(rain(b-mr,.14),mr);amb.add(waves(b-mr,.28,2.6),mr)
for t in(a+.02,Wx(2,'black',0,.1),Wx(2,'middle'),Sx(4,-.3),Sx(7,-.1),Wx(14,'faster'),Wx(14,'running'),Wx(14,'thunder')):ev(t,thunder(rg.uniform(.45,.8)),1,rg.uniform(-.5,.5))
cue_tension(m,a,Sx(3),112,.8);cue_night(m,Sx(3),Sx(5));cue_warm(m,Sx(5),Sx(9),80);cue_hope(m,Sx(9),Sx(12),92,.6);ev(calm,chime_sparkle(.4));ev(Wx(5,'climb'),splash(.4));ev(Wx(5,'spoon'),ding(1318,.25));[ev(Sx(9)+k*.62,splash(.16),1,-.3) for k in range(4)];ev(Sx(11),B.rimshot(.3));ev(Sx(12),B.sub_boom(.5));B.drone(m,Sx(12),mr,'A1',.7);cue_tension(m,mr,b,150,1.05);ev(Wx(14,'running'),footsteps(2.6,7,.45,900));ev(Sx(15,.5),whoosh(.6,True,.4));ev(en('storm')-.35,splash(.8))
# class3
a,b=st('class3'),en('class3');cue_warm(m,a,b,84);ev(W('class3',0,'pudding'),click(.3))
# bed3
a,b=st('bed3'),en('bed3');cue_tense(m,a,S('bed3',3),.7,bpm=72);ev(W('bed3',0,'same'),hit(.4));m.add(pad(fz(['A2','E3','C4','G4']),b-S('bed3',3)+1,1.5,1.5,.25),S('bed3',3),.5)
ev(W('bed3',3,'boop',0,.05),boop(.4))
# kitchen (lines offset 4)
a,b=st('kitchen'),en('kitchen')
def K(i,o=0):return S('kitchen',i-4,o)
def KZ(i,o=0):return Z('kitchen',i-4,o)
def KW(i,w,k=0,o=0):return W('kitchen',i-4,w,k,o)
br=K(12);amb.add(rain(b-a,.07),a);amb.add(sizzle(br-a,.05),a);tune(m,a+.2,K(8),radio_i,.2,112,0,-.3);m.add(pad(fz(['G2','D3','B3','D4']),7,2,2,.25),a+.2,.25);m.add(pad(fz(['C3','G3','E4']),6,2,2,.25),K(7),.35);m.add(pad(fz(['G2','D3','B3']),5,2,2,.25),K(7,4),.35)
for t in(KW(4,'flipping'),K(6,.2)):ev(t,whoosh(.4,True,.2));ev(t+.72,squish(.25))
ev(KW(8,'window'),B.sub_boom(.45));B.drone(m,K(8),K(9)+3,'E2',.55);h0=KW(9,'humming');tune(m,h0-.1,K(11,.2),hum,.2,92,-12,.15);tune(m,K(10),br,pno,.1,92,0);ev(K(11),hit(.25))
ev(br,B.sub_boom(1.));ev(br,B.rumble(b-br,.5));cue_tension(m,br,b,150,1.15);ev(br+.3,crash_glass(.2));run=KW(12,'run',1);ev(run-.25,footsteps(.8,9,.5));ev(run+.62,crash_glass(.95));ev(run+.5,whoosh(.9,True,.6))
# doors
a,b=st('doors'),en('doors');ev(a,dive(1.4,.5));ev(W('doors',0,'land'),B.thud(.9));cue_night(m,a+.5,S('doors',2,-.5));ev(W('doors',0,'million'),chime_sparkle(.35));ev(W('doors',1,'pulls'),riser(.9,.2));t=W('doors',1,'pulls',0,.65);final_chord(m,t,['G3','B3','D4','G4'],.45,4.);ev(t,chime_sparkle(.3))
cue_curious(m,S('doors',3),S('doors',7,-.1),126,.7);ev(S('doors',5),hit(.3));ev(S('doors',6),B.rimshot(.2));tune(m,S('doors',7),S('doors',8),pno,.24,84);m.add(pad(fz(['G2','D3','B3','D4']),6,1,2,.3),S('doors',7),.45);cue_night(m,S('doors',8),S('doors',10));ev(S('doors',10),pop(600,.3));cue_tense(m,S('doors',10,.3),S('doors',13),.7,bpm=66);ev(W('doors',11,'slammed'),B.thud(1.));ev(W('doors',11,'slammed'),hit(.6));ev(W('doors',11,'yours'),B.sub_boom(.5));ev(W('doors',12,'chains'),chain(.4));m.add(pad(fz(['F2','C3','G#3','C4']),8,1.5,2.5,.25),S('doors',13),.55);ev(W('doors',13,'four'),B.sub_boom(.5))
t=W('doors',14,'one',0);k=0
while t<S('doors',18)+.6:ev(t,lp(kick(.4,150,40),500),.55,rg.uniform(-.8,.8));t+=max(.16,.5-.02*k);k+=1
B.drone(m,S('doors',14),S('doors',18),'A1',.8);ev(W('doors',17,'through'),B.freeze_chime(.25));ev(S('doors',18,-.02),hit(.7));ev(S('doors',18,.1),whoosh(.8,True,.6));ev(S('doors',18,.5),dive(1.2,.5))
# phone
a,b=st('phone'),en('phone');ev(a,phone(W('phone',0,'phone',0,1.0)-a,.22));ev(W('phone',0,'white',0,-.35),B.sub_boom(.7));B.drone(m,W('phone',0,'white'),b+.5,'A1',.8)
[ev(S('phone',1)+k*.85,heartbeat(.45)) for k in range(4)]
# hosp2
a,b=st('hosp2'),en('hosp2');cue_tense(m,a,S('hosp2',2),.65,bpm=70);cue_curious(m,S('hosp2',2),S('hosp2',5),108,.75);ev(S('hosp2',3),pop(400,.25));ev(S('hosp2',4),chime_sparkle(.3));t=S('hosp2',5);k=0
while t<W('hosp2',5,'max'):ev(t,heartbeat(.5));t+=.48
ev(W('hosp2',5,'max'),ding(1318,.3));cue_curious(m,S('hosp2',6),S('hosp2',7),76,.6);ev(S('hosp2',7,-.3),snore(.18));m.add(pad(fz(['D3','F3','A3','D4']),6,2,1.5,.35),S('hosp2',7),.5);ev(W('hosp2',8,'boop',0,.08),boop(.6))
# night
a,b=st('night'),en('night');ev(a,dive(3.,.5));ev(a+2.6,dive(3.,.35));amb.add(wind(b-a,.2),a);ld=Z('night',0,-.7);ev(ld,B.thud(1.));cue_tense(m,a+.2,S('night',3),.9,bpm=66);ev(W('night',1,'something'),B.sub_boom(.9));ev(S('night',2,-.1),roar(1.8,.55));ev(S('night',2,-.1),thunder(.7));B.drone(m,S('night',3),W('night',3,'but'),'C2',.8);c=S('night',4);cue_tension(m,W('night',3,'but'),W('night',4,'stairs'),144,1.1)
ev(W('night',4,'breaks'),B.creak(.5,.4,220,90));ev(W('night',4,'breaks'),B.thud(.8));l=W('night',4,'lightning');ev(l,thunder(1.));ev(l,crash_glass(.2));[ev(c+.3+k*.33,B.thud(.35)) for k in range(12) if c+.3+k*.33<W('night',4,'stairs')]
ev(W('night',4,'nothing'),B.sub_boom(.8));m.add(pad(fz(['D3','A3','D4','F4']),6,2.5,1.5,.4),W('night',4,'nothing'),.5);w0,w1=S('night',5),W('night',5,'monster',0,-.1);[ev(w0+k*(w1-w0)/7,bell_tone(midi(74+[0,3,5,7,10,12,15][k]),1.6),.22) for k in range(7)]
ro=W('night',5,'roars',0,-.1);ev(ro,roar(2.,1.));ev(ro,thunder(.6));ev(ro,B.sub_boom(1.));m.add(pad(fz(['A2','E3','B3']),6,1.,2.,.25),W('night',5,'and'),.5);[ev(S('night',6)+k*.6,heartbeat(.35)) for k in range(5)]
cue_night(m,S('night',7),S('night',9));ds=S('night',9);ev(ds,B.freeze_chime(.35));ev(ds,whoosh(2.2,True,.35));tune(m,ds+.4,S('night',12),box_i,.15,84);m.add(pad(fz(['G2','D3','B3']),9,2,3,.25),ds,.45);cue_night(m,Z('night',9),S('night',12));m.add(pad(fz(['D3','A3','D4']),4.5,1,1.5,.3),S('night',12),.45)
cd=S('night',15);ev(cd,chain(.8));ev(cd+.5,B.thud(1.));ev(cd+.9,B.creak(.4,.3,200,320));ev(cd+1.,hit(.6));final_chord(m,cd+1.,['G3','B3','D4','G4'],.6,4.);ev(cd+1.,chime_sparkle(.5));f=W('night',15,'fall',0,-.2);ev(f,B.sub_boom(1.));amb.add(B.rumble(b-f,.55),f);[ev(f+.3+k*.55,B.thud(rg.uniform(.4,.9)),1,rg.uniform(-.7,.7)) for k in range(18) if f+.3+k*.55<b-.8];cue_hope(m,f+.6,S('night',20),112,.75);ev(S('night',18),riser(S('night',20)-S('night',18),.4));j=S('night',20);ev(j,hit(.9));ev(j,crashc(.5));final_chord(m,j,['D3','F#3','A3','D4','F#4'],.6,3.);ev(j,whoosh(1.6,True,.7))
# hosp3
a,b=st('hosp3'),en('hosp3');rn=S('hosp3',1,-.15);ev(rn,footsteps(2.,6.5,.45));ev(rn+.7,B.thud(.8));cue_tension(m,a,W('hosp3',1,'machine'),140,.6);b0,b1=W('hosp3',1,'beep'),W('hosp3',1,'beep',1);fl=W('hosp3',1,"doesn't",0,-.55);rs=S('hosp3',5,.05)
t=b0-2.85
while t<b0-.4:ev(t,ecgb(.22));t+=.95
ev(b0,ecgb(.45));ev(b1,ecgb(.45));ev(fl,flat(rs-fl,.1)*np.interp(tt(rs-fl),[0,3,6,rs-fl],[1,.8,.35,.2]))
m.add(pad(fz(['F2','C3','G#3','C4']),7,2.5,3,.2),S('hosp3',2),.4);tune(m,S('hosp3',3),Z('hosp3',3,.4),box_i,.12,60,0,0.,False);ev(W('hosp3',4,'touches'),B.sub_boom(.25));ev(rs,boop(.7));t=rs
while t<b-.3:ev(t,ecgb(.25));t+=.62
final_chord(m,rs+.25,['G3','B3','D4','G4'],.5,3.5);cue_hope(m,S('hosp3',6),b+.6,96,.7);tune(m,S('hosp3',7),b+1.2,pno,.22,104)
# end
a,b=st('end'),en('end');q=S('end',10);amb.add(sizzle(S('end',3)-a,.06),a);tune(m,a+.1,S('end',4),radio_i,.2,112,0,-.2);cue_roadtrip(m,S('end',1),S('end',4),7,112,.6);e0=S('end',3,-.1);[ev(e0+.3+k*.16,pop(420+45*k,.28)) for k in range(11)];ev(e0+2.2,gulp(.5));cue_curious(m,S('end',4),S('end',6),104,.7);ev(S('end',5,.1),boop());ev(S('end',5,.75),B.thud(.35));ev(S('end',6),hit(.35));cue_curious(m,S('end',7),q-.4,112,.6);ev(S('end',9),B.boing(.35));ev(q+.1,dive(1.,.35));cue_warm(m,q+.7,b-1.2,96);tune(m,q+.8,b-1.5,pno,.17,108);[ev(W('end',10,'first',1,-.1)+k*.12,pop(600+120*k,.32)) for k in range(3)];pk=Z('end',10,.35);ev(pk,boop(.8));final_chord(m,pk,['G3','B3','D4','G4'],.5,3.)
# scene-change whooshes
for n in TL['order'][1:]:ev(st(n)-.22,whoosh(.42,True,.16))
# ------------------------------------------------------------ mix
N=int(DUR*SR)
def bus(t):return t.stereo(N)
M,F,A=bus(m),bus(fx),bus(amb)
def rev(x,sec=1.1,g=.16):
    n=int(sec*SR);r=np.random.default_rng(3);h=np.stack([lp(r.standard_normal(n),5200)*np.exp(-np.arange(n)/SR*5.5/sec) for _ in range(2)],1);h/=np.sqrt((h**2).sum(0));return x+g*np.stack([signal.fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1)
EX={q['id']:q['ex'] for q in json.load(open('lines.json'))};V=np.zeros((N,2));VR=np.zeros((N,2))
PAN={'N':0,'YOU':-.1,'MAX':.18,'MOM':.15,'DAD':.12,'DEREK':.15,'CRANE':.12,'DOG':.15,'MIA':.1,'LITTLE':.12,'MONSTER':0,'DOC':.1}
for n in TL['order']:
    for l in SC[n]['lines']:
        x,sr=sf.read(f"voc/{l['id']}.wav");x=signal.resample_poly(x,SR,sr) if sr!=SR else x
        a=int((st(n)+l['s'])*SR);k=min(len(x),N-a);p=PAN.get(l['sp'],0);x=x*(.8+.32*min(1,EX[l['id']]));y=np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.414;V[a:a+k]+=y[:k]
        w={'doors':.5,'night':.4,'storm':.18,'rock':.3,'hosp2':.18,'hosp3':.15}.get(n,.06)*(.45 if l['sp']=='N' else 1);w=1. if l['sp']=='MONSTER' else w;VR[a:a+k]+=y[:k]*w
V=V+(rev(VR,1.3,1.)-VR)*.55
def rms(x):return float(np.sqrt(np.mean(x**2)))+1e-9
e=envelope(V.mean(1));e/=np.percentile(e,95)+1e-9;du=lp(np.clip(e,0,1),5,1)
M=rev(M,1.2,.12);M/=np.percentile(np.abs(M),99.7)+1e-9;F/=np.percentile(np.abs(F),99.9)+1e-9;V/=np.percentile(np.abs(V),99.9)
A/=max(1e-9,np.percentile(np.abs(A),99.7))
BED=M*(.21*(1-.55*du))[:,None]+F*(.42*(1-.35*du))[:,None]+A*(.15*(1-.4*du))[:,None]
gv=np.ones(N)
for n in TL['order']:
    a,b=int(st(n)*SR),int(en(n)*SR);gv[a:b]=np.clip(10**((-28.5-20*np.log10(rms(BED[a:b])))/20),1,1.7)
gv=lp(np.pad(gv,SR,mode='edge'),1.2,1)[SR:-SR]
for n in TL['order']:
    for l in SC[n]['lines']:
        a,b=int((st(n)+l['s'])*SR),int((st(n)+l['e'])*SR)
        for q in range(a,b,SR//4):
            z=slice(q,min(q+SR//4,b));w=rms(.62*V[a:b])/(rms(BED[z]*gv[z,None]))
            if w<2.1:gv[z]*=w/2.1
gv=np.clip(lp(np.pad(gv,SR,mode='edge'),7,1)[SR:-SR],.12,1.8);BED*=gv[:,None];mix=.62*V+BED
f=int(1.2*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]**1.5
mix=np.tanh(mix*1.15)/np.tanh(1.15);mix/=max(1,np.max(np.abs(mix))/.97)
for nme,x in(('mix',mix),('bed',BED),('voice',V*.62),('music',M*.3),('sfx',F*.4)):wavfile.write(f'mixout/{nme}.wav',SR,(np.clip(x,-1,1)*32767).astype(np.int16))
print('rms v m f a',rms(V*.62),rms(M*.21),rms(F*.42),rms(A*.15),'dur',N/SR)
