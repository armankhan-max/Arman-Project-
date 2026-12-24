"""helpers + props of 'Zero at sixty'"""
from stage import *
import stage as ST
from props import rr
LUCK=None
def font(sz):
    global LUCK
    if LUCK is None: LUCK=sk.Typeface.MakeFromFile('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
    return sk.Font(LUCK,sz)
SANS=lambda sz:sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans Mono',sk.FontStyle.Bold()),sz)
def txt(c,s,x,y,sz,col,f=None,a=1): f=(f or font)(sz); c.drawString(s,x-f.measureText(s)/2,y+sz*.35,f,fill(col,a))
# ---------------------------------------------------------------- framing
def nogap(s):
    if getattr(s,'_ng',0): return
    s._ng=1; o=s.camat
    def f(t):
        x,y,z,r=o(t); a=abs(math.radians(r)); C,S=math.cos(a),math.sin(a); w,h=960*C+540*S+1.5,540*C+960*S+1.5; z=max(z,2*w/PW,2*h/PH); return clamp(x,w/z,PW-w/z),clamp(y,h/z,PH-h/z),z,r
    s.camat=f
def pl(s,name,**k):
    nogap(s)
    if name=='suds_mural' and not k.get('grade'): k['grade']=dict(contrast=1.42,bright=-.17,sat=1.25)
    if name in('beach_wide','beach_two','beach_cu') and not k.get('grade'): k['grade']=dict(sat=1.4,contrast=1.1,bright=-.02)
    if name[:5]=='suds_' and name.endswith('d') and name[-2] in '_r' and not k.get('grade'): k['grade']=dict(sat=1.15,contrast=1.15,bright=-.05)
    return s.plate(name,**k)
def hd(a,t=0): x,y,p,_=a.root(a.sh.T(t)); H=a.look; h=(H.leg*.97+H.torso+H.head*.9+6)*H.h*a.scale/100*p; si=a.sit; 
def head(a,t=0):
    """head centre in plate px"""
    return a.point('head',t)
def fr(s,who,m=1.3,m1=None,t0=0,t1=None,dx=0,dy=0,dx1=None,dy1=None,ease='smooth',at=None,d=None):
    """auto framing: who = actor(s); m = metres of frame height; m1 = end height (slow push). dx,dy shift in frame fractions"""
    A=who if isinstance(who,(list,tuple)) else [who]; m1=m1 or m*.94; tt=0 if at is None else at
    P_=[head(a,tt) for a in A]; ppm=max(a.root(s.T(tt))[2] for a in A); hx=sum(p[0] for p in P_)/len(P_); hy=min(p[1] for p in P_)
    def key(m,dx,dy):
        Hp=m*ppm*1.2; z=clamp(PH/Hp,1.04,3.4); Hp=PH/z; Wp=Hp*16/9; top=.31*ppm*max(a.look.h for a in A)  # head half height
        cy=hy+Hp*(.5-.40) if m<2.2 else hy+Hp*(.5-.27); cy=max(cy,0)
        return hx+dx*Wp,cy+dy*Hp,z
    a=key(m,dx,dy); b=key(m1,dx if dx1 is None else dx1,dy if dy1 is None else dy1)
    s.cam(t0,*a); s.cam(t0,*b,dur=(d or (s.dur if t1 is None else s.T(t1)-s.T(t0))),ease='lin' if ease=='smooth' and t1 is None else ease); return s
def aim(a,h=1.1,t=0): x,y,p,_=a.root(a.sh.T(t)); return x,y-h*p
def mod(a,fn):
    o=a.q
    def q(t): d=o(t); fn(d,t); return d
    a.q=q; return a
def drive(a,amp=1): # car vibration
    def f(q,t): q['bob']+=amp*(.5*math.sin(t*23)+.7*math.sin(t*7.1)); q['hroll']+=amp*.8*math.sin(t*3.3)
    return mod(a,f)
def blab(a,t0,t1,amp=.5):
    t0,t1=a.sh.T(t0),a.sh.T(t1)
    def f(q,t):
        if t0<t<t1: q['mopen']=max(q['mopen']*.4,amp*abs(math.sin(t*11+a.rig.seed))*(.6+.4*math.sin(t*4.3))); q['hpitch']+=2.5*math.sin(t*9)
    return mod(a,f)
def shiver(a,amp=.6): 
    def f(q,t): k=.5+.5*math.sin(t*1.7); q['sway']+=amp*k*math.sin(t*66); q['sh']+=2
    return mod(a,f)
def ghost(a,al=.92): a.tr['alpha'].v0=al; return a
def glow(a,r=1.25,col='ffe39a',al=.42):
    """soft halo behind Rose"""
    def f(c,t): x,y=a.point('head',t); p=a.root(t)[2]; k=a.tr['alpha'].at(t); c.drawCircle(x,y+.35*p,r*p*(1+.03*math.sin(t*2)),fill(col,al*k,blur=.42*p))
    a.sh.prop(f,'back'); return a
# ---------------------------------------------------------------- weather and overlays (screen space 1920x1080)
def snow(n=130,wind=60,sp=150,seed=1,layer='screen',a=.9,big=1.):
    r=random.Random(seed); F=[(r.uniform(0,2100),r.uniform(0,1180),r.uniform(1.6,5.2)*big*(1.6 if i%17==0 else 1),r.uniform(.6,1.5),r.uniform(0,6.28)) for i in range(n)]
    def f(c,t):
        for x,y,R,k,ph in F: X=(x+wind*k*t+22*math.sin(t*1.1+ph))%2100-90; Y=(y+sp*k*(.6+R*.12)*t)%1180-50; c.drawCircle(X,Y,R,fill('ffffff',a*(.55+.12*R if R<4 else .8),blur=1.2 if R>5 else .4))
    f.layer=layer; return f
def frost(k=1.):
    r=random.Random(4); P_=[]
    for i in range(90):
        e=r.choice('LRTB'); u=r.random(); x,y={'L':(0,u*1080),'R':(1920,u*1080),'T':(u*1920,0),'B':(u*1920,1080)}[e]; a0={'L':0,'R':math.pi,'T':math.pi/2,'B':-math.pi/2}[e]+r.uniform(-.7,.7); P_.append((x,y,a0,r.uniform(60,230)))
    def f(c,t):
        kk=k(t) if callable(k) else k
        if kk<.01: return
        sh=sk.GradientShader.MakeRadial((960,540),1150,[sk.Color(220,235,255,0),sk.Color(220,235,255,0),sk.Color(226,238,255,int(215*min(1,kk)))],[0,.55,1]); c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sh))
        for x,y,a0,L in P_:
            L*=kk; p=sk.Path(); p.moveTo(x,y); ex,ey=x+math.cos(a0)*L,y+math.sin(a0)*L; p.lineTo(ex,ey)
            for j in(.35,.55,.75):
                for sg in(-1,1): bx,by=lerp(x,ex,j),lerp(y,ey,j); p.moveTo(bx,by); p.lineTo(bx+math.cos(a0+sg*.8)*L*.28*(1.1-j),by+math.sin(a0+sg*.8)*L*.28*(1.1-j))
            c.drawPath(p,stroke('ffffff',2.4,.5*kk))
    f.layer='screen'; return f
