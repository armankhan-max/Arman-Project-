"""helpers shared by sections E and F: looks, point-lamp light, 3D money, big pocket insert, letter, breath"""
from stage import *
import copy
def variant(n,**k): L=copy.copy(LOOKS[n]); L.__dict__.update(k); return L
GOOD=variant('pop',outfit='cardigan',top='d7e4f6',inner='ffffff',pants='453f58')
GOWN=variant('pop',outfit='gown',top='cfe6ee')
PALE=variant('you',outfit='sweater',top='c3d3ea',inner='eef3fb')
# ------------------------------------------------------------ light from a real lamp position: each person is lit from their own side
def lamp(s,X=0,Y=1.75,Z=1.75,px=None,swing=None,flat=.75,**k):
    """swing=lambda t: metres of sideways swing"""
    base=s.drawactor; p0=px or s.project(X,Y,Z)
    def LL(a,t,L):
        lx,ly=p0
        if swing: lx=lx+swing(t)*s.ppm(X,Y,Z)
        x,y,ppm,_=a.root(t); hy=y-ppm*a.look.h*a.scale*(1.25 if a.sit is None else 1.2); dx,dy=lx-x,(ly-hy)*flat
        n=math.hypot(dx,dy)+1e-6
        if abs(dx)/n<.35: dx=math.copysign(.35*n,dx or 1)
        d=dict(dir=(dx,dy if dy<-.25*n else -.25*n),shade=L.shade,tint=L.tint,rim=L.rim,rim_a=L.rim_a,amount=L.amount); d.update(k); return Light(**d)
    s.drawactor=lambda c,a,t,L:base(c,a,t,LL(a,t,L)); return s
# ------------------------------------------------------------ money in 3D
@functools.lru_cache(64)
def bimg(v=100,b=0.,old=0):
    S=sk.Surface(340,190); c=S.getCanvas(); c.clear(0); c.translate(170,95)
    if old: oldbill(c,300)
    else: PR.bill(c,v,300,bend=b,ink=5)
    return S.makeImageSnapshot()
@functools.lru_cache(1)
def shimg():
    S=sk.Surface(170,95); c=S.getCanvas(); c.clear(0); c.drawRect(sk.Rect.MakeLTRB(28,26,142,70),fill('160a33',.55,blur=9)); return S.makeImageSnapshot()
@functools.lru_cache(16)
def shcf(i): k=i/10; return sk.ColorFilters.Matrix([lerp(.62,1.04,k),0,0,0,0, 0,lerp(.54,.98,k),0,0,0, 0,0,lerp(.70,.86,k),0,0, 0,0,0,1,0])
SAMP=sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)
def quad3(c,P,C,u,v,im,size,paint=None):
    iw,ih=im.width(),im.height(); k=size/300*(340/iw); U,V_=np.array(u)*k,np.array(v)*k; O=np.array(C)-U*iw/2-V_*ih/2
    M=P@np.array([[*U,0],[*V_,0],[*O,1]]).T
    if M[2]@[iw/2,ih/2,1]<=.05: return
    m=sk.Matrix(); m.setAll(*[float(x) for x in (M/M[2,2]).ravel()]); c.save(); c.concat(m); c.drawImage(im,0,0,SAMP,paint); c.restore()
