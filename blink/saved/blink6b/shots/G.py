import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
N10=2999990
def mover(s,A,B,t0=-.1,t1=None,yaw=0,ye='shock',gog=1,order=4,back=False):
    """you in the desk chair, rolling from A to B"""
    y=s.actor('tum',A,yaw=yaw,emo=ye,sit=.50,order=order); y.blinks=[]; y.do(-1,dur=.01,gog=gog,L=(18,10,20,'grip',0),R=(18,10,20,'grip',0),mopen=.35); y.pos.key(s.T(t0),tuple(B),(t1 or s.dur+.2)-t0,'smooth'); y.wob(0,s.dur,'hroll',5,2.2); chairb(s,y,lambda t:tuple(float(v) for v in y.pos.at(s.T(t) if 0 else t)),back); return y
@shot('G01','g01-0.16')
def _(s):   # she wheels you out of the door in your desk chair
    s.plate('pentd_dwido'); D=s.dur; y=mover(s,(.55,-3.5,0),(-2.05,-4.7,0),yaw=46); n=nad(s,(1.25,-3.25,0),yaw=52,emo='laugh',order=5); n.walk(-.1,D+.2,(-1.38,-4.42,0),run=True); n.do(-1,dur=.01,lean=14,R=(-4,-4,34,'grip',0),L=(-4,-4,34,'grip',0)); s.sfx(0,'skates_roll',-3); s.sfx(0,'footsteps_run',-6); s.cam(0,.50,.52,1.15); s.cam(0,.60,.52,1.35,dur=D)
@shot('G02','g01:straight-0.14')
def _(s):   # straight down the elevator
    s.plate('wait_elev'); D=s.dur; y=s.actor('tum',EL,yaw=0,emo='shock',sit=.50,order=4); y.blinks=[]; y.do(-1,dur=.01,gog=1,pose='lap'); chairb(s,y,EL); n=nad(s,(EL[0]-.1,EL[1]+.62,0),yaw=-10,emo='smug',order=3); n.do(-1,dur=.01,pose='hips'); n.wob(0,D,'hroll',4,1.6); k=.15
    def fl(c,t): v=max(1,int(19-18*smooth(clamp((t-k)/(D-.5))))); R(c,845,26,230,118,22,'14122e',10); seg7(c,f'{v:d}' if v>9 else f'{v}',905 if v>9 else 935,40,84,'ffb84a',1.,'3a2a18',.5) if 0 else txt(c,str(v),930,118,92,'ffb84a'); p=poly([(1022,66),(1054,66),(1038,98)]); c.drawPath(p,fill('ffb84a',.5+.5*math.sin(t*12)))
    s.prop(fl,'screen'); [s.sfx(.2+.25*i,'pop',-16) for i in range(int(D/.25))]; s.sfx(D-.3,'elevator_ding',-1); s.cam(0,.5,.52,1.15); s.cam(0,.5,.52,1.3,dur=D)
@shot('G03','g01:out-0.14')
def _(s):   # out to the city boardwalk: everybody hushes
    s.plate('bwlk_rev'); D=s.dur; y=mover(s,(.9,-4.6,0),(0,-1.2,0),yaw=-4,order=5); n=nad(s,(1.0,-5.1,0),yaw=0,emo='grin',order=4); n.walk(-.1,D+.1,(.08,-1.72,0),run=True); n.do(-1,dur=.01,lean=12,R=(-4,-2,30,'grip',0),L=(-4,-2,30,'grip',0)); s.sfx(0,'skates_roll',-2); s.sfx(0,'footsteps_run',-6); s.sfx(.2,'coo',-10); x=s.project(.2,-1.6,1.2); s.cam(0,x[0],x[1],1.0); s.cam(0,x[0],x[1],1.35,dur=D)