def breath(a,every=1.9,ph=.3,k=1.):
    def f(c,t):
        x,y=a.point('head',t); p=a.root(t)[2]; yaw=a.tr['yaw'].at(t)/60; u=((t+ph)%every)/every
        if u<.75:
            for i in range(4): q=u/.75; c.drawCircle(x+p*(.10*yaw+.12*q*(1 if yaw>=0 else -1)+.03*i),y+p*(.13-.10*q-.02*i),p*(.03+.06*q+.012*i),fill('ffffff',.34*k*(1-q)*min(1,q*6),blur=p*.02))
    a.sh.prop(f,'front'); return a
def zzz(a):
    def f(c,t):
        x,y=a.point('head',t); p=a.root(t)[2]
        for i in range(3):
            u=((t*.45+i/3)%1); r=p*(.03+.035*u); X=x+p*(.2+.22*u+.03*math.sin(t*2+i)); Y=y-p*(.18+.35*u); q=poly([(X-r,Y-r),(X+r,Y-r),(X-r,Y+r),(X+r,Y+r)],False); c.drawPath(q,stroke(INK,p*.024,(1-u))); c.drawPath(q,stroke('ffffff',p*.012,(1-u)))
    a.sh.prop(f,'front'); return a
def phoneframe(landscape=True,tilt=-2.):
    """the shot is seen as a picture on a phone held up to us"""
    def f(c,t):
        c.save(); c.translate(960,540); c.rotate(tilt+.5*math.sin(t*1.3)); w,h=(1360,765) if landscape else (760,1040); out=sk.Path(); out.addRect(sk.Rect.MakeLTRB(-1400,-1000,1400,1000)); out.addRoundRect(sk.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),34,34); out.setFillType(sk.PathFillType.kEvenOdd)
        c.drawPath(out,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(0,-600),(0,600)],[hexc('3a2f6a').toColor(),hexc('5a3f78').toColor()])))
        ring=sk.Path(); ring.addRoundRect(sk.Rect.MakeLTRB(-w/2-38,-h/2-32,w/2+38,h/2+32),66,66); ring.addRoundRect(sk.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),34,34); ring.setFillType(sk.PathFillType.kEvenOdd); c.drawPath(ring,stroke(INK,14)); c.drawPath(ring,fill('1d1a30')); c.drawPath(ring,stroke('6d6a9a',3)); c.drawCircle(-w/2-19 if landscape else 0,0 if landscape else -h/2-16,7,fill('4a4f80'))
        g=poly([(-w*.36,-h/2),(-w*.20,-h/2),(-w*.42,h/2),(-w*.5,h/2),(-w*.5,h*.35)]); c.save(); c.clipRect(sk.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2)); c.drawPath(g,fill('ffffff',.10)); c.restore()
        # thumb
        for sg in(-1,1):
            th=limb([(sg*(w/2+150),h/2+40),(sg*(w/2+40),h/2-70),(sg*(w/2-36),h/2-130)],[74,56,44]); c.drawPath(th,stroke(INK,16)); c.drawPath(th,fill(SKIN)); c.save(); c.clipPath(th); q=sk.Path(th); q.offset(-14,-16); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(th,fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
        c.restore()
    return f
def shutter(s,t):
    T=s.T(t); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',.9*clamp(1-(t-T)/.35))) if t>=T and t<T+.36 else None,'screen'); s.sfx(t,'shutter',-4); return s
def mirror(s,img='wag',vib=0.):
    """big rear-view mirror; actors are what it reflects (put them near the plate centre)"""
    r=random.Random(5); sn=snow(60,30,90,7,a=.8)
    P_=spline([(330,300),(960,262),(1590,300),(1650,520),(1560,742),(960,790),(360,742),(270,520)],True,.18)
    def f(c,t):
        c.save(); c.translate(vib*2*math.sin(t*19),vib*2*math.cos(t*23)); o=sk.Path(); o.addRect(sk.Rect.MakeLTRB(-100,-100,2020,1180)); o.addPath(P_); o.setFillType(sk.PathFillType.kEvenOdd); c.save(); c.clipPath(o,sk.ClipOp.kIntersect,True)
        c.drawRect(sk.Rect.MakeLTRB(-100,-100,2020,1180),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,1080)],[hexc('141a4c').toColor(),hexc('3a4590').toColor()])))
        for i in range(26): x=(i*173)%1920; y=560+(i*97)%420; c.drawRect(sk.Rect.MakeXYWH(x,y,26,40),fill('ffc868',.5,blur=5))
        sn(c,t); c.drawPath(poly([(-100,-100),(2020,-100),(2020,120),(960,165),(-100,120)]),fill('c9b592')); c.drawPath(poly([(-100,120),(960,165),(2020,120)],False),stroke(INK,10)); c.drawRect(sk.Rect.MakeLTRB(-100,-100,2020,90),fill((.62,.56,.82,1),blend=sk.BlendMode.kMultiply)); 
        st=limb([(960,120),(960,280)],[30,38]); c.drawPath(st,stroke(INK,16)); c.drawPath(st,fill('4a4866')); c.restore()
        c.drawPath(P_,stroke(INK,74)); c.drawPath(P_,stroke('3a3856',54)); c.drawPath(P_,stroke('6a6890',10,.8)); c.drawPath(P_,stroke(INK,8))
        c.save(); c.clipPath(P_); c.drawPath(poly([(520,240),(700,240),(480,800),(300,800)]),fill('ffffff',.09)); c.drawPath(poly([(760,240),(810,240),(590,800),(540,800)]),fill('ffffff',.07)); c.restore(); c.restore()
    s.prop(f,'screen'); return s
