import sys; sys.path.insert(0,'/root/cartoon/films/glass2/shots')
from _pp import *
@shot('B01','b01-0.10')
def _(s):   # CRASH
    s.plate('rest_dooro'); W0=s.T; k=W0('b01:CRASH')-.02; entry(s,lambda t:-bounce(t,k,104,.13,16))
    c=s.actor('chloe',(-3.45,-.35,0),yaw=0,emo='smug',pose='hips',look=(.1,0),lean=-9); doorclip(s,c); c.do(-1,dur=.01,fRf=34,fRu=48,fRp=-48,lean=-12); c.do(k+.35,dur=.3,ease='grav',fRf=6,fRu=0,fRp=0,lean=2); c.do(k+.7,emo='grin',dur=.2); c.do(k+.6,dur=.4,at=(-3.12,-.35,0))
    a=s.actor('sienna',(-3.75,-.02,0),yaw=-10,emo='grin',look=(.1,0)); doorclip(s,a); b=bree(s,(-3.75,-.68,0),yaw=8,emo='grin',look=(0,0),pose='phone'); doorclip(s,b); b.hold(-1,'R',phonep(1.2)); a.do(k+.9,emo='laugh',dur=.2); a.laugh(k+.9,s.dur); b.do(k+1.1,emo='laugh',dur=.2)
    def f(c_,t):
        x,yy,p=pk(s,-2.95,-.35,1.0); PR.burst(c_,x,yy,t-k,r=p*1.5,n=18,col='ffffff'); PR.burst(c_,x,yy,t-k-.04,r=p*1.1,n=14,col='ffd95a'); chips(c_,x,yy-p*.9,t-k,1.3,16,('ffffff','f4cbc4','3fa6a3'),3); [dust(c_,*pk(s,-2.7,-.9+.5*i)[:2],t-k,150,9,'fff6f0',i+1) for i in range(3)]
    s.prop(f,'mid'); s.sfx(k,'doorcrash',11); s.sfx(k,'thump',7); s.sfx(k+.9,'crowd_laugh',-14); s.shake(k,46,.7); ap(s,0,-2.9,-.35,1.15,2.3); ap(s,k,-2.9,-.35,1.1,1.75,dur=.12,ease='out'); ap(s,k+.3,-2.9,-.32,1.12,2.0,dur=2.2)
@shot('B02','b01.end-0.28')
def _(s):   # she knows exactly who it is
    y=rcu(s,'tum',yaw=-30,emo='bored',gl=1,z0=1.16,z1=1.3,look=(-.2,0)); y.do(0,dur=.10,emo='shock',lift=.02,look=(-1.05,.1)); y.do(.12,dur=.2,lift=0,emo='nervous'); y.do(.0,dur=.12,glr=6,gly=-3); y.touch(.28,'L',lambda t:y.bone('head',t,(12,1,26)),.14,'point'); y.do(.42,dur=.08,glr=0,gly=0); s.sfx(.42,'pop',-10); s.sfx(0,'gulp',-2)
@shot('B03','b02-0.16')
def _(s):   # the three walk in
    s.plate('rest_dooro'); W0=s.T; entry(s,lambda t:-98+6*math.sin(t*3)*math.exp(-t)); D=s.dur; l=W0('b02:laughing')
    c=s.actor('chloe',(-2.75,-.35,0),yaw=0,emo='smug',pose='hips',look=(.35,0)); a=s.actor('sienna',(-3.2,-.10,0),yaw=0,emo='grin',look=(.3,0)); b=bree(s,(-3.45,-.62,0),yaw=0,emo='grin',look=(.2,0),pose='phone'); [doorclip(s,x) for x in(c,a,b)]; b.hold(-1,'R',phonep(1.2))
    c.walk(-.2,D-.25,(-.35,-.02,0)); a.walk(0,D-.15,(-.85,.62,0)); b.walk(.12,D-.1,(-1.05,-.72,0)); c.do(l-.2,emo='laugh',dur=.2,pose='hidemouth'); a.do(.3,emo='laugh',dur=.2); a.do(l-.1,pose='tummy',dur=.25); b.do(l-.3,emo='laugh',dur=.2); a.laugh(.4,D,1.2); c.laugh(l,D,1.1); b.laugh(l-.2,D,1.); c.wob(.2,D,'hroll',3,1.6); a.wob(.2,D,'hroll',4,2.1)
    s.sfx(0,'footsteps_walk',-6); s.sfx(.3,'crowd_laugh',-10); ap(s,0,-2.7,-.3,1.15,1.75); ap(s,.05,-1.0,-.05,1.12,1.18,dur=D-.1)
