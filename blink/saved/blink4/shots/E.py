import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def monshot(s,ui,plate='bank_tcu',z=((0,.84,0,0),),blur=8):
    """screen of the bank monitor in the blurred hall. z: (t,zoom,cx,cy[,dur]) cx,cy offset in screen px"""
    from stage import Track as Tk
    s.plate(plate,blur=blur); k=Tk(tuple(z[0][1:4])); [k.key(s.T(q[0]),tuple(q[1:4]),q[4] if len(q)>4 else .5) for q in z[1:]]
    def f(c,t):
        zz,cx,cy=k.at(t); zz*=1+.022*t; cx+=14*math.sin(t*.9); cy+=9*math.sin(t*1.3+1); c.save(); c.translate(960,540); c.scale(zz,zz); c.translate(-960-cx,-540-cy); mbezel(c); c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(0,0,1920,1080),26,26),True); ui(c,t); c.drawPath(poly([(1300,0),(1640,0),(980,1080),(640,1080)]),fill('ffffff',.045)); c.restore(); R(c,760,1150,400,500,10,'e6d6bc',16) if 0 else None; c.restore()
    s.prop(f,'screen'); s.cam(0,.5,.5,1.2)
TP=(0,1.2,.20); SW='fff0dc'; SWT='ffffff'
def teller(s,**k): d=dict(yaw=-6,emo='warm',order=0); d.update(k); a=s.actor('tell',TP,**d); a.do(-1,dur=.01,R=(2,-26,28,'flat',0),L=(2,-26,28,'flat',0)); return a
def youb(s,at=(-.1,-.62,.28),**k): d=dict(yaw=0,emo='happy',order=3); d.update(k); return you3(s,at,1,**d)
def mon3(s,fn,X=.72,Y0=.02,Y1=.74,Z0=1.22,Z1=1.63,glow=.4):
    """the bank monitor turned to the side so both can look: screen faces the camera side"""
    def f(c,t):
        q=[s.project(X,Y1,Z1),s.project(X-.02,Y0,Z1),s.project(X-.02,Y0,Z0),s.project(X,Y1,Z0)]; o=[s.project(X,Y1+.03,Z1+.03),s.project(X-.02,Y0-.03,Z1+.03),s.project(X-.02,Y0-.03,Z0-.05),s.project(X,Y1+.03,Z0-.05)]; ym=(Y0+Y1)/2; st=[s.project(X+.05,ym+.05,Z0),s.project(X+.05,ym-.05,Z0),s.project(X+.05,ym-.06,1.12),s.project(X+.05,ym+.06,1.12)]; ft=[s.project(X+a,ym+b,1.115) for a,b in((-.10,.13),(-.10,-.13),(.12,-.13),(.12,.13))]
        for z,cl in((ft,'3a2f6e'),(st,'3a2f6e'),(o,'fff4e2')): c.drawPath(poly(z),stroke(INK,9)); c.drawPath(poly(z),fill(cl))
        m=sk.Matrix(); ok=m.setPolyToPoly([sk.Point(0,0),sk.Point(1920,0),sk.Point(1920,1080),sk.Point(0,1080)],[sk.Point(*p) for p in q])
        if ok: c.save(); c.concat(m); c.clipRect(sk.Rect.MakeWH(1920,1080),True); fn(c,t); c.restore()
        c.drawPath(poly(q),stroke(INK,5))
    s.prop(f,'front'); x,y=s.project(X-.25,.4,1.4); s.prop(lambda c,t:shine(c,x,y,420,glow*.6,(190,240,255)),'front')
