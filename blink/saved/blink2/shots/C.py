import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('C01','c01-0.10')
def _(s):   # the run stops inside her head: something clicks
    s.plate('town_long',blur=9); D=s.dur; y=s.actor('tum',(4.6,1.95,0),yaw=-20,emo='grin',pack=1); walkcu(s,y,1.4,2.8,.32); y.do(-1,dur=.01,mopen=.2); y.do(.30,dur=.14,yaw=0,emo='wow',mopen=0,hpitch=-4); y.do(.55,dur=.5,ease='lin',eye=1.35); s.sfx(.3,'shoe_squeak',-3); s.sfx(.5,'magic_shimmer',-1)
    def glint(c,t):
        k=smooth((t-.5)/.25)
        for g in(-1,1): x,yy=y.bone('head',t,(g*8.4,-1,24))[1:3]; PR.sparkle(c,x+18,yy-34,60*k*(.8+.2*math.sin(t*12+g)),1,'ffe9a8') if k>0 else None
    s.prop(glint,'front'); p=y.bone('head',0,(0,-3,20))[1:]; s.cam(0,p[0],p[1]+20,1.9); s.cam(.3,p[0],p[1]-6,4.0,dur=D-.3,ease='smooth'); s.fade(D-.10,D,0,.9,'fff4d0')
@shot('C02','c01:price-0.12')
def _(s):   # every price tag in the street turns over, one after the other
    s.plate('town_side'); D=s.dur; W0=s.T; k0=W0('c01:changes')-.25; y=s.actor('tum',(-1.35,1.55,0),yaw=-30,emo='wow',pack=1,order=4); y.do(-1,dur=.01,hyaw=-16,mopen=0); y.do(k0-.1,dur=.9,yaw=34,hyaw=14,ease='lin'); y.do(k0+.1,dur=.25,L=(16,-20,12,'open',0),R=(16,-20,12,'open',0)); y.do(k0+1.2,dur=.25,emo='grin',mopen=.2)
    T=[(-6.2,4.0,1.55,'24',.9),(-5.0,.7,2.05,'300',.75),(-4.05,4.0,2.25,'90',.8),(-2.55,4.0,1.35,'12',.85),(-.55,4.0,1.45,'15',.85),(.62,4.0,2.35,'75',.8),(1.6,1.1,1.95,'40',.8),(2.75,4.0,1.35,'6',.9),(3.35,4.0,2.45,'120',.8),(-1.95,.7,1.95,'250',.75),(-3.35,-3.0,1.0,'1000',.95) if 0 else (4.6,4.0,1.6,'18',.9)]
    def f(c,t):
        for i,(X,Y,Z,v,sz) in enumerate(T): x,yy=s.project(X,Y,Z); c.save(); c.translate(x,yy); tagd(c,t,k0+.10*(X+6.5)*.95,'$'+v,v,sz*1.25,1.,i*1.7,40,.01+.02*i); c.restore()
    s.prop(f,'back'); [s.sfx(k0+.10*(q[0]+6.5)*.95+.15,'pop',-7+i*.3) for i,q in enumerate(T)]; s.sfx(0,'bell',-10); s.fade(0,.14,.9,0,'fff4d0'); s.cam(0,.38,.53,1.85); s.cam(0,.54,.53,1.5,dur=D)
def shopper(s,X=2.05,**k): s.plate('town_side',blur=3.5); y=s.actor('tum',(X,1.7,0),order=3,**k); return y
@shot('C03','c02-0.10')
def _(s):   # an iced matcha? six blinks.
    D=s.dur; W0=s.T; m=W0('c02:matcha'); b=W0('c02:six')-.05; y=shopper(s,2.55,yaw=6,emo='happy'); dr=b+.15+6*.10; y.do(-1,dur=.01,R=(8,-22,26,'grip',0)); y.do(.05,dur=.3,ease='back',R=(23,-3,34,'grip',0),look=(-.5,-.1)); y.hold(-1,'R',matcha(2.0,lambda t:lerp(1,.35,smooth((t-s.t0-dr-.1)/.5)))); y.do(b-.1,dur=.1,look=(0,0)); flutter(s,y,b,6,.105,g=-5)
    y.touch(dr,'R',lambda t:(lambda q:('px',q[1],q[2],46))(y.bone('head',t,(-9,-37,24))),.16,'grip'); y.do(dr,dur=.15,hpitch=8,emo='happy'); s.sfx(dr+.1,'slurp',0); s.sfx(.1,'clink',-5)
    def tg(c,t): x,yy=y.bone('wrR',t,(-6,2,10))[1:3]; c.save(); c.translate(x-10,yy+6); tagd(c,t,b,'$6','6',.62,1,1,34,.12,lambda t:abs(math.cos((t-b)*30)) if b<t<b+.63 else 1); c.restore()
    s.prop(tg,'front'); p=y.bone('chest',0,(-5,14,10))[1:]; s.cam(0,p[0]-10,p[1]+22,3.5); s.cam(0,p[0]-8,p[1]+16,4.0,dur=D)
