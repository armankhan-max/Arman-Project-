import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def duo(s,cx=.25,emo='angry'):
    """coach and her in front of the bleachers"""
    s.plate('gym_bl'); s.cx0=0; y=you(s,(-.42,7.1,0),yaw=30,hyaw=4,emo='worried',look=(.6,.2),order=4,bndl=.41); c_=coach(s,(.72,6.9,0),yaw=-40,emo=emo,look=(-.6,-.1),order=5); return y,c_
@shot('D01','d01-0.10')
def _(s):   # RUN!
    y=cc(s,'gym_rev',yaw=-8,emo='angry',look=(-.1,-.1),z0=1.08,z1=1.14); W0=s.T; k=W0('d01:RUN')-.06; y.do(.0,dur=.1,lean=3); y.do(k,dur=.10,ease='back',lean=12,R=(28,12,22,'point',0),sh=7); y.tremble(k,s.dur+.1,.9); s.prop(lambda c,t:rays(s,*bpx(y,'head',(0,-6,20))(t)[:2],t,'ffe0a0',.30*(t>k),18)(c,t),'back'); s.sfx(k,'whoosh_fast',3); s.shake(k,18,.35); s.cam(k,.6,.45,1.32,dur=.10,ease='out')
@shot('D01b','d01:What-0.12')
def _(s):   # what is wrong with you
    s.plate('gym_bl',blur=5,fg=False); W0=s.T; D=s.dur; w=W0('d01:wrong')-.06; y=you(s,px=(600,2030),ppm=930,yaw=38,emo='hurt',look=(.6,.1),order=4,bndl=.41); c_=coach(s,px=(1580,1990),ppm=930,yaw=-50,emo='angry',look=(-.7,-.1),order=6); c_.do(.02,dur=.16,R=(26,-4,18,'open',0),L=(26,-4,18,'open',0),lean=10); c_.do(w,dur=.14,lean=17,hroll=-6); mq(y); y.do(.08,dur=.12,lean=-7,lid=.6,wind=2,sh=6); y.do(w,dur=.12,lean=-11,look=(.3,-.4)); spitf(s,c_,.1,D); s.shake(w,8,.2); s.cam(0,.50,.53,1.12); s.cam(.02,.50,.52,1.26,dur=D,ease='lin'); s.sfx(.05,'whoosh_soft',2)
def spitf(s,a,t0,t1,g=-1,seed=3):
    q=random.Random(seed); P_=[(q.uniform(t0,t1-.2),q.uniform(-.5,.35),q.uniform(1.6,2.6),q.uniform(5,11)) for _ in range(26)]; F=bpx(a,'head',(0,-14,24))
    def f(c,t):
        for k,an,v,r in P_:
            u=t-k
            if 0<u<.45: x,y,p=F(max(.02,k)); c.drawCircle(x+g*p*v*u*math.cos(an)*.7,y+p*v*u*math.sin(an)*.7+p*1.6*u*u,r*(1-u),fill('e6f6ff',.95))
    s.prop(f,'mid')
@shot('D01c','d01:Move-0.10')
def _(s):   # your feet
    s.plate('gym_bl',blur=6,fg=False); W0=s.T; D=s.dur; f=W0('d01:feet')-.06; y=you(s,px=(820,1120),ppm=1400,yaw=26,emo='worried',order=4,bndl=.41); c_=coach(s,px=(1560,1130),ppm=1350,yaw=-50,emo='yell',order=3); y.tremble(0,D+.2,.8); fingerdown(s,1500,-.0,f); flashb(y,f,.4); s.sfx(f,'beep_low',2); s.sfx(.05,'whoosh_fast',1); s.cam(0,.48,.74,1.15); s.cam(.02,.46,.77,1.45,dur=D)
def fingerdown(s,x0,t0,k):
    L=lambda t:s.getlight(t)
    def f(c,t): u=back(clamp((t-t0)/.22),1.4); j=26*max(0,1-abs(t-k)/.10); bighand(c,L(t),lerp(2000,1290,u)-j,lerp(120,520,u)+j,15,232,'point','R',sleeve='3f6fd0')
    s.prop(f,'screen')
