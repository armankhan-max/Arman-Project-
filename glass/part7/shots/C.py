import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
TC,AC=(4.35,1.35,0),(5.25,1.75,0)
@shot('C01','c01-0.10')
def _(s):   # LOOK OUT
    s.plate('court_mid',fg=False); s.cx0=1; W0=s.T; D=s.dur; m=s.actor('maya',(.6,1.6,0),yaw=30,emo='scared',look=(.8,0),order=4,lean=8); m.do(-1,dur=.01,R=(4,-12,28,'grip',0),L=(20,-6,20,'open',0)); m.hold(-1,'R',teaprop(1.)); k=W0('c01:BEHIND')-.1; m.do(.05,dur=.2,lean=14,emo='shock',L=(-14,18,26,'open',0)); m.do(k,dur=.18,L=(34,6,24,'point',0),lean=17); m.jump(.05,.10,.3); c_=chh(s,(-1.1,2.6,0),yaw=30,emo='scared',look=(.7,0),order=1,pose='hidemouth',mopen=0); n=s.actor('sienna',(2.7,2.7,0),yaw=30,emo='shock',look=(.7,0),order=1,pose='clasp',mopen=0); speed(s,.4,.45,0,D,a=.35); s.sfx(0,'whoosh_fast',0); s.shake(.08,6,.3); ap(s,0,.7,1.6,1.25,1.9); ap(s,.03,.75,1.6,1.3,2.35,dur=.35)
def stickhold(s,a,ang,on=lambda t:True,layer='mid',off=(-2,4,28),t0=-1):
    """both hands of a on the grip; ang(t) = screen angle of the shaft"""
    g=lambda t:bpx(a,'chest',off)(t); stk(s,a,g,ang,layer,on=on)
    for h,d in(('R',-6),('L',10)): a.touch(t0,h,lambda t,d=d:(lambda b,r:('px',b[1]+math.cos(r)*d*b2(a,s,t),b[2]+math.sin(r)*d*b2(a,s,t),b[3]))(a.bone('chest',t,off),math.radians(ang(t))),.01 if t0<0 else .2,'grip')
def b2(a,s,t): return s.ppm(*a.pos.at(t))/100*a.look.h*a.scale
@shot('C02','c02-0.08')
def _(s):   # behind you
    s.plate('gy_r'); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; g=W0('c03:swings')-.45; y=tq(s,TC,yaw=-30,hyaw=8,look=(-.4,.1),order=5); a=jj(s,'j1',(7.6,2.1,0),yaw=-30,emo='hurt',look=(-.5,-.2),order=3); mq(a); a.do(-1,dur=.01,crouch=.7,lean=30); a.do(.05,dur=.45,ease='back',crouch=.05,lean=6,emo='angry',look=(-.5,.4)); a.walk(.45,1.2,(7.25,2.45,0)); a.do(1.15,dur=.25,yaw=-10); a.touch(1.2,'R',(6.95,3.0,1.02),.3,'grip'); k=1.6; on=lambda t:t>k; an=lambda t:-60 
    a.do(k,dur=.3,yaw=-50,emo='yell'); mq(a,k+.02,1); a.touch(k,'R',None,.2); a.do(k,dur=.3,R=(10,22,16,'grip',0),L=(-4,20,20,'grip',0)); stk(s,a,lambda t:bpx(a,'wrR',(0,3,6))(t),lambda t:-62+8*math.sin(t*5),on=on); a.walk(k+.3,D+.3,(5.75,1.75,0),run=True); a.do(k+.32,dur=.1,R=(6,26,12,'grip',0),L=(-8,24,16,'grip',0))
    s.sfx(.05,'crinkle2',-8); s.sfx(k,'clink',0); s.sfx(k+.05,'whoosh_soft',0); s.sfx(k+.35,'footsteps_run',4); s.prop(lambda c,t:PR.sparkle(c,*(lambda b:(b[0]+30,b[1]-90))(bpx(a,'wrR',(0,0,0))(t)),80*math.sin(math.pi*clamp((t-k-.05)/.5)),1,'ffffff'),'mid'); ap(s,0,6.6,2.0,1.10,1.55); ap(s,.03,6.3,2.0,1.12,1.75,dur=1.4); ap(s,k+.2,5.4,1.8,1.2,1.62,dur=.8)
