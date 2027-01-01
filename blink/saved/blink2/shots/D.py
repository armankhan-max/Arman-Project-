import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def frozen(s,blur=0,nadia=True,k=-1):
    """the penthouse stands still: colours fade, Nadia hangs in the air over the sofa"""
    s.plate('pent_wide',blur=blur,grade=dict(sat=.45)); 
    if nadia: n=nad(s,(.55,2.50,0),yaw=-24,emo='laugh',order=0,shadow=0); n.blinks=[]; n.mcap=0; n.do(-1,dur=.01,lift=.62,R=(26,26,6,'open',0),L=(26,26,6,'open',0),marble=.28,fRf=20,fLf=-10,fRu=20,fLu=26,mopen=.5); return n
def tumc(s,at=(.10,-.55,0),**k): d=dict(emo='curious',order=5); d.update(k); return s.actor('tum',at,**d)
@shot('D01','d01-0.12')
def _(s):   # wait... she steps out of the picture, towards us
    D=s.dur; W0=s.T; frozen(s); y=tumc(s,(-1.2,1.75,0),yaw=30,emo='suspicious'); y.do(-1,dur=.01,look=(.3,.2)); y.do(.10,dur=.3,yaw=0,emo='curious',look=(0,0)); y.walk(.32,D+.1,(-.05,-.35,0)); s.sfx(0,'timewarp',-3); s.sfx(.35,'footsteps_walk',-3); s.prop(lambda c,t:ring(c,t),'screen')
    a=s.project(-1.2,1.75,1.2); b=s.project(-.1,-.1,1.28); s.cam(0,a[0]+80,a[1]+40,1.5); s.cam(.3,b[0],b[1],1.25,dur=D-.3)
def ring(c,t):
    u=t/.5
    if u<1: c.drawCircle(960,540,1200*u,stroke('ffffff',60*(1-u),.5*(1-u)))
@shot('D02','d01:every-0.06')
def _(s):   # ...every single person watching right now
    D=s.dur; W0=s.T; frozen(s,blur=5); y=tumc(s,(.0,-.75,0),yaw=0,emo='suspicious'); y.do(-1,dur=.01,lean=12,R=(6,-4,40,'point',0)); q=W0('d01:watching'); y.do(.15,dur=.5,hyaw=-22,look=(-.6,-.3)); y.do(.7,dur=.55,hyaw=22,look=(.6,-.3)); [y.do(.15+.28*i,dur=.16,R=(18-9*i,-6,40,'point',0)) for i in range(4)]; y.do(q,dur=.2,emo='curious',hyaw=0,look=(0,-.25),lean=18)
    crowdback(s,8,1240,330,3,.05); s.sfx(.05,'crowd_murmur',-6); p=y.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0],p[1]+120,1.25); s.cam(0,p[0],p[1]+90,1.42,dur=D)
@shot('D03','d01:who-0.05')
def _(s):   # a fat thumb button and a bell, pressed from our side
    D=s.dur; W0=s.T; a=W0('d01:like')+.02; b=W0('d01:subscribes')+.12; frozen(s,blur=8,nadia=False); y=tumc(s,(.0,-1.15,0),yaw=0,emo='curious'); y.do(.05,dur=.2,look=(-.8,-.2),hyaw=-14); y.do(a+.05,dur=.12,emo='wow',mopen=0); y.do(b-.2,dur=.2,look=(.8,-.2),hyaw=14); y.do(b+.05,dur=.12,emo='shock',mopen=.2)
    pr=lambda t,k:smooth((t-k+.05)/.07)*(1-smooth((t-k-.14)/.14))
    def f(c,t):
        for x,k,col,ic,i in((430,a,'ff4f6d',thumbi,0),(1490,b,'ff3b30',belli,1)):
            u=back(clamp((t-.02-.12*i)/.3),1.5); c.save(); c.translate(x,760+(1-u)*600); bigbtn(c,0,0,360,230,col,pr(t,k),(lambda c_:ic(c_,1.9,'ffffff',5.)) if ic is thumbi else (lambda c_:belli(c_,1.9,'ffffff',5.,(16*math.sin((t-k)*40)*math.exp(-4*(t-k)) if t>k else 0)))); c.restore(); PR.burst(c,x,760,t-k,r=430,n=16,col='fff3b0') if t>k else None
            q=smooth((t-k+.28)/.22)-smooth((t-k-.16)/.25); bighand(c,CL,x+40+(1-q)*(240 if i else -240),1010-70*pr(t,k)+(1-q)*480,20,-90-(14 if i else -14),'point',side='R' if i else 'L',sleeve='4f86d8' if i else '35b56c')
    s.prop(f,'screen'); s.sfx(a,'pop',3); s.sfx(a,'clink',-3); s.sfx(b,'bell',2); s.shake(a,7,.2); s.shake(b,9,.25); p=y.bone('head',0,(0,-6,20))[1:]; s.cam(0,p[0],p[1]+90,1.25); s.cam(0,p[0],p[1]+80,1.38,dur=D)
