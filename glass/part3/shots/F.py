import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
def th(s,at,**k): d=dict(emo='determined'); d.update(k); return s.actor('tumh',at,**d)
def stone1(s): pass
@shot('F01','f01-0.10')
def _(s):   # back in real life: a ball that should not hurt, and a very fine performance
    s.plate('gym_bl'); W0=s.T; D=s.dur; h=W0('f01:real')+.05; p=W0('f01:pretending')-.35; y=tyl(s,(0,7.1,0),yaw=0,emo='dry',look='cam'); y.do(h-.25,dur=.15,look=(.9,.2)); y.do(h,dur=.07,ease='out',hroll=-13,squash=.03); y.do(h+.10,dur=.35,ease='back',hroll=0,squash=0,emo='bored'); y.do(h+.3,dur=.2,look=(.7,-.3)); y.do(h+.62,dur=.2,look='cam'); y.do(p,dur=.12,emo='hurt'); y.do(p,dur=.25,R=(-2,24,16,'open',0)); y.do(p+.25,dur=.55,ease='grav',rot=-84,at=(-.1,7.0,.08)); y.do(p+.80,dur=.12,rot=-79); y.do(p+.92,dur=.12,rot=-84); y.do(p+1.15,dur=.12,emo='smug',look='cam')
    def b(c,t):
        u=t-h
        if u<-.4: return
        if u<0: v=(u+.4)/.4; X,Z=lerp(3.0,.34,v),lerp(1.1,1.22,v)+.16*math.sin(math.pi*v)
        else: X,Z=.34+1.15*u,1.22+1.5*u-4.9*u*u; T0=.68; 
        if u>.68: w=u-.68; X=.34+1.15*.68+.8*w; Z=abs(math.sin(w*5.2))*.34*math.exp(-1.8*w)
        q=pk(s,X,7.05,Z+.11); k=1-.4*max(0,1-abs(u)/.05); c.save(); c.translate(q[0],q[1]); c.scale(k,1/k); dball(c,q[2]*.115,u*500); c.restore()
    s.prop(b,'mid'); s.prop(lambda c,t:PR.burst(c,*pk(s,.30,7.05,1.33)[:2],t-h,r=150,n=9,col='ffffff'),'mid'); s.prop(lambda c,t:dust(c,*pk(s,-.8,6.9,.04)[:2],t-p-.80,130,14),'mid'); s.sfx(h-.35,'whoosh_soft',0); s.sfx(h,'pop',2); s.sfx(h+.68,'thump',-12); s.sfx(p+.80,'thump',6); s.shake(p+.8,10,.25); ap(s,0,0,7.1,1.05,1.95); ap(s,p+.1,-.45,7.1,.72,1.72,dur=.7)
def yardfx(s): s.sfx(0,'cicadas_evening',-6)
@shot('F02','f02-0.10')
def _(s):   # night
    s.plate('shed_yard'); W0=s.T; D=s.dur; y=th(s,(-.3,2.4,0),yaw=-80,emo='determined'); y.do(-1,dur=.01,hyaw=24); y.walk(-.3,D+.4,(-3.0,2.7,0)); yardfx(s); s.sfx(0,'footsteps_walk',-8); ap(s,0,.2,2.6,1.6,1.04); ap(s,.05,-1.2,2.6,1.35,1.42,dur=D)
