import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('F01','f01-0.14')
def _(s):   # Monday, the school gate
    s.plate('front_wide'); D=s.dur; n=nad(s,(-1.9,-.9,0),yaw=75,emo='happy',pack=1,order=1); y=you3(s,(-2.9,-1.0,0),1,yaw=75,emo='happy',pack=1,order=2); n.walk(-.2,D+.3,(.35,-.9,0)); y.walk(-.2,D+.3,(-.65,-1.0,0)); s.sfx(0,'birds_day',-7); s.sfx(.05,'footsteps_walk',-2)
    def wp(c,t):
        u=t/.35
        if u<1: c.save(); c.translate(1920*1.3*u-300,0); c.drawPath(poly([(0,0),(2600,0),(2400,1080),(-200,1080)]),fill('ffc93f')); c.restore()
    s.prop(wp,'screen'); s.sfx(0,'whoosh_soft',-4); q=s.project(-.4,-.9,1.); s.cam(0,.48,.46,1.02); s.cam(0,(q[0]+960)/2/1920,.5,1.22,dur=D)
@shot('F02','f01:realize-0.30')
def _(s):   # stops: the realisation
    s.plate('front_wide',blur=3); D=s.dur; W0=s.T; k=W0('f01:realize')-.05; y=you3(s,(-.2,-.95,0),1,yaw=30,emo='happy',pack=1,order=2); y.walk(-.2,k,(.25,.9,0)) if 0 else None; y.do(k,dur=.14,yaw=6,emo='wow',mopen=0,look=(.3,.5)); y.do(k+.45,dur=.25,emo='grin',look=(0,0),R=(-2,-4,28,'flat',0),L=(-2,-4,28,'flat',0),lean=5); s.sfx(k,'magic_shimmer',-2); E=lambda t,g:y.bone('head',t,(g*8.5,4.5,26))[1:3]
    def d(c,t):
        z=pop(t,k+.5,.2,2.)
        if z>0:
            for g in(-1,1): x,yy=E(t,g); c.save(); c.translate(x,yy); c.scale(z*.40,z*.40); txt(c,'$',0,42,118,'8dffb0',.5,1,1); c.restore()
    s.sfx(k+.5,'coin_ding',2); p=y.bone('head',.0,(0,-12,20))[1:]; s.cam(0,p[0],p[1]+30,3.2); s.cam(0,p[0],p[1]+6,4.2,dur=D); s.prop(d,'front')
@shot('F03','f01:basically-0.15')
def _(s):   # the goldmine
    s.plate('class_front'); D=s.dur; W0=s.T; g=W0('f01:goldmine')-.15; A=kids(s); y=sit_(s,'tum','r1_3',emo='grin'); desk(y); y.do(-1,dur=.01,look=(0,0),hpitch=0); n=sit_(s,'nad','r1_2'); desk(n); helmet(s,y,g,lamp=False); P=[(.74,3.55,.76,.78,1),(-.72,3.55,.76,.7,2),(2.14,3.55,.76,.8,3),(-2.1,3.55,.76,.75,4)]
    def pl(c,t):
        for i,(x,yy,z,w,sd) in enumerate(P):
            k=back(clamp((t-g+.05-.07*i)/.3),1.6)
            if k>0: q=s.project(x,yy,z); pp=s.ppm(x,yy,z); c.save(); c.translate(q[0],q[1]+10); c.scale(1,k); coinpile(c,pp*w*.95,pp*w*.42,t,sd); c.restore()
    s.prop(pl,'front'); s.prop(lambda c,t:shine(c,960,540,1100,.2*smooth((t-g)/.3),(255,205,80)),'front'); coinrain(s,g,D,60) if 'coinrain' in globals() else None; s.sfx(g,'money_thud',3); s.sfx(g+.1,'coin_ding',2); s.sfx(g+.25,'clink',0); y.do(g+.1,dur=.15,emo='wow',mopen=.3,R=(24,14,16,'open',0),L=(24,14,16,'open',0)); a=s.project(.74,4.2,1.1); s.cam(0,a[0]-30,a[1]+40,1.6); s.cam(0,a[0]-120,a[1]+30,1.2,dur=D)
@shot('F04','f02-0.14')
def _(s):   # two hours of biology
    s.plate('class_front'); D=s.dur; A=kids(s); y=sit_(s,'tum','r1_3'); desk(y); n=sit_(s,'nad','r1_2',emo='tired'); desk(n); s.sfx(0,'phone_typing',-14); clock_tick(s,-4); [s.sfx(.5+.9*i,'paper_unfold',-15) for i in range(int(D/.9))]; s.cam(0,.5,.47,1.02); s.cam(0,.5,.5,1.22,dur=D)
