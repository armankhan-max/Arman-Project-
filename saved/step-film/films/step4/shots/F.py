import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from E import mplate,sitbed,sock,face
def night(s,t0=0.,env=1,cash=1,blur=0):
    """the nightstand, close: lamp, a mug, an envelope, a stack of bills"""
    s.plate('morn_night',blur=blur); s.light(tint=(1.02,.99,.97))
@shot('F01','f01-0.10')
def _(s):   # you turn to the nightstand
    mplate(s,'wideb'); D=s.dur; W0=s.T; k=W0('f01:nightstand')-.35; y=sitbed(s,yaw=18,emo='curious',look=(0,-.6)); y.do(-1,dur=.01,pose='brace'); y.do(k,dur=.25,yaw=-44,emo='shock',look=(-.8,-.2),lean=4); a=s.project(-2.28,1.95,.50)
    s.prop(lambda c,t:(c.save(),c.translate(a[0]+34,a[1]),mugc(c,t,.62),c.restore(),c.save(),c.translate(a[0]-30,a[1]+6),c.scale(1,.5),envl(c,.26,-6),c.restore()),'mid'); s.sfx(k,'pop',0); cm(s,0,-1.0,2,.9,1.55); s.cam(k,a[0]+260,a[1]-60,1.9,dur=.6)
# the top of the nightstand fills the lower part of the picture
def top(s,z0,z1,x0,x1,draw,y0=.62,y1=.62):
    night(s); s.prop(draw,'front'); D=s.dur; s.cam(0,x0,y0,z0); s.cam(.02,x1,y1,z1,dur=D,ease='smooth')
def tea(c,t,x=1010,y=1130,k=2.5): shb(c,x,y-4,120*k/2.2); c.save(); c.translate(x,y); mugc(c,t,k); c.restore()
def env_(c,x=640,y=1180,k=1.15,line=1.): shb(c,x,y+48,190*k); c.save(); c.translate(x,y); c.scale(1,.62); envl(c,k,-7,line); c.restore()
@shot('F01b','f01:hot-0.12')
def _(s):   # tea
    top(s,1.5,1.7,.44,.44,lambda c,t:(env_(c),tea(c,t)),.80,.80); s.sfx(0,'sigh_cloth',-4)
@shot('F02','f02-0.10')
def _(s):   # an envelope
    top(s,1.7,2.1,.40,.30,lambda c,t:(env_(c),tea(c,t)),.80,.86); s.sfx(.05,'paper_unfold',-3)
@shot('F02b','f02:name-0.10')
def _(s):   # in her hands: one shaky line of ink
    s.plate('morn_wideb',blur=14,fg=False); s.light(tint=(1.02,.99,.97)); D=s.dur
    def f(c,t):
        L=s.getlight(t); w=6*math.sin(t*1.9); c.save(); c.translate(960,560+w); c.rotate(-3+1.2*math.sin(t*1.3)); envl(c,4.6,0,clamp(.05+t/1.15)); [bighand(c,L,sg*600,230,24,-90-sg*52,'pinch','R' if sg>0 else 'L',sleeve='e7e9f4') for sg in(-1,1)]; c.restore()
    s.prop(f,'mid'); s.sfx(.1,'crinkle1',-6); s.sfx(1.2,'heartbeat',2); s.cam(0,.5,.52,1.0); s.cam(.02,.5,.53,1.14,dur=D,ease='lin')
@shot('F03','f03-0.10')
def _(s):   # the money beside it
    W0=s.T; k=W0('f03:heavy'); cash=lambda c:(shb(c,690,1190,230),[(c.save(),c.translate(690+dx,1120-dy),cashst(c,4.2,7),c.restore()) for dx,dy in((0,0),(9,64),(-6,128))]); top(s,1.5,1.85,.46,.32,lambda c,t:(cash(c),tea(c,t)),.80,.78); s.sfx(k,'paper_unfold',-4)
@shot('F04','f04-0.10')
def _(s):   # not a bank, not a charity
    y=face(s,1.,emo='curious',look=(-.5,-.5)); W0=s.T; a=W0('f04:bank')-.1; b=W0('f04:charity')-.1; y.do(a,dur=.2,hyaw=-14,look=(-.5,-.1),emo='dry'); y.do(a+.45,dur=.25,hyaw=0,look=(0,-.3)); y.do(b,dur=.2,hyaw=14,look=(.5,-.1)); y.do(b+.5,dur=.25,hyaw=0,emo='worried',look=(-.3,-.6))
