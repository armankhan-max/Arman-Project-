import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from D import upcu,lockfeet
CX,CY=.0,-2.7
def kneelz(s,at=(-.42,-2.15),yaw=-24,t=-1,**k):
    z=zo(s,(at[0],at[1],0),yaw=yaw,sit=.36,order=3,**k); floorpose(z,t,'kneel'); z.do(-1,dur=.01,hyaw=-6); return z
@shot('E01','e01-0.10')
def _(s):   # Zoe
    z=pcu(s,'zoe','elm_rev',x=PW/2,y=1900,ppm=960,yaw=0,emo='worried',look=(0,-.5),z0=1.6,z1=1.32); mq(z); z.do(-1,dur=.01,hpitch=10); z.do(.10,dur=.2,browh=3); s.sfx(0,'whoosh_fast',2); s.sfx(.08,'dong',0); flash(s,0,.5,.12); drips(s,[bpx(z,'head',(g*20,-6,8)) for g in(-1,1)]+[bpx(z,'head',(0,-24,12))],0,s.dur,.22,None,'mid',.012,2,'cfe6ff')
@shot('E02','e02-0.10')
def _(s):   # head to toe
    s.plate('elm_rev',blur=5,fg=False); rain3(s,160,.55); W0=s.T; D=s.dur; z=zo(s,px=(PW/2,1240),ppm=760,yaw=-8,emo='worried',look=(-.1,-.5),order=4); z.do(-1,dur=.01,wet=1.,sh=3,R=(6,-38,6,'grip',0),L=(4,-32,14,'grip',0)); z.hold(-1,'R',BAG(.9)); z.hold(-1,'L',B20(22)); mq(z); z.wob(0,D,'sh',4,1.9); drips(s,[bpx(z,b,(0,-4,6)) for b in('wrR','wrL','head','knR','knL')],0,D,.20,lambda x,p:1250,'mid',.011,3,'cfe6ff'); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(PW/2-420,1190,PW/2+420,1300),fill('8fb0dc',.55)),'back'); an=bpx(z,'head')(0); s.sfx(.1,'drip1',2); s.sfx(.5,'drip2',2); s.sfx(.9,'drip3',2); s.cam(0,PW/2,an[1]+60,1.7); s.cam(.05,PW/2,1040,1.7,dur=D)
@shot('E02b','e02:breathing-0.10')
def _(s):   # out of breath
    z=pcu(s,'zoe','elm_rev',yaw=-14,emo='worried',look=(-.2,-.5),z0=1.2,z1=1.3); D=s.dur; z.do(-1,dur=.01,lean=10); z.wob(0,D+.2,'sh',7,1.9); z.wob(0,D+.2,'bob',4,1.9); z.mcap=.35; mq(z); q=(.12,.66,1.18)
    def f(c,t):
        for k in q:
            u=(t-k)/.6
            if 0<u<1: x,y,p=bpx(z,'head',(-3,-14,28))(k); dust(c,x-150*u,y-40*u,u,130,6,'ffffff',int(k*9))
    s.prop(f,'front'); [s.sfx(k,'breath',3) for k in q]
@shot('E03','e03-0.10')
def _(s):   # your bag
    s.plate('elm_rev',blur=5,fg=False); rain3(s,140,.55); W0=s.T; D=s.dur; k=W0('e03:backpack')-.15; z=zo(s,px=(PW*.46,1560),ppm=900,yaw=-10,emo='worried',look=(-.3,-.5),order=4); mq(z); z.do(-1,dur=.01,wet=1.,R=(10,-40,6,'grip',0),L=(4,-34,8,'relax',0)); z.hold(-1,'R',BAG(1.)); z.do(k,dur=.3,ease='back',R=(18,-6,30,'grip',0),look=(-.6,-.2)); z.wob(0,D,'sh',4,1.8); s.sfx(k,'sigh_cloth',1); s.cam(0,.46,.60,1.15); s.cam(.02,.44,.58,1.3,dur=D)
@shot('E03b','e03:crumpled-0.12')
def _(s):   # twenty
    s.plate('elm_rev',blur=11,fg=False); rain3(s,130,.55); D=s.dur; hand=lambda t:(1420+5*math.sin(t*27),860+340*(1-smooth(t/.25))); s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0]-330,q[1]-90),c.rotate(-9+2*math.sin(t*19)),crumple(c,20,900,2,1.,13),c.restore(),bighand(c,s.getlight(t),q[0]+120,q[1]+40,25,196,'pinch','R',sleeve='2f8f97',who='sienna')))(hand(t)),'mid'); drips(s,[lambda t:(hand(t)[0]-560,hand(t)[1]+90,900),lambda t:(hand(t)[0]-200,hand(t)[1]+110,900)],.2,D,.3,None,'front',.012,4,'cfe6ff'); s.sfx(.05,'crinkle2',2); s.sfx(.5,'drip1',2); s.cam(0,.47,.55,1.05); s.cam(.02,.47,.55,1.18,dur=D)
