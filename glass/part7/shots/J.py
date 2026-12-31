import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
def whisp(c,s=1.):
    c.save(); c.scale(s,s); p=sk.Path(); p.addCircle(0,0,5); q=sk.Path(); q.addRect(sk.Rect.MakeLTRB(-1,-5,11,-.6)); [c.drawPath(k,stroke(INK,2.4)) for k in(p,q)]; [c.drawPath(k,fill('ffc23d')) for k in(p,q)]; c.drawCircle(0,.4,2.1,fill('8a5a1e')); c.drawCircle(-1.8,-2,1.1,fill('ffffff',.8)); c.restore()
WHI=lambda c,a=None,h=None,ang=0:whisp(c,1.25)
RED=Look(**{**crowd_look(3).__dict__,'hair':'3a2432','hairhi':'74506a','style':'swoop','outfit':'tee','top':'ee4a4a','inner':'ee4a4a','pants':'3a3f78','shoe':'ffffff','hband':'ffffff','h':1.12,'fem':0,'lash':0,'sw':23,'ww':14.4,'skirt':0})
BLU=Look(**{**crowd_look(4).__dict__,'hair':'e9a13a','hairhi':'ffd88a','style':'pony','band':'ffffff','outfit':'tee','top':'3f7fe0','inner':'3f7fe0','pants':'2b3f86','shoe':'ffd23f','hband':'ffffff','h':1.07,'fem':1,'lash':1,'sw':21,'ww':13.8})
def coach(s,at,**k): d=dict(emo='neutral',look=(0,0),speaker='COACH'); d.update(k); return mq(s.actor('coach',at,**d))
def capt(s,n,at,**k): d=dict(cast=RED if n=='CR' else BLU,emo='happy',look=(0,0),speaker=n); d.update(k); return mq(s.actor('viewer',at,**d))
def tg(s,at,**k): d=dict(yaw=0,emo='bored',look=(0,0),gl=1,pack=0,order=5); d.update(k); return s.actor('tum',at,**d)
def twt(s,f,t0,t1):
    """whistle blast lines"""
    s.prop(lambda c,t:(lambda q:[c.drawPath(limb([(q[0]+math.cos(a)*(34+16*math.sin(t*40+i)),q[1]+math.sin(a)*(34+16*math.sin(t*40+i))),(q[0]+math.cos(a)*(92+20*math.sin(t*40+i)),q[1]+math.sin(a)*(92+20*math.sin(t*40+i)))],[2,9]),fill('ffffff',.95)) for i,a in enumerate(np.radians([-150,-172,-194,165-360-0]))])(f(t)) if t0<t<t1 else None,'top')
KIDS=((-4.4,6.9),(-3.3,6.6),(-2.3,7.0),(-1.2,6.7),(1.5,6.9),(2.4,6.6),(3.2,7.0))
def klass(s,emo='curious',X0=0.,seed=3,pose=('rest','clasp','pockets','hips'),rows=None): crowdrow(s,rows or ((7.1,-5.0,4.4,9),(6.4,-4.7,3.9,8)),emo=emo,pose=pose,X0=X0,seed=seed)
@shot('J01','j01-0.08')
def _(s):   # P.E.
    s.plate('gym_blw'); s.cx0=-.5; W0=s.T; D=s.dur; klass(s,('neutral','curious','happy'),-.4,5); y=tg(s,(-.35,5.75,0)); c_=coach(s,(-3.4,5.2,0),yaw=50,look=(.5,0)); c_.do(-1,dur=.01,L=(2,-20,24,'grip',0)); c_.walk(-.2,D-.35,(-2.0,4.9,0),turn=10); s.sfx(.02,'bell',-8); s.sfx(.3,'footsteps_walk',-4); s.sfx(.2,'class_murmur',-4); s.fade(0,.25,.8,0,col='fff4d8'); y.do(1.,dur=.4,look=(-.5,0)); ap(s,0,-.6,6,1.5,1.05); ap(s,.03,-.9,6,1.3,1.4,dur=D)
