import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
YS=(-3.18,2.92,0); NS=(-2.34,3.04,0)
def duo(s,ye='happy',ne='happy',yy=6,ny=-8,**k):
    y=s.actor('tum',YS,yaw=44,emo=ye,sit=.48,order=2,gl=1); n=nad(s,NS,yaw=(-44 if ny<0 else 46),emo=ne,sit=.48,order=1); y.do(-1,dur=.01,hyaw=(-32 if yy<15 else 4),twist=-10 if yy<15 else 0); n.do(-1,dur=.01,hyaw=(32 if ny<0 else -4),twist=10 if ny<0 else 0); [a.do(-1,dur=.01,R=(0,-24,26,'relax',0),L=(0,-24,26,'relax',0)) for a in(y,n)]; return y,n
@shot('G01','g01-0.18')
def _(s):   # so you go live
    s.plate('home_couch',blur=.5); D=s.dur; W0=s.T; y,n=duo(s,'determined','happy',34,24); k=W0('g01:live')-.02; P=s.project(-1.45,1.35,1.02); n.do(-1,dur=.01,pose='clasp',look=(.5,0)); y.do(.05,dur=.2,lean=10,look=(.6,0)); y.do(k-.2,dur=.18,R=(0,-22,26,'relax',0),L=(10,0,40,'point',0)); s.sfx(k,'pop',1); s.sfx(k+.04,'magic_shimmer',-6)
    x=s.project(-2.3,2.4,.98); s.cam(0,.5,.5,1.); s.cam(0,.53,.5,1.12,dur=D)
    s.prop(lambda c,t:(c.drawCircle(R_[0],R_[1],300,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial(R_,300,[sk.Color(255,240,220,int(120*smooth((t-k)/.1))),sk.Color(255,240,220,0)],[0,1]))),c.drawCircle(R_[0],R_[1]-118,15,fill('ff3048',(.5+.5*math.sin(t*9))*(t>k)))),'front')
R_=(0,0)
def _rig():
    """ring light centre of the couch plate, in plate px (measured on the preview 640 x 360)"""
    return (2441-1920)*PW/640,(506-362)*PH/362
R_=_rig()
@shot('G02','g02-0.14')
def _(s):   # alright
    s.plate('home_live'); D=s.dur; W0=s.T; y,n=duo(s); y.do(.05,dur=.2,R=(-6,-8,30,'flat',0),L=(-6,-8,30,'flat',0),lean=7,emo='grin'); y.nod(.2,1,7); liveui(s,48213,49120,True,2.,1720); s.sfx(0,'message_send',-13); x=s.project(-2.76,3.,.98); s.cam(0,x[0],x[1]-10,1.08); s.cam(0,x[0],x[1]-10,1.2,dur=D)
@shot('G03','g03-0.12')
def _(s):   # next to nadia on the couch
    s.plate('home_couch',blur=.5); D=s.dur; W0=s.T; y,n=duo(s,'happy','happy',24,18); y.do(-1,dur=.01,R=(-6,-8,30,'flat',0),L=(-6,-8,30,'flat',0),lean=7,look=(.5,0)); y.wob(0,D,'hroll',4,1.6); k=W0('g03:nadia')-.1; n.do(-1,dur=.01,look=(.5,0)); n.do(k,dur=.25,pose='wave',emo='grin'); n.wob(k+.2,D,'hroll',6,3); s.prop(lambda c,t:(c.drawCircle(R_[0],R_[1],300,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial(R_,300,[sk.Color(255,240,220,110),sk.Color(255,240,220,0)],[0,1]))),c.drawCircle(R_[0],R_[1]-118,15,fill('ff3048',.5+.5*math.sin(t*9))),hearts(c,t,8,R_[0]+150,R_[1]+150,3)),'front'); s.cam(0,.5,.5,1.); s.cam(0,.47,.49,1.18,dur=D); s.sfx(k,'pop',-7)
