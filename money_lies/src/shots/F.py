import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stage import *
from _ef import *
YJ=LOOKS['you']; MID=variant('popmid'); K=LOOKS['kid']
def cold(s,who,*ts,d=1,sc=1.):
    """breath you can see: the room is freezing"""
    def f(c,t):
        for t0 in ts:
            if 0<=t-t0<1.5: x,y=who.point('head',t0)[:2]; _,_,pp,_=who.root(t); breath(c,x+d*pp*.24*who.look.h,y+pp*.11,t-t0,d,pp/900*sc)
    s.prop(f,'front')

@shot('F01','f01-0.5')
def _(s): # night. two shapes and a green line
    hospital(s,'hosp_wide'); p=bedpop(s,jacket=0,emo='tired',look='down',lid=.7); p.do('f01:He',dur=.5,look=(.5,0),emo='gentle')
    y=you_chair(s,cast=YJ,emo='worried',look='down',pose='clasp',lean=8); y.do('f01:He-0.4',dur=.6,look='pop')
    s.cam(0,.50,.50,1.0); s.cam(0,.44,.50,1.22,dur=s.dur); s.sfx(.2,'heart_monitor',-16)

@shot('F02','f01:small-0.30')
def _(s):
    hospital(s,'hosp_bed'); p=bedpop(s,jacket=0,emo='tired',look=(.2,-.7),lid=.6,slump=.9); p.do(1.0,dur=.6,emo='gentle',look=(.5,.1),slump=.7); p.do(.3,dur=.7,L=(-2,-38,16,'flat',0),R=(-4,-38,16,'flat',0))
    s.cam(0,.34,.48,1.35); s.cam(0,.33,.46,1.55,dur=s.dur)

@shot('F03','f01:You-0.10')
def _(s): # when he was the biggest thing there was
    pick(s,'park_mid','kitchen_day_wide',blur=5,fg=False); s.light(dir=(-.7,-.6),tint=(1.05,.99,.9)); flash(s)
    a=s.actor('popmid',px=(930,2160),ppm=1010,cast=MID,yaw=22,emo='warm',look=(.55,-.7),L=(17,-40,10,'grip',0),R=(3,-37,10,'fist',0)); a.quiet('f05')
    k=s.actor('kid',px=(1500,1560),ppm=1010,yaw=-20,emo='wow',look=(-.55,.85),hroll=6,R=(17,17,4,'grip',0),L=(6,-28,8,'relax',0)); k.do('f01:got',dur=.4,emo='happy'); a.do('f01:got-0.2',dur=.5,emo='happy',hroll=5)
    a.wob(0,s.dur,'sway',1.6,.8); k.wob(0,s.dur,'sway',2.2,.8); s.cam(0,.53,.60,1.12); s.cam(0,.53,.46,1.02,dur=s.dur); s.sfx(0,'birds_day',-14)

@shot('F04','f01b-0.14')
def _(s):
    hospital(s,'hosp_bed'); p=bedpop(s,jacket=0,emo='tired',look=(.1,-.5),sh=0) if 0 else bedpop(s,jacket=0,emo='tired',look=(.1,-.5)); p.do(0,dur=.4,R=(-16,-14,15,'flat',0),L=(-15,-19,18,'flat',0),pose=None) if 0 else p.do(0,dur=.4,R=(-16,-14,15,'flat',0),L=(-15,-19,18,'flat',0)); p.do(0,dur=.5,sh=6); p.tremble(.2,s.dur,.8); cold(s,p,.25,1.9)
    y=you_chair(s,cast=YJ,emo='worried',look='pop',lean=6); y.do(.7,dur=.3,look='down'); y.do(1.0,dur=.3,look='pop')
    s.cam(0,.49,.49,1.0); s.cam(0,.49,.48,1.07,dur=s.dur); s.sfx(0,'wind_soft',-16)

@shot('F05','f01b:take-0.35')
def _(s): # off your own shoulders
    hospital(s,'hosp_wide'); p=bedpop(s,jacket=0,emo='tired',look=(.5,0)); A=(.72,1.12,0); B=(.18,1.22,0); k=.62
    y=s.actor('you',A,layer=1,cast=YJ,yaw=-30,emo='gentle',look='down',lean=4); y2=s.actor('y2',A,layer=1,cast=PALE,yaw=-30,emo='gentle',look='down',alpha=0)
    y.do(0,dur=.22,sh=8,R=(16,-18,-10,'grip',0),L=(16,-18,-10,'grip',0),twist=8); y.do(.24,dur=.3,R=(20,-24,-8,'grip',0),L=(4,-16,22,'grip',0),twist=-14)
    y.do(k,dur=.01,ease='cut',alpha=0); y2.do(k,dur=.01,ease='cut',alpha=1); y2.do(0,dur=.01,R=(6,-14,24,'grip',0),L=(0,-14,28,'grip',0),twist=-14); y2.do(k,dur=.35,twist=0,R=(5,-6,34,'grip',0),L=(5,-6,34,'grip',0)); hangjacket(s,y2,k,1e9,swing=lambda t:34*math.exp(-(t-k)*4)*math.cos((t-k)*9))
    y2.walk(k+.45,k+1.35,B,turn=-52); y2.do(k+.8,dur=.4,look='pop'); y2.do(k+1.25,dur=.35,R=(4,6,38,'grip',0),L=(4,6,38,'grip',0),lean=12); p.do(k+.6,dur=.3,look='y2',emo='curious')
    s.cam(0,.60,.56,1.45); s.cam(k,.47,.54,1.38,dur=1.4); s.sfx(.1,'sigh_cloth',-6); s.sfx(k+.4,'footsteps_walk',-16)

