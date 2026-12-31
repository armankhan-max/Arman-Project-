import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
SW=stopw(1.35,lambda t:120*clamp((t-.0)/.55) if t<.6 else 120)
@shot('D01','d01-0.12')
def _(s):   # click
    s.plate('court_mid',blur=2,fg=False); s.cx0=-.3; W0=s.T; D=s.dur; q=W0('d01:seconds')+.1; m=s.actor('maya',(-.3,1.9,0),yaw=6,emo='smug',look=(.5,-.3),order=4); m.do(-1,dur=.01,R=(20,2,28,'grip',0),L=(4,-12,30,'grip',0)); tl=lambda t:lerp(1,.35,clamp(t/D)); m.hold(-1,'L',lambda c,a=None,h=None,ang=0:(c.translate(0,5),teac(c,1.35,.3)))
    s.prop(lambda c,t:(lambda b:(c.save(),c.translate(b[0],b[1]-b[2]*.07),c.scale(b[2]/100,b[2]/100),stopw(1.0,lambda u:120*smooth(t/max(q,.1)))(c,t=t),c.restore()))(bpx(m,'wrR',(0,8,6))(t)),'mid'); m.do(q,dur=.1,R=(20,5,28,'grip',0)); m.do(q+.15,dur=.2,emo='happy',look=(0,0)); mq(m,q+.16); s.prop(lambda c,t:PR.burst(c,*bpx(m,'wrR',(0,8,6))(t)[:2],t-q,r=170,n=10,col='ffe27a') if t>q else None,'mid'); [s.sfx(.05+.2*i,'clock_ticks',-4) for i in range(2)]; s.sfx(q,'pop',2); s.sfx(q+.03,'coin_ding',-8); ap(s,0,-.2,1.9,1.35,2.7); ap(s,.03,-.22,1.9,1.35,3.0,dur=D)
FIVE=(('j2',(-2.9,2.5,0),34),('j1',(-1.55,3.1,0),24),('j3',(4.15,3.0,0),-26),('j4',(5.6,2.5,0),-34))
def lawn5(s,k=True,t0=0): A={n:sitd(s,n,at,yw) for n,at,yw in FIVE}; [dz(s,a,t0+.2*i,34,(0,30,0)) for i,a in enumerate(A.values())]; [a.wob(.2*i,s.dur+1,'hroll',5,.5+.07*i) for i,a in enumerate(A.values())]; return A
@shot('D02','d02-0.10')
def _(s):   # five of them
    s.plate('court_wide',fg=False); tt(s); s.cx0=1.2; W0=s.T; D=s.dur; A=lawn5(s); k=ksit(s,(2.75,1.7,0),emo='worried',look=(-.4,-.2)); y=s.actor('tum',(1.25,1.2,0),yaw=10,emo='bored',look=(.2,0),gl=1,order=6); leaves(s,10,4,.7); s.sfx(.1,'coo',-6); s.sfx(1.6,'coo',-10); s.sfx(.3,'wind_soft',0); birdies(s,A['j4'],0,58); ap(s,0,-1.9,2,.95,2.0); ap(s,.03,3.6,2,.95,2.0,dur=D*.72,ease='smooth'); ap(s,D*.74,1.3,2,1.35,1.3,dur=.7)
