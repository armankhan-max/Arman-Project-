import sys; sys.path.insert(0,'/root/cartoon/films/glass2/shots')
from _pp import *
def gcross(s,**k): pass
XY=(2117,735)
@shot('D01','d01-0.14')
def _(s):   # the red dot
    s.plate('rest_mirw'); s.mir=True; W0=s.T; ca=W0('d01:catch')-.1; ti=W0('d01:tiny'); bl=W0('d01:blinking'); D=s.dur
    y=s.actor('tum',(0,1.10,0),yaw=180,emo='bored',gl=1,order=3); y.do(-1,dur=.01,lean=14); y.do(ca,emo='curious',dur=.2,look=(.5,0)); y.do(ti,emo='shock',dur=.2,look=(.8,0)); y.do(bl,emo='scared',dur=.3)
    c=s.actor('chloe',(-.42,.62,0),yaw=160,emo='angry',pink=.5,order=1); a=s.actor('sienna',(.42,.66,0),yaw=200,emo='angry',order=2)
    for g,o in((c,((-8,4,-6),(-4,8,-12))),(a,((8,4,-6),(4,8,-12)))): g.do(-1,dur=.01,lean=22,R=(4,-4,40,'flat',0),L=(4,-4,40,'flat',0)); g.wob(0,D,'lean',2,2.4); g.wob(0,D,'sway',.7,11); g.wob(0,D,'hroll',3,2.9)
    on=lambda t:((t-ti+.02)*1.9)%1<.62; b=bree(s,(1.62,.10,0),yaw=172,emo='grin',order=0); b.do(-1,dur=.01,R=(33,-3,20,'grip',0),poleR=(1,-.7,0)); b.hold(-1,'R',phonep(1.7,rec=lambda:on(s.now))); b.laugh(0,D,.7); fz=min(D-.02,bl+.9)
    def dot(k,t):
        if PHM[1] is None: return
        inv=sk.Matrix(); k.getTotalMatrix().invert(inv); q_=inv.mapXY(PHM[1].x(),PHM[1].y()); x,yy=q_.x(),q_.y(); z=s.camat(t)[2]; a_=smooth((t-ca)/.3)*(1. if on(t) else .12); r=24*z
        k.drawCircle(x,yy,r*4.2,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,yy),r*4.2,[sk.Color(255,40,60,int(200*a_)),sk.Color(255,30,50,0)],[0,1]))); g=smooth((t-D+.42)/.40)
        if g>0 or on(t): k.drawCircle(x,yy,6*z+2400*g**2.2,fill('ff2f45',1 if g>0 else a_)); (k.drawCircle(x-2*z,yy-2*z,1.7*z,fill('ffffff',.9)) if g<=0 else None)
    s.prop(lambda k,t:PHM.__setitem__(1,PHM[0]),'mirror'); s.prop(dot,'screen'); s.sfx(ca,'heartbeat',2); [s.sfx(ti+i/1.9,'pop',-7) for i in range(int((D-ti)*1.9))]; s.sfx(D-.45,'timewarp',2)
    x,yy=XY; s.cam(0,.50,.42,1.06); s.cam(.05,.56,.44,1.14,dur=ca); s.cam(ca+.05,x,yy,2.2,dur=ti-ca+.3); s.cam(ti+.4,x,yy,3.9,dur=D-ti-.4)
@shot('D02','d02-0.18')
def _(s):   # sixteen → eight
    s.plate('old_wide'); W0=s.T; k=W0('d02:sixteen')-.1; e=W0('d03:eight'); D=s.dur
    y=s.actor('tum',(.2,.95,0),yaw=0,emo='scared',gl=1,look=(0,0)); z=s.actor('tum8',(.2,.95,0),yaw=0,emo='scared',look=(0,-.2)); r0=.98/.70; d=.95; z.tr['alpha'].v0=0
    f=lambda t:smooth((t-k)/d)
    def sc(c,t): u=f(t); w=1+.05*math.sin((t-k)*30)*(0<t-k<d); h=lerp(.98,.70,u)*w; y.scale=h/.98; z.scale=h/.70
    s.prop(sc,'back'); y.do(k+.35,dur=.22,alpha=0); z.do(k+.30,dur=.12,alpha=1); y.do(.2,dur=.3,R=(-8,-20,26,'open',0),L=(-8,-20,26,'open',0),look=(0,-.7)); z.do(-1,dur=.01,R=(-8,-20,26,'open',0),L=(-8,-20,26,'open',0),hpitch=8); z.do(k+1.0,dur=.3,look=(-.7,0),emo='worried'); z.do(e-.05,dur=.3,look=(.7,.1)); z.do(e+.6,dur=.3,pose='chest2',look=(0,0),emo='scared'); y.tremble(k,k+.5,2.); z.tremble(k+.3,k+1.,2.)
    def ring(c,t):
        for i in range(4):
            u=(t-k-.12*i)/.7
            if 0<u<1: x,yy,p=pk(s,.2,.95,.6); c.drawCircle(x,yy,p*1.9*(1-u),stroke('ffffff',9*(1-u)+2,.7*u))
        q=random.Random(3)
        for i in range(30): X=q.uniform(-3.5,3.5); Z=(q.uniform(0,3.4)-.10*t)%3.4; x,yy,p=pk(s,X+.15*math.sin(t*.7+i),q.uniform(-1.5,2),Z); c.drawCircle(x,yy,q.uniform(1.5,3.6),fill('fff0c0',.55+.3*math.sin(t*2+i)))
    s.prop(ring,'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ff2f45',1-smooth((t-.05)/.55))) if t<.7 else None,'screen'); s.sfx(k,'timewarp',4); s.sfx(k+d,'pop',0); s.sfx(e+.3,'crowd_murmur',-16)
    ap(s,0,.2,.95,1.25,2.35); ap(s,k,.2,.95,.95,2.15,dur=d); ap(s,k+d+.1,.15,1.2,1.12,1.32,dur=1.6)
