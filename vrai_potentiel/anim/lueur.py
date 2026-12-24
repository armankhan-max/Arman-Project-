"""golden potential: ghosts, halos, motes. All drawing is in plate pixels unless noted."""
from zero import *
import stage as ST, props as PR
from sheet import defq
GOLD=[(0,(110,48,8)),(.35,(214,118,18)),(.62,(255,190,52)),(.85,(255,232,140)),(1,(255,252,226))]
def _lut():
    R=[[],[],[]]
    for i in range(256):
        x=i/255
        for (a,ca),(b,cb) in zip(GOLD,GOLD[1:]):
            if a<=x<=b: 
                k=(x-a)/(b-a); [R[j].append(int(lerp(ca[j],cb[j],k))) for j in range(3)]; break
    return R
_L=_lut(); ID=list(range(256))
LUM=sk.ColorFilters.Matrix([.23,.45,.085,0,.24, .23,.45,.085,0,.24, .23,.45,.085,0,.24, 0,0,0,1,0])
GOLDF=sk.ColorFilters.Compose(sk.TableColorFilter.MakeARGB(ID,*_L),LUM)
def K(*keys):
    """piecewise smooth curve K((t,v),(t,v)...)"""
    def f(t):
        if t<=keys[0][0]: return keys[0][1]
        for (a,x),(b,y) in zip(keys,keys[1:]):
            if t<=b: return lerp(x,y,smooth((t-a)/max(b-a,1e-6)))
        return keys[-1][1]
    return f
def flick(f,amt=.5,seed=1):
    def g(t):
        v=f(t) if callable(f) else f; n=math.sin(t*17+seed)*math.sin(t*7.3+seed*2)+.6*math.sin(t*31+seed*3); return v*clamp(1-amt*max(0,n))
    return g
def _val(v,t): return v(t) if callable(v) else v
def ghostpic(rig,q,L=None):
    rec=sk.PictureRecorder(); cc=rec.beginRecording(sk.Rect.MakeLTRB(-220,-330,220,80)); rig.draw(cc,q,L or Light((-.4,-.9),shade=(.62,.62,.62)),pitch=.08,ol=1.2); return rec.finishRecordingAsPicture()
def pot(s,a,cast,pose='rest',emo='happy',k=1.,scale=2.1,dx=0.,dy=0.,yaw=None,hold=None,extra=None,extra_back=None,anim=None,layer='back',legs=1,sit=None,al=.80,motes=1,ray=1,px=None,ppm=None,seed=0,R=None,L_=None):
    """ghost of light behind actor a (or at px,ppm). k: strength 0..1 (fn of t). dx,dy in metres. extra(c,t): drawn in ghost cm space in front; same gold."""
    look=cast if isinstance(cast,Look) else LOOKS[cast]; rig=Actor(cast if isinstance(cast,str) else 'you',look,seed or 7); r=random.Random(seed+5); M=[(r.uniform(-1,1),r.random(),r.uniform(.5,1.3),r.random()*6.3) for _ in range(int(26*motes))]
    def f(c,t):
        v=_val(k,t)
        if v<.012: return
        if a is not None: x,y,p,_=a.root(t); y-=(a.sit or 0)*0
        else: (x,y),p=px,ppm
        S=_val(scale,t); m=p/100*look.h*S; gx=x+dx*p; gy=y+dy*p; H=170*m
        q=defq(t+s.t0,pose=pose,emo=emo,yaw=_val(yaw,t) if yaw is not None else 0,legs=legs)
        n=math.sin(t*1.1+seed); q['hroll']+=2*n; q['sway']+=1.2*n; q['wind']=.5*math.sin(t*.8); 
        if sit is not None: q['sit']=sit; q['footR']=(9,0,26); q['footL']=(9,0,26)
        q['handR'],q['handL']=list(q['handR']),list(q['handL'])
        if R: q['handR']=list(R[:3]); q['shapeR']=HAND[R[3]] if len(R)>3 else HAND['grip']
        if L_: q['handL']=list(L_[:3]); q['shapeL']=HAND[L_[3]] if len(L_)>3 else HAND['grip']
        if hold: q['propR']=hold
        if anim: anim(q,t)
        pic=ghostpic(rig,q); v2=min(1,v)
        # halo + rays
        cy=gy-H*.55; rad=H*(.75+.03*math.sin(t*2)); g=sk.Paint(Shader=sk.GradientShader.MakeRadial((gx,cy),rad,[sk.Color(255,206,92,int(150*v2)),sk.Color(255,160,40,int(62*v2)),sk.Color(255,140,30,0)],[0,.5,1])); g.setBlendMode(sk.BlendMode.kScreen); c.drawCircle(gx,cy,rad,g)
        if ray:
            for i in range(9):
                an=i*math.tau/9+t*.10; w=.07+.03*math.sin(t*1.3+i*2); L=rad*1.25; pa=poly([(gx,cy),(gx+math.cos(an-w)*L,cy+math.sin(an-w)*L),(gx+math.cos(an+w)*L,cy+math.sin(an+w)*L)])
                c.drawPath(pa,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((gx,cy),L,[sk.Color(255,214,110,int(70*v2)),sk.Color(255,170,60,0)])))
        b=sk.Rect.MakeLTRB(gx-215*m,gy-320*m,gx+215*m,gy+60*m)
        def body(cc):
            if extra_back: cc.save(); extra_back(cc,t); cc.restore()
            cc.drawPicture(pic)
            if extra: cc.save(); extra(cc,t); cc.restore()
        glowp=sk.Paint(); glowp.setImageFilter(sk.ImageFilters.Blur(6*m+4,6*m+4)); glowp.setColorFilter(sk.ColorFilters.Matrix([0,0,0,0,1, 0,0,0,0,.74, 0,0,0,0,.25, 0,0,0,.9*v2,0])); glowp.setBlendMode(sk.BlendMode.kScreen)
        c.saveLayer(b,glowp); c.translate(gx,gy); c.scale(m,m); body(c); c.restore()
        bp=sk.Paint(); bp.setColorFilter(GOLDF); bp.setAlphaf(al*v2); c.saveLayer(b,bp); c.translate(gx,gy); c.scale(m,m); body(c); c.restore()
        for dx_,ph,z,w in M:
            u=(t*.16*z+ph)%1; X=gx+(dx_*95+9*math.sin(t*1.3+w))*m; Y=gy-u*215*m; A=v2*min(1,u*6)*(1-u); c.drawCircle(X,Y,(1.0+z)*m*1.0,fill('fff0a8',.85*A,blur=.7*m))
    s.prop(f,layer); return f
