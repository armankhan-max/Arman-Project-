"""helpers of the new cut: the number on the band, looking down at your own feet, walking eyes"""
from _step import *
from rig import seg7,Ink,Light
import cv2
GRN='5dff9a'
def hue(v): return '5dff9a' if v>110 else 'ffd23f' if v>45 else 'ff3b4e'
FLD=os.path.expanduser('~/glassgirl/fl')
@functools.lru_cache(8)
def floorim(n): im=sk.Image.open(f'{FLD}/{n}.png').makeRasterImage(); return im,json.load(open(f'{FLD}/{n}.json'))
import json
def steps(v0,ks):
    """a counter that loses one at every time of ks"""
    return lambda t:v0-sum(1 for k in ks if t>=k)
def ydo(y,v):
    """the number on her band follows v(t) in the wide shots too"""
    last=None
    for i in range(int(y.sh.dur*24)+3):
        n=v(i/24)
        if n!=last: t=i/24-.01 if i else -9; y.do(t,dur=.001,bndn=n if n>=0 else -2); y.do(t,dur=.001,bndl=clamp(n/240.)); last=n   # already there on the very first frame
    return y
def nband(c,t,val,F=0.,s=1.,red=None,blink=0,roll=0.):
    """the window of the band, huge, with the number. origin = centre, about 1000 x 420"""
    c.save(); c.scale(s,s); b=spline([(-1700,-330),(0,-250),(1700,-330),(1700,360),(0,420),(-1700,360)],True,.12); c.drawPath(b,stroke(INK,26))
    c.drawPath(b,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-900,-200),(900,260)],[fill(x).getColor() for x in('8f9bc0','eef3ff','b9c4de','ffffff','a3aecb','7f8ab4')],[0,.2,.42,.6,.8,1])))
    for yy,col,w in((-220,'ffffff',12),(330,'6a74a0',12)): c.drawPath(spline([(-1700,yy-58),(0,yy),(1700,yy-58)],False),stroke(col,w,.8))
    q=random.Random(4)
    for k in range(26): x=q.uniform(-1500,1500); y=q.uniform(-190,300); c.drawPath(poly([(x,y),(x+q.uniform(40,170),y+q.uniform(-9,9))],False),stroke('ffffff' if k%2 else '6a74a0',2.4,.34))
    R(c,-500,-170,1000,420,60,'5a648f',13); R(c,-462,-134,924,348,38,'120c30',9)
    col=red or hue(val); on=not(blink and int(t*6)%2); tx=f'{int(round(val)):d}'
    if on: glow(c,0,40,520,col,.34+.40*F)
    c.save(); c.clipRect(sk.Rect.MakeLTRB(-462,-130,462,210),True); seg7(c,'888',0,40,250,'000000',0,off='231a52')
    if on: tx=tx.rjust(3); seg7(c,tx,0,40,250,mix(col,'ffffff',.12+.6*F)); seg7(c,tx,0,40,250,'ffffff',.28+.3*F)
    c.restore(); c.drawPath(poly([(-420,-134),(-200,-134),(-380,214),(-462,214),(-462,40)]),fill('ffffff',.07))
    for x in(-640,640): c.drawCircle(x,40,46,stroke(INK,12)); c.drawCircle(x,40,46,fill('d5dcee')); c.drawPath(poly([(x-26,66),(x+26,14)],False),stroke(INK,11))
    c.restore()
def cnum(s,plate,v,z0=1.0,z1=1.12,blur=14,y=560,red=None,blink=None,grade=None,sc=.98,rot=-3,x=960):
    """close-up of the number: v(t); every change kicks the picture"""
    s.plate(plate,blur=blur,fg=False,grade=grade); D=s.dur; ks=[i/48 for i in range(1,int(D*48)) if int(v(i/48))!=int(v((i-1)/48))]
    def g(c,t):
        F=max([0]+[1-(t-k)/.28 for k in ks if 0<=t-k<.28]); z=lerp(z0,z1,t/D)*(1+.03*F); c.translate(x,y); c.rotate(rot+.6*math.sin(t*.9)); c.scale(z,z); nband(c,t,v(t),F,sc,red=red,blink=blink(t) if blink else 0)
    s.prop(g,'screen'); s.cam(0,.5,.5,1.1); s.cam(.02,.5,.5,1.2,dur=D,ease='lin'); return ks
