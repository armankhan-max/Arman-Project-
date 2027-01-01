"""helpers of this film: the ankle band, the dollars, the planet, the new people"""
from _pp import *
import functools
LILY=Look(h=.70,head=27,hair='2c2748',hairhi='5d56a0',style='braid',outfit='hoodie',top='ff9ec2',inner='ffffff',pants='7a6fd0',shoe='ffd23f',sw=19.5,ww=14,fem=1,lash=1,band='ffc23d',arm=21,leg=42,torso=38)
SCREEN=sk.Rect.MakeWH(1920,1080)
def you(s,at=None,**k): d=dict(emo='bored',gl=1,bnd=1,bndl=.8,speaker='TUM'); d.update(k); return s.actor('tum',at,**d)
def zoe(s,at=None,**k): d=dict(emo='happy',speaker='ZOE'); d.update(k); return s.actor('sienna',at,**d)      # best friend, purple hair, phone
def tessa(s,at=None,**k): d=dict(emo='smug',speaker='TESSA'); d.update(k); return s.actor('chloe',at,**d)
def lily(s,at=None,**k): d=dict(cast=LILY,speaker='LILY',emo='warm'); d.update(k); return s.actor('lily',at,**d)
def flashb(a,t,d=.30): a.do(t-.03,dur=.05,bndf=1); a.do(t+.10,dur=d,bndf=0); return a
def rings(s,a,t,col='5dff9a',n=3,R=1.0,layer='mid',w=7):
    def f(c,T):
        for i in range(n):
            u=(T-t-i*.09)/.5
            if 0<u<1: x,y,p=bpx(a,'anR',(0,4,4))(T); c.drawOval(sk.Rect.MakeLTRB(x-p*R*u*.5,y-p*R*u*.36,x+p*R*u*.5,y+p*R*u*.36),stroke(col,w*(1-u)+1,.9*(1-u)))
    s.prop(f,layer,t,t+.8)
def beep(s,a,t,g=0,low=0,col=None,R=1.0,layer='mid'): flashb(a,t); rings(s,a,t,col or ('ff3b4e' if low else '5dff9a'),R=R,layer=layer); s.sfx(t,'beep_low' if low else 'beep',g)
def fee(s,a,t,val=1,d=.46,w=26,snd=-3,src='pel',off=(-7,2,12),hop=70,layer='mid',flash=1,g=1.):
    """a bill jumps out of her pocket and is eaten by the band. lands at t"""
    t=s.T(t); A=bpx(a,src,off); Z=bpx(a,'anR',(0,4,6)); sg=1 if int(t*10)%2 else -1
    def f(c,T):
        u=clamp((T-t+d)/d); x0,y0,p=A(T); x1,y1,_=Z(T); k=p/100; e=u*u*(3-2*u); x=lerp(x0,x1,e)+sg*34*k*math.sin(math.pi*u); y=lerp(y0,y1,u**1.7)-hop*k*math.sin(math.pi*min(1,u*1.25))*(1-u)*1.1; z=(back(clamp(u/.25)))*(1-.72*smooth((u-.72)/.28))
        c.save(); c.translate(x,y); c.rotate(sg*(20+300*u*(1-u))); c.scale(1,.45+.55*abs(math.cos(u*7))); PR.bill(c,val,w*k*z*g,bend=.6*math.sin(u*9),ink=max(1.2,1.1*k*g)); c.restore()
    s.prop(f,layer,t-d,t); 
    if flash: flashb(a,t,.2)
    if snd is not None: s.sfx(t-d,'crinkle%d'%(1+int(t*7)%4),snd-5); s.sfx(t,'coin_ding',snd-4)
    return a
def feewalk(s,a,t0,n,per,val=1,snd=-3,**k):
    for i in range(n): fee(s,a,t0+i*per,val,snd=snd,**k)
def feetcu(s,plate,x=1150,y=1130,ppm=1500,blur=8,name='tum',**k):
    """huge legs and shoes: actor in plate pixels"""
    s.plate(plate,blur=blur,fg=False); d=dict(emo='bored',bnd=1,bndl=.8,shadow=1); d.update(k) if name=='tum' else d.update({**k}); a=s.actor(name,px=(x,y),ppm=ppm,**d); 
    s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(a.px[0]-ppm*.32,a.px[1]-ppm*.03,a.px[0]+ppm*.32,a.px[1]+ppm*.09),fill('1c0f3c',.40,blur=ppm*.016)),'back'); return a
def bigbill(c,x,y,w,val=1,rot=0,sx=1,bend=.0,a=1): c.save(); c.translate(x,y); c.rotate(rot); c.scale(sx,1); PR.bill(c,val,w,bend=bend,ink=max(2,w*.008)); c.restore()
def beepico(c,x,y,t,col='5dff9a',s=1.):
    for i in(1,2,3): c.drawPath(arc(x,y,26*i*s,-55,55),stroke(col,9*s,.95*clamp(1-abs(((t*3)%4)-i)/1.6)))
