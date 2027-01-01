import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
W5=os.path.expanduser('~/glassgirl/films/blink5')
YW=(40.35,.45,0); NW=(39.15,.75,0)
def watch(s_):
    def f(c,a=None,h=None,ang=0): c.save(); c.translate(0,-7); c.scale(1.5,1.5); R(c,-2.5,-17,5,5,1,'ffd25a',2.2); c.drawCircle(0,-4,9.5,stroke(INK,3)); c.drawCircle(0,-4,9.5,fill('ffffff')); c.drawCircle(0,-4,9.5,stroke('ffb52e',2.6)); c.drawLine(0,-4,0,-10,stroke('ff3a50',1.6)); c.restore()
    return f
def trains(s,a,k=1.): a.blinks=[]; a.do(-1,dur=.01,eye=1.15+.2*k,lid=0,red=.25*k)
def drop(s,a,k,g=1,layer='front'):
    """one tear runs down"""
    def f(c,t):
        u=(t-k)/1.0
        if 0<u<1: p=a.bone('head',t,(g*9.5,-7-16*u*u,24))[1:3]; q=a.bone('head',t,(0,24,0)); r=math.hypot(q[1]-a.bone('head',t,(0,0,0))[1],q[2]-a.bone('head',t,(0,0,0))[2])*.11; d=spline([(0,-r*1.5),(r*.8,0),(0,r*.8),(-r*.8,0)],True,.16); c.save(); c.translate(*p); c.drawPath(d,stroke(INK,r*.35)); c.drawPath(d,fill('8fd8ff')); c.drawCircle(-r*.25,-.1*r,r*.2,fill('ffffff')); c.restore()
    s.prop(f,layer)
@shot('F01','f01-0.16')
def _(s):   # four days of practice
    s.plate('frz_wall'); D=s.dur; W0=s.T; e=D; day=lambda t:min(3.999,4*smooth((t+.02)/(D*.92))); dark(s,lambda t:.62*max(0,math.sin((day(t)%1)*math.tau-1.2)) if t<D*.93 else 0); y=s.actor('tum',YW,yaw=64,emo='determined',order=3,cast='tumn'); trains(s,y,.5); n=nad(s,NW,yaw=50,emo='curious',order=4); y.do(-1,dur=.01,pose='hips'); n.do(-1,dur=.01,R=(2,2,30,'grip',0)); n.hold(-1,'R',watch(''))
    for i in range(4): u=.1+D*.23*i; n.do(u,dur=.18,hyaw=(-20,10,-10,0)[i],hpitch=(6,-4,8,0)[i],lean=(8,0,10,2)[i]); y.do(u,dur=.18,lean=(4,12,2,8)[i],pose=('hips','rest','crossed','hips')[i])
    def num(c,t):
        d=int(day(t)); f=day(t)-d; z=1+.35*max(0,1-f/.15); c.save(); c.translate(420,330); R(c,-120,-130,240,250,30,'ffffff',13); R(c,-120,-130,240,66,26,'ff5a48',10); [R(c,x,-158,20,56,10,'e9ecfa',8) for x in(-66,46)]; c.scale(z,z); txt(c,str(d+1),0,92,150,'2a1f6a'); c.restore()
    s.prop(num,'screen'); [s.sfx(.08+D*.23*i,'whoosh_soft',-12) for i in range(4)]; [s.sfx(.1+D*.23*i,'pop',-7) for i in range(4)]; x=s.project(39.8,.6,1.1); s.cam(0,x[0]-90,x[1]-40,1.15); s.cam(0,x[0]-60,x[1]-50,1.3,dur=D)
@shot('F02','f01:stare-0.14')
def _(s):   # nose to a blank wall
    s.plate('frz_wall',blur=1); D=s.dur; W0=s.T; y=s.actor('tum',(40.72,.35,0),yaw=72,emo='blank',order=3,cast='tumn'); trains(s,y,1); y.do(-1,dur=.01,pose='rest',lean=5); y.do(.1,dur=.5,lean=12,eye=1.4); n=nad(s,(39.75,.75,0),yaw=60,emo='curious',order=2); n.do(-1,dur=.01,pose='chin'); n.do(W0('f01:blank'),dur=.3,lean=12,hroll=8,look=(.6,0)); s.sfx(.05,'clock_ticks',-1); s.sfx(W0('f01:blank')+.1,'wind_soft',-4); y.tremble(.6,D,.4); hcam(s,y,1.3,1.7,dy=(40,25),dx=(-30,-20))