class Money:
    """bills with real gravity, air drag, tumble and a floor. spawn = (t0,(x,y,z),(vx,vy,vz),val). Settled bills: rest(...)"""
    def __init__(s,sh,seed=1,size=.27,floor=0.): s.sh=sh; s.r=random.Random(seed); s.b=[]; s.size=size; s.floor=floor
    def _add(s,t0,p,v,val,tl0=False,z=None,tilt=None):
        r=s.r; b=dict(t0=t0,p=p,v=v,val=val,a=r.uniform(0,6.28),w=r.uniform(4,8),ph=r.uniform(0,6.28),w2=r.uniform(3,6),fl=r.uniform(.10,.22),bd=r.choice([-.5,0,0,.5]),z=s.floor+(z if z is not None else .004+len(s.b)*.00012),ti=tilt if tilt is not None else r.uniform(-.07,.07),ti2=r.uniform(-.07,.07),vt=r.uniform(1.5,2.3))
        if tl0: b['tl']=0
        else:
            lo,hi=0.,9.
            for _ in range(24):
                m=(lo+hi)/2
                if s._z(b,m)>b['z']: lo=m
                else: hi=m
            b['tl']=lo
        s.b.append(b)
    def _z(s,b,u): k=9.8/b['vt']; return b['p'][2]-b['vt']*u+(b['v'][2]+b['vt'])*(1-math.exp(-k*u*.55))/(k*.55) if b['v'][2]>0 else b['p'][2]-b['vt']*u+(b['v'][2]+b['vt'])*(1-math.exp(-k*u))/k
    def fountain(s,t0,t1,n,p,spread=1.3,up=(2.5,5.),vals=(100,),bias=(0,-.2)):
        r=s.r
        for i in range(n):
            a=r.uniform(0,6.28); q=spread*math.sqrt(r.random()); P=p(t0+(t1-t0)*(i+r.random())/n) if callable(p) else p
            s._add(t0+(t1-t0)*(i+r.random())/n,P,(bias[0]+q*math.cos(a)*2.2,bias[1]+q*math.sin(a)*1.5,r.uniform(*up)),r.choice(vals))
        return s
    def rain(s,t0,t1,n,x,y,z,vals=(100,)):
        r=s.r
        for i in range(n): s._add(r.uniform(t0,t1),(r.uniform(*x),r.uniform(*y),r.uniform(*z)),(r.uniform(-.4,.4),r.uniform(-.3,.3),-.5),r.choice(vals))
        return s
    def rest(s,n,c,sd,heap=0.,avoid=None,vals=(100,)):
        """n settled bills, gaussian about world point c=(x,y); heap = height of the drift at its middle"""
        r=s.r; i=0
        while i<n:
            x,y=r.gauss(c[0],sd[0]),r.gauss(c[1],sd[1])
            if avoid and avoid(x,y): i+=.2; continue
            d=math.hypot((x-c[0])/sd[0],(y-c[1])/sd[1]); h=heap*max(0,1-d/1.6)*r.random(); s._add(-99,(x,y,0),(0,0,0),r.choice(vals),True,z=.003+h+len(s.b)*.00012,tilt=r.uniform(-1,1)*(.08+h*4)); i+=1
        return s
    def draw(s,c,t,y0=-9,y1=99):
        P=s.sh.P; L=[]; CP=s.sh.campos()
        for b in s.b:
            u=t-b['t0']
            if u<0: continue
            tl=b['tl']; w=min(u,tl); air=clamp((tl-u)/.14) if tl else 0; k=2.2; e=(1-math.exp(-k*w))/k
            hv=smooth(w*2.5)*b['fl']*(math.sin(w*b['w2']+b['ph'])-math.sin(b['ph'])*.0)*(1 if tl else 0)
            sl=.05*(1-math.exp(-6*max(0,u-tl))) if tl else 0
            x=b['p'][0]+b['v'][0]*e+hv*math.cos(b['a'])+sl*math.cos(b['a']); y=b['p'][1]+b['v'][1]*e+hv*math.sin(b['a'])+sl*math.sin(b['a']); z=max(b['z'],s._z(b,w)) if tl else b['z']
            if not y0<=y<y1: continue
            L.append((y+z*.0,-z,x,y,z,w,air,b))
        L.sort(key=lambda q:(-q[0] if q[6]>.02 else -q[0]+.0,q[4])); L.sort(key=lambda q:q[6]>.02)
        for _,_,x,y,z,w,air,b in L:
            if air>.02 and z-s.floor<.9: p=sk.Paint(); p.setAlphaf(.8*(1-(z-s.floor)/.9)); quad3(c,P,(x,y,s.floor+.002),(math.cos(b['a']),math.sin(b['a']),0),(-math.sin(b['a']),math.cos(b['a']),0),shimg(),s.size*1.15,p)
            elif air<=.02: quad3(c,P,(x+.012,y-.014,max(s.floor+.001,b['z']-.002)),(math.cos(b['a']),math.sin(b['a']),0),(math.sin(b['a']),-math.cos(b['a']),0),shimg(),s.size*1.12,None)
            t1=lerp(b['ti'],math.sin(w*b['w']+b['ph'])*1.1,air); t2=lerp(b['ti2'],w*b['w']*.8+b['ph'],air) if air>0 else b['ti2']
            if 0<air<1: t2=lerp(b['ti2'],math.remainder(w*b['w']*.8+b['ph'],math.pi),air)
            ca,sa=math.cos(b['a']),math.sin(b['a']); u=V(ca*math.cos(t1),sa*math.cos(t1),math.sin(t1)); v=V(sa*math.cos(t2),-ca*math.cos(t2),math.sin(t2)); n=-np.cross(u,v); n/=np.linalg.norm(n)+1e-6
            if np.dot(n,CP-V(x,y,z))<0: u=-u
            p=sk.Paint(AntiAlias=True); p.setColorFilter(shcf(int(round(10*clamp(abs(n[2])*.75+.25)))))
            quad3(c,P,(x,y,z+.0),u,v,bimg(b['val'],b['bd']),s.size,p)
def money(sh,M,ys=(),front='mid'):
    """layer the money round the people: behind y in 'back', in front in 'front' layer. ys = the actors' depth"""
    y=ys if isinstance(ys,(int,float)) else (ys[0] if ys else 99)
    sh.prop(lambda c,t:M.draw(c,t,y,99),'back'); sh.prop(lambda c,t:M.draw(c,t,-9,y),front); return M
# ------------------------------------------------------------ the pocket, huge (plate pixels, fills the plate)
MU='d9822b'
def cord(c,x0,x1,y0,y1,L,cx=0,cy=0,sw=0,step=46):
    c.drawRect(sk.Rect.MakeLTRB(x0,y0,x1,y1),fill(MU))
    lo,hi=mix(MU,INK,.20),mix(MU,'ffffff',.13)
    x=x0
    while x<x1:
        f=lambda y:x+sw*70*math.copysign(1,x-cx)*math.exp(-((x-cx)/420)**2-((y-cy)/380)**2)*min(1,abs(x-cx)/90)
        P=spline([(f(y),y) for y in np.linspace(y0,y1,12)],False); Q=sk.Path(P); Q.offset(step*.42,0); c.drawPath(P,stroke(lo,7,.5)); c.drawPath(Q,stroke(hi,9,.55)); x+=step