# ------------------------------------------------------------- your own feet
class Gait:
    """two feet over the floor. walk(t0,t1,n): n steps. y = metres walked"""
    def __init__(g,st=.42,y0=0.): g.st=st; g.W=[]; g.y0=y0; g.land=[]; g.extra=None; g.first=0
    def walk(g,t0,t1,n,foot='R'):
        per=(t1-t0)/n; a=g.y0+sum(w[2]*g.st for w in g.W); g.W.append((t0,t1,n,a,foot)); g.land+=[t0+per*(i+1)-.02 for i in range(n)]; return g
    def body(g,t):
        y=g.y0
        for t0,t1,n,a,_ in g.W:
            if t>=t0: u=clamp((t-t0)/(t1-t0)); e=min(.3,.7/n); v=1/(1-e); w=v*u*u/(2*e) if u<e else 1-v*(1-u)**2/(2*e) if u>1-e else v*(u-e/2); y=a+w*n*g.st
        return y
    def foot(g,h,t):
        """(y, lift, pitch) in metres"""
        y,z,p=g.y0,0.,0.
        for t0,t1,n,a,f0 in g.W:
            if t<t0: break
            per=(t1-t0)/n; i=int(min(n-1,(t-t0)//per)); u=clamp((t-t0-i*per)/per); me=lambda j:(j%2==0)==(h==f0)
            last=max([j for j in range(-1,i) if j>=0 and me(j)],default=None); base=a if last is None else a+(last+1)*g.st+( 0 if last==n-1 else g.st*.0)
            if me(i) and t<=t1:
                to=a+(i+1)*g.st; k=smooth(clamp(u/.92)); y=lerp(base,to,k); z=.13*math.sin(math.pi*clamp(u/.92))**.8; p=lerp(-28,14,smooth(u))*(1-smooth((u-.8)/.2))*math.sin(math.pi*min(1,u/.92+.08))**.3
            else: y=base
            if t>t1: y=a+n*g.st; z=0;p=0
        return y,z,p
def povP(cam,pitch,f,roll=0.,cx=960,cy=540):
    """pinhole on the screen: cam=(x,y,z), pitch = degrees below the horizon, looking along +y"""
    a=math.radians(pitch); F=np.array([0,math.cos(a),-math.sin(a)]); R_=np.array([1.,0,0]); D_=np.array([0,-math.sin(a),-math.cos(a)]); r=math.radians(roll); R2=R_*math.cos(r)+D_*math.sin(r); D2=D_*math.cos(r)-R_*math.sin(r)
    M=np.stack([f*R2+cx*F,f*D2+cy*F,F]); return np.hstack([M,(-M@np.array(cam,float))[:,None]])
def pj(P,X): v=P@np.array([*X,1.]); return float(v[0]/v[2]),float(v[1]/v[2]),float(v[2])
def povfeet(s,floor,org,g,num,ang=0.,sock=0,H=1.30,f=1480,pitch=80.,sit=0,lift=None,tint_=(1,1,1),pants='3d4a86',shoe='ffffff',band=1,flashk=(),hands=None,dark=0.,soft=0.,zoom=None,extra=None,wid=.105,lean=.0,lockk=None,walls=()):
    """through your own eyes, down at your legs. org=(x,y) of the start on the floor picture, ang = walking direction (deg, 0 = +y). num(t) = number"""
    im,(X0,X1,Y0,Y1)=floorim(floor); s.color_bg('2a1f55'); s.P=None; s.hand=1.; W_,H_=im.width(),im.height(); D=s.dur; L=Light((-.5,-.8),shade=(.80,.74,.90),tint=tint_)
    FL=np.ascontiguousarray(im.toarray(colorType=sk.kRGBA_8888_ColorType)); FL=np.clip(FL.astype('float32')*np.array([*tint_,1.],'float32'),0,255).astype('uint8')
    ks=list(flashk); ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    def draw(c,t):
        by=g.body(t); T=t+s.t0; ld=[k for k in g.land if k<=t]; kick=sum(math.exp(-9*(t-k))*math.sin(26*(t-k)) for k in ld if t-k<.6); mv=clamp((g.body(t+.05)-g.body(t-.05))/.1/.9)
        if not isinstance(g,Slide): by-=.5*g.st*mv   # your head is over the middle of the stride, not over the front foot
        ph=by/g.st*math.pi; cam=(.018*math.sin(ph)*mv+.006*math.sin(T*.8),by+(.12 if sit else .02)+lean+.01*math.sin(T*.6),H+.018*abs(math.cos(ph))*mv-.012*kick); zf=zoom(t) if zoom else 1.; P=povP(cam,pitch+1.2*math.sin(T*.7)+.5*kick,f*zf,1.3*math.sin(ph)*mv+.5*math.sin(T*.5))
        # floor
        A=np.array([[ca,-sa,0],[sa,ca,0],[0,0,1.]]) # world -> walking frame (x right, y forward)
        iA=np.linalg.inv(A[:2,:2]); tex=np.array([[(X1-X0)/W_,0,X0-org[0]],[0,-(Y1-Y0)/H_,Y1-org[1]],[0,0,1.]]); Rr=np.eye(3); Rr[:2,:2]=A[:2,:2]; G=P[:,[0,1,3]]@Rr@tex; G=G/G[2,2]; m=sk.Matrix(); m.setAll(*[float(v) for v in G.flatten()])
        MX,MY=100,60; Gm=np.array([[1,0,MX],[0,1,MY],[0,0,1.]])@G; fl=cv2.warpPerspective(FL,Gm,(1920+2*MX,1080+2*MY),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        if soft: fl=cv2.GaussianBlur(fl,(0,0),soft*.8)
        c.drawImage(sk.Image.fromarray(fl,colorType=sk.kRGBA_8888_ColorType),-MX,-MY,sk.SamplingOptions(sk.FilterMode.kLinear))
        for X_,col in walls:
            Y_=(by-.5,by+5.); near=lambda z0,z1,co:c.drawPath(poly([pj(P,(X_,y_,z_))[:2] for y_,z_ in((Y_[1],z0),(Y_[1],z1),((by-.42),z1),((by-.42),z0))]),fill(co)); near(0,1.0,col); near(0,.13,'fff6e6'); near(.13,.145,mix(col,INK,.35)); c.drawPath(poly([pj(P,(X_,Y_[1],0))[:2],pj(P,(X_,(by-.42),0))[:2]],False),stroke(INK,16,.35)); c.drawPath(poly([pj(P,(X_,Y_[1],0))[:2],pj(P,(X_,(by-.42),0))[:2]],False),stroke(INK,5,.8))
        if extra: extra(c,t,P)
        F_=max([0]+[1-(t-k)/.32 for k in ks if 0<=t-k<.32]); n=num(t); O=[]
        for h,sg in(('L',-1),('R',1)):
            fy,z,pi=g.foot(h,t); fy+=.50*bool(sit); x=sg*wid; zz=z+(lift(h,t) if lift else 0.); O.append((fy,h,sg,x,zz,pi))
            # soft shadow
            a=[pj(P,(x+.10*zz+u*.085+.03,fy+v,0)) for u,v in((-1,-.10),(1,-.10),(1.05,.12),(.5,.22),(-.5,.22),(-1.05,.12))]; c.drawPath(spline([q[:2] for q in a]),fill('1c0f3c',.42*clamp(1-zz*2.2,.25,1),blur=8+70*zz))
        for fy,h,sg,x,zz,pi in sorted(O,key=lambda o:-o[0]): leg(c,P,L,x,fy,zz,pi,sg,h,by,t,n if (band and h=='R') else None,F_,sock,sit,pants,shoe,cam)
        if lockk: lockk(c,t,P,O)
        if hands: hands(c,t,P)
        if dark: c.drawRect(SCREEN,fill('1a0f45',dark))
    s.prop(draw,'screen'); return s
def leg(c,P,L,x,fy,z,pi,sg,h,by,t,n,F_,sock,sit,pants,shoe,cam):
    I=Ink(c,L,4.2); a=math.radians(pi); Q=lambda X,Y,Z:pj(P,(x+X,fy+Y*math.cos(a)-(Z)*math.sin(a),z+Z*math.cos(a)+Y*math.sin(a)+(0.06*math.sin(-a) if a<0 else 0)))
    px=lambda X,Y,Z:P[0,0]/Q(X,Y,Z)[2]                       # pixels per metre there
    tw=sg*.03;
    if sock: O=[(-.046,-.085),(-.056,-.03),(-.058,.05),(-.064,.12),(-.046,.185),(0,.205),(.046,.185),(.064,.12),(.058,.05),(.056,-.03),(.046,-.085),(0,-.10)]
    else: O=[(-.050,-.095),(-.060,-.04),(-.060,.05),(-.070,.13),(-.052,.205),(0,.232),(.052,.205),(.070,.13),(.060,.05),(.060,-.04),(.050,-.095),(0,-.115)]
    O=[(u+tw*v*6,v) for u,v in O]; sole=spline([Q(u*1.08,v*1.03,.012)[:2] for u,v in O]); top=spline([Q(u*.94,v*.95,.060 if v<.1 else .046)[:2] for u,v in O])
    if not sock: I.body(sole,'d7dcec',6); hull=sk.Path(top); I.body(top,shoe,20)
    else: I.body(sole,'e9a04b',10); I.body(top,'f6c96a',20)
    k=px(0,.05,.06)
    if sock:
        for v in(-.01,.04,.09): c.drawPath(spline([Q(u+tw*v*6,v+.012*math.cos(u*40),.064)[:2] for u in(-.052,-.02,.02,.052)],False),stroke('e0762f',k*.011,.9))
        tc=spline([Q(u+tw*.9,v,.05)[:2] for u,v in((-.050,.140),(0,.128),(.050,.140),(.040,.18),(0,.193),(-.040,.18))]); c.drawPath(tc,fill('e0762f',.92)); q=random.Random(3)
        for i in range(22): u,v=q.uniform(-.05,.05),q.uniform(-.06,.18); A=Q(u+tw*v*6,v,.064); c.drawPath(poly([A[:2],(A[0]+k*.006,A[1]-k*.008)],False),stroke('fff0c0',k*.0028,.7))
    else:
        c.drawPath(spline([Q(u+tw*.95,v,.05)[:2] for u,v in((-.056,.145),(-.03,.128),(0,.122),(.03,.128),(.056,.145))],False),stroke('9aa3c4',k*.006,.9)); tg=spline([Q(u+tw*v*6,v,.066)[:2] for u,v in((-.026,-.02),(.026,-.02),(.024,.112),(0,.120),(-.024,.112))]); I.outline(tg,2.); c.drawPath(tg,fill('eef1fb'))
        for i in range(4): v=.005+i*.028; A,B=Q(-.036+tw*v*6,v-.004,.070),Q(.036+tw*v*6,v+.008,.070); A2,B2=Q(.036+tw*v*6,v-.004,.070),Q(-.036+tw*v*6,v+.008,.070); [ (c.drawPath(poly([p[:2],q_[:2]],False),stroke(INK,k*.0155)),c.drawPath(poly([p[:2],q_[:2]],False),stroke('ffffff',k*.0095))) for p,q_ in((A,B),(A2,B2))]
        b0=Q(0,-.018,.078);
        for g in(-1,1): w=spline([b0[:2],(b0[0]+g*k*.052,b0[1]-k*.030),(b0[0]+g*k*.060,b0[1]+k*.006)],True,.2); c.drawPath(w,stroke(INK,k*.014)); c.drawPath(w,stroke('ffffff',k*.0075));
    # leg: hip - knee - ankle as spheres
    an=(x+0,fy-.045-.02*math.sin(a),z+.085+max(0,-math.sin(a))*.05)
    if sit: kn=(x*1.15,by+.28,.47+z*.3); hp=(x*1.05,by-.20,.54)
    else: lx=clamp((fy-by)*.5+.8*z,-.20,.25); kn=(x*1.0,by+lx-.05,.50+z*.5); hp=(x*.80,by-.24,.86)
    def ball(p,r): u,v,w=pj(P,p); return (u,v),r*P[0,0]/max(.16,w)
    pts=[]; rad=[]
    for (p,q,r0,r1,m) in((hp,kn,.088,.074,5),(kn,an,.074,.060,7)):
        for i in range(m+(q is an)): u=i/m; w=tuple(lerp(aa,bb,u) for aa,bb in zip(p,q)); b_,r_=ball(w,lerp(r0,r1,u)*(1.05 if q is an and u>.8 else 1)); pts.append(b_); rad.append(r_)
    pts=[p for p in pts]; L_=limb(pts,rad); I.body(L_,pants,26)
    kk=ball(kn,.07); r=kk[1]; c.drawPath(spline([(kk[0][0]-r*.62,kk[0][1]-r*.15),(kk[0][0]-r*.1,kk[0][1]+r*.18),(kk[0][0]+r*.55,kk[0][1]-r*.05)],False),stroke(INK,3.2,.35));
    A0,r0=ball(an,.062); c.drawPath(spline([(A0[0]-r0*.95,A0[1]-r0*.02),(A0[0],A0[1]+r0*.50*(-1)),(A0[0]+r0*.95,A0[1]-r0*.02)],False),stroke(mix(pants,'ffffff',.25),3.2,.8))
    if n is None: return
    # the band: a steel ring above the shoe with its window turned up to your eyes
    zc=.115; ring=lambda r_,Z,a0,a1,N=18:[pj(P,(an[0]+r_*math.sin(a_),an[1]+r_*math.cos(a_)*.95,an[2]+Z+.030))[:2] for a_ in np.linspace(math.radians(a0),math.radians(a1),N)]
    lo,hi=ring(.083,-.030,-180,180,26),ring(.080,.030,-180,180,26); pth=sk.Path(); pth.addPath(poly(lo)); up=poly(hi); u_=sk.Op(poly(lo),up,sk.PathOp.kUnion_PathOp) or up
    fr=poly(ring(.083,-.030,-100,100)+ring(.080,.030,100,-100)); xs=[p[0] for p in lo]; x0,x1=min(xs),max(xs)
    if F_>.01: glow(c,A0[0],A0[1]-r0*.7,r0*3.2,hue(n),.75*F_)
    I.outline(fr,5); c.drawPath(fr,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(x0,0),(x1,0)],[skc(v) for v in('7f8ab4','f8fbff','c3cde4','ffffff','8f9bc0')],[0,.24,.5,.74,1])))
    c.drawPath(spline(ring(.0835,-.018,-96,96),False),stroke('6a74a0',3,.8)); c.drawPath(spline(ring(.081,.020,-96,96),False),stroke('ffffff',3,.9))
    w=.058; V0=np.array(pj(P,(an[0]-w,an[1]+.082,an[2]+.064))[:2]); V1=np.array(pj(P,(an[0]+w,an[1]+.082,an[2]+.064))[:2]); V2=np.array(pj(P,(an[0]+w,an[1]+.100,an[2]-.008))[:2]); V3=np.array(pj(P,(an[0]-w,an[1]+.100,an[2]-.008))[:2])
    # the window: near side is the side of her body (bottom of the picture)
    up_=(V3+V2)/2-(V0+V1)/2; e=(V1-V0)/np.linalg.norm(V1-V0); d=np.array([e[1],-e[0]]); mid=(V0+V1+V2+V3)/4; HW=np.linalg.norm(V1-V0)/2; hgt=HW*1.06
    q4=[mid-e*HW+d*hgt*.5,mid+e*HW+d*hgt*.5,mid+e*HW-d*hgt*.5,mid-e*HW-d*hgt*.5]; wb=spline([mid+e*(u*HW*1.16)+d*(v*hgt*.66) for u,v in((-1,.9),(0,1),(1,.9),(1.04,0),(1,-.9),(0,-1),(-1,-.9),(-1.04,0))],True,.10); I.outline(wb,4); c.drawPath(wb,fill('5a648f')); wn=spline([mid+e*(u*HW*1.0)+d*(v*hgt*.50) for u,v in((-1,.9),(0,1),(1,.9),(1.02,0),(1,-.9),(0,-1),(-1,-.9),(-1.02,0))],True,.08); c.drawPath(wn,fill('120c30')); c.drawPath(wn,stroke(INK,3))
    col=hue(n); m=sk.Matrix(); m.setAll(float(e[0]),float(-d[0]),float(mid[0]),float(e[1]),float(-d[1]),float(mid[1]),0,0,1); c.save(); c.concat(m)
    if n<-1: c.restore(); return
    if n<0:   # asleep: no number, one thin green line that breathes
        uu=.55+.45*math.sin(t*3.2); glow(c,0,0,HW*.9,'5dff9a',.30*uu); c.drawPath(poly([(-HW*.62,0),(HW*.62,0)],False),stroke('5dff9a',max(3,hgt*.075),.5+.5*uu)); c.restore(); return
    glow(c,0,0,HW*1.1,col,.25+.5*F_); hh=hgt*.68; seg7(c,str(int(round(n))),0,0,hh,mix(col,'ffffff',.15+.6*F_)); c.drawPath(poly([(-HW*.8,-hgt*.44),(-HW*.45,-hgt*.44),(-HW*.72,hgt*.40),(-HW*.94,hgt*.40)]),fill('ffffff',.10)); c.restore()
