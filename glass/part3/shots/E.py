import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
LK=lambda c:thumbi(c,2.3); BL=lambda c,r=0.:belli(c,2.3,ring=r)
@shot('E01','e01-0.10')
def _(s):   # crash zoom on the only one left
    s.plate('gym_court'); W0=s.T; D=s.dur; y=tyl(s,(0,6.3,0),yaw=0,emo='dry',look='cam'); n=W0('e01:Nobody')-.1; w=W0('e01:you')-.08; y.do(.0,dur=.10,emo='shock',lean=-5,crouch=.03); y.do(.5,dur=.3,lean=0,crouch=0); y.do(n,dur=.3,look=(-.9,0),emo='nervous'); y.do(n+.45,dur=.3,look=(.9,0)); y.do(w,dur=.2,look='cam',emo='sad'); y.do(w+.1,dur=.3,pose='shrug')
    def rb(c_,t):
        u=(t-.7)/1.8
        if 0<u<1.2: X=-3.0+u*5.4; q=pk(s,X,5.0,.11); c_.drawOval(sk.Rect.MakeLTRB(q[0]-q[2]*.13,q[1]+q[2]*.09,q[0]+q[2]*.13,q[1]+q[2]*.13),fill(INK,.3)); c_.save(); c_.translate(q[0],q[1]); dball(c_,q[2]*.115,u*1700,'ffc23d'); c_.restore()
    s.prop(rb,'front'); s.sfx(0,'record_scratch',2); s.sfx(0,'whoosh_fast',2); s.sfx(.8,'wind_soft',0); s.sfx(w,'crowd_gasp',-14); s.shake(.12,20,.3); ap(s,0,0,5.0,.6,1.0); ap(s,.02,0,6.2,.92,2.9,dur=.16,ease='out'); ap(s,.6,0,6.2,.92,3.3,dur=D)
@shot('E02','e02-0.22')
def _(s):   # fine.
    y=cu(s,'gym_bl','tum',x=960,y=1600,ppm=880,blur=4,z0=1.16,z1=1.26,cy=.42,yaw=0,emo='sad',gl=1,look=(0,-.6)); y.do(-1,dur=.01,slump=.8,hpitch=10); y.do(.16,dur=.25,emo='dry',look=(0,0),hpitch=0,slump=0); y.do(.62,dur=.18,emo='determined',hpitch=5,browd=16); y.do(.62,dur=.2,R=(12,2,30,'fist',0),L=(10,-1,32,'open',0)); y.do(.85,dur=.12,ease='out',R=(-1,-1,33,'fist',0),L=(1,-3,31,'open',0)); s.sfx(.95,'thump',4); s.sfx(.6,'crack1',-8); s.prop(lambda c,t:PR.burst(c,*bpx(y,'chest',(0,-3,34))(t)[:2],t-.95,r=260,n=14,col='ffffff'),'mid'); s.shake(.95,8,.2)
