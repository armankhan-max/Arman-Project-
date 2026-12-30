import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
CX,CY,CH=.80,2.10,1.92
def corner(a): r=math.radians(a); return CX-CH*math.sin(r),CY,CH*math.cos(r)
def cab(s,ang,where='back'): layer(s,'cab',lambda t:(0,0,-ang(t),CX,CY,0),where); decal(s,1.35,2.2,lambda c,t:None)
def edge(s,ang,d): r=math.radians(ang); x,y,_=pk(s,CX-d*math.sin(r)+.02,CY,d*math.cos(r)); return ('px',x,y,8)
AX=41.
def book(c,s=1.,flip=0.):
    c.save(); c.scale(s,s)
    for g in(-1,1): p=poly([(0,2),(g*13,-2),(g*13,-17),(0,-13)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('9a6fd0')); q=poly([(0,1),(g*12,-3),(g*12,-17.6),(0,-13.6)]); c.drawPath(q,fill('fffdf6')); c.drawPath(q,stroke(INK,.8)); [c.drawPath(poly([(g*2.4,-10.6+j*3),(g*10,-13+j*3)],False),stroke('b8c0e0',.8)) for j in range(4)]
    if 0<flip<1: X=13*math.cos(math.pi*flip); p=poly([(0,1),(X,-3-7*math.sin(math.pi*flip)),(X,-17.6-7*math.sin(math.pi*flip)),(0,-13.6)]); c.drawPath(p,stroke(INK,1.2)); c.drawPath(p,fill('ffffff'))
    c.restore()
def mayap(s,painting=True):
    m=s.actor('maya',(-.72,1.15,0),yaw=-48,sit=.60,sitting=1,emo='happy',look=(-.6,.1),L=(5,-26,20,'relax',0))
    def br(c,a=None,h=None,ang=0): c.rotate(-38); st_=limb([(0,8),(0,-13)],[1.3,1.6]); c.drawPath(st_,stroke(INK,2.2)); c.drawPath(st_,fill('e0924a')); b=spline([(-2.4,-13),(-2.8,-18),(0,-23),(2.8,-18),(2.4,-13)],True,.14); c.drawPath(b,stroke(INK,2.2)); c.drawPath(b,fill('ff7fa6'))
    m.hold(-1,'R',br)
    if painting: m.touch(-1,'R',lambda t:(-1.36+.06*math.sin(t*2.1),1.0,1.17+.09*math.sin(t*3.3)),.01,'grip'); m.wob(-1,s.dur+1,'hroll',4,.8)
    return m
def reader(s,at=(.12,1.55,0),yaw=18,**k):
    d=dict(emo='bored',look=(-.1,-.9),hpitch=9); d.update(k); y=tyl(s,at,yaw=yaw,**d); y.do(-1,dur=.01,L=(-2,-20,25,'flat',0)); s._pg=[]; B=lambda t:bpx(y,'wrL',(-6,5,5))(t)
    def f(c,t):
        x,yy,p=B(t); fl=0
        for q in s._pg: 
            if 0<t-q<.35: fl=(t-q)/.35
        c.save(); c.translate(x,yy); c.rotate(-6); c.scale(p/100,p/100); book(c,.95,fl); c.restore()
    s.prop(f,'mid'); return y
@shot('G01','g01-0.14')
def _(s):   # the face she wears
    W0=s.T; D=s.dur; q=W0('g01:exhausting')-.08; y=cu(s,'art_mid','tum',x=1120,y=1600,ppm=900,blur=8,z0=1.14,z1=1.26,cy=.42,yaw=4,emo='bored',gl=1,look=(0,0)); y.touch(-1,'R',lambda t:y.bone('head',t,(-3,-24,34)),.01,'grip'); y.touch(q,'R',None,.35); y.do(q,dur=.35,R=(12,-20,26,'grip',0),emo='tired',lean=6,hpitch=8); y.do(q+.45,dur=.35,emo='closed',hroll=-7)
    def mp(t): a=bpx(y,'head',(-3,-24,34))(max(t,.01)); b=bpx(y,'wrR',(0,3,6))(max(t,.01)); u=smooth((t-q)/.35); return tuple(lerp(i,j,u) for i,j in zip(a,b))
    def mk(c,a=None,h=None,ang=0):
        st_=limb([(0,12),(0,-10)],[1.4,1.4]); c.drawPath(st_,stroke(INK,2.4)); c.drawPath(st_,fill('e0a55e')); c.save(); c.translate(0,-21); c.scale(1.12,1.12); c.drawCircle(0,0,16,stroke(INK,3.4)); c.drawCircle(0,0,16,fill('ffd23f')); c.drawCircle(-4,-5,8,fill('ffe27a',.6)); [c.drawPath(spline([(g*6-3.4,-2.4),(g*6,-6),(g*6+3.4,-2.4)],False),stroke(INK,1.9)) for g in(-1,1)]; m_=spline([(-8.4,3),(0,5),(8.4,3),(5,10.4),(-5,10.4)],True,.15); c.drawPath(m_,stroke(INK,2)); c.drawPath(m_,fill('ffffff')); [c.drawCircle(g*11,2.6,2.4,fill('ff9a7a',.8)) for g in(-1,1)]; c.restore()
    s.prop(lambda c,t:(lambda x,yy,p:(c.save(),c.translate(x,yy),c.scale(p/100,p/100),c.rotate(26*smooth((t-q)/.35)+3*math.sin(t*2)),mk(c),c.restore()))(*mp(t)),'front'); s.sfx(0,'pop',-2); s.sfx(q,'breath',4); s.sfx(q+.1,'whoosh_soft',-6)
@shot('G02','g02-0.12')
def _(s):   # Tuesday, the art room
    s.plate('art_mid'); s.cx0=0; D=s.dur; cab(s,lambda t:0); m=mayap(s); y=reader(s,(.30,1.55,0)); s._pg.append(1.2); s.sfx(1.2,'crinkle2',-10); s.sfx(.1,'birds_day',-14); s.sfx(.3,'sigh_cloth',-14); ap(s,0,-1.2,1.3,1.25,1.65); ap(s,.05,.10,1.4,1.12,1.24,dur=D-.1)
@shot('G02b','g02:fifty-kilo-0.10')
def _(s):   # one bolt gives up
    s.plate('art_mid'); s.cx0=1; W0=s.T; D=s.dur; k=W0('g02:steel'); g=W0('g02:tilts')-.05; an=lambda t:(1.0*math.sin(t*30)*math.exp(-6*max(0,t-k)) if t>k else 0)+2.2*smooth((t-k)/.4)+3.6*smooth((t-g)/.6); cab(s,an); m=mayap(s); y=reader(s,(.30,1.55,0)); 
    fallp(s,lambda c,t:(R(c,-3.6,-3.6,7.2,7.2,1.4,'c9d2e4',1.4),c.drawPath(poly([(-2,0),(2,0)],False),stroke(INK,1.2))),(1.86,2.0,.30),(.7,-.9,2.2),k,spin=700); s.prop(lambda c,t:PR.burst(c,*pk(s,1.86,2.0,.30)[:2],t-k,r=170,n=12,col='ffffff'),'mid'); s.prop(lambda c,t:dust(c,*pk(s,1.85,2.0,.03)[:2],t-k,50,8,'fff3dc'),'mid')
    s.sfx(k,'metalsnap',2); s.sfx(k+.05,'metalcreak',6); s.sfx(k+.6,'clink',-6); s.sfx(g,'metalsqueeze',0); s.shake(k,7,.3); ap(s,0,1.35,2.1,1.0,1.72); ap(s,k,1.5,2.1,.62,2.1,dur=.35); ap(s,g-.05,1.0,2.1,1.35,1.85,dur=.7)
@shot('G02c','g02:straight-0.10')
def _(s):   # and Maya hums
    s.plate('art_mid'); s.cx0=0; W0=s.T; D=s.dur; an=lambda t:5.8+7.0*(clamp(t/D)**1.8); cab(s,an); m=mayap(s); y=reader(s,(.10,1.60,0))
    s.prop(lambda c,t:(lambda A,B_,C_,E_:c.drawPath(poly([A[:2],B_[:2],C_[:2],E_[:2]]),fill('2a1f50',.30*smooth(t/.6))))(pk(s,.8,1.7,0),pk(s,1.9,1.7,0),pk(s,.5-1.7*t/D,.75,0),pk(s,-.2-1.9*t/D,.75,0)),'back'); s.prop(lambda c,t:c.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeLinear([(1500,0),(500,700)],[skc('2a1f50',.34*smooth(t/D)),skc('2a1f50',0)]))),'screen')
    m.do(.5,dur=.3,emo='closed',hroll=6); m.wob(.4,D+1,'sway',2,1.4); s.sfx(0,'metalcreak',6); s.sfx(.2,'whoosh_soft',0); [s.sfx(.3+.35*i,'clink',-12) for i in range(4)]; ap(s,0,.25,1.6,1.25,1.42); ap(s,.03,-.25,1.4,1.22,1.62,dur=D)
