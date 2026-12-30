import sys; sys.path.insert(0,'/root/cartoon/films/glass6/shots')
from _pp import *
@shot('F01','f01-0.12')
def _(s):   # oh
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('f01:glance')-.05; w=W0('f02:oh')-.1; e=W0('f02:did')-.1; k=s.actor('kira',px=(400,1500),ppm=560,yaw=40,emo='hurt',look=(.6,-.3),smear=0,gl=1,gly=34,flush=1.,order=1,mopen=0,crouch=.2,lean=12); k.wob(0,D,'sway',1.5,9); y=s.actor('tum',px=(1150,1620),ppm=880,yaw=34,emo='bored',gl=1,look=(.4,0),order=3); y.do(-1,dur=.01,pose='pockets',pkt=1); y.do(q,dur=.55,hyaw=-66,look=(-.4,.2)); y.do(q+.05,dur=.5,twist=-14); y.do(w,dur=.2,emo='curious',browd=5); y.do(e,dur=.25,hroll=-7,emo='dry'); s.sfx(q,'sigh_cloth',-4); s.sfx(e+1.2,'dong_low',-2); s.cam(0,.54,.43,1.12); s.cam(.02,.56,.42,1.26,dur=q+.6); s.cam(q+.7,.565,.42,1.42,dur=D)
@shot('F03','f03-0.12')
def _(s):   # the bleachers
    s.plate('court_ble'); s.cx0=18; W0=s.T; D=s.dur; q=W0('f03:turns')-.05; n=s.actor('noah',(17.5,2.3,0),yaw=-24,emo='dry',look=(-.6,0),order=4); c_=s.actor('coach',(18.65,2.45,0),yaw=-30,emo='shock',look=(-.6,0),order=3,mopen=0); idle(c_,2,D); [s.actor('viewer',(X,Y,Z),cast=crowd_look(sd),yaw=-30,sit=.02,sitting=1,emo='shock',look=(-.5,0),speaker=f'ST{i}',mopen=0,order=1,shadow=0) for i,(X,Y,Z,sd) in enumerate(((16.2,4.85,.82,3),(19.9,4.13,.42,12)))]; n.do(q,dur=.5,yaw=34,hyaw=-8,look=(.6,-.05)); n.do(q+.8,dur=.35,pose='pockets',pkt=1); n.do(q+1.6,dur=.05,lid=.1); c_.do(q+2.4,dur=.3,look=(-.2,.0),hyaw=6); c_.do(q+3.4,dur=.3,look=(-.8,0)); s.sfx(q,'shoe_squeak',-14); s.sfx(q+2.2,'wind_soft',2); s.sfx(q+3.0,'coo' if 0 else 'wind_soft',-4); leaves(s,5,6); ap(s,0,18,3,1.35,1.15); ap(s,.03,18.05,2.6,1.25,1.7,dur=q+.3); ap(s,q+1.4,18.05,2.5,1.35,2.3,dur=2.6)
@shot('F04','f04-0.14')
def _(s):   # remember
    s.plate('court_ble',blur=2); s.cx0=18; W0=s.T; D=s.dur; r=W0('f04:remember')-.1; b=W0('f04:boot')-.1; h=W0('f04:instead')-.05; n=s.actor('noah',(17.65,2.0,0),yaw=30,hyaw=-6,emo='dry',look=(.6,-.05),order=4); n.do(-1,dur=.01,pose='pockets',pkt=1); c_=s.actor('coach',(18.6,2.15,0),yaw=-24,emo='curious',look=(-.7,.05),order=3,mopen=0); n.do(b-.1,dur=.25,fRf=26,fRu=22,look=(.3,.6)); n.do(b+.7,dur=.2,fRf=0,fRu=0,look=(.5,-.05)); n.do(h,dur=.25,R=(24,-2,10,'thumb',0)); c_.do(b,dur=.25,look=(-.6,.7)); c_.do(h+.1,dur=.3,look=(-.9,0),emo='ashamed'); c_.touch(h+.3,'R',near(c_,(-4,24,16)),.35,'flat')
    def bubble(c,t):   # the boot in question
        u=back(clamp((t-r)/.3),1.6)*(1-smooth((t-h-.5)/.25))
        if u<=0: return
        c.save(); c.translate(420,300); c.scale(u,u); q_=spline([(-250,10),(-190,-150),(-20,-200),(170,-160),(250,-10),(180,140),(0,185),(-180,140)],True,.17); c.drawPath(q_,stroke(INK,14)); c.drawPath(q_,fill('fffdf6')); c.scale(6.2,6.2); c.rotate(4*math.sin(t*3))
        b_=spline([(-9,-24),(9,-24),(9,6),(22,10),(23,20),(-10,20),(-10,4)],True,.12); c.drawPath(b_,stroke(INK,2.6)); c.drawPath(b_,fill('5a6076')); R(c,-11,18,36,5,2,'e8edf6',2.); [R(c,-11.5,yy,23,4.6,1.6,'9fb0d4',1.6) for yy in(-19,-10,-1)]; R(c,2,9,17,4.6,1.6,'9fb0d4',1.6); c.restore(); [(c.drawCircle(x,yy,rr*u+5,fill(INK)),c.drawCircle(x,yy,rr*u,fill('fffdf6'))) for x,yy,rr in((610,480,24),(690,545,14))]
    s.prop(bubble,'screen'); s.sfx(r,'pop',-4); s.sfx(h+.4,'sad_hit',-6); ap(s,0,18.05,2.2,1.45,2.5); ap(s,.03,18.1,2.2,1.42,2.8,dur=D)
