import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
DS=(-1.34,1.74,0); MS=(-1.34,2.58,0); TS=(1.40,2.05,0); YP=(-.10,3.02,0); SH=.50
FD=(-.10,1.93,.795)
def desk5(s,dad='warm',mom='warm',tell='warm',you='happy',fold=True,who='dmty',mst=False):
    """dad and mom left of the desk, the teller right, she stands behind it"""
    A={}
    if 'm' in who: A['m']=s.actor('mom',MS,yaw=62,emo=mom,sit=SH,order=1,gl=1)
    if 'd' in who: A['d']=s.actor('dad',DS,yaw=66,emo=dad,sit=SH,order=3)
    if 't' in who: A['t']=s.actor('tell',TS,yaw=-66,emo=tell,sit=SH,order=2)
    if 'y' in who: A['y']=you3(s,YP,1,yaw=0,emo=you,order=0); A['y'].do(-1,dur=.01,R=(-2,-26,24,'flat',0),L=(-2,-26,24,'flat',0))
    for k,a in A.items():
        if k!='y': a.do(-1,dur=.01,R=(-2,-24,24,'flat',0),L=(-2,-24,24,'flat',0))
    if fold: decalz(s,*FD,lambda c,t:folderp(c,t,.98),0,'front')
    return A
@shot('C01','c01-0.18')
def _(s):   # a month in one breath: sun and moon race over the window
    s.plate('morn_wide'); D=s.dur; W0=s.T; e=W0('c01:you')-.1; n=3.; k=lambda t:smooth(t/e)*n; night=lambda t:.5-.5*math.cos(k(t)*math.tau); dark(s,lambda t:.72*night(t)); y=s.actor('tum',(.55,2.05,0),yaw=-30,emo='happy',order=3,cast='tumz'); y.hold(-1,'L',phb(1.5)); y.do(-1,dur=.01,L=(-6,-8,30,'grip',0),R=(2,-24,22,'relax',0),look=(.1,-.6),hpitch=6); flutter(s,y,.05,int(D/.15),.15,False); ts=[.05+.15*i for i in range(int(D/.15))]; coinpop(s,lambda t:y.bone('head',t,(0,34,10))[1:3],ts,r=20,up=150)
    W_=[s.project(-.98,3.3,z) for z in(1.95,)][0]; wx,wy=s.project(-.86,3.35,1.62)
    def sky(c,t):
        q=(k(t)*2)%1; sunny=int(k(t)*2+.5)%2==0; x=wx-150+300*q; y_=wy+40-150*math.sin(q*math.pi); c.save(); c.clipRect(sk.Rect.MakeLTRB(wx-128,wy-170,wx+132,wy+150)); (suni(c,x,y_,26,t) if night(t)<.5 else mooni(c,x,y_,26)); c.restore()
    s.prop(sky,'screen' if 0 else 'back'); [s.sfx(e*i/5,'whoosh_soft',-13) for i in range(5)]; s.sfx(0,'clock_ticks',-4); [s.sfx(t,'coin_ding',-17) for t in ts[::3]]; x=s.project(.1,2.4,1.1); s.cam(0,.5,.5,1.05); s.cam(0,x[0],x[1],1.35,dur=D)
@shot('C02','c01:you-0.12')
def _(s):   # six hundred thousand
    D=s.dur; W0=s.T; k=W0('c01:six')-.02; e=W0('c01:thousand')+.15; f=scr_bank(lambda t:lerp(589200,600000,smooth((t+.1)/(e+.1))),99,80)
    s.plate('morn_wide',blur=16,fg=False); phoneh(s,f,x=985,y=560,k=1.02,ang=-5,grip_y=190,zoom=((0,0,1.0,0,0),(k-.1,.6,1.42,0,-150),(k+.6,1.4,1.5,0,-150))); [s.sfx(.05+.08*i,'pop',-16) for i in range(int(e/.08))]; s.sfx(e,'coin_ding',0); s.sfx(e,'bell',-15); confetti(s,e,960,210,80); s.shake(e,8,.3); s.cam(0,.5,.5,1.2)
