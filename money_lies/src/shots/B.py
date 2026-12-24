from stage import *
import copy
# ------------------------------------------------------------ helpers (section B)
def like(n,**k): L=copy.copy(LOOKS[n]); L.__dict__.update(k); return L
TEE=like('you',outfit='tee',top='f3efe6')            # YOU before he owns the jacket
def follow(s,a,what,fn,layer='mid',t0=None,t1=None):
    """draw fn(c,a,t) in cm on a body part of actor a (head | pocket | handR | chest), glued to the rig of this very frame"""
    def f(c,t):
        i=a.rig.info.get(what)
        if i is None: return
        x,y,ppm,_=a.root(t); k=ppm/100*a.look.h*a.scale; lift=a.q(t)['lift']; c.translate(x,y); c.rotate(a.tr['rot'].at(t)); c.scale(k,k); c.translate(i[0],i[1]-lift)
        if what=='head': c.rotate(math.degrees(a.rig.B['hr']))
        fn(c,a,t)
    s.prop(f,layer,t0,t1)
def ground(s,*A):
    for a in A: s.prop(lambda c,t,a=a:s.floorshadow(c,a,t,s.getlight(t)),'front')   # shadows for people standing on the camera side of the fg layer
def partyhat(c,a,t):
    c.translate(0,-a.look.head*.93); c.rotate(-9); p=poly([(-9,2),(9,2),(1,-21)]); c.drawPath(p,stroke(INK,3.4)); c.drawPath(p,fill('3f9fd0')); c.save(); c.clipPath(p,True)
    for i in range(5): c.drawPath(poly([(-16,2-i*7),(16,-5-i*7)],False),stroke('ffd95a',2.2))
    c.drawPath(poly([(3,4),(12,4),(12,-24),(1,-24)]),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore(); c.drawCircle(1,-22,3.6,stroke(INK,2.6)); c.drawCircle(1,-22,3.6,fill('e8443a'))
def toast(c,act=None,h=None,ang=0,bite=0,s=1.):
    c.save(); c.scale(s,s); p=spline([(-7,-13),(-9,-17),(-5,-20),(5,-20),(9,-17),(7,-13),(7,1),(-7,1)],True,.13)
    if bite: q=sk.Path(); [q.addCircle(8-i*3.4,-19+(i%2)*2.6-abs(i-1),3.6) for i in range(bite)]; p=sk.Op(p,q,sk.PathOp.kDifference_PathOp)
    c.drawPath(p,stroke(INK,2.8)); c.drawPath(p,fill('4a2a1e')); c.save(); c.clipPath(p,True); c.drawPath(spline([(-5,-12),(-6.4,-16),(-3,-17.6),(3,-17.6),(6.4,-16),(5,-12),(5,-1.5),(-5,-1.5)],True,.13),fill('8a5330'))
    for x,y,r in((-2,-13,2.4),(2.6,-7,2.8),(-3,-4,1.8),(1,-15,1.2)): c.drawCircle(x,y,r,fill('3a2018',.75))
    c.restore(); c.restore()
def candy(c,act=None,h=None,ang=0):
    for sg in(-1,1): p=poly([(sg*3,-3),(sg*8,-6.5),(sg*7,0)]); c.drawPath(p,stroke(INK,2.2)); c.drawPath(p,fill('ffd95a'))
    c.drawCircle(0,-3,4,stroke(INK,2.4)); c.drawCircle(0,-3,4,fill('d9483a')); c.drawCircle(-1.2,-4.4,1.2,fill('ffb0a0'))
def crumbs(x,y,t0,n=14,w=60,seed=2,cols=('8a5330','4a2a1e'),g=1500,floor=None):
    r=random.Random(seed); P=[(r.uniform(-1,1)*w*2.2,-r.uniform(.2,1.4)*w*3,r.uniform(.05,.14)*w,r.choice(cols)) for _ in range(n)]
    def f(c,t):
        u=t-t0
        if u<0: return
        for vx,vy,q,col in P:
            Y=y+vy*u+g*u*u/2; X=x+vx*u
            if floor is not None and Y>floor: continue
            c.drawCircle(X,Y,q,stroke(INK,q*.5)); c.drawCircle(X,Y,q,fill(col))
    return f
def drape(c,t,k=1.,wob=0.):
    """the jacket lying over somebody's head, k = how far it has fallen (0..1)"""
    b=math.sin(t*17)*wob; o='d9822b'
    p=spline([(-26,-6),(-19,-25),(-2,-31),(17,-26),(27,-7),(34+b,22),(38+b*2,46),(24+b,54),(10,45),(-6,52+b),(-22,46),(-38-b,50),(-36-b*2,20)],True)
    for sg in(-1,1):
        q=limb([(sg*24,4),(sg*(37+b*sg),34),(sg*(34+b*2),62)],[8,8,7]); c.drawPath(q,stroke(INK,4)); c.drawPath(q,fill('c97524')); q=limb([(sg*(34+b*2),62),(sg*(34+b*2),66)],[7.4,7.4]); c.drawPath(q,stroke(INK,3.6)); c.drawPath(q,fill('fbf1dc'))
    c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill(o)); c.save(); c.clipPath(p,True)
    for i in range(-12,13): c.drawPath(spline([(i*2.1,-34),(i*3.0+b*.3,0),(i*3.8+b,56)],False),stroke(mix(o,INK,.16),.7,.6))
    c.drawPath(spline([(6,-31),(9,0),(10,48)],False),stroke(INK,1.4))
    for y in(-12,6,24): c.drawCircle(12.4,y,1.4,fill('7a4320'))
    for x in(-20,22): c.drawPath(poly([(x-7,16),(x+7,16),(x+7,32),(x-7,32)]),stroke(INK,1.6)); c.drawPath(poly([(x-7,16),(x+7,16),(x+7,21),(x-7,21)]),fill('c97524')); c.drawPath(poly([(x-7,16),(x+7,16),(x+7,21),(x-7,21)]),stroke(INK,1.2))
    c.drawPath(spline([(12,-40),(24,-10),(14,20),(20,60),(60,60),(60,-40)],True),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
    q=limb([(-16,-24),(0,-29),(16,-25)],[4.5,5,4.5]); c.drawPath(q,stroke(INK,3.4)); c.drawPath(q,fill('fbf1dc'))
def hangjacket(c,act=None,h=None,ang=0):
    """held up by the collar"""
    c.save(); c.translate(0,34); PR.jacket_blanket(c,48,64,0,act.q['t'] if act else 0); c.restore()
def warp(s,f):
    """play the shot through a time map (rewind, freeze …)"""
    o=s.frame; s.frame=lambda c,t:o(c,f(t)); return s
def noctx(c,fn): c.save(); fn(c); c.restore()

# ============================================================ BIRTHDAY
@shot('B01','b01-0.5')
def _(s): # the money rain of the hook, rewound: bills fly up, he moonwalks out, three nights flicker past
    s.plate('bleach_wide'); X=(-1.2,-1.6,0); D=s.dur; F=3.6
    y=s.actor('you',(-4.6,-2.4,0),yaw=0,emo='wow',look='up',pose='mid'); y.walk(0,1.75,X,turn=0); px,py=s.project(*X); pm=s.ppm(*X)
    y.do(1.9,emo='wow',pose='wide',look='up'); y.do(2.7,emo='grin'); r=random.Random(5)
    sp=[(1.35+r.uniform(0,2.1),px+r.uniform(-900,900),py-pm*3.4-r.uniform(0,260),r.uniform(-60,60),r.uniform(80,240),r.choice([1,1,5,10,20,100])) for i in range(90)]
    B=PR.Falling(sp[:45],py-pm*.25,g=1100,w=pm*.13,seed=3,spread=pm*.18); R=PR.Falling(sp[45:],py+pm*.5,g=1500,w=pm*.24,seed=9,spread=pm*.42)
    s.prop(lambda c,t:B.draw(c,t),'back'); s.prop(lambda c,t:R.draw(c,t),'mid')
    s.cam(0,px-pm*.9,py-pm*.8,2.5); s.cam(1.2,px,py-pm*.9,1.7,dur=1.6)
    m=lambda t:max(0.,F-F*clamp((t-.38)/(D-.5))**1.25)
    warp(s,m); inner=s.frame
    def f(c,t):
        inner(c,t); u=clamp((t-.38)/(D-.5)); n=.5-.5*math.cos(u*3*2*math.pi)
        c.drawRect(sk.Rect.MakeWH(1920,1080),fill((lerp(1,.24,n),lerp(1,.26,n),lerp(1,.62,n),1),blend=sk.BlendMode.kMultiply))
        if u>0:
            q=random.Random(int(t*24))
            for i in range(7): yy=q.uniform(0,1080); c.drawRect(sk.Rect.MakeXYWH(q.uniform(-200,900),yy,q.uniform(500,1700),q.uniform(1,5)),fill('ffffff',q.uniform(.10,.34)))
            yb=(t*900)%1400-200; c.drawRect(sk.Rect.MakeXYWH(0,yb,1920,90),fill('ffffff',.07))
    s.frame=f; s.sfx(.38,'record_scratch',-4); s.fade(D*10,D*10+1)

@shot('B02',"b01:It's-0.05")
def _(s):
    s.plate('kitchen_day_wide'); 
    y=s.actor('you',(-1.12,1.42,0),cast=TEE,layer=1,yaw=28,emo='happy',look='pop',pose='clasp'); follow(s,y,'head',partyhat,'top')
    p=s.actor('pop',(2.4,1.42,0),layer=1,yaw=-90,emo='gentle',look='you',jacket=True,pose='rest'); ground(s,y,p); p.walk(.05,'b01:gives-0.35',(.80,1.42,0),turn=-34)
    y.wob(.1,s.dur-.6,'bob',1.2,2.2); y.do('b01:grandpa',emo='wow',lean=5,dur=.3); y.do('b01:gives-0.3',emo='curious',lean=0)
    p.do('b01:gives-0.2',pose='chest2',emo='proud',dur=.35); s.push(1.02,1.16,.5,.52,.47,.53); s.light(dir=(-.62,-.72))

@shot('B03','b01:gives+0.12')
def _(s): # swing, flump
    s.plate('kitchen_day_wide',blur=4); s.light(dir=(-.62,-.72))
    y=s.actor('you',(-.42,.75,0),layer=1,cast=TEE,yaw=26,emo='curious',look='pop',pose='mid'); follow(s,y,'head',partyhat,'top',t1=.58)
    p=s.actor('pop',(.42,.75,0),layer=1,yaw=-30,emo='gentle',look='you',R=(10,4,26,'fist',0),L=(-4,8,30,'fist',0))
    k=.58; g=lambda t:smooth((t-.18)/(k-.18))
    p.do(.02,dur=.16,R=(14,-2,26,'fist',0),L=(4,2,28,'fist',0),lean=-5); p.do(.18,dur=.36,ease='smooth',R=(-30,30,24,'fist',0),L=(-14,34,30,'fist',0),lean=9,look=(-1,.4)); p.do(k,dur=.4,pose='hips',lean=0,emo='proud',look='you')
    def air(c,t):
        if t>=k: return
        hx,hy=y.point('head',t); a=p.point('handR',t); b=p.point('handL',t); m=((a[0]+b[0])/2,(a[1]+b[1])/2); u=s.ppm(*y.pos.at(t))/100; x=clamp((t-.42)/(k-.42)); 
        c.translate(lerp(m[0],hx,x*x),lerp(m[1]+18*u,hy-8*u,x*x)); c.rotate(-34*math.sin(math.pi*clamp((t-.12)/.42))); c.scale(u,u*lerp(1.05,.9,x)); drape(c,t,1,2)
    s.prop(air,'top'); follow(s,y,'head',lambda c,a,t:(c.translate(0,2-5*math.exp(-(t-k)*7)*math.cos((t-k)*22)),c.scale(1+.10*math.exp(-(t-k)*6)*math.cos((t-k)*20),1-.14*math.exp(-(t-k)*6)*math.cos((t-k)*20)),drape(c,t,1,2.6*math.exp(-(t-k)*2.2)+.35)),'top',t0=k)
    y.do(k,dur=.10,ease='out',crouch=.16,lean=4,pose='shrug'); y.do(k+.12,dur=.4,ease='back',crouch=0,lean=0); y.do(k+.55,dur=.3,pose='wide',yaw=-8); y.do(k+.95,dur=.3,yaw=22,pose='mid')
    s.sfx(k,'sigh_cloth'); s.shake(k,6,.25); s.cam(0,.5,.46,1.75); s.cam(0,.47,.46,1.95,dur=s.dur)

@shot('B04','b01:It#2-0.06')
def _(s): # wearing it: sniff left, sniff right … and the smell turns out to be literal
    s.plate('kitchen_day_wide',blur=8); X=(-.12,.45,0); s.light(dir=(-.62,-.72))
    y=s.actor('you',X,layer=1,cast=TEE,jacket=True,yaw=-6,emo='curious',look='down',R=(-8,2,22,'grip',0),L=(4,-40,6,'relax',0))
    y.do(.05,hroll=-9,hpitch=8,dur=.25); y.wob(.15,.75,'hpitch',3,5); y.do('b01:cough-0.25',R=(3,-32,16,'fist',0),hroll=0,hpitch=0,dur=.25,emo='suspicious'); y.do('b01:cough',R=(18,-6,30,'pinch',0),dur=.28,look=(-.7,-.2),emo='curious'); y.hold('b01:cough-0.05','R',lambda c,a,h,g:(c.translate(0,-5),c.scale(1.3,1.3),candy(c)))
    k='b01:burnt'; y.do(k+'-0.28',L=(3,-31,16,'fist',0),dur=.24,look=(.6,-.8),emo='suspicious'); y.do(k+'-0.02',L=(20,0,30,'pinch',0),dur=.26,ease='snap',look=(.75,-.05),emo='shock',lean=-5); y.hold(k+'-0.06','L',lambda c,a,h,g:(c.translate(0,-2),c.rotate(6+2*math.sin(a.q['t']*5)),toast(c,s=1.12)))
    h=y.point('handL',s.T(k)+.2); s.prop(crumbs(h[0],h[1]-20,s.T(k)+.02,16,34),'top'); y.do(k+'+0.55',emo='dry',look='cam',lean=0,dur=.2)
    s.cam(0,.475,.63,1.5); s.cam(0,.475,.63,1.62,dur=s.dur); s.sfx(k,'pop',-6); s.sfx('b01:cough','pop',-9)

@shot('B05','b02-0.12')
def _(s): # collar tug, pat on the pocket, the wink that the whole film hangs on
    s.plate('kitchen_day_wide',blur=5); s.light(dir=(-.62,-.72))
    y=s.actor('you',(-.40,.92,0),layer=1,cast=TEE,jacket=True,yaw=18,emo='curious',look='pop',pose='rest',R=(16,-14,22,'pinch',0),L=(6,-36,-8,'relax',0)); y.hold(0,'R',lambda c,a,h,g:toast(c)); 
    p=s.actor('pop',(.30,.90,0),layer=1,yaw=-36,emo='warm',look='you',pose='rest'); p.do(.05,dur=.35,R=(-14,-2,38,'grip',0),lean=8); p.do("b02:good",dur=.10,R=(-14,-7,38,'grip',0)); p.do("b02:good+0.12",dur=.12,R=(-14,-1,38,'grip',0)); y.wob("b02:good",s.T("b02:good")+.4,'sway',1.6,4)
    k='b02:Pays'; p.do(k+'-0.25',dur=.28,at=(.25,.88,0),R=(3,-33,42,'flat',0),look=(-.8,-.8),lean=13); 
    for i in(0,1): p.do(s.T(k)+.08+i*.26,dur=.08,ease='out',R=(4,-26,40,'flat',0)); p.do(s.T(k)+.18+i*.26,dur=.08,ease='in',R=(3,-33,42,'flat',0)); s.sfx(s.T(k)+.24+i*.26,'sigh_cloth',-4)
    p.do('b02:itself-0.05',look='you',emo='smug',dur=.25); p.do('b02:itself+0.5',look='cam',dur=.25,hyaw=8); y.do(k+'+0.1',look=(.2,-.8),emo='happy',dur=.3); y.do('b02:itself',look='pop',emo='curious',dur=.3)
    s.cam(0,.5,.50,1.75); s.cam(k+'-0.2',.49,.66,1.85,dur=.6); s.cam('b02:itself',.51,.50,2.05,dur=1.0)

@shot('B06','b03-0.08')
def _(s): # shrug, he walks off happy; Pop stays, bites the toast and keeps looking at the pocket
    s.plate('kitchen_day_wide',blur=2); s.light(dir=(-.62,-.72))
    y=s.actor('you',(-.40,.92,0),layer=1,cast=TEE,jacket=True,yaw=8,emo='dry',look='cam',L=(14,-14,26,'pinch',0)); p=s.actor('pop',(.40,1.0,0),layer=1,yaw=-34,emo='warm',look='you',pose='rest')
    y.hold(0,'L',lambda c,a,h,g:toast(c)); y.do('b03:just-0.1',pose='shrug',emo='smug',dur=.3); y.do('b03:just-0.1',L=(20,-10,28,'pinch',0),dur=.3)
    k=s.T('b03:old')-.15; p.do(k-.25,R=(-26,-4,38,'pinch',0),dur=.28,lean=8,look=(-.7,-.3)); y.hold(k+.05,'L',None); p.hold(k+.05,'R',lambda c,a,h,g:toast(c,bite=0 if a.q['t']-s.t0<k+.62 else 3)); y.do(k+.08,look=(.9,0),L=(4,-14,24,'open',-30),emo='curious',dur=.2)
    p.do(k+.12,R=(-6,6,22,'pinch',0),dur=.34,lean=0,emo='proud',look='cam'); p.do(k+.55,mopen=.7,dur=.06); p.do(k+.63,mopen=0,dur=.05); s.sfx(k+.62,'crinkle2'); p.wob(k+.8,s.dur+1,'mopen',.16,3.4); p.do(k+.70,R=(4,-12,26,'pinch',0),dur=.25)
    h=p.point('handR',k+.6); s.prop(crumbs(h[0]+8,h[1]-22,k+.62,18,26,seed=4),'top'); y.do(k+.72,emo='disgust',dur=.2,look='pop',lean=-4)
    s.cam(0,.49,.53,1.55); s.cam(0,.50,.53,1.66,dur=s.dur)


# ------------------------------------------------------------ helpers, part 2
def bighand(c,x,y,ang,L,k=13,shape='grip',h='R',sleeve='d9822b',cuff='fbf1dc',length=60,prop=None):
    """insert-size hand with a jacket cuff, pointing along ang (rad)"""
    A=Actor('you'); A.B={'cy':0.}; A.L=L; A.c=c; A.I=Ink(c,L,1.2); A.q={'t':0}; c.save(); c.translate(x,y); c.scale(k,k); d=V(math.cos(ang),math.sin(ang)); n=V(-d[1],d[0])
    p=limb([tuple(-d*length),tuple(-d*2)],[8.5,6.4]); A.I.body(p,sleeve,4.5); c.save(); c.clipPath(p,True); [c.drawPath(poly([tuple(-d*length+n*i*2),tuple(-d*2+n*i*1.6)],False),stroke(mix(sleeve,INK,.2),.5,.5)) for i in range(-4,5)]; c.restore()
    A.I.body(limb([tuple(-d*3),tuple(-d*.6)],[7.2,7.0]),cuff,3); A.hand(d*2.2,ang,HAND[shape],h,prop); c.restore()
def subshot(s,fn): return Shot(dict(name=s.name+'_in',fn=fn),s.t0,s.t1)   # a picture inside the picture (TV, split screen)
def lump(c,w,t,j=0.,bub=0.,g=0.):
    """the chicken. Allegedly. j = jiggle amount"""
    P=[]; 
    for i in range(14):
        a=i/14*2*math.pi; r=1+.08*math.sin(i*2.4+1)+.05*math.sin(i*5.1)+j*.10*math.sin(t*19+i*1.35); P.append((math.cos(a)*w*.5*r*(1+j*.05*math.sin(t*23)),math.sin(a)*w*.36*r))
    p=spline(P); q=sk.Path(p); q.offset(w*.03,w*.07); c.drawPath(q,fill('1c0f3c',.45,blur=w*.03)); c.drawPath(p,stroke(INK,w*.034)); c.drawPath(p,fill('cbb59a')); c.save(); c.clipPath(p,True)
    k=sk.Path(); k.addOval(sk.Rect.MakeLTRB(-w*.62,-w*.52,w*.34,w*.22)); c.save(); c.clipPath(k,sk.ClipOp.kDifference,True); c.drawPath(p,fill((.74,.62,.78,1),blend=sk.BlendMode.kMultiply)); c.restore()
    r=random.Random(3); [c.drawCircle(r.uniform(-.4,.4)*w,r.uniform(-.26,.26)*w,r.uniform(.008,.022)*w,fill('9c8468')) for _ in range(16)]; c.drawPath(spline([(-w*.30,-w*.14),(-w*.18,-w*.24),(0,-w*.27),(w*.10,-w*.25)],False),stroke('fff6e2',w*.035,.8)); c.restore()
    if bub>0: c.drawCircle(w*.12,-w*.06,w*.10*bub,stroke(INK,w*.018)); c.drawCircle(w*.12,-w*.06,w*.10*bub,fill('dfcdb4')); c.drawCircle(w*.09,-w*.09,w*.025*bub,fill('ffffff',.9))
def tray(c,a=None,h=None,ang=0,load='lump',w=34):
    y=2; p=poly([(-w*.5,y-5),(w*.5,y-5),(w*.56,y+3),(-w*.56,y+3)]); c.drawPath(p,stroke(INK,3)); c.drawPath(p,fill('e07a4a')); q=poly([(-w*.44,y-4),(w*.44,y-4),(w*.48,y+1.4),(-w*.48,y+1.4)]); c.drawPath(q,fill('f0a070')); PR.rr(c,-w*.56,y+3,w*1.12,2,.8,'c4602f',1.2)
    if load in('lump','both'): c.save(); c.translate(-3,-4.5); c.drawOval(sk.Rect.MakeLTRB(-9,0,9,5),stroke(INK,2)); c.drawOval(sk.Rect.MakeLTRB(-9,0,9,5),fill('fffaf0')); lump(c,12,a.q['t'] if a else 0,.35); c.restore()
    if load=='salad': c.save(); c.translate(0,-3); salad(c); c.restore()
def salad(c):
    c.drawPath(spline([(-9,-3),(-6,5),(0,6),(6,5),(9,-3)],True,.15),stroke(INK,2.6)); r=random.Random(2)
    for x,y,q,col in((-5,-5,4.4,'5a9a4a'),(0,-7,5,'7cc05a'),(5,-5,4.6,'4f8a4a'),(-2,-4,3,'9bd46a')): p=spline([(x+math.cos(k*.7)*q*(1+.18*(k%2)),y+math.sin(k*.7)*q*(1+.18*(k%2))) for k in range(9)]); c.drawPath(p,stroke(INK,1.8)); c.drawPath(p,fill(col))
    for x in(-3.5,3): c.drawCircle(x,-6.6,1.9,stroke(INK,1.4)); c.drawCircle(x,-6.6,1.9,fill('e8443a'))
    c.drawPath(spline([(-9,-3),(-6,5),(0,6),(6,5),(9,-3)],True,.15),fill('8fc0ea'))
def sladle(c,a=None,h=None,ang=0): c.save(); c.rotate(12); PR.rr(c,-1,-24,2,27,.9,'dfe4ee',1.1); q=sk.Path(); q.addArc(sk.Rect.MakeLTRB(-6,-31,6,-19),0,180); q.close(); c.drawPath(q,stroke(INK,2.6)); c.drawPath(q,fill('cfd6e6')); c.restore()
def book(c,a=None,h=None,ang=0,flags=0,w=15,col='3f6fb5',open_=0):
    hh=w*1.32; c.save(); c.translate(0,-hh*.36); r=random.Random(7)
    if flags:
        for i in range(flags): y=-hh*.42+i*hh*.84/flags; PR.rr(c,w*.42,y,w*r.uniform(.16,.34),hh*.05,.3,('ffd95a','ff8a9b','7fd0c4','ffb35a')[i%4],.7)
        for i in range(4): c.save(); c.translate(-w*.34+i*w*.22,-hh*.5); c.rotate((i-1.5)*5); PR.rr(c,-w*.05,-w*r.uniform(.12,.26),w*.10,w*.3,.3,('ff8a9b','ffd95a','7fd0c4','ffb35a')[i],.7); c.restore()
    PR.rr(c,-w*.46,-hh*.47,w*.98,hh*.96,.6,'fff6e2',1.2); PR.rr(c,-w*.5,-hh*.5,w,hh,.8,col,1.4); c.drawRect(sk.Rect.MakeXYWH(-w*.5,-hh*.5,w*.13,hh),fill(mix(col,INK,.3)))
    c.drawCircle(w*.07,-hh*.08,w*.25,fill('ffd95a')); c.drawPath(poly([(-w*.18,hh*.16),(w*.32,hh*.16)],False),stroke('fff6e2',w*.05,.8)); c.drawPath(poly([(-w*.10,hh*.27),(w*.24,hh*.27)],False),stroke('fff6e2',w*.04,.7)); c.restore()
def layered(s,groups):
    """[(actors, 'fg' suffix or None), …] back to front: people between several foreground plates"""
    base=next((d for d in(f'{W}/plates',f'{W}/build/b',f'{W}/build/la') if os.path.exists(f'{d}/{s.pname}.json')),W); s.fg=[]
    for A,_ in groups:
        for a in A: a.layer=7
    def f(c,t):
        L=s.getlight(t)
        for A,suf in groups:
            for a in A: s.drawactor(c,a,t,L)
            p=f'{base}/{s.pname}{suf}.png'
            if suf and os.path.exists(p):
                q=sk.Paint(); 
                if s.blur: q.setImageFilter(sk.ImageFilters.Blur(s.blur,s.blur,sk.TileMode.kDecal))
                c.drawImageRect(load(p),sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),q)
    s.prop(f,'front')