def flame(s,a,k=1.,r=.16,at='head',dy=-.42,dx=0.,layer='back',px=None,ppm=None):
    """small candle of light (weak potential)"""
    def f(c,t):
        v=_val(k,t)
        if v<.01: return
        if a is not None: x,y=a.point(at,t); p=a.root(t)[2]
        else: (x,y),p=px,ppm
        x+=dx*p; y+=dy*p; R=r*p*(.9+.1*math.sin(t*9)+.05*math.sin(t*23)); c.drawCircle(x,y,R*3.2,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((x,y),R*3.2,[sk.Color(255,200,90,int(210*min(1,v))),sk.Color(255,150,40,0)]))); 
        for w,h,col in((.75,1.5,'ff9a2a'),(.5,1.05,'ffd257'),(.24,.6,'fffbe0')):
            g=sk.Path(); W_=R*w*v**.4; H=R*h*v**.4; o=math.sin(t*7)*R*.12; g.moveTo(x+o,y-H*1.2); g.cubicTo(x+W_*.3,y-H*.5,x+W_,y-H*.1,x+W_*.7,y+H*.35); g.cubicTo(x+W_*.4,y+H*.7,x-W_*.4,y+H*.7,x-W_*.7,y+H*.35); g.cubicTo(x-W_,y-H*.1,x-W_*.3,y-H*.5,x+o,y-H*1.2); c.drawPath(g,fill(col,min(1,v*1.4)))
    s.prop(f,layer); return f
def aura(s,a,k=1.,r=.8,layer='back',col=(255,196,84)):
    def f(c,t):
        v=_val(k,t)
        if v<.01: return
        x,y=a.point('head',t); p=a.root(t)[2]; R=r*p*(1+.04*math.sin(t*2.2)); y+=.18*p; c.drawCircle(x,y,R,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((x,y),R,[sk.Color(*col,int(230*min(1,v))),sk.Color(col[0],int(col[1]*.8),int(col[2]*.5),int(90*min(1,v))),sk.Color(col[0],int(col[1]*.7),20,0)],[0,.45,1])))
    s.prop(f,layer); return f
def eyes(s,a,k=1.):
    """golden reflection over the seer's face"""
    def f(c,t):
        v=_val(k,t)
        if v<.01: return
        x,y=a.point('head',t); p=a.root(t)[2]; R=.33*p; c.drawCircle(x,y,R,sk.Paint(BlendMode=sk.BlendMode.kSoftLight,Shader=sk.GradientShader.MakeRadial((x,y),R,[sk.Color(255,200,60,int(200*min(1,v))),sk.Color(255,180,40,int(120*min(1,v))),sk.Color(255,170,40,0)],[0,.7,1])))
    s.prop(f,'mid'); return f
def motes(n=60,seed=3,k=1.,up=60,layer='screen',sz=1.):
    r=random.Random(seed); F=[(r.uniform(0,1980),r.uniform(0,1160),r.uniform(1.5,5)*sz,r.uniform(.5,1.4),r.random()*6.3) for _ in range(n)]
    def f(c,t):
        v=_val(k,t)
        if v<.01: return
        for x,y,R,z,w in F: X=x+26*math.sin(t*.7*z+w); Y=(y-up*z*t)%1160-40; c.drawCircle(X,Y,R,fill('ffe9a0',v*(.45+.35*math.sin(t*2*z+w)),blur=R*.6))
    f.layer=layer; return f
def wash(k,col='ffcf6a',layer='screen'):
    """light flooding the frame"""
    def f(c,t):
        v=_val(k,t)
        if v>.004: c.drawRect(sk.Rect.MakeWH(1920,1080),fill(col,min(1,v),blend=sk.BlendMode.kScreen))
    f.layer=layer; return f
def night(k=.35,col='0a0a30'):
    def f(c,t):
        v=_val(k,t)
        if v>.004: c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),fill(col,min(1,v)))
    return f
def spot(s,a,k=.6,w=.55):
    """darkness around one person"""
    def f(c,t):
        v=_val(k,t); x,y=a.point('head',t); p=a.root(t)[2]; y+=.35*p; R=2.6*w*p*2; c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),sk.Paint(Shader=sk.GradientShader.MakeRadial((x,y),R,[sk.Color(8,4,28,0),sk.Color(8,4,28,int(255*v*.55)),sk.Color(8,4,28,int(255*v))],[0.25,.6,1])))
    s.prop(f,'top'); return f