@shot('C03','c02-0.14')
def _(s):   # meet me at the bank
    s.plate('bank_ext'); D=s.dur; W0=s.T; y=you3(s,(60.55,-3.15,0),1,yaw=-28,emo='happy',order=2); y.do(-1,dur=.01,pose='rest'); d=s.actor('dad',(57.2,-4.6,0),yaw=70,emo='curious',order=4); m=s.actor('mom',(56.6,-4.1,0),yaw=70,emo='curious',order=3,gl=1); d.walk(-.2,D+.2,(59.6,-3.9,0)); m.walk(-.25,D+.2,(59.0,-3.3,0)); k=W0('c02:parents')-.15; y.do(k,dur=.25,pose='wave',emo='grin'); y.wob(k+.2,k+1.1,'hroll',5,3); z=W0('c02:bank')-.15; y.do(z,dur=.3,R=(10,8,24,'open',0),yaw=-60) if 0 else None; d.do(W0('c02:meet'),dur=.3,look=(.4,.6),hpitch=-6); s.sfx(0,'birds_day',-4); s.sfx(0,'footsteps_walk',-5); x=s.project(59.6,-3.3,1.2); s.cam(0,.5,.5,1.02); s.cam(0,x[0],x[1]-20,1.25,dur=D)
@shot('C04','c03-0.14')
def _(s):   # dad sits down across from the teller
    s.plate('bdesk_wide'); D=s.dur; W0=s.T; A=desk5(s,'curious','curious','warm','happy',who='mty'); k=W0('c03:sits')-.05; d=s.actor('dad',(-1.30,1.60,0),yaw=66,emo='curious',order=3); d.do(-1,dur=.01,R=(-2,-26,22,'relax',0),L=(-2,-26,22,'relax',0)); d.do(k-.1,dur=.3,lean=16,crouch=.16); e=s.actor('dad',DS,yaw=66,emo='curious',sit=SH,order=3,alpha=0) if 0 else s.actor('dad',DS,yaw=66,emo='curious',sit=SH,order=3); e.do(-1,dur=.01,alpha=0,lean=15,R=(-2,-26,22,'relax',0),L=(-2,-26,22,'relax',0)); d.do(k+.2,dur=.01,alpha=0); e.do(k+.2,dur=.01,alpha=1); e.do(k+.22,dur=.35,lean=2,R=(-2,-24,24,'flat',0),L=(-2,-24,24,'flat',0)); s.sfx(k+.40,'seat_creak',0); s.sfx(k+.38,'thump',-8); s.sfx(0,'hospital_hum',-14); A['t'].do(W0('c03:teller')-.2,dur=.25,hroll=5,emo='happy'); A['t'].nod(W0('c03:teller'),1,7); x=s.project(0,2.2,1.15); s.cam(0,.5,.5,1.05); s.cam(0,x[0],x[1]-10,1.35,dur=D)
@shot('C05','c03:spots-0.16')
def _(s):   # his eyes drop to the desk
    s.plate('bdesk_par',blur=.5); D=s.dur; W0=s.T; A=desk5(s,'curious','warm',who='dm'); d,m=A['d'],A['m']; [a.do(-1,dur=.01,yaw=44 if a is d else 40,hyaw=6) for a in(d,m)]; k=W0('c03:spots')-.02; d.do(k,dur=.18,look=(.35,-.7),hpitch=9); d.do(k+.25,dur=.3,emo='worried',lean=10,mopen=0); s.sfx(k+.2,'pop',-8); hcam(s,d,1.05,1.3,dy=(70,50),dx=(50,20))
@shot('C06','c03:house-0.10')
def _(s):   # the mortgage folder
    s.plate('bdesk_top'); D=s.dur; W0=s.T; decalz(s,-.08,1.98,.795,lambda c,t:folderp(c,t,1.25),-8,'front'); x=s.project(-.08,1.98,.795); s.cam(0,x[0]+60,x[1]-30,1.15,rot=-2); s.cam(0,x[0],x[1],1.85,dur=D,ease='out'); s.sfx(.1,'dong_low',-10); s.sfx(0,'heartbeat',-5)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[sk.Color(30,16,90,0),sk.Color(30,16,90,0),sk.Color(30,16,90,int(190*smooth(t/1.2)))],[0,.42,1]))),'screen')
