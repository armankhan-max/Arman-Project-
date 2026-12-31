# Antarctica scenes: polar maps, ship in ice, crevasse, buried tent, whiteout, ice drilling, title; plus transitions
import eng as e, numpy as np, cv2, skia, math, random, json, functools
import fast
from eng import *
import sys; sys.path.insert(0,f'{S}/tools'); from maps import ps
LG=lambda p0,p1,cs:skia.Paint(Shader=skia.GradientShader.MakeLinear([p0,p1],cs))
RG=lambda x,y,r,cs:skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r,cs))
FULL=skia.Rect.MakeWH(W,H)
@functools.lru_cache(16)
def cbF(seed,h,tone):
    a=fast._np(fast.fogtex0(seed)); al=cv2.resize(a[...,3],(2600,int(h)),interpolation=cv2.INTER_LINEAR); r=np.empty((int(h),2600,4),np.uint8); r[...,0:3]=tone; r[...,3]=al; return rgbaimg(r)
def cloudbank(c,T,y,h,al,sp,seed,tone=(150,166,190)):
    im=cbF(seed,h,tuple(tone)); w=2600; off=(T*sp)%w; p=skia.Paint(Alphaf=clamp(al))
    for k in(-1,0,1):
        x=round(k*w+off-300)
        if x<W and x+w>0: c.drawImage(im,x,round(y),skia.SamplingOptions(),p)
e.cloudbank=cloudbank
# ---- polar map
MM=None
@functools.lru_cache(4)
def pmap(k,night=False):
    a=cv2.imread(f'{A}/maps/{k}.jpg').astype(np.float32); n=a.shape[0]
    if k=='ant':
        l=a.mean(2); sea=np.clip(a/255*1.9,0,1); land=np.clip((l-150)/90,0,1)[...,None]; b=cv2.GaussianBlur(l,(0,0),9); d=np.clip((l-b)/60+.62,0,1)[...,None]
        o=sea*np.array([.42,.36,.30],np.float32)*(1-land)+land*d*np.array([.98,.90,.82],np.float32)*.92
    else:
        l=a.mean(2); b=cv2.GaussianBlur(cv2.resize(l,(600,600),interpolation=cv2.INTER_AREA),(0,0),12); b=cv2.resize(b,(n,n)); base=np.clip((b-60)/185,0,1)**1.8; hp=np.clip((l-b)/42,-1,1)
        v=np.clip(.10+.50*base+hp*.30,0,1)[...,None]; o=v*np.array([1.02,.90,.80],np.float32)
    if night: o=o*np.array([.50,.36,.27],np.float32)
    o=(np.clip(o,0,1)*255).astype(np.uint8)
    if k!='ant':
        t=np.minimum(np.arange(n),np.arange(n)[::-1])/(n*.14); al=np.clip(np.minimum.outer(t,t),0,1); al=al*al*(3-2*al); o=np.dstack([o,(al*255).astype(np.uint8)])
    return toimg(o,True)
def sc_amap(c,t,d,sh,X):
    global MM
    MM=MM or json.load(open(f'{A}/maps/meta.json')); lo0,la0,w0=sh['a']; lo1,la1,w1=sh['b']; x0,y0=ps(lo0,la0); x1,y1=ps(lo1,la1)
    mt=sh.get('mt',min(d*.75,3.0)); u=eio(t/mt); u=.07*(t/d)+.93*u; hw=math.exp(math.log(w0)+(math.log(w1)-math.log(w0))*u); pu=u if abs(w0-w1)<1 else (w0-hw)/(w0-w1); cx=x0+(x1-x0)*pu; cy=y0+(y1-y0)*pu; ppm=W/2/(hw*1000)
    rot=sh.get('rot',0)+(sh.get('spin',3)*(t/d)); XY=lambda x,y:(W/2+(x-cx)*ppm,H/2-(y-cy)*ppm); c.clear(col(3,6,14)); c.save(); c.translate(W/2,H/2); c.rotate(rot); c.translate(-W/2,-H/2)
    for k in ['ant']+([sh['reg']] if sh.get('reg') else []):
        m=MM[k]; q0=XY(m['cx']-m['h'],m['cy']+m['h']); q1=XY(m['cx']+m['h'],m['cy']-m['h']); al=1 if k=='ant' else clamp((m['h']/1000*2.6-hw)/(m['h']/1000))
        if al>0: c.drawImageRect(pmap(k,bool(sh.get('night'))),skia.Rect.MakeLTRB(*q0,*q1),SAMP,skia.Paint(Alphaf=al))
    LL=lambda p:XY(*ps(p[0],p[1]))
    for pi,(path,colr) in enumerate([(sh.get('path'),(255,196,150)),(sh.get('path2'),(255,70,50))]):
        if not path: continue
        q=eio((t-sh.get('pt' if pi==0 else 'pt2',.4))/sh.get('pd',2.0)); pts=[LL(p) for p in path]; sg=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; Lf=sum(sg)*q; pa=skia.Path(); pa.moveTo(*pts[0]); en=pts[0]
        for i,s in enumerate(sg):
            k=min(1,Lf/s) if s else 1; en=(pts[i][0]+(pts[i+1][0]-pts[i][0])*k,pts[i][1]+(pts[i+1][1]-pts[i][1])*k); pa.lineTo(*en); Lf-=s
            if Lf<=0: break
        if q>0:
            c.drawPath(pa,skia.Paint(Color=col(255,80,30,.5),Style=skia.Paint.kStroke_Style,StrokeWidth=15,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,8)))
            c.drawPath(pa,skia.Paint(Color=col(*colr),Style=skia.Paint.kStroke_Style,StrokeWidth=5,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap)); c.drawCircle(*en,8,P(0xFFFFFFFF))
    M=c.getTotalMatrix(); c.restore(); e.vignette(c,1.0); e.fog(c,t+sh['i'],.10,0,1080,26,sh['i']%3)
    for p in sh.get('pins',[]):
        t0=p[3] if len(p)>3 else .5; side=p[4] if len(p)>4 else 1
        if t<t0: continue
        x,y=LL(p); a=math.radians(rot); x,y=W/2+(x-W/2)*math.cos(a)-(y-H/2)*math.sin(a),H/2+(x-W/2)*math.sin(a)+(y-H/2)*math.cos(a); k=eo((t-t0)/.35); r=((t-t0)%1.6)/1.6
        c.drawCircle(x,y,10+80*r,skia.Paint(Color=col(255,70,50,.85*(1-r)),Style=skia.Paint.kStroke_Style,StrokeWidth=3,AntiAlias=True)); c.drawCircle(x,y,20*k,P(col(255,50,35,.55))); c.drawCircle(x,y,9*k,P(0xFFFFFFFF))
        if p[2]: im=textimg(p[2],'Inter',42,700,0xFFFFFFFF,3,True); c.drawImage(im,(x+4 if side>0 else x-im.width()-4),y-im.height()/2,LIN,skia.Paint(Alphaf=k))
