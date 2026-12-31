import sys; sys.path.insert(0,'/root/cartoon/films/glass1b/shots')
from _pp import *
def gust(s,t0,n=34,seed=1,dur=2.6,layer='front',v=1.):
    q=random.Random(seed); G=[(q.uniform(0,1.2),q.uniform(.05,.95),q.uniform(1500,2700)*v,q.uniform(0,6),q.uniform(1.4,3.8),q.choice(['f0952c','e2573a','f4bd3a','d98a22'])) for _ in range(n)]
    def f(c,t):
        for d,y,v_,ph,sz,col in G:
            u=t-t0-d
            if 0<u<dur: x=-120+v_*u; yy=y*PH+70*math.sin(u*5+ph)+40*u*u; c.save(); c.translate(x,yy); c.rotate(u*340+ph*60); c.scale(1,.4+.6*abs(math.cos(u*6+ph))); leafp(c,sz,col); c.restore()
    s.prop(f,layer)
    def lines(c,t):
        for i in range(9):
            u=(t-t0-i*.17)/.5
            if 0<u<1: y=PH*(.12+.09*i); x=-300+u*(PW+500); p=spline([(x-420*math.sin(u*math.pi),y),(x-140,y-18),(x,y+8)],False); c.drawPath(p,stroke('ffffff',7,.8*math.sin(u*math.pi)))
    s.prop(lines,'front')
@shot('A01',0.)
def _(s):   # everybody treats her like glass: pillows on every side
    s.plate('front_wide'); D=s.dur; X=lambda t:lerp(-1.75,.35,t/D); sp=2.1/D
    y=s.actor('tum',(-1.75,.6,0),yaw=78,emo='bored',look=(.5,0),order=5); y.walk(-.3,D+.4,(.35+.4*sp,.6,0)); y.do(-1,dur=.01,at=(-1.75-.3*sp,.6,0)); y.hold(-1,'L',binderp(.9)); y.do(-1,dur=.01,L=(-6,-16,22,'grip',0)); y.do(1.0,dur=.2,look='cam',emo='dry',hyaw=-24); y.do(1.9,dur=.25,look=(.5,.1),hyaw=0,emo='bored')
    a=s.actor('p1',(-2.75-.3*sp,.75,0),cast=crowd_look(34),yaw=74,emo='nervous',look='tum',order=4); a.walk(-.3,D+.4,(-.65+.4*sp,.75,0)); a.do(-1,dur=.01,R=(6,4,34,'flat',0),L=(6,6,30,'flat',0),lean=10); a.hold(-1,'R',pillow(1.25)); a.wob(0,D,'lean',5,1.7)
    b=s.actor('p2',(-.75-.3*sp,.75,0),cast=crowd_look(52),yaw=-74,emo='worried',look='tum',order=4); b.do(-.3,dur=D+.7,ease='lin',at=(1.35+.4*sp,.75,0)); b.do(-1,dur=.01,R=(6,4,34,'flat',0),L=(6,6,30,'flat',0),lean=8); b.hold(-1,'L',pillow(1.25,'ffd9a0')); b.wob(-.3,D+.5,'fRf',15,2.2); b.wob(-.3,D+.5,'fLf',15,2.2,3.14); b.wob(-.3,D+.5,'bob',1.4,4.4)
    for i,(x,yy,sd,yw,pz) in enumerate(((-3.6,2.2,21,50,'hidemouth'),(-.95,2.7,45,10,'chest2'),(1.75,2.4,63,-30,'hidemouth'),(2.8,2.1,14,-55,'up'))): g=s.actor(f'c{i}',(x,yy,0),cast=crowd_look(sd),yaw=yw,emo=['worried','shock','nervous','scared'][i],look='tum',pose=pz,order=0); g.do(.3+.3*i,dur=.4,yaw=yw+(-20 if x<0 else -25),lean=6)
    s.sfx(0,'footsteps_walk',-6); s.sfx(.2,'crowd_murmur',-12); gust(s,.2,7,4,3.,'back',.6)
    cm(s,0,-1.15,.7,1.02,1.75); cm(s,.02,.25,.7,1.08,2.05,dur=D,ease='lin')