@shot('E04','e04-0.10')
def _(s):   # and three steps back
    elm(s,'side',150,.55,cx=1.4,cy=CY,w=4,d=1.); W0=s.T; D=s.dur; y=lying(s,'tired',at=(-.4,CY)); z=zo(s,(1.35,-2.2,0),yaw=-62,hyaw=12,emo='worried',look=(-.6,-.5),order=4); mq(z); z.do(-1,dur=.01,R=(6,-38,6,'grip',0),L=(4,-32,14,'grip',0)); z.hold(-1,'R',BAG(.9)); z.hold(-1,'L',B20(22)); t_=te(s,(3.35,-1.75,0),yaw=-56,hyaw=10,emo='worried',look=(-.6,-.4),order=3); t_.do(-1,dur=.01,sh=5,R=(-6,-30,16,'grip',0),L=(-6,-30,16,'grip',0)); k=W0('e04:three')-.1; [s.prop(lambda c,t,i=i:(lambda u,q:c.drawPath(poly([(q[0]-q[2]*.2*u,q[1]),(q[0]+q[2]*.2*u,q[1])],False),stroke('ffd23f',11,.95)) if u>0 else None)(back(clamp((t-k-.14*i)/.15)),pk(s,1.95+i*.5,-2.05,0)),'back') for i in range(3)]; [s.sfx(k+.14*i,'pop',-6) for i in range(3)]; cm(s,0,.9,CY,.80,1.55); cm(s,.3,2.3,-2.2,.95,1.95,dur=D*.8)
@shot('E04b','e04:Tessa-0.10')
def _(s):   # pale
    t_=pcu(s,'tessa','elm_rev',yaw=-14,emo='worried',look=(-.3,-.3),z0=1.18,z1=1.38); t_.do(-1,dur=.01,sh=6,smile=-.2); D=s.dur; t_.tremble(0,D+.2,.5); drips(s,[bpx(t_,'head',(g*20,-8,8)) for g in(-1,1)],0,D,.3,None,'mid',.011,2,'cfe6ff'); s.prop(lambda c,t:c.drawRect(SCREEN,fill('b8d0ff',.12)),'screen'); s.sfx(.3,'heartbeat',2)
@shot('E05','e05-0.10')
def _(s):   # her eyes go down
    t_=pcu(s,'tessa','elm_rev',yaw=-6,emo='shock',look=(-.1,-.1),z0=1.42,z1=1.62,cy=.47); W0=s.T; D=s.dur; t_.do(.12,dur=.2,look=(-.15,-.95),hpitch=8); mq(t_); s.light(fn=lambda t:dict(rim=(1,.45,.5))) if 0 else None; s.prop(lambda c,t:(glow(c,PW/2,1330,900,RED,.20+.16*math.sin(t*9))),'front'); s.sfx(.15,'heartbeat',4)
@shot('E05b','e05:ZERO-0.12')
def _(s):   # zero
    cnt(s,'elm_low',0,None,z0=1.0,z1=1.2,blink=1); [s.sfx(.05+i*.40,'beep_low',4) for i in range(3)]; s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.13+.13*math.sin(t*15))),'screen'); s.shake(.05,8,.2)
@shot('E05c','e05:in-0.10')
def _(s):   # the middle of the crosswalk
    elm(s,'wide',160,.55,cx=0,cy=CY,w=5,d=2.5); D=s.dur; y=lying(s,'tired',at=(-.5,-2.7)); z=zo(s,(1.0,-2.3,0),yaw=-60,emo='worried',look=(-.6,-.5),order=4); mq(z); z.do(-1,dur=.01,R=(6,-38,6,'grip',0)); z.hold(-1,'R',BAG(.9)); t_=te(s,(2.6,-1.9,0),yaw=-56,emo='worried',look=(-.6,-.4),order=3); t_.do(-1,dur=.01,R=(-6,-30,16,'grip',0),L=(-6,-30,16,'grip',0)); beep(s,y,.3,-2,low=1); beep(s,y,1.0,-2,low=1); cm(s,0,0,-2.2,.7,1.75); cm(s,.02,0,-1.9,.7,1.4,dur=D)
