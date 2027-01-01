import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def duo(s,x=4.1,emo='happy',nemo='happy',yt=14,yn=-14,plate='town_long',blur=2.5,dy=.0,**k):
    """the two of them on the pavement, coming towards us. Tum left, Nadia right"""
    s.plate(plate,blur=blur); y=s.actor('tum',(x,1.62+dy,0),yaw=yt,emo=emo,pack=1,order=2); n=nad(s,(x-.12,2.42+dy,0),yaw=yn,emo=nemo,pack=1,order=1); return y,n
def hx(s,x,Y,Z=1.25): return s.project(x,Y,Z)
@shot('B01','b01-0.10')
def _(s):   # golden street, two girls on their way
    s.plate('town_long'); D=s.dur; y=s.actor('tum',(-3.2,1.75,0),yaw=0,emo='happy',pack=1,order=2); n=nad(s,(-3.3,2.55,0),emo='happy',pack=1,order=1); y.walk(-.3,D+.3,(.6,1.70,0)); n.walk(-.25,D+.3,(.5,2.50,0)); n.do(.5,dur=.4,hyaw=-20,look=(-.5,0)); y.do(.8,dur=.3,hyaw=14,look=(.4,0)); fallleaves(s,16,3); s.sfx(0,'birds_day',-6); s.sfx(.1,'footsteps_walk',-4); s.cam(0,.44,.46,1.06); s.cam(0,.475,.56,1.42,dur=D)
@shot('B02','b01:school-0.08')
def _(s):   # best friend: shoulder bump
    D=s.dur; W0=s.T; y,n=duo(s,3.7,'happy','grin',24,-26); walkcu(s,y); walkcu(s,n,1.,1.9); b=W0('b01:friend')+.05; n.do(b-.18,dur=.16,side=6,at=(3.58,2.50,0)); n.do(b,dur=.10,ease='out',side=-9,at=(3.58,2.20,0)); y.do(b+.05,dur=.12,ease='out',side=-9,at=(3.7,1.50,0),emo='laugh'); y.do(b+.3,dur=.35,side=0,at=(3.7,1.62,0)); n.do(b+.3,dur=.35,side=0,at=(3.58,2.42,0)); s.sfx(b+.03,'thump',-10); fallleaves(s,8,5); s.sfx(0,'footsteps_walk',-5); a=hx(s,3.7,2.0,1.18); s.cam(0,a[0],a[1]+30,1.15); s.cam(0,a[0],a[1],1.32,dur=D)
@shot('B03','b02-0.08')
def _(s):   # bzz. every three seconds.
    D=s.dur; W0=s.T; k=W0('b02:every')+.1; y,n=duo(s,3.9,'smug','curious',10,-20); walkcu(s,y); walkcu(s,n); y.blink(k-.15,'RL',.06,.05,.08); y.do(k,dur=.01,bulge=.5); y.wob(k,k+.45,'bulge',.3,14); n.do(k+.15,dur=.2,look=(-.9,-.6),hpitch=6,hyaw=-16,emo='suspicious'); y.do(k+.3,dur=.2,look=(-.3,.2),emo='happy',blush=.3); pp=pockp(y); buzzl(s,pp,k,k+.5,90,'front'); ding(s,k,-2); k2=W0('b02:seconds')+.15; y.blink(k2-.15,'RL',.06,.05,.08); ding(s,k2,-2); buzzl(s,pp,k2,k2+.5,90,'front'); fallleaves(s,8,9); s.sfx(0,'footsteps_walk',-5); a=hx(s,3.9,2.0,1.1); s.cam(0,a[0],a[1]+10,1.12); s.cam(0,a[0]-50,a[1]+40,1.35,dur=D)
