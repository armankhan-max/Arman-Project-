import sys; sys.path.insert(0,'/root/cartoon/films/glass/shots')
from _pp import *
import random as _r
def gust(s,t0,n=34,seed=1,dur=2.6,layer='front'):
    q=random.Random(seed); G=[(q.uniform(0,1.2),q.uniform(.1,.95),q.uniform(1300,2300),q.uniform(0,6),q.uniform(1.4,3.6),q.choice(['f0952c','e2573a','f4bd3a','d98a22'])) for _ in range(n)]
    def f(c,t):
        for d,y,v,ph,sz,col in G:
            u=t-t0-d
            if 0<u<dur: x=-120+v*u; yy=y*PH+60*math.sin(u*5+ph)+40*u*u; c.save(); c.translate(x,yy); c.rotate(u*340+ph*60); c.scale(1,.4+.6*abs(math.cos(u*6+ph))); leafp(c,sz,col); c.restore()
    s.prop(f,layer)
    def lines(c,t):
        for i in range(7):
            u=(t-t0-i*.22)/.55
            if 0<u<1: y=PH*(.18+.1*i); x=-300+u*(PW+500); p=spline([(x-340*math.sin(u*math.pi),y),(x-120,y-14),(x,y+6)],False); c.drawPath(p,stroke('ffffff',5,.75*math.sin(u*math.pi)))
    s.prop(lines,'front')
@shot('A01',0.)
def _(s):   # autumn yard: a breeze, and the whole school panics
    s.plate('front_wide'); W0=s.T; b=W0('a01:breeze')-.35; wr=W0('a01:wrists'); sn=W0('a01:half')
    y=s.actor('tum',(-1.7,.7,0),yaw=70,emo='neutral',look=(.4,0)); y.walk(0,2.0,(0,.7,0),turn=8); y.hold(-1,'L',binderp(.9)); y.do(-1,dur=.01,L=(-10,-20,18,'grip',0))
    C=[]
    for i,(X,Y,sd,yw) in enumerate(((-3.0,2.0,21,60),(-1.9,2.7,34,40),(1.75,2.2,45,-45),(2.9,1.8,52,-60),(3.9,2.6,63,-60))): C.append(s.actor(f'c{i}',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo='neutral',look='tum',pose=['rest','pockets','crossed','rest','hips'][i]))
    s.sfx(b,'wind_soft',6); s.sfx(b+.1,'whoosh_soft',2); gust(s,b,36)
    y.do(b+.1,dur=.3,wind=2.6,lean=2,emo='dry'); y.do(b+2.0,dur=.6,wind=.3,lean=0)
    for i,a in enumerate(C): a.do(b+.12+.05*i,emo='shock',pose=['hidemouth','up','chest2','wide','up'][i],dur=.18); a.do(b+.2,dur=.25,wind=2.2); a.do(b+2,dur=.5,wind=0); a.do(b+.2,dur=.4,lean=5)
    # two of them dive in to protect her
    C[0].walk(b+.35,b+1.3,(-.95,1.0,0),run=True,turn=62); C[0].do(b+1.3,pose='wide',emo='scared',dur=.2); C[3].walk(b+.45,b+1.45,(1.0,1.05,0),run=True,turn=-62); C[3].do(b+1.45,R=(4,-4,34,'open',0),L=(4,-8,34,'open',0),emo='scared',dur=.2)
    y.do(wr-.55,dur=.3,R=(4,-10,28,'flat',-20),look=(-.35,-.4),emo='curious')
    def leaf(c,t): # one leaf lands on her wrist and is the one that breaks
        k=sn+.02; hx,hy=y.point('handR',max(t,.1)); u=clamp((t-(wr-.7))/.7)
        if t<wr-.7: return
        if t<k: xx=lerp(hx-520,hx-14,u)+60*math.sin(u*9)*(1-u); yy=lerp(hy-560,hy-12,u**1.3); c.translate(xx,yy); c.rotate(lerp(200,20,u)); leafp(c,3.3,'e2573a')
        else:
            v=t-k
            for sg in(-1,1): c.save(); c.translate(hx-14+sg*(20+60*v),hy-12-120*v+620*v*v); c.rotate(20+sg*240*v); leafp(c,3.3,'e2573a',sg); c.restore()
            PR.burst(c,hx-14,hy-12,v,r=70,n=8)
    s.prop(leaf,'mid'); s.sfx(sn+.02,'pop',3); s.sfx(sn+.02,'crack1',2)
    for a in C: a.do(sn+.12,emo='wow',dur=.12)
    y.do(sn+.25,look='cam',emo='dry',dur=.2); s.sfx(sn+.2,'crowd_gasp',-2)
    ap(s,0,-.4,.7,.95,1.10); ap(s,.6,.02,.7,1.05,1.6,dur=3.2); ap(s,wr-.75,.0,.7,1.10,2.35,dur=.8); ap(s,sn+.35,.0,.7,1.14,2.0,dur=.5)