@shot('D03','d03-0.10')
def _(s):   # not a hair
    s.plate('court_low',fg=False); s.cx0=2; W0=s.T; D=s.dur; q=W0('d03:hair')-.3; y=s.actor('tum',(2.0,1.0,0),yaw=8,emo='bored',look=(0,.05),gl=1,order=5); y.do(-1,dur=.01,pose='pockets',pkt=1); y.wob(0,D,'wind',.5,.4); y.do(q-.2,dur=.3,look=(-.3,.9)); y.do(q+1.2,dur=.3,look=(0,0),emo='smug')
    def lf(c,t):
        u=clamp((t-q+1.6)/1.8); b=bpx(y,'head',(2,27,8))(t); 
        if u<=0: return
        x=lerp(b[0]+300,b[0],u)+60*math.sin(u*9)*(1-u); yy=lerp(b[1]-520,b[1],u); c.save(); c.translate(x,yy); c.rotate(40*math.sin(u*11)*(1-u)+12); c.scale(b[2]/100,b[2]/100); leafp(c,1.15,'f0952c'); c.restore()
    s.prop(lf,'mid'); s.prop(lambda c,t:[PR.sparkle(c,*(lambda b:b[:2])(bpx(y,'head',(x,yy,10))(t)),80*math.sin(math.pi*clamp((t-q-.2-d)/.5)),1,'ffffff') for x,yy,d in((-19,16,0),(20,10,.22))],'mid'); s.sfx(q+.2,'coin_ding',-8); s.sfx(q+.42,'coin_ding',-10); s.sfx(.1,'wind_soft',-2); leaves(s,6,8,.8); ap(s,0,2,1,.95,1.45); ap(s,.03,2,1,1.30,2.6,dur=D-.4)
@shot('D04','d04-0.10')
def _(s):   # the grass is fascinating
    s.plate('court_wide',fg=False); tt(s); s.cx0=1.2; W0=s.T; D=s.dur; g=W0('d04:staring')-.3; i_=W0('d04:suddenly')-.1; k=ksit(s,(1.7,1.6,0),yaw=6,hyaw=0,emo='worried',look=(-.8,0)); A={n:sitd(s,n,at,yw,emo='worried',look=(.0,.0)) for n,at,yw in (('j2',(-1.6,2.3,0),34),('j1',(-.35,2.9,0),24),('j3',(3.35,2.9,0),-26),('j4',(4.75,2.3,0),-34))}
    k.do(.5,dur=.3,look=(-.8,.1),hyaw=-24); k.do(W0('d04:crew')-.1,dur=.35,look=(.8,.1),hyaw=26); k.do(i_+.5,dur=.35,look=(-.8,.1),hyaw=-24); k.do(g+.3,dur=.3,emo='scared',look=(0,0),hyaw=0); mq(k,g+.32)
    for i,(n,a) in enumerate(A.items()): a.do(.1+.1*i,dur=.2,look=((.6,.1) if n in('j1','j2') else (-.6,.1))); a.do(i_+.16*i,dur=.16,look=(0,-1),hpitch=14,emo='nervous'); mq(a,i_+.16*i+.02); a.do(g+.2*i,dur=.3,R=(2,-30,24,'point',0))
    s.prop(lambda c,t:[(lambda q:(c.drawPath(limb([(q[0]-4,q[1]),(q[0]-10,q[1]-22)],[3,1]),fill('4f9d3a')),c.drawPath(limb([(q[0]+4,q[1]),(q[0]+11,q[1]-18)],[3,1]),fill('6fbf4a'))))(pk(s,a.pos.at(0)[0]+(.25 if n in('j1','j2') else -.25),a.pos.at(0)[1]-.55,.0)) for n,a in A.items()] if t>g else None,'mid'); [s.sfx(i_+.16*i,'sigh_cloth',-4) for i in range(4)]; s.sfx(g+.6,'coo',-8); s.sfx(D-.5,'gulp',-2); ap(s,0,1.6,2,1.0,1.7); ap(s,.03,1.6,2,1.0,1.95,dur=i_); ap(s,i_,-.7,2.3,.85,2.3,dur=.4); ap(s,g-.2,3.8,2.3,.85,2.3,dur=.6); ap(s,D-.9,1.7,1.6,.95,2.6,dur=.35)
