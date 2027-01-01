import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SIT=(-.95,2.16,0); NS=(-.02,2.16,0)
def nglow(s,a,col=(170,190,255),r=260,on=lambda t:1.): s.prop(lambda c,t:shine(c,*(lambda p:(p[1],p[2]+30))(a.bone('head',t,(0,-6,24))),r,.15*on(t)*(.9+.1*math.sin(t*13)),col),'front')
def pair(s,emo='happy',nemo='bored',blur=0,**k):
    """night, both on the edge of the bed: Tum left, Nadia right with her phone"""
    s.plate('aft_nroom',blur=blur); n=nad(s,NS,yaw=-46,emo=nemo,sit=.55,order=1,fwd=40,flift=6); n.do(-1,dur=.01,R=(-4,-12,24,'grip',0),L=(4,-16,24,'relax',0),hpitch=14,look=(0,-.7)); n.hold(-1,'R',phb(1.5)); y=s.actor('tum',SIT,yaw=44,emo=emo,sit=.55,order=2,fwd=40,flift=6,**k); y.do(-1,dur=.01,pose='lap'); return y,n
def dtap(s,y,t0,t1,per=.62,g=-7):
    """blink-blink ... blink-blink"""
    K=[]; t=t0
    while t<t1-.3: K+=[t,t+.17]; t+=per
    for i,k in enumerate(K): y.blink(k,'RL',.05,.03,.06); s.sfx(k+.04,'coin_ding',g+(i%2)*3)
    return K
@shot('B01','b01-0.12')
def _(s):   # that night: the ceiling, the thinking
    s.plate('aft_nroom'); D=s.dur; W0=s.T; f=W0('b01:figure')-.05; y=s.actor('tum',SIT,yaw=42,emo='tired',sit=.55,order=2,fwd=40,flift=6); y.do(-1,dur=.01,pose='chin',look=(.3,.6),hpitch=-4); y.do(f,dur=.15,emo='wow',mopen=0,lean=-4); y.do(f+.1,dur=.25,ease='back',R=(20,14,18,'point',0),L=(-5,-38,24,'relax',0)); s.sfx(0,'cicadas_evening',-9); s.sfx(f+.05,'magic_shimmer',-3); hd=lambda t:y.bone('head',t,(0,34,10))[1:3]
    def bulb(c,t):
        k=pop(t,f+.05,.28,2.2)
        if k>0: x,yy=hd(t); shine(c,x,yy-30,230*k,.75*(.85+.15*math.sin(t*25))); c.save(); c.translate(x,yy-36); c.scale(k*.62,k*.62); c.drawCircle(0,-18,44,stroke(INK,12)); c.drawCircle(0,-18,44,fill('ffe86a')); R(c,-20,20,40,30,8,'b9bcd0',8); c.drawCircle(-14,-32,11,fill('ffffff',.9)); c.restore()
    s.prop(bulb,'front'); a=s.project(-.6,2.1,1.1); s.cam(0,a[0]+190,a[1]+10,1.1); s.cam(0,a[0]+20,a[1]-20,1.5,dur=D)
@shot('B02','b01:no-0.12')
def _(s):   # no fans. (off goes the fan)
    s.plate('aft_nroom',blur=2); D=s.dur; k=.20; y=s.actor('tum',(-.35,1.75,0),yaw=30,emo='determined',order=2); y.do(-1,dur=.01,R=(4,-12,20,'flat',0),L=(6,-20,10,'fist',0)); y.do(k-.14,dur=.12,lean=-6); y.do(k,dur=.10,lean=20,R=(8,-6,44,'flat',0)); y.do(k+.3,dur=.25,lean=0,pose='hips',emo='smug'); v=lambda t:max(0,t-k); fan3(s,lambda t:(.35+2.6*v(t),1.8,.02+1.7*v(t)-3.4*v(t)**2 if v(t)<.5 else .02,300*v(t)),-50,lambda t:.1,'mid',.95,0,lambda t:0); s.sfx(k,'thump',1); s.sfx(k,'whoosh_fast',0); s.sfx(k+.50,'doorcrash',-5); a=s.project(.1,1.8,.95); s.cam(0,a[0]-20,a[1],1.4); s.cam(0,a[0]+20,a[1],1.55,dur=D)
