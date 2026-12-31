import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
def nh(s,at,**k): d=dict(emo='happy'); d.update(k); return s.actor('noah',at,**d)
def bootl(s,a,layer='mid'):
    """grey walking boot on Noah's left foot"""
    def f(c,t):
        x,y,p=bpx(a,'anL',(0,0,0))(t); k=p/100; c.save(); c.translate(x,y); c.scale(k,k); g=sk.Path(); g.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-6.6,-19,6.6,7.5),3,3)); g2=sk.Path(); g2.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-8.6,1.2,10.6,8.6),3.4,3.4))
        for q in(g,g2): c.drawPath(q,stroke(INK,3.))
        c.drawPath(g,fill('6f7690')); c.drawPath(g2,fill('59607c')); R(c,-9,7.4,20,2.6,1.2,'eef2fb',1.4); [R(c,-7,-15+i*6.2,14,2.8,1,'c9d2e4',1.1) for i in range(3)]; c.restore()
    s.prop(f,layer)
@shot('G01','g01-0.14')
def _(s):   # the next morning
    s.plate('oak_midc'); s.cx0=.8; W0=s.T; D=s.dur; q=W0('g01:hallway')-.3; s.fade(0,.6,1,0,col='fff4d8'); L=[]
    for i,(X,Y,yw,sd,X2) in enumerate(((-1.7,1.6,70,4,1.0),(2.9,1.9,-70,12,.2),(-2.6,1.2,70,31,.2),(3.6,1.3,-70,22,1.1))): a=s.actor('viewer',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo=('happy','curious','warm','happy')[i],look=(.4 if yw>0 else -.4,0),speaker=f'ST{i}',order=1 if Y>1.5 else 3,seed=i+4); mq(a); a.walk(-.3+.15*i,D+.6,(X2 if i%2 else X2+.4,Y,0)); L.append(a)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeLinear([(300,0),(1200,1080)],[skc('ffe7b0',.14),skc('ffe7b0',.02)]))),'screen'); s.sfx(.05,'bell',-6); s.sfx(.6,'class_murmur',-2); s.sfx(.9,'footsteps_walk',-8); ap(s,0,.6,2,1.35,1.12); ap(s,.03,.95,2,1.25,1.42,dur=D)
@shot('G02','g02-0.14')
def _(s):   # same lockers, same cardigan
    hall7(s); W0=s.T; D=s.dur; c0=W0('g02:cardigan')-.5; y=s.actor('tum',(7.7,1.35,0),yaw=70,emo='gentle',look=(.4,0),order=4,pack=1); y.walk(-.2,c0-.2,(9.8,1.35,0),turn=6); y.do(c0,dur=.3,look=(-.2,-.7),emo='warm'); y.do(c0+.1,dur=.35,ease='back',R=(15,-18,12,'pinch',0),L=(15,-18,12,'pinch',0)); y.do(c0+1.,dur=.3,look=(0,0)); y.do(c0+1.05,dur=.3,pose='rest'); [s.sfx(.1+.5*i,'footsteps_walk',-6) for i in range(4)]; s.sfx(c0+.1,'sigh_cloth',-2); s.sfx(.2,'class_murmur',-8); s.sfx(c0+.7,'coin_ding',-12); ap(s,0,8.3,1.4,1.2,1.7); ap(s,.03,9.8,1.4,1.2,1.9,dur=c0); ap(s,c0,9.8,1.4,1.15,2.7,dur=.7)
