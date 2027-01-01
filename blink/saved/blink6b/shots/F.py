import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SD=(1.74,-3.95,0); N10=2999990
def desk(s,plate='pentd_dwide',ye='happy',blur=0,**k):
    """live at the streaming desk; the orange desk chair behind you"""
    s.plate(plate,blur=blur); y=s.actor('tum',SD,yaw=8,emo=ye,sit=.50,order=3,**k); y.blinks=[]; chairb(s,y,SD); y.do(-1,dur=.01,pose='lap'); return y
def hearts(s,x=250,y=900,n=9,seed=3):
    """viewers' hearts float up along the edge"""
    q=random.Random(seed); H=[(q.uniform(0,1),q.uniform(-60,60),q.choice(('ff5a7a','ff8fb0','ffc93f','8f7aff')),q.uniform(.7,1.2)) for _ in range(n)]
    def f(c,t):
        for o,dx,cl,z in H:
            u=(t*.42+o)%1; X=x+dx+22*math.sin(u*9+o*7); Y=y-620*u; c.save(); c.translate(X,Y); c.scale(z*min(1,u*8),z*min(1,u*8)); p=sk.Path(); p.moveTo(0,26); p.cubicTo(-46,-6,-26,-38,0,-14); p.cubicTo(26,-38,46,-6,0,26); p.close(); a=1 if u<.75 else (1-u)/.25; c.drawPath(p,stroke(INK,9,a)); c.drawPath(p,fill(cl,a)); c.restore()
    s.prop(f,'screen')
def deskphone(s,y,k0,glow=(255,205,90)):
    """the phone lies on the desk in front of you and trembles"""
    pass
@shot('F01','f01-0.16')
def _(s):   # a few weeks later, live on stream
    y=desk(s); D=s.dur; W0=s.T; y.do(.1,dur=.25,R=(26,16,10,'open',0),emo='grin'); y.wob(.3,1.5,'hroll',4,2.4); hearts(s,300,900); s.sfx(0,'whoosh_soft',-6); s.sfx(.3,'message_send',-12); x=s.project(1.35,-3.9,1.2); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1],1.5,dur=D)
@shot('F02','f01:when-0.10')
def _(s):   # your phone vibrates differently
    s.plate('pentd_dcu',blur=14,fg=False); D=s.dur; W0=s.T; k=W0('f01:vibrates')-.15; bz=lambda t:(t>k)*math.sin(t*95)*(.5+.5*math.sin(t*9)); phoneh(s,lambda c,t:counterp(lambda u:N10,lambda u:0.)(c,t),x=960,y=560,k=1.0,ang=-7,grip_y=230,follow=lambda t:(7*bz(t),3*bz(t+.3),1.4*bz(t)),zoom=((0,0,1.,0,0),(0,0,1.06,0,-10)))
    def waves(c,t):
        if t<k: return
        for sg in(-1,1):
            for i in range(3): u=((t-k)*1.6+i/3)%1; R0=330+150*u; c.drawArc(sk.Rect.MakeLTRB(960-R0,540-R0,960+R0,540+R0),(180 if sg<0 else 0)-24,48,False,stroke('ffd25a',13,1-u))
    s.prop(waves,'screen'); s.sfx(k,'phone_buzz',0); s.sfx(k+.7,'phone_buzz',-1); s.cam(0,.5,.5,1.2)
@shot('F03','f02-0.14')
def _(s):   # not a deposit. a chime
    y=desk(s,'pentd_dcu','curious'); D=s.dur; W0=s.T; k=W0('f02:chime')-.12; y.do(-1,dur=.01,look=(-.2,-.7),hpitch=10); y.hold(-1,'L',phb(1.5)); y.do(-1,dur=.01,L=(0,-14,26,'grip',0)); y.do(k,dur=.14,emo='wow',hpitch=2,look=(-.2,-.5),eye=1.2); nobub(s,lambda t:(430,380),lambda c:(c.drawCircle(0,0,52,stroke(INK,9)),c.drawCircle(0,0,52,fill('ffc93f')),txt(c,'$1',0,20,54,'8a5210')),W0('f02:deposit')-.35,k-.05,z=1.4)
    def bell(c,t): v=back(clamp((t-k)/.2),1.8); c.save(); c.translate(1500,350); c.rotate(18*math.sin((t-k)*16)*math.exp(-(t-k)*1.6)); c.scale(1.7*v,1.7*v); p=spline([(-50,34),(-38,18),(-34,-20),(0,-54),(34,-20),(38,18),(50,34)],False); p.close(); c.drawCircle(0,42,13,stroke(INK,8)); c.drawCircle(0,42,13,fill('e09a1f')); c.drawPath(p,stroke(INK,10)); c.drawPath(p,fill('ffc93f')); c.restore()
    s.prop(bell,'screen',k); s.sfx(k,'elevator_ding',3); s.sfx(k,'magic_shimmer',-5); hcam(s,y,1.0,1.25,dy=(60,40))
