"""Renderer: layered 2.5D cartoon animation from prepared shots. usage: rend.py still t out.png | range f0 f1 out.mp4 | full jobs"""
import sys,os,json,math,random,subprocess,re,functools
import numpy as np,skia
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VW,VH,FPS=1920,1080,30
TL=json.load(open(W+'/tl.json')); SH=TL['shots']; TOT=TL['total']
ENV=np.load(W+'/env.npy')  # voice envelope per frame 0..1
STARTS=[s['a'] for s in SH]
def cl(x,a=0,b=1): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def eio(x): x=cl(x); return x*x*(3-2*x)
def back(x): x=cl(x); c=1.70158; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def ns(t,s): # smooth noise -1..1
    return math.sin(t*1.7+s)*.5+math.sin(t*2.9+s*2.3)*.3+math.sin(t*5.3+s*.7)*.2
@functools.lru_cache(maxsize=4)
def load(k):
    d=f'{W}/pre/{k}/'; J=json.load(open(d+'f.json'))
    im={n:skia.Image.open(d+f) for n,f in (('full','full.jpg'),('bg','bg.jpg'),('fg','fg.png'))}
    im['mo']=[skia.Image.open(d+f) for f in ('mo_a.png','mo_b.png') if os.path.exists(d+f)]
    im['bl']=skia.Image.open(d+'blink.png') if os.path.exists(d+'blink.png') else None
    return im,J
NX,NY=40,23
IDX=[]
for j in range(NY):
    for i in range(NX):
        a=j*(NX+1)+i; IDX+=[a,a+1,a+NX+1,a+1,a+NX+2,a+NX+1]
GX,GY=np.meshgrid(np.linspace(0,1,NX+1),np.linspace(0,1,NY+1)); GX=GX.ravel();GY=GY.ravel()
SAMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def mesh(c,img,dx,dy,alpha=1.0):
    iw,ih=img.width(),img.height(); tx=GX*iw; ty=GY*ih
    P=np.stack([tx+dx,ty+dy],1).tolist(); T=np.stack([tx,ty],1).tolist()
    v=skia.Vertices.MakeCopy(skia.Vertices.kTriangles_VertexMode,[skia.Point(*p) for p in P],[skia.Point(*p) for p in T],None,IDX)
    p=skia.Paint(Shader=img.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,SAMP),AntiAlias=True)
    if alpha<1: p.setAlphaf(alpha)
    c.drawVertices(v,p,skia.BlendMode.kSrcOver)
def view(s,J,sub,t0,t1,t):
    """camera (cx,cy,zoom) in image unit coords for sub-cut"""
    p=cl((t-t0)/max(.01,t1-t0)); f=main_face(s,J); m=s['mood']; r=random.Random(s['id']+str(sub))
    base=1.03
    if s['id'] in('s056','s158','s030'): return .5,.47,1.015+.05*p
    if sub%2==0:
        cx,cy=.5,.5; z0,z1=(base,1.10) if r.random()<.72 else (1.12,base)
        if f: fx,fy=f[0]+f[2]/2,f[1]+f[3]/2; cx+=(fx-.5)*.10*eio(p); cy+=(fy-.5)*.08*eio(p)
        if m=='act': z0,z1=1.05,1.17
        if r.random()<.35 and m!='sad': cx+=(p-.5)*.035*r.choice([-1,1])
    else:
        if f: cx,cy=f[0]+f[2]/2,f[1]+f[3]*.55; z=cl(.52/max(f[3],.05),1.3,1.75)
        else: cx,cy=.5+r.uniform(-.08,.08),.46; z=1.38
        z0,z1=z,z*1.07
        cx+=(p-.5)*.02*r.choice([-1,1])
    z=z0+(z1-z0)*(p if m!='act' else eo(p))
    # cut-in energy
    d=t-t0
    if m=='act': z*=1+.10*(1-eo(d/.22))
    elif m in('fun','std'): z*=1+.045*(1-eo(d/.25))
    return cx,cy,z
