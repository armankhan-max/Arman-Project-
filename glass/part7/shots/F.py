import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
@shot('F01','f01-0.12')
def _(s):   # a nod, a hand
    s.plate('court_mid',fg=False); s.cx0=1; W0=s.T; D=s.dur; q=W0('f01:pull')-.1; k=ksit(s,(1.55,1.5,0),emo='sad',look=(-.4,-.4)); k.do(-1,dur=.01,R=(-10,-16,22,'relax',0),L=(-8,-20,22,'relax',0),lean=-4); y=tq(s,(.45,1.25,0),yaw=48,hyaw=-14,emo='gentle',look=(.6,-.3),order=6); y.do(-1,dur=.01,lean=12,crouch=.34); H=lambda t:k.bone('chest',t,(-24,4,26)); y.touch(-1,'R',H,.01,'open')
    k.do(.35,dur=.35,hpitch=14); k.do(.75,dur=.35,hpitch=0,look=(-.6,.3)); M=lambda t,dx=0:(lambda a,b:('px',(a[1]+b[1])/2+dx,(a[2]+b[2])/2+10,24))(y.bone('chest',t,(0,0,20)),k.bone('chest',t,(0,0,20))); k.touch(1.25,'R',lambda t:M(t,16),.4,'grip'); y.touch(1.3,'R',lambda t:M(t,-14),.35,'grip'); y.touch(q+1.3,'R',None,.5); k.touch(q+1.3,'R',None,.5); y.do(q+1.3,dur=.3,pose='rest'); k.do(q-.05,dur=.2,lean=10,fRf=-8,fLf=-8); k.do(q,dur=.75,ease='smooth',sitting=0,seat=.80,at=(1.35,1.5,0)); k.do(q+.55,dur=.3,lean=3,fRf=0,fLf=0,fwd=0); y.do(q-.05,dur=.6,ease='smooth',lean=-4,crouch=0); y.do(q+.7,dur=.3,lean=2); k.do(q+.8,dur=.3,look=(-.6,-.1),emo='worried'); mq(k,q+.82); y.do(q+.7,dur=.3,look=(.6,.15)); k.wob(q+.7,D+1,'sway',2,1.2); s.sfx(.4,'breath',-6); s.sfx(1.35,'catch',0); s.sfx(q,'sigh_cloth',4); s.sfx(q+.5,'thump',-6); ap(s,0,1.05,1.4,.92,2.9); ap(s,1.0,.98,1.4,.90,2.5,dur=.7); ap(s,q,.95,1.4,1.15,2.1,dur=.8)
@shot('F02','f02-0.12')
def _(s):   # limping home
    s.plate('court_ga'); s.cx0=0; W0=s.T; D=s.dur; S_=[('kira',.0,0),('j1',-.78,-.35),('j2',.80,-.25),('j3',-1.45,.35),('j4',1.55,.30)]
    for i,(n,x,dy) in enumerate(S_):
        f=dict(yaw=180,emo='hurt',look=(0,-.3)); a=kiraf(s,(x,3.3+dy,0),**f) if n=='kira' else (J4(s,(x,3.3+dy,0),**f) if n=='j4' else jj(s,n,(x,3.3+dy,0),**f)); a.walk(-.3,D+1.6,(x*.72,6.9+dy,0),stride=.34); a.wob(-.2,D+1.6,'sway',5,1.55,i); a.wob(-.2,D+1.6,'hroll',6,1.55,i+.6); a.do(-1,dur=.01,lean=8)
        if n in('j2','j3'): a.do(-1,dur=.01,R=(12,-8,-14,'open',0))
        if n=='j4': [at3(s,(lambda t,a=a,dx=dx:a.pos.at(t)[0]+dx),(lambda t,a=a:a.pos.at(t)[1]),(lambda t,z=z:z),lambda c,t,r=r:(c.rotate(r),leafp(c,.8,'6fbf4a')),'mid') for dx,z,r in((-.15,1.62,20),(.14,1.35,-50),(.05,1.05,100))]
    leaves(s,8,9,.8); [s.sfx(.2+.62*i,'footsteps_walk',-8) for i in range(2)]; s.sfx(.3,'metalcreak',-14); s.sfx(1.,'coo',-12); ap(s,0,0,4,1.05,1.75); ap(s,.03,0,5,1.25,1.5,dur=D)
