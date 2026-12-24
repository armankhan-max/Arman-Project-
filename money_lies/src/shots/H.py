from stage import *
# ------------------------------------------------------------------ cast & helpers
SEAT={'you':(2.55,1.33,.47),'nora':(3.45,1.33,.47),'chase':(3.42,2.11,.85)}   # identical to section A
YNJ=Look(outfit='sweater',top='c3d3ea',inner='eef3fb')                         # YOU without the jacket
NURSE=Look(h=1.03,hair='b5622f',hairhi='e08f55',style='bun',outfit='tee',top='6aa7e0',inner='6aa7e0',pants='4d7fc0',shoe='f2f2f2',fem=1,lash=1,sw=15,ww=13,skin='f6dcc0',leg=53)
def have(n): return any(os.path.exists(f'{W}/{d}/{n}.json') and os.path.exists(f'{W}/{d}/{n}.png') for d in('plates','build/b','build/la'))
def trio(s,chase=True,you={},nora={},ch={}):
    y=s.actor('you',SEAT['you'],sit=.38,yaw=14,order=2,cast=YNJ,**you); n=s.actor('nora',SEAT['nora'],sit=.38,yaw=-14,order=3,jacket=True,**nora)
    c=s.actor('chase',SEAT['chase'],sit=.38,order=1,**ch) if chase else None
    return y,n,c
def rnd(i,k=1): return (math.sin(i*12.9898*k+4.1)*43758.5453)%1
def snow(n=60,seed=1,a=.8,y1=1080,size=3.2):
    def f(c,t):
        for i in range(n):
            z=.4+.9*rnd(i+seed,1.3); y=(rnd(i+seed)*y1+t*70*z)%(y1+40)-20; x=(rnd(i+seed,2.1)*2000+math.sin(t*.8+i)*26*z+t*14)%2000-40; c.drawCircle(x,y,size*z,fill('ffffff',a*(.35+.5*z)*clamp((y1-y)/160),blur=.6+1.2*(z>1)))
    return f
def lights(pts,n=26,r=7,seed=0):
    """fairy lights along sagging wire; pts plate px"""
    cols=('ffd45e','ff6b5e','7be08a','6fc3ff','ff9ad5')
    P=[]; 
    for a,b in zip(pts,pts[1:]):
        m=max(4,int(n*abs(b[0]-a[0])/max(1,abs(pts[-1][0]-pts[0][0])))); sag=abs(b[0]-a[0])*.10
        P+=[(lerp(a[0],b[0],k/m),lerp(a[1],b[1],k/m)+sag*4*(k/m)*(1-k/m)) for k in range(m)]
    P.append(pts[-1])
    def f(c,t):
        c.drawPath(spline(P,False),stroke('1d3b2c',r*.34))
        for i,(x,y) in enumerate(P):
            on=.55+.45*math.sin(t*2.6+i*2.1+seed); col=cols[(i+seed)%5]; c.drawCircle(x,y+r*.8,r*3.6,fill(col,.30*on,blur=r*1.6)); c.drawOval(sk.Rect.MakeLTRB(x-r*.72,y-r*.1,x+r*.72,y+r*1.9),stroke(INK,r*.32)); c.drawOval(sk.Rect.MakeLTRB(x-r*.72,y-r*.1,x+r*.72,y+r*1.9),fill(mix(col,'ffffff',.35*on))); c.drawCircle(x-r*.2,y+r*.6,r*.24,fill('ffffff',.8*on))
    return f
def xtree(x,y,h,seed=0,pot=True):
    """little ink-style Christmas tree standing on (x,y)"""
    def f(c,t):
        c.save(); c.translate(x,y); k=h/100; c.scale(k,k); c.drawOval(sk.Rect.MakeLTRB(-34,-6,38,6),fill('160a33',.4,blur=4))
        if pot: p=poly([(-13,-17),(13,-17),(10,0),(-10,0)]); c.drawPath(p,stroke(INK,5)); c.drawPath(p,fill('c9483a')); c.drawPath(poly([(3,-17),(13,-17),(10,0),(3,0)]),fill((.7,.6,.85,1),blend=sk.BlendMode.kMultiply))
        for (yb,yt,w,col) in((-14,-52,37,'2f7d56'),(-34,-72,30,'37905f'),(-56,-94,21,'44a36c')):
            n=5; b=[(lerp(-w,w,i/(2*n)),yb+(0 if i%2==0 else -5)) for i in range(2*n+1)]; p=spline([(0,yt)]+b[::-1],True,.06); c.drawPath(p,stroke(INK,5)); c.drawPath(p,fill(col)); c.save(); c.clipPath(p,True); c.drawPath(poly([(-w*1.2,yb+8),(-w*.1,yt-4),(-w*.35,yb+8)]) if L_LEFT else poly([(-w*1.2,yb+8),(0,yt-4),(-w*.2,yb+8)]),fill((.66,.62,.86,1),blend=sk.BlendMode.kMultiply)); c.restore()
        cols=('ffd45e','ff6b5e','6fc3ff','ff9ad5')
        for i,(ox,oy) in enumerate(((-22,-21),(-4,-25),(16,-20),(28,-18),(-17,-42),(6,-44),(18,-40),(-8,-62),(9,-64),(0,-80))):
            on=.5+.5*math.sin(t*2.3+i*1.9+seed); col=cols[(i+seed)%4]; c.drawCircle(ox,oy,8,fill(col,.35*on,blur=3)); c.drawCircle(ox,oy,3,stroke(INK,1.8)); c.drawCircle(ox,oy,3,fill(mix(col,'ffffff',.3*on)))
        st=[(math.cos(a*math.pi/5-math.pi/2)*(9 if a%2==0 else 4),-97+math.sin(a*math.pi/5-math.pi/2)*(9 if a%2==0 else 4)) for a in range(10)]; c.drawCircle(0,-97,16,fill('fff1a8',.35+.15*math.sin(t*3),blur=6)); c.drawPath(poly(st),stroke(INK,4)); c.drawPath(poly(st),fill('ffd95a')); c.restore()
    return f
