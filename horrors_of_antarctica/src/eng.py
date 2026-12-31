import os,sys,json,math,time,subprocess,functools,random
import numpy as np, cv2, skia
cv2.setNumThreads(1)
S=os.environ['VIDEO_WORK']; W,H,FPS=1920,1080,30
A=f'{S}/assets'
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def eo(x): x=clamp(x); return 1-(1-x)**3
def eio(x): x=clamp(x); return x*x*(3-2*x)
def sm(t,a,b): return eio((t-a)/(b-a)) if b>a else float(t>=a)
SAMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
LIN=skia.SamplingOptions(skia.FilterMode.kLinear)
def col(r,g,b,a=1.): return skia.Color(int(r),int(g),int(b),int(255*clamp(a)))
def P(c,**k): return skia.Paint(Color=c,AntiAlias=True,**k)
def toimg(bgr,mip=False):
    a=cv2.cvtColor(bgr,cv2.COLOR_BGR2RGBA) if bgr.shape[2]==3 else cv2.cvtColor(bgr,cv2.COLOR_BGRA2RGBA)
    im=skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
    return im.withDefaultMipmaps() if mip else im
def rgbaimg(a): return skia.Image.fromarray(np.ascontiguousarray(a),colorType=skia.kRGBA_8888_ColorType)
# ---------- fonts / cached text
@functools.lru_cache(None)
def face(name,wght):
    q=f'{S}/fonts/{name}-{int(wght)}.ttf'
    return skia.Typeface.MakeFromFile(q if os.path.exists(q) else f'{S}/fonts/{name}.ttf')
def font(name,size,w=500): 
    f=skia.Font(face(name,w),size); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
@functools.lru_cache(400)
def textimg(txt,fn,size,w,color,track,shadow):
    f=font(fn,size,w); lines=txt.split('\n'); lh=size*1.16; pad=int(size*0.9)
    def lw(s): return sum(f.getWidths(f.textToGlyphs(s)))+track*max(0,len(s)-1)
    ww=max(lw(s) for s in lines); iw,ih=int(ww+2*pad),int(lh*len(lines)+2*pad)
    sf=skia.Surface(iw,ih); c=sf.getCanvas(); c.clear(0)
    def draw(p):
        for i,s in enumerate(lines):
            x=(iw-lw(s))/2; y=pad+lh*i+size*0.93
            g=f.textToGlyphs(s); ws=f.getWidths(g); pos=[]
            for q in ws: pos.append(skia.Point(x,y)); x+=q+track
            b=skia.TextBlobBuilder(); b.allocRunPos(f,g,pos); c.drawTextBlob(b.make(),0,0,p)
    if shadow:
        for sig,al,n in ((size*.30,.8,3),(size*.07,.85,2)):
            for _ in range(n): draw(skia.Paint(Color=col(0,0,0,al),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,sig)))
    draw(P(color)); return sf.makeImageSnapshot()
def dtext(c,txt,x,y,size=84,fn='Inter',w=500,color=0xFFFFFFFF,track=0,alpha=1.,scale=1.,shadow=True,rot=0):
    if alpha<=0: return
    im=textimg(txt,fn,size,w,color,track,shadow)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(scale,scale)
    c.drawImage(im,-im.width()/2,-im.height()/2,SAMP,skia.Paint(Alphaf=clamp(alpha))); c.restore()
# ---------- images
def find(name):
    if name.startswith('/'): return name
    for d in ('ph_hist','ph_nasa','own'):
        p=f'{A}/{d}/{name}'
        if os.path.exists(p): return p
    raise FileNotFoundError(name)
def grade(a,g):
    f=a.astype(np.float32)/255
    if g=='bw' : f=np.repeat(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[...,None],3,2); f=np.clip((f-.5)*1.12+.47,0,1)
    if g=='cold' or g=='dark' or g=='night':
        l=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[...,None]; s={'cold':.62,'dark':.6,'night':.35}[g]; f=l+(f-l)*s
        f=f*np.array({'cold':[1.05,.97,.88],'dark':[.86,.80,.76],'night':[.62,.47,.38]}[g],np.float32)
    if g=='red': l=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)[...,None]; f=l*np.array([.16,.14,.95],np.float32)
    if g=='warm': f=f*np.array([.82,.95,1.04],np.float32)
    return (np.clip(f,0,1)*255).astype(np.uint8)
@functools.lru_cache(6)
def photo(name,g=None,crop=None,maxw=2300):
    a=cv2.imread(find(name),cv2.IMREAD_COLOR)
    if a is None: raise IOError(name)
    if crop: 
        h,w=a.shape[:2]; x0,y0,x1,y1=crop; a=a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    h,w=a.shape[:2]
    if w>maxw: a=cv2.resize(a,(maxw,int(h*maxw/w)),interpolation=cv2.INTER_AREA)
    a=grade(a,g); h,w=a.shape[:2]
    s=max(64/w,36/h); b=cv2.resize(a,(max(64,int(w*s)+1),max(36,int(h*s)+1)),interpolation=cv2.INTER_AREA)
    y=(b.shape[0]-36)//2;x=(b.shape[1]-64)//2; b=cv2.GaussianBlur(b[y:y+36,x:x+64],(0,0),5); b=cv2.GaussianBlur(cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_CUBIC),(0,0),12)
    return toimg(a,True),toimg((b*.17).astype(np.uint8)),w,h
