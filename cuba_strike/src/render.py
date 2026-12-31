import sys,os,json,math,random,subprocess,hashlib,numpy as np,skia,cv2,soundfile as sf
cv2.setNumThreads(1)
HERE=os.path.dirname(os.path.abspath(__file__));S=os.environ['WORK'];W,H=1920,1080;FPS=int(os.environ.get('FPS','24'))
AMB=0xFFE9A13B;WHT=0xFFEEF1F5;RED=0xFFDC4B45;TEAL=0xFF5CC2D6;GREY=0xFF8E9BAA;INK=0xFF1E1B16;PAPER=0xFFEFE8D3
TF={k:skia.Typeface.MakeFromFile(f'{S}/ff/{v}.ttf') for k,v in dict(o='OswaldB',r='RC',m='Mono',s='SE').items()}
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ease(x): x=cl(x);return 1-(1-x)**3
def io(x): x=cl(x);return x*x*(3-2*x)
def col(c,a=1.): return (c&0xFFFFFF)|(int(((c>>24)&255)*cl(a))<<24)
def P(c,a=1.,st=None,blur=0,cap=False):
    p=skia.Paint(AntiAlias=True,Color=col(c,a))
    if st: p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(st)
    if cap: p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
_f={}
def font(k,s):
    s=round(s,1)
    if (k,s) not in _f:
        f=skia.Font(TF[k],s);f.setSubpixel(True);f.setEdging(skia.Font.Edging.kAntiAlias);_f[k,s]=f
    return _f[k,s]
def tw(t,k,s,ls=0): return font(k,s).measureText(t)+ls*max(0,len(t)-1)
def fit(t,k,s,mx,ls=0):
    w=tw(t,k,s,ls);return s if w<=mx else s*mx/w
def text(c,t,x,y,k,s,color,a=1.,al='l',ls=0,blur=0):
    if not t or a<=0.004: return
    if blur: return glow(c,t,x,y,k,s,color,a,al,blur)
    w=tw(t,k,s,ls);x0=x-(w/2 if al=='c' else w if al=='r' else 0);f=font(k,s);p=P(color,a,blur=blur)
    if not ls: c.drawString(t,x0,y,f,p);return
    g=f.textToGlyphs(t);ws=f.getWidths(g);xs=[];q=x0
    for z in ws: xs.append(q);q+=z+ls
    b=skia.TextBlobBuilder();b.allocRunPosH(f,g,xs,y);c.drawTextBlob(b.make(),0,0,p)
def mono(c,t,x,y,s,color,a=1.,al='l',mx=1700): 
    s*=1.25;ls=s*.13;w=tw(t,'m',s,ls)
    if w>mx: s*=mx/w;ls=s*.16
    text(c,t,x,y,'m',s,color,a,al,ls)
def wrap(t,k,s,mx):
    o=[];l=''
    for w in t.split():
        n=(l+' '+w).strip()
        if tw(n,k,s)>mx and l: o.append(l);l=w
        else: l=n
    return o+[l]
def grad(inner,outer,cx=.5,cy=.42,r=.75,seed=1,w=W,h=H):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);d=np.sqrt(((x/w-cx)*1.25)**2+(y/h-cy)**2)/r;d=np.clip(d,0,1)[...,None]
    im=np.array(inner,np.float32)*(1-d)+np.array(outer,np.float32)*d;im+=np.random.default_rng(seed).normal(0,1.3,(h,w,1))
    a=np.full((h,w,4),255,np.uint8);a[...,:3]=np.clip(im,0,255)[...,::-1];return skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=True)
LIN=skia.SamplingOptions(skia.FilterMode.kLinear)
BG=grad((24,37,52),(5,8,13));BGR=grad((52,22,24),(8,6,9));BGB=grad((44,38,30),(12,10,9))
v=np.zeros((H,W,4),np.uint8);yy,xx=np.mgrid[0:H,0:W];v[...,3]=np.clip((np.sqrt(((xx/W-.5)*1.15)**2+(yy/H-.5)**2)-.38)*330,0,190)
v[...,3]=np.maximum(v[...,3],np.clip((yy-(H-330))/330*185,0,185).astype(np.uint8))
VIG=skia.Image.fromarray(v,colorType=skia.kBGRA_8888_ColorType,copy=True)
SRC=skia.Paint(BlendMode=skia.BlendMode.kSrc)
def bgdraw(c,im,z): c.drawImage(im,0,0,skia.SamplingOptions(),SRC)
_sp={}
def sprite(color,soft):
    k=(color&0xFFFFFF,soft)
    if k not in _sp:
        y,x=np.mgrid[-1:1:96j,-1:1:96j];d=np.sqrt(x*x+y*y);a=np.clip((1-d)/max(soft,.05),0,1);a=a*a*(3-2*a);im=np.zeros((96,96,4),np.float32)
        for i,sh in enumerate((0,8,16)): im[...,i]=(color>>sh&255)*a
        im[...,3]=255*a;_sp[k]=skia.Image.fromarray(im.astype(np.uint8),colorType=skia.kBGRA_8888_ColorType,copy=True)
    return _sp[k]
class Cv:
    '''canvas proxy: soft blobs are drawn from cached sprites instead of a live blur'''
    def __init__(s,c): s.c=c
    def __getattr__(s,n): return getattr(s.c,n)
    def drawOval(s,r,p):
        if p.getMaskFilter() is None: return s.c.drawOval(r,p)
        g=min(r.width(),r.height())*.38+8;s.c.drawImageRect(sprite(p.getColor(),.9),skia.Rect.MakeXYWH(r.left()-g,r.top()-g,r.width()+2*g,r.height()+2*g),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=p.getAlphaf()))
    def drawCircle(s,x,y,r,p):
        if p.getMaskFilter() is None: return s.c.drawCircle(x,y,r,p)
        s.drawOval(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),p)
_gl={}
def glow(c,t,x,y,k,s,color,a,al,blur):
    s=round(s);key=(t,k,s,color,blur)
    if key not in _gl:
        if len(_gl)>60: _gl.clear()
        q=blur*3;w=tw(t,k,s);sf_=skia.Surface(int((w+2*q)/3)+2,int((s*1.5+2*q)/3)+2);cc=sf_.getCanvas();cc.scale(1/3,1/3);cc.drawString(t,q,q+s*1.1,font(k,s),P(color,1,blur=blur));_gl[key]=(sf_.makeImageSnapshot(),w,q)
    im,w,q=_gl[key];x0=x-(w/2 if al=='c' else w if al=='r' else 0);c.drawImageRect(im,skia.Rect.MakeXYWH(x0-q,y-q-s*1.1,im.width()*3,im.height()*3),LIN,skia.Paint(Alphaf=cl(a)))
_sh={}
def shadow(c,w,h,a):
    k=(int(w),int(h))
    if k not in _sh:
        if len(_sh)>20: _sh.clear()
        z=6;sf_=skia.Surface(int((w+160)/z),int((h+160)/z));cc=sf_.getCanvas();cc.scale(1/z,1/z);cc.drawRect(skia.Rect.MakeXYWH(80,80,w,h),P(0xFF000000,1,blur=22));_sh[k]=sf_.makeImageSnapshot()
    c.drawImageRect(_sh[k],skia.Rect.MakeXYWH(-70,-58,w+160,h+160),LIN,skia.Paint(Alphaf=a))
_sk={}
def dust(c,t,seed,n=26):
    r=random.Random(seed)
    for i in range(n):
        x=(r.random()*W+t*r.uniform(-14,14))%W;y=(r.random()*H-t*r.uniform(4,20))%H
        c.drawCircle(x,y,r.uniform(.8,2.4),P(0xFFBFD0E0,r.uniform(.05,.22)*(.6+.4*math.sin(t*1.3+i))))
def zoom(c,k,x=W/2,y=H/2): c.translate(x,y);c.scale(k,k);c.translate(-x,-y)
# ---------- maps
GEO={}
def geo(res):
    if res not in GEO:
        o=[]
        for f in json.load(open(f'{S}/geo/{res}_admin_0_countries.json'))['features']:
            g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
            for p in ps:
                a=np.array(p[0]);o.append((f['properties']['ADMIN'],a,a.min(0),a.max(0),[np.array(q) for q in p[1:]]))
        GEO[res]=o
    return GEO[res]