def gust(s,a,n=34,w=(-1500,120),layer='front',seed=2,x0=None):
    """cold air and little flakes rolling out of the freezer"""
    q=random.Random(seed); E=[(q.random(),q.uniform(-1,1),q.uniform(.4,1.3)) for _ in range(n)]
    def f(c,t):
        for i,(p,b,z) in enumerate(E):
            u=(t*.55*z+p)%1; x,y=a(t,u,b); al=math.sin(u*math.pi); c.drawCircle(x,y,(60+110*u)*z,fill('eafaff',.20*al,blur=34)) if i%2 else None
            if i%3==0: c.save(); c.translate(x+30*math.sin(t*3+i),y); c.rotate(t*90+i*40); r=15*z; [c.drawLine(-r*math.cos(k),-r*math.sin(k),r*math.cos(k),r*math.sin(k),stroke('ffffff',4*z,.95*al)) for k in(0,1.047,2.094)]; c.restore()
    s.prop(f,layer)
@shot('F03','f02-0.14')
def _(s):   # in front of an open freezer
    s.plate('frz_wide'); D=s.dur; W0=s.T; y=s.actor('tum',(-.05,1.45,0),yaw=118,emo='determined',order=3,cast='tumn'); trains(s,y,.7); n=nad(s,(-1.35,1.25,0),yaw=95,emo='worried',order=2); n.do(-1,dur=.01,pose='brace' if 0 else 'hug'); n.tremble(0,D,1.2); y.do(-1,dur=.01,pose='rest',lean=4,hyaw=-14); y.tremble(.2,D,.6); a=s.project(.35,2.6,1.9); b=s.project(-.5,1.0,.2); gust(s,lambda t,u,v:(lerp(a[0],b[0],u)+v*330,lerp(a[1],b[1],u*u)+v*60),30); s.sfx(0,'vending_hum',-2); s.sfx(0,'steamhiss',-15); x=s.project(-.5,1.4,1.2); s.cam(0,x[0]+60,x[1]+30,1.1); s.cam(0,x[0]+40,x[1]+10,1.3,dur=D)
@shot('F04','f02:freezers-0.14')
def _(s):   # the freezer's view of her
    s.plate('frz_in'); D=s.dur; y=s.actor('tum',(0,1.35,0),yaw=180 if 0 else s.face_yaw((0,1.35,0)) if hasattr(s,'face_yaw') else 0,emo='determined',order=2,cast='tumn'); trains(s,y,1); y.do(-1,dur=.01,pose='hug',lean=6,mopen=0); y.tremble(0,D,1.3); k=.25; x=y.bone('head',0,(0,0,20))[1:]
    gust(s,lambda t,u,v:(960*PW/1920+v*PW*.45*(1.2-u),PH*.06+u*PH*.8),30,seed=5)
    def frost(c,t):
        u=smooth((t+.15)/.9)
        for g,q in((-1,0),(1,3)):
            p=y.bone('head',t,(g*12,-7,22)); c.drawCircle(p[1],p[2],46*u,fill('9fe0ff',.5*u,blur=16))
        for i in range(5): p=y.bone('head',t,((i-2)*6,-20.5-.8*abs(i-2)*-1,18)); h=(26+10*((i*7)%3))*u; w=7; q=poly([(p[1]-w,p[2]-4),(p[1]+w,p[2]-4),(p[1],p[2]+h)]); c.drawPath(q,stroke(INK,5)); c.drawPath(q,fill('c8f2ff'))
    s.prop(frost,'front'); s.sfx(0,'doorrattle',-15); s.sfx(.1,'wind_soft',-2); hcam(s,y,1.15,1.35,dy=(60,40))
