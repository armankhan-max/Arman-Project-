import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def sunglow(s,a=.3,x=.15,y=.05): s.prop(lambda c,t:shine(c,PW*x,PH*y,PW*.75,a,(255,222,150)),'front')
DO=(.02,-.34,.61); ME=(0,-1.35,.61)
@shot('F05','f04-0.12')
def _(s):   # no phone in your pocket, no camera
    y=you(s,'porc_rev',2); D=s.dur; W0=s.T; a=W0('f04:phone')-.1; b=W0('f04:camera')-.1; x=s.project(0,-1.35,1.45); y.do(a,dur=.25,hroll=-6,look=(-.4,-.3)); y.do(b,dur=.25,hroll=6,look=(.4,-.1)); nobub(s,lambda t:(400,420),icphone,a,z=1.5); nobub(s,lambda t:(1520,420),iccam,b,z=1.5); [s.sfx(q,'pop',-5) for q in(a,b)]; [s.sfx(q+.2,'thump',-10) for q in(a,b)]; sunglow(s,.3,.15,.1); s.cam(0,x[0],x[1]-10,1.12)
@shot('F06','f04:just-0.14')
def _(s):   # just holding two cups of hot coffee
    y=you(s,'porc_rev',6); D=s.dur; W0=s.T; k=W0('f04:two')-.15; [y.do(k,dur=.3,ease='back',**{h:(10,2,32,'grip',0) for h in('R','L')})]; y.do(k,dur=.3,smile=1,hroll=4); s.sfx(k,'pop',-12); sunglow(s,.3,.15,.1); x=y.bone('chest',0,(0,8,10))[1:3]; s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1]+10,1.85,dur=D)
@shot('F07','f05-0.14')
def _(s):   # hey, dad.  you smile
    y=you(s,'porc_revc',2); D=s.dur; W0=s.T; y.do(-1,dur=.01,hroll=-4,gloss=.4); y.do(W0('f06')-.1,dur=.35,emo='happy',smile=1,hroll=5,lid=.1); sunglow(s,.3,.15,.1); hcam(s,y,1.05,1.3,dy=(40,25))
@shot('F08','f07-0.14')
def _(s):   # up for a staring contest?
    y=you(s,'porc_revc',2); D=s.dur; W0=s.T; k=W0('f07:staring')-.1; y.do(k,dur=.16,eye=1.35,lid=0,browh=8,lean=10); y.do(k+.7,dur=.25,emo='smug',eye=1.1,hroll=6); s.sfx(k,'pop',-8); sunglow(s,.3,.15,.1); hcam(s,y,1.25,1.5,dy=(30,15))