HAV=(-82.35,23.13);KW=(-81.78,24.55);MIA=(-80.19,25.76);GIT=(-75.15,19.95);PIG=(-81.12,22.08);CAR=(-66.9,10.5);DC=(-77.04,38.9);CN=(-81.7,23.17)
C_='Cuba'
MP={ # centre lon,lat,width deg,highlight,labels,focus,arcs
'cuba':(-79.6,21.6,13,[C_],[('HAVANA',HAV)],HAV,[]),
'havana':(-82.2,22.95,3.4,[C_],[('HAVANA',HAV)],HAV,[]),
'straits':(-81.2,24.5,8.4,[C_],[('HAVANA',HAV),('KEY WEST',KW),('MIAMI',MIA)],HAV,[(MIA,HAV)]),
'miami':(-80.6,25.9,6,['United States of America'],[('MIAMI',MIA)],MIA,[]),
'gitmo':(-76.2,20.4,6,[C_],[('GUANTÁNAMO BAY',GIT)],GIT,[]),
'pigs':(-81.6,20.9,10,[C_],[('BAY OF PIGS',PIG),('HAVANA',HAV)],PIG,[((-83.4,17.6),PIG),((-82.4,17.3),PIG),((-81.3,17.5),PIG)]),
'range':(-85,29,50,[C_],[('WASHINGTON',DC),('MIAMI',MIA),('HOUSTON',(-95.4,29.8))],(-80.9,22.6),[]),
'venezuela':(-73.5,15.6,30,[C_,'Venezuela'],[('CARACAS',CAR),('HAVANA',HAV)],HAV,[((-68,11.5),HAV),((-64.7,10.4),(-75.8,20.1))]),
'caracas':(-66.6,9.2,15,['Venezuela'],[('CARACAS',CAR)],CAR,[]),
'mexico':(-89,21,26,[C_,'Mexico'],[('HAVANA',HAV),('VERACRUZ',(-96.1,19.2))],HAV,[((-94.4,18.2),HAV)]),
'blockade':(-79.6,21.6,17,[C_],[('HAVANA',HAV)],HAV,[]),
'turkey':(-25,34,125,[C_,'Turkey'],[('HAVANA',HAV),('TURKEY',(33,39))],(33,39),[(HAV,(33,39))]),
'redsea':(43.5,17,28,['Yemen'],[('SANAA',(44.2,15.35)),('RED SEA',(38.6,20))],(43.3,12.8),[]),
'caribbean':(-73,18.5,30,[C_,'Jamaica','Trinidad and Tobago','Barbados','The Bahamas','Haiti','Belize','Guyana','Suriname','Saint Lucia','Grenada','Dominica','Antigua and Barbuda','Saint Vincent and the Grenadines','Saint Kitts and Nevis'],[('HAVANA',HAV)],HAV,[]),
'world':(-35,28,170,[C_,'United States of America'],[('HAVANA',HAV),('WASHINGTON',DC)],HAV,[(HAV,(-74,40.7)),(HAV,(-.1,51.5)),(HAV,(37.6,55.7)),(HAV,(-47.9,-15.8)),(HAV,(-58.4,-34.6))])}
MC={}
class Map:
    K=1.3
    def __init__(s,n):
        s.lon,s.lat,s.w,s.hl,s.lab,s.foc,s.arcs=MP[n];s.px=W/s.w;s.k=1/math.cos(math.radians(s.lat))
        K=s.K;sw,sh=int(W*K),int(H*K);surf=skia.Surface(sw,sh);c=surf.getCanvas()
        c.drawImageRect(grad((30,58,86),(15,29,45),r=.8,seed=3),skia.Rect.MakeWH(sw,sh),LIN)
        for i in range(-180,180,max(1,round(s.w/8))):
            x=s.xy((i,0))[0];x=(x-W/2)+sw/2;c.drawLine(x,0,x,sh,P(0xFF9FC3E0,.05,1.2))
        for i in range(-80,85,max(1,round(s.w/8))):
            y=s.xy((0,i))[1];y=(y-H/2)+sh/2;c.drawLine(0,y,sw,y,P(0xFF9FC3E0,.05,1.2))
        hw=s.w*K/2+1;hh=hw*H/W*1.2+1
        for pas in (0,1):
            for nm,a,lo,hi,holes in geo('10m' if s.w<60 else '50m'):
                h=nm in s.hl
                if h!=bool(pas) or hi[0]<s.lon-hw or lo[0]>s.lon+hw or hi[1]<s.lat-hh or lo[1]>s.lat+hh: continue
                p=skia.Path();pts=np.stack([(a[:,0]-s.lon)*s.px+sw/2,-(a[:,1]-s.lat)*s.px*s.k+sh/2],1);p.addPoly([skia.Point(float(u),float(w)) for u,w in pts],True)
                if h: c.drawPath(p,P(AMB,.35,10,blur=9));c.drawPath(p,P(0xFF6E4A1E));c.drawPath(p,P(AMB,.9,2))
                else: c.drawPath(p,P(0xFF10151C));c.drawPath(p,P(0xFF5B7086,.55,1.4))
        s.img=surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).copy()
    def xy(s,p): return ((p[0]-s.lon)*s.px+W/2,-(p[1]-s.lat)*s.px*s.k+H/2)
def arc(c,a,b,p,color,dash=False,t=0,lift=.22):
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;L=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=(b[1]-a[1])/max(L,1),-(b[0]-a[0])/max(L,1)
    if ny>0: nx,ny=-nx,-ny
    q=(mx+nx*L*lift*2,my+ny*L*lift*2);n=40;m=int(n*cl(p))
    B=lambda u:((1-u)**2*a[0]+2*u*(1-u)*q[0]+u*u*b[0],(1-u)**2*a[1]+2*u*(1-u)*q[1]+u*u*b[1])
    pt=skia.Path();pt.moveTo(*a)
    for i in range(1,m+1): pt.lineTo(*B(i/n))
    pa=P(color,.9,4,cap=True)
    if dash: pa.setPathEffect(skia.DashPathEffect.Make([14,12],-t*40))
    c.drawPath(pt,P(color,.3,12,blur=6));c.drawPath(pt,pa);u=cl(p) if p<1 else (t*.35)%1;c.drawCircle(*B(u),8,P(color));c.drawCircle(*B(u),18,P(color,.35,blur=8))
def lower(c,t,ti,sub,a=1.):
    e=ease((t-.25)/.6);c.drawRect(skia.Rect.MakeXYWH(90,H-222,6,112*e),P(AMB,a))
    s=fit(ti,'o',76,1300);text(c,ti,122+(1-e)*-30,H-150,'o',s,WHT,e*a);mono(c,sub,124,H-108,21,AMB,ease((t-.5)/.6)*a,mx=1300)
