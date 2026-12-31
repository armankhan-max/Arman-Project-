import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
CX,SX,BX=(9.25,1.6,0),(8.35,1.75,0),(10.15,1.75,0)
def three(s,emo='nervous',look=(0,0),phone=True,**k):
    c_=s.actor('chloe',CX,yaw=0,emo=emo,look=look,order=3,**k); n=s.actor('sienna',SX,yaw=8,emo=emo,look=look,order=2); r=s.actor('g1',BX,yaw=-8,emo=emo,look=look,order=2,speaker='BREE'); [mq(a) for a in(c_,n,r)]
    if phone: r.do(-1,dur=.01,L=(6,-14,24,'grip',0)); r.hold(-1,'L',phonep(1.2,True,lambda:1))
    return c_,n,r
@shot('H01','h01-0.12')
def _(s):   # waiting by the locker
    hall7(s); W0=s.T; D=s.dur; c_,n,r=three(s,look=(-.6,0)); n.do(-1,dur=.01,pose='clasp'); c_.do(-1,dur=.01,pose='clasp'); T=[W0('h01:Chloe')-.08,W0('h01:Sienna')-.08,W0('h01:Bree')-.08]
    for a,t in zip((c_,n,r),T): a.do(t,dur=.2,look=(0,0),crouch=.03); a.do(t+.2,dur=.2,crouch=0); s.sfx(t,'pop',-8)
    s.sfx(.1,'class_murmur',-6); ap(s,0,9.25,1.6,1.15,1.35); ap(s,T[0]-.15,9.25,1.6,1.32,2.7,dur=.25); ap(s,T[1]-.12,8.45,1.7,1.28,2.7,dur=.22); ap(s,T[2]-.12,10.05,1.7,1.28,2.7,dur=.26)
@shot('H02','h02-0.12')
def _(s):   # usually
    s.plate('oak_lkm',blur=3); s.cx0=9.8; W0=s.T; D=s.dur; q=W0('h02:phones')-.12; s.grade(sat=.7); tint(s,'6a5ae0',.12)
    P=[(8.1,1.7,10,5),(8.85,1.2,4,18),(9.6,1.75,0,29),(10.4,1.25,-6,44),(11.2,1.7,-12,53)]
    for i,(X,Y,yw,sd) in enumerate(P): a=s.actor('viewer',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo='grin' if i%2 else 'smug',look=(0,0),speaker=f'ST{i}',order=2 if Y>1.5 else 4,seed=i); mq(a,-1,1 if i%2 else 0); a.do(q+.13*i,dur=.18,ease='back',R=(16,14,26,'grip',0)); a.hold(q+.13*i-.03,'R',phonep(1.5,True,lambda:1)); s.sfx(q+.13*i,'pop',-4); s.sfx(q+.13*i+.25,'shutter',-8); a.laugh(q+.5,D+1,.7)
    s.prop(lambda c,t:[PR.sparkle(c,960+(x-9.6)*430,470+60*math.sin(x*3),120*math.sin(math.pi*clamp((t-q-.3-.17*i)/.3)),1,'ffffff') for i,(x,*_) in enumerate(P)],'screen'); s.sfx(q+.5,'crowd_laugh',-10); ap(s,0,9.6,1.5,1.25,1.7); ap(s,q,9.6,1.5,1.28,1.95,dur=1.)
@shot('H03','h03-0.12')
def _(s):   # put it away
    hall7(s); W0=s.T; D=s.dur; p=W0('h03:put')-.1; g=W0('h03:walks')-.15; c_,n,r=three(s,'worried',(0,0)); r.do(-1,dur=.01,L=(14,8,26,'grip',0),emo='smug'); c_.do(.15,dur=.3,yaw=36,look=(.7,0),emo='determined'); c_.do(p-.1,dur=.25,L=(30,-8,20,'open',0)); c_.do(p+.6,dur=.3,pose='rest'); r.do(p+.15,dur=.2,emo='shock',look=(-.6,0)); mq(r,p+.17); r.do(p+.35,dur=.4,ease='smooth',L=(12,-36,2,'relax',0),emo='ashamed'); r.hold(p+.72,'L',None); r.do(p+.8,dur=.3,look=(0,-.4)); m=s.actor('maya',(12.3,1.35,0),yaw=-44,emo='curious',look=(-.6,0),order=4); mq(m); m.do(-1,dur=.01,R=(-6,-14,20,'grip',0)); c_.walk(g,D+.25,(11.2,1.25,0)); c_.do(g+.1,dur=.3,emo='nervous'); mq(c_,g+.12); n.do(g+.3,dur=.4,look=(.6,0)); s.sfx(p,'whoosh_soft',-6); s.sfx(p+.7,'sigh_cloth',-6); [s.sfx(g+.15+.5*i,'footsteps_walk',-4) for i in range(2)]; ap(s,0,9.6,1.6,1.25,2.2); ap(s,p,9.75,1.6,1.25,2.4,dur=.6); ap(s,g+.1,11.1,1.5,1.2,2.0,dur=1.3)