@shot('B04','b03-0.16')
def _(s):   # Bree
    W0=s.T; lk=W0('b03:look'); ac=W0('b03:actually'); y=cu(s,'rest_door','g1',x=1080,y=1640,ppm=900,blur=8,z0=1.10,z1=1.28,cy=.42,yaw=20,emo='smug',look=(.45,.0),speaker='BREE'); y.do(-1,dur=.01,R=(15,-10,26,'grip',0),poleR=(1,-.6,0)); y.hold(-1,'R',phonep(1.25,rec=lambda:(s.now*1.6)%1<.6))
    y.do(0,dur=.3,emo='sad',hroll=11,browh=6,lean=5); y.do(lk-.05,dur=.25,L=(24,-10,30,'point',0),hroll=-6,emo='grin'); y.do(ac-.1,dur=.25,L=(-13,-8,22,'flat',0),emo='sad',hroll=12,lean=9); y.nod(ac+.3,2,5); y.do(W0('b03:crying'),dur=.25,emo='happy',hroll=6); y.do(W0('b03.end')+.1,dur=.25,emo='laugh'); y.laugh(W0('b03.end')+.1,s.dur,1.3)
@shot('B05','b04:even-0.14')
def _(s):   # bone dry
    W0=s.T; b=W0('b04:bone')-.1; y=cu(s,'rest_front','tum',x=1150,y=2230,ppm=1420,blur=12,z0=1.10,z1=1.34,cy=.44,yaw=0,emo='dry',gl=1,look=(0,0)); y.do(b,dur=.2,emo='bored'); y.do(b+.6,dur=.2,browd=8,look=(.4,0))
    def tw(c,t):   # a tumbleweed crosses her glasses
        u=(t-b+.30)/1.5
        if not 0<u<1: return
        h=y.bone('head',t); k=1420/100*.98; X=h[1]+lerp(-26,30,u)*k; Y=h[2]+k*(6-10*abs(math.sin(u*9.4))); c.translate(X,Y); c.rotate(u*900); q=random.Random(4); r_=6.6*k
        for i in range(9): a=q.uniform(0,6.28); pts=[(math.cos(a+j*.9)*r_*q.uniform(.55,1),math.sin(a+j*.9)*r_*q.uniform(.55,1)) for j in range(6)]; c.drawPath(spline(pts,True,.17),stroke(INK,10)); c.drawPath(spline(pts,True,.17),stroke('c98f45' if i%2 else 'e2b063',5.5))
    s.prop(tw,'mid'); s.prop(lambda c,t:[c.drawPath(spline([(PW*.2+((t*900+i*517)%1900)-300,PH*(.30+.11*i)),(PW*.2+((t*900+i*517)%1900)-120,PH*(.30+.11*i)-10),(PW*.2+((t*900+i*517)%1900)+60,PH*(.30+.11*i))],False),stroke('ffffff',5,.55)) for i in range(5)] if t>b-.3 else None,'mid'); s.sfx(max(0,b-.3),'desertwind',2)
@shot('B06','b05-0.20')
def _(s):   # Chloe closes in
    s.plate('rest_sidew'); W0=s.T; D=s.dur; y=girl(s,yaw=90,emo='nervous',gl=1,look=(.5,-.3)); y.do(-1,dur=.01,at=(0,1.08,0),L=(-1,-20,34,'flat',0),R=(-1,-20,34,'flat',0),lean=8)
    c=s.actor('chloe',(-.10,-1.05,0),yaw=90,emo='smug',look='tum',pose='hips'); c.walk(-.1,W0('b05:beside')+.05,(.42,.62,0)); a=s.actor('sienna',(-.75,-1.2,0),yaw=90,emo='grin',look='tum'); a.walk(.15,D+.2,(-1.0,-.25,0)); b=bree(s,(-1.7,-.9,0),yaw=90,emo='smug',look='tum',pose='phone'); b.hold(-1,'R',phonep(1.2)); b.walk(.1,D,(-1.9,.35,0))
    y.do(W0('b05:right'),dur=.25,look=(-.9,0),emo='worried',sh=5); c.do(W0('b05:beside')+.1,dur=.3,lean=14); s.sfx(0,'footsteps_walk',-5); stream(s,lambda t:1.); s.sfx(0,'faucet',-15); ap(s,0,0,.0,1.12,1.45); ap(s,.1,0,.72,1.15,2.0,dur=D)
