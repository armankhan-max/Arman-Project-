import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
@shot('A01',0.)
def _(s):   # a whole street that walks without thinking about it
    s.plate('town_side'); D=s.dur
    walkers(s,((-5.6,2.6,1,34),(-3.5,2.9,1,21),(.6,2.75,-1,45),(-1.4,2.5,-1,63)),D,sp=1.25)
    a=s.actor('dad',(-4.7,1.7,0),cast=crowd_look(14),yaw=78,emo='happy',speaker='NOBODY',order=6); a.walk(-.3,D+.4,(-1.9,1.7,0)); a.do(.3,dur=.3,pose='wave')
    b=s.actor('skip',(.2,1.45,0),cast=LILY,scale=1.05,yaw=-78,emo='laugh',speaker='NOBODY',order=7); b.walk(-.3,D+.4,(-3.1,1.45,0),run=True); 
    g=s.actor('grin',(-3.6,1.2,0),cast=crowd_look(52),yaw=78,emo='grin',speaker='NOBODY',order=8); g.walk(-.3,D+.4,(-.9,1.2,0)); s.cx0=-2; leaves(s,6,3)
    s.sfx(0,'footsteps_walk',-1); s.sfx(0,'crowd_murmur',-12); cm(s,0,-2.9,2,1.0,1.42); cm(s,.02,-2.0,2,1.02,1.62,dur=D,ease='lin')
@shot('A01b','a01:planet-0.14')
def _(s):   # the planet itself, with everybody on it
    space(s); D=s.dur; CX,CY,Rr=960,760,430; N=13; ps=('rest','wave','up','clasp','cheer'); em=('happy','laugh','grin','warm')
    def f(c,t):
        k=pop(t,0,.32,1.4); globe(c,CX,CY,Rr*k,t,-16)
        for i in range(N):
            a=math.radians(i*360/N+26*t); r=Rr*k-4; c.save(); c.translate(CX+math.sin(a)*r,CY-math.cos(a)*r); c.rotate(math.degrees(a)); person(c,0,0,118*k,(34,52,63,21,45,14,8,70,71,33,29,55,61)[i],pose=ps[i%5],emo=em[i%4],yaw=60,hop=.10*abs(math.sin(t*9+i)),rot=5*math.sin(t*9+i),sh=0); c.restore()
    s.prop(f,'screen'); s.sfx(0,'pop',2); s.sfx(.05,'whoosh_soft',0); s.sfx(.2,'magic_shimmer',-8)
@shot('A01c','a01:except-0.12')
def _(s):   # except one
    s.plate('town_side'); W0=s.T; D=s.dur; k=W0('a01:you')+.02
    for w in walkers(s,((-5.6,2.75,1,34),(.4,2.9,-1,45),(-1.9,3.0,1,21),(-2.75,2.6,-1,63)),D,sp=1.0): w.do(-1,dur=.01,blur=1.2); w.order=1
    y=you(s,(-2.35,1.35,0),yaw=16,emo='nervous',look='down',order=9,pack=1); y.do(-1,dur=.01,fRf=15,fRu=13,fRp=-8,lean=-2,L=(26,-12,8,'open',0),R=(24,-14,6,'open',0)); y.wob(0,k,'side',3,2.2); y.wob(0,k,'fRu',1.5,5)
    y.do(k-.14,dur=.13,ease='grav',fRu=0,fRf=8,fRp=0); y.do(k,dur=.05,squash=.05); y.do(k+.06,dur=.2,squash=0); y.do(k+.02,dur=.14,emo='hurt',lid=.9); beep(s,y,k,3,low=1,R=1.5); fee(s,y,k+.42); y.do(k+.4,dur=.2,emo='dry',look='cam')
    s.prop(lambda c,t:c.drawRect(SCREEN,fill('3a1550',.34*smooth((t-k)/.2))),'screen'); s.shake(k,14,.3); s.sfx(0,'record_scratch',-4); s.sfx(k,'thump',2)
    cm(s,0,-2.35,1.35,.86,1.9); cm(s,.02,-2.35,1.35,.86,2.1,dur=k,ease='lin'); cm(s,k,-2.35,1.35,.90,2.75,dur=.22,ease='out')
