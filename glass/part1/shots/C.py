import sys; sys.path.insert(0,'/root/cartoon/films/glass1b/shots')
from _pp import *
import copy
@shot('C01',42.36)
def _(s):   # spike
    s.plate('gym_net'); W0=s.T; k=W0('c01:volleyball')+.12; D=s.dur
    c=s.actor('chloe',(-1.9,2.7,0),yaw=70,emo='smug',look=(.5,.5)); c.walk(0,k-.62,(-.35,2.2,0),run=True,turn=40); j=k-.42
    c.do(j-.16,dur=.16,crouch=.35,R=(-10,-30,-14,'open',0),L=(-10,-30,-14,'open',0)); c.do(j,dur=.16,crouch=0,ease='out'); c.do(j,dur=.42,ease='out',lift=.72); c.do(j+.05,dur=.3,R=(6,34,-22,'flat',-30),L=(-4,34,22,'open',0),fRf=-16,fRu=22,fLf=-24,fLu=26,lean=-12); c.do(k-.05,dur=.10,ease='lin',R=(-4,20,36,'flat',30),L=(6,-10,6,'fist',0),lean=20,emo='angry')
    c.do(k+.10,dur=.40,ease='grav',lift=0); c.do(k+.12,dur=.36,fRf=0,fRu=0,fLf=0,fLu=0,lean=6); c.do(k+.5,dur=.14,crouch=.4); c.do(k+.64,dur=.35,crouch=0,lean=-4,pose='hips',emo='smug',yaw=12,look='cam'); c.do(k+.5,dur=.2,R=(6,-20,22,'relax',0))
    def b(c_,t):
        A=np.array([-.05,2.0,2.62]); 
        if t<k: u=(t)/k; X=lerp(1.6,A[0],u); Y=2.0; Z=1.9+4*1.35*u*(1-u)+(A[2]-1.9)*u; r=u*300
        else:
            u=t-k; T1=.24
            if u<T1: q=u/T1; X,Y,Z=lerp(A[0],.8,q),lerp(2.0,-1.4,q),lerp(A[2],.11,q); r=q*400
            else: w=u-T1; X=.8+.9*w; Y=-1.4-.9*w; Z=max(.11,.11+5.2*w-4.9*w*w); r=400+w*300
        x,y,p=pk(s,X,Y,Z)
        if k<t<k+T1 if t>=k else False:
            for i in range(5): q2=max(0,(t-k)/T1-.12*i); x2,y2,p2=pk(s,lerp(A[0],.8,q2),lerp(2.0,-1.4,q2),lerp(A[2],.11,q2)); c_.drawCircle(x2,y2,p2*.10*(1-i*.12),fill('ffffff',.35-.05*i))
        c_.translate(x,y); ball(c_,p*.115,r)
    s.prop(b,'mid'); s.sfx(k,'pop',4); s.sfx(k,'whoosh_fast',4); s.sfx(k+.24,'thump',7); s.sfx(k+.3,'crowd_cheer',-6); s.shake(k+.24,24,.45); s.sfx(.05,'footsteps_run',-6)
    s.prop(lambda c_,t:(PR.burst(c_,*pk(s,-.05,2.0,2.6)[:2],t-k,r=170,n=12),dust(c_,*pk(s,.8,-1.4,.05)[:2],t-k-.24,130,9,'ffe9c8')),'front')
    ap(s,0,-1.0,2.2,1.4,1.12); ap(s,.2,-.2,2.2,1.55,1.3,dur=k-.1); ap(s,k+.24,-.05,2.2,1.3,1.42,dur=1.1)
