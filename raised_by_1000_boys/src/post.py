import OpenEXR,numpy as np,cv2,json,sys,glob,os,math
S='./work/'
SK={}
def skyimg(k):
    if k not in SK: SK[k]=cv2.imread(S+f'bg/sky_{k}.png')[:,:,::-1].astype(np.float32)/255
    return SK[k]
def kind(n):
    s=n.split('.')[0]
    if s in('street_night','tree_plain','porch','home','k1952'): return 'night'
    if s=='street_morning': return 'morning'
    if s in('street_dinner','porch_dusk'): return 'dusk'
    return 'sunset'
def tm(x):   # soft filmic, keeps saturation
    x=np.maximum(x,0)*1.05; 
    y=x*(2.51*x*.62+.03)/(x*.62*(2.43*x*.62+.59)*1.0+.14+1e-6)*.62**0
    return y
def aces(x):
    x=np.maximum(x,0)*.62
    return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
def srgb(x): return np.where(x<.0031308,x*12.92,1.055*np.power(np.maximum(x,1e-6),1/2.4)-.055)
EXPO={'bunk':2.3,'kitchen':1.9,'door':1.9,'bath':1.8,'hall':1.9,'tree_plain':1.5}
WB={'bunk':(.86,1.0,1.28),'kitchen':(.90,1.0,1.2),'door':(.90,1.0,1.2),'bath':(.92,1,1.12),'hall':(.88,1,1.25),'home':(.95,1,1.1),'k1952':(.95,1,1.1)}
def proc(n,src='raw',out='img'):
    f=OpenEXR.File(S+f'bg/{src}/{n}.exr'); ch={}
    for p in f.parts:
        for k,c in p.channels.items(): ch[k]=c.pixels
    c=ch['ViewLayer.Combined'].astype(np.float32); z=ch['ViewLayer.Depth.Z'].astype(np.float32)
    m=json.load(open(S+f'bg/{src}/{n}.json')); H,W=z.shape
    a=np.clip(c[...,3:4],0,1); rgb=c[...,:3]*EXPO.get(n.split('.')[0],1.0)*np.array(WB.get(n.split('.')[0],(1,1,1)),np.float32)
    img=srgb(aces(rgb/np.maximum(a,1e-3)))
    fx=W/2/math.tan(math.radians(m['fov'])/2)
    u,v=np.meshgrid(np.arange(W)-W/2+.5,-(np.arange(H)-H/2+.5)); d=np.stack([u/fx,v/fx,-np.ones_like(u)],-1); d=d@np.array(m['rot']).T
    az=np.degrees(np.arctan2(d[...,0],d[...,1])); el=np.degrees(np.arctan2(d[...,2],np.hypot(d[...,0],d[...,1])))
    sk=skyimg(kind(n)); sx=(sk.shape[1]/2+az/360*sk.shape[1]).astype(np.float32); sy=(sk.shape[0]*(1-(el+10)/90)).astype(np.float32)
    s=cv2.remap(sk,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    z=np.minimum(z,400)
    k=kind(n); haze={'sunset':(1.0,.72,.62),'night':(.30,.36,.72),'morning':(.86,.93,.96),'dusk':(.72,.45,.62)}[k]
    if n.split('.')[0] not in('bunk','kitchen','k1952','home','door','bath','hall'):
        hz=(1-np.exp(-np.maximum(z-14,0)/150))[...,None]*.75; img=img*(1-hz)+np.array(haze,np.float32)*hz
    img=img*a+s*(1-a)
    # bloom
    g=np.maximum(img-.82,0)*3; b=cv2.GaussianBlur(cv2.resize(g,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),W/4/60)
    img=1-(1-np.clip(img,0,1))*(1-np.clip(cv2.resize(b,(W,H)),0,1)*.55)
    l=img.mean(-1,keepdims=True); img=np.clip(l+(img-l)*1.18,0,1)
    os.makedirs(S+f'bg/{out}',exist_ok=True)
    cv2.imwrite(S+f'bg/{out}/{n}.png',(img[:,:,::-1]*255+.5).astype(np.uint8)); np.save(S+f'bg/{out}/{n}.npy',cv2.resize(z,(W,H)).astype(np.float16))
    m.update(W=W,H=H); json.dump(m,open(S+f'bg/{out}/{n}.json','w'))
if __name__=='__main__':
    src,out=sys.argv[1:3]
    for f in sorted(glob.glob(S+f'bg/{src}/*.exr')):
        n=os.path.basename(f)[:-4]
        if os.path.exists(S+f'bg/{out}/{n}.png') and os.path.getmtime(S+f'bg/{out}/{n}.png')>os.path.getmtime(f): continue
        try: proc(n,src,out); print(n,flush=True)
        except Exception as e: print('ERR',n,e)