@shot('B04','b02:phone-0.10')
def _(s):   # the pocket glows
    D=s.dur; W0=s.T; k=W0('b02:buzzes'); y,n=duo(s,4.6,'happy','curious',8,-20,blur=6); n.do(-1,dur=.01,alpha=0); walkcu(s,y,.8); pq=pockp(y); pp=pq(0); y.do(-1,dur=.01,bulge=.7); y.wob(k,k+.5,'bulge',.5,15); y.wob(k,k+.5,'sway',.6,17); ding(s,k,3); buzzl(s,pq,k,k+.5,150,'front'); s.prop(lambda c,t:shine(c,*pq(t),170,.75*smooth((t-k)/.08)*(.7+.3*math.sin(t*20)),(200,180,255)),'front'); coinpop(s,lambda t:pp,[k+.05,k+.45],r=22,up=170); s.cam(0,pp[0]+20,pp[1]-60,2.1); s.cam(0,pp[0]+10,pp[1]-30,2.6,dur=D)
@shot('B05','b03-0.10')
def _(s):   # okay, who are you texting?
    D=s.dur; W0=s.T; y,n=duo(s,4.1,'smug','suspicious',26,-34); walkcu(s,y,.8); walkcu(s,n,.8); n.do(-1,dur=.01,look='tum',hyaw=-10); n.do(.1,dur=.25,lean=12,side=-4,browd=8); n.do(W0('b03:who'),dur=.2,emo='curious',L=(6,-6,36,'point',0),hroll=8); y.do(.5,dur=.25,look=(-.6,.1),emo='happy'); y.do(W0('b03:texting'),dur=.2,look=(.6,0),emo='smug'); s.sfx(0,'footsteps_walk',-6); a=hx(s,4.1,2.15,1.22); s.cam(0,a[0],a[1],1.15); s.cam(0,a[0]+40,a[1]-10,1.38,dur=D); fallleaves(s,7,11)
@shot('B06','b04-0.06')
def _(s):   # she grabs the sleeve
    D=s.dur; W0=s.T; g=W0('b04:grabbing')+.02; y,n=duo(s,4.3,'happy','determined',18,-52); n.order=3; n.do(-1,dur=.01,look='tum'); n.do(.15,dur=.25,lean=12,emo='suspicious',hpitch=6); n.nod(.5,2,6); y.do(.35,dur=.25,hyaw=-14,look=(-.7,.3)); y.blink(.9); el=lambda t:y.bone('elL',t,(2,-4,6)); n.touch(g-.12,'R',el,.16,'grip'); n.do(g,dur=.14,ease='back',lean=10,side=5); y.do(g+.05,dur=.13,ease='out',side=9,sway=3,emo='shock',mopen=0,hroll=-9); y.do(g+.05,dur=.2,look='nadia',hyaw=12); y.do(g+.4,dur=.3,side=4,emo='nervous',sweat=0); s.sfx(g,'sigh_cloth',3); s.sfx(g,'whoosh_soft',-8); s.sfx(g+.08,'shoe_squeak',-5); a=y.bone('elL',0)[1:]; s.cam(0,a[0]+10,a[1]-70,1.55); s.cam(g-.05,a[0]+20,a[1]-90,1.95,dur=.25); s.cam(g+.25,a[0],a[1]-120,1.75,dur=D-g)
@shot('B07','b05-0.10')
def _(s):   # nobody is that popular
    D=s.dur; W0=s.T; y,n=duo(s,4.3,'dry','dry',20,-22,blur=7); y.do(-1,dur=.01,at=(4.9,1.15,0),yaw=70,hyaw=20); n.do(-1,dur=.01,look='tum',R=(8,-28,20,'fist',0)); n.do(W0('b05:nobody'),dur=.18,emo='suspicious',lean=10,L=(14,0,26,'flat',-20)); n.do(W0('b05:popular'),dur=.2,emo='dry',hroll=8,L=(18,-8,22,'open',-30)); n.do(W0('b05:seven'),dur=.15,L=(12,8,30,'point',0),R=(6,-30,22,'fist',0),lean=14); n.do(W0('b05:morning')+.2,dur=.25,emo='bored'); p=n.bone('head',0,(0,-6,18))[1:]; s.cam(0,p[0]-60,p[1]+20,1.45); s.cam(0,p[0]-30,p[1]+10,1.85,dur=D); s.shake(W0('b05:seven'),4,.2)