# ============================================================ IT'S CHICKEN
@shot('B07','b04-0.10')
def _(s): # the queue moves up one step: his turn
    s.plate('cafe_counter'); d=s.actor('dot',(-.2,1.15,.14),yaw=0,emo='bored',look=(.4,-.4),R=(10,-10,30,'grip',0)); d.hold(0,'R',sladle)
    Y=(-1.05,-.35,0); q=s.actor('x1',(.15,-.35,0),cast=crowd_look(4),layer=1,yaw=40,emo='sad',look='down',pose='holdboth'); q.hold(0,'L',tray); q.walk(-.3,1.3,(3.0,-.5,0))
    y=s.actor('you',(-2.15,-.5,0),layer=1,yaw=50,emo='worried',look=(.6,-.5),pose='holdboth'); y.hold(0,'L',lambda c,a,h,g:tray(c,a,h,g,'')); y.walk(.0,.98,Y,turn=26); ground(s,q,y); y.do('b04:cafeteria',look='x1',dur=.3)
    d.do('b04:cafeteria+0.2',look='you',emo='dry',dur=.25); d.do('b04:cafeteria+0.3',R=(16,8,26,'grip',0),dur=.25); s.push(1.08,1.2,.47,.52,.45,.52); s.sfx(0,'cafeteria_ambience',-14)

@shot('B08','b05-0.50')
def _(s): # splat. jiggle. poke. something exhales.
    s.plate('cafe_tray'); M=s.mark('lump'); x,y=s.project(*M); u=s.ppm(*M) if s.ppm(*M)>300 else abs(s.project(M[0]+1,M[1],M[2])[0]-x); w=.135*u; h=.30; j=lambda t:math.exp(-(t-h)*2.6)*2.2 if t>=h else 0
    pk=s.T('b05:What')+.35; g=lambda t:max(j(t),math.exp(-(t-pk)*3)*1.6 if t>=pk else 0)
    def f(c,t):
        c.save(); c.translate(x,y+w*.07); c.scale(1.08,1.12)
        if t<h: v=(h-t)/h; c.translate(0,-(v*v)*u*.55); c.scale(1+v*.7,1+v*.9)
        else: q=math.exp(-(t-h)*9)*math.cos((t-h)*30); c.scale(1+.34*q,1-.30*q)
        lump(c,w,t,.12+g(t),clamp((t-pk-.45)/.35)*(t<pk+.92)); c.restore()
    s.prop(f,'mid'); s.prop(crumbs(x,y,h,12,w*.45,5,('cbb59a','b09a7e'),g=9000),'mid')
    L=s.getlight(0)
    def fork(c,t):
        k=smooth((t-pk+.35)/.3)-.35*smooth((t-pk-.05)/.12)+.0; X=lerp(PW*.95,x+w*.95,k); Y=lerp(PH*1.12,y+w*.62,k); c.save(); c.translate(X,Y); c.rotate(-52); 
        z=w/19; [PR.rr(c,(-1.9+i*1.25)*z,-13*z,.8*z,7*z,.3*z,'dfe4ee',.25*z) for i in range(4)]; PR.rr(c,-2.2*z,-7*z,4.6*z,3.4*z,1.4*z,'dfe4ee',.25*z); PR.rr(c,-.7*z,-4*z,1.5*z,16*z,1*z,'dfe4ee',.25*z); c.restore(); bighand(c,X+w*.40,Y+w*.34,math.radians(-138),s.getlight(t),w/40,'grip')
    s.prop(fork,'top'); s.sfx(h,'money_thud',-3); s.sfx(pk+.9,'pop',-6); s.shake(h,9,.3); s.cam(0,x,y,1.25); s.cam(0,x+w*.1,y+w*.05,1.6,dur=s.dur)

