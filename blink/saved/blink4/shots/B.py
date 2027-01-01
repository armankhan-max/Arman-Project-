import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SV='fff0dc'; LP=(-.05,1.15,.17); YP=(-.45,-.62,0)
def lady(s,**k): d=dict(yaw=-10,emo='warm',order=0); d.update(k); return s.actor('lunch',LP,**d)
def tray_(items=()): return lambda c,t:trayside(c,items,1.,t,18,'ff8a4a')
PZ=lambda c,t:(c.save(),c.translate(0,-3),c.scale(1,.55),slicei(c,.17,90),c.restore()); CK=lambda c,t:(c.save(),c.translate(0,-2),c.scale(1,.5),cookiei(c,.11),c.restore()); TE=lambda c,t:teai(c,.15,1,t=t,o=8)
def traykid(s,a,items=((-9,PZ),(3,CK),(11,TE)),col='ff8a4a',**k): carry(s,a,items,off=(0,-20,24),col=col,w=17,sc=1.,**k)
def hall(s,ids=((7,-3.6,-3.2),(12,-2.0,-3.0),(22,1.6,-3.3),(31,3.2,-4.0),(5,-5.2,-5.2)),emo='happy',**k):
    """kids standing around in the back of the hall"""
    A=[]
    for i,(n,x,y) in enumerate(ids): a=npc(s,n,(x,y,0),yaw=(35,-35)[i%2],emo=emo,order=-9-i,**k); a.wob(0,s.dur+1,'hyaw',6,.5+.1*i); A.append(a)
    return A
@shot('B01','b01-0.18')
def _(s):   # lunch. the hall is still filling up, she is first
    s.plate('lunch_wide'); D=s.dur; y=you3(s,(1.9,-5.6,0),1,yaw=-30,emo='determined',pack=1,order=6); y.walk(-.2,D+.4,(.35,-1.9,0)); q=[npc(s,n,(x,yy,0),yaw=yw,emo='happy',order=3-i) for i,(n,x,yy,yw) in enumerate(((12,-3.6,-5.5,30),(22,-2.9,-5.6,-30),(7,3.6,-5.9,-40),(31,4.2,-6.0,-60)))]; [a.wob(0,D,'hroll',4,.9+.2*i) for i,a in enumerate(q)]; l=s.actor('lunch',(-.2,1.15,0),yaw=20,emo='warm',order=-5) if 0 else None
    s.sfx(0,'cafeteria_ambience',-9); s.sfx(.0,'footsteps_walk',-3); a=s.project(.9,-3.,1.1); s.cam(0,.5,.5,1.0); s.cam(0,a[0]-60,a[1]-40,1.3,dur=D)
@shot('B02','b01:cafeteria-0.10')
def _(s):   # up to the counter
    s.plate('lunch_counter'); D=s.dur; l=lady(s,emo='warm'); y=you3(s,(-2.1,-1.0,0),1,yaw=70,emo='determined',pack=1,order=5,layer=1); y.walk(-.3,1.0,(-.62,-.66,0),turn=150); y.do(1.0,dur=.25,hyaw=-10,lean=5,R=(4,-24,26,'flat',0),L=(4,-24,26,'flat',0)); l.do(.5,dur=.25,hyaw=-16,look=(-.6,-.1)); s.sfx(0,'footsteps_walk',-3); s.sfx(1.05,'thump',-8); s.sfx(1.15,'bell',-12); x=s.project(-.4,.2,1.2); s.cam(0,x[0]-60,x[1],1.15); s.cam(0,x[0],x[1],1.35,dur=D)
@shot('B03','b02-0.12')
def _(s):   # excuse me
    s.plate('lunch_you',blur=2); D=s.dur; W0=s.T; hall(s); y=you3(s,(-.42,-.62,.20),1,yaw=6,emo='determined',pack=1,order=3); y.do(-1,dur=.01,R=(2,-26,26,'flat',0),L=(2,-26,26,'flat',0),lean=6,hpitch=0); y.do(W0('b02:how')-.1,dur=.25,emo='curious',browh=5,R=(4,-8,32,'pinch',0),lean=10); y.do(W0('b02:every')-.1,dur=.2,emo='determined'); hcam(s,y,1.35,1.75,dy=(80,50))