@shot('G03','g03-0.12')
def _(s):   # Noah and the marker
    hall7(s); W0=s.T; D=s.dur; h=W0('g03:hops')-.1; k=W0('g03:Sharpie')-.5; e=W0('g03:asks')-.05; y=s.actor('tum',(10.3,1.35,0),yaw=-40,hyaw=12,emo='curious',look=(-.5,0),order=4,pack=1); n=nh(s,(7.5,1.3,0),yaw=56,hyaw=-10,look=(.6,0),order=5); mq(n); bootl(s,n); T=[h+.42*i for i in range(4)]; X=[7.5,7.95,8.4,8.85,9.25]
    for i,t in enumerate(T): n.jump(t,.17,.36); n.do(t,dur=.36,ease='lin',at=(X[i+1],1.3,0)); n.do(t,dur=.18,fLf=20,fLu=22,lean=9,R=(26,8,6,'open',0),L=(26,4,6,'open',0)); n.do(t+.22,dur=.16,fLf=6,fLu=4,lean=3); s.sfx(t+.36,'thump',-4); s.sfx(t+.38,'clink',-12)
    n.do(T[-1]+.45,dur=.25,fLf=0,fLu=0,pose='rest'); n.do(k,dur=.28,ease='back',L=(30,4,22,'grip',0)); n.hold(k,'L',marker(1.45,1)); n.do(k,dur=.2,emo='grin'); mq(n,k+.02,1); s.prop(lambda c,t:PR.sparkle(c,*bpx(n,'wrL',(4,16,0))(t)[:2],80*math.sin(math.pi*clamp((t-k-.15)/.55)),1,'ffffff'),'mid'); y.do(k+.2,dur=.25,look=(-.5,.1),emo='happy'); mq(y,k+.22); n.do(e+.2,dur=.4,fLf=34,fLu=18,look=(.3,-.6),R=(6,-28,24,'point',0)); n.do(e+1.1,dur=.3,look=(.6,.1),R=(8,-20,16,'relax',0)); y.do(e+.4,dur=.3,look=(-.5,-.7)); s.sfx(k+.05,'pop',-2); s.sfx(k+.2,'coin_ding',-10); ap(s,0,8.6,1.4,1.12,1.42); ap(s,.03,9.4,1.4,1.12,1.85,dur=T[-1]+.4); ap(s,k-.1,9.6,1.4,1.2,2.4,dur=.6)
@shot('G03b','g03:plastic-0.12')
def _(s):   # signed
    s.plate('oak_floor',blur=5); W0=s.T; D=s.dur
    def f(c,t):
        c.save(); c.translate(960,1010); c.rotate(-4); b=sk.Path(); b.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-300,-1000,250,40),90,90)); g=sk.Path(); g.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-340,-230,520,60),110,110)); [c.drawPath(q,stroke(INK,18)) for q in(b,g)]; c.drawPath(b,fill('fdfcff')); c.drawPath(g,fill('fdfcff')); c.drawPath(poly([(170,-1000),(250,-1000),(250,-200),(170,-200)]),fill('d9d6ee',.8)); [c.drawPath(spline([(-296,-840+i*150),(-20,-805+i*150),(246,-840+i*150)],False),stroke('d9d6ee',8)) for i in range(4)]; R(c,-345,30,870,60,28,'6f7690',9)
        for x,y,r,q in((-190,-700,30,'ee5f7a'),(130,-740,24,'4f86d8')): c.drawCircle(x,y,r,stroke(q,9)); c.drawCircle(x-9,y-5,3.6,fill(q)); c.drawCircle(x+9,y-5,3.6,fill(q)); c.drawPath(spline([(x-10,y+7),(x,y+13),(x+10,y+7)],False),stroke(q,5))
        S_=[(-150,-470)]+[(110*math.sin(a)**3*1.0-20,-470-8.2*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in np.linspace(0,6.283,40)]; H=S_[1:]; u=clamp((t-.15)/.9); m=max(2,int(len(H)*u)); c.drawPath(spline(H[:m],False),stroke('2b2838',17)); p=H[m-1]
        G=[(-62,-478),(-22,-478)]; v=clamp((t-1.1)/.5); 
        if v>0: [c.drawCircle(x,-478,25*min(1,v*2.2-(.6 if i else 0)) if v*2.2-(.6 if i else 0)>0 else .01,stroke('2b2838',11)) for i,x in enumerate((-58,22))]; c.drawPath(poly([(-34,-478),(-2,-478)],False),stroke('2b2838',9)) if v>.8 else None; p=(lerp(-58,40,v),-478)
        tip=p; c.restore(); q=math.radians(-4); X=960+tip[0]*math.cos(q)-tip[1]*math.sin(q); Y=1010+tip[0]*math.sin(q)+tip[1]*math.cos(q); w=smooth((t-1.75)/.3); X+=260*w; Y-=60*w
        bighand(c,CL,X+232,Y-272,17,128,'pinch',side='R',sleeve='a9b0c4'); c.save(); c.translate(X,Y); c.rotate(38); R(c,-17,-330,34,300,12,'2b2838',10); c.drawPath(poly([(-12,-32),(12,-32),(5,0),(-5,0)]),stroke(INK,8)); c.drawPath(poly([(-12,-32),(12,-32),(5,0),(-5,0)]),fill('4a4660')); c.drawRect(sk.Rect.MakeXYWH(-9,-310,7,250),fill('ffffff',.35)); c.restore(); None
    s.prop(f,'screen'); s.sfx(.15,'phone_typing',-14) if 0 else None; s.sfx(.15,'sigh_cloth',-4); s.sfx(.6,'sigh_cloth',-6); s.sfx(1.1,'slide',-10); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.48,1.12,dur=D)