@shot('E03','e03-0.12')
def _(s):   # ball down, finger out: our own
    s.plate('gym_blw'); W0=s.T; D=s.dur; h=W0('e03:team')-.02; o=W0('e03:own')-.1; y=tyl(s,(-.35,5.6,0),yaw=0,emo='angry',look='cam'); y.do(-1,dur=.01,R=(10,-6,30,'grip',0),L=(10,-6,30,'grip',0)); 
    y.do(h-.22,dur=.16,R=(14,30,8,'grip',0),L=(14,30,8,'grip',0),lean=-6); y.do(h-.06,dur=.10,ease='grav',R=(6,-16,30,'open',0),L=(6,-16,30,'open',0),lean=12); y.do(h+.3,dur=.3,pose='hips',lean=0,emo='smug'); y.do(o-.5,dur=.2,R=(14,10,10,'fist',0)); y.do(o-.02,dur=.14,ease='back',R=(6,4,42,'point',0),lean=8,emo='grin'); 
    def b(c,t):
        if t<h-.04: a=bpx(y,'wrR',(0,8,2))(t); b_=bpx(y,'wrL',(0,8,2))(t); x,yy,p=(a[0]+b_[0])/2,(a[1]+b_[1])/2,a[2]
        else:
            u=t-h; z=.12+ (lerp(.7,0,clamp((t-h+.04)/.07)) if u<.03 else max(0,8.2*(u-.03)-4.9*(u-.03)**2)); x,yy,p=pk(s,-.35,5.2,z)
        c.save(); c.translate(x,yy); q=1-.35*max(0,1-abs(t-h-.03)/.05); c.scale(1/q,q); dball(c,p*.125,t*200); c.restore()
    s.prop(b,'front'); s.prop(lambda c,t:dust(c,*pk(s,-.35,5.2,.02)[:2],t-h-.03,140,16),'front'); s.prop(lambda c,t:rays(s,*pk(s,-.35,5.6,1.0)[:2],t,'fff3c0',.40*smooth((t-o)/.12),18)(c,t),'back'); s.sfx(h,'thump',8); s.sfx(h+.05,'whoosh_fast',-2); s.sfx(o,'whoosh_fast',2); s.shake(h+.02,22,.3); ap(s,0,-.35,5.6,1.0,2.05); ap(s,o-.1,-.35,5.6,1.12,2.9,dur=.2,ease='out')
@shot('E04','e04-0.12')
def _(s):   # two fat buttons
    s.plate('gym_court',blur=5); W0=s.T; D=s.dur; a=W0('e04:LIKE')-.02; b=W0('e04:SUBSCRIBES')+.08; L=Light((-.42,-.86),shade=(.93,.92,.985),rim=(1,1,1))
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('2b3fa8',.35)),'back'); s.prop(lambda c,t:rays(s,PW/2,PH*.52,t,'ffffff',.16,20)(c,t),'back')
    pr=lambda t,k:smooth((t-k+.09)/.07)*(1-.55*smooth((t-k-.10)/.16)); ink=lambda t,k:clamp((t-k)/.05)
    def f(c,t):
        for x,k,c1,c2,ic,e in((600,a,'5b6bd8','2f8bff',LK,.10),(1320,b,'c9364a','ff3b4e',lambda c_:BL(c_,18*math.sin((t-b)*26)*math.exp(-3*max(0,t-b))*(t>b)),.22)):
            i=back(clamp((t-e)/.35),1.6)
            if i<=0: continue
            c.save(); c.translate(x,600+ (1-i)*700); g=1+.05*math.sin(max(0,t-k)*18)*math.exp(-4*max(0,t-k)); c.scale(g,g); bigbtn(c,0,0,560,420,mix(c1,c2,ink(t,k)),pr(t,k),ic); c.restore()
            PR.burst(c,x,560,t-k,r=430,n=22,col='ffe27a')
            rr=random.Random(int(x))
            for j in range(26):
                u=t-k
                if 0<u<1.8: vx,vy=rr.uniform(-620,620),rr.uniform(-1250,-500); c.save(); c.translate(x+vx*u,560+vy*u+1100*u*u); c.rotate(rr.uniform(-700,700)*u); c.drawRect(sk.Rect.MakeXYWH(-13,-7,26,14),fill(('ff6f91','ffd23f','5fd0a0','4f9fe0','ffffff')[j%5])); c.restore()
    s.prop(f,'screen')
    def hd(c,t):
        T_=[(0,1500,1500),(a-.42,760,900),(a-.10,690,560),(a,660,640),(a+.12,700,560),(b-.12,1400,560),(b,1370,640),(b+.14,1410,560),(b+.6,1500,1500)]; x=y=0
        for (t0,x0,y0),(t1,x1,y1) in zip(T_,T_[1:]):
            if t0<=t<=t1: u=smooth((t-t0)/(t1-t0)); x,y=lerp(x0,x1,u),lerp(y0,y1,u); break
        else: return
        bighand(c,L,x+70,y+70,10.5,238,'point',side='R',sleeve='ffc23d')
    s.prop(hd,'screen')
    s.sfx(a,'pop',5); s.sfx(a,'coin_ding',-4); s.sfx(b,'pop',5); s.sfx(b,'bell',-14); s.sfx(.1,'whoosh_soft',0); s.sfx(.25,'whoosh_soft',0); s.cam(0,.5,.5,1.0); s.cam(.1,.5,.5,1.06,dur=D)