def pale(s,a,k,d=.7):
    """the colour runs out of his face: blue shadow with fine lines from the hairline down"""
    def f(c,t):
        u=smooth((t-k)/d)
        if u<=0: return
        p0=a.bone('head',t,(0,23,8)); pc=a.bone('head',t,(0,0,0)); px=a.bone('head',t,(24,0,0)); py=a.bone('head',t,(0,24,0)); r=math.hypot(py[1]-pc[1],py[2]-pc[2]); cx,cy=pc[1],pc[2]; an=math.degrees(math.atan2(py[1]-pc[1],-(py[2]-pc[2]))); c.save(); c.translate(cx,cy); c.rotate(an); q=sk.Path(); q.addCircle(0,0,r*.985); c.clipPath(q,True); h=r*(.15+.75*u); c.drawRect(sk.Rect.MakeLTRB(-r*1.1,-r*1.1,r*1.1,r*1.1),sk.Paint(Color4f=sk.Color4f(.74,.86,1.,.0+.55*u),BlendMode=sk.BlendMode.kMultiply)); c.drawRect(sk.Rect.MakeLTRB(-r*1.1,-r*1.1,r*1.1,-r*.2+h*.6),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kMultiply,Shader=sk.GradientShader.MakeLinear([(0,-r),(0,-r*.2+h*.6)],[sk.Color(86,110,200,int(230*u)),sk.Color(255,255,255,0)])))
        [c.drawLine(x*r,-r,x*r,-r*.55+h*(.55+.25*math.sin(i*2.7)),stroke('3a4a9a',r*.022,.75*u)) for i,x in enumerate(np.linspace(-.78,.78,12))]; c.restore()
    s.prop(f,'front')
@shot('C07','c04-0.12')
def _(s):   # completely pale
    s.plate('bdesk_par',blur=4); D=s.dur; W0=s.T; A=desk5(s,'worried','warm',who='d',fold=False); d=A['d']; d.do(-1,dur=.01,yaw=34,hyaw=-4,look=(.2,-.5),hpitch=7,lean=8,mopen=0); k=W0('c04:goes'); d.do(k,dur=.3,emo='scared',mopen=.1,eye=1.2,look=(.1,-.2),hpitch=2); pale(s,d,k,.8); d.tremble(k+.2,D,.5); s.sfx(k,'sad_hit',-9); hcam(s,d,1.35,1.8,dy=(40,15))
@shot('C08','c05-0.12')
def _(s):   # wait... did we miss a payment?
    s.plate('bdesk_par',blur=1); D=s.dur; W0=s.T; A=desk5(s,'scared','curious',who='dm'); d,m=A['d'],A['m']; [a.do(-1,dur=.01,yaw=44 if a is d else 40) for a in(d,m)]; pale(s,d,-3,.5); d.do(-1,dur=.01,look=(.4,.1),hyaw=8); k=W0('c05:miss')-.1; d.do(W0('c05:did')-.1,dur=.25,lean=13,R=(4,-6,32,'open',0),L=(4,-8,30,'open',0),hroll=-4); m.do(k,dur=.25,hyaw=-26,hpitch=6,look=(-.5,-.2),emo='shock',mopen=.05); d.wob(.2,D,'hroll',2,3); x=s.project(-1.34,2.05,1.2); s.cam(0,x[0]+40,x[1]-20,1.1); s.cam(0,x[0]+40,x[1]-30,1.32,dur=D)
def tcu(s,emo='warm',blur=1,**k):
    s.plate('bdesk_tel',blur=blur); a=s.actor('tell',TS,yaw=-36,emo=emo,sit=SH,order=2); a.do(-1,dur=.01,R=(-4,-22,28,'flat',0),L=(-4,-22,28,'flat',0),look=(-.2,0)); decalz(s,*FD,lambda c,t:folderp(c,t,.98),0,'front'); return a
@shot('C09','c06-0.14')
def _(s):   # the teller opens the file
    D=s.dur; W0=s.T; a=tcu(s,'warm'); k=W0('c06:hundred')-.1; a.do(.1,dur=.3,R=(-12,-18,36,'flat',0),lean=7); a.do(k,dur=.3,L=(10,-4,30,'open',0),hroll=5,emo='happy'); hcam(s,a,1.05,1.3,dy=(70,50)); s.sfx(.15,'paper_unfold',-6)
