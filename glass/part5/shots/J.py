import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
def bagd(s): at3(s,3.72,.62,0,lambda c,t:groundbag(c,1.12),'mid'); crackg(s,3.72,.62,-1,4,70)
def mtea(m): m.do(-1,dur=.01,R=(4,-12,32,'grip',0)); m.hold(-1,'R',teaprop(1.)); return m
def tq(s,**k): d=dict(yaw=-46,hyaw=14,emo='bored',look=(-.6,.05),order=5,pack=0); d.update(k); return ty(s,(4.25,.85,0),**d)
@shot('J01','j01-0.14')
def _(s):   # a hand on your sleeve
    s.plate('court_r',fg=False); s.cx0=4; W0=s.T; D=s.dur; g=W0('j01:grabs')+.02; bagd(s); y=tq(s,yaw=-34,hyaw=10); y.do(.1,dur=g,at=(4.17,.85,0)); m=mtea(s.actor('maya',(5.25,1.15,0),yaw=-50,emo='worried',look='tum',order=6)); m.do(0,dur=.3,at=(4.98,1.02,0),lean=9); m.touch(g-.15,'L',lambda t:y.bone('elL',t,(2,-3,6)),.18,'grip'); m.do(g+.05,dur=.15,lean=-5,emo='scared'); y.do(g+.05,dur=.15,lean=2); y.do(g+.55,dur=.4,yaw=-8,hyaw=16,look=(.5,.05),emo='curious'); m.wob(g+.8,D,'hyaw',10,1.6); m.do(g+1.5,dur=.3,look=(-.9,.15)); y.do(g+1.7,dur=.4,look=(-.8,.1)); y.do(g+2.5,dur=.35,look=(.5,.05),emo='gentle'); m.do(g+2.6,dur=.3,look='tum'); s.sfx(g,'sigh_cloth',2); s.sfx(g+1.2,'wind_soft',-6); leaves(s,6,12); ap(s,0,4.4,1,1.1,1.9); ap(s,g+.1,4.6,1,1.12,2.4,dur=.8); ap(s,g+1.2,4.6,1,1.14,2.6,dur=D-g-1.2)