def foodcu(s,plate,z=(1.0,1.18),snd=0):
    s.plate(plate); s.cam(0,.5,.5,z[0]); s.cam(0,.5,.52,z[1],dur=s.dur); s.sfx(.02,'pop',-6); s.sfx(0,'whoosh_soft',-10)
@shot('B04','b02:pizza-0.10')
def _(s):   # every slice
    foodcu(s,'lunch_fpz',(1.0,1.15)); steam_f(s,960*1.2,760)
def steam_f(s,x,y,n=5,sp=260):
    q=random.Random(4); E=[(q.uniform(-sp,sp),q.uniform(0,1),q.uniform(.8,1.4)) for _ in range(n)]
    def f(c,t):
        for dx,ph,z in E:
            u=(t*.45*z+ph)%1; P=[(x+dx+22*math.sin(t*3+i*.9+ph*6),y-u*330-i*46) for i in range(5)]; c.drawPath(spline(P,False),sk.Paint(AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=20,StrokeCap=sk.Paint.kRound_Cap,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,11),Color4f=sk.Color4f(1,1,1,.32*math.sin(u*3.14))))
    s.prop(f,'front')
@shot('B05','b02:cookie-0.10')
def _(s): foodcu(s,'lunch_fck')   # every cookie
@shot('B06','b02:iced-0.10')
def _(s): foodcu(s,'lunch_ftea',(1.0,1.15)); s.sfx(.15,'clink',-4)   # every iced tea
@shot('B07','b02:in-0.06')
def _(s):   # in this room, today
    s.plate('lunch_you'); D=s.dur; W0=s.T; A=hall(s); y=you3(s,(-.42,-.62,.20),1,yaw=6,emo='determined',pack=1,order=3); y.do(-1,dur=.01,R=(4,-20,28,'flat',0),L=(4,-20,28,'flat',0)); y.do(.05,dur=.25,pose='wide',emo='grin',hpitch=-4); [a.do(.3+.08*i,dur=.2,hyaw=0,look=(0,0),emo='curious') for i,a in enumerate(A)]; s.sfx(.05,'whoosh_soft',-6); hcam(s,y,1.35,1.12,dy=(80,60))
@shot('B08','b02.end+0.12')
def _(s):   # the lunch lady laughs
    s.plate('lunch_cu',blur=2); D=s.dur; W0=s.T; l=lady(s,yaw=-14,emo='curious'); l.do(-1,dur=.01,L=(2,-26,26,'flat',0),R=(2,-26,26,'flat',0),look=(-.3,-.1)); l.do(.28,dur=.18,emo='laugh',lean=-5); l.laugh(.3,D+.2,1.3); l.do(.35,dur=.25,R=(-14,-15,18,'flat',0)); s.sfx(.35,'crowd_laugh',-22); hcam(s,l,1.0,1.15,dy=(110,90))
@shot('B09','b04-0.10')
def _(s):   # for the whole school?
    s.plate('lunch_counter',blur=1); D=s.dur; W0=s.T; l=lady(s,emo='happy'); y=you3(s,(-.72,-.66,0),1,yaw=152,emo='determined',pack=1,order=5,layer=1); y.do(-1,dur=.01,hyaw=-8,R=(4,-24,26,'flat',0),L=(4,-24,26,'flat',0)); l.do(-1,dur=.01,hyaw=-14,look=(-.5,-.1)); l.do(W0('b04:for')-.05,dur=.25,pose='wide',emo='wow'); l.do(W0('b04:school')+.2,dur=.3,pose='chin',emo='curious',look=(.2,.6)); k=W0('b04:four')-.05; l.do(k,dur=.2,pose='mid',emo='warm',look=(-.5,-.1)); R_=s.project(-.75+.42,.25,1.02)
    x=s.project(-.2,.5,1.25); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0]+10,x[1]-10,1.55,dur=D)
    P=s.project(.5,.9,1.5); s.prop(lambda c,t:ndcount(c,min(t,k+.7),k,'$400',P[0]+180,P[1]-40,145),'front'); s.sfx(k,'coin_ding',-4)
