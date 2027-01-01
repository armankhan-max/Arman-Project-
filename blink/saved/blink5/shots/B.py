import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
O=30.
def pair(s,de='curious',re='curious',**k):
    """head doctor and researcher behind their desk"""
    d=s.actor('doc',(O-.42,1.90,0),yaw=10,emo=de,order=1,gl=1,speaker='DOC',layer=0,**k); r=s.actor('res',(O+.50,1.92,0),yaw=-10,emo=re,order=0,**k); [a.do(-1,dur=.01,R=(2,-26,26,'flat',0),L=(2,-26,26,'flat',0),lean=6) for a in(d,r)]; return d,r
_CL=[None]
def clipimg():
    """one picture of the night clip, for screens"""
    if _CL[0] is None:
        sf=sk.Surface(960,540); c=sf.getCanvas(); im=load(next(p for p in (f'{W5}/plates/morn_side.png',f'{W5}/build/b/morn_side.png') if os.path.exists(p))); c.drawImageRect(im,sk.Rect.MakeXYWH(-120,-60,1200,1200*im.height()/im.width()),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); f=face_('tum','closed',360); c.save(); c.translate(330,300); c.rotate(-78); c.drawImageRect(f,sk.Rect.MakeXYWH(-130,-126,260,252)); c.restore(); _CL[0]=sf.makeImageSnapshot()
    return _CL[0]
W5=os.path.expanduser('~/glassgirl/films/blink5')
def clipscr(c,t,W_=640,H_=400,n=None):
    """the viral clip on a tablet, W_ x H_ at 0,0"""
    im=clipimg(); z=1.15+.05*math.sin(t*.8); c.save(); c.clipRect(sk.Rect.MakeWH(W_,H_)); c.drawImageRect(im,sk.Rect.MakeXYWH(W_/2-W_*z*.42,H_/2-H_*z*.52,W_*z,W_*z*.5625),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); r=sk.Rect.MakeWH(W_,H_); c.drawRect(r,sk.Paint(Color4f=sk.Color4f(.20,.95,.50,1),BlendMode=sk.BlendMode.kColor)); c.drawRect(r,sk.Paint(Color4f=sk.Color4f(.55,.85,.62,1),BlendMode=sk.BlendMode.kMultiply))
    for i in range(6):
        u=(t*1.6+i/6)%1; x,y=W_*.34+(i%3-1)*26*u,H_*.34-H_*.32*u; c.save(); c.translate(x,y); c.scale(max(.15,abs(math.cos(u*9+i))),1); c.drawCircle(0,0,H_*.05,fill('ffc93f',1-u*u)); c.restore()
    if int(t*2)%2==0: c.drawCircle(W_*.06,H_*.10,H_*.035,fill('ff3048'))
    txt(c,'3:14',W_*.95,H_*.15,H_*.11,'d8ffe6',1.); c.restore()
def tablet(c,t,W_=640,H_=400,glowk=1.):
    R(c,-W_/2-26,-H_/2-26,W_+52,H_+52,30,'2b2f63',9); c.save(); c.translate(-W_/2,-H_/2); clipscr(c,t,W_,H_); c.restore(); c.drawRect(sk.Rect.MakeXYWH(-W_/2,-H_/2,W_,H_),stroke(INK,5)); c.drawPath(poly([(W_*.10,-H_/2),(W_*.26,-H_/2),(-W_*.02,H_/2),(-W_*.18,H_/2)]),fill('ffffff',.08))