@shot('F03','f03-0.10')
def _(s):   # just too late
    s.plate('court_main'); s.cx0=-7.6; W0=s.T; D=s.dur; q=W0('f03:two')-.1; o=.12
    s.prop(lambda c,t:(lambda P_:(c.drawPath(poly(P_),sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([P_[1],P_[0]],[skc('f3d9a8'),skc('8a7a9a')]))),c.drawPath(poly([s.project(-8.7,10.3,.01),s.project(-6.5,10.3,.01),s.project(-6.5,10.3,.35),s.project(-8.7,10.3,.35)]),fill('6f8f8a',.8))))([s.project(-7.6-1.14,10.25,.0),s.project(-7.6-1.14,10.25,2.42),s.project(-7.6+1.14,10.25,2.42),s.project(-7.6+1.14,10.25,.0)]) if t>o else None,'back')
    for g in(-1,1): swing(s,'court_main',(-7.6+g*1.13,10.2),(-7.6+g*.03,10.2),2.36,lambda t,g=g:-g*100*smooth((t-o)/.3),'back','1f6f6a')
    s.prop(lambda c,t:c.drawPath(poly([s.project(-7.6-1.12,10.21,.01),s.project(-7.6-1.12,10.21,2.38),s.project(-7.6+1.12,10.21,2.38),s.project(-7.6+1.12,10.21,.01)]),fill('3a2f55')) if t>o else None,'back') if 0 else None
    pr=s.actor('coach',(-7.6,9.9,0),cast=PRN,yaw=0,emo='shock',look=(0,0),order=5,speaker='PRIN'); mq(pr); of=[s.actor('viewer',(-7.6+g*.45,10.05,0),cast=OFC(i),yaw=0,emo='determined',look=(0,0),order=3,speaker=f'OF{i}') for i,g in enumerate((-1,1))]; pr.walk(.25,D-.35,(-7.6,8.0,0),run=True,turn=0); [a.walk(.35+.1*i,D-.25,(-7.6+g*.95,8.35,0),run=True,turn=0) for i,(a,g) in enumerate(zip(of,(-1,1)))]; e=D-1.0; pr.do(e,dur=.2,look=(-.8,.1)); pr.do(e+.45,dur=.2,look=(.8,.1),emo='worried'); mq(pr,e+.47); [a.do(e+.1,dur=.25,look=(.8*g,.1),emo='curious') for a,g in zip(of,(1,-1))]; s.sfx(.05,'doors_swing',2); s.sfx(.3,'footsteps_run',4); s.sfx(D-.45,'shoe_squeak',-4); s.sfx(D-.3,'shoe_squeak',-6); ap(s,0,-7.6,9.5,1.3,1.75); ap(s,.03,-7.6,8.5,1.25,1.5,dur=D)
@shot('F04','f04-0.10')
def _(s):   # three hundred
    s.plate('court_wide',fg=False); s.cx0=1.2; W0=s.T; D=s.dur; q=W0('f04:pin-drop')-.15; crowdrow(s,((4.9,-5.6,8.2,19),(4.2,-5.4,7.8,17),(3.5,-5.0,7.2,15),(2.9,-4.6,6.8,13)),emo=('shock','wow','curious','worried'),pose=('rest','clasp','rest','hidemouth','pockets'),X0=1.2,seed=5); y=s.actor('tum',(1.2,1.0,0),yaw=10,emo='bored',look=(0,0),gl=1,order=6); y.do(.8,dur=.35,look=(-.7,.05),hyaw=-18); y.do(1.9,dur=.35,look=(.7,.05),hyaw=18); y.do(q,dur=.3,look=(0,0),hyaw=0); s.sfx(.05,'wind_soft',2); s.sfx(q+.25,'clink',-10); s.sfx(1.2,'coo',-8); leaves(s,6,12,.5); ap(s,0,1.2,1.6,1.2,2.4); ap(s,.03,1.2,2.4,1.45,1.02,dur=1.9,ease='smooth'); ap(s,q-.1,1.2,2.0,1.35,1.25,dur=1.6)
def plow(s,a,t,up=0):
    """phone held up, then lowered"""
    a.hold(-1,'R',phonep(1.45,True,lambda:1)); a.do(-1,dur=.01,R=(17,13,24,'grip',0)); a.do(t,dur=.6,ease='smooth',R=(5,-30,12,'grip',0))
@shot('F05','f05-0.12')
def _(s):   # not one phone
    s.plate('court_mid',blur=2,fg=False); s.cx0=.8; W0=s.T; D=s.dur; q=W0('f05:not')-.2; e=W0('f05:laugh')-.2; A=[]
    for i,(X,Y,yw,sd) in enumerate(((-1.55,1.7,14,3),(-.65,2.2,8,14),(.25,1.6,4,27),(1.15,2.15,-4,41),(2.05,1.65,-8,9),(2.95,2.2,-14,33))): a=s.actor('viewer',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo='shock',look=(.0,.05),speaker=f'ST{i}',order=3 if Y<2 else 2,seed=i+2); mq(a); plow(s,a,q+.22*i); a.do(q+.22*i+.3,dur=.3,emo=('worried','curious','neutral')[i%3]); mq(a,q+.22*i+.32); idle(a,i,D); a.do(e,dur=.3,look=(0,-.3 if i%2 else .1)); s.sfx(q+.22*i,'sigh_cloth',-8); s.sfx(q+.22*i+.35,'pop',-14)
    ap(s,0,-1.0,1.9,1.35,2.3); ap(s,.03,2.2,1.9,1.30,2.3,dur=D-1.4,ease='smooth'); ap(s,D-1.35,.7,1.9,1.2,1.5,dur=1.0)