def m_map(c,t,d,A,ix):
    n,ti,sub=A[:3];fx=A[3] if len(A)>3 else 'pulse'
    if n not in MC:
        if len(MC)>5: MC.clear()
        MC[n]=Map(n)
    m=MC[n];z=1+.13*io(t/max(d,1))*(1 if ix%2 else 1)+(.10*(1-ease(t/1.2)))
    f=m.xy(m.foc);cx=W/2+(f[0]-W/2)*.1*io(t/d);cy=H/2+(f[1]-H/2)*.1*io(t/d)
    X=lambda p:((m.xy(p)[0]-cx)*z+W/2,(m.xy(p)[1]-cy)*z+H/2);sh,sw=m.img.shape[:2]
    cv2.warpAffine(m.img,np.array([[1/z,0,cx+(sw-W)/2-W/2/z],[0,1/z,cy+(sh-H)/2-H/2/z]],np.float32),(W,H),dst=c.arr,flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    F=X(m.foc);mi=m.px*z/(69.17*math.cos(math.radians(m.lat)))
    if fx in('pulse','strike'):
        co=RED if fx=='strike' else AMB
        for i in range(3):
            u=((t*.45+i/3)%1);c.drawCircle(*F,14+u*120,P(co,(1-u)*.7,3))
        if fx=='strike':
            for i in range(5):
                u=(t*.8+i*.37)%1;r=random.Random(i*7+int(t*.8+i*.37)*13);c.drawCircle(F[0]+r.uniform(-70,70),F[1]+r.uniform(-20,70),6+u*34,P(0xFFFFB45A,(1-u)*.8,blur=8))
    if fx in('arc','arrows','call'):
        for i,(a,b) in enumerate(m.arcs): arc(c,X(a),X(b),(t-.5-i*.25)/1.4,RED if fx=='arrows' else (TEAL if fx=='call' else AMB),fx=='call',t)
    if fx in('dist','drange'):
        a,b=X(CN),X(KW)
        if fx=='drange':
            for r,co,la,k in((37,AMB,'37 MI',.6),(80,RED,'80 MI',1.3)):
                e=ease((t-k)/.9)
                if e>0: c.drawCircle(*a,r*mi*e,P(co,.13));c.drawCircle(*a,r*mi*e,P(co,.9,3));text(c,la,a[0]-r*mi*e*.72-12,a[1]-r*mi*e*.72,'o',30,co,e,'r')
        e=ease((t-.6)/1.2);q=P(WHT,.95,4);q.setPathEffect(skia.DashPathEffect.Make([16,12],-t*30));c.drawLine(a[0],a[1],a[0]+(b[0]-a[0])*e,a[1]+(b[1]-a[1])*e,q)
        text(c,'~90 MILES',max(a[0],b[0])+36,(a[1]+b[1])/2+12,'o',46,WHT,ease((t-1.3)/.6))
    if fx=='range':
        e=ease((t-.5)/1.6);r=1100*mi*e;c.drawCircle(*F,r,P(RED,.13));c.drawCircle(*F,r,P(RED,.9,4));text(c,'~1,100 MI',F[0]+r*.72+16,F[1]+r*.70,'o',34,RED,e)
    if fx=='ring':
        q=X((-79.6,21.6));rx,ry=6.6*m.px*z,3.4*m.px*z*m.k;rr=skia.Rect.MakeXYWH(q[0]-rx,q[1]-ry,2*rx,2*ry);pa=P(RED,.8,3);pa.setPathEffect(skia.DashPathEffect.Make([18,14],-t*20));pt=skia.Path();pt.addArc(rr,-90,359.9*ease(t/1.6));c.drawPath(pt,pa)
        for i in range(9):
            an=i/9*6.283+t*.05;x,y=q[0]+rx*math.cos(an),q[1]+ry*math.sin(an);e=ease((t-.2-i*.12)/.5);c.save();c.translate(x,y);c.rotate(math.degrees(math.atan2(ry*math.cos(an),-rx*math.sin(an))));pt=skia.Path();pt.addPoly([skia.Point(*k) for k in((-24,-7),(14,-7),(28,0),(14,7),(-24,7))],True);c.drawPath(pt,P(WHT,e));c.drawRect(skia.Rect.MakeXYWH(-10,-4,14,8),P(RED,e));c.restore()
    for nm,p in m.lab:
        x,y=X(p);e=ease((t-.4)/.5);c.drawRect(skia.Rect.MakeXYWH(x-6,y-6,12,12),P(0xFF05080D,e));c.drawRect(skia.Rect.MakeXYWH(x-4,y-4,8,8),P(AMB,e));text(c,nm,x+17,y+11,'o',31,0xFF05080D,e,blur=4);text(c,nm,x+16,y+10,'o',31,WHT,e)
    c.drawImage(VIG,0,0)
    lower(c,t,ti,sub);mono(c,'MAP: NATURAL EARTH',W-70,H-60,14,GREY,.6,'r')
# ---------- typographic scenes
def big(c,t,d,A,ix):
    L=A[0].split('/');sub=A[1] if len(A)>1 else '';n=len(L)
    red=ix%7==3;sz=[fit(l.strip('*'),'o',170 if n<3 else 140,1500) for l in L];hh=[s*1.12 for s in sz];y=H/2-sum(hh)/2-20
    zoom(c,1+.05*t/max(d,3))
    for i,l in enumerate(L):
        y+=hh[i];e=ease((t-.05-i*.32)/.5);hot=l.startswith('*') or n==1;co=(RED if red else AMB) if hot else WHT;l=l.strip('*')
        if hot: text(c,l,W/2,y-hh[i]*.2+(1-e)*36,'o',sz[i],co,e*.35,'c',blur=22)
        text(c,l,W/2,y-hh[i]*.2+(1-e)*36,'o',sz[i],co,e,'c')
    e=ease((t-.5)/.8);c.drawRect(skia.Rect.MakeXYWH(W/2-150*e,y+22,300*e,3),P(AMB,.7*e));mono(c,sub,W/2,y+74,23,GREY,ease((t-.7)/.6),'c')
def stat(c,t,d,A,ix):
    v=float(A[0].replace(',',''));e=ease((t-.05)/1.3);s=f'{round(v*e):,}';zoom(c,1+.05*t/max(d,3))
    r=250;c.drawCircle(W/2,H/2-40,r+70,P(AMB,.10,2));pt=skia.Path();pt.addArc(skia.Rect.MakeXYWH(W/2-r-70,H/2-110-r,2*r+140,2*r+140),-90+t*8,300*e);c.drawPath(pt,P(AMB,.55,4,cap=True))
    text(c,s,W/2,H/2+30,'o',250,AMB,.4*ease(t/.4),'c',blur=26);text(c,s,W/2,H/2+30,'o',250,AMB,ease(t/.4),'c')
    a=ease((t-.4)/.5);text(c,A[1],W/2,H/2+122,'o',fit(A[1],'o',62,1300),WHT,a,'c');q=tw(A[2],'m',27.5,3.6)/2+40 if len(A)>2 else 0
    if q: c.drawRect(skia.Rect.MakeXYWH(W/2-min(q,900),H/2+300,2*min(q,900),44),P(0xFF070B11,.85*a));mono(c,A[2],W/2,H/2+330,22,GREY,ease((t-.7)/.6),'c')
def paper(c,x,y,w,h,color=PAPER,rot=-1.2,t=1):
    e=ease(t/.55);c.translate(x+w/2,y+h/2+(1-e)*70);c.rotate(rot+(1-e)*2.5);c.translate(-w/2,-h/2);R=skia.Rect.MakeWH(w,h)
    shadow(c,w,h,.55*e);c.drawRect(R,P(color,e));return e
def quote(c,t,d,A,ix):
    s=62 if len(A[0])<110 else 52;L=wrap('“'+A[0]+'”','r',s,1200);w=1400;h=250+len(L)*s*1.25;zoom(c,1+.05*t/max(d,3))
    e=paper(c,(W-w)/2,(H-h)/2-10,w,h,rot=-1.3 if ix%2 else 1.1,t=t);mono(c,A[2] if len(A)>2 else '',60,60,19,0xFF6A6252,e,mx=900);mono(c,'QUOTE',w-60,60,19,0xFFB0392F,e,'r')
    N=int(cl((t-.35)/min(d*.6,3.6))*sum(map(len,L)))+0;y=60+s*1.45
    for l in L:
        k=l[:max(0,N)];N-=len(l);text(c,k,60,y,'r',s,INK)
        if N<0 and len(k)<len(l) and k: c.drawRect(skia.Rect.MakeXYWH(66+tw(k,'r',s),y-s*.75,4,s*.9),P(INK))
        if N<0: break
        y+=s*1.25
    c.drawLine(60,h-84,60+(w-120)*ease((t-.4)/.8),h-84,P(INK,.35,2));mono(c,'— '+A[1],60,h-40,22,INK,ease((t-.6)/.5),mx=1250)
def stamp(c,s,x,y,t,rot=-8):
    if t<0: return
    e=ease(t/.18);z=1.9-.9*e;c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);w=tw(s,'o',50)+44;r=skia.Rect.MakeXYWH(-w/2,-42,w,72);c.drawRect(r,P(0xFFC23A33,.9*e,5));text(c,s,0,13,'o',50,0xFFC23A33,.9*e,'c');c.restore()