@shot('B01','b01-0.08')
def _(s):   # the clip goes viral
    y=sleepy(s,'morn_side',rot=-82,yaw=34); D=s.dur; W0=s.T; nvis(s,'3:14'); remlid(s,y,0,D+.1,6); hd=lambda t:y.bone('head',t,(0,26,14))[1:3]; coinpop(s,hd,[.05+.16*i for i in range(int(D/.16)+1)],r=30,up=230); phframe(s,icons=1); k=W0('b01:viral')-.1
    def v(c,t): hearts(c,t,18,1560,930,3); n=int(lerp(180000,9400000,smooth((t-.05)/(D-.25))**2)); c.drawRoundRect(sk.Rect.MakeXYWH(200,800,560,104),52,52,fill('1a1140',.66)); eyei(c,268,852,36,1.,'ffffff','2a1f6a',.12,0); txt(c,f'{n:,}',326,876,66,'ffffff',0.)
    s.prop(v,'screen'); [s.sfx(.1+.11*i,'pop',-15) for i in range(int(D/.11))]; s.sfx(k,'whoosh_soft',-8); x=s.project(-1.5,2.5,.95); s.cam(0,x[0]+60,x[1]-40,1.4); s.cam(0,x[0]+40,x[1]-50,1.6,dur=D)
@shot('B02','b01:lands-0.24')
def _(s):   # it lands on their desk
    s.plate('slab_off'); D=s.dur; W0=s.T; k=W0('b01:lands')+.02; d,r=pair(s); [a.do(-1,dur=.01,look=(0,-.3),hpitch=4) for a in(d,r)]; [a.do(k+.02+.05*i,dur=.12,emo='shock',lean=-7,mopen=0,hands_=0) if 0 else a.do(k+.02+.05*i,dur=.12,emo='shock',lean=-7,mopen=0) for i,a in enumerate((d,r))]; [a.do(k+.5+.1*i,dur=.3,lean=14,hpitch=12,emo='curious',look=((.3,-.6) if a is d else (-.3,-.6))) for i,a in enumerate((d,r))]
    X=lambda t:O+.02-1.6*(1-min(1,max(0,(t-k+.24)/.24))); Z=lambda t:.772+.55*(1-min(1,max(0,(t-k+.24)/.24))**2)+.03*abs(math.sin((t-k)*18))*math.exp(-9*max(0,t-k))*(t>k)
    decalz(s,X,1.0,Z,lambda c,t:(c.save(),c.scale(.075,.075),c.drawRoundRect(sk.Rect.MakeXYWH(-340,-210,690,440),30,30,fill('1a1040',.4,blur=14)),tablet(c,t),c.restore()),lambda t:-4+40*(1-min(1,max(0,(t-k+.24)/.24))),'front'); P=s.project(O,1.0,.78); s.prop(lambda c,t:(dust(c,P[0],P[1]+20,t-k,170,12),shine(c,P[0],P[1]-60,520,.34*(t>k)*(.9+.1*math.sin(t*8)),(120,255,170))),'front'); s.sfx(k-.2,'whoosh_fast',-5); s.sfx(k,'thump',0); s.sfx(k,'thud_glass',-3); s.shake(k,10,.3); x=s.project(O,1.5,1.05); s.cam(0,x[0],x[1],1.05); s.cam(0,x[0],x[1]+10,1.35,dur=D)
@shot('B03','b01:two-0.10')
def _(s):   # two sleep researchers, lit green by it
    s.plate('slab_off',blur=3); D=s.dur; W0=s.T; d,r=pair(s,'curious','curious'); d.do(-1,dur=.01,at=(O-.24,1.9,0),yaw=12,lean=12,hpitch=8,look=(.2,-.5)); r.do(-1,dur=.01,at=(O+.26,1.95,0),yaw=-12,lean=12,hpitch=8,look=(-.2,-.5)); d.do(.35,dur=.25,pose='chin',emo='wow'); k=W0('b01:researchers')-.05; [a.do(k+.12*i,dur=.25,hyaw=(16 if a is d else -16),look=((.7,.1) if a is d else (-.7,.1)),hpitch=0,emo='shock',mopen=.08) for i,a in enumerate((d,r))]; s.sfx(k+.05,'pop',-7); x=s.project(O,1.9,1.45); P=s.project(O,1.3,1.0); s.prop(lambda c,t:shine(c,P[0],P[1]+60,640,.26*(.85+.15*math.sin(t*9)),(120,255,170)),'front'); s.cam(0,x[0],x[1]+60,1.35); s.cam(0,x[0],x[1]+20,1.7,dur=D)