def main_face(s,J,t=None):
    F=J['faces']
    if not F: return None
    i=s.get('face')
    if t is not None:
        for (a,b),q in zip(s['talk'],s.get('tf',[])):
            if a<=t<=b and q is not None: i=q
    f=F[i] if i is not None and i<len(F) else max(F,key=lambda f:f[2]*f[3])
    return [f[0]/1024,f[1]/576,f[2]/1024,f[3]/576]
def mok(s,t):
    if s.get('mf') is None: return True
    return any(a<=t<=b and q==s['mf'] for (a,b),q in zip(s['talk'],s['tf']))
def fxrng(s): return random.Random(s['id'])
def glow(c,x,y,r,col,a):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),r,[skia.Color4f(col[0],col[1],col[2],a).toColor(),skia.Color4f(col[0],col[1],col[2],0).toColor()]),BlendMode=skia.BlendMode.kPlus)
    c.drawCircle(x,y,r,p)
def fx(c,s,t,d):
    F=s['fx']; r=fxrng(s)
    if 'smoke' in F:
        for i in range(9):
            sp=r.uniform(50,120);x0=r.uniform(0,VW);ph=r.random()*10;life=5;u=((t+ph)%life)/life
            y=VH+80-u*(VH*.9);x=x0+60*math.sin(t*.8+ph);R=90+200*u;a=.20*math.sin(math.pi*u)
            c.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),R,[skia.Color4f(.12,.1,.12,a).toColor(),skia.Color4f(.12,.1,.12,0).toColor()])))
    if 'ember' in F:
        glow(c,VW*.5,VH*1.05,1100,(1,.45,.1),.16+.06*ns(t*5,3))
        for i in range(46):
            ph=r.random()*9;sp=r.uniform(.25,.6);u=(t*sp+ph)%1;x=r.uniform(0,VW)+70*math.sin(t*2+ph*7);y=VH*(1.05-1.15*u);R=r.uniform(2.5,6)*(1-u*.5)
            glow(c,x,y,R*4,(1,.5,.1),.35*(1-u)); c.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,.8,.35,1-u)))
    if 'mote' in F:
        for i in range(34):
            ph=r.random()*9;sp=r.uniform(.05,.13);u=(t*sp+ph)%1;x=r.uniform(0,VW)+50*math.sin(t*.7+ph*7);y=VH*(1.05-1.1*u);R=r.uniform(3,8);a=math.sin(math.pi*u)*(.55+.45*math.sin(t*3+ph*5))
            glow(c,x,y,R*4,(1,.82,.35),.38*a); c.drawCircle(x,y,R*.6,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,.97,.8,.9*a)))
    if 'dustm' in F:
        for i in range(22):
            ph=r.random()*9;sp=r.uniform(.03,.07);u=(t*sp+ph)%1;x=r.uniform(0,VW)+40*math.sin(t*.5+ph*7);y=VH*(1.05-1.1*u);R=r.uniform(2,4.5)
            c.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.8,.9,1,.35*math.sin(math.pi*u))))
    if 'leaf' in F:
        for i in range(7):
            ph=r.random()*9;sp=r.uniform(.10,.2);u=(t*sp+ph)%1.2;x=VW*(1.1-u*1.1)+60*math.sin(t*1.4+ph);y=r.uniform(-.1,.8)*VH+u*280+26*math.sin(t*2.2+ph*3);R=r.uniform(9,17)
            c.save();c.translate(x,y);c.rotate(t*90*r.choice([-1,1])+ph*50);c.scale(1,.35+.6*abs(math.sin(t*2.4+ph)))
            pa=skia.Path();pa.moveTo(-R,0);pa.quadTo(0,-R*.9,R,0);pa.quadTo(0,R*.9,-R,0)
            col=r.choice([(.36,.72,.16),(.5,.8,.2),(.95,.75,.3)])
            c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,1)));c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.4,Color4f=skia.Color4f(.05,.1,.05,1)));c.restore()
    if 'feather' in F or 'conf' in F or 'flour' in F:
        k='conf' if 'conf' in F else 'feather' if 'feather' in F else 'flour'
        for i in range(40 if k=='conf' else 24):
            ph=r.random()*9;sp=r.uniform(.18,.4);u=(t*sp+ph)%1.15;x=r.uniform(0,VW)+60*math.sin(t*1.6+ph*5);y=-60+u*(VH+120)
            c.save();c.translate(x,y);c.rotate(t*110*r.choice([-1,1])+ph*70)
            if k=='conf': c.scale(1,abs(math.sin(t*5+ph*4)));c.drawRect(skia.Rect(-9,-6,9,6),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*r.choice([(1,.3,.3),(1,.8,.2),(.3,.8,.4),(.3,.6,1),(1,.5,.8)]),1)))
            elif k=='feather':
                c.drawOval(skia.Rect(-20,-6,20,6),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.75,.77,.82,1)));c.drawOval(skia.Rect(-20,-6,20,6),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.4,Color=0xFF22222A));c.drawLine(-26,0,20,0,skia.Paint(AntiAlias=True,StrokeWidth=2,Color=0xFF22222A))
            else: c.drawCircle(0,0,r.uniform(3,9),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,.8)))
            c.restore()
    if 'rain' in F:
        c.drawRect(skia.Rect(0,0,VW,VH),skia.Paint(Color4f=skia.Color4f(.08,.14,.3,.10)))
        for lay in range(2):
            pa=skia.Path()
            for i in range(80):
                L=r.uniform(40,80)*(1+lay*.6);sp=r.uniform(1.8,2.5)*(1+lay*.4);u=(t*sp+r.random())%1.1;x=r.uniform(-100,VW+250)-u*170;y=-90+u*(VH+180);pa.moveTo(x,y);pa.lineTo(x-L*.16,y+L)
            c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2+lay*1.3,Color4f=skia.Color4f(.78,.88,1,.34+.12*lay)))
        pa=skia.Path()
        for i in range(26):
            u=(t*2.6+r.random())%1;x=r.uniform(0,VW);y=r.uniform(.80,1)*VH
            if u<.5: pa.addOval(skia.Rect(x-30*u,y-8*u,x+30*u,y+8*u))
        c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2,Color4f=skia.Color4f(.85,.93,1,.4)))
    if 'light' in F:
        for q in (.25,.42):
            e=d-q
            if 0<=e<.3: c.drawRect(skia.Rect(0,0,VW,VH),skia.Paint(Color4f=skia.Color4f(.85,.9,1,.6*(1-e/.3)**2)))
    if 'speed' in F:
        rr=random.Random(int(t*12)*31+len(s['id'])); pa=skia.Path()
        for i in range(34):
            a=rr.uniform(0,2*math.pi);w=rr.uniform(.004,.014);r0=rr.uniform(780,1020);R=1500
            pa.moveTo(VW/2+math.cos(a)*r0,VH/2+math.sin(a)*r0*.62);pa.lineTo(VW/2+math.cos(a-w)*R,VH/2+math.sin(a-w)*R);pa.lineTo(VW/2+math.cos(a+w)*R,VH/2+math.sin(a+w)*R);pa.close()
        c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,.55)))
    if 'wave' in F:
        f=s.get('_f') or (.5,.45)
        for i in range(5):
            u=((t*1.5+i/5)%1);R=120+u*1200
            c.drawCircle(f[0]*VW,f[1]*VH,R,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=14*(1-u)+2,Color4f=skia.Color4f(1,1,1,.5*(1-u))))