@shot('C10','c06:fourteen-0.14')
def _(s):   # 114,000 left on the house
    s.plate('bdesk_top',blur=1); D=s.dur; W0=s.T; k=.12; decalz(s,-.08,1.98,.795,lambda c,t:openf(c,t,114000,k),-6,'front'); x=s.project(-.08,1.98,.795); s.cam(0,x[0]+20,x[1],1.45); s.cam(0,x[0],x[1],1.72,dur=D); s.sfx(k,'pop',-4)
    h=s.project(.28,2.10,.80); s.prop(lambda c,t:bighand(c,s.getlight(t),h[0]+215+8*math.sin(t*4),h[1]+215,10.5,238,'point','L',sleeve='ffffff'),'top')
def openf(c,t,v,k=0,paid=None,s=1.5):
    """the folder lies open: house on the left page, the debt on the right"""
    c.save(); c.scale(s,s); c.drawRoundRect(sk.Rect.MakeXYWH(-23,-13,48,30),2,2,fill('1a1040',.35,blur=1.6)); R(c,-24,-15,48,30,2,'f0b04a',1.1); R(c,-22,-13.5,21.4,27,.8,'ffffff',.7); R(c,.6,-13.5,21.4,27,.8,'ffffff',.7); c.save(); c.translate(-11.4,1); c.scale(.72,.72); g=paid is not None and t>paid; w=poly([(-9,0),(-9,11),(9,11),(9,0)]); c.drawPath(w,stroke(INK,2)); c.drawPath(w,fill('fff6e6')); p=poly([(-12.5,1),(0,-10),(12.5,1)]); c.drawPath(p,stroke(INK,2)); c.drawPath(p,fill('35b56c' if g else 'e2574c')); R(c,-2.4,4,4.8,7,.6,'3f8a94',.9); R(c,4.2,2.8,3,3,.4,'ffe08a' if g else '8fd0f4',.7); R(c,-7.2,2.8,3,3,.4,'ffe08a' if g else '8fd0f4',.7); c.restore()
    z=pop(t,k,.25,1.6); c.save(); c.translate(11.3,-1); c.scale(max(.01,z),max(.01,z)); txt(c,f'${int(v(t) if callable(v) else v):,}',0,1.6,3.8,'35a05c' if g else 'e8385a'); c.restore(); bars(c,3,-10.5,(13,9),1.2,'c9cde4',2.4); bars(c,3,5,(15,11,13),1.1,'dfe2f2',2.3)
    if g:
        z=max(.01,1+1.6*(1-smooth((t-paid)/.12))); c.save(); c.translate(11.4,5.2); c.rotate(-12); c.scale(z,z); q=poly([(-5,0),(-1.4,3.8),(6,-4.8)],False); c.drawCircle(0,0,8.2,stroke('35b56c',1.5)); c.drawPath(q,stroke('35b56c',2.5)); c.restore()
    c.restore()
@shot('C11','c07-0.14')
def _(s):   # she smiles
    D=s.dur; a=tcu(s,'warm',4); a.do(.15,dur=.35,emo='happy',hroll=7,smile=.9,look=(-.3,.1)); hcam(s,a,1.5,1.7,dy=(20,10)); g=a.bone('head',0,(20,14,14)); s.prop(lambda c,t:PR.sparkle(c,g[1]+60,g[2]-50,40*pop(t,.45,.2,2.)*(1-smooth((t-.8)/.2)),1,'fff3b0') if t>.45 else None,'front'); s.sfx(.45,'magic_shimmer',-13)
@shot('C12','c08-0.18')
def _(s):   # your daughter: every head turns to her
    s.plate('bdesk_mid'); D=s.dur; W0=s.T; A=desk5(s,'scared','worried','happy','smug'); d,m,t_,y=[A[k] for k in 'dmty']; k=W0('c08:daughter')-.1; t_.do(k-.1,dur=.3,L=(14,4,34,'open',0),R=(-2,-22,26,'flat',0),hyaw=-4,lean=5); d.do(k+.15,dur=.25,hyaw=-52,hpitch=-8,look=(-.4,.5),emo='shock',mopen=0); m.do(k+.22,dur=.25,hyaw=-44,hpitch=-8,look=(-.4,.5),emo='shock',mopen=0); y.do(k+.45,dur=.3,pose='wave',emo='grin',hroll=6); x=s.project(0,2.5,1.25); s.cam(0,x[0],x[1]+30,1.05); s.cam(0,x[0],x[1]+10,1.28,dur=D); s.sfx(k+.2,'whoosh_soft',-11)
