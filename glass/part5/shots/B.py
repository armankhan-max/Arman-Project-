import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
def extras(s,L):
    for i,(X,Y,yw,sd,to,t1) in enumerate(L):
        k=s.actor('viewer',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo=('neutral','happy','bored')[i%3],speaker=f'X{i}',pose=('pockets','rest','holdR')[i%3])
        if to: k.walk(-.3,t1,to)
        else: idle(k,i,s.dur)
def fourdays(s,t0,per):
    """sun slides across four times"""
    def f(c,t):
        u=(t-t0)/per
        if u<0: return
        i=min(3,int(u)); f_=u-i; a=math.sin(math.pi*clamp(f_)); c.drawRect(sk.Rect.MakeWH(1920,1080),fill(('ffb45a','fff0b0','ffd27a','ff9a6a')[i],.16*a)); x=lerp(2300,-500,clamp(f_)); 
        for d in(0,340): p=poly([(x+d,-20),(x+d+190,-20),(x+d-260,1100),(x+d-520,1100)]); c.drawPath(p,sk.Paint(BlendMode=sk.BlendMode.kPlus,Color=sk.Color(255,226,150,int(56*a))))
    s.prop(f,'screen')
@shot('B01','b01-0.10')
def _(s):   # four whole days of floor around you
    s.plate('oak_long'); s.cx0=9; W0=s.T; D=s.dur; per=(W0('b01:nobody')-.3)/4; y=ty(s,(15.5,.2,0),yaw=0,emo='neutral',look=(0,0)); y.walk(-.2,D+.4,(6.9,.1,0),turn=0); y.do(per*2,dur=.3,emo='gentle'); y.do(per*3+.3,dur=.3,emo='happy',mopen=0,teeth=0); y.wob(0,D,'hyaw',10,.32); extras(s,[(9.5,1.7,20,3,None,0),(8.6,-1.6,-30,12,None,0),(12.2,1.8,10,21,None,0),(11.8,-1.7,-20,34,None,0),(14.8,1.7,10,40,None,0),(14.2,-1.7,-14,46,None,0)]); fourdays(s,0,per)
    [s.sfx(i*per,'clock_ticks' if i==0 else 'whoosh_soft',-14) for i in range(4)]; s.sfx(0,'class_murmur',-10); s.sfx(.1,'footsteps_walk',-6); s.sfx(3.2,'birds_day',-8); ap(s,0,13,.1,1.3,2.6); ap(s,.05,8.5,.1,1.15,1.7,dur=D)
@shot('B02','b02-0.12')
def _(s):   # the other side
    s.plate('oak_long'); s.cx0=9; W0=s.T; D=s.dur; x=W0('b02:crosses')+.05; q=W0('b02:whenever')+.35; y=ty(s,(9.4,-.95,0),yaw=8,emo='gentle',look=(.1,0),order=5); y.walk(-.2,D+.5,(6.6,-.75,0),turn=0); c_=s.actor('chloe',(13.6,-.55,0),yaw=0,emo='smug',look=(0,0)); n=s.actor('sienna',(14.0,.35,0),yaw=0,emo='bored',look=(0,0)); r=bree(s,(14.5,-.1,0),yaw=0,emo='bored'); 
    c_.do(.05,dur=.12,emo='shock',lean=-6,mopen=0); c_.do(.1,dur=.2,pose='clasp'); [k.do(.25,dur=.15,emo='worried') for k in(n,r)]; c_.walk(x,x+1.7,(10.6,1.72,0)); n.walk(x+.15,x+1.8,(11.4,1.75,0)); r.walk(x+.25,x+2.0,(12.2,1.72,0)); [k.do(x+1.7+.1*i,dur=.25,yaw=30,emo='nervous',look=(-.5,0)) for i,k in enumerate((c_,n,r))]; c_.do(x+1.9,dur=.2,pose='hug'); s.sfx(.05,'record_scratch',-16); s.sfx(x,'footsteps_run',-6); s.sfx(0,'class_murmur',-12); y.do(q,dur=.3,look=(-.6,0),hyaw=-14); ap(s,0,12,-.1,1.25,2.5); ap(s,.8,10,.5,1.15,1.95,dur=1.0); ap(s,q,9.4,.5,1.15,2.15,dur=1.4)