def grab(s,a,y,shaft=(150,8),t0=-1,tl=1e9,drop=lambda t:0.):
    """Tum's left hand on the shaft, both of a's hands on the grip: shaft from a's chest to Tum's fist; returns fns"""
    F=lambda t:y.bone('shL',t,(12,10,30)); return F
@shot('C03','c03:from-0.06')
def _(s):   # the swing
    s.plate('gy_r'); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; y=tq(s,TC,yaw=-30,hyaw=8,look=(-.4,.1),order=5); a=jj(s,'j1',AC,yaw=-46,emo='yell',look=(-.7,-.1),order=4,lean=4); mq(a,-1,1); w=lambda t:lerp(-20,-62,smooth(t/.8))-120*smooth((t-1.5)/max(.3,D-1.5))*.55; a.do(-1,dur=.01,twist=26); a.do(D-.6,dur=.5,ease='in',twist=-14,lean=16); a.do(.05,dur=.8,lean=-6,lift=.0); off=(8,26,14); stickhold(s,a,w,off=off); s.sfx(.1,'heartbeat',2); s.sfx(.8,'heartbeat',2); s.sfx(D-.45,'whoosh_fast',4); s.sfx(.05,'timewarp',-6); tint(s,'6a7ae0',.12); y.do(1.1,dur=.3,look=(.8,.2)); ap(s,0,5.1,1.6,1.35,1.75); ap(s,.03,4.85,1.5,1.35,2.05,dur=D)
FIST=(12,9,24)
def lockst(s,y,a,layer='mid',t1=1e9,t0=-1):
    """stick caught in Tum's left hand: runs from a's grip hands through Tum's fist"""
    A=lambda t:bpx(a,'chest',(-2,2,26))(t); B=lambda t:bpx(y,'wrL',(0,2,5))(t)
    def f(c,t):
        if not t0<=t<t1: return
        p,q=A(t),B(t); k=p[2]/100*a.look.h; d=np.array([q[0]-p[0],q[1]-p[1]]); n=np.linalg.norm(d)+1e-6; d/=n; hst(c,(p[0]-d[0]*14*k,p[1]-d[1]*14*k),(q[0]+d[0]*15*k,q[1]+d[1]*15*k),k)
    s.prop(f,layer)
    for h,e in(('R',-7),('L',9)): a.touch(t0,h,lambda t,e=e:(lambda p,q:(lambda d,k:('px',p[0]+d[0]*e*k,p[1]+d[1]*e*k,26))(np.array([q[0]-p[0],q[1]-p[1]])/(math.hypot(q[0]-p[0],q[1]-p[1])+1e-6),p[2]/100*a.look.h))(A(t),B(t)),.01 if t0<0 else .15,'grip')
def fistfront(s,y):
    """Tum's catching fist redrawn over the shaft"""
    def f(c,t):
        x,yy,p=bpx(y,'wrL',(0,3,5))(t); k=p/100; r=sk.Rect.MakeLTRB(x-7.6*k,yy-6.6*k,x+7.6*k,yy+6.6*k); c.save(); c.drawRoundRect(r,5.5*k,5.5*k,stroke(INK,2.6*k)); c.drawRoundRect(r,5.5*k,5.5*k,fill('fdfcff')); [c.drawPath(poly([(x-3.6*k+i*3.6*k,yy-6*k),(x-3.6*k+i*3.6*k,yy-.6*k)],False),stroke(INK,1.0*k)) for i in range(3)]; c.restore()
    s.prop(f,'top')
def pairc(s,emo='shock',lk=(-.7,0),yy=-14,**k):
    y=tq(s,TC,yaw=yy,hyaw=k.pop('hy',30),look=(.7,.1),order=5); y.do(-1,dur=.01,L=(37,2,24,'fist',0)); a=jj(s,'j1',AC,yaw=-46,emo=emo,look=lk,order=4,**k); mq(a); lockst(s,y,a); fistfront(s,y); return y,a