@shot('A01b','a01:stiff-0.1')
def _(s):   # the breeze: everyone else is blown over
    s.plate('front_wide'); W0=s.T; b=W0('a01:autumn'); D=s.dur
    y=s.actor('tum',(.0,.7,0),yaw=10,emo='bored',look=(.0,0),order=5); y.hold(-1,'L',binderp(.9)); y.do(-1,dur=.01,L=(-6,-16,22,'grip',0))
    y.do(b,dur=.2,wind=3.2); y.do(b+.25,look='cam',emo='dry',dur=.2); y.do(b+.9,dur=.3,look=(-.6,-.2),hroll=5)
    s.sfx(0,'wind_soft',8); s.sfx(b,'whoosh_soft',5); s.sfx(b+.1,'whoosh_fast',-1); gust(s,b-.25,60,1,2.4)
    a=s.actor('p1',(-1.0,.75,0),cast=crowd_look(34),yaw=70,emo='nervous',look='tum'); p=s.actor('p2',(1.05,.75,0),cast=crowd_look(52),yaw=-70,emo='worried',look='tum'); [g.do(-1,dur=.01,R=(6,4,34,'flat',0),L=(6,6,30,'flat',0),lean=8) for g in(a,p)]; a.hold(-1,'R',pillow(1.25)); p.hold(-1,'L',pillow(1.25,'ffd9a0'))
    # both helpers and one big kid are swept off their feet
    p.do(b,emo='shock',wind=-3,dur=.1); p.do(b,dur=.25,R=(16,30,6,'open',0),L=(18,28,8,'open',0),fRf=-20,fLf=16); p.hold(b+.12,'L',None); tumble(p,b+.10,b+1.3,lambda u:(1.05+.27+3.6*u,.75,.70+1.7*u*(1-u)*1.5),20,380,n=26); s.prop(lambda c,t:None,'mid')
    fallp(s,lambda c,t:pillow(1.25,'ffd9a0')(c),(1.0,.6,.95),(3.6,-.2,2.2),b+.12,3.2,260)
    a.do(b,emo='shock',dur=.1); a.do(b,dur=.2,wind=3,lean=-10,R=(14,26,14,'open',0),L=(14,24,14,'open',0)); a.hold(b+.05,'R',None); fallp(s,lambda c,t:pillow(1.25)(c),(-.8,.5,1.0),(2.9,-.3,2.6),b+.05,3.4,-240); a.do(b+.2,dur=.7,ease='in',at=(-.55,.95,0)); a.wob(b+.2,D,'fRf',16,4); a.wob(b+.2,D,'fLf',16,4,3.1); a.do(b+.3,lean=22,dur=.3)
    k=s.actor('big',(-3.5,1.35,0),cast=crowd_look(63),yaw=70,emo='shock',R=(20,24,6,'open',0),L=(18,26,6,'open',0)) if False else s.actor('big',(-3.6,1.5,0),cast=crowd_look(63),yaw=70,emo='shock'); k.do(-1,dur=.01,R=(20,24,6,'open',0),L=(18,26,6,'open',0),fRf=-22,fLf=20); tumble(k,b+.25,b+1.75,lambda u:(-3.4+7.2*u,1.5,.72+1.1*abs(math.sin(u*math.pi*2))*(1-.5*u)),0,720,n=34)
    for i,(x,yy,sd,yw,pz) in enumerate(((-2.6,2.4,21,50,'chest2'),(1.9,2.5,45,-30,'up'),(2.9,2.2,14,-55,'wide'))): g=s.actor(f'c{i}',(x,yy,0),cast=crowd_look(sd),yaw=yw,emo='worried',look='tum',order=0); g.do(b+.05*i,emo='shock',pose=pz,dur=.15); g.do(b+.05,dur=.25,wind=2.6,lean=9*(1 if x<0 else -1)); g.wob(b,D,'sway',2.5,3)
    s.shake(b,10,1.2); s.sfx(b+.3,'crowd_gasp',0); s.sfx(b+1.1,'thump',-4)
    cm(s,0,.0,.7,1.0,1.75); cm(s,b,.05,.7,1.02,1.28,dur=.35,ease='out'); cm(s,b+.5,.02,.7,1.05,1.5,dur=1.2)
