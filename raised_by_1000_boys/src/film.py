import sys,os,json,math,random,subprocess,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,skia
import rig
from rig import *
cv2.setNumThreads(1)
S='./work/'
W,H,FPS=1920,1080,24
TINT={'street':'#fff0e2','street_ok':'#fff0e2','street_truck':'#fff0e2','street_night':'#d0cdf2','street_morning':None,'street_dinner':'#f3d9ea','tree':'#fff0e2','tree_plain':'#c3c6f2','bunk':'#ffeeda','kitchen':'#fff0de','k1952':'#fff0de','home':'#fff0de','door':'#fff0de','bath':'#fff0de','castle':'#fff0e2','top':'#ffeade','hall':'#ffecd6','porch':'#e8dcee','porch_dusk':'#f0d6ea','yard':'#fff0e2'}
_bg={}
IMG='img'
def bg(n):
    if n not in _bg:
        if len(_bg)>5: _bg.pop(next(iter(_bg)))
        im=cv2.imread(S+f'bg/{IMG}/{n}.png'); z=np.load(S+f'bg/{IMG}/{n}.npy').astype(np.float32); m=json.load(open(S+f'bg/{IMG}/{n}.json'))
        _bg[n]=(im,z,m)
    return _bg[n]
class Cam:
    def __init__(s,m):
        s.W,s.H=m['W'],m['H']; s.f=s.W/2/math.tan(math.radians(m['fov'])/2); s.R=np.array(m['rot']); s.loc=np.array(m['loc'],float)
    def proj(s,p):
        v=s.R.T@(np.array(p,float)-s.loc); d=max(.05,-v[2]); return s.W/2+s.f*v[0]/d, s.H/2-s.f*v[1]/d, s.f/d, d
class C:  # character in a shot
    def __init__(s,n,X,Y,Z=0,h=None,walk=None,**k): s.n=n; s.X=X; s.Y=Y; s.Z=Z; s.h=h; s.k=k; s.walk=walk
    def ch(s): return s.n if isinstance(s.n,dict) else CH[s.n]
    def pos(s,t,dur):
        X,Y,Z=s.X,s.Y,s.Z
        if s.walk: 
            x1,y1=s.walk[0],s.walk[1]; T=s.walk[2] if len(s.walk)>2 else dur; t0=s.walk[3] if len(s.walk)>3 else 0; u=max(0,min(1,(t-t0)/T)); X=lerp(X,x1,u); Y=lerp(Y,y1,u)
        if callable(Z): Z=Z(t)
        return X,Y,Z
def kidh(c): 
    if c.h: return c.h
    if isinstance(c.n,dict): return 1.78 if c.n.get('old') else 1.36*height(c.n)/193
    return KH[c.n]
class Crowd:
    def __init__(s,pts,old=False,ex=('neutral',),L=('rest',),R=('rest',),act=None,yaw=None,seed=0,look=(0,0),back_=False,direct=False,talk=False,**k): s.__dict__.update(pts=pts,old=old,ex=ex,L=L,R=R,act=act,yaw=yaw,seed=seed,look=look,back_=back_,direct=direct,talk=talk,k=k)
def grid(x0,x1,y0,y1,nx,ny,jit=.25,seed=1,z=0,skip=None):
    r=random.Random(seed); o=[]
    for j in range(ny):
        for i in range(nx):
            x=lerp(x0,x1,(i+.5+(.5 if j%2 else 0)-.25)/nx)+r.uniform(-jit,jit); y=lerp(y0,y1,(j+.5)/ny)+r.uniform(-jit,jit)*.6
            if skip and skip(x,y): continue
            o.append((x,y,z(x,y) if callable(z) else z))
    return o
