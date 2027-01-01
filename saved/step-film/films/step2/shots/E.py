import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
STARE=('neutral','curious','blank','suspicious')
@shot('E01','e01-0.14')
def _(s):   # wait...
    y=yc(s,'gym_court',x=960,yaw=0,emo='worried',look=(0,-.4),z0=1.15,z1=1.24,cy=.50); W0=s.T; k=W0('e01:look')-.05; y.do(.05,dur=.2,look=(0,0),emo='curious'); y.do(k,dur=.35,hyaw=-24,look=(-.8,.2)); y.do(k+.6,dur=.45,hyaw=24,look=(.8,.2),emo='nervous'); s.sfx(0,'record_scratch',-4); s.sfx(.2,'heartbeat',2); s.sfx(1.1,'heartbeat',4); s.prop(lambda c,t:c.drawRect(SCREEN,fill('ffffff',.35*max(0,1-t/.14))) if t<.14 else None,'screen')
@shot('E01b','e01:bleachers-0.35')
def _(s):   # all along the benches
    s.plate('gym_blw'); s.cx0=-.8; W0=s.T; D=s.dur; stands(s,((11,0),(12,1),(12,2),(12,3)),emo=STARE,pose=('crossed','clasp','rest','hips'),seed=15,xs=(-6.6,5.2),yaw=0,hop=0); s.sfx(0,'whoosh_soft',2); vign(s,.45); cm(s,0,-3.6,8.6,1.3,1.75); cm(s,.02,1.6,8.6,1.3,1.75,dur=D)
@shot('E02','e02-0.12')
def _(s):   # every single one
    s.plate('gym_bl',blur=2); s.cx0=0; W0=s.T; D=s.dur; q=W0('e02:staring')-.10
    for i,(X,sd,o) in enumerate(((-1.45,34,2),(-.72,23,3),(.0,52,4),(.75,47,3),(1.5,8,2))): a=s.actor(f'c{i}',(X,7.45-.05*i%2,0),cast=crowd_look(sd),yaw=0,emo=STARE[i%4],look=((-.7,.5,.6,-.6,.4)[i],-.1),speaker='NOBODY',order=o,pose=('crossed','rest','hips','clasp','pockets')[i]); a.do(.18+.17*i,dur=.12,look='cam',hyaw=0); s.sfx(.18+.17*i,'pop',-7); a.do(q,dur=.15,lid=0,eye=1.18); a.do(q+.6,dur=.3,eye=1,lid=.35)
    s.sfx(q,'dong_low',-2); vign(s,.5); cm(s,0,0,7.4,1.08,1.35); cm(s,.02,0,7.4,1.10,1.55,dur=D,ease='lin')