@shot('B09','b06-0.12')
def _(s):
    s.plate('cafe_cu_dot'); d=s.actor('dot',(-.22,1.35,.24),yaw=-10,emo='bored',look=(-.45,-.25),R=(12,-6,30,'grip',0)); d.hold(0,'R',sladle)
    d.wob(0,s.T('b06')-.02,'mopen',.12,2); d.do('b06:chicken+0.3',look='cam',emo='dry',dur=.25); d.do('b06.end+0.05',lid=.72,dur=.2); s.cam(0,.5,.5,1.12); s.cam(0,.5,.5,1.2,dur=s.dur)

def slip(s,y,k,v,hand='R',w=18,burst=True):
    """dip into the pocket and come up with a bill at time k"""
    y.do(k-.24,R=(2,-33,14,'fist',0),dur=.18,look='down'); y.hold(k-.03,hand,PR.held_bill(v,w)); s.sfx(k-.2,'crinkle1',-2)
@shot('B10','b07-0.10')
def _(s):
    s.plate('cafe_counter',blur=4); k=s.T('b07:Crinkle')
    y=s.actor('you',(-.55,-.60,.16),layer=1,yaw=12,emo='suspicious',look=(.5,.1),L=(-4,-24,26,'grip',0),R=(-2,-24,24,'grip',0)); y.hold(0,'L',tray)
    y.do(k+.03,bulge=.8,dur=.14,ease='snap',look='down',emo='curious'); p=y.point('pocket',k+.2); s.prop(lambda c,t:PR.burst(c,*p,t-k,r=85,n=10),'top')
    a=s.T('b07:One')-.05; slip(s,y,a,1); y.do(a,R=(20,-4,30,'pinch',0),bulge=0,dur=.25); y.do(a+.05,look=(-.6,-.1),emo='wow',dur=.2); y.do('b07:dollar+0.25',look=(.7,.15),emo='suspicious',dur=.25)
    s.cam(0,.44,.58,1.4); s.cam(0,.44,.58,1.55,dur=s.dur)

@shot('B11','b08-0.14')
def _(s): # detective work
    s.plate('cafe_counter',blur=9); y=s.actor('you',(-.30,-1.0,.22),layer=1,yaw=24,emo='suspicious',look=(.4,.12),R=(-8,0,24,'grip',0),L=(-14,-22,20,'flat',0)); y.hold(0,'R',PR.held_bill(1,15)); y.do(0,dur=s.dur*.8,lean=13,hroll=-7); y.do('b08:though',lid=.62,browd=10,dur=.25); y.do('b08.end+0.1',look='cam',dur=.12); y.do('b08.end+0.3',look=(.4,.12),dur=.12)
    s.cam(0,.46,.55,1.35); s.cam(0,.47,.57,1.5,dur=s.dur)

@shot('B12','b09-0.12')
def _(s): # honey over a bear trap: she smiles, leans in, the light leaves
    s.plate('cafe_cu_dot'); k=s.T('b09:hon'); sh=lambda t:smooth((t-k+.25)/.5); b=s.L0['dir']
    d=s.actor('dot',(-.22,1.35,.24),yaw=-6,emo='happy',look=(-.35,-.1),R=(2,-14,30,'grip',0),L=(-8,-22,30,'open',0)); d.hold(0,'R',sladle); d.do(k-.25,lean=16,emo='grin',eye=1.15,lid=.05,look='cam',dur=.5); d.do(k+.1,hroll=9,dur=.35); d.do(k+.05,R=(-6,-20,34,'grip',0),dur=.12,ease='in'); s.sfx(k+.15,'pop',-8)
    s.light(fn=lambda t:dict(dir=(lerp(b[0],.15,sh(t)),lerp(b[1],.95,sh(t))),tint=tuple(lerp(1,v,sh(t)) for v in(.86,.80,.98))))
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,560),1000,[sk.Color(20,6,50,0),sk.Color(20,6,50,int(190*sh(t)))],[.35,1]))),'screen')
    s.cam(0,.5,.5,1.12); s.cam(k-.3,.5,.54,1.36,dur=s.dur-k+.3,ease='out')

@shot('B13','b10-0.10')
def _(s): # two bills up, chicken goes to the next in line, salad acquired
    s.plate('cafe_counter'); d=s.actor('dot',(-.2,1.15,.14),yaw=-16,emo='smug',look='you',R=(12,-8,28,'grip',0)); d.hold(0,'R',sladle); Y=(-.62,-.42,.06)
    y=s.actor('you',Y,layer=1,yaw=14,emo='smug',look=(-.5,-.1),R=(20,0,28,'pinch',0),L=(-2,-17,28,'grip',0)); y.hold(0,'R',PR.fan((1,1),18)); y.hold(0,'L',tray); q=s.actor('x2',(-1.36,-.26,.04),cast=crowd_look(9),layer=1,yaw=44,emo='happy',look=(.6,.1),pose='holdboth'); q.hold(0,'L',lambda c,a,h,g:tray(c,a,h,g,'')); ground(s,q,y)
    k=s.T('b10:You')-.05; y.do(k-.3,R=(2,-33,14,'fist',0),dur=.25,emo='dry',look='x2'); y.hold(k-.1,'R',None); y.do(k,yaw=-42,L=(4,-16,42,'grip',0),dur=.35); y.hold(k+.42,'L',None); y.do(k+.45,L=(6,-40,6,'relax',0),yaw=4,dur=.3); q.hold(k+.42,'L',tray); q.do(k+.5,look='down',emo='curious',dur=.2); q.do(k+.85,emo='disgust',lean=-7,dur=.25)
    y.do(k+.55,R=(-2,-14,28,'flat',0),look=(-.2,-.8),emo='proud',dur=.3); y.hold(k+.62,'R',lambda c,a,h,g:(c.translate(3,-3),c.scale(1.25,1.25),salad(c))); d.do(k+.6,look='x2',emo='grin',dur=.25); s.sfx(k+.4,'pop',-10)
    s.cam(0,.38,.55,1.2); s.cam(0,.385,.55,1.26,dur=s.dur)

# ============================================================ LAST LAP
def runner(s,n,seed,at,**k): 
    L=crowd_look(seed); L.outfit='tee'; L.top=['e2574c','4b7fd0','f0a63a','4f9d5a'][n%4]; L.inner=L.top; return s.actor(f'r{n}',at,cast=L,**{**dict(emo='happy',pose='run'),**k})
def faceplant(s,a,t,side=1,bounce=1):
    """keel over around the feet: slow tip, fast fall, one bounce"""
    t=s.T(t); a.do(t-.18,dur=.2,crouch=.14); a.do(t,dur=.5,ease='in',rot=side*91,crouch=.05); a.do(t+.5,dur=.09,ease='out',rot=side*84); a.do(t+.59,dur=.10,ease='in',rot=side*91); a.do(t+.3,dur=.2,R=(24,20,6,'open',0),L=(24,20,6,'open',0)); 
    x,y,ppm,_=a.root(t+.5); hx=x+side*ppm*.95; s.prop(dust(hx,y+ppm*.03,t+.49,ppm*.30),'mid'); s.sfx(t+.49,'money_thud',-6); a.shadow=0
    s.prop(lambda c,u:c.drawOval(sk.Rect.MakeLTRB(x+min(0,side*ppm*1.75),y-ppm*.10,x+max(0,side*ppm*1.75),y+ppm*.14),fill('1c0f3c',.40*clamp((u-t)/.5),blur=ppm*.05)),'back')
def dust(x,y,t0,w,n=9,col='f3d9c4',seed=3):
    r=random.Random(seed); P=[(r.uniform(-1,1),r.uniform(.1,.5),r.uniform(.2,.42)) for _ in range(n)]
    def f(c,t):
        u=(t-t0)/.6
        if not 0<=u<1: return
        for a,b,q in P: c.drawCircle(x+a*w*(.4+1.3*(1-(1-u)**2)),y-b*w*(1-(1-u)**2),w*q*(.6+.8*u)*.7,fill(col,.55*(1-u)))
    return f
def whistle(c,a,t): 
    c.drawPath(spline([(-9,-6),(-4,4),(0,9),(4,4),(9,-6)],False),stroke(INK,1.6)); c.drawCircle(0,11,3.4,stroke(INK,2.2)); c.drawCircle(0,11,3.4,fill('ffd95a')); PR.rr(c,0,7.6,6.5,3,1,'ffd95a',1.1)

@shot('B14','b11-0.12')
def _(s):
    s.sfx(.05,'whistle_coach',-6); s.plate('bleach_track'); s.light(dir=(-.75,-.6),tint=(1,1,1))
    c=s.actor('coach',(-1.55,-7.75,0),yaw=-48,emo='yell',look=(-.5,0),pose='cheer'); follow(s,c,'chest',whistle); c.jump(.18,.10,.32); c.wob(0,s.dur,'bob',1.2,3)
    for i,(x,y,sd) in enumerate(((7.2,-4.9,11),(8.6,-6.9,12),(9.4,-3.6,13),(7.9,-5.6,17))):
        a=runner(s,i,sd,(x,y,0),emo='happy'); a.walk(-.4,2.6,(x-9.2,y-.15,0),run=True)
    y=s.actor('you',(6.4,-6.2,0),emo='grin',pose='run'); y.walk(-.4,2.6,(-2.8,-6.5,0),run=True)
    s.push(1.10,1.24,.60,.5,.62,.5)

@shot('B15','b12-0.10')
def _(s): # they collapse forward in relief … and have to start again
    s.plate('bleach_track',blur=1.5); s.light(dir=(-.75,-.6),tint=(1,1,1)); k='b12:this'
    c=s.actor('coach',(-1.7,-7.85,0),yaw=-42,emo='grin',look=(-.6,0),pose='hips'); follow(s,c,'chest',whistle)
    c.do('b12-0.02',emo='nervous',dur=.2,pose='mid',look=(-.6,-.1)); c.do(k+'-0.1',emo='yell',pose='pointup',dur=.25,lean=-3); c.do('b12:lap-0.05',pose='cheer',emo='grin',dur=.25)
    for i,(x,y,sd) in enumerate(((3.4,-4.6,11),(5.4,-6.75,12),(6.6,-3.6,13),(4.4,-5.35,17))):
        a=runner(s,i,sd,(x,y,0),emo='worried',sweat=1); a.walk(-.3,4.4,(x-9.4,y-.5,0),run=True); a.do(s.T(k)+.12+i*.07,emo='cry' if i==1 else 'tired',lean=10,hroll=(-12,10,14,-9)[i],dur=.4)
    y=s.actor('you',(4.4,-6.0,0),emo='tired',pose='run'); y.walk(-.3,4.4,(-5.0,-6.2,0),run=True); y.do(s.T(k)+.25,emo='suspicious',look='coach',dur=.3); b=s.T(k)+.35; y.do(b,bulge=1,dur=.15); s.sfx(b,'crinkle1',-6)
    s.cam(0,.60,.52,1.28); s.cam(0,.60,.52,1.42,dur=s.dur)

@shot('B16','b13-0.10')
def _(s): # voice cracks: hand on heart, and behind him they go down like bowling pins
    s.plate('bleach_track',blur=5); s.light(dir=(-.75,-.6),tint=(1,1,1))
    c=s.actor('coach',(-3.0,-7.15,0),yaw=8,emo='yell',look=(-.3,0),pose='cheer'); follow(s,c,'chest',whistle)
    c.do('b13:I',emo='scared',sweat=1,mopen=.7,pose='self',dur=.28,look='cam',lean=8); c.tremble('b13:swear',s.dur,.7); c.do('b13:mother-0.05',emo='cry',tear=.4,R=(-15,-13,16,'flat',0),L=(22,30,12,'flat',0),dur=.28,lean=-3,hpitch=-6); c.do('b13.end',emo='frozen',look=(.9,.2),dur=.2)
    for i,(x,y,sd,t,sg) in enumerate(((2.4,-5.0,11,.35,-1),(2.9,-7.5,12,.9,1),(1.0,-5.75,13,1.5,-1))):
        a=runner(s,i,sd,(x+3.0*(t+.3),y,0),emo='tired',sweat=1); a.walk(-.3,t,(x,y,0),run=True); a.do(t-.4,emo='sleepclosed',dur=.2); faceplant(s,a,t+.06,sg)
    s.cam(0,.60,.47,1.25); s.cam('b13:mother-0.1',.60,.47,1.55,dur=.45,ease='back')

@shot('B17','b14-0.08')
def _(s): # jogs in, bends over, the pocket pays out like a slot machine
    s.plate('bleach_track',blur=2.5); s.light(dir=(-.75,-.6),tint=(1,1,1)); X=(-1.9,-6.75,0)
    for i,(x,y,sd,sg) in enumerate(((3.1,-5.3,11,-1),(3.4,-7.3,12,1),(1.7,-5.9,13,-1))):
        a=runner(s,i,sd,(x,y,0),emo='sleepclosed',R=(24,20,6,'open',0),L=(20,24,6,'open',0),rot=sg*91); a.shadow=0; px,py=s.project(x,y,0); q=s.ppm(x,y); s.prop(lambda c,t,px=px,py=py,q=q,sg=sg:c.drawOval(sk.Rect.MakeLTRB(px+min(0,sg*q*1.75),py-q*.1,px+max(0,sg*q*1.75),py+q*.14),fill('1c0f3c',.4,blur=q*.05)),'back'); a.wob(0,9,'bob',1.5,1.6+.2*i)
    y=s.actor('you',(1.0,-6.45,0),emo='tired',pose='run',sweat=.8); y.walk(-.3,.55,X,run=True,turn=12); y.wob(.7,s.dur,'bob',1.6,1.9)
    k1,k2=s.T('b14:dollar'),s.T('b14:dollar#2'); up=dict(lean=0,R=(19,-6,30,'pinch',0),mopen=0.)
    y.do(k1-.18,R=(1,-33,14,'fist',0),dur=.15); y.do(k1,dur=.22,look=(-.55,-.2),emo='curious',bulge=.3,**up); y.do(k2-.2,R=(1,-33,14,'fist',0),dur=.16,look='down'); y.do(k2,dur=.2,look=(-.55,-.2),emo='smug',**up)
    y.hold(k1-.05,'R',PR.held_bill(1,18)); y.hold(k2-.04,'R',PR.fan((1,1),18)); s.sfx(k1-.02,'crinkle1'); s.sfx(k2-.02,'crinkle1')
    for k in(k1,k2): p=y.point('handR',k+.15); s.prop(lambda c,t,k=k,p=p:PR.burst(c,p[0],p[1],t-k,r=70,n=9),'mid')
    s.cam(0,.62,.56,1.5); s.cam(0,.60,.54,1.75,dur=s.dur)

