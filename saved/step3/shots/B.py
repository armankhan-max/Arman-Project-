import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
CX,CY=.0,-2.7      # where Lily freezes
def flight(s,f,layer='mid'): s.prop(f,layer)
def corner(s,t0,dur,x0=19.2,y0=1.2,x1=13.,y1=-2.6,bang=1.): 
    """the van comes round the shop (seen from the front), tail out, then points at us"""
    def f(c,t):
        u=smooth((t-t0)/dur)
        if t<t0: return
        X,Y=lerp(x0,x1,u),lerp(y0,y1,math.sin(u*math.pi/2)); x,y,p=pk(s,X,Y,-.05); k=p/100; c.save(); c.translate(x,y); w=lerp(.55,1.,u); c.save(); c.scale(w,1); vanf(c,k,-7*math.sin(math.pi*u)*bang+1.5*math.sin(t*30)*(1-u),1,t); c.restore(); c.restore(); beams(c,x,y,k,.45,.8)
    s.prop(f,'back'); return f
@shot('B01','b01-0.10')
def _(s):   # halfway
    elm(s,'run',180,.55,cx=-4,cy=2.7,w=3,d=.9); W0=s.T; D=s.dur; y=me(s,(-7.4,2.75,0),yaw=0,emo='determined',look=(0,-.2),order=5); y.do(-1,dur=.01,R=(-13,-19,18,'flat',0),lean=8,sh=5); y.walk(-.4,D+.5,(-4.4,2.75,0),stride=.66,swing=.5); [(beep(s,y,.35+.62*i,-3,low=1),s.sfx(.35+.62*i,'splash',-6)) for i in range(3)]; splashes(s,[(.35+.62*i,(lambda t,i=i:pk(s,-6.6+.75*i,2.75,.02)),1.9,14,-90,60) for i in range(3)],'front','cfe6ff',1.1); cm(s,0,-6.6,2.75,1.0,1.25); cm(s,.02,-4.8,2.75,1.0,1.3,dur=D)
@shot('B01b','b01:hear-0.12')
def _(s):   # a scream
    y=ycu(s,'elm_run',yaw=-6,emo='tired',look=(0,-.5),z0=1.10,z1=1.20); W0=s.T; D=s.dur; k=W0('b01:scream')-.12; y.do(k,dur=.09,emo='shock',look=(.8,.1),hyaw=26,hpitch=-4,sh=9); mq(y,k); y.wob(k,k+.35,'hroll',4,9)
    def w(c,t):
        for i in range(5):
            u=(t-k-i*.10)/.55
            if 0<u<1: c.drawPath(arc(PW+80,560,200+1500*u,140,80),stroke('ffffff',16*(1-u)+2,.8*(1-u)))
    s.prop(w,'mid'); s.sfx(k,'kidscream',2); s.shake(k,10,.3); s.cam(k,.55,.47,1.55,dur=.12,ease='out'); s.cam(k+.13,.56,.47,1.66,dur=D,ease='lin')
@shot('B02','b02-0.10')
def _(s):   # it is Lily
    elm(s,'long',130,.5,cx=1,cy=-3); W0=s.T; D=s.dur; l=li(s,(3.2,-.9,0),yaw=-20,emo='worried',look=(-.2,.1),order=4,pack=1); l.do(-1,dur=.01,R=(6,30,8,'flat',-20),L=(6,30,8,'flat',-20)); l.wob(0,D,'side',1.4,1.1); speed(s,.5,.45,0,.22,a=.7); s.sfx(0,'whoosh_fast',3); cm(s,0,-3,-2.0,1.2,1.1); cm(s,.0,3.2,-.9,.62,4.6,dur=.20,ease='out'); cm(s,.21,3.2,-.9,.66,5.2,dur=D,ease='lin')