def arc(x,y,r,a0,a1): p=sk.Path(); p.addArc(sk.Rect.MakeLTRB(x-r,y-r,x+r,y+r),a0,a1-a0); return p
def glow(c,x,y,r,col='fff0b0',a=.5): c.drawCircle(x,y,r,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,y),r,[fill(col,a).getColor(),fill(col,0).getColor()],[0,1])))
def counter(c,lv,t,F=0.,s=1.,n=24,blink=0,hot=None):
    """the band's window, huge: 24 lights, ten dollars each. origin = centre, about 900 x 420"""
    c.save(); c.scale(s,s); b=spline([(-1500,-300),(0,-235),(1500,-300),(1500,330),(0,395),(-1500,330)],True,.12); c.drawPath(b,stroke(INK,26))
    c.drawPath(b,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-900,-200),(900,260)],[fill(x).getColor() for x in('8f9bc0','eef3ff','b9c4de','ffffff','a3aecb','7f8ab4')],[0,.2,.42,.6,.8,1])))
    for yy,col,w in((-205,'ffffff',12),(300,'6a74a0',12)): c.drawPath(spline([(-1500,yy-52),(0,yy),(1500,yy-52)],False),stroke(col,w,.8))
    for k in range(9): c.drawPath(poly([(-1300+300*k,-190),(-1330+300*k,270)],False),stroke('ffffff',3,.22))
    R(c,-520,-150,1040,370,54,'5a648f',13); R(c,-484,-116,968,302,34,'17103a',9); full=lv*n; hot=hot or ('5dff9a' if lv>.45 else 'ffd23f' if lv>.21 else 'ff3b4e')
    for i in range(n):
        x=-416+(i%12)*75.6; y=-62+(i//12)*132; on=clamp(full-i); q=sk.Rect.MakeXYWH(x-25,y-26,50,100); c.drawRoundRect(q,13,13,fill('2d2462'))
        if blink and int(t*6)%2: c.drawRoundRect(q,13,13,fill('ff3b4e',.85)); continue
        if on>.02: glow(c,x,y+24,70,hot,.40+.35*F); c.drawRoundRect(q,13,13,fill(mix(hot,'ffffff',.15+.5*F),on)); c.drawRoundRect(sk.Rect.MakeXYWH(x-17,y-18,12,48),6,6,fill('ffffff',.55*on))
    c.drawPath(poly([(-440,-116),(-250,-116),(-400,186),(-484,186),(-484,20)]),fill('ffffff',.07))
    for x in(-650,650): c.drawCircle(x,30,44,stroke(INK,12)); c.drawCircle(x,30,44,fill('d5dcee')); c.drawPath(poly([(x-24,54),(x+24,6)],False),stroke(INK,11))
    c.restore()
LAND=[(-.45,-.35,.42,.30),(.35,-.15,.50,.34),(-.15,.42,.46,.26),(.62,.55,.26,.2),(-.72,.25,.2,.2)]
def globe(c,x,y,r,t,spin=30.):
    c.save(); c.translate(x,y); glow(c,0,0,r*1.45,'8fd8ff',.45); c.drawCircle(0,0,r,stroke(INK,16)); p=sk.Path(); p.addCircle(0,0,r); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawCircle(0,0,r,fill('4fb4ee')); c.drawCircle(-r*.25,-r*.3,r*.75,fill('7fd0ff',.55)); c.save(); c.rotate(spin*t)
    for i,(a,b,w,h) in enumerate(LAND): g=blobpath(20+i,r*w,14,.30,h/w*1.2); g.offset(a*r,b*r); c.drawPath(g,stroke(INK,7)); c.drawPath(g,fill('6cc45a')); g2=sk.Path(g); g2.offset(-7,-9); c.save(); c.clipPath(g,sk.ClipOp.kIntersect,True); c.drawPath(g2,fill('8ddb74')); c.restore()
    c.restore(); q=sk.Path(); q.addCircle(-r*.28,-r*.32,r*1.12); c.save(); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawCircle(0,0,r,fill('5a3fb0',.38)); c.restore(); c.restore()
def space(s): 
    s.color_bg('1b1550','4a2f9a'); s.P=np.array([[100,0,0,PW/2],[0,0,-100,PH],[0,0,0,1.]]); q=random.Random(5); S=[(q.uniform(0,1920),q.uniform(0,1080),q.uniform(1.5,5),q.uniform(0,6)) for _ in range(120)]
    s.prop(lambda c,t:[c.drawCircle(x,y,r,fill('ffffff',.45+.45*math.sin(t*3+p))) for x,y,r,p in S],'back')
def walkers(s,L,D,emo='happy',layer=None,sp=1.15,pose='rest'):
    """crowd that walks: (x0,y,dir,seed[,delay]) in metres"""
    o=[]
    for i,w in enumerate(L):
        x0,y,di,sd=w[:4]; a=s.actor(f'w{i}{s.name}',(x0,y,0),cast=crowd_look(sd),yaw=78*di,emo=[emo,'warm','neutral','grin'][i%4] if emo=='happy' else emo,speaker='NOBODY',pose=pose); a.walk(-.4,D+.5,(x0+di*sp*(D+.9),y,0)); o.append(a)
    return o
def vic(c,x,y,s=1.,op=0.):
    """medicine bottle, cross, no words; origin bottom centre"""
    c.save(); c.translate(x,y); c.scale(s,s); R(c,-9,-22,18,22,3,'ff9a3c',1.8); R(c,-9,-15,18,10,.6,'fffdf6',1.); R(c,-1.4,-14,2.8,8,.4,'e8443a',0); R(c,-4,-11.4,8,2.8,.4,'e8443a',0); R(c,-8,-29,16,8,2,'ffffff',1.8); [c.drawPath(poly([(k,-28),(k,-22.5)],False),stroke('b9c3e0',.9)) for k in(-4.5,-1.5,1.5,4.5)]; c.restore()
def bench_sit(s,a): return a
def glasswater(lv=lambda t:1.):
    def f(c,a=None,h=None,ang=0):
        c.scale(1.45,1.45); l=lv(a.q['t']) if a is not None else 1.; p=poly([(-5,-13),(5,-13),(4,3),(-4,3)]); c.drawPath(p,stroke(INK,2.2)); c.drawPath(p,fill('e6f6ff',.75)); w=lerp(3,-11,l); 
        if l>.03: c.drawPath(poly([(-4-.9*l,w),(4+.9*l,w),(4,3),(-4,3)]),fill('7fd0f7'))
        c.drawPath(poly([(-2.8,-10.5),(-2.2,0)],False),stroke('ffffff',1.2,.9))
    return f
def charger(c,a=None,h=None,ang=0):
    R(c,-5,-12,10,11,2.4,'ffffff',1.8); [R(c,x-.9,-17,1.8,5,.5,'c9d2e4',1.1) for x in(-2.4,2.4)]; q=spline([(0,-1),(1,6),(7,9),(6,17),(-3,19),(-6,27),(2,32)],False); c.drawPath(q,stroke(INK,3.6)); c.drawPath(q,stroke('ffffff',1.6)); R(c,-.6,31,5,6,1,'ffffff',1.4)
def emptywallet(c,op=1.): 
    p=poly([(-16,-10),(0,-7),(0,9),(-16,6)]); q=poly([(16,-10),(0,-7),(0,9),(16,6)])
    for z,col in((p,'a4623a'),(q,'8a4e2c')): c.drawPath(z,stroke(INK,2.6)); c.drawPath(z,fill(col))
    c.drawPath(poly([(-14.5,-6),(-1.4,-3.6)],False),stroke('e0a878',1.2)); c.drawPath(poly([(14.5,-6),(1.4,-3.6)],False),stroke('e0a878',1.2)); c.drawPath(poly([(-14,-8.6),(0,-6),(14,-8.6)],False),stroke('3a1f18',2.4))
def moth(c,t,s=1.):
    f=.25+.75*abs(math.sin(t*22)); c.save(); c.scale(s,s)
    for g in(-1,1): c.save(); c.scale(g*f,1); w=spline([(0,-1),(7,-8),(11,-3),(7,2),(8,7),(2,5)]); c.drawPath(w,stroke(INK,1.6)); c.drawPath(w,fill('d9cdb8')); c.drawCircle(6.4,-3,1.5,fill('8f7f6a')); c.restore()
    c.drawOval(sk.Rect.MakeLTRB(-1.5,-5,1.5,6),fill(INK)); [c.drawPath(spline([(0,-4),(g*2,-8),(g*4,-9)],False),stroke(INK,.8)) for g in(-1,1)]; c.restore()
def morning(s): s.plate_grade=dict(sat=1.02,tint=(1.16,1.06,1.0),bright=.035); s.light(tint=(1.02,.98,.98)); return s
def sunbeam(s,x0=1050,y0=250,a=.16): s.prop(lambda c,t:(lambda p:c.drawPath(p,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeLinear([(x0,y0),(x0-500,y0+900)],[fill('ffe2a8',a*(1+.1*math.sin(t*2))).getColor(),fill('ffe2a8',0).getColor()]))))(poly([(x0-120,y0),(x0+160,y0),(x0-150,y0+1000),(x0-1000,y0+1000)])),'front')
# ---------------------------------------------------------------- part 2
def coach(s,at=None,**k): d=dict(emo='neutral',speaker='COACH',look=(0,0)); d.update(k); return s.actor('coach',at,**d)
def whist(c,s_=1.):
    c.save(); c.scale(s_,s_); p=sk.Path(); p.addCircle(0,0,5); q=sk.Path(); q.addRect(sk.Rect.MakeLTRB(-1,-5,11,-.6)); [c.drawPath(k,stroke(INK,2.4)) for k in(p,q)]; [c.drawPath(k,fill('ffc23d')) for k in(p,q)]; c.drawCircle(0,.4,2.1,fill('8a5a1e')); c.drawCircle(-1.8,-2,1.1,fill('ffffff',.8)); c.restore()
WHI=lambda c,a=None,h=None,ang=0:whist(c,1.3)
def blast(s,f,t0,t1,R0=150,n=9,layer='mid'):
    """sound of the whistle: broken arcs that run outwards from f(t)=(x,y,ppm)"""
    def g(c,t):
        if not t0<t<t1: return
        x,y,p=f(t)
        for i in range(n):
            a=i*2*math.pi/n+.2; u=((t-t0)*2.6+i*.37)%1; r=p*(.22+.75*u); c.drawPath(limb([(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*(r+p*.20),y+math.sin(a)*(r+p*.20))],[2,11*(1-u)+2]),fill('ffffff',.95*(1-u)))
    s.prop(g,layer)
def bball(c,r=11.,rot=0.):
    c.save(); c.rotate(rot); c.drawCircle(0,0,r,stroke(INK,r*.24)); c.drawCircle(0,0,r,fill('f08a3c')); p=sk.Path(); p.addCircle(0,0,r); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawCircle(r*.45,r*.45,r*1.05,fill(INK,.13)); L=stroke('7a3a1e',r*.10)
    c.drawPath(poly([(-r,0),(r,0)],False),L); c.drawPath(poly([(0,-r),(0,r)],False),L); [c.drawPath(spline([(g*r*.95,-r),(g*r*.42,0),(g*r*.95,r)],False),L) for g in(-1,1)]; c.drawCircle(-r*.38,-r*.42,r*.17,fill('ffffff',.55)); c.restore(); c.restore()
def dribble(s,X,Y,H,hz,ph,stop=None,layer='mid',snd=-12):
    """a basketball that bounces at (X,Y); after stop it drops, bounces lower and dies"""
    def z(t):
        u=(t*hz+ph)%1; return .12+H*4*u*(1-u)
    def f(c,t):
        if stop is None or t<stop: zz=z(t)
        else:
            u=t-stop; h=z(stop); T0=math.sqrt(2*max(.02,h-.12)/9.8); 
            if u<T0: zz=h-4.9*u*u
            else:
                u-=T0; v=.52*9.8*T0; zz=.12
                for _ in range(5):
                    d=2*v/9.8
                    if u<d: zz=.12+v*u-4.9*u*u; break
                    u-=d; v*=.5
        x,y,p=pk(s,X,Y,zz); x0,y0,_=pk(s,X,Y,0); k=clamp(1-(zz-.1)*.7); c.drawOval(sk.Rect.MakeLTRB(x0-p*.15*k,y0-p*.035,x0+p*.15*k,y0+p*.04),fill('1c0f3c',.38*k)); c.save(); c.translate(x,y); bball(c,p*.125,t*90); c.restore()
    s.prop(f,layer)
    if snd is not None:
        n=int((stop or s.dur)*hz+ph)+1; [s.sfx((i-ph)/hz,'thump',snd) for i in range(1,n+1) if 0<=(i-ph)/hz<(stop or s.dur)]
    return z
