import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
CAN=(-2.35,3.45,.92)
BT=(-3.02,1.35,0)
def shieldp(s,a,dent=lambda t:0.,off=(0,1,24),t0=-9,t1=1e9,w=.80,order_layer='mid',rot=lambda t:0.):
    """lid held in front of her chest with both hands"""
    for h,g in(('R',-1),('L',1)): a.touch(t0,h,lambda t,g=g:a.bone('chest',t,(off[0]+g*15,off[1]-4,off[2]+3)),.01 if t0<0 else .22,'grip')
    s.prop(lambda c,t:(lambda b:(c.save(),c.translate(b[0],b[1]),c.scale(b[2]/100,b[2]/100),lidd(c,w,dent(t),1.12,rot(t)),c.restore()))(bpx(a,'chest',off)(t)) if t0<=t<t1 else None,order_layer)
@shot('B01','b01-0.10')
def _(s):   # the lid
    s.plate('gy_l'); layer(s,'bf'); s.cx0=-2.4; W0=s.T; D=s.dur; g=W0('b01:lid')-.1; h=W0('b01:shield')-.1; a=J4(s,(.4,1.9,0),yaw=-60,hyaw=14,emo='angry',look=(-.6,-.2),order=3); mq(a,-1,0); a.walk(-.3,g-.45,(-1.75,2.55,0)); a.do(g-.4,dur=.3,yaw=-34,hyaw=0,look=(-.4,-.5),lean=10); a.touch(g-.32,'R',lambda t:pk(s,CAN[0]+.10,CAN[1]-.1,CAN[2]+.18)+(0,) if 0 else (CAN[0]+.08,CAN[1]-.1,CAN[2]+.16),.28,'grip'); lidon(s,*CAN,t1=g)
    u=lambda t:smooth((t-g)/max(.2,h-g))
    a.touch(g,'R',lambda t:(lambda b,p:('px',lerp(p[0],b[1],u(t)),lerp(p[1],b[2],u(t))-60*math.sin(math.pi*u(t)),27))(a.bone('chest',t,(-15,2,27)),pk(s,CAN[0]+.08,CAN[1]-.1,CAN[2]+.16)),.02,'grip'); a.touch(h-.3,'L',lambda t:a.bone('chest',t,(15,2,27)),.3,'grip')
    def ld(c,t):
        if t<g: return
        P=pk(s,CAN[0],CAN[1],CAN[2]+.05); b=bpx(a,'chest',(0,6,24))(t); k=u(t); c.save(); c.translate(lerp(P[0],b[0],k),lerp(P[1],b[1],k)-90*math.sin(math.pi*k)); z=lerp(P[2],b[2],k)/100; c.scale(z,z*lerp(.22,1,k)); lidd(c,lerp(1.12,.80,k),0,1.12,-160*(1-k)); c.restore()
    s.prop(ld,'mid'); a.do(h,dur=.25,yaw=20,hyaw=-6,look=(.6,.0),lean=6,crouch=.08,emo='determined'); s.prop(lambda c,t:PR.sparkle(c,*(lambda b:(b[0]-20,b[1]-40))(bpx(a,'chest',(0,6,24))(t)),90*math.sin(math.pi*clamp((t-h-.1)/.6)),1,'ffffff'),'mid'); s.sfx(0,'footsteps_walk',-4); s.sfx(g,'metalcreak',-6); s.sfx(g+.05,'clang',-6); s.sfx(h,'clink',-2); s.shake(g,4,.15); ap(s,0,-1.5,2.4,1.15,1.55); ap(s,.03,-2.0,2.6,1.05,1.9,dur=g); ap(s,h-.1,-1.75,2.5,1.25,2.35,dur=.4)
@shot('B02','b02-0.12')
def _(s):   # a small tank
    s.plate('gy_wide'); layer(s,'bf'); s.cx0=-1; W0=s.T; D=s.dur; a=J4(s,(3.4,1.25,0),yaw=-62,hyaw=16,emo='angry',look=(-.7,0),order=4,lean=20,crouch=.12); mq(a,-1,1); a.walk(-.35,D+.5,(-1.2,1.25,0),run=True); shieldp(s,a,w=.62); y=tq(s,(-2.7,1.2,0),yaw=50,hyaw=-14,look=(.6,.1),order=5); s.prop(lambda c,t:[dust(c,*pk(s,3.2-.55*k,1.2,.03)[:2],t-.02-.23*k,64,9,'fff3dc') for k in range(9) if t>.02+.23*k],'mid'); [s.shake(.05+.25*i,5,.14) for i in range(9)]; [s.sfx(.05+.25*i,'thump',-2) for i in range(9)]; s.sfx(0,'footsteps_run',6); ap(s,0,1.6,1.2,1.15,1.35); ap(s,.03,-.2,1.2,1.15,1.7,dur=D)