@shot('C04','c03-0.10')
def _(s):   # same spot, one beat later: a leather jacket lands on her
    D=s.dur; W0=s.T; k=W0('c03:leather')+.05; b=W0('c03:two')-.05; y=shopper(s,2.55,yaw=6,emo='curious'); y.do(.05,dur=.25,pose='chin',look=(-.6,.5),hyaw=-14); y.do(.55,dur=.2,hyaw=10,look=(.5,.6),emo='happy'); y.wob(.1,k-.3,'hroll',4,1.6); z=s.actor('tum',(2.55,1.7,0),yaw=6,emo='smug',order=3,cast='tumj'); y.do(k,dur=.01,alpha=0); z.do(-1,dur=.01,alpha=0); z.do(k,dur=.01,alpha=1); y.do(k-.25,dur=.2,R=(24,-10,10,'open',0),L=(24,-10,10,'open',0),crouch=.1)
    z.do(-1,dur=.01,R=(24,-10,10,'open',0),L=(24,-10,10,'open',0)); z.do(k+.02,dur=.22,ease='back',R=(-6,-3,20,'grip',0),L=(6,-3,20,'grip',0),hpitch=-5,sh=4); z.do(k+.55,dur=.25,yaw=30,hyaw=-22,hroll=-6,pose='pockets',emo='smug'); z.do(b-.05,dur=.2,yaw=-6,hyaw=0,emo='happy'); flutter(s,z,b+.02,11,.105,g=-9); z.do(b+1.25,dur=.15,emo='smug',hroll=6)
    P=lambda:s.project(2.55,1.7,.95); s.prop(lambda c,t:[c.drawCircle(P()[0]+math.cos(a)*150*(.4+1.1*min(1,(t-k)/.35)),P()[1]+math.sin(a)*130*(.4+1.1*min(1,(t-k)/.35)),62*(1-smooth((t-k)/.45)),fill('ffffff',.95)) for a in np.linspace(0,6.1,10)] if 0<t-k<.45 else None,'front'); s.sfx(k-.02,'whoosh_fast',-5); s.sfx(k+.02,'sigh_cloth',3); s.sfx(k+.05,'pop',-3)
    def tg(c,t):
        if t<k+.1: return
        x,yy=z.bone('elR',t,(-4,-2,8))[1:3]; c.save(); c.translate(x-6,yy); tagd(c,t,b,'$200','200',.62,1,2,30,k+.12,lambda t:abs(math.cos((t-b)*30)) if b<t<b+1.2 else 1); c.restore()
    s.prop(tg,'front'); p=y.bone('chest',0,(-3,8,10))[1:]; s.cam(0,p[0],p[1]-14,4.4); s.cam(k,p[0],p[1]-2,3.8,dur=.2,ease='out'); s.cam(k+.3,p[0],p[1]-14,4.5,dur=D-k-.3); s.shake(k,7,.25)
@shot('C05','c04-0.10')
def _(s):   # the penthouse: both of them drop on to the white sofa
    s.plate('pent_wide'); D=s.dur; W0=s.T; g=.36; y=s.actor('tum',(-1.50,2.84,0),yaw=34,emo='wow',sit=.50,fwd=46,flift=10,order=2); n=nad(s,(-.20,2.84,0),yaw=-34,emo='laugh',sit=.50,fwd=46,flift=10,order=2)
    for a,d in((y,0.),(n,.09)): a.do(-1,dur=.01,lift=.75,R=(24,14,8,'open',0),L=(24,14,8,'open',0)); a.do(0+d,dur=g,ease='lin',lift=0) ; a.do(g+d,dur=.10,ease='out',crouch=.10,R=(30,2,8,'open',0),L=(30,2,8,'open',0)); a.do(g+d+.12,dur=.25,ease='back',crouch=0); a.do(g+d+.02,dur=.1,squash=.12); a.do(g+d+.14,dur=.3,ease='back',squash=0)
    y.do(1.0,dur=.3,pose='lap',emo='smug',lean=-10); y.do(1.0,dur=.35,ease='back',R=(28,-2,2,'relax',0)); n.do(1.0,dur=.3,pose='rest',look=(.5,.4),emo='wow'); s.sfx(0,'whoosh_soft',-3); s.sfx(g,'thump',0); s.sfx(g+.09,'thump',-2); s.sfx(g+.1,'seat_creak',-3); s.shake(g,7,.25); s.cam(0,.415,.56,1.85); s.cam(0,.44,.53,1.35,dur=D)
@shot('C06','c04:five-0.14')
def _(s):   # five hundred thousand
    s.plate('pent_wide'); D=s.dur; W0=s.T; k=.42; y=s.actor('tum',(-1.50,2.84,0),yaw=34,emo='smug',sit=.50,fwd=46,flift=10,order=2); n=nad(s,(-.20,2.84,0),yaw=-34,emo='wow',sit=.50,fwd=46,flift=10,order=2); y.do(-1,dur=.01,pose='lap',lean=-10,R=(28,-2,2,'relax',0)); y.do(.12,dur=.15,emo='shock',mopen=0,look=(.5,.7),lean=0,hpitch=-8); n.do(.12,dur=.15,emo='shock',mopen=.2,look=(-.2,.8),hpitch=-8); x,yy=s.project(-.72,1.1,2.95)[0],330
    def tg(c,t): d=(1-bounce_(clamp(t/.38)))*-620; c.save(); c.translate(x,yy+d-120); tagd(c,t,k,'$500,000','500,000',1.55,.55,0,96); c.restore()
    bounce_=lambda u:1-(1-u)**2*abs(math.cos(u*6.5)); s.prop(tg,'front'); s.sfx(.05,'slide',-8); s.sfx(.3,'clang',-5); s.sfx(k+.12,'dong',-7); s.shake(.3,8,.3); y.do(.9,dur=.15,look='nadia',emo='grin'); n.do(.95,dur=.15,look='tum',emo='grin'); flutter(s,y,1.15,6,.11,g=-9); s.cam(0,.415,.47,1.45); s.cam(0,.415,.485,1.68,dur=D)
