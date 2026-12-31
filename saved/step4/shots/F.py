import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from E import onbed
NX,NY,NZ=-2.42,1.75,.60
def desk(s,Y=900,blur=11): s.plate('bedroom_cu',blur=blur,fg=False); morning(s); deskf(s,Y); return s
@shot('F01','f01-0.10')
def _(s):   # you turn to the nightstand
    bedroom(s); sunbeam(s); D=s.dur; W0=s.T; k=W0('f01:nightstand')-.35; y=onbed(s,emo='curious',look=(0,-.6)); y.do(-1,dur=.01,pose='brace'); y.do(k,dur=.25,yaw=-40,emo='shock',look=(-.8,-.2),lean=4); mq(y,k)
    s.prop(lambda c,t:(c.save(),c.translate(352,972),mugc(c,t,.80),c.restore(),c.save(),c.translate(205,985),c.scale(1,.8),envl(c,.36,-6),c.restore()),'mid'); s.sfx(k,'pop',0); cm(s,0,-.95,2,.9,1.75); s.cam(k,.24,.62,2.0,dur=.5)
@shot('F01b','f01:hot-0.12')
def _(s):   # steam
    desk(s); D=s.dur; s.prop(lambda c,t:(shb(c,1160,1010,240),c.save(),c.translate(1160,1015),mugc(c,t,5.2),c.restore()),'mid'); s.sfx(.1,'slurp',-12) if 0 else None; s.sfx(.0,'sigh_cloth',-4); s.prop(lambda c,t:glow(c,1160,300,620,'fff0c8',.18),'front'); s.cam(0,.5,.52,1.0); s.cam(.02,.5,.50,1.18,dur=D,ease='lin')
@shot('F02','f02-0.10')
def _(s):   # an envelope
    desk(s); D=s.dur; s.prop(lambda c,t:(lambda u:(shb(c,1150,1030,520*u),c.save(),c.translate(1150,760),envl(c,3.0*u,-4,0),c.restore()))(back(clamp((t+.05)/.25),1.2)),'mid'); s.sfx(.05,'paper_unfold',1); s.cam(0,.5,.55,1.0); s.cam(.02,.5,.55,1.14,dur=D,ease='lin')
@shot('F02b','f02:name-0.10')
def _(s):   # one shaky line of ink
    s.plate('bedroom_cu',blur=14,fg=False); morning(s); D=s.dur; s.prop(lambda c,t:(c.save(),c.translate(1080,540),envl(c,6.6,-4,clamp(.05+t/1.15)),c.restore()),'mid'); s.sfx(.1,'crinkle1',-6); s.sfx(1.2,'heartbeat',2); s.cam(0,.5,.62,1.1); s.cam(.02,.5,.64,1.34,dur=D,ease='lin')
@shot('F03','f03-0.10')
def _(s):   # money
    desk(s); D=s.dur; W0=s.T; k=W0('f03:heavy')+.05; s.prop(lambda c,t:(shb(c,560,1010,330),c.save(),c.translate(540,850),envl(c,1.7,-8),c.restore()),'mid')
    def f(c,t):
        if t<k-.22: return
        u=clamp((t-k+.22)/.22)**2; Y=lerp(-300,900,u); sq=1-.10*math.sin(math.pi*clamp((t-k)/.2)); shb(c,1420,1010,470*u); c.save(); c.translate(1420,Y+70*(1-sq)); c.scale(1,sq); [ (c.save(),c.translate(dx,dy),cashst(c,14,9),c.restore()) for dx,dy in((0,40),(20,-140),(-12,-320))]; c.restore()
    s.prop(f,'mid'); s.sfx(k,'money_thud',5); s.sfx(k+.05,'bills_flutter',-2); s.shake(k,16,.3); s.cam(0,.5,.52,1.0); s.cam(k,.55,.54,1.12,dur=.12,ease='out'); s.cam(k+.15,.56,.54,1.24,dur=D,ease='lin')
@shot('F03b','f03:folded-0.12')
def _(s):   # eyes
    y=scu(s,'tum','bedroom_cu',x=1060,yaw=-18,emo='shock',look=(-.5,-.5),bnd=0,z0=1.2,z1=1.32,cy=.49); morning(s); mq(y); y.do(.25,dur=.1,lid=1); y.do(.38,dur=.1,lid=0); y.do(.55,dur=.2,hroll=8); s.sfx(.25,'pop',-4); s.sfx(.4,'pop',-4)
def bankd(c,k=1.):
    c.save(); c.scale(k,k); r=lambda *a,col='f3ead6':(c.drawPath(poly(a),stroke(INK,14)),c.drawPath(poly(a),fill(col))); r((-190,150),(190,150),(190,180),(-190,180),col='cdbfa6'); [r((x,-40),(x+44,-40),(x+44,150),(x,150)) for x in(-160,-74,30,116)]; r((-190,-70),(190,-70),(190,-36),(-190,-36),col='e2d4b8'); r((-200,-70),(0,-190),(200,-70),col='ffd76a'); c.drawCircle(0,-112,26,stroke(INK,10)); c.drawCircle(0,-112,26,fill('fff3c0')); c.restore()