# ---- shared drawing
def person(c,x,y,s,colr):
    p=P(colr); c.save(); c.translate(x,y); c.scale(s*.86,s*1.12)
    q=skia.Path(); q.moveTo(-9,-101); q.cubicTo(-4,-110,8,-109,11,-99); q.cubicTo(13,-92,11,-86,8,-82); q.cubicTo(17,-79,19,-70,19,-60); q.lineTo(22,-42); q.cubicTo(22,-37,17,-36,16,-40); q.lineTo(14,-52); q.lineTo(15,-33); q.lineTo(12,-4); q.lineTo(17,0); q.lineTo(3,0); q.lineTo(1,-30); q.lineTo(-2,-30); q.lineTo(-5,0); q.lineTo(-17,0); q.lineTo(-13,-5); q.lineTo(-15,-33); q.lineTo(-14,-52); q.lineTo(-17,-39); q.cubicTo(-19,-35,-24,-37,-22,-43); q.lineTo(-18,-62); q.cubicTo(-18,-72,-15,-79,-8,-82); q.cubicTo(-13,-88,-13,-96,-9,-101); q.close(); c.drawPath(q,p)
    c.restore()
def mtn(c,seed,y,a,shade,sharp=.0,x0=-120,x1=2060):
    r=random.Random(seed); ph=[r.random()*6.28 for _ in range(9)]; p=skia.Path(); p.moveTo(x0,1400)
    for x in range(x0,x1,8): v=sum(a/(k+1)*math.sin(x*.0019*(k+1)**1.5+ph[k]) for k in range(9)); v2=-abs(sum(a*.9/(k+1)*math.sin(x*.0027*(k+1)**1.6+ph[-k-1]) for k in range(7))); p.lineTo(x,y+v*(1-sharp)+v2*sharp)
    p.lineTo(x1,1400); p.close(); c.drawPath(p,P(col(*shade)))
def aurora(c,T,al=1.,y=120):
    for b in range(3):
        for i in range(54):
            x=i*38-40; q=math.sin(x*.0032+T*.22+b*1.7)+.5*math.sin(x*.0081-T*.31+b); yy=y+b*46+90*q; h=250+90*math.sin(x*.011+T*.6+b); a=al*(.10+.07*math.sin(x*.02+T*.9+b*2))
            if a>0: c.drawRect(skia.Rect.MakeXYWH(x,yy,39,h),LG((x,yy),(x,yy+h),[col(60,255,170,0),col(80,240,170,a),col(90,120,230,a*.35),col(60,60,160,0)]))
def tent(c,x,y,s,colr=(8,10,14),glow=0):
    c.save(); c.translate(x,y); c.scale(s,s); p=skia.Path(); p.moveTo(-95,0); p.lineTo(-6,-150); p.lineTo(6,-150); p.lineTo(95,0); p.close()
    if glow: c.drawCircle(0,-50,240,RG(0,-50,240,[col(255,170,70,.45*glow),col(255,150,60,0)]))
    c.drawPath(p,P(col(*colr)))
    if glow: c.drawPath(p,RG(0,-40,120,[col(255,190,90,.85*glow),col(150,70,20,.35*glow)]))
    c.drawLine(0,-150,-18,-172,skia.Paint(Color=col(*colr),StrokeWidth=5,AntiAlias=True)); c.drawLine(0,-150,18,-172,skia.Paint(Color=col(*colr),StrokeWidth=5,AntiAlias=True)); c.restore()
def drift(c,y,amp,ph,shade,T=0):
    p=skia.Path(); p.moveTo(-50,1200); [p.lineTo(x,y+amp*math.sin(x*.0024+ph)+amp*.35*math.sin(x*.0071+ph*2)) for x in range(-50,1980,20)]; p.lineTo(1980,1200); p.close(); c.drawPath(p,P(col(*shade)))
def sc_atitle(c,t,d,sh,X):
    q=t/d; T=t+4; c.drawRect(FULL,LG((0,0),(0,H),[col(5,9,18),col(22,36,56),col(70,92,116)])); e.stars(c,4,240,560); aurora(c,T,.9,60); c.save(); z=1.02+.08*q; c.translate(960,760); c.scale(z,z); c.translate(-960,-760)
    mtn(c,5,640,150,(58,74,96),.75); cloudbank(c,T,520,420,.5,24,1,(150,170,195)); mtn(c,9,770,120,(30,40,56),.8); cloudbank(c,T,620,420,.45,-34,2,(140,160,186)); drift(c,900,22,1.2,(14,19,28)); tent(c,1370,912,.62,(6,8,12),.8+.2*math.sin(T*7)*.4); c.restore(); snow(c,T,240,1.6,.75,5,620); e.vignette(c,1.05); scratches(c,t)
    if sh.get('title',True):
        a=sh.get('ta',.5); k=sm(t,a,a+.5); fl=1 if t>a+.75 or int(t*20)%3 else .35; dtext(c,'THE HORRORS OF',W/2,375,52,'Inter',500,col(226,230,236),22,k*fl,1); k2=sm(t,a+.35,a+.7)
        dtext(c,'ANTARCTICA',W/2,520,215,'Inter',800,col(240,243,248),14,k2*fl,1.12-.12*eo((t-a-.35)/.6)+.02*q)
        if t>a+1.1: ww=760*eo((t-a-1.1)/.6); c.drawRect(skia.Rect.MakeXYWH(W/2-ww/2,665,ww,4),P(col(205,38,32)))