@shot('E02b','e02:at-0.12')
def _(s):   # one little dot in the middle
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; stands(s,((11,0),(12,1),(12,2),(12,3)),emo=STARE,pose=('crossed','clasp','rest','hips'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); s.grade(sat=.85,tint=(.88,.90,1.08)); y=you(s,(0,4.4,0),yaw=180,emo='worried',order=6,bndl=.41,pose='self' if 0 else 'clasp')
    s.prop(lambda c,t:(lambda q:c.drawRect(sk.Rect.MakeLTRB(-900,-900,2900,2100),sk.Paint(Shader=sk.GradientShader.MakeRadial((q[0],q[1]-60),760,[fill('14083c',0).getColor(),fill('14083c',.15).getColor(),fill('14083c',.62*smooth(t/.4)).getColor()],[.12,.45,1]))))(pk(s,0,4.4,0)),'mid'); s.sfx(.1,'heartbeat',6); s.sfx(.9,'heartbeat',7); cm(s,0,0,5.4,.9,1.45); cm(s,.02,0,5.6,.95,1.18,dur=D)
@shot('E03','e03-0.12')
def _(s):   # her, of course
    a=tc(s,'gym_bl',yaw=-12,emo='neutral',look=(-.4,0),z0=1.10,z1=1.34); W0=s.T; k=W0('e03:smirking')-.08; a.do(-1,dur=.01,pose='crossed'); a.do(k,dur=.3,emo='smug',hroll=7,look=(-.1,0)); a.do(k+.3,dur=.25,smile=.95); s.sfx(k,'whoosh_soft',-4); s.sfx(k+.2,'pop',-4)
@shot('E04','e04-0.12')
def _(s):   # even Zoe
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; k=W0('e04:Zoe')-.10; y=you(s,(-.55,7.2,0),yaw=30,emo='worried',look=(.7,.1),order=5,bndl=.41); z=zoe(s,(.55,7.25,0),yaw=4,emo='worried',look=(.4,-.6),order=4,pose='clasp'); y.do(.15,dur=.25,emo='curious',hyaw=6); y.do(k,dur=.2,emo='gentle' if 0 else 'worried',browh=2); z.do(k+.3,dur=.35,look=(.5,-.9),hpitch=8,hyaw=14,smile=-.5); mq(z); mq(y); stands(s,((8,0),),emo=STARE,seed=6,xs=(-3.6,3.6),yaw=0,skip=((-1.15,1.45),)); s.sfx(k,'heartbeat',3); cm(s,0,0,7.2,1.0,1.7); cm(s,.02,.12,7.2,1.02,2.0,dur=D,ease='lin')
@shot('E04b','e04:floor-0.55')
def _(s):   # a very interesting floor
    z=zc(s,'gym_bl',yaw=14,emo='worried',look=(.3,-.8),z0=1.16,z1=1.28); W0=s.T; e=W0('e04:embarrassed')-.1; z.do(-1,dur=.01,hpitch=8,smile=-.5); z.do(.35,dur=.18,look=(-.8,-.2)); z.do(.75,dur=.14,look=(.4,-.9)); z.do(e,dur=.3,look=(.35,-.9),smile=-.8,browh=2); z.do(e+.2,dur=.35,R=(8,8,24,'flat',0)) if 0 else None; s.prop(lambda c,t:[(lambda b:c.drawOval(sk.Rect.MakeLTRB(b[0]-40,b[1]-20,b[0]+40,b[1]+20),fill('ff6f8a',.40*smooth((t-e)/.4),blur=9)))(bpx(z,'head',(g*13,-8,18))(t)) for g in(-1,1)],'mid'); s.sfx(.35,'pop',-9); s.sfx(e,'sigh_cloth',-4)
@shot('E04c','e04:standing-0.14')
def _(s):   # one step to the side
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; y=you(s,(-.45,7.2,0),yaw=20,emo='sad',look=(.7,0),order=5,bndl=.41); z=zoe(s,(.25,7.25,0),yaw=24,emo='sad',look=(.6,-.7),order=4); z.do(-1,dur=.01,pose='clasp')
    for i in range(3): z.walk(.15+.46*i,.38+.46*i,(.62+.40*i,7.25,0),turn=24) if 0 else z.do(.15+.46*i,dur=.24,at=(.60+.36*i,7.25,0)); z.do(.15+.46*i,dur=.12,lift=.035); z.do(.27+.46*i,dur=.12,lift=0); s.sfx(.36+.46*i,'shoe_squeak',-3)
    y.do(1.3,dur=.4,emo='hurt',look=(.5,-.5)); mq(z); mq(y); stands(s,((8,0),),emo=STARE,seed=6,xs=(-3.6,3.6),yaw=0,skip=((-1.15,1.45),)); cm(s,0,.15,7.2,.95,1.75); cm(s,.02,.35,7.2,.92,1.55,dur=D)
@shot('E05','e05-0.12')
def _(s):   # nobody
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; stands(s,((11,0),(12,1),(12,2)),emo=STARE,pose=('crossed','clasp','rest','hips'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); y=you(s,(0,3.8,0),yaw=8,emo='sad',look=(-.7,.1),order=6,bndl=.41); y.do(.5,dur=.4,look=(.7,.1)); 
    def rb(c,t): X=-3.4+2.0*t; q=pk(s,X,3.1,.125); c.drawOval(sk.Rect.MakeLTRB(q[0]-q[2]*.14,q[1]+q[2]*.09,q[0]+q[2]*.14,q[1]+q[2]*.14),fill(INK,.3)); c.save(); c.translate(q[0],q[1]); bball(c,q[2]*.125,X*460); c.restore()
    s.prop(rb,'front'); s.sfx(0,'wind_soft',0); s.sfx(.3,'thump',-12); cm(s,0,0,4.0,.8,1.7); cm(s,.02,0,4.2,.85,1.3,dur=D)
@shot('E05b','e05:Nobody#2-0.12')
def _(s):   # cares
    s.plate('gym_bl',blur=2); s.cx0=0; W0=s.T; D=s.dur
    A=[s.actor(f'c{i}',(X,7.4,0),cast=crowd_look(sd),yaw=yw,emo='bored',look=(0,-.2),speaker='NOBODY',order=3) for i,(X,sd,yw) in enumerate(((-1.05,34,10),(.05,47,-4),(1.15,52,-10)))]; a,b,d=A; a.do(-1,dur=.01,R=(-4,-10,28,'grip',0),look=(-.1,-.8),hpitch=9); a.hold(-1,'R',phonep(1.0)); b.do(.15,dur=.25,R=(-8,12,24,'flat',0),emo='closed',hpitch=-8); b.do(.95,dur=.3,R=(5,-41,6,'relax',0),emo='tired',hpitch=0); d.do(.25,dur=.4,yaw=-150); d.do(.0,dur=.2,pose='shrug'); d.do(.6,dur=.3,pose='rest'); s.sfx(.2,'breath',1); s.sfx(.1,'phone_typing',-8); cm(s,0,.05,7.4,1.0,1.75); cm(s,.02,.05,7.4,1.02,1.9,dur=D,ease='lin')
