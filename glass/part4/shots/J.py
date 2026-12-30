import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
@shot('J01','j01-0.12')
def _(s):   # on your marks
    s.plate('shed_ydm'); s.cx0=-1; W0=s.T; D=s.dur; g=D-.45; y=s.actor('tum',(-1.75,1.15,0),yaw=62,cast='tumh',emo='determined',look=(.7,0)); y.do(-1,dur=.01,hyaw=-26,crouch=.30,lean=26,R=(8,-14,26,'fist',0),L=(8,-24,-22,'fist',0)); y.wob(0,g,'bob',1.2,2); m=s.actor('maya',(-.10,1.35,0),yaw=-24,emo='grin',look='tum'); m.do(-1,dur=.01,R=(12,8,26,'grip',0)); m.hold(-1,'R',stopw(.85,lambda t:0)); m.do(g-.5,dur=.2,L=(16,34,6,'flat',0)); m.do(g,dur=.10,ease='out',L=(20,-10,24,'flat',0),emo='yell',mopen=0); m.do(-1,dur=.01,mopen=0,teeth=0)
    y.do(g-.2,dur=.2,crouch=.42); y.walk(g,g+.32,(3.6,1.05,0),run=True); s.prop(lambda c,t:dust(c,*pk(s,-1.75,1.1,.03)[:2],t-g,150,18,'f3e2c4'),'mid'); s.sfx(g,'whoosh_fast',4); s.sfx(g-.02,'coin_ding',0); s.sfx(.1,'birds_day',-6); leaves(s,6,3); ap(s,0,-1,1.2,1.05,1.32); ap(s,.03,-.9,1.2,1.08,1.5,dur=D)
@shot('J01b','j01:sprint+0.30')
def _(s):   # the yard, all of it
    s.plate('shed_yd'); s.cx0=0; W0=s.T; D=s.dur; a,b=.12,.78; y=s.actor('tum',(-5.4,.95,0),yaw=80,cast='tumh',emo='determined',look=(.8,0)); y.do(-1,dur=.01,hyaw=-20); y.walk(a,b,(3.05,.95,0),run=True,turn=24); y.do(b+.02,dur=.2,lean=-12); y.do(b+.3,dur=.35,lean=0,emo='dry',pose='hips',hyaw=0); m=s.actor('maya',(4.12,1.25,0),yaw=-50,emo='shock',look=(-.9,0)); m.do(-1,dur=.01,R=(12,4,26,'grip',0)); m.hold(-1,'R',stopw(.85,lambda t:0)); m.do(b,dur=.12,look='tum',lean=-8,wind=0); m.do(b+.1,dur=.3,R=(6,-14,22,'grip',0)); m.wob(b,b+.9,'wind',5,2.4)
    X=lambda t:lerp(-5.4,3.05,clamp((t-a)/(b-a)))
    def tr(c,t):
        for i in range(12):
            u=(t-a-(i+.5)/12*(b-a))
            if u>0: dust(c,*pk(s,-5.4+8.45*(i+.5)/12,.92,.03)[:2],u,46,7,'f3e2c4',i)
        if a<t<b+.1: x=X(t); [c.drawPath(poly([pk(s,x-.35,.9,z)[:2],pk(s,x-2.6-.3*j,.9,z)[:2]],False),stroke('ffffff',7,.75)) for j,z in enumerate((.35,.75,1.1,1.4))]
    s.prop(tr,'mid'); s.sfx(a-.08,'whoosh_fast',6); s.sfx(a,'footsteps_run',2); s.sfx(b,'slide',4); s.sfx(b+.05,'shoe_squeak',-2); s.shake(b,6,.3); ap(s,0,-.6,1.2,1.35,1.04); ap(s,a,.8,1.2,1.32,1.18,dur=b-a); ap(s,b,2.9,1.1,1.12,1.72,dur=.7)
