import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
def ec(s,**k): d=dict(x=1130,y=1600,ppm=900,blur=5,z0=1.20,z1=1.34,cy=.42,yaw=-10,emo='worried',gl=1,pack=1,tug=.4,look=(-.4,.2)); d.update(k); return cu(s,'corner_wall','tum',**d)
def farm(s,y,seed=2,x=430,yy=1800):
    k=s.actor('kira',px=(x,yy),ppm=960,yaw=62,emo='angry',look=(.8,0),smear=1,smw=1.3,order=3); k.touch(-1,'R',lambda t:y.bone('neck',t,(12,-5,13)),.01,'fist'); idle(k,seed,s.dur); return k
@shot('E01','e01-0.14')
def _(s):   # please
    y=ec(s); farm(s,y); y.sob(0,s.dur+1,1.2); y.do(.05,dur=.25,hroll=7,emo='sad'); y.wob(0,s.dur,'sway',.8,9); s.sfx(0,'breath',-4)
@shot('E02','e02-0.12')
def _(s):   # the voice shakes; the other hand has had enough of a brick
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; q=W0('e02:forcing')-.05; wallcrack(s,4.72,3.55,1.45,lambda t:1,5,50); y,k=pinned(s,h=.24,face='sad'); y.sob(0,q,1.); y.touch(-.9,'L',lambda t:(5.12,3.42,1.02),.01,'claw'); y.do(q,dur=.25,emo='worried',look=(-.2,-.9)); y.wob(q,D+1,'sway',1.1,8); y.wob(q,D+1,'hroll',2.4,6); bx=lambda t:pk(s,5.12,3.38,1.02); s.prop(lambda c,t:(lambda x,yy,p:(c.save(),c.translate(x,yy),c.scale(p/100,p/100),crackd(c,smooth((t-q)/.7),9,20,7,1.2),c.restore()))(*bx(t)),'back')
    for i in range(7): fallp(s,lambda c,t,i=i:R(c,-2.4,-1.8,4.8+i%2,3.6,.6,['a84e36','d9795a','f0d9b0'][i%3],1.1),(5.08+.03*i,3.3,1.0),(-.15+.08*i,-.25-.05*(i%3),.25),q+.15+.22*i,spin=200-70*i)
    s.prop(lambda c,t:dust(c,*bx(t)[:2],(t-q-.1)%.9,34,6,'f3d9c0') if t>q+.1 else None,'mid'); s.sfx(q,'crack3',0); [s.sfx(q+.45+.25*i,'clink',-14) for i in range(6)]; s.sfx(q+.1,'crinkle1',-6); ap(s,0,4.62,3,1.42,2.3); ap(s,.03,4.62,3,1.42,2.45,dur=q); ap(s,q+.05,4.96,3,1.20,2.9,dur=.7)
@shot('E03','e03-0.14')
def _(s):   # let me go
    W0=s.T; y=ec(s,z0=1.12,z1=1.34,yaw=-16); k=farm(s,y,4); y.do(-1,dur=.01,pose='clasp'); y.sob(0,s.dur+1,.8); y.do(W0('e03:see')-.1,dur=.25,yaw=6,look=(.1,.3),hroll=-6); y.do(W0('e03:please')-.08,dur=.18,emo='cry',yaw=-14,lean=7,hroll=7,look=(-.5,.3)); y.wob(W0('e03:please'),s.dur,'hpitch',5,3); k.do(W0('e03:please')+.3,dur=.3,emo='smug'); s.sfx(W0('e03:please')-.1,'breath',-4)
@shot('E04','e04-0.10')
def _(s):   # they think it is the funniest thing
    s.plate('corner_wall'); s.cx0=4.7; D=s.dur; wallcrack(s,4.72,3.55,1.45,lambda t:1,5,50); y,k=pinned(s,h=.24,face='sad',kemo='laugh'); y.do(-1,dur=.01,look=(0,-.8)); L=crew(s,((3.15,2.65,44),(2.6,2.95,40),(5.55,2.5,-50),(6.2,2.85,-46)),'laugh'); L[0].do(-1,dur=.01,pose='tummy'); L[1].do(-1,dur=.01,pose='pointout'); L[1].do(-1,dur=.01,R=(14,2,34,'point',0)); L[2].do(-1,dur=.01,R=(6,8,30,'grip',0)); L[2].hold(-1,'R',phonep(1,True,lambda:1)); L[3].do(-1,dur=.01,pose='tummy',lean=10); [a.laugh(-.5,D+1,1.7) for a in L+[k]]; L[3].wob(0,D+1,'lean',8,1.2); L[0].wob(0,D+1,'lean',7,1.4); s.sfx(0,'crowd_laugh',2); ap(s,0,4.6,3,1.14,1.75); ap(s,.04,4.55,3,1.08,1.36,dur=D)