@shot('B18','b14:And-0.10')
def _(s): # the five comes out slowly; Coach checks the sky for lightning
    s.plate('bleach_track',blur=3); k=s.T('b14:mother')
    c=s.actor('coach',(-.9,-8.0,0),yaw=-10,emo='nervous',look='you',pose='clasp'); follow(s,c,'chest',whistle)
    y=s.actor('you',(-2.95,-6.95,0),yaw=14,emo='smug',look='down',R=(1,-33,14,'fist',0),L=(-6,-16,30,'grip',0)); y.hold(0,'L',PR.fan((1,1),17)); y.do(k-.42,R=(20,2,30,'pinch',0),dur=.5,ease='back',look=(-.6,-.05),emo='curious'); y.hold(k-.40,'R',PR.held_bill(5,19)); y.do(k+.25,yaw=34,look='coach',emo='dry',dur=.35)
    c.do(k+.15,look='up',emo='worried',dur=.25); c.do(k+.45,emo='scared',R=(16,34,8,'flat',0),L=(16,34,8,'flat',0),crouch=.16,dur=.18); s.sfx(k-.2,'crinkle1',-2); s.sfx(k+.3,'drums_neighbor',-10)
    sh=lambda t:smooth((t-k)/.5); s.light(fn=lambda t:dict(dir=(lerp(-.75,.2,sh(t)),-.7),tint=tuple(lerp(a,b,sh(t)) for a,b in zip((1.05,1.02,.96),(.78,.80,.95)))))
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill((lerp(1,.80,sh(t)),lerp(1,.83,sh(t)),lerp(1,.97,sh(t)),1),blend=sk.BlendMode.kMultiply)),'screen')
    s.cam(0,.62,.52,1.55); s.cam(0,.64,.52,1.68,dur=s.dur)



# ============================================================ TWENTY-SIX HANDS
@shot('B19','b15-0.12')
def _(s):
    s.plate('class_board'); b=s.actor('bell','bell',yaw=-4,emo='dry',look='cam',L=(28,10,8,'grip',0),R=(4,-30,14,'relax',0)); b.hold(0,'L',lambda c,a,h,g:book(c,w=17)); y=s.actor('you','bell_r',yaw=30,emo='smug',look='bell',pose='hips')
    b.do('b15:Bell',look='you',yaw=-26,emo='neutral',dur=.3); b.do('b15:makes',R=(14,-8,34,'point',0),dur=.3); y.do('b15:count-0.1',emo='bored',look='cam',pose='rest',dur=.25); y.do('b15:count',L=(6,0,34,'point',0),dur=.25); y.wob('b15:count+0.1',s.dur,'wristL',14,3); b.do('b15:hands',R=(4,-30,14,'relax',0),look='cam',yaw=6,dur=.3)
    s.push(1.08,1.2,.44,.54,.44,.54); s.sfx(0,'class_murmur',-14)

SEATS=[('r3_1',21,'dry'),('r3_2',22,'grin'),('r3_3',23,'happy'),('r3_4',24,'nervous'),('r3_5',25,'smug'),('r2_1',26,'frozen'),('r2_2',27,'grin'),('r2_3',31,'sleepclosed'),('r2_4',29,'nervous'),('r2_5',30,'proud'),('r1_1',32,'grin'),('r1_2',33,'frozen'),('r1_3',0,'gentle'),('r1_4',35,'nervous')]
def klass(s,up=None,lie=True,skip=()):
    """the whole class at their desks; up(i) = local time the hand goes up"""
    G={'1':[],'2':[],'3':[]}; Z={}
    for i,(m,sd,e) in enumerate(SEATS):
        if m in skip: continue
        X=s.mark(m+'_seat'); nm='nora' if sd==0 else 'z'+m; r=random.Random(sd+5); a=s.actor(nm,(X[0],X[1],0),cast=LOOKS['nora'] if sd==0 else crowd_look(sd),sit=X[2],yaw=r.uniform(-14,14)-X[0]*4,emo='blank' if e!='sleepclosed' else e,look='cam' if sd!=31 else 'down',R=(-6,-27,28,'flat',0),L=(-8,-25,30,'flat',0)); Z[m]=a; G[m[1]].append(a)
        if e=='sleepclosed': a.do(0,dur=.01,lean=34,hpitch=26,hroll=16)
        if up:
            k=up(i); hd='R' if (i*7)%3 else 'L'; v=(r.uniform(21,25),33+r.uniform(-1,5),2,r.choice(('open','flat','open','point')),r.uniform(-16,16))
            a.do(k-.12,dur=.12,crouch=0,lean=-3 if e!='sleepclosed' else 32); a.do(k,dur=.26,ease='back',**{hd:v}); 
            if e!='sleepclosed': a.do(k,emo=e,dur=.2); a.wob(k+.3,s.dur+1,'hand',0,1) if 0 else None
    layered(s,[(G['3'],'_fg'),(G['2'],'_fg2'),(G['1'],'_fg3')]); return Z
@shot('B20','b15:Who-0.08')
def _(s): # nobody breathes … then the wave of heroes
    s.plate('class_front'); k=s.T('b15:Twenty'); O=[0,3,1,4,2,2.6,.6,7.5,1.6,3.4,2.2,.3,5.2,1.1]; Z=klass(s,lambda i:k-.05+O[i]*.13)
    for i,(m,a) in enumerate(Z.items()):
        if a.name!='nora' and m!='r2_3': a.do(.35+i*.05,look=((-.8,0),(.8,0),(0,-.9),(.2,.9))[i%4],emo=('nervous','worried','curious','bored')[i%4],dur=.25); a.do(k-.12+i*.02,look='cam',dur=.2)
    n=Z['r1_3']; n.do(.1,look='down',emo='warm',dur=.2); n.hold(0,'L',lambda c,a,h,g:book(c,flags=7,w=15)); n.do(0,dur=.01,L=(-6,-18,30,'grip',0))
    s.cam(0,.5,.54,1.35); s.cam(0,.5,.52,1.22,dur=k); s.cam(k,.5,.5,1.06,dur=.6,ease='out'); s.sfx(k,'whoosh_soft',-4)

@shot('B21','b16-0.10')
def _(s): # the pocket goes like a ticket machine
    s.plate('class_board',blur=6); y=s.actor('you',(-.1,-.1,.34),layer=1,yaw=6,emo='curious',look='down',R=(5,-26,30,'flat',30),L=(5,-26,34,'flat',30)); k0=s.T('b16:make')-.35; N=17; P0=y.point('pocket',k0); H=y.point('handL',k0+.4); u=y.root(0)[2]/100
    y.do(k0,bulge=.6,dur=.1); y.wob(k0,k0+1.5,'sway',.5,12); y.do(k0+.1,emo='shock',dur=.12); y.do('b16:twenty',emo='grin',dur=.25); y.do('b16:dollars',look='cam',emo='smug',dur=.25); y.do(k0+1.5,bulge=0,dur=.2)
    def f(c,t):
        n=0
        for i in range(N):
            ti=k0+i*.085; q=(t-ti)/.34
            if q<0: continue
            if q>=1: n+=1; continue
            X=lerp(P0[0],H[0],q); Y=lerp(P0[1],H[1]-n*1.5*u,q)-4*q*(1-q)*(22+i%4*5)*u; c.save(); c.translate(X,Y); c.rotate(q*380*(1 if i%2 else -1)); c.scale(u,u*(.45+.55*abs(math.cos(q*7)))); PR.bill(c,1,16); c.restore()
        if n: 
            c.save(); c.translate(H[0],H[1]-2*u); c.scale(u,u)
            for i in range(n): c.save(); c.translate((i*37%7-3)*.35,-i*1.05); c.rotate((i*53%9-4)*1.3); c.scale(1,.42); PR.bill(c,1,17); c.restore()
            c.restore()
    s.prop(f,'top'); s.sfx(k0,'bills_flutter',-2); s.cam(0,.5,.55,1.25); s.cam(0,.5,.55,1.38,dur=s.dur)

@shot('B22','b17-0.12')
def _(s): # through the forest of lying hands to the one that isn't
    s.plate('class_front',blur=1.5); Z=klass(s,lambda i:-2); n=Z['r1_3']; n.hold(0,'L',lambda c,a,h,g:book(c,flags=7,w=15)); n.do(0,dur=.01,emo='warm',L=(-6,-18,30,'grip',0),R=(24,28,4,'relax',0)); X=n.point('head',0)
    for m,a in Z.items():
        if a is not n and m!='r2_3': a.do(0,dur=.01,sweat=1)
    Z['r1_2'].do('b17:honest',look='nora',emo='nervous',dur=.25); Z['r1_4'].do('b17:honest+0.15',look='nora',emo='shy',dur=.25); n.do("b17:Nora's",look=(-.15,.1),emo='gentle',dur=.3)
    s.cam(0,.5,.48,1.1); s.cam(.15,X[0],X[1]+40,2.05,dur=s.dur-.2,ease='smooth')

@shot('B23','b17:She-0.08')
def _(s):
    s.plate('class_cu'); n=s.actor('nora','r1_3_seat',yaw=-10,emo='warm',look='down',L=(-4,-14,30,'grip',0),R=(-2,-22,28,'flat',0)) if 0 else s.actor('nora',tuple(s.mark('r1_3_seat')[:2])+(0,),sit=s.mark('r1_3_seat')[2],yaw=-10,emo='warm',look='down',L=(2,-12,30,'grip',0),R=(-6,-26,28,'flat',0)); n.hold(0,'L',lambda c,a,h,g:book(c,flags=9,w=19))
    n.do('b17:read',look='cam',emo='proud',dur=.25); n.do('b17:twice-0.12',R=(14,24,20,'peace',0),dur=.25); n.nod('b17:twice',1,6); s.cam(0,.5,.52,1.12); s.cam(0,.5,.5,1.22,dur=s.dur)

SK=dict(h=.74,head=26.5,torso=35,leg=38,sw=13.5,ww=13,arm=18.5); YOU7=like('you',outfit='tee',top='e8443a',inner='e8443a',**SK); NORA7=like('nora',**SK)
def pack(c,a,t,col='3f9fd0'): PR.rr(c,-9,-6,18,17,5,col,1.6); PR.rr(c,-6,2,12,7,2,mix(col,'ffffff',.2),1)
def street(s): 
    s.plate('street_wide'); a,b=s.project(0,0,0),s.project(1,0,0); return s
WALKY=None
@shot('B24','b17:lived-0.32')
def _(s): # second grade: two short people, two big backpacks, one very long explanation
    s.plate('street_wide',blur=2.5); A,B_=CROSS; walkers(s,A,B_,YOU7,NORA7,1.9,kid=True)
    near(s,1.3,.62,.74)
def WC(s,A,B): p,q=s.project(*A),s.project(*B); return ((p[0]+q[0])/2/PW,(p[1]+q[1])/2/PH-.08)
CROSS=((-1.85,-1.2,-.12),(-1.05,-4.9,-.12)) # straight over the road, towards us
def near(s,h,z0,z1): # follow the pair: figure height = z0..z1 of the frame
    y,n=[next(a for a in s.actors if a.name==k) for k in('you','nora')]
    for i,(t,z) in enumerate(((0,z0),(s.dur*.5,(z0+z1)/2),(s.dur,z1))):
        a,b=y.root(t),n.root(t); pm=(a[2]+b[2])/2; s.cam(max(0,t-s.dur*.5),(a[0]+b[0])/2,(a[1]+b[1])/2-pm*h*.5,1.2*z*1080/(pm*h),**(dict(dur=s.dur*.5,ease='lin') if i else {}))
def walkers(s,A,B,LY,LN,speed,kid=False):
    d=np.array(B)-np.array(A); D=np.linalg.norm(d); e=d/D; T=s.dur+.6; go=min(D,T*(.85 if kid else 1.15)); mid=(np.array(A)+np.array(B))/2; a=mid-e*go*.55; off=e*(.42 if kid else .55)
    y=s.actor('you',tuple(a+off),cast=LY,emo='happy',look=(.2,0)); n=s.actor('nora',tuple(a-off),cast=LN,emo='happy',look='you'); y.walk(-.3,T-.3,tuple(a+off+e*go)); n.walk(-.3,T-.3,tuple(a-off+e*go)); return y,n
@shot('B25','b17:and-0.10')
def _(s): # tenth grade: same pavement, same argument
    s.plate('street_wide',blur=2.5); A,B_=CROSS; y,n=walkers(s,A,B_,LOOKS['you'],LOOKS['nora'],1.2); k=s.T('b17:mad')
    n.hold(0,'R',lambda c,a,h,g:book(c,flags=7,w=16)); n.do(0,dur=.01,emo='angry',R=(4,0,30,'grip',0),L=(16,-6,24,'open',0))
    for i in range(6): n.do(.1+i*.34,dur=.13,R=(12,2,26,'grip',0),L=(18,6,22,'open',0)); n.do(.27+i*.34,dur=.11,ease='in',R=(4,-16,30,'grip',0),L=(14,-14,26,'claw',0))
    n.do(k,emo='yell',lean=6,dur=.2,browa=-14); y.do(0,dur=.01,emo='dry',look=(.3,.1)); y.nod(.5,3,7); y.do(k+.3,look='cam',emo='tired',dur=.25); near(s,1.75,.72,.95)

# ============================================================ THE EXPERIMENT
TVMAN=Look(h=1.08,hair='e9a23a',hairhi='ffe08c',style='swoop',outfit='blazer',top='e8443a',inner='fff6ee',skin='f6c89a',sw=19); WXMAN=Look(h=1.06,hair='3a2c4a',hairhi='6b5a88',style='swoop',outfit='blazer',top='3f6fb5',inner='fff6ee',skin='f6dcc0',sw=18)
TVQ=[(350,838),(586,836),(587,1009),(353,1021)]
def smilesun(c,r,t):
    for i in range(12): a=i/12*6.283+t*.6; c.drawPath(poly([(math.cos(a)*r*1.2,math.sin(a)*r*1.2),(math.cos(a+.13)*r*1.62,math.sin(a+.13)*r*1.62),(math.cos(a+.26)*r*1.2,math.sin(a+.26)*r*1.2)]),fill('ffb52e'))
    c.drawCircle(0,0,r,stroke(INK,r*.14)); c.drawCircle(0,0,r,fill('ffd95a')); [c.drawCircle(x*r*.34,-r*.12,r*.10,fill(INK)) for x in(-1,1)]; p=sk.Path(); p.addArc(sk.Rect.MakeLTRB(-r*.5,-r*.4,r*.5,r*.55),25,130); c.drawPath(p,stroke(INK,r*.09))