# ---- things held by ghosts (cm)
def baton(c,act=None,h=None,ang=0): c.drawLine(0,4,3,-34,stroke(INK,2.6)); c.drawLine(0,4,3,-34,stroke('ffffff',1.5)); c.drawCircle(0,5,2.6,fill(INK)); c.drawCircle(0,5,1.9,fill('e8c890'))
def mic(c,act=None,h=None,ang=0): c.drawLine(0,8,0,-7,stroke(INK,6)); c.drawLine(0,8,0,-7,stroke('4a4a66',3.6)); c.drawCircle(0,-10,5,fill(INK)); c.drawCircle(0,-10,4,fill('c8d0dc'))
def pen_(c,act=None,h=None,ang=0): c.drawLine(0,5,-3,-12,stroke(INK,3)); c.drawLine(0,5,-3,-12,stroke('ffffff',1.6))
def flower(c,act=None,h=None,ang=0):
    for i,(x,y) in enumerate(((-9,-16),(0,-22),(9,-15),(-4,-11),(5,-9))):
        c.drawLine(0,6,x,y,stroke('5a9a4a',1.6)); 
        for k_ in range(6): c.drawCircle(x+3.4*math.cos(k_*1.05),y+3.4*math.sin(k_*1.05),2.4,fill(INK)); 
        for k_ in range(6): c.drawCircle(x+3.4*math.cos(k_*1.05),y+3.4*math.sin(k_*1.05),1.8,fill(('ffd0e0','ffffff','ffe08a')[i%3]))
        c.drawCircle(x,y,2.2,fill('b06a1a'))
    ol(c,poly([(-7,-4),(7,-4),(3,10),(-3,10)]),'f4ead8',1)
