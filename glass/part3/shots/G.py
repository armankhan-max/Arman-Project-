import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
import copy
def kidsout(s,L_):
    for i,(x,y,x1,sp) in enumerate(L_): a=s.actor(f'w{i}',(x,y,0),yaw=90 if x1>x else -90,emo=('happy','laugh','grin')[i%3],cast=crowd_look(200+i*3),seed=80+i); a.do(-1,dur=.01,hyaw=-30 if x1>x else 30); a.walk(-.2,sp,(x1,y,0))
G1AT=(.2,1.1,0); G1C=(.1,2.2,1.15); G1D=(.2,1.1,1.05); G1K=((-1.6,2.6,-4.2,3.6),(1.5,2.9,4.4,3.4),(-3.6,3.6,3.2,5.2),(2.9,3.9,-3.4,5.4))
MF={}
def mayaface(c,t,r):
    """little live portrait of Maya in a circle, origin centre"""
    from sheet import defq
    a=MF.setdefault('a',Actor('maya')); p=sk.Path(); p.addCircle(0,0,r); c.drawCircle(0,0,r,stroke(INK,r*.16)); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True); c.drawCircle(0,0,r,fill('ffc23d')); k=r/34; c.translate(0,r*3.55); c.scale(k,k); a.draw(c,defq(yaw=10+4*math.sin(t*2),emo='grin',hroll=5*math.sin(t*3)),Light((-.42,-.86),shade=(.93,.92,.985),rim=(1,1,1))); c.restore()
@shot('G01','g01-0.18')
def _(s):   # next afternoon
    s.plate('front_wide'); W0=s.T; D=s.dur; b=W0('g01:Maya')-.15; y=tyl(s,G1AT,yaw=10,emo='dry',look=(.3,0)); kidsout(s,G1K); y.do(-1,dur=.01,pose='pockets'); y.do(b,dur=.12,emo='shock',look=(-.4,-.8)); y.wob(b-.02,b+.35,'sway',.8,16); y.do(b+.25,dur=.25,R=(4,-6,28,'grip',0),L=(4,-40,6,'relax',0)); y.hold(b+.32,'R',phonep(1.2)); y.do(b+.5,dur=.2,emo='curious',hpitch=8,look=(-.2,-.7))
    s.sfx(0,'bell',-10); s.sfx(0,'birds_day',-8); s.sfx(b,'phone_buzz',4); ap(s,0,*G1C,1.0); ap(s,.05,*G1C,1.12,dur=b); ap(s,b,*G1D,2.3,dur=.35)