@functools.lru_cache(None)
def vig(k):
    y,x=np.mgrid[0:H//4,0:W//4]; d=np.sqrt(((x-W/8)/(W/8))**2+((y-H/8)/(H/8))**2)
    a=np.zeros((H//4,W//4,4),np.uint8); a[...,3]=np.clip((d-.55)*k,0,.88)*255; return rgbaimg(a)
def vignette(c,k=.75): c.drawImageRect(vig(k),skia.Rect.MakeWH(W,H),LIN)
@functools.lru_cache(None)
def fogtex(seed):
    r=np.random.RandomState(seed); n=np.zeros((512,1024),np.float32)
    for o in range(2,8):
        q=r.rand(2**(o-1)+1,2**o+1).astype(np.float32); q[:,-1]=q[:,0]; n+=cv2.resize(q,(1024,512),interpolation=cv2.INTER_CUBIC)/2**(o*.95-2)
    n=(n-n.min())/(n.max()-n.min()); n=np.clip((n-.42)*2.1,0,1)
    yy=np.sin(np.linspace(0,np.pi,512))[:,None]; a=np.zeros((512,1024,4),np.uint8); al=(n*yy*255).astype(np.uint8); a[...,3]=al
    for i in range(3): a[...,i]=al
    return skia.Image.fromarray(a,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType) if False else rgbaimg(np.dstack([np.full_like(al,205),np.full_like(al,214),np.full_like(al,224),al]))
def fog(c,T,alpha=.3,y=520,h=640,sp=34,seed=1):
    im=fogtex(seed); w=2600; off=(T*sp)%w; p=skia.Paint(Alphaf=alpha)
    for k in (-1,0,1): c.drawImageRect(im,skia.Rect.MakeXYWH(k*w+off-300,y,w,h),LIN,p)
def snow(c,T,n=130,sp=1.,al=.7,seed=3,wind=260):
    r=random.Random(seed)
    for i in range(n):
        z=r.random(); x=(r.random()*2300+T*(wind+240*z)*sp)%2300-190; y=(r.random()*1250+T*(150+330*z)*sp+18*math.sin(T*2+i))%1250-80
        c.drawCircle(x,y,1.1+3.2*z*z,P(col(230,236,245,al*(.25+.6*z))))
# ---------- video reader
class Reader:
    G={None:'eq=contrast=1.04:saturation=.82:brightness=-.02','dark':'eq=contrast=1.1:saturation=.5:brightness=-.13','bw':'hue=s=0,eq=contrast=1.12:brightness=-.05','cold':'eq=saturation=.55:contrast=1.08:brightness=-.05,colorbalance=bs=.08:bm=.05:rm=-.04',
       'night':'eq=saturation=.35:contrast=1.15:brightness=-.22,colorbalance=bs=.12:bm=.09:rm=-.06','red':'hue=s=0,eq=contrast=1.2:brightness=-.1,colorchannelmixer=1:0:0:0:.14:0:0:0:.14:0:0','warm':'eq=saturation=.8:contrast=1.08:brightness=-.05'}
    def __init__(s,vid,ss,dur,w,h,sp=1.,g=None):
        p=f'{A}/mk/{vid}.mp4'; s.w,s.h=w,h; s.n=w*h*4; s.last=None
        vd=dur_of(p); need=dur*sp+.2
        if ss+need>vd: ss=max(0,vd-need)
        if need>vd: sp=max(.4,(vd-.15)/dur); ss=0
        vf=f'setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=bicubic,crop={w}:{h},{Reader.G[g]}'
        s.p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',f'{ss:.2f}','-i',p,'-an','-vf',vf,'-pix_fmt','rgba','-f','rawvideo','-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,bufsize=s.n)
    def next(s):
        b=s.p.stdout.read(s.n)
        if len(b)==s.n: s.last=rgbaimg(np.frombuffer(b,np.uint8).reshape(s.h,s.w,4))
        return s.last
    def close(s): s.p.stdout.close(); s.p.kill(); s.p.wait()
@functools.lru_cache(None)
def dur_of(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
# ---------- shots
def r01(sh,k): return random.Random(f"{sh['start']:.2f}{k}").random()
def sc_photo(c,t,d,sh,X):
    im,bg,w,h=photo(sh['src'],sh.get('g'),sh.get('crop')); q=t/d; sgn=1 if sh['i']%2 else -1
    z=(1+.085*q) if sh.get('mv','in' if sh['i']%3 else 'out')=='in' else (1.085-.085*q)
    if sh.get('punch') is not None and t>sh['punch']: z*=1+.13*eo((t-sh['punch'])/.35)
    z*=1+.05*(1-eo(t/.28)); dx=sgn*(q-.5)*34; dy=(r01(sh,'y')-.5)*24*(q-.5)
    if sh.get('full'):
        s=max(W/w,H/h)*1.06*z; dx*=1.8
        fx,fy=sh.get('fx',.5),sh.get('fy',.5); ox=(fx-.5)*max(0,w*s-W); oy=(fy-.5)*max(0,h*s-H)
        c.drawImageRect(im,skia.Rect.MakeXYWH(W/2-w*s/2-ox+dx,H/2-h*s/2-oy+dy,w*s,h*s),SAMP); vignette(c)
    else:
        c.drawImageRect(bg,skia.Rect.MakeWH(W,H),LIN)
        s=min(1560/w,930/h)*z; ww,hh=w*s,h*s; rot=sgn*(.35-.7*q)*(.6)
        c.save(); c.translate(W/2+dx,H/2+dy); c.rotate(rot)
        R=skia.Rect.MakeXYWH(-ww/2,-hh/2,ww,hh)
        c.drawRect(R,skia.Paint(Color=col(0,0,0,.8),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)) if False else P(col(0,0,0,.6)))
        c.drawImageRect(im,R,SAMP); c.restore()
def sc_video(c,t,d,sh,X):
    card=not sh.get('full',True); w,h=(1560,878) if card else (W,H)
    if 'r' not in X: X['r']=Reader(sh['src'],sh.get('ss',1.),d,w,h,sh.get('sp',1.),sh.get('g'))
    im=X['r'].next(); 
    if im is None: return
    q=t/d; z=(1+.06*q)*(1+.045*(1-eo(t/.28)))
    if sh.get('punch') is not None and t>sh['punch']: z*=1+.12*eo((t-sh['punch'])/.35)
    if sh.get('flip'): c.save(); c.translate(W,0); c.scale(-1,1)
    if not card: z*=1.02*sh.get('zoom',1)
    c.drawImageRect(im,skia.Rect.MakeXYWH(W/2-w*z/2,H/2-h*z/2,w*z,h*z),LIN)
    if sh.get('flip'): c.restore()
    if not card: vignette(c,.8)
MAPS=None
@functools.lru_cache(8)
def mapimg(f,k):
    a=cv2.imread(f'{A}/ph_nasa/{f}'); 
    if f=='map_earth.jpg' : pass
    fl=a.astype(np.float32)/255
    if 'night' not in f:
        l=cv2.cvtColor(fl,cv2.COLOR_BGR2GRAY)[...,None]; fl=np.clip((l+(fl-l)*.6)*np.array([1.16,1.04,.94],np.float32)*(.78 if 'winter' in f else 1.35),0,1)
    else: fl=np.clip(fl*1.25,0,1)
    a=(fl*255).astype(np.uint8)
    if f.startswith('reg'):
        h,w=a.shape[:2]; y=np.minimum(np.arange(h),np.arange(h)[::-1])/(h*.16); x=np.minimum(np.arange(w),np.arange(w)[::-1])/(w*.16)
        al=np.clip(np.minimum.outer(y,x),0,1); al=al*al*(3-2*al); a=np.dstack([a,(al*255).astype(np.uint8)])
    return toimg(a,True)
def sc_map(c,t,d,sh,X):
    global MAPS
    MAPS=MAPS or json.load(open(f'{A}/ph_nasa/maps.json'))
    lo0,la0,sp0=sh['a']; lo1,la1,sp1=sh['b']; mt=sh.get('mt',min(d*.75,3.2)); u=eio(t/mt); u=.06*(t/d)+.94*u
    lsp=math.log(sp0)+(math.log(sp1)-math.log(sp0))*u; sp=math.exp(lsp)
    pu=u if abs(sp0-sp1)<1e-6 else (sp0-sp)/(sp0-sp1)
    lo=lo0+(lo1-lo0)*pu; la=la0+(la1-la0)*pu; ppl=W/sp; ppa=ppl/math.cos(math.radians(la))
    XY=lambda o,a:(W/2+(o-lo)*ppl,H/2-(a-la)*ppa)
    c.clear(col(4,6,10))
    ls=['map_earth.jpg'] if sh.get('earth') else ['map_earth.jpg','map_night.jpg' if sh.get('night') else 'map_siberia_winter.jpg' if sh.get('winter',True) else 'map_siberia.jpg']
    for f in ls+([f"reg_{sh['reg']}{'_winter' if sh.get('winter',True) else ''}.jpg"] if sh.get('reg') and sp<34 else []):
        m=MAPS[f]; x0,y0=XY(m['lon0'],m['lat1']); x1,y1=XY(m['lon1'],m['lat0'])
        if x1<0 or x0>W: continue
        al=clamp((34-sp)/8) if f.startswith('reg') else 1
        c.drawImageRect(mapimg(f,0),skia.Rect.MakeLTRB(x0,y0,x1,y1),SAMP,skia.Paint(Alphaf=al))
    vignette(c,1.0); fog(c,t+sh['i'],.10,0,1080,26,sh['i']%3)
    if sh.get('path'):
        q=eio((t-sh.get('pt',.4))/sh.get('pd',2.0)); pts=[XY(*p) for p in sh['path']]
        seg=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; L=sum(seg)*q; pa=skia.Path(); pa.moveTo(*pts[0]); e=pts[0]
        for i,s in enumerate(seg):
            k=min(1,L/s) if s else 1; e=(pts[i][0]+(pts[i+1][0]-pts[i][0])*k,pts[i][1]+(pts[i+1][1]-pts[i][1])*k); pa.lineTo(*e); L-=s
            if L<=0: break
        if q>0:
            rc=col(255,120,60)
            c.drawPath(pa,skia.Paint(Color=col(255,90,30,.45),Style=skia.Paint.kStroke_Style,StrokeWidth=16,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))
            c.drawPath(pa,skia.Paint(Color=col(255,196,150),Style=skia.Paint.kStroke_Style,StrokeWidth=4.5,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap)); c.drawCircle(*e,8,P(0xFFFFFFFF))
    for p in sh.get('pins',[]):
        o,a,n=p[:3]; t0=p[3] if len(p)>3 else .5; side=p[4] if len(p)>4 else 1
        if t<t0: continue
        x,y=XY(o,a); k=eo((t-t0)/.35); r=((t-t0)%1.6)/1.6
        c.drawCircle(x,y,10+70*r,skia.Paint(Color=col(255,70,50,.8*(1-r)),Style=skia.Paint.kStroke_Style,StrokeWidth=3,AntiAlias=True))
        c.drawCircle(x,y,17*k,P(col(255,60,45,.35))); c.drawCircle(x,y,8*k,P(0xFFFFFFFF))
        if n:
            im=textimg(n,'Inter',38,700,0xFFFFFFFF,3,True); xx=x+34+im.width()/2-30 if side>0 else x-34-im.width()/2+30
            c.drawImage(im,xx-im.width()/2,y-im.height()/2,LIN,skia.Paint(Alphaf=k))
    for o,a,n in sh.get('names',[]):
        x,y=XY(o,a); dtext(c,n,x,y,30,'Inter',500,col(225,230,238),8,.75*sm(t,.2,.7))
def sc_black(c,t,d,sh,X):
    c.clear(col(3,4,6)); T=t+sh['i']*3
    fog(c,T,.13,420,760,30,sh['i']%3); 
    if sh.get('snow',True): snow(c,T,70,.7,.4,sh['i'])
    vignette(c,1.)
# ---------- procedural
@functools.lru_cache(None)
def treeline(seed,n,hmin,hmax,shade):
    r=random.Random(seed); sf=skia.Surface(2400,1300); c=sf.getCanvas(); c.clear(0); p=P(col(*shade))
    for i in range(n):
        x=r.random()*2400; h=hmin+(hmax-hmin)*r.random()**1.4; b=900; w=h*.15; c.drawRect(skia.Rect.MakeXYWH(x-h*.006,b-h*1.02,h*.012,h*1.02),p); lv=20
        for k in range(1,lv+1):
            y=b-h+h*.96*k/lv; 
            for sd in (-1,1):
                ww=w*(k/lv)**.9*(.55+.6*r.random()); q=skia.Path(); q.moveTo(x,y-h*.075); q.lineTo(x+sd*ww,y+h*.012*r.random()); q.lineTo(x+sd*ww*.5,y-h*.006); q.lineTo(x,y-h*.004); q.close(); c.drawPath(q,p)
    c.drawRect(skia.Rect.MakeXYWH(0,880,2400,420),p); return sf.makeImageSnapshot()
def person(c,x,y,s,colr):
    p=P(colr); c.save(); c.translate(x,y); c.scale(s,s); c.drawCircle(0,-88,10,p); q=skia.Path(); q.moveTo(-15,-74); q.lineTo(15,-74); q.lineTo(20,-28); q.lineTo(-20,-28); q.close(); c.drawPath(q,p)
    c.drawRect(skia.Rect.MakeXYWH(-13,-30,10,30),p); c.drawRect(skia.Rect.MakeXYWH(3,-30,10,30),p); c.restore()
def scratches(c,T,n=3):
    r=random.Random(int(T*12)); 
    for i in range(n):
        if r.random()<.6: x=r.random()*W; c.drawLine(x,0,x+r.random()*8-4,H,skia.Paint(Color=col(220,220,220,.05+.12*r.random()),StrokeWidth=1+r.random()*1.5))
    for i in range(6): c.drawCircle(r.random()*W,r.random()*H,r.random()*3,P(col(200,200,200,.18)))
def sc_title(c,t,d,sh,X):
    c.clear(col(12,14,18)); q=t/d; z=1+.10*q; T=t+5
    c.save(); c.translate(W/2,H*.62); c.scale(z,z); c.translate(-W/2,-H*.62)
    c.drawCircle(960,430,520,skia.Paint(Shader=skia.GradientShader.MakeRadial((960,430),620,[col(96,106,122,.75),col(40,46,56,.35),col(10,12,16,0)])))
    for sd,n,a,b,s,px,yy in ((11,170,130,330,(50,57,68),10,40),(12,120,220,460,(28,33,41),26,110),(13,34,380,800,(7,8,11),60,190)):
        c.drawImage(treeline(sd,n,a,b,s),-240-px*q*1.4,yy); fog(c,T+sd,.30 if sd<13 else .2,430,520,20+px,sd%3)
    c.drawRect(skia.Rect.MakeXYWH(-200,1010,2400,300),P(col(8,9,12)))
    if sh.get('person',True): person(c,1330,1022,1.0,col(4,5,7))
    c.restore(); snow(c,T,170,1.1,.65,5,420); vignette(c,1.05); scratches(c,t)
    if sh.get('title',True):
        a=sh.get('ta',.5); k=sm(t,a,a+.5); fl=1 if t>a+.75 or int(t*20)%3 else .35
        dtext(c,'THE HORRORS OF',W/2,395,52,'Inter',500,col(226,230,236),22,k*fl,1); k2=sm(t,a+.35,a+.7)
        dtext(c,'SIBERIA',W/2,545,250,'Inter',800,col(238,240,244),26+0,k2*fl,1.12-.12*eo((t-a-.35)/.6)+.02*q)
        if t>a+1.1: ww=620*eo((t-a-1.1)/.6); c.drawRect(skia.Rect.MakeXYWH(W/2-ww/2,705,ww,4),P(col(205,38,32)))
@functools.lru_cache(None)
def treegrid():
    r=random.Random(9); L=[]
    for gy in range(27):
        for gx in range(46):
            L.append(((gx+.5+r.uniform(-.35,.35))*44-50,(gy+.5+r.uniform(-.35,.35))*43-40,r.uniform(.8,1.25)))
    return L
def sc_treeblast(c,t,d,sh,X):
    c.clear(col(22,27,26)); cx,cy=960,540; t0=sh.get('t0',.6); z=1.14-.1*t/d; c.save(); c.translate(cx,cy); c.scale(z,z); c.translate(-cx,-cy)
    R=(t-t0)*950
    for x,y,s in treegrid():
        dd=math.hypot(x-cx,y-cy); k=eo((R-dd)/170) if R>dd else 0; 
        if dd<95: k*=.0
        an=math.atan2(y-cy,x-cx); L=30*s*k
        if k<=.02:
            burnt=dd<95 and R>dd; c.drawCircle(x,y,(9 if not burnt else 4)*s,P(col(52,78,62) if not burnt else col(185,150,120))); 
            if not burnt: c.drawCircle(x,y,4*s,P(col(74,104,84)))
        else: c.drawLine(x,y,x+math.cos(an)*L,y+math.sin(an)*L,skia.Paint(Color=col(150-50*(dd/1100),132-45*(dd/1100),110-35*(dd/1100)),StrokeWidth=5*s,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap))
    if 0<R<1500: 
        c.drawCircle(cx,cy,R,skia.Paint(Color=col(255,215,170,.75*(1-R/1500)),Style=skia.Paint.kStroke_Style,StrokeWidth=34,AntiAlias=True)); c.drawCircle(cx,cy,R*.94,skia.Paint(Color=col(255,150,80,.3*(1-R/1500)),Style=skia.Paint.kStroke_Style,StrokeWidth=80,AntiAlias=True))
    c.restore()
    if t>t0: 
        f=clamp(1-(t-t0)/.5); c.drawRect(skia.Rect.MakeWH(W,H),P(col(255,238,214,f)))
    vignette(c,.95)
def sc_roll(c,t,d,sh,X):
    c.clear(col(5,6,8)); q=t/d; b0,b1=sh.get('b0',0),sh.get('b1',45); u=eio(t/(d*.9)); ang=b0+(b1-b0)*u; cx,cy,R=960,520,340
    c.drawCircle(cx,cy,R+300,skia.Paint(Shader=skia.GradientShader.MakeRadial((cx,cy),R+330,[col(40,48,60,.8),col(5,6,8,0)])))
    c.drawCircle(cx,cy,R+34,P(col(24,26,30))); c.drawCircle(cx,cy,R+34,skia.Paint(Color=col(80,84,92),Style=skia.Paint.kStroke_Style,StrokeWidth=4,AntiAlias=True))
    c.save(); pa=skia.Path(); pa.addCircle(cx,cy,R); c.clipPath(pa,doAntiAlias=True); c.translate(cx,cy); c.rotate(-ang); pit=sh.get('pitch',0)*u*7
    c.drawRect(skia.Rect.MakeLTRB(-600,-900,600,pit),P(col(48,92,138))); c.drawRect(skia.Rect.MakeLTRB(-600,pit,600,900),P(col(92,60,36))); c.drawRect(skia.Rect.MakeLTRB(-600,pit-3,600,pit+3),P(0xFFFFFFFF))
    for k in range(-4,5):
        if k: w=90 if k%2==0 else 46; c.drawRect(skia.Rect.MakeLTRB(-w,pit+k*52-2,w,pit+k*52+2),P(col(255,255,255,.75)))
    c.restore(); y=col(255,190,60); pp=skia.Paint(Color=y,StrokeWidth=11,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap)
    c.drawLine(cx-190,cy,cx-70,cy,pp); c.drawLine(cx+70,cy,cx+190,cy,pp); c.drawLine(cx-70,cy,cx-70,cy+26,pp); c.drawLine(cx+70,cy,cx+70,cy+26,pp); c.drawCircle(cx,cy,8,P(y))
    for a in (-60,-45,-30,-20,-10,0,10,20,30,45,60):
        c.save(); c.translate(cx,cy); c.rotate(a); c.drawRect(skia.Rect.MakeXYWH(-3,-R-28,6,24 if a%30==0 else 15),P(col(235,235,235))); c.restore()
    c.save(); c.translate(cx,cy); c.rotate(-ang); tr=skia.Path(); tr.moveTo(0,-R+6); tr.lineTo(-17,-R+38); tr.lineTo(17,-R+38); tr.close(); c.drawPath(tr,P(y)); c.restore()
    dtext(c,f'{abs(ang):.0f}°',960,975,104,'Inter',700,col(255,80,60) if abs(ang)>45 else 0xFFFFFFFF); dtext(c,'BANK ANGLE',960,905,28,'Inter',600,col(180,186,196),8)
    if sh.get('note'): dtext(c,sh['note'],1500,520,40,'Inter',600,col(255,200,150),2,sm(t,.5,.8))
    vignette(c,.8)
def sc_perma(c,t,d,sh,X):
    t0=sh.get('t0',d*.68); q=clamp(t/t0); ex=t-t0; sx=sy=0
    if 0<ex<.9: k=(1-ex/.9)*26; sx,sy=math.sin(t*90)*k,math.cos(t*77)*k
    elif q>.7: sx=math.sin(t*60)*4*(q-.7)
    c.save(); c.translate(sx,sy); c.clear(col(34,42,54)); c.drawRect(skia.Rect.MakeXYWH(-50,-50,2020,470),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,420)],[col(28,34,46),col(120,132,146)])))
    hump=70*eio(q)*(1 if ex<0 else 0); g=skia.Path(); g.moveTo(-50,420); g.lineTo(620,420); g.quadTo(960,420-hump*2,1300,420); g.lineTo(1980,420); g.lineTo(1980,1200); g.lineTo(-50,1200); g.close(); c.drawPath(g,P(col(84,70,56)))
    c.drawRect(skia.Rect.MakeXYWH(-50,500,2100,700),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,500),(0,1080)],[col(120,142,160),col(58,76,98)])))
    r=random.Random(4)
    for i in range(70): x,y=r.random()*1950,520+r.random()*560; l=20+r.random()*70; c.drawLine(x,y,x+l,y+r.uniform(-14,14),skia.Paint(Color=col(205,222,236,.30),StrokeWidth=3,AntiAlias=True))
    rr=70+150*eio(q); yy=800-60*q
    if ex<0:
        c.drawOval(skia.Rect.MakeXYWH(960-rr*1.25,yy-rr,rr*2.5,rr*2),P(col(24,20,18,.92))); pr=.5+.5*math.sin(t*9)
        c.drawOval(skia.Rect.MakeXYWH(960-rr*1.25,yy-rr,rr*2.5,rr*2),skia.Paint(Color=col(255,120,50,.35+.5*q*pr),Style=skia.Paint.kStroke_Style,StrokeWidth=6,AntiAlias=True))
        for i in range(34):
            a=r.random()*6.28; ph=(t*.35+r.random())%1; c.drawCircle(960+math.cos(a)*rr*1.1*ph,yy+math.sin(a)*rr*.85*ph,4+5*r.random(),P(col(255,170,90,.7*(1-ph))))
        for i in range(12):
            x=r.uniform(300,1620); ph=(t*.5+r.random())%1; c.drawCircle(x+(960-x)*ph,1080+(yy-1080)*ph,5,P(col(255,170,90,.7*math.sin(ph*3.14))))
        dtext(c,'METHANE',960,yy,46,'Inter',700,0xFFFFFFFF,6,sm(t,.4,.8))
    else:
        p=skia.Path(); p.moveTo(700,405); p.lineTo(1220,405); p.quadTo(1130,760,1150,1090); p.lineTo(770,1090); p.quadTo(790,760,700,405); p.close(); c.drawPath(p,P(col(9,9,12)))
        for i in range(90):
            a=-1.57+r.uniform(-.75,.75); v=r.uniform(700,1700); x=960+r.uniform(-180,180)+math.cos(a)*v*ex; y=410+math.sin(a)*v*ex+900*ex*ex
            s=r.uniform(8,38); c.save(); c.translate(x,y); c.rotate(ex*r.uniform(-400,400)); c.drawRect(skia.Rect.MakeXYWH(-s/2,-s/2,s,s*.7),P(col(*( (150,170,186) if i%3 else (84,70,56))))); c.restore()
        f=clamp(1-ex/.35); c.drawRect(skia.Rect.MakeWH(W,H),P(col(255,226,190,f*.9))); fog(c,t*3,.5*clamp(1-ex/2),120,460,120,1)
    c.restore(); vignette(c,.8)