def picked(s): pass
@shot('G04','g04-0.12')
def _(s):   # picked last
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; q=W0('g04:injured')-.15; s.grade(sat=.62); y=s.actor('tum',(1.1,2.4,0),yaw=0,emo='sad',look=(0,-.4),order=4); n=nh(s,(-.15,2.5,0),yaw=6,emo='worried',look=(0,0),order=3,scale=1.0); bootl(s,n); n.do(-1,dur=.01,R=(20,-22,8,'grip',0)); m=s.actor('viewer',(-1.35,2.45,0),cast=crowd_look(17),yaw=8,emo='hurt',look=(0,-.1),order=3,speaker='ST9'); m.do(-1,dur=.01,L=(-8,-16,20,'fist',0)); s.prop(lambda c,t:(lambda b,e_:(c.drawPath(limb([b[:2],e_[:2]],[b[2]*.075,b[2]*.075]),stroke(INK,6)),c.drawPath(limb([b[:2],e_[:2]],[b[2]*.075,b[2]*.075]),fill('ffffff'))))(bpx(m,'elL',(0,0,3))(t),bpx(m,'wrL',(0,0,3))(t)),'mid')
    [a.do(q+.35*i,dur=.4,ease='smooth',at=(a.pos.at(0)[0]-3.6,a.pos.at(0)[1],0)) if 0 else a.walk(q-.1+.3*i,q+1.5+.3*i,(-4.6,a.pos.at(0)[1],0)) for i,a in enumerate((m,n))]; y.do(q+.5,dur=.4,look=(-.6,0)); y.do(q+1.5,dur=.4,look=(0,-.8)); y.sob(0,.01,.1); s.sfx(.1,'whistle_coach',-10); s.sfx(q,'footsteps_walk',-8); s.sfx(q+1.0,'sad_hit',-8); ap(s,0,-.1,2.4,.90,2.1); ap(s,q+.4,.95,2.4,.85,2.9,dur=1.3)
CO=(('coach',None,'3f7fe0'),('viewer',1,'ee5f7a'),('viewer',2,'3fa96a'))
def coachl(i): return LOOKS['coach'] if i==0 else Look(**{**LOOKS['coach'].__dict__,'hat':('ee5f7a','3fa96a')[i-1],'top':('ee5f7a','3fa96a')[i-1],'sleeve':('ee5f7a','3fa96a')[i-1],'pants':('6a2a4a','2a5a3f')[i-1],'stache':0,'belly':(0,2)[i-1],'fem':(1,0)[i-1],'lash':(1,0)[i-1],'hair':('6b3a22','e9c877')[i-1],'hairhi':('a8663f','fff0b8')[i-1],'h':(1.05,1.14)[i-1]})
def clip_(c): R(c,-9,-24,18,24,1.6,'c98a4a',2.2); R(c,-7,-21,14,19,.8,'fffdf6',1.); [c.drawPath(poly([(-5,-17+i*4),(5,-17+i*4)],False),stroke('a9b0c4',1.2)) for i in range(4)]; R(c,-3.5,-26,7,4,1.2,'c9d2e4',1.4)
@shot('G04b','g04:student-0.16')
def _(s):   # wanted by every coach
    hall7(s); W0=s.T; D=s.dur; y=s.actor('tum',(9.8,1.05,0),yaw=0,emo='shock',look=(0,0),order=6,pack=1,mopen=0); C=[]
    for i,(X,yw) in enumerate(((8.55,50),(11.05,-50),(9.25,30),)): 
        g=1 if yw>0 else -1; a=s.actor('viewer',(X-g*2.6 if i<2 else 7.2,1.5+.25*(i==2),0),cast=coachl(i),yaw=yw,emo='happy',look=(.6*g,.0),speaker=f'CO{i}',order=4 if i<2 else 3); mq(a); a.walk(-.1+.25*i,.95+.3*i,((8.72,11.0,9.35)[i] if i<2 else 10.35,1.5+.25*(i==2),0),run=True,turn=(50,-50,-20)[i]); k=1.05+.35*i; a.do(k,dur=.25,ease='back',**{('L' if g>0 else 'R'):(26,6,24,'grip',0)}); a.hold(k,'L' if g>0 else 'R',lambda c,a=None,h=None,ang=0:(c.translate(0,8),clip_(c))) ; a.wob(k+.2,D+1,'bob',1.2,3+.3*i); s.sfx(k,'pop',-6); C.append(a)
    y.do(1.0,dur=.2,look=(-.7,.1)); y.do(1.6,dur=.2,look=(.7,.1)); y.do(2.2,dur=.2,look=(.3,.2),emo='nervous'); mq(y,2.22); s.sfx(.1,'footsteps_run',4); s.sfx(1.3,'whistle_coach',-10); s.sfx(.9,'class_murmur',-4); s.shake(.9,4,.2); ap(s,0,9.8,1.4,1.2,1.7); ap(s,.03,9.8,1.4,1.25,2.2,dur=D)