@shot('C13','c08:paid-0.12')
def _(s):   # paid. every last cent
    s.plate('bdesk_top',blur=1); D=s.dur; W0=s.T; k=W0('c08:cent')+.05; decalz(s,-.08,1.98,.795,lambda c,t:openf(c,t,lambda t:114000*(1-smooth((t-.05)/(k-.12))),-3,k),-6,'front'); x=s.project(-.08,1.98,.795); s.cam(0,x[0]-20,x[1],1.5); s.cam(0,x[0],x[1],1.75,dur=D); s.cam(k,x[0],x[1],1.85,dur=.12,ease='out') if 0 else None; [s.sfx(.05+.07*i,'pop',-15) for i in range(int((k-.1)/.07))]; s.sfx(k+.02,'thump',-1); s.sfx(k+.05,'coin_ding',-5); s.shake(k+.05,10,.25); confetti(s,k+.05,960,520,40)
@shot('C14','c08:hour-0.14')
def _(s):   # an hour ago. she just shrugs
    s.plate('bdesk_mid',blur=2); D=s.dur; W0=s.T; y=you3(s,YP,1,yaw=0,emo='smug',order=0); y.do(.05,dur=.3,pose='shrug',emo='grin',hroll=7); y.do(.75,dur=.25,pose='hips',emo='warm',hroll=-4); hcam(s,y,1.7,2.0,dy=(70,50)); s.sfx(.1,'pop',-8)
@shot('C15','c09-0.14')
def _(s):   # mom's mouth drops open
    s.plate('bdesk_par',blur=3); D=s.dur; W0=s.T; m=s.actor('mom',MS,yaw=18,emo='shock',sit=SH,order=1,gl=1); m.mcap=1.; m.do(-1,dur=.01,mopen=0,look=(.3,.2),R=(-2,-24,24,'flat',0),L=(-2,-24,24,'flat',0)); k=W0('c09:drops')-.08; m.do(k,dur=.28,mopen=.85,mw=.9,eye=1.25,browh=9,hpitch=-3); m.do(k+.15,dur=.25,gly=-5); m.tremble(k+.3,D,.4); s.sfx(k,'slide',-9); s.sfx(k+.2,'crowd_gasp',-15); hcam(s,m,1.5,1.95,dy=(40,25))
def hugp(s,z=(1.,1.3),sq=0.,emo='wow'):
    """mom has come round the desk and squeezes her"""
    y=you3(s,(.14,3.02,0),1,yaw=12,emo=emo,order=0); m=s.actor('mom',(-.42,3.04,0),yaw=62,emo='happycry',order=1,gl=1); m.do(-1,dur=.01,lean=7,hroll=10,hpitch=6,tear=1); m.touch(-1,'R',lambda t:y.bone('neck',t,(15,-15,13)),.01,'flat'); m.touch(-1,'L',lambda t:y.bone('neck',t,(16,-7,11)),.01,'flat'); y.do(-1,dur=.01,R=(6,-34,10,'open',0),L=(10,-32,10,'open',0),sh=3+sq,hroll=-6); return y,m
@shot('C16','c10-0.12')
def _(s):   # both arms
    s.plate('bdesk_mid'); D=s.dur; W0=s.T; k=W0('c10:wraps')-.05; d=s.actor('dad',DS,yaw=66,emo='wow',sit=SH,order=3); d.do(-1,dur=.01,R=(-2,-24,24,'flat',0),L=(-2,-24,24,'flat',0),hyaw=-44,hpitch=-6,look=(-.4,.4)); t_=s.actor('tell',TS,yaw=-66,emo='warm',sit=SH,order=2); t_.do(-1,dur=.01,pose='clasp',hyaw=30,look=(.4,.4)); decalz(s,*FD,lambda c,t:folderp(c,t,.98),0,'front')
    y=you3(s,(-.02,3.02,0),1,yaw=-10,emo='grin',order=0); m=s.actor('mom',(-1.25,2.95,0),yaw=75,emo='happycry',order=1,gl=1); m.do(-1,dur=.01,pose='reach',tear=1); m.do(-.05,dur=k+.2,at=(-.44,3.04,0),lean=10); m.touch(k,'R',lambda t:y.bone('neck',t,(15,-15,13)),.22,'flat'); m.touch(k,'L',lambda t:y.bone('neck',t,(16,-7,11)),.22,'flat'); y.do(k+.12,dur=.12,lean=-3,sway=3,hroll=-8,emo='wow',yaw=10,sh=5); m.wob(k+.3,D,'sway',1.5,1.6); y.wob(k+.3,D,'sway',1.5,1.6); s.sfx(0,'whoosh_soft',-7); s.sfx(k+.1,'sigh_cloth',2); s.shake(k+.12,8,.25); x=s.project(-.15,2.9,1.3); s.cam(0,x[0],x[1]+40,1.05); s.cam(0,x[0],x[1]+10,1.55,dur=D)