@shot('C02','c02-0.14')
def _(s):   # podium
    s.plate('gym_pod'); W0=s.T; m=W0('c02:track')-.05
    c=s.actor('chloe',(0,.9,.72),yaw=4,emo='smug',pose='hips',look='cam'); a=s.actor('p2',(-1.15,.9,.48),cast=crowd_look(52),yaw=14,emo='dry',look='chloe',pose='crossed'); b=s.actor('p3',(1.15,.9,.34),cast=crowd_look(21),yaw=-14,emo='bored',look='chloe',pose='rest')
    def medal(who,dx,col,t0=-9,sz=1.):
        def f(c_,t):
            if t<t0: return
            e=clamp((t-t0)/.22); x,y=who.point('neck',max(t,.05)); y-=(1-e)**2*420; sw=dx+3*math.sin(t*5+dx)*(1+3*max(0,1-(t-t0-.2)*1.6)*(t0>0)); c_.translate(x,y+6); c_.scale(2.1*sz,2.1*sz)
            for g in(-1,1): p=poly([(g*13,-10),(g*13-g*5,-10),(sw-g*1.0,30),(sw+g*3.5,30)]); c_.drawPath(p,stroke(INK,2.2)); c_.drawPath(p,fill('e6354a' if g<0 else '3f86e0'))
            c_.drawCircle(sw,39,10.5,stroke(INK,2.6)); c_.drawCircle(sw,39,10.5,fill(col)); c_.drawCircle(sw,39,7,stroke(mix(col,INK,.3),1.2)); c_.drawCircle(sw-3.2,35.6,2.6,fill('ffffff',.8)); c_.drawPath(spline([(sw-2,42),(sw,36),(sw+3,41)],False),stroke(mix(col,INK,.35),1.4))
        s.prop(f,'mid')
    medal(a,0,'d4dbea'); medal(b,0,'d98a4e'); medal(c,-9,'ffd23f'); medal(c,9,'ffd23f',m)
    c.do(m-.3,dur=.2,hpitch=12); c.do(m+.15,dur=.2,hpitch=-4,emo='grin'); c.do(m+.5,dur=.3,R=(20,24,16,'peace',0),L=(6,-18,6,'fist',0)); a.do(m+.5,look=(-.6,.3),dur=.2); s.sfx(m+.2,'coin_ding',2); s.sfx(0,'crowd_cheer',-3); s.sfx(m+.5,'whistle_coach',-9)
    q=random.Random(9); CF=[(q.uniform(0,PW),q.uniform(-900,400),q.uniform(180,360),q.uniform(0,6),q.choice(['ffd23f','e6354a','3f86e0','4fc08a','ee6fa2','ffffff'])) for _ in range(90)]
    def conf(c_,t):
        for x,y,v,ph,col in CF: yy=y+v*t*1.6; c_.save(); c_.translate(x+40*math.sin(t*3+ph),yy); c_.rotate(t*200+ph*60); c_.scale(1,abs(math.cos(t*7+ph))+.15); c_.drawRect(sk.Rect.MakeXYWH(-9,-6,18,12),fill(INK)); c_.drawRect(sk.Rect.MakeXYWH(-7,-4,14,8),fill(col)); c_.restore()
    s.prop(conf,'front'); ap(s,0,0,.9,1.35,1.12); ap(s,.1,0,.9,1.72,1.55,dur=2.6)
def throne(c,p):
    c.scale(p/100,p/100)
    def g(q,col,w=3): c.drawPath(q,stroke(INK,w*2)); c.drawPath(q,fill(col))
    for x in(-34,26): g(sk.Path().addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x,-46,9,46),3,3)),'ffc23d',1.6)
    bk=spline([(-36,-44),(-38,-120),(-30,-146),(-16,-138),(0,-160),(16,-138),(30,-146),(38,-120),(36,-44)],True,.14); g(bk,'ffc23d'); ib=spline([(-27,-46),(-28,-116),(-14,-126),(0,-138),(14,-126),(28,-116),(27,-46)],True,.12); g(ib,'d92b4b',1.3)
    for x,y in((-13,-104),(13,-104),(0,-84),(-13,-66),(13,-66)): c.drawCircle(x,y,2.4,fill(INK)); c.drawCircle(x,y,1.7,fill('ffc23d'))
    for x,y,r in((-30,-150,5),(0,-165,6.5),(30,-150,5)): c.drawCircle(x,y,r+1.6,fill(INK)); c.drawCircle(x,y,r,fill('5fd0f0')); c.drawCircle(x-1.6,y-1.6,r*.3,fill('ffffff',.9))
    g(sk.Path().addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(-38,-54,76,14),6,6)),'d92b4b',1.6)
def arms(c,p):
    c.scale(p/100,p/100)
    for x in(-46,34): q=sk.Path().addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x,-80,12,12),5,5)); c.drawPath(q,stroke(INK,3.2)); c.drawPath(q,fill('ffc23d')); q=sk.Path().addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x+2,-70,8,68),3,3)); c.drawPath(q,stroke(INK,3.2)); c.drawPath(q,fill('ffc23d'))