@shot('A01c','a01:snap-0.16')
def _(s):   # one leaf lands on her wrist and it is the leaf that breaks
    s.plate('front_mid',blur=9); W0=s.T; la=W0('a01:wrists')-.02; sn=W0('a01:half')+.02; HX,HY=1110,810; sway=lambda t:10*math.sin(t*2)
    def hnd(c,t):
        dip=16*math.exp(-6*(t-la))*math.sin(26*(t-la)) if t>la else 0; tw=-7*smooth((t-sn)/.12)*(1-smooth((t-sn-.35)/.3)); c.save(); c.translate(0,dip+sway(t)); bighand(c,s.getlight(t),HX,HY,14.5,-14,shapemix('flat','relax',.5+.25*math.sin(t*3)) if t<sn+.3 else shapemix('relax','point',smooth((t-sn-.3)/.2)),'R',wrist=tw); c.restore()
    s.prop(hnd,'mid')
    def leaf(c,t):
        wx,wy=HX-300,HY-85+sway(t); u=clamp(t/la)
        if t<sn: xx=lerp(wx-560,wx,u)+110*math.sin(u*8)*(1-u); yy=lerp(-120,wy,u**1.15); c.translate(xx,yy+(5*math.sin(t*40) if t>sn-.16 else 0)); c.rotate(lerp(230,18,u)); c.scale(1,.55+.45*abs(math.cos(u*9)) if u<1 else .8); leafp(c,21,'e2573a')
        else:
            v=t-sn
            for sg in(-1,1): c.save(); c.translate(wx+sg*(30+330*v),wy-520*v+1900*v*v); c.rotate(18+sg*420*v); leafp(c,21,'e2573a',sg); c.restore()
            PR.burst(c,wx,wy,v,r=300,n=14,col='ffffff'); chips(c,wx,wy,v,2.0,16,('e2573a','f0952c','f4bd3a'),5)
    s.prop(leaf,'mid'); gust(s,-.8,14,7,2.6,'front',1.1); s.sfx(sn,'crack1',7); s.sfx(sn,'pop',4); s.sfx(sn+.12,'crowd_gasp',0); s.shake(sn,14,.3)
    s.cam(0,.50,.46,1.08); s.cam(0,.52,.52,1.24,dur=sn,ease='lin'); s.cam(sn,.50,.50,1.14,dur=.2,ease='out')
@shot('A02','a02-0.22')
def _(s):   # frozen in mid-step
    s.plate('oak_mid'); vmshadow(s); W0=s.T; k=.20; D=s.dur
    y=s.actor('tum',(-1.35,.35,0),yaw=78,emo='neutral',look=(.4,0),order=4); y.walk(-.7,k,(-.12,.35,0),run=False); y.do(-1,dur=.01,L=(-6,-16,22,'grip',0)); y.hold(-1,'L',binderp(.9)); y.hold(-1,'R',yogurt(1.15)); y.do(-1,dur=.01,R=(2,-14,28,'grip',0))
    y.do(k,dur=.08,ease='out',emo='shock',lean=-7,crouch=.10,lift=.0); y.do(k+.02,dur=.12,wind=2.4); y.do(k+.12,dur=.4,wind=0,lean=0,crouch=.04); y.do(k+.28,dur=.2,look='down',hyaw=-22,emo='scared',hpitch=14); y.do(k,dur=.12,fLu=11,fLf=-6,fLp=-20); y.tremble(k+.2,D,.7)
    decal(s,-.02,.32,lambda c,t:crackd(c,.55*smooth((t-k)/.10)+.45*smooth((t-k-.35)/.7),3,46,9,1.5)); s.sfx(k,'crack2',8); s.sfx(k,'record_scratch',-3); s.shake(k,18,.35); s.prop(lambda c,t:(chips(c,*pk(s,-.02,.3)[:2],t-k,1.2,14,('efe6d6','a9cfc6','ffffff'),2),dust(c,*pk(s,-.02,.3)[:2],t-k,90,8,'f4f1fb')),'mid')
    cm(s,0,-.35,.4,.72,1.30); cm(s,k,-.05,.4,.66,1.5,dur=.14,ease='out'); cm(s,k+.42,-.02,.3,.06,3.6,dur=D-k-.42,ease='in')
