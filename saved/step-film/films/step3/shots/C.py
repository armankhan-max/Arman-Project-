import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
CX,CY=.0,-2.7
def frozenl(s,yaw=70,at=(CX,CY),emo='scared',look=(.6,.1),**k): 
    l=li(s,(at[0],at[1],0),yaw=yaw,emo=emo,look=look,sit=.12,sitting=1,order=4,**k); floorpose(l,-9,'sit'); l.do(-5,dur=.01,hyaw=0,seat=.10,fwd=30,R=(12,-34,-10,'flat',0),L=(12,-34,-10,'flat',0),lean=-10); mq(l); l.tremble(0,s.dur+.3,.8); return l
def vside(s,X,Y=-3.9,t0=-1,layer='front',lean=lambda t:0.,shadow=1):
    """the van passes from the side; X(t) = its middle"""
    def f(c,t):
        if t<t0: return
        x,y,p=pk(s,X(t),Y,-.05); 
        if shadow: c.drawOval(sk.Rect.MakeLTRB(x-p*2.6,y-p*.10,x+p*2.6,y+p*.16),fill('1c0f3c',.42,blur=p*.03))
        c.save(); c.translate(x,y); van(c,p/100,roll=-X(t)*2.6,lean=lean(t)); c.restore()
    s.prop(f,layer)
def lying(s,emo='hurt',at=(CX,CY),lv=0.,rot=90,yaw=0,foot=1,**k):
    """flat on the road, head to the right, ankle locked on the left"""
    y=me(s,(at[0],at[1],0),yaw=yaw,emo=emo,bndl=lv,order=5,**k); body(y,-1,rot,(at[0],at[1],.17)); y.do(-1,dur=.01,wet=.8,R=(20,-26,8,'relax',0),L=(20,-26,8,'relax',0)); bshad(s,y,.72,.36)
    if foot: lockon(s,y,'R',-9,sc=1.15)
    return y
@shot('C01','c01-0.10')
def _(s):   # sprinting
    y=ycu(s,'elm_run',yaw=4,emo='determined',look=(0,.1),y=1900,ppm=900,blur=8,z0=1.05,z1=1.25,cy=.52,rn=200); D=s.dur; y.do(-1,dur=.01,lean=16,browh=-3,lid=.18); y.wob(0,D+.2,'bob',7,3.7); y.wob(0,D+.2,'hroll',4,1.85); y.wob(0,D+.2,'side',5,1.85); n=int(D/.135)+2
    for i in range(n): sg=1 if i%2 else -1; y.do(i*.27,dur=.24,R=(8,-20+14*sg,18+20*sg,'fist',0),L=(8,-20-14*sg,18-20*sg,'fist',0))
    speed(s,.5,.42,0,a=.75,r0=560,n=30); s.prop(lambda c,t:[c.drawPath(limb([(PW/2+math.cos(a)*r0,560+math.sin(a)*r0*.7),(PW/2+math.cos(a)*(r0+150*u),560+math.sin(a)*(r0+150*u)*.7)],[3,8*u]),fill('eaf4ff',.8)) for i in range(26) for a,u in((i*.2417,(t*2.6+i*.37)%1),) for r0 in(420+1100*u,)],'front'); s.sfx(0,'whoosh_fast',5); s.sfx(0,'footsteps_run',4); s.sfx(.5,'whoosh_fast',1); s.shake(0,12,.4); s.shake(.5,7,1.)
@shot('C02','c02-0.10')
def _(s): stepcu(s,'elm_run',.12,'R',yaw=40,lv=.16,run=1,ppm=1600,z=(1.2,1.42,1.5)); speed(s,.5,.7,.1,a=.5)
@shot('C02b','c02:Sixteen-0.12')
def _(s): stepcu(s,'elm_low',.13,'L',x=1180,yaw=-36,lv=.15,run=1,ppm=1750,z=(1.2,1.42,1.5)); speed(s,.5,.7,.1,a=.5)
@shot('C02c','c02:Fifteen-0.12')
def _(s):
    cnt(s,'elm_run',16,15,.13,hot=RED,z0=1.15,z1=1.4); s.sfx(.13,'beep_low',4); s.sfx(.13,'thump',2); s.shake(.13,12,.25); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.34*max(0,1-abs(t-.16)/.22))),'screen'); s.sfx(.55,'heartbeat',5)
def fire(c,x,y,k,t,col=('ff5a2a','ffb52e')):
    for j,(w,q) in enumerate(((1.,col[0]),(.58,col[1]))):
        P_=[(-60*w,20),(-70*w,-40*w),(-38*w,-70*w-16*math.sin(t*13)),(-26*w,-130*w-22*math.sin(t*17+1)),(0,-84*w),(22*w,-150*w-24*math.sin(t*15+2)),(40*w,-76*w),(72*w,-44*w-12*math.sin(t*19)),(58*w,20),(0,38)]; c.save(); c.translate(x,y); c.scale(k,k); p=spline(P_,True,.16); (c.drawPath(p,stroke(INK,9)) if j==0 else None); c.drawPath(p,fill(q)); c.restore()
