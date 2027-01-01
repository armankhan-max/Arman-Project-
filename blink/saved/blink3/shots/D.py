import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('D01','d01-0.12')
def _(s):   # the walk to the till
    s.plate('bout_wide'); D=s.dur; nsign(s,.5); cash(s,'warm',yaw=-10); jcount(s,.12,1.28); y=s.actor('tum',(.75,1.75,0),yaw=170,emo='determined',order=5,layer=1); y.walk(-.3,D+.1,(.85,4.0,0)); n=nad(s,(-.35,1.75,0),yaw=150,emo='smug',order=4,layer=1); n.walk(-.2,D+.2,(-.75,3.6,0)); s.sfx(0,'shop_bell',-3); s.sfx(.05,'footsteps_walk',-1); s.cam(0,.50,.50,1.05); s.cam(0,.54,.50,1.3,dur=D)
@shot('D02','d02-0.14')
def _(s):   # the cashier looks at you
    D=s.dur; W0=s.T; a=W0('d02:price')-.25; c=cashcu(s,'warm'); c.do(-1,dur=.01,look=(.2,-.2)); c.do(.3,dur=.25,look=(0,-.5),browh=3); c.do(.75,dur=.3,look=(0,.1),hroll=-4); s.sfx(0,'phone_hold_music',-26) if 0 else None
@shot('D03','d02:looks#2-0.12')
def _(s):   # looks at the tag
    s.plate('bout_cash',blur=6); D=s.dur; W0=s.T; c=cash(s,'curious',at=(1.08,5.95,0)); c.do(-1,dur=.01,look=(-.7,-.6),hyaw=-22,hpitch=8,lean=10); c.touch(.05,'R',lambda t:(lambda q:('px',q[0]+120,q[1]+150,40))(s.project(.40,5.2,1.2)),.25,'pinch'); jcount(s,.28,1.24); j=s.project(.52,5.3,1.28); s.sfx(.25,'clink',0); s.sfx(.05,'sigh_cloth',-5); c.do(.7,dur=.2,browh=6); s.cam(0,j[0]+70,j[1]+250,1.16); s.cam(0,j[0]+50,j[1]+290,1.34,dur=D)
@shot('D04','d02:asks-0.10')
def _(s):   # how will you be paying today?
    D=s.dur; W0=s.T; c=cashcu(s,'warm',z=(1.4,1.62)); c.do(-1,dur=.01,lean=4); h=W0('d03')-.05; c.do(h,dur=.2,emo='happy',hroll=6,L=(18,-6,26,'open',-20)); c.do(W0('d03:today'),dur=.2,hroll=-4)
@shot('D05','d04-0.18')
def _(s):   # with my eyes
    D=s.dur; W0=s.T; e=W0('d04:eyes')-.06; y=youcu(s,'smug',z=(1.7,2.15),q=(31,8),dy=0); y.do(-1,dur=.01,lid=.35); y.do(e,dur=.14,lid=0,emo='determined',eye=1.12,lean=8); y.touch(e-.05,'R',lambda t:y.bone('head',t,(-28,1,18)),.16,'point'); s.prop(lambda c,t:[PR.sparkle(c,*y.bone('head',t,(g*8.5+4,6,26))[1:3],70*max(0,math.sin(clamp((t-e-.1)/.4)*3.14)),1,'ffffff') for g in(-1,1)] if t>e+.1 else None,'front'); s.sfx(e+.1,'magic_shimmer',-2)
@shot('D06','d05-0.12')
def _(s):   # excuse me?
    D=s.dur; W0=s.T; c=cashcu(s,'curious',z=(1.75,2.0),jac=False); c.do(.12,dur=.15,emo='suspicious',hroll=9,lean=10,browd=9); c.blinks=[.05]; s.sfx(.1,'record_scratch',-8)
@shot('D07','d06-0.30')
def _(s):   # give me... three minutes
    D=s.dur; W0=s.T; g=W0('d06:three')-.10; y=youcu(s,'determined',z=(1.25,1.4),q=(31,8,14),dy=60); y.do(-1,dur=.01,lid=.1); y.do(.15,dur=.2,R=(30,4,18,'open',-10)); TH=(0,0,0,.9,.55); y.do(g,dur=.16,ease='back',R=(33,12,14,TH,0),lean=3); s.sfx(g,'pop',-2)
    def f(c,t):
        k=pop(t,g+.05,.25,2.)
        if k>0: q=y.bone('wrR',t,(-2,24,8))[1:3]; c.save(); c.translate(q[0]-20,q[1]-130); c.scale(k,k); clockf(c,0,0,74,t*6); c.restore()
    s.prop(f,'front')