def glove(c,act=None,h=None,ang=0): ol(c,ov(-9,-13,9,6),'e2452f',1.4); ol(c,ov(-11,-6,-3,3),'e2452f',1.2); ol(c,bx(-6,5,12,6,1),'ffffff',1.2)
def city(c,t):
    r=random.Random(4)
    for i in range(11):
        x=-150+i*28; h=r.uniform(60,170); w=r.uniform(17,25); ol(c,bx(x,-h,w,h,1),mix('c9a060','ffe6a8',r.random()),1)
        for j in range(int(h//12)): [c.drawRect(sk.Rect.MakeXYWH(x+3+k_*6,-h+5+j*12,3,5),fill('fff8d8' if (i*3+j+k_)%3 else '8a5a20')) for k_ in range(int((w-4)//6))]
    p=sk.Path(); p.moveTo(-205,-30); p.quadTo(-170,-150,-120,-40); c.drawPath(p,stroke('ffe6a8',3)); [c.drawLine(-205+i*9,-30,-205+i*9,-34-100*math.sin(i/9*3.14),stroke('ffe6a8',1)) for i in range(1,9)]; c.drawLine(-215,-30,-110,-30,stroke('ffffff',4))
def desk_book(c,t): ol(c,bx(-46,-62,92,7,2),'b9783f'); ol(c,bx(-40,-55,5,55,1),'b9783f'); ol(c,bx(35,-55,5,55,1),'b9783f'); ol(c,poly([(-24,-64),(0,-61),(0,-72),(-22,-75)]),'ffffff',1); ol(c,poly([(24,-64),(0,-61),(0,-72),(22,-75)]),'ffffff',1); [c.drawLine(4,-70+i*2,19,-72+i*2,stroke(INK,.6)) for i in range(4)]
def bedpat(c,t):
    """hospital bed with a small patient, to the ghost's right"""
    ol(c,bx(6,-44,96,10,4),'ffffff'); ol(c,bx(98,-74,6,74,2),'d0d8e0'); ol(c,bx(8,-34,5,34,1),'d0d8e0'); ol(c,ov(74,-62,98,-42),'f4f4ff'); ol(c,ov(70,-70,92,-48),'fdf6ea'); c.drawLine(77,-60,77,-57,stroke(INK,1.6)); c.drawLine(84,-60,84,-57,stroke(INK,1.6)); c.drawPath(spline([(77,-54),(80.5,-52),(84,-54)],False),stroke(INK,1.2)); ol(c,spline([(8,-40),(20,-54),(60,-54),(74,-46),(74,-38),(8,-36)]),'cfe0f4'); a=limb([(70,-46),(52,-52),(30,-56)],[4,3.4,3.4]); ol(c,a,'fdf6ea',1.2)
def crowdhands(c,t,n=26,w=230,y=0):
    r=random.Random(9)
    for i in range(n):
        x=-w+2*w*i/(n-1)+r.uniform(-4,4); h=r.uniform(10,26)+5*math.sin(t*4+i); c.drawCircle(x,y-8,6.5,fill(INK)); c.drawLine(x+6,y-4,x+9,y-h-10,stroke(INK,3.6))
# ================================================================ staging shortcuts
_actor0=Shot.actor
def _actor(s,name,at=None,**k):
    if isinstance(at,str) and 'seat' in at:
        X,Y,Z=s.mark(at); a=_actor0(s,name,(X,Y,0.),**dict(k,sit=Z)); a.slot={'r1':2,'r2':1}.get(at[:2],0) if s.pname=='class_front' else 0; return a
    if getattr(s,'pname','')=='class_front' or (k.get('px') is not None and str(getattr(s,'pname','')).startswith(('kitchen_noon','kitchen_wide'))): k.setdefault('layer',1)
    return _actor0(s,name,at,**k)
Shot.actor=_actor
LOOKS['noras']=LOOKS['starnora']
def C(s,plate,n,emo='neutral',pose='rest',m=1.35,m1=None,yaw=-8,look=None,x=1152,y=1540,ppm=620,blur=0,dx=0,dy=0,hold=None,holdL=None,nf=0,grade=None,**k):
    """single on a blurred plate"""
    if pl_(s,plate,blur,grade): pass
    a=act(s,n,px=(x,y),ppm=ppm,yaw=yaw,emo=emo,pose=pose,look=look,**k)
    if hold: a.hold(0,'R',hold)
    if holdL: a.hold(0,'L',holdL)
    if not nf: fr(s,a,m*.88,(m1 or m*.9)*.88,dx=dx,dy=dy)
    return a
def pl_(s,plate,blur=0,grade=None):
    k={}
    if blur: k['blur']=blur
    if grade: k['grade']=grade
    pl(s,plate,**k); return s
def D(s,plate,n1,n2,e1='neutral',e2='neutral',p1='rest',p2='rest',m=1.95,m1=None,xa=830,xb=1480,y=1470,ya=None,yb=None,ppm=520,blur=0,y1=28,y2=-28,dx=0,dy=0,grade=None,k1={},k2={},see=1):
    pl_(s,plate,blur,grade); a=act(s,n1,px=(xa,ya or y),ppm=ppm,yaw=y1,emo=e1,pose=p1,**k1); b=act(s,n2,px=(xb,yb or y),ppm=ppm,yaw=y2,emo=e2,pose=p2,**k2)
    if see: a.do(-5,look=b.name,dur=.01); b.do(-5,look=a.name,dur=.01)
    fr(s,[a,b],m,m1 or m*.92,dx=dx,dy=dy); return a,b
def ppl(s,marks,seed=1,yaw=0,look=None,emo=None,pose=None,scale=1.16,names=None,**k):
    A=[]
    for i,m in enumerate(marks):
        L=crowd_look(seed+i); y=yaw(i) if callable(yaw) else yaw; kk=dict(k)
        
        e=(emo[i%len(emo)] if isinstance(emo,(list,tuple)) else emo) or ['neutral','warm','happy','curious'][(i+seed)%4]; p=(pose[i%len(pose)] if isinstance(pose,(list,tuple)) else pose) or ['pockets','rest','hips','crossed'][i%4]
        at,px=(m,None) if isinstance(m,str) or len(m)==3 else (None,m); 
        a=s.actor(f'cr{seed+i}',at,cast=L,yaw=y,emo=e,pose=p,look=look,speaker='-',scale=scale if at is not None else 1,**({} if at is not None else dict(px=px,ppm=k.get('ppm',480))),**{q:v for q,v in kk.items() if q!='ppm'}); A.append(a)
    return A
def cp(s,*a,ease='smooth'):
    """camera path: (t,x,y,z) keys in plate fractions"""
    t0,x,y,z=a[0]; s.cam(0,x,y,z); pt=s.T(t0)
    for t,x,y,z in a[1:]: tt=s.T(t); s.cam(pt,x,y,z,dur=max(.05,tt-pt),ease=ease); pt=tt
    return s
def cz(s,x,y,z0,z1,x1=None,y1=None): return s.push(z0,z1,x,y,x1,y1)
def sing(a,t0=0,t1=99,amp=.55,hz=.9):
    t0,t1=a.sh.T(t0),a.sh.T(t1)
    def f(q,t):
        if t0<t<t1: k=min(1,(t-t0)*3); q['mopen']=max(q['mopen'],k*amp*(.55+.45*math.sin(t*hz*5.1))); q['round']=.5+.4*math.sin(t*2.1); q['hroll']+=3*math.sin(t*1.5); q['hpitch']-=4+2*math.sin(t*1.1); q['sway']+=1.5*math.sin(t*1.5)
    return mod(a,f)
def conduct(a,sp=1.,amp=1.):
    def f(q,t): q['handR'][0]+=amp*9*math.sin(t*3.6*sp); q['handR'][1]+=amp*9*math.sin(t*7.2*sp); q['handL'][0]+=amp*6*math.sin(t*3.6*sp+.5); q['handL'][1]+=amp*6*math.cos(t*3.6*sp); q['lean']+=2*math.sin(t*3.6*sp); q['twist']+=4*math.sin(t*1.8*sp); q['hroll']+=3*math.sin(t*3.6*sp)
    return mod(a,f)
CONQ=lambda q,t:(q['handR'].__setitem__(0,q['handR'][0]+10*math.sin(t*3)),q['handR'].__setitem__(1,q['handR'][1]+9*math.sin(t*6)),q['handL'].__setitem__(1,q['handL'][1]+7*math.cos(t*3)))
def lookback(q,t): pass
def rain(k=.5,n=90,seed=4,ang=.12):
    r=random.Random(seed); D_=[(r.uniform(-200,2100),r.uniform(0,1300),r.uniform(1500,2300),r.uniform(28,70)) for _ in range(n)]
    def f(c,t):
        v=_val(k,t)
        for x,y,sp,l in D_: Y=(y+sp*t)%1300-100; X=x-Y*ang; c.drawLine(X,Y,X-l*ang,Y+l,stroke('cfe0ff',2.2,.34*v))
    f.layer='screen'; return f
def specs(c,s=1.,a=0,open_=1):
    c.save(); c.scale(s,s); c.rotate(a)
    for sg in(-1,1): p=ov(sg*6-5,-5,sg*6+5,5); c.drawPath(p,fill('d9f1ff',.45)); c.drawPath(p,stroke(INK,2.)); c.drawLine(sg*6-2,-2.5,sg*6-3.4,1.6,stroke('ffffff',1.2,.9)); 
    c.drawPath(spline([(-1.4,-1),(0,-2),(1.4,-1)],False),stroke(INK,2))
    for sg in(-1,1): c.drawPath(spline([(sg*11,-1),(sg*15,-4.5),(sg*15,-7.5)],False),stroke(INK,1.7))
    c.restore()
def specs_h(c,act=None,h=None,ang=0): c.save(); c.translate(2,-6); specs(c,.9); c.restore()
def cake(c,t,lit=1.,n=7):
    ol(c,ov(-36,-4,36,8),'eef2f8',1.7); p=bx(-28,-26,56,28,5); ol(c,p,'c98a4a',1.8); shd(c,p,5,0)
    q=sk.Path(); q.moveTo(-29,-18); 
    for i in range(8): x=-29+i*58/7; q.lineTo(x,-18) if i==0 else q.quadTo(x-4.1,-8-(i%3)*2.4,x,-17)
    q.lineTo(29,-27); q.quadTo(0,-33,-29,-27); q.close(); ol(c,q,'6e4326',1.6); 
    for x,k in((-20,'e8443a'),(-9,'ffd166'),(3,'8fd0a0'),(14,'e87aa0'),(22,'8fc0ea')): c.drawCircle(x,-22.5,1.4,fill(k))
    v=_val(lit,t)
    for i in range(n):
        x=-21+42*i/(n-1); y=-29-1.5*(1-abs(i-(n-1)/2)/3); rr(c,x-1.2,y-12,2.4,12,.6,('f07a9a','7ac0e8','ffd166')[i%3],.9)
        if v>.02:
            f_=1+.12*math.sin(t*13+i*2); c.drawCircle(x,y-17,11*v*f_,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((x,y-17),11*v*f_,[sk.Color(255,200,90,int(170*v)),sk.Color(255,140,40,0)]))); g=sk.Path(); o=math.sin(t*9+i)*.6; g.moveTo(x+o,y-22*(.4+.6*v)); g.quadTo(x+2.6,y-15,x,y-12.4); g.quadTo(x-2.6,y-15,x+o,y-22*(.4+.6*v)); c.drawPath(g,fill('ffb03a')); c.drawCircle(x,y-14.6,1.2*v,fill('fff6c8'))
        elif t>0: u=(t*.5+i*.13)%1; c.drawPath(spline([(x+math.sin(t*2+j+i)*1.4,y-13-j*5) for j in range(5)],False),stroke('ffffff',1.2,.35))
def boat(c,t,dust=0):
    c.drawLine(0,-30,0,-190,stroke(INK,6)); c.drawLine(0,-30,0,-190,stroke('a8703a',3.4)); b=3*math.sin(t*1.2)
    p=sk.Path(); p.moveTo(6,-184); p.quadTo(64+b,-120,76+b,-46); p.lineTo(6,-46); p.close(); ol(c,p,'fbf4e4',2); shd(c,p,8,0); [c.drawPath(spline([(6,-150+i*34),(26+i*12+b,-146+i*34),(34+i*16+b,-150+i*34)],False),stroke('d8c8a8',1.2)) for i in range(3)]
    p=sk.Path(); p.moveTo(-6,-172); p.quadTo(-44+b,-110,-56+b,-46); p.lineTo(-6,-46); p.close(); ol(c,p,'e8863a',2); shd(c,p,6,0)
    h=sk.Path(); h.moveTo(-104,-36); h.lineTo(112,-40); h.quadTo(86,6,34,8); h.lineTo(-58,8); h.quadTo(-94,2,-104,-36); h.close(); ol(c,h,'b9713a',2.4); c.save(); c.clipPath(h); [c.drawPath(spline([(-110,-24+i*11),(0,-20+i*11),(116,-27+i*11)],False),stroke('7a4424',1.5,.8)) for i in range(4)]; c.drawPath(spline([(-110,-34),(0,-31),(116,-38)],False),stroke('fbf4e4',5)); c.restore(); shd(c,h,0,10)
    for x in(-50,-20,14): c.drawCircle(x,-14,5.4,fill(INK)); c.drawCircle(x,-14,3.6,fill('bfe4f4'))
    for x in(-60,40): ol(c,poly([(x-9,8),(x+9,8),(x+14,26),(x-14,26)]),'8a5a34',1.6)
def lighthouse(c,t,lit=1.,s=1.,day=0):
    c.save(); c.scale(s,s); 
    if lit: 
        for sg in(-1,1):
            an=.07*math.sin(t*.8); L=230; c.drawPath(poly([(0,-120),(sg*L,-120-34+an*90),(sg*L,-120+24+an*90)]),sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(0,0),(sg*L,0)],[sk.Color(255,232,140,int(200*lit)),sk.Color(255,232,140,0)])))
    p=poly([(-13,-106),(13,-106),(21,0),(-21,0)]); ol(c,p,'fbf6ee',1.7); c.save(); c.clipPath(p); [c.drawRect(sk.Rect.MakeLTRB(-30,-92+i*36,30,-74+i*36),fill('d6452f')) for i in range(3)]; c.restore(); shd(c,p,5,0); rr(c,-17,-111,34,6,1,'4a4870',1.4); rr(c,-9,-128,18,18,2,'ffe27a' if lit else '8fa0c0',1.5); ol(c,poly([(-12,-128),(12,-128),(0,-142)]),'d6452f',1.5); rr(c,-4,-16,8,16,3,'5a3420',1.2)
    if lit: c.drawCircle(0,-119,30,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((0,-119),30,[sk.Color(255,240,170,230),sk.Color(255,210,90,0)])))
    c.restore()