def chard(c,k=1.):
    c.save(); c.scale(k,k); p=poly([(-140,-30),(140,-30),(120,180),(-120,180)]); c.drawPath(p,stroke(INK,14)); c.drawPath(p,fill('ff9ab0')); c.drawRoundRect(sk.Rect.MakeXYWH(-160,-70,320,46),10,10,stroke(INK,14)); c.drawRoundRect(sk.Rect.MakeXYWH(-160,-70,320,46),10,10,fill('ff7f9c')); c.drawRoundRect(sk.Rect.MakeXYWH(-56,-56,112,14),7,7,fill(INK)); h=spline([(0,140),(-62,76),(-52,28),(-18,24),(0,48),(18,24),(52,28),(62,76)],True,.14); c.drawPath(h,stroke(INK,9)); c.drawPath(h,fill('ffffff')); c.save(); c.translate(0,-130); c.drawCircle(0,0,44,stroke(INK,12)); c.drawCircle(0,0,44,fill('ffd23f')); c.drawCircle(0,0,28,stroke('e09a1c',7)); c.restore(); c.restore()
@shot('F04','f04-0.10')
def _(s):   # no bank
    s.plate('bedroom_cu',blur=16,fg=False); morning(s); W0=s.T; D=s.dur; k=.50; s.prop(lambda c,t:(c.save(),c.translate(1150,640),bankd(c,2.3*back(clamp((t+.08)/.22))),c.restore(),nopelens(c,1150,640,330,(t-k)/.32)),'mid'); s.sfx(0,'pop',1); s.sfx(k,'whoosh_fast',-2); s.sfx(k+.15,'whoosh_fast',-1); s.shake(k+.3,9,.2); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.1,dur=D,ease='lin')
@shot('F04b','f04:Not#2-0.10')
def _(s):   # no charity
    s.plate('bedroom_cu',blur=16,fg=False); morning(s); W0=s.T; D=s.dur; k=.50; s.prop(lambda c,t:(c.save(),c.translate(1150,640),chard(c,2.3*back(clamp((t+.08)/.22))),c.restore(),nopelens(c,1150,640,330,(t-k)/.32)),'mid'); s.sfx(0,'pop',1); s.sfx(k,'whoosh_fast',-2); s.sfx(k+.15,'whoosh_fast',-1); s.shake(k+.3,9,.2); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.1,dur=D,ease='lin')
@shot('F05','f05-0.10')
def _(s):   # to the window
    bedroom(s); sunbeam(s); D=s.dur; W0=s.T; k=W0('f05:windowwait')+.62; y=yd(s,(-2.05,1.45,0),yaw=70,emo='curious',look=(.6,.3),order=5,sock=1); y.walk(-.2,k,(-.45,1.22,0),swing=.6,turn=20); y.do(k,dur=.08,emo='shock',yaw=10,look='cam',lean=-5); mq(y,k); s.sfx(0,'footsteps_walk',-3); s.sfx(k,'record_scratch',0); s.shake(k,8,.2); cm(s,0,-1.5,1.6,.95,1.45); cm(s,.02,-.6,1.6,.95,1.5,dur=k,ease='lin'); cm(s,k,-.42,1.5,1.12,2.7,dur=.12,ease='out')
@shot('F05b','f05:Hold-0.10')
def _(s):   # hold on
    y=scu(s,'tum','bedroom_cu',x=1060,yaw=0,emo='shock',look=(0,.1),bnd=0,z0=1.4,z1=1.5,cy=.47); morning(s); mq(y); y.do(.3,dur=.15,look=(-.7,-.6),R=(6,2,36,'open',0)); s.sfx(.05,'pop',2)
@shot('F06','f06-0.10')
def _(s):   # one two three four
    bedroom(s); s.cx0=-.9; sunbeam(s); D=s.dur; W0=s.T; k=W0('f06:four')-.30; y=yd(s,(-.40,1.45,0),yaw=-48,emo='shock',look=(-.7,-.7),order=5,sock=1); y.do(-1,dur=.01,lean=6); P=trail(-1.85,1.38,-.75,1.38,4,.12); prints(s,P,k,.24,big=.85); [s.sfx(k+i*.24,'pop',1) for i in range(4)]; y.do(k+1.1,dur=.2,R=(-4,-6,36,'point',0),lean=10); cm(s,0,-1.0,1.45,.80,1.45); cm(s,.02,-1.0,1.45,.78,1.6,dur=D)
