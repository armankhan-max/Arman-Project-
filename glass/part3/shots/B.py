import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
@shot('B01','b01-0.12')
def _(s):   # lunch. a leg is waiting
    s.plate('caf_lane'); W0=s.T; D=s.dur; kids(s,(1,)); y=tyl(s,(-2.7,.1,0),yaw=88,emo='dry',look=(.7,0)); carry(s,y,((-9,milk),(5,applei))); y.walk(-.4,D+.6,(-.75,.1,0)); y.do(-1,dur=.01,hyaw=-34); b=bree(s,(.18,.75,0),yaw=-38,emo='smug',look='tum',pose='crossed'); b.do(W0('b01:leg')-.12,dur=.2,emo='grin'); legout(b,W0('b01:leg')-.02,1.,.28); m=s.actor('maya',(2.5,.15,0),yaw=-88,emo='warm',look=(-.7,0)); carry(s,m,((-6,SPOON),(10,TOAST)),side=-1,col='4f9fe0'); m.walk(0,D+1.2,(1.15,.15,0)); m.do(-1,dur=.01,hyaw=34)
    s.sfx(0,'cafeteria_ambience',-9); s.sfx(W0('b01:leg'),'whoosh_soft',0); s.sfx(0,'footsteps_walk',-7); ap(s,0,-.5,.4,1.02,1.12); ap(s,.1,-.35,.5,1.0,1.42,dur=D+.3)
@shot('B02','b01:trip-0.10')
def _(s):   # low: the leg, the shoes coming
    s.plate('caf_low'); W0=s.T; D=s.dur; y=tyl(s,(-1.75,.1,0),yaw=88,emo='dry'); carry(s,y,((-9,milk),(5,applei))); y.walk(-.6,D+.15,(-.42,.1,0)); b=bree(s,(.30,.78,0),yaw=-42,emo='grin',look='tum',pose='crossed'); legout(b,-1,1.,.01); b.wob(0,D,'fRu',2.2,1.7); s.prop(lambda c,t:shine(c,*bpx(b,'anR')(t)[:2],150,.16+.1*math.sin(t*7)),'mid')
    [s.sfx(.05+.42*i,'thump',-15+2*i) for i in range(5)]; s.sfx(0,'cafeteria_ambience',-16); s.sfx(0,'heartbeat',-8); ap(s,0,-.15,.4,.44,1.28); ap(s,.02,-.02,.4,.40,1.66,dur=D)
HI=(-27,37,8)
ME=(5,-2,36,'open',0)
@shot('B03','b02-0.24')
def _(s):   # shin meets shin; and then the acting begins
    s.plate('caf_lane'); W0=s.T; D=s.dur; h=.26; st=W0('b02:pretend')+.12; kids(s,(1,)); b=bree(s,(.30,.80,0),yaw=-38,emo='grin',look='tum',pose='crossed'); legout(b,-1,1.,.01); b.do(h,dur=.08,emo='shock',fRf=14,fRu=22); b.do(h+.12,dur=.2,emo='hurt',pose='rest',crouch=.12,lean=12); b.tremble(h+.05,h+.9,1.4); b.touch(h+.25,'R',lambda t:b.bone('knR',t,(0,-6,12)),.2,'grip'); b.touch(h+.28,'L',lambda t:b.bone('knR',t,(5,-12,12)),.2,'grip')
    y=tyl(s,(-.72,.05,0),yaw=88,emo='dry',look=(.7,-.2)); y.walk(-.4,h,(-.32,.05,0)); y.do(-1,dur=.01,hyaw=-34); pt=carry(s,y,((-9,milk),(5,applei)),hands='R',off=lambda t:upto(t,st-.02,(27,-13,6),HI,.3),tilt=lambda t:(0 if t<st else 9*math.sin((t-st)*9)*smooth((t-st)/.15))); y.touch(-5,'L',lambda t:y.bone('chest',t,(27,-16,0)),.01,'flat'); y.do(h+.05,dur=.14,look='cam',emo='smug',yaw=62,hyaw=-16); y.do(st-.02,dur=.1,emo='shock',look=(.7,.2),hyaw=-24); y.touch(st,'L',None,.12); y.do(st,dur=.16,lean=22,ease='out',L=(16,20,34,'open',0),fRf=30,fRu=10); y.do(st+.18,dur=.22,at=(-.02,.05,0),lean=28,fRu=0,fRf=22,L=(26,-4,26,'open',0)); y.do(st+.42,dur=.2,fLf=30,fLu=14,L=(14,26,30,'open',0),lean=18); y.do(st+.62,dur=.3,at=(.22,.05,0),lean=30,fLu=0,L=(24,2,34,'open',0))
    m=s.actor('maya',(2.0,.15,0),yaw=-88,emo='curious',look=(-.7,0)); carry(s,m,((-6,SPOON),(10,TOAST)),side=-1,col='4f9fe0'); m.walk(-.5,st+.3,(1.35,.15,0)); m.do(-1,dur=.01,hyaw=34); m.do(st+.2,dur=.2,emo='shock',yaw=-62,hyaw=0)
    s.prop(lambda c,t:PR.burst(c,*pk(s,-.10,.2,.22)[:2],t-h,r=170,n=12,col='ffe27a'),'mid'); s.sfx(h,'clang',-3); s.sfx(h,'thump',2); s.sfx(st,'shoe_squeak',2); s.sfx(0,'cafeteria_ambience',-14); s.shake(h,9,.25); ap(s,0,.05,.4,.75,1.75); ap(s,h+.15,.35,.4,.95,1.40,dur=.7)