@shot('B04','b01.end+0.24')
def _(s):   # three days: pages fly off the calendar
    s.plate('slab_off',blur=9); D=s.dur; W0=s.T; K=[.16,W0('b02:three')+.10,W0('b02:days')+.16,W0('b02:later')+.02]
    def page(c,n,r=0,sun=True): c.save(); c.rotate(r); R(c,-230,-170,460,430,18,'fffdf6',11); txt(c,str(n),0,150,300,'2a1f6a'); suni(c,-150,-96,26,0); c.restore()
    def f(c,t):
        c.save(); c.translate(960,520); c.scale(1.05+.05*t,1.05+.05*t); R(c,-250,-250,500,520,26,'2f8f95',12); n=sum(t>k+.02 for k in K[1:]); page(c,min(3,n)) if n else page(c,0) if 0 else (R(c,-230,-170,460,430,18,'fffdf6',11),mooni(c,-12,40,90))
        R(c,-250,-262,500,86,24,'ff6b5a',11); [R(c,x,-296,22,70,10,'dfe5f2',7) for x in(-150,128)]
        for i,k in enumerate(K[1:]):
            u=(t-k)/.55
            if 0<u<1: c.save(); c.translate(-520*u*u+80*u,-60*u+620*u*u); c.scale(1,1-.5*u); [page(c,i,-50*u) if i else (c.rotate(-50*u),R(c,-230,-170,460,430,18,'fffdf6',11),mooni(c,-12,40,90))]; c.restore()
        c.restore()
    s.prop(f,'screen'); [s.sfx(k,'paper_unfold',-4) for k in K[1:]]; s.cam(0,.5,.5,1.2)
@shot('B05','b02:they-0.16')
def _(s):   # welcome to the lab
    s.plate('slab_wide'); D=s.dur; W0=s.T; eeg(s,.1); d=s.actor('doc',(-.32,1.95,0),yaw=40,emo='happy',order=1,gl=1,speaker='DOC'); r=s.actor('res',(-1.42,1.72,0),yaw=36,emo='happy',order=2); y=you3(s,(2.35,1.15,0),1,yaw=-80,emo='wow',order=4); y.walk(-.1,D*.75,(.95,1.45,0)); y.do(D*.72,dur=.25,yaw=-46,look=(-.3,.1)); k=W0('b02:invite')-.1; d.do(k,dur=.3,R=(40,6,16,'open',0),L=(4,-14,22,'relax',0),hroll=5); r.do(k+.1,dur=.3,pose='wave'); s.sfx(0,'doors_swing',-7); s.sfx(.1,'footsteps_walk',-5); x=s.project(-.2,2.2,1.05); s.cam(0,.5,.5,1.); s.cam(0,x[0]+40,x[1],1.18,dur=D)
MS=((.01,2.958,1.51),(.67,2.958,1.51),(.67,2.958,1.09),(.01,2.958,1.09))
def eeg(s,act=1.): quad(s,MS,660,420,lambda c,t:eegs(c,t+s.t0,660,420,act),'back')
def napper(s,plate='slab_side',rot=-82,yaw=30,**k):
    """she lies in the lab bed in her red jacket"""
    s.plate(plate); eeg(s) if plate!='slab_doc' else None; y=abed(s,C=(-1.16,2.62,.62),rot=rot,yaw=yaw,cast='tumz',emo='happy',look=(0,.2)); d=dict(R=(6,-36,12,'relax',0),L=(4,-26,18,'relax',0),hroll=-3); d.update(k); y.do(-1,dur=.01,**d); y.blinks=[]; y.wob(0,s.dur+1,'bob',.6,.3); return y
