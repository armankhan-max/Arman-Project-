"""Thumbnail: nitrogen gas zoom circle + arrow + DON'T INHALE
python3 thumbnail_dragon.py            -> Dragon's Breath cup
python3 thumbnail_dragon.py icecream   -> nitrogen ice cream cone"""
import sys, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
D=os.path.dirname(os.path.abspath(__file__)); A=D+'/assets/dragon/'; W,H=1920,1080
FONT=D+'/../.claude/skills/make-video/fonts/Anton-Regular.ttf'; RED=(232,22,40); ICE='icecream' in sys.argv[1:]
rng=np.random.default_rng(4)

def smoke(n,crop,flip=False,lo=16,gain=1.25,fade=(.25,.25,.25,.25)):
    """photo of smoke on black -> alpha = smoke density, faded at left/top/right/bottom"""
    g=ImageOps.exif_transpose(Image.open(f'{A}smoke_{n}.jpg')).convert('L')
    g=g.crop([int(c*s) for c,s in zip(crop,(g.width,g.height)*2)])
    a=np.clip((np.asarray(g).astype(float)-lo)*gain/255,0,None); a=1-np.exp(-1.6*a)     # soft shoulder, no clipping
    h,w=a.shape; S=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1)); X,Y=np.linspace(0,1,w),np.linspace(0,1,h); l,t,r,b=[max(f,1e-3) for f in fade]
    a*=(S(X/l)*S((1-X)/r))[None,:]*(S(Y/t)*S((1-Y)/b))[:,None]
    o=Image.fromarray((a*255).astype(np.uint8)); return ImageOps.mirror(o) if flip else o
def fog(w,h,seed,pw=1.3):
    """soft cloud bank (fractal noise in an oval)"""
    q=np.random.default_rng(seed); n=np.zeros((h,w))
    for k,am in((3,1),(6,.6),(12,.38),(24,.22),(48,.12)):
        t=Image.fromarray(q.random((k,int(k*w/h)+1)).astype(np.float32)).resize((w,h),Image.BICUBIC); n+=np.asarray(t)*am
    n=np.clip((n-1.16)/.9+.5,0,1); X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); e=np.clip(1-np.hypot(X,Y),0,1)
    return Image.fromarray((np.clip(n*1.5-.15,0,1)**pw*np.clip(e*2,0,1)**1.2*255).astype(np.uint8))
def gas(im,s,cx,cy,w,op=1,tint=(238,246,255),blur=0,h=None):
    s=s.resize((int(w),int(h or w*s.height/s.width)),Image.LANCZOS)
    if blur: s=s.filter(ImageFilter.GaussianBlur(blur))
    L=Image.new('RGBA',s.size,tint+(0,)); L.putalpha(s.point(lambda v:int(v*op)))
    im.paste(L,(int(cx-s.width/2),int(cy-s.height/2)),L)
def shadow(o,r,dy,op):
    s=Image.new('RGBA',o.size,(0,0,0,255)); a=Image.new('L',o.size,0); a.paste(o.getchannel('A'),(0,dy))
    s.putalpha(a.filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*op))); return s
def pop(im,s=1.12,c=1.08): return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(s)).enhance(c)

P=(.05,.30,.80,1); S41=smoke(41,P,fade=(.12,.12,.3,.35)); S41f=ImageOps.mirror(S41)          # rising plume
S36=smoke(36,(.08,.1,1,.98),fade=(.12,.12,.45,.15)); S36f=ImageOps.mirror(S36)

# --- background: dark night market with blurred lights
x,y=np.meshgrid(np.arange(W),np.arange(H))
g=np.exp(-(((x-520)/700)**2+((y-520)/560)**2))[...,None]
bg=Image.fromarray((np.array([7,10,20])+g*np.array([22,62,92])).clip(0,255).astype(np.uint8)).convert('RGBA')
bk=Image.new('RGBA',(W,H))
for _ in range(46):
    r=int(rng.uniform(16,58)); cx,cy=int(rng.uniform(0,W)),int(rng.uniform(0,560)); c=[(255,150,60),(255,90,60),(80,190,255),(255,205,120)][rng.integers(4)]
    o=Image.new('RGBA',(W,H)); ImageDraw.Draw(o).ellipse((cx-r,cy-r,cx+r,cy+r),fill=c+(int(rng.uniform(22,80)),)); bk.alpha_composite(o)
bg.alpha_composite(bk.filter(ImageFilter.GaussianBlur(5)))