@shot('C03','c03-0.10')
def _(s):   # lungs like two stoves
    s.plate('elm_run',blur=10,fg=False); W0=s.T; D=s.dur; k=W0('c03:lungs')-.10; y=me(s,px=(PW/2,1840),ppm=900,yaw=0,emo='hurt',look=(0,.1),order=3); y.do(-1,dur=.01,lean=12,teeth=1,mopen=.12,R=(16,-26,10,'fist',0),L=(16,-26,10,'fist',0)); y.mcap=.16; y.wob(0,D+.2,'bob',5,3.2); y.wob(0,D+.2,'sh',5,1.6); rain3(s,120,.5); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((960,860),720,[skc('ff7a2a',.42*smooth((t-k)/.3)),skc('ff7a2a',0)]))),'screen')
    def L_(c,t):
        u=back(clamp((t-k)/.22)); 
        if t<k: return
        x,yy,p=bpx(y,'chest',(0,-12,14))(t); z=p/900*(1+.07*math.sin(t*10))*u
        for g in(-1,1): c.save(); c.translate(x+g*96*z,yy); c.scale(g*z,z); b=spline([(-52,-150),(-14,-176),(40,-120),(74,0),(70,110),(20,96),(-40,120),(-58,20)],True,.15); c.drawPath(b,stroke(INK,12)); c.drawPath(b,fill('ff8a9a')); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-90,20,100,160),fill('ff5a3c',.6)); fire(c,6,96,.95,t+g); c.restore(); c.restore()
        c.drawPath(poly([(x,yy-260*z),(x,yy-150*z)],False),stroke(INK,40*z)); c.drawPath(poly([(x,yy-260*z),(x,yy-150*z)],False),stroke('ff8a9a',22*z)); [c.drawPath(poly([(x,yy-150*z),(x+g*70*z,yy-90*z)],False),stroke('ff8a9a',20*z)) for g in(-1,1)]
    s.prop(L_,'mid'); s.sfx(k,'breath',4); s.sfx(k+.6,'breath',4); s.sfx(k+.1,'flash',-10); s.cam(0,.5,.58,1.15); s.cam(.02,.5,.64,1.34,dur=D)
@shot('C03b','c03:Your#2-0.10')
def _(s):   # like a mouth full of pennies
    y=ycu(s,'elm_run',yaw=8,emo='disgust',look=(.1,-.4),z0=1.24,z1=1.42,cy=.52); W0=s.T; D=s.dur; k=W0('c03:copper')-.18; mq(y); y.do(-1,dur=.01,hpitch=6); y.wob(0,D+.2,'bob',4,3.2); y.do(k,dur=.12,hroll=-8,lid=.55,sh=7)
    def f(c,t):
        x,yy,p=bpx(y,'neck',(0,-5,20))(t); u=smooth((t-.1)/.6)
        for i in range(9):
            a=t*3.4+i*.698; r=p*.34*u; X,Y=x+math.cos(a)*r*1.35,yy+math.sin(a)*r*.30; fr=math.sin(a)>-.1; z=p*.052*(1+.22*math.sin(a))
            if fr or 1: c.save(); c.translate(X,Y); c.scale(.35+.65*abs(math.cos(t*5+i)),1); c.drawCircle(0,0,z,stroke(INK,8)); c.drawCircle(0,0,z,fill('d9803a')); c.drawCircle(0,0,z*.70,stroke('ffc08a',5,.8)); c.drawCircle(-z*.3,-z*.3,z*.2,fill('ffffff',.6)); c.restore()
    s.prop(f,'mid'); s.prop(lambda c,t:c.drawRect(SCREEN,fill('d9803a',.16*smooth((t-k)/.3))),'screen'); s.sfx(.2,'clink',1); s.sfx(k,'coin_ding',3); s.sfx(k+.22,'gulp',2)
def sprint2(s,x0,x1,y0,y1=None,**k): y=me(s,(x0,y0,0),emo='determined',order=5,**k); y.do(-1,dur=.01,lean=22); y.walk(-.3,s.dur+.3,(x1,y0 if y1 is None else y1,0),run=True); return y
@shot('C04','c04-0.10')
def _(s):   # ten
    elm(s,'side',200,.6,cx=-1,cy=1.0,w=4,d=1); D=s.dur; y=sprint2(s,-3.4,-.6,2.6,1.0,yaw=80); speedl(s,0,D+1,1.6,(.3,1.6),1.2,vx=9,X0=-5,X1=2); beep(s,y,.14,3,low=1); s.sfx(.14,'splash',0); s.sfx(0,'footsteps_run',3); splashes(s,[(.1+.25*i,(lambda t,i=i:pk(s,-2.4+.8*i,2.0-.4*i,.02)),2.6,18,-90,64) for i in range(3)],'front','cfe6ff',1.3); cm(s,0,-2.4,1.8,.8,2.0); cm(s,.02,-1.0,1.4,.8,2.4,dur=D,ease='lin')
