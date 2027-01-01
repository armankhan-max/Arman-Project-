import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from B import trio,momk
OLD=dict(sat=.40,sepia=.18)
def mem(s): s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1250,[skc('f4f0ff',0),skc('f4f0ff',0),skc('f4f0ff',.65)],[0,.6,1]))),'screen'); flash(s,0,.8,.16); return s
@shot('C01','c01-0.10')
def _(s):   # lips closed
    y=scu(s,'tum','kitchen_cu_l',yaw=18,emo='worried',look=(.5,.1),bnd=0,wet=.8,z0=1.2,z1=1.36,cy=.49); warm(s); mq(y); W0=s.T; k=W0("c01:don't")+.1; y.do(k,dur=.25,look=(.1,-.8),hpitch=6); y.do(k+.5,dur=.2,emo='sad',smile=-.3); s.sfx(k+.4,'gulp',0)
@shot('C02','c02-0.10')
def _(s):   # the coach
    s.plate('gym_rev',grade=OLD,blur=4,fg=False); W0=s.T; D=s.dur; a=coach(s,px=(PW*.52,1500),ppm=820,yaw=-20,emo='angry',look=(-.3,-.2),order=4); mq(a); a.do(-1,dur=.01,lean=8,R=(6,-2,40,'point',0),L=(16,-24,10,'fist',0)); a.wob(0,D,'bob',2,3); a.wob(0,D,'hroll',4,2.6); a.tremble(0,D+.2,.7); mem(s); blast(s,bpx(a,'head',(0,-8,24)),.1,D,n=9); s.sfx(0,'timewarp',-6); s.sfx(.2,'whistle_coach',-8); s.cam(0,.5,.44,1.05); s.cam(.02,.5,.44,1.2,dur=D); s.shake(.1,5,D)
@shot('C02b','c02:eighty-0.12')
def _(s):   # eighty faces
    s.plate('gym_blw',grade=OLD); s.cx0=-.8; D=s.dur; stands(s,((11,0),(12,1),(12,2)),emo=('shock','laugh','curious','shock'),pose=('rest','clasp','hips'),seed=15,xs=(-6.6,5.2),yaw=0,hop=0); y=yd(s,(-.8,5.4,0),yaw=178,emo='sad',order=6,bndl=.4); y.do(-1,dur=.01,sh=6); mem(s); s.sfx(.0,'crowd_murmur',-4); cm(s,0,-.8,6.4,1.0,1.7); cm(s,.02,-.8,6.4,1.1,1.45,dur=D)
@shot('C03','c03-0.10')
def _(s):   # Zoe's shoes
    s.plate('gym_bl',grade=OLD); s.cx0=0; D=s.dur; z=zoe(s,(.1,7.0,0),yaw=8,emo='worried',look=(-.2,-.9),order=5,pose='clasp'); z.do(-1,dur=.01,hpitch=10,smile=-.3); mq(z); z.wob(.2,D+.3,'fRf',4,2.2); mem(s); s.sfx(.5,'shoe_squeak',-6); cm(s,0,.1,7,.95,2.1); cm(s,.02,.1,7,.90,2.45,dur=D)
@shot('C03b','c03:Tessa-0.12')
def _(s):   # Tessa laughs
    s.plate('oak_lkm',grade=OLD); D=s.dur; a=tessa(s,(9.9,1.0,0),yaw=-24,emo='laugh',look=(-.4,.2),order=6); mq(a); a.do(-1,dur=.01,teeth=1,R=(-13,3,25,'flat',0),hpitch=-8); a.laugh(0,D+.2,1.6); b=s.actor('g_1',(11.0,1.15,0),cast=crowd_look(34),yaw=-40,emo='laugh',look=(-.4,0),speaker='NOBODY',order=3); b.laugh(.1,D+.2,.9); mq(b); mem(s); s.sfx(.05,'crowd_laugh',-6); s.cx0=9.9; cm(s,0,10.2,1.0,1.0,1.6); cm(s,.02,10.1,1.0,1.05,1.85,dur=D)
@shot('C04','c04-0.10')
def _(s):   # the bag
    y=scu(s,'tum','kitchen_cu_l',y=1760,ppm=1000,yaw=10,emo='tired',look=(-.1,-.7),bnd=0,wet=.8,z0=1.12,z1=1.26,cy=.60); warm(s); mq(y); W0=s.T; D=s.dur; k=W0('c04:pull')+.05; y.do(-1,dur=.01,hpitch=8,R=(-16,-16,12,'grip',0),L=(12,-22,14,'relax',0)); y.do(k-.35,dur=.3,R=(-18,-20,11,'grip',0)); y.hold(k,'R',RXB(1.25)); y.do(k,dur=.45,ease='back',R=(-4,-8,32,'grip',0)); drips(s,[bpx(y,'wrR',(4,-6,0)),bpx(y,'head',(-16,-14,10))],k+.2,D,.3,None,'mid',.011,3,'cfe6ff'); s.sfx(k-.2,'sigh_cloth',2); s.sfx(k+.05,'crinkle2',4)
