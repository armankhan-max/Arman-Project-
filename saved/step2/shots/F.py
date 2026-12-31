import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
LK=lambda c:thumbi(c,2.3); BL=lambda c,r=0.:belli(c,2.3,ring=r)
MINT='5dffb0'
@shot('F01','f01-0.12')
def _(s):   # screw it
    y=yc(s,'gym_bl',x=960,yaw=0,emo='sad',look=(0,-.7),z0=1.12,z1=1.2,cy=.48); W0=s.T; k=W0('f01:Screw')-.05; y.do(-1,dur=.01,hpitch=11,slump=.8); y.do(k+.02,dur=.16,ease='back',emo='determined',look=(0,0),hpitch=-3,slump=0,browd=16); y.do(k+.3,dur=.16,R=(12,2,32,'fist',0),L=(11,-2,32,'open',0)); y.do(k+.55,dur=.10,ease='out',R=(-1,-2,33,'fist',0),L=(1,-4,31,'open',0)); mq(y); s.prop(lambda c,t:rays(s,960,520,t,'fff3c0',.34*smooth((t-k)/.12),18)(c,t),'back'); s.prop(lambda c,t:PR.burst(c,*bpx(y,'chest',(0,-3,34))(t)[:2],t-k-.65,r=260,n=14,col='ffffff'),'mid'); s.sfx(k,'whoosh_fast',3); s.sfx(k+.65,'thump',5); s.shake(k+.65,10,.2); flash(s,0,.5,.12)
@shot('F01b','f01:What-0.12')
def _(s):   # wipe them off the picture
    s.plate('gym_blw'); s.cx0=-.8; W0=s.T; D=s.dur; k=W0('f01:any')-.30; q=random.Random(15); ks=lambda X:k+.05+(X+6.6)/11.8*.55; L=[]
    for n,r in ((11,0),(12,1),(12,2)):
        Y,Z=STEPZ[r]; L+=[(Y,lerp(-6.6,5.2,(i+.5)/n)+q.uniform(-.15,.15),Z,q.randrange(1,60),q.random()) for i in range(n)]
    L.sort(reverse=True)
    def f(c,t):
        for Y,X,Z,sd,ph in L:
            u=t-ks(X); x,y,p=pk(s,X,Y,Z)
            if u<0: person(c,x,y,p,sd,('crossed','hips')[sd%2],('neutral','blank')[sd%2],0)
            elif u<.8: person(c,x+p*(4.4*u+ph*u),y-p*(3.2*u-3.0*u*u+ph*u),p,sd,'up','shock',0,rot=520*u*(1 if ph>.4 else -1),sh=0)
    s.prop(f,'back'); y=you(s,(-.7,6.1,0),yaw=0,emo='determined',look=(0,0),order=6,bndl=.41); y.do(k-.35,dur=.25,R=(-20,8,20,'flat',0),twist=16,look=(-.6,.1)); y.do(k,dur=.55,ease='smooth',R=(42,12,6,'flat',0),twist=-16,look=(.7,.1)); y.do(k+.7,dur=.25,emo='grin',look='cam',pose='hips',twist=0); mq(y); s.prop(lambda c,t:(lambda x:[c.drawPath(spline([(x-260-40*i,140+200*i),(x-60,260+170*i),(x+30-30*i,420+170*i)],False),stroke('ffffff',16-3*i,.75)) for i in range(4)])(lerp(-100,2100,(t-k)/.62)) if k<t<k+.62 else None,'mid'); s.sfx(k,'whoosh_fast',5); [s.sfx(k+.1+.08*i,'pop',-3) for i in range(7)]; s.shake(k+.1,8,.5); cm(s,0,-.7,7.4,1.2,1.2); cm(s,k+.6,-.7,6.4,1.0,1.9,dur=.6)
