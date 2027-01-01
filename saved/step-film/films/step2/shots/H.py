import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
SHK=('shock','worried','curious','shock')
@shot('H01','h01-0.12')
def _(s):   # stop, people are looking
    z=zc(s,'gym_bl',yaw=-16,emo='nervous',look=(-.5,0),z0=1.12,z1=1.26); W0=s.T; k=W0('h01:making')-.1; z.mcap=.6; z.do(-1,dur=.01,sh=5,smile=-.4); z.do(.05,dur=.25,R=(-10,2,24,'flat',0),hroll=-5,look=(.8,.1)); z.do(.55,dur=.2,look=(-.5,0)); z.do(k,dur=.25,R=(8,-14,26,'open',0),L=(8,-14,26,'open',0),browh=2,lean=6); z.wob(k,s.dur,'bob',.8,4); s.sfx(.05,'sigh_cloth',0)
@shot('H02','h02-0.12')
def _(s):   # a hand
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; k=W0('h02:reaching')-.05; stands(s,((8,0),),emo=SHK,seed=6,xs=(-3.6,3.6),yaw=0,skip=((-1.0,1.15),)); y=you(s,(-.42,7.1,0),yaw=-14,emo='angry',look=(-.4,-.1),order=4,bndl=.41); y.do(-1,dur=.01,R=(9,-34,8,'fist',0),L=(12,-30,10,'fist',0)); z=zoe(s,(.62,7.1,0),yaw=-46,emo='worried',look=(-.6,.1),order=5); z.do(-1,dur=.01,smile=-.4); z.do(k,dur=.1,lean=6); z.touch(k,'R',lambda t:y.bone('wrL',t,(3,9,3)),.55,'open'); y.do(k+.6,dur=.15,look=(.8,-.3),emo='frozen'); mq(y); mq(z); s.sfx(k,'sigh_cloth',-2); s.sfx(k+.55,'pop',-6); cm(s,0,.1,7.1,.95,1.6); cm(s,.02,.05,7.1,.90,2.0,dur=D)
@shot('H03','h03-0.12')
def _(s):   # yank
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; k=W0('h03:yank')-.02; stands(s,((8,0),),emo='shock',seed=6,xs=(-3.6,3.6),yaw=0,skip=((-1.2,1.35),)); y=you(s,(-.42,7.1,0),yaw=10,emo='angry',look=(.7,0),order=5,bndl=.41); z=zoe(s,(.62,7.1,0),yaw=-46,emo='worried',look=(-.6,0),order=4); y.do(-1,dur=.01,L=(16,-22,18,'fist',0),R=(9,-34,8,'fist',0)); z.touch(-1,'R',lambda t:y.bone('wrL',min(t,k),(3,9,3)),.01,'grip'); z.touch(k+.02,'R',None,.12); y.do(k,dur=.12,ease='out',L=(-6,10,20,'fist',0),twist=20,lean=-9); y.do(k+.02,dur=.35,ease='out',at=(-.72,7.1,0)); y.do(k+.3,dur=.25,twist=0,lean=4,L=(6,-6,26,'fist',0)); z.do(k+.03,dur=.12,lean=-10,emo='shock',R=(18,0,22,'open',0),L=(20,-8,18,'open',0)); z.do(k+.05,dur=.3,at=(.78,7.1,0)); mq(y); mq(z); s.prop(lambda c,t:PR.burst(c,*bpx(z,'chest',(-14,2,24))(k)[:2],t-k,r=190,n=13,col='ffffff'),'mid'); s.sfx(k,'whoosh_fast',4); s.sfx(k+.05,'sigh_cloth',4); s.shake(k,12,.25); cm(s,0,.1,7.1,.90,1.9); cm(s,k,.03,7.1,.95,1.65,dur=.18,ease='out')
@shot('H04','h04-0.12')
def _(s):   # don't
    y=yc(s,'gym_bl',yaw=20,emo='angry',look=(.5,0),z0=1.22,z1=1.32,cy=.48); W0=s.T; k=W0("h04:touch")-.05; y.mcap=1.; y.do(.02,dur=.12,lean=7,sh=6); y.do(k,dur=.10,lean=15,hroll=5); y.tremble(k,s.dur+.1,1.); s.prop(lambda c,t:rays(s,PW*.5,PH*.5,t,'ff9a8a',.28*smooth((t-k)/.1),20)(c,t),'back'); s.shake(k,14,.3); s.sfx(k,'thump',2)
