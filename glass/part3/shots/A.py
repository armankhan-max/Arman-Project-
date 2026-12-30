import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
@shot('A01','a01')
def _(s):   # still holding what somebody threw: a ball that isn't hers
    s.plate('stair_mid'); W0=s.T; D=s.dur; y=tyl(s,(-1.05,.35,0),yaw=30,emo='shock',wet=1,look=(.5,.4)); y.do(-1,dur=.01,R=(12,10,30,'grip',0),poleR=(1,-.6,0)); y.hold(-1,'R',lambda c,a=None,h=None,ang=0:football(c,12,-14)); y.do(.25,dur=.3,emo='dry',look=(.3,.2)); y.do(.55,dur=.35,yaw=-48,look=(-.6,0),R=(24,-14,14,'grip',0)); y.do(.95,dur=.14,ease='out',R=(38,8,16,'open',0),twist=-14); y.hold(1.02,'R',None); y.do(1.3,dur=.35,yaw=46,R=(5,-43,5,'relax',0),twist=0,look=(.8,.1),emo='curious')
    def b(c,t):
        u=t-1.02
        if 0<u<1.2: x,yy,p=pk(s,-1.45-3.0*u,.2,1.45+1.9*u-4.9*u*u); c.save(); c.translate(x,yy); football(c,p*.12,-u*700); c.restore()
    s.prop(b,'mid'); drips(s,[bpx(y,'head',(-14,-18,8)),bpx(y,'head',(14,-18,8)),bpx(y,'wrL',(0,-9,2)),bpx(y,'pel',(-9,0,12)),bpx(y,'pel',(9,0,12))],0,D,.34,floor=lambda x,p:pk(s,-1.05,.30)[1]); decal(s,-1.05,.28,lambda c,t:puddle(c,.35+.3*smooth(t/2),4,34))
    s.sfx(0,'catch',-6); s.sfx(1.0,'whoosh_fast',-6); [s.sfx(.2+.45*i,f'drip{1+i%3}',-4) for i in range(5)]; ap(s,0,-1.0,.35,1.25,1.95); ap(s,.35,-.45,.35,1.1,1.32,dur=1.5)
@shot('A02','a02-0.12')
def _(s):   # the girl with the paint
    W0=s.T; D=s.dur; p_=W0('a02:paint')-.1; sm=W0('a02:smudged'); y=cu(s,'stair_cu','maya',x=1120,y=1620,ppm=900,blur=3,z0=1.10,z1=1.34,cy=.42,yaw=-62,emo='curious',look=(-.4,0)); y.do(-1,dur=.01,L=(-6,-19,28,'grip',0),R=(2,-22,26,'flat',0)); y.hold(-1,'L',towelf(1.05)); y.do(.10,dur=.5,yaw=16,look=(0,0),emo='warm'); y.wob(.45,1.1,'hroll',5,1.6); y.do(W0('a02:short'),dur=.3,hroll=9,browh=5); y.do(W0('a02:hair')+.1,dur=.3,hroll=0)
    y.do(p_,dur=.3,yaw=-24,look=(-.1,0),emo='gentle'); y.touch(sm-.15,'R',lambda t:y.bone('head',t,(7+6*math.sin((t-sm)*13),-9,27)),.22,'flat'); y.do(sm+.05,dur=.15,lid=.7,low=.5); y.touch(sm+.95,'R',None,.3); y.do(sm+.95,dur=.3,R=(2,-22,26,'flat',0),emo='grin'); y.do(sm+1.0,dur=.2,mopen=0,teeth=0)
    def g(c,t):
        x,yy,pp=bpx(y,'head',(20,-6,20))(t); [PR.sparkle(c,x+dx*pp/100,yy+dy*pp/100,26*math.sin(math.pi*clamp((t-p_-.2-i*.12)/.55)),1,'ffe27a') for i,(dx,dy) in enumerate(((12,-16),(24,4),(4,16))) if 0<(t-p_-.2-i*.12)<.55]
    s.prop(g,'mid'); s.sfx(p_+.2,'magic_shimmer',-14); s.sfx(sm,'sigh_cloth',-6); s.sfx(.15,'whoosh_soft',-8)
@shot('A03','a03-0.12')
def _(s):   # the toss
    s.plate('stair_mid'); W0=s.T; D=s.dur; k=W0('a03:tosses')+.10; h=k+.62; y=tyl(s,(-1.15,.35,0),yaw=48,emo='curious',wet=1,look='maya'); m=s.actor('maya',(1.25,.45,0),yaw=-58,emo='warm',look='tum'); m.do(-1,dur=.01,L=(4,-22,24,'grip',0)); m.hold(-1,'L',towelf(1.05)); m.do(k-.34,dur=.24,L=(12,-38,-12,'grip',0),twist=12,lean=-5,crouch=.05); m.do(k-.08,dur=.12,ease='out',L=(8,8,42,'open',0),twist=-12,lean=8,crouch=0); m.hold(k,'L',None); m.do(k+.5,dur=.4,L=(3,-33,3,'fist',0),lean=0,twist=0)
    A=(.68,.4,1.42); 
    def ctr(t): u=clamp((t-k)/.62); return lerp(A[0],-.62,u),.38,A[2]+(1.16-A[2])*u+1.15*u*(1-u)*1.2
    y.do(k+.15,dur=.25,look=(.5,.5),emo='shock'); y.touch(h-.24,'L',lambda t:ctr(max(t,h)),.24,'open'); y.touch(h-.18,'R',lambda t:(-.74,.30,1.06),.2,'open'); y.do(h,dur=.08,lean=-6,emo='wow'); y.do(h+.15,dur=.3,lean=0,emo='curious')
    def f(c,t):
        if t>k: X=ctr(t); x,yy,p=pk(s,*X); c.save(); c.translate(x,yy); towelf(p/100*1.05,-420*(min(t,h)-k)/.62)(c); c.restore()
    s.prop(f,'mid'); s.prop(lambda c,t:PR.burst(c,*pk(s,-.62,.38,1.16)[:2],t-h,r=150,n=10,col='ffffff'),'mid'); s.sfx(k-.05,'whoosh_soft',2); s.sfx(h,'catch',2); drips(s,[bpx(y,'wrR',(0,-9,2)),bpx(y,'pel',(9,0,12))],0,D,.5,floor=lambda x,p:pk(s,-1.1,.30)[1]); decal(s,-1.15,.28,lambda c,t:puddle(c,.7,4,34))
    ap(s,0,.25,.4,1.15,1.42); ap(s,k,.0,.4,1.15,1.40,dur=.6); ap(s,h+.1,-.12,.4,1.12,1.5,dur=D-h)