@shot('J01b','j01:coach-0.14')
def _(s):   # the whistle
    s.plate('gym_rev',blur=2); s.cx0=1.6; W0=s.T; D=s.dur; b=W0('j01:finishes')-.3; e=W0('j01:whistle')+.35; c_=coach(s,(1.6,4.4,0),yaw=-10,emo='determined',order=3); c_.do(-1,dur=.01,R=(6,-6,28,'pinch',0),L=(2,-20,24,'grip',0)); c_.hold(-1,'R',WHI); c_.do(b-.3,dur=.25,R=(-11,18,29,'pinch',0),hpitch=-4); c_.do(b,dur=.12,emo='angry',bulge=1,sh=5); c_.wob(b,e,'hroll',2.2,14); c_.wob(b,e,'bob',.7,12); c_.do(e,dur=.2,bulge=0,emo='neutral',sh=0); c_.do(e+.1,dur=.35,R=(12,-14,26,'pinch',0)); twt(s,lambda t:(lambda q:(q[0]-24,q[1],q[2]))(bpx(c_,'wrR',(0,6,4))(t)),b+.05,e); s.sfx(b,'whistle_coach',2); s.sfx(e+.1,'breath',-6); s.shake(b,3,.5); ap(s,0,1.6,4.4,1.30,2.0); ap(s,b,1.6,4.4,1.38,2.7,dur=.3)
@shot('J02','j02-0.18')
def _(s):   # teams
    s.plate('gym_rev'); s.cx0=1.6; W0=s.T; D=s.dur; q=W0('j02:dodgeball')-.1; c_=coach(s,(1.6,4.4,0),yaw=-10,emo='happy',order=3); c_.do(-1,dur=.01,R=(12,-14,26,'pinch',0),L=(24,-6,20,'open',0)); c_.hold(-1,'R',WHI); c_.do(q,dur=.2,ease='back',L=(26,20,20,'open',0),lean=3)
    s.prop(lambda c,t:(lambda b,z:(c.save(),c.translate(b[0],b[1]-b[2]*.17-z),c.scale(b[2]/100,b[2]/100),c.rotate(t*220),c.drawCircle(0,0,11,stroke(INK,3)),c.drawCircle(0,0,11,fill('ee4a4a')),c.drawPath(spline([(-9,-5),(0,-2),(9,-5)],False),stroke('a82a3a',1.6)),c.drawPath(spline([(-9,5),(0,2),(9,5)],False),stroke('a82a3a',1.6)),c.drawCircle(-4,-5,2.2,fill('ffffff',.6)),c.restore()))(bpx(c_,'wrL',(0,6,2))(t),95*abs(math.sin((t-q)*5.5)) if t>q else 0),'mid'); [s.sfx(q+.57*i,'boing',-14) for i in range(1,3)]; ap(s,0,1.6,4.4,1.4,2.2); ap(s,.03,1.6,4.4,1.42,2.5,dur=D)
CLY,CRR=(-1.75,5.35,0),(1.0,5.35,0)
@shot('J03','j03-0.14')
def _(s):   # the same name, the same second
    s.plate('gym_blw'); s.cx0=-.4; W0=s.T; D=s.dur; q=W0('j03:shout')-.12; w=W0('j03:same')-.1; klass(s,('curious','shock'),-.4,5); y=tg(s,(-.38,5.75,0),emo='bored'); a=capt(s,'CR',CLY,yaw=20,look=(.2,0),emo='determined',order=6); b=capt(s,'CB',CRR,yaw=-20,look=(-.2,0),emo='determined',order=6)
    for p,g in((a,1),(b,-1)): h='L' if g>0 else 'R'; p.do(q,dur=.14,ease='back',yaw=48*g,hyaw=-10*g,look=(.7*g,0),emo='yell',lean=9,**{h:(26,4,26,'point',0)}); mq(p,q+.02,1); p.jump(q+.02,.12,.34); p.wob(q+.4,D,'hpitch',5,3.4)
    y.do(q+.12,dur=.12,emo='shock',look=(0,0),lift=.0); mq(y,q+.14); y.do(w,dur=.2,look=(-.8,0),hyaw=-12); y.do(w+.55,dur=.2,look=(.8,0),hyaw=12); y.do(w+1.1,dur=.2,look=(0,0),hyaw=0,emo='nervous'); mq(y,w+1.12)
    s.prop(lambda c,t:[(lambda q0:[c.drawPath(limb([(q0[0]+g*(60+30*i),q0[1]-60+60*i),(q0[0]+g*(150+30*i+20*math.sin(t*30+i)),q0[1]-100+92*i)],[3,11]),fill('ffe27a',.95)) for i in range(3)])(bpx(p,'head',(0,0,0))(t)) for p,g in((a,1),(b,-1))] if q<t<q+.75 else None,'top'); s.sfx(q,'whoosh_fast',0); s.sfx(q+.02,'pop',2); s.sfx(q+.05,'pop',2); s.sfx(w+.5,'coo',-10); s.shake(q,7,.25); ap(s,0,-.38,5.6,1.2,1.75); ap(s,q,-.38,5.6,1.28,2.3,dur=.18); ap(s,w,-.38,5.6,1.30,2.6,dur=1.4)