def ship(c,x,y,s,colr,lights=1):
    p=P(col(*colr)); L_=lambda *a,w=4:c.drawLine(*a,skia.Paint(Color=col(*colr),StrokeWidth=w,AntiAlias=True)); c.save(); c.translate(x,y); c.scale(s,s); c.rotate(-4); q=skia.Path(); q.moveTo(-260,-52); q.lineTo(-240,30); q.lineTo(210,30); q.quadTo(250,-10,300,-66); q.lineTo(210,-46); q.lineTo(-180,-42); q.lineTo(-190,-62); q.close(); c.drawPath(q,p); L_(290,-62,400,-100,w=6)
    for mx,h in ((-150,300),(20,360),(165,320)):
        L_(mx,-40,mx,-40-h,w=8)
        for f,wd in ((.45,78),(.68,62),(.88,44)): L_(mx-wd,-40-h*f,mx+wd,-40-h*f,w=5)
        L_(mx,-40-h,mx-70,-40,w=1.6); L_(mx,-40-h,mx+70,-40,w=1.6)
    L_(165,-360,395,-100,w=1.8); L_(20,-400,165,-360,w=1.6); L_(-150,-340,20,-400,w=1.6); L_(-150,-340,-250,-60,w=1.6); c.drawRect(skia.Rect.MakeXYWH(-80,-92,26,52),p)
    if lights:
        for lx in (-205,-120,90): c.drawCircle(lx,-24,60,RG(lx,-24,60,[col(255,180,80,.7*lights),col(255,160,60,0)])); c.drawRect(skia.Rect.MakeXYWH(lx-6,-30,12,11),P(col(255,214,140,lights)))
    c.restore()
def floes(c,y0,seed,T,dark=1.):
    r=random.Random(seed)
    for i in range(70):
        k=i/70; y=y0+(1100-y0)*k**1.5; s=30+190*k; x=r.random()*2100-90; p=skia.Path(); n=6; [ (p.moveTo if j==0 else p.lineTo)(x+math.cos(j*6.283/n+r.random()*.6)*s*(1+.5*r.random()),y+math.sin(j*6.283/n+r.random()*.6)*s*.22) for j in range(n)]; p.close(); v=.5+.5*r.random(); g=(.55+.6*k)*dark
        c.drawPath(p,P(col(min(255,92*v*g+30),min(255,112*v*g+36),min(255,138*v*g+46)))); 
def sc_ship(c,t,d,sh,X):
    T=t+sh['i']*2; q=t/d; n=sh.get('dark',.6); c.drawRect(FULL,LG((0,0),(0,760),[col(5+20*(1-n),8+26*(1-n),18+36*(1-n)),col(20+90*(1-n),32+92*(1-n),52+90*(1-n))])); 
    if n>.5: e.stars(c,7,230,620); aurora(c,T,sh.get('aur',.8),60)
    if 'sun' in sh: sy=520+230*eio(q)*sh['sun']; c.drawCircle(1380,sy,620,RG(1380,sy,620,[col(255,140,60,.75*(1-.7*q)),col(200,60,30,.2),col(120,40,30,0)])); c.drawCircle(1380,sy,52,P(col(255,214,160)))
    c.save(); z=sh.get('z',1.)*(1.03+.09*q); c.translate(960,700); c.scale(z,z); c.translate(-960,-700); mtn(c,21,690,50,(26+40*(1-n),36+46*(1-n),54+50*(1-n)),.6); cloudbank(c,T,520,300,.4,20,1,(120,140,170)); c.drawRect(skia.Rect.MakeXYWH(-200,715,2400,700),P(col(20+30*(1-n),28+34*(1-n),42+38*(1-n)))); floes(c,722,3,T,.75+.5*(1-n)); ship(c,900,770,1.15,(6,8,12),sh.get('lights',1)*(.8+.2*math.sin(T*6)))
    r=random.Random(5)
    for i in range(26): x=600+i*24+r.random()*16; s=16+30*r.random(); p=skia.Path(); p.moveTo(x-s,812); p.lineTo(x-s*.2,796-s*.7); p.lineTo(x+s,814); p.close(); v=r.random(); c.drawPath(p,P(col(60+40*v,76+44*v,98+48*v)))
    if sh.get('body'):
        pass
    c.restore(); snow(c,T,150,1.2,.6,6,420); e.vignette(c,1.05)
def sc_under(c,t,d,sh,X):
    """body sinking under the ice, ship hull above"""
    T=t+2; q=t/d; c.drawRect(FULL,LG((0,0),(0,H),[col(48,92,112),col(12,34,52),col(2,6,14)])); c.save(); z=1.02+.08*q; c.translate(960,300); c.scale(z,z); c.translate(-960,-300)
    p=skia.Path(); p.moveTo(-60,-60); [p.lineTo(x,150+26*math.sin(x*.011)+15*math.sin(x*.031+1)) for x in range(-60,1990,16)]; p.lineTo(1990,-60); p.close(); c.drawPath(p,LG((0,0),(0,190),[col(190,212,222),col(96,140,158)])); hp=skia.Path(); hp.moveTo(180,60); hp.quadTo(420,330,980,300); hp.quadTo(1200,280,1290,60); hp.close(); None if sh.get('nobody') else c.drawPath(hp,P(col(6,10,16)))
    c.drawPath((lambda g:(g.moveTo(1420,150),g.lineTo(1560,150),g.lineTo(1880,1200),g.lineTo(1150,1200),g.close(),g)[-1])(skia.Path()),LG((0,140),(0,1050),[col(190,235,245,.42),col(120,180,200,0)]))
    y=330+300*eio(q*.9); sw=math.sin(T*.8)*7; c.save(); c.translate(1490+sw,y+260); c.rotate(math.sin(T*.6)*5); None if sh.get('nobody') else person(c,0,0,2.7,col(4,8,14)); c.restore(); c.restore(); r=random.Random(3)
    for i in range(70): x=(r.random()*W+math.sin(T*.5+i)*18)%W; yy=(r.random()*1080-T*(10+24*r.random()))%1080; c.drawCircle(x,yy,1+3*r.random(),P(col(200,230,240,.22)))
    e.vignette(c,1.15)
