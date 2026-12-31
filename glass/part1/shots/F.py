import sys; sys.path.insert(0,'/root/cartoon/films/glass1b/shots')
from _pp import *
@shot('F01','f01-0.1')
def _(s):   # gulp
    W0=s.T; g=W0('f01:swallow')+.05; y=cu(s,'oak_cu','tum',x=1130,y=1610,ppm=880,blur=2.5,z0=1.14,z1=1.40,cy=.42,yaw=10,emo='scared',look='cam'); y.do(.3,emo='sad',dur=.3); y.do(g-.2,dur=.25,hpitch=-7,sh=5); y.do(g+.08,dur=.16,hpitch=9,sh=9,lid=1); y.do(g+.45,dur=.3,hpitch=2,sh=2); y.do(g+.7,dur=.25,lid=.15,emo='sad'); y.do(W0('f01:throat'),look=(-.4,-.6),dur=.3); y.do(W0('f01:throat')+.6,emo='dry',look='cam',dur=.3); s.sfx(g+.1,'gulp',5)
    def lump(c,t):
        u=(t-g)/.5
        if g+.1<t<g+.6: x,yy=y.point('neck',t); [c.drawPath(spline([(x+sg*110,yy-40),(x+sg*132,yy-6),(x+sg*110,yy+28)],False),stroke(INK,8)) for sg in(-1,1)]
    s.prop(lump,'mid')
@shot('F02','f02-0.15')
def _(s):   # force it open
    s.plate('oak_floor'); W0=s.T; f=W0('f02:force'); op=W0('f02:shaking')+.1; fl=W0('f02:flat')+.05; X,Y=.02,0
    decal(s,X,Y,lambda c,t:crackd(c,1,17,64,13,1.1))
    def hand(c,t):
        x,y,p=pk(s,X-.02,Y,.02); k=.42*smooth((t-op)/.7)+.58*smooth((t-fl+.35)/.45); tr=5.5*(1-k)*(1 if t<fl else max(0,1-(t-fl)*3)); x+=tr*math.sin(t*64); y+=tr*math.cos(t*57); sh=tuple(lerp(a,b,k) for a,b in zip(shapemix('claw','fist',.42),HAND['open' if t>99 else 'flat'])); bighand(c,s.getlight(t),x-10*(1-k),y+6*(1-k),p/100*2.0,30-6*k,sh,'R',wrist=6*(1-k))
        # the other hand presses it down
        u=smooth((t-f-.1)/.3); xx,yy,_p=pk(s,.13,-.42+.27*u,.05); a2=tr*.6*math.sin(t*60); bighand(c,s.getlight(t),xx+a2,yy+a2,p/100*2.0,-118,shapemix('claw','grip',.4),'L') if 0 else None
    s.prop(hand,'mid'); s.sfx(op,'crack1',-8); s.sfx(fl,'sigh_cloth',0); s.sfx(0,'heartbeat',1); s.sfx(1.0,'heartbeat',-2); ap(s,0,X,Y,.03,1.75); ap(s,.2,X,Y,.03,1.42,dur=2.4)
@shot('F03','f03-0.15')
def _(s):   # the whisper
    s.plate('oak_side'); vmshadow(s); W0=s.T; w=W0('f04'); si=W0('f04:see')
    y=kneel(s,.32,1.12,-38,'sad'); y.do(-5,dur=.01,seat=.36,lean=10,look=(-.4,.5),hpitch=-6,hyaw=16,R=(-6,-24,22,'grip',0),L=(-6,-24,22,'grip',0)); c=s.actor('chloe',(-.62,1.0,0),yaw=66,emo='smug',pose='hips',look='tum',order=3); y.do(w+.75,look='down',dur=.3,hpitch=8); y.do(si-.1,look=(-.3,.4),dur=.25,hpitch=0); y.wob(w,w+2,'sway',.8,1.1); c.do(w+1.3,emo='laugh',dur=.2); c.do(w+1.2,dur=.4,lean=-6); s.sfx(w+1.6,'crowd_laugh',-12)
    ap(s,0,-.05,1.1,.92,1.45); ap(s,.2,.18,1.1,.90,2.05,dur=3.0)