@shot('B03','b03-0.10')
def _(s):   # nothing more elegant than this
    W0=s.T; D=s.dur; y=cu(s,'gy_cu','tum',x=1130,y=1600,ppm=880,blur=6,z0=1.05,z1=1.18,cy=.43,yaw=18,emo='bored',gl=1,look=(.5,.0)); y.do(W0('b03:even')-.1,dur=.25,look=(.5,.2),browh=3); y.do(W0('b03:dodge')+.05,dur=.25,look=(.45,0),lid=.5,hroll=4); s.sfx(.2,'footsteps_run',-6); [s.shake(.1+.27*i,2.5,.12) for i in range(6)]
@shot('B04','b04-0.10')
def _(s):   # one open palm
    s.plate('gy_l'); layer(s,'bf'); s.cx0=-2.4; W0=s.T; D=s.dur; q=W0('b04:one')-.05; y=tq(s,(-2.75,1.3,0),yaw=52,hyaw=-16,look=(.6,.1),order=5); y.do(q,dur=.24,ease='back',R=(4,4,42,'open',0)); a=J4(s,(.6,1.3,0),yaw=-62,hyaw=14,emo='angry',look=(-.7,0),order=4,lean=20,crouch=.12); mq(a,-1,1); a.walk(-.2,D+.55,(-1.75,1.3,0),run=True); shieldp(s,a,w=.62); speed(s,.35,.5,q,D,a=.35); s.sfx(0,'footsteps_run',4); s.sfx(q,'whoosh_soft',0); [s.shake(.05+.25*i,5,.14) for i in range(5)]; ap(s,0,-1.9,1.3,1.2,1.7); ap(s,.03,-2.1,1.3,1.22,2.1,dur=D)
@shot('B05','b05-0.04')
def _(s):   # CLANG
    s.plate('gy_l'); layer(s,'bf'); s.cx0=-2.4; W0=s.T; D=s.dur; y=tq(s,(-2.75,1.3,0),yaw=52,hyaw=-16,look=(.6,.1),order=6); y.do(-1,dur=.01,R=(4,4,42,'open',0)); a=J4(s,(-2.14,1.36,0),yaw=-46,hyaw=10,emo='angry',look=(-.7,0),order=4,lean=20,crouch=.12); mq(a,-1,1); shieldp(s,a,dent=lambda t:back(clamp((t-.05)/.12),1.4),w=.70); y.touch(-1,'R',lambda t:a.bone('chest',t,(-6,0,29)),.01,'open'); a.do(.04,dur=.08,lean=2,emo='shock'); mq(a,.06); a.wob(.05,1.1,'sway',4,16); a.wob(.05,1.1,'hroll',7,13); y.wob(.05,.4,'sway',1,16)
    P=lambda t:bpx(a,'chest',(-6,0,29))(t); s.prop(lambda c,t:PR.burst(c,*P(t)[:2],t-.04,r=360,n=16,col='ffe27a') if t>.04 else None,'top'); ringw(s,lambda t:(900,540),.04,3,1100); s.fade(.04,.2,.6,0,col='ffffff'); s.sfx(.02,'clang',7); s.sfx(.04,'thump',4); s.sfx(.12,'dong',0); s.shake(.04,17,.5); ap(s,0,-2.25,1.3,1.22,2.5); ap(s,.1,-2.25,1.3,1.22,2.3,dur=.5); s.sfx(.9,'metalcreak',-8)
@shot('B06','b06-0.10')
def _(s):   # stops dead
    s.plate('gy_l'); layer(s,'bf'); s.cx0=-2.4; W0=s.T; D=s.dur; k=W0('b06:dead')-.05; y=tq(s,(-2.75,1.3,0),yaw=52,hyaw=-16,look=(.6,.1),order=6); a=J4(s,(-2.14,1.36,0),yaw=-46,hyaw=10,emo='shock',look=(-.5,-.1),order=4,lean=2,crouch=.06); mq(a); shieldp(s,a,dent=lambda t:1.,w=.70); y.touch(-1,'R',lambda t:a.bone('chest',t,(-6,0,29)),.01,'open'); a.wob(0,.6,'sway',2,14); a.do(k+.25,dur=.35,look=(-.2,-.9),emo='worried'); a.do(k+1.1,dur=.3,look=(-.7,.1),emo='scared'); mq(a,k+1.12); s.prop(sweatp(a,k+1.1,28),'mid') if 0 else None; s.sfx(k,'record_scratch',-6); s.sfx(k+.6,'dong_low',-2); s.sfx(k+1.2,'gulp',-2); ap(s,0,-2.25,1.3,1.25,2.35); ap(s,k,-2.2,1.3,1.32,2.65,dur=1.6)