@shot('D02','d02-0.14')
def _(s):   # I can't
    y=yc(s,'gym_bl',yaw=10,emo='hurt',look=(.5,.2),z0=1.18,z1=1.26); W0=s.T; k=W0("d02:can't")-.05; y.mcap=1.; y.do(-1,dur=.01,mw=.7); y.do(k,dur=.25,look=(.1,-.7),hpitch=7,sh=6); y.do(k+.02,dur=.3,R=(-8,-13,17,'fist',0)); s.sfx(.1,'heartbeat',0)
@shot('D03','d03-0.10')
def _(s):   # small voice, tall coach
    y,c_=duo(s); W0=s.T; D=s.dur; q=W0('d03:tight')-.1; mq(y); y.do(-1,dur=.01,pose='clasp',sh=5); y.do(.1,dur=.3,look=(.2,-.7),hpitch=6); y.do(q,dur=.25,R=(-7,-7,18,'flat',0),lid=.75); c_.do(-1,dur=.01,pose='hips'); c_.do(.3,dur=.25,emo='suspicious',lean=9,hroll=-8); mq(c_)
    stands(s,((7,0),),emo=('curious','neutral'),seed=5,X0=.1,xs=(-3.6,3.6)); s.sfx(q,'gulp',0); s.sfx(.2,'crowd_murmur',-12); cm(s,0,.15,7.0,.95,1.55); cm(s,.02,.0,7.0,1.02,1.9,dur=D,ease='lin')
@shot('D04','d04-0.12')
def _(s):   # please
    y=yc(s,'gym_bl',yaw=16,emo='scared',look=(.6,.3),z0=1.12,z1=1.26); W0=s.T; k=W0('d04:just')-.05; y.mcap=1.; y.do(.02,dur=.3,R=(-2,-4,24,'flat',0),L=(-2,-4,24,'flat',0),browh=2); y.do(k,dur=.25,hroll=6,look=(.6,.1),emo='sad'); y.do(k+.7,dur=.3,look=(.8,.3),emo='hurt'); s.prop(sweatp(bpx(y,'head',(-19,8,8)),.6) if 0 else (lambda c,t:None),'mid'); s.sfx(.05,'sigh_cloth',-3)
@shot('D05','d05-0.10')
def _(s):   # sick of it
    y=cc(s,'gym_rev',yaw=-16,emo='angry',look=(-.4,-.1),z0=1.14,z1=1.26); W0=s.T; k=W0('d05:excuses')-.08; y.do(.02,dur=.14,R=(14,-6,24,'fist',0),L=(14,-6,24,'fist',0),lean=9,hroll=4); y.do(k,dur=.16,R=(36,6,8,'flat',0),hroll=-7,lean=3); steam(s,bpx(y,'head',(-24,4,0)),.1,-1,v=1.5); steam(s,bpx(y,'head',(24,4,0)),.1,1,v=1.5,seed=2); s.sfx(.1,'steamhiss',-6); s.sfx(k,'whoosh_fast',1); s.shake(.05,10,.25)
@shot('D06','d06-0.12')
def _(s):   # in front of everyone
    s.plate('gym_blw'); s.cx0=-.5; W0=s.T; D=s.dur; e=W0('d06:entire')-.12; stands(s,((10,0),(11,1),(12,2),(12,3)),emo=('shock','curious','wow','worried'),seed=8,X0=-.4,xs=(-6.6,5.2),skip=((-1.25,.55),) if 0 else ()); y=you(s,(-.75,6.5,0),yaw=32,emo='ashamed',look=(.3,-.6),order=6,bndl=.41,pose='clasp'); y.do(-1,dur=.01,sh=6); c_=coach(s,(.35,6.3,0),yaw=-44,emo='angry',look=(-.6,-.1),order=7); c_.do(.02,dur=.16,R=(28,4,22,'point',0),lean=12); c_.wob(.1,1.3,'hpitch',5,4); mq(c_); mq(y); s.sfx(e,'crowd_gasp',-6); s.sfx(.05,'dong_low',-6); s.shake(.1,8,.25); cm(s,0,-.2,6.4,1.0,2.0); cm(s,.6,-.4,6.8,1.15,1.10,dur=D-.8)
@shot('D07','d07-0.10')
def _(s):   # every single day
    y=cc(s,'gym_bl',yaw=-20,emo='angry',look=(-.4,-.1),z0=1.12,z1=1.24); W0=s.T; e=W0('d07:Every')-.02; a=W0('d07:attitude')-.08; [y.do(e+.36*i,dur=.12,ease='back',R=(12,(8,-6)[i%2],36,'point',0),lean=(10,5)[i%2]) for i in range(4)]; y.do(a,dur=.14,R=(30,14,14,'open',0),L=(30,14,14,'open',0),hroll=7); spitf(s,y,.1,s.dur,seed=6); s.shake(a,8,.2); s.sfx(.02,'whoosh_soft',1); s.sfx(a,'whoosh_soft',2)