@shot('F06','f01b:lay-0.20')
def _(s):
    hospital(s,'hosp_bed'); k=.22; p=bedpop(s,land=k,emo='curious',look=(.5,.1)); y=s.actor('you',(-.16,1.18,0),layer=1,cast=PALE,yaw=-58,emo='gentle',look=(-.5,-.5),lean=16,R=(0,10,40,'grip',0),L=(-12,12,42,'grip',0))
    y.do(k,dur=.35,R=(0,-14,38,'flat',0),L=(0,-16,38,'flat',0)); y.do(k+.55,dur=.4,R=(-3,-8,40,'grip',0),L=(4,-20,34,'flat',0)); y.do(k+1.0,dur=.45,lean=6,pose='rest',emo='gentle',look='pop')
    p.do(k,dur=.12,hpitch=5,sh=3); p.do(k+.4,dur=.6,emo='gentle',sh=-1,hpitch=0,look=(.3,-.7)); p.do(k+1.1,dur=.5,look=(.6,.2),emo='warm')
    s.cam(0,.38,.47,1.28); s.cam(0,.36,.48,1.42,dur=s.dur); s.sfx(k+.1,'sigh_cloth',-2)

@shot('F07','f02-0.45')
def _(s):
    hospital(s,'hosp_cu_you',blur=1.5); y=you_cu(s,look='down',emo='worried'); y.do(.12,dur=.35,look=(-.5,-.05)); y.do('f02:scared',dur=.4,browa=13); y.do('f02.end+0.05',dur=.3,mopen=0,lid=.1)
    s.cam(0,.50,.44,1.12); s.cam(0,.50,.43,1.24,dur=s.dur); cold(s,y,max(.1,s.dur-.4),d=-1)

@shot('F08','f03-0.24')
def _(s): # no drama, and he keeps looking at you
    hospital(s,'hosp_cu_pop'); p=bedpop(s,look=(.4,-.4),emo='tired'); p.do(.02,dur=.18,look=(.55,.1),emo='gentle',smile=.1,browa=10); p.do('f03.end',dur=.35,emo='sad',smile=-.1,look=(.55,.1),hpitch=2); p.wob('f03.end+0.02','f03.end+0.4','hpitch',-2.5,1.3)
    s.cam(0,.475,.43,1.2); s.cam(0,.475,.42,1.36,dur=s.dur)

@shot('F09','f04-0.20')
def _(s):
    hospital(s,'hosp_cu_you',blur=1.5); y=you_cu(s,emo='hurt',look=(-.5,-.05)); y.do('f04:tell',dur=.2,browa=9,lean=4,L=(-6,-14,24,'open',-20)); y.do('f04:were',dur=.3,look='down',emo='hurt'); y.do('f04:fine',dur=.4,pose='lap',tear=.25,look=(-.45,-.5)); y.do('f04.end-0.1',dur=.2,wob=1.3)
    s.cam(0,.50,.43,1.26); s.cam(0,.50,.42,1.42,dur=s.dur)

LAP=dict(k=19.5,x=60,y=560,ang=-86) # the jacket on his lap, seen from above, collar to the left
def lapjacket(s,heavy=lambda t:0,jig=lambda t:0,**k):
    q=dict(LAP,**k); f=lambda c,t:drape(c,t,q['k'],q['x'],q['y'],ang=q['ang'],sx=1.,skew=0,heavy=heavy(t),jig=jig(t),W=56,L=Light((-.6,-.7),shade=(.62,.54,.78))); s.prop(f,'mid'); s.pock=lambda t:f(sk.Surface(4,4).getCanvas(),t); s.bppm=q['k']*95; return s

@shot('F10','f05-0.22')
def _(s): # he tells it to the blanket
    hospital(s,'hosp_hands'); lapjacket(s,x=-330); PX=(1010,735)
    def hr(t): u=.5+.5*math.sin(t*5.2); return PX[0]-14*u,PX[1]-22*u,.35+.05*u,(lerp(.55,.8,u),.6,.5,lerp(.3,.6,u),.1)
    s.prop(lambda c,t:(lambda u:c.drawPath(poly([(PX[0]+96-14*u,PX[1]-12-26*u),(PX[0]+70,PX[1]+40),(PX[0]+150,PX[1]+38)]),fill(mix(MU,'ffffff',.10))) or c.drawPath(spline([(PX[0]+60,PX[1]+44),(PX[0]+96-14*u,PX[1]-14-26*u),(PX[0]+160,PX[1]+40)],False),stroke(INK,8)))(.5+.5*math.sin(t*5.2)),'mid')
    ontop(s,None,[('R',hr),('L',lambda t:(700,1010+4*math.sin(t*1.9),.05,'relax'))],k=17.5)
    s.cam(0,.44,.56,1.18); s.cam(0,.45,.56,1.34,dur=s.dur)

@shot('F11','f05:words-0.05')
def _(s):
    hospital(s,'hosp_cu_pop'); p=bedpop(s,emo='ashamed',look=(.1,-.8)); p.do('f05:kiddo-0.1',dur=.4,look=(.55,.0),emo='gentle',browa=11); p.do('f05:I#2-0.1',dur=.35,look=(.1,-.75),emo='gentle',smile=.25); p.do('f05:tell-0.1',dur=.45,look=(.55,.05),emo='gentle',smile=.55,hroll=5,gloss=.7)
    s.cam(0,.475,.44,1.14); s.cam(0,.475,.42,1.4,dur=s.dur)

@shot('F12','f06-0.20')
def _(s): # even the breath in the air stops
    hospital(s,'hosp_cu_you',blur=2); y=you_cu(s,emo='hurt',look=(-.45,-.1)); y.do(.05,dur=.12,emo='blank',eye=1.18,lid=0,browh=6,mopen=.10,mw=.6,look=(-.45,-.05)); y.do(.05,dur=.2,sh=4); s.hand=.2
    B=lambda c,t:(lambda q:breath(c,q[0]-330,q[1]+150,min(t+.35,.62),-1,1.7))(y.point('head',.1)); s.prop(B,'front')
    s.cam(0,.50,.43,1.2); s.cam(0,.49,.42,1.62,dur=s.dur,ease='out'); s.sfx(0,'heartbeat',-6)

