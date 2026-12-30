from stage import *
def R(c,x,y,w,h,r,col,o=1.4): PR.rr(c,x,y,w,h,r,col,o)
def doorp(hinge=1,s=1.):
    """whole door gripped by its knob"""
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); c.translate(-13,-50); R(c,-34,-24,56,124,2.5,'3f8f7d',1.7)
        for y in(-14,44): R(c,-26,y,40,46 if y>0 else 44,2,mix('3f8f7d','142a2a',.22),.9)
        c.drawRect(sk.Rect.MakeXYWH(-22,-10,32,36),fill('ffe9b8')); c.drawRect(sk.Rect.MakeXYWH(-22,-10,32,36),stroke(INK,1.2)); c.drawPath(poly([(-16,20),(-2,-6)],False),stroke('ffffff',2.2,.8))
        for y in(-12,74): R(c,-38,y,6,9,1,'b8bccb',1.2); c.drawPath(poly([(-38,y+3),(-44,y+(-3 if y<0 else 9))],False),stroke('8b90a3',2))
        c.drawCircle(13,50,3.6,stroke(INK,2.4)); c.drawCircle(13,50,3.6,fill('ffcf5a'))
    return f
def knob(c,a=None,h=None,ang=0,s=1.):
    c.scale(s,s); R(c,-2,-9,4,7,.8,'b8bccb',1.1); c.drawCircle(0,-11,4.2,stroke(INK,2.4)); c.drawCircle(0,-11,4.2,fill('ffcf5a')); c.drawCircle(-1.3,-12.4,1.2,fill('fff6d0'))