def vball(c,r=9.,a=0.): c.save(); c.rotate(a); p=sk.Path(); p.addCircle(0,0,r); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('ffffff')); c.clipPath(p,sk.ClipOp.kIntersect,True); [(c.save(),c.rotate(120*i),c.drawPath(spline([(0,0),(r*.5,-r*.5),(r*.3,-r*1.2)],False),stroke('4f86d8',1.4)),c.drawPath(spline([(0,0),(r*.9,-r*.1),(r*1.1,-r*.8)],False),stroke('f2b33d',1.4)),c.restore()) for i in range(3)]; c.restore()
@shot('G05','g05-0.10')
def _(s):   # volleyball
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; j=.42; y=s.actor('tum',(-.55,2.0,0),yaw=40,emo='determined',look=(.4,.5),order=5); y.jump(j-.18,.45,.6); y.do(j-.25,dur=.2,R=(16,34,-8,'open',0),L=(20,24,14,'open',0)); y.do(j-.02,dur=.10,ease='in',R=(6,20,36,'open',0),twist=14); B0,B1=(-.16,1.9,1.66),(3.0,3.6,.1)
    bp=lambda t:(lerp(-.9,B0[0],clamp((t)/j)),1.9,lerp(3.1,B0[2],clamp(t/j)**1.4)) if t<j else tuple(lerp(B0[k],B1[k],clamp((t-j)/.22)) for k in range(3))
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),c.scale(q[2]/100,q[2]/100),vball(c,10,t*500),c.restore()))(pk(s,*bp(t))) if t<j+.22 else (PR.burst(c,*pk(s,*B1)[:2],t-j-.22,r=260,n=14,col='ffffff')),'mid'); s.prop(lambda c,t:c.drawPath(limb([pk(s,*B0)[:2],pk(s,*bp(t))[:2]],[4,24]),fill('ffffff',.6)) if j<t<j+.26 else None,'mid'); s.sfx(j-.05,'whoosh_fast',2); s.sfx(j,'catch',4); s.sfx(j+.22,'thump',6); s.shake(j+.22,12,.3); ap(s,0,-.1,2.2,1.35,2.2); ap(s,j+.05,.7,2.4,1.1,1.7,dur=.3)
@shot('G05b','g05:track-0.12')
def _(s):   # track
    s.plate('track_side'); s.cx0=0; W0=s.T; D=s.dur; Y=1.3; y=s.actor('tum',(-3.0,Y,0),yaw=66,emo='determined',look=(.7,0),order=5); y.walk(-.2,1.15,(3.6,Y,0),run=True); L=[s.actor('viewer',(-2.6-.35*i,2.1+.55*i,0),cast=crowd_look(20+i),yaw=66,emo='worried',look=(.7,0),speaker=f'R{i}',order=2-i) for i in(0,1)]; [(mq(a),a.walk(-.2,2.2,(1.6-.4*i,2.1+.55*i,0),run=True)) for i,a in enumerate(L)]; speed(s,.5,.5,0,1.2,a=.5); s.prop(lambda c,t:[dust(c,*pk(s,-2.4+.75*i,Y,.03)[:2],t-.02-.15*i,54,7,'ffd9c8') for i in range(8) if t>.02+.15*i],'mid'); s.prop(lambda c,t:(c.drawPath(spline([pk(s,2.35,.6,1.05)[:2],(lambda b:(max(b[0],pk(s,2.35,Y,1.05)[0]),b[1]))(bpx(y,'chest',(0,0,10))(t)),pk(s,2.35,2.4,1.05)[:2]],False),stroke(INK,16)),c.drawPath(spline([pk(s,2.35,.6,1.05)[:2],(lambda b:(max(b[0],pk(s,2.35,Y,1.05)[0]),b[1]))(bpx(y,'chest',(0,0,10))(t)),pk(s,2.35,2.4,1.05)[:2]],False),stroke('ff5d73',10))) if t<1.05 else None,'mid'); s.sfx(0,'footsteps_run',6); s.sfx(.05,'whoosh_fast',4); s.sfx(1.0,'crowd_cheer',-2); ap(s,0,-1.6,1.5,1.2,1.55); ap(s,.03,2.2,1.5,1.2,1.55,dur=1.1); ap(s,1.2,2.9,1.5,1.2,1.7,dur=1.)
