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
def phonep(s=1.,back_=True,rec=None):
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); R(c,-5,-15,10,19,2,'2b2440' if back_ else '3a3f78',1.6); c.drawCircle(-2.4,-12.2,1.5,fill('8fd0ff')); c.drawCircle(-2.4,-8.8,1.3,fill('5f6fd0')); c.drawCircle(1.4,-12.4,.9,fill('fff3c8')); c.drawCircle(1.6,-9.2,.8,fill('ff4a5a' if rec is None else '5a3a5a'))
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
def bighand(c,L,x,y,sc,ang,shape,side='R',sleeve='a9b0c4',wrist=0.,prop=None):
    """close-up of a hand with cuff and sleeve; ang = direction of the fingers (deg, 0 right, 90 down)"""
    a=Actor('tum'); a.B=dict(cy=0.,hy=0.); a.I=Ink(c,L,1.25); a.c=c; a.L=L; a.q={}; r=math.radians(ang); u=np.array([math.cos(r),math.sin(r)]); c.save(); c.translate(x,y); c.scale(sc,sc)
    A=-u*70; B_=-u*5; sl=limb([A,lerp(A,B_,.5),B_],[9.5,8.0,7.0]); a.I.body(sl,sleeve,4); n=np.array([-u[1],u[0]])
    for k in(-4,-1.4,1.4,4): c.drawPath(poly([A+n*k*1.2,B_-u*3+n*k],False),stroke(mix(sleeve,INK,.25),.6,.6))
    cf=limb([-u*6.4,-u*2.2],[7.4,7.1]); a.I.body(cf,mix(sleeve,'ffffff',.14),3); [c.drawPath(poly([-u*7+n*k,-u*1.4+n*k],False),stroke(mix(sleeve,INK,.25),.6,.7)) for k in(-4.4,-2.2,0,2.2,4.4)]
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
