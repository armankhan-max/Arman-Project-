import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stage import *
from _ef import bigpocket,PALE,GOOD,variant
# ------------------------------------------------------------------ cast & helpers
NURSE=Look(h=1.03,hair='b5622f',hairhi='e08f55',style='bun',outfit='tee',top='6aa7e0',inner='6aa7e0',pants='4d7fc0',shoe='f2f2f2',fem=1,lash=1,sw=15,ww=13,skin='f6dcc0',leg=53)
ORDERLY=Look(h=1.08,hair='2d2433',hairhi='5a4a66',style='flat',outfit='tee',top='5cb8a8',inner='5cb8a8',pants='3f8f88',shoe='f2f2f2',sw=18.5,ww=14.5,skin='b97d55',leg=54)
BLANK=dict(emo='blank')
class Mis(Actor): # Nora got dressed in the dark: one red boot-sneaker, one yellow
    def leg(s,h): o=s.look.shoe; s.look.shoe='e8443a' if h=='R' else 'f2b134'; Actor.leg(s,h); s.look.shoe=o
def CUP(m):
    def f(c,a,h,g): c.translate(0,-6); c.scale(1.55,1.55); PR.cup(c,a,h,g,marsh=min(m,4)); [PR.rr(c,-2.6+i*2.2,-15.6,2.6,2.4,.8,'ffffff',.6) for i in range(m-3)]
    return f
def footsh(s,a):
    """close-ups on feet: tight contact shadows instead of the long body shadow"""
    a.shadow=0; rp=Actor(a.name,a.look,a.rig.seed)
    def f(c,t):
        x,y,m,pi=a.root(t); k=m/100*a.look.h; rp.draw(sk.Surface(4,4).getCanvas(),a.q(t),Light(),pitch=pi)
        c.drawOval(sk.Rect.MakeLTRB(x-26*k,y-4*k,x+34*k,y+9*k),fill('1c0f3c',.22,blur=5*k))
        for h in'RL': F=rp.B['an'+h]; g=max(0,F[1]-5.5); px,py=rp.pr((F[0],0,F[2]+3)); c.drawOval(sk.Rect.MakeLTRB(x+(px-13)*k,y+(py-3)*k,x+(px+13)*k,y+(py+4.5)*k),fill('160a33',.62*clamp(1-g/26,.12,1),blur=(1.4+g*.12)*k))
    s.prop(f,'back')
def nora(s,*a,**k): n=s.actor('nora',*a,**k); n.rig.__class__=Mis; return n
def img(name): return load(next(f'{d}/{name}.png' for d in(f'{W}/plates',f'{W}/build/b',f'{W}/build/la') if os.path.exists(f'{d}/{name}.png')))
FULL=sk.Rect.MakeWH(PW,PH); LIN=sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)
def P_(a): p=sk.Paint(AntiAlias=True); p.setAlphaf(clamp(a)); return p
def swing(s,u,closed='wait_doors',over=None):
    """corridor double doors: plate = wait_doors_open, u(t) 0 shut..1 open. over(t)=True → leaves in front of the actors"""
    cl=img(closed); q=lambda x,z:s.project(x,11.5,z); X0,XM,X1=2.545,3.475,4.405; f=s.blur
    def f_(front):
        def g(c,t):
            if bool(over(t) if over else False)!=front: return
            k=u(t)
            if k>=.995: return
            if not front and k<.5: c.drawImageRect(cl,FULL,LIN,P_(1-2*k))
            sc=math.cos(clamp(k)*1.25)
            for h in(X0,X1):
                a,b=q(h,2.18),q(XM,0); c.save(); c.translate(a[0],0); c.scale(max(.05,sc),1); c.translate(-a[0],0); c.clipRect(sk.Rect.MakeLTRB(min(a[0],b[0]),a[1],max(a[0],b[0]),b[1])); c.drawImageRect(cl,FULL,LIN); 
                if k>.02: c.drawRect(FULL,fill('1a1240',.35*math.sin(math.pi*k)))
                c.restore()
        return g
    s.prop(f_(False),'back'); s.prop(f_(True),'mid')
def lift(s,u):
    """elevator: plate = wait_elev (open), u(t) 0 shut..1 open; the leaves really slide"""
    cl=img('wait_elev_closed'); q=lambda x,z:s.project(-4.0-.1,2.35+x,z)
    def g(c,t):
        k=u(t)
        if k<.6: c.drawImageRect(cl,FULL,LIN,P_(1-k/.6))
        A,B=q(-.58,2.16),q(.58,0); m=q(0,1); l,r=min(A[0],B[0]),max(A[0],B[0]); w=(r-l)/2; c.save(); c.clipRect(sk.Rect.MakeLTRB(l,A[1],r,B[1]))
        for sg in(-1,1): c.save(); c.translate(sg*w*k*.92,0); c.clipRect(sk.Rect.MakeLTRB(l if sg<0 else m[0],A[1],m[0] if sg<0 else r,B[1])); c.drawImageRect(cl,FULL,LIN); c.restore()
        c.restore()
    s.prop(g,'back'); return g
def timelapse(s,t0,t1,cols=((.62,.70,1.0),(1.06,.94,.80)),n=2,y0=.55):
    """hours pass: window light crosses the room, the colour of the day changes, faces' shadows travel with it"""
    def ov(c,t):
        k=clamp((t-t0)/(t1-t0)); 
        for i in range(n):
            u=(k*n-i); 
            if -.3<u<1.3: x=lerp(2700,-700,(u+.3)/1.6); p=poly([(x,300),(x+420,300),(x+20,1300),(x-520,1300)]); c.drawPath(p,fill('ffdf9e',.30*math.sin(math.pi*clamp((u+.3)/1.6)),blur=26,blend=sk.BlendMode.kScreen)); [c.drawPath(poly([(x+dx,300),(x+dx+26,300),(x+dx-380,1300),(x+dx-420,1300)]),fill('2a1f60',.16,blur=8)) for dx in(120,270)]
        r,g,b=[lerp(p,q,.5-.5*math.cos(k*math.pi*2*n*.5)) for p,q in zip(*cols)]; c.drawRect(sk.Rect.MakeLTRB(-50,-50,PW+50,PH+50),fill((min(1,r),min(1,g),min(1,b),1),blend=sk.BlendMode.kMultiply))
    s.prop(ov,'top'); s.light(fn=lambda t:dict(dir=(math.cos(math.pi*((clamp((t-t0)/(t1-t0))*n)%1)),-.45)))