@shot('C04','c04-0.12')
def _(s):   # the left hand
    s.plate('gy_r'); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; g=W0('c04:catches')-.02; u=W0('c04:snaps')-.05; y=tq(s,TC,yaw=-30,hyaw=8,look=(-.3,.1),order=5); a=jj(s,'j1',AC,yaw=-46,emo='yell',look=(-.7,-.1),order=4,lean=10); mq(a,-1,1); w=lambda t:lerp(-105,-152,clamp(t/g)**2.2); off=(8,26,14)
    A=lambda t:bpx(a,'chest',off)(t)
    def pre(c,t):
        if t<g: q=A(t); k=q[2]/100*a.look.h; r=math.radians(w(t)); hst(c,(q[0]-math.cos(r)*12*k,q[1]-math.sin(r)*12*k),(q[0]+math.cos(r)*STL*k,q[1]+math.sin(r)*STL*k),k)
    s.prop(pre,'mid')
    for h,d in(('R',-6),('L',10)): a.touch(-1,h,lambda t,d=d:(lambda b,r,z:('px',b[1]+math.cos(r)*d*z,b[2]+math.sin(r)*d*z,b[3]))(a.bone('chest',t,off),math.radians(w(t)),b2(a,s,t)),.01,'grip')
    y.do(u,dur=.18,ease='back',L=(37,2,24,'fist',0),yaw=-14,hyaw=30,look=(.7,.1)); lockst(s,y,a,t0=g); s.prop(lambda c,t:None,'mid'); a.do(g,dur=.08,lean=4,emo='shock'); mq(a,g+.02); a.wob(g,g+.7,'sway',4,17); a.wob(g,g+.7,'hroll',6,14); y.wob(g,g+.2,'sway',.6,16)
    F=lambda t:bpx(y,'wrL',(0,2,5))(t); s.prop(lambda c,t:PR.burst(c,*F(t)[:2],t-g,r=280,n=14,col='ffe27a') if t>g else None,'top'); fistfront(s,y); y_=y; s.fade(g,g+.12,.45,0,col='ffffff');  s.sfx(max(0,g-.5),'whoosh_fast',4); s.sfx(g,'catch',7); s.sfx(g+.01,'thump',3); s.sfx(g+.05,'clink',-4); s.shake(g,13,.35); ap(s,0,4.85,1.5,1.35,2.05); ap(s,g-.05,4.75,1.5,1.38,2.7,dur=.12); ap(s,g+.5,4.78,1.5,1.36,2.4,dur=.8)
@shot('C04b','c04.end+0.35')
def _(s):   # nobody breathes
    s.plate('gy_cu',blur=9); W0=s.T; D=s.dur; q=W0('c05:DEAD')-.08
    def f(c,t):
        tr=(7 if t<1.4 else 7*math.exp(-3*(t-1.4)))*math.sin(t*46)*(t<q); sh=lambda e:(900+e*math.cos(math.radians(-14)),405+e*math.sin(math.radians(-14)))
        hst(c,(sh(1300)[0],sh(1300)[1]+tr*2),sh(-620),11.5)
        c.save(); c.translate(870,585); bighand(c,CL,0,0,30,-64,'grip',side='L',sleeve='a9b0c4'); c.restore()
        for i,x in enumerate((-62,2,66)): g=limb([(898+x,325),(884+x,400),(902+x,482)],[34,35,30]); c.drawPath(g,stroke(INK,15)); c.drawPath(g,fill('fdfcff'))
    s.prop(f,'screen'); s.sfx(0,'metalcreak',-14); [s.sfx(.3+.75*i,'heartbeat',4) for i in range(4)]; s.sfx(q,'dong_low',2); s.sfx(q,'thump',0); s.shake(q,6,.2); hush(s,0,.5,.45,.5); s.cam(0,.5,.5,1.02); s.cam(.05,.48,.5,1.14,dur=q-.1); s.cam(q,.47,.5,1.28,dur=.12,ease='out')
@shot('C05','c06-0.12')
def _(s):   # pulls
    s.plate('gy_r'); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; g=W0('c06:grunting')-.1; y,a=pairc(s,'angry'); a.do(-1,dur=.01,teeth=1); a.do(.05,dur=.35,lean=-20,emo='yell'); mq(a,.06,1); a.do(.05,dur=.3,fRf=16,fLf=-10); a.wob(.4,D+1,'lean',4,2.6); a.wob(.4,D+1,'crouch',.05,2.6); a.do(g,dur=.3,flush=.55,sweat=.8); a.do(g+.2,dur=.3,lean=-28,crouch=.18); y.do(.5,dur=.3,emo='dry'); y.do(g+.5,dur=.3,hroll=6,browd=5); a.wob(g,D+1,'hroll',5,3.3); s.prop(lambda c,t:[dust(c,*pk(s,5.2,1.55,.02)[:2],t-.4-.55*k,54,7,'d8f2c8') for k in range(6) if t>.4+.55*k],'mid'); [s.sfx(.15+.55*i,'shoe_squeak',-6) for i in range(5)]; [s.sfx(.3+.6*i,'sigh_cloth',-2) for i in range(4)]; s.sfx(g,'metalcreak',-10); ap(s,0,4.8,1.5,1.2,2.2); ap(s,.03,4.85,1.5,1.12,1.9,dur=D)