def sc_temp(c,t,d,sh,X):
    im,bg,w,h=photo(sh['src'],sh.get('g','night')); s=max(W/w,H/h)*(1.1+.05*t/d); c.drawImageRect(im,skia.Rect.MakeXYWH(W/2-w*s/2,H/2-h*s/2,w*s,h*s),SAMP); c.drawRect(skia.Rect.MakeWH(W,H),P(col(0,0,0,.35)))
    u=eo(t/(sh.get('td',d*.6))); v=sh.get('v0',32)+(sh['v1']-sh.get('v0',32))*u; x=560
    tc=col(255,96,60) if v>40 else col(110,180,255); c.drawRoundRect(skia.Rect.MakeXYWH(x-26,190,52,620),26,26,P(col(235,240,248,.22))); c.drawCircle(x,850,58,P(tc)); hh=max(6,560*(v+135)/245)
    c.drawRoundRect(skia.Rect.MakeXYWH(x-13,810-hh,26,hh+40),13,13,P(tc))
    dtext(c,f'{v:.0f}°F',1130,500,240,'Inter',800); dtext(c,sh.get('sub',''),1130,690,48,'Inter',600,col(200,215,235),5,sm(t,d*.45,d*.45+.3)); (snow(c,t+3,200,1.7,.7,8,900) if sh['v1']<0 else None); vignette(c,.9)