def doc(c,t,d,A,ix):
    L=A[2].split('/');w=1240;rows=[]
    for l in L:
        hot=l.startswith('*')
        for q in wrap(l.strip('*'),'s',46,w-150): rows.append((q,hot))
    h=290+len(rows)*76;zoom(c,1+.05*t/max(d,3));e=paper(c,(W-w)/2,(H-h)/2-10,w,h,rot=1.2 if ix%2 else -1.4,t=t);c.drawRect(skia.Rect.MakeWH(w,12),P(0xFFB0392F,e))
    text(c,A[0],64,88,'o',fit(A[0],'o',52,w-130),INK,e);mono(c,A[1],66,128,18,0xFF6A6252,e,mx=w-140);c.drawLine(64,152,w-64,152,P(INK,.35*e,2));y=226;i=0
    for q,hot in rows:
        a=ease((t-.4-i*.4)/.5)
        if hot: c.drawRect(skia.Rect.MakeXYWH(58,y-42,(tw(q,'s',46)+16)*ease((t-.7-i*.4)/.7),56),P(0xFFF2C94C,.75))
        text(c,q,66,y,'s',46,INK,a);y+=76;i+=1
    if len(A)>3 and A[3]: stamp(c,A[3],w-210,h-58,t-min(1.6+.3*i,d*.6))
def folder(c,t,d,A,ix):
    L=A[1].split('/');w=1180;h=220+len(L)*104;x,y=(W-w)/2,(H-h)/2;zoom(c,1+.05*t/max(d,3));e=ease(t/.55);c.translate(W/2,H/2+(1-e)*80);c.rotate(-1.2 if ix%2 else 1);c.translate(-w/2,-h/2)
    p=skia.Path();p.addPoly([skia.Point(*q) for q in((0,-46),(380,-46),(420,0),(w,0),(w,h),(0,h))],True);shadow(c,w,h,.5*e);c.drawPath(p,P(0xFFD9B878,e));c.drawLine(0,2,w,2,P(0xFF8A6A33,.6*e,2))
    mono(c,'SPECIAL FILE',30,-12,17,0xFF5D4722,e);text(c,A[0],64,92,'o',fit(A[0],'o',56,w-130),0xFF7A2A20,e);st=min(.75,max(.3,d*.55/len(L)))
    for i,l in enumerate(L):
        a=ease((t-.45-i*st)/.45);yy=190+i*104;mono(c,f'0{i+1}',66,yy-8,22,0xFF9C3A2B,a);text(c,l,140+(1-a)*40,yy,'o',fit(l,'o',58,w-220),INK,a);c.drawLine(140,yy+28,140+(w-210)*a,yy+28,P(0xFF8A6A33,.35,2))
def timeline(c,t,d,A,ix):
    L=[q.split('~') for q in A[1].split('/')];act=int(A[2]) if len(A)>2 else 0;n=len(L);x0,x1=290,W-290;y=H/2+10;zoom(c,1+.04*t/max(d,3));mono(c,A[0],x0-40,y-240,26,AMB,ease(t/.4))
    X=[x0+(x1-x0)*i/(n-1) for i in range(n)];c.drawLine(x0,y,x0+(x1-x0)*ease(t/.9),y,P(0xFF3C4C5E,1,4));k=ease((t-.4)/1.1);c.drawLine(x0,y,x0+(X[act]-x0)*k,y,P(AMB,1,6))
    for i,(a,b) in enumerate(L):
        e=ease((t-.1-i*.15)/.5);on=i==act;f=ease((t-1.)/.4) if on else 0;co=AMB if on else (WHT if i<act else GREY);mx=min((x1-x0)/(n-1)*.84,520)
        text(c,a,X[i],y-52,'o',fit(a,'o',56+34*f,mx),co,e,'c');text(c,b,X[i],y+82+12*f,'o',fit(b,'o',34+8*f,mx),WHT if on else GREY,e,'c')
        c.drawCircle(X[i],y,(9+8*f)*e,P(co));
        if on: u=(t*.7)%1;c.drawCircle(X[i],y,17+u*40,P(AMB,(1-u)*f*.8,3))
def profile(c,t,d,A,ix):
    zoom(c,1+.045*t/max(d,3));c.save();e=paper(c,210,215,460,600,rot=-2.2,t=t);c.drawRect(skia.Rect.MakeWH(460,10),P(0xFFB0392F,e));mono(c,'SUBJECT FILE',32,52,17,0xFF6A6252,e);mono(c,'PROFILE',428,52,17,0xFF6A6252,e,'r')
    p=skia.Path();p.addCircle(230,275,150);c.drawPath(p,P(0xFFD8CDB0,e));c.save();c.clipPath(p,True);c.drawCircle(230,238,60,P(0xFF3A3A3A,e));c.drawOval(skia.Rect.MakeXYWH(105,318,250,240),P(0xFF3A3A3A,e));c.restore();pt=skia.Path();pt.addArc(skia.Rect.MakeXYWH(72,117,316,316),-90+t*12,290*ease(t/1.2));c.drawPath(pt,P(0xFFB0392F,1,4))
    text(c,A[0],230,515,'o',76,INK,e,'c')
    for i in range(2): c.drawRect(skia.Rect.MakeXYWH(90,545+i*18,280*ease((t-.4-i*.2)/.6),5),P(INK,.35))
    c.restore();mono(c,'PROFILE',780,400,22,AMB,ease((t-.2)/.4));a=ease((t-.3)/.5);text(c,A[1],778-(1-a)*40,496,'o',fit(A[1],'o',92,1000),WHT,a);c.drawRect(skia.Rect.MakeXYWH(780,530,620*ease((t-.5)/.8),4),P(AMB));mono(c,A[2],780,584,25,GREY,ease((t-.6)/.5),mx=1000)
    if len(A)>3: s=fit(A[3],'o',44,1000);text(c,A[3],780,660,'o',s,AMB,ease((t-1.)/.5))
def check(c,t,d,A,ix):
    L=[q.split('~') for q in A[1].split('/')];n=len(L);st=min(.8,d*.55/n);y=H/2-n*56;zoom(c,1+.04*t/max(d,3));mono(c,A[0],260,y-56,27,AMB,ease(t/.4),mx=1400);c.drawRect(skia.Rect.MakeXYWH(260,y-30,1400*ease(t/.9),3),P(AMB,.6))
    good={'YES','FACT','LIKELY','SPARED'};bad={'NO','HIT','NOT SHOWN','UNCONFIRMED','DOUBTED','NO','RATIONED','PLUNGED','COLLAPSING'}
    for i,(a,b) in enumerate(L):
        e=ease((t-.25-i*st)/.45);yy=y+66+i*112;c.drawRect(skia.Rect.MakeXYWH(260,yy-62,1400,88),P(0xFF1C2A3A,.7*e));f=ease((t-.55-i*st)/.3);co=TEAL if b in good else RED if b in bad else AMB
        c.drawRect(skia.Rect.MakeXYWH(260,yy-62,7,88),P(co,f));text(c,a,300+(1-e)*30,yy,'o',fit(a,'o',50,960),WHT,e);text(c,b,1630,yy,'o',50*(1.35-.35*f),co,f,'r')
def bars(c,t,d,A,ix):
    L=[q.split('~') for q in A[1].split('/')];n=len(L);mv=max(float(b) for _,b in L);y=H/2-n*68;zoom(c,1+.04*t/max(d,3));text(c,A[0],250,y-40,'o',fit(A[0],'o',58,1400),WHT,ease(t/.4))
    for i,(a,b) in enumerate(L):
        v=float(b);e=ease((t-.3-i*.35)/1.1);yy=y+30+i*136;co=[AMB,RED,TEAL][i%3];mono(c,a,252,yy,23,GREY,ease((t-.2-i*.35)/.4));c.drawRect(skia.Rect.MakeXYWH(250,yy+18,1220,56),P(0xFF1A2634));w=1220*v/mv*e;c.drawRect(skia.Rect.MakeXYWH(250,yy+18,w,56),P(co));c.drawRect(skia.Rect.MakeXYWH(250+max(0,w-6),yy+18,6,56),P(WHT,.8*(e>0)));text(c,f'{round(v*e):,}',1500,yy+70,'o',72,co,cl(e*4))
    mono(c,A[2] if len(A)>2 else '',252,y+n*136+50,19,GREY,ease((t-.8)/.5))