STEPZ=((7.92,.30),(8.54,.66),(9.16,1.02),(9.78,1.38))
def stands(s,rows=((7,0),(8,1),(9,2),(9,3)),emo='curious',pose=('rest','clasp','crossed','hips'),X0=0.,seed=1,xs=(-5.6,4.4),skip=(),layer='back',yaw=None,hop=.004):
    """classmates on the bleachers (drawn once each, cheap). skip=(x0,x1) keeps a hole free"""
    q=random.Random(seed); L=[]
    for n,r in rows:
        Y,Z=STEPZ[r]
        for i in range(n):
            X=lerp(xs[0],xs[1],(i+.5)/n)+q.uniform(-.16,.16); sd=q.randrange(1,60)
            if not any(a<X<b for a,b in skip): L.append((Y,X,Z,sd,q.random()))
    L.sort(reverse=True)
    def f(c,t):
        for Y,X,Z,sd,ph in L:
            x,y,p=pk(s,X,Y,Z); x0=X0(t) if callable(X0) else X0; yw=yaw if yaw is not None else round(clamp((x0-X)*14,-55,55)/11)*11
            e=emo if isinstance(emo,str) else emo[sd%len(emo)]; person(c,x,y,p,sd,pose if isinstance(pose,str) else pose[sd%len(pose)],e,yaw=yw,hop=hop*(1+math.sin(t*1.7+sd)) if hop<.03 else hop*abs(math.sin((t*2.2+ph)*math.pi)))
    s.prop(f,layer); return L
def yc(s,plate='gym_bl',x=1150,y=1960,ppm=980,blur=8,z0=1.14,z1=1.26,cy=.50,**k):
    """her close-up"""
    d=dict(yaw=0,emo='worried',look=(0,0),gl=1,speaker='TUM'); d.update(k); return cu(s,plate,'tum',x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d)
def cc(s,plate='gym_rev',x=1150,y=1890,ppm=900,blur=7,z0=1.10,z1=1.22,cy=.47,**k):
    d=dict(yaw=-14,emo='angry',look=(-.2,0),speaker='COACH'); d.update(k); return cu(s,plate,'coach',x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d)
def tc(s,plate='gym_bl',x=1150,y=1980,ppm=960,blur=8,z0=1.14,z1=1.26,cy=.48,**k):
    d=dict(yaw=-16,emo='smug',look=(-.3,0),speaker='TESSA'); d.update(k); return cu(s,plate,'chloe',x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d)
def zc(s,plate='gym_bl',x=1150,y=1960,ppm=980,blur=8,z0=1.14,z1=1.26,cy=.50,**k):
    d=dict(yaw=14,emo='worried',look=(.3,-.3),speaker='ZOE'); d.update(k); return cu(s,plate,'sienna',x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d)
def car(c,col,s_=1.,roll=0.,bow=1):
    """side view, facing right, origin = middle of the wheels on the road, about 300 wide"""
    c.save(); c.scale(s_,s_); b=spline([(-150,-28),(-146,-62),(-96,-72),(-62,-116),(34,-118),(78,-74),(138,-62),(152,-34),(146,-18),(-146,-18)],True,.13); c.drawPath(b,stroke(INK,13)); c.drawPath(b,fill(col)); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-200,-36,200,0),fill(INK,.16)); c.drawPath(spline([(-140,-58),(-90,-66),(80,-66),(140,-56)],False),stroke('ffffff',5,.75)); c.restore()
    for q in(poly([(-84,-74),(-54,-107),(-14,-108),(-14,-74)]),poly([(-4,-74),(-4,-108),(30,-109),(62,-74)])): c.drawPath(q,stroke(INK,6)); c.drawPath(q,fill('bfe6ff')); 
    c.drawPath(poly([(-64,-78),(-44,-104)],False),stroke('ffffff',5,.8)); c.drawPath(poly([(16,-78),(6,-104)],False),stroke('ffffff',5,.8)); R(c,136,-52,14,13,5,'fff2a8',4); R(c,-152,-54,12,13,5,'ff5a5a',4); R(c,-36,-66,20,5,2,mix(col,INK,.35),0)
    for x in(-88,88): c.drawCircle(x,-16,31,fill(INK)); c.drawCircle(x,-16,17,fill('dfe6f4')); [c.drawPath(poly([(x,-16),(x+16*math.cos(roll+i*1.2566),-16+16*math.sin(roll+i*1.2566))],False),stroke('8b95b6',5)) for i in range(5)]; c.drawCircle(x,-16,5,fill(INK))
    if bow: 
        for g in(-1,1): w=spline([(-14,-122),(-14+g*34,-146),(-14+g*38,-116)]); c.drawPath(w,stroke(INK,6)); c.drawPath(w,fill('ff4f78'))
        c.drawCircle(-14,-123,10,fill(INK)); c.drawCircle(-14,-123,7,fill('ff86a4'))
    c.restore()
def carkey(c,a=None,h=None,ang=0,col='ff4a5a',n=3,t=0.):
    for i in range(n):
        c.save(); c.rotate(-26+26*i+10*math.sin(t*9+i)); c.drawPath(poly([(0,2),(0,9)],False),stroke(INK,2.4)); R(c,-3.6,8,7.2,9,2.4,('ff4a5a','4f86d8','ffc23d')[i%3],1.7); R(c,-1.2,17,2.4,8,.6,'d7deee',1.4); c.drawCircle(0,11.5,1.3,fill('ffffff',.9)); c.restore()
    c.drawCircle(0,1,4.4,stroke(INK,3.6)); c.drawCircle(0,1,4.4,stroke('e8edf8',1.6))
def shoeprint(c,k=1.,col='7dffb0',a=1.):
    """one glowing footprint, drawn on the floor in cm, toes up"""
    c.save(); c.scale(k,k); s1=spline([(-5,-3),(-6,-12),(0,-18),(6,-12),(5,-3),(0,0)]); s2=spline([(-4,3),(4,3),(4.6,10),(0,13),(-4.6,10)])
    for q in(s1,s2): c.drawPath(q,sk.Paint(AntiAlias=True,Color=fill(col,.55*a).getColor(),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,3.))); c.drawPath(q,fill(col,.95*a)); c.drawPath(q,stroke('ffffff',.9,.9*a))
    c.restore()
def heat(s,t0,t1,a=.5,col='ff2a3c'):
    """red climbs from the bottom of the picture"""
    def f(c,t):
        u=smooth((t-t0)/(t1-t0))
        if u<=0: return
        y=1080-1150*u; P_=[(0,1100)]+[(x,y+26*math.sin(x*.009+t*5)+16*math.sin(x*.021-t*7)) for x in range(-40,1981,60)]+[(1960,1100)]; c.drawPath(poly(P_),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kMultiply,Shader=sk.GradientShader.MakeLinear([(0,y),(0,1080)],[fill(mix(col,'ffffff',.45),1).getColor(),fill(mix(col,'ffffff',1-a*1.5 if a<.6 else .1),1).getColor()])))
    s.prop(f,'screen')