@shot('B06','b03-0.12')
def _(s):   # one pad... and the other
    y=napper(s,'slab_cu',rot=-80,yaw=24,mopen=0); D=s.dur; W0=s.T; a=W0('b03:tiny')+.1; b=W0('b03:near')+.05; y.do(-1,dur=.01,look=(0,.7),emo='curious'); sensors(s,y,True,(a,b),(330,-620)); y.do(a,dur=.06,lid=.5); y.do(a+.1,dur=.12,lid=.1); y.do(b,dur=.06,lid=.5,hroll=-5); y.do(b+.1,dur=.12,lid=.1,emo='happy')
    def hand(c,t):
        for k,g,sg in((a,-1,-1),(b,1,1)):
            p=y.bone('head',t,(g*9.5,13.5,23))[1:3]; u=smooth((t-k+.34)/.30)*(1-smooth((t-k-.08)/.26))
            if u>.01: bighand(c,CL,lerp(p[0]+150,p[0]+22,u),lerp(p[1]-760,p[1]-126,u),14.5,104,'pinch',side='R',sleeve='ffffff')
    s.prop(hand,'top'); [s.sfx(k,'pop',-3) for k in(a,b)]; h=y.bone('head',0,(0,4,20))[1:]; s.cam(0,h[0]+30,h[1]-30,1.15); s.cam(0,h[0],h[1],1.45,dur=D)
@shot('B07','b04-0.12')
def _(s):   # the lamp swings in and starts to pulse
    y=napper(s,'slab_wide',rot=-84,yaw=28); D=s.dur; W0=s.T; k=W0('b04:shine')+.05; y.do(-1,dur=.01,emo='happy',look=(0,.3)); sensors(s,y,True,(-9,-9),(170,-90)); lamplight(s,1.3,k,.9); r=s.actor('res',(-2.16,1.80,0),yaw=48,emo='determined',order=3); d=s.actor('doc',(.88,2.05,0),yaw=-50,emo='curious',order=2,gl=1,speaker='DOC'); d.do(-1,dur=.01,pose='chin'); r.do(-1,dur=.01,R=(2,10,30,'point',0),L=(2,-26,22,'relax',0),hpitch=-4,look=(.4,.5)); r.do(k-.1,dur=.12,R=(2,7,34,'point',0)); s.sfx(k,'clink',-4); s.sfx(k+.1,'magic_shimmer',-14); dark(s,lambda t:.34*smooth((t-k)/.3)*(1-.35*pulse(t-k,1.3)),layer='back'); x=s.project(-.9,2.5,1.15); s.cam(0,.5,.5,1.); s.cam(0,x[0]+50,x[1],1.2,dur=D)
@shot('B08','b04:pulsing-0.10')
def _(s):   # warm light over the face
    y=napper(s,'slab_side',rot=-82,yaw=32,mopen=0); D=s.dur; lamplight(s,1.3,-.5,1.1); sensors(s,y,True,(-9,-9),(300,-330)); y.do(.1,dur=.9,emo='sleepclosed',smile=.5); dark(s,lambda t:.34*(1-.4*pulse(t+.5,1.3)),layer='back'); [s.sfx(x,'breath',-4) for x in(.1,)]; x=s.project(-1.45,2.5,1.02); s.cam(0,x[0]+40,x[1]-60,1.25); s.cam(0,x[0],x[1]-30,1.5,dur=D)
@shot('B09','b04:trigger-0.10')
def _(s):   # rapid micro-blinks
    y=napper(s,'slab_cu',rot=-80,yaw=24,mopen=.03); D=s.dur; remlid(s,y,0,D+.1,8); lamplight(s,2.6,-.5,.55); sensors(s,y,True,(-9,-9),(330,-620)); hd=lambda t:y.bone('head',t,(-4,24,14))[1:3]; ts=[.04+.125*i for i in range(int(D/.125)+1)]; coinpop(s,hd,ts,r=36,up=300); [s.sfx(t,'coin_ding',-10+(i%3)) for i,t in enumerate(ts[::2])]; h=y.bone('head',0,(0,4,20))[1:]; s.cam(0,h[0]-10,h[1]-60,1.15); s.cam(0,h[0]-10,h[1]-40,1.45,dur=D)