@shot('J02','j02-0.14')
def _(s):   # are you crazy
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('j02:crazy')-.05; y=s.actor('tum',px=(690,1650),ppm=860,yaw=30,emo='bored',gl=1,look=(.6,0),order=2); m=s.actor('maya',px=(1390,1610),ppm=880,yaw=-22,emo='scared',look=(-.5,.05),order=3); m.touch(-1,'R',lambda t:y.bone('elL',t,(4,2,8)),.01,'grip'); m.do(0,dur=.12,lean=9); m.do(q,dur=.12,emo='yell',lean=13); y.wob(0,.7,'sway',1.5,6); s.sfx(0,'sigh_cloth',0); s.cam(0,.54,.42,1.16); s.cam(.02,.57,.42,1.4,dur=D)
@shot('J03','j03-0.12')
def _(s):   # squint
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; a=W0('j03:turns')-.2; q=W0('j03:squints')-.1; b=W0('j03:bursts')-.05; k,c_=hoist(s); k.do(a,dur=.4,yaw=34,hyaw=0,look=(.7,0),emo='angry'); k.touch(q-.35,'L',lambda t:k.bone('head',t,(20,1,16)),.25,'pinch'); k.do(q-.05,dur=.25,gly=0); k.touch(q+.25,'L',None,.3); k.do(q+.2,dur=.3,lean=2,hpitch=4,emo='suspicious',yaw=22,hyaw=8); y=tq(s); k.do(b,dur=.15,emo='laugh',lean=-10); k.do(b,dur=.05,mopen=0,teeth=1); k.laugh(b,D+1,1.2); c_.do(b,dur=.2,emo='shock',mopen=0,look=(-.4,0)); c_.wob(b,D+1,'sway',1.5,5); bagd(s); s.sfx(q-.1,'sigh_cloth',-6); s.sfx(q+.2,'dong_low',-6); s.sfx(b,'crowd_laugh',-8); ap(s,0,2.6,1.3,1.2,1.6); ap(s,q-.35,1.75,1.3,1.45,2.9,dur=.5); ap(s,b,1.85,1.3,1.35,2.2,dur=.3)
@shot('J04','j04-0.14')
def _(s):   # smoothie girl
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0("j04:it's")-.1; k=s.actor('kira',px=(1010,1700),ppm=880,yaw=22,emo='laugh',look=(.4,0),smear=0,gl=1,gly=0,order=4); k.do(0,dur=.15,lean=-6); k.do(1.0,dur=.2,look=(.4,0)); k.do(q,dur=.2,lean=9,yaw=26); k.wob(q,D,'hroll',4,2.4); k.touch(q-.05,'L',lambda t:('px',1560+14*math.sin(t*12),940,60),.2,'point'); k.laugh(1.35,q,.8); s.sfx(q,'pop',-4); s.cam(0,.49,.42,1.18); s.cam(.02,.5,.42,1.34,dur=D)
@shot('J05','j05-0.24')
def _(s):   # gravity
    s.plate('court_r',fg=False); s.cx0=2.4; W0=s.T; D=s.dur; d=W0('j05:drops')+.05; k=kiraf(s,KX,yaw=40,hyaw=-6,gly=0,emo='laugh',look=(.6,0),order=5); k.do(-1,dur=.01,mopen=0,teeth=1); c_=chh(s,CXX,yaw=10,sit=.10,sitting=0,emo='worried',look=(-.4,.1),order=3,lift=.26,pose='mid',mopen=0); k.touch(-1,'R',lambda t:c_.bone('neck',t,(0,-9,14)),.01,'fist'); [c_.wob(-1,d,q_,20,2.1,ph) for q_,ph in(('fRf',0),('fLf',3.1))]; k.laugh(0,D+1,1.3); c_.wob(0,d,'sway',1.8,5.2); k.touch(d,'R',None,.25); k.do(d+.05,dur=.35,pose='tummy',lean=24,emo='laugh'); k.do(d+.05,dur=.05,mopen=0,teeth=1); h=d+.24
    c_.do(d,dur=.05,emo='shock',mopen=0); c_.do(d,dur=.24,ease='in',lift=0,pose='up'); floorsit(c_,h); c_.do(h,dur=.1,emo='closed',lean=10); c_.do(h+.2,dur=.3,emo='hurt',lean=-3,R=(20,-32,4,'open',0),L=(20,-32,4,'open',0)); s.prop(lambda c,t:dust(c,*pk(s,CXX[0],1.45,.05)[:2],t-h,80,12,'b8e08a') if t>h else None,'mid'); y=tq(s); bagd(s); s.sfx(.2,'crowd_laugh',-10); s.sfx(d,'pop',-4); s.sfx(h,'thump',4); s.shake(h,9,.25); ap(s,0,2.0,1.4,1.3,2.1); ap(s,d-.2,2.1,1.4,1.0,1.8,dur=.4)
