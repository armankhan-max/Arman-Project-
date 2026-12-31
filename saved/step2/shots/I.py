import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
@shot('I01','i01-0.14')
def _(s):   # they burn
    y=yc(s,'gym_bl',x=PW/2,yaw=6,emo='hurt',look=(.1,0),z0=1.30,z1=1.75,cy=.44); W0=s.T; k=W0('i01:burn')-.1; n=W0('i01:not')-.05; mq(y); y.do(-1,dur=.01,lid=.1); y.do(k,dur=.4,lid=.4,browh=2); y.tremble(k,s.dur+.2,.5); y.do(n,dur=.35,emo='angry',lid=.25); s.prop(tearp(y,1,k,sp=1.5),'front'); s.prop(tearp(y,-1,k+.45,sp=1.6),'front'); s.prop(tearp(y,1,n+.5,sp=1.6),'front'); s.prop(tearp(y,-1,n+.8,sp=1.6),'front'); s.sfx(k,'drip1',0); s.sfx(k+1.6,'drip2',2); s.sfx(.1,'heartbeat',3); vign(s,.5)
@shot('I02','i02-0.12')
def _(s):   # boiling
    y=yc(s,'gym_bl',x=PW/2,yaw=0,emo='angry',look=(0,0),z0=1.16,z1=1.34,cy=.48); W0=s.T; b=W0('i02:boiling')-.08; mq(y); s.grade(sat=1.1,tint=(1.12,.86,.84)); y.do(-1,dur=.01,R=(12,-14,24,'fist',0),L=(12,-14,24,'fist',0)); y.tremble(b,s.dur+.2,1.6); y.do(b,dur=.2,sh=8,lid=.3); s.prop(tearp(y,1,-1.5,sp=9),'front'); s.prop(tearp(y,-1,-1.2,sp=9),'front'); steam(s,bpx(y,'head',(-24,4,0)),b,-1,v=1.5); steam(s,bpx(y,'head',(24,4,0)),b,1,v=1.5,seed=2)
    def bub(c,t):
        q=random.Random(2)
        for i in range(26): x,ph,r=q.uniform(-60,1980),q.random(),q.uniform(14,46); u=(t*1.3+ph)%1; c.drawCircle(x,1130-210*u*smooth((t-b)/.4),r*(1-u*.4),fill(('ff4a4a','ff7a3a')[i%2],.75*(1-u)*smooth((t-b)/.3))); 
    s.prop(bub,'screen'); s.sfx(b,'steamhiss',-2); s.shake(b,6,1.2); vign(s,.6,'4a0818')
OLD=dict(sat=.40,sepia=.18)
def mem(s): s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1250,[skc('f4f0ff',0),skc('f4f0ff',0),skc('f4f0ff',.65)],[0,.6,1]))),'screen'); flash(s,0,.8,.16)
@shot('I03','i03-0.12')
def _(s):   # on tiptoe past everybody
    s.plate('oak_lk',grade=OLD); W0=s.T; D=s.dur; q=W0('i03:quiet')-.35; y=you(s,(7.9,.95,0),yaw=70,hyaw=-26,emo='nervous',look=(.4,.1),order=6,pack=1,bndl=.6); n=5; mq(y); y.do(-1,dur=.01,smile=-.2,R=(-4,-7,26,'point',-90),crouch=.05,lean=8)
    for i in range(n): t=.1+i*D/n; h='fL' if i%2 else 'fR'; y.do(t,dur=.2,ease='out',lift=.05,**{h+'u':16,h+'f':16,h+'p':-18}); y.do(t+.22,dur=.16,ease='grav',lift=0,**{h+'u':0,h+'f':9*(1 if i%2 else 1),h+'p':10}); y.do(t,dur=.38,ease='smooth',at=(7.9+.34*(i+1),.95,0)); s.sfx(t+.36,'pop',-13)
    a=s.actor('g_1',(10.6,1.15,0),cast=crowd_look(34),yaw=60,emo='laugh',look=(.4,0),speaker='NOBODY',order=3); b=s.actor('g_2',(11.5,1.2,0),cast=crowd_look(47),yaw=-60,emo='happy',look=(-.4,0),speaker='NOBODY',order=3); a.laugh(0,D,.8); mq(a); mq(b); idle(b,2,D); mem(s); s.sfx(0,'timewarp',-6); s.sfx(.2,'crowd_murmur',-8); s.cx0=9.6; cm(s,0,9.0,1.0,.85,1.35); cm(s,.02,9.5,1.0,.85,1.5,dur=D,ease='lin')
