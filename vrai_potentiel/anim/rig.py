"""3D-boned, 2D-inked cartoon rig. Units: cm in body space, x = screen right, y = up, z = toward camera."""
import math, random, functools
import numpy as np, skia as sk
INK='2a1458'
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
        c.drawPath(path,fill(col))
        if shade: s.shadow(path,sh)
        if rim: s.rimlight(path)
    def shadow(s,path,off,a=1.0,offpath=None):
        L=s.L; c=s.c; k=a*L.amount
        if k<=0: return
        c.save(); c.clipPath(path,sk.ClipOp.kIntersect,True)
        q=sk.Path(offpath or path); q.offset(L.dx*off,L.dy*off); c.clipPath(q,sk.ClipOp.kDifference,True)
        r,g,b=[lerp(1,v,k) for v in L.shade]
        c.drawPath(path,fill((r,g,b,1),blend=sk.BlendMode.kMultiply)); c.restore()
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

# ------------------------------------------------------------------ hands: shape -> (curl index,mid,ring, thumb, spread)
HAND=dict(relax=(.35,.45,.55,.3,.35),open=(0,0,0,0,1),flat=(0,.02,.05,.1,.12),fist=(1,1,1,1,0),point=(0,1,1,.8,0),grip=(.72,.75,.78,.5,.1),pinch=(.5,.55,.35,.55,.2),peace=(0,0,1,1,.7),claw=(.45,.45,.45,.3,.8),thumb=(1,1,1,-.5,0))
# ------------------------------------------------------------------ poses: per hand (out, up from shoulder, forward, shape, wrist deg), elbow pole (out,up,fwd)
_r=(5,-43,5,'relax',0)
def P(R,L=None,**k): return dict(R=R,L=L or R,**k)
POSE=dict(
 rest=P(_r), hips=P((3,-33,3,'fist',0),pole=(1,0,-.6)), pockets=P((1,-37,9,'fist',0),pole=(.8,-.2,-.8)), pocketR=P((1,-37,10,'fist',0),_r,pole=(.8,-.2,-.8)),
 crossed=P((-22,-17,17,'flat',0),(-20,-21,21,'relax',0),pole=(1,-.6,0)), shrug=P((22,-14,14,'open',-50),pole=(.3,-1,-.4),sh=6), lap=P((-5,-38,24,'relax',0)), knees=P((0,-34,30,'relax',0)),
 clasp=P((-13,-28,22,'grip',0),(-12,-27,23,'grip',0)), chest=P((-15,-15,16,'flat',0),_r), chest2=P((-15,-14,16,'flat',0),(-14,-18,18,'flat',0)),
 up=P((21,36,6,'open',0)), cheer=P((21,36,5,'fist',0)), upR=P((21,36,6,'open',0),_r), pointR=P((14,-6,40,'point',0),_r), pointup=P((22,16,16,'point',0),_r), pointout=P((40,2,12,'point',0),_r),
 wave=P((26,22,10,'open',0),_r,wave=1), chin=P((-6,2,24,'grip',0),(-14,-20,20,'flat',0)), scratch=P((14,34,-4,'claw',0),_r,scr=1), facepalm=P((-15,20,20,'open',0),_r), hidemouth=P((-13,3,25,'flat',0),(-14,-26,20,'relax',0)),
 holdR=P((-4,-14,28,'grip',0),_r), holdboth=P((-7,-16,28,'grip',0)), holdlow=P((-6,-28,26,'grip',0)), showR=P((21,2,26,'pinch',0),_r), highR=P((21,36,8,'pinch',0),_r), phone=P((-9,-10,24,'grip',0),(-11,-14,24,'relax',0)), call=P((9,14,10,'grip',-20),_r,pole=(1,-1,.1)),
 reach=P((0,-6,44,'open',0),_r), reachL=P(_r,(0,-6,44,'open',0)), tummy=P((-14,-32,16,'flat',0)), wipe=P((-10,21,19,'fist',0),_r), wide=P((38,4,8,'open',0)), mid=P((14,-10,26,'flat',0)), hug=P((-14,-4,30,'flat',0)), brace=P((8,-30,14,'claw',0)),
 spoon=P((-8,2,24,'pinch',0),(-4,-26,24,'relax',0)), work=P((-10,-24,28,'pinch',0),(-8,-26,28,'grip',0)), pushR=P((-2,-8,44,'flat',0)), self=P((-14,-10,16,'point',180),_r), run=P((4,-20,10,'fist',0)))

SKIN='fdf6ea'
class Look:
    def __init__(s,**k):
        s.h=1.0; s.head=24.5; s.skin=SKIN; s.hair='e9c877'; s.hairhi='f7e3a4'; s.style='messy'; s.brow=None; s.top='d9822b'; s.outfit='jacket'; s.inner='f3efe6'; s.pants='3f5fa8'; s.shoe='f7f4ef'
        s.leg=50; s.torso=43; s.sw=17.; s.ww=14.; s.depth=11.5; s.arm=22.5; s.fem=0; s.glasses=0; s.stache=0; s.old=0; s.brows=1; s.skirt=0; s.hat=None; s.sleeve=None; s.cuff=None; s.belly=0; s.lash=0; s.ribbon=None; s.scarf=None; s.beard=0; s.lips=None; s.brim=1.42
        s.__dict__.update(k)