@shot('B03','b03-0.10')
def _(s):   # seven years old, no umbrella
    elm(s,'side',170,.55,cx=4,cy=2.6,w=4,d=.8); W0=s.T; D=s.dur; l=li(s,(5.3,2.6,0),yaw=-74,hyaw=26,emo='worried',look=(-.4,.2),order=5,pack=1); l.do(-1,dur=.01,R=(5,28,8,'flat',-20),L=(5,28,8,'flat',-20)); l.walk(-.3,D+.4,(2.3,2.5,0),stride=.62,swing=0); splashes(s,[(.2+.42*i,(lambda t,i=i:pk(s,4.9-.40*i,2.5,.02)),1.7,12,-90,60) for i in range(6)],'front','cfe6ff',1.); [s.sfx(.2+.42*i,'splash',-9) for i in range(6)]; l.jump(1.45,.16,.4); cm(s,0,4.7,2.6,.75,2.5); cm(s,.02,2.6,2.6,.75,2.25,dur=D,ease='lin')
@shot('B03b','b03:without-0.10')
def _(s):   # rain on the nose
    l=pcu(s,'lily','elm_run',y=1720,ppm=1150,yaw=14,emo='worried',look=(.2,.8),z0=1.10,z1=1.24,cy=.52,pack=1); W0=s.T; k=W0('b03:umbrella')+.12; l.do(-1,dur=.01,hpitch=-10,R=(8,34,8,'flat',-20),L=(8,34,8,'flat',-20)); l.do(k,dur=.09,lid=1,hpitch=8,sh=6); l.do(k+.2,dur=.2,lid=.1,hpitch=-4); splashes(s,((k,bpx(l,'head',(0,2,28)),1.6,16,-90,80),),'front','cfe6ff',1.); s.prop(lambda c,t:(lambda b:drop_(c,b[0],lerp(-60,b[1],((t-k+.30)/.30)**2),26,'bfe0ff') if k-.30<t<k else None)(bpx(l,'head',(0,2,28))(k)),'front'); s.sfx(k,'drip1',3); s.sfx(.2,'drip3',-2)
@shot('B04','b04-0.10')
def _(s):   # the wet kerb
    s.plate('elm_side',blur=7,fg=False); W0=s.T; D=s.dur; k=W0('b04:wet')+.10; l=li(s,px=(1000,1090),ppm=1500,yaw=-34,emo='scared',order=4); mq(l); l.do(-1,dur=.01,fRf=20,fRu=14); l.do(.10,dur=.14,ease='grav',fRf=14,fRu=0); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,1060,PW,PH),fill('4d5474')),c.drawRect(sk.Rect.MakeLTRB(0,1052,PW,1140),fill('c0c6da')),c.drawRect(sk.Rect.MakeLTRB(0,1130,PW,1146),fill('6a7196')),[c.drawOval(sk.Rect.MakeLTRB(x,1070,x+w,1096),fill('e6eefc',.8)) for x,w in((180,340),(820,520),(1620,380))]),'back'); rain3(s,120,.5); l.do(k,dur=.26,ease='in',fRf=96,fRu=30,fRp=36,lean=-24); l.do(k,dur=.3,ease='in',rot=20); splashes(s,((k,lambda t:(900,1080,700),2.6,24,-160,40),),'front','cfe6ff',1.4); s.prop(lambda c,t:[c.drawPath(poly([(1020-60*i-260*((t-k)*2%1),1098+16*i),(760-60*i-260*((t-k)*2%1),1098+16*i)],False),stroke('ffffff',8,.85)) for i in range(3)] if t>k else None,'mid'); s.sfx(k,'slide',3); s.sfx(k+.02,'shoe_squeak',4); s.sfx(.18,'splash',-6); s.shake(k,8,.2); s.cam(0,.45,.66,1.2); s.cam(.02,.43,.68,1.36,dur=D)