class Shot:
    def __init__(s,at,off,scene,chars=(),fr=None,mv='in',draw=(),pre=(),tr=None,amt=1.0,blur=None,tint=0,sky=None,post=(),occ=True,dim=0): s.__dict__.update(at=at,off=off,scene=scene,chars=list(chars),fr=fr,mv=mv,draw=draw,pre=pre,tr=tr,amt=amt,blur=blur,tint=tint,post=post,occ=occ,dim=dim)
KIND=dict(cu=(.66,.735),ms=(.98,.60),mf=(1.22,.53),fs=(1.55,.46),ecu=(.40,.735),head=(.55,.80))
def easing(u): return u*u*(3-2*u)
class Runner:
    def __init__(s,shot,dur,talkf,T0):
        s.sh=shot; s.dur=dur; s.talkf=talkf; s.T0=T0
        im,z,m=bg(shot.scene); s.cam=Cam(m); s.set=shot.scene.split('.')[0]; s.tint=TINT.get(s.set) if shot.tint==0 else shot.tint
        s.frame=np.zeros((H,W,4),np.uint8); s.surf=skia.Surface(s.frame,colorType=skia.kBGRA_8888_ColorType) 
        s.ox=s.oy=0
        if shot.fr and isinstance(shot.fr[0],(list,tuple)) and s.set not in('street_truck',) and not getattr(shot,'_rot',0):
            shot._rot=1; rt=s.cam.R[:2,0]; fw=-s.cam.R[:2,2]; rt=rt/np.hypot(*rt); fw=fw/np.hypot(*fw)
            if abs(fw[0])>.25:
                cs=[c for c in shot.chars if isinstance(c,C)]; mX=sum(c.X for c in cs)/len(cs); mY=sum(c.Y for c in cs)/len(cs)
                for c in cs: a,b_=c.X-mX,c.Y-mY; c.X=mX+rt[0]*a+fw[0]*b_; c.Y=mY+rt[1]*a+fw[1]*b_
        # framing in bg px: centre + zoom (out px per bg px)
        base=W/(m['W']*.93); cx,cy=m['W']/2,m['H']/2; zs=6.0
        if shot.fr:
            fr=shot.fr
            if isinstance(fr[0],(int,float)): cx,cy,zz=fr[0]*m['W'],fr[1]*m['H'],base*fr[2]; zs=fr[3] if len(fr)>3 else 6
            else:
                names=fr[0] if isinstance(fr[0],(list,tuple)) else [fr[0]]; k=KIND[fr[1]]; P=[]
                for nm in names:
                    c=nm if isinstance(nm,C) else shot.chars[nm] if isinstance(nm,int) else next(q for q in shot.chars if isinstance(q,C) and q.n==nm); X,Y,Z=c.pos(fr[2] if len(fr)>2 and fr[2] is not None else (0 if not c.walk else dur*.5),dur); x,y,sc,d=s.cam.proj((X,Y,Z)); hh=kidh(c)*sc
                    if c.k.get('leg')=='sit': y+=kidh(c)*sc*.12
                    P.append((x,y-hh*k[1],hh,d))
                cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P); hh=max(p[2] for p in P); zs=sum(p[3] for p in P)/len(P)
                fh=hh*k[0]
                if len(P)>1: sp=max(p[0] for p in P)-min(p[0] for p in P); fh=max(fh,(sp+hh*.62)*H/W)
                zz=H/fh; dxf=fr[3] if len(fr)>3 else 0; cx+=dxf*fh*W/H
        else: zz=base
        s.z0=max(zz,base)
        if shot.fr and not isinstance(shot.fr[0],(int,float)):
            hw,hh_=W/2/s.z0,H/2/s.z0; c2=min(max(cx,hw),m['W']-hw); d2=min(max(cy,hh_),m['H']-hh_); s.ox,s.oy=cx-c2,cy-d2; cx,cy=c2,d2
        s.cx,s.cy=cx,cy; s.base=base; s.zs=zs; s.m=m
        sig=max(0,(s.z0/base-1.12))*4.2; sig=min(sig,15) if shot.blur is None else shot.blur
        s.sig=sig
        k=im
        if sig>.4: sb=sig/s.z0; k=cv2.GaussianBlur(im,(0,0),max(.3,sb))
        if shot.dim: k=(k*(1-shot.dim)).astype(np.uint8)
        s.im=k; s.z=z; s.disp=cv2.resize(1/np.maximum(z,.4),(m['W']//4,m['H']//4),interpolation=cv2.INTER_AREA); s.disp=cv2.GaussianBlur(s.disp,(0,0),2)
        s.gx,s.gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
        s.sprites={}
    def camt(s,t):
        u=t/max(s.dur,.01); mv=s.sh.mv; a=s.sh.amt; z=1.0; dx=dy=0; sx=sy=0
        if callable(mv): return mv(t,u)
        for q in (mv or '').split('+'):
            if q=='in': z*=1+.055*a*u
            elif q=='out': z*=1+.07*a*(1-u)
            elif q=='push': z*=1+.28*a*easing(u)
            elif q=='pull': z*=1+.45*a*(1-easing(min(1,u*1.1)))
            elif q=='snap': z*=1+.16*a*back(min(1,t/.22))
            elif q=='l': dx=-.55*a*(u-.5)
            elif q=='r': dx=.55*a*(u-.5)
            elif q=='up': dy=.5*a*(u-.5)
            elif q=='down': dy=-.5*a*(u-.5)
            elif q=='tiltup': sy=-150*a*(1-easing(min(1,u*1.15)))*-1
            elif q=='shake': k=math.exp(-t*3.2)*16*a; sx+=math.sin(t*61)*k; sy+=math.cos(t*53)*k
            elif q=='rumble': sx+=math.sin(t*47)*4*a; sy+=math.cos(t*59)*4*a
            elif q=='hand': sx+=(math.sin(t*1.9)+math.sin(t*3.1)*.5)*7*a; sy+=(math.cos(t*1.6)+math.sin(t*2.7)*.5)*6*a
        return z,dx,dy,sx,sy
    def render(s,t):
        z,dx,dy,sx,sy=s.camt(t); Z=s.z0*z; m=s.m
        # clamp crop into bg
        hw,hh=W/2/Z,H/2/Z; cx=min(max(s.cx,hw),m['W']-hw); cy=min(max(s.cy,hh),m['H']-hh); cx+=sx/Z; cy+=sy/Z
        f=s.cam.f; k=1/s.zs
        A=np.array([[1/Z,0,cx-W/2/Z],[0,1/Z,cy-H/2/Z]],np.float32)
        if abs(dx)+abs(dy)>1e-4:
            g0=cv2.resize((s.gx/Z+A[0,2])/4,(W//4,H//4)).astype(np.float32); g1=cv2.resize((s.gy/Z+A[1,2])/4,(W//4,H//4)).astype(np.float32)
            if not hasattr(s,'dispd'): s.dispd=cv2.dilate(s.disp,np.ones((5,5),np.uint8))
            dd=cv2.remap(s.dispd,g0,g1,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            for _ in range(3): dd=cv2.remap(s.dispd,(g0+f*dx*(dd-k)/4).astype(np.float32),(g1-f*dy*(dd-k)/4).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            dd=cv2.resize(dd,(W,H))-k; mx=(s.gx/Z+A[0,2]+f*dx*dd).astype(np.float32); my=(s.gy/Z+A[1,2]-f*dy*dd).astype(np.float32)
            b=cv2.remap(s.im,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); mp=(mx,my)
        else:
            b=cv2.warpAffine(s.im,A,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101); mp=None
        s.frame[:,:,:3]=b; s.frame[:,:,3]=255
        def P(X,Y,ZZ=0):
            x,y,sc,d=s.cam.proj((X,Y,ZZ)); x-=f*dx*(1/d-k); y+=f*dy*(1/d-k); x-=s.ox; y-=s.oy; return (x-cx)*Z+W/2,(y-cy)*Z+H/2,sc*Z,d
        s.P=P; c=s.surf.getCanvas(); s.dz=None
        for fn in s.sh.pre: fn(c,t,s)
        items=[]
        for q in s.sh.chars:
            if isinstance(q,Crowd):
                for i,p in enumerate(q.pts): items.append((P(*p)[3],'cr',q,i))
            elif isinstance(q,C): 
                X,Y,ZZ=q.pos(t,s.dur); items.append((P(X,Y,ZZ)[3],'ch',q,0))
            else: # (X,Y,Z,fn) sprite in the world
                X,Y,ZZ=(q[0](t) if callable(q[0]) else q[0]),q[1],(q[2](t) if callable(q[2]) else q[2]); items.append((P(X,Y,ZZ)[3],'sp',q,(X,Y,ZZ)))
        items.sort(key=lambda a:-a[0])
        for d,kd,q,i in items:
            if kd=='ch':
                X,Y,ZZ=q.pos(t,s.dur); x,y,sc,_=P(X,Y,ZZ); ch=q.ch(); hu=height(ch); sc2=kidh(q)*sc/hu; k2=dict(q.k); shd=k2.pop('shadow',1); sid=k2.pop('sid',None); app=k2.pop('t0',None)
                tt=t
                if app is not None:
                    if t<app: continue
                    pop=back(min(1,(t-app)/.25)); k2['sy']=max(.05,pop)
                if x<-400*sc2 or x>W+400*sc2: continue
                gx,gy=P(X,Y,0 if shd==1 else (shd if shd else 0))[:2]
                if shd: 
                    r=48*sc2; c.drawOval(skia.Rect.MakeLTRB(gx-r,gy-r*.17+3*sc2,gx+r,gy+r*.2+3*sc2),skia.Paint(Color=col('#1e1030',.34),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(.5,4*sc2))))
                sp=k2.pop('sp',None) or (q.n if isinstance(q.n,str) else None); a,w=s.talkf(sp,s.T0+t)
                k2.setdefault('tint',s.tint); k2.setdefault('seed',hsh(str(q.n)[:9])*7)
                for z_ in('yaw','lean','tilt','tears','sweat','blush','alpha'):
                    if callable(k2.get(z_)): k2[z_]=k2[z_](t)
                draw(c,ch,t,x,y,sc2,talk=a,wide=w,**k2)
                if s.sh.occ and abs(s.oy)*Z<120: s.occl(d,(x-190*sc2,y-hu*1.35*sc2,x+190*sc2,y+14*sc2),b,mp,A)
            elif kd=='cr': s.crowd(c,q,i,t,P,b,mp,A)
            else:
                x,y,sc,_=P(*i); q[3](c,x,y,sc,t,s)
                if s.sh.occ and len(q)>4: s.occl(d,(x-q[4]*sc,y-q[4]*sc*1.5,x+q[4]*sc,y+q[4]*.1*sc),b,mp,A)
        for fn in s.sh.draw: fn(c,t,s)
        return s.frame
    def depth(s,mp,A):
        if s.dz is None:
            s.dz=cv2.remap(s.z,mp[0],mp[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) if mp else cv2.warpAffine(s.z,A,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
        return s.dz
    def occl(s,d,bb,b,mp,A,mg=.32):
        x0,y0,x1,y1=[int(v) for v in bb]; x0=max(0,x0);y0=max(0,y0);x1=min(W,x1);y1=min(H,y1)
        if x1-x0<2 or y1-y0<2: return
        dz=s.depth(mp,A)[y0:y1,x0:x1]; mk=(dz<d-mg)
        if not mk.any(): return
        a=cv2.blur(mk.astype(np.float32),(3,3))[...,None]; r=s.frame[y0:y1,x0:x1,:3]; r[:]=(r*(1-a)+b[y0:y1,x0:x1]*a).astype(np.uint8)
    def crowd(s,c,q,i,t,P,b,mp,A):
        p=q.pts[i]; x,y,sc,d=P(*p)
        if x<-120 or x>W+120: return
        r=random.Random(i*31+q.seed); ch=rand_boy(i+q.seed*50,q.old); hu=height(ch); s2=1.36*(hu/193 if not q.old else 1.3)*sc/hu
        yaw=r.uniform(-.5,.5) if q.yaw is None else (max(-.8,min(.8,(q.yaw[0]-p[0])/2.5)) if isinstance(q.yaw,tuple) else q.yaw)
        ex=q.ex[i%len(q.ex)]; L=q.L[(i*3)%len(q.L)]; R=q.R[(i*5)%len(q.R)]; off=r.random()*3
        a=0
        if q.talk: a,_=s.talkf('ALL',s.T0+t); a*=r.uniform(.6,1.1)
        dy=0; rot=math.sin(t*1.7+off*5)*1.5
        if q.act=='hop': u=(t*2.2+off)%1; dy=-26*4*u*(1-u)*s2
        elif q.act=='bounce': dy=-7*abs(math.sin(t*7+off*4))*s2
        elif q.act=='shake': x+=math.sin(t*50+off)*2*s2
        k2=dict(q.k)
        if q.direct or q.talk or k2.get('leg') in('run','walk'):
            if k2.get('vx'): v=k2.pop('vx'); x,y,sc,d=P(p[0]+v*t*(.85+.3*r.random()),p[1],p[2]); 
            if x<-200 or x>W+200: return
            draw(c,ch,t+off,x,y+dy,s2,yaw=yaw,L=L,R=R,ex=ex,talk=a,look=q.look,seed=i,tint=s.tint,back_=q.back_,**k2)
        else:
            if i not in s.sprites:
                m=s2*1.15*max(1,1/1); w,h=int(260*m)+4,int(330*m)+4; sf=skia.Surface(max(4,w),max(4,h)); cc=sf.getCanvas(); draw(cc,ch,off,w/2,h-14*m,m,yaw=yaw,L=L,R=R,ex=ex,look=q.look,seed=i,tint=s.tint,back_=q.back_,**k2); s.sprites[i]=(sf.makeImageSnapshot(),m,w,h)
            im,m,w,h=s.sprites[i]; c.save(); c.translate(x,y+dy); c.rotate(rot); c.scale(s2/m,s2/m); c.drawImage(im,-w/2,-(h-14*m),skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore()
        if s.sh.occ: s.occl(d,(x-90*s2,y-hu*1.3*s2,x+90*s2,y+8*s2),b,mp,A)
VIG=None
def finish(fr,t,dur,sh,first,last,prev=None):
    global VIG
    if VIG is None:
        yy,xx=np.mgrid[0:H,0:W]; r=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)); VIG=(255-np.clip((r-.75)*70,0,60)).astype(np.uint8); VIG=np.repeat(VIG[...,None],3,2)
    o=cv2.multiply(fr[:,:,:3],VIG,scale=1/255)
    for fn in sh.post: o=fn(o,t,dur)
    tr=sh.tr
    if tr=='flash' and t<.35: o=cv2.addWeighted(o,min(1,t/.35),np.full_like(o,255),1-min(1,t/.35),0)
    if tr=='fadein' and t<.7: o=(o*(t/.7)).astype(np.uint8)
    if tr=='x' and prev is not None and t<.8: u=easing(t/.8); o=cv2.addWeighted(o,u,prev,1-u,0)
    if tr=='xs' and prev is not None and t<2.2: u=easing(t/2.2); o=cv2.addWeighted(o,u,prev,1-u,0)
    if tr=='whip' and t<.17: 
        k=int(160*(1-t/.17))|1; o=cv2.blur(o,(k,1))
    return o