@shot('B10','b04.end+0.06')
def _(s):   # hold my backpack
    s.plate('lunch_counter',blur=1); D=s.dur; W0=s.T; l=lady(s,emo='happy'); l.do(-1,dur=.01,hyaw=-14,look=(-.5,-.1),pose='mid'); y=you3(s,(-.72,-.66,0),1,yaw=52,emo='determined',order=5,layer=1); k=W0('b05:backpack')-.38; y.do(-1,dur=.01,lean=4,look=(.3,0)); y.do(.10,dur=.3,R=(16,2,30,'grip',0),L=(4,0,34,'grip',0),twist=12); y.do(k,dur=.16,R=(4,8,46,'open',0),L=(4,8,46,'open',0),lean=12); A=lambda t:y.bone('chest',t,(12,-16,34))[1:3]; B=lambda t:l.bone('chest',t,(0,-4,26))[1:3]
    l.do(k+.05,dur=.2,pose='hug',emo='shock',lean=-6); l.do(k+.55,dur=.25,emo='curious',lean=0)
    def f(c,t):
        u=clamp((t-k-.02)/.30); a,b=A(min(t,k)),B(t); m=s.ppm(-.3,.4,1)/100; x,yy=lerp(a[0],b[0],u),lerp(a[1],b[1],u)-60*math.sin(u*3.14); c.save(); c.translate(x,yy+26*m); c.rotate(-14*math.sin(u*3.14)+4*math.sin(t*4)*(u==0)); bpack(c,.135*m*1.25,'4f74e8',t); c.restore()
    s.prop(f,'top'); s.sfx(.1,'sigh_cloth',-4); s.sfx(k,'whoosh_soft',-3); s.sfx(k+.3,'thump',0); x=s.project(-.35,.4,1.2); s.cam(0,x[0],x[1],1.4); s.cam(0,x[0]+30,x[1],1.55,dur=D)
@shot('B11','b06-0.05')
def _(s):   # under the skylight
    s.plate('lunch_low'); D=s.dur; W0=s.T; y=you3(s,(-.7,-3.4,0),1,yaw=0,emo='determined',order=5); k=W0('b06:straight')-.25; y.do(-1,dur=.01,hpitch=2); y.do(k,dur=.45,hpitch=-15,look=(0,.95),L=(8,-38,6,'fist',0),R=(8,-38,6,'fist',0)); A=[npc(s,n,(x,yy,0),yaw=yw,emo='curious',order=-3-i) for i,(n,x,yy,yw) in enumerate(((12,-2.4,-2.6,40),(7,1.1,-2.5,-40),(22,1.75,-2.7,-46)))]; [a.do(.8+.15*i,dur=.3,look=(.3*(1,-1,-1)[i],.9),hpitch=-10) for i,a in enumerate(A)]
    x0,y0=s.project(-.7,-3.4,3.5); G=s.project(-.7,-3.4,0); s.prop(lambda c,t:c.drawPath(poly([(x0-430,-200),(x0+430,-200),(G[0]+330,G[1]+40),(G[0]-330,G[1]+40)]),sk.Paint(BlendMode=sk.BlendMode.kPlus,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,40),Color4f=sk.Color4f(1,.97,.85,.22*smooth((t-.2)/.6)))),'back'); s.sfx(.3,'magic_shimmer',-7); s.cam(0,.5,.56,1.05); s.cam(0,.5,.5,1.2,dur=D)
@shot('B12','b06:bright-0.12')
def _(s):   # through her eyes: white glare
    s.plate('lunch_sky'); D=s.dur; g=lambda t:.55+.45*smooth(t/1.0); s.prop(lambda c,t:(shine(c,1152,540,760*g(t),.70*g(t),(255,244,205))),'front'); rays(s,960,520,0) if 0 else None; eyelids(s,lambda t:.92-.22*smooth(t/1.0)+.05*math.sin(t*9)); s.sfx(0,'magic_shimmer',-6); s.cam(0,.5,.5,1.0); s.cam(0,.5,.5,1.22,dur=D,rot=3)
def ring50(c,x,y,r,v,mx=50):
    c.drawCircle(x,y,r,fill('1a1140',.55)); c.drawCircle(x,y,r,stroke('ffffff',r*.14,.35)); c.drawArc(sk.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*clamp(v/mx),False,stroke('ffc93f',r*.16)); txt(c,str(int(v)),x,y+r*.30,r*.86)
