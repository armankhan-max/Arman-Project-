import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SIT=(-.80,2.04,0); BX=(.42,1.95); BH=.46
def sitt(s,**k): d=dict(yaw=18,emo='bored',sit=.55,order=2,fwd=40,flift=6); d.update(k); return s.actor('tum',SIT,**d)
def fanbox(s,on,layer='front',yaw=-72,ang=None,wob=0.,dz=None): box3(s,lambda t:(*BX,0,6),.52,.42,BH,layer); fan3(s,lambda t:(BX[0],BX[1],BH,wob*math.sin(t*50)*on(t)),yaw,on,layer,.60,0,ang)
@shot('E01','e01-0.14')
def _(s):   # the daydream pops and drops her back on the bed
    s.plate('aft_room'); D=s.dur; g=.34; y=sitt(s,emo='wow'); y.do(-1,dur=.01,lift=.9,R=(24,16,8,'open',0),L=(24,16,8,'open',0)); y.do(.02,dur=g,ease='lin',lift=0); y.do(g,dur=.08,squash=.16,crouch=.1); y.do(g+.10,dur=.4,ease='back',squash=0,crouch=0,R=(26,-16,4,'flat',0),L=(26,-16,4,'flat',0)); y.do(.72,dur=.3,pose='lap',emo='bored',lean=8); y.do(1.15,dur=.2,look=(.2,-.5),hpitch=8)
    s.fade(0,.22,1.,0,'ffffff'); s.sfx(0,'pop',3); s.sfx(g,'thump',1); s.sfx(g+.03,'seat_creak',-1); s.shake(g,8,.3); x,yy=s.project(-.8,2.0,1.25)
    def f(c,t): u=t/.55; [c.drawCircle(x+math.cos(a)*(120+420*u)*(1+.2*math.sin(a*5)),yy+math.sin(a)*(90+330*u),70*(1-u),fill('ffffff',.95*(1-u))) for a in np.linspace(0,6.1,12)] if u<1 else None
    s.prop(f,'front'); confetti(s,0) if 0 else None; p=s.project(-.8,2.04,.95); s.cam(0,p[0]+60,p[1]-30,1.55); s.cam(0,p[0]+40,p[1],1.9,dur=D)
@shot('E02','e02-0.10')
def _(s):   # the door flies open
    s.plate('aft_door'); D=s.dur; W0=s.T; k=W0('e02:storms')-.12; n=nad(s,(3.15,-.15,0),yaw=0,emo='determined',order=2); n.do(-1,dur=.01,R=(14,-12,18,'flat',0),L=(14,-12,18,'flat',0),lean=-4); n.walk(k-.75,k,(2.95,1.05,0)); n.walk(k,k+1.5,(1.35,.98,0)); n.walk(k+1.5,D+.2,(.45,.84,0)); n.do(-1,dur=.01,shsize=0); n.do(k-.7,dur=.01,yaw=-60); n.do(k+.45,dur=.1,shsize=1); n.do(k-.15,dur=.2,yaw=0); J=poly([(1030,100),(1500,100),(1500,1296),(1030,1296)]); n.clipp=lambda t:J if n.pos.at(t)[0]>2.34 else None
    bp=lambda t:(lambda p:(p[0]-.34,p[1]-.02,.47+.02*abs(math.sin(t*9)),94))(n.pos.at(t))
    op=s.prop; s.prop=lambda f,*a:op(lambda c,t:(c.save(),c.clipPath(J,True) if n.pos.at(t)[0]-.34>2.20 else None,f(c,t),c.restore()),*a); boxgrip(s,n,bp,.60,.44,.42,'front'); s.prop=op; s.sfx(k-.12,'doorcrash',0); s.sfx(k,'footsteps_run',-4); s.shake(k-.12,12,.35); s.fade(0,.01,0,0)
    a=s.project(2.3,1,1.0); b=s.project(1.1,.95,.95); s.cam(0,a[0],a[1],1.5); s.cam(k,a[0],a[1]+20,1.35,dur=.25,ease='out'); s.cam(k+.3,b[0],b[1],1.25,dur=D-k-.3)
