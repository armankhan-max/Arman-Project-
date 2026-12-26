"""EXR -> denoised + graded plate (1080p+margin) and depth. python plates.py EXRDIR OUTDIR [i n]"""
import sys,glob,os,shutil,numpy as np,cv2,OpenEXR,pyoidn
PW,PH=2112,1188
EXPO={'bed_night':1.75,'bed_old':1.45,'boat_in':1.7,'boat_open':1.7,'boat_ext':1.55,'ward':1.7,'nan_day':1.35,'kit_day':1.35,'kit_eve':1.3,'bakery':1.1,'st_night':1.5,'library':1.25,'clinic':1.25,'city':1.35,'lab':.95,'bath':1.0,'fish':1.0,'earth':1.1}
def grade(c,ex):
    c=np.clip(c,0,None)*ex;l=c.max(-1,keepdims=True)
    # bloom
    b=np.clip(c-1.0,0,4);b=cv2.GaussianBlur(cv2.resize(b,(PW//4,PH//4),interpolation=cv2.INTER_AREA),(0,0),9);b=b+cv2.GaussianBlur(b,(0,0),26)*.8;c=c+cv2.resize(b,(c.shape[1],c.shape[0]))*.28
    y=c*(1+c/12)/(1+c*.62);y=np.clip(y,0,1)**(1/2.2)
    g=(y@np.array([.3,.59,.11],'f4'))[...,None];y=g+(y-g)*1.16;y=y+(1-y)*np.array([.030,.012,.052],'f4')*(1-g)**3
    return np.clip(y,0,1)
def do(f,out):
    n=os.path.basename(f)[:-4]
    with OpenEXR.File(f) as x:
        ch=x.channels();p=lambda k:ch['ViewLayer.'+k].pixels
        col=np.ascontiguousarray(p('Combined')[...,:3]).astype('f4');alb=np.ascontiguousarray(p('Denoising Albedo')[...,:3]).astype('f4')
        nor=np.stack([p('Denoising Normal.'+a) for a in 'XYZ'],-1).astype('f4');z=p('Depth.Z').astype('f4').copy()
    col=pyoidn.denoise(np.nan_to_num(col),np.clip(alb,0,1),np.ascontiguousarray(nor),hdr=True)
    z=np.clip(z,.05,400);col=cv2.resize(np.array(col),(PW,PH),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,(PW,PH),interpolation=cv2.INTER_NEAREST)
    y=grade(col,EXPO.get(n.split('.')[0],1.15));cv2.imwrite(f'{out}/{n}.png',(y[...,::-1]*255+.5).astype('u1'))
    np.save(f'{out}/{n}.npy',z.astype('f2'));shutil.copy(f[:-4]+'.json',f'{out}/{n}.json');print(n,flush=True)
if __name__=='__main__':
    src,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
    for f in sorted(glob.glob(src+'/*.exr')):
        n=os.path.basename(f)[:-4]
        if os.path.exists(f'{out}/{n}.json') and os.path.getmtime(f'{out}/{n}.json')>os.path.getmtime(f):continue
        try:do(f,out)
        except Exception as e:print('skip',n,e)