@shot('B03','b03-0.12')
def _(s):   # finally
    D=s.dur; W0=s.T; q=W0('b03:finally')-.1; y=cu(s,'oak_mid','tum',x=960,y=1620,ppm=880,blur=7,z0=1.14,z1=1.26,cy=.43,yaw=6,emo='gentle',gl=1,pack=1,look=(.2,.3)); y.do(q,dur=.35,emo='happy',look=(0,0),hroll=6,mopen=0,teeth=0); y.do(q+.1,dur=.4,twist=0,lift=.02); y.touch(q-.1,'R',lambda t:y.bone('chest',t,(-3,2,14)),.35,'flat'); s.prop(lambda c,t:rays(s,300,-60,t,'fff6d8',.30,12,2300)(c,t),'back'); s.prop(lambda c,t:[shine(c,(260+i*310+60*math.sin(t+i))%1920,(900-170*t-i*130)%1080,16+6*math.sin(t*3+i),.5) for i in range(7)],'screen'); s.sfx(q,'breath',2); s.sfx(q+.3,'magic_shimmer',-10); s.sfx(0,'birds_day',-10)
def table(s,mx=.42,y=None): 
    """things on the lunch table"""
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),trayside(c,((-7,lambda c,t:bowls(c,1.5*math.sin(t*2),.9,t,0)),(8,TOAST)),q[2]/100*1.05,t,20,'4f9fe0'),c.restore()))(pk(s,mx,.26,.775)),'top')
def cafe(s,empty=True): kids(s,(1,2))
@shot('B04','b04-0.12')
def _(s):   # wait.
    D=s.dur; W0=s.T; y=cu(s,'caf_cu','tum',x=960,y=1610,ppm=880,blur=2,z0=1.12,z1=1.34,cy=.43,yaw=-6,emo='happy',gl=1,look=(-.3,-.1),mopen=0,teeth=0); q=.12; y.hold(-1,'R',lambda c,a=None,h=None,ang=0:(c.rotate(-30),(lambda g:(c.drawPath(g,stroke(INK,2.4)),c.drawPath(g,fill('c3cbda'))))(limb([(0,10),(0,-14)],[1.,1.2])),c.drawOval(sk.Rect.MakeLTRB(-3,-21,3,-13),stroke(INK,2.4)),c.drawOval(sk.Rect.MakeLTRB(-3,-21,3,-13),fill('dfe5f2')))); y.do(-1,dur=.01,R=(-2,-6,30,'pinch',0)); y.do(q,dur=.22,emo='curious',look=(.6,0),hyaw=10); y.do(1.3,dur=.35,hyaw=-4,look=(.1,-.3),emo='suspicious'); y.do(2.4,dur=.3,emo='worried',look=(.7,-.1),hyaw=16); s.sfx(q,'record_scratch',-14); s.sfx(0,'crowd_murmur',-12); s.sfx(1.4,'dong_low',-8)
@shot('B04b','b04:why-0.70')
def _(s):   # one stool, nobody
    s.plate('caf_table'); s.cx0=0; D=s.dur; W0=s.T; table(s,.55); y=tyl(s,(-.50,.80,0),yaw=22,sit=.40,sitting=1,emo='worried',look=(.7,-.2)); y.touch(-1,'R',(-.70,.42,.80),.01,'flat'); y.touch(-1,'L',(-.30,.42,.80),.01,'flat'); s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),trayside(c,((-9,milk),(5,applei)),q[2]/100*1.05,t,20),c.restore()))(pk(s,.52,.26,.775)),'top'); q=W0('b04:maya'); y.do(q,dur=.3,look=(.8,-.35),hyaw=14); y.do(q+.7,dur=.3,emo='sad'); cafe(s); s.sfx(0,'crowd_murmur',-14); s.sfx(q+.7,'dong_low',-6)
    s.prop(lambda c,t:shine(c,*pk(s,.52,.7,1.2)[:2],260,.25+.15*math.sin(t*4)),'mid',q-.2); ap(s,0,-.25,.6,1.15,1.95); ap(s,.03,.15,.6,1.15,1.62,dur=D)