@shot('B26','b18-0.12')
def _(s): # holds his pocket open in front of the salesman. Come on. Pay up.
    s.plate('shop_wide',blur=1.2); kw=s.T('b18:pay')+.30
    def ad(q):
        q.color_bg('ff9d3a','e8443a'); q.vig=0; m=q.actor('tvman',cast=TVMAN,px=(1000,1700),ppm=900,yaw=14,emo='grin',look='cam',R=(18,6,26,'thumb',0),L=(12,-4,30,'flat',30),speaker='-'); m.wob(0,9,'bob',2.2,2.6); m.wob(0,9,'hroll',6,1.3)
        q.prop(lambda c,t:[c.drawPath(poly([(1152,650),(1152+math.cos(a+t)*2200,650+math.sin(a+t)*2200),(1152+math.cos(a+t+.2)*2200,650+math.sin(a+t+.2)*2200)]),fill('ffd95a',.75)) for a in np.arange(0,6.28,.4)],'back'); m.hold(0,'L',lambda c,a,h,g:(c.translate(0,-9),PR.rr(c,-8,-10,16,18,2,'7fd0c4',1.6),PR.rr(c,-6,-15,12,6,2,'3a3552',1.4),PR.sparkle(c,7,-12,8+3*math.sin(a.q['t']*9))))
    def wx(q):
        q.color_bg('8fd4ff','4fa4e8'); q.vig=0; q.prop(lambda c,t:(c.drawPath(spline([(-100,1050),(400,820),(900,1000),(1500,780),(2500,1000),(2500,1500),(-100,1500)],True),fill('6fc06a')),c.translate(1690,430),smilesun(c,200,t)),'back'); m=q.actor('wx',cast=WXMAN,px=(860,1650),ppm=880,yaw=30,emo='grin',look=(.8,.3),L=(34,16,14,'open',0),speaker='-'); m.wob(0,9,'bob',1.5,2.2); m.nod(.2,8,5)
    A,B_=subshot(s,ad),subshot(s,wx); m=sk.Matrix(); m.setPolyToPoly([sk.Point(0,0),sk.Point(1920,0),sk.Point(1920,1080),sk.Point(0,1080)],[sk.Point(*p) for p in TVQ]); fl=lambda t:.8+.2*math.sin(t*9)*math.sin(t*23)
    def tv(c,t):
        c.save(); c.concat(m); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeWH(1920,1080),150,170),True); sw=abs(t-kw)
        if sw<.07: c.drawRect(sk.Rect.MakeWH(1920,1080),fill('eef4ff'))
        else: (A if t<kw else B_).frame(c,t)
        for i in range(0,1080,45): c.drawRect(sk.Rect.MakeXYWH(0,i+(t*60)%45,1920,14),fill('100428',.16))
        c.drawPath(poly([(200,0),(800,0),(420,1080),(-100,1080)]),fill('ffffff',.08)); c.restore()
        c.drawOval(sk.Rect.MakeLTRB(180,980,1000,1230),fill('ffb060' if t<kw else '80c8ff',.20*fl(t),blur=60))
    s.prop(tv,'back'); 
    y=s.actor('you',(-.84,1.98,0),layer=1,yaw=-46,emo='curious',look=(-.7,-.35),R=(3,-26,20,'pinch',0),L=(-14,-31,20,'pinch',0),lean=16); ground(s,y); y.do(0,dur=.01,bulge=.35)
    s.light(fn=lambda t:dict(dir=(-.92,.25+.12*math.sin(t*13)),tint=tuple(lerp(.82,v,fl(t)) for v in((1.05,.92,.74) if t<kw else (.84,.95,1.10)))))
    y.do("b18:don't",emo='suspicious',dur=.25,look='down'); y.do("b18:don't+0.1",R=(8,-22,26,'pinch',0),dur=.12); y.do("b18:don't+0.24",R=(3,-28,20,'pinch',0),dur=.12); y.do("b18:pay-0.05",look='cam',emo='dry',dur=.18); y.do(kw+.12,look=(-.7,-.2),emo='curious',dur=.2)
    s.cam(0,640,850,1.85); s.cam(0,620,850,2.05,dur=kw,ease='smooth'); s.cam(kw,560,880,2.45,dur=.7); s.sfx(kw,'pop',-10)

def rain(c,t,n=130,seed=2,a=.5,splash=None):
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(-200,2100); sp=r.uniform(1500,2100); ph=r.uniform(0,1400); y=(t*sp+ph)%1400-200; L=r.uniform(40,90); c.drawPath(poly([(x-y*.10,y),(x-y*.10-L*.10,y+L)],False),stroke('dcebff',r.uniform(1.5,3.4),a*r.uniform(.4,1)))
def shades(c,a,t):
    for sg in(-1,1): x,y,z=a.rig.fpt(sg*21,-1,1.02); hx,hy,_=a.rig.info['head']; PR.rr(c,x-hx-8,y-hy-5,16,11,3.6,'1f1a3a',1.4); c.drawPath(poly([(x-hx-4,y-hy+3),(x-hx+1,y-hy-3)],False),stroke('9fb8ff',1.6,.8))
    A=a.rig.fpt(-14,1,1.02); B=a.rig.fpt(14,1,1.02); hx,hy,_=a.rig.info['head']; c.drawPath(poly([(A[0]-hx,A[1]-hy-1),(B[0]-hx,B[1]-hy-1)],False),stroke(INK,2.4))