@shot('F05','f03-0.12')
def _(s):   # every time the eyes burn
    s.plate('frz_wall',blur=6); D=s.dur; W0=s.T; y=s.actor('tum',(40.0,-.25,0),yaw=0,emo='worried',order=3,cast='tumn'); trains(s,y,1); k=W0('f03:burn')-.12; y.do(-1,dur=.01,red=.3,mopen=0); y.do(k-.5,dur=.7,red=1.,eye=1.45,emo='scared',mopen=0); y.tremble(k-.2,D,1.); s.sfx(k-.1,'steamhiss',-10); s.sfx(k-.3,'heartbeat',-4)
    def fl(c,t):
        for g in(-1,1):
            p=y.bone('head',t,(g*10.5,11,22)); u=back(clamp((t-k-.06*(g>0))/.25),1.3)
            if u<=0 or t<k: continue
            c.save(); c.translate(p[1],p[2]); z=1.55*u; c.scale(z,z)
            for (h,w,col) in((92,36,'ff5a3c'),(64,25,'ffa23c'),(36,14,'ffe27a')): a=7*math.sin(t*17+g+h); q=spline([(0,4),(-w,-h*.22),(-w*.55+a*.4,-h*.62),(a,-h),(w*.55+a*.5,-h*.55),(w,-h*.2)],True,.15); (c.drawPath(q,stroke(INK,10)) if h==92 else None); c.drawPath(q,fill(col))
            c.restore()
    s.prop(fl,'front'); hcam(s,y,1.35,1.65,dy=(20,5))
@shot('F06','f03:nadia-0.14')
def _(s):   # pssst
    s.plate('frz_wall',blur=1); D=s.dur; W0=s.T; y=s.actor('tum',(40.25,.35,0),yaw=16,emo='scared',order=2,cast='tumn'); trains(s,y,1); y.do(-1,dur=.01,red=.9,mopen=0,pose='rest'); n=nad(s,(39.20,.25,0),yaw=66,emo='determined',order=3); k=W0('f03:mists')-.05; n.do(-1,dur=.01,R=(4,-14,26,'grip',0),L=(0,-22,22,'relax',0)); n.hold(-1,'R',sprayb(1.1)); n.do(.05,dur=.3,R=(4,13,37,'grip',0),lean=8,emo='happy'); T_=[k+.42*i for i in range(6) if k+.42*i<D-.1]; src=lambda t:(lambda p:(p[1]+48,p[2]-50))(n.bone('hand',t,(0,0,0)) if 0 else n.bone('neck',t,(0,0,0))) ; 
    def sp(t): p=s.project(39.70,.12,1.235); return p
    [mist(s,sp,lambda t:y.bone('head',t,(-8,-6,24))[1:3],a,a+.16,46,w=110,r=17,seed=i) for i,a in enumerate(T_)]; [s.sfx(a,'steamhiss',-7) for a in T_]; y.do(k+.15,dur=.5,red=.25,emo='happy',eye=1.3); y.do(k+.1,dur=.08,hpitch=-5); y.do(k+.25,dur=.3,hpitch=0); [n.do(a-.03,dur=.07,L=None) if 0 else n.do(a-.03,dur=.07,lean=10) or n.do(a+.10,dur=.15,lean=7) for a in T_]; x=s.project(39.85,.3,1.35); s.cam(0,x[0],x[1]+10,1.55); s.cam(0,x[0]+20,x[1],1.8,dur=D)
