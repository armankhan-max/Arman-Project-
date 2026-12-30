import sys; sys.path.insert(0,'/root/cartoon/films/glass6/shots')
from _pp import *
@shot('B01','b01-0.12')
def _(s):   # left hook
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; j=W0('b01:hook')+.02; k=kq6(s,fl=.45); y=tq6(s); bag6(s); k.do(j-.35,dur=.25,twist=24,lean=-2,emo='determined'); k.touch(j-.06,'L',past(y,-.55,-.05),.09,'fist'); k.do(j-.03,dur=.12,twist=-30,lean=18,emo='yell'); k.do(j-.03,dur=.05,mopen=0,teeth=1); k.touch(j+.5,'L',None,.2); k.do(j+.5,dur=.25,twist=0,lean=4,emo='angry'); smearl(s,k,'L',j-.05,j+.14); y.do(j-.08,dur=.14,ease='out',lean=-34,hpitch=-4); y.do(j+.75,dur=.4,ease='back',lean=0,hpitch=0); s.prop(lambda c,t:swoosh(c,*bpx(y,'head',(0,2,0))(j)[:2],t-j,300,3),'mid'); s.sfx(j-.05,'whoosh_fast',5); s.sfx(j+.1,'sigh_cloth',0); ap(s,0,2.9,.3,1.15,2.0); ap(s,j-.05,3.05,.3,1.2,2.5,dur=.25)
@shot('B02','b02-0.12')
def _(s):   # spinning backfist
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; a=W0('b02:spinning')-.15; j=W0('b02:backfist')+.10; k=kq6(s,fl=.5); y=tq6(s); bag6(s); k.do(a,dur=.25,yaw=20,crouch=.05,hyaw=0); k.do(a+.25,dur=j-a-.15,ease='lin',yaw=54-360,hyaw=0); k.do(j-.12,dur=.12,crouch=0,lean=6,R=(40,22,6,'fist',0)); k.do(j-.2,dur=.2,at=(2.74,.25,0)); k.do(j+.45,dur=.3,at=(2.42,.25,0)); k.do(-1,dur=.01,armh=1); k.do(j-.1,dur=.1,armx=.35); k.do(j+.45,dur=.2,armx=0); k.touch(j-.04,'R',past(y,.95,-.35),.08,'fist'); k.touch(j+.45,'R',None,.25); k.do(j-.1,dur=.1,emo='yell'); k.do(j-.1,dur=.05,mopen=0,teeth=1); y.do(j-.10,dur=.14,ease='out',crouch=1.0,lean=20); y.do(j+.8,dur=.4,ease='back',crouch=0,lean=0); smearl(s,k,'R',a+.3,j+.06,w=32); s.prop(lambda c,t:swoosh(c,*bpx(y,'head',(0,2,0))(0)[:2],t-j,340,0),'mid'); s.prop(lambda c,t:dust(c,*pk(s,2.42,.2,.03)[:2],t-a-.25,70,10,'fff3dc') if t>a+.25 else None,'mid'); s.sfx(a,'shoe_squeak',-4); s.sfx(a+.2,'whoosh_soft',2); s.sfx(j-.05,'whoosh_fast',6); ap(s,0,2.9,.3,1.1,1.9); ap(s,j-.05,3.0,.3,1.05,2.2,dur=.25)
def rhk(s,k,y,j,slow=.12,foot=1):
    """high roundhouse; j = foot level with the ear"""
    k.do(j-.55,dur=.3,yaw=30,hyaw=8,crouch=.08,lean=0,twist=-20); k.do(j-.22,dur=.22,ease='in',yaw=84,hyaw=-34,crouch=0,lean=-34,twist=16,fRf=84,fRu=146,fRp=-30,fLf=-8,fLu=0,emo='yell'); k.do(j-.22,dur=.05,mopen=0,teeth=1); k.do(j-.2,dur=.2,R=(30,-18,-10,'fist',0),L=(22,6,20,'fist',0))