def ringfloat(c,a,t):
    p=sk.Path(); p.addOval(sk.Rect.MakeLTRB(-31,2,31,24)); q=sk.Path(); q.addOval(sk.Rect.MakeLTRB(-17,6,17,15)); p=sk.Op(p,q,sk.PathOp.kDifference_PathOp); c.save(); c.clipRect(sk.Rect.MakeLTRB(-60,11,60,60)); c.drawPath(p,stroke(INK,3.2)); c.drawPath(p,fill('ff6a5a')); c.save(); c.clipPath(p,True); [c.drawPath(poly([(x-4,0),(x+4,0),(x+7,30),(x-1,30)]),fill('fff6ee')) for x in(-26,-8,10,27)]; c.drawOval(sk.Rect.MakeLTRB(-4,14,50,40),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore(); c.restore()
@shot('B27','b18:does-0.05')
def _(s): # sunny, he said
    s.plate('street_wide',grade=dict(sat=.45,tint=(.52,.60,.82),contrast=.95)); s.light(dir=(-.3,-.9),tint=(.86,.90,1.0),shade=(.70,.68,.88)); M=s.meta['marks']; A=M['walk2']; B_=M['walk3']; X=(.6,.6,0)
    y=s.actor('you',X,yaw=8,emo='dry',look='cam',R=(18,-26,16,'relax',0),L=(18,-26,16,'relax',0)); follow(s,y,'head',shades); follow(s,y,'chest',lambda c,a,t:(c.translate(0,14),ringfloat(c,a,t))); x,yy=s.project(*X); pm=s.ppm(*X)
    y.do('b18:weatherman+0.35',R=(4,-31,16,'pinch',0),hpitch=14,dur=.25); y.do('b18:weatherman+0.7',hpitch=0,R=(18,-26,16,'relax',0),dur=.25); r=random.Random(3); SP=[(r.uniform(-900,900),r.uniform(-.1,.25)*pm,r.uniform(0,1)) for _ in range(40)]
    def spl(c,t):
        for a,b,ph in SP: u=(t*2.3+ph)%1; c.drawOval(sk.Rect.MakeLTRB(x+a-22*u,yy+b-6*u,x+a+22*u,yy+b+6*u),stroke('dcebff',2.2,.6*(1-u)))
        h=y.point('head',t)
        for i in range(5): u=(t*3+i*.21)%1; c.drawPath(poly([(h[0]+(i-2)*pm*.10,h[1]-pm*.27),(h[0]+(i-2)*pm*(.10+.10*u),h[1]-pm*(.27+.16*math.sin(3.14*u)))],False),stroke('dcebff',3,.7*(1-u)))
    s.prop(spl,'top'); s.prop(lambda c,t:rain(c,t),'screen'); s.cam(0,x,yy-pm*.95,2.0*430/pm if pm else 2); s.cam(0,x,yy-pm*.98,2.2*430/pm,dur=s.dur)

def sandwich(c,a=None,h=None,g=0):
    p=poly([(-11,4),(11,4),(8,-9),(-9,-9)]); 
    for y,col,hh in((2,'e9b56a',4.2),(-1,'7cc05a',2),(-2.6,'e8443a',1.8),(-4.4,'ffd95a',1.6),(-9,'e9b56a',4.6)): PR.rr(c,-10,y,17,hh,1.6,col,1.2)
    for i in range(3): c.drawCircle(8.5,-8+i*4.8,3.6,fill((0,0,0,1),blend=sk.BlendMode.kClear)) if 0 else None
@shot('B28','b18:It#2-0.08')
def _(s): # exhibit A: your lunch, his face
    s.plate('cafe_counter',blur=6); k=s.T('b18:lying')
    c=s.actor('chase',(.42,-.30,.14),layer=1,yaw=-24,emo='nervous',look='you',sweat=0,R=(-4,-14,26,'grip',0),L=(16,-10,26,'open',-30)); c.hold(0,'R',sandwich); c.wob(0,k-.1,'mopen',.32,3.4); c.do(.25,R=(6,-30,-16,'grip',0),dur=.3); c.do(.5,emo='frozen',look=(.8,.4),dur=.25)
    follow(s,c,'head',lambda q,a,t:[(q.drawCircle(x,y,r,stroke(INK,.8)),q.drawCircle(x,y,r,fill(col))) for x,y,r,col in((-15,12,1.5,'e9b56a'),(-3,16,1.2,'e9b56a'),(-17,8,1.1,'7cc05a'),(-6,13,1.7,'e8443a'))],'top')
    y=s.actor('you',(-.58,-.30,.14),layer=1,yaw=30,emo='suspicious',look='chase',L=(6,-12,28,'pinch',0),R=(3,-36,5,'fist',0)); y.hold(0,'L',lambda c_,a,h,g:(PR.rr(c_,-7,-2,14,17,1,'c98f4a',1.6),c_.drawPath(poly([(-7,-2),(-4,1),(0,-2),(4,1),(7,-2)],False),stroke(INK,1.3))))
    y.do('b18:live',look='down',dur=.2); y.do('b18:human',look='chase',dur=.2,lean=5); c.do(k-.05,pose='shrug',emo='frozen',look='you',dur=.25); c.shake(k,2,13); s.sfx('b18:you+0.05','crinkle2'); y.do('b18:you+0.05',bulge=.8,dur=.14,ease='snap'); y.do('b18:you+0.22',look='cam',emo='smug',dur=.2); p=y.point('pocket',s.T('b18:you')+.1); s.prop(lambda c,t:PR.burst(c,*p,t-s.T('b18:you')-.05,r=80,n=10),'top')
    s.cam(0,.45,.57,1.4); s.cam(k-.1,.45,.57,1.55,dur=.5)

def phonebody(s,at=(-1.375,2.10,-.02),**k):
    y=s.actor('you',at,sit=.45,**k); y.hold(0,'R',PR.phone); return y
@shot('B29','b18:But-0.10')
def _(s):
    s.plate('kitchen_cu_l'); y=phonebody(s,yaw=10,emo='bored',look=(.5,.5),pose='call',L=(-10,-20,28,'fist',0),lean=6); y.do(.05,look=(.6,-.3),dur=.2); y.do('b18:phone',look='cam',emo='smug',hroll=-6,dur=.25); y.do('b18:counts',L=(-6,-30,20,'flat',0),dur=.2); s.cam(0,.5,.5,1.10); s.cam(0,.5,.5,1.2,dur=s.dur); s.sfx(.1,'phone_buzz',-12)

def headset(c,a,t):
    R=a.look.head; f=a.rig.fpt; hx,hy,_=a.rig.info['head']; E=f(-88,2,1.04); p=sk.Path(); p.addArc(sk.Rect.MakeLTRB(-R*1.06,-R*1.1,R*1.06,R*1.02),200,140); c.drawPath(p,stroke(INK,5)); c.drawPath(p,stroke('3a3a5a',2.6))
    x=(1 if math.sin(a.rig.B['hy'])<0 else -1)*R*.86; c.drawPath(spline([(x,2),(x*.9,R*.62),(x*.35,R*.80)],False),stroke(INK,3)); c.drawCircle(x*.35,R*.80,2.6,fill('3a3a5a')); c.drawOval(sk.Rect.MakeLTRB(x-6,-8,x+6,9),stroke(INK,2.8)); c.drawOval(sk.Rect.MakeLTRB(x-6,-8,x+6,9),fill('5a5a86'))
def callcentre(q):
    q.color_bg('2f8f9a','17505f'); q.vig=.1; q.L0.update(dir=(.6,-.7),rim='9fe8ff'); r=random.Random(4)
    B=[(r.uniform(0,PW),r.uniform(150,900),r.uniform(30,80),r.choice(('ffd95a','9fe8ff','ff9db5'))) for _ in range(16)]
    q.prop(lambda c,t:[c.drawCircle(x,y,k,fill(col,.26,blur=10)) for x,y,k,col in B]+[PR.rr(c,x,760,330,240,20,'123c48',0) for x in(120,620,1700)]+[PR.rr(c,x+20,780,290,190,14,'7fe0ea',0) for x in(120,620,1700)],'back')
    for i,(x,cl) in enumerate(((1290,'8a5a3c'),(1900,'2d2433'),(2160,'c98a3c'))):
        w=q.actor(f'w{i}',cast=like('rep',hair=cl,hairhi=mix(cl,'ffffff',.3),top=('3f8f7a','c9603a','4b7fd0')[i],style=('bun','bob','swoop')[i]),px=(x,1010+i%2*20),ppm=330,yaw=(14,-10,12)[i],emo='grin',look='cam',pose='rest',speaker='-',blur=2.2); w.wob(0,99,'mopen',.3,3+i*.7); w.wob(0,99,'hroll',4,.8+.1*i); follow(q,w,'head',headset,'mid')
    m=q.actor('rep',px=(1560,1760),ppm=960,yaw=-18,emo='happy',look='cam',R=(-10,-20,28,'grip',0),L=(14,-4,28,'open',-30)); follow(q,m,'head',headset); m.do('b19',emo='grin',lid=.42,dur=.15); m.wob('b19','b19.end','hroll',5,.9); m.do('b19:someone',L=(16,8,24,'thumb',0),dur=.25)
    m.do('b19.end+0.03',emo='bored',L=(-8,-22,30,'flat',0),dur=.12,hroll=0); m.do('b19.end+0.12',look='down',dur=.12)
def split(s,sub,line,u=lambda t:1.,sfx=True):
    """diagonal split: sub-picture on the right of a slanted ink line; u = 0..1 how far it has slid in"""
    def f(c,t):
        k=u(t); 
        if k<.01: return
        x0,x1=lerp(2300,line[0],k),lerp(2000,line[1],k); p=poly([(x0,-20),(2400,-20),(2400,1100),(x1,1100)]); c.save(); c.clipPath(p,True); c.translate(lerp(700,0,k),0); sub.frame(c,t); c.restore(); c.drawPath(poly([(x0,-20),(x1,1100)],False),stroke(INK,26)); c.drawPath(poly([(x0,-20),(x1,1100)],False),stroke('fff6ea',12))
    s.prop(f,'screen')
@shot('B30','b19-0.24')
def _(s): # diagonal split: her smile is on a script, his pocket is not
    s.plate('kitchen_cu_l'); y=phonebody(s,at=(-1.585,1.78,-.02),yaw=14,emo='suspicious',look=(.5,.1),pose='call',L=(-8,-26,24,'flat',0)); k=s.T('b19:help')
    y.do("b19:going",emo='curious',look=(.7,.2),dur=.25); y.do('b19:someone',emo='dry',look='cam',dur=.25); y.do(k,bulge=.9,dur=.14,ease='snap'); y.do(k+.12,look='down',emo='smug',dur=.2); s.sfx(k,'crinkle3')
    Q=subshot(s,callcentre); split(s,Q,(1120,800),lambda t:back(t/.28,.8)); s.sfx(0,'whoosh_fast',-8); s.cam(0,.66,.52,1.12); s.cam(0,.66,.52,1.2,dur=s.dur)

@shot('B31','b20-0.12')
def _(s): # pays; and then the hold music wins: afternoon, evening, night, asleep
    s.plate('kitchen_cu_l'); y=phonebody(s,yaw=8,emo='smug',look=(-.4,-.2),pose='call',L=(12,-2,30,'pinch',0)); y.hold(0,'L',PR.held_bill(5,20)); y.do('b20:bucks',look='cam',emo='grin',dur=.2); y.do('b20.end-0.05',look=(.6,.3),emo='bored',dur=.2,L=(-10,-22,28,'fist',0)); y.hold('b20.end+0.08','L',None)
    b=s.L0['dir']; s.light(fn=lambda t:dict(dir=(b[0]*math.cos(t*2.2),b[1]))); s.cam(0,.5,.5,1.12); s.cam(0,.5,.5,1.22,dur=s.dur); s.sfx(0,'crinkle1'); s.sfx(.35,'phone_hold_music',-12)
# ============================================================ SIXTY PERCENT
ALICE=crowd_look(41); ALICE.__dict__.update(style='bob',hair='7d4a2a',hairhi='b07a4a',outfit='sweater',top='f0a63a',fem=1,lash=1,skin='e3b088',sw=15,ww=12.8,h=1.0)
BOB=crowd_look(44); BOB.__dict__.update(style='flat',hair='2d2433',hairhi='5a4a66',outfit='cardigan',top='4b7fd0',inner='f4efe2',glasses=1,skin='f6dcc0',fem=0,lash=0,sw=17.5,ww=14.5,h=1.03,belly=1)
SCI=Look(h=1.07,hair='c0632e',hairhi='e88f4c',style='bun',outfit='labcoat',top='fbfbff',inner='8fc4c0',pants='394060',fem=1,lash=1,glasses=1,sw=15.5,ww=13,leg=55)
def clip(c,a=None,h=None,g=0):
    PR.rr(c,-7,-15,14,18,1,'a8693a',1.4); PR.rr(c,-5.8,-13,11.6,15,.5,'fffaf0',.8); PR.rr(c,-2.4,-16.4,4.8,2.8,.8,'cfd6e6',1)
    for i in range(5): c.drawPath(poly([(-4,-10+i*2.4),(3-(i*7%3),-10+i*2.4)],False),stroke('8f93ad',.8))
def cassette(c,w=14):
    h=w*.62; PR.rr(c,-w/2,-h/2,w,h,w*.06,'2f2a4a',1.4); PR.rr(c,-w*.36,-h*.30,w*.72,h*.42,w*.03,'ffd95a',.7)
    for sg in(-1,1): c.drawCircle(sg*w*.17,-h*.08,w*.075,fill('fff6ea')); c.drawCircle(sg*w*.17,-h*.08,w*.03,fill(INK))
def pair(s,**k):
    m=s.mark('left_seat'); a=s.actor('alice',(m[0],m[1],0),sit=m[2],cast=ALICE,yaw=52,speaker='-',**k.get('a',{})); m=s.mark('right_seat'); b=s.actor('bob',(m[0],m[1],0),sit=m[2],cast=BOB,yaw=-52,speaker='-',**k.get('b',{})); return a,b
def chat(a,t0,t1,hz=3.2,amp=.34): a.wob(t0,t1,'mopen',amp,hz); a.wob(t0,t1,'hpitch',2.5,hz*.5)
@shot('B32','b21-0.12')
def _(s): # two strangers, one camera, ten minutes
    s.plate('lab_wide'); a,b=pair(s,a=dict(emo='happy',look='bob',pose='lap'),b=dict(emo='neutral',look='alice',pose='lap')); d=s.actor('sci','stand',cast=SCI,yaw=-14,emo='curious',look='bob',R=(-6,-14,26,'pinch',0),L=(-8,-20,28,'grip',0),speaker='-'); d.hold(0,'L',clip); d.wob(0,s.dur,'wristR',16,3.1)
    m=s.T('b21:strangers'); chat(a,.05,m); a.do(.1,R=(10,-8,28,'open',-20),dur=.25); a.do(.7,R=(4,-16,28,'flat',0),dur=.25); a.do(m,pose='lap',emo='neutral',dur=.3); chat(b,m+.05,s.dur+1); b.do(m,emo='happy',L=(12,-6,28,'open',-20),dur=.25); b.do(m+.55,L=(16,4,24,'point',0),dur=.25); b.do(m+1.1,L=(8,-14,28,'flat',0),dur=.25); d.do(m+.1,look='alice',dur=.3)
    b_=s.L0['dir']; s.light(fn=lambda t:dict(dir=(b_[0]+.12*math.sin(t*1.1),b_[1]))); s.push(1.06,1.2,.5,.52,.5,.52)
@shot('B33','b21:About-0.12')
def _(s): # she swears she runs marathons; his head says yes while his hands say no
    s.plate('lab_wide',blur=2); a,b=pair(s,a=dict(emo='proud',look='bob',R=(4,-14,14,'fist',0),L=(4,-22,26,'fist',0)),b=dict(emo='suspicious',look='alice',pose='crossed')); k=s.T('b21:lied')
    for i in range(6): sg=i%2; a.do(.05+i*.2,dur=.18,R=(4,-12 if sg else -24,28 if sg else 2,'fist',0),L=(4,-24 if sg else -12,2 if sg else 28,'fist',0))
    chat(a,0,1.0); a.do(1.15,pose='hips',emo='smug',dur=.25); a.do(k+.25,emo='nervous',look=(-.7,.2),sweat=1,dur=.2); a.do(k+.6,look='bob',emo='grin',sweat=1,dur=.2)
    j=s.T('b21:sixty')+.1; b.do(j,emo='grin',pose='mid',dur=.25); chat(b,j,k+.4); b.nod(j+.1,4,11); [b.do(j+.12+i*.18,dur=.16,R=(18-14*(i%2),-8,28,'flat',0),L=(18-14*(i%2),-8,28,'flat',0)) for i in range(7)]; b.do(k+.35,look='cam',emo='frozen',dur=.2)
    s.cam(0,.5,.52,1.35); s.cam(0,.5,.52,1.5,dur=s.dur)
@shot('B34','b21:And-0.12')
def _(s): # tape night: faces lit by their own performance
    s.plate('lab_wide',blur=9,grade=dict(sat=.8,tint=(.46,.48,.72))); fl=lambda t:.5+.5*math.sin(t*7+2*math.sin(t*3.1)); s.light(fn=lambda t:dict(dir=(.05+.22*math.sin(t*5),.95),tint=(lerp(.74,.88,fl(t)),lerp(.84,.98,fl(t)),1.08),shade=(.50,.46,.74),rim=(1,.75,.5)))
    a=s.actor('alice',px=(860,1490),ppm=700,cast=ALICE,yaw=14,emo='happy',look=(.25,-.75),speaker='-',R=(-8,-20,24,'flat',0),L=(-8,-24,24,'flat',0)); b=s.actor('bob',px=(1440,1500),ppm=700,cast=BOB,yaw=-14,emo='happy',look=(-.25,-.75),speaker='-',R=(-8,-24,24,'flat',0),L=(-8,-20,24,'flat',0)); a.nod(.2,2,5); b.laugh(.2,1.0,.5)
    i=s.T('b21:idea'); a.do(i-.2,emo='curious',dur=.25,lean=5); b.do(i+.1,emo='worried',dur=.25,lean=5); k=s.T('b21:tape'); a.do(k-.15,emo='shock',dur=.12,lean=-3,pose='hidemouth'); b.do(k,emo='shock',dur=.12,lean=-4,R=(14,22,14,'open',0),L=(14,22,14,'open',0)); a.do(k+.32,look='bob',yaw=30,dur=.22,emo='worried'); b.do(k+.38,look='alice',yaw=-30,dur=.22,emo='frozen')
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,1180),900,[sk.Color(120,190,255,int(70+40*fl(t))),sk.Color(120,190,255,0)]))),'screen'); s.cam(0,.5,.47,1.2); s.cam(0,.5,.47,1.36,dur=s.dur)
@shot('B35','b22-0.12')
def _(s): # over the shoulder with the evidence
    s.plate('lab_wide',blur=2); a,b=pair(s,a=dict(emo='worried',look='you',pose='lap'),b=dict(emo='worried',look='you',pose='lap')); y=s.actor('you',(-.05,1.05,.0),layer=1,yaw=-6,emo='smug',look='cam',R=(20,2,28,'pinch',0),L=(3,-34,4,'fist',0)); y.hold(0,'R',lambda c,a_,h,g:(c.translate(0,-5),cassette(c,17))); k=s.T('b22:tape')+.05
    y.do(k-.35,dur=.2,R=(12,-14,30,'pinch',0),lean=5,look=(-.6,0)); y.do(k-.12,dur=.16,ease='in',R=(16,38,-8,'open',0),lean=-4,look='cam'); y.hold(k,'R',None); p=y.point('handR',k); u=y.root(0)[2]/100; FL=s.project(-1.7,3.3,0)[1]
    def fly(c,t):
        v=t-k; X=p[0]-330*v; Y=p[1]-520*v+1150*v*v; q=1/(1+1.1*min(v,.95))
        if v>.95: X=p[0]-330*.95; Y=p[1]-520*.95+1150*.95**2
        if v>.95: return
        c.translate(X,Y); c.rotate(v*540); c.scale(u*q,u*q); cassette(c,17)
    s.prop(fly,'mid',t0=k); s.sfx(k,'whoosh_soft',-6); s.sfx(k+.95,'seat_creak',-6); a.do(k+.2,look=(-.7,.6),dur=.2,emo='shock'); b.do(k+.25,look=(-.9,.4),dur=.2,emo='shock'); [z.do(k+.95,crouch=.05,dur=.06) for z in(a,b)]; [z.do(k+1.1,look='you',emo='dry',dur=.2) for z in(a,b)]
    j=s.T('b22:jacket'); y.do(k+.3,R=(4,-26,24,'flat',0),dur=.3); 
    for i in(0,1): y.do(j-.04+i*.26,dur=.08,ease='in',R=(3,-31,18,'flat',0)); y.do(j+.08+i*.26,dur=.1,ease='out',R=(4,-25,24,'flat',0)); s.sfx(j+.02+i*.26,'sigh_cloth',-4)
    y.do(j,bulge=.6,dur=.1,emo='grin'); y.do(j+.45,hroll=7,emo='smug',dur=.25); s.cam(0,.49,.55,1.2); s.cam(0,.49,.55,1.34,dur=s.dur)

# ============================================================ POP
def lamp(s,a=.22,w=1.5): b=s.L0['dir']; s.light(fn=lambda t:dict(dir=(b[0]+a*math.sin(t*w),b[1])))   # the pendant swings a little: the face shadow breathes
def clock(c,h,m,col='e8443a',ring=0.,t=0.,o=1.):
    """ink alarm clock standing on its feet, ~15 cm"""
    j=ring*math.sin(t*70)*1.1; c.translate(j,-abs(ring*math.sin(t*38))*1.6); c.rotate(j*3)
    for sg in(-1,1): c.drawPath(poly([(sg*3.4,-2.6),(sg*5.4,0)],False),stroke(INK,2.6*o)); c.save(); c.translate(sg*4.4,-15.4); c.rotate(sg*28); p=sk.Path(); p.addArc(sk.Rect.MakeLTRB(-3.4,-3,3.4,3.4),180,180); p.close(); c.drawPath(p,stroke(INK,2.2*o)); c.drawPath(p,fill('ffd95a')); c.restore()
    c.drawPath(poly([(0,-14),(j*3,-18.4)],False),stroke(INK,1.4*o)); c.drawCircle(j*3,-18.4,1.1,fill(INK))
    c.drawCircle(0,-8,7,stroke(INK,2.6*o)); c.drawCircle(0,-8,7,fill(col)); c.drawCircle(0,-8,5.4,fill('fff8ea')); c.drawCircle(0,-8,5.4,stroke(INK,.8*o))
    for i in range(12): a=i*math.pi/6; c.drawCircle(math.sin(a)*4.5,-8-math.cos(a)*4.5,.33 if i%3 else .55,fill(INK))
    for a,l,w in((h*math.pi/6+m*math.pi/360,2.6,1.1),(m*math.pi/30,3.9,.8)): c.drawPath(poly([(0,-8),(math.sin(a)*l,-8-math.cos(a)*l)],False),stroke(INK,w*(.5+.5*o)))
    p=sk.Path(); p.addCircle(0,-8,7); c.save(); c.clipPath(p,True); q=sk.Path(); q.addCircle(3,-11,8.4); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(p,fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
def cuckoo(c,out,t,h=3,m=50,o=.55):
    """little wall house with a bird on a scissor arm"""
    p=poly([(-13,-20),(0,-34),(13,-20),(11,-20),(11,6),(-11,6),(-11,-20)]); c.drawPath(p,stroke(INK,3*o)); c.drawPath(p,fill('8a4b2a')); r=poly([(-15,-19),(0,-35),(15,-19),(12,-17),(0,-29),(-12,-17)]); c.drawPath(r,stroke(INK,2.4*o)); c.drawPath(r,fill('4f8a4a'))
    c.drawCircle(0,-6,8,stroke(INK,2.2*o)); c.drawCircle(0,-6,8,fill('fff8ea'))
    for a,l,w in((h*math.pi/6,4,1.4),(m*math.pi/30,6,1)): c.drawPath(poly([(0,-6),(math.sin(a)*l,-6-math.cos(a)*l)],False),stroke(INK,w*(.5+.5*o)))
    a=.38*math.sin(t*4.2); 
    c.save(); c.translate(0,6); c.rotate(math.degrees(a)); c.drawPath(poly([(0,0),(0,17)],False),stroke(INK,1.6*o)); c.drawCircle(0,18,3.2,stroke(INK,2.2*o)); c.drawCircle(0,18,3.2,fill('ffd95a')); c.restore()
    PR.rr(c,-4,-24,8,7,1.5,'2f1c2c',1.2)
    if out>.02:
        x=13*out; c.drawPath(poly([(0,-19),(x*.4,-16.5),(x*.8,-19)],False),stroke(INK,1.6*o)); c.save(); c.translate(x,-20); c.scale(clamp(out*1.4),clamp(out*1.4)); b=spline([(-5,1),(-3,-4),(2,-6),(5,-3),(4,2),(-1,4)],True); c.drawPath(b,stroke(INK,2.2*o)); c.drawPath(b,fill('ffd95a')); q=poly([(4.4,-3.4),(9,-2.4-(math.sin(t*30)>0)*1.5),(4.6,-1)]); c.drawPath(q,stroke(INK,1.5*o)); c.drawPath(q,fill('ff8a3a')); c.drawCircle(1.8,-3,.9,fill(INK)); c.restore()

@shot('B36','b23-0.10')
def _(s): # after all the noise: one warm lamp, one old man, one small screw
    s.plate('shop_wide'); lamp(s,.16,1.1)
    p=s.actor('pop','pop',yaw=-14,emo='neutral',look=(0,-.9),pose='work'); p.hold(0,'R',PR.screwdriver); p.wob(0,s.dur,'wristR',16,1.7); p.do(.2,lean=9,dur=.01)
    y=s.actor('you',(-1.05,1.75,0),layer=1,yaw=62,emo='curious',look='pop',R=(20,-20,24,'pinch',0),L=(4,-32,18,'pinch',0)); ground(s,y); y.do('b23:never-0.1',look='down',emo='suspicious',lean=10,dur=.3); y.do('b23:pays',look='pop',lean=0,emo='curious',dur=.3)
    s.push(1.10,1.34,.52,.52,.52,.50); s.sfx(0,'clock_ticks',-10)

@shot('B37','b23:Pop-0.12')
def _(s):
    s.plate('shop_cu_bench'); lamp(s,.2,1.3)
    p=s.actor('pop',(.55,3.25,.13),yaw=-16,emo='determined',look=(.1,-.95),R=(-9,-9,30,'pinch',0),L=(-7,-19,29,'grip',0)); p.hold(0,'L',lambda c,a,h,g:(c.scale(.95,.95),c.translate(-2,4),clock(c,4,20,'3f9fd0'))); p.hold(0,'R',PR.screwdriver); p.wob(0,.9,'wristR',14,2.2); p.do(0,dur=.01,hpitch=8,lean=7)
    p.do('b23:Your-0.1',look=(-.5,.05),hpitch=0,lean=2,emo='curious',dur=.35); p.do('b23:grandpa+0.05',emo='gentle',look='cam',dur=.35)
    s.cam(0,.5,.52,1.16); s.cam(0,.5,.50,1.30,dur=s.dur)

BT=.90
def benchsit(s,a,x,y,w=26):
    px,py=s.project(x,y,BT); u=s.ppm(x,y,BT)/100; s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(px-w*u,py-5*u,px+w*1.3*u,py+9*u),fill('1c0f3c',.5,blur=5*u)),'front')