import copy
BIB=copy.copy(Actor('viewer').look); BIB.pin='ff8a3c'; BIB.hband='ff8a3c'
@shot('E04b','e04:officially-0.12')
def _(s):   # welcome to the squad
    y=cu(s,'gym_bl','viewer',x=960,y=1600,ppm=860,blur=4,z0=1.12,z1=1.22,cy=.43,yaw=0,emo='wow',look=(0,0),cast=BIB); W0=s.T; q=W0('e04:squad')-.06; y.do(-1,dur=.01,scale_=0) if 0 else None; y.do(.0,dur=.14,crouch=.0); y.jump(.02,.10,.35); y.do(.3,dur=.25,emo='grin',R=(6,4,26,'fist',0)); y.do(q-.25,dur=.2,R=(10,18,22,'open',0)); y.do(q,dur=.12,ease='out',R=(-4,-6,22,'flat',0),emo='proud',hpitch=-5); y.do(q+.35,dur=.25,emo='laugh',hpitch=0,R=(14,22,24,'thumb',0))
    s.prop(lambda c,t:rays(s,960*PW/1920,PH*.45,t,'ffffff',.28,18)(c,t),'back'); s.prop(lambda c,t:PR.burst(c,*bpx(y,'chest',(0,-6,20))(t)[:2],t-q,r=380,n=18,col='ffe27a'),'mid'); s.prop(lambda c,t:[c.drawCircle(960+math.cos(a*.7)*(200+900*t),620+math.sin(a*.7)*(160+640*t),190*max(0,1-t*2.6),fill('ffffff')) for a in range(9)] if t<.4 else None,'screen')
    rr=random.Random(5); CF=[(rr.uniform(60,1860),rr.uniform(-500,-20),rr.uniform(330,620),rr.random()*9) for _ in range(60)]
    s.prop(lambda c,t:[(c.save(),c.translate(x+40*math.sin(t*4+f),y0+v*t*1.6),c.rotate(t*300+f*80),c.drawRect(sk.Rect.MakeXYWH(-12,-7,24,14),fill(('ff6f91','ffd23f','5fd0a0','4f9fe0','ffffff')[i%5])),c.restore()) for i,(x,y0,v,f) in enumerate(CF)],'screen'); s.sfx(0,'pop',3); s.sfx(q,'thump',2); s.sfx(q,'coin_ding',-6); s.sfx(.05,'crowd_cheer',-9)
@shot('E05','e05-0.10')
def _(s):   # one teammate
    s.plate('gym_court'); W0=s.T; D=s.dur; o=W0('e05:ONE')-.1; st=W0('e05:stepping'); y=tyl(s,(-.55,2.6,0),yaw=20,emo='curious',look=(.8,0)); v=s.actor('viewer',(3.0,2.2,0),yaw=-80,emo='happy',look=(-.6,.1)); v.do(-1,dur=.01,hyaw=38); v.walk(-.1,st+.75,(.55,2.5,0),turn=-34); v.do(st+.8,dur=.2,hyaw=0,pose='thumb' if 'thumb' in POSE else 'upR',look='cam',emo='grin'); y.do(o,dur=.2,emo='wow',lean=-3); y.do(st+.2,dur=.3,look='cam',emo='grin',lean=0); y.do(st+.8,dur=.25,yaw=8,pose='hips')
    s.prop(lambda c,t:(lambda q:c.drawPath(poly([(q[0]-60,-60),(q[0]+60,-60),*[(q[0]+q[2]*.62*math.cos(a*math.pi/12),q[1]+q[2]*.16*math.sin(a*math.pi/12)) for a in range(13)]]),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Color=sk.Color(255,240,190,int(46*smooth(t/.3))))))(pk(s,*v.pos.at(t))),'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('1c1a5a',.22*smooth(t/.3))),'back')
    s.sfx(0,'footsteps_walk',0); s.sfx(o,'magic_shimmer',-8); s.sfx(st+.75,'pop',2); ap(s,0,.8,2.6,.75,1.25); ap(s,.1,.10,2.6,.76,1.75,dur=st+.9)
