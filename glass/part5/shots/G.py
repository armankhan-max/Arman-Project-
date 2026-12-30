import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
@shot('G01','g01-0.14')
def _(s):   # one week earlier
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; q=W0('g01:mistake')-.1; c_=s.actor('chloe',(9.7,1.05,0),yaw=8,emo='smug',look=(-.1,-.6),order=3); c_.do(-1,dur=.01,R=(7,-6,33,'grip',0),L=(4,-16,28,'relax',0)); c_.hold(-1,'R',phonep(1.05)); n=s.actor('sienna',(10.55,1.25,0),yaw=-34,emo='grin',look=(-.4,-.4),order=2,mopen=0,teeth=0); r=bree(s,(8.85,1.25,0),yaw=34,emo='grin',look=(.4,-.4),order=2,mopen=0,teeth=0); [a.laugh(.4,D+1,.7) for a in(n,r)]; c_.wob(1.0,D,'hroll',4,1.1); c_.do(q,dur=.25,emo='smug',look=(0,0)); s.prop(lambda c,t:shine(c,*(lambda b:b[:2])(bpx(c_,'wrR',(0,4,2))(t)),120,.35+.1*math.sin(t*7),(150,210,255)),'mid')
    def rw(c,t):   # the pages of a week flying back
        for i in range(7):
            u=(t-.05-i*.13)/.55
            if 0<u<1: c.save(); c.translate(lerp(1500,300,u),lerp(330,250,u)-160*math.sin(math.pi*u)); c.rotate(-200*u); R(c,-60,-70,120,140,10,'ffffff',6); R(c,-60,-70,120,34,10,('ff4a5a','4f86d8','ffc23d')[i%3],0); [c.drawCircle(-34+(j%4)*23,-10+(j//4)*24,5,fill('b9b2dd')) for j in range(12)]; c.restore()
    s.prop(rw,'screen'); s.fade(0,.35,.6,0,col='ffe9c2'); s.sfx(0,'timewarp',0); [s.sfx(.05+i*.13,'crinkle1',-12) for i in range(6)]; s.sfx(q,'dong_low',-2); ap(s,0,9.7,1.1,1.15,1.5); ap(s,.5,9.7,1.1,1.22,1.7,dur=1.6); ap(s,q-.1,9.7,1.1,1.36,2.7,dur=.5)
def runner(s,name,at,**k): return s.actor(name,at,**k)
def track(s): s.plate('track_side'); s.cx0=0
@shot('G02','g02-0.12')
def _(s):   # slow motion
    track(s); W0=s.T; D=s.dur; k=W0('g02:tripping')-.05; g=W0('g02:finish')+.05; RUN=LOOKS['kira']; a=s.actor('kira',(-2.7,.4,0),yaw=64,hyaw=-20,emo='determined',look=(.7,0),order=4); a.walk(-.3,k,(-.2,.4,0),run=True); a.do(k,dur=.35,emo='shock',mopen=0); a.do(k,dur=g-k,ease='lin',at=(.75,.42,0)); a.do(k,dur=(g-k)*.8,ease='smooth',rot=68,lift=.10); a.do(k,dur=.5,R=(16,20,30,'open',0),L=(22,26,26,'open',0),lean=16); a.do(k,dur=.6,fRf=-40,fRu=26,fRp=-60,fLf=-24,fLu=40,fLp=-50); b=s.actor('viewer',(-3.5,2.0,0),cast=LOOKS['run1'],speaker='R1',yaw=66,hyaw=-20,emo='determined'); b.walk(-.3,D+.6,(1.5,2.0,0),run=True); phframe(s); s.grade(sat=.95)
    [s.prop(lambda c,t,i=i:(lambda u:(lambda P:(c.save(),c.translate(*P),c.rotate(200*u+60*i),c.drawPath(limb([(0,-9),(0,9)],[4,4]),fill('ffd23f')),c.restore()))(pk(s,1.6+.3*i,1.6,2.3-.8*u-.2*(i%3))[:2]))(clamp((t-1)/4)),'mid') for i in range(5)]; s.sfx(0,'crowd_cheer',-8); s.sfx(.2,'heartbeat',0); s.sfx(1.4,'heartbeat',0); s.sfx(2.6,'heartbeat',0); s.sfx(k,'timewarp',-4); s.sfx(k+.1,'crowd_gasp',-6); ap(s,0,-1.9,.6,1.0,1.55); ap(s,.03,-.9,.6,1.0,1.55,dur=k); ap(s,k,1.05,.6,.90,1.55,dur=g-k)
@shot('G03','g03-0.14')
def _(s):   # ... and the cartoon slip
    track(s); W0=s.T; D=s.dur; k=W0('g03:cartoon')-.10; b=W0('g03:slip')-.1; a=s.actor('kira',(-.4,.4,0),yaw=66,sit=.15,sitting=0,emo='shock',look=(.7,0),order=4,rot=20,lift=.05,mopen=0); a.do(-1,dur=.01,R=(16,20,30,'open',0),L=(22,26,26,'open',0),fRf=-40,fRu=26,fRp=-60); a.do(k-.55,dur=.5,ease='in',at=(1.2,.4,0),rot=66,lift=.16); a.do(k,dur=.06,lift=0,rot=0,fRf=0,fRu=0,fRp=0); floorpose(a,k,'flat',.08); a.do(k,dur=.1,emo='closed'); a.do(k+.05,dur=1.2,ease='out',at=(1.9,.4,0)); a.touch(k+.02,'R',lambda t:a.bone('chest',t,(4,10,46)),.1,'open'); a.touch(k+.02,'L',lambda t:a.bone('chest',t,(-4,14,46)),.1,'open'); a.do(b+.2,dur=.2,emo='hurt',lean=66)
    s.prop(lambda c,t:dust(c,*pk(s,a.pos.at(t)[0]-.2,.4,.03)[:2],(t-k)%.4,60,10,'ffb59a') if k<t<k+1.2 else None,'mid')
    def nana(c,t):
        u=back(clamp((t-b)/.22),2.0)
        if u<=0: return
        c.save(); c.translate(640,330); c.rotate(-12+7*math.sin(t*13)); c.scale(9*u,9*u); 
        for ang,l in((-38,15),(28,16),(92,13)): c.save(); c.rotate(ang); p=spline([(-3,0),(-4.4,8),(-1,l),(1.6,l-1),(3.6,7),(3,0)],True,.16); c.drawPath(p,stroke(INK,2.)); c.drawPath(p,fill('ffd23f')); c.drawPath(spline([(-1.6,2),(-2.4,8),(0,l-2)],False),stroke('fff0a8',1.1)); c.restore()
        st_=limb([(0,2),(-1,-9)],[4.2,2.2]); c.drawPath(st_,stroke(INK,2.)); c.drawPath(st_,fill('ffd23f')); R(c,-3,-12,4,3.6,.8,'7a5a2a',1.2); c.restore()
        for i in range(3):
            q=((t-b)*1.6+i/3)%1; c.drawArc(sk.Rect.MakeLTRB(640-150-120*q,330-150-120*q,640+150+120*q,330+150+120*q),-50,100,False,stroke('ffffff',14*(1-q),1-q)); c.drawArc(sk.Rect.MakeLTRB(640-150-120*q,330-150-120*q,640+150+120*q,330+150+120*q),130,100,False,stroke('ffffff',14*(1-q),1-q))
    s.prop(nana,'screen'); phframe(s,like=lambda t:0 if t<b else 9); s.prop(lambda c,t:stars(c,*bpx(a,'head',(0,20,0))(t)[:2],t,60) if t>k+1.0 else None,'mid'); s.sfx(k-.5,'slip_whistle',4); s.sfx(k,'boing',2); s.sfx(k+.05,'thump',2); s.sfx(k+.1,'slide',0); s.sfx(b,'pop',2); s.sfx(b+.2,'crowd_laugh',-6); s.shake(k,10,.3); ap(s,0,.4,.5,.85,1.6); ap(s,k,2.0,.5,.70,1.6,dur=.8)
@shot('G04','g04-0.12')
def _(s):   # tag them. all of them.
    s.plate('oak_lkm',blur=10,fg=False); W0=s.T; D=s.dur; a=W0('g04:tagging')-.05; k=W0("g04:jude's")-.05
    def sc(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('fff3df')); R(c,-170,-330,340,230,18,'8fd0ff',5); c.drawRect(sk.Rect.MakeXYWH(-168,-190,336,88),fill('e8674a')); c.save(); c.translate(-20,-168); c.scale(5,5); c.rotate(68); h_=limb([(0,-8),(0,6)],[4.6,4]); c.drawPath(h_,stroke(INK,1.4)); c.drawPath(h_,fill('ffffff')); c.drawCircle(0,-14,6.4,stroke(INK,1.6)); c.drawCircle(0,-14,6.4,fill('fdfcff')); c.drawPath(spline([(-6.4,-15),(0,-22),(6.4,-15),(0,-18)],True,.17),fill('d8344f')); c.restore(); c.drawPath(poly([(96,-250),(136,-226),(96,-202)]),fill('ffffff'))
        for i in range(10):
            u=back(clamp((t-a-.09*i)/.2),1.8)
            if u>0: X=-132+(i%5)*66; Y=-20+(i//5)*84; c.save(); c.translate(X,Y); c.scale(u,u); c.drawCircle(0,0,28,stroke(INK,6)); c.drawCircle(0,0,28,fill('2a2740')); c.drawPath(poly([(18*math.sin(j*math.pi/5)*(1 if j%2==0 else .42),-18*math.cos(j*math.pi/5)*(1 if j%2==0 else .42)) for j in range(10)]),fill('f2b632')); c.restore()
        q=1-.14*math.sin(math.pi*clamp((t-k)/.2)); c.save(); c.translate(0,268); c.scale(q,q); R(c,-150,-48,300,96,48,'ff4a7a' if t<k else '3fc06a',6); p=poly([(-34,-26),(40,0),(-34,26),(-20,0)]); c.drawPath(p,fill('ffffff')); c.restore()
        if t>k: u=(t-k)/.6; c.save(); c.translate(0,268-700*u*u); c.scale(1.4,1.4); c.drawPath(poly([(-30,18),(0,-40),(30,18),(0,4)]),fill('ffffff')); c.restore()
    def f(c,t): pass
    hphone(s,sc,rise=None,x=980,ang=-4); 
    def fing(c,t):
        d=math.exp(-((t-k)/.10)**2); bighand(c,CL,1190,1010+110*(1-d)-70,23,-132,'point',side='R',sleeve='ffffff',cuff='d92b4b')
    s.prop(fing,'screen'); [s.sfx(a+.09*i,'pop',-8+.4*i) for i in range(10)]; s.sfx(k,'message_send',2); s.sfx(k+.1,'whoosh_fast',-4); s.cam(0,.51,.5,1.05); s.cam(.02,.51,.51,1.16,dur=D)
@shot('G04b','g04:varsity-0.20')
def _(s):   # five phones, one buzz
    s.plate('town_side',blur=2); W0=s.T; D=s.dur; X0=s.project(0,0,0)[0]; import numpy as _n
    k=s.actor('kira',px=(1130,1560),ppm=560,yaw=0,emo='neutral',look=(-.1,-.6),smear=0,gl=1,gly=34,order=5); js=[s.actor(n,px=(x,1500),ppm=520,yaw=yw,emo='curious',look=(-.1,-.6),speaker=n.upper(),order=o) for n,x,yw,o in(('j1',360,20,3),('j2',740,12,4),('j3',1530,-12,4),('j4',1920,-20,3))]
    for i,a in enumerate([k]+js): a.do(-1,dur=.01,R=(-7,-9,29,'grip',0)); a.hold(-1,'R',phonep(1.05)); a.do(.25+.05*i,dur=.15,emo='shock' if a is not k else 'dry',mopen=0)
    k.do(.55,dur=.2,emo='angry',look=(0,0),hpitch=4); [a.do(.6,dur=.25,look='kira',emo='scared') for a in js]; k.wob(.6,D+1,'sway',.8,13); s.prop(lambda c,t:[c.drawPath(spline([(1130+g*(90+40*u),700-260*u+16*math.sin(9*u+t*9)) for u in np.linspace(0,1,8)],False),stroke('ffffff',13,.8*clamp((t-.65)/.2))) for g in(-1,1)],'mid'); [s.sfx(.06*i,'phone_buzz',-4) for i in range(4)]; s.sfx(.6,'dong_low',4); s.sfx(.7,'crack1',-6); s.cam(0,.49,.52,1.05); s.cam(.5,.49,.46,1.45,dur=.5)
CS=[(-4.6,1.3,30,3),(-3.7,1.8,-20,12),(1.0,2.3,20,21),(1.9,2.0,-30,34),(3.2,1.5,20,40),(4.0,1.9,-34,46)]
@shot('G05','g05-0.14')
def _(s):   # Friday, lunch
    s.plate('court_wide',fg=False); s.cx0=0; W0=s.T; D=s.dur; q=W0('g05:nobody')-.15; tb(s); L=students(s,CS); [a.laugh(0,q,.7) for a in L]; c_,n,r=bench3(s,'happy'); [a.do(-1,dur=.01,mopen=0,teeth=0) for a in L+[c_,n,r]]; [a.do(q+.05*i,dur=.18,emo='worried',look=(.6 if a.pos.at(0)[0]<2.4 else .3,.05),hyaw=18) for i,a in enumerate(L+[c_,n,r])]; leaves(s,8,5); s.sfx(0,'crowd_murmur',-4); s.sfx(.2,'crowd_laugh',-14); s.sfx(0,'birds_day',-8); s.sfx(q,'record_scratch',-12); s.sfx(q+.3,'wind_soft',2); s.sfx(q+1.4,'heartbeat',2); ap(s,0,.6,1.5,1.5,1.12); ap(s,.03,0,1.5,1.35,1.3,dur=q); ap(s,q,-.7,1.6,1.15,2.1,dur=1.6)
@shot('G06','g06-0.14')
def _(s):   # five jackets
    s.plate('court_ga'); s.cx0=0; W0=s.T; D=s.dur; S_=[('kira',0,0),('j1',-.95,.55),('j2',.95,.55),('j3',-1.85,1.15),('j4',1.85,1.15)]; A=[]
    for i,(n,x,dy) in enumerate(S_):
        a=(kiraf(s,(x*1.05,6.9+dy,0),yaw=0,emo='angry',look=(0,0)) if n=='kira' else s.actor(n,(x*1.05,6.9+dy,0),yaw=0,emo='angry',look=(0,0),speaker=n.upper())); a.walk(-.6,D+.8,(x*.98,3.0+dy*.8,0),turn=0); a.do(-1,dur=.01,lean=3); A.append(a)
    [s.sfx(.25+i*.5,'thump',-1) for i in range(int(D/.5))]; [s.shake(.25+i*.5,4,.18) for i in range(int(D/.5))]; leaves(s,10,7,1.3); s.sfx(.1,'wind_soft',2); s.prop(lambda c,t:[dust(c,*pk(s,x,6.2-1.0*j*.9,.03)[:2],(t-j*.5)%.5,40,6,'fff3dc') for j in range(1) for x in(-1.9,1.9)],'mid'); ap(s,0,0,6.5,1.9,1.45); ap(s,.03,0,4.4,1.25,1.75,dur=D)
@shot('G06b','g06:march-0.10')
def _(s):   # in step
    s.plate('court_gal'); s.cx0=0; W0=s.T; D=s.dur
    for n,x,dy in(('kira',0,0),('j1',-.85,.5),('j2',.85,.5),('j3',-1.65,1.0),('j4',1.65,1.0)):
        a=(kiraf(s,(x,4.6+dy,0),yaw=0,look=(0,0)) if n=='kira' else s.actor(n,(x,4.6+dy,0),yaw=0,emo='angry',look=(0,0),speaker=n.upper())); a.walk(-.4,D+.5,(x*.95,2.35+dy,0),turn=0)
    [s.sfx(.1+i*.5,'thump',2) for i in range(4)]; [s.shake(.1+i*.5,7,.2) for i in range(4)]; leaves(s,6,9,1.4); ap(s,0,0,3.4,.35,2.0); ap(s,.03,0,3.2,.75,1.6,dur=D)
@shot('G07','g07-0.12')
def _(s):   # herself
    s.plate('court_gal'); s.cx0=0; W0=s.T; D=s.dur; J=[s.actor(n,(x,3.7,0),yaw=yw,emo='angry',look=(0,0),speaker=n.upper(),pose='crossed',order=1) for n,x,yw in(('j1',-1.05,14),('j2',1.05,-14))]; k=kiraf(s,(0,2.75,0),yaw=0,look=(0,.05),order=4,pose='hips'); k.do(.5,dur=.4,hroll=-4); [idle(a,i,D) for i,a in enumerate(J)]; leaves(s,8,11,1.2); q=W0('g07:spotless')-.1; s.prop(lambda c,t:[PR.sparkle(c,*(lambda b:b[:2])(bpx(k,'chest',(x,y,14))(t)),90*math.sin(math.pi*clamp((t-q-d)/.55)),1,'ffffff') for x,y,d in((-10,4,0),(11,-8,.28),(-6,-18,.55))],'mid'); [s.sfx(q+d,'coin_ding',-8) for d in(0,.28,.55)]; s.sfx(.05,'whoosh_soft',0); s.sfx(1.2,'sigh_cloth',-4); k.wob(0,D+1,'wind',.5,.7) if 0 else None; ap(s,0,0,2.8,.12,2.6); ap(s,.03,0,2.8,.75,2.0,dur=q-.1); ap(s,q,0,2.8,1.42,2.05,dur=1.2)
@shot('G07b','g07:taped-0.12')
def _(s):   # knuckles
    s.plate('court_gal',blur=9,fg=False); W0=s.T; D=s.dur
    def f(c,t):
        u=smooth(t/.35); m=(t-.45)
        for g,h in((-1,'R'),(1,'L')):
            x=960+g*lerp(520,205,u)+(g*-14*math.sin(clamp(m/.12)*3.14) if m>0 else 0); bighand(c,CL,x+g*60,620,25,-90-g*30,'fist',side=h,sleeve='ffffff',cuff='f2b632',who='kira')
        if m>0: PR.burst(c,960,420,m,r=300,n=14,col='ffffff')
    s.prop(f,'screen'); s.sfx(.45,'thump',2); s.sfx(.5,'crack1',0); s.shake(.45,7,.2); s.cam(0,.5,.5,1.1); s.cam(.02,.5,.48,1.22,dur=D)
@shot('G07c','g07:and-0.10')
def _(s):   # her eyes
    s.plate('court_gal',blur=7,fg=False); W0=s.T; D=s.dur; q=W0('g07:murder')-.15; k=s.actor('kira',px=(1130,1700),ppm=930,yaw=2,emo='angry',look=(0,0),smear=0,gl=1,gly=0,hpitch=5); k.touch(q-.2,'R',lambda t:k.bone('head',t,(-22,1,16)),.2,'pinch'); k.do(q,dur=.3,gly=-15,hpitch=11,look=(0,.35)); k.touch(q+.5,'R',None,.3); k.blinks[:]=[]; s.prop(lambda c,t:[shine(c,*(lambda b:b[:2])(bpx(k,'head',(g*9,1,20))(t)),150,.35*smooth((t-q-.1)/.3)*(1+.2*math.sin(t*9)),(255,70,60)) for g in(-1,1)],'mid'); tint(s,'c01030',lambda t:.11*smooth((t-q)/.3)); s.sfx(q,'sigh_cloth',-4); s.sfx(q+.15,'dong_low',4); s.sfx(q+.2,'heartbeat',4); s.cam(0,.5,.42,1.25); s.cam(q,.5,.40,1.75,dur=.7)