EL=(-4.75,2.25,0)
def me(s,ye='happy',plate='bwlk_rcu',blur=1,**k): s.plate(plate,blur=blur); return youch(s,ye,**k)
@shot('G04','g02-0.14')
def _(s):   # she pulls the goggles off; your jaw drops
    y=me(s,'shock',blur=2); y.mcap=1.; D=s.dur; W0=s.T; k=W0('g02:pulls')-.05; j=W0('g02:jaw')-.1; y.do(-1,dur=.01,gog=1,mopen=.1); n=nad(s,(.62,-1.3,0),yaw=-34,emo='grin',order=6); G=lambda t:y.bone('head',t,(-22-22*smooth((t-k)/.3),4+8*smooth((t-k)/.3),20)); n.touch(.05,'R',G,.3,'grip'); y.do(k,dur=.01,gog=0); y.do(k,dur=.12,emo='wow',eye=1.3,mopen=.1); y.do(j,dur=.2,emo='shock',mopen=.95,eye=1.35)
    def g(c,t):
        if t<k: return
        p=G(t); z=s.ppm(0,-1.2,1)/100*1.0; c.save(); c.translate(p[1]-4*z,p[2]-10*z); c.rotate(-16); c.scale(z,z); c.drawPath(spline([(-26,-6),(-22,-14),(0,-12),(22,-14),(26,-6),(23,9),(9,11),(0,5),(-9,11),(-23,9)],True,.16),stroke(INK,7)); c.drawPath(spline([(-26,-6),(-22,-14),(0,-12),(22,-14),(26,-6),(23,9),(9,11),(0,5),(-9,11),(-23,9)],True,.16),stroke('f4f4ff',4)); c.drawPath(spline([(-26,-6),(-22,-14),(0,-12),(22,-14),(26,-6),(23,9),(9,11),(0,5),(-9,11),(-23,9)],True,.16),fill('14122e')); c.restore()
    s.prop(g,'front'); s.sfx(k,'pop',0); s.sfx(j,'slip_whistle' if 0 else 'magic_shimmer',-6); x=y.bone('head',0)[1:3]; s.cam(0,x[0]-90,x[1]+50,1.2); s.cam(0,x[0]-50,x[1]+30,1.45,dur=D)
@shot('G05','g03-0.14')
def _(s):   # the entire boardwalk is packed
    s.plate('bwlk_wide'); D=s.dur; bws(s,cntscr(lambda t:N10)); fcrowd(s,150,box=(-9.5,9.5,2.4,14.6)); y=youch(s,'wow',True); n=nad(s,(.95,-1.5,0),yaw=180,emo='happy',order=6); n.do(-1,dur=.01,pose='up'); n.wob(0,D,'bob' if 0 else 'hroll',3,2); s.sfx(0,'crowd_cheer',-2); x=s.project(0,4,2.2); s.cam(0,x[0],x[1]+150,1.3); s.cam(0,.5,.5,1.,dur=D)
def row(s,L,ks,y0=4.5,z=1.45):
    """the people of your story, one row; each waves when they are named"""
    s.plate('bwlk_mid'); bws(s,cntscr(lambda t:N10)); fcrowd(s,60,box=(-7,7,6,14.4),cl=0,hop=.08); A=[s.actor(nm,(x,y0+.1*(i%2),0),yaw=-6*x,emo='happy',order=i,speaker='X') for i,(nm,x) in enumerate(L)]
    for i,(a,k) in enumerate(zip(A,ks)): a.do(-1,dur=.01,pose='rest' if i%2 else 'clasp'); a.do(k,dur=.16,pose=('wave','cheer','upR','up')[i%4],emo='laugh'); a.jump(k,.14,.35); s.sfx(k,'pop',-9)
    return A
@shot('G06','g03:Your-0.14')
def _(s):   # your classmates
    D=s.dur; W0=s.T; k=W0('g03:classmates')-.15; row(s,(('sienna',-1.45),('noah',-.5),('g2',.5),('chloe',1.4)),[k,k+.1,k+.2,k+.3]); s.sfx(0,'crowd_cheer',-10); x=s.project(0,4.5,1.15); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0],x[1],1.45,dur=D)