@shot('D03','d04-0.16')
def _(s):   # screaming
    s.plate('old_wide'); D=s.dur; z=s.actor('tum8',(.35,1.35,0),yaw=0,emo='scared',look=(0,0),pose='chest2'); z.tremble(0,D,.7)
    for i,(X0,Y0,X1,Y1,sd,t0) in enumerate(((-.2,.6,-3.2,.0,3,0),(.8,.7,3.4,-.1,8,.05),(.3,-.7,-2.2,-1.3,12,.05),(1.1,1.5,4.2,.9,17,0),(-.6,1.6,-3.6,1.1,22,0),(.2,-1.2,2.4,-1.8,31,.05),(-1.2,.2,-4.0,-.5,40,.0),(-3.4,1.3,.0,1.0,44,.0))):
        a=s.actor(f'k{sd}',(X0,Y0,0),cast=crowd_look(sd),scale=.74,seed=sd,yaw=90 if X1>X0 else -90,emo='scared',look=(0,0)); a.mcap=.42; a.walk(t0-.2,t0+1.9,(X1,Y1,0),run=True); a.do(-1,dur=.01,mopen=.42,mw=.8); a.do(0,dur=.1,R=(14,40,6,'open',0),L=(14,40,6,'open',0)); a.wob(0,D,'wristR',18,5); a.wob(0,D,'wristL',18,5,1); sweatp(s,a,0,D,sd,.2)
    s.sfx(0,'kidscream',3); s.sfx(0,'kidsrun',4); s.shake(0,12,1.4); ap(s,0,.1,.8,.95,1.12); ap(s,.02,.2,1.0,.92,1.28,dur=D)
def quad(c,pts3,s,fn,w=94,h=22,shade=0.):
    """draw a flat drawing (cm, centred, 2w × 2h) onto four world corners (TL TR BR BL)"""
    dst=[s.project(*p) for p in pts3]; m=sk.Matrix()
    if not m.setPolyToPoly([sk.Point(-w,-h),sk.Point(w,-h),sk.Point(w,h),sk.Point(-w,h)],[sk.Point(*d) for d in dst]): return
    c.save(); c.concat(m); fn(c); c.restore()
    if shade: c.drawPath(poly(dst),fill(INK,shade))