LOOKS=dict(
 you=Look(), nora=Look(hair='7d2f2b',hairhi='b04a3c',style='long',outfit='sweater',top='1fa39a',inner='f6d9a8',pants='394060',shoe='f2b134',sw=15,ww=12.5,fem=1,lash=1),
 pop=Look(h=1.05,hair='f4f1f4',hairhi='ffffff',style='pop',outfit='plaid',top='b8473d',inner='7e2d35',pants='6b5a4a',shoe='4a2f2a',glasses=1,stache=1,old=1,torso=44,belly=2,brow='e4dfe8',leg=51),
 chase=Look(h=1.05,hair='5a3420',hairhi='855234',style='swoop',outfit='varsity',top='b3243c',inner='f4efe2',sleeve='f4efe2',pants='2e3350',shoe='e8443a',skin='f6dcc0',sw=18.5,leg=52),
 dot=Look(h=1.0,hair='8a8790',hairhi='b9b5c0',style='net',outfit='apron',top='8fc4c0',inner='fbfaf5',pants='59627c',shoe='efefef',ww=18,sw=17,belly=4,fem=1,old=1,lash=1),
 coach=Look(h=1.1,hair='4b3a33',style='cap',hat='d6402f',outfit='track',top='2f64b5',inner='f5f3ee',pants='2a3a66',ww=19,sw=20,belly=5,skin='f4cfae',stache=1,leg=52),
 bell=Look(h=1.08,hair='6b4a38',hairhi='91674b',style='bald',outfit='cardigan',top='6f7f4d',inner='f2ead9',pants='5a4a45',shoe='4a2f2a',glasses=1,leg=54),
 agent=Look(h=1.06,hair='e2b04a',hairhi='ffe08c',style='bob',outfit='blazer',top='d94a7c',inner='fff6ee',pants='3b2f55',shoe='3b2f55',fem=1,lash=1,sw=15,ww=12.5,leg=56),
 fisher=Look(h=1.06,hair='c9c3bd',style='bucket',hat='7a8a4c',outfit='vest',top='c4a35a',inner='b7493f',sleeve='b7493f',pants='4d6a55',shoe='5a4a30',stache=1,belly=4,ww=18,skin='f8d8bd',old=1),
 gymguy=Look(h=1.12,hair='2d2433',hairhi='5a4a66',style='flat',outfit='tee',top='22b8d6',inner='22b8d6',pants='25304f',shoe='ff6a3d',sw=23,ww=14,skin='e8b48c',leg=53),
 doctor=Look(h=1.06,hair='2b2030',hairhi='56415f',style='bun',outfit='labcoat',top='fbfbff',inner='5cb8b2',pants='3d8f8c',shoe='f2f2f2',fem=1,lash=1,skin='c98d63',sw=15.5,ww=13,leg=55),
 kid=Look(h=.68,head=27,style='messy',outfit='pj',top='7cb8ea',inner='ffffff',pants='7cb8ea',shoe='fdf6ea',torso=34,leg=36,sw=14,ww=14,arm=18),
 rep=Look(h=1.05,hair='b0486a',hairhi='e07a98',style='bob',outfit='blazer',top='7a5bc0',inner='fff6ee',pants='3b2f55',fem=1,lash=1,sw=15,ww=12.5),
 grandma=Look(h=1.02,hair='c0632e',hairhi='e88f4c',style='flip',outfit='dress',top='f3c33c',inner='fff8e6',pants='fdf6ea',shoe='c23b4a',fem=1,lash=1,sw=14.5,ww=12,skirt=1,leg=54),
 popyoung=Look(h=1.06,hair='4a2e22',hairhi='74503b',style='swoop',outfit='jacket',top='d9822b',pants='4b5a80',shoe='4a2f2a',glasses=1,leg=54,inner='f4efe2'),
 popmid=Look(h=1.06,hair='b9b0b4',hairhi='d9d2d6',style='pop',outfit='jacket',top='d9822b',inner='b8473d',pants='6b5a4a',shoe='4a2f2a',glasses=1,stache=1,brow='a79fa6',leg=54,belly=2))
