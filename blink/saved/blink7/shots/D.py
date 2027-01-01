import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def me(s,ye='wow',plate='bwlk_rcu',blur=1,**k): s.plate(plate,blur=blur); return youch(s,ye,**k)
def nightbed(s,plate='morn_side',age='tum',lid=None,rot=-84,**k):
    """asleep at midnight, dad on the edge of the bed"""
    y=sleepy(s,plate,rot=rot,yaw=34,**k); return y
@shot('D01','d01-0.12')
def _(s):   # your dad stares up at the screen, blinking back tears
    s.plate('bwlk_cu',blur=2); D=s.dur; W0=s.T; fcrowd(s,50,('wow','happy'),('rest','clasp'),0,box=(-5,5,5.4,13),cl=0); d=s.actor('dad',(0,4.9,0),emo='wow',order=3); k=W0('d01:blinking')-.1; d.do(-1,dur=.01,pose='clasp',look=(.1,.8),hpitch=-10,gloss=.9,mopen=.15); d.do(k-.1,dur=.35,emo='warm',tear=.6,look=(0,.5),hpitch=-6,mopen=0); [d.blink(k+.26*i,'RL',.07,.05,.09) for i in range(4)]; d.do(W0('d01:whispers')-.35,dur=.4,emo='warm',look=(.5,.1),hpitch=4,yaw=10,tear=.8); s.sfx(0,'crowd_murmur',-13); s.sfx(W0('d01:tears'),'gulp',-5); hcam(s,d,1.1,1.55,dy=(60,30))
@shot('D02','d02-0.14')
def _(s):   # if i'd known...
    s.plate('bwlk_cu',blur=4); D=s.dur; W0=s.T; d=s.actor('dad',(0,4.9,0),yaw=10,emo='warm',order=3); d.do(-1,dur=.01,pose='clasp',gloss=.9,tear=.7,look=(.4,0),hpitch=4); d.do(W0('d02:never')-.1,dur=.3,hroll=-6,hyaw=-8,look=(-.2,-.2)); d.do(W0('d02:taught'),dur=.3,hyaw=0,look=(.3,.1)); hcam(s,d,1.6,1.75,dy=(28,20))
@shot('D03','d02:staring-0.15')
def _(s):   # ...those staring contests
    s.plate('kit_dwide'); D=s.dur; W0=s.T; y=s.actor('tum8',KL,yaw=-40,emo='determined',sit=.66,order=3); d=s.actor('dadyg',KR,yaw=40,emo='determined',sit=.42,order=2); [a.do(-1,dur=.01,eye=1.25,lean=8) for a in(y,d)]; y.blinks=[]; d.blinks=[]; d.do(.7,dur=.2,emo='laugh'); y.do(.8,dur=.2,emo='laugh',pose='cheer',lean=0); rewfull(s,False); s.sfx(0,'whoosh_soft',-6); s.sfx(.75,'crowd_laugh',-17); x=((s.project(*KL[:2],1.15)[0]+s.project(*KR[:2],1.15)[0])/2,s.project(*KL[:2],1.1)[1]); s.cam(0,x[0],x[1],1.3); s.cam(0,x[0],x[1],1.5,dur=D)
KL=(.42,1.35,0); KR=(-.42,1.35,0)
@shot('D04','d03-0.12')
def _(s):   # wait... hold on
    y=me(s,'warm',blur=2); D=s.dur; W0=s.T; k=W0('d03:hold')-.1; y.do(-1,dur=.01,emo='happy',look=(.5,0),hyaw=8); y.do(.03,dur=.25,emo='curious',hyaw=0,look=(0,.5)); y.do(k,dur=.2,emo='suspicious' if 0 else 'curious',lean=10,lid=.25,browa=5,hpitch=-4,look=(0,.6)); s.sfx(k,'pop',-8); hcam(s,y,1.2,1.6,dy=(35,15))