@shot('D05','d05-0.10')
def _(s):   # one step
    s.plate('court_mid',fg=False); tt(s); s.cx0=1; W0=s.T; D=s.dur; q=W0('d05:step')-.1; r=W0('d05:scrambles')-.1; e=W0('d05:terror')-.5; y=tq(s,(-.55,1.15,0),yaw=50,hyaw=-14,look=(.6,-.1),order=6); y.walk(q,q+.75,(.05,1.15,0),turn=50); y.do(q,dur=.2,hyaw=-30); y.do(q+.8,dur=.2,hyaw=-14); k=ksit(s,(1.10,1.55,0),emo='worried'); k.do(q+.3,dur=.15,emo='scared'); mq(k,q+.32); n=6; k.do(r,dur=(e-r),ease='lin',at=(2.55,1.75,0))
    for i in range(n): t=r+i*(e-r)/n; g=i%2; k.do(t,dur=.16,**{'R' if g else 'L':(24,-24,-14,'open',0),'L' if g else 'R':(20,-35,-4,'open',0),'fRf' if g else 'fLf':14,'fLf' if g else 'fRf':-8,'sway':3*(1 if g else -1)})
    s.prop(lambda c,t:[chips(c,*pk(s,lerp(1.3,2.6,i/6),1.4,.04)[:2],t-r-i*(e-r)/6,1.3,8,('6fbf4a','4f9d3a')) for i in range(6) if t>r+i*(e-r)/6],'mid'); k.do(e,dur=.12,emo='shock',look=(-.6,.4)); mq(k,e+.01); k.tremble(e,D+1,1.2); s.sfx(q+.55,'thump',4); s.shake(q+.55,7,.25); [s.sfx(r+i*(e-r)/n,'sigh_cloth',-2) for i in range(n)]; s.sfx(r,'crinkle2',-6); s.sfx(e,'dong_low',0); s.sfx(e+.1,'heartbeat',2); ap(s,0,.4,1.3,.95,1.85); ap(s,q,.5,1.3,.90,1.95,dur=.8); ap(s,r+.2,1.3,1.4,.90,1.85,dur=e-r); ap(s,e-.05,2.5,1.7,.80,3.4,dur=.35)
@shot('D06','d06-0.12')
def _(s):   # wait, wait
    s.plate('court_mid',blur=2,fg=False); s.cx0=2; W0=s.T; D=s.dur; q=W0("d06:SORRY")-.1; k=ksit(s,(2.55,1.75,0),yaw=-24,hyaw=6,emo='scared',look=(-.4,.4)); k.do(0,dur=.15,R=(4,2,38,'open',0),L=(22,6,28,'open',0),lean=-14); k.wob(.1,D,'sway',1.2,6); k.shake(.2,2,12); k.do(q,dur=.25,R=(-6,-10,24,'open',0),L=(-6,-12,24,'open',0),emo='cry'); k.do(W0('d06:HIT')-.2,dur=.2,R=(6,18,26,'open',0),L=(8,16,26,'open',0),hpitch=8); s.sfx(.05,'whoosh_soft',-4); ap(s,0,2.5,1.75,.85,2.9); ap(s,.03,2.5,1.75,.88,3.4,dur=q+.6)
@shot('D07','d06:PLEASE-0.14')
def _(s):   # please
    s.plate('court_mid',blur=2,fg=False); s.cx0=2; W0=s.T; D=s.dur; k=ksit(s,(2.55,1.75,0),yaw=-20,hyaw=4,emo='cry',look=(-.4,.4)); k.do(-1,dur=.01,R=(-9,-6,26,'flat',0),L=(-9,-7,26,'flat',0),lean=-6); k.wob(0,D+1,'sway',1.6,7); k.sob(0,D+1,1.); y=s.actor('tum',(1.45,.55,0),yaw=150,gl=1,order=7,emo='neutral',pack=0) if 0 else None; s.sfx(D-.9,'heartbeat',2); hush(s,.6,.4,.5,.5); ap(s,0,2.5,1.75,.90,3.8); ap(s,.03,2.5,1.75,.90,4.5,dur=D)