def feesnd(s,ks,g=-3,beep_=1,foot=1):
    for i,k in enumerate(ks):
        if foot: s.sfx(k,'thump',g-5)
        if beep_: s.sfx(k+.01,'beep',g-3)
        s.sfx(k+.02,'coin_ding',g-4)
def minus(s,fn,ks,col='ff6f7f',size=92,layer='screen',one='-1'):
    """a small -1 that jumps off the band at every step. fn(t)=(x,y)"""
    def f(c,t):
        for i,k in enumerate(ks):
            u=(t-k)/.62
            if 0<u<1:
                x,y=fn(k); z=back(clamp(u/.25)); a=1-smooth((u-.6)/.4); c.save(); c.translate(x+34*(-1)**i*u,y-150*u**.7); c.scale(z,z); h=size*.5; w=size*.17
                for st_,cl in((w*2.1,INK),(w,col)): c.drawPath(poly([(-h*1.05,0),(-h*.35,0)],False),stroke(cl,st_,a)); c.drawPath(poly([(h*.05,-h*.62),(h*.42,-h),(h*.42,h)],False),stroke(cl,st_,a))
                c.restore()
    s.prop(f,layer)
def bob(s,hz=1.9,amp=1.,t0=0,t1=99):
    """the camera is her head while she walks"""
    o=s.camat
    def f(t):
        x,y,z,r=o(t); k=smooth((t-t0)/.25)*(1-smooth((t-t1)/.25))*amp; p=(t-t0)*hz*math.pi; return x+9*math.sin(p)*k,y+11*abs(math.cos(p))*k-5*k,z,r+.55*math.sin(p)*k
    s.camat=f; return s