@shot('F02','f02-0.10')
def _(s):   # you, watching
    s.plate('gym_bl',blur=4,fg=False); W0=s.T; D=s.dur; k=W0('f02:watching')-.08; n=W0('f02:now')-.10; y=you(s,px=(960,2010),ppm=960,yaw=0,emo='grin',look=(0,0),order=5,bndl=.41,speaker='TUM'); y.do(k,dur=.16,ease='back',R=(20,8,34,'point',0),lean=8,emo='determined',smile=.6); y.do(n,dur=.12,lean=14,emo='grin'); y.do(n+.2,dur=.15,lean=9); mq(y); s.prop(lambda c,t:rays(s,960,500,t,'fff3c0',.36*smooth((t-k)/.1),18)(c,t),'back'); s.sfx(k,'whoosh_fast',2); s.sfx(n,'pop',4); s.cam(0,.5,.5,1.08); s.cam(k,.5,.48,1.26,dur=.14,ease='out'); s.cam(n,.5,.48,1.38,dur=.12,ease='out')
@shot('F02b','f02:hits-0.12')
def _(s):   # two fat buttons
    s.plate('gym_court',blur=5); W0=s.T; D=s.dur; a=W0('f02:like')-.02; b=W0('f02:subscribes')+.10; L=Light((-.42,-.86),shade=(.93,.92,.985),rim=(1,1,1))
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('2b3fa8',.35)),'back'); s.prop(lambda c,t:rays(s,PW/2,PH*.52,t,'ffffff',.16,20)(c,t),'back')
    pr=lambda t,k:smooth((t-k+.09)/.07)*(1-.55*smooth((t-k-.10)/.16)); ink=lambda t,k:clamp((t-k)/.05)
    def f(c,t):
        for x,k,c1,c2,ic,e in((600,a,'5b6bd8','2f8bff',LK,.0),(1320,b,'c9364a','ff3b4e',lambda c_:BL(c_,18*math.sin((t-b)*26)*math.exp(-3*max(0,t-b))*(t>b)),.10)):
            i=back(clamp((t-e)/.28),1.6)
            if i<=0: continue
            c.save(); c.translate(x,600+(1-i)*700); g=1+.05*math.sin(max(0,t-k)*18)*math.exp(-4*max(0,t-k)); c.scale(g,g); bigbtn(c,0,0,560,420,mix(c1,c2,ink(t,k)),pr(t,k),ic); c.restore(); PR.burst(c,x,560,t-k,r=430,n=22,col='ffe27a'); rr=random.Random(int(x))
            for j in range(26):
                u=t-k
                if 0<u<1.8: vx,vy=rr.uniform(-620,620),rr.uniform(-1250,-500); c.save(); c.translate(x+vx*u,560+vy*u+1100*u*u); c.rotate(rr.uniform(-700,700)*u); c.drawRect(sk.Rect.MakeXYWH(-13,-7,26,14),fill(('ff6f91','ffd23f','5fd0a0','4f9fe0','ffffff')[j%5])); c.restore()
    s.prop(f,'screen')
    def hd(c,t):
        T_=[(0,1200,1400),(max(.06,a-.36),760,900),(a-.10,690,560),(a,660,640),(a+.12,700,560),(b-.12,1400,560),(b,1370,640),(b+.14,1410,560),(b+.6,1500,1500)]
        for (t0,x0,y0),(t1,x1,y1) in zip(T_,T_[1:]):
            if t0<=t<=t1: u=smooth((t-t0)/(t1-t0)); bighand(c,L,lerp(x0,x1,u)+70,lerp(y0,y1,u)+70,10.5,238,'point',side='R',sleeve='ffc23d'); return
    s.prop(hd,'screen'); s.sfx(a,'pop',5); s.sfx(a,'coin_ding',-4); s.sfx(b,'pop',5); s.sfx(b,'bell',-14); s.sfx(.0,'whoosh_soft',0); s.cam(0,.5,.5,1.0); s.cam(.1,.5,.5,1.06,dur=D)