@shot('B03','b03-0.12')
def _(s):   # high roundhouse
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; j=W0('b03:kick')+.10; e=W0('b03:whistles')-.1; k=kq6(s,(2.36,.25,0),fl=.55); k.do(j-.3,dur=.3,at=(2.62,.25,0)); y=tq6(s); bag6(s); k.wob(0,j-.6,'sway',2,1.6); rhk(s,k,y,j); y.do(j-.12,dur=.16,ease='out',hroll=12,side=-6,lean=-17); y.do(j,dur=.2,wind=1.); k.do(j+.02,dur=D-j,ease='lin',fRf=90,yaw=90); s.prop(lambda c,t:[c.drawPath(spline([(lambda b:(b[0]-120-230*v+30*i,b[1]+20*i+90*v*v))(bpx(k,'anR',(0,0,0))(t)) for v in np.linspace(0,1,6)],False),stroke('ffffff',14-4*i,.7*(1-clamp((t-j)/1.6)))) for i in range(3)] if t>j else None,'mid'); s.sfx(j-.5,'shoe_squeak',-6); s.sfx(j-.2,'whoosh_fast',7); s.sfx(j+.05,'timewarp',-4); s.sfx(e,'whoosh_soft',4); s.sfx(e+.3,'heartbeat',2); ap(s,0,2.9,.3,1.1,1.75); ap(s,j-.25,2.95,.3,1.2,2.0,dur=.25); ap(s,e-.2,3.18,.3,1.36,3.6,dur=.8); ap(s,e+.7,3.2,.3,1.36,3.9,dur=1.4)
@shot('B04','b04-0.16')
def _(s):   # one square of concrete
    s.plate('court_sl',fg=False); s.cx0=3.4; W0=s.T; D=s.dur; q=W0('b04:single')-.15; y=tq6(s,(3.4,.25,0),yaw=-30); k=kq6(s,(2.2,.35,0),fl=.6); y.wob(0,D,'side',6,1.5); y.wob(0,D,'lean',7,1.1,1.)
    for i,(X,Y,yw) in enumerate(((2.0,-.2,60),(2.6,1.0,40),(4.7,.9,-60),(4.9,.1,-70),(2.1,.6,60))): k.do(.25+.82*i,dur=.45,at=(X,Y,0),yaw=yw); k.do(.25+.82*i,dur=.2,lift=.07); k.do(.45+.82*i,dur=.12,lift=0); s.sfx(.5+.82*i,'shoe_squeak',-9); s.sfx(.3+.82*i,'whoosh_soft',-4)
    def sq(c,t):
        u=smooth((t-q)/.35); r=clamp(u); P=[(-78,-88),(78,-88),(78,88),(-78,88)]; p=poly(P)
        if r>0: c.drawPath(p,fill('ffe27a',.28*r*(1+.25*math.sin(t*7)))); c.drawPath(p,stroke('fff1b0',7,.95*r))
    decal(s,3.4,.20,sq); s.sfx(q,'magic_shimmer',-8); s.sfx(q,'coin_ding',-6); ap(s,0,3.4,.3,.55,1.15); ap(s,.03,3.4,.3,.28,1.75,dur=q+.3)
def flurry(s,k,y,ts,amp=1.):
    """alternating punches at ts and a head that is always somewhere else"""
    for i,t in enumerate(ts):
        g=1 if i%2 else -1; h='RL'[i%2]; punch(k,t,past(y,1.5,-.95 if g>0 else -.80),h,hold=.05,wind=.09); y.do(t-.06,dur=.09,side=g*8*amp,hroll=-g*13*amp,lean=(-9 if i%3==0 else 3)*amp,crouch=.12+.14*(i%2)); smearl(s,k,h,t-.03,t+.05,w=20); s.sfx(t-.02,'whoosh_fast',0 if i%2 else 2)
@shot('B05','b05-0.12')
def _(s):   # the flurry
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; k=kq6(s,fl=.65); y=tq6(s,slv=7); bag6(s); flurry(s,k,y,[.25+.25*i for i in range(9)]); sweatp(s,k,.2,D,3); k.do(.05,dur=.05,emo='yell'); k.do(.05,dur=.05,mopen=0,teeth=1); ap(s,0,2.9,.3,1.15,2.0); ap(s,.03,2.95,.3,1.2,2.45,dur=D)
@shot('B05b','b05:the#3-0.10')
def _(s):   # something is bothering her
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('b05:one')-.25; y=s.actor('tum',px=(1100,1620),ppm=860,yaw=-14,emo='bored',gl=1,look=(-.3,.1),order=3,slv=8); T_=[.2+.42*i for i in range(9)]
    for i,t in enumerate(T_): g=1 if i%2 else -1; y.do(t-.08,dur=.12,side=g*7,hroll=-g*11); s.sfx(t,'whoosh_fast',-3)
    def fs(c,t):
        for i,t0 in enumerate(T_):
            u=(t-t0+.10)/.30
            if 0<u<1: g=1 if i%2 else -1; bighand(c,CL,lerp(-250,1250,1-(1-u)**2)-lerp(0,900,clamp((u-.6)/.4)),470+60*g+20*math.sin(i*4),20,2*g,'fist',side='RL'[i%2],sleeve='ffffff',cuff='f2b632',who='kira')
    s.prop(fs,'back'); y.do(q,dur=.3,look=(.5,.8),hpitch=9,emo='worried'); y.do(q,dur=.35,L=(8,-8,32,'relax',0)); y.do(q+.7,dur=.25,emo='dry'); s.cam(0,.56,.42,1.12); s.cam(q,.58,.50,1.36,dur=.6)