import functools as _ft
_PH={}
def photo(c,w=26,t=0):
    """old snapshot: Papi Jo and five-year-old Léo in front of the lighthouse, lit in broad daylight"""
    h=w*.80
    if 'a' not in _PH: _PH['a'],_PH['b']=Actor('papij',LOOKS['papij']),Actor('leo5',LOOKS['leo5'])
    rr(c,-w/2,-h/2,w,h*1.08,.6,'fffaf0',.05*w); c.save(); q=bx(-w*.45,-h*.44,w*.9,h*.82,.2); c.clipPath(q,True); 
    c.drawRect(sk.Rect.MakeLTRB(-w,-h,w,h),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-h*.44),(0,h*.2)],[hexc('7cc0ea').toColor(),hexc('fdebc4').toColor()]))); c.drawRect(sk.Rect.MakeLTRB(-w,h*.08,w,h*.2),fill('4f9fc4')); [c.drawLine(-w*.4+i*w*.13,h*(.11+.02*(i%3)),-w*.34+i*w*.13,h*(.11+.02*(i%3)),stroke('ffffff',w*.006,.8)) for i in range(7)]
    c.drawPath(spline([(-w*.6,h*.2),(-w*.2,h*.16),(w*.2,h*.19),(w*.6,h*.14),(w*.6,h*.6),(-w*.6,h*.6)],True),fill('f0d090')); 
    for x,y,r in((-.33,-.3,.05),(-.26,-.31,.065),(-.18,-.3,.045)): c.drawCircle(x*w,y*h,r*w,fill('ffffff',.9))
    c.save(); c.translate(w*.27,h*.17); lighthouse(c,t,1,w*.0044); c.restore()
    L=Light((-.6,-.8))
    for k,x,po,yw,em in(('a',-.13,'rest',14,'happy'),('b',.075,'rest',-14,'happy')):
        from sheet import defq as dq
        g=dq(1.7,pose=po,emo=em,yaw=yw); 
        if k=='a': g['handL']=[8,-34,10]
        else: g['handR']=[10,2,6]
        c.save(); c.translate(x*w,h*.40); z=w*.0042*_PH[k].look.h; c.scale(z,z); _PH[k].draw(c,g,L,pitch=.08,ol=2.2); c.restore()
    c.drawRect(sk.Rect.MakeLTRB(-w,-h,w,h),fill('ffd9a0',.16)); c.restore()