def skyface(s,z=(1.5,2.0),dy=(10,0),**k):
    s.plate('lunch_low',blur=6); y=you3(s,(-.7,-3.4,0),1,yaw=0,emo='determined',order=5); d=dict(hpitch=-12,look=(0,.8),eye=1.16,lid=0); d.update(k); y.do(-1,dur=.01,**d); hcam(s,y,*z,dy=dy); return y
def skyglow(s,y,a=.5): s.prop(lambda c,t:shine(c,*(lambda p:(p[1],p[2]-260))(y.bone('head',t)),760,a,(255,250,220)),'back'); s.prop(lambda c,t:shine(c,*(lambda p:(p[1],p[2]-330))(y.bone('head',t)),360,a*.16,(255,250,220)),'front')
@shot('B13','b06:for-0.12')
def _(s):   # fifty seconds
    D=s.dur; W0=s.T; y=skyface(s,(1.35,1.7)); skyglow(s,y); y.do(.5,dur=.8,wob=.7,gloss=1.,browa=7); y.tremble(.6,D+.1,.5); e=W0('b06:seconds')+.25; s.prop(lambda c,t:ring50(c,1560,250,120,50*clamp((t+.1)/(e+.1))),'screen'); s.sfx(0,'clock_ticks',-1)
@shot('B14','b07-0.20')
def _(s):   # eyes watering
    D=s.dur; W0=s.T; y=skyface(s,(2.0,2.5),(0,-10),wob=1.,gloss=1.,browa=10,tear=1.); skyglow(s,y,.35); y.tremble(0,D+.1,.8); s.prop(lambda c,t:ring50(c,1560,250,120,50),'screen'); s.sfx(.1,'drip1',-3); s.sfx(.5,'drip2',-4)
@shot('B15','b07:blinking-0.14')
def _(s):   # blinking like a strobe light
    D=s.dur; W0=s.T; y=skyface(s,(1.5,1.25),(20,40),wob=1.,gloss=1.,tear=1.,browa=8); K=[.06+.115*i for i in range(int((D-.06)/.115))]; [y.blink(t,'RL',.03,.025,.035) for t in K]; [s.sfx(t,'coin_ding',-7+.3*i) for i,t in enumerate(K)]; [s.sfx(t,'flash',-20) for t in K[::3]]
    def st(c,t):
        for i,k in enumerate(K):
            u=(t-k)/.07
            if 0<=u<1: c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff' if i%2 else 'fff0a8',.42*(1-u)))
    s.prop(st,'screen'); coinpop(s,lambda t:y.bone('head',t,(18*math.sin(t*40),14,20))[1:3],K,r=32,up=230); s.prop(lambda c,t:(lambda v:otxt(c,f'${v}',1560,300,160))(int(lerp(120,402,clamp(t/(D-.25))))),'screen')
@shot('B16','b08-0.12')
def _(s):   # back to the counter
    s.plate('lunch_counter'); D=s.dur; W0=s.T; l=lady(s,emo='worried'); B=lambda c,t:(c.save(),c.translate(*(lambda p:(p[1],p[2]+30*s.ppm(0,1,1)/100))(l.bone('chest',t,(0,-8,26)))),bpack(c,.16*s.ppm(0,1,1)/100,'4f74e8',t),c.restore()); l.do(-1,dur=.01,pose='hug',hyaw=-16,look=(-.6,-.1)); s.prop(B,'mid'); y=you3(s,(-2.5,-1.2,0),1,yaw=70,emo='smug',order=5,layer=1); y.do(-1,dur=.01,red=.8 if 0 else 0); y.walk(-.3,1.02,(-.62,-.66,0),turn=150); y.do(0,dur=.2,pose='wipe'); y.do(.5,dur=.25,pose='rest'); y.do(1.02,dur=.2,R=(2,-12,36,'pinch',0)); y.hold(.9,'R',lambda c,a=None,h=None,ang=0:(c.save(),c.translate(0,-6),card_(c,.09),c.restore())); s.sfx(0,'footsteps_walk',-1); x=s.project(-.4,.2,1.2); s.cam(0,x[0]-90,x[1],1.15); s.cam(0,x[0],x[1],1.4,dur=D)
