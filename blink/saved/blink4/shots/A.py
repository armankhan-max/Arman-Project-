import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SLB='fff3df'   # Mr. Brooks' sleeve
SK2=('r2_1','r2_5','r2_3')
def notep(c,a=None,h=None,ang=0):
    """the yellow note in the hand"""
    c.save(); c.translate(0,-7); R(c,-8.5,-9,17,16,1.,'ffe86a',1.5); [c.drawPath(poly([(-6,-6+i*3.4),(x,-6+i*3.4)],False),stroke('2a1f6a',.9,.8)) for i,x in enumerate((3,5,1))]; c.drawPath(poly([(-6,4),(6,4)],False),stroke('1f9a50',1.6)); c.restore()
def penh(c,a=None,h=None,ang=0): c.save(); c.translate(0,2); c.rotate(-150); c.scale(.12,.12); pencil(c,1.); c.restore()
def scr_pay(t0=0.):
    """his pay app: one calendar page = $3,400"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc('4a5f9a').toColor(),hexc('232a5a').toColor()]))); avat(c,0,-268,62,'brooks','tired','bfe0c9'); bars(c,-70,-188,(140,90),13,'aab4e0',22)
        k=pop(t,t0+.12,.3,1.8); c.save(); c.translate(0,-60); c.scale(k,k); R(c,-62,-50,124,112,16,'ffffff',7); R(c,-62,-50,124,32,10,'ff5d6e',.01); [c.drawCircle(-44+j*22,0+i*20,5.5,fill('8a93c8')) for i in range(3) for j in range(5)]; [R(c,x,-64,10,24,4,'2a1f6a',.01) for x in(-36,26)]; c.restore()
        k=pop(t,t0+.35,.35,1.6); c.save(); c.translate(0,100); c.scale(k,k); c.drawRoundRect(sk.Rect.MakeXYWH(-178,-62,356,138),34,34,fill('ffffff')); txt(c,'$3,400',0,42,92,'e8385a'); c.restore(); bars(c,-150,232,(300,220,120),15,'5f6bb0',34)
    return f
@shot('A01',0)
def _(s):   # the note is still on the desk; she cannot hold it in
    s.plate('class_two',blur=1.5); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',emo='grin'); desk(y); n=sit_(s,'nad','r1_2',emo='happy'); desk(n); A=kids(s,(2,),skip=SK2); clock_tick(s,-6); n.do(-1,dur=.01,hyaw=18,look=(.5,-.4)); y.do(W0('a01:accidentally'),dur=.3,hpitch=2,look=(0,.35),emo='wow',mopen=.1,R=(-4,-6,26,'flat',0)); n.do(W0('a01:mutter')-.1,dur=.25,hyaw=30,look=(.8,0),emo='nervous')
    N=s.project(.74,3.60,.80); s.prop(lambda c,t:(c.save(),c.translate(N[0]-70,N[1]-16),c.scale(1.5,.62),c.rotate(-7),R(c,-30,-30,60,60,2,'ffe86a',4),txt(c,'$',0,18,46,'1f9a50'),c.restore()),'front'); x=s.project(0,4.2,1.1); s.cam(0,x[0]+20,x[1]+20,1.25); s.cam(0,x[0]+110,x[1]+20,1.6,dur=D)
@shot('A02','a02-0.10')
def _(s):   # 7,200 an hour
    s.plate('class_cu',blur=4); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',lay=0,emo='wow'); y.do(-1,dur=.01,hpitch=-2,look=(0,.25),R=(-6,-4,26,'flat',0),L=(-4,-18,24,'flat',0),lean=5,eye=1.18); p=hcam(s,y,1.4,1.8,dy=(10,-10)); s.prop(lambda c,t:ndcount(c,t*.55 if t>W0('a02:hundred')+.1 else -1,(W0('a02:hundred')+.1)*.55,'$7,200',p[0]+440,p[1]-90,92),'front'); s.sfx(W0('a02:hundred')+.1,'pop',-8); y.do(W0('a02:hour')-.1,dur=.2,hroll=6)
@shot('A03','a03-0.06')
def _(s):   # out loud: every head turns
    s.plate('class_front',blur=.5); D=s.dur; W0=s.T; A=kids(s); y=sit_(s,'tum','r1_3',emo='wow'); n=sit_(s,'nad','r1_2',emo='shock'); y.do(-1,dur=.01,R=(-6,-4,26,'flat',0),L=(-4,-18,24,'flat',0),mopen=.1); n.do(-1,dur=.01,hyaw=30,look=(.8,0))
    for i,(k,a) in enumerate(A.items()): d=.74-M[k][0]; a.do(.05+.025*i,dur=.16,hpitch=0,lean=2,look=(clamp(d*.5,-.9,.9),.1),hyaw=clamp(d*16,-34,34),emo=('shock','suspicious','curious')[i%3],mopen=0)
    y.do(.32,dur=.12,emo='shock',mopen=0,look=(.3,0)); y.do(.48,dur=.14,pose='hidemouth',sh=4); n.do(.55,dur=.18,pose='facepalm',hyaw=6,emo='closed'); s.sfx(.05,'record_scratch',-9); [s.sfx(.06+.06*i,'seat_creak',-12) for i in range(4)]; q=s.project(.3,4.5,1.0); s.cam(0,q[0],q[1]+20,1.5); s.cam(0,q[0],q[1],1.12,dur=.4,ease='out')
@shot('A04','a04-0.35')
def _(s):   # Mr. Brooks is standing right there
    s.plate('class_two',blur=1); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',emo='nervous'); y.do(-1,dur=.01,pose='hidemouth'); n=sit_(s,'nad','r1_2',emo='worried'); desk(n); A=kids(s,(2,),skip=SK2); b=s.actor('brooks',(.02,5.1,0),yaw=0,emo='suspicious',order=1); b.walk(-.6,.42,(.08,4.25,0)); b.do(.44,dur=.25,yaw=46,lean=12,hpitch=8,look=(.4,-.5),pose='hips'); y.do(.3,dur=.25,hyaw=-34,hpitch=-8,look=(-.7,.5)); k=W0('a04:picks')-.25; P=s.project(.66,3.62,.80); b.touch(k,'R',lambda t:('px',P[0],P[1]-6,34),.3,'pinch'); [s.sfx(.05+.22*i,'footsteps_walk' if 0 else 'thump',-7) for i in range(2)]; s.sfx(.4,'shoe_squeak',-9)
    s.prop(lambda c,t:(c.save(),c.translate(P[0],P[1]-8),c.scale(1.5,.62),c.rotate(-7),R(c,-30,-30,60,60,2,'ffe86a',4),c.restore()),'front'); x=s.project(.35,4.2,1.2); s.cam(0,x[0],x[1]+30,1.1); s.cam(0,x[0]+20,x[1]+20,1.4,dur=D)
@shot('A05','a04:picks-0.02')
def _(s):   # the note leaves the desk
    s.plate('class_top',blur=3); D=s.dur; W0=s.T; k=.18
    def f(c,t):
        u=smooth((t-k)/.5); c.save(); c.translate(560,600); c.rotate(-4); examp(c,t,2,1.15); c.restore(); X,Y=1010+150*u,600-170*u; r=3-10*u; sc=1.25+.22*u
        if u>0: c.save(); c.translate(1010+30*u,620+40*u); c.scale(sc,sc*.9); R(c,-280,-280,560,560,8,'2a1f4a',.01) if 0 else c.drawRect(sk.Rect.MakeLTRB(-270,-270,280,280),fill('2a1f4a',.28,blur=26)); c.restore()
        c.save(); c.translate(X,Y); c.rotate(r); c.scale(sc,sc); R(c,-280,-280,560,560,8,'ffe86a',8); txt(c,'$2',-150,-130,92,'2a1f6a'); txt(c,'/ 1s',60,-130,66,'e8385a'); txt(c,'$120',-120,0,92,'2a1f6a'); txt(c,'/ 60s',110,0,66,'e8385a'); txt(c,'$7,200',-40,160,118,'1f9a50'); c.drawPath(poly([(-225,190),(150,182)],False),stroke('e8385a',9)); c.save(); c.translate(205,120); clockf(c,0,0,44,t*6); c.restore(); c.restore()
        v=smooth(t/.16); a=math.radians(r); hx,hy=X+215*sc*math.cos(a),Y+262*sc; bighand(c,CL,lerp(2100,hx+62,v),lerp(1000,hy+40,v),19,215,'pinch',side='R',sleeve=SLB)
    s.prop(f,'screen'); s.sfx(k,'paper_unfold',2); s.cam(0,.5,.5,1.2)
@shot('A06','a04:reads-0.12')
def _(s):   # he reads it. twice
    s.plate('class_teach',blur=3); D=s.dur; W0=s.T; b=s.actor('brooks',(.0,2.15,0),yaw=18,emo='suspicious',order=2); b.hold(-1,'R',notep); b.do(-1,dur=.01,R=(-16,-9,30,'pinch',0),L=(2,-30,8,'relax',0),hpitch=8,look=(-.3,-.6),lid=.3); b.do(.25,dur=.2,look=(.2,-.6)); b.do(.5,dur=.15,look=(-.3,-.7)); b.do(.68,dur=.16,emo='shock',mopen=.15,hpitch=2,look=(0,-.5),browh=9); s.sfx(.68,'pop',-7); hcam(s,b,1.25,1.5,dy=(120,110))
@shot('A07','a05-0.10')
def _(s):   # out comes his own phone
    s.plate('class_teach',blur=3); D=s.dur; W0=s.T; b=s.actor('brooks',(.0,2.15,0),yaw=18,emo='worried',order=2); b.hold(-1,'R',notep); k=W0('a05:phone')-.1; b.do(-1,dur=.01,R=(4,-10,30,'pinch',0),L=(-2,-36,10,'fist',0),hpitch=8,look=(.4,-.9)); b.do(k-.05,dur=.25,L=(-8,-8,30,'grip',0),look=(.25,-.5),hpitch=6); b.hold(k,'L',phb(1.5)); s.sfx(k-.3,'sigh_cloth',-4); s.sfx(k+.15,'pop',-10); hcam(s,b,1.25,1.4,dy=(150,140))
@shot('A08','a05:check-0.10')
def _(s):   # an hour of blinking against a month of school
    s.plate('class_teach',blur=12); D=s.dur; W0=s.T; k=W0('a05:monthly')-.15; w=scr_pay(k)
    def f(c,t):
        c.save(); c.translate(510,520+8*math.sin(t*2)); c.rotate(-6); c.scale(1.02,1.02); R(c,-280,-280,560,560,8,'ffe86a',9); txt(c,'$7,200',0,40,136,'1f9a50'); c.drawPath(poly([(-230,76),(230,68)],False),stroke('e8385a',10)); clockf(c,0,-165,64,t*7); bars(c,-170,140,(340,250),18,'d9be4a',40); c.restore(); bighand(c,CL,300,880,20,-62,'pinch',side='L',sleeve=SLB)
        v=back(clamp((t+.1)/.3),1.2); c.save(); c.translate(1310,560+700*(1-v)+6*math.sin(t*2.3)); c.rotate(5); c.scale(1.05,1.05); phoneface(c,w,t); c.restore(); bighand(c,CL,1560,1010,20,-128,'grip',side='R',sleeve=SLB)
        if t>k+.55: z=pop(t,k+.55,.25,2.2); c.save(); c.translate(905,500); c.scale(z,z); c.drawPath(poly([(46,-64),(-46,0),(46,64)],False),stroke(INK,46)); c.drawPath(poly([(46,-64),(-46,0),(46,64)],False),stroke('ff3b4f',26)); c.restore()
    s.prop(f,'screen'); s.sfx(k+.35,'sad_hit',-5); s.sfx(k+.1,'pop',-4); s.cam(0,.5,.5,1.1); s.cam(0,.5,.5,1.3,dur=D)
@shot('A10','a06+0.05')
def _(s):   # back at his desk, a pile to grade
    s.plate('class_board',blur=.5); D=s.dur; W0=s.T; b=s.actor('brooks',(-.35,-.55,0),yaw=0,emo='determined',order=1,sit=.48); b.hold(-1,'R',penh); b.do(-1,dur=.01,hpitch=12,look=(0,-.6),lean=8,R=(-2,-12,26,'pinch',0),L=(-4,-16,24,'flat',0)); ts=[.25+.17*i for i in range(int((D-.25)/.17))]; [b.blink(t,'RL',.05,.02,.05) for t in ts]; b.wob(0,D,'hroll',2.4,5.5); b.wob(0,D,'bob',.7,11); pile(s,(-.95,.02),15); pile(s,(.30,.02),9); [s.sfx(.1+.14*i,'phone_typing',-3) for i in range(int(D/.14))]; p=b.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0],p[1]+40,1.15); s.cam(0,p[0],p[1]+30,1.45,dur=D)
def pile(s,at,n):
    """a stack of tests on his desk"""
    def f(c,t):
        x,y=s.project(at[0],at[1],.80); k=s.ppm(at[0],at[1],.8)/100
        for i in range(n): q=random.Random(i*7); dx=q.uniform(-1.4,1.4); c.save(); c.translate(x+dx*k,y-i*1.5*k); R(c,-11*k,-1.6*k,22*k,2.0*k,.4*k,'fffdf6' if i%3 else 'e6ecff',2.2); c.restore()
    s.prop(f,'front')
@shot('A11','a06:blinking-0.10')
def _(s):   # blinking furiously. checks the phone. nothing
    s.plate('class_board',blur=5); D=s.dur; W0=s.T; b=s.actor('brooks',(-.35,-.55,0),yaw=0,emo='determined',order=1,sit=.48); b.hold(-1,'R',penh); b.do(-1,dur=.01,hpitch=3,look=(0,0),lean=10,R=(-2,-16,28,'pinch',0),L=(-4,-16,24,'flat',0),sweat=.7,mopen=0); ts=[.06+.125*i for i in range(int((D-.1)/.125))]; [b.blink(t,'RL',.035,.02,.04) for t in ts]; b.wob(0,D,'hroll',3,7); b.wob(0,D,'hpitch',3,8); [s.sfx(t,'pop',-17) for t in ts[::2]]; hcam(s,b,1.9,2.6,dy=(10,0))
@shot('A12','a06:while-0.12')
def _(s):   # the class has never seen him like this
    s.plate('class_board',blur=.5); D=s.dur; W0=s.T; b=s.actor('brooks',(-.35,-.55,0),yaw=0,emo='determined',order=1,sit=.48); b.hold(-1,'R',penh); b.do(-1,dur=.01,hpitch=10,look=(0,-.6),lean=10,R=(-2,-12,26,'pinch',0),L=(4,-12,26,'grip',0)); b.hold(-1,'L',phb(1.5)); [b.blink(.03+.15*i,'RL',.04,.02,.05) for i in range(int(D/.15))]; b.wob(0,1.3,'hroll',2.4,5.5); pile(s,(-.95,.02),15); pile(s,(.30,.02),11); k=1.15; b.do(k-.15,dur=.25,L=(-6,-4,30,'grip',0),look=(.3,-.4),hpitch=4); b.do(k+.25,dur=.15,emo='sad'); [s.sfx(.1+.14*i,'phone_typing',-3) for i in range(8)]; s.sfx(k+.25,'sad_hit',-4); ph=lambda t:b.bone('haL' if 0 else 'wrL',t,(0,10,6))[1:3]; s.prop(lambda c,t:(lambda q,z:(c.save(),c.translate(q[0]+190,q[1]-90-20*z),c.scale(z,z),txt(c,'$0',0,40,110,INK),txt(c,'$0',0,36,104,'ff5d6e'),c.restore()))(ph(t),pop(t,k+.25,.25,2.)) if t>k+.25 else None,'front'); p=b.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0]+30,p[1]+30,1.5); s.cam(0,p[0]+40,p[1]+40,1.28,dur=D)