@shot('B05','b05-0.12')
def _(s):   # Monday: late
    s.plate('caf_lane'); s.cx0=0; D=s.dur; W0=s.T; m=s.actor('maya',(3.4,1.6,0),yaw=-70,emo='nervous',look=(-.5,0),hyaw=28); m.walk(-.5,D-.1,(.75,1.75,0)); m.wob(0,D,'hpitch',4,3); y=tyl(s,(-.55,1.9,0),yaw=38,emo='curious',look='maya'); y.do(.2,dur=.25,R=(24,12,12,'open',0)); y.do(.9,dur=.3,pose='rest',emo='gentle'); cafe(s); s.prop(lambda c,t:[c.drawPath(limb([bpx(m,'head',(14,16+i*7,0))(t)[:2],bpx(m,'head',(20,14+i*9,0))(t)[:2]],[5,3]),fill('8fd3f4')) for i in(0,1)],'mid'); s.sfx(0,'footsteps_run',-2); s.sfx(.2,'clock_ticks',-4); s.sfx(D-.5,'breath',-4); ap(s,0,1.4,1.8,1.05,1.25); ap(s,.03,.5,1.8,1.05,1.45,dur=D)
def bub(c,x,y,w,h,col,side): R(c,x,y,w,h,34,col,5); p=poly([(x+(30 if side<0 else w-30),y+h-6),(x+(-14 if side<0 else w+14),y+h+22),(x+(70 if side<0 else w-70),y+h-4)]); c.drawPath(p,fill(col))
@shot('B06','b06-0.10')
def _(s):   # Tuesday: busy (a brush and a clock)
    s.plate('oak_mid',blur=9,fg=False); D=s.dur; W0=s.T; k=W0('b06:texts')-.05
    def f(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('dff0ff')); c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,-250),fill('4f86d8')); c.save(); c.translate(-120,-312); mayaface(c,t,42); c.restore(); [c.drawCircle(-30+i*34,-312,9,fill('ffffff',.9)) for i in range(3)]
        u=back(clamp(t/.25),1.6); c.save(); c.translate(60,-130); c.scale(u,u); bub(c,-130,-60,230,120,'8fe0a0',1); c.save(); c.translate(-18,4); c.scale(2.1,2.1); d=spline([(-22,8),(-20,18),(20,18),(22,8)],True,.12); c.drawPath(d,stroke(INK,3)); c.drawPath(d,fill('ff8a4a')); b=spline([(-17,6),(-8,-10),(8,-10),(17,6)],True,.17); c.drawPath(b,stroke(INK,3)); c.drawPath(b,fill('ffd23f')); [c.drawCircle(q_,-1,1.8,fill('fff8d8')) for q_ in(-7,0,7)]; c.restore(); c.restore()
        if t>k:
            u=back(clamp((t-k)/.28),1.7); c.save(); c.translate(-20,90); c.scale(u,u); bub(c,-150,-75,270,150,'ffffff',-1); c.save(); c.translate(-80,0); c.rotate(20+10*math.sin(t*9)); g_=limb([(0,48),(0,-10)],[7,8]); c.drawPath(g_,stroke(INK,8)); c.drawPath(g_,fill('e0924a')); b=spline([(-13,-8),(-15,-30),(0,-56),(15,-30),(13,-8)],True,.15); c.drawPath(b,stroke(INK,8)); c.drawPath(b,fill('ff7fa6')); c.restore(); c.save(); c.translate(48,0); c.drawCircle(0,0,44,stroke(INK,8)); c.drawCircle(0,0,44,fill('fff3c8')); c.drawPath(poly([(0,0),(0,-28)],False),stroke(INK,7)); a=t*3; c.drawPath(poly([(0,0),(24*math.cos(a),24*math.sin(a))],False),stroke('e2574c',6)); c.restore(); c.restore()
    hphone(s,f); s.sfx(k,'phone_buzz',0); s.sfx(k,'pop',-2); s.sfx(.02,'message_send',-6); s.cam(0,.52,.48,1.0); s.cam(.02,.52,.50,1.10,dur=D)
