import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
def wavek(s,a,t,i): a.do(t,dur=.2,pose='wave'); return a
def tray7(c,kind): R(c,-19,-3,38,5,2,'e2574c' if kind else '4f86d8',2.4); c.save(); c.translate(-7,-3); (fryb(c,1.) ); c.restore(); c.save(); c.translate(9,-4); cookp(c,.75); c.restore()
@shot('I01','i01-0.14')
def _(s):   # three tables
    s.plate('caf_lane'); s.cx0=0; W0=s.T; D=s.dur; w=W0('i01:wave')-.15; ck=W0('i01:cookies')-.15; fr=W0('i01:fries')-.15; T=[]
    for i,(X,Y,yw,sd) in enumerate(((-3.0,2.1,40,6),(-2.15,1.75,34,16),(.15,3.3,0,25),(.95,3.35,-6,38),(2.55,1.75,-34,47),(3.4,2.1,-40,58))): a=s.actor('viewer',(X,Y,0),cast=Look(**{**crowd_look(sd).__dict__,'outfit':'varsity','top':('4f86d8','4f86d8','3fa96a','3fa96a','ee5f7a','ee5f7a')[i],'sleeve':'ffffff'}),yaw=yw,emo='happy' if i%2 else 'grin',look=(.0,.0),speaker=f'ST{i}',order=3 if Y<2 else 1,seed=i); mq(a,-1,0 if i%2 else 1); T.append(a); a.do(w+.12*i,dur=.2,**{'pose':'wave'}) ; s.sfx(w+.12*i,'whoosh_soft',-12)
    for i,t,pr in((1,ck,lambda c,a=None,h=None,ang=0:(c.translate(0,6),cookp(c,1.5))),(4,ck+.2,lambda c,a=None,h=None,ang=0:(c.translate(0,6),cookp(c,1.5))),(5,fr,lambda c,a=None,h=None,ang=0:(c.translate(0,6),fryb(c,1.5))),(0,fr+.15,lambda c,a=None,h=None,ang=0:(c.translate(0,6),fryb(c,1.5)))): a=T[i]; a.do(t,dur=.25,ease='back',L=(18,6,28,'grip',0)); a.hold(t-.02,'L',pr); s.sfx(t,'pop',-4)
    y=s.actor('tum',(.1,.35,0),yaw=180,emo='neutral',order=7,pack=1); y.walk(-.3,1.6,(.1,1.0,0),turn=180); y.do(w+.4,dur=.3,hyaw=-30); y.do(ck+.3,dur=.3,hyaw=34); s.sfx(.05,'cafeteria_ambience',2); s.sfx(w+.2,'crowd_cheer',-10); ap(s,0,0,2,1.3,1.12); ap(s,.03,0,2.4,1.25,1.45,dur=ck); ap(s,ck,.3,2.4,1.25,1.7,dur=1.4)
NT=(.35,.78,.76); MA,YL=(1.32,1.0,0),(-.62,1.0,0)
def onT(s,fr=9,layer='mid',gone=lambda t:0,cx=-.31):
    at3(s,NT[0]+cx,.74,.765,lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(-13,-3.6,13,3.6),stroke(INK,2.2)),c.drawOval(sk.Rect.MakeLTRB(-13,-3.6,13,3.6),fill('eef4ff')),c.translate(0,1),fryb(c,1.12,9,int(gone(t)))),layer)
    at3(s,NT[0]+.36,.95,.765,lambda c,t:teac(c,.82,.8),layer); at3(s,NT[0]-.02,.99,.765,lambda c,t:teac(c,.82,1.),layer)
def mayan(s,**k):
    d=dict(yaw=-26,hyaw=6,emo='smug',look=(-.4,0),order=3); d.update(k); m=s.actor('maya',MA,sit=.44,sitting=1,**d); m.do(-1,dur=.01,R=(2,-24,26,'relax',0),L=(2,-24,24,'relax',0)); return mq(m)