@shot('D05','d04-0.12')
def _(s):   # the timeline of your life
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; g=lambda t:smooth(t/1.5)*.999+.001; bws(s,lambda c,t:timel(c,t,grow=g(t))); crowdback(s,n=7,y=1480,ppm=430,seed=12,phones=0,layer='screen',hop=0,t0=-2,pose='rest',emo='wow'); s.sfx(0,'whoosh_soft',-7); [s.sfx(.1+1.3*i/18,'pop',-17) for i in range(19)]; s.cam(0,.5,.43,1.3); s.cam(0,.5,.40,1.7,dur=D)
@shot('D06','d04:something-0.10')
def _(s):   # something catches your eye
    y=me(s,'curious',blur=3); D=s.dur; W0=s.T; k=W0('d04:catches')-.05; y.do(-1,dur=.01,look=(-.5,.6),hpitch=-5,lid=.2); y.do(k,dur=.12,emo='curious',eye=1.25,lid=0,browh=8,look=(.5,.6),hyaw=6,mopen=.12); s.sfx(k,'elevator_ding',-10); hcam(s,y,1.5,1.9,dy=(20,5))
@shot('D07','d05-0.12')
def _(s):   # every single year, a tiny spike at midnight on your birthday
    s.plate('bwlk_scr',blur=20,fg=False); D=s.dur; W0=s.T; a=W0('d05:tiny')-.1; h=lambda t:smooth((t-a)/.35); cl=W0('d05:midnight')-.1
    s.prop(lambda c,t:tlfull(c,t,h(t),cl),'back'); [s.sfx(a+.03*i,'coin_ding',-16) for i in range(8)]; s.sfx(cl,'clock_ticks',-3); s.sfx(cl+.75,'elevator_ding',-8); b=W0('d05:hundreds')-.1; s.cam(0,.5,.5,1.); s.cam(0,.5,.5,1.05,dur=b); s.cam(b,.50,.68,2.6,dur=.7); s.cam(b+.7,.53,.68,2.8,dur=max(.3,D-b-.7))
@shot('D08','d06-0.12')
def _(s):   # even when you were fast asleep
    y=sleepy(s,'morn_night'); D=s.dur; dark(s,.62); hd=lambda t:y.bone('head',t,(10,30,10))[1:3]; zzz(s,hd,0,'front',3,'cfd8ff'); s.sfx(.1,'breath',-4); s.sfx(0,'cicadas_evening',-12); a=y.bone('head',0,(0,-3,16))[1:]; s.cam(0,a[0]+120,a[1],1.05); s.cam(0,a[0]+70,a[1],1.35,dur=D)
def edge(s,d): return d
def bedside(s,plate,age='tum',dad='dad',dk=.70,at=(-.72,2.02,0),yaw=-48,**k):
    """midnight: she sleeps, he sits on the edge of her bed"""
    s.plate(plate); y=abedx(s,age,**k); d=s.actor(dad,at,yaw=yaw,emo='warm',sit=.55,order=3,fwd=34); d.do(-1,dur=.01,pose='lap',hpitch=12,look=(-.5,-.5)); dark(s,dk); s.sfx(0,'cicadas_evening',-13); return y,d
@shot('D09','d07-0.12')
def _(s):   # you zoom in on the memory log
    y,d=bedside(s,'morn_side'); D=s.dur; k=.45; X,Y=.5*PW,.69*PH; im=[None]
    def f(c,t):
        u=smooth((t-k)/.95); 
        if u>=1: return
        w,h=lerp(26,PW*1.5,u),lerp(40,PH*1.5,u); cx,cy=lerp(X,PW/2,u),lerp(Y,PH/2,u); p=sk.Path(); p.addRoundRect(sk.Rect.MakeXYWH(cx-w/2,cy-h/2,w,h),30*min(1,w/300),30*min(1,w/300)); c.save(); c.clipPath(p,sk.ClipOp.kDifference,True); z=1+1.6*u; c.translate(X,Y); c.scale(z,z); c.translate(-X,-Y); tlfull(c,t,1.); c.restore(); c.drawPath(p,stroke('ffd23f',14)); c.drawPath(p,fill('ffffff',.35*(1-u)))
    s.prop(f,'front'); s.sfx(k-.1,'whoosh_fast',-6); s.sfx(k,'pop',-6); s.cam(0,.5,.5,1.)