@shot('A02b','a02:tiny-0.02')
def _(s):   # looking down at the tile
    s.plate('oak_floor'); W0=s.T; c1=W0('a02:crack'); sp=W0('a02:spreading'); ac=W0('a02:across'); ti=W0('a02:tile'); un=W0('a02:right'); sn=W0('a02:sneaker'); D=s.dur; X,Y=.04,-.05
    G=lambda t:.10+.16*smooth((t-c1)/.2)+.22*smooth((t-sp)/.25)+.24*smooth((t-ac)/.25)+.28*smooth((t-ti)/.3)
    decal(s,X,Y,lambda c,t:crackd(c,G(t),3,74,8,.62)); decal(s,X+.02,Y-.03,lambda c,t:crackd(c,smooth((t-un)/.25),19,60,6,.55)); decal(s,X+.02,Y-.02,lambda c,t:crackd(c,smooth((t-sn-.05)/.16),31,96,7,.95))
    y=s.actor('tum',(X-.075,Y+.03,0),yaw=8,emo='nervous',look='down',order=5,shadow=0); y.do(-1,dur=.01,fLf=0,fRf=0,fLp=14,fRp=14); decal(s,X-.075,Y+.03,lambda c,t:c.drawOval(sk.Rect.MakeXYWH(-17,-12,34,34),fill(INK,.30,blur=3))); y.do(un-.1,dur=.16,fLu=9,fLp=2); y.do(un+.08,dur=.18,fLf=-13,fLu=9); y.do(un+.26,dur=.10,ease='grav',fLu=0,fLp=14); y.do(sn-.12,dur=.10,fRu=8); y.do(sn-.01,dur=.07,ease='grav',fRu=0); y.wob(ti,un-.1,'fRf',2.2,5); y.tremble(sp,D,.4)
    q=random.Random(12); SH=[(i*.7+q.uniform(-.2,.2),q.uniform(16,40),q.uniform(5,9),q.uniform(0,.12)) for i in range(9)]
    def shards(c,t):
        for a,r,l,d in SH:
            t_=sn+.05+d; k=back(clamp((t-t_)/.2))
            if t<=t_: continue
            b=(X+math.cos(a)*r*.01,Y+math.sin(a)*r*.01); n=(-math.sin(a)*l*.006,math.cos(a)*l*.006); p0=s.project(b[0]+n[0],b[1]+n[1],0); p1=s.project(b[0]-n[0],b[1]-n[1],0); tip=s.project(b[0]+math.cos(a)*l*.004,b[1]+math.sin(a)*l*.004,.085*k*l/7); pp=poly([p0,tip,p1]); c.drawPath(pp,stroke(INK,7)); c.drawPath(pp,fill('f2ead8' if int(a*7)%2 else 'a9d6cb')); c.drawPath(poly([p1,tip],False),stroke('ffffff',3,.8))
    s.prop(shards,'back'); s.prop(lambda c,t:[(chips(c,*pk(s,X,Y)[:2],t-tt,v,n,('efe6d6','a9cfc6','ffffff'),sd),dust(c,*pk(s,X,Y)[:2],t-tt,90*v,8,'f4f1fb',sd)) for tt,v,n,sd in((un+.34,1.2,9,2),(sn+.06,2.2,22,5))],'front')
    for i,(tt,g) in enumerate(((c1,1),(sp,3),(sp+.18,1),(ac,4),(ac+.22,2),(ti,5),(ti+.2,2),(un+.34,6),(sn+.06,10))): s.sfx(tt,'crack%d'%(1+i%3),g)
    s.sfx(sn+.06,'thump',3); s.shake(un+.34,9,.3); s.shake(sn+.06,24,.45)
    cm(s,0,X-.02,Y-.04,.03,2.5); cm(s,.02,X,Y-.07,.0,1.8,dur=un-.05); cm(s,sn+.05,X,Y-.05,.0,1.35,dur=.16,ease='out')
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
HK=(-1.62,.55)      # where her ankle gets caught, world
def armful(s,y): y.hold(-1,'R',yogurt(1.2)); y.do(-1,dur=.01,R=(2,-12,30,'grip',0),L=(-8,-18,22,'grip',0)); y.hold(-1,'L',binderp(1.))
@shot('A05','a05-0.18')
def _(s):   # tiptoe with her arms full: every step still cracks a tile
    s.plate('oak_wide'); vmshadow(s); W0=s.T; D=s.dur; hi=W0('a05:hiding')
    y=s.actor('tum',(-3.1,.45,0),yaw=74,emo='nervous',look=(.7,-.2),order=5); X1=-1.45; y.walk(0,D+.25,(X1,.45,0),stride=.34,swing=.2); armful(s,y); y.wob(0,D,'crouch',.05,3.0); y.wob(0,D,'hroll',4,1.5); y.do(hi-.05,look='cam',emo='grin',dur=.18,hyaw=-24); y.do(hi+.55,look=(.6,0),emo='nervous',dur=.2,hyaw=0)
    N=6; sp=(X1+3.1)/(D+.25)
    for i in range(N):
        tt=.10+i*(D-.05)/N; X=-3.05+sp*tt+.12; decal(s,X,.45-.07*(i%2),lambda c,t,tt=tt,i=i:crackd(c,smooth((t-tt)/.14),20+i,17+2*i,6,.8)); s.sfx(tt,'crack%d'%(1+i%3),-3); s.prop(lambda c,t,X=X,tt=tt,i=i:chips(c,*pk(s,X,.4)[:2],t-tt,.55,6,('efe6d6','a9cfc6','ffffff'),i),'mid')
    def ap3(c,t): # two apples balanced on the binder
        for i,(dx,dy) in enumerate(((-6,17),(5,18))): x,yy,p=bpx(y,'wrL',(dx,dy,10))(t); c.save(); c.translate(x,yy); apple(c,s=p/100*1.15,rot=12*math.sin(t*6+i)); c.restore()
    s.prop(ap3,'mid')
    s.actor('sienna',(-.75,1.75,0),yaw=-30,emo='bored',pose='phone',look='down',order=1).hold(-1,'R',phonep(1.0))
    for i,(x0,x1,sd,yy,T) in enumerate(((.6,-5.0,34,1.45,3.4),(-5.4,-.3,52,1.75,3.0),(1.6,-3.0,63,1.6,3.3))): a=s.actor(f'w{i}',(x0,yy,0),cast=crowd_look(sd),yaw=0,emo=['neutral','happy','bored'][i],order=i); a.walk(-.2,T,(x1,yy,0))
    s.sfx(0,'crowd_murmur',-13); cm(s,0,-2.75,.45,.80,2.3); cm(s,.02,-1.65,.45,.86,2.55,dur=D,ease='lin')