@shot('B10','b05-0.16')
def _(s):   # ten minutes: both stare at the monitor
    y=napper(s,'slab_wide',rot=-84,yaw=28); D=s.dur; W0=s.T; remlid(s,y,0,D+.1,8); sensors(s,y,True,(-9,-9),(170,-90)); lamplight(s,2.2,-.5,.6); d=s.actor('doc',(1.02,2.10,0),yaw=-54,emo='curious',order=2,gl=1,speaker='DOC'); r=s.actor('res',(-.42,1.72,0),yaw=128,emo='wow',order=3); d.do(-1,dur=.01,pose='chin',lean=8); r.do(-1,dur=.01,hyaw=-20); r.do(.3,dur=.25,R=(10,8,34,'point',0)); k=W0('b05:ten')-.05; hd=lambda t:y.bone('head',t,(0,26,14))[1:3]; coinpop(s,hd,[.05+.14*i for i in range(int(D/.14)+1)],r=20,up=170)
    s.prop(lambda c,t:(lambda z:(c.save(),c.translate(1130,175),c.scale(z,z),ring10(c,0,0,104,10*smooth((t-k+.2)/(D-k-.1))),c.restore()))(max(.01,pop(t,.1,.25,1.8))),'screen'); s.sfx(.1,'clock_ticks',-1); x=s.project(-.3,2.5,1.1); s.cam(0,x[0],x[1],1.15); s.cam(0,x[0],x[1],1.35,dur=D)
def ring10(c,x,y,r,v,mx=15): c.drawCircle(x,y,r,fill('1a1140',.72)); c.drawCircle(x,y,r,stroke('ffffff',r*.14,.35)); c.drawArc(sk.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*clamp(v/mx),False,stroke('ffc93f',r*.16)); txt(c,str(int(v+.02)),x,y+r*.30,r*.86)
@shot('B11','b05:phone-0.20')
def _(s):   # the phone on the blanket turns red hot
    s.plate('slab_side',blur=1); eeg(s); D=s.dur; W0=s.T; k=W0('b05:overheating')-.1; f=scr_count(lambda t:1880+t*26); y=abed(s,C=(-1.16,2.62,.62),rot=-82,yaw=30,cast='tumz',emo='closed'); y.do(-1,dur=.01,R=(6,-36,12,'relax',0),L=(4,-26,18,'relax',0),mopen=.04); y.blinks=[]; remlid(s,y,0,D+.1,8); sensors(s,y,True,(-9,-9),(300,-330)); hot=lambda t:smooth((t-k+.2)/.7); P=lambda t:(-.72+.006*math.sin(t*80),2.30,.745+.012*abs(math.sin(t*44)),84+3*math.sin(t*71),0,0)
    def scr(c,t): f(c,t); c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Color4f=sk.Color4f(1,.16,.06,.55*hot(t)*(.75+.25*math.sin(t*16)))))
    flat(s,P,scr,L=.30,W_=.155,th=.016,layer='front'); C=s.project(-.72,2.30,.76); s.prop(lambda c,t:(shine(c,C[0],C[1],330,.75*hot(t)*(.8+.2*math.sin(t*14)),(255,90,40)),[c.drawCircle(C[0]+60*math.sin(i*2.1+t*1.5)*(.3+((t*.8+i/9)%1)),C[1]-30-320*((t*.8+i/9)%1),26+52*((t*.8+i/9)%1),fill('fff4ee',.50*hot(t)*(1-((t*.8+i/9)%1)),blur=10)) for i in range(9)]),'front'); buzzl(s,lambda t:C,0,D,210,'front'); s.sfx(0,'phone_buzz',-2); s.sfx(k,'steamhiss',-5); s.cam(0,C[0]-160,C[1]-120,1.35); s.cam(0,C[0]-40,C[1]-60,1.85,dur=D)