@shot('E06','e06-0.10')
def _(s):   # onto her knees
    elm(s,'side',160,.55,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; k=W0('e06:knees')-.05; y=lying(s,'tired',look=(-.3,0)); z=zo(s,(.55,-2.2,0),yaw=-56,emo='worried',look=(-.5,-.6),order=3,sit=.36,sitting=0); mq(z); z.do(-1,dur=.01,L=(2,-26,18,'grip',0)); z.hold(-1,'L',B20(20)); z.do(-.1,dur=k-.08,at=(-.25,-2.2,0)); floorpose(z,k-.10,'kneel',.14,'grav'); z.do(k+.1,dur=.2,lean=24,R=(4,-24,26,'open',0),L=(0,-24,26,'grip',0)); mq(z,k); splashes(s,((k+.03,lambda t:pk(s,-.3,-2.35,.02),2.8,40,-90,75),),'front','cfe6ff',1.4); s.sfx(k+.03,'splash',4); s.sfx(k+.03,'thump',2); s.shake(k+.03,11,.25); s.prop(lambda c,t:c.drawOval((lambda q:sk.Rect.MakeLTRB(q[0]-q[2]*.7,q[1]-q[2]*.12,q[0]+q[2]*.7,q[1]+q[2]*.14))(pk(s,-.3,-2.2,0)),fill('8fb0dc',.55)),'back'); cm(s,0,.2,CY,.80,1.8); cm(s,k,-.1,CY,.62,2.15,dur=.12,ease='out'); cm(s,k+.14,-.1,CY,.6,2.35,dur=D)
@shot('E07','e07-0.10')
def _(s):   # hands that will not hold still
    s.plate('elm_low',blur=11,fg=False); rain3(s,130,.55); D=s.dur; H=lambda t,g:(PW/2+g*400+13*math.sin(t*41+g)+6*math.sin(t*67),790+260*(1-smooth(t/.22))+10*math.sin(t*53+g*2)); s.prop(lambda c,t:(c.save(),c.translate(PW/2+10*math.sin(t*44),560+260*(1-smooth(t/.22))+8*math.sin(t*51)),c.rotate(3.5*math.sin(t*47)),crumple(c,20,760,3,1.2,12),c.restore(),[bighand(c,s.getlight(t),*H(t,g),24,-90-g*52,'pinch','R' if g>0 else 'L',sleeve='2f8f97',who='sienna') for g in(-1,1)]),'mid'); s.prop(lambda c,t:[c.drawPath(spline([(PW/2+g*(640+40*j),600+i*34+8*math.sin(t*40+i)) for i in range(7)],False,.2),stroke('ffffff',9,.75)) for g in(-1,1) for j in(0,1)],'mid') if 0 else None; drips(s,[lambda t:(H(t,1)[0],H(t,1)[1]+120,900),lambda t:(H(t,-1)[0],H(t,-1)[1]+120,900)],0,D,.25,None,'front',.012,4,'cfe6ff'); s.sfx(.05,'crinkle_100',3); s.sfx(.4,'heartbeat',3); s.sfx(1.2,'heartbeat',3); s.cam(0,.5,.52,1.05); s.cam(.02,.5,.52,1.2,dur=D)
@shot('E07b','e07:push-0.12')
def _(s):   # miss, miss, in
    s.plate('elm_low',blur=14,fg=False); W0=s.T; D=s.dur; k=W0('e07:slot')-.08; SX,SY=960,600; K=[(0,560),(.30,250),(.48,330),(.80,238),(1.0,330),(k-.05,200),(k,150),(k+.42,-560),(9,-560)]
    def bx(t):
        for (a,u),(b,v) in zip(K,K[1:]):
            if t<b: return lerp(u,v,smooth((t-a)/(b-a)))
        return K[-1][1]
    def f(c,t):
        c.save(); c.translate(SX,SY); slotband(c,t); j=(9*math.sin(t*43) if t<k else 2*math.sin(t*43)); off=(-120 if t<.40 else 105 if t<.95 else 0); off=lerp(-120,105,smooth((t-.34)/.3)) if t<.8 else lerp(105,0,smooth((t-.95)/.35)); x=bx(t); W_=640; c.save(); c.clipRect(sk.Rect.MakeLTRB(6,-900,3000,900)); c.translate(x+W_/2,-10+off+j); c.rotate(90*0+2*math.sin(t*39)*(t<k)); crumple(c,20,W_,4,.8,12); c.restore(); q=smooth((t-k-.30)/.25); bighand(c,s.getlight(t),x+W_*.86+190+500*q,30+off+j,24,184,'pinch','R',sleeve='2f8f97',who='sienna'); c.restore()
    s.prop(f,'screen'); rain3(s,80,.4,far=0); s.sfx(.30,'thump',-4); s.sfx(.82,'thump',-4); s.sfx(k,'whoosh_soft',2); s.sfx(k+.12,'crinkle1',3); s.sfx(k+.40,'coin_ding',3); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.12,dur=D)