def dark(k=.35,col='0d0820'): return lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),fill(col,k(t) if callable(k) else k))
def vol(c,x,y,t,n=3,col='fff3b0',s=1.): # sound arcs
    for i in range(n): u=((t*1.6+i/n)%1); c.drawArc(sk.Rect.MakeLTRB(x-60*s*u-10,y-60*s*u-10,x+60*s*u+10,y+60*s*u+10),-50,100,False,stroke(col,5*s,1-u))
def notes_(x,y,s=1.,n=5,seed=1,col='ffe27a'):
    r=random.Random(seed); N=[(r.uniform(-1,1),r.random(),r.uniform(.7,1.2),r.random()*6) for _ in range(n)]
    def f(c,t):
        X,Y=(x(t) if callable(x) else (x,y))
        for dx,ph,k,w in N:
            u=(t*.28+ph)%1; px=X+(dx*120+30*math.sin(t*2+w))*s; py=Y-u*330*s; a=min(1,u*5)*(1-u)**.7; R=13*s*k
            c.save(); c.translate(px,py); c.rotate(10*math.sin(t*2+w)); g=sk.Path(); g.addOval(sk.Rect.MakeLTRB(-R*1.25,-R*.9,R*1.25,R*.9)); c.drawPath(g,stroke(INK,6*s,a)); c.drawLine(R*1.1,0,R*1.1,-R*4,stroke(INK,10*s,a)); c.drawLine(R*1.1,0,R*1.1,-R*4,stroke(col,5*s,a)); c.drawPath(g,fill(col,a)); q=spline([(R*1.1,-R*4),(R*2.2,-R*3.1),(R*2.3,-R*2)],False); c.drawPath(q,stroke(INK,10*s,a)); c.drawPath(q,stroke(col,5*s,a)); c.restore()
    return f
# ---------------------------------------------------------------- things (unit = cm when held; draw at (0,0))
def ol(c,p,col,w=1.6): c.drawPath(p,stroke(INK,w*2)); c.drawPath(p,fill(col))
def shd(c,p,dx=2,dy=2): c.save(); c.clipPath(p); q=sk.Path(p); q.offset(-dx,-dy); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(p,fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
def ov(x0,y0,x1,y1): p=sk.Path(); p.addOval(sk.Rect.MakeLTRB(x0,y0,x1,y1)); return p
def bx(x,y,w,h,r=1): p=sk.Path(); p.addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r); return p
def hat(c,act=None,h=None,ang=0,s=1.,rib=True):
    c.save(); c.scale(s,s); b=ov(-23,-3,23,7); ol(c,b,'eab42a'); shd(c,b,3,2); k=spline([(-12.5,2),(-12,-9),(-7,-14),(0,-15),(7,-14),(12,-9),(12.5,2),(0,5)]); ol(c,k,'f6c52e'); shd(c,k,4,1)
    if rib:
        r=spline([(-12.8,-2),(0,1.2),(12.8,-2),(13,2.4),(0,5.8),(-13,2.4)],True,.1); ol(c,r,'c8324a',1.2)
        for sg in(-1,1): q=spline([(8,1),(8+sg*6,-3.5),(8+sg*6.6,4.5)]); ol(c,q,'d8405a',1)
        ol(c,ov(6.4,-.6,9.6,2.6),'c8324a',.8)
    c.restore()
def match(c,act=None,h=None,ang=0,lit=1.):
    t=act.q['t'] if act else 0; c.drawLine(0,2,0,-9,stroke(INK,3)); c.drawLine(0,2,0,-9,stroke('e8c890',1.6)); k=lit(t) if callable(lit) else lit
    if k>.02:
        c.drawCircle(0,-13,26*k,fill('ffb84a',.34*k,blur=9)); f=1+.08*math.sin(t*21)+.05*math.sin(t*34)
        for w,H,col in((3.6,11,'ff8a2a'),(2.3,7,'ffd95a'),(1.1,3.6,'fff8dc')): p=sk.Path(); H*=f*k; w*=k; p.moveTo(math.sin(t*9)*1.2,-9-H); p.quadTo(w*1.4,-9-H*.4,w,-9); p.quadTo(0,-7,-w,-9); p.quadTo(-w*1.4,-9-H*.4,math.sin(t*9)*1.2,-9-H); c.drawPath(p,fill(col))
    else:
        c.drawCircle(0,-9.5,1.3,fill(INK))
        for i in range(3): u=((t*.6+i/3)%1); c.drawCircle(2*math.sin(t*3+i*2),-11-18*u,1+2.4*u,fill('ffffff',.4*(1-u),blur=1))
def clock(c,act=None,h=None,ang=0,run=True,s=1.):
    t=act.q['t'] if act else 0; c.save(); c.scale(s,s); p=spline([(-13,9),(-12,-4),(-7,-12),(0,-14),(7,-12),(12,-4),(13,9)],True,.12); ol(c,p,'a8623a'); shd(c,p,3,1); ol(c,ov(-7.6,-10,7.6,5.2),'e0a83a',1); c.drawCircle(0,-2.4,6.2,fill('f8efd6')); 
    a=t*1.3 if run else 1.0; c.drawLine(0,-2.4,4.6*math.sin(a),-2.4-4.6*math.cos(a),stroke(INK,1.1)); c.drawLine(0,-2.4,3*math.sin(a/12+2),-2.4-3*math.cos(a/12+2),stroke(INK,1.5)); c.restore()