def lift(im): return im.point(lambda v:int(236*(v/255)**.76)) if ICE else im               # lift the dark chocolate, keep the vanilla detail
# --- cup with vapor behind, over and in front of it
cup=Image.open(A+('icecream.png' if ICE else 'cup.png')).convert('RGBA'); cup=Image.merge('RGBA',(*pop(lift(cup.convert('RGB'))).split(),cup.getchannel('A')))
box=cup.getbbox(); cup=cup.crop(box); cw=800; cup=cup.resize((cw,int(cup.height*cw/cup.width)),Image.LANCZOS); X,Y=(62,150) if ICE else (62,196)
im=bg; CX0=X+cw//2
gas(im,fog(1100,620,1),CX0,250,1150,.55)                                                   # behind the cup
gas(im,S41,CX0-190,170,760,.95); gas(im,S41f,CX0+230,190,700,.85); gas(im,S36,CX0-250,560,900,.6); gas(im,S36f,CX0+330,560,900,.7)
im.paste(cup,(X,Y),cup)
gas(im,S41,CX0-40,250,620,.75); gas(im,S41f,CX0+250,330,520,.6)                              # rising from the balls
gas(im,fog(700,300,2),CX0-300,570,620,.5); gas(im,fog(700,300,3),CX0+290,585,640,.5)        # spilling over the rim
gas(im,S36,CX0-300,620,760,.9); gas(im,S36f,CX0+330,640,820,.9)
gas(im,fog(1300,460,5),CX0-120,1060,1500,.6); gas(im,fog(1300,460,6),CX0+260,1110,1500,.6); gas(im,S41,CX0-330,900,760,.75); gas(im,S41f,CX0+330,910,800,.7)
if ICE: gas(im,S41,CX0+40,200,560,.55)     # more gas on top
im=im.convert('RGB'); f=np.clip((x-900)/320,0,1)*.45; im=Image.fromarray((np.asarray(im)*(1-f[...,None])).astype(np.uint8)).convert('RGBA')

# --- zoom circle full of nitrogen gas
CX,CY,R=1420,690,352; SX,SY=(610,215) if ICE else (600,372); r0=88; z=R*4
m=Image.open(A+('icecream.png' if ICE else 'macro.png')).convert('RGBA')
if ICE: m=m.crop((40,-20,640,580)); m=Image.merge('RGBA',(*lift(m.convert('RGB')).split(),m.getchannel('A')))
m=Image.merge('RGBA',(*pop(m.convert('RGB')).split(),m.getchannel('A'))).resize((z,z),Image.LANCZOS)
c=Image.new('RGBA',(z,z),(9,27,46,255)); gas(c,fog(900,700,8),z*.5,z*.25,z*1.3,.6); gas(c,S41f,z*.30,z*.30,z*.85,.9)
c.paste(m,(0,int(z*.27)),m)                                                                 # balls low, gas above
gas(c,S41,z*.56,z*.30,z*.98,1); gas(c,S41f,z*.36,z*.40,z*.8,.85); gas(c,fog(900,400,9),z*.5,z*.62,z*1.2,.45)
gas(c,S36,z*.3,z*.74,z*1.0,.8); gas(c,S36f,z*.78,z*.80,z*.95,.8); gas(c,fog(900,400,11),z*.5,z*1.0,z*1.4,1)
c=c.resize((R*2,R*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,50,2))
ov=Image.new('RGBA',(W*2,H*2)); d=ImageDraw.Draw(ov); an=math.atan2(CY-SY,CX-SX); p=lambda *a:tuple(int(v*2) for v in a)
d.line(p(SX+r0*math.cos(an),SY+r0*math.sin(an),CX-R*math.cos(an),CY-R*math.sin(an)),fill=RED+(255,),width=24)
d.ellipse(p(SX-r0,SY-r0,SX+r0,SY+r0),outline=RED+(255,),width=24); d.ellipse(p(CX-R-15,CY-R-15,CX+R+15,CY+R+15),fill=RED+(255,))
ov=ov.resize((W,H),Image.LANCZOS); im.alpha_composite(shadow(ov,16,8,.8)); im.alpha_composite(ov)
k=Image.new('L',(R*4,R*4),0); ImageDraw.Draw(k).ellipse((0,0,R*4-1,R*4-1),fill=255); im.paste(c,(CX-R,CY-R),k.resize((R*2,R*2),Image.LANCZOS))

# --- arrow to the gas
def arrow(tip,tail,w,head,hl):
    a=math.atan2(tip[1]-tail[1],tip[0]-tail[0]); u=(math.cos(a),math.sin(a)); n=(-u[1],u[0]); l=math.dist(tip,tail)
    q=lambda t,s:((tip[0]-u[0]*t+n[0]*s)*2,(tip[1]-u[1]*t+n[1]*s)*2)
    return [q(0,0),q(hl,head),q(hl*.86,w),q(l,w*.62),q(l,-w*.62),q(hl*.86,-w),q(hl,-head)]
o=Image.new('RGBA',(W*2,H*2)); d=ImageDraw.Draw(o); pts=arrow((1512,575),(1838,362),32,88,140)
d.line(pts+pts[:2],fill='white',width=30,joint='curve'); d.polygon(pts,fill=RED+(255,)); o=o.resize((W,H),Image.LANCZOS); im.alpha_composite(shadow(o,12,8,.85)); im.alpha_composite(o)

# --- text, red outline only
o=Image.new('RGBA',(W*2,H*2)); d=ImageDraw.Draw(o); fo=ImageFont.truetype(FONT,372); t="DON'T INHALE"; sw=30
l,tp,r,bt=d.textbbox((0,0),t,font=fo,stroke_width=sw); d.text((W*2-50-r,46-tp),t,font=fo,fill='white',stroke_width=sw,stroke_fill=RED+(255,))
o=o.resize((W,H),Image.LANCZOS); im.alpha_composite(shadow(o,14,8,.85)); im.alpha_composite(o)
n=D+'/thumbnail_'+('nitrogen_icecream' if ICE else 'dragon')
im=im.convert('RGB'); im.save(n+'_1920x1080.png'); im.resize((1280,720),Image.LANCZOS).save(n+'_1280x720.png')