@shot('F05','f05-0.25')
def _(s):   # picks up her things
    s.plate('oak_low'); vmshadow(s); W0=s.T; a1=W0('f05:bruised')-.1; a2=W0('f05:apples')-.05; b1=W0('f05:water')+.05; P_=[(.52,-.18),(.68,.18),(-.42,-.12)]; G=[a1,a2,b1]
    c=s.actor('chloe',(-.9,.9,0),yaw=-66,emo='smug',order=0); c.walk(.1,2.4,(-3.6,.9,0)); s.sfx(.2,'footsteps_walk',-6)
    y=kneel(s,.05,.1,48,'sad'); y.do(-5,dur=.01,seat=.32,lean=16,look='down',hpitch=6,L=(-8,-26,20,'grip',0)); 
    y.do(a1-.4,dur=.3,lean=42); y.touch(a1-.36,'R',(P_[0][0],P_[0][1],.06),.33,'claw'); y.touch(a1+.06,'R',lambda t:y.bone('pel',t,(4,14,22)),.28); y.do(a1+.1,dur=.28,lean=18)
    y.do(a2-.32,dur=.26,lean=44); y.touch(a2-.3,'R',(P_[1][0],P_[1][1],.06),.28,'claw'); y.touch(a2+.06,'R',lambda t:y.bone('pel',t,(8,16,22)),.28); y.do(a2+.1,dur=.28,lean=16)
    y.do(b1-.35,dur=.35,yaw=-46,hyaw=26,lean=36); y.touch(b1-.3,'R',(P_[2][0],P_[2][1],.08),.28,'claw'); y.touch(b1+.10,'R',None,.3); y.do(b1+.1,dur=.3,R=(12,-22,24,'grip',0),lean=8,yaw=-14,hyaw=0,look='down'); y.do(b1+.55,emo='worried',dur=.2,hpitch=10)
    def lap(t,i): b=y.bone('pel',t,((-7,12,19),(8,12,20))[i]); return b[1],b[2]
    def it(c_,t):
        for i in(0,1):
            g=G[i]; X,Y=P_[i]; x,yy,p=pk(s,X,Y,.05); 
            if t>g: u=smooth((t-g-.06)/.28); lx,ly=lap(t,i); hx,hy=lerp(x,lx,u),lerp(yy,ly,u)-60*math.sin(math.pi*u); x,yy=hx,hy; p=lerp(p,s.ppm(.05,.1,0),u)
            c_.save(); c_.translate(x,yy); apple(c_,s=p/100*1.3,bruise=1,rot=20-50*i); c_.restore()
        if t<b1: x,yy,p=pk(s,*P_[2],.05); c_.save(); c_.translate(x,yy); c_.rotate(84); bottle(1,p/100*1.1)(c_); c_.restore()
    s.prop(it,'mid'); y.hold(b1,'R',lambda c_,a,h,an:(c_.translate(0,9),bottle(1,1.1,8)(c_)))
    decal(s,.1,.35,lambda c_,t:crackd(c_,1,11,60,11,1.3)); [s.sfx(g,'pop',-4) for g in G[:2]]; s.sfx(b1,'clink',-2)
    ap(s,0,.05,.1,.56,1.2); ap(s,.2,.08,.1,.64,1.46,dur=3.0)
@shot('F06','f06-0.1')
def _(s):   # the bell, the hallway empties
    s.plate('oak_wide'); vmshadow(s); W0=s.T; be=W0('f06:bell')-.1; fi=W0('f06:finally')
    y=s.actor('tum',(.52,.95,0),yaw=8,sit=.10,sitting=1,emo='sad',look='down',order=1); y.do(-5,dur=.01,seat=.10,fwd=26,fside=8,fpit=30,lean=2,hpitch=8,R=(-6,-24,24,'grip',0),L=(-6,-24,24,'grip',0),flift=8); 
    q=random.Random(21); K=0
    for i in range(15):
        rt=q.random()<.55; t0=q.uniform(-.9,.8) if i<7 else be+q.uniform(-.1,.95); d=q.uniform(1.5,2.0); yy=q.choice([-.7,-.35,.05,.3]); X0,X1=((-5.6,6.0) if rt else (6.4,-5.4)); a=s.actor(f'w{i}',(X0,yy,0),cast=crowd_look(i*13+5),yaw=0,emo=q.choice(['neutral','happy','smug','bored']),order=5+i); a.walk(t0,t0+d,(X1,yy,0),run=i>=7)
    s.sfx(be,'bell',3); s.sfx(be+.1,'crowd_murmur',-4); s.sfx(be+.2,'footsteps_run',-4); y.do(be,look=(.2,.35),hpitch=2,emo='worried',dur=.2); y.do(fi+.2,look=(-.8,.1),emo='neutral',dur=.3,hyaw=-24); y.do(fi+.8,look=(.8,.1),dur=.3,hyaw=24)
    def pp(c,t):
        for i,(X,Y,t0) in enumerate(((-1.2,.2,be+.5),(1.6,-.2,be+.9),(-2.4,-.3,be+.7))):
            u=t-t0
            if u>0: x,yy,p=pk(s,X+.5*min(u,1.2),Y,max(.02,1.1-.75*u)); c.save(); c.translate(x,yy); (paper(c,t,i,p/100*.9) if 1.1-.75*u>.02 else (c.scale(1,.35),R(c,-14,-10,28,20,2,'ffffff',2))); c.restore()
    s.prop(pp,'mid'); ap(s,0,.45,.9,.9,1.28); ap(s,be,.48,.9,.80,1.55,dur=2.6)