@shot('J04','j04-0.12')
def _(s):   # who called it
    s.plate('gym_blw'); s.cx0=-.4; W0=s.T; D=s.dur; klass(s,('curious','worried'),-.4,5); y=tg(s,(-.38,6.0,0),emo='dry',order=3); a=capt(s,'CR',(-1.05,5.2,0),yaw=58,hyaw=-16,look=(.7,0),emo='angry',order=6); b=capt(s,'CB',(.30,5.2,0),yaw=-58,hyaw=16,look=(-.7,0),emo='angry',order=6); mq(a,-1,1); mq(b,-1,1)
    for i in range(4): p,h=((a,'L'),(b,'R'))[i%2]; t=.15+.45*i; p.do(t,dur=.16,ease='back',lean=14,**{h:(20,-8,26,'point',0)}); p.do(t+.42,dur=.2,lean=4,**{h:(16,-14,22,'open',0)}); p.wob(t,t+.4,'hpitch',6,5); s.sfx(t,'whoosh_soft',-8)
    [y.do(.2+.45*i,dur=.2,look=((-.7 if i%2==0 else .7),-.05),hyaw=(-10 if i%2==0 else 10)) for i in range(5)]; s.sfx(.1,'crowd_murmur',-8); ap(s,0,-.38,5.4,1.30,2.6); ap(s,.03,-.38,5.4,1.32,2.95,dur=D)
@shot('J04b','j04:even-0.16')
def _(s):   # last week
    s.plate('gym_blw'); s.cx0=-.4; W0=s.T; D=s.dur; s.grade(sat=.5); y=tg(s,(-.38,6.2,0),emo='sad',look=(0,-.4),slv=1); a=capt(s,'CR',(-1.75,5.5,0),yaw=-50,look=(-.6,.4),emo='bored',order=6,pose='crossed'); b=capt(s,'CB',(1.0,5.5,0),yaw=50,look=(.6,.4),emo='bored',order=6,pose='crossed'); a.do(.5,dur=.3,look=(.7,0),hyaw=40); a.do(1.05,dur=.25,look=(-.6,.4),hyaw=0); b.do(.7,dur=.3,look=(-.7,0),hyaw=-40); b.do(1.25,dur=.25,look=(.6,.4),hyaw=0); y.do(1.,dur=.3,pose='clasp'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1250,[skc('f4f0ff',0),skc('f4f0ff',0),skc('f4f0ff',.7)],[0,.6,1]))),'screen'); s.fade(0,.2,.7,0,col='ffffff'); s.sfx(0,'timewarp',-6); s.sfx(1.0,'clock_ticks',-6); ap(s,0,-.38,5.8,1.2,2.0); ap(s,.03,-.38,5.8,1.2,2.25,dur=D)