@shot('E05','e05-0.12')
def _(s):   # the sneer
    W0=s.T; y=cu(s,'corner_wall','j4',x=1100,y=1600,ppm=880,blur=5,z0=1.16,z1=1.30,cy=.42,yaw=-34,emo='smug',look=(-.6,.1),speaker='J4'); y.do(-1,dur=.01,pose='crossed'); y.do(.02,dur=.2,hroll=5,browd=6); y.do(W0("e05:she's")-.06,dur=.2,yaw=-8,emo='disgust',look=(0,0)); y.touch(W0('e05:cry')-.12,'R',lambda t:y.bone('head',t,(-23,-6+5*math.sin(t*16),8)),.18,'fist'); s.sfx(0,'whoosh_soft',-8)
@shot('E06','e06-0.10')
def _(s):   # and Kira gets bored
    s.plate('corner_wall'); s.cx0=4.7; D=s.dur; wallcrack(s,4.72,3.55,1.45,lambda t:1,5,50); y,k=pinned(s,h=.24,face='sad',kemo='smug'); j=s.actor('j4',(6.0,2.7,0),yaw=-48,emo='laugh',look='tum',pose='hips',speaker='J4'); j.laugh(0,D+1); k.do(.1,dur=.3,hyaw=20,look=(.9,.1)); k.do(.75,dur=.3,emo='bored',hyaw=0,look='tum'); ap(s,0,4.95,3,1.20,1.75); ap(s,.03,4.85,3,1.22,1.9,dur=D); s.sfx(0,'crowd_laugh',-14)
@shot('E07','e07-0.12')
def _(s):   # dropped
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; d=W0('e07:drops')+.10; l=d+.22; wallcrack(s,4.72,3.55,1.45,lambda t:1,5,50); y,k=pinned(s,h=.24,face='scared',kemo='bored',sit=.12,sitting=0); k.touch(d,'R',None,.2); k.touch(d,'L',None,.2); k.do(d,dur=.25,pose='hips',lean=0,twist=-6); y.touch(d,'L',None,.12); y.do(d,dur=.16,emo='shock',R=(9,-14,24,'open',0),L=(24,8,10,'open',0)); y.do(d,dur=.22,ease='in',lift=0,fRp=0,fLp=0); y.do(l,dur=.10,ease='out',crouch=.75,lean=18); y.do(l+.10,dur=.18,ease='in',sitting=1,seat=.12,fwd=36,lean=-4,flift=0,fpit=35,crouch=0,at=(4.86,2.95,0)); y.do(l+.30,dur=.2,emo='hurt',lean=10); y.do(l+.12,dur=.16,pose='rest'); y.touch(l+.12,'R',(4.52,2.72,.03),.14,'flat'); y.touch(l+.12,'L',(5.26,2.78,.03),.14,'flat'); y.do(l+.12,dur=.2,yaw=16)
    s.prop(lambda c,t:dust(c,*pk(s,4.86,2.7,0)[:2],t-l-.24,90,12,'fff3dc'),'mid'); y.do(l+.30,dur=.05,gly=2) ; s.sfx(d,'whoosh_soft',2); s.sfx(l,'shoe_squeak',-4); s.sfx(l+.26,'thump',5); s.shake(l+.26,12,.3); ap(s,0,4.7,3,1.24,1.8); ap(s,d,4.72,2.9,.86,1.75,dur=.45); ap(s,l+.3,4.76,2.9,.76,1.95,dur=1)