def bigpocket(c,t,sw=0.,opened=0.,button=True,L=None,strain=0.,cx=1000,cy=700,bg=True,knock=0.,button_t=None):
    """sw 0..1.2 swell with knuckles; opened 0..1 flap flips up"""
    L=L or Light((-.7,-.7),shade=(.70,.55,.74)); I=Ink(c,L,9); jit=lambda k:strain*5*math.sin(t*47+k)
    if bg:
        cord(c,-100,1905,-100,1190,L,cx,cy,sw)
        # hem, jeans, placket + lining
        c.drawRect(sk.Rect.MakeLTRB(-100,1190,2500,1500),fill('3f5fa8')); c.drawRect(sk.Rect.MakeLTRB(1905,-100,2500,1190),fill('f3efe6'))
        for k in range(9): c.drawPath(spline([(1960+k*46,-60),(1950+k*46+10*math.sin(k),500),(1965+k*46,1180)],False),stroke('d9cfc0',5,.6))
        c.drawPath(poly([(-100,1190),(1905,1190),(1905,-100)],False),stroke(INK,17)); c.drawPath(poly([(-100,1130),(1850,1130),(1850,-100)],False),stroke(mix(MU,INK,.42),6,.8))
        for y in(180,760): 
            c.save(); c.translate(1878,y); c.scale(12,12); PR.button(c,3.6); c.restore()
        c.save(); c.clipRect(sk.Rect.MakeLTRB(-100,-100,1905,1190)); sh=sk.Path(); sh.moveTo(1250,-100); sh.quadTo(1500,600,1180,1300); sh.lineTo(2400,1300); sh.lineTo(2400,-100); sh.close(); c.drawPath(sh,fill((*L.shade,1),blend=sk.BlendMode.kMultiply)); c.restore()
    s_=max(0,sw); w=365*(1+.16*s_); top=cy-330; bot=cy+320+70*s_
    kn=lambda x:28*s_*abs(math.sin((x+1)*math.pi*2)) # four knuckles along the bottom edge
    left=[(cx-w-34*s_*math.sin(v*math.pi)-(60*s_*math.sin(v*math.pi)**2)+jit(v*3),lerp(top,bot-60,v)) for v in np.linspace(0,1,6)]
    right=[(cx+w+34*s_*math.sin(v*math.pi)+(60*s_*math.sin(v*math.pi)**2)+jit(v*5+2),lerp(top,bot-60,v)) for v in np.linspace(1,0,6)]
    bt=[(cx+x*(w-30),bot+kn(x)-40*x**4+jit(x)) for x in np.linspace(-1,1,17)]
    body=spline(left+bt+right,True,.13)
    # drop shadow of the swollen pocket on the cloth
    q=sk.Path(body); q.offset(26+50*s_,24+52*s_); c.drawPath(q,fill('5a2430',.42,blur=10+14*s_))
    I.outline(body,10); c.drawPath(body,fill(mix(MU,'ffffff',.10))); c.save(); c.clipPath(body,sk.ClipOp.kIntersect,True)
    lo=mix(MU,INK,.16)
    for i in range(-9,10):
        x=i/9; f=lambda v:(cx+x*w*(1+.16*s_*math.sin(v*math.pi))+0,lerp(top,bot+50,v)+s_*30*math.sin(v*math.pi)*(x*x)); P=spline([f(v) for v in np.linspace(0,1,9)],False); c.drawPath(P,stroke(lo,7,.5)); Q=sk.Path(P); Q.offset(17,0); c.drawPath(Q,stroke(mix(MU,'ffffff',.24),8,.5))
    I.shadow(body,46+46*s_)
    if s_>.05: # knuckles pushing from inside: four hard-edged bumps + thumb
        for i,x in enumerate((-.66,-.22,.22,.66)):
            kx,ky=cx+x*w*.92+jit(i),cy+115+18*abs(x)+jit(i+4); r=96*(.5+.5*s_); a=clamp(s_*1.2)
            b=sk.Path(); b.addOval(sk.Rect.MakeLTRB(kx-r*.92,ky-r*1.05,kx+r*.92,ky+r*1.9)); b2=sk.Path(b); b2.offset(L.dx*r*.42,L.dy*r*.42); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.clipPath(b2,sk.ClipOp.kDifference,True); c.drawPath(b,fill((*[lerp(1,v,.9*a) for v in L.shade],1),blend=sk.BlendMode.kMultiply)); c.restore()
            hl=sk.Path(); hl.addOval(sk.Rect.MakeLTRB(kx-r*.55+L.dx*r*.3,ky-r*.72,kx+r*.25+L.dx*r*.3,ky-r*.25)); c.drawPath(hl,fill('ffe2ae',.30*a,blur=6))
            c.drawPath(spline([(kx-r*.8,ky-r*.35),(kx-r*.4,ky-r*.95),(kx+r*.35,ky-r*.98),(kx+r*.8,ky-r*.4)],False),stroke(INK,6,.55*a))
    c.restore()
    # stitches
    for a,b in((left[0],left[-1]),(right[-1],right[0])):
        sx=26 if a[0]<cx else -26
        pts=left if a[0]<cx else right[::-1]
        for i in range(12):
            v=(i+.5)/12*(len(pts)-1); j=int(v); p=lerp(np.array(pts[j]),np.array(pts[min(j+1,len(pts)-1)]),v-j); c.drawPath(poly([(p[0]+sx,p[1]-13),(p[0]+sx,p[1]+13)],False),stroke('f7d9a0',6,.9))
    if opened>.02 and not button: # dark mouth of the pocket
        m=sk.Rect.MakeLTRB(cx-w+18,top-22,cx+w-18,top+72*opened); c.drawOval(m,fill('3a1230')); c.drawOval(m,stroke(INK,10))
    # flap: hinge at the top edge
    H=250-60*s_; fy=lambda k:lerp(top-20+H*k,top-20-H*.95*k,smooth(opened)); fw=w+34
    fl=spline([(cx-fw,top-34),(cx-fw*.5,top-40-10*s_),(cx,top-42-12*s_),(cx+fw*.5,top-40-10*s_),(cx+fw,top-34),(cx+fw+6,fy(.62)+jit(1)),(cx+fw*.55,fy(.88)-14*s_+jit(2)),(cx,fy(1)+14*(1-opened)+jit(3)),(cx-fw*.55,fy(.88)-14*s_+jit(4)),(cx-fw-6,fy(.62)+jit(5))],True,.12)
    if opened<.5: q=sk.Path(fl); q.offset(14,26+30*s_); c.save(); c.clipPath(body); c.drawPath(q,fill((*L.shade,1),blend=sk.BlendMode.kMultiply)); c.restore()
    I.outline(fl,10); c.drawPath(fl,fill(mix(MU,INK,.10) if opened<.5 else 'e9b873')); c.save(); c.clipPath(fl,sk.ClipOp.kIntersect,True)
    if opened<.5:
        for i in range(-10,11): c.drawPath(poly([(cx+i/10*fw,top-60),(cx+i/10*fw*1.02,fy(1.1))],False),stroke(mix(MU,INK,.30),7,.45))
    c.restore(); I.shadow(fl,24)
    st=[(cx-fw+26,top-8),(cx-fw+22,fy(.55)),(cx-fw*.52,fy(.76)-14*s_),(cx,fy(.86)),(cx+fw*.52,fy(.76)-14*s_),(cx+fw-22,fy(.55)),(cx+fw-26,top-8)]; pt=spline(st,False,.12); p=stroke('f7d9a0',6,.9); p.setPathEffect(sk.DashPathEffect.Make([24,16],0)); c.drawPath(pt,p)
    bx,by=cx,fy(.70)
    if button:
        c.save(); c.translate(bx+jit(7),by+jit(8)); c.rotate(strain*10*math.sin(t*31))
        if strain>.2:
            for k in(-1,1): c.drawPath(poly([(k*10,0),(k*(20+30*strain),46)],False),stroke('f7d9a0',5))
        c.scale(14,14); q=sk.Paint(); PR.button(c,3.9); c.restore()
    else: c.drawPath(spline([(bx-14,by-10),(bx+4,by+14),(bx+22,by-6)],False),stroke('f7d9a0',6))
    return bx,by