def key(c,act=None,h=None,ang=0,s=1.):
    c.save(); c.scale(s,s); q=sk.Path(); q.addCircle(0,-6,4.4); q.addCircle(0,-6,1.9); q.setFillType(sk.PathFillType.kEvenOdd); r=bx(-1.1,-2,2.2,13,.5); t=bx(0,7,4,2,.3); t2=bx(0,3.6,3.2,1.7,.3)
    for p in(q,r,t,t2): c.drawPath(p,stroke(INK,2.8))
    for p in(q,r,t,t2): c.drawPath(p,fill('f0b83a'))
    c.restore()
def cassette(c,act=None,h=None,ang=0,s=1.,spin=0,loose=0):
    t=act.q['t'] if act else 0; c.save(); c.scale(s,s); p=bx(-10,-6.4,20,12.8,1.2); ol(c,p,'f2ead6',1.2); shd(c,p,1.5,1.5); c.drawRect(sk.Rect.MakeXYWH(-8.4,-5,16.8,3.4),fill('e2557a')); rr(c,-5.6,-1,11.2,4.4,1.8,'2a2440',.7)
    for sg in(-1,1):
        c.save(); c.translate(sg*3.3,1.2); c.rotate(spin*t if not callable(spin) else spin(t)); c.drawCircle(0,0,1.7,fill('fff8e8')); [c.drawLine(0,0,1.7*math.cos(k*2.09),1.7*math.sin(k*2.09),stroke(INK,.6)) for k in range(3)]; c.restore()
    q=poly([(-5,6.4),(-4.2,4.4),(4.2,4.4),(5,6.4)]); c.drawPath(q,stroke(INK,.8)); 
    if loose:
        L=loose(t) if callable(loose) else loose
        if L>.02: pts=[(3+math.sin(i*1.9+t*.6)*9*L*(i/12),6.4+i*3.0*L) for i in range(13)]; c.drawPath(spline(pts,False),stroke('5a3a2a',1.3))
    c.restore()
def pencil(c,act=None,h=None,ang=0): c.drawLine(0,10,0,-8,stroke(INK,3.6)); c.drawLine(0,10,0,-6,stroke('f0b02e',2.2)); c.drawLine(0,-6,0,-9,stroke('f4dcb0',2)); c.drawLine(0,10,0,12,stroke('e87a8a',2.6))
def wrench(c,act=None,h=None,ang=0): c.drawLine(0,6,0,-13,stroke(INK,5)); c.drawLine(0,6,0,-13,stroke('b8c0d0',2.8)); q=sk.Path(); q.addCircle(0,-15,4); ol(c,q,'b8c0d0',1.2); c.drawPath(poly([(-1.6,-20),(1.6,-20),(1.4,-15),(-1.4,-15)]),fill(INK))
def solder(c,act=None,h=None,ang=0): c.drawLine(0,5,0,-6,stroke(INK,6)); c.drawLine(0,5,0,-6,stroke('e2652a',4)); c.drawLine(0,-6,0,-15,stroke(INK,3)); c.drawLine(0,-6,0,-15,stroke('c8d0dc',1.5)); t=act.q['t'] if act else 0; [c.drawCircle(math.sin(t*3+i)*1.6,-16-10*((t*.7+i/3)%1),1+2*((t*.7+i/3)%1),fill('ffffff',.4*(1-((t*.7+i/3)%1)),blur=1)) for i in range(3)]
def card(c,act=None,h=None,ang=0,col='4a8fd0'): p=bx(-6,-10,12,8,1); ol(c,p,col,1); c.drawRect(sk.Rect.MakeXYWH(-6,-8.6,12,1.8),fill(INK)); c.drawRect(sk.Rect.MakeXYWH(-4.6,-5,5,1.2),fill('ffffff',.8))
def libcard(c,act=None,h=None,ang=0): p=bx(-6,-10,12,8,1); ol(c,p,'f6e2a8',1); rr(c,-4.6,-8.4,3.4,4,.4,'c8432f',.4); c.drawLine(0,-7.6,4.6,-7.6,stroke(INK,.8)); c.drawLine(0,-5.8,3.6,-5.8,stroke(INK,.8))
def handset(c,act=None,h=None,ang=0,col='c8432f'):
    p=spline([(-3,-15),(2.4,-15),(3.6,-11),(.4,-8.6),(.4,2.6),(3.6,5),(2.4,9),(-3,9),(-5,4),(-5,-10)],True,.12); ol(c,p,col,1.3); shd(c,p,1.4,.4)
def burrito(c,act=None,h=None,ang=0): p=limb([(0,4),(0,-9)],[4.4,4.6]); ol(c,p,'f0d8a0',1.2); q=bx(-4.8,-3,9.6,8,1); ol(c,q,'dfe4ee',1); [c.drawCircle(x,-12+abs(x)*.3,1.4,fill(k)) for x,k in((-2.4,'5a9a4a'),(0,'d8452f'),(2.4,'f2b84a'))]
def radio(c,act=None,h=None,ang=0,s=1.,lit=0,col='8a4a2c'):
    t=act.q['t'] if act else 0; l=lit(t) if callable(lit) else lit; c.save(); c.scale(s,s); 
    if l>.02: c.drawCircle(0,-6,26,fill('ffcf6a',.35*l,blur=8))
    p=spline([(-13,8),(-13,-6),(-10,-15),(0,-19),(10,-15),(13,-6),(13,8)],True,.1); ol(c,p,col); shd(c,p,3,1); g=spline([(-9,-3),(-8.4,-10),(0,-15),(8.4,-10),(9,-3)],True,.1); ol(c,g,'e8c88a',.9); [c.drawLine(x,-3.4,x,-12+abs(x)*.35,stroke('8a5a34',1)) for x in(-5,-1.7,1.7,5)]
    rr(c,-8.6,-1,17.2,3.4,.8,mix('c9a05a','ffe27a',l),.7); [c.drawCircle(x,5.2,1.6,fill(INK)) for x in(-5,0,5)]; c.restore()