@shot('F05','f05-0.12')
def _(s):   # one look
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('f05:exchange')-.1; e=W0('f05:panicked')-.05; A=[s.actor(n,px=(x,1600+20*(i%2)),ppm=650,yaw=0,emo='shock',look=(0,0),speaker='MATES',order=3-(i%2),mopen=0,sweat=1) for i,(n,x) in enumerate((('j1',420),('j2',900),('j3',1390),('j4',1870)))]
    for i,a in enumerate(A): g=1 if i%2==0 else -1; a.do(q+.05*i,dur=.18,look=(.9*g,0),hyaw=26*g,emo='worried'); a.do(e+.05*i,dur=.16,look=(-.9*g if 0<i<3 else .9*g,0),hyaw=-26*g if 0<i<3 else 26*g,emo='scared'); a.do(e+.55+.03*i,dur=.12,look=(0,0),hyaw=0,emo='determined',lean=5); a.wob(0,D,'sway',1.,7)
    s.sfx(q,'shoe_squeak',-12); s.sfx(e,'gulp',2); s.sfx(e+.55,'metalsnap',-4); s.cam(0,.50,.44,1.0); s.cam(.02,.50,.44,1.14,dur=D)
@shot('F06','f06-0.10')
def _(s):   # all at once
    s.plate('court_wide',fg=False); s.cx0=3; W0=s.T; D=s.dur; tt(s); z=W0('f06:second')+.25; X0=2.0; y=s.actor('tum',(X0,.2,0),yaw=0,emo='bored',look=(0,0),gl=1,order=4); y.do(-1,dur=.01,pose='pockets',pkt=1); y.do(.5,dur=.3,look=(-.7,0)); y.do(.95,dur=.3,look=(.7,0)); y.do(z-.1,dur=.25,look=(0,.05),emo='dry'); J=[('j1',-3.2,.9,-1),('j2',-4.0,-.2,-1),('j3',7.4,.9,1),('j4',8.2,-.2,1)]
    for i,(n,x,Y,g) in enumerate(J):
        a=s.actor(n,(x,Y,0),yaw=-g*62,hyaw=g*22,emo='yell',look=(-g*.5,0),speaker='MATES',order=5 if Y<0 else 3); a.do(-1,dur=.01,mopen=0,teeth=1); a.walk(-.1,z,(X0+g*(1.25+.55*(i%2)),Y,0),run=True); a.do(z-.05,dur=.35,ease='out',lift=.34+.08*(i%2),lean=22,R=(18,16,24,'fist' if i%2 else 'claw',0),L=(22,10,24,'fist' if i%2 else 'claw',0),fRf=-34,fRu=60,fLf=30,fLu=60); a.do(z+.3,dur=3,ease='lin',at=(X0+g*(1.0+.5*(i%2)),Y,0))
        s.prop(lambda c,t,a=a,i=i:[dust(c,*pk(s,a.pos.at(k*.4+.1)[0],a.pos.at(k*.4+.1)[1],.03)[:2],t-k*.4-.1,70,9,'fff3dc') for k in range(5) if t>k*.4+.1 and k*.4+.1<z],'mid')
    speed(s,.5,.5,.2,z,a=.35,r0=860); s.sfx(0,'footsteps_run',6); s.sfx(.3,'footsteps_run',4); s.sfx(.05,'whoosh_fast',2); s.sfx(z,'timewarp',4); s.sfx(z+.3,'heartbeat',6); s.sfx(z+1.1,'heartbeat',7); s.sfx(z+1.7,'dong_low',8); ap(s,0,X0,.3,1.4,1.12); ap(s,.03,X0,.3,1.25,1.7,dur=z); ap(s,z+.05,X0,.3,1.35,3.0,dur=1.9); s.fade(z+1.55,z+1.62,0,1,col='000000')