@shot('D08','d07-0.12')
def _(s):   # dead centre, eyes on the sign
    s.plate('bout_wide'); D=s.dur; W0=s.T; nsign(s,.6); c=cash(s,'curious',yaw=-6); c.do(-1,dur=.01,look=(.1,-.3)); jcount(s,.12,1.28); y=s.actor('tum',(.95,4.0,0),yaw=176,emo='determined',order=5,layer=1); y.do(-1,dur=.01,hpitch=-4,R=(6,-38,3,'fist',0),L=(6,-38,3,'fist',0)); y.do(.3,dur=.4,hpitch=-20); nad(s,(-.75,3.6,0),yaw=40,emo='smug',order=4,layer=1,pose='crossed'); q=s.project(.95,4.,1.25); s.cam(0,q[0]-60,q[1]+20,1.25); s.cam(0,q[0]-20,q[1]-60,1.6,dur=D)
@shot('D09','d07:staring-0.08')
def _(s):   # bzzzz
    s.plate('bout_neon'); D=s.dur; W0=s.T; off=nsign(s,.75,3); s.sfx(.05,'vending_hum',4); s.sfx(W0('d07:buzzing')-.05,'metalsqueeze',-14); q=random.Random(6); K=[W0('d07:buzzing'),W0('d07:neon')]
    def z(c,t):
        for k in K:
            u=(t-k)/.28
            if 0<u<1: x,y=s.project(.55 if k==K[0] else 1.5,6.86,2.34); [c.drawPath(poly([(x,y),(x+math.cos(a)*60*u+30,y+math.sin(a)*60*u),(x+math.cos(a)*130*u,y+math.sin(a)*130*u+20)],False),stroke('fff6c0',7*(1-u))) for a in np.linspace(.2,6,7)]
    s.prop(z,'front'); s.cam(0,.5,.53,1.1); s.cam(0,.5,.5,1.35,dur=D)
@shot('D10','d07:sign-0.22')
def _(s):   # the face under it
    D=s.dur; y=youcu(s,'determined',blur=7,z=(1.7,1.9),q=(31,8,14),dy=0); y.do(-1,dur=.01,hpitch=-14,look=(0,.8),eye=1.12); neonface(s,y); blinks(s,y,.05,D+.2,.20)
@shot('D11','d08-0.10')
def _(s):   # a robot with a loose wire
    D=s.dur; W0=s.T; m=W0('d08:malfunctioning')-.05; y=youcu(s,'determined',blur=7,z=(1.6,1.95),q=(31,8,14),dy=0); y.do(-1,dur=.01,hpitch=-8,look=(0,.5),eye=1.15); neonface(s,y); q=random.Random(4); t=.05; i=0
    while t<D: y.blink(t,'RL' if i%3 else 'R' if i%2 else 'L',.03,.02,.04); t+=q.choice((.09,.12,.16)); i+=1
    [y.do(k,dur=.05,ease='out',hroll=h,hyaw=w) for k,h,w in((m,13,0),(m+.16,-9,14),(m+.30,10,-14),(m+.44,-14,0),(m+.58,7,10),(m+.74,0,0))]; y.do(m,dur=.06,R=(20,-4,22,'claw',0),L=(20,-20,22,'claw',0)); y.do(m+.3,dur=.06,R=(20,-20,22,'claw',0),L=(20,-4,22,'claw',0)); [s.sfx(.05+.12*j,'clink',-9) for j in range(int(D/.12))]; s.sfx(m,'metalsqueeze',-5); s.sfx(m+.3,'metalcreak',-6)
    def sp(c,t):
        for k in(m,m+.3,m+.6):
            u=(t-k)/.3
            if 0<u<1: a=y.bone('head',t,(22 if k!=m+.3 else -22,10,0))[1:3]; [c.drawPath(poly([(a[0]+math.cos(z)*40*u,a[1]+math.sin(z)*40*u),(a[0]+math.cos(z+.2)*120*u,a[1]+math.sin(z+.2)*120*u)],False),stroke('ffe86a',11*(1-u))) for z in np.linspace(0,5.6,8)]
    s.prop(sp,'front')
@shot('D12','d09-0.12')
def _(s):   # half a step back
    s.plate('bout_two',blur=1.5); D=s.dur; W0=s.T; k=W0('d09:takes')-.15; nsign(s,.5); jcount(s,1.5,1.26,H=.5); c=cash(s,'suspicious',at=(1.0,5.92,0),yaw=10); c.do(-1,dur=.01,lean=6,look=(.6,-.1)); c.do(k,dur=.9,at=(1.02,6.40,0),lean=-6,emo='scared'); c.do(k,dur=.01,sweat=.0); c.do(k+.1,dur=.3,R=(-6,-4,26,'flat',0),L=(-4,-8,26,'flat',0)); y=s.actor('tum',(.98,4.45,0),yaw=-150,emo='determined',order=5,layer=1); y.do(-1,dur=.01,hpitch=-14,eye=1.1); blinks(s,y,.05,D,.2,-14); s.sfx(k+.3,'seat_creak',-9); s.sfx(k+.5,'shoe_squeak',-9); q=c.bone('head',0,(0,-10,20))[1:]; s.cam(0,q[0]+160,q[1]+90,1.15); s.cam(0,q[0]+60,q[1]+70,1.5,dur=D)