def sc_doc(c,t,d,sh,X):
    c.clear(col(9,9,11)); q=t/d; c.save(); c.translate(W/2,H/2+60-50*q); c.rotate(-2.2+1.0*q); z=1.02+.1*q; c.scale(z,z)
    c.drawRect(skia.Rect.MakeXYWH(-520,-560,1040,1300),skia.Paint(Shader=skia.GradientShader.MakeLinear([(-500,-500),(500,700)],[col(214,200,170),col(170,152,120)]))); f=font('SpecialElite-Regular',37)
    n=int(sum(map(len,sh['lines']))*clamp((t-.1)/sh.get('tt',d*.6))); y=-440
    for ln in sh['lines']:
        s=ln[:max(0,n)]; n-=len(ln); c.drawString(s,-430,y,f,P(col(34,28,24))); y+=62
    ts=sh.get('st',d*.65)
    if t>ts: k=1+1.2*(1-eo((t-ts)/.18)); c.save(); c.translate(150,190); c.rotate(-13); c.scale(k,k); c.drawRect(skia.Rect.MakeXYWH(-270,-72,540,144),skia.Paint(Color=col(176,24,20,.88),Style=skia.Paint.kStroke_Style,StrokeWidth=10,AntiAlias=True)); fo=font('Anton-Regular',96); s=sh['stamp']; c.drawString(s,-fo.measureText(s)/2,36,fo,P(col(176,24,20,.88))); c.restore()
    c.restore(); vignette(c,1.0)