@shot('C03','c03-0.15')
def _(s):   # queen of the second floor
    s.plate('oak_wide'); vmshadow(s); W0=s.T; Q=W0('c03:queen')-.1; K=copy.copy(LOOKS['chloe']); K.crown=1; X=-.55; Y=.55; pp=lambda:pk(s,X,Y)
    def rug(c,t): c.drawRect(sk.Rect.MakeXYWH(-430,-34,860,68),fill(INK)); c.drawRect(sk.Rect.MakeXYWH(-430,-31,860,62),fill('d92b4b')); [c.drawRect(sk.Rect.MakeXYWH(-430,y,860,4),fill('ffc23d')) for y in(-27,23)]
    decal(s,X,.35,rug)
    def th(c,t): x,y,p=pp(); c.translate(x,y); throne(c,p*1.02)
    s.prop(th,'back'); c=s.actor('chloe',(X,Y-.12,0),cast=K,yaw=8,sit=.52,sitting=1,emo='bored',look='cam',order=3); c.do(-1,dur=.01,R=(16,-16,12,'grip',0),L=(14,-14,14,'relax',0),crown=0); c.do(Q,dur=.01,crown=1); c.do(Q-.05,dur=.12,hpitch=8); c.do(Q+.1,dur=.3,hpitch=-6,emo='smug'); c.do(Q+.6,dur=.35,R=(12,10,16,'flat',-20)); c.wob(Q+.7,s.dur,'twist',3,1.4)
    def cr(c_,t): # paper crown drops onto her head
        if t>=Q: return
        x,y=c.point('head',max(t,.05)); u=clamp((t-Q+.38)/.38)
        if u<=0: return
        c_.translate(x,y-70-430*(1-u*u)); c_.rotate(20*(1-u)); p=poly([(-52,10),(-58,-44),(-28,-14),(0,-58),(28,-14),(58,-44),(52,10)]); c_.drawPath(p,stroke(INK,9)); c_.drawPath(p,fill('ffd23f'))
    s.prop(cr,'mid'); s.sfx(Q,'pop',3); s.sfx(Q+.1,'magic_shimmer',-3)
    for nm,x,yw,sg in(('g1',-1.75,62,1),('g2',.62,-62,-1)):
        g=s.actor(nm,(x,.6,0),yaw=yw,emo='nervous',look='chloe'); g.do(-1,dur=.01,R=(2,6,34,'grip',0),L=(4,0,34,'grip',0)); g.wob(0,s.dur,'twist',12,1.5); g.wob(0,s.dur,'lean',4,1.5)
        def fan(c_,t,g=g,sg=sg): x_,y_=g.point('handR',max(t,.05)); c_.translate(x_,y_); c_.scale(2.0*sg,2.0); c_.rotate(18+24*math.sin(t*1.5*6.283)); R(c_,-3,-10,6,30,2,'8a5a3a',2.4); [ (c_.save(),c_.rotate(a),R(c_,-7,-62,14,52,7,col,2.4),c_.restore()) for a,col in((-44,'ee6fa2'),(-22,'ffd23f'),(44,'ee6fa2'),(22,'ffd23f'),(0,'5fd0c0'))]
        s.prop(fan,'mid')
    for i,(x0,x1,sd) in enumerate(((3.4,1.45,34),(-4.6,-3.0,52))): a=s.actor(f'w{i}',(x0,.3,0),cast=crowd_look(sd),yaw=-70 if i==0 else 70,emo='nervous',look='chloe'); a.walk(0,1.5,(x1,.3,0)); a.do(1.6,dur=.35,lean=34,look='down',emo='shy')
    ap(s,0,X,Y,1.35,1.75); ap(s,.35,X+.05,Y,.98,1.22,dur=2.6)
