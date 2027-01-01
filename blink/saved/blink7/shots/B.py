import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def me(s,ye='happy',plate='bwlk_rcu',blur=1,**k): s.plate(plate,blur=blur); return youch(s,ye,**k)
def padscr(tk,t0=-9,msg=None):
    """the golden eye with its padlock; the lock jolts and snaps open at tk"""
    def f(c,t):
        if msg is not None and t>=msg: msgscr(msg)(c,t); return
        night(c,a='5a2fb0'); op=smooth((t-tk)/.12); shine(c,440,265,420,.35+.5*max(0,1-abs(t-tk)/.5),(255,205,90)); [c.drawPath(poly([(440,265),(440+900*math.cos(a+t*.4-.08),265+900*math.sin(a+t*.4-.08)),(440+900*math.cos(a+t*.4+.08),265+900*math.sin(a+t*.4+.08))]),fill('ffe08a',.20*op)) for a in np.linspace(0,math.tau,15)[:-1]]; eyei(c,440,170,170,.75+.25*op,'ffe9a8','d08a1a',.11); jo=7*math.sin(t*34)*clamp((t-tk+.7)/.5)*(t<tk); u=max(0,t-tk); c.save(); c.translate(440+150*u,318-120*u+1500*max(0,u-.55)**2); c.rotate(60*max(0,u-.5)); lockic(c,0,0,118,jo+(-9*op),2.0*op); c.restore()
        if 0<t-tk<.7: [PR.sparkle(c,440+math.cos(a)*(120+420*(t-tk)),330+math.sin(a)*(100+300*(t-tk)),46*(1-(t-tk)/.7),1,'fff6c0') for a in np.linspace(0,math.tau,9)[:-1]]
        for i in range(0,530,9): c.drawRect(sk.Rect.MakeXYWH(0,i,880,2.4),fill('000000',.13))
    return f
@shot('B01','b01-0.14')
def _(s):   # confetti explodes over the fountain
    s.plate('bwlk_mid'); D=s.dur; W0=s.T; k=W0('b01:explodes')-.25; bws(s,cntscr(lambda t:3000000,(k,),1.)); fcrowd(s,110,('laugh','grin','laugh','happy'),hop=.16,box=(-7,7,4.3,14.4),cl=1.3); d=s.actor('dad',(-.38,4.7,0),yaw=6,emo='laugh',order=2); m=s.actor('mom',(.45,4.75,0),yaw=-8,emo='laugh',order=1); [(a.do(-1,dur=.01,pose='clasp'),a.do(k,dur=.16,pose='cheer'),a.wob(k,D,'bob',4,3.+.2*i)) for i,a in enumerate((d,m))]; p=s.project(0,8,3.4); confetti(s,k,p[0],p[1]+60,120,3); confetti(s,k+.1,p[0]-520,p[1]+260,80,5); confetti(s,k+.15,p[0]+520,p[1]+260,80,7); s.shake(k,14,.4); [s.sfx(k+.1*i,'pop',-1-2*i) for i in range(3)]; s.sfx(k,'bills_flutter',-4); s.sfx(0,'crowd_cheer',-2); s.cam(0,.5,.45,1.2); s.cam(k,.5,.47,1.03,dur=.3)
@shot('B02','b02-0.12')
def _(s):   # the golden padlock snaps open
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; k=W0('b02:snaps')-.0; bws(s,padscr(k)); crowdback(s,n=7,y=1440,ppm=430,seed=12,phones=1,layer='screen',hop=.5,t0=-2,emo='wow'); confetti(s,-.6,960,200,70,9); s.sfx(k-.6,'metalcreak',-9); s.sfx(k,'metalsnap',4); s.sfx(k,'clang',-7); s.sfx(k+.05,'magic_shimmer',-2); s.shake(k,10,.3); s.cam(0,.5,.47,1.1); s.cam(k-.1,.5,.40,1.75,dur=k-.1,ease='io') if 0 else s.cam(0,.5,.40,1.8,dur=D)
@shot('B03','b03-0.10')
def _(s):   # one message
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; k=W0('b03:message')-.1; bws(s,lambda c,t:(night(c,a='3f2f9a') if t<k else msgscr(k)(c,t))); crowdback(s,n=7,y=1430,ppm=430,seed=12,phones=1,layer='screen',hop=0,t0=-2,pose='rest'); s.sfx(k,'pop',-2); s.sfx(k,'elevator_ding',-4); s.cam(0,.5,.42,1.45); s.cam(0,.5,.40,1.6,dur=D)
@shot('B04','b04-0.10')
def _(s):   # one dollar for every blink since the day you were born
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; bws(s,msgscr(-9 if 0 else -1.2)); [s.sfx(W0('b04:dollar')+.3*i,'coin_ding',-15) for i in range(3)]; s.cam(0,.5,.36,2.0); s.cam(0,.49,.35,2.35,dur=W0('b04:from')-.1); s.cam(W0('b04:from')-.05,.40,.45,2.9,dur=.6); s.cam(W0('b04:from')+.6,.42,.45,3.0,dur=D-W0('b04:from')-.6); s.sfx(W0('b04:from'),'whoosh_soft',-10)
@shot('B05','b05-0.10')
def _(s):   # until the morning your power began
    y=me(s,'wow',blur=2); D=s.dur; W0=s.T; n=nad(s,(.78,-1.5,0),yaw=-6,emo='wow',order=4); n.blinks=[]; [a.do(-1,dur=.01,look=(0,.8),hpitch=-9,mopen=.25) for a in(y,n)]; y.do(W0('b05:power')-.1,dur=.3,emo='shock',mopen=.45,hpitch=-5,look=(0,.5)); n.do(W0('b05:began')-.2,dur=.25,emo='shock',mopen=.6); s.sfx(W0('b05:power')-.1,'crowd_gasp',-5); x=y.bone('head',0)[1:3]; s.cam(0,x[0]-210,x[1]+70,1.05); s.cam(0,x[0]-200,x[1]+50,1.2,dur=D); PL=s.project(0,15,8); s.prop(lambda c,t:shine(c,960,-200,1500,.16+.04*math.sin(t*5),(255,220,140)),'front')