def folded(c,w=34):
    """the jacket, folded"""
    h=w*.62; PR.rr(c,-w/2,-h/2,w,h,w*.13,'d9822b',1.6); c.save(); c.clipRect(sk.Rect.MakeXYWH(-w/2,-h/2,w,h)); [c.drawPath(poly([(x*w*.06,-h/2),(x*w*.06,h/2)],False),stroke('b06526',.6,.6)) for x in range(-9,10)]; c.drawRect(sk.Rect.MakeLTRB(-w/2,h*.12,w/2,h/2),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
    p=limb([(-w*.34,-h*.42),(0,-h*.22),(w*.34,-h*.42)],[w*.09,w*.10,w*.09]); c.drawPath(p,stroke(INK,3)); c.drawPath(p,fill('fbf1dc')); PR.rr(c,-w*.30,-h*.02,w*.24,h*.34,1,'e39a48',1.1); c.drawPath(poly([(-w*.30,h*.10),(-w*.06,h*.10)],False),stroke(INK,1))
def brick(c,val,w=17,n=5):
    h=w*.44; d=n*.9; P=poly([(-w/2,-d),(w/2,-d),(w/2,0),(-w/2,0)]); c.drawPath(P,stroke(INK,2.4)); c.drawPath(P,fill('e6f1df')); [c.drawPath(poly([(-w/2,-i*.9),(w/2,-i*.9)],False),stroke('8aa894',.35)) for i in range(1,n)]
    c.drawRect(sk.Rect.MakeLTRB(-w*.1,-d,w*.1,0),fill('f7e3b0')); c.drawRect(sk.Rect.MakeLTRB(w*.12,-d,w/2,0),fill((.74,.66,.88,1),blend=sk.BlendMode.kMultiply)); c.save(); c.translate(0,-d-h*.30); c.scale(1,.62); PR.bill(c,val,w,ink=1.2); c.drawRect(sk.Rect.MakeXYWH(-w*.1,-h/2,w*.2,h),fill('fbf1dc')); c.drawRect(sk.Rect.MakeXYWH(-w*.1,-h/2,w*.2,h),stroke(INK,.7)); c.restore()
def specs(c,w=16):
    for sg in(-1,1): c.drawCircle(sg*w*.27,0,w*.20,fill('d9f1ff',.35)); c.drawCircle(sg*w*.27,0,w*.20,stroke(INK,1.6)); c.drawPath(poly([(sg*w*.27-w*.06,-w*.10),(sg*w*.27-w*.12,w*.02)],False),stroke('ffffff',1.1,.9)); c.drawPath(spline([(sg*w*.47,-w*.02),(sg*w*.56,w*.10),(sg*w*.36,w*.26)],False),stroke(INK,1.3))
    c.drawPath(spline([(-w*.07,-w*.02),(0,-w*.07),(w*.07,-w*.02)],False),stroke(INK,1.6))
def watch(c,w=14,t=0):
    for sg in(-1,1): PR.rr(c,-w*.17,sg*w*.55-w*.34,w*.34,w*.68,w*.06,'8a4f28',1.3); [c.drawCircle(0,sg*(w*.45+i*w*.13),w*.022,fill(INK)) for i in range(3)]
    c.drawCircle(0,0,w*.36,stroke(INK,2.6)); c.drawCircle(0,0,w*.36,fill('d9b25a')); c.drawCircle(0,0,w*.28,fill('fdf6e6')); [c.drawCircle(math.cos(a*math.pi/6)*w*.23,math.sin(a*math.pi/6)*w*.23,w*.016,fill(INK)) for a in range(12)]
    for a,L_,k in((-.9,.13,1.4),(.9,.19,1.1),(math.floor(t*2)/60*2*math.pi*5,.21,.5)): c.drawPath(poly([(0,0),(math.cos(a)*w*L_,math.sin(a)*w*L_)],False),stroke(INK if k>1 else 'd6402f',k))
def bag(c,w=40,t=0,items=1,cash=6):
    """clear hospital bag: glasses, watch, and a lot of money"""
    h=w*1.12; b=spline([(-w*.44,-h*.5),(w*.44,-h*.5),(w*.52,-h*.1),(w*.54,h*.36),(w*.36,h*.5),(0,h*.52),(-w*.36,h*.5),(-w*.54,h*.36),(-w*.52,-h*.1)],True,.13); c.drawPath(b,stroke(INK,2.6)); c.drawPath(b,fill('dcecfb',.62)); c.save(); c.clipPath(b,True)
    for i in range(cash): c.save(); c.translate((i%3-1)*w*.32+(i//3%2)*w*.05,h*.50-(i//3)*w*.155); c.rotate((i*37%7-3)*2.2); brick(c,100,w*.36,4); c.restore()
    if items: c.save(); c.translate(-w*.20,-h*.16); c.rotate(-9); specs(c,w*.40); c.restore(); c.save(); c.translate(w*.27,-h*.14); c.rotate(14); watch(c,w*.34,t); c.restore()
    c.drawPath(b,fill('eaf5ff',.16)); c.drawPath(poly([(w*.1,h),(w*.8,-h*.3),(w,h)]),fill((.80,.76,.94,1),blend=sk.BlendMode.kMultiply)); 
    for x,y,l in((-.40,-.25,.42),(-.33,-.32,.2),(.42,-.05,.3)): c.drawPath(spline([(x*w,y*h),(x*w+w*.02,y*h+l*h*.5),(x*w-w*.015,y*h+l*h)],False),stroke('ffffff',w*.022,.85))
    c.restore(); PR.rr(c,-w*.46,-h*.56,w*.92,h*.09,w*.02,'5a8fd6',1.6)
def seg(c,x,y,widths,r,col,prog=1e9,a=1.):
    """'writing' without letters: soft rounded word-bars"""
    n=0
    for w in widths:
        k=clamp(prog-n); n+=1
        if k<=0: break
        c.drawRoundRect(sk.Rect.MakeXYWH(x,y-r,w*k,2*r),r,r,fill(col,a)); x+=w+r*1.5
    return x
def ink_hand(c,x,y,k,ang,shape='claw',h='R',L=None,sleeve=1,shake=0.,slen=60):
    """huge cartoon hand with the jacket cuff; ang = pointing direction in degrees (90 = down), k px per cm"""
    L=L or Light((-.6,-.7),shade=(.74,.66,.89)); a=Actor('you'); a.c=c; a.L=L; a.I=Ink(c,L,1.35); a.B={'cy':0.}; r=math.radians(ang); u=np.array([math.cos(r),math.sin(r)])
    c.save(); c.translate(x,y); c.scale(k,k)
    if sleeve:
        P=limb([-u*slen,-u*8],[8.6,7.2]); a.I.body(P,'d9822b',5); cu=limb([-u*7.6,-u*4.6],[7.0,6.6]); a.I.body(cu,'fbf1dc',3)
    a.hand(np.array([0.,0.]),r,HAND[shape] if isinstance(shape,str) else shape,h); c.restore()
def lining(c,k=1.,t=0,pull=1.):
    """the pocket turned inside out (cm, hangs down from 0,0)"""
    c.save(); c.scale(k,k); w=7.5; h=15*pull; s_=math.sin(t*4)*.8; p=spline([(-w,-1),(w,-1),(w*.92+s_,h*.6),(w*.4+s_,h),(-w*.4+s_,h*1.02),(-w*.95+s_,h*.62)],True,.16); c.drawPath(p,stroke(INK,2.8)); c.drawPath(p,fill('f6ecd2')); c.save(); c.clipPath(p,True); [c.drawPath(poly([(x*2.6,-3),(x*2.6+s_,h*1.2)],False),stroke('d8b98a',.5,.8)) for x in range(-3,4)]; c.drawPath(poly([(1,h*1.3),(w*1.4,-4),(w*1.6,h*1.3)]),fill((.76,.68,.90,1),blend=sk.BlendMode.kMultiply)); c.restore(); c.restore()
SEAT=lambda i,dx=0:({1:-1.95,2:-1.35,3:-.75}[i]+dx,3.93,0.)
def pocketfx(s,a,k,r=85): p=a.point('pocket',s.T(k)+.02); s.prop(lambda c,t:PR.burst(c,p[0],p[1],t-s.T(k),r=r,n=9),'mid'); return p
# ================================================================== Thursday
@shot('G01','g01-0.5')
def _(s):
    s.plate('wait_doors_open'); X=3.62; e=s.dur-.10; yb=Track(9.0); yb.key(.35,12.9,max(1.4,e-.35),'smooth'); B=lambda t:yb.at(t)
    y=s.actor('you',(2.92,5.75,0),yaw=172,cast=PALE,emo='worried',look=(.2,0),layer=1); y.do(s.T('g01:wheel'),dur=.5,lean=4,R=(8,-34,16,'open',0)); y.do(s.dur-.75,dur=.6,hpitch=10,slump=.8,R=(5,-43,5,'relax',0))
    o=s.actor('orderly',(X+.62,9.3,0),yaw=180,cast=ORDERLY,emo='neutral',speaker='-',order=0); o.walk(.35,e,(X+.55,13.1,0)); n=s.actor('nurse',(X-.72,8.8,0),yaw=180,cast=NURSE,emo='gentle',speaker='-',order=1,L=(4,-20,30,'grip',0)); n.walk(.35,e,(X-.60,12.6,0)); n.do(.1,dur=.3,hyaw=20)
    p=s.actor('pop',(X,9.0,0),yaw=-8,emo='gentle',look=(-.75,0),legs=0,sit=.62,lean=-9,shadow=0,pose='lap',order=2,cast=variant('pop',outfit='gown',top='cfe6ee')); p.do(s.T('g01:wheel')-.1,dur=.4,R=(16,14,14,'open',0)); p.wob(s.T('g01:wheel')+.2,s.dur,'side',3,1.6); p.pos=Track((X,9.0,0)); p.pos.key(.35,(X,12.9,0),max(1.4,e-.35),'smooth')
    base=s.drawactor
    def da(c,a,t,L):
        if a is not p: return base(c,a,t,L)
        x,y_,m,_=p.root(t); k=m/100; j=.6*math.sin(t*23)*(.35<t<e); c.save(); c.translate(x,y_+j); c.scale(k,k); c.drawOval(sk.Rect.MakeLTRB(-52,-8,52,9),fill('160a33',.45,blur=5)) 
        for sg in(-1,1): PR.rr(c,sg*36-2,-60,4,54,1,'aeb9cc',1.4); c.drawCircle(sg*36,-5,5,stroke(INK,3)); c.drawCircle(sg*36,-5,5,fill('3a3552')); c.drawCircle(sg*36,-5,2,fill('cfd6e6'))
        PR.rr(c,-40,-134,80,76,9,'5f86b8',1.8); PR.rr(c,-33,-130,66,40,14,'f4f7fc',1.6); c.restore(); base(c,a,t,L)
        c.save(); c.translate(x,y_+j); c.scale(k,k); I=Ink(c,L,1.7); b=spline([(-42,-52),(-40,-80),(-22,-92),(-9,-86),(0,-90),(12,-87),(24,-93),(40,-80),(42,-52)],True,.14); I.body(b,'8fc0e6',7); [c.drawPath(spline([(dx,-86),(dx*1.1,-68),(dx*1.15,-54)],False),stroke(INK,.9,.4)) for dx in(-16,2,19)]; PR.rr(c,-46,-56,92,10,3,'dfe6f0',1.7); PR.rr(c,-46,-74,7,24,2,'cfd6e6',1.4); PR.rr(c,39,-74,7,24,2,'cfd6e6',1.4); PR.rr(c,-30,-40,60,5,2,'aeb9cc',1.4); c.restore()
    s.drawactor=da; s.sfx(.3,'doors_swing',-8); s.cam(0,.50,.49,1.22); s.cam(0,.505,.485,1.46,dur=s.dur)

@shot('G02','g01:nurse-0.12')
def _(s):
    s.plate('wait_doors',blur=5)
    y=s.actor('you',px=(860,1590),ppm=640,yaw=32,cast=PALE,emo='sad',look=(.8,-.2),pose='rest'); n=s.actor('nurse',px=(1480,1590),ppm=640,yaw=-34,cast=NURSE,emo='gentle',look='you',R=(-6,-20,34,'flat',0),L=(-4,-20,34,'flat',0),speaker='-')
    k=s.T('g01:hands'); n.do(k,dur=.4,ease='back',lean=9,R=(-6,-17,44,'flat',0),L=(-4,-17,44,'flat',0)); y.do(k+.15,dur=.35,look=(.5,-.75),emo='hurt',R=(2,-20,36,'open',0),L=(-4,-18,36,'open',0)); g=s.T('g01:plastic'); y.do(g,dur=.45,R=(-7,-28,25,'grip',0),L=(-7,-29,25,'grip',0),look='down',hpitch=-3); n.do(g+.1,dur=.4,lean=2,pose='clasp',emo='worried')
    def pack(c,t):
        a=np.mean([n.point('handR',t),n.point('handL',t)],0); b=np.mean([y.point('handR',t),y.point('handL',t)],0); u=smooth((t-g+.05)/.35); p=lerp(a,b,u); c.save(); c.translate(p[0],p[1]-20-26*math.sin(math.pi*u)); c.scale(6.4,6.4); folded(c,38); c.translate(3,-15); c.rotate(-6+3*math.sin(t*3)); c.scale(.62,.62); c.translate(0,-10); bag(c,38,t); c.restore()
    s.prop(pack,'mid'); s.sfx(g,'sigh_cloth',-6); s.cam(0,.50,.56,1.36); s.cam(0,.49,.57,1.52,dur=s.dur)

@shot('G03','g01b-0.10')
def _(s):
    s.plate('wait_cu',blur=12); a,b=s.T('g01b:watch')-.18,s.T('g01b:eleven')-.30
    def f(c,t):
        c.save(); c.translate(1150,690); c.rotate(1.6*math.sin(t*1.6)); c.scale(21,21); bag(c,42,t,cash=9); c.restore()
        ink_hand(c,1470,190,17,118,'grip','R'); 
    s.prop(f,'mid'); s.cam(0,.415,.44,2.35); s.cam(a,.60,.45,2.45,dur=.32,ease='smooth'); s.cam(b,.50,.60,1.42,dur=.40,ease='back'); s.cam(b+.5,.50,.59,1.30,dur=1.2)
    s.sfx(a,'clock_ticks',-6); s.sfx(b,'money_thud',-6)

@shot('G04','g01c-0.10')
def _(s):
    s.plate('wait_cu',blur=2); w=s.T('g01c:what')
    y=s.actor('you',px=(1150,1500),ppm=800,yaw=-10,cast=PALE,emo='sad',look='down',R=(-10,-20,26,'grip',0),L=(-10,-20,26,'grip',0)); y.hold(0,'L',lambda c,a,h,g:(c.translate(3,3),folded(c,40)))
    y.do(.35,dur=.3,look=(-.1,-.6)); y.do(w,dur=.6,emo='hurt',R=(-14,-9,22,'grip',0),L=(-14,-9,22,'grip',0)); y.do('g01c:okay-0.5',dur=.6,emo='cry',look='down',hpitch=8,sh=4) if 0 else (y.do('g01c:okay-0.5',dur=.6,emo='cry',look='down')); y.sob('g01c:okay-0.3',s.dur)
    s.cam(0,.50,.43,1.16); s.cam(0,.50,.43,1.46,dur=s.dur,ease='lin')

@shot('G05','g01d-0.10')
def _(s):
    s.plate('wait_seats')
    y=s.actor('you',SEAT(2),sit=.42,yaw=10,emo='tired',look=(.8,-.6),pose='lap'); b=s.T('g01d:brought'); y.do(b-.2,dur=.35,R=(-14,-14,30,'grip',0),L=(20,-20,18,'grip',0),lean=8,yaw=26,emo='sad'); y.do(b+.35,dur=.3,lean=0,L=(10,-26,20,'relax',0),R=(-2,-26,26,'flat',0),emo='sad')
    q=s.project(-.75,3.82,.47); m=s.ppm(-.75,3.82,.47)/100; k=b+.1
    def bp(c,t):
        x0=q[0]-0; u=clamp((t-b+.25)/.36); y_=lerp(q[1]+42*m,q[1],smooth(u))-30*m*math.sin(math.pi*u); hit=clamp(1-(t-b-.11)/.18) if t>b+.11 else 0; c.save(); c.translate(x0,y_); c.scale(m*(1+.08*hit),m*(1-.12*hit)); PR.backpack(c,40,money=0); c.restore()
    s.prop(bp,'mid'); s.sfx(b+.1,'money_thud'); s.cam(0,.52,.50,1.35); s.cam(0,.54,.50,1.5,dur=s.dur)

@shot('G06','g01d:almost-0.12')
def _(s):
    s.plate('wait_cu',blur=7); z=.22
    y=s.actor('you',px=(850,1470),ppm=660,yaw=20,emo='tired',look=(.55,-.9),pose='rest'); y.do(0,dur=.01,L=(18,-26,26,'grip',0),R=(6,-26,34,'grip',0)); y.do(z+.35,dur=.4,emo='worried'); y.do('g01d:school-0.1',dur=.35,emo='ashamed',look='down')
    def bp(c,t):
        u=back((t-z)/.34,1.8) if t>z else 0; c.save(); c.translate(1500,1330); c.scale(15,15)
        if u>0: c.drawCircle(0,-44,34,fill('fff1a8',.25*clamp(u),blur=9))
        w=36; h=w*1.15; c.save(); c.translate(0,(1-clamp(u))*18*(1 if u<1 else 0)-3*(u-1 if u>1 else 0)*4)
        for i in range(17): c.save(); c.translate((i%6-2.5)*5.6+(i//6)*1.7,-h*.88-(2-i//6)*3.4-(i*5%3)*1.4); c.rotate((i%6-2.5)*9+(i*31%17-8)); brick(c,[100,20,100,50,100,5][i%6],14,3) if i%2 else PR.bill(c,[100,20,50][i%3],15,bend=.3*math.sin(i),ink=.9); c.restore()
        c.restore(); PR.rr(c,-w/2,-h*.86,w,h*.86,w*.18,'5b6fd0',1.7); PR.rr(c,-w*.36,-h*.45,w*.72,h*.36,w*.08,'7484da',1.2); c.drawPath(poly([(-w*.36,-h*.36),(w*.36,-h*.36)],False),stroke(INK,1.1)); c.drawPath(spline([(-w*.46,-h*.80),(0,-h*.74),(w*.46,-h*.80)],False),stroke('ffd166',1.1)); c.drawRect(sk.Rect.MakeLTRB(w*.16,-h*.86,w*.5,0),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
    s.prop(bp,'mid'); s.sfx(0,'paper_unfold'); s.sfx(z,'bills_flutter',-4); s.cam(0,.52,.50,1.16); s.cam(0,.53,.50,1.30,dur=s.dur)

@shot('G07','g01d:case-0.35')
def _(s):
    s.plate('wait_wide')
    br=lambda c,a,h,g:(c.translate(0,2),brick(c,100,17,5)); y=s.actor('you',(-.35,2.55,0),yaw=30,emo='nervous',look=(.9,.2),R=(6,-10,38,'flat',0),L=(8,-12,36,'flat',0),order=5); y.hold(0,'R',br); y.hold(0,'L',br)
    n=s.actor('nurse',(1.55,2.0,0),yaw=-90,cast=NURSE,emo='tired',look=(-1,-.3),speaker='-',order=6,L=(-6,-16,26,'grip',0)); n.walk(-.5,s.dur+.6,(-2.9,2.0,0)); n.hold(0,'L',lambda c,a,h,g:PR.rr(c,-9,-10,18,23,1.5,'c98f5a',1.4))
    o=s.actor('orderly',(-3.9,3.0,0),yaw=90,cast=ORDERLY,emo='bored',look=(1,-.2),speaker='-',order=1); o.walk(.9,s.dur+1.6,(1.75,3.0,0))
    y.do(.45,dur=.55,yaw=-24,look='nurse',lean=5); y.do('g02',dur=.5,emo='sad',R=(6,-36,14,'relax',0),L=(6,-36,14,'relax',0),look='down',lean=0)
    x,y_=s.project(-.35,2.55,.95); s.cam(0,x+60,y_,1.42); s.cam(0,x-20,y_-10,1.62,dur=s.dur); s.sfx(0,'footsteps_walk',-10)

@shot('G08',"g02:there's-0.10")
def _(s):
    s.plate('wait_wide'); X=(.93,3.42,0)
    y=s.actor('you',X,yaw=150,emo='tired',look=(0,-.2),pose='rest'); y.do(.35,dur=.22,ease='in',lean=17,shiftb=6); k=.57; y.do(k,dur=.12,hpitch=2); x,y_=s.project(1.12,3.42,1.15); q=s.project(1.2,3.75,.5)
    s.shake(k,6,.25); s.sfx(k,'thud_glass',-4); s.sfx(k+.5,'vending_drop',-4); y.do(k+.62,dur=.25,look='down',hpitch=8)
    def snack(c,t): # a bag of crisps falls down inside, pity from a machine
        u=t-k-.18
        if u<0: return
        a=s.project(1.24,3.76,1.45); b=s.project(1.24,3.76,.42); y1=min(b[1],a[1]+.5*2300*u*u); c.save(); c.translate(a[0]+34,y1); c.rotate(40*min(1,u*2)); c.scale(3.2,3.2); PR.rr(c,-7,-9,14,18,2,'ffd166',1.6); c.drawCircle(0,0,4,fill('e8443a')); c.restore()
    s.prop(snack,'back'); s.light(dir=(.5,-.6),rim=(.8,.95,1.0)); s.cam(0,x+70,y_+20,1.9); s.cam(0,x+80,y_+16,2.2,dur=s.dur)

# ================================================================== the text
def phonebig(s,draw,cx=1150,cy=640,k=1.):
    def f(c,t):
        c.save(); c.translate(cx,cy); c.rotate(-3+.5*math.sin(t*1.1)); c.scale(k,k)
        for sg in(-1,1): # palms behind the phone
            for i in range(4): p=limb([(sg*400,60+i*105),(sg*300,40+i*105)],[52,46]); c.drawPath(p,stroke(INK,17)); c.drawPath(p,fill(LOOKS['you'].skin))
        PR.rr(c,-330,-600,660,1290,78,'2f2f4a',10); R=sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-296,-560,296,650),48,48); c.save(); c.clipRRect(R,True); c.drawRect(sk.Rect.MakeLTRB(-296,-560,296,650),fill('e9f2ff')); c.drawRect(sk.Rect.MakeLTRB(-296,-560,296,-440),fill('ffffff')); c.drawCircle(-220,-500,38,fill('1fa39a')); c.drawCircle(-220,-508,20,fill('fdf6ea')); c.drawArc(sk.Rect.MakeLTRB(-243,-534,-197,-486),180,180,True,fill('7d2f2b')); seg(c,-160,-500,(110,),11,'b9c3dc'); draw(c,t); c.restore()
        c.drawPath(poly([(60,-560),(296,-560),(296,200)]),fill('ffffff',.10)); c.restore()
    s.prop(f,'mid'); s.light(dir=(0,.2))
def bub(c,y,ws,mine,a=1.,prog=1e9,h=74,col=None):
    w=sum(ws)+(len(ws)-1)*21+64; x=270-w if mine else -270; c.drawRoundRect(sk.Rect.MakeXYWH(x,y-h/2,w,h),34,34,fill(col or('4f8df7' if mine else 'ffffff'),a)); seg(c,x+32,y,ws,14,'ffffff' if mine else 'a9b4cf',prog,a)
JOKE=(88,120,60,140,74,110,96,52,130,70,118,44,100); SORRY=(36,64,96); SURG=(76,48,130)
def thumbs(c,t,on):
    for sg,ph in((-1,0),(1,1.9)):
        tap=max(0,math.sin(t*15+ph))*on; bx,by=sg*430,760; tx,ty=sg*(150+40*math.sin(t*5+ph)*on),500-14*on+34*(1-tap)*on+90*(1-on); p=limb([(bx,by),(lerp(bx,tx,.55)+sg*30,lerp(by,ty,.5)-10),(tx,ty)],[92,66,50]); c.drawPath(p,stroke(INK,18)); c.drawPath(p,fill(LOOKS['you'].skin)); c.save(); c.clipPath(p,True); q=sk.Path(p); q.offset(-sg*0-26,-22); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(p,fill((.74,.68,.92,1),blend=sk.BlendMode.kMultiply)); c.restore(); c.drawOval(sk.Rect.MakeLTRB(tx-24,ty-40,tx+20,ty-2),stroke(INK,4,.45))
def field(c,rows,cur,t):
    h=84+52*(len(rows)-1); c.drawRect(sk.Rect.MakeLTRB(-296,372-h,296,650),fill('ffffff')); c.drawRoundRect(sk.Rect.MakeLTRB(-270,390-h,200,372),34,34,fill('eef2fb')); c.drawCircle(242,340,32,fill('4f8df7')); c.drawPath(poly([(230,346),(242,326),(254,346)],False),stroke('ffffff',7)); x=-240; y=390-h+42
    for i,r in enumerate(rows): x=seg(c,-240,y+i*52,r[0],13,'5b6687',r[1]) if r[1]>0 else -240
    if math.sin(t*9)>-.2: c.drawRect(sk.Rect.MakeXYWH(cur[0]-3,cur[1]-22,6,44),fill('4f8df7'))
    for i in range(3):
        for j in range(8-i): c.drawRoundRect(sk.Rect.MakeXYWH(-282+j*71+i*34,392+i*84,62,72),14,14,fill('d9e1f2'))

@shot('G09','g03-0.10')
def _(s):
    s.plate('wait_cu',blur=14,grade=dict(bright=-.05)); a=s.T('g03:joke'); w0=s.T('g03:write')
    def d(c,t):
        for y,ws,m in((-380,(90,60,130),0),(-285,(120,84),1),(-190,(70,150,60),0),(-95,(60,44),1)): bub(c,y,ws,m,.55)
        n=clamp((t-w0+.1)/max(.5,s.dur-w0))*13; rows=[(JOKE[:4],n),(JOKE[4:8],n-4),(JOKE[8:],n-8)][:1+int(n>4)+int(n>8)]; i=min(2,int(n>4)+int(n>8)); m=rows[-1]; done=int(clamp(m[1],0,len(m[0]))); field(c,rows,(-240+sum(m[0][:done])+done*20+14,390-(84+52*(len(rows)-1))+42+i*52),t)
        thumbs(c,t,clamp((t-w0+.2)*4))
    phonebig(s,d); s.sfx(w0,'phone_typing',-6); s.cam(0,.50,.46,1.05); s.cam(0,.50,.60,1.35,dur=s.dur)

@shot('G10','g03:and-0.05')
def _(s):
    s.plate('wait_cu',blur=4,grade=dict(sat=.8,tint=(.72,.78,.95)))
    y=s.actor('you',px=(1150,1560),ppm=880,yaw=-4,emo='warm',look='down',hpitch=-7,R=(-7,-15,30,'grip',0),L=(5,-43,5,'relax',0)); k=s.T('g03:delete'); y.do(k-.1,dur=.5,emo='sad',hpitch=-6); y.do(k+.35,dur=.3,look=(.4,-.4)); 
    y.hold(0,'R',lambda c,a,h,g:(c.scale(1.35,1.35),c.translate(1,-1),PR.phone(c,back_=True))); s.light(dir=(.12,.9),shade=(.50,.46,.80),tint=(.88,.95,1.06)); s.prop(lambda c,t:c.drawCircle(1150,930,420,fill('a9d4ff',.20,blur=120,blend=sk.BlendMode.kScreen)),'top')
    s.cam(0,.50,.43,1.24); s.cam(0,.50,.43,1.36,dur=s.dur); s.sfx(k,'phone_typing',-12)

@shot('G11','g03:then-0.08')
def _(s):
    s.plate('wait_cu',blur=14,grade=dict(bright=-.05)); a=s.T('g03:write#2') if 0 else s.T("g03:I'm")-.45; b=s.T("g03:pop's")-.05; e=s.dur-.42
    def d(c,t):
        u=smooth((t-e)/.28); off=-118*u
        for y,ws,m in((-285,(120,84),1),(-190,(70,150,60),0),(-95,(60,44),1)): bub(c,y+off,ws,m,.55)
        n=clamp((t-a)/.8)*3+clamp((t-b)/.75)*3
        if u<=0: rows=[(SORRY,n)]+([(SURG,n-3)] if n>3 else []); m=rows[-1]; done=int(clamp(m[1],0,3)); field(c,rows,(-240+sum(m[0][:done])+done*20+14,390-(84+52*(len(rows)-1))+42+(len(rows)-1)*52),t)
        else: field(c,[((10,),0)],(-228,348),t); yb=lerp(330,-40,back(u,1.1)); bub(c,yb,SORRY,1); bub(c,yb+88,SURG,1)
        thumbs(c,t,clamp((t-a+.2)*4)*clamp((e-t)*8+1))
    phonebig(s,d); s.sfx(a,'phone_typing',-6); s.sfx(e,'message_send'); s.cam(0,.50,.60,1.30); s.cam(e-.1,.50,.52,1.12,dur=.5)

@shot('G12','g03.end-0.12')
def _(s): # sent. nothing left to do but wait: two hours in a chair
    s.plate('wait_seats'); a=s.T('g04')+.05; b=s.dur
    y=s.actor('you',SEAT(2),sit=.42,yaw=4,emo='tired',look='down',R=(-10,-26,26,'grip',0),L=(-4,-36,24,'relax',0)); y.hold(0,'R',PR.phone); y.do(a-.05,dur=.3,look=(.7,.5),emo='worried',R=(-5,-38,24,'relax',0)); y.hold(a+.12,'R',None); y.do(a+(b-a)*.5,dur=.3,look=(-.6,-.2),lean=12,emo='sad',pose='knees',hroll=6)
    for i,(d,y_,t0,cs) in enumerate(((1,3.05,a-.1,NURSE),(-1,2.85,a+.25,ORDERLY),(1,2.95,a+.6,crowd_look(5)))): g=s.actor(f'g{i}',(-3.6 if d>0 else 1.0,y_,0),cast=cs,speaker='-',yaw=90*d,shadow=0); g.walk(t0,t0+.95,(1.0 if d>0 else -3.6,y_,0),run=False); g.tr['alpha'].v0=.30; g.tr['blur'].v0=16
    timelapse(s,a-.1,b+.1,n=2); s.sfx(a,'clock_ticks',-4); s.cam(0,.50,.50,1.22); s.cam(0,.50,.50,1.40,dur=s.dur)

# ================================================================== Nora
OPEN=lambda s,t0,d=.62:(lambda t:smooth((t-t0)/d))
@shot('G13','g04:elevator-0.45')
def _(s):
    s.plate('wait_elev'); k=.42; lift(s,OPEN(s,k)); g=s.T("g04:she's"); q=lambda x,z:s.project(-4.1,2.35+x,z)
    n=nora(s,(-4.62,2.38,0),yaw=0,emo='worried',look=(-.5,.2),pose='holdboth',lean=7); n.do(0,dur=.01,R=(10,-16,28,'grip',0),L=(10,-16,28,'grip',0),wind=.6); n.hold(0,'R',CUP(1)); n.hold(0,'L',CUP(4)); n.wob(0,s.dur,'sh',2.6,1.7); n.wob(0,s.dur,'mopen',.22,1.7); n.wob(0,s.dur,'bob',1.3,1.7)
    n.do(k+.45,dur=.25,emo='wow',look=(-.3,.1)); n.walk(g-.05,s.dur+.75,(-3.0,2.42,0)); base=s.drawactor
    def da(c,a,t,L): # stays behind the sliding leaves until they are open
        A,B=q(-.58,2.16),q(.58,0); w=OPEN(s,k)(t); m=q(0,1)[0]; h=abs(B[0]-A[0])/2*w*.92; c.save(); 
        if t<g: c.clipRect(sk.Rect.MakeLTRB(m-h,A[1],m+h,B[1]+60))
        base(c,a,t,L); c.restore()
    s.drawactor=da; bs=s.floorshadow; s.floorshadow=lambda c,a,t,L:bs(c,a,t,L) if t>k+.35 else None
    s.sfx(.08,'elevator_ding'); s.sfx(k,'doors_swing',-4); s.cam(0,.50,.50,1.16); s.cam(k,.50,.48,1.42,dur=s.dur-k)

@shot('G14','g04:different-0.62')
def _(s): # one red, one yellow
    s.plate('wait_wide',blur=5); T=s.dur; n=nora(s,(-2.35,1.75,0),yaw=80,emo='worried',pose='holdboth'); n.walk(-.35,T*.64,(-1.15,1.75,0),turn=18); k=T*.66
    footsh(s,n); a=s.project(-1.95,1.75,.15); b=s.project(-1.12,1.75,.17); s.cam(0,a[0],a[1]-20,3.8); s.cam(0,b[0],b[1]-20,4.0,dur=T*.66); s.cam(k,b[0],b[1]-10,5.0,dur=T-k); s.sfx(0,'footsteps_run',-8)
    q0=n.q
    def q(t): q=q0(t); u=t-k-.12; q['fpitchR']=(18*abs(math.sin(u*9)) if 0<u<.70 else q['fpitchR']); return q
    n.q=q

@shot('G15','g05-0.10')
def _(s):
    s.plate('wait_elev',blur=4)
    n=nora(s,px=(1150,1570),ppm=780,yaw=-14,emo='nervous',look=(-.7,.1),R=(10,-14,30,'grip',0),L=(10,-15,30,'grip',0)); n.hold(0,'R',CUP(1)); n.hold(0,'L',CUP(4)); n.wob(0,s.dur,'sh',2.8,1.5); n.wob(0,s.dur,'lean',2,1.5)
    n.do('g05:um',dur=.2,look=(.7,.5),emo='nervous',hroll=8); n.do('g05:in',dur=.25,look=(-.7,.1),emo='grin',hroll=-5); n.do('g05:neighborhood',dur=.3,L=(22,-6,24,'grip',0),browh=7); n.do(s.T('g05.end')-.05,dur=.3,emo='frozen',look=(-.7,.1)) 
    s.prop(lambda c,t:[PR.sparkle(c,0,0,0)] and None,'top') if 0 else None; s.cam(0,.50,.43,1.2); s.cam(0,.50,.42,1.34,dur=s.dur)

@shot('G16','g06-0.16')
def _(s):
    s.plate('wait_cu',blur=2)
    y=s.actor('you',px=(1150,1540),ppm=820,yaw=16,emo='curious',look=(.8,.1),R=(3,-31,18,'claw',0)); y.do(.02,dur=.12,ease='snap',bulge=.75); p=pocketfx(s,y,.03); s.sfx(.03,'crinkle2'); y.do(.1,dur=.2,look='down',emo='worried'); y.do('g06:twenty',dur=.32,ease='back',R=(16,-7,32,'pinch',0),bulge=0); y.hold('g06:twenty','R',PR.held_bill(20,21)); y.do('g06:dollars',dur=.4,emo='gentle',look=(-.45,-.35)); y.do('g06:dollars+0.45',dur=.4,emo='happycry',look=(.8,.1))
    s.cam(0,.50,.52,1.3); s.cam('g06:twenty',.49,.43,1.24,dur=.4); s.cam('g06:dollars',.49,.42,1.38,dur=2)

@shot('G17','g06:neighborhood-0.30')
def _(s):
    s.plate('wait_seats')
    y=s.actor('you',(-1.78,3.42,0),yaw=36,emo='gentle',look='nora',R=(6,-26,28,'pinch',0)); y.hold(0,'R',PR.held_bill(20,17)); n=nora(s,(-.98,3.42,0),yaw=-30,emo='frozen',look='you',R=(8,-16,28,'grip',0),L=(10,-16,28,'grip',0)); n.hold(0,'R',CUP(1)); n.hold(0,'L',CUP(4))
    k=s.T('g06:forty'); y.do(k-.2,dur=.35,look=(.62,-1),browd=5,emo='curious'); n.do(k+.15,dur=.25,look='down',emo='curious'); n.do(k+.5,dur=.3,emo='shy',look=(.6,.3),yaw=-12); n.feet=((8,0,0),(8,0,0)); 
    def ft(t): u=smooth((t-k-.42)/.3); return ((lerp(8,-5,u),0,lerp(0,-9,u)),(8,0,0))
    q0=n.q
    def q(t): n.feet=ft(t); return q0(t)
    n.q=q # hides the red shoe behind the yellow one
    s.cam(0,.49,.50,1.18); s.cam(k-.2,.50,.56,1.28,dur=.9); s.light(dir=(-.2,-1))

@shot('G17b','g06:forty-0.05')
def _(s): # the red shoe tries to hide behind the yellow one
    s.plate('wait_wide',blur=5); n=nora(s,(-1.05,1.75,0),yaw=-24,emo='shy',pose='holdboth'); y=s.actor('you',(-1.78,1.70,0),yaw=30); footsh(s,y); footsh(s,n); k=.28
    q0=n.q
    def q(t):
        u=smooth((t-k)/.30); v=smooth((t-k-.42)/.22); a=q0(t); a['footR']=(lerp(8,-6,u),6*math.sin(math.pi*u)+2.5*v*abs(math.sin((t-k)*11))*(t<k+1.3),lerp(0,-11,u)); a['fpitchR']=-22*u; a['footL']=(lerp(8,3,u),0,lerp(0,3,u)); a['sway']+=3*u; return a
    n.q=q; b=s.project(-1.35,1.75,.20); s.cam(0,b[0]+30,b[1]-6,5.0); s.cam(0,b[0]+75,b[1]-2,5.8,dur=s.dur); s.sfx(k,'shoe_squeak',-10)

@shot('G18','g07-0.10')
def _(s):
    s.plate('wait_seats',blur=4)
    y=s.actor('you',px=(800,1430),ppm=680,yaw=36,emo='hurt',look='nora',pose='rest'); n=nora(s,px=(1520,1430),ppm=680,yaw=-34,emo='sad',look='you',R=(8,-16,28,'grip',0),L=(8,-16,28,'grip',0)); n.hold(0,'R',CUP(1)); n.hold(0,'L',CUP(4))
    y.do('g07:made',dur=.3,lean=7,R=(12,-14,30,'open',-20),L=(12,-14,30,'open',-20)); n.do('g07:made',dur=.35,emo='worried'); y.do('g07:five',dur=.25,emo='ashamed',look='down',R=(5,-36,14,'relax',0),L=(5,-36,14,'relax',0)); n.do('g07:five',dur=.4,look=(-.3,-.7),emo='hurt',hyaw=14)
    s.cam(0,.50,.43,1.16); s.cam(0,.50,.42,1.28,dur=s.dur)

@shot('G19','g07:in-0.12')
def _(s):
    s.plate('wait_elev',blur=8); n=nora(s,px=(1150,1580),ppm=850,yaw=-26,emo='hurt',look=(-.2,-.7),R=(6,-20,26,'grip',0),L=(6,-20,26,'grip',0)); n.do('g07:front',dur=.4,look=(-.7,.05),emo='sad'); n.do('g07:everybody',dur=.3,look=(.4,-.6),lid=.5); s.light(tint=(.98,.96,.94)); s.cam(0,.50,.42,1.24); s.cam(0,.50,.42,1.34,dur=s.dur)

@shot('G20',"g07:I'm-0.12")
def _(s):
    s.plate('wait_cu',blur=2); y=s.actor('you',px=(1150,1560),ppm=880,yaw=22,emo='hurt',look=(.75,.05),sh=0) if 0 else s.actor('you',px=(1150,1560),ppm=880,yaw=22,emo='hurt',look=(.75,.05)); y.do('g07:so',dur=.35,emo='cry',lean=6,R=(-12,-12,20,'fist',0)); y.do(s.T('g07.end')+.05,dur=.3,look=(.3,-.5)); y.sob('g07:so',s.dur,.8)
    s.cam(0,.50,.42,1.26); s.cam(0,.50,.41,1.46,dur=s.dur)

@shot('G21','g08-0.12')
def _(s):
    s.plate('wait_elev',blur=6); n=nora(s,px=(1150,1580),ppm=850,yaw=-24,emo='sad',look=(-.75,.05),R=(8,-20,26,'grip',0),L=(8,-20,26,'grip',0)); n.do('g08',dur=.2,emo='dry',tear=.0); n.do('g08:such',dur=.3,emo='angry',lean=5,gloss=1,lid=.2); n.do('g08:jerk',dur=.35,emo='hurt',lean=0,look=(-.2,-.6)); s.light(tint=(.98,.96,.94)); n.do(s.T('g08.end')+.05,dur=.35,look=(-.75,.05))
    s.cam(0,.50,.42,1.28); s.cam(0,.50,.42,1.38,dur=s.dur)

@shot('G22','g09-0.14')
def _(s):
    s.plate('wait_seats',blur=5); y=s.actor('you',px=(900,1440),ppm=700,yaw=24,emo='worried',look='down',R=(3,-31,18,'flat',0)); n=nora(s,px=(1560,1430),ppm=680,yaw=-36,emo='sad',look='you',R=(8,-20,26,'grip',0),L=(8,-20,26,'grip',0)); n.hold(0,'R',CUP(1)); n.hold(0,'L',CUP(4))
    y.do('g09:nothing+0.25',dur=.3,look='nora',emo='sad',R=(8,-26,26,'open',-50)); y.nod('g09:means',2,7); y.do('g09:means',dur=.4,emo='gentle',browa=11,smile=.15); s.cam(0,.44,.45,1.32); s.cam(0,.45,.44,1.44,dur=s.dur)

@shot('G23','g10-0.12')
def _(s):
    s.plate('wait_seats',blur=6); y=s.actor('you',px=(780,1430),ppm=690,yaw=34,emo='sad',look='nora'); m1=CUP(1); m2=CUP(5)
    n=nora(s,px=(1450,1430),ppm=690,yaw=-30,emo='dry',look=(-.4,-.8),R=(9,-12,30,'grip',0),L=(9,-12,30,'grip',0)); n.hold(0,'R',m1); n.hold(0,'L',m2)
    k=s.T('g10:gives'); n.do(0,dur=.25,look=(-.45,-.7),hroll=-5); n.do(.36,dur=.25,look=(.35,-.7),hroll=6); n.do(k-.05,dur=.35,R=(4,-24,20,'grip',0),L=(-16,-10,44,'grip',0),twist=-22,look='you',emo='gentle',lean=7); y.do(k+.1,dur=.35,L=(-4,-12,40,'open',0),R=(-2,-14,36,'open',0),emo='wow',look=(.6,-.5)); g=s.T('g10:cup'); n.hold(g,'L',None); y.hold(g,'L',m2); y.do(g,dur=.4,L=(-9,-14,28,'grip',0),R=(-9,-16,28,'grip',0)); n.do(g+.1,dur=.4,L=(-6,-20,24,'grip',0),R=(-5,-16,26,'grip',0),twist=0,lean=0)
    y.do('g10:more',dur=.35,look='down',emo='gentle'); y.do('g10:marshmallows',dur=.4,look='nora',emo='happycry',tear=.5); n.do('g10:marshmallows+0.2',dur=.35,emo='warm',look=(.7,.3),blush=.5)
    s.cam(0,.50,.45,1.22); s.cam(k,.48,.46,1.36,dur=s.dur-k)

@shot('G24','g10.end+0.12')
def _(s): # four hours
    s.plate('wait_seats'); a=s.T('g11'); b=s.dur
    y=s.actor('you',SEAT(2),sit=.42,yaw=8,emo='sleepclosed',look='down',pose='lap',side=5,hroll=8,order=1); n=nora(s,SEAT(3,-.03),sit=.42,yaw=-10,emo='sleepclosed',look='down',pose='lap',side=-9,hroll=-12,order=2); y.wob(0,b,'lean',1.2,.35); n.wob(0,b,'lean',1.2,.35,1)
    cu=s.project(-1.05,3.3,.0) ; [s.prop((lambda x,m:lambda c,t:(c.save(),c.translate(*s.project(x,3.70,0)),c.scale(m,m),PR.cup(c,marsh=0,steam=False),c.restore()))(x,s.ppm(x,3.70)/100*1.0),'back') for x in(-1.62,-.55)]
    for i,(d,y_,t0,cs) in enumerate(((-1,3.0,a-.15,ORDERLY),(1,2.85,a+.35,crowd_look(9)))): g=s.actor(f'g{i}',(-3.6 if d>0 else 1.0,y_,0),cast=cs,speaker='-',yaw=90*d,shadow=0); g.walk(t0,t0+1.0,(1.0 if d>0 else -3.6,y_,0)); g.tr['alpha'].v0=.28; g.tr['blur'].v0=16
    timelapse(s,.0,b,cols=((.60,.66,1.0),(1.08,.92,.76)),n=3); s.sfx(a,'clock_ticks',-4); s.cam(0,.53,.50,1.25); s.cam(0,.54,.49,1.55,dur=b)

# ================================================================== the doctor
@shot('G25','g11:the-0.20')
def _(s):
    s.plate('wait_doors_open'); k=s.T('g11:swing')-.05; T=s.dur; d=s.actor('doctor',(3.45,12.6,0),yaw=0,emo='blank',look='cam',pose='rest',speaker='-'); d.walk(k-.45,T+1.6,(3.42,12.6-1.35*(T+2.05-k),0)); cr=lambda t:d.pos.at(t)[1]>11.3
    swing(s,lambda t:back((t-k)/.30,1.1) if t<k+.9 else 1.0,over=cr); s.sfx(k,'doors_swing'); s.sfx(k+.3,'footsteps_walk',-6); s.light(tint=(.90,.94,1.02)); s.cam(0,.51,.47,1.35); s.cam(k,.515,.46,1.9,dur=T-k,ease='smooth')

@shot('G26','g11:walking-0.15')
def _(s):
    s.plate('wait_seats'); y=s.actor('you',SEAT(2),sit=.42,yaw=16,emo='tired',look=(.9,.1),pose='lap',order=1); n=nora(s,SEAT(3,-.1),sit=.42,yaw=6,emo='tired',look=(.9,.1),pose='lap',order=2); y.do(.02,dur=.14,emo='shock',lean=-3); n.do(.14,dur=.14,emo='shock',L=(-2,-34,26,'relax',0)); y.do(.35,dur=.42,sitting=0,lean=14,ease='smooth',pose='brace'); y.do(.72,dur=.3,lean=2,emo='scared',pose='rest'); n.do(.55,dur=.3,look='you',emo='worried',R=(24,-24,22,'open',0))
    s.cam(0,.53,.50,1.5); s.cam(.3,.54,.46,1.36,dur=.6)

@shot('G27','g11:straight-0.05')
def _(s):
    s.plate('wait_doors',blur=3); T=s.dur; v=1.18; k=s.T('g11:face'); d=s.actor('doctor',(3.40,5.1+v*T,0),yaw=0,emo='blank',look='cam',pose='rest',speaker='-'); d.walk(-.6,T+.6,(3.38,5.1+v*T-v*(T+1.2),0))
    p0=d.root(0); h=lambda t:(lambda r:(r[0],r[1]-r[2]*1.36))(d.root(t)); 
    s.sfx(0,'footsteps_walk',-4); s.sfx(0,'heartbeat',-6); s.light(fn=lambda t:dict(dir=(.75*math.cos(t*2.2),-.7))) # passes under one ceiling lamp after the other
    a,b=h(0),h(T); s.cam(0,a[0],a[1]+170,1.45); s.cam(0,b[0],b[1]+90,1.75,dur=T,ease='lin')

@shot('G28','g12-0.14')
def _(s):
    s.plate('wait_doors',blur=8); d=s.actor('doctor',px=(1150,1690),ppm=820,yaw=-10,emo='blank',look=(-.4,-.1),pose='rest'); d.do('g12',dur=.35,emo='gentle'); d.do('g12:great',dur=.35,R=(9,-16,28,'open',-30),lean=3); d.do("g12:he's",dur=.3,emo='warm',look=(-.45,-.15)); d.nod("g12:fine",1,6); d.do('g12:fine+0.35',dur=.4,pose='clasp',lean=0)
    s.cam(0,.50,.42,1.3); s.cam(0,.50,.42,1.42,dur=s.dur)

@shot('G29','g13-0.12')
def _(s):
    s.plate('wait_cu',blur=3); y=s.actor('you',px=(1150,1570),ppm=880,yaw=14,emo='wow',look=(.55,.25)); k=s.T('g13'); y.do(k+.12,dur=.3,emo='blank',browa=7,eye=1.15); s.light(fn=lambda t:dict(amount=lerp(1,1.0,1),dir=(-.6+.5*smooth((t-k)/.7),-.8+.9*smooth((t-k)/.7)),shade=[lerp(a,b,smooth((t-k)/.7)) for a,b in zip((.70,.70,.90),(.52,.46,.76))])); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('140a38',.38*smooth((t-k)/.6))),'screen')
    s.cam(0,.50,.42,1.32); s.cam(0,.50,.41,1.62,dur=s.dur); s.sfx(k+.1,'heartbeat',-4)

@shot('G30','g13:heard-0.25')
def _(s): # the kitchen, two nights ago
    s.plate('kitchen_cu_r' if 'pop' in str(json.load(open(next(p for p in(f'{W}/plates/kitchen_cu_r.json',f'{W}/build/la/kitchen_cu_r.json') if os.path.exists(p)))).get('marks')) else 'kitchen_cu_l',blur=6); p=s.actor('pop',px=(1150,1640),ppm=840,yaw=-12,cast=GOOD,emo='gentle',look=(-.4,0),speaker='-'); p.do(.15,dur=.3,smile=.75,browa=9); p.nod(.25,1,6); s.grade(sat=.35,sepia=.35,contrast=1.08); s.cam(0,.50,.42,1.35); s.cam(0,.50,.42,1.55,dur=s.dur); s.sfx(0,'whoosh_soft',-6); s.sfx(.2,'crinkle_100',-14); s.fade(0,.12,.55,0,'fff6e0')

@shot('G31','g14-0.14')
def _(s):
    s.plate('wait_cu',blur=12); y=s.actor('you',px=(1150,1700),ppm=1250,yaw=6,emo='scared',look=(.4,.1)); k=s.T('g14:check'); y.do(k-.2,dur=.25,look=(-.25,-.9)); y.do(k+.35,dur=.18,look=(.4,.15),eye=1.35); y.tremble(0,s.dur,.35); s.light(dir=(-.1,.5),shade=(.52,.46,.76)); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('140a38',.36)),'screen') ; hp=y.point('head',.2)
    s.cam(0,hp[0],hp[1]+30,1.62); s.cam(0,hp[0],hp[1]+40,2.05,dur=s.dur,ease='lin'); s.sfx(0,'heartbeat',-2)

