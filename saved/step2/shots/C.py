import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
JOG=[(11,'laugh'),(23,'happy'),(34,'grin'),(47,'laugh'),(52,'happy'),(8,'grin'),(29,'laugh'),(41,'happy')]
def jogger(s,i,X0,X1,Y,t0,t1,order=3,emo=None):
    sd,e=JOG[i%8]; a=s.actor(f'j{i}',(X0,Y,0),cast=crowd_look(sd),yaw=78 if X1>X0 else -78,hyaw=-22 if X1>X0 else 22,emo=emo or e,look=(.3,.1),speaker='NOBODY',order=order); a.walk(t0,t1,(X1,Y,0),run=True); return a
def puffs(s,a,D,n=6,seed=1):
    for i in range(n): t=.1+i*D/n; s.prop(lambda c,t_,t=t:dust(c,*(lambda q:(q[0],q[1]))(pk(s,*a.pos.at(t))),t_-t,46,5,'ffffff',i),'mid')
@shot('C01','c01-0.12')
def _(s):   # P.E.
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; Q=[]
    for i,(X,Y,yw) in enumerate(((-2.6,6.4,40),(-1.3,7.0,20),(1.5,6.7,-25),(2.7,6.1,-45),(-3.4,4.2,60),(3.3,3.9,-60))):
        a=s.actor(f'k{i}',(X,Y,0),cast=crowd_look(JOG[i][0]),yaw=yw,emo=JOG[i][1],look=(.2,-.2),speaker='NOBODY',order=2 if Y>5 else 4); idle(a,i,D)
        if i in(0,3,4): g=1 if X<0 else -1; h='L' if g>0 else 'R'; z=dribble(s,X+.36*g,Y-.12,.62,1.9,.2*i,snd=-10); a.do(-1,dur=.01,**{h:(15,-20,18,'open',0)}); a.wob(0,D,'hpitch',3,1.9)
        else: a.do(.3+.2*i,dur=.2,pose='cheer' if i==1 else 'wave')
    y=you(s,(-.35,1.0,0),yaw=8,emo='worried',look=(.2,.1),order=8,bndl=.41); y.do(-1,dur=.01,yaw=180); y.walk(-.2,.8,(-.2,2.0,0),swing=.4); s.sfx(0,'bell',-6); s.sfx(.2,'crowd_murmur',-6); s.sfx(.4,'shoe_squeak',-8); s.sfx(1.1,'shoe_squeak',-8); cm(s,0,0,4.0,.9,1.05); cm(s,.02,0,4.4,.8,1.22,dur=D,ease='lin')
@shot('C01b','c01:PE-0.12')
def _(s):   # everybody's shoes, and hers
    s.plate('gym_bl',blur=7,fg=False); W0=s.T; D=s.dur
    for i,(x,sd,o) in enumerate(((330,23,2),(1620,47,2))):
        a=s.actor(f'v{i}',px=(x,1130),ppm=1250,cast=crowd_look(sd),yaw=(40,-40)[i],emo='happy',speaker='NOBODY',order=o)
        for j in range(4): a.jump(.05+.34*j+.12*i,.10,.28); s.sfx(.33+.34*j+.12*i,'shoe_squeak',-13)
    y=you(s,px=(970,1110),ppm=1400,yaw=16,emo='worried',order=5,bndl=.41); flashb(y,.45,.3); s.sfx(.45,'beep',-1); s.sfx(1.0,'beep_low',-2); flashb(y,1.0,.3); s.cam(0,.5,.74,1.12); s.cam(.02,.5,.76,1.38,dur=D)
@shot('C02','c02-0.14')
def _(s):   # the whistle
    y=cc(s,'gym_rev',emo='determined',z0=1.10,z1=1.24); W0=s.T; k=W0('c02:blows')-.04; y.do(-1,dur=.01,R=(12,-10,26,'pinch',0),L=(2,-20,24,'grip',0)); y.hold(-1,'R',WHI); y.hold(-1,'L',clipb(.95,-8)); y.do(k-.24,dur=.2,R=(-12,14,30,'pinch',0),hpitch=-5); y.do(k,dur=.10,emo='angry',bulge=1,sh=6); y.do(k+.85,dur=.2,bulge=0,sh=2); y.do(k+.95,dur=.25,R=(16,-10,24,'pinch',0),hpitch=2); y.wob(k,k+.8,'hroll',2.2,14); blast(s,bpx(y,'wrR',(0,8,4)),k+.02,k+.85); s.sfx(k,'whistle_coach',0); s.shake(k,10,.6)