@shot('C04b','c04:Five-0.12')
def _(s): stepcu(s,'elm_side',.13,'R',yaw=48,lv=.05,run=1,ppm=1600,z=(1.25,1.45,1.52)); speed(s,.5,.7,.1,a=.5)
@shot('C04c','c04:THREE-0.12')
def _(s):   # three: the van
    s.plate('elm_long',blur=5,fg=False); rain3(s,150,.55); D=s.dur
    def v(c,t): u=t/D; k=lerp(2.5,4.3,u*u*.6+u*.4); x,y=PW/2+8*math.sin(t*40),lerp(1090,1250,u); c.drawOval(sk.Rect.MakeLTRB(x-130*k,y-14*k,x+130*k,y+14*k),fill('1c0f3c',.5)); beams(c,x,y,k,.35,.9); c.save(); c.translate(x,y); vanf(c,k,2.4*math.sin(t*23),1,t); c.restore(); beams(c,x,y,k,.25,.6)
    s.prop(v,'mid'); s.sfx(0,'car_pass',5); s.sfx(.05,'shoe_squeak',5); s.sfx(.12,'beep_low',4); s.shake(0,14,1.); s.cam(0,.5,.55,1.05); s.cam(.02,.5,.56,1.2,dur=D)
@shot('C04d','c04:TWO-0.12')
def _(s):   # two: Lily
    l=pcu(s,'lily','elm_low',y=1690,ppm=1200,yaw=-20,emo='scared',look=(-.5,.1),z0=1.35,z1=1.62,cy=.50,pack=1); mq(l); D=s.dur; l.do(.08,dur=.14,R=(4,14,36,'open',0),L=(4,10,36,'open',0)); l.tremble(0,D+.2,1.3); s.prop(lambda c,t:glow(c,1900,900,1200,'fff0b0',.22+.2*t),'front'); s.sfx(.12,'beep_low',4); s.sfx(.1,'heartbeat',6)
@shot('C04e','c04:ONE-0.12')
def _(s):   # one: off the kerb
    s.plate('elm_side',blur=4,fg=False); rain3(s,170,.6); D=s.dur; k=.14; y=me(s,px=(900,1130),ppm=610,yaw=66,hyaw=-30,emo='determined',look=(.6,0),order=5); y.do(-1,dur=.01,lean=24,crouch=.16,fRf=14,fLf=-40,fLu=20,fLp=-40,R=(2,-10,-26,'open',0),L=(2,-10,-20,'open',0)); y.do(k,dur=.16,ease='out',crouch=-.02,lean=46,lift=.22,fRf=-30,fRp=-50,R=(4,12,42,'open',0),L=(4,14,42,'open',0)); ringp(s,k,960,1160,520); wsp(s,k,960,1150,900,3.4,34); speed(s,.55,.5,k,a=.7); beep(s,y,k,4,low=1); s.sfx(k,'splash',3); s.sfx(k,'whoosh_fast',4); s.shake(k,14,.25); s.cam(0,.44,.56,1.2); s.cam(k,.52,.50,1.32,dur=.4)
def dive(s,k,dur,x0=-1.75,x1=-.30,yaw=70,h0=.62,hh=.42,**k_):
    y=me(s,(x0,CY,0),yaw=yaw,emo='determined',look=(.7,.1),order=6,**k_); y.do(-1,dur=.01,R=(2,34,22,'open',0),L=(4,32,26,'open',0),lean=6,fLf=-16,fLp=-50,fRp=-50,hyaw=-62,hpitch=-10); tumble(y,k,k+dur,lambda u:(lerp(x0,x1,u),CY,lerp(h0,.52,u)+hh*math.sin(math.pi*u)),62,86,h=.6); return y
