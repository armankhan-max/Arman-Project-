import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
A0=(2.0,1.0,0)
def leap(s,n,g,y=1.0,**k):
    a=jj(s,n,(2.0+g*3.4,y,0),yaw=-g*62,hyaw=g*22,emo='yell',look=(-g*.5,-.1),order=4 if g<0 else 3,**k); return mq(a,-1,1)
def air(a,t,d=.3): a.do(t,dur=d,ease='out',lean=24,R=(18,16,26,'claw',0),L=(22,10,26,'claw',0),fRf=-34,fRu=60,fLf=30,fLu=60)
@shot('A01','a01-0.0')
def _(s):   # from both sides at once
    s.plate('court_wide',fg=False); tt(s); s.cx0=2; W0=s.T; D=s.dur; j=W0('a01:lunge')-.05; y=s.actor('tum',A0,yaw=0,emo='bored',look=(0,0),gl=1,order=5); y.do(-1,dur=.01,pose='pockets',pkt=1); y.do(W0('a01:left')-.1,dur=.18,look=(-.8,0),hyaw=-14); y.do(W0('a01:right')-.1,dur=.18,look=(.8,0),hyaw=14)
    for n,g in(('j1',-1),('j2',1)):
        a=leap(s,n,g); a.walk(-.3,j+.35,(2.0+g*2.3,1.0,0),run=True); air(a,j+.3); a.do(j+.3,dur=D-j,ease='out',lift=.62,at=(2.0+g*1.25,1.0,0)); s.prop(lambda c,t,g=g:[dust(c,*pk(s,2+g*(3.2-.45*k),1.0,.03)[:2],t-k*.22,64,8,'fff3dc') for k in range(3) if t>k*.22],'mid')
    speed(s,.5,.5,j,D,a=.4,r0=820); s.sfx(0,'footsteps_run',6); s.sfx(j+.25,'whoosh_fast',4); s.sfx(j+.5,'timewarp',-2); ap(s,0,2.0,1,1.25,1.5); ap(s,.03,2.0,1,1.22,2.1,dur=D)
@shot('A02','a02-0.10')
def _(s):   # straight down
    s.plate('court_low',fg=False); s.cx0=2; W0=s.T; D=s.dur; k=W0('a02:drop')-.02; y=s.actor('tum',A0,yaw=0,emo='bored',look=(0,.1),gl=1,order=5); y.do(k-.12,dur=.12,lift=.03); y.do(k,dur=.16,ease='in',crouch=1.0,lean=16,lift=0,emo='determined'); y.do(k,dur=.2,R=(17,-26,14,'open',0),L=(17,-26,14,'open',0)); y.do(k+.5,dur=.3,look=(0,.8),emo='curious')
    for n,g in(('j1',-1),('j2',1)): a=leap(s,n,g,shadow=0); air(a,-1,.01); a.do(-1,dur=.01,lift=.66,at=(2+g*1.30,1.0,0)); a.do(0,dur=D,ease='lin',at=(2+g*.62,1.0,0),lift=.90); shad(s,lambda t,a=a:(*a.pos.at(t)[:2],.7))
    s.prop(lambda c,t:dust(c,*pk(s,2,.9,.02)[:2],t-k-.12,120,14,'fff3dc') if t>k+.12 else None,'mid'); speed(s,.5,.35,0,D,a=.35,r0=760); s.sfx(k,'whoosh_fast',4); s.sfx(k+.14,'thump',0); s.shake(k+.14,7,.2); s.sfx(k+.6,'heartbeat',2); s.sfx(k+1.2,'heartbeat',2); ap(s,0,2,1,1.35,1.30); ap(s,k,2,1,1.12,1.42,dur=.2); ap(s,k+.4,2,1,1.18,1.52,dur=1.5)
def smoosh(s,y0=1.0,h=.90,k=0):
    A=[]
    for n,g in(('j1',-1),('j2',1)): a=leap(s,n,g,y0,shadow=0); air(a,-1,.01); a.do(-1,dur=.01,lift=h,at=(2+g*.60,y0,0)); A.append(a); shad(s,lambda t,a=a:(*a.pos.at(t)[:2],.8))
    return A