def cloudbank(c,T,y,h,al,sp,seed,tone=(150,166,190)):
    im=fogtex(seed); w=2600; off=(T*sp)%w; p=skia.Paint(Alphaf=al,ColorFilter=skia.ColorFilters.Blend(col(*tone),skia.BlendMode.kSrcIn))
    for k in(-1,0,1): c.drawImageRect(im,skia.Rect.MakeXYWH(k*w+off-300,y,w,h),LIN,p)
def stars(c,seed=2,n=170,ymax=700):
    r=random.Random(seed)
    for i in range(n): c.drawCircle(r.random()*W,r.random()*ymax,.6+1.6*r.random()**3,P(col(230,235,245,.25+.6*r.random())))
def plane(c,x,y,s,rot,colr):
    p=P(colr); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); q=skia.Path()
    q.moveTo(330,4); q.cubicTo(322,-26,280,-34,230,-35); q.lineTo(-250,-35); q.lineTo(-318,-128); q.lineTo(-362,-128); q.lineTo(-332,-30); q.lineTo(-372,-22); q.lineTo(-330,-6); q.cubicTo(-240,26,-120,33,0,33); q.lineTo(230,33); q.cubicTo(290,32,326,24,330,4); q.close(); c.drawPath(q,p)
    q=skia.Path(); q.moveTo(70,14); q.lineTo(-20,14); q.lineTo(-160,96); q.lineTo(-118,98); q.close(); c.drawPath(q,p); q=skia.Path(); q.moveTo(40,-20); q.lineTo(-30,-20); q.lineTo(-120,-62); q.lineTo(-92,-62); q.close(); c.drawPath(q,p)
    c.drawRoundRect(skia.Rect.MakeXYWH(-28,46,84,34),16,16,p); c.drawRoundRect(skia.Rect.MakeXYWH(-300,-10,60,8),4,4,p)
    for i in range(24): c.drawRoundRect(skia.Rect.MakeXYWH(-215+i*18.5,-14,7,9),3,3,P(col(255,214,140,.85)))
    q=skia.Path(); q.moveTo(286,-20); q.lineTo(310,-10); q.lineTo(284,-8); q.close(); c.drawPath(q,P(col(255,214,140,.7))); c.restore()
