import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
def rackballs(s): pass
def capt(s,at,**k): return s.actor('cap',at,speaker='CAPTAIN',**k)
def noah(s,at,**k): d=dict(emo='nervous'); d.update(k); return s.actor('noah',at,**d)
def whistle(c,a=None,h=None,ang=0): R(c,-5,-3.4,9,6.2,3,'ffc23d',1.8); R(c,3,-3.6,6,3.2,.8,'ffc23d',1.6); c.drawCircle(-.6,-.4,1.5,fill(INK))
@shot('D01','d01-0.12')
def _(s):   # the coach
    y=cu(s,'gym_rev','coach',x=1080,y=1580,ppm=860,blur=3.5,z0=1.10,z1=1.20,cy=.43,yaw=-14,emo='proud',look=(0,0),speaker='COACH'); W0=s.T; w=W0('d01:P')-.12; y.do(-1,dur=.01,R=(12,-6,28,'grip',0),L=(2,-20,24,'grip',0)); y.hold(-1,'R',whistle); y.hold(-1,'L',clipb(.95,-8)); y.do(w-.4,dur=.28,R=(-13,14,28,'grip',0),hpitch=-4); y.do(w,dur=.1,emo='angry',bulge=1,sh=5); y.do(w+.5,dur=.2,bulge=.2); y.wob(w,w+.6,'hroll',2,14); y.quiet('d01'); 
    s.prop(lambda c,t:[c.drawPath(spline([(bpx(y,'head',(0,-14,28))(t)[0]+math.cos(a)*(150+260*((t-w)*2.4%1)),bpx(y,'head',(0,-14,28))(t)[1]+math.sin(a)*(150+260*((t-w)*2.4%1))),(bpx(y,'head',(0,-14,28))(t)[0]+math.cos(a)*(230+290*((t-w)*2.4%1)),bpx(y,'head',(0,-14,28))(t)[1]+math.sin(a)*(230+290*((t-w)*2.4%1)))],False),stroke('ffffff',12,.8)) for a in(-2.9,-2.5,2.7,3.1,-.2,.2,.6,-.6)] if w<t<w+.55 else None,'mid'); s.sfx(w,'whistle_coach',-3)
@shot('D02','d02-0.16')
def _(s):   # dodgeball, straight at the lens
    s.plate('gym_blw'); D=s.dur; h=.42; a=s.actor('x1',(1.1,6.2,0),yaw=-10,emo='determined',cast=crowd_look(141),seed=5); a.do(-1,dur=.01,R=(20,24,-12,'grip',0),twist=16,lean=-8); a.do(.05,dur=.14,ease='out',R=(-4,10,38,'open',0),twist=-18,lean=14); b=s.actor('x2',(-1.6,6.6,0),yaw=30,emo='laugh',cast=crowd_look(145),seed=6); b.do(.05,dur=.2,pose='cheer')
    def f(c,t):
        u=clamp((t-.14)/(h-.14)); 
        if t<.14: x,y,p=bpx(a,'wrR',(0,9,4))(t); c.save(); c.translate(x,y); dball(c,p*.115,0); c.restore(); return
        x0,y0,p=bpx(a,'wrR',(0,9,4))(.14); r=p*.115/(1-.955*u); r=min(r,1150); cx_,cy_,_=pk(s,.4,6.2,1.0); X=lerp(x0,cx_,u**2); Y=lerp(y0,cy_,u**2)-90*math.sin(math.pi*u); c.save(); c.translate(X,Y); dball(c,r,t*620); c.restore()
    s.prop(f,'top'); s.sfx(.06,'whoosh_fast',3); s.sfx(h,'thump',8); s.shake(h,34,.3); ap(s,0,.4,6.2,1.0,1.35)