@shot('A03','a03-0.10')
def _(s):   # chest to chest
    s.plate('court_low',fg=False); s.cx0=2; W0=s.T; D=s.dur; j=W0('a03:collide')-.02; b=W0('a03:chest-to-chest')+.05; y=s.actor('tum',A0,yaw=0,emo='curious',look=(0,.9),gl=1,order=5,crouch=1.0,lean=16); y.do(-1,dur=.01,R=(17,-26,14,'open',0),L=(17,-26,14,'open',0)); A=smoosh(s); P0=lambda:pk(s,2,1,1.95)[:2]
    for a,g in zip(A,(-1,1)):
        a.do(0,dur=j,ease='lin',at=(2+g*.42,1,0)); a.do(j-.02,dur=.08,ease='out',at=(2+g*.21,1,0),lean=4,twist=g*10,emo='shock'); mq(a,j-.02); a.do(j,dur=.14,R=(30,22,-6,'open',0),L=(30,22,-6,'open',0),fRf=30,fLf=34,fRu=34,fLu=30); a.do(j,dur=.10,hroll=g*20,squash=.10); a.do(j+.2,dur=.5,squash=.03,hroll=g*12); a.do(j+.05,dur=.05,lid=.0); a.do(j+.9,dur=.3,look=(-g*.9,.1),emo='worried'); a.do(j+1.7,dur=.3,look=(0,-1),emo='shock'); mq(a,j+1.72); a.wob(j+.1,D+1,'rot',2.2,1.1,0 if g<0 else 3); a.do(j+.15,dur=D,ease='lin',lift=.94)
    s.prop(lambda c,t:PR.burst(c,*P0(),t-j,r=430,n=18,col='ffffff') if t>j else None,'mid'); s.fade(j,j+.16,.65,0,col='ffffff'); s.sfx(0,'whoosh_soft',2); s.sfx(j,'thump',7); s.sfx(j,'catch',3); s.sfx(j+.03,'boing',-4); s.shake(j,16,.35); s.sfx(j+.25,'timewarp',2); [s.sfx(j+.8+.7*i,'heartbeat',3) for i in range(3)]; y.do(b+1.1,dur=.3,look=(0,.1),emo='dry'); s.sfx(b+1.1,'dong_low',-6); leaves(s,6,5,.25)
    ap(s,0,2,1,1.40,1.35); ap(s,j-.03,2,1,1.80,2.15,dur=.12); ap(s,j+.3,2,1,1.55,1.42,dur=1.2); ap(s,b+.9,2,1,1.50,1.56,dur=1.6)
@shot('A03b','a03:and-0.06')
def _(s):   # one heap
    s.plate('court_mid',fg=False); tt(s); s.cx0=1.2; W0=s.T; D=s.dur; g=W0('a03:crash')-.02; X,Y=1.0,2.2; y=tq(s,(-.15,1.0,0),yaw=20,hyaw=8,look=(.8,.5),order=6); y.do(-1,dur=.01,crouch=1.0,lean=16); y.do(g+.25,dur=.45,ease='back',crouch=0,lean=0); y.do(g+.5,dur=.3,look=(.7,-.4),emo='dry')
    a=mq(jj(s,'j1',(X-.35,Y,0),yaw=60,emo='shock',shadow=0,order=2)); b=mq(jj(s,'j2',(X+.5,Y-.05,0),yaw=-50,emo='shock',shadow=0,order=3)); shad(s,lambda t:(X+.1,Y,0),.75)
    tumble(a,-.05,g,lambda u:(X-.30+.0*u,Y,1.75-1.50*u*u),10,86); tumble(b,-.05,g+.06,lambda u:(X+.35-.1*u,Y-.05,1.95-1.45*u*u),-14,-80)
    for q,sg in((a,1),(b,-1)): q.do(-1,dur=.01,R=(30,24,6,'open',0),L=(30,20,6,'open',0),fRf=20,fRu=20,fLf=-16); q.do(g,dur=.1,squash=.14); q.do(g+.1,dur=.3,squash=0); q.do(g+.02,dur=.15,emo='hurt'); q.do(g+.1,dur=.5,R=(24,-10,14,'open',0),L=(30,10,10,'open',0)); q.wob(g+.2,g+1.2,'fRf',18,2.4); mq(q,g+.05)
    dz(s,a,g+.35,46); dz(s,b,g+.45,46); s.prop(lambda c,t:(dust(c,*pk(s,X,Y,.05)[:2],t-g,230,22,'fff3dc'),chips(c,*pk(s,X,Y,.05)[:2],t-g,2.6,18,('f0952c','e2573a','8bc34a'))) if t>g else None,'mid'); s.sfx(0,'slip_whistle',-6); s.sfx(g,'thump',8); s.sfx(g+.06,'thump',4); s.sfx(g+.1,'crinkle2',-4); s.shake(g,15,.35); s.sfx(g+.7,'coo',-6); ap(s,0,.8,2,1.3,1.75); ap(s,.05,.75,2,.85,1.95,dur=g); ap(s,g+.3,.7,2,.75,2.15,dur=2)