@shot('G03','g03-0.14')
def _(s):   # two fingers
    s.plate('art_mid'); s.cx0=0; W0=s.T; D=s.dur; h=W0('g03:catch')+.12; A1=AX; an=lambda t:12.8+(A1-12.8)*clamp((t)/h)**2 if t<h else A1+1.0*math.sin((t-h)*34)*math.exp(-9*(t-h)); cab(s,an); m=mayap(s); y=reader(s,(-.26,1.62,0),yaw=20); T_=lambda t:edge(s,an(max(t,h)),1.90)
    y.touch(h-.16,'R',T_,.15,'peace',wrist=-20); y.do(h-.16,dur=.15,lift=.07,fRp=-26,fLp=-26); s.prop(lambda c,t:PR.burst(c,*T_(h)[1:3],t-h,r=240,n=14,col='ffe27a'),'mid'); s._pg.append(D-.75); s.sfx(D-.75,'crinkle2',-6)
    s.sfx(h-.12,'whoosh_fast',0); s.sfx(h,'clang',0); s.sfx(h,'thump',2); s.shake(h,9,.3); s.sfx(h+.35,'metalcreak',-10); ap(s,0,0,1.6,1.2,1.38); ap(s,h,-.05,1.6,1.22,1.50,dur=.14,ease='out'); ap(s,h+.3,-.02,1.6,1.24,1.58,dur=1.5)