BU=(-4.55,3.55,0)
@shot('B07','b07-0.10')
def _(s):   # sideways, gently
    s.plate('gy_l'); s.cx0=-2.4; W0=s.T; D=s.dur; g=W0('b07:push')-.05; f=W0('b07:stumbling')-.05; b=W0('b07:bushes')-.05; wb=lambda t:5*math.sin((t-b)*17)*math.exp(-2.6*max(0,t-b)) if t>b-.05 else 0; layer(s,'bf',lambda t:(0,0,wb(t),-4.5,3.2,0),where='mid',t0=(f+b)/2); layer(s,'bf',where='back',t1=(f+b)/2); y=tq(s,(-2.55,1.45,0),yaw=-40,hyaw=8,look=(-.5,.1),order=6); a=J4(s,(-3.45,1.75,0),yaw=30,hyaw=-6,emo='worried',look=(.6,.1),order=3); mq(a); lf=lambda t:t<f+.1
    for h,sg in(('R',-1),('L',1)): a.touch(-1,h,lambda t,sg=sg:a.bone('chest',t,(sg*15,2,27)),.01,'grip')
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),c.scale(q[2]/100,q[2]/100),lidd(c,.8,1.,1.12),c.restore()))(bpx(a,'chest',(0,6,24))(t)) if t<f+.12 else None,'mid')
    y.do(g-.35,dur=.3,R=(6,4,34,'open',0)); y.touch(g-.1,'R',lambda t:a.bone('shL',t,(2,-2,6)),.2,'open'); y.do(g,dur=.5,lean=5); y.touch(f+.1,'R',None,.35); y.do(f+.1,dur=.3,pose='rest',lean=0)
    a.do(g+.05,dur=.4,ease='out',at=(-3.62,2.0,0),lean=-4,emo='shock'); mq(a,g+.1); [a.touch(f+.1,h,None,.15) for h in'RL']; a.do(f,dur=.3,R=(34,20,4,'open',0),L=(34,14,4,'open',0)); a.do(f,dur=.35,fRu=22,fRf=20); n=8
    for i in range(n): u=(i+1)/n; a.do(f+(b-f)*i/n,dur=(b-f)/n,ease='lin',at=(lerp(-3.62,-4.35,u),lerp(2.0,3.42,u),.16*math.sin(math.pi*u)),rot=-74*u**1.5)
    a.do(b,dur=.25,ease='in',at=(-4.30,3.50,-.10),rot=-96); a.do(b+.3,dur=.2,fRu=44,fLu=30,fRf=6,fLf=-12); a.wob(b+.3,D+1,'fRf',14,1.6); s.prop(lambda c,t:(chips(c,*pk(s,-4.4,3.1,.5)[:2],t-b,2.8,26,('4fae4a','7fcf5a','2f8a45')),dust(c,*pk(s,-4.4,3.1,.3)[:2],t-b,200,16,'d8f2c8')) if t>b else None,'top')
    LX=lambda t:lerp(-3.45,-2.95,smooth((t-f-.12)/.7)); lz=lambda t:abs(.9*(1-clamp((t-f-.12)/.28))) if t<f+.4 else .10*abs(math.sin((t-f-.4)*12))*math.exp(-4*(t-f-.4))
    s.prop(lambda c,t:(lambda q,k:(c.save(),c.translate(q[0],q[1]),c.scale(q[2]/100,q[2]/100*lerp(1,.26,k)),lidd(c,1.05,1.,1.12,200*k),c.restore()))(pk(s,LX(t),lerp(1.8,1.35,clamp((t-f)/.5)),lz(t)+.03),clamp((t-f-.12)/.35)) if t>=f+.12 else None,'mid')
    s.sfx(g,'sigh_cloth',2); s.sfx(f,'slip_whistle',-6); s.sfx(f+.4,'clang',-6); s.sfx(f+.7,'clink',-6); s.sfx(b,'crinkle3',6); s.sfx(b+.05,'crinkle1',4); s.sfx(b,'thump',2); s.shake(b,8,.25); s.sfx(b+.7,'coo',-8); ap(s,0,-2.9,1.7,1.22,2.2); ap(s,g+.4,-3.1,1.9,1.15,1.9,dur=.8); ap(s,f+.1,-3.6,2.4,1.0,1.75,dur=b-f)