def pinkjar(c): pass
@shot('J06','j06-0.12')
def _(s):   # the story, as told by Kira
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; g=W0('j06:smeared')-.05; q=W0('j06:kiwi')if 0 else W0('j06:strawberry-kiwi'); y=ty(s,(5.05,2.1,0),yaw=-44,hyaw=8,emo='scared',look=(-.5,.1),order=3); k=s.actor('kira',(3.85,2.1,0),yaw=40,emo='curious',look=(.6,0),smear=0,smw=1.3,order=2,gl=0); y.hold(-1,'R',smoothie(1.15)); y.do(-1,dur=.01,R=(4,-8,30,'grip',0)); y.do(g-.6,dur=.35,at=(4.72,2.02,0),lean=12); y.touch(g-.15,'R',lambda t:k.bone('chest',t,(8+4*math.sin(t*6),-2-9*smooth((t-g)/1.1),17)),.2,'grip'); k.do(g,dur=.12,emo='shock',lean=-8,mopen=0,pose='mid'); k.do(g,dur=.8,smear=1); y.touch(g+1.6,'R',None,.3); y.do(g+1.6,dur=.3,emo='scared',lean=-4); k.do(g+1.3,dur=.4,look=(.1,-.9),hpitch=10); splashes(s,[(g+.02+.18*i,lambda t:bpx(k,'chest',(6,-4,18))(t),.8) for i in range(4)],'mid','ff8fb4') if 0 else None
    def drops(c,t):
        for i in range(12):
            u=(t-g-.05*i)/.6
            if 0<u<1: b=bpx(k,'chest',(6,-4,18))(g); a=i*2.4; c.drawCircle(b[0]+230*u*math.cos(a),b[1]+160*u*math.sin(a)-120*u+420*u*u,(13-6*u),stroke(INK,4)); c.drawCircle(b[0]+230*u*math.cos(a),b[1]+160*u*math.sin(a)-120*u+420*u*u,(13-6*u),fill('ff8fb4' if i%3 else '9ed86a'))
    s.prop(drops,'mid'); s.grade(sat=.9,sepia=.12); dream(s,.6); s.sfx(0,'timewarp',-8); s.sfx(g,'splat',4); s.sfx(g+.3,'splash',-4); s.sfx(g+.05,'crowd_gasp',-8); ap(s,0,4.4,2.1,1.2,1.75); ap(s,g,4.25,2.1,1.2,2.3,dur=.5); ap(s,g+1.4,4.3,2.1,1.2,2.0,dur=1)
@shot('J07','j07-0.12')
def _(s):   # like a baby (allegedly)
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; y=s.actor('tum',(4.95,1.95,0),yaw=8,sit=.10,sitting=1,emo='cry',gl=1,look=(0,.2),order=3); floorsit(y); y.do(-1,dur=.01,R=(22,-24,10,'fist',0),L=(22,-24,10,'fist',0)); y.wob(0,D,'hroll',9,2.6); y.sob(0,D+1,1.6); y.wob(0,D,'Ry',6,3); y.wob(0,D,'Ly',6,3,3.1); y.do(0,dur=.01,mopen=0)
    def f(c,t):
        for g in(-1,1):
            b=bpx(y,'head',(g*9,1,20))(t); 
            for i in range(9): u=(t*1.5+i/9)%1; x=b[0]+g*240*u; yy=b[1]-230*u+430*u*u; r=17*(1-.4*u); c.drawCircle(x,yy,r,stroke(INK,4)); c.drawCircle(x,yy,r,fill('8fd3ff')); c.drawCircle(x-r*.3,yy-r*.3,r*.3,fill('ffffff'))
    s.prop(f,'mid'); j=[s.actor(n,(x,2.5,0),yaw=yw,emo='laugh',look=(0,-.2),speaker=n.upper(),order=1) for n,x,yw in(('j1',3.6,40),('j2',6.2,-40))]; [(a.do(-1,dur=.01,mopen=0,teeth=1),a.laugh(0,D+1,1.)) for a in j]; s.grade(sat=.9,sepia=.12); dream(s,.6); s.sfx(.05,'drip1',-2); s.sfx(.3,'crowd_laugh',-10); s.sfx(.2,'splash',-10); ap(s,0,4.95,2,.75,1.9); ap(s,.03,4.95,2,.70,2.5,dur=D)
