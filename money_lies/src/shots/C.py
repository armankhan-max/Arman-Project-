"""Section C - Business."""
from stage import *
import copy
# ================================================================ helpers
STAND=dict(day=('8fb7c9','c9b48f'))
def nogap(s):
    """keep the tilted frame inside the plate (the hand-held roll otherwise uncovers a 1-2 px dark sliver at clamped edges)"""
    if getattr(s,'_ng',0): return
    s._ng=1; o=s.camat
    def f(t):
        x,y,z,r=o(t); a=abs(math.radians(r)); C,S=math.cos(a),math.sin(a); w,h=960*C+540*S+1.5,540*C+960*S+1.5; z=max(z,2*w/PW,2*h/PH); return clamp(x,w/z,PW-w/z),clamp(y,h/z,PH-h/z),z,r
    s.camat=f
def pl(s,name,**k):
    """plate, or a neutral stand-in camera while the set is still being built"""
    nogap(s)
    if any(os.path.exists(f'{d}/{name}.png') and os.path.exists(f'{d}/{name}.json') for d in(f'{W}/plates',f'{W}/build/b',f'{W}/build/la')): return s.plate(name,**k)
    if name=='rink_empty': s.plate('rink_wide',**dict(k,grade=dict(sat=.7,tint=(.62,.62,.85),bright=-.04))); return s
    loc,tgt,ln,mk,box_=CAMS_[name]; s.color_bg(*STAND['day']); loc,tgt=np.array(loc,float),np.array(tgt,float); d=tgt-loc; d/=np.linalg.norm(d); r=np.cross(d,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,d); f=ln*64.
    M=np.array([f*r+1152*d,-f*u+648*d,d]); s.P=np.column_stack([M,-M@loc]); s.meta=dict(marks=mk); s.pname=name; s.blur=0
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-400,648,PW+400,PH+400),fill('5a3420')),'back')
    if box_: x0,x1,y,h=box_; s.prop(lambda c,t:c.drawPath(poly([s.project(x0,y,0),s.project(x0,y,h),s.project(x1,y,h),s.project(x1,y,0)]),fill('7a5a48',.75)),'mid')
    return s
CAMS_=dict(house_wide=((-1.15,-3.2,1.62),(.35,3.,1.12),24,dict(you=(-.25,1.35,0),agent=(1.,1.7,0),entry=(-1.3,-.2,0)),(.15,3.35,-.4,.95)),house_mid=((1.25,-2.15,1.5),(1.72,2.4,1.2),31,dict(you=(1.05,.72,0),agent=(2.3,.75,0)),(.15,3.35,-.4,.95)),
 house_cu=((1.,-1.2,1.5),(2.28,.8,1.46),45,{},None),house_cu_you=((2.15,-1.2,1.5),(1.02,.75,1.42),45,{},None),house_closet=((1.6,1.5,1.3),(1.93,5,1.08),34,{},None),
 lake_wide=((.95,-4.6,1.75),(-.25,8,.95),28,{},None),lake_mid=((-.05,-.75,1.34),(0,8,1.16),32,dict(fisherman=(.42,2.35,0),you=(-.5,2.2,0)),None),
 fit_mid=((.75,-2.75,1.55),(.12,2,1.3),32,dict(gymguy=(.35,1.15,0),you=(-.85,-.75,0)),(-2.2,2.8,0,1.1)),fit_cu=((.72,-.85,1.58),(.32,1.2,1.5),45,{},None),
 street_wide=((-5.4,-8.2,1.95),(2.6,2.4,2.55),26,dict(you=(-.6,.9,0),pop=(.9,1.7,0),walk1=(-4.,1.3,0),walk2=(-1.,1.2,0),walk3=(3.,1.3,0),road=(2.,-3.5,-.12)),None))
def fl(s,u,ppm,z=0.):
    """floor point (X,Y,0) that sits at plate x fraction u and where a metre is ppm plate pixels tall"""
    H=np.linalg.inv(np.column_stack([s.P[:,0],s.P[:,1],s.P[:,3]+z*s.P[:,2]])); 
    def g(v): X=H@np.array([u*PW,v,1.]); X=X/X[2]; return float(X[0]),float(X[1]),float(z)
    a,b=None,6000.
    for v in range(0,6000,8): # first plate row whose floor point is in front of the camera
        X=g(v); w=(s.P@np.array([*X,1.]))[2]
        if w>0 and w<400: a=v; break
    for _ in range(30):
        m=(a+b)/2
        if s.ppm(*g(m))<ppm: a=m
        else: b=m
    return g(b)
def aim(s,a,h=1.1,t=0): x,y,p,_=a.root(s.T(t)); return x,y-h*p
def rootk(a,t): x,y,ppm,_=a.root(t); return x,y,ppm/100*a.look.h*a.scale
def live(a,what,t):
    """joint position from the frame just drawn (use in 'mid'/'front' props)"""
    x,y,k=rootk(a,t); p=a.rig.info.get(what) or a.rig.info.get('chest') or(0,-100); return x+p[0]*k,y+(p[1]-a.rig.q['lift'])*k if a.rig.__dict__.get('q') else y+p[1]*k,k
def mod(a,fn):
    o=a.q
    def q(t): d=o(t); fn(d,t); return d
    a.q=q; return a
def pulse(t,t0,d): u=(t-t0)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
def blab(a,t0,t1,amp=.5):
    t0,t1=a.sh.T(t0),a.sh.T(t1)
    def f(q,t):
        if t0<t<t1: q['mopen']=max(q['mopen']*.4,amp*abs(math.sin(t*11+a.rig.seed))*(.6+.4*math.sin(t*4.3))); q['hpitch']+=2.5*math.sin(t*9)
    return mod(a,f)
def chew(a,t0,t1):
    t0,t1=a.sh.T(t0),a.sh.T(t1)
    def f(q,t):
        if t0<t<t1: k=math.sin((t-t0)*15); q['mopen']=max(q['mopen'],.05+.05*k); q['mw']*=.86+.08*k; q['hpitch']+=1.2*k; q['skew']+=.35*math.sin((t-t0)*7.5)
    return mod(a,f)
def twitch(a,f,side=1):
    """one eye twitches: f(t)->0..1. Only that eye's half of the face is redrawn"""
    rig=a.rig; of=rig.face
    def face():
        k=f(rig.q['t']-a.sh.t0)
        if k<.02: return of()
        c=rig.c; m=[rig.fpt(side*1.5,la)[:2] for la in range(88,-30,-6)]; p=poly(m+[(m[-1][0]+side*200,m[-1][1]),(m[0][0]+side*200,m[0][1]-60)])
        c.save(); c.clipPath(p,sk.ClipOp.kDifference,False); of(); c.restore()
        q=rig.q; keep=dict(q); q['low']=clamp(q['low']+.55*k); q['lid']=clamp(q['lid']+.42*k); q['browd']+=side*(-5*k); q['browa']-=4*k
        c.save(); c.clipPath(p,sk.ClipOp.kIntersect,False); of()
        for i in(-1,0,1): # crow's feet jump with the twitch
            x,y,z=rig.fpt(side*39,1+i*4); x2,y2,_=rig.fpt(side*46,1+i*8)
            if z>.1: c.drawPath(poly([(x,y),(x2,y2)],False),stroke(INK,1.2,.8*k))
        c.restore(); q.update(keep)
    rig.face=face; return a
def jit(t,seed=0,rate=1.): # irregular nervous twitching
    return clamp(1.9*max(0,math.sin(t*21*rate+seed))*(math.sin(t*3.1*rate+seed*2)>-.6)*(.65+.35*math.sin(t*7.7+seed)))
def look_like(base,**k): L=copy.copy(LOOKS[base]); L.__dict__.update(k); return L
def toss(s,a,t0,T,val,hand,w=17,frm='pocket',spin=1):
    """a bill leaves the pocket on a ballistic arc and is caught by the hand"""
    t0=s.T(t0)
    def f(c,t):
        x0,y0=a.point(frm,t0); x1,y1=a.point('hand'+hand,t0+T); k=rootk(a,t)[2]; u=t-t0; g=700*k; vy=(y1-y0-.5*g*T*T)/T
        c.translate(lerp(x0,x1,u/T),y0+vy*u+.5*g*u*u); c.rotate(-20+spin*360*u/T*.5); c.scale(k,k*(.45+.55*abs(math.cos(u*11)))); PR.bill(c,val,w,bend=.5*math.sin(u*15))
    s.prop(f,'top' if a.layer else 'mid',t0,t0+T); a.hold(t0+T,hand,PR.held_bill(val,w)); s.sfx(t0,'crinkle_100' if val==100 else 'crinkle1'); return s
def pocketpop(s,a,t0,r=60): 
    t0=s.T(t0); a.do(t0,bulge=1,dur=.14,ease='snap'); s.prop(lambda c,t:PR.burst(c,*live(a,'pocket',t)[:2],t-t0,r=r,n=9),'top' if a.layer else 'mid'); return s
# ---- small props (cm)
def cookie(c,bite=0,r=5.6):
    p=sk.Path(); p.addCircle(0,-3,r)
    if bite:
        for i in range(bite): 
            b=sk.Path(); a=-1.0+i*.62; [b.addCircle(math.cos(a+j*.42)*r*(1.02-i*.05),-3+math.sin(a+j*.42)*r*(1.02-i*.05),1.9) for j in(-.5,0.4)]; b.setFillType(sk.PathFillType.kWinding); p=sk.Op(p,b,sk.PathOp.kDifference_PathOp)
    c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('dba05a')); c.save(); c.clipPath(p,True); c.drawCircle(2.2,-.4,r,fill('c08040',.35))
    for x,y in((-2.4,-5),(2,-4.4),(.2,-1),(-3.1,-1.2),(3,-.6),(-.2,-6.6)): c.drawCircle(x,y,1.05,fill('4a2320'))
    c.restore()
def hcookie(bite=0): return lambda c,a,h,g: (c.translate(0,-1),cookie(c,bite))
def tray(c,cookies,hop=lambda i:0.,w=46):
    r=sk.Rect.MakeLTRB(-w/2,-4,w/2,6); c.drawOval(r.makeOffset(0,1.8),stroke(INK,3)); c.drawOval(r.makeOffset(0,1.8),fill('8f97b8')); c.drawOval(r,stroke(INK,2.6)); c.drawOval(r,fill('e3e8f4')); c.drawOval(r.makeInset(3,1.2),fill('cbd3e8'))
    for i,(x,y) in enumerate([(-14,-1),(-5,-2.2),(5,-2),(14,-1),(-10,2),(0,2.4),(10,2),(-4.5,-4.2),(5,-4.2)]):
        if i in cookies:
            h=hop(i); c.save(); c.drawOval(sk.Rect.MakeXYWH(x-4.6,y+.2,9.2,2.6),fill('1c0f3c',.35/(1+h*.1))); c.translate(x,y+1.5-h); c.rotate(math.sin(h*.35+i*2)*min(14,h*3)); c.scale(1,.62); cookie(c); c.restore()
def splat(c,w=60,col='6e2a3c'):
    r=random.Random(4); P_=[(math.cos(i/16*6.283)*w*.5*(.72+.3*r.random()+(.22 if i%5==0 else 0)),math.sin(i/16*6.283)*w*.5*(.72+.3*r.random())) for i in range(16)]
    c.save(); c.scale(1,.30); c.drawPath(spline(P_),fill(col,.85)); c.save(); c.scale(.72,.72); c.drawPath(spline(P_),fill(mix(col,INK,.35),.55)); c.restore()
    for x,y,q in((w*.62,-w*.12,3),(-w*.66,w*.2,3.6),(w*.45,w*.52,2.4),(-w*.5,-w*.5,2)): c.drawCircle(x,y,q,fill(col,.85))
    c.restore()
def fish(c,l=16,t=0,col='8fc7d9'):
    w=math.sin(t*9)*.16; c.save(); c.rotate(90); 
    b=spline([(-l*.5,0),(-l*.2,-l*.2),(l*.18,-l*.13),(l*.34,w*l*.2),(l*.18,l*.13),(-l*.2,l*.2)]); tl=poly([(l*.28,w*l*.2),(l*.52,-l*.17+w*l),(l*.45,w*l),(l*.52,l*.17+w*l)])
    for p,cc in((tl,mix(col,INK,.18)),(b,col)): c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill(cc))
    c.drawPath(spline([(-l*.4,l*.06),(-l*.1,l*.13),(l*.22,l*.06)],False),stroke('ffffff',1.4,.6)); c.drawCircle(-l*.30,-l*.04,l*.055,fill('ffffff')); c.drawCircle(-l*.30,-l*.04,l*.03,fill(INK)); c.restore()
def dog(c,t,turn=0.,wag=1.,brow=0.,L=None):
    """sitting mutt, 60 cm, origin = floor. turn -1..1 head turn, brow = doubtful brow"""
    body=spline([(-14,-1),(-19,-14),(-12,-32),(0,-38),(11,-33),(15,-16),(13,-1)],True); col='c98f5a'; dk='8a5636'
    a=math.sin(t*11)*.45*wag; tail=limb([(-15,-6),(-24,-10-4*a),(-29,-17-14*a)],[3.4,3,2.2])
    sh=lambda p,off=4.: (c.save(),c.clipPath(p,True),c.drawPath((lambda q:(q.offset((L.dx if L else -.6)*off,(L.dy if L else -.8)*off),sk.Op(p,q,sk.PathOp.kDifference_PathOp))[1])(sk.Path(p)),fill((*(L.shade if L else(.74,.66,.89)),1),blend=sk.BlendMode.kMultiply)),c.restore())
    for p,cc in((tail,col),(limb([(-11,-4),(-15,-1)],[6.5,3.6]),col),(body,col),(limb([(4,-20),(5,-3),(8,-2)],[4,3.4,3]),col),(limb([(-3,-20),(-3,-3),(0,-2)],[4,3.4,3]),col)): c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill(cc)); sh(p)
    c.save(); c.translate(2+turn*2,-46+math.sin(t*2)*.5); c.rotate(turn*4+brow*7); hd=sk.Path(); hd.addOval(sk.Rect.MakeLTRB(-14,-13,14,12)); c.drawPath(hd,stroke(INK,3.2)); c.drawPath(hd,fill(col)); 
    c.save(); c.clipPath(hd,True); c.drawOval(sk.Rect.MakeLTRB(turn*7+1,-9,turn*7+13,5),fill('f3e2c4')); c.restore(); sh(hd)
    x=turn*6
    for sg in(-1,1): ear=limb([(sg*11,-9),(sg*17,-2),(sg*16,7+math.sin(t*3)*1)],[3.4,4.6,3.6]); c.drawPath(ear,stroke(INK,3)); c.drawPath(ear,fill(dk)); sh(ear,2)
    mz=sk.Path(); mz.addOval(sk.Rect.MakeLTRB(x-8,-1,x+8,11)); c.drawPath(mz,stroke(INK,2)); c.drawPath(mz,fill('f3e2c4')); c.drawOval(sk.Rect.MakeLTRB(x-3.4,-2.4,x+3.4,2),fill(INK)); c.drawPath(spline([(x-4,6.6+brow),(x,6),(x+4,6.6+brow)],False),stroke(INK,1.3))
    for sg in(-1,1):
        ex=x*1.1+sg*6; c.drawOval(sk.Rect.MakeLTRB(ex-2.1,-7,ex+2.1,-2),fill('251046')); c.drawCircle(ex-.6+turn*.6,-5.4,.8,fill('ffffff'))
        if brow: c.drawRect(sk.Rect.MakeLTRB(ex-2.8,-7.6,ex+2.8,-5.6+(1 if sg>0 else 0)),fill(col)); 
        c.drawPath(poly([(ex-3,-9-brow*(2.6 if sg>0 else -1.4)),(ex+3,-9-brow*(2.2 if sg>0 else -2.2))],False),stroke(dk,1.7))
    c.restore()
