from stage import *
def R(c,x,y,w,h,r,col,o=1.4): PR.rr(c,x,y,w,h,r,col,o)
def dust(c,x,y,t,r=40,n=9,col='ffffff',seed=1):
    if t<0 or t>.9: return
    rr=random.Random(seed); u=t/.9
    for i in range(n): a=rr.uniform(-.2,3.35); d=r*(1-(1-u)**2)*rr.uniform(.5,1.2); c.drawCircle(x+math.cos(a)*d*1.5,y-abs(math.sin(a))*d*.5,r*.26*(1-u)*rr.uniform(.6,1.2)+1,fill(col,.75*(1-u)))
def chips(c,x,y,t,s=1.,n=14,cols=('fff3df','3f8f7d','d8b070'),seed=2):
    if t<0 or t>1.3: return
    rr=random.Random(seed)
    for i in range(n): vx=rr.uniform(-260,260)*s; vy=rr.uniform(-420,-60)*s; w=rr.uniform(4,12)*s; c.save(); c.translate(x+vx*t,y+vy*t+520*s*t*t); c.rotate(rr.uniform(-500,500)*t); c.drawRect(sk.Rect.MakeXYWH(-w/2,-w/4,w,w/2),stroke(INK,2)); c.drawRect(sk.Rect.MakeXYWH(-w/2,-w/4,w,w/2),fill(cols[i%len(cols)])); c.restore()
def pk(s,X,Y,Z=0): x,y=s.project(X,Y,Z); return x,y,s.ppm(X,Y,Z)
def ap(s,t,X,Y,Z,z,dur=0,ease='smooth',dx=0,dy=0): x,y=s.project(X,Y,Z); return s.cam(t,x+dx,y+dy,z,dur=dur,ease=ease)
def cu(s,plate,name,x=1150,y=1600,ppm=880,blur=3,z0=1.2,z1=1.3,cy=.43,**k):
    s.plate(plate,blur=blur,fg=False); a=s.actor(name,px=(x,y),ppm=ppm,**k); s.cam(0,x/PW,cy,z0); s.cam(0,x/PW,cy,z1,dur=s.dur,ease='lin'); return a
@functools.lru_cache(400)
def sprite(seed,pose,emo,yaw,h=300):
    """one still crowd member, drawn once (used for the hundred)"""
    a=Actor(f'z{seed}',crowd_look(seed)); from sheet import defq
    W_=int(h*1.5); sf=sk.Surface(W_,int(h*1.45)); c=sf.getCanvas(); c.clear(sk.ColorTRANSPARENT); c.translate(W_/2,h*1.32); k=h/150*a.look.h; c.scale(k,k)
    q=defq(yaw=yaw,pose=pose,emo=emo); L=Light((-.5,-.82),shade=(.86,.84,.97))
    for _ in range(3): a.draw(sk.Surface(8,8).getCanvas(),defq(yaw=yaw,pose=pose,emo=emo),L)
    a.draw(c,q,L); return sf.makeImageSnapshot()
def person(c,x,y,ppm,seed,pose='cheer',emo='happy',yaw=0,hop=0.,rot=0,sh=1):
    im=sprite(seed,pose,emo,yaw); k=ppm*1.5/300.; w,h=im.width()*k,im.height()*k
    if sh: c.drawOval(sk.Rect.MakeLTRB(x-ppm*.3,y-ppm*.05,x+ppm*.3,y+ppm*.07),fill('2a1440',.3,blur=ppm*.02))
    c.save(); c.translate(x,y-hop*ppm); c.rotate(rot); c.drawImageRect(im,sk.Rect.MakeXYWH(-w/2,-300*1.32*k,w,h),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.restore()

# ================================================================ floor decals (true perspective, units = cm, u right, v toward the camera)
def floorM(s,X,Y,rot=0.,unit=.01):
    P=s.P; r=math.radians(rot); cu,su=math.cos(r),math.sin(r)
    A=np.array([[unit*cu,-unit*su,X],[-unit*su,-unit*cu,Y],[0,0,0],[0,0,1.]]); M=P@A; M=M/M[2,2]; m=sk.Matrix(); m.setAll(*[float(v) for v in M.flatten()]); return m
def decal(s,X,Y,fn,rot=0.,layer='back',t0=None,t1=None):
    def f(c,t): c.save(); c.concat(floorM(s,X(t) if callable(X) else X,Y(t) if callable(Y) else Y,rot(t) if callable(rot) else rot)); fn(c,t); c.restore()
    s.prop(f,layer,t0,t1)
@functools.lru_cache(64)
def cracknet(seed,n=7,L=40.):
    r=random.Random(seed); out=[]
    for b in range(n):
        a=b*2*math.pi/n+r.uniform(-.35,.35); P_=[(0.,0.)]; d=0
        while d<L*r.uniform(.6,1.1): l=r.uniform(4,9); a+=r.uniform(-.55,.55); P_.append((P_[-1][0]+math.cos(a)*l,P_[-1][1]+math.sin(a)*l)); d+=l
        out.append((0.,P_))
        for i in range(1,len(P_)-1):
            if r.random()<.55:
                a2=a+r.choice((-1,1))*r.uniform(.6,1.3); Q=[P_[i]]
                for _ in range(r.randint(1,3)): l=r.uniform(3,7); a2+=r.uniform(-.4,.4); Q.append((Q[-1][0]+math.cos(a2)*l,Q[-1][1]+math.sin(a2)*l))
                out.append((i/len(P_),Q))
    return out
def crackd(c,k,seed=3,L=40.,n=7,w=1.):
    """k 0..1 growth. dark gap + light lip"""
    if k<=0: return
    M=c.getTotalMatrix(); mp=lambda q:(lambda v:(v.x(),v.y()))(M.mapXY(*q)); c.save(); c.resetMatrix(); S_=[]
    for t0,P_ in cracknet(seed,n,L):
        u=clamp((k-t0)/(1-t0+1e-6))
        if u<=0: continue
        m=u*(len(P_)-1); i=int(m); Q=list(P_[:i+1])
        if i<len(P_)-1 and m-i>.02: f=m-i; Q.append((lerp(P_[i][0],P_[i+1][0],f),lerp(P_[i][1],P_[i+1][1],f)))
        if len(Q)<2: continue
        lf,rt=[],[]
        for j,q in enumerate(Q):
            a_=Q[max(0,j-1)]; b_=Q[min(len(Q)-1,j+1)]; dx,dy=b_[0]-a_[0],b_[1]-a_[1]; l=math.hypot(dx,dy)+1e-6; h=.80*w*(1-j/(len(Q)-.6))*(1.15 if t0==0 else .7)+.10*w; lf.append(mp((q[0]-dy/l*h,q[1]+dx/l*h))); rt.append(mp((q[0]+dy/l*h,q[1]-dx/l*h)))
        S_.append(poly(lf+rt[::-1]))
    o=mp((0,0)); e=mp((0,1.)); un=max(1.2,min(5.,math.hypot(e[0]-o[0],e[1]-o[1])*.45*w))
    for p in S_: q=sk.Path(p); q.offset(un*.5,un*.9); c.drawPath(q,fill('ffffff',.75)); c.drawPath(q,stroke('ffffff',1.2,.75))
    for p in S_: c.drawPath(p,fill(INK)); c.drawPath(p,stroke(INK,1.1))
    c.restore()
def blobpath(seed,r,n=16,j=.35,sy=1.):
    q=random.Random(seed); return spline([(math.cos(i*2*math.pi/n)*r*(1+(q.uniform(-j,j) if i%2 else j*.6)),math.sin(i*2*math.pi/n)*r*sy*(1+(q.uniform(-j,j) if i%2 else j*.6))) for i in range(n)])
def splatd(c,k,r=26,seed=5,col='ffe3ee'):
    if k<=0: return
    q=random.Random(seed); e=1-(1-clamp(k))**3
    for i in range(9): a=q.uniform(0,6.3); d=r*q.uniform(1.25,2.0)*e; R_=q.uniform(1.4,4.2)*e; c.drawCircle(math.cos(a)*d,math.sin(a)*d,R_+.8,fill(INK)); c.drawCircle(math.cos(a)*d,math.sin(a)*d,R_,fill(col))
    p=blobpath(seed,r*e); c.drawPath(p,stroke(INK,2.0)); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); p2=blobpath(seed,r*e*.93); p2.offset(-1.5,-2.); c.drawPath(p2,fill('fff6fa'))
    for i in range(6): a=q.uniform(0,6.3); d=r*q.uniform(.1,.7)*e; c.drawCircle(math.cos(a)*d,math.sin(a)*d,2.4,fill('b8327a')); c.drawCircle(math.cos(a)*d-.6,math.sin(a)*d-.7,.7,fill('ffffff',.8))
    c.restore()
def yogurt(s=1.,tilt=0,open_=1):
    """cup, origin = middle of the bottom, 9 cm high"""
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); c.rotate(tilt); p=poly([(-4.6,-10),(4.6,-10),(3.5,0),(-3.5,0)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('ffffff')); c.save(); c.clipPath(p); c.drawRect(sk.Rect.MakeXYWH(-6,-7,12,4.4),fill('ee6fa2')); c.drawCircle(0,-4.8,1.7,fill('b8327a')); c.drawCircle(1.4,-5.6,1.1,fill('7fb04a')); c.drawRect(sk.Rect.MakeXYWH(2,-10,4,10),fill(INK,.12)); c.restore()
        c.drawOval(sk.Rect.MakeXYWH(-5,-11.4,10,2.8),stroke(INK,2.0)); c.drawOval(sk.Rect.MakeXYWH(-5,-11.4,10,2.8),fill('ffe3ee' if open_ else 'c9d2e4'))
        if open_: c.drawPath(poly([(1,-10.5),(4.6,-17)],False),stroke(INK,2.4)); c.drawPath(poly([(1,-10.5),(4.6,-17)],False),stroke('dfe6f5',1.2))
    return f
def apple(c,a=None,h=None,ang=0,s=1.,bruise=0,rot=0):
    c.save(); c.scale(s,s); c.rotate(rot); p=spline([(0,-6.4),(3.6,-7.6),(6.6,-4.6),(6,.6),(3,4.4),(0,3.8),(-3,4.4),(-6,.6),(-6.6,-4.6),(-3.6,-7.6)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('e6354a')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawCircle(5,3,6,fill(INK,.16)); c.drawOval(sk.Rect.MakeXYWH(-4.6,-5.6,2.4,4),fill('ffffff',.75))
    if bruise: c.drawOval(sk.Rect.MakeXYWH(.4,-3.6,5,4.4),fill('8a3a2c',.9)); c.drawOval(sk.Rect.MakeXYWH(1.4,-2.8,2.8,2.4),fill('6a2a2c',.9))
    c.restore(); c.drawPath(spline([(0,-6),(.4,-8.6),(1.6,-10)],False),stroke(INK,1.7)); lf=spline([(1,-8.4),(4.4,-11),(6.4,-9.4),(3.6,-7.8)]); c.drawPath(lf,stroke(INK,1.6)); c.drawPath(lf,fill('7fc04a')); c.restore()
def bottle(dent=1.,s=1.,rot=0):
    """steel water bottle, origin = middle of the bottom, 22 cm"""
    def f(c,a=None,h=None,ang=0):
        c.save(); c.scale(s,s); c.rotate(rot); d=3.0*dent; p=spline([(-3.9,0),(-4.1,-6),(-4.1+d*.9,-9),(-4.1+d*.7,-11.5),(-4.1,-14),(-3.4,-17),(-2.2,-18.4),(2.2,-18.4),(3.4,-17),(4.1,-14),(4.1,-6),(3.9,0)],True,.12); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('5fc6e8')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(1.6,-20,4,22),fill(INK,.15)); c.drawRect(sk.Rect.MakeXYWH(-2.6,-16.5,1.2,13),fill('ffffff',.7)); c.drawRect(sk.Rect.MakeXYWH(-5,-4,10,1.4),fill('ffffff',.8)); c.restore()
        if dent>.2: c.drawPath(spline([(-3.4+d*.6,-7),(-1.6+d*.5,-10),(-3.2+d*.6,-13)],False),stroke(INK,1.1,.7))
        R(c,-2.6,-22,5.2,3.8,1.2,'3a3f78',1.4); c.restore()
    return f
def binderd(c,crush=0.,mark=0.,open_=1,t=0):
    """biology binder lying open on the floor, seen from above (cm)"""
    R(c,-27,-17,54,35,2,'2f9e6e',1.6); R(c,-1.6,-17,3.2,35,.6,'24785a',1.0)
    for y in(-9,0,9): c.drawCircle(0,y,2.2,stroke('c9d2e4',1.4))
    R(c,-25,-15.4,22.6,31.6,.8,'ffffff',1.2); w=1-.16*crush
    c.save(); c.translate(14,0); c.rotate(-9*crush); c.scale(w,1-.08*crush); n=random.Random(4); P_=[(-11,-15.6),(0,-15.6+3*crush),(11.4,-15.6),(11.4-3*crush,-5),(11.4,6),(11.4-2*crush,16),(3,16-2.6*crush),(-11,16)]; pg=poly(P_); c.drawPath(pg,stroke(INK,2.4)); c.drawPath(pg,fill('fffdf6'))
    # leaf drawing + ruled lines, no words
    lf=spline([(0,-12),(5.4,-7),(4.4,-1),(0,3),(-4.4,-1),(-5.4,-7)]); c.drawPath(lf,stroke(INK,1.2)); c.drawPath(lf,fill('9ed36a')); c.drawPath(poly([(0,-11),(0,5)],False),stroke(INK,.8)); [c.drawPath(poly([(0,y),(sg*3.4,y-2.4)],False),stroke(INK,.6)) for y in(-7,-4,-1) for sg in(-1,1)]
    for i in range(4): c.drawPath(poly([(-8,7.2+i*2.2),(8-(i==3)*6,7.2+i*2.2)],False),stroke('9aa6cc',.8))
    if crush>0:
        for i in range(8): a=n.uniform(0,6.3); r0=n.uniform(1,3); r1=n.uniform(6,13)*crush; c.drawPath(poly([(math.cos(a)*r0,math.sin(a)*r0),(math.cos(a+.2)*r1*.6,math.sin(a+.2)*r1*.6),(math.cos(a)*r1,math.sin(a)*r1)],False),stroke(INK,.8,.55*crush))
    if mark>0: # heel print
        c.save(); c.rotate(12); R(c,-4,-9,8,11,3.4,mix('fffdf6','8a6a4a',.55*mark),0); [c.drawPath(poly([(-3.4,-7.6+i*2.4),(3.4,-6.4+i*2.4)],False),stroke('6a4a34',1.0,.8*mark)) for i in range(4)]; R(c,-3.2,4.4,6.4,5.4,1.6,mix('fffdf6','6a4a34',.7*mark),0); c.restore()
    c.restore()
    for i in range(6): c.drawPath(poly([(-22,-11+i*3.2),(-6-(i%3)*3,-11+i*3.2)],False),stroke('b9c3e0',.8))
    c.drawCircle(-14,11,3.4,stroke('ee6fa2',1.2)); c.drawCircle(-14,11,1.2,fill('ee6fa2'))
def binderp(s=1.):
    def f(c,a=None,h=None,ang=0): c.scale(s,s); c.translate(-4,-8); c.rotate(-6); R(c,-11,-15,22,29,1.6,'2f9e6e',1.7); R(c,-11,-15,4,29,1,'24785a',1.0); R(c,-3.6,-9,11,9,1,'fffdf6',1.0); lf=spline([(2,-8),(5,-5),(2,-1.6),(-1,-5)]); c.drawPath(lf,fill('7fc04a'))
    return f
PHM=[None,None]
def phonep(s=1.,back_=True,rec=None):
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); R(c,-5,-15,10,19,2,'2b2440' if back_ else '3a3f78',1.6); c.drawCircle(-2.4,-12.2,1.5,fill('8fd0ff')); c.drawCircle(-2.4,-8.8,1.3,fill('5f6fd0')); c.drawCircle(1.4,-12.4,.9,fill('fff3c8')); c.drawCircle(1.6,-9.2,.8,fill('ff4a5a' if rec is None else '5a3a5a'))
        PHM[0]=c.getTotalMatrix().mapXY(1.6,-9.2)
        if rec is not None and rec(): c.drawCircle(1.6,-9.2,5.5,fill('ff3048',.5,blur=2.6)); c.drawCircle(1.6,-9.2,1.5,fill('ff3048'))
    return f
def leafp(c,s=1.,col='f0952c',half=0):
    c.scale(s,s); 
    if half: c.clipRect(sk.Rect.MakeXYWH(-14 if half<0 else 0,-14,14,28))
    p=spline([(0,-9),(2.4,-4),(7.4,-5),(4.6,-.6),(7,3.6),(2,3.2),(0,7),(-2,3.2),(-7,3.6),(-4.6,-.6),(-7.4,-5),(-2.4,-4)],True,.08); c.drawPath(p,stroke(INK,2.2)); c.drawPath(p,fill(col)); c.drawPath(poly([(0,-7),(0,11)],False),stroke(INK,1.1)); c.drawPath(poly([(-4.6,-2.4),(0,1.6),(4.6,-2.4)],False),stroke(INK,.8,.7))
def paper(c,t,ph,s=1.):
    w=math.cos(t*7+ph); c.scale(s*(.25+.75*abs(w)),s); c.rotate(20*math.sin(t*5+ph)); R(c,-9,-12,18,24,1,'ffffff' if w>0 else 'e6e4f6',1.4); [c.drawPath(poly([(-6,-7+i*4),(6,-7+i*4)],False),stroke('b9c3e0',1)) for i in range(4)]
def snack(c,col='f2b33d',s=1.): c.scale(s,s); p=poly([(-5,-7.4),(5,-7.4),(4.4,0),(5,7.4),(-5,7.4),(-4.4,0)]); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill(col)); c.drawCircle(0,0,2.8,fill('fff8ea')); c.drawRect(sk.Rect.MakeXYWH(-5,-7.4,10,1.6),fill('ffffff',.5))
def ball(c,r=11,rot=0):
    c.rotate(rot); c.drawCircle(0,0,r,stroke(INK,3)); c.drawCircle(0,0,r,fill('ffffff')); p=sk.Path(); p.addCircle(0,0,r); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
    for i in range(3): c.save(); c.rotate(i*120); q=spline([(0,0),(r*.5,-r*.6),(r*1.2,-r*.7),(r*1.2,r*.1),(r*.5,r*.05)],True,.12); c.drawPath(q,fill(['ffd23f','4f86d8','ffd23f'][i])); c.drawPath(q,stroke(INK,1.3)); c.restore()
    c.restore()
def layer(s,suf,xf=None,where='back',t0=None,t1=None):
    """separate rendered layer of the plate; xf(t) → (dx,dy,rot,pivot X,Y,Z)"""
    p=next((f'{d}/{s.pname}_{suf}.png' for d in(f'{W}/plates',f'{W}/build/b') if os.path.exists(f'{d}/{s.pname}_{suf}.png')))
    def f(c,t):
        dx,dy,r,*pv=xf(t) if xf else (0,0,0,0,0,0); bx,by=s.project(*pv); c.translate(bx+dx,by+dy); c.rotate(r); c.translate(-bx,-by); c.drawImageRect(load(p),sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),sk.Paint())
    s.prop(f,where,t0,t1)
def rattle(s,t0,amp=9,dur=1.2,tilt=1.6):
    t0=s.T(t0); old=getattr(s,'vmfn',None)
    def f(t):
        o=old(t) if old else (0,0,0); u=t-t0
        if u<0 or u>dur: return o
        k=(1-u/dur)**1.6; return (o[0]+amp*k*math.sin(u*62),o[1]-abs(amp*.8*k*math.sin(u*31)),o[2]+tilt*k*math.sin(u*27))
    s.vmfn=f
def vmshadow(s): 
    if s.vm is None: return
    decal(s,1.42,1.5,lambda c,t:c.drawRect(sk.Rect.MakeXYWH(-52,-44,104,90),fill(INK,.30,blur=5)),layer='back')
def fallpts(x0,y0,vx,vy,g=980.): return lambda t:(x0+vx*t,y0+vy*t+.5*g*t*t)
def floorpose(a,t,mode,dur=.01,ease='smooth'):
    """prone: propped on her hands, legs behind · kneel · sit: against something · all: side view, facing yaw"""
    P_=dict(prone=dict(seat=.15,fwd=-46,lean=58,flift=1,fpit=-50,fside=9),flat=dict(seat=.10,fwd=-50,lean=82,flift=0,fpit=-60,fside=9),kneel=dict(seat=.36,fwd=-27,lean=14,flift=0,fpit=-50,fside=9),sit=dict(seat=.12,fwd=36,lean=-8,flift=0,fpit=35,fside=10))[mode]
    a.do(t,dur=dur,ease=ease,sitting=1,hyaw=dict(prone=-34,flat=-34,kneel=-30,sit=-26)[mode]*(1 if a.tr['yaw'].v0>=0 else -1),**P_); return a
def bighand(c,L,x,y,sc,ang,shape,side='R',sleeve='a9b0c4',wrist=0.,prop=None,ol=1.25,who='tum',cuff=None):
    """close-up of a hand with cuff and sleeve; ang = direction of the fingers (deg, 0 right, 90 down)"""
    shape=HAND[shape] if isinstance(shape,str) else shape; a=Actor(who); a.B=dict(cy=0.,hy=0.); a.I=Ink(c,L,ol); a.c=c; a.L=L; a.q={}; r=math.radians(ang); u=np.array([math.cos(r),math.sin(r)]); c.save(); c.translate(x,y); c.scale(sc,sc)
    A=-u*70; B_=-u*5; sl=limb([A,lerp(A,B_,.5),B_],[9.5,8.0,7.0]); a.I.body(sl,sleeve,4); n=np.array([-u[1],u[0]])
    for k in(-4,-1.4,1.4,4): c.drawPath(poly([A+n*k*1.2,B_-u*3+n*k],False),stroke(mix(sleeve,INK,.25),.6,.6))
    cf=limb([-u*6.4,-u*2.2],[7.4,7.1]); a.I.body(cf,cuff or mix(sleeve,'ffffff',.14),3); [c.drawPath(poly([-u*7+n*k,-u*1.4+n*k],False),stroke(mix(sleeve,INK,.25),.6,.7)) for k in(-4.4,-2.2,0,2.2,4.4)]
    a.hand(np.array([0.,0.]),r+math.radians(wrist),shape,side,prop); c.restore(); return a
def shapemix(a,b,k): return tuple(lerp(x,y,k) for x,y in zip(HAND[a],HAND[b]))
def stars(c,x,y,t,r=40):
    for i in range(4): a=t*5+i*1.57; PR.sparkle(c,x+math.cos(a)*r,y+math.sin(a)*r*.32,9,1,'ffe27a')
def tint(s,col,a): s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill(col,a(t) if callable(a) else a)),'screen')
def skc(col,a=1.): return fill(col,a).getColor()
def fallen(s,emo='hurt',x=.02,y=.55,yaw=66,**k):
    a=s.actor('tum',(x,y,0),yaw=yaw,sit=.15,sitting=1,emo=emo,**k); floorpose(a,-9,'prone'); a.touch(-5,'R',(x+.50,y-.18,.04),.01,'flat'); a.touch(-5,'L',(x+.56,y+.18,.04),.01,'flat'); return a
def mess(s,yog=True,bind=True,app=True,bot=True,kick=None):
    if yog: decal(s,-.30,.05,lambda c,t:splatd(c,1,17))
    if bind: decal(s,-1.05,-.05,lambda c,t:binderd(c),rot=-14)
    def f(c,t):
        for X,Y,r in(((.62,-.35,20),(.95,.1,-40)) if app else ()): x,yy,p=pk(s,X,Y,.045); c.save(); c.translate(x,yy); apple(c,s=p/100*1.25,bruise=1,rot=r); c.restore()
        if bot: x,yy,p=pk(s,1.3,-.25,.04); c.save(); c.translate(x,yy); c.rotate(84); bottle(1,p/100*1.1)(c); c.restore()
    s.prop(f,'back')
def dream(s,a=1.):
    q=random.Random(4); B=[(q.uniform(0,6.283),q.uniform(150,260),q.uniform(0,6)) for _ in range(44)]
    def f(c,t):
        P_=[(960+math.cos(i*6.283/40)*(1090+18*math.sin(t*1.6+i)),540+math.sin(i*6.283/40)*(660+14*math.sin(t*1.9+i*1.7)),150+26*math.sin(i*2.3+t*1.2)) for i in range(40)]
        for x,y,r in P_: c.drawCircle(x,y,r+9,fill('c9b8ff',a))
        for x,y,r in P_: c.drawCircle(x,y,r,fill('ffffff',a))
    s.prop(f,'screen')
def fly(s,ch,k,X1=14.6):
    ch.do(k,dur=1.10,ease='lin',at=(X1,.0,0)); ch.do(k,dur=.3,ease='out',lift=.40); ch.do(k+.3,dur=.8,lift=.8); ch.do(k,dur=.35,ease='out',rot=34); ch.do(k+.35,dur=.75,rot=-20); ch.wob(k+.1,k+1.1,'rot',12,2.6); ch.wob(k,k+1.1,'fLf',16,4); ch.wob(k,k+1.1,'fRf',16,4,3.1); ch.wob(k,k+1.1,'fLu',9,4,1); ch.do(k+1.04,dur=.10,alpha=0)
def pushscene(s,k):
    """shared by the flight and its rewind"""
    y=s.actor('tum',(-.50,.50,0),yaw=108,emo='dry',look=(.4,.1),order=5); ch=s.actor('chloe',(.30,-.18,0),yaw=-60,emo='smug',pose='hips',look='tum',order=1); y.touch(k-2.3,'R',lambda t:ch.bone('chest',min(t,k),(-20+3*math.sin(t*3),7,24)),.6,'point'); y.touch(k-.22,'R',lambda t:ch.bone('chest',min(t,k),(-3,4,9)),.18,'point'); y.do(k-.02,dur=.06,lean=4); y.do(k+.7,dur=.4,lean=0); y.touch(k+.9,'R',None,.4); y.do(k+.9,dur=.35,emo='grin',yaw=60,look='cam',pose='hips')
    ch.do(k-.12,emo='curious',look='down',dur=.12); ch.do(k,emo='shock',pose='wide',dur=.1); fly(s,ch,k)
    q=random.Random(3); PA=[(q.uniform(1.5,13),q.uniform(-1.7,1.4),q.uniform(.3,2.6),q.uniform(0,6),q.uniform(2,6)) for _ in range(26)]
    def pap(c,t):
        for X,Y,Z,ph,v in sorted(PA,key=lambda g:-g[0]):
            u=t-k-.03*X
            if u>0: x,yy,p=pk(s,X+v*(1-math.exp(-u)),Y+.3*math.sin(u*3+ph),max(.05,Z*min(1,u*3)+.5*u-.35*u*u)); c.save(); c.translate(x,yy); paper(c,t,ph,p/100*1.1); c.restore()
    s.prop(pap,'mid')
    def boom(c,t):
        x,yy,p=pk(s,-.0,.05,1.15); PR.burst(c,x,yy,t-k,r=360,n=16,col='ffffff'); PR.burst(c,x,yy,t-k-.03,r=250,n=12,col='ffd95a')
        for i in range(3):
            u=(t-k-i*.1)/.6
            if 0<u<1: X=.6+7*u; x,yy,p=pk(s,X,0,1.1); c.drawOval(sk.Rect.MakeXYWH(x-p*.9,yy-p*.9,p*1.8,p*1.8),stroke('ffffff',10*(1-u)+2,.7*(1-u)))
        E=k+1.05; x,yy,p=pk(s,15.2,0,1.3); PR.burst(c,x,yy,t-E,r=190,n=14,col='ffffff')
        if t>E: a=clamp((t-E)*5)*clamp(1.2-(t-E)*.4); c.drawCircle(x,yy,260,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,yy),260,[sk.Color(255,250,225,int(235*a)),sk.Color(255,250,225,0)],[0,1])))
    s.prop(boom,'mid'); return y,ch
def kneel(s,x,y_,yaw=66,emo='hurt'):
    y=s.actor('tum',(x,y_,0),yaw=yaw,sit=.36,sitting=1,emo=emo,order=2); floorpose(y,-9,'kneel'); return y

# ================================================================ Part 2: water, swinging doors, mirror, props
DYE='bfe9ff'; WB='7cc4ee'
SP=(0.,1.672,1.065)
def cup_(c,x0,y0,x1,y1): pass
def stream(s,on=lambda t:1.,hit=None,z1=.745,layer='mid',X=0.,w=.0125,seed=3):
    """faucet jet + splash. hit(t) → (screen x,y of the surface it lands on) or None = basin"""
    q=random.Random(seed); DR=[(q.uniform(-1,1),q.uniform(.5,1.25),q.uniform(.30,.52),q.uniform(0,1),q.uniform(.004,.0105)) for _ in range(22)]
    def f(c,t):
        o=on(t)
        if o<=.01: return
        x0,y0,p=pk(s,X,SP[1],SP[2]); h=hit(t) if hit else None; x1,y1=(h if h else pk(s,X,SP[1],z1)[:2]); L=max(6,y1-y0); W_=w*p*(.55+.45*o); n=9; l,r=[],[]
        for i in range(n+1):
            k=i/n; yy=y0+L*k; ww=W_*(1-.28*k+.10*math.sin(k*9-t*26)); cx=x0+(x1-x0)*k**2+W_*.12*math.sin(k*7-t*19); tg=np.array([2*k*(x1-x0),L]); tg=tg/np.linalg.norm(tg); l.append((cx-ww*tg[1],yy+ww*tg[0])); r.append((cx+ww*tg[1],yy-ww*tg[0]))
        P_=spline(l+r[::-1],True,.12); c.drawPath(P_,stroke(INK,max(2.2,p*.0052))); c.drawPath(P_,fill('a9defa')); c.save(); c.clipPath(P_,sk.ClipOp.kIntersect,True); c.drawPath(poly([(a[0]+W_*.45,a[1]) for a in l]+[(a[0]+W_*1.05,a[1]) for a in l[::-1]]),fill('ffffff',.9))
        for i in range(5): yy=y0+L*((t*3.1+i*.2)%1); c.drawPath(poly([(x0+W_*.45,yy),(x0+W_*.45,yy+L*.10)],False),stroke(WB,W_*.28,.9))
        c.restore()
        for i in range(6): a=(t*2.2+i/6)%1; c.drawOval(sk.Rect.MakeXYWH(x1-p*.075*a,y1-p*.018*a,p*.15*a,p*.036*a),stroke('ffffff',p*.004,(1-a)*.8*o)) if not h else None
        for vx,vy,T,ph,r_ in DR:
            u=((t+ph*T)/T)%1*T; xx=x1+vx*(.75 if h else .42)*p*u; yy=y1-vy*(1.35 if h else 1.)*p*u+4.9*p*u*u; rr=r_*p*(1-.5*u/T)*(.6+.4*o); c.drawCircle(xx,yy,rr+max(1.2,p*.0022),fill(INK,.85)); c.drawCircle(xx,yy,rr,fill(DYE)); c.drawCircle(xx-rr*.3,yy-rr*.3,rr*.35,fill('ffffff'))
    s.prop(f,layer); return f
def splashes(s,evs,layer='mid',col=None,big=1.):
    """evs: (time, fn(t)→(x,y,ppm), strength, number, direction deg, spread deg)"""
    E=[]
    for j,(tt,fn,v,n,d,sp) in enumerate(evs):
        q=random.Random(j*7+1); E.append((tt,fn,[(math.radians(d+q.uniform(-sp,sp)),v*q.uniform(.35,1.15),big*q.uniform(.006,.022),q.uniform(0,.10)) for _ in range(n)]))
    def f(c,t):
        for tt,fn,D in E:
            if not tt<t<tt+1.5: continue
            x,y,p=fn(tt)
            for a,v,r_,dl in D:
                u=t-tt-dl
                if u<=0: continue
                xx=x+math.cos(a)*v*p*u*(1-.18*u); yy=y+math.sin(a)*v*p*u+4.9*p*u*u; rr=r_*p*clamp(1.25-u*.8); vy=math.sin(a)*v+9.8*u; vx=math.cos(a)*v
                if rr<.6: continue
                c.save(); c.translate(xx,yy); c.rotate(math.degrees(math.atan2(vy,vx))); e=1+min(.9,.12*math.hypot(vx,vy)); c.scale(e,1/e**.5); c.drawCircle(0,0,rr+max(1.4,p*.0026),fill(INK,.9)); c.drawCircle(0,0,rr,fill(col or DYE)); (c.drawCircle(-rr*.2,-rr*.3,rr*.4,fill('ffffff')) if col not in('7a5240',) else c.drawCircle(-rr*.2,-rr*.3,rr*.45,fill('a07858'))); c.restore()
    s.prop(f,layer)
def drips(s,src,t0,t1,period=.42,floor=None,layer='mid',r=.0085,seed=1,col=None):
    """src: fns t→(x,y,ppm) (cached at the moment the drop lets go); floor: fn(x)→screen y of the floor"""
    q=random.Random(seed); E=[]
    for j,fn in enumerate(src):
        t=t0+q.uniform(0,period)
        while t<t1: E.append((t,fn,q.uniform(.7,1.25),[None])); t+=period*q.uniform(.6,1.6)
    def f(c,t):
        for tt,fn,k,m in E:
            u=t-tt+.18
            if u<0 or u>1.25: continue
            if m[0] is None: m[0]=fn(max(.02,tt))
            x,y,p=m[0]; rr=r*p*k; gy=floor(x,p) if floor else 1e9
            if u<.18: g=u/.18; x,y,p=fn(max(.02,t)); drop_(c,x,y+rr*.8*g,rr*g,col); continue
            v=u-.18; yy=y+4.9*p*v*v; T=math.sqrt(max(0.,(gy-y)/(4.9*p))) if floor else 9
            if v<T: drop_(c,x,yy,rr,col)
            elif v<T+.35: a=(v-T)/.35; c.drawOval(sk.Rect.MakeXYWH(x-p*.06*a,gy-p*.016*a,p*.12*a,p*.032*a),stroke(WB,p*.005*(1-a)+1,1-a)); [c.drawCircle(x+sg*p*.05*a,gy-p*.07*4*a*(1-a),rr*.4*(1-a)+.5,fill(DYE)) for sg in(-1,1)]
    s.prop(f,layer)
def drop_(c,x,y,r,col=None):
    if r<.5: return
    p=sk.Path(); p.moveTo(x,y-r*1.9); p.cubicTo(x+r*.4,y-r*.8,x+r,y-r*.3,x+r,y+r*.2); p.arcTo(sk.Rect.MakeLTRB(x-r,y-r*.8,x+r,y+r*1.2),0,180,False); p.cubicTo(x-r,y-r*.3,x-r*.4,y-r*.8,x,y-r*1.9); p.close(); c.drawPath(p,stroke(INK,max(1.6,r*.36))); c.drawPath(p,fill(col or DYE)); c.drawCircle(x-r*.3,y,r*.3,fill('ffffff'))
def bpx(a,what,off=(0,0,0)):
    """bone → (x,y,ppm) in plate pixels"""
    def f(t): b=a.bone(what,t,off); return b[1],b[2],a.root(t)[2]
    return f
def headwater(s,a,on,layer='mid',col='a9defa'):
    """rivulets running over the head and off its edge, plus a small crown where the jet lands"""
    def f(c,t):
        o=on(t)
        if o<=.02: return
        x,y,p=bpx(a,'head')(t); R=a.look.head*a.look.h*a.scale*p/100
        for i,j in enumerate((-.98,-.62,-.18,.30,.70,1.0)):
            P_=[]
            for m in range(9): k=m/8; P_.append((x+R*j*math.sin(min(1,k*1.25)*math.pi/2)+R*.03*math.sin(k*11-t*21+i*2),y-R*1.0+R*1.75*o*(k**1.15)*(.80+.2*math.cos(j*1.4))))
            n=len(P_); w=[R*(.075-.004*m+.014*math.sin(m*1.7-t*24+i)) for m in range(n)]; pa=limb(P_,w); c.drawPath(pa,stroke(INK,p*.0075)); c.drawPath(pa,fill(col,.96)); h=((t*2.3+i*.31)%1)*(n-3); m=int(h); c.drawPath(spline(P_[m:m+3],False),stroke('ffffff',R*.032,.95)); drop_(c,P_[-1][0],P_[-1][1]+R*.9*(((t*2.1+i*.37)%1)**2),R*.055)
        for i in range(9): an=-math.pi*(.08+.84*i/8); r_=R*(.16+.12*math.sin(t*31+i*2.1)); c.drawPath(poly([(x+math.cos(an)*R*.16,y-R*1.0+math.sin(an)*R*.05),(x+math.cos(an)*(R*.16+r_),y-R*1.0+math.sin(an)*(R*.05+r_))],False),stroke(INK,p*.022)); c.drawPath(poly([(x+math.cos(an)*R*.16,y-R*1.0+math.sin(an)*R*.05),(x+math.cos(an)*(R*.16+r_),y-R*1.0+math.sin(an)*(R*.05+r_))],False),stroke('d8f3ff',p*.012))
    s.prop(f,layer)
def puddle(c,k,seed=4,r=40,col='a9d4f2'):
    if k<=.01: return
    p=blobpath(seed,r*k**.5,18,.22); c.drawPath(p,fill(col,.72)); c.drawPath(p,stroke('5f86c8',.9,.8)); q=sk.Path(p); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); q.offset(1.6,2.0); c.drawPath(q,stroke('ffffff',1.6,.85)); c.restore()
def swing(s,closed,hinge,free,z1,ang,layer='back',edge='2f7f7c',z0=.01,t0=None,t1=None):
    """a door leaf cut out of the closed plate, rotated about its hinge. ang(t) degrees (+ = counter-clockwise from above)"""
    pth=next(f'{d}/{closed}.png' for d in(f'{W}/plates',f'{W}/build/b') if os.path.exists(f'{d}/{closed}.png')); h=np.array(hinge,float); f=np.array(free,float)
    def g(c,t):
        im=load(pth); k=PW/im.width(); a=math.radians(ang(t)); d=f-h; d2=np.array([d[0]*math.cos(a)-d[1]*math.sin(a),d[0]*math.sin(a)+d[1]*math.cos(a)]); f2=h+d2
        src=[tuple(v/k for v in s.project(*q_,z)) for q_,z in((h,z0),(h,z1),(f,z1),(f,z0))]; dst=[s.project(*q_,z) for q_,z in((h,z0),(h,z1),(f2,z1),(f2,z0))]
        m=sk.Matrix(); ok=m.setPolyToPoly([sk.Point(*q_) for q_ in src],[sk.Point(*q_) for q_ in dst])
        if abs(dst[2][0]-dst[0][0])<3: return
        n=np.array([-d2[1],d2[0]])/np.linalg.norm(d2)*.045; e=[s.project(*(f2+w),z) for w,z in((0*n,z0),(0*n,z1),(-n,z1),(-n,z0))]; c.drawPath(poly(e),fill(edge)); c.drawPath(poly(dst),fill(edge))
        c.save(); c.clipPath(poly(dst),sk.ClipOp.kIntersect,True); c.concat(m); c.drawImage(im,0,0,sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.restore(); c.drawPath(poly(dst),fill(INK,.20*abs(math.sin(a)))); 
        if abs(ang(t))>3: c.drawPath(poly(dst),stroke(INK,2.5,.55))
    s.prop(g,layer,t0,t1)
def bounce(t,k,A,d=.16,back=9,hz=2.2,dec=4.):
    """slams from 0 to A, then rebounds"""
    if t<k: return 0.
    if t<k+d: return A*((t-k)/d)**1.6
    u=t-k-d; return A-math.copysign(abs(back*math.sin(u*hz*math.pi))*math.exp(-dec*u),A)
def heelprint(c,a=1.,smear=0.):
    """dusty boot print (cm), heel at the bottom, no words"""
    c.save(); c.rotate(14); col=mix('e9dcc0','2f9e6e',.05); up=spline([(-3.4,-10),(0,-12.4),(3.6,-10),(4.2,-5),(3.2,1.2),(-2.6,1.4),(-4.0,-4.6)],True,.17); he=spline([(-2.9,4.6),(3.0,4.6),(3.2,8.6),(0,10.6),(-3.1,8.6)],True,.15)
    for p in(up,he): c.drawPath(p,fill(col,.92*a)); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); [c.drawPath(poly([(-6,y),(0,y-1.6),(6,y)],False),stroke('24785a',.75,.8*a)) for y in np.arange(-11,12,1.9)]; c.restore(); c.drawPath(p,stroke('cdb98e',.5,a))
    q=random.Random(5)
    for i in range(46): x,y=q.gauss(0,4.6),q.uniform(-14,13); c.drawCircle(x,y,q.uniform(.12,.42),fill(col,.75*a))
    if smear>0: c.drawPath(spline([(-7,-3),(-1,-5),(8,-3.4)],False),stroke(col,4.6,.40*smear))
    c.restore()
def binderc(c,pr=1.,smear=0.,o=.62):
    """biology binder, closed, cover up (cm)"""
    R(c,-12.6,-15.6,26.4,32.4,1.8,'1f6a4e',o); R(c,-13,-16,26,32,1.8,'2f9e6e',o); c.drawRect(sk.Rect.MakeXYWH(-13,-16,4.2,32),fill('24785a')); c.drawPath(poly([(-8.8,-16),(-8.8,16)],False),stroke(INK,.9)); [c.drawCircle(-11,y,.7,fill('c9d2e4')) for y in(-10,0,10)]
    c.drawPath(poly([(-6,-15),(12,-15)],False),stroke('ffffff',1.0,.35)); R(c,-4.6,-13,14,10,1.,'fffdf6',o*.7); lf=spline([(2.4,-12),(6.4,-9.2),(5.6,-5.4),(2.4,-3.8),(-.8,-5.4),(-1.6,-9.2)]); c.drawPath(lf,stroke(INK,1.1)); c.drawPath(lf,fill('9ed36a')); c.drawPath(poly([(2.4,-11.4),(2.4,-3)],False),stroke(INK,.7)); [c.drawPath(poly([(2.4,y),(2.4+g*2.6,y-1.8)],False),stroke(INK,.55)) for y in(-8.6,-6.2) for g in(-1,1)]
    c.save(); c.translate(3.4,3.4); heelprint(c,pr,smear); c.restore()
def binderd2(s=1.):
    """the same binder held in a hand"""
    def f(c,a=None,h=None,ang=0): c.scale(s*.72,s*.72); c.translate(-5,-10); c.rotate(-6); binderc(c,o=1.7)
    return f
def glassesp(s=1.):
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s)
        for g in(-1,1): c.drawCircle(g*9,0,7.2,fill('d9f1ff',.4)); c.drawCircle(g*9,0,7.2,stroke(INK,4.2)); c.drawCircle(g*9,0,7.2,stroke('e8a13a',2.0)); c.drawPath(poly([(g*9-3,-3),(g*9-.5,3)],False),stroke('ffffff',1.6,.8))
        c.drawPath(spline([(-2,-1),(0,-2.4),(2,-1)],False),stroke(INK,2.2))
    return f
BR='e0a53a'
def handle3(c,s,X,Y,Z,ang,sc=1.,glow=0.,tilt=0.,dent=0.):
    """brass cross handle in space"""
    x0,y0,p=pk(s,X,Y,Z); c.save(); c.translate(x0,y0); c.rotate(tilt); c.scale(sc,sc); c.translate(-x0,-y0); L=.074; ol=p*.0040; col=mix(BR,'ff6a2a',glow)
    st_=[pk(s,X,Y,Z-.038)[:2],(x0,y0)]; b=limb(st_,[p*.019,p*.021]); c.drawPath(b,stroke(INK,2*ol)); c.drawPath(b,fill(mix(col,INK,.12)))
    A=[]
    for i in range(4): a=math.radians(ang+i*90); A.append((math.sin(a),pk(s,X+math.cos(a)*L,Y+math.sin(a)*L,Z)))
    for d,(x,y,pp) in sorted(A,key=lambda g:-g[0]):
        q_=limb([(x0,y0),(x,y)],[p*.0095,p*.0085]); c.drawPath(q_,stroke(INK,2*ol)); c.drawCircle(x,y,p*.0125+ol,fill(INK)); c.drawPath(q_,fill(col)); c.drawCircle(x,y,p*.0125,fill(col)); c.drawPath(poly([(lerp(x0,x,.15),lerp(y0,y,.15)-p*.005),(lerp(x0,x,.85),lerp(y0,y,.85)-p*.005)],False),stroke('fff0b8',p*.0045,.9)); c.drawCircle(x-p*.005,y-p*.006,p*.0045,fill('ffffff',.95))
    c.drawCircle(x0,y0,p*.019+ol,fill(INK)); c.drawCircle(x0,y0,p*.019,fill(mix(col,'ffffff',.12))); c.drawCircle(x0,y0,p*.011,fill('5aa7e8')); c.drawCircle(x0-p*.006,y0-p*.007,p*.004,fill('ffffff'))
    if glow>.02: c.drawCircle(x0,y0+p*.03,p*.09,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x0,y0+p*.03),p*.09,[sk.Color(255,140,40,int(200*glow)),sk.Color(255,120,30,0)],[0,1])))
    c.restore()
def football(c,r=11,rot=0):
    c.save(); c.scale(r/11,r/11); c.rotate(rot); p=spline([(-17,0),(-9,-8.4),(0,-10.4),(9,-8.4),(17,0),(9,8.4),(0,10.4),(-9,8.4)],True,.17); c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill('b4572c')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); q=sk.Path(p); q.offset(-2,-4); c.drawPath(q,fill('cf7038')); [c.drawRect(sk.Rect.MakeXYWH(x,-12,2.6,24),fill('ffffff')) for x in(-11.5,9)]; c.restore(); c.drawPath(poly([(-5,-3),(5,-3)],False),stroke('ffffff',1.5)); [c.drawPath(poly([(x,-5),(x,-1)],False),stroke('ffffff',1.3)) for x in(-4,-1.4,1.4,4)]; c.restore()
def steam(s,src,t0,side,layer='mid',v=2.2,seed=1):
    q=random.Random(seed); P_=[(i*.055,q.uniform(-.35,.35),q.uniform(.7,1.2),q.uniform(.5,1.1)) for i in range(60)]
    def f(c,t):
        A=[]
        for d,a,vv,r_ in P_:
            u=t-t0-d
            if 0<u<.7: x,y,p=src(max(.02,t0+d)); e=1-math.exp(-3*u); A.append((x+side*v*vv*p*.30*e,y-p*.34*u*vv+a*p*.18*e,p*.075*r_*(.4+1.3*e)*(1-smooth((u-.35)/.35))))
        for x,y,r_ in A: c.drawCircle(x,y,r_+3,fill('b9b2ee'))
        for x,y,r_ in A: c.drawCircle(x,y,r_,fill('ffffff'))
    s.prop(f,layer)
def pigeon(c,t,s=1.,flap=0.,face=1):
    c.save(); c.scale(s*face,s); hb=1.6*math.sin(t*9)*(1-flap)
    tl=poly([(-10,-7),(-20,-5),(-19,-1),(-9,-3)]); c.drawPath(tl,stroke(INK,2.4)); c.drawPath(tl,fill('6f7ba8')); b=spline([(-11,-5),(-6,-12),(3,-12),(9,-7),(6,-1),(-4,0)],True,.17); c.drawPath(b,stroke(INK,2.8)); c.drawPath(b,fill('a4afd0'))
    n=limb([(5,-8),(9+hb,-16)],[4.6,3.6]); c.drawPath(n,stroke(INK,2.6)); c.drawPath(n,fill('6fb89a')); c.drawCircle(9.6+hb,-18,4.4,stroke(INK,2.8)); c.drawCircle(9.6+hb,-18,4.4,fill('8b98c4')); bk=poly([(13.4+hb,-19),(18+hb,-17.2),(13.4+hb,-16)]); c.drawPath(bk,stroke(INK,1.8)); c.drawPath(bk,fill('f2b33d')); c.drawCircle(11+hb,-19,1.4,fill('ffffff')); c.drawCircle(11.3+hb,-19,.9,fill('ff5a3a'))
    if flap>.05:
        a=math.sin(t*34); [ (lambda w:(c.drawPath(w,stroke(INK,2.4)),c.drawPath(w,fill('c4cce4'))))(spline([(-4,-9),(-10+dx,-22*a-9),(2+dx,-26*a-9),(3,-9)],True,.15)) for dx in(0,)]
    else: w=spline([(-8,-6),(-3,-10),(3,-8),(-1,-4)],True,.17); c.drawPath(w,fill('7f8bb6')); c.drawPath(w,stroke(INK,1.4))
    [c.drawPath(poly([(x,0),(x,4)],False),stroke('ee7d52',1.8)) for x in(-2,2)]; c.restore()
def lockerdoor(c):
    """steel locker door lying on the floor, seen from above (cm): 44 × 188"""
    R(c,-94,-22,188,44,1.6,'2f6f58',2.2); R(c,-93,-21.4,186,41,1.6,'56a884',1.4); R(c,-86,-16.5,172,31,1.2,'4f9a7c',.9)
    for sx in(-1,1): [c.drawPath(poly([(sx*62+i*5*sx,-9),(sx*62+i*5*sx,9)],False),stroke(INK,1.8,.85)) for i in range(5)]
    R(c,-6,10,14,3.6,1,'c9d2e4',1.3)
    # five finger dents on the edge she held
    for i in range(4): c.drawOval(sk.Rect.MakeXYWH(-20+i*6.4,-23,5.4,9),fill('235844')); c.drawOval(sk.Rect.MakeXYWH(-19+i*6.4,-20,3.6,5.4),fill('3a846a'))
    for x in(-60,0,60): R(c,x-6,17.6,12,6,1,'c9d2e4',1.4); c.drawPath(poly([(x-4,24),(x-1,27),(x+2,23.4),(x+5,28)],False),stroke(INK,1.6))
    c.drawPath(poly([(-84,-15),(80,-15)],False),stroke('ffffff',1.2,.45))
def rays(s,x,y,t,col='fff3c0',a=.35,n=14,R_=2400):
    def f(c,tt):
        for i in range(n): an=i*2*math.pi/n+tt*.25; c.drawPath(poly([(x,y),(x+math.cos(an)*R_,y+math.sin(an)*R_),(x+math.cos(an+math.pi/n)*R_,y+math.sin(an+math.pi/n)*R_)]),fill(col,a))
    return f
def rcu(s,name,x=1150,y=1640,ppm=900,z0=1.12,z1=1.26,cy=.42,plate='rest_front',blur=9,**k): return cu(s,plate,name,x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**k)
# ---------------------------------------------------------------- places in the restroom
BAR='c9d2e4'
def barbell(c,bend=0.,w=88):
    """olympic bar, bends under its own plates"""
    B_=[(x,-6*bend*(1-(x/w)**2)+7*bend*(x/w)**2) for x in np.linspace(-w,w,15)]; c.drawPath(spline(B_,False),stroke(INK,6.2)); c.drawPath(spline(B_,False),stroke(BAR,3.4))
    for g in(-1,1):
        for x,h,col in((62,25,'e8443a'),(69,25,'3f7fe0'),(76,19,'ffc23d'),(82,12,'3fa9a0')): y=-6*bend*(1-(x/w)**2)+7*bend*(x/w)**2; R(c,g*x-3.2,y-h,6.4,h*2,2.2,col,1.9); c.drawPath(poly([(g*x-1.2,y-h+3),(g*x-1.2,y+h-3)],False),stroke('ffffff',1.1,.5))
        c.drawPath(poly([(g*86,0+7*bend*.95),(g*92,7*bend)],False),stroke(INK,6)); c.drawPath(poly([(g*86,7*bend*.95),(g*91,7*bend)],False),stroke(BAR,3.2))
def medal(c,s=1.):
    c.scale(s,s)
    for g in(-1,1): p=poly([(g*8,-17),(g*4.6,-18),(-.8*g,-2),(g*1.8,0)]); c.drawPath(p,stroke(INK,1.6)); c.drawPath(p,fill('3f7fe0' if g<0 else 'e8443a'))
    c.drawCircle(0,3,6.2,stroke(INK,2.2)); c.drawCircle(0,3,6.2,fill('ffc93f')); c.drawCircle(0,3,4.2,stroke('d9942a',1.1)); PR.sparkle(c,-.2,3,3.6,1,'fff6c8')
def tapopen(s,t0,t1=None):
    """quarter turn of the hot handle"""
def girl(s,**k): d=dict(emo='dry'); d.update(k); return s.actor('tum',(0,1.12,0),**d)
def bree(s,at=None,**k): a=s.actor('g1',at,speaker='BREE',**k); return a
def speed(s,cx=.5,cy=.45,t0=0.,t1=1e9,col='ffffff',a=.5,r0=620,n=22):
    def f(c,t):
        if not t0<=t<=t1: return
        for i in range(n): an=i*2*math.pi/n+.1*math.floor(t*12); r=r0+60*math.sin(i*3+math.floor(t*12)); c.drawPath(poly([(1920*cx+math.cos(an-.011)*1500,1080*cy+math.sin(an-.011)*1500),(1920*cx+math.cos(an)*r,1080*cy+math.sin(an)*r),(1920*cx+math.cos(an+.011)*1500,1080*cy+math.sin(an+.011)*1500)]),fill(col,a))
    s.prop(f,'screen')
def sweatp(s,a,t0,t1,seed=1,rate=.16,layer='mid'):
    """drops of effort flying off a head"""
    q=random.Random(seed); E=[]; t=t0
    while t<t1: E.append((t,q.uniform(-1.2,1.2),q.uniform(.7,1.5),[None])); t+=rate*q.uniform(.6,1.5)
    def f(c,t):
        for tt,vx,vy,m in E:
            u=t-tt
            if not 0<u<.6: continue
            if m[0] is None: m[0]=bpx(a,'head',(0,16,6))(max(.02,tt))
            x,y,p=m[0]; drop_(c,x+vx*p*u+vx*p*.10,y-vy*p*u+3.6*p*u*u,p*.017*(1-.6*u))
    s.prop(f,layer)
DH,DF=(-3.065,-.85),(-3.065,.15)
def entry(s,ang): swing(s,'rest_door',DH,DF,2.09,ang)
def doorclip(s,a,X=-2.98): a.clipp=lambda t:poly([s.project(-3.05,-.84,0),s.project(-3.05,-.84,2.1),s.project(-3.05,.14,2.1),s.project(-3.05,.14,0)]) if a.pos.at(t)[0]<X else None
def tumlean(s,yaw=68,at=(0,1.10,0),**k):
    d=dict(emo='bored',gl=1,look=(.5,-.3),order=2); d.update(k); y=s.actor('tum',at,yaw=yaw,**d); y.do(-1,dur=.01,lean=22); y.touch(-1,'L',(.24,1.52,.90),.01,'flat'); y.touch(-1,'R',(-.24,1.52,.90),.01,'flat'); return y
def pushon(a,y,hands,t=-1,d=.01):
    for h,o in hands: a.touch(t,h,lambda tt,o=o:y.bone('neck',tt,o),d,'flat')
def strain(a,t0,t1,amp=1.): a.wob(t0,t1,'lean',2.2*amp,2.6); a.wob(t0,t1,'sway',.7*amp,12); a.wob(t0,t1,'hroll',2.4*amp,3.1); return a
def slip(s,a,t0,t1,hz=3.2,amp=15):
    """feet that find no grip"""
    a.wob(t0,t1,'fRf',amp,hz); a.wob(t0,t1,'fLf',amp,hz,3.14); a.wob(t0,t1,'fRu',4,hz,1.4); a.wob(t0,t1,'fLu',4,hz,4.5); a.do(t0,dur=.2,fRf=-12,fLf=-12,fRu=4,fLu=4,fRp=-18,fLp=-18)

# ================================================================ Part 3
TW='ffffff'
def towelf(s=1.,rot=0):
    """folded gym towel, centre origin"""
    def f(c,a=None,h=None,ang=0):
        c.save(); c.scale(s,s); c.rotate(rot)
        for i,(y,w) in enumerate(((5,15),(0,14.4),(-5,13.8))): R(c,-w,y-3.2,2*w,6.4,3.0,'ffffff' if i%2==0 else 'f1f3ff',2.0)
        for x in(-6.4,-3.4): c.drawRect(sk.Rect.MakeXYWH(x,-8,1.8,16),fill('ff9a3c' if x<-5 else '4f9fe0'))
        c.restore()
    return f
def towelhead(s,a,on=lambda t:1.,rub=lambda t:0.):
    """towel thrown over the head, two ends hanging"""
    def f(c,t):
        k=on(t)
        if k<=.01: return
        x,y,p=bpx(a,'head')(t); R_=a.look.head*a.look.h*a.scale*p/100; r=rub(t); dx=R_*.13*math.sin(t*26)*r; c.save(); c.translate(x+dx,y-R_*(1-k)*1.6); c.rotate(5*math.sin(t*26+.6)*r)
        q=[(-1.10,.10),(-.98,-.62),(-.55,-1.08),(0,-1.20),(.55,-1.08),(.98,-.62),(1.10,.10),(1.22,.95),(1.10,1.55+.06*math.sin(t*3)),(.74,1.58),(.72,.95),(.80,.12),(.62,-.40),(.30,-.62),(0,-.68),(-.30,-.62),(-.62,-.40),(-.80,.12),(-.72,.95),(-.74,1.60),(-1.10,1.56+.06*math.sin(t*3+1)),(-1.22,.95)]
        pth=spline([(u*R_,v*R_) for u,v in q],True,.15); w=p*.010; c.drawPath(pth,stroke(INK,w*2)); c.drawPath(pth,fill('ffffff')); c.save(); c.clipPath(pth,sk.ClipOp.kIntersect,True); q2=sk.Path(pth); q2.offset(-R_*.10,-R_*.10); c.drawPath(pth,fill('d9dcf6')); c.drawPath(q2,fill('ffffff'))
        for g in(-1,1): c.drawRect(sk.Rect.MakeXYWH(-1.3*R_ if g<0 else .55*R_,1.18*R_,.75*R_,.09*R_),fill('ff9a3c')); c.drawRect(sk.Rect.MakeXYWH(-1.3*R_ if g<0 else .55*R_,1.32*R_,.75*R_,.07*R_),fill('4f9fe0'))
        [c.drawPath(spline([(u*R_,-1.1*R_),(u*1.2*R_,-.85*R_),(u*1.25*R_,-.6*R_)],False),stroke('c3c7ee',w*.7)) for u in(-.4,0,.4)]; c.restore(); c.restore()
    s.prop(f,'mid')
def bowls(c,sl=0.,s=1.,t=0.,steam_=1,fill_=1.):
    """soup bowl, side view, origin = bottom centre (cm). sl = slosh angle"""
    c.save(); c.scale(s,s); p=spline([(-9,-7),(-7.6,-2.6),(-4,0),(4,0),(7.6,-2.6),(9,-7)],False); p.close(); c.drawPath(p,stroke(INK,2.4)); 
    if fill_>0: c.save(); c.translate(0,-7); c.rotate(sl); c.drawOval(sk.Rect.MakeLTRB(-8.6,-2.4,8.6,2.2),stroke(INK,2)); c.drawOval(sk.Rect.MakeLTRB(-8.6,-2.4,8.6,2.2),fill('f0593a')); c.drawOval(sk.Rect.MakeLTRB(-5,-1.7,2,-.3),fill('ff9a78')); c.restore()
    c.drawPath(p,fill('ffffff')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(-10,-5.4,20,1.7),fill('4f9fe0')); c.drawCircle(6,1,7,fill('c9cdf0',.7)); c.restore()
    if steam_:
        for i in range(3): u=(t*.7+i/3)%1; x=-4+i*4; c.drawPath(spline([(x+1.6*math.sin(t*3+i+j*.9),-10-j*3.2-u*5) for j in range(4)],False),stroke('ffffff',1.5,.85*math.sin(math.pi*u)))
    c.restore()
def trayside(c,items=(),s=1.,t=0.,w=20,col='ff8a4a'):
    """cafeteria tray from the side, origin = middle of its underside; items: fns(c,t)"""
    c.save(); c.scale(s,s)
    for x,it in items: c.save(); c.translate(x,-3); it(c,t); c.restore()
    p=poly([(-w-2,-4.4),(-w+.6,-.6),(w-.6,-.6),(w+2,-4.4),(w+.2,-4.4),(w-1.4,-2.6),(-w+1.4,-2.6),(-w-.2,-4.4)]); c.drawPath(p,stroke(INK,3)); c.drawPath(p,fill(col)); c.restore()
def milk(c,t=0,s=1.): c.save(); c.scale(s,s); R(c,-3.6,-10,7.2,10,.8,'ffffff',1.6); p=poly([(-3.6,-10),(0,-14),(3.6,-10)]); c.drawPath(p,stroke(INK,2)); c.drawPath(p,fill('4f9fe0')); c.drawRect(sk.Rect.MakeXYWH(-3.6,-6.6,7.2,3),fill('4f9fe0')); c.restore()
def applei(c,t=0,s=1.): c.save(); c.translate(0,-4.4*s); apple(c,s=s*.9); c.restore()
def toastw(c,s=1.,bite=0,pull=0.):
    """half a grilled cheese (triangle), centre origin"""
    c.save(); c.scale(s,s); q=spline([(-9.4,6),(-8.6,7.4),(8.6,7.4),(9.4,6),(1.0,-7.6),(-1.0,-7.6)],True,.10); c.save(); c.translate(0,2.2); c.drawPath(q,stroke(INK,2.6)); c.drawPath(q,fill('c77a32')); c.restore()
    ch=spline([(-9.8,6.2),(-7,9.6),(-4.6,7.2),(-1.6,10.6),(1,7.4),(4,9.4),(7,7.2),(9.8,6.2),(0,-6)],True,.12); c.drawPath(ch,stroke(INK,2.2)); c.drawPath(ch,fill('ffc42e')); c.drawPath(q,stroke(INK,2.6)); c.drawPath(q,fill('eeb060')); c.save(); c.clipPath(q,sk.ClipOp.kIntersect,True); q2=sk.Path(q); q2.transform(sk.Matrix.Scale(.80,.76)); q2.offset(0,1.0); c.drawPath(q2,fill('f8cb84'))
    for i in range(4): c.drawPath(poly([(-9+i*5,9),(-3+i*5,-9)],False),stroke('b8682a',1.5,.75))
    c.restore()
    if bite: c.drawCircle(1,-8,4.6,fill('ffffff',0))
    c.restore()
def dball(c,r=11.,rot=0.,col='ff4a4a'):
    c.save(); c.rotate(rot); c.drawCircle(0,0,r,stroke(INK,r*.26)); c.drawCircle(0,0,r,fill(col)); p=sk.Path(); p.addCircle(0,0,r); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawCircle(r*.45,r*.45,r*1.05,fill(INK,.13)); c.drawPath(spline([(-r,-r*.2),(0,r*.25),(r,-r*.2)],False),stroke(mix(col,INK,.35),r*.09)); c.drawPath(spline([(-r*.3,-r),(-r*.05,0),(-r*.3,r)],False),stroke(mix(col,INK,.35),r*.09)); c.drawOval(sk.Rect.MakeXYWH(-r*.62,-r*.70,r*.5,r*.32),fill('ffffff',.8)); c.restore(); c.restore()
def clipb(s=1.,rot=0):
    def f(c,a=None,h=None,ang=0):
        c.save(); c.scale(s,s); c.rotate(rot); R(c,-9,-13,18,25,1.4,'b9783f',1.9); R(c,-7.4,-10.6,14.8,21,.6,'ffffff',1.0); R(c,-4,-14.4,8,3.6,1.2,'c9d2e4',1.5)
        for i in range(6): c.drawCircle(-5,-6.4+i*2.9,1.0,fill('ff5d5d' if i%2 else '4f9fe0')); c.drawPath(poly([(-2.6,-6.4+i*2.9),(5.4-(i*7%4),-6.4+i*2.9)],False),stroke('9aa6cc',1.0))
        c.restore()
    return f
def thumbi(c,s=1.,col='ffffff',o=5.):
    """thumbs up icon, ~100 px, centre origin"""
    c.save(); c.scale(s,s); a=spline([(-14,-2),(2,-20),(6,-42),(16,-44),(22,-32),(17,-10),(40,-10),(46,-2),(43,8),(43,16),(38,24),(37,32),(28,38),(-2,38),(-14,33)],True,.12); b=sk.Path(); b.addRoundRect(sk.Rect.MakeXYWH(-42,-6,22,44),5,5)
    for p in(a,b): c.drawPath(p,stroke(INK,o*2)) if o else None
    for p in(a,b): c.drawPath(p,fill(col))
    c.restore()
def belli(c,s=1.,col='ffffff',o=5.,ring=0.):
    c.save(); c.scale(s,s); c.rotate(ring); a=spline([(-34,24),(-27,12),(-26,-8),(-18,-28),(0,-36),(18,-28),(26,-8),(27,12),(34,24)],True,.13); c.drawCircle(0,-40,6,stroke(INK,o*2)); c.drawCircle(0,-40,6,fill(col)); c.drawCircle(ring*.3,32,9,stroke(INK,o*2)); c.drawCircle(ring*.3,32,9,fill(col)); c.drawPath(a,stroke(INK,o*2)); c.drawPath(a,fill(col)); c.restore()
def bigbtn(c,x,y,w,h,col,press,icon):
    """fat 3D push button on the screen; press 0..1"""
    d=34*(1-press*.85); c.save(); c.translate(x,y); R(c,-w/2,-h/2+34-d*.0,w,h,h*.42,mix(col,INK,.38),9); R(c,-w/2,-h/2-d+34*.0+0,w,h,h*.42,col,9); r_=sk.Path(); r_.addRoundRect(sk.Rect.MakeXYWH(-w/2+20,-h/2-d+14,w-40,h*.30),h*.15,h*.15); c.drawPath(r_,fill('ffffff',.28)); c.translate(0,-d); icon(c); c.restore()
def panel3(c,s,pts,col,o=None,hl=0):
    q=[s.project(*p) for p in pts]; p=poly(q); c.drawPath(p,stroke(INK,o or 5)); c.drawPath(p,fill(col)); return q
def hatch(s,ang,layer='mid',yh=1.70):
    """steel cellar hatch 1.32 x 1.16 m, hinged at the back; ang(t) deg, 0 closed. returns fn(t)→front edge centre (world)"""
    L_,W_=1.18,.68
    def edge(t,k=1.,x=0.,o=0.): a=math.radians(ang(t)); return (x,yh-L_*k*math.cos(a)-o*math.sin(a),.03+L_*k*math.sin(a)+o*math.cos(a)*1.)
    def f(c,t):
        T_=.055; P4=[edge(t,0,-W_),edge(t,0,W_),edge(t,1,W_),edge(t,1,-W_)]; a=math.radians(ang(t)); U=[(x,y+T_*math.sin(a)*1.,z-T_*math.cos(a)) for x,y,z in P4]
        up=ang(t)<52; top=P4 if up else U; bot=U if up else P4
        panel3(c,s,bot,'5a6390'); panel3(c,s,[top[3],top[2],bot[2],bot[3]],'7a84b0'); 
        for i,j in((0,3),(1,2)): panel3(c,s,[top[i],top[j],bot[j],bot[i]],'6a749f')
        panel3(c,s,top,'aeb8d6' if up else '8f99c0'); g=lambda k,x:s.project(*[u+(v-u)*0 for u,v in zip(edge(t,k,x) if up else tuple(np.array(edge(t,k,x))+np.array([0,T_*math.sin(a),-T_*math.cos(a)])),(0,0,0))])
        c.drawPath(poly([g(.10,-W_*.86),g(.10,W_*.86),g(.90,W_*.86),g(.90,-W_*.86)]),stroke('ffffff' if up else '5a6390',3,.7))
        if up:
            for i in range(5):
                for j in range(4): u=g(.20+.15*i,-W_*.64+j*W_*.42); v=g(.20+.15*i+.05,-W_*.64+j*W_*.42+.09); c.drawPath(poly([u,v],False),stroke('7a84b0',5))
        else: c.drawPath(poly([g(.12,-W_*.8),g(.88,W_*.8)],False),stroke('6a749f',12)); c.drawPath(poly([g(.12,W_*.8),g(.88,-W_*.8)],False),stroke('6a749f',12))
        for x in(-W_*.92,W_*.92):
            for k in(.05,.5,.95): q=g(k,x); c.drawCircle(q[0],q[1],5.5,fill(INK)); c.drawCircle(q[0]-1,q[1]-1,3.4,fill('e6ebfa'))
        q0,q1=g(.90,-.16),g(.90,.16); c.drawPath(poly([q0,q1],False),stroke(INK,17)); c.drawPath(poly([q0,q1],False),stroke('ffc23d',9))
    s.prop(f,layer); return edge
def logp(c,L=130,r=17,s=1.):
    """a four hundred pound log, centre origin (cm), seen from the side"""
    c.save(); c.scale(s,s); p=limb([(-L,0),(L,0)],[r,r]); p=sk.Path(); p.addRoundRect(sk.Rect.MakeLTRB(-L,-r,L,r),8,8); c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill('8a5a4a')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-L,-r,L,-r*.35),fill('a8705a')); c.drawRect(sk.Rect.MakeLTRB(-L,r*.45,L,r),fill('5e3a44')); q=random.Random(3)
    for i in range(26): x,y=q.uniform(-L,L),q.uniform(-r*.9,r*.9); w=q.uniform(8,30); c.drawPath(spline([(x,y),(x+w*.5,y+q.uniform(-2,2)),(x+w,y)],False),stroke('5a3440',1.7,.8))
    for x in(-L*.45,L*.38): c.drawOval(sk.Rect.MakeXYWH(x-7,-6,14,11),stroke('5a3440',1.8)); c.drawOval(sk.Rect.MakeXYWH(x-3.4,-3,7,5),stroke('5a3440',1.4))
    c.restore(); e=sk.Rect.MakeLTRB(L-r*.48,-r,L+r*.48,r); c.drawOval(e,stroke(INK,4)); c.drawOval(e,fill('f0cfa0')); [c.drawOval(sk.Rect.MakeLTRB(L-r*.48*k,-r*k,L+r*.48*k,r*k),stroke('c98f5a',1.5)) for k in(.75,.5,.25)]
    b=limb([(-L*.2,-r),(-L*.2-9,-r-14)],[4.6,3.6]); c.drawPath(b,stroke(INK,3.4)); c.drawPath(b,fill('8a5a4a')); [ (c.drawPath(lf,stroke(INK,2)),c.drawPath(lf,fill('58a07c'))) for lf in(spline([(-L*.2-9,-r-14),(-L*.2-22,-r-22),(-L*.2-24,-r-12)],True,.17),spline([(-L*.2-9,-r-15),(-L*.2-4,-r-28),(-L*.2+3,-r-20)],True,.17))]; c.restore()
def boba(c,t=0,s=1.,face=1):
    """bubble tea, origin = bottom centre, 20 units"""
    c.save(); c.scale(s,s); st_=limb([(1,-18),(4.6,-29)],[1.5,1.5]); c.drawPath(st_,stroke(INK,2.2)); c.drawPath(st_,fill('ff5d8f')); p=poly([(-7.4,-17),(7.4,-17),(5.6,0),(-5.6,0)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('f6c79a')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(-8,-17,16,3.6),fill('fff0dc')); q=random.Random(2); [c.drawCircle(-4.6+(i%4)*3.1+q.uniform(-.4,.4),-1.7-(i//4)*2.7+.4*math.sin(t*3+i),1.35,fill('4a2a3e')) for i in range(10)]; c.drawRect(sk.Rect.MakeXYWH(3.6,-17,2,17),fill('ffffff',.35)); c.restore()
    d=spline([(-8,-17),(-6.6,-20.6),(0,-22.4),(6.6,-20.6),(8,-17)],True,.12); c.drawPath(d,stroke(INK,2.4)); c.drawPath(d,fill('ffffff'))
    if face: [c.drawCircle(x,-10.4,.95,fill(INK)) for x in(-2.6,2.6)]; c.drawPath(spline([(-1.3,-9),(0,-8),(1.3,-9)],False),stroke(INK,.9)); [c.drawCircle(x,-8.9,1.1,fill('ff7d9a',.7)) for x in(-4.2,4.2)]
    c.restore()
def scr3(s,x,y,t,k0,fn,r=1.):
    """pop scale helper"""
def pop(t,k,d=.28,o=2.0): return back(clamp((t-k)/d),o) if t>k else 0.
def shine(c,x,y,r,a=1.,col=(255,240,190)): c.drawCircle(x,y,r,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,y),r,[sk.Color(*col,int(255*a)),sk.Color(*col,0)],[0,1])))
def sitb(s,name,at,yaw,h=.45,**k): a=s.actor(name,at,yaw=yaw,sit=h,sitting=1,**k); return a
def tyl(s,at,**k): d=dict(emo='dry',gl=1); d.update(k); return s.actor('tum',at,**d)

SOUP='f0593a'
def decalz(s,X,Y,Z,fn,rot=0.,layer='mid',sc=1.):
    """drawn flat on a horizontal surface at height Z (units cm)"""
    def f(c,t):
        x,y,z=[v(t) if callable(v) else v for v in(X,Y,Z)]; r=math.radians(rot(t) if callable(rot) else rot); cu_,su=math.cos(r)*.01*sc,math.sin(r)*.01*sc
        A=np.array([[cu_,-su,x],[-su,-cu_,y],[0,0,z],[0,0,1.]]); M=s.P@A; M=M/M[2,2]; m=sk.Matrix(); m.setAll(*[float(v) for v in M.flatten()]); c.save(); c.concat(m); fn(c,t); c.restore()
    s.prop(f,layer)
def traytop(c,col='ff8a4a'): R(c,-21,-15,42,30,5,mix(col,INK,.10),2.2); R(c,-18.4,-12.4,36.8,24.8,4,col,.9); c.drawPath(spline([(-16,-10.6),(0,-11),(12,-10.6)],False),stroke('ffffff',1.6,.55))
def bowltop(c,wob=0.,fill_=1.): c.drawCircle(0,0,8.6,stroke(INK,2.4)); c.drawCircle(0,0,8.6,fill('ffffff')); c.drawCircle(0,0,7.0,fill('c9cdf0')); c.drawCircle(wob,0,6.6*fill_,fill(SOUP)); c.drawCircle(wob-1.6,-1.8,2.6*fill_,fill('ff8a66')); [c.drawCircle(wob+dx,dy,.8,fill('7fb04a')) for dx,dy in((2,1.4),(-1.4,2.8),(1,-3.2))]
def carry(s,a,items,off=(27,-13,6),hands='RL',tilt=lambda t:0.,col='ff8a4a',w=20,side=1,on=lambda t:True,layer='mid',sc=1.05):
    """tray held in front of a character in side view (side=1 facing right)"""
    of_=off if callable(off) else (lambda t:off)
    pt=lambda t:(lambda o:bpx(a,'chest',(o[0]*side,o[1],o[2]))(t))(of_(t))
    def f(c,t):
        if not on(t): return
        x,y,p=pt(t); c.save(); c.translate(x,y); c.rotate(tilt(t)); trayside(c,items,p/100*sc*a.look.h,t,w,col); c.restore()
    s.prop(f,layer)
    for h in hands: a.touch(-5,h,lambda t,h=h:(lambda o:a.bone('chest',t,((o[0]-(7 if h=='R' else 1))*side,o[1]-3,o[2]+(8 if h=='R' else -6))))(of_(t)),.01,'flat')
    return pt
def legout(a,t,k=1.,d=.3,foot='R'): a.do(t,dur=d,**{f'f{foot}f':46*k,f'f{foot}u':9*k,f'f{foot}p':30*k})

TOAST=lambda c,t:(c.save(),c.translate(0,-5.2),toastw(c,.62),c.restore())
def upto(t,k,a,b,d=.35): u=smooth((t-k)/d); return tuple(lerp(x,y,u) for x,y in zip(a,b))
def kids(s,skip=(),y0=1.9):
    for i,(x,y,yw,e) in enumerate(((-2.9,2.35,20,'happy'),(-2.05,2.4,-10,'laugh'),(2.25,2.4,10,'grin'),(3.0,2.35,-20,'happy'),(-3.4,1.2,60,'laugh'),(3.5,1.2,-60,'happy'))):
        if i in skip: continue
        a=s.actor(f'k{i}',(x,y,0),yaw=yw,emo=e,seed=40+i,cast=crowd_look(140+i)); a.wob(i*.21,s.dur+1,'hpitch',4,1.3+.2*i); a.wob(i*.3,s.dur+1,'sway',1.2,.9)
SPOON=lambda c,t:bowls(c,2*math.sin(t*3),.92,t)

# ================================================================ Part 4
PINK='ff7fa6'
def smoothie(s=1.,tilt=0,lid=1,fill_=1.):
    """clear cup, origin = middle, 20 cm"""
    def f(c,a=None,h=None,ang=0):
        c.save(); c.scale(s,s); c.rotate(tilt); st_=limb([(1,-10),(4.4,-21)],[1.0,1.0]); c.drawPath(st_,stroke(INK,2)); c.drawPath(st_,fill('6fd08a')); p=poly([(-6.4,-10),(6.4,-10),(4.6,9),(-4.6,9)]); c.drawPath(p,stroke(INK,2.8)); c.drawPath(p,fill('f1f6ff')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(-8,9-17*fill_,16,20),fill(PINK)); [c.drawCircle(x,y,.8,fill('4a2030' if i%2 else '7fb04a')) for i,(x,y) in enumerate(((-3,0),(1,3),(3,-2),(-1,6),(2,6.6),(-3.6,4))) if y>9-17*fill_]; c.drawRect(sk.Rect.MakeXYWH(-5.6,-10,2,20),fill('ffffff',.45)); c.restore()
        if lid: d=spline([(-6.8,-10),(-5,-13.4),(0,-14.6),(5,-13.4),(6.8,-10)],True,.12); c.drawPath(d,stroke(INK,2.4)); c.drawPath(d,fill('ffffff',.95))
        c.restore()
    return f
def receipt(c,s=1.,crush=1.,pink=0.,seed=3):
    """a crumpled receipt, no words"""
    c.save(); c.scale(s,s); q=random.Random(seed); P_=[(-7,-9),(-2,-10.4),(6,-8.4),(8,-3),(6.4,3),(8,8.4),(2,10),(-5,8.6),(-8,4),(-6.4,-2)]; P_=[(x+q.uniform(-1.4,1.4)*crush,y+q.uniform(-1.4,1.4)*crush) for x,y in P_]; p=poly(P_); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill(mix('ffffff',PINK,pink))); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
    [c.drawPath(poly([(-4.6,-6+i*2.6),(3.4-(i*5%3),-5.6+i*2.6)],False),stroke('9aa6cc',.8,.8)) for i in range(5)]; [c.drawPath(poly([(q.uniform(-7,7),q.uniform(-9,9)),(q.uniform(-7,7),q.uniform(-9,9))],False),stroke(INK,.7,.45)) for _ in range(6)]; c.restore(); c.restore()
def notebk(c,s=1.,flap=0.):
    """spiral notebook, centre origin (cm)"""
    c.save(); c.scale(s,s); R(c,-10.6,-13.6,21,27,1.2,'ffffff',1.6)
    if abs(flap)>.03: p=poly([(-10,-13),(10*math.cos(flap*3),-13-8*math.sin(flap*3)),(10*math.cos(flap*3),12-8*math.sin(flap*3)),(-10,13)]); c.drawPath(p,stroke(INK,1.6)); c.drawPath(p,fill('fffdf6'))
    else: R(c,-10,-13,20,26,1.2,'9a6fd0',1.6); st=[(math.cos(a*math.pi/5-math.pi/2)*(5.4 if a%2==0 else 2.4)+1,math.sin(a*math.pi/5-math.pi/2)*(5.4 if a%2==0 else 2.4)-2) for a in range(10)]; c.drawPath(poly(st),fill('ffd23f')); c.drawPath(poly(st),stroke(INK,1.0))
    [c.drawPath(spline([(-12,y),(-10,y-1.2),(-8.4,y)],False),stroke(INK,1.2)) for y in range(-11,13,3)]; c.restore()
def pegp(c,s=1.,open_=0.):
    """wooden clothespin, spring at the origin, jaws to the left; open_ 0..1"""
    c.save(); c.scale(s,s)
    for g in(-1,1):
        c.save(); c.rotate(-g*13*open_); p=poly([(-46,0),(-42,g*3),(-46,g*8),(-20,g*11),(6,g*9),(48,g*(17)),(50,g*9),(8,g*1.2),(-6,g*.4),(-34,0)]); p=spline([(-46,g*.6),(-44,g*7),(-22,g*10.5),(4,g*9),(50,g*19),(52,g*11),(8,g*1.4),(-18,g*2.2),(-34,g*.6)],True,.10); c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill('e8b46a')); c.drawPath(spline([(-40,g*4),(-10,g*7),(46,g*15)],False),stroke('b9783f',1.4,.8)); c.restore()
    c.drawCircle(0,0,8.4,stroke(INK,4)); c.drawCircle(0,0,8.4,fill('c9d2e4')); [c.drawCircle(0,0,r_,stroke('7a84b0',1.6)) for r_ in(6,3.4)]; c.restore()
def ulock(c,s=1.,open_=0.,broken=0.,key=0):
    """steel U-lock: bar at the bottom (centre origin of the bar), shackle upward; open_ lifts the U; broken pulls one arm out"""
    c.save(); c.scale(s,s); c.save(); c.translate(0,-11*open_); c.rotate(-16*broken); g=broken
    U=[(-10,-2),(-10,-24),(-8,-31),(0,-34.6),(8,-31),(10,-24),(10,-2-9*g)]; u=spline(U,False); c.drawPath(u,stroke(INK,8.4,cap=False)); c.drawPath(u,stroke('5a6390',5.0,cap=False)); c.drawPath(spline([(x-1,y) for x,y in U],False),stroke('c9d2e4',1.4,.9))
    if g>.02: p=poly([(6.6,-3-9*g),(8,-.4-9*g),(9.6,-2.6-9*g),(11.4,.4-9*g),(13.2,-3-9*g)]); c.drawPath(p,stroke(INK,2)); c.drawPath(p,fill('e6ebfa'))
    c.restore(); R(c,-15,-4,30,9,3.4,'ff8a3c',2.0); R(c,-15,-4,30,3,1.6,'ffb27a',0); c.drawCircle(0,.6,2.6,fill(INK)); c.drawCircle(0,.6,1.4,fill('ffd23f')); [R(c,x-1.6,-5.6,3.2,3,.8,'2b2440',.8) for x in(-10,10)]; c.restore()
def bikep(c,s=1.,roll=0.,ped=0.,col='2fb7a6',spoke_only=0):
    """bicycle facing right, origin = ground below the middle (cm)"""
    c.save(); c.scale(s,s); W1,W2=(-51,-33),(51,-33); BB=(-6,-31); SE=(-17,-76); HD=(37,-80); 
    for x,y in(W1,W2):
        c.drawCircle(x,y,32,stroke(INK,6.4)); c.drawCircle(x,y,32,stroke('4a4668',3.6)); c.drawCircle(x,y,29,stroke('e6ebfa',1.6))
        for i in range(12): a=roll+i*math.pi/6; c.drawPath(poly([(x,y),(x+math.cos(a)*29,y+math.sin(a)*29)],False),stroke('8f99c0',.9))
        c.drawCircle(x,y,3.4,fill(INK)); c.drawCircle(x,y,2,fill('e6ebfa'))
    for pts in((W1,BB),(W1,SE),(BB,SE),(BB,(36,-72)),(SE,(36,-74)),((36,-84),W2)): p=limb(list(pts),[1.9,1.9]); c.drawPath(p,stroke(INK,3.2)); 
    for pts in((W1,BB),(W1,SE),(BB,SE),(BB,(36,-72)),(SE,(36,-74)),((36,-84),W2)): c.drawPath(limb(list(pts),[1.9,1.9]),fill(col))
    p=limb([SE,(-19,-86)],[1.5,1.5]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('c9d2e4')); q=spline([(-34,-88),(-22,-91),(-8,-88),(-12,-84),(-28,-83)],True,.13); c.drawPath(q,stroke(INK,3)); c.drawPath(q,fill('6b3a22'))
    h=spline([(36,-84),(37,-95),(30,-101),(20,-99)],False); c.drawPath(h,stroke(INK,6)); c.drawPath(h,stroke('c9d2e4',3)); h=limb([(27,-100.6),(18,-98.6)],[2.4,2.4]); c.drawPath(h,stroke(INK,2)); c.drawPath(h,fill('ffc23d'))
    b=poly([(40,-92),(62,-92),(59,-74),(43,-74)]); c.drawPath(b,stroke(INK,3)); c.drawPath(b,fill('d8a060')); [c.drawPath(poly([(41,-88+i*5),(61,-88+i*5)],False),stroke('9a5e2c',1.4)) for i in range(3)]; [c.drawPath(poly([(45+i*5,-91),(45.6+i*4.4,-75)],False),stroke('9a5e2c',1.4)) for i in range(4)]
    c.drawCircle(*BB,7,stroke(INK,3)); c.drawCircle(*BB,7,stroke('ffc23d',1.6)); 
    for g in(0,math.pi): e=(BB[0]+math.cos(ped+g)*15,BB[1]+math.sin(ped+g)*15); c.drawPath(poly([BB,e],False),stroke(INK,4.4)); c.drawPath(poly([BB,e],False),stroke('c9d2e4',2)); R(c,e[0]-5,e[1]-1.4,10,2.8,1,'4a4668',1.2)
    c.restore()
def rainy(s,n=150,a=.55,wind=-.16,seed=4,ground=None,layer='screen'):
    q=random.Random(seed); D_=[(q.uniform(-200,2200),q.uniform(0,1),q.uniform(.7,1.3)) for _ in range(n)]; G=[(q.uniform(-4.6,4.6),q.uniform(-.7,1.5),q.uniform(0,1)) for _ in range(46)]
    def f(c,t):
        for x,ph,k in D_: y=((t*1.9*k+ph)%1)*1300-120; l=62*k; xx=x+wind*y; c.drawPath(poly([(xx,y),(xx+wind*l,y+l)],False),stroke('e6f0ff',2.6*k,a*k*.8))
    s.prop(f,'screen')
    def g(c,t):
        for X,Y,ph in G:
            u=(t*1.7+ph)%1; j=int(t*1.7+ph); X2=X+((j*37)%11-5)*.13; x,y,p=pk(s,X2+(ground or 0),Y,.03); r=p*.055*u; c.drawOval(sk.Rect.MakeXYWH(x-r,y-r*.3,2*r,.6*r),stroke('ffffff',2,.75*(1-u)))
            if u<.35: [c.drawCircle(x+d*p*.03*u*3,y-p*.10*4*(u/.35)*(1-u/.35)*.5,2.2,fill('ffffff',.8)) for d in(-1,1)]
    s.prop(g,'back'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('5a78c0',.10)),'screen')
def wheelp(c,s=1.,rot=0.,flat=0.):
    """tyre + pink hub cap, centre origin, r 36 cm"""
    c.save(); c.scale(s,s); c.rotate(rot); c.drawCircle(0,0,34,stroke(INK,6)); c.drawCircle(0,0,34,fill('4a4668')); [c.drawPath(poly([(math.cos(a)*31,math.sin(a)*31),(math.cos(a)*35,math.sin(a)*35)],False),stroke(INK,1.8)) for a in np.arange(0,6.28,math.pi/12)]; c.drawCircle(0,0,22,stroke(INK,3)); c.drawCircle(0,0,22,fill('e6ebfa')); c.drawCircle(0,0,18,stroke('8f99c0',1.6))
    for i in range(5): a=i*2*math.pi/5; c.drawCircle(math.cos(a)*11,math.sin(a)*11,2.6,fill(INK)); c.drawCircle(math.cos(a)*11,math.sin(a)*11,1.6,fill('ffc23d'))
    c.drawCircle(0,0,5,stroke(INK,2)); c.drawCircle(0,0,5,fill('ee6f8f')); c.restore()
def wrenchp(s=1.,rot=0):
    def f(c,a=None,h=None,ang=0): c.save(); c.scale(s,s); c.rotate(rot); [ (c.drawPath(poly(p,False),stroke(INK,6)),c.drawPath(poly(p,False),stroke('c9d2e4',3.2))) for p in([(-15,0),(15,0)],[(0,-15),(0,15)])]; [ (c.drawCircle(x,y,3.4,fill(INK)),c.drawCircle(x,y,2.1,fill('8f99c0'))) for x,y in((-15,0),(15,0),(0,-15),(0,15))]; c.restore()
    return f
def walnut(c,s=1.,crack=0.):
    c.save(); c.scale(s,s)
    for g in(-1,1):
        c.save(); c.translate(g*3*crack,0); c.rotate(g*14*crack); c.clipRect(sk.Rect.MakeLTRB(-20 if g<0 else 0,-20,0 if g<0 else 20,20)); p=spline([(-7,0),(-5.6,-5),(0,-7.6),(5.6,-5),(7,0),(5,5),(0,6.6),(-5,5)],True,.17); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('c98a4a')); [c.drawPath(spline(q_,False),stroke('8a5530',1.1)) for q_ in([(-5,-2),(-3,0),(-4.4,3)],[(5,-2),(3,0),(4.4,3)],[(-2,-6),(-1.4,-2),(-2.4,2),(-1.4,5)],[(2,-6),(1.4,-2),(2.4,2),(1.4,5)])]; c.restore()
    if crack<.05: c.drawPath(poly([(0,-7.4),(0,6.4)],False),stroke(INK,1.2))
    c.restore()
def stopw(s=1.,hand=lambda t:0.,rot=0):
    """stopwatch, no digits"""
    def f(c,a=None,h=None,ang=0,t=0):
        c.save(); c.scale(s,s); c.rotate(rot); R(c,-2.4,-15.6,4.8,5,1.2,'c9d2e4',1.6); c.save(); c.rotate(38); R(c,-1.7,-14,3.4,4,1,'c9d2e4',1.4); c.restore(); c.drawCircle(0,0,11,stroke(INK,3.4)); c.drawCircle(0,0,11,fill('ff5d5d')); c.drawCircle(0,0,8.4,fill('ffffff')); c.drawCircle(0,0,8.4,stroke(INK,1.1)); [c.drawPath(poly([(math.sin(k)*6.6,-math.cos(k)*6.6),(math.sin(k)*8,-math.cos(k)*8)],False),stroke(INK,1.2 if i%3==0 else .7)) for i,k in enumerate(np.arange(0,6.2,math.pi/6))]
        g=hand(t); 
        if g>0: W_=sk.Path(); W_.moveTo(0,0); W_.arcTo(sk.Rect.MakeLTRB(-6.2,-6.2,6.2,6.2),-90,min(359,g),False); W_.close(); c.drawPath(W_,fill('ffc23d',.75))
        k=math.radians(g); c.drawPath(poly([(0,0),(math.sin(k)*7,-math.cos(k)*7)],False),stroke('e8344a',1.6)); c.drawCircle(0,0,1.3,fill(INK)); c.restore()
    return f
def sofa(c,s=1.,col='ee6f8f'):
    """three seater from the front, origin = bottom centre (cm), 190 wide"""
    c.save(); c.scale(s,s); [R(c,x-4,-9,8,9,1.5,'8a5530',2) for x in(-78,78)]; R(c,-88,-82,176,60,16,mix(col,INK,.10),2.6)
    for x in(-52,0,52): R(c,x-26,-78,52,44,10,col,2)
    for x in(-52,0,52): R(c,x-26,-40,52,18,7,mix(col,'ffffff',.18),2)
    R(c,-92,-24,184,16,6,mix(col,INK,.16),2.6)
    for g in(-1,1): R(c,g*92-13,-58,26,50,12,mix(col,'ffffff',.08),2.6)
    for x,cc in((-58,'ffd23f'),(56,'4fb8d8')): c.save(); c.translate(x,-52); c.rotate(12 if x<0 else -14); R(c,-13,-13,26,26,5,cc,2); c.restore()
    c.restore()
def groundbag(c,s=1.,mud=0.,rot=0.):
    """the blue school bag, origin = bottom centre (cm)"""
    c.save(); c.scale(s,s); c.rotate(rot); hd=spline([(-6,-42),(-5,-49),(5,-49),(6,-42)],False); c.drawPath(hd,stroke(INK,5)); c.drawPath(hd,stroke('2f4fa8',2.4)); b=spline([(-13,-40),(0,-43),(13,-40),(18,-30),(18.6,-6),(15,0),(-15,0),(-18.6,-6),(-18,-30)],True,.13); c.drawPath(b,stroke(INK,3.4)); c.drawPath(b,fill('4f7fe0')); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); q2=sk.Path(b); q2.offset(-4,-3); c.drawPath(b,fill('3a62c0')); c.drawPath(q2,fill('4f7fe0'))
    if mud>0:
        q=random.Random(3); [c.drawCircle(q.uniform(-18,18),q.uniform(-24*min(1,mud)-6,2),q.uniform(2.4,7)*min(1,mud*1.4),fill('6a4430' if i%3 else '8a5c40')) for i in range(16)]
    c.restore(); k=spline([(-12,-22),(12,-22),(12.6,-5),(-12.6,-5)],True,.08); c.drawPath(k,fill('6f9af0',1 if mud<.4 else .55)); c.drawPath(k,stroke(INK,1.6)); c.drawPath(poly([(-14,-30),(14,-30)],False),stroke(INK,1.5)); c.drawCircle(0,-12,3,fill('ffc23d')); c.drawCircle(0,-12,3,stroke(INK,1.2)); c.restore()
def glueb(s=1.):
    def f(c,a=None,h=None,ang=0): c.save(); c.scale(s,s); R(c,-4.6,-12,9.2,16,2.4,'fff3da',1.8); R(c,-4.6,-7,9.2,6,.6,'f08a3c',.8); p=poly([(-2.6,-12),(2.6,-12),(1,-19),(-1,-19)]); c.drawPath(p,stroke(INK,2)); c.drawPath(p,fill('f08a3c')); c.restore()
    return f
def camphone(c,s=1.,t=0.,face=None):
    """phone back toward us: rec dot, lens; no words"""
    R(c,-6.4*s,-15*s,12.8*s,27*s,2.6*s,'2b2440',1.7*s); R(c,-5.6*s,-14*s,6.6*s,8*s,1.8*s,'46406a',.8*s)
    for x,y,r_ in((-3.8,-12,1.5),(-.8,-10,1.5),(-3.8,-8.2,1.1)): c.drawCircle(x*s,y*s,r_*s,fill('8fd0ff')); c.drawCircle(x*s,y*s,r_*.6*s,fill('1c1838')); c.drawCircle((x-.4)*s,(y-.5)*s,.35*s,fill('ffffff'))
    c.drawCircle(3.8*s,-11.6*s,1.1*s,fill('ff3048',.55+.45*math.sin(t*8)))
JK=('j1','j2','j3','j4')
def kira(s,at,**k): d=dict(emo='angry',smear=1); d.update(k); return s.actor('kira',at,**d)
def ty(s,at,**k): d=dict(emo='worried',gl=1,pack=1); d.update(k); return s.actor('tum',at,**d)
def idle(a,i,D): a.wob(i*.23,D+1,'hpitch',3,1.1+.17*i); a.wob(i*.31,D+1,'sway',1.0,.8+.1*i); return a
def pin(y,ky,h='R',off=(0,1,13),t=-1): """forearm of ky laid across y's collarbone"""; ky.touch(t,h,lambda tt:y.bone('neck',tt,off),.01 if t<0 else .16,'fist'); return y
def cold(s,k,a=.30): s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('2a4fc0',a*smooth((t-k)/.4))),'screen')
def wallcrack(s,X,Y,Z,k,seed=7,L=46,layer='back'):
    """cracks in the brick wall (vertical plane), k(t) 0..1"""
    def f(c,t):
        g=k(t)
        if g<=0: return
        x,y,p=pk(s,X,Y,Z); c.save(); c.translate(x,y); c.scale(p/100,p/100); q=random.Random(seed); R0=L*.78*g
        c.drawOval(sk.Rect.MakeLTRB(-R0*1.25,-R0*1.25,R0*1.25,R0*1.25),sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeRadial((0,0),R0*1.25,[skc('7a2f1e',.62),skc('7a2f1e',.34),skc('7a2f1e',0)],[0,.62,1])))
        for i in range(16):
            a=i*2*math.pi/16+q.uniform(-.16,.16); d=R0*q.uniform(.62,.98); c.save(); c.translate(math.cos(a)*d,math.sin(a)*d); c.rotate(q.uniform(-16,16)); w_=q.uniform(8,13); R(c,-w_/2+.8,-2.4+1.2,w_,5,.7,'7a2f1e',0); R(c,-w_/2,-2.4,w_,5,.7,['ef7f45','e06a34','f29358'][i%3],.7); c.restore()
        for i in range(13):
            a=i*2*math.pi/13+q.uniform(-.2,.2); r0=R0*.30; r1=R0*q.uniform(1.05,1.75); n=5; P_=[(math.cos(a+q.uniform(-.13,.13))*lerp(r0,r1,u/n),math.sin(a+q.uniform(-.13,.13))*lerp(r0,r1,u/n)) for u in range(n+1)]
            for u in range(n): c.drawPath(poly([P_[u],P_[u+1]],False),stroke('5a1f1e',2.0*(1-u/n*.75)))
        c.restore()
    s.prop(f,layer)
def ledfin(s,a0=.55): s.fade(s.dur-.14,s.dur,0,a0,col='fff3dc')
CL=Light((-.42,-.86),shade=(.90,.88,.97),rim=(1,1,1))
def pinned(s,ky=True,h=.16,t0=-1,face='scared',kemo='angry',at=(4.72,3.22),**k):
    """she hangs against the bricks, Kira's forearm on her collarbone, the other hand on the strap"""
    y=ty(s,(at[0],at[1],0),yaw=4,emo=face,look=(-.6,.1),lift=h,fRp=-46,fLp=-40,R=(5,-36,6,'open',0),smear=0,**k); y.wob(-1,s.dur+1,'fRf',3,1.3); y.wob(-1,s.dur+1,'fLf',3.4,1.1,1.5)
    kk=kira(s,(at[0]-.62,at[1]-.36,0),yaw=60,emo=kemo,look='tum',lean=7,smw=1.35,order=3) if ky else None
    if ky:
        kk.touch(-1,'R',lambda t:y.bone('neck',t,(13,-5,13)),.01,'fist'); kk.touch(-1,'L',lambda t:y.bone('chest',t,(-15,-2,15)),.01,'fist'); y.do(-1,dur=.01,tug=.5)
        y.touch(-1,'L',lambda t:y.bone('neck',t,(9,-10,19)),.01,'relax')
    return y,kk
def crew(s,at,emo='smug',**k):
    out=[]
    for i,(n,p) in enumerate(zip(JK,at)):
        if p is None: out.append(None); continue
        d=dict(emo=emo,speaker=n.upper(),seed=i+3); d.update(k); a=s.actor(n,(p[0],p[1],0),yaw=p[2],**d); idle(a,i,s.dur); out.append(a)
    return out
def fallp(s,fn,A,v,t0,g=9.8,spin=0.,z0=.02,layer='mid',b=.25,sc=1.):
    """ballistic prop: starts at A (m) at t0 with velocity v (m/s), one small bounce, then stays"""
    tl=(v[2]+math.sqrt(v[2]**2+2*g*(A[2]-z0)))/g
    def f(c,t):
        u=t-t0
        if u<0: return
        w=min(u,tl); X=A[0]+v[0]*w; Y=A[1]+v[1]*w; Z=A[2]+v[2]*w-.5*g*w*w; r=spin*w
        if u>tl:
            q=u-tl; vz=b*abs(v[2]-g*tl); T2=2*vz/g; w2=min(q,T2); X+=v[0]*.4*w2; Y+=v[1]*.4*w2; Z=z0+max(0,vz*w2-.5*g*w2*w2); r+=spin*.25*w2
        x,yy,p=pk(s,X,Y,Z); c.save(); c.translate(x,yy); c.rotate(r); c.scale(p/100*sc,p/100*sc); fn(c,t); c.restore()
    s.prop(f,layer); return t0+tl
def leaves(s,n=7,seed=2,v=.9):
    q=random.Random(seed); D_=[(q.uniform(-6,6),q.uniform(.4,2.2),q.uniform(0,2.6),q.uniform(.7,1.4),q.choice(['f0952c','e0503a','ffc23d'])) for _ in range(n)]
    def f(c,t):
        for X,Y,Z,k,col in D_: x,y,p=pk(s,s.cx0+(X+v*k*t*1.6+6)%12-6,Y,(Z-.42*k*t)%2.6); c.save(); c.translate(x+14*math.sin(t*2.4*k+X),y); c.rotate(60*math.sin(t*2*k+X)); c.scale(p/100,p/100); leafp(c,1.,col); c.restore()
    s.prop(f,'mid')
MF={}
def mayaface(c,t,r):
    """little live portrait of Maya in a circle, origin centre"""
    from sheet import defq
    a=MF.setdefault('a',Actor('maya')); p=sk.Path(); p.addCircle(0,0,r); c.drawCircle(0,0,r,stroke(INK,r*.16)); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawCircle(0,0,r,fill('ffc23d')); k=r/34; c.translate(0,r*3.55); c.scale(k,k); a.draw(c,defq(yaw=10+4*math.sin(t*2),emo='grin',hroll=5*math.sin(t*3)),Light((-.42,-.86),shade=(.93,.92,.985),rim=(1,1,1))); c.restore()
TRK={'rack_oak':[(286,0),(294,90),(301,160),(301,330),(297,380),(292,440),(275,500),(200,540),(612,540),(600,516),(540,512),(492,495),(484,440),(478,370),(473,250),(478,120),(484,0)],'rack_wide':[(125,0),(126,170),(131,230),(131,270),(129,320),(126,370),(118,392),(52,415),(150,415),(240,416),(290,404),(288,398),(240,390),(232,370),(226,310),(224,250),(229,160),(230,0)]}
def trunk(s,layer='mid'):
    """the oak again, in front of whoever hides behind it"""
    nm=s.pname; k=PW/960; p=poly([(x*k,y*k) for x,y in TRK[nm]])
    def f(c,t): c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawImageRect(load(f'{W}/plates/{nm}.png'),sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),sk.Paint()); c.restore()
    s.prop(f,layer)

# ================================================================ Part 5
def binf(c):
    """steel bin, front half, origin = centre of its foot"""
    p=poly([(-21,-60),(21,-60),(17,0),(-17,0)]); c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill('59638f')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(-22,-60,9,60),fill('8590c0',.8)); c.drawRect(sk.Rect.MakeXYWH(10,-60,12,60),fill('3a4070',.55)); c.restore(); [c.drawPath(spline([(-19.6+k,-y),(0,-y+4),(19.6-k,-y)],False),stroke('3a4070',1.4)) for y,k in((44,1),(16,2.6))]; r=spline([(-22.5,-61),(0,-56),(22.5,-61)],False); c.drawPath(r,stroke(INK,7)); c.drawPath(r,stroke('c3cbda',3.6))
def binb(c): e=sk.Rect.MakeLTRB(-22,-66,22,-56); c.drawOval(e,stroke(INK,3.2)); c.drawOval(e,fill('2b2f55'))
def at3(s,X,Y,Z,fn,layer='mid',t0=None,t1=None,sc=1.):
    """prop fn(c,t) in cm at a world point (numbers or functions of t)"""
    v=lambda a,t:a(t) if callable(a) else a
    def f(c,t): x,y,p=pk(s,v(X,t),v(Y,t),v(Z,t)); c.save(); c.translate(x,y); c.scale(p/100*sc,p/100*sc); fn(c,t); c.restore()
    s.prop(f,layer,t0,t1)
def dent5(c,k=1.,a=1.):
    """five finger dents in painted steel (cm)"""
    for x,y,rx,ry,r in((-7.6,-1,1.5,2.7,-18),(-3.2,-5.4,1.5,3.1,-6),(1.2,-6.2,1.5,3.2,2),(5.4,-4.6,1.45,3.0,10),(9.4,3.4,1.9,2.5,42)):
        c.save(); c.translate(x,y); c.rotate(r); c.scale(k,k); c.drawOval(sk.Rect.MakeLTRB(-rx*1.7,-ry*1.5,rx*1.7,ry*1.5),fill('123a72',.35*a,blur=1.1)); c.drawOval(sk.Rect.MakeLTRB(-rx,-ry,rx,ry),fill('12305e',.92*a)); c.drawOval(sk.Rect.MakeLTRB(-rx*.72,-ry*.45,rx*.72,ry*.9),fill('2a63a8',.9*a)); c.drawArc(sk.Rect.MakeLTRB(-rx*1.05,-ry*1.05,rx*1.05,ry*1.05),35,110,False,stroke('d6ecff',.55,.95*a)); c.restore()
    for q_ in(((-7,3),(-10,9),(-9,14)),((2,-10),(4,-15),(3,-19)),((10,0),(15,-3),(18,-2))): c.drawPath(poly(q_,False),stroke('1d4a86',.55,.8*a))
JAG=[(0,-19),(1.6,-15.6),(-1.2,-12.4),(1.9,-9.2),(-.8,-5.8),(1.4,-2.4),(-1.7,1.2),(1.3,4.6),(-1.,8.2),(1.8,11.6),(-.7,15.2),(.8,19)]
def sketch(c):
    """what Maya drew: the two of them, charcoal"""
    g='4a4660'
    for x,y,r in((-5,-3,5.2),(5.2,-2.2,5.2)): c.drawCircle(x,y,r,stroke(g,.95)); c.drawCircle(x+.3,y+.2,r*1.02,stroke(g,.4,.7))
    c.drawPath(spline([(-9.8,-5),(-7.4,-9.2),(-2,-8.6),(-.2,-4.6)],False),stroke(g,2.2)); c.drawPath(spline([(-9.4,-6),(-13,-3),(-12,3)],False),stroke(g,2.0)); c.drawPath(spline([(.2,-3),(2.4,-8.2),(8.6,-8),(10.8,-1),(10.2,3)],False),stroke(g,2.4))
    [c.drawCircle(x,y,.75,fill(g)) for x,y in((-6.8,-3.2),(-3.4,-3),(3.6,-2.4),(7,-2.2))]; [c.drawPath(spline([(x-1.6,y),(x,y+1.4),(x+1.6,y)],False),stroke(g,.8)) for x,y in((-5,-.6),(5.2,.2))]
    c.drawPath(spline([(-11,15.5),(-8.4,5.6),(-5,3.4),(-1.4,5.6),(0,9),(1.6,5.8),(5.2,4),(8.6,6),(11,15.5)],False),stroke(g,1.3)); [c.drawPath(poly([(-10+i*1.4,14.6),(-8.6+i*1.4,9.6)],False),stroke(g,.5,.7)) for i in range(5)]; [c.drawPath(poly([(5+i*1.3,14.6),(6.2+i*1.3,10)],False),stroke(g,.5,.7)) for i in range(4)]; c.drawOval(sk.Rect.MakeLTRB(-12.4,12.4,-7,16.4),fill(g,.22,blur=1.2)); c.drawOval(sk.Rect.MakeLTRB(6,12,12,16),fill(g,.20,blur=1.2))
def draw_(c,half=0,s=1.):
    """the drawing: 0 whole, -1 left half, +1 right half; 28 x 38 cm"""
    c.save(); c.scale(s,s)
    P=[(-14,-19),(14,-19),(14,19),(-14,19)] if not half else ([(half*14,-19)]+JAG+[(half*14,19)])
    p=poly(P); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('fffdf4')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); sketch(c); c.restore()
    if half: c.drawPath(poly([(x+half*.7,y) for x,y in JAG],False),stroke('e3ddc8',1.3))
    c.restore()
def tubep(c,col='e2574c',s=1.,rot=0,open_=1):
    c.save(); c.rotate(rot); c.scale(s,s); p=poly([(-9,-3.4),(6,-2.8),(6,2.8),(-9,3.4)]); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('eef2fb')); q=poly([(-5,-3.2),(2.6,-2.9),(2.6,2.9),(-5,3.2)]); c.drawPath(q,fill(col)); c.drawPath(poly([(-9,-3.6),(-9,3.6)],False),stroke(INK,1.6)); R(c,6,-1.7,3.2,3.4,.6,'fff8ea' if open_ else col,1.4); c.drawPath(poly([(-6,-1.8),(4,-1.4)],False),stroke('ffffff',.9,.8)); c.restore()
TUB=[(-2.02,1.22,'e2574c',20),(-1.70,.98,'4f86d8',-35),(-1.12,1.05,'f2b33d',8),(-.52,1.22,'3fa9a0',150),(-.28,.92,'9a6fd0',70),(-1.42,.72,'7fb04a',-12),(-3.05,1.10,'ee8fb0',110),(.10,1.35,'f08a3c',-60)]
def tubes(s,layer='back'):
    for i,(x,y,c_,r) in enumerate(TUB):
        def f(c,t,c_=c_,r=r,i=i):
            c.save(); c.scale(1,.62); q=spline([(9+math.cos(a)*(5+2*math.sin(a*3+i))+4,math.sin(a)*(3.6+math.sin(a*2+i))) for a in np.linspace(0,6.28,10,endpoint=False)],True,.17); c.rotate(r); c.drawPath(q,fill(c_)); c.drawCircle(11,-1,1.3,fill('ffffff',.6)); c.restore(); tubep(c,c_,1.05,r*.8)
        at3(s,x,y,.02,f,layer)
def scraps(s,layer='back',pts=((-2.0,.62,-14,0),(-.85,.86,24,0))):
    for x,y,r,_ in pts: decal(s,x,y,lambda c,t:draw_(c,0,.95),rot=r,layer=layer)
def portf(c,s=1.,rot=0):
    """art portfolio, black with colour tabs"""
    c.save(); c.scale(s,s); c.rotate(rot); R(c,-20,-28,40,28,1.6,'2f3560',2.4); R(c,-17,-25,34,22,1,'3d4580',.8); [R(c,-14+i*7,-30.6,5,3.4,.6,q,1.) for i,q in enumerate(('e2574c','f2b33d','3fa9a0','ee8fb0'))]; h=spline([(-5,-28),(-4,-32),(4,-32),(5,-28)],False); c.drawPath(h,stroke(INK,3.4)); c.drawPath(h,stroke('c98a4a',1.6)); sp=poly([(13*math.sin(i*math.pi/5)*(.28 if i%2 else .62),-14-13*math.cos(i*math.pi/5)*(.28 if i%2 else .62)) for i in range(10)]); c.drawPath(sp,fill('ffd23f')); c.restore()
def teac(c,s=1.,lv=1.,sl=0.):
    """iced tea in a clear cup, origin = bottom centre"""
    c.save(); c.scale(s,s); st_=limb([(1.5,-4),(4.4,-24)],[.9,.9]); p=poly([(-6,-17),(6,-17),(4.6,0),(-4.6,0)]); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('eaf6ff')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); y=-14*lv; c.drawPath(poly([(-7,y+sl),(7,y-sl),(7,1),(-7,1)]),fill('e08a2c')); c.drawPath(poly([(-7,y+sl),(7,y-sl),(7,y+2.2-sl),(-7,y+2.2+sl)]),fill('f7b552')); [(c.save(),c.translate(x,yy+sl*.4),c.rotate(r),R(c,-1.7,-1.7,3.4,3.4,.7,'fff2dc',.8),c.restore()) for x,yy,r in((-2.6,-11,12),(1.6,-12,-20),(-.4,-7.6,34))]; c.drawRect(sk.Rect.MakeXYWH(-4.6,-17,1.5,17),fill('ffffff',.55)); c.restore(); c.drawPath(st_,stroke(INK,1.8)); c.drawPath(st_,fill('e2574c')); d=spline([(-6.6,-17),(-5,-19.4),(5,-19.4),(6.6,-17)],True,.1); c.drawPath(d,stroke(INK,2.)); c.drawPath(d,fill('ffffff',.92)); le=sk.Path(); le.addCircle(-5.4,-18,2.9); c.drawPath(le,stroke(INK,1.6)); c.drawPath(le,fill('ffe05a')); c.restore()
def teaprop(s=1.,lv=1.): return lambda c,a=None,h=None,ang=0:(c.translate(0,5),teac(c,s*1.35,lv))
def ripple(s,X,Y,t0,n=6,R0=.75,per=.16,layer='back',dur=.9):
    """rings running over the puddle"""
    def f(c,t):
        for i in range(n):
            u=(t-t0-i*per)/dur
            if 0<u<1: 
                pts=[s.project(X+R0*u*math.cos(a),Y+R0*.52*u*math.sin(a),.02) for a in np.linspace(0,6.283,28,endpoint=False)]; c.drawPath(spline(pts),stroke('ffffff',7*(1-u)+1,.9*(1-u))); c.drawPath(spline(pts),stroke('4f8fd0',3*(1-u)+.5,.6*(1-u)))
    s.prop(f,layer)
def frec(s,t0=0,dot=1):
    """viewfinder: thin corners and a red light (no words)"""
    def f(c,t):
        for x,y,a,b in((90,80,1,1),(1830,80,-1,1),(90,1000,1,-1),(1830,1000,-1,-1)): c.drawPath(poly([(x,y+70*b),(x,y),(x+90*a,y)],False),stroke('ffffff',9,.95))
        if dot and int(t*2)%2==0: c.drawCircle(1750,150,20,fill('ff3048'))
    s.prop(f,'screen',t0)
def phframe(s,t0=None,t1=None,col='2b2440',icons=1,like=lambda t:0):
    """the whole picture is a clip on a phone held sideways"""
    def f(c,t):
        p=sk.Path(); p.addRect(sk.Rect.MakeWH(1920,1080)); q=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(150,70,1770,1010),46,46); p.addRRect(q); p.setFillType(sk.PathFillType.kEvenOdd); c.drawPath(p,fill('3f4a86')); b=sk.Path(); b.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(118,38,1802,1042),70,70)); b.addRRect(q); b.setFillType(sk.PathFillType.kEvenOdd); c.drawPath(b,fill(col)); c.drawRRect(q,stroke(INK,8)); c.drawCircle(135,540,9,fill('8fd0ff'))
        if icons:
            u=clamp(t/max(.1,s.dur)); c.drawPath(poly([(230,948),(1690,948)],False),stroke('ffffff',10,.45)); c.drawPath(poly([(230,948),(230+1460*u,948)],False),stroke('ff4a5a',10)); c.drawCircle(230+1460*u,948,17,fill('ffffff'))
        for i in range(int(like(t))): 
            u=(t*.8+i*.137)%1; x=1650+40*math.sin(i*2.1+t*3); y=900-560*u; c.save(); c.translate(x,y); k=2.4*(1-.5*u); c.scale(k,k); c.drawCircle(0,0,13,fill('ffd23f',1-u)); c.drawPath(spline([(-6,-3),(-4,-6),(-2,-3)],False),stroke(INK,2,1-u)); c.drawPath(spline([(2,-3),(4,-6),(6,-3)],False),stroke(INK,2,1-u)); c.drawPath(spline([(-6,2),(0,9),(6,2)],True,.2),fill(INK,1-u)); c.restore()
    s.prop(f,'screen',t0,t1)
def tb(s,xf=None,where='back',t0=None,t1=None): layer(s,'tb',xf or (lambda t:(0,0,0,-1.2,2.3,0)),where,t0,t1)
def tt(s,where='back',t0=None,t1=None): layer(s,'tt',None,where,t0,t1)
def kiraf(s,at,**k): d=dict(emo='angry',smear=0,gl=1,gly=34); d.update(k); return s.actor('kira',at,**d)
SGL=dict(dn=0.,mid=-13.,up=34.)
def rip(s,t0,d=.35,col='fffdf4',y0=.0):
    """the picture itself is torn, top to bottom"""
    q=random.Random(5); J=[(q.uniform(-46,46),i*1160/22-40) for i in range(23)]
    def f(c,t):
        u=(t-t0)/d
        if u<=0: return
        k=min(1,u); n=max(2,int(len(J)*k)); w=170*k*max(0,u-.0)
        L_=[(960+x-w*(1-i/len(J)*.7),y) for i,(x,y) in enumerate(J[:n])]; R_=[(960+x+14+w*(1-i/len(J)*.7),y) for i,(x,y) in enumerate(J[:n])]; e=(960+J[n-1][0],J[n-1][1]+30)
        p=poly(L_+[e]+R_[::-1]); c.drawPath(p,fill('1b1240')); c.drawPath(poly(L_+[e],False),stroke(col,24)); c.drawPath(poly(R_+[e],False),stroke(col,24)); c.drawPath(poly([(x+14,y) for x,y in L_]+[e],False),stroke(INK,4)); c.drawPath(poly([(x-14,y) for x,y in R_]+[e],False),stroke(INK,4))
    s.prop(f,'screen')
def hush(s,t0,a=.55,cx=.5,cy=.42,r=620):
    """the room goes dark around one face"""
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((1920*cx,1080*cy),r*1.9,[skc('1b1240',0),skc('1b1240',0),skc('1b1240',a*smooth((t-t0)/.6))],[0,.42,1]))),'screen')
def sknl(a,b,w=(9,8),col='3d4a86',o=3.): 
    def f(c): g=limb([a,b],list(w)); c.drawPath(g,stroke(INK,2*o)); c.drawPath(g,fill(col))
    return f
WD=dict(exit=(-4.7,2.4,0),maya=(-1.50,1.52,0),chloe=(-2.45,1.02,0),sienna=(-.80,1.62,0),bree=(.25,.85,0))
def leaf2(s,ang,closed='wing_l',X=-4.7,layer_='back',inw=1,Y=2.47):
    """both exit doors; ang(t) >0 = pushed into the room"""
    swing(s,closed,(X-.99,Y),(X-.005,Y),2.22,lambda t:-inw*ang(t),layer_,'7a2f2c'); swing(s,closed,(X+.99,Y),(X+.005,Y),2.22,lambda t:inw*ang(t),layer_,'7a2f2c')
def steel(s):
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-900,-600,2900,1700),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(1920,1080)],[skc('4d93dc'),skc('2f6db8')]))); 
        for x in(300,1960): c.drawRect(sk.Rect.MakeXYWH(x,-500,26,2200),fill('1d4a86')); c.drawRect(sk.Rect.MakeXYWH(x+26,-500,8,2200),fill('8cc0f2',.8))
        for i in range(4): R(c,700,-90+i*62,860,26,13,'1d4a86',0); c.drawRect(sk.Rect.MakeXYWH(715,-67+i*62,830,5),fill('8cc0f2',.7))
        c.drawRect(sk.Rect.MakeLTRB(-900,-600,2900,1700),sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((620,300),900,[skc('ffffff',.20),skc('ffffff',0)])))
    s.color_bg('3f84cc','3f84cc'); s.prop(f,'back')
def hphone(s,scrfn,x=1020,y=600,sc=25,ang=-6,rise=.0,who=None):
    """your phone in your hand, big; scrfn(c,t,w,h) draws the screen"""
    def f(c,t):
        u=back(clamp((t-rise+.05)/.28),1.2) if rise is not None else 1; c.save(); c.translate(x,y+(1-u)*900+6*math.sin(t*1.7)); c.rotate(ang+1.2*math.sin(t*1.3)); bighand(c,CL,60,430+grip_y*.8,sc,-88,'open',side='R',sleeve='a9b0c4',cuff='ffffff',who='tum')
        R(c,-215,-400,430,800,58,'2b2f63',9); r=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-190,-372,190,372),38,38); c.save(); c.clipRRect(r,True); scrfn(c,t); c.restore(); c.drawRRect(r,stroke(INK,5)); c.drawCircle(0,-386,6,fill('8fd0ff'))
        for j,yj in enumerate((112+grip_y,200+grip_y,284+grip_y)): g_=limb([(236,yj+16),(190,yj),(126,yj+4)],[33,33,29]); c.drawPath(g_,stroke(INK,15)); c.drawPath(g_,fill('ffffff'))
        c.restore()
    s.prop(f,'screen')
def vmscr(c,t,v,ring=1.):
    """calling Maya; v = 0 ringing .. 1 straight to the tape"""
    c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill(mix('4f86d8','5b4a8a',v)))
    for i in range(3): u=((t*1.1+i/3)%1); c.drawCircle(0,-120,95+110*u,stroke('ffffff',9*(1-u),.7*(1-u)*(1-v)))
    c.save(); c.translate(0,-120-90*v); c.scale(1-.35*v,1-.35*v); mayaface(c,0,96); c.drawCircle(0,0,97,fill('2a2450',.35*v)); c.restore()
    if v>0: c.save(); c.translate(0,75); u=back(v,1.7); c.scale(u,u); [ (c.drawCircle(g*62,0,44,stroke('ffffff',17)),c.drawPath(poly([(g*62,0),(g*62+30*math.cos(t*4),30*math.sin(t*4))],False),stroke('ffffff',7,.6))) for g in(-1,1)]; c.drawPath(poly([(-62,46),(62,46)],False),stroke('ffffff',17)); c.restore()
def floorsit(a,t=-9,**k):
    d=dict(seat=.10,fwd=26,fside=8,fpit=30,lean=2,flift=2,sitting=1); d.update(k); a.do(t,dur=.01,**d); return a
def mayaf(s,pin=1,emo='cry',at=None,yaw=16,**k):
    """Maya on the floor against the lockers"""
    m=s.actor('maya',at or WD['maya'],yaw=yaw,sit=.10,sitting=1,emo=emo,order=2,**k); floorsit(m)
    if pin: m.do(-5,dur=.01,R=(-8,-26,-15,'fist',0),L=(-8,-26,-15,'fist',0),lean=8)
    return m
def sienp(s,m,at=None,**k):
    """Sienna crouched beside Maya, both hands behind Maya's back"""
    d=dict(emo='smug',look='maya',yaw=-58); d.update(k); n=s.actor('sienna',at or WD['sienna'],sit=.36,sitting=1,order=1,**d); n.do(-9,dur=.01,seat=.36,fwd=-10,lean=20,flift=0,fpit=-40,fside=9,hyaw=24); n.touch(-5,'R',lambda t:m.bone('chest',t,(12,-24,-4)),.01,'fist'); n.touch(-5,'L',lambda t:m.bone('chest',t,(15,-12,-5)),.01,'fist'); return n
def cart(s,ch,u,off=(0,-15,30),sp=1.,rotk=1.):
    """a drawing between Chloe's hands; u(t) 0 whole .. 1 torn"""
    P0=lambda t:bpx(ch,'chest',off)(max(t,.0))
    for h,g in(('R',-1),('L',1)): ch.touch(-5,h,lambda t,g=g:ch.bone('chest',t,(off[0]+g*(12.5+9*u(t)*sp),off[1]+7-6*u(t),off[2]+2)),.01,'pinch')
    def f(c,t):
        x,y,p=P0(t); k=p/100*ch.look.h; v=u(t); c.save(); c.translate(x,y); c.scale(k,k)
        if v<=.01: draw_(c,0,.92)
        else:
            for g in(-1,1): c.save(); c.translate(g*9*v*sp,-3*v); c.rotate(g*24*v*rotk); draw_(c,g,.92); c.restore()
        c.restore()
    s.prop(f,'mid'); return P0
CHH=Look(**{**LOOKS['chloe'].__dict__,'outfit':'hoodie','top':'d92b4b','inner':'ffffff','sleeve':None})
TRK['court_r']=[((1336+.576*x)/2.4,(259+.576*y)/2.4) for x,y in((285,240),(300,400),(318,700),(328,1030),(300,1118),(395,1135),(497,1125),(460,1010),(450,700),(430,470),(424,260))]
def chh(s,at,**k): return s.actor('chloe',at,cast=CHH,speaker='CHLOE',**k)
def students(s,L,emo='happy'):
    out=[]
    for i,(X,Y,yw,sd) in enumerate(L): k=s.actor('viewer',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo=emo,speaker=f'ST{i}',pose=('rest','pockets','clasp','hips')[i%4]); idle(k,i,s.dur); out.append(k)
    return out
def kphone(c,t,face=None,s=1.):
    """phone seen from the front, live picture"""
    c.save(); c.scale(s,s); R(c,-6,-11,12,22,2.2,'2b2440',2.); R(c,-5,-9.6,10,19,1.4,'bfe4ff',.8); 
    if face: face(c,t)
    c.restore()
def dangle(s,k,c_,h=.34,t=-1,at=None):
    """Kira's right fist in the front of Chloe's hoodie, feet off the grass"""
    k.touch(t,'R',lambda tt:c_.bone('neck',tt,(0,-8,14)),.01 if t<0 else .15,'fist')
def bench3(s,emo='worried',chl_=True):
    """the three of them on the front bench of the concrete table"""
    c_=chh(s,(-1.25,1.55,0),yaw=0,sit=.46,sitting=1,emo=emo,order=3) if chl_ else None; n=s.actor('sienna',(-2.0,1.58,0),yaw=8,sit=.46,sitting=1,emo=emo,order=2); r=bree(s,(-.52,1.58,0),yaw=-8,sit=.46,sitting=1,emo=emo,order=2); return c_,n,r
KX,CXX=(1.52,1.35,0),(2.36,1.45,0)
def hoist(s,pose='mid',emo='scared',look=(.7,0),lift=.26,korder=5,**k):
    """Kira holding Chloe up by the hoodie on the lawn, the standard tableau"""
    c_=chh(s,CXX,yaw=k.pop('cyaw',10),emo=emo,look=look,order=3,lift=lift,pose=pose,mopen=0); c_.do(-1,dur=.01,fRp=-20,fLp=-16); kk=kiraf(s,KX,yaw=52,hyaw=-18,look='chloe',order=korder,**k); kk.touch(-1,'R',lambda t:c_.bone('neck',t,(0,-9,14)),.01,'fist'); [c_.wob(-1,s.dur+1,q_,20,2.1,ph) for q_,ph in(('fRf',0),('fLf',3.1))]; return kk,c_
def heap(s,emo='hurt'):
    """Sienna and Bree where the table left them"""
    n=s.actor('sienna',(-1.75,1.5,0),yaw=30,sit=.10,sitting=1,emo=emo,look=(.6,.3),order=1); r=bree(s,(-.75,1.7,0),yaw=30,sit=.10,sitting=1,emo=emo,look=(.6,.3),order=1); [(floorsit(a),a.do(-1,dur=.01,R=(20,-32,4,'open',0),L=(20,-32,4,'open',0))) for a in(n,r)]; return n,r
def crackg(s,X,Y,k,seed=4,L=60): decal(s,X,Y,lambda c,t:crackd(c,clamp((t-k)/.12),seed,L,9,1.3) if t>k else None,layer='back')
TX,KX6=(3.40,.25,0),(2.42,.25,0)
KF=Look(**{**LOOKS['kira'].__dict__,'arm':27})
def tq6(s,at=TX,**k): d=dict(yaw=-50,hyaw=16,emo='bored',look=(-.5,.05),order=5,gl=1,pack=0); d.update(k); return s.actor('tum',at,**d)
def kq6(s,at=KX6,fl=.35,**k): d=dict(yaw=54,hyaw=-18,emo='angry',look=(.6,0),order=4,gl=1,gly=34,smear=0,flush=fl); d.update(k); a=s.actor('kira',at,cast=KF,speaker='KIRA',**d); a.do(-1,dur=.01,R=(14,-6,24,'fist',0),L=(20,-2,22,'fist',0),fRf=-10,fLf=12,fLu=8); return a
def bag6(s,X=4.75,Y=.75): at3(s,X,Y,0,lambda c,t:groundbag(c,1.12),'mid'); crackg(s,X,Y,-1,4,60)
def near(a,off): return lambda t:a.bone('head',t,off)
def past(y,dx=1.,dy=0.,sg=1):
    """a point on the far side of where her head was"""
    return lambda t:(lambda n,h,p:('px',h[1]+p*dx,h[2]+p*dy,60))(None,y.bone('head',-.9,(0,0,0)),abs(y.bone('head',-.9,(0,0,0))[2]-y.bone('pel',-.9,(0,0,0))[2])*.62)
def punch(k,t,tgt,h='R',hold=.10,wind=.14,tw=22):
    """wind-up, snap, recover; the fist passes tgt(t)"""
    sg=1 if h=='R' else -1
    x0,y0,z0=k.pos.at(t-wind-.01); k.do(t-wind,dur=wind+.03,ease='in',at=(max(x0,2.66),y0,z0)); k.do(t+hold+.02,dur=.2,at=(x0,y0,z0)); k.do(t-.035,dur=.001,armh=1 if h=='R' else 2); k.do(t-.03,dur=.06,armx=.7); k.do(t+hold,dur=.10,armx=0); k.do(t-wind,dur=wind*.9,twist=-sg*tw*.7,lean=0); k.touch(t-.03,h,tgt,.05,'fist'); k.do(t-.03,dur=.07,twist=sg*tw,lean=13); k.touch(t+hold,h,None,.12); k.do(t+hold,dur=.16,twist=0,lean=3)
def smearl(s,a,h,t0,t1,col='ffffff',w=26):
    """speed arc behind a fast fist"""
    def f(c,t):
        if not t0<=t<=t1+.10: return
        P=[bpx(a,'wr'+h,(0,0,0))(u)[:2] for u in np.linspace(max(t0,t-.12),min(t,t1),8)]
        if math.dist(P[0],P[-1])>120: c.drawPath(limb(P,[1+w*i/8 for i in range(8)]),fill(col,.55))
    s.prop(f,'mid')
def swoosh(c,x,y,t,L=260,ang=0,col='ffffff'):
    if not 0<t<.4: return
    u=t/.4; c.save(); c.translate(x,y); c.rotate(ang)
    for i,dy in enumerate((-34,0,30)): c.drawPath(limb([(-L*(1-u*.6)+40*i,dy),(L*.2+L*u,dy)],[1,9*(1-u)]),fill(col,.9*(1-u)))
    c.restore()
def bench6(s,**k):
    """Maya with the tea on the overturned bench (mid plate)"""
    d=dict(yaw=-14,hyaw=16,emo='smug',look=(.7,0),order=3); d.update(k); m=s.actor('maya',(-.35,2.05,.36),**d); m.do(-1,dur=.01,R=(4,-12,32,'grip',0)); m.hold(-1,'R',teaprop(1.)); return m
def oakchloe(s,**k):
    d=dict(yaw=-24,emo='scared',look=(-.6,0),order=0,pose='hug',side=-5,hroll=-8); d.update(k); c_=chh(s,(5.46,4.95,0),**d); trunk(s,'mid'); return c_
def tball(c,r=6.5,a=0.):
    c.save(); c.rotate(a); c.drawCircle(0,0,r,stroke(INK,2.2)); c.drawCircle(0,0,r,fill('d7f03c')); p=sk.Path(); p.addCircle(0,0,r); c.clipPath(p,sk.ClipOp.kIntersect,True); [c.drawCircle(g*r*1.25,0,r*.95,stroke('ffffff',1.1)) for g in(-1,1)]; c.restore()
def ringw(s,fn,t0,n=3,R=1500,layer='screen',w=46):
    def f(c,t):
        for i in range(n):
            u=(t-t0-.13*i)/.8
            if 0<u<1: x,y=fn(t); c.drawCircle(x,y,60+R*(1-(1-u)**2),stroke('ffffff',w*(1-u)+2,.75*(1-u)))
    s.prop(f,layer)
def cuffcu(s,folds,x=1000,y=600):
    """close-up: left hand, the sleeve that is too long, and the other hand folding it back. folds = times"""
    def f(c,t):
        n=sum(smooth((t-k)/.28) for k in folds); x1=lerp(x+300,x+20,min(1,n/2)); c.save(); c.translate(x,y); c.rotate(-7); c.translate(-x,-y); bighand(c,CL,x+90,y,27,0,'open',side='L',sleeve='a9b0c4')
        a=poly([(x-1100,y-215),(x1,y-172),(x1,y+172),(x-1100,y+215)]); c.drawPath(a,stroke(INK,16)); c.drawPath(a,fill('a9b0c4')); c.save(); c.clipPath(a,sk.ClipOp.kIntersect,True); c.drawPath(poly([(x-1100,y+100),(x1,y+74),(x1,y+260),(x-1100,y+260)]),fill('8790b4',.5)); [c.drawPath(poly([(x-1100,y-190+i*48),(x1,y-150+i*38)],False),stroke('8d95b5',5,.6)) for i in range(9)]; c.restore()
        m=1+int(n>.5)+int(n>1.5)
        for j in range(m): 
            w=74; bx=x1-26-j*16; g=12+9*j; p=sk.Path(); p.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(bx-w/2,y-172-g,bx+w/2,y+172+g),26,26)); c.drawPath(p,stroke(INK,14)); c.drawPath(p,fill('c6ccdd' if j%2==0 else 'b4bbd0')); [c.drawPath(poly([(bx-w/2+8,y-130+i*44),(bx+w/2-8,y-130+i*44)],False),stroke('8d95b5',4,.7)) for i in range(7)]
        c.restore()
        v=max([0]+[math.sin(math.pi*clamp((t-k+.10)/.5)) for k in folds]); nr=clamp((t-folds[0]+.55)/.3)*(1-smooth((t-folds[-1]-.45)/.3)); bighand(c,CL,lerp(x+900,x1+210-90*v,nr),lerp(-300,y-300-30*v,nr),22,128,'pinch',side='R',sleeve='a9b0c4')
    s.prop(f,'screen')

# ================================================================ Part 7
def mq(a,t=-1,teeth=0): a.do(t,dur=.05,mopen=0,teeth=teeth); return a
def tq(s,at,**k): d=dict(yaw=-50,hyaw=16,emo='bored',look=(-.5,.05),order=5,gl=1,pack=0); d.update(k); return s.actor('tum',at,**d)
def jj(s,n,at,**k): d=dict(emo='angry',speaker=n.upper(),order=4); d.update(k); return s.actor(n,at,**d)
def J4(s,at,**k): return jj(s,'j4',at,scale=1.17,**k)
def tumble(a,t0,t1,C,r0,r1,h=.74,n=14,e=lambda u:u):
    """body centre follows C(u) (world m) while the body turns from r0 to r1 degrees (clockwise)"""
    def P(u): r=math.radians(lerp(r0,r1,e(u))); x,y,z=C(u); return (x-h*math.sin(r),y,z-h*math.cos(r))
    a.do(t0-.001,dur=.001,at=P(0),rot=r0)
    for i in range(n): u=(i+1)/n; a.do(t0+(t1-t0)*i/n,dur=(t1-t0)/n,ease='lin',at=P(u),rot=lerp(r0,r1,e(u)))
    return P(1)
def shad(s,fn,w=.42,a=.30,layer='back',t0=None,t1=None):
    """soft contact shadow at fn(t)=(X,Y,height)"""
    def f(c,t): X,Y,z=fn(t); x,y,p=pk(s,X,Y,.01); k=1/(1+1.2*max(0,z)); c.drawOval(sk.Rect.MakeLTRB(x-p*w*k,y-p*w*.20*k,x+p*w*k,y+p*w*.20*k),fill('2a1440',a*k,blur=p*.03))
    s.prop(f,layer,t0,t1)
def dz(s,a,t0=0,r=44,off=(0,34,0),t1=1e9): s.prop(lambda c,t:stars(c,*(lambda b:(b[0],b[1]))(bpx(a,'head',off)(t)),t,r) if t0<=t<t1 else None,'mid')
def birdies(s,a,t0=0,r=70):
    """little birds circling a dazed head"""
    def f(c,t):
        if t<t0: return
        x,y,p=bpx(a,'head',(0,30,0))(t)
        for i in range(3):
            q=t*3.2+i*2.09; c.save(); c.translate(x+math.cos(q)*r,y+math.sin(q)*r*.3); g=1 if math.sin(q)>0 else -1; c.scale(g*r/40,r/40); b=sk.Rect.MakeLTRB(-9,-6,8,6); c.drawOval(b,stroke(INK,3)); c.drawOval(b,fill(('ffd23f','8fd0ff','ff9ab0')[i])); w=spline([(-4,-2),(-6,-12*math.sin(t*22+i)),(4,-2)],True,.15); c.drawPath(w,stroke(INK,2.4)); c.drawPath(w,fill('ffffff')); c.drawPath(poly([(8,-2),(13,0),(8,2)]),fill('ff8a3a')); c.drawCircle(4,-2,1.2,fill(INK)); c.restore()
    s.prop(f,'mid')
def lidd(c,w=1.,dent=0.,s=1.,rot=0.):
    """aluminium trash-can lid seen from its top face, 27 cm radius; w squeezes it sideways"""
    c.save(); c.rotate(rot); c.scale(s*w,s); r=27; c.drawCircle(0,0,r,stroke(INK,3.2/max(w,.4))); c.drawCircle(0,0,r,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-20,-24),(20,24)],[skc('f2f6fd'),skc('b4bfd4'),skc('8f9bb6')],[0,.55,1])))
    for q,cc,ww in((23.2,'8f9bb6',1.6),(17,'ffffff',1.4),(16,'8f9bb6',1.3)): c.drawCircle(0,0,q,stroke(cc,ww,.9))
    for i in range(8): a=i*math.pi/4+.2; c.drawPath(poly([(math.cos(a)*17.5,math.sin(a)*17.5),(math.cos(a)*22.5,math.sin(a)*22.5)],False),stroke('8f9bb6',1.2,.7))
    if dent>0: 
        c.save(); c.scale(dent,dent); [c.drawOval(sk.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry),fill('5f6b8c',.75)) for x,y,rx,ry in((0,3,5.6,5.2),(-5,-6.4,1.6,4),(-1.6,-8.2,1.6,4.4),(1.9,-8,1.6,4.2),(5.2,-5.8,1.5,3.7),(8,1.6,3,1.7))]; c.restore()
    else: R(c,-8,-2.6,16,5.2,2.4,'e4eaf6',2.)
    c.restore()
def lidon(s,X,Y,Z,t1=None): at3(s,X,Y,Z,lambda c,t:(R(c,-38,-4,76,7,3,'c9d2e4',2.6),(lambda p:(c.drawPath(p,stroke(INK,2.6)),c.drawPath(p,fill('dfe6f2'))))(spline([(-33,-4),(-20,-12),(20,-12),(33,-4)],True,.12)),R(c,-7,-18,14,6,2.6,'c9d2e4',2.2)),'back',t1=t1)
def hst(c,p0,p1,k):
    """field-hockey stick from grip end p0 to hook end p1 (px); k = px per cm"""
    a=np.array(p0,float); b=np.array(p1,float); d=b-a; n=np.linalg.norm(d)+1e-6; d/=n; v=np.array([-d[1],d[0]]); L_=n
    P=[a,a+d*L_*.5,b-d*7*k,b+d*1*k+v*1.5*k,b+d*3.4*k+v*7*k,b-d*2*k+v*12*k]; m=limb([P[0],P[1],P[2]],[1.9*k,1.8*k,2.1*k]); h=spline(P[2:],False,.22)
    for q,w in((INK,7.2),): c.drawPath(m,stroke(q,2.6*k)); c.drawPath(h,stroke(q,w*k))
    c.drawPath(m,fill('d99a52')); c.drawPath(h,stroke('d99a52',4.6*k)); c.drawPath(poly([a+d*4*k-v*.5*k,b-d*8*k-v*.5*k],False),stroke('f3c88c',.9*k)); g=limb([a,a+d*24*k],[2.2*k,2.2*k]); c.drawPath(g,stroke(INK,1.6*k)); c.drawPath(g,fill('4f86d8')); [c.drawPath(poly([a+d*(4+5*i)*k-v*2*k,a+d*(6.4+5*i)*k+v*2*k],False),stroke('ffffff',1.*k,.9)) for i in range(4)]
STL=92.
def stk(s,a,g0,ang,layer='mid',L=STL,on=lambda t:True):
    """stick with its grip end near point g0(t)=(x,y,ppm) pointing at ang(t) degrees (0 right, -90 up)"""
    def f(c,t):
        if not on(t): return
        x,y,p=g0(t); k=p/100*(a.look.h*a.scale if a else 1); r=math.radians(ang(t)); hst(c,(x-math.cos(r)*12*k,y-math.sin(r)*12*k),(x+math.cos(r)*L*k,y+math.sin(r)*L*k),k)
    s.prop(f,layer)
def cupe(c,s=1.,drip=0.,t=0.):
    """the plastic cup with nothing but three melting ice cubes"""
    c.save(); c.scale(s,s); p=poly([(-6,-17),(6,-17),(4.6,0),(-4.6,0)]); c.drawPath(p,stroke(INK,2.)); c.drawPath(p,fill('eaf6ff')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(-6,-1.3,12,2),fill('f0b56a',.8))
    for x,y,r in((-2.5,-2.7,8),(1.9,-2.5,-14),(-.2,-6.2,24)): c.save(); c.translate(x,y+.25*math.sin(t*2+x)); c.rotate(r); R(c,-1.95,-1.95,3.9,3.9,.9,'cfeaff',.8); c.drawPath(poly([(-1.1,-.9),(.6,-1.1)],False),stroke('ffffff',.6)); c.restore()
    c.drawRect(sk.Rect.MakeXYWH(-4.6,-17,1.4,17),fill('ffffff',.7)); c.restore(); st_=limb([(1.2,-3),(4.4,-25)],[.9,.9]); c.drawPath(st_,stroke(INK,1.7)); c.drawPath(st_,fill('e2574c')); d=spline([(-6.6,-17),(-5,-19.2),(5,-19.2),(6.6,-17)],True,.1); c.drawPath(d,stroke(INK,1.8)); c.drawPath(d,fill('ffffff',.95)); c.restore()
def cupprop(s=1.): return lambda c,a=None,h=None,ang=0:(c.translate(0,5),cupe(c,s*1.35))
def totep(c,s=1.):
    """Maya's canvas tote with paint on it; origin = bottom centre"""
    c.save(); c.scale(s,s); h=spline([(-7,-26),(-6,-38),(6,-38),(7,-26)],False); c.drawPath(h,stroke(INK,4.6)); c.drawPath(h,stroke('e8d3a6',2.4)); p=spline([(-13,-27),(13,-27),(15,-3),(12,0),(-12,0),(-15,-3)],True,.07); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('fff1d2')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(5,-30,14,34),fill('e6cf9f',.55))
    for i,(x,y,r,q) in enumerate(((-6,-16,4.4,'ffc23d'),(4,-9,3.8,'4f86d8'),(-3,-6,2.9,'ee5f7a'),(7,-20,2.8,'3fa9a0'),(-9,-6,2.,'9a6fd0'),(1,-21,1.8,'ff8a3a'))): c.save(); c.translate(x,y); c.drawPath(blobpath(i+3,r),fill(q)); c.restore()
    c.restore(); [(R(c,x,-35+i*1.5,2.4,10,.8,q,1.4)) for i,(x,q) in enumerate(((-5,'e2574c'),(-1,'f2b33d'),(3,'4f86d8')))] ; c.restore()
MKC=['e2574c','ff8a3a','f2b33d','ffe05a','a7d84a','4f9d5a','3fa9a0','58b8ea','4f86d8','7a5ad8','b98af0','ee8fb0']
def mbox(c,s=1.,t=0,ribbon=1):
    """sealed box of artist markers, clear window: 6 rows x 12"""
    c.save(); c.scale(s,s); R(c,-23,-32,46,32,2.4,'2f3560',2.6); R(c,-20.5,-29.5,41,24.5,1.4,'fffdf6',1.2)
    for j in range(6):
        for i in range(12): x=-19.4+i*3.3; y=-28.6+j*3.95; col=mix(MKC[i],('ffffff','ffffff','ffffff','2a2440','2a2440','2a2440')[j],(.5,.28,0,.0,.18,.36)[j]); R(c,x,y,2.5,3.2,.7,col,.35)
    c.drawPath(poly([(-20.5,-10),(-8,-29.5),(-2,-29.5),(-14.5,-5),(-20.5,-5)]),fill('ffffff',.22)); [c.drawCircle(-6+i*6,-2.5,1.5,fill(q)) for i,q in enumerate(('e2574c','f2b33d','4f86d8'))]; c.restore()
def fryb(c,s=1.,n=9,gone=0):
    c.save(); c.scale(s,s)
    for i in range(n):
        if i<gone: continue
        x=-6.6+i*13.2/(n-1); a=(i-(n-1)/2)*5; c.save(); c.translate(x*.8,-7); c.rotate(a); R(c,-1.2,-11-2*((i*5)%3),2.4,14,.6,'ffd04a',1.3); c.restore()
    p=poly([(-8.4,-9),(8.4,-9),(6.2,0),(-6.2,0)]); c.drawPath(p,stroke(INK,2.2)); c.drawPath(p,fill('ee4a4a')); c.drawPath(poly([(-2.6,-9),(2.6,-9),(2,0),(-2,0)]),fill('ffffff')); c.restore()
def cookie(c,s=1.,r=6): 
    c.save(); c.scale(s,s); c.drawCircle(0,0,r,stroke(INK,2.)); c.drawCircle(0,0,r,fill('d99a52')); [c.drawCircle(x*r/6,y*r/6,1.05,fill('6b3a22')) for x,y in((-2.6,-2),(1.6,-3),(3,1),(-1,1.6),(-3.4,2),(1,3.6))]; c.restore()
def cookp(c,s=1.): c.save(); c.scale(s,s); e=sk.Rect.MakeLTRB(-10,-3,10,1.6); [(c.save(),c.translate(x,y),c.scale(1,.72),cookie(c,.95,5.4),c.restore()) for x,y in((-4,-5),(4,-5),(0,-8.6))]; c.drawOval(e,stroke(INK,2.2)); c.drawOval(e,fill('ffffff')); c.restore()
def marker(s=1.,cap=0):
    """black felt pen in a hand"""
    def f(c,a=None,h=None,ang=0): c.save(); c.scale(s,s); R(c,-1.7,-9,3.4,17,1.2,'2b2838',2.); R(c,-1.7,-12.5,3.4,4.4,1.,'f4f4fb',1.6) if not cap else R(c,-1.9,-14,3.8,7,1.4,'4a4660',1.6); c.drawRect(sk.Rect.MakeXYWH(-1.0,-6,.9,12),fill('ffffff',.35)); c.restore()
    return f
def crowdrow(s,rows,emo='shock',pose='rest',yawc=0.,X0=0.,seed=0,layer='back'):
    """rows of still students: (Y, x0, x1, n) looking at X0"""
    q=random.Random(seed); L=[]
    for Y,a,b,n in rows:
        for i in range(n): X=lerp(a,b,(i+.5)/n)+q.uniform(-.12,.12); L.append((Y+q.uniform(-.12,.12),X,q.randrange(1,60)))
    L.sort(reverse=True)
    def f(c,t):
        for Y,X,sd in L: x,y,p=pk(s,X,Y,0); person(c,x,y,p,sd,pose if isinstance(pose,str) else pose[sd%len(pose)],emo if isinstance(emo,str) else emo[sd%len(emo)],yaw=clamp((X0-X)*16,-60,60),hop=.004*math.sin(t*1.4+sd))
    s.prop(f,layer); return L
def sitd(s,n,at,yaw,emo='hurt',look=(0,-.7),order=2,**k):
    """sitting dazed on the grass"""
    a=J4(s,at,yaw=yaw,sit=.10,sitting=1,emo=emo,look=look,order=order,**k) if n=='j4' else (kiraf(s,at,yaw=yaw,sit=.10,sitting=1,emo=emo,look=look,order=order,flush=.6,**k) if n=='kira' else jj(s,n,at,yaw=yaw,sit=.10,sitting=1,emo=emo,look=look,order=order,**k)); floorsit(a); a.do(-1,dur=.01,R=(20,-32,4,'open',0),L=(20,-32,4,'open',0),mopen=0); return a
def hall7(s): s.plate('oak_lkm'); s.cx0=9.8
def opal(c,x,y,sc,ang=-100,sleeve='a9b0c4'): bighand(c,CL,x,y,sc,ang,'open',side='L',sleeve=sleeve)
PRN=Look(**{**LOOKS['coach'].__dict__,'hair':'8a8fa8','hairhi':'c4c8dc','style':'flat','hat':None,'outfit':'jacket','top':'5b4a9a','inner':'ffffff','sleeve':None,'pants':'3a3f78','shoe':'2b2440','stache':1,'belly':4,'h':1.13})
def OFC(sd=0): return Look(**{**LOOKS['driver'].__dict__,'style':'cap','hat':'2b3f9a','outfit':'jacket','top':'3a5fc0','inner':'cfe0ff','sleeve':None,'pants':'2b2f63','shoe':'2b2440','stache':0 if sd else 1,'belly':0 if sd else 3,'h':1.10 if sd else 1.06,'hair':'5a3420' if sd else '2d2433'})
def ksit(s,at=(1.45,1.5,0),yaw=-48,emo='scared',look=(-.7,.2),**k):
    """Kira on the grass, leaning back on her palms"""
    d=dict(hyaw=14,order=4,flush=.2); d.update(k); a=kiraf(s,at,yaw=yaw,sit=.10,sitting=1,emo=emo,look=look,**d); floorsit(a); a.do(-1,dur=.01,lean=-12,R=(22,-34,-8,'open',0),L=(22,-34,-8,'open',0),mopen=0); return a
def mboxp(s,a,t0=-1,t1=1e9,sc=.92,off=(0,-8,30)):
    """marker box held in both hands of a"""
    for h,g in(('R',-1),('L',1)): a.touch(t0,h,lambda t,g=g:a.bone('chest',t,(off[0]+g*20*sc,off[1]-14,off[2]+2)),.01 if t0<0 else .3,'grip')
    s.prop(lambda c,t:(lambda b:(c.save(),c.translate(b[0],b[1]+b[2]*.0016*a.look.h*100*sc*.0),c.scale(b[2]/100,b[2]/100),c.translate(0,16),mbox(c,sc),c.restore()))(bpx(a,'chest',off)(t)) if t0<=t<t1 else None,'mid')
def vicon(c,kind,t):
    """round picture bubble: 'vend' machine with a heart-less can / 'film' camera"""
    c.drawCircle(0,0,92,stroke(INK,12)); c.drawCircle(0,0,92,fill('fff6dc' if kind=='vend' else 'dff3ff'))
    if kind=='vend':
        R(c,-40,-62,80,124,8,'e2574c',7); R(c,-31,-52,46,70,4,'2b2f63',4); [R(c,-26+i*14,-46+j*22,9,14,2,('ffd23f','4fc06a','58b8ea')[(i+j)%3],0) for i in range(3) for j in range(3)]; R(c,22,-46,11,30,2,'fff6dc',3); R(c,-28,30,56,18,4,'3a2440',3)
    else:
        R(c,-52,-32,74,64,10,'5b4a9a',7); p=poly([(26,-8),(54,-28),(54,28),(26,8)]); c.drawPath(p,stroke(INK,7)); c.drawPath(p,fill('5b4a9a')); c.drawCircle(-15,0,17,stroke(INK,6)); c.drawCircle(-15,0,17,fill('bfe4ff')); c.drawCircle(10,-20,5+2*math.sin(t*6),fill('ff3048'))
def nookT(s,cup=1):
    """things standing on the little corner table"""
    pass

# ================================================================ Part 1 remake
def cm(s,t,X,Y,Z,z,dur=0,ease='smooth',rot=0,dx=0,dy=0): x,y=s.project(X,Y,Z); return s.cam(t,x+dx,y+dy,z,dur=dur,ease=ease,rot=rot)
def body(a,t,rot,C,dur=.01,ease='smooth',h=.74):
    """body centre C (world m) at in-plane angle rot"""
    r=math.radians(rot); a.do(t,dur=dur,ease=ease,rot=rot,at=(C[0]-h*math.sin(r),C[1],C[2]-h*math.cos(r))); return a
def bshad(s,a,w=.62,al=.34,t0=None,t1=None,Y=None):
    """soft shadow under a flying or lying body (follows its middle)"""
    def f(c,t):
        p0=a.pos.at(t); r=math.radians(a.tr['rot'].at(t)); X=p0[0]+.62*math.sin(r); z=max(0,p0[2]+.62*math.cos(r)-.18); ww=lerp(.22,w,abs(math.sin(r))); x,y,p=pk(s,X,p0[1] if Y is None else Y,.01); k=1/(1+.9*z)
        c.drawOval(sk.Rect.MakeLTRB(x-p*ww*k,y-p*.085*k,x+p*ww*k,y+p*.10*k),fill('1c0f3c',al*k,blur=p*.022))
    a.shadow=0; s.prop(f,'back',t0,t1)
def pillow(s_=1.,col='bfe0ff'):
    def f(c,a=None,h=None,ang=0):
        c.save(); c.rotate(-math.degrees(ang) if False else 0); c.scale(s_,s_); p=spline([(-15,-20),(0,-17),(15,-20),(13,0),(15,20),(0,17),(-15,20),(-13,0)],True,.15); c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(5,-24,14,48),fill(INK,.10)); [c.drawRect(sk.Rect.MakeXYWH(-16,y,34,3),fill('ffffff',.6)) for y in(-9,5)]; c.restore(); c.restore()
    return f
def speedl(s,t0,t1,Y,zs,L=1.1,col='ffffff',a=.8,w=.012,vx=7.,X0=-2.5,X1=2.5,seed=1):
    """horizontal speed streaks in the room"""
    q=random.Random(seed); S_=[(q.uniform(X0,X1),q.uniform(*zs),q.uniform(.5,1.)*L,q.uniform(0,1)) for _ in range(12)]
    def f(c,t):
        k=clamp((t-t0)/.08)*clamp((t1-t)/.12)
        if k<=0: return
        for X,z,l,ph in S_: X_=X0+((X-X0)-vx*(t+ph))%(X1-X0); x0,y0,p=pk(s,X_,Y,z); c.drawPath(limb([(x0,y0),(x0+l*p,y0)],[p*w,1]),fill(col,a*k))
    s.prop(f,'mid')
def lens(s,k,seed=3,n=6,col='ffe3ee'):
    """drops that hit the camera and slide down"""
    q=random.Random(seed); D_=[(q.uniform(120,1800),q.uniform(60,900),q.uniform(26,88),q.uniform(0,.10),q.uniform(20,70)) for _ in range(n)]
    def f(c,t):
        for i,(x,y,r,d,v) in enumerate(D_):
            u=t-k-d
            if u<0: continue
            e=back(clamp(u/.12)); yy=y+v*max(0,u-.2)**1.5; c.save(); c.translate(x,yy); p=goo(seed+i,max(1,r*e)); c.drawPath(p,stroke(INK,7)); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); g=sk.Path(p); g.offset(-r*.12,-r*.14); c.drawPath(g,fill('fff7fa')); c.restore()
            if i%3==0: c.drawCircle(r*.2,r*.1,r*.2*e,fill('b8327a')); c.drawCircle(r*.13,r*.03,r*.06*e,fill('ffffff',.85))
            c.restore()
    s.prop(f,'screen')
def facesplat(s,a,k,pts=((-16,-6,8.5),(-20,8,5.5),(-7,-15,4.6),(8,-17,3.),(-25,-1,3.4)),col='ffe3ee'):
    def f(c,t):
        if t<k: return
        e=back(clamp((t-k)/.14)); 
        for i,(dx,dy,r) in enumerate(pts): x,y,p=bpx(a,'head',(dx,dy,24))(t); r_=r*p/100*e; c.save(); c.translate(x,y); g=goo(20+i,max(1,r_)); c.drawPath(g,stroke(INK,p*.011)); c.drawPath(g,fill(col)); c.restore()
    s.prop(f,'mid')
def impact(s,t0,fn,r=320,layer='mid'):
    """star burst with rings at fn → (X,Y,Z)"""
    def f(c,t):
        if not t0<=t<t0+.9: return
        x,y,p=pk(s,*fn); PR.burst(c,x,y,t-t0,r=r,n=16,col='ffffff'); PR.burst(c,x,y,t-t0-.03,r=r*.68,n=12,col='ffd95a')
        for i in range(2):
            u=(t-t0-i*.09)/.45
            if 0<u<1: c.drawCircle(x,y,r*(.3+1.5*u),stroke('ffffff',12*(1-u)+1,.8*(1-u)))
    s.prop(f,layer)
def flash(s,t0,a=.75,d=.13,col='ffffff'): s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill(col,a*(1-(t-t0)/d))) if t0<=t<t0+d else None,'screen')

def goo(seed,r):
    """soft yogurt splat: round body, a few smooth lobes, one drip"""
    q=random.Random(seed*7+1); g=sk.Path(); g.addOval(sk.Rect.MakeLTRB(-r*.80,-r*.76,r*.80,r*.78)); a0=q.uniform(0,6.28); n=6
    for i in range(n):
        a=a0+6.283*i/n+q.uniform(-.25,.25); rr=r*q.uniform(.26,.42); d=r*q.uniform(.62,.82); h=sk.Path(); h.addCircle(math.cos(a)*d,math.sin(a)*d,rr); g=sk.Op(g,h,sk.PathOp.kUnion_PathOp)
    h=sk.Path(); w=r*.17; h.addRoundRect(sk.Rect.MakeLTRB(-w+r*.15,0,w+r*.15,r*1.45),w,w); return sk.Op(g,h,sk.PathOp.kUnion_PathOp)
# ================================================================ ONE DOLLAR A BLINK
def txt(c,s_,x,y,size,col='ffffff',al=.5,bold=1,a=1.):
    """numbers on a phone screen"""
    f=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold() if bold else sk.FontStyle.Normal()),size); f.setSubpixel(True); c.drawString(s_,x-f.measureText(s_)*al,y,f,fill(col,a))
def coinic(c,x,y,r):
    c.drawCircle(x,y,r,fill('2f9f5f')); c.drawCircle(x,y,r*.80,stroke('bff0cf',r*.10)); txt(c,'$',x,y+r*.46,r*1.25)
def wallp(c,v=1.,t=0):
    """lock screen: dusk hills (380 x 744 around 0,0)"""
    c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc(x).toColor() for x in('3a3f9a','8a6fd0','ff9fae')])))
    c.drawCircle(112,-118,44,fill('ffe2a8',.9)); 
    for y0,col,ph in((110,'7a5ac0',0.),(190,'5b46a4',1.4),(280,'3b3080',2.6)): c.drawPath(spline([(-240,400),(-240,y0),(-120,y0-60+20*math.sin(ph)),(0,y0+10),(120,y0-50-20*math.sin(ph)),(240,y0),(240,400)],True,.16),fill(col))
def scr_off(c,t): 
    c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('191634')); c.drawPath(poly([(-200,-150),(40,-380),(150,-380),(-200,0)]),fill('ffffff',.07)); c.drawPath(poly([(-200,40),(200,-300),(200,-250),(-200,90)]),fill('ffffff',.05))
def notif(c,y,k,n=1,a=1.):
    """bank card that drops in: +$1"""
    u=back(clamp(k),1.5); c.save(); c.translate(0,y-120*(1-u)); c.scale(.75+.25*u,.75+.25*u); c.drawRoundRect(sk.Rect.MakeXYWH(-172,-52,344,112),30,30,fill('1a1140',.28,blur=8)); c.drawRoundRect(sk.Rect.MakeXYWH(-172,-58,344,112),30,30,fill('ffffff',.97)); coinic(c,-116,-2,36); txt(c,f'+${n}',-58,22,66,'2f9f5f',0.); 
    c.drawRoundRect(sk.Rect.MakeXYWH(82,-30,62,11),5,5,fill('c9cde4')); c.drawRoundRect(sk.Rect.MakeXYWH(82,-8,46,11),5,5,fill('dfe2f0')); c.restore()
def scr_bal(n,t0=0.,old=None,card=True,inc=1):
    """lock screen; at t0 a card drops in and the balance goes old -> n"""
    def f(c,t):
        on=t>=t0; wallp(c,1,t); o=n-inc if old is None else old; v=n if t>t0+.18 else o
        if on and t<t0+.35: c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('ffffff',.5*(1-(t-t0)/.35)))
        k=pop(t,t0+.16,.34,2.6) if on else 1.; s_=f'${v}'; sz=190 if len(s_)<3 else 158 if len(s_)<4 else 120
        if on or o: c.save(); c.translate(0,48); q=.72+.28*k if on and t>t0+.16 else 1.; c.scale(q,q); txt(c,s_,4,sz*.36+6,sz,'2a1f6a',.5,1,.5); txt(c,s_,0,sz*.36,sz); c.restore()
        if card and on: notif(c,-235,(t-t0)/.30,inc)
    return f
def scr_count(fn,hot=True,yo=0):
    """balance that runs: fn(t) -> number"""
    def f(c,t):
        v=int(fn(t)); wallp(c,1,t); fr=fn(t)%1; c.save(); c.translate(0,40+yo); k=1+.10*(1-fr); c.scale(k,k); s_=f'${v}'; sz=190 if len(s_)<3 else 165 if len(s_)<4 else 118; txt(c,s_,4,sz*.36+6,sz,'2a1f6a',.5,1,.5); txt(c,s_,0,sz*.36,sz); c.restore()
        for i in range(3 if yo==0 else 1):
            u=(fn(t)+i)%3/3. if yo==0 else .55*clamp(3*(fn(t)%1)); y=-340+(190 if yo==0 else 80)*u; c.save(); c.translate(0,y); c.scale(.86+.10*u,.86+.10*u); c.drawRoundRect(sk.Rect.MakeXYWH(-172,-42,344,84),26,26,fill('ffffff',.95*(1-u**3))); coinic(c,-120,0,28); txt(c,'+$1',-66,20,54,'2f9f5f',0.,1,1-u**3); c.restore()
    return f
def headph(c,s=1.,col='ff6f61',t=0):
    """the wireless headphones everybody wants"""
    c.save(); c.scale(s,s); b=spline([(-78,26),(-82,-40),(-48,-92),(0,-106),(48,-92),(82,-40),(78,26)],False); c.drawPath(b,stroke(INK,29)); c.drawPath(b,stroke(col,19)); c.drawPath(spline([(-50,-84),(0,-101),(50,-84)],False),stroke('ffffff',5,.6))
    b2=spline([(-66,0),(-66,-40),(-38,-78),(0,-88),(38,-78),(66,-40),(66,0)],False); c.drawPath(b2,stroke('2b2f63',6))
    for g in(-1,1):
        R(c,g*64-(0 if g>0 else 24),-8,24,88,11,'2b2f63',4); e=sk.Rect.MakeXYWH(g*86-25,-16,50,104); c.drawRoundRect(e,24,24,stroke(INK,9)); c.drawRoundRect(e,24,24,fill(col)); c.drawRoundRect(sk.Rect.MakeXYWH(g*86-12,2,24,66),12,12,fill(mix(col,INK,.20))); c.drawPath(poly([(g*86-15,0),(g*86-15,26)],False),stroke('ffffff',5,.65))
    c.restore()
def scr_shop(t_press=None,price=85,bal=lambda t:84,ok=None,pulse=None):
    """shop page: headphones, price, balance chip, buy button"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('fff6ea')); c.drawRoundRect(sk.Rect.MakeXYWH(-168,-286,336,330),34,34,fill('ffd9c4')); c.drawCircle(0,-122,128,fill('ffeadb'))
        c.save(); c.translate(0,-118+5*math.sin(t*2.4)); c.rotate(4*math.sin(t*1.7)); headph(c,1.12); c.restore()
        b=bal(t); hot=b>=price or (ok is not None and t>ok); c.drawRoundRect(sk.Rect.MakeXYWH(34,-352,140,50),25,25,fill('2f9f5f' if hot else '5b4fa0')); txt(c,f'${b}',104,-315,34); [c.drawRoundRect(sk.Rect.MakeXYWH(-166,-340+i*18,w,10),5,5,fill('d8cfe0')) for i,w in enumerate((92,62))]
        k=1+.16*math.exp(-3*(t-pulse))*abs(math.sin((t-pulse)*9)) if pulse is not None and t>pulse else 1.; c.save(); c.translate(-84,112); c.scale(k,k); txt(c,f'${price}',0,24,78,'2a1f6a'); c.restore()
        for i in range(5): PR.sparkle(c,38+i*30,100,15,1,'ffb52e')
        [c.drawRoundRect(sk.Rect.MakeXYWH(-166,166+i*20,w,10),5,5,fill('e6dcea')) for i,w in enumerate((322,250))]
        p=smooth((t-t_press)/.07)*(1-smooth((t-t_press-.16)/.12)) if t_press is not None and t>t_press else 0.; done=ok is not None and t>ok; c.save(); c.translate(0,284+6*p); c.scale(1-.05*p,1-.07*p); c.drawRoundRect(sk.Rect.MakeXYWH(-160,-46,320,98),44,44,fill('1a5a38' if hot else '9a93b8')); c.drawRoundRect(sk.Rect.MakeXYWH(-160,-52+6*p,320,96),44,44,fill('35b56c' if hot else 'b9b3d0')); R_=(-42,-4)
        if done: u=back(clamp((t-ok)/.25),2.2); c.save(); c.translate(0,-4); c.scale(u,u); c.drawPath(poly([(-26,2),(-8,20),(30,-20)],False),stroke('ffffff',15)); c.restore()
        else:  # a little cart instead of words
            c.drawPath(poly([(-46,-26),(-30,-26),(-18,10),(26,10),(36,-16),(-24,-16)],False),stroke('ffffff',9)); c.drawCircle(-12,25,7,fill('ffffff')); c.drawCircle(20,25,7,fill('ffffff'))
        c.restore()
    return f
def phoneface(c,scrfn,t,back_=False):
    """430 x 800 phone around (0,0)"""
    R(c,-215,-400,430,800,58,'2b2f63',9); r=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-190,-372,190,372),38,38); c.save(); c.clipRRect(r,True); scrfn(c,t); c.restore(); c.drawRRect(r,stroke(INK,5)); c.drawCircle(0,-386,6,fill('8fd0ff'))
def phoneh(s,scrfn,x=1020,y=560,sc=23,ang=-6,k=1.,rise=None,thumb=None,grip=True,layer='screen',amp=1.,grip_y=0,follow=None,zoom=((0,0,1.0,0,0),(0,0,1.12,0,-20))):
    """her phone in her hand, close. k = size. thumb(t)->0..1 presses the button"""
    from stage import Track as Tk
    zk=Tk((math.log(zoom[0][2]),zoom[0][3],zoom[0][4])); [zk.key(s.T(q[0]),(math.log(q[2]),q[3],q[4]),q[1] or s.dur,q[5] if len(q)>5 else 'smooth') for q in zoom[1:]]
    def f(c,t):
        u=back(clamp((t-rise)/.30),1.2) if rise is not None else 1; c.save(); zz,zx,zy=zk.at(t); zz=math.exp(zz); w_=1 if zz<=1.02 else 1-1/zz; w_=min(1,w_*1.9); c.translate(960,540); c.scale(zz,zz); ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang)); gx,gy=x+(zx*ca-zy*sa)*k,y+(zx*sa+zy*ca)*k; c.translate(-lerp(960,gx,w_),-lerp(540,gy,w_)); dx,dy,dr=follow(t) if follow else (0,0,0); c.translate(x+dx+5*amp*math.sin(t*1.1),y+dy+(1-u)*950+6*amp*math.sin(t*1.7)); c.rotate(ang+dr+1.1*amp*math.sin(t*1.3)); c.scale(k,k); bighand(c,CL,60,430+grip_y*.8,sc,-88,'open',side='R',sleeve='a9b0c4',cuff='ffffff',who='tum'); phoneface(c,scrfn,t)
        for j,yj in enumerate((112+grip_y,200+grip_y,284+grip_y)): g_=limb([(236,yj+16),(190,yj),(126,yj+4)],[33,33,29]); c.drawPath(g_,stroke(INK,15)); c.drawPath(g_,fill('ffffff')); c.drawPath(poly([(140,yj+20),(196,yj+24)],False),stroke('c9c2ee',7,.9))
        if thumb:
            q=thumb(t); tx,ty=lerp(-120,-20,q),lerp(330,292,q); g_=limb([(-250,470),(-196,392),(tx,ty)],[46,42,37]); c.drawPath(g_,stroke(INK,15)); c.drawPath(g_,fill('ffffff')); c.drawPath(spline([(tx-10,ty-20),(tx+14,ty-12),(tx+18,ty+8)],False),stroke('e6c9dc',7))
        c.restore()
    s.prop(f,layer)
def flat(s,pos,scrfn,L=.20,W_=.105,th=.012,layer='mid',t0=None,t1=None,glow=None,order=0):
    """the phone lying on a real surface. pos(t) -> (X,Y,Z,rot deg, tilt deg about its short axis, roll deg)"""
    def f(c,t):
        X,Y,Z,r,ti,ro=(tuple(pos(t))+(0,0,0))[:6]; a=math.radians(r); b=math.radians(ti); g=math.radians(ro)
        u=np.array([math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)]); v0=np.array([-math.sin(a),math.cos(a),0.]); n0=np.cross(u,v0); v=v0*math.cos(g)+n0*math.sin(g); n=np.cross(u,v); C=np.array([X,Y,Z])
        # u = towards the top of the phone, v = to its left
        P=lambda p,q_,h:s.project(*(C+u*p*L/2-v*q_*W_/2+n*h)); top=[P(1,-1,th),P(1,1,th),P(-1,1,th),P(-1,-1,th)]; bot=[P(1,-1,0),P(1,1,0),P(-1,1,0),P(-1,-1,0)]
        if glow and glow(t)>.01: x,y=s.project(*C); c.drawCircle(x,y,s.ppm(*C)*.24,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((x,y),s.ppm(*C)*.24,[sk.Color(190,170,255,int(190*glow(t))),sk.Color(190,170,255,0)],[0,1])))
        sh=[s.project(*(C+u*p*L/2*1.03-v*q_*W_/2*1.05+np.array([.004,-.006,0]))) for p,q_ in((1,-1),(1,1),(-1,1),(-1,-1))]
        if abs(ti)<12: c.drawPath(poly(sh),fill('1a1030',.42,blur=max(2,s.ppm(*C)*.006)))
        for i in range(4): j=(i+1)%4; q=poly([bot[i],bot[j],top[j],top[i]]); c.drawPath(q,stroke(INK,s.ppm(*C)*.006)); c.drawPath(q,fill('3c4184'))
        m=sk.Matrix(); ok=m.setPolyToPoly([sk.Point(-215,-400),sk.Point(215,-400),sk.Point(215,400),sk.Point(-215,400)],[sk.Point(*p) for p in top]); 
        if ok: c.save(); c.concat(m); phoneface(c,scrfn,t); c.restore()
    s.prop(f,layer,t0,t1)
def buzzl(s,src,t0,t1,r=90,layer='mid',col='ffffff'):
    """little buzz arcs left and right of the phone. src(t) -> x,y"""
    def f(c,t):
        if not t0<t<t1: return
        x,y=src(t)[:2]
        for g in(-1,1):
            for i in range(2): k=(t*7+i*.5)%1; rr_=r*(1+.30*i+.18*k); q=sk.Path(); q.addArc(sk.Rect.MakeLTRB(x-rr_,y-rr_*.8,x+rr_,y+rr_*.8),-26 if g>0 else 154,52); c.drawPath(q,stroke(INK,r*.10,.75*(1-k))); c.drawPath(q,stroke(col,r*.055,(1-k)))
    s.prop(f,layer)
def ding(s,t,g=0): s.sfx(t,'coin_ding',g); s.sfx(t,'phone_buzz',g-7)
HIPZ=.56
def abed(s,C=(-1.16,2.62,.70),rot=-77,yaw=52,cut=-43,**k):
    """her torso in bed turned about the hip; the legs are under the blanket"""
    d=dict(emo='neutral',shadow=0,legs=0); d.update(k); a=s.actor('tum',(0,0,0),yaw=yaw,**d); a.clipdn=cut; a.hip=C; turn(a,-9,rot,.01); return a
def turn(a,t,rot,dur=.5,C=None,e=smooth,n=10):
    """torso swings to angle rot about the hip"""
    t=a.sh.T(t); r0=a.tr['rot'].at(t); c0=a.hip; C=C or c0
    for i in range(1,n+1):
        k=e(i/n); r=lerp(r0,rot,k); P=tuple(lerp(x,y,k) for x,y in zip(c0,C)); q=math.radians(r); a.do(t+dur*(i-1)/n,dur=dur/n,ease='lin',rot=r,at=(P[0]-HIPZ*math.sin(q),P[1],P[2]-HIPZ*math.cos(q)))
    a.hip=C; return a
def phb(s=1.5):
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); R(c,-5,-15,10,19,2,'3c4184',1.6); R(c,-4,-14,4.6,6.6,1.4,'2b2f63',.5)
        for y in(-12.3,-9.3): c.drawCircle(-1.7,y,1.25,fill('15142e')); c.drawCircle(-1.7,y,.7,fill('5a78c8')); c.drawCircle(-2.0,y-.3,.3,fill('ffffff'))
        c.drawCircle(1.9,-12.6,.5,fill('fff3c8')); c.drawPath(poly([(3.3,-11),(3.3,0)],False),stroke('ffffff',.5,.25))
    return f
def eyelids(s,fn,blur=26):
    """we look through her eyes: fn(t) = 0 closed .. 1 open"""
    def f(c,t):
        o=fn(t); 
        if o>=.995: return
        h=560*o+6; b=blur*(1.1-o)+4
        for g in(-1,1):
            e=-90*(1-o*.3); pts=[(-60,540+g*1200),(-60,540+g*(h*.42+e*0)),(480,540+g*(h*.86)),(960,540+g*h),(1440,540+g*(h*.86)),(1980,540+g*(h*.42)),(1980,540+g*1200)]; p=sk.Path(); p.moveTo(*pts[0]); p.lineTo(*pts[1]); p.cubicTo(480,540+g*h*1.05,1440,540+g*h*1.05,*pts[5]); p.lineTo(*pts[6]); p.close(); c.drawPath(p,fill('2a1238',1,blur=b)); c.drawPath(p,fill('5a2a48',.55,blur=b*2.2))
    s.prop(f,'screen')
def sun(s,pts,a=.22,layer='mid'):
    """soft beam of morning light with dust, plate pixels"""
    q=random.Random(2); D=[(q.uniform(0,1),q.uniform(0,1),q.uniform(1.5,4),q.uniform(0,6)) for _ in range(26)]
    def f(c,t):
        p=poly(pts); c.drawPath(p,sk.Paint(BlendMode=sk.BlendMode.kScreen,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,26),Color4f=sk.Color4f(1,.86,.56,a*(.92+.08*math.sin(t*1.3)))))
        for u,v,r,ph in D:
            x=lerp(lerp(pts[0][0],pts[1][0],u),lerp(pts[3][0],pts[2][0],u),(v+t*.03)%1)+14*math.sin(t*.7+ph); y=lerp(lerp(pts[0][1],pts[1][1],u),lerp(pts[3][1],pts[2][1],u),(v+t*.03)%1)+10*math.sin(t*.5+ph*2); c.drawCircle(x,y,r,fill('fff4cf',.55+.35*math.sin(t*1.5+ph)))
    s.prop(f,layer)
def stare(s,emo='blank',dx=0,**k):
    """sitting up in bed, seen from the foot of the bed"""
    y=s.actor('tum',(-1.5+dx,2.62,.06),yaw=0,emo=emo,look=(0,0),shadow=0,legs=0); y.clipdn=-43; d=dict(eye=1.16,lid=0,browh=7,smile=-.05); d.update(k); y.do(-1,dur=.01,pose='lap',**d); return y
LP=(-.86,2.45,.735,100)
def lapph(s,n,k,old=None,card=True,jump=1.,inc=1,off=None):
    """phone on the blanket; lights up at k"""
    f=scr_bal(n,k,old,card,inc); P=lambda t:(LP[0],LP[1],LP[2]+jump*.05*max(0,math.sin(clamp((t-k)/.22)*math.pi)),LP[3]+(5*math.sin(t*64)*math.exp(-4*(t-k)) if t>k else 0),0,(4*math.sin(t*50)*math.exp(-4*(t-k)) if t>k else 0)); sc=lambda c,t:f(c,t) if t>k else scr_off(c,t); flat(s,P,sc,L=.25,W_=.132,th=.014,glow=lambda t:.8*smooth((t-k)/.1)); return P
def bathgirl(s,emo='blank',at=(-.14,1.06,0),**k):
    y=s.actor('tum',at,yaw=0,emo=emo,look=(0,0)); d=dict(R=(4,-40,26,'flat',0),L=(4,-40,26,'flat',0),lean=8); d.update(k); y.do(-1,dur=.01,**d); return y
def mirshot(s,plate='bathm_mirc',at=(-.14,1.20,.18),only=True,**k):
    """her face in the bathroom mirror. only = we do not see her back"""
    s.plate(plate); s.mir=True; y=s.actor('tum',at,emo='blank',shadow=0); y.face_=1; y.do(-1,dur=.01,yaw=s.dir_yaw((0,1)) ,R=(4,-40,26,'flat',0),L=(4,-40,26,'flat',0),lean=8,**k)
    if only: y.onlymir=True
    return y
def cz(s,w,x=980,y=575,**k):
    """phone close-up in the bathroom"""
    s.plate('bathm_front',blur=16); phoneh(s,w,x=x,y=y,**k)

def cloth(s,plate,bbox,fn,layer='front',t0=None,t1=None,nx=14,ny=8):
    """a rendered _fg layer as real moving cloth: fn(u,v,t,x,y) -> new plate pixel"""
    im=load_(f'{plate}_fg'); x0,y0,x1,y1=bbox; U=[(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)]; tex=[sk.Point(lerp(x0,x1,u)*im.width()/PW,lerp(y0,y1,v)*im.height()/PH) for u,v in U]; ix=[]
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; ix+=[a,a+1,a+nx+1,a+1,a+nx+2,a+nx+1]
    sh=im.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)) 
    def f(c,t):
        P=[fn(u,v,t,lerp(x0,x1,u),lerp(y0,y1,v)) for u,v in U]; ve=sk.Vertices(sk.Vertices.VertexMode.kTriangles_VertexMode,[sk.Point(*p[:2]) for p in P],tex,[sk.ColorSetARGB(255,*(3*(int(255*clamp(p[2] if len(p)>2 else 1,0,1)),))) for p in P],ix); c.drawVertices(ve,sk.Paint(Shader=sh,AntiAlias=True),sk.BlendMode.kModulate)
    s.prop(f,layer,t0,t1)
def load_(n):
    import stage as ST
    for d in('plates','build/b','build/la'):
        q=f'{ST.W}/{d}/{n}.png'
        if os.path.exists(q): return ST.load(q)

def cupclip(s,L=3000):
    """everything above the near rim of the toothbrush cup"""
    X,Y,Z=.565,1.73,.785; C=s.campos(); a0=math.atan2(C[1]-Y,C[0]-X); P=[s.project(X+.053*math.cos(a0+d),Y+.053*math.sin(a0+d),Z) for d in np.linspace(-1.75,1.75,23)]; P.sort(key=lambda p:p[0]); return poly([(-L,-900),(-L,P[0][1]),*P,(L+2304,P[-1][1]),(L+2304,-900)])
def clipin(s,fn_add,path):
    """fn_add() adds props; they are clipped to path(t) (None = free)"""
    n=len(s.props); fn_add(); new=s.props[n:]; del s.props[n:]
    def wrap(fn):
        def g(c,t):
            p=path(t); c.save(); (c.clipPath(p,sk.ClipOp.kIntersect,True) if p is not None else None); fn(c,t); c.restore()
        return g
    for l,fn,a,b in new: s.props.append((l,wrap(fn),a,b))
def water(s,t0,src,n=26,v=1.,layer='front',seed=3,r=9):
    """water drops thrown up; src() plate px; v plate px/s x 1000"""
    q=random.Random(seed); D=[(math.radians(q.uniform(-155,-25)),q.uniform(.35,1.)*1000*v,q.uniform(.4,1.2)*r,q.uniform(0,.06)) for _ in range(n)]
    def f(c,t):
        x,y=src()
        for a,sp,rr_,d in D:
            u=t-t0-d
            if not 0<u<.75: continue
            vx,vy=math.cos(a)*sp,math.sin(a)*sp+2600*v*u; px,py=x+math.cos(a)*sp*u,y+math.sin(a)*sp*u+1300*v*u*u; c.save(); c.translate(px,py); c.rotate(math.degrees(math.atan2(vy,vx))); al=1-smooth((u-.5)/.25); o=sk.Rect.MakeLTRB(-rr_*1.7,-rr_*.8,rr_,rr_*.8); c.drawOval(o,stroke(INK,rr_*.5,al)); c.drawOval(o,fill('a8e4ff',al)); c.drawCircle(-rr_*.2,-rr_*.25,rr_*.25,fill('ffffff',al)); c.restore()
    s.prop(f,layer)
def tbrush(c,a=None,h=None,ang=0):
    """toothbrush in the hand, head away from the thumb side"""
    c.save(); c.rotate(-62); l=poly([(-9,0),(20,0)],False); c.drawPath(l,stroke(INK,4.4)); c.drawPath(l,stroke('ff8a3c',2.6)); R(c,16,-4.6,8.5,4.8,1.2,'ffffff',1.1); R(c,15.5,-1.2,9.5,3.,1.3,'ff8a3c',1.1); c.restore()
def foamfly(s,t0,t1,src,v=1.,rate=16,layer='front',seed=5,r=10):
    """flecks of toothpaste foam"""
    q=random.Random(seed); D=[(t0+(t1-t0)*i/max(1,int((t1-t0)*rate)),math.radians(q.uniform(-170,-10)),q.uniform(.25,1)*700*v,q.uniform(.35,1.1)*r) for i in range(int((t1-t0)*rate))]
    def f(c,t):
        for tt,a,sp,rr_ in D:
            u=t-tt
            if not 0<u<.7: continue
            x,y=src(tt)[:2]; px,py=x+math.cos(a)*sp*u,y+math.sin(a)*sp*u+900*v*u*u; al=1-smooth((u-.45)/.25); c.drawCircle(px,py,rr_,stroke(INK,rr_*.35,al*.8)); c.drawCircle(px,py,rr_,fill('ffffff',al)); c.drawCircle(px+rr_*.2,py+rr_*.25,rr_*.55,fill('dfeaff',al))
    s.prop(f,layer)
def confetti(s,t0,x=960,y=560,n=70,seed=8,layer='screen'):
    q=random.Random(seed); D=[(math.radians(q.uniform(-165,-15)),q.uniform(.4,1)*1500,q.uniform(8,17),q.uniform(0,6.3),q.uniform(4,11),q.choice(('ffd23f','ff6f61','35b56c','5fb8ff','ffffff','b58cff'))) for _ in range(n)]
    def f(c,t):
        u=t-t0
        if not 0<u<2.4: return
        for a,sp,z,ph,w,col in D:
            k=(1-math.exp(-2.6*u))/2.6; px,py=x+math.cos(a)*sp*k,y+math.sin(a)*sp*k+330*u*u; c.save(); c.translate(px,py); c.rotate(math.degrees(ph+w*u*.6)); c.scale(1,abs(math.cos(ph+w*u))*.9+.1); c.drawRect(sk.Rect.MakeLTRB(-z,-z*.6,z,z*.6),fill(col)); c.restore()
    s.prop(f,layer)

def brushing(s,y,hz=5.2,t0=-1,side='R',foam=(.3,1.),amp=4.5,col='ff8a3c'):
    """scrubs her teeth: fist beside the cheek, brush from the fist into the mouth"""
    m=-1 if side=='R' else 1; of=lambda t:amp*math.sin(t*hz*6.283); y.touch(t0,side,lambda t:y.bone('head',t,(m*23+of(t),-14.5+1.2*math.cos(t*hz*6.283),24)),.01 if t0<0 else .25,'fist',0); y.do(-1,dur=.01,foam=foam[0]); y.do(0,dur=s.dur,ease='lin',foam=foam[1]); y.wob(max(t0,0),s.dur,'hroll',2.0,hz)
    def f(c,t):
        if t<t0+.15: return
        o=of(t); A=y.bone('head',t,(m*19+o,-13.,26))[1:3]; B=y.bone('head',t,(m*1+o,-8.5,26))[1:3]; k=math.hypot(A[0]-B[0],A[1]-B[1])/18
        c.drawPath(poly([A,B],False),stroke(INK,k*3.6)); c.drawPath(poly([A,B],False),stroke(col,k*2.2)); 
    s.prop(f,'front' if y.layer==1 else 'mid'); return y
def inmirror(s,x=-.14,yr=1.20,z=.18,yaw=0,**k):
    """her reflection as a plain actor behind the glass (for hands at the face)"""
    s.plate('bathm_mirc'); M=poly([s.project(*s.mark(n)) for n in('mTL','mTR','mBR','mBL')]); y=s.actor('tum',(x,2*1.955-yr,z),yaw=yaw,emo='neutral',shadow=0,look=(0,0)); y.clipp=lambda t:M; return y
# ================================================================ blink, part 2
LOOKS['nadia']=Look(h=1.05,hair='8f3f2c',hairhi='d9784e',style='afro',outfit='hoodie',top='ffc53a',inner='ffffff',pants='5b4a9e',shoe='ffffff',sw=21,ww=14,fem=1,lash=1,arm=24)
LOOKS['tumj']=Look(**{**LOOKS['tum'].__dict__,'outfit':'jacket','top':'2f2a45','sleeve':'2f2a45','inner':'ffffff'})
def nad(s,at,**k): d=dict(emo='curious',speaker='NADIA'); d.update(k); return s.actor('nadia',at,**d)
def eyei(c,x,y,r,op=1.,col='ffffff',iris='3a2f8a',o=.12,lash=1):
    """eye icon, width 2r; op = how open"""
    c.save(); c.translate(x,y); h=max(.03,op)*r*.62; p=sk.Path(); p.moveTo(-r,0); p.quadTo(0,-h*2,r,0); p.quadTo(0,h*2*(1 if op>.25 else .6),-r,0); p.close(); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,True)
    if op>.1: c.drawCircle(0,0,r*.44,fill(iris)); c.drawCircle(0,0,r*.22,fill('16123a')); c.drawCircle(-r*.14,-r*.15,r*.12,fill('ffffff'))
    c.restore(); c.drawPath(p,stroke(iris if o else col,r*o)) if o else None
    if lash:
        for a in(-52,-90,-128): q=math.radians(a); k=1 if op>.3 else -.9; x0,y0=math.cos(q)*r*.72,math.sin(q)*h*1.25*k; c.drawPath(poly([(x0,y0),(x0+math.cos(q)*r*.28,y0+math.sin(q)*r*.30*k)],False),stroke(iris,r*.11))
    c.restore()
def lockic(c,x,y,r,jolt=0.,open_=0.):
    """heavy golden padlock"""
    c.save(); c.translate(x,y); c.rotate(jolt); q=sk.Path(); q.moveTo(-r*.5,-r*.1); q.lineTo(-r*.5,-r*.55-open_*r*.3); q.arcTo(sk.Rect.MakeLTRB(-r*.5,-r*1.05-open_*r*.3,r*.5,-r*.05-open_*r*.3),180,180,False); q.lineTo(r*.5,-r*.1); c.drawPath(q,stroke(INK,r*.40)); c.drawPath(q,stroke('dfe5f2',r*.22)); R(c,-r*.82,-r*.22,r*1.64,r*1.25,r*.22,'f2b02e',r*.09); c.drawRoundRect(sk.Rect.MakeXYWH(-r*.66,-r*.10,r*.5,r*.18),r*.08,r*.08,fill('ffe9a8',.9)); c.drawRoundRect(sk.Rect.MakeXYWH(-r*.78,r*.74,r*1.56,r*.24),r*.1,r*.1,fill('c9821a',.7))
    c.drawCircle(0,r*.28,r*.19,fill(INK)); c.drawPath(poly([(-r*.09,r*.3),(r*.09,r*.3),(r*.14,r*.68),(-r*.14,r*.68)]),fill(INK)); c.restore()
def scr_bank(bal=lambda t:0,out=-9,eye=99,num=99,prog=None,tap=None,n3=3000000,flashhz=1.6):
    """banking app: balance card, last purchase, and under it the locked golden eye"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc('2a2166').toColor(),hexc('120d38').toColor()])))
        c.drawCircle(-146,-322,22,fill('ffc23d')); c.drawCircle(-146,-326,8,fill('2a2166')); [c.drawRoundRect(sk.Rect.MakeXYWH(-112,-334+i*18,w,10),5,5,fill('8f86d8',.8)) for i,w in enumerate((120,76))]
        c.drawRoundRect(sk.Rect.MakeXYWH(-170,-276,340,210),34,34,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-170,-276),(170,-66)],[hexc('7a5cf0').toColor(),hexc('e86fb0').toColor()]))); c.drawCircle(120,-250,90,fill('ffffff',.10)); c.drawCircle(150,-120,70,fill('ffffff',.08))
        v=int(bal(t)); s_=f'${v:,}'; sz=132 if len(s_)<4 else 108 if len(s_)<5 else 84 if len(s_)<7 else 72 if len(s_)<8 else 62; fr=bal(t)%1; txt(c,s_,4,-171+sz*.36+6,sz,'2a1f6a',.5,1,.45); txt(c,s_,0,-171+sz*.36,sz)
        u=smooth((t-out)/.3)
        if u>0: c.save(); c.translate(0,(1-u)*40); c.drawRoundRect(sk.Rect.MakeXYWH(-170,-48,340,76),24,24,fill('ffffff',.12*u)); c.save(); c.translate(-122,-4); headph(c,.24); c.restore(); c.drawRoundRect(sk.Rect.MakeXYWH(-80,-22,90,11),5,5,fill('ffffff',.7*u)); c.drawRoundRect(sk.Rect.MakeXYWH(-80,0,58,10),5,5,fill('ffffff',.35*u)); txt(c,'-$85',156,5,40,'ff9f9f',1.,1,u); c.restore()
        if t>eye:
            k=back(clamp((t-eye)/.35),2.); g=.5+.5*math.sin((t-eye)*flashhz*6.283-1.5); c.save(); c.translate(0,122); shine(c,0,0,200,.55*g*min(1,k),(255,205,90)); c.scale(k*.86,k*.86); tp=math.exp(-7*(t-tap))*math.sin((t-tap)*30)*7 if tap is not None and t>tap else 0
            c.drawCircle(0,0,98,fill('4a3a10',.8)); c.drawCircle(0,0,98,stroke('ffc93f',9)); eyei(c,0,-4,74,.55+.45*g,'ffe9a8','c98a1a',.12); lk=smooth((t-eye-.30)/.14); lockic(c,50,54,40*(1.9-.9*lk),tp+(1-lk)*-20) if lk>0 else None; c.restore()
        if t>num:
            k=smooth((t-num)/1.1); w=f'{int(n3*k):,}'; txt(c,w,-16,264,48,'ffd25a'); wd=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),48).measureText(w); eyei(c,-16+wd/2+36,248,24,abs(math.cos((t-num)*5)),'ffffff','ffc93f',.14)
        if prog is not None: R(c,-150,344,300,14,7,'4a3f8a',0.01); c.drawRoundRect(sk.Rect.MakeXYWH(-150,344,300*prog(t),14),7,7,fill('ffc93f'))
    return f
def cph(s,plate,w,x=985,y=575,blur=16,**k): k.setdefault('grip_y',190); s.plate(plate,blur=blur,fg=False); phoneh(s,w,x=x,y=y,**k)
def tagd(c,t,k,old,new,sz=1.,swing=1.,seed=0,string=46,grow=0.,bl=None):
    """price tag hanging from (0,0): the price flips over into blinks at time k"""
    if t<grow: return
    g=back(clamp((t-grow)/.28),1.9) if grow>0 else 1.; f=clamp((t-k)/.34); fx=math.cos(f*math.pi); a=(7*math.sin(t*2.6+seed)+22*math.exp(-3*max(0,t-k))*math.sin(max(0,t-k)*11)*(t>k))*swing; c.save(); c.rotate(a); c.scale(sz*g,sz*g); c.drawPath(poly([(0,0),(0,string)],False),stroke(INK,6)); c.drawPath(poly([(0,0),(0,string)],False),stroke('fff3df',2.6)); c.translate(0,string); c.scale(max(.04,abs(fx)),1)
    new_=fx<0; lab=new if new_ else old; n=len(lab); w=max(118,38*n+(92 if new_ else 30)); col='ffd23f' if new_ else 'fff6e6'; p=poly([(0,-16),(w/2-18,8),(w/2,26),(w/2,118),(-w/2,118),(-w/2,26),(-w/2+18,8)]); c.drawPath(p,sk.Paint(AntiAlias=True,Color4f=sk.Color4f(.1,.05,.2,.25),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,8))); c.drawPath(p,stroke(INK,11)); c.drawPath(p,fill(col)); c.drawPath(poly([(-w/2,104),(w/2,104),(w/2,118),(-w/2,118)]),fill(INK,.12)); c.drawCircle(0,12,8,fill(INK))
    if new_: o=1 if bl is None else bl(t); eyei(c,-w/2+50,70,34,o,'ffffff','2a1f6a',.13); txt(c,lab,-w/2+92,90,54,'2a1f6a',0.)
    else: txt(c,lab,0,90,54,'2a1f6a')
    c.restore()
def box3(s,pos,w=.52,d=.40,h=.40,layer='mid',flap=lambda t:0.,t0=None,t1=None,inside=None):
    """cardboard box in true perspective. pos(t)->(X,Y,Z bottom,rot deg); flap 0 closed .. 1 open"""
    def f(c,t):
        X,Y,Z,r=(tuple(pos(t))+(0,))[:4]; a=math.radians(r); u=np.array([math.cos(a),math.sin(a),0]); v=np.array([-math.sin(a),math.cos(a),0]); C=np.array([X,Y,Z]); up=np.array([0,0,1.]); P=lambda i,j,k:C+u*i*w/2+v*j*d/2+up*k*h; pj=lambda q:s.project(*q); cam=s.campos(); k_=s.ppm(X,Y,Z); ol=max(3,k_*.011); fl=flap(t)
        F=[((1,-1),(-1,-1),-v,'d9a566'),((1,1),(1,-1),u,'c48c4c'),((-1,1),(1,1),v,'d9a566'),((-1,-1),(-1,1),-u,'c48c4c')]
        vis=[q for q in F if np.dot(q[2],cam-(C+q[2]*.2))>0]; hid=[q for q in F if q not in vis]
        if fl>.02:
            for A,B,n,col in hid: p=poly([pj(P(*A,0)),pj(P(*B,0)),pj(P(*B,1)),pj(P(*A,1))]); c.drawPath(p,stroke(INK,ol)); c.drawPath(p,fill(mix(col,INK,.35)))
            if inside: inside(c,t,pj(P(0,0,1)),k_)
        for A,B,n,col in vis:
            p=poly([pj(P(*A,0)),pj(P(*B,0)),pj(P(*B,1)),pj(P(*A,1))]); c.drawPath(p,stroke(INK,ol*2)); c.drawPath(p,fill(col)); m0,m1=[(P(*A,z)+P(*B,z))/2 for z in(1,.62)]; e=(P(*B,0)-P(*A,0)); e=e/np.linalg.norm(e)*.035; c.drawPath(poly([pj(m0-e),pj(m0+e),pj(m1+e),pj(m1-e)]),fill('f4ddb0',.95)); g0,g1=P(*A,.10)+e*1.5,P(*A,.10)+e*5; [c.drawPath(poly([pj(g0+up*h*z),pj(g1+up*h*z)],False),stroke('a8743c',ol*.55,.8)) for z in(0,.07)]
        if fl<=.02: p=poly([pj(P(*q,1)) for q in((1,1),(1,-1),(-1,-1),(-1,1))]); c.drawPath(p,stroke(INK,ol*2)); c.drawPath(p,fill('ecc084')); c.drawPath(poly([pj(P(-1,-.14,1)),pj(P(1,-.14,1)),pj(P(1,.14,1)),pj(P(-1,.14,1))]),fill('f8e6c0'))
        else:
            for A,B,n,col in vis+hid: o=math.radians(200*fl-20 if fl<1 else 180+14*math.sin(t*2)*0); q=n*math.sin(o*.62)*d*.5+up*(-math.cos(o*.62))*d*-.35*(1 if fl<.6 else .4); p=poly([pj(P(*A,1)),pj(P(*B,1)),pj(P(*B,1)+q),pj(P(*A,1)+q)]); c.drawPath(p,stroke(INK,ol*1.6)); c.drawPath(p,fill('ecc084' if (A,B,n,col) in vis else 'c48c4c'))
    s.prop(f,layer,t0,t1)
def dfan(c,t,yaw=0.,s=1.,on=1.,col='5fd0c0',tilt=0.,base=1,rear=0,ang=None):
    """desk fan, ~230 px tall at s=1, origin = foot. yaw 0 faces us, +-90 profile, 180 from behind; on = spin speed (ang(t) overrides)"""
    c.save(); c.scale(s,s); a=math.radians(yaw); cs,sn=math.cos(a),math.sin(a); H=-176
    if base: e=sk.Rect.MakeLTRB(-58,-20,58,6); c.drawOval(e,stroke(INK,10)); c.drawOval(e,fill(mix(col,INK,.12))); e=sk.Rect.MakeLTRB(-50,-24,50,-4); c.drawOval(e,fill(col)); [c.drawCircle(-20+i*20,-12,5.5,fill(x)) for i,x in enumerate(('ff6f61','fff3df','fff3df'))]; R(c,-8,-96,16,80,7,mix(col,'ffffff',.25),4)
    c.translate(0,H); c.rotate(tilt); rx=max(.16,abs(cs)); ang_=(ang(t) if ang else t*on*1500)%360
    def motor(): e=sk.Rect.MakeLTRB(-36*max(.55,abs(sn))-sn*40,-31,36*max(.55,abs(sn))-sn*40,31); c.drawRoundRect(e,26,26,stroke(INK,10)); c.drawRoundRect(e,26,26,fill(col)); c.drawRoundRect(sk.Rect.MakeLTRB(e.left()+10,-21,e.right()-14,-12),5,5,fill('ffffff',.5))
    if cs>=0: motor()
    c.save(); c.scale(rx,1); c.drawCircle(0,0,92,fill('dff4ff',.30)); 
    for i in range(4):
        c.save(); c.rotate(ang_+i*90); p=spline([(4,-6),(20,-58),(52,-72),(66,-44),(44,-14),(8,4)],True,.16); c.drawPath(p,stroke(INK,6,.8 if on<.5 else .35)); c.drawPath(p,fill('ff8a5c',.95 if on<.5 else .55)); c.restore()
    if on>.5: [c.drawArc(sk.Rect.MakeLTRB(-r,-r,r,r),(ang_*1.3+i*120)%360,62,False,stroke('ffffff',7,.55)) for i,r in enumerate((34,54,72))]
    c.drawCircle(0,0,94,stroke(INK,15)); c.drawCircle(0,0,94,stroke('f4f7ff',8)); [c.drawCircle(0,0,r,stroke('f4f7ff',2.6,.95)) for r in(72,50)]; [c.drawPath(poly([(math.cos(i*.3927)*20,math.sin(i*.3927)*20),(math.cos(i*.3927+.18)*92,math.sin(i*.3927+.18)*92)],False),stroke('f4f7ff',2.8,.95)) for i in range(16)]; c.drawCircle(0,0,22,stroke(INK,7)); c.drawCircle(0,0,22,fill('ffc93f')); c.drawCircle(-6,-7,6,fill('ffffff',.8)); c.restore()
    if cs<0: motor()
    c.restore()
def gust(s,p0,p1,t0,t1,n=16,w=120,layer='front',seed=4,ice=1,sp=1.):
    """cold wind from p0 to p1 (plate px): curling streaks and ice crystals"""
    q=random.Random(seed); D=[(q.uniform(0,1),q.uniform(-1,1),q.uniform(.8,1.5),q.uniform(.15,.34)) for _ in range(n)]; I=[(q.uniform(0,1),q.uniform(-1,1),q.uniform(.9,1.6),q.uniform(4,10),q.uniform(0,6)) for _ in range(n)]; dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    def f(c,t):
        if not t0<t<t1: return
        al=min(1,(t-t0)/.15,(t1-t)/.15)
        for ph,o,v,ln in D:
            u=((t-t0)*v*1.7*sp+ph)%1.25-.12; P=[]
            for i in range(9): k=clamp(u-ln*(1-i/8),0,1.05); sp_=w*o*(.45+.75*k)+14*math.sin(k*9+ph*6+t*4); P.append((p0[0]+dx*k-uy*sp_,p0[1]+dy*k+ux*sp_))
            if u>0: c.drawPath(spline(P,False),stroke('ffffff',7,.60*al*math.sin(min(1,u)*math.pi)**.5)); c.drawPath(spline(P,False),stroke('bfeaff',2.6,.9*al))
        if ice:
            for ph,o,v,r,a in I:
                k=((t-t0)*v*1.3*sp+ph)%1.; sp_=w*o*(.4+.9*k); x,y=p0[0]+dx*k-uy*sp_,p0[1]+dy*k+ux*sp_+10*math.sin(t*9+a); c.save(); c.translate(x,y); c.rotate(math.degrees(a+t*6)); [(c.rotate(60),c.drawPath(poly([(-r,0),(r,0)],False),stroke('ffffff',2.6,al))) for _ in range(3)]; c.restore()
    s.prop(f,layer)
def fallleaves(s,n=14,seed=3,freeze=None,layer='front',big=1.):
    q=random.Random(seed); D=[(q.uniform(0,1),q.uniform(0,1),q.uniform(.06,.13),q.uniform(0,6),q.uniform(.6,1.3),q.choice(('f0952c','e2573a','f4bd3a'))) for _ in range(n)]
    def f(c,t):
        t=min(t,freeze) if freeze is not None else t
        for x,y,v,ph,z,col in D: u=(y+(t+s.t0)*v)%1.1-.05; X=PW*((x-.10*u+.03*math.sin(t*1.7+ph))%1.); c.save(); c.translate(X,PH*u); c.rotate(60*math.sin(t*1.6+ph)+ph*50); c.scale(1,.35+.6*abs(math.cos(t*2+ph))); leafp(c,1.5*z*big,col); c.restore()
    s.prop(f,layer)
def walkcu(s,y,k=1.,hz=1.9,t1=None): t1=t1 or s.dur+1; y.wob(-1,t1,'bob',1.3*k,hz); y.wob(-1,t1,'sway',1.5*k,hz/2); y.wob(-1,t1,'twist',4*k,hz/2,.6); return y
def flutter(s,y,t0,n,per=.15,snd=True,g=-6):
    for i in range(n): y.blink(t0+i*per,'RL',per*.34,per*.14,per*.36); s.sfx(t0+i*per+.05,'coin_ding',g+.4*i) if snd else None
def coinpop(s,src,ts,layer='front',r=26,up=150):
    """a +$1 coin hops out at each time; src(t)->x,y"""
    def f(c,t):
        for i,k in enumerate(ts):
            u=(t-k)/.6
            if 0<u<1: x,y=src(k)[:2]; c.save(); c.translate(x+(i%3-1)*40*u,y-up*(1-(1-u)**2)); c.scale(max(.15,abs(math.cos(u*9))),1); c.drawCircle(0,0,r,stroke(INK,r*.3,1-smooth((u-.7)/.3))); c.drawCircle(0,0,r,fill('ffc93f',1-smooth((u-.7)/.3))); txt(c,'$',0,r*.42,r*1.2,'8a5a10',.5,1,1-smooth((u-.7)/.3)); c.restore()
    s.prop(f,layer)
def matcha(s=1.,lv=lambda t:1.):
    """iced matcha in the hand"""
    def f(c,a=None,h=None,ang=0):
        t=a.q['t'] if a is not None and hasattr(a,'q') else 0; k=lv(t); c.save(); c.scale(s,s); c.translate(0,2); p=poly([(-5.4,-15),(5.4,-15),(4.2,3),(-4.2,3)]); c.drawPath(poly([(1.5,-15),(3.5,-25)],False),stroke(INK,2.6)); c.drawPath(poly([(1.5,-15),(3.5,-25)],False),stroke('ff8fa8',1.5)); c.drawPath(p,stroke(INK,2.2)); c.drawPath(p,fill('eef8ff')); y=3-17*k; c.save(); c.clipPath(p,True); c.drawRect(sk.Rect.MakeLTRB(-7,y,7,4),fill('8fc95a')); c.drawRect(sk.Rect.MakeLTRB(-7,y+9*k,7,4),fill('f3f7e6')); c.drawRect(sk.Rect.MakeLTRB(-7,y+7*k,7,y+10*k),fill('c3e09a')); [c.drawRoundRect(sk.Rect.MakeXYWH(x,y+dy,3.2,3.2),.7,.7,fill('ffffff',.55)) for x,dy in((-4,1),(.4,2.4),(-2.2,4.6))] if k>.3 else None; c.restore(); R(c,-6.2,-16.6,12.4,2.6,1.,'ffffff',1.2); c.drawPath(poly([(-3.4,-12),(-2.9,-1)],False),stroke('ffffff',.9,.8)); c.restore()
    return f
def pockp(y): return lambda t:y.bone('pel',t,(-8.5,7,13))[1:3]
def fan3(s,pos,yaw,on=lambda t:1.,layer='mid',H=.62,tilt=0.,ang=None):
    """the desk fan standing at pos(t)->(X,Y,Z[,tilt]) in the room"""
    def f(c,t): P=pos(t); x,y=s.project(*P[:3]); c.save(); c.translate(x,y); c.rotate(P[3] if len(P)>3 else 0); dfan(c,t,yaw(t) if callable(yaw) else yaw,s.ppm(*P[:3])*H/270,on(t),tilt=tilt,ang=ang); c.restore()
    s.prop(f,layer)
def spinup(t0,v=1500.,d=.7):
    def a(t): u=max(0,t-t0); return v*(u*u/(2*d) if u<d else u-d/2)
    return a
def scr_loss(K,V):
    """balance falling: at K[i] the amount V[i] is gone"""
    tot=sum(V)
    def f(c,t):
        wallp(c,1,t); v=tot
        for k,x in zip(K,V): v-=x*smooth((t-k)/.16)
        hit=max([0]+[math.exp(-6*(t-k)) for k in K if t>k]); c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('ff3b4f',.55*hit)); c.save(); c.translate(0,60+14*hit); q=1-.10*hit; c.scale(q,q); s_=f'${int(round(v))}'; sz=118 if len(s_)>3 else 150; txt(c,s_,4,sz*.36+6,sz,'2a1f6a',.5,1,.5); txt(c,s_,0,sz*.36,sz,'ffd0d4' if v<1 else 'ffffff'); c.restore()
        for i,(k,x) in enumerate(zip(K,V)):
            u=t-k
            if 0<u<.9: e=back(clamp(u/.22),1.8); al=1-smooth((u-.6)/.3); c.save(); c.translate(0,-215+70*smooth((u-.25)/.6)); c.scale(.7+.3*e,.7+.3*e); c.drawRoundRect(sk.Rect.MakeXYWH(-150,-56,300,112),34,34,fill('ffffff',al)); txt(c,f'-${x}',0,30,84,'e0322f',.5,1,al); c.restore()
    return f
def bills(s,src,dst,t0,t1,rate=14,layer='front',seed=4,w0=40,w1=300,dur=.75,arc=180):
    """one-dollar bills pulled from src(t) to dst (plate px), growing towards us"""
    q=random.Random(seed); N=int((t1-t0)*rate); D=[(t0+(t1-t0)*i/max(1,N),q.uniform(-1,1),q.uniform(-1,1),q.uniform(-200,200),q.uniform(.8,1.25)) for i in range(N)]
    def f(c,t):
        for k,a,b,rt,v in D:
            u=(t-k)/dur*v
            if 0<u<1: x0,y0=src(k)[:2]; e=u*u*.6+u*.4; X=dst[0]+a*dst[2]; Y=dst[1]+b*dst[3]; c.save(); c.translate(lerp(x0,X,e),lerp(y0,Y,e)-arc*math.sin(u*math.pi)*(.6+.4*a)); c.rotate(rt*u+20*math.sin(t*9+a*5)); w=lerp(w0,w1,u**1.6)*(1-.35*smooth((u-.85)/.15)); k_=w/26; c.scale(k_,k_); PR.bill(c,1,26,bend=.25*math.sin(t*11+b*6)); c.restore()
    s.prop(f,layer)
def crowdback(s,n=9,y=1180,ppm=430,seed=1,t0=0.,phones=1,layer='screen',yaw=180,pose=None,hop=1.,x0=-40,x1=1960,emo='happy'):
    """a row of viewers close to the lens, seen from behind (or front with yaw 0)"""
    PHN=(0,2,5,7); q=random.Random(seed); D=[(lerp(x0,x1,(i+.5)/n)+q.uniform(-20,20),q.uniform(0,6),q.uniform(.92,1.08),('upR' if phones and i in PHN else q.choice(('cheer','up','rest')) if not phones else 'rest') if pose is None else pose) for i in range(n)]
    def f(c,t):
        for i,(x,ph,k,po) in enumerate(D):
            u=back(clamp((t-t0-.05*((i*5)%n))/.35),1.3); yy=y+(1-u)*600-hop*18*abs(math.sin(t*5+ph)); person(c,x,yy,ppm*k,seed*50+i,po,emo,yaw,0,0,0)
            if phones and i in PHN: c.save(); c.translate(x+(.36 if yaw else -.36)*ppm*k,yy-ppm*1.40*k); c.rotate(8*math.sin(t*2+ph)); R(c,-34,-60,68,120,12,'2b2f63',5); c.drawRoundRect(sk.Rect.MakeXYWH(-27,-51,54,100),7,7,fill('cfe6ff')); c.drawPath(poly([(-9,-14),(14,0),(-9,14)]),fill('ff5d73')); c.restore()
    s.prop(f,layer)
def bubble(c,x,y,r,k,col='ffffff',tail=None):
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); P=[(math.cos(i*.785)*r*.62,math.sin(i*.785)*r*.5) for i in range(8)]; [c.drawCircle(a,b,r*.50,stroke(INK,r*.09)) for a,b in P]; [c.drawCircle(a,b,r*.50,fill(col)) for a,b in P]; c.drawOval(sk.Rect.MakeLTRB(-r*.8,-r*.6,r*.8,r*.6),fill(col))
    if tail: [(c.drawCircle(tail[0]*u,tail[1]*u,r*(.20-.07*i),stroke(INK,r*.08)),c.drawCircle(tail[0]*u,tail[1]*u,r*(.20-.07*i),fill(col))) for i,u in enumerate((1.,1.22))]
    c.restore()
def cherryeye(c,x,y,r,k,side=1,t=0):
    """an eye that turned into a cherry"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); q=spline([(0,-r*.8),(-side*r*.15,-r*1.7),(-side*r*.9,-r*2.5)],False); c.drawPath(q,stroke(INK,r*.34)); c.drawPath(q,stroke('5a9a3a',r*.17)); p=spline([(0,-r*.82),(r*.55,-r*1.0),(r*1.02,-r*.35),(r*.85,r*.55),(0,r*1.0),(-r*.85,r*.55),(-r*1.02,-r*.35),(-r*.55,-r*1.0)],True,.16); c.drawPath(p,stroke(INK,r*.24)); c.drawPath(p,fill('e01f34')); c.save(); c.clipPath(p,True); c.drawCircle(-r*.35,-r*.30,r*1.25,stroke('a80f2c',r*.5,.0)); c.drawOval(sk.Rect.MakeLTRB(-r*.9,r*.25,r*1.1,r*1.2),fill('a30f2b',.75)); c.restore(); c.drawOval(sk.Rect.MakeLTRB(-r*.62,-r*.62,-r*.12,-r*.08),fill('ffffff',.95)); c.drawCircle(r*.38,r*.25,r*.11,fill('ffffff',.7)); c.restore()
def boxgrip(s,a,pos,w=.52,d=.40,h=.40,layer='front',flap=lambda t:0.,t0=None,t1=None):
    """a box carried in both arms: box in front of the body, fingers over its edges"""
    box3(s,pos,w,d,h,layer,flap,t0,t1)
    def f(c,t):
        if (t0 is not None and t<t0) or (t1 is not None and t>=t1): return
        X,Y,Z,r=(tuple(pos(t))+(0,))[:4]; an=math.radians(r); k=s.ppm(X,Y,Z); cam=np.array(s.campos()); C=np.array([X,Y,Z+h*.45]); u=np.array([math.cos(an),math.sin(an),0]); v=np.array([-math.sin(an),math.cos(an),0]); P=[C+u*i*w/2+v*j*d/2 for i in(-1,1) for j in(-1,1)]; S=sorted([s.project(*p)[:2] for p in P])
        for (x,y),g in((S[0],1),(S[-1],-1)): [(c.drawPath(poly([(x-g*k*.02,y+(i-1.5)*k*.055),(x+g*k*.075,y+(i-1.5)*k*.055+k*.01)],False),stroke(INK,k*.075)),c.drawPath(poly([(x-g*k*.02,y+(i-1.5)*k*.055),(x+g*k*.075,y+(i-1.5)*k*.055+k*.01)],False),stroke('ffffff',k*.048))) for i in range(4)]
    s.prop(f,layer)
def socketd(c,x,y,k=1.,col='fff6e6'):
    R(c,x-120*k,y-150*k,240*k,300*k,34*k,col,9); R(c,x-88*k,y-118*k,176*k,236*k,26*k,mix(col,INK,.08),4); [c.drawRoundRect(sk.Rect.MakeXYWH(x+g*36*k-9*k,y-44*k,18*k,62*k),8*k,8*k,fill(INK)) for g in(-1,1)]; c.drawCircle(x,y+62*k,13*k,fill(INK))
def plugd(c,x,y,k=1.,top=-9999):
    c.save(); c.clipRect(sk.Rect.MakeLTRB(x-400,top,x+400,y),True)
    [(c.drawRoundRect(sk.Rect.MakeXYWH(x+g*36*k-8*k,y-118*k,16*k,80*k),5*k,5*k,stroke(INK,7)),c.drawRoundRect(sk.Rect.MakeXYWH(x+g*36*k-8*k,y-118*k,16*k,80*k),5*k,5*k,fill('e6c25a'))) for g in(-1,1)]; c.restore(); R(c,x-76*k,y-48*k,152*k,118*k,34*k,'5fd0c0',9); c.drawRoundRect(sk.Rect.MakeXYWH(x-54*k,y-34*k,80*k,16*k),8*k,8*k,fill('ffffff',.5))
# ================================================================ blink, part 3
LOOKS['tumz']=Look(**{**LOOKS['tum'].__dict__,'outfit':'varsity','top':'ff4f3d','inner':'ffffff','sleeve':'fff0dc','cuff':'2a2740'})
LOOKS['cash']=Look(h=1.08,hair='3f9fa8',hairhi='8fe0e0',style='bun',outfit='vest',top='2f2a5f',inner='ffffff',sleeve='ffffff',pants='2b2f63',shoe='ffffff',sw=20.5,ww=13.6,fem=1,lash=1,arm=24)
LOOKS['wom']=Look(h=1.09,hair='e9a93a',hairhi='ffe08a',style='long',outfit='sweater',top='7a5ab8',inner='ffffff',pants='3a3f78',shoe='ff6b8f',sw=20.5,ww=13.6,fem=1,lash=1,arm=24)
LOOKS['brooks']=Look(h=1.16,hair='8a7a72',hairhi='c4b4a8',style='flat',outfit='vest',top='6a8f4f',inner='fff3df',sleeve='fff3df',pants='5b4a55',shoe='5a3420',stache=1,sw=21.5,ww=16.5,belly=3,arm=25)
def you3(s,at,jk=0,**k): d=dict(emo='curious'); d.update(k); return s.actor('tum',at,cast='tumz' if jk else None,**d)
def pepper(c,s=1.,rot=0.,col='3fae4a'):
    """jalapeno, about 60 long, stem left"""
    c.save(); c.rotate(rot); c.scale(s,s); p=spline([(-26,-9),(-12,-12),(10,-10),(28,-2),(34,5),(24,6),(6,9),(-14,10),(-26,7)],True,.17); c.drawPath(p,stroke(INK,6)); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,True); c.drawPath(spline([(-28,8),(0,9),(36,7),(30,16),(-28,16)],True),fill('1f7a3c',.6)); c.restore(); c.drawPath(spline([(-16,-5),(0,-6),(16,-2)],False),stroke('d6ffc0',3.6,.85)); q=spline([(-26,-1),(-35,-3),(-42,-10)],False); c.drawPath(q,stroke(INK,10)); c.drawPath(q,stroke('7fbf4a',5)); e=sk.Rect.MakeLTRB(-31,-9,-21,8); c.drawOval(e,stroke(INK,4)); c.drawOval(e,fill('7fbf4a')); c.restore()
def ringj(c,r=14,rot=0.,sq=.7):
    """one slice of jalapeno"""
    c.save(); c.rotate(rot); c.scale(1,sq); c.drawCircle(0,2.5,r,fill('1f7a3c')); c.drawCircle(0,1,r,stroke(INK,r*.3)); c.drawCircle(0,0,r,fill('43b04e')); c.drawCircle(0,0,r*.74,fill('d9f0b0')); [c.drawCircle(math.cos(a)*r*.38,math.sin(a)*r*.38,r*.13,fill('fff8d8')) for a in(0,1.05,2.1,3.14,4.2,5.2)]; c.drawPath(poly([(-r*.62,0),(r*.62,0)],False),stroke('b9dd8a',r*.12)); c.restore()
def heap(c,w,h,n=170,seed=3,r=17,grow=1.):
    """mountain of chopped jalapenos, origin = bottom centre"""
    q=random.Random(seed); D=[]
    for i in range(n): v=q.random()**1.25; x=q.uniform(-1,1)*(1-v)**.8; D.append((v,x,q.uniform(0,360),q.random()))
    bg=spline([(-w*.44,-2),(-w*.30,-h*.40),(-w*.10,-h*.86),(w*.05,-h*.92),(w*.26,-h*.46),(w*.44,-2)],True,.12); c.save(); c.scale(grow,grow); c.drawPath(bg,stroke(INK,8)); c.drawPath(bg,fill('2f8f3f'))
    for v,x,a,k in sorted(D,key=lambda z:-z[0]):
        c.save(); c.translate(x*w*.5,-v*h*.93-4); pepper(c,r/26,a*.3-50,'3fae4a' if k<.07 else 'e2402f') if k<.12 else ringj(c,r*(.85+.3*k),a%50-25,.55+.4*k); c.restore()
    c.restore()
def kboard(c,w=230,peps=3,t=0,hop=0.):
    """cutting board from a 3/4 top view with whole peppers on it; origin = centre"""
    c.save(); p=sk.Rect.MakeXYWH(-w/2,-w*.20,w,w*.44); c.drawRoundRect(sk.Rect.MakeXYWH(-w/2,-w*.20+w*.05,w,w*.44),w*.06,w*.06,stroke(INK,w*.035)); c.drawRoundRect(sk.Rect.MakeXYWH(-w/2,-w*.20+w*.05,w,w*.44),w*.06,w*.06,fill('a8693a')); c.drawRoundRect(p,w*.06,w*.06,stroke(INK,w*.03)); c.drawRoundRect(p,w*.06,w*.06,fill('e2ab6a')); [c.drawPath(spline([(-w*.42,y),(-w*.1,y+w*.012),(w*.34,y-w*.008)],False),stroke('c98d4c',w*.012,.8)) for y in(-w*.12,-w*.02,w*.08,w*.16)]; c.drawCircle(w*.42,0,w*.035,fill(INK)); 
    for i in range(peps): c.save(); c.translate((-.20+.05*i)*w,(-.11+.115*i)*w-abs(math.sin(hop*3.14+i*.6))*w*.10*(hop>0)); pepper(c,w/170,-5+6*i); c.restore()
    c.restore()
def boardhold(s,a,w=.50,peps=3,layer='mid',dy=0,hop=lambda t:0.,hands='RL',on=lambda t:True):
    def f(c,t):
        if not on(t): return
        A=a.bone('wrR',t,(0,2,7)); B=a.bone('wrL',t,(0,2,7)); x,y=((A[1]+B[1])/2,(A[2]+B[2])/2) if hands=='RL' else A[1:3]; k=s.ppm(*a.pos.at(t)); c.save(); c.translate(x,y+dy); kboard(c,k*w,peps,t,hop(t)); c.restore()
    s.prop(f,layer)
def knifeb(c,s=1.):
    """kitchen knife seen from the side, edge down, origin = heel of the blade, blade to the left"""
    c.save(); c.scale(s,s); p=poly([(0,-44),(-250,-44),(-292,-24),(-230,0),(0,0)]); c.drawPath(p,stroke(INK,11)); c.drawPath(p,fill('dfe8f6')); c.drawPath(poly([(-4,-12),(-236,-12),(-250,-2),(-4,-2)]),fill('ffffff')); c.drawPath(poly([(-60,-40),(-100,-40),(-120,-14),(-80,-14)]),fill('ffffff',.6)); R(c,0,-50,150,34,14,'ff6b5a',10); [c.drawCircle(38+i*40,-33,6,fill('fff3df')) for i in range(3)]; c.restore()
def knifeh(s=1.):
    def f(c,a=None,h=None,ang=0): c.scale(s,s); c.rotate(-80); c.translate(0,2); knifeb(c,.10)
    return f
def sobjets(s,y,t0=-1,t1=99,rate=13,v=1.,layer='front',seed=2):
    """cartoon crying: two arcs of tears"""
    q=random.Random(seed); D=[(t0+i/rate+q.uniform(0,.03),1 if i%2 else -1,q.uniform(.7,1.25),q.uniform(.8,1.3)) for i in range(int((min(t1,s.dur+.2)-t0)*rate))]
    def f(c,t):
        for k,g,a,z in D:
            u=(t-k)/.75
            if 0<u<1:
                p=y.bone('head',k,(g*12,1,24))[1:3]; m=abs(y.bone('head',k,(10,0,20))[1]-y.bone('head',k,(0,0,20))[1])/10*v; X=p[0]+g*m*34*a*u; Y=p[1]-m*30*a*u+m*78*u*u; r=m*1.9*z*(1-.3*u); c.save(); c.translate(X,Y); c.rotate(math.degrees(math.atan2(-30*a+156*u,g*34*a))-90); d=spline([(0,-r*1.9),(r,0),(r*.6,r*.95),(-r*.6,r*.95),(-r,0)],True); c.drawPath(d,stroke(INK,r*.5)); c.drawPath(d,fill('8fdcff')); c.drawCircle(-r*.3,r*.2,r*.26,fill('ffffff',.9)); c.restore()
    s.prop(f,layer)
def jackd(c,s=1.,stand=1,tilt=0.):
    """the designer jacket, front view, about 250 px tall; origin = centre of the chest"""
    c.save(); c.scale(s,s); c.rotate(tilt); B='ff4f3d'
    if stand: R(c,-7,100,14,120,4,'d9a441',6); e=sk.Rect.MakeLTRB(-60,210,60,236); c.drawOval(e,stroke(INK,10)); c.drawOval(e,fill('d9a441')); R(c,-20,-142,40,40,12,'fff0dc',8)
    for g in(-1,1):
        p=spline([(g*70,-92),(g*104,-70),(g*124,10),(g*128,84),(g*96,90),(g*84,20),(g*66,-10)],True,.12); c.drawPath(p,stroke(INK,12)); c.drawPath(p,fill('fff0dc')); R(c,g*112-20,78,40,24,7,'2a2740',7); c.drawPath(poly([(g*110,-20),(g*114,60)],False),stroke('d9c0a4',5,.8))
    p=spline([(-36,-108),(-78,-92),(-88,-30),(-82,92),(0,98),(82,92),(88,-30),(78,-92),(36,-108),(0,-84)],True,.12); c.drawPath(p,stroke(INK,13)); c.drawPath(p,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-90,-100),(90,100)],[hexc(x).toColor() for x in('ff7a5a',B,'d92f5f')])))
    c.save(); c.clipPath(p,True); c.drawPath(poly([(-90,-60),(-20,-120),(4,-120),(-90,-30)]),fill('ffffff',.30)); c.drawPath(poly([(-90,-16),(20,-120),(30,-120),(-90,0)]),fill('ffffff',.22)); c.restore(); R(c,-84,86,168,26,8,'2a2740',8); [c.drawPath(poly([(x,90),(x,108)],False),stroke('5a548f',3)) for x in range(-70,75,14)]; c.drawPath(poly([(0,-82),(0,92)],False),stroke(INK,6)); c.drawPath(poly([(0,-82),(0,92)],False),stroke('ffd25a',3)); R(c,-5,-46,10,18,4,'ffd25a',4)
    q=spline([(-40,-110),(-20,-92),(0,-76),(20,-92),(40,-110),(26,-120),(0,-102),(-26,-120)],True,.1); c.drawPath(q,stroke(INK,9)); c.drawPath(q,fill('2a2740')); c.save(); c.translate(44,-34); [c.drawPath(poly([(6,-24),(-12,4),(0,4),(-6,26),(14,-4),(2,-4)]),z) for z in(stroke(INK,8),fill('ffd23f'))]; c.restore(); [c.drawPath(poly([(g*62,26),(g*38,56)],False),stroke(INK,6)) for g in(-1,1)]; c.restore()
def jackw(s,pos,H=.62,layer='mid',stand=1,tilt=0.,tag=None,tk=1.,gl=True):
    """jacket in the room at pos (chest height)"""
    def f(c,t):
        P=pos(t) if callable(pos) else pos; x,y=s.project(*P[:3]); k=s.ppm(*P[:3])*H/220; c.save(); c.translate(x,y); c.scale(k,k); jackd(c,1.,stand,tilt(t) if callable(tilt) else tilt)
        if tag: c.save(); c.translate(112,70); tagd(c,t,99,tag,'',tk*.72,1.,1,30); c.restore()
        c.restore()
        if gl: [PR.sparkle(c,x+dx*k,y+dy*k,38*k*max(0,math.sin((t*1.1+i*.33)%1*3.14))**2,1,'ffffff') for i,(dx,dy) in enumerate(((-64,-80),(70,10),(-20,60)))]
    s.prop(f,layer)
def card_(c,s=1.,col='ffc93f'):
    """bank card, centre origin, 160x100"""
    c.save(); c.scale(s,s); R(c,-80,-50,160,100,14,col,9); c.save(); p=sk.Path(); p.addRoundRect(sk.Rect.MakeXYWH(-80,-50,160,100),14,14); c.clipPath(p,True); c.drawCircle(60,-60,80,fill('ffffff',.22)); c.restore(); R(c,-60,-22,34,26,5,'fff3c0',4); eyei(c,34,8,26,1.,'ffffff','2a1f6a',.14); c.drawRoundRect(sk.Rect.MakeXYWH(-60,22,60,9),4,4,fill('2a1f6a',.5)); c.restore()
def termd(c,t,st,price='$480',paper=0.,k=0.):
    """card terminal, big, centre origin (430 x 700). st: 'idle','no','ok'; paper 0..1 receipt coming out of the top; k = time of the last change"""
    if paper>0:
        L=330*paper; c.save(); c.clipRect(sk.Rect.MakeLTRB(-400,-1100,400,-300)); c.translate(0,-300-L); p=sk.Path(); p.moveTo(-120,0); [p.lineTo(-120+i*20,-12 if i%2 else 0) for i in range(13)]; p.lineTo(120,420); p.lineTo(-120,420); p.close(); c.drawPath(p,stroke(INK,10)); c.drawPath(p,fill('ffffff')); [c.drawRoundRect(sk.Rect.MakeXYWH(-92,34+i*30,w,10),5,5,fill('b9b3dc')) for i,w in enumerate((110,140,90))]; c.save(); c.translate(0,0); c.drawPath(poly([(-92,128),(92,128)],False),stroke('b9b3dc',4)); txt(c,price,0,186,56,'2a1f6a'); c.restore(); c.restore()
    R(c,-215,-320,430,700,60,'3a3478',16); R(c,-205,-310,410,40,20,'5a52a8',.01); R(c,-130,-322,260,20,10,'16123a',6); col={'idle':'bfe6ff','no':'ff3b4f','ok':'3fd07a'}[st]; R(c,-170,-250,340,270,26,col,12)
    u=max(0,t-k)
    if st=='idle':
        txt(c,price,0,-120,92,'2a1f6a'); [c.drawArc(sk.Rect.MakeLTRB(-r,-60-r+40,r,-60+r+40),225,90,False,stroke('5b6ff0',11,.35+.65*(int(t*5)%4>i))) for i,r in enumerate((26,50,74))]
    else:
        q=back(clamp(u/.22),2.4); c.save(); c.translate(0,-115); c.scale(q,q); c.drawCircle(0,0,92,fill('ffffff'))
        for w,cc in((34,col),): [c.drawPath(z,stroke(cc,w)) for z in((poly([(-38,-38),(38,38)],False),poly([(38,-38),(-38,38)],False)) if st=='no' else (poly([(-46,4),(-12,38),(48,-34)],False),))]
        c.restore()
    for i in range(12): R(c,-150+(i%3)*110,60+(i//3)*72,80,50,14,'fff3df' if i<9 else ('ff5d73','ffc93f','3fd07a')[i-9],8)
    sh=.10+.0*t; c.drawRoundRect(sk.Rect.MakeXYWH(-196,-300,24,640),12,12,fill('ffffff',.16))
def scr_send(bal0,t0,t1,done,n=10):
    """banking app: the balance drains, coins travel down to mum"""
    def f(c,t):
        b=lerp(bal0,0,smooth((t-t0)/(t1-t0))) if t>t0 else bal0; scr_bank(lambda q:b,-9,99)(c,t); c.drawRect(sk.Rect.MakeLTRB(-200,-52,200,380),fill('17113f')); c.drawCircle(0,205,92,stroke('ffc93f',8)); p=sk.Path(); p.addCircle(0,205,88); c.save(); c.clipPath(p,True); c.drawRect(sk.Rect.MakeLTRB(-90,110,90,300),fill('ffc7d8')); im=face_('mom','happy' if t>done else 'warm'); c.drawImageRect(im,sk.Rect.MakeXYWH(-110,110,220,213)); c.restore()
        for i in range(n):
            u=(t-t0-i*(t1-t0)/n)/.45
            if 0<u<1: y=lerp(-90,150,u*u); c.drawCircle(40*math.sin(i*2.1)*(1-u),y,19,stroke(INK,6)); c.drawCircle(40*math.sin(i*2.1)*(1-u),y,19,fill('ffc93f')); txt(c,'$',40*math.sin(i*2.1)*(1-u),y+10,26,'8a5a10')
        if t>done: q=back(clamp((t-done)/.25),2.2); c.save(); c.translate(68,268); c.scale(q,q); c.drawCircle(0,0,34,fill('3fd07a')); c.drawCircle(0,0,34,stroke('ffffff',6)); c.drawPath(poly([(-15,1),(-4,13),(17,-11)],False),stroke('ffffff',9)); c.restore()
        else: [c.drawPath(poly([(-16,-6+i*34),(0,8+i*34),(16,-6+i*34)],False),stroke('ffc93f',9,.3+.7*(int(t*6)%3==i))) for i in range(3)]
    return f
_FC={}
def face_(name,emo,h=300):
    """head-and-shoulders still of somebody, 1.03:1"""
    if (name,emo) in _FC: return _FC[name,emo]
    from sheet import defq
    a=Actor(name,LOOKS[name]); W_,H_=int(h*1.03),h; sf=sk.Surface(W_,H_); c=sf.getCanvas(); c.clear(sk.ColorTRANSPARENT); k=h/92; c.translate(W_/2,h*1.0+k*82*a.look.h); c.scale(k*a.look.h,k*a.look.h); q=defq(yaw=0,pose='rest',emo=emo); L=Light((-.5,-.82),shade=(.86,.84,.97))
    for _ in range(3): a.draw(sk.Surface(8,8).getCanvas(),defq(yaw=0,pose='rest',emo=emo),L)
    a.draw(c,q,L); _FC[name,emo]=sf.makeImageSnapshot(); return _FC[name,emo]
def piggy(c,s=1.,t=0,sad=0):
    c.save(); c.scale(s,s); P='ff9fbf'; [R(c,x,34,22,34,7,mix(P,INK,.12),7) for x in(-52,-18,22,50)]; e=sk.Rect.MakeLTRB(-84,-58,84,54); c.drawOval(e,stroke(INK,12)); c.drawOval(e,fill(P)); c.drawOval(sk.Rect.MakeLTRB(-60,-50,10,-22),fill('ffffff',.45)); [(c.drawPath(z,stroke(INK,8)),c.drawPath(z,fill(mix(P,INK,.1)))) for z in(poly([(38,-48),(46,-84),(70,-46)]),)]; e=sk.Rect.MakeLTRB(66,-18,106,26); c.drawOval(e,stroke(INK,9)); c.drawOval(e,fill('ff7fa8')); [c.drawCircle(x,4,5,fill(INK)) for x in(80,93)]; c.drawCircle(50,-20,8,fill(INK)); c.drawCircle(47,-23,3,fill('ffffff')); R(c,-26,-62,44,9,4,INK,.01); q=spline([(-84,-8),(-102,-20),(-98,-34),(-112,-36)],False); c.drawPath(q,stroke(INK,13)); c.drawPath(q,stroke(P,6)); c.restore()
def hammer(c,s=1.):
    c.save(); c.scale(s,s); R(c,-9,-10,18,150,7,'c98a4a',8); R(c,-62,-50,124,52,12,'8f96b8',9); c.drawRoundRect(sk.Rect.MakeXYWH(-50,-42,100,10),5,5,fill('ffffff',.6)); c.restore()
def gummies(c,a=None,h=None,ang=0):
    """bag of sour gummies in the hand"""
    c.save(); c.translate(0,-3); p=poly([(-8,-15),(8,-15),(7,0),(8,9),(-8,9),(-7,0)]); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('b8ea3f')); c.drawPath(poly([(-8,-15),(8,-15),(7.6,-11),(-7.6,-11)]),fill('7ab81f')); [(c.drawCircle(x,y,2.5,fill(k)),c.drawCircle(x-1.6,y-2.1,1.,fill(k)),c.drawCircle(x+1.6,y-2.1,1.,fill(k))) for x,y,k in((-3,-3,'ff4f6d'),(3.4,-5,'ffb02e'),(1,3,'5b7fe4'))]; c.restore()
def nsign(s,amp=.5,seed=1,t0=-1,layer='back',dead=lambda t:0.):
    """the real neon sign in the plate buzzes: short drop-outs and a pink wash"""
    q=random.Random(seed); K=[]; t=0.
    while t<s.dur+1: t+=q.uniform(.12,.75); K.append((t,q.uniform(.03,.09)))
    x,y=s.project(1.02,6.86,2.52); k=s.ppm(1.02,6.86,2.52); off=lambda t:max([dead(t)]+[1. for a,b in K if a<t<a+b])
    def f(c,t):
        o=off(t)*amp; c.drawRoundRect(sk.Rect.MakeXYWH(x-k*.95,y-k*.58,k*1.9,k*1.12),k*.06,k*.06,sk.Paint(AntiAlias=True,Color4f=sk.Color4f(.06,.04,.18,o),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,max(1,k*.03)))) if o>0 else shine(c,x,y,k*1.5,.16+.05*math.sin(t*40),(255,110,190))
    s.prop(f,layer); return off
def ndcount(c,t,k,s_,x,y,sz=150,col='ffd23f'):
    """a number that pops up in the air"""
    u=t-k
    if u<0: return
    e=back(clamp(u/.22),2.2); a=1-smooth((u-.75)/.25); c.save(); c.translate(x,y-60*smooth(u/1.)); c.scale(e,e); c.rotate(-5); f=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),sz); w=f.measureText(s_); c.drawString(s_,-w/2,sz*.36,f,stroke(INK,sz*.16,a)); c.drawString(s_,-w/2,sz*.36,f,fill(col,a)); c.restore()
def queue(s,ids,x=.95,y0=3.5,dy=.62,emo='bored',dx=.56,pos=None,**k):
    """customers in line behind her (seen from the till)"""
    A=[]
    for i,n in enumerate(ids): P=pos[i] if pos else (x+(dx if i%2 else -dx),y0-dy*i,0); a=s.actor(f'q{n}',P,cast=crowd_look(n),yaw=random.Random(n).uniform(-10,10),emo=emo,order=-i,**k); A.append(a)
    return A
def bpack(c,s=1.,col='4f74e8',t=0,glow=0.):
    """school backpack standing on the floor, origin bottom centre, 200 tall"""
    c.save(); c.scale(s,s); R(c,-74,-186,148,188,52,col,11); q=spline([(-22,-186),(-20,-214),(20,-214),(22,-186)],False); c.drawPath(q,stroke(INK,18)); c.drawPath(q,stroke(mix(col,INK,.3),9)); R(c,-56,-84,112,72,22,mix(col,'ffffff',.18),9); c.drawPath(spline([(-58,-128),(0,-146),(58,-128)],False),stroke(INK,6)); c.drawPath(poly([(-44,-66),(44,-66)],False),stroke(INK,6)); R(c,18,-70,10,18,4,'ffc93f',4); c.drawRoundRect(sk.Rect.MakeXYWH(-60,-168,16,70),8,8,fill('ffffff',.35)); c.drawRoundRect(sk.Rect.MakeXYWH(-52,-80,104,64),18,18,fill('fff3a0',.75*glow)) if glow>0 else None; c.restore()
def examp(c,t,ans=0.,k=1.):
    """biology test, centre origin 620 x 820: leaf picture, questions with squiggles and circles"""
    R(c,-310,-410,620,820,10,'fffdf6',8); c.save(); c.translate(-150,-275); c.rotate(-18); leafp(c,5.6,'5fbf5a'); c.restore(); c.drawCircle(95,-320,42,fill('ffc93f')); [c.drawPath(poly([(95+math.cos(a)*56,-320+math.sin(a)*56),(95+math.cos(a)*76,-320+math.sin(a)*76)],False),stroke('ffc93f',9)) for a in np.linspace(0,5.5,8)]; c.drawPath(spline([(60,-262),(10,-240),(-50,-250)],False),stroke('8a7fc0',6)); c.drawPath(poly([(-38,-262),(-56,-250),(-36,-238)],False),stroke('8a7fc0',6))
    for i in range(5):
        y=-150+i*112; txt(c,str(i+1),-262,y+16,44,'2a1f6a'); [c.drawRoundRect(sk.Rect.MakeXYWH(-215,y-18+j*24,w,10),5,5,fill('b9b3dc')) for j,w in enumerate((420-(i*53)%120,300-(i*37)%90))]; [c.drawCircle(-200+m*120,y+44,14,stroke('8a7fc0',5)) for m in range(4)]
        if ans>i: m=(i*3+1)%4; c.drawCircle(-200+m*120,y+44,12*clamp((ans-i)*4),fill('3b3f9a'))
def pencil(c,s=1.):
    """tip at the origin, body up right"""
    c.save(); c.scale(s,s); c.rotate(38); p=poly([(0,0),(-13,-34),(13,-34)]); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill('f6d9a8')); c.drawPath(poly([(0,0),(-5,-12),(5,-12)]),fill(INK)); R(c,-13,-260,26,226,3,'ffb02e',8); R(c,-13,-286,26,28,5,'ff8fa8',8); c.drawPath(poly([(-4,-38),(-4,-254)],False),stroke('ffe08a',6)); c.restore()
def notef(c,t,k=1.):
    """the question on the sticky note: two blinks = one second; how much is one hour. centre origin 560 x 560"""
    R(c,-280,-280,560,560,8,'ffe86a',9); c.drawPath(poly([(-276,-276),(276,-276),(276,-214),(-276,-214)]),fill('f2cf3a',.8)); I_='2a1f6a'
    o=.1 if (t*2)%1<.18 else 1.; eyei(c,-170,-110,62,o,'ffffff',I_,.13); eyei(c,-20,-110,62,o,'ffffff',I_,.13); txt(c,'=',90,-86,80,I_); txt(c,'1s',190,-84,82,'e8385a'); txt(c,'60',-172,70,80,I_); clockf(c,-60,40,42,t*5,I_); txt(c,'=',30,66,80,I_); clockf(c,160,40,70,t*.9,I_); q=1+.08*math.sin(t*9); c.save(); c.translate(0,190); c.scale(q,q); txt(c,'$ ?',0,48,130,'e8385a'); c.restore()
def clockf(c,x,y,r,a,col='2a1f6a'): c.drawCircle(x,y,r,fill('ffffff')); c.drawCircle(x,y,r,stroke(col,r*.16)); c.drawPath(poly([(x,y),(x+math.sin(a)*r*.68,y-math.cos(a)*r*.68)],False),stroke(col,r*.12)); c.drawPath(poly([(x,y),(x+math.sin(a/12+1)*r*.42,y-math.cos(a/12+1)*r*.42)],False),stroke(col,r*.14))
def wr(c,s_,x,y,sz,p,col='2a1f6a'):
    """handwriting: text appears from left to right, returns the pen position"""
    f=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),sz); w=f.measureText(s_); c.save(); c.clipRect(sk.Rect.MakeLTRB(x-10,y-sz*1.2,x+w*p,y+sz*.5)); c.drawString(s_,x,y,f,fill(col)); c.restore(); return x+w*p,y-sz*.36+sz*.30*math.sin(p*w/sz*9)
def helmet(s,a,t0,lamp=True):
    """miner's helmet with a lamp drops on her head"""
    def f(c,t):
        if t<t0-.25: return
        u=clamp((t-t0+.25)/.25); q=a.bone('head',t,(0,21,8)); e=a.bone('head',t,(20,21,8)); k=math.hypot(e[1]-q[1],e[2]-q[2])/20; x,y=q[1:3]; y-=(1-u*u)*380; y+=6*math.sin((t-t0)*30)*math.exp(-8*max(0,t-t0))*(t>t0); c.save(); c.translate(x,y+k*2); c.scale(k,k); c.rotate(math.degrees(math.atan2(e[2]-q[2],e[1]-q[1])))
        p=sk.Path(); p.moveTo(-26,2); p.cubicTo(-27,-26,27,-26,26,2); p.close(); c.drawPath(p,stroke(INK,3)); c.drawPath(p,fill('ffc93f')); R(c,-31,-1,62,6.5,3.2,'f2a91f',1.6); R(c,-3,-20,6,20,2,'ffe08a',.8); c.drawCircle(0,-7,7.5,stroke(INK,2.6)); c.drawCircle(0,-7,7.5,fill('fffbe0')); c.restore(); shine(c,x,y-k*6,k*60,.6,(255,245,190)) if lamp and t>t0 else None
    s.prop(f,'front')
def coinpile(c,w,h,t=0,seed=1,n=60,r=17):
    q=random.Random(seed); p=spline([(-w/2,4),(-w*.28,-h*.55),(0,-h),(w*.28,-h*.5),(w/2,4)],True); c.drawPath(p,stroke(INK,7)); c.drawPath(p,fill('e8a51f'))
    for v,x,a in sorted(((q.random()**1.2,q.uniform(-1,1),q.uniform(-30,30)) for _ in range(n)),key=lambda z:-z[0]): c.save(); c.translate(x*(1-v)*w*.5,-v*h*.95); c.rotate(a); e=sk.Rect.MakeLTRB(-r,-r*.5,r,r*.5); c.drawOval(e,stroke(INK,4)); c.drawOval(e,fill('ffc93f')); c.drawOval(sk.Rect.MakeLTRB(-r*.6,-r*.28,r*.6,r*.28),stroke('fff0a8',2.4)); c.restore()
def glassd(s,pts,t0=None): pass
# ---- part 3: shop and class helpers
YP=(.85,4.45,0); CP=(1.0,6.0,0); NP=(-1.05,4.02,0)
def cash(s,emo='warm',at=CP,**k): d=dict(emo=emo,order=0); d.update(k); return s.actor('cash',at,**d)
def jcount(s,X=.45,Z=1.28,tag=True,layer='front',H=.56): jackw(s,(X,5.22,Z),H,layer,0,-4,'$480' if tag else None,1.15)
def cashcu(s,emo='warm',blur=3,z=(1.35,1.5),jac=True,**k):
    s.plate('bout_cash',blur=blur); nsign(s,.5); c=cash(s,emo,**k); p=c.bone('head',0,(0,-8,20))[1:]; s.cam(0,p[0],p[1]+50,z[0]); s.cam(0,p[0],p[1]+30,z[1],dur=s.dur); jcount(s,.28,1.22) if jac else None; return c
def youcu(s,emo='determined',blur=3,z=(1.5,1.7),q=(),at=(.95,4.55,0),dy=20,**k):
    s.plate('bout_you',blur=blur); y=s.actor('tum',at,emo=emo,order=5,**k); queue(s,q) if q else None; p=y.bone('head',0,(0,-8,20))[1:]; s.cam(0,p[0],p[1]+dy+20,z[0]); s.cam(0,p[0],p[1]+dy,z[1],dur=s.dur); return y
def neonface(s,y,a=.13):
    """pink light of the sign on the face"""
    s.prop(lambda c,t:shine(c,*(lambda p:(p[1],p[2]-60))(y.bone('head',t,(0,8,24))),420,a*(.75+.25*(math.sin(t*37)>-.6)),(255,110,190)),'front')
def scrn(fn,sz=118):
    return scr_count(fn)
def blinks(s,y,t0,t1,per=.15,g=-11): flutter(s,y,t0,max(1,int((t1-t0)/per)),per,g=g)
def lean_(s,emo='smug',blur=1.5):
    """Nadia against the show case with her sour gummies"""
    s.plate('bout_disp',blur=blur); n=nad(s,(-1.05,4.08,0),yaw=14,emo=emo,order=3,layer=1); n.do(-1,dur=.01,side=-7,L=(4,-16,24,'grip',0),look=(.5,.2)); n.hold(-1,'L',gummies); return n
def eat(s,n,t,hue='ff4f6d'):
    n.touch(t,'R',lambda q:n.bone('head',q,(-3,-12,26)),.16,'pinch'); n.touch(t+.28,'R',None,.18); n.do(t+.5,dur=.15,R=(-2,-14,26,'pinch',0)); n.wob(t+.2,t+.8,'mopen',.22,6); s.sfx(t+.2,'pop',-6)
M={'r1_1':(-2.103,4.2),'r1_2':(-.718,4.2),'r1_3':(.74,4.2),'r1_4':(2.14,4.2),'r2_1':(-2.773,5.85),'r2_2':(-1.383,5.85),'r2_3':(-.015,5.85),'r2_4':(1.378,5.85),'r2_5':(2.783,5.85),'r3_1':(-2.934,7.5),'r3_2':(-1.429,7.5),'r3_3':(-.008,7.5),'r3_4':(1.478,7.5),'r3_5':(2.891,7.5)}
IDS={'r1_1':3,'r1_4':9,'r2_1':12,'r2_2':31,'r2_3':14,'r2_4':22,'r2_5':8,'r3_1':17,'r3_2':25,'r3_3':5,'r3_4':28,'r3_5':35}
def kids(s,rows=(1,2,3),emo='neutral',write=True,skip=()):
    """the class bent over the test; draw order through layers (row 3 behind _fg, row 2 behind _fg2, row 1 behind _fg3)"""
    A={}
    for k,n in IDS.items():
        r=int(k[1]); 
        if r not in rows or k in skip: continue
        a=s.actor(f'k{k}',(M[k][0],M[k][1]-.0,.0),cast=crowd_look(n),yaw=0,emo=emo,sit=.50,layer={3:10,2:11,1:12}[r] if 'front' in s.pname else 0,order=-r)
        a.do(-1,dur=.01,hpitch=15,look=(0,-.7),lean=8,R=(-2,-12,24,'pinch',0),L=(-4,-16,22,'flat',0)); (a.wob(0,s.dur,'armR' if 0 else 'hroll',1.5,.5+.1*(n%5)) if write else None); A[k]=a
    return A
def sit_(s,who,seat,lay=None,**k):
    d=dict(yaw=0,sit=.50,emo='neutral'); d.update(k); la=lay if lay is not None else (12 if 'front' in s.pname else 0)
    return you3(s,(M[seat][0],M[seat][1],0),1,layer=la,order=3,**d) if who=='tum' else nad(s,(M[seat][0],M[seat][1],0),layer=la,order=2,**d)
def desk(a): a.do(-1,dur=.01,hpitch=13,look=(0,-.65),lean=8,R=(-2,-12,24,'pinch',0),L=(-4,-16,22,'flat',0))
def clock_tick(s,g=-6): s.sfx(0,'clock_ticks',g)
# ================================================================ PART 4
LOOKS['dad']=Look(h=1.17,hair='4a2f26',hairhi='8a5a44',style='swoop',outfit='sweater',top='e08a3c',inner='ffffff',sleeve=None,pants='3a3f78',shoe='7a4a2c',stache=1,sw=22.5,ww=17,belly=3,arm=25)
LOOKS['lunch']=Look(h=1.02,hair='c9c4dc',hairhi='f2eeff',style='bun',outfit='vest',top='ffffff',inner='ff9fb8',sleeve='ff9fb8',pants='5b4a9e',shoe='ffffff',sw=22.5,ww=18.5,belly=4,fem=1,lash=1,arm=24)
LOOKS['tell']=Look(h=1.08,hair='b5482a',hairhi='f08a5a',style='bob',outfit='vest',top='1f7a6e',inner='ffffff',sleeve='ffffff',pants='2b2f63',shoe='2b2440',sw=20.5,ww=13.8,fem=1,lash=1,arm=24)
LOOKS['sen']=Look(h=1.12,hair='f0b8d0',hairhi='ffe6f0',style='long',outfit='varsity',top='8f5fd0',inner='ffffff',sleeve='ffffff',pants='2b2f63',shoe='ffd23f',sw=21,ww=13.4,fem=1,lash=1,leg=54,arm=24,hband='ffd23f')
LOOKS['boy1']=Look(h=.97,hair='c8762c',hairhi='f0a860',style='messy',outfit='hoodie',top='3f86e0',inner='ffffff',pants='4a4f86',shoe='ffffff',sw=20.5,ww=14,arm=23.3)
LOOKS['boy2']=Look(h=1.05,hair='2d2433',hairhi='5d5480',style='afro',outfit='tee',top='4fae5a',inner='4fae5a',pants='5b4a55',shoe='ffd23f',sw=21,ww=14,arm=23.5)
LOOKS['dad8']=Look(h=.78,head=26.5,hair='4a2f26',hairhi='8a5a44',style='swoop',outfit='tee',top='e08a3c',inner='e08a3c',pants='5b4a55',shoe='ffffff',sw=20,ww=15,arm=21.5,leg=44,torso=39)
LOOKS['bud8']=Look(h=.77,head=26.5,hair='d9a030',hairhi='ffe08a',style='flat',outfit='tee',top='4fa3b8',inner='4fa3b8',pants='5b6a86',shoe='e2574c',sw=20,ww=15.5,arm=21.5,leg=44,torso=39)
for _i in range(1,41): LOOKS[f'c{_i}']=crowd_look(_i)
def npc(s,i,at,**k): d=dict(emo='neutral'); d.update(k); return s.actor(f'x{i}',at,cast=LOOKS[f'c{i}'],**d)
def hcam(s,a,z0,z1,t=0,dy=(40,20),dx=(0,0),off=(0,-8,20),d=None):
    """camera on a head: z0 -> z1"""
    p=a.bone('head',t,off)[1:]; s.cam(0,p[0]+dx[0],p[1]+dy[0],z0); s.cam(0,p[0]+dx[1],p[1]+dy[1],z1,dur=d or s.dur); return p
def slicei(c,s=1.,rot=0):
    """a pizza slice seen flat, tip down"""
    c.save(); c.scale(s,s); c.rotate(rot); p=spline([(-44,-34),(0,-40),(44,-34),(6,56),(0,62),(-6,56)],True,.10); c.drawPath(p,stroke(INK,9)); c.drawPath(p,fill('ffcf4a')); [(c.drawCircle(x,y,r,fill('b8281f')),c.drawCircle(x-1,y-1,r-2.5,fill('ee4a36'))) for x,y,r in((-17,-16,11),(17,-12,11),(0,16,10))]; [c.drawOval(sk.Rect.MakeXYWH(x,y,8,5),fill('5fa03a')) for x,y in((-4,-24),(6,2),(-9,30))]
    q=spline([(-50,-36),(-24,-46),(0,-49),(24,-46),(50,-36)],False); c.drawPath(q,stroke(INK,27)); c.drawPath(q,stroke('d98a3c',18)); c.drawPath(spline([(-40,-44),(0,-54),(38,-45)],False),stroke('f5be7a',5)); c.restore()
def sliceh(s=1.,rot=0,bite=lambda t:0.):
    """slice in the hand"""
    def f(c,a=None,h=None,ang=0): c.save(); c.translate(0,-4); slicei(c,.17*s,rot); c.restore()
    return f
def cookiei(c,s=1.): c.save(); c.scale(s,s); c.drawCircle(0,0,34,stroke(INK,9)); c.drawCircle(0,0,34,fill('dd9c50')); c.drawCircle(-4,-5,26,fill('e9b06a')); [c.drawCircle(x,y,6,fill('5a301e')) for x,y in((-12,-14),(12,-10),(0,6),(-16,10),(15,14))]; c.restore()
def teai(c,s=1.,lv=1.,col='c8641e',t=0,o=7.):
    """clear cup, straw, ice. origin = base middle, 60 x 100"""
    c.save(); c.scale(s,s); c.drawPath(poly([(6,-86),(14,-132)],False),stroke(INK,13)); c.drawPath(poly([(6,-60),(14,-132)],False),stroke('ff5a4a',7)); p=poly([(-30,-90),(30,-90),(22,0),(-22,0)]); c.drawPath(p,stroke(INK,o*1.6)); c.drawPath(p,fill('f2fbff',.96)); c.save(); c.clipPath(p,True); y=-82*lv; c.drawRect(sk.Rect.MakeLTRB(-40,y,40,4),fill(col)); c.drawRect(sk.Rect.MakeLTRB(-40,y,40,y+7),fill(mix(col,'ffffff',.35))); [(c.save(),c.translate(x,y+14+q+2*math.sin(t*3+x)),c.rotate(x*3),c.drawRoundRect(sk.Rect.MakeXYWH(-9,-9,18,18),4,4,fill('ffffff',.55)),c.restore()) for x,q in((-10,0),(9,5),(-2,20))]; c.drawRect(sk.Rect.MakeLTRB(-24,-90,-17,0),fill('ffffff',.45)); c.restore(); c.drawPath(poly([(6,-82),(4,-46)],False),stroke('ff5a4a',7,.5)); R(c,-35,-98,70,12,5,'ffffff',6); c.restore()
def teah(s=1.,lv=lambda t:1.,col='c8641e'):
    def f(c,a=None,h=None,ang=0): t=a.q['t'] if a is not None and hasattr(a,'q') else 0; c.save(); c.translate(0,5); teai(c,.235*s,lv(t),col,t); c.restore()
    return f
def capi(c,s=1.,t=0):
    """graduation cap"""
    c.save(); c.scale(s,s); p=poly([(-34,6),(34,6),(34,34),(0,46),(-34,34)]); c.drawPath(p,stroke(INK,9)); c.drawPath(p,fill('2f3f9a')); p=poly([(0,-34),(70,-4),(0,26),(-70,-4)]); c.drawPath(p,stroke(INK,9)); c.drawPath(p,fill('4a62d8')); c.drawPath(poly([(0,-34),(70,-4),(0,-2)]),fill('7288f0')); w=8*math.sin(t*4); c.drawPath(spline([(0,-4),(44,6),(50+w*.4,24),(52+w,40)],False),stroke(INK,9)); c.drawPath(spline([(0,-4),(44,6),(50+w*.4,24),(52+w,40)],False),stroke('ffc93f',4.5)); R(c,45+w,38,14,22,4,'ffc93f',5); c.restore()
def magi(c,s=1.,rot=0,glass_='dff3ff'):
    """magnifying glass"""
    c.save(); c.scale(s,s); c.rotate(rot); c.drawPath(poly([(26,26),(66,66)],False),stroke(INK,28)); c.drawPath(poly([(30,30),(66,66)],False),stroke('ff8f4a',16)); c.drawCircle(0,0,40,stroke(INK,22)); c.drawCircle(0,0,40,fill(glass_,.85)) if glass_ else None; c.drawCircle(0,0,40,stroke('ffc93f',11)); c.drawArc(sk.Rect.MakeLTRB(-27,-27,27,27),190,70,False,stroke('ffffff',7,.9)); c.restore()
def glassi(c,s=1.,lit=0.):
    """her round gold glasses, flat"""
    c.save(); c.scale(s,s)
    for g in(-1,1): c.drawCircle(g*44,0,35,stroke(INK,17)); c.drawCircle(g*44,0,35,fill(mix('e8f4ff','7fe8ff',lit))); c.drawCircle(g*44,0,35,stroke('f2b02e',8)); c.drawArc(sk.Rect.MakeLTRB(g*44-22,-22,g*44+22,22),195,60,False,stroke('ffffff',6))
    q=spline([(-11,-4),(0,-13),(11,-4)],False); c.drawPath(q,stroke(INK,17)); c.drawPath(q,stroke('f2b02e',8)); c.restore()
def xi(c,r,col='ff3b4f',w=.34): [c.drawPath(z,stroke(INK,r*(w+.2))) for z in(poly([(-r,-r),(r,r)],False),poly([(r,-r),(-r,r)],False))]; [c.drawPath(z,stroke(col,r*w)) for z in(poly([(-r,-r),(r,r)],False),poly([(r,-r),(-r,r)],False))]
def hund(c,s=1.,wm=0.,glow=0.):
    """a hundred-dollar bill, 940 x 400 around 0,0. wm = watermark showing when light comes through"""
    c.save(); c.scale(s,s); r=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-470,-200,470,200),12,12); c.drawRRect(r,stroke(INK,16)); c.drawRRect(r,fill(mix('dcebd2','fffbe0',glow*.75))); G=mix('3f8a62','6fae80',glow*.5); c.save(); c.clipRRect(r,True)
    [c.drawCircle(x,0,R_,stroke(G,2.2,.28)) for x in(-250,0,250) for R_ in range(30,420,17)]; c.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-446,-176,446,176),8,8),stroke(G,7,.85)); c.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-432,-162,432,162),6,6),stroke(G,2.5,.7))
    R(c,150,-190,34,380,0,'5aa8e0',.01) if 0 else c.drawRect(sk.Rect.MakeLTRB(96,-176,124,176),fill('4f9fe0',.55)); [c.drawRect(sk.Rect.MakeLTRB(99,-170+i*29,121,-158+i*29),fill('dff0ff',.55)) for i in range(12)]
    e=sk.Rect.MakeLTRB(-150,-168,80,168); c.drawOval(e,fill(mix('c4dcb8','f4f3d0',glow*.7))); c.drawOval(e,stroke(G,7)); D=mix('3a5f4c','7a9a80',glow*.5); c.save(); c.translate(-35,14)   # portrait: bald on top, long hair
    for g in(-1,1): q=spline([(g*40,-60),(g*74,-30),(g*80,40),(g*66,92),(g*46,88)],True,.18); c.drawPath(q,fill(mix(D,'ffffff',.25)))
    q=spline([(-52,-30),(-40,-92),(0,-112),(40,-92),(52,-30),(44,44),(0,80),(-44,44)],True,.17); c.drawPath(q,fill(mix('eef4e0','ffffff',glow))); c.drawPath(q,stroke(D,5)); [(c.drawCircle(g*20,-14,5,fill(D)),c.drawPath(spline([(g*32,-32),(g*20,-37),(g*9,-31)],False),stroke(D,5))) for g in(-1,1)]; c.drawPath(spline([(2,-10),(8,14),(-3,17)],False),stroke(D,4)); c.drawPath(spline([(-17,38),(0,43),(18,36)],False),stroke(D,5)); q=poly([(-88,150),(-60,88),(0,104),(60,88),(88,150)]); c.drawPath(q,fill(D)); c.drawPath(poly([(-16,92),(16,92),(0,128)]),fill('ffffff')); c.restore()
    txt(c,'100',-320,-88,96,G); txt(c,'100',330,-96,84,G); txt(c,'100',330,160,120,mix('d98a2e','ffc35a',glow*.4)); txt(c,'100',-330,156,70,G); c.drawCircle(-318,20,46,stroke(G,6)); txt(c,'$',-318,46,70,G)
    if wm>0:   # watermark: a pale eye and a big $
        c.save(); c.translate(262,-4); c.drawCircle(0,0,98,fill('fffdf0',.55*wm,blur=14)); eyei(c,0,0,74,1.,'f7f2d0','b89a5a',.10) if 0 else None; c.drawOval(sk.Rect.MakeLTRB(-58,-82,58,82),fill('e6dfb0',.9*wm)); f=lambda q,w,a=1.:c.drawPath(q,stroke('b7a468',w,wm*a)); txt(c,'$',0,46,128,'b7a468',.5,1,wm); c.drawOval(sk.Rect.MakeLTRB(-58,-82,58,82),stroke('b7a468',4,wm)); c.restore()
    c.restore(); c.restore()
_HB={}
def hundimg(wm=0.,glow=0.):
    k=(round(wm,1),round(glow,1))
    if k not in _HB: sf=sk.Surface(980,440); c=sf.getCanvas(); c.clear(sk.ColorTRANSPARENT); c.translate(490,220); hund(c,1.,*k); _HB[k]=sf.makeImageSnapshot()
    return _HB[k]
def bstack3(s,pos,L=.156*1.25,W_=.066*1.25,H=.032,layer='mid',t0=None,t1=None):
    """a banded brick of hundreds on a real surface. pos(t)->(X,Y,Z,rot deg)"""
    def f(c,t):
        X,Y,Z,r=(tuple(pos(t))+(0,))[:4]; a=math.radians(r); u=np.array([math.cos(a),math.sin(a),0]); v=np.array([-math.sin(a),math.cos(a),0]); C=np.array([X,Y,Z]); up=np.array([0,0,1.]); P=lambda i,j,k:s.project(*(C+u*i*L/2+v*j*W_/2+up*k*H)); k_=s.ppm(X,Y,Z); ol=max(3,k_*.0035); cm=s.campos()
        sh=poly([(lambda q:(q[0]+k_*.008,q[1]+k_*.006))(P(i*1.03,j*1.05,0)) for i,j in((1,-1),(1,1),(-1,1),(-1,-1))]); c.drawPath(sh,fill('1a1030',.42,blur=max(3,k_*.008)))
        for A,B,n in(((1,-1),(-1,-1),-v),((1,1),(1,-1),u),((-1,1),(1,1),v),((-1,-1),(-1,1),-u)):
            if np.dot(n,cm-C)<=0: continue
            p=poly([P(*A,0),P(*B,0),P(*B,1),P(*A,1)]); c.drawPath(p,stroke(INK,ol*2)); c.drawPath(p,fill('cfe0c4')); [c.drawPath(poly([P(*A,z/9),P(*B,z/9)],False),stroke('7aa88a',ol*.5,.8)) for z in range(1,9)]
            if abs(np.dot(n,v))>.5: m=lambda x:(A[0]+(B[0]-A[0])*x,A[1]); c.drawPath(poly([P(*m(.40),0),P(*m(.60),0),P(*m(.60),1),P(*m(.40),1)]),fill('ffc93f'))
        top=[P(-1,1,1),P(1,1,1),P(1,-1,1),P(-1,-1,1)]; c.drawPath(poly(top),stroke(INK,ol*2)); m=sk.Matrix(); ok=m.setPolyToPoly([sk.Point(20,20),sk.Point(960,20),sk.Point(960,420),sk.Point(20,420)],[sk.Point(*p) for p in top])
        if ok: c.save(); c.concat(m); c.drawImage(hundimg(),0,0,sk.SamplingOptions(sk.CubicResampler.Mitchell())) ; c.drawRect(sk.Rect.MakeLTRB(396,16,584,424),fill('ffc93f')); c.drawRect(sk.Rect.MakeLTRB(396,16,410,424),fill('d99a1e')); c.drawRect(sk.Rect.MakeLTRB(570,16,584,424),fill('d99a1e')); coinic(c,490,220,54); c.restore()
    s.prop(f,layer,t0,t1)
# ---------------------------------------------------------------- bank computer
def face1(name,emo='happy'): return face_(name,emo)
def avat(c,x,y,r,name,emo='happy',bg='ffc7d8'):
    c.drawCircle(x,y,r,fill('ffffff')); p=sk.Path(); p.addCircle(x,y,r*.92); c.save(); c.clipPath(p,True); c.drawCircle(x,y,r,fill(bg)); im=face_(name,emo); c.drawImageRect(im,sk.Rect.MakeXYWH(x-r*1.55,y-r*1.55,r*3.1,r*3.01),sk.SamplingOptions(sk.CubicResampler.Mitchell())); c.restore()
def suni(c,x,y,r,t=0): [c.drawPath(poly([(x+math.cos(a+t*.3)*r*1.35,y+math.sin(a+t*.3)*r*1.35),(x+math.cos(a+t*.3)*r*1.8,y+math.sin(a+t*.3)*r*1.8)],False),stroke('ffb52e',r*.26)) for a in np.arange(8)*math.pi/4]; c.drawCircle(x,y,r,fill('ffc93f'))
def mooni(c,x,y,r): p=sk.Path(); p.addCircle(x,y,r); q=sk.Path(); q.addCircle(x+r*.5,y-r*.2,r*.85); c.drawPath(sk.Op(p,q,sk.PathOp.kDifference_PathOp),fill('ffe9a8'))
def hhmm(i,t0_=(8,59)): m=t0_[0]*60+t0_[1]-i//3; return f'{m//60}:{m%60:02d}'
def depo(c,x,y,w,i,new=0.,tm=True,k=1.):
    """one row of the account: coin, +$1, grey bars, time"""
    c.save(); c.translate(x,y); c.scale(k,k); r=sk.Rect.MakeXYWH(0,0,w,92); c.drawRoundRect(r,20,20,fill(mix('ffffff','d4ffe2',new))); (c.drawRoundRect(r,20,20,stroke('35c070',6*new)) if new>.02 else None); coinic(c,58,46,31); txt(c,'+$1',112,66,58,'2f9f5f',0.); [c.drawRoundRect(sk.Rect.MakeXYWH(270,28+j*22,ww,12),6,6,fill(col)) for j,(ww,col) in enumerate(((150+(i*37)%90,'c3c8e4'),(90+(i*53)%70,'dfe2f2')))]; (suni(c,w-210,46,13),txt(c,hhmm(i),w-30,62,42,'6a6fa8',1.)) if tm else None; c.restore()
def monui(c,t,scroll=0.,page=None,new=(),bal=14000,cur=None,foot=True,who='happy'):
    """the whole bank screen, 1920 x 1080. scroll in rows, new = times of fresh deposits"""
    c.drawRect(sk.Rect.MakeWH(1920,1080),fill('e9ecfa')); n=[clamp((t-k)/.28) for k in new]; off=sum(back(u,1.5) for u in n if u>0); H=108; X,Wd=560,1240; c.save(); c.clipRect(sk.Rect.MakeLTRB(540,150,1920,1080)); i0=int(scroll)-3
    for i in range(i0,i0+15):
        j=i; y=190+(i-scroll+off)*H
        if i<0 or y>1090 or y<20: continue
        depo(c,X,y,Wd,j)
    for q,(k,u) in enumerate(zip(new,n)):
        if u>0: after=sum(back(v,1.5) for v in n[q+1:] if v>0); y=190+(after-scroll)*H; depo(c,X+(1-back(u,1.6))*260,y,Wd,-2,max(0,1-(t-k-.3)/1.6),True)
    c.restore()
    c.drawRect(sk.Rect.MakeLTRB(0,0,1920,150),fill('1f7a6e')); c.drawRect(sk.Rect.MakeLTRB(0,140,1920,150),fill('155a52')); coinic(c,92,72,44); [c.drawRoundRect(sk.Rect.MakeXYWH(164,46+j*28,w,16),8,8,fill('bfeadf',.9-.3*j)) for j,w in enumerate((210,130))]; [c.drawCircle(1830-i*52,72,15,fill(k)) for i,k in enumerate(('ff6b6b','ffd25a','7fe0a0'))]
    c.drawRect(sk.Rect.MakeLTRB(0,150,500,1080),fill('ffffff')); c.drawRect(sk.Rect.MakeLTRB(500,150,508,1080),fill('d4d8ee')); avat(c,250,340,126,'tumz',who); [c.drawRoundRect(sk.Rect.MakeXYWH(250-w/2,500+j*32,w,17),8,8,fill(k)) for j,(w,k) in enumerate(((250,'b9bfe0'),(160,'dfe2f2')))]; v=bal+sum(1 for u in n if u>0); b=max([0]+[1-(t-k)/.3 for k in new if 0<=t-k<.3]); c.save(); c.translate(250,668); c.scale(1+.10*b,1+.10*b); txt(c,f'${v:,}',0,0,88,'2a1f6a'); c.restore(); [c.drawRoundRect(sk.Rect.MakeXYWH(90,740+j*74,320,52),20,20,fill('eef0fb')) for j in range(4)]; [c.drawRoundRect(sk.Rect.MakeXYWH(160,757+j*74,200-(j*31)%70,16),8,8,fill('c9cde8')) for j in range(4)]; [c.drawCircle(122,766+j*74,13,fill(k)) for j,k in enumerate(('ffb52e','7fb8ff','ff9fb8','9fe0b8'))]
    y=190+((scroll*.021)%1)*640; c.drawRoundRect(sk.Rect.MakeLTRB(1842,180,1868,1050),13,13,fill('d4d8ee')); c.drawRoundRect(sk.Rect.MakeXYWH(1842,y,26,120),13,13,fill('7f86c0'))
    if page is not None: c.drawCircle(1690,930,96,fill('1a1140',.25,blur=12)); c.drawCircle(1690,920,92,fill('ffc93f')); c.drawCircle(1690,920,92,stroke('ffffff',10)); txt(c,str(page),1690,958,106,'2a1f6a')
    if cur:
        x,y,pr=cur; c.save(); c.translate(x,y); c.scale(1-.15*pr,1-.15*pr); p=poly([(0,0),(0,62),(15,49),(26,74),(38,69),(27,44),(47,43)]); c.drawPath(p,stroke('ffffff',11)); c.drawPath(p,fill('1a1638')); c.restore(); (c.drawCircle(x,y,22+40*(1-pr),stroke('ffb52e',8,pr)) if pr>.02 else None)
def mbezel(c,z=1.):
    """monitor frame round the picture"""
    p=sk.Path(); p.addRect(sk.Rect.MakeLTRB(-600,-400,2520,1480)); q=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(0,0,1920,1080),26,26); p.addRRect(q); p.setFillType(sk.PathFillType.kEvenOdd); b=sk.Path(); b.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-52,-52,1972,1140),60,60)); b.addRRect(q); b.setFillType(sk.PathFillType.kEvenOdd); c.drawPath(b,stroke(INK,20)); c.drawPath(b,fill('fff4e2')); c.drawRRect(q,stroke(INK,10))
def monshot(s,ui,plate='bank_tcu',z=((0,.84,0,0),),blur=8):
    """screen of the bank monitor in the blurred hall. z: (t,zoom,cx,cy[,dur]) cx,cy offset in screen px"""
    from stage import Track as Tk
    s.plate(plate,blur=blur); k=Tk(tuple(z[0][1:4])); [k.key(s.T(q[0]),tuple(q[1:4]),q[4] if len(q)>4 else .5) for q in z[1:]]
    def f(c,t):
        zz,cx,cy=k.at(t); c.save(); c.translate(960,540); c.scale(zz,zz); c.translate(-960-cx,-540-cy); mbezel(c); c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(0,0,1920,1080),26,26),True); ui(c,t); c.drawPath(poly([(1300,0),(1640,0),(980,1080),(640,1080)]),fill('ffffff',.045)); c.restore(); R(c,760,1150,400,500,10,'e6d6bc',16) if 0 else None; c.restore()
    s.prop(f,'screen'); s.cam(0,.5,.5,1.2)
# ---------------------------------------------------------------- comments without words
def bars(c,x,y,ws,h=16,col='c3c8e4',gap=30): [c.drawRoundRect(sk.Rect.MakeXYWH(x,y+j*gap,w,h),h/2,h/2,fill(col)) for j,w in enumerate(ws)]
def cmt(c,x,y,w,h,who,k=1.,icon=None,col='ffffff',emo='happy',bg='ffc7d8',t=0,al=1.,tail=1):
    """comment card: avatar and icons. x,y = left middle; icon(c,t) is drawn at the middle of the free space, unit = card height 100"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); r=sk.Rect.MakeXYWH(0,-h/2,w,h); c.drawRoundRect(sk.Rect.MakeXYWH(5,-h/2+9,w,h),h*.34,h*.34,fill('1a1140',.28*al,blur=9)); c.drawRoundRect(r,h*.34,h*.34,fill(col,al)); avat(c,h*.52,0,h*.38,who,emo,bg); c.save(); c.translate(h*1.02+(w-h*1.16)/2,0); c.scale(h/100,h/100); icon(c,t) if icon else None; c.restore(); c.restore()
def ic_fake(j):
    """ways to say it is fake: crossed-out bill, crossed-out eye, scissors on film, laughing"""
    def f(c,t):
        if j%4==0: c.save(); c.scale(.22,.22); hund(c,.8); c.restore(); xi(c,26)
        elif j%4==1: eyei(c,-34,0,32,1.); c.save(); c.translate(40,0); xi(c,22); c.restore()
        elif j%4==2: [c.drawRoundRect(sk.Rect.MakeXYWH(-62,-22+q*20,w,11),5,5,fill('e0b8c4')) for q,w in enumerate((120,90,104))]; c.save(); c.translate(60,0); xi(c,16); c.restore()
        else: [(c.save(),c.translate(-48+q*48,0),xi(c,15),c.restore()) for q in range(3)]
    return f
def ic_tui(j):
    def f(c,t):
        if j%4==0: c.save(); c.translate(-50,0); c.scale(.58,.58); capi(c,1.,t); c.restore(); txt(c,'$$',46,20,52,'2f9f5f')
        elif j%4==1: c.save(); c.translate(-34,0); c.scale(.58,.58); capi(c,1.,t+1); c.restore(); PR.heart(c,30,'ff4a6a') if 0 else None; c.save(); c.translate(44,0); c.scale(.5,.5); piggy(c,.6,t); c.restore()
        elif j%4==2: txt(c,'$60,000',4,16,42,'e8385a')
        else: [(c.save(),c.translate(-50+q*50,0),c.scale(.42,.42),capi(c,1.,t+q),c.restore()) for q in range(3)]
    return f
def hearts(c,t,n=14,x=1700,y0=1000,seed=2,a=1.):
    for i in range(n):
        u=(t*.55+i*.137+seed*.07)%1.; X=x+70*math.sin(i*2.1+t*2.2)*(.4+u); Y=y0-720*u; c.save(); c.translate(X,Y); z=(.8+.5*math.sin(i*3.3)**2)*(1-.35*u); c.scale(z*2.1,z*2.1); PR.heart(c,13,('ff4a6a','ff8fb0','ffc93f','7fd0ff')[i%4]) if u<.93 else None; c.restore()
def liveui(s,v0=48213,v1=61350,cm=True,t0=0.,hx=1700,fl=None):
    """we look through the live stream: red light, viewers, hearts, comments on the left"""
    N=[7,12,22,31,5,14,3,28,17,9,25,8]
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(1920,210),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,210)],[sk.Color(20,10,50,110),sk.Color(20,10,50,0)]))); c.drawRoundRect(sk.Rect.MakeXYWH(70,52,120,76),38,38,fill('ff3048')); c.drawCircle(130,90,18,fill('ffffff',.6+.4*math.sin(t*6))); v=int(lerp(v0,v1,clamp((t+t0)/max(.5,s.dur+t0)))); c.drawRoundRect(sk.Rect.MakeXYWH(212,52,330,76),38,38,fill('1a1140',.55)); eyei(c,262,90,26,1.,'ffffff','2a1f6a',.12,0); txt(c,f'{v:,}',304,109,50,'ffffff',0.)
        hearts(c,t+t0,15,hx)
        if cm:
            for i in range(7):
                u=(t+t0)*1.5+i; j=int(u); 
                y=985-(i*1.0-0)*0-118*((t+t0)*1.5%1+i); al=clamp((y-430)/150); q=int((t+t0)*1.5)-i+40
                if al>0: z=clamp(((t+t0)*1.5%1)*4) if i==0 else 1.; cmt(c,70,y,330+(q*67)%130,96,f'c{N[q%12]}',z,(ic_tui(q//2) if q%2 else ic_fake(q//2)) if fl is None else fl(q),'ffffff','happy' if q%2 else 'suspicious',('ffc7d8','bfe6ff','ffe2a8','c9f0cf')[q%4],t,.94*al) 
    s.prop(f,'screen')
def otxt(c,s_,x,y,sz,col='ffd23f',al=.5,a=1.):
    """number with a dark outline"""
    f=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),sz); f.setSubpixel(True); w=f.measureText(s_); c.drawString(s_,x-w*al,y,f,stroke(INK,sz*.17,a)); c.drawString(s_,x-w*al,y,f,fill(col,a))
# ================================================================ PART 5
LOOKS['doc']=Look(h=1.14,hair='b4b8d0',hairhi='eef0ff',style='swoop',outfit='jacket',top='ffffff',inner='5fb8d0',sleeve='ffffff',pants='3a3f78',shoe='5a3420',stache=1,sw=21.5,ww=15.5,arm=25)
LOOKS['res']=Look(h=1.06,hair='2d2433',hairhi='6d5a80',style='bun',outfit='jacket',top='ffffff',inner='ff8f6a',sleeve='ffffff',pants='5b4a9e',shoe='ffffff',sw=20.5,ww=13.6,fem=1,lash=1,arm=24)
LOOKS['host']=Look(h=1.13,hair='f0b64a',hairhi='ffe2a0',style='swoop',outfit='jacket',top='3a3fb0',inner='ffffff',sleeve='3a3fb0',pants='2b2f63',shoe='2b2440',sw=22,ww=14.8,arm=25)
LOOKS['tumn']=Look(**{**LOOKS['tum'].__dict__,'outfit':'hoodie','top':'5fc0b0','inner':'ffffff','sleeve':'5fc0b0','cuff':None})   # training hoodie
def quad(s,P,W_,H_,fn,layer='back',t0=None,t1=None):
    """a flat picture W_ x H_ on four world points: top left, top right, bottom right, bottom left"""
    def f(c,t):
        q=[s.project(*p) for p in P]; m=sk.Matrix(); ok=m.setPolyToPoly([sk.Point(0,0),sk.Point(W_,0),sk.Point(W_,H_),sk.Point(0,H_)],[sk.Point(*p) for p in q])
        if ok is not False: c.save(); c.concat(m); c.clipRect(sk.Rect.MakeWH(W_,H_),sk.ClipOp.kIntersect,True); fn(c,t); c.restore()
    s.prop(f,layer,t0,t1)
def dark(s,k,col=(.27,.33,.74),layer='screen'):
    """night: everything is multiplied towards blue. k(t) 0..1"""
    def f(c,t):
        a=k(t) if callable(k) else k
        W_,H_=(1920,1080) if layer=='screen' else (PW,PH)
        if a>.003: c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Color4f=sk.Color4f(*[lerp(1,v,a) for v in col],1),BlendMode=sk.BlendMode.kMultiply)); c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Color4f=sk.Color4f(.05,.06,.20,.22*a),BlendMode=sk.BlendMode.kPlus)); c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Shader=sk.GradientShader.MakeRadial((W_/2,H_/2),W_*.615,[sk.Color(10,8,50,0),sk.Color(10,8,50,0),sk.Color(10,8,50,int(150*a))],[0,.5,1])))
    s.prop(f,layer)
def nvis(s,clock='3:14',t0=None,t1=None,rec=True):
    """infrared picture: green, grain lines, REC light, clock"""
    def f(c,t):
        W=sk.Rect.MakeWH(1920,1080); c.drawRect(W,sk.Paint(Color4f=sk.Color4f(.20,.95,.50,1),BlendMode=sk.BlendMode.kColor)); c.drawRect(W,sk.Paint(Color4f=sk.Color4f(.52,.80,.60,1),BlendMode=sk.BlendMode.kMultiply)); c.drawRect(W,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[sk.Color(0,20,10,0),sk.Color(0,20,10,0),sk.Color(0,20,12,235)],[0,.50,1])))
        [c.drawRect(sk.Rect.MakeXYWH(0,y,1920,2),fill('00200f',.20)) for y in range(0,1080,6)]; y=(t*240)%1300-120; c.drawRect(sk.Rect.MakeXYWH(0,y,1920,90),sk.Paint(Color4f=sk.Color4f(.3,1,.6,.05),BlendMode=sk.BlendMode.kPlus))
        if rec:
            for x,y,a,b in((90,80,1,1),(1830,80,-1,1),(90,1000,1,-1),(1830,1000,-1,-1)): c.drawPath(poly([(x,y+70*b),(x,y),(x+90*a,y)],False),stroke('d8ffe6',9,.95))
            if int(t*2)%2==0: c.drawCircle(170,160,22,fill('ff3048'))
            if clock: txt(c,clock,1770,190,92,'d8ffe6',1.)
    s.prop(f,'screen',t0,t1)
def ncam(c,t=0,H=118,face=-1,red=True,s=1.):
    """night camera on a tripod, side view, cm, foot at (0,0). face -1 = lens to the left"""
    c.save(); c.scale(-face*s if face>0 else s,s)
    if face>0: c.scale(1,1)
    for x in(-26,24,4): l=limb([(0,-H+14),(x*.55,-H*.45),(x,0)],[3.2,2.6,2.0]); c.drawPath(l,stroke(INK,2.6)); c.drawPath(l,fill('5a6296'))
    R(c,-5,-H+2,10,14,3,'3c4184',2.2); R(c,-17,-H-20,36,24,6,'2f3566',2.6); c.drawRoundRect(sk.Rect.MakeXYWH(-13,-H-17,26,6),3,3,fill('5f68b0')); R(c,-30,-H-16,15,17,3,'20244e',2.4); c.drawOval(sk.Rect.MakeLTRB(-34,-H-15,-27,-H-1),stroke(INK,2)); c.drawOval(sk.Rect.MakeLTRB(-34,-H-15,-27,-H-1),fill('7fd0ff')); R(c,-8,-H-28,20,9,3,'3c4184',2.2)
    if red: c.drawCircle(13,-H-9,2.6,fill('ff3048',.5+.5*math.sin(t*6))); c.drawCircle(13,-H-9,7,fill('ff3048',.25*(.5+.5*math.sin(t*6)),blur=3))
    c.restore()
def ncamf(c,t,s=1.,ir=1.):
    """the same camera from the front, close: 400 px wide"""
    c.save(); c.scale(s,s); [(c.drawPath(l,stroke(INK,14)),c.drawPath(l,fill('5a6296'))) for l in(limb([(0,150),(x,520)],[24,18]) for x in(-210,0,210))]; R(c,-40,120,80,70,14,'3c4184',10); R(c,-210,-150,420,300,54,'2f3566',13); c.drawRoundRect(sk.Rect.MakeXYWH(-176,-126,200,34),17,17,fill('5f68b0')); R(c,-70,-206,140,64,16,'3c4184',10)
    c.drawCircle(0,6,118,fill(INK)); c.drawCircle(0,6,106,fill('20244e'))
    for i in range(14): a=i*math.tau/14; x,y=88*math.cos(a),6+88*math.sin(a); c.drawCircle(x,y,17,fill('ff3050',.5*ir,blur=9)); c.drawCircle(x,y,9,fill(mix('6a2040','ff7a8a',ir)))
    c.drawCircle(0,6,66,fill('11143a')); c.drawCircle(0,6,66,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeRadial((-16,-14),80,[sk.Color(140,190,255),sk.Color(50,70,190),sk.Color(18,20,70)],[0,.45,1]))); c.drawCircle(0,6,30,fill('0c0e2c')); c.drawCircle(-22,-20,15,fill('ffffff',.9)); c.drawCircle(20,30,7,fill('ffffff',.5)); c.drawCircle(164,-104,15,fill('ff3048',.4+.6*(math.sin(t*6)>0))); c.restore()
def zzz(s,src,t0=0,layer='front',n=3,col='ffffff'):
    """little moons of sleep: three z drawn as zigzags"""
    def f(c,t):
        for i in range(n):
            u=((t-t0)*.45+i/n)%1.; x,y=src(t)[:2]; X=x+60*u+24*math.sin(u*6+i); Y=y-190*u; k=14+26*u; a=math.sin(u*math.pi); p=poly([(X-k,Y-k),(X+k,Y-k),(X-k,Y+k),(X+k,Y+k)],False); c.drawPath(p,stroke(INK,k*.62,a)); c.drawPath(p,stroke(col,k*.34,a))
    s.prop(f,layer)
def sleepy(s,plate,rot=-86,yaw=26,C=(-1.16,2.62,.62),**k):
    """fast asleep on the pillow"""
    s.plate(plate); y=abed(s,C=C,rot=rot,yaw=yaw,emo='sleepclosed',look=(0,0)); d=dict(R=(7,-34,14,'relax',0),L=(4,-20,20,'relax',0),hroll=-4,mopen=.06); d.update(k); y.do(-1,dur=.01,**d); y.blinks=[]; y.wob(0,s.dur+1,'bob',.7,.32); return y
def remlid(s,y,t0,t1,hz=6.5):
    """eyelids that flutter in sleep: short slits of an open eye, mostly shut"""
    y.do(t0-.02,dur=.02,emo='tired',lid=.42,look=(.2,.25)); k=t0
    while k<t1: y.blink(k,'RL',.035,.55/hz,.04); k+=1/hz
def pancs(c,s=1.,t=0,n=5):
    """a tall stack of pancakes on a plate, about 300 px wide, foot at 0"""
    c.save(); c.scale(s,s); e=sk.Rect.MakeLTRB(-190,-34,190,26); c.drawOval(e,stroke(INK,12)); c.drawOval(e,fill('ffffff')); c.drawOval(sk.Rect.MakeLTRB(-150,-28,150,12),fill('d6dcf4'))
    for i in range(n): y=-20-34*i; x=5*math.sin(i*2.3); r=sk.Rect.MakeLTRB(-132+x,y-42,132+x,y+14); c.drawRoundRect(r,60,26,stroke(INK,11)); c.drawRoundRect(r,60,26,fill('f4c27a')); c.drawRoundRect(sk.Rect.MakeLTRB(-132+x,y-42,132+x,y-12),60,16,fill('d98a3a'))
    y=-20-34*(n-1)-34; top=sk.Rect.MakeLTRB(-124,y-26,124,y+14); c.drawOval(top,fill('e29a48')); p=spline([(-100,y-6),(-40,y-20),(60,y-16),(104,y-2),(112,y+44),(88,y+50),(78,y+14),(40,y+22),(34,y+86),(8,y+90),(0,y+24),(-44,y+18),(-56,y+58),(-80,y+56),(-84,y+12)],True,.17); c.drawPath(p,stroke('7a3412',7)); c.drawPath(p,fill('b85a1c')); c.drawPath(spline([(-70,y-4),(-20,y-12),(50,y-8)],False),stroke('f0a050',6,.9))
    R(c,-34,y-36,62,30,8,'fff0a0',8); c.drawRoundRect(sk.Rect.MakeXYWH(-28,y-32,40,10),5,5,fill('fffbd8')); [(c.drawCircle(x,y+q,15,stroke(INK,8)),c.drawCircle(x,y+q,15,fill(k)),c.drawCircle(x-4,y+q-5,4,fill('ffffff',.8))) for x,q,k in((64,-22,'4a62d8'),(-72,-20,'ff4a5f'),(88,-4,'ff4a5f'))]; c.restore()
def eegs(c,t,W_=660,H_=420,act=1.,lid=0.):
    """sleep monitor: brain waves, blinks as spikes"""
    c.drawRect(sk.Rect.MakeWH(W_,H_),fill('101640')); [c.drawPath(poly([(0,y),(W_,y)],False),stroke('2a3478',2)) for y in range(40,H_,52)]; [c.drawPath(poly([(x,0),(x,H_)],False),stroke('2a3478',2)) for x in range(40,W_,66)]
    for j,(col,y0,am,fq) in enumerate((('7fffb0',80,20,9),('ffd25a',180,26,5),('7fd0ff',290,16,14))):
        P=[]
        for i in range(0,67): x=i*10; u=x/66.-t*3.2+j; v=math.sin(u*fq*.9)*.5+math.sin(u*fq*2.3+1)*.35; sp=max(0,math.sin(u*2.2*(1+act)))**14; P.append((x,y0-am*v-(58 if j==0 else 30)*sp*act))
        c.drawPath(poly(P,False),stroke(col,7,.35)); c.drawPath(poly(P,False),stroke(col,4))
    c.drawRoundRect(sk.Rect.MakeXYWH(18,350,W_-36,50),14,14,fill('1c2460')); eyei(c,62,375,26,1-.9*(math.sin(t*9)>.2)*act,'ffffff','3a2f8a',.12,0)
def sensors(s,a,wires=True,k=(-9,-9),to=(300,-420),layer='front',only=(1,1)):
    """two tiny pads over her eyebrows with thin wires. k = moments they are stuck on"""
    def f(c,t):
        for i,g in enumerate((-1,1)):
            if not only[i] or t<k[i]: continue
            b=a.bone('head',t,(g*9.5,13.5,21.5)); x,y=b[1:3]; p=a.bone('head',t,(0,0,0)); q=a.bone('head',t,(10,0,0)); r=max(4,math.hypot(a.bone('head',t,(0,10,0))[1]-p[1],a.bone('head',t,(0,10,0))[2]-p[2])*.26)*(1+.5*max(0,1-(t-k[i])/.15))
            if wires: w=spline([(x,y),(x+g*r*2+to[0]*.2,y-r*6),(x+to[0]*.6,y+to[1]*.62+20*math.sin(t*1.3+g)),(x+to[0],y+to[1]+g*16)],False); c.drawPath(w,stroke(INK,r*.62)); c.drawPath(w,stroke(('ff6b5a','3fb8ff')[i],r*.34))
            c.drawCircle(x,y,r,stroke(INK,r*.45)); c.drawCircle(x,y,r,fill('ffffff')); c.drawCircle(x,y,r*.5,fill(('ff6b5a','3fb8ff')[i])); c.drawCircle(x-r*.3,y-r*.35,r*.2,fill('ffffff',.9))
    s.prop(f,layer)
def pulse(t,hz=1.15): return .5-.5*math.cos(t*math.tau*hz)
def lamplight(s,hz=1.15,t0=0,a=.5,at=(-1.30,2.56,1.72),to=(-1.55,2.6,.72),layer='front'):
    """soft cone of the pulsing lamp"""
    def f(c,t):
        v=pulse(t-t0,hz)*smooth((t-t0)/.4) if t>t0 else 0
        if v<.01: return
        x,y=s.project(*at); X,Y=s.project(*to); m=s.ppm(*at); w=.26*m; W_=.60*m; c.drawPath(poly([(x-w,y),(x+w,y),(X+W_,Y+.1*m),(X-W_,Y+.1*m)]),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,26),Shader=sk.GradientShader.MakeLinear([(x,y),(X,Y)],[sk.Color(255,232,160,int(215*a*v)),sk.Color(255,220,150,int(60*a*v))]))); shine(c,x,y,.5*m,.6*v); shine(c,X,Y-.1*m,.62*m,.5*a*v)
    s.prop(f,layer)
def folderp(c,t=0,s=1.):
    """the mortgage folder: a house and a dollar, 46 x 32 cm"""
    c.save(); c.scale(s,s); c.drawRoundRect(sk.Rect.MakeXYWH(-22,-14,46,32),2,2,fill('1a1040',.35,blur=1.6)); R(c,-23,-19,17,8,2,'f0b04a',1.1); R(c,-23,-16,46,32,2,'f0b04a',1.1); R(c,-20,-17.5,41,30,1,'ffffff',.7); R(c,-23,-13.5,46,29.5,2,'ffca62',1.1)
    c.drawPath(poly([(-9,0),(-9,11),(9,11),(9,0)]),stroke(INK,2)); c.drawPath(poly([(-9,0),(-9,11),(9,11),(9,0)]),fill('fff6e6')); p=poly([(-12.5,1),(0,-10),(12.5,1)]); c.drawPath(p,stroke(INK,2)); c.drawPath(p,fill('e2574c')); R(c,-2.4,4,4.8,7,.6,'3f8a94',.9); R(c,4.2,2.8,3,3,.4,'8fd0f4',.7); R(c,-7.2,2.8,3,3,.4,'8fd0f4',.7); bars(c,-19,-10,(7,5),1.1,'c98a2a',2.2); c.restore()
def dropb(c,s=1.,rot=0.,lab=0,empty=1):
    """one bottle of eye drops, 11 x 30 units, foot at 0. bowling-pin proportions"""
    c.save(); c.rotate(rot); c.scale(s,s); p=spline([(-4.9,0),(-5.3,-8),(-4.6,-14.5),(-2.5,-18.5),(2.5,-18.5),(4.6,-14.5),(5.3,-8),(4.9,0)],True,.14); c.drawPath(p,stroke(INK,1.7)); c.drawPath(p,fill('f6fbff')); c.drawPath(spline([(3.2,-15),(4.1,-8),(3.8,-1)],False),stroke('c3d0ee',1.5))
    col=('3f8fe8','35b6a0','ff7f5c')[lab%3]; c.save(); c.clipPath(p,True); c.drawRect(sk.Rect.MakeLTRB(-6,-12.4,6,-2.6),fill(col)); c.drawRect(sk.Rect.MakeLTRB(-6,-12.4,6,-11.5),fill('ffffff',.8)); c.restore(); eyei(c,0,-7.4,3.6,1.,'ffffff','2a1f6a',.16,0); R(c,-2.9,-21.2,5.8,3.4,.8,col,1.2); q=poly([(-1.9,-21),(1.9,-21),(.9,-26),(-.9,-26)]); c.drawPath(q,stroke(INK,1.5)); c.drawPath(q,fill('ffffff')); c.restore()
def sprayb(s=1.,press=lambda t:0.):
    def f(c,a=None,h=None,ang=0):
        c.save(); c.scale(s,s); p=spline([(-6,10),(-6.4,-2),(-3,-9),(3,-9),(6.4,-2),(6,10)],True,.14); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('bfe8ff')); c.save(); c.clipPath(p,True); c.drawRect(sk.Rect.MakeLTRB(-8,-1,8,12),fill('5fb8ff')); c.restore(); c.drawPath(spline([(-3.8,-4),(-4.2,2),(-3.8,7)],False),stroke('ffffff',1.5)); R(c,-3.2,-13,6.4,5,1,'ffffff',1.8); R(c,-4.5,-18.5,12.5,6,1.6,'ff7f5c',2.); c.drawPath(spline([(4,-13),(6.6,-10),(5.4,-6.6)],False),stroke(INK,3.2)); c.drawPath(spline([(4,-13),(6.6,-10),(5.4,-6.6)],False),stroke('ff7f5c',1.6)); c.restore()
    return f
def mist(s,src,dst,t0,t1,n=46,layer='front',seed=3,w=90,r=13):
    """fine cold spray"""
    q=random.Random(seed); D=[(q.random(),q.uniform(-1,1),q.uniform(.5,1.2),q.uniform(.35,1)) for _ in range(n)]
    def f(c,t):
        for a,b,z,v in D:
            k=t0+(t1-t0)*a; u=(t-k)/(.42+.2*z)
            if 0<u<1: p,g=src(t),dst(t); x=lerp(p[0],g[0],1-(1-u)**1.7)+b*w*u; y=lerp(p[1],g[1],1-(1-u)**1.7)+b*w*.9*u*math.sin(a*60)+40*u*u; c.drawCircle(x,y,r*z*(.5+.9*u),fill('e6f8ff',.55*(1-u),blur=3)); c.drawCircle(x,y,r*.24*z,fill('ffffff',.95*(1-u)))
    s.prop(f,layer)
def seg7(c,s_,x,y,h,col='ff4a3c',al=.5,off='3a1830',glow=1.):
    """LED digits, h tall, y = top"""
    M={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}; w=h*.54; g=h*.17; th=h*.115; W_=sum((w if ch not in':.' else h*.16)+g for ch in s_)-g; X=x-W_*al
    for ch in s_:
        if ch==':': [(c.drawCircle(X+h*.08,y+h*q,th*.72,fill(col,.5*glow,blur=h*.05)),c.drawCircle(X+h*.08,y+h*q,th*.62,fill(col))) for q in(.30,.70)]; X+=h*.16+g; continue
        if ch=='.': c.drawCircle(X+h*.08,y+h*.97,th*.95,fill(col,.5*glow,blur=h*.05)); c.drawCircle(X+h*.08,y+h*.97,th*.85,fill(col)); X+=h*.16+g; continue
        m=th*.55; S=dict(a=((X+m,y),(X+w-m,y)),b=((X+w,y+m),(X+w,y+h/2-m)),c=((X+w,y+h/2+m),(X+w,y+h-m)),d=((X+m,y+h),(X+w-m,y+h)),e=((X,y+h/2+m),(X,y+h-m)),f=((X,y+m),(X,y+h/2-m)),g=((X+m,y+h/2),(X+w-m,y+h/2)))
        for k,(p,q) in S.items():
            on=k in M[ch]; P_=sk.Paint(AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=th*.86,StrokeCap=sk.Paint.kRound_Cap,Color4f=fill(col if on else off).getColor4f())
            if on and glow: c.drawLine(*p,*q,stroke(col,th*1.5,.35*glow))
            c.drawLine(*p,*q,P_)
        X+=w+g
    return W_
def ledscr(c,t,W_=880,H_=570,s_='10:00',col='ff4a3c',beat=0.,pic=None,off='3a1830'):
    """the towering screen: live eye above, countdown below"""
    c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,H_)],[hexc('1b1f66').toColor(),hexc('0c0e36').toColor()])))
    if pic: pic(c,t)
    seg7(c,s_,W_/2,H_*.27 if not pic else H_*.58,H_*.46*(1+.03*beat) if not pic else H_*.32,col,off=off); [c.drawRect(sk.Rect.MakeXYWH(0,y,W_,1.6),fill('05071c',.30)) for y in range(0,int(H_),7)]; [c.drawCircle(W_/2+(i-2)*46,H_*.90,11,fill(('ff4a3c','ffc93f')[(i+int(t*3))%2])) for i in range(5)] if not pic else None
SCR5=((-4.4,13.29,9.35),(4.4,13.29,9.35),(4.4,13.29,3.65),(-4.4,13.29,3.65))
def bigscr(s,fn,layer='back'): quad(s,SCR5,880,570,fn,layer)
def mob(s,box,n,yaw=180,emo='happy',pose=('cheer','up','rest','rest','rest','upR'),seed=1,hop=.05,layer='mid',skip=None,nu=26,phones=.3,sc=1.):
    """a packed crowd in the box x0,x1,y0,y1. yaw 180 = we see their backs"""
    q=random.Random(seed); D=[]
    while len(D)<n:
        X,Y=q.uniform(box[0],box[1]),q.uniform(box[2],box[3])
        if skip and skip(X,Y): n-=1; continue
        D.append((Y,X,q.randrange(1,nu),q.uniform(0,6),q.random(),q.uniform(.94,1.06)))
    D.sort(reverse=bool(yaw))
    def f(c,t):
        for Y,X,sd,ph,ph2,k in D:
            x,y=s.project(X,Y,0); p=s.ppm(X,Y,0)*k*sc; po=pose[sd%len(pose)]
            if x<-p or x>PW+p or y>PH+p*2.4: continue
            h=hop*abs(math.sin(t*(4.2+.6*ph2)+ph)); person(c,x,y,p,sd,po,emo if isinstance(emo,str) else emo[sd%len(emo)],yaw,hop=h)
            if ph2<phones and p>26: a,b=x+(.34 if yaw else -.34)*p,y-h*p-p*1.52; c.save(); c.translate(a,b); c.rotate(6*math.sin(t*2+ph)); z=p/300; R(c,-26*z,-46*z,52*z,92*z,9*z,'2b2f63',4*z); c.drawRoundRect(sk.Rect.MakeXYWH(-21*z,-40*z,42*z,80*z),6*z,6*z,fill('cfe6ff')); c.restore()
    s.prop(f,layer); return D
def tvcam(c,s=1.,face=1,t=0):
    """shoulder camera, cm, grip at 0. lens to the right (face 1)"""
    c.save(); c.scale(s*face,s); R(c,-22,-22,40,20,4,'2f3566',2.4); R(c,16,-20,15,15,3,'20244e',2.4); c.drawOval(sk.Rect.MakeLTRB(28,-19,34,-6),stroke(INK,2)); c.drawOval(sk.Rect.MakeLTRB(28,-19,34,-6),fill('7fd0ff')); R(c,-10,-30,22,9,3,'3c4184',2.2); R(c,-27,-16,8,10,2,'3c4184',2.); c.drawCircle(-4,-12,3,fill('ff3048',.5+.5*math.sin(t*6))); R(c,-16,-4,12,5,2,'5a6296',2.); c.restore()
def micp(col='ff5a4a'):
    def f(c,a=None,h=None,ang=0): R(c,-1.8,-8,3.6,18,1.4,'2f3566',2.2); R(c,-4,-13,8,6,1.2,col,2.); c.drawCircle(0,-17,4.8,stroke(INK,2.6)); c.drawCircle(0,-17,4.8,fill('3c4184')); c.drawCircle(-1.5,-18.6,1.5,fill('8a94d8'))
    return f
def checkd(c,t=0,s=1.,amt='$150,000'):
    """the giant check, 900 x 400"""
    c.save(); c.scale(s,s); R(c,-450,-200,900,400,26,'dff5e4',14); c.drawRoundRect(sk.Rect.MakeXYWH(-424,-174,848,348),16,16,stroke('7fc89a',6)); [c.drawPath(spline([(-420+x*60,-172),(-380+x*60,0),(-420+x*60,172)],False),stroke('c4ecd0',5)) for x in range(15)]; txt(c,amt,0,46,132,'1f7a4a'); R(c,-400,-150,150,60,12,'ffffff',5); coinic(c,-366,-120,22); bars(c,-334,-130,(66,44),8,'b9d8c4',16); eyei(c,330,-114,44,1.,'ffffff','1f7a4a',.12); bars(c,-390,116,(260,190),12,'8fc8a4',24); c.drawPath(spline([(150,140),(190,96),(214,148),(250,104),(276,146),(330,110),(380,136)],False),stroke('2a1f6a',8)); c.restore()
def scr_call(t0=0.,who='host',ans=None):
    """incoming call: his face in pulsing rings, red and green buttons"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc('5a3fb8').toColor(),hexc('1c1650').toColor()]))); [c.drawCircle(0,-130,112+90*(((t*1.1)+i/3)%1),stroke('ffffff',7,.6*(1-((t*1.1)+i/3)%1))) for i in range(3)]; avat(c,0,-130,108,who,'grin','ffd28a'); bars(c,-90,36,(180,),16,'ffffff'); bars(c,-60,68,(120,),12,'b8acf0'); PR.sparkle(c,92,-206,34+6*math.sin(t*9),1,'ffe08a')
        for x,k,r in((-98,'ff4a5f',135),(98,'35c070',0)): j=7*math.sin(t*26)*(x>0); c.drawCircle(x+j*.5,232,56,fill(k)); c.save(); c.translate(x+j,232); c.rotate(r); q=spline([(-24,-16),(-10,-26),(-4,-10),(-10,-2),(4,12),(12,6),(26,12),(18,26),(-8,16),(-20,2)],True,.16); c.drawPath(q,fill('ffffff')); c.restore()
    return f
def callui(s,who='host',emo='grin',t0=0.):
    """a round picture of the caller in the corner of the picture"""
    pass
def phside(s=1.):
    """the phone seen on edge, pressed to an ear"""
    def f(c,a=None,h=None,ang=0): c.save(); c.scale(s,s); c.rotate(8); R(c,-4.6,-17,9.2,32,3.6,'2b2f63',2.4); c.drawRoundRect(sk.Rect.MakeXYWH(-2.2,-14,2.6,26),1.2,1.2,fill('7f8ae0')); c.restore()
    return f
def ear(a,t=-1,side='L',d=.01,press=0.):
    """phone at the ear"""
    g=-1 if side=='R' else 1; X=31 if side=='L' else 24; a.hold(t,side,phside(.80)); a.touch(t,side,lambda u:a.bone('head',u,(g*(X-press),-6,6)),d,'grip')
# ================================================================ PART 6
LOOKS['tumb']=Look(**{**LOOKS['tum'].__dict__,'blu':1})
LOOKS['kidb']=Look(h=.72,head=27,hair='d9762c',hairhi='ffb060',style='messy',outfit='tee',top='ffc93f',inner='ffc93f',pants='3f6fd8',shoe='ff5d73',sw=20,ww=15,arm=21.5,leg=42,torso=38)
LOOKS['nmom']=Look(h=1.07,hair='7a3a22',hairhi='b8663f',style='bun',outfit='sweater',top='4fae8a',inner='ffffff',sleeve='4fae8a',pants='5b4a7e',shoe='6b3a5a',sw=21,ww=15.5,fem=1,lash=1,arm=24)
def host(s,at,**k): d=dict(emo='grin',speaker='HOST'); d.update(k); return s.actor('host',at,**d)
def el(s,fn,col='5affc8',pic=None,red=None,dots=1):
    """the towering screen: time already survived. fn(t) -> text. red(t) -> text or None: big red number instead"""
    def f(c,t):
        q=red(t) if red else None
        if q: 
            n,u=q; c.drawRect(sk.Rect.MakeWH(880,570),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,570)],[hexc('7a1030').toColor(),hexc('2c0820').toColor()]))); z=1+.35*max(0,1-u/.18); c.save(); c.translate(440,285); c.scale(z,z); seg7(c,n,0,-165,330,'ffe08a',off='6a1430'); c.restore(); [c.drawRect(sk.Rect.MakeXYWH(0,y,880,1.6),fill('05071c',.30)) for y in range(0,570,7)]; return
        ledscr(c,t,880,570,fn(t),col,0,pic,'17344a')
    bigscr(s,f)
def mmss(v): v=int(v+1e-6); return f'{v//60:02d}:{v%60:02d}'
def stage3(s,ye='determined',ne='nervous',he=None,hx=1.75,order=-1,**k):
    """you, Nadia (left) and the host (right) on the stage"""
    y=s.actor('tum',(0,10.3,1.0),yaw=0,emo=ye,order=order,cast='tumz',**k); n=nad(s,(-1.5,10.5,1.0),yaw=10,emo=ne,order=order-1) if ne else None; h=host(s,(hx,10.1,1.0),yaw=-24,emo=he,order=order-1) if he else None; y.blinks=[]; y.do(-1,dur=.01,eye=1.15,look=(0,.08)); return y,n,h
def ladyb(c,t,s=1.,fly=0.,legs=1.,bored=0.,look=(0,0)):
    """a ladybug seen from the front / above, about 44 units wide, feet at y=0. fly 0..1 opens the wing cases"""
    c.save(); c.scale(s,s)
    if fly>.02:
        for sg in(-1,1):
            f=math.sin(t*95+sg)*16; c.save(); c.translate(sg*6,-22); c.rotate(sg*(38+f)*fly); c.drawOval(sk.Rect.MakeLTRB(-7 if sg>0 else -39,-13,39 if sg>0 else 7,7),stroke(INK,2)); c.drawOval(sk.Rect.MakeLTRB(-7 if sg>0 else -39,-13,39 if sg>0 else 7,7),fill('e6f6ff',.72)); c.restore()
    for sg in(-1,1):
        for k,x in enumerate((9,16,21)): w=2.2*math.sin(t*9+k*2+sg)*legs; c.drawPath(spline([(sg*x*.7,-9),(sg*(x+3),-7),(sg*(x+5),0+w*.5)],False),stroke(INK,3.4))
    for sg in(-1,1):
        c.save(); c.translate(0,-26); c.rotate(sg*44*fly); p=spline([(0,-9),(sg*13,-7),(sg*22,7),(sg*19,19),(sg*6,22),(0,21)],True,.16); c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill('ff3b30')); c.save(); c.clipPath(p,True); c.drawCircle(sg*16,14,17,stroke('b8152a',9,.5)); [c.drawCircle(sg*a,b,r,fill('241a3a')) for a,b,r in((7,0,3.1),(15,6,3.3),(7,12,3.3))]; c.drawOval(sk.Rect.MakeLTRB(sg*11-4,-5,sg*11+4,-1),fill('ffffff',.8)); c.restore(); c.restore()
    c.save(); c.translate(look[0]*3,-31+look[1]*2); c.rotate(10*bored*math.sin(t*1.3)); [c.drawPath(spline([(sg*5,-8),(sg*9,-16),(sg*13,-18+1.5*math.sin(t*7+sg))],False),stroke(INK,2.6)) or c.drawCircle(sg*13,-18+1.5*math.sin(t*7+sg),2.6,fill(INK)) for sg in(-1,1)]; c.drawOval(sk.Rect.MakeLTRB(-13,-10,13,9),stroke(INK,4)); c.drawOval(sk.Rect.MakeLTRB(-13,-10,13,9),fill('2c2148'))
    for sg in(-1,1):
        c.drawCircle(sg*5.6,-2,4.9,fill('ffffff')); c.drawCircle(sg*5.6+look[0]*1.8,-1.4+look[1]*1.6,2.5,fill('16123a')); c.drawCircle(sg*5.6+look[0]*1.8-.8,-2.4+look[1]*1.6,.9,fill('ffffff'))
        if bored>.05: c.save(); c.clipRect(sk.Rect.MakeLTRB(sg*5.6-6,-8,sg*5.6+6,-7+5.6*bored)); c.drawCircle(sg*5.6,-2,5.3,fill('4a3a6a')); c.restore()
    c.restore(); c.restore()
def chkhold(s,h,at=lambda t:(0,0,0),k=1.,tilt=lambda t:0.,layer='mid',amt='$150,000',w=1.5):
    """the giant check carried in front of a person; both hands on its edges. at(t) -> offset (right, up, fwd) in body cm"""
    def ctr(t): a,b,d=at(t); p=h.bone('chest',t,(0,-4+b,26+d)); return p[1]+a*h.look.h*s.ppm(*h.pos.at(t))/100,p[2],p[3] if len(p)>3 else 0
    def z(t): return s.ppm(*h.pos.at(t))*w*k/900
    def f(c,t):
        x,y=ctr(t)[:2]; c.save(); c.translate(x,y); c.rotate(tilt(t)); checkd(c,t,z(t),amt); q=z(t)
        for sx in(-1,1):
            for j,yy in enumerate((-60,0,60)): g=limb([(sx*478*q,yy*q+22*q),(sx*446*q,yy*q),(sx*398*q,yy*q+5*q)],[36*q,36*q,30*q]); c.drawPath(g,stroke(INK,13*q)); c.drawPath(g,fill('ffffff'))
        c.restore()
    s.prop(f,layer)
    for hd,sx in(('R',-1),('L',1)): h.touch(-1,hd,(lambda sx:lambda t:('px',ctr(t)[0]+sx*math.cos(math.radians(tilt(t)))*462*z(t),ctr(t)[1]+sx*math.sin(math.radians(tilt(t)))*462*z(t)+12*z(t),24))(sx),.01,'grip')
    return ctr,z
def dustgust(s,y0,y1,t0,t1,n=46,seed=3,layer='front',sp=1.,x0=None,x1=None,col=('d8b48a','f0d6b0','b8906a'),stuff=True,rise=0):
    """a breeze from left to right (plate px) with dust, a few leaves and a paper cup sleeve"""
    q=random.Random(seed); A=-200 if x0 is None else x0; B=PW+200 if x1 is None else x1
    D=[(q.uniform(0,1),q.uniform(y0,y1),q.uniform(.7,1.4),q.uniform(5,17),q.choice(col),q.uniform(0,6)) for _ in range(n)]; S=[(q.uniform(0,1),q.uniform(y0,y1),q.uniform(.6,.9),q.uniform(0,6)) for _ in range(7)]; Lf=[(q.uniform(0,.8),q.uniform(y0,y1),q.uniform(.8,1.1),q.uniform(13,22),q.choice(('e8703a','f2b33d','8fb84a')),q.uniform(0,6)) for _ in range(6 if stuff else 0)]
    def f(c,t):
        if not t0<t<t1: return
        al=min(1,(t-t0)/.2,(t1-t)/.25)
        for ph,yy,v,w in S:
            u=((t-t0)*v*1.1*sp+ph)%1.3-.15; P=[(lerp(A,B,clamp(u-.30*(1-i/10),-.1,1.1)),yy+34*math.sin((u-.03*(10-i))*8+w)) for i in range(11)]; c.drawPath(spline(P,False),stroke('fff4e0',9,.42*al)); c.drawPath(spline(P,False),stroke('ffffff',3,.75*al))
        for ph,yy,v,r,k,w in D: u=((t-t0)*v*1.3*sp+ph)%1.15-.07; x=lerp(A,B,u); c.drawCircle(x,yy+26*math.sin(u*11+w)-rise*u,r*3.2,fill(k,.16*al)); c.drawCircle(x,yy+26*math.sin(u*11+w)-rise*u,r,fill(k,.85*al))
        for ph,yy,v,r,k,w in Lf: u=((t-t0)*v*sp+ph)%1.2-.1; c.save(); c.translate(lerp(A,B,u),yy+60*math.sin(u*9+w)); c.rotate(math.degrees(w+t*7)); c.scale(1,.35+.65*abs(math.cos(t*6+w))); leafp(c,r/3.6,k); c.restore()
    s.prop(f,layer)
def confblast(s,p0,p1,t0,dur=1.2,n=90,seed=5,layer='front',w=260,z=1.,stop=None):
    """confetti and wind blasted from p0 to p1 and past it (plate px). stop: time at which everything hangs in the air"""
    q=random.Random(seed); D=[(q.uniform(0,.55),q.uniform(-1,1),q.uniform(.8,1.5),q.uniform(8,20)*z,q.uniform(0,6),q.uniform(6,13),q.choice(('ffd23f','ff6f61','35b56c','5fb8ff','ffffff','b58cff','e8ecf8'))) for _ in range(n)]; dx,dy=p1[0]-p0[0],p1[1]-p0[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    def f(c,t):
        tt=t
        if stop is not None and t>stop: tt=stop+(t-stop)*.05
        u0=(tt-t0)/dur
        if u0<=0 or u0>2.1: return
        for i in range(9):
            u=u0*1.5-i*.07; P=[]
            for j in range(10): k=clamp(u-.4*(1-j/9),0,1.5); o=w*(((i*37)%20)/10-1)*(.25+.8*k)+16*math.sin(k*9+i); P.append((p0[0]+dx*k-uy*o,p0[1]+dy*k+ux*o))
            if 0<u<1.9: c.drawPath(spline(P,False),stroke('ffffff',10*z,.35)); c.drawPath(spline(P,False),stroke('dff2ff',4*z,.8))
        for ph,o,v,r,a,wz,col in D:
            k=(u0-ph*.5)*v*1.35
            if k<=0 or k>1.9: continue
            s_=w*o*(.2+.9*k); x,y=p0[0]+dx*k-uy*s_,p0[1]+dy*k+ux*s_+40*k*k; c.save(); c.translate(x,y); c.rotate(math.degrees(a+wz*tt)); c.scale(1,.25+.75*abs(math.cos(a+wz*tt*1.3))); c.drawRect(sk.Rect.MakeLTRB(-r,-r*.6,r,r*.6),stroke(INK,2.5*z)); c.drawRect(sk.Rect.MakeLTRB(-r,-r*.6,r,r*.6),fill(col)); c.restore()
    s.prop(f,layer)
def sbal(c,t,r=100,tie=True,str_=None):
    """silver helium balloon (star), r in px, centre origin; str_ = points of the string below"""
    if str_: c.drawPath(spline(str_,False),stroke(INK,r*.07)); c.drawPath(spline(str_,False),stroke('ffffff',r*.035))
    P=[]
    for i in range(10): a=-math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.60; P.append((q*math.cos(a),q*math.sin(a)))
    p=spline(P,True,.19); c.drawPath(p,stroke(INK,r*.11)); c.drawPath(p,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-r,-r),(r,r)],[hexc(k).toColor() for k in('ffffff','c4cbe2','f6f8ff','98a2c4','dfe4f4')],[0,.35,.5,.8,1]))); c.save(); c.clipPath(p,True); [c.drawPath(poly([(0,0),(r*.9*math.cos(-math.pi/2+i*2*math.pi/5+math.pi/5),r*.9*math.sin(-math.pi/2+i*2*math.pi/5+math.pi/5))],False),stroke('7f89b0',r*.025,.6)) for i in range(5)]; c.drawOval(sk.Rect.MakeLTRB(-r*.42,-r*.52,-r*.08,-r*.20),fill('ffffff',.95)); c.drawCircle(r*.30,r*.22,r*.08,fill('ffffff',.8)); c.restore()
    if tie: q=poly([(-r*.08,r*.56),(r*.08,r*.56),(r*.11,r*.72),(-r*.11,r*.72)]); c.drawPath(q,stroke(INK,r*.06)); c.drawPath(q,fill('c4cbe2'))
def rollb(c,t,s=1.,lid=1.,n=6,steamk=1.,k=0.):
    """bakery box seen from above, open toward us, 560 x 420 units. lid 1 open .. 0 closed"""
    c.save(); c.scale(s,s); W_,H_=560,400
    if lid>.5: h=300*(lid-.5)*2; p=poly([(-W_/2,-H_/2),(W_/2,-H_/2),(W_/2+46*(lid-.5)*2,-H_/2-h),(-W_/2-46*(lid-.5)*2,-H_/2-h)]); c.drawPath(p,stroke(INK,14)); c.drawPath(p,fill('e9b880')); q=poly([(-W_/2+22,-H_/2-12),(W_/2-22,-H_/2-12),(W_/2+18*(lid-.5)*2,-H_/2-h+18),(-W_/2-18*(lid-.5)*2,-H_/2-h+18)]); c.drawPath(q,fill('f4d0a0'))
    R(c,-W_/2,-H_/2,W_,H_,16,'d79a5c',14); R(c,-W_/2+22,-H_/2+20,W_-44,H_-40,10,'fff6ea',5)
    for i in range(n):
        x,y=-168+(i%3)*168,-88+(i//3)*172; r=80; c.drawCircle(x+4,y+8,r,fill('5a2f10',.35)); c.drawCircle(x,y,r,stroke(INK,9)); c.drawCircle(x,y,r,fill('dd8f45')); P=[(x+(r*.86*(1-j/26))*math.cos(j*.62+i),y+(r*.86*(1-j/26))*math.sin(j*.62+i)) for j in range(26)]; c.drawPath(spline(P,False),stroke('8a4418',15)); c.drawPath(spline(P,False),stroke('b5682c',5)); q=random.Random(i+4); B=[(x+r*q.uniform(.45,.78)*math.cos(a),y+r*q.uniform(.45,.78)*math.sin(a)) for a in np.linspace(0,math.tau,9)[:-1]]; g=spline(B,True,.18); c.drawPath(g,fill('fff8ee',.93)); [c.drawPath(poly([(x+a,y+b),(x+a,y+b+20)],False),stroke('fff8ee',13,.93)) for a,b in((-34,30),(6,44),(38,26))]; c.drawCircle(x-20,y-24,7,fill('ffffff'))
    if lid<=.5: h=H_*(1-lid*2); p=poly([(-W_/2-4,-H_/2),(W_/2+4,-H_/2),(W_/2+lid*80,-H_/2+h),(-W_/2-lid*80,-H_/2+h)]); c.drawPath(p,fill('4a2410',.25)); c.drawPath(p,stroke(INK,14)); c.drawPath(p,fill('e9b880')); c.drawPath(poly([(-W_/2+30,-H_/2+h*.5),(W_/2-30,-H_/2+h*.5)],False),stroke('ff7a6a',16)); (PR.heart(c,0,0) if 0 else None)
    if lid>.35 and steamk>0:
        for i in range(5):
            u=(t*.45+i/5)%1; x=-190+i*95; c.drawPath(spline([(x+18*math.sin(u*7+i+j*.9),-40-260*u-j*26) for j in range(6)],False),stroke('ffffff',17,.55*math.sin(u*math.pi)*steamk*min(1,(lid-.35)*3)))
    c.restore()
def rbox3(s,a,lid=lambda t:1.,w=.50,layer='mid',off=(0,-16,30),t0=None,t1=None,hands=True,steamk=1.):
    """the bakery box held in both hands in front of somebody, seen from the front"""
    def g(t): p=a.bone('chest',t,off); return p[1],p[2],s.ppm(*a.pos.at(t))*w/100
    def f(c,t):
        x,y,k=g(t); L=lid(t); c.save(); c.translate(x,y); c.scale(k,k)
        if L>.02: h=44*L; p=poly([(-50,-26),(50,-26),(54,-26-h),(-54,-26-h)]); c.drawPath(p,stroke(INK,5)); c.drawPath(p,fill('f4d0a0')); [(c.drawCircle(-32+i*32,-27,15.5,stroke(INK,4)),c.drawCircle(-32+i*32,-27,15.5,fill('dd8f45')),c.drawPath(spline([(-32+i*32+11*(1-j/12)*math.cos(j*.8),-28+9*(1-j/12)*math.sin(j*.8)) for j in range(12)],False),stroke('8a4418',3)),c.drawOval(sk.Rect.MakeLTRB(-41+i*32,-40,-23+i*32,-31),fill('fff8ee'))) for i in range(3)]
        R(c,-50,-26,100,38,4,'e0a868',5); R(c,-50,-26,100,9,3,'e9b880',3); c.drawRect(sk.Rect.MakeXYWH(-6,-24,12,35),fill('ff7a6a')) ; c.drawPath(spline([(0,-6),(-9,-14),(-13,-5),(0,7),(13,-5),(9,-14)],True,.16),fill('ffffff'))
        if L<=.02: R(c,-52,-32,104,9,3,'f0c48c',4)
        for sx in(-1,1):
            for j in range(3): q=limb([(sx*55,-13+j*9),(sx*46,-14+j*9),(sx*36,-12+j*9)],[5,5,4.2]); c.drawPath(q,stroke(INK,3.4)); c.drawPath(q,fill('ffffff'))
        if steamk and L>.3:
            for i in range(3): u=(t*.5+i/3)%1; c.drawPath(spline([(-26+i*26+5*math.sin(u*7+i+j),-48-60*u-j*6) for j in range(5)],False),stroke('ffffff',5,.6*math.sin(u*math.pi)))
        c.restore()
    s.prop(f,layer,t0,t1)
    if hands:
        for hd,sx in(('R',-1),('L',1)): a.touch(-1,hd,(lambda sx:lambda t:('px',g(t)[0]+sx*52*g(t)[2],g(t)[1]-2*g(t)[2],22))(sx),.01,'grip')
    return g
def vgrid(names,emo,cols=4):
    """a wall of viewers' faces. emo(i,t) -> expression"""
    bg=('ffb8a0','a8d8f0','ffe09a','c8b8f0','b8e8c8','ffc0d8')
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(1920,1080),fill('1a1448')); n=len(names); rw=(n+cols-1)//cols; w=(1920-30*(cols+1))/cols; h=(1080-30*(rw+1))/rw
        for i,nm in enumerate(names):
            x,y=30+(i%cols)*(w+30),30+(i//cols)*(h+30); r=sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(x,y,w,h),28,28); c.drawRRect(r,fill(bg[(i*5+i//4)%6])); c.save(); c.clipRRect(r,True); c.drawCircle(x+w*.8,y+h*.25,h*.30,fill('ffffff',.25)); im=face_(nm,emo(i,t),int(h*1.3)); c.drawImage(im,x+w/2-im.width()/2,y+h*(.02 if LOOKS[nm].h>.9 else -.22)+3*math.sin(t*1.3+i)); c.restore(); c.drawRRect(r,stroke('0d0a2e',8))
    return f
def micwave(s,src,t0,t1,layer='front',col='ffffff',n=3):
    """sound rings from a shouting mouth or a microphone"""
    def f(c,t):
        if t0<t<t1:
            for i in range(n): u=((t-t0)*2.2+i/n)%1; x,y=src(t)[:2]; [c.drawArc(sk.Rect.MakeLTRB(x-60-170*u,y-60-170*u,x+60+170*u,y+60+170*u),a,50,False,stroke(col,12*(1-u)+2,.8*(1-u))) for a in(-25,155)]
    s.prop(f,layer)
def micf(s,a,h='R',ang=-12,col='ffd23f',t0=None,t1=None,layer='front',k=1.):
    """a microphone in a fist, always visible: head and upper handle above the hand"""
    def f(c,t): p=a.bone('wr'+h,t,(0,0,3)); z=s.ppm(*a.pos.at(t))*a.look.h/100*k; c.save(); c.translate(p[1],p[2]-5*z); c.rotate(ang(t) if callable(ang) else ang); c.scale(z,z); R(c,-2.3,-15,4.6,13,1.6,'2f3566',2.4); R(c,-4.6,-17,9.2,5.4,1.2,col,2.2); c.drawCircle(0,-22,6,stroke(INK,2.8)); c.drawCircle(0,-22,6,fill('4a5096')); c.drawCircle(-2,-24,1.9,fill('a4aef0')); c.restore()
    s.prop(f,layer,t0,t1)
def crate(s,X,Y,w=.5,h=.28,layer='back'):
    def f(c,t): x,y=s.project(X,Y,0); z=s.ppm(X,Y,0)/100; c.save(); c.translate(x,y); c.scale(z,z); [R(c,-w*50,-h*100+i*h*33.3,w*100,h*33.3,1,'d79a58' if i%2 else 'c98a4a',2) for i in range(3)]; c.restore()
    s.prop(f,layer)
# ------------------------------------------------------------------ PART 7 (boardwalk, the life on the screen, home)
LOOKS['tumh']=Look(**{**LOOKS['tum'].__dict__,'outfit':'hoodie','top':'8fa8d8','inner':'ffffff','sleeve':'8fa8d8','cuff':None,'ww':18.5,'sw':23})
LOOKS['dadyg']=Look(**{**LOOKS['dad'].__dict__,'top':'5f8fd0','belly':0,'ww':15.5,'stache':0})
SCRB=((-4.4,15.29,10.35),(4.4,15.29,10.35),(4.4,15.29,5.05),(-4.4,15.29,5.05))
def bws(s,fn,layer='back'): quad(s,SCRB,880,530,fn,layer)
def night(c,W_=880,H_=530,a='2a1f6a',b='0f0a34'): c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Shader=sk.GradientShader.MakeRadial((W_/2,H_/2),W_*.64,[hexc(a).toColor(),hexc(b).toColor()])))
def grp(n): return f'{int(n):,}'
def tw(w,sz): return sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),sz).measureText(w)
def cntscr(nf,ks=(),gold=0.,lock=True,openf=lambda t:0.):
    """the giant counter: golden eye on top, the big number below; it jumps at every time in ks"""
    def f(c,t):
        night(c,a='5a2fb0' if gold else '2f2480'); last=max([k for k in ks if t>=k],default=-9); u=max(0,1-(t-last)/.28)
        if gold: [c.drawPath(poly([(440,265),(440+900*math.cos(a+t*.35-.09),265+900*math.sin(a+t*.35-.09)),(440+900*math.cos(a+t*.35+.09),265+900*math.sin(a+t*.35+.09))]),fill('ffe08a',.22)) for a in np.linspace(0,math.tau,15)[:-1]]
        shine(c,440,170,330,.25+.35*u,(255,205,90)); c.save(); c.translate(440,165); z=1+.08*u; c.scale(z,z); eyei(c,0,0,128,max(.03,1-1.5*u) if u>.35 else 1.,'ffe9a8','d08a1a',.11); c.restore()
        w=grp(nf(t)); sz=150 if len(w)>7 else 190; z=1+.12*u; c.save(); c.translate(440,440); c.scale(z,z); txt(c,w,5,5,sz,'120a3a',.5,1,.7); txt(c,w,0,0,sz,'ffe08a' if gold or u>.2 else 'ffffff'); c.restore()
        for i in range(0,530,9): c.drawRect(sk.Rect.MakeXYWH(0,i,880,2.4),fill('000000',.13))
    return f
def msgscr(t0,zoomk=99,sel=None):
    """the message, told with pictures: one dollar for every blink, from the newborn to the morning the power began"""
    def f(c,t):
        night(c,a='3f2f9a'); v=back(clamp((t-t0)/.4),1.2); 
        if v<=0: return
        c.save(); c.translate(440,265); c.scale(v,v); R(c,-400,-225,800,450,46,'fffaf0',12)
        c.drawCircle(-232,-112,74,stroke(INK,10)); c.drawCircle(-232,-112,74,fill('ffc93f')); c.drawCircle(-232,-112,58,stroke('e09a1f',6)); txt(c,'$1',-232,-84,76,'8a5210'); txt(c,'x',-112,-88,70,'2a1f6a',.5); eyei(c,40,-112,108,.25+.75*abs(math.cos(t*3.1)),'ffffff','3a7fe0',.12); txt(c,'?',232,-62,150,'ff6b5a',.5)
        a=smooth((t-t0-.45)/1.1); x0,x1,y=-250,250,92; c.drawLine(x0,y,x1,y,stroke('d8cfe8',20)); c.drawLine(x0,y,lerp(x0,x1,a),y,stroke('35c070',20)); [c.drawCircle(x0+(x1-x0)*i/8,y,7,fill('ffffff')) for i in range(1,8)]
        c.save(); c.translate(x0,y); c.scale(.72,.72); c.drawCircle(0,0,82,stroke(INK,9)); c.drawCircle(0,0,82,fill('ffd3dc')); babyf(c,t,0,6,1.0,0.); c.restore()
        k=clamp((a-.85)/.15); c.save(); c.translate(x1,y); c.scale(.72,.72); c.drawCircle(0,0,82,stroke(INK,9)); c.drawCircle(0,0,82,fill('9fd0f8')); [c.drawLine(math.cos(q)*44,26+math.sin(q)*44,math.cos(q)*64,26+math.sin(q)*64,stroke('ffb52e',8)) for q in np.linspace(math.pi,math.tau,7)]; p=sk.Path(); p.addCircle(0,0,78); c.save(); c.clipPath(p,True); c.drawCircle(0,28,36,fill('ffc93f')); c.drawRect(sk.Rect.MakeLTRB(-90,30,90,90),fill('7fc06a')); c.restore(); c.restore(); c.restore()
    return f
def babyf(c,t,x,y,s,op=0.,lx=0.,smile=.5,hair=1):
    """newborn face, r 62: round ivory head, one navy curl; op = eyes open 0..1"""
    c.save(); c.translate(x,y); c.scale(s,s); c.drawCircle(0,0,62,stroke(INK,8)); c.drawCircle(0,0,62,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-20,-50),(30,62)],[hexc('fffdf6').toColor(),hexc('e4d4f2').toColor()])))
    if hair: q=spline([(-6,-60),(-2,-84),(16,-88),(20,-74),(8,-70)],False); c.drawPath(q,stroke(INK,14)); c.drawPath(q,stroke('4a4488',6))
    [c.drawCircle(sg*40,22,12,fill('ff9fb0',.55)) for sg in(-1,1)]
    for sg in(-1,1):
        X=sg*24
        if op<.12: q=spline([(X-13,4),(X,12),(X+13,4)],False); c.drawPath(q,stroke(INK,6))
        else: h=19*min(1,op); c.drawOval(sk.Rect.MakeLTRB(X-14,4-h,X+14,4+h),fill('1f1a5a')); c.drawCircle(X-4+lx*4,4-h*.40,5.4*min(1,op),fill('ffffff')); c.drawCircle(X+5+lx*4,4+h*.42,2.8*min(1,op),fill('ffffff',.8)); c.drawLine(X+sg*12,4-h*.8,X+sg*20,-4-h*.9,stroke(INK,4.5))
    c.drawPath(spline([(-9,30),(0,30+7*smile),(9,30)],False),stroke(INK,5)); c.restore()
def swad(c,t,s=1.,op=0.,lx=0.,smile=.5,rock=3.,col='ffd3dc'):
    """the newborn in her blanket; origin = middle of the face"""
    c.save(); c.scale(s,s); c.rotate(rock*math.sin(t*1.6)); p=spline([(-78,-20),(-70,-74),(0,-102),(70,-74),(78,-20),(86,70),(56,168),(0,196),(-56,168),(-86,70)],True,.17); c.drawPath(p,stroke(INK,11)); c.drawPath(p,fill(col)); c.drawPath(spline([(-80,60),(-10,108),(84,40)],False),stroke(mix(col,'c86a90',.45),6)); c.drawPath(spline([(-74,120),(0,150),(78,104)],False),stroke(mix(col,'c86a90',.45),5)); [c.drawCircle(x,y,6,fill('ffffff',.9)) for x,y in((-46,96),(40,122),(2,172),(56,76),(-20,136))]; babyf(c,t,0,0,1.,op,lx,smile); c.restore()
import glob as _g
_RW=[]
def rewimgs():
    if not _RW: _RW.extend(sk.Image.open(p) if hasattr(sk.Image,'open') else sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(p)) for p in sorted(_g.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'notes','rew','*.jpg'))))
    return _RW
def rewicon(c,x,y,r,a=1.):
    for dx in(-r*.95,0): q=poly([(x+dx,y),(x+dx+r,y-r*.72),(x+dx+r,y+r*.72)]); c.drawPath(q,stroke(INK,r*.16,a)); c.drawPath(q,fill('ffffff',a))
def rewscr(rate=lambda t:14.,t0=0.,W_=880,H_=530):
    """frames of the earlier parts running backwards"""
    def f(c,t):
        L=rewimgs(); n=0.; h=0.
        while h<t-t0: n+=rate(h)*.02; h+=.02
        i=(len(L)-1-int(n))%len(L); im=L[i]; c.drawImageRect(im,sk.Rect.MakeWH(im.width(),im.height()),sk.Rect.MakeXYWH(0,(H_-W_*.5625)/2,W_,W_*.5625),sk.SamplingOptions(sk.FilterMode.kLinear)); rewfx(c,t,W_,H_,1.); rewicon(c,90,80,44)
    return f
def rewfx(c,t,W_,H_,k=1.):
    """tape look: lines, torn bands, warm tint"""
    c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Color4f=sk.Color4f(1,.90,.72,.5),BlendMode=sk.BlendMode.kMultiply)); q=random.Random(int(t*24)); [c.drawRect(sk.Rect.MakeXYWH(0,q.uniform(0,H_),W_,q.uniform(1,5)*k),fill('ffffff',q.uniform(.15,.55))) for _ in range(5)]; y=(t*H_*1.3)%(H_*1.2)-H_*.1; c.drawRect(sk.Rect.MakeXYWH(0,y,W_,H_*.05),fill('ffffff',.20)); st=max(4,H_/90); i=0
    while i<H_: c.drawRect(sk.Rect.MakeXYWH(0,i,W_,st*.28),fill('000000',.10)); i+=st
def rewfull(s,icon=True):
    """full picture memory: tape look on top, the picture jumps back in"""
    s.grade(sat=.82,tint=(1.06,.99,.86),sepia=.16)
    def f(c,t):
        rewfx(c,t,1920,1080,1.6); c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1180,[sk.Color(30,10,40,0),sk.Color(30,10,40,0),sk.Color(30,10,40,170)],[0,.62,1]))); rewicon(c,170,150,62,.92) if icon else None; c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',max(0,.7-t/.16)))
    s.prop(f,'screen')
def timel(c,t,W_=880,H_=530,grow=1.,focus=0.,hot=0.,x0=70):
    """the timeline of the life: a blink curve with one tiny spike at every birthday cake, 0..18"""
    night(c,W_,H_,'26306a','0c0f36'); n=19; xs=[x0+(W_-2*x0)*i/(n-1) for i in range(n)]; by=H_*.70; [c.drawLine(x0-30,H_*(.2+.125*j),W_-x0+30,H_*(.2+.125*j),stroke('ffffff',1.5,.10)) for j in range(5)]; c.drawLine(x0-30,by+14,W_-x0+30,by+14,stroke('7f8ae0',5)); P=[]; X=x0-30; lim=x0-30+(W_-2*x0+60)*grow
    while X<=lim:
        y=by-26-15*math.sin(X*.045)-10*math.sin(X*.13+1)-5*math.sin(X*.31); d=min(abs(X-q) for q in xs); y-=(66+hot*44)*math.exp(-(d/5.)**2); P.append((X,y)); X+=2.
    if len(P)>2: p=poly(P,False); c.drawPath(p,stroke('5affc8',16,.25)); c.drawPath(p,stroke('5affc8',6))
    for i,q in enumerate(xs):
        if q>lim: continue
        c.save(); c.translate(q,by+52); z=.62; c.scale(z,z); cakei(c,i); c.restore()
        if hot>0: c.drawCircle(q,by-92-hot*44,(15+4*math.sin(t*9+i))*hot,stroke('ffd23f',5,hot))
def cakei(c,i=0): R(c,-19,-6,38,24,6,('ff9fb8','ffd25a','8fd0f4','b8e8a0')[i%4],4); c.drawPath(spline([(-17,-4),(-9,4),(0,-3),(9,4),(17,-4)],False),stroke('ffffff',6)); c.drawLine(0,-8,0,-22,stroke('5ab8f0',5)); c.drawCircle(0,-27,5.5,fill('ffc93f'))
def chairb(s,a,pos,back=False,layer=None):
    """the desk chair; behind the sitter (front view) or in front of her (seen from the back)"""
    def f(c,t):
        x,y=s.project(*pos(t) if callable(pos) else pos); q=pos(t) if callable(pos) else pos; z=s.ppm(*q)/100; c.save(); c.translate(x,y); c.scale(z,z); [c.drawLine(0,-16,dx,-4,stroke(INK,8)) or c.drawLine(0,-16,dx,-4,stroke('5b6096',5)) or c.drawCircle(dx,-3,4,stroke(INK,2.4)) or c.drawCircle(dx,-3,4,fill('3a3f7a')) for dx in(-27,-13,14,27)]; R(c,-3,-42,6,28,2,'8a90c0',2.4); R(c,-27,-52,54,11,5,'ff7a5a',2.8); R(c,-25,-108,50,54,13,'ff7a5a',3); c.drawRoundRect(sk.Rect.MakeXYWH(-19,-102,38,40),9,9,fill('ff9a7a',.8)); [R(c,sg*31-3.5,-76,7,26,3,'5b6096',2.4) for sg in(-1,1)]; [R(c,sg*31-6,-80,12,7,3,'3a3f7a',2.4) for sg in(-1,1)]; c.restore()
    s.prop(f,layer or ('front' if back else 'back'))
YC=(0,-1.2,0.)
def youch(s,ye='happy',back=False,cast=None,**k):
    """you in the desk chair on the boardwalk"""
    y=s.actor('tum',(YC[0],YC[1],0),yaw=180 if back else 0,emo=ye,sit=.50,order=5,**({'cast':cast} if cast else {}),**k); y.blinks=[]; chairb(s,y,YC,back); y.do(-1,dur=.01,pose='lap'); return y
def fcrowd(s,n=120,emo=('happy','grin','wow','happy'),pose=('cheer','up','rest','upR','clasp'),hop=.10,seed=4,layer='back',box=(-8,8,3.6,14.4),cl=1.5,phones=.12):
    """faces towards us, packed round the fountain; a lane stays free in front of dad"""
    return mob(s,box,n,0,emo,pose,seed,hop,layer,lambda x,y:(x*x+(y-8)**2<2.75**2) or (abs(x)<cl and y<8) or (y>=8 and abs(x)<2.9+.42*(y-8)),phones=phones)
def bigd(s,ks,at,sz=230,col='ffd23f',layer='screen',rot=6,life=.9):
    """counted numbers shouted into the picture: ks=[(time,'1'),..]"""
    def f(c,t):
        for i,(k,w) in enumerate(ks):
            u=t-k; nx=ks[i+1][0] if i+1<len(ks) else k+life+9
            if u<0 or t>min(nx+.06,k+life+9): continue
            x,y=at(i) if callable(at) else at; z=back(clamp(u/.16),2.4); c.save(); c.translate(x,y); c.rotate(rot*(1 if i%2 else -1)); c.scale(z,z); txt(c,w,8,sz*.36+9,sz,'2a1060',.5,1,.6)
            F=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),sz); wd=F.measureText(w); c.drawString(w,-wd/2,sz*.36,F,stroke(INK,26)); c.drawString(w,-wd/2,sz*.36,F,fill(col)); c.restore()
    s.prop(f,layer)
def sunl(s,X,Y,Z,r=120,a=.8,layer='back'):
    """a live low sun at a world point"""
    def f(c,t): x,y=s.project(X,Y,Z(t) if callable(Z) else Z); shine(c,x,y,r*7,.40*a,(255,214,140)); shine(c,x,y,r*2.6,.5*a,(255,236,180)); c.drawCircle(x,y,r,fill('fff6d0'))
    s.prop(f,layer)

def okbtn(c,x,y,r,press=0.,no=False):
    c.save(); c.translate(x,y+6*press); z=1-.10*press; c.scale(z,z); col='ff6b6b' if no else '35c070'; c.drawCircle(0,8,r,fill(mix(col,'101030',.35))); c.drawCircle(0,0,r,stroke(INK,r*.13)); c.drawCircle(0,0,r,fill(col)); p=poly([(-r*.42,r*.02),(-r*.10,r*.36),(r*.46,-r*.34)],False) if not no else None
    if p is not None: c.drawPath(p,stroke('ffffff',r*.24))
    else: [c.drawLine(-r*.32,-r*.32*g,r*.32,r*.32*g,stroke('ffffff',r*.22)) for g in(-1,1)]
    c.restore()
def bookh(s,a,cols=('ff7a5a','fffaf0')):
    """an open book held in front of the chest"""
    def f(c,t): p=a.bone('chest',t,(0,-16,30)); z=s.ppm(*a.pos.at(t))*a.look.h/100; c.save(); c.translate(p[1],p[2]); c.scale(z,z); [(c.drawPath(poly([(0,-12),(sg*25,-16),(sg*25,12),(0,15)]),stroke(INK,3.4)),c.drawPath(poly([(0,-12),(sg*25,-16),(sg*25,12),(0,15)]),fill(cols[0])),c.drawCircle(sg*13,-2,4,fill('ffffff',.6))) for sg in(-1,1)]; [(c.drawPath(limb([(sg*29,0),(sg*24,-1),(sg*19,0)],[6,6,5]),stroke(INK,2.6)),c.drawPath(limb([(sg*29,0),(sg*24,-1),(sg*19,0)],[6,6,5]),fill('ffffff'))) for sg in(-1,1)]; c.restore()
    s.prop(f,'front')
def bsheet(s,X0,X1,Y0,Y1,Z,col='ffffff',edge='d8cfe8',layer='front',puff=.16,Zf=None):
    """a blanket over the legs, drawn live over the sitter: from the hip end (X0..X1 at Y1) to the foot end (Y0)"""
    def f(c,t): P=[s.project(X0,Y1,Z+puff),s.project((X0+X1)/2,Y1,Z+puff*1.25),s.project(X1,Y1,Z+puff),s.project(X1+.05,(Y0+Y1)/2,Z+puff*.5),s.project(X1+.06,Y0,Z-.12),s.project((X0+X1)/2,Y0,Z-.16),s.project(X0-.06,Y0,Z-.12),s.project(X0-.05,(Y0+Y1)/2,Z+puff*.5)]; p=spline([q[:2] for q in P],True,.14); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill(col)); a,b=P[0],P[2]; c.drawPath(spline([(a[0]+6,a[1]+34),((a[0]+b[0])/2,(a[1]+b[1])/2+22),(b[0]-6,b[1]+34)],False),stroke(edge,9)); m=P[3]; n=P[7]; c.drawPath(spline([(n[0]+40,n[1]),((n[0]+m[0])/2,n[1]+26),(m[0]-50,m[1]+10)],False),stroke(edge,6))
    s.prop(f,layer)

def abedx(s,name,C=(-1.16,2.62,.62),rot=-84,yaw=34,cut=-43,**k):
    """the same sleeper as abed(), any age"""
    d=dict(emo='sleepclosed',shadow=0,legs=0,order=0); d.update(k); a=s.actor(name,(0,0,0),yaw=yaw,**d); a.clipdn=cut; a.hip=C; turn(a,-9,rot,.01); a.blinks=[]; a.do(-1,dur=.01,R=(3,-42,9,'relax',0),L=(3,-40,12,'relax',0),hroll=-4,mopen=.05); return a
def tlfull(c,t,hot,cl=None,win=0.,inside=None):
    """the timeline filling the whole picture"""
    k=PW/880; c.save(); c.scale(k,k); timel(c,t,880,495,1.,0,hot,64)
    if cl is not None and t>cl:
        v=back(clamp((t-cl)/.25),1.5)*.62; c.save(); c.translate(440,92); c.scale(v,v); c.drawCircle(0,0,100,stroke(INK,16)); c.drawCircle(0,0,100,fill('fffaf0')); [c.drawLine(math.sin(q)*76,-math.cos(q)*76,math.sin(q)*90,-math.cos(q)*90,stroke('8a90c0',8)) for q in np.arange(0,6.28,math.tau/12)]; z=1-smooth((t-cl)/.8); [(c.save(),c.rotate(r),c.drawLine(0,10,0,-L,stroke(INK,w)),c.restore()) for r,L,w in((-50*z,48,14),(-330*z,74,9))]; c.drawCircle(0,0,10,fill('ff6b5a')); mooni(c,180,-6,54); c.restore()
    c.restore()

LOOKS['dadm']=Look(**{**LOOKS['dad'].__dict__,'outfit':'cardi','top':'7a5ab8','inner':'ffffff','sleeve':'7a5ab8','pants':'8fb4e0','shoe':'ff9a5a'})
def hotcup(s=1.,steam=True):
    """paper cup of hot coffee, held in the middle"""
    def f(c,a=None,h=None,ang=0):
        t=getattr(a,'tnow',None) or 0.; c.save(); c.scale(s,s); q=poly([(-8,-12),(8,-12),(6,13),(-6,13)]); c.drawPath(q,stroke(INK,3)); c.drawPath(q,fill('fffaf0')); q=poly([(-7.4,-5),(7.4,-5),(6.5,7),(-6.5,7)]); c.drawPath(q,fill('c8864a')); c.drawCircle(0,1,2.6,fill('8a5226')); R(c,-9.4,-16,18.8,5,2,'5b3a24',2.6); R(c,-6.5,-19,13,4,1.6,'5b3a24',2.2); c.restore()
    return f
def steam3(s,src,t0=-9,k=1.):
    """two soft curls of steam over a cup; src(t)->x,y,px-per-cm"""
    def f(c,t):
        x,y,z=src(t)
        for i in range(3):
            u=((t*.45+i/3)%1); a=.55*math.sin(math.pi*u)*k; X=x+(6*math.sin(u*5+i*2+t)+(i-1)*4)*z; Y=y-(18+34*u)*z; q=spline([(X,Y),(X+3*z*math.sin(t*2+i),Y-7*z),(X-2*z,Y-14*z)],False); c.drawPath(q,sk.Paint(AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=3.4*z,StrokeCap=sk.Paint.kRound_Cap,Color4f=sk.Color4f(1,1,1,a),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,1.6*z)))
    s.prop(f,'front',t0)
def cups2(s,a,lo=(4,-12,30)):
    """two cups of hot coffee, one in each hand"""
    a.hold(-1,'R',hotcup(.88)); a.hold(-1,'L',hotcup(.88)); a.do(-1,dur=.01,R=(*lo,'grip',0),L=(*lo,'grip',0)); z=lambda t:s.ppm(*a.pos.at(t))*a.look.h/100
    for h in('wrR','wrL'): steam3(s,(lambda h:lambda t:(*a.bone(h,t)[1:3],z(t)))(h))
def nobub(s,src,icon,k,k1=99,side=1,z=1.):
    """white bubble with a crossed-out thing"""
    def f(c,t):
        v=back(clamp((t-k)/.22),1.8)*(1-smooth((t-k1)/.15))
        if v<=0: return
        x,y=src(t); c.save(); c.translate(x,y); c.scale(v*z,v*z); c.drawCircle(0,0,100,stroke(INK,13)); c.drawCircle(0,0,100,fill('fffaf0')); icon(c); u=clamp((t-k-.18)/.15); c.drawCircle(0,0,88,stroke('ef4a4a',15,u)); c.drawLine(-62,-62,-62+124*u,-62+124*u,stroke('ef4a4a',15)) if u>0 else None; c.restore()
    s.prop(f,'screen',k,k1+.2)
def icphone(c): R(c,-30,-56,60,112,12,'2b2f63',7); c.drawRoundRect(sk.Rect.MakeXYWH(-23,-46,46,92),6,6,fill('8f7aff')); eyei(c,0,-6,38,1.,'ffe9a8','d08a1a',.16)
def iccam(c): R(c,-56,-32,112,76,14,'3a3f7a',7); R(c,-26,-48,40,18,6,'3a3f7a',6); c.drawCircle(0,6,27,stroke(INK,6)); c.drawCircle(0,6,27,fill('8fd0f4')); c.drawCircle(0,6,13,fill('1f1a5a')); c.drawCircle(-6,0,5,fill('ffffff')); c.drawCircle(42,-16,6,fill('ff5a6a'))

def skysun(s,x=345,y0=330,y1=165,d=3.,r=40):
    """the sun comes up between the roofs of porc_sunv (numbers in a 1600 x 900 picture); behind the houses"""
    def f(c,t):
        k=PW/1600; y=lerp(y0,y1,smooth(t/d)); c.save(); c.scale(k,k); p=poly([(88,0),(88,218),(128,195),(270,240),(385,305),(395,278),(593,153),(797,276),(895,303),(1070,193),(1245,295),(1562,134),(1600,150),(1600,0)]); c.clipPath(p,True); c.drawRect(sk.Rect.MakeWH(1600,320),sk.Paint(Shader=sk.GradientShader.MakeRadial((x,y),520,[sk.Color(255,150,70,150),sk.Color(255,170,110,70),sk.Color(255,190,140,0)],[0,.45,1]))); c.drawCircle(x,y,r*1.75,fill('ffd978',.45)); c.drawCircle(x,y,r*1.3,fill('ffe49a',.7)); c.drawCircle(x,y,r,fill('fffdf0')); c.restore(); shine(c,x*k,y*k,PW*.62,.05+.15*smooth(t/d),(255,214,140))
    s.prop(f,'back')

def cradle(s,d,op=lambda t:0.,lx=lambda t:0.,k=-99,col='5f8fd0',sc=.17,ang=-58,smile=.5,dy=0):
    """dad carries the newborn in his arms"""
    def b(c,t):
        p=d.bone('chest',t,(0,-14,22)); z=s.ppm(*d.pos.at(t))*d.look.h/100; c.save(); c.translate(p[1]-5*z,p[2]-(0+dy)*z); c.rotate(ang+2*math.sin(t*1.7)); c.scale(z*sc,z*sc); swad(c,t,1.,op(t),lx(t),smile,0); c.restore()
        for A in(((19,-13),(25,2),(17,12),(2,15)),((-22,-9),(-28,8),(-20,18),(-4,19))):
            q=limb([(p[1]+x*z,p[2]+y*z) for x,y in A],[7*z,8*z,7.4*z,6.4*z]); c.drawPath(q,stroke(INK,3.4*z)); c.drawPath(q,fill(col))
        for x,y in((3,15),(-3,18)): c.drawCircle(p[1]+(x-4 if x>0 else x+4)*z,p[2]+y*z,4.6*z,stroke(INK,3.2*z)); c.drawCircle(p[1]+(x-4 if x>0 else x+4)*z,p[2]+y*z,4.6*z,fill('fffdf6'))
    s.prop(b,'front',k); d.do(max(k-.01,-1),dur=.01,R=(-6,-30,-6,'relax',0),L=(-6,-30,-6,'relax',0))

LOOKS['momg']=Look(**{**LOOKS['mom'].__dict__,'outfit':'sweater','top':'a8dcd0','inner':'ffffff','sleeve':'a8dcd0','pants':'a8dcd0','shoe':'ffffff'})

# ---- birthday table, from part 6
def flames(s,k=1.,n=7,on=lambda t:1.):
    """seven live flames on the unlit candles of the cake"""
    P=[s.project(.095*math.cos(i*math.tau/7+.3),1.62+.095*math.sin(i*math.tau/7+.3),1.163) for i in range(n)]
    def f(c,t):
        z=s.ppm(0,1.62,1.2)/100*k*.55
        for i,(x,y) in enumerate([p[:2] for p in P]):
            a=on(t); 
            if a<=0: continue
            shine(c,x,y-4*z,15*z,.22*a,(255,214,130)); w=1+.14*math.sin(t*17+i*2.1); l=1.1*math.sin(t*11+i); q=spline([(x-1.9*z,y),(x-1.3*z,y-4*z*w),(x+l*.5*z,y-9*z*w*a),(x+1.5*z,y-3.6*z*w),(x+1.9*z,y),(x,y+1.4*z)],True,.17); c.drawPath(q,stroke(INK,1.4*z)); c.drawPath(q,fill('ffae2e')); c.drawOval(sk.Rect.MakeLTRB(x-.9*z,y-4*z*w,x+.9*z,y),fill('fff6b8'))
    s.prop(f,'front')
def notes_(s,src,t0,t1,every=.35,layer='front',seed=2):
    q=random.Random(seed); N=[(t0+i*every,q.randrange(len(src)),q.uniform(-70,70),q.choice(('ffd23f','ff8fb0','5fb8ff','8be0a8'))) for i in range(int((t1-t0)/every))]
    def f(c,t):
        for k,j,dx,col in N:
            u=(t-k)/1.3
            if 0<u<1: x,y=src[j](t); x+=dx*u+14*math.sin(u*8+j); y-=40+170*u; c.save(); c.translate(x,y); c.rotate(12*math.sin(u*7)); z=1.25*min(1,u*6); c.scale(z,z); a=1 if u<.7 else (1-u)/.3
            else: continue
            for cc,w in((INK,13),(col,0)):
                p=(stroke(cc,w,a) if w else fill(cc,a)); c.drawOval(sk.Rect.MakeLTRB(-15,-9,5,8),p); c.drawOval(sk.Rect.MakeLTRB(17,-15,37,2),p); c.drawPath(poly([(1,0),(1,-46),(37,-54),(37,-6),(31,-6),(31,-42),(7,-36),(7,0)]),p)
            c.restore()
    s.prop(f,layer)
def dinner(s,plate,sing=True,ye='happy',hats=True):
    """everyone at Nadia's birthday table, seats as in the set; you sit alone at the end"""
    s.plate(plate); A={}
    for k,(nm,x,emo) in dict(N=(None,0,'grin'),A=('sienna',-.66,'happy'),B=('noah',.66,'happy'),C=('nmom',-1.28,'happy'),E=('g2',1.28,'grin')).items(): A[k]=(nad(s,(x,2.62,0),yaw=0,emo=emo,sit=.47,order=5) if nm is None else s.actor(nm,(x,2.62,0),yaw=-10*np.sign(x),emo=emo,sit=.47,order=2 if abs(x)<1 else 1))
    A['Y']=s.actor('tum',(2.0,1.8,0),yaw=-40,emo=ye,sit=.47,order=6,cast='tumb',gl=1); A['Z']=s.actor('dad',(-2.0,1.8,0),yaw=40,emo='happy',sit=.47,order=6)
    if sing:
        for i,(k,a) in enumerate(A.items()):
            if k in 'NY': continue
            a.mcap=.9; [a.do(.05*i+.27*j,dur=.12,mopen=(.75,.15,.55,.3)[(j+i)%4]) for j in range(int(s.dur/.27)+1)]; a.wob(0,s.dur,'hroll',6,1.7+.1*i); a.do(-1,dur=.01,pose='clasp' if i%2 else 'rest')
    for i,(k,a) in enumerate(A.items()):
        if k in 'YZN' or not hats: continue
        pc=('ff6f61','5fb8ff','ffd23f','8be0a8','b58cff')[i%5]
        def hat(c,t,a=a,pc=pc):
            p=a.bone('head',t,(0,26,10)); z=s.ppm(*a.pos.at(t))*a.look.h/100; c.save(); c.translate(p[1],p[2]); c.rotate(a.ang(t) if hasattr(a,'ang') else 0); c.scale(z,z); q=poly([(-10,3),(10,3),(0,-24)]); c.drawPath(q,stroke(INK,3)); c.drawPath(q,fill(pc)); [c.drawCircle(x,y,1.8,fill('ffffff')) for x,y in((-3,-3),(3,-9),(0,-15),(5,0))]; c.drawCircle(0,-25,4.4,stroke(INK,2.4)); c.drawCircle(0,-25,4.4,fill('ffffff')); c.restore()
        s.prop(hat,'front')
    return A
def crown(s,a,num=None):
    def f(c,t): p=a.bone('head',t,(0,24,10)); z=s.ppm(*a.pos.at(t))*a.look.h/100; c.save(); c.translate(p[1],p[2]); c.scale(z,z); q=poly([(-15,4),(-19,-15),(-9,-7),(0,-20),(9,-7),(19,-15),(15,4)]); c.drawPath(q,stroke(INK,3)); c.drawPath(q,fill('ffd25a')); [c.drawCircle(x,y,2,fill(cc)) for x,y,cc in((-8,0,'ff4f6d'),(0,-3,'3fb8ff'),(8,0,'35c070'))]; c.restore()
    s.prop(f,'front')

def chairm(s,y,back=False):
    """the desk chair rolls along under the sitter"""
    P=lambda t:tuple(float(v) for v in y.pos.at(t)); chairb(s,y,P,back)
def phot(s,t0=0.,cap=True):
    """the picture as a printed photo: white border, slight fade of colour"""
    s.grade(sat=.92,tint=(1.03,1.,.95))
    def f(c,t):
        W=sk.Paint(AntiAlias=True,Color4f=sk.Color4f(1,.995,.97,1)); [c.drawRect(sk.Rect.MakeLTRB(*r),W) for r in((0,0,1920,64),(0,0,64,1080),(1856,0,1920,1080),(0,930,1920,1080))]; c.drawRect(sk.Rect.MakeLTRB(64,64,1856,930),stroke('cfc4b4',4)); c.save(); c.translate(1700,1005); [c.drawCircle(x,0,9,fill(cl)) for x,cl in((-40,'ff8fb0'),(-10,'ffd25a'),(20,'8fd0f4'))]; c.restore()
        c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',max(0,.95-(t-t0)/.22)))
    s.prop(f,'screen')
def counterp(nf,flash_=lambda t:0.):
    """app screen: small golden eye in the corner that flashes, big blink number"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc('4a35a8').toColor(),hexc('140d3c').toColor()]))); v=flash_(t); shine(c,112,-292,150,.25+.7*v,(255,205,90)); c.save(); c.translate(112,-292); z=1+.18*v; c.scale(z,z); eyei(c,0,0,46,1.,'ffe9a8','d08a1a',.12); c.restore(); eyei(c,0,-70,120,1.,'ffffff','3a7fe0',.11); txt(c,grp(nf(t)),0,92,58,'ffffff'); R(c,-150,150,300,30,15,'2a1f6a',5); c.drawRoundRect(sk.Rect.MakeXYWH(-145,155,290*.985,20),10,10,fill('ffc93f'))
    return f
def banner(s,P,u=lambda t:1.,layer='front'):
    """painted banner between two hands. P(t)->(x0,y0,x1,y1) top corners in plate pixels; u = how far unrolled"""
    def f(c,t):
        x0,y0,x1,y1=P(t); w=x1-x0; k=w/900; v=u(t); mid=(x0+x1)/2; c.save(); c.translate(x0,y0); c.rotate(math.degrees(math.atan2(y1-y0,x1-x0))); c.scale(k,k); H=330; e0,e1=450-450*v,450+450*v; top=[(e0+(e1-e0)*i/8,7*math.sin(i*1.3+t*2)) for i in range(9)]; bot=[(e1-(e1-e0)*i/8,H+9*math.sin(i*1.1+t*2.2)) for i in range(9)]; p=poly(top+bot); c.drawPath(p,stroke(INK,13)); c.drawPath(p,fill('fffaf0')); c.save(); c.clipPath(p,True)
        [c.drawCircle(x,y,r,fill(cl,.9)) for x,y,r,cl in((60,44,15,'ff8fb0'),(840,52,17,'5fb8ff'),(44,286,18,'ffd25a'),(856,280,15,'8be0a8'),(450,304,9,'ff8fb0'),(330,24,8,'8be0a8'),(590,26,9,'ffd25a'))]
        txt(c,"DON'T",300,128,104,'ef4a4a',.5,1,.9); eyei(c,655,88,104,1.,'ffffff','3a7fe0',.14); txt(c,'BLINK YET!',450,262,118,'3a3fb0',.5,1,.9); c.drawPath(spline([(120,290),(300,282),(520,292),(780,284)],False),stroke('ffc93f',13)); c.restore()
        if v<.985: [(R(c,x-17,-12,34,H+24,15,'e8dcc4',9)) for x in(e0,e1)]
        c.restore()
    s.prop(f,layer)