@shot('F05','f02:dead-0.40')
def _(s):   # dead silent: a fly, a drop of sweat
    s.plate('class_two',blur=1); D=s.dur; y=sit_(s,'tum','r1_3',emo='smug'); desk(y); n=sit_(s,'nad','r1_2',emo='bored'); desk(n); A=kids(s,(2,),skip=('r2_1','r2_5','r2_3')); clock_tick(s,0); n.do(.4,dur=.3,look=(.7,-.3)); q=s.project(0,4.2,1.1); s.cam(0,q[0],q[1]+40,1.1); s.cam(0,q[0]+30,q[1]+40,1.25,dur=D)
def packshot(s,K,z=(1.,1.25)):
    s.plate('class_bag',blur=1.5); g=lambda t:max([0]+[1-(t-k)/.55 for k in K if 0<=t-k<.55]); 
    def f(c,t):
        x,y=s.project(.22,3.75,.0) if 'bagm' not in globals() else bagm(s); x,y=960,820; u=g(t); c.drawOval(sk.Rect.MakeLTRB(x-230,y-26,x+230,y+34),fill('2a1f4a',.35,blur=14)); c.save(); c.translate(x+(5*math.sin(t*140) if u>0 else 0),y); c.rotate(1.6*math.sin(t*120)*(u>0)); bpack(c,2.9,'4f74e8',t,u); c.restore()
        for k in K:
            for j in range(3):
                v=(t-k-.1*j)/.45
                if 0<v<1: [c.drawArc(sk.Rect.MakeLTRB(x-250-110*v,y-300-170-40*v,x+250+110*v,y-300+170+40*v),a,50,False,stroke('ffd23f',15*(1-v))) for a in(-25,155)]
    s.prop(f,'front'); [s.sfx(k,'phone_buzz',-1) for k in K]
@shot('F06','f03-0.14')
def _(s):   # buzz.
    D=s.dur; W0=s.T; k=W0('f03:buzz')-.05; packshot(s,[k]); s.cam(0,.5,.52,1.0); s.cam(0,.5,.58,1.3,dur=D)
@shot('F07','f03:buzz#2-0.20')
def _(s):   # buzz... heads turn
    s.plate('class_two',blur=1); D=s.dur; W0=s.T; k=.15; y=sit_(s,'tum','r1_3',emo='nervous'); desk(y); n=sit_(s,'nad','r1_2',emo='bored'); desk(n); A=kids(s,(2,),skip=('r2_1','r2_5','r2_3')); s.sfx(k,'phone_buzz',-3); y.do(k+.02,dur=.12,emo='shock',mopen=0,hpitch=4,look=(.2,-.3)); n.do(k+.2,dur=.2,hyaw=34,hpitch=2,look=(.8,-.1),emo='suspicious'); [a.do(k+.3+.08*i,dur=.18,hpitch=2,look=((M[q][0]<.7)*1.2-.6,0),emo='suspicious') for i,(q,a) in enumerate(A.items())]; x=s.project(0,4.2,1.1); s.cam(0,x[0]+60,x[1]+40,1.2); s.cam(0,x[0]+120,x[1]+40,1.35,dur=D)
@shot('F08','f03:buzz#3-0.16')
def _(s):   # every few seconds
    D=s.dur; W0=s.T; packshot(s,[.1,.95,1.9,2.6]); 
    def co(c,t):   # coins hop out of the zip
        for i in range(8):
            u=(t-.15-.35*i)/.7
            if 0<u<1: x=960+(-1)**i*(60+150*u); y=820-560-170*math.sin(u*3.14)+300*u*u; c.save(); c.translate(x,y); c.scale(max(.15,abs(math.cos(t*9+i))),1); c.drawCircle(0,0,26,stroke(INK,8)); c.drawCircle(0,0,26,fill('ffc93f')); c.restore()
    s.prop(co,'front'); s.cam(0,.5,.56,1.25); s.cam(0,.5,.5,1.05,dur=D)
@shot('F09','f04-0.12')
def _(s):   # staring at the paper
    s.plate('class_cu',blur=2); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',lay=0,emo='determined'); y.do(-1,dur=.01,lean=12,hpitch=12,look=(0,-.6),eye=1.14,R=(-2,-14,26,'pinch',0),L=(-4,-18,24,'flat',0)); [y.blink(.5+.14*i,'RL',.03,.02,.05) for i in range(int((D-.5)/.14))]; p=y.bone('head',0,(0,-6,20))[1:]; s.cam(0,p[0],p[1]+40,1.25); s.cam(0,p[0],p[1]+20,1.65,dur=D); s.sfx(0,'phone_typing',-15)
