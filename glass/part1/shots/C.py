import sys; sys.path.insert(0,'/root/cartoon/films/glass/shots')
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
    s.plate('oak_mid'); vmshadow(s); W0=s.T; k=W0('c04:spilled')+.02
    y=fallen(s,'hurt',.55,.75,66); y.do(k+.3,look=(-.8,-.2),dur=.3,emo='sad'); c=s.actor('chloe',(.0,.95,0),yaw=-10,emo='laugh',look='cam',pose='hips',order=2); c.laugh(0,k-.7,1.3); c.do(k-.75,dur=.3,yaw=-72,emo='smug',look='down'); 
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
    s.prop(dr,'mid'); s.sfx(k,'thump',2); s.sfx(k,'splat',2); s.sfx(k+.3,'clang',-10); s.sfx(.1,'crowd_laugh',-10); s.shake(k,8,.3)
    ap(s,0,.1,.9,1.05,1.25); ap(s,k-.5,-.25,.95,.75,1.45,dur=.7); ap(s,k+.6,-.1,.95,.95,1.3,dur=1.0)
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
    s.prop(scr,'front'); s.sfx(g,'thump',5); [s.sfx(g+.2+.45*i,'crinkle%d'%(1+i%4),3) for i in range(7)]; s.sfx(r+.2,'seam_rip',0); s.shake(g,14,.35)
    ap(s,0,.0,.05,.05,1.45); ap(s,g,.05,.03,.05,2.05,dur=2.8)
