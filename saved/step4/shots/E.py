import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def blanket(s,dx=0.):
    def f(c,t):
        g=lambda X,Y,Z:s.project(X+dx,Y,Z); br=.012*math.sin(t*2.2); top=[g(-1.86,2.22,.60+br),g(-1.66,2.16,.68+br),g(-1.36,2.10,.67+br),g(-1.14,2.02,.56)]; bot=[g(-1.02,1.95,.26),g(-1.13,1.92,.20),g(-1.27,1.92,.25),g(-1.42,1.90,.19),g(-1.58,1.92,.25),g(-1.74,1.94,.20),g(-1.92,2.05,.28)]
        p=spline(top+bot,True,.15); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill('5f9aa6')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
        for i in range(6): x=top[0][0]+i*62; c.drawPath(poly([(x,top[0][1]-90),(x-26,bot[0][1]+60)],False),stroke('8fc4c8',6,.75))
        for j in range(3): yy=top[0][1]+30+j*66; c.drawPath(spline([(top[0][0]-60,yy),((top[0][0]+top[3][0])/2,yy+10),(top[3][0]+80,yy+14)],False),stroke('437c8c',5,.7))
        c.restore()
    s.prop(f,'mid')
def onbed(s,**k):
    d=dict(sit=.55,yaw=20,order=5,sock=1,bnd=1); d.update(k); return yd(s,(-.85,2.05,0),**d)
@shot('E01','e01-0.10')
def _(s):   # morning
    bedroom(s); sunbeam(s); D=s.dur; W0=s.T; k=W0('e01:wake')-.05; y=yd(s,(-1.55,2.25,0),sit=.62,yaw=24,emo='sleepclosed',order=3,sock=1); y.do(-1,dur=.01,pose='lap',fwd=30,flift=10,hroll=12,hpitch=8); y.do(k,dur=.35,pose='up',hroll=0,hpitch=-12,lean=-6); y.wob(k+.2,k+.9,'sway',1.5,3); blanket(s); s.sfx(0,'birds_day',-4); s.sfx(k,'sigh_cloth',0); cm(s,0,-1.3,2.2,.95,1.55); cm(s,.02,-1.3,2.2,.95,1.85,dur=D,ease='lin')
@shot('E01b','e01:expecting-0.10')
def _(s):   # the usual face
    y=scu(s,'tum','bedroom_cu',x=1060,yaw=8,emo='sleepy' if 0 else 'tired',look=(.1,.1),bnd=0,z0=1.08,z1=1.2,cy=.50); morning(s); mq(y); D=s.dur; W0=s.T; k=W0('e01:usual')-.05; y.do(.35,dur=.10,lid=1); y.do(.48,dur=.12,lid=.3); y.do(k,dur=.2,emo='dry',look=(-.3,-.8),hpitch=6); s.sfx(k,'breath',0); s.sfx(.2,'clock_ticks',-4)
@shot('E02','e02-0.10')
def _(s):   # thick socks
    W0=s.T; D=s.dur; y=feetcu(s,'house_sock',x=1160,y=1110,ppm=1700,blur=8,yaw=36,sock=1,bndl=0.); mq(y); k=.42; y.do(-1,dur=.01,fRu=22,fRf=14,fRp=-24); y.do(k-.12,dur=.14,ease='grav',fRu=0,fRp=0); y.do(k+.03,dur=.05,squash=.02); y.do(k+.1,dur=.15,squash=0); s.sfx(k,'thump',-4); s.sfx(.05,'sigh_cloth',3); s.cam(0,.51,.74,1.35); s.cam(.02,.51,.76,1.55,dur=D,ease='lin')
@shot('E02b','e02:Sliding-0.16')
def _(s):   # like every morning
    s.plate('house_sock'); W0=s.T; D=s.dur; y=yd(s,(-2.6,1.05,0),yaw=78,emo='dry',look=(.6,0),order=5,sock=1,bnd=1); y.do(-1,dur=.01,R=(28,4,-8,'open',0),L=(28,10,22,'open',0),fRf=-15,fLf=16,crouch=.24,lean=-6,wind=-3); y.do(0,dur=1.6,ease='out',at=(.1,1.05,0)); y.wob(0,1.5,'lean',5,1.6); y.do(1.2,dur=.35,wind=1,crouch=.05,lean=0,fRf=0,fLf=0); speedl(s,0,1.1,1.05,(.2,1.5),1.2,X0=-4,X1=1); s.prop(lambda c,t:[dust(c,*pk(s,-2.2+.75*i,1.05,.02)[:2],t-.08-.16*i,60,6,'fff6e2',i) for i in range(4)],'mid'); s.sfx(0,'slide',5); s.sfx(1.2,'shoe_squeak',-6); cm(s,0,-1.7,1.05,.95,1.6); cm(s,.02,-.2,1.05,.95,1.6,dur=1.5,ease='out')