@shot('H05','h05-0.12')
def _(s):   # you watched
    y=yc(s,'gym_bl',yaw=22,emo='angry',look=(.5,0),z0=1.14,z1=1.24); y.mcap=1.; y.do(.02,dur=.14,ease='back',R=(6,4,38,'point',0),L=(12,-22,14,'fist',0),lean=9); y.wob(.2,s.dur,'hpitch',3,3); s.sfx(.02,'whoosh_soft',2)
@shot('H05b','h05:Tessa-0.14')
def _(s):   # this morning, by the lockers
    s.plate('oak_lkm',grade=dict(sat=.45,sepia=.25)); W0=s.T; D=s.dur; k=W0('h05:trip')-.02; y=you(s,(9.05,1.0,0),yaw=70,emo='tired',look=(.5,0),order=6,pack=1,bndl=.55); a=tessa(s,(10.42,1.15,0),yaw=-58,emo='smug',look=(-.6,-.3),order=4); z=zoe(s,(11.35,1.35,0),yaw=-34,emo='neutral',look=(-.7,0),order=2); z.do(-1,dur=.01,R=(-5,-8,28,'grip',0)); z.hold(-1,'R',phonep(1.0)); a.do(k-.25,dur=.22,ease='out',fRf=52,fRu=6,fRp=16); y.do(k-.45,dur=.42,at=(9.35,1.0,0)); y.do(k,dur=.35,ease='grav',rot=38,emo='shock',R=(20,10,24,'open',0),L=(20,10,24,'open',0)); a.do(k+.25,dur=.2,emo='laugh',pose='hips'); z.do(k+.2,dur=.2,emo='shock'); z.do(k+.6,dur=.25,look=(-.2,-.8),emo='nervous',hpitch=8); mq(y); mq(z); mq(a); flash(s,0,.9,.16); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1250,[skc('f4f0ff',0),skc('f4f0ff',0),skc('f4f0ff',.7)],[0,.6,1]))),'screen'); s.sfx(0,'timewarp',-5); s.sfx(k,'thump',4); s.shake(k,9,.2); s.cx0=10; cm(s,0,10.1,1.0,.92,1.35); cm(s,.02,10.2,1.0,.90,1.45,dur=D)
@shot('H05c',"h05:didn't-0.14")
def _(s):   # a zip where the word should be
    z=zc(s,'gym_bl',yaw=-12,emo='worried',look=(-.4,-.1),z0=1.16,z1=1.36,cy=.48); W0=s.T; k=W0('h05:say')-.1; z.do(-1,dur=.01,smile=0); z.do(k,dur=.2,look=(-.2,-.8),browh=2); mq(z); F=lambda x,yy:bpx(z,'head',(x,-17+yy,20))
    def f(c,t):
        u=smooth((t-.15)/.45); A=F(-9,0)(t); B=F(9,0)(t); p=A[2]
        if u<=.02: return
        c.drawPath(poly([A[:2],(lerp(A[0],B[0],u),lerp(A[1],B[1],u))],False),stroke(INK,p*.050)); n=11
        for i in range(n):
            v=(i+.5)/n
            if v<u: x,yy=lerp(A[0],B[0],v),lerp(A[1],B[1],v); c.drawPath(poly([(x,yy-p*.028),(x,yy+p*.028)],False),stroke('dfe6f4',p*.014))
        x,yy=lerp(A[0],B[0],u),lerp(A[1],B[1],u); c.save(); c.translate(x,yy); c.scale(p/100,p/100); R(c,-3,-3,6,6,1.6,'ffc23d',1.8); R(c,-1.6,3,3.2,7,1.4,'ffc23d',1.6); c.restore()
    s.prop(f,'front'); s.sfx(.15,'rip_paper',-1); s.sfx(k+.2,'gulp',-3)