LINE=((-3.2,6.9,'z0'),(-2.45,7.2,'z1'),(-1.7,7.25,'z2'),(1.75,7.2,'z3'),(2.5,7.2,'z4'),(3.2,6.9,'z5'))
@shot('D03','d03-0.14')
def _(s):   # one by one
    s.plate('gym_blw'); W0=s.T; D=s.dur; o=W0('d03:only')-.05; Z=[]; y=tyl(s,(-.55,7.2,0),yaw=8,emo='dry',look=(.2,0)); y.do(-1,dur=.01,pose='clasp'); n=noah(s,(.55,7.2,0),yaw=-6,emo='nervous',look=(-.2,0)); n.do(-1,dur=.01,pose='pockets')
    c=capt(s,(1.80,4.6,0),yaw=-140,emo='smug',look=None); 
    for i,(x,yy,nm) in enumerate(LINE):
        t=.12+[0,2,4,5,3,1][i]*.26; a=s.actor(nm,(x,yy,0),yaw=0,emo='happy',cast=crowd_look(150+i*3),seed=60+i); a.do(t,dur=.12,emo='laugh',pose='cheer'); a.walk(t+.14,t+1.05,(4.6 if x>0 else -4.9,yy-1.8,0),run=True); s.sfx(t,'pop',-4)
    for i in range(6): t=.12+i*.26; c.do(t-.05,dur=.12,R=(20+6*(i%2),12,24,'point',0)); c.do(t+.08,dur=.1,R=(14,2,20,'point',0))
    c.walk(o+.1,o+1.2,(4.9,3.0,0)); y.do(o,dur=.25,look=(.9,0)); n.do(o+.1,dur=.25,look=(-.9,0)); y.do(o+.8,dur=.25,look='cam'); n.do(o+.8,dur=.25,look='cam',emo='shy'); y.do(o+1.3,dur=.4,slump=.8,emo='sad'); n.wob(o+1.2,D,'sway',1.2,.8)
    def rb(c_,t):
        u=(t-o-1.2)/2.0
        if u>0: X=-3.2+u*4.2; q=pk(s,X,5.6,.11); c_.drawOval(sk.Rect.MakeLTRB(q[0]-q[2]*.13,q[1]+q[2]*.09,q[0]+q[2]*.13,q[1]+q[2]*.13),fill(INK,.3)); c_.save(); c_.translate(q[0],q[1]); dball(c_,q[2]*.115,u*1500,'ff4a4a'); c_.restore()
    s.prop(rb,'front'); s.sfx(0,'crowd_cheer',-16); s.sfx(.2,'kidsrun',-6); s.sfx(o+1.4,'wind_soft',-4); ap(s,0,0,7,1.0,1.10); ap(s,o,0,7.2,.95,2.0,dur=2.2)
@shot('D04','d04-0.14')
def _(s):
    y=cu(s,'gym_bl','tum',x=960,y=1560,ppm=900,blur=4,z0=1.30,z1=1.36,cy=.40,yaw=0,emo='blank',gl=1,look=(0,0)); s.sfx(0,'pop',2)
@shot('D05','d05-0.08')
def _(s):   # boot first, then the boy
    s.plate('gym_bl'); W0=s.T; D=s.dur; b=W0('d05:boot'); n=noah(s,(.35,7.2,0),yaw=22,emo='shy',look=(-.4,.1)); n.do(-1,dur=.01,pose='scratch'); n.do(.7,dur=.3,look='cam',emo='grin'); g=W0('d05:giant')-.05; n.do(g,dur=.16,fLf=22,fLu=18); n.do(g+.55,dur=.10,ease='grav',fLu=0,fLf=10); n.do(b-.1,dur=.25,emo='nervous',pose='pockets'); k=g+.65
    s.prop(lambda c,t:dust(c,*pk(s,.45,7.0,.02)[:2],t-k,90,12),'mid'); s.sfx(k,'thud_glass',4); s.sfx(k,'thump',4); s.shake(k,18,.3); ap(s,0,.35,7.2,1.18,2.3); ap(s,g-.35,.40,7.2,.36,2.9,dur=.4); ap(s,b-.1,.30,7.2,.95,1.75,dur=.6)
@shot('D06','d05:from-0.08')
def _(s):   # how it happened
    s.plate('town_side'); s.grade(sat=.9,sepia=.18); W0=s.T; D=s.dur; k=W0('d05:crash')-.02; X=lambda t:lerp(-3.6,-.7,clamp(t/k)); import copy; LK_=copy.copy(__import__('rig').LOOKS['noah'] if hasattr(__import__('rig'),'LOOKS') else __import__('stage').Actor('noah').look); LK_.wb=None; n=s.actor('noah',(-3.6,2.2,.12),cast=LK_,yaw=62,hyaw=-20,emo='laugh',look=(.6,0)); n.look0=n.rig.look; n.do(-1,dur=.01,R=(26,12,-6,'open',0),L=(24,10,14,'open',0),crouch=.18); n.wob(0,k,'sway',2,2.2); n.do(0,dur=k,ease='lin',at=(-.7,2.2,.12)); n.do(k-.3,dur=.2,emo='shock'); n.do(k,dur=.55,ease='out',at=(.75,2.2,.55),rot=118,pose='wide'); n.do(k+.5,dur=.3,ease='grav',at=(1.2,2.2,.05),rot=170)
    def bd(c,t):
        if t<k: x,z,a=X(t),.0,0
        else: u=t-k; x,z,a=-.7-.9*u,.0+2.6*u-4.9*u*u,-560*u; z=max(z,0)
        q=pk(s,x,2.18,z+.07); m=q[2]/100; c.save(); c.translate(q[0],q[1]); c.rotate(a); c.scale(m,m); dk=spline([(-36,-7),(-28,-2),(28,-2),(36,-7)],False); c.drawPath(dk,stroke(INK,8)); c.drawPath(dk,stroke('f2683c',4.6)); [(c.drawCircle(w,3,4.4,fill(INK)),c.drawCircle(w,3,2.6,fill('ffd23f'))) for w in(-20,20)]; c.restore()
        q=pk(s,-.52,2.15,.05); m=q[2]/100; r_=spline([(-9*m+q[0],q[1]+5*m),(q[0]-5*m,q[1]-6*m),(q[0]+4*m,q[1]-7*m),(q[0]+9*m,q[1]+5*m)],True,.14); c.drawPath(r_,stroke(INK,2.4*m)); c.drawPath(r_,fill('9aa0c4'))
    s.prop(bd,'mid'); s.prop(lambda c,t:dust(c,*pk(s,-.6,2.1,.02)[:2],t-k,130,14),'mid'); s.sfx(0,'skates_roll',4); s.sfx(k,'thump',4); s.sfx(k+.05,'whoosh_soft',2); s.shake(k,20,.3); s.fade(0,.12,.8,0,col='ffffff'); ap(s,0,-1.6,2.2,.85,1.55); ap(s,.02,-.1,2.2,.95,1.6,dur=k+.2)
