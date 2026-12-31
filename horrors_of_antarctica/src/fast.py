import eng, numpy as np, cv2, skia, functools
from eng import *
def _np(im): return im.toarray(colorType=skia.kRGBA_8888_ColorType)
@functools.lru_cache(None)
def vigF(k):
    a=np.array(vig0(k).toarray(colorType=skia.kRGBA_8888_ColorType)); r=np.zeros((H,W,4),np.uint8); r[...,3]=cv2.resize(a[...,3],(W,H),interpolation=cv2.INTER_LINEAR); return rgbaimg(r)
vig0=eng.vig
def vignette(c,k=.75): c.drawImage(vigF(k),0,0)
@functools.lru_cache(12)
def fogF(seed,h):
    a=_np(fogtex0(seed)); al=cv2.resize(a[...,3],(2600,int(h)),interpolation=cv2.INTER_LINEAR); r=np.empty((int(h),2600,4),np.uint8); r[...,0]=205; r[...,1]=214; r[...,2]=224; r[...,3]=al; return rgbaimg(r)
fogtex0=eng.fogtex
def fog(c,T,alpha=.3,y=520,h=640,sp=34,seed=1):
    im=fogF(seed,h); w=2600; off=(T*sp)%w; p=skia.Paint(Alphaf=alpha)
    for k in (-1,0,1):
        x=round(k*w+off-300)
        if x<W and x+w>0: c.drawImage(im,x,round(y),skia.SamplingOptions(),p)
photo0=eng.photo
@functools.lru_cache(6)
def photo(name,g=None,crop=None,maxw=2300):
    im,bg,w,h=photo0(name,g,crop,maxw); b=cv2.resize(_np(bg),(W,H),interpolation=cv2.INTER_LINEAR); b[...,3]=255
    a=skia.Image.fromarray(np.ascontiguousarray(b),colorType=skia.kRGBA_8888_ColorType)
    return im,a,w,h
def sc_video(c,t,d,sh,X):
    card=not sh.get('full',True); w,h=(1560,878) if card else (W,H)
    if card: return sv0(c,t,d,sh,X)
    if 'r' not in X: X['r']=Reader(sh['src'],sh.get('ss',1.),d,w,h,sh.get('sp',1.),sh.get('g'))
    r=X['r']; b=r.p.stdout.read(r.n)
    if len(b)==r.n: r.last=np.frombuffer(b,np.uint8).reshape(h,w,4)
    if r.last is None: return
    q=t/d; z=(1+.06*q)*(1+.045*(1-eo(t/.28)))
    if sh.get('punch') is not None and t>sh['punch']: z*=1+.12*eo((t-sh['punch'])/.35)
    z*=1.02*sh.get('zoom',1); sx=-z if sh.get('flip') else z
    M=np.float32([[sx,0,W/2-sx*(W/2)],[0,z,H/2-z*H/2]])
    c.drawImage(rgbaimg(cv2.warpAffine(r.last,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)),0,0); vignette(c,.8)
sv0=eng.sc_video
eng.vignette=vignette; eng.fog=fog; eng.photo=photo; eng.sc_video=sc_video; eng.SC['video']=sc_video