@shot('E03','e02:giant-0.06')
def _(s):   # eyes left, eyes right: nobody saw the loot
    s.plate('aft_door',blur=9); D=s.dur; W0=s.T; r=W0('e02:robbing')-.15; n=nad(s,(1.15,.95,0),yaw=6,emo='suspicious',order=2); n.do(-1,dur=.01,R=(14,-12,18,'flat',0),L=(14,-12,18,'flat',0),crouch=.10,lean=8,look=(0,-.2)); [n.do(.35+.5*i,dur=.16,hyaw=g*30,look=(g*.9,0)) for i,g in enumerate((-1,1,-1,1)) if .35+.5*i<D-.3]; n.do(r,dur=.15,lid=.3,sh=5); walkcu(s,n,.7,1.5,D)
    bp=lambda t:(lambda b:(.72,.93,.50+b*.01,94))(math.sin(t*9)); boxgrip(s,n,bp,.62,.44,.42,'front')
    def cop(c,t):
        a=smooth((t-r)/.15)*(.5+.5*math.sin(t*12))
        if t>r: c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeLinear([(0,0),(1920,0)],[sk.Color(255,30,60,int(150*a)),sk.Color(0,0,0,0),sk.Color(40,80,255,int(150*(smooth((t-r)/.15)-a)))],[0,.5,1])))
        if t>r: X=960+760*math.sin((t-r)*2.6-1.2); c.drawOval(sk.Rect.MakeLTRB(X-420,100,X+420,1000),sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((X,550),430,[sk.Color(255,250,220,70),sk.Color(255,250,220,0)],[.5,1])))
    tint(s,'0a0f3c',lambda t:.42*smooth((t-r)/.2)); s.prop(cop,'screen'); s.sfx(.2,'footsteps_walk',-5); s.sfx(r,'heartbeat',-6); p=n.bone('head',0,(0,-12,20))[1:]; s.cam(0,p[0],p[1]+30,1.5); s.cam(0,p[0],p[1]+10,1.95,dur=D)
@shot('E04','e03-0.34')
def _(s):   # thump. move.
    s.plate('aft_room'); D=s.dur; W0=s.T; k=.16; m=W0('e03:move')-.02; y=sitt(s,emo='curious'); y.hold(-1,'R',phb(1.5)); y.do(-1,dur=.01,R=(7,-16,24,'grip',0),look=(.8,.2),hyaw=26); n=nad(s,(.40,2.42,0),yaw=-10,emo='determined',order=1); n.do(-1,dur=.01,R=(14,-14,18,'flat',0),L=(14,-14,18,'flat',0),lean=16); n.do(k+.05,dur=.2,lean=0,pose='hips',yaw=-46); n.do(m,dur=.12,emo='determined',lean=14,R=(28,2,14,'point',0)); box3(s,lambda t:(BX[0],BX[1],.55*(1-clamp(t/k)**2),6),.56,.44,BH,'front'); y.do(k,dur=.08,lift=.05,emo='shock',mopen=0); y.do(k+.1,dur=.1,lift=0); y.do(m+.06,dur=.16,lean=-8,emo='wow',mopen=0)
    s.sfx(k,'money_thud',2); s.sfx(k,'thump',2); s.shake(k,13,.35); p=s.project(-.2,2.04,.95); dust=s.project(BX[0],BX[1],0); s.prop(lambda c,t:[c.drawCircle(dust[0]+g*(150+260*min(1,(t-k)/.5)),dust[1]-12-20*i,(34-8*i)*(1-smooth((t-k)/.6)),fill('fbeed8',.9)) for g in(-1,1) for i in range(3)] if 0<t-k<.6 else None,'front'); s.cam(0,p[0],p[1],1.75); s.cam(0,p[0],p[1],1.95,dur=D)
