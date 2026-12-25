"""Ink-line drawing helpers: thick outline + hard two-tone (cel) shading + lit edge."""
import skia as sk
from math import *
K='2a1744'
def ci(s):return int(('ff' if len(s)==6 else '')+s,16)
def rgb(s):s=s[-6:];return [int(s[i:i+2],16) for i in (0,2,4)]
def hx(v):return ''.join('%02x'%int(min(255,max(0,q))) for q in v)
def dk(s,f=.72,cool=1):r,g,b=rgb(s);return hx((r*f*(.97 if cool else 1),g*f*(.92 if cool else 1),b*f*(1.12 if cool else 1)+(8 if cool else 0)))
def lt(s,f=.25):return hx([v+(255-v)*f for v in rgb(s)])
def mixc(a,b,u):return hx([p+(q-p)*u for p,q in zip(rgb(a),rgb(b))])
def P(s,w=0,cap=1):
    p=sk.Paint(AntiAlias=True,Color=ci(s))
    if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap if cap else sk.Paint.kButt_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
    return p
LW=1.7
def path(pts,close=True,sm=0):
    """pts: list of (x,y); sm=1 -> smooth Catmull-Rom"""
    p=sk.Path();n=len(pts);p.moveTo(*pts[0])
    if not sm:
        for q in pts[1:]:p.lineTo(*q)
    else:
        for i in range(n if close else n-1):
            g=lambda k:pts[k%n] if close else pts[min(n-1,max(0,k))]
            a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);t=sm/6;p.cubicTo(b[0]+(c[0]-a[0])*t,b[1]+(c[1]-a[1])*t,c[0]-(d[0]-b[0])*t,c[1]-(d[1]-b[1])*t,*c)
    if close:p.close()
    return p
IN,DF=sk.ClipOp.kIntersect,sk.ClipOp.kDifference
SKS,CLS='c98d98','9c8bbd' # multiply colours of the shadow side: skin (warm) / cloth (violet)
def mult(col):p=sk.Paint(AntiAlias=True,Color=ci(col));p.setBlendMode(sk.BlendMode.kMultiply);return p
class Pen:
    """L = side the light comes from in local space (+1 right, -1 left, 0 = no shading)"""
    def __init__(s,c,L=0,sks=SKS,cls=CLS):s.c=c;s.L=L;s.sks=sks;s.cls=cls
    def fill(s,p,col,l=LW,shade=None,off=(3.2,-2.2)):
        if l:s.c.drawPath(p,P(K,l*2))
        if shade is None:s.c.drawPath(p,P(col));return
        if s.L:off=(abs(off[0])*s.L,off[1])
        s.c.drawPath(p,P(shade));s.c.save();s.c.clipPath(p,IN,True);s.c.translate(*off);s.c.drawPath(p,P(col));s.c.restore()
    def cel(s,p,off,skin=0,rim=1.1,col=None):
        """hard form shadow on the side away from the light + thin lit edge, inside path p"""
        if not s.L:return
        c=s.c;q=sk.Path(p);q.offset(s.L*off,-off*.42);c.save();c.clipPath(p,IN,True);c.save();c.clipPath(q,DF,True);c.drawPaint(mult(col or (s.sks if skin else s.cls)));c.restore()
        if rim:q=sk.Path(p);q.offset(-s.L*rim,rim*.45);c.clipPath(q,DF,True);c.drawPaint(P('66fff6e0'))
        c.restore()
    def line(s,pts,col,w,sm=1):s.c.drawPath(path(pts,False,sm),P(col,w))
    def limb(s,pts,w,col,shade=None,sm=0):
        q=path(pts,False,sm);s.c.drawPath(q,P(K,w+2*LW));s.c.drawPath(q,P(shade or dk(col),w));s.c.save();s.c.translate(w*.1*(s.L or 1),-w*.07);s.c.drawPath(q,P(col,w*.74));s.c.restore()
    def oval(s,x,y,a,b,col,l=0):
        r=sk.Rect.MakeLTRB(x-a,y-b,x+a,y+b)
        if l:s.c.drawOval(r,P(K,l*2))
        if col:s.c.drawOval(r,P(col))
    def rr(s,x,y,w,h,r,col,l=0):
        q=sk.Rect.MakeXYWH(x,y,w,h)
        if l:s.c.drawRoundRect(q,r,r,P(K,l*2))
        s.c.drawRoundRect(q,r,r,P(col))
def lerp(a,b,u):return a+(b-a)*u
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1];D=max(1e-3,hypot(dx,dy));m=l1+l2-.3
    if D>m:b=(a[0]+dx*m/D,a[1]+dy*m/D);dx,dy=b[0]-a[0],b[1]-a[1];D=m
    m=abs(l1-l2)+.5
    if D<m:b=(a[0]+dx*m/D,a[1]+dy*m/D);dx,dy=b[0]-a[0],b[1]-a[1];D=m
    k=(l1*l1-l2*l2+D*D)/(2*D);h=sqrt(max(0,l1*l1-k*k));return (a[0]+dx*k/D-dy*h/D*bend,a[1]+dy*k/D+dx*h/D*bend),b
def bone2(a,e,b,w1,w2,cap=1):
    """anatomical two-bone limb outline. w1/w2: [(s,half width outer,half width inner)...] along each bone; returns a closed path"""
    def fr(p,q):
        dx,dy=q[0]-p[0],q[1]-p[1];l=hypot(dx,dy)+1e-6;return dx/l,dy/l,l
    u1=fr(a,e);u2=fr(e,b);cr=u1[0]*u2[1]-u1[1]*u2[0];dt=u1[0]*u2[0]+u1[1]*u2[1];bend=(1-dt)/2;o=1 if cr<=0 else -1 # outer side of the bend
    A=[];B=[]
    if cap:
        r=w1[0][1];n=(-u1[1]*o,u1[0]*o);A.append((a[0]-u1[0]*r*.95,a[1]-u1[1]*r*.95))
        A.append((a[0]-u1[0]*r*.72+n[0]*r*.72,a[1]-u1[1]*r*.72+n[1]*r*.72));B.append((a[0]-u1[0]*r*.72-n[0]*r*.72,a[1]-u1[1]*r*.72-n[1]*r*.72))
    for (p,q,u,W,last) in((a,e,u1,w1,0),(e,b,u2,w2,1)):
        n=(-u[1]*o,u[0]*o)
        for s,wo,wi in W:
            if not last and s>.93 or last and s<.07:continue
            x,y=p[0]+(q[0]-p[0])*s,p[1]+(q[1]-p[1])*s;sq=1-.35*bend*(1 if (s>.7 if not last else s<.3) else 0);A.append((x+n[0]*wo,y+n[1]*wo));B.append((x-n[0]*wi*sq,y-n[1]*wi*sq))
        if not last:
            m=(-(u1[1]+u2[1])*o,(u1[0]+u2[0])*o);l=hypot(*m)
            if l>.25:w=w1[-1][1]*(1+.22*bend);A.append((e[0]+m[0]/l*w,e[1]+m[1]/l*w))
    return path(A+B[::-1],True,.95)
