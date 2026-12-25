"""CC0 PolyHaven photos -> window interiors, skylines, foliage cards, environment maps (tex/gen, env)"""
import cv2,os,numpy as np,random
W=os.environ['VIDEO_WORK'];G=W+'/tex/gen/';os.makedirs(G,exist_ok=True);os.makedirs(W+'/env',exist_ok=True);H=lambda n:np.nan_to_num(cv2.imread(f'{W}/hdr/{n}.hdr',-1)).clip(0,200)
def tone(x,k=.55,p=60):y=x/(np.percentile(x.max(2),p)+1e-6)*k;return (np.clip(y*(1+y/6)/(1+y),0,1)**(1/2.2)*255).astype('u1')
def persp(x,yaw,pitch,fov,w,h):
    u,v=np.meshgrid((np.arange(w)+.5)/w*2-1,1-(np.arange(h)+.5)/h*2);t=np.tan(np.radians(fov)/2);d=np.stack([u*t,v*t*h/w,np.ones_like(u)],2);d/=np.linalg.norm(d,axis=2,keepdims=True)
    p=np.radians(pitch);y=d[...,1]*np.cos(p)+d[...,2]*np.sin(p);z=d[...,2]*np.cos(p)-d[...,1]*np.sin(p);lon=np.arctan2(d[...,0],z)+np.radians(yaw);lat=np.arcsin(y.clip(-1,1));HH,WW=x.shape[:2]
    return cv2.remap(x,((lon/(2*np.pi)+.5)%1*WW).astype('f4'),((.5-lat/np.pi)*HH).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
# flats: 4x2 cells of 256x416 ; shops: 3x2 cells 512x448
fl=[('hotel_room',-40,0,55),('lythwood_room',-20,-2,60),('combination_room',150,2,55),('reading_room',130,0,60),('small_empty_house',60,4,55),('lythwood_room',-120,0,55),('hotel_room',100,4,60),('reading_room',-150,4,55)]
sh=[('comfy_cafe',-60,-2,75),('decor_shop',10,-4,75),('witsand_woolshop',-70,4,75),('gear_store',60,0,75),('warm_restaurant_night',0,0,75),('comfy_cafe',40,-2,75)]
def curtain(im,s):
    r=random.Random(s);h,w=im.shape[:2];c=np.array(r.choice([(200,215,225),(150,165,185),(120,130,140),(205,205,200)]),float);o=im.astype(float);q=r.choice([.0,.16,.24,.3])
    xs=np.arange(w)/w;f=.72+.28*np.sin(xs*2*np.pi*22+s);m=((xs<q)|(xs>1-q))[None,:,None]*.93;o=o*(1-m)+c*f[None,:,None]*m
    if r.random()<.45:b=int(h*r.uniform(.15,.5));sl=.8+.2*(np.arange(b)%12>2);o[:b]=o[:b]*.1+.9*np.array((205,215,222))*sl[:,None,None]*.85
    return o.clip(0,255).astype('u1')
A=[curtain(tone(persp(H(n),y,p,f,256,416)),i) for i,(n,y,p,f) in enumerate(fl)];cv2.imwrite(G+'flats.png',np.vstack([np.hstack(A[:4]),np.hstack(A[4:])]))
A=[tone(persp(H(n),y,p,f,512,448),.7) for n,y,p,f in sh];cv2.imwrite(G+'shops.png',np.vstack([np.hstack(A[:3]),np.hstack(A[3:])]))
def band(n,y0,y1,lo,hi,w,h,k):
    x=H(n);HH,WW=x.shape[:2];u,v=np.meshgrid(np.linspace(y0,y1,w),np.linspace(hi,lo,h));return tone(cv2.remap(x,((u/360+.5)%1*WW).astype('f4'),((.5-v/180)*HH).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP),k)
cv2.imwrite(G+'office_city.png',band('sunset_jhbcentral.4k',-75,75,-11,21,3072,656,.8))
x=band('shanghai_bund.4k',42,64,-1.5,13.5,1536,1152,.35);cv2.imwrite(G+'apt_cityn.png',x)
# foliage: real leaf scans scattered into a cluster card
def leaf(d,a,box):x,y,w,h=box;D=cv2.imread(d);M=cv2.imread(a,0);k=D.shape[0]/320;q=lambda I:I[int(y*k):int((y+h)*k),int(x*k):int((x+w)*k)];return q(D),q(M)
sd,sa,idd,ia=[W+'/leaf/'+n for n in('shrub_01__Diffuse.png','shrub_01__Alpha.png','island_tree_01__leaves_diff.png','island_tree_01__leaves_alpha.png')]
L=[leaf(sd,sa,b) for b in((140,1,60,110),(65,128,64,118),(226,124,54,86),(6,186,74,110))]+[leaf(idd,ia,b) for b in((52,5,56,122),(68,183,48,130))]
def cluster(name,seed,fn,n=170,S=512):
    r=random.Random(seed);o=np.zeros((S,S,4),'f4')
    for i in range(n):
        D,M=r.choice(L);z=r.uniform(58,92)/max(D.shape[:2]);D=cv2.resize(D,None,fx=z,fy=z,interpolation=cv2.INTER_AREA).astype('f4');M=cv2.resize(M,(D.shape[1],D.shape[0]),interpolation=cv2.INTER_AREA).astype('f4')/255
        rr=S*.43*r.random()**.55;t=r.uniform(0,6.28);cx,cy=S/2+rr*np.cos(t),S/2+rr*np.sin(t);R=cv2.getRotationMatrix2D((D.shape[1]/2,D.shape[0]/2),-np.degrees(t)-90+r.uniform(-60,60),1);R[:,2]+=[cx-D.shape[1]/2,cy-D.shape[0]/2]
        D=cv2.warpAffine(D,R,(S,S));M=cv2.warpAffine(M,R,(S,S));M=(M>.5)*1.;s=.45+.6*i/n;c=fn(D,r)*s;o[...,:3]=o[...,:3]*(1-M[...,None])+c*M[...,None];o[...,3]=np.maximum(o[...,3],M)
    m=o[...,3]>.5;bg=o[...,:3][m].mean(0);o[...,:3][~m]=bg;o[...,3]*=255;cv2.imwrite(G+name,o.clip(0,255).astype('u1'));return o
tn=lambda b,g,r0:(lambda D,r:(D.mean(2,keepdims=True)*np.array([b,g,r0])*r.uniform(.8,1.15)*.5+D*np.array([b,g,r0])*.5))
for i,(n,c) in enumerate(dict(leafA=(.75,1.05,.85),leafB=(.7,1.12,1.0),leafC=(.72,.95,.72),leafO=(.35,1.0,1.75),leafR=(.38,.7,1.65)).items()):cluster(n+'.png',i,tn(*c))
o=cluster('leafIn.png',9,tn(.75,1.0,.85),n=700);cv2.imwrite(G+'leafIn.png',(o[100:412,100:412,:3]*.8).clip(0,255).astype('u1'))
# environments: 1024x512 half float, mean luminance 1
for n in('kloofendal_48d_partly_cloudy_puresky','syferfontein_0d_clear_puresky','wide_street_01','cobblestone_street_night','shanghai_bund','konigsallee','sunset_jhbcentral','warm_restaurant_night','lythwood_room','leadenhall_market'):
    x=cv2.resize(H(n),(1024,512),interpolation=cv2.INTER_AREA)[...,::-1];x=x/x.mean(axis=2)[180:300].mean();np.save(f'{W}/env/{n}.npy',np.minimum(x,30).astype('f2'))