@shot('F06b','f06:band-0.10')
def _(s):   # the silent band
    D=s.dur; W0=s.T; y=feetcu(s,'bedroom_wide',x=1130,y=1090,ppm=1750,blur=9,yaw=38,sock=1,bndl=0.); morning(s); mq(y); k=W0('f06:beep')-.05; b=W0('f06:ONCE'); 
    for i,q in enumerate((.35,.80,k)): y.do(q-.15,dur=.15,fRu=8,fRp=-10); y.do(q,dur=.10,ease='grav',fRu=0,fRp=0); s.sfx(q+.1,'thump',-3)
    an=bpx(y,'anR',(16,10,8)); s.prop(lambda c,t:(lambda p,u:(nopelens(c,p[0]+250,p[1]-130,85,u*1.4),beepico(c,p[0]+250,p[1]-130,t,'c9c3e0',1.5)) if u>0 else None)(an(t),(t-b)/.3),'front') if 0 else None; s.sfx(.1,'clock_ticks',-3); s.cam(0,.50,.70,1.35); s.cam(.02,.48,.74,1.7,dur=D,ease='lin')
@shot('F07','f07-0.10')
def _(s):   # freeze
    bedroom(s); sunbeam(s); D=s.dur; W0=s.T; y=yd(s,(-.40,1.45,0),yaw=8,emo='shock',look='cam',order=5,sock=1); y.do(-1,dur=.01,fRf=14,fRu=6,fRp=-10,R=(24,4,16,'open',0),L=(24,-4,-16,'open',0),lean=5); s.prop(lambda c,t:c.drawRect(SCREEN,fill('bfe0ff',.22*smooth(t/.15))),'screen'); s.sfx(.05,'timewarp',-3); s.sfx(.8,'heartbeat',4); cm(s,0,-.40,1.45,.86,2.0); cm(s,.02,-.40,1.45,.86,2.2,dur=D,ease='lin')
@shot('F07b','f07:stare-0.12')
def _(s):   # down
    y=scu(s,'tum','bedroom_cu',x=1060,yaw=0,emo='curious',look=(0,-.9),bnd=0,z0=1.25,z1=1.38,cy=.50); morning(s); mq(y); y.do(-1,dur=.01,hpitch=8); y.do(.7,dur=.15,lid=.25); y.do(1.0,dur=.15,lid=0,emo='shock',look=(0,-.9)); mq(y,1.0); s.sfx(.2,'heartbeat',3)
def dark(s,z0,z1,g0=99,red=None):
    """the big window with every light off; from g0 one green line breathes"""
    cnt(s,'bedroom_cu',0,None,z0=z0,z1=z1,rn=0,drops=0,blink=0); D=s.dur
    def f(c,t):
        c.drawRoundRect(sk.Rect.MakeLTRB(498,482,1424,764),20,20,fill('1c1440'))
        if t<g0: return
        u=.5+.5*math.sin((t-g0)*3.4-1.2); w=360*smooth((t-g0)/.5); glow(c,960,622,520,'5dff9a',.22+.25*u); c.drawPath(poly([(960-w,622),(960+w,622)],False),stroke('5dff9a',18+12*u,.35)); c.drawPath(poly([(960-w,622),(960+w,622)],False),stroke('b8ffd4',9,.75+.25*u))
    s.prop(f,'screen'); return s
@shot('F08','f08-0.10')
def _(s): dark(s,1.0,1.10); s.sfx(.1,'dong_low',0)   # blank
@shot('F08b','f08:numbers-0.35')
def _(s):   # no numbers, no light
    y=feetcu(s,'bedroom_cu',x=1130,y=1200,ppm=3000,blur=12,yaw=24,sock=1,bndl=0.); s.light(tint=(1.02,.98,1)); mq(y); D=s.dur; an=bpx(y,'anR',(0,4.2,5)); b=an(0); W0=s.T; k=W0('f08:red')-.1; s.prop(lambda c,t:(lambda p:(c.drawCircle(p[0]+640,p[1]-330,64,stroke(INK,16)),c.drawCircle(p[0]+640,p[1]-330,64,fill(mix('6a4a78','ff3b4e',1-smooth((t-k-.1)/.2)))),nopelens(c,p[0]+640,p[1]-330,90,(t-k-.35)/.3)) if t>k-.15 else None)(an(t)),'front'); s.sfx(k-.1,'pop',1); s.sfx(k+.4,'whoosh_fast',-2); s.cam(0,b[0]+40,b[1]-60,1.15); s.cam(.02,b[0]+170,b[1]-110,1.25,dur=D,ease='lin')
@shot('F09','f09-0.10')
def _(s): dark(s,1.05,1.22,.35); s.sfx(.35,'magic_shimmer',-2); s.sfx(.4,'chime_soft' if 0 else 'coin_ding',-12)   # alive