MM=(10.9,1.4,0)
@shot('H04','h04-0.12')
def _(s):   # a box
    hall7(s); W0=s.T; D=s.dur; b=W0('h04:sets')-.1; h=W0('h04:hands')-.35; o=lambda t:1; m=s.actor('maya',MM,yaw=-36,hyaw=8,emo='curious',look=(-.5,0),order=4); mq(m); c_=s.actor('chloe',(9.75,1.4,0),yaw=40,hyaw=-10,emo='nervous',look=(.4,-.2),order=5); mq(c_)
    c_.do(-1,dur=.01,R=(10,-24,-12,'fist',0),L=(10,-24,-12,'fist',0)); q=b+.35; u=lambda t:smooth((t-q)/.5); w=lambda t:smooth((t-h)/.6); A=lambda t:bpx(c_,'chest',(6,-6,30))(t); B=lambda t:bpx(m,'chest',(0,-8,30))(t)
    pos=lambda t:tuple(lerp(lerp(A(t)[i],(A(t)[i]*.45+B(t)[i]*.55),u(t)*.55),B(t)[i],w(t)) for i in range(3))
    for hn,g in(('R',-1),('L',1)): c_.touch(b-.1,hn,lambda t,g=g:(lambda P:('px',P[0]+g*P[2]*.185,P[1]+P[2]*.06,30))(pos(t)),.35,'grip'); m.touch(h-.1,hn,lambda t,g=g:(lambda P:('px',P[0]+g*P[2]*.19,P[1]+P[2]*.10,30))(pos(t)),.4,'grip'); c_.touch(h+.55,hn,None,.4)
    s.prop(lambda c,t:(lambda P,k:(c.save(),c.translate(P[0],P[1]+P[2]*.16),c.scale(P[2]/100*k,P[2]/100*k),mbox(c,.95),c.restore()))(pos(t),back(clamp((t-b)/.3),1.3)) if t>b else None,'top'); s.prop(lambda c,t:[PR.sparkle(c,*(lambda P:(P[0]+x*P[2],P[1]+y*P[2]))(pos(t)),80*math.sin(math.pi*clamp((t-b-1.-d)/.55)),1,'ffffff') for x,y,d in((-.2,-.14,0),(.2,.02,.3),(.02,-.18,.6))],'top'); m.do(b+.2,dur=.3,look=(-.3,-.5),emo='wow'); mq(m,b+.22); m.do(h+.7,dur=.4,emo='happy'); mq(m,h+.72); c_.do(h+.7,dur=.4,pose='clasp',emo='shy'); mq(c_,h+.72); s.sfx(b,'crinkle1',-4); s.sfx(b+1.,'magic_shimmer',-6); s.sfx(h+.2,'thump',-10); ap(s,0,10.35,1.4,1.2,2.3); ap(s,.03,10.35,1.4,1.2,2.9,dur=2.4)
@shot('H04b','h04:seventy-two-0.15')
def _(s):   # seventy-two colours
    s.plate('oak_lkm',blur=9); W0=s.T; D=s.dur; m=W0('h04:markers')+.1; e=D
    def f(c,t):
        c.save(); c.translate(960,930+8*math.sin(t*1.6)); c.rotate(-3+1.*math.sin(t*1.2)); mbox(c,25); c.restore(); u=(t/1.1)%1.0; x=lerp(300,1650,u); 
        for g,x_ in((1,360),(-1,1560)): bighand(c,CL,x_,820+8*math.sin(t*1.6),22,-58 if g>0 else -122,'grip',side='R' if g>0 else 'L',sleeve='ffffff',cuff='ffffff',who='maya')
        [PR.sparkle(c,x_,y_,110*math.sin(math.pi*clamp((t-.2-d)/.6)),1,'ffffff') for x_,y_,d in((560,300,0),(1340,420,.35),(960,240,.8),(700,560,1.2))]
    s.prop(f,'screen'); s.sfx(.15,'magic_shimmer',-2); [s.sfx(.2+.13*i,'coin_ding',-14) for i in range(5)]; s.cam(0,.5,.5,1.02); s.cam(.02,.5,.48,1.14,dur=D)
