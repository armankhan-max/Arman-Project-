"""Compositor: 2.5D parallax camera over the 3D plates + depth-occluded 2D actors."""
import os,json,functools,random,numpy as np,cv2,skia as sk
from math import sin,cos,pi,exp,hypot
import rig
from rig import hx,P,INK
W=os.environ['VIDEO_WORK'];PD=os.environ.get('PLATES',W+'/plates');PW,PH,OWD,OHT=2112,1188,1920,1080
cv2.setNumThreads(1)
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def back(x):x=min(1,max(0,x))-1;return 1+2.2*x*x*x+1.2*x*x
@functools.lru_cache(5)
def plate(n):
    im=cv2.imread(f'{PD}/{n}.png');z=np.load(f'{PD}/{n}.npy').astype('f4');m=json.load(open(f'{PD}/{n}.json'))
    ze=cv2.erode(z,np.ones((5,5)));inv=cv2.blur(1/ze,(3,3))
    sm=cv2.resize(inv,(PW//4,PH//4),interpolation=cv2.INTER_AREA)
    return im,z,sm,np.array(m['loc']),np.array(m['R']),m['f']
@functools.lru_cache(8)
def plate_dof(n,fz,amt):
    im,z,*_=plate(n)
    if amt<=0:return im
    b1=cv2.GaussianBlur(im,(0,0),2.2*amt);b2=cv2.GaussianBlur(im,(0,0),5.5*amt);coc=np.clip(np.abs(1/np.maximum(z,.3)-1/fz)*fz*1.7-.22,0,1.3)
    coc=cv2.GaussianBlur(coc,(0,0),3)[...,None];o=im.astype('f4');a=np.clip(coc/.6,0,1);o=o*(1-a)+b1*a;a=np.clip((coc-.6)/.7,0,1);o=o*(1-a)+b2*a
    return np.clip(o,0,255).astype('u1')
_gx,_gy=np.meshgrid((np.arange(OWD//4,dtype='f4')*4+1.5),(np.arange(OHT//4,dtype='f4')*4+1.5))
class Cam:
    """tx,ty,tz metres of camera move; zoom about (cx,cy) screen fraction; roll deg"""
    def __init__(s,n,tx=0,ty=0,tz=0,zoom=1.0,cx=.5,cy=.5,shx=0,shy=0):
        s.n=n;s.im,s.z,s.inv,s.loc,s.R,f=plate(n);s.f=f*OWD*1.0;s.t=(tx,ty,tz);s.zoom=zoom;s.cx,s.cy=cx*OWD,cy*OHT;s.sh=(shx,shy);s.fp=f*PW
    def project(s,p):
        v=s.R@(np.array(p,float)-s.loc);x,y,d=v[0]-s.t[0],v[1]-s.t[1],-v[2]-s.t[2];d=max(d,.05);k=s.fp/d*(OWD/PW)*(PW/OWD)
        X=OWD/2+x*k;Y=OHT/2-y*k;return (s.cx+(X-s.cx)*s.zoom+s.sh[0],s.cy+(Y-s.cy)*s.zoom+s.sh[1],k*s.zoom,-v[2])
    def maps(s):
        x=(_gx-s.sh[0]-s.cx)/s.zoom+s.cx;y=(_gy-s.sh[1]-s.cy)/s.zoom+s.cy
        dx,dy=x-OWD/2,y-OHT/2
        # inverse depth sampled at the (approximate) source location
        u=cv2.remap(s.inv,((dx+PW/2)/4-.5).astype('f4'),((dy+PH/2)/4-.5).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sx=dx*(1-s.t[2]*u)+s.fp*s.t[0]*u+PW/2;sy=dy*(1-s.t[2]*u)-s.fp*s.t[1]*u+PH/2
        s.mx=cv2.resize(sx.astype('f4'),(OWD,OHT),interpolation=cv2.INTER_LINEAR);s.my=cv2.resize(sy.astype('f4'),(OWD,OHT),interpolation=cv2.INTER_LINEAR)
    def bg(s,fz,amt):
        s.maps();return cv2.remap(plate_dof(s.n,round(fz,1),amt),s.mx,s.my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    def mask(s,x0,y0,x1,y1,d):
        x0,y0=max(0,int(x0)),max(0,int(y0));x1,y1=min(OWD,int(x1)),min(OHT,int(y1))
        if x1-x0<4 or y1-y0<4:return None
        zz=cv2.remap(s.z,s.mx[y0:y1,x0:x1],s.my[y0:y1,x0:x1],cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE);m=(zz>d-.07)
        if m.mean()>.9985:return None
        return x0,y0,cv2.GaussianBlur(m.astype('u1')*255,(3,3),0)
# lighting of actors per set: multiply rgb, warm-side colour/alpha, shadow-side colour/alpha, light from left?
LT={'bed_night':((.60,.60,.94),('ffb468',.34),('1a1258',.42),0),'bed_old':((.86,.78,.86),('ffc070',.34),('2a1a5a',.36),0),'ward':((.62,.63,.98),('a8b8ff',.30),('1a1258',.40),1),'kit_eve':((.90,.80,.90),('ffbd6a',.30),('3a1a5a',.30),1),
'boat_in':((.80,.64,.76),('ffa850',.36),('1a0e3a',.45),0),'boat_open':((.80,.64,.76),('ffa850',.36),('1a0e3a',.45),0),'boat_ext':((.58,.60,.96),('ffa850',.28),('100c40',.42),0),'st_night':((.62,.62,.98),('ffb868',.28),('141050',.40),0),
'bakery':((1,.92,.86),('ffb050',.30),('5a1a3a',.26),0),'nan_day':((.98,.92,.94),('fff0c0',.26),('4a1a5a',.26),1),'library':((.96,.88,.88),('ffd080',.25),('3a1a4a',.28),1),'city':((.6,.6,.95),('a8b8ff',.3),('141050',.4),1),
'dr_door':((.86,.80,1.0),('ffc8f0',.34),('3a1a9a',.34),1),'dr_sea':((.86,.80,1.0),('ffc8f0',.34),('3a1a9a',.34),1),'dr_spoon':((.9,.84,1.0),('ffd8f0',.34),('3a1a9a',.3),1),'dr_gold':((1,.90,.86),('fff0b0',.42),('a03a6a',.30),1),'beach':((1,.90,.84),('fff0b0',.42),('8a3a6a',.32),1),'earth':((.8,.8,1),('ffffff',.3),('141050',.4),1)}
DAYL=((1.0,.985,.985),('fff4cc',.24),('4a2a7a',.20),1)
def fromnp(bgr):
    a=cv2.cvtColor(bgr,cv2.COLOR_BGR2BGRA);return sk.Image.fromarray(a,colorType=sk.ColorType.kBGRA_8888_ColorType,copy=True)
def actor(cv,cam,setn,a,t,talk):
    """a: dict(who,x,y,z0,d,pose,...)"""
    x,y,k,d=cam.project((a['x'],a['y'],a.get('z0',0)));K=k/100*a.get('s',1);who=a['who'];baby=rig.CAST[who].get('baby');hh=((116 if a.get('hat') else 100) if baby else 205)*K;ww=(75 if baby else 290 if a.get('hold')=='torch' else 130)*K;rig.OW=2.7*min(1,(4.4/max(K,.1))**.42)
    if a.get('rot'):ww=hh=max(ww,hh)*1.1
    box=(x-ww,y-hh,x+ww,y+(hh*.5 if a.get('rot') or a.get('pose') in('foot','lie','sleep') else 14*K))
    if a.get('rot'):box=(x-ww,y-hh,x+ww,y+hh)
    if box[2]<-20 or box[0]>OWD+20:return
    mul,hi,lo,left=a.get('lt') or LT.get(setn,DAYL)
    if a.get('shadow',1) and not a.get('z0') and a.get('legs')!='none':
        cv.save();cv.translate(x,y-1*K);p=P('160a30',a=.42,blur=max(1,5*K));cv.drawOval(sk.Rect.MakeLTRB(-34*K,-7*K,34*K,7*K),p);cv.restore()
        cv.save();cv.translate(x,y);cv.skew(.9 if left else -.9,0);cv.scale(1,.24);p=P('160a30',a=.2,blur=max(1,9*K));cv.drawOval(sk.Rect.MakeLTRB(-30*K,-150*K,30*K,0),p);cv.restore()
    m=None if a.get('noocc') else cam.mask(*box,d-a.get('dz',0));r=sk.Rect.MakeLTRB(*box)
    cv.saveLayer(r,None);f=sk.ColorFilters.Matrix([mul[0],0,0,0,0,0,mul[1],0,0,0,0,0,mul[2],0,0,0,0,0,1,0]);cv.saveLayer(r,sk.Paint(ColorFilter=f))
    rig.use(cv);cv.save();cv.translate(x,y);
    if a.get('rot'):cv.rotate(a['rot'])
    dd=a.get('d',1);cv.scale(K*dd,K);rig.LX=(-1 if left else 1)*dd
    kw={q:a[q] for q in('pose','mood','turn','tilt','look','legs','view','hold','ph','tears','coat','lean','hands','hat') if q in a}
    rig.draw(who,talk=talk,t=t,seed=a.get('seed',(hash(who)%17) if 0 else sum(map(ord,who))%17),**kw);cv.restore();cv.restore()
    g=sk.Paint(Dither=True,BlendMode=sk.BlendMode.kSrcATop,Shader=sk.GradientShader.MakeLinear([(x-ww*.42,0),(x+ww*.42,0)],[hx(hi[0],hi[1]*.5 if left else 0),hx(hi[0],0),hx(hi[0],0 if left else hi[1]*.5)],[0,.42 if left else .58,1]));cv.drawRect(r,g)
    g=sk.Paint(Dither=True,BlendMode=sk.BlendMode.kSrcATop,Shader=sk.GradientShader.MakeLinear([(x-ww*.45,0),(x+ww*.45,0)],[hx(lo[0],0 if left else lo[1]),hx(lo[0],0),hx(lo[0],lo[1] if left else 0)],[0,.5,1]));cv.drawRect(r,g)
    if m:
        X,Y,al=m;im=sk.Image.fromarray(np.dstack([al]*4).copy(),colorType=sk.ColorType.kBGRA_8888_ColorType,copy=True);cv.saveLayer(r,sk.Paint(BlendMode=sk.BlendMode.kDstIn));cv.clipRect(r);cv.drawImage(im,X,Y);cv.restore()
    cv.restore()
HAIR={'bun':1.55,'baker':1.62,'thomas':1.32,'noah':1.36,'noahold':1.36,'curl':1.62,'curl2':1.62,'curlold':1.62,'buns':1.28,'curly':1.3,'flat':1.22,'cap':1.24,'bald':1.2,'tuft':1.34,'puffs':1.08}
def headbox(cam,a):
    """screen box of the head (hair included) and head centre; None when lying"""
    if a.get('rot') is not None:return None
    k=rig.CAST[a['who']];R=k['R'];s=a.get('s',1);x,y,K,d=cam.project((a['x'],a['y'],a.get('z0',0)));K=K/100*s;p=a.get('pose','idle');lg=a.get('legs','stand')
    if k.get('baby'):h=(14 if p in('stand','standpoint','bounce') else 6)+k['T']+.78*R+(5 if p=='bounce' else 0)
    else:h=k['L']*{'sit':.8,'kneel':.42,'none':0}.get(lg,1)+k['T']+.8*R
    cy=y-h*K;r=R*K;return (x-1.12*r,cy-HAIR.get(k['hair'],1.2)*r,x+1.12*r,cy+1.02*r,x,cy,r)
VIG=None
def vignette(cv,a=.38):
    cv.drawRect(sk.Rect.MakeWH(OWD,OHT),sk.Paint(Dither=True,Shader=sk.GradientShader.MakeRadial((OWD/2,OHT*.48),OWD*.66,[hx('0c0626',0),hx('0c0626',0),hx('0c0626',a)],[0,.55,1])))
def dust(cv,t,col='ffe6b0',n=34,seed=1,a=.5):
    r=random.Random(seed)
    for i in range(n):
        x=(r.random()*OWD+t*(8+r.random()*16)*(1 if i%2 else -1))%OWD;y=(r.random()*OHT-t*(6+r.random()*12))%OHT;s=r.uniform(1.2,4.2);cv.drawCircle(x,y,s,P(col,a=a*(.35+.65*abs(sin(t*.7+i))),blur=s*.5))
def rain(cv,t,n=170,wind=.35,a=.4):
    r=random.Random(3)
    for i in range(n):
        v=r.uniform(1500,2600);l=v*.028;x0=r.random()*(OWD+700);y=(r.random()*OHT*1.3+t*v)%(OHT*1.3)-120;x=(x0-y*wind*1.0)%(OWD+300)-100;cv.drawLine(x,y,x-l*wind,y+l,P('bcd0ff',r.uniform(1.4,3),a*r.uniform(.5,1)))
def fade(cv,a,col='07041a'):
    if a>0:cv.drawRect(sk.Rect.MakeWH(OWD,OHT),P(col,a=min(1,a)))
def glow(cv,x,y,r,col,a):
    cv.drawCircle(x,y,r,sk.Paint(Dither=True,Shader=sk.GradientShader.MakeRadial((x,y),r,[hx(col,a),hx(col,a*.35),hx(col,0)],[0,.4,1]),BlendMode=sk.BlendMode.kPlus))
