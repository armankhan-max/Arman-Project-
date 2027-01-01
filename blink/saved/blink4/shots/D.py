import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def monshot(s,ui,plate='bank_tcu',z=((0,.84,0,0),),blur=8):
    """screen of the bank monitor in the blurred hall. z: (t,zoom,cx,cy[,dur]) cx,cy offset in screen px"""
    from stage import Track as Tk
    s.plate(plate,blur=blur); k=Tk(tuple(z[0][1:4])); [k.key(s.T(q[0]),tuple(q[1:4]),q[4] if len(q)>4 else .5) for q in z[1:]]
    def f(c,t):
        zz,cx,cy=k.at(t); zz*=1+.022*t; cx+=14*math.sin(t*.9); cy+=9*math.sin(t*1.3+1); c.save(); c.translate(960,540); c.scale(zz,zz); c.translate(-960-cx,-540-cy); mbezel(c); c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(0,0,1920,1080),26,26),True); ui(c,t); c.drawPath(poly([(1300,0),(1640,0),(980,1080),(640,1080)]),fill('ffffff',.045)); c.restore(); R(c,760,1150,400,500,10,'e6d6bc',16) if 0 else None; c.restore()
    s.prop(f,'screen'); s.cam(0,.5,.5,1.2)
TP=(0,1.2,.22); YB=(-.55,-.62,0)
def teller(s,**k): d=dict(yaw=-6,emo='warm',order=0); d.update(k); a=s.actor('tell',TP,**d); a.do(-1,dur=.01,R=(2,-26,28,'flat',0),L=(2,-26,28,'flat',0)); return a
def youb(s,at=(-.1,-.62,.28),**k): d=dict(yaw=0,emo='happy',order=3); d.update(k); return you3(s,at,1,**d)
def hallp(s): 
    A=[npc(s,n,(x,y,0),yaw=yw,emo='neutral',order=-6-i) for i,(n,x,y,yw) in enumerate(((33,-2.3,-4.4,50),(36,2.1,-4.2,-40)))]; [a.wob(0,s.dur+1,'hyaw',7,.3) for a in A]; return A
@shot('D01','c09.end+0.16')
def _(s):   # good question. even she has no idea
    s.plate('kitchen_table',blur=2); D=s.dur; W0=s.T; y=s.actor('tum',(.0,2.35,0),yaw=0,emo='nervous',order=0); k=W0('d01:good')-.05; y.do(k,dur=.3,pose='shrug',emo='curious',hroll=9,look=(0,0),browh=6); hcam(s,y,1.45,1.6,dy=(-10,-20)); s.sfx(k+.05,'pop',-7)
    def q(c,t):
        b=y.bone('head',t,(0,52,0)); z=pop(t,k+.1,.3,2.2); c.save(); c.translate(b[1]+230,b[2]+60); c.rotate(8*math.sin(t*5)); c.scale(max(.01,z),max(.01,z)); otxt(c,'?',0,36,110); c.restore()
    s.prop(q,'front')
@shot('D02','d01:the-0.12')
def _(s):   # the bank, next morning
    s.plate('bank_ext'); D=s.dur; W0=s.T; y=you3(s,(58.6,-5.0,0),1,yaw=40,emo='determined',order=3); y.walk(-.3,D+.3,(59.9,-2.9,0),turn=150); s.sfx(0,'birds_day',-3); s.sfx(0,'footsteps_walk',-5); s.cam(0,.5,.44,1.1); s.cam(0,.5,.56,1.15,dur=D)
@shot('D03','d01:straight-0.14')
def _(s):   # straight in
    s.plate('bank_wide'); D=s.dur; W0=s.T; t_=s.actor('tell',(0,1.2,.15),yaw=0,emo='warm',order=-3); y=you3(s,(.1,-5.2,0),1,yaw=180,emo='determined',order=3,layer=1); y.walk(-.3,D+.25,(-.05,-2.0,0)); s.sfx(0,'doors_swing',-4); s.sfx(.05,'footsteps_walk',-2); s.sfx(0,'crowd_murmur',-16); x=s.project(0,-1.,1.2); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1]-10,1.5,dur=D)
@shot('D04','d02-0.18')
def _(s):   # hi
    s.plate('bank_you',blur=2); D=s.dur; W0=s.T; hallp(s); y=youb(s); y.do(-1,dur=.01,L=(4,-26,28,'flat',0),R=(4,-26,28,'flat',0)); y.do(.1,dur=.22,pose='wave',emo='happy'); y.wob(.3,.7,'hroll',5,3); y.do(W0('d02:like')-.05,dur=.25,R=(4,-24,28,'flat',0),lean=7); p=hcam(s,y,1.35,1.6,dy=(70,50)); s.sfx(.15,'whoosh_soft',-12)
