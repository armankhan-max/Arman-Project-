import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from A import famly
def momk(s,at=(1.98,1.38),yaw=-58,emo='worried',t=-1,**k):
    m=mom_(s,(at[0],at[1],0),yaw=yaw,sit=.36,sitting=1 if t<0 else 0,emo=emo,order=7,**k); floorpose(m,t,'kneel',.01 if t<0 else .16,'grav'); m.do(max(t,-.5),dur=.01,hyaw=-6); return m
def trio(s,hug=1,emo='worried',le='worried',me_='tired',squeeze=0):
    """you on the chair, Lily pressed to your side, mom's arms round both"""
    y=seatme(s,emo=me_,yaw=-14,look=(.3,.1)); y.do(-1,dur=.01,lean=4,R=(-4,-26,18,'grip',0),L=(-10,-20,20,'relax',0)); l=li(s,(.74,1.60,0),yaw=30,emo=le,look=(.5,.3),pack=0,order=6); l.touch(-1,'L',lambda t:y.bone('chest',t,(-6,-10,12)),.01,'flat'); m=momk(s,at=(1.66,1.44),yaw=-50,emo=emo); 
    if hug: m.do(-.4,dur=.01,lean=20,hyaw=-4); m.touch(-1,'R',lambda t:l.bone('chest',t,(8,-6,-6)),.01,'flat'); m.touch(-1,'L',lambda t:y.bone('chest',t,(11,-17,-8)),.01,'flat')
    return y,l,m
@shot('B01','b01-0.10')
def _(s):   # the towel falls
    s.plate('kitchen_floor',blur=6,fg=False); warm(s); D=s.dur; k=W=s.T('b01:drops')-.02; m=mom_(s,px=(760,1120),ppm=1150,yaw=60,order=3); mq(m); m.do(-1,dur=.01,L=(6,-30,22,'grip',0)); m.do(k,dur=.08,L=(8,-28,22,'open',0)); g=k+.55
    def f(c,t):
        x,yy,p=bpx(m,'wrL',(0,-3,3))(min(t,k)); u=clamp((t-k)/(g-k)) if t>k else 0; Y=lerp(yy,1040,u*u); q=p/100
        if t<g: c.save(); c.translate(x+60*u,Y-(u*u)*40*q*.8); c.rotate(14*math.sin(u*5)); towel(c,q*1.05,6*math.sin(t*9)*u); c.restore()
        else: v=back(clamp((t-g)/.18)); c.save(); c.translate(x+90,1086); c.scale(q*1.1,q*1.1*v); b=spline([(-34,0),(-26,-9),(-10,-7),(2,-13),(16,-8),(30,-10),(36,0),(10,3)],True,.16); c.drawPath(b,stroke(INK,3.4)); c.drawPath(b,fill('fff6e6')); c.drawPath(spline([(-24,-3),(-6,-3),(8,-7),(28,-4)],False),stroke('ff8a5c',2.4)); c.restore()
    s.prop(f,'front'); s.sfx(k,'whoosh_soft',2); s.sfx(g,'sigh_cloth',4); s.sfx(g,'thump',-2); s.cam(0,.45,.48,1.15); s.cam(k,.48,.72,1.35,dur=.6)
@shot('B01b','b01:sinks-0.12')
def _(s):   # to her knees
    kit(s); D=s.dur; W0=s.T; k=W0('b01:knees')-.05; y=seatme(s,emo='worried',yaw=-14,look=(.5,.2)); y.do(-1,dur=.01,R=(-4,-26,18,'grip',0)); l=li(s,(.74,1.60,0),yaw=30,emo='worried',look=(.6,.5),pack=0,order=6); m=mom_(s,(2.3,1.44,0),yaw=-60,sit=.36,sitting=0,emo='shock',look=(-.5,-.2),order=7); mq(m); m.do(-.1,dur=k,at=(1.72,1.44,0)); floorpose(m,k-.10,'kneel',.16,'grav'); m.do(k+.05,dur=.2,lean=12,R=(2,-14,34,'open',0),L=(4,-14,30,'open',0),emo='worried'); mq(m,k); s.sfx(k+.05,'thump',5); s.sfx(k,'sigh_cloth',3); s.shake(k+.05,10,.25); cm(s,0,1.35,1.6,1.0,1.55); cm(s,k,1.32,1.6,.85,1.95,dur=.2)