@shot('F06','f06-0.12')
def _(s):   # past Chloe, past Sienna
    s.plate('court_wide',fg=False); s.cx0=2; W0=s.T; D=s.dur; c1=W0('f06:Chloe')-.1; c2=W0('f06:Sienna')-.1; c_=chh(s,(-.5,2.0,0),yaw=-30,emo='worried',look=(-.7,0),order=2,pose='hug',mopen=0); n=s.actor('sienna',(1.45,2.0,0),yaw=-30,emo='worried',look=(-.7,0),order=2,pose='clasp',mopen=0); r=bree(s,(2.35,2.35,0),yaw=-30,emo='worried',look=(-.7,0),order=1,mopen=0); y=s.actor('tum',(-2.7,1.05,0),yaw=70,emo='bored',look=(.4,0),gl=1,order=6); y.walk(-.2,D+.35,(3.1,1.05,0)); 
    for a,t in((c_,c1),(n,c2),(r,c2+.3)): a.do(t-.45,dur=.3,look=(0,-.1),yaw=0); a.do(t+.35,dur=.4,look=(.7,0),yaw=26); a.do(t-.1,dur=.2,crouch=.05,lean=-6,emo='nervous'); mq(a,t-.08)
    crowdrow(s,((4.6,-5.2,8.2,16),(3.9,-5.0,7.8,14)),emo=('shock','curious','worried'),pose=('rest','clasp','pockets'),X0=1.6,seed=9); [s.sfx(.1+.5*i,'footsteps_walk',-6) for i in range(int(D/1.1))]; leaves(s,6,7,.7); ap(s,0,-1.7,1.4,1.15,1.75); ap(s,.03,2.4,1.4,1.15,1.75,dur=D,ease='lin')
OY,OM=(4.0,1.15,0),(5.15,1.45,0)
def oakduo(s,lv='full',**k):
    s.plate('court_r',fg=False); s.cx0=4.4; y=tq(s,OY,yaw=46,hyaw=-12,look=(.6,.05),emo=k.pop('yemo','gentle'),order=5); d=dict(yaw=-34,hyaw=6,emo='smug',look=(-.5,.05),order=4); d.update(k); m=s.actor('maya',OM,**d); m.do(-1,dur=.01,L=(4,-12,30,'grip',0)); mq(m); return y,m
@shot('F07','f06:oak-0.16')
def _(s):   # hand out
    W0=s.T; D=s.dur; q=W0('f06:hold')-.1; f=W0('f07')-.05; s.plate('court_r',fg=False); s.cx0=4.4; m=s.actor('maya',OM,yaw=-34,hyaw=6,emo='happy',look=(-.6,.05),order=4); mq(m); m.do(-1,dur=.01,R=(4,-10,30,'grip',0)); m.hold(-1,'R',cupprop(1.05)); y=s.actor('tum',(2.75,1.15,0),yaw=70,emo='bored',look=(.5,0),gl=1,order=5); y.walk(-.2,q+.25,OY,turn=46); y.do(q+.1,dur=.3,hyaw=-12,emo='gentle'); y.do(q+.3,dur=.35,ease='back',L=(36,-2,20,'open',0)); y.do(f+1.2,dur=.3,hroll=5); m.do(f+.9,dur=.3,look=(-.2,-.7),emo='shock'); mq(m,f+.92); m.do(f+1.8,dur=.3,look=(-.5,.05),emo='nervous'); mq(m,f+1.82); [s.sfx(.05+.5*i,'footsteps_walk',-6) for i in range(2)]; s.sfx(q+.35,'sigh_cloth',-2); s.sfx(f+1.,'gulp',-2); leaves(s,5,6,.5); ap(s,0,3.8,1.3,1.18,1.9); ap(s,.03,4.4,1.3,1.18,2.15,dur=q+.4); ap(s,f+.3,4.5,1.3,1.24,2.7,dur=1.6)