def track(s,a,z=.8,zm=1.5,dx=0.,zm1=None,lag=.0,rot=0):
    """the camera walks beside her and keeps her at the same place in the picture"""
    n=max(2,int(s.dur*8));
    for i in range(n+1):
        t=s.dur*i/n; X=a.pos.at(max(0,t-lag)); x,y=s.project(X[0]+dx,X[1],X[2]+z); s.cam(0 if i==0 else s.dur*(i-1)/n+.001,x,y,lerp(zm,zm1 or zm,i/n),dur=0 if i==0 else s.dur/n,ease='lin',rot=rot)
    return s
def reuse(src):
    """the old shots of a section as functions, without putting them on the timeline"""
    return _reuse(src)

def fgon(s,a=None):
    """close-up in front of a plate that has a loose layer (the blanket): put the layer back behind her"""
    for suf in('_fg','_fg2','_fg3'):
        q=f'{W}/plates/{s.pname}{suf}.png'
        if os.path.exists(q): s.fg.append(load(q)); s.fgp.append((q,suf[1:]))
    for x in s.actors: x.layer=1
    return s
class Slide(Gait):
    """both feet stay under you and the floor runs by: fn(t) = metres"""
    def __init__(g,fn): Gait.__init__(g); g.fn=fn
    def body(g,t): return g.fn(t)
    def foot(g,h,t): return g.fn(t)+(.06 if h=='R' else -.05)+.012*math.sin(t*7+(h=='R')),0.,0.