@shot('H06','h06-0.12')
def _(s):   # the friend mask
    s.plate('gym_bl',blur=4,fg=False); W0=s.T; D=s.dur; k=W0('h06:pretending')+.12; z=zoe(s,px=(1150,1980),ppm=930,yaw=-6,emo='worried',look=(-.2,0),order=4); z.do(-1,dur=.01,smile=-.5,R=(12,2,26,'grip',0)); z.do(k,dur=.35,R=(20,-22,20,'grip',0),look=(-.5,-.4)); mq(z); HD=lambda t:bpx(z,'head',(0,-1,24))(t)
    def f(c,t):
        x,yy,p=HD(t); u=smooth((t-k)/.4); x=lerp(x,x-p*.52,u); yy=lerp(yy,yy+p*.40,u); c.save(); c.translate(x,yy); c.rotate(-20*u); c.scale(p/100,p/100); c.drawPath(limb([(2,20),(6,52)],[4.4,4.4]),fill(INK)); c.drawPath(limb([(2,20),(6,51)],[2.6,2.6]),fill('c98a4a')); c.drawOval(sk.Rect.MakeLTRB(-25,-26,25,24),stroke(INK,4.4)); c.drawOval(sk.Rect.MakeLTRB(-25,-26,25,24),fill('fff3d0')); [c.drawPath(spline([(g*11-6,-2),(g*11,-9),(g*11+6,-2)],False),stroke(INK,3.2)) for g in(-1,1)]; m=spline([(-13,6),(0,8),(13,6),(8,15),(0,18),(-8,15)],True,.15); c.drawPath(m,stroke(INK,2.6)); c.drawPath(m,fill('ff6f8a')); [c.drawCircle(g*18,6,3.6,fill('ffb0b8')) for g in(-1,1)]; c.restore()
    s.prop(f,'front'); s.sfx(.05,'pop',-3); s.sfx(k,'whoosh_soft',2); s.cam(0,.5,.52,1.12); s.cam(.02,.5,.51,1.22,dur=D,ease='lin')
@shot('H07','h07-0.12')
def _(s):   # the second it gets hard
    y=yc(s,'gym_rev',yaw=18,emo='hurt',look=(.5,0),z0=1.14,z1=1.28); W0=s.T; k=W0('h07:uncomfortable')-.05; y.mcap=1.; y.do(.05,dur=.2,R=(20,0,24,'open',0)); y.do(k,dur=.16,emo='angry',R=(24,-10,20,'open',-30),lean=8,hroll=5); y.do(k+.7,dur=.25,look=(.5,-.5)); s.sfx(.1,'heartbeat',2)
@shot('H07b','h07:look-0.12')
def _(s):   # your shoes
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; q=W0('h07:shoes')-.25; z=zoe(s,(.1,7.0,0),yaw=8,emo='worried',look=(-.2,-.1),order=5,pose='clasp'); z.do(.05,dur=.3,look=(.1,-.9),hpitch=9,emo='sad',smile=-.4); z.do(q+.15,dur=.2,fRt=0 if 0 else 0) if 0 else None; mq(z); z.wob(q,D+.5,'fRf',3,2.4); s.sfx(q,'shoe_squeak',-4); cm(s,0,.1,7.0,1.02,2.3); cm(s,q-.05,.12,7.0,.20,3.0,dur=.35)
@shot('H08','h08-0.12')
def _(s):   # all of you
    s.plate('gym_blw'); s.cx0=-.8; W0=s.T; D=s.dur; b=W0('h08:same')-.10; stands(s,((11,0),(12,1),(12,2)),emo=SHK,pose=('rest','clasp','rest'),seed=15,xs=(-6.6,5.2),yaw=0,hop=0); y=you(s,(-.8,5.9,0),yaw=0,emo='angry',look=(-.7,.1),order=6,bndl=.41); y.mcap=1.; y.do(-1,dur=.01,R=(40,4,8,'point',0),L=(12,-26,12,'fist',0)); y.do(.15,dur=.7,yaw=0,look=(.7,.1),R=(10,4,38,'point',0)); y.do(b,dur=.14,ease='back',L=(36,2,14,'open',0),R=(36,2,14,'open',0),lean=9,look=(0,0),hyaw=0); s.shake(b,14,.3); s.sfx(0,'whoosh_soft',2); s.sfx(b,'dong_low',1); cm(s,0,-1.6,6.6,1.05,1.75); cm(s,.02,.2,6.6,1.05,1.75,dur=b); cm(s,b,-.8,6.4,1.0,1.50,dur=.2,ease='out')