CR=random.Random(9); CROWD=[]
for r_ in range(9):
    n_=10+r_
    for i_ in range(n_): CROWD.append((((i_-(n_-1)/2)*.50+(.25 if r_%2 else 0)+CR.uniform(-.05,.05)),1.9+r_*.52+CR.uniform(-.06,.06),CR.randrange(1,60),CR.choice(('cheer','cheer','up','wave','rest','upR')),CR.choice(('happy','laugh','grin','wow')),CR.uniform(-22,22),CR.random()))
CROWD=[q for q in CROWD if not(abs(q[0])<.62 and q[1]<2.75)]
def crowd(s,when_,layer='mid',front=False,hop=1.):
    L_=sorted(CROWD,key=lambda q:-q[1])
    def f(c,t):
        for x,y,sd,ps,em,yw,ph in L_:
            if (y<1.80)!=front: continue
            k=when_(x,y,ph)
            if t<k: continue
            u=clamp((t-k)/.28); X,Y,p=pk(s,x,y,0); h=.10*abs(math.sin((t*2.1+ph)*math.pi))*hop; h=h+(1-u)*.9*(1-u); c.save(); c.translate(X,Y); g=back(u,1.7); c.scale(max(.05,g),max(.05,g)); c.translate(-X,-Y); person(c,X,Y,p,sd,ps,em,round(yw/11)*11,h); c.restore()
    s.prop(f,layer)
@shot('E06','e06-0.10')
def _(s):   # two, ten, a hundred
    s.plate('gym_court'); W0=s.T; D=s.dur; two=.08; ten=W0('e06:TEN')-.08; hu=W0('e06:HUNDRED')-.12; y=tyl(s,(-.26,1.95,0),yaw=8,emo='grin',look='cam'); v=s.actor('viewer',(.30,1.98,0),yaw=-8,emo='laugh',look='cam'); v.do(-1,dur=.01,pose='cheer'); y.do(-1,dur=.01,pose='hips'); v.wob(0,D,'lift',.03,2.2); y.do(two,dur=.15,emo='wow'); y.do(hu+.3,dur=.2,pose='rest',crouch=0,sh=6,emo='shock',look=(-.9,.2)); y.do(hu+1.0,dur=.2,look=(.9,.2)); y.do(hu+1.7,dur=.3,look='cam',emo='grin'); y.wob(hu+.8,D,'sway',1.6,2.2)
    near=sorted(CROWD,key=lambda q:math.hypot(q[0]-.02,(q[1]-2.1)*1.1)); T2={(near[0][0],near[0][1])}; T10={(q[0],q[1]) for q in near[1:8]}
    w=lambda x,yy,ph:two if (x,yy) in T2 else ten+ph*.22 if (x,yy) in T10 else hu+min(1.5,.05+math.hypot(x,yy-2.)*.26+ph*.18)
    crowd(s,w,'back'); crowd(s,w,'front',front=True); s.sfx(two,'pop',4); s.sfx(ten,'pop',4); [s.sfx(ten+.06*i,'pop',-3) for i in range(5)]; [s.sfx(hu+.10*i,'pop',-4) for i in range(12)]; s.sfx(hu,'crowd_cheer',2); s.sfx(hu+.1,'kidsrun',0); s.shake(hu+.2,9,1.6); ap(s,0,0,1.95,.85,2.0); ap(s,ten-.05,0,2.1,.8,1.6,dur=.3); ap(s,hu,0,3.2,.5,1.02,dur=.9); ap(s,hu+1.2,0,2.4,.75,1.42,dur=D)