@shot('G04','g04-0.14')
def _(s):   # you guys want to test it?
    s.plate('home_live'); D=s.dur; W0=s.T; y,n=duo(s,'smug','happy'); y.do(-1,dur=.01,lean=7); y.do(W0('g04:guys')-.1,dur=.2,R=(-2,2,40,'point',0)); k=W0('g04:test')-.1; y.do(k,dur=.2,emo='grin',browh=6,hroll=7,R=(-8,-12,26,'flat',0)); n.do(k,dur=.25,pose='mid',emo='wow'); liveui(s,61350,74800,True,5.,1720); x=s.project(-2.9,3.,1.02); s.cam(0,x[0],x[1],1.15); s.cam(0,x[0]-40,x[1]-20,1.45,dur=D)
def icq(q):
    """challenges: ice, pepper, onion tears, clock, water, sleep"""
    def f(c,t):
        j=q%5; c.save()
        if j==0: eyei(c,-64,0,28,1.); txt(c,'x',-16,14,40,'6a6fa8'); txt(c,'100',42,16,44,'e8385a')
        elif j==1: eyei(c,-52,0,28,1.); c.translate(38,0); c.scale(1.15,1.15); pepper(c,1.,-20)
        elif j==2: eyei(c,-40,0,30,1.); c.translate(42,0); clockf(c,0,0,30,t) if 0 else (c.drawCircle(0,0,30,stroke(INK,10)),c.drawCircle(0,0,30,fill('ffffff')),c.drawPath(poly([(0,-18),(0,0),(13,7)],False),stroke('e8385a',6)))
        elif j==3: eyei(c,-40,0,30,1.); c.translate(42,-4); p=spline([(0,-32),(20,4),(0,26),(-20,4)],True,.2); c.drawPath(p,stroke(INK,9)); c.drawPath(p,fill('5fb8ff'))
        else: [(txt(c,'?',-44+44*i,26,74,('e8385a','ffb02e','4a62d8')[i])) for i in range(3)]
        c.restore()
    return f
@shot('G05','g04:drop-0.14')
def _(s):   # drop your hardest challenges
    s.plate('home_live',blur=2); D=s.dur; W0=s.T; y,n=duo(s,'grin','wow'); y.do(-1,dur=.01,pose='wide',lean=5); y.do(.7,dur=.25,pose='crossed',emo='smug'); n.do(.4,dur=.3,pose='clasp',emo='laugh'); liveui(s,74800,96400,False,5.,1720)
    def f(c,t):
        for i in range(13):
            a=.12+.13*i; u=(t-a)
            if u>0: z=pop(t,a,.25,1.9); Y=1000-330*u+0*i; X=(60,1420,500,960)[i%4]; w=390; al=clamp((Y+80)/220); cmt(c,X,Y,w,122,f'c{(12,7,22,31,5,14,3,28,17,9,25,8,36)[i]}',z,icq(i),'ffffff','happy',('ffc7d8','bfe6ff','ffe2a8','c9f0cf')[i%4],t,.96*al) if al>.02 else None
    s.prop(f,'screen'); [s.sfx(.12+.13*i,'pop',-6-(i%3)) for i in range(12)]; s.sfx(0,'whoosh_soft',-4); x=s.project(-2.76,3.,1.0); s.cam(0,x[0],x[1]-10,1.2); s.cam(0,x[0],x[1]-10,1.05,dur=D)
def gold(c,t,z,y=540,icon=None,w=1180,h=300,who='c36'):
    c.save(); c.translate(960,y); c.scale(z,z); [c.drawRoundRect(sk.Rect.MakeXYWH(-w/2-q,-h/2-q,w+2*q,h+2*q),h*.4,h*.4,stroke('ffc93f',10,.9-.22*i)) for i,q in enumerate((6,22+6*math.sin(t*5),42+10*math.sin(t*5+1)))]; cmt(c,-w/2,0,w,h,who,1.,icon,'fff8dc','smug','ffe2a8',t); c.restore()
def darkq(a=0,b=0,q=0):
    """blink (eye shuts) + light bulb goes out = ?"""
    def f(c,t):
        o=1-.95*smooth((t-a)/.15); eyei(c,-88,0,40,o); z=pop(t,b-.35,.25,1.8) if b else 0
        if z>0: on=t<b+.05; c.save(); c.translate(6,0); c.scale(z,z); bulbi(c,1.,on); c.restore()
        z=pop(t,q,.25,2.4)
        if q and z>0: c.save(); c.translate(84,0); c.rotate(8*math.sin(t*5)); c.scale(z,z); txt(c,'?',0,30,86,'e8385a'); c.restore()
    return f
