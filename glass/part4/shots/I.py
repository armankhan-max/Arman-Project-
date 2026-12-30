import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
VA=6.4
def van(s,ang=lambda t:VA): layer(s,'van',lambda t:(0,0,ang(t),3.55,1.10,0),'back')
def vpt(X,Z,a): r=math.radians(a); dx=X-3.55; return 3.55+dx*math.cos(r)+Z*math.sin(r), -dx*math.sin(r)+Z*math.cos(r)
def lifter(s,ang=lambda t:VA,at=(-.63,.98,0),wheel=True,rot=lambda t:0.,**k):
    van(s,ang); d=dict(cast='tumh',emo='bored',yaw=26,look=(.5,.2),lean=4); d.update(k); y=s.actor('tum',at,**d); hub=lambda t:vpt(.35,.36,ang(t))
    if wheel:
        def w(c,t): X,Z=hub(t); x,yy,p=pk(s,X,1.02,Z); c.save(); c.translate(x,yy); c.scale(p/100,p/100); wheelp(c,1.0,rot(t)); c.restore()
        s.prop(w,'back')
    return y,hub
@shot('I01','i01-0.12')
def _(s):   # Saturday
    s.plate('shed_yd'); s.cx0=0; D=s.dur; m=s.actor('maya',(3.4,1.5,0),yaw=-70,emo='happy',look=(-.6,0)); m.walk(-.4,D+.3,(.6,1.3,0)); m.do(0,dur=.1,hyaw=30); leaves(s,8,4); s.sfx(0,'birds_day',0); s.sfx(.15,'metalcreak',-14); s.sfx(.1,'footsteps_walk',-8); ap(s,0,.6,2.5,2.4,1.12); ap(s,.03,.2,2.2,1.35,1.22,dur=1.0)
@shot('I02','i02-0.24')
def _(s):   # wood glue
    s.plate('van_door'); s.cx0=-2.5; W0=s.T; D=s.dur; o=.12; g=W0('i02:looking'); m=s.actor('maya',(-2.70,4.1,0),yaw=0,emo='happy',look=(0,0)); m.do(-1,dur=.01,R=(8,-20,26,'open',0)); m.do(o,dur=.5,R=(10,-16,32,'open',0)); m.walk(o+.35,o+1.05,(-2.62,3.0,0)); m.do(o+1.0,dur=.3,yaw=38,look=(.7,.2),emo='curious'); m.do(o+.9,dur=.3,pose='rest'); m.do(g+.05,dur=.35,look=(.8,.35),lean=6); m.touch(g+.35,'L',(-2.02,2.95,1.28),.3,'point'); m.wob(g+.4,D+1,'hyaw',7,1.6)
    [swing(s,'van_doorc',(-3.25,3.4),(-2.15,3.4),2.06,lambda t:-112*smooth((t-o)/.55),edge='8a5a38',layer=ly,t0=a0,t1=a1) for ly,a0,a1 in(('mid',-1,o+.55),('back',o+.55,99))]; s.sfx(o-.05,'door_creak',2); s.sfx(o+.4,'birds_day',-8); s.sfx(o+.5,'footsteps_walk',-8); s.prop(lambda c,t:rays(s,*pk(s,-2.7,3.4,1.2)[:2],t,'fff6d8',.22*smooth((t-o)/.5),12,1500)(c,t),'back'); ap(s,0,-2.7,3.4,1.12,1.10); ap(s,.03,-2.45,3.2,1.18,1.42,dur=D)
@shot('I03','i03-0.12')
def _(s):   # her smile forgets what it was doing
    W0=s.T; D=s.dur; q=W0('i03:catches')+.05; m=cu(s,'van_door','maya',x=1120,y=1610,ppm=890,blur=8,z0=1.12,z1=1.14,cy=.42,yaw=36,emo='happy',look=(.6,.4)); m.do(-1,dur=.01,R=(7,-14,28,'grip',0)); m.hold(-1,'R',glueb(1.05)); m.do(q-.25,dur=.25,yaw=12,look=(.3,0)); m.do(q+.05,dur=.12,emo='shock',look=(.2,0),lean=-5); m.wob(q+.3,D+1,'sway',.7,9); m.do(q+.95,dur=.08,R=(9,-16,28,'open',0)); m.hold(q+.95,'R',None); B=bpx(m,'wrR',(0,4,4))
    def g(c,t):
        u=t-q-.95
        if u>0: x,yy,p=B(q+.95); c.save(); c.translate(x,yy+4.9*p*u*u); c.rotate(90*u); c.scale(p/100*1.05,p/100*1.05); glueb(1.)(c); c.restore()
    s.prop(g,'front'); s.sfx(q,'record_scratch',-4); s.sfx(q+1.5,'thump',-6); s.cam(q+.02,1120/PW,.42,1.42,dur=.22,ease='out')