@shot('A04','a04-0.12')
def _(s):   # the haymaker
    s.plate('gy_m'); layer(s,'mt'); s.cx0=2.4; shad(s,lambda t:(3.0,3.3,0),1.5,.34); W0=s.T; D=s.dur; j=W0('a04:haymaker')+.05; y=tq(s,(1.75,1.3,0),yaw=-50); a=jj(s,'j3',(-1.4,1.3,0),yaw=66,hyaw=-16,emo='yell',look=(.7,0),order=4); mq(a,-1,1); a.walk(-.4,j-.35,(.72,1.3,0),run=True)
    r=s.T('a04:swings')-.1
    a.do(r,dur=.3,R=(30,14,-14,'fist',0),twist=-30); [a.do(r+.3+.22*i,dur=.22,ease='lin',R=((26,34,0),(20,8,26),(16,-26,4),(30,10,-20))[i%4]+('fist',0)) for i in range(max(1,int((j-r-.5)/.22)))]; a.do(j-.36,dur=.2,yaw=58); a.do(j-.14,dur=.2,ease='in',twist=12,lean=18,R=(4,8,40,'fist',0)); y.do(j-.1,dur=.12,ease='out',crouch=.22,hroll=-8); smearl(s,a,'R',r+.2,j+.2,w=30); s.prop(lambda c,t:swoosh(c,*bpx(y,'head',(0,6,0))(0)[:2],t-j,320,6),'mid')
    s.sfx(0,'footsteps_run',4); [s.sfx(r+.25*i,'whoosh_soft',0) for i in range(4)]; s.sfx(j-.05,'whoosh_fast',6); ap(s,0,1.1,1.3,1.15,1.55); ap(s,.03,1.2,1.3,1.18,1.95,dur=j); ap(s,j,1.3,1.3,1.2,2.2,dur=.4)
@shot('A05','a05-0.12')
def _(s):   # inside her reach
    s.plate('gy_m'); layer(s,'mt'); s.cx0=2.4; W0=s.T; D=s.dur; q=W0('a05:step')-.05; y=tq(s,(1.75,1.3,0),yaw=-50,crouch=.2); a=jj(s,'j3',(.72,1.3,0),yaw=60,hyaw=-16,emo='yell',look=(.7,0),order=4,lean=18,twist=8); mq(a,-1,1); a.do(-1,dur=.01,R=(4,8,40,'fist',0)); a.touch(-1,'R',lambda t:y.bone('head',t,(-16,8,-6)),.01,'fist'); y.do(q,dur=.34,ease='smooth',at=(1.30,1.12,0),yaw=-34,crouch=.05); y.do(q,dur=.12,fLf=20,fLu=8); y.do(q+.14,dur=.2,fLf=0,fLu=0); a.do(q+.35,dur=.2,emo='shock',look=(.5,.2)); mq(a,q+.36); a.touch(q+.15,'R',lambda t:('px',*(lambda b:(b[0]+90,b[1]-10))(bpx(y,'head',(0,0,0))(t)),-10),.3,'open'); s.sfx(q+.2,'shoe_squeak',-4); s.sfx(q,'whoosh_soft',2); s.sfx(q+.45,'dong_low',-4); ap(s,0,1.25,1.3,1.18,2.2); ap(s,q,1.05,1.3,1.22,2.9,dur=.8)
@shot('A05b','a05:catch-0.14')
def _(s):   # the sleeve
    s.plate('gy_cu',blur=9); W0=s.T; D=s.dur; g=.30
    def f(c,t):
        k=back(clamp((t-g+.14)/.2),1.2); sh=10*math.exp(-6*max(0,t-g))*math.sin((t-g)*60) if t>g else 0; bighand(c,CL,1180+sh,520,24,-6,'fist' if t<g+.1 else 'open',side='R',sleeve='f2b632',cuff='2a2740',who='j3'); bighand(c,CL,lerp(1500,760,k)+sh,lerp(1300,560,k),26,-68,'grip' if t>g-.03 else 'open',side='L',sleeve='a9b0c4')
        if t>g: PR.burst(c,800,470,t-g,r=300,n=12,col='ffffff')
    s.prop(f,'screen'); s.sfx(g,'catch',5); s.sfx(g+.02,'sigh_cloth',4); s.shake(g,8,.2); s.cam(0,.5,.5,1.05); s.cam(g,.48,.5,1.16,dur=1.2)