@shot('F02c','f02:puts-0.12')
def _(s):   # one free step, from the lens to the ankle
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; q=W0('f02:step')+.02; y=you(s,(0,2.7,0),yaw=6,emo='curious',look=(.1,.3),order=6,bndl=.42); tg=bpx(y,'anR' if 0 else 'anL',(0,8,6)); y.do(q+.1,dur=.2,look=(.1,-.8),emo='wow',hpitch=8); y.do(q+.7,dur=.25,look='cam',emo='grin',hpitch=0); mq(y)
    def f(c,t):
        if t<.04 or t>q+.05: return
        x1,y1,p=tg(t); u=smooth((t-.04)/(q-.04))**1.4; x=lerp(PW/2,x1,u)+260*math.sin(u*math.pi*1.5)*(1-u); yy=lerp(PH*.62,y1,u)-160*math.sin(math.pi*u); k=lerp(26,1.8,u**.55); glow(c,x,yy-k*3,k*26,MINT,.5); c.save(); c.translate(x,yy); c.rotate(14*math.sin(t*9)); shoeprint(c,k,MINT); c.restore()
        for j in range(8): v=clamp(u-.03*j); xx=lerp(PW/2,x1,v)+260*math.sin(v*math.pi*1.5)*(1-v); y_=lerp(PH*.62,y1,v)-160*math.sin(math.pi*v); c.drawCircle(xx+20*math.sin(j*2+t*20),y_,(9-j)*(1.4-u),fill('d8ffe8',.8))
    s.prop(f,'front'); beep(s,y,q+.04,4,col=MINT,R=1.3); s.sfx(.05,'magic_shimmer',-6); s.sfx(q+.04,'coin_ding',-1); s.sfx(q+.06,'pop',3); cm(s,0,0,2.7,.8,1.35); cm(s,.02,0,2.7,.7,1.7,dur=q); cm(s,q+.05,0,2.7,.75,2.0,dur=D)
@shot('F02d','f02:ankle-0.10')
def _(s):   # the bar goes up
    s.plate('gym_bl',blur=8,fg=False); W0=s.T; D=s.dur; k=W0('f02:counter')-.05; s.prop(lambda c,t:(c.save(),c.translate(960,650),(lambda g:c.scale(g,g))(1.16+.05*max(0,1-abs(t-k)/.12)),counter(c,.36+.03*(t>k)+.10*smooth((t-k-.10)/.5),t,max(0,1-abs(t-k)/.2),.86,hot=MINT if t>k else 'ffb52e'),c.restore()),'screen')
    s.prop(lambda c,t:(c.save(),c.translate(lerp(1700,960+250,smooth(t/k)),lerp(60,500,smooth(t/k)**1.4)),c.rotate(-30+60*t),shoeprint(c,lerp(13,4.5,smooth(t/k)),MINT),c.restore()) if t<k else PR.burst(c,1210,520,t-k,r=340,n=20,col='c8ffe0'),'screen'); s.sfx(k,'beep',5); s.sfx(k,'coin_ding',2); s.sfx(k+.2,'magic_shimmer',-6); s.shake(k,8,.2); s.cam(0,.5,.55,1.0); s.cam(.02,.5,.55,1.10,dur=D)
@shot('F03','f03-0.12')
def _(s):   # look! one
    y=yc(s,'gym_court',x=760,yaw=10,emo='curious',look=(.2,.1),z0=1.10,z1=1.2,cy=.50); W0=s.T; k=.10; y.do(k,dur=.14,ease='back',emo='wow',look=(.9,0),hyaw=22,R=None or (5,-43,5,'relax',0)); y.do(k+.2,dur=.18,ease='back',L=(26,4,28,'point',0),smile=.8); mq(y); s.sfx(k,'pop',4); s.sfx(k+.1,'magic_shimmer',-8)
@shot('F03b','f03:one-0.10')
def _(s):   # stepping onto the floor
    s.plate('gym_court'); W0=s.T; D=s.dur; st=W0('f03:floor')-.10; y=you(s,(-.62,2.4,0),yaw=20,emo='wow',look=(.8,0),order=4,bndl=.5); v=s.actor('viewer',(3.1,2.1,0),yaw=-80,emo='happy',look=(-.6,.1),order=5); v.do(-1,dur=.01,hyaw=38); v.walk(-.1,st,(.45,2.35,0),turn=-34); v.do(st+.05,dur=.2,hyaw=0,pose='upR',look='cam',emo='grin'); y.do(st-.1,dur=.25,emo='happy'); y.do(st+.15,dur=.25,look='cam'); mq(y); mq(v)
    s.prop(lambda c,t:(lambda q:c.drawPath(poly([(q[0]-60,-60),(q[0]+60,-60),*[(q[0]+q[2]*.62*math.cos(a*math.pi/12),q[1]+q[2]*.16*math.sin(a*math.pi/12)) for a in range(13)]]),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Color=sk.Color(255,240,190,int(46*smooth(t/.3))))))(pk(s,*v.pos.at(t))),'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('1c1a5a',.22*smooth(t/.3))),'back')
    s.sfx(0,'footsteps_walk',0); s.sfx(st,'coin_ding',-2); s.sfx(st,'pop',3); cm(s,0,.9,2.4,.75,1.25); cm(s,.1,.05,2.4,.76,1.75,dur=st+.2)