def vign(s,a=.6,col='14083c',t1=.6,cx=.5,cy=.46,r=1150): s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((1920*cx,1080*cy),r,[fill(col,0).getColor(),fill(col,a*smooth(t/t1)).getColor()],[.35,1]))),'screen')
def rainday(s,n=170,ground=0.,a=.6): s.plate_grade=dict(sat=.62,tint=(.70,.80,1.02),bright=-.03); s.light(tint=(.86,.92,1.06),rim=(.75,.88,1)); s.cx0=ground; rainy(s,n,a,ground=ground); return s
def phoneview(c,t,lv,F=0.):
    """her phone: a ring that empties and the lights of the band; origin = centre, about 460 x 860"""
    R(c,-250,-450,500,900,64,'2b2440',14); R(c,-222,-418,444,836,40,'251a5c',4); R(c,-60,-404,120,26,13,'120c30',0)
    c.save(); p=sk.Path(); p.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-222,-418,222,418),40,40)); c.clipPath(p,sk.ClipOp.kIntersect,True); glow(c,0,-110,300,'ff9a3c',.35+.3*F)
    c.drawCircle(0,-110,140,stroke('3b2f7c',34)); c.drawPath(arc(0,-110,140,-90,360*lv),stroke('ffb52e',34)); c.save(); c.translate(-26,-104); c.scale(4.2,4.2); c.rotate(-8); shoeprint(c,1.,'ffd98a'); c.restore(); c.save(); c.translate(40,-120); c.scale(4.2,4.2); c.rotate(8); shoeprint(c,1.,'ffd98a'); c.restore()
    for i in range(24): x=-176+(i%12)*32; y=150+(i//12)*62; on=clamp(lv*24-i); R(c,x-11,y-20,22,46,7,mix('3b2f7c','ffb52e',on),0)
    for i,w in enumerate((250,170)): R(c,-w/2,300+i*36,w,16,8,'5a4fa0',0)
    c.drawPath(poly([(-222,-418),(-60,-418),(-222,60)]),fill('ffffff',.07)); c.restore()
def gfx_bill_leaf(c,x,y,w,a): c.save(); c.translate(x,y); c.rotate(a); PR.bill(c,1,w,bend=.4,ink=max(1.4,w*.03)); c.restore()
_CR=random.Random(9); CROWD=[]
for r_ in range(9):
    n_=10+r_
    for i_ in range(n_): CROWD.append((((i_-(n_-1)/2)*.50+(.25 if r_%2 else 0)+_CR.uniform(-.05,.05)),1.9+r_*.52+_CR.uniform(-.06,.06),_CR.randrange(1,60),_CR.choice(('cheer','cheer','up','wave','rest','upR')),_CR.choice(('happy','laugh','grin','wow')),_CR.uniform(-22,22),_CR.random()))
CROWD=[q for q in CROWD if not(abs(q[0])<.62 and q[1]<2.75)]
def crowd(s,when_,layer='mid',front=False,hop=1.,emo=None,pose=None,gone=None,ymin=0,dy=0.):
    """the hundred of you; when_(x,y,ph) → time she pops in; gone(x,y,ph) → time she pops like a bubble"""
    L_=sorted(CROWD,key=lambda q:-q[1])
    def f(c,t):
        for x,y,sd,ps,em,yw,ph in L_:
            if (y<1.80)!=front or y<ymin: continue
            k=when_(x,y,ph)
            if t<k: continue
            y+=dy; g_=gone(x,y-dy,ph) if gone else 1e9; X,Y,p=pk(s,x,y,0)
            if t>g_:
                v=(t-g_)/.30
                if v<1: [c.drawCircle(X+math.cos(a*1.05+ph*6)*p*(.1+.45*v),Y-p*.7+math.sin(a*1.05+ph*6)*p*(.2+.55*v),p*.05*(1-v),fill(('ffe27a','ffffff','8fe0ff')[a%3],.95*(1-v))) for a in range(6)]; c.drawOval(sk.Rect.MakeLTRB(X-p*(.2+.25*v),Y-p*(1.0+.35*v),X+p*(.2+.25*v),Y-p*(.4-.35*v)),stroke('ffffff',7*(1-v)+1,.7*(1-v)))
                continue
            u=clamp((t-k)/.28); h=.10*abs(math.sin((t*2.1+ph)*math.pi))*hop+(1-u)**2*.9; c.save(); c.translate(X,Y); g=back(u,1.7); c.scale(max(.05,g),max(.05,g)); c.translate(-X,-Y); person(c,X,Y,p,sd,pose or ps,emo or em,round(yw/11)*11,h); c.restore()
    s.prop(f,layer)
def line(s,Y=5.9,x0=-8,x1=8,w=.09,col='ffffff'): s.prop(lambda c,t:c.drawPath(poly([pk(s,x0,Y-w/2)[:2],pk(s,x1,Y-w/2)[:2],pk(s,x1,Y+w/2)[:2],pk(s,x0,Y+w/2)[:2]]),fill(col,.95)),'back')
def tearp(a,g,t0,sp=.9,n=9,big=1.):
    """a tear that wells up, runs down and falls"""
    def f(c,t):
        u=t-t0
        if u<0: return
        x,y,p=bpx(a,'head',(g*9.6,-3.5,21))(t); w=back(clamp(u/.35)); d=smooth(clamp((u-.45)/sp)); r=p*.022*big*w; yy=y+p*.24*d
        if d>0 and d<1.: c.drawPath(limb([(x,y),(x+g*p*.01,yy)],[2,r*1.2]),fill('bfe9ff',.55))
        if d<1: q=spline([(x+g*p*.01*d,yy-r*1.9),(x+g*p*.01*d+r,yy),(x+g*p*.01*d,yy+r),(x+g*p*.01*d-r,yy)],True,.18); c.drawPath(q,stroke(INK,4)); c.drawPath(q,fill('9fdcff')); c.drawCircle(x-r*.3,yy-r*.2,r*.28,fill('ffffff',.95))
    [s_.prop(f,'mid') for s_ in (a.s if hasattr(a,'s') else a.shot,)] if (hasattr(a,'s') or hasattr(a,'shot')) else None; return f
RAINGR=dict(sat=.62,tint=(.70,.80,1.02),bright=-.03)
def rainset(s,plate,cx=0.,n=170,a=.6,blur=0,**k):
    s.plate(plate,blur=blur,grade=RAINGR,**k); s.light(tint=(.84,.90,1.05),shade=(.72,.76,.98),rim=(.75,.88,1)); s.cx0=cx; rainy(s,n,a,ground=cx); return s
# ---------------------------------------------------------------- part 3: Elm street
RXM=Look(h=1.06,hair='c9cfe0',hairhi='eef1fa',style='swoop',outfit='jacket',top='ffffff',inner='7fd0b4',sleeve='ffffff',pants='3a3f78',shoe='2b2440',sw=21,ww=16,arm=24,stache=1,old=1)
RED='ff3b4e'; GRN='5dff9a'; MUD='9a8f86'
def me(s,at=None,**k): d=dict(emo='determined',bndl=.17,wet=.6); d.update(k); a=you(s,at,**d); mq(a); return a
def li(s,at=None,**k): d=dict(emo='worried',wet=.5); d.update(k); a=lily(s,at,**d); mq(a); return a
def zo(s,at=None,**k): d=dict(emo='worried',wet=.6); d.update(k); a=zoe(s,at,**d); return a
def te(s,at=None,**k): d=dict(emo='worried',wet=.6); d.update(k); a=tessa(s,at,**d); mq(a); return a
def rain3(s,n=150,a=.5,cx=0.,cy=None,rings_=46,wind=-.16,seed=4,w=5.2,d=2.4,far=1):
    """rain on the ready wet plates; rings on the road round (cx,cy)"""
    q=random.Random(seed); D_=[(q.uniform(-200,2200),q.uniform(0,1),q.uniform(.7,1.3)) for _ in range(n)]; F_=[(q.uniform(-100,2404),q.uniform(0,1),q.uniform(.8,1.2)) for _ in range(int(n*.8)*far)]; G=[(q.uniform(-w,w),q.uniform(-d,d),q.uniform(0,1),q.uniform(.7,1.3)) for _ in range(rings_)]
    s.prop(lambda c,t:[c.drawPath(poly([(x+wind*y,y),(x+wind*(y+34*k),y+34*k)],False),stroke('dbe8ff',1.8,a*.5)) for x,ph,k in F_ for y in(((t*1.35*k+ph)%1)*1420-60,)],'back')
    s.prop(lambda c,t:[c.drawPath(poly([(x+wind*y,y),(x+wind*(y+66*k),y+66*k)],False),stroke('eef5ff',2.8*k,a*k*.85)) for x,ph,k in D_ for y in(((t*1.9*k+ph)%1)*1300-120,)],'screen')
    if cy is None: return s
    def g(c,t):
        for X,Y,ph,k in G:
            v=t*1.7*k+ph; u=v%1; j=int(v); X2=cx+X+((j*37)%11-5)*.13; Y2=cy+Y+((j*23)%7-3)*.08; x,y,p=pk(s,X2,Y2,.0)
            if not(-60<x<2364 and 0<y<1400): continue
            r=p*.06*u; c.drawOval(sk.Rect.MakeXYWH(x-r,y-r*.3,2*r,.6*r),stroke('ffffff',2,.75*(1-u)))
            if u<.35: [c.drawCircle(x+e*p*.09*u,y-p*.20*(u/.35)*(1-u/.35),2.2,fill('ffffff',.8)) for e in(-1,1)]
    s.prop(g,'back'); return s
def elm(s,cam_,n=150,a=.5,blur=0,cx=0.,cy=None,**k): s.plate('elm_'+cam_,blur=blur,fg=False); s.cx0=cx; rain3(s,n,a,cx,cy,**k); return s
def ycu(s,plate='elm_run',x=PW/2,y=1960,ppm=980,blur=9,z0=1.14,z1=1.28,cy=.50,rn=130,**k):
    d=dict(yaw=0,emo='determined',look=(0,0),gl=1,speaker='TUM',wet=.6,bnd=1,bndl=.17); d.update(k); y_=cu(s,plate,'tum',x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d); mq(y_); (rain3(s,rn,.5) if rn else None); return y_
def pcu(s,who,plate='elm_rev',x=PW/2,y=1960,ppm=980,blur=9,z0=1.14,z1=1.28,cy=.50,rn=130,**k):
    """close-up of zoe / tessa / lily on the wet street"""
    nm,sp=dict(zoe=('sienna','ZOE'),tessa=('chloe','TESSA'),lily=('lily','LILY'))[who]; d=dict(yaw=0,emo='worried',look=(0,0),speaker=sp,wet=.6); (d.update(cast=LILY) if who=='lily' else None); d.update(k); a=cu(s,plate,nm,x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d); (rain3(s,rn,.5) if rn else None); (mq(a) if who!='zoe' else None); return a
def van(c,k=1.,roll=0.,lean=0.,lit=1.,col='f7f5ee',col2='3fa9a0'):
    """delivery van seen from the side, nose to the LEFT, cm, origin = road under its middle; 480 long, 225 high"""
    c.save(); c.scale(k,k); c.save(); c.rotate(lean)
    b=spline([(-236,-36),(-240,-84),(-222,-112),(-176,-122),(-128,-202),(-104,-220),(206,-224),(232,-206),(238,-60),(232,-34)],True,.10); c.drawPath(b,stroke(INK,12)); c.drawPath(b,fill(col)); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-260,-96,260,-70),fill(col2)); c.drawRect(sk.Rect.MakeLTRB(-260,-62,260,-20),fill('8b93b4')); c.drawRect(sk.Rect.MakeLTRB(-260,-240,260,-212),fill('ffffff',.8)); c.drawRect(sk.Rect.MakeLTRB(190,-240,260,0),fill(INK,.12)); c.restore()
    w=poly([(-166,-122),(-122,-194),(-66,-196),(-66,-122)]); c.drawPath(w,stroke(INK,8)); c.drawPath(w,fill('9fc6ea')); c.drawPath(poly([(-140,-130),(-106,-186)],False),stroke('ffffff',7,.7)); c.drawPath(poly([(-52,-208),(-52,-40)],False),stroke(INK,4,.6)); c.drawPath(poly([(-178,-60),(-178,-118)],False),stroke(INK,4,.5)); R(c,-84,-106,20,7,3,'5a648f',3)
    c.save(); c.translate(84,-146); R(c,-38,-30,76,62,8,'e0a860',6); R(c,-9,-30,18,62,0,'f7d79a',0); c.drawPath(poly([(-38,-8),(38,-8)],False),stroke(INK,3,.5)); c.restore()
    R(c,-243,-104,20,30,8,'fff6c4' if lit else 'd7deee',6); R(c,228,-112,12,38,5,'ff5a5a',5); R(c,-250,-46,40,18,8,'5a648f',6); R(c,216,-46,30,18,8,'5a648f',6); c.restore()
    for x in(-150,146):
        c.drawPath(sk.Path().addArc(sk.Rect.MakeLTRB(x-50,-84,x+50,16),180,180) if False else arc(x,-34,48,180,180),stroke(INK,13)); c.drawCircle(x,-34,39,fill(INK)); c.drawCircle(x,-34,22,fill('dfe6f4')); [c.drawPath(poly([(x,-34),(x+20*math.cos(roll+i*1.2566),-34+20*math.sin(roll+i*1.2566))],False),stroke('8b95b6',6)) for i in range(5)]; c.drawCircle(x,-34,6,fill(INK))
    c.restore()
