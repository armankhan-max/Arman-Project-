import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
BX=(-1.02,1.96)   # where she sits on the edge of the bed
def sock(y): y.do(-9,dur=.01,sock=1); return y
def mplate(s,n,blur=0,fg=True): s.plate('morn_'+n,blur=blur,fg=fg); s.light(tint=(1.02,.99,.97)); return s
def sitbed(s,v=275,**k):
    d=dict(sit=.55,yaw=14,emo='tired',look=(0,-.6),order=5,sock=1); d.update(k); y=you(s,(BX[0],BX[1],0),**d); y.do(-1,dur=.01,bndn=v,bndl=1.); return y
@shot('A01',0.)
def _(s):   # down on the street below her window everybody just walks
    s.plate('town_side'); D=s.dur; s.cx0=-1
    for i,(x,y,di,sd,v,ps) in enumerate(((-4.6,2.9,1,34,1.25,'rest'),(-2.9,2.5,1,21,1.35,'pockets'),(2.6,2.75,-1,45,1.2,'rest'),(1.2,2.35,-1,63,1.3,'phone'),(-1.7,3.1,1,52,1.15,'rest'))): a=s.actor(f'w{i}',(x,y,0),cast=crowd_look(sd),yaw=78*di,emo=('happy','warm','grin')[i%3],speaker='NOBODY',pose=ps,order=3+i); a.walk(-.5,D+.5,(x+di*v*(D+1),y,0))
    b=s.actor('dad',(-3.4,1.55,0),cast=crowd_look(14),yaw=78,emo='happy',speaker='NOBODY',order=12); b.walk(-.5,D+.5,(-3.4+1.2*(D+1),1.55,0)); c=s.actor('kid',(-2.75,1.40,0),cast=LILY,yaw=78,emo='laugh',speaker='NOBODY',order=13); c.walk(-.5,D+.5,(-2.75+1.2*(D+1),1.40,0),swing=1.5); [c.jump(.3+.62*i,.10,.34) for i in range(6)]
    leaves(s,7,3); s.sfx(0,'footsteps_walk',0); s.sfx(0,'crowd_murmur',-10); s.sfx(0,'birds_day',-10); track(s,b,z=.75,zm=1.62,zm1=1.42); s.dolly(0,-.5,-.45,.3); s.dolly(0,.5,.1,-.2,dur=D,ease='lin')
@shot('A02','a01:except-0.16')
def _(s):   # ... except you: still in bed, already awake, looking at the other end of it
    mplate(s,'front'); D=s.dur; W0=s.T; u=W0('a01:you'); y=s.actor('tum',(-1.5,2.62,.06),yaw=-4,emo='tired',look=(.2,.1),shadow=0,legs=0,order=1,gl=1); y.clipdn=-43; y.do(-1,dur=.01,pose='lap',hroll=5); y.do(.10,dur=.25,look=(0,-.7),hroll=0); y.do(u,dur=.2,emo='dry',look=(0,0)); s.sfx(.1,'sigh_cloth',-6)
    a=s.project(-1.5,2.62,1.05); s.cam(0,a[0],a[1],1.28); s.cam(0,a[0],a[1]-10,1.62,dur=D,ease='out'); s.dolly(0,.25,.05,-.15); s.dolly(0,0,0,0,dur=D)
@shot('A03','a02-0.10')
def _(s):   # she sits up and swings the legs out, and stops in the air
    mplate(s,'wideb'); D=s.dur; W0=s.T; b=W0('a02:touch'); y=sitbed(s,275,yaw=24,emo='tired',look=(.1,-.3)); y.do(-1,dur=.01,flift=26,fwd=34,lean=-10,pose='brace'); y.do(.05,dur=.55,lean=8); y.do(.15,dur=.5,flift=9,fwd=24); y.do(b-.5,dur=.3,look='down',lean=14); y.tremble(.7,D,.3); y.mcap=.7; y.do(.3,dur=.25,mopen=.55); y.do(.85,dur=.2,mopen=0)
    s.sfx(.05,'sigh_cloth',0); s.sfx(.5,'seat_creak',-6); s.sfx(0,'birds_day',-8); cm(s,0,-.75,2,.95,1.35); cm(s,.02,-.95,2,.72,1.80,dur=D,ease='smooth'); s.dolly(0,.35,0,0); s.dolly(0,-.05,0,0,dur=D)
@shot('A04','a02:touch-0.22')
def _(s):   # through her own eyes: two woolly feet over the boards
    D=s.dur; W0=s.T; f=W0('a02:floor'); g=Gait(); lf=lambda h,t:.10+.012*math.sin(t*3+(h=='R'))-.055*smooth(t/f)+.05*smooth((t-f-.25)/.3); povfeet(s,'morn',(-1.02,2.02),g,lambda t:275,ang=180,sock=1,sit=1,lift=lf,H=1.14,pitch=66.,f=1250,zoom=lambda t:1+.10*t/D); s.sfx(.05,'heartbeat',2)