def toaster(c,act=None,h=None,ang=0,col='8fc0b0',s=1.): c.save(); c.scale(s,s); p=spline([(-12,7),(-12.4,-5),(-8,-9.6),(8,-9.6),(12.4,-5),(12,7)],True,.13); ol(c,p,col); shd(c,p,3,1); rr(c,-13,6,26,3,1,'2a2440',.7); rr(c,12.2,-4,2.4,3,.6,'2a2440',.6); c.drawLine(-8,-6,-5,-7,stroke('ffffff',1.4,.8)); c.restore()

def lampp(c,act=None,h=None,ang=0,on=0,s=1.):
    c.save(); c.scale(s,s)
    if on: c.drawCircle(0,-8,28,fill('ffd87a',.45,blur=9))
    p=spline([(-5,9),(-6,1),(-2,-4),(2,-4),(6,1),(5,9)]); ol(c,p,'3f8a84'); q=poly([(-11,-4),(-6,-17),(6,-17),(11,-4)]); ol(c,q,'ffd88a' if on else 'e8c48a'); shd(c,q,3,0); c.restore()
def doll(c,act=None,h=None,ang=0): p=poly([(-7,9),(-3,-3),(3,-3),(7,9)]); ol(c,p,'e87aa0'); ol(c,ov(-5.4,-14,5.4,-3),'fbe8d0'); q=spline([(-6,-8),(-5,-14.6),(0,-16),(5,-14.6),(6,-8),(3,-12),(-3,-12)]); ol(c,q,'f0b02e',1); [c.drawCircle(x,-8,.9,fill(INK)) for x in(-2,2)]; c.drawPath(spline([(-1.4,-5.6),(0,-5),(1.4,-5.6)],False),stroke(INK,.8))
def tuba(c,act=None,h=None,ang=0,s=1.):
    c.save(); c.scale(s,s); g='f0b432'
    P_=[(-4,16),(8,16),(10,4),(8,-14)]; b=poly([(3,-10),(13,-10),(22,-34),(-6,-34)]); 
    for w,k in((9,INK),(6,g)): c.drawPath(spline([(-9,-2),(-10,12),(0,19),(9,12),(8,-10)],False),stroke(k,w)); c.drawPath(spline([(-9,-2),(-9,-10),(-2,-13),(1,-6),(-1,8)],False),stroke(k,w*.6))
    ol(c,b,g); m=ov(-6,-38,22,-30); ol(c,m,'c98a1e'); shd(c,b,4,0); [rr(c,-4+i*4,-4,2.6,9,1,'fff0c0',.6) for i in range(3)]; c.drawLine(-9,-3,-15,-6,stroke(INK,3.4)); c.drawLine(-9,-3,-15,-6,stroke(g,1.8)); c.restore()
def laptop(c,act=None,h=None,ang=0,on=0,s=1.):
    t=act.q['t'] if act else 0; l=on(t) if callable(on) else on; c.save(); c.scale(s,s); 
    if l>.02: c.drawCircle(0,-9,24,fill('8fe8ff',.4*l,blur=8))
    p=bx(-15,-20,30,20,1.6); ol(c,p,'5a6080'); c.drawRoundRect(sk.Rect.MakeXYWH(-13,-18,26,15.6),.8,.8,fill(mix('1c2038','9fe8ff',l))); q=poly([(-15,0),(15,0),(19,7),(-19,7)]); ol(c,q,'8088a8'); [c.drawLine(-12+i*.0-j*1.2,1.8+j*1.7,12+j*1.2,1.8+j*1.7,stroke(INK,1,.55)) for i in(0,) for j in range(3)]; c.restore()
def sock(c,s=1.,col='e2557a'): c.save(); c.scale(s,s); p=spline([(-4,-12),(4,-12),(4,0),(12,5),(11,10),(2,10),(-4,3)],True,.12); ol(c,p,col); c.drawLine(-4,-8,4,-8,stroke('ffffff',2)); c.drawLine(-4,-4,4,-4,stroke('ffffff',2)); c.restore()
def quarter(c,s=1.): c.save(); c.scale(s,s); ol(c,ov(-5,-5,5,5),'c8d0dc',1); c.drawCircle(0,0,3.6,stroke('8a92a8',.8)); c.restore()
def teeth(c,s=1.,op=0.):
    c.save(); c.scale(s,s)
    for sg in(-1,1):
        c.save(); c.translate(0,sg*(2.6+op)); g=spline([(-9,-sg*0),(-8,sg*5),(0,sg*6.6),(8,sg*5),(9,0),(5,-sg*1.),(-5,-sg*1.)]) ; ol(c,g,'f07a90',1.2); [rr(c,-7.6+i*2.6,-sg*1.6-1.5 if sg>0 else -1.2,2.3,3.2,.8,'ffffff',.45) for i in range(6)]; c.restore()
    c.restore()
def fuse(c,act=None,h=None,ang=0,s=1.): c.save(); c.scale(s,s); rr(c,-5,-2,10,4,1.6,'dff2fb',.8); rr(c,-6,-2.2,3,4.4,.6,'e0b048',.7); rr(c,3,-2.2,3,4.4,.6,'e0b048',.7); c.drawLine(-3,0,3,0,stroke('8a92a8',.7)); c.restore()
def soup(c,t=0,s=1.):
    c.save(); c.scale(s,s); b=spline([(-14,-3),(-10,8),(0,10),(10,8),(14,-3)],True,.14); ol(c,b,'f2ead6'); shd(c,b,3,1); ol(c,ov(-14,-7,14,1),'fff8e8',1); c.drawPath(ov(-11.6,-5.6,11.6,-.4),fill('e2893a')); [c.drawCircle(x,y,1.1,fill(k)) for x,y,k in((-5,-3,'5a9a4a'),(2,-2.2,'f6d05a'),(6,-3.6,'5a9a4a'),(-1,-4,'f07a4a'))]
    for i in range(3): u=(t*.4+i/3)%1; x=-5+i*5; c.drawPath(spline([(x+2*math.sin(t*2+i),-8-10*u),(x+3,-13-10*u),(x-2,-18-10*u)],False),stroke('ffffff',1.6,.6*(1-u)*min(1,u*5)))
    c.restore()