@shot('C03','c03-0.10')
def _(s):   # on the baseline
    y=cc(s,'gym_court',yaw=0,emo='angry',look=(0,0),z0=1.10,z1=1.18); W0=s.T; b=W0('c03:baseline')-.1; y.do(.02,dur=.14,R=(24,16,20,'open',0),lean=5); y.do(b-.1,dur=.16,ease='back',R=(16,-6,36,'point',-30),lean=8,look=(-.1,-.4)); y.do(b+.6,dur=.2,look=(0,0)); s.sfx(.0,'whoosh_soft',0); s.sfx(b,'pop',-2)
@shot('C03b','c03:Two-0.12')
def _(s):   # twice round, now
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; n=W0('c03:NOW')-.06; c_=coach(s,(0,4.0,0),emo='angry',look='cam',order=6); c_.do(-1,dur=.01,L=(3,-20,24,'grip',0)); c_.hold(-1,'L',clipb(.95,-8)); c_.do(.02,dur=.16,ease='back',R=(22,24,18,'open',0)); c_.do(n,dur=.12,ease='back',R=(26,4,22,'point',0),lean=8,yaw=-24); P_=[(4.5*math.cos(a)*(1 if 1 else 0),4.4+2.7*math.sin(a)) for a in np.linspace(math.pi*1.5,-math.pi*2.5,90)]
    def f(c,t):
        u=clamp((t-.10)/1.5)*88; m=int(u)
        for i in range(m):
            if i%3==2: continue
            a,b=P_[i],P_[i+1]; A=pk(s,*a,.01); B=pk(s,*b,.01); lap=i/44; col='ffd23f' if lap<1 else 'ff7a4a'; oy=0 if lap<1 else -A[2]*.10; c.drawPath(poly([(A[0],A[1]+oy),(B[0],B[1]+oy)],False),stroke(INK,A[2]*.10+5)); c.drawPath(poly([(A[0],A[1]+oy),(B[0],B[1]+oy)],False),stroke(col,A[2]*.10))
    s.prop(f,'back'); s.sfx(.1,'whoosh_fast',0); s.sfx(.85,'whoosh_fast',0); s.sfx(n,'pop',4); s.shake(n,9,.2); cm(s,0,0,4.4,.7,1.02); cm(s,.02,0,4.4,.75,1.10,dur=n); cm(s,n,0,4.2,.95,1.5,dur=.14,ease='out')
@shot('C04','c04-0.10')
def _(s):   # groaning
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; g=W0('c04:groans')-.12; j=W0('c04:starts')-.05
    for i,(X,Y,o) in enumerate(((-1.55,8.0-.4,2),(1.25,7.55,2),(-.95,6.9,4),(.30,6.75,5),(1.75,6.6,6))):
        a=s.actor(f'j{i}',(X,Y,0),cast=crowd_look(JOG[i][0]),yaw=(20,-10,14,0,-18)[i],emo='bored',look=(0,.6),speaker='NOBODY',order=o); a.do(g+.04*i,dur=.3,hpitch=-12,hroll=(-9,9,-6,8,-9)[i],R=(6,-40,4,'relax',0),L=(6,-40,4,'relax',0),lean=6,slump=.7); a.do(j-.1,dur=.18,emo=JOG[i][1],hpitch=0,hroll=0,slump=0,lean=4); a.walk(j+.04*i,j+1.6,(X+4.2,Y-.4,0),run=True)
    s.sfx(g,'sigh_cloth',2); s.sfx(j+.1,'kidsrun',2); cm(s,0,.15,7.1,.95,1.15); cm(s,.02,.15,7.1,.95,1.25,dur=D,ease='lin')