def old(s,sec,name,dol=None,num=None,drop=()):
    """an old shot with the moving camera on top; num = number on her band; drop = numbers of its props to leave out"""
    reuse(f'{W}/old/{sec}.py')[name](s)
    if num is not None:
        for a in s.actors:
            if a.name=='tum': (a.do(-1,dur=.01,bndn=num) if not callable(num) else ydo(a,num))
    if dol: a,b=dol; s.dolly(0,*a); s.dolly(0,*b,dur=s.dur,ease='lin')
    return s
def noprop(s,*ix):
    """leave out the i-th drawn extra of an old shot"""
    for i in sorted(ix,reverse=True): del s.props[i]
    return s
# ------------------------------------------------------------- the old film's staging, without its random graphics
_NO=lambda *a,**k:None
def _feewalk(s,a,t0,n,per,val=1,snd=-3,**k): [(flashb(a,t0+per*i,.15),s.sfx(t0+per*i,'beep',snd-3),s.sfx(t0+per*i+.02,'coin_ding',snd-4)) for i in range(n)]
def _fee(s,a,t,*b,**k): s.sfx(t,'coin_ding',-5)
def clean(ns):
    """no rays, steam, flying bills, painted footprints"""
    ns.update(rays=lambda *a,**k:_NO,steam=_NO,shoeprint=_NO,gfx_bill_leaf=_NO,bigbill=_NO,feewalk=_feewalk,fee=_fee,speedl=_NO); return ns