@shot('E05','e04-0.10')
def _(s):   # yoink
    s.plate('aft_room'); D=s.dur; W0=s.T; k=W0('e04:snatching')+.02; y=sitt(s,emo='wow'); n=nad(s,(.06,2.42,0),yaw=-52,emo='determined',order=1); box3(s,lambda t:(BX[0]+.22,BX[1],0,6),.56,.44,BH,'front'); y.do(-1,dur=.01,R=(7,-16,24,'grip',0),L=(8,-10,26,'grip',0),look=(.8,.2),hyaw=26,mopen=0); pt=lambda t:y.bone('wrL',t,(0,0,8)); n.do(-1,dur=.01,pose='hips'); n.touch(k-.2,'R',pt,.18,'grip'); n.do(k-.2,dur=.18,lean=16); y.hold(-1,'L',phb(1.5)); y.hold(k,'L',None); n.hold(k,'R',phb(1.5)); n.touch(k+.03,'R',None,.22); n.do(k+.02,dur=.20,ease='back',R=(12,16,24,'grip',0),lean=-6,emo='smug',yaw=-20); y.do(k+.02,dur=.12,emo='shock',mopen=.2,L=(-14,-8,30,'claw',0)); y.do(k+.35,dur=.2,look=(.9,.5)); y.do(k+.7,dur=.25,pose='lap',emo='dry')
    s.sfx(k-.05,'whoosh_fast',0); s.sfx(k,'catch',0); p=s.project(-.38,2.1,1.02); s.cam(0,p[0],p[1],2.2); s.cam(0,p[0]+14,p[1]-6,2.45,dur=D)
@shot('E06','e05-0.14')
def _(s):   # I already figured it out
    s.plate('aft_rev',blur=7); D=s.dur; W0=s.T; n=nad(s,(.42,1.90,0),yaw=8,emo='smug',order=2); n.hold(-1,'R',phb(1.5)); n.do(-1,dur=.01,R=(10,-8,28,'grip',0),look=(-.3,-.5)); n.do(W0('e05:already'),dur=.2,look=(0,0),L=(4,2,24,'point',0),emo='determined',hroll=5); n.do(W0('e05:out'),dur=.2,ease='back',L=(24,4,20,'open',0),emo='grin'); walkcu(s,n,.3,1.2); p=n.bone('head',0,(0,-12,20))[1:]; s.cam(0,p[0],p[1]+40,1.5); s.cam(0,p[0],p[1]+30,1.72,dur=D)
@shot('E07','e05:hitting-0.10')
def _(s):   # three million, held right under our nose
    D=s.dur; W0=s.T; k=W0('e05:three')-.05; cph(s,'aft_rev',scr_bank(lambda t:8,-9,-5,k-.35,None,k+.45,3000000,2.2),k=1.0,ang=-5,rise=None,zoom=((0,0,1.5,0,90),(0,D,1.8,20,140,'out'))); s.sfx(.0,'whoosh_soft',-4); s.sfx(k+.45,'clang',-7); s.sfx(k,'coin_ding',-3); s.cam(0,.5,.5,1.3); s.cam(0,.5,.5,1.4,dur=D)
@shot('E08','e05:by-0.06')
def _(s):   # by friday
    s.plate('aft_rev',blur=8); D=s.dur; W0=s.T; f=W0('e05:friday'); n=nad(s,(.20,1.90,0),yaw=-6,emo='smug',order=2); n.do(-1,dur=.01,lean=10,hpitch=6); n.do(f-.05,dur=.16,emo='grin',hpitch=-3,hroll=-7); n.blink(f+.25,'L',.06,.12,.08); s.prop(lambda c,t:(lambda q:PR.sparkle(c,q[1]+40,q[2]-50,70*max(0,math.sin(clamp((t-f-.2)/.35)*3.14)),1,'fff3b0'))(n.bone('head',t,(8,2,24))) if t>f+.2 else None,'front'); s.sfx(f+.25,'magic_shimmer',-4); p=n.bone('head',0,(0,-5,20))[1:]; s.cam(0,p[0],p[1]+10,1.9); s.cam(0,p[0],p[1],2.35,dur=D)
