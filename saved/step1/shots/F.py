import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
@shot('F01','f01-0.10')
def _(s):   # this morning, on the edge of the bed
    s.plate('bedroom_wide'); morning(s); sunbeam(s); W0=s.T; D=s.dur; y=you(s,(-.85,2.05,0),sit=.55,yaw=24,emo='worried',look=(-.2,-.9),order=5,pack=1,bndl=.4); y.do(-1,dur=.01,lean=17,pose='knees',fRf=10,fRu=5,fRp=-10); y.do(.7,dur=.25,emo='sad'); y.do(.35,dur=.35,fRu=12,fRf=16); s.sfx(0,'birds_day',-6); s.sfx(.3,'sigh_cloth',-2); cm(s,0,-.8,2,.82,1.55); cm(s,.02,-.85,2,.62,2.1,dur=D,ease='smooth')
@shot('F01b','f01:exactly-0.12')
def _(s):   # twenty-four lights, ten dollars each
    s.plate('bedroom_wide',blur=14); morning(s); W0=s.T; D=s.dur; a=W0('f01:two')-.05; b=W0('f01:left')+.05; lv=lambda t:clamp((t-a)/(b-a)); F=lambda t:max(0,1-abs(t-b-.05)/.35)
    s.prop(lambda c,t:(c.translate(960,545),counter(c,lv(t),t,F(t),1.16+.05*t,hot='ffb52e')),'screen'); [s.sfx(a+(b-a)*(i+1)/24,'beep',-9+i*.12) for i in range(24)]; s.sfx(b+.05,'coin_ding',4); s.sfx(b+.05,'thump',0); s.shake(b+.05,8,.25)
@shot('F02','f02-0.10')
def _(s):   # that's it
    s.plate('kitchen_am',blur=8,fg=False); s.light(tint=(1.03,1.0,.97),shade=(.84,.77,.84)); W0=s.T; D=s.dur; k=W0('f02:it'); y=you(s,px=(1130,1960),ppm=980,yaw=8,emo='worried',look=(0,-.8),pack=1); y.do(k,dur=.2,look='cam',emo='dry',sh=5); y.do(k+.35,dur=.35,sh=-2,emo='tired'); s.sfx(k+.2,'breath',3); s.cam(0,.49,.47,1.16); s.cam(.02,.49,.47,1.30,dur=D,ease='lin')
@shot('F02b','f02:Two-0.10')
def _(s):   # the whole day, laid out in dollars
    s.plate('street_wide'); W0=s.T; D=s.dur; Y=1.35; X=lambda i:-4.7+.62*i; q=lambda i:.10+.075*i
    for i in range(23): decal(s,X(i),Y+.10*(-1)**i,lambda c,t,i=i:(lambda k:(c.scale(k,k),c.drawOval(sk.Rect.MakeLTRB(-34,-20,34,20),fill('ffb52e',.30,blur=6)),PR.bill(c,1,50,ink=2.0)) if k>.01 else None)(pop(t,q(i),.22)),rot=9*(-1)**i); (s.sfx(q(i),'pop',-9) if i%2==0 else None)
    y=you(s,(-5.3,Y,0),yaw=70,emo='worried',look=(.7,0),order=5,pack=1,bndl=.4); y.do(.5,dur=.3,look=(.9,.1),emo='scared'); s.sfx(0,'car_pass',-8); s.sfx(0,'whoosh_soft',1); y.do(1.9,dur=.25,sh=5)
    cm(s,0,-4.2,Y,.95,2.35); cm(s,.35,1.9,Y,1.5,1.25,dur=D-.35,ease='smooth')
@shot('F03','f03-0.10')
def _(s):   # to school
    s.plate('front_wide'); W0=s.T; D=s.dur; y=you(s,(-1.6,.0,0),yaw=78,emo='determined',look=(.5,0),order=5,pack=1,bndl=.4); y.walk(-.3,D+.3,(.3,.0,0),swing=.6); feewalk(s,y,.12,3,.36,d=.34,w=30); walkers(s,((-3.2,1.6,1,34),(2.9,1.9,-1,52),(-.6,2.2,1,21)),D,sp=1.1); [setattr(a,'order',1) for a in s.actors[1:]]; s.cx0=0; leaves(s,6,6); s.sfx(0,'birds_day',-8); cm(s,0,-1.0,.0,.95,1.65); cm(s,.02,-.3,.0,1.0,1.8,dur=D,ease='lin')
@shot('F03b','f03:get#2-0.10')
def _(s):   # and home again
    s.plate('shed_yd',grade=dict(tint=(1.10,.86,.74),sat=1.05)); s.light(tint=(1.06,.90,.84)); W0=s.T; D=s.dur; y=you(s,(-1.55,-.9,0),yaw=78,emo='tired',look=(.4,-.3),order=5,pack=1,bndl=.18); y.walk(-.3,D+.3,(.35,-.9,0),swing=.4); y.do(-1,dur=.01,lean=8); feewalk(s,y,.12,3,.36,d=.34,w=26); s.sfx(0,'cicadas_evening',-5); cm(s,0,-.5,-.9,1.05,1.35); cm(s,.02,.15,-.9,1.05,1.45,dur=D,ease='lin')