def nook(s,cam='nook_mid'): s.plate(cam,fg=True); s.cx0=.35
def bagch(s,t1=1e9,layer='back'): at3(s,-.62,.98,.46,lambda c,t:totep(c,1.0),layer,t1=t1)
@shot('I02','i02-0.12')
def _(s):   # the corner table
    nook(s,'nook_wide'); W0=s.T; D=s.dur; q=W0('i02:Maya')-.1; bagch(s); onT(s); m=mayan(s,look=(-.2,-.5),emo='happy'); m.do(-1,dur=.01,R=(-2,-20,30,'pinch',0)); m.hold(-1,'R',marker(1.)); m.wob(0,q+.8,'hpitch',3,1.4); m.do(q+.9,dur=.3,look=(-.8,.05)); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((960,300),1100,[skc('ffe9b0',.05),skc('ffe9b0',0)]))),'screen'); s.sfx(.05,'cafeteria_ambience',-6); ap(s,0,-.3,1.5,1.35,1.12); ap(s,.03,.45,1.2,1.05,1.75,dur=D)
@shot('I02b','i02:paint-stained-0.14')
def _(s):   # saved seat
    nook(s,'nook_mid'); W0=s.T; D=s.dur; bagch(s); onT(s); m=mayan(s); m.do(.3,dur=.4,look=(-.7,-.2)); m.do(1.0,dur=.4,ease='smooth',R=(24,-4,26,'open',0)); s.prop(lambda c,t:PR.sparkle(c,*pk(s,-.5,.95,.78)[:2],80*math.sin(math.pi*clamp((t-.5)/.6)),1,'ffffff'),'mid'); s.sfx(.5,'coin_ding',-10); s.sfx(1.05,'sigh_cloth',-8); ap(s,0,-.55,1.,.75,2.3); ap(s,.6,.2,1.,.98,1.4,dur=1.2)
@shot('I03','i03-0.12')
def _(s):   # straight past
    s.plate('caf_lane'); s.cx0=0; W0=s.T; D=s.dur; q=W0('i03:past')-.1; T=[]
    for i,(X,Y,yw,sd) in enumerate(((-2.4,2.3,30,6),(-1.35,2.5,20,16),(1.2,2.5,-10,38),(2.2,2.3,-24,47),(3.2,2.4,-30,58))): a=s.actor('viewer',(X,Y,0),cast=Look(**{**crowd_look(sd).__dict__,'outfit':'varsity','top':('4f86d8','4f86d8','3fa96a','ee5f7a','ee5f7a')[i],'sleeve':'ffffff'}),yaw=-60,emo='happy',look=(-.6,0),speaker=f'ST{i}',order=1,seed=i,pose='wave' if i%2 else 'rest'); mq(a); t=.55+.42*i; a.do(t-.25,dur=.25,yaw=0,look=(0,0)); a.do(t+.35,dur=.3,yaw=46,look=(.7,0),emo='curious',pose='rest'); mq(a,t+.37); T.append(a)
    y=s.actor('tum',(-3.6,1.15,0),yaw=70,emo='gentle',look=(.6,.05),order=6,pack=1); y.walk(-.2,D+.3,(3.6,1.15,0)); y.do(q,dur=.3,R=(24,4,14,'open',0)); y.do(q+.7,dur=.3,pose='rest'); [s.sfx(.1+.5*i,'footsteps_walk',-4) for i in range(int(D/1.1)+1)]; s.sfx(.05,'cafeteria_ambience',-2); ap(s,0,-2.6,1.4,1.2,1.6); ap(s,.03,2.6,1.4,1.2,1.6,dur=D,ease='lin')