def bulbi(c,s=1.,on=True):
    c.save(); c.scale(s,s); c.drawCircle(0,-8,50,fill('ffe48a',.6,blur=12)) if on else None; p=spline([(-11,20),(-24,-4),(-22,-26),(0,-40),(22,-26),(24,-4),(11,20)],True,.17); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill('ffdf5a' if on else '4a4f78')); c.drawPath(spline([(-9,18),(-6,-6),(0,2),(6,-6),(9,18)],False),stroke('ff9a2e' if on else '8a90b8',4)); R(c,-11,20,22,16,4,'b9bfd8',6); c.drawPath(poly([(-9,28),(9,28)],False),stroke('7a80a8',3)); c.restore()
@shot('G06','g05-0.14')
def _(s):   # the very first comment is genius
    s.plate('home_live',blur=7); D=s.dur; W0=s.T; y,n=duo(s,'curious','curious'); k=W0('g05:first')-.1; g=W0('g05:genius')-.08; [a.do(k,dur=.25,look=(0,-.3),lean=10) for a in(y,n)]; [a.do(g,dur=.15,emo='wow',lean=2) for a in(y,n)]; liveui(s,96400,101000,False,5.,1750); s.prop(lambda c,t:gold(c,t,lerp(.5,.86,smooth((t-k)/.5))*max(.01,pop(t,k,.35,1.6)),lerp(1000,820,smooth((t-k)/.45)),lambda c,t:(eyei(c,-70,0,36,1.),txt(c,'?',-4,26,74,'e8385a'),[c.drawRoundRect(sk.Rect.MakeXYWH(40,-16+24*i,w_,12),6,6,fill('d8c890')) for i,w_ in enumerate((90,60))]) if 1 else None) if t>k else None,'screen'); s.sfx(k,'message_send',1); s.sfx(g,'bell',-13); s.sfx(g,'magic_shimmer',-9); x=s.project(-2.76,3.,1.1); s.cam(0,x[0],x[1]+60,1.3); s.cam(0,x[0],x[1]+60,1.5,dur=D); confetti(s,g,960,760,36)
@shot('G07','g06-0.14')
def _(s):   # what if you blink in total darkness?
    s.plate('home_live',blur=14); D=s.dur; W0=s.T; a=W0('g06:blink')-.02; b=W0('g06:total')+.10; q=W0('g06:darkness')+.15; s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeWH(1920,1080),fill('0c0a2a',.80*smooth((t-b)/.25))),gold(c,t,1.05+.05*t,540,darkq(a,b,q))),'screen'); s.sfx(a,'pop',-3); s.sfx(b+.05,'clank' if 0 else 'clink',-4); s.sfx(b+.05,'dong_low',-7); s.sfx(q,'pop',-1); s.cam(0,.5,.5,1.2)
@shot('G08','g07-0.14')
def _(s):   # into the closet
    s.plate('home_hallo'); D=s.dur; W0=s.T; n=nad(s,(-1.3,3.5,0),yaw=75,emo='happy',order=2); y=s.actor('tum',(-.5,3.6,0),yaw=75,emo='determined',order=3,gl=1); y.walk(-.2,D*.62,(1.75,4.55,0),run=True); n.walk(-.25,D*.85,(1.35,4.35,0),run=True); n.hold(-1,'L',towelh); n.do(-1,dur=.01,L=(4,-10,30,'grip',0)); s.sfx(0,'footsteps_run',0); s.sfx(D*.8,'kidscream' if 0 else 'whoosh_fast',-8); x=s.project(1.6,4.4,1.05); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1],1.3,dur=D)
def towelh(c,a=None,h=None,ang=0):
    """thick pink towel under the arm"""
    c.save(); c.translate(2,2); c.rotate(-8); [(c.drawRoundRect(sk.Rect.MakeXYWH(-17,-9+y,34,12),6,6,stroke(INK,3.2)),c.drawRoundRect(sk.Rect.MakeXYWH(-17,-9+y,34,12),6,6,fill(k))) for y,k in((7,'ef8fa0'),(-3,'ffa9b6'))]; c.drawPath(poly([(-12,-7),(10,-7)],False),stroke('ffffff',1.4,.7)); c.restore()
