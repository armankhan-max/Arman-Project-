import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
CARS=(('ff5a6e',-1.95,1.05,.02),('4fa8f0',.55,1.05,.30),('ffc23d',3.05,1.05,.62))
@shot('A01','a01')
def _(s):   # three cars for one girl
    s.plate('town_side'); s.cx0=.5; W0=s.T; D=s.dur
    for i,(col,X,Y,t0) in enumerate(CARS):
        def f(c,t,X=X,Y=Y,t0=t0,col=col,i=i):
            u=clamp((t-t0)/.55); x=X-7.5*(1-u)**2.2; x_,y_,p=pk(s,x,Y,0); br=max(0,1-abs(t-t0-.62)/.16); c.drawOval(sk.Rect.MakeLTRB(x_-p*1.02,y_-p*.06,x_+p*1.02,y_+p*.09),fill('1c0f3c',.35)); c.save(); c.translate(x_,y_); c.rotate(3.2*br); car(c,col,p/152,roll=x*5); c.restore()
        s.prop(f,'mid'); s.prop(lambda c,t,X=X,t0=t0:dust(c,*pk(s,X-.9,1.0,.03)[:2],t-t0-.42,80,9,'f4efe2'),'front'); s.sfx(t0,'car_pass',-6); s.sfx(t0+.45,'shoe_squeak',-6); s.shake(t0+.55,6,.18)
    s.prop(lambda c,t:[PR.sparkle(c,*pk(s,X+.45,Y,.62)[:2],46*max(0,math.sin((t-t0-.8)*5)),1,'ffffff') for _,X,Y,t0 in CARS if t>t0+.8],'front'); leaves(s,5,3); cm(s,0,.4,1.3,.8,1.30); cm(s,.02,.5,1.3,.75,1.52,dur=D,ease='lin')
@shot('A01b','a01:car-0.10')
def _(s):   # the keys
    a=tc(s,'town_side',yaw=-10,emo='smug',look=(-.2,0),z0=1.10,z1=1.24); W0=s.T; k=.22; a.do(-1,dur=.01,R=(16,-20,24,'pinch',0)); a.do(.02,dur=.22,ease='back',R=(20,12,26,'pinch',0)); a.hold(-1,'R',lambda c,a_=None,h=None,ang=0:(c.scale(1.35,1.35),carkey(c,n=3,t=a_.q['t'] if a_ is not None else 0))); a.do(k,dur=.2,look=(-.7,.3)); a.do(.75,dur=.22,look=(0,0),smile=.95,hroll=6); a.wob(.2,1.,'hroll',2,4)
    s.sfx(.1,'clink',3); s.sfx(.3,'clink',1); s.sfx(.5,'clink',0); s.sfx(.8,'magic_shimmer',-8)
@shot('A02','a02-0.10')
def _(s):   # a budget, whatever that is
    a=tc(s,'oak_midc',yaw=6,emo='curious',look=(-.2,-.5),z0=1.12,z1=1.22); W0=s.T; b=W0('a02:budget')-.05; a.do(-1,dur=.01,R=(6,-6,34,'pinch',0)); a.hold(-1,'R',lambda c,a_=None,h=None,ang=0:(c.save(),c.rotate(180*smooth(((a_.q['t'] if a_ is not None else 0)-.55)/.3)),c.scale(1.5,1.5),receipt(c,1.,0.),c.restore())); a.do(.5,dur=.3,hroll=16,browd=8); a.do(b,dur=.18,emo='disgust',look=(-.3,-.3),hroll=-6); a.hold(b+.45,'R',None); a.do(b+.35,dur=.16,R=(34,8,16,'open',-20),emo='bored',look=(.4,.3),hroll=0)
    A=bpx(a,'wrR',(0,4,4)); 
    def f(c,t):
        u=t-b-.45
        if u>0: x,y,p=A(b+.44); c.save(); c.translate(x-520*u,y-560*u+900*u*u); c.rotate(-420*u); c.scale(p/100*1.5,p/100*1.5); receipt(c,1.,.6); c.restore()
    s.prop(f,'mid'); s.sfx(.05,'paper_unfold',2); s.sfx(.55,'crinkle2',-3); s.sfx(b+.4,'whoosh_soft',2)