@shot('B03','b01:peppers-0.24')
def _(s):   # no peppers. (flick)
    s.plate('aft_nface',blur=5); D=s.dur; W0=s.T; k=W0('b01:peppers')+.10; y=s.actor('tum',(-.72,2.02,0),yaw=4,emo='disgust',sit=.55,order=2); y.do(-1,dur=.01,R=(8,0,32,'pinch',0),look=(-.5,-.2)); y.do(k-.02,dur=.10,ease='out',R=(30,10,22,'open',0)); y.do(k+.12,dur=.15,emo='smug',look=(0,0))
    def f(c,t):
        x,yy=y.bone('wrR',min(t,k),(2,0,10))[1:3]; u=max(0,t-k)/.5; c.save(); c.translate(x-12-900*u,yy-30-420*u+900*u*u); c.rotate(-700*u-70); pepper(c,2.6); c.restore()
    s.prop(f,'front'); s.sfx(k,'boing',-8); s.sfx(k+.4,'clang',-11); p=y.bone('head',0,(0,-6,20))[1:]; s.cam(0,p[0]-60,p[1]+20,1.45); s.cam(0,p[0]-40,p[1]+10,1.6,dur=D)
@shot('B04','b01:just-0.08')
def _(s):   # pure rhythm: lids, foot, metronome
    s.plate('aft_nface',blur=6); D=s.dur; W0=s.T; y=s.actor('tum',(-.72,2.02,0),yaw=0,emo='smug',sit=.55,order=2); y.do(-1,dur=.01,lid=.15,pose='lap'); K=dtap(s,y,.10,D+.2,.46,-5); y.wob(0,D,'hroll',5,1/.46/1.); y.wob(0,D,'bob',1.2,1/.46); E=lambda t:y.bone('head',t,(0,2,24))[1:3]
    def rings(c,t):
        for i,k in enumerate(K):
            u=(t-k)/.6
            if 0<u<1: x,yy=E(t); c.drawCircle(x,yy,150+330*u,stroke(('ffd23f','ff8fb8')[i%2],34*(1-u),.95*(1-u)))
    s.prop(rings,'back'); [s.sfx(.10+.46*i,'phone_typing',5) for i in range(int(D/.46)+1)]
    def met(c,t):
        c.save(); c.translate(1500,820); c.scale(1.1,1.1); q=poly([(-70,-300),(70,-300),(150,120),(-150,120)]); c.drawPath(q,stroke(INK,16)); c.drawPath(q,fill('b5713a')); q=poly([(-46,-262),(46,-262),(96,70),(-96,70)]); c.drawPath(q,stroke(INK,8)); c.drawPath(q,fill('fff3df')); a=30*math.sin((t-.10)/.46*3.1416); c.save(); c.translate(0,60); c.rotate(a); c.drawPath(poly([(0,0),(0,-380)],False),stroke(INK,16)); c.drawPath(poly([(0,0),(0,-380)],False),stroke('d8deee',7)); R(c,-30,-290,60,50,10,'ff6b5a',9); c.restore(); R(c,-170,70,340,60,14,'8a4f28',14); c.restore()
    s.prop(met,'screen'); p=y.bone('head',0,(0,-3,20))[1:]; s.cam(0,p[0]+120,p[1]-10,1.55); s.cam(0,p[0]+120,p[1]-10,1.8,dur=D)
@shot('B05','b02-0.12')
def _(s):   # Nadia scrolls
    D=s.dur; W0=s.T; y,n=pair(s,'neutral'); y.do(-1,dur=.01,look=(0,.1)); sc=lambda t:n.bone('wrR',t,(0,-4,8)); [n.do(.5+.55*i,dur=.14,L=(-2,-8-5*(i%2),30,'point',0)) for i in range(int(D/.55))]; n.do(W0('b02:scrolling')+.2,dur=.2,emo='smug',hpitch=14,look=(0,-.7)); nglow(s,n); s.sfx(0,'cicadas_evening',-9); [s.sfx(.5+.55*i,'phone_typing',-7) for i in range(int(D/.55))]; a=s.project(-.45,2.07,1.02); s.cam(0,a[0]+60,a[1]+20,1.25); s.cam(0,a[0]+110,a[1]-10,1.75,dur=D)