_vig=None
def vig(c,a,col=(0,0,0)):
    c.drawRect(skia.Rect(0,0,VW,VH),skia.Paint(Shader=skia.GradientShader.MakeRadial((VW/2,VH/2),1180,[skia.Color4f(*col,0).toColor(),skia.Color4f(*col,0).toColor(),skia.Color4f(*col,a).toColor()],[0,.52,1])))
def frame(c,n):
    t=n/FPS; import bisect
    i=cl(bisect.bisect_right(STARTS,t+1e-6)-1,0,len(SH)-1); s=SH[i]; im,J=load(s['k'])
    d=t-s['a']; cuts=[s['a']]+s['cuts']+[s['b']]; sub=0
    while sub<len(cuts)-2 and t+1e-6>=cuts[sub+1]: sub+=1
    cx,cy,z=view(s,J,sub+s.get('off',0),cuts[sub],cuts[sub+1],t); m=s['mood']
    e=float(ENV[min(n,len(ENV)-1)]); sp=s['talk'](t) if callable(s['talk']) else any(a<=t<=b for a,b in s['talk'])
    # camera shake / handheld
    A={'act':5,'std':1.6,'fun':1.6,'sus':1.8,'sad':1.0}[m]; shx=A*ns(t*(3 if m=='act' else .8),i);shy=A*ns(t*(3.4 if m=='act' else .9),i+9)
    for h in s['hits']:
        q=t-h
        if 0<=q<.45: k=(1-q/.45)**2*20; shx+=k*math.sin(q*70);shy+=k*math.cos(q*83)
    if s['shout'] and sp: shx+=7*e*math.sin(t*75);shy+=7*e*math.cos(t*91)
    if m=='sus': z*=1+.006*max(0,math.sin(t*2*math.pi*1.1))**8
    iw,ih=im['full'].width(),im['full'].height(); S=VW/iw
    hw,hh=.5/z,.5/z; cx=cl(cx,hw+.004,1-hw-.004);cy=cl(cy,hh+.006,1-hh-.006)
    layered=.02<J['cov']<.90
    def cam(par):
        zz=1+(z-1)*par if sub+s.get('off',0)==0 or z<1.2 else z*(1+(par-1)*.08)
        zz=max(zz,1.012)
        h=.5/zz; x=cl(.5+(cx-.5)*(1 if z>1.25 else 1),h,1-h);y=cl(.5+(cy-.5),h,1-h)
        c.translate(VW/2,VH/2);c.scale(zz*S,zz*S);c.translate(-x*iw-shx*par,-y*ih-shy*par)
    c.clear(0xFF000000)
    r=fxrng(s); ph=r.random()*6; H=1-GY; fr={'act':1.5,'fun':1.0,'std':.8,'sus':.5,'sad':.38}[m]; Q={'act':9,'fun':6,'std':4.5,'sus':3,'sad':3}[m]
    dx=Q*np.sin(2*math.pi*fr*t+ph-GY*1.2)*H**1.4; dy=-Q*.55*np.abs(np.sin(2*math.pi*fr*t+ph))*H + 0*GX
    if m=='act' : dy=dy-6*abs(math.sin(2*math.pi*2.2*t))*np.ones_like(GX)
    en=eo(d/.28)   # squash & settle on entry
    if m in('act','fun') and sub==0: dy=dy+(1-back(d/.32))*46*H
    f=main_face(s,J,t)
    if f:
        fx0,fy0,fw,fh=f; ux=(GX-(fx0+fw/2))/(fw*.75);uy=(GY-(fy0+fh*.5))/(fh*.8); w=np.exp(-(ux**2+uy**2)*1.6)
        nod=(2.2*math.sin(t*3.1+ph)+(e*10 if sp else 0)); dx=dx+w*3*math.sin(t*2.3+ph);dy=dy-w*nod*fh*2
        if sp and not (im['mo'] and mok(s,t)):
            jw=np.exp(-(((GX-(fx0+fw/2))/(fw*.33))**2+((GY-(fy0+fh*.86))/(fh*.16))**2)); dy=dy+jw*e*fh*ih*.085
    ex=30/ iw
    if layered:
        c.save();cam(.72);c.drawImageRect(im['bg'],skia.Rect(-8,-8,iw+8,ih+8),SAMP);c.restore()
        c.save();cam(1.0+.14*(z>1)); 
        edge=np.minimum(1,np.minimum(GX,1-GX)*14); dx=dx*edge; dy=dy*np.where(GY>.98,0,1)
        mesh(c,im['fg'],dx,dy)
        ov(c,im,s,J,t,e,sp,dx,dy);c.restore()
    else:
        ed=np.minimum(1,np.minimum(np.minimum(GX,1-GX),np.minimum(GY,1-GY))*14); dx=dx*ed*.8;dy=dy*ed*.8
        c.save();cam(1);mesh(c,im['full'],dx,dy);ov(c,im,s,J,t,e,sp,dx,dy);c.restore()
    if 'wave' in s['fx'] and f:
        s['_f']=(cl(.5+((f[0]+f[2]/2)-cx)*z),cl(.5+((f[1]+f[3]*.75)-cy)*z))
    fx(c,s,t,d)
    if m=='sus': vig(c,.55)
    elif m=='sad': vig(c,.38,(.02,.02,.08))
    else: vig(c,.16)
    for h in s['hits']:
        q=t-h
        if 0<=q<.12: c.drawRect(skia.Rect(0,0,VW,VH),skia.Paint(Color4f=skia.Color4f(1,1,1,.75*(1-q/.12))))
    # act transitions: cartoon iris
    for T in TL['iris']:
        q=t-T
        if -.42<=q<.42:
            R=1120*(eio(abs(q)/.42)); p=skia.Path();p.addRect(skia.Rect(0,0,VW,VH));p.addCircle(VW/2,VH/2,max(R,.1));p.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF000000))
    for a,b in TL['black']:
        if a<=t<b: c.clear(0xFF000000)
    if t<.35: c.drawRect(skia.Rect(0,0,VW,VH),skia.Paint(Color4f=skia.Color4f(0,0,0,1-t/.35)))
    if t>TOT-1.2: c.drawRect(skia.Rect(0,0,VW,VH),skia.Paint(Color4f=skia.Color4f(0,0,0,cl((t-TOT+1.2)/1.1))))