@shot('E09','e06-0.10')
def _(s):   # out of the box comes...
    s.plate('aft_room'); D=s.dur; W0=s.T; k=W0('e06:out')-.10; y=sitt(s,emo='suspicious'); y.do(-1,dur=.01,pose='lap',look=(.9,0),hyaw=28); n=nad(s,(.45,2.42,0),yaw=-4,emo='determined',order=1); op=lambda t:smooth((t-.02)/.22); box3(s,lambda t:(BX[0],BX[1],0,6),.56,.44,BH,'front',op)
    ins=lambda t:s.project(BX[0],BX[1]+.1,.42); up=lambda t:back(clamp((t-k)/.42),1.25)
    hp=lambda g:(lambda t:(lambda q:('px',q[0]+g*58,q[1]-60-430*up(t),0))(ins(t)))
    n.do(-1,dur=.01,lean=26,hpitch=12,look=(0,-.8),R=(6,-22,20,'grip',0),L=(6,-22,20,'grip',0)); n.do(k,dur=.3,lean=-4,hpitch=-6,emo='grin',look=(0,.5),R=(22,8,16,'grip',0),L=(14,-22,6,'fist',0)); y.do(k+.15,dur=.15,emo='wow',mopen=0,look=(.8,.7))
    def f(c,t):
        if t<k: return
        a=n.bone('wrR',t,(0,0,6)); b=n.bone('wrL',t,(0,0,6)); v=smooth((t-k)/.3); x,yy=lerp((a[1]+b[1])/2,a[1],v),lerp((a[2]+b[2])/2,a[2]-40,v); u=up(t); c.save(); c.translate(x,yy+34); g=s.ppm(BX[0],BX[1],1)*.62/270; dfan(c,t,-18+10*math.sin(t*3),g,.1,ang=lambda t:120*t); c.restore()
    s.prop(f,'mid'); [s.prop(lambda c,t:PR.burst(c,*(lambda a:(a[1],a[2]-60))(n.bone('wrR',t,(6,0,6))),t-k-.38,r=330,n=16,col='fff3b0') if t>k+.38 else None,'back')]; s.sfx(.02,'rip_paper',-2); s.sfx(k,'whoosh_soft',0); s.sfx(k+.38,'magic_shimmer',-1); p=s.project(.1,2.1,.98); s.cam(0,p[0]+30,p[1]+60,1.75); s.cam(k,p[0],p[1]-30,1.55,dur=.5); s.cam(k+.6,p[0],p[1]-30,1.68,dur=D-k-.6)
@shot('E10','e06:plugs-0.14')
def _(s):   # click
    s.plate('aft_door',blur=10,fg=False); D=s.dur; W0=s.T; k=W0('e06:plugs')+.22; X,Y=960,420; u=lambda t:smooth((t-.02)/(k-.02))**2
    def f(c,t):
        socketd(c,X,Y,1.25); yy=lerp(1080,Y+84,u(t))+(1-u(t))*12*math.sin(t*30); q=spline([(X,yy+60),(X+40,yy+260),(X+260,yy+420),(X+700,1120)],False); c.drawPath(q,stroke(INK,34)); c.drawPath(q,stroke('5fd0c0',18)); plugd(c,X,yy,1.25,Y-14); bighand(c,CL,X+6,yy+230,23,-90,'fist',sleeve='f2bd2e')
        if t>k: PR.burst(c,X,Y+40,t-k,r=420,n=14,col='fff07a'); shine(c,X,Y,420,.6*math.exp(-6*(t-k)))
    s.prop(f,'screen'); s.sfx(k,'clink',3); s.sfx(k,'flash',-4); s.shake(k,10,.25); s.cam(0,.80,.42,2.6)