def photo_h(c,act=None,h=None,ang=0): c.save(); c.translate(6,-9); c.rotate(-6); photo(c,25); c.restore()
def clasp(c,t,sq=0.,gold=0.,la='d9822b'):
    """Papi's hand (left) closed on Léo's (right). sq 0..1 squeeze"""
    sk_=SKIN; k=1-.05*sq; oy=-2.2*sq; L=Light((-.5,-.8),shade=(.62,.62,.9)); I=Ink(c,L,1.5)
    a=limb([(92,44),(52,20),(27,7)],[13,11.5,9.5]); I.body(a,la,5); [c.drawLine(40+i*9,14+i*5.0,37+i*9,20+i*5.4,stroke(mix(la,INK,.25),1.1,.5)) for i in range(5)]
    I.body(limb([(29,8),(25,6)],[10.6,10.4]),'fbf1dc',3); pl2=limb([(20,4),(4,2)],[7.6,8.0]); I.body(pl2,sk_,3)
    for i in range(3): y=7+i*3.6; I.body(limb([(2,y-2),(-7,y+1),(-13,y-1)],[2.9,2.7,2.3]),sk_,1.4)
    c.save(); c.translate(0,oy); c.scale(k,k)
    a=limb([(-96,20),(-54,7),(-26,0)],[12.5,11,9]); I.body(a,'c9dcea',5); [c.drawPath(spline([(-90+i*13,10-i*2.6),(-86+i*13,18-i*2.8),(-88+i*13,26-i*3)],False),stroke('ffffff',1.6,.7)) for i in range(5)]
    I.body(limb([(-27,0),(-23,-1)],[10,9.8]),'b4cadd',3); I.body(limb([(-19,-1),(-2,-4)],[6.6,7.8]),sk_,3)
    for i in range(4):
        y=-9.5+i*4.3; cu=2.4*sq; f=limb([(0,y),(9.5,y-1.6-.4*cu),(15.5-cu*.6,y+3.2+cu)],[3.0,2.8,2.4]); I.body(f,sk_,1.5); c.drawPath(spline([(7.6,y-3.0),(8.6,y-1.2),(8.2,y+.6)],False),stroke(INK,.6,.5)); c.drawPath(spline([(-1,y-2),(.4,y),(-1,y+2)],False),stroke(INK,.6,.35))
    for v in((-14,-3,-6,-6),(-12,0,-4,0)): c.drawLine(*v,stroke(INK,.6,.3))
    c.restore(); th=limb([(16,-2),(9,-10.5),(0,-13.5+sq)],[3.6,3.2,2.7]); I.body(th,sk_,1.6)
    g=_val(gold,t)
    if g>.01:
        for r,al in((70,110),(34,190)): c.drawCircle(2,-2,r,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((2,-2),r,[sk.Color(255,206,96,int(al*g)),sk.Color(255,160,50,0)])))
def wclock(c,t,back_=1):
    c.drawCircle(0,0,30,fill(INK)); c.drawCircle(0,0,27.6,fill('d6452f')); c.drawCircle(0,0,23.5,fill('fffaf0')); c.save(); q=sk.Path(); q.addCircle(0,0,23.5); shd(c,q,3,4); c.restore()
    for i in range(12): a=i*math.pi/6; r=17.5 if i%3 else 15; c.drawLine(math.sin(a)*r,-math.cos(a)*r,math.sin(a)*21,-math.cos(a)*21,stroke(INK,2.2 if i%3==0 else 1.2))
    n=int(t); u=t-n; j=(back(clamp(u/.13),2.5)*(1-smooth((u-.45)/.2)) if back_ else n+back(clamp(u/.13),2.)); a=(j*6+42)*math.pi/180
    for an,l,w,k in((128*math.pi/180,12,3,INK),(330*math.pi/180,17,2.2,INK),(a,20,1.1,'d6452f')): c.drawLine(0,0,math.sin(an)*l,-math.cos(an)*l,stroke(k,w))
    c.drawCircle(0,0,2.4,fill(INK))