def ov(c,im,s,J,t,e,sp,dx,dy):
    """mouth / blink patches: full-size transparent overlays warped with the same mesh"""
    if im['mo'] and sp and mok(s,t):
        k=0 if e<.16 else None if e<.36 else 1
        if k is not None and k<len(im['mo']): mesh(c,im['mo'][k],dx,dy)
    if im['bl'] is not None:
        b=(t+len(s['id'])*.37+fxrng(s).random()*2)%2.6
        if b<.13: mesh(c,im['bl'],dx,dy)
def rng(f0,f1,out):
    su=skia.Surface(VW,VH);c=su.getCanvas()
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{VW}x{VH}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for n in range(f0,f1):
        c.save();frame(c,n);c.restore(); ff.stdin.write(su.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        if (n-f0)%600==0: print(out[-9:],n-f0,f1-f0,flush=True)
    ff.stdin.close();ff.wait()
if __name__=='__main__':
    if sys.argv[1]=='still':
        for q in sys.argv[2:]:
            su=skia.Surface(VW,VH);frame(su.getCanvas(),int(float(q)*FPS));su.makeImageSnapshot().save(f'{W}/build/st_{float(q):07.2f}.png',skia.kPNG)
    elif sys.argv[1]=='range': rng(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    else:
        J=int(sys.argv[2]);N=int(TOT*FPS);per=300;os.makedirs(W+'/build/p',exist_ok=True);job=[(a,min(N,a+per)) for a in range(0,N,per)]
        from concurrent.futures import ThreadPoolExecutor
        def go(x):
            o=f'{W}/build/p/{x[0]:06d}.mp4'
            if not os.path.exists(o): subprocess.check_call([sys.executable,__file__,'range',str(x[0]),str(x[1]),o+'.tmp.mp4']);os.rename(o+'.tmp.mp4',o)
        with ThreadPoolExecutor(J) as ex: list(ex.map(go,job))
        open(W+'/build/l.txt','w').write(''.join(f"file '{W}/build/p/{a:06d}.mp4'\n" for a,_ in job))
        subprocess.check_call(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'/build/l.txt','-c','copy',W+'/build/v.mp4']);print('done',N/FPS)