@shot('A02','a02-0.22')
def _(s):   # the tile under her shoe
    s.plate('oak_low'); vmshadow(s); W0=s.T; k=W0('a02:crack')-.25; r=W0('a02:right')
    y=s.actor('tum',(-.12,-1.15,0),yaw=50,emo='nervous',look='down'); q=.18
    def cr(c,t): crackd(c,clamp((t-.1)/.4)*.42+.58*smooth((t-k)/1.5),3,30,9,.95)
    decal(s,.06,-1.20,cr); decal(s,.13,-1.12,lambda c,t:crackd(c,smooth((t-r-.35)/.9),7,34,8,1.0))
    for i,tt in enumerate((.1,k,k+.5,k+.95,r+.35,r+.8)): s.sfx(tt,'crack%d'%(1+i%3),-3+i)
    y.do(k+.5,dur=.25,fRu=5,fRf=3,fRp=8); y.do(k+.95,dur=.2,ease='grav',fRu=0,fRf=9,fRp=0) # slides the other foot over it
    y.do(r+.55,dur=.18,fRu=7,fRp=14); y.do(r+1.1,dur=.3,fRu=0,fRp=0); y.tremble(k,r+1.6,.25)
    def ch(c,t):
        for tt,sd in((k+.95,2),(r+.35,5)): x,yy,p=pk(s,.03,-1.12); chips(c,x,yy,t-tt,.9,8,('efe6d6','a9cfc6','ffffff'),sd)
    s.prop(ch,'mid'); s.shake(k+1.13,8,.3); s.shake(r+.35,6,.3)
    lo=W0('a02:look')
    def ring(c,t): # draws a ring round the crack: look here
        u=(t-lo)/.35; o=1-smooth((t-lo-1.5)/.3)
        if u<=0 or o<=0: return
        x,yy,p=pk(s,.13,-1.20,.0); c.translate(x,yy); q=sk.Path(); q.addArc(sk.Rect.MakeXYWH(-.17*p,-.062*p,.34*p,.124*p),-200,359*smooth(u)); w=1+.05*math.sin(t*14); c.scale(w,w); c.drawPath(q,stroke(INK,10,o)); c.drawPath(q,stroke('ffd23f',5.5,o))
    s.prop(ring,'front'); s.sfx(lo,'pop',2); ap(s,0,-.02,-1.12,.22,1.35); ap(s,lo-.05,.04,-1.15,.10,2.15,dur=.45); ap(s,k+.3,.06,-1.15,.09,2.5,dur=2.2)
