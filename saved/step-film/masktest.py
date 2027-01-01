"""picture + its mask of one frame, side by side check: masktest.py SHOT SEC ... -> build/t.jpg"""
import sys; sys.path.insert(0,'anim'); import matte,stage,numpy as np,skia as sk,cv2
ds=stage.load_shots(); R=[]
for n,t in zip(sys.argv[1::2],sys.argv[2::2]):
    d=[x for x in ds if x['name']==n][0]; t=float(t); s=stage.Shot(d,d['f0']/24,d['f1']/24); s.nmid=0
    for j in(-10,-5): s.frame(sk.Surface(8,8).getCanvas(),0)
    A=sk.Surface(1920,1080); s.frame(A.getCanvas(),t); M=sk.Surface(960,540); E=sk.Surface(960,540); M.getCanvas().clear(0); E.getCanvas().clear(0); matte.frame(s,M.getCanvas(),E.getCanvas(),t)
    a=cv2.cvtColor(cv2.resize(A.toarray(colorType=sk.kRGBA_8888_ColorType)[...,:3],(960,540),interpolation=3),4); m=M.toarray(colorType=sk.kRGBA_8888_ColorType)[...,3]
    a[m<20]=(a[m<20]*.35).astype('u1'); R.append(a)
if len(R)%2: R.append(R[0]*0)
cv2.imwrite('build/t.jpg',np.vstack([np.hstack(R[k:k+2]) for k in range(0,len(R),2)]))
