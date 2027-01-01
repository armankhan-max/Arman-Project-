import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
YS=(.36,-2.28,.17); DS=(-.46,-2.28,.17)
def mugat(s,a,h='R',dz=(0,0,0)):
    a.hold(-1,h,hotcup(.9)); z=lambda t:s.ppm(*a.pos.at(t))*a.look.h/100; steam3(s,lambda t:(*a.bone('wr'+h,t)[1:3],z(t)),k=.8)
def pair(s,plate,ye='happy',de='happy',yaw=28,back=False,cups=True,**k):
    """you and dad next to each other on the porch steps, a cup each"""
    s.plate(plate,**k); b=180 if back else 0; d=s.actor('dadm',DS,yaw=(b-yaw if back else yaw),emo=de,sit=.45,order=2,fwd=36,speaker='DAD'); y=s.actor('tumh',YS,yaw=(b+yaw if back else -yaw),emo=ye,sit=.45,order=3,fwd=36,speaker='TUM'); y.blinks=[]
    d.do(-1,dur=.01,R=(2,-26,26,'grip',0),L=(-4,-32,24,'relax',0)); y.do(-1,dur=.01,L=(2,-26,26,'grip',0),R=(-4,-32,24,'relax',0))
    if cups: mugat(s,d,'R'); mugat(s,y,'L')
    return y,d
def sunglow(s,a=.3,x=.85,y=.05): s.prop(lambda c,t:shine(c,PW*x,PH*y,PW*.75,a(t) if callable(a) else a,(255,222,150)),'front')
@shot('G01','g01-0.18')
def _(s):   # you sit together on the porch steps
    y,d=pair(s,'porc_step','happy','happy'); D=s.dur; W0=s.T; k=W0('g01:twenty')-.1; d.do(.5,dur=.3,yaw=46); y.do(.5,dur=.3,yaw=-46); [a.do(.9,dur=.25,emo='determined',eye=1.25,lean=6) for a in(y,d)]; d.blinks=[]; sunglow(s,lambda t:.18+.22*t/D); s.sfx(0,'birds_day',-5)
    def ck(c,t):
        v=back(clamp((t-k)/.25),1.6); u=smooth((t-k-.2)/1.2); c.save(); c.translate(1560,270); c.scale(v*1.2,v*1.2); c.drawCircle(0,0,100,stroke(INK,16)); c.drawCircle(0,0,100,fill('fffaf0')); p=sk.Path(); p.moveTo(0,0); p.arcTo(sk.Rect.MakeLTRB(-84,-84,84,84),-90,120*u+.1,False); p.close(); c.drawPath(p,fill('ffc93f',.85)); [c.drawLine(math.sin(q)*76,-math.cos(q)*76,math.sin(q)*90,-math.cos(q)*90,stroke('8a90c0',8)) for q in np.arange(0,6.28,math.tau/12)]; m=math.tau*u/3; c.drawLine(0,0,math.sin(math.tau*8.1/12)*46,-math.cos(math.tau*8.1/12)*46,stroke(INK,14)); c.drawLine(0,0,math.sin(m)*74,-math.cos(m)*74,stroke(INK,9)); c.drawCircle(0,0,10,fill('ff6b5a')); c.restore()
    s.prop(ck,'screen',k); s.sfx(k,'pop',-8); s.sfx(k+.2,'clock_ticks',-8); x=s.project(-.05,-2.3,1.0); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1],1.4,dur=D)
@shot('G02','g02-0.14')
def _(s):   # not checking a single balance: eye to eye
    y,d=pair(s,'porc_stepc','determined','determined',yaw=52,cups=False); D=s.dur; W0=s.T; d.blinks=[]; [a.do(-1,dur=.01,eye=1.3,lean=10,mopen=0) for a in(y,d)]; y.wob(.6,D,'hroll',1.2,7); d.wob(.9,D,'hroll',1.0,6); d.do(1.2,dur=.3,browh=8); sunglow(s,.3); x=s.project(-.05,-2.28,1.12); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1]-10,1.5,dur=D)
@shot('G03','g02:not#2-0.12')
def _(s):   # not counting a single dollar: one blink, and no coin jumps out. nobody cares
    s.plate('porc_stepc',blur=5); D=s.dur; W0=s.T; k=W0('g02:single#2')-.1; y=s.actor('tumh',YS,yaw=-20,emo='determined',sit=.45,order=3); y.blinks=[]; y.do(-1,dur=.01,eye=1.3,look=(-.4,0)); y.blink(k,'RL',.10,.08,.14); y.do(k+.25,dur=.35,emo='happy',eye=1.1,smile=1,look=(-.2,0)); sunglow(s,.34); hcam(s,y,1.35,1.55,dy=(35,20))