@shot('A03','a03-0.12')
def _(s):   # one finger against a vending machine
    s.plate('oak_midc'); vmshadow(s); W0=s.T; p=W0('a03:strongest'); e=W0('a03:entire')
    b=s.actor('boy',(1.42,.62,0),cast=crowd_look(45),yaw=150,emo='angry',look=(0,0)); b.do(-1,dur=.01,R=(2,-4,34,'flat',0),L=(2,-4,34,'flat',0)); b.wob(0,p-.55,'lean',5,2.6); b.wob(0,p-.55,'bob',1.5,2.6)
    old=[0]; s.vmfn=lambda t:(3*math.sin(t*16)*(t<p-.55),0,0)
    y=s.actor('tum',(-1.7,.75,0),yaw=80,emo='neutral',look=(.6,0)); y.walk(.05,p-.75,(.42,.85,0),turn=74); b.do(p-.6,yaw=-120,dur=.3,emo='curious',pose='rest',look='tum')
    y.touch(p-.7,'R',(.90,1.2,1.1),.4,'point'); y.do(p-.1,emo='bored',dur=.2); y.do(p+.04,dur=.10,ease='grav',lean=5,twist=-8); y.do(p+.5,lean=0,twist=0,dur=.3); y.touch(p+1.0,'R',None,.35); y.do(p+1.0,pose='clasp',dur=.3)
    def vm(t): # hop: up, tilt, land, ring
        u=t-(p+.15); base=(3*math.sin(t*16)*(t<p-.55),0,0)
        if u<0: return base
        if u<.62: x=u/.62; return (46*x,-250*4*x*(1-x)*.55,9*math.sin(x*math.pi))
        k=math.exp(-(u-.62)*4.2); return (46,-26*abs(math.sin((u-.62)*15))*k,2.6*math.sin((u-.62)*17)*k)
    s.vmfn=vm; L_=p+.77; s.sfx(p+.12,'whoosh_fast',0); s.sfx(L_,'thump',7); s.sfx(L_+.05,'clang',-6); s.shake(L_,26,.55); s.sfx(L_+.15,'vending_drop',4)
    b.do(p+.3,emo='shock',pose='up',dur=.15); b.do(p+.4,dur=.35,at=(2.25,.35,0),lean=-6); b.do(L_+.1,lean=0,dur=.3)
    q=random.Random(6); SN=[(q.uniform(-.05,.5),q.uniform(1.1,2.1),q.uniform(-1.7,1.5),q.uniform(1.6,3.6),q.uniform(-500,500),q.choice(['e2574c','f2b33d','3fa9a0','4f86d8','9a6fd0','ee8fb0','7fb04a']),q.uniform(-.15,.55)) for _ in range(30)]
    def fall(c,t):
        for d,x0,vx,vz,rv,col,yy in sorted(SN,key=lambda g:-g[6]):
            u=t-L_-.1-d
            if u<0: continue
            T=(vz+math.sqrt(vz*vz+2*9.8*.75))/9.8; z=.8+vz*u-4.9*u*u; X=1.5+vx*min(u,T)*.62
            if u>T: w=u-T; T2=.26; z=max(0,1.3*w-4.9*w*w) if w<T2 else 0; X=1.5+vx*(T+min(w,.4)*.45)*.62
            x,y_,pp=pk(s,X,yy,max(z,0)+.05); c.save(); c.translate(x,y_); c.rotate(rv*min(u,T+.2)); snack(c,col,pp/100*1.25); c.restore()
    s.prop(fall,'mid'); s.sfx(L_+.45,'bills_pour',-4); [s.sfx(L_+.55+.13*i,'pop',-8) for i in range(6)]
    b.do(L_+.55,emo='wow',look='tum',yaw=-75,dur=.25,pose='shrug'); y.do(e+.2,emo='smug',look='cam',yaw=30,dur=.25); y.do(e+.75,look=(.3,.5),emo='neutral',dur=.2)
    ap(s,0,.35,.8,1.0,1.12); ap(s,p-.6,.75,.8,1.0,1.28,dur=.9); ap(s,L_,.8,.8,.98,1.12,dur=.5,ease='out')