@shot('G32','g14:really-0.35')
def _(s): # the hand does not want to go
    s.plate('wait_cu',blur=16); L=Light((-.5,-.6),shade=(.62,.52,.78)); T=s.dur
    def f(c,t):
        bigpocket(c,t,0,0,True,L); u=smooth((t-.1)/(T*.45)); r=smooth((t-T*.60)/.18); x=1420-120*u+230*r; y=430+70*u-160*r; ink_hand(c,x+7*math.sin(t*41),y+6*math.sin(t*53),27,128+10*r,'claw' if r<.5 else 'fist','L',L,slen=52)
    s.prop(f,'mid'); s.cam(0,.50,.50,1.16); s.cam(0,.48,.52,1.36,dur=T); s.sfx(0,'heartbeat',0)

@shot('G33','g14:you#4-0.10')
def _(s): # …but it goes
    s.plate('wait_cu',blur=16); L=Light((-.5,-.6),shade=(.62,.52,.78)); T=s.dur; k=s.T('g14:hand')-.1; m=s.T('g14:pocket')
    def f(c,t):
        o=smooth((t-.05)/.35); g=smooth((t-k)/max(.4,(m-k)+.25)); sw=.30*g+.05*g*math.sin(t*9); bigpocket(c,t,sw,o,False,L); my=700-330+10
        c.save(); q=sk.Path(); q.addRect(sk.Rect.MakeLTRB(-200,-300,2600,my+46)); c.clipPath(q,True); ink_hand(c,1040-40*g+4*math.sin(t*37)*(1-g),lerp(150,640,g),27,100,'flat','L',L,slen=60); c.restore()
        c.save(); c.clipRect(sk.Rect.MakeLTRB(620,my+20,1390,my+70)); c.drawRect(sk.Rect.MakeLTRB(620,my+34,1390,my+70),fill((.62,.48,.62,1),blend=sk.BlendMode.kMultiply)); c.restore()
    s.prop(f,'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('0d0626',.45*smooth((t-m)/.5))),'screen'); s.cam(0,.46,.42,1.22); s.cam(0,.445,.50,1.75,dur=T,ease='smooth'); s.sfx(m-.1,'sigh_cloth',-6)

@shot('G34','g15-0.12')
def _(s):
    s.plate('wait_seats',blur=5); y=s.actor('you',px=(1150,1440),ppm=720,yaw=6,emo='scared',look='down',R=(3,-31,18,'fist',0)); k=s.T('g15'); y.do(k,dur=.2,ease='back',R=(17,-33,24,'pinch',0),emo='shock',look=(-.35,-.8)); y.do(k+.62,dur=.35,emo='wow',look='cam')
    def ln(c,t):
        if t<k: return
        p=y.point('pocket',t); h=y.point('handR',t); u=back((t-k)/.2,1.4); c.save(); c.translate(p[0]-16,p[1]-30); c.rotate(math.degrees(math.atan2(h[0]-p[0],h[1]-p[1]+90))*-1*.62); lining(c,7.2,t,clamp(u,0,1.2)); c.restore()
        v=t-k-.1
        if v>0: c.drawCircle(p[0]-40+18*math.sin(v*3),p[1]+100+min(260,150*v),7,fill('d9c39a')); c.drawCircle(p[0]-40+18*math.sin(v*3),p[1]+100+min(260,150*v),7,stroke(INK,3))
    s.prop(ln,'mid'); s.sfx(k,'sigh_cloth',-6); p=y.point('pocket',0); s.cam(0,p[0]+40,p[1]-60,2.3); s.cam(k+.10,.50,.54,1.42,dur=.42,ease='back'); s.cam(k+.55,.50,.53,1.52,dur=1)

@shot('G35','g16-0.10')
def _(s):
    s.plate('wait_seats',blur=2); d=s.actor('doctor',(-.42,3.36,0),yaw=-34,emo='gentle',look='you',pose='clasp',order=1); y=s.actor('you',(-1.50,3.26,0),yaw=20,emo='happycry',look=(.2,.3),order=3,speaker='-'); n=nora(s,(-2.6,3.32,0),yaw=70,emo='wow',look='you',order=2)
    y.do(.15,dur=.3,emo='cry',mopen=.55,crouch=.45,lean=16,hpitch=6,R=(-13,16,20,'open',0),L=(-13,16,20,'open',0)); y.sob(.15,s.dur,1.5); y.do('g16:hard',dur=.3,emo='happycry',mopen=.5,crouch=.25,lean=-8,R=(-14,-22,18,'flat',0),L=(-10,-20,22,'flat',0),look='up'); y.laugh('g16:hard',s.dur,1.2)
    n.walk(.2,.95,(-1.95,3.32,0)); n.do(.95,dur=.3,yaw=42,R=(-4,-10,34,'flat',0),L=(10,0,34,'flat',0),emo='happycry',tear=.6,lean=7); d.do('g16:hard',dur=.25,emo='curious',lean=4); d.do('g16:doctor',dur=.25,emo='worried',look='you',R=(8,-14,30,'open',0)); d.do('g16:heard',dur=.2,emo='shock',lean=-3)
    ln=lambda c,t:(lambda p:(c.save(),c.translate(p[0],p[1]-6),lining(c,y.root(t)[2]/100,t),c.restore()))(y.point('pocket',t)); s.prop(ln,'mid'); s.cam(0,.49,.49,1.30); s.cam(0,.53,.50,1.24,dur=s.dur*.55)

@shot('G36','g17-0.10')
def _(s):
    s.plate('wait_seats',blur=5); d=s.actor('doctor',px=(1380,1500),ppm=720,yaw=-26,emo='nervous',look='you',order=2); y=s.actor('you',px=(640,1475),ppm=690,yaw=40,emo='happycry',look=(.2,.6),R=(-13,14,20,'fist',0),L=(4,-32,16,'relax',0),order=1); y.do(0,dur=.01,mopen=.5,lean=-5); y.sob(0,s.dur,1.2); y.laugh(0,s.dur)
    d.do('g17',dur=.15,ease='snap',R=(17,-4,30,'open',0),L=(17,-4,30,'open',0),lean=9,browh=6); d.wob('g17',s.T('g17:fine'),'twist',9,3.2); d.wob('g17',s.T('g17:fine'),'hyaw',12,3.0); d.do('g17:fine',dur=.18,ease='snap',R=(17,-2,28,'thumb',0),L=(17,-2,28,'thumb',0),emo='grin',sweat=1); d.do('g17:fine#2',dur=.15,ease='snap',R=(20,8,28,'thumb',0),L=(20,8,28,'thumb',0),lean=14,browh=9,eye=1.2); y.do('g17:fine#2',dur=.3,look='doctor'); s.sfx('g17','sigh_cloth',-12)
    s.cam(0,.50,.43,1.16); s.cam(0,.52,.42,1.28,dur=s.dur)

@shot('G37','g18-0.16')
def _(s): # the hug, one hand still in the empty pocket
    s.plate('wait_seats',blur=5); n=nora(s,px=(1390,1490),ppm=770,yaw=-38,emo='happycry',look=(-.5,-.1),side=6,hroll=9,R=(-10,-6,34,'flat',0),L=(-16,-4,36,'flat',0),order=1); n.do(0,dur=.01,tear=.5,low=.7); y=s.actor('you',px=(1010,1490),ppm=770,yaw=26,emo='happycry',look='down',side=-3,L=(20,-8,24,'flat',0),R=(6,-28,20,'flat',0),order=2,lean=4)
    y.do('g18:nothing-0.05',dur=.4,look=(-.1,.15),emo='happycry',low=.55); y.do(s.T('g18.end')+.15,dur=.35,emo='closed',tear=1,smile=.95,browa=8); n.do(s.T('g18.end')+.2,dur=.4,emo='closed',smile=.8,hroll=14); y.sob(0,s.dur,.6); k=y.root(0)[2]/100
    ln=lambda c,t:(lambda p:(c.save(),c.translate(p[0],p[1]-6),lining(c,k,t),c.restore()))(y.point('pocket',t)); s.prop(ln,'mid')
    s.light(fn=lambda t:dict(dir=(.75,-.55),tint=(1.05,.98,.90),shade=(.74,.62,.78))); s.prop(lambda c,t:c.drawPath(poly([(1700,-100),(2500,-100),(1500,1400),(300,1400)]),fill('ffd98a',.20,blur=60,blend=sk.BlendMode.kScreen)),'top'); s.cam(0,.50,.46,1.18); s.cam(0,.505,.44,1.36,dur=s.dur)