def kidyou(s,**k): a=s.actor('kid',(.02,2.42,0),layer=1,sit=BT,feet=((8,BT*100/.68+1,12),(8,BT*100/.68+3,12)),**k); benchsit(s,a,.02,2.42); return a
@shot('B38','b24-0.08')
def _(s): # then: a four-year-old on the workbench, "helping"
    s.plate('shop_bench'); lamp(s,.22,1.4); s.grade(sat=.9,tint=(1.06,1.0,.86),sepia=.10)
    p=s.actor('popmid','pop',yaw=-32,emo='warm',look='kid',pose='work',jacket=False); p.hold(0,'L',lambda c,a,h,g:(c.scale(.75,.75),c.translate(0,2),clock(c,4,20,'3f9fd0')))
    k=kidyou(s,yaw=26,emo='determined',look=(.6,-.5),R=(2,-6,26,'fist',0),L=(-3,-24,20,'relax',0)); k.hold(0,'R',PR.screwdriver); ks=s.T('b24:since')
    for i in range(9): k.do(.15+i*.28,dur=.10,ease='out',R=(4,6,24,'fist',0)); k.do(.26+i*.28,dur=.07,ease='in',R=(0,-14,28,'fist',0)) if i%4<3 else None
    k.do(ks+.1,look='popmid',emo='happy',dur=.3); k.wob(0,s.dur,'bob',.8,2.4); p.do(ks,R=(-22,2,30,'flat',0),dur=.35,look='kid',emo='happy',lean=6); p.wob(ks+.35,s.dur,'wristR',9,2.6)
    s.cam(0,.47,.47,1.24); s.cam(0,.47,.47,1.34,dur=s.dur)

@shot('B39','b24:in-0.10')
def _(s): # now: same bench, same spot, twelve years more leg
    s.plate('shop_bench'); lamp(s,.22,1.4)
    p=s.actor('pop','pop',yaw=-32,emo='warm',look=(.0,-.9),pose='work'); p.hold(0,'L',lambda c,a,h,g:(c.scale(.75,.75),c.translate(0,2),clock(c,4,20,'3f9fd0'))); p.hold(0,'R',PR.screwdriver); p.wob(0,s.dur,'wristR',14,1.9)
    y=s.actor('you',(-.02,2.30,0),layer=1,sit=BT,feet=((9,52,10),(9,46,14)),yaw=34,emo='happy',look='pop',R=(12,-33,-4,'flat',0),L=(4,-14,28,'pinch',0)); benchsit(s,y,-.02,2.30,30); y.hold(0,'L',lambda c,a,h,g:(c.translate(0,-4),c.scale(1.5,1.5),PR.cookie(c))); y.wob(0,s.dur,'bob',.7,1.4); y.do('b24:repair-0.2',look='down',emo='smug',dur=.3)
    kx=s.T('b24:apartment'); y.do(kx,look='up',emo='warm',dur=.3); y.do(kx+.6,look='pop',dur=.3); p.do(kx+.9,look='you',emo='gentle',dur=.3)
    s.cam(0,.47,.44,1.20); s.cam(0,.47,.44,1.30,dur=s.dur)

@shot('B40','b24:There-0.08')
def _(s): # thirty clocks, thirty opinions
    s.plate('shop_bench',blur=2.2); lamp(s,.3,1.8); CL=[(.10,4,5,'e8443a'),(.245,9,40,'3f9fd0'),(.39,1,22,'ffd95a'),(.545,6,55,'5a9a4a'),(.70,11,12,'e0588a'),(.85,2,48,'9b6bd0')]
    n=s.T('b24:clocks')+.15; R=[n+.05,n+.95,n+.38,n+1.2,n+.7,n+.2]
    def row(c,t):
        for i,((x,h,m,col),r) in enumerate(zip(CL,R)):
            c.save(); c.translate(x*PW,1010+(i%2)*46); c.scale(16.5,16.5); c.drawOval(sk.Rect.MakeLTRB(-6,-1.2,7.5,1.6),fill('1c0f3c',.45,blur=.8)); a=clamp((t-r)/.05)*clamp((r+.75-t)/.1); clock(c,h,m+t*(.6 if i%3 else 1.4),col,a,t,.45); c.restore()
    s.prop(row,'top')
    o=lambda t:back((t-n+.25)/.2)*clamp((n+1.6-t)/.15); s.prop(lambda c,t:(c.translate(PW*.60,505),c.scale(7,7),cuckoo(c,o(t),t)),'mid')
    s.cam(0,.30,.57,1.5); s.cam(0,.68,.57,1.5,dur=n+.05,ease='smooth'); s.cam(n+.02,.52,.55,1.22,dur=.4)
    s.sfx(0,'clock_ticks',-4); s.sfx(n-.2,'pop',-3); [s.sfx(r,'clock_ticks',-8) for r in R[:3]]

@shot('B41','b24:two-0.10')
def _(s): # both check the time: two different answers, one shrug each
    s.plate('shop_bench'); lamp(s,.22,1.4)
    p=s.actor('pop','pop',yaw=-28,emo='curious',look='up',pose='work',R=(-12,-14,30,'fist',0)); y=s.actor('you','you_behind',yaw=26,emo='suspicious',look='up',pose='crossed')
    p.do(.25,look=(-.1,-.9),dur=.2,hroll=-6); y.do(.35,look='pop',emo='dry',dur=.25); p.do(.8,pose='shrug',emo='dry',look='you',dur=.28,hroll=0); 
    s.cam(0,.44,.50,1.45); s.cam(0,.44,.50,1.52,dur=s.dur)

SLICK=like('you',style='swoop',hair='e3b95a',hairhi='fff2c0')
def comb(c,a,h,g):
    PR.rr(c,-2,-16,4,16,1.2,'3f9fd0',1.2)
    for i in range(6): c.drawPath(poly([(2,-14.5+i*2.4),(5,-14.5+i*2.4)],False),stroke(INK,1.1))
@shot('B42','b25-0.35')
def _(s): # the grand reveal of a new hairdo
    s.plate('shop_bench'); lamp(s,.22,1.4)
    y=s.actor('you','you_behind',cast=SLICK,yaw=-24,emo='smug',look='cam',R=(16,30,6,'grip',0),L=(3,-33,3,'fist',0)); y.poles['L'].v0=(1,0,-.6); y.hold(0,'R',comb); y.do(.05,dur=.35,R=(10,38,4,'grip',0)); y.do("b25:How's",yaw=34,look='pop',emo='grin',dur=.35,R=(17,4,22,'grip',0)); y.do('b25:hair',hroll=12,dur=.22,emo='proud'); y.do('b25:hair+0.4',hroll=-6,yaw=40,dur=.3)
    p=s.actor('pop','pop',yaw=-20,emo='determined',look=(0,-.95),pose='work'); p.hold(0,'R',PR.screwdriver); p.wob(0,s.dur,'wristR',15,2)
    k='b25:hair'; follow(s,y,'head',lambda c,a,t:PR.sparkle(c,-13,-19,9*math.sin(math.pi*clamp((t-s.T(k))/.5)),1),'top',t0=k,t1=s.T(k)+.5); s.sfx(k,'magic_shimmer',-6)
    s.cam(0,.42,.50,1.5); s.cam(0,.43,.50,1.62,dur=s.dur)

@shot('B43','b26-0.12')
def _(s): # does not even look
    s.plate('shop_cu_bench'); lamp(s,.2,1.3)
    p=s.actor('pop',(.55,3.25,.13),yaw=-12,emo='determined',look=(.05,-.95),R=(-9,-9,30,'pinch',0),L=(-7,-19,29,'grip',0)); p.hold(0,'L',lambda c,a,h,g:(c.scale(.95,.95),c.translate(-2,4),clock(c,4,20,'3f9fd0'))); p.do(0,dur=.01,lean=7,hpitch=6); p.hold(0,'R',PR.screwdriver); p.wob(0,s.dur,'wristR',14,2.0); p.do('b26:Like+0.05',emo='dry',look=(.05,-.95),dur=.2); p.do('b26:lost',look=(-.55,.05),hyaw=-6,dur=.15); p.do('b26:lost+0.32',look=(.05,-.95),hyaw=0,emo='smug',dur=.18)
    s.cam(0,.5,.52,1.18); s.cam(0,.5,.50,1.28,dur=s.dur)

def moth(c,t):
    f=abs(math.sin(t*26)); 
    for sg in(-1,1): p=spline([(0,-2),(sg*(3+5*f),-7),(sg*(4+5*f),-1),(sg*(2+2*f),4),(0,2)],True); c.drawPath(p,stroke(INK,2)); c.drawPath(p,fill('d9c9b8'))
    c.drawPath(limb([(0,-4),(0,4)],[1.4,1.1]),fill(INK))
@shot('B44','b26.end+0.04')
def _(s): # pocket turned inside out, one moth, and the hairdo gives up
    s.plate('shop_cu_bench'); lamp(s,.2,1.3); k=s.T('b27:Nothing')+.30
    y=s.actor('you',(.55,4.1,.34),cast=SLICK,yaw=4,emo='suspicious',look='down',R=(3,-31,17,'fist',0),L=(6,-24,20,'open',-20)); y.do(.12,dur=.25,ease='back',R=(17,-30,24,'pinch',0))
    y.hold(.12,'R',lambda c,a,h,g:(c.rotate(-18),c.drawPath(spline([(-3,-3),(3,-3),(5,8),(0,13),(-5,8)],True),stroke(INK,2.6)),c.drawPath(spline([(-3,-3),(3,-3),(5,8),(0,13),(-5,8)],True),fill('fbf1dc'))))
    h=y.point('handR',.5); u=y.root(0)[2]/100; s.prop(lambda c,t:(c.translate(h[0]-60*(t-.3)*1.2+34*math.sin(t*5),h[1]-420*(t-.3)**1.3),c.scale(u,u),moth(c,t)),'top',t0=.3)
    y.do(.45,look=(-.6,.5),emo='curious',dur=.3); y.do(k,emo='dry',look='cam',dur=.15,hroll=0); LK=LOOKS['you']
    def sproing(c,t): y.rig.look=LK if t>=k else SLICK
    s.prop(sproing,'back'); follow(s,y,'head',lambda c,a,t:PR.burst(c,0,-8,t-k,r=33,n=9,col='fff2c0'),'top',t0=k); y.do(k,dur=.07,squash=.03); y.do(k+.07,dur=.25,ease='back',squash=0); s.sfx(k,'pop',-6); s.sfx(.3,'bills_flutter',-10)
    s.cam(0,.5,.52,1.10); s.cam(0,.5,.5,1.2,dur=s.dur)

@shot('B45','b28-0.14')
def _(s):
    s.plate('kitchen_table'); s.light(dir=(-.45,-.85),fn=lambda t:dict(dir=(-.45+.2*math.sin(t*1.2),-.85)))
    p=s.actor('pop',(.80,1.75,0),sit=.45,yaw=-38,emo='neutral',look='down',pose='spoon'); p.hold(0,'R',PR.spoon)
    y=s.actor('you',(-.62,2.0,0),yaw=30,emo='nervous',look='pop',sweat=0,L=(17,-4,24,'grip',0),R=(-10,-30,24,'grip',0)); y.hold(0,'L',ladle); y.do(.1,lean=14,dur=.5,emo='grin'); y.do('b28:soup',hroll=8,dur=.25,lean=17); y.wob(0,s.dur,'bob',.9,2.8)
    p.do('b28:my-0.1',R=(-14,4,20,'pinch',0),dur=.35,mopen=.35); p.do('b28:soup+0.1',mopen=0,dur=.12); steam(s,.66,1.62)
    s.cam(0,.53,.52,1.22); s.cam(0,.53,.52,1.32,dur=s.dur)