@shot('D04','d05-0.18')
def _(s):   # the door
    s.plate('old_low'); W0=s.T; k=.34; ri=W0('d05:ripped')-.05; hi=W0('d05:hinges'); fe=W0('d05:feet'); D=s.dur; X0,Y0,L_,H_=-.62,.62,1.88,.44
    z=s.actor('tum8',(.42,1.42,0),yaw=-10,emo='shock',look=(-.2,-.8)); z.do(-1,dur=.01,R=(12,-4,26,'claw',0),L=(12,-4,26,'claw',0)); z.do(k,dur=.08,lift=.05,sh=9); z.do(k+.09,dur=.12,ease='grav',lift=0); z.do(k+.3,emo='scared',dur=.2); z.do(fe-.5,dur=.35,R=(-7,-14,28,'open',0),L=(-7,-14,28,'open',0),hpitch=12); z.do(fe+.1,emo='hurt',dur=.3); z.tremble(k+.3,D,.6)
    def door(c,t):
        th=math.radians(84*(1-clamp(t/k)**2.2)) if t<k else 0; u=max(0,t-k); w=math.radians(9)*math.exp(-1.7*u)*math.sin(u*(15+13*u)) if t>k else 0
        def P_(l,h): 
            x=X0+l*math.cos(th); zz=l*math.sin(th)+.02+abs(w)*.18; return (x,Y0+H_*h*math.cos(w),zz+(H_*(h-.5)*math.sin(w)))
        g=[P_(0,1),P_(L_,1),P_(L_,0),P_(0,0)]
        sh=[s.project(a[0],a[1]-.02,.0) for a in g]; c.drawPath(poly(sh),fill(INK,.42,blur=7)); e=[s.project(*q) for q in(g[3],g[2])]; e+= [(e[1][0],e[1][1]+9),(e[0][0],e[0][1]+11)]; c.drawPath(poly(e),fill('235844')); c.drawPath(poly(e),stroke(INK,4)); quad(c,g,s,lockerdoor,shade=.20*math.sin(th))
        for i in range(3): dust(c,*pk(s,X0+.2+.7*i,Y0-.05)[:2],t-k,170,10,'ffe9c4',i+1)
        x,yy,p=pk(s,X0+.9,Y0,.05); chips(c,x,yy,t-k,1.3,12,('c9d2e4','ffd95a','56a884'),6)
        for j,X in enumerate((X0+.34,X0+.94,X0+1.54)):   # the hinges are still warm
            v=(t-ri-.12*j)
            if v>0: xx,y2,p=pk(s,X,Y0+.02,.04); PR.burst(c,xx,y2,v,r=p*.16,n=7,col='ffd95a'); [c.drawCircle(xx+math.sin(v*2+m)*8,y2-p*.24*((v*.6+m*.33)%1),p*.028*(1-((v*.6+m*.33)%1)),fill('ffffff',.6)) for m in range(3)]
    s.prop(door,'mid'); s.sfx(k,'clang',9); s.sfx(k,'thump',10); s.sfx(k,'dong_low',2); s.sfx(k+.08,'doorrattle',2); s.shake(k,44,.7); s.sfx(ri,'metalcreak',-6); [s.sfx(fe+.7*i,'heartbeat',0) for i in range(2)]
    ap(s,0,.35,.7,.60,1.2); ap(s,k,.35,.7,.45,1.35,dur=.12,ease='out'); ap(s,k+.5,.32,.80,.46,1.46,dur=ri-k); ap(s,fe-.75,.36,1.42,.60,1.42,dur=.9)
@shot('D05','d06-0.20')
def _(s):   # the friend
    s.plate('old_wide'); W0=s.T; ba=W0('d06:backing')-.1; te=W0('d06:tears'); tr=W0('d06:terrified')-.1; D=s.dur
    f=s.actor('friend',(-.15,.75,0),yaw=22,emo='scared',look=(.4,0),pose='chest2'); f.do(ba-.2,dur=D-ba+.1,ease='smooth',at=(-1.25,1.75,0)); f.wob(ba,D-.2,'fRf',11,1.7); f.wob(ba,D-.2,'fLf',11,1.7,3.14); f.wob(ba,D-.2,'fRu',5,1.7,1.5); f.wob(ba,D-.2,'fLu',5,1.7,4.6); f.do(ba-.2,dur=.3,fRu=3,fLu=3,lean=-7); f.do(te-.25,emo='cry',dur=.25); f.sob(te-.2,D,1.2); f.do(tr,dur=.25,L=(6,-4,36,'open',-60),R=(6,-8,36,'open',60),emo='cry',eye=1.15); f.shake(tr+.1,3,12)
    z=s.actor('tum8',(.62,-.55,0),yaw=205,emo='hurt',look=(0,0),order=99); z.do(ba+.3,dur=.4,L=(-2,2,42,'open',0),lean=9); z.do(tr,dur=.35,L=(2,-14,34,'open',0)); z.do(tr+.5,dur=.4,L=(5,-40,8,'relax',0),slump=.8,hpitch=12,lean=2); drips(s,[bpx(f,'head',(-8,-12,22)),bpx(f,'head',(8,-12,22))],te,D,.28,floor=lambda x,p:pk(s,-.9,1.3,0)[1],r=.012)
    s.sfx(ba,'footsteps_walk',-10); s.sfx(te,'sad_hit',-6); ap(s,0,.10,.7,.92,2.35); ap(s,ba,-.40,1.2,.88,2.1,dur=D-ba)