def barbell(c,p,q_,k,n=2,cols=('e8443a','3a3552')):
    dx,dy=q_[0]-p[0],q_[1]-p[1]; a=math.atan2(dy,dx); d=math.hypot(dx,dy); c.save(); c.translate((p[0]+q_[0])/2,(p[1]+q_[1])/2); c.rotate(math.degrees(a)); c.scale(k,k); h=d/2/k; e=h+44
    sag=lambda x:(abs(x)/e)**2*5
    pts=[(x,sag(x)) for x in np.linspace(-e,e,15)]; c.drawPath(spline(pts,False),stroke(INK,6.4)); c.drawPath(spline(pts,False),stroke('cfd6e6',3))
    for sg in(-1,1):
        for i in range(n): x=sg*(h+17+i*9); hh=(30,24,19)[i]; PR.rr(c,x-4,sag(x)-hh,8,hh*2,2.5,cols[i%2],1.7); c.drawRect(sk.Rect.MakeXYWH(x-2.6,sag(x)-hh*.8,1.6,hh*1.6),fill('ffffff',.25))
    c.restore()
def moped(c,wheel=0.,L=None):
    """cm, origin = ground under the middle; faces right. seat at (-20,-64), grips at (24,-102)"""
    for x in(-44,46):
        c.drawCircle(x,-14.5,14.5,fill(INK)); c.drawCircle(x,-14.5,12.6,fill('3a3552')); c.drawCircle(x,-14.5,7.6,fill('d7dcea')); c.drawCircle(x,-14.5,7.6,stroke(INK,1.4))
        for k in range(5): a=wheel+k*1.2566; c.drawPath(poly([(x,-14.5),(x+math.cos(a)*7.4,-14.5+math.sin(a)*7.4)],False),stroke(INK,1.7))
        c.drawCircle(x,-14.5,2.4,fill(INK)); a=wheel*1.; c.drawCircle(x+math.cos(a)*10.2,-14.5+math.sin(a)*10.2,1.2,fill('8f97b8'))
    ex=limb([(-30,-14),(-62,-16)],[3.4,3.8]); c.drawPath(ex,stroke(INK,3)); c.drawPath(ex,fill('aab2c8'))
    col='2fb7a6'; b=spline([(-64,-30),(-60,-48),(-40,-58),(-8,-56),(-4,-30),(4,-22),(22,-22),(27,-40),(20,-84),(28,-90),(36,-78),(44,-46),(62,-34),(60,-26),(44,-30),(34,-14),(8,-10),(-28,-12),(-40,-30)],True,.14)
    c.drawPath(b,stroke(INK,4)); c.drawPath(b,fill(col)); c.save(); c.clipPath(b,True); q=sk.Path(b); q.offset(L.dx*6 if L else -4,L.dy*6 if L else -5); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(b,fill((*(L.shade if L else(.74,.66,.89)),1),blend=sk.BlendMode.kMultiply)); c.restore()
    c.drawPath(spline([(-56,-40),(-38,-48),(-12,-47)],False),stroke('fbf1dc',2.6)); c.drawPath(spline([(33,-72),(38,-50),(50,-38)],False),stroke('fbf1dc',2.2))
    st=limb([(-52,-62),(-28,-65),(-4,-61)],[5,6,4.4]); c.drawPath(st,stroke(INK,3.4)); c.drawPath(st,fill('7a4320'))
    c.drawPath(poly([(27,-88),(23,-103)],False),stroke(INK,6)); c.drawPath(poly([(27,-88),(23,-103)],False),stroke('d7dcea',3)); c.drawPath(poly([(16,-103),(31,-105)],False),stroke(INK,6.6)); c.drawPath(poly([(28,-105),(34,-116)],False),stroke(INK,2.4)); c.drawCircle(35,-120,5.6,fill(INK)); c.drawCircle(35,-120,3.9,fill('cfe6f4'))
    c.drawCircle(37,-84,6.6,fill(INK)); c.drawCircle(37.6,-84,4.8,fill('fff3b0'))
def shoes(c,col='ffffff',L=None):
    for x in(-9,9):
        c.save(); c.translate(x,0); p=limb([(0,-6),(2,-5),(3,-3.6)],[5.2,5.4,4.2]); so=limb([(-3,-2),(6,-2)],[2.6,2.6]); c.drawPath(so,stroke(INK,2.8)); c.drawPath(p,stroke(INK,2.8)); c.drawPath(so,fill('ffffff')); c.drawPath(p,fill(col)); c.drawOval(sk.Rect.MakeLTRB(-3.6,-12,3.8,-8),fill('5b6fa8')); c.drawOval(sk.Rect.MakeLTRB(-3.6,-12,3.8,-8),stroke(INK,1)); [c.drawPath(poly([(-1,-7.6+i*1.8),(4.4,-7.2+i*1.8)],False),stroke('e8443a',.9)) for i in range(2)]; c.restore()
def coin(c,r,ang,tilt=0):
    """a coin seen at spin angle ang: true ellipse, edge thickness, two different sides (a profile / a star)"""
    k=math.cos(ang); w=abs(k); th=r*.20*math.sqrt(max(0,1-w*w)); s_=1 if math.sin(ang)>0 else -1; c.save(); c.rotate(tilt)
    e=lambda o,g=0:sk.Rect.MakeLTRB(-r-g,o-r*max(w,.03)-g,r+g,o+r*max(w,.03)+g)
    for g,col in((r*.09,INK),(0,'b8791f')):
        p=sk.Path(); p.addOval(e(-th/2,g)); p.addOval(e(th/2,g)); p.addRect(sk.Rect.MakeLTRB(-r-g,-th/2,r+g,th/2)); p.setFillType(sk.PathFillType.kWinding); c.drawPath(p,fill(col))
    o=th/2*(-s_ if k>0 else s_)*(1 if k>0 else 1); c.save(); c.translate(0,-th/2 if s_>0 else th/2); c.scale(1,max(w,.03)); c.drawCircle(0,0,r,fill('ffd257')); c.drawCircle(0,0,r*.84,stroke('c98a22',r*.06)); 
    if k>0: # profile with a quiff
        h=spline([(-.20,-.48),(.12,-.56),(.34,-.40),(.34,-.18),(.50,.02),(.36,.10),(.34,.28),(.12,.32),(.12,.52),(-.34,.52),(-.28,.22),(-.42,-.10)]); m=sk.Matrix.Scale(r,r); h.transform(m); c.drawPath(h,fill('d99a2c')); c.drawPath(h,stroke('9a6114',r*.05)); c.drawCircle(.18*r,-.16*r,r*.05,fill('9a6114'))
    else: c.drawPath(poly([(math.cos(a*math.pi/5-math.pi/2)*r*(.62 if a%2==0 else .27),math.sin(a*math.pi/5-math.pi/2)*r*(.62 if a%2==0 else .27)) for a in range(10)]),fill('d99a2c')); 
    c.restore(); 
    c.drawPath(poly([(-r*.5,-r*w*.5),(-r*.1,-r*w*.72)],False),stroke('ffffff',r*.10*w,.8)); c.restore()
def disco(c,r,t,sp=.5,L=None):
    p=sk.Path(); p.addCircle(0,0,r); c.drawPath(p,stroke(INK,r*.09)); c.drawPath(p,fill('8f86c8')); c.save(); c.clipPath(p,True); N=9
    for i in range(N):
        a0,a1=[-math.pi/2+math.pi*(i+x)/N for x in(0,1)]; m=max(3,int(20*math.cos((a0+a1)/2)))
        for j in range(m):
            b0,b1=[(j+x)/m*2*math.pi+t*sp for x in(0,1)]; b=((b0+b1)/2+math.pi)%(2*math.pi)-math.pi
            if abs(b)>math.pi/2+.2: continue
            q=[(math.sin(clamp(((bb+math.pi)%(2*math.pi)-math.pi) if abs(((bb+math.pi)%(2*math.pi)-math.pi)-b)<1 else b,-1.57,1.57))*math.cos(aa)*r,-math.sin(aa)*r) for bb,aa in((b0,a0),(b1,a0),(b1,a1),(b0,a1))]
            v=.5+.5*math.sin(b*3.1+i*1.7+j*2.3); lit=clamp(.45-.55*(math.sin(b)*(-(L.dx if L else -.5))+math.sin((a0+a1)/2)*((L.dy if L else -.8)))) 
            cc=mix(mix('3b2f7a','ff9adf' if (i+j)%3==0 else '9fe6ff' if (i+j)%3==1 else 'fff0c0',v*.75+.15),'ffffff',clamp(lit*.7*v)); c.drawPath(poly(q),fill(cc)); c.drawPath(poly(q),stroke('3b2a72',r*.018))
    c.restore()
def strand(c,pts,k,t,on=1.,seed=0):
    """string of bulbs along a polyline (plate px)"""
    P_=crom(pts,8,False); c.drawPath(poly(P_,False),stroke(INK,2.6*k)); cols=('ffd95a','ff6fae','6fe0ff','9dff9a')
    acc=0; step=13*k; n=0
    for a,b in zip(P_,P_[1:]):
        d=math.hypot(*(b-a)); 
        while acc<d:
            p=a+(b-a)*acc/d; col=cols[(n+seed)%4]; f=on*(.75+.25*math.sin(t*3+n*1.7))
            if f>.05: c.drawCircle(p[0],p[1]+4*k,13*k,fill(col,.30*f,blur=7*k))
            c.drawOval(sk.Rect.MakeLTRB(p[0]-2.6*k,p[1],p[0]+2.6*k,p[1]+8*k),stroke(INK,1.8*k)); c.drawOval(sk.Rect.MakeLTRB(p[0]-2.6*k,p[1],p[0]+2.6*k,p[1]+8*k),fill(mix(mix(col,INK,.4),mix(col,'ffffff',.35),f))); acc+=step; n+=1
        acc-=d
def dots(s,al=.35,n=26,sp=60,t0=None):
    """light spots of a mirror ball sweeping the room"""
    r=random.Random(7); D=[(r.uniform(-200,2100),r.uniform(40,1040),r.uniform(16,34),r.choice(['ffd9f2','c9f4ff','fff3c4'])) for _ in range(n)]
    def f(c,t):
        for x,y,q,col in D: X=(x+t*sp)%2300-200; c.save(); c.translate(X,y+math.sin(X*.002)*30); c.rotate(-14); c.drawOval(sk.Rect.MakeLTRB(-q*1.3,-q*.7,q*1.3,q*.7),fill(col,al,blur=3,blend=sk.BlendMode.kSoftLight)); c.drawOval(sk.Rect.MakeLTRB(-q*1.3,-q*.7,q*1.3,q*.7),fill(col,al*.35,blur=3,blend=sk.BlendMode.kScreen)); c.restore()
    s.prop(f,'screen',t0); return s
def party(s,sp=1.):
    b=dict(s.L0); T0=s.t0; A=((1.08,.84,1.0),(.88,.94,1.12),(1.08,.96,.86))
    def f(t):
        u=(t+T0)*sp; i=int(u/1.1); k=smooth((u/1.1-i)*2.2); c=tuple(lerp(a,b_,k) for a,b_ in zip(A[(i-1)%3],A[i%3])); return dict(dir=(.75*math.sin(u*1.15),-.75),tint=c)
    s.light(fn=f); return s
def groove(a,amp=1.,hz=2.,ph=0.):
    """dance on the beat: knees, hips and shoulders, feet stay on the floor"""
    T0=a.sh.t0
    def f(q,t): u=(t+T0)*hz*math.pi+ph; q['crouch']+=.09*amp*(1+math.cos(u*2))/2; q['sway']+=3.2*amp*math.sin(u); q['twist']+=9*amp*math.sin(u+.4); q['hroll']+=4*amp*math.sin(u+.8); q['handR'][1]+=4*amp*math.sin(u*2); q['handL'][1]+=4*amp*math.sin(u*2+1)
    return mod(a,f)
DR=.415 # matches the drum recording, which restarts with each shot
def beat(T): k=(T%DR); return math.exp(-k*11)
def drums(s,t1=None,amp=9,actors=(),lvl=-6):
    """the neighbour's drum kit: everything in the room jumps on every hit"""
    T0=0.; t1=s.dur if t1 is None else s.T(t1); n0=math.ceil(T0/DR)
    for n in range(n0,n0+40):
        t=n*DR-T0
        if t>t1: break
        s.shake(max(0,t),amp*(1.25 if n%2==0 else .8),.3)
    s.sfx(0,'drums_neighbor',lvl)
    for a in actors: mod(a,lambda q,t,a=a: q.update(lift=q['lift']+(3.0*pulse((t+T0)%DR,0,.17) if t<t1 else 0),bob=q['bob']-2.2*beat(t+T0)*(t<t1),hpitch=q['hpitch']+4*beat(t+T0)*(t<t1)))
    r=random.Random(3); P_=[(r.uniform(0,PW),r.uniform(-40,120),r.uniform(1.5,4),r.random()*DR) for _ in range(46)]
    def dust(c,t):
        for i,(x,y,q,o) in enumerate(P_):
            u=(t+T0+o*0.)%(DR*2)+(i%2)*DR; u=u%(DR*2); 
            if t<t1+.4: c.drawCircle(x,y+90*u+900*u*u*.5,q,fill('fff6e0',.55*(1-u/(DR*2))))
    s.prop(dust,'front'); return s