@shot('B06','b06-0.12')
def _(s):   # Nadia grabs your shoulders
    s.plate('bwlk_rev'); D=s.dur; W0=s.T; y=youch(s,'shock'); n=nad(s,(1.4,-1.3,0),yaw=-62,emo='shock',order=6); k=W0('b06:grabs'); n.walk(-.1,k,(.60,-1.12,0)); n.do(k-.05,dur=.12,lean=12); [n.touch(k-.12,h,(lambda sd:lambda t:y.bone('sh'+sd,t,(0,1,8)))(sd),.16,'flat') for h,sd in(('R','L'),('L','R'))]; y.do(k,dur=.12,yaw=26,hroll=8,hyaw=12,look=(.8,.1)); y.wob(k+.1,k+.7,'hroll',7,6); n.wob(k+.1,k+.7,'lean',3,6); s.sfx(k,'thump',-4); s.sfx(k+.1,'sigh_cloth',-3); mob(s,(-6,6,-4.8,-2.8),30,0,('wow','shock','wow'),('hidemouth','rest','clasp'),7,0,'back',lambda x,y:abs(x-.3)<1.1,phones=.1); x=s.project(.32,-1.2,1.35); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1]-10,1.6,dur=D)
@shot('B07','b07-0.12')
def _(s):   # it counted before?!
    s.plate('bwlk_rcu',blur=1); D=s.dur; W0=s.T; y=youch(s,'shock'); n=nad(s,(.56,-1.15,0),yaw=-30,emo='shock',order=6); n.mcap=1.; n.touch(-1,'R',lambda t:y.bone('shL',t,(0,1,8)),.01,'flat'); y.do(-1,dur=.01,yaw=14,look=(.7,.1),hyaw=8); k=W0('b07:counted')-.1; p=W0('b07:press')-.12; n.do(k,dur=.15,lean=6,hpitch=-7,emo='shock',L=(24,26,14,'open',0)); n.do(p,dur=.14,emo='laugh',lean=10,hpitch=-4,L=(20,4,30,'point',0)); y.do(k,dur=.1,hroll=-7); y.do(p,dur=.14,hroll=7,emo='wow'); s.shake(k,7,.25); s.shake(p,10,.3); s.sfx(k,'thump',-8); s.sfx(p,'thump',-4); x=s.project(.30,-1.2,1.42); s.cam(0,x[0],x[1],1.1); s.cam(0,x[0]-50,x[1]-20,1.35,dur=D)
@shot('B08','b08-0.12')
def _(s):   # you tap yes
    s.plate('bwlk_rcu',blur=16,fg=False); D=s.dur; W0=s.T; k=W0('b08:yes')-.02; pr=lambda t:clamp(1-abs(t-k)/.10)
    def scr(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc('4a35a8').toColor(),hexc('140d3c').toColor()]))); shine(c,0,-190,240,.5,(255,205,90)); eyei(c,0,-200,118,1.,'ffe9a8','d08a1a',.11); txt(c,'$1 x',-62,-14,76,'ffe08a',.5); eyei(c,92,-42,52,.25+.75*abs(math.cos(t*3)),'ffffff','3a7fe0',.14); okbtn(c,-86,180,72,0,True); okbtn(c,86,180,80*(1+.06*math.sin(t*9)*(t<k)),pr(t))
        if t>k: c.drawCircle(86,180,80+600*(t-k),stroke('8affc0',20*max(0,1-(t-k)/.4),max(0,1-(t-k)/.4)))
    phoneh(s,scr,x=960,y=560,k=1.1,ang=-3,grip_y=250,thumb=None,follow=lambda t:(0,4*pr(t),0),zoom=((0,0,1.,0,0),(0,0,1.10,0,-30)))
    def fin(c,t): u=smooth((t-k+.28)/.26)*(1-smooth((t-k-.12)/.25)*.6); x,y=lerp(1750,1085,u),lerp(1300,800,u); g=limb([(x+330,y+520),(x+150,y+260),(x+42,y+92),(x,y+8)],[210,150,84,62]); c.drawPath(g,stroke(INK,18)); c.drawPath(g,fill('ffffff'))
    s.prop(fin,'screen'); s.sfx(k,'pop',2); s.sfx(k,'coin_ding',0); s.sfx(k+.05,'magic_shimmer',-5); s.cam(0,.5,.5,1.2)