def vanf(c,k=1.,tilt=0.,lit=1.,t=0.,wip=1):
    """the van from the front, cm, origin = road, 204 wide 228 high"""
    c.save(); c.scale(k,k); c.save(); c.rotate(tilt); [R(c,x-20,-46,40,48,8,INK,2) for x in(-78,78)]
    b=spline([(-100,-30),(-104,-110),(-92,-200),(-70,-224),(70,-224),(92,-200),(104,-110),(100,-30)],True,.10); c.drawPath(b,stroke(INK,12)); c.drawPath(b,fill('f7f5ee')); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-120,-98,120,-84),fill('3fa9a0')); c.drawRect(sk.Rect.MakeLTRB(-120,-48,120,0),fill('5a648f')); c.drawRect(sk.Rect.MakeLTRB(56,-240,120,0),fill(INK,.10)); c.restore()
    w=poly([(-86,-116),(-72,-198),(72,-198),(86,-116)]); c.drawPath(w,stroke(INK,8)); c.drawPath(w,fill('6f8fc0')); c.drawPath(poly([(-60,-126),(-40,-188)],False),stroke('ffffff',8,.55)); c.drawPath(poly([(-40,-126),(-24,-180)],False),stroke('ffffff',4,.45))
    if wip:
        a=math.radians(-90+46*math.sin(t*9)); [c.drawPath(poly([(x,-116),(x+58*math.cos(a),-116+58*math.sin(a))],False),stroke(INK,5)) for x in(-34,30)]
    [c.drawPath(poly([(-34,y),(34,y)],False),stroke('8b95b6',5)) for y in(-74,-64,-54)]; [R(c,x-15,-150,18,30,5,'3a3f63',5) for x in(-116,114)]
    for x in(-70,70): c.drawCircle(x,-72,21,stroke(INK,9)); c.drawCircle(x,-72,21,fill('fffbe0' if lit else 'd7deee'))
    c.restore(); c.restore()
def beams(c,x,y,p,a=1.,spread=1.):
    """glow of both headlights at a front view whose origin is (x,y) with p px per cm"""
    for g in(-70,70): glow(c,x+g*p,y-72*p,150*p*spread,'fff3b8',.85*a); glow(c,x+g*p,y-72*p,420*p*spread,'ffe9a0',.38*a); [c.drawPath(poly([(x+g*p,y-72*p),(x+g*p+math.cos(q_)*420*p*spread,y-72*p+math.sin(q_)*420*p*spread),(x+g*p+math.cos(q_+.10)*420*p*spread,y-72*p+math.sin(q_+.10)*420*p*spread)]),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x+g*p,y-72*p),420*p*spread,[skc('fff3b8',.28*a),skc('fff3b8',0)]))) for q_ in(.15,.9,1.7,2.5,3.3,4.1,4.9,5.7)]
def rxbag(c,s=1.,open_=0.,rot=0.):
    """small white pharmacy bag, folded top, green cross; origin = its middle, about 18 wide 24 high"""
    c.save(); c.scale(s,s); c.rotate(rot); b=poly([(-8.6,-9),(8.6,-9.6),(9.4,12),(-9.0,12.4)]); c.drawPath(b,stroke(INK,2.6)); c.drawPath(b,fill('ffffff')); c.drawPath(poly([(5.0,-9.4),(8.6,-9.6),(9.4,12),(5.6,12.2)]),fill('b9c3e0',.7)); f=poly([(-8.8,-13.5),(8.6,-14),(8.8,-7.6),(-8.7,-7.2)]); c.drawPath(f,stroke(INK,2.4)); c.drawPath(f,fill('eef1fa')); c.drawPath(poly([(-8.4,-10.6),(8.4,-11)],False),stroke('b9c3e0',1.1)); R(c,-1.8,-5,3.6,11,.7,'35b58a',0); R(c,-5.5,-1.3,11,3.6,.7,'35b58a',0); c.drawPath(poly([(-6.6,8.6),(-3,9.4),(0,8.4)],False),stroke('c4cce6',1.)); c.restore()
RXB=lambda s=1.,rot=0:(lambda c,a=None,h=None,ang=0:(c.translate(0,4),rxbag(c,s,0,rot)))
def crumple(c,val,w,seed=1,k=1.,ink=None):
    """a bill that was in a wet pocket: bent, creased"""
    PR.bill(c,val,w,bend=.5*k,ink=ink or max(1.6,w*.010)); q=random.Random(seed); [c.drawPath(poly([(x,-w*.19),(x+q.uniform(-.06,.06)*w,-w*.02),(x+q.uniform(-.05,.05)*w,w*.19)],False),stroke('3f6a4a',max(1,w*.008),.55*k)) for x in(-w*.30,-w*.11,w*.08,w*.27)]
def clampd(c,k,t=0.,lit=1.,op=0.,s=1.):
    """the band's magnetic lock over one ankle, cm, origin = ground under the ankle; k 0 open..1 shut; steel jaws, base plate, bolts"""
    c.save(); c.scale(s,s); e=sk.Rect.MakeLTRB(-23,-3,23,8); c.drawOval(e,stroke(INK,3.2)); c.drawOval(e,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(-23,0),(23,4)],[skc(x) for x in('8f9bc0','eef3ff','a3aecb','e6ecfa','7f8ab4')],[0,.25,.5,.75,1])))
    for x,y in((-17,2.4),(17,2.4),(-7,6),(7,6)): z=2.6*(1-k); c.drawOval(sk.Rect.MakeLTRB(x-2.7,y-1.7-z,x+2.7,y+1.7-z),stroke(INK,1.8)); c.drawOval(sk.Rect.MakeLTRB(x-2.7,y-1.7-z,x+2.7,y+1.7-z),fill('5a648f'))
    for g in(-1,1):
        c.save(); c.translate(g*17,1); c.rotate(g*(52*(1-k)+op)); j=spline([(-3*g,2),(-1*g,-9),(-6*g,-17),(-14.4*g,-19),(-14.4*g,-13.4),(-9*g,-12),(-7*g,-7),(-8*g,2)],True,.12); c.drawPath(j,stroke(INK,3.2)); c.drawPath(j,fill('c9d2e6')); c.drawPath(spline([(-3*g,-1),(-3*g,-9),(-8*g,-15)],False),stroke('ffffff',1.6,.9)); c.restore()
    r_=RED if lit else '5dff9a'; f=.55+.45*math.sin(t*9); c.drawCircle(0,3.0,2.5,stroke(INK,2)); c.drawCircle(0,3.0,2.5,fill(mix(r_,'ffffff',.3*f))); glow(c,0,3.0,16,r_,.55*f); c.restore()
def lockon(s,a,foot='R',t0=-9,topen=1e9,layer='mid',sc=1.,off=(0,-5,3),lit=1,flat=1.):
    """lock glued to a foot, shuts at t0, opens at topen"""
    def f(c,t):
        x,y,p=bpx(a,'an'+foot,off)(t)
        if t<t0-.16: return
        k=back(clamp((t-t0+.16)/.16),1.2) if t<topen else 1-back(clamp((t-topen)/.22),1.3); c.save(); c.translate(x,y+p*.05); c.rotate(a.tr['rot'].at(t)*.0); c.scale(1,flat); clampd(c,k,t,lit if t<topen else 0,0,p/100*sc); c.restore()
    s.prop(f,layer)
