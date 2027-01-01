import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
STARE=('neutral','curious','blank','suspicious'); SHK=('shock','scared','wow','shock')
def cold(s,t0=0.,d=.5,a=.55): s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-900,-900,3300,2300),sk.Paint(BlendMode=sk.BlendMode.kSaturation,Color=fill('8088a0',a*smooth((t-t0)/d)).getColor())),'top')
@shot('G01','g01-0.14')
def _(s):   # pop, pop, pop
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; k=W0('g01:reality')-.18; crowd(s,lambda x,y,ph:-1,'back',hop=.6,gone=lambda x,y,ph:k+min(.55,ph*.35+abs(x)*.07)); y=you(s,(0,1.95,0),yaw=0,emo='grin',look='cam',order=6,bndl=1.); y.do(-1,dur=.01,pose='cheer',bndl=1.); y.do(k+.1,dur=.25,emo='worried',look=(-.9,.1)); y.do(k+.35,dur=.35,pose='rest',emo='sad'); y.do(k+.1,dur=.5,ease='lin',bndl=.41); mq(y); [s.sfx(k+.05*i,'pop',-1) for i in range(10)]; s.sfx(k-.1,'timewarp',-2); s.sfx(k,'crowd_cheer',-14) if 0 else None; cold(s,k,.6); cm(s,0,0,2.4,.7,1.35); cm(s,k,0,2.2,.75,1.55,dur=D)
@shot('G01b','g01:nobody-0.12')
def _(s):   # the real gym
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; cold(s,-1,.1,.35); stands(s,((11,0),(12,1),(12,2)),emo=STARE,pose=('crossed','clasp','rest','hips'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); y=you(s,(0,3.6,0),yaw=0,emo='sad',look=(0,-.7),order=6,bndl=.41); y.do(.3,dur=.4,slump=.7,hpitch=5); mq(y); s.sfx(.1,'wind_soft',2); cm(s,0,0,3.6,.95,2.1); cm(s,.02,0,4.2,.85,1.12,dur=D)
@shot('G02','g02-0.12')
def _(s):   # toes on the line
    s.plate('gym_blw'); s.cx0=-1; W0=s.T; D=s.dur; line(s,4.35,w=.10); y=you(s,(-1.05,4.5,0),yaw=10,emo='sad',order=5,bndl=.41); y.do(.3,dur=.25,fRf=-3) if 0 else None; flashb(y,.5,.4); s.sfx(.5,'beep_low',-1); s.sfx(1.1,'heartbeat',4); cm(s,0,-1.05,4.5,.60,1.5); cm(s,.02,-1.02,4.45,.26,2.3,dur=D)
@shot('G03','g03-0.12')
def _(s):   # the coach
    y=cc(s,'gym_rev',yaw=-4,emo='angry',look=(0,0),z0=1.10,z1=1.22); y.do(-1,dur=.01,pose='crossed'); mq(y); y.wob(0,s.dur,'fRp',10,3); s.sfx(0,'whoosh_soft',0); s.sfx(.1,'heartbeat',4); vign(s,.45,t1=.1)
@shot('G03b','g03:staring#2-0.10')
def _(s):   # Tessa
    a=tc(s,'gym_bl',yaw=-4,emo='smug',look=(0,0),z0=1.16,z1=1.30); a.do(-1,dur=.01,R=(-9,3,24,'relax',0)); a.do(.5,dur=.3,hroll=7,smile=.9); mq(a); s.sfx(0,'whoosh_soft',1); s.sfx(.1,'heartbeat',5); vign(s,.52,t1=.1)
@shot('G03c','g03:staring#3-0.10')
def _(s):   # Zoe
    z=zc(s,'gym_bl',yaw=6,emo='worried',look=(0,.05),z0=1.22,z1=1.38); z.do(-1,dur=.01,smile=-.5,pose='clasp'); z.do(.65,dur=.2,browh=2); mq(z); s.sfx(0,'whoosh_soft',2); s.sfx(.1,'heartbeat',6); vign(s,.6,t1=.1)
@shot('G04','g04-0.14')
def _(s):   # looks away
    s.plate('gym_bl',blur=5,fg=False); W0=s.T; D=s.dur; k=W0('g04:meet')-.35; y=you(s,px=(640,2030),ppm=930,yaw=48,hyaw=0,emo='sad',look=(.8,.1),order=4,bndl=.41); z=zoe(s,px=(1580,2020),ppm=930,yaw=-30,emo='worried',look=(-.6,.1),order=5); z.do(k,dur=.3,yaw=26,hyaw=8,look=(.6,-.5),emo='sad',smile=-.5); y.do(k+.45,dur=.3,emo='hurt',look=(.7,-.2)); y.do(k+1.0,dur=.3,look=(.1,-.6)); mq(y); mq(z); s.sfx(k,'sigh_cloth',2); s.cam(0,.50,.54,1.12); s.cam(.02,.48,.53,1.28,dur=D,ease='lin')
@shot('G04b','g04:something-0.12')
def _(s):   # a cord, and then not
    y=yc(s,'gym_bl',x=960,yaw=0,emo='tired',look=(0,-.5),z0=1.18,z1=1.50,cy=.50); W0=s.T; k=W0('g04:snaps')-.03; y.do(.2,dur=.3,look=(0,0),emo='hurt'); y.do(k,dur=.08,emo='angry',eye=1.1,browa=-16,look='cam' if 0 else (0,0),sh=5); y.tremble(.3,k,.8); mq(y); Yc=1080*.90
    def rope(c,P_,w=26):
        p=spline(P_,False); c.drawPath(p,stroke(INK,w+10)); c.drawPath(p,stroke('d9a65a',w)); n=len(P_)
        L_=[(lerp(P_[0][0],P_[-1][0],i/26),np.interp(lerp(P_[0][0],P_[-1][0],i/26),*zip(*sorted(P_)))) for i in range(27)]; [c.drawPath(poly([(x-7,yy+w*.42),(x+7,yy-w*.42)],False),stroke('8a5a2a',4)) for x,yy in L_]
    def f(c,t):
        if t<k:
            u=smooth(t/k); a=5*u*math.sin(t*70); w=26-8*u; rope(c,[(-60,Yc),(400,Yc+a),(960,Yc-a),(1500,Yc+a),(1980,Yc)],w)
            for i in range(int(7*u)): an=(-1)**i; c.drawPath(spline([(930+i*11,Yc),(940+i*11+18*an,Yc-24-6*i),(950+i*11+44*an,Yc-34-4*i)],False),stroke('d9a65a',4))
        else:
            v=t-k; e=1-math.exp(-7*v)
            for g in(-1,1): x1=960+g*40+g*700*e; rope(c,sorted([(960+g*1040,Yc+30*e),(960+g*(1040+x1*g-960*g)/2 if 0 else (960+g*1040+x1)/2,Yc-120*math.sin(v*16)*math.exp(-4*v)+90*e),(x1,Yc-190*math.sin(v*13+.6)*math.exp(-3*v)+240*e)]),20)
    s.prop(f,'screen'); s.prop(lambda c,t:PR.burst(c,960,Yc,t-k,r=420,n=20,col='ffffff'),'screen'); s.sfx(.2,'metalcreak',-2); s.sfx(k,'metalsnap',7); s.sfx(k,'whoosh_fast',4); s.shake(k,22,.35); flash(s,k,.5,.08); vign(s,.6)
@shot('G05','g05-0.14')
def _(s):   # YOU WANT ME TO WALK
    y=yc(s,'gym_bl',x=960,yaw=0,emo='angry',look=(0,0),z0=1.20,z1=1.26,cy=.48); W0=s.T; w=W0('g05:walk')-.06; y.mcap=1.; y.do(.04,dur=.12,ease='back',lean=9,sh=6,R=(24,-2,20,'open',0),L=(24,-2,20,'open',0)); y.do(w,dur=.10,lean=17,R=(26,-14,16,'fist',0),L=(26,-14,16,'fist',0),hpitch=-5); y.tremble(w,s.dur+.1,1.2); s.prop(lambda c,t:rays(s,PW/2,PH*.5,t,'ff9a8a',.34*smooth((t-.05)/.1),20)(c,t),'back'); s.shake(.05,10,.3); s.shake(w,24,.5); s.sfx(w,'whoosh_fast',4); s.sfx(w,'thump',4); s.cam(w,.5,.47,1.48,dur=.10,ease='out')
@shot('G06','g06-0.12')
def _(s):   # the wave
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; k=W0('g06:loud')-.10; stands(s,((11,0),(12,1),(12,2)),emo=lambda sd:0 if 0 else 'shock',pose=('crossed','rest','hips'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0) if 0 else stands(s,((11,0),(12,1),(12,2)),emo='shock',pose=('up','rest','clasp'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); y=you(s,(0,4.3,0),yaw=0,emo='angry',look=(0,0),order=6,bndl=.41); y.mcap=1.; y.do(-1,dur=.01,mopen=.9,smile=-.6,R=(16,-24,10,'fist',0),L=(16,-24,10,'fist',0),lean=8,sh=6); y.wob(0,D,'hroll',2,12)
    c_=coach(s,(2.3,4.6,0),yaw=-40,emo='shock',look=(-.6,0),order=5); c_.do(.1,dur=.2,lean=-14,R=(20,14,14,'open',0),L=(20,14,14,'open',0)); mq(c_); c_.wob(.1,D,'sway',2,9)
    def w(c,t):
        for i in range(5):
            u=(t*1.5+i*.2)%1; x,yy,p=pk(s,0,4.3,0); r=p*7.5*u; c.drawOval(sk.Rect.MakeLTRB(x-r,yy-r*.30,x+r,yy+r*.30),stroke('ffffff',18*(1-u)+3,.85*(1-u)))
    s.prop(w,'back'); s.sfx(0,'windgust' if 0 else 'whoosh_fast',4); s.sfx(k,'dong_low',2); s.shake(0,16,1.4); cm(s,0,0,4.4,.95,1.9); cm(s,.05,.2,4.6,.85,1.15,dur=D)
@shot('G06b','g06:basketballs-0.16')
def _(s):   # hands still going, balls not
    s.plate('gym_blw'); s.cx0=-1; W0=s.T; D=s.dur; k=W0('g06:stop')-.10
    for i,(X,Y,sd,yw) in enumerate(((-2.1,6.3,34,30),(-.75,6.0,23,6),(.65,6.4,47,-26))):
        a=s.actor(f'k{i}',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo='happy',look=(.2,-.3),speaker='NOBODY',order=3); h=('L','R','L')[i]; g=1 if h=='L' else -1; dribble(s,X+.40*g,Y-.12,.66,2.1,.17*i,stop=k+.05*i,snd=-7); a.do(-1,dur=.01,**{h:(17,-19,17,'open',0)})
        for j in range(int(k*2.1)+1): a.do(max(0,(j-.17*i)/2.1+.1),dur=.14,**{h:(17,-26 if j%2 else -17,17,'open',0)})
        a.do(k+.05*i,dur=.12,emo='shock',look=(.7*(1 if i==0 else -.6 if i==2 else 0),.1)); s.sfx(k+.35+.05*i,'thump',-10)
    s.sfx(k,'record_scratch',-3); cm(s,0,-.75,6.2,.75,1.55); cm(s,k,-.75,6.2,.80,1.85,dur=.16,ease='out')
@shot('G06c','g06:across-0.12')
def _(s):   # nobody breathes
    s.plate('gym_blw'); s.cx0=-.8; W0=s.T; D=s.dur; stands(s,((11,0),(12,1),(12,2)),emo=SHK,pose=('rest','clasp','rest'),seed=15,xs=(-6.6,5.2),yaw=0,hop=0); s.sfx(.05,'crowd_gasp',-2); cm(s,0,2.6,8.3,1.2,1.7); cm(s,.02,-2.6,8.3,1.2,1.7,dur=D)
@shot('G07','g07-0.14')
def _(s):   # dead silence, one ball
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; cold(s,-1,.1,.4); stands(s,((11,0),(12,1),(12,2)),emo=SHK,pose=('rest','clasp','rest'),seed=21,xs=(-6.2,5.0),yaw=0,hop=0); y=you(s,(0,4.0,0),yaw=0,emo='angry',look=(0,0),order=6,bndl=.41); y.do(-1,dur=.01,R=(8,-34,8,'fist',0),L=(8,-34,8,'fist',0)); y.wob(0,D,'lift',.012,1.6); mq(y); X=lambda t:-2.6+2.0*(1-math.exp(-1.5*t))
    def rb(c,t): q=pk(s,X(t),3.0,.125); c.drawOval(sk.Rect.MakeLTRB(q[0]-q[2]*.14,q[1]+q[2]*.09,q[0]+q[2]*.14,q[1]+q[2]*.14),fill(INK,.3)); c.save(); c.translate(q[0],q[1]); bball(c,q[2]*.125,X(t)*460); c.restore()
    s.prop(rb,'front'); s.sfx(.5,'clock_ticks',-14); cm(s,0,0,4.2,.85,1.12); cm(s,.02,0,4.1,.85,1.25,dur=D,ease='lin')
@shot('G08','g08-0.12')
def _(s):   # lazy?
    y=yc(s,'gym_rev',x=1100,yaw=-14,emo='angry',look=(-.4,0),z0=1.18,z1=1.30,cy=.49); W0=s.T; l=W0('g08:lazy')-.05; y.mcap=1.; y.do(.05,dur=.2,R=(-6,-9,22,'flat',0),browh=1); y.do(l,dur=.12,lean=8,hroll=6,smile=-.6); y.do(l+.4,dur=.3,emo='hurt',lean=3); s.sfx(.1,'heartbeat',3)
@shot('G09','g09-0.12')
def _(s):   # shaking all over
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; r=W0('g09:raw')-.1; y=you(s,(.1,7.0,0),yaw=8,emo='angry',look=(.2,0),order=5,bndl=.41); y.do(-1,dur=.01,R=(9,-34,8,'fist',0),L=(9,-34,8,'fist',0),sh=5); y.tremble(0,D+.2,1.3); y.do(r,dur=.4,emo='hurt',look=(.1,-.3)); mq(y); s.sfx(.1,'heartbeat',5); s.sfx(1.,'heartbeat',6); cm(s,0,.1,7.0,.75,1.5); cm(s,.02,.1,7.0,1.02,2.2,dur=D)
@shot('G09b','g09:three-0.12')
def _(s):   # three years under one cork
    s.plate('gym_bl',blur=16,fg=False); W0=s.T; D=s.dur; k=W0('g09:everything')+.05; s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-400,-400,2700,1700),fill('1b1240',.72)),'back'); q=random.Random(3); B=[(q.uniform(-120,120),q.random(),q.uniform(.7,1.4),i%3) for i in range(16)]
    def f(c,t):
        j=(3+9*smooth(t/k))*math.sin(t*58)*(t<k+.1); c.save(); c.translate(960+j,960); c.rotate(j*.25); c.scale(1.12,1.12); glass=spline([(-170,0),(-186,-120),(-184,-380),(-150,-480),(-72,-540),(-66,-640),(66,-640),(72,-540),(150,-480),(184,-380),(186,-120),(170,0)],True,.12); lv=lerp(-330,-560,smooth(t/k)); glow(c,0,-280,520,'ff4a4a',.35); c.save(); c.clipPath(glass,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeLTRB(-250,lv,250,20),fill('ff4a4a')); c.drawRect(sk.Rect.MakeLTRB(-250,-140,250,20),fill('b81f4a',.55)); c.drawPath(spline([(-250,lv),(-120,lv+16*math.sin(t*9)),(0,lv-16*math.sin(t*9)),(120,lv+16*math.sin(t*9)),(250,lv)],False),stroke('ffd0a0',12))
        for x,ph,v,kd in B:
            u=(t*.8*v+ph)%1; y=lerp(-20,lv+20,u); c.save(); c.translate(x+18*math.sin(t*4+ph*9),y)
            if kd==0: c.drawCircle(0,0,16*v,stroke('ffd9c0',5))
            elif kd==1: c.scale(2.6,2.6); shoeprint(c,1.,'ffd23f')
            else: c.rotate(30*math.sin(t*3+ph*6)); gfx_bill_leaf(c,0,0,74,0)
            c.restore()
        c.restore(); c.drawPath(glass,fill('dff4ff',.14)); c.drawPath(glass,stroke(INK,16)); c.drawPath(spline([(-140,-60),(-152,-220),(-146,-380)],False),stroke('ffffff',16,.8)); c.restore()
        u=t-k; yy=960-1.12*650-(0 if u<0 else 2600*u); c.save(); c.translate(960+j*(u<0)+(220*u if u>0 else 0),yy-(8*abs(math.sin(t*30))*smooth(t/k) if u<0 else 0)); c.rotate(0 if u<0 else 700*u); R(c,-64,-60,128,92,18,'d9a065',12); [c.drawCircle(x_,y_,6,fill('9a6238')) for x_,y_ in((-30,-30),(20,-10),(34,-40),(-10,6))]; c.restore()
        if u>0:
            for i in range(26): a=math.radians(-90+(i%13-6)*7.5); v=900+130*(i%5); w=max(0,u-.02*(i//13)); x_,y_=960+math.cos(a)*v*w,960-1.12*640+math.sin(a)*v*w+1500*w*w; c.drawCircle(x_,y_,26*(1-.5*w),stroke(INK,8)); c.drawCircle(x_,y_,26*(1-.5*w),fill(('ff4a4a','ff8a3a','ffd23f')[i%3]))
    s.prop(f,'screen'); s.sfx(.1,'metalcreak',0); s.sfx(k,'pop',9); s.sfx(k,'steamhiss',0); s.sfx(k+.05,'splash',-4); s.shake(k,20,.4); s.sfx(.4,'heartbeat',6); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.1,dur=D)
@shot('G10','g10-0.12')
def _(s):   # any idea
    y=yc(s,'gym_bl',yaw=14,emo='angry',look=(.4,0),z0=1.14,z1=1.28); W0=s.T; k=W0('g10:idea')-.05; y.mcap=1.; y.do(.02,dur=.16,R=(18,6,26,'open',0),lean=6); y.do(k,dur=.14,R=(4,4,36,'point',0),lean=11); y.do(k+.7,dur=.3,R=(-8,-9,20,'flat',0),emo='hurt',lean=4,look=(.2,.1)); s.sfx(0,'whoosh_soft',2); s.shake(k,6,.2)
@shot('G10b','g10:calculate-0.12')
def _(s):   # adding up every one
    y=yc(s,'oak_cu',x=PW/2,yaw=0,emo='worried',look=(-.6,.7),z0=1.05,z1=1.12,cy=.52); W0=s.T; D=s.dur; y.mcap=1.; y.do(-1,dur=.01,mw=.8); y.do(.5,dur=.3,look=(.6,.7)); y.do(1.0,dur=.3,look=(-.6,.6),emo='nervous'); y.do(.1,dur=.25,R=(6,-6,28,'point',0),L=(8,-9,28,'open',0)); y.wob(.3,D,'hroll',3,2.4)
    def f(c,t):
        for i in range(9):
            a=math.radians(-172+20.5*i); k=.05+.11*i; g=pop(t,k,.2)
            if g<=.01: continue
            x,yy=960+760*math.cos(a),690+500*math.sin(a); c.save(); c.translate(x,yy); c.scale(g,g)
            if i%2: gfx_bill_leaf(c,0,0,150,(-10,8)[i//2%2]+5*math.sin(t*3+i))
            else: c.drawCircle(0,-24,62,fill('2b2f63',.85)); c.rotate(10*math.sin(t*3+i)); shoeprint(c,3.6,'ffd23f')
            c.restore()
    s.prop(f,'screen'); [s.sfx(.05+.11*i,'pop' if i%2 else 'beep',-5) for i in range(9)]; s.prop(lambda c,t:c.drawRect(sk.Rect.MakeLTRB(-900,-900,3300,2300),fill('1b1240',.38)),'back')
@shot('G10c','g10:afford-0.12')
def _(s):   # five metres, nine dollars
    s.plate('rest_dooro'); W0=s.T; D=s.dur; P=s.project; X0=-1.45 if 0 else None; cx_,cy_=(708*1920/1440 if 0 else 0,0); mk=json_mark('rest_dooro'); x,yy,p=0,0,0; y=you(s,mk,yaw=-10,emo='worried',look=(-.7,-.5),order=4,bndl=.35); y.mcap=1.; y.do(-1,dur=.01,R=(-6,-32,12,'fist',0),L=(-6,-32,12,'fist',0),crouch=.06,fRf=-2,fLf=-2); y.wob(0,D,'side',5,3.2); y.wob(0,D,'crouch',.03,3.2)
    e0=pk(s,*mk); ex=max(((1,0),(-1,0),(0,1),(0,-1)),key=lambda d:e0[0]-pk(s,mk[0]+d[0]*.5,mk[1]+d[1]*.5,0)[0])
    for i in range(5):
        X,Y=mk[0]+ex[0]*(.40+.33*i)-ex[1]*.0,mk[1]+ex[1]*(.40+.33*i); k=.10+.15*i; decal(s,X,Y,lambda c,t,k=k:(lambda g:shoeprint(c,1.9*g,'ffb52e') if g>.01 else None)(pop(t,k,.2)),rot=70); s.sfx(k,'beep',-3); s.prop(lambda c,t,X=X,Y=Y,k=k,i=i:(lambda g,q:gfx_bill_leaf(c,q[0],q[1]-6*math.sin(t*4+i),q[2]*.24*g,(-8,6)[i%2]) if g>.01 else None)(pop(t,k+.06,.2),pk(s,X,Y,.34)),'front')
    s.sfx(.4,'gulp',-2); s.sfx(1.0,'drip1',0); cm(s,0,mk[0]+ex[0]*.6,mk[1]+ex[1]*.6,.72,1.12); cm(s,.02,mk[0]+ex[0]*.65,mk[1]+ex[1]*.65,.72,1.24,dur=D,ease='lin')
def json_mark(k):
    import json; m=json.load(open(f'plates/{k}.json'))['marks']; return tuple(next(iter(m.values()))) if m else (0,0,0)
@shot('G11','g11-0.14')
def _(s):   # stomp, stomp, stomp
    s.plate('gym_bl',blur=7,fg=False); W0=s.T; D=s.dur
    for i,(x,sd,o) in enumerate(((260,23,3),(860,47,4),(1460,34,3),(2060,52,4))):
        a=s.actor(f'v{i}',px=(x,1140),ppm=1150,cast=crowd_look(sd),yaw=(36,-20,24,-36)[i],emo='happy',speaker='NOBODY',order=o)
        for j in range(5):
            t=.06+.34*j+.08*i; f='fR' if (i+j)%2 else 'fL'; a.do(t,dur=.14,ease='out',**{f+'u':20,f+'p':-12}); a.do(t+.16,dur=.08,ease='grav',**{f+'u':0,f+'p':0}); s.prop(lambda c,t_,t=t,x=x,j=j,i=i:dust(c,x+(60 if (i+j)%2 else -40),1150,t_-t-.24,80,8,'ffffff',i+j),'mid'); s.sfx(t+.24,'thump',-3-(i%2)*3)
    s.shake(.1,7,D); s.cam(0,.48,.72,1.05); s.cam(.02,.53,.73,1.16,dur=D,ease='lin')
@shot('G11b','g11:building-0.16')
def _(s):   # for free
    s.plate('oak_midc'); W0=s.T; D=s.dur; f=W0('g11:free')-.06; y=you(s,(.05,.15,0),yaw=0,emo='angry',look=(0,0),order=9,bndl=.41); y.mcap=1.; y.do(f,dur=.12,R=(26,4,20,'open',0),L=(26,4,20,'open',0),lean=8)
    for i,(X,Y,sd,g,t0) in enumerate(((-3.4,1.05,34,1,-.2),(3.5,.85,52,-1,.05),(-4.4,.75,23,1,.15),(4.3,1.2,8,-1,-.35))): a=s.actor(f'r{i}',(X,Y,0),cast=crowd_look(sd),yaw=78*g,hyaw=-20*g,emo='laugh',look=(.2*g,0),speaker='NOBODY',order=5+i); a.walk(t0,t0+1.9,(X+7.4*g,Y,0),run=True); mq(a)
    s.sfx(0,'kidsrun',2); s.sfx(f,'whoosh_soft',2); s.shake(f,8,.2); cm(s,0,0,.3,.80,1.15); cm(s,.02,.02,.3,.90,1.35,dur=D)
@shot('G12','g12-0.12')
def _(s):   # laughing
    s.plate('gym_bl',blur=4,fg=False); W0=s.T; D=s.dur
    for i,(x,sd,yw) in enumerate(((620,47,28),(1640,34,-28))): a=s.actor(f'l{i}',px=(x,2000),ppm=930,cast=crowd_look(sd),yaw=yw,emo='laugh',look=(.3*(1-2*i),0),speaker='NOBODY',order=4); a.laugh(0,D+.2,1.5); a.mcap=.9; a.do(-1,dur=.01,mopen=.6); a.do(.1+.15*i,dur=.2,R=(-2,-10,22,'flat',0)); a.wob(0,D,'side',5,2.4,i)
    s.sfx(0,'crowd_laugh',-2); s.cam(0,.5,.53,1.10); s.cam(.02,.5,.52,1.20,dur=D,ease='lin')
@shot('G12b','g12:pacing-0.12')
def _(s):   # up and down, up and down
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; a=s.actor('p',(-1.6,3.2,0),cast=crowd_look(23),yaw=78,hyaw=-24,emo='bored',look=(.2,.2),speaker='NOBODY',order=4); h=D*.52; a.do(-1,dur=.01,L=(-2,-8,28,'grip',0)); a.walk(-.1,h,(1.5,3.2,0),swing=1.2); a.do(h,dur=.12,yaw=-78,hyaw=24); a.walk(h+.05,D+.2,(-1.0,3.2,0),swing=1.2)
    for i in range(14):
        X=-1.6+.44*i if i<8 else 1.5-.44*(i-7); t0=.02+i*(D/14); decal(s,X,3.05+.16*(i%2)+(.0 if i<8 else -.34),lambda c,t,t0=t0:(lambda g:shoeprint(c,1.9*g,'5dffb0') if g>.01 else None)(pop(t,t0,.14)),rot=90 if i<8 else -90); s.sfx(t0,'pop',-9)
    s.sfx(0,'footsteps_run',0); cm(s,0,0,3.2,.65,1.7); cm(s,.02,0,3.2,.65,1.85,dur=D,ease='lin')
@shot('G12c','g12:wasting-0.12')
def _(s):   # the step tree
    s.plate('town_side'); s.cx0=2.4; W0=s.T; D=s.dur; g_=W0('g12:grow')-.15; tx,ty=1.6,1.15; q=random.Random(7); F=[]
    for i in range(22): a=q.uniform(0,6.28); r=math.sqrt(q.random()); F.append((r*math.cos(a)*1.45,3.05+r*math.sin(a)*.72,.05+q.random()*(g_+.35),q.uniform(-25,25),i))
    C=s.project(tx,ty,3.05); pp=s.ppm(tx,ty,3.05)
    def f(c,t):
        for dx,z,k,r,i in F:
            g=pop(t,k,.25)
            if g<=.01: continue
            fall=max(0,t-g_-.35-.08*i) if i<9 else 0; x,y,p=pk(s,tx+dx,1.0,max(.05,z-2.6*fall*fall if fall else z)); c.save(); c.translate(x,y); c.rotate(r+8*math.sin(t*2.4+i)+200*fall*(z-2.6*fall*fall>.05)); c.drawPath(poly([(0,-p*.17),(0,-p*.08)],False),stroke('6a4326',5)); c.scale(p/100*1.35*g,p/100*1.35*g); shoeprint(c,1.,('5dffb0','ffd23f','7fd0ff')[i%3]); c.restore()
    s.prop(f,'mid'); a=s.actor('n1',(2.75,.95,0),cast=crowd_look(47),yaw=-40,emo='wow',look=(-.4,.8),speaker='NOBODY',order=6); a.do(.4,dur=.3,pose='up',emo='laugh'); b=s.actor('n2',(.55,.85,0),cast=crowd_look(52),yaw=40,emo='happy',look=(.4,.8),speaker='NOBODY',order=6); b.do(.7,dur=.3,pose='cheer'); mq(a); mq(b); [s.sfx(F[i][2],'pop',-6) for i in range(0,20,2)]; s.sfx(0,'birds_day',-10); s.sfx(g_,'magic_shimmer',-6); s.grade(sat=1.05); cm(s,0,1.6,1.1,2.9,1.55); cm(s,g_-.2,1.65,1.1,2.0,1.22,dur=.9)
@shot('G13','g13-0.12')
def _(s):   # one hand or the other
    y=yc(s,'gym_bl',x=PW/2,y=1800,ppm=820,yaw=0,emo='hurt',look=(0,0),z0=1.06,z1=1.14,cy=.52); W0=s.T; D=s.dur; a=W0('g13:walking')-.12; b=W0('g13:class')+.05; y.mcap=1.; y.do(.05,dur=.3,R=(30,-2,20,'open',0),L=(30,-2,20,'open',0)); y.do(a,dur=.25,R=(38,4,14,'open',0),L=(38,-6,14,'open',0),hroll=-6,look=(-.7,.2)); s.sfx(a,'pop',2)
    def f(c,t):
        g=pop(t,a,.25); 
        if g<=.01: return
        x,yy,p=bpx(y,'wrR',(4,0,4))(t); c.save(); c.translate(x,yy-p*.20+6*math.sin(t*4)); c.scale(p/100*g,p/100*g); R(c,-19,-40,38,54,2,'f4ead4',2.4); R(c,-15,-36,30,50,1,'d9432f',2.); R(c,-9,-31,18,18,1.4,'dff2ff',1.6); c.drawCircle(10,-6,2.2,fill('ffd23f')); [ (c.save(),c.translate(-22+12*i,22-3*(i%2)),c.rotate(70),shoeprint(c,.55,'ffd23f'),c.restore()) for i in range(4)]; c.restore()
    s.prop(f,'mid')
    def m(c,t):
        g=pop(t,W0('g13:buying')-.1,.25)
        if g<=.01: return
        x,yy,p=bpx(y,'wrL',(4,0,4))(t); vic(c,x,yy-p*.02+6*math.sin(t*4+2),p/100*1.7*g)
    s.prop(m,'mid')
@shot('G13b','g13:my-0.08')
def _(s):   # her sister
    s.plate('bedroom_wide'); W0=s.T; D=s.dur; s.light(tint=(.98,.93,1.0)); l=lily(s,(-1.62,2.25,0),sit=.62,yaw=48,emo='tired',look=(.5,-.1),order=3); l.do(-1,dur=.01,lean=-6,blush=1,pose='lap',fwd=30,flift=10); k=.45; l.do(k,dur=.07,ease='out',lean=9,hpitch=12,emo='closed',R=(-11,8,26,'fist',0)); l.do(k+.12,dur=.14,lean=-2,hpitch=2); l.do(k+.5,dur=.3,emo='gentle',R=(-5,-38,24,'relax',0),look=(.6,.1)); mq(l); blanket(s,l); s.sfx(k,'breath',0); s.sfx(k,'thump',-9)
    x0=lambda t:(-.98,1.75,.02); s.prop(lambda c,t:(lambda q,g:(glow(c,q[0],q[1]-q[2]*.2,q[2]*.55*g,'ffc98a',.55*g),vic(c,q[0],q[1],q[2]/100*1.35*g)))(pk(s,-.62,1.7,.62+.02*math.sin(t*3)),pop(t,W0('g13:medicine')-.25,.3)) if t>W0('g13:medicine')-.25 else None,'front'); s.sfx(W0('g13:medicine')-.2,'magic_shimmer',-5); cm(s,0,-1.2,2,.90,1.75); cm(s,.02,-1.12,2,.92,2.05,dur=D,ease='lin')
def blanket(s,a):
    def f(c,t):
        g=lambda X,Y,Z:s.project(X,Y,Z); br=.012*math.sin(t*2.2); top=[g(-1.86,2.22,.60+br),g(-1.66,2.16,.68+br),g(-1.36,2.10,.67+br),g(-1.14,2.02,.56)]; bot=[g(-1.02,1.95,.26),g(-1.13,1.92,.20),g(-1.27,1.92,.25),g(-1.42,1.90,.19),g(-1.58,1.92,.25),g(-1.74,1.94,.20),g(-1.92,2.05,.28)]
        p=spline(top+bot,True,.15); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill('5f9aa6')); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
        for i in range(6): x=top[0][0]+i*62; c.drawPath(poly([(x,top[0][1]-90),(x-26,bot[0][1]+60)],False),stroke('8fc4c8',6,.75))
        for j in range(3): yy=top[0][1]+30+j*66; c.drawPath(spline([(top[0][0]-60,yy),((top[0][0]+top[3][0])/2,yy+10),(top[3][0]+80,yy+14)],False),stroke('437c8c',5,.7))
        q=sk.Path(p); q.offset(-10,-14); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(p,fill('2d3f80',.38)); c.restore()
    s.prop(f,'mid')