@functools.lru_cache(None)
def _shots(path):
    import stage as ST; keep=list(ST.SHOTS); ST.SHOTS.clear(); ns={'__name__':'old','__file__':path}; exec(compile(open(path).read(),path,'exec'),ns); clean(ns); L=list(ST.SHOTS); ST.SHOTS.clear(); ST.SHOTS.extend(keep); return L
def _reuse(path): return {x['name']:x['fn'] for x in _shots(path)}
MOVES=(((-.30,0,-.05),(.18,0,.14)),((.25,-.06,0),(-.18,0,.10)),((-.15,-.10,.0),(.12,.05,.20)),((.30,0,.10),(-.10,0,-.12)))
def drift(s,i=0,k=1.):
    """a real camera move on a shot that has none"""
    if getattr(s,'_dol',0): return s
    cu=any(a.px is not None for a in s.actors); k*=.32 if cu else 1.; a,b=MOVES[i%4]; s.dolly(0,*[v*k for v in a]); s.dolly(0,*[v*k for v in b],dur=s.dur,ease='lin'); return s
def numb(s,V):
    """the number on her band, from the clock of the whole part: V(T)"""
    for a in s.actors:
        if a.name=='tum' and V(s.t0+.1)>=0: ydo(a,lambda t:int(V(s.t0+t)))
        elif a.name=='tum' and V(s.t0+.1)==-1: a.do(-9,dur=.001,bndn=-2); [f[1].__setitem__('bndn',-2) for f in a.flags if 'bndn' in f[1]]
        if a.name=='tesn': ydo(a,getattr(s,'tnum',lambda t:100)); a.do(-8,dur=.001,bndl=.04)
    return s