@shot('F07','f03:cheeks-0.14')
def _(s):   # cool drops on the cheeks, still not one blink
    s.plate('frz_wall',blur=6); D=s.dur; W0=s.T; y=s.actor('tum',(40.0,-.25,0),yaw=0,emo='happy',order=3,cast='tumn'); trains(s,y,1); k=W0('f03:keep')-.1; y.do(-1,dur=.01,red=.3,mopen=0); y.do(k,dur=.3,emo='determined',eye=1.42,red=.15,mopen=0); q=random.Random(6); P_=[(q.choice((-1,1))*q.uniform(9,19),q.uniform(-16,-1),q.uniform(.6,1.2),q.uniform(0,.5)) for _ in range(16)]
    def dr(c,t):
        for a,b,z,ph in P_: p=y.bone('head',t,(a,b-max(0,t-ph)*2.2*z,21)); r=11*z; c.drawCircle(p[1],p[2],r,stroke('3a7ac8',4)); c.drawCircle(p[1],p[2],r,fill('b8ecff')); c.drawCircle(p[1]-r*.3,p[2]-r*.3,r*.3,fill('ffffff'))
    s.prop(dr,'front'); mist(s,lambda t:(300*PW/1920,PH*.55),lambda t:y.bone('head',t,(-10,-6,24))[1:3],-.1,.12,50,w=110,r=17); s.sfx(0,'steamhiss',-9); s.sfx(k,'heartbeat',-3)
    def clk(c,t): v=int(lerp(61*60,74*60+36,smooth((t-.1)/(D*.8)))); c.save(); c.translate(1520,235); c.rotate(3); R(c,-250,-95,500,190,34,'1a1238',13); seg7(c,f'{v//60:02d}:{v%60:02d}',0,-58,116,'5aff9a',off='173a2c'); c.restore()
    s.prop(clk,'screen'); hcam(s,y,1.15,1.4,dy=(50,25),dx=(100,110))
def eyepic(c,t,w=880,h=570):
    """her eye, live"""
    c.save(); c.translate(w/2,h*.30); eyei(c,0,0,150,1.1,'ffffff','2fa8d8'); c.restore()
def scrn(s,t0,pic=None,col='ff4a3c',run=True,stop=None):
    """the countdown to the start on the towering screen. t0 = seconds left when the shot starts"""
    def f(c,t):
        v=max(0,t0-t) if run else t0; n=math.ceil(v-1e-6); ledscr(c,t,880,570,f'{n//60:02d}:{n%60:02d}',col,max(0,1-((-v)%1)*5) if run else 0,pic)
    bigscr(s,f)
TO=174.60
def left(s): return TO-s.t0
def stagepair(s,ye='determined',ne='nervous',**k):
    y=s.actor('tum',(0,10.3,1.0),yaw=0,emo=ye,order=-1,cast='tumz',**k); n=nad(s,(-1.5,10.5,1.0),yaw=10,emo=ne,order=-2); y.blinks=[]; return y,n
@shot('F08','f04-0.18')
def _(s):   # saturday afternoon: the whole square is full
    s.plate('plaza_wide'); D=s.dur; W0=s.T; scrn(s,left(s)); mob(s,(-9.5,9.5,-8.5,7.2),150,180,seed=3,hop=.07); stagepair(s); s.sfx(0,'crowd_murmur',-2); s.sfx(.2,'crowd_cheer',-11); x=s.project(0,11,3.6); s.cam(0,.5,.52,1.0); s.cam(0,x[0],x[1]+120,1.55,dur=D)
@shot('F09','f04:packed-0.14')
def _(s):   # packed
    s.plate('plaza_rev'); D=s.dur; W0=s.T; mob(s,(-8,8,-8,7.6),135,0,emo=('happy','laugh','wow','grin'),seed=5,hop=.09,pose=('cheer','up','rest','upR','wave','rest')); s.sfx(0,'crowd_cheer',-8); s.cam(0,.47,.52,1.5); s.cam(0,.44,.55,1.28,dur=D)