# ------------------------------------------------------------ small things
def oldbill(c,w=60,wob=0.):
    """the soft 1971 hundred: washed out, feathered corners, cross folds like cloth"""
    h=w*.44; r=random.Random(7); f=lambda u,v:(u*w/2+r.uniform(-1,1)*w*.004,v*h/2+math.sin(u*2.2+wob)*h*.05+(abs(u)**6)*h*.05*v)
    U=np.linspace(-1,1,13); P=spline([f(u,-1) for u in U]+[f(1.0,v) for v in(-.4,.3)]+[f(u,1) for u in U[::-1]]+[f(-1,v) for v in(.3,-.4)],True,.12); base='d9e0c4'
    c.drawPath(P,stroke(INK,w*.030)); c.drawPath(P,fill(base)); c.save(); c.clipPath(P,sk.ClipOp.kIntersect,True); g='8fae9a'
    c.drawRect(sk.Rect.MakeLTRB(-w*.46,-h*.40,w*.46,h*.40),stroke(g,w*.012,.8)); c.drawOval(sk.Rect.MakeLTRB(-h*.34,-h*.36,h*.34,h*.36),fill(g,.55)); c.drawCircle(0,-h*.07,h*.13,fill(base)); c.drawPath(spline([(-h*.22,h*.3),(-h*.14,h*.1),(0,h*.06),(h*.14,h*.1),(h*.22,h*.3)],True),fill(base))
    font=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),h*.26)
    for u,v in((-.72,-.36),(.72,.46)): x,y=u*w/2,v*h/2; c.drawString('100',x-font.measureText('100')/2,y+h*.10,font,fill('6b8a78',.85))
    # stains + folds: a light and a dark side
    c.drawOval(sk.Rect.MakeLTRB(w*.12,-h*.1,w*.42,h*.5),fill('c9b27a',.35,blur=w*.03))
    for x in(-w*.25,0.,w*.25): c.drawPath(spline([(x,-h),(x+w*.006,-h*.1),(x-w*.004,h)],False),stroke('fbfbe8',w*.007,.75)); c.drawPath(spline([(x+w*.007,-h),(x+w*.013,-h*.1),(x+w*.003,h)],False),stroke('6f7d6a',w*.005,.5))
    c.drawPath(spline([(-w,0),(0,h*.012),(w,-h*.01)],False),stroke('fbfbe8',w*.007,.75)); c.drawPath(spline([(-w,h*.018),(0,h*.030),(w,h*.008)],False),stroke('6f7d6a',w*.005,.45))
    for i in range(10): x,y=r.uniform(-.48,.48)*w,r.uniform(-.46,.46)*h; c.drawPath(poly([(x,y),(x+r.uniform(-1,1)*w*.05,y+r.uniform(-1,1)*h*.05)],False),stroke('7f8f7c',w*.004,.6))
    c.drawPath(poly([(-w,h*.22),(w,h*.40),(w,h),(-w,h)]),fill((.80,.72,.90,1),blend=sk.BlendMode.kMultiply)); c.restore()
def held_old(w=20,a=0):
    def f(c,act,h,ang): c.save(); c.translate(0,-3); c.rotate(a); oldbill(c,w,act.q['t']*1.4); c.restore()
    return f
def breath(c,x,y,t,dirx=1,s=1.):
    """one visible breath; t since exhale"""
    if not 0<=t<1.5: return
    k=t/1.5
    for i in range(6): u=clamp(k*1.25-i*.03); c.drawCircle(x+dirx*s*(20+130*(1-(1-u)**2)+i*10),y+s*(-30*u+10*math.sin(i*2.1)),s*(10+34*u+i*2),fill('e6f2ff',.16*(1-k)*min(1,t*8),blur=9*s))
def soupbowl(c,w,t,level=1): PR.bowl(c,w,steam_t=t)
def has(n): return any(os.path.exists(f'{W}/{d}/{n}.json') for d in('plates','build/b','build/la'))
def pick(s,*names,**k):
    n=next((n for n in names if has(n)),names[-1]); k['fg']=k.get('fg',True) and n==names[0]; return s.plate(n,**k)
def headat(name,cast,hx,hy,ppm,stand=True):
    """px= for a standing person whose head centre should sit at plate pixel (hx,hy)"""
    L=cast or LOOKS[name]; H=((L.leg*.97+2)*.985+6.5+L.torso+3+L.head*.86)*L.h/100; return dict(px=(hx,hy+H*ppm*.995),ppm=ppm,cast=L)
def rain2d(c,t,n=70,seed=2,a=.35):
    r=random.Random(seed)
    for i in range(n): x=r.uniform(-100,2500); v=r.uniform(1900,2700); y=(r.uniform(0,1500)+v*t)%1500-100; c.drawPath(poly([(x-y*.05,y),(x-y*.05-3,y+46)],False),stroke('dfe9ff',2.2,a))