@shot('B17','b08:tap-0.14')
def _(s):   # tap. approved
    s.plate('lunch_ftea',blur=14); D=s.dur; W0=s.T; k=W0('b08:tap')+.10; ok=W0('b08:approved')-.05
    def f(c,t):
        c.save(); c.translate(1010,600); c.rotate(-5); c.scale(1.12,1.12); termd(c,t,'ok' if t>=ok else 'idle','$400',paper=smooth((t-ok-.15)/.5)*.85 if t>ok+.15 else 0,k=ok if t>=ok else 0); c.restore(); u=smooth((t-k+.3)/.3)*(1-smooth((t-k-.35)/.3)); x,y=lerp(300,690,u),lerp(1100,520,u); c.save(); c.translate(x,y); c.rotate(-28+10*u); card_(c,1.5); c.restore(); bighand(c,CL,x-150,y+150,19,-38,'pinch',side='L',sleeve=SV)
    s.prop(f,'screen'); s.sfx(k,'pop',0); s.sfx(ok,'coin_ding',3); s.sfx(ok+.05,'magic_shimmer',-4); s.sfx(ok+.2,'paper_unfold',-5); confetti(s,ok,n=46) if 1 else None; s.cam(0,.5,.5,1.1); s.cam(0,.5,.5,1.25,dur=D)
@shot('B18','b09-0.14')
def _(s):   # the first kid and his tray
    s.plate('lunch_counter'); D=s.dur; W0=s.T; l=lady(s,emo='happy',pose='hips'); y=you3(s,(.55,-.72,0),1,yaw=-44,emo='smug',order=5,layer=1); y.do(-1,dur=.01,R=(10,-20,-4,'relax',0),L=(-14,-22,20,'flat',0),side=7,look=(-.6,0)); b=s.actor('boy1',(-3.0,-.95,0),yaw=80,emo='happy',order=6,layer=1); b.walk(-.3,1.15,(-1.0,-.85,0),turn=40); traykid(s,b,layer='top'); b2=s.actor('boy2',(-4.2,-1.,0),yaw=80,emo='happy',order=4,layer=1); b2.walk(-.3,1.3,(-2.1,-.95,0),turn=50); s.sfx(0,'footsteps_walk',-2); x=s.project(-.4,-.3,1.15); s.cam(0,x[0]-70,x[1]+20,1.1); s.cam(0,x[0]-40,x[1]+20,1.25,dur=D)
def walh(c,a=None,h=None,ang=0): c.save(); c.translate(0,-3); PR.wallet(c); c.restore()
def coveredshot(s,kid,ids,k0,blurb=0,emo='wow'):
    s.plate('lunch_you',blur=1.5); D=s.dur; hall(s,((22,1.6,-3.3),(31,-3.2,-4.0))); y=you3(s,(-.05,-.62,0),1,yaw=26,emo='smug',order=3); b=s.actor(kid,(-.85,-.66,0) if 0 else (.78-1.62,-.64,0),yaw=-30 if 0 else -34,emo='curious',order=2); return y,b
@shot('B19','b10-0.16')
def _(s):   # put your wallet away
    s.plate('lunch_you',blur=1.5); D=s.dur; W0=s.T; hall(s,((22,1.9,-3.3),(31,-3.0,-4.0))); y=you3(s,(.02,-.62,.20),1,yaw=30,emo='smug',order=3); b=s.actor('boy1',(-.98,-.66,.20),yaw=-34,emo='curious',order=2); b.hold(-1,'R',walh); b.do(-1,dur=.01,R=(-4,-14,28,'grip',0),L=(-8,-12,26,'pinch',0),look=(-.3,-.5),hpitch=6); y.do(-1,dur=.01,R=(2,-30,8,'relax',0)); y.do(.06,dur=.2,L=(4,-2,38,'flat',0),look=(.6,0)); k=W0('b10:covered')-.15; b.do(W0('b10:away'),dur=.2,emo='curious',hpitch=0,look=(-.6,.1)); b.do(k+.2,dur=.15,emo='wow',R=(-2,-24,24,'grip',0)); y.do(k,dur=.15,emo='grin'); s.sfx(.1,'sigh_cloth',-7); p=s.project(-.48,-.64,1.42); s.cam(0,p[0],p[1]+40,1.5); s.cam(0,p[0]+10,p[1]+30,1.75,dur=D)
