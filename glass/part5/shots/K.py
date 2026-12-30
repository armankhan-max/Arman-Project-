import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
def bagd(s): at3(s,3.72,.62,0,lambda c,t:groundbag(c,1.12),'mid'); crackg(s,3.72,.62,-1,4,70)
def back4(s,emo='grin',X=(-.3,.55,1.3)): 
    L=[s.actor(n,(x,2.0+.2*(i%2),0),yaw=26,emo=emo,look=(.6,0),speaker=n.upper(),order=1) for i,(n,x) in enumerate(zip(JK,X))]; [(a.do(-1,dur=.01,mopen=0,teeth=0),idle(a,i,s.dur)) for i,a in enumerate(L)]; return L
@shot('K01','k01-0.12')
def _(s):   # half a foot taller
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; a=W0('k01:steps')-.1; bagd(s); back4(s); y=ty(s,(4.05,.9,0),yaw=-50,hyaw=18,emo='bored',look=(-.5,.3),order=4,pack=0); k=kiraf(s,(1.7,1.0,0),yaw=60,hyaw=-22,gly=34,emo='smug',look=(.6,-.1),order=5); k.walk(-.2,a-.35,(2.95,.95,0)); k.walk(a,a+.55,(3.32,.92,0)); k.do(a+.55,dur=.35,lean=15,hpitch=8,look=(.6,-.4)); y.do(a+.5,dur=.3,look=(-.5,.55)); [s.sfx(.2+.5*i,'thump',0) for i in range(3)]; s.sfx(a+.45,'thump',4); s.shake(a+.45,8,.25); s.sfx(a+.6,'dong_low',2); leaves(s,8,4,1.2); ap(s,0,3.0,1,1.2,1.5); ap(s,a,3.6,1,1.25,2.3,dur=1.1); s.sfx(.1,'wind_soft',0)
def face2(s,ky=1640,**k):
    s.plate('court_cu',blur=2); k_=s.actor('kira',px=(720,1700),ppm=880,yaw=44,emo='smug',look=(.6,-.3),smear=0,gl=1,gly=34,order=3,lean=10); y=s.actor('tum',px=(1540,1660),ppm=850,yaw=-34,emo='bored',gl=1,look=(-.5,.35),order=2); return k_,y
@shot('K02','k02-0.14')
def _(s):   # how you begged me
    W0=s.T; D=s.dur; k,y=face2(s); q=W0('k02:begged')-.1; t2=W0('k02:tripwire')-.08; k.do(q,dur=.25,hroll=6,lean=13); k.do(t2,dur=.2,hroll=-4,lean=17,emo='smug'); k.touch(t2-.05,'L',lambda t:('px',1290,900+30*abs(math.sin((t-t2)*9)),40),.2,'point'); y.do(1.0,dur=.05,lid=.1); y.do(1.1,dur=.06,lid=.55); [s.sfx(t2+.12+.33*i,'pop',-6) for i in range(2)]; s.cam(0,.52,.42,1.12); s.cam(.02,.54,.42,1.28,dur=D)
@shot('K03','k03-0.12')
def _(s):   # the glasses
    W0=s.T; D=s.dur; a=W0('k03:reach')-.05; b=W0('k03:adjust')+.05; e=W0('k03:look')-.05; y=cu(s,'court_cu','tum',x=1120,y=1620,ppm=890,blur=3,z0=1.16,z1=1.5,cy=.42,yaw=-14,emo='bored',gl=1,gly=-5,look=(-.3,.3)); y.touch(a,'R',lambda t:y.bone('head',t,(-25,-1,17)),.6,'pinch'); y.do(b,dur=.25,ease='back',gly=0); y.do(b+.02,dur=.3,look=(-.1,-.3),emo='closed'); y.touch(b+.9,'R',None,.35); y.do(e,dur=.12,emo='determined',look=(-.3,.4)); y.do(e+.3,dur=.4,emo='dry'); y.blinks[:]=[]; s.prop(lambda c,t:[PR.sparkle(c,*(lambda b_:b_[:2])(bpx(y,'head',(g*8.5+3,4,24))(t)),95*math.sin(math.pi*clamp((t-b-.25-.12*(g>0))/.5)),1,'ffffff') for g in(-1,1)],'mid'); s.sfx(a,'sigh_cloth',-8); s.sfx(b+.2,'clink',0); s.sfx(b+.3,'coin_ding',-4); s.sfx(e,'dong_low',2); s.sfx(e+.4,'heartbeat',2)