@shot('F10','f04:cameras-0.14')
def _(s):   # cameras
    s.plate('plaza_van',blur=5); D=s.dur; W0=s.T; q=[]
    for i,(x,yy,em) in enumerate(((78.9,-1.3,'determined'),(80.25,-1.1,'curious'),(79.62,-.2,'grin'))):
        a=npc(s,7+i*5,(x,yy,0),yaw=(28,-30,10)[i],emo=em,order=(3,4,1)[i]); a.do(-1,dur=.01,R=(-5,8,26,'grip',0),L=(-3,-6,24,'grip',0)); a.hold(-1,'R',(lambda i:lambda c,a=None,h=None,ang=0:tvcam(c,1.0,(1,-1,1)[i],0))(i)); q.append(a); a.wob(0,D,'sway',2,1.1+.3*i)
    [s.sfx(.1+.22*i,'shutter',-5) for i in range(4)]; fl=[(.12,.25,.35),(.36,.7,.3),(.55,.48,.42)]
    s.prop(lambda c,t:[c.drawCircle(a*1920,b*1080,360,sk.Paint(Shader=sk.GradientShader.MakeRadial((a*1920,b*1080),360,[sk.Color(255,255,255,int(255*max(0,1-abs(t-k)/.09))),sk.Color(255,255,255,0)]),BlendMode=sk.BlendMode.kPlus)) for k,a,b in fl if abs(t-k)<.09],'screen'); x=s.project(79.6,-1.3,1.25); s.cam(0,x[0],x[1],1.2); s.cam(0,x[0]+40,x[1]-10,1.35,dur=D)
@shot('F11','f04:news-0.14')
def _(s):   # news vans, reporters
    s.plate('plaza_van'); D=s.dur; W0=s.T; a=npc(s,3,(78.75,-.5,0),yaw=24,emo='happy',order=3); b=npc(s,14,(80.35,-.8,0),yaw=-20,emo='happy',order=4)
    for i,(p,co) in enumerate(((a,'ff5a4a'),(b,'3f8fe8'))): p.do(-1,dur=.01,R=(-2,-2,26,'grip',0),L=(10,-4,30,'open',0)); p.hold(-1,'R',micp(co)); setattr(p,'mcap',.7); [p.do(.02+.13*j+.05*i,dur=.09,mopen=(.5,.08,.35,.12)[(j+i)%4]) for j in range(7)]; p.wob(0,D,'hroll',5,1.7+.4*i); p.nod(.2+.3*i,2,6)
    s.sfx(0,'car_pass',-10); s.sfx(.1,'crowd_murmur',-5); x=s.project(79.55,-.5,1.35); s.cam(0,x[0],x[1]-10,1.1); s.cam(0,x[0]+30,x[1]-30,1.25,dur=D)
@shot('F12','f05-0.14')
def _(s):   # and above it all: the clock
    s.plate('plaza_low'); D=s.dur; W0=s.T; scrn(s,left(s),eyepic); stagepair(s); crowdback(s,n=7,y=1390,ppm=430,seed=7,phones=1,layer='screen',hop=.6,t0=-2); L=left(s); [s.sfx(L-i,'clock_ticks' if 0 else 'thump',-9) for i in range(int(L)+1) if 0<L-i<D]; s.sfx(.1,'dong',-12); x=s.project(0,13.2,6.2); b=s.project(0,11,2.2); s.cam(0,b[0],b[1]-60,1.15); s.cam(0,x[0],x[1]+40,1.15,dur=D)
@shot('F13','f05:counting-0.12')
def _(s):   # seconds fall
    s.plate('plaza_low',blur=0); D=s.dur; W0=s.T; scrn(s,left(s),eyepic); L=left(s); x=s.project(0,13.29,6.2); s.cam(0,x[0],x[1]-10,1.55); s.cam(0,x[0],x[1]+10,1.95,dur=D); [s.sfx(L-i,'thump',-5) for i in range(int(L)+1) if 0<L-i<D]; [s.sfx(L-i,'clink',-9) for i in range(int(L)+1) if 0<L-i<D]