@shot('I04','i04-0.20')
def _(s):   # one shoulder, one van
    s.plate('van_in'); s.cx0=-.5; W0=s.T; D=s.dur; y,hub=lifter(s,lambda t:VA+.18*math.sin(t*1.6)); y.do(-1,dur=.01,L=(5,-26,20,'relax',0),R=(8,-26,18,'relax',0)); y.do(.9,dur=.3,look=(.3,-.3),hroll=6); y.wob(0,D+1,'hpitch',5,1.2); s.sfx(.05,'dong_low',2); s.sfx(.1,'metalcreak',-6); s.sfx(0,'whoosh_soft',0); s.prop(lambda c,t:dust(c,*pk(s,3.55,1.0,.03)[:2],(t-.1)*.6,60,8,'d8c8b0'),'mid'); ap(s,0,-.62,1,1.15,2.3); ap(s,.35,.55,1.1,1.28,1.05,dur=1.5)
@shot('I04b','i04:shoulder-0.62')
def _(s):   # humming under it
    s.plate('van_cu'); s.cx0=-.7; W0=s.T; D=s.dur; y,hub=lifter(s,lambda t:VA+.18*math.sin(t*1.6)); y.do(-1,dur=.01,L=(5,-26,20,'relax',0),R=(8,-26,18,'relax',0)); y.do(.35,dur=.3,emo='closed',hroll=-7); y.wob(.3,D+1,'hroll',5,1.3); s.sfx(.1,'metalcreak',-10); ap(s,0,-.62,1,1.16,1.12); ap(s,.03,-.60,1,1.20,1.32,dur=D)
@shot('I04c','i04:while-0.12')
def _(s):   # and a wheel going on
    s.plate('van_in'); s.cx0=-.5; W0=s.T; D=s.dur; r=lambda t:0; y,hub=lifter(s,lambda t:VA+.18*math.sin(t*1.6),at=(-.50,.98,0),yaw=46,look=(.7,-.1),rot=lambda t:0); H=lambda t:pk(s,hub(t)[0]-.11,1.0,hub(t)[1]-.02); wr=lambda t:760*(t-.2)*(t>.2)
    def wrn(c,t): x,yy,p=H(t); c.save(); c.translate(x,yy); c.scale(p/100,p/100); wrenchp(1.15,wr(t))(c); c.restore()
    s.prop(wrn,'mid'); y.do(-1,dur=.01,R=(10,-28,16,'relax',0)); y.touch(-1,'L',lambda t:('px',H(t)[0]+13*math.cos(math.radians(wr(t)))*H(t)[2]/100,H(t)[1]+13*math.sin(math.radians(wr(t)))*H(t)[2]/100,20),.01,'point'); y.do(-1,dur=.01,emo='smug')
    [s.sfx(.25+.24*i,'clock_ticks',-2) for i in range(int((D-.3)/.24))]; s.sfx(.2,'metalsqueeze',-10); ap(s,0,-.15,1,1.15,1.9); ap(s,.03,-.05,1,1.15,2.15,dur=D)
@shot('I05','i05-0.14')
def _(s):   # nobody breathes
    s.plate('van_in'); s.cx0=-.5; W0=s.T; D=s.dur; y,hub=lifter(s,at=(-.60,.98,0),yaw=30,emo='shock',look=(0,0)); m=s.actor('maya',(-2.35,2.4,0),yaw=44,emo='shock',look='tum',pose='mid'); y.do(-1,dur=.01,hyaw=-52,look=(-.8,.1),L=(16,-10,24,'open',0)); y.do(.75,dur=.05,lid=.1); y.do(.85,dur=.05,lid=1)
    fallp(s,lambda c,t:(R(c,-3,-3,6,6,1.2,'ffc23d',1.3),c.drawCircle(0,0,1.2,fill(INK))),(.10,.75,.95),(-.45,-.2,.2),.05,spin=420); s.sfx(.55,'clink',4); s.sfx(.78,'clink',-4); s.sfx(.95,'clink',-10); s.sfx(.2,'wind_soft',-6); ap(s,0,-1.1,1.5,1.18,1.28); ap(s,.03,-1.15,1.5,1.18,1.36,dur=D)
@shot('I06','i06-0.10')
def _(s):   # a fair question
    W0=s.T; D=s.dur; m=cu(s,'van_door','maya',x=1130,y=1600,ppm=880,blur=7,z0=1.14,z1=1.30,cy=.42,yaw=22,emo='worried',look=(.6,.1)); m.do(W0('i06:why')-.1,dur=.25,emo='curious',R=(12,-6,32,'point',0),hroll=6); m.do(W0('i06:van')-.12,dur=.2,emo='shock',lean=6); s.sfx(0,'whoosh_soft',-10)
