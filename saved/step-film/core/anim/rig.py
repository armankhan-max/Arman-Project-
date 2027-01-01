"""3D-boned, 2D-inked cartoon rig. Units: cm in body space, x = screen right, y = up, z = toward camera."""
import math, random, functools
import numpy as np, skia as sk
INK='24126b'
def hexc(s):
    if isinstance(s,(tuple,list)): return sk.Color4f(*(list(s)+[1.0])[:4])
    s=s.lstrip('#'); a=1.0
    if len(s)==8: a=int(s[6:],16)/255
    return sk.Color4f(int(s[0:2],16)/255,int(s[2:4],16)/255,int(s[4:6],16)/255,a)
def fill(c,a=1.0,blur=0,blend=None):
    c=hexc(c); p=sk.Paint(AntiAlias=True); p.setColor4f(sk.Color4f(c.fR,c.fG,c.fB,c.fA*a))
    if blur: p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,blur))
    if blend is not None: p.setBlendMode(blend)
    return p
def stroke(c,w,a=1.0,cap=True):
    p=fill(c,a); p.setStyle(sk.Paint.kStroke_Style); p.setStrokeWidth(w)
    p.setStrokeCap(sk.Paint.kRound_Cap if cap else sk.Paint.kButt_Cap); p.setStrokeJoin(sk.Paint.kRound_Join); return p
def lerp(a,b,x): return a+(b-a)*x
def clamp(x,a=0.,b=1.): return a if x<a else b if x>b else x
def smooth(x): x=clamp(x); return x*x*(3-2*x)
def back(x,s=1.3):
    x=clamp(x)-1; return x*x*((s+1)*x+s)+1
def mix(c1,c2,x):
    a,b=hexc(c1),hexc(c2); return (lerp(a.fR,b.fR,x),lerp(a.fG,b.fG,x),lerp(a.fB,b.fB,x),lerp(a.fA,b.fA,x))
def V(*a): return np.array(a,float)
def poly(pts,closed=True):
    p=sk.Path(); p.moveTo(*map(float,pts[0]))
    for q in pts[1:]: p.lineTo(float(q[0]),float(q[1]))
    if closed: p.close()
    return p
def spline(pts,closed=True,k=1/6):
    """Catmull-Rom path through 2D points"""
    n=len(pts); p=sk.Path(); p.moveTo(float(pts[0][0]),float(pts[0][1]))
    for i in range(n if closed else n-1):
        g=lambda j: pts[j%n] if closed else pts[min(max(j,0),n-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        p.cubicTo(float(b[0]+(c[0]-a[0])*k),float(b[1]+(c[1]-a[1])*k),float(c[0]-(d[0]-b[0])*k),float(c[1]-(d[1]-b[1])*k),float(c[0]),float(c[1]))
    if closed: p.close()
    return p
def crom(pts,n=6,closed=True):
    out=[]; m=len(pts); P=[np.array(p,float) for p in pts]
    for i in range(m if closed else m-1):
        g=lambda j: P[j%m] if closed else P[min(max(j,0),m-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: out.append(P[-1])
    return out
def capsule(path,p0,r0,p1,r1):
    """add tapered capsule (consistent winding) to path"""
    d=math.hypot(p1[0]-p0[0],p1[1]-p0[1])
    path.addCircle(float(p0[0]),float(p0[1]),float(r0)); path.addCircle(float(p1[0]),float(p1[1]),float(r1))
    if d<1e-3 or d<=abs(r0-r1): return
    a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); b=math.acos(clamp((r0-r1)/d,-1,1))
    q=[(p0[0]+r0*math.cos(a-b),p0[1]+r0*math.sin(a-b)),(p1[0]+r1*math.cos(a-b),p1[1]+r1*math.sin(a-b)),
       (p1[0]+r1*math.cos(a+b),p1[1]+r1*math.sin(a+b)),(p0[0]+r0*math.cos(a+b),p0[1]+r0*math.sin(a+b))]
    path.moveTo(*map(float,q[0]))
    for s in q[1:]: path.lineTo(*map(float,s))
    path.close()
def limb(pts,rad):
    p=sk.Path()
    for i in range(len(pts)-1): capsule(p,pts[i],rad[i],pts[i+1],rad[i+1])
    p.setFillType(sk.PathFillType.kWinding); return p
def bendlimb(a,b,c,ra,rb,rc,n=5):
    """smooth elbow/knee: small arc round the middle joint"""
    a,b,c=[np.array(x[:2],float) for x in(a,b,c)]
    k=.26; p1=lerp(b,a,k); p2=lerp(b,c,k); pts=[a]; rad=[ra]
    for i in range(n):
        t=i/(n-1); pts.append((1-t)**2*p1+2*t*(1-t)*b+t*t*p2); rad.append(lerp(lerp(rb,ra,k),lerp(rb,rc,k),t) if n>1 else rb)
    pts.append(c); rad.append(rc); return limb(pts,rad)

class Light:
    """dir: 2D unit vector pointing TOWARD the key light on screen (x right, y DOWN). Two-tone cel shadow falls on the other side."""
    def __init__(s,dir=(-.6,-.8),shade=(.74,.66,.89),tint=(1,1,1),rim=None,rim_a=.55,amount=1.0):
        n=math.hypot(*dir) or 1; s.dx,s.dy=dir[0]/n,dir[1]/n; s.shade=shade; s.tint=tint; s.rim=rim; s.rim_a=rim_a; s.amount=amount

class Ink:
    """draws one shape with outline + hard two-tone shadow + rim"""
    def __init__(s,c,L,ol=1.7): s.c=c; s.L=L; s.ol=ol
    def outline(s,path,w=None,col=INK): s.c.drawPath(path,stroke(col,2*(w or s.ol)))
    def body(s,path,col,sh=5.,outline=True,shade=True,rim=True):
        c=s.c
        if outline: s.outline(path)
        c.drawPath(path,fill(col)); s.volume(path)
        if shade: s.shadow(path,sh)
        if rim: s.rimlight(path)
    def shadow(s,path,off,a=1.0,offpath=None):
        L=s.L; c=s.c; k=a*L.amount
        if k<=0: return
        c.save(); c.clipPath(path,sk.ClipOp.kIntersect,True)
        q=sk.Path(offpath or path); q.offset(L.dx*off,L.dy*off); c.clipPath(q,sk.ClipOp.kDifference,True)
        r,g,b=[lerp(1,v,k) for v in L.shade]
        c.drawPath(path,fill((r,g,b,1),blend=sk.BlendMode.kMultiply)); c.restore()
    def volume(s,path,k=1.):
        b=path.getBounds(); w,h=b.width(),b.height()
        if w<3 or h<3: return
        cx,cy=b.centerX(),b.centerY(); L=s.L; q=.5*max(w*abs(L.dx)+h*abs(L.dy),6)
        s.c.drawPath(path,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(cx+L.dx*q,cy+L.dy*q),(cx-L.dx*q,cy-L.dy*q)],[sk.Color(255,250,235,int(62*k)),sk.Color(255,250,240,0),sk.Color(84,40,170,0),sk.Color(84,40,170,int(44*k))],[0,.38,.55,1.])))
    def rimlight(s,path,w=1.6):
        L=s.L
        if not L.rim: return
        c=s.c; c.save(); c.clipPath(path,sk.ClipOp.kIntersect,True); q=sk.Path(path); q.offset(L.dx*w,L.dy*w)
        q2=sk.Path(path); q2.offset(-L.dx*w,-L.dy*w); c.clipPath(q2,sk.ClipOp.kDifference,True)
        c.drawPath(path,fill(L.rim,L.rim_a,blend=sk.BlendMode.kScreen)); c.restore()
    def cast(s,onto,caster,off,a=.55):
        """caster drops a hard shadow onto another shape, away from the light"""
        c=s.c; c.save(); c.clipPath(onto,sk.ClipOp.kIntersect,True); q=sk.Path(caster); q.offset(-s.L.dx*off,abs(s.L.dy)*off)
        r,g,b=[lerp(1,v,a*s.L.amount) for v in s.L.shade]; c.drawPath(q,fill((r,g,b,1),blend=sk.BlendMode.kMultiply)); c.restore()

# ------------------------------------------------------------------ faces
F0=dict(browh=0,browa=0,browd=0,lid=.06,low=0,eye=1,smile=.12,mw=1,mopen=0,skew=0,blush=0,tear=0,sweat=0,gloss=0,wob=0,teeth=0,hp=0,sh=0,slump=0,dark=0)
def _f(**k): d=dict(F0); d.update(k); return d
# browh up+, browa: + = sad/worried (inner ends up), - = angry; browd = asymmetry; lid upper lid 0..1; low lower lid 0..1; hp head pitch (deg, + = down); sh shoulders up; slump
def safe_union(p):
    try: return sk.Op(p,p,sk.PathOp.kUnion_PathOp)
    except RuntimeError:
        q=sk.Path(p); q.offset(.013,.007)
        try: return sk.Op(q,q,sk.PathOp.kUnion_PathOp)
        except RuntimeError: return p
EMO=dict(
 neutral=_f(), warm=_f(smile=.5,low=.18,browh=1), happy=_f(smile=1,low=.42,browh=3,mw=1.15), laugh=_f(smile=1,low=.8,lid=.35,browh=4,mopen=.75,mw=1.25,hp=-8,teeth=1),
 grin=_f(smile=1,low=.35,browh=2,mw=1.35,teeth=1,mopen=.3), smug=_f(smile=.6,lid=.42,browd=5,skew=.6,low=.2,hp=-4),
 dry=_f(lid=.48,smile=-.05,browa=-2,browh=-1), suspicious=_f(lid=.4,low=.3,browd=7,browa=-5,smile=-.25,skew=.4),
 curious=_f(browd=6,browh=3,eye=1.08,smile=.1,skew=.2), shock=_f(eye=1.3,lid=0,browh=9,mopen=.6,mw=.6,smile=-.1,hp=-4,sh=3), wow=_f(eye=1.28,lid=0,browh=8,smile=.6,mopen=.5,mw=.8,gloss=.6,sh=2),
 nervous=_f(browa=8,browh=3,smile=.35,mw=.8,sweat=.7,blush=.6,sh=4,wob=.4), shy=_f(browa=7,lid=.3,smile=.4,mw=.7,blush=1,hp=9,sh=3),
 worried=_f(browa=10,browh=2,smile=-.4,mw=.8,eye=1.05), scared=_f(browa=12,browh=5,eye=1.25,lid=0,smile=-.6,mw=.9,mopen=.15,wob=.6,sh=6,sweat=.6),
 sad=_f(browa=12,lid=.32,smile=-.65,mw=.8,hp=9,slump=.5), hurt=_f(browa=13,browh=2,lid=.12,smile=-.75,mw=.75,wob=1,gloss=1,eye=1.08), cry=_f(browa=14,lid=.45,low=.4,smile=-.9,mw=1,mopen=.22,wob=1,tear=1,gloss=1,blush=.5,hp=6,slump=.6,sh=3),
 happycry=_f(browa=10,low=.65,lid=.25,smile=.9,mw=1.1,tear=1,gloss=1,blush=.5,browh=3), angry=_f(browa=-13,browh=-4,lid=.24,low=.2,smile=-.6,mw=.9,sh=3), ashamed=_f(browa=9,lid=.55,smile=-.45,mw=.7,hp=15,slump=.7,blush=.4),
 tired=_f(lid=.55,browa=5,smile=-.2,mw=.75,slump=.7,hp=6,dark=.7), gentle=_f(lid=.25,low=.2,smile=.4,browa=6,browh=1), frozen=_f(smile=.95,teeth=1,mopen=.24,mw=1.35,eye=1.18,lid=0,browh=5,sweat=1), 
 bored=_f(lid=.58,smile=-.15,browh=-1,mw=.8), determined=_f(browa=-7,browh=-1,lid=.12,smile=-.1,mw=.8), closed=_f(lid=1,smile=.15), sleepclosed=_f(lid=1,smile=0,browa=3), disgust=_f(browa=-5,browd=5,lid=.35,low=.4,smile=-.7,skew=-.7,mw=.8), yell=_f(browa=-8,browh=3,mopen=.8,mw=1.1,smile=.2,teeth=1,hp=-8,sh=3), proud=_f(lid=.5,smile=.8,browh=4,hp=-10,low=.3), blank=_f(smile=0,eye=1.02))

SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g',' ':''}
def seg7(c,tx,x,y,h,col,a=1.,off=None,slant=.08):
    """lit digits, centred at x,y, height h"""
    w=h*.52; g=h*.30; W=len(tx)*(w+g)-g; lw=h*.155
    for i,ch in enumerate(tx):
        X=x-W/2+i*(w+g); P=dict(tl=(X,y-h/2),tr=(X+w,y-h/2),ml=(X,y),mr=(X+w,y),bl=(X,y+h/2),br=(X+w,y+h/2)); P={k:(u-(v-y)*slant,v) for k,(u,v) in P.items()}; L=dict(a=('tl','tr'),b=('tr','mr'),c=('mr','br'),d=('bl','br'),e=('ml','bl'),f=('tl','ml'),g=('ml','mr')); on=SEG.get(ch,'')
        for s_,(p,q) in L.items():
            if s_ not in on and off is None: continue
            A,B=np.array(P[p]),np.array(P[q]); u=(B-A)/np.linalg.norm(B-A)*lw*(.62 if h>=5 else .30); c.drawPath(poly([A+u,B-u],False),stroke(col if s_ in on else off,lw,a if s_ in on else 1.,cap=False if h<5 else True))