def umbrella(c,act=None,h=None,ang=0,col='2b2440'):
    rr=PR.rr; rr(c,-.8,-74,1.6,78,.6,'6b4a38',1); p=sk.Path(); p.moveTo(-46,-52); p.cubicTo(-40,-88,40,-88,46,-52)
    for x in(31,15,-0.5,-16,-31): p.quadTo(x+8,-59,x,-52)
    p.quadTo(-38,-59,-46,-52); p.close(); c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill(col)); c.save(); c.clipPath(p); q=sk.Path(p); q.offset(-9,-5); c.clipPath(q,sk.ClipOp.kDifference); c.drawPath(p,fill('120b22',.5)); c.restore()
    for x in(-16,0,15): c.drawPath(spline([(0,-79),(x*.9,-68),(x,-54)],False),stroke('4c4268',1,.8))
def flower(c,act=None,h=None,ang=0):
    c.drawPath(spline([(0,4),(1,-6),(0,-15)],False),stroke(INK,2.6)); c.drawPath(spline([(0,4),(1,-6),(0,-15)],False),stroke('5b9a55',1.4))
    for i in range(6): a=i*1.047; c.drawCircle(math.cos(a)*3,-17+math.sin(a)*3,2.4,stroke(INK,1.6))
    for i in range(6): a=i*1.047; c.drawCircle(math.cos(a)*3,-17+math.sin(a)*3,2.4,fill('fffaf0'))
    c.drawCircle(0,-17,2,fill('f2b134'))
def silspoon(c,act=None,h=None,ang=0,soup=1):
    c.save(); c.rotate(-62); PR.rr(c,-.9,-10,1.8,16,.8,'dfe4ee',1); c.drawOval(sk.Rect.MakeLTRB(-3.2,-17,3.2,-9),stroke(INK,2.4)); c.drawOval(sk.Rect.MakeLTRB(-3.2,-17,3.2,-9),fill('dfe4ee'))
    if soup: c.drawOval(sk.Rect.MakeLTRB(-2.4,-16.2,2.4,-10),fill('e2893a'))
    c.restore()
