import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from G import pair,walk2
def ztwo(s,pz,pt,yz,yt,hz=0,ht=0,lz=(0,0),lt=(0,0),o=3):
    z=zo(s,(*pz,0),yaw=yz,hyaw=hz,emo='worried',look=lz,order=o); mq(z); z.do(-1,dur=.01,R=(6,-38,6,'grip',0)); z.hold(-1,'R',BAG(.9)); t_=te(s,(*pt,0),yaw=yt,hyaw=ht,emo='worried',look=lt,order=o-1); t_.do(-1,dur=.01,sh=5,R=(-6,-30,16,'grip',0),L=(-6,-30,16,'grip',0)); return z,t_
@shot('H01','h01-0.10')
def _(s):   # plastered
    y=ycu(s,'elm_run',yaw=8,emo='tired',look=(.2,-.2),bndl=.67,z0=1.3,z1=1.55,cy=.42,rn=190); D=s.dur; y.do(-1,dur=.01,wet=1.,lid=.3); y.wob(0,D+.2,'bob',1.6,1.6); drips(s,[bpx(y,'head',(x,yy,24)) for x,yy in((-14,10),(-5,9),(6,9),(15,11))],0,D,.22,None,'mid',.012,3,'cfe6ff'); wsp(s,.35,PW*.5,330,800,1.4,14); wsp(s,1.3,PW*.53,330,800,1.4,12); s.sfx(.3,'drip1',2); s.sfx(.8,'drip2',2); s.sfx(1.4,'drip3',2)
@shot('H02','h02-0.10')
def _(s):   # nobody follows
    elm(s,'walk',180,.55,cx=-10,cy=2.7,w=4,d=.9); W0=s.T; D=s.dur; a,l=pair(s,-10.0,3.0,yaw=0,g=1,arm=1,lv=.63,look=(.1,-.1),ax=-1); walk2(a,l,-.3,D+.4,(-11.0,2.95),ax=-1,stride=.5,swing=.3); z,t_=ztwo(s,(.2,-.35),(1.1,-.95),0,0,lz=(-.1,0),lt=(-.1,0),o=1); k=W0('h02:nobody')-.1; [s.sfx(.3+.6*i,'splash',-9) for i in range(3)]; q=s.project(.6,-.6,.95); cm(s,0,-10.4,2.7,.95,1.55); s.cam(k,q[0],q[1],3.3,dur=.8)
@shot('H03','h03-0.10')
def _(s):   # half a step, and no more
    elm(s,'side',150,.5,cx=0,cy=-2.4,w=3,d=1.); W0=s.T; D=s.dur; k=W0("h03:try")-.15; q=W0('h03:walk')+.1; z,t_=ztwo(s,(.3,-2.5),(1.45,-2.2),-62,-54,hz=6,ht=6,lz=(-.6,.1),lt=(-.5,-.1)); z.do(k,dur=.3,ease='out',fLf=22,fLu=6,lean=8,L=(2,-14,34,'open',0)); z.do(q,dur=.45,fLf=0,fLu=0,lean=0,L=(4,-34,12,'relax',0),look=(-.4,-.7),hpitch=8); s.sfx(k+.25,'splash',-6); s.sfx(q,'sigh_cloth',-2); cm(s,0,.7,-2.4,.80,1.95); cm(s,.02,.5,-2.4,.85,2.3,dur=D)
@shot('H03b','h03:and-0.10')
def _(s):   # not a word
    t_=pcu(s,'tessa','elm_rev',yaw=-14,emo='worried',look=(-.5,-.1),z0=1.3,z1=1.5,cy=.47); D=s.dur; t_.do(-1,dur=.01,sh=6,smile=-.3); t_.do(D*.45,dur=.35,look=(-.2,-.9),lid=.3); mq(t_); s.prop(tearp(t_,1,.5,sp=.9),'front'); s.sfx(D*.5,'gulp',0)