@shot('A05b','a05:until-0.02')
def _(s):   # Chloe has been waiting for exactly this
    s.plate('oak_mid'); vmshadow(s); W0=s.T; D=s.dur; h=W0('a05:Chloe')
    c=s.actor('chloe',(-.62,1.25,0),yaw=-26,emo='bored',pose='crossed',look=(-.8,0),lean=-4,order=1); c.do(h-.08,emo='smug',dur=.14); c.do(h,dur=.2,hpitch=8,look=(-.4,-.8),lean=4)
    y=s.actor('tum',(-2.0,-.55,0),yaw=80,emo='nervous',look=(.7,.1),order=9); y.walk(-.2,D+.4,(-.35,-.55,0),stride=.4,swing=.2); armful(s,y)
    s.sfx(h-.05,'pop',-4); cm(s,0,-.70,1.2,1.28,2.7); cm(s,.02,-.60,1.2,1.32,3.5,dur=D,ease='smooth')
@shot('A06','a05:hooked-0.16')
def _(s):   # the boot
    s.plate('oak_low'); vmshadow(s); W0=s.T; k=W0('a05:behind')+.02; D=s.dur
    ch=s.actor('chloe',(-.98,-.42,0),yaw=66,emo='smug',order=1); y=s.actor('tum',(-2.3,-.95,0),yaw=80,emo='neutral',order=5); y.walk(-.02,k+.40,(-.05,-.95,0),stride=.50)
    ch.do(-1,dur=.01,fLf=-4); ch.do(.12,dur=.30,fLf=30,fLu=7,fLp=30); ch.do(k-.40,dur=.25,ease='grav',fLf=50,fLu=1,fLp=44); ch.do(k,dur=.14,ease='out',fLf=36,fLu=8,fLp=30,lean=-9)
    # her back foot is caught and torn off the floor
    y.walks[-1]['cut']=k+.02; y.do(k,dur=.02,fRf=-22,fRu=5,fRp=-20,fLf=17); y.do(k+.03,dur=.14,ease='out',fRf=-32,fRu=16,fRp=-50); y.do(k+.05,dur=.35,fLf=2); y.do(k+.02,dur=D-k,ease='grav',rot=26); y.do(k+.41,dur=D-k-.4,ease='in',at=(.10,-.95,0)); y.wob(k+.12,D,'fRf',6,5)
    s.sfx(.10,'shoe_squeak',-2); s.sfx(k-.16,'whoosh_fast',-2); s.sfx(k,'thump',7); s.sfx(k+.05,'whoosh_soft',4); s.shake(k,24,.4); impact(s,k,(-.50,-.95,.13),200); flash(s,k,.35,.09); s.prop(lambda c,t:dust(c,*pk(s,-.2,-.95,.02)[:2],t-k,110,9,'f4f1fb'),'mid')
    cm(s,0,-.62,-.95,.28,2.0); cm(s,.05,-.38,-.95,.24,2.3,dur=k-.1); cm(s,k,-.30,-.95,.26,2.0,dur=.12,ease='out',rot=-3); cm(s,k+.15,-.05,-.95,.34,1.7,dur=D-k,rot=-5)