@shot('G09','g07:inside-0.16')
def _(s):   # door shut
    s.plate('home_hallc'); D=s.dur; W0=s.T; s.sfx(.02,'thump',3); s.sfx(.06,'doorrattle',-6); s.shake(.02,14,.3); x=s.project(1.96,5.2,1.0); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1],1.55,dur=D); G=s.project(1.96,5.0,.02); q=random.Random(3); E=[(q.uniform(-170,170),q.uniform(-60,60),q.uniform(20,44)) for _ in range(9)]
    s.prop(lambda c,t:[c.drawCircle(G[0]+x_*(1+t),G[1]+y_*.3-30*t,r*(1+t),fill('fff6e6',.55*(1-smooth(t/.5)),blur=6)) for x_,y_,r in E],'front')
def inclos(s,plate='clos_lit',ye='happy',ne='nervous',blur=.5,**k):
    s.plate(plate,blur=blur); y=s.actor('tum',(-.24,.46,0),yaw=14,emo=ye,order=2,gl=1,**k); n=nad(s,(.27,.52,0),yaw=-14,emo=ne,order=1,**k); [a.do(-1,dur=.01,R=(-8,-16,24,'flat',0),L=(-8,-16,24,'flat',0)) for a in(y,n)]; return y,n
@shot('G10','g07:hallway-0.12')
def _(s):   # squeezed between the coats
    D=s.dur; W0=s.T; y,n=inclos(s,'clos_lit','determined','worried'); y.do(.1,dur=.25,side=8,look=(.5,0)); n.do(.18,dur=.2,side=6,emo='nervous'); n.do(.55,dur=.3,look=(-.5,-.2)); y.do(.6,dur=.25,emo='grin',look=(0,0)); s.sfx(.1,'sigh_cloth',-3); x=s.project(.01,.5,1.3); s.cam(0,x[0],x[1]+30,1.05); s.cam(0,x[0],x[1]+20,1.2,dur=D)
@shot('G11','g07:thick-0.16')
def _(s):   # the towel is shoved under the door: the light dies
    s.plate('clos_towel',fg=False); D=s.dur; W0=s.T; k=W0('g07:shoved')-.1; e=k+.45; P=s.project(0,.95,.06); tw=load(os.path.expanduser('~/glassgirl/films/blink4/plates/clos_towel_fg.png')); off=lambda t:300-170*smooth((t-.05)/.35)-130*smooth((t-k)/.28)-(8*math.sin((t-k)*26)*clamp(1-(t-k-.2)/.4) if t>k+.2 else 0)
    s.prop(lambda c,t:c.drawImageRect(tw,sk.Rect.MakeXYWH(0,off(t),PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear)),'mid')
    def hnd(c,t):
        for g in(-1,1):
            out=smooth((t-e-.25)/.3); x=P[0]+g*360; y=P[1]+70+off(t)+1000*out; bighand(c,CL,x,y,19,(-90-10*g),'flat',side='R' if g<0 else 'L',sleeve='a9b0c4')
    s.prop(hnd,'top'); dk=lambda t:.66*smooth((t-k-.12)/.4); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Color4f=sk.Color4f(.03,.03,.16,dk(t)))),'screen'); s.sfx(k,'sigh_cloth',2); s.sfx(k+.25,'thump',-5); s.cam(0,.5,.5,1.05); s.cam(0,P[0]/PW,P[1]/PH,1.4,dur=D)
def eyesdark(s,acts,a=1.,col='10143c'):
    """pitch black: the picture goes to near black, only the eyes are seen (flat comic eyes)"""
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Color4f=sk.Color4f(.012,.012,.06,a(t) if callable(a) else a))),'screen')
def ceyes(s,y,n,shut,a=lambda t:1.,look=lambda t:(0,0)):
    """white eyes floating in the dark, in place of the faces. shut: {actor: [times]}"""
    def f(c,t):
        al=a(t)
        if al<.02: return
        for A,who in((y,'y'),(n,'n')):
            for g in(-1,1):
                p=A.bone('head',t,(g*9.3,6.4,26)); m=abs(A.bone('head',t,(10,0,26))[1]-A.bone('head',t,(0,0,26))[1])/10; o=1.
                for k,d in shut.get(who,[]):
                    o=min(o,clamp(abs(t-k-d/2)/.07-(d/2)/.07)) if abs(t-k-d/2)<d/2+.07 else o
                h=8.2*m*max(.07,o); w=5.6*m; r=sk.Rect.MakeLTRB(p[1]-w,p[2]-h,p[1]+w,p[2]+h); c.drawOval(r,fill('ffffff',al)); lx,ly=look(t)
                if o>.3: c.save(); q=sk.Path(); q.addOval(r); c.clipPath(q,True); c.drawOval(sk.Rect.MakeLTRB(p[1]+lx*2*m-2.6*m,p[2]+ly*2*m-3.9*m,p[1]+lx*2*m+2.6*m,p[2]+ly*2*m+3.9*m),fill('0a0a2a',al)); c.drawCircle(p[1]+lx*2*m-1*m,p[2]+ly*2*m-1.6*m,.9*m,fill('ffffff',al)); c.restore()
    s.prop(f,'top')