@shot('F04','f03-0.14')
def _(s):   # the tiny golden eye icon in the corner is flashing
    s.plate('pentd_dcu',blur=16,fg=False); D=s.dur; W0=s.T; fl=lambda t:max(0,math.sin(t*9))**2; phoneh(s,counterp(lambda t:N10,fl),x=960,y=560,k=1.05,ang=-3,grip_y=230,zoom=((0,0,1.,0,0),(.1,.9,1.9,165,-340),(1.,D-1.,2.1,180,-370))); [s.sfx(.17+.70*i,'elevator_ding',-9) for i in range(int(D/.7))]; s.cam(0,.5,.5,1.2)
@shot('F05','f04-0.14')
def _(s):   # 2,999,990
    s.plate('pentd_dcu',blur=16,fg=False); D=s.dur; W0=s.T; e=W0('f04:ninety')+.3; nf=lambda t:N10 if t>e else int(N10*(1-.9*(1-clamp(t/e))**2.2)); phoneh(s,counterp(nf,lambda t:max(0,math.sin(t*9))**2),x=960,y=560,k=1.05,ang=-3,grip_y=230,zoom=((0,0,1.25,0,-50),(0,e,1.75,10,-130),(e,D-e,1.9,10,-150))); [s.sfx(.1*i,'pop',-20) for i in range(int(e*10))]; s.sfx(e,'thump',-3); s.cam(0,.5,.5,1.2)
@shot('F06','f05-0.14')
def _(s):   # only ten left
    y=desk(s,'pentd_dcu','wow'); D=s.dur; W0=s.T; k=W0('f05:ten')-.1; y.do(-1,dur=.01,eye=1.2,look=(-.2,-.5),hpitch=6); y.do(k,dur=.15,emo='grin',hpitch=-2,look=(0,0),L=(24,8,20,'open',0),R=(24,8,20,'open',0)); bigd(s,[(k,'10')],(390,400),330); s.sfx(k,'pop',-2); hcam(s,y,1.1,1.35,dy=(50,30))
@shot('F07','f06-0.14')
def _(s):   # about to blink ten times right there in your living room
    y=desk(s,'pentd_dwide','determined'); D=s.dur; W0=s.T; y.do(-1,dur=.01,eye=1.2,pose='knees'); y.do(W0('f06:living')-.2,dur=.4,hpitch=6,lid=.35); hearts(s,300,900,12,5); [s.sfx(.3+.6*i,'heartbeat',-5) for i in range(int(D/.6))]; x=s.project(1.0,-4.0,1.2); s.cam(0,x[0],x[1],1.3); s.cam(0,x[0],x[1],1.05,dur=D)
def gogp(c,a=None,h=None,ang=0):
    """pitch-black ski goggles in the hand"""
    c.save(); c.scale(1.,1.); c.drawPath(spline([(-26,0),(-34,6),(-36,16)],False),stroke(INK,8)); c.drawPath(spline([(-26,0),(-34,6),(-36,16)],False),stroke('ff5a4a',5)); p=spline([(-26,-6),(-22,-14),(0,-12),(22,-14),(26,-6),(23,9),(9,11),(0,5),(-9,11),(-23,9)],True,.16); c.drawPath(p,stroke(INK,7)); c.drawPath(p,stroke('f4f4ff',4)); c.drawPath(p,fill('14122e')); c.drawLine(-15,-8,-19,2,stroke('6f8dff',3.4)); c.restore()
@shot('F08','f07-0.14')
def _(s):   # nadia bursts through the front door
    y=desk(s,'pentd_dwido','determined'); D=s.dur; W0=s.T; k=W0('f07:bursts')-.15; n=nad(s,(-2.15,-5.3,0),yaw=12,emo='shock',order=2); n.hold(-1,'R',gogp); n.do(-1,dur=.01,R=(20,18,14,'grip',0),mopen=.6); n.walk(k-.1,D+.25,(.55,-3.75,0),run=True); y.do(k+.15,dur=.14,emo='shock',yaw=-42,look=(-.6,0),pose='hidechest' if 0 else 'lap'); s.sfx(k-.05,'doorcrash',0); s.sfx(k,'footsteps_run',-2); s.shake(k,12,.35); x=s.project(-.5,-4.2,1.2); s.cam(0,.5,.5,1.05); s.cam(k,.46,.52,1.15,dur=D-k)
