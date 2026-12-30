import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
OPEN=100.
def closet(s,an,t_mid=None):
    """supply closet door, hinged on the left"""
    layers_=(('back',-1,99),) if t_mid is None else (('back',-1,t_mid),('mid',t_mid,99))
    for ly,a0,a1 in layers_: swing(s,'wing_rc',(1.44,2.47),(2.46,2.47),2.12,lambda t:-an(t),ly,'8a5a38',t0=a0,t1=a1)
def ringd(s,X,Y,Z,k,r=240,col='ffffff',layer='mid'): s.prop(lambda c,t:PR.burst(c,*pk(s,X,Y,Z)[:2],t-k,r=r,n=14,col=col),layer)
@shot('E01','e01-0.14')
def _(s):   # the scrimmage move
    s.plate('wing_wide'); s.cx0=-1; W0=s.T; D=s.dur; k=W0('e01:lunges')-.05; g=W0('e01:grab'); y=tyl(s,(.55,1.0,0),yaw=-46,emo='dry',look=(-.5,.05),order=3); n=s.actor('sienna',(-2.3,1.3,0),yaw=66,emo='angry',look='tum',order=2,crouch=.10,lean=10,R=(10,-14,22,'claw',0),L=(10,-14,22,'claw',0)); n.wob(0,k,'sway',2,2.6); n.walk(k,D+.25,(-.35,1.1,0),run=True); n.do(k+.1,dur=.2,emo='yell',crouch=0,lean=16); n.do(k+.1,dur=.05,mopen=0,teeth=1); n.touch(g,'R',lambda t:y.bone('head',t,(-16,14,-4)),D-g+.5,'claw'); r=bree(s,(2.9,1.1,0),yaw=-50,emo='smug',look='tum',R=(6,-4,32,'grip',0)); r.hold(-1,'R',phonep(1.0,rec=lambda:True)); y.do(g+.5,dur=.3,look=(-.7,.2),emo='bored')
    s.sfx(k-.05,'whoosh_soft',0); s.sfx(k,'footsteps_run',2); speed(s,.42,.5,k+.3,D,a=.35); ap(s,0,-.75,1.2,1.12,2.0); ap(s,k,-.05,1.2,1.12,2.35,dur=D-k)
@shot('E01b','e01:the-0.12')
def _(s):   # hair, from the last time
    s.plate('corner_wall'); s.cx0=4.7; D=s.dur; n=s.actor('sienna',(4.35,2.1,0),yaw=52,emo='angry',look=(.6,.2),order=2); v=s.actor('friend',(5.25,2.0,0),cast=crowd_look(31),yaw=30,emo='hurt',look=(.3,.3),speaker='FF',scale=.98,order=1); n.do(-1,dur=.01,R=(16,20,16,'claw',0)); n.touch(.12,'R',lambda t:v.bone('head',t,(-14,10,0)),.12,'fist'); n.do(.3,dur=.18,lean=-14,twist=-16); v.do(.3,dur=.16,emo='shock',hroll=-26,lean=-14,side=-8,pose='up',mopen=0); v.do(.32,dur=.5,at=(5.0,2.05,0)); v.wob(.5,D,'hroll',6,3); n.do(.5,dur=.2,emo='smug'); s.grade(sat=.7,sepia=.25); dream(s,.6); s.sfx(0,'timewarp',-8); s.sfx(.14,'thump',-4); s.sfx(.3,'whoosh_fast',-4); s.sfx(.35,'crowd_gasp',-14); ap(s,0,4.8,2,1.15,1.75); ap(s,.02,4.75,2,1.2,2.0,dur=D)