def split(c,t,d,A,ix):
    zoom(c,1+.04*t/max(d,3));mid=W/2;c.drawRect(skia.Rect.MakeXYWH(mid-2,250,4,580*ease(t/.7)),P(0xFF3C4C5E))
    for k,(ti,it,co) in enumerate(((A[0],A[1],AMB),(A[2],A[3],TEAL))):
        x=200 if k==0 else mid+90;o=d*.42*k*.8;e=ease((t-.05-o)/.5);text(c,ti,x,350,'o',fit(ti,'o',66,690),co,e);c.drawRect(skia.Rect.MakeXYWH(x,380,680*e,4),P(co,.7))
        for i,l in enumerate(it.split('/')):
            a=ease((t-.4-o-i*.45)/.45);yy=480+i*112;c.drawRect(skia.Rect.MakeXYWH(x,yy-60,680,86),P(0xFF1C2A3A,.7*a));c.drawRect(skia.Rect.MakeXYWH(x,yy-60,7,86),P(co,a));text(c,l,x+34+(1-a)*30,yy,'o',fit(l,'o',46,620),WHT,a)
def chapter(c,t,d,A,ix):
    zoom(c,1+.06*t/d);e=ease(t/.6);mono(c,A[0],262,H/2-110,30,AMB,e);c.drawRect(skia.Rect.MakeXYWH(520,H/2-121,1140*ease((t-.1)/1.),3),P(AMB,.6));s=fit(A[1],'o',190,1400);k=int(len(A[1])*cl((t-.2)/.7))
    text(c,A[1][:k],256,H/2+90,'o',s,AMB,.3,blur=24);text(c,A[1][:k],256,H/2+90,'o',s,WHT);mono(c,A[2],262,H/2+170,28,GREY,ease((t-.9)/.5))
def title(c,t,d,A,ix):
    L=A[0].split('/');L_=half();L_.c.save();L_.c.scale(2/3,2/3);zoom(L_.c,1.05);scene_harbor(L_,t+3,d+3,ix,True);L_.c.restore();cv2.resize(L_.arr,(W,H),dst=c.arr,interpolation=cv2.INTER_LINEAR);c.drawRect(skia.Rect.MakeWH(W,H),P(0xFF05080D,.62));zoom(c,1+.05*t/d);mono(c,'SPECIAL FILE · CUBA · DEC 2026',W/2,300,26,AMB,ease(t/.5),'c')
    y=H*(.2+.6*((t*.35)%1));c.drawRect(skia.Rect.MakeXYWH(0,y,W,2),P(TEAL,.35))
    for i,l in enumerate(L): e=ease((t-.1-i*.3)/.45);text(c,l,W/2,500+i*200,'o',fit(l,'o',190,1500)*(1.12-.12*e),WHT if i==0 else AMB,e,'c')
    mono(c,A[1],W/2,810,28,WHT,ease((t-.9)/.5),'c')
def end(c,t,d,A,ix): big(c,t,d,[A[0].replace('FOR ','FOR/*'),A[1]],1)
# ---------- illustrated scenes
def sky(c,top,bot,h=H):
    k=(top,bot,h)
    if k not in _sk:
        if len(_sk)>8: _sk.clear()
        T_=np.array([top&255,top>>8&255,top>>16&255],np.float32);B_=np.array([bot&255,bot>>8&255,bot>>16&255],np.float32);u=np.linspace(0,1,h)[:,None,None];im=T_*(1-u)+B_*u+np.random.default_rng(1).normal(0,.9,(h,W,1));a=np.full((h,W,4),255,np.uint8);a[...,:3]=np.clip(im,0,255);_sk[k]=skia.Image.fromarray(a,colorType=skia.kBGRA_8888_ColorType,copy=True)
    c.drawImage(_sk[k],0,0,skia.SamplingOptions(),SRC)
def stars(c,t,n=70,seed=5,h=480):
    r=random.Random(seed)
    for i in range(n): c.drawCircle(r.random()*W,r.random()*h,r.uniform(.8,2.2),P(WHT,r.uniform(.2,.8)*(.7+.3*math.sin(t*2+i))))
def moon(c,x,y,r=58): c.drawCircle(x,y,r*2.3,P(0xFFDDE6F0,.14,blur=50));c.drawCircle(x,y,r,P(0xFFE4E3D6));c.drawCircle(x-r*.3,y-r*.2,r*.17,P(0xFFC9C8BA));c.drawCircle(x+r*.25,y+r*.3,r*.24,P(0xFFCFCEC0))
def poly(c,pts,p): q=skia.Path();q.addPoly([skia.Point(*k) for k in pts],True);c.drawPath(q,p)
def rect(c,x,y,w,h,co,a=1.): c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P(co,a))
def city(c,t,base,seed,lit=lambda i,t:1.,off=0.,co=0xFF0B111A,dome=True):
    r=random.Random(seed);x=-160+off;i=0
    while x<W+200:
        w=r.randint(70,150);h=r.randint(90,300);rect(c,x,base-h,w+2,h+4,co);rect(c,x,base-h,w+2,3,0xFF2A3A4D)
        if r.random()<.35: rect(c,x+w*.4,base-h-26,14,26,co)
        for yy in range(int(base-h+20),int(base-16),30):
            for xx in range(int(x+14),int(x+w-14),26):
                i+=1;q=r.random()
                if q<.5: rect(c,xx,yy,11,15,0xFFF2C063 if q<.4 else 0xFFBFE0F0,.85*lit(i,t))
        x+=w
    if dome: # Capitolio-style dome
        X=W*.62+off;D=0xFF121B27;rect(c,X-210,base-130,420,134,D);rect(c,X-80,base-215,160,90,D)
        for k in range(12): rect(c,X-196+k*34,base-112,8,108,0xFF26364A)
        p=skia.Path();p.addArc(skia.Rect.MakeXYWH(X-78,base-320,156,220),180,180);c.drawPath(p,P(D));c.drawPath(p,P(0xFF2F4258,1,3));rect(c,X-14,base-352,28,40,D);rect(c,X-3,base-382,6,34,D)
def sea(c,t,y,co1=0xFF10263A,co2=0xFF050B12,glow=0xFFE9A13B,gx=None):
    c.drawRect(skia.Rect.MakeXYWH(0,y,W,H-y),skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,y),skia.Point(0,H)],[co1,co2])));r=random.Random(9)
    for i in range(90):
        q=r.random();yy=y+8+q*q*(H-y);w=20+q*120;x=(r.random()*W*1.2+t*(10+q*40))%(W*1.2)-100;c.drawLine(x,yy,x+w,yy,P(0xFF9FC3E0,.08+.10*q,2))
    if gx is not None:
        for i in range(34): yy=y+6+i*13;w=(16+i*4)*(.6+.4*math.sin(t*2.2+i*1.7));c.drawLine(gx-w,yy,gx+w,yy,P(glow,.35*(1-i/36),4))
def boom(c,x,y,t,sz=1.):
    if t<0: return
    if t<.35: c.drawCircle(x,y,360*sz*ease(t/.35),P(0xFFFFF0C8,.75*(1-t/.35),blur=40))
    r=random.Random(int(x))
    for i in range(12):
        u=(t*.45+i/12)%1 if t>1 else cl(t-.02*i);g=min(1,t*2);c.drawCircle(x+r.uniform(-50,50)*sz+u*30*sz,y-u*330*sz*g,(24+u*85)*sz*g,P(0xFF2B2A2E,.55*(1-u),blur=16))
    for i in range(9):
        fl=.6+.4*math.sin(t*9+i*2.1);c.drawCircle(x+r.uniform(-48,48)*sz,y-r.uniform(0,60)*sz*fl,(14+34*fl)*sz*min(1,t*3),P([0xFFFF7A2A,0xFFFFB347,0xFFFFE08A][i%3],.55,blur=9))