@shot('G02','g01:bubble-0.20')
def _(s):   # the message: her face, a cup of bubble tea
    s.plate('front_wide',blur=9,fg=False); W0=s.T; D=s.dur; p=W0('g01:bubble')-.05; q=W0('g01:after')-.05; L=Light((-.42,-.86),shade=(.93,.92,.985),rim=(1,1,1)); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('fff0d8',.25)),'back')
    def f(c,t):
        i=smooth((t+.10)/.3); bz=math.sin(t*70)*7*math.exp(-6*max(0,t)); c.save(); c.translate(980+bz,600+(1-i)*500); c.rotate(-5+2*math.sin(t*1.4)); bighand(c,L,30,560,17,-94,'open',side='R',sleeve='a9b0c4'); R(c,-250,-500,500,960,64,'2b2440',10); R(c,-222,-468,444,896,40,'cfe6ff',2); sc=sk.Path(); sc.addRoundRect(sk.Rect.MakeXYWH(-222,-468,444,896),40,40); c.save(); c.clipPath(sc,sk.ClipOp.kIntersect,True); [c.drawCircle(-222+90*(j%6),-440+110*(j//6)+(40 if j%2 else 0),20,fill('ffffff',.35)) for j in range(54)]; R(c,-222,-468,444,120,0,'4f9fe0',0); c.save(); c.translate(-140,-398); mayaface(c,t,46); c.restore(); [c.drawCircle(-40+j*34,-398,9,fill('ffffff',.55+.45*math.sin(t*7-j))) for j in range(3)]
        e=back(clamp((t-p)/.3),2.2)
        if t>p: c.save(); c.translate(-20,-90); c.scale(e,e); bb=sk.Path(); bb.addRoundRect(sk.Rect.MakeXYWH(-165,-200,330,370),56,56); tl=poly([(-150,120),(-196,196),(-70,160)]); c.drawPath(tl,stroke(INK,9)); c.drawPath(bb,stroke(INK,9)); c.drawPath(tl,fill('ffffff')); c.drawPath(bb,fill('ffffff')); c.translate(0,135); c.rotate(7*math.sin((t-p)*8)*math.exp(-1.2*(t-p))); boba(c,t,10.2); c.restore()
        e2=back(clamp((t-q)/.28),2.2)
        if t>q:
            c.save(); c.translate(70,250); c.scale(e2,e2); R(c,-120,-62,240,150,46,'7fdc9a',8); 
            for sg in(-1,1): h_=spline([(sg*48,44),(sg*48-34,12),(sg*48-18,-22),(sg*48,-4),(sg*48+18,-22),(sg*48+34,12)],True,.15); c.drawPath(h_,stroke(INK,7)); c.drawPath(h_,fill('ff5d7a'))
            c.restore()
        c.restore()
        for j,yy in enumerate((40,118,196,272)): g_=limb([(300,yy+10),(262,yy),(204,yy+8)],[33,33,29]); c.drawPath(g_,stroke(INK,17)); c.drawPath(g_,fill('ffffff')); c.drawPath(spline([(292,yy+30),(262,yy+24),(214,yy+28)],False),stroke('d9dcf6',9))
        g_=limb([(-300,330),(-268,230),(-206,150)],[44,40,33]); c.drawPath(g_,stroke(INK,17)); c.drawPath(g_,fill('ffffff')); c.restore()
    s.prop(f,'screen'); s.sfx(p,'pop',4); s.sfx(q,'message_send',-2); s.sfx(0,'whoosh_soft',-4); s.cam(0,.5,.45,1.1); s.cam(.05,.5,.45,1.2,dur=D)
@shot('G03','g02-0.24')
def _(s):   # grinning
    y=cu(s,'town_long','tum',x=1000,y=1610,ppm=880,blur=6,z0=1.14,z1=1.30,cy=.42,yaw=4,emo='warm',gl=1,look=(-.2,-.75)); W0=s.T; g=W0('g02:grinning'); y.do(-1,dur=.01,R=(4,-7,30,'grip',0),L=(-2,-14,30,'point',0),hpitch=7); y.hold(-1,'R',phonep(1.15)); y.do(g,dur=.25,emo='grin',hpitch=6); y.do(W0('g02:hard')-.05,dur=.2,emo='laugh',sh=6); y.do(W0('g02:hard')+.2,dur=.1,mopen=.12); y.wob(0,s.dur+1,'bob',1.6,2.0); y.wob(0,s.dur+1,'sway',1.5,1.0); y.wob(.2,1.5,'L' if 0 else 'hroll',3,1.0)
    s.prop(lambda c,t:shine(c,*bpx(y,'head',(-6,-26,24))(t)[:2],330,.35),'mid'); s.sfx(.2,'phone_typing',-6); s.sfx(0,'birds_day',-10); s.sfx(0,'footsteps_walk',-10)
    def lv(c,t):
        for i in range(7): u=(t*.35+i*.143)%1; c.save(); c.translate(lerp(2000,-80,u)+60*math.sin(i),200+i*120+80*math.sin(u*5+i)); c.rotate(t*150+i*50); leafp(c,2.6,('f0952c','e2573a','f4bd3a')[i%3]); c.restore()
    s.prop(lv,'screen')
@shot('G04','g03-0.10')
def _(s):   # past the crossing, half a block, eyes down
    s.plate('town_long'); W0=s.T; D=s.dur; y=tyl(s,(-5.2,2.3,0),yaw=90,emo='grin',look=(0,-.8)); y.do(-1,dur=.01,R=(4,-7,30,'grip',0),L=(-2,-14,30,'point',0),hpitch=9); y.hold(-1,'R',phonep(1.2)); y.walk(-.4,D+.5,(2.9,2.15,0),stride=.62); y.wob(0,D+1,'hroll',2.4,1.1); u=W0('g03:looking')-.1; y.laugh(W0('g03:half'),W0('g03:block')+.3,.6)
    s.sfx(0,'footsteps_walk',0); s.sfx(0,'birds_day',-8); s.sfx(u,'dong_low',-10); s.sfx(W0('g03:past'),'pop',-14); ap(s,0,-4.4,2.3,1.35,1.75); ap(s,.05,1.2,2.2,1.15,1.18,dur=D)
@shot('G05','g04-0.34')
def _(s):   # huge mistake
    y=cu(s,'town_long','tum',x=1000,y=1600,ppm=880,blur=6,z0=1.16,z1=1.22,cy=.42,yaw=4,emo='grin',gl=1,look=(-.2,-.75)); W0=s.T; D=s.dur; k=.14; m=W0('g04:mistake'); y.do(-1,dur=.01,R=(4,-7,30,'grip',0),L=(-2,-14,30,'point',0),hpitch=7); y.hold(-1,'R',phonep(1.15)); y.wob(-1,k+.2,'bob',1.6,2.0); y.do(k+.15,dur=.2,emo='curious'); y.do(k+.42,dur=.3,look=(0,0),emo='nervous',hpitch=2); y.do(m-.12,dur=.16,emo='shock',look=(0,.8),hpitch=-9,sh=7); y.do(m-.05,dur=.2,L=(6,-22,24,'open',0)); y.do(m+.5,dur=.25,emo='scared'); y.tremble(m+.1,D,.8); y.wob(m,D,'wind',6,2.2)
    sh=lambda t:smooth((t-k)/.55)
    def shd(c,t):
        a=sh(t)
        if a<=0: return
        x=lerp(2500,-700,a); p=spline([(x+120,-60),(x-40,260),(x+90,560),(x-60,840),(x+60,1140),(2900,1140),(2900,-60)],True,.12); c.drawPath(p,fill('150b45',.40,blur=22))
    s.prop(shd,'screen'); 
    def lv(c,t):
        for i in range(12): u=(t*.9+i*.083)%1; c.save(); c.translate(lerp(2050,-120,u),120+i*85+90*math.sin(u*6+i)); c.rotate(t*420+i*50); leafp(c,2.8,('f0952c','e2573a','f4bd3a')[i%3]); c.restore()
    s.prop(lv,'screen'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,500),1150,[sk.Color(16,6,60,0),sk.Color(16,6,60,int(20*sh(t))),sk.Color(16,6,60,int(205*sh(t)))],[0,.38,1]))),'screen')
    s.sfx(k,'dong_low',2); s.sfx(k,'wind_soft',2); s.sfx(k-.05,'timewarp',-10); s.sfx(m,'sad_hit',-6); [s.sfx(m+.1+.42*i,'heartbeat',4) for i in range(4)]; s.cam(m-.1,.5,.40,1.62,dur=1.9,ease='smooth'); s.fade(D-1.15,D-1.05,0,1,col='05020f'); s.sfx(D-1.12,'thump',6)