@shot('D07','d06-0.04')
def _(s):   # the captain considers you
    y=cu(s,'gym_rev','cap',x=1080,y=1640,ppm=880,blur=3.5,z0=1.14,z1=1.24,cy=.42,yaw=-22,emo='suspicious',look=(-.2,0),speaker='CAPTAIN'); W0=s.T; a=W0('d06:looks'); y.do(-1,dur=.01,pose='hips'); y.do(.1,dur=.3,R=(-6,14,30,'fist',0),emo='curious'); y.do(a-.05,dur=.3,look=(-.8,-.1),hyaw=-14,emo='suspicious'); y.do(a+.45,dur=.3,look=(-.8,.35),hpitch=-5); y.do(a+.75,dur=.4,look=(-.8,-.7),hpitch=8,emo='disgust'); s.sfx(a+.4,'sigh_cloth',-10); s.sfx(0,'whoosh_soft',-10)
@shot('D08','d06:you-0.10')
def _(s):   # you, being as harmless as possible
    y=cu(s,'gym_bl','tum',x=980,y=1600,ppm=860,blur=4,z0=1.12,z1=1.18,cy=.43,yaw=10,emo='shy',gl=1,look=(.3,.1)); y.do(.1,dur=.2,R=(18,14,20,'open',0),emo='grin'); y.wob(.2,1,'hroll',3,5); y.do(.42,dur=.12,glr=-14,gly=-7,emo='shock'); s.sfx(.42,'clink',-2)
@shot('D09','d07-0.14')
def _(s):   # the boot
    s.plate('gym_bl'); W0=s.T; D=s.dur; n=noah(s,(.35,7.2,0),yaw=18,emo='nervous',look='cam'); b=W0('d07:boot'); n.do(b-.15,dur=.16,fLf=26,fLu=20); n.wob(b,b+.7,'fLp',9,4.5); n.do(b+.7,dur=.12,fLu=0,fLf=6); s.sfx(b,'coin_ding',-8); s.sfx(b+.8,'thump',-2); ap(s,0,.35,7.2,1.0,1.7); ap(s,.1,.44,7.1,.30,3.0,dur=.8); s.prop(lambda c,t:[PR.sparkle(c,*(lambda q:(q[0]+dx*q[2],q[1]+dy*q[2]))(bpx(n,'anL',(0,8,6))(t)),30*max(0,math.sin((t-b)*7+i)),1,'ffe27a') for i,(dx,dy) in enumerate(((-.16,-.2),(.17,-.1),(.12,.12)))] if t>b else None,'mid')
@shot('D10','d08-0.26')
def _(s):   # the verdict
    y=cu(s,'gym_rev','cap',x=1080,y=1640,ppm=880,blur=3.5,z0=1.14,z1=1.28,cy=.42,yaw=-14,emo='smug',look=(-.5,0),speaker='CAPTAIN'); W0=s.T; y.do(-1,dur=.01,pose='hips'); y.do(W0('d08:take')-.1,dur=.18,R=(26,8,34,'point',0),hroll=4); y.do(W0('d08:At'),dur=.35,pose='shrug',hroll=-5,emo='dry',look=(0,0)); y.do(W0('d08:trip')-.1,dur=.25,R=(12,-2,30,'point',10),lean=5,look=(-.7,-.4),emo='grin'); y.do(W0('d08:feet'),dur=.3,emo='laugh',lean=-3,pose='crossed'); y.do(W0('d08:feet')+.05,dur=.2,mopen=0)
@shot('D11','d08.end+0.02')
def _(s):   # Noah clomps away. one left
    s.plate('gym_blw'); D=s.dur; y=tyl(s,(-.55,7.2,0),yaw=6,emo='dry',look=(.9,-.2)); y.do(-1,dur=.01,pose='clasp'); n=noah(s,(.55,7.2,0),yaw=60,emo='shy'); n.do(0,dur=.01,at=(.9,7.1,0),yaw=70); n.do(.05,dur=.2,at=(1.15,7.0,0),fLf=30,fLu=14); n.do(.26,dur=.08,ease='grav',fLu=0); n.do(.4,dur=.25,at=(1.5,6.9,0),fLf=0); s.sfx(.33,'thump',4); y.do(.33,dur=.1,crouch=.03); y.do(.45,dur=.2,crouch=0,look='cam'); ap(s,0,.1,7.2,.95,2.1)