L_LEFT=False
def wreath(x,y,r):
    def f(c,t):
        for i in range(16):
            a=i/16*6.283; c.drawCircle(x+math.cos(a)*r,y+math.sin(a)*r,r*.30,stroke(INK,r*.14))
        for i in range(16):
            a=i/16*6.283; c.drawCircle(x+math.cos(a)*r,y+math.sin(a)*r,r*.30,fill('37905f' if i%2 else '2f7d56'))
        for i in range(6): a=i/6*6.283+.4; c.drawCircle(x+math.cos(a)*r,y+math.sin(a)*r,r*.10,fill('ff6b5e'))
        for sg in(-1,1): p=spline([(x,y+r),(x+sg*r*.6,y+r*.62),(x+sg*r*.62,y+r*1.35)],True,.12); c.drawPath(p,stroke(INK,r*.12)); c.drawPath(p,fill('d6402f'))
        c.drawCircle(x,y+r,r*.16,fill('ff8a70'))
    return f
def gift(x,y,w,col='6fc3ff',rib='ffd95a'):
    def f(c,t): PR.rr(c,x-w/2,y-w*.62,w,w*.62,w*.05,col,w*.035); c.drawRect(sk.Rect.MakeXYWH(x-w*.07,y-w*.62,w*.14,w*.62),fill(rib)); [c.drawPath(q,p) for sg in(-1,1) for q in[spline([(x,y-w*.62),(x+sg*w*.30,y-w*.92),(x+sg*w*.26,y-w*.60)],True,.14)] for p in(stroke(INK,w*.06),fill(rib))]
    return f