@shot('B07','b07-0.45')
def _(s):   # Wednesday: ringing, ringing, the tape reel
    s.plate('oak_mid',blur=9,fg=False); D=s.dur; W0=s.T; k=W0('b07:voicemail')-.12
    def f(c,t):
        v=clamp((t-k)/.12); c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill(mix('4f86d8','5b4a8a',v))); 
        for i in range(3):
            u=((t*1.1+i/3)%1); c.drawCircle(0,-120,95+110*u,stroke('ffffff',9*(1-u),.7*(1-u)*(1-v)))
        c.save(); c.translate(9*math.sin(t*40)*(1-v)*(1 if (t%1.0)<.5 else 0),-120-90*v); c.scale(1-.35*v,1-.35*v); mayaface(c,0,96); c.drawCircle(0,0,97,fill('2a2450',.35*v)); c.restore()
        if v>0:
            u=back(clamp((t-k)/.3),1.7); c.save(); c.translate(0,75); c.scale(u,u); [ (c.drawCircle(g*62,0,44,stroke('ffffff',17)),c.drawPath(poly([(g*62,0),(g*62+30*math.cos(t*4),30*math.sin(t*4))],False),stroke('ffffff',7,.6))) for g in(-1,1)]; c.drawPath(poly([(-62,46),(62,46)],False),stroke('ffffff',17)); c.restore()
        c.drawCircle(0,280,52,stroke(INK,6)); c.drawCircle(0,280,52,fill('ff4a5a')); c.save(); c.translate(0,284); h=spline([(-30,8),(-22,-8),(0,-12),(22,-8),(30,8),(17,12),(12,1),(-12,1),(-17,12)],True,.1); c.drawPath(h,fill('ffffff')); c.restore()
    hphone(s,f,rise=None); [s.sfx(.05+i*1.0,'phone_buzz',-2) for i in range(max(1,int(k)))]; s.sfx(k,'pop',0); s.sfx(k+.1,'dong_low',2); s.sfx(k+.05,'sad_hit',-4); s.shake(k,5,.2); s.cam(0,.52,.50,1.10); s.cam(k,.525,.52,1.42,dur=.35); 
@shot('B08','b08-0.12')
def _(s):   # cold
    s.plate('caf_table'); s.cx0=-1.2; D=s.dur; W0=s.T; q=W0('b08:drops')-.05; y=tyl(s,(-.50,.80,0),yaw=8,sit=.40,sitting=1,emo='worried',look=(0,-.7)); y.do(-1,dur=.01,R=(-6,-14,26,'grip',0),L=(-8,-26,24,'relax',0)); y.hold(-1,'R',phonep(.9)); y.do(q,dur=.18,emo='scared',look=(0,0),lean=4); y.touch(q+.1,'L',lambda t:y.bone('chest',t,(0,-26,14)),.25,'flat'); y.tremble(q,D+1,.6); cafe(s); table(s,.55); cold(s,q,.34); hush(s,q,.5,.5,.45); 
    s.prop(lambda c,t:(lambda b,u:c.drawCircle(b[0],b[1]+b[2]*.42*u*u,b[2]*.045*(1+.5*u),fill('8fd3ff',.9*(1-u)*(u>0))))(bpx(y,'neck',(0,-6,15))(t),clamp((t-q)/.55)),'mid'); s.sfx(q,'dong_low',4); s.sfx(q+.1,'heartbeat',5); s.sfx(q+.75,'heartbeat',5); ap(s,0,-.5,.7,1.15,1.6); ap(s,.03,-.5,.7,1.18,1.8,dur=q); ap(s,q,-.5,.7,1.24,2.5,dur=.5)
