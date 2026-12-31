import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def famly(s,emo='tired',look=(-.6,.2),le='worried',yaw=-40):
    y=seatme(s,emo=emo,look=look,yaw=yaw); y.do(-1,dur=.01,lean=6,hpitch=2,R=(-6,-24,20,'grip',0)); l=li(s,(1.72,1.80,0),yaw=-52,emo=le,look=(-.6,.3),pack=1,order=3); return y,l
@shot('A01','a01')
def _(s):   # mom comes running
    kit(s); D=s.dur; y,l=famly(s); m=mom_(s,(-2.5,2.25,0),yaw=70,emo='happy',look=(.6,0),order=2); m.do(-1,dur=.01,lean=10); m.hold(-1,'L',TWL(1.)); m.walk(-.2,D+.25,(-.55,2.25,0),run=True); m.do(-1,dur=.01,L=(4,4,34,'grip',0)); s.sfx(0,'footsteps_run',2); y.do(.25,dur=.25,look=(-.7,.1),hyaw=-14); cm(s,0,-.2,1.9,1.0,1.18); cm(s,.02,.1,1.9,1.0,1.35,dur=D)
@shot('A02','a02-0.10')
def _(s):   # towel flying behind her
    kit(s); D=s.dur; W0=s.T; m=mom_(s,(-1.7,2.25,0),yaw=66,emo='warm',look=(.7,0),order=2); mq(m); m.do(-1,dur=.01,lean=8,L=(8,-6,32,'grip',0),R=(8,-6,32,'grip',0)); m.hold(-1,'L',lambda c,a=None,h=None,ang=0:towel(c,1.05,-7+5*math.sin((a.q['t'] if a is not None else 0)*11))); m.walk(-.2,D+.2,(-.15,2.25,0),run=True); s.sfx(0,'footsteps_run',3); s.sfx(.2,'sigh_cloth',1); cm(s,0,-1.3,2.2,1.05,2.2); cm(s,.02,-.25,2.2,1.05,2.2,dur=D,ease='lin')
@shot('A02b','a02:with-0.10')
def _(s):   # warm face, clean towel
    m=scu(s,'mom','kitchen_cu_l',yaw=16,emo='happy',look=(.4,.1),y=1900,ppm=900,z0=1.12,z1=1.26,cy=.52); warm(s); mq(m); D=s.dur; m.do(-1,dur=.01,smile=.5,R=(-7,-14,28,'grip',0),L=(-7,-14,28,'grip',0)); m.do(.05,dur=.25,ease='back',R=(-3,-3,34,'grip',0),L=(-3,-3,34,'grip',0)); m.hold(-1,'R',TWL(1.2)); s.sfx(.05,'sigh_cloth',3)
@shot('A03','a03-0.12')
def _(s):   # and stops
    kit(s); D=s.dur; W0=s.T; k=W0('a03:stops')-.05; y,l=famly(s); m=mom_(s,(-.55,2.25,0),yaw=66,emo='happy',look=(.7,0),order=2); mq(m); m.do(-1,dur=.01,L=(6,-6,32,'grip',0),lean=8); m.hold(-1,'L',TWL(1.)); m.walk(-.2,k,(-.15,2.10,0),run=True,turn=20); m.do(k,dur=.08,emo='shock',lean=-9,sh=8,yaw=46,hyaw=0); m.do(k+.12,dur=.3,lean=0,L=(4,-22,24,'grip',0)); mq(m,k); s.sfx(k,'shoe_squeak',4); s.sfx(k+.05,'dong_low',2); s.sfx(k+.6,'heartbeat',4); s.shake(k,7,.2); cm(s,0,.3,2,1.,1.45); cm(s,k,-.1,2.2,1.15,2.3,dur=.12,ease='out'); cm(s,k+.13,-.1,2.2,1.16,2.55,dur=D)
@shot('A04','a04-0.10')
def _(s):   # your palms
    kit(s,'floor',blur=9,fg=False); D=s.dur
    def f(c,t):
        u=smooth(t/.3)
        for g,x in((-1,720),(1,1580)): j=4*math.sin(t*23+g); xx,yy=x+j,740+300*(1-u); bighand(c,s.getlight(t),xx,yy,26,-90+g*10,'open','R' if g>0 else 'L',who='tum'); scuffs(c,xx+g*6,yy-110,11)
    s.prop(f,'mid'); s.sfx(.1,'heartbeat',4); s.sfx(1.,'heartbeat',4); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.16,dur=D)
@shot('A05','a05-0.10')
def _(s):   # mud
    y=feetcu(s,'kitchen_floor',x=1130,y=1130,ppm=1500,blur=9,yaw=-22,bndl=0.,wet=.9); warm(s); mq(y); D=s.dur; lockon(s,y,'R',-9,sc=1.05); q=random.Random(5); M=[(h,q.uniform(-4,4),q.uniform(-13,14),q.uniform(.008,.024),i%3) for i,h in enumerate('RLRLRLRLRLRL')]
    s.prop(lambda c,t:[(lambda b:(c.drawOval(sk.Rect.MakeLTRB(b[0]-b[2]*r_,b[1]-b[2]*r_*.8,b[0]+b[2]*r_*1.15,b[1]+b[2]*r_*.8),fill(('6a4430','8a5c40','7a5038')[k_])),c.drawCircle(b[0]+b[2]*r_*1.5,b[1]+b[2]*r_*.6,b[2]*r_*.3,fill('6a4430'))))(bpx(y,'kn'+h,(dx,dy,9))(t)) for h,dx,dy,r_,k_ in M],'mid'); drips(s,[bpx(y,'knR',(3,-18,8)),bpx(y,'knL',(-2,-20,8))],0,D,.4,lambda x,p:1140,'mid',.009,3,'b98f70'); s.sfx(.3,'drip1',1); s.sfx(.9,'drip2',1); s.cam(0,.5,.42,1.2); s.cam(.02,.5,.62,1.3,dur=D)