@shot('D04','d02-0.08')
def _(s):   # a dollar wriggles out of her pocket and is gone
    D=s.dur; W0=s.T; k=W0('d02:dollar')+.05; o=W0('d02:out'); frozen(s,blur=8,nadia=False); y=tumc(s,(.0,-.9,0),yaw=-6,emo='curious'); pq=pockp(y); y.do(-1,dur=.01,hpitch=14,look=(-.5,-.8),R=(20,-20,10,'open',0),bulge=.4); y.wob(.1,o,'bulge',.35,7); y.do(o-.05,dur=.15,emo='shock',mopen=.1,look=(0,-.2),hpitch=0)
    def f(c,t):
        x,yy=pq(t); u=smooth((t-.15)/(o-.15)); v=clamp((t-o)/.55); c.save(); X=lerp(x+6,1120,v*v); Y=lerp(yy-70*u,1950,v**3)-330*math.sin(v*math.pi)*(v>0); c.translate(X,Y); c.rotate(-82+10*math.sin(t*16)*(1-v)+200*v); w=lerp(4.6,32,v*v); c.scale(w,w); PR.bill(c,1,26,bend=.2*math.sin(t*13)); c.restore()
    s.prop(f,'front' if 0 else 'mid'); s.sfx(.2,'crinkle2',0); s.sfx(k,'crinkle3',2); s.sfx(o,'whoosh_fast',0); p=pq(0); s.cam(0,p[0]+70,p[1]-170,1.5); s.cam(0,p[0]+50,p[1]-130,2.0,dur=o); s.cam(o,p[0]+60,p[1]-220,1.7,dur=.25)
@shot('D05','d03-0.10')
def _(s):   # go ahead. try it!
    D=s.dur; W0=s.T; frozen(s,blur=4); y=tumc(s,(-.25,-.55,0),yaw=-8,emo='smug'); y.do(-1,dur=.01,pose='hips',hpitch=-6); y.do(W0('d03:ahead'),dur=.22,ease='back',R=(22,2,26,'open',-20),L=(22,2,26,'open',-20),lean=-8,emo='grin'); y.do(W0('d03:try')-.05,dur=.2,ease='back',R=(8,-2,40,'open',0),L=(3,-33,3,'fist',0),lean=14,emo='smug',hroll=8); y.wob(W0('d03:try'),D,'wristR' if 0 else 'hroll',3,2.5); s.sfx(W0('d03:try'),'pop',-6); p=y.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0]+40,p[1]+90,1.25); s.cam(0,p[0]+20,p[1]+50,1.65,dur=D)
@shot('D06','d04-0.10')
def _(s):   # hey! STOP!
    D=s.dur; W0=s.T; st=W0('d04:stop'); it=W0('d04:it'); frozen(s,blur=4); y=tumc(s,(-.25,-.35,0),yaw=-4,emo='shock'); pq=pockp(y); bills(s,lambda t:pq(t),(1050,1250,900,260),.0,D,17,'front',4,46,360,.7,230); y.do(-1,dur=.01,bulge=.8); y.wob(0,D,'bulge',.5,12); y.do(.05,dur=.12,R=(2,-34,18,'claw',0),L=(20,0,18,'open',0),look=(-.3,-.8)); y.do(st,dur=.14,ease='back',R=(6,-2,42,'open',-10),L=(6,-2,42,'open',-10),emo='yell',lean=12,look=(0,0)); y.do(it-.1,dur=.14,R=(-8,-34,18,'flat',0),L=(-16,-32,20,'flat',0),emo='shock',look=(-.2,-.8)); y.tremble(0,D,.8)
    [y.do(it+.35+.22*i,dur=.12,R=(24*(i%2)-4,-6-16*(i%2),36,'claw',0),L=(20*((i+1)%2),-4-12*((i+1)%2),36,'claw',0),hyaw=16*(1 if i%2 else -1),look=(.5 if i%2 else -.5,-.2)) for i in range(int((D-it-.35)/.22))]
    s.sfx(0,'bills_pour',0); s.sfx(1.2,'bills_flutter',0); s.sfx(2.2,'bills_flutter',0); s.shake(st,10,.3); p=y.bone('head',0,(0,-16,20))[1:]; s.cam(0,p[0]+30,p[1]+110,1.35); s.cam(0,p[0]+20,p[1]+80,1.7,dur=D)
