import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
YS=(-3.18,2.92,0); NS=(-2.34,3.04,0)
def duo(s,ye='happy',ne='happy',**k):
    y=s.actor('tum',YS,yaw=44,emo=ye,sit=.48,order=2,gl=1); n=nad(s,NS,yaw=-44,emo=ne,sit=.48,order=1); y.do(-1,dur=.01,hyaw=-32,twist=-10); n.do(-1,dur=.01,hyaw=32,twist=10); [a.do(-1,dur=.01,R=(0,-24,26,'relax',0),L=(0,-24,26,'relax',0)) for a in(y,n)]; return y,n
def sleepic(c,t,k0=-9):
    """sleeping eye + moon = $ ?"""
    o=1-smooth((t-k0)/.3); eyei(c,-96,4,40,o if k0>0 else 0); z=pop(t,k0+.25,.3,1.8) if k0>0 else 1
    if z>0: c.save(); c.translate(-10,-4); c.scale(z,z); mooni(c,0,0,34); c.restore()
def qcard(c,t,z,y=540,k=(9,9,9),w=1240,h=310):
    c.save(); c.translate(960,y); c.scale(z,z); [c.drawRoundRect(sk.Rect.MakeXYWH(-w/2-q,-h/2-q,w+2*q,h+2*q),h*.4,h*.4,stroke('ffc93f',10,.9-.22*i)) for i,q in enumerate((6,22+6*math.sin(t*5),42+10*math.sin(t*5+1)))]
    def ic(c,t):
        sleepic(c,t,k[0]); z=pop(t,k[1],.25,2.3)
        if z>0: c.save(); c.translate(86,0); c.rotate(7*math.sin(t*5)); c.scale(z,z); txt(c,'$?',0,30,84,'2f9f5f'); c.restore()
    cmt(c,-w/2,0,w,h,'c22',1.,ic,'fff8dc','curious','bfe6ff',t); c.restore()
@shot('A01',0)
def _(s):   # back on the live stream: the next challenge drops in
    s.plate('home_live'); D=s.dur; W0=s.T; y,n=duo(s,'curious','curious'); k=W0('a01:challenge')-.1; [a.do(k,dur=.25,emo='wow',lean=8,look=(0,-.3)) for a in(y,n)]; liveui(s,118400,121900,True,3.,1750); s.prop(lambda c,t:qcard(c,t,.74*max(.01,pop(t,.12,.35,1.6)),lerp(1000,800,smooth((t-.1)/.4)),(99,99)) if t>.1 else None,'screen'); s.sfx(.14,'message_send',-4); s.sfx(k,'magic_shimmer',-12); x=s.project(-2.76,3.,1.06); s.cam(0,x[0],x[1]+40,1.15); s.cam(0,x[0],x[1]+50,1.4,dur=D)
@shot('A02','a02-0.10')
def _(s):   # the question: asleep = money?
    s.plate('home_live',blur=14); D=s.dur; W0=s.T; a=W0('a02:earn'); b=W0('a02:money')-.06; z=W0('a02:asleep')-.05; s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeWH(1920,1080),fill('0c0a2a',.35+.35*smooth((t-z)/.25))),qcard(c,t,1.05+.05*t,540,(z-1.0,b))),'screen'); s.sfx(a-.1,'pop',-7); s.sfx(b,'coin_ding',-6); s.cam(0,.5,.5,1.2)
@shot('A03','a02:asleep-0.08')
def _(s):   # they look at each other. oh yes
    s.plate('home_live',blur=.5); D=s.dur; W0=s.T; y,n=duo(s,'wow','wow'); liveui(s,121900,125000,False,5.,1750); y.do(.25,dur=.22,hyaw=6,look=(.6,0),emo='grin'); n.do(.32,dur=.22,hyaw=-6,look=(-.6,0),emo='grin'); [a.nod(.62,1,7) for a in(y,n)]; x=s.project(-2.76,3.,1.1); s.cam(0,x[0],x[1]-10,1.35); s.cam(0,x[0],x[1]-16,1.6,dur=D); s.sfx(.3,'pop',-10)