@shot('F13','f07-0.16')
def _(s):
    hospital(s,'hosp_bed'); p=bedpop(s,emo='gentle',look=(.6,.15)); y=you_chair(s,emo='shock',mopen=.1,look='pop',lean=10); y.do('f07:jacket-0.1',dur=.3,look=(-.6,-.6)); y.do('f07:jacket+0.5',dur=.3,look='pop'); p.do('f07:jacket',dur=.4,look=(.2,-.6),emo='warm'); p.do('f07.end-0.1',dur=.4,look=(.6,.1),emo='smug')
    y.pos.v0=(.52,1.30,0); s.cam(0,.47,.46,1.14); s.cam(0,.44,.46,1.26,dur=s.dur)

@shot('F14','f08-0.22')
def _(s):
    hospital(s,'hosp_cu_pop'); p=bedpop(s,emo='smug',look=(.55,.05)); p.laugh(.02,.24,.5); p.do('f08:jacket-0.1',dur=.3,look=(.1,-.6),hroll=-3); p.do('f08:think',dur=.3,look=(.55,.08),emo='grin',teeth=0,mopen=0,lid=.3,browd=7,hroll=6); p.laugh('f08.end-0.1',s.dur,.8)
    s.cam(0,.475,.43,1.22); s.cam(0,.475,.42,1.38,dur=s.dur)

@shot('F15','f09-0.14')
def _(s): # bone dry toothbrush, blazing confidence
    pick(s,'bath_kid','bath_front','kitchen_day_wide',blur=3,fg=False); s.light(dir=(-.6,-.7),tint=(1.04,.98,.9)); flash(s); s.L0['rim']=None
    def brush(c,a,h,g): c.save(); c.rotate(18); PR.rr(c,-1.1,-22,2.2,26,1,'4fb0e8',1.2); PR.rr(c,-1.6,-27,5.4,7,.8,'ffffff',1.2); c.restore()
    k=s.actor('kid',px=(1090,1420),ppm=1150,yaw=6,emo='proud',look='cam',R=(14,14,18,'grip',0),L=(2,-22,-2,'fist',0),lid=.1); k.hold(0,'R',brush); k.do('f09',dur=.14,ease='snap',emo='yell',browa=0,smile=.9,lean=-7,R=(17,27,12,'grip',0)); k.do('f09+0.35',dur=.25,emo='grin',lean=0)
    s.cam(0,.47,.42,1.2); s.cam(0,.47,.42,1.32,dur=s.dur,ease='out'); s.sfx('f09+0.3','crinkle1',-6)

@shot('F16','f10-0.14')
def _(s):
    pick(s,'bath_kid','bath_front','kitchen_day_wide',blur=4,fg=False); s.light(dir=(-.6,-.7),tint=(1.04,.98,.9)); flash(s); s.L0['rim']=None
    m=s.actor('popmid',px=(1000,1890),ppm=1000,cast=MID,yaw=24,emo='warm',look=(.6,-.6),lean=12,R=(0,-33,15,'flat',0)); m.wob(.05,.6,'bulge',.5,3.); m.do('f10:cream-0.1',dur=.3,ease='back',R=(12,-3,28,'pinch',0),emo='happy'); m.hold('f10:cream-0.1','R',PR.held_bill(1,17))
    k=s.actor('kid',px=(1640,1560),ppm=1000,yaw=-32,emo='wow',look=(-.5,.7)); k.quiet('f09'); k.jump('f10:money-0.1',.10,.34)
    s.cam(0,.53,.42,1.1); s.cam(0,.52,.41,1.2,dur=s.dur); s.sfx(.05,'crinkle1',-6)

@shot('F17','f11-0.12')
def _(s): # every lie, one more scoop
    pick(s,'park_ice','park_mid','kitchen_day_wide',blur=5,fg=False); s.light(dir=(-.7,-.6),tint=(1.05,.99,.9)); flash(s); ks=[s.T(x) for x in('f11:ice-0.05','f11:he-0.05','f11:bought-0.05')]; n=lambda t:1+sum(clamp((t+s.t0-s.t0-k)/.14) for k in ks)
    N=lambda T:n(T-s.t0)
    m=s.actor('popmid',px=(760,1850),ppm=930,cast=MID,yaw=30,emo='warm',look=(.6,-.2),R=(0,-33,15,'flat',0),L=(3,-10,22,'grip',0)); k=s.actor('kid',px=(1580,1500),ppm=980,yaw=-24,emo='happy',look=(.1,.5),R=(4,-2,28,'grip',0),L=(16,-6,10,'open',0)); k.hold(0,'R',scoops(N,1.25)); m.hold(0,'L',scoops(1,1.05))
    for i,q in enumerate(ks): m.do(q-.12,dur=.1,R=(4,-28,20,'flat',0)); m.do(q,dur=.1,R=(0,-33,15,'flat',0),bulge=.5); m.do(q+.12,dur=.12,bulge=0); s.sfx(q,'pop',-6); k.do(q,dur=.12,emo=('wow','happy','wow')[i],look=(-.2,.5+.2*i),lean=-3*i); m.do(q,dur=.15,emo=('happy','warm','laugh')[i])
    s.cam(0,.52,.55,1.06); s.cam(0,.54,.42,1.12,dur=s.dur)