def cakes(c,act=None,h=None,ang=0,s=1.,n=3): c.save(); c.scale(s,s); ol(c,ov(-17,4,17,11),'f8f4ea',1); p=bx(-13,-6,26,13,2.4); ol(c,p,'8a4f2c'); q=bx(-13.6,-9,27.2,7,3); ol(c,q,'fff3e8'); [ol(c,ov(x-1.8,-11.6,x+1.8,-8),'d8324a',.8) for x in(-9,-3,3,9)]; c.restore()
def bun(c,x,y,r,col): c.drawCircle(x,y,r,fill(col))
def bill9(c,act=None,h=None,ang=0): c.save(); c.translate(0,-5); PR.stack(c,100,15,5); c.restore()
def password(c,act=None,h=None,ang=0): pass
def gull(c,x,y,s,t,ph=0,col='ffffff'):
    w=math.sin(t*5+ph); c.save(); c.translate(x,y); c.scale(s,s); p=spline([(-30,-8*w-4),(-14,-9-5*w),(0,0),(14,-9-5*w),(30,-8*w-4),(14,-3-4*w),(0,5),(-14,-3-4*w)],True,.16); c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill(col)); c.restore()
def sgull(c,s=1.,t=0):
    """the confident seagull, standing"""
    c.save(); c.scale(s,s); n=3*math.sin(t*2.1)*(math.sin(t*.7)>.2)
    for x in(-3,7): c.drawPath(poly([(x,14),(x,30),(x+7,30)],False),stroke(INK,6)); c.drawPath(poly([(x,14),(x,30),(x+7,30)],False),stroke('f0942a',3))
    b=spline([(-44,6),(-18,-9),(8,-11),(20,-26+n),(30,-34+n),(42,-28+n),(40,-8),(20,14),(-20,17)]); ol(c,b,'ffffff',2.4); shd(c,b,4,5); w=spline([(-46,6),(-12,-6),(14,-4),(4,11),(-18,10)]); ol(c,w,'9fb0cc',1.8); k=poly([(41,-30+n),(60,-25+n),(41,-20+n)]); ol(c,k,'f0942a',1.8); c.drawCircle(33,-27+n,2.3,fill(INK)); c.drawLine(27,-33+n,38,-30+n,stroke(INK,2.4)); c.restore()
def pigeon(c,s=1.,t=0): 
    c.save(); c.scale(s,s); n=2*math.sin(t*9)*(math.sin(t*1.3)>-.2); [c.drawLine(x,8,x+1,17,stroke('e87a5a',2.4)) for x in(-2,4)]; b=spline([(-24,2),(-8,-8),(6,-9),(12,-18),(18,-20),(22,-14),(18,-2),(8,8),(-8,9)]); ol(c,b,'8a90ac',2); w=spline([(-20,2),(-4,-5),(8,-3),(0,6),(-10,6)]); ol(c,w,'6a7090',1.4); q=spline([(12,-14),(18,-13),(17,-7),(12,-6)]); c.drawPath(q,fill('5aa88a')); ol(c,poly([(21.5,-17+n*.2),(28,-14+n*.2),(21.5,-12+n*.2)]),'f0c85a',1); c.drawCircle(17.6,-16,1.6,fill('ff7a3a')); c.drawCircle(17.6,-16,.8,fill(INK)); c.restore()
# ---------------------------------------------------------------- odometer
def odo(s,fn,quad=None):
    """rolling five-digit odometer in the hole of wag_odo / wag_dash. fn(t) → value (float)"""
    q=np.array(quad or s.meta['odo'],float); x0,y0=q[0]; x1,y1=q[2]; w,h=x1-x0,y1-y0; n=5; cw=w/n
    def f(c,t):
        v=fn(t); c.save(); c.clipRect(sk.Rect.MakeLTRB(x0,y0,x1,y1)); c.drawRect(sk.Rect.MakeLTRB(x0,y0,x1,y1),fill('14121f')); fo=SANS(h*.86); w0=fo.measureText('0')
        for i in range(n):
            p=10**(n-1-i); d=v/p; lo=math.floor(d); fr_=(v%p)/p if p>1 else 0; roll=(d-lo) if p==1 else max(0,((v%p)-(p-1))) if p>1 else 0
            X=x0+i*cw; c.drawRoundRect(sk.Rect.MakeXYWH(X+cw*.06,y0-h,cw*.88,h*3),4,4,fill('f6efdc' if i<n else 'e2553a'))
            for j in(0,1): c.drawString(str((lo+j)%10),X+cw/2-w0/2,y0+h*.80+(j-roll)*h*1.04,fo,fill(INK))
        g=sk.GradientShader.MakeLinear([(0,y0),(0,y1)],[sk.Color(10,8,30,190),sk.Color(0,0,0,0),sk.Color(0,0,0,0),sk.Color(10,8,30,190)],[0,.28,.72,1]); c.drawRect(sk.Rect.MakeLTRB(x0,y0,x1,y1),sk.Paint(Shader=g)); c.restore()
    s.prop(f,'front'); return s
# ---------------------------------------------------------------- phone close-up (hand holding, screen content fn(c,w,h,t))
def bigphone(fn,x=960,y=590,s=1.,rot=-3,buzz=None,land=False):
    def f(c,t):
        b=0 if not buzz else (3.5*math.sin(t*70) if any(a<=t<a+.5 for a in buzz) else 0); w,h=(620,350) if land else (430,760); c.save(); c.translate(x+b,y+6*math.sin(t*1.4)); c.rotate(rot); c.scale(s,s)
        pa=limb([(w*.18,h*.95),(w*.52,h*.30),(w*.40,h*.02)],[130,96,70]); ol(c,pa,SKIN,7); shd(c,pa,16,10); rr(c,-w/2-20,-h/2-22,w+40,h+44,52,'1d1a30',8); c.save(); q=bx(-w/2,-h/2,w,h,32); c.clipPath(q,True); fn(c,w,h,t); c.drawPath(poly([(-w*.1,-h/2),(w*.12,-h/2),(-w*.28,h/2),(-w*.5,h/2)]),fill('ffffff',.09)); c.restore()
        for i in range(3): fi=limb([(-w/2-34,h*(.02+.13*i)),(-w/2+22,h*(.03+.13*i))],[30,27]); ol(c,fi,SKIN,6)
        th=limb([(w*.60,h*.36),(w*.52,h*.12),(w*.36,h*.02)],[52,46,36]); ol(c,th,SKIN,6); shd(c,th,9,6); c.restore()
    return f