hopc=lambda s,t,lvl=1.: lambda i: lvl*11*max(0,math.sin(math.pi*min(1,((t-.018*(i%3))%DR)/.30)))*(.6+.4*((i*37)%5)/4)
# ================================================================ the small change
@shot('C01','c01-0.5')
def _(s):
    pl(s,'street_wide',blur=1.2); a=(2.3,1.25,0.); y=s.actor('you',a,yaw=-53,emo='smug',look=(.1,0)); d=s.dur; V=1.25; b=(a[0]-V*(d+.5),1.25,0.); y.walk(-.25,d+.25,b,swing=.8)
    k1,k2=s.T('c01:dollar'),s.T('c01:five'); X=lambda t:a[0]-V*(t+.25)
    x1=s.actor('x1',(X(k1)-.75,2.7,0.),cast=crowd_look(4),yaw=-20,emo='happy',pose='wave',look='you'); x2=s.actor('x2',(X(k2)-.85,2.7,0.),cast=crowd_look(9),yaw=20,emo='happy',look='you',pose='rest')
    x1.do(k1-.55,emo='frozen',pose='chest',dur=.25); blab(x1,k1-.5,k1+.25); x1.do(k1+.6,emo='dry',pose='rest'); x2.do(k2-.6,emo='frozen',pose='shrug',dur=.25); blab(x2,k2-.55,k2+.2); x2.do(k2+.5,emo='nervous',pose='scratch')
    y.do(k1-.35,look='x1',dur=.2); y.do(k1+.12,R=(22,0,24,'pinch',0),dur=.22,look=(-.4,-.4)); pocketpop(s,y,k1); toss(s,y,k1+.02,.36,1,'R'); y.do(k1+.7,look=(.1,0),dur=.3,emo='grin')
    y.do(k2-.4,look='x2',dur=.2); y.do(k2+.1,L=(27,-7,18,'pinch',0),dur=.22,look=(.5,-.5)); pocketpop(s,y,k2); toss(s,y,k2+.02,.40,5,'L'); y.do(k2+.6,look='cam',emo='smug',hroll=5,dur=.3)
    px,py=aim(s,y,.88); qx,qy=aim(s,y,.88,d); s.cam(0,px-40,py,3.7); s.cam(0,qx-20,qy,3.5,dur=d,ease='lin')
# ================================================================ the open house
def holdtray(s,ag,ck,lvl=0.,t1=None):
    """ck = set of cookies or fn(t)->set"""
    def f(c,t):
        a,b=live(ag,'handR',t),live(ag,'handL',t); k=a[2]; c.translate((a[0]+b[0])/2,(a[1]+b[1])/2-4*k); c.rotate(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])) if b[0]>a[0] else math.degrees(math.atan2(a[1]-b[1],a[0]-b[0]))); c.scale(k,k); tray(c,ck(t) if callable(ck) else ck,hopc(s,t,lvl*(1 if t1 is None or t<t1 else 0)))
    s.prop(f,'mid'); return s
TR=dict(R=(-1,-24,31,'open',0),L=(-1,-24,31,'open',0))
@shot('C02','c01:Then-0.10')
def _(s):
    pl(s,'house_wide'); ag=s.actor('agent',(.72,1.8,0.),yaw=-28,emo='bored',look='down',**TR); holdtray(s,ag,set(range(9)))
    y=s.actor('you',fl(s,.22,335),yaw=80,emo='curious',look=(-.3,.3),pose='pockets'); b=s.mark('you'); k=s.T('c01:walk'); D=math.dist(y.pos.v0,b); y.walk(0,max(D/1.25,s.dur-.6),b,turn=38)
    ag.do(k,emo='shock',look='you',dur=.12,lean=-3); ag.do(k+.22,emo='frozen',lean=7,dur=.25,ease='back',yaw=-36); ag.do(k+.6,emo='grin',hroll=7,L=(3,-20,38,'open',0),R=(3,-20,38,'open',0),dur=.35)
    y.do('c01:open',look='agent',emo='curious'); x,yy=aim(s,ag,.95); s.cam(0,x-300,yy,1.25); s.cam(0,x-250,yy,1.5,dur=s.dur)
@shot('C03','c01:for-0.08')
def _(s):
    pl(s,'house_cu_you',blur=4); y=s.actor('you',px=(1120,1630),ppm=800,yaw=14,emo='curious',look=(.3,-.8),crouch=.55,pose='rest'); n=3
    y.do(.05,crouch=.12,dur=.35,ease='back',emo='wow'); T0=[.42,.86,1.24]; 
    for i,t in enumerate(T0):
        y.do(t-.18,R=(-14,-13,38,'claw',0),dur=.16,look=(.35,-.9)); y.hold(t,'R',hcookie()); y.do(t+.05,R=(-8+3*i,1,28,'pinch',0),dur=.18,emo='happy' if i<2 else 'laugh',look=(-.1,-.3) if i<2 else 'cam'); y.hold(t+.24,'R',None if i<2 else hcookie(1)); s.sfx(t,'pop',-9)
        if i<2: y.do(t+.22,emo='happy',dur=.1)
    chew(y,.7,9); s.sfx(.7,'crinkle3',-4)
    def tr(c,t): c.translate(1205,1015); c.scale(9.4,9.4); tray(c,set(range(9))-{x for x,a in zip((4,5,1),T0) if t>=a})
    ag=s.actor('agent',px=(1720,1640),ppm=830,yaw=-60,layer=1,L=(-8,-24,40,'open',0),R=(-14,-24,40,'open',0),emo='smug',order=0) if 0 else None
    s.prop(tr,'front'); s.cam(0,1150,690,1.65); s.cam(0,1150,700,1.85,dur=s.dur)
@shot('C04','c02-0.12')
def _(s):
    pl(s,'house_mid'); ag=s.actor('agent',(2.12,.75,0.),yaw=-24,emo='frozen',look='cam',**TR); y=s.actor('you','you',yaw=30,emo='curious',look=(.6,.2),R=(-8,-1,28,'pinch',0)); y.hold(0,'R',hcookie(2)); chew(y,0,.5)
    ag.do('c02',look='you',emo='grin',lean=5); ag.do('c02:super',emo='frozen',look='cam',hroll=-6); ag.do('c02:quiet',emo='frozen',lean=0,look='you',dur=.15)
    y.do(.35,look=(1,.7),emo='suspicious',dur=.2); y.do('c02:super',look=(-1,.6),dur=.2,emo='worried'); y.do('c02:quiet+0.1',look='agent',emo='dry',dur=.25)
    drums(s,actors=(ag,y),amp=10); holdtray(s,ag,{0,2,3,6,7,8},1.); x,yy=aim(s,ag,1.05); s.cam(0,x-390,yy-40,1.16); s.cam(0,x-370,yy-50,1.30,dur=s.dur)
@shot('C05','c03-0.14')
def _(s):
    pl(s,'house_cu_you',blur=2); y=s.actor('you',px=(1150,1600),ppm=880,yaw=10,emo='dry',look='cam'); drums(s,actors=(y,),amp=8,lvl=-12); T0=s.t0
    def f(c,t): # the twenty dances out of the pocket, one drum hit at a time
        x,yy,k=live(y,'pocket',t); n=clamp((t+.02)/.42)*9; h=n+hopc(s,t,.55)(0); c.save(); c.clipRect(sk.Rect.MakeLTRB(x-300,yy-900,x+300,yy-3*k)); c.translate(x,yy-h*k+2*k); c.scale(k,k); c.rotate(-82+6*math.sin(t*20)); PR.bill(c,20,17); c.restore()
    s.prop(f,'mid'); y.do('c03-0.02',look=(-.25,-.9),dur=.14,emo='curious',browd=11,browh=5); y.do('c03:twenty+0.36',look='cam',emo='suspicious',browd=10,dur=.16)
    s.sfx('c03-0.02','crinkle1'); s.cam(0,1130,700,1.42); s.cam(0,1130,700,1.56,dur=s.dur)
@shot('C06','c04-0.08')
def _(s):
    pl(s,'house_wide'); P0=fl(s,.485,400); y=s.actor('you',fl(s,.395,370),yaw=34,emo='curious',look=(.2,-.9),R=(-9,-2,27,'pinch',0)); y.hold(0,'R',hcookie(3)); ag=s.actor('agent',fl(s,.60,370),yaw=-30,emo='happy',look='you',**TR); ag.do(0,dur=.01,yaw=-30)
    y.do(.02,R=(-6,-20,46,'point',8),dur=.22); y.hold(.02,'R',None); y.hold(0,'L',hcookie(3)); y.do(0,dur=.01,L=(-6,-14,26,'pinch',0)); y.do('c04:stain',lean=9,look='agent',dur=.2)
    ag.do(s.T('c04')+.35,look=(-.3,-1),emo='shock',dur=.12); ag.do('c04:stain+0.15',look='you',emo='frozen',dur=.12); holdtray(s,ag,{0,2,3,6,7,8})
    def st(c,t): x,yy=s.project(*P0); k=s.ppm(*P0)/100; c.translate(x,yy); c.scale(k,k); splat(c,58)
    s.prop(st,'back'); x,yy=aim(s,y,.72); s.cam(0,x+190,yy,1.75); s.cam(0,x+215,yy+30,1.95,dur=s.dur)
@shot('C07','c05-0.10')
def _(s):
    pl(s,'house_wide',blur=2); P0=fl(s,.47,400); ag=s.actor('agent',fl(s,.565,395),yaw=-12,emo='frozen',look='you',**TR); holdtray(s,ag,{0,2,3,6,7,8}); y=s.actor('you',fl(s,.36,400),yaw=40,emo='curious',look=(.3,-1),pose='rest',lean=8)
    def st(c,t): x,yy=s.project(*P0); k=s.ppm(*P0)/100; c.translate(x,yy); c.scale(k,k); splat(c,40)
    s.prop(st,'back'); w=(s.project(*P0)[0]-ag.root(0)[0])/(ag.root(0)[2]/100*1.06)
    def leg(q,t):
        x=smooth((t-.10)/.26); up=math.sin(math.pi*clamp((t-.10)/.26))*9; q['footR']=(lerp(8,-w+4,x),up,lerp(0,7,x)); q['crouch']+=.36*x; q['sway']-=13*x; q['side']+=7*x; q['fpitchR']=-14*math.sin(math.pi*clamp((t-.10)/.26))
    mod(ag,leg); s.sfx(.36,'money_thud',-2); s.shake(.36,7,.25); y.do(.42,look='agent',emo='suspicious',lean=0,dur=.3); ag.do('c05:stain',emo='frozen',hroll=8,dur=.2,look='you')
    x,yy=s.project(*P0); s.cam(0,x+70,yy-90,3.1); s.cam(.40,x+90,yy-90,3.0,dur=.2); s.cam(.55,x+120,yy-480,1.66,dur=.38,ease='smooth')
@shot('C08','c06-0.10')
def _(s):
    pl(s,'house_cu_you',blur=5); y=s.actor('you',px=(1100,1590),ppm=860,yaw=26,emo='suspicious',look=(.55,.1),R=(3,-31,16,'fist',0)); y.do(.02,R=(12,-3,32,'pinch',0),dur=.28,ease='back'); y.hold(0,'R',PR.held_bill(50,21)); y.do(.16,look=(-.5,-.3),emo='wow',dur=.12); y.do('c06:fifty+0.28',look=(.7,.05),emo='smug',lean=11,browd=9,dur=.25)
    s.sfx(0,'crinkle1'); s.cam(0,1100,620,1.45); s.cam(0,1120,600,1.75,dur=s.dur)
@shot('C09','c07-0.10')
def _(s):
    pl(s,'house_closet'); ag=s.actor('agent',fl(s,.50,700),yaw=4,emo='frozen',look='cam',R=(34,-6,2,'flat',20),L=(34,-6,2,'flat',20)); ag.do(0,dur=.01,poleR=(.3,-1,-.5),poleL=(.3,-1,-.5)); ag.tremble(0,9,.25); ag.do('c07:nobody',hroll=-9,emo='frozen',dur=.2); ag.do('c07:ever',hroll=0,browh=8,dur=.12); ag.do('c07:died',look=(1,.1),hroll=6,dur=.10); ag.do('c07:in-0.02',look='cam',hroll=0,dur=.12); ag.do('c07:here',emo='frozen',lean=-5,hyaw=-6,sh=9,dur=.18)
    twitch(ag,lambda t:.9*(t>s.T('c07.end'))*jit(t),1); x,yy=aim(s,ag,1.28); s.cam(0,x,yy+60,1.12); s.cam('c07:died',x,yy+10,1.55,dur=s.dur*.5,ease='lin')
@shot('C10','c08-0.12')
def _(s):
    pl(s,'house_cu_you',blur=5); y=s.actor('you',px=(1130,1600),ppm=890,yaw=12,emo='worried',look=(.5,.1),R=(3,-31,16,'fist',0)); y.do(0,R=(10,-8,33,'pinch',0),dur=min(.9,s.dur*.6),ease='smooth',look=(-.35,-.55)); y.hold(0,'R',PR.held_bill(100,21)); y.do('c08:hundred',emo='scared',sweat=.9,dur=.3); y.do('c08:hundred+0.4',look=(.75,.15),dur=.15); y.tremble('c08:hundred',9,.35)
    s.light(shade=(.60,.52,.86)); s.sfx(0,'crinkle_100',-4); s.cam(0,1130,620,1.5); s.cam(0,1130,600,1.72,dur=s.dur,ease='lin')
def pair(s):
    pl(s,'house_closet'); y=s.actor('you',fl(s,.13,800),yaw=30,emo='worried',look='agent',L=(-10,-6,27,'pinch',0)); y.hold(0,'L',hcookie(3)); ag=s.actor('agent',fl(s,.36,780),yaw=-22,emo='frozen',look='you',**TR); return y,ag
@shot('C11','c09-0.08')
def _(s):
    y,ag=pair(s); holdtray(s,ag,{0,2,3,6,7,8}); k='c09:look'
    for i,a in enumerate((y,ag)): a.do(s.T(k)-.12+i*.05,look=(1.05,.12),emo='scared',yaw=46 if i==0 else -4,dur=.34)
    ag.do(s.T(k)+.5,emo='nervous',dur=.3); s.light(shade=(.60,.52,.86)); x,yy=aim(s,ag,1.12); s.cam(0,max(900,x-60),yy,1.16); s.cam(0,max(900,x+10),yy,1.28,dur=s.dur,ease='lin')