def dossier(c,act=None,h=None,ang=0): c.save(); c.translate(2,-6); c.rotate(-8); rr(c,-12,-15,24,30,1.2,'e8b24a',1.4); rr(c,-10,-13,20,26,.6,'fffaf0',.8); [c.drawLine(-7,-7+i*3.4,(6,3,7,2,5)[i],-7+i*3.4,stroke('8f93ad',1.1)) for i in range(5)]; c.save(); c.translate(6,-9.5); rr(c,-1,-3,2,6,.3,'d6452f',0); rr(c,-3,-1,6,2,.3,'d6452f',0); c.restore(); c.restore()
def fries(c,act=None,h=None,ang=0): [c.drawLine(x,-4,x*1.35+(i%2),-15-(i*7%5),stroke(INK,4)) for i,x in enumerate((-5,-3,-1,1,3,5))]; [c.drawLine(x,-4,x*1.35+(i%2),-15-(i*7%5),stroke('ffd257',2.4)) for i,x in enumerate((-5,-3,-1,1,3,5))]; ol(c,poly([(-7,-7),(7,-7),(5,6),(-5,6)]),'e2452f',1.3); c.drawLine(-3,-6,-2.2,5,stroke('ffffff',1.6)); c.drawLine(3,-6,2.2,5,stroke('ffffff',1.6))
def trumpet(c,act=None,h=None,ang=0):
    c.drawLine(-14,-4,12,-6,stroke(INK,5)); c.drawLine(-14,-4,12,-6,stroke('f0b83a',2.8)); ol(c,poly([(10,-8),(20,-14),(20,2),(10,-4)]),'f0b83a',1.4); [rr(c,-6+i*4,-12,2.4,6,.6,'fbe08a',.8) for i in range(3)]; c.drawPath(ov(-8,-6,6,2),stroke(INK,3.4)); c.drawPath(ov(-8,-6,6,2),stroke('f0b83a',1.6))
def tray(c,act=None,h=None,ang=0): c.save(); c.translate(8,-2); rr(c,-20,-2,40,4,1.5,'d6452f',1.5); c.translate(-6,-6); PR.bowl(c,16,'e2893a',act.q['t'] if act else 0); c.restore()
def pane(s,fn,x=960,y=540,k=9.,rot=0,sw=2.):
    """something shown big in our hands (screen space)"""
    def f(c,t): c.save(); c.translate(x,y+7*math.sin(t*1.1)); c.rotate(rot+sw*.5*math.sin(t*.8)); c.scale(k,k); fn(c,t); c.restore()
    s.prop(f,'screen'); return s
def twohands(c,w=26,h=22,sl='d9822b'):
    for sg in(-1,1):
        ar=limb([(sg*(w/2+22),h/2+34),(sg*(w/2+9),h/2+13)],[8.5,7.4]); ol(c,ar,sl,.7); shd(c,ar,2,1); cu=limb([(sg*(w/2+8.4),h/2+11.6),(sg*(w/2+7.2),h/2+9.4)],[7.7,7.6]); ol(c,cu,'fbf1dc',.7); p=limb([(sg*(w/2+5.6),h/2+7),(sg*(w/2+2.4),h/2+1.5)],[5.0,4.8]); ol(c,p,SKIN,.7); shd(c,p,1.4,1.); th=limb([(sg*(w/2+3),h/2+2.4),(sg*(w/2-1),h/2-2.6),(sg*(w/2-4),h/2-4.6)],[2.4,2.1,1.8]); ol(c,th,SKIN,.6); shd(c,th,.7,.6)
def fridge(c,t):
    rr(c,-60,-90,120,180,4,'dfeaf6',2); c.drawRect(sk.Rect.MakeLTRB(-54,-84,54,86),sk.Paint(Shader=sk.GradientShader.MakeRadial((0,-70),190,[hexc('fdfeff').toColor(),hexc('b8d0ea').toColor()])))
    for y in(-30,24,74): rr(c,-55,y,110,3.4,.6,'9fb8d6',.9)
    rr(c,-42,-58,20,28,3,'ffffff',1.4); rr(c,-42,-58,20,8,2,'4f9fc4',1); ol(c,ov(-12,-46,14,-30),'e8b24a',1.3); ol(c,poly([(26,-30),(44,-30),(35,-52)]),'ffd257',1.3); [ol(c,ov(x-7,10,x+7,24),k,1.2) for x,k in((-38,'d6452f'),(-24,'6fae4a'),(34,'e8863a'))]; rr(c,-34,48,30,26,3,'c98a4a',1.4); rr(c,8,56,36,18,2,'8fd0a0',1.3)