@shot('C04','c04-0.28')
def _(s):   # laughs, kicks the yogurt away
    s.plate('oak_mid'); vmshadow(s); W0=s.T; D_=s.dur; k=W0('c04:spilled')+.02
    y=s.actor('tum',(.52,.80,0),yaw=-8,sit=.10,sitting=1,emo='hurt',order=3,look='chloe'); floorsit(y,-9,fwd=22,fside=9,lean=9); y.do(-5,dur=.01,side=6,hroll=6); y.touch(-5,'L',lambda t:y.bone('chest',t,(12,-24,10)),.01,'claw'); y.touch(-5,'R',lambda t:y.bone('chest',t,(5,-29,16)),.01,'claw'); y.do(k-.1,look=(-.9,-.3),dur=.15,emo='shock'); y.do(k+.02,dur=.10,ease='out',lean=-6,lid=.9); y.do(k+.5,dur=.4,lean=9,lid=0,emo='sad'); y.wob(0,D_,'sh',2.2,1.1); c=s.actor('chloe',(.0,.95,0),yaw=-10,emo='laugh',look='cam',pose='hips',order=2); c.laugh(0,k-.7,1.3); c.do(k-.75,dur=.3,yaw=-72,emo='smug',look='down'); 
    c.do(k-.42,dur=.28,fRf=-34,fRu=14,fRp=-40,lean=8); c.do(k-.12,dur=.14,ease='grav',fRf=36,fRu=5,fRp=16,lean=-9); c.do(k+.15,dur=.2,fRf=44,fRu=22,fRp=30); c.do(k+.5,dur=.35,fRf=0,fRu=0,fRp=0,lean=0,emo='laugh',yaw=-30,look='cam'); c.laugh(k+.8,s.dur,1.2)
    px=lambda t:-.52 if t<k else -.52-.5*(1-math.exp(-5*(t-k))); py=lambda t:.95 if t<k else .95+1.0*(1-math.exp(-5*(t-k)))
    decal(s,-.52,.95,lambda c_,t:splatd(c_,1,17)); 
    for i,(q_,r_) in enumerate(((.30,9),(.62,7),(1.,10))): decal(s,-.52-.5*q_,.95+1.0*q_,lambda c_,t,q_=q_,r_=r_,i=i:splatd(c_,(t-k-.05-.16*q_)/.16,r_,5+i))
    def cup(c_,t): X,Y=px(t),py(t); x,yy,p=pk(s,X,Y,.05); c_.translate(x,yy); c_.rotate(-96-500*(1-math.exp(-5*max(0,t-k)))); c_.scale(p/100*1.5,p/100*1.5); c_.translate(0,4.5); yogurt(1,0,0)(c_) if t<k+.7 else None
    s.prop(cup,'back' if False else 'mid',None,k+.32); s.prop(cup,'back',k+.32)
    q=random.Random(5); DR=[(q.uniform(-2.6,-.6),q.uniform(.6,2.4),q.uniform(.02,.05)) for _ in range(14)]
    def dr(c_,t):
        u=t-k
        for vx,vz,r in DR:
            if u<0: continue
            T=2*vz/9.8; w=min(u,T); x,yy,p=pk(s,-.55+vx*w*.7,1.0+.5*w,max(0,vz*w-4.9*w*w)+.02); c_.save(); c_.translate(x,yy); c_.scale(1.15 if u>=T else 1,.42 if u>=T else 1); c_.drawCircle(0,0,r*p+2.5,fill(INK)); c_.drawCircle(0,0,r*p,fill('ffe3ee')); c_.restore()
    s.prop(dr,'mid'); s.sfx(k,'thump',2); s.sfx(k,'splat',2); s.sfx(k+.3,'clang',-10); s.sfx(.1,'crowd_laugh',-10); s.shake(k,20,.35); s.sfx(k-.1,'whoosh_fast',0); impact(s,k,(-.50,.95,.08),170)
    cm(s,0,.05,.9,1.0,1.75,rot=-2); cm(s,.02,.12,.9,1.0,1.95,dur=k-.8,ease='lin'); cm(s,k-.55,-.15,.95,.62,1.75,dur=.45); cm(s,k,-.25,.95,.55,1.95,dur=.12,ease='out',rot=3); cm(s,k+.45,.02,.95,.85,1.55,dur=.9,rot=0)
@shot('C05','c05-0.05')
def _(s):   # heel across the page
    s.plate('oak_floor'); W0=s.T; g=W0('c05:grinds')+.12; r=W0('c05:front')
    K=lambda t:clamp((t-g)/.18)*.35+.65*smooth((t-g-.3)/1.8)
    decal(s,-.13,.0,lambda c,t:binderd(c,K(t),smooth((t-g-.2)/1.0)),rot=lambda t:-6+4*math.sin(max(0,t-g)*7)*clamp((t-g)*3)*clamp((s.dur-.4-t)*3))
    c=s.actor("chloe",(.115,.075,0),yaw=-8,emo='smug',look='down'); c.do(-1,dur=.01,fRu=0,fLu=46,fLf=6,fLp=22,at=(.115,.075,0)); c.do(g-.16,dur=.16,ease='grav',fLu=1,fLf=6,fLp=-4)
    c.wob(g+.2,s.dur-.35,'fLp',2.5,1.15); c.wob(g+.2,s.dur-.35,'yaw',6,1.15); c.wob(g+.2,s.dur-.35,'sway',3.0,1.15); c.do(s.dur-.45,dur=.3,fLu=20,fLp=20)
    q=random.Random(7)
    SC=[(q.uniform(-1,1),q.uniform(-1,1),q.uniform(0,2.0),q.uniform(5,12)) for _ in range(16)]
    def scr(c_,t): # paper bits
        for vx,vy,d,sz in SC:
            u=t-g-.1-d
            if 0<u<1.2: x,y,p=pk(s,.02+.32*vx*u,-.02+.26*vy*u,max(0,.9*u-1.4*u*u)); c_.save(); c_.translate(x,y); c_.rotate(u*300*vx); c_.drawPath(poly([(-sz,-sz*.7),(sz,-sz*.4),(sz*.5,sz*.8)]),stroke(INK,3)); c_.drawPath(poly([(-sz,-sz*.7),(sz,-sz*.4),(sz*.5,sz*.8)]),fill('ffffff',1)); c_.restore()
    s.prop(scr,'front'); s.sfx(g,'thump',5); [s.sfx(g+.2+.45*i,'crinkle%d'%(1+i%4),3) for i in range(7)]; s.sfx(r+.2,'seam_rip',0); s.shake(g,30,.4); s.shake(g+.9,8,.3); s.shake(g+1.8,8,.3)
    cm(s,0,.0,.05,.05,1.35); cm(s,g-.02,.05,.03,.05,1.75,dur=.10,ease='out'); cm(s,g+.12,.05,.03,.05,2.15,dur=s.dur-g-.2,rot=4)