def sc_crev(c,t,d,sh,X):
    """cross-section crevasse. mode: fall (sledge+dogs+man drop), rope (man dangling, up=fraction climbed), still"""
    T=t+1; q=t/d; m=sh.get('mode','fall'); t0=sh.get('t0',.5); c.drawRect(FULL,LG((0,0),(0,430),[col(66,82,102),col(150,166,180)])); mtn(c,31,400,40,(112,130,148),.5); c.save(); z=sh.get('z',1.)*(1.02+.06*q); cam=sh.get('cam',0)*eio(q); c.translate(960,430); c.scale(z,z); c.translate(-960,-430-cam)
    g=LG((0,400),(0,2300),[col(206,220,230),col(96,142,176),col(28,58,92),col(6,14,28)]); c.drawRect(skia.Rect.MakeXYWH(-300,420,2600,2600),g); r=random.Random(12)
    for i in range(34): y=470+i*56+r.random()*22; c.drawLine(-300,y,2300,y+r.uniform(-30,30),skia.Paint(Color=col(255,255,255,.10),StrokeWidth=2+r.random()*4,AntiAlias=True))
    L1=[];R1=[]
    for i in range(48): y=405+i*52; wd=150+20*math.sin(i*.8)-i*1.5; o=40*math.sin(i*.33); L1.append((960-wd+o+r.uniform(-14,14),y)); R1.append((960+wd+o+r.uniform(-14,14),y))
    p=skia.Path(); p.moveTo(*L1[0]); [p.lineTo(*v) for v in L1[1:]]; [p.lineTo(*v) for v in R1[::-1]]; p.close(); c.drawPath(p,LG((0,400),(0,1500),[col(58,104,142),col(14,34,60),col(1,3,8)]))
    for side in (L1,R1):
        pp=skia.Path(); pp.moveTo(*side[0]); [pp.lineTo(*v) for v in side[1:]]; c.drawPath(pp,skia.Paint(Color=col(210,234,246,.45),Style=skia.Paint.kStroke_Style,StrokeWidth=5,AntiAlias=True))
    if m=='fall':
        k=max(0,t-t0); fy=640*k*k; br=skia.Path(); br.moveTo(790,414); br.quadTo(960,446,1140,414); br.lineTo(1140,440); br.quadTo(960,470,790,440); br.close()
        if k<=0: c.drawPath(br,P(col(222,232,240)))
        else:
            for i in range(26): x=800+i*13; vy=fy*(.7+.5*r.random()); s=8+20*r.random(); c.save(); c.translate(x+r.uniform(-20,20)*k,425+vy); c.rotate(k*r.uniform(-300,300)); c.drawRect(skia.Rect.MakeXYWH(-s/2,-s/2,s,s*.6),P(col(214,226,236))); c.restore()
        x=960-(0 if k else (t0-t)*60); c.save(); c.translate(x,415+fy*1.05); c.rotate(-55*min(1,k*1.4)); K_=col(6,9,14); person(c,-20,0,1.15,K_); c.drawRoundRect(skia.Rect.MakeXYWH(-180,-46,130,34),6,6,P(K_)); c.drawLine(-190,-6,-30,-6,skia.Paint(Color=K_,StrokeWidth=6,AntiAlias=True)); 
        for i in range(3): dx=46+i*48; c.drawOval(skia.Rect.MakeXYWH(dx,-38,40,17),P(K_)); c.drawCircle(dx+42,-38,8,P(K_)); [c.drawLine(dx+a,-24,dx+a,0,skia.Paint(Color=K_,StrokeWidth=4,AntiAlias=True)) for a in (6,33)]
        c.restore()
    if m in('rope','climb'):
        L_=250 if m=='rope' else 250-235*eio(q); L_+= (0 if not sh.get('again') else 0); a=math.sin(T*1.3)*(5 if m=='rope' else 3); 
        if sh.get('again') and t>sh['again']: L_=clamp((t-sh['again'])/.35)*290+15
        c.drawRoundRect(skia.Rect.MakeXYWH(1150,372,150,40),6,6,P(col(6,9,14))); c.drawLine(1150,404,1000,416,skia.Paint(Color=col(16,14,12),StrokeWidth=4,AntiAlias=True)); c.save(); c.translate(980,416); c.rotate(a); c.drawLine(0,0,0,L_,skia.Paint(Color=col(224,206,170),StrokeWidth=4,AntiAlias=True)); person(c,0,L_+112,1.3,col(4,7,12)); c.restore()
    if m=='look': 
        for i,x in enumerate((742,700)): person(c,x,418,1.15,col(6,9,14))
        yy=1080; c.drawPath((lambda g:(g.moveTo(1110,yy),g.lineTo(1040,yy+6),g.lineTo(1050,yy+30),g.lineTo(1130,yy+36),g.close(),g)[-1])(skia.Path()),P(col(150,190,215))); c.drawOval(skia.Rect.MakeXYWH(1052,yy-22,46,20),P(col(3,5,9))); c.drawCircle(1054,yy-24,9,P(col(3,5,9)))
    c.restore(); snow(c,T,90,1.2,.6,8,520); e.vignette(c,1.0)