@shot('J05','j05-0.12')
def _(s):   # sigh, toss, point
    s.plate('gym_rev'); s.cx0=1.6; W0=s.T; D=s.dur; g=W0('j05:sighs')-.1; k=W0('j05:tosses')+.1; p=W0('j05:points')-.08; c_=coach(s,(1.6,4.4,0),yaw=-10,emo='worried',look=(-.4,0),order=3); c_.do(-1,dur=.01,R=(12,-14,26,'pinch',0),L=(2,-20,24,'relax',0)); c_.hold(-1,'R',WHI); c_.do(g,dur=.35,sh=6,hpitch=-8,emo='closed',look=(0,.4)); c_.do(g+.4,dur=.5,sh=-3,hpitch=10,lean=5); s.prop(lambda c,t:(lambda q,u:c.drawOval(sk.Rect.MakeLTRB(q[0]-20-90*u-30*u,q[1]+20-22*u,q[0]-20-60*u+30*u,q[1]+20+22*u),fill('ffffff',.55*(1-u))))(bpx(c_,'head',(-10,-12,24))(t),clamp((t-g-.45)/.6)) if g+.45<t<g+1.05 else None,'mid')
    c_.do(k-.25,dur=.2,R=(20,4,6,'pinch',0),emo='dry',look=(-.3,0),hpitch=0,lean=0); c_.do(k,dur=.16,ease='out',R=(34,18,10,'open',0)); c_.hold(k,'R',None); A=lambda:bpx(c_,'wrR',(0,6,4))(k)
    s.prop(lambda c,t:(lambda q,u:(c.save(),c.translate(q[0]-900*u,q[1]-520*u+1000*u*u),c.rotate(-900*u),c.scale(q[2]/100,q[2]/100),whisp(c,1.25),c.restore()))(A(),(t-k)/.9) if k<t<k+1.2 else None,'mid'); s.sfx(g+.4,'sigh_cloth',0); s.sfx(g+.45,'breath',0); s.sfx(k,'whoosh_soft',0); s.sfx(k+.85,'clink',-4); c_.do(k+.5,dur=.3,pose='rest'); c_.do(p,dur=.16,ease='back',R=(2,-2,44,'point',0),emo='determined',look=(0,0),yaw=0,lean=8); c_.do(p,dur=.01,armh=1); c_.do(p,dur=.2,armx=.12); s.sfx(p,'whoosh_fast',2); s.sfx(p+.1,'thump',2); s.shake(p+.08,6,.2); ap(s,0,1.6,4.4,1.26,2.4); ap(s,k-.2,1.75,4.4,1.28,1.9,dur=.4); ap(s,p,1.6,4.4,1.30,2.8,dur=.2)
@shot('J06','j06-0.18')
def _(s):   # you're the one
    W0=s.T; D=s.dur; q=W0("j06:YOU'RE")-.12; h=W0('j06:Today')-.1; y=cu(s,'gym_rev','coach',x=1080,y=1600,ppm=870,blur=3.5,z0=1.06,z1=1.14,cy=.43,yaw=-8,emo='dry',look=(0,0),speaker='COACH'); y.do(.1,dur=.3,L=(24,-6,20,'open',0)); y.do(.75,dur=.3,L=(16,-26,12,'relax',0)); y.do(h,dur=.25,emo='gentle',browd=5); y.do(q,dur=.15,ease='back',R=(0,2,42,'point',0),emo='happy',lean=5); y.do(q,dur=.15,hpitch=-3); s.cam(q,1080/PW,.43,1.34,dur=.22); s.sfx(q,'whoosh_fast',-2); s.sfx(q+.1,'dong_low',-4); s.shake(q+.08,5,.2)
UPS=((4.7,-3.6,2.1,8),(5.4,-4.2,2.8,10),(6.1,-4.8,3.5,11),(6.8,-5.2,4.2,11))
@shot('J07','j07-0.12')
def _(s):   # forty arms
    s.plate('gym_blw'); s.cx0=-.5; W0=s.T; D=s.dur; q=W0('j07:arms')-.1; r=random.Random(8); L=sorted([(Y+r.uniform(-.1,.1),lerp(a,b,(i+.5)/n)+r.uniform(-.1,.1),r.randrange(1,60),r.uniform(0,.35)) for Y,a,b,n in UPS for i in range(n)],reverse=True)
    def f(c,t):
        for Y,X,sd,d in L: x,yy,p=pk(s,X,Y,0); up=t>q+d; h=abs(math.sin((t-q-d)*7+sd))*.16*(1 if up else 0); person(c,x,yy,p,sd,('upR','cheer','up')[sd%3] if up else ('rest','clasp','pockets')[sd%3],('wow','happy','grin')[sd%3] if up else 'curious',yaw=clamp((-.5-X)*10,-40,40),hop=h)
    s.prop(f,'mid'); [s.sfx(q+.06*i,'whoosh_soft',-4) for i in range(6)]; s.sfx(q+.05,'crowd_cheer',0); s.shake(q+.05,6,.4); ap(s,0,-.6,5.5,.95,2.1); ap(s,q-.1,-.6,5.8,1.35,1.42,dur=.35); ap(s,q+.3,-.6,5.8,1.4,1.55,dur=1.2)