@shot('F18','f11:You-0.10')
def _(s): # it gets out as a laugh first
    hospital(s,'hosp_cu_you',blur=2); y=you_cu(s,emo='hurt',look=(-.4,-.2),mopen=0,tear=0); y.do(.12,dur=.25,emo='happycry',tear=.4,look=(-.45,0),lean=-4); y.laugh(.15,s.dur,.9); y.do('f11:paid+0.1',dur=.35,R=(-9,20,20,'fist',0),hpitch=5); y.do('f11.end-0.15',dur=.4,pose='lap',tear=.8)
    s.cam(0,.50,.43,1.16); s.cam(0,.50,.43,1.28,dur=s.dur)

@shot('F19','f12-0.18')
def _(s):
    hospital(s,'hosp_bed'); p=bedpop(s,emo='warm',look=(.6,.1)); y=you_bed(s,emo='happycry',tear=.5,look='pop'); p.do('f12:terrible-0.05',dur=.2,emo='laugh',mopen=.2); p.laugh('f12:terrible','f12.end',1.); y.laugh('f12:liar',s.dur,1.); y.do('f12:liar',dur=.3,emo='laugh',tear=.5,lean=-5)
    s.cam(0,.44,.45,1.12); s.cam(0,.44,.45,1.2,dur=s.dur)

@shot('F20','f12:We#2-0.10')
def _(s): # kings, on a park bench, sticky to the elbows
    pick(s,'park_ice','park_mid','kitchen_day_wide',blur=5,fg=False); s.light(dir=(-.7,-.6),tint=(1.05,.99,.9)); flash(s)
    m=s.actor('popmid',px=(840,1850),ppm=930,cast=MID,yaw=16,emo='proud',look='cam',R=(31,-1,6,'grip',0),L=(-4,-30,18,'relax',0)); k=s.actor('kid',px=(1480,1540),ppm=980,yaw=-12,emo='proud',look='cam',L=(29,-3,6,'grip',0),R=(3,-22,-2,'fist',0)); m.quiet('f12'); m.hold(0,'R',scoops(4,1.1)); k.hold(0,'L',scoops(6,1.05))
    for a in(m,k): s.prop((lambda a:lambda c,t:(lambda h:crown(c,h[0]-a.root(t)[2]*.02,h[1]-a.root(t)[2]*.225*a.look.h,a.root(t)[2]*.155*a.look.h,-4 if a is m else 7))(a.point('head',t)))(a),'front')
    m.do('f12:kings-0.1',dur=.3,look=(.6,-.3),emo='happy',hroll=5); k.do('f12:kings-0.1',dur=.3,look=(-.6,.5),emo='happy',hroll=-5); s.cam(0,.50,.42,1.08); s.cam(0,.50,.42,1.18,dur=s.dur); s.sfx(0,'birds_day',-14)

@shot('F21','f13-0.45')
def _(s): # the laugh runs out
    hospital(s,'hosp_cu_pop'); p=bedpop(s,emo='happy',look=(.55,.05)); p.laugh(0,.4,.7); p.do(.3,dur=.55,emo='gentle',smile=.25,look=(.3,-.5)); p.do('f13:If-0.3',dur=.5,look=(.55,.08),emo='worried',smile=-.05,browa=9); p.do('f13:bad',dur=.4,lean=-26,gloss=.8)
    s.cam(0,.475,.43,1.12); s.cam(0,.475,.42,1.42,dur=s.dur)

@shot('F22','f13:are-0.12')
def _(s):
    hospital(s,'hosp_cu_you',blur=2); y=you_cu(s,emo='happycry',tear=.4,mopen=0,look=(-.45,0)); y.do(.1,dur=.5,emo='hurt',tear=.35); y.do('f13:okay',dur=.4,look='down',lid=.4,wob=1.4); y.wob('f13.end-0.05',s.dur,'hpitch',-4,1.4)
    s.cam(0,.50,.43,1.22); s.cam(0,.50,.42,1.36,dur=s.dur)

@shot('F23','f14-0.18')
def _(s): # the bravest face you own
    hospital(s,'hosp_cu_you',blur=3); y=you_cu(s,emo='hurt',look=(-.4,-.5),tear=.3); y.do(.02,dur=.3,look=(-.45,.02),emo='gentle',browa=11,sh=3) if 0 else y.do(.02,dur=.3,look=(-.45,.02),emo='gentle',browa=11,gloss=1,tear=.3); y.nod('f14',2,6); y.do("f14:I'll",dur=.3,smile=.2,mw=.78,browa=13,sh=4); y.do('f14.end-0.05',dur=.5,emo='cry',mopen=0,tear=.7,look='down'); y.wob('f14:okay',s.dur+.2,'bob',.7,6)
    s.cam(0,.50,.42,1.42); s.cam(0,.50,.42,1.6,dur=s.dur)

@shot('F24','f15-0.16')
def _(s): # it lands on him like a stone
    hospital(s,'hosp_cu_pop'); k1=s.T('f15:heavy')-.1; hv=lambda t:clamp(.12*smooth(t/.4)+.40*back((t-k1*.45)/.35)+.55*back((t-k1)/.4))
    p=bedpop(s,at_=MIDP,heavy=hv,emo='gentle',look=(.55,0)); p.do(k1*.45,dur=.15,look=(-.05,-.85),emo='curious'); p.do(k1,dur=.14,hpitch=9,sh=4,emo='worried',look=(-.05,-.85)); k2=s.T('f15:hold')-.15
    def h(sg):
        def f(t):
            x,y=s.pock(t); u=back((t-k2-(.0 if sg<0 else .14))/.45,1.0); return x+sg*lerp(330,118,u),y+lerp(330,118,u)+3*math.sin(t*9)*u,(-.75 if sg<0 else math.pi+.75),'claw' if u<.6 else 'grip'
        return f
    ontop(s,p,[('R',h(-1)),('L',h(1))]); s.shake(k1*.45,5,.25); s.shake(k1,12,.4); s.sfx(k1*.45,'crinkle2',-6); s.sfx(k1,'money_thud',-3); s.sfx(k1+.1,'seam_rip',-14)
    s.cam(0,.48,.50,1.06); s.cam(0,.48,.56,1.24,dur=s.dur)