def palm(c,k=1.):
    """a hand pressed 2 cm deep into the tile (cm)"""
    def shape():
        P_=[]; P_.append(spline([(-9,-7),(0,-9.4),(8,-7.6),(9,0),(6.4,8),(-4,8.6),(-9.4,3)],True,.17))
        for a,x,y,l,w in((-8,7.4,-6.4,13,2.6),(2,8.6,-2.2,14.6,2.7),(13,8.2,2.2,13.4,2.6),(27,6.4,6.4,10.4,2.3),(-64,-1.8,-8,10.2,2.8)): r=math.radians(a); P_.append(limb([(x,y),(x+math.cos(r)*l*.55,y+math.sin(r)*l*.55),(x+math.cos(r)*l,y+math.sin(r)*l)],[w,w,w*.92]))
        o=P_[0]
        for q in P_[1:]: o=sk.Op(o,q,sk.PathOp.kUnion_PathOp)
        return o
    p=shape(); c.drawPath(p,stroke('ffffff',2.6,.85)); c.drawPath(p,stroke(INK,1.8)); c.drawPath(p,fill('5d5a86')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); q=sk.Path(p); q.offset(1.5,1.9); c.drawPath(q,fill('8f8fb4')); q=sk.Path(p); q.offset(2.6,3.2); c.drawPath(q,fill('a9accb'))
    r=random.Random(3)
    for i in range(9): x,y=r.uniform(-7,20),r.uniform(-7,8); c.drawPath(poly([(x,y),(x+r.uniform(-4,4),y+r.uniform(-4,4)),(x+r.uniform(-7,7),y+r.uniform(-6,6))],False),stroke(INK,.8,.6))
    c.restore()
@shot('F07','f06.end-0.05')
def _(s):   # what her palm left behind
    s.plate('oak_floor'); X,Y=-.03,0.; lf=.38
    decal(s,X,Y,lambda c,t:crackd(c,1,17,66,13,1.1)); decal(s,X,Y,lambda c,t:palm(c),rot=-20)
    def hand(c,t):
        u=smooth((t-lf)/.75); x,y,p=pk(s,X-.01,Y,.02); z=1+.55*u; c.drawOval(sk.Rect.MakeXYWH(x-150-u*260,y-60+u*120,300,150),fill(INK,.28*(1-u*.7),blur=18+30*u)); bighand(c,s.getlight(t),x-900*u,y-520*u,p/100*1.9*z,20-26*u,shapemix('flat','relax',.6*u),'R')
    s.prop(hand,'mid'); s.sfx(lf,'crack2',2); s.sfx(lf+.15,'sigh_cloth',0); s.sfx(lf+.55,'dong_low',5); s.prop(lambda c,t:dust(c,*pk(s,X,Y)[:2],t-lf,130,9,'f4f1fb'),'front'); s.prop(lambda c,t:chips(c,*pk(s,X,Y)[:2],t-lf,1.4,12,('efe6d6','a9cfc6','ffffff'),6),'front')
    ap(s,0,.02,0,.02,1.5); ap(s,lf,.05,0,0,1.95,dur=1.8); s.fade(s.dur-.35,s.dur,0,1)