GAP=(907,560); GW=21
@shot('C12','c09:at-0.05')
def _(s):
    pl(s,'house_closet'); gx,gy=GAP; s.cam(0,gx+170,gy+40,1.25); s.cam(0,gx+60,gy,2.7,dur=s.dur*.8,ease='in'); s.sfx(.25,'door_creak'); s.light(shade=(.60,.52,.86))
    def eye(c,t):      # somebody is home: one eye opens in the gap, looks at you, thinks better of it
        o=smooth((t-.42)/.14)*(1-smooth((t-s.dur+.24)/.10)); o*=1-math.exp(-((t-.80)/.045)**2)
        if o<.04: return
        c.save(); c.clipRect(sk.Rect.MakeLTRB(gx-GW,0,gx+GW,PH)); c.translate(gx,gy); c.scale(1,max(.05,o)); c.drawOval(sk.Rect.MakeLTRB(-25,-21,25,21),fill('fff3cf')); u=-7*smooth((t-.58)/.1)+13*smooth((t-.86)/.08); c.drawCircle(u,2,10,fill('2a1450')); c.drawCircle(u-3,-2,3.2,fill('ffffff')); c.restore()
    s.prop(eye,'mid')
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1050,[sk.Color(8,4,30,0),sk.Color(8,4,30,int(190*smooth(t/1.0)))],[.25,1]))),'screen')
@shot('C13','c10-0.12')
def _(s):
    y,ag=pair(s); n={0,2,3,6,7,8}; k=s.T('c10:cookie'); 
    for a in(y,ag): a.do(0,dur=.01,look=(1.05,.12),emo='scared',yaw=40 if a is y else -8)
    holdtray(s,ag,lambda t:n|{4} if t>k else n); y.do(k-.55,L=(3,-15,42,'pinch',0),dur=.5,ease='smooth'); y.hold(k,'L',None); y.do(k+.12,L=(8,-14,26,'open',0),dur=.3,emo='nervous'); y.do(k+.5,L=(6,-40,8,'relax',0),dur=.3)
    b=fl(s,-.05,800); ag.do(k+.2,look='you',emo='worried',dur=.25); D=math.dist(y.pos.v0,b); T=D/.95
    back_walk(y,k+.45,k+.45+T,b,.40); x,yy=aim(s,ag,1.0); x=max(900,x-60); s.cam(0,x,yy,1.22); s.cam(0,x,yy,1.16,dur=s.dur); s.light(shade=(.60,.52,.86)); s.sfx(k,'pop',-14)
def back_walk(a,t0,t1,to,step=.42):
    """backs away without turning round: heel-to-toe reversed, feet planted"""
    s=a.sh; p0=a.pos.at(t0); D=math.dist(p0[:2],to[:2]); n=max(1,round(D/step)); T=(t1-t0)/n; yaw=a.tr['yaw'].at(t0); mv=s.dir_yaw((to[0]-p0[0],to[1]-p0[1])); r=math.radians(mv-yaw); fw,sd=math.cos(r),math.sin(r); cm=100/a.look.h/a.scale
    a.pos.key(t0,tuple(to),t1-t0,'lin')
    def f(q,t):
        if not t0<=t<=t1: return
        u=(t-t0)/T; d=D*(t-t0)/(t1-t0); st=D/n
        for i,h in enumerate('RL'):
            # foot world offsets: each foot moves every other step
            m=math.floor((u+i)/2); fr=(u+i)-2*m; prev=max(0,(2*m-i-1+1)*st) ; tgt=min(D,prev+2*st); x=prev if fr<1 else lerp(prev,tgt,smooth(fr-1)); 
            if m*2-i<0: x=0 if fr<1 else lerp(0,st,smooth(fr-1))
            o=(x-d+st*.2)*cm; q['foot'+h]=((7-sd*o) if h=='R' else (7+sd*o),(6*math.sin(math.pi*(fr-1)) if fr>=1 else 0),fw*o)
        q['bob']-=1.2*abs(math.sin(u*math.pi)); q['lean']+=3
    return mod(a,f)

# ================================================================ the theory
def benchbill(s,spots,fn):
    """bills dropped on the bench top: spots = (t,x,y,val,rot); they fall a hand's height and settle"""
    def f(c,t):
        for tt,x,y,v,r_ in spots:
            u=t-tt
            if u<0: continue
            h=max(0,70-.5*2600*u*u); c.save(); c.translate(x+(h*.12 if h else 0),y-h); c.rotate(r_+(h*.2)); c.scale(1,.42); c.drawRect(sk.Rect.MakeXYWH(-62,-24+h*1.2,124,54),fill('1c0f3c',.35,blur=6)); PR.bill(c,v,122,bend=.25*(h/70),ink=2.6); c.restore()
    s.prop(f,'front'); return s
@shot('C14','c11-0.12')
def _(s):
    pl(s,'shop_bench'); y=s.actor('you','pop',yaw=4,emo='smug',look=(-.3,-.8),R=(-8,-20,34,'pinch',0),L=(-10,-24,28,'relax',0)); py=1010; n=[]; r=random.Random(2)
    n=[(-9,850,905,1,-7),(-9,900,926,1,5),(.10,868,950,5,-3),(-9,1160,948,20,6),(.95,1185,968,50,-5),(1.75,1545,942,100,4)]
    benchbill(s,n,None)
    for t,x in((.10,-26),(.95,2),(1.75,24)):
        if t>0: y.do(t-.22,R=(-x*.9-4,-14,36,'pinch',0),dur=.18,look=(x/26,-.9)); y.do(t,R=(-x*.9-4,-19,37,'open',0),dur=.10); s.sfx(t+.2,'bills_flutter',-8)
    y.do(1.95,emo='proud',look='cam',R=(4,18,16,'point',-150),dur=.35,hroll=-5); y.nod(2.35,1,6)
    x,yy=aim(s,y,1.12); s.cam(0,x,yy+60,1.6); s.cam(0,x,yy+30,1.85,dur=s.dur)
@shot('C15','c11:Small-0.10')
def _(s):
    pl(s,'shop_cu_bench'); y=s.actor('you',px=(1050,1560),ppm=840,yaw=8,emo='curious',look=(-.35,-.25),R=(12,-4,34,'pinch',0)); y.hold(0,'R',lambda c,a,h,g:(c.translate(-7,-9),c.rotate(-10),PR.bill(c,1,13,bend=.3*math.sin(a.q['t']*3))))
    y.do(.05,hpitch=7,lean=6,emo='curious',lid=.34,low=.3,dur=.3); y.do('c11:lies',L=(-6,-4,34,'pinch',0),dur=.3,emo='smug',look=(-.1,-.1)); y.do('c11:lies+0.25',look='cam',browd=9)
    s.cam(0,1050,600,1.5); s.cam(0,1040,590,1.8,dur=s.dur)
def lampface(s,ppm=880,**k):
    """lit from below by the bench lamp: the shadow climbs up the face and a giant shadow leans over the shelves"""
    pl(s,'shop_cu_bench',blur=3,grade=dict(sat=.95,contrast=1.05,bright=.02)); y=s.actor('you',px=(1150,1600),ppm=ppm,yaw=-6,**k)
    def shad(c,t):
        x,yy,kk=rootk(y,t); g=Actor(y.name,y.look,y.rig.seed); p=sk.Paint(); p.setColorFilter(sk.ColorFilters.Matrix([0,0,0,0,.05, 0,0,0,0,.02, 0,0,0,0,.12, 0,0,0,.62,0])); p.setImageFilter(sk.ImageFilters.Blur(9,9)); w=1+.02*math.sin(t*9)
        c.saveLayer(sk.Rect.MakeLTRB(-600,-900,PW+600,PH+400),p); c.translate(x+430+14*math.sin(t*2),yy+470); c.scale(kk*1.5*w,kk*1.5*w); g.draw(c,dict(y.q(t),propR=None,propL=None),Light(amount=0),pitch=.1); c.restore()
    s.prop(shad,'back'); s.light(shade=(.42,.32,.60),tint=(1.05,.90,.70),rim=(1.,.72,.36)); y.do(0,dur=.01,shsize=1.5); return y
@shot('C16','c11:Big-0.10')
def _(s):
    y=lampface(s,emo='curious',look=(-.2,-.5),R=(16,0,30,'pinch',0),L=(10,-26,22,'claw',0)); k=s.T('c11:bad')-.15; y.hold(0,'R',PR.held_bill(100,21))
    s.light(fn=lambda t:dict(dir=(lerp(.6,-.12,smooth(t/.5)),lerp(-.8,1.,smooth(t/.5))))); y.do(.1,emo='smug',look=(-.35,0),dur=.3); y.do(k,emo='grin',look='cam',browa=-11,lean=10,L=(18,-2,28,'claw',0),dur=.35); y.wob(k+.3,9,'bob',.8,4.5)
    s.sfx(.05,'pop',-4); s.cam(0,1150,640,1.35); s.cam(0,1150,600,1.72,dur=s.dur)
@shot('C17','c12-0.10')
def _(s):
    y=lampface(s,emo='grin',look=(-.8,0),R=(-13,-15,32,'flat',0),L=(-13,-18,31,'flat',0)); y.do(0,dur=.01,browa=-10,lean=9); s.L0['dir']=(-.12,1.)
    def rub(q,t): v=math.sin(t*17); q['handR'][1]+=3.2*v; q['handL'][1]-=3.2*v; q['handR'][2]+=1.5*v; q['handL'][2]-=1.5*v; q['sh']+=2+1.2*v; q['bob']+=.4*v
    mod(y,rub); y.do(.25,look=(.8,0),dur=.3); y.do(.75,look='cam',dur=.2); s.cam(0,1150,610,1.55); s.cam(0,1150,620,1.75,dur=s.dur); s.sfx(.1,'sigh_cloth',-6)
@shot('C18','c12:where-0.12')
def _(s):
    pl(s,'street_wide',blur=1.2); d=s.dur; a=(.6,1.2,0.); b=(.6-1.75*(d+.4),1.2,0.); y=s.actor('you',a,yaw=-53,emo='determined',look=(.05,0),pose='rest'); y.walk(-.2,d+.2,b,swing=1.35); y.do('c12:bad',emo='smug',look='cam',dur=.3)
    px,py=aim(s,y,.80); qx,qy=aim(s,y,.80,d); s.cam(0,px-60,py,3.6); s.cam(0,qx-30,qy,3.1,dur=d,ease='lin'); s.sfx(0,'footsteps_walk',-6)
# ================================================================ the fisherman
def lake(s,cam,blur=0,ppm=400,arm=None,fy=-22,yy=34):
    pl(s,cam,blur=blur); w=cam=='lake_wide'; f=s.actor('fisher',(.36,1.,0.) if w else (.42,2.35,0.),cast=copy.copy(LOOKS['fisher']),speaker='FISHERMAN',yaw=fy,emo='proud',look='you',pose='rest'); y=s.actor('you',(-.66,1.05,0.) if w else (-.60,2.25,0.),yaw=yy,emo='curious',look='fisher',pose='pockets'); y.order,f.order=1,2; return f,y
def dogat(s,u,ppm,turn=lambda t:0,brow=lambda t:0,wag=1.):
    X=(1.02,.72,0.) if s.pname=='lake_wide' else (1.06,2.75,0.); x,yy=s.project(*X); k=s.ppm(*X)/100; s.prop(lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(x-26*k,yy-5*k,x+24*k,yy+5*k),fill('1c0f3c',.4,blur=5*k)),c.translate(x,yy),c.scale(k,k),dog(c,t,turn(t),wag,brow(t),s.getlight(t))),'mid'); return x,yy,k
W1=lambda o,f=26,u=-10:dict(R=(o,u,f,'flat',0),L=(o,u,f,'flat',0))
@shot('C19','c13-0.12')
def _(s):
    f,y=lake(s,'lake_wide',ppm=330); x,yy,k=dogat(s,.68,330,lambda t:-1 if t<1 else -.6,wag=.8); f.do('c13:this-0.2',**W1(-3,30,-12),dur=.25); f.do('c13:big',**W1(-1,31,-10),emo='happy',dur=.15); y.do('c13:big',look=(.6,-.4),dur=.2)
    cx,cy=aim(s,f,1.0); s.cam(0,cx-130,cy-20,1.3); s.cam(0,cx-110,cy,1.6,dur=s.dur)
@shot('C20','c14-0.10')
def _(s):
    f,y=lake(s,'lake_mid',ppm=520); f.do(0,dur=.01,**W1(-1,31,-10),emo='suspicious',look='down'); f.do('c14:no',**W1(4,28,-6),emo='proud',look='you',dur=.12); f.do('c14:this-0.15',yaw=-8,dur=.3); f.do('c14:this-0.1',**W1(27,20,-3),emo='yell',lean=-4,dur=.26,ease='snap'); f.do('c14:big',emo='grin',dur=.1)
    y.do('c14:this',lean=-9,shiftb=-3,emo='shock',look=(.7,-.2),dur=.18); y.do('c14:big+0.1',emo='dry',look='fisher',dur=.3); cx,cy=aim(s,f,1.12); s.cam(0,cx-290,cy,1.22); s.cam('c14:this-0.1',cx-290,cy,1.12,dur=.3,ease='back'); s.sfx('c14:this-0.1','whoosh_fast',-8)
@shot('C21','c15-0.10')
def _(s):
    f,y=lake(s,'lake_mid',ppm=520,fy=-6); br=[0.]; k2=s.T('c15:two'); k3=s.T('c15:dog'); f.do(0,dur=.01,**W1(27,20,-3),emo='grin',look='you'); f.do(k2-.22,**W1(44,6,2),emo='yell',look='cam',dur=.35,ease='snap'); f.do('c15:dog-0.1',emo='laugh',**W1(47,2,14),dur=.25,lean=-8)
    f.a0=22.5; mod(f,lambda q,t:setattr(f.rig.look,'arm',lerp(22.5,30,EASE['back']((t-k2+.2)/.35)))) # the arms grow with the story
    # his hand lands on your cheek and shoves you out of the way
    t=k2-.02; y.do(t,look=(-.4,.2),emo='shock',dur=.1,lean=-6,side=13,hroll=16,hyaw=-22,ease='snap',mw=.6); y.do(t+.5,emo='dry',dur=.2,look=(.9,.2)); y.hold(0,'R',None); s.sfx(t,'money_thud',-5)
    dogat(s,.735,520,lambda t:clamp((k3-t+.3)*6,-1,0) if 0 else (-1 if t<k3+.15 else lerp(-1,0,smooth((t-k3-.15)/.25))),lambda t:smooth((t-k3-.1)/.2),wag=.25)
    cx,cy=aim(s,f,1.05); s.cam(0,cx-90,cy+40,1.10); s.cam(0,cx-60,cy+50,1.05,dur=.8)