@shot('F09','f07:slaps-0.16')
def _(s):   # and slaps pitch-black ski goggles straight over your eyes
    y=desk(s,'pentd_dcu','shock'); D=s.dur; W0=s.T; k=W0('f07:straight')-.1; n=nad(s,(.95,-3.75,0),yaw=-44,emo='determined',order=5); n.do(-1,dur=.01,lean=8); n.touch(-1,'R',lambda t:y.bone('head',t,(14+30*(1-smooth((t-k+.3)/.28)),0+12*(1-smooth((t-k+.3)/.28)),24)),.01,'flat'); y.do(-1,dur=.01,eye=1.35); y.do(k-.01,dur=.01,gog=1); y.do(k,dur=.10,hroll=14,hpitch=-10,emo='shock'); y.do(k+.15,dur=.3,hroll=0,hpitch=0,pose='wide' if 0 else None) if 0 else y.do(k+.15,dur=.3,hroll=0,hpitch=0); 
    def g(c,t):
        if t>=k: return
        e=1-smooth((t-k+.3)/.28); p=y.bone('head',t,(0+36*e,2+14*e,24)); z=s.ppm(*SD)/100*1.0; c.save(); c.translate(p[1],p[2]); c.scale(z,z); gogp(c); c.restore()
    s.prop(g,'front'); s.sfx(k-.28,'whoosh_fast',-3); s.sfx(k,'thump',3); s.shake(k,14,.3); x=s.project(1.35,-3.9,1.32); s.cam(0,x[0],x[1],1.15); s.cam(k,x[0],x[1],1.35,dur=.3)
def two(s,plate='pentd_dcu',ne='determined',ye='shock',**k):
    y=desk(s,plate,ye); y.do(-1,dur=.01,gog=1); n=nad(s,(.95,-3.75,0),yaw=-30,emo=ne,order=5); return y,n
@shot('F10','f08-0.14')
def _(s):   # don't move! keep them open!
    y,n=two(s); D=s.dur; W0=s.T; n.touch(-1,'R',lambda t:y.bone('head',t,(-18,2,18)),.01,'flat'); n.do(0,dur=.12,yaw=-36,emo='shock',lean=8); n.do(W0('f08:Keep')-.1,dur=.12,lean=14,hroll=-6,L=(22,20,16,'open',0)); y.do(-1,dur=.01,L=(18,16,14,'open',0),R=(18,16,14,'open',0),mopen=.3); s.shake(0,5,.2); x=s.project(1.3,-3.9,1.36); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0]+20,x[1]-10,1.45,dur=D)
@shot('F11','f09-0.14')
def _(s):   # nadia, what are you doing, i only have ten left!
    y,n=two(s,ne='smug'); D=s.dur; W0=s.T; n.do(-1,dur=.01,pose='hips'); y.do(.05,dur=.2,L=(24,20,16,'open',0),R=(24,20,16,'open',0),emo='shock'); y.wob(.1,D,'hyaw',16,1.1); k=W0('f09:ten')-.1; y.do(k,dur=.15,lean=10,L=(16,24,20,'open',0),R=(16,24,20,'open',0)); bigd(s,[(k,'10')],(330,330),220); hcam(s,y,1.1,1.3,dy=(50,35))
@shot('F12','f10-0.14')
def _(s):   # i know!
    y,n=two(s,ne='laugh'); D=s.dur; n.do(-1,dur=.01,yaw=-14); n.do(.05,dur=.15,pose='up',emo='laugh'); n.wob(.1,D,'bob',3,3); y.do(-1,dur=.01,mopen=0,emo='curious'); y.do(.2,dur=.2,yaw=34); x=n.bone('head',0)[1:3]; s.cam(0,x[0]-90,x[1]+50,1.3); s.cam(0,x[0]-80,x[1]+40,1.45,dur=D)