@shot('C06','c06-0.2')
def _(s):   # one long take: grab, yank, shove, DONG
    s.plate('oak_side'); vmshadow(s); W0=s.T; gr=W0('c06:back')-.1; yk=W0('c07:yanks'); sh=W0('c08:shoves'); hit=W0('c09')+.06; D=s.dur
    y=s.actor('tum',(-.10,1.18,0),yaw=70,sit=.15,sitting=1,emo='hurt',order=2,look=(.5,-.4)); floorpose(y,-9,'prone'); y.touch(-5,'R',(.40,1.02,.03),.01,'flat'); y.touch(-5,'L',(.46,1.34,.03),.01,'flat')
    c=s.actor('chloe',(-1.75,1.02,0),yaw=70,emo='smug',look='tum',order=1); c.walk(0,gr-.25,(-.62,1.10,0),turn=70)
    nape=lambda t:y.bone('neck',t,(-7,-1,-6))
    c.do(gr-.3,dur=.35,lean=40,crouch=.32,fRf=10,fLf=-8,look='tum'); c.touch(gr-.28,'R',nape,.30,'claw'); c.do(gr+.02,dur=.1,R=(4,-10,30,'fist',0)); y.do(gr,emo='shock',dur=.12); y.do(gr+.03,dur=.1,hpitch=4); s.sfx(gr,'sigh_cloth',4)
    c.do(gr+.3,emo='angry',dur=.2); y.do(gr+.35,emo='scared',dur=.2)
    y.wob(gr+.6,yk-.1,'lean',2.6,1.1); c.wob(gr+.6,yk-.1,'lean',2.2,1.1,.4); c.wob(gr+.5,yk-.1,'crouch',.03,1.1); y.do(gr+1.2,look='cam',dur=.2,emo='dry'); y.do(gr+2.0,look=(.4,.3),emo='scared',dur=.2)
    # yank: halfway up, knees off the floor
    y.do(yk,dur=.30,ease='out',at=(-.12,1.18,0),seat=.52,fwd=-20,lean=16,hpitch=-14,lift=.05); y.do(yk+.3,dur=.2,lift=.0); y.touch(yk,'R',None,.2); y.touch(yk,'L',None,.2); y.do(yk,dur=.25,R=(10,-4,26,'open',0),L=(14,4,26,'open',0)); c.do(yk-.12,dur=.12,crouch=.42); c.do(yk,dur=.30,ease='out',lean=4,crouch=.05); s.sfx(yk,'whoosh_fast',3); s.sfx(yk+.1,'seam_rip',-2); s.shake(yk+.05,9,.3)
    y.wob(yk+.3,sh-.1,'sway',2.0,2.0)
    # shove: she braces with her hands, then the last push
    c.do(sh-.18,dur=.18,lean=-8); y.do(sh-.18,dur=.18,lean=8); X1=.36; c.do(sh,dur=.42,ease='smooth',at=(-.18,1.10,0),lean=20,fRf=22,fLf=-24); y.do(sh,dur=.42,ease='smooth',at=(X1,1.18,0),lean=20,hpitch=-6,seat=.50); s.sfx(sh,'whoosh_fast',2)
    y.touch(sh+.22,'R',(.90,1.16,.86),.2,'flat',-70); y.touch(sh+.22,'L',(.90,1.42,.90),.2,'flat',-70); s.sfx(sh+.42,'thump',0); s.sfx(sh+.42,'shoe_squeak',-6)
    y.do(sh+.45,emo='scared',dur=.15); y.tremble(sh+.45,hit-.1,.5); c.tremble(sh+.45,hit-.1,.35); c.do(sh+.5,emo='angry',dur=.2); y.wob(sh+.6,hit-.3,'lean',1.6,.9); c.wob(sh+.6,hit-.3,'lean',1.8,.9); y.do(sh+1.6,look='cam',emo='worried',dur=.2); y.do(sh+2.5,look=(.6,-.1),emo='scared',dur=.2); c.wob(sh+.7,hit-.3,'fLf',3,1.6); y.do(sh+.6,dur=hit-sh-.9,ease='lin',at=(X1+.06,1.18,0),lean=25); c.do(sh+.6,dur=hit-sh-.9,ease='lin',at=(-.12,1.10,0),lean=26)
    c.do(hit-.26,dur=.16,lean=16); y.do(hit-.26,dur=.16,lean=19,at=(X1,1.18,0)); c.do(hit-.10,dur=.10,ease='grav',lean=33,at=(-.06,1.10,0)); y.do(hit-.10,dur=.10,ease='grav',lean=33,hpitch=14,at=(X1+.10,1.18,0))
    y.do(hit,dur=.05,squash=.10,emo='hurt',lid=1); y.do(hit+.05,dur=.3,ease='back',lean=20,squash=0,hpitch=-6,at=(X1,1.18,0)); c.do(hit+.05,dur=.25,lean=12); y.wob(hit+.05,hit+1.0,'hyaw',7,9); c.touch(hit+.35,'R',None,.3); c.do(hit+.4,dur=.35,pose='hips',lean=-4,emo='smug',fRf=0,fLf=0,at=(-.35,1.05,0)); y.do(hit+.5,dur=.7,seat=.40,at=(X1-.02,1.18,0),lean=14,hpitch=6); y.do(hit+.6,lid=.4,dur=.4); y.touch(hit+.8,'R',(.66,1.0,.03),.4,'flat'); 
    c.do(hit+1.5,emo='laugh',dur=.2)
    rattle(s,hit,24,2.3,2.4); s.shake(hit,40,.7); s.sfx(hit,'dong',9); s.sfx(hit,'thump',7); s.sfx(hit+.25,'vending_drop',2); s.sfx(hit+.9,'vending_drop',-4)
    def dn(c_,t):
        x,yy,p=pk(s,.88,1.2,.93); PR.burst(c_,x,yy,t-hit,r=300,n=14,col='ffffff'); PR.burst(c_,x,yy,t-hit-.05,r=210,n=10,col='ffd95a')
        for i in range(3): # sound rings
            u=(t-hit-i*.14)/.7
            if 0<u<1: c_.drawCircle(x,yy,60+620*u,stroke('ffffff',12*(1-u)+2,.75*(1-u)))
        if t>hit+.2: hx,hy=y.point('head',t); stars(c_,hx,hy-150,t,110)
    s.prop(dn,'mid')
    q=random.Random(8); SN=[(q.uniform(.1,.9),q.uniform(1.2,1.65),q.uniform(-.5,.5),q.uniform(-400,400),q.choice(['e2574c','f2b33d','3fa9a0','4f86d8','9a6fd0','7fb04a'])) for _ in range(9)]
    def sn(c_,t):
        for d,X,v,rv,col in SN:
            u=t-hit-d
            if u<0: continue
            z=max(.06,.42-4.9*u*u); T=.27; xx=X+v*min(u,.6)*.6; x,yy,p=pk(s,xx,.92-.45*min(u,.6),z); c_.save(); c_.translate(x,yy); c_.rotate(rv*min(u,.45)); snack(c_,col,p/100*1.2); c_.restore()
    s.prop(sn,'mid')
    ap(s,0,-.35,1.1,.72,1.12); ap(s,yk-.2,-.15,1.15,.80,1.30,dur=.7); ap(s,sh,.35,1.15,.86,1.5,dur=.7); ap(s,sh+.8,.55,1.15,.92,1.95,dur=hit-sh-1.0); ap(s,hit,.55,1.15,.90,1.55,dur=.18,ease='out'); ap(s,hit+.3,.55,1.15,.85,1.14,dur=1.4)