@shot('J01c','j01:under-0.30')
def _(s):   # the hand has barely moved
    s.plate('shed_ydm',blur=9,fg=False); W0=s.T; D=s.dur; q=W0('j01:two')
    def f(c,t):
        c.save(); c.translate(960,560+4*math.sin(t*2)); c.rotate(-4+2*math.sin(t*1.3)); bighand(c,CL,20,560,28,-90,'fist',side='R',sleeve='ffffff'); c.save(); c.scale(30,30); c.translate(0,0); stopw(1.0,lambda u:min(12.,12*smooth(t/.35)),0)(c); c.restore()
        for j,yy in enumerate((60,150,236)): g_=limb([(400,yy+30),(344,yy+4),(262,yy+8)],[36,36,31]); c.drawPath(g_,stroke(INK,18)); c.drawPath(g_,fill('ffffff'))
        th=limb([(-400,330),(-350,210),(-270,120)],[46,42,35]); c.drawPath(th,stroke(INK,18)); c.drawPath(th,fill('ffffff')); c.restore()
        if t>.35: PR.burst(c,960,560,t-.35,r=760,n=22,col='ffe27a')
    s.prop(f,'screen'); s.sfx(.05,'clock_ticks',0); s.sfx(.35,'clink',2); s.sfx(.4,'coin_ding',-4); s.cam(0,.5,.5,1.05); s.cam(.03,.5,.5,1.2,dur=D)
@shot('J01d','j01.end+0.10')
def _(s):   # Maya does the maths
    W0=s.T; D=s.dur; m=cu(s,'shed_ydm','maya',x=1120,y=1610,ppm=890,blur=6,z0=1.14,z1=1.28,cy=.42,yaw=10,emo='shock',look=(-.2,-.6)); m.do(-1,dur=.01,R=(4,-14,28,'grip',0)); m.hold(-1,'R',stopw(1.0,lambda t:12.)); m.do(.30,dur=.15,look=(.4,.1),emo='wow'); s.sfx(.3,'pop',0)
@shot('J02','j02-0.12')
def _(s):   # the walnut
    s.plate('shed_ydm'); s.cx0=-1; W0=s.T; D=s.dur; h=W0('j02:elbow')+.12; NX,NY,NZ=-.92,1.0,.66
    def st(c,t): x,y,p=pk(s,NX,1.0,0); c.save(); c.translate(x,y); c.scale(p/100,p/100); R(c,-26,-62,52,62,5,'9a6238',2.4); [c.drawPath(poly([(xx,-56),(xx+1.5,-6)],False),stroke('6a3f24',1.6,.8)) for xx in(-17,-6,7,18)]; c.drawOval(sk.Rect.MakeLTRB(-27,-71,27,-55),stroke(INK,4.8)); c.drawOval(sk.Rect.MakeLTRB(-27,-71,27,-55),fill('e8c48e')); [c.drawOval(sk.Rect.MakeLTRB(-27*k,-63-8*k,27*k,-63+8*k),stroke('b9824a',1.2)) for k in(.72,.44,.18)]; c.restore()
    s.prop(st,'mid'); y=s.actor('tum',(-1.55,1.02,0),yaw=48,cast='tumh',emo='dry',look=(.5,-.6)); m=s.actor('maya',(.02,1.15,0),yaw=-42,emo='happy',look=(-.4,-.6)); m.do(-1,dur=.01,pose='clasp'); m.wob(0,h,'bob',1.6,2.6); m.do(h,dur=.10,emo='shock',lean=-9,pose='up'); m.do(h+.5,dur=.3,emo='wow',lean=4,pose='clasp'); m.do(h+.5,dur=.1,mopen=0)
    y.do(h-.55,dur=.30,L=(18,24,6,'fist',0),lean=-4); y.do(h-.14,dur=.14,ease='in',lean=30,crouch=.22,L=(1,5,18,'fist',0),poleL=(.6,-1,.6)); y.do(h+.55,dur=.35,lean=0,crouch=0,pose='rest')
    def nut(c,t):
        x,yy,p=pk(s,NX,.95,NZ); 
        if t<h: c.save(); c.translate(x,yy); c.scale(p/100,p/100); walnut(c,1.15); c.restore()
        else: chips(c,x,yy,t-h,2.4,26,('c98a4a','8a5530','f3dfb8')); PR.burst(c,x,yy,t-h,r=230,n=14,col='ffe27a')
    s.prop(nut,'front'); s.sfx(h-.16,'whoosh_fast',-4); s.sfx(h,'crack3',8); s.sfx(h,'thump',0); s.shake(h,8,.25); ap(s,0,-.8,1.1,.85,1.55); ap(s,h-.1,-.85,1.1,.82,1.95,dur=.14); ap(s,h+.35,-.8,1.1,.98,1.6,dur=.5)