@shot('E07','e07-0.10')
def _(s):   # the clipboard
    y=cu(s,'gym_rev','coach',x=1080,y=1560,ppm=820,blur=3.5,z0=1.08,z1=1.14,cy=.44,yaw=-16,emo='bored',look=(-.1,-.8),speaker='COACH'); W0=s.T; k=W0('e07:drops')+.05; g=W0('e07:screaming')-.05; y.quiet('e07'); y.do(-1,dur=.01,L=(-2,-16,28,'grip',0),R=(4,-12,28,'pinch',0),hpitch=8); y.hold(-1,'L',clipb(1.05,-6)); y.wob(0,k-.5,'hroll',1.4,1.2); y.do(k-.42,dur=.18,look=(-.5,.1),hpitch=-3,emo='curious'); y.do(k-.08,dur=.10,emo='shock',eyeo=1.3 if 'eyeo' in FACE else 0) if 'eyeo' in FACE else y.do(k-.08,dur=.10,emo='shock'); y.hold(k,'L',None); y.do(k,dur=.12,L=(6,-12,28,'open',0),R=(14,-8,24,'open',0),lean=-6); y.do(g-.1,dur=.35,sh=10,bulge=1,lean=8,emo='angry',R=(10,-6,24,'fist',0),L=(10,-6,24,'fist',0)); y.tremble(g,s.dur+1,1.6); 
    src=bpx(y,'wrL',(0,0,10))
    def f(c,t):
        if t<k: return
        x,yy,p=src(k-.02); u=t-k; c.save(); c.translate(x-40*u,yy+.5*2300*u*u*.9); c.rotate(160*u); c.scale(p/100*1.1,p/100*1.1); clipb(1.05)(c); c.restore()
    s.prop(f,'mid'); s.sfx(k+.52,'splat',-4); s.sfx(k+.5,'thud_glass',2); s.sfx(k-.1,'crowd_cheer',-12); s.sfx(g,'steamhiss',-6); steam(s,bpx(y,'head',(-24,4,0)),g,-1,v=1.6); steam(s,bpx(y,'head',(24,4,0)),g,1,v=1.6,seed=2)
@shot('E08','e08-0.12')
def _(s):   # six
    s.plate('gym_court',blur=2.2); W0=s.T; D=s.dur; crowd(s,lambda x,y,ph:-1,'back',hop=.0); crowd(s,lambda x,y,ph:-1,'back',front=True,hop=.0); y=s.actor('coach',px=(960,1500),ppm=760,yaw=0,emo='yell',look='cam',speaker='COACH'); y.do(-1,dur=.01,pose='wide',lean=5); a=W0('e08:WHAT')-.06; b=W0('e08:I')-.06; x6=W0('e08:SIX')-.08; tm=W0('e08:TEAM')-.05; y.do(.02,dur=.12,R=(24,18,20,'open',0),L=(24,18,20,'open',0),lean=9,emo='yell'); y.do(a,dur=.16,R=(28,2,22,'open',0),L=(28,2,22,'open',0),hroll=6); y.do(W0('e08:THIS'),dur=.14,hroll=-6,R=(30,14,18,'open',0),L=(30,14,18,'open',0)); y.do(b,dur=.2,hroll=0,emo='angry',R=(10,-6,28,'fist',0),L=(10,-6,28,'fist',0)); y.do(x6,dur=.10,ease='back',R=(17,16,26,'open',0),L=(17,16,26,'point',0),lean=11,emo='yell'); y.wob(x6,D,'bob',1.4,3.2); y.do(tm+.55,dur=.3,emo='tired',lean=2)
    s.prop(lambda c,t:speed(s,0,0),'screen') if 0 else None; [s.shake(q,15,.25) for q in(.05,a,W0('e08:THIS'),x6,tm)]; s.sfx(0,'whoosh_fast',0); s.sfx(D-.45,'dong_low',-10); s.cam(0,.5,.42,1.0); s.cam(0,.5,.42,1.14,dur=.16,ease='out'); s.cam(b,.5,.42,1.06,dur=.2); s.cam(x6,.5,.40,1.24,dur=.14,ease='out'); s.cam(tm+.1,.5,.42,1.30,dur=1.2)