MATC=(3.0,3.45,.56)
@shot('A06','a06-0.10')
def _(s):   # up and over
    s.plate('gy_m'); layer(s,'mt',lambda t:(0,0,0,3,3.4,0)); s.cx0=2.4; shad(s,lambda t:(3.0,3.3,0),1.5,.34); W0=s.T; D=s.dur; g=W0('a06:clean')-.1; l=W0('a06:throw')+.05; y=tq(s,(1.30,1.5,0),yaw=-30,order=3); a=jj(s,'j3',(.78,1.5,0),yaw=66,emo='worried',look=(.4,.2),order=4,shadow=0); mq(a); shad(s,lambda t:(a.pos.at(t)[0]+.1,lerp(1.5,3.3,clamp((t-g)/(l-g))),.3),.36)
    y.do(.05,dur=g-.1,ease='smooth',yaw=46,at=(1.36,1.5,0),crouch=.30,lean=6); a.do(.05,dur=g-.1,at=(1.02,1.62,0),lean=20); y.touch(-1,'L',lambda t:a.bone('wrR',t,(0,2,4)),.01,'grip'); a.do(-1,dur=.01,R=(10,4,34,'open',0),L=(20,-6,20,'open',0)); y.touch(g-.35,'R',lambda t:a.bone('chest',t,(0,-10,6)),.3,'open')
    y.do(g,dur=.35,ease='smooth',lean=34,crouch=.22,twist=20); y.do(g+.7,dur=.5,lean=4,crouch=0,twist=0); C=lambda u:(lerp(1.10,3.05,u**1.1),lerp(1.62,3.45,u),.92+2.6*u*(1-u)*1.0+lerp(0,-.36,u)); tumble(a,g,l,C,0,270,h=.72,n=22,e=lambda u:smooth(u)); y.touch(g+.35,'L',None,.3); y.touch(g+.25,'R',None,.3); a.do(g,dur=.3,emo='shock',R=(30,20,6,'open',0),L=(30,16,6,'open',0)); mq(a,g+.02); a.do(g+.2,dur=.4,fRf=20,fLf=-24,fRu=14)
    s.prop(lambda c,t:[c.drawPath(spline([pk(s,*C(clamp((t-g)/(l-g)-v)))[:2] for v in np.linspace(.02,.30,6)],False),stroke('ffffff',16-6*i,.35)) for i in range(2)] if g+.15<t<l else None,'back')
    a.do(l,dur=.08,squash=.12); a.do(l+.08,dur=.3,squash=0); s.prop(lambda c,t:dust(c,*pk(s,3,3.2,.4)[:2],t-l,260,18,'dfe9ff') if t>l else None,'mid'); s.sfx(.1,'shoe_squeak',-6); s.sfx(g+.05,'whoosh_fast',4); s.sfx(g+.35,'whoosh_soft',4); s.sfx(l,'thump',6); s.sfx(l+.02,'sigh_cloth',4); s.shake(l,10,.3); ap(s,0,1.3,1.5,1.15,2.3); ap(s,g,2.1,2.2,1.2,1.75,dur=.7); ap(s,l-.1,2.4,2.4,1.0,1.75,dur=.4)
def lying(s,n='j3',X=3.05,Y=3.55,Z=.52,emo='hurt',**k):
    """on her back, head to the left"""
    a=jj(s,n,(X,Y,0),yaw=66,emo=emo,shadow=0,order=4,**k); mq(a); shad(s,lambda t:(X+.15,Y-.1,0),.72,.34,'mid') if 0 else at3(s,X+.2,Y-.05,.39,lambda c,t:c.drawOval(sk.Rect.MakeLTRB(-78,-9,78,9),fill('1d2a78',.45,blur=4)),'mid'); r=math.radians(270); h=.72; a.do(-1,dur=.01,rot=266,at=(X-h*math.sin(r),Y,Z+.14-h*math.cos(r)),R=(26,14,2,'open',0),L=(28,8,4,'open',0)); return a