@shot('C17','c10:tight-0.16')
def _(s):   # air!
    s.plate('bdesk_mid',blur=3); D=s.dur; W0=s.T; y,m=hugp(s,sq=4,emo='nervous'); y.mcap=.4; k=W0('c10:barely')-.1; y.do(.05,dur=.2,eye=1.25,mopen=.0,browh=8); y.do(k,dur=.3,emo='scared',mopen=.18,look=(.1,.6),hpitch=-8); y.tremble(.1,D,.8); m.wob(0,D,'lean',2,2.6); [y.blink(q,'RL',.04,.03,.05) for q in(k+.5,k+.75)]; s.sfx(.05,'metalsqueeze' if 0 else 'sigh_cloth',-1); s.sfx(k,'breath',-1); x=y.bone('neck',0,(0,12,0))[1:]; s.cam(0,x[0]-60,x[1]-20,1.7); s.cam(0,x[0]-40,x[1]-30,2.1,dur=D)
@shot('C18','c11-0.12')
def _(s):   # dad wipes his eyes
    s.plate('bdesk_par',blur=3); D=s.dur; W0=s.T; d=s.actor('dad',DS,yaw=24,emo='happycry',sit=SH,order=3); d.do(-1,dur=.01,tear=1,look=(-.1,-.2),L=(-2,-24,24,'flat',0),hpitch=5); k=W0('c11:wipes')-.15; d.touch(k,'R',lambda t:d.bone('head',t,(-9+18*smooth((t-k-.35)/.5)+1.5*math.sin(t*16),-3,23)),.28,'fist'); d.blink(k+.1,'RL',.08,.75,.12); d.do(k+.3,dur=.3,hroll=-6); d.touch(W0('c11:eyes')+.3,'R',None,.3); d.sob(0,k+1.1,.7); s.sfx(k+.1,'sigh_cloth',-6); s.sfx(.05,'breath',-5); hcam(s,d,1.3,1.5,dy=(60,45))
@shot('C19','c11:clears-0.14')
def _(s):   # ahem
    s.plate('bdesk_par',blur=1); D=s.dur; W0=s.T; d=s.actor('dad',DS,yaw=36,emo='warm',sit=SH,order=3); d.do(-1,dur=.01,L=(-2,-24,24,'flat',0),look=(.1,-.1)); d.touch(.0,'R',lambda t:d.bone('head',t,(3,-14,25)),.22,'fist'); d.do(.1,dur=.15,emo='closed',hpitch=8,lean=6); [d.do(.22+.24*i,dur=.09,hpitch=13,sh=4) or d.do(.32+.24*i,dur=.11,hpitch=6,sh=0) for i in range(2)]; d.touch(.78,'R',None,.25); d.do(.8,dur=.2,emo='smug',hpitch=0,lean=-3,hroll=5); s.sfx(.2,'breath',-4); s.sfx(.25,'thump',-15); hcam(s,d,1.2,1.35,dy=(80,65))
@shot('C20','c12-0.10')
def _(s):   # so...
    s.plate('bdesk_par',blur=2); D=s.dur; W0=s.T; d=s.actor('dad',DS,yaw=22,emo='smug',sit=SH,order=3); d.do(-1,dur=.01,pose='chin',hroll=6,look=(-.1,.2)); k=W0('c12:how')-.14; d.do(k-.5,dur=.3,look=(.1,.4),browh=6) if k>.7 else None; hcam(s,d,1.4,1.55,dy=(50,40))