@shot('F05','f05-0.10')
def _(s):   # to the window
    mplate(s,'wideb'); D=s.dur; W0=s.T; k=W0('f05:windowwait')+.62; y=sock(you(s,(-1.9,1.30,0),yaw=70,emo='curious',look=(.6,.3),order=5)); y.walk(-.2,k,(-.25,1.15,0),swing=.6,turn=20); y.do(k,dur=.08,emo='shock',yaw=10,look=(0,0),lean=-5); s.sfx(0,'footsteps_walk',-3); s.sfx(k,'thump',-2); cm(s,0,-1.5,1.3,.80,1.25); cm(s,.02,-.4,1.2,.80,1.35,dur=k,ease='lin'); cm(s,k,-.25,1.15,1.10,2.5,dur=.14,ease='out'); s.dolly(0,-.3,0,0); s.dolly(0,.2,0,.1,dur=k)
@shot('F05b','f05:Hold-0.10')
def _(s):   # hold on
    y=face(s,emo='shock',look=(0,.1),yaw=0,z0=1.3,z1=1.4); y.do(.3,dur=.15,look=(-.7,-.6)); s.sfx(.05,'pop',2)
@shot('F06','f06-0.10')
def _(s):   # four steps, through her own eyes, and not one beep
    D=s.dur; W0=s.T; e=W0('f06:bedroom')+.1; g=Gait(.40); g.walk(.1,e,4,'R'); b=W0('f06:beep'); ks=[k for k in g.land]; povfeet(s,'morn',(-1.5,1.05),g,lambda t:-2,ang=90,sock=1,zoom=lambda t:1+.14*smooth((t-e)/.8)); [s.sfx(k,'thump',-4) for k in ks]; s.sfx(b,'heartbeat',2)
@shot('F07','f07-0.10')
def _(s):   # freeze
    mplate(s,'wideb'); D=s.dur; y=sock(you(s,(-.25,1.15,0),yaw=8,emo='shock',look=(0,0),order=5)); y.do(-1,dur=.01,fRf=14,fRu=6,fRp=-10,R=(24,4,16,'open',0),L=(24,-4,-16,'open',0),lean=5); s.sfx(.8,'heartbeat',4); cm(s,0,-.25,1.15,.86,1.9); cm(s,.02,-.25,1.15,.86,2.15,dur=D,ease='lin'); s.dolly(0,.2,0,0); s.dolly(0,-.1,0,.1,dur=D)
@shot('F07b','f07:stare-0.12')
def _(s):   # down
    y=face(s,emo='curious',look=(0,-.9),yaw=0,z0=1.2,z1=1.32); y.do(-1,dur=.01,hpitch=8); y.do(.7,dur=.15,lid=.25); y.do(1.0,dur=.15,lid=0,emo='shock',look=(0,-.9)); s.sfx(.2,'heartbeat',3)
def dark(s,z0,z1,g0=99):
    """the big window, off; from g0 one thin green line breathes"""
    s.plate('morn_wideb',blur=14,fg=False); s.light(tint=(1.02,.99,.97)); D=s.dur
    def f(c,t):
        c.translate(960,560); c.rotate(-3+.6*math.sin(t*.9)); z=lerp(z0,z1,t/D); c.scale(z,z); nband(c,1/6+.001,0,0,.98,blink=1)
        if t<g0: return
        u=.5+.5*math.sin((t-g0)*3.4-1.2); w=360*smooth((t-g0)/.5); glow(c,0,40,520,'5dff9a',.22+.25*u); c.drawPath(poly([(-w,40),(w,40)],False),stroke('5dff9a',18+12*u,.35)); c.drawPath(poly([(-w,40),(w,40)],False),stroke('b8ffd4',9,.75+.25*u))
    s.prop(f,'screen'); s.cam(0,.5,.5,1.1); s.cam(.02,.5,.5,1.2,dur=D,ease='lin'); return s
@shot('F08','f08-0.10')
def _(s): dark(s,1.0,1.10); s.sfx(.1,'dong_low',0)   # blank
@shot('F08b','f08:numbers-0.35')
def _(s):   # no number on any side of it: she turns the foot
    D=s.dur; y=feetcu(s,'morn_wideb',x=1180,y=1270,ppm=3300,blur=13,yaw=24,sock=1); y.do(-1,dur=.01,bndn=-2,bndl=0.); W0=s.T; k=W0('f08:red')-.1; y.do(.3,dur=.4,fRu=5,fRp=-12); y.do(k,dur=.35,fRu=2,fRp=6); y.do(k+.5,dur=.3,fRu=0,fRp=0); s.light(tint=(1.02,.99,.97)); s.cam(0,.52,.76,1.12); s.cam(.02,.48,.79,1.40,dur=D,ease='smooth')
@shot('F09','f09-0.10')
def _(s): dark(s,1.05,1.24,.35); s.sfx(.35,'magic_shimmer',-2)   # alive