def sc_buried(c,t,d,sh,X):
    """tent slowly buried, layers of snow rise above it"""
    T=t+sh['i']; q=t/d; b=sh.get('b0',0)+(sh.get('b1',1)-sh.get('b0',0))*eio(q); n=sh.get('night',.3); c.drawRect(FULL,LG((0,0),(0,H),[col(30*(1-n)+6,40*(1-n)+10,56*(1-n)+18),col(120*(1-n)+20,136*(1-n)+30,152*(1-n)+44)])); c.save(); z=1.03+.05*q; c.translate(960,620); c.scale(z,z); c.translate(-960,-620); mtn(c,44,520,44,(int(78*(1-n))+16,int(92*(1-n))+22,int(108*(1-n))+32),.4); cloudbank(c,T,380,360,.6,50,1,(170,184,200))
    base=700; top=base-20-0*b; sink=430*max(0,b-.35)/.65 if b>.35 else 0
    drift(c,base-30,16,.6,(176*(1-n)+24,190*(1-n)+34,206*(1-n)+48)); tent_y=base+30+sink; 
    if b<=.35: tent(c,960,base+24,1.9,(12,15,20),sh.get('glow',0)*(.8+.2*math.sin(T*8))); drift(c,base+24-150*b/.35*.9,16,2.1,(196*(1-n)+22,208*(1-n)+30,222*(1-n)+42))
    else:
        c.drawRect(skia.Rect.MakeXYWH(-60,base-10,2100,800),LG((0,base),(0,1100),[col(170,196,214),col(70,112,146),col(18,38,62)]))
        for i in range(12): y=base+20+i*36+(sink*.9)%36; c.drawLine(-60,y,2000,y+8*math.sin(i),skia.Paint(Color=col(255,255,255,.12),StrokeWidth=3,AntiAlias=True))
        c.drawRect(skia.Rect.MakeXYWH(-60,base-16,2100,14),P(col(214,226,236))); tent(c,960+sh.get('dx',0)*q,min(tent_y+110,1000),1.35,(6,10,18),sh.get('glow',0)*(.8+.2*math.sin(T*8))); [c.drawRoundRect(skia.Rect.MakeXYWH(960+sh.get('dx',0)*q-86+i*62,min(tent_y+110,1000)-22,50,15),7,7,P(col(70,92,116))) for i in range(3) if sh.get('bodies')]
    if sh.get('men') and b<=.35: [person(c,x,base+40,1.5,col(8,10,14)) for x in (560,650,1330)]
    c.restore(); snow(c,T,260,1.9,.8,5,900); cloudbank(c,T,560,520,.45,240,0,(200,210,222)); e.vignette(c,1.0)
def sc_white(c,t,d,sh,X):
    """sector whiteout: flat horizon, mountain slope hidden; rev reveals it"""
    T=t+1; q=t/d; rv=sh.get('rev'); k=sm(t,rv,rv+.7) if rv is not None else 0; c.drawRect(FULL,LG((0,0),(0,H),[col(206,214,222),col(232,236,240),col(216,223,230)])); c.save(); z=1.02+.20*q; c.translate(960,540); c.scale(z,z); c.translate(-960,-540); c.drawRect(skia.Rect.MakeXYWH(-300,536,2600,3),P(col(170,180,192,.55*(1-k))))
    r=random.Random(5)
    for i in range(26): y=560+(i/26)**2*520; x=r.random()*W; c.drawLine(x,y,x+60+r.random()*260*(y/700),y+2,skia.Paint(Color=col(180,190,202,.35),StrokeWidth=2,AntiAlias=True))
    if k:
        p=skia.Path(); p.moveTo(-300,760); [p.lineTo(x,760-900*math.exp(-((x-960)/620)**2)+14*math.sin(x*.05)+20*math.sin(x*.021)) for x in range(-300,2300,16)]; p.lineTo(2300,1300); p.lineTo(-300,1300); p.close(); c.drawPath(p,LG((0,-150),(0,1000),[col(34,44,58,k),col(92,112,134,k)]))
        for i in range(60): x=r.uniform(100,1820); y0=770-900*math.exp(-((x-960)/620)**2); y=y0+r.random()*(1000-y0); c.drawLine(x,y,x+r.uniform(-60,60),y+40+90*r.random(),skia.Paint(Color=col(20,28,40,.28*k),StrokeWidth=3+5*r.random(),AntiAlias=True))
    c.restore(); cloudbank(c,T,-60,560,.5*(1-.6*k),50,1,(240,243,246))
    if sh.get('win',1): 
        wp=skia.Path(); wp.setFillType(skia.PathFillType.kEvenOdd); wp.addRect(FULL); 
        for pts in ([(110,70),(930,30),(930,700),(20,760)],[(990,30),(1810,70),(1900,760),(990,700)]): wp.moveTo(*pts[0]); [wp.lineTo(*v) for v in pts[1:]]; wp.close()
        c.drawPath(wp,P(col(9,11,15))); al=sh.get('alarm',0); r=random.Random(3)
        for i in range(60): x=300+r.random()*1320; y=830+r.random()*190; b=(T*1.7+r.random()*3)%3<2.4; c.drawCircle(x,y,3.6,P(col(*r.choice([(255,180,70),(80,200,255),(120,255,150)]),.75 if b else .2)))
        if al: c.drawRect(FULL,P(col(210,20,10,.20*(.5+.5*math.sin(T*14)))))
        for x in (560,1370): c.drawRoundRect(skia.Rect.MakeXYWH(x-130,800,260,420),60,60,P(col(3,4,7))); c.drawCircle(x,740,74,P(col(3,4,7)))
    e.vignette(c,.85)