def dropf(s,*names): s.props=[p for p in s.props if p[1].__name__ not in names]; return s
def carry(sec,V=None,over={},skip=(),post={},still=()):
    """all shots of an old section: over = new ones in their place, skip = gone, post = a change after the old staging"""
    for i,x in enumerate(_shots(f'{W}/old/{sec}.py')):
        n=x['name']
        if n in skip or n[0]!=sec: continue   # an old file that imports another section brings that section's shots too
        def f(s,n=n,i=i,x=x):
            if n in over: over[n](s)
            else: x['fn'](s)
            if n in post: post[n](s)
            if V: numb(s,V)
            if n not in still and s.P is not None: drift(s,i+ord(sec))
        st=post.get(n+'@',x['start']); f._sec=sec; shot(n,st)(f)
def lilybed(s,c=(.45,1.35),emo='tired',z=(1.45,1.95)):
    """Lily in bed, coughing, seen from beside her"""
    s.flip=1; s.plate('morn_front',grade=dict(tint=(1.06,.95,1.0))); s.light(tint=(1.02,.97,.98)); D=s.dur; l=lily(s,(-1.5,2.55,.02),yaw=-4,emo=emo,look=(.1,-.1),order=1,shadow=0,legs=0); l.clipdn=-43; l.do(-1,dur=.01,pose='lap',hroll=6,blush=1); l.mcap=.7
    for k in [v+d for v in c for d in(0,.27)]: l.do(k,dur=.07,ease='out',lean=5,hpitch=10,emo='closed',mopen=.5,R=(-9,8,26,'fist',0)); l.do(k+.10,dur=.14,lean=0,hpitch=0,mopen=0); s.sfx(k,'breath',1); s.sfx(k,'thump',-9)
    a=s.project(-1.5,2.62,.95); s.cam(0,a[0],a[1],z[0]); s.cam(0,a[0],a[1],z[1],dur=D); s.dolly(0,.2,.08,-.1); s.dolly(0,0,0,0,dur=D); return l