def grabbed(s,y,c,off=(-7,-1,-6),t=-1,d=.01,sh='fist'): c.touch(t,'R',lambda tt:y.bone('neck',tt,off),d,sh)
@shot('C06','c06-0.2')
def _(s):   # she reaches for her binder; a hand lands on the back of the cardigan
    s.plate('oak_side'); vmshadow(s); W0=s.T; D=s.dur; g=W0('c06:grabs')+.08; p=W0('c06:back'); ov=W0('c06:oversized'); q=W0('c06:cardigan')
    y=s.actor('tum',(.10,1.05,0),yaw=62,sit=.15,sitting=1,emo='sad',order=3,look=(.5,-.5)); floorpose(y,-9,'prone'); y.do(-8,dur=.01,hyaw=-30); y.touch(-5,'L',(.62,1.22,.03),.01,'flat'); y.touch(-5,'R',(.50,.88,.03),.01,'flat'); y.touch(0,'R',(.80,.84,.10),g-.05,'open')
    y.do(0,dur=g,ease='lin',at=(.17,1.05,0)); c=s.actor('chloe',(-1.55,.95,0),yaw=70,emo='smug',look='tum',order=2); c.walk(-.25,g-.16,(-.66,.98,0),turn=64); c.do(g-.26,dur=.24,lean=36,crouch=.22,fRf=12,fLf=-10,emo='angry'); grabbed(s,y,c,(-6,-6,-8),g-.20,.20,'claw')
    c.do(g,dur=.08,R=(4,-10,30,'fist',0)); c.touch(g+.02,'R',lambda t:y.bone('neck',t,(-7,-5,-9)),.05,'fist'); s.sfx(g,'sigh_cloth',6); s.sfx(g-.12,'whoosh_fast',0); s.sfx(g,'thump',3); s.shake(g,20,.3)
    # jerked back: hand torn away from the binder
    y.do(g,dur=.10,emo='shock',look='cam',hyaw=-34); y.do(g+.05,dur=.16,ease='out',at=(-.02,1.05,0),lean=44,hpitch=-14,tug=1); y.touch(g+.04,'R',None,.14); y.do(g+.04,dur=.14,R=(14,8,34,'open',0)); y.touch(g+.35,'R',(.44,.86,.03),.25,'flat'); y.do(g+.35,dur=.3,lean=52,hpitch=-6,emo='scared')
    for i,t in enumerate((p,ov,q)): sg=1 if i%2 else -1; c.do(t,dur=.12,ease='out',twist=9*sg,lean=32-6*i); y.do(t,dur=.12,ease='out',lean=50-7*(i+1),at=(-.02-.05*(i+1),1.05,0),hroll=8*sg); y.do(t+.16,dur=.25,hroll=0); s.sfx(t,'sigh_cloth',2); s.sfx(t,'seam_rip',-10); s.shake(t,7,.2)
    y.do(ov+.2,look=(-.7,.5),dur=.2,emo='worried'); c.do(ov,emo='grin',dur=.2); y.tremble(g,D,.6)
    decal(s,1.0,.55,lambda c_,t:binderd(c_,1,1),rot=-8); dust_=lambda c_,t:dust(c_,*pk(s,.40,.9,.02)[:2],t-g-.05,70,8,'f4f1fb'); s.prop(dust_,'mid')
    cm(s,0,.0,1.0,.62,1.25); cm(s,.02,.10,1.0,.58,1.45,dur=g-.05); cm(s,g,-.02,1.0,.66,1.40,dur=.12,ease='out',rot=-4); cm(s,g+.2,-.16,1.0,.72,1.62,dur=D-g-.2,rot=2)