@shot('K04','k04-0.12')
def _(s):   # quietly
    W0=s.T; D=s.dur; k,y=face2(s); k.do(-1,dur=.01,lean=17); k.do(.25,dur=.3,emo='curious',lean=13,hroll=5); y.do(-1,dur=.01,emo='dry'); s.sfx(.1,'heartbeat',2); s.sfx(.9,'heartbeat',2); s.sfx(1.6,'heartbeat',0); s.cam(0,.55,.42,1.2); s.cam(.02,.58,.42,1.4,dur=D); hush(s,0,.35,.55,.42)
@shot('K05','k05-0.32')
def _(s):   # a misunderstanding
    W0=s.T; D=s.dur; q=W0('k05:day')+.2; y=cu(s,'court_cu','tum',x=1130,y=1620,ppm=900,blur=3,z0=1.22,z1=1.36,cy=.42,yaw=-12,emo='dry',gl=1,look=(-.35,.35)); y.blinks[:]=[1.4]; y.do(q,dur=.25,look=(-.2,.3)); s.sfx(.05,'wind_soft',-6); hush(s,0,.30,.5,.42)
@shot('K05b','k05:i-0.22')
def _(s):   # to the smoothie
    W0=s.T; D=s.dur; q=W0('k05:smoothie')-.1; y=cu(s,'court_cu','tum',x=1130,y=1630,ppm=920,blur=3,z0=1.48,z1=1.82,cy=.41,yaw=-5,emo='dry',gl=1,look=(-.2,.28)); y.blinks[:]=[]; y.do(q,dur=.3,emo='smug',browd=7,hroll=4); s.sfx(q+.75,'dong_low',6); s.sfx(.1,'heartbeat',2); s.sfx(1.0,'heartbeat',2); hush(s,0,.45,.5,.42)
@shot('K06','k05.end+0.10')
def _(s):   # nobody is laughing anymore
    s.plate('court_wide',fg=False); s.cx0=1; W0=s.T; D=s.dur; q=W0('k06:nobody')-.1; tt(s); bagd(s); J=[s.actor(n,(x,1.9+.15*(i%2),0),yaw=30,emo='laugh',look=(.6,0),speaker=n.upper(),order=1) for i,(n,x) in enumerate(zip(JK,(.22,.92,1.62,2.32)))]; m=s.actor('maya',(-.35,2.05,.36),yaw=26,emo='shock',look=(.6,0),order=0,mopen=0) if 0 else s.actor('maya',(-.62,2.05,.36),yaw=-14,hyaw=18,emo='smug',look=(.7,0),order=0); m.do(-1,dur=.01,R=(4,-12,32,'grip',0)); m.hold(-1,'R',teaprop(1.)); [ (a.do(-1,dur=.01,mopen=0,teeth=1),a.do(.15+.07*i,dur=.2,emo='shock'),a.do(.15+.07*i,dur=.05,mopen=0,teeth=0)) for i,a in enumerate(J)]; k=kiraf(s,(3.32,.92,0),yaw=60,hyaw=-20,emo='smug',look=(.6,-.3),order=4,lean=14); k.do(.5,dur=.4,emo='shock',lean=2); k.do(.5,dur=.05,mopen=0); y=ty(s,(4.12,.9,0),yaw=-50,hyaw=16,emo='dry',look=(-.5,.4),order=5,pack=0); L=students(s,[(6.3,2.3,-34,21),(-4.6,2.2,40,3),(-3.8,1.8,40,12)],'shock'); [a.do(-1,dur=.01,mopen=0,teeth=0) for a in L]; leaves(s,4,10,1.3); s.sfx(.1,'record_scratch',-8); s.sfx(.5,'wind_soft',4); s.sfx(1.4,'heartbeat',4); s.sfx(2.2,'heartbeat',5); s.sfx(3.0,'heartbeat',6); ap(s,0,3.7,1,1.25,2.6); ap(s,.03,2.4,1.2,1.35,1.35,dur=1.9); ap(s,2.0,3.72,.95,1.32,3.4,dur=max(1,D-2.2)); s.fade(D-1.0,D-.25,0,1,col='000000'); s.sfx(D-.9,'dong_low',6)