def phonenum(s,v,plate,blur=12):
    """her phone in her own hand: the number of steps left"""
    s.plate(plate,blur=blur,fg=False); D=s.dur
    def p(c,t):
        c.save(); c.translate(960,560+14*math.sin(t*1.6)); c.rotate(-5+1.2*math.sin(t*1.3)); z=1.05+.05*t; c.scale(z,z); R(c,-250,-470,500,1000,64,'241c44',16); R(c,-222,-440,444,940,44,'120c30',3); R(c,-60,-424,120,24,12,'241c44',0); col=hue(v(t)); glow(c,0,-20,330,col,.35); c.drawCircle(0,-20,190,stroke(mix(col,'000000',.55),20)); c.drawPath(arc(0,-20,190,-90,330),stroke(col,20)); seg7(c,str(int(v(t))),0,-20,120,mix(col,'ffffff',.2))
        for sg in(-1,1): c.drawOval(sk.Rect.MakeLTRB(sg*34-20,250+sg*16,sg*34+20,320+sg*16),fill(col)); c.drawOval(sk.Rect.MakeLTRB(sg*34-14,328+sg*16,sg*34+14,356+sg*16),fill(col))
        c.drawPath(poly([(-210,-430),(-40,-430),(-190,500),(-210,500)]),fill('ffffff',.05)); c.restore(); bighand(c,s.getlight(t),700+4*math.sin(t*1.6),960+14*math.sin(t*1.6),19,-58,'grip','R')
    s.prop(p,'screen'); return s