@shot('J08','j08-0.12')
def _(s):   # track stars, basketball players, even Chloe
    s.plate('gym_blw',blur=1); s.cx0=-.4; W0=s.T; D=s.dur; b=W0('j08:basketball')-.12; c0=W0('j08:Chloe')-.35; klass(s,('happy','wow','grin'),-.4,11,('up','cheer','upR'),((7.0,-5.2,4.2,10),))
    tr=[mq(s.actor('run1',(-3.4,5.6,0),emo='happy',look=(0,.1),order=4,speaker='R1')),mq(s.actor('viewer',(-2.75,5.9,0),cast=Look(**{**LOOKS['run1'].__dict__,'hair':'2d2433','hairhi':'5a5078','style':'messy','fem':0,'lash':0,'h':1.05}),emo='grin',order=3,speaker='R2'),-1,1)]
    bb=[mq(s.actor('viewer',(-.75,5.6,0),cast=Look(**{**RED.__dict__,'top':'ff8a2a','inner':'ff8a2a','pants':'ff8a2a','h':1.22,'style':'flat','hair':'2d2433','hairhi':'5a5078'}),emo='happy',order=4,speaker='B1')),mq(s.actor('viewer',(.0,5.9,0),cast=Look(**{**BLU.__dict__,'top':'ff8a2a','inner':'ff8a2a','pants':'ff8a2a','h':1.18,'style':'afro','hair':'5a3420','hairhi':'8a5a3a'}),emo='grin',order=3,speaker='B2'),-1,1)]
    ch=mq(s.actor('chloe',(2.0,5.6,0),emo='happy',look=(-.2,0),order=4)); 
    for i,a in enumerate(tr+bb+[ch]): a.do(-1,dur=.01,pose='upR' if i%2==0 else 'cheer'); a.wob(-1,D+1,'hroll',4,2+.3*i); [a.jump(.1*i+.5*j,.14,.36) for j in range(int(D/.5)+1)]
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0]+q[2]*.10,q[1]-q[2]*.05),c.scale(q[2]/100,q[2]/100),c.rotate(t*90),c.drawCircle(0,0,11,stroke(INK,2.8)),c.drawCircle(0,0,11,fill('f08a3c')),c.drawPath(poly([(-11,0),(11,0)],False),stroke(INK,1.2)),c.drawPath(poly([(0,-11),(0,11)],False),stroke(INK,1.2)),[c.drawPath(spline([(g*8,-8),(g*3.6,0),(g*8,8)],False),stroke(INK,1.2)) for g in(-1,1)],c.restore()))(bpx(bb[0],'chest',(20,-6,18))(t)),'mid'); ch.do(c0+.3,dur=.2,emo='shy',look=(-.4,.1)); mq(ch,c0+.32); s.sfx(.05,'crowd_cheer',-6); [s.sfx(.3+.5*i,'thump',-10) for i in range(int(D/.5))]; s.sfx(c0+.1,'whoosh_fast',-6); s.sfx(c0+.4,'coin_ding',-12); ap(s,0,-3.05,5.7,1.35,2.35); ap(s,b-.05,-.35,5.7,1.42,2.35,dur=.3); ap(s,c0,2.0,5.6,1.4,2.7,dur=.3)
MB=(1.15,8.54,.70)
def xlegs(c):
    """crossed legs seen from the front: far leg, near leg, the loose shoe on top"""
    def leg(P,w): 
        q=limb(P,w); c.drawPath(q,stroke(INK,3.2)); c.drawPath(q,fill('3f8fe0'))
    def shoe(x,y,g,r):
        c.save(); c.translate(x,y); c.scale(g,1); c.rotate(r); q=spline([(-7,-4.5),(1,-6.5),(9,-3),(12.5,1.5),(10,5),(-7,5)],True,.18); c.drawPath(q,stroke(INK,3.2)); c.drawPath(q,fill('ffffff')); c.save(); c.clipPath(q,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-12,2.2,16,8),fill('ffc23d')); c.restore(); c.restore()
    c.drawOval(sk.Rect.MakeLTRB(-46,-2,46,7),sk.Paint(Color=skc('1b1240',.28),AntiAlias=True,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,2.5)))
    leg([(10,-17),(30,-14),(36,-8),(22,-4),(-14,-3)],[8,8.5,8,6.5,5.5]); shoe(-19,-4,-1,-4); leg([(-10,-17),(-30,-14),(-36,-8),(-22,-5),(4,-6)],[8,8.5,8,6.5,5.5]); shoe(11,-8,1,-10)