@shot('B12','b05:nonstop-0.14')
def _(s):   # notification upon notification
    s.plate('slab_side',blur=16); D=s.dur; f=scr_count(lambda t:1934+t*31)
    def scr(c,t):
        f(c,t); N=int(t*9)+4
        for i in range(max(0,N-7),N): notif(c,-300+((i*97)%7)*92-16*((t*9)%1),(t*9-i+3)/1.2,1,.97)
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Color4f=sk.Color4f(1,.16,.06,.24+.10*math.sin(t*18))))
    def q(c,t):
        c.save(); c.translate(960+9*math.sin(t*83),590+7*math.sin(t*71)); c.rotate(3*math.sin(t*61)); c.scale(1.18+.10*t,1.18+.10*t); shine(c,0,0,620,.50+.1*math.sin(t*15),(255,90,40)); phoneface(c,scr,t); c.restore(); [c.drawCircle(960+lerp(-330,330,(i*.37)%1)+30*math.sin(t*2+i),300-360*((t*.7+i/12)%1),60+80*((t*.7+i/12)%1),fill('fff4ee',.42*(1-((t*.7+i/12)%1)),blur=18)) for i in range(12)]
    s.prop(q,'screen'); [s.sfx(.04+.11*i,'pop',-11+(i%3)) for i in range(int(D/.11))]; s.sfx(0,'phone_buzz',-1); s.sfx(.1,'steamhiss',-7); s.cam(0,.5,.5,1.3)
def docu(s,emo='shock',blur=1,**k): s.plate('slab_doc',blur=blur); d=s.actor('doc',(.98,2.3,0),yaw=-10,emo=emo,order=1,gl=1,speaker='DOC',**k); return d
@shot('B13','b06-0.14')
def _(s):   # the head doctor cannot look away
    d=docu(s,'shock'); D=s.dur; d.do(-1,dur=.01,mopen=.1,lean=6,look=(-.5,.1),eye=1.15); G=lambda t:d.bone('head',t,(-4,2,26))[1:3]; d.do(.35,dur=.3,lean=12); s.prop(lambda c,t:shine(c,G(t)[0]-60,G(t)[1]+70,420,.18+.05*math.sin(t*12),(150,255,200)),'front'); hcam(s,d,1.1,1.3,dy=(70,50)); s.sfx(.2,'heart_monitor',-12)
@shot('B14','b06:takes-0.12')
def _(s):   # the glasses come off, slowly
    d=docu(s,'shock'); D=s.dur; W0=s.T; k=W0('b06:off')+.05; d.do(-1,dur=.01,look=(-.4,.1),mopen=.05); d.touch(.02,'R',lambda t:d.bone('head',t,(-16,2,20)),.30,'pinch'); d.do(k,dur=.06,gl=0); d.touch(k,'R',lambda t:d.bone('head',t,(-37,-9+1.2*math.sin(t*7),16)),.45,'pinch'); d.do(k,dur=.5,hpitch=3); d.hold(k,'R',glassesp(1.25)); d.do(k+.5,dur=.25,emo='wow',mopen=.16,browh=9,eye=1.25,look=(0,0)); d.blink(k+.95,'RL',.06,.04,.07); s.sfx(k,'slide',-9); s.sfx(k+.55,'pop',-9); hcam(s,d,1.0,1.12,dy=(140,150))
@shot('B15','b07-0.16')
def _(s):   # we just witnessed...
    d=docu(s,'wow'); D=s.dur; W0=s.T; d.do(-1,dur=.01,gl=0,look=(0,0),L=(4,-20,24,'relax',0)); d.touch(-1,'R',lambda t:d.bone('head',t,(-37,-9+1.6*math.sin(t*7),16)),.01,'pinch'); d.hold(-1,'R',glassesp(1.25)); d.do(W0('b07:witnessed')-.1,dur=.3,lean=9,hroll=5,L=(16,-2,30,'open',0),emo='shock'); hcam(s,d,1.1,1.3,dy=(140,110))