@shot('C07','c07-0.12')
def _(s):   # hoisted by the collar, shoes off the ground
    s.plate('oak_side'); vmshadow(s); W0=s.T; D=s.dur; k=W0('c07:yanks')+.08; h=W0('c07:halfway'); u=W0('c07:up')
    y=s.actor('tum',(-.12,1.10,0),yaw=58,sit=.30,sitting=1,emo='scared',order=3,look='cam'); y.do(-9,dur=.01,seat=.30,fwd=-26,lean=30,fside=9,fpit=-50,tug=1,hyaw=-30); y.do(-5,dur=.01,R=(10,-10,30,'open',0),L=(14,-6,30,'open',0))
    c=s.actor('chloe',(-.62,.98,0),yaw=60,emo='angry',look='tum',order=2); c.do(-5,dur=.01,lean=34,crouch=.34,fRf=12,fLf=-12); grabbed(s,y,c,(-7,-5,-9))
    c.do(k-.10,dur=.10,crouch=.44,lean=40); c.do(k,dur=.24,ease='out',lean=-7,crouch=0); y.do(k,dur=.24,ease='out',seat=.62,lean=10,lift=.10,emo='shock',fwd=-4,hpitch=-12,squash=-.05); y.do(k+.24,dur=.2,squash=0,lift=.06); y.do(k,dur=.2,R=(24,24,10,'open',0),L=(26,22,10,'open',0)); y.mcap=.8; y.do(k,dur=.1,mopen=.7); y.do(k+.5,dur=.2,mopen=.2,emo='scared')
    c.do(u-.05,dur=.16,ease='out',crouch=-.04,lean=-11); y.do(u-.05,dur=.16,ease='out',seat=.68,lift=.12); y.wob(k+.2,D,'sway',3.4,1.9); y.wob(k+.2,D,'fRf',13,3.1); y.wob(k+.2,D,'fLf',13,3.1,3.14); y.wob(k+.2,D,'hroll',5,1.9,.6)
    s.sfx(k,'whoosh_fast',5); s.sfx(k+.06,'seam_rip',0); s.sfx(u,'sigh_cloth',4); s.shake(k+.06,16,.3); speedl(s,k-.05,k+.12,.9,(.1,1.5),.0) if False else None
    s.prop(lambda c_,t:[dust(c_,*pk(s,-.1+.3*i,1.0,.02)[:2],t-k,70,7,'f4f1fb',i) for i in range(2)],'mid')
    cm(s,0,-.16,1.0,.66,1.50); cm(s,k,-.20,1.0,.92,1.22,dur=.20,ease='out',rot=4); cm(s,k+.25,-.20,1.0,.96,1.36,dur=D-k-.2,rot=-1)
@shot('C08','c08-0.10')
def _(s):   # driven across the floor, heels skidding
    s.plate('oak_side'); vmshadow(s); W0=s.T; D=s.dur; k=W0('c08:shoves')+.10
    y=s.actor('tum',(-.46,1.10,0),yaw=66,emo='scared',order=3,look=(.8,0)); y.do(-9,dur=.01,tug=1,lean=-8,R=(24,20,14,'open',0),L=(26,20,14,'open',0),hyaw=-24,fRf=16,fLf=22,fRp=26,fLp=26); y.mcap=.9; y.do(-1,dur=.01,mopen=.5)
    c=s.actor('chloe',(-.95,.98,0),yaw=70,emo='angry',look='tum',order=2); grabbed(s,y,c,(-7,-5,-9)); c.do(-5,dur=.01,lean=10); T=D+.12; c.walk(k,T,(-.30,.98,0),run=True); y.do(k,dur=T-k,ease='smooth',at=(.20,1.10,0)); y.do(k,dur=.2,lean=4,hpitch=-14,emo='shock'); y.wob(k,D,'fRf',5,6); y.wob(k,D,'fLf',5,6,2); y.wob(k,D,'sway',1.5,7); y.do(k+.5,dur=.3,R=(14,4,42,'flat',-60),L=(16,8,42,'flat',-60))
    s.sfx(k,'whoosh_fast',4); s.sfx(k,'shoe_squeak',2); s.sfx(k+.4,'shoe_squeak',1); s.sfx(k+.1,'slide',4); s.sfx(k,'footsteps_run',0); speedl(s,k,D+.1,.8,(.1,1.7),1.1,X0=-3,X1=1.5)
    def skid(c_,t): # two smoking tracks behind her heels
        x1=y.pos.at(t)[0]+.10
        for dy in(-.06,.10):
            if x1>-.48: P_=[pk(s,x,1.08+dy,.003)[:2] for x in np.linspace(-.52,x1,8)]; c_.drawPath(limb(P_,[pk(s,x1,1.1)[2]*.012]*8),fill('4a4468',.55))
    s.prop(skid,'back'); s.prop(lambda c_,t:[dust(c_,*pk(s,-.5+.75*(i/9),1.0,.02)[:2],t-k-(T-k)*i/9,80,7,'f4f1fb',i) for i in range(10)],'mid')
    cm(s,0,-.55,1.0,.80,1.30,rot=-3); cm(s,k,.16,1.0,.78,1.42,dur=T-k,ease='smooth',rot=-6)