@shot('F13','f10:Your-0.12')
def _(s):   # your dad and i have been planning this for two weeks: painting the banner at night
    s.plate('kit_dwide'); D=s.dur; W0=s.T; d=s.actor('dad',(-.50,1.35,0),yaw=24,emo='happy',sit=.42,order=2); n=nad(s,(.50,1.35,0),yaw=-24,emo='grin',sit=.47,order=3); br=lambda cl:(lambda c,a=None,h=None,ang=0:(c.drawLine(-9,13,7,-10,stroke(INK,6)),c.drawLine(-9,13,7,-10,stroke('e8b26a',3.4)),c.drawCircle(-10,14,4,stroke(INK,2.6)),c.drawCircle(-10,14,4,fill(cl)))); d.hold(-1,'R',br('3a7fe0')); n.hold(-1,'R',br('ef4a4a')); [(a.do(-1,dur=.01,hpitch=14,look=(0,-.6)),a.do(-1,dur=.01,R=(2,-14,34,'pinch',0))) for a in(d,n)]; d.wob(0,D,'hroll',3,1.5); n.wob(0,D,'hroll',4,1.9); n.do(D*.55,dur=.25,emo='laugh',hpitch=0,yaw=-46); d.do(D*.6,dur=.25,emo='laugh',hpitch=0,yaw=46)
    def paper(c,t):
        A=s.project(-.50,1.36,.80); B=s.project(.50,1.36,.80); C=s.project(.54,1.06,.80); E_=s.project(-.54,1.06,.80); p=poly([A[:2],B[:2],C[:2],E_[:2]]); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill('fffaf0')); q=s.project(.15,1.21,.80); z=s.ppm(0,1.2,.8)/100*.92; c.save(); c.translate(q[0],q[1]); c.scale(1,.5); eyei(c,0,0,17*z,1.,'ffffff','3a7fe0',.14); u=clamp(t/D); [c.drawLine(-46*z+i*8*z,-6*z,-46*z+i*8*z+5*z*min(1,u*6-i),8*z,stroke('ef4a4a',3*z)) for i in range(4) if u*6>i]; c.restore()
        for X,Y,cl,sl,sg,ph in((-.30+.10*u+.02*math.sin(t*9),1.20,'ef4a4a','e08a3c',-1,0),(.24+.05*math.sin(t*6),1.18,'3a7fe0','ffc53a',1,1)):
            a=s.project(X,Y,.82); g=limb([(a[0]+sg*40*z,a[1]-7*z),(a[0]+sg*17*z,a[1]-13*z)],[11*z,9*z]); c.drawPath(g,stroke(INK,3.6*z)); c.drawPath(g,fill(sl)); c.drawLine(a[0],a[1],a[0]+sg*13*z,a[1]-15*z,stroke(INK,4.6*z)); c.drawLine(a[0],a[1],a[0]+sg*13*z,a[1]-15*z,stroke('e8b26a',2.6*z)); c.drawCircle(a[0],a[1],2.8*z,fill(cl)); c.drawCircle(a[0]+sg*13*z,a[1]-13*z,5.6*z,stroke(INK,3.2*z)); c.drawCircle(a[0]+sg*13*z,a[1]-13*z,5.6*z,fill('fffdf6'))
    s.prop(paper,'front'); rewfull(s,False); s.sfx(0,'whoosh_soft',-7); s.sfx(.2,'phone_typing' if 0 else 'sigh_cloth',-12); x=s.project(0,1.3,1.05); s.cam(0,x[0],x[1],1.35); s.cam(0,x[0],x[1],1.55,dur=D)
@shot('F14','f11-0.14')
def _(s):   # you are not wasting your three-millionth blink
    y,n=two(s,ne='determined'); D=s.dur; W0=s.T; n.do(-1,dur=.01,yaw=-26,L=(10,-4,38,'point',0),lean=8); y.do(-1,dur=.01,emo='curious',mopen=0,yaw=30); n.wob(.1,D,'lean',2.5,3.2); k=W0('f11:three-millionth')-.1; bigd(s,[(k,'3,000,000')],(1330,210),150); s.sfx(k,'pop',-6); x=s.project(1.25,-3.9,1.36); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1]-20,1.4,dur=D)
@shot('F15','f11:staring-0.12')
def _(s):   # staring at a living room wall: blank, beige, paint drying
    s.plate('pentd_doors'); D=s.dur; X,Y=s.project(-.35,-5.0,1.35)[:2]; s.sfx(0,'coo' if 0 else 'clock_ticks',-4); x=(PW*.20,PH*.60); s.cam(0,x[0],x[1],1.9); s.cam(0,x[0]+10,x[1],2.15,dur=D)
    def fly(c,t): a=x[0]+90*math.sin(t*1.7)+40; b=x[1]-30+40*math.sin(t*3.1); c.save(); c.translate(a,b); w=8*abs(math.sin(t*60)); [c.drawOval(sk.Rect.MakeLTRB(-2+sg*2-7,-9-w*.5,sg*9+5,-1),fill('ffffff',.75)) for sg in(-1,1)]; c.drawCircle(0,0,5.5,fill(INK)); c.restore()
    s.prop(fly,'front')