@shot('E11','e06:and-0.06' if 0 else 'e06:blasts-0.40')
def _(s):   # the blades wake up; her friend is behind it, grinning
    s.plate('aft_rev',blur=5); D=s.dur; W0=s.T; k=.12; n=nad(s,(1.0,1.62,0),yaw=-8,emo='smug',order=1); n.do(-1,dur=.01,lean=14); n.do(.3,dur=.25,emo='grin',hpitch=-4); sp=spinup(k,1700,.55); on=lambda t:1. if t>k+.35 else .2; n.touch(-1,'L',lambda t:(lambda q:('px',q[0]-44,q[1]-250,0))(s.project(.35,1.92,BH)),.01,'grip')
    box3(s,lambda t:(.35,1.95,0,4),.56,.5,BH,'mid'); fan3(s,lambda t:(.35,1.95,BH,1.6*math.sin(t*52)*smooth((t-k)/.5)),4,on,'mid',.62,-4,sp); q=s.project(.35,1.95,BH+.44); gust(s,(q[0],q[1]),(q[0]-250,q[1]+900),k+.35,D+1,14,420,'front',3,1,1.3); gust(s,(q[0],q[1]),(q[0]+700,q[1]+300),k+.4,D+1,8,300,'front',8,1,1.3); s.sfx(k,'boing' if 0 else 'slide',-6); s.shake(k+.4,6,D-k-.4); s.cam(0,q[0]+110,q[1]-100,1.35); s.cam(.3,q[0]+70,q[1]-80,1.6,dur=D-.3)
def face(s,z=1.,**k):
    s.plate('aft_face'); d=dict(yaw=4,emo='shock',sit=.55,order=2,legs=1); d.update(k); y=s.actor('tum',(-.72,2.02,0),**d); return y
def windy(s,y,t0=-1,a=1.):
    y.do(t0,dur=.12,wind=2.2*a); y.wob(t0,99,'wind',.8*a,5.); y.wob(t0,99,'hroll',1.6*a,7); y.wob(t0,99,'lean',1.0*a,6)
def ice(s,y,t0,n=18,w=300):
    p=y.bone('head',0,(0,0,20))[1:3]; gust(s,(p[0]-700,p[1]+560),(p[0]+330,p[1]-250),t0,99,n,w,'front',5,1,1.5); gust(s,(p[0]-760,p[1]+160),(p[0]+600,p[1]-60),t0,99,8,w*.7,'back',9,1,1.5)
@shot('E12','e06:straight-0.30')
def _(s):   # a polar storm in the face
    D=s.dur; y=face(s,emo='curious'); k=.20; y.do(k,dur=.10,emo='shock',mopen=.35,lean=-16,hpitch=-8,eye=1.2,R=(22,0,20,'open',0),L=(22,0,20,'open',0)); windy(s,y,k); y.do(k+.55,dur=.15,emo='scared',mopen=.5,R=(8,-4,34,'open',-10),L=(8,-4,34,'open',-10)); y.tremble(k,D,1.0); ice(s,y,k); s.grade(k,sat=.9) if 0 else None; tint(s,'8fd4ff',lambda t:.14*smooth((t-k)/.2)); s.sfx(k,'whoosh_fast',0); s.shake(k,9,D-k); p=y.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0],p[1],1.45); s.cam(k,p[0],p[1]-40,1.2,dur=.15,ease='out'); s.cam(k+.2,p[0],p[1]-70,1.4,dur=D-k-.2)
@shot('E13','e07-0.06')
def _(s):   # eyelids like hummingbird wings
    D=s.dur; y=face(s,emo='scared'); y.do(-1,dur=.01,lean=-8,eye=1.15,mopen=0,wob=1); windy(s,y,-1,1.1); flutter(s,y,.05,int((D-.05)/.085),.085,g=-10); y.tremble(0,D,1.); ice(s,y,-1,16,260); coinpop(s,lambda t:y.bone('head',t,(0,20,22))[1:3],[.1+.17*i for i in range(int((D-.1)/.17))]); tint(s,'8fd4ff',.12); s.shake(0,5,D); p=y.bone('head',0,(0,-3,20))[1:]; s.cam(0,p[0],p[1]-40,1.65); s.cam(0,p[0],p[1]-30,2.05,dur=D)