@shot('B20','b11-0.10')
def _(s):   # the second kid
    s.plate('lunch_counter'); D=s.dur; W0=s.T; l=lady(s,emo='happy',pose='hips'); y=you3(s,(.55,-.72,0),1,yaw=-44,emo='smug',order=5,layer=1); y.do(-1,dur=.01,R=(10,-20,-4,'relax',0),L=(-14,-22,20,'flat',0),side=7,look=(-.6,0)); b1=s.actor('boy1',(.9,-1.25,0),yaw=76,emo='laugh',order=7,layer=1); b1.walk(-.3,1.0,(2.9,-1.4,0)); traykid(s,b1,layer='top'); b=s.actor('boy2',(-2.1,-.95,0),yaw=80,emo='happy',order=6,layer=1); b.walk(-.2,.6,(-.95,-.85,0),turn=40); traykid(s,b,((-8,PZ),(4,TE)),'5fd0c0',layer='mid' if 0 else 'top'); g=npc(s,12,(-3.4,-1,0),yaw=80,emo='happy',order=4,layer=1); g.walk(-.3,.8,(-2.0,-.95,0),turn=50); s.sfx(0,'footsteps_walk',-2); s.sfx(.5,'shoe_squeak',-9); x=s.project(-.4,-.3,1.15); s.cam(0,x[0]-40,x[1]+20,1.25); s.cam(0,x[0]-20,x[1]+20,1.4,dur=D)
@shot('B21','b12-0.22')
def _(s):   # covered. she does not even look
    s.plate('lunch_you',blur=1.5); D=s.dur; W0=s.T; hall(s,((22,1.9,-3.3),(31,-3.0,-4.0))); y=you3(s,(.02,-.62,.20),1,yaw=10,emo='smug',order=3); b=s.actor('boy2',(-.98,-.66,.20),yaw=-34,emo='curious',order=2); y.hold(-1,'R',sliceh(1.1)); y.do(-1,dur=.01,R=(-8,-8,28,'pinch',0),L=(0,-30,8,'relax',0),look=(-.3,.3)); y.do(.08,dur=.16,L=(16,0,34,'flat',0),hyaw=-8); b.do(.3,dur=.15,emo='wow',pose='mid'); s.sfx(.1,'whoosh_soft',-8); s.sfx(.22,'pop',-6); p=s.project(-.45,-.64,1.42); s.cam(0,p[0],p[1]+30,1.6); s.cam(0,p[0]+20,p[1]+30,1.72,dur=D)
@shot('B22','b13-0.12')
def _(s):   # word spreads
    s.plate('lunch_wide'); D=s.dur; W0=s.T; P=[(12,-3.5,-5.5,40),(22,-2.85,-5.55,-40),(7,-.9,-5.7,40),(31,-.25,-5.7,-40),(5,1.5,-5.6,40),(25,2.1,-5.6,-40),(9,-.4,-7.9,40),(17,.25,-7.9,-40),(14,3.3,-7.7,-50),(28,3.95,-5.9,-60)]; K=[.0,.16,.34,.48,.66,.80,.95,1.05,1.18,1.25]; A=[]
    for i,(n,x,y,yw) in enumerate(P):
        a=npc(s,n,(x,y,0),yaw=yw,emo='neutral',order=int(10-y*10)); a.do(K[i],dur=.15,emo='wow',lean=7 if i%2==0 else 0); a.do(K[i]+.25,dur=.2,pose='hidemouth' if i%2==0 else 'mid'); A.append(a); s.sfx(K[i],'pop',-11+i*.4)
    def bb(c,t):
        for i,a in enumerate(A):
            k=pop(t,K[i]+.05,.25,2.)
            if k>0: b=a.bone('head',t,(0,34,0)); r=34+b[2]*.03; c.save(); c.translate(b[1],b[2]-20); bubble(c,0,0,r,k,'ffffff',(-r*.5,r*.9)); c.scale(k,k); slicei(c,r/110,14*math.sin(t*6+i)) if i%3!=1 else txt(c,'$0',0,r*.32,r*.85,'2f9f5f'); c.restore()
    s.prop(bb,'top'); s.sfx(.2,'crowd_murmur',-5); s.cam(0,.44,.52,1.3); s.cam(0,.52,.55,1.05,dur=D)