@shot('C04b','c04:prescription-0.10')
def _(s):   # white, small, dry
    s.plate('kitchen_table',blur=10,fg=False); warm(s); D=s.dur; s.prop(lambda c,t:(lambda q:(bighand(c,s.getlight(t),PW/2-20,960+q,30,-90,'open','L'),c.save(),c.translate(PW/2,560+q),rxbag(c,24,0,-3+2*math.sin(t*2)),c.restore(),bighand(c,s.getlight(t),PW/2+400,900+q,24,-160,'flat','R')))(200*(1-smooth(t/.2))),'mid'); s.sfx(.05,'crinkle3',2); s.sfx(.3,'magic_shimmer',-12); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.5,1.16,dur=D)
@shot('C05','c05-0.10')
def _(s):   # on the table
    s.plate('kitchen_wide',blur=9,fg=False); warm(s); D=s.dur; W0=s.T; k=W0('c05:set')+.12; Y=900
    def tb(c,t): p=sk.Rect.MakeLTRB(-50,Y,PW+50,PH+50); c.drawRect(p,sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,Y),(0,PH)],[skc('b8683a'),skc('8a4526')]))); [c.drawPath(spline([(-50,Y+40+i*62),(PW*.4,Y+30+i*66),(PW+50,Y+46+i*60)],False),stroke('9c5430',6,.6)) for i in range(5)]; c.drawPath(poly([(-50,Y),(PW+50,Y)],False),stroke(INK,12)); c.drawRect(sk.Rect.MakeLTRB(-50,Y+6,PW+50,Y+18),fill('e09a62',.8))
    s.prop(tb,'mid')
    def f(c,t):
        u=smooth(clamp(t/k)); yy=lerp(330,Y+70-12*20,u*u); x=PW*.5; sq=1+.10*math.sin(clamp((t-k)/.18)*math.pi)*(t>k); c.drawOval(sk.Rect.MakeLTRB(x-250*u,Y+40,x+260*u,Y+110),fill('3a1420',.35*u,blur=12)); v=smooth((t-k-.12)/.4); c.save(); c.translate(x,yy+ (sq-1)*200); c.scale(20*(2-sq),20*sq); rxbag(c,1.,0,2*(1-u)); c.restore(); bighand(c,s.getlight(t),x+300+520*v,yy-130-160*v,23,190,'pinch' if v<.05 else 'open','R')
    s.prop(f,'front'); s.sfx(k,'thump',3); s.sfx(k,'crinkle1',4); s.shake(k,5,.2); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.56,1.24,dur=D)
@shot('C06','c06-0.10')
def _(s):   # Lily's okay
    y=scu(s,'tum','kitchen_cu_l',yaw=20,emo='gentle',look=(.5,.0),bnd=0,wet=.8,z0=1.3,z1=1.4,cy=.48); warm(s); y.mcap=.5; y.do(-1,dur=.01,hpitch=3)
@shot('C07','c07-0.10')
def _(s):   # softly: she and Lily
    kit(s); D=s.dur; y,l,m=trio(s,hug=0,me_='gentle'); mq(m); m.do(-.4,dur=.01,lean=10,look=(-.4,.1)); m.touch(-.3,'R',lambda t:y.bone('wrL',t,(0,0,3)),.01,'flat'); y.do(-.5,dur=.01,look=(-.6,-.5),hyaw=-22,hpitch=6); y.touch(.0,'R',lambda t:l.bone('head',t,(0,14,-6)),.3,'flat'); l.do(.2,dur=.25,emo='gentle',look=(.5,.5)); mq(l,.2); cm(s,0,1.05,1.6,1.0,2.9); cm(s,.02,1.0,1.6,1.02,3.2,dur=D)
@shot('C08','c08-0.10')
def _(s):   # I got her medicine
    y=scu(s,'tum','kitchen_cu_l',yaw=16,emo='gentle',look=(.5,.05),bnd=0,wet=.8,z0=1.38,z1=1.52,cy=.47); warm(s); y.mcap=.5; y.do(-1,dur=.01,lid=.2); s.prop(tearp(y,1,.3,sp=1.2),'front') if 0 else None