def sc_drill(c,t,d,sh,X):
    """cut through 2.5 miles of ice down to the lake"""
    T=t+1; q=t/d; u=eio(t/(d*.85)) if not sh.get('fix') else 1; D=3400; cam=D*u; c.clear(col(4,8,16)); c.save(); c.translate(0,-cam); c.drawRect(skia.Rect.MakeXYWH(0,-200,W,800),LG((0,0),(0,520),[col(6,10,22),col(60,84,112)])); e.stars(c,5,120,360); K_=col(8,10,14)
    c.drawRect(skia.Rect.MakeXYWH(700,420,250,100),P(K_)); c.drawRect(skia.Rect.MakeXYWH(980,440,140,80),P(K_)); c.drawRect(skia.Rect.MakeXYWH(952,250,16,270),P(K_)); [c.drawRect(skia.Rect.MakeXYWH(x,460,16,16),P(col(255,205,120))) for x in (730,780,830,1010,1060)]
    c.drawRect(skia.Rect.MakeXYWH(0,518,W,D+100),LG((0,518),(0,D+600),[col(206,222,232),col(110,160,190),col(40,84,122),col(12,30,54)])); r=random.Random(9)
    for i in range(80): y=560+i*44; c.drawLine(0,y,W,y+r.uniform(-16,16),skia.Paint(Color=col(255,255,255,.05+.10*r.random()),StrokeWidth=1+5*r.random(),AntiAlias=True))
    by=518+(D+60)*(u if not sh.get('fix') else 1); c.drawRect(skia.Rect.MakeXYWH(955,518,10,by-518),P(col(6,14,24))); c.drawRect(skia.Rect.MakeXYWH(950,by-70,20,70),P(col(230,150,60))); ly=518+D+60
    p=skia.Path(); p.moveTo(0,ly+30); [p.lineTo(x,ly+22*math.sin(x*.004)+8*math.sin(x*.017)) for x in range(0,1941,20)]; p.lineTo(1940,ly+900); p.lineTo(0,ly+900); p.close(); c.drawPath(p,LG((0,ly),(0,ly+700),[col(26,92,110),col(6,26,44),col(1,4,10)]))
    for i in range(40): c.drawCircle((r.random()*W+math.sin(T+i)*12),ly+60+(r.random()*500-T*20)%500,1.5+3*r.random(),P(col(160,230,240,.35)))
    if sh.get('rush') and t>sh['rush']: k=eo((t-sh['rush'])/1.2); c.drawRect(skia.Rect.MakeXYWH(948,ly-900*k,24,900*k),P(col(90,220,235,.9))); c.drawCircle(960,ly-900*k,80,RG(960,ly-900*k,80,[col(150,240,250,.8),col(90,220,235,0)]))
    c.restore()
    if sh.get('count',1): mi=2.5*clamp((by-518)/(D+60)); dtext(c,f'{mi:.1f} MILES DOWN',430,540,64,'Inter',700,0xFFFFFFFF,3,sm(t,.3,.6))
    e.vignette(c,1.0)
def sc_plane2(c,t,d,sh,X):
    """white DC-10 style plane in daylight over ice"""
    T=t+sh['i']; q=t/d; c.drawRect(FULL,LG((0,0),(0,H),[col(66,92,122),col(168,186,202),col(214,222,230)])); mtn(c,61,650,150,(122,142,162),.7); cloudbank(c,T,470,420,.7,40,1,(226,232,238)); mtn(c,64,840,70,(196,208,218),.5); s=1.25+.15*q; x=700+260*q; y=430+math.sin(T*1.2)*7+sh.get('desc',0)*160*q; rot=-1.5+sh.get('desc',0)*7
    e.plane(c,x-2,y-5,s,rot,col(240,244,248)); e.plane(c,x,y,s,rot,col(38,48,64)); cloudbank(c,T,740,420,.8,190,2,(236,240,244)); e.vignette(c,.9)
def sc_erupt(c,t,d,sh,X):
    """profile of route: plane line towards mountain"""
    T=t+1; q=t/d; c.drawRect(FULL,LG((0,0),(0,H),[col(8,13,24),col(30,44,64)])); g=sh.get('g',1); p=skia.Path(); p.moveTo(700,900); [p.lineTo(x,900-560*math.exp(-((x-1430)/300)**2)+8*math.sin(x*.06)) for x in range(700,1960,12)]; p.lineTo(1960,1100); p.lineTo(700,1100); p.close(); c.drawPath(p,LG((0,330),(0,950),[col(214,226,236),col(70,94,120)])); c.drawRect(skia.Rect.MakeXYWH(-10,896,1950,200),P(col(120,142,164)))
    c.drawCircle(1430,335,160,RG(1430,335,160,[col(255,110,50,.35),col(255,90,40,0)])); cloudbank(c,T,120,300,.35,30,1); y=770; xe=1120*eio(t/(d*.9)); [c.drawLine(x,y,x+16,y,skia.Paint(Color=col(255,210,170,.9),StrokeWidth=4)) for x in range(60,int(60+xe),32)]; e.plane(c,60+xe,y-6,.22,0,col(255,255,255)); dtext(c,'12,448 FT',1430,270,44,'Inter',700,0xFFFFFFFF,3,sm(t,.3,.6)); dtext(c,'1,467 FT',300,700,44,'Inter',700,col(255,120,90),3,sm(t,.7,1.)); e.vignette(c,.9)
def sc_bug(c,t,d,sh,X):
    """green computer screen, coordinates change"""
    T=t; q=t/d; c.clear(col(3,8,6)); c.save(); z=1.03+.07*q; c.translate(960,540); c.scale(z,z); c.translate(-960,-540); t0=sh.get('t0',1.2); G=col(110,255,160); f=font('SpecialElite-Regular',50)
    L_=['AIR NEW ZEALAND   NAV COMPUTER','','WAYPOINT   MCMURDO','LAT        77 53.0 S','LONG       '+('164 48.0 E' if t<t0 or (t<t0+.5 and int(t*16)%2) else '166 58.0 E'),'',('' if t<t0+.6 else 'ROUTE UPDATED')]
    for i,s in enumerate(L_[:max(1,int(t/.09)+1)]): c.drawString(s,430,300+i*82,f,P(G if i!=4 or t<t0 else col(255,110,90)))
    for y in range(0,H,6): c.drawRect(skia.Rect.MakeXYWH(-100,y,2200,2),P(col(0,0,0,.35)))
    c.restore(); c.drawRect(FULL,RG(960,540,900,[col(60,255,140,.10),col(0,0,0,0)])); e.vignette(c,1.15)