@shot('B08','b06-0.14')
def _(s):   # not texting. both fingers at her own face.
    D=s.dur; W0=s.T; q=W0('b07:pointing')-.05; f=W0('b07:face'); y,n=duo(s,4.6,'grin','curious',0,-60,blur=7); n.do(-1,dur=.01,at=(4.5,2.95,0),look='tum'); y.do(-1,dur=.01,look='nadia',hyaw=14); y.do(W0('b06:not'),dur=.15,hyaw=-10); y.do(W0('b06:not')+.16,dur=.16,hyaw=20); y.do(W0('b07')+.1,dur=.3,emo='grin',mopen=.25,look=(0,0),hyaw=0,lean=6); y.touch(q,'R',lambda t:y.bone('head',t,(-29-3*abs(math.sin(t*9)),-9,20)),.22,'point',0); y.touch(q+.06,'L',lambda t:y.bone('head',t,(29+3*abs(math.sin(t*9)),-9,20)),.22,'point',0); y.do(q+.1,dur=.2,ease='back',hroll=7,browh=6); s.sfx(q+.1,'pop',-4); s.sfx(f,'magic_shimmer',-10); p=y.bone('head',0,(0,-6,18))[1:]; s.cam(0,p[0]+30,p[1]+20,1.35); s.cam(q,p[0],p[1],1.95,dur=.6); s.cam(q+.65,p[0],p[1],2.1,dur=D,ease='lin')
@shot('B09','b08-0.20')
def _(s):   # I'm blinking.
    D=s.dur; W0=s.T; b=W0('b08.end')-.02; y,n=duo(s,4.6,'smug','curious',0,-60,blur=12); n.do(-1,dur=.01,alpha=0); y.do(-1,dur=.01,hroll=5); y.blink(b,'RL',.07,.07,.10); y.do(b+.2,dur=.15,emo='grin',mopen=.2); ding(s,b+.12,3); p=y.bone('head',0,(0,-3,20))[1:]; coinpop(s,lambda t:(p[0]+150,p[1]-60),[b+.12],r=34,up=120); s.cam(0,p[0],p[1],3.0); s.cam(0,p[0],p[1],3.5,dur=D,ease='lin')
@shot('B10','b09-0.12')
def _(s):   # Nadia stops dead
    s.plate('town_side',blur=1.2); D=s.dur; W0=s.T; k=W0('b09:dead'); v=1.25; n=nad(s,(-1.9-.0,2.15,0),yaw=80,emo='happy',pack=1,order=1); y=s.actor('tum',(-1.0,1.95,0),yaw=80,emo='happy',pack=1,order=2); x1=-1.9+v*(k+.2); n.walk(-.2,k,(x1,2.15,0)); y.walk(-.2,k+.75,(-1.0+v*(k+.9),1.95,0),turn=-62); n.do(k-.06,dur=.10,ease='out',lean=-10,emo='shock',mopen=0,R=(14,-22,12,'open',0),L=(14,-22,12,'open',0)); n.do(k+.12,dur=.3,lean=0); y.do(k+.75,dur=.2,emo='smug',look='nadia'); s.sfx(0,'footsteps_walk',-4); s.sfx(k-.04,'record_scratch',-4); s.sfx(k-.02,'shoe_squeak',0); s.prop(lambda c,t:dust(c,*s.project(x1+.2,2.1,0),t-k,36,8),'mid'); fallleaves(s,12,4); a=s.project(-.9,2.1,1.0); b=s.project(x1+.55,2.1,1.05); s.cam(0,a[0]-40,a[1],2.1); s.cam(0,b[0],b[1],2.35,dur=k+.1); s.cam(k+.12,b[0],b[1],2.55,dur=.5); s.shake(k,7,.25)