@shot('C04b','c04:laughing-0.14')
def _(s):   # shoulder to shoulder
    s.plate('gym_blw'); s.cx0=-.6; W0=s.T; D=s.dur; k=W0('c04:shoving')-.05; A=[]
    for i,(X,Y,o) in enumerate(((-3.7,6.9,2),(-2.7,6.8,3),(-1.9,6.0,5),(-3.2,5.8,6))): a=jogger(s,i,X,X+3.3,Y,-.2,D+.3,order=o); a.wob(0,D,'hroll',4,1.7,i); A.append(a)
    b=A[3]; q=A[2]; b.do(k,dur=.12,ease='out',L=(4,2,40,'flat',0),lean=14); b.do(k+.35,dur=.3,L=(9,-12,20,'fist',0),lean=6); q.do(k+.08,dur=.12,rot=12,emo='wow',R=(26,8,6,'open',0)); q.do(k+.4,dur=.3,rot=0,emo='laugh'); s.prop(lambda c,t:PR.burst(c,*bpx(q,'chest',(-10,6,6))(k+.08)[:2],t-k-.08,r=130,n=9,col='ffffff'),'mid'); s.sfx(0,'kidsrun',2); s.sfx(k+.08,'thump',0); s.sfx(.2,'crowd_laugh',-10); cm(s,0,-2.4,6.3,.9,1.5); cm(s,.02,.2,6.3,.9,1.5,dur=D,ease='lin')
@shot('C05','c05-0.10')
def _(s):   # like it's air: a river of shoes
    s.plate('gym_blw',blur=6,fg=False); W0=s.T; D=s.dur
    for i in range(6):
        sd=JOG[i][0]; a=s.actor(f'j{i}',px=(0,0),ppm=1,cast=crowd_look(sd),emo='happy',speaker='NOBODY') if 0 else None
    A=[jogger(s,i,-4.6-1.15*i,2.4+2.2-1.15*i+3.0,5.0-.35*(i%3),-.1,D+.4,order=2+i%3) for i in range(6)]
    q=random.Random(4); C=[(q.uniform(0,D),q.uniform(-2.4,1.0),q.uniform(4.2,5.0)) for _ in range(34)]
    def f(c,t):
        for t0,X,Y in C:
            u=t-t0
            if 0<u<.8: x,y,p=pk(s,X,Y,.05+.55*u); gfx_bill_leaf(c,x,y,p*.17*(1-.3*u),60*math.sin(u*7+X*5)) if 0 else shoep_(c,x,y,p*.0065*(1+.6*u),1-u/.8)
    s.prop(f,'mid'); s.sfx(0,'kidsrun',4); [s.sfx(.12+.22*i,'shoe_squeak',-12) for i in range(int(D/.22))]; s.prop(lambda c,t:speed(s,.5,.6,a=.10,col='ffffff',r0=900) if 0 else None,'mid'); cm(s,0,-1.0,5,.45,2.0); cm(s,.02,-.6,5,.45,2.1,dur=D,ease='lin')
def shoep_(c,x,y,k,a): c.save(); c.translate(x,y); c.rotate(70); c.scale(k,k); shoeprint(c,1.,'ffffff',a); c.restore()
@shot('C05b','c05:two-0.12')
def _(s):   # once round, twice round
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; a_=W0('c05:air')-.1; N=9; L=[]
    def f(c,t):
        Q=[]
        for i in range(N):
            an=-t*2.7+i*2*math.pi/N; X=4.1*math.cos(an); Y=4.7+2.6*math.sin(an); vx=4.1*math.sin(an); yw=round(clamp(vx*24,-80,80)/11)*11; Q.append((Y,X,yw,i))
        for Y,X,yw,i in sorted(Q,reverse=True): x,y,p=pk(s,X,Y,0); person(c,x,y,p,JOG[i%8][0]+i,'run',('laugh','happy','grin')[i%3],yaw=yw,hop=.16*abs(math.sin((t*3.0+i*.37)*math.pi)),rot=yw*.07)
        for i in range(N):
            an=-t*2.7+i*2*math.pi/N
            for j in range(3): X,Y=4.1*math.cos(an+.16+.12*j),4.7+2.6*math.sin(an+.16+.12*j); x,y,p=pk(s,X,Y,.1+.08*j); c.drawCircle(x,y,p*(.05-.012*j),fill('ffffff',.6))
    s.prop(f,'mid'); s.sfx(0,'kidsrun',3); s.sfx(.1,'whoosh_soft',0); s.sfx(.9,'whoosh_soft',0); s.sfx(a_,'whoosh_soft',2); cm(s,0,0,4.7,.7,1.05); cm(s,.02,0,4.7,.7,1.16,dur=D,ease='lin')
