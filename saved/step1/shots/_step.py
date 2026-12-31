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