@shot('B04b','b04:right-0.10')
def _(s):   # out of nowhere
    elm(s,'long',130,.5,cx=2,cy=-3); W0=s.T; D=s.dur; k=W0('b04:delivery')-.05; corner(s,k,1.05); sk_=W0('b04:skids'); l=li(s,(2.6,-1.6,0),yaw=-120,hyaw=20,emo='scared',order=5,pack=1); l.do(-1,dur=.01,R=(26,2,6,'open',0),L=(26,8,6,'open',0),lean=6); l.wob(0,D,'sway',5,2.4); l.do(k+.5,dur=.15,yaw=170)
    s.prop(lambda c,t:[dust(c,*pk(s,lerp(18,13.2,smooth((t-k)/1.05))+.6*g,lerp(0,-2.6,smooth((t-k)/1.05))+g,.1)[:2],((t-k)*1.5+.2*j)%.6,60,7,'e6eefc',j) for g in(-1,1) for j in range(2)] if t>k+.1 else None,'back'); s.sfx(k-.05,'car_pass',4); s.sfx(sk_,'shoe_squeak',6); s.sfx(sk_+.2,'shoe_squeak',4); s.shake(sk_,14,.6); cm(s,0,6,-1.6,1.1,1.6); cm(s,k,13,-2.0,1.0,3.3,dur=1.0); cm(s,k+1.05,13,-2.4,1.0,3.9,dur=D)
@shot('B04c','b04:corner-0.10')
def _(s):   # rubber on water
    s.plate('elm_low',blur=10,fg=False); D=s.dur
    def f(c,t):
        j=7*math.sin(t*50); c.save(); c.translate(1150+j,640); c.rotate(-7); b=spline([(-900,-700),(900,-700),(900,60),(420,70),(330,-250),(0,-400),(-330,-250),(-420,70),(-900,60)],True,.08); c.drawPath(b,stroke(INK,26)); c.drawPath(b,fill('f7f5ee')); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-1200,-420,1200,-330),fill('3fa9a0')); c.drawRect(sk.Rect.MakeLTRB(-1200,-90,1200,200),fill('8b93b4')); c.restore(); a=arc(0,60,390,180,180); c.drawPath(a,stroke('3a3f63',34)); c.translate(0,80); wheelp(c,9.2,t*60); c.restore()
        for i in range(5): u=(t*2.4+i*.2)%1; dust(c,820-500*u,1010-40*i%90,u*.6,150,7,'eef3ff',i)
    s.prop(f,'mid'); spray(s,lambda t:(900,1000,620),0,D,4.4,12,-150,24,'cfe0f6',2.); s.prop(lambda c,t:[c.drawPath(poly([(1300,1010+18*i),(2304,1034+30*i)],False),stroke('2b2f4d',26,.55)) for i in(0,1)],'back'); s.sfx(0,'shoe_squeak',7); s.sfx(.05,'metalcreak',0); s.shake(0,16,.8); s.cam(0,.5,.55,1.12); s.cam(.02,.48,.58,1.26,dur=D)
@shot('B05','b05-0.10')
def _(s):   # down she goes
    elm(s,'side',160,.55,cx=0,cy=-2.7,w=3,d=.8); W0=s.T; D=s.dur; k=W0('b05:hits')-.02; l=li(s,(CX+.55,CY,0),yaw=-66,emo='scared',look=(-.6,0),order=5,pack=1); l.do(-1,dur=.01,lean=20,R=(20,10,24,'open',0),L=(18,14,22,'open',0),fRf=-30,fRu=20); l.do(-.01,dur=k,ease='grav',at=(CX+.1,CY,0)); floorpose(l,k-.14,'prone',.14,'grav'); mq(l); l.do(k+.12,dur=.1,emo='hurt'); mq(l,k+.12); l.touch(k-.1,'R',(CX-.32,CY-.15,.03),.1,'flat'); l.touch(k-.1,'L',(CX-.36,CY+.15,.03),.1,'flat')
    impact(s,k,(CX+.16,CY-.2,.12),190); splashes(s,((k,lambda t:pk(s,CX+.05,CY-.2,.02),2.6,34,-90,70),),'front','cfe6ff',1.4); s.sfx(k,'splash',4); s.sfx(k,'thump',4); s.shake(k,15,.3); cm(s,0,.3,CY,.55,2.2); cm(s,k,.05,CY,.35,2.9,dur=.1,ease='out'); cm(s,k+.12,.05,CY,.35,3.15,dur=D,ease='lin')