@shot('I03b','i03:trying#2-0.12')
def _(s):   # making room
    s.plate('oak_lkm',grade=OLD); W0=s.T; D=s.dur; b=W0('i03:bother')-.2; y=you(s,(9.7,1.35,0),yaw=0,emo='nervous',look=(-.7,0),order=2,pack=0,bndl=.55); mq(y); y.do(-1,dur=.01,smile=-.2); y.do(.1,dur=.35,R=(-3,-30,10,'flat',0),L=(-3,-30,10,'flat',0),crouch=.04,sh=8); y.do(b+.2,dur=.3,look=(.7,0)); y.do(b+.7,dur=.3,look=(0,-.6),emo='sad')
    for i,(X,sd,g,t0,Y) in enumerate(((6.9,23,1,-.75,.75),(12.6,52,-1,-.45,.45),(6.0,8,1,-.1,.55))): a=s.actor(f'r{i}',(X,Y,0),cast=crowd_look(sd),yaw=78*g,hyaw=-16*g,emo='happy',look=(.3*g,0),speaker='NOBODY',order=5+i); a.walk(t0,t0+2.0,(X+6.0*g,Y,0)); mq(a)
    mem(s); s.sfx(0,'footsteps_walk',0); s.sfx(b,'sigh_cloth',0); s.cx0=9.7; cm(s,0,9.7,1.0,.92,1.4); cm(s,.02,9.7,1.1,1.0,1.75,dur=D)
@shot('I04','i04-0.12')
def _(s):   # smaller, smaller
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; k=.10; e=W0('i04:nobody')-.05; w0,h0=PW,PH; F=s.project(0,8.2,0); fx,fy=F[0],F[1]
    def room(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-600,-600,w0+600,h0+600),fill('2b2560')); c.drawPath(poly([(fx,-600),(w0+600,-600),(w0+600,h0*.98),(fx,fy)]),fill('352e74')); fl=[(-600,h0*1.06),(fx,fy),(w0+600,h0*1.06)]; c.drawPath(poly(fl+[(w0+600,h0+600),(-600,h0+600)]),fill('4a4290')); c.drawPath(poly([(fx,-600),(fx,fy)],False),stroke('1b1548',7)); c.drawPath(poly(fl,False),stroke('1b1548',7)); glow(c,fx,fy-40,520,'8f86ff',.24)
    s.prop(room,'back'); y=you(s,(0,-.2,0),yaw=0,emo='sad',look=(0,-.3),order=5,bndl=.5); mq(y); y.do(-1,dur=.01,smile=-.4); y.do(k,dur=D*.74,ease='smooth',at=(0,7.3,0)); y.do(k,dur=.9,R=(-3,-20,14,'flat',0),L=(-3,-20,14,'flat',0),sh=9,crouch=.12,hpitch=6)
    def eyes(c,t):
        for i,(x,yy,r) in enumerate(((.16,.20,1.1),(.33,.10,.9),(.68,.10,.95),(.85,.22,1.15),(.13,.50,1.),(.88,.52,1.))):
            g=pop(t,e-.35+.09*i,.2)
            if g<=.01: continue
            for d in(-1,1): X=x*w0+d*48*r; c.drawOval(sk.Rect.MakeLTRB(X-36*r,yy*h0-46*r*g,X+36*r,yy*h0+46*r*g),fill('f4f0ff')); a=math.atan2(fy-60-yy*h0,fx-X); c.drawCircle(X+16*r*math.cos(a),yy*h0+20*r*math.sin(a)*g,17*r*g,fill(INK))
    s.prop(eyes,'back'); s.sfx(k,'slide',-6); s.sfx(e-.3,'dong_low',-4); vign(s,.6,'0c0630'); cm(s,0,0,-.2,.85,1.9); s.cam(.25,.5,.5,1.05,dur=D*.72)
@shot('I05','i05-0.12')
def _(s):   # and this is what it got you
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; stands(s,((11,0),(12,1),(12,2)),emo=('neutral','curious','blank','suspicious'),pose=('crossed','clasp','rest','hips'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); y=you(s,(0,3.6,0),yaw=0,emo='sad',look=(0,-.6),order=6,bndl=.41); mq(y); y.do(W0('i05:what')-.05,dur=.35,look=(-.7,.2),hyaw=-16); y.do(W0('i05:what')+.45,dur=.35,look=(.7,.2),hyaw=16); y.do(D-.45,dur=.3,look=(0,0),hyaw=0,emo='determined',smile=-.4); s.prop(tearp(y,1,-1.5,sp=9),'front'); flash(s,0,.6,.14); s.sfx(.2,'wind_soft',2); s.sfx(D-.4,'heartbeat',5); cm(s,0,0,4.4,.85,1.10); cm(s,.02,0,3.6,1.02,2.7,dur=D)