def silhouettes(s,n=22,y=1290,k=1.,seed=3,col='1a0f3a',hands=0,layer='front',sz=100):
    r=random.Random(seed); P_=[(i*PW/(n-1)+r.uniform(-30,30),r.uniform(.85,1.2),r.random()*6) for i in range(n)]
    def f(c,t):
        for row,(dy,al) in enumerate(((-70,.75),(0,1))):
            for x,z,w in P_:
                X=x+row*52; Y=y+dy+7*math.sin(t*2.2+w); R=sz*.44*z; c.drawCircle(X,Y-sz*.9*z,R,fill(col,al)); c.drawOval(sk.Rect.MakeLTRB(X-sz*.75*z,Y-sz*.5*z,X+sz*.75*z,Y+sz*1.6),fill(col,al))
                if hands and (int(w*10)%hands==0): a=.25*math.sin(t*2.2+w); c.drawLine(X+R,Y-sz*.3,X+R+80*a,Y-sz*2.0*z,stroke(col,sz*.17,al)); c.drawCircle(X+R+80*a,Y-sz*2.1*z,sz*.10,fill('ffeeb0')); c.drawCircle(X+R+80*a,Y-sz*2.1*z,sz*.3,fill('ffdf90',.35,blur=14))
    s.prop(f,layer); return s
def embers(s,a,t0,n=34,seed=5,r=1.1):
    """the light breaking up and falling as sparks"""
    R=random.Random(seed); T0=s.T(t0); E_=[(R.uniform(-1,1),R.uniform(-1.6,.2),R.uniform(-.25,.25),R.uniform(.5,1.6),R.uniform(3,9)) for _ in range(n)]
    def f(c,t):
        u=t-T0
        if u<0 or u>4: return
        x,y=a.point('head',t); p=a.root(t)[2]
        for ox,oy,vx,g,z in E_:
            A=max(0,1-u/(1.2+g)); X=x+(ox*r+vx*u)*p; Y=y+(oy*.7*r+.22*g*u*u+.05*u)*p; c.drawCircle(X,Y,z*(.6+.4*A),fill('ffd77a',A,blur=z*.4))
    s.prop(f,'front')
def mk(base,**k): d=dict(LOOKS[base].__dict__); d.update(k); return Look(**d)
def bread(c,act=None,h=None,ang=0): c.save(); c.rotate(20); p=limb([(0,14),(1,-6),(0,-30)],[4.4,5.4,4.2]); ol(c,p,'d9964a',1.4); shd(c,p,2,1); [c.drawLine(-3,-24+i*9,3,-20+i*9,stroke('f6d9a0',1.6)) for i in range(4)]; c.restore()
def pan_(c,act=None,h=None,ang=0): c.save(); c.translate(12,-4); rr(c,-14,-1.5,14,3.4,1.4,'4a4866',1.2); ol(c,ov(-2,-5,24,5),'5a5878',1.5); c.drawOval(sk.Rect.MakeLTRB(1,-3.2,21,3.2),fill('33304a')); c.drawOval(sk.Rect.MakeLTRB(5,-2.4,17,2),fill('fffaf0')); c.drawCircle(11,-.6,2.2,fill('ffc83a')); c.restore()
def barbell(s,g):
    def f(c,t):
        a,b=g.point('handR',t),g.point('handL',t); k=g.root(t)[2]/100; an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); c.save(); c.translate((a[0]+b[0])/2,(a[1]+b[1])/2); c.rotate(an); c.scale(k,k); c.drawLine(-92,0,92,0,stroke(INK,6)); c.drawLine(-92,0,92,0,stroke('c8d0dc',3.4))
        for sg in(-1,1):
            for x,h,col in((64,26,'d6452f'),(74,26,'d6452f'),(83,18,'3a6ab0')): rr(c,sg*x-4,-h,8,2*h,2.6,col,1.6); c.drawRect(sk.Rect.MakeXYWH(sg*x-2.4,-h+3,1.4,2*h-6),fill('ffffff',.35))
        c.restore()
    s.prop(f,'mid'); return f
def beam(x,y,k=1.):
    def f(c,t):
        for i in range(2):
            an=math.pi*i+.5*math.sin(t*.55)+math.pi*.98; L=2300; w=.05*max(.25,abs(math.cos(t*.55))); p=poly([(x,y),(x+math.cos(an-w)*L,y+math.sin(an-w)*L),(x+math.cos(an+w)*L,y+math.sin(an+w)*L)]); c.drawPath(p,sk.Paint(AntiAlias=True,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,16),BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((x,y),L*.8,[sk.Color(255,240,180,int(150*k)),sk.Color(255,220,130,0)])))
    return f
def flowgold(x,y,z):
    """light running from the left hand into the right one"""
    r=random.Random(8); P_=[(r.random(),r.uniform(-9,9),r.uniform(.8,2.4),r.uniform(.6,1.2)) for _ in range(70)]
    def f(c,t):
        c.save(); c.translate(x,y); c.scale(z,z); u0=smooth(t/2.6); gx=lerp(-60,46,u0); gy=lerp(8,14,u0)
        for R,a in((80,120),(38,210)): c.drawCircle(gx,gy,R,sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((gx,gy),R,[sk.Color(255,206,96,a),sk.Color(255,160,50,0)])))
        for ph,dy,s_,sp in P_:
            u=(t*.42*sp+ph)%1; X=lerp(-86,74,u); Y=lerp(14,30,u*u)-14*math.sin(u*math.pi)+dy; c.drawCircle(X,Y,s_*.8,fill('fff0a8',.9*math.sin(math.pi*u)*min(1,t),blur=.5))
        c.restore()
    return f
def chalk(c,act=None,h=None,ang=0): rr(c,-1.4,-9,2.8,11,1,'ffffff',1)
def tcake(c,t,lit):
    r=sk.Rect.MakeLTRB(-400,-6,400,120); c.drawRect(r,fill('8a4a2a')); c.drawRect(sk.Rect.MakeLTRB(-400,-6,400,3),fill('b5683a')); c.drawLine(-400,-6,400,-6,stroke(INK,1.3)); c.drawLine(-400,3,400,3,stroke(INK,.8)); cake(c,t,lit)