def frozenl(s,yaw=70,at=(CX,CY),emo='scared',look=(.6,.1),**k): 
    l=li(s,(at[0],at[1],0),yaw=yaw,emo=emo,look=look,sit=.12,sitting=1,order=4,**k); floorpose(l,-9,'sit'); l.do(-5,dur=.01,hyaw=0,seat=.10,fwd=30,R=(12,-34,-10,'flat',0),L=(12,-34,-10,'flat',0),lean=-10); mq(l); l.tremble(0,s.dur+.3,.8); return l
@shot('B06','b06-0.10')
def _(s):   # the driver's view
    elm(s,'longr',150,.55,cx=1,cy=-3); W0=s.T; D=s.dur; l=frozenl(s,yaw=8,at=(.1,-2.9),look=(0,.3),pack=1); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((960,760),900,[skc('fff0b0',.10+.30*smooth(t/D)),skc('fff0b0',0)]))),'screen'); s.prop(lambda c,t:(c.drawPath(poly([(0,1080),(0,930),(520,1000),(1400,1000),(1920,930),(1920,1080)]),fill('2b2f4d')),c.drawPath(poly([(0,930),(520,1000),(1400,1000),(1920,930)],False),stroke(INK,12)),[c.drawPath(limb([(x,1010),(x+720*math.cos(a),1010+720*math.sin(a))],[10,5]),fill('2b2440')) for x in(560,1240) for a in(math.radians(-90+44*math.sin(t*7)),)]),'screen'); s.sfx(0,'car_pass',0); s.sfx(.1,'heartbeat',4); s.sfx(1.2,'heartbeat',5); cm(s,0,.5,-2.9,.75,1.15); cm(s,.02,.1,-2.9,.60,2.1,dur=D,ease='in')
@shot('B06b','b06:staring-0.10')
def _(s):   # two suns in her eyes
    l=pcu(s,'lily','elm_low',y=1700,ppm=1200,yaw=10,emo='scared',look=(0,.05),z0=1.20,z1=1.52,cy=.50,pack=1); W0=s.T; mq(l); l.tremble(0,s.dur+.2,1.2); s.light(fn=lambda t:dict(tint=(1.0,.97,.88),rim=(1,.95,.6))); s.prop(lambda c,t:[glow(c,x,1330,900,'fff0b0',.10+.16*smooth(t/s.dur)) for x in(760,1540)],'front')
    def e(c,t):
        for g in(-1,1): x,y,p=bpx(l,'head',(g*8.6,1.5,25))(t); [glow(c,x+d,y,p*.05,'fff6d0',.95) for d in(-p*.018,p*.018)]
    s.prop(e,'front'); s.sfx(0,'heartbeat',6); s.sfx(.55,'heartbeat',6)
@shot('B06c','b06:thirty-0.10')
def _(s):   # thirty feet
    elm(s,'long',150,.55,cx=1,cy=-3); W0=s.T; D=s.dur; l=frozenl(s,yaw=176,at=(.2,-2.75),pack=1)
    def v(c,t): X=lerp(12.6,8.6,(t/D)**1.2); x,y,p=pk(s,X,-2.9,-.05); k=p/100; beams(c,x,y,k,.45,1.); c.save(); c.translate(x,y); vanf(c,k,2.2*math.sin(t*17),1,t); c.restore(); beams(c,x,y,k,.32,.8)
    s.prop(v,'back'); [s.prop(lambda c,t,i=i:(lambda u:c.drawPath(poly([pk(s,1.4+i*1.15,-1.2,0)[:2],pk(s,1.75+i*1.15,-1.2,0)[:2]],False),stroke('ffffff',14*u,.9)) if u>0 else None)(back(clamp((t-.05-i*.07)/.12))),'back') for i in range(6)]; s.sfx(0,'car_pass',4); s.sfx(.2,'shoe_squeak',4); s.shake(.1,8,1.2); cm(s,0,1.5,-2.8,.8,1.7); cm(s,.02,2.5,-2.85,.9,2.15,dur=D)