def arcs(s,fn,t0,t1,r=1.,n=7,col='ffd0d8',layer='mid'):
    """crackling magnetic sparks round fn(t)=(x,y,ppm)"""
    def f(c,t):
        if not t0<t<t1: return
        x,y,p=fn(t); q=random.Random(int(t*20))
        for i in range(n):
            a=i*2*math.pi/n+q.uniform(-.3,.3); P_=[(x+math.cos(a)*p*.16*r,y+math.sin(a)*p*.09*r)]
            for j in range(4): P_.append((P_[-1][0]+math.cos(a+q.uniform(-1,1))*p*.10*r,P_[-1][1]+math.sin(a+q.uniform(-1,1))*p*.07*r))
            c.drawPath(poly(P_,False),stroke(RED,11,.55)); c.drawPath(poly(P_,False),stroke(col,4.5))
    s.prop(f,layer)
def cnt(s,plate,lit0,lit1=None,k=0.,hot='ff5a5a',blink=0,z0=1.0,z1=1.14,sc=.9,blur=12,rn=70,ticks=None,y=590,drops=1):
    """the counter fills the picture: lit lights of 24, falls or climbs at k"""
    s.plate(plate,blur=blur,fg=False); D=s.dur
    def lv(t): return (lit0 if lit1 is None or t<k else lit1)/24
    def g(c,t): c.save(); c.translate(960,y); z=1.1+.05*max(0,1-abs(t-k)/.14)*(lit1 is not None); c.scale(z,z); counter(c,lv(t),t,max(0,1-abs(t-k)/.25)*(lit1 is not None),sc,hot=hot,blink=blink); c.restore()
    s.prop(g,'screen'); q=random.Random(3); DR=[(q.uniform(60,1860),q.uniform(420,900),q.uniform(9,24),q.uniform(0,6)) for _ in range(26*drops)]
    s.prop(lambda c,t:[(c.drawCircle(x,yy+((t*26*(r_-8)/10+ph*30)%90 if r_>18 else 0),r_*.7,fill('cfe2ff',.55)),c.drawCircle(x-r_*.2,yy-r_*.25+((t*26*(r_-8)/10+ph*30)%90 if r_>18 else 0),r_*.2,fill('ffffff',.95))) for x,yy,r_,ph in DR],'screen'); (rain3(s,rn,.45,far=0) if rn else None); s.cam(0,.5,.5,z0); s.cam(.02,.5,.5,z1,dur=D,ease='lin'); return s
def prints(s,P_,t0,per,col='7dffb0',k=1.25,layer='back',dim=None,big=1.):
    """glowing footprints appear on the ground at (X,Y,rot) one after another"""
    for i,(X,Y,r_) in enumerate(P_): decal(s,X,Y,lambda c,t,i=i:(lambda u:(c.save(),c.scale(back(u)*k*big,back(u)*k*big),shoeprint(c,1.,dim if dim and i>=dim[0] else col,.9) if not dim or i<dim[0] else shoeprint(c,1.,RED,.42+.35*math.sin(t*9)),c.restore()) if u>0 else None)(clamp((t-t0-i*per)/.14)),rot=r_,layer=layer)
def trail(x0,y0,x1,y1,n,w=.13):
    a=math.atan2(y1-y0,x1-x0); r_=90-math.degrees(a); return [(lerp(x0,x1,i/(n-1))-math.sin(a)*w*(1 if i%2 else -1),lerp(y0,y1,i/(n-1))+math.cos(a)*w*(1 if i%2 else -1),r_) for i in range(n)]
def spray(s,fn,t0,t1,v=3.2,n=9,ang=-60,sp=34,col='cfe0f6',big=1.3,layer='front'): splashes(s,[(t0+i*(t1-t0)/max(1,n),fn,v,7,ang,sp) for i in range(n)],layer,col,big)
def wsp(s,k,x,y,ppm,v=2.6,n=26,layer='front',col='cfe6ff',big=1.5,sp=66): splashes(s,((k,lambda t:(x,y,ppm),v,n,-90,sp),),layer,col,big)
def ringp(s,k,x,y,R0=620,layer='back',n=3): s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeLTRB(x-r,y-r*.17,x+r,y+r*.17),stroke('eaf4ff',8*(1-u)+1,.9*(1-u))) for r,u in((60+R0*v,v) for v in(clamp((t-k-.12*j)/.8) for j in range(n))) if 0<u<1],layer)
def stepcu(s,plate,k,foot='R',x=1130,y=1120,ppm=1500,yaw=30,low=1,lv=.17,snd=2,blur=7,wet=.8,z=(1.22,1.34,1.42),run=0,mat_=1,rn=110,cy=.75,fast=0):
    """one shoe comes down: splash, ring, beep"""
    s.plate(plate,blur=blur,fg=False); D=s.dur; q='f'+foot; a=you(s,px=(x,y),ppm=ppm,yaw=yaw,bndl=lv,wet=wet,order=4); mq(a); U=40 if run else 22; a.do(-1,dur=.01,**{q+'u':U,q+'f':30 if run else 22,q+'p':-22 if run else -16}); a.do(max(0,k-.13),dur=.13,ease='grav',**{q+'u':0,q+'f':16,q+'p':0})
    an=lambda t:bpx(a,'an'+foot,(5,-6,8))(t); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(x-520,y-34,x+600,y+96),fill('8fb0dc',.42)),'back') if mat_ else None
    ringp(s,k,x+30,y+34); splashes(s,((k,lambda t:(lambda b:(b[0],y+24,b[2]*.55))(an(t)),3.0 if run else 2.3,36 if run else 28,-90,66),),'front','cfe6ff',1.6) if mat_ else None
    beep(s,a,k,1,low=low); s.sfx(k,'splash',snd) if mat_ else None; s.sfx(k,'thump',snd); s.shake(k,14 if run else 8,.2); (rain3(s,rn,.5) if rn else None); s.cam(0,x/PW,cy,z[0]); s.cam(k,x/PW,cy+.01,z[1],dur=.08,ease='out'); s.cam(k+.1,x/PW,cy+.01,z[2],dur=max(.1,D-k),ease='lin'); return a
def dreamy(s,t0=0,a=.8): s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1180,[skc('f2f0ff',0),skc('f2f0ff',a*smooth((t-t0)/.2+.3))],[.50,1]))),'screen')
def heavysky(c,t):
    c.drawRect(sk.Rect.MakeWH(PW,PH),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,PH)],[skc('8c9bc0'),skc('b4c0da'),skc('8896bd')],[0,.5,1]))); q=random.Random(6)
    for i in range(9): x=(q.uniform(-200,PW)+t*q.uniform(14,34))%(PW+700)-350; y=q.uniform(60,PH-80); r_=q.uniform(170,330); [c.drawCircle(x+math.cos(j*1.1)*r_*.8,y+math.sin(j*1.1)*r_*.34,r_*.55,fill('9dabcd' if i%2 else 'c3cde4',.55,blur=26)) for j in range(6)]
def fallrain(s,n=70,layer='front'):
    """rain seen from below: drops grow out of the middle"""
    q=random.Random(11); D_=[(q.uniform(0,6.283),q.uniform(0,1),q.uniform(.7,1.3)) for _ in range(n)]
    s.prop(lambda c,t:[c.drawPath(limb([(PW/2+math.cos(a)*r0,PH*.44+math.sin(a)*r0*.8),(PW/2+math.cos(a)*r1,PH*.44+math.sin(a)*r1*.8)],[1.2,2+7*u*u]),fill('eef5ff',.75*min(1,u*3))) for a,ph,k in D_ for u in((t*1.15*k+ph)%1,) for r0,r1 in((60+1500*u**2.2,60+1500*min(1.2,u+.06)**2.2),)],layer)
def lying(s,emo='hurt',at=(0.,-2.7),lv=0.,rot=90,yaw=0,foot=1,topen=1e9,**k):
    """flat on the road, head to the right, ankle locked on the left"""
    y=me(s,(at[0],at[1],0),yaw=yaw,emo=emo,bndl=lv,order=5,**k); body(y,-1,rot,(at[0],at[1],.17)); y.do(-1,dur=.01,wet=.8,R=(20,-26,8,'relax',0),L=(20,-26,8,'relax',0)); bshad(s,y,.72,.36)
    if foot: lockon(s,y,'R',-9,topen,sc=1.15)
    return y
