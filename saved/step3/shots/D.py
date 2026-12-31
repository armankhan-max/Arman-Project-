import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
CX,CY=.0,-2.7
def upcu(s,emo='hurt',ppm=1100,rot=64,plate='elm_top',z0=1.0,z1=1.14,blur=5,**k):
    """her face from straight above, on the wet road"""
    s.plate(plate,blur=blur,fg=False); y=me(s,px=(PW/2,PH/2),ppm=ppm,yaw=0,emo=emo,bndl=0,order=5,**k); r=math.radians(rot); y.shadow=0; y.px=(PW/2-ppm*1.28*math.sin(r),PH*.47+ppm*1.28*math.cos(r)); y.do(-1,dur=.01,rot=rot,wet=.8); mq(y); s.cam(0,.5,.5,z0); s.cam(.02,.5,.5,z1,dur=s.dur,ease='lin'); return y
def lockfeet(s,plate='elm_low',topen=1e9,sc=1.6,lv=0.,rn=110):
    s.plate(plate,blur=8,fg=False); (rain3(s,rn,.5) if rn else None); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,900,PW,PH),fill('474d6c')),c.drawRect(sk.Rect.MakeLTRB(0,900,PW,920),fill('6d7599')),[c.drawOval(sk.Rect.MakeLTRB(x,1000+i*70,x+w,1030+i*74),fill('8fa6d0',.45)) for i,(x,w) in enumerate(((120,620),(1500,620),(760,520)))]),'back'); y=me(s,px=(860,900),ppm=1150,yaw=-20,bndl=lv,order=3); y.shadow=0; y.do(-1,dur=.01,rot=90,wet=.9); lockon(s,y,'R',-9,topen,sc=sc); return y
@shot('D01','d01-0.10')
def _(s):   # from above
    s.plate('elm_top'); s.cx0=0; rain3(s,120,.5,0,-2.7); D=s.dur; ppm=560; y=me(s,px=(PW/2-ppm*.74,PH*.50),ppm=ppm,yaw=0,emo='tired',look=(0,.2),bndl=0,order=5); y.shadow=0; y.do(-1,dur=.01,rot=90,wet=.8,R=(30,-8,4,'open',0),L=(30,-8,4,'open',0),fRf=0); lockon(s,y,'R',-9,sc=1.3); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(PW/2-560,PH/2-230,PW/2+560,PH/2+250),fill('8fb0dc',.30,blur=30)),'back'); y.wob(0,D,'sh',2.5,1.1); s.sfx(.2,'heartbeat',4); s.sfx(1.1,'heartbeat',3); s.cam(0,.5,.5,1.55,rot=-7); s.cam(.02,.5,.5,1.12,dur=D,rot=5)
@shot('D01b','d01:you-0.10')
def _(s):   # she heaves, the lock holds
    elm(s,'side',160,.55,cx=0,cy=CY,w=3,d=1.); D=s.dur; y=lying(s,'hurt'); y.do(-1,dur=.01,hyaw=-10); k=.12; body(y,k,72,(CX-.03,CY,.30),.30,'out'); body(y,k+.52,90,(CX,CY,.17),.14,'grav'); y.do(k,dur=.3,R=(12,-34,20,'fist',0),L=(12,-34,20,'fist',0),emo='determined'); y.tremble(k+.2,k+.5,1.2); mq(y,k); y.do(k+.55,dur=.1,emo='tired',R=(20,-26,8,'relax',0),L=(20,-26,8,'relax',0)); mq(y,k+.56); arcs(s,bpx(y,'anR',(0,-5,3)),k+.1,k+.6,1.5); splashes(s,((k+.66,lambda t:pk(s,.6,CY-.2,.02),1.9,20,-90,75),),'front','cfe6ff',1.2); s.sfx(k+.05,'metalcreak',4); s.sfx(k+.3,'clang',-2); s.sfx(k+.66,'splash',0); s.sfx(k+.66,'thump',3); s.shake(k+.66,9,.25); cm(s,0,0,CY,.45,1.9); cm(s,.02,0,CY,.45,2.15,dur=D)
@shot('D02','d02-0.10')
def _(s):   # alone in the street
    elm(s,'wide',170,.55,cx=0,cy=CY,w=5,d=2.5); D=s.dur; y=lying(s,'tired',at=(-.35,-2.4)); cm(s,0,-.2,-2.2,.5,2.1); cm(s,.02,-.6,-.6,1.0,1.12,dur=D); s.sfx(.3,'wind_soft',3)