@shot('B07','b07-0.10')
def _(s):   # look down
    y=ycu(s,'elm_run',yaw=8,emo='shock',look=(.6,.1),z0=1.22,z1=1.32); W0=s.T; k=W0('b07:down')-.05; mq(y); y.do(k,dur=.22,look=(.05,-1.),hpitch=14,emo='worried'); s.sfx(.1,'heartbeat',5); s.sfx(.9,'heartbeat',5); s.cam(k,.5,.55,1.42,dur=.4); s.cam(k+.42,.5,.57,1.52,dur=s.dur,ease='lin')
@shot('B07b','b07:Eighteen-0.10')
def _(s): cnt(s,'elm_low',18,None,hot=RED,z0=1.05,z1=1.26); [s.sfx(.05+.5*i,'beep_low',3) for i in range(3)]; s.shake(.05,9,.2); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.16*max(0,math.sin(t*12)))),'screen')
PATH=trail(-3.5,2.4,-.5,-2.2,18,.15)
def girl_(s,at,**k): return me(s,at,**k)
@shot('B08','b08-0.10')
def _(s):   # the plan, drawn on the road
    elm(s,'wide',150,.5,cx=-1,cy=-2,w=5,d=3); W0=s.T; D=s.dur; l=frozenl(s,yaw=60,pack=1); y=me(s,(-3.9,2.6,0),yaw=50,emo='worried',look=(.6,-.3),order=3); prints(s,PATH,.10,.055,k=2.0); [s.sfx(.10+i*.11,'pop',-8) for i in range(9)]; cm(s,0,-2.6,1.2,.6,1.5); cm(s,.02,-1.3,-.4,.5,1.75,dur=D)
@shot('B08b','b08:grab-0.10')
def _(s):   # and what it would take
    elm(s,'side',130,.45,cx=0,cy=-2.6); W0=s.T; D=s.dur; dreamy(s); d=W0('b08:dive')-.05; l=frozenl(s,yaw=-60,at=(.35,CY),emo='worried',look=(-.5,.2),pack=1); y=me(s,(-2.6,CY-.05,0),yaw=80,emo='determined',order=5); y.walk(-.2,.62,(-.35,CY-.05,0),run=True); y.do(.60,dur=.2,R=(2,-22,34,'open',0),L=(4,-24,34,'open',0),lean=26)
    for a,(x0,x1) in((y,(-.35,1.25)),(l,(.35,2.05))): tumble(a,d,d+.62,lambda u,x0=x0,x1=x1:(lerp(x0,x1,u),lerp(CY,.95,u),.55+1.1*math.sin(math.pi*u)*.8),0,110 if a is y else 80,h=.6)
    s.prop(lambda c,t:[c.drawCircle(*pk(s,lerp(-.1,2.1,u),lerp(CY,.95,u),.62+.95*math.sin(math.pi*u))[:2],9,fill('ffffff',.95)) for u in np.linspace(0,1,12) if u<(t-d+.25)/.6],'back'); s.sfx(.3,'whoosh_soft',2); s.sfx(d,'whoosh_fast',3); cm(s,0,-.8,CY,.8,1.55); cm(s,.02,.7,-1.2,.9,1.35,dur=D)