def sc_planefly(c,t,d,sh,X):
    T=t+sh['i']; c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[col(7,11,22),col(30,42,64)]))); stars(c); c.drawCircle(1520,210,62,P(col(226,230,236))); c.drawCircle(1520,210,260,skia.Paint(Shader=skia.GradientShader.MakeRadial((1520,210),260,[col(200,212,235,.35),col(200,212,235,0)])))
    dv=sh.get('dive',0); sp=1+3*abs(dv); cloudbank(c,T,470,620,.45,70*sp,1); q=t/d
    x=820+160*q; y=470+math.sin(T*1.3)*7+(dv*620*(q**1.6)); rot=-2+dv*46*eio(q*1.4)+math.sin(T*.9)*.6
    if dv: x+=math.sin(t*60)*4; y+=math.cos(t*53)*4
    plane(c,x-2,y-4,sh.get('s',1.35)*(1+.05*q),rot,col(150,170,205)); plane(c,x,y,sh.get('s',1.35)*(1+.05*q),rot,col(74,88,114))
    if (T%1.2)<.10: c.drawCircle(x-20,y-52,70,skia.Paint(Shader=skia.GradientShader.MakeRadial((x-20,y-52),70,[col(255,60,50,.95),col(255,60,50,0)])))
    cloudbank(c,T,690,560,.75,170*sp,2,(74,90,118)); vignette(c,.9)
def sc_cockpit(c,t,d,sh,X):
    T=t+sh['i']; al=sh.get('alarm',0); bank=sh.get('bank',0)*eio(t/(d*.9)); q=t/d; c.clear(col(5,7,12)); c.save(); c.translate(W/2,H/2); zz=1.05+.07*q; c.scale(zz,zz); c.translate(-W/2,-H/2)
    c.save(); wp=skia.Path(); 
    for pts in ([(250,150),(925,110),(925,560),(150,590)],[(995,110),(1670,150),(1770,590),(995,560)]): wp.moveTo(*pts[0]); [wp.lineTo(*z) for z in pts[1:]]; wp.close()
    c.clipPath(wp,doAntiAlias=True); c.translate(960,430); c.rotate(-bank); c.translate(-960,-430)
    c.drawRect(skia.Rect.MakeXYWH(-600,-700,3200,2400),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,-100),(0,900)],[col(10,16,32),col(62,82,116)]))); stars(c,5,200,430); cloudbank(c,T,360,520,.8,60,1,(110,130,165)); c.restore()
    c.drawPath(wp,skia.Paint(Color=col(26,30,38),Style=skia.Paint.kStroke_Style,StrokeWidth=16,AntiAlias=True))
    pa=skia.Path(); pa.moveTo(-100,640); pa.quadTo(960,560,2020,640); pa.lineTo(2020,1200); pa.lineTo(-100,1200); pa.close(); c.drawPath(pa,P(col(27,31,40)))
    for i,x in enumerate((420,640,1140,1360)):
        c.drawRoundRect(skia.Rect.MakeXYWH(x,680,190,170),10,10,P(col(5,9,14))); gl=.75+.25*math.sin(T*2+i)
        if i%2==0: c.save(); c.clipRect(skia.Rect.MakeXYWH(x+12,692,166,146)); c.translate(x+95,765); c.rotate(-bank); c.drawRect(skia.Rect.MakeLTRB(-200,-200,200,0),P(col(38,86,140,gl))); c.drawRect(skia.Rect.MakeLTRB(-200,0,200,200),P(col(92,60,34,gl))); c.restore()
        else:
            c.drawCircle(x+95,770,58,skia.Paint(Color=col(70,220,150,.6*gl),Style=skia.Paint.kStroke_Style,StrokeWidth=3,AntiAlias=True)); a=T*.3; c.drawLine(x+95,770,x+95+54*math.cos(a),770+54*math.sin(a),skia.Paint(Color=col(70,220,150,.9),StrokeWidth=3,AntiAlias=True))
    r=random.Random(3)
    for i in range(46): x=880+r.random()*200; y=680+r.random()*180; c.drawCircle(x,y,3.4,P(col(*r.choice([(255,180,70),(80,200,255),(120,255,150)]),.4+.4*r.random())))
    if al and (T%0.9)<.5 : c.drawCircle(980,712,13,P(col(255,170,40))); c.drawCircle(980,712,110,skia.Paint(Shader=skia.GradientShader.MakeRadial((980,712),110,[col(255,150,40,.7),col(255,150,40,0)])))
    def seated(x,s,kid):
        k=P(col(3,4,7)); c.save(); c.translate(x,1080); c.scale(s,s); sway=math.sin(T*1.1+x)*3+bank*.4; c.drawRoundRect(skia.Rect.MakeXYWH(-120,-330,240,420),46,46,P(col(9,11,16))); c.drawRoundRect(skia.Rect.MakeXYWH(-70,-420 if not kid else -400,140,90),30,30,P(col(9,11,16)))
        c.translate(sway,0); hy=-455 if not kid else -395; rr=62 if not kid else 52; c.drawCircle(0,hy,rr,k); c.drawRoundRect(skia.Rect.MakeXYWH(-24,hy+40,48,60),10,10,k); c.drawRoundRect(skia.Rect.MakeXYWH(-125 if not kid else -92,hy+88,250 if not kid else 184,420),70,70,k)
        c.drawCircle(0,hy,rr,skia.Paint(Color=col(110,150,200,.13),Style=skia.Paint.kStroke_Style,StrokeWidth=3,AntiAlias=True)); c.restore()
    who=sh.get('who',('a','a'))
    if who[0]: seated(560,1.0,who[0]=='k')
    if who[1]: seated(1370,1.0,False)
    if sh.get('stand'): person(c,250,1130,5.2,col(2,3,5))
    c.restore(); vignette(c,.95)
    if al>1: c.drawRect(skia.Rect.MakeWH(W,H),P(col(200,20,10,.16*(.5+.5*math.sin(T*9)))))
def hiker(c,x,y,s,fall,colr,T,i):
    c.save(); c.translate(x,y); c.rotate(86*eio(fall)*(1 if i%2 else -1)); c.scale(s,s); p=P(colr); c.drawCircle(0,-92,10,p); c.drawRoundRect(skia.Rect.MakeXYWH(-13,-80,26,46),8,8,p)
    c.drawRoundRect(skia.Rect.MakeXYWH(-25 if i%2 else 7,-82,18,42),7,7,p); w=math.sin(T*4+i)*3*(1-fall); c.drawRoundRect(skia.Rect.MakeXYWH(-11+w,-38,9,40),4,4,p); c.drawRoundRect(skia.Rect.MakeXYWH(3-w,-38,9,40),4,4,p); c.restore()