def BAG(k=1.,rot=0.): return lambda c,a=None,h=None,ang=0:(c.save(),c.translate(0,46*k),groundbag(c,k,0,rot),c.restore())
def B20(w=26,rot=-8,k=1.): return lambda c,a=None,h=None,ang=0:(c.save(),c.translate(0,-5),c.rotate(rot),crumple(c,20,w,1,k),c.restore())
def umbr(c,k=1.,col='ff6f61'):
    """open umbrella, cm, origin = the hand"""
    c.save(); c.scale(k,k); c.drawPath(poly([(0,14),(0,-78)],False),stroke(INK,5)); c.drawPath(poly([(0,14),(0,-78)],False),stroke('8b95b6',2.4)); p=spline([(-58,-52),(-44,-84),(0,-102),(44,-84),(58,-52),(38,-58),(19,-52),(0,-58),(-19,-52),(-38,-58)],True,.14); c.drawPath(p,stroke(INK,5)); c.drawPath(p,fill(col)); [c.drawPath(spline([(0,-101),(x*.7,-80),(x,-54)],False),stroke(INK,1.8,.6)) for x in(-19,19)]; c.restore()
def runfeet(s,plate,who='tum',per=.27,x=1130,y=1120,ppm=1250,yaw=62,blur=8,col=None,mirror=1,walk=0,**k):
    """feet in a cycle through deep water; the picture runs past"""
    s.plate(plate,blur=blur,fg=False); D=s.dur; a=s.actor(who,px=(x,y),ppm=ppm,yaw=yaw*mirror,order=4,**k); mq(a); a.do(-1,dur=.01,lean=16 if not walk else 3); n=int(D/per)+1; h=per*.48; A=(34,46,40) if not walk else (22,26,16)
    for i in range(n):
        f,g='RL'[i%2],'LR'[i%2]; t0=i*per; a.do(t0,dur=h,**{f'f{f}f':A[0],f'f{f}u':0,f'f{f}p':0,f'f{g}f':-A[1],f'f{g}u':A[2],f'f{g}p':-60 if not walk else -34}); a.do(t0+per*.52,dur=h,**{f'f{f}f':-A[0]*.9,f'f{f}u':8*(not walk),f'f{f}p':-30*(not walk),f'f{g}f':10,f'f{g}u':A[2]*.85,f'f{g}p':-20}); wsp(s,t0+h*.8,x+130*mirror,y+30,ppm*.72 if not walk else ppm*.5,3.2 if not walk else 1.8,24 if not walk else 12); ringp(s,t0+h*.8,x+130*mirror,y+40,420,n=2); s.sfx(t0+h*.8,'splash',0 if not walk else -5)
    a.wob(0,D,'bob',4 if not walk else 1.4,1/per); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,y-20,PW,PH),fill('8fb0dc',.55)),[c.drawPath(limb([(PW/2+mirror*(PW/2-((t*(2600 if not walk else 700)+i*470)%2900)),y+i*24),(PW/2+mirror*(PW/2-((t*(2600 if not walk else 700)+i*470)%2900)+(420 if not walk else 160)),y+i*24)],[7,1]),fill('ffffff',.8 if not walk else .5)) for i in range(6)]),'back'); return a
def slotband(c,t,lit=0.,col=RED,blink=1,sq=0.):
    """the band seen very large: a small window of lights on the left, the money slot on the right. origin = the slot"""
    from _new import nband; c.save(); c.translate(-690,-40); c.scale(.92,.92); nband(c,t,0,0,1.,red=col,blink=0); c.restore(); R(c,-58,-250,116,470,40,'8b95b6',14); R(c,-30,-214,60,400,26,'17103a',10); glow(c,0,-14,250,col,.35+.25*math.sin(t*9))
def hugpose(a,b,t=-1,dur=.01): a.touch(t,'R',lambda tt:b.bone('chest',tt,(-9,0,-8)),dur,'flat'); a.touch(t,'L',lambda tt:b.bone('chest',tt,(9,-6,-8)),dur,'flat'); return a
def scuffs(c,x,y,k,t=0): 
    q=random.Random(4); [c.drawPath(poly([(x+dx*k,y+dy*k),(x+(dx+6)*k,y+(dy+2)*k)],False),stroke('f0708a',max(3,k*1.2),.85)) for dx,dy in((-7,-4),(-2,0),(-6,4),(1,-6),(2,5))]; c.drawOval(sk.Rect.MakeLTRB(x-11*k,y-9*k,x+11*k,y+9*k),fill('ff8aa0',.35,blur=k*3))
def wlens(s,k,seed=5,n=8,col='dbeaff',a=.55):
    """clear drops on the lens that slowly run"""
    q=random.Random(seed); L=[(q.uniform(.06,.94)*1920,q.uniform(.08,.88)*1080,q.uniform(18,46),q.uniform(0,.12)) for _ in range(n)]
    s.prop(lambda c,t:[(lambda u,yy:(c.save(),c.translate(x,yy),c.scale(back(u),back(u)),c.drawPath(spline([(0,-r_*1.35),(r_*.86,-r_*.1),(r_*.72,r_*.75),(0,r_*1.05),(-r_*.72,r_*.75),(-r_*.86,-r_*.1)],True,.18),fill(col,a)),c.drawPath(spline([(0,-r_*1.35),(r_*.86,-r_*.1),(r_*.72,r_*.75),(0,r_*1.05),(-r_*.72,r_*.75),(-r_*.86,-r_*.1)],True,.18),stroke('ffffff',4,.8)),c.drawOval(sk.Rect.MakeLTRB(-r_*.45,-r_*.55,-r_*.10,r_*.05),fill('ffffff',.95)),c.restore()))(clamp((t-k-d)/.12),y+46*max(0,t-k-d-.35)**1.6*r_/30) for x,y,r_,d in L if t>k+d],'screen')
# ---------------------------------------------------------------- part 4
TESN=Look(**{**LOOKS['chloe'].__dict__,'outfit':'hoodie','top':'8a90b0','inner':'c3c8dc','sleeve':None,'boot':None,'shoe':'ffffff','hband':None,'band':'8a90b0','leg':50})
DX=-5.32; DY=8.54
def warm(s,a=1.): s.light(tint=(1.05,.97,.90),shade=(.80,.70,.84),rim=(1,.86,.6)); return s
def sunny(s): s.light(tint=(1.03,1.0,.95),shade=(.84,.80,.93),rim=(1,.93,.78)); return s
def kit(s,p='wide',blur=0,**k): s.plate('kitchen_'+p,blur=blur,**k); return warm(s)
def daw(s,p='step',blur=0): s.plate('dawn_'+p,blur=blur,fg=False); s.cx0=DX; return sunny(s)
def mom_(s,at=None,**k): d=dict(emo='worried',speaker='MOM'); d.update(k); return s.actor('mom',at,**d)
def tn(s,at=None,**k): d=dict(emo='worried',speaker='TESSA',cast=TESN,wet=.35,bnd=1,bndl=1.); d.update(k); a=s.actor('tesn',at,**d); mq(a); return a
def zd(s,at=None,**k): d=dict(emo='worried',speaker='ZOE'); d.update(k); return s.actor('sienna',at,**d)
def yd(s,at=None,**k): d=dict(bndl=0.,wet=0.,emo='worried'); d.update(k); a=you(s,at,**d); mq(a); return a
def seatme(s,emo='tired',lv=0.,bag=1,lock=1,yaw=-40,**k):
    """you on the kitchen chair, ankle locked"""
    y=me(s,(1.10,1.72,0),sit=.46,yaw=yaw,wet=.8,order=4,emo=emo,bndl=lv,**k); (lockon(s,y,'R',-9,sc=1.1) if lock else None); return y
def scu(s,who,plate,x=PW/2,y=1960,ppm=980,blur=9,z0=1.14,z1=1.28,cy=.50,**k):
    """close-up of anybody: mom, zoe, tesn, lily, tum"""
    nm,sp=dict(mom=('mom','MOM'),zoe=('sienna','ZOE'),tesn=('tesn','TESSA'),tessa=('chloe','TESSA'),lily=('lily','LILY'),tum=('tum','TUM'))[who]; d=dict(yaw=0,emo='worried',look=(0,0),speaker=sp); d.update(dict(cast=TESN,wet=.35) if who=='tesn' else dict(cast=LILY,wet=.4) if who=='lily' else dict(gl=1) if who=='tum' else {}); d.update(k); return cu(s,plate,nm,x=x,y=y,ppm=ppm,blur=blur,z0=z0,z1=z1,cy=cy,**d)
def towel(c,s=1.,sw=0.):
    """hand towel that hangs, origin = where it is held"""
    c.save(); c.scale(s,s); p=spline([(-11,-1),(11,-2),(13+sw,18),(12+sw*2,38),(0+sw*2,40),(-13+sw*2,38),(-12+sw,16)],True,.10); c.drawPath(p,stroke(INK,3.0)); c.drawPath(p,fill('fff6e6')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); [c.drawRect(sk.Rect.MakeXYWH(-20,y,50,h),fill(col)) for y,h,col in((26,3,'ff8a5c'),(31,2,'ff8a5c'))]; c.drawPath(spline([(5,-2),(7+sw,18),(5+sw*2,40)],False),stroke('d8c8b8',2.)); c.restore(); c.restore()