@shot('B11','b09:watches-0.10')
def _(s):   # ten flutters, in a row
    D=s.dur; W0=s.T; f=W0('b09:flutter')-.25; y,n=duo(s,4.6,'smug','shock',0,-60,blur=12); n.do(-1,dur=.01,alpha=0); y.do(.0,dur=.3,eye=1.1); per=min(.17,(D-f-.1)/10); flutter(s,y,f,10,per,g=-7); y.do(f,dur=.2,browh=6,emo='happy'); y.wob(f,D,'hpitch',1.5,1/per/2); p=y.bone('head',0,(0,-3,20))[1:]; coinpop(s,lambda t:(p[0]+(170 if int(t*9)%2 else -170),p[1]-50),[f+i*per+.05 for i in range(10)],r=26,up=150); s.cam(0,p[0],p[1],2.6); s.cam(0,p[0],p[1],3.7,dur=D)
@shot('B12','b10-0.08')
def _(s):   # one, two, three ... ten
    D=s.dur; W0=s.T; K=[W0('b10:one'),W0('b10:two'),W0('b10:three'),W0('b10:ten')]; V=[1,2,3,10]
    def n(t):
        v=0.
        for k,x in zip(K,V): v=x if t>=k and x<10 else v
        if t>K[3]-.35: v=3+7*smooth((t-K[3]+.35)/.35)
        return v+.999*0
    f=scr_bank(n,-9,.95); s.sfx(.05,'whoosh_soft',-3); s.sfx(1.0,'coin_ding',-9); cph(s,'town_long',f,blur=14,k=.98,ang=-6,rise=0.,zoom=((0,0,1.0,0,0),(.3,1.9,1.16,0,-60),(K[0]-.05,.2,1.3,0,-130),(K[1]-.05,.15,1.42,0,-140),(K[2]-.05,.15,1.55,0,-150),(K[3]-.1,.2,1.95,0,-165)),follow=lambda t:(sum(5*math.sin((t-k)*60)*math.exp(-9*(t-k)) for k in K if t>k),0,0)); [ding(s,k,2+i) for i,k in enumerate(K)]; [s.sfx(K[3]-.32+.05*i,'coin_ding',-13+i) for i in range(6)]; s.shake(K[3],10,.35); s.prop(lambda c,t:PR.burst(c,985,560,t-K[3],r=480,n=18,col='fff3b0'),'screen'); s.cam(0,.46,.52,1.3); s.cam(0,.47,.50,1.5,dur=D)
@shot('B13','b11-0.12')
def _(s):   # her jaw drops. straight to the concrete.
    s.plate('town_long',blur=2.5); D=s.dur; W0=s.T; d=W0('b11:drops')-.05; l=W0('b11:concrete')-.12; n=nad(s,(1.9,2.15,0),yaw=-8,emo='shock',pack=1); n.do(-1,dur=.01,eye=1.15,mopen=0,mcap=0) if 0 else n.do(-1,dur=.01,eye=1.15,mopen=0); n.do(d,dur=.15,eye=1.3,browh=12,L=(12,-30,14,'open',0),R=(12,-30,14,'open',0)); gx,gy=s.project(2.02,2.15,0)
    def jaw(c,t):
        if t<d: return
        a=n.bone('head',t,(0,-8.8,24))[1:3]; q=n.bone('head',t,(10,-8.8,24))[1:3]; w=abs(q[0]-a[0])*1.15; u=clamp((t-d)/(l-d)); u=u*u if t<l else 1+.05*math.exp(-9*(t-l))*math.sin((t-l)*38); x0,y0=a; y1=lerp(y0+w*.7,gy-w*.16,u); wm=w*(1-.14*math.sin(u*math.pi)); p=sk.Path(); p.moveTo(x0-w,y0); p.cubicTo(x0-w*.9,lerp(y0,y1,.4),x0-wm*.85,lerp(y0,y1,.7),x0-w*.98,y1-w*.15); p.quadTo(x0-w*.95,y1+w*.42,x0,y1+w*.42); p.quadTo(x0+w*.95,y1+w*.42,x0+w*.98,y1-w*.15); p.cubicTo(x0+wm*.85,lerp(y0,y1,.7),x0+w*.9,lerp(y0,y1,.4),x0+w,y0); p.close(); k=w/34
        c.drawPath(p,stroke(INK,26*k)); c.drawPath(p,stroke('fdfcff',16*k)); c.drawPath(p,fill('7a1f3a')); c.save(); c.clipPath(p,True); c.drawRoundRect(sk.Rect.MakeXYWH(x0-w*.72,y0-w*.3,w*1.44,w*.50),8*k,8*k,fill('ffffff')); t_=sk.Path(); t_.moveTo(x0-w*.5,y0+w*.9); t_.cubicTo(x0-w*.45,lerp(y0,y1,.6),x0-w*.6,y1-w*.2,x0-w*.5,y1+w*.1); t_.quadTo(x0,y1+w*.5,x0+w*.5,y1+w*.1); t_.cubicTo(x0+w*.6,y1-w*.2,x0+w*.45,lerp(y0,y1,.6),x0+w*.5,y0+w*.9); t_.close(); c.drawPath(t_,fill('ff7f93')); c.drawPath(poly([(x0,y0+w*1.3),(x0,y1)],False),stroke('d9566f',3.5*k)); c.restore()
    s.prop(jaw,'front'); s.sfx(d,'slip_whistle',-6); s.sfx(l,'thump',5); s.sfx(l+.02,'crack2',-2); s.shake(l,16,.45); decal(s,2.02,2.15,lambda c,t:crackd(c,clamp((t-l)/.12),5,46,9,1.4) if t>l else None); s.prop(lambda c,t:dust(c,gx,gy,t-l,80,12),'front'); s.prop(lambda c,t:chips(c,gx,gy,t-l,1.1,14,('efe0c8','d9c8a8','ffffff')),'front')
    p=n.bone('head',0,(0,-6,18))[1:]; m=(p[1]+gy)/2; s.cam(0,p[0],p[1]+20,2.7); s.cam(d+.05,p[0],m+10,1.62,dur=l-d,ease='lin'); s.cam(l+.05,p[0],m+10,1.72,dur=D-l,ease='lin')
