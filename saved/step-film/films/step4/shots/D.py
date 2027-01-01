import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from B import trio
from C import mem,OLD
@shot('D01','d01-0.05')
def _(s):   # she looks at the bag
    m=scu(s,'mom','kitchen_cu_r',yaw=-20,emo='worried',look=(-.6,-.5),y=1940,ppm=980,z0=1.3,z1=1.44,cy=.48); warm(s); mq(m); m.do(-1,dur=.01,hpitch=6,browh=3); s.prop(lambda c,t:(c.save(),c.translate(330,1010),c.rotate(-6),rxbag(c,21,0,0),c.restore()),'front'); s.sfx(.3,'heartbeat',3)
@shot('D01b','d01:then-0.10')
def _(s):   # and at the lock
    y=feetcu(s,'kitchen_floor',x=1080,y=1050,ppm=1600,blur=9,yaw=-24,bndl=0.,wet=.8); warm(s); mq(y); D=s.dur; lockon(s,y,'R',-9,sc=1.2); beep(s,y,.9,-1,low=1); s.sfx(.2,'heartbeat',4); s.sfx(1.4,'heartbeat',4); s.cam(0,.46,.30,1.35); s.cam(.02,.46,.74,1.45,dur=.7); s.cam(.75,.46,.75,1.6,dur=D)
@shot('D02','d02-0.10')
def _(s):   # her face in your shoulder
    kit(s); D=s.dur; W0=s.T; k=W0('d02:buries')-.05; y,l,m=trio(s,hug=1,me_='shock'); mq(y); mq(m); m.do(-.3,dur=.01,lean=14,look=(-.4,0)); m.do(k,dur=.35,lean=29,hroll=-16,hpitch=14,lid=1,emo='closed'); mq(m,k); y.do(k+.3,dur=.3,hroll=10,emo='sad',look=(.4,-.3)); mq(y,k+.3); m.wob(k+.4,D+.3,'sh',3,2.4); s.sfx(k+.2,'sigh_cloth',3); cm(s,0,1.32,1.6,1.05,2.8); cm(s,.02,1.28,1.6,1.08,3.3,dur=D)
@shot('D03','d03-0.10')
def _(s):   # the real ones
    y=scu(s,'tum','kitchen_cu_l',yaw=4,emo='worried',look=(0,-.1),bnd=0,wet=.6,z0=1.36,z1=1.78,cy=.45); warm(s); mq(y); D=s.dur; W0=s.T; k=W0('d03:real')-.1; y.do(-1,dur=.01,browh=3); y.do(k,dur=.4,lid=.4,emo='hurt'); y.wob(k,D+.3,'sh',5,2.2); y.do(k+.5,dur=.15,teeth=1,mopen=.10,smile=-.5); y.mcap=.12; [s.prop(tearp(y,g,t0,sp=.8,big=1.25),'front') for g,t0 in((1,k-.1),(-1,k+.3),(1,k+.95),(-1,k+1.2),(1,k+1.7))]; s.sfx(k,'drip1',2); s.sfx(k+.5,'breath',3); s.sfx(k+1.1,'drip2',2)
@shot('D04','d04-0.10')
def _(s):   # not in the gym
    s.plate('gym_court',grade=OLD); s.cx0=0; D=s.dur; stands(s,((11,0),(12,1),(12,2)),emo=('curious','blank','laugh'),pose=('crossed','clasp','rest'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); y=yd(s,(0,3.6,0),yaw=0,emo='hurt',look=(0,0),order=6,bndl=.4); y.do(-1,dur=.01,sh=4,R=(8,-36,6,'fist',0),L=(8,-36,6,'fist',0)); mem(s); s.sfx(0,'timewarp',-8); cm(s,0,0,3.8,1.0,1.7); cm(s,.02,0,3.8,1.0,2.0,dur=D)
@shot('D04b','d04:not#2-0.10')
def _(s):   # not in the rain
    elm(s,'run',190,.6,cx=-5,cy=2.7,w=4,d=.9); D=s.dur; y=me(s,(-5.0,2.75,0),yaw=0,emo='hurt',look=(0,-.2),order=5); y.do(-1,dur=.01,sh=5); mem(s); s.sfx(.1,'rain',-14) if 0 else None; cm(s,0,-5,2.75,1.0,1.7); cm(s,.02,-5,2.75,1.05,2.0,dur=D)
@shot('D05','d05-0.10')
def _(s):   # your own kitchen table
    kit(s); D=s.dur; y,l,m=trio(s,hug=1,me_='closed',emo='closed',le='closed'); mq(m); y.do(-.2,dur=.01,hroll=10,lid=1); m.do(-.2,dur=.01,lean=26,hroll=-14,hpitch=10,lid=1); m.wob(0,D+.3,'sh',2.4,2.); y.wob(0,D+.3,'sh',2.4,1.8); s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),c.scale(q[2]/100,q[2]/100),rxbag(c,.95,0,-3),c.restore()))(pk(s,.22,1.1,.95)),'front'); s.prop(lambda c,t:glow(c,PW*.52,120,1300,'ffc070',.16+.02*math.sin(t*2)),'front'); s.sfx(.3,'clock_ticks',-2); cm(s,0,1.1,1.6,1.0,2.6); cm(s,.02,.5,1.7,1.05,1.35,dur=D)
@shot('D06','d06-0.10')
def _(s):   # no phones
    kit(s,'wide',blur=8,fg=False); D=s.dur; P=((.20,.44,-12),(.42,.30,6),(.64,.36,-5),(.84,.48,12)); k=lambda i:.30+.20*i
    def f(c,t):
        for i,(x,y,r_) in enumerate(P):
            u=(t-k(i))/.34; X,Y=x*PW,y*PH+16*math.sin(t*2+i)
            if u<0: g=back(clamp((t+.1)/.2)); c.save(); c.translate(X,Y); c.rotate(r_); camphone(c,14*g,t); c.restore()
            else: poofc(c,X,Y,u,260,i)
    s.prop(f,'mid'); [s.sfx(k(i),'pop',-1) for i in range(4)]; s.cam(0,.5,.46,1.02); s.cam(.02,.5,.46,1.14,dur=D)
@shot('D06b','d06:and-0.10')
def _(s):   # just the three of you
    kit(s); D=s.dur; y,l,m=trio(s,hug=1,me_='closed',emo='closed',le='gentle'); mq(m); y.do(-.2,dur=.01,hroll=10,lid=1); m.do(-.2,dur=.01,lean=26,hroll=-14,hpitch=10,lid=1); m.wob(0,D+.3,'sh',1.6,1.2); s.prop(tearp(y,1,.2,sp=1.1),'front'); y.do(.7,dur=.5,emo='gentle',lid=1,smile=.1); mq(y,.7); vign(s,.4,'2a0c14',t1=.8); s.sfx(.6,'breath',0); cm(s,0,1.22,1.6,1.05,2.6); cm(s,.02,1.22,1.6,1.05,3.1,dur=D)