@shot('B23','b13:in-0.10')
def _(s):   # ten seconds later: the whole school
    s.plate('lunch_counter'); D=s.dur; W0=s.T; l=lady(s,emo='shock',pose='wide'); l.wob(0,D,'hyaw',10,2.2); Q=[('boy1',-.2,.0),(12,-1.0,.06),(22,.75,.10),(7,-1.9,.14),(31,1.6,.18),(5,.25,.26),(25,-1.4,.3),(17,1.2,.34)]
    for i,(n,x,dl) in enumerate(Q):
        d=-1 if x<0 else 1; a=(s.actor(n,(x+d*3.2,-1.0-.10*i,0),yaw=-80*d,emo='happy',order=10+i,layer=1) if isinstance(n,str) else npc(s,n,(x+d*3.2,-1.0-.10*i,0),yaw=-80*d,emo='happy',order=10+i,layer=1)); a.walk(-.45+dl,.45+dl,(x,-.8-.11*i,0),run=True,turn=155+10*(i%3)); a.do(.5+dl,dur=.15,pose=('cheer','upR','up')[i%3]); a.wob(.5+dl,D+.2,'bob',3,3.1+.2*i)
    y=you3(s,(2.35,-.9,0),1,yaw=-30,emo='happy',order=9,layer=1) if 0 else None; s.sfx(0,'kidsrun',-3); s.sfx(.4,'crowd_cheer',-5); s.shake(.35,8,.4); x=s.project(-.1,-.2,1.15); s.cam(0,x[0],x[1]+10,1.0); s.cam(0,x[0],x[1],1.15,dur=D)
TS=(-2.2,-3.68,0); SS=(-1.38,-3.68,0)
def tablepizza(s,eat_=1):
    P=s.project(-2.2,-4.4,.76); m=s.ppm(-2.2,-4.4,.76)/100
    def f(c,t):
        c.save(); c.translate(P[0]+4*m,P[1]-2*m); trayside(c,((-9,PZ),(3,CK),(12,TE)),m*1.05,t,18,'ff8a4a'); c.restore()
    s.prop(f,'front')
@shot('B24','b14-0.10')
def _(s):   # finally a quiet slice
    s.plate('lunch_table',blur=.5); D=s.dur; W0=s.T; y=you3(s,TS,1,yaw=4,emo='happy',sit=.45,order=3); y.hold(-1,'R',sliceh(1.25)); y.do(-1,dur=.01,R=(-6,-12,28,'pinch',0),L=(-4,-20,26,'flat',0)); y.touch(.1,'R',lambda q:y.bone('head',q,(-3,-17,27)),.2,'pinch'); y.wob(.3,.75,'mopen',.25,6); tablepizza(s); s.sfx(.35,'pop',-9); A=[npc(s,n,(x,-2.2,0),yaw=yw,emo='happy',order=-5) for n,x,yw in((12,-3.6,150),(7,-.4,170),(22,.3,160))]; [a.wob(0,D,'bob',2,2+.3*i) for i,a in enumerate(A)]; x=s.project(-2.0,-3.7,1.05); s.cam(0,x[0],x[1]-10,1.5); s.cam(0,x[0]+10,x[1]-20,1.7,dur=D)