def scene_harbor(c,t,d,ix,plain=False):
    warm=ix%2;sky(c,0xFF070C18,0xFF2B2440 if not warm else 0xFF1B3148,760);stars(c,t);moon(c,420+(ix*131)%900,210);city(c,t,740,11,lambda i,t:.55+.45*math.sin(t*.7+i*3)**2,-t*5);rect(c,0,736,W,14,0xFF05080D);sea(c,t,750,gx=420+(ix*131)%900,glow=0xFFDDE6F0)
    if plain: boom(c,1330,735,t-2.6,1.2)
def jet(c,x,y,s,co=0xFF0A0E14):
    c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(150,0),(118,-9),(60,-15),(20,-26),(-20,-92),(-48,-92),(-46,-30),(-84,-32),(-112,-58),(-128,-58),(-120,-14),(-134,-10),(-134,10),(-120,14),(-128,58),(-112,58),(-84,32),(-46,30),(-48,92),(-20,92),(20,26),(60,15),(118,9)],P(co));poly(c,[(150,0),(118,-9),(60,-15),(20,-26),(-20,-92),(-48,-92),(-46,-30),(-84,-32),(-112,-58),(-128,-58),(-120,-14),(-134,-10),(-134,10),(-120,14),(-128,58),(-112,58),(-84,32),(-46,30),(-48,92),(-20,92),(20,26),(60,15),(118,9)],P(0xFF7E93A8,.8,2));c.drawOval(skia.Rect.MakeXYWH(52,-8,48,16),P(0xFFE9A13B,.8));c.drawCircle(-140,0,12,P(0xFFFF9A4A,.9,blur=6));c.restore()
def clouds(c,t,seed,sp=140,co=0xFF5D7690,a=.16):
    r=random.Random(seed)
    for i in range(12):
        x=(r.random()*2600-t*sp*r.uniform(.6,1.4))%2600-350;y=r.random()*H
        for k in range(4): c.drawOval(skia.Rect.MakeXYWH(x+k*70,y+r.uniform(-20,20),240,56),P(co,a,blur=30))
def s_jets(c,t,d,ix):
    sky(c,0xFF0A1420,0xFF16283A);clouds(c,t,ix)
    for i,(dx,dy) in enumerate(((0,0),(-260,-190),(-260,190),(-520,0))):
        x=1180+dx-(1-ease(t/1.6))*1500+t*9;y=430+dy+math.sin(t*1.1+i)*9;c.drawLine(x-150,y,x-620,y,P(0xFFBFD0E0,.13,9,blur=5));jet(c,x,y,1.05)
        for k in range(4):
            u=t-1.8-k*.45-i*.12
            if u>0: q=1/(1+u*.55);c.drawOval(skia.Rect.MakeXYWH(x-20-u*70,y-5+u*u*6,42*q,10*q),P(AMB,cl(1.6-u*.45)))
def s_glide(c,t,d,ix):
    sky(c,0xFF0A1420,0xFF1C3147);clouds(c,t,ix+4,420,a=.2);x=W/2+math.sin(t*.6)*40;y=H/2-50+math.sin(t*1.1)*18;c.save();c.translate(x,y);c.rotate(5+math.sin(t*.9)*1.5);c.scale(1.5,1.5);w=ease((t-.7)/1.2)
    for s in(-1,1): poly(c,[(-20,s*14),(40,s*14),(40-150*w-10,s*(20+230*w)),(5-150*w-30,s*(20+230*w))],P(0xFF33485E));poly(c,[(-20,s*14),(40,s*14),(30-150*w,s*(20+230*w)),(-25-150*w,s*(20+230*w))],P(0xFF8BA3BB,.9,2));poly(c,[(-250,s*12),(-205,s*12),(-245,s*62),(-272,s*62)],P(0xFF33485E))
    c.drawRoundRect(skia.Rect.MakeXYWH(-260,-24,450,48),14,14,P(0xFF4A6078));poly(c,[(186,-24),(262,0),(186,24)],P(0xFF26394D));rect(c,120,-24,14,48,0xFFE9A13B);rect(c,-150,-24,8,48,0xFFE9A13B);c.drawLine(-240,-15,180,-15,P(0xFFA9BDD0,.5,4));c.restore()
def s_ware(c,t,d,ix):
    sky(c,0xFF070C18,0xFF26203A,800);stars(c,t);city(c,t,700,21,lambda i,t:.6,-t*3,dome=False);rect(c,0,780,W,300,0xFF090E15)
    for x in(260,1560): # cranes
        rect(c,x,390,12,400,0xFF0C131C);c.drawLine(x-120,420,x+260,390,P(0xFF0C131C,1,10));c.drawLine(x+230,392,x+230,520+20*math.sin(t),P(0xFF1B2836,1,3))
    for i in range(4):
        x=170+i*410;h=t-1.-i*.55;rect(c,x,650,330,160,0xFF1A2634);poly(c,[(x-14,650),(x+165,576),(x+344,650)],P(0xFF22313F));poly(c,[(x-14,650),(x+165,576),(x+344,650)],P(0xFF4B617A,1,3));rect(c,x+110,700,110,110,0xFF0C131C if h<0 else 0xFFFF9A4A,1);text(c,f'0{i+1}',x+24,700,'o',36,GREY,.8);boom(c,x+165,650,h,1.0)
    sea(c,t,860,0xFF1E2430,glow=0xFFFF9A4A,gx=960)
def s_drone(c,t,d,ix):
    sky(c,0xFF101A26,0xFF24384A);clouds(c,t,ix+2,200);x=W/2+math.sin(t*.7)*50;y=H/2-40+math.sin(t*1.3)*16;c.save();c.translate(x,y);c.rotate(math.sin(t*.8)*2);c.scale(1.25,1.25);D=P(0xFF2E4054);E_=P(0xFF90A8C0,.9,2.5)
    if ix%2: pts=[(230,0),(150,-22),(40,-30),(-120,-250),(-190,-250),(-150,-30),(-190,-24),(-190,24),(-150,30),(-190,250),(-120,250),(40,30),(150,22)]
    else: pts=[(220,0),(180,-22),(60,-24),(50,-330),(-20,-330),(-30,-24),(-190,-14),(-200,-90),(-245,-90),(-245,90),(-200,90),(-190,14),(-30,24),(-20,330),(50,330),(60,24),(180,22)]
    poly(c,pts,D);poly(c,pts,E_);c.drawCircle(150,0,13,P(TEAL));px=-250 if ix%2==0 else -196;a=math.sin(t*37)*70;c.drawLine(px,-a,px,a,P(WHT,.8,7));c.drawOval(skia.Rect.MakeXYWH(px-7,-72,14,144),P(WHT,.16));c.restore()
    for sx in(-1,1):
        for sy in(-1,1): X,Y=W/2+sx*560,H/2-40+sy*370;c.drawLine(X,Y,X-sx*70,Y,P(AMB,.8,4));c.drawLine(X,Y,X,Y-sy*70,P(AMB,.8,4))
def s_black(c,t,d,ix):
    sky(c,0xFF060A12,0xFF141D2B,900);stars(c,t,120);n=cl(t/max(2.5,d*.6));r=random.Random(3);th=[r.random() for _ in range(2000)]
    def lit(i,t): q=th[i%2000];return 0. if q*.97<n and i%23 else (.5+.5*(math.sin(t*22+i)>0) if q-.08<n and i%23 else 1.)
    city(c,t,800,30+ix%5,lit,-t*6);rect(c,0,796,W,290,0xFF04070B)
    for i in range(5):
        x=(180+i*430-t*12);rect(c,x,560,10,290,0xFF020406);rect(c,x-50,590,110,7,0xFF020406);
        if i<4:
            for k in(-46,52): p=skia.Path();p.moveTo(x+k,594);p.quadTo(x+k+215,660,x+k+430,594);c.drawPath(p,P(0xFF020406,1,4))