@shot('F25','f15:both-0.12')
def _(s):
    hospital(s,'hosp_hands'); lapjacket(s,heavy=lambda t:1+.03*math.sin(t*2.1),jig=lambda t:.5*math.sin(t*2.1),x=20,y=600)
    ontop(s,None,[('R',lambda t:(s.pock(t)[0]-75,s.pock(t)[1]+235+4*math.sin(t*2.1),-.8,'grip')),('L',lambda t:(s.pock(t)[0]-75,s.pock(t)[1]-195+4*math.sin(t*2.1),.8,'grip'))],k=17.5)
    s.cam(0,.36,.52,1.45); s.cam(0,.34,.52,1.6,dur=s.dur)

@shot('F26','f15:He#3-0.12')
def _(s): # he knows. he doesn't look. he looks at you
    hospital(s,'hosp_cu_pop'); p=bedpop(s,at_=MIDP,heavy=lambda t:1,emo='gentle',look=(.1,-.3),browa=11,gloss=1); p.do(.15,dur=.6,look=(.55,.05)); p.do('f15:inside',dur=.5,emo='gentle',smile=.55,browa=12,gloss=1,lid=.3)
    ontop(s,p,[('R',lambda t:(s.pock(t)[0]-118,s.pock(t)[1]+118,-.75,'grip')),('L',lambda t:(s.pock(t)[0]+118,s.pock(t)[1]+118,math.pi+.75,'grip'))]); s.cam(0,.48,.56,1.14); s.cam(0,.48,.52,1.28,dur=s.dur)

def patter(ks,t):
    """0 resting on the pocket .. 1 raised"""
    return max([0]+[math.sin(math.pi*clamp((t-k+.13)/.26)) for k in ks])
@shot('F27','f15:just-0.14')
def _(s):
    hospital(s,'hosp_hands'); ks=[s.T('f15:pats')+.02,s.T('f15:pats')+.36]; hit=lambda t:sum(1.3*math.exp(-(t-k-.13)*7)*math.sin((t-k-.13)*24) for k in ks if t>k+.13); lapjacket(s,heavy=lambda t:1,jig=hit,x=20,y=600)
    ontop(s,None,[('L',lambda t:(s.pock(t)[0]-75,s.pock(t)[1]-195,.8,'grip')),('R',lambda t:(s.pock(t)[0]-40-30*patter(ks,t),s.pock(t)[1]+95-130*patter(ks,t),-.30-.35*patter(ks,t),'flat'))],k=17.5)
    s.cam(0,.35,.52,1.5); s.cam(0,.35,.52,1.6,dur=s.dur); [s.sfx(k+.1,'sigh_cloth',-8) for k in ks]

@shot('F28','f15:like-0.10')
def _(s): # the same pat, eleven years ago
    pick(s,'bath_kid','bath_front','kitchen_day_wide',blur=6,fg=False); s.light(dir=(-.6,-.7),tint=(1.04,.98,.9)); flash(s); s.L0['rim']=None
    m=s.actor('popmid',px=(1100,1790),ppm=1050,cast=MID,yaw=14,emo='warm',look=(.45,-.6),R=(0,-33,15,'flat',0)); ks=[.12,.46,.80]
    for q in ks: m.do(q-.1,dur=.1,R=(5,-27,22,'flat',0)); m.do(q,dur=.1,R=(0,-33,15,'flat',0))
    m.do(.4,dur=.4,emo='happy'); q=m.point('pocket',.2); s.cam(0,.5*(q[0]+1150)/PW+.25,.50,1.3) if 0 else s.cam(0,.48,.52,1.12); s.cam(0,.48,.53,1.26,dur=s.dur)

@shot('F29','f15.end-0.52')
def _(s): # you see it, and look away so he won't
    hospital(s,'hosp_cu_you',blur=3); y=you_cu(s,emo='cry',mopen=0,look=(-.4,-.45),tear=.8); y.do(.25,dur=.4,look=(.6,.1),hyaw=16); y.sob(.3,s.dur+.5,.8); y.do(.7,dur=.35,R=(-9,20,20,'fist',0)); s.cam(0,.50,.43,1.26); s.cam(0,.50,.43,1.36,dur=max(1.2,s.dur))

@shot('F30','f16-0.12')
def _(s):
    hospital(s,'hosp_cu_pop'); p=bedpop(s,at_=MIDP,heavy=lambda t:1,emo='gentle',look=(.35,-.75)); k=s.T('f16:over'); p.do('f16:mine',dur=.4,look=(.55,.05),emo='warm'); p.do(k,dur=.4,look=(.25,-.85))
    def wal(c,t):
        u=smooth((t-.1)/.6); x,y=1390,1160+260*(1-u); c.save(); c.translate(x,y); c.rotate(-6); w,h=300,190; PR.rr(c,-w/2,-h,w,h,20,'5e3820',9); v=smooth((t-k)/.35)
        if v>.02: c.save(); c.translate(10,-h-34*v); c.rotate(-3); oldbill(c,250,t); c.restore()
        PR.rr(c,-w/2,-h*.82,w,h*.86,20,'7a4a2c',9); c.drawPath(poly([(-w*.42,-h*.70),(w*.42,-h*.70)],False),stroke('b98050',5)); c.restore()
    s.prop(wal,'front'); dig=lambda t:smooth((t-k+.1)/.35)
    ontop(s,p,[('L',lambda t:(1560,1195+260*(1-smooth((t-.1)/.6)),math.pi+.35,'grip')),('R',lambda t:(lerp(s.pock(t)[0]-110,1230,dig(t)),lerp(s.pock(t)[1]+110,1010,dig(t))+(8*math.sin(t*8)*dig(t)),lerp(-.7,-.15,dig(t)),'grip' if dig(t)<.4 else 'pinch'))])
    s.cam(0,.49,.50,1.12); s.cam(0,.50,.52,1.26,dur=s.dur)