def blanket(s,a):
    def f(c,t):
        g=lambda X,Y,Z:s.project(X,Y,Z); br=.012*math.sin(t*2.2); top=[g(-1.86,2.22,.60+br),g(-1.66,2.16,.68+br),g(-1.36,2.10,.67+br),g(-1.14,2.02,.56)]; bot=[g(-1.02,1.95,.26),g(-1.13,1.92,.20),g(-1.27,1.92,.25),g(-1.42,1.90,.19),g(-1.58,1.92,.25),g(-1.74,1.94,.20),g(-1.92,2.05,.28)]
        p=spline(top+bot,True,.15); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill('5f9aa6')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
        for i in range(6): x=top[0][0]+i*62; c.drawPath(poly([(x,top[0][1]-90),(x-26,bot[0][1]+60)],False),stroke('8fc4c8',6,.75))
        for j in range(3): yy=top[0][1]+30+j*66; c.drawPath(spline([(top[0][0]-60,yy),((top[0][0]+top[3][0])/2,yy+10),(top[3][0]+80,yy+14)],False),stroke('437c8c',5,.7))
        q=sk.Path(p); q.offset(-10,-14); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(p,fill('2d3f80',.38)); c.restore()
    s.prop(f,'mid')
@shot('F04','f04-0.10')
def _(s):   # Lily
    s.plate('bedroom_wide'); W0=s.T; D=s.dur; c1=.55; c2=1.55; s.light(tint=(.98,.93,1.0)); l=lily(s,(-1.62,2.25,0),sit=.62,yaw=48,emo='tired',look=(.6,.2),order=3); l.do(-1,dur=.01,lean=-6,blush=1,pose='lap',fwd=30,flift=10)
    for k in(c1,c1+.28,c2,c2+.26): l.do(k,dur=.07,ease='out',lean=9,hpitch=12,emo='closed',mopen=.45,R=(-11,8,26,'fist',0)); l.do(k+.10,dur=.14,lean=-2,hpitch=2,mopen=.0); s.sfx(k,'sad_hit' if 0 else 'breath',0); s.sfx(k,'thump',-9)
    l.mcap=.7; l.do(c1+.55,dur=.25,emo='tired',R=(-5,-38,24,'relax',0),look=(.7,.2)); l.do(c2+.5,dur=.2,emo='gentle',look=(.7,.2),R=(-5,-38,24,'relax',0)); blanket(s,l)
    y=you(s,(-.42,1.78,0),sit=.50,yaw=-52,emo='worried',look=(-.7,-.15),order=6,bndl=.4); y.do(-1,dur=.01,pose='knees'); y.do(.75,dur=.01); y.touch(.80,'R',lambda t:l.bone('head',t,(12,16,12)),.32,'flat'); y.do(.85,dur=.3,emo='gentle',lean=8); y.wob(1.2,D,'side',1.2,1.4)
    s.sfx(0,'clock_ticks',-3); cm(s,0,-1.05,2,.95,1.7); cm(s,.02,-1.10,2,.98,2.0,dur=D,ease='lin')
@shot('F04b',"f04:Lily's-0.02")
def _(s):   # the last drop
    s.plate('bedroom_cu'); W0=s.T; D=s.dur
    def b(c,t):
        w=14*math.sin(t*24)*(1-smooth((t-.45)/.2)); c.save(); c.translate(1180,560); c.rotate(164+w); vic(c,0,120,14.); c.restore(); bighand(c,s.getlight(t),1250+w*1.4,560,16,196+w,'grip','R')
        u=(t-.28)/.42
        if u>0: yy=890+520*u*u; c.drawCircle(1140,yy,15,stroke(INK,9)); c.drawCircle(1140,yy,15,fill('ff9a3c')); c.drawCircle(1135,yy-5,4,fill('ffffff',.9))
    s.prop(b,'mid'); [s.sfx(.05+.13*i,'clink',-4) for i in range(3)]; s.sfx(.30,'drip1',5); s.cam(0,.51,.50,1.15); s.cam(.02,.51,.52,1.25,dur=D,ease='lin')