def bleachM(s,busy=1,**k):
    """Maya on the second bleacher row, legs crossed, one shoe in her hands"""
    d=dict(yaw=-6,emo='gentle',look=(-.1,-.8),order=1); d.update(k); m=s.actor('maya',MB,sit=.12,sitting=1,**d); m.do(-1,dur=.01,seat=.12,fwd=6,fside=2,fpit=20,flift=5,lean=8,R=(-1,-24,30,'pinch',0),L=(-1,-23,29,'pinch',0)); mq(m); at3(s,MB[0],MB[1]-.12,MB[2],lambda c,t:xlegs(c),'mid'); return m
@shot('J09b','j09-0.12')
def _(s):   # her eyes
    W0=s.T; D=s.dur; y=cu(s,'gym_rev','tum',x=1130,y=1600,ppm=880,blur=4,z0=1.08,z1=1.18,cy=.43,yaw=-10,emo='curious',gl=1,look=(0,0)); y.do(.1,dur=.25,look=(-.6,0)); y.do(.45,dur=.3,look=(.2,.45),hyaw=10,hpitch=-4); s.sfx(.1,'crowd_cheer',-10)
@shot('J09','j09:past-0.20')
def _(s):   # past all of them
    s.plate('gym_blw'); s.cx0=0; W0=s.T; D=s.dur; q=.25; e=W0('j09:back')-.1; m=bleachM(s); r=random.Random(4); L=sorted([(Y+r.uniform(-.1,.1),lerp(a,b,(i+.5)/n),r.randrange(1,60)) for Y,a,b,n in((5.0,-3.4,.0,5),(5.0,2.2,3.2,2),(5.9,-4.3,.2,6),(5.9,2.1,3.7,3),(6.7,-4.9,.2,7),(6.7,2.2,4.2,3)) for i in range(n)],reverse=True)
    s.prop(lambda c,t:[(lambda P:person(c,*P,sd,('upR','cheer','up')[sd%3],('wow','happy','grin')[sd%3],yaw=10,hop=abs(math.sin(t*6+sd))*.12))(pk(s,X,Y,0)) for Y,X,sd in L],'mid'); s.sfx(.05,'crowd_cheer',-6); s.sfx(e,'magic_shimmer',-8); s.prop(lambda c,t:(lambda q0,u:c.drawRect(sk.Rect.MakeWH(PW,PH),sk.Paint(Shader=sk.GradientShader.MakeRadial((q0[0],q0[1]),900,[skc('1b1240',0),skc('1b1240',0),skc('1b1240',.5*u)],[0,.24,1]))))(pk(s,MB[0],MB[1],1.25),smooth((t-e)/.6)),'top'); ap(s,0,-1.6,5.6,1.3,1.6); ap(s,.03,-1.0,5.8,1.35,1.6,dur=q); ap(s,q,1.1,8.3,1.35,3.2,dur=D-q-.2)