@shot('G03b','g03:top-0.25')
def _(s):   # the lip
    s.plate('art_top'); s.cx0=0; W0=s.T; D=s.dur; q=W0('g03:two')-.05; A1=AX; cab(s,lambda t:A1+.25*math.sin(t*2)); y=reader(s,(-.26,1.62,0),yaw=20,lift=.07,fRp=-26,fLp=-26); T_=lambda t:edge(s,A1,1.90); y.touch(-1,'R',T_,.01,'peace',wrist=-20); y.wob(q,q+.5,'hroll',0,1); s._pg.append(D-1.0); s.sfx(D-1.0,'crinkle3',-4)
    s.prop(lambda c,t:[PR.sparkle(c,T_(t)[1]+dx,T_(t)[2]+dy,60*math.sin(math.pi*clamp((t-q-i*.12)/.5)),1,'ffffff') for i,(dx,dy) in enumerate(((-70,-60),(50,-90),(90,-10))) if 0<t-q-i*.12<.5],'mid'); s.sfx(q,'coin_ding',-6); s.sfx(.05,'whoosh_soft',-6); ap(s,0,.0,1.75,1.55,1.35); ap(s,.03,-.12,1.75,1.55,1.75,dur=q); ap(s,q+.5,-.06,1.7,1.36,1.40,dur=1.0)
@shot('G04','g04-0.14')
def _(s):   # back it goes
    s.plate('art_mid'); s.cx0=0; W0=s.T; D=s.dur; k=W0('g04:push')-.02; e=min(D-.1,k+1.5); an=lambda t:AX*(1-smooth((t-k)/(e-k))); cab(s,an); m=mayap(s); y=reader(s,(-.26,1.62,0),yaw=20); T_=lambda t:edge(s,an(t),1.90-1.04*smooth((t-k)/(e-k))); y.touch(-1,'R',T_,.01,'peace',wrist=-20); y.do(-1,dur=.01,lift=.07,fRp=-26,fLp=-26); y.do(k+.2,dur=.5,lift=0,fRp=0,fLp=0); y.do(k,dur=e-k,at=(.50,1.62,0)); y.wob(k,e,'bob',0,1); s.sfx(k,'metalcreak',-12); s.sfx(k,'sigh_cloth',-8); ap(s,0,.0,1.6,1.22,1.5); ap(s,k,.45,1.7,1.2,1.5,dur=e-k)