def jar(lid=0.,s=1.,big=0):
    """glass pickle jar. lid: 0 on, 1 gone; origin = middle of the bottom"""
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); R(c,-9,-22,18,22,4,'d9ecec',1.5); p=sk.Path(); p.addRoundRect(sk.Rect.MakeXYWH(-7.6,-16.5,15.2,15),3,3); c.drawPath(p,fill('c8791f')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
        for i in range(9): x=-6+(i*5.3)%13; y=-14+(i*3.7)%13; c.drawOval(sk.Rect.MakeXYWH(x-2.4,y-1.5,4.8,3.4),fill(['7f9a2c','a8561a','95a83a'][i%3])); c.drawOval(sk.Rect.MakeXYWH(x-2.4,y-1.5,4.8,3.4),stroke(INK,.6,.5))
        c.restore(); c.drawPath(poly([(-6,-19),(-6,-5)],False),stroke('ffffff',1.6,.8))
        if lid<1: R(c,-8.5,-27,17,6,1.6,'e2503f',1.4); [c.drawPath(poly([(x,-26),(x,-22)],False),stroke(INK,.7,.6)) for x in(-5,-1.7,1.7,5)]
    return f
def lidp(c,a=None,h=None,ang=0,s=1.): c.scale(s,s); R(c,-8.5,-6,17,6,1.6,'e2503f',1.4)
def bag(w=1.):
    """school bag that hangs behind the body, w grows"""
    def f(c,t=0): 
        c.scale(w,w); R(c,-17,-44,34,42,9,'e07a3a',1.7); R(c,-12,-22,24,17,3,'f0954f',1.2); c.drawPath(poly([(-12,-17),(12,-17)],False),stroke(INK,1)); c.drawCircle(0,-15,1.6,fill('ffe08a'))
    return f
def broom(c,a=None,h=None,ang=0,s=1.):
    c.scale(s,s); R(c,-1.6,-78,3.2,56,1.4,'c98a4a',1.4); R(c,-4,-26,8,6,1.5,'d8432f',1.3); p=spline([(-4,-21),(-11,-2),(-7,0),(-2,-1),(3,0),(8,-1),(11,-2),(4,-21)],True,.1); c.drawPath(p,stroke(INK,2.8)); c.drawPath(p,fill('f0c060')); [c.drawPath(poly([(x*.4,-20),(x,-2)],False),stroke(INK,.8,.5)) for x in(-7,-3.5,0,3.5,7)]
def subbtn(c,k=0.,s=1.,glow=0):
    """red pill with a play mark and a bell; k = pressed 0..1"""
    c.scale(s,s)
    if glow: c.drawRoundRect(sk.Rect.MakeXYWH(-54,-46,108,44),22,22,fill('ff6a5a',.5*glow,blur=9))
    R(c,-6,-8,12,10,1,'7a7f96',1.4); R(c,-46,-36,92,30,15,'8f1626',1.8); c.translate(0,5*k); R(c,-46,-41,92,30,15,'ef2b3d',1.8); R(c,-40,-38.5,80,6,3,'ff7a80',0)
    c.drawPath(poly([(-27,-34),(-27,-18),(-13,-26)]),fill('ffffff')); c.translate(17,-26); p=sk.Path(); p.moveTo(-9,6); p.cubicTo(-5,2,-7,-9,0,-9.5); p.cubicTo(7,-9,5,2,9,6); p.close(); c.drawPath(p,fill('ffffff')); c.drawCircle(0,7.6,2.4,fill('ffffff')); c.drawCircle(0,-10,1.6,fill('ffffff'))
def buffalo(c,t,pull=0.,face=1,emo='dry'):
    """side view, 100 units ~ 1 m; drags its feet when pulled. face right"""
    c.scale(face,1); k='3a3444'; k2='524a60'; hi='6d6480'; lean=-6*pull
    def leg(x,ph,far):
        dx=(9*pull+5*math.sin(t*11+ph)*pull); q=spline([(x-7,-60),(x-6+dx*.5,-30),(x-6+dx,-4),(x+6+dx,-4),(x+7+dx*.5,-30),(x+8,-60)],True,.12); c.drawPath(q,stroke(INK,3.4)); c.drawPath(q,fill(mix(k,INK,.35) if far else k)); R(c,x-7+dx,-6,14,6,1.5,'241d30',1.4)
    leg(-44,1,1); leg(48,2.2,1)
    c.save(); c.rotate(lean*.5); b=spline([(-74,-78),(-60,-104),(-10,-108),(40,-112),(66,-96),(70,-66),(40,-46),(-20,-44),(-64,-50)]); c.drawPath(b,stroke(INK,4)); c.drawPath(b,fill(k)); c.save(); c.clipPath(b,sk.ClipOp.kIntersect,True); c.drawPath(spline([(-70,-96),(0,-104),(60,-100)],False),stroke(hi,6,.6)); c.drawOval(sk.Rect.MakeXYWH(-90,-66,190,50),fill(INK,.35)); c.restore()
    s=6*math.sin(t*4); q=spline([(-73,-90),(-88,-70+s*.3),(-86+s,-40)],False); c.drawPath(q,stroke(INK,6)); c.drawPath(q,stroke(k,3)); c.drawCircle(-86+s,-38,4.5,stroke(INK,2)); c.drawCircle(-86+s,-38,4.5,fill('241d30')); c.restore()
    leg(-58,0,0); leg(34,3,0)
    c.save(); c.translate(76+4*pull,-98-4*pull); c.rotate(-14*pull+3*math.sin(t*2.1)); hd=spline([(-16,-18),(6,-22),(26,-8),(38,8),(32,20),(14,18),(-8,14),(-20,2)])
    for sg,yy in((1,-20),): 
        h1=spline([(-4,-18),(-24,-24),(-40,-14),(-38,2),(-31,0),(-32,-10),(-20,-15),(2,-10)],True,.2); c.drawPath(h1,stroke(INK,3.2)); c.drawPath(h1,fill('8f8798'))
    c.drawPath(hd,stroke(INK,4)); c.drawPath(hd,fill(k2)); mz=spline([(22,-2),(38,6),(33,20),(16,18)]); c.drawPath(mz,fill('8a7f92')); c.drawCircle(33,8,1.9,fill(INK)); er=spline([(-12,-8),(-26,-2),(-24,8),(-8,2)]); c.drawPath(er,stroke(INK,2.6)); c.drawPath(er,fill(k2))
    c.drawCircle(8,-6,5.4,fill('ffffff')); c.drawCircle(8,-6,5.4,stroke(INK,1.4)); c.drawCircle(9+1.6*math.sin(t*1.3),-5.2,2.7,fill(INK)); c.drawPath(poly([(1,-11),(15,-9)],False),stroke(INK,2.6)); c.drawPath(spline([(20,17),(27,14),(34,17)],False),stroke(INK,1.8)); c.restore()
def dust(c,x,y,t,r=40,n=9,col='e9c48a',seed=1):
    if t<0 or t>.9: return
    rr=random.Random(seed); u=t/.9
    for i in range(n): a=rr.uniform(-.2,3.35); d=r*(1-(1-u)**2)*rr.uniform(.5,1.2); c.drawCircle(x+math.cos(a)*d*1.5,y-abs(math.sin(a))*d*.5,r*.26*(1-u)*rr.uniform(.6,1.2)+1,fill(col,.75*(1-u)))
def chips(c,x,y,t,s=1.,n=14,cols=('fff3df','3f8f7d','d8b070'),seed=2):
    if t<0 or t>1.3: return
    rr=random.Random(seed)
    for i in range(n): vx=rr.uniform(-260,260)*s; vy=rr.uniform(-420,-60)*s; w=rr.uniform(4,12)*s; c.save(); c.translate(x+vx*t,y+vy*t+520*s*t*t); c.rotate(rr.uniform(-500,500)*t); c.drawRect(sk.Rect.MakeXYWH(-w/2,-w/4,w,w/2),stroke(INK,2)); c.drawRect(sk.Rect.MakeXYWH(-w/2,-w/4,w,w/2),fill(cols[i%len(cols)])); c.restore()
def pk(s,X,Y,Z=0): x,y=s.project(X,Y,Z); return x,y,s.ppm(X,Y,Z)
RTEAM=[('r1',3),('r2',8),('r3',12),('r4',17)]
def ap(s,t,X,Y,Z,z,dur=0,ease='smooth',dx=0,dy=0): x,y=s.project(X,Y,Z); return s.cam(t,x+dx,y+dy,z,dur=dur,ease=ease)
def cu(s,plate,name,x=1150,y=1600,ppm=880,blur=3,z0=1.2,z1=1.3,cy=.43,**k):
    s.plate(plate,blur=blur,fg=False); a=s.actor(name,px=(x,y),ppm=ppm,**k); s.cam(0,x/PW,cy,z0); s.cam(0,x/PW,cy,z1,dur=s.dur,ease='lin'); return a
@functools.lru_cache(400)
def sprite(seed,pose,emo,yaw,h=300):
    """one still crowd member, drawn once (used for the hundred)"""
    a=Actor(f'z{seed}',crowd_look(seed)); from sheet import defq
    W_=int(h*1.5); sf=sk.Surface(W_,int(h*1.45)); c=sf.getCanvas(); c.clear(sk.ColorTRANSPARENT); c.translate(W_/2,h*1.32); k=h/150*a.look.h; c.scale(k,k)
    q=defq(yaw=yaw,pose=pose,emo=emo); L=Light((-.62,-.76),shade=(.80,.72,.82),tint=(1.06,1.01,.9),rim=(1,.92,.68))
    for _ in range(3): a.draw(sk.Surface(8,8).getCanvas(),defq(yaw=yaw,pose=pose,emo=emo),L)
    a.draw(c,q,L); return sf.makeImageSnapshot()
def person(c,x,y,ppm,seed,pose='cheer',emo='happy',yaw=0,hop=0.,rot=0,sh=1):
    im=sprite(seed,pose,emo,yaw); k=ppm*1.5/300.; w,h=im.width()*k,im.height()*k
    if sh: c.drawOval(sk.Rect.MakeLTRB(x-ppm*.3,y-ppm*.05,x+ppm*.3,y+ppm*.07),fill('2a1440',.3,blur=ppm*.02))
    c.save(); c.translate(x,y-hop*ppm); c.rotate(rot); c.drawImageRect(im,sk.Rect.MakeXYWH(-w/2,-300*1.32*k,w,h),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.restore()
def wrench(s=1.):
    def f(c,a=None,h=None,ang=0):
        c.scale(s,s); R(c,-3,-8,6,58,2,'9aa3b8',1.6); p=poly([(-9,-10),(-10,-24),(-4,-27),(-4,-17),(4,-17),(4,-27),(10,-24),(9,-10),(4,-5),(-4,-5)]); c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill('b9c1d2')); R(c,-3.6,22,7.2,26,2.5,'d8432f',1.4)
    return f
def dumbbell(c,a=None,h=None,ang=0,s=1.):
    c.scale(s,s); R(c,-16,-2,32,4,1,'9aa3b8',1.4)
    for sg in(-1,1): R(c,sg*13-4,-9,8,18,2,'3b3d55',1.6); R(c,sg*18-2.5,-7,5,14,1.5,'565a78',1.4)
def papad(c,k=0.,s=1.):
    """k: 0 whole .. 1 broken"""
    c.scale(s,s)
    for a0 in range(0,360,60):
        c.save(); d=k*(10+a0%7*2); a=math.radians(a0+30); c.translate(math.cos(a)*d,math.sin(a)*d+k*k*30); c.rotate(k*(a0%90-40)); p=sk.Path(); p.moveTo(0,0); [p.lineTo(math.cos(math.radians(a0+i*10))*(22+math.sin(i*3+a0)*.7),math.sin(math.radians(a0+i*10))*(22+math.cos(i*2+a0)*.7)) for i in range(7)]; p.close()
        if k>.01: c.drawPath(p,stroke(INK,2.4))
        c.drawPath(p,fill('f3d38a')); rr=random.Random(a0); [c.drawCircle(math.cos(a+rr.uniform(-.45,.45))*r_,math.sin(a+rr.uniform(-.45,.45))*r_,rr.uniform(.8,1.9),fill('c98f3c',.8)) for r_ in(7,10,13,15,18,19)]; c.restore()
    if k<=.01: c.drawCircle(0,0,22,stroke(INK,2))
def lockerblock(c,n=3,s=1.):
    c.scale(s,s)
    for i in range(n): x=(i-n/2)*30; R(c,x,-150,30,150,1.5,['c94f45','b8433f'][i%2],1.8); [c.drawPath(poly([(x+8,-138+j*5),(x+22,-138+j*5)],False),stroke(INK,1.5)) for j in range(4)]; R(c,x+22,-84,3,12,1,'b8bccb',1)
def crack(c,x,y,k,s=1.,seed=3,col='1c1030',w=1.):
    rr=random.Random(seed)
    for b in range(6):
        a=b*1.05+rr.uniform(-.3,.3); P_=[(x,y)]
        for i in range(5): a+=rr.uniform(-.5,.5); l=rr.uniform(14,30)*s; P_.append((P_[-1][0]+math.cos(a)*l,P_[-1][1]+math.sin(a)*l))
        n=max(2,int(1+k*5)); 
        if k>0: c.drawPath(poly(P_[:n+1],False),stroke(col,(4.5*s*.5+1)*w,.9))
def stars(c,x,y,t,r=40):
    for i in range(4): a=t*5+i*1.57; PR.sparkle(c,x+math.cos(a)*r,y+math.sin(a)*r*.32,9,1,'ffe27a')
def sbell(c,x,y,t,col='ffffff'):
    pass
def stick(s,X,Y,ang=lambda t:0,hop=lambda t:0,layer='back',k=1.25,xf=None):
    def f(c,t): x,yy,p=pk(s,xf(t) if xf else X,Y); c.drawOval(sk.Rect.MakeLTRB(x-p*.2,yy-p*.03,x+p*.2,yy+p*.05),fill('2a1440',.35,blur=3)); c.translate(x,yy-hop(t)*p); c.rotate(ang(t)); q=p*k/78; broom(c,s=q)
    s.prop(f,layer)
def mob(s,n=60,seed=9,x0=-6,x1=6,y0=5.5,y1=13,quiet=None):
    rr=random.Random(seed); G=sorted([(rr.uniform(x0,x1),rr.uniform(y0,y1),100+i%34,rr.choice(['cheer','up','wave']),rr.random()) for i in range(n)],key=lambda g:-g[1])
    def f(c,t):
        for X,Y,sd,po,ph in G: x,yy,p=pk(s,X,Y); person(c,x,yy,p,sd,po if not quiet else 'rest','happy' if not quiet else quiet,0,0 if quiet else abs(math.sin((t+ph)*8))*.12)
    s.prop(f,'back')