@shot('A05b','a05:the#2-0.10')
def _(s):   # Lily's knee
    s.plate('kitchen_floor',blur=9,fg=False); warm(s); D=s.dur; W0=s.T; k=W0('a05:red')-.05; l=li(s,px=(1130,1180),ppm=2100,yaw=-16,wet=.4,order=4); kn=bpx(l,'knR',(0,1,9)); s.prop(lambda c,t:(lambda b,u:(c.drawOval(sk.Rect.MakeLTRB(b[0]-b[2]*.052,b[1]-b[2]*.050,b[0]+b[2]*.052,b[1]+b[2]*.050),fill('fdfcff')),c.drawOval(sk.Rect.MakeLTRB(b[0]-b[2]*.052,b[1]-b[2]*.050,b[0]+b[2]*.052,b[1]+b[2]*.050),stroke(INK,7)),c.drawOval(sk.Rect.MakeLTRB(b[0]-b[2]*.038*u,b[1]-b[2]*.036*u,b[0]+b[2]*.038*u,b[1]+b[2]*.036*u),fill('ff6f86',.75,blur=9)),c.drawOval(sk.Rect.MakeLTRB(b[0]-b[2]*.020,b[1]-b[2]*.018,b[0]+b[2]*.020,b[1]+b[2]*.018),fill('f0506e',.65,blur=5))))(kn(t),1+.10*math.sin(t*6)),'mid'); s.prop(lambda c,t:[(lambda b,r_:c.drawPath(arc(b[0],b[1],b[2]*r_,a,a+36),stroke('ff6f86',8,.8)))(kn(t),.075+.012*math.sin(t*6)) for a in range(0,360,72)],'mid'); s.sfx(k,'sad_hit',-8); b=kn(0); s.cam(0,b[0],b[1]+60,1.0); s.cam(.02,b[0],b[1]+20,1.4,dur=D)
@shot('A06','a06-0.10')
def _(s):   # zero
    cnt(s,'kitchen_floor',0,None,z0=1.0,z1=1.2,blink=1,rn=0,drops=1); [s.sfx(.05+i*.42,'beep_low',4) for i in range(4)]; s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.14+.13*math.sin(t*15))),'screen'); s.shake(.05,7,.2)
@shot('A06b','a06:on-0.10')
def _(s):   # on your ankle, in the kitchen light
    y=feetcu(s,'kitchen_floor',x=1080,y=1050,ppm=1600,blur=9,yaw=-24,bndl=0.,wet=.8); warm(s); mq(y); D=s.dur; lockon(s,y,'R',-9,sc=1.2); an=bpx(y,'anR',(0,2,4)); [beep(s,y,.25+.6*i,0,low=1) for i in range(int(D/.6))]; s.prop(lambda c,t:c.drawPath(poly([(1500,-60),(2050,-60),(1500,1300),(500,1300)]),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeLinear([(1700,0),(1000,1300)],[skc('ffd9a0',.30),skc('ffd9a0',.02)]))),'front'); s.cam(0,.48,.66,1.15); s.cam(.02,.47,.74,1.45,dur=D)
@shot('A07','a07-0.10')
def _(s):   # nobody breathes
    kit(s); D=s.dur; y,l=famly(s,emo='worried',look=(-.7,.1)); y.do(-1,dur=.01,hyaw=-12); m=mom_(s,(-.15,2.25,0),yaw=48,emo='shock',look=(.7,-.2),order=2); mq(m); m.do(-1,dur=.01,L=(4,-22,24,'grip',0),sh=4); m.hold(-1,'L',TWL(1.)); s.sfx(.1,'clock_ticks',6); cm(s,0,.45,2,1.0,1.38); cm(s,.02,.45,2,1.0,1.55,dur=D)
@shot('A07b','a07:nobody-0.10')
def _(s):   # a drop, and it is loud
    s.plate('kitchen_floor',blur=6,fg=False); warm(s); D=s.dur; k=.62; s.prop(lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(760,900,1560,1050),fill('8fb0dc',.55)),c.drawOval(sk.Rect.MakeLTRB(860,915,1240,960),fill('ffffff',.30)),drop_(c,1160,lerp(-80,960,((t-k+.42)/.42)**2),34,'bfe0ff') if k-.42<t<k else None),'mid'); [ringp(s,k+.0,1160,970,560,'mid',4)]; wsp(s,k,1160,960,900,1.7,14); s.sfx(k,'drip1',7); s.sfx(.05,'clock_ticks',4); s.cam(0,.5,.66,1.15); s.cam(.02,.5,.70,1.35,dur=D)