@shot('B09','b09-0.10')
def _(s):   # eighteen of twenty-five
    s.plate('elm_low',blur=14,fg=False); W0=s.T; D=s.dur; n5=W0('b09:twenty')-.05; s.prop(lambda c,t:c.drawRect(SCREEN,fill('1b1550',.62)),'screen')
    def f(c,t):
        for i in range(25):
            x=300+(i%9)*165+(0 if i<18 else 165); y_=330+(i//9)*245; k=.02+i*.022 if i<18 else n5-.25+(i-18)*.05; u=back(clamp((t-k)/.16))
            if t<k: continue
            c.save(); c.translate(x,y_); c.rotate(8 if i%2 else -8); c.scale(6.2*u,6.2*u)
            if i<18: shoeprint(c,1.,'7dffb0',.95)
            else:
                a=.45+.55*abs(math.sin((t-n5)*7)); s1=spline([(-5,-3),(-6,-12),(0,-18),(6,-12),(5,-3),(0,0)]); s2=spline([(-4,3),(4,3),(4.6,10),(0,13),(-4.6,10)]); [(c.drawPath(q,fill(RED,.20*a)),c.drawPath(q,sk.Paint(AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=1.3,Color=skc(RED,a),PathEffect=sk.DashPathEffect.Make([3.,2.2],t*6)))) for q in(s1,s2)]
            c.restore()
    s.prop(f,'screen'); [s.sfx(.02+i*.066,'pop',-10) for i in range(6)]; [s.sfx(n5-.2+i*.35,'beep_low',2) for i in range(2)]; s.sfx(n5-.1,'sad_hit',-6); rain3(s,60,.35,far=0); s.cam(0,.5,.5,1.04); s.cam(.02,.5,.5,1.14,dur=D,ease='lin')
@shot('B10','b10-0.10')
def _(s):   # no hesitation
    y=ycu(s,'elm_run',yaw=0,emo='worried',look=(0,-.6),z0=1.3,z1=1.7,cy=.44); W0=s.T; k=W0("b10:hesitate")-.08; y.do(k,dur=.10,emo='determined',look=(0,0),browd=0,lid=.16); mq(y,k); y.do(-1,dur=.01,hpitch=8); y.do(k,dur=.12,hpitch=0); s.prop(lambda c,t:[PR.sparkle(c,*bpx(y,'head',(12,6,26))(t)[:2],70*max(0,1-abs(t-k-.2)/.2),1,'ffffff')],'front'); s.sfx(k,'whoosh_soft',2); s.sfx(k+.1,'magic_shimmer',-10); s.sfx(.1,'heartbeat',5)
@shot('B10b','b10:You#2-0.10')
def _(s):   # heel up
    y=feetcu(s,'elm_run',x=1060,y=1120,ppm=1400,blur=7,yaw=64,bndl=.17,wet=.9); W0=s.T; D=s.dur; k=W0('b10:calculate')+.05; mq(y); rain3(s,110,.5); y.do(-1,dur=.01,fLf=-18,fRf=16); y.do(.12,dur=.4,crouch=.24,lean=26,fLf=-44,fLp=-42,fLu=6,fRf=26); y.tremble(k,D+.2,.7); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(500,1090,1760,1220),fill('8fb0dc',.45)),'back'); ringp(s,.5,900,1150,380); wsp(s,.5,900,1140,640,1.5,14); s.sfx(.5,'shoe_squeak',0); s.sfx(k,'metalcreak',-12); s.cam(0,.46,.60,1.15); s.cam(.02,.44,.70,1.42,dur=D)
