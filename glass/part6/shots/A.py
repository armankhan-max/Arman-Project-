import sys; sys.path.insert(0,'/root/cartoon/films/glass6/shots')
from _pp import *
@shot('A01','a01')
def _(s):   # her face snaps tight
    W0=s.T; D=s.dur; q=W0('a01:snaps')-.05; k=cu(s,'court_cu','kira',x=1130,y=1690,ppm=890,blur=2,z0=1.2,z1=1.26,cy=.42,yaw=18,emo='smug',gl=1,gly=34,look=(.4,-.1)); k.do(q-.25,dur=.2,emo='curious'); k.do(q,dur=.08,emo='angry',lean=7,hpitch=5,look=(.3,0),flush=.3); k.touch(q+.25,'R',lambda t:('px',900,860,60),.18,'fist'); k.blinks[:]=[]; s.cam(q,.59,.41,1.75,dur=.14); s.cam(q+.16,.59,.41,1.85,dur=1.2); s.sfx(q,'metalsnap',0); s.sfx(q,'dong_low',2); s.sfx(q+.3,'whoosh_soft',-4); s.shake(q,9,.2)
@shot('A02','a02-0.12')
def _(s):   # the jab, seen from the wrong end
    s.plate('court_cu',blur=4); W0=s.T; D=s.dur; j=W0('a02:explodes')+.05; k=s.actor('kira',px=(1040,1700),ppm=820,yaw=4,emo='angry',look=(0,0),smear=0,gl=1,gly=34,flush=.35); k.do(-1,dur=.01,L=(10,4,30,'fist',0),R=(16,-6,16,'fist',0)); k.do(j-.35,dur=.3,twist=-22,lean=-5,emo='determined'); k.do(j,dur=.12,twist=20,lean=12,emo='yell'); k.do(j,dur=.05,mopen=0,teeth=1); k.blinks[:]=[]; speed(s,.5,.5,j,1e9,a=.55)
    def fist(c,t):
        u=clamp((t-j)/.16); v=clamp((t-j-.16)/1.4)
        if u>0: sc=lerp(6,34,u*u)+8*v; bighand(c,CL,lerp(860,1010,u),lerp(820,640,u)-20*v,sc,-96+10*(1-u),'fist',side='R',sleeve='ffffff',cuff='f2b632',who='kira')
    s.prop(fist,'screen'); s.sfx(j-.3,'sigh_cloth',0); s.sfx(j,'whoosh_fast',6); s.sfx(j+.18,'timewarp',-6); s.shake(j+.1,12,.3); s.cam(0,.54,.43,1.15); s.cam(j-.3,.54,.43,1.05,dur=.3); s.cam(j,.54,.44,1.3,dur=.2); s.cam(j+.2,.54,.44,1.42,dur=1.4)
@shot('A02b','a02:maya-0.10')
def _(s):   # Maya cannot look
    s.plate('court_mid',blur=1,fg=False); s.cx0=-.6; W0=s.T; D=s.dur; tt(s); q=W0('a02:squeezes')-.05; m=bench6(s,emo='shock',mopen=0); m.do(q,dur=.12,emo='closed',pose='rest',crouch=.03,hpitch=8,hroll=-6); m.do(q,dur=.12,L=(9,17,24,'open',0),browd=0,sh=7); m.tremble(q+.1,D,1.) if hasattr(m,'tremble') else None; s.sfx(q,'gulp',-2); ap(s,0,-.3,2,1.45,2.6); ap(s,.03,-.3,2,1.55,3.3,dur=D)
@shot('A03','a03-0.14')
def _(s):   # swish
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; j=W0('a03:swish')+.12; k=kq6(s); y=tq6(s); bag6(s); y.do(j-.05,dur=.10,hroll=17,side=-9,crouch=.22); punch(k,j,past(y,1.5,-.95),'R',hold=9); smearl(s,k,'R',j-.04,j+.05); s.prop(lambda c,t:swoosh(c,*bpx(y,'head',(0,2,0))(t)[:2],t-j,300,-4),'mid'); q=W0('a03:empty')-.05; k.do(q,dur=.2,emo='shock'); k.do(q,dur=.05,mopen=0); y.do(q+.3,dur=.05,lid=.1); s.sfx(j-.04,'whoosh_fast',7); s.sfx(q+.1,'wind_soft',0); ap(s,0,2.9,.3,1.25,2.2); ap(s,j,3.05,.3,1.35,2.9,dur=.3)
@shot('A04','a04-0.14')
def _(s):   # two inches
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('a04:two')-.1; y=s.actor('tum',px=(1060,1620),ppm=880,yaw=-12,emo='bored',gl=1,look=(-.3,.1),hroll=14,side=-6,order=3); y.blinks[:]=[1.7]
    s.prop(lambda c,t:bighand(c,CL,1330+4*math.sin(t*30),500+3*math.sin(t*23),24,-168,'fist',side='L',sleeve='ffffff',cuff='f2b632',who='kira') if 0 else None,'mid')
    def arm_(c,t): bighand(c,CL,1475+5*math.sin(t*31),620+4*math.sin(t*27),23,2,'fist',side='R',sleeve='ffffff',cuff='f2b632',who='kira')
    s.prop(arm_,'back')
    def mk(c,t):    # a tiny tape measure of a dodge
        u=smooth((t-q)/.3)
        if u<=0: return
        x,yy,_=bpx(y,'head',(0,30,0))(t); x0=x+190; [ (c.drawPath(poly([(x,yy-20),(lerp(x,x0,u),yy-20)],False),stroke(a,w)),[c.drawPath(poly([(z,yy-52),(z,yy+12)],False),stroke(a,w)) for z in(x,lerp(x,x0,u))]) for a,w in((INK,20),('ffe27a',9))]
    s.prop(mk,'mid'); y.do(q+.9,dur=.3,look=(.6,.1)); s.sfx(q,'coin_ding',-6); s.sfx(q+.3,'clink',-8); s.cam(0,.55,.42,1.16); s.cam(.02,.55,.42,1.34,dur=D)