@shot('F03','f03-0.18')
def _(s):   # one hand, one yawn
    s.plate('shed_in'); W0=s.T; D=s.dur; k=W0('f03:lift')+.15; ya=W0('f03:steel')-.1; cb=W0('f03:like')-.1
    A=lambda t:88*smooth((t-k)/.95)+(3*math.sin((t-k-.95)*9)*math.exp(-3*(t-k-.95)) if t>k+.95 else 0)-24*bounce_(t,cb)
    def bounce_(t,c0): u=(t-c0)/.9; return math.sin(math.pi*3*u)**2*(1-u) if 0<u<1 else 0
    e=hatch(s,A); y=th(s,(-.96,.86,0),yaw=58,emo='dry',look=(.5,-.4)); y.do(-1,dur=.01,hyaw=-14); g=lambda t:e(t,.82,-.60,.0); y.do(-1,dur=.01,crouch=.34,lean=40); y.touch(-1,'L',g,.01,'flat'); y.do(k,dur=.8,crouch=0,lean=2); y.do(k+.3,dur=.4,look='cam',emo='bored')
    y.do(ya,dur=.25,mopen=.9,lid=.05,hpitch=-9,browh=6); y.touch(ya+.05,'R',lambda t:y.bone('head',t,(3,-13,27)),.22,'flat'); y.do(ya+.95,dur=.25,mopen=0,lid=.7,hpitch=0,browh=0); y.touch(ya+1.0,'R',None,.25); y.do(cb,dur=.2,emo='smug',look=(.6,.3)); 
    s.prop(lambda c,t:c.drawPath(poly([s.project(-.60,.57,.02),s.project(.60,.57,.02),s.project(.60,1.63,.02),s.project(-.60,1.63,.02)]),sk.Paint(Shader=sk.GradientShader.MakeLinear([s.project(0,.57,.02),s.project(0,1.63,.02)],[sk.Color(255,214,120,int(210*smooth((t-k-.15)/.6))),sk.Color(255,170,70,int(120*smooth((t-k-.15)/.6)))]))),'back')
    rr=random.Random(4); P_=[(rr.uniform(-.6,.6),rr.uniform(0,.7),rr.uniform(-.25,.25),rr.uniform(.006,.014)) for _ in range(26)]
    def crumbs(c,t):
        for x,d,vx,r_ in P_:
            u=t-k-.25-d
            if 0<u<.9: X,Y,Z=e(k+.25+d,.98,x); Z=Z-4.9*u*u; 
            else: continue
            if Z>0: q=pk(s,X+vx*u,Y,Z); c.drawCircle(q[0],q[1],q[2]*r_+2,fill(INK)); c.drawCircle(q[0],q[1],q[2]*r_,fill('c9a07a'))
    s.prop(crumbs,'mid'); s.sfx(k,'metalcreak',-2); s.sfx(k+.95,'clang',-8); s.sfx(ya,'breath',2); [s.sfx(cb+.15*(2*i+1),'whoosh_soft',-3) for i in range(3)]; s.shake(k+.95,6,.2); ap(s,0,-.30,1.2,.80,1.55); ap(s,.1,-.25,1.2,1.0,1.95,dur=D)
@shot('F04','f04-0.20')
def _(s):   # fifty. two fingers
    s.plate('shed_low'); W0=s.T; D=s.dur; b=W0('f04:balanced')-.05; F_=(-.98,-.15,.05); hz=2.35
    ph=lambda t:(.5-.5*math.cos(2*math.pi*hz*t)); rot=lambda t:lerp(66,80,ph(t))
    y=th(s,F_,yaw=88,emo='determined',look=(.4,-.1)); y.do(-1,dur=.01,hyaw=-46,hpitch=-10,rot=62.5,L=(-10,-20,-14,'fist',0),shsize=.01); [(y.do(i/hz,dur=.5/hz,rot=76),y.do((i+.5)/hz,dur=.46/hz,rot=62.5)) for i in range(int(D*hz)+2)]
    HP=(.02,-.30,.085); y.touch(-1,'R',HP,.01,'peace',wrist=-42); y.do(.4,dur=.3,look='cam',emo='dry'); y.do(b,dur=.3,look=(.4,-.5)); sweatp(s,y,.2,D,rate=.30)
    s.prop(lambda c,t:(lambda q,k:c.drawOval(sk.Rect.MakeLTRB(q[0]-q[2]*.75,q[1]-q[2]*.05,q[0]+q[2]*.62,q[1]+q[2]*.06),fill('1a0c30',.34+.16*k,blur=9)))(pk(s,-.18,-.15,.0),ph(t)),'back')
    s.prop(lambda c,t:shine(c,*pk(s,.02,-.30,.05)[:2],190,.45*smooth((t-b)/.4)),'mid'); [s.sfx(i/hz,'whoosh_soft',-9) for i in range(int(D*hz))]; [s.sfx(i/hz+.21,'thump',-13) for i in range(int(D*hz))]; s.sfx(0,'breath',-6); ap(s,0,-.25,-.15,.62,1.30); ap(s,.1,-.18,-.15,.55,1.55,dur=b); ap(s,b,.04,-.28,.17,3.1,dur=.55); ap(s,b+.6,.04,-.28,.15,3.5,dur=1.6)