@shot('F04','f04-0.12')
def _(s):   # two, ten, fifty
    s.plate('gym_court'); W0=s.T; D=s.dur; two=.10; ten=W0('f04:Ten')-.08; fi=W0('f04:Fifty')-.10; y=you(s,(-.26,1.95,0),yaw=8,emo='grin',look='cam',order=5,bndl=.6); y.do(-1,dur=.01,pose='hips'); v=s.actor('viewer',(.30,1.98,0),yaw=-8,emo='laugh',look='cam',order=5); v.do(-1,dur=.01,pose='cheer'); v.wob(0,D,'lift',.03,2.2); y.do(two,dur=.12,emo='wow'); y.do(fi+.1,dur=.2,emo='shock',pose='rest',look=(-.9,.2)); y.do(fi+.45,dur=.2,look=(.9,.2)); mq(y); mq(v)
    near=sorted(CROWD,key=lambda q:math.hypot(q[0]-.02,(q[1]-2.1)*1.1)); T2={(near[0][0],near[0][1])}; T10={(q[0],q[1]) for q in near[1:9]}; T50={(q[0],q[1]) for q in near[9:50]}
    w=lambda x,yy,ph:two if (x,yy) in T2 else ten+ph*.22 if (x,yy) in T10 else fi+ph*.40 if (x,yy) in T50 else 1e9
    crowd(s,w,'back'); s.sfx(two,'pop',4); s.sfx(ten,'pop',4); [s.sfx(ten+.06*i,'pop',-3) for i in range(4)]; [s.sfx(fi+.06*i,'pop',-4) for i in range(7)]; s.sfx(fi+.1,'crowd_cheer',-2); s.shake(fi+.1,8,.5); cm(s,0,0,1.95,.85,2.0); cm(s,ten-.05,0,2.1,.8,1.6,dur=.25); cm(s,fi,0,2.8,.6,1.18,dur=.5)
@shot('F05','f05-0.12')
def _(s):   # a hundred behind her
    s.plate('gym_court'); W0=s.T; D=s.dur; b=W0('f05:behind')-.1; near=sorted(CROWD,key=lambda q:math.hypot(q[0]-.02,(q[1]-2.1)*1.1)); E={(q[0],q[1]) for q in near[:50]}; y=you(s,(0,1.75,0),yaw=0,emo='grin',look='cam',order=7,bndl=1.); y.do(-1,dur=.01,pose='hips'); y.do(b,dur=.25,emo='laugh',pose='cheer'); y.wob(b,D,'lift',.05,2.4); mq(y); w=lambda x,yy,ph:-1 if (x,yy) in E else .05+ph*.45; crowd(s,w,'back'); crowd(s,w,'front',front=True); [s.sfx(.06+.05*i,'pop',-4) for i in range(8)]; s.sfx(.1,'crowd_cheer',3); s.sfx(.2,'kidsrun',0); s.shake(.1,10,1.4); cm(s,0,0,3.0,.55,1.05); cm(s,b,0,2.2,.75,1.40,dur=D-b)
    rr=random.Random(5); CF=[(rr.uniform(60,1860),rr.uniform(-700,-20),rr.uniform(330,620),rr.random()*9) for _ in range(50)]; s.prop(lambda c,t:[(c.save(),c.translate(x+40*math.sin(t*4+f),y0+v*t*1.6),c.rotate(t*300+f*80),c.drawRect(sk.Rect.MakeXYWH(-12,-7,24,14),fill(('ff6f91','ffd23f','5fd0a0','4f9fe0','ffffff')[i%5])),c.restore()) for i,(x,y0,v,f) in enumerate(CF)],'screen')