def ladle(c,a=None,h=None,g=0): c.save(); c.rotate(-24); PR.rr(c,-1,-26,2,28,.9,'dfe4ee',1.1); q=sk.Path(); q.addArc(sk.Rect.MakeLTRB(-7,-33,5,-23),0,180); q.close(); c.drawPath(q,stroke(INK,2.6)); c.drawPath(q,fill('cfd6e6')); c.drawPath(spline([(-6,-28),(-4,-23),(-3,-17),(-5,-15),(-6,-19)],True),fill('9bc46a')); c.restore()
def steam(s,X,Y,Z=.85,a=.35):
    x,y=s.project(X,Y,Z); u=s.ppm(X,Y,Z)/100
    s.prop(lambda c,t:[c.drawPath(spline([(x+(k*4+math.sin(t*1.8+j*.8+k)*2.4)*u,y-(3+j*4.2)*u) for j in range(7)],False),stroke('ffffff',1.6*u,a)) for k in(-1,0,1)],'top')

@shot('B46','b29-0.30')
def _(s): # the long chew … honest verdict … and he keeps eating
    s.plate('kitchen_cu_r'); s.light(fn=lambda t:dict(dir=(-.6+.18*math.sin(t*1.2),-.8)))
    p=s.actor('pop',(1.375,2.075,-.02),sit=.45,yaw=-24,emo='suspicious',look=(-.2,.4),R=(4,-16,28,'pinch',0)); p.hold(0,'R',PR.spoon); a=s.T('b29'); p.wob(0,a-.05,'mopen',.22,3); p.wob(0,a-.05,'hpitch',2,3)
    p.do("b29:worse-0.1",emo='dry',look='cam',dur=.25); p.do('b29:In-0.05',emo='gentle',look=(-.7,.35),lean=-4,dur=.35); p.do('b29:army+0.2',R=(-13,4,22,'pinch',0),mopen=.4,dur=.25,look='down'); p.do('b29:army+0.48',mopen=0,smile=.6,dur=.1); s.sfx('b29:army+0.45','soup_spoon',-8); p.do('b29:army+0.62',R=(4,-14,28,'pinch',0),dur=.2)
    s.cam(0,.5,.50,1.12); s.cam(0,.5,.50,1.24,dur=s.dur)

@shot('B47','b30-0.10')
def _(s): # both hands in the pocket up to the elbow; Pop holds out the bowl for more
    s.plate('kitchen_table'); s.light(fn=lambda t:dict(dir=(-.45+.2*math.sin(t*1.2),-.85)))
    p=s.actor('pop',(.80,1.75,0),sit=.45,yaw=-38,emo='warm',look='down',pose='spoon'); p.hold(0,'R',PR.spoon); steam(s,.66,1.62)
    y=s.actor('you',(-.62,2.0,0),yaw=8,emo='suspicious',look='down',R=(2,-32,16,'fist',0),L=(3,-26,20,'fist',0),lean=10)
    for i in range(3): y.do(.08+i*.22,dur=.1,R=(3,-28,18,'fist',0)); y.do(.19+i*.22,dur=.1,R=(1,-36,14,'fist',0))
    k='b30:Not'; y.do(k+'-0.05',emo='dry',look='cam',R=(24,-4,24,'open',-40),L=(24,-4,24,'open',-40),lean=0,dur=.28); y.do('b30:cent',emo='happy',look='pop',yaw=26,dur=.3); y.laugh('b30:cent+0.1',s.dur+1,.7); p.do(k,look='you',emo='proud',dur=.25); p.do('b30:one',R=(-16,2,40,'grip',0),dur=.3,lean=4)
    p.hold('b30:one-0.05','R',lambda c,a,h,g:(c.translate(0,-6),PR.bowl(c,22,'9bc46a'))); s.cam(0,.53,.52,1.26); s.cam(0,.53,.52,1.36,dur=s.dur)

@shot('B48','b31-0.12')
def _(s): # morning inspection. The brush is in the glass, dry as a bone
    s.plate('bath_kid'); s.light(dir=(.72,-.65)); k=s.actor('kid','kid',yaw=22,emo='nervous',look='popmid',R=(3,-20,-10,'fist',0),L=(-6,-22,18,'relax',0)); p=s.actor('popmid',(1.9,.95,0),yaw=-60,emo='gentle',look='kid'); p.walk(.05,'b31:he',(.80,1.05,0),turn=-34)
    k.do(.1,look=(.9,.5),dur=.2); choc(s,k); p.do('b31:ask',lean=16,emo='suspicious',R=(-6,-10,34,'point',0),dur=.35); k.do('b31:ask+0.25',look=(-.6,-.2),emo='worried',dur=.25)
    s.cam(0,.5,.5,1.04); s.cam(0,.52,.47,1.12,dur=s.dur)
def choc(s,k,layer='mid'):
    def f(c,a,t):
        hx,hy,_=a.rig.info['head']
        for lo,la,r in((-20,-30,2.5),(-15,-40,1.8),(18,-32,2.8),(23,-24,1.5),(3,-46,1.7)):
            x,y,z=a.rig.fpt(lo,la,1.0); c.drawCircle(x-hx,y-hy,r,fill('6b3a22',.95))
    follow(s,k,'head',f,layer)
@shot('B48b','b31:if-0.08')
def _(s): # the witness: one toothbrush, fully retired
    s.plate('bath_kid',blur=5); s.light(dir=(.72,-.65)); X,Y=1050,760; U=17; spider=s.T('b31:brushed')
    def f(c,t):
        c.translate(X,Y); c.scale(U,U); PR.rr(c,-90,-.6,180,9,1,'f3ead6',.45); PR.rr(c,-90,8,180,60,0,'8fc4ae',.45); [c.drawPath(poly([(i*11,8.6),(i*11,70)],False),stroke('d9efe2',.35)) for i in range(-8,9)]; c.drawRect(sk.Rect.MakeXYWH(-90,5.6,180,2.6),fill('cdb9b4')); c.drawOval(sk.Rect.MakeLTRB(-9,-1.5,13,2),fill('1c0f3c',.35,blur=1)); c.save(); c.translate(1.5,-3); c.rotate(17); PR.rr(c,-.9,-26,1.8,27,.8,'3f9fd0',.35); PR.rr(c,-3.6,-26.4,2.9,6.4,.5,'fff6ea',.35); [c.drawPath(poly([(-3.4,-25.4+i*1.15),(-1,-25.4+i*1.15)],False),stroke('b9d8ea',.22)) for i in range(5)]; c.restore()
        p_=poly([(-6,-12),(6,-12),(5,0),(-5,0)]); c.drawPath(p_,stroke(INK,.8)); c.drawPath(p_,fill('ff9d6a',.94)); c.drawPath(poly([(1.5,-12),(6,-12),(5,0),(1,0)]),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.drawPath(poly([(-4.4,-10.5),(-3.7,-1.6)],False),stroke('ffffff',.6,.6))
        w=stroke('ffffff',.22,.95)
        hub=(0.6,-19.5); R=[(-5.4,-12.4),(-1.2,-12.2),(3.4,-14.5),(5.4,-20),(8.2,-26.2),(1,-26)]
        for q in R: c.drawPath(poly([hub,q],False),w)
        for k in(.35,.62,.88):
            P_=[(lerp(hub[0],q[0],k),lerp(hub[1],q[1],k)) for q in R]; [c.drawPath(spline([a,((a[0]+b[0])/2*.93+hub[0]*.07,(a[1]+b[1])/2*.93+hub[1]*.07),b],False),w) for a,b in zip(P_,P_[1:])]
        v=t-spider; L=0 if v<0 else 9.5*back(v/.45,1.6)+.5*math.sin(v*3); sx,sy=8.6,-25.6
        if v>0: c.drawPath(poly([(sx,sy),(sx+.3*math.sin(v*4),sy+L)],False),w)
        c.translate(sx+.3*math.sin(v*4),sy+L); 
        if v<=0: return
        for sg in(-1,1):
            for j in range(4): a=-.7+j*.5; c.drawPath(spline([(0,0),(sg*1.7,math.sin(a)*1.6-.7),(sg*2.5,math.sin(a)*2.4+.5*math.sin(t*9+j))],False),stroke(INK,.32))
        c.drawCircle(0,0,1.35,fill(INK)); c.drawCircle(-.5,.2,.42,fill('ffffff')); c.drawCircle(.5,.2,.42,fill('ffffff')); c.drawCircle(-.45,.3,.18,fill(INK)); c.drawCircle(.55,.3,.18,fill(INK))
    s.prop(f,'mid'); s.sfx(spider+.05,'pop',-10); s.cam(0,X+30,Y-150,1.6); s.cam(0,X+30,Y-160,1.85,dur=s.dur)
@shot('B49','b32-0.40')
def _(s): # the lie of the century
    s.plate('bath_kid',blur=6); s.light(dir=(.72,-.65)); X=s.mark('kid'); k=s.actor('kid',X,yaw=12,emo='nervous',look=(.6,.4),R=(3,-20,-8,'fist',0),L=(3,-20,-8,'fist',0)); choc(s,k); k.do('b32-0.30',lean=-3,crouch=.10,dur=.2); k.do('b32-0.03',dur=.14,ease='snap',emo='grin',look='cam',lean=-9,crouch=0,pose='hips',mw=1.5); k.do('b32.end',emo='proud',dur=.2); k.wob('b32',s.dur+1,'bob',.9,4)
    h=k.point('head',0); s.cam(0,h[0],h[1]+60,2.3); s.cam('b32-0.05',h[0],h[1]+50,3.0,dur=.22,ease='back')

@shot('B50','b33-0.10')
def _(s): # pat, pat … and something under his hand crinkles
    s.plate('bath_kid',blur=5); s.light(dir=(.72,-.65)); p=s.actor('popmid',(.62,.98,0),yaw=-22,emo='smug',look=(-.8,-.5),R=(4,-34,10,'relax',0)); k=s.T('b33:pat'); p.do(.1,emo='dry',dur=.2); p.do('b33:pat-0.3',R=(-4,-24,24,'flat',0),dur=.25,emo='gentle'); p.do(k+.02,bulge=.7,dur=.12)
    for i in(0,1): p.do(k-.03+i*.28,dur=.09,ease='in',R=(-4,-31,19,'flat',0)); p.do(k+.09+i*.28,dur=.1,ease='out',R=(-4,-25,24,'flat',0)); s.sfx(k+.04+i*.28,'sigh_cloth',-3)
    s.sfx(k+.06,'crinkle2',-3); q=p.point('pocket',k+.1); s.prop(lambda c,t:PR.burst(c,*q,t-k-.05,r=80,n=9),'top'); p.do('b33:jacket',look='cam',emo='smug',dur=.25); p.do("b33:he'd#2",look=(-.8,-.5),emo='warm',R=(1,-33,15,'fist',0),dur=.3)
    a=p.point('chest',0); s.cam(0,a[0],a[1]-60,1.4); s.cam(0,q[0]+50,q[1]-215,1.6,dur=k,ease='smooth'); s.cam('b33:jacket-0.1',a[0],a[1]-30,1.75,dur=.6)

@shot('B51','b34-0.12')
def _(s): # the great discovery, performed for an audience of one
    s.plate('bath_kid',blur=2); s.light(dir=(.72,-.65)); k=s.actor('kid','kid',yaw=28,emo='curious',look='popmid',pose='rest'); choc(s,k); p=s.actor('popmid',(.86,.98,0),yaw=-36,emo='curious',look='down',R=(1,-33,15,'fist',0),lean=6); w=s.T('b34:what')
    p.do(w-.1,R=(-19,-9,38,'pinch',0),emo='wow',dur=.3,ease='back',look=(-.45,-.1)); p.hold(w-.1,'R',PR.held_bill(1,18)); s.sfx(w-.1,'crinkle1'); k.do(w+.1,emo='wow',lean=5,look=(.8,.35),dur=.2); i=s.T('b34:Ice'); p.do(i-.1,emo='happy',look='kid',lean=16,dur=.3); p.wob(i,s.dur,'bob',1.2,2.4); k.do(i+.1,emo='happy',pose='cheer',dur=.2); k.jump(i+.25,.10,.3); k.jump(i+.75,.10,.3)
    p.do(i,crouch=.34,dur=.35); s.cam(0,.54,.47,1.16); s.cam(i-.1,.53,.52,1.34,dur=.7)

@shot('B52','b35-0.12')
def _(s): # a triple scoop, a triumphant liar … and gravity
    s.sfx(0,'ice_cream_jingle',-12); s.plate('park_ice'); M=s.meta['marks']; X=M['kid']; X=(X[0]-.32,X[1]+1.15,X[2]); Q=(X[0]+.72,X[1]+.12,X[2]); sg=1 if s.project(*Q)[0]>s.project(*X)[0] else -1
    k=s.actor('kid',X,yaw=-8*sg,emo='proud',look='cam',R=(12,-2,26,'grip',0),L=(3,-28,3,'fist',0)); p=s.actor('popmid',Q,yaw=-24*sg,emo='warm',look='kid',pose='rest',**{'L' if sg<0 else 'R':(16,-10,24,'grip',0)}); T0=s.T('b35:liar')+.05; G=k.point('handR',T0); u=s.ppm(*X)*.68/100; fl=s.project(X[0],X[1]-.12,X[2])[1]
    k.hold(0,'R',lambda c,a,h,g:PR.icecream(c,scoops=3 if a.q['t']-s.t0<T0 else 2)); p.hold(0,'L' if sg<0 else 'R',lambda c,a,h,g:PR.icecream(c,scoops=1)); k.do('b35:really',L=(20,6,18,'thumb',0),emo='smug',dur=.25); k.do('b35:really+0.1',hroll=8,dur=.2)
    def scoop(c,t):
        v=t-T0; y0=G[1]-26*u; tl=math.sqrt(2*max(1,fl-y0)/(2200)); 
        if v<tl: Y=y0+1100*v*v; q=1.
        else: Y=fl; q=max(.35,1-(v-tl)*8)
        c.translate(G[0]-8*u*min(v,tl)*4,Y); c.scale(u*(2-q),u*q); c.drawCircle(0,-4,4.4,stroke(INK,2.4)); c.drawCircle(0,-4,4.4,fill('8a5a3c'))
    s.prop(scoop,'mid',t0=T0); k.do(T0+.3,look='down',emo='shock',dur=.12,L=(12,-20,16,'open',0)); k.do(T0+.75,look='cam',emo='worried',dur=.2); p.do(T0+.35,look='down',dur=.15); s.sfx(T0+.42,'pop',-4)
    h=k.point('head',0); s.cam(0,h[0]+u*45,h[1]+u*12,1.35); s.cam('b35:really-0.2',h[0]+u*22,h[1]+u*26,1.75,dur=.9); s.cam(T0+.3,h[0]+u*20,h[1]+u*42,1.5,dur=.35)