@shot('C08b','c08:into-0.06')
def _(s):   # hands on the steel. she must not push back
    s.plate('oak_side'); vmshadow(s); W0=s.T; D=s.dur; b=.10; co=W0('c08:cold'); sd=W0('c08:side'); m=W0('c08:machine')
    y=s.actor('tum',(.26,1.16,0),yaw=66,emo='shock',order=3,look=(.7,0)); y.do(-9,dur=.01,tug=1,lean=8,hyaw=-26); c=s.actor('chloe',(-.26,1.04,0),yaw=68,emo='angry',look='tum',order=2); grabbed(s,y,c,(-7,-4,-9)); c.do(-5,dur=.01,lean=20,fRf=20,fLf=-22)
    y.touch(-.2,'R',(.90,1.14,1.02),.28,'flat',-70); y.touch(-.2,'L',(.90,1.44,1.06),.28,'flat',-70); y.do(b,dur=.10,ease='out',lean=13,squash=.04); y.do(b+.1,dur=.2,squash=0); s.sfx(b,'thump',5); s.sfx(b,'clang',-8); rattle(s,b,7,.6,.6); s.shake(b,14,.3)
    # fingertips begin to sink into the metal, she notices and lets go of her strength
    dn=lambda t:smooth((t-co)/.35)
    def dents(c_,t):
        k=dn(t)
        if k<=0: return
        for Yd,Zd in((1.14,1.02),(1.44,1.06)):
            for i in range(4): x,yy,p=pk(s,.895,Yd+.035*(i-1.5),Zd+.075-.012*abs(i-1.5)); c_.drawOval(sk.Rect.MakeLTRB(x-p*.012,yy-p*.032*k,x+p*.012,yy+p*.026*k),fill(INK,.75*k)); c_.drawOval(sk.Rect.MakeLTRB(x+p*.006,yy-p*.02*k,x+p*.016,yy+p*.03*k),fill('ffffff',.6*k))
    s.prop(dents,'back'); s.sfx(co,'crinkle1',2); s.sfx(co+.2,'crinkle3',0)
    y.do(co+.05,emo='shock',look=(.9,.1),dur=.12); y.do(co+.42,look='cam',emo='worried',dur=.2); y.do(sd,dur=.3,emo='scared'); y.touch(sd-.05,'R',(.88,1.10,.90),.3,'open',-70); y.touch(sd-.05,'L',(.88,1.42,.94),.3,'open',-70)
    for i,t in enumerate((co-.1,sd,m)): c.do(t,dur=.14,ease='out',lean=24+4*i,at=(-.24+.03*i,1.04,0)); y.do(t,dur=.14,ease='out',lean=13+4*(i+1),at=(.27+.02*i,1.16,0)); s.sfx(t,'shoe_squeak',-4); s.shake(t,8,.2)
    c.do(m,emo='grin',dur=.2); y.tremble(b,D,.6); c.tremble(b,D,.4); sweatp(s,y,co,D,3,.30); s.sfx(m,'heartbeat',2); s.sfx(m+.45,'heartbeat',4)
    c.do(D-.22,dur=.2,lean=12); y.do(D-.22,dur=.2,lean=16); s.sfx(D-.2,'whoosh_soft',2)
    cm(s,0,.28,1.1,.95,1.75); cm(s,b,.38,1.1,.98,1.95,dur=.14,ease='out'); cm(s,co-.2,.50,1.12,1.08,2.35,dur=1.6)
@shot('C09','c09-0.10')
def _(s):   # DONG
    s.plate('oak_side'); vmshadow(s); W0=s.T; D=s.dur; hit=W0('c09')+.07; X1=.33
    y=s.actor('tum',(X1-.10,1.16,0),yaw=66,emo='scared',order=3,look=(.7,0)); y.do(-9,dur=.01,tug=1,lean=8,hpitch=-8,hyaw=-22,R=(20,-14,14,'open',0),L=(22,-12,14,'open',0)); c=s.actor('chloe',(-.34,1.04,0),yaw=68,emo='angry',look='tum',order=2); c.do(-5,dur=.01,lean=2,fRf=16,fLf=-18); grabbed(s,y,c,(-7,-3,-9))
    c.do(hit-.12,dur=.12,ease='grav',lean=36,at=(-.02,1.04,0)); y.do(hit-.12,dur=.12,ease='grav',lean=22,hpitch=12,at=(X1+.19,1.16,0)); y.do(hit,dur=.04,squash=.14,emo='hurt',lid=1,wind=3); y.do(hit+.12,dur=.12,R=(26,28,4,'open',0),L=(28,28,4,'open',0),ease='out'); y.do(hit+.15,dur=.24,ease='back',lean=12,squash=0,hpitch=-14,wind=0,at=(X1-.10,1.16,0)); y.wob(hit+.05,hit+.9,'hyaw',10,9); y.wob(hit+.05,hit+.8,'hroll',6,11)
    c.do(hit+.14,dur=.22,lean=14); c.wob(hit+.03,hit+.6,'sway',2.5,12); c.do(hit+.06,emo='shock',dur=.1); c.do(hit+.55,emo='grin',dur=.2); y.do(hit+.4,dur=.3,R=(12,-24,14,'relax',0),L=(12,-26,12,'relax',0)); y.do(hit+.45,lid=.45,dur=.2)
    rattle(s,hit,34,1.2,3.2); s.shake(hit,70,.75); flash(s,hit,.95,.13); s.sfx(hit,'dong',11); s.sfx(hit,'dong_low',6); s.sfx(hit,'thump',12); s.sfx(hit-.12,'whoosh_fast',4)
    def dn(c_,t):
        x,yy,p=pk(s,.88,1.2,1.12); PR.burst(c_,x,yy,t-hit,r=430,n=18,col='ffffff'); PR.burst(c_,x,yy,t-hit-.04,r=300,n=14,col='ffd95a')
        for i in range(5):
            u=(t-hit-i*.11)/.62
            if 0<u<1: c_.drawCircle(x,yy,60+900*u,stroke('ffffff',18*(1-u)+2,.85*(1-u)))
        if t>hit+.25: hx,hy,p2=bpx(y,'head',(0,34,0))(t); stars(c_,hx,hy,t,110)
    s.prop(dn,'mid'); s.prop(lambda c_,t:[dust(c_,*pk(s,.92+.25*i,.70,.03)[:2],t-hit,110,9,'f4f1fb',i) for i in range(4)],'mid')
    cm(s,0,.35,1.1,1.0,1.6,rot=-3); cm(s,hit-.10,.55,1.1,1.02,1.95,dur=.10,ease='in',rot=2); cm(s,hit,.55,1.1,.98,1.62,dur=.08,ease='out',rot=5); cm(s,hit+.1,.50,1.1,.92,1.45,dur=.8,rot=0)