@shot('F31','f16:Except-0.12')
def _(s): # held up to the lamp
    hospital(s,'hosp_cu_pop'); p=bedpop(s,at_=((1130,1420),1200),heavy=lambda t:1,emo='gentle',look=(.45,-.15)); p.do('f16.end-0.1',dur=.6,emo='warm',gloss=1,lid=.3); BX=lambda t:(1500+3*math.sin(t*1.3),760-30*smooth(t/.6))
    s.prop(lambda c,t:(c.drawCircle(*BX(t),240,fill('ffe9b0',.16,blur=60)),c.translate(*BX(t)),c.rotate(-7+1.5*math.sin(t*1.7)),oldbill(c,390,t*1.6)),'front'); ontop(s,p,[('R',lambda t:(BX(t)[0]-215,BX(t)[1]+150,-.62,'pinch'))])
    s.cam(0,.52,.47,1.24); s.cam(0,.545,.47,1.44,dur=s.dur)

SUN=dict(dir=(-.75,-.6),tint=(1.06,.99,.88),shade=(.74,.60,.66),rim=(1,.86,.55))
def picnic(s,blur=2.5):
    pick(s,'park_mid','kitchen_day_wide',blur=blur,fg=False); s.light(**SUN); flash(s,.42); s.sfx(0,'birds_day',-15)