@shot('A02','a02-0.10')
def _(s):   # morning: a yawn on the edge of the bed
    s.plate('bedroom_wide'); morning(s); sunbeam(s); W0=s.T; D=s.dur; t1=W0('a02:touch')
    y=you(s,(-.85,2.05,0),sit=.55,yaw=22,emo='sleepclosed',order=5,sock=0); y.do(-1,dur=.01,flift=13,fwd=20); y.do(.05,dur=.35,pose='up',hpitch=-14,mopen=.7,lean=-6); y.wob(.2,1.0,'sway',1.5,3); y.do(.85,dur=.35,pose='brace',hpitch=0,mopen=0,lean=0,emo='tired'); y.do(t1-.15,dur=.25,emo='worried',look='down',lean=10); y.mcap=.8
    s.sfx(0,'birds_day',-6); s.sfx(.05,'breath',2); s.sfx(.85,'sigh_cloth',-2); cm(s,0,-.75,2,.95,1.35); cm(s,.02,-.80,2,.88,1.62,dur=D,ease='lin')
@shot('A02b','a02:bedroom-0.10')
def _(s):   # the sneaker comes down very slowly
    W0=s.T; y=feetcu(s,'bedroom_wide',x=1130,y=1090,ppm=1750,blur=9,yaw=38); morning(s); D=s.dur; k=W0('a02:floor')
    y.do(-1,dur=.01,fRu=19,fRf=6,fRp=-24,fLf=-3); y.do(0,dur=k+.28,ease='lin',fRu=5,fRp=-12); y.do(k+.30,dur=.25,fRu=8); y.do(k+.60,dur=.28,fRu=2.4,fRp=-7); y.wob(0,D,'fRf',1.2,4.5); y.wob(0,D,'sway',.6,2.2)
    s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(960,1050,1190,1120),fill('1c0f3c',.5*smooth(t/k),blur=12)),'back'); s.sfx(.1,'heartbeat',5); s.cam(0,.47,.64,1.65); s.cam(.02,.46,.72,2.05,dur=D,ease='lin')
@shot('A03','a03-0.14')
def _(s):   # the band: a glint, a lock, and two beeps
    W0=s.T; y=feetcu(s,'bedroom_cu',x=1190,y=1330,ppm=4300,blur=12,yaw=24,bndl=.78); s.light(tint=(1.02,.98,1)); D=s.dur; lk=W0('a03:locked'); b1=W0('a03:beeps')+.04; b2=W0('a03:twice')+.04
    def gl(c,t):
        x,yy,p=bpx(y,'anR',(0,5,6))(t); u=(t-.25)/.55
        if 0<u<1: PR.sparkle(c,x-190+430*u,yy-30-16*u,110*math.sin(math.pi*u),1,'ffffff')
        v=(t-lk)/.4
        if 0<v<1: PR.burst(c,x+250,yy+10,t-lk,r=170,n=9,col='ffd95a')
    s.prop(gl,'mid'); s.sfx(.25,'magic_shimmer',-9); s.sfx(lk,'metalsnap',2); s.shake(lk,10,.25)
    for b in(b1,b2): beep(s,y,b,5,R=.42); s.shake(b,8,.15); y.do(b,dur=.05,squash=.012); y.do(b+.06,dur=.15,squash=0)
    s.cam(0,.50,.80,1.15); s.cam(.02,.50,.80,1.42,dur=b1-.05,ease='smooth'); s.cam(b1,.50,.80,1.52,dur=.12,ease='out'); s.cam(b2,.50,.80,1.64,dur=.12,ease='out')
@shot('A03b','a03:charges-0.22')
def _(s):   # the first dollar of the day leaves without asking
    s.plate('bedroom_wide'); morning(s); sunbeam(s); W0=s.T; D=s.dur; k=W0('a03:dollar')+.05
    y=you(s,(-.85,2.05,0),sit=.55,yaw=20,emo='tired',look='down',order=5); y.do(-1,dur=.01,pose='brace',lean=6); y.do(.12,dur=.12,emo='shock',look=(-.3,-.4),lean=-4); y.do(.45,dur=.28,L=(18,6,26,'open',0),R=(12,-4,34,'claw',0),lean=12,look='down')
    fee(s,y,k,d=.95,w=34,snd=2,hop=26,off=(-16,4,16)); y.do(k+.03,dur=.12,emo='hurt',lid=.95); y.do(k+.24,dur=.2,emo='dry',look='cam',lean=0,pose='rest'); s.sfx(k,'beep',-1)
    cm(s,0,-.80,2,.80,1.75); cm(s,.05,-.82,2,.72,2.0,dur=D,ease='smooth')