@shot('E02','e02-0.12')
def _(s):   # half an inch
    s.plate('wing_wide'); s.cx0=0; W0=s.T; D=s.dur; r_=W0('e02:reach'); k=W0('e02:step')-.02; y=tyl(s,(.55,1.0,0),yaw=-30,emo='dry',look=(-.6,.1),order=2); n=s.actor('sienna',(-.62,1.02,0),yaw=66,emo='determined',look='tum',order=3,lean=20); n.do(0,dur=k,ease='lin',at=(-.28,1.0,0)); n.do(0,dur=.1,mopen=0,teeth=1); TG=lambda t:y.bone('shR',min(t,k),(-3+0*t,3,8)); n.touch(-1,'R',lambda t:(lambda b,u:('px',lerp(b[1]-210,b[1]-10,u)+ (260*smooth((t-k)/.7)),b[2]-30*(1-u),b[3]+6))(TG(t),smooth(t/k)),.01,'claw'); n.do(k,dur=.6,ease='lin',at=(.22,.98,0),lean=32)
    y.do(k,dur=.14,ease='out',at=(.80,1.18,0),side=9,yaw=-14); y.do(k+.05,dur=.2,look=(-.7,-.3),emo='bored'); n.do(k+.25,dur=.15,emo='shock',mopen=0); s.prop(lambda c,t:[c.drawPath(spline([(lambda b:(b[0]-190-i*30,b[1]-130+q*70))(bpx(y,'neck',(0,0,0))(t)) for q in range(5)],False),stroke('ffffff',7-1.5*i,.8*(1-(t-k)/.35))) for i in range(3)] if k<t<k+.35 else None,'mid'); s.sfx(.1,'heartbeat',2); s.sfx(k,'whoosh_soft',4); s.sfx(k+.05,'whoosh_fast',-4); ap(s,0,.05,1.1,1.18,2.7); ap(s,.02,.12,1.1,1.2,3.1,dur=k); ap(s,k,.35,1.1,1.2,2.9,dur=.35)
@shot('E03','e03-0.12')
def _(s):   # two fingers
    s.plate('wing_r',blur=8,fg=False); W0=s.T; D=s.dur; k=W0('e03:catch')+.12; q=W0('e03:two')
    def f(c,t):
        u=clamp(t/k); x=lerp(520,985,u*u)+ (9*math.sin((t-k)*52)*math.exp(-5*(t-k)) if t>k else 0)
        bighand(c,CL,x+110,560,25,8+ (3*math.sin(t*30) if t>k else 0),'claw' if t<k+.1 else 'open',side='R',sleeve='2fb7a6')
        v=back(clamp((t-k+.16)/.16),1.3); c.save(); c.translate(lerp(1560,1050,v),lerp(1180,900,v)); bighand(c,CL,0,0,25,-104,'pinch' if t>k-.04 else 'peace',side='R',sleeve='a9b0c4'); c.restore()
        if t>k:
            for g in(-1,1): g_=limb([(960+g*44-6,770),(955+g*42,650),(958+g*40,556)],[27,27,24]); c.drawPath(g_,stroke(INK,16)); c.drawPath(g_,fill('ffffff'))
            PR.burst(c,960,600,t-k,r=330,n=16,col='ffffff')
    s.prop(f,'screen'); s.sfx(k,'catch',4); s.sfx(k,'clink',-4); s.shake(k,7,.2); s.cam(0,.5,.5,1.08); s.cam(k,.5,.5,1.2,dur=.12,ease='out'); s.cam(k+.2,.5,.5,1.28,dur=D)