def dark2(s,ye='curious',ne='worried'):
    y,n=inclos(s,'clos_nite',ye,ne); y.blinks=[]; n.blinks=[]; s.prop(lambda c,t:None,'top'); return y,n
@shot('G12','g08-0.10')
def _(s):   # pitch black
    D=s.dur; W0=s.T; y,n=dark2(s); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),fill('04041a',lerp(.55,.965,smooth(t/.3)))),'front'); ceyes(s,y,n,{'n':[(.75,.06),(1.0,.06)]},lambda t:smooth((t-.12)/.2),lambda t:(.9*math.sin(t*3.2),0)); s.sfx(0,'dong_low',-11); x=s.project(.01,.5,1.38); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1],1.4,dur=D)
@shot('G13','g08:you-0.14')
def _(s):   # you blink once
    D=s.dur; W0=s.T; y,n=dark2(s); k=W0('g08:once')-.05; s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),fill('04041a',.965)),'front'); ceyes(s,y,n,{'y':[(k,D-k+.3)]},lambda t:1.,lambda t:(0,0)); s.sfx(.1,'heartbeat',0); s.sfx(k,'pop',-9); x=s.project(-.12,.5,1.38); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0]-30,x[1],1.9,dur=D)
@shot('G14','g09-0.06')
def _(s):   # ding! it still counts
    D=s.dur; W0=s.T; y,n=inclos(s,'clos_nite','curious','worried'); y.hold(-1,'L',phb(1.55)); y.do(-1,dur=.01,L=(12,-20,32,'grip',0),look=(.4,-.5)); n.do(-1,dur=.01,look=(-.5,-.4)); k=.05; y.do(k+.02,dur=.2,emo='wow'); n.do(k+.1,dur=.2,emo='shock'); j=W0('g09:counts')-.1; y.do(j,dur=.2,emo='laugh',R=(-16,10,24,'fist',0),look=(0,0)); n.do(j+.05,dur=.2,emo='laugh',pose='cheer'); [a.wob(j+.2,D+.5,'bob',2.5,3.2) for a in(y,n)]; lit=lambda t:smooth((t-k)/.07)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),fill('04041a',.965*(1-lit(t)))),'front'); H=lambda t:y.bone('wrL',t,(0,10,0))[1:3]
    s.prop(lambda c,t:(lambda p:(c.drawCircle(p[0],p[1]-60,900,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((p[0],p[1]-60),900,[sk.Color(190,225,255,int(112*lit(t))),sk.Color(120,170,255,int(44*lit(t))),sk.Color(90,120,255,0)],[0,.4,1])))))(H(t)),'mid')
    X1=s.project(.02,.5,1.64)
    def one(c,t):
        z=pop(t,k,.3,2.2); p=H(t); c.save(); c.translate(X1[0]+40,X1[1]-40*smooth(t/1.2)); c.scale(z,z); PR.sparkle(c,-150,-60,60*abs(math.sin(t*5)),1,'fff3b0'); coinic(c,-112,-34,62); otxt(c,'+$1',60,10,130,'7dffb0'); c.restore()
    s.prop(one,'top'); s.sfx(k,'coin_ding',5); s.sfx(k+.05,'magic_shimmer',-4); s.sfx(j,'crowd_cheer',-20); x=s.project(.0,.5,1.38); s.cam(0,x[0],x[1]-60,1.22); s.cam(0,x[0],x[1]-90,1.08,dur=.8,ease='out') 