@shot('E14','e07:twenty-0.10')
def _(s):   # twenty, forty, sixty
    D=s.dur; W0=s.T; K=[W0('e07:twenty'),W0('e07:forty'),W0('e07:sixty')]; fn=lambda t:np.interp(t,[0,K[0]+.1,K[1]-.1,K[1]+.1,K[2]-.1,K[2]+.1,D],[11,20,33,40,53,60,66]); cph(s,'aft_face',scr_count(fn),k=1.,ang=-6,zoom=((0,0,1.1,0,0),(K[1]-.05,.25,1.3,0,-20),(K[2]-.05,.25,1.55,0,-20))); q=random.Random(5); gust(s,(-200,1150),(2000,-60),-1,99,16,500,'screen',5,1,1.3)
    [(s.sfx(k,'coin_ding',0),s.shake(k,7,.25)) for k in K]; [s.sfx(.09*i,'clink',-13) for i in range(int(D/.09))]; s.cam(0,.5,.5,1.3)
@shot('E15','e08-0.08')
def _(s):   # red, redder, cherries
    D=s.dur; W0=s.T; k=W0('e08:two')-.05; y=face(s,emo='hurt'); y.do(-1,dur=.01,lean=-4,eye=1.25,lid=0,mopen=0,wob=1,tear=0); y.do(.0,dur=k,ease='lin',red=1.,gloss=.9); windy(s,y,-1,.9); y.tremble(0,D,1.1); ice(s,y,-1,12,300); tint(s,'8fd4ff',.10); E=lambda t,g:y.bone('head',t,(g*8.6,1.5,25.5))[1:3]
    flutter(s,y,.1,6,.10,g=-10); y.do(k,dur=.06,eye=.3,red=.3)
    def red(c,t):
        for g in(-1,1): a=E(t,g); b=E(t,g*.4); w=abs(a[0]-b[0])/5.2; c.drawOval(sk.Rect.MakeLTRB(a[0]-w*6.2,a[1]-w*7.5,a[0]+w*6.2,a[1]+w*7.5),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial(a,w*7.5,[sk.Color(255,20,40,int(170*smooth((t-.5)/(k-.5)))),sk.Color(255,20,40,0)],[.35,1]))) if t<k else None
    def ch(c,t):
        u=back(clamp((t-k)/.28),2.2)
        for g in(-1,1): a=E(t,g); b=E(t,g*.4); w=abs(a[0]-b[0])/5.2; cherryeye(c,a[0],a[1]-w*1.6,w*6.4,u*(1+.03*math.sin(t*26+g)),g,t) if t>k else None
    s.prop(red,'front'); s.prop(ch,'front'); s.sfx(k,'pop',4); s.sfx(k+.03,'boing',-3); s.sfx(.4,'heartbeat',0); s.shake(k,9,.3); p=y.bone('head',0,(0,-2,20))[1:]; s.cam(0,p[0],p[1]-40,1.6); s.cam(0,p[0],p[1]-24,2.3,dur=k); s.cam(k,p[0],p[1]-60,1.75,dur=.2,ease='out'); s.cam(k+.25,p[0],p[1]-60,1.9,dur=D-k-.25)
def reds(s,y,a=.55):
    def f(c,t):
        for g in(-1,1): q=y.bone('head',t,(g*8.2,2,25))[1:3]; z=y.bone('head',t,(g*3.,2,25))[1:3]; w=max(1.5,abs(q[0]-z[0])/5.2); c.drawOval(sk.Rect.MakeLTRB(q[0]-w*3.6,q[1]-w*5.6,q[0]+w*3.6,q[1]+w*5.6),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial(q,w*7,[sk.Color(255,20,40,int(255*a)),sk.Color(255,20,40,0)],[.35,1])))
    s.prop(f,'front')