@shot('B16','b07:most-0.10')
def _(s):   # the most profitable fifteen-minute nap
    y=napper(s,'slab_wide',rot=-84,yaw=28); D=s.dur; W0=s.T; remlid(s,y,0,D+.1,8); sensors(s,y,True,(-9,-9),(170,-90)); lamplight(s,2.2,-.5,.6); hd=lambda t:y.bone('head',t,(0,26,14))[1:3]; coinpop(s,hd,[.03+.09*i for i in range(int(D/.09)+1)],r=24,up=240)
    for i,(X,Y,w,h) in enumerate(((-.72,1.86,.62,.34),(-1.52,1.78,.50,.24),(-.05,1.82,.42,.20))): at3(s,X,Y,0,lambda c,t,w=w,h=h,i=i:(c.save(),c.scale(.36,.36),coinpile(c,w*100*1.3/.36,h*100/.36*max(.02,smooth((t+.5-.15*i)/1.2)),t,i+2,60,19),c.restore()),'front')
    d=s.actor('doc',(1.05,2.05,0),yaw=-46,emo='wow',order=2,gl=0,speaker='DOC'); d.do(-1,dur=.01,R=(-10,-10,30,'pinch',0),L=(10,2,38,'open',0),lean=7); d.hold(-1,'R',glassesp(1.25)); r=s.actor('res',(-2.2,1.85,0),yaw=46,emo='shock',order=3); r.do(-1,dur=.01,pose='hidemouth'); k=W0('b07:fifteen')-.1
    s.prop(lambda c,t:(lambda z:(c.save(),c.translate(960,190),c.scale(z,z),ring10(c,0,0,118,15),otxt(c,f'${int(lerp(2100,2694,smooth((t-k)/.9))):,}',0,242,112,'7ff0a8'),c.restore()))(pop(t,k,.28,1.8)) if t>k else None,'screen'); s.sfx(k,'bell',-13); [s.sfx(.05+.12*i,'coin_ding',-13) for i in range(int(D/.12))]; x=s.project(-.5,2.4,.95); s.cam(0,x[0]+90,x[1],1.12); s.cam(0,x[0]+60,x[1],1.32,dur=D)
@shot('B17','b07:in-0.08')
def _(s):   # in medical history
    d=docu(s,'wow',2); D=s.dur; W0=s.T; d.do(-1,dur=.01,at=(.70,2.3,0),gl=0,look=(.3,0),R=(-10,-10,30,'pinch',0),L=(4,-20,24,'relax',0)); d.hold(-1,'R',glassesp(1.25)); r=s.actor('res',(1.42,2.42,0),yaw=-18,emo='shock',order=0); r.do(-1,dur=.01,pose='clasp',look=(-.5,0)); d.do(W0('b07:history')-.1,dur=.3,hroll=-5,emo='proud'); r.nod(.3,2,8); x=s.project(1.05,2.35,1.5); s.cam(0,x[0],x[1]+60,1.15); s.cam(0,x[0],x[1]+50,1.3,dur=D); s.sfx(W0('b07:history')+.1,'magic_shimmer',-12)
@shot('B18','b07.end+0.02')
def _(s):   # she wakes up. oh?
    y=napper(s,'slab_cu',rot=-80,yaw=24,mopen=0); D=s.dur; sensors(s,y,True,(-9,-9),(330,-620)); y.do(-1,dur=.01,emo='sleepclosed'); y.do(.08,dur=.12,emo='grin',look=(.3,.5)); h=y.bone('head',0,(0,4,20))[1:]; s.cam(0,h[0],h[1]-20,1.4); s.cam(0,h[0],h[1]-20,1.5,dur=D); s.sfx(.1,'pop',-8)