@shot('D05','d02:withdraw-0.10')
def _(s):   # some cash, please
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=teller(s,emo='warm'); y=youb(s,(-.47,-.32,.12),yaw=158,layer=1); y.do(-1,dur=.01,lean=5,R=(4,-22,28,'flat',0)); t_.do(-1,dur=.01,hyaw=-10,look=(-.5,-.1)); k=W0('d02:please')+.15; t_.do(k,dur=.25,hyaw=14,look=(.5,-.3),emo='happy'); t_.nod(.3,1,8); x=s.project(0,1.,1.35); s.cam(0,x[0]-10,x[1]+40,1.15); s.cam(0,x[0]+10,x[1]+30,1.35,dur=D)
def typing(s,a,t0,t1):
    a.do(t0,dur=.2,R=(2,-20,32,'claw',0),L=(2,-20,32,'claw',0)); a.wob(t0,t1,'bob',.7,7)
    for i,k in enumerate(np.arange(t0+.15,t1,.17)): a.do(k,dur=.08,R=(2,-20+(3 if i%2 else -2),32,'claw',0),L=(2,-20+(-2 if i%2 else 3),32,'claw',0))
def scrl(s,a=.24):
    """monitor light on her face"""
    x,y=s.project(.30,.9,1.35); s.prop(lambda c,t:shine(c,x,y,430,a*(.9+.1*math.sin(t*6)),(190,240,255)),'mid')
@shot('D06','d03-0.16')
def _(s):   # the teller pulls up the account
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=teller(s,emo='happy',yaw=16); t_.do(-1,dur=.01,hyaw=10,look=(.5,-.2)); typing(s,t_,.05,D); scrl(s); s.sfx(.1,'phone_typing',-1); k=W0('d03:account')-.1; t_.do(k,dur=.2,emo='curious',lean=5); x=s.project(.12,1.,1.35); s.cam(0,x[0],x[1]+40,1.35); s.cam(0,x[0],x[1]+25,1.6,dur=D)
def wheel(t,ks): return sum(n*smooth((t-k)/d) for k,d,n in ks)
def ticks(s,ks,g=-10):
    for k,d,n in ks:
        for j in range(min(6,int(n))): s.sfx(k+d*j/max(1,n)*.8,'pop',g-2*(j%2))
@shot('D07','d03:starts-0.14')
def _(s):   # she starts scrolling
    D=s.dur; W0=s.T; K=[(.25,.30,3),(.62,.30,4),(.98,.28,5),(1.3,.25,6)]; monshot(s,lambda c,t:monui(c,t,wheel(t,K),1+int(wheel(t,K)>12),cur=(1250,640,0)),z=((0,.80,-60,0),(0,.94,60,-10,D))); ticks(s,K); s.sfx(0,'whoosh_soft',-12)
@shot('D08','d03:keeps-0.14')
def _(s):   # and keeps scrolling
    s.plate('bank_tcu',blur=3); D=s.dur; W0=s.T; t_=teller(s,emo='curious',yaw=14); t_.blinks=[]; t_.do(-1,dur=.01,hyaw=6,look=(.3,.35)); N=7; [t_.do(.1+i*(D-.1)/N,dur=(D-.1)/N*.45,look=(.3,-.55)) for i in range(N)]; [t_.do(.1+(i+.5)*(D-.1)/N,dur=.06,look=(.3,.4)) for i in range(N)]; t_.do(D*.5,dur=.3,emo='worried',lean=8,eye=1.12)
    def rowsglow(c,t):
        p=t_.bone('head',t,(0,0,26)); u=(t*6)%1; [c.drawRoundRect(sk.Rect.MakeXYWH(p[1]-95,p[2]-120+((j+1-u)*46),190,20),10,10,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Color4f=sk.Color4f(.35,.75,.7,.16),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,7))) for j in range(5)]
    s.prop(lambda c,t:shine(c,*(lambda p:(p[1]+120,p[2]+40))(t_.bone('head',t)),330,.22+.06*math.sin(t*16),(190,240,255)),'front'); [s.sfx(.1+i*.13,'pop',-13-(i%2)) for i in range(int((D-.1)/.13))]; hcam(s,t_,1.2,1.5,dy=(15,-5))