@shot('C21','c12:how-0.10')
def _(s):   # how many bottles of eye drops did that take?
    s.plate('bdesk_mid'); D=s.dur; W0=s.T; d=s.actor('dad',DS,yaw=58,emo='smug',sit=SH,order=3); d.do(-1,dur=.01,R=(-2,-24,24,'flat',0),L=(8,-4,32,'open',0),hyaw=-34,hpitch=-5,look=(-.4,.4),lean=5); m=s.actor('mom',(-.62,3.04,0),yaw=30,emo='laugh',order=1,gl=1); y=you3(s,(-.02,3.02,0),1,yaw=-14,emo='happy',order=0); m.touch(-1,'L',lambda t:y.bone('neck',t,(-12,-3,12)),.01,'flat'); t_=s.actor('tell',TS,yaw=-66,emo='happy',sit=SH,order=2); t_.do(-1,dur=.01,pose='clasp',hyaw=8); decalz(s,*FD,lambda c,t:folderp(c,t,.98),0,'front'); k=W0('c12:drops')-.1; y.do(.5,dur=.2,look=(-.5,-.2)); y.do(k,dur=.25,emo='laugh',hpitch=-6); y.laugh(k,D+.5); m.laugh(k+.1,D+.5); t_.laugh(k+.2,D+.5,.7); d.do(W0('c12:bottles')-.1,dur=.2,L=(6,0,34,'pinch',0)); x=s.project(-.45,2.5,1.2); s.cam(0,x[0],x[1]+10,1.15); s.cam(0,x[0]+20,x[1],1.4,dur=D); s.sfx(k+.15,'crowd_laugh',-22)
@shot('C22','c13-0.14')
def _(s):   # out comes the phone
    s.plate('bdesk_mid',blur=1); D=s.dur; W0=s.T; y=you3(s,(-.15,3.02,0),1,yaw=-22,emo='smug',order=0); d=s.actor('dad',(-.98,3.0,0),yaw=42,emo='curious',order=1); d.do(-1,dur=.01,hyaw=10,pose='rest'); k=W0('c13:pull')-.1; y.do(-1,dur=.01,R=(4,-44,12,'fist',0),L=(0,-26,20,'relax',0)); y.hold(k+.08,'R',phb(1.5)); y.do(k+.08,dur=.3,R=(-4,-6,32,'grip',0),emo='grin'); z=W0('c13:show')-.1; y.do(z,dur=.3,R=(-16,-2,30,'grip',0),look=(-.5,0)); d.do(z+.05,dur=.35,lean=14,hpitch=6,look=(.5,-.3)); s.sfx(k,'sigh_cloth',-4); s.sfx(k+.2,'pop',-9); x=s.project(-.5,3.0,1.4); s.cam(0,x[0],x[1]+30,1.45); s.cam(0,x[0],x[1]+20,1.75,dur=D)
def shelfpic(c,t,W_,H_,z=1.,n=15):
    """photo of the shelf, W_ x H_ around 0,0"""
    p=next(p for p in(f'{W5}/plates/shelf_row.png',f'{W5}/build/b/shelf_row.png') if os.path.exists(p))
    if p not in _SH: _SH[p]=load(p)
    im=_SH[p]; k=max(W_/im.width(),H_/im.height())*z; w,h=im.width()*k,im.height()*k; c.save(); c.clipRect(sk.Rect.MakeXYWH(-W_/2,-H_/2,W_,H_)); c.translate(0,-h*.075); c.drawImageRect(im,sk.Rect.MakeXYWH(-w/2,-h/2,w,h),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); r=w/1920.
    for i in range(n): c.save(); c.translate((-690+i*1380/(n-1))*.93*r+6*r,(560-540)*r*1.06); dropb(c,7.4*r,0,i); c.restore()
    c.restore()
_SH={}; W5=os.path.expanduser('~/glassgirl/films/blink5')
@shot('C23','c13:photo-0.16')
def _(s):   # the photo
    s.plate('bdesk_mid',blur=16,fg=False); D=s.dur; W0=s.T
    def q(c,t):
        u=back(clamp((t+.1)/.28),1.2); c.save(); c.translate(960+5*math.sin(t*1.7),560+800*(1-u)+6*math.sin(t*2.1)); c.rotate(-3+1.5*math.sin(t*1.1)); z=1.0+.10*t; c.scale(z,z); bighand(c,CL,-560,350,23,-28,'grip',side='L',sleeve='fff0dc',cuff='2a2740'); R(c,-640,-330,1280,660,64,'2b2f63',12); c.save(); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-604,-298,604,298),40,40),True); shelfpic(c,t,1208,596,1.0); c.drawPath(poly([(200,-298),(420,-298),(60,298),(-160,298)]),fill('ffffff',.07)); c.restore(); c.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(-604,-298,604,298),40,40),stroke(INK,6)); c.drawCircle(-622,0,7,fill('8fd0ff'))
        for j,y in enumerate((130,214,296)): g_=limb([(-688,y+14),(-640,y),(-572,y+4)],[33,33,28]); c.drawPath(g_,stroke(INK,15)); c.drawPath(g_,fill('ffffff'))
        c.restore()
    s.prop(q,'screen'); s.sfx(0,'whoosh_soft',-9); s.sfx(.2,'pop',-7); s.cam(0,.5,.5,1.2)
