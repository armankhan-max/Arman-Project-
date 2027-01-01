import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from H import tend,tfeet,TX,TY
from G import ydoor
@shot('I01','i01-0.10')
def _(s):   # the drive between you
    daw(s,'side'); D=s.dur; a=tn(s,(TX-.2,4.75,.05),yaw=40,emo='worried',look=(.5,.1),order=5); y=yd(s,(DX+.1,7.5,.34),yaw=-50,emo='curious',look=(-.6,0),order=4); a.do(.6,dur=.25,fRu=6,fRp=-8,lean=6); a.do(1.1,dur=.25,fRu=0,fRp=0,lean=-2); s.sfx(.9,'shoe_squeak',-6); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.52,1.12,dur=D)
@shot('I02','i02-0.10')
def _(s):   # nothing to waste
    a=tfeet(s,lv=.98); D=s.dur; W0=s.T; k=W0('i02:steps')-.05; a.do(k-.4,dur=.3,fRu=9,fRp=-10); a.do(k,dur=.16,fRu=0,fRp=0); beep(s,a,k+.12,2,low=1); s.shake(k+.12,8,.2); s.sfx(k+.1,'thump',-4); s.cam(0,.5,.72,1.3); s.cam(.02,.49,.74,1.5,dur=D)
@shot('I03','i03-0.10')
def _(s):   # by the letter box
    daw(s,'end'); D=s.dur; a=tend(s,x=-4.35,y=3.6,emo='worried',look=(.1,.2)); a.do(.2,dur=.3,pose='crossed',sh=6); a.tremble(.3,D+.2,.8); s.sfx(0,'wind_soft',3); leaves(s,9,6,170); cm(s,0,-4.25,3.6,.95,1.25); cm(s,.02,-4.25,3.6,.98,1.6,dur=D)
@shot('I03b','i03:shivering-0.10')
def _(s):   # cold
    a=scu(s,'tesn','dawn_end',yaw=4,emo='worried',look=(.1,.0),z0=1.12,z1=1.26,cy=.50,wet=.8); sunny(s); mq(a); D=s.dur; a.do(-1,dur=.01,sh=9,R=(-14,-6,20,'flat',0),L=(-14,-6,20,'flat',0),teeth=1,mopen=.12); a.mcap=.12; a.tremble(0,D+.2,1.7); s.prop(lambda c,t:[(lambda u:c.drawCircle(1290+330*u+20*i,850-60*u-14*i,40+90*u,fill('ffffff',.40*math.sin(math.pi*u),blur=22)))(((t-.3)/1.1)%1) for i in range(3)] if t>.3 else None,'front'); s.sfx(.3,'breath',3); s.sfx(0,'wind_soft',2)
@shot('I04','i04-0.10')
def _(s):   # a nod
    a=scu(s,'tesn','dawn_end',yaw=0,emo='sad' if 0 else 'worried',look=(0,.1),z0=1.18,z1=1.34,cy=.48); sunny(s); mq(a); D=s.dur; W0=s.T; k=W0('i04:nod')-.25; a.do(-1,dur=.01,browh=3,sh=3); a.do(k,dur=.25,hpitch=14,lid=.45); a.do(k+.35,dur=.3,hpitch=0,lid=.05,emo='gentle'); mq(a,k+.35); s.sfx(k+.1,'heartbeat',3)
@shot('I05','i05-0.10')
def _(s):   # your own ankle
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=6,emo='curious',look=(.1,.1),bnd=0,z0=1.2,z1=1.3,cy=.49); sunny(s); mq(y); D=s.dur; y.do(.35,dur=.3,look=(0,-.9),hpitch=10); s.sfx(.4,'sigh_cloth',-6)
@shot('I06','i06-0.10')
def _(s):   # one green line
    y=feetcu(s,'dawn_stepm',x=1130,y=1130,ppm=2300,blur=12,yaw=20,bndl=0.); sunny(s); mq(y); gline(s,y); D=s.dur; W0=s.T; b=bpx(y,'anR',(0,4,5))(0); s.sfx(.2,'magic_shimmer',-10); s.cam(0,b[0],b[1]-40,1.05); s.cam(.02,b[0],b[1]-30,1.35,dur=D)
@shot('I06b','i06:feels-0.12')
def _(s):   # light
    y=feetcu(s,'dawn_stepm',x=1130,y=1130,ppm=1500,blur=9,yaw=20,bndl=0.); sunny(s); mq(y); gline(s,y); D=s.dur; W0=s.T; k=W0('i06:light')-.15; y.do(k,dur=.45,fRu=17,fRp=-6,fRf=8); y.wob(k+.4,D+.3,'fRf',3,1.4); s.prop(lambda c,t:[(lambda p,u:PR.sparkle(c,p[0]+dx,p[1]+dy-40*u,46*math.sin(math.pi*u),1,'ffffff') if 0<u<1 else None)(bpx(y,'anR',(0,0,5))(t),(t-k-i*.12)/.6) for i,(dx,dy) in enumerate(((-150,60),(150,90),(-120,-110),(170,-60)))],'front'); s.sfx(k,'magic_shimmer',-1); s.sfx(k,'whoosh_soft',0); s.cam(0,.49,.68,1.25); s.cam(k,.49,.66,1.38,dur=.5)