@shot('C22','c16-0.10')
def _(s):
    f,y=lake(s,'lake_mid',ppm=520); f.do(0,dur=.01,yaw=-30,emo='proud',look='cam',pose='hips',R=(14,8,30,'fist',0)); y.do(0,dur=.01,R=(16,-10,34,'grip',0),emo='suspicious',look=(.35,.15),L=(-6,-40,8,'relax',0)); y.hold(0,'R',PR.fan((20,10,5),17))
    k=s.T('c16:one')
    def line(c,t):
        x,yy,kk=live(f,'handR',t); a=.16*math.sin(t*4.2)*math.exp(-t*.25); L_=19*kk; x2,y2=x+math.sin(a)*L_,yy+math.cos(a)*L_; c.drawPath(poly([(x,yy),(x2,y2)],False),stroke('fbf1dc',1.0*kk)); c.translate(x2,y2+3.4*kk); c.rotate(-math.degrees(a)); c.scale(kk,kk); fish(c,9,t)
    s.prop(line,'front'); y.do(.35,look=(.95,-.15),dur=.25); y.do(k-.05,look='cam',emo='dry',dur=.2); y.do(k+.3,hroll=5); dogat(s,.70,520,lambda t:-1 if t<k else 0,lambda t:smooth((t-k)/.2),wag=.15)
    s.sfx(0,'crinkle1'); cx,cy=aim(s,f,1.05); s.cam(0,cx-120,cy+20,1.16); s.cam(0,cx-120,cy+20,1.26,dur=s.dur)
# ================================================================ the gym
def lift(s,g,t1=1e9,tremb=.55,n=2):
    """overhead barbell: real load -> knees, elbows, shoulders and bar shake together"""
    g.do(0,dur=.01,R=(17,34,4,'fist',0),L=(17,34,4,'fist',0),poleR=(1,-.2,-.3),poleL=(1,-.2,-.3)); T0=s.t0
    def f(q,t):
        if t<t1: v=math.sin((t+T0)*37)*tremb; w=math.sin((t+T0)*2.7); q['handR'][1]+=v+1.6*w; q['handL'][1]+=-v+1.6*w-1.5*math.sin((t+T0)*1.9); q['sway']+=v*.5+1.2*math.sin((t+T0)*1.9); q['crouch']+=.05+.03*w; q['sh']+=3; q['bob']+=v*.3
    mod(g,f); g.feet=((13,0,2),(13,0,-2))
    def bar(c,t):
        if t<t1: a,b=g.point('handR',t),g.point('handL',t); k=rootk(g,t)[2]; barbell(c,a if a[0]<b[0] else b,b if a[0]<b[0] else a,k,n)
    s.prop(bar,'back'); return g
@shot('C23','c17-0.12')
def _(s):
    pl(s,'fit_mid'); g=s.actor('gymguy',(.30,1.35,0.),scale=1.13,yaw=-14,emo='frozen',look='you',speaker='GYMGUY'); lift(s,g); g.do(0,dur=.01,sweat=.8); y=s.actor('you',fl(s,.23,660),yaw=125,emo='curious',look='gymguy',pose='rest',layer=1); y.do('c17:cancel',lean=-4,emo='suspicious',dur=.3); y.do('c17:any-0.05',look=(.9,.7),dur=.25)
    x,yy=aim(s,g,1.2); s.cam(0,x-200,yy+20,1.12); s.cam(0,x-180,yy,1.24,dur=s.dur)
@shot('C24','c17:any-0.08')
def _(s):
    pl(s,'fit_cu',blur=3); g=s.actor('gymguy',px=(1150,1600),ppm=760,yaw=-14,emo='frozen',look='cam',speaker='GYMGUY'); lift(s,g,tremb=.8); g.do(0,dur=.01,sweat=1,blush=.8); g.do('c17:time',hroll=6,browh=8,dur=.2); twitch(g,lambda t:jit(t,0)*smooth((t-.12)/.3),1); x=1150; s.cam(0,x,600,1.5); s.cam(0,x,560,1.85,dur=s.dur,ease='lin')
@shot('C25','c18-0.12')
def _(s):
    pl(s,'fit_mid'); g=s.actor('gymguy',(.30,1.35,0.),scale=1.13,yaw=-20,emo='frozen',look='you',speaker='GYMGUY',order=1); lift(s,g,t1=.10); g.do(.10,R=(20,16,10,'open',0),L=(20,16,10,'open',0),dur=.25); g.do(.62,pose='hips',dur=.4); g.do(.45,emo='grin',dur=.2)
    y=s.actor('you',fl(s,.235,640),yaw=52,emo='shock',look='gymguy',pose='rest',layer=1); X,Y,k0=rootk(g,0); a,b=g.point('handR',.05),g.point('handL',.05); my=(a[1]+b[1])/2; PM=g.root(0)[2]; fy=Y-.32*PM*.8; hh=fy-my; T=math.sqrt(2*hh/(9.81*PM)); T1=.10+T
    def bar(c,t):
        u=t-.10
        if u<0: return
        if u<T: z=my+.5*9.81*PM*u*u
        else:
            v=u-T; e=.24; b1=T*e*2; z=fy-max(0,(9.81*PM*T*e)*v-.5*9.81*PM*v*v) if v<b1 else fy-max(0,(9.81*PM*T*e*e)*(v-b1)-.5*9.81*PM*(v-b1)**2)
        c.drawOval(sk.Rect.MakeLTRB(X-90*k0,Y-9*k0,X+90*k0,Y+3*k0),fill('1c0f3c',.4*clamp((z-my)/hh),blur=5*k0)); r=3*math.sin(u*30)*math.exp(-u*5) if u>T else 0; barbell(c,(X-24*k0,z+r),(X+24*k0,z-r),k0)
    s.prop(bar,'back'); s.shake(T1,30,.5); s.shake(T1+T*.48,9,.3); s.sfx(T1,'money_thud',2)
    y.jump(T1,.07,.24); g.jump(T1+.01,.03,.16); 
    def puff(c,t):
        u=t-T1
        if 0<u<.7:
            for i in range(14): a_=(i-6.5)/6.5; c.drawCircle(X+a_*(70+90*(1-math.exp(-u*5)))*k0,Y-(4+abs(math.sin(i*2.3))*14*(1-math.exp(-u*4)))*k0,(11+20*u)*k0*(.7+.3*math.sin(i*1.9)),fill("e9dccb",.36*(1-u/.7),blur=6*k0))
    s.prop(puff,'mid'); pocketpop(s,y,T1+.05); toss(s,y,T1+.06,.48,100,'R',w=19); y.do(T1+.1,R=(15,-9,32,'pinch',0),dur=.3,look=(-.3,0)); y.do(T1+.55,emo='wow',look=(-.5,-.2),dur=.15)
    x,yy=aim(s,g,1.0); s.cam(0,x-200,yy+20,1.12); s.cam(T1+.1,x-330,yy+20,1.36,dur=.6)
@shot('C26','c18:His-0.10')
def _(s):
    pl(s,'fit_cu',blur=8); g=s.actor('gymguy',px=(1130,2230),ppm=1180,yaw=-12,emo='frozen',look='cam',pose='hips'); g.do(0,dur=.01,sweat=0,mopen=.28); g.quiet(); twitch(g,lambda t:jit(t,2.,1.1)*(t>.25),1); g.do('c18:says-0.1',hroll=-5,hpitch=4,dur=.25)
    s.cam(0,1130,640,1.7); s.cam('c18:eye-0.1',1215,585,2.9,dur=.45); s.cam('c18:he',1130,650,1.75,dur=.4); s.sfx(.3,'crinkle2',-6)
GV=[dict(cast=lambda:look_like('gymguy',top='f0a63a',hair='c98a3c',hairhi='f0c070',style='swoop',skin='fdf6ea'),bill=20,yaw=-10,u=.5,g=dict(tint=(1.05,.95,.85)),emo='frozen'),
    dict(cast=lambda:look_like('gymguy',top='e2574c',style='cap',hat='3a3552',skin='8c5a3c',stache=1),bill=50,yaw=12,u=.5,g=dict(tint=(.85,1.,1.12)),emo='frozen'),
    dict(cast=lambda:look_like('gymguy',top='7a5bc0',style='bun',hair='b04a2c',hairhi='e07a50',fem=1,lash=1,sw=20,skin='f6dcc0'),bill=100,yaw=-14,u=.5,g=dict(tint=(1.12,.88,1.)),emo='frozen'),
    dict(cast=lambda:look_like('gymguy',top='4f9d5a',style='bald',hair='6b4a38',skin='e3b088',belly=3,stache=1),bill=100,yaw=8,u=.5,g=dict(tint=(.98,1.08,.86)),emo='frozen')]
for i,(anc,v) in enumerate(zip(('c18b-0.10','c18b:tour-0.04','c18b:more-0.10','c18b:gyms-0.04'),GV)):
    def _(s,i=i,v=v):
        pl(s,('fit_mid','fit_cu')[i%2],blur=5,grade=v['g'],fg=False); s.flip=bool(i%2); L=v['cast'](); g=s.actor('gym%d'%i,px=(1390,1560),ppm=690,cast=L,yaw=-22,emo='frozen',look='cam',speaker='NOBODY'); 
        g.do(0,dur=.01,**[dict(R=(-6,-10,38,'thumb',0),L=(3,-33,3,'fist',0)),dict(R=(-22,-17,17,'flat',0),L=(-20,-21,21,'relax',0)),dict(R=(22,18,6,'fist',0),L=(22,18,6,'fist',0)),dict(R=(14,-14,30,'open',-30),L=(14,-14,30,'open',-30))][i]); blab(g,0,.5,.45); twitch(g,lambda t:jit(t+i*.37,i*1.3,1.25),1 if i%2 else 1)
        y=s.actor('you',px=(860,1590),ppm=650,yaw=22,emo=('curious','smug','grin','laugh')[i],look='cam',R=(27,1,24,'grip',0)); vals=((20,),(20,50),(20,50,100),(20,50,100,100,100))[i]; y.hold(0,'R',PR.fan(vals,19)); y.do(0,dur=.14,ease='snap',lean=6); s.sfx(0,'crinkle_100' if i>1 else 'crinkle1',-2+i)
        s.cam(0,1090,650,1.38); s.cam(0,1090,650,1.52,dur=s.dur,ease='out')
    shot('C27'+'abcd'[i],anc)(_)
# ================================================================ back to the bleachers
def flash(s):
    s.grade(sat=.78,sepia=.22,contrast=.96,bright=.03); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[sk.Color(255,238,205,0),sk.Color(255,232,196,0),sk.Color(255,228,190,150)],[0,.55,1]))),'screen'); return s
SE={'you':(2.55,1.33,.47),'nora':(3.45,1.33,.47)}
@shot('C28','c19-0.10')
def _(s):
    s.plate('bleach_two'); flash(s); y=s.actor('you',SE['you'],sit=.38,yaw=14,order=2,emo='neutral',pose='lap',look='nora'); n=s.actor('nora',SE['nora'],sit=.38,yaw=-14,order=3,emo='nervous',pose='mid',look=(.5,-.3))
    n.do(.2,emo='disgust',hroll=-7,lean=-5,dur=.2); n.do(.75,emo='shy',pose='clasp',hroll=0,lean=0,look='down',dur=.4); pocketpop(s,y,.95); y.do(.95,look='down',emo='curious',dur=.2)
    s.cam(0,.505,.41,1.5); s.cam(0,.505,.41,1.66,dur=s.dur); s.fade(0,.30,.7,0,'fff0d4')
@shot('C29','c19:and-0.06')
def _(s):
    s.plate('bleach_cu_r',blur=3); flash(s); n=s.actor('nora',px=(1230,1560),ppm=860,yaw=-20,emo='gentle',look=(-.75,.1),pose='clasp'); n.do(0,dur=.01,blush=.9); n.do('c19:hundred+0.1',look=(-.1,-.85),emo='sad',dur=.35); n.do('c19:from',look=(-.7,.05),emo='gentle',dur=.35); n.do('c19:nora',hroll=6,hpitch=3,dur=.5)
    s.cam(0,1220,560,1.4); s.cam(0,1200,550,1.62,dur=s.dur,ease='lin')
@shot('C30','c19:You-0.10')
def _(s):
    s.plate('bleach_two',blur=2); flash(s); y=s.actor('you',SE['you'],sit=.38,yaw=6,order=3,emo='curious',R=(14,-3,30,'pinch',0),look=(-.3,-.35)); y.hold(0,'R',PR.held_bill(100,19)); n=s.actor('nora',SE['nora'],sit=.38,yaw=-20,order=2,emo='gentle',pose='clasp',look='you'); n.do(0,dur=.01,blush=.7)
    k=s.T('c19:ew'); y.do('c19:figure',emo='suspicious',hroll=6,dur=.3); y.do(k-.12,emo='smug',look='cam',R=(24,-10,18,'open',-60),L=(20,-14,16,'open',-50),sh=6,hroll=-5,dur=.25); y.hold(k-.12,'R',None); y.hold(k-.12,'L',None)
    y.do(k+.35,sh=0,pose='lap',emo='warm',look=(-.7,.2),dur=.4); n.do(k+.2,look=(.4,-.9),emo='sad',dur=.6,hyaw=14)
    x,yy=aim(s,y,.98); s.cam(0,x+150,yy,2.0); s.cam(0,x+190,yy,2.2,dur=s.dur,ease='lin'); s.sfx(k-.12,'bills_flutter',-10)
# ================================================================ rich
def cashbox(s,items,rest):
    """bundles and loose bills dropped into the hollow television. items=(t,X,val,n) fall to a pile; positions in world metres on the cabinet floor"""
    A,B=s.mark('cash_spot_l'),s.mark('cash_spot_r'); pt=lambda u,h,b=0:s.project(lerp(A[0],B[0],u),lerp(A[1],B[1],u)+b,A[2]+h); k=s.ppm(*A)/100
    H={}
    def pile(i,u,lay): return .0+lay*.052
    def f(c,t):
        for (tt,u,lay,v,rot) in rest+items:
            a=t-tt
            if a<0: continue
            z0=.44; z1=pile(0,u,lay); T=math.sqrt(2*(z0-z1)/9.81); 
            if a<T: z=z0-.5*9.81*a*a; ro=rot+(1-a/T)*14
            else: b=a-T; T2=.09; z=z1+max(0,.5*9.81*T2*b-.5*9.81*b*b); ro=rot
            x,y=pt(u,z,.0); c.save(); c.translate(x,y-3*k); c.rotate(ro); PR.stack(c,v,15*k*1.05,5); c.restore()
    s.prop(f,'mid'); return pt,k