@shot('H04c','h04:into-0.14')
def _(s):   # into her hands
    hall7(s); W0=s.T; D=s.dur; m=s.actor('maya',MM,yaw=-20,hyaw=4,emo='wow',look=(-.1,-.7),order=4); mq(m); mboxp(s,m); c_=s.actor('chloe',(9.7,1.4,0),yaw=40,hyaw=-10,emo='nervous',look=(.3,-.4),order=3,pose='clasp'); mq(c_); m.do(.7,dur=.3,look=(-.5,.1),emo='happy'); mq(m,.72); s.sfx(.05,'thump',-8); s.sfx(.4,'sigh_cloth',-6); ap(s,0,10.6,1.4,1.2,2.6); ap(s,.03,10.7,1.4,1.2,2.9,dur=D)
@shot('H05','h05-0.14')
def _(s):   # sorry
    W0=s.T; D=s.dur; c_=cu(s,'oak_lkm','chloe',x=1130,y=1610,ppm=860,blur=5,z0=1.08,z1=1.20,cy=.43,yaw=22,emo='sad',look=(.5,.1)); c_.do(-1,dur=.01,pose='clasp'); c_.do(1.0,dur=.5,look=(.2,-.5)); s.sfx(.05,'breath',-8)
@shot('H06','h06-0.12')
def _(s):   # to the floor
    hall7(s); W0=s.T; D=s.dur; q=W0('h06:floor')-.4; m=s.actor('maya',MM,yaw=-30,hyaw=6,emo='gentle',look=(-.5,.05),order=4); mq(m); mboxp(s,m); c_=s.actor('chloe',(9.7,1.4,0),yaw=30,hyaw=-6,emo='ashamed',look=(.2,-.7),order=5,pose='clasp'); mq(c_); n=s.actor('sienna',(8.55,1.8,0),yaw=30,emo='ashamed',look=(.2,-.5),order=2); r=s.actor('g1',(7.75,1.7,0),yaw=30,emo='ashamed',look=(.2,-.5),order=2,speaker='BREE'); mq(n); mq(r); c_.do(q,dur=.2,fRf=8,fRp=14); c_.wob(q+.2,D+1,'fRp',9,1.3); m.do(q+.3,dur=.3,look=(-.6,.1),hroll=5); s.sfx(q+.2,'shoe_squeak',-12); s.sfx(.2,'clock_ticks',-10); ap(s,0,10.1,1.4,1.2,2.3); ap(s,.03,9.8,1.4,1.12,2.0,dur=D)
@shot('H07','h07-0.12')
def _(s):   # everything else
    hall7(s); W0=s.T; D=s.dur; a_=W0('h07:vending')-.1; b_=W0('h07:restroom')-.1; e=W0('h07:everything')-.1; c_=s.actor('chloe',(9.55,1.4,0),yaw=30,emo='ashamed',look=(.2,-.5),order=5,pose='clasp'); mq(c_); c_.do(W0('h07:turning')-.1,dur=.5,yaw=-34,look=(-.6,.1),emo='sad'); mq(c_,W0('h07:turning')-.08); y=s.actor('tum',(8.2,1.4,0),yaw=40,hyaw=-10,emo='bored',look=(.6,.05),order=4,pack=1); n=s.actor('sienna',(10.5,1.8,0),yaw=-26,emo='ashamed',look=(-.4,-.3),order=2); r=s.actor('g1',(11.3,1.7,0),yaw=-28,emo='ashamed',look=(-.4,-.3),order=2,speaker='BREE'); mq(n); mq(r); c_.do(a_,dur=.3,R=(16,-8,22,'open',0)); c_.do(b_+.1,dur=.3,L=(16,-8,22,'open',0)); c_.do(e+.1,dur=.35,pose='clasp',hpitch=12,look=(-.3,-.7)); n.do(e+.2,dur=.35,hpitch=14); r.do(e+.3,dur=.35,hpitch=14); y.do(e+.4,dur=.4,emo='gentle'); y.do(e+.9,dur=.3,hpitch=9); y.do(e+1.2,dur=.3,hpitch=0)
    for kind,t0,t1,x in(('vend',a_,e+.2,760),('film',b_,e+.2,1160)): s.prop(lambda c,t,kind=kind,t0=t0,t1=t1,x=x:(lambda u:(c.save(),c.translate(x,215+8*math.sin(t*2+x)),c.scale(u,u),vicon(c,kind,t),c.restore()) if u>.01 else None)(back(clamp((t-t0)/.25),1.5)*(1-smooth((t-t1)/.25))),'screen')
    s.sfx(a_,'pop',-2); s.sfx(a_+.1,'vending_drop',-14); s.sfx(b_,'pop',-2); s.sfx(b_+.15,'shutter',-10); s.sfx(e+1.,'breath',-8); ap(s,0,9.6,1.4,1.25,2.2); ap(s,.5,9.15,1.4,1.42,2.0,dur=1.1); ap(s,e+.3,8.9,1.4,1.25,2.2,dur=1.2)