def sc_ecg(c,t,d,sh,X):
    c.clear(col(3,6,8)); G=sh.get('c',(120,235,170)); xs=1920/3.2; bpm=sh.get('p0',.8); beats=[];x=.25
    while x<d+.5: beats.append(x); x+=bpm+(sh.get('p1',1.6)-bpm)*min(1,x/d)
    st=sh.get('stop',99); p=skia.Path(); on=False; w0=max(0,t-2.5)
    for i in range(0,1500,4):
        tt=w0+i/600
        if tt>t: break
        y=560
        if tt<st:
            for b in beats:
                u=tt-b
                if b<st and -.02<u<.42: y-= 34*math.exp(-((u-.03)/.02)**2)+ (300*math.exp(-((u-.12)/.013)**2)) - 90*math.exp(-((u-.155)/.012)**2) + 46*math.exp(-((u-.31)/.035)**2)
        (p.lineTo if on else p.moveTo)(160+i,y); on=True
    for gx in range(0,1921,64): c.drawLine(gx,0,gx,H,skia.Paint(Color=col(60,110,100,.16),StrokeWidth=1))
    for gy in range(0,1081,64): c.drawLine(0,gy,W,gy,skia.Paint(Color=col(60,110,100,.16),StrokeWidth=1))
    c.drawPath(p,skia.Paint(Color=col(*G,.45),Style=skia.Paint.kStroke_Style,StrokeWidth=16,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10))); c.drawPath(p,skia.Paint(Color=col(*G),Style=skia.Paint.kStroke_Style,StrokeWidth=5,AntiAlias=True)); e.vignette(c,1.1)
def sc_blood(c,t,d,sh,X):
    T=t+1; q=t/d; c.drawRect(FULL,LG((0,0),(0,H),[col(38,48,62),col(120,134,148)])); mtn(c,71,330,120,(52,46,44),.6); c.save(); z=sh.get('z',1.)*(1.02+.08*q); c.translate(960,520); c.scale(z,z); c.translate(-960,-520)
    r=random.Random(4); p=skia.Path(); p.moveTo(-200,1100); x=-200; p.lineTo(-200,300)
    while x<2150: x+=60+80*r.random(); p.lineTo(x,300+50*math.sin(x*.004)+r.uniform(-26,26))
    p.lineTo(2150,1100); p.close(); c.drawPath(p,LG((0,280),(0,900),[col(224,234,240),col(126,164,190),col(70,104,132)]))
    for i in range(46): x=r.uniform(-150,2100); c.drawLine(x,330+r.random()*80,x+r.uniform(-24,24),860,skia.Paint(Color=col(40,80,112,.28),StrokeWidth=2+7*r.random(),AntiAlias=True))
    c.drawRect(skia.Rect.MakeXYWH(-200,860,2500,400),P(col(150,170,186))); g=.35+.65*eo((t+.4)/(d*.8))
    c.save(); R2=random.Random(11); L_=[];n=26
    for i in range(n+1): u=i/n; L_.append((900-250*u**1.7-34*math.sin(u*9)*u+R2.uniform(-15,15),438+470*u))
    Rr=[]
    for i in range(n+1): u=i/n; Rr.append((985+170*u**.8+60*math.sin(u*7+.6)*u+R2.uniform(-15,15),452+456*u))
    fl=skia.Path(); fl.moveTo(*L_[0]); fl.quadTo(945,418,*Rr[0]); [fl.lineTo(*q_) for q_ in Rr]; [fl.lineTo(*q_) for q_ in L_[::-1]]; fl.close()
    at=lambda P_,y: P_[int(clamp((y-438)/470)*n)][0]
    c.clipRect(skia.Rect.MakeXYWH(0,0,1920,440+480*g),True); bl=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)
    c.drawPath(fl,skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,430),(0,900)],[col(176,84,44,.72),col(112,20,12,.97)]),AntiAlias=True,MaskFilter=bl))
    for i in range(420):
        u=r.random(); y0=446+r.random()**1.2*400; ln=40+150*r.random(); dk=r.random(); pp=skia.Path()
        for j in range(7): y=min(905,y0+ln*j/6); x=at(L_,y)+(at(Rr,y)-at(L_,y))*u; x+=3*math.sin(y*.05+i); (pp.lineTo if j else pp.moveTo)(x,y)
        cc=(58+60*dk,6+12*dk,5+8*dk) if r.random()<.6 else (190+40*dk,88+40*dk,52+26*dk); c.drawPath(pp,skia.Paint(Color=col(*cc,.08+.30*r.random()),Style=skia.Paint.kStroke_Style,StrokeWidth=2+15*r.random()**2,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.2)))
    for i in range(34): u=r.random(); k=(T*.22+r.random())%1; y=446+455*k; c.drawCircle(at(L_,y)+(at(Rr,y)-at(L_,y))*u,y,2.2,P(col(255,190,150,.5)))
    c.restore(); g=g*.99
    rr=470*g; bz=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)
    for ox,oy,wx,wy,cl in((-40,905,1.,.17,(92,14,10,.95)),(-230,930,.55,.11,(104,18,12,.9)),(210,940,.62,.12,(88,14,10,.9)),(-30,912,.62,.08,(140,34,20,.8))): c.drawOval(skia.Rect.MakeXYWH(960+ox-rr*wx,oy-rr*wy,rr*2*wx,rr*wy*2),skia.Paint(Color=col(*cl),AntiAlias=True,MaskFilter=bz))
    c.restore(); snow(c,T,90,.9,.5,8,300); e.vignette(c,1.05)