@shot('C06','c07-0.10')
def _(s):   # politely
    s.plate('gy_r',blur=1); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; k=W0('c08')-.1; y,a=pairc(s,'angry',lean=-26,crouch=.16,flush=.55); a.do(-1,dur=.01,teeth=1,mopen=0,fRf=16,fLf=-10); a.wob(0,k+.4,'lean',4,2.6); a.do(k+.5,dur=.3,emo='curious',look=(-.7,.2),lean=-16); mq(a,k+.52); y.do(.1,dur=.3,hroll=8,emo='gentle'); y.do(k+.2,dur=.3,R=(24,-8,20,'open',0)); y.do(k+1.2,dur=.3,pose='rest'); y.do(k+1.2,dur=.01,L=(37,2,24,'fist',0)); s.sfx(.05,'sigh_cloth',-6); s.sfx(D-.35,'coo',-10); ap(s,0,4.75,1.5,1.32,2.5); ap(s,.03,4.62,1.5,1.36,2.85,dur=D)
@shot('C07','c09-0.10')
def _(s):   # no
    s.plate('gy_r',blur=1); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; y,a=pairc(s,'worried',lean=-16,crouch=.12,flush=.4); a.shake(.15,3,24); a.do(.1,dur=.2,emo='scared',lid=.0); mq(a,.12); a.tremble(0,D,.7); s.sfx(.15,'sigh_cloth',-6); s.sfx(.5,'sigh_cloth',-6); ap(s,0,5.05,1.6,1.32,2.7); ap(s,.03,5.1,1.6,1.34,2.95,dur=D)
@shot('C08','c10-0.12')
def _(s):   # one inch
    s.plate('gy_r'); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; l=W0('c10:lift')-.05; k=W0('c10:leave')-.35; y,a=pairc(s,'worried',lean=-6,crouch=.06); y.do(l,dur=.7,ease='smooth',L=(35,20,22,'fist',0)); a.do(l,dur=.35,crouch=0,lean=4); a.do(l+.3,dur=.55,ease='smooth',lift=.20); a.do(l+.4,dur=.3,emo='shock',look=(-.3,-.9)); mq(a,l+.42); a.do(l+.4,dur=.3,fRp=-34,fLp=-30); a.wob(l+.7,D+1,'fRf',20,2.3); a.wob(l+.7,D+1,'fLf',20,2.3,3.1); shad(s,lambda t:(AC[0],AC[1],a.tr['lift'].at(t)),.34); y.do(l+1.,dur=.3,look=(.6,.3)); s.prop(lambda c,t:[chips(c,*pk(s,AC[0],1.6,.05)[:2],t-l-.5,.9,9,('6fbf4a','4f9d3a')) if t>l+.5 else None],'mid'); s.sfx(l,'whoosh_soft',-2); s.sfx(l+.4,'crinkle1',-6); s.sfx(l+.6,'gulp',0); [s.sfx(k+.4*i,'sigh_cloth',-8) for i in range(4)]; ap(s,0,4.8,1.5,1.25,2.1); ap(s,.6,4.85,1.5,1.28,1.85,dur=.7); ap(s,k,5.05,1.6,.40,3.0,dur=.7)
