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
def beep(s,a,t,g=0,low=0,col=None,R=1.0): flashb(a,t); rings(s,a,t,col or ('ff3b4e' if low else '5dff9a'),R=R); s.sfx(t,'beep_low' if low else 'beep',g)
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