def callscreen(name='dan',col='3d6fb4'):
    act=Actor(name,LOOKS[name]); L=Light()
    def f(c,w,h,t):
        c.drawRect(sk.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-h/2),(0,h/2)],[hexc('5a4a9a').toColor(),hexc('2a2458').toColor()]))); 
        for i in range(3): u=(t*.7+i/3)%1; c.drawCircle(0,-h*.14,h*.13+h*.13*u,stroke('ffffff',6,.5*(1-u)))
        c.save(); q=sk.Path(); q.addCircle(0,-h*.14,h*.135); c.clipPath(q,True); c.drawPath(q,fill(col)); 
        if name in LOOKS: 
            x=_dummy(name); k=h*.135/26/ LOOKS[name].h*.72; c.translate(0,-h*.14+k*LOOKS[name].h*(LOOKS[name].leg+LOOKS[name].torso+30)*1.); c.scale(k*LOOKS[name].h,k*LOOKS[name].h); act.draw(c,x.q(t),L)
        c.restore(); c.drawCircle(0,-h*.14,h*.135,stroke('ffffff',7))
        for sg,k in((-1,'e2452f'),(1,'3fae5a')): X=sg*w*.24; R=h*.062*(1+(.06*math.sin(t*9) if sg>0 else 0)); c.drawCircle(X,h*.33,R,fill(k)); c.save(); c.translate(X,h*.33); c.rotate(135 if sg<0 else 0); c.scale(R/22,R/22); c.drawPath(spline([(-9,-7),(-4,-3),(4,-3),(9,-7),(12,-2),(8,3),(-8,3),(-12,-2)]) if 0 else spline([(-11,2),(-10,-5),(0,-8),(10,-5),(11,2),(6,2),(5,-2),(-5,-2),(-6,2)],True,.1),fill('ffffff')); c.restore()
    return f
def _dummy(name):
    sh=Shot(dict(name='D',fn=lambda s:s.color_bg('000000')),0,30); return sh.actor(name,px=(0,0),ppm=100,emo='warm',speaker='-')
def photo_ui(shot,k=.36,play=False):
    """screen content = a miniature of another set-up: shot = fn(s)"""
    sh=Shot(dict(name='P',fn=shot),0,60); surf=[None]
    def f(c,w,h,t):
        S=surf[0] or sk.Surface(1920,1080); surf[0]=S; sh.hand=0; sh.frame(S.getCanvas(),t); im=S.makeImageSnapshot(); z=max(w/1920,h/1080); W2,H2=1920*z,1080*z; c.drawImageRect(im,sk.Rect.MakeXYWH(-W2/2,-H2/2,W2,H2),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear))
        if play: c.drawCircle(w*.38,-h*.42,h*.03,fill('e2452f',.6+.4*math.sin(t*5)))
    return f
def callwin(shot,x=1500,y=250,w=560,h=330,rot=2.,t0=0):
    """picture-in-picture of the other person on a call"""
    ui=photo_ui(shot)
    def f(c,t):
        k=back(clamp((t-t0)/.35),1.6) if t>=t0 else 0
        if k<.02: return
        c.save(); c.translate(x,y+4*math.sin(t*1.6)); c.rotate(rot); c.scale(k,k); p=bx(-w/2,-h/2,w,h,30); q=sk.Path(p); q.offset(10,14); c.drawPath(q,fill(INK,.4,blur=10)); c.drawPath(p,stroke(INK,30)); c.drawPath(p,stroke('ffffff',18)); c.save(); c.clipPath(p,True); ui(c,w,h,t); c.restore(); c.restore()
    return f
def crowd(s,marks,seed0=1,look=None,items=(),**k):
    A=[]
    for i,m in enumerate(marks): L=crowd_look(seed0+i); L.scarf=['c8432f','3f8fb0','e8b23a','5f9a7a','a85a9a'][i%5]; a=s.actor(f'cr{seed0+i}',m,cast=L,yaw=k.get('yaw',lambda i:(-60,-30,-75)[i%3])(i) if callable(k.get('yaw',0)) or 'yaw' not in k else k['yaw'],emo=['neutral','warm','happy','curious'][(i+seed0)%4],pose=['pockets','holdboth','rest','hips'][i%4],look=look); A.append(a); a.scale=1.16
    for a,it in zip(A,items):
        if it: a.do(-9,pose='holdboth',dur=.01); a.hold(0,'R',it)
    return A
SPK=dict(you='LEO',leo10='PROF',papi='PAPI',nora='NORA',mathis='MATHIS',odette='ODETTE',bell='BELL',doc='DOC',lina='LINA',petit='KID',walt='WALT',shade='SHADE',dan='DANNY',penny='PENNY',dot='DOT',boss='BOSS',clerk='CLERK',scam='SCAM',tyler='TYLER',alva='ALVA',marcus='MARCUS',theo='-',rose='-',cr='-')
CUPX={'walk_cu':dict(m=((1152,1540),620)),'walk_cu_c':dict(m=((960,1540),620)),'suds_cu':dict(m=((1152,1540),620)),'suds_cu_r':dict(m=((1090,1540),620)),'suds_mural':dict(l=((640,1500),560),m=((640,1500),560),r=((1700,1500),560))}
def act(s,n,at=None,**k):
    if 'speaker' not in k: k['speaker']=next((v for p,v in SPK.items() if n.startswith(p)),'-')
    if at in CUPX.get(getattr(s,'pname',''),{}): k.update(zip(('px','ppm'),CUPX[s.pname][at])); at=None
    if at is not None and 'scale' not in k: k['scale']={'work_bank_c':1.0,'kitchen_noon_l':.98,'kitchen_cu_l':.98}.get(getattr(s,'pname',''),1.16)
    return s.actor(n,at,**k)