@shot('G07','g03:boutique-0.14')
def _(s):   # the boutique cashier, the bank teller, the lunch lady, even mr. brooks
    D=s.dur; W0=s.T; ks=[W0('g03:cashier')-.2,W0('g03:bank')-.1,W0('g03:lunch')-.1,W0('g03:even')]; A=row(s,(('cash',-1.5),('tell',-.5),('lunch',.5),('brooks',1.5)),ks); A[3].do(ks[3],dur=.2,pose='wave',emo='happy',hroll=4); s.sfx(0,'crowd_cheer',-11); X=[s.project(x,4.5,1.2) for x in(-1.1,1.1)]; s.cam(0,X[0][0],X[0][1],1.75); s.cam(.3,X[1][0],X[1][1],1.75,dur=D-.4)
@shot('G08','g04-0.14')
def _(s):   # right in front of the fountain: your dad
    s.plate('bwlk_mid'); D=s.dur; W0=s.T; bws(s,cntscr(lambda t:N10)); fcrowd(s,110,hop=.08,box=(-7,7,4.3,14.4),cl=1.6); d=s.actor('dad',(0,4.7,0),emo='happy',order=2); d.do(-1,dur=.01,R=(8,-8,26,'grip',0),L=(8,-8,26,'grip',0)); ban(s,d,lambda t:.0); d.do(W0('g04:dad')-.1,dur=.3,smile=1,hroll=5,gloss=.6); s.sfx(0,'crowd_murmur',-8); x=s.project(0,4.7,1.25); s.cam(0,.5,.48,1.05); s.cam(0,x[0],x[1],1.7,dur=D)
def ban(s,d,u,lift=lambda t:0.,w=1.75,zz=1.12):
    def P(t):
        v=.14+(w-.14)*u(t); z=s.ppm(0,4.7,1.); x,y=s.project(0,4.66,zz+lift(t)); return (x-w*z/2,y,x+w*z/2,y)
    banner(s,P,lambda t:max(.10,u(t)))
    def hands(c,t):
        v=max(.10,u(t)); z=s.ppm(0,4.7,1.); x,y=s.project(0,4.66,zz+lift(t)); [(c.drawCircle(x+sg*w*z*v/2,y+.05*z,.040*z,stroke(INK,.026*z)),c.drawCircle(x+sg*w*z*v/2,y+.05*z,.040*z,fill('ffc93f'))) for sg in(-1,1)] if v>.5 else None
    s.prop(hands,'front')
@shot('G09','g05-0.14')
def _(s):   # holding a massive painted banner
    s.plate('bwlk_mid'); D=s.dur; W0=s.T; k=W0('g05:massive')-.1; u=lambda t:back(clamp((t-k)/.55),.9); bws(s,cntscr(lambda t:N10)); fcrowd(s,110,hop=.06,box=(-7,7,4.3,14.4),cl=1.6); d=s.actor('dad',(0,4.9,0),emo='happy',order=2); d.do(-1,dur=.01,R=(8,-8,26,'grip',0),L=(8,-8,26,'grip',0)); d.do(k-.05,dur=.4,R=(44,6,16,'grip',0),L=(44,6,16,'grip',0),emo='grin'); ban(s,d,u,w=2.3,zz=1.10); s.sfx(k,'paper_unfold',3); s.sfx(k,'whoosh_soft',-4); x=s.project(0,4.7,1.0); s.cam(0,x[0],x[1]-60,1.35); s.cam(k,x[0],x[1]-20,1.55,dur=D-k)
@shot('G10','g06-0.14')
def _(s):   # don't blink yet
    s.plate('bwlk_mid'); D=s.dur; W0=s.T; bws(s,cntscr(lambda t:N10)); fcrowd(s,110,hop=.14,box=(-7,7,4.3,14.4),cl=1.6); d=s.actor('dad',(0,4.9,0),emo='laugh',order=2); d.do(-1,dur=.01,R=(44,6,16,'grip',0),L=(44,6,16,'grip',0)); ban(s,d,lambda t:1.,lambda t:.03*math.sin(t*7),w=2.3,zz=1.10); s.sfx(0,'crowd_cheer',0); s.sfx(0,'thump',-3); s.shake(0,7,.25); x=s.project(0,4.7,.95); s.cam(0,x[0],x[1],1.7); s.cam(0,x[0],x[1],2.0,dur=D)