@shot('J10','j10-0.12')
def _(s):   # the shoelace
    s.plate('gym_bl'); s.cx0=1; W0=s.T; D=s.dur; q=W0('j10:tying')-.1; m=bleachM(s,yaw=-4); m.wob(0,D+1,'hroll',3,.7); [m.do(q+.5*i,dur=.22,R=(6,-18,30,'pinch',0),L=(6,-17,29,'pinch',0)) or m.do(q+.5*i+.26,dur=.2,R=(-1,-24,30,'pinch',0),L=(-1,-23,29,'pinch',0)) for i in range(4)]
    def lace(c,t):
        a=bpx(m,'wrR',(2,1,5))(t); b=bpx(m,'wrL',(2,1,5))(t); k=a[2]/100; S=pk(s,MB[0]+.12,MB[1]-.12,MB[2]+.12); x,yy=S[0],S[1]
        for g,h in((-1,a),(1,b)): p=spline([(x,yy),(lerp(x,h[0],.5)+g*2*k,lerp(yy,h[1],.5)-2*k),(h[0],h[1]),(lerp(x,h[0],.5)+g*5*k,lerp(yy,h[1],.5)+3*k)],True,.16); c.drawPath(p,stroke(INK,3.4*k)); c.drawPath(p,stroke('ffe05a',1.7*k))
        c.drawCircle(x,yy,1.8*k,stroke(INK,2*k)); c.drawCircle(x,yy,1.8*k,fill('ffe05a'))
    s.prop(lace,'mid'); at3(s,.42,8.4,.68,lambda c,t:totep(c,.95),'mid'); [s.sfx(q+.5*i,'sigh_cloth',-10) for i in range(4)]; ap(s,0,1.0,8.4,1.25,1.5); ap(s,.03,1.05,8.4,1.17,2.35,dur=D*.8)
@shot('J11','j11-0.30')
def _(s):   # smile, point
    W0=s.T; D=s.dur; q=W0('j11:point')-.1; s.plate('gym_rev',blur=2); s.cx0=1.6; r=random.Random(2); y=tg(s,(1.6,4.7,0),yaw=-6,emo='gentle',look=(.1,.3)); [mq(idle(s.actor('viewer',(X,Y,0),cast=crowd_look(sd),emo='curious',look=(-.5 if X<1.6 else .5,.0),yaw=20 if X>1.6 else -20,order=1,speaker=f'ST{sd}',pose='upR' if sd%2 else 'cheer'),i,D)) for i,(X,Y,sd) in enumerate(((3.1,3.7,6),(2.45,2.2,19),(.75,3.2,28),(.05,3.8,51)))]; y.do(W0('j11:smile')-.1,dur=.35,emo='happy',hroll=4); mq(y,W0('j11:smile')-.08); y.do(q,dur=.22,ease='back',R=(6,10,40,'point',0),lean=5); s.sfx(q,'whoosh_soft',2); s.sfx(q+.12,'coin_ding',-8); ap(s,0,1.6,4.6,1.25,2.1); ap(s,.03,1.6,4.6,1.32,2.75,dur=D)
@shot('J12','j12-0.20')
def _(s):   # I pick Maya
    W0=s.T; D=s.dur; y=cu(s,'gym_rev','tum',x=1130,y=1600,ppm=880,blur=4,z0=1.10,z1=1.18,cy=.43,yaw=-8,emo='happy',gl=1,look=(.1,.25)); y.do(-1,dur=.01,R=(6,8,40,'point',0)); y.do(.1,dur=.5,hroll=5)
@shot('J13','j12.end+0.12')
def _(s):   # me?
    s.plate('gym_bl'); s.cx0=1; D=s.dur; m=bleachM(s,yaw=-4); at3(s,.42,8.4,.68,lambda c,t:totep(c,.95),'mid'); m.do(.12,dur=.2,look=(0,.1),emo='shock',hpitch=-3); mq(m,.14); m.do(.45,dur=.25,R=(-14,-10,18,'point',180),L=(6,-22,26,'relax',0)); m.do(1.0,dur=.25,emo='grin',hroll=-4); mq(m,1.02,1); m.do(1.15,dur=.22,ease='back',pose='up',lean=0); m.wob(1.2,D+1,'bob',1.6,3.4); s.prop(lambda c,t:[PR.sparkle(c,*(lambda b:b[:2])(bpx(m,'head',(x,y_,0))(t)),70*math.sin(math.pi*clamp((t-1.2-d)/.6)),1,'ffffff') for x,y_,d in((-34,26,0),(36,20,.2),(-40,-4,.4))],'mid'); s.sfx(.12,'pop',-2); s.sfx(1.15,'crowd_cheer',-4); s.sfx(1.2,'coin_ding',-8); ap(s,0,1.1,8.4,1.35,2.6); ap(s,.03,1.1,8.4,1.38,2.35,dur=D); s.fade(D-.75,D-.05,0,1,col='1b1240')