@shot('C05','c05-0.10')
def _(s):   # the dive
    elm(s,'side',160,.55,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; l=frozenl(s,yaw=-52,at=(.75,CY),look=(-.7,.3),pack=1); y=dive(s,-.05,D+.25,x0=-2.3,x1=.0,hh=.55); bshad(s,y,.6,.3); s.prop(lambda c,t:[(lambda b:c.drawPath(limb([(b[0]-20,b[1]+dy),(b[0]-150-60*math.sin(t*9+i),b[1]+dy+4)],[9,1]),fill('ffffff',.8)))(bpx(y,'pel')(t)) for i,dy in enumerate((-70,-20,34,80))],'mid'); drips(s,[bpx(y,'wrR'),bpx(y,'anL'),bpx(y,'pel')],0,D,.18,None,'mid',.010,4,'cfe6ff'); X=lambda t:lerp(8.2,3.9,t/D); vside(s,X,-3.9,lean=lambda t:-1.5+math.sin(t*20)*.6); s.prop(lambda c,t:(lambda q:glow(c,q[0]-2.4*q[2],q[1]-.75*q[2],700,'fff0b0',.4))(pk(s,X(t),-3.9,0)),'front'); s.sfx(0,'whoosh_soft',4); s.sfx(.3,'timewarp',-6); s.sfx(1.2,'shoe_squeak',4); s.sfx(1.9,'heartbeat',6); s.sfx(.6,'heartbeat',5); cm(s,0,-1.5,CY,.95,1.5); cm(s,.02,.1,CY,.80,1.72,dur=D)
@shot('C05b','c05:ankle-0.15')
def _(s):   # one light, then none
    y=feetcu(s,'elm_side',x=1130,y=1010,ppm=2300,blur=9,yaw=40,bndl=.05,wet=.9,shadow=0); W0=s.T; D=s.dur; k=W0('c05:ZERO')-.03; mq(y); rain3(s,110,.5); y.do(-1,dur=.01,rot=52,fRf=8,fRp=-30,fLf=-20,fLp=-40); y.do(.0,dur=D,rot=64,ease='lin'); y.do(k,dur=.05,bndl=0.); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.5*max(0,1-(t-k)/.35))) if t>k else None,'screen'); rings(s,y,k,RED,4,1.4,w=12); s.sfx(k,'beep_low',6); s.sfx(k,'dong_low',2); s.shake(k,14,.3); s.sfx(.2,'heartbeat',6); s.sfx(.9,'heartbeat',6); an=bpx(y,'anR',(0,6,4))(.5); s.cam(0,an[0],an[1],1.05); s.cam(.02,an[0],an[1],1.5,dur=D)
def lockcu(s,plate='elm_low',x=1130,y=1060,ppm=1700,yaw=24,k=.1,lv=0.,blur=9,rn=110,opent=1e9,sc=1.55,**kk):
    y_=feetcu(s,plate,x=x,y=y,ppm=ppm,blur=blur,yaw=yaw,bndl=lv,wet=.9,**kk); mq(y_); (rain3(s,rn,.5) if rn else None); lockon(s,y_,'R',k,opent,'mid',sc,(0,-5,4)); return y_
@shot('C06','c06-0.08')
def _(s):   # click
    k=.10; y=lockcu(s,k=k,x=1080,ppm=2100,y=1040,sc=1.0); D=s.dur; b=s.T('c07:brutal')-.05; an=bpx(y,'anR',(0,-4,4)); y.do(k,dur=.05,ease='grav',fRu=0); y.do(-1,dur=.01,fRu=9); flash(s,k,.7,.14,'ffd0d8'); arcs(s,an,k,k+.9,1.6); arcs(s,an,b,D,1.9,9)
    def field(c,t):
        if t<b-.2: return
        x,yy,p=an(t)
        for i in range(4):
            u=((t-b)*1.5+i*.25)%1; r=p*(.62*(1-u)+.10); [c.drawPath(arc(x+g*r*.75,yy,r*.75,0,360),stroke(RED,10*u+2,.75*u)) for g in(-1,1)]
    s.prop(field,'back'); s.sfx(k,'metalsnap',7); s.sfx(k,'clang',2); s.sfx(b,'metalcreak',2); s.shake(k,20,.35); s.shake(b,6,D-b); s.cam(0,.47,.72,1.25); s.cam(k,.47,.76,1.55,dur=.08,ease='out'); s.cam(k+.1,.47,.76,1.72,dur=D,ease='lin')
@shot('C07','c07:lock-0.10')
def _(s):   # the jaws
    W0=s.T; D=s.dur; k=W0('c07:snaps')+.12; k2=W0('c07:shut')+.02; s.plate('elm_low',blur=12,fg=False); rain3(s,90,.5); y=me(s,px=(1150,1120),ppm=1750,yaw=52,bndl=0,wet=.9,order=3); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(400,1070,1900,1240),fill('8fb0dc',.4)),'back')
    def f(c,t): x,yy,p=bpx(y,'anR',(2,-5,4))(t); u=back(clamp((t-k)/.10),1.3)*.62+.38*back(clamp((t-k2)/.10),1.2); c.save(); c.translate(x,yy+p*.06); clampd(c,u,t,1,0,p/100*1.35); c.restore()
    s.prop(f,'mid'); [ (s.sfx(q,'metalsnap',6),s.shake(q,16,.25),impact(s,q,(0,0,0),1) if 0 else None) for q in(k,k2)]; s.prop(lambda c,t:[(lambda b,u:[c.drawPath(limb([(b[0]+math.cos(a)*(170+200*u),b[1]+math.sin(a)*(110+130*u)),(b[0]+math.cos(a)*(260+240*u),b[1]+math.sin(a)*(170+160*u))],[3,15*(1-u)+2]),fill('ffffff',.95*(1-u))) for a in np.arange(-3.0,.1,.38)] if 0<u<1 else None)(bpx(y,'anR',(2,-3,4))(t),(t-q)/.3) for q in(k,k2)],'mid'); arcs(s,bpx(y,'anR',(2,-5,4)),k2,k2+.4,1.6); s.sfx(k2+.05,'clang',2); s.cam(0,.5,.70,1.2); s.cam(.02,.5,.74,1.5,dur=D)