def shopnight(s): s.L0.update(shade=(.46,.36,.60)); return s
@shot('C31','c20-0.10')
def _(s):
    pl(s,'shop_wide',grade=dict(tint=(.82,.80,.95),bright=-.03)); m=s.mark('tv_side'); p=s.actor('pop','pop',yaw=14,emo='determined',look='down',pose='work',speaker='NOBODY'); p.hold(0,'R',PR.screwdriver); 
    def wk(q,t): q['wristR']+=22*math.sin(t*7); q['handR'][0]+=.8*math.sin(t*7)
    mod(p,wk); b=(m[0]+.42,m[1]-.15,0.); a=(m[0]+2.7,m[1]-.75,0.); y=s.actor('you',a,yaw=-85,emo='nervous',look='pop',layer=1,L=(-14,-14,20,'grip',0),R=(-12,-18,20,'grip',0)); D=math.dist(a,b)
    bag=lambda c,ac,h,g:(c.translate(-1,3),PR.fan((100,20,50,100,5),15)(c,ac,h,g)); y.hold(0,'R',bag); y.hold(0,'L',PR.fan((20,100,100),15)); y.do(0,dur=.01,yaw=-80,crouch=.10); T=max(s.dur-.45,D/1.35); y.walk(-.25,T,b,stride=.36,turn=-150); y.do('c20:thousand',look='pop',emo='scared',dur=.2); p.do('c20:nineteen',look='up',dur=.3); p.do('c20:thousand+0.2',look='down')
    s.sfx(.2,'seat_creak',-6); x,yy=s.project(*m); s.cam(0,x+560,yy-330,1.5); s.cam(0,x+420,yy-320,1.7,dur=s.dur)
@shot('C32','c20:stuffed-0.10')
def _(s):
    pl(s,'shop_tv'); rest=[(-9,u,l,v,r_) for l,row in enumerate([(.02,.21,.40,.60,.80,.99),(.10,.31,.52,.72,.92),(.04,.25,.45,.66,.88),(.14,.36,.80)]) for u,v,r_ in zip(row,(100,20,100,50,100,20),(3,-4,2,-2,5,-3))]
    add=[(.10,.58,3,100,-3),(.55,.26,4,100,4),(.95,.48,4,50,-5),(1.30,.70,4,100,3),(1.62,.38,5,100,-2)]; pt,k=cashbox(s,add,rest)
    y=s.actor('you',px=(760,1980),ppm=1500,yaw=80,emo='grin',look=(-.2,-.2),shadow=0,legs=0) if 0 else None
    def arm(c,t): # a sleeve reaches in over the top of the pile and lets each bundle go
        tt=max([a[0] for a in add if a[0]<=t] or [add[0][0]]); nx=next((a for a in add if a[0]>t),None); cur=[a for a in add if a[0]<=t]; u0=(cur[-1][1] if cur else .58); u1=(nx[1] if nx else .55); w=smooth((t-(nx[0]-.32))/.29) if nx else smooth((t-tt-.1)/.4); u=lerp(u0,u1,w); up=(.34*math.sin(math.pi*w) if nx else .25*w)
        x,yy=pt(u,.47+up,-.02); L=s.getlight(t); I=Ink(c,L,3.4*1.5); sh=(x+420,yy-520); el=(x+250,yy-150); wr=(x+60,yy-62)
        q=bendlimb(sh,el,wr,88,74,62); I.body(q,'d9822b',26); cu=limb([wr,(wr[0]-14,wr[1]+6)],[68,66]); I.body(cu,'fbf1dc',14)
        gr=1 if nx and t>nx[0]-.16 else (0 if t<tt+.12 else .4)
        palm=limb([(wr[0]-34,wr[1]+14),(x+2,yy+2)],[44,46]); fs=[limb([(x+4+i*21-20,yy+18),(x-6+i*21-20,yy+52-14*gr),(x-8+i*20-20+18*gr,yy+84-26*gr)],[16,15,13]) for i in(2,1,0)]
        if nx and w>.5: c.save(); c.translate(x,yy+78); PR.stack(c,nx[3],15*k*1.05,5); c.restore()
        for g in fs: I.outline(g,4.2)
        I.outline(palm,4.8); [ (c.drawPath(g,fill(SKIN)),I.shadow(g,8)) for g in fs]; c.drawPath(palm,fill(SKIN)); I.shadow(palm,16)
    s.prop(arm,'front'); [s.sfx(a[0]+.33,'money_thud',-7) for a in add]; 
    x,yy=pt(.5,.33); s.cam(0,x+40,yy-10,1.32); s.cam(0,x+40,yy-10,1.46,dur=s.dur)
@shot('C33',"c20:pop's-0.45")
def _(s):
    pl(s,'shop_wide',blur=2); m=s.mark('tv_side'); b=(m[0]+.30,m[1]-.35,0.); y=s.actor('you',b,yaw=16,emo='frozen',look=(.9,.2),layer=1,R=(16,-28,-2,'flat',-40),L=(10,-26,4,'flat',-30)); y.do(0,dur=.01,sweat=.6); p=s.actor('pop','pop',yaw=-42,emo='suspicious',look=(-.8,0),speaker='NOBODY',pose='rest')
    k=s.T("c20:pop's"); y.do(k,emo='grin',look='cam',dur=.12); y.do(k+.12,emo='frozen',look=(.9,.2),dur=.15); p.do(k+.25,browd=10,hroll=6,dur=.3)
    x,yy=aim(s,y,1.0); qx,_=aim(s,p); s.cam(0,(x+qx)/2-60,yy+40,1.32); s.cam(0,(x+qx)/2-60,yy+20,1.45,dur=s.dur)
@shot('C34','c21-0.10')
def _(s):
    pl(s,'street_wide',blur=2); X=(-.2,.55,0.); x,yy=s.project(*X); k=s.ppm(*X)/100; j=s.T('c21:sneakers')-.20; T=.42; a0=(X[0]-.50,X[1]+.37,X[2]); y=s.actor('you',a0,yaw=62,cast=copy.copy(LOOKS['you']),speaker='YOU',emo='happy',look='down',pose='rest'); y.rig.look.shoe='a89a86'
    y.jump(j,.26,T); y.pos.key(j,X,T,'lin'); y.do(j-.15,R=(2,-30,-16,'fist',0),L=(2,-30,-16,'fist',0),dur=.14); y.do(j,R=(16,-6,20,'open',0),L=(16,-6,20,'open',0),dur=.2); y.do(j+T,pose='rest',dur=.3)
    def sh(c,t):
        if t<j+T-.03: c.drawOval(sk.Rect.MakeLTRB(x-22*k,yy-4*k,x+24*k,yy+4*k),fill('1c0f3c',.4,blur=3*k)); c.translate(x,yy); c.scale(k*.98,k*.98); shoes(c,'ffffff')
        elif y.rig.look.shoe!='ffffff': y.rig.look.shoe='ffffff'
    def shoeset(q,t): y.rig.look.shoe='ffffff' if t>=j+T-.03 else 'a89a86'
    mod(y,shoeset); s.prop(sh,'back')
    def sp(c,t):
        u=t-j-T
        if 0<u<.8:
            for i,(dx,dy) in enumerate(((-26,-16),(20,-26),(30,-8),(-10,-34),(6,-14))): r=9*pulse(u,.05*i,.42)*k; PR.sparkle(c,x+dx*k,yy+dy*k,r) if r>1 else 0
            for i in range(10): a=(i-4.5)/4.5; c.drawCircle(x+a*(20+34*(1-math.exp(-u*6)))*k,yy-(1+5*u)*k,(6+9*u)*k,fill('efe3d0',.28*max(0,1-u/.5),blur=3*k))
    s.prop(sp,'mid'); s.sfx(j+T,'money_thud'); s.sfx(j+T+.08,'magic_shimmer',-8); s.shake(j+T,6,.2); s.cam(0,x-20*k,yy-46*k,5.4); s.cam(0,x,yy-38*k,6.3,dur=s.dur)
def rider(s,y,X0,X1,t0,t1,ease='lin',face=1,sq=1.):
    """you on the scooter: seat, planted feet on the board, hands on the grips; wheels turn exactly as far as the ground passes"""
    f=(0,1); d=s.dir_yaw((X1[0]-X0[0],X1[1]-X0[1])); y.pos.v0=X0; y.pos.key(s.T(t0),X1,s.T(t1)-s.T(t0),ease); k100=100
    def m(c,t):
        x,yy,ppm,_=y.root(t); k=ppm/100; P_=y.pos.at(t); D=math.dist(P_[:2],X0[:2])*100; b=.7*math.sin(t*31)*(1 if t0 is not None else 0); v=math.dist(y.pos.at(t+.04)[:2],P_[:2])/.04
        c.save(); c.translate(x+18*k*face*sq,yy); c.scale(face*sq,1); c.drawOval(sk.Rect.MakeLTRB(-64*k,-4*k,66*k,5*k),fill('160a33',.5,blur=3.5*k)); c.translate(0,b*min(1,v)*k*.6); c.scale(k,k); LL=s.getlight(t); LL.dx*=face; moped(c,D/14.5,LL)
        for i in range(7): # exhaust
            u=(t*2.4+i/7)%1
            if v>.3: c.drawCircle(-66-u*46,-17-u*13+3*math.sin(i*2),3+9*u,fill('f3ead8',.34*(1-u),blur=2))
        c.restore()
    s.prop(m,'back'); return y
RIDE=dict(sit=.655,feet=((7,26,3),(7,26,8)),R=(-2,-17,34,'grip',0),L=(-2,-17,34,'grip',0))
@shot('C35','c21:You#2-0.08')
def _(s):
    pl(s,'street_wide',blur=1); T=s.dur+.05; a=(-4.3+7.6*T,-2.0,-.12); b=(-4.3,-2.0,-.12); y=s.actor('you',a,yaw=-58,emo='laugh',look=(.05,.05),**RIDE); y.do(0,dur=.01,lean=15,wind=1.9); y.wob(0,9,'bob',.35,9); rider(s,y,a,b,0,T,face=-1,sq=.86); y.wob(0,9,'wind',.5,3.3)
    y.do('c21:scooter',R=(24,34,6,'fist',0),emo='grin',dur=.22)
    for i in range(7): tt=T*i/6; qx,qy=aim(s,y,.84,tt); (s.cam(0,qx-30,qy,5.2) if i==0 else s.cam(T*(i-1)/6,qx-30,qy,lerp(5.2,2.6,i/6),dur=T/6,ease='lin'))
    s.sfx(0,'scooter',-2)
@shot('C36','c21:pop-0.12')
def _(s):
    pl(s,'street_wide',blur=1.2); X=(.25,.75,0.); y=s.actor('you',X,yaw=70,emo='grin',look=(-.9,.1),**RIDE,cast=copy.copy(LOOKS['you']),speaker='YOU'); y.do(0,dur=.01,yaw=62); rider(s,y,X,X,-1,9) if 0 else rider(s,y,X,(X[0]+1e-6,X[1],0.),-2,-1)
    p=s.actor('pop',(-1.0,1.55,0.),yaw=48,emo='neutral',look=(.4,-.7),pose='pockets',speaker='NOBODY'); d=s.dur; p.do(.5,look=(.55,-.45),browd=5,dur=.5); p.do(d*.42,lean=9,emo='suspicious',dur=.6,look=(.15,-.75)); p.do(d*.72,lean=0,emo='neutral',look=(.7,.1),dur=.5)
    y.do(d*.30,emo='happy',dur=.3); y.do(d*.55,emo='nervous',sweat=0,look=(-.8,-.1),dur=.4); y.do(d*.80,look=(-.2,-.8),dur=.3)
    x,yy=aim(s,y,.82); s.cam(0,x-105,yy,3.5); s.cam(0,x-105,yy,3.9,dur=s.dur,ease='lin'); s.sfx(.2,'bike_pass',-14)
@shot('C37',"c21:and#1-0.10" if 0 else "c21:doesn't-0.30")
def _(s):
    pl(s,'street_wide',blur=8); p=s.actor('pop',px=(1130,1690),ppm=880,yaw=30,emo='curious',look=(.55,-.1),speaker='NOBODY'); k=s.T("c21:doesn't"); p.do(k-.05,mopen=.22,browh=4,dur=.18); p.do(k+.22,mopen=0,emo='gentle',look=(.25,-.6),dur=.28); p.do(k+.62,look=(-.5,-.1),yaw=8,emo='worried',lid=.3,dur=.5)
    s.cam(0,1130,640,1.5); s.cam(0,1130,630,1.68,dur=s.dur+.8,ease='lin')
# ================================================================ the rink
def lights_on(s,k,n=3,dark='07041c'):
    """the room is dark until the breaker clunks, bank by bank"""
    ts=[k+i*.24 for i in range(n)]
    def f(c,t): # the whole room steps up in brightness with every clunk
        a=.88
        for i,tt in enumerate(ts):
            u=t-tt
            if u>=0: lv=(.62,.34,0)[min(i,2)] if n==3 else .88*(1-(i+1)/n); a=lv+(a-lv)*max(0,1-u*9)*(1 if (u*30)%2<1 else .5)
        if a>.01: c.drawRect(sk.Rect.MakeXYWH(-600,-600,PW+1200,PH+1200),fill(dark,a))
    s.prop(f,'top'); [s.sfx(tt,'money_thud',-3+i) for i,tt in enumerate(ts)]; return s
@shot('C38','c21b-0.10')
def _(s):
    pl(s,'rink_wide'); party(s); y=s.actor('you',fl(s,.52,330),yaw=168,emo='wow',pose='rest'); k=s.T('c21b:rent')-.15; lights_on(s,k); y.do(k+.5,pose='wide',dur=.35); y.do(k+1.05,yaw=14,dur=.45,emo='laugh',look='cam'); y.do(k+1.3,pose='cheer',dur=.3); y.jump(k+1.5,.24,.46)
    x,yy=aim(s,y,1.1); s.cam(0,x,yy+20,1.9); s.cam(k,x,yy-60,1.12,dur=max(1.2,s.dur-k),ease='smooth'); dots(s,.4,t0=k+.5)
CR=[(4,'crowd1'),(9,'crowd2'),(13,'crowd3'),(21,'crowd4'),(30,None),(37,None),(44,None),(52,None)]
@shot('C39','c21b:on-0.10')
def _(s):
    pl(s,'rink_wide'); party(s); dots(s,.4); y=s.actor('you',fl(s,.50,360),yaw=6,emo='grin',look='cam',pose='wide',order=99); y.do('c21b:everybody',pose='cheer',emo='laugh',dur=.3); y.jump(s.T('c21b:everybody')+.15,.2,.42); d=s.dur
    U=[(-.06,.22,250),(-.18,.33,300),(-.30,.12,330),(1.06,.80,250),(1.16,.68,300),(1.28,.90,330),(-.12,.40,215),(1.14,.61,215)]
    for i,((u0,u1,pm),(sd,_n)) in enumerate(zip(U,CR)):
        a,b=fl(s,u0,pm),fl(s,u1,pm); D=math.dist(a,b); x=s.actor(f'x{i}',a,cast=crowd_look(sd),emo=('laugh','happy','grin','happy')[i%4],look='you',yaw=80 if u0<0 else -80); T=max(D/2.9,.6); t0=-.35+.09*i; x.walk(t0,t0+T,b,run=True,turn=30 if u0<0 else -30); x.do(t0+T+.05,pose=('cheer','wave','up','cheer')[i%4],dur=.3); x.jump(t0+T+.25+.1*(i%3),.18,.4); groove(x,.8,2.,i)
    s.cam(0,.50,.60,1.25); s.cam(0,.50,.62,1.5,dur=d); s.sfx(0,'crowd_cheer',-6)