@shot('F10','f04:ten-0.14')
def _(s):   # ten blinks for every question
    s.plate('class_top',blur=3); D=s.dur; W0=s.T; N=10; a=.12; st=(D-.35)/N
    def f(c,t):
        c.save(); c.translate(760,590); c.rotate(-3); examp(c,t,clamp(t/D)*.5,1.2); c.restore(); bighand(c,CL,1040,880,14,205,'pinch',side='R',sleeve='fff0d8'); c.save(); c.translate(905,795); pencil(c,1.5); c.restore()
        i=int(clamp((t-a)/st,0,N)); R(c,1190,200,500,360,60,'ffffff',11)
        o=.1 if 0<((t-a)%st)<st*.45 and i<N else 1.; eyei(c,1330,330,92,o,'ffffff','2a1f6a',.12); txt(c,'x'+str(max(1,i)),1540,372,120,'2a1f6a')
        [(c.drawCircle(1262+39.5*j,480,16,stroke(INK,6)),c.drawCircle(1262+39.5*j,480,16,fill('ffc93f' if j<i else 'e4e2f2'))) for j in range(N)]
    s.prop(f,'screen'); [s.sfx(a+st*i,'coin_ding',-6) for i in range(N)]; s.cam(0,.5,.5,1.2)
@shot('F11','f05-0.14')
def _(s):   # Mr. Brooks comes down the aisle
    s.plate('class_front',blur=.5); D=s.dur; W0=s.T; A=kids(s); y=sit_(s,'tum','r1_3',emo='determined'); desk(y); n=sit_(s,'nad','r1_2',emo='bored'); desk(n); w=W0('f05:walks')-.5; b=s.actor('brooks',(-.75,1.05,0),yaw=170,emo='suspicious',order=9,layer=1); b.walk(-.2,D+.1,(-.0,3.35,0)); y.do(D*.45,dur=.25,hpitch=6,look=(-.3,-.1),emo='nervous'); [y.blink(.2+.2*i,'RL',.03,.03,.05) for i in range(int(D/.2))]; [s.sfx(.25+.52*i,'thump',-9) for i in range(int(D/.52))]; clock_tick(s,-4); [A[k].do(D*.5+.1*i,dur=.25,look=(.7 if M[k][0]<0 else -.7,.2)) for i,k in enumerate(('r2_2','r2_4','r1_4'))]; s.cam(0,.5,.5,1.05); s.cam(0,.53,.5,1.38,dur=D)
@shot('F12','f06-0.12')
def _(s):   # stops right beside the desk
    s.plate('class_two',blur=1); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',emo='determined'); desk(y); n=sit_(s,'nad','r1_2',emo='nervous'); desk(n); A=kids(s,(2,),skip=('r2_1','r2_5','r2_3')); b=s.actor('brooks',(.02,4.9,0),yaw=0,emo='suspicious',order=1); b.walk(-.3,.30,(.05,4.25,0)); k=W0('f06:beside')-.05; b.do(k,dur=.3,yaw=48,lean=12,hpitch=8,look=(.4,-.5)); b.do(k+.1,dur=.2,pose='hips'); [y.blink(.1+.17*i,'RL',.03,.03,.05) for i in range(int(D/.17))]; n.do(k+.2,dur=.2,hyaw=30,look=(.8,.3),hpitch=0); s.sfx(.3,'thump',0); s.sfx(k,'shoe_squeak',-8); x=s.project(.35,4.2,1.15); s.cam(0,x[0]-20,x[1]+10,1.15); s.cam(0,x[0],x[1],1.35,dur=D)
@shot('F13','f06:squints-0.20')
def _(s):   # from her seat: he looms
    s.plate('class_teach',blur=3); D=s.dur; W0=s.T; b=s.actor('brooks',(.05,3.0,0),yaw=20,emo='suspicious',order=2); b.do(-1,dur=.01,lean=10,hpitch=10,look=(.3,-.5),pose='hips',lid=.1); b.do(.3,dur=.4,lean=20,lid=.45); p=b.bone('head',.1,(0,-8,20))[1:]; s.sfx(.15,'seat_creak',-9); s.cam(0,p[0],p[1]+60,1.1); s.cam(0,p[0]+10,p[1]+40,1.45,dur=D)