@shot('C09b','c09:whole-0.04')
def _(s):   # the whole machine rattles
    s.plate('oak_mid'); vmshadow(s); W0=s.T; D=s.dur; m=W0('c09:machine'); r=W0('c09:rattles')
    y=s.actor('tum',(.38,1.05,0),yaw=70,emo='hurt',order=3,look=(.4,-.4)); y.do(-9,dur=.01,tug=1,lean=16,hpitch=6,lid=.6,hyaw=-26,R=(10,-26,12,'relax',0),L=(10,-26,12,'relax',0)); y.touch(-1,'L',(.90,1.35,1.0),.01,'flat',-70); c=s.actor('chloe',(-.22,.95,0),yaw=62,emo='wow',look=(.7,.4),order=2); c.do(-5,dur=.01,lean=8); grabbed(s,y,c,(-7,-4,-9)); c.touch(r-.1,'R',None,.25); c.do(r-.1,dur=.3,pose='hips',emo='smug',lean=-4); y.do(r-.05,dur=.5,crouch=.45,lean=20,emo='sad'); dz(s,y,0,46)
    q=lambda t:math.exp(-1.1*t); s.vmfn=lambda t:(20*q(t)*math.sin(t*47),-abs(16*q(t)*math.sin(t*23.5)),3.4*q(t)*math.sin(t*23.5))
    s.sfx(0,'clang',2); s.sfx(.25,'clang',-3); s.sfx(.5,'clang',-6); s.sfx(m,'vending_drop',4); s.sfx(m+.4,'vending_drop',2); s.sfx(r+.1,'vending_drop',0); s.sfx(.1,'crinkle_100',-2); s.shake(0,16,1.1)
    R_=random.Random(8); SN=[(R_.uniform(0,.8),R_.uniform(1.05,1.75),R_.uniform(-.7,.7),R_.uniform(.8,2.0),R_.uniform(-500,500),R_.choice(['e2574c','f2b33d','3fa9a0','4f86d8','9a6fd0','7fb04a','ee8fb0'])) for _ in range(20)]; [fallp(s,lambda c_,t,col=col:snack(c_,col),(X,.66,.45),(v,-R_.uniform(.3,1.0),vz),.05+d,spin=rv,sc=1.25,b=.35) for d,X,v,vz,rv,col in SN]
    def zz(c_,t): # shake marks on both sides
        k=q(t)
        for sg,X in((-1,.86),(1,2.02)):
            for i in range(4): x,yy,p=pk(s,X,.72,.45+.42*i); a=(8+4*math.sin(t*40+i))*k; c_.drawPath(spline([(x+sg*(26+a),yy-46),(x+sg*(48+a),yy),(x+sg*(26+a),yy+46)],False),stroke(INK,13*k,.9*k)); c_.drawPath(spline([(x+sg*(26+a),yy-46),(x+sg*(48+a),yy),(x+sg*(26+a),yy+46)],False),stroke('ffffff',7*k,k))
    s.prop(zz,'back')
    for i,(X,Y,sd,yw) in enumerate(((-2.0,1.0,34,60),(-2.6,.6,52,60),(2.75,.7,45,-60))): g=s.actor(f'w{i}',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo='shock',look=(.6 if yw>0 else -.6,.2),pose=['up','hidemouth','chest2'][i],order=1); g.do(m+.2*i,emo='worried',dur=.2,lean=6); g.wob(0,.8,'sway',2,7)
    cm(s,0,.95,.9,.98,1.75,rot=3); cm(s,.02,.70,.9,.95,1.35,dur=.35,ease='out',rot=-1); cm(s,.4,.62,.9,.92,1.55,dur=D-.4,rot=0)