@shot('H04','h04-0.10')
def _(s):   # their backs
    elm(s,'longr',170,.55,cx=0,cy=-2.9,w=3,d=2); D=s.dur; z,t_=ztwo(s,(1.8,-2.2),(1.6,-3.5),178,176,o=5); a,l=pair(s,-7.0,2.9,yaw=180,g=1,arm=0,ax=-1); a.order=1; l.order=1; walk2(a,l,-.3,D+.4,(-8.2,2.9),ax=-1,stride=.5,swing=.3); cm(s,0,1.2,-2.6,.95,1.75); cm(s,.02,.6,-2.3,1.0,1.45,dur=D)
@shot('H04b','h04:watching-0.10')
def _(s):   # you two, getting smaller
    elm(s,'run',190,.6,cx=-7,cy=2.7,w=4,d=.9); D=s.dur; a,l=pair(s,-7.4,2.5,yaw=180,g=1,arm=1,lv=.5,ax=1); walk2(a,l,-.3,D+.4,(-9.2,2.5),ax=1,stride=.5,swing=.25); [s.sfx(.3+.6*i,'splash',-10) for i in range(3)]; cm(s,0,-7.6,2.8,.85,2.2); cm(s,.02,-9.0,2.8,1.0,1.55,dur=D)
@shot('H05','h05-0.10')
def _(s):   # small, quiet
    elm(s,'wide',190,.6,cx=0,cy=-2.7,w=5,d=2.5); D=s.dur; z,t_=ztwo(s,(-.1,-2.6),(.75,-2.4),-60,-56,lz=(-.6,0),lt=(-.6,0)); vign(s,.55,'0c0630',t1=.5); s.sfx(.2,'wind_soft',4); cm(s,0,.3,-2.5,.7,2.2); cm(s,.02,.1,-1.0,1.0,1.08,dur=D)
@shot('H05b','h05:carrying-0.12')
def _(s):   # the weight of a world
    s.plate('elm_rev',blur=5,fg=False); rain3(s,150,.55); D=s.dur; k=.12; z=zo(s,px=(PW*.40,1330),ppm=560,yaw=14,emo='worried',look=(.1,-.6),order=4); t_=te(s,px=(PW*.60,1330),ppm=560,yaw=-14,emo='worried',look=(-.1,-.6),order=4); mq(z); [(a.do(-1,dur=.01,R=(12,32,6,'flat',-60),L=(12,32,6,'flat',-60)),a.do(k+.2,dur=.10,ease='grav',crouch=.17,sh=8,hpitch=8),a.tremble(k+.3,D+.2,1.2)) for a in(z,t_)]; gy=lambda t:lerp(-520,190,clamp((t-k)/.20)**2)+(46*back(clamp((t-k-.2)/.15)) if t>k+.2 else 0)
    s.prop(lambda c,t:globe(c,PW/2+4*math.sin(t*29)*(t>k+.3),gy(t),330,t,14),'back'); s.sfx(k+.2,'dong_low',4); s.sfx(k+.2,'thump',4); s.shake(k+.2,15,.35); splashes(s,((k+.22,lambda t:(PW*.4,1330,560),2.,16,-90,75),(k+.22,lambda t:(PW*.6,1330,560),2.,16,-90,75)),'front','cfe6ff',1.4); s.sfx(k+.9,'seat_creak',0); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.48,1.10,dur=D)
@shot('H05c','h05:they-0.10')
def _(s):   # they never knew
    s.plate('elm_rev',blur=8,fg=False); rain3(s,160,.55); D=s.dur; z=zo(s,px=(PW*.36,1990),ppm=960,yaw=10,emo='worried',look=(.1,-.1),order=4); mq(z); t_=te(s,px=(PW*.66,1960),ppm=960,yaw=-10,emo='worried',look=(-.1,-.1),order=3); z.do(D*.4,dur=.4,look=(.6,-.2),hyaw=10); t_.do(D*.45,dur=.4,look=(-.1,-.9),lid=.3,hpitch=8); mq(t_); [s.prop(tearp(a,g,t0,sp=.9),'front') for a,g,t0 in((z,1,.0),(t_,-1,.5),(z,-1,.9))]; s.sfx(.6,'drip2',1); s.cam(0,.51,.47,1.12); s.cam(.02,.51,.47,1.28,dur=D)