@shot('C08','c08-0.10')
def _(s):   # into the road
    s.plate('elm_low',blur=9,fg=False); W0=s.T; D=s.dur; K_=[W0('c08:sneakers')-.1,W0('c08:dead')-.05,W0('c08:wet')-.05,W0('c08:asphalt')]; rain3(s,90,.5); X0=[600,980,1360,1740]; s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,900,PW,PH),fill('474d6c')),[c.drawOval(sk.Rect.MakeLTRB(x,1010+i*60,x+w,1034+i*62),fill('8fa6d0',.45)) for i,(x,w) in enumerate(((120,520),(1500,620),(700,420)))]),'back')
    def base(c,t): e=sk.Rect.MakeLTRB(330,790,2010,1080); c.drawOval(sk.Rect.MakeLTRB(300,850,2040,1140),fill('1c0f3c',.4,blur=18)); c.drawOval(e,stroke(INK,22)); c.drawOval(e,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(330,800),(2010,1040)],[skc(x) for x in('8f9bc0','eef3ff','a3aecb','e6ecfa','7f8ab4')],[0,.25,.5,.75,1]))); c.drawOval(sk.Rect.MakeLTRB(420,810,1920,1030),stroke('ffffff',7,.7))
    s.prop(base,'mid'); y=me(s,px=(1150,900),ppm=1750,yaw=20,bndl=0,wet=.9,order=3); y.layer=1
    def b_(c,t):
        for x,k in zip(X0,K_):
            yy=930+(20 if x in(980,1360) else -10); u=clamp((t-k+.18)/.18); d=(1-u*u)*420; c.save(); c.translate(x,yy-d); c.drawRect(sk.Rect.MakeLTRB(-26,-10,26,70),fill('5a648f')) if u<.9 else None; z=lambda dy,rx,ry,col:(c.drawOval(sk.Rect.MakeLTRB(-rx,dy-ry,rx,dy+ry),stroke(INK,12)),c.drawOval(sk.Rect.MakeLTRB(-rx,dy-ry,rx,dy+ry),fill(col))); z(16,74,30,'8b95b6'); c.drawRect(sk.Rect.MakeLTRB(-50,-34,50,12),fill('a3aecb')); [c.drawPath(poly([(g*50,-34),(g*50,12)],False),stroke(INK,6)) for g in(-1,1)]; z(-34,50,21,'eef3ff'); a=(t-k)*24 if t<k+.14 else .5; c.drawPath(poly([(-34*math.cos(a),-34-13*math.sin(a)),(34*math.cos(a),-34+13*math.sin(a))],False),stroke(INK,10)); c.restore()
            if k<t<k+.35: v=(t-k)/.35; [c.drawPath(limb([(x+math.cos(q)*(80+90*v),yy-20+math.sin(q)*(44+50*v)),(x+math.cos(q)*(130+110*v),yy-20+math.sin(q)*(70+60*v))],[3,13*(1-v)+2]),fill('ffe27a',1-v)) for q in np.arange(0,6.28,.7)]
    s.prop(b_,'front'); [(s.sfx(k,'clang',1+i*.5),s.sfx(k,'thump',4),s.shake(k,13,.2)) for i,k in enumerate(K_)]; s.prop(lambda c,t:[(c.save(),c.translate(x,1090),c.scale(7,3.2),crackd(c,clamp((t-k)/.12),i+3,34,6,.6),c.restore()) for i,(x,k) in enumerate(zip((420,1000,1420,1900),K_)) if t>k],'back'); s.cam(0,.5,.62,1.05); s.cam(.02,.5,.66,1.24,dur=D)
