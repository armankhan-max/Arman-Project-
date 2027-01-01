import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
DP=(.40,-1.7,0); YP=(-.48,-1.9,0)
def confit(s,a,t0=-9,n=9,seed=3,tw=99.):
    """bits of confetti stuck on dad's sweater and hair; they come off one after the other from tw on"""
    q=random.Random(seed); L=[(q.uniform(-13,13),q.uniform(-14,12),q.choice(['ffd23f','5ad0ff','ff6b8f','7fe08a','ffffff']),q.uniform(0,90),i) for i in range(n)]
    def f(c,t):
        z=s.ppm(*a.pos.at(t))*a.look.h/100; p=a.bone('chest',t,(0,0,20))
        for X,Y,cl,r,i in L:
            Y=Y+17
            k=tw+.16*i; u=max(0,t-k); 
            if u>1.2: continue
            c.save(); c.translate(p[1]+(X-30*u)*z,p[2]+(Y+10*u+90*u*u)*z); c.rotate(r+500*u); c.scale(z,z); c.drawRect(sk.Rect.MakeXYWH(-3.4,-2,6.8,4),stroke(INK,1.8)); c.drawRect(sk.Rect.MakeXYWH(-3.4,-2,6.8,4),fill(cl)); c.restore()
    s.prop(f,'front')
@shot('E01','e01-0.14')
def _(s):   # you walk away from the crowd
    s.plate('bwlk_rev'); D=s.dur; y=s.actor('tum',(.5,-1.9,0),yaw=-10,emo='warm',order=5); mob(s,(-6,6,-4.8,-3.1),30,0,('happy','grin','laugh'),('cheer','upR','cheer'),7,.12,'back',phones=.2); y.walk(-.2,D+.4,(-.9,.35,0)); confetti(s,-.5,960,120,60,9); s.sfx(0,'footsteps_walk',-5); s.sfx(0,'crowd_cheer',-15); x=s.project(.1,-1.0,1.25); s.cam(0,x[0],x[1],1.2); s.cam(0,x[0]+60,x[1],1.45,dur=D)
@shot('E02','e01:find-0.12')
def _(s):   # behind the stage: dad, wiping confetti off his jacket
    s.plate('bkst_wide'); D=s.dur; W0=s.T; d=s.actor('dad',DP,yaw=14,emo='warm',order=3); k=W0('e01:wiping')-.3; d.do(-1,dur=.01,hpitch=12,look=(0,-.5)); [d.touch(k,'R',lambda t:d.bone('chest',t,(5,4+8*math.sin((t-k)*9),20)),.25,'flat')]; confit(s,d,tw=k+.2); y=s.actor('tum',(-3.6,-2.1,0),yaw=70,emo='warm',order=2); y.walk(-.2,D-.5,(-1.0,-1.95,0)); s.sfx(0,'footsteps_walk',-8); [s.sfx(k+.35*i,'sigh_cloth',-5) for i in range(4)]; s.sfx(0,'crowd_cheer',-20); x=s.project(-.1,-1.8,1.1); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1],1.5,dur=D)
@shot('E03','e02-0.12')
def _(s):   # and ask quietly
    s.plate('bkst_two'); D=s.dur; y=s.actor('tum',YP,yaw=34,emo='warm',order=2); d=s.actor('dad',DP,yaw=-10,emo='warm',order=3); d.do(.1,dur=.35,yaw=-34,look=(-.5,-.2)); d.do(-1,dur=.01,look=(0,-.5),hpitch=10); d.do(.15,dur=.3,hpitch=4); y.do(-1,dur=.01,pose='clasp',look=(.4,.3)); confit(s,d,n=3,seed=5); x=s.project(-.05,-1.8,1.25); s.cam(0,x[0],x[1],1.2); s.cam(0,x[0]-40,x[1],1.35,dur=D)
@shot('E04','e03-0.14')
def _(s):   # dad... why did you always come check on me
    s.plate('bkst_two',blur=3); D=s.dur; W0=s.T; y=s.actor('tum',YP,yaw=26,emo='warm',order=2,speaker='TUM'); y.do(-1,dur=.01,pose='clasp',look=(.5,.3),gloss=.6,hpitch=-3); y.do(W0('e03:why')-.1,dur=.3,hroll=-6,browa=7); y.do(W0('e03:midnight')-.1,dur=.3,hroll=4,look=(.3,.1)); y.blinks=[]; hcam(s,y,1.35,1.75,dy=(50,25)) 