def sc_burn(c,t,d,sh,X):
    T=t+2; q=t/d; c.drawRect(FULL,LG((0,0),(0,H),[col(4,6,14),col(26,20,26)])); snow(c,T,60,.6,.3,3,200); z=1.02+.07*q; c.save(); c.translate(960,700); c.scale(z,z); c.translate(-960,-700)
    fk=.82+.12*math.sin(T*11)+.06*math.sin(T*23); c.drawRect(FULL,skia.Paint(Shader=skia.GradientShader.MakeRadial((960,640),760,[col(255,120,30,.60*fk),col(120,30,8,.25),col(0,0,0,0)],[0,.45,1])))
    c.drawRect(skia.Rect.MakeXYWH(-100,790,2200,500),LG((0,790),(0,1080),[col(150,84,50),col(26,24,34)])); r=random.Random(5)
    for lay,(cr,cg,cb,sc) in enumerate(((190,34,8,1.),(255,110,20,.72),(255,214,110,.42))):
        pt=skia.Paint(Color=col(cr,cg,cb,.62),AntiAlias=True,BlendMode=skia.BlendMode.kPlus,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16-4*lay))
        for i in range(26):
            x=690+i*21+r.uniform(-9,9); h=(330+230*r.random())*sc*(.75+.35*math.sin(T*(5+4*r.random())+i*1.7))*(1-abs(i-13)/19); w=30*sc+8; sw=26*math.sin(T*4+i); p=skia.Path(); p.moveTo(x-w,705); p.cubicTo(x-w,705-h*.5,x+sw*.3-6,705-h*.7,x+sw,705-h); p.cubicTo(x+sw*.3+8,705-h*.6,x+w,705-h*.4,x+w,705); p.close(); c.drawPath(p,pt)
    bk=P(col(7,7,11)); c.drawRect(skia.Rect.MakeXYWH(660,690,600,112),bk); p=skia.Path(); p.moveTo(630,694); p.lineTo(700,640); p.lineTo(860,652); p.lineTo(905,690); p.lineTo(1010,678); p.lineTo(1060,636); p.lineTo(1215,640); p.lineTo(1290,694); p.close(); c.drawPath(p,bk)
    for i in range(6): c.drawRect(skia.Rect.MakeXYWH(712+i*86,722,44,34),P(col(255,150+40*math.sin(T*9+i),50,.95)))
    c.drawRect(skia.Rect.MakeXYWH(1420,430,7,372),bk); c.drawRect(skia.Rect.MakeXYWH(300,728,230,74),bk); c.drawRect(skia.Rect.MakeXYWH(1560,744,260,60),bk); person(c,520,860,1.35,col(8,8,12)); person(c,600,872,1.4,col(8,8,12)); person(c,1370,864,1.35,col(8,8,12))
    for i in range(80): a=r.random(); v=60+190*r.random(); y=700-((T*v+a*700)%700); x=700+520*r.random()+40*math.sin(T*2+i)+(700-y)*.35; c.drawCircle(x,y,1.5+2*r.random(),P(col(255,170,70,clamp(y/600))))
    for i in range(14): k=(T*.12+i/14)%1; c.drawCircle(960+420*k+30*math.sin(i*3),600-560*k,60+170*k,skia.Paint(Color=col(16,14,18,.42*(1-k)),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,38)))
    c.restore(); snow(c,T,110,1.6,.5,8,700); e.vignette(c,1.1)
def sc_sea(c,t,d,sh,X):
    T=t; q=t/d; c.drawRect(FULL,LG((0,0),(0,H),[col(20,28,42),col(70,86,104)])); r=random.Random(8); x=0
    while x<1950: w=50+90*r.random(); h=150+430*r.random(); c.drawRect(skia.Rect.MakeXYWH(x,900-h,w-6,h+300),P(col(12,16,24))); [c.drawRect(skia.Rect.MakeXYWH(x+8+j*16,900-h+14+k*24,7,10),P(col(255,206,130,.7))) for j in range(int((w-16)//16)) for k in range(int(h//24)) if r.random()<.33]; x+=w
    y=900-190*eio(t/(d*.9)); 
    for i,(a,sp,al) in enumerate(((14,60,.75),(20,-44,.7),(26,80,.95))):
        p=skia.Path(); p.moveTo(-10,1200); [p.lineTo(xx,y+i*26+a*math.sin(xx*.006+T*sp*.03+i)+5*math.sin(xx*.021+T*2)) for xx in range(-10,1941,20)]; p.lineTo(1940,1200); p.close(); c.drawPath(p,P(col(16+i*7,52+i*8,78+i*8,al)))
    cloudbank(c,T,-40,420,.5,40,1,(120,134,152)); e.vignette(c,1.0)
for k,v in list(globals().items()):
    if k.startswith('sc_') and k!='sc_video': e.SC[k[3:]]=v
# ---- transitions, applied on the finished frame
fin0=e.finish
def trans(a,sh,t):
    tr=sh.get('tx')
    if tr=='whip' and t<.20:
        k=1-t/.20; n=int(170*k*k)|1; sg=1 if sh['i']%2 else -1; a=np.roll(a,int(sg*260*k*k),1); return cv2.blur(a,(max(1,n),1))
    if tr=='vwhip' and t<.20: k=1-t/.20; a=np.roll(a,int(170*k*k),0); return cv2.blur(a,(1,max(1,int(120*k*k)|1)))
    if tr=='glitch' and t<.24:
        r=random.Random(int(t*30)+sh['i']); a=a.copy(); o=int(26*(1-t/.24))+4; a[:,o:,0]=a[:,:-o,0].copy(); a[:,:-o,2]=a[:,o:,2].copy()
        for _ in range(7): y=r.randrange(0,H-90); h=r.randrange(12,90); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-120,120),1)
        return a
    if tr=='pop' and t<.16: k=1+.10*(1-t/.16)**2; M=np.float32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)
    return a