@shot('E16','e09-0.08')
def _(s):   # the fan goes flying
    s.plate('aft_room'); D=s.dur; W0=s.T; k=W0('e09:shove')+.05; y=sitt(s,emo='hurt',yaw=52); y.do(-1,dur=.01,red=1.,lean=-10,R=(12,-4,26,'open',0),L=(12,-4,26,'open',0),wind=-2.); y.do(k-.16,dur=.12,lean=-14,R=(4,-6,14,'flat',0),L=(4,-6,14,'flat',0),emo='angry'); y.do(k-.02,dur=.10,lean=26,R=(6,-2,42,'open',0),L=(6,-2,42,'open',0),emo='yell',smile=-.95); y.do(k+.05,dur=.2,wind=0); y.do(k+.6,dur=.3,lean=6); n=nad(s,(1.25,2.30,0),yaw=-40,emo='grin',order=1); n.do(k+.05,dur=.12,emo='shock',mopen=.3,R=(20,10,16,'open',0),L=(20,10,16,'open',0),lean=-10)
    box3(s,lambda t:(BX[0],BX[1],0,6),.56,.44,BH,'front'); v=lambda t:max(0,t-k)
    def pos(t): u=v(t); X=BX[0]+1.9*u; Z=BH+1.5*u-4.2*u*u; return (BX[0]+.95*u,BX[1]-.1*u,max(.10,Z),150*u) if u<.62 else (1.01,BX[1]-.06,.10,93)
    sp=lambda t:1700*t if t<k else 1700*k+1700*(1-math.exp(-2*(t-k)))/2; fan3(s,pos,lambda t:-72 if t<k else -72+min(50,90*v(t)),lambda t:1. if t<k+.6 else .3,'front',.60,0,sp); q=s.project(BX[0]-.05,BX[1],BH+.42); h=s.project(-.75,2.04,1.15); gust(s,q[:2],(h[0]-90,h[1]),-1,k,14,120,'front',4,1,1.6)
    s.sfx(k,'thump',2); s.sfx(k,'whoosh_fast',1); s.sfx(k+.62,'doorcrash',-3); s.sfx(k+.64,'metalsnap',-3); s.shake(k,8,.25); s.shake(k+.62,11,.35); p=s.project(-.05,2.04,.95); s.cam(0,p[0]-60,p[1],1.75); s.cam(k,p[0]+130,p[1]+70,1.4,dur=.5)
@shot('E17','e10-0.10')
def _(s):   # are you trying to dry my eyeballs out?!
    D=s.dur; W0=s.T; e=W0('e10:eyeballs')-.06; o=W0('e10:out'); y=face(s,emo='yell'); y.do(-1,dur=.01,red=1.,smile=-.95,browa=-14,lean=8,R=(20,-2,26,'open',0),L=(20,-2,26,'open',0),hpitch=-4,tear=.0); y.do(W0('e10:trying'),dur=.14,lean=16,hroll=6); y.do(e,dur=.12,ease='back',R=(15,26,26,'point',0),L=(15,26,26,'point',0),lean=18,hroll=0,eye=1.15); y.do(o,dur=.14,lean=26,R=(24,10,24,'claw',0),L=(24,10,24,'claw',0)); y.tremble(0,D,.9); y.wob(-1,D,'wob',.3,6)
    reds(s,y,.34); speed(s,.5,.42,e-.1,D+1,'ffffff',.55); s.sfx(e,'boing',-7); s.shake(0,6,.4); s.shake(o,11,.5); p=y.bone('head',0,(0,-7,20))[1:]; s.cam(0,p[0],p[1]-10,1.25); s.cam(e-.05,p[0],p[1]-20,1.55,dur=.2,ease='out'); s.cam(o,p[0],p[1]-20,1.9,dur=.22,ease='out'); s.cam(o+.3,p[0],p[1]-20,2.02,dur=max(.2,D-o-.3))
