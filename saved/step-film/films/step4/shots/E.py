import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
# the next morning: the same bedroom where the film began
BX=(-1.02,1.96)
def mplate(s,n,blur=0,fg=True): s.plate('morn_'+n,blur=blur,fg=fg); s.light(tint=(1.02,.99,.97)); return s
def sitbed(s,**k):
    d=dict(sit=.55,yaw=14,emo='tired',look=(0,-.6),order=5,sock=1); d.update(k); y=you(s,(BX[0],BX[1],0),**d); y.do(-1,dur=.01,bndn=-2,bndl=0.); return y
def sock(y): y.do(-9,dur=.01,sock=1,bndn=-2,bndl=0.); return y
def face(s,k=1.,**a):
    d=dict(x=1190,y=1990,ppm=1000,blur=9,z0=1.16,z1=1.28,cy=.47,yaw=10,emo='tired',look=(-.1,-.1)); d.update(a); y=scu(s,'tum','morn_side',**d); fgon(s); s.light(tint=(1.02,.99,.97)); s.dolly(0,-.10*k,0,0); s.dolly(0,.10*k,0,.05,dur=s.dur); return y
@shot('E01','e01-0.10')
def _(s):   # the same bed, the same light
    mplate(s,'front'); D=s.dur; W0=s.T; k=W0('e01:wake')-.05; y=s.actor('tum',(-1.5,2.62,.06),yaw=-4,emo='sleepclosed',look=(.1,0),shadow=0,legs=0,order=1,gl=1); y.clipdn=-43; y.do(-1,dur=.01,pose='lap',hroll=12,hpitch=8); y.do(k,dur=.35,hroll=2,hpitch=-4,emo='tired',look=(.1,.1)); y.do(k+.55,dur=.12,lid=1); y.do(k+.7,dur=.15,lid=.25); s.sfx(0,'birds_day',-4); s.sfx(k,'sigh_cloth',0)
    a=s.project(-1.5,2.62,1.05); s.cam(0,a[0],a[1]-20,1.10); s.cam(0,a[0],a[1]-20,1.34,dur=D,ease='out'); s.dolly(0,.25,.05,-.15); s.dolly(0,0,0,0,dur=D)
@shot('E01b','e01:expecting-0.10')
def _(s):   # the usual face
    y=face(s,emo='tired',look=(.1,.1)); W0=s.T; k=W0('e01:usual')-.05; y.do(.35,dur=.10,lid=1); y.do(.48,dur=.12,lid=.3); y.do(k,dur=.2,emo='dry',look=(-.2,-.8),hpitch=6); s.sfx(k,'breath',0); s.sfx(.2,'clock_ticks',-4)
@shot('E02','e02-0.10')
def _(s):   # every morning for three years: socks on, and slide
    D=s.dur; g=Slide(lambda t:2.0*smooth(clamp((t-.45)/(D*.98-.45)))); povfeet(s,'hall',(-3.26,-2.85),g,lambda t:240,ang=90,sock=1,walls=((-.44,'f7dcb8'),(.45,'f2d3ae')),zoom=lambda t:1.02+.07*t/D); s.sfx(.05,'sigh_cloth',3); s.sfx(.5,'slide',6); s.sfx(D*.85,'shoe_squeak',-6)
@shot('E03','e03-0.10')
def _(s):   # on the edge of the bed, toes over the floor, doing the sum
    mplate(s,'wideb'); D=s.dur; W0=s.T; k=W0('e03:hit')-.05; y=sitbed(s,yaw=24,emo='worried',look='down'); y.do(-1,dur=.01,pose='brace',lean=12,hpitch=8,flift=12,fwd=22); y.wob(0,k-.1,'flift',1.6,1.3); y.do(.5,dur=.2,look=(.5,-.6)); y.do(1.0,dur=.2,look=(-.3,-.7)); y.do(k-.15,dur=.25,flift=0,fwd=8); y.do(k+.05,dur=.12,emo='closed',lean=5,sh=6); s.sfx(k,'thump',-2); s.sfx(.1,'heartbeat',3); cm(s,0,-.95,2,.72,1.55); cm(s,.02,-.95,2,.66,1.95,dur=D); s.dolly(0,.3,0,0); s.dolly(0,-.05,0,.1,dur=D)
@shot('E04','e04-0.10')
def _(s):   # no beep: one eye opens, and looks down
    y=face(s,emo='closed',z0=1.20,z1=1.34); D=s.dur; W0=s.T; k=W0('e04:look')-.05; y.do(-1,dur=.01,sh=6); y.do(.40,dur=.18,emo='dry',lid=.4,sh=0,hroll=-4); y.do(k,dur=.25,look=(0,-.9),hpitch=9,emo='curious'); y.do(k+.7,dur=.12,emo='shock',look=(0,-.8),lid=0); s.sfx(k+.7,'pop',0)
@shot('E05','e05-0.10')
def _(s):   # her own ankle: the window is dark
    D=s.dur; y=feetcu(s,'morn_wideb',x=1180,y=1270,ppm=3500,blur=13,yaw=24,sock=1); y.do(-1,dur=.01,bndn=-2,bndl=0.,fRu=3,fRp=-8); y.do(.8,dur=.3,fRu=6,fRp=-14); y.do(1.3,dur=.25,fRu=0,fRp=0); s.light(tint=(1.02,.99,.97)); s.cam(0,.47,.70,1.05,rot=3); s.cam(.02,.50,.79,1.42,dur=D,rot=0,ease='smooth'); s.sfx(.5,'magic_shimmer',-10)
@shot('E06','e06-0.10')
def _(s):   # both feet go up, and nothing holds them
    D=s.dur; g=Gait(); lf=lambda h,t:.02+.13*smooth((t-.15-(h=='L')*.18)/.35)+.02*math.sin(t*5+(h=='R')*1.6)*smooth((t-.5)/.3); povfeet(s,'morn',(-1.02,2.02),g,lambda t:-2,ang=180,sock=1,sit=1,lift=lf,H=1.14,pitch=66.,f=1250,zoom=lambda t:1+.10*t/D); s.sfx(.15,'sigh_cloth',2); s.sfx(.2,'clink',-3)