@shot('E01','d11.end+0.10')
def _(s):   # she turns the monitor: together
    s.plate('bank_two',blur=.5); D=s.dur; W0=s.T; t_=s.actor('tell',(.08,1.15,.16),yaw=30,emo='curious',order=0); y=youb(s,(.26,-.42,.10),yaw=-66,emo='curious',order=0,layer=1); mon3(s,lambda c,t:monui(c,t,0,1,bal=14003,cur=(lerp(1400,300,smooth((t-.7)/.7)),lerp(820,770,smooth((t-.7)/.7)),0))); t_.do(-1,dur=.01,R=(2,-26,28,'flat',0),L=(2,-26,28,'flat',0)); t_.do(.25,dur=.35,lean=12,hyaw=14,look=(.4,-.1),R=(6,-14,34,'point',0)); y.do(.15,dur=.35,lean=14,hyaw=-10,look=(.3,.05)); x=s.project(.35,.35,1.42); s.cam(0,x[0]-20,x[1]+10,1.25); s.cam(0,x[0],x[1],1.5,dur=D); s.sfx(.05,'slide',-7)
def logui(c,t,scroll=0.,k=None,mag=None):
    """transaction log: long list, and at the very bottom two lines of tiny grey writing"""
    c.drawRect(sk.Rect.MakeWH(1920,1080),fill('f4f6ff')); H=104; B=14
    for i in range(B):
        y=180+(i-scroll)*H
        if -100<y<1100: depo(c,160,y,1540,i,tm=False)
    y=180+(B-scroll)*H+80; c.drawRect(sk.Rect.MakeLTRB(160,y-42,1700,y-38),fill('dfe2f2')); tiny(c,600,y); c.drawRect(sk.Rect.MakeLTRB(0,0,1920,130),fill('1f7a6e')); coinic(c,92,64,40); [c.drawRoundRect(sk.Rect.MakeXYWH(160,42+j*26,w,14),7,7,fill('bfeadf',.9-.3*j)) for j,w in enumerate((210,130))]; c.drawRoundRect(sk.Rect.MakeLTRB(1842,160,1868,1050),13,13,fill('d4d8ee')); u=clamp(scroll/8.3); c.drawRoundRect(sk.Rect.MakeXYWH(1842,170+740*u,26,130),13,13,fill('7f86c0')); return y
def tiny(c,x,y,s=1.,col='aab0cc'):
    """tiny grey writing: eye, arrow, +$1 new coin / shield, $0"""
    c.save(); c.translate(x,y); c.scale(s,s); eyei(c,20,16,18,1.,'ffffff',col,.14); c.drawPath(poly([(50,16),(76,16)],False),stroke(col,4)); c.drawPath(poly([(68,8),(78,16),(68,24)],False),stroke(col,4)); c.drawCircle(104,16,15,stroke(col,4)); txt(c,'$',104,24,22,col); txt(c,'+1',142,25,25,col); [c.drawRoundRect(sk.Rect.MakeXYWH(180+a,11,w,9),4,4,fill(col,.75)) for a,w in((0,90),(102,56),(170,120),(302,74),(388,40))]
    shieldi(c,20,70,17,col,col); txt(c,'$0',66,80,28,col); [c.drawRoundRect(sk.Rect.MakeXYWH(108+a,65,w,9),4,4,fill(col,.75)) for a,w in((0,60),(72,110),(194,84),(290,96))]; c.restore()
def shieldi(c,x,y,r,col='2f9f5f',ink=INK,tick=True):
    c.save(); c.translate(x,y); p=spline([(0,-r*1.1),(r*.85,-r*.75),(r*.85,0),(r*.55,r*.7),(0,r*1.15),(-r*.55,r*.7),(-r*.85,0),(-r*.85,-r*.75)],True,.12); c.drawPath(p,stroke(ink,r*.3)); c.drawPath(p,fill(col)); c.drawPath(poly([(-r*.4,0),(-r*.08,r*.34),(r*.45,-r*.34)],False),stroke('ffffff',r*.24)) if tick else None; c.restore()