@shot('B04','b03-0.14')
def _(s):   # one long take: the stumble, the slip, the hand on the elbow
    s.plate('caf_lane'); W0=s.T; D=s.dur; g=W0('b03:catches')+.10; sl=W0('b03:noticing')-.1; kids(s,(1,2)); b=bree(s,(-.72,.85,0),yaw=50,emo='hurt',look=(.3,-.8)); b.do(-1,dur=.01,crouch=.12,lean=14); b.touch(-1,'R',lambda t:b.bone('knR',t,(0,-6,12)),.01,'grip'); b.touch(-1,'L',lambda t:b.bone('knR',t,(5,-12,12)),.01,'grip'); b.tremble(0,D,.7); b.wob(0,D,'lift',.02,2.4)
    y=tyl(s,(-.20,.05,0),yaw=62,hyaw=-24,emo='shock',look=(.8,.1)); y.do(-1,dur=.01,lean=28,L=(24,2,34,'open',0)); pt=carry(s,y,((-9,milk),(5,applei)),hands='R',off=HI,tilt=lambda t:7*math.sin(t*7)*(1-smooth((t-g)/.2))); y.do(.0,dur=.3,at=(.04,.05,0),fRf=26,fRu=8,lean=20); y.do(.32,dur=.2,fRu=0,L=(14,24,30,'open',0)); y.do(.55,dur=.3,at=(.22,.05,0),fLf=28,fLu=10,lean=28); y.do(.88,dur=.2,fLu=0,L=(24,8,36,'open',0)); y.do(sl,dur=.3,at=(.40,.05,0),lean=20); y.do(g-.05,dur=.14,emo='determined',look='maya'); y.do(g+.7,dur=.25,look='cam',emo='dry'); y.do(g+1.3,dur=.2,emo='smug',look='maya')
    mt=lambda t:-18*smooth((t-sl)/.35)*(1-smooth((t-g)/.16))+5*math.sin((t-sl)*16)*math.exp(-max(0,t-g)*4)*(1 if t>sl else 0)
    m=s.actor('maya',(1.18,.15,0),yaw=-62,hyaw=16,emo='shock',look=(-.8,0)); carry(s,m,((-6,lambda c,t:bowls(c,-mt(t)*1.3+6*math.sin(t*9)*(t>sl),.92,t)),(10,TOAST)),side=-1,col='4f9fe0',hands='R',off=lambda t:(lambda u:(lerp(28,-34,u),lerp(-6,6,u)+22*u*(1-u)*2,lerp(4,0,u)))(smooth((t-sl)/.42)),tilt=mt); m.do(-1,dur=.01,L=(4,-26,26,'flat',0))
    m.do(sl-.1,dur=.2,lean=-8); m.do(sl+.05,dur=max(.3,g-sl-.05),ease='grav',lean=-32,at=(1.20,.15,0),fRf=18,fRu=16,emo='scared',L=ME); m.do(g,dur=.10,ease='out',lean=-25,emo='shock'); m.do(g+.3,dur=.7,lean=-4,fRf=0,fRu=0,emo='wow',look='tum')
    y.touch(g-.16,'L',lambda t:m.bone('elL',t,(-3,-3,7)),.16,'grip'); s.prop(lambda c,t:PR.burst(c,*bpx(m,'elL',(-3,-3,7))(t)[:2],t-g,r=150,n=12,col='ffffff'),'mid')
    s.sfx(.05,'shoe_squeak',-2); s.sfx(.6,'shoe_squeak',-5); s.sfx(sl,'whoosh_soft',2); s.sfx(g,'catch',6); s.sfx(g,'thump',0); s.sfx(0,'cafeteria_ambience',-14); s.shake(g,8,.2); ap(s,0,.35,.4,.95,1.38); ap(s,sl-.1,.85,.3,1.02,1.60,dur=g-sl); ap(s,g+.02,1.0,.2,1.10,2.1,dur=.9)