@shot('A06b','a06:lands-0.10')
def _(s):   # squarely
    s.plate('gy_m'); W0=s.T; D=s.dur; b=W0('a06:thick')-.05; w=W0('a06:airing')-.05; sq=lambda t:3.5*math.sin(t*16)*math.exp(-3.2*t); layer(s,'mt',lambda t:(0,sq(t),0,3,3.4,0)); s.cx0=2.4; shad(s,lambda t:(3.0,3.3,0),1.5,.34); a=lying(s); a.wob(0,1.2,'lift',.03,3); a.do(.5,dur=.3,look=(-.3,.3)); dz(s,a,.5,46,(0,0,0) if 0 else (0,0,0)); y=tq(s,(1.55,1.7,0),yaw=40,hyaw=-6,look=(.7,-.4),order=5); y.do(.3,dur=.3,R=(-8,-16,28,'flat',0),L=(-6,-18,28,'flat',0)); y.wob(.6,1.5,'sway',1.5,4); y.do(1.7,dur=.3,pose='rest'); y.do(w,dur=.3,look=(.8,.3)); y.do(w+.8,dur=.3,look=(.7,-.4)); s.prop(lambda c,t:dust(c,*pk(s,3,3.2,.4)[:2],t+.1,260,18,'dfe9ff'),'mid'); s.prop(lambda c,t:PR.sparkle(c,*pk(s,4.1,2.9,.36)[:2],110*math.sin(math.pi*clamp((t-b)/.8)),1,'ffffff'),'mid')
    s.sfx(0,'seat_creak',-4); [s.sfx(.7+.2*i,'sigh_cloth',-6) for i in range(3)]; s.sfx(b,'coin_ding',-8); s.sfx(w,'wind_soft',-4); ap(s,0,2.5,2.6,.95,1.85); ap(s,.03,2.55,2.6,.90,2.05,dur=2.4); ap(s,w-.3,2.5,2.6,1.15,1.6,dur=1.6)
@shot('A07','a07-0.10')
def _(s):   # one inch, with the heel
    s.plate('gy_m'); s.cx0=2.4; W0=s.T; D=s.dur; q=W0('a07:nudging')+.05; MX_=lambda t:20*back(clamp((t-q)/.22),1.4)
    s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeLTRB(x-95,y-20,x+70,y+15),fill('a99886',1,blur=5)) for x,y,_ in(pk(s,1.78,2.98,.0),)] if t>q else None,'back'); layer(s,'mt',lambda t:(MX_(t),0,0,3,3.4,0)); shad(s,lambda t:(3.0,3.2,0),1.5,.34)
    a=lying(s); at0=a.pos.at(0); a.do(q+.02,dur=.2,at=(at0[0]+.06,at0[1],at0[2])); a.do(q+.3,dur=.4,emo='curious',look=(-.2,.4)); dz(s,a,0,40,(0,0,0),q)
    y=s.actor('tum',(1.20,2.75,0),yaw=30,hyaw=6,emo='bored',look=(.6,-.6),gl=1,order=6); y.do(-1,dur=.01,pose='pockets',pkt=1); y.do(q-.42,dur=.28,fLf=-22,fLu=16,fLp=-20); y.do(q-.10,dur=.12,ease='in',fLf=30,fLu=8,fLp=24); y.do(q+.5,dur=.3,fLf=0,fLu=0,fLp=0); y.do(q-.4,dur=.3,lean=-5); y.do(q+.5,dur=.3,lean=0)
    def tape(c,t):
        u=clamp((t-q-.25)/.25)*(1-smooth((t-q-1.7)/.3))
        if u<=0: return
        x,yy,_=pk(s,1.62,2.86,.02); w=44*u; [(c.drawPath(poly([(x,yy+30),(x+w,yy+30)],False),stroke(k,z)),[c.drawPath(poly([(v,yy+14),(v,yy+46)],False),stroke(k,z)) for v in(x,x+w)]) for k,z in((INK,13),('ffe27a',6))]
    s.prop(tape,'top'); s.prop(lambda c,t:PR.burst(c,*pk(s,1.60,2.9,.16)[:2],t-q,r=120,n=9,col='ffffff') if t>q else None,'mid'); s.sfx(q,'slide',0); s.sfx(q,'thump',-6); s.sfx(q+.3,'pop',-6); s.shake(q,4,.15); ap(s,0,2.3,2.8,.90,1.7); ap(s,q-.7,1.75,2.8,.50,2.7,dur=.6)
@shot('A07b','a07:roll-0.30')
def _(s):   # not onto the gravel
    s.plate('gy_mat'); s.cx0=2.9; W0=s.T; D=s.dur; layer(s,'mt'); shad(s,lambda t:(3.0,3.2,0),1.5,.34); a=lying(s,X=2.75,emo='curious',look=(-.2,.4)); a0=a.arms['L'].at(0); a.do(.5,dur=.5,emo='worried',look=(-.5,.1)); a.wob(.6,1.6,'fRf',10,1.5); s.sfx(.3,'crinkle2',-12); s.sfx(.9,'coin_ding',-10); ap(s,0,2.6,2.9,.55,1.12); ap(s,.03,2.5,2.9,.50,1.3,dur=D)
