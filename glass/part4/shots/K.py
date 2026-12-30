import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
def shard(c,a=None,h=None,ang=0,s=1.):
    c.save(); c.scale(s,s); c.rotate(28); p=poly([(-5,-12),(5,-12),(5,2),(3,5),(1.4,1.6),(-1.2,6),(-3,2),(-5,4)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('5a6390')); R(c,-3.4,-11,2,12,.8,'c9d2e4',0); c.restore()
@shot('K01','k01-0.12')
def _(s):   # one small piece of steel, snapped
    W0=s.T; D=s.dur; q=W0('k01:cracks')-.12; y=cu(s,'oak_lkm','chloe',x=1130,y=1610,ppm=880,blur=6,z0=1.14,z1=1.34,cy=.43,yaw=-12,emo='curious',look=(-.4,-.1)); y.do(-1,dur=.01,R=(9,3,28,'pinch',0)); y.hold(-1,'R',lambda c,a=None,h=None,ang=0:(c.translate(0,5),shard(c,s=.72))); y.wob(0,D,'hroll',3,1.2); y.do(q,dur=.25,emo='suspicious',look=(0,0),yaw=2); s.prop(lambda c,t:(lambda b:PR.sparkle(c,b[0],b[1],80*math.sin(math.pi*clamp((t-.35)/.55)),1,'ffffff'))(bpx(y,'wrR',(-2,14,6))(t)) if .35<t<.9 else None,'mid'); s.sfx(.35,'coin_ding',-6); s.sfx(q,'dong_low',2); cold(s,q,.10)
def camp(s):
    """the hallway camera, unplugged"""
    def f(c,t):
        x,y,p=pk(s,8.0,1.5,2.42); c.save(); c.translate(x,y); c.scale(p/100,p/100); R(c,-2,-22,4,20,1,'8f99c0',1.4); c.save(); c.rotate(34+4*math.sin(t*2.1)*math.exp(-.3*t)); R(c,-14,-6,28,13,3,'e6ebfa',1.8); R(c,12,-4.4,6,9.6,1.4,'2b2440',1.4); c.drawCircle(17.4,.4,2.2,fill('5a6390')); c.restore(); w=spline([(-13,-9),(-20,2),(-16,14+math.sin(t*3)),(-21,22)],False); c.drawPath(w,stroke(INK,2.6)); c.drawPath(w,stroke('ff5d5d',1.2)); c.restore()
    s.prop(f,'back')
@shot('K02','k02-0.12')
def _(s):   # Wednesday; the camera is looking at its feet
    s.plate('oak_lk'); s.cx0=9.6; W0=s.T; D=s.dur; q=W0('k02:cameras')-.35; camp(s); y=ty(s,(11.6,1.15,0),yaw=-68,emo='gentle',look=(-.6,0)); y.do(-1,dur=.01,hyaw=30); y.walk(-.4,D-.1,(9.85,1.2,0)); c_=s.actor('chloe',(6.3,.8,0),yaw=64,emo='smug',look=(.4,.8)); c_.do(-1,dur=.01,pose='crossed',hyaw=-20); s.sfx(0,'class_murmur',-14); s.sfx(.1,'footsteps_walk',-4); s.sfx(q+.1,'seat_creak',-8); ap(s,0,9.6,1.2,1.5,1.0); ap(s,q-.2,8.15,1.5,2.0,2.35,dur=.55); ap(s,q+1.05,9.0,1.2,1.25,1.25,dur=.7)
@shot('K02b','k02:chloe-0.12')
def _(s):   # one, two, three
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; a,b,d=W0('k02:chloe'),W0('k02:sienna')-.05,W0('k02:bree')-.05; e=W0('k02:corner')-.05; y=ty(s,(9.85,1.28,0),yaw=-6,emo='curious',look=(-.7,.1)); c_=s.actor('chloe',(7.2,.85,0),yaw=66,emo='smug',look='tum'); c_.walk(-.35,a+.42,(9.02,.92,0)); c_.do(a+.45,dur=.25,pose='hips'); n=s.actor('sienna',(12.6,.95,0),yaw=-60,emo='smug',look='tum'); n.walk(b-.42,b+.35,(10.72,.98,0)); n.do(b+.4,dur=.25,pose='crossed'); r=bree(s,(12.9,.35,0),yaw=-50,emo='grin',look='tum'); r.walk(d-.42,d+.40,(11.25,.62,0)); r.do(d+.45,dur=.2,pose='hips'); y.do(a+.2,dur=.2,emo='worried',look=(-.8,.1)); y.do(b,dur=.2,look=(.8,.1),hyaw=14); y.do(d,dur=.2,emo='nervous'); y.do(e,dur=.35,at=(9.88,1.50,0),lean=-4,hyaw=0,pose='clasp',look=(-.6,.1)); c_.do(e,dur=.3,at=(9.12,1.0,0)); n.do(e,dur=.3,at=(10.60,1.05,0)); [s.sfx(k,'thump',-4) for k in(a+.4,b+.35,d+.4)]; s.sfx(e+.3,'doorrattle',-6); [s.sfx(k,'shoe_squeak',-10) for k in(a+.3,b+.3,d+.35)]; ap(s,0,9.6,1.1,1.18,1.45); ap(s,d,9.95,1.1,1.15,1.30,dur=.6); ap(s,e,9.88,1.2,1.2,1.62,dur=1.2)
def chl(s,**k): d=dict(x=1100,y=1630,ppm=900,blur=5,z0=1.14,z1=1.24,cy=.42,yaw=20,emo='angry',look=(.4,0)); d.update(k); return cu(s,'oak_lkm','chloe',**d)
@shot('K03','k03-0.05')
def _(s):   # listen
    W0=s.T; D=s.dur; y=chl(s); y.do(-1,dur=.01,pose='hips'); a=W0('k03:listen'); t2=W0('k03:tripwire'); d=W0("k03:don't"); y.do(a-.05,dur=.2,lean=8,hroll=-5,emo='smug'); y.do(t2-.05,dur=.2,emo='smug',hroll=6,R=(12,2,30,'point',0)); y.do(d-.05,dur=.25,emo='angry',yaw=10,R=(16,-10,26,'open',0),L=(16,-10,26,'open',0),hroll=0); y.wob(d,D+1,'hpitch',4,2.3); s.sfx(0,'dong_low',-10)
@shot('K03b','k03:dodging-0.10')
def _(s):   # the look in question
    s.plate('oak_lkm',blur=4,fg=False); W0=s.T; D=s.dur; y=s.actor('tum',px=(1310,1600),ppm=880,yaw=-20,emo='dry',gl=1,pack=1,look=(-.6,.1)); c_=s.actor('chloe',px=(560,1680),ppm=900,yaw=56,emo='angry',look=(.8,0),order=3); c_.do(-1,dur=.01,R=(14,-12,26,'open',0)); c_.do(.0,dur=.2,lean=7); c_.wob(0,D+1,'hpitch',4,2.4); y.do(.25,dur=.05,lid=.08); y.do(.36,dur=.06,lid=.8); s.cam(0,.44,.42,1.10); s.cam(.02,.46,.42,1.22,dur=D)
@shot('K03c','k03:but-0.10')
def _(s):   # wipe it off
    W0=s.T; D=s.dur; y=chl(s,yaw=8,look=(0,0),z0=1.24,z1=1.44); w=W0('k03:wipe')-.06; y.do(0,dur=.12,lean=5); y.do(w,dur=.16,emo='yell',lean=12,R=(6,2,38,'point',0)); y.wob(w,D-.2,'hpitch',5,3); y.do(D-.35,dur=.2,emo='angry'); s.sfx(w,'whoosh_soft',-2); s.shake(w,4,.3)
def plant(s,y,c_,t,d=.12):
    c_.touch(t,'R',lambda tt:y.bone('neck',tt,(-9,-5,13)),d,'flat',wrist=0); c_.touch(t,'L',lambda tt:y.bone('neck',tt,(6,-5,13)),d,'flat',wrist=0)
@shot('K04','k04-0.12')
def _(s):   # both palms
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; h=W0('k04:palms')+.05; y=ty(s,(9.90,1.30,0),yaw=-22,emo='worried',look=(-.7,.1),lean=-3); c_=s.actor('chloe',(9.02,1.0,0),yaw=58,emo='determined',look='tum',order=2); n=s.actor('sienna',(10.95,1.1,0),yaw=-50,emo='grin',look='tum',pose='crossed'); r=bree(s,(11.5,.85,0),yaw=-50,emo='grin',look='tum',pose='clasp'); c_.do(.05,dur=.35,R=(12,8,10,'open',0),L=(12,8,10,'open',0),lean=-7,twist=0); c_.walk(h-.32,h-.02,(9.24,1.06,0)); plant(s,y,c_,h-.13); c_.do(h,dur=.12,lean=11,emo='angry'); y.do(h+.02,dur=.12,look=(-.5,-.7),emo='curious'); y.do(h+.6,dur=.3,look=(-.6,.15),emo='dry')
    s.prop(lambda c,t:PR.burst(c,*bpx(y,'neck',(0,-4,14))(h)[:2],t-h,r=210,n=14,col='ffffff'),'mid'); s.sfx(h-.1,'whoosh_soft',0); s.sfx(h,'thump',2); s.shake(h,6,.2); ap(s,0,9.7,1.1,1.18,1.55); ap(s,h,9.62,1.1,1.20,2.1,dur=.2,ease='out'); ap(s,h+.25,9.64,1.1,1.20,2.5,dur=D-h)
@shot('K05','k05-0.12')
def _(s):   # everything she has
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; h=W0('k05:shoves')+.10; e=W0('k05:everything')-.05; y=ty(s,(9.90,1.30,0),yaw=-22,emo='dry',look=(-.6,.1),lean=0); c_=s.actor('chloe',(9.24,1.06,0),yaw=58,emo='angry',look='tum',order=2,lean=11); n=s.actor('sienna',(10.95,1.1,0),yaw=-50,emo='grin',look='tum',pose='crossed'); r=bree(s,(11.5,.85,0),yaw=-50,emo='grin',look='tum',pose='clasp'); plant(s,y,c_,-1,.01); c_.do(h-.22,dur=.18,lean=3,crouch=.10); c_.do(h,dur=.10,ease='out',lean=24,crouch=.12,emo='yell',mopen=0); c_.do(h,dur=.05,mopen=0,teeth=1); 
    c_.do(h+.12,dur=max(.4,D-h-.4),ease='lin',at=(8.94,1.02,0),lean=33); slip(s,c_,h+.15,D-.15); c_.wob(h,D,'sway',.8,12); y.wob(h,h+.3,'bob',.5,14); n.do(e+.25,dur=.25,emo='shock',pose='rest'); r.do(e+.35,dur=.25,emo='shock',pose='hidemouth'); [x_.do(e+.3,dur=.1,mopen=0) for x_ in(n,)]
    s.prop(lambda c,t:[c.drawCircle(*bpx(y,'neck',(0,-4,14))(h)[:2],60+900*((t-h-i*.08)),stroke('ffffff',14*(1-(t-h-i*.08)/.5),.7*(1-(t-h-i*.08)/.5))) for i in range(3) if 0<t-h-i*.08<.5],'mid'); s.prop(lambda c,t:dust(c,*pk(s,c_.pos.at(t)[0]-.12,.95,.02)[:2],(t-h)%.45,42,7,'ffffff') if t>h+.2 else None,'mid'); sweatp(s,c_,h+.3,D,3,.18); s.sfx(h-.1,'whoosh_fast',0); s.sfx(h,'thump',6); s.sfx(h+.02,'doorrattle',0); [s.sfx(h+.2+.28*i,'shoe_squeak',-2) for i in range(5)]; s.shake(h,13,.35); ap(s,0,9.64,1.1,1.20,2.0); ap(s,h,9.55,1.1,1.12,1.55,dur=.15,ease='out'); ap(s,h+.3,9.50,1.1,1.05,1.42,dur=1.2)
@shot('K06','k05.end+0.02')
def _(s):   # nothing moved
    s.plate('oak_lkm',blur=6,fg=False); D=s.dur; y=s.actor('tum',px=(1180,1640),ppm=930,yaw=-6,emo='dry',gl=1,pack=1,look=(-.5,-.3)); c_=s.actor('chloe',px=(330,1830),ppm=930,yaw=60,emo='shock',look=(.8,.2),order=3,lean=26); plant(s,y,c_,-1,.01); c_.do(-1,dur=.01,mopen=0); c_.wob(0,D,'sway',.9,11); y.do(.55,dur=.3,look=(0,0),hroll=0); y.do(.95,dur=.05,lid=.08); y.do(1.05,dur=.07,lid=.85); y.do(1.35,dur=.25,browd=8,emo='smug'); s.sfx(.05,'heartbeat',4); s.sfx(.95,'heartbeat',4); s.sfx(1.35,'dong_low',4); s.cam(0,.49,.42,1.18); s.cam(.02,.51,.40,1.62,dur=1.7); s.fade(D-.75,D-.15,0,1,col='000000')