@shot('B14','b12-0.10')
def _(s):   # NO WAY
    D=s.dur; W0=s.T; y,n=duo(s,4.3,'nervous','wow',40,-44); n.order=3; y.do(-1,dur=.01,sweat=0); n.do(-1,dur=.01,at=(4.2,2.28,0),look='tum'); y.do(-1,dur=.01,look='nadia'); n.touch(.02,'R',lambda t:y.bone('shR',t,(4,-2,9)),.12,'grip'); n.touch(.02,'L',lambda t:y.bone('shL',t,(0,-2,9)),.12,'grip'); y.wob(.15,D,'lean',9,4.2); y.wob(.15,D,'hpitch',9,4.2,2.2); n.wob(.15,D,'lean',4,4.2,3.1); n.do(W0('b12:way'),dur=.15,emo='yell'); s.sfx(.15,'sigh_cloth',2); s.shake(W0('b12:no'),10,.4); a=hx(s,4.25,1.98,1.22); s.cam(0,a[0],a[1],1.5); s.cam(0,a[0],a[1]-10,1.72,dur=D)
CAR=(5.30,-.34,-.12+.60); CAR2=(4.98,-1.10,-.12+.60)
@shot('B15','b12:wait-0.10')
def _(s):   # a cherry-red convertible at the kerb; her head turns first
    s.plate('townc_car'); D=s.dur; W0=s.T; v=W0('b12:vintage')-.05; n=nad(s,(2.75,1.15,0),yaw=150,emo='wow',pack=1,layer=1); n.do(-1,dur=.01,R=(8,-28,16,'relax',0)); n.do(.0,dur=.3,yaw=-120); n.do(W0('b12:how'),dur=.25,yaw=-105,hyaw=14,L=(8,4,38,'point',0),emo='wow'); s.sfx(W0('b12:how'),'magic_shimmer',-2); cx,cy=s.project(3.4,-.3,.9)
    s.prop(lambda c,t:[PR.sparkle(c,*s.project(X,-.0,Z),52*max(0,math.sin((t*1.5+i*.37)%1*math.pi))**2,1,'ffffff') for i,(X,Z) in enumerate(((2.55,.60),(6.2,.95),(4.3,1.2),(3.3,.75)))],'front'); q=s.project(4.7,-.3,.6); s.cam(0,.62,.50,1.35); s.cam(.05,.50,.52,1.12,dur=D)