@shot('C09','c09-0.10')
def _(s):   # wind back half a second
    elm(s,'side',0,.5,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; l=frozenl(s,yaw=-52,at=(.75,CY),look=(-.7,.3),pack=1); y=me(s,(.0,CY,0),yaw=70,emo='determined',look=(.7,.1),order=6); y.do(-1,dur=.01,R=(2,34,22,'open',0),L=(4,32,26,'open',0),lean=6,fLf=-16,fLp=-50,fRp=-50,hyaw=-62,hpitch=-10); m=.80
    tumble(y,.0,m,lambda u:(lerp(.05,-1.2,u),CY,.52+.35*math.sin(math.pi*u*.7)),86,72,h=.6); tumble(y,m+.12,D+.1,lambda u:(lerp(-1.2,.15,u),CY,lerp(.80,.50,u)),72,88,h=.6); bshad(s,y,.6,.3); s.gradecol=None; s.prop(lambda c,t:c.drawRect(SCREEN,fill('8f7af0',.28*(t<m+.12))),'screen')
    s.prop(lambda c,t:[c.drawPath(poly([(xx-60,yy),(xx+30,yy-52),(xx+30,yy+52)]),fill('ffffff',.92)) for xx in(180,290) for yy in(130,)] if t<m and int(t*7)%2==0 else None,'screen'); s.prop(lambda c,t:[c.drawRect(sk.Rect.MakeXYWH(0,(t*900+i*270)%1080,1920,10),fill('ffffff',.20)) for i in range(4)] if t<m else None,'screen')
    q=random.Random(5); DR=[(q.uniform(0,1920),q.uniform(0,1080),q.uniform(6,13)) for _ in range(70)]; s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeXYWH(x,(yy-t*420*(1 if t<m else -.25))%1080,r_*.8,r_*1.5),fill('eaf4ff',.85)) for x,yy,r_ in DR],'screen'); s.sfx(0,'timewarp',4); s.sfx(m+.1,'whoosh_soft',3); cm(s,0,.2,CY,.75,1.9); cm(s,.02,-.4,CY,.75,1.6,dur=m); cm(s,m+.1,.3,CY,.7,2.2,dur=D-m)
@shot('C09b','c09:wrap-0.12')
def _(s):   # got her
    s.plate('elm_side',blur=8,fg=False); W0=s.T; D=s.dur; k=.14; l=li(s,px=(1430,1500),ppm=900,yaw=-18,emo='scared',look=(-.5,.2),order=3,pack=1); mq(l); l.do(-1,dur=.01,R=(16,4,20,'open',0),L=(16,-6,20,'open',0)); y=me(s,px=(690,1560),ppm=860,yaw=62,hyaw=-30,emo='determined',look=(.6,-.1),order=5); y.do(-1,dur=.01,lean=26,rot=16,R=(6,-6,40,'open',0),L=(6,-6,40,'open',0)); y.touch(k-.08,'R',lambda t:l.bone('chest',t,(-13,-15,10)),.14,'open'); y.touch(k-.05,'L',lambda t:l.bone('chest',t,(13,-17,12)),.16,'open'); y.do(k,dur=.12,px=0) if 0 else None; l.do(k+.05,dur=.14,rot=-7,lean=-8,sh=6); l.do(W0('c09:waist')-.05,dur=.2,emo='shock',look=(-.6,.4),hroll=-8); mq(l,W0('c09:waist')-.05); rain3(s,130,.55); s.prop(lambda c,t:glow(c,2250,700,1300,'fff0b0',.30),'front'); s.sfx(k,'catch',5); s.sfx(k,'sigh_cloth',4); s.shake(k,14,.25); speed(s,.55,.5,k,k+.4,a=.6); s.cam(0,.44,.56,1.15); s.cam(k,.48,.55,1.36,dur=.10,ease='out'); s.cam(k+.12,.48,.55,1.5,dur=D,ease='lin')