@shot('B05c','b05:cardigan-0.10')
def _(s):   # the sleeve
    s.plate('court_cu',blur=9,fg=False); W0=s.T; D=s.dur; cuffcu(s,[90.,91.]); s.sfx(.3,'sigh_cloth',0); s.sfx(.75,'sad_hit',-8); s.cam(0,.5,.5,1.1)
@shot('B06','b06-0.12')
def _(s):   # a jab, a hook
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; j=W0('b06:jab')+.02; h=W0('b06:hook')+.02; k=kq6(s,fl=.72); y=tq6(s,slv=7); bag6(s); sweatp(s,k,.1,D,5); hd=y.bone('head',0,(0,0,0)); punch(k,j,past(y,1.5,-.95),'R',hold=.2); y.do(j-.07,dur=.10,hroll=16,side=-8,crouch=.2); y.do(j+.45,dur=.25,hroll=0,side=0,crouch=0); k.do(h-.35,dur=.25,twist=24); k.touch(h-.06,'L',past(y,-.55,-.05),.09,'fist'); k.do(h-.03,dur=.12,twist=-30,lean=18); y.do(h-.08,dur=.12,lean=-33); y.do(h+.35,dur=.25,lean=-6); y.do(j+.3,dur=.35,look=(.2,.8)); smearl(s,k,'R',j-.03,j+.05); smearl(s,k,'L',h-.05,h+.14); [s.prop(lambda c,t,q_=q_:swoosh(c,hd[1],hd[2],t-q_,300),'mid') for q_ in(j,h)]; [s.sfx(q_-.04,'whoosh_fast',5) for q_ in(j,h)]; ap(s,0,2.95,.3,1.18,2.1); ap(s,.03,3.05,.3,1.2,2.5,dur=D)
@shot('B06b','b06:casually-0.10')
def _(s):   # fold, and fold
    s.plate('court_cu',blur=9,fg=False); W0=s.T; D=s.dur; a=W0('b06:fold')+.25; b=W0('b06:twice')+.05; cuffcu(s,[a,b]); [s.sfx(q,'sigh_cloth',4) for q in(a,b)]; [s.sfx(q+.2,'pop',-8) for q in(a,b)]; [s.sfx(.3+.5*i,'whoosh_fast',-8) for i in range(3)]; s.cam(0,.5,.5,1.1)
@shot('B06c','b06:so-0.02')
def _(s):   # matching
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('b06:matches')-.1; y=s.actor('tum',px=(1040,1590),ppm=850,yaw=-2,emo='neutral',gl=1,look=(-.3,.7),order=3); y.do(-1,dur=.01,R=(15,-4,30,'relax',0),L=(15,-4,30,'relax',0)); y.do(.35,dur=.2,look=(.4,.7)); y.do(q,dur=.25,emo='gentle',look=(0,.1),hroll=5); s.prop(lambda c,t:[PR.sparkle(c,*bpx(y,'wr'+h,(0,2,6))(t)[:2],90*math.sin(math.pi*clamp((t-q)/.6)),1,'ffffff') for h in 'RL'],'mid')
    k=s.actor('kira',px=(330,1700),ppm=880,yaw=54,emo='shock',look=(.6,.1),smear=0,gl=1,gly=34,flush=.8,order=1,mopen=0); sweatp(s,k,0,D,4); s.sfx(q,'coin_ding',-2); s.cam(0,.50,.44,1.08); s.cam(.02,.52,.44,1.22,dur=D)
