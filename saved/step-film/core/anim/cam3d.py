"""A camera that really moves. Every plate has a depth map; the picture is re-projected from a shifted camera.
The plane at the depth of the main person (zf) never moves in plate pixels, so drawn props stay put; everything nearer and farther slides."""
import os,math,functools
import numpy as np, cv2, skia as sk
cv2.setNumThreads(1); PW,PH=2304,1296; LW,LH=768,432; W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WALL=dict(oak_lkm=1.75,oak_lk=1.75,oak_lkl=1.75,gym_bl=8.2,gym_blw=8.2,gym_court=9.)
def dzfile(n): return next((f for f in(f'{W}/dz/{n}.dz.npz',f'{W}/plates/{n}.dz.npz') if os.path.exists(f)),None)
@functools.lru_cache(16)
def dzmap(name,key,P_):
    """1/depth of a plate layer at 768x432"""
    from scipy import ndimage as ni
    f=dzfile(name); P=np.array(P_).reshape(3,4); z=None
    if f:
        with np.load(f) as d: z=d[key].astype(np.float32) if key in d.files else None
    if z is None:
        if key!='z': return None
        C=-np.linalg.solve(P[:,:3],P[:,3]); v,u=np.mgrid[0:LH,0:LW]; q=np.stack([(u+.5)*3,(v+.5)*3,np.ones_like(u)],-1)@np.linalg.inv(P[:,:3]).T; k=np.where(q[...,2]<-1e-4,-C[2]/np.minimum(q[...,2],-1e-4),1e3)
        wall=WALL.get(name)
        if wall is not None: d_=np.where(np.abs(q[...,1])<1e-5,1e-5,q[...,1]); k2=(wall-C[1])/d_; k=np.minimum(k,np.where(k2>0,k2,1e3))
        z=np.clip(np.where(k>0,k,1e3),.3,16.).astype(np.float32)
    bad=z<=.02
    if bad.all(): return None
    if key=='z': z=np.where(bad,max(60.,float(z.max())),z)
    elif bad.any(): z=z[tuple(ni.distance_transform_edt(bad,return_distances=False,return_indices=True))]
    z=ni.minimum_filter(np.minimum(z,400.),size=5); return cv2.GaussianBlur(1/z.astype(np.float32),(0,0),1.)