@shot('C06','c06-0.10')
def _(s):   # the only one who stands
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; y=you(s,(.15,7.35,0),yaw=8,emo='nervous',look=(.5,-.1),order=4,bndl=.41,pose='clasp'); A=[]
    for i,(t0,Y,o) in enumerate(((-.5,5.2,9),(.45,5.4,8),(1.2,5.1,9))): a=jogger(s,i+2,-3.4,3.6,Y,t0,t0+1.25,order=o)
    y.do(.5,dur=.3,look=(.8,-.1)); y.do(1.25,dur=.3,look=(.8,-.2),emo='sad'); s.sfx(0,'kidsrun',-4); cm(s,0,.1,7.2,.9,1.25); cm(s,.02,.15,7.3,.92,1.75,dur=D)
@shot('C07','c07-0.12')
def _(s):   # he spots you
    s.plate('gym_rev'); s.cx0=1.6; W0=s.T; D=s.dur; k=W0('c07:turns')-.08; q=W0('c07:spots')-.05; c_=coach(s,(1.5,4.8,0),yaw=172,emo='neutral',order=5); c_.do(-1,dur=.01,L=(3,-20,24,'grip',0)); c_.hold(-1,'L',clipb(.95,-8)); c_.do(k,dur=.38,yaw=-12); c_.do(k+.3,dur=.15,emo='curious',look=(0,0)); c_.do(q,dur=.12,emo='angry',lean=6,sh=4); c_.do(q+.08,dur=.18,R=(12,-4,24,'fist',0)); c_.do(q+.3,dur=.1,lid=.55); mq(c_)
    for i,(t0,Y) in enumerate(((-.6,2.4),(.7,2.0))): jogger(s,i+4,5.6,-5.0,Y,t0,t0+2.6,order=1)
    s.sfx(k,'shoe_squeak',0); s.sfx(q,'dong_low',-2); s.sfx(q,'whoosh_fast',0); s.shake(q,6,.2); cm(s,0,1.5,4.8,1.0,1.4); cm(s,q-.02,1.5,4.8,1.42,2.7,dur=.14,ease='out')
@shot('C07b','c07:and-0.10')
def _(s):   # right in your face
    s.plate('gym_bl',blur=5,fg=False); W0=s.T; D=s.dur; k=W0('c07:whistle')-.06; y=you(s,px=(700,2010),ppm=930,yaw=40,hyaw=6,emo='worried',look=(.7,.1),order=4,bndl=.41); c_=coach(s,px=(1620,1990),ppm=930,yaw=-52,emo='angry',look=(-.7,-.1),order=6); c_.do(-1,dur=.01,R=(6,-10,26,'pinch',0)); c_.hold(-1,'R',WHI); c_.do(.05,dur=.3,ease='in',shiftx=0) if 0 else None; c_.do(k-.30,dur=.24,R=(-12,16,30,'pinch',0),lean=8); c_.do(k,dur=.1,lean=20,bulge=1,sh=6); c_.wob(k,D,'hroll',2,14); mq(c_)
    y.do(k,dur=.08,emo='shock',lid=.9,rot=-3,lean=-5,glr=-16,gly=-5,wind=6,sh=8); y.do(k+.05,dur=.12,R=(18,20,8,'flat',0)); y.tremble(k,D+.1,1.4); mq(y)
    def w(c,t):
        if t<k: return
        x,yy,p=bpx(c_,'wrR',(0,8,4))(t)
        for i in range(6):
            u=((t-k)*2.6+i/6)%1; r=60+720*u; th=.42; c.drawPath(spline([(x-r*math.cos(th*v),yy+r*math.sin(th*v)*.95) for v in(-1,-.5,0,.5,1)],False),stroke('ffffff',22*(1-u)+4,.85*(1-u*.7)))
    s.prop(w,'mid'); s.sfx(k,'whistle_coach',2); s.sfx(k,'wind_soft',-6); s.shake(k,16,D-k); s.cam(0,.50,.54,1.06); s.cam(k,.50,.52,1.26,dur=.12,ease='out'); s.cam(k+.14,.5,.52,1.34,dur=D,ease='lin')