def sprint(s,x0,x1,y0=2.7,yaw=None,D=None,**k): y=me(s,(x0,y0,0),emo='determined',order=5,**k); y.do(-1,dur=.01,lean=20); y.walk(-.3,(D or s.dur)+.3,(x1,y0,0),run=True); return y
def wsteps(s,y_,x0,x1,y0,D,per=.27,ph=.1,v=2.6,g=-2,col='cfe6ff',big=1.3):
    X=lambda t:lerp(x0,x1,(t+.3)/(D+.6)); n=int((D-ph)/per)+1; splashes(s,[(ph+i*per,(lambda t,i=i:pk(s,X(ph+i*per),y0-.05,.02)),v,16,-90,64) for i in range(n)],'front',col,big); [s.sfx(ph+i*per,'splash',g-3*(i%2)) for i in range(n)]
@shot('B11','b11-0.10')
def _(s):   # gone
    elm(s,'run',190,.6,cx=-5,cy=2.7,w=4,d=.9); W0=s.T; D=s.dur; k=W0('b11:tear')-.06; y=me(s,(-9.6,2.75,0),yaw=0,emo='determined',order=5); y.do(-1,dur=.01,crouch=.16,lean=22,R=(6,-20,20,'fist',0),L=(6,-24,-14,'fist',0)); y.do(k,dur=.12,crouch=0); y.walk(k,D+.35,(-5.0,2.75,0),run=True); splashes(s,[(k+.02+i*.26,(lambda t,i=i:pk(s,-9.4+1.1*i,2.75,.02)),2.8,20,-90,64) for i in range(5)],'front','cfe6ff',1.4); [s.sfx(k+.02+i*.26,'splash',-1) for i in range(5)]; speed(s,.5,.45,k,a=.45); s.sfx(k,'whoosh_fast',4); s.shake(k,10,.3); cm(s,0,-9.4,2.75,.8,1.9); cm(s,k,-9.2,2.75,.8,2.0,dur=.2); cm(s,k+.2,-6.0,2.75,.95,1.35,dur=D-k)
@shot('B11b','b11:flooded-0.15')
def _(s):   # through the flood
    s.plate('elm_run',blur=8,fg=False); W0=s.T; D=s.dur; y=me(s,px=(1130,1120),ppm=1250,yaw=62,wet=1.,order=4); rain3(s,120,.55); n=int(D/.27)+1; y.do(-1,dur=.01,lean=16)
    for i in range(n):
        f,g='RL'[i%2],'LR'[i%2]; t0=i*.27; y.do(t0,dur=.13,**{f'f{f}f':34,f'f{f}u':0,f'f{f}p':0,f'f{g}f':-46,f'f{g}u':40,f'f{g}p':-60}); y.do(t0+.14,dur=.13,**{f'f{f}f':-30,f'f{f}u':8,f'f{f}p':-30,f'f{g}f':10,f'f{g}u':34,f'f{g}p':-20}); wsp(s,t0+.10,1260,1150,900,3.2,24); ringp(s,t0+.10,1260,1160,420,n=2); s.sfx(t0+.10,'splash',0); beep(s,y,t0+.12,-3,low=1)
    y.wob(0,D,'bob',4,3.7); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,1100,PW,PH),fill('8fb0dc',.55)),[c.drawPath(limb([(PW-((t*2600+i*470)%2900),1120+i*24),(PW-((t*2600+i*470)%2900)+420,1120+i*24)],[7,1]),fill('ffffff',.8)) for i in range(6)]),'back'); s.shake(0,8,2.); s.cam(0,.5,.64,1.24); s.cam(.02,.5,.66,1.36,dur=D)
@shot('B11c','b11:legs-0.10')
def _(s):   # as fast as they carry
    elm(s,'side',190,.6,cx=-1,cy=2.6,w=5,d=.8); D=s.dur; y=sprint(s,-3.6,1.7,yaw=86); wsteps(s,y,-3.6,1.7,2.7,D); speedl(s,0,D+1,2.2,(.3,1.6),1.2,vx=9,X0=-5,X1=3); s.sfx(0,'footsteps_run',3); cm(s,0,-2.6,2.7,.9,2.2); cm(s,.02,1.2,2.7,.9,2.0,dur=D,ease='lin')