@shot('F14','f06-0.14')
def _(s):   # eight million are watching
    s.plate('plaza_stage'); D=s.dur; W0=s.T; y,n=stagepair(s,'nervous','nervous'); y.do(-1,dur=.01,pose='rest'); y.do(W0('f06:watching')-.1,dur=.3,look=(.4,.1),sh=3); n.do(-1,dur=.01,pose='clasp'); v0=7.1e6; k=W0('f06:million')+.35
    def ui(c,t): c.drawRoundRect(sk.Rect.MakeXYWH(70,52,120,76),38,38,fill('ff3048')); c.drawCircle(130,90,18,fill('ffffff',.6+.4*math.sin(t*6))); v=int(lerp(v0,8000000,smooth((t+.1)/(k+.1)))); z=1+.10*max(0,1-abs(t-k)/.12); c.save(); c.translate(230,90); c.scale(z,z); c.drawRoundRect(sk.Rect.MakeXYWH(-18,-56,640,112),56,56,fill('1a1140',.72)); eyei(c,62,0,42,1.,'ffffff','2a1f6a',.12,0); txt(c,f'{v:,}',128,28,78,'ffffff',0.); c.restore()
    s.prop(ui,'screen'); s.prop(lambda c,t:hearts(c,t+1,26,1720,1040),'screen'); [s.sfx(.1+.16*i,'pop',-14) for i in range(7)]; s.sfx(k,'coin_ding',-4); x=s.project(-.6,10.3,2.1); s.cam(0,x[0]+60,x[1]-20,1.25); s.cam(0,x[0]+110,x[1]-10,1.5,dur=D)
@shot('F15','f06:livestream-0.12')
def _(s):   # last look at each other, last breath
    s.plate('plaza_cu',blur=2); D=s.dur; W0=s.T; y=s.actor('tum',(0,10.3,1.0),yaw=0,emo='nervous',order=1,cast='tumz'); y.blinks=[]; y.do(-1,dur=.01,look=(-.2,0)); y.blink(.10,'RL',.06,.05,.07); y.blink(.34,'RL',.06,.22,.10); y.do(.30,dur=.2,hpitch=5,sh=4); k=.68; y.do(k,dur=.2,emo='determined',eye=1.4,lid=0,hpitch=0,sh=0,look=(0,0)); s.sfx(.25,'breath',1); s.sfx(k,'heartbeat',-1); hcam(s,y,1.2,1.5,dy=(40,20))
@shot('F16','f07-0.10')
def _(s):   # the buzzer
    s.plate('plaza_wide'); D=s.dur; W0=s.T; k=W0('f07:buzzer')-.02
    bigscr(s,lambda c,t:ledscr(c,t,880,570,'00:00' if t<k else '90:00','ff4a3c' if (t*5)%1<.6 or t>k+.3 else 'ffd23f',0,eyepic)); mob(s,(-9.5,9.5,-8.5,7.2),150,180,seed=3,hop=.16,pose=('cheer','up','upR','cheer','rest')); stagepair(s)
    def beam(c,t):
        for i in range(8): a=(i/8+t*.35)*math.tau; x,y_=s.project(0,13.2,6.4); p=poly([(x,y_),(x+2600*math.cos(a-.09),y_+2600*math.sin(a-.09)),(x+2600*math.cos(a+.09),y_+2600*math.sin(a+.09))]); c.drawPath(p,sk.Paint(Color4f=sk.Color4f(1,.35,.25,.16*max(0,1-abs(t-k-.3)/.6)),BlendMode=sk.BlendMode.kPlus))
    s.prop(beam,'back'); s.sfx(k,'dong_low',-4); s.sfx(k,'clang',-10); s.sfx(k+.05,'crowd_cheer',-6); s.shake(k,16,.6); confetti(s,k+.05,250,640,60); confetti(s,k+.05,1670,640,60,9); x=s.project(0,13,5.6); s.cam(0,x[0],x[1]+90,1.5); s.cam(k,x[0],x[1]+60,1.75,dur=D-k)
@shot('F17','f08-0.14')
def _(s):   # 90:00
    s.plate('plaza_low'); D=s.dur; W0=s.T; k=W0('f08.end')-.02
    def f(c,t): u=t-k; n=5400-max(0,math.floor(u)+1 if u>0 else 0); ledscr(c,t,880,570,f'{n//60:02d}:{n%60:02d}','ff4a3c',max(0,1-abs(t-.1)*6),eyepic)
    bigscr(s,f); stagepair(s); s.sfx(.04,'thump',0); s.sfx(.05,'dong',-10); s.sfx(k,'clock_ticks',0); x=s.project(0,13.29,4.4); s.cam(0,x[0],x[1]+40,1.22); s.cam(0,x[0],x[1]+20,1.38,dur=D); s.shake(.05,8,.3)
