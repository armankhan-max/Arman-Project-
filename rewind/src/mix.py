"""Voices + music (Kevin MacLeod, CC BY) + REAL recorded sound effects (BigSoundBank / LaSonotheque, CC0) -> build/mix.wav (48k stereo)
Footsteps are not placed by hand: they are read from the gait phase of the characters, so every step lands with its foot."""
import os,sys,subprocess,random,numpy as np,soundfile as sf
from math import *
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
W=os.environ['VIDEO_WORK']
import show,shots2
from show import T,LN,SC,SH,TOTAL,path_at,camera
SR=48000;N=int((TOTAL+.5)*SR);V,X,M,AM=[np.zeros((N,2),'f4') for _ in range(4)];rv=np.random.default_rng(1);RD=random.Random(5)
def add(bus,x,t,g=1,pan=0):
    x=np.asarray(x,'f4');x=np.stack([x,x],1) if x.ndim==1 else x;x=x*np.array([min(1,1-pan),min(1,1+pan)],'f4');i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:bus[i:i+n]+=g*x[j:j+n]
def filt(x,a=None,b=None):
    s=butter(2,b/(SR/2),'low',output='sos') if a is None else butter(2,a/(SR/2),'high',output='sos') if b is None else butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos');return sosfilt(s,x,axis=0).astype('f4')
db=lambda v:10**(v/20)
# ---- recorded library
_c={}
def rec(i):
    if i not in _c:
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t','130','-i',f'{W}/sfx/{i}.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2);_c[i]=filt(a,45)
    return _c[i]