YS=(-1.35,1.15,0)
@shot('I04','i04-0.16')
def _(s):   # is this seat taken
    nook(s,'nook_mid'); W0=s.T; D=s.dur; q=W0('i04:seat')-.15; bagch(s); onT(s); m=mayan(s,look=(-.1,-.5),emo='neutral'); y=s.actor('tum',(-1.42,1.25,0),yaw=40,hyaw=-10,emo='curious',look=(.6,-.1),order=2,pack=1); y.do(-1,dur=.01,pose='clasp'); y.do(q,dur=.25,L=(26,-14,18,'open',0),lean=5,hroll=5); m.do(.35,dur=.25,look=(-.7,.1)); m.do(1.2,dur=.3,emo='smug',look=(-.7,.15)); mq(m,1.22); s.sfx(.05,'cafeteria_ambience',-8); ap(s,0,-.05,1.1,1.10,1.32); ap(s,.03,-.20,1.1,1.12,1.48,dur=D)
@shot('I05','i05-0.14')
def _(s):   # saving it
    nook(s,'nook_mid'); W0=s.T; D=s.dur; q=W0('i05:best')-.15; bagch(s); onT(s); m=mayan(s,look=(-.7,.15),emo='smug'); m.do(.15,dur=.3,R=(6,-6,30,'open',0)); m.do(q-.4,dur=.3,R=(-8,-14,20,'flat',0),look=(-.2,.6)); m.do(q,dur=.25,emo='happy',hroll=-6,look=(-.7,.15)); y=s.actor('tum',(-1.42,1.25,0),yaw=40,hyaw=-10,emo='curious',look=(.6,-.1),order=2,pack=1); y.do(q+.4,dur=.3,emo='warm'); mq(y,q+.42); s.sfx(q,'coin_ding',-14); ap(s,0,.75,1.,1.05,1.9); ap(s,.03,.85,1.,1.08,2.4,dur=D)
@shot('I06','i06-0.14')
def _(s):   # one of her fries
    nook(s,'nook_mid'); W0=s.T; D=s.dur; q=W0('i06:stealing')-.15; g=q+.45; bagch(s); onT(s,gone=lambda t:4 if t>g else 0); m=mayan(s,look=(-.7,.15),emo='smug'); y=s.actor('tum',(-1.30,1.2,0),yaw=42,hyaw=-12,emo='dry',look=(.6,.0),order=5,pack=1); y.do(.2,dur=.4,look=(.1,.7),emo='smug'); y.do(1.4,dur=.4,look=(.6,-.1)); y.do(1.2,dur=.35,pose='shrug' if 0 else 'mid'); y.do(1.9,dur=.3,pose='rest'); y.do(q-.2,dur=.5,ease='smooth',lean=17,at=(-1.00,1.05,0)); FP=lambda t:(NT[0]-.33,.66,.95); y.do(q-.1,dur=.001,armh=2); y.do(q-.1,dur=.4,armx=.55); y.touch(q-.1,'L',FP,.5,'pinch'); y.do(g+.08,dur=.4,armx=0); y.touch(g+.08,'L',lambda t:y.bone('head',t,(9,-14,29)),.45,'pinch'); y.do(g+.1,dur=.4,lean=2); 
    s.prop(lambda c,t:(lambda b,k:(c.save(),c.translate(b[0]+3*k,b[1]-4*k),c.rotate(30),R(c,-1.3*k,-9*k,2.6*k,14*k,.6*k,'ffd04a',1.5*k),c.restore()))((lambda a,b,u:(lerp(a[0],b[0],u),lerp(a[1],b[1],u)))(pk(s,*FP(t)),bpx(y,'head',(9,-10,29))(t),smooth((t-g-.08)/.45)),bpx(y,'head',(0,0,0))(t)[2]/100) if g<=t<D-.1 else None,'top'); m.do(q-.1,dur=.25,look=(-.3,-.6),emo='curious'); mq(m,q-.08); m.do(g+.05,dur=.2,emo='shock',look=(-.7,.1)); mq(m,g+.07); m.do(g+.6,dur=.3,emo='happy'); mq(m,g+.62); s.sfx(q,'whoosh_soft',-6); s.sfx(g,'pop',-2); s.sfx(g+.55,'crinkle1',-10); ap(s,0,-.5,1.1,1.12,1.75); ap(s,1.5,-.15,1.1,1.05,1.75,dur=1.2)
