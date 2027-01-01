import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def hallgirl(s,emo='curious',**k):
    s.plate('bathm_hallcu'); y=s.actor('tum',(.20,-2.55,.24),yaw=6,emo=emo,look=(-.2,-.35)); d=dict(foam=.8,lean=8,R=(-2,-8,32,'grip',0),L=(14,-16,22,'fist',0)); d.update(k); y.do(-1,dur=.01,**d); y.hold(-1,'R',phb(1.5)); return y
@shot('A01',0.)
def _(s):   # the hallway, a second later: brush in the mouth, phone coming up
    D=s.dur; W0=s.T; y=hallgirl(s,'smug',R=(10,-30,22,'grip',0)); brushing(s,y,3.2,-1,'L',(.9,1.)); y.do(.10,dur=.35,R=(-9,-9,32,'grip',0),look=(-.35,-.45),hyaw=-8,hpitch=6); y.do(W0('a01:banking'),dur=.2,emo='curious'); y.do(W0('a01:app'),dur=.25,emo='happy',mopen=0,browh=6); foamfly(s,0,D,lambda t:y.bone('head',t,(4,-12,22))[1:],.5,7,'front',r=8); [s.sfx(.05+.31*i,'rip_paper',-22) for i in range(4)]
    s.prop(lambda c,t:shine(c,*y.bone('head',t,(-14,-6,30))[1:3],300,.20*smooth((t-.3)/.3),(190,170,255)),'front'); p=y.bone('head',0,(0,-5,20))[1:]; s.cam(0,p[0]+10,p[1]+10,1.45); s.cam(0,p[0]-20,p[1]+20,1.78,dur=D)
@shot('A02','a01:balance-0.16')
def _(s):   # eighty-five runs down to nothing
    D=s.dur; W0=s.T; d=W0('a01:drops'); z=W0('a01:zero'); bal=lambda t:lerp(85.,0.,smooth((t-d+.05)/max(.3,z-d))) if t<z else 0
    cph(s,'bathm_hallcu',scr_bank(bal,out=d-.05),k=.98,ang=-6,zoom=((0,0,1.0,0,0),(d-.1,.5,1.5,0,-120),(z,.18,1.72,0,-150,'out'),(z+.2,1.5,1.8,0,-150,'lin'))); [s.sfx(d+.07*i,'phone_typing',-10+i*.4) for i in range(max(3,int((z-d)/.07)))]; s.sfx(d,'slip_whistle',-12); s.sfx(z,'sad_hit',-7); s.sfx(z,'thump',-4); s.shake(z,9,.3); s.cam(0,.48,.50,1.3); s.cam(0,.48,.50,1.42,dur=D,ease='lin')
@shot('A03','a02-0.06')
def _(s):   # right underneath: a golden eye blinks awake
    D=s.dur; W0=s.T; e=W0('a02:tiny')-.05; fl=W0('a02:flashes'); cph(s,'bathm_hallcu',scr_bank(eye=e),k=.98,ang=-6,zoom=((0,0,1.8,0,-150),(.15,e-.1,1.55,0,60),(e+.1,D-e,2.15,0,150,'lin'))); s.sfx(e,'magic_shimmer',-2); s.sfx(e+.30,'clang',-10); s.sfx(fl,'magic_shimmer',-6); s.prop(lambda c,t:[PR.sparkle(c,980+dx,600+dy,30*pop(t,e+.15+i*.1,.2)*(1-smooth((t-e-.6-i*.1)/.3)),1,'fff3b0') for i,(dx,dy) in enumerate(((-260,-150),(250,-190),(-210,160)))],'screen'); s.cam(0,.48,.50,1.42); s.cam(0,.48,.50,1.6,dur=D,ease='lin')
