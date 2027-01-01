import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
FULL=124810450
def me(s,ye='wow',plate='bwlk_rcu',blur=1,**k): s.plate(plate,blur=blur); return youch(s,ye,**k)
@shot('C01','c01-0.14')
def _(s):   # suddenly the giant screen rewinds your whole life
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; k=W0('c01:rewinds')-.05; bws(s,lambda c,t:(night(c,a='5a2fb0'),shine(c,440,265,420,.5,(255,205,90)),eyei(c,440,265,190,1-.9*smooth((t-k+.35)/.3),'ffe9a8','d08a1a',.11)) if t<k else rewscr(lambda u:6+16*clamp(u/1.5),k)(c,t)); crowdback(s,n=7,y=1430,ppm=430,seed=12,phones=1,layer='screen',hop=.2,t0=-2,emo='wow'); flash(s,k,.5,.12); s.sfx(k,'record_scratch',-4); s.sfx(k+.1,'timewarp',-4); s.shake(k,8,.3); s.cam(0,.5,.46,1.1); s.cam(0,.5,.40,1.65,dur=D)
@shot('C02','c01:life-0.05')
def _(s):   # your entire life, in reverse
    y=me(s,'wow',blur=2); D=s.dur; n=nad(s,(.78,-1.5,0),yaw=-6,emo='wow',order=4); n.blinks=[]; [a.do(-1,dur=.01,look=(0,.8),hpitch=-9,mopen=.3) for a in(y,n)]; y.do(.3,dur=.3,emo='shock',mopen=.4,look=(0,.8)); q=lambda t:.14+.10*abs(math.sin(t*17))+.06*math.sin(t*41); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kPlus,Color4f=sk.Color4f(1,.75,.45,q(t)*.55))),'screen'); s.sfx(0,'whoosh_soft',-9); x=y.bone('head',0)[1:3]; s.cam(0,x[0]-210,x[1]+60,1.1); s.cam(0,x[0]-180,x[1]+40,1.35,dur=D)
@shot('C03','c02-0.12')
def _(s):   # every late-night study session
    s.plate('aft_nroom'); D=s.dur; y=s.actor('tum',(-.85,2.02,0),yaw=30,emo='tired',sit=.55,order=2,fwd=40,flift=6); y.do(-1,dur=.01,R=(-2,-16,27,'grip',0),L=(-2,-16,27,'grip',0),hpitch=12,look=(0,-.7),lid=.35); bookh(s,y); y.do(.45,dur=.25,hpitch=20,lid=.8); y.do(.85,dur=.1,hpitch=8,lid=.1,emo='wow'); rewfull(s); s.sfx(0,'whoosh_soft',-6); s.sfx(.1,'paper_unfold',-4); x=s.project(-.8,2.0,1.15); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1],1.3,dur=D)
@shot('C04','c03-0.12')
def _(s):   # every laugh with Nadia on the sidewalk
    s.plate('town_long'); D=s.dur; y=s.actor('tum',(1.0,1.62,0),yaw=22,emo='laugh',pack=1,order=2); n=nad(s,(1.0,2.42,0),yaw=-22,emo='laugh',pack=1,order=1); y.laugh(0,D,1.2); n.laugh(0,D,1.4); y.do(-1,dur=.01,pose='hips'); y.do(.3,dur=.2,lean=10,hroll=-8,pose='lap'); n.do(-1,dur=.01,pose='rest'); n.do(.2,dur=.2,hpitch=-10,pose='clasp'); fallleaves(s,12,3); rewfull(s); s.sfx(0,'whoosh_soft',-6); s.sfx(.1,'crowd_laugh',-17); x=s.project(1.0,2.02,1.12); s.cam(0,x[0],x[1],1.75); s.cam(0,x[0],x[1]+10,1.5,dur=D)
@shot('C05','c04-0.12')
def _(s):   # every time you cried over a scraped knee
    s.plate('porc_step'); D=s.dur; W0=s.T; y=s.actor('tum8',(.30,-2.62,0),yaw=-4,emo='sad',sit=.30,order=2,fwd=34); y.do(-1,dur=.01,tear=1,mopen=.35,pose='rest',hpitch=6); y.touch(0,'L',lambda t:y.bone('head',t,(9,-6+1.5*math.sin(t*9),25)),.01,'fist'); y.sob(0,D,1.2); d=s.actor('dadyg',(-.48,-2.95,0),yaw=42,emo='worried',order=3); d.do(-1,dur=.01,R=(10,-22,26,'flat',0),L=(8,-26,24,'flat',0),hpitch=10); k=W0('c04:knee')-.2; d.do(k,dur=.2,emo='warm'); 
    def kn(c,t): p=s.project(.262,-2.70,.185); z=s.ppm(.3,-2.7,.2)/100*.72; c.save(); c.translate(p[0],p[1]); c.scale(z,z); q=spline([(-6,-5),(0,-7),(6,-4),(7,3),(1,7),(-6,4)],True); c.drawPath(q,stroke(INK,2.6)); c.drawPath(q,fill('fff3ea')); [c.drawLine(x,-3,x+2.5,4,stroke('ef4a4a',2)) for x in(-3.6,-.6,2.4)]; c.restore()
    s.prop(kn,'front'); d.do(k,dur=.25,lean=16,hpitch=14,R=(6,-18,34,'point',0))
    rewfull(s); s.sfx(0,'whoosh_soft',-6); s.sfx(.1,'gulp',-4); x=s.project(-.08,-2.8,.80); s.cam(0,x[0],x[1],1.1); s.cam(0,x[0]+60,x[1]+50,1.45,dur=D)