@shot('A04','a04-0.10')
def _(s):   # that's Maya
    y=cu(s,'stair_cu','maya',x=1150,y=1660,ppm=960,blur=3,z0=1.30,z1=1.36,cy=.42,yaw=12,emo='smug',look=(0,0)); y.do(0,dur=.16,ease='back',R=(12,20,18,'peace',-10),hroll=8,emo='happy'); y.do(.42,dur=.2,R=(24,24,22,'peace',10)); 
    s.prop(lambda c,t:rays(s,1150,560,t,'ffffff',.30,16)(c,t),'back'); s.prop(lambda c,t:PR.burst(c,1150,520,t-.02,r=760,n=22,col='ffe27a'),'back'); s.sfx(0,'pop',2); s.sfx(.05,'coin_ding',-8)
@shot('A05','a05-0.16')
def _(s):   # she looks at the puddle, then at her, and lets it go
    s.plate('stair_mid'); W0=s.T; D=s.dur; a=W0('a05:ask'); y=tyl(s,(-.55,.35,0),yaw=40,emo='nervous',wet=1,look='maya'); m=s.actor('maya',(.75,.45,0),yaw=-48,emo='curious',look='tum',pose='hips'); towelhead(s,y,lambda t:1.,lambda t:smooth(t/.2)*(1-smooth((t-1.1)/.3)))
    y.touch(-1,'L',lambda t:y.bone('head',t,(17+4*math.sin(t*26),10,14)),.01,'flat'); y.touch(-1,'R',lambda t:y.bone('head',t,(-17+4*math.sin(t*26),10,14)),.01,'flat'); y.touch(1.2,'R',None,.3); y.touch(1.2,'L',None,.3); y.wob(0,1.2,'hroll',5,4.2)
    m.do(.15,dur=.35,look=(-.7,-.9),hpitch=10); m.do(a-.05,dur=.3,look='tum',hpitch=0,browd=8); m.do(a+.45,dur=.3,pose='shrug',emo='gentle'); m.do(a+1.05,dur=.35,pose='hips'); decal(s,-.55,.26,lambda c,t:puddle(c,.8+.2*t/D,4,42)); drips(s,[bpx(y,'wrR',(0,-9,2)),bpx(y,'pel',(-9,0,12)),bpx(y,'pel',(9,0,12)),bpx(y,'wrL',(0,-9,2))],0,D,.3,floor=lambda x,p:pk(s,-.55,.30)[1])
    [s.sfx(.15+.36*i,f'drip{1+i%3}',0) for i in range(6)]; s.sfx(0,'sigh_cloth',-6); s.sfx(a+.45,'sigh_cloth',-12); ap(s,0,.1,.4,.92,1.62); ap(s,.05,.12,.4,1.12,1.92,dur=D)
@shot('A06','a06-0.14')
def _(s):   # not a phone
    W0=s.T; o=W0('a06:pull')-.08; y=cu(s,'stair_cu','maya',x=1100,y=1560,ppm=860,blur=3,z0=1.12,z1=1.24,cy=.44,yaw=-10,emo='curious',look=(-.2,-.5)); y.touch(-.2,'R',lambda t:y.bone('chest',t,(-2,-9,17)),.2,'fist'); y.do(o,dur=.25,look=(-.15,0),emo='smug'); y.touch(o+.05,'R',lambda t:y.bone('head',t,(-34,-16,24)),.24,'grip')
    def brush(c,a=None,h=None,ang=0):
        c.rotate(18); st_=limb([(0,9),(0,-13)],[1.5,1.9]); c.drawPath(st_,stroke(INK,2.4)); c.drawPath(st_,fill('e0924a')); R(c,-2.5,-18,5,5.4,.6,'c9d2e4',1.5); b=spline([(-2.7,-18),(-3.4,-24),(0,-29.5),(3.4,-24),(2.7,-18)],True,.14); c.drawPath(b,stroke(INK,2.4)); c.drawPath(b,fill('ffd02e')); c.drawPath(spline([(-1.6,-20),(-1.8,-24)],False),stroke('fff2a8',1.2))
    y.hold(o+.04,'R',brush); y.wob(o+.3,s.dur,'wind',0,1); s.prop(lambda c,t:PR.burst(c,*bpx(y,'wrR',(0,24,4))(t)[:2],t-o-.24,r=190,n=11,col='ffe27a'),'mid'); s.sfx(-.0,'sigh_cloth',-10); s.sfx(o+.08,'pop',3); s.sfx(o+.2,'coin_ding',-12)