@shot('C09c','c09:fling-0.12')
def _(s):   # flung
    elm(s,'side',160,.55,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; k=.12; y=me(s,(.1,CY,0),yaw=60,emo='determined',look=(.6,.4),bndl=0,order=6); body(y,-1,80,(.05,CY,.38),h=.6); body(y,k,86,(.10,CY,.22),.3,h=.6); y.do(-1,dur=.01,R=(2,20,28,'open',0),L=(4,18,30,'open',0),hyaw=-26); y.do(k,dur=.14,ease='out',R=(18,40,12,'open',0),L=(20,38,14,'open',0)); bshad(s,y,.6,.34); l=li(s,(.7,CY,0),yaw=30,emo='shock',order=4,pack=1); mq(l); l.do(-1,dur=.01,R=(28,16,4,'open',0),L=(28,20,4,'open',0),fRf=18,fLf=-14); tumble(l,k,D+.02,lambda u:(lerp(.75,1.35,u),lerp(CY,.9,u),lerp(.45,.42,u)+1.35*math.sin(math.pi*u)),20,-340,h=.45,n=22)
    s.prop(lambda c,t:[c.drawCircle(*pk(s,lerp(.75,1.35,v),lerp(CY,.9,v),lerp(.45,.42,v)+1.35*math.sin(math.pi*v))[:2],8*(1-(u-v)*2),fill('ffffff',.9)) for u in(clamp((t-k)/(D-k)),) for v in np.linspace(0,1,26) if u-.4<v<u-.06],'back'); vside(s,lambda t:lerp(4.9,3.2,t/D),-3.9,lean=lambda t:-1.5); lockon(s,y,'R',D-.5,sc=1.15); s.sfx(k,'whoosh_fast',5); s.sfx(k+.05,'kidscream',-6); s.shake(k,8,.2); cm(s,0,.6,CY,.9,1.7); cm(s,k,1.0,-1.0,1.1,1.42,dur=.7)
@shot('C09d','c09:the-0.05')
def _(s):   # soft wet grass
    elm(s,'side',150,.55,cx=1,cy=.6,w=3,d=.4); W0=s.T; D=s.dur; k=W0('c09:grass')-.02; l=li(s,(1.3,.9,0),yaw=30,emo='shock',order=4,pack=1,sit=.12,sitting=0); mq(l); l.do(-1,dur=.01,sitting=0,R=(28,16,4,'open',0),L=(28,20,4,'open',0)); tumble(l,-.05,k,lambda u:(lerp(.9,1.35,u),.9,lerp(1.25,.24,u*u)),-120,-360,h=.45,n=10); l.do(k+.01,dur=.01,rot=0,at=(1.42,.9,0),sitting=1,seat=.10,fwd=30,fside=12,lean=-14,R=(14,-34,-8,'flat',0),L=(14,-34,-8,'flat',0),emo='worried'); mq(l,k+.02); l.do(k+.02,dur=.10,ease='out',lift=.10); l.do(k+.12,dur=.12,ease='grav',lift=0); l.do(k+.45,dur=.25,look=(-.7,-.1),hyaw=-24,lean=-4); splashes(s,((k,lambda t:pk(s,1.38,.8,.05),2.4,30,-90,70),),'front','8fce78',1.2); splashes(s,((k,lambda t:pk(s,1.38,.8,.05),2.,18,-90,70),),'front','cfe6ff',1.1); s.sfx(k,'thump',4); s.sfx(k,'splat',-2); s.shake(k,10,.25); cm(s,0,1.3,.9,.7,2.7); cm(s,.02,1.35,.9,.5,3.0,dur=D)
@shot('C10','c10-0.10')
def _(s):   # the van goes by
    elm(s,'side',170,.55,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; k=W0('c10:screeches')-.15; y=lying(s,'closed',lv=0); y.do(-1,dur=.01,R=(10,26,8,'fist',0),L=(10,28,8,'fist',0)); mq(y); l=li(s,(1.42,.9,0),yaw=-10,emo='scared',look=(-.4,-.3),sit=.10,sitting=1,order=2,pack=1); l.do(-1,dur=.01,seat=.10,fwd=30,fside=12,R=(-6,-2,22,'open',0),L=(-6,-2,22,'open',0)); mq(l); X=lambda t:lerp(3.7,-9.5,clamp((t-k)/1.15)**.95) if t>k else lerp(5.0,3.7,smooth(t/k)); vside(s,X,-3.75,lean=lambda t:-2.2+math.sin(t*24)*.8); splashes(s,[(k+.10+i*.07,(lambda t,i=i:pk(s,X(k+.10+i*.07)+1.4,-3.3,.05)),4.2,12,-70,40) for i in range(14)],'front','b9c3d6',2.); s.prop(lambda c,t:[c.drawPath(limb([(lambda q:(q[0],q[1]))(pk(s,X(t)+2.6,-3.75,z)),(lambda q:(q[0],q[1]))(pk(s,X(t)+4.6+math.sin(i),-3.75,z))],[12,1]),fill('ffffff',.75)) for i,z in enumerate((.4,.9,1.4,1.9))] if t>k else None,'front'); s.sfx(k-.1,'car_pass',7); s.sfx(k,'shoe_squeak',7); s.sfx(k+.35,'shoe_squeak',5); s.sfx(k+.3,'splash',5); s.shake(k,20,.9); cm(s,0,.2,CY,.7,1.35); cm(s,k,.0,CY,.8,1.2,dur=.5)
@shot('C10b','c10:missing-0.10')
def _(s):   # three inches
    s.plate('elm_low',blur=8,fg=False); W0=s.T; D=s.dur; k=W0('c10:three')-.05; rain3(s,110,.5); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,930,PW,PH),fill('474d6c')),c.drawRect(sk.Rect.MakeLTRB(0,930,PW,952),fill('6d7599'))),'back'); y=me(s,px=(2560,960),ppm=1000,yaw=-20,bndl=0,order=3); y.do(-1,dur=.01,rot=90,wet=.9); y.px=(1000,900); y.tremble(0,D+.2,.7); lockon(s,y,'R',-9,sc=1.6)
    def tyre(c,t):
        x=PW+520-(t-.12)*2500 if t<.9 else PW+520-(t-.95)*2100; j=6*math.sin(t*50)
        if -700<x<PW+600: c.save(); c.translate(x,1010+j); wheelp(c,9.6,-t*900); c.restore(); [c.drawPath(limb([(x+360,800+i*110),(x+760,790+i*116)],[16,1]),fill('ffffff',.75)) for i in range(4)]
    s.prop(tyre,'front'); splashes(s,[(q,(lambda t,x=x:(x,1200,900)),3.6,26,-60,40) for q,x in((.35,1900),(.55,1400),(.75,800),(1.25,1900),(1.45,1300),(1.65,700))],'front','b9c3d6',2.)
    s.prop(lambda c,t:(lambda u:[c.drawPath(poly([(1300,yy),(1700,yy)],False),stroke('ffffff',10,.95*u)) for yy in(985,1085)]+[c.drawPath(poly([(1500,1000),(1500,1070)],False),stroke('ffd23f',12,u))]+[c.drawPath(poly([(1500-22,yy+g*24),(1500,yy),(1522,yy+g*24)],False),stroke('ffd23f',12,u)) for yy,g in((1000,1),(1070,-1))])(back(clamp((t-k)/.15))) if t>k and t>1.75 else None,'front'); s.sfx(.1,'car_pass',6); s.sfx(.15,'shoe_squeak',5); s.sfx(1.0,'whoosh_fast',4); s.sfx(1.9,'pop',-4); s.shake(.2,16,.6); s.shake(1.1,13,.5); s.cam(0,.5,.62,1.08); s.cam(.02,.52,.68,1.3,dur=D)