def lem(c,a=None,h=None,g=0): p=poly([(-4,-10),(4,-10),(3.2,4),(-3.2,4)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('fff3b0')); c.drawPath(poly([(1,-9),(4,-18)],False),stroke('e8443a',1.4))
@shot('F32','f17-0.14')
def _(s): # 1971. the jacket is new
    picnic(s); a=s.actor('popyoung',px=(860,1660),ppm=690,yaw=26,emo='shy',blush=.7,look=(.6,0),R=(3,-36,9,'fist',0),L=(6,-20,24,'grip',0)); a.hold(0,'L',lem); a.quiet('f17','f19')
    g=s.actor('grandma',px=(1460,1650),ppm=690,yaw=-24,emo='happy',look=(-.5,.05),R=(4,-16,26,'grip',0)); g.hold(0,'R',lem); g.laugh(.3,1.1,.8); a.do(1.0,dur=.4,emo='happy'); g.do('f17:seventy',dur=.4,look=(.1,-.6),emo='shy',blush=.8); a.do('f17:seventy+0.2',dur=.4,look=(.6,.1),emo='gentle')
    for i,(x,y_,p_,d_) in enumerate(((330,1240,330,30),(520,1230,330,-40),(1960,1250,340,-25))): w=s.actor(f'c{i}',px=(x,y_),ppm=p_,cast=crowd_look(i+4),yaw=d_,emo='happy',blur=3,order=-1); w.laugh(i*.6,i*.6+.9)
    s.cam(0,.50,.55,1.02); s.cam(0,.51,.50,1.2,dur=s.dur)

@shot('F33','f17:Some-0.12')
def _(s):
    picnic(s,5); FE=variant('chase',hair='2d2433',hairhi='5a4a66',style='flat',outfit='vest',top='5f8a5a',inner='f4efe2',sleeve='f4efe2',pants='5b4a3a',leg=54)
    a=s.actor('popyoung',px=(610,1880),ppm=900,yaw=30,emo='happy',look=(.6,0),order=1); a.quiet('f17','f19'); g=s.actor('grandma',px=(1200,1860),ppm=900,yaw=-14,emo='happy',look=(-.4,.1),R=(3,-18,24,'grip',0),order=2); g.hold(0,'R',lem)
    f=s.actor('fella',px=(1850,1900),ppm=920,cast=FE,yaw=-46,emo='grin',look=(-.5,-.1),lean=12,sway=26,order=3); f.do(0,dur=.5,ease='out',sway=0); f.do('f17:asks',dur=.3,R=(4,-13,12,'point',0),browd=7,emo='smug'); f.wob('f17:asks','f17:asks+1.2','wristR',10,1.6)
    g.do('f17:asks',dur=.25,look=(.6,.1),emo='curious',yaw=6); a.do('f17:asks+0.2',dur=.25,emo='nervous',look=(.6,.1),wob=0); a.do('f17:steady',dur=.2,emo='shock',sh=5) if 0 else a.do('f17:going',dur=.2,emo='shock',mopen=0,blush=1); g.do('f17:steady',dur=.2,emo='shock',mopen=0,blush=1)
    s.cam(0,.53,.46,1.02); s.cam(0,.53,.45,1.10,dur=s.dur)

@shot('F34','f18-0.24')
def _(s):
    hospital(s,'hosp_bed'); p=bedpop(s,heavy=lambda t:.9,emo='warm',look=(.2,.35)); y=you_bed(s,emo='gentle',look='pop',tear=.15); y.do(.05,dur=.6,lean=17,emo='curious',browa=5,tear=.15); p.do('f18.end-0.1',dur=.4,look=(.6,.1),emo='happy')
    s.cam(0,.47,.42,1.34); s.cam(0,.455,.42,1.46,dur=s.dur)

@shot('F35','f19-0.20')
def _(s):
    hospital(s,'hosp_cu_pop'); p=bedpop(s,emo='happy',look=(.5,.1)); p.laugh(0,s.dur,.6); s.cam(0,.475,.42,1.34); s.cam(0,.475,.42,1.42,dur=s.dur)

@shot('F36',"f19:we're-0.05")
def _(s): # his words, her mouth
    picnic(s,7); g=s.actor('grandma',px=(1150,2110),ppm=1180,yaw=16,emo='nervous',sweat=0,look=(.6,.05),speaker='POP',blush=.9,L=(12,-8,28,'open',-30),R=(-13,-12,18,'flat',0)); g.shake(.05,1.1,9); g.do('f19.end-0.1',dur=.3,look=(-.75,-.25),emo='shy',hyaw=-14,L=(-6,-14,20,'flat',0)) # and a glance at him
    s.cam(0,.50,.43,1.12); s.cam(0,.50,.43,1.26,dur=s.dur)

@shot('F37','f19.end+0.22')
def _(s): # his first hundred
    picnic(s,6); a=s.actor('popyoung',px=(1050,1920),ppm=1010,yaw=18,emo='sad',look=(.3,-.7),R=(4,-34,14,'claw',0),order=2); a.quiet('f17','f19'); k=max(.35,s.T('f20:hundred')-.1); a.do(.05,dur=.12,bulge=1,look=(-.1,-.9),emo='curious'); a.do(k-.2,dur=.12,R=(0,-33,15,'fist',0)); a.do(k,dur=.28,ease='back',R=(16,-4,30,'pinch',0),emo='shock',look=(-.25,-.15),bulge=0); a.hold(k,'R',PR.held_bill(100,21,glow=1)); g=s.actor('grandma',px=(1640,1880),ppm=960,yaw=40,emo='shy',look=(-.2,-.5),order=1); a.do('f20:dollar',dur=.35,look=(.75,.05),emo='wow',mopen=0,mw=.8); g.do('f20:bill-0.1',dur=.35,hyaw=-34,look=(-.4,.1))
    pk=a.point('pocket',.05); s.prop(lambda c,t:PR.burst(c,pk[0],pk[1],t-.05,r=110,n=10),'front'); s.sfx(.05,'crinkle_100',-5); s.sfx(k,'magic_shimmer',-10); s.cam(0,.47,.47,1.14); s.cam(0,.50,.43,1.24,dur=s.dur)

@shot('F38','f20:He-0.14')
def _(s): # the same bill, fifty years on. he lays it in your hand
    hospital(s,'hosp_hands'); lapjacket(s,heavy=lambda t:.9,x=-420,y=640); g=lambda t:smooth((t-.1)/1.1); Y0=lambda t:(1500-20*g(t),930); BP=lambda t:(lerp(1040,1330,g(t)),lerp(640,760,g(t))-14*math.sin(math.pi*g(t)))
    LL=lambda t:Light((-.6,-.7),shade=(.62,.60,.84),tint=(.95,.94,1))
    s.prop(lambda c,t:HANDRIG.hand_big(c,1690-40*g(t),1050,math.pi+.62,LL(t),18,'flat','R',sleeve='c3d3ea',cuff='a9bbd6',length=40),'mid')
    s.prop(lambda c,t:(c.translate(*BP(t)),c.rotate(-6+10*g(t)),c.save(),c.translate(12,20),c.drawRect(sk.Rect.MakeXYWH(-225,-98,450,196),fill('0c0a30',.35,blur=14)),c.restore(),oldbill(c,470,t*1.5+.6*math.sin(t*2))),'front')
    u=lambda t:smooth((t-1.9)/.6)
    ontop(s,None,[('R',lambda t:(BP(t)[0]-250-260*u(t),BP(t)[1]+30+30*u(t),.12,'pinch' if u(t)<.2 else 'relax'))],k=18)
    def th(c,t): # your thumb closes on it, softly rubbing the cloth of it
        v=smooth((t-1.5)/.4); x,y=lerp(1700,1520,v)+10*math.sin(t*4)*v,lerp(960,850,v); L=LL(t); A=Actor('you'); I=Ink(c,L,20); q=limb([(x+150,y+70),(x+70,y+25),(x,y)],[36,34,30]); I.body(q,SKIN,14); c.drawPath(spline([(x+4,y-20),(x-14,y-4),(x-4,y+14)],False),stroke(INK,7,.5))
    s.prop(lambda c,t:th(c,t) if t>1.45 else None,'front'); s.cam(0,.49,.52,1.24); s.cam(0,.57,.60,1.5,dur=s.dur); s.sfx(.3,'sigh_cloth',-12)

@shot('F39','f20:soft-0.12')
def _(s):
    hospital(s,'hosp_cu_you',blur=2); y=you_cu(s,emo='gentle',look=(-.1,-.85),R=(-3,-5,27,'pinch',0),L=(-3,-5,27,'pinch',0),gloss=1,browa=9,tear=.2); y.hold(0,'L',lambda c,a,h,g:(c.translate(-9,-6),c.rotate(-3+2*math.sin(a.q['t']*1.6)),oldbill(c,27,a.q['t']*1.8))); y.do('f20:cloth-0.2',dur=.5,look=(-.45,.0)); s.cam(0,.50,.52,1.06); s.cam(0,.50,.51,1.16,dur=s.dur)

@shot('F40','f21-0.18')
def _(s): # like explaining a watch
    hospital(s,'hosp_bed'); p=bedpop(s,heavy=lambda t:.9,emo='gentle',look=(.6,.1)); y=you_bed(s,emo='gentle',look='down',R=(-3,-20,26,'pinch',0),L=(-3,-20,26,'pinch',0)); y.hold(0,'L',lambda c,a,h,g:(c.translate(-9,-5),oldbill(c,24,a.q['t']*1.8))); y.do('f21:lie',dur=.3,look='pop')
    y.nod('f21:right',1,7); p.do('f21:So',dur=.25,emo='smug',hroll=5); p.nod('f21:So+0.1',2,5); y.do('f21:So+0.3',dur=.3,emo='warm'); ww=lambda t:(lambda a,b,c_:(a,b,c_))(*(0,0,0))
    def h(t):
        a=back((t-s.T('f21:big'))/.3)*(t>s.T('f21:big')); b=back((t-s.T('f21:big#2'))/.3)*(t>s.T('f21:big#2')); d=smooth((t-s.T('f21:right'))/.4); x,y_=s.pock(t); q=clamp(a)*(1-d); return x+150-30*q+60*clamp(b)*q,y_+130-230*q-60*clamp(b)*q,lerp(-.6,-1.1,q),('grip' if q<.4 else 'open' if b>.5 else 'pinch')
    ontop(s,p,[('R',h)]); s.cam(0,.45,.45,1.14); s.cam(0,.43,.45,1.24,dur=s.dur)

@shot('F41','f21:But-0.14')
def _(s):
    hospital(s,'hosp_cu_pop'); p=bedpop(s,emo='gentle',look=(.55,.08),gloss=.6); p.do('f21:costs-0.1',dur=.35,emo='gentle',browa=11,smile=.15,lean=-24,gloss=.9); p.do('f21:say',dur=.4,smile=.4); s.cam(0,.475,.43,1.2); s.cam(0,.475,.42,1.52,dur=s.dur)

@shot('F42','f22-0.24')
def _(s): # the arithmetic, done properly
    hospital(s,'hosp_cu_you',blur=3); y=you_cu(s,emo='gentle',look=(-.1,-.7),tear=.1); y.do(.15,dur=.3,look=(-.2,.15),emo='curious',smile=0); y.do('f22:dollars-0.1',dur=.35,emo='hurt',eye=1.16,look='cam'); s.cam(0,.50,.43,1.3); s.cam(0,.50,.42,1.52,dur=s.dur)

@shot('F43','f22:Five-0.06')
def _(s): # five times, closer every time
    pick(s,'rink_mid','rink_wide',blur=9,fg=False); n=5; st=max(.17,(s.dur-.12)/n); s.light(rim=(1,.45,.8),rim_a=.6,fn=lambda t:dict(dir=(math.cos(t*2.4+2.2),-.55))); a=s.actor('nora',**headat('nora',None,1150,620,1000),yaw=-10,emo='nervous',sweat=0,look='cam',pose='clasp'); a.quiet('f17','f19')
    for i,(e,ex) in enumerate((('nervous',dict(smile=.5,sweat=0)),('worried',dict(smile=.2)),('worried',dict(smile=-.2)),('hurt',dict()),('cry',dict(mopen=.05,tear=.8)))): a.do(i*st,dur=.01,ease='cut',emo=e,hyaw=(-6,7,-3,5,0)[i],hpitch=i*1.5); a.do(i*st,dur=.012,ease='cut',**ex); s.cam(i*st,.50,.47,(1.02,1.18,1.36,1.58,1.9)[i],dur=.01 if i else 0,ease='cut'); s.sfx(i*st,'heartbeat' if i==4 else 'crinkle%d'%(i%4+1),-6)

@shot('F44','f23-0.20')
def _(s):
    hospital(s,'hosp_cu_pop'); p=bedpop(s,at_=MIDP,heavy=lambda t:.9,emo='gentle',look=(.55,.05)); p.do('f23:two-0.05',dur=.25,emo='dry',browa=4,smile=.2); p.do('f23:ask-0.2',dur=.5,look=(.15,.4),emo='warm',gloss=.9); p.do('f23:her+0.2',dur=.5,look=(.55,.05))
    tw=lambda t:smooth((t-s.T('f23:two')+.15)/.25)*(1-smooth((t-s.T('f23:go'))/.35)); ontop(s,p,[('L',lambda t:(s.pock(t)[0]+118,s.pock(t)[1]+118,math.pi+.75,'grip')),('R',lambda t:(lerp(s.pock(t)[0]-118,s.pock(t)[0]-150,tw(t)),lerp(s.pock(t)[1]+118,s.pock(t)[1]-60,tw(t)),lerp(-.75,-1.35,tw(t)),'peace' if tw(t)>.5 else 'grip'))])
    s.cam(0,.47,.47,1.2); s.cam(0,.475,.45,1.36,dur=s.dur)

@shot('F45',"f23:You've-0.14")
def _(s): # one crooked finger at your pocket
    hospital(s,'hosp_bed'); p=bedpop(s,heavy=lambda t:.9,emo='dry',smile=.3,look=(.6,-.1)); y=you_bed(s,emo='hurt',look='pop',tear=.3); k=s.T('f23:phone')
    ontop(s,p,[('L',lambda t:(lambda u:(s.pock(t)[0]+lerp(140,395,u),s.pock(t)[1]+lerp(110,20,u),0,'relax' if u<.35 else 'point'))(back((t-.05)/.3)-.35*smooth((t-k-.7)/.5)))]); y.do(k+.05,dur=.35,look='down'); y.do(k+.5,dur=.5,emo='happycry',look='pop',tear=.4,browa=9); p.do(k+.6,dur=.4,emo='warm'); y.do(k+.45,dur=.4,L=(4,-33,14,'flat',0))
    s.cam(0,.45,.46,1.3); s.cam(0,.45,.47,1.12,dur=s.dur,ease='smooth')

@shot('F46','f23.end+0.12')
def _(s): # the lamp, the line, the two of you
    hospital(s,'hosp_wide'); p=bedpop(s,heavy=lambda t:.8,emo='closed',look=(.2,-.2)); y=you_bed(s,emo='gentle',look='pop',lean=10,R=(4,-22,30,'relax',0)); s.cam(0,.42,.52,1.34); s.cam(0,.44,.51,1.22,dur=max(.6,s.dur)); s.sfx(0,'heart_monitor',-14); s.fade(max(.1,s.dur-.4),s.dur,0,1)