@shot('I07','i07-0.12')
def _(s):   # the bag comes off
    nook(s,'nook_mid'); W0=s.T; D=s.dur; p=W0('i07:pulls')-.1; a=W0('i07:asks')-.2; onT(s,gone=lambda t:4); m=mayan(s,look=(-.7,.15),emo='grin'); mq(m,-1,1); G=lambda t:smooth((t-p-.3)/.7); bx=lambda t:(lerp(-.62,.78,G(t)),lerp(.98,1.45,G(t)),lerp(.46,.03,G(t))+.62*math.sin(math.pi*G(t)))
    at3(s,lambda t:bx(t)[0],lambda t:bx(t)[1],lambda t:bx(t)[2],lambda c,t:totep(c,1.),'back')
    m.touch(p-.05,'R',lambda t:(bx(t)[0],bx(t)[1]-.02,bx(t)[2]+.38),.3,'grip'); m.do(p,dur=.3,lean=16); m.touch(p+1.0,'R',None,.3); m.do(p+1.,dur=.35,lean=0); m.do(p+1.05,dur=.2,emo='happy'); mq(m,p+1.07)
    y=s.actor('tum',(-1.30,1.35,0),yaw=42,hyaw=-12,sit=.44,sitting=0,emo='warm',look=(.6,-.1),order=1,pack=1); mq(y); y.do(p+.9,dur=.75,ease='smooth',at=(-.62,1.0,0),yaw=28); y.do(p+1.2,dur=.45,ease='smooth',sitting=1); y.do(p+.92,dur=.2,pack=0); y.do(p+1.8,dur=.3,L=(2,-22,26,'relax',0),R=(2,-24,24,'relax',0)); y.do(a+.2,dur=.4,emo='happy',look=(.7,.1)); mq(y,a+.22)
    m.do(a,dur=.35,L=(8,-10,24,'grip',0),R=(8,-10,24,'grip',0),look=(-.7,.1)); m.wob(a+.35,D+1,'twist',4,2.6); m.wob(a+.35,D+1,'hroll',4,1.3)
    s.prop(lambda c,t:(lambda u:(c.save(),c.translate(*pk(s,.33,1.,1.62)[:2]),c.scale(u*2.0,u*2.0),c.drawOval(sk.Rect.MakeLTRB(-46,-30,46,28),stroke(INK,5)),c.drawOval(sk.Rect.MakeLTRB(-46,-30,46,28),fill('ffffff')),padic(c),c.restore()) if u>.01 else None)(back(clamp((t-a-.25)/.25),1.4)),'top')
    s.sfx(p,'sigh_cloth',0); s.sfx(p+.9,'thump',-8); s.sfx(p+1.6,'seat_creak',-6); s.sfx(a+.25,'pop',-4); s.sfx(.05,'cafeteria_ambience',-8); ap(s,0,.75,1.,1.08,2.1); ap(s,p-.1,.15,1.,1.0,1.55,dur=.8); ap(s,a-.2,.33,1.,1.14,1.62,dur=1.0)
def padic(c): 
    p=spline([(-24,-10),(24,-10),(30,10),(20,14),(11,5),(-11,5),(-20,14),(-30,10)],True,.14); c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill('5b6fe0')); [c.drawCircle(x,y,2.6,fill(q)) for x,y,q in((13,-5,'ffd23f'),(18,0,'ee5f7a'),(13,4,'4fc06a'),(8,0,'8fd0ff'))]; R(c,-19,-2.4,12,4,1,'ffffff',0); R(c,-15,-6.4,4,12,1,'ffffff',0)