@shot('J03','j03-0.12')
def _(s):   # not one word, ever
    W0=s.T; D=s.dur; b=W0('j03:breathe')-.05; m=cu(s,'shed_ydm','maya',x=1120,y=1610,ppm=890,blur=6,z0=1.12,z1=1.24,cy=.44,yaw=8,emo='determined',look=(0,0)); m.do(.02,dur=.2,L=(17,24,14,'flat',0)); m.touch(.02,'R',lambda t:m.bone('chest',t,(5,-8,17)),.25,'flat'); Z=lambda t:m.bone('head',t,(-11+22*clamp((t-b-.2)/.5),-9.5,27)); m.touch(b,'R',Z,.2,'pinch'); m.do(b,dur=.25,emo='smug',L=(5,-30,14,'relax',0)); m.do(b+.8,dur=.2,emo='grin'); m.do(b+.8,dur=.1,mopen=0,teeth=0)
    def zipp(c,t):
        u=clamp((t-b-.2)/.5)
        if u>0: P_=[m.bone('head',t,(-11+22*u*k/8,-13.5+abs(k/8*u-.5)*1.4,27)) for k in range(9)]; pts=[(p[1],p[2]) for p in P_]; c.drawPath(spline(pts,False),stroke(INK,17)); c.drawPath(spline(pts,False),stroke('ffc23d',8)); [c.drawPath(poly([(x,y-9),(x,y+9)],False),stroke(INK,3.4)) for x,y in pts]
    s.prop(zipp,'mid'); s.sfx(.1,'thump',-10); s.sfx(b+.2,'slide',0); s.sfx(b+.75,'click' if False else 'clink',-6)
@shot('J04','j04-0.12')
def _(s):   # one condition
    W0=s.T; D=s.dur; q=W0('j04:one')-.04; m=cu(s,'shed_ydm','maya',x=1120,y=1610,ppm=890,blur=6,z0=1.16,z1=1.34,cy=.42,yaw=14,emo='smug',look=(.5,0)); m.do(q,dur=.18,ease='back',R=(12,16,24,'point',0),lean=6,browd=9); m.do(q+.5,dur=.25,hroll=8,emo='grin'); m.do(q+.5,dur=.1,mopen=0,teeth=0); m.wob(q+.3,D+1,'hpitch',4,2.2); s.sfx(q,'pop',2)
@shot('J04b','j04:next-0.12')
def _(s):   # moving day
    s.plate('town_side'); s.cx0=0; W0=s.T; D=s.dur; X0,X1=-4.9,-.2; b=W0("j04:you're")-.2; y=s.actor('tum',(X0,2.0,0),yaw=70,cast='tumh',emo='bored',look=(.6,0)); y.walk(-.6,D+.6,(X1,2.0,0)); y.do(-1,dur=.01,hyaw=-34); hz=1.60; bob=lambda t:.022*abs(math.sin(t*6.0)); XX=lambda t:y.pos.at(t)[0]; y.touch(-1,'R',lambda t:(XX(t)-.02,1.96,hz-.16+bob(t)),.01,'flat'); y.touch(-1,'L',None,.01)
    def so(c,t): x,yy,p=pk(s,XX(t)+.05,2.0,hz+bob(t)); c.save(); c.translate(x,yy); c.rotate(1.6*math.sin(t*6)); c.scale(p/100,p/100); sofa(c,1.0); c.restore()
    s.prop(so,'back'); m=s.actor('maya',(X0+.2,1.9,0),yaw=26,sit=hz+.44,sitting=1,seat=hz+.44,fwd=26,emo='grin',look=(.4,.1),order=5); m.do(0,dur=.01,mopen=0,teeth=0)
    for i in range(int(D*12)+8): tt=-.05+i/12; m.do(tt,dur=1/12,ease='lin',at=(XX(tt+1/12)+.38,1.9,bob(tt+1/12)))
    m.do(-1,dur=.01,R=(7,-14,26,'grip',0)); m.hold(-1,'R',lambda c,a=None,h=None,ang=0:(c.translate(0,3),boba(c,0,.62))); m.do(b+.6,dur=.3,L=(26,14,8,'point',0),emo='happy'); g=s.actor('g2',(2.0,2.9,0),yaw=-50,emo='shock',look='tum'); g.do(-1,dur=.01,pose='mid'); g.do(1.0,dur=.2,mopen=0)
    dream(s); s.fade(0,.16,.7,0,col='ffffff'); s.sfx(0,'timewarp',-10); s.sfx(.1,'footsteps_walk',0); s.sfx(1.0,'footsteps_walk',0); s.sfx(b+.1,'coin_ding',-10); s.prop(lambda c,t:[dust(c,*pk(s,XX(i*.52)+.1,1.95,.02)[:2],t-i*.52,40,6,'fff3dc',i) for i in range(8) if t>i*.52],'mid')
    n=8; s.cam(0,*[*s.project(XX(0)+.35,2.0,1.60)],1.22); s.cam(.02,*s.project(XX(D)+.45,2.0,1.62),1.42,dur=D,ease='lin')