@shot('B02','b02-0.10')
def _(s):   # arms
    kit(s); D=s.dur; W0=s.T; k=W0('b02:wraps')-.05; y,l,m=trio(s,hug=0); m.do(-.4,dur=.01,lean=8,R=(4,-6,40,'open',0),L=(10,0,34,'open',0)); mq(m); m.do(k,dur=.35,lean=20); m.touch(k,'R',lambda t:l.bone('chest',t,(8,-6,-6)),.35,'flat'); m.touch(k,'L',lambda t:y.bone('chest',t,(11,-17,-8)),.35,'flat'); y.do(k+.3,dur=.2,hroll=8,emo='shock',look=(.4,.2)); l.do(k+.3,dur=.2,at=(.80,1.60,0),hroll=-8); mq(y,k+.3); s.sfx(k+.2,'sigh_cloth',4); s.sfx(k+.3,'catch',0); cm(s,0,1.28,1.6,.92,2.2); cm(s,.02,1.25,1.6,.95,2.6,dur=D)
@shot('B02b','b02:so-0.10')
def _(s):   # ribs
    kit(s); D=s.dur; W0=s.T; k=W0('b02:ache')-.35; y,l,m=trio(s,me_='tired'); mq(m); m.do(-.3,dur=.01,emo='closed',lid=1); m.do(.05,dur=.3,lean=25); y.do(.1,dur=.25,sh=10,teeth=1,mopen=.12,emo='closed',hpitch=-6); y.mcap=.13; y.tremble(.3,D+.2,.8); l.do(.1,dur=.25,sh=7,emo='closed'); mq(l,.1); s.sfx(.15,'metalsqueeze',-10); s.sfx(.2,'sigh_cloth',3); s.prop(lambda c,t:[(lambda b,u:c.drawPath(limb([(b[0]+math.cos(a)*b[2]*(.22+.06*u),b[1]+math.sin(a)*b[2]*.16),(b[0]+math.cos(a)*b[2]*(.30+.06*u),b[1]+math.sin(a)*b[2]*.24)],[2,9]),fill('fff0b0',.9*(1-u))))(bpx(y,'chest',(0,-8,10))(t),((t-k)*1.6)%1) for a in(-2.7,-.45,.5,2.6)] if t>k else None,'front'); cm(s,0,1.22,1.6,1.0,3.0); cm(s,.02,1.2,1.6,1.02,3.5,dur=D)
@shot('B03','b03-0.10')
def _(s):   # what happened
    m=scu(s,'mom','kitchen_cu_r',yaw=-20,emo='worried',look=(-.4,.1),y=1930,ppm=940,z0=1.3,z1=1.42,cy=.49); warm(s); m.do(-1,dur=.01,browh=3,lean=6); m.mcap=.55
@shot('B04','b04-0.10')
def _(s):   # her voice breaks
    m=scu(s,'mom','kitchen_cu_r',yaw=-14,emo='worried',look=(-.3,.1),y=1950,ppm=1020,z0=1.36,z1=1.62,cy=.47); warm(s); W0=s.T; k=W0('b04:breaking')-.1; mq(m); m.do(-1,dur=.01,browh=3); m.wob(0,s.dur+.2,'sh',3,2.); m.do(k,dur=.2,R=(-12,2,24,'flat',0),lid=.35); s.prop(tearp(m,1,.3,sp=.9),'front'); s.prop(tearp(m,-1,k,sp=.9),'front'); s.sfx(.4,'drip1',0); s.sfx(k,'breath',2)
@shot('B05','b05-0.10')
def _(s):   # tell me
    kit(s); D=s.dur; y,l,m=trio(s,hug=0,me_='worried'); m.do(-.4,dur=.01,lean=14,look=(-.4,.2)); m.mcap=.6; m.touch(-.3,'R',lambda t:y.bone('wrL',t,(0,0,3)),.01,'flat'); m.touch(.1,'L',lambda t:y.bone('head',t,(17,-13,6)),.4,'flat'); y.do(.4,dur=.3,look=(.2,-.7),hpitch=6); cm(s,0,1.35,1.6,.98,2.7); cm(s,.02,1.35,1.6,1.0,3.0,dur=D)