LOOKS.update(
 walt=Look(h=1.06,hair='cfccd8',hairhi='f4f2fa',style='swoop',outfit='jacket',top='5f8a5c',inner='f4ecda',pants='5a5570',shoe='5a3a2c',stache=1,old=1,brow='b9b4c6',belly=2,leg=52,torso=44),
 rose=Look(h=1.0,hair='b5623c',hairhi='e09a68',style='bob',hat='f6c52e',ribbon='c8324a',brim=1.72,outfit='dress',top='3fa79c',inner='fff8e6',pants=SKIN,shoe='c8324a',fem=1,lash=1,sw=14.5,ww=12.5,skirt=1,leg=52,old=1),
 dan=Look(h=1.07,hair='6a4632',hairhi='94694c',style='flat',outfit='sweater',top='3d6fb4',inner='f4efe2',pants='3a3f5c',shoe='7a4a34',sw=18,leg=53),
 penny=Look(h=.70,head=26.5,hair='b5623c',hairhi='e09a68',style='flip',outfit='sweater',top='f07a9a',inner='fff1c8',pants='6a5ab0',shoe='f7f4ef',torso=34,leg=37,sw=13,ww=12.5,arm=18,fem=1,lash=1),
 boss=Look(h=1.08,hair='8a6a4a',hairhi='b08c66',style='bald',outfit='blazer',top='7a5a48',inner='f4efe2',pants='4a3e4a',shoe='3a2a2a',glasses=1,belly=6,ww=18,leg=52),
 clerk=Look(h=1.02,hair='3a2f4a',hairhi='6a5a80',style='bun',outfit='blazer',top='2f5f8a',inner='fff6ee',pants='3b2f55',shoe='3b2f55',fem=1,lash=1,glasses=1,sw=15,ww=12.5,skin='f0cfae'),
 scam=Look(h=1.03,hair='2f2a40',hairhi='5a5078',style='messy',outfit='hoodie',top='7a4fc0',inner='ffffff',pants='2e2f48',shoe='e8443a',skin='f4ddc6'),
 tyler=Look(h=1.05,hair='d8a24a',hairhi='f6d488',style='bun',outfit='hoodie',top='ff7a5a',inner='ffffff',pants='4a6a8a',shoe='f7f4ef',glasses=1,sw=15.5,ww=13),
 marcus=Look(h=1.0,hair='2a2030',hairhi='55446a',style='afro',outfit='hoodie',top='e0a02e',inner='ffffff',pants='39508a',shoe='f7f4ef',skin='8a5a3c',sw=15.5,ww=13,leg=52),
 alva=Look(h=.93,hair='ece8f2',hairhi='ffffff',style='bun',outfit='cardigan',top='a85a9a',inner='fbf0dc',pants='6a5a80',shoe='4a2f3a',fem=1,lash=1,old=1,skin='d9a57c',sw=15,ww=14,belly=2,brow='c9c2d4'),
 theo=Look(h=.98,hair='6a4632',hairhi='94694c',style='messy',outfit='hoodie',top='3f9a6a',inner='ffffff',pants='3f4f7a',shoe='e8443a',sw=15.5,ww=12.8))
def _v(b,**k): d=dict(LOOKS[b].__dict__); d.update(k); return Look(**d)
LOOKS.update(waltw=_v('walt',outfit='plaid',top='d8843a',inner='8a4a2a',scarf=None),waltv=_v('walt',outfit='vest',top='3f7f8a',inner='f4ecda',sleeve='f4ecda'),walts=_v('walt',outfit='tee',top='f7f2e6',inner='f7f2e6'),waltc=_v('walt',scarf='c8432f'),
 waltyoung=_v('walt',hair='6a4632',hairhi='94694c',brow=None,old=0,belly=0,outfit='blazer',top='3a3f6a',inner='ffffff',pants='3a3f6a'),
 shade=_v('walt',skin='a79ad8',hair='6a5cae',hairhi='8f82d0',top='30265e',inner='7a6cc0',pants='241c48',shoe='1c1638',brow='54489a'),
 roseill=_v('rose',hat=None,ribbon=None,outfit='pj',top='a8d4e0',skirt=0,pants='a8d4e0'), rosebride=_v('rose',hat=None,ribbon=None,old=0,top='fffaf0',hair='c8642c',hairhi='f09a58',style='long'),
 danc=_v('dan',outfit='jacket',top='2f5a94',inner='e8c07a',scarf='e0a23a'), pennyc=_v('penny',outfit='jacket',top='e2557a',inner='fff1c8',scarf='7ac0d8'), pennyh=_v('penny',hat='f6c52e',ribbon='c8324a',brim=1.72,outfit='dress',top='ff9a6a',skirt=1,pants=SKIN),
 dotc=_v('dot',style='bun',outfit='jacket',top='c9566a',inner='fff1dc',hair='9a96a2',lips='e0344a'), dots=_v('dot',style='bun',outfit='dress',top='c9566a',skirt=1,pants=SKIN,lips='e0344a',belly=2,ww=15),
 alvac=_v('alva',scarf='e8b23a'), marcusc=_v('marcus',scarf='3f8fb0'), bossw=_v('boss',outfit='sweater',top='5f9a7a',inner='f4e2b0'))