@shot('E04','e04-0.12')
def _(s):   # her own momentum, politely
    s.plate('wing_r'); s.cx0=1; W0=s.T; D=s.dur; a=W0('e04:guide')-.05; i=W0('e04:open')+.05; k=W0('e04:click'); an=lambda t:112*(1-smooth((t-k+.62)/.60)); closet(s,an,i+.55 if 0 else None); y=tyl(s,(.80,1.18,0),yaw=-6,emo='dry',look=(-.4,0),order=4); n=s.actor('sienna',(.18,.96,0),yaw=66,emo='shock',look='tum',order=5,lean=26,mopen=0); 
    n.do(a,dur=i-a,ease='smooth',at=(1.70,1.2,0)); n.do(a,dur=.4,yaw=74); n.do(a+.5,dur=.4,yaw=38,lean=8); n.do(i-.05,dur=.55,ease='smooth',at=(1.95,2.75,0),yaw=160); n.do(i+.4,dur=.35,yaw=10,lean=0,emo='shock'); n.do(i+.4,dur=.1,mopen=0); [n.do(a+.2+j*.22,dur=.12,**{('fRu' if j%2 else 'fLu'):14}) for j in range(8)]; [n.do(a+.32+j*.22,dur=.10,**{('fRu' if j%2 else 'fLu'):0}) for j in range(8)]
    n.touch(-1,'R',lambda t:y.bone('wrR' if 0 else 'chest',t,(-16+30*smooth((t-a)/.9),4,24)),.01,'open'); n.touch(i-.1,'R',None,.25); y.touch(-1,'R',lambda t:n.bone('wrR',t,(0,0,3)),.01,'pinch'); y.touch(i-.1,'R',None,.25); y.do(a,dur=.8,yaw=40,look=(.6,0),hyaw=-10); y.do(i-.1,dur=.4,yaw=58,hyaw=-26); y.walk(i+.35,k-.55,(1.22,1.72,0)); y.do(k-.62,dur=.2,R=(6,-10,34,'open',0)); y.do(k,dur=.2,look=(.2,.0),emo='bored')
    if 1: s.prop(lambda c,t:None,'mid')
    def edge(t): a_=math.radians(an(t)); return max(s.project(1.44,2.47,1)[0],s.project(1.44+1.02*math.cos(a_),2.47-1.02*math.sin(a_),1)[0])
    n.clipp=lambda t:(poly([(edge(t),s.project(1.44,2.47,-.1)[1]),(edge(t),s.project(1.44,2.47,2.12)[1]),s.project(2.46,2.47,2.12),s.project(2.46,2.47,-.1)]) if n.pos.at(t)[1]>2.40 else None); s.prop(lambda c,t:swc(c,t),'mid') if 0 else None
    s.sfx(a,'whoosh_soft',0); [s.sfx(a+.25+j*.22,'shoe_squeak',-6) for j in range(4)]; s.sfx(i+.2,'whoosh_soft',-2); s.sfx(i+.55,'clang',-6); s.sfx(i+.62,'clink',-6); s.sfx(k-.6,'door_creak',-2); s.sfx(k,'metalsnap',3); ap(s,0,.7,1.2,1.15,1.95); ap(s,a+.3,1.35,1.6,1.12,1.75,dur=1.4); ap(s,k-.2,1.55,2,1.15,2.1,dur=.35)
@shot('E05','e05-0.14')
def _(s):   # not locked, just closed
    s.plate('wing_rc'); s.cx0=1; W0=s.T; D=s.dur; q=W0('e05:locked')-.15; w=W0('e05:just'); y=tyl(s,(1.42,1.80,0),yaw=56,hyaw=-24,emo='bored',look=(.6,-.2),order=3); y.touch(-1,'R',(1.62,2.42,1.10),.01,'flat'); y.touch(q+.6,'R',None,.3); y.touch(q-.4,'L',(2.30,2.36,1.02),.3,'pinch') if 0 else None; y.do(w,dur=.35,yaw=20,hyaw=0,look=(.2,.1),emo='dry'); s.prop(lambda c,t:shine(c,*pk(s,2.33,2.42,1.03)[:2],90,.6*math.sin(math.pi*clamp((t-q)/.8))),'mid'); [s.prop(lambda c,t,k_=k_:PR.burst(c,*pk(s,1.95,2.4,1.3)[:2],t-k_,r=120,n=8,col='fff3c8'),'mid') for k_ in(.5,.85)]; [s.sfx(k_,'doorrattle',-6) for k_ in(.5,.85)]; s.sfx(q,'coin_ding',-12); ap(s,0,1.6,2,1.18,2.0); ap(s,.03,1.65,2,1.18,2.35,dur=D)
def breeo(s,at,**k):
    d=dict(order=3); d.update(k); return bree(s,at,**d)