@shot('A04','a04-0.10')
def _(s):   # not per mile
    s.plate('track_side'); W0=s.T; D=s.dur; m=W0('a04:mile')-.10; y=you(s,(-1.0,.2,0),yaw=70,emo='wow',look=(.8,.1),order=5); y.do(-1,dur=.01,pose='run',lean=12,crouch=.16); y.wob(0,m,'bob',1.2,3)
    y.do(m-.15,dur=.2,pose='pointR',yaw=40,look='cam',emo='curious',lean=0,crouch=0); beep(s,y,m+.18,3,low=1,R=1.3); y.do(m+.24,dur=.15,emo='dry',pose='rest'); y.shake(m+.28,1,18)
    s.sfx(0,'crowd_cheer',-13); cm(s,0,-.1,.2,.95,1.25); cm(s,m,-.9,.2,.92,1.85,dur=.25,ease='out')
@shot('A04b','a04:Not#2-0.14')
def _(s):   # not per hour
    s.plate('track_side',blur=7); W0=s.T; D=s.dur; h=W0('a04:hour'); y=you(s,px=(1000,1950),ppm=980,yaw=14,emo='curious',look=(.4,-.2),order=5); y.do(-1,dur=.01,R=(29,6,32,'grip',0)); y.hold(-1,'R',stopw(1.35,lambda t:t*900)); y.do(h+.05,dur=.15,emo='dry',look='cam'); y.do(h+.05,dur=.2,L=(22,-14,14,'open',-50),sh=5)
    s.sfx(0,'clock_ticks',2); s.sfx(h+.05,'beep_low',2); s.cam(0,.40,.50,1.18); s.cam(.02,.40,.50,1.28,dur=D,ease='lin')
@shot('A05','a05-0.12')
def _(s):   # ONE DOLLAR
    s.color_bg('2a1a6e','6a3fd0'); s.P=np.array([[100,0,0,PW/2],[0,0,-100,PH],[0,0,0,1.]]); D=s.dur; k=.13; rays(s,1152,648,lambda t:t if 0 else 1,col='ffe9a0') if 0 else None
    def bg(c,t):
        c.save(); c.translate(960,540); c.rotate(t*9)
        for i in range(16): c.rotate(22.5); c.drawPath(poly([(0,0),(1500,-150),(1500,150)]),fill('8a5cf0' if i%2 else '5a34c0',.55))
        c.restore(); glow(c,960,540,900,'ffe9a0',.45)
    def bl(c,t):
        u=clamp(t/k); sc=lerp(3.6,1.,u*u); j=math.exp(-7*max(0,t-k))*math.sin(34*max(0,t-k)) if t>k else 0; c.save(); c.translate(960,540+10*math.sin(t*2)); c.scale(sc*(1+.10*j)*(1+.05*t),sc*(1-.10*j)*(1+.05*t)); c.rotate(-7+3*math.sin(t*1.6)); c.drawRect(sk.Rect.MakeXYWH(-560,-230,1140,520),fill('14083c',.35,blur=26)); PR.bill(c,1,1150,bend=.10*math.sin(t*3),ink=11); c.restore()
        PR.burst(c,960,540,t-k,r=900,n=18,col='ffd95a')
    s.prop(bg,'screen'); s.prop(bl,'screen'); s.sfx(k,'thump',9); s.sfx(k,'money_thud',4); s.sfx(k,'coin_ding',4); s.shake(k,30,.5); flash(s,k,.7,.10)
@shot('A05b','a05:every-0.14')
def _(s):   # for every single step
    s.plate('oak_midc'); W0=s.T; D=s.dur; y=you(s,(-1.7,.5,0),yaw=78,emo='worried',look=(.4,-.5),order=5,pack=1); n=5; per=(D-.05)/n; x1=-1.7+.52*.98*n+.4; y.walk(-.25,D+.35,(1.25,.5,0),swing=.5)
    feewalk(s,y,.12,n+1,per,d=.36,w=24,hop=16,off=(-11,-2,12)); [y.do(.12+i*per,dur=.05,hroll=5*(-1)**i,emo='hurt' if i%2 else 'worried') for i in range(n+1)]; [s.sfx(.12+i*per,'beep',-4) for i in range(n+1)]
    cm(s,0,-1.35,.5,.82,1.45); cm(s,.02,.75,.5,.80,1.62,dur=D,ease='lin')