@shot('C40','c22-0.10')
def _(s):
    pl(s,'rink_mid',blur=3); party(s); dots(s,.3); y=s.actor('you',fl(s,.50,560),yaw=0,emo='happy',look='cam',order=50); d=s.dur; groove(y,.35)
    G=[(-.03,.352,600,9,60,.05,'x1'),(1.03,.648,600,21,-60,.35,'x2'),(-.03,.262,540,30,60,.75,'x3'),(1.03,.738,540,4,-60,1.05,'x4'),(-.03,.425,480,44,60,1.45,'x5'),(1.03,.58,480,52,-60,1.7,'x6')]
    for i,(u0,u1,pm,sd,yw,t0,nm) in enumerate(G):
        a,b=fl(s,u0,pm),fl(s,u1,pm); D=math.dist(a,b); x=s.actor(nm,a,cast=crowd_look(sd),yaw=yw,emo='grin',look='you',order=60+i if pm>560 else 20-i); T=D/2.0; t0=t0-.45; x.walk(t0,t0+T,b,turn=26 if yw>0 else -26); blab(x,t0+T*.6,9,.55); h='L' if yw>0 else 'R'; x.do(t0+T,dur=.25,**{h:(6,-2,38,'flat',0)}); x.wob(t0+T+.2,9,'lean',2.5,1.7,i)
    y.do(.35,look=(-.9,0),dur=.2); y.do(.80,look=(.9,0),dur=.2,emo='curious'); y.do(1.3,look=(-.8,.2),emo='nervous',sweat=.3,dur=.2); y.do(1.8,look=(.8,.2),dur=.2); y.do('c22:known',look='cam',emo='dry',sh=6,dur=.3); y.do('c22:forever',browd=7,dur=.2)
    x,yy=aim(s,y,1.2); s.cam(0,x,yy,1.25); s.cam(0,x,yy-10,1.72,dur=d,ease='lin'); s.sfx(.2,'crowd_murmur',-8)
def buddies(s,ppm=600):
    y=s.actor('you',fl(s,.45,ppm),yaw=2,emo='dry',look='cam',order=1); c=s.actor('chase',fl(s,.575,ppm*.99),yaw=-8,emo='grin',look='cam',order=2); return y,c
NECK=(15,-1,17,'grip',18)
@shot('C41','c23-0.14')
def _(s):
    pl(s,'rink_mid',blur=3); party(s); dots(s,.3); y,c=buddies(s); b=c.pos.v0; a=fl(s,.86,594); c.pos.v0=a; c.do(0,dur=.01,yaw=-80); c.walk(-.55,.32,b,turn=-10); c.do(.02,R=(28,-24,14,'open',0),dur=.2); c.do(.28,R=(16,-10,19,'grip',18),dur=.18,ease='snap'); c.do(.62,R=NECK,dur=.4); y.do(0,dur=.01,emo='curious',look=(.7,0))
    k=.36; y.do(k,lean=3,side=-7,hroll=12,sway=-4,crouch=.06,emo='shock',look=(.3,.2),dur=.12,ease='snap'); y.do(k+.3,side=-4,hroll=8,sway=-2,crouch=.03,lean=2,emo='dry',look=(.8,.3),dur=.4); s.sfx(k,'money_thud',-4); s.shake(k,8,.25)
    c.do('c23:bro',emo='laugh',dur=.1); c.do('c23:voted',emo='grin',look='you',hroll=8,dur=.25); c.do('c23:class',look='cam',hroll=-3,L=(34,20,8,'open',0),dur=.3); c.do('c23:president',emo='proud',look='cam',dur=.2)
    for i,(kk,am) in enumerate((('c23:voted',2.2),('c23:class',1.8))): y.wob(kk,s.T(kk)+.5,'side',am,4)
    x,yy=aim(s,y,1.18); s.cam(0,x+190,yy,1.35); s.cam(.3,x+150,yy,1.55,dur=.35,ease='back'); s.cam(.8,x+150,yy-10,1.7,dur=max(.5,s.dur-.8),ease='lin')
@shot('C42','c24-0.10')
def _(s):
    pl(s,'rink_mid',blur=9); party(s); y=s.actor('you',px=(1050,1610),ppm=840,yaw=4,emo='dry',look='cam',order=1); c=s.actor('chase',px=(1500,1650),ppm=850,yaw=-14,emo='grin',look=(.1,.1),order=2,R=NECK,L=(5,-40,8,'relax',0)); y.do(0,dur=.01,hroll=7,side=-3)
    k=s.T('c24.end'); c.do(s.T('c24:run'),emo='frozen',sweat=.5,look=(-.75,0),dur=.12); y.do(k-.02,R=(20,-2,30,'pinch',0),dur=.22,ease='back'); y.hold(k-.3,'R',PR.held_bill(20,19)); s.sfx(k-.05,'crinkle1'); s.cam(0,1190,610,1.42); s.cam(0,1190,600,1.55,dur=s.dur)
# ================================================================ the coin
def slush(c,a=None,h=None,g=0,full=0):
    p=poly([(-5,-12),(5,-12),(3.8,4),(-3.8,4)]); c.drawPath(p,stroke(INK,2.8)); c.drawPath(p,fill('dff1ff')); c.save(); c.clipPath(p,True); c.drawRect(sk.Rect.MakeLTRB(-6,1.4,6,5),fill('2f8df0')); c.drawPath(poly([(-4,-8),(-3,1)],False),stroke('2f8df0',1.5,.5)); c.drawPath(poly([(2,-9),(2,0)],False),stroke('2f8df0',1.2,.4)); c.restore(); c.drawPath(poly([(0,-10),(4,-23)],False),stroke(INK,3.2)); c.drawPath(poly([(0,-10),(4,-23)],False),stroke('ff5c8a',1.8))
@shot('C43','c25-0.10')
def _(s):
    pl(s,'rink_mid',blur=4); party(s); a=s.actor('x1',fl(s,.33,560),cast=crowd_look(21),yaw=32,emo='suspicious',look='x2',R=(-6,-6,32,'grip',0)); a.hold(0,'R',slush); d=s.dur
    b=s.actor('x2',fl(s,.525,550),cast=look_like('chase',outfit='hoodie',top='f0a63a',inner='f4efe2',sleeve=None,hair='2d2433',hairhi='5a4a66',style='messy'),yaw=-20,emo='smug',look='up',pose='rest',R=(-2,-34,-12,'fist',0),L=(-2,-34,-12,'fist',0)); c_=s.actor('x3',fl(s,.70,555),cast=crowd_look(9),yaw=-32,emo='happy',look='x1')
    def blue(c,t): # the evidence
        r=b.rig; x,yy,k=rootk(b,t); p=r.fpt(r.q['gx']*.35,-29); q=r.fpt(9,-41); c.translate(x,yy); c.scale(k,k)
        for (u,v,z),w,h in((p,10.5,7),(q,2.4,3.4)): c.drawOval(sk.Rect.MakeLTRB(u-w,v-h,u+w,v+h),fill('3f9bff',.62,blend=sk.BlendMode.kMultiply,blur=.6))
    s.prop(blue,'mid'); k=d*.62; a.do(d*.22,look='x3',dur=.2,browd=-7); a.do(d*.40,look='x2',dur=.2); b.do(d*.40,look=(-.6,.1),emo='grin',dur=.15); b.do(d*.52,look='up',emo='smug',dur=.2)
    a.do(k,look='x3',emo='determined',lean=7,dur=.15); a.do(k,L=(-4,-3,44,'point',0),dur=.18,ease='snap'); c_.do(k+.10,emo='shock',look='x1',L=(8,-12,20,'open',0),R=(-14,-14,16,'point',150),lean=-7,dur=.14); c_.do(k+.7,emo='hurt',dur=.2); b.do(k+.25,look='x3',emo='grin',dur=.2); b.laugh(k+.4,9,.5)
    x,yy=aim(s,b,1.12); s.cam(0,x-60,yy,1.25); s.cam(0,x-40,yy-10,1.48,dur=d); s.sfx(k,'whoosh_soft',-8)
@shot('C44','c25:coin-0.32')
def _(s):
    pl(s,'rink_mid',blur=10); party(s); ppm=560; y=s.actor('you',px=(1120,1420),ppm=ppm,yaw=8,emo='smug',look=(-.2,-.5),R=(24,-13,22,'thumb',0),L=(3,-33,3,'fist',0)); t0=.26; T=min(1.06,max(.7,s.dur*.55)); g=9.81*ppm; r=6.2*ppm/100
    y.do(t0-.14,R=(24,-20,22,'fist',0),dur=.12); y.do(t0-.02,R=(25,-3,20,'thumb',0),dur=.09,ease='out'); y.do(t0+.14,R=(25,-8,22,'open',-10),dur=.3); y.do(t0+T,R=(25,-15,22,'flat',-10),dur=.10,ease='out'); y.do(t0+T+.12,R=(22,-6,26,'flat',-10),dur=.3)
    p0=y.point('handR',t0); p1=y.point('handR',t0+T); vy=(p1[1]-p0[1]-.5*g*T*T)/T; Y=lambda u:p0[1]+vy*u+.5*g*u*u; n=6; w=2*math.pi*(n+.25)/T
    y.do(t0+.03,look=(-.7,.85),emo='curious',dur=.2); y.do(t0+T*.6,look=(-.7,-.5),dur=T*.4); y.do(t0+T+.2,emo='dry',look=(-.65,-.35),dur=.12,browd=8); y.do(t0+T+.5,look='cam',dur=.15)
    def fl_(c,t):
        u=t-t0
        if u<0: a=y.point('handR',t); c.translate(a[0],a[1]-r*.35); coin(c,r,.6); return
        if u<T:
            for j in(2,1): # motion trace
                v=u-j*.022
                if v>0: c.save(); c.translate(lerp(p0[0],p1[0],v/T),Y(v)-r*.3); c.drawOval(sk.Rect.MakeLTRB(-r*.9,-r*.6,r*.9,r*.6),fill('ffe28a',.16)); c.restore()
            c.translate(lerp(p0[0],p1[0],u/T),Y(u)-r*.3); coin(c,r,.6+w*u,4*math.sin(u*9)); return
        a=y.point('handR',t); c.translate(a[0],a[1]-r*.35); c.scale(1,.8); coin(c,r,math.pi*.93)
    s.prop(fl_,'mid'); s.sfx(t0,'pop',-2); s.sfx(t0+T,'pop',-10); h=1420-1.18*ppm; s.cam(0,1060,h+60,1.75); s.cam(t0+.02,1050,h-10,1.6,dur=T*.5,ease='smooth'); s.cam(t0+T*.5,1060,h+80,1.95,dur=T*.5+.1,ease='smooth')
@shot('C45','c25:You-0.10')
def _(s):
    pl(s,'rink_mid',blur=3); party(s); dots(s,.3); y=s.actor('you',fl(s,.50,590),yaw=0,emo='smug',look='cam',order=9,pose='rest'); ks=[s.T('c25:get')-.05,s.T('c25:every'),s.T('c25:one')-.05]
    F=[('x1',.30,555,38,60,'R',5,(-.8,0)),('x2',.70,555,-38,37,'L',20,(.8,0)),('x3',.405,470,20,13,'R',50,(-.4,.2))]
    for k,(nm,u,pm,yw,sd,h,v,lk) in zip(ks,F):
        a=s.actor(nm,fl(s,u,pm),cast=crowd_look(sd),yaw=yw,emo='nervous',look='you',order=2 if pm>500 else 1); a.do(k-.35,emo='frozen',pose='chest',dur=.15,lean=5); blab(a,k-.35,k+.2,.5); a.do(k+.3,emo='shock',lean=0,look=(.2 if h=='R' else -.2,-.4),dur=.15); a.do(k+.7,emo='ashamed',dur=.3)
    # each lie pays: caught without looking, then all fanned to the camera
    y.do(ks[0]+.02,R=(25,0,24,'pinch',0),dur=.16); toss(s,y,ks[0],.26,5,'R'); y.do(ks[1]+.02,L=(25,0,24,'pinch',0),dur=.16); toss(s,y,ks[1],.26,20,'L'); [pocketpop(s,y,k) for k in ks]; e=ks[2]
    y.do(e,R=(18,-6,32,'grip',0),L=(4,-40,8,'relax',0),dur=.2,ease='back'); y.hold(e,'L',None); y.hold(e+.06,'R',PR.fan((5,20,50),19)); y.do(e+.05,emo='proud',look='cam',hroll=-6,dur=.25); y.do(e+.45,browd=9,dur=.15); s.sfx(e+.06,'bills_flutter',-4)
    x,yy=aim(s,y,1.12); s.cam(0,x,yy,1.4); s.cam(0,x,yy-10,1.75,dur=s.dur,ease='lin')
# ================================================================ and Nora
@shot('C46','c26-0.12')
def _(s):
    pl(s,'rink_wide'); party(s,.8); dots(s,.35); d=s.dur; n=s.actor('nora',fl(s,.735,300),yaw=-30,emo='gentle',look='you',pose='clasp',order=1); y=s.actor('you',fl(s,.45,400),yaw=-8,emo='laugh',look=(-.4,.2),pose='rest',R=(20,34,8,'grip',0),order=20); y.hold(0,'R',PR.fan((50,100,20,5),20)); y.laugh(0,9,1); groove(y,.6)
    for i,(u,pm,sd,yw) in enumerate(((.30,390,9,45),(.37,310,30,30),(.515,300,44,-30),(.575,345,4,-50),(.22,330,52,50))): x=s.actor(f'x{i}',fl(s,u,pm),cast=crowd_look(sd),yaw=yw,emo=('laugh','grin','happy')[i%3],look='you',pose=('cheer','up','mid','upR','cheer')[i],order=8+i); groove(x,1.1,2.,i*1.7)
    n.do(d*.45,emo='sad',look=(-.3,-.7),dur=.8); n.do(d*.8,look='you',emo='gentle',dur=.5); a,b=aim(s,y,1.2); q,r=aim(s,n,1.12); s.cam(0,a+60,b,1.5); s.cam(d*.30,q-20,r,2.7,dur=d*.62,ease='smooth')
    s.sfx(0,'crowd_laugh',-6)