@shot('A03','a03-0.10')
def _(s):   # every morning, side by side
    s.plate('oak_midc'); W0=s.T; D=s.dur; y=you(s,(-2.1,.75,0),yaw=78,emo='tired',look=(.5,-.2),order=5,pack=1,bndl=.62); y.walk(-.3,D+.4,(.1,.75,0),swing=.4); feewalk(s,y,.18,4,.5,d=.36,w=24,hop=16,off=(-11,-2,12)); a=tessa(s,(-1.05,.15,0),yaw=78,hyaw=-30,emo='grin',look=(.3,.1),order=8); a.do(-1,dur=.01,R=(20,0,12,'open',0),L=(20,0,12,'open',0)); a.walk(-.3,D+.4,(1.15,.15,0),swing=1.6)
    for i in range(8): a.jump(.05+.30*i,.13,.28); s.sfx(.30+.30*i,'boing',-13)
    a.wob(0,D,'side',6,1.7); a.wob(0,D,'hroll',5,1.7,1.); s.sfx(0,'crowd_murmur',-10); s.sfx(0,'footsteps_walk',0); cm(s,0,-1.35,.5,.85,1.45); cm(s,.02,.45,.5,.85,1.5,dur=D,ease='lin')
@shot('A03b','a03:exaggerated-0.10')
def _(s):   # bouncy little boots
    s.plate('oak_midc',blur=8,fg=False); W0=s.T; D=s.dur; a=tessa(s,px=(700,1120),ppm=1350,yaw=60,emo='grin',order=5); n=int(D/.36)+1
    a.do(-1,dur=.01,fRf=0,fLf=0)
    for i in range(n):
        t=.36*i; q,o=('fR','fL') if i%2 else ('fL','fR'); a.do(t,dur=.17,ease='out',px=0,**{q+'u':24,q+'f':22,q+'p':-26,o+'p':16}) if 0 else a.do(t,dur=.17,ease='out',**{q+'u':24,q+'f':20,q+'p':-24}); a.do(t+.18,dur=.13,ease='grav',**{q+'u':0,q+'f':7,q+'p':0}); a.jump(t,.07,.30); s.sfx(t+.30,'pop',-2); s.sfx(t+.02,'boing',-8)
        s.prop(lambda c,t_,t=t:dust(c,1000+330*(t/D),1150,t_-t-.30,64,8,'ffffff',i),'mid'); s.prop(lambda c,t_,t=t,i=i:(c.save(),c.translate(1000+250*(t/D)+(170 if i%2 else -90),770),[c.drawPath(arc(0,0,60+28*j,-150,-30),stroke('ffffff',10,.9*clamp(1-(t_-t-.02)/.3))) for j in range(2)],c.restore()) if t<t_<t+.34 else None,'back')
    a.do(0,dur=D,ease='lin',shiftb=0); y=you(s,px=(1750,1090),ppm=1250,yaw=66,emo='tired',order=2,bndl=.6); y.do(-1,dur=.01,fRf=9,fLf=-9); y.do(.4,dur=.4,fRf=-6,fLf=10); y.do(1.2,dur=.4,fRf=10,fLf=-6); flashb(y,1.2,.3); s.sfx(1.2,'beep',-3); s.cam(0,.50,.72,1.25); s.cam(.02,.53,.72,1.42,dur=D,ease='lin')
@shot('A03c','a03:right-0.10')
def _(s):   # her face, always in yours
    s.plate('oak_cu'); W0=s.T; D=s.dur; m=W0('a03:mock')-.08; y=you(s,px=(820,1980),ppm=930,yaw=36,hyaw=8,emo='tired',look=(.2,-.5),order=4,pack=1); a=tessa(s,px=(1560,1960),ppm=930,yaw=-34,emo='grin',look=(-.6,0),order=5); a.mcap=.5
    for i in range(6): a.do(.02+.34*i,dur=.16,ease='out',lift=.10,hroll=7*(-1)**i); a.do(.19+.34*i,dur=.14,ease='grav',lift=0); y.do(.05+.34*i,dur=.14,sh=2+i%2); s.sfx(.33+.34*i,'boing',-14)
    y.do(m-.6,dur=.25,look=(.8,.1),emo='dry'); a.do(m,dur=.16,ease='back',lean=12,emo='smug',R=(6,0,38,'open',0),L=(18,2,28,'open',0),hroll=-8); a.wob(m,D,'hyaw',6,3); y.do(m+.1,dur=.15,hyaw=-10,look=(-.4,.1),lid=.7); s.sfx(m,'whoosh_soft',0); s.cam(0,.50,.52,1.10); s.cam(.02,.50,.52,1.24,dur=D,ease='lin')
@shot('A04','a04-0.10')
def _(s):   # good morning to you too
    a=tc(s,'oak_lkm',yaw=-20,emo='grin',look=(-.4,0),z0=1.12,z1=1.24); W0=s.T; st=W0('a04:Statue')-.10; a.do(.02,dur=.2,ease='back',R=(26,18,14,'open',0),hroll=6); a.wob(.15,.65,'hroll',5,4); a.do(st,dur=.18,ease='back',R=(5,-2,40,'point',0),lean=9,emo='laugh',hroll=-6); a.mcap=.9; a.do(st+.45,dur=.2,emo='smug',lean=3); s.sfx(st,'pop',2); s.sfx(.02,'whoosh_soft',0)