@shot('B06','b02:you-0.10')
def _(s):   # and you, next to her
    D=s.dur; W0=s.T; y,n=pair(s,'smug'); nglow(s,n); K=dtap(s,y,W0('b02:blinking')-.1,D+.3,.56,-4); pk_=lambda t:y.bone('head',t,(-10,24,16))[1:3]; coinpop(s,pk_,[k+.05 for k in K],r=18,up=120); y.wob(0,D,'hroll',3,1.8); a=s.project(-.45,2.07,1.02); s.cam(0,a[0]+10,a[1]-10,1.75); s.cam(0,a[0]-50,a[1]-20,2.1,dur=D)
@shot('B07','b02:rapid-0.08')
def _(s):   # double-tap, double-tap
    s.plate('aft_nface',blur=10); D=s.dur; y=s.actor('tum',(-.72,2.02,0),yaw=0,emo='smug',sit=.55,order=2); y.do(-1,dur=.01,lid=.1); K=dtap(s,y,.05,D+.3,.46,-3); y.wob(0,D,'hroll',3,2.17); p=y.bone('head',0,(0,2,20))[1:]; coinpop(s,lambda t:(p[0]+(190 if int(t*9)%2 else -190),p[1]-60),[k+.05 for k in K],r=24,up=150); s.cam(0,p[0],p[1],2.5); s.cam(0,p[0],p[1],3.1,dur=D)
@shot('B08','b03-0.10')
def _(s):   # ten dollars every three seconds
    D=s.dur; W0=s.T; a=W0('b03:ten'); b=W0('b03:three'); fn=lambda t:310+10*smooth((t-a)/.5)+10*smooth((t-b)/.5)
    def f(c,t):
        scr_count(fn)(c,t); u=((t-a)/max(.5,b-a))%1; c.drawCircle(0,245,64,fill('ffffff',.25)); c.drawArc(sk.Rect.MakeLTRB(-64,181,64,309),-90,360*u,False,stroke('ffd23f',16)); txt(c,'3s',0,264,54)
        for k in(a,b):
            v=(t-k)/.9
            if 0<v<1: txt(c,'+$10',0,170-60*v,76,'b9ffcf',.5,1,1-v*v)
    cph(s,'aft_nface',f,k=1.,ang=-6,zoom=((0,0,1.05,0,0),(a-.05,.25,1.3,0,-20),(b-.05,.25,1.42,0,-20))); [(s.sfx(k+.05,'coin_ding',1),s.shake(k+.05,5,.2)) for k in(a,b)]; [s.sfx(a+.05*i,'clink',-12) for i in range(8)]; s.cam(0,.5,.5,1.3)
@shot('B09','b03:without-0.10')
def _(s):   # not one drop of sweat
    D=s.dur; W0=s.T; y,n=pair(s,'smug','bored'); nglow(s,n); w=W0('b03:sweat'); y.do(-1,dur=.01,lean=-8,R=(-4,0,26,'flat',0),look=(-.4,-.3)); [y.do(.05+.24*i,dur=.12,R=(-4+5*(i%2),0,26,'flat',0)) for i in range(4)]; y.do(w-.1,dur=.2,ease='back',R=(20,34,-10,'flat',0),L=(20,34,-10,'flat',0),lean=-14,emo='grin',look=(0,0)); n.do(w,dur=.2,hyaw=-26,look=(-.8,0),emo='dry',hpitch=0); dtap(s,y,.05,D,.52,-8); a=s.project(-.5,2.07,1.06); s.sfx(w,'magic_shimmer',-7); s.cam(0,a[0]-30,a[1]-20,2.0); s.cam(0,a[0],a[1]-20,1.7,dur=D)