@shot('A04','a02:heavy-0.10')
def _(s):   # the padlock. heavy.
    D=s.dur; W0=s.T; k=W0('a02:padlock')-.02; cph(s,'bathm_hallcu',scr_bank(eye=-2,tap=k),k=.98,ang=-6,zoom=((0,0,2.5,10,122),(0,k,2.9,16,140,'lin'),(k,.12,3.4,26,150,'out'),(k+.2,1.5,3.55,26,150,'lin'))); s.sfx(k,'metalsnap',-3); s.sfx(k+.03,'clang',-2); s.shake(k,16,.35); s.cam(0,.48,.5,1.6); s.cam(0,.48,.5,1.7,dur=D)
@shot('A05','a03-0.10')
def _(s):   # three million
    D=s.dur; W0=s.T; cph(s,'bathm_hallcu',scr_bank(eye=-2,num=.08),k=.98,ang=-6,zoom=((0,0,2.0,0,170),(0,.9,1.75,0,175),(W0('a03:unlock'),.35,2.1,0,200))); [s.sfx(.1+.055*i,'phone_typing',-9) for i in range(18)]; s.sfx(W0('a03:million')+.25,'dong_low',-5); s.cam(0,.48,.5,1.45); s.cam(0,.48,.5,1.55,dur=D)
@shot('A06','a04-0.12')
def _(s):   # okay, weird
    D=s.dur; W0=s.T; w=W0('a04:weird'); m=W0('a04:whatever'); y=hallgirl(s,'suspicious',R=(-9,-9,32,'grip',0)); y.do(-1,dur=.01,hpitch=6,hyaw=-8); y.do(.05,dur=.4,lean=18,lid=.5); y.do(w-.05,dur=.18,emo='disgust',hroll=10,lean=2); y.do(w+.2,dur=.2,R=(2,-14,28,'grip',0)); y.do(m-.05,dur=.25,emo='dry',R=(24,-10,16,'grip',0),L=(24,-10,16,'open',-30),sh=6,hroll=-7,look=(.35,.2)); s.sfx(m,'sigh_cloth',-6)
    p=y.bone('head',0,(0,-5,20))[1:]; s.cam(0,p[0],p[1]+10,1.75); s.cam(0,p[0],p[1]+30,1.42,dur=m+.3); s.cam(m+.35,p[0],p[1]+30,1.5,dur=D-m,ease='lin')
@shot('A07','a04:right-0.06')
def _(s):   # the sleeve takes the foam, and the grin arrives
    D=s.dur; W0=s.T; y=hallgirl(s,'determined',R=(10,-30,20,'grip',0),L=(10,-34,22,'relax',0)); y.hold(-1,'L',None); y.touch(.02,'L',lambda t:y.bone('head',t,(lerp(15,-12,smooth((t-.12)/.28)),-12,24)),.12,'fist'); y.do(.16,dur=.22,foam=0); y.touch(.46,'L',None,.25); y.do(.45,dur=.2,emo='grin',look=(0,0),hpitch=0); y.do(.5,dur=.25,ease='back',L=(18,-6,20,'fist',0),lean=12,browh=5); s.sfx(.1,'sigh_cloth',-2); s.sfx(.5,'magic_shimmer',-12)
    p=y.bone('head',0,(0,-5,20))[1:]; s.cam(0,p[0],p[1]+10,1.9); s.cam(0,p[0],p[1]+10,2.2,dur=D)
@shot('A08','a04:much-0.05')
def _(s):   # bag on, out of the red door
    s.plate('bathm_hall'); D=s.dur; y=s.actor('tum',(.10,-2.55,0),yaw=20,emo='grin',pack=1); y.do(-1,dur=.01,pose='run',lean=8); y.walk(-.25,D+.35,(-3.9,-2.75,0),run=True); s.sfx(0,'footsteps_run',1); s.sfx(D-.35,'door_creak',-6); s.cam(0,.5,.54,1.15); a=s.project(-3.2,-2.75,.9); s.cam(0,lerp(.5*PW,a[0],.6),lerp(.5*PH,a[1],.6),1.5,dur=D); s.prop(lambda c,t:dust(c,*s.project(.1,-2.6,0),t-.05,70,8),'back')