@shot('A04b','a04:Still-0.10')
def _(s):   # is the floor hot?
    s.plate('oak_lkm'); W0=s.T; D=s.dur; f=W0('a04:floor')-.10; m=W0('a04:money')-.10; y=you(s,(9.15,1.15,0),yaw=34,emo='dry',look=(.6,0),order=4,pack=1,bndl=.55); a=tessa(s,(10.15,.95,0),yaw=-42,emo='grin',look=(-.6,.1),order=6); a.do(.05,dur=.2,pose='hips'); 
    for i in range(3): a.do(f+.22*i,dur=.10,ease='out',fRu=12,fRf=16,fRp=-10); a.do(f+.11+.22*i,dur=.07,ease='grav',fRu=0,fRf=12,fRp=0); s.sfx(f+.17+.22*i,'thump',-4)
    a.do(f,dur=.2,look=(-.2,-.8),L=(12,-14,26,'open',40)); a.do(m+.1,dur=.2,look=(-.6,0),pose='shrug',emo='laugh'); a.mcap=.85; y.do(f+.1,dur=.2,look=(.5,-.7)); y.do(m+.2,dur=.25,look='cam',emo='bored'); s.cx0=9.7; cm(s,0,9.65,1.0,.92,1.5); cm(s,.02,9.68,1.0,.90,1.72,dur=D,ease='lin')
@shot('A05','a05-0.10')
def _(s):   # she laughs
    a=tc(s,'oak_lkm',yaw=-10,emo='laugh',look=(-.3,.2),z0=1.16,z1=1.30); a.mcap=.0; a.do(-1,dur=.01,teeth=1,mopen=0); a.laugh(0,s.dur+.2,1.7); a.do(.15,dur=.25,R=(-13,3,25,'flat',0),hpitch=-10); a.wob(0,s.dur,'side',4,2.6); a.do(.95,dur=.25,emo='smug',hpitch=4,look=(-.4,-.8),R=(4,-30,10,'relax',0)); s.sfx(.0,'crowd_laugh',-6)
@shot('A05b','a05:hooks-0.12')
def _(s):   # the boot
    s.plate('oak_lkm',blur=8,fg=False); W0=s.T; D=s.dur; h=W0('a05:behind')-.28; y=you(s,px=(1000,1120),ppm=1500,yaw=50,emo='tired',order=4,bndl=.55); a=tessa(s,px=(1900,1130),ppm=1400,yaw=-66,emo='smug',order=6); a.do(-1,dur=.01,fRf=0,fLf=0); a.do(h-.35,dur=.30,ease='smooth',fRu=9,fRf=40,fRp=-12); a.do(h,dur=.22,ease='out',fRf=66,fRu=6,fRp=18); a.do(h+.3,dur=.25,fRf=58,fRu=8); y.do(h+.12,dur=.08,fRf=6,fRp=10); y.do(h+.32,dur=.2,fRf=14,fRu=4)
    s.prop(lambda c,t:PR.burst(c,*bpx(y,'anR',(-4,4,0))(t)[:2],t-h-.14,r=150,n=10,col='ffffff'),'mid'); s.sfx(.05,'shoe_squeak',-2); s.sfx(h,'whoosh_soft',3); s.sfx(h+.14,'thump',2); s.shake(h+.14,7,.2); s.cam(0,.56,.74,1.25); s.cam(.02,.50,.75,1.55,dur=D*.9)
@shot('A05c','a05:shoves-0.14')
def _(s):   # and the shove
    s.plate('oak_lkm'); W0=s.T; D=s.dur; k=W0('a05:shoulder')-.02; h=W0('a05:hard'); y=you(s,(9.45,1.05,0),yaw=30,emo='tired',look=(.5,0),order=5,pack=1,bndl=.55); a=tessa(s,(10.05,.95,0),yaw=-58,emo='smug',look=(-.6,0),order=6); a.do(.02,dur=k-.10,ease='in',R=(10,-8,6,'flat',0),L=(10,-8,6,'flat',0),lean=-8); a.do(k-.06,dur=.08,ease='out',R=(-2,-6,45,'flat',0),L=(2,-8,45,'flat',0),lean=16,emo='grin'); a.do(k+.25,dur=.3,pose='hips',lean=0,emo='smug')
    y.do(k,dur=.12,ease='out',lean=-6,rot=-17,emo='shock',R=(28,14,6,'open',0),L=(30,10,10,'open',0),wind=4,glr=-10); y.do(k+.02,dur=.5,ease='out',at=(8.75,1.05,0)); y.do(k+.35,dur=.25,rot=-9,wind=0); s.prop(lambda c,t:PR.burst(c,*bpx(y,'chest',(12,6,10))(k)[:2],t-k,r=230,n=14,col='ffffff'),'mid')
    s.sfx(k-.1,'whoosh_fast',2); s.sfx(k,'thump',7); s.sfx(k+.05,'doorrattle',-6); s.shake(k,18,.35); cm(s,0,9.6,1.0,.95,1.45); cm(s,k,9.2,1.0,.95,1.65,dur=.2,ease='out'); cm(s,k+.25,9.05,1.0,.92,1.75,dur=D)