@shot('C06','c05-0.10')
def _(s):   # getting smaller and smaller: the same spot on the porch, younger with every jump
    s.plate('porc_step'); D=s.dur; G=[.0,D*.28,D*.52,D*.76]; d=s.actor('dadyg',(-.62,-2.75,0),yaw=24,emo='happy',order=3); d.do(-1,dur=.01,pose='rest',look=(.5,-.1)); A=[s.actor('tum',(.35,-2.75,0),yaw=-10,emo='happy',order=2),s.actor('tum8',(.35,-2.75,0),yaw=-10,emo='grin',order=2),s.actor('tum8',(.35,-2.75,0),yaw=-10,emo='laugh',order=2,scale=.74)]
    for i,a in enumerate(A): a.blinks=[]; a.do(-1,dur=.01,alpha=1 if i==0 else 0,pose=('hips','up','cheer')[i]); (a.do(G[i],dur=.01,alpha=1) if i else None); a.do(G[i+1],dur=.01,alpha=0)
    k=G[3]; d.do(k-.01,dur=.01,hpitch=14,yaw=10,look=(.1,-.6)); [d.do(G[i],dur=.01,look=(.5,-.2-.2*i),hpitch=5*i) for i in(1,2)]
    cradle(s,d,k=k); rewfull(s)
    def fl(c,t): [c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',.6*(1-(t-g)/.13))) for g in G[1:] if 0<=t-g<.13]
    s.prop(fl,'screen'); [s.sfx(g,'pop',-4-i) for i,g in enumerate(G)]; x=s.project(-.13,-2.75,.95); s.cam(0,x[0],x[1],1.12); s.cam(0,x[0]-10,x[1]+10,1.3,dur=D)
@shot('C07','c06-0.12')
def _(s):   # the screen stops inside a quiet hospital room
    s.plate('ward_wide'); D=s.dur; W0=s.T; k=W0('c06:stops')+.15; mombed(s); d=s.actor('dadyg',(.10,1.35,0),yaw=-10,emo='warm',order=3); d.do(-1,dur=.01,hpitch=15,look=(-.3,-.6)); d.wob(0,D,'side',1.5,.35); cradle(s,d); s.grade(sat=.9,tint=(1.04,1.,.9),sepia=.08)
    def rw(c,t):
        if t<k: rewfx(c,t,1920,1080,1.6); rewicon(c,170,150,62,.92); c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',max(0,.7-t/.16)))
        elif t<k+1.2: [R(c,120+i*44,104,26,92,5,'ffffff',6) for i in(0,1)]
    s.prop(rw,'screen'); s.sfx(0,'whoosh_soft',-6); s.sfx(k,'clock_ticks',-9); s.sfx(k,'thump',-10); s.cam(0,.5,.5,1.); x=s.project(0,1.4,1.15); s.cam(k,x[0],x[1],1.7,dur=D-k)
def mombed(s): m=s.actor('momg',(-1.15,1.25,0),yaw=42,emo='happy',sit=.72,order=1,fwd=30); m.do(-1,dur=.01,pose='lap',look=(.5,0),lid=.15,hroll=-4); return m
def crib(s,op,lx=lambda t:0.,z=1.,layer='mid',smile=.5,rock=2.):
    X,Y,Z=CRB; of=op if callable(op) else (lambda t:op)
    s.prop(lambda c,t:(lambda p,q:(c.save(),c.translate(p[0],p[1]),swad(c,t,q/100*.28*z,of(t),lx(t),smile,rock),c.restore()))(s.project(X,Y,Z),s.ppm(X,Y,Z)),layer)
CRB=(-.55,2.2,1.02)
def blinks(t,ts,w=.13):
    for k in ts:
        u=abs(t-k)/w
        if u<1: return u
    return 1.
@shot('C08','c07-0.12')
def _(s):   # a tiny newborn, opening her eyes for the very first time
    s.plate('ward_cu',blur=7); D=s.dur; W0=s.T; k=W0('c07:opening')-.05; W=.8; op=lambda t:smooth((t-k)/W)*(1-.5*math.exp(-((t-k-.35)/.10)**2)); s.prop(lambda c,t:(c.save(),c.translate(960,520),swad(c,t,3.1,op(t),0,.5,1.2),c.restore()),'front'); s.grade(sat=.95,tint=(1.04,1.,.92),sepia=.05); s.sfx(k,'magic_shimmer',-7); s.sfx(.1,'breath',-10); s.cam(0,.5,.49,1.); s.cam(0,.5,.47,1.25,dur=D)
@shot('C09','c07:time+0.05')
def _(s):   # and blinking at her dad
    s.plate('ward_mid'); D=s.dur; W0=s.T; b=W0('c07:blinking')-.05; d=s.actor('dadyg',(.10,1.35,0),yaw=-12,emo='wow',order=3); d.do(-1,dur=.01,hpitch=14,look=(-.35,-.6),gloss=.7); ts=[b,b+.42]; cradle(s,d,lambda t:blinks(t,ts),lambda t:1.,sc=.19,ang=-44,dy=1); d.do(b+.15,dur=.35,emo='happy',smile=1,tear=.4,hpitch=10); d.blink(W0('c07:dad')-.1,'RL',.08,.06,.1); s.grade(sat=.95,tint=(1.04,1.,.92),sepia=.05); [s.sfx(q,'pop',-10) for q in ts]; s.sfx(b+.3,'crowd_laugh',-17); x=s.project(.08,1.35,1.28); s.cam(0,x[0]-10,x[1]+70,1.35); s.cam(0,x[0]-15,x[1]+85,1.65,dur=D)
@shot('C10','c08-0.12')
def _(s):   # the counter stops
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; k=W0('c09')-.05; nf=lambda t:FULL if t>=k else int(FULL*(.10+.88*clamp(t/k)**1.2))//7*7+int(t*997)%7; bws(s,money(nf,k)); crowdback(s,n=7,y=1440,ppm=430,seed=12,phones=0,layer='screen',hop=0,t0=-2,pose='rest',emo='wow'); s.sfx(0,'coin_roll',-4) if 0 else [s.sfx(i*.09,'coin_ding',-14+.25*i) for i in range(int(k/.09))]; s.sfx(k,'coin_ding',3); s.sfx(k,'thump',2); s.sfx(k,'magic_shimmer',-3); s.shake(k,14,.4); flash(s,k,.5,.13); s.cam(0,.5,.43,1.35); s.cam(0,.5,.40,1.6,dur=k); s.cam(k+.5,.5,.39,1.95,dur=max(.5,D-k-.5))
def money(nf,k):
    def f(c,t):
        on=t>=k; night(c,a='1f7a5a' if on else '2f2480',b='0a2f34' if on else '0f0a34'); u=max(0,1-(t-k)/.3) if on else 0
        if on: [c.drawPath(poly([(440,265),(440+900*math.cos(a+t*.3-.08),265+900*math.sin(a+t*.3-.08)),(440+900*math.cos(a+t*.3+.08),265+900*math.sin(a+t*.3+.08))]),fill('b8ffd0',.16)) for a in np.linspace(0,math.tau,15)[:-1]]
        shine(c,440,140,300,.3+.3*u,(255,205,90)); eyei(c,440,140,110,1.,'ffe9a8','d08a1a',.11); w='$'+grp(nf(t)); c.save(); c.translate(440,385); z=1+.14*u; c.scale(z,z); txt(c,w,5,5,102,'04201c',.5,1,.7); txt(c,w,0,0,102,'ffe08a' if on else 'ffffff'); c.restore()
        for i in range(0,530,9): c.drawRect(sk.Rect.MakeXYWH(0,i,880,2.4),fill('000000',.13))
    return f
@shot('C11','c09:eight#1-0.10')
def _(s):   # a hundred and twenty-four million dollars
    y=me(s,'shock',blur=2); D=s.dur; n=nad(s,(.78,-1.5,0),yaw=-8,emo='shock',order=4); n.blinks=[]; [a.do(-1,dur=.01,look=(0,.7),hpitch=-8,mopen=.5,eye=1.2) for a in(y,n)]; n.do(.35,dur=.18,L=(20,18,14,'open',0),R=(20,18,14,'open',0),hroll=6); n.do(.9,dur=.25,yaw=34,look=(-.6,0),hpitch=0,emo='laugh'); y.do(1.0,dur=.3,yaw=-16,look=(.6,0),emo='wow',hpitch=0); s.sfx(.1,'crowd_gasp',-3); confetti(s,.1,960,100,60,5); x=y.bone('head',0)[1:3]; s.cam(0,x[0]-210,x[1]+80,1.0); s.cam(0,x[0]-200,x[1]+60,1.2,dur=D)