@shot('D09','d04-0.14')
def _(s):   # twelve full pages
    D=s.dur; W0=s.T; a=W0('d04:twelve')-.15; e=W0('d04:pages')+.25; pg=lambda t:clamp(1+1.5*smooth(t/max(.1,a))+9.6*smooth((t-a)/(e-a)),1,12); sc=lambda t:(pg(t)-1)*11.3+t*1.5
    def ui(c,t):
        monui(c,t,sc(t),int(pg(t)+.05),cur=(1250,640,0))
    monshot(s,ui,z=((0,.84,0,0),(a,1.12,300,120,.8))); [s.sfx(x,'pop',-9) for x in np.arange(.1,e,.1)]; s.sfx(a,'whoosh_fast',-7); s.sfx(e,'coin_ding',-5)
@shot('D10','d04:and-0.12')
def _(s):   # still this morning
    D=s.dur; W0=s.T; k=W0('d04:this')-.15; K=[(.05,.3,3),(.42,.3,3)]
    def ui(c,t):
        monui(c,t,136+wheel(t,K),12,cur=(1180,720,0)); u=smooth((t-k)/.25)
        if u>0: y=[190+(i-(136+wheel(t,K)))*108+46 for i in range(138,152)]; yy=min(y,key=lambda q:abs(q-620)); z=1+.05*math.sin(t*8); c.save(); c.translate(1690,yy); c.scale(z*(1.3-.3*u),z*(1.3-.3*u)); c.drawRoundRect(sk.Rect.MakeXYWH(-150,-52,300,104),48,48,stroke('ff8f2e',13,u)); c.restore()
    monshot(s,ui,z=((0,1.05,200,80),(.1,1.5,560,80,.9))); ticks(s,K); s.sfx(k,'pop',-2); s.sfx(k+.1,'birds_day',-9)
@shot('D11','d04.end+0.04')
def _(s):   # she cannot believe it
    s.plate('bank_tell',blur=.5); D=s.dur; t_=teller(s,emo='shock',yaw=16); t_.do(-1,dur=.01,hyaw=10,look=(.5,-.2),mopen=.1,lean=10); t_.blink(.1,'RL',.05,.03,.06); scrl(s); x=s.project(.12,1.,1.35); s.cam(0,x[0],x[1]+30,1.5); s.cam(0,x[0],x[1]+25,1.6,dur=D)
@shot('D12','d05-0.14')
def _(s):   # slowly she looks up over the monitor
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=s.actor('tell',(.62,1.25,-.08),yaw=-4,emo='suspicious',order=0); t_.blinks=[]; t_.do(-1,dur=.01,look=(-.1,-.6),hpitch=5); k=W0('d05:looks')-.25; t_.do(.35,dur=k+.5-.35,at=(.62,1.25,.36)); t_.do(k+.35,dur=.4,look=(-.35,.05),hpitch=0,emo='shock',mopen=0); t_.do(k+.9,dur=.3,emo='suspicious',lid=.25); y=youb(s,(-.47,-.32,.12),yaw=150,emo='happy',layer=1); y.wob(0,D,'bob',1.2,1.1); y.do(-1,dur=.01,L=(2,-24,26,'flat',0)); x=s.project(.3,.8,1.55); s.cam(0,x[0]-30,x[1]+30,1.1); s.cam(0,x[0]+20,x[1]-20,1.4,dur=D); s.sfx(.35,'slide',-9); s.sfx(k+.3,'dong_low',-6)
@shot('D13','d06-0.10')
def _(s):   # what exactly...
    s.plate('bank_tcu',blur=3); D=s.dur; W0=s.T; t_=teller(s,emo='suspicious',yaw=-6); t_.do(-1,dur=.01,look=(-.1,0)); t_.do(W0('d06:exactly')+.1,dur=.3,hroll=-8,lean=8,browh=3); hcam(s,t_,1.25,1.5,dy=(25,5))
@shot('D14','d06:do-0.10')
def _(s):   # ...do you do for a living?
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=teller(s,emo='curious',yaw=-8); y=youb(s,(-.47,-.32,.12),yaw=156,emo='happy',layer=1); t_.do(-1,dur=.01,hyaw=-8,look=(-.5,0)); t_.do(.1,dur=.3,pose='mid',hroll=7); t_.do(W0('d06:living')-.1,dur=.3,pose='chin',emo='suspicious',hroll=-6,lean=7); [y.blink(q,'RL',.05,.04,.06) for q in(.6,1.1)]; x=s.project(-.1,.8,1.35); s.cam(0,x[0],x[1]+40,1.2); s.cam(0,x[0]+10,x[1]+30,1.4,dur=D)
@shot('D15','d07-0.34')
def _(s):   # I look at things.
    s.plate('bank_you',blur=3); D=s.dur; W0=s.T; hallp(s); y=youb(s,emo='dry'); y.blinks=[]; y.do(-1,dur=.01,L=(4,-26,28,'flat',0),R=(4,-26,28,'flat',0),look=(0,0),lid=.1,eye=1.1); hcam(s,y,1.7,1.8,dy=(50,45)); s.sfx(W0('d07.end')+.08,'cicadas_evening',-12)