TWL=lambda k=1.,sw=0.:(lambda c,a=None,h=None,ang=0:towel(c,k,sw))
def icec(c,s=1.,lv=1.):
    """iced coffee in a clear cup with lid and straw; origin = bottom centre"""
    c.save(); c.scale(s,s); st_=limb([(1,-14),(4.6,-30)],[1.,1.]); c.drawPath(st_,stroke(INK,2)); c.drawPath(st_,fill('5dc7a8')); p=poly([(-6.4,-19),(6.4,-19),(4.8,0),(-4.8,0)]); c.drawPath(p,stroke(INK,2.4)); c.drawPath(p,fill('f1f6ff')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); y=-16*lv; c.drawRect(sk.Rect.MakeLTRB(-8,y,8,1),fill('a8683c')); c.drawRect(sk.Rect.MakeLTRB(-8,y,8,y+4.5),fill('e9c79c')); c.drawPath(spline([(-8,y+4.5),(-3,y+8),(1,y+4.5),(5,y+9),(8,y+4)],True,.2),fill('e9c79c')); [(c.save(),c.translate(x,yy),c.rotate(r),R(c,-1.7,-1.7,3.4,3.4,.7,'fff4e2',.7),c.restore()) for x,yy,r in((-2.4,y+3,12),(2,y+4,-20),(-.5,y+7.4,30))]; c.restore(); d=spline([(-7.2,-18.6),(-6.4,-22),(0,-24.6),(6.4,-22),(7.2,-18.6)],True,.1); c.drawPath(d,stroke(INK,2.2)); c.drawPath(d,fill('ffffff',.75)); c.drawPath(poly([(-4.4,-15),(-3.6,-4)],False),stroke('ffffff',1.2,.8)); c.restore()
ICE=lambda s=1.25,lv=1.:(lambda c,a=None,h=None,ang=0:(c.translate(0,9*s),icec(c,s,lv)))
def gline(s,a,t0=-9,big=1.):
    """the dark window of the band with one thin green line that breathes"""
    def f(c,t):
        if t<t0: return
        x,y,p=bpx(a,'anR',(0,4.2,5))(t); u=.55+.45*math.sin(t*3.2); w=p*.048*big; c.drawPath(poly([(x-w,y),(x+w,y)],False),stroke('5dff9a',p*.009*big,.5+.5*u)); glow(c,x,y,p*.10*big,'5dff9a',.45*u)
    s.prop(f,'mid')
def lockopen(s,a,foot='R',sc=1.1): lockon(s,a,foot,-9,-5,sc=sc)
def nopelens(c,x,y,r,u):
    """a red cross that is drawn over something (two strokes)"""
    for i,(p,q) in enumerate((((-1,-1),(1,1)),((1,-1),(-1,1)))):
        v=clamp(u*2-i)
        if v>0: P_=[(x+p[0]*r,y+p[1]*r),(x+lerp(p[0],q[0],v)*r,y+lerp(p[1],q[1],v)*r)]; c.drawPath(poly(P_,False),stroke(INK,r*.28)); c.drawPath(poly(P_,False),stroke(RED,r*.19))
def poofc(c,x,y,u,r=300,seed=1):
    if 0<u<1: [dust(c,x+math.cos(i*1.05)*r*.5*u,y+math.sin(i*1.05)*r*.4*u,u,r*.5,7,'ffffff',seed+i) for i in range(6)]
def doorleaf(s,plate,k,mx=80,dark='8a5a3c'):
    """her door swings inwards; behind it the warm hall"""
    z0,z1=.34,2.46; A=[(DX-.5,DY),(DX+.5,DY)]; q=[s.project(A[0][0],DY,z0)[:2],s.project(A[0][0],DY,z1)[:2],s.project(A[1][0],DY,z1)[:2],s.project(A[1][0],DY,z0)[:2]]; an=(lambda t:mx*back(clamp((t-k)/.45),.8)) if not callable(k) else k; t0=k if not callable(k) else -9
    s.prop(lambda c,t:(c.drawPath(poly(q),sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([q[1],q[0]],[skc('f0d3a0'),skc('c98f5e')]))),c.save(),c.clipPath(poly(q),sk.ClipOp.kIntersect,True),c.drawRect(sk.Rect.MakeLTRB(q[0][0]-9,q[0][1]-(q[0][1]-q[1][1])*.12,q[3][0]+9,q[0][1]+9),fill(dark)),c.restore()) if t>t0 else None,'back'); swing(s,plate,A[0],A[1],z1,an,'back',edge='256b66',z0=z0,t0=t0)
def leaves(s,n=16,seed=3,wind=140):
    q=random.Random(seed); L=[(q.uniform(-200,2200),q.uniform(0,1),q.uniform(.6,1.3),q.choice(('e0912f','cf5a3c','e2ac3a'))) for _ in range(n)]
    s.prop(lambda c,t:[(c.save(),c.translate((x+wind*t+60*math.sin(t*1.6+ph*7))%2300-150,((t*.16*k+ph)%1)*1250-80),c.rotate(t*90*k+ph*360),c.scale(1,.35+.65*abs(math.sin(t*2.4+ph*9))),c.drawPath(spline([(0,-13*k),(8*k,-3*k),(5*k,9*k),(0,13*k),(-5*k,9*k),(-8*k,-3*k)]),fill(col,.95)),c.restore()) for x,ph,k,col in L],'screen')
def morn(s): morning(s); return s
def bedroom(s,blur=0,cu_=0): s.plate('bedroom_cu' if cu_ else 'bedroom_wide',blur=blur); morning(s); return s
def pan2(s,z0,z1,x0=.5,y0=.5,x1=None,y1=None): s.cam(0,x0,y0,z0); s.cam(.02,x0 if x1 is None else x1,y0 if y1 is None else y1,z1,dur=s.dur); return s
def mugc(c,t,k=1.,steam=1):
    """a hot mug of tea, origin = bottom centre (about 100 px high at k=1)"""
    c.save(); c.scale(k,k); h=spline([(38,-78),(70,-76),(74,-44),(58,-22),(36,-24)],False); c.drawPath(h,stroke(INK,26)); c.drawPath(h,stroke('ff8a5c',13)); p=spline([(-44,-96),(44,-96),(42,-10),(30,0),(-30,0),(-42,-10)],True,.06); c.drawPath(p,stroke(INK,12)); c.drawPath(p,fill('ff8a5c')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(14,-110,60,130),fill('d9603c',.55)); c.drawRect(sk.Rect.MakeXYWH(-34,-90,9,70),fill('ffffff',.6)); c.restore(); e=sk.Rect.MakeLTRB(-44,-108,44,-84); c.drawOval(e,stroke(INK,10)); c.drawOval(e,fill('ffd9c2')); c.drawOval(sk.Rect.MakeLTRB(-36,-103,36,-87),fill('a8602c')); R(c,30,-104,3,52,1,'fff6e6',2); R(c,24,-56,16,20,3,'ffe08a',4)
    if steam: [c.drawPath(spline([(x+10*math.sin(t*2.2+j*.8+x),-116-j*24) for j in range(6)],False),stroke('ffffff',9,.42)) for x in(-20,4,26)]
    c.restore()
def envl(c,k=1.,rot=0,line=1.):
    """plain white envelope, one wobbly hand-written line that nobody can read; centre origin, 300 wide at k=1"""
    c.save(); c.rotate(rot); c.scale(k,k); p=sk.Rect.MakeLTRB(-150,-95,150,95); c.drawRoundRect(p,8,8,stroke(INK,13)); c.drawRoundRect(p,8,8,fill('fffdf6')); c.drawPath(poly([(-150,95),(-30,-6),(30,-6),(150,95)],False),stroke('e2dcd6',5)); c.drawPath(poly([(-146,-91),(0,14),(146,-91)],False),stroke('d6cfcc',6)); n=max(2,int(46*line)); q=[(-78+i*3.5,46-13*math.sin(i*1.25)*(1 if i%9 else .2)-7*math.sin(i*.47)) for i in range(n)]
    if line>.03: c.drawPath(spline(q,False),stroke('3d4a86',6)); 
    c.restore()
def cashst(c,k=1.,n=7,rot=0): c.save(); c.rotate(rot); c.scale(k,k); PR.stack(c,20,44,n); c.restore()
def deskf(s,Y=900,a='c9824c',b='8f5230'):
    """near wooden top across the picture"""
    def f(c,t): p=sk.Rect.MakeLTRB(-50,Y,PW+50,PH+50); c.drawRect(p,sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,Y),(0,PH)],[skc(a),skc(b)]))); [c.drawPath(spline([(-50,Y+44+i*66),(PW*.4,Y+32+i*70),(PW+50,Y+50+i*62)],False),stroke('8a4c2a',6,.4)) for i in range(5)]; c.drawPath(poly([(-50,Y),(PW+50,Y)],False),stroke(INK,12)); c.drawRect(sk.Rect.MakeLTRB(-50,Y+6,PW+50,Y+18),fill('f0b27c',.85))
    s.prop(f,'mid')
def shb(c,x,y,w,a=.35): c.drawOval(sk.Rect.MakeLTRB(x-w,y-w*.13,x+w*1.1,y+w*.16),fill('3a1420',a,blur=14))