@shot('A04','a03-0.14')
def _(s):   # that night: the camera goes up at the foot of the bed
    s.plate('morn_wide'); D=s.dur; W0=s.T; k=W0('a03:prop'); dark(s,.62); at3(s,-.42,1.55,0,lambda c,t:(c.save(),c.translate(0,-9*max(0,1-(t-k-.1)/.3) if t>k-.2 else -9),ncam(c,t,104,-1,t>k+.55),c.restore()),'mid'); y=s.actor('tum',(.02,1.60,0),yaw=-62,emo='determined',order=3); y.do(-1,dur=.01,hpitch=4,lean=8,R=(6,2,36,'grip',0),L=(4,0,34,'grip',0)); y.do(k+.1,dur=.3,R=(6,-6,36,'grip',0),L=(4,-8,34,'grip',0)); s.sfx(k+.38,'clink',-5); s.sfx(0,'cicadas_evening',-8); L_=s.project(-1.86,1.62,.82); s.prop(lambda c,t:shine(c,*L_,360,.55+.03*math.sin(t*9),(255,190,110)),'screen' if 0 else 'top'); x=s.project(-.75,2.,.9); s.cam(0,.5,.5,1.02); s.cam(0,x[0],x[1],1.55,dur=D)
@shot('A05','a03:night-vision-0.06' if 0 else 'a03:camera-0.42')
def _(s):   # the lens. infrared ring comes on
    s.plate('morn_wide',blur=18); D=s.dur; W0=s.T; k=W0('a03:camera')-.05; dark(s,.62); s.prop(lambda c,t:(c.save(),c.translate(980,560),c.rotate(1.5*math.sin(t*1.4)),ncamf(c,t,1.35+.10*t,smooth((t-k)/.12)),c.restore(),shine(c,980,568,640,.30*smooth((t-k)/.12),(255,70,110))),'screen'); s.sfx(k,'pop',-5); s.sfx(k+.02,'magic_shimmer',-13); s.cam(0,.4,.5,1.2)
@shot('A06','a03:straight-0.10')
def _(s):   # through the finder: the pillow, dead centre
    s.plate('morn_side'); D=s.dur; W0=s.T; k=W0('a03:pillow')-.1; nvis(s,None); P=s.project(-1.80,2.6,.72); s.cam(0,P[0]+220,P[1]-60,1.25,rot=3); s.cam(k-.35,P[0],P[1]-10,1.75,dur=.45,ease='back')
    s.prop(lambda c,t:[c.drawPath(poly([(960+a*(230+90*(1-smooth((t-k)/.2)))-a*60,540+b*(170+60*(1-smooth((t-k)/.2)))),(960+a*(230+90*(1-smooth((t-k)/.2))),540+b*(170+60*(1-smooth((t-k)/.2)))),(960+a*(230+90*(1-smooth((t-k)/.2))),540+b*(170+60*(1-smooth((t-k)/.2)))-b*60)],False),stroke('ffe27a' if t>k+.15 else 'ffffff',9)) for a in(-1,1) for b in(-1,1)],'screen'); s.sfx(k+.15,'pop',-3); s.sfx(k-.3,'slide',-12)
@shot('A07','a04-0.12')
def _(s):   # click. lights off
    s.plate('morn_side'); D=s.dur; W0=s.T; k=W0('a04:lights')-.02; y=abed(s,rot=-40,yaw=28,emo='happy',look=(-.4,-.3)); y.do(-1,dur=.01,R=(4,-34,16,'relax',0),L=(4,-26,20,'relax',0)); P=s.project(-2.02,1.72,.98); y.do(.05,dur=.25,hyaw=-26); turn(y,k+.25,-84,.7,C=(-1.16,2.62,.62)); y.do(k+.3,dur=.3,hyaw=0,emo='tired',look=(0,.1)); dark(s,lambda t:.38 if t<k else .38+.44*smooth((t-k)/.06))
    s.prop(lambda c,t:(shine(c,P[0],P[1]-20,430,.75,(255,200,120)) if t<k else None,bighand(c,s.getlight(t),lerp(P[0]+330,P[0]+70,smooth((t-.02)/max(.1,k-.1))) +260*smooth((t-k-.1)/.3),lerp(P[1]+460,P[1]+150,smooth((t-.02)/max(.1,k-.1)))+300*smooth((t-k-.1)/.3),14,-24,'pinch','L')),'top'); s.sfx(k,'clink',0); s.sfx(k+.35,'sigh_cloth',-4); x=s.project(-1.45,2.5,.86); s.cam(0,x[0]-60,x[1],1.2); s.cam(0,x[0],x[1],1.5,dur=D)