@shot('G04b','g04:smoothly+0.55')
def _(s):   # not one jar
    s.plate('art_top'); s.cx0=1.3; W0=s.T; D=s.dur; q=W0('g04:not')-.1; an=lambda t:2.4*(1-smooth(t/max(.8,q*.8))); cab(s,an); 
    s.prop(lambda c,t:[PR.sparkle(c,*pk(s,1.0+.14*i,2.0,1.72-.42*(i%2))[:2],54*math.sin(math.pi*clamp((t-q-.15-i*.16)/.5)),1,'ffffff') for i in range(7) if 0<t-q-.15-i*.16<.5],'mid'); y=tyl(s,(.42,1.62,0),yaw=26,emo='bored',look=(.4,.1)); T_=lambda t:edge(s,an(t),.82); y.touch(-1,'R',T_,.01,'peace',wrist=20); y.touch(q-.3,'R',None,.35); y.do(q+.5,dur=.3,look=(.5,-.2),emo='gentle'); s.sfx(max(.8,q*.8),'clink',-20); s.sfx(q+.1,'magic_shimmer',-12); [s.sfx(.3+.9*i,'clock_ticks',-14) for i in range(2)]; ap(s,0,1.0,1.9,1.55,1.05); ap(s,.03,1.1,1.9,1.48,1.32,dur=D)
@shot('G05','g05-0.12')
def _(s):   # ow, says nobody
    s.plate('art_mid'); s.cx0=0; W0=s.T; D=s.dur; h=W0('g05:stubbing')+.12; cab(s,lambda t:(.7*math.sin((t-h)*44)*math.exp(-9*(t-h)) if t>h else 0)); m=mayap(s); y=tyl(s,(.42,1.60,0),yaw=30,emo='bored',look='maya'); y.do(h-.28,dur=.16,fRf=-26,fRu=10,look=(.4,-.8)); y.do(h-.10,dur=.10,ease='in',fRf=30,fRu=4,fRp=-10); y.do(h+.10,dur=.25,yaw=-8,look=(.2,-.7)); y.do(h+.08,dur=.18,fRf=30,fRu=34,fRp=-24,emo='hurt',lean=14,hroll=-8); y.touch(h+.15,'R',lambda t:y.bone('anR',t,(-2,3,9)),.18,'grip'); y.touch(h+.15,'L',lambda t:y.bone('anR',t,(5,8,9)),.18,'grip')
    [y.jump(h+.42+.36*i,.09,.28) for i in range(5)]; y.wob(h+.3,D+1,'rot',4,1.4); m.do(h+.22,dur=.3,yaw=8,hyaw=6,look='tum',emo='shock'); m.touch(h+.1,'R',None,.3); m.do(h+.2,dur=.3,R=(9,-16,24,'grip',0)); m.do(h+.85,dur=.3,emo='worried',lean=6); y.do(h+1.1,dur=.25,emo='grin',look=(-.8,.1)); y.do(h+1.12,dur=.1,mopen=0,teeth=0)
    s.prop(lambda c,t:stars(c,*bpx(y,'anR',(0,20,14))(t)[:2],t,60) if t>h+.1 else None,'mid'); s.prop(lambda c,t:PR.burst(c,*pk(s,.80,1.7,.10)[:2],t-h,r=170,n=12,col='ffe27a'),'mid'); s.sfx(h,'thump',2); s.sfx(h,'clang',-10); [s.sfx(h+.70+.36*i,'thump',-12) for i in range(4)]; ap(s,0,.1,1.5,1.05,1.36); ap(s,h,.05,1.4,1.02,1.5,dur=.8)