# ------------------------------------------------------------------ hands: shape -> (curl index,mid,ring, thumb, spread)
HAND=dict(relax=(.35,.45,.55,.3,.35),open=(0,0,0,0,1),flat=(0,.02,.05,.1,.12),fist=(1,1,1,1,0),point=(0,1,1,.8,0),grip=(.72,.75,.78,.5,.1),pinch=(.5,.55,.35,.55,.2),peace=(0,0,1,1,.7),claw=(.45,.45,.45,.3,.8),thumb=(1,1,1,-.5,0))
# ------------------------------------------------------------------ poses: per hand (out, up from shoulder, forward, shape, wrist deg), elbow pole (out,up,fwd)
_r=(5,-43,5,'relax',0)
def P(R,L=None,**k): return dict(R=R,L=L or R,**k)
POSE=dict(
 rest=P(_r), hips=P((3,-33,3,'fist',0),pole=(1,0,-.6)), pockets=P((0,-30,9,'fist',0),pole=(.8,-.2,-.8)), pocketR=P((1,-37,10,'fist',0),_r,pole=(.8,-.2,-.8)),
 crossed=P((-22,-17,17,'flat',0),(-20,-21,21,'relax',0),pole=(1,-.6,0)), shrug=P((22,-14,14,'open',-50),pole=(.3,-1,-.4),sh=6), lap=P((-5,-38,24,'relax',0)), knees=P((0,-34,30,'relax',0)),
 clasp=P((-13,-28,22,'grip',0),(-12,-27,23,'grip',0)), chest=P((-15,-15,16,'flat',0),_r), chest2=P((-15,-14,16,'flat',0),(-14,-18,18,'flat',0)),
 up=P((21,36,6,'open',0)), cheer=P((21,36,5,'fist',0)), upR=P((21,36,6,'open',0),_r), pointR=P((14,-6,40,'point',0),_r), pointup=P((22,16,16,'point',0),_r), pointout=P((40,2,12,'point',0),_r),
 wave=P((26,22,10,'open',0),_r,wave=1), chin=P((-6,2,24,'grip',0),(-14,-20,20,'flat',0)), scratch=P((14,34,-4,'claw',0),_r,scr=1), facepalm=P((-15,20,20,'open',0),_r), hidemouth=P((-13,3,25,'flat',0),(-14,-26,20,'relax',0)),
 holdR=P((-4,-14,28,'grip',0),_r), holdboth=P((-7,-16,28,'grip',0)), holdlow=P((-6,-28,26,'grip',0)), showR=P((21,2,26,'pinch',0),_r), highR=P((21,36,8,'pinch',0),_r), phone=P((-9,-10,24,'grip',0),(-11,-14,24,'relax',0)), call=P((9,14,10,'grip',-20),_r,pole=(1,-1,.1)),
 reach=P((0,-6,44,'open',0),_r), reachL=P(_r,(0,-6,44,'open',0)), tummy=P((-14,-32,16,'flat',0)), wipe=P((-10,21,19,'fist',0),_r), wide=P((38,4,8,'open',0)), mid=P((14,-10,26,'flat',0)), hug=P((-14,-4,30,'flat',0)), brace=P((8,-30,14,'claw',0)),
 spoon=P((-8,2,24,'pinch',0),(-4,-26,24,'relax',0)), work=P((-10,-24,28,'pinch',0),(-8,-26,28,'grip',0)), pushR=P((-2,-8,44,'flat',0)), self=P((-14,-10,16,'point',180),_r), run=P((4,-20,10,'fist',0)))

SKIN='fdfcff'
class Look:
    def __init__(s,**k):
        s.h=1.0; s.head=24.5; s.skin=SKIN; s.hair='e9c877'; s.hairhi='f7e3a4'; s.style='messy'; s.brow=None; s.top='d9822b'; s.outfit='jacket'; s.inner='f3efe6'; s.pants='3f5fa8'; s.shoe='f7f4ef'
        s.leg=50; s.torso=43; s.sw=17.; s.ww=14.; s.depth=11.5; s.arm=22.5; s.boot=None; s.hband=None; s.crown=0; s.fem=0; s.glasses=0; s.stache=0; s.old=0; s.brows=1; s.skirt=0; s.hat=None; s.sleeve=None; s.cuff=None; s.belly=0; s.lash=0; s.band='ff5d73'
        s.__dict__.update(k)
LOOKS=dict(
 tum=Look(h=.98,hair='2c2748',hairhi='5d56a0',style='pony',outfit='cardi',top='a9b0c4',inner='ffffff',pants='3d4a86',shoe='ffffff',sw=23.5,ww=15.5,fem=1,lash=1,band='ffc23d',arm=23.5),
 chloe=Look(h=1.07,hair='e8a93a',hairhi='ffe08a',style='long',outfit='varsity',top='d92b4b',inner='ffffff',sleeve='ffffff',pants='2b2f63',shoe='c9803a',boot='c9803a',sw=21,ww=13.6,fem=1,lash=1,leg=54,arm=24,hband='ffffff'),
 sienna=Look(h=1.02,hair='7a3fc0',hairhi='b98af0',style='bob',outfit='sweater',top='2fb7a6',inner='ffffff',pants='3a3f78',shoe='ffd23f',sw=20.5,ww=13.4,fem=1,lash=1,arm=23.5),
 g1=Look(h=1.0,hair='6b3a22',hairhi='a8663f',style='bun',outfit='hoodie',top='f2a33a',inner='ffffff',pants='4a5fae',shoe='ffffff',sw=20.5,ww=13.6,fem=1,lash=1,arm=23.5),
 g2=Look(h=1.04,hair='2a2036',hairhi='54456e',style='afro',outfit='sweater',top='ee6fa2',inner='ffffff',pants='3a3f78',shoe='5fd0c0',sw=20.5,ww=13.6,fem=1,lash=1,arm=23.5),
 viewer=Look(h=1.0,hair='b5532a',hairhi='e88a55',style='messy',outfit='tee',top='3f86e0',inner='3f86e0',pants='3a3f78',shoe='ffffff',sw=21.5,ww=14.5,arm=23.5),
 lift=Look(h=1.02,hair='2c2748',hairhi='5d56a0',style='pony',outfit='tee',top='ee4f7a',inner='ee4f7a',pants='3d4a86',shoe='ffffff',sw=27,ww=16.5,fem=1,lash=1,band='ffc23d',arm=24,musc=1.),
 tum8=Look(h=.70,head=27,hair='2c2748',hairhi='5d56a0',style='pony',outfit='tee',top='ffc93f',inner='ffc93f',pants='4a6fd0',shoe='ff5d73',sw=20,ww=15,fem=1,lash=1,band='ff5d73',arm=21,leg=42,torso=38),
 friend=Look(h=.71,head=27,hair='c8562c',hairhi='f09a5a',style='flip',outfit='hoodie',top='58b8ea',inner='ffffff',pants='7a5ab8',shoe='ffd23f',sw=19.5,ww=14,fem=1,lash=1,arm=21,leg=42,torso=38),
 mom=Look(h=1.10,hair='2c2748',hairhi='5d56a0',style='bob',outfit='varsity',top='a8487c',inner='ffe9d2',sleeve='a8487c',pants='3a3f78',shoe='6b3a5a',sw=21,ww=15,fem=1,lash=1,arm=24),
 maya=Look(h=1.0,hair='2b2740',hairhi='5a5590',style='bob',outfit='sweater',top='ffffff',inner='ffffff',sleeve='ffffff',pants='3f8fd6',shoe='ffd23f',sw=21,ww=13.8,fem=1,lash=1,arm=23.5,over='3f8fd6',paint='ffd02e',stripe='ff8a5a'),
 noah=Look(h=1.04,hair='b06a34',hairhi='e2a062',style='messy',outfit='hoodie',top='58b06a',inner='ffffff',pants='4a4f86',shoe='ffffff',sw=20.5,ww=13.6,arm=23.5,wb='8f98b8',lid='f2683c'),
 cap=Look(h=1.12,hair='3a2432',hairhi='74506a',style='swoop',outfit='tee',top='ffffff',inner='ffffff',pants='d92b4b',shoe='2b2f63',sw=24,ww=14.6,arm=24.5,pin='ff4a4a',hband='ff4a4a',leg=54),
 coach=Look(h=1.10,hair='8a8fa8',hairhi='c4c8dc',style='cap',hat='3f7fe0',outfit='track',top='3f7fe0',inner='ffffff',sleeve='3f7fe0',pants='2b3f86',shoe='ffffff',stache=1,sw=22.5,ww=18.5,belly=5,arm=24),
 tumh=Look(h=.98,hair='2c2748',hairhi='5d56a0',style='pony',outfit='tee',top='3fb6a8',inner='3fb6a8',pants='4a4f96',shoe='ffd23f',sw=25.5,ww=16,fem=1,lash=1,band='ffc23d',arm=23.5,musc=.85),
 kira=Look(h=1.17,hair='d8344f',hairhi='ff8a94',style='pony',outfit='varsity',top='ffffff',inner='2a2740',sleeve='ffffff',cuff='f2b632',pants='2a2740',shoe='f2b632',sw=22.5,ww=14.2,fem=1,lash=1,leg=54,arm=25,band='f2b632',tape='f0dfbf',shades=1),
 run1=Look(h=1.0,hair='e8703a',hairhi='ffb27a',style='pony',outfit='tee',top='ffc93f',inner='ffc93f',pants='3a3f78',shoe='ffffff',sw=21,ww=14,fem=1,lash=1,band='4f86d8',arm=23.5),
 j1=Look(h=1.08,hair='e9c877',hairhi='fff0b8',style='bob',outfit='varsity',top='2a2740',inner='f2b632',sleeve='f2b632',pants='5a5f9a',shoe='ffffff',sw=21.5,ww=14.2,fem=1,lash=1,arm=24),
 j2=Look(h=1.03,hair='3a2432',hairhi='74506a',style='afro',outfit='varsity',top='2a2740',inner='f2b632',sleeve='f2b632',pants='3a3f78',shoe='ffffff',sw=20.5,ww=13.8,fem=1,lash=1,arm=23.5),
 j3=Look(h=1.0,hair='6b3a22',hairhi='a8663f',style='long',outfit='varsity',top='2a2740',inner='f2b632',sleeve='f2b632',pants='5a5f9a',shoe='ffffff',sw=20.5,ww=13.6,fem=1,lash=1,arm=23.5,hband='f2b632'),
 j4=Look(h=1.05,hair='3f9fa8',hairhi='8fe0e0',style='bun',outfit='varsity',top='2a2740',inner='f2b632',sleeve='f2b632',pants='3a3f78',shoe='ffffff',sw=20.5,ww=13.6,fem=1,lash=1,arm=23.5),
 driver=Look(h=1.05,hair='4a4658',style='cap',hat='2f6fd0',outfit='vest',top='3a5fae',inner='cfe0ff',sleeve='cfe0ff',pants='2b2f63',shoe='2b2440',stache=1,sw=21,ww=17,belly=3))
def crowd_look(seed):
    r=random.Random(seed*7919+13); L=Look(h=r.uniform(.94,1.08),skin=SKIN,hair=r.choice(['2d2433','5a3420','7d4a2a','c98a3c','e9c877','b04a2c','43306a']),
        style=r.choice(['messy','swoop','flat','bob','long','flip','bun','afro']),outfit=r.choice(['sweater','tee','hoodie','varsity','sweater']),top=r.choice(['e2574c','f0a63a','4f9d5a','4b7fd0','9b59b6','e87fa8','2bb0a6','6d6a8a','f2e3c6']),
        inner=r.choice(['f4efe2','ffd166','333a5a']),pants=r.choice(['394060','3f5fa8','5b4a55','2e3350','8a7a5a']),shoe=r.choice(['f7f4ef','e8443a','f2b134','39406a']))
    L.hairhi=mix(L.hair,'ffffff',.25); L.sleeve=None; L.sw=20.5; L.arm=23.3
    if L.style in('bob','long','flip','bun'): L.fem=1; L.lash=1; L.sw=19.5; L.ww=13.4
    return L

def ik(a,t,l1,l2,pole):
    """3D two-bone IK; returns (joint,end)"""
    d=t-a; D=np.linalg.norm(d); m=(l1+l2)*.998
    if D>m: d=d*(m/D); D=m
    D=max(D,abs(l1-l2)+1e-2,1e-3); u=d/D; x=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(0,l1*l1-x*x))
    p=pole-u*np.dot(pole,u); n=np.linalg.norm(p); p=p/n if n>1e-4 else V(0,0,-1)
    return a+u*x+p*h, a+d

class Spring:
    def __init__(s,k=90,c=9): s.x=None; s.v=0; s.k=k; s.c=c
    def step(s,target,dt):
        if s.x is None: s.x=target+0.0; s.v=target*0.0; return s.x
        for _ in range(4):
            h=dt/4; s.v=s.v+(s.k*(target-s.x)-s.c*s.v)*h; s.x=s.x+s.v*h
        return s.x

HAIRLINE=dict( # fringe from char's right (lon -) to left, degrees (lon,lat); then nape
 messy=([(-92,-4),(-78,16),(-64,12),(-50,36),(-34,28),(-20,44),(-4,33),(12,47),(26,33),(42,42),(56,24),(72,26),(92,-4)],-34),
 swoop=([(-92,-2),(-74,18),(-56,34),(-30,46),(0,50),(26,42),(46,26),(62,32),(78,14),(92,-2)],-34),
 flat=([(-92,0),(-76,26),(-58,36),(-30,40),(0,41),(30,40),(58,36),(76,26),(92,0)],-30),
 long=([(-96,-60),(-74,-20),(-62,12),(-44,34),(-16,46),(4,42),(24,40),(46,26),(62,8),(76,-20),(96,-60)],-88),
 bob=([(-96,-45),(-72,-14),(-60,16),(-40,30),(-8,34),(20,40),(48,28),(66,4),(74,-16),(96,-45)],-70),
 flip=([(-96,-45),(-72,-10),(-60,20),(-30,34),(0,30),(30,34),(60,20),(72,-10),(96,-45)],-72),
 bun=([(-92,-6),(-72,22),(-46,42),(0,50),(46,42),(72,22),(92,-6)],-36),
 pony=([(-94,-10),(-76,14),(-60,30),(-34,38),(-12,47),(4,36),(24,44),(46,36),(64,22),(78,8),(94,-10)],-36), braid=([(-94,-10),(-74,20),(-50,38),(-10,48),(6,44),(24,48),(50,36),(74,18),(94,-10)],-40),
 net=([(-92,-4),(-72,22),(-46,38),(0,42),(46,38),(72,22),(92,-4)],-36),
 afro=([(-92,-10),(-74,16),(-50,32),(0,38),(50,32),(74,16),(92,-10)],-44),
 cap=([(-92,-2),(-76,14),(-50,24),(0,26),(50,24),(76,14),(92,-2)],-30), bucket=([(-92,-2),(-76,14),(-50,22),(0,24),(50,22),(76,14),(92,-2)],-30))