def step_(name,start,i,foot,ppm,yaw,z):
    @shot(name,start)
    def _(s):
        s.plate('oak_floor' if 0 else 'oak_lkm',blur=8,fg=False); D=s.dur; k=.10; q='f'+foot; y=you(s,px=(1130+40*i,1110),ppm=ppm,yaw=yaw,bndl=.5-.09*i,order=4); y.do(-1,dur=.01,rot=-6,**{q+'u':22,q+'f':24,q+'p':-16}); y.do(.0,dur=k,ease='grav',**{q+'u':0,q+'f':18,q+'p':0}); y.do(k,dur=.05,squash=.03); y.do(k+.08,dur=.15,squash=0)
        beep(s,y,k,5+i,low=1 if i==2 else 0,R=1.0+.25*i); s.prop(lambda c,t:dust(c,*(lambda b:(b[0],b[1]+20))(bpx(y,'an'+foot,(4,-4,6))(t)),t-k,110+30*i,10,'ffffff'),'mid'); fee(s,y,k+.16,d=.24,w=30,snd=-2,hop=30); s.sfx(k,'thump',4+2*i); s.shake(k,12+8*i,.25); s.cam(0,.5,.74,z); s.cam(k,.5,.75,z+.14,dur=.08,ease='out'); s.cam(k+.1,.5,.75,z+.2,dur=D,ease='lin')
    return _
step_('A06','a06-0.10',0,'R',1500,34,1.25); step_('A06b','a06:Step#2-0.10',1,'L',1650,-24,1.35); step_('A06c','a06:Step#3-0.10',2,'R',1850,30,1.45)
@shot('A07','a07-0.14')
def _(s):   # only in your head
    y=yc(s,'oak_lkm',yaw=6,emo='hurt',look=(.2,0),z0=1.12,z1=1.24); W0=s.T; b=[W0('a07:sharp')-.05+.36*i for i in range(3)]; y.do(-1,dur=.01,rot=0)
    def f(c,t):
        x,yy,p=bpx(y,'head',(0,2,0))(t)
        for k in b:
            for j in range(3):
                u=(t-k-.07*j)/.55
                if 0<u<1: c.drawOval(sk.Rect.MakeLTRB(x-p*(.26+.42*u),yy-p*(.26+.38*u),x+p*(.26+.42*u),yy+p*(.26+.38*u)),stroke('ff5a6e',(16-4*j)*(1-u)+2,.95*(1-u)))
    s.prop(f,'back')
    for i,k in enumerate(b): y.do(k,dur=.06,lid=.95,hroll=9*(-1)**i,sh=7,smile=-.7,teeth=1); y.do(k+.14,dur=.14,lid=.2,hroll=0,sh=3,teeth=0); s.sfx(k,'beep_low',6); s.shake(k,8,.16)
    y.do(W0('a07:inside')-.1,dur=.2,R=(15,19,0,'flat',0),L=(15,19,0,'flat',0),emo='hurt',lid=.8); vign(s,.5,'3a0830')
@shot('A08','a08-0.10')
def _(s):   # three dollars, half a second
    s.plate('oak_lkm',blur=6,fg=False); W0=s.T; D=s.dur; g=W0('a08:gone')-.05; Z=[]
    def f(c,t):
        for i in range(3):
            x0=520+440*i; k=g+.13*i; e=back(clamp((t-.03-.05*i)/.22)); u=clamp((t-k)/.30); 
            if e<=0 or u>=1: continue
            v=u*u; x=lerp(x0,960,v); y=lerp(300+18*math.sin(t*3+i),860,v)-150*math.sin(math.pi*u); bigbill(c,x,y,400*e*(1-.86*v),1,(-8,3,9)[i]+260*v,bend=.25*math.sin(t*3+i))
    s.prop(lambda c,t:(c.save(),c.translate(960,900),counter(c,.985-.03*sum(clamp((t-g-.13*i-.30)/.05) for i in range(3)),t,max([0]+[1-abs(t-g-.13*i-.33)/.12 for i in range(3)]),.86,hot='ffb52e'),c.restore()),'screen'); s.prop(f,'screen')
    for i in range(3): s.sfx(.03+.05*i,'pop',-3); s.sfx(g+.13*i,'whoosh_fast',-3); s.sfx(g+.13*i+.30,'coin_ding',3); s.sfx(g+.13*i+.30,'beep',2); s.shake(g+.13*i+.30,9,.14)
    s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.12,dur=D,ease='lin')