@shot('J05','j05-0.14')
def _(s):   # not alone
    s.plate('shed_yd'); s.cx0=0; W0=s.T; D=s.dur; q=W0("j05:not")-.1; LX=.15
    def lg(c,t): x,yy,p=pk(s,LX,1.55,0); c.save(); c.translate(x,yy); c.scale(p/100,p/100); c.drawOval(sk.Rect.MakeLTRB(-112,-6,116,10),fill('2a2050',.28)); R(c,-104,-40,208,40,18,'9a6238',2.6); R(c,-100,-37,200,9,5,'b97c4a',0); [c.drawPath(spline([(-80+i*44,-22+(i%2)*8),(-60+i*44,-19+(i%2)*8),(-44+i*44,-23+(i%2)*8)],False),stroke('6a3f24',1.8,.8)) for i in range(4)]; c.drawOval(sk.Rect.MakeLTRB(88,-41,116,1),stroke(INK,5)); c.drawOval(sk.Rect.MakeLTRB(88,-41,116,1),fill('e8c48e')); c.drawOval(sk.Rect.MakeLTRB(95,-31,109,-9),stroke('b9824a',1.4)); c.restore()
    s.prop(lg,'back'); y=s.actor('tum',(-.18,1.42,0),yaw=24,cast='tumh',sit=.40,sitting=1,emo='shy',look=(.1,-.6)); m=s.actor('maya',(.52,1.42,0),yaw=-20,sit=.40,sitting=1,emo='warm',look='tum'); y.do(-1,dur=.01,pose='lap'); m.do(-1,dur=.01,pose='lap'); y.do(.9,dur=.35,look='maya',emo='gentle'); m.do(1.2,dur=.25,side=-10,at=(.46,1.42,0)); m.do(1.5,dur=.3,side=0); y.do(1.38,dur=.15,side=-6); y.do(1.6,dur=.3,side=0,emo='warm'); m.touch(q,'R',lambda t:(.17,1.05,.80),.35,'fist'); y.touch(q+.15,'L',lambda t:(.09,1.05,.80),.30,'fist'); y.do(q+.45,dur=.25,emo='happy'); m.do(q+.45,dur=.25,emo='happy')
    s.prop(lambda c,t:PR.burst(c,*pk(s,.13,1.0,.82)[:2],t-q-.46,r=170,n=12,col='ffe27a'),'mid'); s.prop(lambda c,t:shine(c,1500,140,900,.34,(255,220,150)),'screen'); leaves(s,9,6,.5); s.sfx(q+.45,'pop',2); s.sfx(q+.5,'magic_shimmer',-12); s.sfx(0,'birds_day',0); s.grade(sat=1.06); ap(s,0,.2,1.4,1.10,1.25); ap(s,.03,.15,1.4,.98,1.95,dur=D)
