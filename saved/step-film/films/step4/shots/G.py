import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def zsit(s,**k):
    """Zoe on the bottom step, a cup in each hand"""
    d=dict(sit=.30,yaw=32,emo='worried',look=(.2,-.5),order=6); d.update(k); z=zd(s,(DX-.42,6.70,.06),**d); mq(z); z.do(-1,dur=.01,lean=6,R=(-2,-16,28,'grip',0),L=(-2,-16,28,'grip',0),sh=4); z.hold(-1,'R',ICE()); z.hold(-1,'L',ICE()); return z
def ydoor(s,**k): d=dict(yaw=6,order=3,look=(0,-.6)); d.update(k); return yd(s,(DX,8.0,.36),**d)
@shot('G01','g01-0.10')
def _(s):   # the latch
    s.plate('dawn_step',blur=7); s.cx0=DX; sunny(s); D=s.dur; daw(s,'stepm'); z=zsit(s); doorleaf(s,'dawn_stepm',.75); y=ydoor(s,emo='curious'); y.do(-1,dur=.01,at=(DX+.12,8.5,-9)); y.do(.92,dur=.01,at=(DX+.12,8.5,.36)); y.do(.95,dur=.35,at=(DX+.12,8.0,.36)); y.do(1.25,dur=.1,emo='shock',look=(0,-.9)); mq(y,1.25); z.do(.85,dur=.2,look=(.4,.5),emo='shock'); mq(z,.85); s.sfx(.75,'door_creak',2); s.sfx(0,'birds_day',-6); cm(s,0,DX,7.6,1.35,1.5); cm(s,.02,DX,7.4,1.15,1.3,dur=D)
@shot('G01b','g01:sitting-0.10')
def _(s):   # Zoe on the step
    daw(s,'stepm'); D=s.dur; z=zsit(s); z.do(.5,dur=.25,hyaw=20,look=(.5,.5)); y=ydoor(s,emo='shock',look=(0,-.9)); doorleaf(s,'dawn_stepm',lambda t:80); cm(s,0,DX-.15,6.7,.80,1.12); cm(s,.02,DX-.2,6.7,.80,1.32,dur=D); s.sfx(.2,'shoe_squeak',-8)
@shot('G02','g02-0.10')
def _(s):   # two coffees
    s.plate('dawn_stepm',blur=12,fg=False); sunny(s); D=s.dur
    def f(c,t):
        for i,(x,sd) in enumerate(((760,'R'),(1500,'L'))): r_=3*math.sin(t*22+i); yy=930+260*(1-back(clamp((t+.05-i*.12)/.25))); g=1 if i else -1; c.save(); c.translate(x,yy); c.rotate(r_); c.scale(1.,1.); icec(c,25,1.); c.restore(); bighand(c,s.getlight(t),x+g*40,yy-120,22,-90-g*16,'grip',sd,who='sienna',sleeve='2f8f97')
    s.prop(f,'mid'); s.sfx(.1,'ice_clink' if 0 else 'coin_ding',-14); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.5,1.15,dur=D)
@shot('G02b','g02:looking-0.10')
def _(s):   # terrified
    z=scu(s,'zoe','dawn_stepm',yaw=-8,emo='worried',look=(-.2,.5),z0=1.15,z1=1.3,cy=.49); sunny(s); mq(z); D=s.dur; z.do(-1,dur=.01,browh=4,sh=8); z.tremble(0,D+.2,1.1); z.do(.7,dur=.12,teeth=1,mopen=.14); z.mcap=.15; sweatp(s,z,0,D); s.sfx(.3,'gulp',1); s.sfx(.8,'heartbeat',3)