def drv(s,plate='f_nite',n='waltc',emo='tired',pose='lap',yaw=-8,**k): pl(s,'wag_'+plate); return act(s,n,'drvf',scale=1.0,sit=.44 if plate[0]=='d' else .50,emo=emo,pose=pose,yaw=yaw,**k)
def P2(s,x,y,sc,fn,layer='front',rot=0,**k):
    """prop at plate px, scale px per cm; fn(c,t)"""
    def f(c,t): c.save(); c.translate(x(t) if callable(x) else x,y(t) if callable(y) else y); c.rotate(rot(t) if callable(rot) else rot); q=sc(t) if callable(sc) else sc; c.scale(q,q); fn(c,t); c.restore()
    s.prop(f,layer,**k); return s
def pop(t0,s=1.,d=.32): return lambda t: s*max(.001,back(clamp((t-t0)/d),2.)) if t>=t0 else .001

def jig(s,x0,y0,x1,y1,amp=9,hz=11,t0=0,t1=99,rot=1.2,layer='back'):
    """shake a piece of the plate (fractions)"""
    T0,T1=s.T(t0),s.T(t1); L,T_,R,B=x0*PW,y0*PH,x1*PW,y1*PH
    def f(c,t):
        a=amp(t) if callable(amp) else amp
        if not(T0<=t<=T1) or a<.05: return
        c.save(); c.translate(a*math.sin(t*hz*6.28),a*.55*math.sin(t*hz*8.1+1)); c.rotate(rot*a/9*math.sin(t*hz*5.1),(L+R)/2,B); c.clipRect(sk.Rect.MakeLTRB(L,T_,R,B),sk.ClipOp.kIntersect,True); c.drawImageRect(s.img,sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.restore()
    s.prop(f,layer); return s
def foam(s,x,y,t0,n=26,vx=0,vy=-500,seed=2,sz=26,life=1.3,layer='front',g=700):
    R=random.Random(seed); B=[(R.uniform(0,.9),R.uniform(-1,1),R.uniform(.4,1.1),R.uniform(.5,1.2)) for _ in range(n)]; T0=s.T(t0)
    def f(c,t):
        for d,a,b,r in B:
            u=t-T0-d
            if 0<u<life: X=x+(vx+a*330)*u; Y=y+vy*b*u+g*u*u/2; k=sz*r*min(1,u*6)*clamp((life-u)*4); c.drawCircle(X,Y,k+3,fill(INK,.55)); c.drawCircle(X,Y,k,fill('f4fbff')); c.drawCircle(X-k*.3,Y-k*.3,k*.3,fill('ffffff'))
    s.prop(f,layer); return s
def quilt(x0,x1,y,h=120,col='3f5fa8'):
    def f(c,t):
        b=4*math.sin(t*1.7); p=spline([(x0,y-h*.75-b),(lerp(x0,x1,.3),y-h-b*2),(lerp(x0,x1,.7),y-h*.8-b),(x1,y-h*.7),(x1+14,y+20),(lerp(x0,x1,.5),y+34),(x0-10,y+18)],True,.14); ol(c,p,col,7); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
        for i in range(12): X=x0+i*(x1-x0)/11; c.drawLine(X,y-300,X+20,y+80,stroke('e2652a',14,.75))
        for i in range(5): c.drawLine(x0-40,y-h+i*44,x1+40,y-h*.9+i*44,stroke('f4e2b0',8,.6))
        c.restore(); c.drawPath(p,stroke(INK,7))
    return f

def heartp(x,y,r): p=sk.Path(); p.moveTo(x,y+r*.8); p.cubicTo(x-r*1.5,y-r*.2,x-r*.7,y-r*1.1,x,y-r*.35); p.cubicTo(x+r*.7,y-r*1.1,x+r*1.5,y-r*.2,x,y+r*.8); return p
def mir(s,emo='smug',yaw=8,m=1.25,m1=1.1,bl=5,**k):
    pl(s,'wag_f_nite',blur=bl,fg=False,grade=dict(sat=.6,tint=(.62,.6,.95))); a=act(s,'shade',px=(1152,1560),ppm=640,emo=emo,yaw=yaw,**k); a.look.h=1.06; fr(s,a,m,m1,dy=-.02); mirror(s); return a
def out(s,n,x=1152,ppm=620,bg='lot_wide',bl=8,y=1540,grade=None,**k): # medium shot in the snowy lot
    pl(s,bg,blur=bl,grade=grade or dict(tint=(1.06,1.0,.98),bright=.04)); s.fg=[]; return act(s,n,px=(x,y),ppm=ppm,**k)
def vband(c,p0,r0,p1,r1,p2,r2,w,col,ph,loose=0):
    """belt round three pulleys (convex hull of circles), ph = running marks"""
    pts=[]
    for (x,y),r in((p0,r0),(p1,r1),(p2,r2)): pts+=[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,2*math.pi,48,endpoint=False)]
    pts=sorted(set(pts)); H=[]
    for S in(pts,pts[::-1]):
        h=[]
        for q in S:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])<=0: h.pop()
            h.append(q)
        H+=h[:-1]
    P=poly(H); c.drawPath(P,stroke(INK,w+16)); c.drawPath(P,stroke(col,w)); q=stroke('ffffff',w*.22,.55); q.setPathEffect(sk.DashPathEffect.Make([70,60],ph)); c.drawPath(P,q)
def smokey(s,x,y,n=14,t0=0,col='ffffff',al=.5,sz=60,up=260,vx=60,layer='front'):
    R=random.Random(7); B=[(R.uniform(0,1),R.uniform(-1,1),R.uniform(.6,1.3)) for _ in range(n)]
    def f(c,t):
        for ph,a,k in B:
            u=((t-t0)*.45+ph)%1
            if t>t0+ph*.6: c.drawCircle(x+a*70*u+vx*u*3,y-up*u*k,sz*k*(.35+u),fill(col,al*math.sin(math.pi*u),blur=16))
    s.prop(f,layer); return s