@shot('A08','a04:go-0.06')
def _(s):   # eyes shut
    y=sleepy(s,'morn_night'); D=s.dur; W0=s.T; y.do(-1,dur=.01,emo='tired',lid=.5,look=(0,.2),mopen=0); y.do(.05,dur=.5,emo='sleepclosed',mopen=.05); dark(s,.78); s.sfx(.25,'breath',-5); a=y.bone('head',0,(0,-3,16))[1:]; s.cam(0,a[0],a[1],1.5); s.cam(0,a[0],a[1],1.8,dur=D)
@shot('A09','a05-0.14')
def _(s):   # next morning: Nadia storms in
    s.plate('morn_wide'); D=s.dur; W0=s.T; at3(s,-.42,1.55,0,lambda c,t:ncam(c,t,104,-1),'mid'); y=abed(s,C=(-1.16,2.62,.62),rot=-86,yaw=26,emo='sleepclosed',order=0); y.do(-1,dur=.01,R=(7,-34,14,'relax',0),L=(4,-20,20,'relax',0),mopen=.1); y.blinks=[]; n=nad(s,(1.9,1.35,0),yaw=-80,emo='wow',order=4); n.hold(-1,'R',phb(1.5)); n.do(-1,dur=.01,R=(10,6,30,'grip',0)); n.walk(-.1,D+.25,(-.55,1.95,0),run=True); s.fade(0,.22,.85,0,'fff4de'); s.sfx(0,'birds_day',-3); s.sfx(.05,'footsteps_run',-3); x=s.project(-1.2,2.3,.85); s.cam(0,.5,.5,1.); s.cam(0,x[0]+90,x[1]-40,1.45,dur=D)
@shot('A10','a05:wake-0.12')
def _(s):   # she shakes your shoulder
    s.plate('morn_side'); D=s.dur; W0=s.T; k=W0('a05:shaking')-.15; w=W0('a05:shoulder')-.02; y=abed(s,rot=-84,yaw=30,emo='sleepclosed',order=0,hair_=0) if 0 else abed(s,rot=-82,yaw=30,emo='sleepclosed',order=0); y.blinks=[]; y.do(-1,dur=.01,R=(4,-34,16,'relax',0),L=(4,-26,20,'relax',0),mopen=.1)
    n=nad(s,(-.78,2.16,0),yaw=-58,emo='wow',order=3,layer=1); n.do(-1,dur=.01,lean=20,hpitch=12,look=(-.5,-.5),R=(8,-6,32,'flat',0),L=(8,-6,32,'flat',0)); [n.touch(.10,h,lambda t,g=g:y.bone('neck',t,(g*9,-6,13)),.22,'flat') for h,g in(('R',-1),('L',1))]
    for i in range(int((D-k)/.16)): turn(y,k+.16*i,-82+(13 if i%2==0 else 0),.15,n=4); n.do(k+.16*i,dur=.14,lean=20+(7 if i%2==0 else 0))
    y.do(w,dur=.12,emo='shock',mopen=.1,look=(.5,.2)); s.sfx(k,'seat_creak',-4); s.sfx(k+.5,'seat_creak',-7); s.sfx(k,'sigh_cloth',-3); s.shake(k,7,.9); x=s.project(-1.25,2.5,.98); s.cam(0,x[0]+30,x[1]-40,1.2); s.cam(0,x[0]-10,x[1]-50,1.5,dur=D)
@shot('A11','a06-0.16')
def _(s):   # FIVE HUNDRED AND EIGHTEEN
    s.plate('morn_front',blur=6); D=s.dur; W0=s.T; n=nad(s,(-1.35,2.50,.05),yaw=6,emo='yell',order=2); n.do(-1,dur=.01,look=(0,0),lean=8,browh=8,pose='wide'); n.wob(0,D,'bob',2,5.5); n.wob(0,D,'hroll',5,3.1); s.shake(.05,10,.5); hcam(s,n,1.15,1.45,dy=(70,40)); s.sfx(0,'whoosh_fast',-9)