LOOKS.update(papi=_v('pop'),papic=_v('pop',outfit='pj',top='c9dcea',inner='ffffff',pants='c9dcea'),papij=_v('pop',outfit='jacket',top='d9822b',inner='7e2d35'),mathis=_v('chase'),infirmier=_v('chase',outfit='labcoat',top='fbfbff',inner='7fc8e0',pants='7fc8e0',sleeve=None),odette=_v('dot',style='bun',skin='f3cfae',hair='8d8794',hairhi='c4bfcc',top='4f9e98',pants='4a5068'),chef=_v('dot',skin='f3cfae',style='bun',outfit='blazer',top='2a2440',inner='ffffff',pants='2a2440',hair='c9a27a',belly=1,ww=15,sleeve=None),doc=_v('doctor'),
 lina=Look(h=.98,hair='2f2440',hairhi='5a4a78',style='flip',outfit='hoodie',top='f0a63a',inner='ffffff',pants='4b5a90',fem=1,lash=1,sw=15,ww=12.8,skin='e3b088'),
 boulang=Look(h=1.0,hair='8a5030',hairhi='b87850',style='bun',outfit='apron',top='f0c0a0',inner='ffffff',pants='6a5a7a',fem=1,lash=1,belly=5,ww=18,sw=17,skin='f6dcc0'),facteur=Look(h=1.08,hair='3a2f3a',style='flat',outfit='vest',top='2f5fa8',inner='ffe08a',sleeve='ffe08a',pants='2a3a60',stache=1,leg=57,skin='f6dcc0'),
 sdf=Look(h=1.04,hair='7a6a5a',hairhi='a39080',style='swoop',outfit='plaid',top='6a6a5a',inner='4a4a44',pants='4a4650',shoe='3a302a',beard=1,stache=1,old=1),starnora=_v('nora',outfit='dress',top='fff2c0',skirt=1,pants='fdf6ea',shoe='fff2c0'),
 leo5=Look(h=.62,head=27,style='messy',outfit='jacket',top='d9822b',inner='ffffff',pants='3f5fa8',shoe='fdf6ea',torso=37,leg=33,sw=17,ww=18,arm=18),petitj=Look(h=.68,head=27,hair='3a2a3a',hairhi='6a5068',style='messy',outfit='jacket',top='d9822b',inner='8fc4e8',pants='394060',torso=38,leg=35,sw=17,ww=18,arm=18,skin='b97d55'),
 petit=Look(h=.68,head=27,hair='3a2a3a',hairhi='6a5068',style='messy',outfit='sweater',top='6f9fd0',inner='ffffff',pants='394060',torso=34,leg=36,sw=14,ww=14,arm=18,skin='b97d55'),leo10=Look(h=1.07,outfit='jacket',leg=54,sw=18.5,torso=44,beard=0,pants='39466e',shoe='7a4a34',inner='7fa6c8'),leo10s=Look(h=1.07,outfit='sweater',top='7fa6c8',inner='ffffff',leg=54,sw=18,torso=44,pants='39466e',shoe='7a4a34'),frerot=Look(h=.66,head=27,hair='5a3420',hairhi='855234',style='swoop',outfit='pj',top='bfe0c8',inner='ffffff',pants='bfe0c8',torso=34,leg=36,sw=14,ww=14,arm=18,skin='f6dcc0'),
 fille=Look(h=.68,head=27,hair='c98a3c',hairhi='f0c070',style='flip',outfit='sweater',top='f07a9a',inner='ffffff',pants='6a5ab0',torso=34,leg=36,sw=14,ww=14,arm=18,fem=1,lash=1))
