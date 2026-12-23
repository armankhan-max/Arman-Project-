"""Thumbnail: burger + zoom circle with worm + arrow + TOXIC??  ->  python3 thumbnail.py"""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
D=os.path.dirname(os.path.abspath(__file__)); W,H=1920,1080
FONT=D+'/../.claude/skills/make-video/fonts/Anton-Regular.ttf'
RED=(232,22,40)
src=ImageOps.mirror(Image.open(D+'/assets/burger.jpg').convert('RGB'))
worm=Image.open(D+'/assets/worm.png').convert('RGBA')
rng=np.random.default_rng(3)

def grade(im,c=1.12,s=1.18,b=1.0):
    return ImageEnhance.Brightness(ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(c)).enhance(s)).enhance(b)
def wriggle(im,amp):
    a=np.asarray(im.convert('RGBa')).astype(np.uint8); h,w=a.shape[:2]; pad=int(amp)+4
    out=np.zeros((h,w+2*pad,4),np.uint8)
    for y in range(h):
        dx=pad+int(round(amp*math.sin(y/h*2*math.pi*0.95+0.4))); out[y,dx:dx+w]=a[y]
    return Image.fromarray(out,'RGBa').convert('RGBA')
def put_worm(base,cx,cy,height,angle,bury=0.24,amp=0.07):
    """paste worm, its tail hidden in the patty behind a ragged edge and a dark hole"""
    k=height/worm.height*2
    w=worm.resize((int(worm.width*k),int(worm.height*k)),Image.LANCZOS); w=wriggle(w,height*2*amp)
    h=w.height; a=np.asarray(w.getchannel('A')).astype(float)
    n=np.interp(np.arange(w.width),np.linspace(0,w.width,26),rng.normal(0,h*.013,26))
    edge=h*(1-bury)+n; yy=np.arange(h)[:,None]
    keep=np.clip((edge[None,:]-yy)/(h*.008)+.5,0,1)
    shade=np.clip((edge[None,:]-yy)/(h*.13),.12,1)
    rgb=np.asarray(w.convert('RGB')).astype(float)*np.array([1.22,1.15,.98])
    rgb=np.clip(rgb*shade[...,None]**np.array([.75,1.25,1.6]),0,255).astype(np.uint8)
    w=Image.fromarray(np.dstack([rgb,(a*keep).astype(np.uint8)]),'RGBA')
    ys,xs=np.where((a*keep)[int(h*(1-bury))-int(h*.05):int(h*(1-bury))]>120); hx=xs.mean(); hw=(xs.max()-xs.min())/2
    pad=int(h*.2); L=Image.new('RGBA',(w.width+2*pad,h+2*pad)); 
    hole=Image.new('L',L.size,0); hy=pad+h*(1-bury)-h*.012
    ImageDraw.Draw(hole).ellipse((pad+hx-hw*1.45,hy-hw*.75,pad+hx+hw*1.45,hy+hw*.75),fill=235)
    hole=hole.filter(ImageFilter.GaussianBlur(h*.013))
    sh=Image.new('L',L.size,0); sh.paste(w.getchannel('A'),(pad+int(h*.02),pad+int(h*.022))); sh=sh.filter(ImageFilter.GaussianBlur(h*.017)).point(lambda v:int(v*.8))
    dark=Image.new('RGBA',L.size,(14,5,3,255))
    for m in(sh,hole):
        t=dark.copy(); t.putalpha(m); L.alpha_composite(t)
    L.alpha_composite(w,(pad,pad))
    L=L.rotate(angle,Image.BICUBIC,expand=True); L=L.resize((L.width//2,L.height//2),Image.LANCZOS)
    base.paste(L,(int(cx-L.width/2),int(cy-L.height/2)),L)

# --- background + burger
k=.80; b=src.resize((int(src.width*k),int(src.height*k)),Image.LANCZOS); top=62
b=b.crop((0,top,b.width,top+H))
wide=Image.new('RGB',(b.width*2,H)); wide.paste(b,(0,0)); wide.paste(ImageOps.mirror(b),(b.width,0))
bg=wide.crop((0,0,W,H))
im=np.asarray(grade(bg)).astype(float)
x=np.arange(W)[None,:]; yy=np.arange(H)[:,None]
f=np.clip((x-930)/330,0,1); im*=(1-f*.68)[...,None]                        # darken the right side
im*=(1-.35*np.clip((yy-820)/260,0,1))[...,None]
im=Image.fromarray(im.clip(0,255).astype(np.uint8))
SX,SY=690,722                                                             # worm spot on the patty
put_worm(im,SX,SY-10,125,-28)

# --- zoom circle (rendered at 2x)
CX,CY,R=1425,672,372
z=R*4; cs=430
c=src.crop((int(SX/k-cs*.5),int((SY+top)/k-cs*.56),int(SX/k+cs*.5),int((SY+top)/k+cs*.44))).resize((z,z),Image.LANCZOS)
c=grade(c.filter(ImageFilter.GaussianBlur(3)),1.1,1.1,.92)
put_worm(c,z*.49,z*.53,z*.88,-28)
c=c.resize((R*2,R*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))

ov=Image.new('RGBA',(W*2,H*2)); d=ImageDraw.Draw(ov)
ang=math.atan2(CY-SY,CX-SX); r0=84
p=lambda *a:tuple(int(v*2) for v in a)
d.line(p(SX+r0*math.cos(ang),SY+r0*math.sin(ang),CX-R*math.cos(ang),CY-R*math.sin(ang)),fill=RED+(255,),width=24)
d.ellipse(p(SX-r0,SY-r0,SX+r0,SY+r0),outline=RED+(255,),width=24)
d.ellipse(p(CX-R-15,CY-R-15,CX+R+15,CY+R+15),fill=RED+(255,))
ov=ov.resize((W,H),Image.LANCZOS)
def shadow(o,r,dy,op):
    s=Image.new('RGBA',o.size,(0,0,0,255)); a=Image.new('L',o.size,0); a.paste(o.getchannel('A'),(0,dy)); s.putalpha(a.filter(ImageFilter.GaussianBlur(r)).point(lambda v:int(v*op))); return s
im=im.convert('RGBA'); im.alpha_composite(shadow(ov,16,8,.8)); im.alpha_composite(ov)
m=Image.new('L',(R*4,R*4),0); ImageDraw.Draw(m).ellipse((0,0,R*4-1,R*4-1),fill=255); im.paste(c,(CX-R,CY-R),m.resize((R*2,R*2),Image.LANCZOS))

# --- arrow pointing at the worm
def arrow(tip,tail,w,head,hl):
    a=math.atan2(tip[1]-tail[1],tip[0]-tail[0]); u=(math.cos(a),math.sin(a)); n=(-u[1],u[0])
    q=lambda t,s:((tip[0]-u[0]*t+n[0]*s)*2,(tip[1]-u[1]*t+n[1]*s)*2); l=math.dist(tip,tail)
    return [q(0,0),q(hl,head),q(hl*.86,w),q(l,w*.62),q(l,-w*.62),q(hl*.86,-w),q(hl,-head)]
o=Image.new('RGBA',(W*2,H*2)); d=ImageDraw.Draw(o); pts=arrow((1500,650),(1835,388),32,88,140)
d.line(pts+pts[:2],fill=(255,255,255,255),width=30,joint='curve'); d.polygon(pts,fill=RED+(255,)); o=o.resize((W,H),Image.LANCZOS)
im.alpha_composite(shadow(o,12,8,.85)); im.alpha_composite(o)

# --- text
o=Image.new('RGBA',(W*2,H*2)); d=ImageDraw.Draw(o); fo=ImageFont.truetype(FONT,440); t='TOXIC??'; sw=32
l,tp,r,bt=d.textbbox((0,0),t,font=fo,stroke_width=sw)
d.text((CX*2-(l+r)/2,40-tp),t,font=fo,fill='white',stroke_width=sw,stroke_fill=RED+(255,)); o=o.resize((W,H),Image.LANCZOS)
im.alpha_composite(shadow(o,14,8,.8)); im.alpha_composite(o)
im=im.convert('RGB'); im.save(D+'/thumbnail_1920x1080.png'); im.resize((1280,720),Image.LANCZOS).save(D+'/thumbnail_1280x720.png')