def sc_ridge(c,t,d,sh,X):
    T=t+sh['i']*2; q=t/d; c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[col(34,40,50),col(128,138,150)]))); c.save(); z=1.03+.09*q; c.translate(W/2,H*.62); c.scale(z,z); c.translate(-W/2,-H*.62)
    def mtn(seed,y,a,shade):
        r=random.Random(seed); ph=[r.random()*6.28 for _ in range(6)]; p=skia.Path(); p.moveTo(-100,1300)
        for x in range(-100,2040,14): p.lineTo(x,y+sum(a/(k+1)*math.sin(x*.0021*(k+1)**1.45+ph[k]) for k in range(6)))
        p.lineTo(2040,1300); p.close(); c.drawPath(p,P(col(*shade)))
    mtn(3,520,130,(92,101,113)); cloudbank(c,T,330,420,.7,24,1,(170,180,192)); mtn(8,650,110,(56,63,73)); cloudbank(c,T,470,420,.55,-34,2,(160,170,182))
    f=lambda x: 790-70*math.sin((x+80)*.00155)+9*math.sin(x*.013)
    p=skia.Path(); p.moveTo(-100,1300); [p.lineTo(x,f(x)) for x in range(-100,2040,12)]; p.lineTo(2040,1300); p.close(); c.drawPath(p,P(col(10,12,15)))
    n=sh.get('n',7); fa=sh.get('falls',{}); sur=sh.get('sur',99)
    for i in range(n):
        x=560+i*132+sh.get('walk',0)*t*16; fl=fa.get(i); k=0 if fl is None else clamp((t-fl)/.55)
        if i==sur: x+=max(0,t-sh.get('run',99))*330
        hiker(c,x,f(x)+3-(0 if k<1 else -4),1.25,k,col(8,9,12),T if sh.get('walk') or i==sur else 0,i)
    c.restore(); cloudbank(c,T,560,560,.35,60,0,(150,160,172)); r=random.Random(4)
    if sh.get('rain',1):
        for i in range(150): x=(r.random()*2200-T*500)%2200-140; y=(r.random()*1300+T*1700)%1300-100; c.drawLine(x,y,x-9,y+30,skia.Paint(Color=col(205,214,226,.22),StrokeWidth=1.6,AntiAlias=True))
    vignette(c,1.0)
def sc_skyflash(c,t,d,sh,X):
    t0=sh.get('t0',.5); k=clamp((t-t0)/.12) if t>t0 else 0; fade=clamp(1-(t-t0)/3.5,.35,1) if t>t0 else 0; T=t+3
    c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[col(46,60,86),col(150,140,128)])))
    if k: 
        g=(t-t0); R=260+520*eo(g/1.2); c.drawRect(skia.Rect.MakeWH(W,H),P(col(255,150,70,.55*fade))); c.drawCircle(1080,360,R*1.9,skia.Paint(Shader=skia.GradientShader.MakeRadial((1080,360),R*1.9,[col(255,240,205,fade),col(255,170,80,.8*fade),col(210,70,20,0)],[0,.35,1]))); c.drawCircle(1080,360,R*.30,skia.Paint(Color=col(255,253,240,fade),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,38)))
    elif sh.get('streak',1): 
        q=t/t0; x,y=1900-820*q,-60+420*q; c.drawLine(x+520,y-266,x,y,skia.Paint(Shader=skia.GradientShader.MakeLinear([(x+520,y-266),(x,y)],[col(255,200,140,0),col(255,240,215,1)]),StrokeWidth=16,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap)); c.drawCircle(x,y,20,P(col(255,250,235)))
    sway=math.sin(t*40)*10*clamp(1-(t-t0)/1.5) if k else 0
    c.drawImage(treeline(12,120,220,460,(24,22,24) if k else (34,42,48)),-240,150); c.drawImage(treeline(13,34,380,800,(7,7,9)),-240+sway,230); c.drawRect(skia.Rect.MakeXYWH(0,1040,W,60),P(col(7,7,9)))
    if k: f=clamp(1-(t-t0)/.55); c.drawRect(skia.Rect.MakeWH(W,H),P(col(255,250,238,f)))
    vignette(c,.8)
def sc_sprout(c,t,d,sh,X):
    T=t+2; c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,H)],[col(20,20,20),col(74,60,40)]))); c.drawCircle(960,560,640,skia.Paint(Shader=skia.GradientShader.MakeRadial((960,560),640,[col(255,206,120,.45),col(255,190,100,0)])))
    g=.25+.75*eio((t+.2)/(d*.8)); n=sh.get('n',1); r=random.Random(5)
    for i in range(n):
        x0=960 if n==1 else 60+i*1800/(n-1)+r.uniform(-26,26); s=1. if n==1 else r.uniform(.6,.95); hh=560*g*s*(1 if n==1 else clamp(eio((t-abs(x0-960)/1400)/(d*.45)))); sw=math.sin(T*1.1+i)*14; cc=col(214,178,96) if n>1 else col(196,186,104)
        if hh<8: continue
        p=skia.Path(); p.moveTo(x0,905); p.quadTo(x0-8,905-hh*.55,x0+sw,905-hh); c.drawPath(p,skia.Paint(Color=cc,Style=skia.Paint.kStroke_Style,StrokeWidth=7*s,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap))
        if g>.45:
            for k in range(9):
                y=905-hh+k*19*s; 
                for sd in(-1,1): c.save(); c.translate(x0+sw*(1-k*.03)+sd*9*s,y); c.rotate(sd*26); c.drawOval(skia.Rect.MakeXYWH(-6*s,-15*s,12*s,28*s),P(cc)); c.drawLine(0,-12*s,sd*5,-52*s,skia.Paint(Color=cc,StrokeWidth=1.6,AntiAlias=True)); c.restore()
        for sd,q in((-1,.35),(1,.5)): 
            p=skia.Path(); y=905-hh*q; p.moveTo(x0,y); p.quadTo(x0+sd*70*s,y-90*s,x0+sd*150*s*g,y-10*s); p.quadTo(x0+sd*70*s,y-58*s,x0,y); c.drawPath(p,P(col(128,132,66)))
    c.drawRect(skia.Rect.MakeXYWH(0,900,W,200),P(col(24,17,12))); 
    for i in range(80): c.drawCircle(r.random()*W,900+r.random()*30,3+r.random()*8,P(col(34,25,17)))
    for i in range(40): x=(r.random()*W+T*14)%W; y=(r.random()*900-T*10)%900; c.drawCircle(x,y,1.6,P(col(255,222,160,.5)))
    vignette(c,1.05)
def sc_hole(c,t,d,sh,X):
    im,bg,w,h=photo('yamal_tundra_autumn_lakes_sat_2024.jpg','dark',(.05,.05,.45,.45)); q=t/d; z=1.05+.25*q; c.save(); c.translate(W/2,H/2); c.rotate(-3+5*q); c.scale(z,z); s=max(W/w,H/h)*1.25; c.drawImageRect(im,skia.Rect.MakeXYWH(-w*s/2,-h*s/2,w*s,h*s),SAMP)
    r=random.Random(8); g=eo((t-sh.get('t0',-1))/.35) if t>sh.get('t0',-1) else 0; R=255*g
    def blob(rad,j,sd):
        q_=random.Random(sd); ph=[q_.random()*6.28 for _ in range(6)]; p=skia.Path(); 
        for k in range(120): a=k*6.2832/120; rr=rad*(1+j*sum(math.sin(a*(m+2)+ph[m])/(m+1.5) for m in range(6))); (p.moveTo if k==0 else p.lineTo)(rr*math.cos(a),rr*math.sin(a))
        p.close(); return p
    if R>1:
        c.drawPath(blob(R*1.75,.05,1),skia.Paint(Color=col(92,80,66,.75),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)))
        for i in range(190): a=r.random()*6.28; rr=R*(1.08+1.3*r.random()**1.8); x,y=rr*math.cos(a),rr*math.sin(a); e=4+15*r.random()**2; c.save(); c.translate(x,y); c.rotate(r.random()*360); c.drawRect(skia.Rect.MakeXYWH(-e+4,-e+6,2*e,1.5*e),P(col(0,0,0,.4))); c.drawRect(skia.Rect.MakeXYWH(-e,-e,2*e,1.5*e),P(col(*r.choice([(118,104,86),(96,84,70),(140,132,122)])))); c.restore()
        c.drawPath(blob(R*1.12,.022,3),P(col(128,112,92))); 
        for k in range(11): u=k/10; c.save(); c.translate(10*u,16*u); c.drawPath(blob(R*(1.02-.42*u),.02,3),P(col(98*(1-u)**1.3+3,88*(1-u)**1.3+3,78*(1-u)**1.3+4))); c.restore()
    c.restore(); cloudbank(c,t+4,-100,1280,.22,40,1,(170,178,188)); vignette(c,1.05)