@shot('E06','e06-0.12')
def _(s):   # gasp
    s.plate('wing_r'); s.cx0=2; W0=s.T; D=s.dur; g=W0('e06:gasps')-.1; d=W0('e06:drops')-.05; w=W0('e06:swings')-.1; r=breeo(s,(3.1,1.15,0),yaw=-34,emo='worried',look=(-.6,.1)); r.do(-1,dur=.01,R=(4,-6,32,'grip',0)); r.hold(-1,'R',phonep(1.05,rec=lambda:True)); r.do(g,dur=.12,emo='shock',lean=-6,mopen=.12,teeth=0); r.do(g+.7,dur=.1,mopen=0); r.touch(g+.05,'L',lambda t:r.bone('head',t,(8,-20,17)),.2,'flat'); r.touch(d-.1,'L',None,.2); r.do(d,dur=.35,R=(10,-28,12,'grip',0),emo='angry'); r.do(d,dur=.1,mopen=0); r.do(w,dur=.5,twist=26,L=(26,18,-6,'open',0),lean=-6); r.do(w+.1,dur=.3,emo='yell'); r.do(w+.1,dur=.1,mopen=0,teeth=1); y=tyl(s,(1.6,1.2,0),yaw=40,hyaw=-6,emo='bored',look=(.6,.1),order=2); s.sfx(g,'breath',5); s.sfx(g,'crowd_gasp',-14); s.sfx(w+.1,'whoosh_soft',0); ap(s,0,2.6,1.2,1.2,1.9); ap(s,g,2.95,1.2,1.24,2.7,dur=.25,ease='out'); ap(s,w-.1,2.5,1.2,1.2,2.0,dur=.4)
@shot('E06b','e06:wild-0.10')
def _(s):   # here it comes
    s.plate('wing_r'); s.cx0=2; W0=s.T; D=s.dur; k=W0('e06:straight')-.1; r=breeo(s,(2.95,1.1,0),yaw=-52,emo='yell',look='tum',twist=28,L=(28,20,-6,'open',0),R=(10,-28,12,'grip',0)); r.hold(-1,'R',phonep(1.05)); r.do(-1,dur=.01,mopen=0,teeth=1); r.walk(.0,k,(2.38,1.08,0),run=True); y=tyl(s,(1.6,1.2,0),yaw=40,hyaw=-6,emo='bored',look=(.6,.15),order=2); r.do(k-.15,dur=.5,twist=-6,L=(6,16,40,'open',0),lean=14); s.sfx(0,'footsteps_run',0); s.sfx(k-.05,'whoosh_fast',2); speed(s,.40,.45,.2,D,a=.4); ap(s,0,2.35,1.2,1.25,2.0); ap(s,.02,2.1,1.2,1.30,2.7,dur=D)
@shot('E07','e07-0.12')
def _(s):   # two inches of air
    s.plate('wing_r'); s.cx0=2; W0=s.T; D=s.dur; b=W0('e07:back')-.12; h=W0('e07:slice')-.05; y=tyl(s,(1.62,1.2,0),yaw=30,emo='bored',look=(.6,.15),order=2); r=breeo(s,(2.42,1.05,0),yaw=-56,emo='yell',look=(-.6,.1),lean=8,R=(12,-28,8,'grip',0)); r.hold(-1,'R',phonep(1.05)); r.do(-1,dur=.01,mopen=0,teeth=1)
    def hp(t):
        u=smooth(t/h) if t<h else 1+ (t-h)*2.4; b0=y.bone('head',.0,(0,-2,24)); x=lerp(b0[1]+330,b0[1]+75,min(u,1))-(560*smooth((t-h)/.45) if t>h else 0); return ('px',x,b0[2]-10+ (90*smooth((t-h)/.45) if t>h else -20*(1-min(u,1))),30)
    r.touch(-1,'L',hp,.01,'open'); r.touch(h+.55,'L',None,.3); r.do(h,dur=.4,twist=-46,yaw=-74,lean=20,side=0,at=(2.30,1.02,0)); r.do(h+.3,dur=.1,emo='shock',mopen=0); y.do(b,dur=.35,ease='smooth',lean=-15,hpitch=-8,look=(.5,.2)); y.do(h+.05,dur=.35,look=(-.5,.1),hyaw=-10); y.do(h+.6,dur=.35,lean=0,hpitch=0,look=(.4,0),hyaw=0)
    s.prop(lambda c,t:[c.drawPath(spline([(lambda q_:(q_[1]+30+18*j,q_[2]+(i-1)*42))(hp(t-j*.025)) for j in range(5)],False),stroke('ffffff',9-2*i,.75)) for i in range(3)] if h-.1<t<h+.4 else None,'mid'); s.sfx(b,'sigh_cloth',-4); s.sfx(h,'whoosh_fast',5); s.sfx(h+.1,'whoosh_soft',0); ap(s,0,1.9,1.2,1.34,2.8); ap(s,.02,1.85,1.2,1.36,3.1,dur=h); ap(s,h+.3,1.95,1.2,1.28,2.4,dur=.7)