@shot('B05','b04-0.12')
def _(s):   # like a stone pillar
    s.plate('caf_lane'); W0=s.T; D=s.dur; k=W0('b04:stone')-.05; kids(s,(1,2)); y=tyl(s,(.40,.05,0),yaw=62,hyaw=-24,emo='dry',look=(.7,0)); y.do(-1,dur=.01,lean=8,fRf=16,fLf=-14); carry(s,y,((-9,milk),(5,applei)),hands='R',off=HI); m=s.actor('maya',(1.16,.15,0),yaw=-62,hyaw=16,emo='wow',look='tum'); m.do(-1,dur=.01,lean=-18,L=ME); carry(s,m,((-6,SPOON),(10,TOAST)),side=-1,col='4f9fe0',hands='R',off=(-34,6,0)); y.touch(-1,'L',lambda t:m.bone('elL',t,(-3,-3,7)),.01,'grip'); y.do(k,dur=.14,marble=1); m.wob(k+.2,D,'lean',2.5,2.4); m.do(k+.25,dur=.15,emo='curious')
    s.prop(lambda c,t:rays(s,*pk(s,.45,.1,1.0)[:2],t,'fff3c0',.42*smooth((t-k)/.12),16)(c,t),'back'); s.prop(lambda c,t:dust(c,*pk(s,.34,.0,.02)[:2],t-k,120,16,'f3ead8',4),'mid'); s.sfx(k,'dong_low',-2); s.sfx(k,'clang',-8); s.sfx(k,'thump',6); s.shake(k,16,.3); ap(s,0,.78,.1,1.0,1.62); ap(s,k,.74,.1,.98,1.82,dur=.14,ease='out')
@shot('B06','b05-0.10')
def _(s):   # the soup makes up its mind
    s.plate('caf_lane',blur=2); W0=s.T; D=s.dur; k=.34; h=k+.70; y=tyl(s,(.40,.05,0),yaw=62,hyaw=-24,emo='shock',look=(.7,.3)); y.do(-1,dur=.01,lean=8); carry(s,y,((-9,milk),(5,applei)),hands='R',off=HI); m=s.actor('maya',(1.16,.15,0),yaw=-62,hyaw=16,emo='shock',look=(-.6,.4)); m.do(-1,dur=.01,lean=-14,L=ME); T_=lambda t:13*math.sin((t-.02)*8)*math.exp(-1.6*t); carry(s,m,((-6,lambda c,t:bowls(c,-T_(t)*1.4,1.1,t)),(12,TOAST)),side=-1,col='4f9fe0',hands='R',off=(-34,6,0),tilt=T_); y.touch(-1,'L',lambda t:m.bone('elL',t,(-3,-3,7)),.01,'grip'); y.do(h-.05,dur=.05,stain=0); y.do(h,dur=.12,stain=1.15); y.do(h+.05,dur=.2,look=(.5,-.6),emo='dry'); m.do(k+.05,dur=.2,lean=-22,lid=.3); m.do(h+.15,dur=.5,lean=-3,emo='wow',lid=1,look=(-.7,-.4))
    src=bpx(m,'chest',(34,16,4)); hit=bpx(y,'elL',(9,4,6))
    def blob(c,t):
        u=(t-k)/(h-k)
        if not 0<u<1.12: return
        a=src(k); b=hit(h); p=a[2]; P_=[]
        for j in range(9): v=clamp(u-j*.035); P_.append((lerp(a[0],b[0],v),lerp(a[1],b[1],v)-p*.50*4*v*(1-v),p*(.070-.0062*j)))
        for x,yy,r_ in P_: c.drawCircle(x,yy,r_+5,fill(INK))
        for x,yy,r_ in P_: c.drawCircle(x,yy,r_,fill(SOUP))
        for x,yy,r_ in P_[:4]: c.drawCircle(x-r_*.3,yy-r_*.35,r_*.32,fill('ffb39a'))
    s.prop(blob,'mid'); splashes(s,[(k,src,1.5,7,-110,45),(h,hit,1.8,22,-90,80)],col=SOUP); s.sfx(k-.05,'whoosh_soft',0); s.sfx(k,'splash',-4); s.sfx(h,'splat',4); ap(s,0,.95,.1,1.12,1.9); ap(s,.05,.74,.1,1.15,2.15,dur=D)