def ship(c,x,y,s=1.):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-480,-40),(500,-40),(470,40),(430,72),(-440,72)],P(0xFF7A2A26));poly(c,[(-490,-60),(510,-60),(496,-10),(-482,-10)],P(0xFF1A2430));rect(c,-450,-190,130,132,0xFFC9CDD0);rect(c,-460,-206,150,18,0xFFE4E7E9)
    for k in range(4): rect(c,-438+k*29,-172,18,14,0xFFF2C063);rect(c,-438+k*29,-136,18,14,0xFF3C4C5E)
    rect(c,-420,-262,44,58,0xFFE9A13B);rect(c,-300,-74,760,8,0xFF5B6E82)
    for k in range(6): rect(c,-240+k*118,-100,58,36,0xFF33485E);rect(c,-216+k*118,-116,8,18,0xFF5B6E82)
    c.restore()
def s_tank(c,t,d,ix):
    dk=ix%2;sky(c,0xFF0A1220 if dk else 0xFF16233A,0xFF2E3A52 if dk else 0xFF8A5230,640);stars(c,t,50 if dk else 15);
    if dk: moon(c,1480,190)
    else: c.drawCircle(1420,600,95,P(0xFFFFC46B,.95));c.drawCircle(1420,600,200,P(0xFFFFA04A,.3,blur=50))
    sea(c,t,640,0xFF1B3550,glow=0xFFFFC46B if not dk else 0xFFDDE6F0,gx=1450);x=W/2-260+t*34;y=720+math.sin(t*1.2)*7;ship(c,x,y,1.)
    for i in range(7): u=(t*.22+i/7)%1;c.drawCircle(x-398-u*190,y-275-u*150,16+u*48,P(0xFF8894A0,.3*(1-u),blur=12))
    for i in range(40): r=random.Random(i);u=(t*.5+r.random())%1;c.drawCircle(x-450+r.random()*930-u*60,y+68+r.random()*18,3+5*u,P(WHT,.35*(1-u)))
def s_miss(c,t,d,ix):
    sky(c,0xFF1A1420,0xFF7A3A2A,860);c.drawCircle(1350,760,150,P(0xFFFFA04A,.6,blur=24));rect(c,0,830,W,250,0xFF0B0A0E)
    for i,x in enumerate((330,960,1590)):
        a=-8-74*ease((t-.4-i*.35)/2.4);c.save();c.translate(x-130,816);rect(c,-60,-24,330,36,0xFF17161C);[c.drawCircle(-30+k*66,16,20,P(0xFF050508)) for k in range(5)];c.rotate(a);rect(c,0,-10,360,14,0xFF26252E);c.drawRoundRect(skia.Rect.MakeXYWH(10,-58,350,48),8,8,P(0xFF3D4650));poly(c,[(358,-58),(440,-34),(358,-10)],P(0xFFB0392F));poly(c,[(10,-58),(-22,-84),(44,-58)],P(0xFF3D4650));c.drawLine(20,-48,350,-48,P(0xFF8FA0B0,.5,4));c.restore()
    for i,x in enumerate((90,640,1270,1850)):
        c.save();c.translate(x,850);c.rotate(math.sin(t*.8+i)*1.5);p=skia.Path();p.moveTo(0,0);p.quadTo(24,-160,6,-320);c.drawPath(p,P(0xFF050508,1,16))
        for k in range(7): an=math.radians(-200+k*37);p=skia.Path();p.moveTo(6,-320);p.quadTo(6+90*math.cos(an),-350+70*math.sin(an),6+150*math.cos(an),-290+90*math.sin(an));c.drawPath(p,P(0xFF050508,1,15,cap=True))
        c.restore()
def s_cess(c,t,d,ix):
    sky(c,0xFF284058,0xFFB9835A,760);clouds(c,t,8,60,0xFFF0DCC0,.22);sea(c,t,760,0xFF2A4A63,glow=0xFFFFD9A0,gx=1300)
    for i,(x,y,s) in enumerate(((880,340,1.15),(1330,520,.8))):
        c.save();c.translate(x-(1-ease(t/1.5))*700+t*10,y+math.sin(t*1.2+i*2)*10);c.scale(s,s);D=P(0xFFE9EDF0);p=skia.Path();p.moveTo(170,6);p.cubicTo(150,-34,90,-40,40,-44);p.lineTo(-30,-44);p.lineTo(-210,-14);p.lineTo(-250,-78);p.lineTo(-282,-78);p.lineTo(-262,6);p.lineTo(-60,34);p.lineTo(120,30);p.close();c.drawPath(p,D);rect(c,-70,-62,190,15,0xFFC8D0D8);poly(c,[(48,-42),(96,-38),(120,-8),(48,-8)],P(0xFF33485E));poly(c,[(-26,-42),(36,-42),(36,-8),(-26,-8)],P(0xFF33485E));c.drawLine(-200,0,150,14,P(0xFF3A78B0,1,8));c.drawLine(20,32,40,66,P(0xFF55606C,1,6));c.drawCircle(42,72,15,P(0xFF20262E));c.drawCircle(136,64,12,P(0xFF20262E));a=math.sin(t*40)*66;c.drawLine(178,5-a,178,5+a,P(0xFF20262E,.7,6));c.restore()
def s_cap(c,t,d,ix):
    sky(c,0xFF0B1424,0xFF2A3A58,860);stars(c,t);moon(c,360,220,46);X=W/2+60;B=850;D=0xFFC4CCD4;Dk=0xFF8794A2;rect(c,0,B,W,240,0xFF0A1018)
    rect(c,X-640,B-150,1280,152,Dk);rect(c,X-660,B-168,1320,20,D);[rect(c,X-620+k*42,B-140,16,136,D) for k in range(30)];rect(c,X-210,B-205,420,56,D);poly(c,[(X-190,B-205),(X,B-268),(X+190,B-205)],P(D));rect(c,X-130,B-360,260,130,Dk);[rect(c,X-122+k*30,B-352,12,118,D) for k in range(9)];rect(c,X-145,B-376,290,18,D)
    p=skia.Path();p.addArc(skia.Rect.MakeXYWH(X-118,B-520,236,290),180,180);c.drawPath(p,P(D));[c.drawLine(X+k*34,B-376,X+k*14,B-512,P(Dk,.8,3)) for k in range(-3,4)];rect(c,X-24,B-566,48,54,Dk);rect(c,X-5,B-610,10,46,D)
    r=random.Random(2);[rect(c,X-600+r.randrange(28)*42,B-110,14,26,0xFFF2C063,.5+.4*math.sin(t+k)) for k in range(12)];c.drawCircle(X,B-360,330,P(0xFFF2C063,.05,blur=60))
    q=skia.Path();q.moveTo(X-520,B-300);[q.lineTo(X-520+k*16,B-300+math.sin(t*4+k*.8)*5) for k in range(10)];[q.lineTo(X-520+k*16,B-225+math.sin(t*4+k*.8)*5) for k in range(9,-1,-1)];rect(c,X-526,B-306,6,150,D);c.drawPath(q,P(0xFFB0392F))
def s_un(c,t,d,ix):
    sky(c,0xFF101B2C,0xFF38506B,880);stars(c,t,30);r=random.Random(4)
    for i in range(18): h=r.randint(140,420);rect(c,i*115-40,880-h,112,h,0xFF14202E)
    rect(c,1080,200,300,680,0xFF33506B)
    for a in range(17):
        for b in range(9): rect(c,1090+b*32,212+a*39,26,30,0xFFF2C063 if (a*7+b*5+ix)%4==0 else 0xFF5F86A6,.55+.3*math.sin(t*.8+a+b*2))
    p=skia.Path();p.moveTo(380,880);p.lineTo(380,730);p.quadTo(700,790,1060,690);p.lineTo(1060,880);p.close();c.drawPath(p,P(0xFF8296AA));c.drawCircle(700,745,50,P(0xFF5F7488));rect(c,0,876,W,210,0xFF0A1018);co=[0xFFB0392F,0xFFE9A13B,0xFF3A78B0,0xFF4E9A6A,WHT,TEAL]
    for i in range(17):
        x=110+i*108;rect(c,x,690,5,196,0xFFB8C2CC);q=skia.Path();q.moveTo(x+5,694);[q.lineTo(x+5+k*9,694+math.sin(t*4+k+i)*4) for k in range(8)];[q.lineTo(x+5+k*9,734+math.sin(t*4+k+i)*4) for k in range(7,-1,-1)];c.drawPath(q,P(co[(i*5)%6]))