@shot('D02b','d02:ankle-0.12')
def _(s):   # solid
    y=lockfeet(s); D=s.dur; W0=s.T; k=W0('d02:locked')-.05; k2=W0('d02:solid')-.05; [(y.do(q,dur=.08,ease='out',fRf=10,fRu=5),y.do(q+.14,dur=.07,ease='grav',fRf=0,fRu=0),arcs(s,bpx(y,'anR',(0,-4,3)),q,q+.30,1.4),s.sfx(q+.02,'metalcreak',2),s.sfx(q+.2,'clang',0),s.shake(q+.2,9,.2)) for q in(k,k2)]; an=bpx(y,'anR',(4,6,3))(0); s.cam(0,an[0],an[1]-60,1.35); s.cam(.02,an[0],an[1]-60,1.75,dur=D)
@shot('D03','d03-0.10')
def _(s):   # teeth chatter
    y=upcu(s,'hurt',look=(.1,.2)); D=s.dur; y.tremble(0,D+.2,2.0); y.do(-1,dur=.01,sh=9,lid=.3,browh=2); s.prop(lambda c,t:[(lambda b:c.drawPath(spline([(b[0]+g*(150+18*j)+8*math.sin(t*40+j),b[1]-60+j*36+i*8) for i in range(6)],False,.2),stroke('dff0ff',7,.8)))(bpx(y,'head',(0,2,0))(t)) for g in(-1,1) for j in(1,2)],'mid') if 0 else None; rain3(s,90,.45,0,-2.7); cold(s,0,.14); s.sfx(.05,'breath',-2)
@shot('D03b','d03:bleeding-0.12')
def _(s):   # scraped palms (scuffs only)
    s.plate('elm_top',blur=4,fg=False); D=s.dur; rain3(s,100,.5,0,-2.7); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(300,240,2000,1160),fill('8fb0dc',.25,blur=40)),'back')
    def f(c,t):
        for g,x in((-1,720),(1,1580)):
            u=smooth(t/.25); j=5*math.sin(t*31+g); xx,yy=x+j,720+260*(1-u); bighand(c,s.getlight(t),xx,yy,26,-90+g*10,'open','R' if g>0 else 'L',who='tum',wrist=0); scuffs(c,xx+g*6,yy-110,11)
    s.prop(f,'mid'); k=.45; [splashes(s,((k+.18*i,(lambda t,x=x:(x,620,900)),1.4,9,-90,80),),'front','cfe6ff',1.2) for i,x in enumerate((700,1600,1500))]; s.sfx(k,'drip1',2); s.sfx(k+.2,'drip2',2); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.12,dur=D)
@shot('D03c','d03:staring-0.10')
def _(s):   # the sky, falling
    s.plate('elm_low',blur=30,fg=False); D=s.dur; s.prop(heavysky,'back'); fallrain(s,90); k=D*.55; wlens(s,k,5,9); s.sfx(k,'drip1',3); s.sfx(k+.25,'drip3',2); s.sfx(0,'wind_soft',4); s.cam(0,.5,.5,1.06,rot=-3); s.cam(.02,.5,.5,1.2,dur=D,rot=3)
@shot('D04','d04-0.10')
def _(s): cnt(s,'elm_low',0,None,z0=1.1,z1=1.26); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.10+.08*math.sin(t*9))),'screen'); s.sfx(.05,'dong_low',2); s.sfx(.05,'beep_low',3)
@shot('D04b','d04:Zero#2-0.10')
def _(s):   # empty wallet
    s.plate('elm_top',blur=6,fg=False); D=s.dur; rain3(s,90,.45,0,-2.7); s.prop(lambda c,t:(c.save(),c.translate(PW/2,PH*.56),c.scale(24*back(clamp(t/.2)),24*back(clamp(t/.2))),emptywallet(c),c.restore(),c.save(),c.translate(PW/2+130*math.sin(t*4)+160*t,PH*.44-330*smooth((t-.25)/.9)),moth(c,t,9*clamp((t-.2)/.2)),c.restore()) if t>.01 else None,'mid'); s.sfx(.02,'pop',0); s.sfx(.3,'whoosh_soft',0); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.2,dur=D)
@shot('D04c','d04:Completely-0.10')
def _(s):   # tiny
    s.plate('elm_top'); s.cx0=0; rain3(s,120,.5,0,-2.7); D=s.dur; ppm=300; y=me(s,px=(PW/2-ppm*.74,PH*.50),ppm=ppm,yaw=0,emo='sad',look=(0,0),bndl=0,order=5); y.shadow=0; y.do(-1,dur=.01,rot=90,wet=.8,smile=-.4,R=(8,-24,14,'flat',0),L=(8,-24,14,'flat',0)); lockon(s,y,'R',-9,sc=1.4); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(PW/2-300,PH/2-125,PW/2+300,PH/2+135),fill('8fb0dc',.30,blur=20)),'back'); vign(s,.75,'0c0630',t1=.5); s.sfx(.1,'sad_hit',-4); s.cam(0,.5,.5,1.7,rot=4); s.cam(.02,.5,.5,1.05,dur=D,rot=-3)