@shot('C11','c11-0.10')
def _(s):   # a brown wave
    elm(s,'side',160,.55,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; k=W0('c11:soaking')+.18; y=lying(s,'closed'); mq(y); y.do(-1,dur=.01,R=(10,26,8,'open',0),L=(10,28,8,'open',0)); y.do(k,dur=.10,lid=1,sh=9,hroll=10)
    def w(c,t):
        u=(t-.02)/(k+.08); 
        if 0<u<1.6:
            f=clamp(u); g=clamp((u-1)/.6); x0,y0,p=pk(s,-.0,CY-.7,0); H=1.35*p*math.sin(min(1,f)*math.pi*.62)*(1-g); n=22; P_=[(x0-1.7*p+3.4*p*i/n,y0+.22*p-H*(math.sin(math.pi*i/n)**.55)*(1+.07*math.sin(i*1.3+t*8))) for i in range(n+1)]; q=spline(P_+[(x0+1.7*p,y0+.3*p),(x0-1.7*p,y0+.3*p)],True,.12); c.drawPath(q,stroke(INK,10)); c.drawPath(q,fill('a7adc2')); c.save(); c.clipPath(q,sk.ClipOp.kIntersect,True)
            for dy,col in((.18,'9197b0'),(.42,'7f8399'),(.70,'8a837e')): z=sk.Path(q); z.offset(.08*p*math.sin(t*6+dy*9),dy*p); c.drawPath(z,fill(col,.85))
            c.restore(); FO=[(a[0],a[1]-4,p*(.05+.028*math.sin(i*2.1+t*11))) for i,a in enumerate(P_[1:-1])]; [c.drawCircle(a,b,r_+4,fill(INK)) for a,b,r_ in FO]; [c.drawCircle(a,b,r_,fill('f2f6ff')) for a,b,r_ in FO]
    s.prop(w,'front'); splashes(s,((k,lambda t:pk(s,.2,CY-.2,.1),3.4,50,-90,80),(k+.08,lambda t:pk(s,-.5,CY-.2,.1),2.8,30,-90,80)),'front','a3a7b8',2.); s.prop(lambda c,t:[(lambda u,yy:(c.drawOval(sk.Rect.MakeLTRB(x-r_,yy-r_*1.15,x+r_,yy+r_*1.15),fill('b9c0d6',.62)),c.drawOval(sk.Rect.MakeLTRB(x-r_,yy-r_*1.15,x+r_,yy+r_*1.15),stroke('eef3ff',4,.8)),c.drawCircle(x-r_*.3,yy-r_*.4,r_*.24,fill('ffffff',.95))))(t-k-.06,y_+60*max(0,t-k-.3)**1.5*r_/30) for x,y_,r_ in((240,190,42),(520,840,26),(830,150,24),(1420,230,50),(1660,700,34),(1180,900,22),(120,620,28)) if t>k+.06],'screen'); s.sfx(.0,'whoosh_soft',4); s.sfx(k,'splash',7); s.sfx(k+.05,'splat',2); s.sfx(k+.7,'drip2',2); s.shake(k,12,.3); cm(s,0,.0,CY,.65,1.7); cm(s,.02,.1,CY,.45,2.1,dur=D)