@shot('D10','d08-0.12')
def _(s):   # your dad, sitting quietly at the edge of your bed in the dark
    y,d=bedside(s,'morn_side'); D=s.dur; d.wob(0,D,'bob' if 0 else 'hpitch',1.2,.35); d.do(1.2,dur=.6,hroll=-5,smile=1); s.sfx(.2,'breath',-7); x=s.project(-1.15,2.3,1.0); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1],1.55,dur=D)
@shot('D11','d09-0.12')
def _(s):   # softly brushing hair off your forehead (you are eight)
    y,d=bedside(s,'morn_side','tum8','dadyg',at=(-.86,2.02,0),yaw=-50,C=(-1.52,2.62,.62)); D=s.dur; W0=s.T; k=W0('d09:brushing')-.3; d.do(-1,dur=.01,lean=4); d.touch(k,'R',lambda t:y.bone('head',t,(7*math.sin((t-k)*3.4),40,20)),.4,'flat'); y.do(k+.5,dur=.5,emo='sleepclosed',smile=.8); s.sfx(k+.2,'sigh_cloth',-10); x=s.project(-1.42,2.3,1.0); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1],1.5,dur=D)
@shot('D12','d09:whispering-0.12')
def _(s):   # whispering happy birthday
    y,d=bedside(s,'morn_side','tum8','dadyg',at=(-.86,2.02,0),yaw=-40,C=(-1.52,2.62,.62)); D=s.dur; W0=s.T; d.do(-1,dur=.01,lean=14,emo='happy',hpitch=10); k=W0('d09:happy')-.1; d.wob(k,D,'mopen',.16,4.2); d.do(k-.01,dur=.1,mopen=.18)
    def cake(c,t): p=s.project(-1.66,2.45,1.33); v=back(clamp((t-k)/.25),1.6); z=s.ppm(-1.7,2.4,1)/100*.34*v; c.save(); c.translate(p[0],p[1]); c.scale(z,z); [c.drawCircle(38+9*i,26+10*i,6-1.6*i,stroke(INK,2)) or c.drawCircle(38+9*i,26+10*i,6-1.6*i,fill('ffffff')) for i in(0,1)]; c.drawOval(sk.Rect.MakeLTRB(-40,-34,40,30),stroke(INK,4)); c.drawOval(sk.Rect.MakeLTRB(-40,-34,40,30),fill('ffffff')); c.translate(0,8); cakei(c); c.restore()
    s.prop(cake,'front',k); s.sfx(k,'pop',-13); x=s.project(-1.32,2.3,1.14); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1],1.7,dur=D)
@shot('D13','d10-0.12')
def _(s):   # waiting until your eyes fluttered open, just enough to smile back
    s.plate('morn_night'); D=s.dur; W0=s.T; y=abedx(s,'tum',rot=-86,yaw=26); k=W0('d10:fluttered')-.1; y.do(k-.01,dur=.01,emo='tired',lid=.9); [y.do(k+.17*i,dur=.1,lid=(.45,.95,.35,.9,.40)[i]) for i in range(5)]; y.do(W0('d10:smile')-.2,dur=.4,emo='happy',lid=.4,smile=1,mopen=0); dark(s,.56); s.sfx(0,'cicadas_evening',-13); [s.sfx(k+.17*i,'pop',-17) for i in range(5)]; s.sfx(W0('d10:smile'),'magic_shimmer',-15); a=y.bone('head',0,(0,-3,16))[1:]; s.cam(0,a[0]+40,a[1],1.35); s.cam(0,a[0]+10,a[1],1.75,dur=D)
@shot('D14','d10:him-0.10')
def _(s):   # before you drifted back to sleep; he tucks you in
    y,d=bedside(s,'morn_side','tum','dad'); D=s.dur; W0=s.T; k=W0('d10:drifted')-.1; y.do(-1,dur=.01,emo='happy',lid=.45,smile=1); y.do(k,dur=.6,lid=.97); d.do(-1,dur=.01,emo='happy',gloss=.6); d.do(k+.3,dur=.5,hroll=-6,hpitch=14); hd=lambda t:y.bone('head',t,(10,30,10))[1:3]; zzz(s,hd,k+.8,'front',2,'cfd8ff'); x=s.project(-1.1,2.3,1.0); s.cam(0,x[0],x[1],1.55); s.cam(0,.5,.5,1.12,dur=D)