@shot('D16','d08-0.14')
def _(s):   # yes ma'am, but...
    s.plate('bank_tcu',blur=3); D=s.dur; W0=s.T; t_=teller(s,emo='dry',yaw=-6); t_.nod(.1,2,7); t_.do(W0('d08:but')-.05,dur=.25,emo='curious',lean=9,R=(8,-4,30,'open',0),hroll=7,browh=5); hcam(s,t_,1.25,1.5,dy=(40,20))
@shot('D17','d09-0.16')
def _(s):   # the stare
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=teller(s,emo='curious',yaw=-8); t_.do(-1,dur=.01,hyaw=-8,look=(-.5,0),hroll=7,lean=8); y=youb(s,(-.47,-.32,.12),yaw=128,emo='dry',layer=1); y.do(.15,dur=.5,lean=16); t_.do(.6,dur=.4,lean=-3,emo='worried'); x=s.project(-.15,.6,1.38); s.cam(0,x[0],x[1]+30,1.45); s.cam(0,x[0]-10,x[1]+20,1.75,dur=D)
@shot('D18','d09:blink-0.12')
def _(s):   # blink, blink, blink
    s.plate('bank_you',blur=5); D=s.dur; W0=s.T; y=youb(s,emo='dry'); y.blinks=[]; y.do(-1,dur=.01,look=(0,0),eye=1.16,lid=0,lean=8); g=W0('d10'); K=[g+.02,g+.22,g+.42]; K=[max(.9,K[0]-.06),K[1],K[2]]; [y.blink(k-.06,'RL',.05,.04,.06) for k in K]; [s.sfx(k,'coin_ding',2+i) for i,k in enumerate(K)]; coinpop(s,lambda t:y.bone('head',t,(0,30,10))[1:3],K,r=46,up=170); y.do(K[2]+.25,dur=.2,emo='smug'); hcam(s,y,2.0,2.5,dy=(10,0)); s.sfx(.2,'heartbeat',-5)
@shot('D19','d11-0.12')
def _(s):   # pop up live
    D=s.dur; W0=s.T; k=W0('d11:three')+.02; K=[k,k+.36,k+.72]; kp=W0('d11:pop')-.05
    def ui(c,t):
        monui(c,t,0,1,new=K,cur=(1420+40*math.sin(t*1.7),830-30*t,0))
        for q in range(3):
            b=math.exp(-3*(t-kp-.14*q)) if t>kp+.14*q else 0
            if b>.03: z=8+10*b; c.drawRoundRect(sk.Rect.MakeXYWH(560-z,190+108*(2-q)-z,1240+2*z,92+2*z),26,26,stroke('35c070',9*b+.01,min(1,b*1.4)))
    monshot(s,ui,z=((0,.84,0,0),(.2,1.16,220,-120,.9))); [s.sfx(q,'coin_ding',0+i) for i,q in enumerate(K)]; [s.sfx(q,'slide',-10) for q in K]; [s.sfx(kp+.14*q,'pop',-5) for q in range(3)]
@shot('D20','d11:live-0.10')
def _(s):   # her face
    s.plate('bank_tell',blur=.5); D=s.dur; W0=s.T; t_=teller(s,emo='wow',yaw=14); t_.do(-1,dur=.01,hyaw=8,look=(.5,-.2),lean=9); scrl(s,.34); t_.do(.28,dur=.15,emo='shock',lean=-10,mopen=.4,pose='hidemouth',browh=8); t_.do(.85,dur=.25,hyaw=-12,look=(-.5,0)); y=youb(s,(-.47,-.32,.12),yaw=118,emo='smug',layer=1); y.do(.6,dur=.25,hroll=-6,emo='grin'); s.sfx(.28,'crowd_gasp',-12); s.shake(.28,7,.25); x=s.project(-.05,.8,1.38); s.cam(0,x[0],x[1]+35,1.35); s.cam(0,x[0],x[1]+25,1.55,dur=D)