@shot('A12','a06:eighteen-0.14')
def _(s):   # $518 on the phone in her hand
    s.plate('morn_side',blur=14,fg=True); D=s.dur; W0=s.T; k=W0('a06:eighteen')-.02; f=scr_count(lambda t:lerp(371,518,smooth((t+.1)/(k+.35))),yo=0); g=scr_bal(518,-3,card=False)
    def ph(c,t): (f if t<k+.25 else g)(c,t)
    def q(c,t):
        u=back(clamp((t+.12)/.25),1.2); c.save(); c.translate(985+6*math.sin(t*21),560+700*(1-u)); c.rotate(-5+2*math.sin(t*17)); c.scale(1.06+.07*t,1.06+.07*t); bighand(c,CL,60,520,23,-88,'open',side='R',sleeve='ffc53a',cuff='ffc53a',who='nadia'); phoneface(c,ph,t)
        for j,yj in enumerate((262,350,434)): g_=limb([(236,yj+16),(190,yj),(126,yj+4)],[33,33,29]); c.drawPath(g_,stroke(INK,15)); c.drawPath(g_,fill('ffffff'))
        c.restore()
    s.prop(q,'screen'); s.sfx(k+.25,'coin_ding',-3); [s.sfx(.05+.09*i,'pop',-17) for i in range(int((k+.2)/.09))]; s.cam(0,.4,.5,1.25)
@shot('A13','a06:while+0.45')
def _(s):   # WHILE YOU WERE SNORING
    s.plate('morn_side'); D=s.dur; W0=s.T; v=W0('a06:you')-.1; z=W0('a06:snoring')-.05; y=s.actor('tum',(-1.42,2.62,.08),yaw=48,emo='shock',shadow=0,legs=0,order=0); y.clipdn=-43; y.do(-1,dur=.01,pose='lap',look=(.6,.3),eye=1.1,mopen=.05,hroll=-4,hyaw=8); n=nad(s,(-.52,2.06,0),yaw=-52,emo='yell',order=3,layer=1); n.hold(-1,'R',phb(1.5)); n.do(-1,dur=.01,R=(8,-4,36,'grip',0),L=(8,-10,26,'open',0),lean=8,look=(-.5,-.2)); n.wob(0,D,'bob',1.6,5); n.do(v,dur=.2,L=(2,4,42,'point',0),lean=14); y.do(v+.1,dur=.2,lean=-7,emo='curious'); y.do(z+.2,dur=.25,L=(6,6,18,'point',0),emo='wow',mopen=0); s.sfx(v,'whoosh_soft',-8); s.sfx(z+.3,'pop',-9); x=s.project(-1.0,2.4,1.12); s.cam(0,x[0],x[1]-10,1.2); s.cam(0,x[0]-10,x[1]-20,1.45,dur=D)
@shot('A14','a07-0.16')
def _(s):   # the footage
    y=sleepy(s,'morn_wide',C=(-1.16,2.62,.62)); D=s.dur; nvis(s); s.sfx(0,'record_scratch' if 0 else 'slide',-8); s.sfx(.05,'hospital_hum',-10); hd=lambda t:y.bone('head',t,(10,30,10))[1:3]; zzz(s,hd,0,'front',3,'d8ffe6'); x=s.project(-1.3,2.4,.8); s.cam(0,.5,.52,1.0); s.cam(0,x[0]+40,x[1]-20,1.5,dur=D)
@shot('A15','a07:at-0.06')
def _(s):   # 3:14 AM
    y=sleepy(s,'morn_side',rot=-82,yaw=34); D=s.dur; W0=s.T; nvis(s,None); k=.22; s.prop(lambda c,t:(lambda z:(c.save(),c.translate(1560,250),c.scale(z,z),seg7(c,'3:14',0,-70,170,'d8ffe6',.5,'0a3a22',.7),c.restore()))(max(.01,pop(t,k,.28,1.7))),'screen'); s.sfx(k,'clock_ticks',-2); s.sfx(k,'pop',-6); x=s.project(-1.5,2.5,.86); s.cam(0,x[0]+190,x[1]-90,1.3); s.cam(0,x[0]+150,x[1]-80,1.5,dur=D)
@shot('A16',"a07:you're-0.10")
def _(s):   # fast asleep, one arm hanging, snoring
    y=sleepy(s,'morn_side',rot=-80,yaw=38,mopen=.35,hroll=-12); D=s.dur; nvis(s); y.mcap=.6; y.do(-1,dur=.01,mopen=.1); [y.do(.1+.9*i,dur=.4,mopen=.5) for i in range(3)]; [y.do(.55+.9*i,dur=.35,mopen=.08) for i in range(3)]; s.sfx(.05,'breath',0); s.sfx(.9,'breath',-2); hd=lambda t:y.bone('head',t,(8,26,10))[1:3]; zzz(s,hd,0,'front',3,'d8ffe6'); a=y.bone('head',0,(0,-3,16))[1:]; s.cam(0,a[0]+70,a[1]-30,1.5); s.cam(0,a[0]+30,a[1]-20,1.95,dur=D)