@shot('E03','e03-0.10')
def _(s):   # every inch
    D=s.dur; y=feetcu(s,'bedroom_wide',x=1120,y=1000,ppm=1500,blur=10,yaw=34,sock=1,bndl=0.); morning(s); mq(y); y.do(-1,dur=.01,fRu=16,fRf=8,fRp=-18,fLu=0); y.wob(0,D,'fRf',1.6,2.4); y.do(.6,dur=.25,fRu=10); y.do(1.2,dur=.25,fRu=13); n=16
    def f(c,t):
        u=smooth(t/.35); c.drawPath(poly([(240,1062),(240+1700*u,1062)],False),stroke('ffffff',7,.9)); [c.drawPath(poly([(260+i*108,1062),(260+i*108,1062-(74 if i%4==0 else 40)*back(clamp((t-.05-i*.03)/.2)))],False),stroke('ffffff',7,.9)) for i in range(n) if t>.05+i*.03]; j=int(clamp((t-.6)/1.5)*(n-1)); c.drawCircle(260+j*108,1062,20+4*math.sin(t*12),fill('ffd23f')); c.drawCircle(260+j*108,1062,20+4*math.sin(t*12),stroke(INK,6))
    s.prop(f,'front'); [s.sfx(.6+i*.18,'pop',-12) for i in range(8)]; s.cam(0,.5,.70,1.15); s.cam(.02,.5,.72,1.3,dur=D,ease='lin')
@shot('E03b','e03:before-0.10')
def _(s):   # a toe over the floor
    bedroom(s); sunbeam(s); D=s.dur; W0=s.T; k=W0('e03:hit')-.05; y=onbed(s,emo='worried',look=(.1,-.9)); y.do(-1,dur=.01,pose='brace',lean=12,hpitch=10,flift=8,fwd=12); y.do(k,dur=.3,flift=0,fwd=0); y.do(k+.3,dur=.2,emo='closed',lean=4,sh=6); s.sfx(k+.2,'thump',-3); s.sfx(.1,'heartbeat',3); cm(s,0,-.85,2,.80,1.7); cm(s,.02,-.85,2,.66,2.1,dur=D)
@shot('E04','e04-0.10')
def _(s):   # but then
    y=scu(s,'tum','bedroom_cu',x=1060,yaw=-6,emo='closed',look=(0,0),bnd=0,z0=1.15,z1=1.3,cy=.49); morning(s); mq(y); D=s.dur; W0=s.T; k=W0('e04:look')-.05; y.do(-1,dur=.01,sh=6); y.do(.35,dur=.18,emo='dry',lid=.4,sh=0); y.do(k,dur=.25,look=(0,-.9),hpitch=9,emo='curious'); y.do(k+.7,dur=.12,emo='shock',look=(0,-.8)); mq(y,k+.7); s.sfx(k+.7,'pop',0)
@shot('E05','e05-0.10')
def _(s):   # dark, still
    D=s.dur; y=feetcu(s,'bedroom_cu',x=1130,y=1200,ppm=3000,blur=12,yaw=24,sock=1,bndl=0.); s.light(tint=(1.02,.98,1)); mq(y); an=bpx(y,'anR',(0,4.2,5)); s.prop(lambda c,t:[(lambda b,u:PR.sparkle(c,b[0]-120+240*u,b[1]-30,80*math.sin(math.pi*u),1,'ffffff') if 0<u<1 else None)(an(t),(t-.5)/.6)],'mid'); s.sfx(.5,'magic_shimmer',-10); b=an(0); s.cam(0,b[0],b[1]-40,1.0); s.cam(.02,b[0],b[1]-20,1.45,dur=D,ease='smooth')
@shot('E06','e06-0.10')
def _(s):   # open
    D=s.dur; y=feetcu(s,'bedroom_cu',x=1130,y=1130,ppm=1800,blur=10,yaw=24,sock=1,bndl=0.); s.light(tint=(1.02,.98,1)); mq(y); k=.35; lockon(s,y,'R',-9,k,sc=1.2); s.sfx(k,'metalsnap',2); s.sfx(k+.08,'pop',2); s.shake(k,8,.2); y.do(k+.1,dur=.25,fRu=9,fRp=-8); s.cam(0,.49,.72,1.2); s.cam(k,.49,.72,1.4,dur=.15,ease='out')