@shot('G02c','g02:slam-0.12')
def _(s):   # what she pictures
    daw(s,'stepm'); D=s.dur; z=zsit(s,emo='shock'); z.do(-1,dur=.01,yaw=178); k=.32; an=lambda t:80*(1-clamp((t-k+.16)/.16)**2); doorleaf(s,'dawn_stepm',an); z.do(k,dur=.07,lean=-14,sh=12,wind=3); z.do(k+.15,dur=.3,lean=0); dreamy(s,-.3,.9); s.prop(lambda c,t:[c.drawPath(limb([(PW*.5+math.cos(a)*r0,PH*.42+math.sin(a)*r0*.8),(PW*.5+math.cos(a)*(r0+130),PH*.42+math.sin(a)*(r0+130)*.8)],[3,12]),fill('ffffff',.9*(1-(t-k)/.35))) for a in(0,.6,1.2,1.9,2.6,3.14,3.8,4.6,5.4) for r0 in(420+500*(t-k),)] if k<t<k+.35 else None,'front'); s.sfx(k,'thump',7); s.sfx(k,'doorrattle',2); s.shake(k,22,.35); cm(s,0,DX,7.4,.98,1.35); cm(s,k,DX,7.6,1.05,1.55,dur=.1,ease='out')
@shot('G03','g03-0.10')
def _(s):   # before you yell
    z=scu(s,'zoe','dawn_stepm',yaw=14,emo='worried',look=(.4,.4),z0=1.22,z1=1.32,cy=.48); sunny(s); z.do(-1,dur=.01,browh=4,sh=5); z.mcap=.8; z.do(.1,dur=.2,R=(6,0,34,'open',0))
@shot('G04','g04-0.10')
def _(s):   # up with her hands
    daw(s,'step'); D=s.dur; W0=s.T; k=W0('g04:standing')-.15; y=ydoor(s,emo='angry' if 0 else 'dry',look=(0,-.6)); doorleaf(s,'dawn_step',lambda t:80); z=zsit(s,yaw=30,look=(.5,.6)); z.do(k,dur=.28,ease='back',sitting=0,at=(DX+.05,6.25,.06),lean=-4,yaw=26); z.do(k+.1,dur=.25,ease='back',R=(20,24,14,'grip',0),L=(20,24,14,'grip',0),emo='shock'); mq(z,k+.1); z.tremble(k+.3,D+.2,.7); y.do(k+.2,dur=.15,lean=-6,emo='shock'); mq(y,k+.2); s.sfx(k,'sigh_cloth',3); s.sfx(k+.05,'pop',0); cm(s,0,DX,7,.95,1.5); cm(s,k,DX+.05,7,1.05,1.7,dur=.25)
@shot('G05','g05-0.10')
def _(s):   # not alone
    z=scu(s,'zoe','dawn_stepm',yaw=8,emo='worried',look=(.2,.3),z0=1.35,z1=1.46,cy=.47); sunny(s); z.do(-1,dur=.01,browh=4); z.mcap=.7; z.do(.65,dur=.25,look=(-.9,.0),hyaw=-20); s.sfx(.7,'dong_low',-4)
@shot('G06','g06-0.10')
def _(s):   # past her shoulder
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=-10,emo='curious',look=(-.2,.1),bnd=0,z0=1.1,z1=1.26,cy=.49); sunny(s); mq(y); D=s.dur; z=s.actor('sienna',px=(1960,2060),ppm=1100,yaw=178,emo='worried',speaker='NOBODY',order=9); y.do(.45,dur=.3,hyaw=22,look=(.7,.2),hroll=6); s.sfx(.4,'whoosh_soft',-4)
@shot('G06b','g06:jaw-0.12')
def _(s):   # jaw
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=8,emo='shock',look=(.4,.1),bnd=0,z0=1.45,z1=1.7,cy=.46); sunny(s); D=s.dur; W0=s.T; k=W0('g06:drops')-.10; mq(y); y.do(k,dur=.12,ease='back',mopen=1.,hpitch=-4,eye=1.15); y.mcap=1.; s.sfx(k,'pop',3); s.sfx(k+.05,'crowd_gasp',-10); s.shake(k,9,.2)