@shot('B25','b14:girl-0.34')
def _(s):   # the most famous girl of the senior year
    s.plate('lunch_low',blur=3); D=s.dur; W0=s.T; g=s.actor('sen',(-1.1,-2.3,0),yaw=10,emo='smug',order=3); g.walk(-.5,D+.2,(-.75,-3.9,0)); g.do(-1,dur=.01,pose='hips',wind=.8); g.do(W0('b14:senior'),dur=.3,hroll=-10,hyaw=14); g.do(W0('b14:year')-.1,dur=.3,hroll=4,hyaw=-4,emo='happy'); p=g.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0],p[1]+150,1.25); s.cam(0,p[0]+10,p[1]+20,1.5,dur=D); s.prop(lambda c,t:shine(c,p[0],p[1]-120,760,.45,(255,210,240)),'back'); s.prop(lambda c,t:[PR.sparkle(c,p[0]+x*(1+.1*t),p[1]+yy-40*t,26*abs(math.sin(t*3+i*1.3)),1,'fff3b0') for i,(x,yy) in enumerate(((-330,-60),(330,-160),(-250,190),(300,140),(0,-330)))],'front'); s.sfx(0,'magic_shimmer',-1); s.sfx(.1,'footsteps_walk',-5)
@shot('B26','b14:never-0.20')
def _(s):   # me? behind me? 
    s.plate('lunch_table',blur=3); D=s.dur; W0=s.T; y=you3(s,TS,1,yaw=4,emo='curious',sit=.45,order=3); y.hold(-1,'R',sliceh(1.25)); y.do(-1,dur=.01,R=(-6,-14,28,'pinch',0),L=(-4,-20,26,'flat',0),look=(.5,.2)); y.do(.18,dur=.18,hyaw=-36,look=(-.8,0)); y.do(.55,dur=.18,hyaw=34,look=(.8,0)); y.do(.92,dur=.2,hyaw=0,look=(.5,.1),emo='suspicious',L=(-12,-12,20,'point',0)); hcam(s,y,1.8,2.1,dy=(50,40)); s.sfx(.18,'whoosh_soft',-12); s.sfx(.55,'whoosh_soft',-12)
@shot('B27','b14:sits-0.28')
def _(s):   # right next to you
    s.plate('lunch_table',blur=.5); D=s.dur; W0=s.T; k=W0('b14:down')+.0; y=you3(s,TS,1,yaw=14,emo='suspicious',sit=.45,order=3); y.hold(-1,'R',sliceh(1.25)); y.do(-1,dur=.01,R=(-6,-14,28,'pinch',0),L=(-4,-20,26,'flat',0),look=(.6,.4)); tablepizza(s); g=s.actor('sen',SS,yaw=-16,emo='happy',sit=.45,order=4); g.do(-1,dur=.01,sitting=0,at=(-.95,-3.60,0)); g.do(.05,dur=.35,at=(-1.38,-3.68,0)); g.do(k-.12,dur=.26,sitting=1,ease='in'); g.do(k+.3,dur=.35,at=(-1.58,-3.68,0),side=-7,hyaw=-16,look=(-.7,0)); y.do(k+.45,dur=.12,side=-8,emo='shock',mopen=0,at=(-2.27,-3.68,0)); g.do(k+.7,dur=.25,pose='chin',hroll=-8); s.sfx(k+.1,'thump',-3); s.sfx(k+.45,'seat_creak',-8); s.sfx(.05,'magic_shimmer',-9); x=s.project(-1.85,-3.7,1.05); s.cam(0,x[0],x[1]+20,1.35); s.cam(0,x[0]-20,x[1]+5,1.7,dur=D)
@shot('B28','b15-0.10')
def _(s):   # hey, bestie
    s.plate('lunch_table',blur=3); D=s.dur; W0=s.T; y=you3(s,(-2.27,-3.68,0),1,yaw=14,emo='suspicious',sit=.45,order=3); y.hold(-1,'R',sliceh(1.25)); y.do(-1,dur=.01,R=(-6,-14,28,'pinch',0),L=(-4,-20,26,'flat',0),look=(.7,.1),side=-8); g=s.actor('sen',(-1.58,-3.68,0),yaw=-16,emo='happy',sit=.45,order=4); g.do(-1,dur=.01,side=-7,hyaw=-14,look=(-.7,0),pose='chin',hroll=-8); g.do(W0('b15:what')-.1,dur=.25,R=(8,2,26,'open',0),hroll=6,emo='curious'); k=W0('b15:next'); y.do(k,dur=.2,hyaw=-14,look=(0,0),emo='dry'); g.wob(0,D,'hroll',3,1.2); x=s.project(-1.92,-3.7,1.18); s.cam(0,x[0],x[1]+20,1.85); s.cam(0,x[0]-10,x[1]+5,2.05,dur=D)