@shot('E02','e01:click-0.20')
def _(s):   # click
    D=s.dur; W0=s.T; k=W0('e01:click')+.10; o=W0('e01:open')+.02
    def ui(c,t):
        u=smooth((t-o)/.3); monui(c,t,0,1,bal=14003,cur=(lerp(520,262,smooth((t+.1)/(k+.02))),lerp(560,772,smooth((t+.1)/(k+.02))),math.sin(3.14*clamp((t-k)/.2)))) if u<1 else None
        b=math.sin(3.14*clamp((t-k)/.24)); c.drawRoundRect(sk.Rect.MakeXYWH(90,740,320,52),20,20,stroke('ffb52e',9*b)) if b>.05 else None
        if u>0: c.save(); c.translate(960,540+(1-u)*260); c.scale(.55+.45*u,.55+.45*u); c.translate(-960,-540); c.clipRect(sk.Rect.MakeWH(1920,1080)); logui(c,t,.5*max(0,t-o-.3)**1.5); c.restore()
    monshot(s,ui,z=((0,1.25,-360,120),(o-.02,.86,0,0,.45))); s.sfx(k,'pop',1); s.sfx(o,'whoosh_soft',-4)
@shot('E03','e02-0.10')
def _(s):   # down to the tiny grey letters at the bottom
    D=s.dur; W0=s.T; a=W0('e02:written')-.05; b=W0('e02:tiny')-.05; sc=lambda t:.5+7.8*smooth((t-.02)/max(.5,a+.55)); m0=W0('e02:bottom')-.45
    def ui(c,t): logui(c,t,sc(t))
    monshot(s,ui,z=((0,.86,0,0),(a+.2,1.55,-60,210,max(.5,b-a)))); [s.sfx(x,'pop',-12) for x in np.arange(.12,a+.3,.09)]; 
    def mg(c,t):
        u=smooth((t-m0)/.5)
        if u>0: c.save(); c.translate(lerp(2100,660,u),lerp(1200,735,u)+6*math.sin(t*3)); c.drawCircle(0,0,150,fill('f4f6ff')); c.save(); p=sk.Path(); p.addCircle(0,0,150); c.clipPath(p,True); tiny(c,-132,-62,2.15,'8a90b4'); c.restore(); magi(c,3.8,0,None); c.restore()
    s.prop(mg,'screen'); s.sfx(m0,'whoosh_soft',-6)
def graypaper(s):
    s.plate('bank_tcu',blur=14); s.cam(0,.5,.5,1.2)
    s.prop(lambda c,t:(c.drawCircle(960,540,620,fill('1a1140',.35,blur=30)),c.drawCircle(960,540,520,stroke(INK,92)),c.drawCircle(960,540,520,fill('f4f6ff')),c.drawCircle(960,540,520,stroke('ffc93f',56)),c.drawArc(sk.Rect.MakeLTRB(470,50,1450,1030),200,60,False,stroke('ffffff',22,.8))),'screen')
@shot('E04','e03-0.14')
def _(s):   # under the glass: every blink makes a brand-new dollar
    graypaper(s); D=s.dur; W0=s.T; K=[W0('e03:generated')-.1,W0('e03:per')-.05,W0('e03:blink')+.02]; K=[k for k in K]; op=lambda t:min([1.]+[abs((t-k)/.10)*.9+.05 for k in K if abs(t-k)<.11])
    def f(c,t):
        eyei(c,690,540,170,op(t),'ffffff','5b6080',.10); c.drawPath(poly([(880,540),(980,540)],False),stroke('8a90b0',20)); c.drawPath(poly([(950,500),(992,540),(950,580)],False),stroke('8a90b0',20))
        for i,k in enumerate(K):
            if t>k: z=pop(t,k,.3,2.); y=540+110-95*i; q=math.exp(-5*(t-k)); c.save(); c.translate(1200+14*(-1)**i,y); c.scale(z,z); PR.sparkle(c,0,0,160*q+.1,q,'ffe48a') if q>.05 else None; coinic(c,0,0,66); c.restore()
        n=sum(t>k for k in K); txt(c,f'+{n}',1200,790,96,'2f9f5f') if n else None
    s.prop(f,'screen'); [s.sfx(k,'coin_ding',-1+i) for i,k in enumerate(K)]