@shot('E08','e08-0.12')
def _(s):   # the bag goes swimming
    s.plate('corner_gut'); s.cx0=2.4; W0=s.T; D=s.dur; h=W0('e08:kicks')+.10; l=h+.62; k=kira(s,(3.25,1.35,0),yaw=-50,emo='smug',look=(-.2,-.8),smw=1.3,pose='hips'); y=ty(s,(4.05,1.75,0),yaw=-40,emo='shock',look=(-.8,-.2),pack=0,sit=.12,sitting=1,seat=.12,fwd=36,lean=6,fpit=35); y.do(h+.2,dur=.25,L=(10,2,34,'open',0),emo='worried'); y.do(l,dur=.2,emo='sad'); k.do(h-.26,dur=.18,fRf=-30,fRu=12,fRp=-30,lean=6,twist=14); k.do(h-.07,dur=.11,ease='in',fRf=52,fRu=30,fRp=10,lean=-10,twist=-12); k.do(h+.22,dur=.35,fRf=0,fRu=0,fRp=0,lean=0,twist=0)
    A=(2.86,1.10,.05); B_=(2.42,-.22,-.10)
    def bag(c,t):
        if t<h: X=A; r=0; m=0
        else: u=clamp((t-h)/(l-h)); X=(lerp(A[0],B_[0],u),lerp(A[1],B_[1],u),lerp(A[2],B_[2],u)+2.3*u*(1-u)); r=-405*u; m=smooth((t-l)/.12)
        x,yy,p=pk(s,*X); bob=6*math.exp(-3*max(0,t-l))*math.sin(18*(t-l)) if t>l else 0; c.save(); c.translate(x,yy+bob); c.rotate(r+(4*math.sin(t*2.2) if t>l else 0)); c.scale(p/100*1.05,p/100*1.05); 
        if t>l: c.clipRect(sk.Rect.MakeXYWH(-90,-90,180,82))if False else None
        groundbag(c,1.0,m); c.restore()
        if t>l: x,yy,p=pk(s,B_[0],B_[1]-.10,-.10); c.save(); c.translate(x,yy); c.scale(p/100,p/100); [c.drawOval(sk.Rect.MakeXYWH(-(30+22*j)*(1+(t-l)*.2),-(7+5*j),(60+44*j)*(1+(t-l)*.2),14+10*j),stroke('c9a07c',1.4,.7/(1+j))) for j in range(2)]; w_=spline([(-34,-3),(-14,-7),(8,-5),(34,-4),(24,8),(-22,9)],True,.16); c.drawPath(w_,fill('9a6540',.9)); c.restore()
    s.prop(bag,'front'); src=lambda t:pk(s,B_[0],B_[1]-.05,-.05); splashes(s,[(l,src,3.2,40,-90,56),(l+.04,src,2.2,24,-90,80)],col='7a5240',big=1.7,layer='front'); s.sfx(h-.12,'whoosh_fast',-2); s.sfx(h,'thump',5); s.sfx(l,'splash',7); s.sfx(l,'splat',2); s.shake(h,7,.2); s.shake(l,9,.3); s.prop(lambda c,t:PR.burst(c,*pk(s,*A)[:2],t-h,r=170,n=12,col='ffffff'),'mid'); ap(s,0,2.95,1.2,.62,1.25); ap(s,h,2.55,.3,.46,1.45,dur=.55); ap(s,l+.05,2.46,-.1,.26,1.95,dur=1.1)
@shot('E09','e09-0.10')
def _(s):   # off they go
    s.plate('corner_long'); s.cx0=4; D=s.dur; W0=s.T; k=kira(s,(4.1,1.85,0),yaw=180,emo='smug',smear=0); q=((5.0,1.05),(4.6,2.55),(5.5,1.5),(5.5,2.95)); Z=[s.actor(n,(X,Y,0),yaw=180,emo='smug',speaker=n.upper(),seed=i+3) for i,(n,(X,Y)) in enumerate(zip(JK,q))]; k.walk(-.6,D+.9,(1.0,1.85,0),turn=180); [a.walk(-.55+.06*i,D+.9,(X-3.0,Y,0),turn=180) for i,(a,(X,Y)) in enumerate(zip(Z,q))]; s.sfx(0,'footsteps_walk',0); s.sfx(.8,'footsteps_walk',-2); ap(s,0,3.4,1.8,1.2,1.30); ap(s,.03,2.6,1.8,1.2,1.55,dur=D)
@shot('E10','e10-0.10')
def _(s):   # Tripwire
    W0=s.T; q=W0('e10:tripwire')-.06; D=s.dur; y=cu(s,'corner_long','kira',x=1050,y=1700,ppm=880,blur=5,z0=1.16,z1=1.32,cy=.42,yaw=138,hyaw=-62,emo='smug',look=(-.2,0)); y.wob(-1,D+1,'bob',2.2,1.9); y.wob(-1,D+1,'sway',2.2,.95); y.do(0,dur=.3,hyaw=-78); y.do(q,dur=.18,emo='grin',hroll=7); y.do(q+.10,dur=.2,R=(24,12,10,'peace',0)); y.do(q+.55,dur=.3,emo='laugh'); y.do(q+.62,dur=.2,mopen=0); s.sfx(0,'footsteps_walk',-6); s.sfx(q+.05,'whoosh_soft',-4); s.sfx(q+.6,'crowd_laugh',-6)