def loud(x):
    h=2400
    if len(x)<h*2:return float(np.sqrt((x**2).mean())+1e-9)
    e=np.sqrt((x[:len(x)//h*h].reshape(-1,h,x.shape[1])**2).mean((1,2)));return float(np.percentile(e,92)+1e-9)
def smp(i,a=0,d=None,lv=-26,sp=1.,fi=.006,fo=.08,lo=None,hi=None,rev=0):
    """slice [a,a+d] of recording i, brought to level lv dBFS (short-term), sp = tape speed"""
    x=rec(i)[int(a*SR):None if d is None else int((a+d)*SR)].copy()
    if sp!=1:n=int(len(x)/sp);p=np.linspace(0,len(x)-1,n);x=np.stack([np.interp(p,np.arange(len(x)),x[:,k]) for k in(0,1)],1).astype('f4')
    if lo or hi:x=filt(x,lo,hi)
    if rev:x=x[::-1].copy()
    x=x*(db(lv)/loud(x));p=np.abs(x).max();x=x*min(1,.9/p);q=min(len(x)//2,int(fi*SR));x[:q]*=np.linspace(0,1,q)[:,None];q=min(len(x)//2,int(fo*SR))
    if q:x[-q:]*=np.linspace(1,0,q)[:,None]**1.4
    return x
def fx(x,t,g=1.,pan=0):add(X,x,T(t) if isinstance(t,str) else t,g,pan)
# ---- voices
def room(x,d,wet):
    n=int(d*SR);ir=rv.normal(size=n)*np.exp(-np.arange(n)/SR*6.5/d);ir=filt(ir,200,5000);ir/=np.sqrt((ir**2).sum());return x+wet*fftconvolve(x,ir)[:len(x)].astype('f4')
PAN={'MIA':.10,'YOU':-.06,'BOSS':.12,'KEVIN':-.14,'FRANK':-.10,'OLD':.08,'VICTOR':.08,'RICO':.12}
setat=lambda t:[s for s in SH if s['t']<=t][-1]['set']
for l in SC:
    p=f"{W}/build/voc/{l['id']}.wav"
    if not os.path.exists(p):print('NO VOICE',l['id']);continue
    x,_=sf.read(p,dtype='float32');i=l['id'];x=x*(db(-19 if l['emo'] not in('whisper','shout') else -20.5 if l['emo']=='whisper' else -17)/loud(x[:,None]));x=np.concatenate([x,np.zeros(int(.5*SR),'f4')]);st=setat(LN[i][0]+.1)
    if l['spk']!='N':x=room(x,.35,.10 if st in('office','lobby','rest','apt','subway') else .03)
    if l['spk']=='MIA' and st=='nyc' and i[0]=='p':x=filt(x,320,3300)*1.6
    x=np.tanh(x*1.15)/1.08;add(V,x,LN[i][0],1.,PAN.get(l['spk'],0))
# ---- music
def track(f):
    p=f'{W}/music/{f}.wav'
    if not os.path.exists(p):subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/music/{f}.mp3','-ar',str(SR),'-ac','2',p],check=True)
    x,_=sf.read(p,dtype='float32');return x*(db(-20)/np.sqrt(np.mean(x**2)))
def cue(f,a,b,g=-15,off=0,fi=.4,fo=.8):
    x=track(f);a,b=T(a),T(b);n=int((b-a)*SR);o=int(off*SR);y=x[o:o+n]
    while len(y)<n:y=np.concatenate([y,x[:n-len(y)]])
    y=y.copy();q=int(min(fi,(b-a)/3)*SR);y[:q]*=np.linspace(0,1,q)[:,None];q=int(min(fo,(b-a)/2)*SR);y[-q:]*=np.linspace(1,0,q)[:,None]**1.5;add(M,y,a,db(g))
INV,SNI,CAR,LNG,HID,DUC,ELE,HEA,SCH,MAR,WAL,AIR,VOL,PRE,RIS,QUI,LIF,BOS=['Investigations','Sneaky_Snitch','Carefree','Airport_Lounge','Hidden_Agenda','Fluffing_a_Duck','Local_Forecast_-_Elevator','Heartbreaking','Scheming_Weasel_(faster_version)','Marty_Gots_a_Plan','Wallpaper','Long_Note_Two','Volatile_Reaction','Prelude_and_Action','Rising_Tide','Quirky_Dog','Life_of_Riley','Bossa_Antigua']
Tr=[(VOL,'a01+-.3','a04$+.1',-15,0),(HEA,'a05+.4','a07$',-17,0),(VOL,'a08','a08$+.4',-16,20),(HEA,'a09+-.1','a09$+.2',-17,30),(SNI,'a11','a12$+.1',-16,0),(HID,'a13','a13$+.2',-15,0),(PRE,'a14+-.1','a14$+.8',-14,0),
(CAR,'b01+-.4','b04+-.1',-17,0),(HID,'b05','b09$',-18,10),(INV,'b10','b13$+.3',-15,0),(LNG,'c01+-.3','c03$',-18,8),(SNI,'c04','c08$+.3',-17,0),(QUI,'d01+-.3','d04$+.1',-17,0),(DUC,'d07','d09$',-17,0),(MAR,'d10','d10$+.1',-17,0),(HEA,'d11','d13$',-20,10),(HID,'d14','d16$+.4',-17,0),
(ELE,'s01+-.3','s03$',-17,4),(HEA,'s04','s07$+.2',-19,20),(INV,'s08','s08$+.5',-15,20),(SCH,'e01+-.2','e10$',-17,0),(ELE,'e11','e12$',-18,30),(MAR,'e14','e17$',-16,0),(QUI,'e19','e23$+.2',-17,20),(HID,'e24','e25$+.5',-15,14),
(LIF,'f01+-.3','f05$+.1',-17,0),(MAR,'f06','f10$',-16,8),(HID,'f11','f11$+.3',-15,24),(LNG,'m01','m05$+.1',-18,40),(SCH,'f12','f14$+-.3',-16,20),(HID,'f17','f25$',-17,20),(INV,'f26','f27$+.3',-15,30),
(BOS,'p01+-.2','p05$',-18,0),(HEA,'p06+.2','p11$',-18,40),(QUI,'p12','p12$+.2',-19,50),(MAR,'q01','q07$+.3',-15,24),(DUC,'k01+-.3','k09$',-18,10),(HEA,'k10','k13$',-20,60),(WAL,'k14','k16$+.4',-18,20),
(VOL,'r01+-.3','r01$+.1',-16,34),(SCH,'r03+-.1','r08$+.1',-14,0),(INV,'r10','r13$+-.1',-15,40),(LNG,'g01+-.4','g05$',-18,70),(ELE,'g07','g07$',-18,60),(HEA,'g08','g13$+-.2',-17,0),(HID,'g14','g18$',-18,40),(HEA,'g19','g22$+1.',-15,70),
(AIR,'h01+-.4','h03$',-13,30),(VOL,'h04','h05+-.1',-14,8),(HEA,'h06','h06$+.2',-17,30),(INV,'h07','h11$',-14,60),(PRE,'h12','h14$+.2',-14,20),(SCH,'i01+-.1','i09b$',-14,30),(AIR,'i10','i12$+.3',-12,90),(RIS,'v01','v03$+.3',-14,0),(HEA,'v04+.2','v11$+.8',-15,110),
(WAL,'w01','w01$+.2',-17,40),(RIS,'w03','w04$+.2',-13,20),(VOL,'w06','w06$+1.3',-13,16),(HEA,'w09+.5','w11$+.8',-17,30),(WAL,'j02','j05$+.2',-18,20),(HEA,'j06','j08$+-.3',-19,100),(WAL,'j09$+.2','j10$+.6',-14,60),(DUC,'j11','j13$+1.2',-17,30),
(CAR,'l01+-.3','l05$+.1',-16,30),(HID,'l06','l08$+.1',-17,0),(MAR,'l09','l10$',-15,8),(PRE,'l12+-.1',TOTAL,-13,0)]
if '--nomusic' not in sys.argv:[cue(*q) for q in Tr]
# ---- foley library (single events cut out of the recordings)
STEP=[smp('0514',a,.30,-30,lo=90) for a in(.10,.62,1.45,1.95,2.85,3.35)];RUNS=[smp('1318',a-.02,.22,-28,lo=80) for a in(1.94,2.56,3.17,3.75,4.39,4.99)]+[smp('1319',a-.02,.2,-28,lo=80) for a in(.93,4.77)];HEEL=[smp('2627',a-.01,.24,-31) for a in(1.64,2.89,3.50,4.11,4.74,5.37,7.55)];SPL=[smp('0690',a,.30,-34,lo=250) for a in(3.56,5.31,7.14,10.01)]
PUNCH=[smp(i,a-.03,.35,-15) for i,a in(('2459',.15),('2461',.11),('2464',.08),('2466',.13),('0105',.78))];WH=[smp(i,.16,.42,-25) for i in('1795','1796','1801')];CLOTH=[smp('1104',a,.5,-33) for a in(.24,1.39,2.58,4.55,6.36)];CLICK=smp('1734',.34,.06,-28);TICK=[smp('0007',a-.01,.16,-29) for a in(.24,1.24,2.24,3.23,4.23)]
PAPER=smp('1250',1.34,.9,-28);FLAP=smp('0476',.27,1.4,-27);FLAPS=smp('0840',.12,.5,-25);HB=smp('0244',.03,.5,-22,sp=.85);KEY=[smp('0229',a,.09,-26) for a in(1.29,1.54,2.99,3.3,5.12)];POPS=smp('1932',.58,.2,-26);DING=smp('2115',.02,1.4,-27);CHAIR=smp('0666',5.74,.3,-27);GLASSC=smp('1328',0,None,-26);SLAP=smp('0597',1.16,.12,-20);BALL=[smp('1044',a-.01,.3,-20) for a in(.30,2.41,10.69)];CLAP=[smp('1766',a-.01,.12,-24,sp=.9) for a in(.37,.74,1.5,2.27)];COIN=smp('0339',.05,None,-27)
RAIL=smp('0053',.22,.3,-18);DOOR=smp('1276',6.83,.3,-18);DOORO=smp('1276',12.1,.25,-24);HORNA=smp('2520',.12,1.5,-17);HORNB=smp('0260',0,None,-17);HORNF=smp('3438',3.1,1.1,-22)
def run(k,d,lv=-22,**q):return smp(k,q.pop('a',0),d,lv,**q)
# rewinds: a real cassette being wound back
for i,s in enumerate(SH):
    if 'rew' in s['o']:
        d=(SH[i+1]['t'] if i+1<len(SH) else TOTAL)-s['t'];c=rec('2154')[int(.07*SR):int(1.15*SR)];x=smp('2154',.07,1.08,-23,sp=min(1.9,max(.75,1.08/max(d,.3))),fo=.03);x=x[:int((d+.04)*SR)] if len(x)>(d+.04)*SR else np.concatenate([x]*int(np.ceil((d+.04)*SR/len(x))))[:int((d+.04)*SR)];fx(x,s['t'],1.0);fx(smp('2160',.10,.2,-22),s['t']+d-.02);fx(smp('1796',.1,.5,-27,rev=1),s['t']-.22)
# footsteps, from the walk cycle itself
nst=0
for i,s in enumerate(SH):
    o=s['o'];t1=SH[i+1]['t'] if i+1<len(SH) else TOTAL
    if 'rew' in o or 'play' in o or 'ov' in o and o.get('dry'):continue
    W_=[a for a in s['A'] if a['mv']]
    for a in W_[:3]:
        pv=None;t=s['t']
        while t<t1:
            x,y,g,dist,_=path_at(a['mv'],s['t'],t)
            if g:
                k=int(dist/(.64 if g=='walk' else 1.175))
                if pv is not None and k!=pv:
                    e=camera(s,t,t1)[0];r=hypot(e[0]-x,e[1]-y);g_=min(1.2,(3./max(1.5,r))**1.1);pan=0 if r<2 else max(-.4,min(.4,(x-e[0])/r*.6));lib=RUNS if g=='run' else HEEL if a['who'] in('mia','lady','linda','wife') else STEP;fx(lib[(k*5+i)%len(lib)],t,g_*RD.uniform(.75,1.05),pan);nst+=1
                    if s['set']=='nyc_n':fx(SPL[(k+i)%len(SPL)],t,g_*.9,pan)
                pv=k
            t+=.01
# generic: calculations = heartbeat + watch, poses that move a lot = a little cloth
for i,s in enumerate(SH):
    o=s['o'];t1=SH[i+1]['t'] if i+1<len(SH) else TOTAL
    if 'rew' in o or 'play' in o:continue
    for a in s['A']:
        if 'calc' in a['st'] or any('calc' in k[1] for k in a['keys']):
            t0=s['t'];[fx(HB,t0+k*.62,.8) for k in range(int((t1-t0)/.62)+1)];[fx(TICK[k%5],t0+.1+k*.25,.8) for k in range(int((t1-t0-.1)/.25)+1)];break
    ov=o.get('ov')
    if ov and getattr(ov,'__qualname__','').startswith('watch_ov'):fx(WH[i%3],s['t']-.12,.55);[fx(TICK[k%5],s['t']+.25+k*.5,1.1) for k in range(int((t1-s['t']-.2)/.5))]
    elif i%3==0 and s['A'] and any(k for a in s['A'] for k in a['keys']):fx(CLOTH[i%5],s['t']+.05,.6)
E=[
# 1 the street
(run('0188',2.35,-20,a=10.9,fi=.3,fo=.35),0.),(HORNF,.15,.5,.3),(run('0245' if 0 else '3104',.5,-24,a=.38),2.05),(run('3438',1.1,-26,a=1.9),'a01~savoir'),(run('2998',3.2,-24,a=13.2,fi=1.,fo=.4),'a02@.35'),(run('0189',2.4,-19,a=2.2,fi=.7,fo=.2),'a03+-.2'),(HORNF,'a03~La voiture',1.1),(HORNA,'a04+.15',1.),(run('2369',1.35,-15,a=.15,fi=.05,fo=.06),'a04$+-1.0'),
(smp('2454',.14,.5,-13,sp=.7,hi=1400),'a04$+.33'),(smp('0053',1.62,.4,-24),'a04$+.72'),(smp('0087',8.63,.4,-26),'a04$+.95'),(smp('0053',.24,.3,-28,sp=1.2),'a04$+1.12'),(run('3116',5.,-27,a=.55,fo=2.),'a05+-.2'),(run('1035',1.0,-26,a=.07),'a06+.1'),(CLICK,'a07+.1'),(CLICK,'a07+.35'),(CLICK,'a07+.55'),
(HORNA,'a08@.72',.9),(run('0389',2.2,-19,a=13.6,fi=.25,fo=.8),'a08@.74'),(CLOTH[3],'a08@.72',1.6),(CLOTH[1],'a09+-.2',1.6),(PUNCH[1],'a14+-.12',.35),
# 2 yard sale
(COIN,'b06+.25'),(run('0193',.7,-28,a=.16),'b06+.4'),(run('0087',.3,-28,a=5.44),'b04+.1'),(TICK[0],'b05+.3',1.4),(TICK[1],'b05+1.3',1.4),(WH[0],'b06~Au dos+-.1',.6),*[(TICK[k%5],f'b06~Au dos+{.4+k*.5:.2f}',1.3) for k in range(8)],(run('3114',4.,-29,a=.9,fi=.5,fo=2.5),'b10~À dix'),(run('2137',2.,-30,a=.6),'b13~Et il'),
# 3 couch
*[(smp('0413',a,.2,-31),f'c01+{k*.8:.1f}') for k,a in enumerate((2.11,4.36,6.49))],(smp('1113',.55,.3,-28),'c01~Et Mia'),*[(smp('0413',a,.14,-28,rev=1),f'c04+{k*.13:.2f}') for k,a in enumerate((1.67,2.11,2.51,2.71,2.88,4.36,6.49,8.28))],(PAPER,'c08+-.02'),(SLAP,'c08+.42',.9),
# 4 rules
(run('2994',3.,-29,a=16.5,fi=.8,fo=1.),'d01+1.'),(CLICK,'d03~La montre'),*[(smp('0087',2.72,.12,-30),f'd03~secondes+{k*.12:.2f}') for k in range(6)],(FLAPS,'d07@.2'),(FLAP,'d07@.42'),(CLOTH[0],'d07@.55',1.5),(FLAP,'d08+.1',.7),(run('0841',.7,-28,a=1.57),'d08@.4'),(smp('0476',.27,1.4,-27,rev=1),'d09+.1'),(smp('0476',3.34,1.,-28),'d09@.75'),(TICK[2],'d10~Rouge',1.5),(DING,'d10~Vert',.7),(HORNF,'d14+.4',.35),
# 5 metro
(DOOR,'s01+.9',.45),(run('0682',.4,-27,a=.72),'s02$+-.1'),(run('0682',.4,-30,a=.72,sp=1.12),'s02$+.25'),*[(KEY[k%5],f's05~Toi+{.2+k*.21:.2f}',.6) for k in range(8)],(PAPER,'s08+.3'),(run('1251',.9,-27,a=2.),'s08~il n'),
# 6 office
(run('1711',.5,-26,a=3.5),'e01+-.35'),(DING,'e01+-.2',.9),(DING,'e04+-.2',.5),(smp('1113',.55,.3,-28),'e08+.35'),(CLICK,'e11@.45',1.2),(KEY[2],'e11@.5'),(run('3534',.3,-27,a=.06),'e11$+-.1'),(CHAIR,'e13+.2',.8),(CHAIR,'e13~Puis',.8),(run('1766',2.2,-25,a=.0,fo=.5),'e23+.4'),(run('0812',2.4,-28,a=.4,fo=.8),'e23+.4'),*[(smp('0087',2.72,.16,-30),f'e25~Et main+{.2+k*.2:.1f}') for k in range(7)],
# 7 greedy
(WH[1],'f01$+-.25',.7),(RAIL,'f01$+.37',.9),(BALL[1],'f01$+1.0',.8),(WH[1],'f02~On+.42',.7),(RAIL,'f02~On+1.04',.8),(WH[1],'f02~On#2+.45',.7),(FLAP,'f02~pigeon',1.2),(run('0841',.6,-25,a=1.57),'f02~pigeon+.1'),(BALL[0],'f02~pigeon+.5'),(WH[1],'f03+-.05',.7),(CLOTH[2],'f03+.75',3.),(BALL[2],'f03+1.3',1.),(run('3517',2.4,-25,a=1.65,fo=.8),'f03+.9'),
*[(smp('0087',a,.2,-28),f'f06+{.2+k*.34:.2f}') for k,a in enumerate((2.72,5.44,2.72,8.63,2.72))],(smp('0087',8.63,.3,-24),'f08+.35'),(smp('0087',8.63,.3,-24),'f08~Au mil+.35'),(smp('0087',8.63,.3,-24),'f08~À droite+.35'),
*[(smp('0214',a,.12,-25),q) for a,q in((2.63,'m01~Il te+.1'),(8.21,'m02~Il te+.1'),(11.34,'m02~En neuf+.1'),(19.04,'m03+-.1'))],*[(smp('0214',2.63,.1,-27),f'm02~Au tr+{.1+k*.25:.2f}') for k in range(9)],(run('0193',.6,-28,a=.16),'m05+.5'),
(run('1319',3.2,-24,a=.5),'f14+0.'),(HORNF,'f14+.9',.6,.3),(run('0373' if 0 else '1220',.5,-30,a=.3),'f18+.6'),(smp('1113',.55,.3,-31),'f18@.7'),
# 8 phone call
(run('1035',1.0,-23,a=.07),'p01+-.2'),(run('1035',1.0,-23,a=2.06),'p01+1.6'),(run('3577',3.4,-17,a=8.,fi=.7,fo=1.),'p03+-.05'),(HORNF,'p03+1.0',.7),(CLICK,'p09$+.1',1.2),
# 9 the jealous
(run('0841',.8,-31,a=2.35),'q01+.4'),*[(smp('0087',2.72,.16,-31),f'q02+{.2+k*.23:.2f}') for k in range(6)],(PAPER,'q05+-.1',.8),(PAPER,'q06+.2',.6),
# 10 roof
(run('0841',1.1,-28,a=1.57),'k01+.6'),(FLAPS,'k01+1.4',.8),(run('1932',.8,-26,a=.3),'k09+.35'),(run('0841',1.1,-27,a=2.5),'k10+.1'),(FLAPS,'k10+1.3',.7),(CLOTH[3],'k13+.05',1.6),(run('1287' if 0 else '1104',.4,-30,a=3.96),'k15'),
# 11 chase
(DOOR,'r01~trois',1.),(DOOR,'r01~trois+.22',.9),(DOOR,'r01~trois+.5',.9),(run('2368',.6,-24,a=.1),'r01~trois+-.6',.5),(PUNCH[1],'r03~À gauche+.45',.6),(RAIL,'r03~À droite+.62',1.2),(smp('2452',.13,.4,-18),'r03~À droite+.64'),(WH[2],'r03~sautes+-.1',1.),(RAIL,'r03~deux',1.2),(smp('0053',1.62,.4,-20),'r03~deux+.2'),(DOORO,'r04~Tu sautes+.45',1.2),(DOOR,'r04~Occ',1.),(HORNF,'r05$+-.2',.6),(DOORO,'r06~Un autre+.5',1.2),(PAPER,'r08+.2'),
# 12 dinner
(GLASSC,'g01+.3',1.),(run('1179',.4,-31,a=8.74),'g01+1.6'),(smp('1408',.2,.25,-20),'g03+-.12'),(run('0812',2.6,-26,a=.6,fo=.9),'g04+.5'),(CHAIR,'g04b+.1',.8),(smp('1330',0,None,-22),'g07+.25'),(run('1205',.5,-24,a=.63),'g07+.3'),(GLASSC,'g07~Le vin+.2',1.1),(run('1179',.4,-33,a=2.15),'g08+.3'),(smp('0087',8.63,.4,-26),'g20+.35'),(run('0666',.35,-23,a=4.34),'g20~Elle prend+-.1'),(CLOTH[4],'g20~Elle prend+.4',1.8),(DOOR,'g20$+.05',.55),(run('1267',.5,-29,a=2.04),'g21+.2'),
# 13 sixty times two
(run('3114',6.,-26,a=.85,fo=2.5),'h01+-.1'),(run('0189',3.,-20,a=.05,fo=.8),'h03+.5'),(HORNF,'h04+.4',.5),(HORNA,'h04~Tu cries+.2',.6),(run('2369',.8,-20,a=.3),'h04~Tu tombes+-.4',.7),(run('0389',1.8,-19,a=13.8,fi=.15,fo=.8),'h04~Et tu la+.1'),(CLOTH[1],'h05+-.1',1.6),*[(CLAP[k%4],f'h07~Et en+{.5+k*.62:.2f}',1.1) for k in range(int((T('h08')+1.5-T('h07~Et en')-.5)/.62))],(run('3100',.5,-24,a=.4),'h10+.3'),(run('1290',1.5,-32,a=0),'h10'),*[(HB,f'h14~quand+{k*.62:.2f}',1.) for k in range(4)],
# 14 fight
(run('2516',4.,-28,a=24,fo=.6),'i01+.2'),(DING,'i02+.02',1.),(WH[0],T('i03')+shots2.pr_-.16,1.2),(PUNCH[4],T('i03')+shots2.pr_+.02,1.2),(smp('2456',.5,.5,-22),T('i03')+shots2.pr_+.2),(WH[1],T('i05')+shots2.d1-.1,1.3),(WH[2],T('i05')+shots2.d2-.12,1.2),(PUNCH[0],T('i05')+shots2.d2+.03,1.1),(WH[0],T('i07')+.0,1.2),(WH[1],T('i07')+shots2.g1+.02,1.2),(WH[2],T('i07')+shots2.g2+.1,1.3),(WH[0],'i07~Au+.12',1.1),(WH[1],'i07~Au+.82',1.1),(WH[2],'i07~Au+1.45',1.1),(WH[0],T('i07~Lui')+shots2.k0-.12,1.2),(PUNCH[4],T('i07~Lui')+shots2.k0+.03,1.35),(smp('2454',.14,.6,-16),T('i07~Lui')+shots2.k0+.5),(smp('0671',2.69,.25,-24),T('i09')+shots2.nb-.1),(PAPER,T('i09')+shots2.nb),*[(HB,f'i10+{k*.8:.1f}',.9) for k in range(int((T('i10$')-T('i10'))/.8))],(CLOTH[2],'i10~il t\'at',3.),(SLAP,'i10~il t\'at',.8),(smp('0053',1.62,.3,-25),'i12+.2'),
# 15 Victor
*[(TICK[k%5],f'v02+{k*.14:.2f}',1.5) for k in range(int((T('v02~Trois')-T('v02'))/.14))],(run('1035',1.0,-22,a=.07),'v02+-.02'),(run('3116',7.,-25,a=.6,fo=3.),'v03$+.05'),(smp('2452',.13,.4,-24),'v04+.05'),(CLOTH[1],'v11~Mais+.05',1.6),
# 16 one try
(run('3104',.8,-19,a=.36),'w02$+.0'),(run('0188',3.2,-29,a=12,fi=.8,fo=.4,hi=700),'w03+.1'),(smp('0087',8.63,.4,-30),'w03~ramasse'),(TICK[1],'w04+.4',1.5),(TICK[2],'w04+.9',1.5),*[(HB,f'w05+{k*.7:.1f}',1.15) for k in range(4)],(run('0389',1.5,-20,a=13.7,fi=.7,fo=.6,hi=2200),'w06$+.3'),(CLOTH[3],'w06$+.85',2.6),(smp('2452',.13,.5,-17),'w06$+1.4'),
(smp('2454',.14,.7,-11,sp=.62),'w08+.42'),(smp('0053',.24,.35,-15,sp=.75),'w08+.44'),(smp('0771',1.98,.5,-17),'w08+.47'),(smp('0771',3.88,.5,-18,sp=.9),'w08+.6'),(smp('0516',8.56,.6,-18,sp=.85),'w08+.75'),(smp('0053',1.62,.4,-21),'w08+1.05'),(smp('2697',.07,1.8,-27),'w08+1.2'),(smp('1408',.2,.4,-15,sp=.8),'w08~En rou+.42'),(smp('0771',.18,.4,-20),'w08~En rou+.45'),(smp('0193',.16,.7,-27),'w08~En rou+.6'),
(run('3114',5.,-30,a=2.,fi=1.,fo=2.5),'w11'),(CLOTH[3],'j10+-.05',1.6),(run('0841',.9,-26,a=1.57),'j12~Avec'),(CLOTH[1],'j13$+.12',1.6),
# 17 forwards
(run('0812',2.,-28,a=.6,fo=.7),'l02+.1'),(GLASSC,'l02~Et Vic+.3',.8),(run('1179',.4,-32,a=8.74),'l02~Et Vic+.9'),(run('0193',.6,-27,a=1.98),'l08+.3'),(run('0193',.6,-27,a=3.95),'l09+.2'),(HORNF,'l12+.3',.4,.3)]
for q in E:fx(q[0],q[1],q[2] if len(q)>2 else 1.,q[3] if len(q)>3 else 0)
# ---- ambience: recorded places
def bed(*L):
    out=0
    for i,a,lv,lo,hi in L:
        x=rec(i)[int(a*SR):];x=x[:int(75*SR)];x=filt(x,lo,hi) if lo or hi else x;x=x*(db(lv)/np.sqrt((x**2).mean()));q=int(1.2*SR);y=x[:-q].copy();w=np.linspace(0,1,q)[:,None];y[:q]=y[:q]*w**.5+x[-q:]*(1-w)**.5;out=out+np.resize(y,(int(60*SR),2))
    return out.astype('f4')
RN=('1290',2,-36,120,None);AMB=dict(nyc=bed(('0608',40,-36,None,None),('3575',2,-46,900,None)),nyc_n=bed(RN,('1289',3,-41,None,None),('0608',44,-42,None,1200)),brook=bed(('3576',10,-37,None,None),('1713',30,-43,None,None)),court=bed(('3575',10,-38,None,None),('3515',4,-46,None,2500)),roof=bed(('3575',20,-38,None,None),('0608',50,-46,None,900)),office=bed(('2388',37,-46,None,700),('1734',.5,-48,None,None)),lobby=bed(('3515',34,-44,None,1800)),apt=bed(('2388',37,-46,None,500)),subway=bed(('3042',3,-31,None,None)),rest=bed(('0624',4,-36,None,None),('1290',5,-46,None,900)))
AMB['brook_n']=AMB['nyc_n']
for i,s in enumerate(SH):
    a_=s['t'];b=SH[i+1]['t'] if i+1<len(SH) else TOTAL;n=int((b-a_+.24)*SR);B=AMB[s['set']];o=int(a_*SR)%(58*SR);x=np.take(B,np.arange(o,o+n)%len(B),axis=0).copy();q=int(.12*SR);w=np.linspace(0,1,q)[:,None];x[:q]*=w;x[-q:]*=w[::-1];add(AM,x,a_-.12,1. if 'rew' not in s['o'] else .3)
# ---- duck + master
e=np.abs(V).max(1);h=480;e=e[:len(e)//h*h].reshape(-1,h).max(1);g=np.ones(len(e));y=0
for i,v in enumerate(e):y=max(v,y*.965);g[i]=1/(1+min(1.,y*6)*1.15)
g=np.convolve(np.pad(g,(6,6),'edge'),np.ones(13)/13,'valid');g=np.interp(np.arange(N),np.arange(len(g))*h,g).astype('f4')[:,None]
mix=V*1.12+M*g*1.95+X*(.18+.82*g**1.3)+AM*(.55+.45*g)*.95
print('steps',nst,'cues',len(E),'| rms V M X A',*[round(float(20*np.log10(np.sqrt((q**2).mean())+1e-9)),1) for q in(V,M*g*1.95,X,AM*.95)],'peak',round(float(np.abs(mix).max()),2))
if '--stems' in sys.argv:[sf.write(f'{W}/build/stem_{n}.wav',q[::3].mean(1),SR//3) for n,q in(('v',V),('m',M*g*1.95),('x',X),('a',AM*.95))]
mix=np.tanh(mix*.95);sf.write(W+'/build/mix_raw.wav',mix*.95,SR)
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/build/mix_raw.wav','-af','acompressor=threshold=-20dB:ratio=2.0:attack=8:release=160:makeup=2,loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=.75:level=false','-ar','48000',W+'/build/mix.wav'],check=True)