@shot('F14','f07-0.12')
def _(s):   # are you... feeling all right?
    s.plate('class_teach',blur=3); D=s.dur; W0=s.T; b=s.actor('brooks',(.05,3.0,0),yaw=20,emo='worried',order=2); b.do(-1,dur=.01,lean=16,hpitch=8,look=(.3,-.4)); k=W0('f07:feeling')-.1; h=W0('f07:allergies')-.1; b.do(k,dur=.2,R=(8,-4,30,'open',0),hroll=6); b.do(W0('f07:do')-.1,dur=.25,hroll=-7,emo='curious',R=(2,-14,26,'flat',0)); p=b.bone('head',.1,(0,-8,20))[1:]
    def fl(c,t):
        z=pop(t,h,.28,2.)
        if z<=0: return
        x,y=p[0]-500,p[1]-60; c.save(); c.translate(x,y); c.scale(z*1.15,z*1.15); c.drawPath(poly([(0,40),(6,150)],False),stroke(INK,22)); c.drawPath(poly([(0,40),(6,150)],False),stroke('4fae5a',11)); [(c.drawCircle(math.cos(a)*48,math.sin(a)*48,33,stroke(INK,9))) for a in np.linspace(0,5.24,6)]; [(c.drawCircle(math.cos(a)*48,math.sin(a)*48,33,fill('ff8fb8'))) for a in np.linspace(0,5.24,6)]; c.drawCircle(0,0,28,stroke(INK,8)); c.drawCircle(0,0,28,fill('ffc93f'))
        for i in range(12): v=(t*.8+i*.083)%1; c.drawCircle(60+220*v,-20+60*math.sin(i*2.1)-30*v,8*(1-v)+2,fill('ffe26a',1-v))
        c.restore()
    s.prop(fl,'front'); s.sfx(h,'pop',-2); s.cam(0,p[0]-120,p[1]+60,1.12); s.cam(0,p[0]-190,p[1]+50,1.26,dur=D)
@shot('F15','f08-0.16')
def _(s):   # no, sir
    s.plate('class_cu',blur=4); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',lay=0,emo='neutral'); y.do(-1,dur=.01,hpitch=-2,look=(0,.05),eye=1.1,sweat=0,R=(-2,-14,26,'pinch',0),L=(-4,-18,24,'flat',0)); [y.blink(.3+.24*i,'RL',.04,.03,.06) for i in range(int((D-.2)/.24))]; y.do(W0('f09:staring')-.1,dur=.2,eye=1.22,emo='nervous'); s.sfx(W0('f09:say'),'gulp',-6); p=y.bone('head',0,(0,-4,20))[1:]; s.cam(0,p[0],p[1]+40,1.4); s.cam(0,p[0],p[1]+10,2.0,dur=D)
@shot('F16','f10-0.14')
def _(s):   # passionate about photosynthesis
    s.plate('class_cu',blur=6); D=s.dur; W0=s.T; k=W0('f10:passionate')-.15; g=W0('f10:photosynthesis')-.15; y=sit_(s,'tum','r1_3',lay=0,emo='nervous'); y.do(-1,dur=.01,hpitch=-2,look=(0,.05),R=(-2,-14,26,'pinch',0),L=(-4,-18,24,'flat',0)); y.do(k,dur=.25,emo='grin',eye=1.05,R=(-4,-4,26,'flat',0),L=(-4,-6,26,'flat',0)); y.do(g,dur=.25,hpitch=-8,look=(-.5,.6),hroll=-5); H=lambda t,dx,dy:y.bone('head',t,(dx,dy,10))[1:3]; p=y.bone('head',0,(0,-4,20))[1:]
    def sun(c,t):
        z=pop(t,g-.1,.35,1.8)
        if z<=0: return
        x,yy=p[0]-520,p[1]-220; shine(c,x,yy,520*z,.6,(255,225,120)); c.save(); c.translate(x,yy); c.scale(z,z); c.rotate(t*25); [c.drawPath(poly([(95,-13),(140,0),(95,13)]) if 0 else poly([(math.cos(a)*100-math.sin(a)*15,math.sin(a)*100+math.cos(a)*15),(math.cos(a)*145,math.sin(a)*145),(math.cos(a)*100+math.sin(a)*15,math.sin(a)*100-math.cos(a)*15)]),q) for a in np.linspace(0,5.76,12) for q in(stroke(INK,9),fill('ffb02e'))]; c.drawCircle(0,0,78,stroke(INK,10)); c.drawCircle(0,0,78,fill('ffd23f')); c.restore()
    def lf(c,t):
        z=pop(t,g,.3,2.4)
        if z<=0: return
        x,yy=H(t,0,23); c.save(); c.translate(x,yy+8); c.scale(z,z); c.drawPath(spline([(0,0),(4,-50),(0,-90)],False),stroke(INK,18)); c.drawPath(spline([(0,0),(4,-50),(0,-90)],False),stroke('4fae5a',9)); w=6*math.sin(t*6)
        for sg in(-1,1): c.save(); c.translate(0,-86); c.rotate(sg*(58+w)); c.scale(1,1); q=spline([(0,0),(-30,-50),(-22,-105),(0,-135),(22,-105),(30,-50)],True); c.drawPath(q,stroke(INK,12)); c.drawPath(q,fill('63c75f')); c.drawPath(poly([(0,-8),(0,-110)],False),stroke('3f9a48',6)); c.restore()
        c.restore()
    s.prop(sun,'back'); s.prop(lf,'front'); s.sfx(g-.1,'magic_shimmer',0); s.sfx(g,'boing',-5); s.cam(0,p[0]-60,p[1]-10,1.3); s.cam(0,p[0]-110,p[1]-60,1.18,dur=D)