def desk(s,top=880,col='d98c5a',front='7fb7b8'):
    """2D reception counter across the frame (plate px)"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-300,top+46,PW+300,PH+300),fill(front)); 
        for i in range(-2,14): c.drawPath(poly([(i*230+60,top+60),(i*230+60,PH+300)],False),stroke(mix(front,INK,.35),5))
        c.drawRect(sk.Rect.MakeLTRB(-300,top+46,PW+300,top+96),fill((.62,.55,.80,1),blend=sk.BlendMode.kMultiply)); c.drawRect(sk.Rect.MakeLTRB(-300,top+300,PW+300,PH+300),fill((.80,.74,.92,1),blend=sk.BlendMode.kMultiply))
        c.drawRect(sk.Rect.MakeLTRB(-300,top-6,PW+300,top+50),fill(INK)); c.drawRect(sk.Rect.MakeLTRB(-300,top,PW+300,top+44),fill(col)); c.drawRect(sk.Rect.MakeLTRB(-300,top,PW+300,top+12),fill(mix(col,'ffffff',.35)))
    return f
def brick(c,val,w=17,n=5,k=1.):
    """banded bundle of bills lying on a table, seen a little from above"""
    h=w*.44; d=n*.9; c.save(); c.scale(1,k); P=poly([(-w/2,-d),(w/2,-d),(w/2,0),(-w/2,0)]); c.drawPath(P,stroke(INK,2.4)); c.drawPath(P,fill('e6f1df')); c.clipRect(sk.Rect.MakeLTRB(-w,-60,w,3))
    for i in range(1,n): c.drawPath(poly([(-w/2,-i*.9),(w/2,-i*.9)],False),stroke('8aa894',.35))
    c.drawRect(sk.Rect.MakeLTRB(-w*.1,-d,w*.1,0),fill('f7e3b0')); c.drawRect(sk.Rect.MakeLTRB(w*.12,-d,w/2,0),fill((.74,.66,.88,1),blend=sk.BlendMode.kMultiply)); c.save(); c.translate(0,-d-h*.30); c.scale(1,.62); PR.bill(c,val,w,ink=1.2); c.drawRect(sk.Rect.MakeXYWH(-w*.1,-h/2,w*.2,h),fill('fbf1dc')); c.drawRect(sk.Rect.MakeXYWH(-w*.1,-h/2,w*.2,h),stroke(INK,.7)); c.restore(); c.restore()
def jackhang(c,k=1.,sw=0.):
    """jacket held up by the collar, k = px per cm, sw = swing"""
    c.save(); c.scale(k,k); c.translate(0,26); c.skew(-sw,0); PR.jacket_blanket(c,52,52); c.restore()
# ================================================================== the shoebox
def lobby(s,blur=5):
    s.plate('wait_wide' if have('wait_wide') else 'shop_bench',blur=blur,fg=False)

@shot('H01','h01-0.5')
def _(s):
    lobby(s,7); T=880
    n=s.actor('nurse',px=(1560,1345),ppm=590,cast=NURSE,yaw=38,emo='bored',look=(.7,-.3),pose='call',speaker='-'); n.do(0,dur=.01,L=(-6,-20,26,'flat',0)); n.hold(0,'R',PR.phone); n.nod(.4,2,6)
    y=s.actor('you',px=(560,1470),ppm=640,yaw=150,layer=1,emo='nervous',look=(.5,.4),crouch=.95,lean=14,R=(4,14,34,'flat',0),L=(8,12,34,'flat',0)); 
    k=s.T('h01:shoebox'); m=s.T('h01:name')
    y.do(k-.55,dur=.6,crouch=.45,lean=22,R=(2,30,34,'flat',0),L=(8,30,34,'flat',0),emo='determined'); y.do(k+.25,dur=.6,ease='out',lean=34,R=(4,16,46,'flat',0),L=(10,16,46,'flat',0)); y.do(m-.15,dur=.35,ease='snap',crouch=1.0,lean=10,pose='brace',emo='smug',yaw=52,look='cam'); y.do(m+.3,dur=.4,emo='grin')
    def box(c,t):
        a=smooth((t-(k-.55))/.6); b=1-(1-clamp((t-k-.25)/.6))**3; x=700+250*b; yb=lerp(1130,T+8,a) if t<k+.15 else T+8; c.save(); c.translate(x,yb); c.scale(5.6,5.6); 
        if t>k+.1: c.drawOval(sk.Rect.MakeLTRB(-20,-3,22,4),fill('160a33',.35,blur=2))
        PR.shoebox(c,36,money=0); c.restore()
    s.prop(desk(s,T),'mid'); s.prop(box,'front'); n.do(m+.05,dur=.25,emo='curious',look=(-.9,-.3),yaw=-10); s.sfx(k+.05,'paper_unfold'); s.sfx(m-.1,'whoosh_soft',-10)
    s.cam(0,.47,.50,1.14); s.cam(0,.44,.50,1.26,dur=s.dur)

@shot('H02','h01:covers-0.35')
def _(s):
    lobby(s,9); T=930; s.light(dir=(-.45,-.75))
    n=s.actor('nurse',px=(1330,1490),ppm=720,cast=NURSE,yaw=-22,emo='curious',look=(-.55,-.8),R=(6,-22,26,'pinch',0),L=(-2,-26,30,'flat',0),speaker='-'); k=s.T('h01:covers')
    n.do(k-.1,dur=.35,ease='back',R=(18,10,20,'pinch',0)); n.do(k,dur=.15,emo='shock'); n.do('h01:Pop',dur=.3,emo='wow',lean=8); n.do('h01:owes',dur=.22,look=(-1,.1),emo='suspicious',hyaw=-14); n.do(s.T('h01:owes')+.42,dur=.22,look=(1,.1),hyaw=22)
    X=930
    def box(c,t):
        u=back((t-k+.1)/.35,1.6) if t>k-.1 else 0
        p=n.point('handR',t); v=smooth((t-k+.1)/.2); c.save(); c.translate(lerp(X,p[0]-35,v),lerp(T-124,p[1]-10,v)); c.rotate(74*clamp(u)); c.scale(9,9); PR.rr(c,-19,-3,38,6,1,'c9603a',1.5); c.restore()
        c.save(); c.translate(X,T+24); c.scale(9.,9.); c.drawOval(sk.Rect.MakeLTRB(-22,-3,24,4),fill('160a33',.35,blur=2))
        if u>0: 
            c.drawCircle(0,-22,30,fill('fff1a8',.34*clamp(u),blur=9)); c.save(); c.clipRect(sk.Rect.MakeLTRB(-60,-60,60,-6)); c.translate(0,(1-clamp(u))*16)
            for i in range(9): c.save(); c.translate((i-4)*3.6,-19.5-(i*7%4)*1.2); c.rotate((i-4)*8+84+3*math.sin(t*5+i)); PR.bill(c,[100,1,5,1,100,20,1,5,100][i],17,bend=.2*math.sin(i),ink=.8); c.restore()
            c.restore()
        PR.rr(c,-18,-16,36,16,1,'e07a4a',1.6); c.drawPath(poly([(6,-16),(18,-16),(18,0),(2,0)]),fill((.78,.68,.90,1),blend=sk.BlendMode.kMultiply)); c.restore()
    s.prop(desk(s,T),'mid'); s.prop(box,'front'); s.sfx(k-.1,'paper_unfold'); s.sfx(k,'magic_shimmer',-10); s.cam(0,.47,.47,1.2); s.cam(0,.48,.46,1.38,dur=s.dur)

@shot('H03','h01:hundreds-0.35')
def _(s):
    lobby(s,9); T=930; a,b,o=s.T('h01:hundreds'),s.T('h01:fives'),s.T('h01:about')
    n=s.actor('nurse',px=(1150,1450),ppm=640,cast=NURSE,yaw=-14,emo='wow',look=(-.8,-.6),pose='chest2',speaker='-'); n.do(b,dur=.2,look=(.7,-.6),yaw=16); n.do(o-.3,dur=.35,ease='back',look='up',emo='determined',yaw=0,R=(10,33,16,'flat',0),L=(10,33,16,'flat',0)); n.do(o+.30,dur=.2,emo='shock',look='down'); n.do(o+1.3,dur=.3,emo='frozen',look='cam')
    n.wob(o,o+1.7,'bob',1.6,5)
    def drop(x,t0,val,m):
        def f(c,t):
            for i in range(m):
                u=t-t0+.28-i*.09
                if u<0: continue
                fl=T+22-i*50; y=min(fl,fl-560+.5*7600*u*u); hit=clamp(1-(u-.385)/.16) if u>.385 else 0; c.save(); c.translate(x+(i*37%5-2)*7,y); c.scale(10.5*(1+.10*hit),10.5*(1-.20*hit)); brick(c,val); c.restore()
        return f
    s.prop(desk(s,T),'mid'); s.prop(drop(600,a,100,3),'front'); s.prop(drop(1700,b,5,2),'front'); r=random.Random(8); N=270; sp=[]; by=n.point('head',o+.4)[1]-250
    for i in range(N): x=1150+r.uniform(-120,120); sp.append((o+.12+1.0*(i/N)**.8,x,by+10,r.gauss(0,900),r.uniform(100,500),1))
    F=PR.Falling(sp,T,g=9500,w=140,seed=4,spread=8); H=lambda x,i:275*(i/N)*math.exp(-(abs(x-1150)/470)**3)
    F.b=[(t0,x,y,vx,vy,v,ph,w,T+50+r.uniform(-12,34)-H(x+vx/2.2,i),ra) for i,(t0,x,y,vx,vy,v,ph,w,fl,ra) in enumerate(F.b)]
    def ubox(c,t): # the box, tipped over her own head
        if t<o-.35: return
        u=back((t-o+.3)/.35,1.2); p=n.point('handR',t),n.point('handL',t); x=(p[0][0]+p[1][0])/2; y=(p[0][1]+p[1][1])/2-95; c.save(); c.translate(x,lerp(T,y,clamp(u))-0); c.rotate(180*clamp((t-o+.05)/.22)+6*math.sin(t*30)*(o<t<o+1.2)); c.scale(9,9); PR.rr(c,-18,-9,36,18,1,'e07a4a',1.6); c.drawPath(poly([(-18,-9),(-6,-9),(-10,9),(-18,9)]),fill((.78,.68,.90,1),blend=sk.BlendMode.kMultiply)); c.restore()
    s.prop(lambda c,t:F.draw(c,t),'front'); s.prop(ubox,'front'); s.shake(a+.1,8,.3); s.shake(b+.1,8,.3); s.shake(o+.4,10,1.4); s.sfx(a+.08,'money_thud'); s.sfx(b+.08,'money_thud',-2); s.sfx(o,'bills_pour')
    s.cam(0,.5,.52,1.20); s.cam(o-.25,.5,.46,1.02,dur=.45,ease='smooth'); s.cam(o+1.2,.5,.50,1.12,dur=1.4)

# ================================================================== Chase calls
@shot('H04','h02-0.35')
def _(s):
    s.plate('rink_mid',blur=9)
    c=s.actor('chase',px=(1150,1690),ppm=800,yaw=26,emo='grin',look=(.6,.2),pose='call'); c.hold(0,'R',PR.phone); c.do(0,dur=.01,L=(3,-34,10,'fist',0))
    c.do('h02:bro',dur=.2,lean=-5,browd=6,L=(26,6,16,'open',0),ease='snap'); c.do('h02:should',dur=.3,yaw=-6,look='cam',L=(10,-8,40,'point',0),lean=6); c.wob('h02:should',s.dur,'hroll',5,1.5)
    s.sfx(0,'phone_buzz',-8); s.cam(0,.50,.43,1.18); s.cam(0,.50,.42,1.34,dur=s.dur)

@shot('H05','h02:totally-0.1')
def _(s):
    s.plate('shop_cu_bench',blur=2)
    y=s.actor('you',px=(1120,1680),ppm=800,yaw=-24,emo='dry',look=(-.7,.1),R=(23,16,16,'grip',-10)); y.hold(0,'R',PR.phone); y.do(.3,dur=.4,R=(34,12,20,'grip',-10),lean=-3,side=4); y.do('h02:hang',dur=.25,look='cam',hyaw=14,browd=5)
    def yap(c,t): # the phone yaps away on its own
        p=y.point('handR',t); 
        for i in range(3): u=(t*2.4+i/3)%1; r=60+110*u; c.drawArc(sk.Rect.MakeLTRB(p[0]-r-20,p[1]-r-50,p[0]+r-20,p[1]+r-50),-40,80,False,stroke('fff3b0',9*(1-u),(1-u)*.8))
    s.prop(yap,'mid',t1='h02.end'); s.cam(0,.48,.42,1.2); s.cam(0,.48,.42,1.28,dur=s.dur)

@shot('H06','h03-0.22')
def _(s):
    s.plate('shop_cu_bench',blur=6)
    y=s.actor('you',px=(1120,1560),ppm=740,yaw=10,emo='suspicious',look='down',R=(3,-31,18,'claw',0),L=(6,6,28,'grip',0)); y.hold(0,'L',PR.phone)
    y.do(0,dur=.12,ease='snap',bulge=.7); p=y.point('pocket',.1); s.prop(lambda c,t:PR.burst(c,p[0],p[1],t-.04,r=90,n=9),'mid'); s.sfx(.04,'crinkle1')
    y.do('h03:dollar-0.15',dur=.3,ease='back',R=(18,-4,30,'pinch',0),emo='smug',look=(-.5,-.3),bulge=0); y.hold('h03:dollar-0.15','R',PR.held_bill(1,20))
    y.do('h03:hang-0.45',dur=.25,look=(.6,-.1),emo='dry',yaw=22,L=(10,4,30,'grip',0)); y.do('h03:hang',dur=.12,L=(9,0,32,'fist',0),ease='snap'); y.do(s.T('h03:hang')+.25,dur=.3,L=(4,-34,10,'relax',0),emo='proud',look='cam',yaw=4); y.hold(s.T('h03:hang')+.42,'L',None); s.sfx('h03:hang','phone_hangup')
    s.cam(0,p[0]+70,p[1]-60,2.5); s.cam('h03:dollar-0.15',.49,.44,1.22,dur=.35,ease='back'); s.cam('h03:hang',.49,.43,1.34,dur=1.2)

# ================================================================== Christmas
def dress(s,which):
    if which=='wide':
        a=[s.project(x,3.85,2.62) for x in(-1.4,0,1.5,2.95)]; s.prop(lights(a,34,6),'back'); d=s.project(-2.42,4.15,1.62); s.prop(wreath(d[0],d[1],40),'back')
        b=[s.project(x,2.32,.80) for x in(-.55,.55,1.65,2.6)]; s.prop(lights(b,26,6,2),'front'); q=s.project(1.95,2.65,.93); s.prop(xtree(q[0],q[1],270),'front'); g=s.project(-2.05,2.35,0)
        for (x,y,w,c1,c2) in((2.35,1.9,120,'6fc3ff','ffd95a'),(2.75,2.0,90,'d6402f','fff3b0'),(2.55,1.7,76,'8f7bd8','ffd95a')): p=s.project(x,y,0); s.prop(gift(p[0],p[1],w,c1,c2),'front')
    elif which=='bench':
        a=[(-40,300),(560,290),(1240,300),(2340,290)]; s.prop(lights(a,30,10),'back'); q=s.project(-.28,2.62,.93); s.prop(xtree(q[0],q[1],330),'front'); b=[s.project(x,2.3,.84) for x in(-.75,.45,1.6,2.7)]; s.prop(lights(b,24,9,2),'front')
    else: s.prop(lights([(-60,330),(800,300),(1600,310),(2380,300)],16,20),'back')

@shot('H07','h04-0.35')
def _(s):
    s.plate('shop_wide'); dress(s,'wide'); fw=lambda c,a,h,g:(c.translate(0,20),PR.backpack(c,26,'8a5a3c'))
    p=s.actor('pop',(-1.75,1.20,0),yaw=62,emo='gentle',look=(.5,.2),layer=1,order=3); y=s.actor('you',(-2.40,1.55,0),yaw=62,emo='happy',look='pop',layer=1,order=2,L=(4,-16,34,'flat',0)); y.hold(0,'R',fw)
    k=s.dur-.55; p.walk(-.35,k,(-.62,1.20,0),stride=.36,swing=.6); y.walk(-.35,k,(-1.30,1.55,0),stride=.38,swing=.3); p.do(k-.1,dur=.35,yaw=14,emo='wow',look=(.3,.6)); y.do(k,dur=.35,yaw=30)
    for a in(p,y): a.do(-.3,dur=.01,hyaw=-16)
    p.do(k,dur=.3,hyaw=0); s.sfx(.1,'shop_bell'); s.sfx(.2,'footsteps_walk',-6)
    s.cam(0,.44,.54,1.04); s.cam(0,.43,.56,1.13,dur=s.dur)

@shot('H08','h04:first-0.12')
def _(s):
    s.plate('shop_bench',blur=4); dress(s,'bench')
    p=s.actor('pop',(.30,2.95,0),yaw=26,emo='neutral',look='you',pose='rest'); y=s.actor('you',(1.12,2.95,0),yaw=-22,emo='warm',look='pop')
    k=s.T('h04:look'); p.do(.15,dur=.35,L=(-6,4,20,'pinch',0),hpitch=4); p.do(k-.15,dur=.5,lean=13,emo='suspicious',look=(.55,.45),L=(-4,-30,14,'relax',0)); p.do('h04:hair',dur=.3,hroll=9,browd=9); y.do(k,dur=.3,emo='curious',look='up',lean=-5); y.do('h04:hair+0.1',dur=.3,emo='nervous',look='pop',L=(10,30,2,'claw',0),shiftb=-2)
    s.cam(0,.44,.44,1.42); s.cam(0,.45,.42,1.62,dur=s.dur)

@shot('H09','h05-0.10')
def _(s):
    s.plate('shop_cu_bench',blur=3); dress(s,'cu')
    p=s.actor('pop',px=(1120,1700),ppm=800,yaw=26,emo='dry',look=(.7,.15),lean=6,pose='rest'); p.do('h05:bet',dur=.35,emo='smug',hroll=-6,R=(8,-12,30,'relax',0)); p.do('h05:huh',dur=.2,emo='grin',browh=8,look=(.7,.1)); p.laugh('h05.end',s.dur,.8)
    s.cam(0,.49,.43,1.18); s.cam(0,.49,.42,1.36,dur=s.dur)

@shot('H10','h06-0.12')
def _(s):
    s.plate('shop_cu_bench',blur=3); dress(s,'cu')
    y=s.actor('you',px=(1120,1620),ppm=760,yaw=-14,emo='curious',look='down',R=(3,-31,20,'claw',0),L=(8,-30,14,'relax',0)); y.do('h06:nothing',dur=.3,R=(17,-14,34,'open',-55),emo='smug',look='down'); y.do(s.T('h06:nothing')+.42,dur=.3,emo='happy',look=(-.8,.2),hyaw=-8); y.laugh(s.T('h06:nothing')+.6,s.dur,.7)
    s.cam(0,.49,.46,1.2); s.cam(0,.49,.44,1.3,dur=s.dur)

@shot('H11','h06:not#2-0.1')
def _(s):
    s.plate('shop_bench',blur=2); dress(s,'bench')
    y=s.actor('you',(1.02,3.0,0),yaw=-22,emo='laugh',look='down',hpitch=6,side=-7,order=1); p=s.actor('pop',(.42,2.95,0),yaw=22,emo='laugh',look='you',L=(27,36,8,'claw',0),poleL=(.6,1,.3),order=2,side=4)
    p.wob(0,s.dur,'side',1.6,2.2); y.wob(0,s.dur,'hroll',6,2.2); p.laugh(0,s.dur); y.laugh(.1,s.dur); y.do('h06:cent',dur=.35,emo='happy',look='pop',hpitch=0); p.do('h06:cent',dur=.4,emo='gentle')
    s.cam(0,.44,.42,1.5); s.cam(0,.45,.45,1.2,dur=s.dur+.3)

# ================================================================== the bleachers again
NW=dict(tint=(.90,.88,1.02),shade=soft((.44,.40,.78)))   # moon + warm lamps: skin stays alive
NL=dict(dir=(.6,-.8),tint=(.72,.82,1.06),shade=(.36,.40,.74),rim=(.95,.95,1.0))
@shot('H12','h07-0.30')
def _(s):
    s.plate('bleach_wide_n' if have('bleach_wide_n') else 'bleach_wide',grade=None if have('bleach_wide_n') else dict(sat=.42,tint=(.40,.50,.98),bright=-.03)); s.light(**{**NL,'shade':soft(NL['shade'])})
    y=s.actor('you',(2.55,1.33,.47),sit=.38,yaw=22,emo='warm',pose='knees',look='nora'); n=s.actor('nora',(3.45,1.33,.47),sit=.38,yaw=-6,emo='happy',pose='lap',look='up')
    def stars(c,t):
        for i in range(70): x,y_=rnd(i)*PW,rnd(i,1.7)*420; c.drawCircle(x,y_,1.2+2.2*rnd(i,2.3),fill('ffffff',.35+.4*math.sin(t*2+i)**2,blur=.8))
        for fx,fy,k in((301/768,64/432,1.),(459/768,104/432,.68)): # the floodlights are on
            x,y_=fx*PW,fy*PH; c.drawCircle(x,y_,330*k,fill('cfe0ff',.30,blur=120*k)); c.drawCircle(x,y_,120*k,fill('fff6dc',.55,blur=44*k)); [c.drawCircle(x+(i-2)*24*k,y_+(j-1)*30*k+(i-2)*4*k,10*k,fill('fffbea',.95,blur=2)) for i in range(5) for j in range(3)]
        q=s.project(3.0,1.33,.9); c.drawOval(sk.Rect.MakeLTRB(q[0]-420,q[1]-90,q[0]+420,q[1]+170),fill('ffd9a0',.20,blur=70,blend=sk.BlendMode.kScreen))
        for i in range(46): x=(60+i*17.5)/1.; h=i*.9; c.drawCircle(x,612+10*math.sin(i*.9)+i*.4,4.2,fill(('ffd45e','ff9a6b','fff3c0')[i%3],.55+.4*math.sin(t*2+i*1.7)**2,blur=1.2))
    if not have('bleach_wide_n'): s.prop(stars,'back')
    x,y_=s.project(3.0,1.33,1.2); n.do('h07:back',dur=.4,look='you'); s.sfx(0,'cicadas_evening',-10)
    s.cam(0,x-260,y_-110,1.32); s.cam(0,x-30,y_-20,1.95,dur=s.dur+.2)

@shot('H13',"h07:it's-0.15")
def _(s):
    s.plate('bleach_two_n'); s.light(**NW)
    y=s.actor('you',SEAT['you'],sit=.38,yaw=14,order=2,emo='warm',pose='lap',look='up'); n=s.actor('nora',SEAT['nora'],sit=.38,yaw=-14,order=3,emo='worried',pose='crossed',look='down')
    n.tremble(0,s.dur,.9); n.do(.05,dur=.25,sh=7,hpitch=4); s.prop(lambda c,t:[(lambda u,h:c.drawCircle(h[0]-60-70*u,h[1]+90-30*u,16+34*u,fill('e8f0ff',.42*(1-u)*(u>0),blur=12)))(clamp((t-.35-k*.10)/.9),n.point('head',t)) for k in range(3)],'mid')
    y.do('h07:cold',dur=.2,look='nora',emo='worried'); y.do('h07:so',dur=.3,ease='smooth',emo='gentle',R=(-3,-7,16,'grip',0),L=(-3,-7,16,'grip',0),lean=5); y.do('h07:you#2',dur=.35,R=(20,-12,-2,'grip',0),L=(16,-10,-6,'grip',0),twist=16,lean=9,sh=5)
    s.cam(0,.50,.43,1.5); s.cam(0,.50,.42,1.62,dur=s.dur)

@shot('H14','h07:put-0.02')
def _(s):
    s.plate('bleach_two_n'); s.light(**NW)
    y=s.actor('you',SEAT['you'],sit=.38,yaw=34,order=2,cast=YNJ,emo='gentle',look='nora',lean=2,L=(8,14,30,'grip',0),R=(-2,10,34,'grip',0)); n=s.actor('nora',SEAT['nora'],sit=.38,yaw=-14,order=3,emo='worried',pose='crossed',look='down'); n.tremble(0,.5,.8)
    d=s.dur; y.do(.05,dur=d*.6,L=(20,8,36,'grip',0),R=(-12,16,42,'grip',0),lean=15,twist=10); n.do(.12,dur=.18,emo='shock',look='you'); n.do(d*.62,dur=.25,emo='shy',look='you',hroll=-5); k=y.root(0)[2]/100
    def jk(c,t):
        u=smooth((t-.03)/(d*.62)); a=y.point('handL',t); h=n.point('chest',t); x=lerp(a[0]+20,h[0]+6,u); y_=lerp(a[1],h[1]-26*k,u)-90*math.sin(math.pi*u); c.save(); c.translate(x,y_); c.rotate(lerp(-34,0,u)); jackhang(c,k*1.05,.35*math.sin(math.pi*u)); c.restore()
    s.prop(jk,'back'); s.sfx(.05,'sigh_cloth',-4); s.cam(0,.51,.42,1.62); s.cam(0,.52,.42,1.72,dur=d)

@shot('H15','h07:around+0.05')
def _(s):
    s.plate('bleach_cu_r_n',blur=2); s.light(**NW)
    n=s.actor('nora',px=(1180,1600),ppm=880,yaw=-24,jacket=True,emo='wow',look=(-.8,.1),R=(-2,-12,22,'grip',0),L=(-2,-14,22,'grip',0)); n.do('h07:nora',dur=.5,emo='shy',lean=-3,look=(-.6,.1),hroll=-8,R=(-10,-8,20,'grip',0),L=(-10,-10,20,'grip',0)); n.do(s.dur-.25,dur=.25,look=(.7,.7),emo='curious')
    s.cam(0,.50,.42,1.18); s.cam(0,.50,.42,1.30,dur=s.dur)

@shot('H16','h08-0.12') # mirrors A01
def _(s):
    s.plate('bleach_two_n'); s.light(**NW)
    y,n,c=trio(s,you=dict(emo='warm',pose='lap',look='nora'),nora=dict(emo='happy',pose='lap',look='you'),ch=dict(emo='smug',pose='knees',look='you'))
    c.do(0,dur=.45,lean=24,yaw=6,shiftb=6); c.do('h08',emo='grin',look='nora',pose='mid'); c.do('h08:two',look='nora',R=(26,-20,34,'open',-20),L=(26,-20,34,'open',-20))
    y.do('h08+0.25',look=(.5,.75),emo='curious',hroll=6); n.do('h08+0.4',look=(-.6,.7),emo='curious')
    n.do('h08:thing',dur=.12,emo='shock',look='you',lean=-5); y.do('h08:thing+0.1',emo='nervous',look='nora'); c.do('h08:thing',browd=8,hroll=-9); c.do('h08:yet',dur=.2,browd=12,browh=6,lean=28); n.do('h08:yet',dur=.3,emo='smug',look='you',lean=0,hroll=-6)
    s.cam(0,.50,.43,1.35); s.cam(0,.50,.42,1.55,dur=s.dur,ease='smooth'); s.sfx(0,'cicadas_evening',-14)

@shot('H17','h09-0.10') # mirrors A02, his turn
def _(s):
    s.plate('bleach_cu_l_n',blur=2); s.light(**NW)
    y=s.actor('you',px=(1090,1600),ppm=880,yaw=20,cast=YNJ,emo='shock',look=(.6,.5)); y.do('h09:us',dur=.16,ease='snap',emo='nervous',R=(-14,-10,18,'point',180),L=(30,-8,24,'point',0)); y.do('h09:nah',dur=.18,ease='snap',emo='dry',R=(24,-4,28,'open',-30),L=(24,-4,28,'open',-30),look=(.6,.4)); y.shake('h09:nah',1.2,16)
    y.do(s.T('h09:nah')+.35,dur=.3,smile=.8,skew=.4,blush=.6)
    s.cam(0,.47,.41,1.25); s.cam(0,.47,.41,1.36,dur=s.dur,ease='out')

@shot('H18','h09:just-0.18') # mirrors A03
def _(s):
    s.plate('bleach_two_n'); s.light(**NW)
    y,n,c=trio(s,you=dict(emo='nervous',pose='mid',look='chase'),nora=dict(emo='smug',pose='lap',look='you'),ch=dict(emo='suspicious',pose='chin',look='you',lean=16)); c.do(0,dur=.01,yaw=-16)
    y.do('h09:just+0.1',emo='shy',pose='clasp',look=(-.3,-.9),dur=.35,lean=5); y.do('h09:friends',dur=.4,smile=1,mw=1.2,blush=1,hyaw=-14); n.do('h09:friends',dur=.3,browd=8,hroll=6); c.do('h09:friends+0.15',emo='dry',look='nora',dur=.3)
    s.cam(0,.52,.40,1.62); s.cam(0,.50,.40,1.78,dur=s.dur)

@shot('H19','h09.end-0.10') # mirrors A04, now on HER pocket
def _(s):
    s.plate('bleach_two_n',blur=9); s.light(**NW)
    y,n,_=trio(s,chase=False,you=dict(emo='shy',pose='clasp',look='down'),nora=dict(emo='smug',pose='lap',look='you')); n.do(0,dur=.01,yaw=2,R=(14,-30,18,'relax',0))
    k=.16; p=n.point('pocket',k); n.do(k,bulge=1,dur=.18,ease='snap'); n.do(k,dur=.15,look='down',emo='curious'); n.do(k+.4,R=(6,-31,20,'claw',20),dur=.3)
    s.prop(lambda c,t:PR.burst(c,p[0],p[1],t-k,r=95,n=10),'front'); s.cam(0,p[0]+15,p[1]-70,3.1); s.cam(0,p[0],p[1]-10,3.9,dur=k+.05,ease='smooth'); s.cam(k+.1,p[0],p[1]-60,3.5,dur=.7); s.sfx(k,'crinkle_100'); s.shake(k,5,.3)

@shot('H20','h10:was-0.12')
def _(s):
    s.plate('bleach_cu_r_n',blur=3); s.light(**NW)
    n=s.actor('nora',px=(1200,1620),ppm=900,yaw=-20,jacket=True,emo='curious',look='down',R=(6,-31,20,'claw',0)); n.do(.05,dur=.18,look=(-.85,.05),emo='curious',hyaw=-6); n.do('h10:that',dur=.3,lean=-3,smile=.55,browd=10,mw=1.1); n.do(s.T('h10.end'),dur=.3,emo='smug')
    s.cam(0,.50,.42,1.28); s.cam(0,.50,.41,1.44,dur=s.dur)

@shot('H21','h11-0.10')
def _(s):
    s.plate('bleach_two_n'); s.light(**NW)
    y,n,c=trio(s,chase=False,you=dict(emo='nervous',pose='clasp',look='nora'),nora=dict(emo='smug',pose='lap',look='you'))
    n.do(.05,dur=.4,R=(8,-24,26,'flat',0)); n.do('h11:reaches',dur=.45,R=(3,-32,18,'claw',0),look='you',lean=3,browd=8); n.wob('h11:pocket',s.dur,'sway',.6,4); y.do('h11:reaches',dur=.2,emo='shock',lean=-6,hroll=-5); y.do('h11:pocket',dur=.3,emo='nervous',look='cam',lean=0)
    s.cam(0,.50,.42,1.5); s.cam(0,.52,.43,1.72,dur=s.dur)

@shot('H22','h11:you-0.1')
def _(s):
    s.plate('bleach_cu_l_n',blur=3); s.light(**NW)
    y=s.actor('you',px=(1120,1590),ppm=860,yaw=4,cast=YNJ,emo='nervous',look=(.8,0),pose='lap'); y.do('h11:look',dur=.3,look=(-.35,-.8),emo='shy',hyaw=-12,hpitch=-3); y.do('h11:shoes',dur=.35,round=.0,smile=.9,mw=1.1,blush=1) if 0 else y.do('h11:shoes',dur=.35,smile=.9,mw=1.15,blush=1,browh=4); y.wob('h11:shoes',s.dur,'sway',1.4,.9)
    s.cam(0,.49,.42,1.22); s.cam(0,.49,.44,1.36,dur=s.dur)

@shot('H23','h11.end+0.02')
def _(s):
    s.plate('bleach_cu_r_n',blur=4); s.light(**NW)
    n=s.actor('nora',px=(1180,1610),ppm=880,yaw=-14,jacket=True,emo='wow',look=(-.15,-.35),R=(3,-31,16,'fist',0)); n.do(0,dur=.28,ease='back',R=(12,-6,34,'pinch',0)); n.hold(0,'R',lambda c,a,h,g:(c.translate(-3,-7),c.rotate(-8+3*math.sin(a.q['t']*4)),PR.bill(c,100,23,bend=.35*math.sin(a.q['t']*2.6),glow=1)))
    n.do('h11b-0.05',dur=.2,look=(-.8,.1),emo='happy',blush=1,hroll=-7); n.do('h11b+0.12',dur=.3,smile=1,browa=5,low=.55); s.sfx(.05,'magic_shimmer',-10)
    s.cam(0,.49,.43,1.2); s.cam(0,.49,.42,1.36,dur=s.dur)

@shot('H24','h12-0.10') # the last picture
def _(s):
    s.plate('bleach_two_n'); s.light(**NW)
    y,n,c=trio(s,chase=False,you=dict(emo='shy',pose='lap',look='down'),nora=dict(emo='happy',pose='lap',look='you',R=(16,-6,30,'pinch',0)))
    n.hold(0,'R',PR.held_bill(100,19)); y.do('h12+0.1',dur=.4,emo='happy',look='nora',yaw=22); n.do('h12:got',dur=.5,R=(-5,-36,24,'relax',0)); n.hold(s.T('h12:got')+.35,'R',None); y.laugh('h12:got',s.T('h12:got')+.9,.6); n.laugh('h12:got',s.T('h12:got')+1.0,.6)
    a=s.T('h12:who'); n.do('h12:lied-0.1',dur=.45,look='cam',yaw=-6,emo='warm'); y.do('h12:lied+0.25',dur=.45,look='cam',yaw=6,emo='warm'); y.do(a,dur=.3,emo='curious',hroll=6); n.do(a+.15,dur=.35,emo='curious',hroll=-7,browd=7); e=s.T('h12.end')
    y.do(e+.35,dur=.35,emo='smug',hroll=0); n.do(e+.55,dur=.4,emo='smug',hroll=-3); y.do(e+1.35,dur=.4,look='nora',emo='happy',yaw=16); n.do(e+1.5,dur=.4,look='you',emo='happy',yaw=-18,side=-4); y.laugh(e+1.7,e+2.5,.6); n.laugh(e+1.8,e+2.6,.6); y.do(e+2.7,dur=.45,look='cam',emo='warm',yaw=6); n.do(e+2.9,dur=.45,look='cam',emo='warm',yaw=-8)
    s.cam(0,.50,.42,1.72); s.cam(0,.50,.42,1.60,dur=a,ease='lin'); s.cam(a,.425,.46,1.18,dur=s.dur-a,ease='smooth'); s.fade(s.dur-1.7,s.dur-.2); s.sfx(0,'cicadas_evening',-15)