def kilnd(c):
    """big brick kiln with a little glowing window, origin bottom centre, cm"""
    [R(c,x,-10,7,10,1,'3a4070',2.4) for x in(-34,27)]; R(c,-42,-92,84,84,5,'c9d2e4',3.4); R(c,-42,-92,14,84,3,'eef2fb',0) ; R(c,28,-90,12,80,3,'9aa6c4',0); R(c,-31,-80,62,60,4,'8f9bb8',2.6)
    for j in range(5):
        for i in range(5): x=-29+i*12.4-(5 if j%2 else 0); 
        [R(c,max(-29,-29+i*12.4-(6 if j%2 else 0)),-78+j*11.4,11 if not(j%2 and i==0) else 6,10,1,('e08a5a','d9774a','eb9a68')[(i+j)%3],0) for i in range(5)]
    c.drawCircle(0,-50,10,stroke(INK,3)); c.drawCircle(0,-50,10,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeRadial((0,-50),10,[skc('fff3a0'),skc('ff8a3a')]))); R(c,33,-62,5,22,2,'e2574c',2.); [c.drawCircle(-36,-20-i*8,2,fill(q)) for i,q in enumerate(('ee4a4a','ffd23f','4fc06a'))]; R(c,-46,-98,92,9,3,'b4bfd4',3.)
ART=Look(**{**LOOKS['mom'].__dict__,'hair':'c4a8e0','hairhi':'eadcff','style':'bun','outfit':'cardi','top':'3fa9a0','inner':'ffe05a','sleeve':None,'glasses':1,'h':1.02,'pants':'7a5ab8','over':None})
@shot('G05c','g05:even-0.12')
def _(s):   # the kiln
    s.plate('art_mid'); layer(s,'cab'); s.cx0=-.2; W0=s.T; D=s.dur; l=W0('g05:move')-.25; k=W0('g05:kiln')-.15; X=.10; y=s.actor('tum',(X,1.65,0),yaw=0,emo='curious',look=(-.6,.1),order=2); a=s.actor('mom',(-1.45,1.35,0),cast=ART,yaw=34,emo='happy',look=(.6,0),order=5,speaker='ART'); mq(a); a.do(.2,dur=.3,pose='clasp'); a.do(l-.5,dur=.3,L=(30,2,22,'point',0)); a.do(k+.1,dur=.2,emo='wow',look=(.6,.3)); mq(a,k+.12); a.do(k+.1,dur=.25,pose='up'); y.do(l-.55,dur=.3,look=(0,-.6),crouch=.45,lean=10); lf=lambda t:.62*back(clamp((t-l)/.45),1.2)+.012*math.sin(t*5)*(t>l+.45)
    y.do(l,dur=.4,ease='smooth',crouch=.0,lean=-3); y.do(l+.5,dur=.3,look=(0,.1),emo='dry')
    KN=lambda t:(X,1.05,lf(t)); shad(s,lambda t:(X,1.05,lf(t)*1.2),.62,.34); at3(s,lambda t:X,1.05,lambda t:lf(t),lambda c,t:kilnd(c),'mid')
    for h,g in(('R',-1),('L',1)): y.touch(l-.35,h,lambda t,g=g:(X+g*.36,1.1,lf(t)+.12),.3,'open')
    def fn(c,t):
        for g in(-1,1): x,yy,p=pk(s,X+g*.33,1.02,lf(t)+.02); k_=p/100; r=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(x-8*k_,yy-7*k_,x+8*k_,yy+5*k_),6*k_,6*k_); c.drawRRect(r,stroke(INK,5)); c.drawRRect(r,fill('fdfcff')); [c.drawPath(poly([(x-3.8*k_+i*3.8*k_,yy-6*k_),(x-3.8*k_+i*3.8*k_,yy-1*k_)],False),stroke(INK,3)) for i in range(3)]
    s.prop(lambda c,t:fn(c,t) if t>l-.05 else None,'top'); s.prop(lambda c,t:dust(c,*pk(s,X,1.0,.03)[:2],t-l,150,12,'fff0dc') if t>l else None,'mid'); s.sfx(l,'metalcreak',-2); s.sfx(l+.05,'whoosh_soft',2); s.sfx(l+.5,'clink',-6); s.sfx(k+.2,'crowd_gasp',-12); ap(s,0,-.7,1.4,1.2,2.1); ap(s,l-.6,-.35,1.4,1.0,1.65,dur=.7); 