@shot('D07b','d07:same-0.10')
def _(s):   # smaller and smaller
    y,c_=duo(s,emo='angry'); W0=s.T; D=s.dur; c_.do(-1,dur=.01,lean=14,R=(30,14,14,'open',0),L=(28,-10,20,'open',0)); c_.wob(0,D,'hroll',4,4); y.do(-1,dur=.01,emo='ashamed',look=(.1,-.8),pose='clasp',sh=4); y.do(.1,dur=.7,scale=.80 if 0 else 1,crouch=.16,slump=1,hpitch=10,lean=-3) if 0 else y.do(.1,dur=.7,crouch=.14,slump=1.,hpitch=10,sh=9); mq(y); spitf(s,c_,.0,D,seed=9); s.prop(lambda c,t:(lambda q,x:c.drawOval(sk.Rect.MakeLTRB(x[0]-q[2]*1.2,x[1]-q[2]*.1,x[0]+q[2]*.7,x[1]+q[2]*.24),fill('1c0f3c',.42*smooth(t/.5))))(pk(s,.72,6.9,0),pk(s,-.2,6.8,0)),'back'); s.sfx(.05,'whoosh_soft',0); cm(s,0,.15,7.0,.95,1.7); cm(s,.02,.05,7.0,.92,2.0,dur=D,ease='lin')
@shot('D08','d08-0.10')
def _(s):   # five steps, right there
    s.plate('gym_blw'); s.cx0=-.5; W0=s.T; D=s.dur; r=W0('d08:RIGHT')-.08; f=W0('d08:five')-.06; stands(s,((9,1),(10,2)),emo=('curious','neutral','worried'),seed=4,X0=-1.8,xs=(-6.4,5.0)); y=you(s,(-2.0,7.0,0),yaw=24,emo='scared',look=(.7,-.4),order=4,bndl=.41,pose='clasp'); c_=coach(s,(1.35,6.9,0),yaw=-30,emo='angry',look=(-.7,-.2),order=5); c_.do(.02,dur=.16,L=(14,8,26,'open',0),lean=6); c_.do(r,dur=.14,ease='back',R=(18,-10,34,'point',-40),L=(10,-20,14,'fist',0),lean=13,sh=6); mq(y)
    for i in range(5):
        X,Y=-1.62+.52*i,6.35-.62*(i*.42)+.18*(i%2); k=f+.17*i; decal(s,X,Y,lambda c,t,k=k:(lambda g:shoeprint(c,2.6*g,'ff5a5a' if int(t*6)%2 and t>r else 'ffd23f') if g>.01 else None)(pop(t,k,.18)),rot=-62); s.sfx(k,'beep',-2); s.sfx(k,'pop',-4)
    s.shake(r,14,.3); s.sfx(r,'whoosh_fast',2); cm(s,0,-.3,6.6,.9,1.35); cm(s,r,-.3,6.5,.85,1.6,dur=.14,ease='out')
@shot('D08b','d08:or-0.10')
def _(s):   # or you fail
    y=cc(s,'gym_rev',yaw=-4,emo='angry',look=(0,0),z0=1.12,z1=1.30); W0=s.T; f=W0('d08:fail')-.06; y.do(-1,dur=.01,L=(2,-6,30,'grip',0),R=(14,8,26,'pinch',0)); y.hold(-1,'L',lambda c,a=None,h=None,ang=0:(clipb(1.1,-4)(c),(c.save(),c.translate(0,4),[c.drawPath(poly([(-6*g,-8),(6*g,6)],False),stroke('e8304a',3.6)) for g in(-1,1) if a is not None and a.q['t']>f],c.restore()))); y.hold(-1,'R',lambda c,a=None,h=None,ang=0:c.drawPath(poly([(-7,-7),(7,7)],False),stroke('e8304a',4))); y.do(f-.06,dur=.10,R=(0,2,34,'pinch',0),lean=8); y.do(f+.16,dur=.16,R=(18,-4,26,'pinch',0)); s.sfx(f,'crinkle2',3); s.sfx(f,'dong_low',2); s.shake(f,14,.3)