@shot('E05','e03:zero-0.12')
def _(s):   # and nobody else pays for it
    graypaper(s); D=s.dur; W0=s.T; A=W0('e03:accounts')-.1; names=(('brooks','ffe2a8'),('dad','bfe6ff'),('lunch','c9f0cf'))
    def f(c,t):
        z=pop(t,.04,.25,2.); c.save(); c.translate(960,370); c.scale(z,z); txt(c,'-$0',0,70,210,'5b6080'); c.restore()
        for i,(n,bg) in enumerate(names):
            k=pop(t,.25+i*.16,.25,1.8)
            if k>0: c.save(); c.translate(680+280*i,660); c.scale(k,k); avat(c,0,0,112,n,'happy',bg); u=pop(t,A+i*.14,.25,2.); (c.save(),c.translate(74,74),c.scale(u,u),shieldi(c,0,0,46),c.restore()) if u>0 else None; c.restore()
    s.prop(f,'screen'); [s.sfx(.25+i*.16,'pop',-7) for i in range(3)]; [s.sfx(A+i*.14,'clink',-5) for i in range(3)]
@shot('E06','e04-0.14')
def _(s):   # the stack slides over the marble
    s.plate('bank_top'); D=s.dur; W0=s.T; k=W0('e04:slides')-.05; e=W0('e04:stack')+.1; Y=lambda t:lerp(.66,.36,smooth((t-k)/(e-k))); bstack3(s,lambda t:(.0,Y(t),1.116,4-8*smooth((t-k)/(e-k))),L=.25,W_=.105,H=.045,layer='mid')
    def h(c,t): x,y=s.project(.0,Y(t)+.03,1.16); u=smooth((t-e-.15)/.4); bighand(c,CL,x+20,y-150-560*u,19,96,'flat',side='R',sleeve=SWT)
    s.prop(h,'front'); s.sfx(k,'slide',0); s.sfx(e,'thump',-9); x=s.project(0,.45,1.13); s.cam(0,x[0],x[1]-40,1.05); s.cam(0,x[0],s.project(0,.36,1.13)[1],1.35,dur=D)
@shot('E07','e04:hundred-0.12')
def _(s):   # hundreds
    s.plate('bank_top'); D=s.dur; W0=s.T; bstack3(s,lambda t:(.0,.36,1.116,-4),L=.25,W_=.105,H=.045); p=s.project(.0,.36,1.14); s.cam(0,p[0],p[1],1.5); s.cam(0,p[0],p[1]-10,2.2,dur=D); s.prop(lambda c,t:[PR.sparkle(c,p[0]+x,p[1]+y,40*abs(math.sin(t*4+i*1.4)),1,'fff3b0') for i,(x,y) in enumerate(((-210,-60),(200,-80),(130,70)))],'front'); s.sfx(.05,'magic_shimmer',-3); s.sfx(.1,'bills_flutter',-8)
@shot('E08','e04:across-0.14')
def _(s):   # across the counter, into your hands
    s.plate('bank_two',blur=.5); D=s.dur; W0=s.T; t_=s.actor('tell',(.08,1.15,.16),yaw=50,emo='warm',order=0); y=youb(s,(.02,-.42,.10),yaw=-60,emo='wow',order=0,layer=1); y.do(-1,dur=.01,L=(2,-8,36,'flat',0),R=(2,-8,36,'flat',0),lean=6,look=(-.3,-.5)); Y=lambda t:lerp(.55,.20,smooth(t/.55)); bstack3(s,lambda t:(.12,Y(t),1.116,90),L=.25,W_=.105,H=.045,layer='front'); t_.do(-1,dur=.01,R=(2,-16,38,'flat',0),lean=8,look=(.2,-.5)); t_.do(.6,dur=.3,R=(2,-26,28,'flat',0),lean=0,look=(.5,0)); y.do(.5,dur=.2,emo='grin',browh=7); y.do(.95,dur=.25,hpitch=-4,look=(-.4,0)); s.sfx(0,'slide',-4); s.sfx(.55,'money_thud',-5); x=s.project(.1,.35,1.40); s.cam(0,x[0],x[1],1.3); s.cam(0,x[0]+20,x[1],1.5,dur=D)