def crate(c,k,L):
    c.save(); c.scale(k,k); c.drawOval(sk.Rect.MakeLTRB(-44,-6,48,8),fill('160a33',.5,blur=5)); PR.rr(c,-34,-48,68,48,1.5,'a8703f',1.8)
    for i in range(3): PR.rr(c,-34,-48+i*16,68,14.6,1,mix('b57c47','8a5630',i*.3),.9)
    for x in(-34,25): PR.rr(c,x,-48,9,48,1,'94602f',1.1)
    c.drawRect(sk.Rect.MakeLTRB(6,-48,34,0),fill((*L.shade,1),blend=sk.BlendMode.kMultiply)); c.restore()
CLOTH=lambda c,a,h,g:(c.drawPath(spline([(-9,-4),(0,-7),(9,-4),(10,5),(3,9),(-7,8)]),stroke(INK,2.4)),c.drawPath(spline([(-9,-4),(0,-7),(9,-4),(10,5),(3,9),(-7,8)]),fill('ffd1dc')))
def polish(s,y,X,r=21,flat=1.):
    """you behind a crate, buffing the mirror ball: the cloth runs over the curve, shoulders and back follow"""
    x,yy=s.project(*X); k=s.ppm(*X)/100
    def f(q,t): u=t*7.5; q['handR'][0]+=5*math.sin(u); q['handR'][1]+=4*math.cos(u); q['sway']+=1.1*math.sin(u-.4); q['twist']+=3*math.sin(u-.3); q['hroll']+=1.2*math.sin(u-.8)
    mod(y,f); y.do(0,dur=.01,R=(-13,-19,33,'flat',0),L=(-7,-29,27,'flat',0),lean=13,emo='warm',look=(.05,-1)); y.hold(0,'R',CLOTH)
    s.prop(lambda c,t:(c.translate(x,yy),crate(c,k,s.getlight(t)),c.translate(0,-(48+r-1)*k),disco(c,r*k,0,0,s.getlight(t))),'back' if 0 else 'mid')
    def hands(c,t): # redraw the cloth hand in front of the ball
        a=y.rig; X0,Y0,kk=rootk(y,t); c.translate(X0,Y0-a.q['lift']*kk); c.scale(kk,kk); o=a.c; a.c=c; a.I.c=c; a.arm('R'); a.c=o
    s.prop(hands,'mid'); return x,yy,k
def tangle(c,t,k,on=0.):
    r=random.Random(5); c.save(); c.scale(k,k); cols=('ffd95a','ff6fae','6fe0ff','9dff9a')
    for j in range(5): P_=[(math.cos(a*.9+j*1.3)*(9+4*r.random()),math.sin(a*.9+j*1.3)*(6+3.5*r.random())-2) for a in range(7)]; c.drawPath(spline(P_),stroke(INK if j%2 else '3f7a52',1.5))
    c.drawPath(spline([(9,2),(13,14+math.sin(t*5)*1.5),(10+math.sin(t*5)*3,27)],False),stroke(INK,1.5))
    for i in range(15): a=i*2.4; q=4+(i*37%9); x,y=math.cos(a)*q*1.15,math.sin(a)*q*.75-2; (c.drawCircle(x,y,6,fill(cols[i%4],.3*on,blur=3)) if on else 0); c.drawCircle(x,y,2.1,stroke(INK,1.6)); c.drawCircle(x,y,2.1,fill(mix(cols[i%4],'ffffff',.35*on)))
    c.restore()
def early(s): s.L0.update(rim=(1.,.80,.5),shade=(.50,.42,.74)); s.plate_grade=dict(sat=1.08,contrast=1.12,bright=.115,tint=(1.0,.94,1.0)); return s
@shot('C47','c27-0.12')
def _(s):
    pl(s,'rink_empty'); early(s); X=(1.55,.95,0.); y=s.actor('you',(X[0],X[1]+.42,0.),yaw=28,order=5); polish(s,y,X); a,b=fl(s,.24,200),fl(s,.40,270); n=s.actor('nora',a,yaw=40,emo='happy',look='you',R=(-8,-20,28,'open',0),L=(-8,-20,28,'open',0),order=1); D=math.dist(a,b); T=max(s.dur-.25,D/1.45); n.walk(-.2,T,b,turn=48)
    s.prop(lambda c,t:(lambda h,g:(c.translate((h[0]+g[0])/2,(h[1]+g[1])/2-5*h[2]),tangle(c,t,h[2]*1.1)))(live(n,'handR',t),live(n,'handL',t)),'back' if 0 else 'mid')
    n.do(T*.55,look='you',emo='warm',dur=.3); x,yy=aim(s,y,.95); s.cam(0,x-430,yy,1.22); s.cam(0,x-330,yy,1.48,dur=s.dur); s.sfx(0,'door_creak',-10); s.sfx(.1,'footsteps_walk',-8)
def armover(s,y):
    y.hold(0,'R',CLOTH)
    """draw the near arm again in front of the ball it is polishing"""
    def arm(c,t): r=y.rig; X0,Y0,kk=rootk(y,t); c.translate(X0,Y0); c.scale(kk,kk); r.c=c; r.I.c=c; r.arm('R')
    return s.prop(arm,'mid')
def ladder(c,k):
    c.save(); c.scale(k,k)
    for a,b in(((-16,0),(-9,-78)),((22,0),(13,-78)),((-22,-3),(-9,-78)),((28,-3),(13,-78))): c.drawPath(poly([a,b],False),stroke(INK,6.6)); c.drawPath(poly([a,b],False),stroke('c9ced9' if a[1]==0 else '8f97b8',3.4))
    for i in(1,2): y=-i*25; PR.rr(c,-16+i*2.3,y-2.5,38-i*5.0,5,1,'dfe4ee',1.3)
    c.restore()
@shot('C48','c27:help-0.12')
def _(s):
    pl(s,'rink_empty',blur=5); early(s); s.prop(lambda c,t:(c.translate(930,1330),ladder(c,5.4)),'back'); n=s.actor('nora',px=(950,1060),ppm=520,yaw=14,emo='determined',look=(-.1,.8),R=(25,37,3,'pinch',0),L=(25,37,3,'pinch',0),order=1); y=s.actor('you',px=(1580,1430),ppm=640,yaw=22,order=5); d=s.dur; on=.62*d
    X=(1640,1520); k=6.2; s.prop(lambda c,t:(c.translate(*X),crate(c,k,s.getlight(t)),c.translate(0,-68*k),disco(c,21*k,0,0,s.getlight(t))),'mid'); 
    def f(q,t): u=t*7.5; q['handR'][0]+=5*math.sin(u); q['handR'][1]+=4*math.cos(u); q['sway']+=1.1*math.sin(u-.4); q['twist']+=3*math.sin(u-.3)
    mod(y,f); y.do(0,dur=.01,R=(-13,-19,33,'flat',0),L=(-7,-29,27,'flat',0),lean=12,emo='warm',look=(.05,-1))
    def st(c,t,side=0):
        a,b=(live(n,'handR',t),live(n,'handL',t)) if side else (n.point('handR',t),n.point('handL',t)); v=clamp((t-on)/.12)*(1 if t>on+.25 or int(t*24)%3 else .3); G=[(300,330),(560,500),(a[0],a[1]+8)],[(a[0],a[1]+8),((a[0]+b[0])/2,a[1]-14),(b[0],b[1]+8)],[(b[0],b[1]+8),(1330,440+6*math.sin(t*1.7)),(1800,250)]
        for i,g in enumerate(G):
            if (i!=1)==bool(side): strand(c,g,3.9,t,v,i*2)
    s.prop(st,'back'); armover(s,y); s.prop(lambda c,t:st(c,t,1),'mid'); mod(n,lambda q,t:q.update(footR=(7,2.2*smooth(min(1,t*3)),0),footL=(7,2.2*smooth(min(1,t*3)),0),fpitchR=-16*smooth(min(1,t*3)),fpitchL=-16*smooth(min(1,t*3))))
    n.do(on+.05,emo='wow',dur=.15); n.do(on+.35,look='you',emo='happy',yaw=26,dur=.25); s.light(fn=lambda t:dict(tint=tuple(lerp(a,b,clamp((t-on)/.15)) for a,b in zip(s.L0['tint'],(1.10,.97,.86))))); s.sfx(on,'pop',-8); s.cam(0,1230,680,1.22); s.cam(0,1230,680,1.36,dur=d)
def bulbs(s,n,on=1.):
    """a lit strand slung over her shoulders"""
    def f(c,t): x,yy,k=rootk(n,t); h=n.rig; q=h.pr(h.B['shR']),h.pr(h.B['shL']); m=h.pr(h.B['chest']); W_=lambda p,dx=0,dy=0:(x+(p[0]+dx)*k,yy+(p[1]+dy)*k); strand(c,[W_(q[0],-5,2),W_(q[0],1,12),W_(m,0,25),W_(q[1],0,14),W_(q[1],5,2)],k*.80,t,on)
    s.prop(f,'mid'); return s
@shot('C49','c27b-0.14')
def _(s):
    pl(s,'rink_empty',blur=9); early(s); n=s.actor('nora',px=(1060,1600),ppm=870,yaw=26,emo='shy',look=(.5,-.1),pose='rest'); bulbs(s,n); T0=s.t0; s.light(fn=lambda t:dict(dir=(.55+.10*math.sin((t+T0)*2.1),.18),tint=(1.10,.96+.02*math.sin((t+T0)*3),.86)))
    n.do(0,dur=.01,blush=.6,hpitch=-3); n.do('c27b:bored-0.15',emo='dry',look=(-.6,.35),sh=6,R=(16,-20,18,'open',-40),L=(16,-20,18,'open',-40),dur=.22); n.do(s.T('c27b:bored')+.38,emo='gentle',look=(.75,.05),sh=0,blush=.8,R=(5,-40,8,'relax',0),L=(5,-40,8,'relax',0),dur=.3); s.cam(0,1090,630,1.45); s.cam(0,1100,620,1.68,dur=s.dur)
@shot('C50','c27c-0.10')
def _(s):
    pl(s,'rink_empty',blur=7); early(s); n=s.actor('nora',px=(700,1270),ppm=470,yaw=38,emo='gentle',look=(.45,.05),pose='clasp',order=1); n.do(0,dur=.01,blush=.6,blur=2.2); y=s.actor('you',px=(1290,1560),ppm=800,yaw=24,order=5); k=7.4; T0=s.t0
    s.prop(lambda c,t:(c.translate(1430,1660),crate(c,k,s.getlight(t)),c.translate(0,-70*k),disco(c,22*k,0,0,s.getlight(t))),'mid')
    y.do(0,dur=.01,R=(-9,-17,36,'flat',0),L=(-3,-26,32,'flat',0),lean=9,emo='warm',look=(0,-1)); mod(y,lambda q,t:(q['handR'].__setitem__(0,q['handR'][0]+5*math.sin(t*7.5)),q['handR'].__setitem__(1,q['handR'][1]+4*math.cos(t*7.5)),q.update(sway=q['sway']+math.sin(t*7.5-.4))))
    def arm(c,t): r=y.rig; X0,Y0,kk=rootk(y,t); c.translate(X0,Y0); c.scale(kk,kk); r.c=c; r.I.c=c; r.arm('R')
    s.prop(arm,'mid'); y.hold(0,'R',CLOTH); e=s.T('c27c:fifty')+.02; h=lambda t:clamp((t-e)/.16)*7+2.2*pulse(t,e,.3)
    def bl(c,t):
        x,yy,kk=live(y,'pocket',t); 
        if t>e: c.save(); c.clipRect(sk.Rect.MakeLTRB(x-300,yy-900,x+300,yy-3*kk)); c.translate(x-1*kk,yy-h(t)*kk+2*kk); c.scale(kk,kk); c.rotate(-78+3*math.sin(t*3)); PR.bill(c,50,17,glow=.5); c.restore()
    s.prop(bl,'mid'); pocketpop(s,y,e,r=80); s.sfx(e,'crinkle1',-4); s.cam(0,1120,680,1.42); s.cam(0,1130,690,1.55,dur=s.dur)
@shot('C51','c27c:You-0.12')
def _(s):
    pl(s,'rink_empty',blur=5); early(s); d=s.dur; y=s.actor('you',px=(1640,1330),ppm=520,yaw=64,order=1); y.do(0,dur=.01,blur=1.6,R=(-9,-19,33,'flat',0),L=(-7,-27,27,'flat',0),lean=14,emo='warm',look=(-.2,-1)); mod(y,lambda q,t:(q['handR'].__setitem__(1,q['handR'][1]+4*math.cos(t*7.5)),q['handR'].__setitem__(0,q['handR'][0]+4*math.sin(t*7.5)),q.update(sway=q['sway']+math.sin(t*7.5-.4))))
    k=5.0; s.prop(lambda c,t:(c.translate(1850,1345),crate(c,k,s.getlight(t)),c.translate(0,-70*k),disco(c,22*k,0,0,s.getlight(t))),'mid'); n=s.actor('nora',px=(1010,1630),ppm=870,yaw=36,emo='gentle',look=(.6,.05),order=5,pose='rest'); n.do(0,dur=.01,blush=.7); T0=s.t0
    j=d*.40; dim=lambda t:1-.45*smooth((t-j)/.8); s.light(fn=lambda t:dict(dir=(.55,.18),tint=tuple(v*(1-.10*smooth((t-j)/.8)) for v in(1.08,.95,.86))))
    n.do(d*.22,emo='warm',lean=5,hyaw=5,dur=.4); n.do(j,emo='sad',lean=0,hyaw=0,slump=.5,blush=.3,dur=.7); n.do(d*.62,look=(-.15,-.95),yaw=14,dur=.6); n.do(d*.64,L=(-15,-14,20,'pinch',0),R=(-12,-18,20,'pinch',0),dur=.5); n.do(d*.84,emo='gentle',look=(-.1,-.8),dur=.5); n.sob(9,10)
    def f(c,t): x,yy,kk=rootk(n,t); h=n.rig; q=h.pr(h.B['shR']),h.pr(h.B['shL']); m=h.pr(h.B['chest']); W_=lambda p,dx=0,dy=0:(x+(p[0]+dx)*kk,yy+(p[1]+dy)*kk); strand(c,[W_(q[0],-5,2),W_(q[0],1,12),W_(m,0,25),W_(q[1],0,14),W_(q[1],5,2)],kk*.80,t,dim(t))
    s.prop(f,'mid'); s.cam(0,1210,620,1.42); s.cam(0,1130,610,1.68,dur=d,ease='smooth')