@shot('A04','a04-0.18')
def _(s):   # a school bus, one hand, one apple
    s.plate('front_mid'); W0=s.T; g=W0('a04:strongest')-.05; m=W0('a04:city')
    pv=(3.65,-2.2,0); f_=lambda t:5.0*(back(clamp((t-g)/.42))-smooth((t-m-.28)/.22)); layer(s,'bus',lambda t:(0,4*math.sin(t*40) if t<g else 0,f_(t),*pv),'back')
    def shd(c,t): c.drawRect(sk.Rect.MakeXYWH(-10,-95,760,215),fill(INK,.34*(1-.35*f_(t)/5.0),blur=10))
    decal(s,-2.4,-2.2,shd)
    y=s.actor('tum',(-3.02,-2.55,0),yaw=62,emo='bored',look=(.5,-.3)); hold=lambda t:('px',*[v for v in s_rot(s,(-2.52,-3.0,.62),pv,f_(t))],20)
    y.touch(0,'L',hold,.01,'flat',-60); y.do(g-.1,dur=.12,crouch=.12); y.do(g,dur=.35,crouch=0,emo='dry')
    y.do(g+.35,dur=.34,crouch=.55,lean=26,look=(.6,-.9)); y.touch(g+.35,'R',(-2.45,-2.75,.10),.3,'claw'); y.touch(g+.95,'R',None,.3); y.do(g+.95,dur=.32,crouch=0,lean=0,R=(20,-8,20,'grip',0),look='cam',emo='warm',yaw=34)
    ga=g+.72
    def ap_(c,t):
        if t<ga: x,yy,p=pk(s,-2.42,-2.75,.05); c.translate(x,yy); apple(c,s=p/100*1.35,rot=20)
    s.prop(ap_,'mid'); y.hold(ga,'R',lambda c,a,h,an:apple(c,s=1.25)); y.do(m+.2,emo='grin',dur=.15)
    s.sfx(g,'seat_creak',4); s.sfx(g+.05,'whoosh_soft',0); s.sfx(m+.5,'thump',8); s.shake(m+.5,20,.5)
    s.prop(lambda c,t:[dust(c,*pk(s,-1.65,-3.2)[:2],t-m-.5,120,10,'d8dcea',i) for i in(1,2)],'front')
    ap(s,0,-1.9,-2.3,1.05,1.12); ap(s,g,-2.0,-2.3,1.0,1.3,dur=1.6)
def s_rot(s,X,pv,ang):
    x,y=s.project(*X); a,b=s.project(*pv); r=math.radians(ang); dx,dy=x-a,y-b; return a+dx*math.cos(r)-dy*math.sin(r),b+dx*math.sin(r)+dy*math.cos(r)
@shot('A05','a05-0.18')
def _(s):   # tiptoe: hiding it, every step still cracks a tile
    s.plate('oak_wide'); vmshadow(s); W0=s.T; un=W0('a05:until')
    y=s.actor('tum',(-3.0,.35,0),yaw=72,emo='nervous',look=(.7,-.2)); y.walk(0,un+.35,(-.75,.35,0),stride=.40,swing=.2); y.hold(-1,'R',yogurt(1.15)); y.hold(-1,'L',binderp(.95)); y.do(-1,dur=.01,R=(2,-14,28,'grip',0),L=(-8,-20,20,'grip',0)); y.wob(0,un,'crouch',.05,2.6)
    N=6
    for i in range(N):
        X=-2.75+i*.4; tt=.12+i*(un/N); decal(s,X,.35-.06*(i%2),lambda c,t,tt=tt,i=i:crackd(c,smooth((t-tt)/.3),20+i,15+2*i,7,1.1)); s.sfx(tt,'crack%d'%(1+i%3),-6)
        y.do(tt,emo='scared' if i%2 else 'nervous',dur=.1)
    y.do(un-.5,look='cam',emo='grin',dur=.2)
    ch=s.actor('chloe',(-.05,1.0,0),yaw=-50,emo='bored',pose='crossed',look='tum',lean=-5); ch.do(un-.35,emo='smug',dur=.2); ch.do(un+.05,look=(-.5,-.5),dur=.2)
    s.actor('sienna',(-2.2,1.25,0),yaw=30,emo='bored',pose='phone',look='down').hold(-1,'R',phonep(1.0))
    for i,(x0,x1,sd,yy) in enumerate(((4.6,-5.6,34,1.12),(-5.4,4.6,52,1.3),(6.8,-3.6,63,1.2))): a=s.actor(f'w{i}',(x0,yy,0),cast=crowd_look(sd),yaw=0,emo='neutral'); a.walk(0,3.6+.4*i,(x1,yy,0))
    ap(s,0,-2.1,.35,.95,1.35); ap(s,.2,-.7,.35,.95,1.5,dur=un+.3)
