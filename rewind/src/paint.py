"""Turn every photo texture into a hand-painted animation background texture (flat strokes, clean colour, no photo detail)."""
import cv2,os,glob,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1)
W=os.environ['VIDEO_WORK'];T=W+'/tex/';G=T+'gen/';O=T+'photo/';os.makedirs(O,exist_ok=True)
def kuwahara(x,r):
    """edge-keeping brush strokes: mean of the calmest of 4 quadrants"""
    x=x.astype('f4');k=2*r+1;p=cv2.copyMakeBorder(x,2*r,2*r,2*r,2*r,cv2.BORDER_WRAP);m=cv2.blur(p,(r+1,r+1));g=p.mean(2);v=cv2.blur(g*g,(r+1,r+1))-cv2.blur(g,(r+1,r+1))**2;h,w=x.shape[:2];best=None
    for dy in(-1,1):
        for dx in(-1,1):
            s=(slice(2*r+dy*(r//2+r%2),2*r+dy*(r//2+r%2)+h),slice(2*r+dx*(r//2+r%2),2*r+dx*(r//2+r%2)+w));a,b=m[s],v[s]
            if best is None:best,bv=a.copy(),b.copy()
            else:q=b<bv;best[q]=a[q];bv=np.minimum(b,bv)
    return best
def hsv(x,s,levels):
    h=cv2.cvtColor((x/255).clip(0,1).astype('f4'),cv2.COLOR_BGR2HSV);h[...,1]=(h[...,1]*s).clip(0,1);v=h[...,2];q=np.floor(v*levels)/levels;f=v*levels-np.floor(v*levels);h[...,2]=q+np.clip((f-.35)/.3,0,1)/levels;return cv2.cvtColor(h,cv2.COLOR_HSV2BGR)*255
def paint(x,r,s=1.2,lv=9,n=2,ink=0,co=1.):
    y=cv2.GaussianBlur(np.pad(x.astype('f4'),((16,16),(16,16),(0,0)),'wrap'),(0,0),max(.8,r*.28))[16:-16,16:-16];y=y.mean((0,1))*(1-co)+y*co
    for i in range(n):y=kuwahara(y,r)
    y=hsv(cv2.GaussianBlur(y,(0,0),.8),s,lv);y=cv2.GaussianBlur(y,(0,0),.7)
    if ink:g=cv2.GaussianBlur(y.mean(2),(0,0),1.2);e=np.hypot(cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1));y=y*(1-ink*np.clip((e-70)/140,0,1))[...,None]+np.array((52,30,34))*(ink*np.clip((e-70)/140,0,1))[...,None]
    return y.clip(0,255).astype('u1')
def one(j):
    f,r,s,lv,n,ink,co=j;b=os.path.basename(f)
    if not os.path.exists(O+b):shutil.copy(f,O+b)
    x=cv2.imread(O+b,-1);a=x[...,3:] if x.shape[2]==4 else None;y=paint(x[...,:3],r,s,lv,n,ink,co)
    if a is not None:y=np.dstack([y,a])
    cv2.imwrite(f,y,[cv2.IMWRITE_JPEG_QUALITY,95])
J=[(f,5,1.05,12,2,0,.42 if 'wood' in f else (.85 if 'brick' in f or 'tiles' in f else .55)) for f in glob.glob(T+'*.jpg')]+[(G+'flats.png',4,1.3,9,2,.7,1),(G+'shops.png',4,1.3,9,2,.7,1),(G+'office_city.png',5,1.5,10,2,.6,1),(G+'apt_cityn.png',5,1.3,9,2,.3,1),(G+'leafIn.png',5,1.2,6,2,0,.8)]+[(G+'leaf%s.png'%c,4,1.25,6,2,.45,1) for c in 'ABCOR']
if __name__=='__main__':
    list(ThreadPoolExecutor(2).map(one,J))
    for n in glob.glob(W+'/env/*.npy'):   # skies and reflections become painted too
        if n.endswith('_p.npy'):continue
        x=np.load(n).astype('f4');g=(x/(1+x)*255);y=paint(g,6,1.25 if 'puresky' in n else 1.3,11,3)/255.;y=y.clip(0,.97);np.save(n[:-4]+'_p.npy',(y/(1-y)).astype('f2'))