@shot('G04','g03-0.14')
def _(s):   # just watching the morning sun come up
    s.plate('porc_sunv'); D=s.dur; skysun(s,d=D); d=s.actor('dadm',DS,yaw=180,emo='happy',sit=.45,order=2,fwd=36); y=s.actor('tumh',YS,yaw=180,emo='happy',sit=.45,order=3,fwd=36); y.do(.8,dur=.7,hroll=-7); d.do(1.,dur=.6,hroll=6); s.sfx(0,'birds_day',-4); s.sfx(.2,'magic_shimmer',-14); s.cam(0,.42,.5,1.25); s.cam(0,.48,.5,1.02,dur=D)
@shot('G05','g04-0.14')
def _(s):   # laughing when your eyes water
    y,d=pair(s,'porc_stepc','happy','happy',yaw=40,cups=False); D=s.dur; W0=s.T; k=W0('g04:eyes')-.15; [a.do(-1,dur=.01,emo='determined',eye=1.3,gloss=.9,tear=0) for a in(y,d)]; [a.do(.25+.15*i,dur=.18,emo='laugh',eye=1,tear=.34) for i,a in enumerate((y,d))]; y.laugh(.25,D,1.3); d.laugh(.4,D,1.3); y.do(.6,dur=.3,hroll=-9,lean=12); d.do(.8,dur=.3,hroll=8,hpitch=-8); s.sfx(.25,'crowd_laugh',-17); s.sfx(.9,'crowd_laugh',-17); sunglow(s,.36); x=s.project(-.05,-2.28,1.12); s.cam(0,x[0],x[1],1.45); s.cam(0,x[0],x[1],1.25,dur=D)
@shot('G06','g05-0.14')
def _(s):   # and finally seeing everything
    s.plate('porc_stepc',blur=6); D=s.dur; W0=s.T; y=s.actor('tumh',YS,yaw=-6,emo='happy',sit=.45,order=3); y.blinks=[]; y.do(-1,dur=.01,eye=1.1,gloss=1,look=(-.5,0),smile=.9); y.do(.3,dur=.6,look=(.1,.1),hroll=4); sunglow(s,.38); s.sfx(0,'birds_day',-7); hcam(s,y,1.7,2.1,dy=(20,5))
@shot('G07','g05:everything-0.12')
def _(s):   # everything you almost blinked right past: dad, mom in the door, nadia coming up the path; one last slow blink
    s.plate('porc_wide'); D=s.dur; W0=s.T; E=W0('g05:past.')+.75 if 0 else D-1.35
    m=s.actor('mom',(-1.02,-1.5,.61),yaw=0,emo='happy',order=0); m.do(-1,dur=.01,pose='clasp'); d=s.actor('dadm',DS,yaw=30,emo='laugh',sit=.45,order=2,fwd=36); y=s.actor('tumh',YS,yaw=-16,emo='laugh',sit=.45,order=3,fwd=36); y.blinks=[]; n=nad(s,(2.9,-4.6,0),yaw=-60,emo='laugh',order=5); n.walk(-.2,D-.9,(1.35,-3.5,0)); n.do(.3,dur=.25,R=(26,20,8,'open',0)); n.wob(.5,D,'hroll',3,2.2); y.do(.7,dur=.25,L=(26,18,8,'open',0),yaw=14); m.do(.5,dur=.3,R=(24,18,10,'open',0)); d.laugh(0,D,.8); sunglow(s,lambda t:.30+.15*t/D,.92,.02); s.sfx(0,'birds_day',-4); s.sfx(.2,'footsteps_walk',-12)
    def lids(c,t):
        u=smooth((t-E)/1.05); 
        if u<=0: return
        b=sk.Paint(AntiAlias=True,Color4f=sk.Color4f(.05,.03,.12,1)); h=560*u
        for sg in(-1,1): e=540+sg*540; p=sk.Path(); p.moveTo(-50,e+sg*80); p.lineTo(1970,e+sg*80); p.lineTo(1970,e-sg*(h*1.0-60)); p.quadTo(960,e-sg*(h*(1.0 if sg>0 else 1.0)-60)+sg*(-260*(1-u)*-1 if 1 else 0),-50,e-sg*(h-60)); p.close(); c.drawPath(p,b)
        if u>.98: c.drawRect(sk.Rect.MakeWH(1920,1080),b)
    s.prop(lids,'screen'); x=s.project(.1,-2.3,1.25); s.cam(0,x[0],x[1],1.75); s.cam(0,x[0]+60,x[1]-30,1.25,dur=D-.6)