@shot('F08','f08-0.14')
def _(s):   # the cup
    s.plate('court_r',fg=False); s.cx0=4.4; W0=s.T; D=s.dur; g=W0('f08:cup')-.25; m=s.actor('maya',OM,yaw=-34,hyaw=6,emo='nervous',look=(-.4,-.1),order=4); mq(m); y=tq(s,OY,yaw=46,hyaw=-12,look=(.6,-.1),emo='gentle',order=5); y.do(-1,dur=.01,L=(36,-2,20,'open',0)); m.do(-1,dur=.01,R=(4,-10,30,'grip',0)); m.hold(-1,'R',cupprop(1.05)); m.hold(g,'R',None); m.touch(g-.45,'R',lambda t:y.bone('wrL',t,(4,8,4)),.45,'grip'); m.touch(g+.15,'R',None,.4); m.do(g+.15,dur=.3,pose='clasp'); y.do(g,dur=.1,L=(35,-2,20,'grip',0)); y.hold(g,'L',cupprop(1.05)); y.do(g+.35,dur=.4,ease='smooth',L=(20,4,26,'grip',0),look=(.4,-.5)); m.do(g+.3,dur=.3,look=(-.1,.8),emo='shy'); mq(m,g+.32); s.sfx(g,'clink',0); s.sfx(g-.4,'sigh_cloth',-4); ap(s,0,4.5,1.3,1.22,2.5); ap(s,g,4.45,1.3,1.22,3.0,dur=.5)
@shot('F08b','f08:completely-0.16')
def _(s):   # three ice cubes
    s.plate('court_cu',fg=False,blur=2); W0=s.T; D=s.dur; q=W0('f08:three')-.1
    def f(c,t):
        c.save(); c.translate(1000,860); c.rotate(4*math.sin(t*3.2)*math.exp(-.4*t)+2*math.sin(t*1.5)); cupe(c,30,0,t); c.restore(); bighand(c,CL,1118+5*math.sin(t*1.7),318,17,140,'pinch',side='R',sleeve='a9b0c4')
        for i,x in enumerate((-86,-22,42)): g=limb([(1010+x+120,560+i*2),(1010+x+20,600),(1010+x-10,650)],[30,31,27]) if 0 else None
        u=(t*1.0)%1.6
        if u<.7: c.drawPath(limb([(1000,880),(1000,886+260*u*u)],[2,7]),fill('8fd3f4'))
        [PR.sparkle(c,1000+x,860-y,70*math.sin(math.pi*clamp((t-q-.22*i)/.5)),1,'ffffff') for i,(x,y) in enumerate(((-62,75),(55,68),(0,170)))]
    s.prop(f,'screen'); [s.sfx(q+.22*i,'clink',-4) for i in range(3)]; s.sfx(q+.9,'drip1',0); s.sfx(.2,'clink',-8); s.sfx(D-.35,'drip2',0); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.5,1.12,dur=D)
@shot('F09','f09-0.14')
def _(s):   # where's my tea
    s.plate('court_r',fg=False); s.cx0=4.4; W0=s.T; D=s.dur; m=s.actor('maya',OM,yaw=-20,hyaw=0,emo='shy',look=(.6,.8),order=4,pose='clasp'); mq(m); y=tq(s,OY,yaw=40,hyaw=-12,look=(.4,-.5),emo='dry',order=5); y.do(-1,dur=.01,L=(20,2,26,'grip',0)); y.hold(-1,'L',cupprop(1.05)); y.do(.55,dur=.25,look=(.6,.1),browd=5); y.wob(1.0,1.7,'hroll',4,3); m.wob(.2,D,'sway',2,1.4); s.sfx(D-.4,'coo',-8); ap(s,0,4.4,1.3,1.24,2.6); ap(s,.03,4.28,1.3,1.26,3.0,dur=D)
@shot('F10','f10-0.14')
def _(s):   # twenty seconds
    s.plate('court_r',fg=False); s.cx0=4.4; W0=s.T; D=s.dur; q=W0('f10:twenty')-.1; h=W0('f10:thirsty')-.2; m=s.actor('maya',OM,yaw=-24,hyaw=4,emo='worried',look=(-.5,.1),order=5); m.do(-1,dur=.01,pose='clasp'); m.do(0,dur=.2,R=(24,4,20,'open',0),L=(24,4,20,'open',0),lean=6); m.do(q,dur=.2,R=(10,-6,34,'point',0),L=(20,-22,8,'fist',0),emo='determined'); m.wob(q,q+.8,'hpitch',7,4); m.do(h-.7,dur=.2,pose='self',emo='worried'); m.do(h+.1,dur=.3,R=(22,2,18,'open',0),L=(22,2,18,'open',0),sh=8,emo='shy'); y=tq(s,OY,yaw=40,hyaw=-12,look=(.6,.1),emo='dry',order=4); y.do(-1,dur=.01,L=(20,2,26,'grip',0)); y.hold(-1,'L',cupprop(1.05)); y.do(h+.6,dur=.3,emo='smug',hroll=6); mq(y,h+.62); s.sfx(.02,'whoosh_soft',-4); s.sfx(D-.75,'slurp',-4); ap(s,0,4.7,1.3,1.24,2.5); ap(s,.03,4.75,1.3,1.26,2.85,dur=D-.9); ap(s,D-.8,4.5,1.3,1.18,2.1,dur=.5)