@shot('B09','b09-0.12')
def _(s):   # the tray stays, you don't
    s.plate('caf_lane'); s.cx0=0; D=s.dur; W0=s.T; g=W0('b09:sprint')-.22; y=tyl(s,(-.6,1.9,0),yaw=10,sit=.46,sitting=1,emo='scared',look=(.5,0)); at3(s,-.6,2.0,.46,lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(-17,-4,17,4),stroke(INK,3)),c.drawOval(sk.Rect.MakeLTRB(-17,-4,17,4),fill('ffc23d')),(lambda p:(c.drawPath(p,stroke(INK,3)),c.drawPath(p,fill('8f99c0'))))(poly([(-3,4),(3,4),(3,44),(-3,44)]))),'back'); cafe(s)
    TX=lambda t:lerp(0,.28,clamp((t-.12)/.3)); B=lambda t:bpx(y,'chest',(0,-24,30))(min(t,.12))
    y.do(-1,dur=.01,R=(6,-26,32,'flat',0),L=(6,-26,32,'flat',0)); y.do(.12,dur=.28,sitting=0,lean=12); y.do(.2,dur=.2,pose='rest',emo='determined'); y.walk(g-.28,D+.35,(6.4,1.6,0),run=True); y.do(g-.1,dur=.1,lean=15,hyaw=-22)
    def tr(c,t):
        u=clamp((t-.12)/.42); x0,y0,p=pk(s,-.6,1.72,.86); x1,y1,_=pk(s,-1.25,1.55,.03); x=lerp(x0,x1,u); yy=lerp(y0,y1,u*u)-60*math.sin(math.pi*u); c.save(); c.translate(x,yy); c.rotate(-26*math.sin(math.pi*u)); c.scale(p/100,p/100); trayside(c,items=((-9,milk),(6,applei)),t=t); c.restore()
    s.prop(tr,'mid'); s.sfx(.54,'clang',0); s.sfx(.56,'clink',-4); s.sfx(g,'footsteps_run',2); s.sfx(g,'whoosh_fast',-4); [s.prop(lambda c,t,i=i:dust(c,*pk(s,-.4+i*1.1,1.8,.03)[:2],t-g-.18*i,36,7,'ffffff') if t>g+.18*i else None,'mid') for i in range(5)]; speed(s,.4,.5,g+.2,D,a=.35); ap(s,0,-.6,1.8,1.0,1.7); ap(s,g-.2,-.2,1.8,1.05,1.45,dur=.3); ap(s,g+.1,3.4,1.8,1.05,1.40,dur=D-g,ease='in')
@shot('B09b','b09:art-0.25')
def _(s):   # down the long hall ... and the sound
    s.plate('oak_long'); s.cx0=9; D=s.dur; W0=s.T; k=W0('b09:riiiip')-.03; y=tyl(s,(13.2,.1,0),yaw=0,emo='determined',look=(0,0)); y.walk(-.4,D+.1,(6.6,.1,0),run=True); y.do(0,dur=.1,lean=12); y.do(k+.05,dur=.08,emo='shock',mopen=0); extras(s,[(9.6,1.75,24,3,None,0),(11.8,-1.7,-20,34,None,0)]); speed(s,.5,.42,0,k,a=.5); rip(s,k,.38); s.sfx(0,'footsteps_run',4); s.sfx(k,'rip_paper',8); s.sfx(k+.05,'record_scratch',-10); s.shake(k,16,.4); ap(s,0,11,.1,1.2,2.2); ap(s,.02,8.4,.1,1.15,1.95,dur=D)
