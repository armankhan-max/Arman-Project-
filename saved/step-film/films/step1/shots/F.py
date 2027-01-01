import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import sock,mplate

def hallp(s,**k): s.plate('bathm_hall',**k); s.light(tint=(1.03,1.0,.97)); return s
@shot('F01','f01-0.10')
def _(s):   # at the front door, sneakers on, the number lights up
    hallp(s); D=s.dur; W0=s.T; y=you(s,(-3.05,-2.75,0),yaw=30,emo='worried',look=(.0,-.8),order=5,pack=1); y.do(-1,dur=.01,bndn=240,lean=20,crouch=.28,hpitch=12,pose='knees'); y.do(.55,dur=.35,lean=10,crouch=.12); beep(s,y,.30,3,R=.7); y.do(.85,dur=.25,emo='sad'); s.sfx(0,'birds_day',-7); s.sfx(.1,'sigh_cloth',-2)
    a=s.project(-3.05,-2.75,.95); b=s.project(-3.05,-2.75,.60); s.cam(0,a[0],a[1],1.75); s.cam(0,b[0],b[1],2.45,dur=D); s.dolly(0,.10,.1,0); s.dolly(0,0,0,.35,dur=D)
@shot('F01b','f01:exactly-0.12')
def _(s):   # 240
    W0=s.T; cnum(s,'bathm_hall',lambda t:240,z0=.94,z1=1.18,rot=-2); k=W0('f01:left'); s.sfx(.05,'beep',3); s.sfx(W0('f01:forty'),'beep',0); s.sfx(k,'heartbeat',5)
@shot('F02','f02-0.10')
def _(s):   # the door opens: that is the whole distance she owns
    s.plate('dawn_out'); D=s.dur; W0=s.T; leaves(s,6,5); u=lambda t:smooth(t/.55)
    def door(c,t):
        v=u(t)
        if v>.995: return
        x=lerp(1990,-60,v); h=420*math.sin(math.pi*min(1,v*.9)); A=lambda a,b:(lerp(-80,x,a),lerp(lerp(-60,1140,b),lerp(-60-h,1140+h,b),a)); q=poly([A(0,0),A(1,0),A(1,1),A(0,1)]); c.drawPath(q,fill(mix('e8623f','a83a2c',.5*math.sin(math.pi*v)))); c.drawPath(q,stroke(INK,14))
        for a0,a1 in((.10,.46),(.54,.90)):
            for b0,b1 in((.08,.44),(.54,.94)): r=poly([A(a0,b0),A(a1,b0),A(a1,b1),A(a0,b1)]); c.drawPath(r,fill('f07a52',.55)); c.drawPath(r,stroke(INK,5,.6))
        kx,ky=A(.95,.52); c.drawCircle(kx,ky,34,stroke(INK,10)); c.drawCircle(kx,ky,34,fill('ffd25a')); c.drawRect(SCREEN,fill('fff6dc',.35*math.sin(math.pi*v)))
    s.prop(door,'screen'); s.sfx(0,'doors_swing',3); s.sfx(.3,'birds_day',-2); s.cam(0,.5,.50,1.12); s.cam(.02,.5,.48,1.22,dur=D); s.dolly(0,0,0,-.2); s.dolly(0,0,0,.45,dur=D); bob(s,1.1,.5)
@shot('F02b','f02:Two-0.10')
def _(s):   # the first steps of 240
    D=s.dur; g=Gait(.46); g.walk(-.15,D+.3,7,'L'); ks=[k for k in g.land if 0<k<D]; povfeet(s,'dawn',(-5.6,2.1),g,steps(240,ks),ang=90,flashk=ks); feesnd(s,ks,0); s.sfx(0,'birds_day',-5)
@shot('F03','f03-0.10')
def _(s):   # to school
    s.plate('front_wide'); D=s.dur; y=you(s,(-1.6,.0,0),yaw=78,emo='determined',look=(.5,0),order=5,pack=1); y.walk(-.3,D+.3,(.3,.0,0),swing=.6); ks=[.12+.36*i for i in range(3)]; ydo(y,steps(146,ks)); feesnd(s,ks,0); walkers(s,((-3.2,1.6,1,34),(2.9,1.9,-1,52),(-.6,2.2,1,21)),D,sp=1.1); [setattr(a,'order',1) for a in s.actors[1:]]; s.cx0=0; leaves(s,6,6); s.sfx(0,'birds_day',-8); track(s,y,z=.85,zm=1.6,zm1=1.75,lag=.1); s.dolly(0,-.4,0,0); s.dolly(0,.3,0,.15,dur=D,ease='lin')