@shot('F05','f05-0.05')
def _(s):   # the pharmacy
    s.plate('corner_wide'); W0=s.T; D=s.dur; e=W0('f05:Elm')-.05; px_=(1026,208)
    def sg(c,t):
        x,yy=px_; g=.75+.25*math.sin(t*5); R(c,x-352,yy-92,704,184,26,'fff8ea',7); 
        for sc,col in((1.,INK),(.86,'2fb56a')): w,h=30*sc+ (0 if sc<1 else 2),74*sc; pa=poly([(x-w,yy-h),(x+w,yy-h),(x+w,yy-w),(x+h,yy-w),(x+h,yy+w),(x+w,yy+w),(x+w,yy+h),(x-w,yy+h),(x-w,yy+w),(x-h,yy+w),(x-h,yy-w),(x-w,yy-w)]); c.drawPath(pa,fill(col))
        glow(c,x,yy,190,'7fffb0',.42*g)
        for d in(-1,1): vic(c,x+d*215,yy+52,3.5)
    s.prop(sg,'back'); wx,wy=s.project(-1.35,3.0,1.05); s.prop(lambda c,t:(lambda k:(glow(c,wx,wy-60,170*k,'ffe9a0',.8*k),vic(c,wx,wy+30+6*math.sin(t*4),5.2*k),[PR.sparkle(c,wx+95*math.cos(t*2+i*2.1),wy-50+80*math.sin(t*2+i*2.1),18,1,'fff3b0') for i in range(3)]) if k>.02 else None)(pop(t,e,.3)),'back')
    y=you(s,(.75,.9,0),yaw=-142,emo='worried',look=(-.3,.2),order=5,pack=1,bndl=.4); y.do(e+.15,dur=.35,yaw=-58,emo='gentle',look=(-.5,.1)); s.cx0=-1; leaves(s,6,9); s.sfx(0,'shop_bell',0); s.sfx(e,'magic_shimmer',-4); cm(s,0,-.5,2,1.55,1.05); cm(s,.02,-.55,2,1.35,1.35,dur=D,ease='lin')
@shot('F06','f06-0.10')
def _(s):   # into the hallway
    s.plate('oak_long'); W0=s.T; D=s.dur; y=you(s,(-.75,.05,0),yaw=180,emo='neutral',order=5,pack=1,bndl=.4); y.walk(-.25,D+.5,(1.0,.0,0),swing=.6); s.sfx(0,'doors_swing',2); s.sfx(.1,'footsteps_walk',3); [(flashb(y,.2+.42*i,.2),s.sfx(.2+.42*i,'beep',-3)) for i in range(3)]
    t_=tessa(s,(7.2,.75,0),yaw=40,emo='smug',pose='crossed',order=0); a=s.actor('h1',(5.5,-.75,0),cast=crowd_look(34),yaw=0,emo='happy',speaker='NOBODY',order=1); a.walk(-.2,D+.6,(3.6,-.8,0)); b=s.actor('h2',(6.6,-.45,0),cast=crowd_look(52),yaw=0,emo='nervous',speaker='NOBODY',order=0); b.walk(-.2,D+.6,(4.9,-.55,0))
    s.cam(0,.5,.52,1.10); s.cam(.02,.48,.50,1.32,dur=D,ease='lin')
@shot('F07','f07-0.10')
def _(s):   # Tessa
    s.plate('oak_lkm'); W0=s.T; D=s.dur; t_=tessa(s,(10.2,1.45,0),yaw=-18,emo='bored',look=(.0,-.7),pose='crossed',order=4); t_.do(-1,dur=.01,rot=-6,fLf=10,fLp=14); t_.wob(0,D,'fLp',9,2.2)
    y=you(s,(8.55,-.05,0),yaw=122,emo='worried',look=(.5,0),order=9,pack=1,bndl=.4); y.walk(-.3,.35,(8.85,.05,0)); y.do(.35,dur=.2,yaw=118); y.flinch(.55); s.sfx(.05,'footsteps_walk',0); s.sfx(.5,'shoe_squeak',-2); s.sfx(.3,'heartbeat',4); cm(s,0,9.55,1.0,1.0,1.10); cm(s,.02,9.7,1.0,1.05,1.26,dur=D,ease='lin')
@shot('F07b','f07:waiting-0.05')
def _(s):   # and she has been waiting
    s.plate('oak_lkm',blur=7); W0=s.T; D=s.dur; k=W0('f07:lockers')-.35; t_=tessa(s,px=(1160,2010),ppm=1000,yaw=-26,hyaw=-14,emo='bored',look=(-.2,-.9)); t_.do(-1,dur=.01,pose='crossed',hpitch=10); t_.do(.18,dur=.45,hyaw=16,hpitch=0,look=(0,0)); t_.do(k,dur=.28,emo='smug',browd=8); t_.do(k+.05,dur=.35,smile=.95,skew=.8,lean=5); t_.blinks=[.25]
    s.sfx(.1,'whoosh_soft',2); s.sfx(k,'dong_low',2); s.sfx(k+.45,'heartbeat',6); s.sfx(D-.42,'beep_low',4); s.light(rim=(1,.8,.9)); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,500),1150,[fill('14083c',0).getColor(),fill('14083c',.62*smooth(t/1.2)).getColor()],[.35,1]))),'screen'); s.cam(0,.5,.46,1.12); s.cam(.02,.5,.455,1.42,dur=D,ease='smooth')