@functools.lru_cache(None)
def noisetex():
    o=[]
    for i in range(6): 
        g=np.random.RandomState(i).randint(0,255,(270,480),np.uint8); g=cv2.GaussianBlur(g,(5,1),0); o.append(rgbaimg(np.dstack([g,g,g,np.full_like(g,255)])))
    return o
def sc_noise(c,t,d,sh,X):
    im=noisetex()[int(t*24)%6]; tint=sh.get('tint',(150,160,170)); r=random.Random(int(t*12)); c.drawImageRect(im,skia.Rect.MakeWH(W,H),LIN,skia.Paint(Alphaf=.42,ColorFilter=skia.ColorFilters.Blend(col(*tint),skia.BlendMode.kModulate)))
    for i in range(7): y=r.random()*H; c.drawRect(skia.Rect.MakeXYWH(0,y,W,4+r.random()*60),P(col(*tint,.05+.16*r.random())))
    y=(t*420)%(H+300)-300; c.drawRect(skia.Rect.MakeXYWH(0,y,W,240),P(col(0,0,0,.4))); vignette(c,1.15)
SC={k[3:]:v for k,v in list(globals().items()) if k.startswith('sc_')}
# ---------- text overlays
def overlays(c,t,d,sh):
    if sh.get('arch'): im=textimg(sh['arch'],'Inter',20,500,col(225,228,232),1.5,True); c.drawImage(im,W-im.width()-6,H-im.height()-2,LIN,skia.Paint(Alphaf=.62*eo(t/.3)))
    for x in sh.get('txt',[]):
        a=x['at']; 
        if t<a: continue
        k=t-a; out=1-clamp((t-x.get('to',99)+.12)/.12); st=x.get('st','c'); s=x['s']; al=eo(k/.16)*out
        if '#' in s and 'n' in x: s=s.replace('#',f"{int(x['n']*eo(k/x.get('nd',.9))):,}")
        z=1.10-.10*eo(k/.30)+.012*k; y=x.get('y')
        if st=='c': dtext(c,s,W/2,y or H/2,x.get('sz',96),'Inter',560,0xFFFFFFFF,1.5,al,z)
        elif st=='b': dtext(c,s,W/2,y or H/2,x.get('sz',190),'Inter',800,0xFFFFFFFF,2,al,z)
        elif st=='r': dtext(c,s,W/2,y or H/2,x.get('sz',190),'Inter',800,col(222,42,34),2,al,z)
        elif st=='l': dtext(c,s,W/2,y or 962,x.get('sz',48),'Inter',700,0xFFFFFFFF,3,al,1)
        elif st=='q':
            n=int(len(s)*clamp(k/x.get('td',1.2)))+1; dtext(c,s[:n],W/2,y or H/2,x.get('sz',74),'SpecialElite-Regular',400,col(240,236,226),0,out,1)
NO=[ (np.random.RandomState(i).randn(H//1,W//1)*6.5) for i in range(1)]
def _gr():
    o=[]
    b=np.random.RandomState(7).randn(H+64,W+64).astype(np.float32); b=cv2.GaussianBlur(b,(0,0),.7); b*=5.2/b.std()
    return np.repeat(np.clip(b,0,30).astype(np.uint8)[...,None],4,2),np.repeat(np.clip(-b,0,30).astype(np.uint8)[...,None],4,2)
del NO
GR=None
def finish(surf,fi):
    global GR
    GR=GR or _gr(); a=surf.toarray(colorType=skia.kRGBA_8888_ColorType); r=random.Random(fi//2); y,x=r.randrange(64),r.randrange(64)
    a=cv2.add(a,GR[0][y:y+H,x:x+W]); return cv2.subtract(a,GR[1][y:y+H,x:x+W])
def draw(c,sh,t,X,fi,tot):
    d=sh['end']-sh['start']; c.save(); c.clear(0xFF000000)
    im=[x['at'] for x in sh.get('txt',[]) if x.get('hit')]+([sh['shake']] if 'shake' in sh else [])
    for a in im:
        if 0<=t-a<.45: k=(1-(t-a)/.45)**2*13; c.translate(math.sin(t*95)*k,math.cos(t*83)*k)
    SC[sh['kind']](c,t,d,sh,X); overlays(c,t,d,sh); c.restore()
    if sh.get('tr')=='flash' and t<.22: c.drawRect(skia.Rect.MakeWH(W,H),P(col(255,250,240,.85*(1-t/.22))))
    if sh.get('tr')=='dip' and t<.45: c.drawRect(skia.Rect.MakeWH(W,H),P(col(0,0,0,1-t/.45)))
    if sh.get('fo') and d-t<sh['fo']: c.drawRect(skia.Rect.MakeWH(W,H),P(col(0,0,0,1-(d-t)/sh['fo'])))
    g=fi/FPS
    if g<.5: c.drawRect(skia.Rect.MakeWH(W,H),P(col(0,0,0,1-g/.5)))
    if tot-g<1.2: c.drawRect(skia.Rect.MakeWH(W,H),P(col(0,0,0,1-(tot-g)/1.2)))
def frames(sh): return round(sh['start']*FPS),round(sh['end']*FPS)
def seg(a):
    n,shots,tot,out=a; surf=skia.Surface(W,H); c=surf.getCanvas()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-threads','2',out],stdin=subprocess.PIPE)
    for sh in shots:
        X={}; f0,f1=frames(sh)
        for f in range(f0,f1): draw(c,sh,(f-f0)/FPS,X,f,tot); p.stdin.write(finish(surf,f).tobytes())
        if 'r' in X: X['r'].close()
    p.stdin.close(); p.wait(); print('seg',n,'ok',flush=True); return out
def still(sh,t,tot,out,sc=.33):
    surf=skia.Surface(W,H); c=surf.getCanvas(); X={}; s2=dict(sh)
    if sh['kind']=='video': s2['ss']=sh.get('ss',1.)+t*sh.get('sp',1.)
    draw(c,s2,t,X,int((sh['start']+t)*FPS)+20,tot); a=finish(surf,3)
    if 'r' in X: X['r'].close()
    cv2.imwrite(out,cv2.resize(cv2.cvtColor(a,cv2.COLOR_RGBA2BGR),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA))