@shot('D13','d10-0.12')
def _(s):   # should someone call security?
    s.plate('bout_rack',blur=1.5); D=s.dur; W0=s.T; a=W0('d10:asks')-.05; c_=W0('d10:call')-.1; w=s.actor('wom',(-2.75,3.15,0),yaw=-30,emo='neutral',order=2); w.do(-1,dur=.01,R=(-4,-4,28,'grip',0),L=(8,-30,16,'relax',0),look=(-.4,-.3)); w.do(.45,dur=.2,yaw=34,look=(.7,.1),emo='curious'); w.do(a,dur=.2,emo='suspicious',lean=8); w.touch(c_,'R',lambda t:w.bone('head',t,(-25,-4,10)),.2,'grip'); w.do(c_,dur=.2,emo='worried'); w.wob(a+.1,D-.1,'mopen',.3,4.5)
    def sh(c,a_=None,h=None,ang=0):   # she phones with a sneaker
        c.save(); c.translate(0,-4); c.rotate(-76); c.scale(1.05,1.05); p=spline([(-15,4),(-15,-7),(-7,-8),(-2,-3),(9,-1),(15,3),(15,7),(-15,7)],True,.12); c.drawPath(p,stroke(INK,3)); c.drawPath(p,fill('ff6b8f')); R(c,-16,5,32,4,1.6,'ffffff',1.4); [c.drawPath(poly([(x,-4+x*.2),(x+3,-1+x*.2)],False),stroke('ffffff',1.3)) for x in(0,3,6)]; c.restore()
    w.hold(-1,'R',sh); s.sfx(c_+.05,'phone_typing',-4); s.sfx(c_+.2,'pop',-7); p=w.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0]+40,p[1]+60,1.25); s.cam(0,p[0]+20,p[1]+40,1.5,dur=D)
@shot('D14','d11-0.12')
def _(s):   # Nadia could not be calmer
    D=s.dur; W0=s.T; n=lean_(s); n.do(-1,dur=.01,R=(-2,-14,26,'pinch',0)); eat(s,n,W0('d11:eating')-.15); eat(s,n,W0('d11:sour')+.35); n.do(W0('d11:counting')-.1,dur=.2,emo='happy',look=(.7,.2)); p=n.bone('head',0,(0,-16,20))[1:]; s.cam(0,p[0]-60,p[1]+110,1.05); s.cam(0,p[0]-20,p[1]+40,1.5,dur=D)
@shot('D15','d12-0.55')
def _(s):   # one hundred ninety...
    D=s.dur; W0=s.T; k=W0('d12:one')+.10; n=lean_(s,'smug',4); n.do(-1,dur=.01,R=(-2,-14,26,'pinch',0)); n.do(k-.1,dur=.15,R=(20,8,24,'point',0),hroll=5); p=n.bone('head',0,(0,-8,20))[1:]; s.prop(lambda c,t:ndcount(c,t,k,'190',p[0]+560,p[1]-60,190),'front'); s.sfx(k,'coin_ding',1); s.cam(0,p[0]+220,p[1]+30,1.3); s.cam(0,p[0]+240,p[1]+20,1.42,dur=D)
@shot('D16','d12:three-0.12')
def _(s):   # three hundred forty...
    D=s.dur; W0=s.T; k=.12; y=youcu(s,'determined',blur=7,z=(1.45,1.62),q=(31,8,14),dy=0); y.do(-1,dur=.01,hpitch=-14,look=(0,.8),eye=1.15,sweat=0); y.tremble(0,D,.5); neonface(s,y); blinks(s,y,.03,D+.2,.11); p=y.bone('head',0,(0,0,20))[1:]; s.prop(lambda c,t:ndcount(c,t,k,'340',p[0]+470,p[1]-60,180),'front'); coinpop(s,lambda t:(p[0]+(200 if int(t*9)%2 else -200),p[1]-80),[.08+.11*i for i in range(int(D/.11))],r=22,up=170); s.sfx(k,'coin_ding',3)
@shot('D17','d12:four-0.12')
def _(s):   # four hundred seventy-nine!
    D=s.dur; W0=s.T; k=.55; n=lean_(s,'wow',4); n.do(-1,dur=.01,R=(-2,-14,26,'pinch',0),mopen=0); n.do(.1,dur=.2,side=0,lean=8,R=(20,20,18,'open',0)); n.do(k-.05,dur=.15,ease='back',emo='grin',R=(22,34,8,'fist',0),lean=-4); n.jump(k,.10,.3); p=n.bone('head',0,(0,-8,20))[1:]; s.prop(lambda c,t:ndcount(c,t,k-.2 if t<k+.2 else max(k-.2,t-.4),'479',p[0]+640,p[1]-40,220),'front'); s.sfx(k-.2,'coin_ding',4); s.sfx(k-.2,'money_thud',-2); s.shake(k-.2,8,.3); s.cam(0,p[0]+230,p[1]+20,1.22); s.cam(0,p[0]+250,p[1]+10,1.36,dur=D)