class Actor:
    def __init__(s,name,look=None,seed=0):
        s.name=name; s.look=look or LOOKS[name]; s.seed=seed or sum(map(ord,name)); s.jacket_on=False
        s.hs=Spring(70,7); s.hs2=Spring(45,5); s.prev=None; s.info={}
    # q: dict of resolved numeric params for this frame
    def pose3d(s,q,dt):
        K=s.look; B={}
        yaw=math.radians(q['yaw']); tw=math.radians(q['twist']); cy=yaw+tw
        S=lambda a:V(math.cos(a),0,-math.sin(a)); Fv=lambda a:V(math.sin(a),0,math.cos(a)); up=V(0,1,0)
        leg=K.leg; f=Fv(yaw); sd=S(yaw)
        breath=math.sin(q['t']*2.1+s.seed)*.5
        slump=q['slump']; crouch=q['crouch']
        py=((leg*.97+2)*.985+6.5-crouch*leg*.55+q['bob']) if q['sit'] is None else q['sit']+6+q['bob']
        pel=V(0,py,0)+sd*q['sway']+f*q['shiftb']
        lean=math.radians(q['lean']+slump*9); side=math.radians(q['side'])
        cf=Fv(cy); cs=S(cy)
        ax=up*math.cos(lean)*math.cos(side)+cf*math.sin(lean)+cs*math.sin(side); ax/=np.linalg.norm(ax)
        tl=K.torso-slump*2+breath*.6
        chest=pel+ax*tl; mid=pel+ax*tl*.5-cf*(2+slump*4)*.6
        neck=chest+ax*3
        hy=cy+math.radians(q['hyaw']); hp=math.radians(q['hpitch']); hr=math.radians(q['hroll'])
        hf=Fv(hy); hsd=S(hy)
        nod=up*math.cos(hp)+hf*math.sin(hp)*.8+hsd*math.sin(hr)*.8
        head=neck+nod/np.linalg.norm(nod)*(K.head*.86)+cf*(1.5+slump*4)
        B.update(pel=pel,mid=mid,chest=chest,neck=neck,head=head,hy=hy,hp=hp,hr=hr,cy=cy,yaw=yaw,ax=ax,cs=cs,cf=cf,sd=sd,f=f)
        shr=q['sh']+breath*.4
        for h,sg in(('R',-1),('L',1)):
            sh=chest+cs*sg*(K.sw-3.5)-ax*5+up*shr*.7
            o=q['hand'+h]; # out,up,fwd
            tgt=sh+cs*sg*o[0]+up*o[1]+cf*o[2]
            if q.get('abs'+h) is not None: tgt=lerp(tgt,np.array(q['abs'+h],float),q['absw'+h])
            pl=q['pole'+h]; pole=cs*sg*pl[0]+up*pl[1]+cf*pl[2]
            ax=1+q.get('armx',0)*(q.get('armh',0) in(0,'RL'.index(h)+1)); el,wr=ik(sh,tgt,K.arm*K_ARM(K)*ax,K.arm*K_ARM(K)*.96*ax,pole)
            B['sh'+h],B['el'+h],B['wr'+h]=sh,el,wr
            hip=pel+sd*sg*(K.ww*.52)-up*1
            fo=q['foot'+h]; ank=sd*sg*fo[0]+up*(fo[1]+5.5)+f*fo[2]
            if q['sit'] is None: ank=ank+sd*q['sway']*0
            fpitch=math.radians(q['fpitch'+h])
            ank=ank+up*max(0,math.sin(-fpitch))*8*0
            l2=leg*.47+1
            if q['sit'] is not None: l2=lerp(l2,max(l2,min(leg*.95,(hip[1]-ank[1])*.95)),q.get('sitk',1)) # seated: shin reaches from seat height to the floor
            kn,an=ik(hip,ank,leg*.5+1,l2,f*1.0+sd*sg*q['kneeout'])
            toe=f*math.cos(fpitch)+up*math.sin(fpitch)+sd*sg*.18
            B['hip'+h],B['kn'+h],B['an'+h],B['toe'+h]=hip,kn,an,toe/np.linalg.norm(toe)
        return B
    def draw(s,c,q,L,pitch=.14,ol=1.7,dt=1/24,shadowpass=False):
        """canvas origin = floor point under actor, y down, 1 unit = 1 cm (already scaled by look.h)"""
        w_=q.get('wet',0); s.look0=getattr(s,'look0',s.look)
        if w_>.01:
            K=Look(); K.__dict__.update(s.look0.__dict__); K.hair=mix(K.hair,'14123a',.45*w_); K.hairhi=mix(K.hairhi,'c8ecff',.7*w_); K.top=mix(K.top,'4d5f8c',.55*w_); K.inner=mix(K.inner,'bcd6ee',.7*w_); K.pants=mix(K.pants,'1f2a5c',.35*w_); s.look=K
        else: s.look=s.look0
        K=s.look; s.skh=mix(K.skin,'ff4fa0',.78*q.get('pink',0)) if q.get('pink',0)>.01 else K.skin
        B=s.pose3d(q,dt); cp,sp=math.cos(pitch),math.sin(pitch)
        pr=lambda p:(p[0],-(p[1]*cp-p[2]*sp)); dz=lambda p:p[2]*cp+p[1]*sp
        s.B=B; s.pr=pr; I=Ink(c,L,ol); s.I=I; s.q=q; s.c=c; s.L=L
        hx,hyy=pr(B['head'])
        lag=s.hs.step(np.array([hx,hyy],float),dt); lag2=s.hs2.step(np.array([hx,hyy],float),dt)
        g=math.sin(q['t']*1.3+s.seed)*.6
        s.sw1=np.clip(lag-np.array([hx,hyy]),-9,9)+[g*.5+q['wind']*4,0]; s.sw2=np.clip(lag2-np.array([hx,hyy]),-14,14)+[g+q['wind']*7,0]
        facing=math.cos(B['cy']) # >0 front
        order=[]
        # --- legs
        legs=sorted('RL',key=lambda h:dz(B['kn'+h])+dz(B['an'+h]))
        armz={h:(dz(B['el'+h])*.5+dz(B['wr'+h]))/1.5-dz((B['chest']+B['pel'])/2) for h in'RL'}
        if K.style in('long','flip','bob') and math.cos(B['hy'])>-.2: s.backhair(False)
        behind=[h for h in 'RL' if (dz(B['wr'+h])*.6+dz(B['el'+h])*.4)-dz((B['chest']*.4+B['pel']*.6))*1.0 < -2.0 and q['front'+h]==0]
        front=[h for h in'RL' if h not in behind]
        behind.sort(key=lambda h:armz[h]); front.sort(key=lambda h:armz[h])
        if q.get('pack',0)>.01 and facing>=0: s.packback()
        for h in behind: s.arm(h)
        if q['legs']:
            for h in legs: s.leg(h)
        s.torso(); s.overlay()
        if q.get('pack',0)>.01 and facing<0: s.packback()
        high=[h for h in front if pr(B['wr'+h])[1]<pr(B['neck'])[1]+2]; low=[h for h in front if h not in high]
        for h in low: s.arm(h,cast=True)
        s.headdraw()
        if K.style in('long','flip','bob') and math.cos(B['hy'])<=-.2: s.backhair(True)
        for h in high: s.arm(h)
    # -------------------------------------------------- clothes
    def topcol(s): return s.look.top
    def sleevecol(s):
        K=s.look
        if s.jacket_on: return 'd9822b'
        return K.sleeve or K.top
    def outfit(s): return 'jacket' if s.jacket_on else s.look.outfit
    def packback(s):
        B=s.B; I=s.I; c=s.c; col='4f7fe0'; p0=np.array(s.pr(B['chest']-B['cf']*15-B['ax']*2)); p1=np.array(s.pr(B['chest']-B['cf']*17-B['ax']*40)); cs_,sn=abs(math.cos(B['cy'])),abs(math.sin(B['cy'])); w=18.5*cs_+9.5*sn; d=p1-p0; L_=np.linalg.norm(d)+1e-6; d/=L_; n=np.array([-d[1],d[0]]); P_=lambda u,v:tuple(p0+n*u*w+d*v*L_)
        hd=spline([P_(-.3,.02),P_(-.25,-.14),P_(.25,-.14),P_(.3,.02)],False); c.drawPath(hd,stroke(INK,4.6)); c.drawPath(hd,stroke('2f4fa8',2.2))
        b=spline([P_(-.72,-.02),P_(0,-.07),P_(.72,-.02),P_(1.0,.25),P_(1.0,.85),P_(.8,1.0),P_(-.8,1.0),P_(-1.0,.85),P_(-1.0,.25)],True,.13); I.body(b,col,4.5)
        if math.cos(B['cy'])<.35:
            k=spline([P_(-.66,.50),P_(.66,.50),P_(.68,.90),P_(-.68,.90)],True,.08); c.drawPath(k,fill('6f9af0')); c.drawPath(k,stroke(INK,1.2)); c.drawPath(poly([P_(-.6,.60),P_(.6,.60)],False),stroke(INK,1.1)); c.drawPath(poly([P_(-.8,.36),P_(.8,.36)],False),stroke(INK,1.1)); q=P_(0,.74); c.drawCircle(q[0],q[1],2.6,fill('ffc23d')); c.drawCircle(q[0],q[1],2.6,stroke(INK,.9))
        if s.q.get('mud',0)>.01: s.mudon(b,s.q['mud'],P_)
    def mudon(s,path,k,P_):
        c=s.c; c.save(); c.clipPath(path,sk.ClipOp.kIntersect,True); r=random.Random(3)
        for i in range(9): x,y=P_(r.uniform(-1,1),r.uniform(.35,1.05)); c.drawCircle(x,y,r.uniform(2.5,6.5)*k,fill('6a4430'))
        c.restore()
    def overlay(s):
        """things worn over the clothes: straps, spilled smoothie"""
        q=s.q; c=s.c; K=s.look
        if q.get('smear',0)>.01 and math.cos(s.B['cy'])>-.25:
            k=q['smear']; g=lambda ph,t:np.array(s.tp(ph,t)[:2]); o=g(2,.52); ux=(g(14,.62)-o)/14*np.linalg.norm(g(0,.8)-g(0,.5))/14*1.0 if False else (g(24,.62)-g(-20,.62))/2; vy=(g(0,.3)-g(0,.9))/2
            c.save(); c.clipPath(s.bodypath,sk.ClipOp.kIntersect,True); r=random.Random(8); w=q.get('smw',1); P_=[]
            for i in range(26):
                a=i/26*2*math.pi; rr_=1.0+.13*math.sin(i*2.4+1)+.07*math.sin(i*5.1); dr=1.0
                if .15*math.pi<a<.85*math.pi: dr=1.0+.62*max(0,math.sin(i*2.1+.6))**2
                P_.append(o+(ux*math.cos(a)*1.42*w*rr_+vy*math.sin(a)*1.02*w**.5*rr_*dr)*min(1.15,k))
            pt=spline([tuple(p) for p in P_],True,.17); c.drawPath(pt,fill('d9386e')); q2=sk.Path(pt); q2.offset(-1.1,-1.3); c.drawPath(q2,fill('ff7fa6'))
            for i in range(8): p=o+(ux*r.uniform(-.8,.8)+vy*r.uniform(-.5,.6))*min(1,k)*w; c.drawCircle(float(p[0]),float(p[1]),.75,fill(['4a2030','7fb04a'][i%2])); 
            p=o+(-ux*.35-vy*.3)*k; c.drawCircle(float(p[0]),float(p[1]),2.4*k,fill('ffc2d4')); 
            for i in range(5): p=o+ux*r.uniform(-1.7,1.7)*w+vy*r.uniform(-1.2,1.5); c.drawCircle(float(p[0]),float(p[1]),r.uniform(.9,2.0)*k,fill('ff7fa6'))
            c.restore()
        if q.get('pack',0)>.01 and math.cos(s.B['cy'])>-.6:
            tg=q.get('tug',0); c.save(); c.clipPath(s.torso_path(-.05,1.06,1.5),sk.ClipOp.kIntersect,True)
            for sg in(-1,1):
                f=lambda ph,t:s.tp(sg*ph,t); o1=16*tg if sg==1 else 0
                A=[f(33-o1*math.sin(math.pi*clamp((t-.3)/.7)),t) for t in np.linspace(.26,1.05,9)]; Z=[f(52-o1*.8*math.sin(math.pi*clamp((t-.3)/.7)),t) for t in np.linspace(.26,1.05,9)]
                if sum(a[2] for a in A)<5: continue
                pp=poly([a[:2] for a in A]+[z[:2] for z in Z[::-1]]); c.drawPath(pp,stroke(INK,2.6)); c.drawPath(pp,fill('3f66c8')); m=[lerp(np.array(a[:2]),np.array(z[:2]),.5) for a,z in zip(A,Z)]; c.drawPath(spline([tuple(x) for x in m],False),stroke('8fb0ff',.9,.9))
                b0,b1=np.array(f(30,.42)[:2]),np.array(f(55,.42)[:2]); c.drawPath(poly([tuple(b0),tuple(b1)],False),stroke(INK,4.4)); c.drawPath(poly([tuple(b0),tuple(b1)],False),stroke('c9d2e4',2.2))
            c.restore()
    def leg(s,h):
        K=s.look; B=s.B; pr=s.pr; I=s.I; c=s.c
        hip,kn,an=pr(B['hip'+h]),pr(B['kn'+h]),pr(B['an'+h]); a3=B['an'+h]; toe=B['toe'+h]
        bare=K.skirt or K.outfit=='gown'
        # shoe: heel->toe bones
        heel=pr(a3-V(0,1.2,0)-toe*2.5); tip=pr(a3-V(0,1.8,0)+toe*8.5)
        sole=limb([(heel[0],heel[1]+1.6),(tip[0],tip[1]+1.6)],[4.4,4.0]); shoe=limb([heel,((heel[0]+tip[0])/2,(heel[1]+tip[1])/2-1.2),tip],[4.6,4.9,3.9])
        I.outline(sole); I.outline(shoe); c.drawPath(sole,fill('ffffff' if K.shoe not in('fdf6ea',) else K.skin)); I.shadow(sole,2)
        r=(5.4,4.6,3.7) if bare else (7.4,6.2,5.6)
        ro=s.q.get('roll',0) if h=='R' and not bare else 0; full=bendlimb(hip,kn,(an[0],an[1]-1),*r)
        if s.q.get('sock',0)>.5: # thick wool socks in place of the sneakers
            sk1=limb([heel,((heel[0]+tip[0])/2,(heel[1]+tip[1])/2-.6),tip],[5.0,5.0,4.5]); I.outline(sk1); shoe=sk1; sole=sk1
        p=full
        if ro>.01:
            kk=np.array(kn); aa=np.array(an); hem_=lerp(aa,kk,.62*ro); skn=limb([kk,lerp(kk,aa,.5),(aa[0],aa[1]-1)],[4.8,4.5,4.1]); I.outline(skn); I.body(skn,K.skin,2.6,outline=False); p=bendlimb(hip,kn,hem_,r[0],r[1],r[2]+.3)
        I.outline(p); I.body(shoe,'ff9a5c' if s.q.get('sock',0)>.5 else K.shoe,3,outline=False)
        if s.q.get('sock',0)>.5:
            c.save(); c.clipPath(shoe,sk.ClipOp.kIntersect,True); u_=np.array(tip)-np.array(heel); L_=np.linalg.norm(u_)+1e-6; u_/=L_; n_=np.array([-u_[1],u_[0]])
            for i_ in range(6): m_=np.array(heel)+u_*(L_*i_/5-1); c.drawPath(poly([m_-n_*6,m_+n_*6],False),stroke('fff0d8' if i_%2 else 'e2574c',1.5 if i_%2 else .9))
            c.restore()
        if ro>.01: # the rolled cuff
            dd=(np.array(an)-np.array(kn)); dd/=np.linalg.norm(dd)+1e-6; ee=np.array([-dd[1],dd[0]]); cf=limb([hem_-ee*3.6,hem_+ee*3.6],[3.1,3.1]); I.body(cf,mix(K.pants,'ffffff',.22),2)
        c.save(); c.drawPath(p,fill(K.skin if bare else K.pants)); I.volume(p); I.shadow(p,3.6); I.rimlight(p); c.restore()
        if K.boot: # tall boot over the shin
            kk=np.array(kn); aa=np.array(an); top=lerp(aa,kk,.62); bt=limb([top,lerp(top,aa,.55),(aa[0],aa[1]-1)],[7.0,6.1,5.5]); I.outline(bt); I.body(shoe,K.boot,3,outline=False); I.body(bt,K.boot,3.6,outline=False)
            dd=(aa-kk)/(np.linalg.norm(aa-kk)+1e-6); ee=np.array([-dd[1],dd[0]]); cf=limb([top-ee*4.6,top+ee*4.6],[3.0,3.0]); I.body(cf,mix(K.boot,'ffffff',.28),2)
            hl=np.array(heel)
            if abs(toe[0])>.45: c.drawPath(poly([hl+[-3.4,2.6],hl+[2.6,2.6],hl+[2.0,6.2],hl+[-2.6,6.2]]),stroke(INK,2.4)); c.drawPath(poly([hl+[-3.4,2.6],hl+[2.6,2.6],hl+[2.0,6.2],hl+[-2.6,6.2]]),fill(mix(K.boot,INK,.45)))
            bk=lerp(np.array(aa),top,.3); c.drawPath(poly([bk-ee*5.6,bk+ee*5.6],False),stroke(INK,3.4)); c.drawPath(poly([bk-ee*5.4,bk+ee*5.4],False),stroke('ffd166',1.7)); return
        if getattr(K,'wb',None) and h=='L':   # giant plastic walking boot
            kk=np.array(kn); aa=np.array(an); top=lerp(aa,kk,.64); u_=(aa-kk)/(np.linalg.norm(aa-kk)+1e-6); e_=np.array([-u_[1],u_[0]]); hl=np.array(heel); tp_=np.array(tip); g_=np.array([0,2.2]); w0=K.wb
            so=limb([hl+g_+[-1.0 if tp_[0]>=hl[0] else 1.0,0],(hl+tp_)/2+g_*1.7,tp_+g_+(tp_-hl)*.10],[6.0,6.6,5.4]); I.outline(so,1.6); c.drawPath(so,fill('3a3f5e')); I.shadow(so,2)
            sh_=limb([hl-[0,2.4],(hl+tp_)/2-[0,2.6],tp_-[0,1.0]],[8.8,9.4,7.8]); st_=limb([top,lerp(top,aa,.5),aa-[0,1]],[11.0,10.4,10.0]); I.outline(st_,1.5); I.outline(sh_,1.5); I.body(sh_,w0,3.4,outline=False); I.body(st_,w0,4,outline=False)
            lin=limb([top-u_*2.6,top+u_*1.2],[10.8,11.0]); I.body(lin,'4a5078',2)
            pn=limb([lerp(top,aa,.16),lerp(top,aa,.92)],[4.4,4.0]); c.drawPath(pn,stroke(INK,1.6)); c.drawPath(pn,fill(mix(w0,'ffffff',.35)))
            for t_ in(.24,.52,.80):
                m_=lerp(top,aa,t_); c.drawPath(poly([m_-e_*11,m_+e_*11],False),stroke(INK,5.6)); c.drawPath(poly([m_-e_*10.8,m_+e_*10.8],False),stroke('ff9a3c',3.4)); R_=sk.Rect.MakeXYWH(float(m_[0])-2.1,float(m_[1])-2.1,4.2,4.2); c.drawRect(R_,fill('ffffff')); c.drawRect(R_,stroke(INK,1.1))
            mm=(hl+tp_)/2-[0,4.2]; c.drawPath(poly([mm+[-1.5,-4.4],mm+[1.5,5.6]],False),stroke(INK,5.4)); c.drawPath(poly([mm+[-1.4,-4.2],mm+[1.4,5.4]],False),stroke('ff9a3c',3.3)); return
        if s.q.get('bnd',0)>.01 and h=='R': s.ankleband(kn,an,toe)
        if not bare and ro<.01: # cuff + knee fold
            d=np.array(an)-np.array(kn); n=np.linalg.norm(d)+1e-6; d/=n; e=np.array([-d[1],d[0]]); q=np.array(an)-d*1.5
            c.drawPath(poly([q-e*5.2,q+d*.8,q+e*5.2],False),stroke(INK,.8,.55))
            k=np.array(kn); c.drawPath(poly([k-e*4+d*1.,k+d*2.4,k+e*1.5+d*2],False),stroke(INK,.8,.4))
    def ankleband(s,kn,an,toe):
        """the silver band: steel ring, dark window with five lights, small lock. bndl 0..1 balance, bndf 0..1 flash"""
        q=s.q; c=s.c; I=s.I; d=np.array(an,float)-np.array(kn,float); d/=np.linalg.norm(d)+1e-6; e=np.array([-d[1],d[0]]); m=np.array(an,float)-d*(4.0+1.0*q.get('roll',0)); F_=q.get('bndf',0); lv=q.get('bndl',1); w=7.6; col='5dff9a' if lv>.45 else 'ffd23f' if lv>.21 else 'ff3b4e'
        if F_>.01: c.drawCircle(float(m[0]),float(m[1]),15+7*F_,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((float(m[0]),float(m[1])),15+7*F_,[fill(col,.75*F_).getColor(),fill(col,0).getColor()],[0,1])))
        P_=lambda u,v:tuple(m+e*u+d*v); b=spline([P_(-w,-3.6),P_(0,-3.0),P_(w,-3.6),P_(w+.5,0),P_(w,3.6),P_(0,4.4),P_(-w,3.6),P_(-w-.5,0)],True,.12)
        I.outline(b,min(1.35,I.ol*1.25)); g0,g1=P_(-w,0),P_(w,0); c.drawPath(b,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([g0,g1],[fill(x).getColor() for x in('8f9bc0','f8fbff','c3cde4','ffffff','7f8ab4')],[0,.22,.5,.72,1])))
        c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawPath(spline([P_(-w-1,2.1),P_(0,2.9),P_(w+1,2.1)],False),stroke('6a74a0',.8,.8)); c.drawPath(spline([P_(-w-1,-2.4),P_(0,-1.8),P_(w+1,-2.4)],False),stroke('ffffff',.7,.9)); c.restore()
        x0=float(np.clip(toe[0],-1,1))*1.2; wh=2.35 if q.get("bndn",-1)!=-1 else 1.9; win=poly([P_(x0-4.7,.2-wh),P_(x0+4.7,.2-wh),P_(x0+4.7,.2+wh),P_(x0-4.7,.2+wh)]); c.drawPath(win,stroke(INK,min(1.5,I.ol*1.4))); c.drawPath(win,fill('1c1440')); sg=1 if e[0]>0 else -1
        if q.get('bndn',-1)>=0: # the number of dollars left
            co=mix(col,'ffffff',.35+.5*F_); c.save(); m_=sk.Matrix(); e_=e*sg; z=np.array(P_(x0,.2)); m_.setAll(float(e_[0]),float(d[0]),float(z[0]),float(e_[1]),float(d[1]),float(z[1]),0,0,1); c.concat(m_); seg7(c,str(int(round(q['bndn']))),0,0,3.1,co); c.restore()
        elif q.get('bndn',-1)!=-2:
         for i in range(5): z=P_(x0+sg*(i-2)*1.75,.2); on=lv*5>i+.02; c.drawPath(poly([tuple(np.array(z)+e*x+d*y) for x,y in((-.6,-1.2),(.6,-1.2),(.6,1.2),(-.6,1.2))]),fill(mix(col,'ffffff',.55*F_) if on else mix('3a3470','ff3b4e',F_ if lv<.03 else 0)))
        z=P_(sg*(w-.9),.2); c.drawCircle(*map(float,z),1.05,fill(INK)); c.drawCircle(*map(float,z),.65,fill('ffc23d'))
    def tp(s,phi,t):
        """point on the torso surface: phi deg around body (0 = front, + = char's left), t 0 pelvis .. 1 shoulders → (x,y,visible)"""
        K=s.look; B=s.B; psi=B['cy'] if t>.5 else lerp(B['yaw'],B['cy'],t*2); f=math.radians(phi)
        w,d=s.halfw(t); a=w*math.sin(f); b=d*math.cos(f); x=a*math.cos(psi)+b*math.sin(psi); z=b*math.cos(psi)-a*math.sin(psi)
        cx,cyy,n=s.center(t); return (cx+n[0]*x, cyy+n[1]*x+z*.10, z>-.5)
    def halfw(s,t):
        K=s.look; o=s.outfit()
        w=np.interp(t,[0,.12,.45,.8,.95,1],[K.ww*1.0,K.ww*1.05+K.belly*.4,K.ww*.96+K.belly,K.sw*.97,K.sw*.8,K.sw*.45])
        d=np.interp(t,[0,.12,.45,.8,.95,1],[K.depth*.95,K.depth+K.belly*.5,K.depth+K.belly*1.3,K.depth*.95,K.depth*.75,K.depth*.45])
        if K.fem and o in('dress','blazer','tee') and not getattr(K,'musc',0): w*=np.interp(t,[0,.4,.8],[1.08,.86,1.0]); 
        if o in('jacket','varsity','hoodie','labcoat'): w+=1.3; d+=1.3
        if o=='cardi': w+=1.9+2.2*max(0,.5-t); d+=1.8
        return w,d
    def center(s,t):
        a,b,c=[np.array(s.pr(s.B[k])) for k in('pel','mid','chest')]; b2=2*b-(a+c)/2
        p=(1-t)**2*a+2*t*(1-t)*b2+t*t*c; tg=2*(1-t)*(b2-a)+2*t*(c-b2); L=np.linalg.norm(tg)+1e-6; tg/=L
        # normal pointing to screen right
        n=np.array([-tg[1],tg[0]]); 
        return p[0],p[1],n
    def ring(s,t,phis): return [s.tp(p,t) for p in phis]
    def torso_path(s,t0=-.06,t1=1.0,extra=0):
        L=[];R=[]
        for t in np.linspace(t0,t1,11):
            w,d=s.halfw(clamp(t)); psi=s.B['cy']; e=math.hypot(w*math.cos(psi),d*math.sin(psi))+extra*(1-clamp(t))
            x,y,n=s.center(t); L.append((x-n[0]*e,y-n[1]*e)); R.append((x+n[0]*e,y+n[1]*e))
        return spline(L+R[::-1])
    def torso(s):
        K=s.look; B=s.B; I=s.I; c=s.c; o=s.outfit(); front=lambda ph,t:s.tp(ph,t)
        col='d9822b' if s.jacket_on else K.top; body=s.torso_path(t0=-.30 if o=='cardi' else -.12 if o in('jacket','hoodie','sweater','varsity') else (-.75 if o in('labcoat','gown') else (-.02)))
        # neck
        nk=limb([s.pr(B['chest']),s.pr(B['neck']+B['ax']*4)],[5.4,5.0]); I.body(nk,K.skin,2)
        if K.skirt:
            ks=[]; sw=s.sw2[0]*.4
            p0=s.center(.22); w=K.ww*.95; yb=lerp(s.pr(B['hipR'])[1],max(s.pr(B['knR'])[1],s.pr(B['knL'])[1]),.92)
            kx=(s.pr(B['knR'])[0]+s.pr(B['knL'])[0])/2; sk_=spline([(p0[0]-w,p0[1]),(p0[0]+w,p0[1]),(kx+w*1.9+sw,yb-2),(kx+w*.9+sw,yb+2),(kx+sw,yb-.5),(kx-w*.9+sw,yb+2),(kx-w*1.9+sw,yb-2)])
            I.body(sk_,col,7)
        s.bodypath=body
        I.outline(body); c.drawPath(body,fill(col)); c.save(); c.clipPath(body,sk.ClipOp.kIntersect,True)
        vis=math.cos(B['cy'])
        def panel(phis0,phis1,t0,t1,colr,n=8):
            A=[s.tp(phis0,t) for t in np.linspace(t0,t1,n)]; Z=[s.tp(phis1,t) for t in np.linspace(t0,t1,n)]
            if any(a[2] for a in A+Z): 
                m=[a[:2] for a in A]+[z[:2] for z in Z[::-1]]; c.drawPath(poly(m),fill(colr)); return True
        def ln(pts,w=1.1,a=.8,colr=INK):
            v=[p for p in pts if p[2]]
            if len(v)>1: c.drawPath(spline([p[:2] for p in v],False),stroke(colr,w,a))
        T=lambda a,b,n=8:np.linspace(a,b,n)
        if o=='jacket':
            if vis>-.35: panel(-15,15,-.1,1.05,s.look.inner if not s.jacket_on else K.top)
            hi=mix(col,'ffffff',.12); lo=mix(col,INK,.16)
            for ph in range(-168,180,9): # corduroy wales
                if abs(ph)>16: ln([s.tp(ph,t) for t in T(-.12,.93,6)],.55,.55,lo)
            ln([s.tp(-15,t) for t in T(-.12,1)],1.3,1); ln([s.tp(15,t) for t in T(-.12,1)],1.3,1)
            for sg in(-1,1):
                for (a0,a1,t0,t1) in((26,60,.60,.76),(22,56,.06,.30)):
                    pk=[s.tp(sg*a0,t1),s.tp(sg*a1,t1),s.tp(sg*a1,t0),s.tp(sg*a0,t0)]
                    if sum(p[2] for p in pk)>=3:
                        bul=s.q['bulge'] if (t0<.1 and sg==-1) else 0
                        m=np.mean([p[:2] for p in pk],0); pts=[m+(np.array(p[:2])-m)*(1+.35*bul) for p in pk]
                        if bul: pts[2]=pts[2]+[0,4*bul]; pts[3]=pts[3]+[0,4*bul]
                        pp=spline(pts,True,.06) if not bul else spline(pts,True,.2); c.drawPath(pp,fill(hi)); c.drawPath(pp,stroke(INK,1.1)); 
                        fl=[pts[0],pts[1],pts[1]*.7+pts[2]*.3+[0,1],pts[0]*.7+pts[3]*.3+[0,1]]; c.drawPath(poly(fl),fill(lo)); c.drawPath(poly(fl),stroke(INK,1))
                        if sg==-1 and t0<.1: s.info['pocket']=tuple(np.mean(pts,0))
            for t in(.12,.34,.56,.78):
                p=s.tp(-12.5,t)
                if p[2]: c.drawCircle(p[0],p[1],1.15,fill('7a4320'))
            hem=[s.tp(ph,-.03) for ph in range(-100,101,20)]; ln(hem,1,.8)
        elif o in('varsity','hoodie','track'):
            if o!='hoodie':
                if o=='varsity' and vis>-.3: panel(-9,9,-.1,1.05,K.inner)
                ln([s.tp(0,t) for t in T(-.1,1)],1.3,1)
            if o=='track':
                for sg in(-1,1): panel(sg*48,sg*60,-.05,1,'ffffff')
            if o=='hoodie':
                pk=[s.tp(-34,.34),s.tp(34,.34),s.tp(44,.06),s.tp(-44,.06)]
                if all(p[2] for p in pk): c.drawPath(spline([p[:2] for p in pk],True,.08),stroke(INK,1.1))
                for sg in(-1,1): ln([s.tp(sg*9,t) for t in T(.68,.95,4)],1.2,1,'ffffff')
            panel_=[s.tp(ph,-.02) for ph in range(-100,101,20)]; ln(panel_,2.6,.9,K.inner if o=='varsity' else mix(col,INK,.25)); ln([s.tp(ph,.03) for ph in range(-100,101,20)],.9,.7)
            if o=='varsity':
                p=s.tp(38,.72)
                if p[2]: # abstract star badge
                    st=[(p[0]+math.cos(a*math.pi/5-math.pi/2)*(4.2 if a%2==0 else 1.8),p[1]+math.sin(a*math.pi/5-math.pi/2)*(4.2 if a%2==0 else 1.8)) for a in range(10)]; c.drawPath(poly(st),fill('ffd166')); c.drawPath(poly(st),stroke(INK,.9))
        elif o=='sweater':
            lo=mix(col,INK,.18); hi=mix(col,'ffffff',.3)
            for t in(.60,.66): ln([s.tp(ph,t) for ph in range(-100,101,14)],1.6,1,K.inner)
            z=[s.tp(ph,.63+(.02 if i%2 else -.02)) for i,ph in enumerate(range(-98,99,14))]; ln(z,1,1,hi)
            for ph in range(-168,180,12): ln([s.tp(ph,t) for t in T(-.12,.0,3)],.8,.7,lo)
            ln([s.tp(ph,.0) for ph in range(-100,101,20)],1,.6)
        elif o=='plaid':
            d=mix(col,INK,.32); hi='f0c987'
            for ph in range(-160,180,20): ln([s.tp(ph,t) for t in T(-.05,1)],2.0,.5,d); ln([s.tp(ph+8,t) for t in T(-.05,1)],.6,.6,hi)
            for t in T(0,.95,7): ln([s.tp(ph,t) for ph in range(-100,101,14)],2.0,.45,d); ln([s.tp(ph,t+.05) for ph in range(-100,101,14)],.6,.6,hi)
            ln([s.tp(0,t) for t in T(-.05,1)],1.2,1)
            for sg in(-1,1): ln([s.tp(sg*(30-6*t),t) for t in T(-.05,1)],3.6,1); ln([s.tp(sg*(30-6*t),t) for t in T(-.05,1)],2.2,1,'4a5d8f')
            if vis<0: ln([s.tp(180,t) for t in T(-.05,.6)],2.6,1,'4a5d8f')
        elif o=='apron':
            if vis>-.2: panel(-52,52,-.12,.72,K.inner); ln([s.tp(ph,.72) for ph in range(-52,53,13)],1.1,1); ln([s.tp(-52,t) for t in T(-.1,.72)],1.1,1); ln([s.tp(52,t) for t in T(-.1,.72)],1.1,1)
            for sg in(-1,1): ln([s.tp(sg*lerp(40,22,(t-.72)/.28),t) for t in T(.72,1,4)],2.4,1,K.inner)
            p=[s.tp(-30,.25),s.tp(0,.22)]
            if all(a[2] for a in p): 
                for a,r in zip(p,(3,2)): c.drawOval(sk.Rect.MakeXYWH(a[0]-r,a[1]-r*.7,r*2,r*1.4),fill('c98a4a',.6))
        elif o=='cardi':
            lo=mix(col,INK,.20); hi=mix(col,'ffffff',.28)
            if vis>-.3: panel(-13,13,-.3,1.06,K.inner)
            if vis>-.1: # open neckline: skin and collar bones
                nk_=[s.tp(-27,1.02),s.tp(-20,.84),s.tp(0,.76),s.tp(20,.84),s.tp(27,1.02)]; pn=spline([p_[:2] for p_ in nk_],True,.12); c.drawPath(pn,fill(K.skin)); c.drawPath(pn,stroke(INK,1.1))
                for sg in(-1,1): ln([s.tp(sg*22,.90),s.tp(sg*12,.875),s.tp(sg*5,.85)],1.0,.55)
            for ph in list(range(-168,-22,12))+list(range(24,180,12)): ln([s.tp(ph,t) for t in T(-.28,.9,6)],.7,.42,lo)
            for sg in(-1,1):
                ln([s.tp(sg*17,t) for t in T(-.3,1)],4.6,1,mix(col,'ffffff',.14)); ln([s.tp(sg*13,t) for t in T(-.3,1)],1.3,1); ln([s.tp(sg*21,t) for t in T(-.3,1)],.9,.6)
                pk=[s.tp(sg*30,.26),s.tp(sg*62,.26),s.tp(sg*62,-.04),s.tp(sg*30,-.04)]
                if sum(p_[2] for p_ in pk)>=3: pp=spline([p_[:2] for p_ in pk],True,.05); c.drawPath(pp,fill(hi)); c.drawPath(pp,stroke(INK,1.1)); ln([s.tp(sg*a_,.21) for a_ in(30,46,62)],.8,.6)
            for t in(-.12,.12,.36,.60):
                p_=s.tp(17,t)
                if p_[2]: c.drawCircle(p_[0],p_[1],1.5,fill('6b4a8c')); c.drawCircle(p_[0],p_[1],1.5,stroke(INK,.8))
            ln([s.tp(ph,-.2) for ph in range(-100,101,20)],1.0,.7)
            H_=s.q.get('hem',0)
            if H_>.02:
                tt=lerp(-.30,.50,H_); A=[s.tp(ph,tt+.10*math.sin((ph-10)/78*math.pi)) for ph in range(10,89,6)]; Z=[s.tp(ph,-.34) for ph in range(88,9,-6)]; rg=poly([a_[:2] for a_ in A+Z]); c.drawPath(rg,fill('ffffff')); c.drawPath(rg,stroke(INK,1.2))
                c.save(); c.clipPath(rg,sk.ClipOp.kIntersect,True); sh_='9a94c8'
                pb=[s.tp(ph,-.05) for ph in range(10,89,6)]; c.drawPath(poly([a_[:2] for a_ in pb+Z]),fill(K.pants)); ln(pb,2.6,1,mix(K.pants,'ffffff',.2)); ln(pb,.9,.9)
                for t_ in(.10,.24,.38): ln([s.tp(ph,t_+.03*math.sin((ph-14)/34*math.pi)) for ph in range(14,49,6)],1.5,.9,sh_)
                ln([s.tp(49+3*math.sin(t_*9),t_) for t_ in T(.0,.5,8)],1.5,.9,sh_)
                for t_ in(.14,.28): ln([s.tp(ph,t_+(ph-54)*.0032) for ph in range(54,84,6)],1.3,.8,sh_)
                c.restore(); fd=[s.tp(ph,tt+.03+.12*math.sin((ph-10)/78*math.pi)) for ph in range(8,91,6)]; ln(fd,8.6,1); ln(fd,6.0,1,mix(col,'ffffff',.16)); ln([(a_[0],a_[1]+1.6,a_[2]) for a_ in fd],1.0,.5)
        elif o in('blazer','labcoat','cardigan'):
            if vis>-.3: 
                A=[s.tp(-4,.30),s.tp(-24,.98),s.tp(24,.98),s.tp(4,.30)]; c.drawPath(poly([a[:2] for a in A]),fill(K.inner))
                if o!='cardigan':
                    for sg in(-1,1):
                        lp=[s.tp(sg*4,.30),s.tp(sg*26,1.0),s.tp(sg*40,.80),s.tp(sg*30,.66)]
                        if sum(p[2] for p in lp)>2: c.drawPath(poly([a[:2] for a in lp]),fill(mix(col,'ffffff',.15) if o=='blazer' else 'eef0fa')); c.drawPath(poly([a[:2] for a in lp]),stroke(INK,1.1))
                ln([s.tp(0,t) for t in T(-.7 if o=='labcoat' else -.1,.31)],1.2,1)
            for t in(.12,.24):
                p=s.tp(5,t)
                if p[2]: c.drawCircle(p[0],p[1],1.1,fill(INK))
            if o=='cardigan' and vis>0:
                p=s.tp(0,.92); bt=[(p[0]-5,p[1]-2.5),(p[0],p[1]),(p[0]-5,p[1]+2.5)]; bt2=[(2*p[0]-x,y) for x,y in bt]
                for b in(bt,bt2): c.drawPath(poly(b),fill('c0392b')); c.drawPath(poly(b),stroke(INK,1))
            if o=='labcoat' and vis>-.2: # stethoscope
                st=[s.tp(-26,.97),s.tp(-24,.62),s.tp(-8,.48),s.tp(10,.55)]; ln(st,2.4,1); ln(st,1.1,1,'7f8fb0'); p=s.tp(10,.55); c.drawCircle(p[0],p[1],2.4,fill(INK)); c.drawCircle(p[0],p[1],1.4,fill('dfe6f5'))
        elif o=='vest':
            if vis>-.3: panel(-14,14,-.05,1.05,K.inner)
            for sg in(-1,1):
                ln([s.tp(sg*14,t) for t in T(-.05,1)],1.2,1)
                for t0,t1 in((.1,.3),(.55,.72)):
                    pk=[s.tp(sg*24,t1),s.tp(sg*54,t1),s.tp(sg*54,t0),s.tp(sg*24,t0)]
                    if all(p[2] for p in pk): c.drawPath(poly([p[:2] for p in pk]),fill(mix(col,'ffffff',.15))); c.drawPath(poly([p[:2] for p in pk]),stroke(INK,1))
        elif o=='pj':
            for ph in range(-160,180,24): ln([s.tp(ph,t) for t in T(-.05,1)],1.6,.8,'ffffff')
            for t in(.2,.45,.7):
                p=s.tp(0,t)
                if p[2]: c.drawCircle(p[0],p[1],1.4,fill('ffffff')); c.drawCircle(p[0],p[1],1.4,stroke(INK,.7))
        elif o=='gown':
            for t in T(-.7,.9,9):
                for i,ph in enumerate(range(-150,170,30)):
                    p=s.tp(ph+(15 if int(t*10)%2 else 0),t)
                    if p[2]: c.drawCircle(p[0],p[1],.9,fill('7fa9c9'))
        elif o=='tee':
            ln([s.tp(ph,.0) for ph in range(-100,101,20)],1,.5)
            if K.sw>20 and not K.fem: ln([s.tp(-34,.68),s.tp(-16,.62),s.tp(-2,.68)],1,.35); ln([s.tp(34,.68),s.tp(16,.62),s.tp(2,.68)],1,.35)
        if getattr(K,'stripe',None):
            for t in np.arange(.12,1.05,.15): ln([s.tp(ph,t) for ph in range(-120,121,15)],3.0,1,K.stripe)
        if getattr(K,'over',None):   # dungarees with paint on them
            ov=K.over; dk_=mix(ov,INK,.22)
            for q0 in range(-180,180,20): panel(q0,q0+21,-.12,.36,ov)
            panel(-34,0,.34,.80,ov); panel(0,34,.34,.80,ov)
            ln([s.tp(ph,.36) for ph in list(range(-120,-33,14))],1.2,.9); ln([s.tp(ph,.36) for ph in list(range(34,121,14))],1.2,.9); ln([s.tp(-34,t) for t in T(.36,.80)],1.2,.95); ln([s.tp(34,t) for t in T(.36,.80)],1.2,.95); ln([s.tp(ph,.80) for ph in range(-34,35,8)],1.3,.95)
            for sg in(-1,1):
                a_=[s.tp(sg*28,.78),s.tp(sg*32,.92),s.tp(sg*36,1.06)]; ln(a_,6.2,1); ln(a_,3.9,1,ov); bt=s.tp(sg*28,.79)
                if bt[2]: c.drawCircle(bt[0],bt[1],2.2,fill(INK)); c.drawCircle(bt[0],bt[1],1.35,fill('ffd23f'))
            if panel(-17,17,.46,.68,mix(ov,'ffffff',.10)): ln([s.tp(ph,.68) for ph in range(-17,18,6)],1.,.8); ln([s.tp(-17,t) for t in T(.46,.68)],1.,.8); ln([s.tp(17,t) for t in T(.46,.68)],1.,.8); ln([s.tp(ph,.46) for ph in range(-17,18,6)],1.,.8)
            for ph,t_,r_,cc_ in((-26,.56,2.3,'ffd02e'),(-20,.40,1.6,'ff6f9a'),(26,.30,2.5,'ffd02e'),(8,.74,1.4,'5fd0a0'),(40,.16,1.9,'ff8a5a'),(-48,.22,1.8,'5fd0a0')):
                v_=s.tp(ph,t_)
                if v_[2]: c.drawCircle(v_[0],v_[1],r_,fill(cc_)); c.drawCircle(v_[0]+r_*1.3,v_[1]+r_*.9,r_*.45,fill(cc_))
        if getattr(K,'pin',None):   # training bib
            for q0 in list(range(-62,62,16))+list(range(118,242,16)): panel(q0,q0+17,.06,.98,K.pin)
            for q0 in(-62,66): ln([s.tp(q0,t) for t in T(.06,.98)],1.3,.9)
            ln([s.tp(ph,.06) for ph in range(-62,67,12)],1.3,.9); v_=s.tp(0,.55)
            if v_[2]: c.drawPath(poly([(v_[0]+math.cos(-1.5708+i*.6283)*(7.4 if i%2==0 else 3.3)*max(.3,vis),v_[1]+math.sin(-1.5708+i*.6283)*(7.4 if i%2==0 else 3.3)) for i in range(10)]),fill('ffffff'))
        c.restore(); I.volume(body,1.15)
        # two-tone body shadow, then the big head shadow on the chest
        I.shadow(body,6.5)
        hx,hy=s.pr(B['head']); hd=sk.Path(); hd.addCircle(hx,hy,K.head*.98); I.cast(body,hd,9,.9); I.rimlight(body)
        # collar
        if o in('jacket','varsity','hoodie','sweater','track','cardigan','cardi','tee','plaid','vest','pj','gown'):
            cc={'cardi':mix(K.top,'ffffff',.14),'jacket':'fbf1dc','varsity':K.inner,'hoodie':mix(K.top,INK,.12),'sweater':mix(K.top,INK,.14),'plaid':mix(K.top,INK,.12)}.get(o,mix(col,INK,.12))
            th={'cardi':3.4,'jacket':4.4,'hoodie':4.6,'sweater':3.0}.get(o,2.2)
            a=s.pr(B['chest']); wd=math.hypot(K.sw*.62*math.cos(B['cy']),K.depth*.7*math.sin(B['cy'])); 
            r=[(a[0]+math.cos(x)*wd,a[1]-1+math.sin(x)*3.6) for x in np.linspace(0.05,math.pi-.05,9)]
            pth=limb(r,[th*.8]+[th]*7+[th*.8]); I.outline(pth,1.3); c.drawPath(pth,fill(cc)); 
            if o=='jacket': # fleecy bumps
                for i,p in enumerate(r): c.drawCircle(p[0]+(i%2),p[1]+((i*7)%3-1),1.1,fill('e7d5b2',.9))
            I.shadow(pth,3); 
        s.info['chest']=s.pr(B['chest'])
    def arm(s,h,cast=False):
        K=s.look; B=s.B; I=s.I; c=s.c; pr=s.pr; q=s.q; o=s.outfit()
        sh,el,wr=pr(B['sh'+h]),pr(B['el'+h]),pr(B['wr'+h]); sg=-1 if h=='R' else 1
        bulk=1.18 if o in('jacket','varsity','hoodie','labcoat') else 1.24 if o=='cardi' else 1.0
        if K.sw>20: bulk*=1.15
        r0,r1,r2=6.2*bulk,5.4*bulk,4.7*bulk
        d=np.array(wr)-np.array(el); n=np.linalg.norm(d); 
        if n<2: # forearm pointing at camera
            d=np.array(wr)-np.array(sh); n=np.linalg.norm(d)+1e-6
        d=d/n
        short=o in('tee','apron','dress'); sleeveend=np.array(wr)-d*1.0+(d*2.2 if o=='cardi' else 0)+(d*q.get('slv',0) if h=='L' else 0)
        arm3=sk.Path()
        if short:
            p=bendlimb(sh,el,wr,4.6*(1.35 if K.sw>20 else 1),4.1*(1.2 if K.sw>20 else 1),3.4); 
            if cast: I.cast(s.bodypath,p,4,.8)
            if getattr(K,'musc',0):
                u_=np.array(el)-np.array(sh); n_=np.linalg.norm(u_)+1e-6; u_/=n_; v_=np.array([-u_[1],u_[0]]); f_=np.array(wr)-np.array(el); sd_=1 if f_@v_>0 else -1; mm=K.musc
                p=bendlimb(sh,el,wr,8.2,6.2,4.4); b_=sk.Path(); m_=lerp(np.array(sh),np.array(el),.60)+v_*sd_*2.6*mm; b_.addCircle(float(m_[0]),float(m_[1]),7.2*mm); m2=lerp(np.array(el),np.array(wr),.36); b_.addCircle(float(m2[0]),float(m2[1]),6.3*mm); p.addPath(b_); p=safe_union(p)
            I.body(p,K.skin,2.8)
            if getattr(K,'musc',0): c.drawPath(spline([m_-u_*5.2+v_*sd_*1.2,m_+v_*sd_*-3.4,m_+u_*5.6+v_*sd_*1.0],False),stroke(INK,1.1,.6))
            m=lerp(np.array(sh),np.array(el),.62 if not getattr(K,'musc',0) else .14); slv=limb([sh,m],[6.4*bulk,6.2*bulk]); I.body(slv,s.sleevecol(),3.4)
        else:
            p=bendlimb(sh,el,sleeveend,r0,r1,r2)
            if cast: I.cast(s.bodypath,p,4.5,.85)
            I.body(p,s.sleevecol(),3.6)
            if q.get('stain',0)>.01 and h=='L':   # tomato soup
                m_=lerp(np.array(el),np.array(sleeveend),.55); u_=d; v_=np.array([-d[1],d[0]]); g_=q['stain']; c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
                sp=spline([m_+u_*a_*g_+v_*b_*g_ for a_,b_ in((-7,-1.5),(-4.6,-5),(-1,-3.6),(2.6,-6),(6,-2.6),(7.4,1),(4,4.4),(.6,3),(-2.6,6),(-5.4,3))],True,.16); c.drawPath(sp,fill('c93a24')); q_=sk.Path(sp); q_.offset(-.7,-1.); c.drawPath(q_,fill('f0593a')); [c.drawCircle(float((m_+u_*a_+v_*b_)[0]),float((m_+u_*a_+v_*b_)[1]),r_*g_,fill('f0593a')) for a_,b_,r_ in((-9.6,2.4,1.3),(9.6,-3,1.1),(-8.4,-4.4,.9))]; c.restore()
            cu=limb([sleeveend-d*.6,sleeveend+d*1.0],[r2+.5,r2+.4]); cc=K.cuff or {'jacket':'fbf1dc','varsity':K.top,'sweater':mix(K.top,INK,.14),'plaid':mix(K.top,INK,.14)}.get(o,mix(hexc(s.sleevecol()) and s.sleevecol(),INK,.12)); I.body(cu,cc,2.4)
            # elbow fold lines
            e=np.array(el); nrm=np.array([-d[1],d[0]]); c.drawPath(poly([e-nrm*2.8+d*1.5,e+nrm*1.0+d*3],False),stroke(INK,.8,.45))
        # hand bones
        a=math.atan2(d[1],d[0]) if n>4 else math.pi/2
        a+=math.radians(q['wrist'+h])*sg
        s.hand(np.array(wr)+d*2.4,a,q['shape'+h],h,q.get('prop'+h))
        if q.get('pkt',0)>.5 and not short:   # hand tucked into the coat pocket
            m=np.array(wr)+d*1.5; w_,h_=7.2,11.5; col=s.sleevecol(); dx=d[0]*3
            pp=spline([m+[-w_+dx*0,0],m+[w_,0],m+[w_-.5+dx,h_*.8],m+[w_-2.6+dx,h_],m+[-w_+2.6+dx,h_],m+[-w_+.5+dx,h_*.8]],True,.12); c.drawPath(pp,fill(mix(col,'ffffff',.12))); c.drawPath(pp,stroke(INK,1.3)); c.drawPath(poly([m+[-w_+1,2.6],m+[w_-1,2.6]],False),stroke(INK,.7,.5))
    def hand(s,p,a,shape,h,prop=None):
        K=s.look; c=s.c; I=s.I; col=K.skin; sg=-1 if h=='R' else 1
        # thumb side: decide so thumb is on the inner/up side
        u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); 
        side=1 if (v@np.array([-sg*math.cos(s.B['cy']),-.9]))>0 else -1; v=v*side
        s.info['hand'+h]=tuple(p+u*4.5); s.info['handa'+h]=a; k=1.08*(1.15 if K.h<.8 else 1)
        cur=shape
        def finger(base,ang,ln_,curl,r):
            a1=ang; b=base; j=b+ln_*.5*np.array([math.cos(a1),math.sin(a1)])*(1-.35*curl); a2=a1+side*curl*1.9
            t=j+ln_*.5*np.array([math.cos(a2),math.sin(a2)])*(1-.1*curl); return limb([b,j,t],[r,r*.97,r*.88])
        palm=limb([p-u*.4,p+u*3.6*k],[3.5*k,3.9*k])
        fs=[]
        for i,(cv,off) in enumerate(zip(cur[:3],(2.6,0,-2.5))):
            ang=a+side*(off*.09)*(1+2.2*cur[4]); fs.append(finger(p+u*4.7*k+v*off*k,ang,(6.4,6.9,6.0)[i]*k,cv,1.72*k))
        tcurl=cur[3]; ta=a+side*(1.15-.75*tcurl); th=finger(p+u*1.6*k+v*3.0*k,ta,5.6*k,max(0,tcurl)*.45,1.8*k)
        if prop is not None and shape_is_front(cur):
            pass
        for f in fs: I.outline(f,1.35)
        I.outline(palm,1.5)
        for f in fs: c.drawPath(f,fill(col)); I.shadow(f,1.0)
        if prop is not None: # prop sits over the palm/fingers, under the thumb
            c.save(); c.translate(float((p+u*5)[0]),float((p+u*5)[1])); prop(c,s,h,a); c.restore()
            if cur[0]>.5:
                for f in fs: I.outline(f,1.2); 
                for f in fs: c.drawPath(f,fill(col)); I.shadow(f,1.0)
        c.drawPath(palm,fill(col)); I.shadow(palm,2.6)
        if getattr(K,'tape',None):
            c.save(); c.clipPath(palm,sk.ClipOp.kIntersect,True); c.drawPath(palm,fill(K.tape)); [c.drawPath(poly([tuple(p+u*x-v*6),tuple(p+u*(x+1.2)+v*6)],False),stroke(mix(K.tape,INK,.45),.6,.9)) for x in(-1.2,1.0,3.2,5.4)]; c.restore()
            kb=limb([p+u*5.0*k-v*3.6*k,p+u*5.0*k+v*3.6*k],[1.7*k,1.7*k]); I.outline(kb,1.0); c.drawPath(kb,fill(K.tape)); I.shadow(kb,.8)
        I.outline(th,1.3); c.drawPath(th,fill(col)); I.shadow(th,1.0)
        c.save(); c.clipPath(palm); c.drawPath(th,fill(col)); c.restore()
    # -------------------------------------------------- head
    def fpt(s,lon,lat,r=1.0,raw=False):
        """sphere point (deg) → screen (x,y,z) ; lon + = character's left (screen right when front)"""
        B=s.B; R=s.look.head*r; lo,la=math.radians(lon),math.radians(lat)
        x=math.cos(la)*math.sin(lo); y=math.sin(la); z=math.cos(la)*math.cos(lo)
        p=B['hp']; y,z=y*math.cos(p)-z*math.sin(p), y*math.sin(p)+z*math.cos(p)
        w=B['hr']; x,y=x*math.cos(w)+y*math.sin(w), -x*math.sin(w)+y*math.cos(w)
        a=B['hy']; x,z=x*math.cos(a)+z*math.sin(a), -x*math.sin(a)+z*math.cos(a)
        hx,hy=s.pr(B['head']); return hx+x*R, hy-y*R*1.0+z*R*.06, z
    def unproj(s,ux,uy):
        """rim direction (screen, y up) → lon,lat on the head"""
        B=s.B; x,y,z=ux,uy,0.0
        a=-B['hy']; x,z=x*math.cos(a)+z*math.sin(a), -x*math.sin(a)+z*math.cos(a)
        w=-B['hr']; x,y=x*math.cos(w)+y*math.sin(w), -x*math.sin(w)+y*math.cos(w)
        p=-B['hp']; y,z=y*math.cos(p)-z*math.sin(p), y*math.sin(p)+z*math.cos(p)
        return math.degrees(math.atan2(x,z)),math.degrees(math.asin(clamp(y,-1,1)))
    def patch(s,style):
        """skin region of the head = spherical area below the hairline, clipped to the visible hemisphere"""
        fr,nape=HAIRLINE.get(style,HAIRLINE['messy']); top=[tuple(p) for p in crom(fr,5,False)]; ring=list(top); nl=fr[-1]; m=26
        for i in range(1,m): ring.append((lerp(nl[0],360+fr[0][0],i/m),lerp(nl[1],nape,min(1,min(i,m-i)/4))))
        L=[p[0] for p in ring]; A=[p[1] for p in ring]
        def isskin(lo,la):
            lo=(lo-fr[0][0])%360+fr[0][0]; return la<np.interp(lo,L,A)
        hx,hy=s.pr(s.B['head']); R=s.look.head*1.05; pts=[s.fpt(lo,la) for lo,la in ring]; n=len(pts)
        rim=lambda t:(hx+math.cos(t)*R,hy-math.sin(t)*R)
        vis=[p[2]>=0 for p in pts]; out=sk.Path()
        if not any(vis):
            if isskin(*s.unproj(0,-1)): out.addCircle(hx,hy,R)
            return out
        if all(vis): return poly([p[:2] for p in pts])
        # start at an entry point
        st=[i for i in range(n) if vis[i] and not vis[i-1]]
        res=[]
        for q_,i in enumerate(st):
            k=i
            while vis[k%n]: res.append(pts[k%n][:2]); k+=1
            ex=pts[(k-1)%n]; en=pts[st[(q_+1)%len(st)]]
            a0=math.atan2(hy-ex[1],ex[0]-hx); a1=math.atan2(hy-en[1],en[0]-hx); d=(a1-a0)%(2*math.pi)
            mid=a0+d/2
            if not isskin(*s.unproj(math.cos(mid),math.sin(mid))): d-=2*math.pi
            for w in range(0,21): res.append(rim(a0+d*w/20))
        return poly(res)
    def lock(s,lon,lat,L_,wd,dlon,dlat,sp=1.0,col=None,shade=True):
        """a springy hair lock rooted on the scalp"""
        x,y,z=s.fpt(lon,lat,.97); x2,y2,_=s.fpt(lon+dlon,lat+dlat,1+L_/s.look.head)
        tip=np.array([x2,y2])+s.sw1*sp*.55; a=np.array([x,y]); d=tip-a; n=np.linalg.norm(d)+1e-6; e=np.array([-d[1],d[0]])/n
        m=a+d*.5+e*wd*.25; return spline([a-e*wd-d*.15,m-e*wd*.62,tip,m+e*wd*.72,a+e*wd-d*.15],True,.15),z
    def backhair(s,front):
        K=s.look; I=s.I; c=s.c; hx,hy=s.pr(s.B['head']); R=K.head; w1,w2=s.sw1,s.sw2; chx,chy=s.pr(s.B['chest'])
        a=math.sin(s.B['hy']); off=-a*R*.26
        if K.style=='long':
            L=[(hx-R*1.02+off*.5,hy-R*.1),(hx-R*1.12+off+w1[0]*.4,hy+R*.75),(hx-R*1.0+off+w2[0]*.8,hy+R*1.5),(hx-R*.62+off+w2[0],hy+R*1.92+w2[1]*.3),
               (hx-R*.1+off+w2[0],hy+R*1.78+w2[1]*.3),(hx+R*.45+off+w2[0],hy+R*1.98+w2[1]*.3),(hx+R*.95+off+w2[0]*.8,hy+R*1.55),(hx+R*1.12+off+w1[0]*.4,hy+R*.75),(hx+R*1.02+off*.5,hy-R*.1),(hx,hy-R*.8)]
        elif K.style=='bob':
            L=[(hx-R*1.0+off*.4,hy-R*.1),(hx-R*1.13+off+w1[0]*.4,hy+R*.55),(hx-R*1.02+off+w1[0]*.7,hy+R*1.08),(hx-R*.4+off+w1[0]*.6,hy+R*1.14),(hx+R*.4+off+w1[0]*.6,hy+R*1.14),(hx+R*1.02+off+w1[0]*.7,hy+R*1.08),(hx+R*1.13+off+w1[0]*.4,hy+R*.55),(hx+R*1.0+off*.4,hy-R*.1),(hx,hy-R*.8)]
        else:
            L=[(hx-R*1.0+off*.4,hy-R*.1),(hx-R*1.12+off+w1[0]*.5,hy+R*.7),(hx-R*1.42+off+w2[0],hy+R*1.05),(hx-R*.7+off+w2[0]*.7,hy+R*1.2),(hx+off,hy+R*1.05),(hx+R*.7+off+w2[0]*.7,hy+R*1.2),(hx+R*1.42+off+w2[0],hy+R*1.05),(hx+R*1.12+off+w1[0]*.5,hy+R*.7),(hx+R*1.0+off*.4,hy-R*.1),(hx,hy-R*.8)]
        p=spline(L); I.body(p,mix(K.hair,INK,.12) if not front else K.hair,9)
        c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
        for k in(-.6,-.2,.25,.65): c.drawPath(spline([(hx+k*R+off*.5,hy),(hx+k*R*1.1+off+w1[0]*.4,hy+R),(hx+k*R*.95+off+w2[0],hy+R*1.8)],False),stroke(INK,1.0,.4))
        c.restore()
    def headdraw(s):
        K=s.look; B=s.B; I=s.I; c=s.c; q=s.q; L=s.L; R=K.head; hx,hy=s.pr(B['head']); st=K.style; hairc=K.hair
        head=sk.Path(); head.addCircle(hx,hy,R); s.info['head']=(hx,hy,R)
        capR=sk.Path(); capR.addCircle(hx,hy-.4,R*1.035)
        behind=[];over=[]
        def add(*a,**k):
            p,z=s.lock(*a,**k); (over if z>.12 else behind).append(p)
        if st=='messy':
            for a in((0,78,9,7,25,-12),(-55,62,8,7,-14,-16),(60,60,9,7,18,-14),(140,64,8,8,30,-10),(-130,60,8,8,-30,-10),(20,64,12,6,30,-4),(-15,70,11,6,-26,-6)): add(*a)
        elif st=='swoop':
            for a in((-40,55,9,10,50,6),(10,62,12,10,45,-8),(50,50,8,8,24,-14),(170,40,5,9,8,-20)): add(*a)
        elif st=='pop':
            for sg in(-1,1):
                for a in((sg*88,14,8,8,sg*10,10),(sg*96,-4,8,8,sg*12,-6),(sg*112,8,8,8,sg*10,4),(sg*140,0,6,8,sg*4,-8),(sg*165,-6,5,8,0,-8)): add(*a)
            for a in((8,82,8,2.2,60,-10),(-20,80,7,2.0,-70,-14)): add(*a,sp=1.6)
        elif st=='bald':
            for sg in(-1,1):
                for a in((sg*92,8,5,8,sg*8,4),(sg*110,-2,5,8,sg*8,-6),(sg*140,0,4,8,0,-8),(sg*168,-4,3,9,0,-8)): add(*a)
        elif st in('bob','flip','long'):
            for a in((0,84,3,9,40,-10),): add(*a)
        elif st=='flat':
            for lo in range(-60,75,24): add(lo*1.0,66,6,6,lo*.1,4)
            for lo in(120,165,-150,-110): add(lo,50,3,8,4,-10)
        for p in behind: I.outline(p)
        for p in behind: c.drawPath(p,fill(hairc)); I.shadow(p,2)
        if st in('pony','braid'):
            lat=52 if st=='pony' else -16; x,y,z=s.fpt(180,lat,.98); a=math.sin(B['hy']); w1,w2=s.sw1,s.sw2; ln=(46 if st=='pony' else 62)
            dx=-a*(17 if st=='pony' else 3); front=math.cos(B['hy'])<-.1
            if st=='pony':
                y-=2; p=spline([(x-4+dx*.2,y-5),(x+dx*.9+w1[0]*.4-9,y-7+w1[1]*.2),(x+dx*1.5-10+w2[0]*.6,y+ln*.42),(x+dx*1.35-3+w2[0],y+ln+w2[1]*.3),(x+dx*1.45+7+w2[0]*.7,y+ln*.5),(x+dx*.8+9+w1[0]*.4,y-3),(x+4,y-6)])
                def tail():
                    I.body(p,hairc,4); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
                    for k in(-3,2): c.drawPath(spline([(x+dx*.6+k,y-6),(x+dx*1.45+k+w2[0]*.5,y+ln*.45),(x+dx*1.35+k*.6+w2[0],y+ln*.95)],False),stroke(INK,.9,.45))
                    c.restore(); c.drawCircle(x+dx*.35,y-3,5.6,stroke(INK,2.4)); c.drawCircle(x+dx*.35,y-3,5.6,fill(K.band)); c.drawCircle(x+dx*.35-1,y-4,2.4,stroke(INK,.8,.6))
            else:
                n=6; bpts=[(x+dx+w1[0]*.2*i/n*2+w2[0]*.5*(i/n)**2,y+4+i*ln/n) for i in range(n+1)]
                def tail():
                    for i,(px,py) in enumerate(bpts[:-1]): r=8.2-i*.75; c.drawOval(sk.Rect.MakeLTRB(px-r,py-r*.85,px+r,py+r*.95),stroke(INK,3.0))
                    for i,(px,py) in enumerate(bpts[:-1]): r=8.2-i*.75; q_=sk.Path(); q_.addOval(sk.Rect.MakeLTRB(px-r,py-r*.85,px+r,py+r*.95)); c.drawPath(q_,fill(hairc)); c.drawPath(q_,stroke(INK,.9,.6)); c.drawPath(spline([(px-r*.7,py-r*.3),(px,py+r*.3),(px+r*.7,py-r*.3)],False),stroke(INK,.8,.5))
                    ex,ey=bpts[-1]; c.drawCircle(ex,ey-2,3.4,stroke(INK,2.2)); c.drawCircle(ex,ey-2,3.4,fill(K.band)); 
            s._tail=tail if front or (st=='braid' and front) else None
            if not front: tail()
        if st=='bun': 
            x,y,z=s.fpt(180,58,1.28); bn=sk.Path(); bn.addCircle(x+s.sw1[0]*.3,y,9)
            if z<.3: I.body(bn,hairc,4)
        if st=='afro':
            af=sk.Path()
            for i in range(14): t=i/14*2*math.pi; af.addCircle(hx+math.cos(t)*R*.98+s.sw1[0]*.1,hy-R*.22+math.sin(t)*R*.86,R*.36)
            af.setFillType(sk.PathFillType.kWinding); I.body(af,hairc,8)
        bald=st in('pop','bald')
        sil=head if bald else capR
        I.outline(sil,I.ol*1.12)
        if bald: c.drawPath(head,fill(s.skh))
        else:
            c.drawPath(capR,fill(hairc)); c.save(); c.clipPath(capR,sk.ClipOp.kIntersect,True)
            # hair strands + sheen
            for lo in range(-150,190,30):
                pts=[s.fpt(lo,la) for la in(80,60,40,20,0)]; v=[p[:2] for p in pts if p[2]>-.05]
                if len(v)>2: c.drawPath(spline(v,False),stroke(mix(hairc,INK,.45),.8,.45))
            sh=[s.fpt(lo+math.degrees(-B['hy'])-18,54) for lo in range(-34,36,8)]; c.drawPath(spline([p[:2] for p in sh],False),stroke(K.hairhi,3.4,.75))
            c.drawPath(capR,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(hx+L.dx*R,hy+L.dy*R),(hx-L.dx*R,hy-L.dy*R)],[sk.Color(255,240,255,40),sk.Color(255,240,255,0),sk.Color(60,20,140,0),sk.Color(60,20,140,30)],[0,.4,.55,1.])))
            pt=s.patch(st); s.facepath=pt
            c.drawPath(pt,fill(s.skh)); (c.drawPath(pt,fill('f03a48',.74*q['flush'])) if q.get('flush',0)>.01 else 0); c.drawPath(pt,stroke(INK,1.5)); c.restore()
        # face, clipped to the head
        c.save(); c.clipPath(head if not bald else head,sk.ClipOp.kIntersect,True)
        if not bald: # hair casts a hard shadow on the forehead
            c.save(); c.clipPath(s.facepath,sk.ClipOp.kIntersect,True); qf=sk.Path(s.facepath); qf.offset(-L.dx*2.2,2.6+abs(L.dy)*1.6); c.clipPath(qf,sk.ClipOp.kDifference,True)
            c.drawPath(head,fill((*[lerp(1,v,.85*L.amount) for v in L.shade],1),blend=sk.BlendMode.kMultiply)); c.restore()
        s.face(); c.restore()
        for p in over: I.outline(p,1.4)
        for p in over: c.drawPath(p,fill(hairc)); I.shadow(p,2)
        if over and not bald: # melt the locks into the scalp so only their silhouette and the fringe keep an outline
            c.save(); c.clipPath(capR,sk.ClipOp.kIntersect,True); c.clipPath(s.facepath,sk.ClipOp.kDifference,True); c.drawPath(capR,fill(hairc))
            for lo in range(-160,190,22):
                pts=[s.fpt(lo+9*math.sin(la*.09+lo),la) for la in(84,66,48,30,12,-6)]; v=[p[:2] for p in pts if p[2]>-.05]
                if len(v)>2: c.drawPath(spline(v,False),stroke(mix(hairc,INK,.5),.9,.45))
            sh=[s.fpt(lo+math.degrees(-B['hy'])-18,56+(4 if (lo//8)%2 else -3)) for lo in range(-34,36,8)]; c.drawPath(spline([p[:2] for p in sh],False),stroke(K.hairhi,3.0,.7))
            c.restore()
        # two-tone sphere terminator (moves with the light and with the head)
        t=sk.Path(); k=q['shsize']; t.addCircle(hx+L.dx*R*(.62*k),hy+L.dy*R*(.62*k),R*1.13); 
        c.save(); c.clipPath(sil,sk.ClipOp.kIntersect,True); ring=sk.Path(); ring.addCircle(hx,hy,R*2.6); ring.addPath(t); ring.setFillType(sk.PathFillType.kEvenOdd); c.drawPath(ring,fill((*[lerp(1,v,L.amount) for v in L.shade],1),blend=sk.BlendMode.kMultiply,blur=1.3)); c.restore()
        I.rimlight(sil,2.0)
        if st=='long':
            for sg in(-1,1):
                x,y,z=s.fpt(sg*74,-8,1.02)
                if z>-.05:
                    w=s.sw1; p=spline([(x-3.2,y-7),(x+3.4,y-7),(x+sg*2.2+4+w[0]*.35,y+12),(x+sg*2.5+2+w[0]*.8,y+27+w[1]*.2),(x+sg*1.5-1+w[0]*.9,y+31+w[1]*.2),(x+sg*.8-3.6+w[0]*.4,y+13)]); I.body(p,hairc,2.6); c.save(); c.clipPath(capR); q3=sk.Path(p); c.drawPath(p,fill(hairc)); c.drawCircle(x,y-6,4.6,fill(hairc)); c.restore(); c.drawPath(spline([(x,y-3),(x+sg*2+w[0]*.4,y+12),(x+sg*2+w[0]*.8,y+25)],False),stroke(INK,.8,.4))
        if K.hband and math.cos(math.radians(s.q.get("yaw",0)+s.q.get("hyaw",0)))>-.55:
            hb=[s.fpt(lo,48-14*(lo/100)**2,1.045) for lo in range(-100,101,10)]; v=[p_[:2] for p_ in hb if p_[2]>-.05]
            if len(v)>2: c.drawPath(spline(v,False),stroke(INK,6.6)); c.drawPath(spline(v,False),stroke(K.hband,3.8))
        if K.crown and s.q.get('crown',1):
            cr=[s.fpt(lo,58+(16 if i%2 else 0),1.06+(.12 if i%2 else 0)) for i,lo in enumerate(range(-90,91,18))]; bs=[s.fpt(lo,50,1.05) for lo in range(90,-91,-18)]; pc=poly([p_[:2] for p_ in cr+bs]); I.body(pc,'ffd23f',3)
        if st in('pony','braid') and s._tail: s._tail()
        if K.hat: s.hatdraw()
        if q.get('wet',0)>.25: s.wetlocks()
        if K.glasses or q.get('gl',0)>.01: s.glass()
        s.tears()
        if st=='net': 
            c.save(); c.clipPath(capR); c.clipPath(s.facepath,sk.ClipOp.kDifference,True)
            for i in range(-6,7): c.drawPath(poly([(hx+i*7-20,hy-R*1.1),(hx+i*7+20,hy+R)],False),stroke('ffffff',.6,.5)); c.drawPath(poly([(hx+i*7+20,hy-R*1.1),(hx+i*7-20,hy+R)],False),stroke('ffffff',.6,.5))
            c.restore()
    def hatdraw(s):
        K=s.look; I=s.I; c=s.c; R=K.head
        ringp=lambda la,r,rng: [s.fpt(lo,la,r) for lo in rng]
        hx,hy=s.pr(B['head']) if False else s.pr(s.B['head'])
        lat0=24
        pts=[]
        for lo in range(0,360,12):
            x,y,z=s.fpt(lo,lat0,1.06); pts.append((x,y,z))
        fr=[p for p in pts if p[2]>=0]; fr.sort(key=lambda p:p[0]); crown=sk.Path()
        left,right=fr[0],fr[-1]; a0=math.atan2(left[1]-hy,left[0]-hx); a1=math.atan2(right[1]-hy,right[0]-hx)
        if a1<a0: a1+=2*math.pi
        top=[(hx+math.cos(t)*R*1.1,hy+math.sin(t)*R*1.1) for t in np.linspace(a0,a1,16)]
        crown=poly(top+[p[:2] for p in fr[::-1]]); I.body(crown,K.hat,7)
        if K.style=='cap':
            br=[s.fpt(lo,lat0+2,1.06) for lo in range(-62,63,8)]; out=[s.fpt(lo*.8,lat0-8+abs(lo)*.06,1.62-abs(lo)*.003) for lo in range(-62,63,8)]
            if s.fpt(0,lat0)[2]>-.2: b=poly([p[:2] for p in br]+[p[:2] for p in out[::-1]]); I.body(b,mix(K.hat,INK,.14),3)
        else:
            out=[s.fpt(lo,lat0-20,1.42) for lo in range(0,360,12)]; b=spline([p[:2] for p in out]); inn=spline([p[:2] for p in pts])
            b2=sk.Path(b); 
            fr2=sorted([p for p in out if p[2]>=-.05],key=lambda p:p[0]); band=poly([p[:2] for p in fr2]+[p[:2] for p in fr[::-1]]); I.body(band,mix(K.hat,INK,.1),3)
    def wetlocks(s):
        """soaked strands stuck to the forehead"""
        c=s.c; w=s.q['wet']; col=s.look.hair
        for lo,la,l,b in((-54,34,40,3.0),(-26,41,27,2.4),(-2,44,22,2.0),(30,42,32,2.7),(56,28,36,2.8)):
            P_=[s.fpt(lo+4*math.sin(k*5+lo),la-l*w*k,1.012) for k in np.linspace(0,1,7)]
            if min(q_[2] for q_ in P_)<.08: continue
            pts=[np.array(q_[:2]) for q_ in P_]; p=limb(pts,[b*(1-.8*k) for k in np.linspace(0,1,7)]); c.drawPath(p,stroke(INK,2.0)); c.drawPath(p,fill(col)); c.drawPath(poly([pts[1]+[-.5,0],pts[3]+[-.4,0]],False),stroke(s.look.hairhi,.8,.8))
    def glass(s):
        c=s.c; q=s.q; gy=q.get('gly',0); gr=q.get('glr',0); F0_=s.fpt; al=1.
        def fpt(lo,la,r=1.): return F0_(lo,la+gy+gr*lo/21,r)
        for sg in(-1,1):
            r=[fpt(sg*21+13.5*math.cos(a),1+14.5*math.sin(a),1.05) for a in np.linspace(0,2*math.pi,22,endpoint=False)]
            if fpt(sg*21,1)[2]>.05:
                p=spline([x[:2] for x in r]); SH=getattr(s.look,'shades',0); c.drawPath(p,fill('2a2450',.90) if SH else fill('d9f1ff',.24+.25*q.get('wet',0))); c.drawPath(p,stroke(INK,4.2)); c.drawPath(p,stroke('f2b632' if SH else 'e8a13a',1.9))
                a=fpt(sg*21-6,8,1.06); b=fpt(sg*21-1,-5,1.06); c.drawPath(poly([a[:2],b[:2]],False),stroke('ffffff',1.6,.7*(1-s.q['dark']*.5)))
            if q.get('wet',0)>.2 and fpt(sg*21,1)[2]>.1:
                for k,(u,v,r_) in enumerate(((-6,5,1.5),(4,-4,1.9),(7,6,1.1),(-3,-8,1.2))): v2=v-((q['t']*(5+k)+k*7)%9 if k%2 else 0); x_=fpt(sg*21+u,v2,1.06); c.drawCircle(x_[0],x_[1],r_,fill('bfe9ff',.95)); c.drawCircle(x_[0]-.4*r_,x_[1]-.4*r_,r_*.35,fill('ffffff'))
            t=[fpt(sg*lo,2,1.05) for lo in(34,55,75,90)]; v=[p[:2] for p in t if p[2]>0]
            if len(v)>1: c.drawPath(poly(v,False),stroke(INK,1.7))
        a=[fpt(lo,4,1.05) for lo in(-8,0,8)]
        if a[1][2]>0: c.drawPath(spline([p[:2] for p in a],False),stroke(INK,2.0))
    def face(s):
        K=s.look; c=s.c; q=s.q; F=s.fpt; t=q['t']
        gx,gy=q['gx'],q['gy'] # gaze deg offsets
        bl=q['blink']; ex0=21; ey0=-1
        if K.old or q['dark']>.1:
            for sg in(-1,1):
                b=[F(sg*ex0+d+gx*.2,ey0-15-2*(1-abs(d)/9),1) for d in(-9,-4,0,4,9)]
                if b[2][2]>.1: c.drawPath(spline([p[:2] for p in b],False),stroke(mix(K.skin,INK,.55),1.0,.35+.4*q['dark']))
        if q.get('mark',0)>.02:
            m_=q['mark']; x,y,z=F(37,-13)
            if z>.05:
                c.drawOval(sk.Rect.MakeLTRB(x-7*z,y-4.4,x+7*z,y+4.4),fill('ff5a78',.75*m_,blur=1.4))
                for k in(-1,0,1): c.drawPath(poly([(x+k*3.4*z-1.2,y+2.2),(x+k*3.4*z+1.2,y-2.2)],False),stroke('c22a55',1.1,m_))
        if getattr(K,'paint',None):   # smudge of paint across the cheek
            for lo_,la_,w_,h_,r_ in((40,-11,10.5,3.9,-14),(47,-17,7.4,2.9,-20),(29,-19,3.0,2.2,0)):
                x,y,z=F(lo_,la_)
                if z>.05: c.save(); c.translate(x,y); c.rotate(r_); e=sk.Rect.MakeLTRB(-w_*z,-h_,w_*z,h_); c.drawOval(e,fill(mix(K.paint,'c98a1a',.35))); c.drawOval(sk.Rect.MakeLTRB(-w_*z+.5,-h_-.3,w_*z-.5,h_-1.1),fill(K.paint)); c.drawOval(sk.Rect.MakeLTRB(-w_*z*.6,-h_*.62,w_*z*.2,-h_*.15),fill('fff2a8',.85)); c.restore()
        if q['blush']<.24 and K.fem: q['blush']=.24
        if q['blush']>.02:
            for sg in(-1,1):
                x,y,z=F(sg*38,-15)
                if z>.05: c.drawOval(sk.Rect.MakeLTRB(x-6.5*z,y-3.6,x+6.5*z,y+3.6),fill('ff6f7d',.42*q['blush'],blur=1.6))
        for sg in(-1,1):
            lo=sg*ex0+gx; la=ey0+gy; x,y,z=F(lo,la)
            if z<.02: continue
            e=q['eye']; rw=5.0*e*(.92 if K.old else 1); rh=7.9*e*(.9 if K.old else 1); 
            lx=q.get('lidL' if sg>0 else 'lidR',0.); wk_=max(0,lx-q.get('lidR' if sg>0 else 'lidL',0.)); lid=clamp(max(q['lid'],bl,lx)); low=clamp(max(q['low'],.62*lx if lx<.9 else .3*lx,.45*wk_)) if lx>.01 else clamp(q['low'])
            if q.get('red',0)>.01:      # tired, stinging eye: pink rim and small veins
                rd=q['red']*(1-.8*clamp(lid*1.25-.25)); fv=lambda u,v:F(lo+math.degrees(math.asin(clamp(u*rw/K.head,-1,1))),la+math.degrees(math.asin(clamp(v*rh/K.head,-1,1))))[:2]
                rim=[fv(1.16*math.cos(a),1.10*math.sin(a)) for a in np.linspace(math.pi*1.02,math.pi*1.98,13)]; c.drawPath(spline(rim,False),stroke('ff5a6e',2.3,.72*rd))
                for (u0,v0,du,dv) in((1.25,-.25,.75,-.10),(1.22,.15,.62,.22),(.55,-1.22,.24,-.28)):
                    a_=fv(u0*sg,v0); b_=fv((u0+du*.55*rd)*sg,v0+dv*.3); d_=fv((u0+du*rd)*sg,v0+dv*1.2*rd); e_=fv((u0+du*.9*rd)*sg,v0-dv*.9*rd); c.drawPath(poly([a_,b_,d_],False),stroke('f0405a',.62,.85*rd)); c.drawPath(poly([b_,e_],False),stroke('f0405a',.5,.8*rd))
            # eye outline on the sphere
            tl=-math.radians(0)
            fp=lambda u,v:F(lo+math.degrees(math.asin(clamp(u*rw/K.head,-1,1))),la+math.degrees(math.asin(clamp(v*rh/K.head,-1,1))))[:2]
            if low>.7 and lid<.93: # laughing eyes: happy arcs
                pts=[fp(u,-.35+.95*(1-abs(u)**1.8)) for u in np.linspace(-1.2,1.2,11)]; c.drawPath(spline(pts,False),stroke(INK,2.5))
                if K.lash: c.drawPath(poly([pts[-1 if sg>0 else 0],fp(1.75*sg,-.15)],False),stroke(INK,1.6))
            elif lid>.93:
                pts=[fp(u,-.25-.3*(1-u*u)) for u in np.linspace(-1.15,1.15,9)]; c.drawPath(spline(pts,False),stroke(INK,2.3))
                if K.lash: c.drawPath(poly([pts[-1 if sg>0 else 0],fp(1.6*sg,-.35)],False),stroke(INK,1.6))
            else:
                topv=1-1.75*lid; botv=-1+1.25*low; ang=-q['browa']*.012*sg
                pts=[]; 
                for a in np.linspace(0,2*math.pi,30,endpoint=False):
                    u,v=math.cos(a),math.sin(a); tv=topv+ang*u*2.2*(1 if lid>.08 else 0); bv=botv+(1-u*u)*.55*low
                    v=min(v,max(tv,-.9)); v=max(v,min(bv,.9)); pts.append(fp(u,v))
                p=poly(pts); c.drawPath(p,fill('1e0f5e'))
                # lower iris glow
                c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); w=fp(0,-.62); c.drawOval(sk.Rect.MakeLTRB(w[0]-rw*.55,w[1]-rh*.34,w[0]+rw*.55,w[1]+rh*.34),fill('4a3aa0',.35))
                h=fp(-.28+gx*.01,.42); r=rw*(.33+.12*q['gloss']); c.drawCircle(h[0],h[1],r,fill('ffffff')); h=fp(.36,-.35); c.drawCircle(h[0],h[1],r*(.42+.35*q['gloss']),fill('ffffff',.9))
                if q['gloss']>.3: 
                    w=fp(0,-.86+.05*math.sin(t*5)); c.drawOval(sk.Rect.MakeLTRB(w[0]-rw*.8,w[1]-rh*.22,w[0]+rw*.8,w[1]+rh*.22),fill('cfeaff',.75*q['gloss']))
                c.restore()
                if lid>.03 or K.lash:
                    tp_=[fp(u,min(math.sqrt(max(0,1-u*u*.72)),topv+ang*u*2.2)+.06) for u in np.linspace(-1.12,1.12,9)]; c.drawPath(spline(tp_,False),stroke(INK,2.2 if lid>.1 or K.lash else 1.6))
                    if K.lash: 
                        e0=np.array(tp_[-1 if sg>0 else 0]); e1=np.array(fp(1.75*sg,topv*.8+.35 if lid<.5 else 0)); c.drawPath(poly([e0,e1],False),stroke(INK,1.9))
                if low>.25: 
                    bp=[fp(u,botv+(1-u*u)*.55*low-.1) for u in np.linspace(-1.05,1.05,7)]; c.drawPath(spline(bp,False),stroke(INK,1.3,.8))
            # brow
            bh=ey0+23+q['browh']*1.0+q['browd']*(1 if sg>0 else -.4)-lid*2-5.5*q.get('lidL' if sg>0 else 'lidR',0.)*(1 if q.get('lidsq',1) else 0); ba=q['browa']
            in_=sg*(ex0-10)+gx*.4; ot=sg*(ex0+11)+gx*.4
            pts=[F(lerp(in_,ot,k),bh+ba*(.5-k)*1.0+3.2*math.sin(k*math.pi)*(.5 if ba<0 else 1)) for k in(0,.33,.66,1)]
            if min(p[2] for p in pts)>-.05:
                w=(3.3 if not K.fem else 2.7); bc=K.brow or INK
                pp=limb([p[:2] for p in crom([p[:2] for p in pts],4,False)],[w*.62]+[w*.72]*6+[w*.62]*3+[w*.4]*3 if False else [lerp(w*.75,w*.42,i/12) for i in range(13)])
                if K.brow: c.drawPath(pp,stroke(INK,1.6))
                c.drawPath(pp,fill(bc))
        s.mouth()
        if q['sweat']>.05:
            u=(t*.6+s.seed*.37)%1; x,y,z=F(56 if math.sin(s.B['hy'])<.2 else -56,26-26*u)
            if z>.05: s.drop(x,y,2.6*q['sweat'],1-smooth((u-.7)/.3))
    def drop(s,x,y,r,a=1):
        c=s.c; p=sk.Path(); p.moveTo(x,y-r*1.9); p.cubicTo(x+r*.4,y-r*.8,x+r,y-r*.3,x+r,y+r*.2); p.arcTo(sk.Rect.MakeLTRB(x-r,y-r*.8,x+r,y+r*1.2),0,180,False); p.cubicTo(x-r,y-r*.3,x-r*.4,y-r*.8,x,y-r*1.9); p.close()
        c.drawPath(p,fill('9fdcff',.95*a)); c.drawPath(p,stroke('4a6fc0',.8,a)); c.drawCircle(x-r*.3,y,r*.28,fill('ffffff',a))
    def tears(s):
        q=s.q; c=s.c; T=q['tear']
        if T<.03: return
        for sg in(-1,1):
            z=s.fpt(sg*21,-5)[2]
            if z<.1: continue
            tr=[s.fpt(sg*(21+6*k),-12-52*k*min(1,T*1.2),1.01) for k in np.linspace(0,1,8)]; c.drawPath(spline([p[:2] for p in tr],False),stroke('bfe8ff',2.4,.55*T))
            for k in(0,.5):
                u=(q['t']*.55+k+sg*.13)%1
                if u<T*1.3: x,y,_=s.fpt(sg*(21+6*u),-12-62*u*u,1.02); s.drop(x,y,2.3*min(1,T*1.2),1-smooth((u-.8)/.2))
    def mouth(s):
        K=s.look; c=s.c; q=s.q; F=s.fpt; t=q['t']; gx=q['gx']*.35
        o=clamp(q['mopen']); w=8.2*q['mw']*(1-.32*q['round']); sm=q['smile']; la0=-27-(4.5 if K.stache else 0); la0-=o*1.5
        if F(gx,la0)[2]<.02 and abs(s.B['hy'])>1.4: return
        wob=lambda u: math.sin(u*9+t*16)*.55*q['wob']
        lon=lambda u:gx+u*w*2.35+q['skew']*3
        def lipline(u,v): return F(lon(u), la0+(u*u-.35)*sm*8.5+q['skew']*u*4+wob(u)+v)
        if o<.05:
            pts=[lipline(u,0) for u in np.linspace(-1,1,11)]; v=[p[:2] for p in pts if p[2]>0]
            if len(v)>2: c.drawPath(spline(v,False),stroke(INK,2.3))
        else:
            H=o*21*(1+.15*q['round']); up=np.linspace(-1,1,13); T=[lipline(u,H*.28*(1-u*u)*(1-max(0,sm)*.7)) for u in up]; Bm=[lipline(u,-H*(1-u*u)**.62) for u in up[::-1]]
            v=[p[:2] for p in T+Bm if p[2]>0]
            if len(v)>6:
                p=spline(v,True,.14); c.drawPath(p,fill('4a1238')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
                tg=lipline(0,-H*.98); c.drawOval(sk.Rect.MakeLTRB(tg[0]-w*.8,tg[1]-H*.17,tg[0]+w*.8,tg[1]+H*.32),fill('f0708a'))
                tt=max(q['teeth'],.6 if o>.35 else 0)
                if tt>.1 and (o>.12 or tt>.9):
                    te=[lipline(u,H*.28*(1-u*u)*(1-max(0,sm)*.7)+2) for u in up]+[lipline(u,-H*.10-3.5*tt*min(1,o*2.2)) for u in up[::-1]]; c.drawPath(poly([p_[:2] for p_ in te]),fill('ffffff'))
                c.restore(); c.drawPath(p,stroke(INK,2.0))
        if K.stache:
            U=np.linspace(-1,1,13); m=[F(gx+u*31,-15.5-9*abs(u)**1.7+2.2*math.sin(min(1,abs(u)*2.2)*math.pi)+sm*u*u*3+o*2) for u in U]; m2=[F(gx+u*31,-15.5-9*abs(u)**1.7-9*(1-abs(u)**1.8)+1.5*(1-min(1,abs(u)*5))+sm*u*u*3+o*1.5) for u in U[::-1]]
            v=[p[:2] for p in m+m2 if p[2]>-.02]
            if len(v)>6:
                p=spline(v,True,.15); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill(mix(K.hair,'ffffff',.1))); s.I.shadow(p,2.2)
                a,b=F(gx,-15),F(gx,-23)
                if a[2]>0: c.drawPath(poly([a[:2],b[:2]],False),stroke(INK,1.0,.6))
def shape_is_front(c): return True
def K_ARM(K): return 1.0