def monster(c,k,t):
    """her shadow, seen the way they see her: horns, claws, teeth of light (floor cm, grows along +y)"""
    if k<=.01: return
    wv=lambda a:3*math.sin(t*5+a); c.scale(1,k); b=spline([(-16,0),(-22,60),(-40,120),(-66,150+wv(1)),(-96,132),(-112,170+wv(2)),(-92,176),(-96,206+wv(3)),(-76,186),(-66,214),(-54,182),(-36,190),(-30,214),(-44,262+wv(4)),(-20,238),(0,246),(20,238),(44,262+wv(5)),(30,214),(36,190),(54,182),(66,214),(76,186),(96,206+wv(6)),(92,176),(112,170+wv(7)),(96,132),(66,150),(40,120),(22,60),(16,0)],True,.12)
    c.drawPath(b,fill('2a1450',.62,blur=2)); [c.drawPath(poly([(g*6,216),(g*20,228),(g*18,214)]),fill('ffd98a',.9*smooth((k-.8)/.2))) for g in(-1,1)]; c.drawPath(poly([(-18,204),(-12,196),(-6,204),(0,196),(6,204),(12,196),(18,204)],False),stroke('ffd98a',2.6,.9*smooth((k-.8)/.2)))
@shot('D06','d07-0.20')
def _(s):   # out the side door
    s.plate('old_exit'); W0=s.T; p0=W0('d07:pulling')-.15; ex=W0('d07:exit'); ev=W0('d07:everyone')-.1; st=W0('d07:stares')-.1; mo=W0('d07:monster')-.45; D=s.dur
    m=s.actor('mom',(1.55,.15,0),yaw=150,emo='worried',look=(-.2,0)); z=s.actor('tum8',(.95,-.02,0),yaw=120,emo='scared',look=(0,0)); m.walk(p0,ex+.7,(3.75,.22,0),stride=.42,turn=20); z.walk(p0+.12,ex+.85,(3.10,.02,0),stride=.30,turn=20); z.do(p0,dur=.2,lean=-6); z.do(ex+.7,dur=.3,look=(0,0),emo='hurt',lean=0,hyaw=0)
    hand=lambda t:(lerp(m.pos.at(t)[0],z.pos.at(t)[0],.5),lerp(m.pos.at(t)[1],z.pos.at(t)[1],.5)-.02,.66); m.touch(-1,'L',hand,.01,'grip'); z.touch(-1,'L',hand,.01,'grip'); m.do(ex+1.,dur=.3,emo='ashamed',look=(.3,-.2)); z.do(mo,emo='cry',dur=.3,slump=.5); z.sob(mo,D,1.); 
    for i,(X,Y,sd) in enumerate(((1.7,1.15,3),(2.5,1.25,8),(3.4,1.35,12),(1.6,-.95,17),(2.7,-1.10,22),(3.7,-1.2,31),(4.2,1.45,44))):
        a=s.actor(f'k{sd}',(X,Y,0),cast=crowd_look(sd),scale=.74,seed=sd,yaw=42 if Y>0 else -42,emo='scared' if i%2 else 'shock',look=(0,0)); a.do(ev+.05*i,dur=.3,emo='frozen' if i%3==0 else 'disgust',lean=-6); a.do(st+.06*i,dur=.3,L=(4,-6,36,'point',0) if Y>0 else (-4,-20,20,'relax',0),R=(4,-6,36,'point',0) if Y<0 else (5,-43,5,'relax',0)); a.wob(0,D,'sway',.6,1.1,i)
    def sh(c,t):
        X=z.pos.at(t); k=smooth((t-ev)/.9)*.55+.45*back(clamp((t-mo)/.5)); M=floorM(s,X[0]-.02,X[1],90); c.save(); c.concat(M); c.scale(.80,.86); monster(c,k,t); c.restore()
    s.prop(sh,'back')
    def fg(c,t):   # backs of the heads in front of us
        a=smooth((t-st)/.5)
        for i,(x,r,ph) in enumerate(((250,210,0),(2070,220,2))): y0=PH+110-250*a+6*math.sin(t*1.6+ph); c.drawCircle(x,y0,r,fill('3a1f63',.96)); c.drawRoundRect(sk.Rect.MakeXYWH(x-r*1.25,y0+r*.82,r*2.5,700),r*.6,r*.6,fill('3a1f63',.96))
    s.prop(fg,'front'); s.sfx(p0,'footsteps_walk',-7); s.sfx(ev,'crowd_murmur',-8); s.sfx(mo,'dong_low',0); s.sfx(mo+.1,'heartbeat',3)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1100,[sk.Color(40,16,90,0),sk.Color(40,16,90,0),sk.Color(40,16,90,int(170*smooth((t-ev)/2.)))],[0,.45,1]))),'screen'); s.fade(D-.30,D-.02,0,1,'fff6dc'); ap(s,0,1.6,.1,.85,1.45); ap(s,.1,3.2,.1,.95,1.75,dur=ex+.6); ap(s,ev,3.0,.0,.50,1.32,dur=1.4); ap(s,mo,2.9,.0,.42,1.42,dur=1.2)