def logwalk(s,X0,X1,Y=1.0,**k):
    y=th(s,(X0,Y,0),yaw=88,emo='dry',**k); y.do(-1,dur=.01,hyaw=-32); y.walk(-.3,s.dur+.4,(X1,Y,0),stride=.50); y.do(-1,dur=.01,crouch=.02)
    P=bpx(y,'neck',(0,3,14))
    def f(c,t):
        x,yy,p=P(t); m=p/100; c.save(); c.translate(x-m*4,yy-m*5); c.rotate(1.6*math.sin(t*5.2)); logp(c,130,15,m*.98); c.restore()
    s.prop(f,'back'); y.touch(-1,'R',lambda t:y.bone('neck',t,(25,-9,20)),.01,'flat'); y.touch(-1,'L',lambda t:y.bone('neck',t,(-26,2,-8)),.01,'flat'); return y
@shot('F05','f05-0.12')
def _(s):   # a tree on her shoulder
    s.plate('shed_yardm'); W0=s.T; D=s.dur; y=logwalk(s,-2.9,.55); y.do(.9,dur=.3,look='cam'); y.do(1.9,dur=.3,look=(.6,.1),emo='smug'); yardfx(s); s.sfx(0,'footsteps_walk',-14); s.sfx(.05,'seat_creak',-4); ap(s,0,-1.9,1.0,.98,1.25); ap(s,.05,-.55,1.0,.98,1.38,dur=D)
@shot('F06','f06-0.06')
def _(s):   # not one stone
    s.plate('shed_gravel'); W0=s.T; D=s.dur; k=W0('f06:disturbing')+.05; st=(-.02,.62); y=th(s,(-.62,.60,0),yaw=88,emo='dry'); y.do(-1,dur=.01,shsize=1.); y.do(-1,dur=.01,fRf=-10); y.do(.05,dur=k-.05,fRf=46,fRu=26,fRp=16); y.do(k,dur=.42,ease='smooth',fRu=3.2,fRp=0); y.do(k,dur=.42,at=(-.55,.60,0))
    def bug(c,t):   # a snail on a pebble, entirely unbothered
        q=pk(s,.17,.50,.0); m=q[2]/100; c.save(); c.translate(q[0],q[1]); c.scale(m,m); r_=spline([(-9,1),(-7,-5),(0,-7),(7,-5),(9,1),(0,3)],True,.15); c.drawPath(r_,stroke(INK,1.8)); c.drawPath(r_,fill('b9b6e8')); c.drawOval(sk.Rect.MakeXYWH(-5,-5.6,5,2),fill('ffffff',.7)); c.translate(-.5+.5*t,-7); b_=spline([(-6,0),(-3,-1.8),(4,-1.6),(6.6,-5),(8.2,-4.4),(7.4,.2)],True,.13); c.drawPath(b_,stroke(INK,1.6)); c.drawPath(b_,fill('ffd9a0'))
        for x in(6.4,8): z=(x+.6+.4*math.sin(t*4+x),-8.0); c.drawPath(poly([(x,-4.6),z],False),stroke(INK,.9)); c.drawCircle(z[0],z[1],.75,fill(INK))
        c.drawCircle(-1,-4.2,4.0,stroke(INK,1.8)); c.drawCircle(-1,-4.2,4.0,fill('ff8a5a')); c.drawPath(spline([(-1,-4.2),(.6,-5),(.4,-6.4),(-1.6,-6.8),(-3.2,-5),(-2.8,-2.6),(-.6,-1.6)],False),stroke('a8431f',.9)); c.restore()
    s.prop(bug,'front'); s.prop(lambda c,t:[c.drawCircle(*(lambda q:(q[0],q[1]))(pk(s,.12+.02*i,.58,.16+.05*i+.05*((t-k)%1))),0,fill('ffffff')) for i in range(2)],'front'); yardfx(s); s.sfx(k+.38,'pop',-16); ap(s,0,.0,.75,.16,1.25); ap(s,.05,.06,.7,.10,1.75,dur=D)
