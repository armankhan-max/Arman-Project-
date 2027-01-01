import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('E01','e02-0.14')
def _(s):   # your eyes dart back and forth, fifty extra blinks
    s.plate('dine_cu'); D=s.dur; W0=s.T; y=s.actor('tum',(2.0,1.8,0),yaw=-10,emo='nervous',sit=.47,order=6,cast='tumb',gl=1); y.blinks=[]; y.do(-1,dur=.01,sweat=.6,eye=1.1); n=int((D-.3)/.30)
    for i in range(n): k=.15+.30*i; y.do(k,dur=.08,look=((-.9,.1),(.9,0),(-.7,-.2),(.8,.25))[i%4]); y.blink(k+.10,'RL',.05,.03,.06); s.sfx(k+.12,'coin_ding',-13)
    num=lambda t:min(50,int(50*clamp((t-.2)/(D-.3)))); s.prop(lambda c,t:(c.save(),c.translate(390,300),txt(c,f'+{num(t)}',9,9,170,'2a1060',.5,1,.6),txt(c,f'+{num(t)}',0,0,170,'ffd23f'),c.restore()),'screen'); hcam(s,y,1.05,1.4,dy=(40,15))
@shot('E02','e02:before-0.14')
def _(s):   # before she blows out the candles
    A=dinner(s,'dine_mid',False); D=s.dur; W0=s.T; k=D-.45; crown(s,A['N']); flames(s,on=lambda t:1-smooth((t-k)/.16)); n=A['N']; n.do(-1,dur=.01,pose='clasp',look=(0,-.4)); n.do(.15,dur=.6,hpitch=-9,sh=5,emo='wow',mopen=.4); n.do(k-.12,dur=.12,hpitch=12,lean=10,emo='happy',mopen=.22,sh=0); s.sfx(.2,'breath',-4); s.sfx(k-.05,'whoosh_soft',-3); [a.do(-1,dur=.01,pose='clasp',emo='grin') for q,a in A.items() if q in 'ABCE']; x=s.project(0,2.4,1.2); s.cam(0,x[0],x[1],1.2); s.cam(0,x[0],x[1]+10,1.5,dur=D)
@shot('E03','e03-0.14')
def _(s):   # the photo her mom takes: everyone smiles
    A=dinner(s,'dine_mid',False); D=s.dur; W0=s.T; crown(s,A['N']); flames(s,on=lambda t:0); [(setattr(a,'blinks',[]),a.do(-1,dur=.01,emo=('grin','happy','laugh')[i%3],pose='clasp')) for i,a in enumerate(A.values())]; A['A'].do(-1,dur=.01,R=(18,18,16,'peace',0)); phot(s); s.sfx(0,'shutter',1); x=s.project(0,2.4,1.1); s.cam(0,x[0],x[1],1.1); s.cam(0,x[0],x[1],1.25,dur=D)
@shot('E04','e04-0.14')
def _(s):   # and you, at the end of the table, half-shut eyes, about to sneeze
    A=dinner(s,'dine_wide',False); D=s.dur; W0=s.T; crown(s,A['N']); flames(s,on=lambda t:0); k=W0('e04:end')-.1; [(setattr(a,'blinks',[]),a.do(-1,dur=.01,emo='grin',pose='clasp')) for a in A.values()]; y=A['Y']; y.do(-1,dur=.01,emo='tired',lid=.62,hpitch=-14,mopen=.42,browh=9,hroll=8,yaw=-16,look=(0,.7)); phot(s); s.sfx(0,'shutter',0); s.sfx(k,'slide',-7); x=y.bone('head',0)[1:3]; s.cam(0,.5,.5,1.05); s.cam(k,x[0]-10,x[1]+35,3.1,dur=.8); s.cam(k+.8,x[0]-10,x[1]+30,3.35,dur=max(.3,D-k-.8))
@shot('E05','e04:looking-0.10')
def _(s):   # the same face in every birthday photo
    s.plate('dine_cu',blur=4); D=s.dur; y=s.actor('tum',(2.0,1.8,0),yaw=4,emo='tired',sit=.47,order=6,cast='tumb',gl=1); y.blinks=[]; y.do(-1,dur=.01,lid=.72,hpitch=-14,mopen=.45,browh=9,hroll=8,look=(0,.7)); ks=[0,D*.36,D*.68]; [(y.do(q,dur=.01,hroll=(8,-9,4)[i],mopen=(.45,.25,.62)[i],yaw=(4,-14,12)[i],lid=(.72,.82,.66)[i]),s.sfx(q,'shutter',-1)) for i,q in enumerate(ks)]; phot(s); s.prop(lambda c,t:[c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',.9*(1-(t-q)/.2))) for q in ks[1:] if 0<=t-q<.2],'screen'); hcam(s,y,1.25,1.3,dy=(30,30))