def bx(i,n=15): return -.72+1.44*i/(n-1)
def bottles(s,fn=None,n=15,sc=.93,layer='mid'):
    """15 drop bottles on the shelf. fn(i,t) -> (dx, dz, rotation)"""
    for i in range(n):
        def f(c,t,i=i):
            dx,dz,r=fn(i,t) if fn else (0,0,0); x,y=s.project(bx(i)+dx,.08,1.205+dz); k=s.ppm(bx(i),.08,1.2)/100*sc; c.save(); c.translate(x,y)
            if abs(r)<2 and abs(dz)<.01: c.drawOval(sk.Rect.MakeLTRB(-6*k,-1.5*k,8*k,1.8*k),fill('3a2a4a',.35,blur=k*.9))
            if abs(r)>=2: c.translate(0,-9*k); c.rotate(r); c.translate(0,9*k)
            dropb(c,k,0,i); c.restore()
        s.prop(f,layer)
@shot('C24','c14-0.14')
def _(s):   # fifteen empty bottles
    s.plate('shelf_row'); D=s.dur; W0=s.T; bottles(s,lambda i,t:(0,-.0+.10*max(0,1-clamp((t-.03*i+.1)/.14)) if 0 else 0,1.6*math.sin(t*14+i)*math.exp(-5*max(0,t-.06*i))*(t>.06*i))); [s.sfx(.06*i,'clink',-13+(i%3)) for i in range(0,15,2)]; a=s.project(bx(1),.08,1.33); b=s.project(bx(12.6),.08,1.33); s.cam(0,a[0]+150,a[1],2.1); s.cam(.1,b[0]-120,b[1],2.1,dur=D-.1); k=W0('c14:fifteen')-.05; s.prop(lambda c,t:otxt(c,'15',1560,300,190*max(.01,pop(t,k+.1,.28,1.9))) if t>k+.1 and 0 else None,'screen')
@shot('C25','c14:lined-0.14')
def _(s):   # lined up like bowling pins
    s.plate('shelf_row'); D=s.dur; W0=s.T; k=W0('c14:pins')-.10; v=3.6; hit=lambda i:k+(bx(i)+.86)/v
    def fn(i,t):
        u=t-hit(i)
        if u<0: return (0,0,0)
        g=random.Random(i*5); vx,vz,w=g.uniform(.5,1.5),g.uniform(.9,1.9),g.uniform(300,760)*g.choice((1,1,-1)); return (vx*u,vz*u-4.9*u*u,w*u)
    bottles(s,fn)
    def ball(c,t):
        X=-1.75+v*(t-k)+.89; x,y=s.project(X,.06,1.205); r=s.ppm(0,.06,1.2)*.085
        if X<-1.9: return
        c.save(); c.translate(x,y-r); c.rotate(math.degrees((t-k)*v/.085)); c.drawCircle(0,0,r,stroke(INK,r*.14)); c.drawCircle(0,0,r,fill('ff4f3d')); [c.drawCircle(a*r,b*r,r*.11,fill(INK)) for a,b in((-.15,-.5),(.18,-.55),(.02,-.24))]; c.restore(); c.drawOval(sk.Rect.MakeLTRB(x-r*.6,y-r*1.75,x-r*.05,y-r*1.45),fill('ffffff',.8))
    s.prop(ball,'mid'); s.sfx(max(0,k-.55),'skates_roll',-4); s.sfx(k,'clang',-9); [s.sfx(hit(i),'clink',-4-(i%3)) for i in range(0,15,2)]; s.shake(k+.02,13,.4); x=s.project(0,.08,1.34); s.cam(0,x[0],x[1],1.38); s.cam(0,x[0],x[1]-10,1.2,dur=D)
