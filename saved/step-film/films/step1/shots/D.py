import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import sock,mplate

@shot('D01','d01-0.10')
def _(s):   # thick wool
    old(s,'D','D01',None,262); s.plate('bathm_hall',blur=9); W0=s.T
@shot('D01b','d01:slide-0.16')
def _(s):   # down the hallway towards us, not one beep
    s.plate('bathm_hall'); W0=s.T; D=s.dur; y=sock(you(s,(-3.45,-2.78,0),yaw=24,emo='grin',look=(.1,-.2),order=5)); y.do(-1,dur=.01,bndn=262,R=(28,4,-8,'open',0),L=(28,10,22,'open',0),fRf=-12,fLf=14,crouch=.22,lean=-5); y.do(0,dur=D+.2,ease='out',at=(-1.15,-2.74,0)); y.wob(0,D,'lean',4,1.5); y.wob(0,D,'side',3,1.1); y.do(.4,dur=.3,emo='laugh'); y.mcap=.7
    s.sfx(0,'slide',6); s.sfx(.02,'whoosh_soft',2); a,b=s.project(-3.3,-2.78,.9),s.project(-1.2,-2.75,.95); s.cam(0,a[0]+40,a[1]+20,1.75); s.cam(0,b[0]+20,b[1]+10,1.20,dur=D); s.dolly(0,0,-.10,.35); s.dolly(0,0,-.05,-.20,dur=D)
@shot('D01c','d01:hardwood-0.12')
def _(s):   # the same slide through her own eyes: the number does not move
    D=s.dur; g=Slide(lambda t:2.15*(1-(1-clamp(t/(D*.95)))**2)); povfeet(s,'hall',(-3.26,-2.85),g,lambda t:262,ang=90,sock=1,walls=((-.44,'f7dcb8'),(.45,'f2d3ae')),zoom=lambda t:1.04+.05*t/D); s.sfx(0,'slide',7); s.sfx(D*.8,'shoe_squeak',-5); s.sfx(D*.85,'magic_shimmer',-6)
@shot('D02','d02-0.12')
def _(s): old(s,'D','D02',((-.3,0,-.05),(.15,0,.15)),240)
@shot('D02b','d02:have-0.08')
def _(s): old(s,'D','D02b',None,240)
@shot('D03','d03-0.10')
def _(s): old(s,'D','D03',((.3,.05,-.1),(-.1,0,.15)),240)
@shot('D03b','d03:lunch-0.05')
def _(s): old(s,'D','D03b',((-.15,0,0),(.1,0,.12)),240)
@shot('D04','d04-0.10')
def _(s):   # what the walk would cost: the floor of the corridor, forty gone
    D=s.dur; W0=s.T; n=7; g=Gait(.46); g.walk(-.2,D+.1,n,'L'); a=.1; b=W0('d04:forty')+.35; v=lambda t:int(round(240-40*clamp((t-a)/max(.5,D-a-.15)))); povfeet(s,'oak',(-1.9,.35),g,v,ang=90,flashk=g.land,zoom=lambda t:1+.06*t/D); feesnd(s,[k for k in g.land if 0<k<D],0); [s.sfx(a+i*(D-.3)/12,'coin_ding',-6) for i in range(12)]; s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[fill('fffaf0',0).getColor(),fill('fffaf0',.55).getColor()],[.55,1]))),'screen')
@shot('D04b','d04:walk-0.10')
def _(s):   # so she does not
    y=scu(s,'tum','class_cu',x=1150,y=1990,ppm=980,blur=9,z0=1.16,z1=1.30,cy=.48,yaw=10,emo='worried',look=(.9,.1)); D=s.dur; W0=s.T; b=W0('d04:back'); y.do(b-.35,dur=.3,look=(0,-.8),emo='tired'); y.do(b+.2,dur=.3,emo='closed',sh=-2); s.sfx(b+.1,'breath',1); s.sfx(0,'clock_ticks',0); s.dolly(0,-.1,0,0); s.dolly(0,.08,0,.06,dur=D)