@shot('A06','a05:hooked-0.25')
def _(s):   # the boot
    s.plate('oak_low'); vmshadow(s); W0=s.T; k=W0('a05:behind')-.1
    ch=s.actor('chloe',(-.62,-.62,0),yaw=70,emo='smug',order=1); y=s.actor('tum',(-.35,-1.0,0),yaw=78,emo='neutral',order=5); y.walk(0,k+.1,(.02,-1.0,0),stride=.5)
    ch.do(.1,dur=.35,fLf=20,fLu=2,fLp=20); ch.do(k-.12,dur=.18,fLf=40,fLu=4,fLp=38,lean=-6)
    y.do(k+.12,dur=.3,fRf=-26,fRu=9,fRp=-40,fLf=-6,fLp=-20); y.do(k+.1,dur=.7,ease='grav',lean=16); y.do(k+.15,dur=.9,ease='grav',rot=18)
    s.sfx(.15,'shoe_squeak',-4); s.sfx(k,'thump',2); s.sfx(k+.1,'whoosh_soft',2); s.prop(lambda c,t:PR.burst(c,*pk(s,-.1,-1.0,.12)[:2],t-k,r=120,n=9),'front'); s.shake(k,10,.3)
    ap(s,0,-.25,-1.0,.22,1.5); ap(s,k,-.1,-1.0,.20,1.9,dur=.5)
@shot('A07','a05:right-0.05')
def _(s):   # slow motion fall
    s.plate('oak_mid'); vmshadow(s); D=s.dur
    ch=s.actor('chloe',(-1.35,.75,0),yaw=66,emo='smug',pose='hips',look='tum'); ch.do(-1,dur=.01,fLf=26,fLu=2,fLp=20); ch.do(.6,dur=.5,fLf=0,fLu=0,fLp=0); ch.do(.8,emo='laugh',dur=.3)
    y=s.actor('tum',(-.7,.4,0),yaw=70,emo='shock',look=(.6,-.5)); y.do(-1,dur=.01,rot=14,R=(10,14,30,'open',0),L=(16,20,26,'open',0),fRf=-24,fRu=10,fRp=-35,wind=-2.5)
    y.do(0,dur=D,ease='grav',rot=74); y.do(0,dur=D,ease='lin',at=(-.38,.4,.0)); y.do(0,dur=D*.45,ease='out',lift=.16); y.do(D*.45,dur=D*.55,ease='grav',lift=.02); y.do(D*.3,dur=D*.6,R=(2,16,42,'open',0),L=(6,12,42,'open',0),emo='scared')
    y.wob(0,D,'fLf',9,1.4); 
    def things2(c,t):
        u=clamp(t/D)
        for x0,z0,vx,vz,rv,fn,sz in((-.15,1.1,.95,1.45,120,yogurt(1),1.5),(.05,.75,1.0,.35,-190,binderp(1),1.05),(-.45,1.5,1.3,1.55,300,lambda c,*a:apple(c),1.3),(-.75,1.5,.1,1.7,-260,lambda c,*a:apple(c),1.3),(.0,.95,1.5,1.0,210,bottle(0),1.05)):
            z=z0+vz*u-1.25*u*u; x,yy,p=pk(s,x0+vx*u,.3,max(.05,z)); c.save(); c.translate(x,yy); c.rotate(rv*u); c.scale(p/100*sz,p/100*sz); fn(c); c.restore()
    s.prop(things2,'mid'); s.sfx(0,'whoosh_soft',4); s.sfx(D-.7,'heartbeat',-4)
    s.hand=1.6; ap(s,0,-.35,.4,.95,1.25); ap(s,0,-.05,.4,.72,1.62,dur=D,ease='lin')