@shot('F03b','f03:get#2-0.10')
def _(s):   # the same pavement in the evening, the other way
    s.plate('dawn_wide',grade=dict(tint=(1.12,.86,.72),sat=1.05)); s.light(tint=(1.06,.90,.84)); D=s.dur; y=you(s,(-1.9,2.2,0),yaw=-78,emo='tired',look=(.4,-.4),order=5,pack=1); y.do(-1,dur=.01,lean=8); y.walk(-.3,D+.3,(-3.2,2.2,0),swing=.4); ks=[.12+.36*i for i in range(3)]; ydo(y,steps(44,ks)); feesnd(s,ks,-1); s.sfx(0,'cicadas_evening',-5); track(s,y,z=.85,zm=1.6,zm1=1.75); s.dolly(0,.3,0,0); s.dolly(0,-.2,0,.1,dur=D,ease='lin')
@shot('F04','f04-0.10')
def _(s):   # Lily, coughing, from beside her bed
    s.flip=1; s.plate('morn_front',grade=dict(tint=(1.06,.95,1.0))); s.light(tint=(1.02,.97,.98)); D=s.dur; W0=s.T; c1=.45; c2=1.35; l=lily(s,(-1.5,2.55,.02),yaw=-4,emo='tired',look=(.1,-.1),order=1,shadow=0,legs=0); l.clipdn=-43; l.do(-1,dur=.01,pose='lap',hroll=6,blush=1); l.mcap=.7
    for k in(c1,c1+.27,c2,c2+.27): l.do(k,dur=.07,ease='out',lean=5,hpitch=10,emo='closed',mopen=.5,R=(-9,8,26,'fist',0)); l.do(k+.10,dur=.14,lean=0,hpitch=0,mopen=0); s.sfx(k,'breath',1); s.sfx(k,'thump',-9)
    l.do(c1+.6,dur=.25,emo='tired',look=(.1,-.1)); l.do(c2+.55,dur=.3,emo='gentle',look='cam',R=(-5,-38,24,'relax',0),hroll=-4); a=s.project(-1.5,2.62,.95); s.cam(0,a[0],a[1],1.45); s.cam(0,a[0],a[1],1.95,dur=D); s.dolly(0,.2,.08,-.1); s.dolly(0,0,0,0,dur=D); s.sfx(0,'clock_ticks',-3)
@shot('F04b',"f04:Lily's-0.02")
def _(s): old(s,'F','F04b'); s.plate('morn_front',blur=10,grade=dict(tint=(1.06,.95,1.0)))
@shot('F05','f05-0.05')
def _(s):   # the pharmacy, across the pavement: how far it is
    s.plate('pharm_ext',grade=dict(tint=(1.08,1.0,.90))); D=s.dur; y=you(s,(-.15,.9,0),yaw=172,emo='worried',order=9,pack=1); y.do(-1,dur=.01,bndn=240); y.do(.5,dur=.4,hyaw=16,hpitch=-6); s.sfx(0,'shop_bell',-1); cm(s,0,0,2.4,1.55,1.30); cm(s,.02,0,2.4,1.45,1.60,dur=D); s.dolly(0,.25,.05,-.1); s.dolly(0,-.05,0,.3,dur=D)
@shot('F06','f06-0.10')
def _(s):   # into the hallway, in her eyes
    old(s,'F','F06'); s.actors=[a for a in s.actors if a.name!='tum']; noprop_all(s); D=s.dur; s.dolly(0,0,0,-.1); s.dolly(0,0,0,.9,dur=D,ease='lin'); bob(s,2.0,1.)
def noprop_all(s): s.props=[p for p in s.props if 0]
@shot('F07','f07-0.10')
def _(s): old(s,'F','F07',((-.3,0,-.05),(.1,0,.2)),200)
@shot('F07b','f07:waiting-0.05')
def _(s): old(s,'F','F07b',((-.08,0,0),(.05,0,.06)))