@shot('B07','b06-0.24')
def _(s):   # the collar, the faucet
    s.plate('rest_side'); W0=s.T; g=W0('b06:grabs')-.05; sh=W0('b07:shoves')-.08; D=s.dur
    y=girl(s,yaw=64,emo='worried',gl=1,look=(-.5,0),order=2); y.do(-1,dur=.01,at=(0,1.10,0),lean=6); y.touch(-1,'L',(.20,1.50,.90),.01,'flat'); y.touch(-1,'R',(-.20,1.50,.90),.01,'flat')
    c=s.actor('chloe',(-.05,.30,0),yaw=58,emo='smug',look=(.3,-.1),order=1); col=lambda t:y.bone('neck',t,(-10,-2,0)); c.do(-1,dur=.01,lean=6); c.touch(g-.12,'R',col,.16,'claw'); c.do(g+.06,dur=.1,R=(0,-6,40,'fist',0)); y.do(g,dur=.09,lean=0,hpitch=-9,emo='shock',sh=9,ease='out'); y.do(g+.3,emo='hurt',dur=.2); c.do(g,emo='angry',dur=.12); c.do(g+.4,emo='smug',dur=.2)
    c.do(sh-.22,dur=.2,lean=-4,crouch=.05); c.do(sh,dur=.16,lean=30,at=(-.05,.42,0),emo='angry'); y.do(sh,dur=.14,lean=26,hpitch=6,emo='scared',ease='out'); y.do(sh+.14,dur=.22,lean=22,hpitch=0); y.do(W0('b07:toward'),dur=.4,lean=24,look=(.6,-.5)); c.touch(sh+.06,'L',lambda t:y.bone('head',t,(4,12,-20)),.2,'flat'); y.tremble(sh+.2,D,.6)
    stream(s); s.sfx(0,'faucet',-9); s.sfx(g,'sigh_cloth',5); s.sfx(g,'thump',-6); s.sfx(sh,'whoosh_fast',0); s.sfx(sh+.05,'thump',-1); s.shake(sh,16,.35)
    def f(c_,t): x,yy,p=bpx(y,'neck',(0,-2,-12))(g); PR.burst(c_,x,yy,t-g,r=p*.32,n=9,col='ffffff')
    s.prop(f,'mid'); ap(s,0,0,.80,1.22,1.45); ap(s,g-.1,0,.72,1.30,1.95,dur=.35); ap(s,sh,0,1.02,1.12,1.45,dur=.4); ap(s,sh+.5,0,1.15,1.10,1.72,dur=D-sh-.5)
@shot('B08','b08-0.10')
def _(s):   # Come on, Glass Girl
    s.plate('rest_front',fg=False,blur=2); W0=s.T; g=W0('b08:Glass'); w=W0('b08:wash')
    y=s.actor('tum',px=(980,1660),ppm=850,yaw=14,emo='worried',gl=1,look=(.2,-.6),order=1); y.do(-1,dur=.01,lean=16,hpitch=8,sh=6); y.tremble(0,s.dur,.5)
    c=s.actor('chloe',px=(1500,1690),ppm=850,yaw=-20,emo='smug',look=(-.5,-.1),order=0,lean=6); c.do(-1,dur=.01,hroll=-8); c.touch(-1,'R',lambda t:y.bone('neck',t,(13,-2,6)),.01,'fist'); c.do(g-.05,dur=.2,emo='grin',hroll=5,lean=9); y.do(g+.1,dur=.2,emo='ashamed'); c.do(w-.1,dur=.25,emo='smug',L=(16,-4,28,'open',-30),hroll=-6); c.do(W0('b08:embarrassment'),dur=.25,emo='wow',hroll=8); c.do(W0('b08.end')-.15,emo='angry',dur=.2); y.shake(w+.3,1,5)
    s.sfx(0,'faucet',-16); s.cam(0,1240,560,1.28); s.cam(0,1250,530,1.46,dur=s.dur,ease='lin')