@shot('A17','a08-0.12')
def _(s):   # the lids flutter
    y=sleepy(s,'morn_night',mopen=.05); D=s.dur; W0=s.T; nvis(s); k=W0('a08:fluttering')-.35; remlid(s,y,k,D+.1,6); s.sfx(k,'heartbeat',-9); a=y.bone('head',0,(0,2,20))[1:]; s.cam(0,a[0],a[1],1.4); s.cam(0,a[0],a[1],2.0,dur=D); ts=[k+.1+.17*i for i in range(int((D-k)/.17))]; [s.sfx(t,'coin_ding',-15) for t in ts[::2]]
@shot('A18','a08:in-0.06')
def _(s):   # coins hop out, one after another
    y=sleepy(s,'morn_side',rot=-82,yaw=34,mopen=.05); D=s.dur; nvis(s); remlid(s,y,0,D+.1,6); hd=lambda t:y.bone('head',t,(0,26,14))[1:3]; ts=[.05+.16*i for i in range(int(D/.16)+1)]; coinpop(s,hd,ts,r=30,up=230); [s.sfx(t,'coin_ding',-12) for t in ts[::2]]; x=s.project(-1.5,2.5,.95); s.cam(0,x[0],x[1]-40,1.55); s.cam(0,x[0],x[1]-50,1.75,dur=D)
@shot('A19','a09-0.14')
def _(s):   # dollar after dollar after dollar
    y=sleepy(s,'morn_wide'); D=s.dur; W0=s.T; nvis(s,'3:14'); hd=lambda t:y.bone('head',t,(0,24,14))[1:3]; ts=[.05+.12*i for i in range(int(D/.12)+1)]; coinpop(s,hd,ts,r=24,up=210); [s.sfx(t,'coin_ding',-12) for t in ts[::3]]; s.prop(lambda c,t:(lambda v:(c.save(),c.translate(1380,330),c.scale(1+.06*(1-(v%1)),1+.06*(1-(v%1))),otxt(c,f'${int(v)}',0,60,190,'d8ffe6'),c.restore()))(lerp(188,206,t/max(.5,D))*1.0),'screen'); s.sfx(.1,'money_thud' if 0 else 'pop',-12); x=s.project(-1.2,2.4,1.0); s.cam(0,x[0]+190,x[1]-60,1.25); s.cam(0,x[0]+170,x[1]-70,1.4,dur=D)
@shot('A20','a09:while-0.08')
def _(s):   # and you dream about pancakes
    y=sleepy(s,'morn_side',rot=-80,yaw=38,mopen=.1); D=s.dur; W0=s.T; dark(s,.42,layer='front'); k=W0('a09:dream')-.15; p=W0('a09:pancakes')-.05; remlid(s,y,0,D+.1,6); y.do(p-.1,dur=.3,smile=.9); y.wob(p,D+1,'mopen',.14,4); h=y.bone('head',0,(16,26,10))[1:3]
    def f(c,t):
        z=pop(t,k,.35,1.5); c.save(); c.translate(h[0]+560,h[1]-250); c.scale(max(.01,z),max(.01,z)); bubble(c,0,0,270+5*math.sin(t*3),1.,'fff4e0',(-320,190)); w=pop(t,p-.25,.35,1.8); c.save(); c.translate(0,126); c.scale(max(.01,w),max(.01,w)); pancs(c,1.02,t); [c.drawPath(spline([(x+10*math.sin(t*3+j),-250),(x-12*math.sin(t*3+j),-290),(x+10*math.sin(t*3+j+1),-330)],False),stroke('d8c8b8',8,.7)) for j,x in enumerate((-50,10,70))] if w>.9 and 0 else None; c.restore(); c.restore()
    s.prop(f,'front'); s.sfx(k,'pop',-6); s.sfx(p-.2,'magic_shimmer',-10); s.cam(0,h[0]+230,h[1]-50,1.3); s.cam(0,h[0]+290,h[1]-90,1.45,dur=D)
