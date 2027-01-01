import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import sock,mplate

@shot('E01','e01-0.12')
def _(s): old(s,'E','E01',((-.3,0,-.05),(.2,0,.15)),240)
@shot('E02','e02-0.12')
def _(s): old(s,'E','E02',None,240)
@shot('E02b','e02:showed-0.10')
def _(s): old(s,'E','E02b',((0,-.12,0),(.06,0,.05))); noprop(s,-1)
@shot('E03','e03-0.08')
def _(s): old(s,'E','E03',((.2,0,0),(-.15,0,.15)),240)
@shot('E04','e04-0.10')
def _(s):   # from her eyes: they point at the band and cannot stop
    s.plate('court_mid'); D=s.dur; W0=s.T; f=W0('e04:fake')-.1; z=zoe(s,(-.35,.35,0),yaw=8,emo='laugh',look=(0,-.7),order=6); n=s.actor('noah',(.65,.55,0),yaw=-22,emo='laugh',look=(-.3,-.6),speaker='NOBODY',order=4); m=s.actor('maya',(-1.3,.55,0),yaw=24,emo='laugh',look=(.3,-.6),speaker='NOBODY',order=4)
    for i,a in enumerate((z,n,m)): a.mcap=.85; a.laugh(0,D,(1.,1.3,1.1)[i]); a.do(.1+.1*i,dur=.25,lean=(8,-8,8)[i])
    z.do(f,dur=.25,R=(8,-18,36,'point',0)); z.do(W0('e04:attention')-.1,dur=.25,pose='hidemouth'); n.do(-1,dur=.01,pose='hips'); leaves(s,5,4); s.sfx(0,'crowd_laugh',5); cm(s,0,-.3,.4,.95,1.60); cm(s,.02,-.3,.4,.98,1.90,dur=D); s.dolly(0,-.15,.1,0); s.dolly(0,.15,.05,.15,dur=D); bob(s,.3,.4)
@shot('E05','e05-0.12')
def _(s): old(s,'E','E05',((.3,0,-.1),(-.1,0,.2)),239)
@shot('E06','e06-0.10')
def _(s):   # all those ankles, and nothing on them
    s.plate('oak_midc'); D=s.dur
    for i,(x,yy,di,sd) in enumerate(((-2.4,.45,1,34),(-1.3,.95,1,52),(1.7,.55,-1,21),(2.5,1.0,-1,63),(-3.3,.9,1,45),(.5,1.1,-1,14))): a=s.actor(f'k{i}',(x,yy,0),cast=crowd_look(sd),yaw=78*di,speaker='NOBODY',order=int(40-yy*10)); a.walk(-.4,D+.4,(x+di*1.3*(D+.8),yy,0))
    s.sfx(0,'footsteps_walk',3); s.sfx(0,'crowd_murmur',-6); cm(s,0,-.5,.7,.35,2.3); cm(s,.02,.5,.7,.35,2.4,dur=D,ease='lin'); s.dolly(0,-.35,-.3,0); s.dolly(0,.35,-.3,0,dur=D,ease='lin')
@shot('E06b','e06:shock-0.12')
def _(s):   # one step among them, and it goes right through her
    s.plate('oak_midc'); W0=s.T; D=s.dur; k=.14; u=W0('e06:you')-.1; y=you(s,(.05,.45,0),yaw=14,emo='bored',look=(.3,0),order=9,pack=1); y.do(-1,dur=.01,bndn=239); y.walk(-.35,k,(.35,.45,0),turn=14); walkers(s,((-3.6,1.05,1,34),(-.9,1.2,-1,52),(3.9,1.0,-1,21),(1.5,1.25,1,63)),D,sp=1.1); [setattr(a,'order',2) for a in s.actors[1:]]
    y.do(k,dur=.05,bndn=238,emo='hurt',sh=7,lid=.8,hroll=-6); beep(s,y,k,5,low=1,R=1.3); y.tremble(k,k+.8,.8); y.do(k+.8,dur=.4,sh=0,hroll=0,emo='sad',look=(0,-.6),lid=0); y.do(u,dur=.35,look='cam',emo='tired'); s.sfx(k,'zap',1); s.sfx(k,'coin_ding',2); s.sfx(k+.4,'heartbeat',5); s.sfx(u+.3,'breath',2); s.shake(k,16,.4)
    cm(s,0,.25,.45,.80,1.35); cm(s,k,.3,.45,.95,1.75,dur=.14,ease='out'); cm(s,k+.25,.35,.45,1.14,3.2,dur=D-k-.3); s.dolly(0,.2,0,0); s.dolly(0,0,0,.25,dur=D)