@shot('E08','e08-0.12')
def _(s):   # thank you
    s.plate('wing_r'); s.cx0=2; W0=s.T; D=s.dur; k=W0('e08:snatch')+.12; o=W0('e08:out'); y=tyl(s,(1.62,1.2,0),yaw=34,emo='bored',look=(.4,-.4),order=4); r=breeo(s,(2.44,1.05,0),yaw=-64,emo='shock',look=(-.3,-.3),lean=14,twist=-20,mopen=0,R=(6,-12,30,'grip',0)); r.hold(-1,'R',phonep(1.05)); r.hold(k+.12,'R',None); y.touch(k-.22,'L',lambda t:r.bone('wrR',min(t,k+.1),(0,6,6)),.2,'grip'); y.hold(k+.12,'L',phonep(1.05)); y.touch(k+.18,'L',None,.3); y.do(k+.18,dur=.35,L=(-4,-6,28,'grip',0),look=(.1,-.6)); r.do(k+.2,dur=.25,R=(8,-10,32,'open',0),lean=0,yaw=-50); r.do(k+.7,dur=.3,look=(-.6,-.2)); s.sfx(k-.1,'whoosh_fast',0); s.sfx(k+.1,'catch',2); ringd(s,2.0,1.0,1.05,k+.1,150); ap(s,0,2.0,1.2,1.15,2.5); ap(s,k+.2,1.9,1.2,1.22,2.7,dur=1.2)
@shot('E09','e09-0.10')
def _(s):   # tap, tap
    s.plate('wing_r',blur=9,fg=False); W0=s.T; D=s.dur; a=W0('e09:tap')+.08; b=W0('e09:twice')+.08; k=W0('e09:delete')
    def sc(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('ffe9d2')); [c.drawRect(sk.Rect.MakeXYWH(-200+i*70,-380,66,470),fill(q)) for i,q in enumerate(('f2b33d','f08a5a','4fc0ae','a884e0','f59ac0','f2b33d'))]; c.drawRect(sk.Rect.MakeLTRB(-200,90,200,380),fill('ead8f6'))
        gone=smooth((t-k)/.35); c.save(); c.translate(0,-60+430*gone); c.scale(1-.82*gone,1-.82*gone); c.rotate(-20*gone); R(c,-150,-170,300,340,18,'ffffff',5); c.save(); c.translate(0,-10); mayaface(c,0,118); c.restore(); p=poly([(-26,-36),(38,0),(-26,36)]); c.drawPath(p,fill('ffffff',.92*(1-clamp((t-a)/.1)))); c.restore()
        u=back(clamp((t-a)/.2),1.6)
        if u>0:
            c.save(); c.translate(0,300); q=1+.18*math.sin(math.pi*clamp((t-k-.3)/.25)); c.scale(u*q,u*q); c.drawCircle(0,0,58,stroke(INK,6)); c.drawCircle(0,0,58,fill('ff4a5a')); lid=-24*math.sin(math.pi*clamp((t-k)/.5)); R(c,-22,-18,44,46,6,'ffffff',0); c.save(); c.translate(24,-22); c.rotate(-lid); R(c,-52,-7,56,9,3,'ffffff',0); R(c,-30,-14,12,8,2,'ffffff',0); c.restore(); [c.drawRect(sk.Rect.MakeXYWH(x,-10,4,30),fill('ff4a5a')) for x in(-12,-2,8)]; c.restore()
        if t>k+.45: vv=back(clamp((t-k-.45)/.25),1.7); c.save(); c.translate(0,-60); c.scale(vv,vv); c.drawCircle(0,0,84,fill('3fc06a')); c.drawPath(poly([(-38,2),(-10,30),(42,-30)],False),stroke('ffffff',22)); c.restore()
        for t0_,(x,yy) in((a,(0,-60)),(b,(0,300))):
            w=(t-t0_)/.35
            if 0<w<1: c.drawCircle(x,yy,20+110*w,stroke('ffffff',14*(1-w),1-w))
    hphone(s,sc,rise=None,x=980)
    def fing(c,t):
        u=lambda k_:math.exp(-((t-k_)/.09)**2); v=smooth((t-a-.12)/(b-a-.2)); x=lerp(1010,1055,v); y=lerp(560,905,v)+60-60*max(u(a),u(b)); y+=700*smooth((t-b-.25)/.4); x+=260*smooth((t-b-.25)/.4); bighand(c,CL,x+175,y+165,23,-136,'point',side='R',sleeve='a9b0c4') if t<b+1 else None
    s.prop(fing,'screen'); s.sfx(a,'pop',2); s.sfx(b,'pop',2); s.sfx(k,'whoosh_soft',-2); s.sfx(k+.35,'crinkle3',0); s.sfx(k+.5,'coin_ding',-4); s.cam(0,.51,.5,1.05); s.cam(.02,.51,.5,1.13,dur=D)