@shot('D07','d05-0.12')
def _(s):   # why are there so many of you
    s.plate('track_side',blur=2.5); D=s.dur; s.sfx(0,'crowd_cheer',-3); s.cam(0,.5,.42,1.5); s.cam(0,.5,.40,1.25,dur=D)
    crowdback(s,13,930,250,7,-1,0,'screen',0,None,1.,-60,1980); crowdback(s,9,1230,360,2,-1,1,'screen',0,None,1.4,-40,1960)
    def th(c,t):
        for i in range(16): u=((t*.62+i*.137)%1); x=(i*337)%1920; c.save(); c.translate(x+30*math.sin(t*4+i),900-900*u); (thumbi if i%3 else belli)(c,.55+.35*((i*7)%5)/5,('ff5d73','5fb8ff','ffc93f')[i%3] if i%3 else 'ffc93f',4.); c.restore()
    s.prop(th,'screen')
@shot('D08','d06-0.08')
def _(s):   # two. ten. fifty. three hundred.
    D=s.dur; W0=s.T; K=[W0('d06:two'),W0('d06:ten'),W0('d06:fifty'),W0('d06:three')+.12]; F0_=scr_loss(K,[2,10,50,300]); e_=K[0]-.35
    def F_(c,t):
        if t>=e_: return F0_(c,t)
        wallp(c,1,t); v=362+int(round(238*(1-clamp(t/e_))/7))*7; c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('ff3b4f',.16+.12*math.sin(t*22))); txt(c,f'${v}',4,60+118*.36+6+4*math.sin(t*40),118,'2a1f6a',.5,1,.5); txt(c,f'${v}',0,60+118*.36+4*math.sin(t*40),118)
        for i in range(3): u=(t*2.6+i/3)%1; txt(c,'-$1',-70+70*i,-60-190*u,52,'ffb3bb',.5,1,math.sin(u*3.14))
    [s.sfx(.1*i,'coin_ding',-12-.3*i) for i in range(int(e_/.1))]
    cph(s,'pent_wide',F_,k=.98,ang=-6,zoom=((0,0,1.0,0,0),(K[0]-.1,.3,1.2,0,-30),(K[1]-.05,.2,1.35,0,-30),(K[2]-.05,.2,1.5,0,-30),(K[3]-.05,.25,1.85,0,-10)),follow=lambda t:(sum((8+4*i)*math.sin((t-k)*62)*math.exp(-7*(t-k)) for i,k in enumerate(K) if t>k),0,sum((1+i)*math.sin((t-k)*50)*math.exp(-7*(t-k)) for i,k in enumerate(K) if t>k)))
    [(s.sfx(k,'thump',-2+i*2),s.sfx(k+.02,'slip_whistle' if i==3 else 'drip1',-8+i),s.shake(k,5+5*i,.3)) for i,k in enumerate(K)]; s.cam(0,.46,.50,1.3); s.cam(0,.46,.50,1.45,dur=D)
    q=random.Random(3); B=[(k+q.uniform(0,.25),q.uniform(-1,1),q.uniform(0,1)) for i,k in enumerate([0,.4,.8,1.15]+K) for _ in range((2,2,2,2,1,3,6,16)[i])]
    def f(c,t):
        for k,a,b in B:
            u=(t-k)/.9
            if 0<u<1: c.save(); c.translate(985+a*1100*u+a*120,620-420*u*b-200*math.sin(u*3)+700*u*u); c.rotate(a*400*u); w=5+5*b; c.scale(w,w); PR.bill(c,1,26,bend=.3*math.sin(t*12+a)); c.restore()
    s.prop(f,'screen')