def crowd_look(seed):
    r=random.Random(seed*7919+13); L=Look(h=r.uniform(.94,1.08),skin=r.choice(['fdf6ea','fdf6ea','f6dcc0','e3b088','b97d55','8c5a3c']),hair=r.choice(['2d2433','5a3420','7d4a2a','c98a3c','e9c877','b04a2c','43306a']),
        style=r.choice(['messy','swoop','flat','bob','long','flip','bun','afro']),outfit=r.choice(['sweater','tee','hoodie','varsity','sweater']),top=r.choice(['e2574c','f0a63a','4f9d5a','4b7fd0','9b59b6','e87fa8','2bb0a6','6d6a8a','f2e3c6']),
        inner=r.choice(['f4efe2','ffd166','333a5a']),pants=r.choice(['394060','3f5fa8','5b4a55','2e3350','8a7a5a']),shoe=r.choice(['f7f4ef','e8443a','f2b134','39406a']))
    L.hairhi=mix(L.hair,'ffffff',.25); L.sleeve=None
    if L.style in('bob','long','flip','bun'): L.fem=1; L.lash=1; L.sw=15; L.ww=12.8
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
            if q.get('abs'+h) is not None:
                w=q['absw'+h]; tgt=lerp(tgt,q['abs'+h],w)
            pl=q['pole'+h]; pole=cs*sg*pl[0]+up*pl[1]+cf*pl[2]
            el,wr=ik(sh,tgt,K.arm*K_ARM(K),K.arm*K_ARM(K)*.96,pole)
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
        K=s.look; B=s.pose3d(q,dt); cp,sp=math.cos(pitch),math.sin(pitch)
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
        for h in behind: s.arm(h)
        if q['legs']:
            for h in legs: s.leg(h)
        s.torso()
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
    def leg(s,h):
        K=s.look; B=s.B; pr=s.pr; I=s.I; c=s.c
        hip,kn,an=pr(B['hip'+h]),pr(B['kn'+h]),pr(B['an'+h]); a3=B['an'+h]; toe=B['toe'+h]
        bare=K.skirt or K.outfit=='gown'
        # shoe: heel->toe bones
        heel=pr(a3-V(0,1.2,0)-toe*2.5); tip=pr(a3-V(0,1.6,0)+toe*10.5)
        sole=limb([(heel[0],heel[1]+1.6),(tip[0],tip[1]+1.6)],[5.0,4.9]); shoe=limb([heel,((heel[0]+tip[0])/2,(heel[1]+tip[1])/2-1.4),tip],[5.0,5.4,4.7])
        I.outline(sole); I.outline(shoe); c.drawPath(sole,fill('ffffff' if K.shoe not in('fdf6ea',) else K.skin)); I.shadow(sole,2)
        r=(5.4,4.6,3.7) if bare else (7.5,6.0,5.1)
        p=bendlimb(hip,kn,(an[0],an[1]-(1 if bare else 3.6)),*r)
        I.outline(p); I.body(shoe,K.shoe,3,outline=False)
        c.save(); c.drawPath(p,fill(K.skin if bare else K.pants)); I.shadow(p,3.6); I.rimlight(p); c.restore()
        if not bare: # cuff + knee fold
            d=np.array(an)-np.array(kn); n=np.linalg.norm(d)+1e-6; d/=n; e=np.array([-d[1],d[0]]); q=np.array(an)-d*1.5
            c.drawPath(poly([q-e*5.2,q+d*.8,q+e*5.2],False),stroke(INK,.8,.55))
            k=np.array(kn); c.drawPath(poly([k-e*4+d*1.,k+d*2.4,k+e*1.5+d*2],False),stroke(INK,.8,.4))
            hi=mix(K.pants,'ffffff',.22); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); kk=k-e*1.0-d*1.6; c.drawPath(spline([kk-e*3+d*.9,kk-e*1.3-d*.7,kk+e*1.3-d*.7,kk+e*3+d*.9],False),stroke(hi,1.5,.38)) # knee cap
            c.drawPath(spline([np.array(hip)-e*4.6+d*3,k-e*4.4,q-e*3.8],False),stroke(mix(K.pants,INK,.35),.7,.6)); c.restore()
        else:
            d=np.array(an)-np.array(kn); n=np.linalg.norm(d)+1e-6; d/=n; e=np.array([-d[1],d[0]]); k=np.array(kn); c.drawPath(spline([k-e*2.4,k+d*1.8,k+e*2.4],False),stroke(INK,.8,.45))
        s0,s1=np.array(heel),np.array(tip); fw=s1-s0; 
        if not bare or K.shoe!=K.skin:
            for u in(.60,.74): m=s0+fw*u+[0,-3.4]; c.drawPath(poly([m+[-2.0,-.5],m+[2.0,.5]],False),stroke('ffffff' if K.shoe not in('f7f4ef','fdf6ea','fff2c0','efefef','f2f2f2','ffffff') else '9a94b8',1.0,.9))
            c.drawPath(spline([s0+fw*.80+[-3.2,.6],s0+fw*.86+[0,-1.4],s0+fw*.90+[3.4,1.0]],False),stroke(INK,.8,.5))
    def tp(s,phi,t):
        """point on the torso surface: phi deg around body (0 = front, + = char's left), t 0 pelvis .. 1 shoulders → (x,y,visible)"""
        K=s.look; B=s.B; psi=B['cy'] if t>.5 else lerp(B['yaw'],B['cy'],t*2); f=math.radians(phi)
        w,d=s.halfw(t); a=w*math.sin(f); b=d*math.cos(f); x=a*math.cos(psi)+b*math.sin(psi); z=b*math.cos(psi)-a*math.sin(psi)
        cx,cyy,n=s.center(t); return (cx+n[0]*x, cyy+n[1]*x+z*.10, z>-.5)
    def halfw(s,t):
        K=s.look; o=s.outfit()
        w=np.interp(t,[0,.12,.45,.8,.95,1],[K.ww*1.0,K.ww*1.05+K.belly*.4,K.ww*.96+K.belly,K.sw*.97,K.sw*.8,K.sw*.45])
        d=np.interp(t,[0,.12,.45,.8,.95,1],[K.depth*.95,K.depth+K.belly*.5,K.depth+K.belly*1.3,K.depth*.95,K.depth*.75,K.depth*.45])
        if K.fem and o in('dress','blazer','tee'): w*=np.interp(t,[0,.4,.8],[1.08,.86,1.0]); 
        if o in('jacket','varsity','hoodie','labcoat'): w+=1.3; d+=1.3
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
        col='d9822b' if s.jacket_on else K.top; body=s.torso_path(t0=-.12 if o in('jacket','hoodie','sweater','varsity') else (-.75 if o in('labcoat','gown') else (-.02)))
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
            if K.sw>20: ln([s.tp(-34,.68),s.tp(-16,.62),s.tp(-2,.68)],1,.35); ln([s.tp(34,.68),s.tp(16,.62),s.tp(2,.68)],1,.35)
        c.restore()
        # two-tone body shadow, then the big head shadow on the chest
        I.shadow(body,6.5)
        hx,hy=s.pr(B['head']); hd=sk.Path(); hd.addCircle(hx,hy,K.head*.98); I.cast(body,hd,9,.9); I.rimlight(body)
        # collar
        if o in('jacket','varsity','hoodie','sweater','track','cardigan','tee','plaid','vest','pj','gown'):
            cc={'jacket':'fbf1dc','varsity':K.inner,'hoodie':mix(K.top,INK,.12),'sweater':mix(K.top,INK,.14),'plaid':mix(K.top,INK,.12)}.get(o,mix(col,INK,.12))
            th={'jacket':4.4,'hoodie':4.6,'sweater':3.0}.get(o,2.2)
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
        bulk=1.18 if o in('jacket','varsity','hoodie','labcoat') else 1.0
        if K.sw>20: bulk*=1.15
        r0,r1,r2=6.2*bulk,5.4*bulk,4.7*bulk
        d=np.array(wr)-np.array(el); n=np.linalg.norm(d); 
        if n<2: # forearm pointing at camera
            d=np.array(wr)-np.array(sh); n=np.linalg.norm(d)+1e-6
        d=d/n
        short=o in('tee','apron','dress'); sleeveend=np.array(wr)-d*1.0
        arm3=sk.Path()
        if short:
            p=bendlimb(sh,el,wr,4.6*(1.35 if K.sw>20 else 1),4.1*(1.2 if K.sw>20 else 1),3.4); 
            if cast: I.cast(s.bodypath,p,4,.8)
            I.body(p,K.skin,2.8); m=lerp(np.array(sh),np.array(el),.62); slv=limb([sh,m],[6.4*bulk,6.2*bulk]); I.body(slv,s.sleevecol(),3.4)
        else:
            p=bendlimb(sh,el,sleeveend,r0,r1,r2)
            if cast: I.cast(s.bodypath,p,4.5,.85)
            I.body(p,s.sleevecol(),3.6)
            cu=limb([sleeveend-d*.6,sleeveend+d*1.0],[r2+.5,r2+.4]); cc=K.cuff or {'jacket':'fbf1dc','varsity':K.top,'sweater':mix(K.top,INK,.14),'plaid':mix(K.top,INK,.14)}.get(o,mix(hexc(s.sleevecol()) and s.sleevecol(),INK,.12)); I.body(cu,cc,2.4)
            # elbow fold lines
            e=np.array(el); nrm=np.array([-d[1],d[0]]); c.drawPath(poly([e-nrm*2.8+d*1.5,e+nrm*1.0+d*3],False),stroke(INK,.8,.45))
            u_=np.array(el)-np.array(sh); nu=np.linalg.norm(u_)
            if nu>6:
                u_/=nu; m_=np.array([-u_[1],u_[0]]); a_=np.array(sh)+u_*3.4; c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawPath(spline([a_-m_*r0,a_+u_*1.9,a_+m_*r0],False),stroke(INK,.8,.38)); c.drawPath(poly([e-nrm*1.5-d*2.6,e+nrm*3.2-d*1.2],False),stroke(INK,.7,.32)); c.restore()
        # hand bones
        a=math.atan2(d[1],d[0]) if n>4 else math.pi/2
        a+=math.radians(q['wrist'+h])*sg
        s.hand(np.array(wr)+d*2.4,a,q['shape'+h],h,q.get('prop'+h))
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
        I.outline(th,1.3); c.drawPath(th,fill(col)); I.shadow(th,1.0)
        c.save(); c.clipPath(palm); c.drawPath(th,fill(col)); c.restore()
        for i,off in enumerate((2.6,0,-2.5)): # knuckle + finger-joint creases
            b_=p+u*4.9*k+v*off*k; cv=cur[i]
            if cv<.65: j_=b_+u*(3.0*k*(1-.3*cv)); c.drawPath(poly([j_-v*.8,j_+v*.8],False),stroke(INK,.55,.4))
            else: c.drawPath(spline([b_-v*.9-u*.9,b_+u*.1,b_+v*.9-u*.9],False),stroke(INK,.6,.45))
        w_=p-u*1.2*k; c.drawPath(spline([w_-v*2.0,w_+u*.7,w_+v*2.0],False),stroke(INK,.55,.3)) # wrist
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
        if K.scarf:
            cx,cy=s.pr(B['chest']); nx,ny=s.pr(B['neck']); w=K.sw*.72; sc=limb([(nx-w*.9,ny+1.5),(nx-w*.4,ny+4.5),(nx+w*.4,ny+4.5),(nx+w*.9,ny+1.5)],[4.2,5,5,4.2]); f_=math.cos(B['cy'])
            if f_>-.2:
                tl=limb([(nx+w*.45,ny+4),(nx+w*.55+s.sw1[0]*.2,ny+15),(nx+w*.5+s.sw1[0]*.5,ny+25)],[4,3.8,4.2]); I.body(tl,K.scarf,2.4); c.drawPath(poly([(nx+w*.2,ny+21),(nx+w*.9,ny+21)],False),stroke(mix(K.scarf,'ffffff',.45),1.8))
            I.body(sc,K.scarf,2.4)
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
        if st=='bun': 
            x,y,z=s.fpt(180,58,1.28); bn=sk.Path(); bn.addCircle(x+s.sw1[0]*.3,y,9)
            if z<.3: I.body(bn,hairc,4)
        if st=='afro':
            af=sk.Path()
            for i in range(14): t=i/14*2*math.pi; af.addCircle(hx+math.cos(t)*R*.98+s.sw1[0]*.1,hy-R*.22+math.sin(t)*R*.86,R*.36)
            af.setFillType(sk.PathFillType.kWinding); I.body(af,hairc,8)
        bald=st in('pop','bald')
        def ear(sg):
            x,y,z=s.fpt(sg*90,-5,1.05); w_=2.6+3.0*max(0,z); p=spline([(x-w_*.7,y-5.6),(x+sg*w_*.5,y-6.4),(x+sg*w_*1.25,y-2.2),(x+sg*w_*.8,y+3.2),(x-sg*w_*.1,y+5.6),(x-sg*w_*.9,y+2)],True) if False else spline([(x-sg*w_*.8,y-4.6),(x+sg*w_*.4,y-6.2),(x+sg*w_*1.3,y-2.6),(x+sg*w_*.9,y+2.6),(x,y+5.4),(x-sg*w_*.8,y+3.4)],True)
            I.body(p,K.skin,2.2); c.drawPath(spline([(x+sg*w_*.1,y-3.4),(x+sg*w_*.7,y-1.6),(x+sg*w_*.25,y+1.2),(x+sg*w_*.1,y+2.6)],False),stroke(INK,.85,.6))
        ears=st in('messy','swoop','flat','bun','net','bald','cap') and not K.scarf and not K.hat
        EZ={sg:s.fpt(sg*90,-5,1.05)[2] for sg in(-1,1)} if ears else {}
        for sg,z in EZ.items():
            if -.75<z<=.16: ear(sg)
        sil=head if bald else capR
        I.outline(sil,I.ol*1.12)
        if bald: c.drawPath(head,fill(K.skin))
        else:
            c.drawPath(capR,fill(hairc)); c.save(); c.clipPath(capR,sk.ClipOp.kIntersect,True)
            # hair strands + sheen
            for lo in range(-150,190,30):
                pts=[s.fpt(lo,la) for la in(80,60,40,20,0)]; v=[p[:2] for p in pts if p[2]>-.05]
                if len(v)>2: c.drawPath(spline(v,False),stroke(mix(hairc,INK,.45),.8,.45))
            sh=[s.fpt(lo+math.degrees(-B['hy'])-18,54) for lo in range(-34,36,8)]; c.drawPath(spline([p[:2] for p in sh],False),stroke(K.hairhi,3.4,.75))
            pt=s.patch(st); s.facepath=pt
            c.drawPath(pt,fill(K.skin)); c.drawPath(pt,stroke(INK,1.5)); c.restore()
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
        for sg,z in EZ.items():
            if z>.16: ear(sg)
        # two-tone sphere terminator (moves with the light and with the head)
        t=sk.Path(); k=q['shsize']; t.addCircle(hx+L.dx*R*(.62*k),hy+L.dy*R*(.62*k),R*1.13); 
        c.save(); c.clipPath(sil,sk.ClipOp.kIntersect,True); c.clipPath(t,sk.ClipOp.kDifference,True); c.drawPath(sil,fill((*[lerp(1,v,L.amount) for v in L.shade],1),blend=sk.BlendMode.kMultiply)); c.restore()
        c.save(); [c.clipPath(p,sk.ClipOp.kDifference,True) for p in (over if not bald else [])]; I.rimlight(sil,2.0); c.restore()
        if st=='long':
            for sg in(-1,1):
                x,y,z=s.fpt(sg*74,-8,1.02)
                if z>-.05:
                    w=s.sw1; p=spline([(x-3.2,y-7),(x+3.4,y-7),(x+sg*2.2+4+w[0]*.35,y+12),(x+sg*2.5+2+w[0]*.8,y+27+w[1]*.2),(x+sg*1.5-1+w[0]*.9,y+31+w[1]*.2),(x+sg*.8-3.6+w[0]*.4,y+13)]); I.body(p,hairc,2.6); c.save(); c.clipPath(capR); q3=sk.Path(p); c.drawPath(p,fill(hairc)); c.drawCircle(x,y-6,4.6,fill(hairc)); c.restore(); c.drawPath(spline([(x,y-3),(x+sg*2+w[0]*.4,y+12),(x+sg*2+w[0]*.8,y+25)],False),stroke(INK,.8,.4))
        if K.hat: s.hatdraw()
        if K.glasses: s.glass()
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
            out=[s.fpt(lo,lat0-20*1.42/K.brim if K.ribbon else lat0-20,K.brim) for lo in range(0,360,12)]; b=spline([p[:2] for p in out]); inn=spline([p[:2] for p in pts])
            b2=sk.Path(b); 
            fr2=sorted([p for p in out if p[2]>=-.05],key=lambda p:p[0]); band=poly([p[:2] for p in fr2]+[p[:2] for p in fr[::-1]]); I.body(band,mix(K.hat,INK,.1),3)
            if K.ribbon:
                rb=[s.fpt(lo,lat0+3,1.075) for lo in range(-180,180,10)]; v=sorted([q for q in rb if q[2]>=0],key=lambda q:q[0]); v=[q[:2] for q in v]
                if len(v)>2: c.drawPath(spline(v,False),stroke(INK,7.4)); c.drawPath(spline(v,False),stroke(K.ribbon,4.6))
                bx,by,bz=s.fpt(48,lat0+3,1.09)
                if bz>0:
                    for sg in(-1,1): b3=spline([(bx,by),(bx+sg*7,by-4.6),(bx+sg*7.6,by+3.6)]); I.body(b3,K.ribbon,1.5)
                    c.drawCircle(bx,by,2.2,fill(INK)); c.drawCircle(bx,by,1.3,fill(K.ribbon))
    def glass(s):
        c=s.c
        for sg in(-1,1):
            r=[s.fpt(sg*21+13.5*math.cos(a),1+14.5*math.sin(a),1.05) for a in np.linspace(0,2*math.pi,22,endpoint=False)]
            if s.fpt(sg*21,1)[2]>.05:
                p=spline([x[:2] for x in r]); c.drawPath(p,fill('d9f1ff',.22)); c.drawPath(p,stroke(INK,2.0))
                a=s.fpt(sg*21-6,8,1.06); b=s.fpt(sg*21-1,-5,1.06); c.drawPath(poly([a[:2],b[:2]],False),stroke('ffffff',1.6,.7*(1-s.q['dark']*.5)))
            t=[s.fpt(sg*lo,2,1.05) for lo in(34,55,75,90)]; v=[p[:2] for p in t if p[2]>0]
            if len(v)>1: c.drawPath(poly(v,False),stroke(INK,1.7))
        a=[s.fpt(lo,4,1.05) for lo in(-8,0,8)]
        if a[1][2]>0: c.drawPath(spline([p[:2] for p in a],False),stroke(INK,2.0))
    def face(s):
        K=s.look; c=s.c; q=s.q; F=s.fpt; t=q['t']
        gx,gy=q['gx'],q['gy'] # gaze deg offsets
        bl=q['blink']; ex0=21; ey0=-1
        if K.old or q['dark']>.1:
            for sg in(-1,1):
                b=[F(sg*ex0+d+gx*.2,ey0-15-2*(1-abs(d)/9),1) for d in(-9,-4,0,4,9)]
                if b[2][2]>.1: c.drawPath(spline([p[:2] for p in b],False),stroke(mix(K.skin,INK,.55),1.0,.35+.4*q['dark']))
        if q['blush']>.02:
            for sg in(-1,1):
                x,y,z=F(sg*38,-15)
                if z>.05: c.drawOval(sk.Rect.MakeLTRB(x-6.5*z,y-3.6,x+6.5*z,y+3.6),fill('ff6f7d',.42*q['blush'],blur=1.6))
        for sg in(-1,1):
            lo=sg*ex0+gx; la=ey0+gy; x,y,z=F(lo,la)
            if z<.02: continue
            e=q['eye']; rw=5.0*e*(.92 if K.old else 1); rh=7.9*e*(.9 if K.old else 1); 
            lid=clamp(max(q['lid'],bl)); low=clamp(q['low'])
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
                p=poly(pts); c.drawPath(p,fill('251046'))
                # lower iris glow
                c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); w=fp(0,-.62); c.drawOval(sk.Rect.MakeLTRB(w[0]-rw*.62,w[1]-rh*.42,w[0]+rw*.62,w[1]+rh*.42),fill('6a4fb0',.55))
                h=fp(-.28+gx*.01,.42); r=rw*(.40+.1*q['gloss']); c.drawCircle(h[0],h[1],r,fill('ffffff')); h=fp(.36,-.35); c.drawCircle(h[0],h[1],r*(.42+.35*q['gloss']),fill('ffffff',.9))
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
            bh=ey0+23+q['browh']*1.0+q['browd']*(1 if sg>0 else -.4)-lid*2; ba=q['browa']
            in_=sg*(ex0-10)+gx*.4; ot=sg*(ex0+11)+gx*.4
            pts=[F(lerp(in_,ot,k),bh+ba*(.5-k)*1.0+3.2*math.sin(k*math.pi)*(.5 if ba<0 else 1)) for k in(0,.33,.66,1)]
            if min(p[2] for p in pts)>-.05:
                w=(3.0 if not K.fem else 2.2); bc=K.brow or mix(K.hair,INK,.55 if K.hair!='e9c877' else .42)
                pp=limb([p[:2] for p in crom([p[:2] for p in pts],4,False)],[w*.62]+[w*.72]*6+[w*.62]*3+[w*.4]*3 if False else [lerp(w*.75,w*.42,i/12) for i in range(13)])
                if K.brow: c.drawPath(pp,stroke(INK,1.6))
                c.drawPath(pp,fill(bc))
        if not K.stache:
            a_,b_,d_=[F(gx*.45+u,v) for u,v in((-1.8,-12.2),(1.0,-15.4),(-2.4,-16.2))]
            if b_[2]>.1: c.drawPath(spline([a_[:2],b_[:2],d_[:2]],False),stroke(mix(K.skin,INK,.62),1.15,.75))
        s.mouth()
        if K.lips and q['mopen']<.12:
            u=[F(gx+x,-19.5+q['smile']*abs(x)*.35) for x in(-8,-4,0,4,8)]
            if u[2][2]>.1: c.drawPath(spline([p[:2] for p in u],False),stroke(INK,4.2)); c.drawPath(spline([p[:2] for p in u],False),stroke(K.lips,2.6))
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
                if tt>.1 and o>.12:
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