IT=(('y',(.10,-.05,1.15),(1.02,-.10,1.85),250,1.35),('b',(-.12,.05,1.0),(.42,.02,1.32),-150,1.05),('a',(-.1,-.10,1.25),(.95,-.15,1.95),320,1.3),('a',(.02,.1,1.2),(.18,-.2,2.05),-280,1.3),('w',(-.2,-.1,.95),(1.18,-.05,1.28),210,1.05))
def itf(k): return {'y':lambda c,t:yogurt(1)(c),'b':lambda c,t:binderp(1)(c),'a':lambda c,t:apple(c),'w':lambda c,t:bottle(0)(c)}[k]
@shot('A07','a05:right-0.03')
def _(s):   # stumble, two desperate steps, and she is in the air
    s.plate('oak_mid'); vmshadow(s); D=s.dur; st=.62; X0,Y=-1.55,.35
    ch=s.actor('chloe',(-1.95,.75,0),yaw=66,emo='smug',pose='hips',look='tum',order=1); ch.do(-1,dur=.01,fLf=30,fLu=5,fLp=26); ch.do(.35,dur=.35,fLf=0,fLu=0,fLp=0); ch.do(.8,emo='laugh',dur=.2); ch.laugh(1.0,D,1.2)
    y=s.actor('tum',(X0,Y,0),yaw=74,emo='shock',look='cam',order=4,hyaw=-36); y.do(-1,dur=.01,rot=10,R=(8,6,34,'open',0),L=(8,0,34,'open',0),wind=-1.5); y.walk(0,st,(X0+.95,Y,0),run=True,turn=74)
    y.do(0,dur=.3,ease='out',rot=24); y.do(.3,dur=st-.3,rot=16)
    # windmilling arms
    for i in range(4): t0=.02+i*.16; sg=i%2; y.do(t0,dur=.16,ease='lin',R=((10,32,10) if sg else (14,-4,-26))+('open',0),L=((14,-6,-24) if sg else (10,34,12))+('open',0))
    r0=16; h=.74; c0=(X0+.95+h*math.sin(math.radians(r0)),Y,h*math.cos(math.radians(r0)))
    C=lambda u:(lerp(c0[0],.02,1-(1-u)**1.35),Y,c0[2]+1.05*u*(1-u)*1.55+(.50-c0[2])*u*u); tumble(y,st,D+.1,C,r0,74,n=26,e=lambda u:u**.9)
    y.do(st,dur=.2,ease='out',fRf=-24,fRu=17,fRp=-46,fLf=-4,fLu=2,fLp=-34); y.do(st+.25,dur=.7,fRf=-6,fRu=6,fLf=-26,fLu=18,fLp=-46); y.do(st+1.0,dur=.8,fRf=-24,fRu=15,fLf=-8,fLu=6)
    y.do(st,dur=.22,ease='out',R=(14,32,12,'open',0),L=(18,34,20,'open',0),emo='shock',mopen=.8); y.do(st+.6,dur=.7,R=(6,18,40,'open',0),L=(9,14,42,'open',0),emo='scared',hyaw=-40); y.do(st+.7,mopen=.7,dur=.2); y.mcap=.9; y.do(st+1.1,look='cam',dur=.25); y.wob(st,D,'wind',1.,2.); bshad(s,y,.5,.36,t0=st); s.prop(lambda c,t:None,'back')
    for i,(k,A,v,sp,sc) in enumerate(IT): fallp(s,itf(k),(X0+.62+A[0],Y-.15+A[1],A[2]),(v[0]*.95+.12,v[1],v[2]*.86),.06+.02*i,1.60,sp*.75,sc=sc,layer='back' if k in 'bw' or i==3 else 'mid')
    for i in range(3): fallp(s,lambda c,t,i=i:paper(c,t*.5,i*1.7,1.),(X0+.4,Y,1.1),(.2+.4*i,-.2+.1*i,1.5+.2*i),.10,1.2,30)
    s.sfx(0,'shoe_squeak',0); s.sfx(.16,'thump',-2); s.sfx(.40,'thump',-1); s.sfx(.36,'shoe_squeak',-3); s.sfx(st,'whoosh_soft',6); s.sfx(st+.05,'whoosh_fast',0); s.sfx(st+.2,'crowd_gasp',0); s.sfx(D-1.2,'heartbeat',2); s.sfx(D-.5,'heartbeat',4)
    s.prop(lambda c,t:[dust(c,*pk(s,X0+x,Y,.02)[:2],t-tt,80,8,'f4f1fb',i) for i,(x,tt) in enumerate(((.30,.16),(.72,.40),(.95,st)))],'mid'); s.shake(.16,8,.2); s.shake(.40,9,.2); speedl(s,.0,st+.1,.9,(.2,1.8),1.0,X0=-3,X1=2)
    cm(s,0,-1.25,.4,.76,1.62,rot=-4); cm(s,.02,-.60,.4,.76,1.60,dur=st,ease='lin',rot=3); cm(s,st+.02,-.10,.4,.70,1.95,dur=D-st,ease='out',rot=6)