@shot('D09','d06:dollars-0.05')
def _(s):   # gone. one last note, and we take that too
    D=s.dur; W0=s.T; g=W0('d06:gone')+.10; frozen(s,blur=5,nadia=False); y=tumc(s,(.0,-.55,0),yaw=-6,emo='hurt'); y.do(-1,dur=.01,R=(-4,-6,30,'pinch',0),L=(4,-6,30,'pinch',0),lean=8,look=(0,-.5)); y.do(g,dur=.14,R=(6,-4,40,'claw',0),L=(6,-4,40,'claw',0),lean=20,emo='shock',mopen=.2,look=(0,-.1)); y.do(g+.4,dur=.25,emo='sad',pose='rest',lean=6)
    def f(c,t):
        a=y.bone('wrR',min(t,g),(0,0,8))[1:3]; b=y.bone('wrL',min(t,g),(0,0,8))[1:3]; x,yy=(a[0]+b[0])/2,(a[1]+b[1])/2-16; v=clamp((t-g)/.35); c.save(); c.translate(lerp(x+12*math.sin(t*40)*(1-v),1150,v*v),lerp(yy,1700,v*v)); c.rotate(70*v); w=lerp(4.4,24,v*v); c.scale(w,w); PR.bill(c,1,26,bend=.12*math.sin(t*20)); c.restore()
    s.prop(f,'front'); s.sfx(.05,'crinkle1',0); s.sfx(g,'whoosh_fast',1); s.sfx(g+.3,'sad_hit',-6); p=y.bone('head',0,(0,-12,20))[1:]; s.cam(0,p[0],p[1]+70,1.55); s.cam(0,p[0],p[1]+60,1.75,dur=D)
@shot('D10','d07-0.12')
def _(s):   # an idea
    D=s.dur; W0=s.T; q=W0('d07:part')-.05; frozen(s,blur=8,nadia=False); y=tumc(s,(.0,-.95,0),yaw=-4,emo='curious'); y.do(-1,dur=.01,look=(.3,.5)); y.do(.3,dur=.2,look=(0,0),emo='smug',lean=12); y.do(q,dur=.2,ease='back',R=(20,8,26,'peace',0),emo='grin',hroll=-6); s.sfx(q+.05,'pop',0); s.sfx(q+.05,'magic_shimmer',-8); p=y.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0],p[1]+40,1.35); s.cam(0,p[0]-10,p[1]+30,1.62,dur=D)
@shot('D11','d07:where-0.06')
def _(s):   # seven days, eyes taped open
    s.plate('morn_front',blur=3); D=s.dur; y=stare(s,sweat=.5,wob=.6); y.do(-1,dur=.01,red=.1,browh=10,eye=1.25); y.do(0,dur=D,ease='lin',red=1.,gloss=1.); y.tremble(0,D,.9); day=lambda t:clamp(t/(D-.25))*7
    tint(s,'15206a',lambda t:.56*smooth((math.sin(day(t)*6.283-1.57)+.15)/.5)); W0=s.T
    def tape(c,t):
        for g in(-1,1):
            for dx in(-3.2,3.2): a=y.bone('head',t,(g*8.4+dx,5.5,25))[1:3]; b=y.bone('head',t,(g*8.4+dx*1.15,15.5,22))[1:3]; c.drawPath(poly([a,b],False),stroke(INK,26)); c.drawPath(poly([a,b],False),stroke('f3e2b0',18)); c.drawPath(poly([a,b],False),stroke('ffffff',4,.5))
    s.prop(tape,'front')
    def cal(c,t):
        d=day(t); i=min(6,int(d)); f=clamp((d-i)*3) if d<7 else 1; c.save(); c.translate(360,350); c.rotate(-5); R(c,-150,-170,300,340,22,'ffffff',9); R(c,-150,-170,300,78,22,'ff5d73',9); [c.drawCircle(x,-170,15,fill(INK)) for x in(-80,80)]; txt(c,str(i+1),0,132,220,'2a1f6a')
        if i>0 and f<1: c.save(); c.translate(-60*f,420*f*f); c.rotate(-50*f); R(c,-150,-92,300,262,14,'ffffff',7); txt(c,str(i),0,132,220,'2a1f6a'); c.restore()
        c.restore()
    s.prop(cal,'screen'); [s.sfx(.02+i*(D-.25)/7,'paper_unfold',-4) for i in range(1,7)]; s.sfx(0,'clock_ticks',2); s.sfx(D-.9,'heartbeat',4); a=s.project(-1.5,2.62,1.26); s.cam(0,a[0]+60,a[1]+10,1.45); s.cam(0,a[0],a[1],2.1,dur=D,ease='lin')