def drivers(s,temo='wow',nemo='yell'):
    """Nadia at the wheel, Tum beside her (nearer to us)"""
    n=nad(s,CAR2,yaw=62,emo=nemo,order=1,sit=.02,shadow=0,legs=0); y=s.actor('tum',CAR,yaw=58,emo=temo,order=2,sit=.02,shadow=0,legs=0); return y,n
@shot('B16','b12:convertible-0.06')
def _(s):   # she is already in it
    s.plate('townc_car'); D=s.dur; y,n=drivers(s,'shock','grin'); y.do(-1,dur=.01,alpha=0); n.do(-1,dur=.01,pose='holdboth',lift=.0); n.do(-1,dur=.01,R=(-5,-16,30,'grip',0),L=(5,-16,30,'grip',0)); n.jump(-.02,.22,.26); n.wob(.30,D,'hroll',7,2.2); n.wob(.3,D,'twist',10,2.2); s.sfx(.24,'seat_creak',0); s.sfx(.35,'car_pass',-8); p=s.project(4.75,-1.0,1.02); s.cam(0,p[0]+40,p[1]+20,1.9); s.cam(0,p[0]+60,p[1]+20,2.2,dur=D)
@shot('B17','b13-0.12')
def _(s):   # BLINK FASTER
    s.plate('townc_car'); D=s.dur; W0=s.T; f=W0('b13:blink'); y,n=drivers(s,'shock','yell'); n.do(-1,dur=.01,look='tum',hyaw=-10,R=(-5,-16,30,'grip',0),L=(5,-16,30,'grip',0)); n.do(.02,dur=.15,yaw=20,lean=10); y.do(-1,dur=.01,mopen=0,yaw=30,R=(8,-26,18,'open',0),L=(8,-26,18,'open',0)); y.do(f+.2,dur=.1,emo='determined'); flutter(s,y,f+.25,max(4,int((D-f-.3)/.15)),.15,g=-8); y.tremble(f+.2,D,.5); n.wob(.1,D,'bob',2,4); pp=lambda t:y.bone('head',t,(-4,34,10))[1:3]; coinpop(s,pp,[f+.3+i*.15 for i in range(8)],r=20,up=150); p=s.project(4.9,-.7,1.10); s.cam(0,p[0]+20,p[1]+20,1.9); s.cam(0,p[0]+20,p[1],2.35,dur=D)
@shot('B18',"b13:we're-0.06")
def _(s):   # past the school, in the wrong direction
    s.plate('front_wide',blur=1.); D=s.dur; n=nad(s,(-1.4,-.9,0),yaw=85,emo='laugh',pack=1,order=1); y=s.actor('tum',(-2.25,-1.0,0),yaw=85,emo='shock',pack=1,order=2); y.do(-1,dur=.01,mopen=0); v=2.15; n.walk(-.2,D+.2,(-1.4+v*(D+.4),-.9,0),run=True); y.walk(-.2,D+.2,(-2.25+v*(D+.4),-1.0,0),run=True); n.touch(-1,'R',lambda t:y.bone('wrL',t,(0,0,2)),.01,'grip'); y.do(-1,dur=.01,L=(10,-4,34,'open',0)); y.do(.3,dur=.2,emo='grin'); fallleaves(s,14,8); s.sfx(0,'footsteps_run',2); s.sfx(.25,'bell',-7); s.sfx(0,'whoosh_soft',-4); a=s.project(-1.2,-.95,1.0); b=s.project(-1.35+v*(D+.15),-.95,1.0); s.cam(0,a[0]+90,a[1]-60,1.75); s.cam(0,b[0]+60,b[1]-60,1.75,dur=D,ease='lin'); s.prop(lambda c,t:[dust(c,*s.project(-2.4+v*(j*.22+.2),-1.0,0),t-j*.22,34,6,'ffffff',j) for j in range(int(D/.22))],'mid')