def ball(p0,v,g,u): return p0[0]+v[0]*u,p0[1]+v[1]*u+.5*g*u*u
def big_letter(c,w,t=0,glow=0):
    """hospital letter: letterhead bar, squiggles, a drawn heart with a crack line, round stamp. No writing."""
    h=w*1.32; r=random.Random(4)
    sh=sk.Path(); sh.addRect(sk.Rect.MakeXYWH(-w/2+w*.02,-h/2+w*.03,w,h)); c.drawPath(sh,fill('160a33',.45,blur=w*.02))
    p=poly([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2-w*.07),(w/2-w*.07,h/2),(-w/2,h/2)]); c.drawPath(p,stroke(INK,w*.016)); c.drawPath(p,fill('fdfaf0')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
    c.drawRect(sk.Rect.MakeXYWH(-w*.42,-h*.44,w*.09,w*.09),fill('d6524a')); c.drawRect(sk.Rect.MakeXYWH(-w*.388,-h*.44+w*.012,w*.026,w*.066),fill('ffffff')); c.drawRect(sk.Rect.MakeXYWH(-w*.408,-h*.44+w*.032,w*.066,w*.026),fill('ffffff'))
    c.drawPath(poly([(-w*.28,-h*.405),(-w*.02,-h*.405)],False),stroke('b9bccd',w*.022))
    def sq(x0,x1,y,a=.8,k=.018): c.drawPath(spline([(x,y+r.uniform(-1,1)*w*.009) for x in np.arange(x0,x1,w*.028)],False),stroke('8f93ad',w*k*.75,a))
    for i in range(4): sq(-w*.42,r.uniform(.25,.42)*w,-h*.30+i*h*.045)
    for i in range(6): sq(-w*.42,-w*.02+r.uniform(-.05,.0)*w,-h*.08+i*h*.045)
    for i in range(4): sq(-w*.42,r.uniform(.2,.42)*w,h*.24+i*h*.045)
    c.save(); c.translate(w*.22,h*.05); k=1+.05*max(0,math.sin(t*6.5))**6; c.scale(k,k); PR.heart(c,w*.13,'e8776d'); c.restore()
    c.drawPath(spline([(w*.24,-h*.045),(w*.20,h*.01),(w*.25,h*.045),(w*.21,h*.12)],False),stroke('8a1f34',w*.016)); c.drawOval(sk.Rect.MakeXYWH(w*.06,-h*.075,w*.32,h*.24),stroke('3f5fa8',w*.011,.8)); c.drawPath(poly([(w*.38,h*.05),(w*.45,h*.05)],False),stroke('3f5fa8',w*.011,.8))
    for y,a in((-h*.165,.06),(h*.165,.09)): c.drawRect(sk.Rect.MakeXYWH(-w,y,2*w,h*.33),fill(INK,a)); c.drawPath(poly([(-w,y),(w,y)],False),stroke('c9c2d6',w*.006))
    c.restore()
def calendar(c,w,rows=4,cols=7,marks=(),r0=0):
    """a day grid with no numerals; marks: (col,row,fn(c,cell))"""
    s=w/cols; h=rows*s; c.drawRoundRect(sk.Rect.MakeXYWH(-w*.04,-s*1.25,w*1.08,h+s*1.6),14,14,fill('160a33',.4,blur=22)); PR.rr(c,-w*.04,-s*1.3,w*1.08,h+s*1.6,14,'fdf8ea',7); PR.rr(c,-w*.04,-s*1.3,w*1.08,s*.95,14,'c8503e',7)
    for i in range(6): x=w*(i+.5)/6; PR.rr(c,x-7,-s*1.5,14,s*.45,7,'cfd6e6',4)
    for i in range(cols+1): c.drawPath(poly([(i*s,0),(i*s,h)],False),stroke('b9a9c9',4))
    for i in range(rows+1): c.drawPath(poly([(0,i*s),(w,i*s)],False),stroke('b9a9c9',4))
    for x in range(cols):
        for y in range(rows): c.drawCircle(x*s+s*.16,y*s+s*.16,s*.05,fill('b3a6c6' if x not in(5,6) else 'dd8a7d'))
    for x,y,fn in marks: c.save(); c.translate((x+.5)*s,(y+.55)*s); fn(c,s); c.restore()
def ring(c,s,k=1,col='d6303a'):
    n=int(40*clamp(k)); 
    if n>1: c.drawPath(spline([(math.cos(a)*s*(.40+.012*i/10),math.sin(a)*s*(.36+.02*math.sin(a*2))) for i,a in enumerate(np.linspace(-1.9,5.0,40)[:n])],False),stroke(col,s*.055))
def cross_out(c,s): c.drawPath(spline([(-s*.28,-s*.24),(0,.02*s),(s*.28,s*.27)],False),stroke('7a7390',s*.05,.75)); c.drawPath(spline([(s*.27,-s*.25),(0.01*s,0),(-s*.27,s*.25)],False),stroke('7a7390',s*.05,.75))
def cake_doodle(c,s): 
    PR.rr(c,-s*.24,-s*.02,s*.48,s*.24,s*.04,'f7a6b8',4); c.drawPath(spline([(-s*.24,s*.05),(-s*.12,s*.11),(0,s*.05),(s*.12,s*.11),(s*.24,s*.05)],False),stroke('ffffff',s*.045))
    for x in(-.13,0,.13): PR.rr(c,x*s-s*.018,-s*.17,s*.036,s*.15,2,'7ab8e8',2.5); c.drawOval(sk.Rect.MakeXYWH(x*s-s*.025,-s*.27,s*.05,s*.085),fill('ffb02e'))
def jacket_doodle(c,s):
    b=[(-.12,-.24),(.12,-.24),(.32,-.12),(.26,.16),(.17,.13),(.17,.26),(-.17,.26),(-.17,.13),(-.26,.16),(-.32,-.12)]; p=poly([(x*s,y*s) for x,y in b]); c.drawPath(p,stroke(INK,6)); c.drawPath(p,fill('d9822b')); c.drawPath(poly([(0,-.22*s),(0,.26*s)],False),stroke(INK,4)); c.drawPath(poly([(-.10*s,-.235*s),(0,-.17*s),(.10*s,-.235*s)],False),stroke('fbf1dc',s*.06)); PR.rr(c,-.13*s,.06*s,.09*s,.11*s,2,'e59a4a',3)
class HANDRIG_:
    """a big hand with a jacket cuff for inserts: hand_big(c,x,y,angle,light,scale,shape,sleeve,cuff)"""
    def hand_big(s,c,x,y,ang,L,k=13,shape='grip',h='R',sleeve='d9822b',cuff='fbf1dc',skin=SKIN,length=60,prop=None,flip=False):
        A=Actor('you'); A.B={'cy':0.}; A.L=L; A.c=c; A.I=Ink(c,L,1.4); A.look=variant('you',skin=skin); A.q={}
        c.save(); c.translate(x,y); c.scale(k,k); 
        if flip: c.scale(-1,1); ang=math.pi-ang
        d=V(math.cos(ang),math.sin(ang)); p=limb([tuple(-d*length),tuple(-d*2)],[8.5,6.4]); A.I.body(p,sleeve,4.5)
        n=V(-d[1],d[0]); 
        if sleeve=='d9822b':
            c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
            for i in range(-4,5): c.drawPath(poly([tuple(-d*length+n*i*2),tuple(-d*2+n*i*1.6)],False),stroke(mix(sleeve,INK,.2),.5,.5))
            c.restore()
        q=limb([tuple(-d*3),tuple(-d*.6)],[7.2,7.0]); A.I.body(q,cuff,3); s_=HAND[shape] if isinstance(shape,str) else shape; A.hand(d*2.2,ang,s_,h,prop); c.restore()
HANDRIG=HANDRIG_()
def drape(c,t,k,x,y,ang=0,sx=.80,skew=.34,heavy=0.,L=None,jig=0.,H=58,W=64,slide=0.):
    """the jacket laid over someone. (x,y)=collar middle, k px/cm, ang = lean of the body, heavy 0..1 = the pocket fills. returns pocket position"""
    L=L or Light((.7,-.6)); hv=heavy; b=math.sin(t*2.1)*.7; c.save(); c.translate(x,y); c.rotate(ang); mm=sk.Matrix(); mm.setAll(k*sx,k*skew,0,-k*.03,k,0,0,0,1); c.concat(mm); I=Ink(c,L,1.7)
    px,py=-9.5,25+3.5*hv+jig; hw=W/2
    def P(u,v): # u -1..1, v 0..1 on the cloth
        X=u*(hw*(.60+.40*min(1,v*2.4)))*(1+.02*b); Y=v*H+4.5*u*u*(1-v)*1.4-3*(1-abs(u))*(v<.05)-b*math.sin(math.pi*min(1,v*1.2))*.5+slide*v
        Y+=3.0*math.sin(u*7+1)*max(0,v-.8)*2+ (abs(u)>.75)*(abs(u)-.75)*14*v
        d2=(X-px)**2/260+(Y-py)**2/300; g=hv*math.exp(-d2); return X+(px-X)*.10*g,Y+(6.0*g+(py+8-Y)*.10*g)
    def cr(us,vs): return [P(u,v) for u,v in zip(us,vs)]
    # sleeves flop to both sides
    for sg in(-1,1):
        a=P(sg*.62,.10); m=(sg*(hw+5.5),23+sg*2); e=(sg*(hw+3.5),45+2*sg+b); s_=limb([a,(sg*(hw+1.5),12),m,((m[0]+e[0])/2+sg,34),e],[7.4,7.2,6.6,6.3,6.0]); I.body(s_,mix(MU,INK,.07),5); d=V(e[0]-m[0],e[1]-m[1]); d/=np.linalg.norm(d); cu=limb([tuple(V(*e)+d*1),tuple(V(*e)+d*4.2)],[6.6,6.4]); I.body(cu,'fbf1dc',3)
        c.save(); c.clipPath(s_,sk.ClipOp.kIntersect,True)
        for q in(-3.6,-.6,2.6): c.drawPath(spline([(sg*(hw+1.5)+q,10),(m[0]+q,m[1]),(e[0]+q,e[1])],False),stroke(mix(MU,INK,.2),.6,.55))
        c.restore()
    n=13; E=[P(u,0) for u in np.linspace(-1,1,9)]+[P(1,v) for v in np.linspace(.12,.9,7)]+[P(u,1) for u in np.linspace(1,-1,n)]+[P(-1,v) for v in np.linspace(.9,.12,7)]
    body=spline(E,True,.15); I.outline(body); c.drawPath(body,fill(MU)); c.save(); c.clipPath(body,sk.ClipOp.kIntersect,True)
    lo,hi=mix(MU,INK,.17),mix(MU,'ffffff',.13)
    for u in np.linspace(-.97,.97,27): c.drawPath(spline(cr([u]*8,np.linspace(-.05,1.05,8)),False),stroke(lo,.62,.55))
    pl=spline(cr([.10]*8,np.linspace(-.05,1.05,8)),False); c.drawPath(pl,stroke(INK,1.4)); 
    for v in(.16,.36,.56,.76): a=P(.045,v); c.drawCircle(a[0],a[1],1.25,fill('7a4320')); c.drawCircle(a[0],a[1],1.25,stroke(INK,.5))
    c.drawPath(spline(cr(np.linspace(-1,1,9),[.945]*9),False),stroke(mix(MU,INK,.4),.7,.8))
    # hip pocket far side, small
    a=[P(.38,.62),P(.80,.62),P(.80,.88),P(.38,.88)]; q=poly(a); c.drawPath(q,fill(hi)); c.drawPath(q,stroke(INK,1.1)); c.drawPath(poly([P(.36,.60),P(.82,.60),P(.82,.68),P(.36,.68)]),fill(lo)); c.drawPath(poly([P(.36,.60),P(.82,.60),P(.82,.68),P(.36,.68)]),stroke(INK,1.))
    if hv>.05: # the cloth strains toward the weight
        for a0,r0,r1 in((-2.5,13,24),(-1.9,13,22),(-.75,14,27),(-.25,14,30),(.35,14,24),(3.4,13,20)): c.drawPath(spline([(px+math.cos(a0)*r0,py+math.sin(a0)*r0),(px+math.cos(a0+.08)*(r0+r1)/2,py+math.sin(a0+.08)*(r0+r1)/2),(px+math.cos(a0)*r1,py+math.sin(a0)*r1)],False),stroke(INK,1.0,.5*hv))
    c.restore(); I.shadow(body,7)
    # the pocket
    w,h=8.6*(1+.20*hv),8.6*(1+.10*hv); bot=h+7.5*hv
    pk=spline([(px-w,py-h),(px+w,py-h),(px+w*(1+.16*hv),py+bot*.35),(px+w*.86,py+bot*.93),(px,py+bot*1.05),(px-w*.86,py+bot*.93),(px-w*(1+.16*hv),py+bot*.35)],True,.12)
    if hv>.05: q=sk.Path(pk); q.offset(1.6*hv,2.2*hv); c.drawPath(q,fill((*L.shade,1),blend=sk.BlendMode.kMultiply))
    I.outline(pk,1.3); c.drawPath(pk,fill(hi)); c.save(); c.clipPath(pk,sk.ClipOp.kIntersect,True)
    for i in range(-4,5): c.drawPath(spline([(px+i*w/4.4,py-h),(px+i*w/4.4*(1+.14*hv),py+bot*.4),(px+i*w/4.6,py+bot*1.1)],False),stroke(lo,.6,.5))
    c.restore(); I.shadow(pk,1.8+1.8*hv)
    fl=spline([(px-w-1,py-h-1.4),(px+w+1,py-h-1.4),(px+w+1.2,py-h+5),(px,py-h+7.6-hv),(px-w-1.2,py-h+5)],True,.08); I.outline(fl,1.3); c.drawPath(fl,fill(mix(MU,INK,.12))); I.shadow(fl,1.3)
    if hv<.05 or True: c.drawCircle(px,py-h+4.6,1.5,stroke(INK,1)); c.drawCircle(px,py-h+4.6,1.5,fill('7a4320'))
    # sherpa collar
    r=[P(u,0) for u in np.linspace(-.74,.74,9)]; r=[(a,b_+(1.8 if 1<i<7 else 0)) for i,(a,b_) in enumerate(r)]; co=limb(r,[3.6]+[4.6]*7+[3.6]); I.outline(co,1.5); c.drawPath(co,fill('fbf1dc'))
    for i,a in enumerate(r):
        for q in(-1,1): c.drawCircle(a[0]+q*1.9,a[1]+((i*7+q)%3-1)*1.3,1.1,fill('e7d5b2',.9))
    I.shadow(co,2.8); m=c.getTotalMatrix(); c.restore(); th=math.radians(ang); X,Y=px*sx+py*skew,py-px*.03; return x+k*(X*math.cos(th)-Y*math.sin(th)),y+k*(X*math.sin(th)+Y*math.cos(th))

# ------------------------------------------------------------ hospital staging (F)
FTC=((9,0,-12),(8,0,-14)); FTB=((9,46,2),(8,44,-3)) # feet: chair / dangling from the edge of the bed
BED=dict(hosp_wide=((775,866),443),hosp_bed=((610,942),718),hosp_cu_pop=((1215,1705),1450))
def hospital(s,cam_,lampx=None,**k):
    s.plate(cam_,**k); s.light(tint=(.95,.94,1.0),shade=(.62,.60,.84)); lamp(s,px=lampx or dict(hosp_wide=(1010,600),hosp_bed=(830,560),hosp_cu_pop=(2150,900),hosp_cu_you=(250,480)).get(cam_,(300,400)),rim=(1.,.86,.62),rim_a=.35); return s
def bedpop(s,jacket=1,heavy=None,land=None,at_=None,**k):
    """Pop propped up in bed; jacket=1 drapes the jacket on him, heavy=fn(t), land = time the jacket comes down on him"""
    px,ppm=at_ or BED[s.pname]; s.bppm=ppm; H=(58 if s.pname=='hosp_cu_pop' else 47); d=dict(yaw=52 if s.pname!='hosp_cu_pop' else 36,lean=-29,emo='gentle',look=(.4,0),R=(-6,-40,12,'relax',0),L=(-6,-40,12,'relax',0)); d.update(k)
    p=s.actor('pop',px=px,ppm=ppm,legs=0,sit=0,cast=GOWN,shadow=0,**d); p.clipdn=0 if s.pname!='hosp_cu_pop' else None; kk=ppm/100*1.05; s.pock=lambda t:p0(t)[1]
    def p0(t,c=None):
        x,y=p.point('chest',t); q=s.getlight(t); hv=heavy(t) if heavy else 0; L=Light((.75,-.55),shade=q.shade,tint=q.tint); c=c or sk.Surface(4,4).getCanvas(); yy=y+ppm*.055; lift=0
        if land is not None: u=clamp((t-land)/.32); lift=(1-u*u)*ppm*.25 # falls, then the cloth settles
        return lift,drape(c,t,kk,x+ppm*.02,yy-lift,heavy=hv,L=L,H=H,ang=(0 if not lift else 10*lift/ppm),jig=(1.6*math.exp(-(t-land-.32)*5)*math.sin((t-land-.32)*22) if land is not None and t>land+.32 else 0))
    if jacket: s.prop(lambda c,t:p0(t,c),'front')
    return p
def ontop(s,p,hands,layer='front',k=None,ln=24):
    """Pop's forearms on top of the jacket. hands: list of (h, fn(t)->(x,y,angle,shape))"""
    ppm=s.bppm; k=k or ppm/100*1.05; ln=80 if s.pname=='hosp_hands' else ln
    def f(c,t):
        L=s.getlight(t); LL=Light((.75,-.55),shade=L.shade,tint=L.tint)
        for h,fn in hands:
            x,y,a,sh=fn(t); n_=ln
            if s.pname!='hosp_hands': # elbow rests at the jacket's edge, forearm comes back over the top
                q=s.pock(t); ex,ey=(q[0]-15*k,q[1]+13*k) if h=='R' else (q[0]+34*k,q[1]+17*k); a=math.atan2(y-ey,x-ex); n_=clamp(math.hypot(x-ex,y-ey)/k-1,17,36)
            HANDRIG.hand_big(c,x,y,a,LL,k,sh,h,sleeve='cfe6ee',cuff='b9d4de',length=n_)
    s.prop(f,layer)
def you_chair(s,**k): return s.actor('you',(1.0,1.45,0),sit=.45,layer=1,feet=FTC,**dict(dict(yaw=-60,cast=PALE,emo='worried',look='pop',pose='lap'),**k))
def you_bed(s,**k): return s.actor('you',(.22,1.42,0),sit=.80,layer=1,feet=FTB,**dict(dict(yaw=-48,cast=PALE,emo='worried',look='pop',pose='lap'),**k))
def you_cu(s,**k): return s.actor('you',(1.02,1.45,0),sit=.5,**dict(dict(yaw=-20,cast=PALE,emo='worried',look=(-.45,-.1),pose='lap'),**k))

MIDP=((1190,1225),1120) # Pop smaller in the close-up plate: face, jacket and hands all in frame
def hangjacket(s,y,t0=-1,t1=1e9,H=44,k=.92,swing=lambda t:0,hand=None):
    """a jacket held up by the collar in both hands"""
    def f(c,t):
        if not s.T(t0)<=t<s.T(t1): return
        a,b=y.point('handR',t),y.point('handL',t); m=((a[0]+b[0])/2,(a[1]+b[1])/2) if hand is None else y.point(hand,t); _,_,pp,_=y.root(t); L=s.getlight(t); drape(c,t,pp/100*k,m[0],m[1]-pp*.02,ang=swing(t)+3*math.sin(t*5),sx=.72,skew=0,H=H,W=52,L=Light((-.7,-.6),shade=L.shade,tint=L.tint))
    s.prop(f,'top')
def flash(s,sepia=.0,**k): s.grade(**dict(dict(sat=1.04,tint=(1.10,1.0,.86),sepia=sepia),**k)); s.bloom=.34; s.vig=.42; return s
def crown(c,x,y,r,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); p=poly([(-r,0),(-r*1.08,-r*.8),(-r*.5,-r*.36),(0,-r*.95),(r*.5,-r*.36),(r*1.08,-r*.8),(r,0)]); c.drawPath(p,stroke(INK,r*.12)); c.drawPath(p,fill('ffd24a')); c.save(); c.clipPath(p); c.drawPath(poly([(r*.2,-r),(r*1.2,-r),(r*1.2,r),(0,r)]),fill((.86,.70,.80,1),blend=sk.BlendMode.kMultiply)); c.restore()
    for u in(-1.08,0,1.08): c.drawCircle(u*r,-r*(.8 if u else .95),r*.12,stroke(INK,r*.1)); c.drawCircle(u*r,-r*(.8 if u else .95),r*.12,fill('e8443a'))
    c.restore()
def scoops(n,s_=1.):
    """an ice cream with n scoops; the tower leans and wobbles"""
    cols=('ff9db5','fff1c9','8a5a3c','a9dcc0','f7b45a','c79be0','ff9db5')
    def f(c,a,h,ang):
        t=a.q['t']; m=n(t) if callable(n) else n; c.save(); c.scale(s_,s_); p=poly([(-3.8,-6),(3.8,-6),(0,7)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('e0a35a')); [c.drawPath(poly([(-3+i*2,-6),(i*1.0-.5,2)],False),stroke('b97a3a',.6)) for i in range(4)]
        for i in range(int(math.ceil(m))):
            k=clamp(m-i); x=.09*i*i*math.sin(t*3.2)+.05*i*i; y=-9.5-i*6.4-(1-k)*16; r=(5.0-.22*i); c.drawCircle(x,y,r,stroke(INK,2.4)); c.drawCircle(x,y,r,fill(cols[i%7])); c.drawPath(spline([(x-r*.6,y-r*.1),(x-r*.35,y-r*.55),(x+r*.1,y-r*.68)],False),stroke('ffffff',1.,.8))
        c.restore()
    return f