@functools.lru_cache(10)
def platearr(path,blur):
    a=cv2.imread(path,cv2.IMREAD_UNCHANGED); a=cv2.cvtColor(a,cv2.COLOR_BGR2RGBA if a.shape[2]==3 else cv2.COLOR_BGRA2RGBA)
    if a.shape[1]!=PW: a=cv2.resize(a,(PW,PH),interpolation=cv2.INTER_CUBIC)
    if a[...,3].min()<255: a[...,:3]=(a[...,:3]*(a[...,3:].astype(np.float32)/255)+.5).astype(np.uint8)   # premultiplied
    if blur>.3: s=cv2.resize(a,(PW//2,PH//2),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),blur/2); a=cv2.resize(s,(PW,PH),interpolation=cv2.INTER_LINEAR)
    return a
_X,_Y=np.meshgrid((np.arange(LW,dtype=np.float32)+.5)*3,(np.arange(LH,dtype=np.float32)+.5)*3)
def intr(P):
    P=np.asarray(P,float)/np.linalg.norm(np.asarray(P,float)[2,:3]); r=P[2,:3]; cx,cy=P[0,:3]@r,P[1,:3]@r; return P,float(np.linalg.norm(P[0,:3]-cx*r)),float(cx),float(cy)
def shift(P,d,zf):
    """(A,b) : q' = A@(q+b) for a camera moved by d=(right,up,forward) metres, with the plane zf held still"""
    P,f,cx,cy=intr(P); dx,dy,dz=d; dz=min(dz,zf*.7); b=np.array([-f*dx-cx*dz,f*dy-cy*dz,-dz]); o=1+b[2]/zf; A=np.array([[o,0,-b[0]/zf],[0,o,-b[1]/zf],[0,0,1.]]); A[0,2]=-b[0]/zf; return P,A,b
def moveP(P,A,b): Q=P.copy(); Q[:,3]+=b; return A@Q
def warpmap(iz,A,b):
    x,y=_X,_Y; o=1+b[2]*iz; o=np.maximum(o,.15); dx=((A[0,0]*(x+b[0]*iz)+A[0,2]*o)/o-x).astype(np.float32); dy=((A[1,1]*(y+b[1]*iz)+A[1,2]*o)/o-y).astype(np.float32); mx,my=x.copy(),y.copy()
    for i in range(8):
        sx,sy=mx/3-.5,my/3-.5; k=1. if i<4 else .6
        ex=cv2.remap(dx,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ey=cv2.remap(dy,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); mx=mx+k*(x-ex-mx); my=my+k*(y-ey-my)
    up=lambda m:cv2.resize(cv2.GaussianBlur(m,(0,0),.7,borderType=cv2.BORDER_REFLECT_101),(PW,PH),interpolation=cv2.INTER_LINEAR)
    X0=cv2.resize(x,(PW,PH),interpolation=cv2.INTER_LINEAR); Y0=cv2.resize(y,(PW,PH),interpolation=cv2.INTER_LINEAR); ux,uy=up(mx-x)+_FX,up(my-y)+_FY; return ux,uy
_FX,_FY=np.meshgrid(np.arange(PW,dtype=np.float32),np.arange(PH,dtype=np.float32))
HW_,HH_=1152,648; _S=PW/HW_
_HX,_HY=np.meshgrid((np.arange(HW_,dtype=np.float32)+.5)*_S,(np.arange(HH_,dtype=np.float32)+.5)*_S)
@functools.lru_cache(6)
def dzlay(name,P_):
    """sharp inverse depth, the inverse depth of what lies behind, and where things stand in front of something"""
    from scipy import ndimage as ni
    iz=dzmap(name,'z',P_); z=cv2.medianBlur(iz,5); z=cv2.resize(z,(HW_,HH_),interpolation=cv2.INTER_LINEAR); lo=cv2.erode(z,np.ones((3,3),np.uint8)); hi=cv2.dilate(z,np.ones((3,3),np.uint8)); z=np.where(hi-lo>.05*hi+.01,np.where(z-lo>hi-z,hi,lo),z); z=cv2.dilate(z,np.ones((3,3),np.uint8))
    far=cv2.erode(z,np.ones((61,61),np.uint8)); far=cv2.GaussianBlur(far,(0,0),10); near=(z-far>.10*z+.02); return z,np.minimum(far,z),near
@functools.lru_cache(6)
def bgfill(path,name,P_,blur):
    """the plate with everything near removed near its edges: colours of the background pulled in"""
    a=platearr(path,blur); z,far,near=dzlay(name,P_); m=cv2.resize(cv2.dilate(near.astype(np.uint8),np.ones((9,9),np.uint8)),(576,324),interpolation=cv2.INTER_NEAREST); s=cv2.resize(a[...,:3],(576,324),interpolation=cv2.INTER_AREA); return cv2.inpaint(s,m,5,cv2.INPAINT_TELEA)
@functools.lru_cache(6)
def dzedge(name,P):
    z=dzlay(name,P)[0]; return cv2.dilate((cv2.dilate(z,np.ones((3,3),np.uint8))-cv2.erode(z,np.ones((3,3),np.uint8))>.07*z+.006).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),float(np.percentile(z,99.8))*1.03,float(z.min())*.97
_C=None
def _march():
    global _C
    if _C is None:
        import ctypes,os,subprocess; d=os.path.dirname(os.path.abspath(__file__)); so=d+'/relief.so'
        if not os.path.exists(so): subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',so,d+'/relief.c','-lm'],check=True)
        _C=ctypes.CDLL(so).march; f=np.ctypeslib.ndpointer(np.float32,flags='C'); D=ctypes.c_double; _C.argtypes=[f,f,ctypes.c_int,ctypes.c_int,D,np.ctypeslib.ndpointer(np.float64,flags='C'),ctypes.c_int,D,D,D,D,D,D,D,D,f,f,np.ctypeslib.ndpointer(np.uint8,flags='C')]; _C.restype=None
    return _C
def relief(name,P,A,b):
    """for every output pixel: which plate pixel is seen from the moved camera (first surface from near to far); holes get what lies behind"""
    z,far,_=dzlay(name,P); A=[[float(v) for v in r] for r in np.asarray(A)]; b=[float(v) for v in b]; edge,near,fr=dzedge(name,P)
    sh=lambda k:(lambda o:np.stack([np.array([_HX[0,0],_HX[0,-1]])*o/A[0][0]-A[0][2]*(o-0)/A[0][0]*0-b[0]*k,np.array([_HY[0,0],_HY[-1,0]])*o/A[1][1]-b[1]*k]))(1+b[2]*k)
    n=int(np.clip(np.abs(sh(near)-sh(fr)).max()/_S/1.3,8,90)); ks=np.linspace(near,fr,n); stp=(near-fr)/max(1,n-1); X=np.zeros(z.shape,np.float32); Y=np.zeros(z.shape,np.float32); ht=np.zeros(z.shape,np.uint8); _march()(np.ascontiguousarray(z,np.float32),edge,HW_,HH_,_S,ks.astype(np.float64),n,stp,A[0][0],A[0][2],A[1][1],A[1][2],b[0],b[1],b[2],X,Y,ht); hit=ht>0
    hole=~hit
    if hole.any():
        x,y=_HX,_HY
        for _ in range(4): k=cv2.remap(far,(x/_S-.5).astype(np.float32),(y/_S-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); o=np.maximum(.15,1+b[2]*k); x=(_HX*o-A[0][2]*o)/A[0][0]-b[0]*k; y=(_HY*o-A[1][2]*o)/A[1][1]-b[1]*k
        X=np.where(hole,x,X); Y=np.where(hole,y,Y)
    return X.astype(np.float32),Y.astype(np.float32),hole
def rough(name,P,A,b,rect):
    """how torn the picture gets (share of broken pixels) inside the visible rectangle: smears beside near things"""
    if A is None or np.abs(b).max()<1e-3: return 0.
    X,Y,_=relief(name,P,A,b); x0,y0,x1,y1=rect; a=slice(max(0,int(y0/_S)),int(y1/_S)); c=slice(max(0,int(x0/_S)),int(x1/_S)); X=X[a,c]; Y=Y[a,c]; return float((np.abs(np.diff(X,2,axis=1))>5).mean()+(np.abs(np.diff(Y,2,axis=0))>5).mean())
def warped(path,name,key,P,A,b,blur,flip=False):
    bl=round(blur,1); a=platearr(path,bl); Pk=tuple(np.asarray(P).ravel()); iz=dzmap(name,key,Pk) if A is not None else None
    if iz is not None and np.abs(b).max()>1e-3:
        if key=='z':
            X,Y,hole=relief(name,Pk,A,b); up=lambda m:cv2.resize(m,(PW,PH),interpolation=cv2.INTER_LINEAR); out=cv2.remap(a,up(X)-.5,up(Y)-.5,cv2.INTER_LINEAR if blur>1.5 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            if hole.mean()>2e-4:
                h=cv2.dilate(cv2.morphologyEx(hole.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((3,3),np.uint8)); ys,xs=np.where(h)
                if len(ys):
                    bg=bgfill(path,name,Pk,bl); small=cv2.remap(bg,X/4-.5,Y/4-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); w=up(cv2.GaussianBlur(h.astype(np.float32),(0,0),.8))[...,None]; out=out.copy(); out[...,:3]=(out[...,:3]*(1-w)+cv2.resize(small,(PW,PH),interpolation=cv2.INTER_LINEAR)*w).astype(np.uint8)
            a=out
        else: mx,my=warpmap(iz,A,b); a=cv2.remap(a,mx,my,cv2.INTER_LINEAR if blur>1.5 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return sk.Image.fromarray(a,colorType=sk.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)

def inside(name,P,A,b,rect):
    """do the edges of the visible rectangle (x0,y0,x1,y1 in plate pixels) still show real picture?"""
    iz=dzmap(name,'z',tuple(np.asarray(P).ravel())); x0,y0,x1,y1=rect; u=np.linspace(0,1,24,dtype=np.float32); qx=np.concatenate([x0+(x1-x0)*u,x0+(x1-x0)*u,0*u+x0,0*u+x1]).astype(np.float32)[None]; qy=np.concatenate([0*u+y0,0*u+y1,y0+(y1-y0)*u,y0+(y1-y0)*u]).astype(np.float32)[None]; x,y=qx,qy
    for _ in range(6): k=cv2.remap(iz,x/3-.5,y/3-.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); o=np.maximum(.15,1+b[2]*k); x=((qx*o-A[0,2]*o)/A[0,0]-b[0]*k).astype(np.float32); y=((qy*o-A[1,2]*o)/A[1,1]-b[1]*k).astype(np.float32)
    return float(np.mean((x<-4)|(x>PW+4)|(y<-4)|(y>PH+4)))<.02