@shot('D05','d05-0.12')
def _(s):   # from her seat: they lean in and look
    s.plate('class_cu',blur=5,fg=False); D=s.dur; W0=s.T; c_=W0('d05:call')-.1
    for i,(n,x,pp,yw,e) in enumerate((('g2',640,860,24,'smug'),('g1',1180,900,-3,'curious'),('cap',1700,870,-24,'suspicious'))): a=s.actor(n,px=(x,1930+20*i),ppm=pp,yaw=yw,emo=e,speaker='NOBODY',look=(.25*(1-i),-.35),order=5-abs(i-1)); a.do(-1,dur=.01,lift=-.35,lean=0); a.do(.06+.14*i,dur=.45,ease='out',lift=0,lean=(7,6,-7)[i],hpitch=8); a.do(c_+.08*i,dur=.2,look=((.8,0),(-.8,0),(-.8,0))[i],hroll=(5,-4,5)[i]); a.wob(c_,D,'mopen',.35,3+i); a.mcap=.6
    s.sfx(0,'class_murmur',0); s.sfx(.1,'sigh_cloth',-2); s.cam(0,.5,.52,1.06); s.cam(.02,.5,.48,1.18,dur=D); s.dolly(0,0,-.1,0); s.dolly(0,.05,0,.05,dur=D)
@shot('D05b','d05:when-0.10')
def _(s):   # the whole class is back, she has not moved
    s.plate('class_front'); D=s.dur; y=you(s,(.74,4.2,0),sit=.45,yaw=-6,emo='blank',look=(0,0),layer=1); y.do(-1,dur=.01,pose='knees',bndn=240); k=s.T('d05:still'); y.do(k,dur=.12,look=(.7,.1)); y.do(k+.35,dur=.15,look=(0,-.2))
    for i,(x,yy,sd,dx) in enumerate(((-2.6,5.0,34,4.6),(2.3,3.45,52,-5.6),(-3.6,5.3,63,4.),(3.0,5.25,45,-4.4))): a=s.actor(f'q{i}',(x,yy,0),cast=crowd_look(sd),yaw=78 if dx>0 else -78,emo='happy',speaker='NOBODY',layer=1 if yy<5 else 0); a.walk(-.4,D+.3,(x+dx,yy,0))
    im=load(f'{W}/plates/class_front_fg3.png'); s.prop(lambda c,t:c.drawImageRect(im,sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)),'top'); s.sfx(0,'class_murmur',-2); s.sfx(0,'clock_ticks',2); cm(s,0,.4,4.2,.95,1.25); cm(s,.02,.72,4.2,.92,1.85,dur=D)
def face(s,name,x,**k):
    s.plate('class_cu',blur=9,fg=False); a=s.actor(name,px=(x,1950),ppm=1010,speaker='NOBODY',**k); D=s.dur; s.cam(0,.5,.48,1.14); s.cam(.02,.5,.46,1.30,dur=D); s.dolly(0,.06,0,0); s.dolly(0,-.06,0,.05,dur=D); s.sfx(0,'whoosh_fast',-6); return a
@shot('D06','d06-0.10')
def _(s): a=face(s,'g1',1150,yaw=-12,emo='bored',look=(0,-.3)); a.do(.05,dur=.25,mopen=.5,hroll=6,hpitch=-8); a.mcap=.7; a.do(.45,dur=.2,mopen=0,hpitch=6,look='cam')
@shot('D06b','d06:Dramatic-0.10')
def _(s): a=face(s,'g2',1150,yaw=14,emo='smug',look='cam'); a.do(.04,dur=.2,R=(12,30,12,'open',0),hroll=-12,hpitch=-10,emo='closed',mopen=.35); a.mcap=.6; a.do(.5,dur=.2,emo='smug',look='cam',hroll=0,hpitch=4)
@shot('D06c','d06:Weird-0.10')
def _(s): a=face(s,'cap',1150,yaw=-10,emo='disgust',look='cam'); a.do(.05,dur=.25,lean=-5,hroll=7,hyaw=-10,mopen=.3); a.mcap=.5; a.do(.5,dur=.35,hyaw=24,look=(.8,0),mopen=0)