@shot('J08','j08-0.14')
def _(s):   # doubled over
    s.plate('court_mid',fg=False); s.cx0=-1; W0=s.T; D=s.dur; tt(s); q=W0('j08:double')-.1; L=[s.actor(n,(x,.75+.15*(i%2),0),yaw=yw,emo='laugh',look=(.1,0),speaker=n.upper(),order=4+i%2) for i,(n,x,yw) in enumerate((('j1',-2.3,52),('j2',-1.15,46),('j3',.05,-46),('j4',1.2,-52)))]
    for i,a in enumerate(L): a.do(-1,dur=.01,mopen=0,teeth=1); a.laugh(i*.05,D+1,1.1); a.do(q+.06*i,dur=.3,lean=36,crouch=.08,hyaw=-22 if i<2 else 22,pose=('tummy','chest2','chest2','tummy')[i],hpitch=-6)
    s.sfx(0,'crowd_laugh',2); ap(s,0,-.55,.9,1.15,1.38); ap(s,.03,-.55,.9,1.12,1.52,dur=D)
@shot('J09','j09-0.12')
def _(s):   # the oak will do
    s.plate('court_r',fg=False); s.cx0=3.5; W0=s.T; D=s.dur; e=W0('j09:oak')+.05; c_=chh(s,(2.6,1.7,0),yaw=-40,sit=.10,sitting=1,emo='scared',look=(-.7,.1),order=2); floorsit(c_); c_.do(-1,dur=.01,R=(18,-32,-6,'open',0),L=(18,-32,-6,'open',0),lean=-10); c_.do(0,dur=e-.35,ease='lin',at=(5.55,4.9,0)); [c_.wob(0,e-.35,p,16,3.4,ph) for p,ph in(('fRf',0),('fLf',3.1))]; c_.wob(0,e-.35,'bob',2.5,6.8); c_.do(e-.35,dur=.35,sitting=0,at=(5.46,4.95,0),yaw=-24,lean=0,pose='hug'); c_.do(e+.05,dur=.25,ease='back',side=-5,hroll=-8,look=(-.6,-.1)); trunk(s,'mid'); [s.prop(lambda c,t,i=i:dust(c,*pk(s,2.6+.7*i,1.7+.75*i,.04)[:2],t-.3*i,50,8,'b8e08a') if t>.3*i else None,'mid') for i in range(5)]; [s.sfx(.1+.24*i,'slide',-6) for i in range(5)]; s.sfx(e,'gulp',-2); ap(s,0,2.9,1.7,.8,1.9); ap(s,.05,4.7,3.6,.95,2.0,dur=e-.2); ap(s,e+.1,4.95,4.2,1.1,2.8,dur=.6)
@shot('J10','j10-0.14')
def _(s):   # a better view
    s.plate('court_mid',fg=False); s.cx0=-.6; W0=s.T; D=s.dur; tt(s); u=W0('j10:onto')-.15; q=W0('j10:sip')-.25; m=mtea(s.actor('maya',(1.5,1.55,0),yaw=-60,hyaw=20,emo='gentle',look=(-.3,0),order=4)); m.walk(-.2,u-.05,(.20,1.75,0)); m.do(u-.05,dur=.22,fRf=30,fRu=34); m.do(u+.05,dur=.35,at=(-.25,2.05,.36)); m.do(u+.2,dur=.25,fRf=0,fRu=0); m.do(u+.45,dur=.35,yaw=-16,hyaw=10,look=(.6,-.1),pose='rest',R=(4,-12,32,'grip',0)); m.touch(q,'R',lambda t:m.bone('head',t,(-7,-19,23)),.35,'grip'); m.do(q+.2,dur=.3,emo='closed',mopen=0,hyaw=0); m.do(q+1.1,dur=.3,emo='smug',look=(.7,0),hyaw=14); m.touch(q+1.2,'R',None,.3); n=s.actor('sienna',(-1.75,1.4,0),yaw=30,sit=.10,sitting=1,emo='shock',look=(.4,.7),order=3,mopen=0); floorsit(n); s.sfx(.1,'footsteps_walk',-4); s.sfx(u+.35,'thump',-2); s.sfx(q+.35,'slurp',0); s.sfx(q+.5,'clink',-10); leaves(s,6,6); ap(s,0,.4,1.7,1.0,1.6); ap(s,u,-.1,1.9,1.35,1.9,dur=.6); ap(s,q,-.2,2,1.55,2.8,dur=1.0)