@shot('E10','e10-0.12')
def _(s):   # returned
    s.plate('wing_r',blur=9,fg=False); W0=s.T; D=s.dur; k=W0('e10:back')+.05
    def f(c,t):
        j=lambda f_:(6*math.sin(t*f_)+4*math.sin(t*f_*1.37)); v=smooth(t/k); bighand(c,CL,1080+j(33),760+j(29),27,176+j(31)*.25,'open',side='R',sleeve='f2a33a')
        c.save(); c.translate(lerp(620,905,v)+(j(33)*v),lerp(390,640,v)+(j(29)*v)); c.rotate(lerp(-26,-84,v)); c.scale(20,20); R(c,-5.6,-10.5,11.2,21,2.2,'2b2440',2.); R(c,-4.7,-9,9.4,18,1.2,'bfe4ff',.8); c.drawCircle(0,0,3.2,fill('3fc06a')); c.drawPath(poly([(-1.4,.1),(-.4,1.1),(1.6,-1.2)],False),stroke('ffffff',.9)); c.restore()
        o=smooth((t-k-.45)/.4); bighand(c,CL,lerp(400,690,v)-520*o,lerp(330,560,v)-140*o,25,22,'flat',side='L',sleeve='a9b0c4')
        if t>k and o<.8: 
            for i,yj in enumerate((-52,18,86)): g_=limb([(1010+j(33),700+yj*.9+j(29)),(930+j(33),690+yj+j(29)),(872+j(33),694+yj+j(29))],[27,27,24]); 
    s.prop(f,'screen'); s.sfx(k,'thump',-8); s.sfx(k+.1,'crinkle1',-10); s.sfx(k+.4,'sigh_cloth',-6); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.15,dur=D)
@shot('E11','e11-0.14')
def _(s):   # the corner
    s.plate('wing_r'); s.cx0=4; W0=s.T; D=s.dur; k=W0('e11:corner')-.1; q=W0('e11:staring')-.05; r=breeo(s,(3.6,1.0,0),yaw=-40,emo='scared',look=(-.6,.1),R=(4,-10,30,'grip',0),L=(2,-12,30,'relax',0)); r.hold(-1,'R',phonep(1.05)); r.do(.0,dur=k,ease='lin',at=(5.42,1.5,0)); [r.do(j*.2,dur=.1,**{('fRu' if j%2 else 'fLu'):12,('fRf' if j%2 else 'fLf'):-14}) for j in range(5)]; [r.do(j*.2+.1,dur=.1,**{('fRu' if j%2 else 'fLu'):0,('fRf' if j%2 else 'fLf'):0}) for j in range(5)]; r.do(k,dur=.12,lean=-7,emo='shock'); r.do(k,dur=.05,mopen=0); r.do(q,dur=.3,look=(-.25,-.35),hpitch=3,lean=3,yaw=-18); y=tyl(s,(2.6,1.1,0),yaw=62,hyaw=-20,emo='bored',look=(.6,0),order=4); r.tremble(q,D+1,.8); [s.sfx(j*.22,'shoe_squeak',-8) for j in range(4)]; s.sfx(k,'thump',-2); s.sfx(k+.02,'clang',-12); s.sfx(q+.1,'sad_hit',-8); ap(s,0,3.8,1.2,1.15,1.7); ap(s,.03,4.6,1.3,1.15,1.6,dur=k); ap(s,q-.1,5.4,1.4,1.12,2.6,dur=.5)