@shot('F07','f07-0.10')
def _(s):   # one rule
    s.plate('shed_porch'); W0=s.T; D=s.dur; o=W0('f07:one')-.1; m=s.actor('mom',(4.60,4.45,.28),yaw=-52,emo='gentle',look='tum8'); m.do(-1,dur=.01,crouch=.30,lean=10); k=s.actor('tum8',(3.90,4.40,.28),yaw=46,emo='curious',look='mom'); m.touch(-1,'R',lambda t:k.bone('shL',t,(2,2,8)),.01,'flat'); m.do(o,dur=.25,L=(34,16,14,'point',0),emo='determined'); m.wob(o+.2,o+1.1,'hpitch',4,2.2); m.do(o+1.2,dur=.4,emo='gentle'); k.nod(o+.8,2,9); k.do(o+.3,dur=.2,emo='wow'); k.do(o+1.2,dur=.3,emo='warm')
    s.prop(lambda c,t:shine(c,*pk(s,4.3,4.4,1.5)[:2],620,.28),'back'); s.grade(sat=.96,sepia=.10); s.fade(0,.25,.7,0,col='fff3dc'); yardfx(s); s.sfx(o,'magic_shimmer',-14); ap(s,0,4.25,4.4,1.05,1.35); ap(s,.05,4.25,4.4,1.10,1.95,dur=D)
@shot('F08','f08-0.36')
def _(s):   # nobody knows
    y=cu(s,'shed_yard','tumh',x=1080,y=1610,ppm=880,blur=5,z0=1.10,z1=1.24,cy=.42,yaw=-16,emo='determined',look=(-.3,.1),gl=0); W0=s.T; a=W0('f08:protects'); n=W0('f08:nobody')-.15; x=W0('f08:have')-.1; y.do(-1,dur=.01,R=(16,8,18,'fist',0),L=(6,-30,16,'fist',0)); y.wob(.2,a,'sh',1.5,1.2); y.do(a-.05,dur=.3,R=(-4,-8,28,'grip',0),emo='gentle',look=(0,-.5)); y.hold(a+.05,'R',lambda c,a_=None,h=None,ang=0:(c.rotate(-math.degrees(ang)),glassesp(1.0)(c)) if False else None)
    y.touch(n-.25,'R',lambda t:y.bone('head',t,(-21,-13,24)),.25,'pinch'); y.touch(n-.25,'L',lambda t:y.bone('head',t,(21,-13,24)),.25,'pinch'); y.do(n,dur=.06,gl=1); y.do(n,dur=.15,emo='closed'); y.do(n+.28,dur=.2,emo='dry',look=(0,0)); y.touch(n+.35,'L',None,.3); y.touch(n+.35,'R',None,.3); y.do(n+.35,dur=.3,yaw=0); y.touch(x,'R',lambda t:y.bone('head',t,(-3,-12,31)),.22,'point'); y.do(x+.1,dur=.2,emo='smug',lid=.8)
    s.prop(lambda c,t:[PR.sparkle(c,*(lambda q:(q[0]+dx*q[2]/100,q[1]+q[2]*.02))(bpx(y,'head',(0,0,30))(t)),60*math.sin(math.pi*clamp((t-n-.05-i*.08)/.5)),1,'ffffff') for i,dx in enumerate((-9,9)) if 0<t-n-.05-i*.08<.5],'mid'); yardfx(s); s.sfx(n,'clink',0); s.sfx(n+.05,'magic_shimmer',-12); s.sfx(x+.1,'breath',-8); s.fade(s.dur-.12,s.dur,0,.6,col='fff3dc')