def s_sea(c,t,d,ix):
    sky(c,0xFF070C18,0xFF22344C,600);stars(c,t,110);moon(c,1300,230,70);sea(c,t,600,0xFF16304A,glow=0xFFDDE6F0,gx=1300)
    for k in range(3): rect(c,120+k*60,592,24,8,0xFFF2C063,.7)
    c.save();c.translate(700+t*20,770+math.sin(t*1.4)*12);c.rotate(math.sin(t*1.1)*3.5);poly(c,[(-230,0),(250,0),(190,66),(-190,66)],P(0xFF3A2A20));poly(c,[(-230,0),(250,0),(244,14),(-224,14)],P(0xFF7A5A3A));rect(c,-6,-230,9,232,0xFF1A1410);poly(c,[(8,-222),(170,-30),(8,-30)],P(0xFFB8B09A))
    for k in range(6): x=-170+k*44+(60 if k>3 else 0);c.drawCircle(x,-40,14,P(0xFF0A0E14));c.drawOval(skia.Rect.MakeXYWH(x-19,-28,38,60),P(0xFF0A0E14))
    c.restore()
def s_sugar(c,t,d,ix):
    sky(c,0xFF2A2030,0xFFC07A40,760);c.drawCircle(480,600,110,P(0xFFFFC46B,.9));D=0xFF1A1418;rect(c,900,480,620,290,D);[poly(c,[(900+k*155,480),(900+k*155,410),(1055+k*155,480)],P(D)) for k in range(4)]
    for k,x in enumerate((1000,1180,1360)):
        rect(c,x,190,46,300,D)
        for i in range(9): u=(t*.16+i/9+k*.1)%1;c.drawCircle(x+23+u*330,185-u*160,18+u*70,P(0xFF3A3038,.45*(1-u),blur=16))
    [rect(c,930+k*56,600,26,40,0xFFFFC46B,.75) for k in range(10)];rect(c,0,765,W,320,0xFF1C1A12);r=random.Random(6)
    for i in range(230):
        x=r.random()*W;h=r.uniform(120,260);b=H-r.random()*120;s=math.sin(t*1.4+x*.01)*12;p=skia.Path();p.moveTo(x,b);p.quadTo(x+4,b-h*.6,x+s+r.uniform(-26,26),b-h);c.drawPath(p,P([0xFF3A4A22,0xFF2C3A1C,0xFF55602C][i%3],1,7))
IL=dict(harbor=scene_harbor,jets=s_jets,glide=s_glide,warehouses=s_ware,drone=s_drone,blackout=s_black,tanker=s_tank,missile=s_miss,cessna=s_cess,capitol=s_cap,un=s_un,sea=s_sea,sugar=s_sugar)
_hf=[]
def half():
    if not _hf:
        a=np.zeros((720,1280,4),np.uint8);sf_=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1280,720,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),a);L=Cv(sf_.getCanvas());L.arr=a;L.sf=sf_;_hf.append(L)
    return _hf[0]
def illus(c,t,d,A,ix):
    L=half();q=L.c;q.save();q.scale(2/3,2/3);zoom(q,1.03+.07*t/max(d,3),W/2,H*.55);IL[A[0]](L,t,d,ix);q.restore();cv2.resize(L.arr,(W,H),dst=c.arr,interpolation=cv2.INTER_LINEAR);c.drawImage(VIG,0,0);lower(c,t,A[1],A[2])
    w=tw('ILLUSTRATION','m',21.25,2.76);c.drawRect(skia.Rect.MakeXYWH(W-96-w,52,w+32,38),P(WHT,.5,1.5));mono(c,'ILLUSTRATION',W-80-w,77,17,WHT,.75)
FN=dict(B=big,N=stat,Q=quote,D=doc,F=folder,T=timeline,P=profile,C=check,G=bars,V=split,H=chapter,X=title,E=end,M=m_map,A=illus)
# ---------- timeline
def load():
    T=[];t=0.;ch=''
    for l in open(HERE+'/script.txt').read().splitlines():
        if not l: continue
        if l[0]=='#': ch=l[3:];continue
        n,v=l.split('|| ',1);n=n.strip();k,a=v.split(':',1);f=f"{S}/vo/{hashlib.md5(n.encode()).hexdigest()[:10]}.wav" if n else None
        dur=(sf.info(f).duration+GAP if os.path.exists(f) else None) if n else 3.4
        if k=='X' and dur: dur+=1.6
        if k=='E' and dur: dur+=3.
        T.append(dict(ch=ch,n=n,k=k,a=a.split(';'),f=f,d=dur));
    for s in T:
        s['t']=t
        if s['d'] is None: t=None;break
        s['f0']=round(t*FPS);t+=s['d'];s['f1']=round(t*FPS)
    return T
GAP=float(os.environ.get('GAP','0.62'))
def frame(c,s,ix,t,last=False):
    k=s['k'];d=s['d'];full=k in'MAX';c.save();c.clear(0xFF05080D)
    if not full: bgdraw(c,BGB if k=='Q' and ix%2 else BGR if k=='B' and ix%7==3 else BG,1.02+.05*t/max(d,3));dust(c,t+ix*3,ix)
    c.save();FN[k](c,t,d,s['a'],ix);c.restore();c.restore()
    f=max(1-t/(.28 if full else .12),1-(d-t)/(.8 if last else .16))
    if f>0: c.drawRect(skia.Rect.MakeWH(W,H),P(0xFF05080D,cl(f)*(1 if full or last else .85)))
def chunk(T,i0,i1,out):
    arr=np.zeros((H,W,4),np.uint8);sf_=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),arr);c=Cv(sf_.getCanvas());c.arr=arr
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',os.environ.get('CRF','23'),'-pix_fmt','yuv420p','-threads','1','-g',str(FPS*5),'-video_track_timescale','15360',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(i0,i1):
        s=T[i]
        for f in range(s['f0'],s['f1']): frame(c,s,i,(f-s['f0'])/FPS,i==len(T)-1);p.stdin.write(arr.data)
    p.stdin.close();assert p.wait()==0;os.rename(out+'.tmp.mp4',out)
if __name__=='__main__':
    T=load();m=sys.argv[1]
    if m=='still':
        arr=np.zeros((H,W,4),np.uint8);sf_=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),arr);c=Cv(sf_.getCanvas());c.arr=arr
        w,n,fr=int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
        for i in range(w,len(T),n): s=T[i];s['d']=s['d'] or 6.;frame(c,s,i,s['d']*fr);cv2.imwrite(f'{S}/st/{i:03d}.jpg',cv2.resize(arr[...,:3],(480,270),interpolation=cv2.INTER_AREA))
    if m=='work':
        N=5;os.makedirs(S+'/seg',exist_ok=True)
        for j in range(0,len(T),N):
            o=f'{S}/seg/{j//N:03d}.mp4'
            try: os.close(os.open(o+'.lock',os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
            chunk(T,j,min(j+N,len(T)),o)
    if m=='info':
        print(len(T),sum(s['d'] is None for s in T),[ (i,s['d']) for i,s in enumerate(T) if s['d'] and s['d']>13]);
        if T[-1]['d']: print('TOTAL',T[-1]['t']+T[-1]['d'])
    if m=='one':
        for a in sys.argv[2:]: j=int(a);chunk(T,j*5,min(j*5+5,len(T)),f'{S}/seg/{j:03d}.mp4')