@shot('E05','e03:midnight-0.12')
def _(s):   # ...at midnight on my birthday?  he listens with his back half turned
    s.plate('bkst_two'); D=s.dur; W0=s.T; y=s.actor('tum',YP,yaw=36,emo='warm',order=2,speaker='TUM'); d=s.actor('dad',DP,yaw=-30,emo='warm',order=3); d.do(-1,dur=.01,look=(-.4,-.3),hpitch=6,R=(4,-10,26,'flat',0)); y.do(-1,dur=.01,pose='clasp',look=(.5,.3),hpitch=-3); confit(s,d,n=3,seed=5); x=s.project(-.02,-1.8,1.25); s.cam(0,x[0],x[1],1.3); s.cam(0,x[0]+30,x[1],1.5,dur=D)
@shot('E06','e04-0.14')
def _(s):   # he freezes for a second... smiles softly
    s.plate('bkst_cu',blur=2); D=s.dur; W0=s.T; d=s.actor('dad',DP,yaw=-22,emo='warm',order=3); k=W0('e04:freezes')-.1; m=W0('e04:smiles')-.15; d.do(-1,dur=.01,look=(-.3,-.3),hpitch=6,R=(6,-6,26,'flat',0)); d.do(k,dur=.1,emo='wow',eye=1.1,look=(-.2,0),hpitch=0,mopen=.1); d.blinks=[]; d.do(m,dur=.5,emo='happy',smile=.9,gloss=.8,look=(-.5,-.15),hroll=5,mopen=0,eye=1.,pose='rest'); hcam(s,d,1.05,1.4,dy=(60,35))
@shot('E07','e04:puts-0.14')
def _(s):   # and puts a hand on your shoulder
    s.plate('bkst_two'); D=s.dur; W0=s.T; k=W0('e04:hand')-.05; y=s.actor('tum',YP,yaw=32,emo='warm',order=2); d=s.actor('dad',(.30,-1.72,0),yaw=-38,emo='happy',order=3); y.do(-1,dur=.01,pose='clasp',look=(.5,.3)); d.do(-1,dur=.01,look=(-.5,-.2)); d.touch(k-.3,'R',lambda t:y.bone('shL',t,(0,3,8)),.35,'flat'); y.do(k+.1,dur=.3,emo='happy',gloss=.7,sh=-2); s.sfx(k,'sigh_cloth',-5); x=s.project(-.08,-1.8,1.25); s.cam(0,x[0],x[1],1.3); s.cam(0,x[0],x[1],1.55,dur=D)
@shot('E08','e05-0.14')
def _(s):   # because you grew up so fast
    s.plate('bkst_cu',blur=3); D=s.dur; W0=s.T; d=s.actor('dad',(.30,-1.72,0),yaw=-24,emo='happy',order=3,speaker='DAD'); d.do(-1,dur=.01,gloss=.9,look=(-.5,-.1),R=(20,0,30,'flat',0)); d.do(W0('e05:fast')-.15,dur=.4,emo='warm',tear=.35,hroll=6); hcam(s,d,1.3,1.5,dy=(45,30))
@shot('E09','e06-0.12')
def _(s):   # i just wanted to make sure i didn't miss it
    s.plate('bkst_two',blur=3); D=s.dur; W0=s.T; y=s.actor('tum',YP,yaw=24,emo='warm',order=2); y.blinks=[]; y.do(-1,dur=.01,pose='clasp',gloss=.9,look=(.5,.3)); y.do(W0('e06:miss')-.2,dur=.5,tear=.6,emo='happy',smile=.8,hroll=-5); d=s.actor('dad',(.30,-1.72,0),yaw=-38,emo='happy',order=3); d.touch(-1,'R',lambda t:y.bone('shL',t,(0,3,8)),.01,'flat'); x=y.bone('head',0)[1:3]; s.cam(0,x[0]+70,x[1]+50,1.6); s.cam(0,x[0]+50,x[1]+40,1.9,dur=D)
@shot('E10','e06:in-0.14')
def _(s):   # ...in the blink of an eye: both blink together and hug
    s.plate('bkst_two'); D=s.dur; W0=s.T; b=W0('e06:blink')-.02; h=W0('e06:eye')+.05; y=s.actor('tum',YP,yaw=34,emo='happy',order=2); d=s.actor('dad',(.30,-1.72,0),yaw=-38,emo='happy',order=3); y.blinks=[]; d.blinks=[]; y.do(-1,dur=.01,pose='clasp',gloss=.8,tear=.4); d.touch(-1,'R',lambda t:y.bone('shL',t,(0,3,8)),.01,'flat'); [a.blink(b,'RL',.12,.10,.16) for a in(y,d)]; y.walk(h,h+.35,(-.12,-1.86,0)); y.do(h,dur=.35,yaw=62,emo='laugh',hpitch=4); d.do(h,dur=.35,emo='laugh',L=(4,-4,36,'flat',0)); s.sfx(b,'pop',-10); s.sfx(h+.3,'sigh_cloth',-3); x=s.project(-.05,-1.8,1.25); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1]+10,1.25,dur=D)