@shot('E09','e05-0.16')
def _(s):   # hold one up to the light
    s.plate('bank_you',blur=1.5); D=s.dur; W0=s.T; y=youb(s,emo='curious'); k=W0('e05:hold')-.1; y.do(-1,dur=.01,R=(-4,-16,30,'pinch',0),L=(-4,-16,30,'pinch',0)); y.do(k,dur=.45,R=(4,50,16,'pinch',0),L=(4,50,16,'pinch',0),hpitch=-15,look=(0,.9)); y.do(W0('e05:light'),dur=.3,lid=.3,emo='suspicious',look=(0,.9))
    def b(c,t):
        a,b_=y.bone('wrR',t,(0,6,2))[1:3],y.bone('wrL',t,(0,6,2))[1:3]; cx,cy=(a[0]+b_[0])/2,(a[1]+b_[1])/2; w=abs(b_[0]-a[0])+70; r=math.degrees(math.atan2(b_[1]-a[1],b_[0]-a[0])); r=(r+90)%180-90; g=smooth((t-k-.3)/.3); c.save(); c.translate(cx,cy-w*.20); c.rotate(r); z=w/940*1.35; c.drawCircle(0,0,w*.7,fill('fff3c0',.45*g,blur=40)); c.scale(z,z); c.drawImage(hundimg(0,round(g*.8,1)),-490,-220,sk.SamplingOptions(sk.CubicResampler.Mitchell())); c.restore()
    s.prop(b,'mid1' if 0 else 'front'); p=y.bone('head',0,(0,20,0))[1:]; s.cam(0,p[0],p[1]+10,1.4); s.cam(0,p[0],p[1]-60,1.65,dur=D); s.sfx(k,'paper_unfold',-3); s.sfx(k+.4,'magic_shimmer',-7); rr=rays(s,*s.project(-.1,-.5,2.5),0,a=.10)
@shot('E10','e05:checking-0.12')
def _(s):   # the watermark
    s.plate('bank_you',blur=16,fg=False); D=s.dur; W0=s.T; k=W0('e05:watermark')-.25; s.prop(lambda c,t:(shine(c,960,360,1000,.9,(255,246,205)),),'screen')
    def b(c,t):
        g=.35+.65*smooth((t-k+.3)/.5); w=smooth((t-k)/.45); c.save(); c.translate(960,540+6*math.sin(t*2)); c.rotate(-2+2*math.sin(t*1.5)); z=1.28+.10*t; c.scale(z,z); hund(c,1.,w,g); c.drawCircle(262,-4,210,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((262,-4),210,[sk.Color(255,240,190,int(90*w)),sk.Color(255,240,190,0)],[0,1]))); c.restore(); bighand(c,CL,205,720,26,-28,'pinch',side='L',sleeve=SW); bighand(c,CL,1735,720,26,208,'pinch',side='R',sleeve=SW)
    s.prop(b,'screen'); s.sfx(k,'magic_shimmer',0); s.sfx(.05,'crinkle2',-6); s.cam(0,.5,.5,1.2)
@shot('E11','e06-0.14')
def _(s):   # usually I'm the one
    s.plate('bank_tcu',blur=3); D=s.dur; W0=s.T; t_=teller(s,emo='smug',yaw=-6); t_.do(W0('e06:one')-.1,dur=.25,R=(-14,-6,20,'open',0),emo='happy',hroll=6); t_.do(W0('e06:real')-.05,dur=.2,emo='grin',hroll=-5); hcam(s,t_,1.2,1.45,dy=(30,10))
@shot('E12','e06.end+0.10')
def _(s):   # both laugh
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=teller(s,emo='laugh',yaw=-8); y=youb(s,(-.47,-.32,.14),yaw=104,emo='laugh',layer=1); t_.laugh(0,D+.2,1.3); y.laugh(.1,D+.2,1.2); t_.do(-1,dur=.01,hyaw=-6); t_.do(.05,dur=.2,lean=-8,R=(-12,-16,20,'flat',0)); s.sfx(.05,'crowd_laugh',-24); x=s.project(-.1,.8,1.42); s.cam(0,x[0],x[1]+30,1.25); s.cam(0,x[0],x[1]+20,1.38,dur=D)