@shot('C09','c11-0.10')
def _(s):   # plucked
    s.plate('gy_r'); layer(s,'ct'); s.cx0=5; W0=s.T; D=s.dur; q=W0('c11:pluck')+.12; y=tq(s,TC,yaw=-14,hyaw=30,look=(.6,.2),order=5); y.do(-1,dur=.01,L=(35,20,22,'fist',0)); a=jj(s,'j1',AC,yaw=-46,emo='shock',look=(-.6,.0),order=4,lift=.20,fRp=-34,fLp=-30,lean=4); mq(a); A=lambda t:bpx(a,'chest',(-2,2,26))(t); lockst(s,y,a,t1=q)
    def st_(c,t):
        if t<q: return
        b=bpx(y,'wrL',(0,2,5))(t); k=b[2]/100; r=math.radians(lerp(164,250,smooth((t-q)/.45))); hst(c,(b[0]-math.cos(r)*40*k,b[1]-math.sin(r)*40*k),(b[0]+math.cos(r)*54*k,b[1]+math.sin(r)*54*k),k)
    s.prop(st_,'mid'); fistfront(s,y); [a.touch(q,h,None,.2) for h in'RL']; a.do(q,dur=.16,ease='in',lift=0,crouch=.2,fRp=0,fLp=0); a.do(q+.2,dur=.3,crouch=0); a.do(q+.1,dur=.3,R=(4,0,26,'open',0),L=(6,-2,26,'open',0)); a.do(q+.5,dur=.3,look=(0,-.8),emo='curious'); mq(a,q+.52); y.do(q,dur=.4,ease='back',L=(24,30,18,'fist',0)); a.do(q+1.3,dur=.3,look=(-.6,.4),emo='worried'); s.sfx(q,'pop',2); s.sfx(q+.02,'whoosh_soft',2); s.sfx(q+.15,'thump',-4); ap(s,0,4.85,1.5,1.3,2.0); ap(s,.03,4.8,1.5,1.35,2.35,dur=1.6)
CT=(6.62,3.15,.95)
@shot('C10','c12-0.12')
def _(s):   # twenty feet
    s.plate('gy_wide'); s.cx0=0; layer(s,'bf'); W0=s.T; D=s.dur; g=W0('c12:toss')+.1; l=W0('c12:cart')-.05; ctj=lambda t:3*math.sin((t-l)*22)*math.exp(-4*max(0,t-l)) if t>l else 0; 
    y=tq(s,(-.2,1.2,0),yaw=30,hyaw=4,look=(.6,.3),order=5); y.do(-1,dur=.01,L=(24,24,18,'fist',0)); y.do(g-.4,dur=.35,ease='smooth',L=(22,4,-4,'fist',0),twist=-14); y.do(g-.02,dur=.16,ease='in',L=(20,34,26,'open',0),twist=12); y.do(g+.5,dur=.3,look=(.8,.4)); y.do(g+.7,dur=.4,pose='rest',twist=0); a=jj(s,'j1',(.75,1.6,0),yaw=30,emo='shock',look=(.4,.8),order=4); mq(a); a.do(g+.1,dur=l-g,look=(.9,.5),hyaw=16); 
    P0=lambda:bpx(y,'wrL',(0,2,5))(g); 
    def st_(c,t):
        if t<g: b=bpx(y,'wrL',(0,2,5))(t); k=b[2]/100; r=math.radians(lerp(250,300,smooth((t-g+.4)/.4))); hst(c,(b[0]-math.cos(r)*40*k,b[1]-math.sin(r)*40*k),(b[0]+math.cos(r)*54*k,b[1]+math.sin(r)*54*k),k); return
        u=clamp((t-g)/(l-g)); p0=P0(); p1=pk(s,*CT); x,yy=lerp(p0[0],p1[0],u),lerp(p0[1],p1[1],u)-1560*u*(1-u); k=lerp(p0[2],p1[2],u)/100; r=math.radians(300+750*u); L=46*k
        if u<1: [c.drawPath(spline([(lerp(p0[0],p1[0],v),lerp(p0[1],p1[1],v)-1560*v*(1-v)) for v in np.linspace(max(0,u-.16),u,6)],False),stroke('ffffff',10*k/3,.5))]
        else: r=math.radians(80+3*math.sin((t-l)*30)*math.exp(-6*(t-l))); yy-=6*k
        hst(c,(x-math.cos(r)*L,yy-math.sin(r)*L),(x+math.cos(r)*L,yy+math.sin(r)*L),k)
    s.prop(st_,'mid'); 
    try: layer(s,'ct',lambda t:(0,0,ctj(t),6.6,3.0,0),where='top')
    except Exception: pass
    s.prop(lambda c,t:PR.burst(c,*pk(s,*CT)[:2],t-l,r=190,n=12,col='ffe27a') if t>l else None,'top'); s.sfx(g,'whoosh_fast',4); [s.sfx(g+.25+.28*i,'whoosh_soft',-4) for i in range(int((l-g-.3)/.28))]; s.sfx(l,'clink',5); s.sfx(l+.05,'thump',0); s.sfx(l+.1,'metalcreak',-6); s.shake(l,5,.2); ap(s,0,.1,1.3,1.3,1.9); ap(s,g+.05,3.0,2.0,1.6,1.12,dur=.8); ap(s,l-.5,5.3,2.6,1.3,1.7,dur=.55)