@shot('D05','d05-0.10')
def _(s):   # what was that
    y=upcu(s,'tired',look=(0,.2),z0=1.05,z1=1.12); W0=s.T; k=W0('d05:footsteps')-.02; rain3(s,90,.45,0,-2.7); y.do(-1,dur=.01,lid=.55); y.do(k,dur=.10,lid=0,emo='shock',look=(0,0)); y.do(k+.14,dur=.16,look=(-.7,.75)); mq(y,k); [s.sfx(k+.05+.3*i,'splash',-8+3*i) for i in range(3)]
@shot('D05b','d05:splash-0.12')
def _(s):   # somebody is running here
    z=runfeet(s,'elm_rev','sienna',per=.29,yaw=-60,mirror=1,speaker='ZOE',wet=.9); 
    s.cam(0,.5,.62,1.2); s.cam(.02,.5,.64,1.3,dur=s.dur); rain3(s,110,.5)
@shot('D06','d06-0.10')
def _(s):   # turn
    y=upcu(s,'scared',look=(-.2,.3),z0=1.10,z1=1.24); W0=s.T; k=W0('d06:turn')-.08; rain3(s,90,.45,0,-2.7); y.do(k,dur=.30,hyaw=34,look=(.8,.1),hroll=6); y.tremble(0,s.dur+.2,.7); s.sfx(k,'sigh_cloth',-2)
@shot('D06b','d06:a-0.10')
def _(s):   # a stranger
    s.plate('elm_rev',blur=5,fg=False); rain3(s,140,.5); D=s.dur; a=s.actor('s_1',px=(PW/2,1330),ppm=720,cast=crowd_look(41),yaw=8,emo='curious',look=(-.1,-.8),speaker='NOBODY',order=4); a.do(-1,dur=.01,R=(2,-6,22,'grip',0),hpitch=10); a.hold(-1,'R',lambda c,a_=None,h=None,ang=0:umbr(c,1.25)); mq(a); dreamy(s,-9); a.do(.3,dur=.25,hroll=8); s.sfx(.02,'pop',-3); s.cam(0,.5,.42,1.02); s.cam(.02,.5,.42,1.14,dur=D)
@shot('D06c','d06:a#2-0.10')
def _(s):   # a cop
    s.plate('elm_rev',blur=5,fg=False); rain3(s,140,.5); D=s.dur; a=s.actor('ofc',px=(PW/2,1380),ppm=740,cast=OFC(),yaw=-8,emo='suspicious',look=(.1,-.8),speaker='NOBODY',order=4); a.do(-1,dur=.01,pose='hips',hpitch=10); mq(a); a.do(.25,dur=.25,browd=3,lean=6); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeLinear([(0,0),(1920,0)],[skc('ff2a4a',.42*max(0,math.sin(t*14))),skc('000000',0),skc('2a5aff',.42*max(0,-math.sin(t*14)))]))),'screen'); dreamy(s,-9); s.sfx(.02,'pop',-3); s.cam(0,.5,.42,1.02); s.cam(.02,.5,.42,1.14,dur=D)
@shot('D07','d07-0.10')
def _(s):   # somebody shouting
    s.plate('elm_rev',blur=5,fg=False); rain3(s,140,.5); W0=s.T; D=s.dur; a=s.actor('s_2',px=(PW*.44,1340),ppm=760,cast=crowd_look(23),yaw=24,emo='angry',look=(.3,-.6),speaker='NOBODY',order=4); mq(a); a.do(-1,dur=.01,R=(30,30,8,'open',0),L=(6,-6,36,'point',0),lean=8); a.wob(0,D,'hroll',5,3.1); a.do(.5,dur=.15,R=(16,30,12,'fist',0)); a.do(.9,dur=.15,R=(32,28,8,'open',0)); a.wob(0,D,'bob',2.,3.1); dreamy(s,-9)
    def sc(c,t):
        x,y=PW*.70,PH*.25; b=spline([(x-250,y-20),(x-190,y-150),(x,y-190),(x+210,y-150),(x+270,y-10),(x+190,y+130),(x-40,y+150),(x-150,y+130),(x-330,y+200),(x-215,y+80)],True,.14); g=back(clamp((t-.1)/.2)); c.save(); c.translate(x,y); c.scale(g,g); c.rotate(3*math.sin(t*16)); c.translate(-x,-y); c.drawPath(b,stroke(INK,14)); c.drawPath(b,fill('ffffff')); q=random.Random(int(t*8)); P_=[(x-170+340*i/26+q.uniform(-16,16),y-20+(70 if i%2 else -70)*q.uniform(.5,1.)) for i in range(27)]; c.drawPath(poly(P_,False),stroke(RED,13)); c.restore()
    s.prop(sc,'front'); s.sfx(.1,'crowd_murmur',0); s.shake(.1,5,D); s.cam(0,.5,.44,1.02); s.cam(.02,.5,.44,1.12,dur=D)