@shot('F05b','f05:until-0.10')
def _(s):   # the whistle falls out
    y=cc(s,'gym_rev',emo='bored',look=(-.1,-.6),z0=1.08,z1=1.14); W0=s.T; k=W0('f05:drops')+.10; g=W0('f05:screaming')-.05; y.do(-1,dur=.01,R=(2,6,30,'pinch',0)); y.hold(-1,'R',WHI); y.do(k-.42,dur=.18,look=(-.5,.1),hpitch=-3,emo='curious'); y.do(k-.08,dur=.10,emo='shock'); y.hold(k,'R',None); y.do(k,dur=.12,R=(14,-2,24,'open',0),L=(14,-2,24,'open',0),lean=-6); y.do(g-.05,dur=.3,sh=10,bulge=1,lean=8,emo='angry',R=(10,-6,24,'fist',0),L=(10,-6,24,'fist',0)); y.tremble(g,s.dur+1,1.6); mq(y); src=bpx(y,'wrR',(0,8,4))
    def f(c,t):
        if t<k: return
        x,yy,p=src(k-.02); u=t-k; c.save(); c.translate(x-40*u,yy-120*u+.5*2300*u*u); c.rotate(420*u); c.scale(p/100*1.3,p/100*1.3); whist(c,1.3); c.restore()
    s.prop(f,'mid'); s.sfx(k+.5,'clink',5); s.sfx(.1,'crowd_cheer',-10); s.sfx(g,'steamhiss',-6); steam(s,bpx(y,'head',(-24,4,0)),g,-1,v=1.6); steam(s,bpx(y,'head',(24,4,0)),g,1,v=1.6,seed=2)
@shot('F06','f06-0.12')
def _(s):   # hey!
    s.plate('gym_court',blur=2.2); W0=s.T; D=s.dur; crowd(s,lambda x,y,ph:-1,'back',hop=.0); y=s.actor('coach',px=(960,1500),ppm=760,yaw=0,emo='angry',look='cam',speaker='COACH'); b=W0('f06:What')-.06; y.do(-1,dur=.01,pose='wide',lean=5); y.do(.05,dur=.12,R=(24,18,20,'open',0),L=(24,18,20,'open',0),lean=11); y.do(b,dur=.16,R=(28,2,22,'open',0),L=(28,2,22,'open',0),hroll=6); y.do(b+.35,dur=.2,hroll=-6); s.sfx(.05,'whoosh_fast',2); s.shake(.08,14,.25); s.shake(b,10,.2); s.cam(0,.5,.42,1.0); s.cam(.05,.5,.42,1.16,dur=.14,ease='out'); s.cam(b,.5,.42,1.24,dur=D)
@shot('F06b','f06:said-0.18')
def _(s):   # one class at a time
    s.plate('gym_court'); s.cx0=0; W0=s.T; D=s.dur; o=W0('f06:one')-.08; crowd(s,lambda x,y,ph:-1,'back',hop=.8,ymin=2.3,dy=.6); y=you(s,(-1.35,1.95,0),yaw=28,emo='smug',look=(.7,0),order=6,bndl=1.,pose='crossed'); v=s.actor('viewer',(-2.0,2.15,0),yaw=30,emo='laugh',look=(.6,0),order=5); v.do(-1,dur=.01,pose='cheer'); c_=coach(s,(.35,1.75,0),yaw=-14,emo='angry',look='cam',order=7); c_.do(.02,dur=.16,R=(12,-6,28,'fist',0),L=(12,-6,28,'fist',0),lean=8); c_.do(o,dur=.12,ease='back',R=(22,20,18,'point',0),lean=11); c_.wob(o,D,'bob',1.4,3.2); mq(y); mq(v); s.shake(o,12,.25); s.sfx(o,'pop',3); s.sfx(0,'crowd_cheer',-10); s.sfx(D-.35,'timewarp',-6); cm(s,0,-.2,2.3,.78,1.45); cm(s,.02,-.2,2.2,.82,1.62,dur=D,ease='lin')