@shot('A05','a03:silver-0.20')
def _(s):   # the band round the ankle; two beeps
    W0=s.T; D=s.dur; lk=W0('a03:locked'); b1=W0('a03:beeps')+.04; b2=W0('a03:twice')+.02; y=feetcu(s,'morn_wideb',x=1180,y=1270,ppm=3900,blur=13,yaw=24,sock=1); y.do(-1,dur=.01,bndn=275,fRu=3,fRp=-10); y.wob(0,D,'fRu',.5,1.1); s.light(tint=(1.02,.99,.97))
    def gl(c,t):
        x,yy,p=bpx(y,'anR',(0,5,6))(t); u=(t-.10)/.6
        if 0<u<1: PR.sparkle(c,x-200+430*u,yy-30-16*u,110*math.sin(math.pi*u),1,'ffffff')
    s.prop(gl,'mid'); s.sfx(.1,'magic_shimmer',-9); s.sfx(lk,'metalsnap',-1); s.shake(lk,7,.25)
    for b in(b1,b2): beep(s,y,b,5,R=.55,layer='back'); s.shake(b,8,.15)
    s.cam(0,.47,.70,1.12,rot=4); s.cam(.02,.50,.79,1.42,dur=b1-.05,rot=0); s.cam(b1,.50,.79,1.52,dur=.12,ease='out'); s.cam(b2,.50,.79,1.66,dur=.12,ease='out')
@shot('A06','a03:charges-0.16')
def _(s):   # one dollar, before a single step
    W0=s.T; k=W0('a03:dollar')-.02; cnum(s,'morn_wideb',lambda t:275 if t<k else 274,z0=.92,z1=1.10); s.sfx(k,'coin_ding',4); s.sfx(k,'beep_low',2); s.shake(k,12,.3)
@shot('A07','a04-0.14')
def _(s):   # not per mile, not per hour: she has done this sum before
    y=scu(s,'tum','morn_side',x=1190,y=1990,ppm=1000,blur=9,z0=1.16,z1=1.30,cy=.47,yaw=10,emo='dry',look=(-.1,-.7)); D=s.dur; W0=s.T; m=W0('a04:mile')-.1; h=W0('a04:hour')-.1; y.do(0,dur=.2,look=(-.5,.3)); fgon(s); y.do(m,dur=.2,hyaw=-12,look=(-.6,.1)); y.do(m+.45,dur=.25,hyaw=0,look=(.1,-.2)); y.do(h-.1,dur=.2,hyaw=12,look=(.6,.2)); y.do(h+.35,dur=.25,hyaw=0,look=(0,-.75),emo='worried'); y.do(h+.3,dur=.2,lid=.3); s.dolly(0,-.10,0,0); s.dolly(0,.10,0,.05,dur=D); s.light(tint=(1.02,.99,.97)); s.sfx(h+.4,'breath',-4)
@shot('A08','a05-0.16')
def _(s):   # ONE DOLLAR: the first step
    D=s.dur; W0=s.T; k=.20; g=Gait(.40); g.walk(-.10,.24,1,'R'); k=g.land[0]; povfeet(s,'morn',(-1.02,1.70),g,steps(274,[k]),ang=130,sock=1,flashk=[k],zoom=lambda t:1.12+.12*smooth(t/.25)); feesnd(s,[k],3); s.shake(k,22,.4); s.sfx(k,'thump',5); s.prop(lambda c,t:PR.burst(c,1080,640,t-k,r=420,n=14,col='5dff9a'),'screen')
@shot('A09','a05:for-0.10')
def _(s):   # for every single step: across the bedroom, one dollar per foot
    mplate(s,'wideb'); D=s.dur; n=5; per=.44; y=sock(you(s,(-1.25,1.30,0),yaw=78,emo='worried',look=(.4,-.7),order=5)); y.walk(-.05,-.05+per*n,(-1.25+.46*n,1.10,0),swing=.55); ks=[.18+per*i for i in range(n)]; v=steps(273,ks); ydo(y,v)
    for i,k in enumerate(ks): flashb(y,k,.15); rings(s,y,k,R=.9) if i%2==0 else None; y.do(k,dur=.06,hroll=4*(-1)**i)
    feesnd(s,ks,0); minus(s,lambda t:(lambda b:(b[1],b[2]))(y.bone('head',t,(0,34,0))),ks,layer='front',size=96); track(s,y,z=.72,zm=1.34,zm1=1.55,lag=.12); s.dolly(0,-.3,0,-.2); s.dolly(0,.3,0,.15,dur=D,ease='lin')
