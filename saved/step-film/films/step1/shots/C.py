import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import sock,mplate

@shot('C01','c01-0.12')
def _(s):   # from her chair: mom crosses the kitchen, the eyes go with her
    s.plate('kitchen_am'); s.light(tint=(1.03,1.0,.97),shade=(.84,.77,.84)); D=s.dur; m=s.actor('mom',(-1.55,.85,0),yaw=78,emo='happy',speaker='MOM',order=9); m.layer=1; m.do(-1,dur=.01,R=(8,-10,30,'grip',0)); m.hold(-1,'R',PR.cup); m.walk(-.35,D+.4,(1.45,.85,0),swing=.5); m.do(.5,dur=.3,hyaw=-20,smile=1)
    s.sfx(0,'footsteps_walk',1); s.sfx(0,'soup_spoon',-10); track(s,m,z=.98,zm=1.42,zm1=1.50,lag=.16); s.dolly(0,-.22,-.10,0); s.dolly(0,.22,-.10,.05,dur=D,ease='lin'); bob(s,.25,.25)
@shot('C01b','c01:without-0.12')
def _(s):   # she herself has not moved: 240 left
    s.plate('kitchen_am'); s.light(tint=(1.03,1.0,.97),shade=(.84,.77,.84)); D=s.dur; y=sock(you(s,(-1.10,1.75,0),sit=.45,yaw=36,emo='bored',look=(.8,.05),order=3)); y.do(-1,dur=.01,pose='chin',bndn=240); m=s.actor('mom',(1.7,.80,0),yaw=-78,emo='happy',speaker='MOM',order=9); m.layer=1; m.walk(-.4,D+.5,(-1.1,.80,0),swing=.5); y.do(.1,dur=D*.7,look=(-.2,.05)); y.do(.1,dur=D*.7,hyaw=-14); y.do(D*.72,dur=.2,emo='dry')
    s.sfx(0,'footsteps_walk',1); cm(s,0,-.55,1.7,.92,1.55); cm(s,.02,-.85,1.7,.90,1.82,dur=D); s.dolly(0,.20,.05,0); s.dolly(0,-.10,0,.10,dur=D)
@shot('C02','c02-0.12')
def _(s):   # the foot of the stairs, they fly past her
    old(s,'C','C02',((.25,-.25,-.1),(-.15,-.1,.35))); bob(s,.3,.3)
@shot('C02b','c02:time-0.10')
def _(s): old(s,'C','C02b',((-.25,0,0),(.15,0,.15)),240)
@shot('C03','c03-0.10')
def _(s):   # best friend on the phone: to and fro in front of her eyes
    s.plate('oak_midc'); D=s.dur; z=zoe(s,(-.9,.75,0),yaw=78,pose='call',emo='grin'); z.hold(-1,'R',phonep(1.0)); x=-.9; t=-.3; d=1
    while t<D+.2: z.walk(t,t+.95,(x+d*1.75,.75+.28*d,0),swing=.4); x+=d*1.75; d=-d; t+=1.0
    z.wob(0,D,'mopen',.45,3.1); z.mcap=.8; s.sfx(0,'footsteps_walk',3); track(s,z,z=.98,zm=1.55,zm1=1.66,lag=.18); s.dolly(0,-.15,.05,0); s.dolly(0,.2,.05,.1,dur=D); bob(s,.3,.3)
@shot('C03b','c03:gossips-0.10')
def _(s):   # round and round her
    old(s,'C','C03',((.35,0,-.1),(-.30,.05,.15)),240); noprop(s,-1)
@shot('C04','c04-0.10')
def _(s): old(s,'C','C04',None,240)
@shot('C05','c05-0.12')
def _(s): old(s,'C','C05',((-.3,0,0),(.15,0,.12)),240); noprop(s,-1)
@shot('C05b','c05:Zero-0.12')
def _(s):   # zero: she shrugs, she has never thought about it
    s.plate('oak_cu'); W0=s.T; D=s.dur; c1=W0('c05:Not')-.05; k=W0('c05:cent'); z=zoe(s,px=(1180,1960),ppm=990,yaw=-10,emo='smug',look=(0,0)); z.do(-1,dur=.01,R=(16,-20,20,'relax',0)); z.do(.02,dur=.16,hyaw=-20,emo='closed'); z.do(.24,dur=.16,hyaw=18); z.do(.46,dur=.2,hyaw=0,emo='happy'); z.do(c1,dur=.2,R=(15,-2,26,'open',-50),L=(15,-2,26,'open',-50),sh=7,hroll=8); z.do(k+.15,dur=.3,sh=0,hroll=0,pose='rest',emo='grin',look=(.5,0))
    s.sfx(c1,'sigh_cloth',0); s.cam(0,.50,.46,1.12); s.cam(.02,.51,.46,1.30,dur=D,ease='lin'); s.dolly(0,.10,0,0); s.dolly(0,-.08,0,.05,dur=D)
@shot('C06','c06-0.10')
def _(s):   # nineteen; the whole school moves behind her
    s.plate('oak_midc',blur=7); D=s.dur; y=s.actor('tum',px=(1152,1900),ppm=900,yaw=-6,emo='gentle',look=(-.3,-.1),order=9,pack=1,gl=1); W0=s.T; y.do(W0('c06:years')-.05,dur=.25,emo='tired',look='cam'); walkers(s,((-2.6,1.1,1,34),(-1.2,.95,1,52),(2.9,1.05,-1,21),(1.6,1.2,-1,63)),D,sp=1.5); [setattr(a,'order',1) for a in s.actors[1:]]; [setattr(a,'blur',5) for a in s.actors[1:]]
    s.sfx(0,'crowd_murmur',-5); s.sfx(0,'footsteps_walk',-3); s.cam(0,.5,.47,1.08); s.cam(.02,.5,.47,1.24,dur=D); s.dolly(0,-.12,0,0); s.dolly(0,.12,0,0,dur=D)
@shot('C07','c07-0.10')
def _(s):   # the other side of the corridor is four metres away; everyone just crosses
    s.plate('oak_midc'); W0=s.T; D=s.dur; o=W0('c07:only')-.1; y=you(s,(-1.35,.55,0),yaw=70,emo='worried',look=(.8,0),order=9,pack=1); y.do(-1,dur=.01,bndn=240); walkers(s,((-3.0,.95,1,34),(-2.2,1.2,1,52),(3.0,1.0,-1,21),(3.9,1.2,-1,14)),D,sp=1.55); [setattr(a,'order',3) for i,a in enumerate(s.actors[1:])]; y.do(o,dur=.3,look=(.5,-.7)); y.do(o+.8,dur=.25,look=(.9,0),emo='determined')
    s.sfx(0,'crowd_murmur',-4); s.sfx(0,'footsteps_walk',-1); cm(s,0,.2,.7,.85,1.20); cm(s,.02,-1.0,.6,.90,1.72,dur=D); s.dolly(0,.35,0,-.1); s.dolly(0,-.25,0,.2,dur=D)
@shot('C07b','c07:paying-0.10')
def _(s):   # rent, step by step
    D=s.dur; g=Gait(.44); g.walk(.02,D+.3,5,'R'); ks=[k for k in g.land if k<D]; povfeet(s,'oak',(-1.35,.35),g,steps(240,ks),ang=90,flashk=ks,zoom=lambda t:1+.08*t/D); feesnd(s,ks,1); s.sfx(0,'crowd_murmur',-8)