@shot('D12','d08-0.08')
def _(s):   # down below, right now
    D=s.dur; W0=s.T; n=W0('d08:part'); q=W0('d08:down')-.05; frozen(s,blur=5,nadia=False); y=tumc(s,(.0,-.65,0),yaw=0,emo='grin'); y.do(-1,dur=.01,lean=10,R=(20,8,26,'peace',0)); y.do(q,dur=.18,ease='back',R=(10,-16,38,'point',0),L=(10,-16,38,'point',0),look=(0,-.7),lean=18); [y.do(q+.2+.17*i,dur=.1,R=(10,-16-(8 if i%2==0 else 0),38,'point',0),L=(10,-16-(8 if i%2==0 else 0),38,'point',0)) for i in range(6)]; y.do(W0('d08:right'),dur=.15,look=(0,0),emo='happy')
    def f(c,t):
        u=back(clamp((t-.02)/.32),1.3); c.save(); c.translate(960,915+(1-u)*420); c.scale(1,1); R(c,-620,-92,1240,184,80,'ffffff',9); c.drawCircle(-520,0,58,fill('ffc53a')); im=sprite(12,'rest','happy',0); c.save(); p=sk.Path(); p.addCircle(-520,0,58); c.clipPath(p,True); c.drawImageRect(im,sk.Rect.MakeXYWH(-520-150,-78,300,290)); c.restore(); c.drawCircle(-520,0,58,stroke(INK,7))
        g=clamp((t-.25)/(n+.25-.25)); [c.drawRoundRect(sk.Rect.MakeXYWH(-420+x,-20,w*clamp(g*3-i),40),20,20,fill('b9b3dc')) for i,(x,w) in enumerate(((0,150),(175,110)))] 
        k=pop(t,n+.28,.25,2.6); c.save(); c.translate(-60,0); c.scale(k,k); txt(c,'2',0,48,136,'e8385a'); c.restore() if k>0 else c.restore(); c.drawRect(sk.Rect.MakeXYWH(-10,-44,8,88),fill('2a1f6a',1 if int(t*3)%2 else .1)); z=1+.12*max(0,math.sin((t-n-.4)*12))*(t>n+.4); c.save(); c.translate(530,0); c.scale(z,z); c.drawCircle(0,0,60,fill('5b6ff0')); c.drawCircle(0,0,60,stroke(INK,7)); c.drawPath(poly([(-22,-28),(34,0),(-22,28),(-10,0)]),fill('ffffff')); c.restore(); c.restore()
    s.prop(f,'screen'); [s.sfx(.25+.07*i,'phone_typing',-5) for i in range(int((n+.1)/.07))]; s.sfx(n+.28,'pop',2); s.sfx(W0('d08:now')-.05,'message_send',2); p=y.bone('head',0,(0,-16,20))[1:]; s.cam(0,p[0],p[1]+170,1.15); s.cam(0,p[0],p[1]+150,1.28,dur=D)
@shot('D13','d09-0.06')
def _(s):   # what would you buy first
    D=s.dur; W0=s.T; frozen(s,blur=6,nadia=False); y=tumc(s,(.0,-.45,0),yaw=0,emo='curious'); b=W0('d09:buy'); e=W0('d09:eyes'); y.do(-1,dur=.01,pose='chin'); T_=[W0('d09:first')-.35,W0('d09:first')+.05,b-.05,b+.35]; [y.do(k,dur=.18,look=l) for k,l in zip(T_,((-.8,.3),(.8,.3),(-.7,.7),(.7,.7)))]; y.do(e-.1,dur=.2,emo='grin',look=(0,0),pose='shrug'); flutter(s,y,e+.25,6,.12,g=-9); hd=y.bone('head',0,(0,0,20))[1:]
    I=[(-560,120,lambda c,t:(c.translate(0,18),headph(c,.95))),(560,120,lambda c,t:(c.translate(0,92),boba(c,t,7.2))),(-400,-225,lambda c,t:(c.translate(0,58),bikep(c,1.9,ped=t*200))),(400,-225,lambda c,t:(c.translate(0,48),sofa(c,1.35)))]
    def f(c,t):
        for k,(x,yy,d) in zip(T_,I): q=pop(t,k,.3,1.9)*(1+.03*math.sin(t*3+x)); c.save(); c.translate(960,470); bubble(c,x,yy+8*math.sin(t*2+x),165,q,'ffffff',(-x*.34,70)); c.translate(x,yy+8*math.sin(t*2+x)); c.scale(q,q); d(c,t) if q>0 else None; c.restore()
    s.prop(f,'screen'); [s.sfx(k,'pop',-2+i) for i,k in enumerate(T_)]; s.cam(0,hd[0],hd[1]+60,1.2); s.cam(0,hd[0],hd[1]+40,1.32,dur=D)
