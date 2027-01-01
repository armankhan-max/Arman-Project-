import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
W5=os.path.expanduser('~/glassgirl/films/blink5'); HS=(1.05,2.28,.18); SP=dict(speaker='HOST')
_CC={}
def cineimg(shut):
    """her face in the front row, for screens"""
    if shut not in _CC:
        sf=sk.Surface(960,600); c=sf.getCanvas(); im=load(next(p for p in(f'{W5}/plates/cine_cu.png',f'{W5}/build/b/cine_cu.png') if os.path.exists(p))); c.drawImageRect(im,sk.Rect.MakeXYWH(-60,-10,1100,1100*im.height()/im.width()),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.drawImageRect(face_('tum','closed' if shut else 'grin',480),sk.Rect.MakeXYWH(480-250,90,500,484)); _CC[shut]=sf.makeImageSnapshot()
    return _CC[shut]
def clip2(c,t,W_=640,H_=400):
    """the clip: blinking in rhythm, notes around her"""
    im=cineimg((t%.45)>.27); c.save(); c.clipRect(sk.Rect.MakeWH(W_,H_)); c.translate(W_/2,H_/2); c.rotate(5*math.sin(t*math.pi/.45)); z=W_/960*1.18; c.scale(z,z); c.drawImage(im,-480,-300,sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.restore()
    for i in range(6):
        u=(t*.7+i/6)%1; x=W_*(.10 if i%2 else .88)+18*math.sin(u*8+i); y=H_*(1.02-1.0*u); z=W_/640*1.3; col=('ffd25a','7fe0d0','ff9fd0')[i%3]; c.save(); c.translate(x,y); c.rotate(12*math.sin(t*6+i)); c.scale(z,z)
        for P_ in(stroke(INK,12),stroke(col,5.5)): c.drawPath(poly([(9,10),(9,-26),(26,-20)],False),P_)
        c.drawOval(sk.Rect.MakeLTRB(-9,3,11,18),stroke(INK,7)); c.drawOval(sk.Rect.MakeLTRB(-9,3,11,18),fill(col)); c.restore()
    c.drawRoundRect(sk.Rect.MakeXYWH(26,H_-34,W_-52,9),4,4,fill('ffffff',.4)); c.drawRoundRect(sk.Rect.MakeXYWH(26,H_-34,(W_-52)*((t*.16+.2)%1),9),4,4,fill('ff4f5f'))
def tab2(c,t,W_=640,H_=400):
    R(c,-W_/2-26,-H_/2-26,W_+52,H_+52,30,'2b2f63',9); c.save(); c.translate(-W_/2,-H_/2); c.clipRect(sk.Rect.MakeWH(W_,H_)); clip2(c,t,W_,H_); c.restore(); c.drawRect(sk.Rect.MakeXYWH(-W_/2,-H_/2,W_,H_),stroke(INK,5)); c.drawPath(poly([(W_*.10,-H_/2),(W_*.26,-H_/2),(-W_*.02,H_/2),(-W_*.18,H_/2)]),fill('ffffff',.08))
def desk(s,emo='grin',yaw=0,plate='talk_desk',**k):
    s.plate(plate,**k); h=s.actor('host',HS,yaw=yaw,emo=emo,order=1,**SP); h.do(-1,dur=.01,R=(-6,-22,28,'flat',0),L=(-6,-22,28,'flat',0)); return h
@shot('E01','e01-0.16')
def _(s):   # the next day the clip is everywhere
    s.plate('cine_cu',blur=16,fg=False); D=s.dur
    def f(c,t):
        u=back(clamp((t+.1)/.3),1.1); c.save(); c.translate(960,545+900*(1-u)+5*math.sin(t*2)); c.rotate(-2+1.5*math.sin(t*1.2)); z=1.30+.07*t; c.scale(z,z); tab2(c,t); c.restore(); v=int(lerp(310000,9400000,clamp(t/1.3)**2)); c.save(); eyei(c,760,972,38); otxt(c,f'{v:,}',820,994,66,'ffffff',0.); c.restore()
    s.prop(f,'screen'); s.prop(lambda c,t:hearts(c,t,16,1560,1040),'screen'); s.prop(lambda c,t:hearts(c,t+.4,14,350,1040,5),'screen'); s.sfx(0,'whoosh_soft',-6); [s.sfx(.2+.14*i,'pop',-13) for i in range(8)]; s.cam(0,.5,.5,1.2)
@shot('E02','e01:ends-0.05')
def _(s):   # and lands on a desk
    s.plate('talk_top'); D=s.dur; k=W=s.T('e01:desk')-.02; P0=(-1.2,2.0); P1=(.78,1.62)
    def f(c,t):
        u=1-(1-clamp((t+.25)/(k+.25)))**3; u=max(u,.18); X,Y=lerp(P0[0],P1[0],u),lerp(P0[1],P1[1],u); decal(s,c,t,X,Y,.999,lambda c,t:(c.scale(.066,.066),tab2(c,t+2)),14-16*u)
    s.prop(f,'mid'); s.sfx(.1,'slide',-3); s.sfx(k-.05,'thump',-1); s.shake(k,6,.2); L=s.getlight(0); a=s.project(1.45,1.35,1.0); s.prop(lambda c,t:bighand(c,CL,a[0]+40+900*(1-smooth((t-k+.28)/.25)),a[1]+30+300*(1-smooth((t-k+.28)/.25)),15,206,'flat',side='L',sleeve='3a3fb0',cuff='ffffff') if t>k-.3 else None,'top'); x=s.project(.85,1.6,1.0); s.cam(0,x[0],x[1],1.15); s.cam(0,x[0],x[1]+10,1.45,dur=D)
def decal(s,c,t,X,Y,Z,fn,rot):
    """flat picture on a table, units cm, follows a moving point"""
    o,a,b=s.project(X,Y,Z),s.project(X+.1,Y,Z),s.project(X,Y+.1,Z); ux,uy=(a[0]-o[0])/10,(a[1]-o[1])/10; vx,vy=-(b[0]-o[0])/10,-(b[1]-o[1])/10; c.save(); c.concat(sk.Matrix.MakeAll(ux,vx,o[0],uy,vy,o[1],0,0,1)); c.rotate(rot); fn(c,t); c.restore()
def applause(s,y=1160,n=10,**k): crowdback(s,n=n,y=y,ppm=330,seed=4,pose=None,phones=0,t0=-2,**k)
@shot('E03','e01:massive-0.14')
def _(s):   # the biggest late show there is
    h=desk(s,'grin',0,'talk_wide'); D=s.dur; k=s.T('e01:host')-.15; h.do(.1,dur=.3,pose='wide',emo='laugh'); h.do(k,dur=.3,pose='wave',emo='grin'); applause(s); s.sfx(0,'crowd_cheer',-9); s.sfx(.05,'drums_neighbor',-17); x=s.project(.9,2.2,1.3); s.cam(0,.5,.5,1.0); s.cam(0,x[0],x[1]+70,1.45,dur=D)
@shot('E04','e02-0.14')
def _(s):   # he dials, live
    h=desk(s,'grin',-6); D=s.dur; W0=s.T; h.do(-1,dur=.01,hpitch=8,look=(0,-.5)); h.hold(-1,'L',phb(1.5)); h.do(-1,dur=.01,L=(-8,-6,32,'grip',0),R=(-14,-4,32,'point',0)); [h.do(.06+.16*i,dur=.07,R=(-16,-8,34,'point',0)) or h.do(.13+.16*i,dur=.07,R=(-14,-3,32,'point',0)) for i in range(3)]; k=W0('e02:live')-.14; h.do(k,dur=.25,pose='phone' if 0 else None) if 0 else None; ear(h,k,d=.25); h.do(k,dur=.25,R=(0,-20,30,'flat',0),hpitch=0,look=(0,.1),emo='smug',hroll=-6); s.sfx(.05,'phone_typing',-4); s.sfx(k+.1,'message_send',-14)
    l=s.project(-.35,2.9,2.05)
    def live(c,t):
        on=t>k+.05; c.save(); c.translate(430,300); z=pop(t,k,.25,1.8) if on else 0; c.scale(max(.01,z),max(.01,z)); c.drawCircle(0,0,120+20*math.sin(t*9),fill('ff2848',.35,blur=40)); R(c,-130,-76,260,152,34,'2b1a3a',12); c.drawCircle(0,0,40,fill('ff3a50')); [c.drawArc(sk.Rect.MakeLTRB(-q,-q,q,q),a,70,False,stroke('ff3a50',12,.5+.5*math.sin(t*9-q*.05))) for q in(64,92) for a in(-35,145)]; c.restore()
    s.prop(live,'screen'); hcam(s,h,1.05,1.3,dy=(70,45),dx=(-60,-60))
@shot('E05','e02:air-0.05')
def _(s):   # her phone rings in the loft
    s.plate('pentn_mid'); D=s.dur; n=nad(s,(-.35,2.66,0),yaw=-44,emo='curious',sit=.46,order=1); y=s.actor('tum',(-1.5,2.66,0),yaw=42,emo='curious',sit=.46,order=2); n.do(-1,dur=.01,pose='lap'); y.do(-1,dur=.01,L=(-4,-8,30,'grip',0),R=(0,-20,24,'relax',0),hpitch=9,look=(.2,-.5)); y.hold(-1,'L',phb(1.5)); buzzl(s,lambda t:y.bone('hand_L',t,(0,4,0))[1:3] if 0 else y.bone('neck',t,(-2,-6,42))[1:3],0,D); y.do(.25,dur=.2,emo='shock',browh=6); n.do(.35,dur=.25,lean=-9,hyaw=-16,emo='shock',look=(-.5,-.3)); s.sfx(0,'phone_buzz',-1); s.sfx(.05,'bell',-17); x=s.project(-.95,2.6,1.05); s.cam(0,x[0],x[1],1.15); s.cam(0,x[0]-40,x[1]-10,1.4,dur=D)
@shot('E06','e02:insane-0.12')
def _(s):   # an insane offer
    h=desk(s,'smug',0,blur=1); D=s.dur; W0=s.T; k=W0('e02:offer')-.1; ear(h); h.do(.05,dur=.3,lean=10,hpitch=4); h.do(k,dur=.25,emo='grin',R=(-4,4,32,'open',0),browh=7); s.sfx(k,'drums_neighbor',-14); hcam(s,h,1.5,1.9,dy=(50,30))
@shot('E07','e03-0.14')
def _(s):   # if you can survive NINETY MINUTES
    h=desk(s,'grin',0,'talk_cu'); D=s.dur; W0=s.T; k=W0('e03:ninety')-.06; ear(h); h.do(-1,dur=.01,lean=6); h.do(W0('e03:survive')-.1,dur=.2,R=(4,8,32,'point',0)); h.do(k,dur=.15,R=(22,14,20,'open',0),emo='laugh')
    def f(c,t):
        z=pop(t,k,.22,2.2)
        if t<k: return
        c.save(); c.translate(1500,330); c.scale(z,z); c.rotate(-3); R(c,-330,-150,660,300,40,'1a1238',16); seg7(c,'90:00',0,-88,176,'ff4a3c'); c.restore()
    s.prop(f,'screen'); s.sfx(k,'dong',-11); s.sfx(k,'thump',-4); s.shake(k,10,.3); x=h.bone('head',0,(0,-8,20))[1:]; s.cam(0,x[0]+60,x[1]+70,1.0); s.cam(0,x[0]+230,x[1]+50,1.12,dur=k+.1)
    s.cam(k+.1,x[0]+230,x[1]+50,1.2,dur=max(.2,D-k-.1))
def clk(c,r,h):
    c.drawCircle(0,0,r,fill('ffffff')); g=sk.Path(); g.moveTo(0,0); g.arcTo(sk.Rect.MakeLTRB(-r*.84,-r*.84,r*.84,r*.84),-90,min(359.9,(h%1)*360),False); g.close(); c.drawPath(g,fill('ffd23f')); c.drawCircle(0,0,r,stroke('2a1f6a',r*.15))
    for a,l,w in((h/12*math.tau,.46,.15),(h*math.tau,.70,.11)): c.drawLine(0,0,math.sin(a)*r*l,-math.cos(a)*r*l,stroke('2a1f6a',r*w))
def openeye(c,x,y,r,t,op=1.,red=0.):
    eyei(c,x,y,r,op)
@shot('E08','e04-0.14')
def _(s):   # an hour and a half, not a single blink
    h=desk(s,'smug',0,'talk_cu'); D=s.dur; W0=s.T; ear(h); h.do(.1,dur=.3,pose='shrug' if 0 else None) if 0 else None; h.do(.05,dur=.3,R=(12,0,28,'open',0),hroll=8,emo='smug'); k=W0('e04:without')-.1; z_=W0('e04:single')-.05; h.do(k,dur=.2,R=(2,12,34,'point',0),hroll=0,emo='suspicious',lean=8); h.wob(k+.2,z_+.3,'sway',2,2.2)
    a=W0('e04:hour')-.05
    def f(c,t):
        if t<k:
            z=pop(t,a,.25,1.9)
            if t>a: c.save(); c.translate(1480,360); c.scale(z,z); clk(c,170,1.5*smooth((t-a-.05)/.7)); c.restore(); otxt(c,'1:30',1480,690,130*min(1,z),'ffd23f')
        else:
            z=pop(t,k,.25,1.6); c.save(); c.translate(1480,400); c.scale(z,z); q=.5+.5*math.sin(t*20); c.drawOval(sk.Rect.MakeLTRB(-330,-230,330,230),fill('ff9fd0',.28,blur=50)); eyei(c,0,0,270,1.15); [c.drawLine(math.cos(r)*(300+12*q),math.sin(r)*(215+12*q),math.cos(r)*(350+12*q),math.sin(r)*(258+12*q),stroke('ffd23f',12)) for r in np.linspace(0,math.tau,15)[:-1]]; c.restore()
    s.prop(f,'screen'); s.sfx(a,'clock_ticks',-3); s.sfx(a,'pop',-8); s.sfx(k,'pop',-6); s.sfx(z_,'heartbeat',-4); x=h.bone('head',0,(0,-8,20))[1:]; s.cam(0,x[0]+220,x[1]+55,1.14); s.cam(0,x[0]+220,x[1]+45,1.26,dur=D)
@shot('E09','e05-0.14')
def _(s):   # he whips out a giant check
    s.plate('talk_wide'); D=s.dur; W0=s.T; h=s.actor('host',(-.15,1.0,.18),yaw=0,emo='grin',order=3,**SP); k=W0('e05:hand')-.05; c_=W0('e05:check')-.05; ear(h); h.do(-1,dur=.01,R=(-2,-34,-14,'grip',0)); h.do(k,dur=.3,R=(-30,-2,26,'grip',0),emo='laugh',lean=-3)
    def f(c,t):
        u=back(clamp((t-k)/.35),1.3)
        if t<k: return
        a=s.project(-.80,.9,.98); p=s.ppm(-.5,.9,1.); z=p/100*1.35/9; c.save(); c.translate(a[0]-60*u+20,a[1]+40*(1-u)); c.rotate(-90*(1-u)-4+1.2*math.sin(t*5)); c.scale(max(.01,u)*1,1); checkd(c,t,z*1.05); c.restore()
    s.prop(f,'front'); applause(s,1185); s.sfx(k,'paper_unfold',-1); s.sfx(k+.1,'whoosh_soft',-6); s.sfx(c_,'crowd_gasp',-9); x=s.project(-.5,1.,1.2); s.cam(0,x[0]+30,x[1]+60,1.25); s.cam(0,x[0],x[1]+50,1.5,dur=D)
@shot('E10','e05:one-0.12')
def _(s):   # one hundred and fifty thousand
    s.plate('talk_desk',blur=12,fg=False); D=s.dur; W0=s.T; k=W0('e05:dollars')-.05
    def f(c,t): u=back(clamp((t+.06)/.3),1.2); c.save(); c.translate(960,540); c.rotate(-3+1.4*math.sin(t*1.9)); z=(.6+.4*u)*(1.42+.06*t)*(1+.06*max(0,1-abs(t-k-.06)/.1)); bighand(c,CL,-330*z*1.4,300*z*1.1,17,-62,'grip',side='L',sleeve='3a3fb0',cuff='ffffff') if 0 else None; checkd(c,t,z); [(c.drawPath(g:=limb([(sx*486*z,y*z+30),(sx*452*z,y*z),(sx*408*z,y*z+6)],[40,40,33]),stroke(INK,17)),c.drawPath(g,fill('ffffff'))) for sx in(-1,1) for y in(-46,20,86)]; c.restore()
    s.prop(f,'screen'); confetti(s,k,960,500,90); s.sfx(0,'crinkle2',-4); s.sfx(k,'coin_ding',0); s.sfx(k,'crowd_cheer',-10); s.shake(k,7,.3); s.cam(0,.5,.5,1.2)
def loft(s,ye='wow',ne='shock',cam='pentn_mid',**k):
    s.plate(cam,**k); n=nad(s,(-.45,2.66,0),yaw=-44,emo=ne,sit=.46,order=1); y=s.actor('tum',(-1.5,2.66,0),yaw=34,emo=ye,sit=.46,order=2); n.do(-1,dur=.01,pose='knees',lean=-6,hyaw=12,look=(-.5,0)); y.do(-1,dur=.01,L=(0,-20,24,'relax',0)); ear(y,side='R'); return y,n
@shot('E11','e06-0.12')
def _(s):   # tighter to the ear
    y,n=loft(s,'shock','shock','pentn_cu'); D=s.dur; W0=s.T; k=W0('e06:tighter')-.1; ear(y,k,'R',.15,4); y.do(k,dur=.2,hroll=-8,sh=3,eye=1.2); s.sfx(k+.05,'sigh_cloth',-3); s.sfx(W0('e06:press'),'heartbeat',-5); hcam(s,y,1.1,1.5,dy=(50,20),dx=(30,10))
@shot('E12','e07-0.12')
def _(s):   # wait... you're gonna pay me
    y,n=loft(s,'suspicious','shock'); D=s.dur; W0=s.T; k=W0("e07:you'")-.1; y.do(-1,dur=.01,lid=.1); y.do(k,dur=.25,emo='wow',L=(10,-2,32,'open',0),lean=6); n.do(k+.1,dur=.3,lean=-16,sway=-6,emo='wow'); [n.do(.9+.34*i,dur=.16,hroll=5*(-1)**i) for i in range(6)]; x=s.project(-1.1,2.6,1.1); s.cam(0,x[0],x[1],1.3); s.cam(0,x[0]-20,x[1]-20,1.6,dur=D)
@shot('E13','e07:hundred-0.12')
def _(s):   # a hundred and fifty grand: dollar signs
    y,n=loft(s,'wow','shock','pentn_cu'); D=s.dur; W0=s.T; k=W0('e07:grand')-.1; y.do(.0,dur=.2,eye=1.25,browh=7); q=random.Random(4); B_=[(q.uniform(0,.5),q.uniform(.42,1)*q.choice((-1,1)),q.uniform(.8,1.3)) for i in range(18)]
    def f(c,t):
        for a,b,v in B_:
            u=(t-a)/1.3
            if 0<u<1: c.save(); c.translate(960+b*900,1150-1250*u*v); c.rotate(b*40+60*math.sin(t*3+b*9)); z=1.2; c.scale(z,z); PR.bill(c,1.,0) if 0 else coinic(c,0,0,44); c.restore()
    s.prop(f,'screen'); s.sfx(.05,'bills_flutter',-2); s.sfx(k,'coin_ding',-3); hcam(s,y,1.35,1.6,dy=(40,20),dx=(40,30))
@shot('E14','e08-0.10')
def _(s):   # to NOT blink. for ninety minutes
    y,n=loft(s,'dry','dry'); D=s.dur; W0=s.T; k=W0('e08:not')-.1; b=W0('e08:blink')-.05; y.blinks=[]; n.blinks=[]; y.do(k,dur=.2,emo='suspicious',L=(8,2,32,'point',0),hroll=6); y.do(W0('e08:ninety')-.1,dur=.25,emo='shock',L=(12,-2,32,'open',0),hroll=-4); n.do(b,dur=.25,hyaw=18,look=(.1,0),emo='blank'); n.blink(b+.35,'RL',.06,.10,.08); n.blink(b+.75,'RL',.06,.10,.08); s.sfx(b+.35,'pop',-8); s.sfx(b+.75,'pop',-8); x=s.project(-1.0,2.6,1.1); s.cam(0,x[0],x[1]-10,1.55); s.cam(0,x[0],x[1]-20,1.72,dur=D)
def xmark(c,r,w,p,col='ff3a50'):
    for i,(a,b) in enumerate((((-r,-r),(r,r)),((r,-r),(-r,r)))):
        u=clamp(p*2-i)
        if u>0: q=(lerp(a[0],b[0],u),lerp(a[1],b[1],u)); c.drawLine(*a,*q,stroke(INK,w*1.6)); c.drawLine(*a,*q,stroke(col,w))
@shot('E15','e09-0.14')
def _(s):   # correct. no sunglasses. no closing your eyes
    h=desk(s,'smug',0,'talk_cu'); D=s.dur; W0=s.T; a=W0('e09:sunglasses')-.3; b=W0('e09:closing')-.3; ear(h); h.nod(W0('e09:correct'),1,10); h.do(a,dur=.2,R=(6,10,32,'point',0),emo='suspicious'); h.do(b,dur=.2,R=(10,12,32,'peace',0)); h.wob(a,D,'sway',2,1.3)
    def f(c,t):
        for k,y_,fn in((a,300,0),(b,720,1)):
            if t<k: continue
            z=pop(t,k,.24,1.9); c.save(); c.translate(1490,y_); c.scale(z,z); c.rotate(-4+8*fn); R(c,-230,-165,460,330,46,'fff6e6',14)
            if not fn: [(R(c,x-82,-58,164,112,44,'241a4e',10),c.drawPath(poly([(x-50,-40),(x-20,-40),(x-54,20),(x-70,20)]),fill('ffffff',.35))) for x in(-92,92)]; c.drawPath(spline([(-22,-22),(0,-34),(22,-22)],False),stroke('241a4e',18))
            else: q=spline([(-150,-20),(-75,44),(0,58),(75,44),(150,-20)],False); c.drawPath(q,stroke('241a4e',24)); [c.drawLine(x,y0,x*1.18,y0+46,stroke('241a4e',18)) for x,y0 in((-118,18),(-62,50),(0,58),(62,50),(118,18))]
            xmark(c,128,30,clamp((t-k-.28)/.22)); c.restore()
    s.prop(f,'screen'); [s.sfx(k,'pop',-5) for k in(a,b)]; [s.sfx(k+.3,'thump',-7) for k in(a,b)]; x=h.bone('head',0,(0,-8,20))[1:]; s.cam(0,x[0]+220,x[1]+60,1.1); s.cam(0,x[0]+220,x[1]+45,1.24,dur=D)
@shot('E16','e10-0.12')
def _(s):   # one blink
    h=desk(s,'suspicious',0,blur=2); D=s.dur; W0=s.T; k=W0('e10:blink')-.02; h.blinks=[]; ear(h); h.do(-1,dur=.01,lean=12,hpitch=5); h.do(.0,dur=.2,R=(2,12,34,'point',0)); h.blink(k,'R',.06,.16,.10); h.do(k+.3,dur=.2,emo='smug'); s.sfx(k+.04,'pop',-3); hcam(s,h,1.6,1.9,dy=(40,20))
@shot('E17','e10:walk-0.12')
def _(s):   # and the check is gone: zero
    s.plate('talk_desk',blur=12,fg=False); D=s.dur; W0=s.T; k=W0('e10:zero')-.06; q=random.Random(8); PX=[(i,j,q.uniform(-1,1),q.uniform(.4,1.1),q.uniform(-400,400)) for i in range(6) for j in range(3)]; fl=.28
    def f(c,t):
        z=1.35
        if t<fl: c.save(); c.translate(960,540); c.rotate(-3); checkd(c,t,z); c.restore(); return
        u=t-fl
        for i,j,a,b,w in PX:
            x0=-450*z+(i+.5)*150*z; y0=-200*z+(j+.5)*133*z; X=x0+(x0*1.1+a*160)*u; Y=y0-420*b*u+1500*u*u; c.save(); c.translate(960+X,540+Y); c.rotate(-3+w*u); c.clipRect(sk.Rect.MakeXYWH(-75*z,-67*z,150*z+1,134*z+1)); c.translate(-x0,-y0); checkd(c,t,z); c.restore()
        if t>k-.05: otxt(c,'$0',960,720,460*pop(t,k-.05,.22,1.9),'ff5a6a')
    s.prop(f,'screen'); s.sfx(fl-.03,'rip_paper',-1); s.sfx(k-.05,'dong_low',-12); s.sfx(k-.05,'thump',-3); s.shake(fl,12,.3); s.cam(0,.5,.5,1.2)
@shot('E18','e10.end+0.20')
def _(s):   # a beat. then the decision
    y,n=loft(s,'determined','nervous','pentn_cu'); D=s.dur; W0=s.T; y.blinks=[]; k=.42; n.do(-1,dur=.01,look=(-.5,0)); y.do(-1,dur=.01,look=(.1,-.3),emo='curious'); y.touch(k-.12,'R',None,.22); y.do(k-.12,dur=.22,R=(-4,-18,24,'grip',0)); y.do(k,dur=.3,emo='determined',look=(.1,.05)); s.sfx(k-.1,'phone_hangup',-5); hcam(s,y,1.25,1.5,dy=(50,25),dx=(40,20))
@shot('E19','e11:cancel-0.14')
def _(s):   # cancel everything
    s.plate('pentn_mid'); D=s.dur; W0=s.T; y=s.actor('tum',(-1.45,2.3,0),yaw=40,emo='determined',order=3); n=nad(s,(-.35,2.66,0),yaw=-30,emo='shock',sit=.46,order=1); y.blinks=[]; k=.12; y.do(-1,dur=.01,pose='hips'); y.do(k,dur=.22,R=(-6,10,34,'point',0) if 0 else (6,6,34,'point',0)); y.hold(-1,'L',phb(1.5)); n.do(-1,dur=.01,R=(-8,-8,30,'grip',0),L=(-8,-8,30,'grip',0),hyaw=-8)
    def cal(c,a=None,h=None,ang=0): c.save(); c.rotate(0); R(c,-15,-22,34,36,3,'ffffff',2.4); R(c,-15,-22,34,8,3,'ff5a48',2.2); [R(c,-11+8*i,-10+8*j,5,5,1,('ffd25a','7fd0ff','ff9fd0')[(i*2+j)%3],.01) for i in range(4) for j in range(3)]; c.restore()
    n.hold(-1,'R',cal); e=W0('e11:everything')-.05; n.do(e,dur=.16,R=(10,30,16,'open',0),L=(10,28,16,'open',0),emo='wow'); n.hold(e+.02,'R',None); hp=n.bone('neck',0,(0,-10,44))[1:3]; pp=s.ppm(-.4,2.5,1.)/100*1.5
    def fly(c,t):
        u=t-e-.02
        if u<0: return
        c.save(); c.translate(hp[0]+260*u,hp[1]-900*u+1500*u*u); c.rotate(-420*u); c.scale(pp,pp); cal(c); c.restore()
        for i in range(7): a=i*.9; v=u-.04*i; (c.save(),c.translate(hp[0]+(i-3)*150*v+40*math.sin(v*6+a),hp[1]-700*v+900*v*v),c.rotate(200*v*(1 if i%2 else -1)),R(c,-22,-26,44,52,4,'ffffff',5),c.restore()) if v>0 else None
    s.prop(fly,'front'); s.sfx(k,'whoosh_fast',-8); s.sfx(e,'rip_paper',-5); s.sfx(e+.1,'bills_flutter',-5); x=s.project(-.95,2.5,1.2); s.cam(0,x[0],x[1],1.2); s.cam(0,x[0],x[1]-20,1.4,dur=D)
@shot('E20',"e11:we'-0.12")
def _(s):   # we're training
    s.plate('pentn_cu',blur=2); D=s.dur; W0=s.T; y=s.actor('tum',(-1.0,2.1,0),yaw=0,emo='determined',order=3); y.blinks=[]; k=.1; y.do(-1,dur=.01,pose='hips'); y.do(k,dur=.18,pose='facepalm' if 0 else 'self',emo='determined',eye=1.15); y.do(W0('e11:training'),dur=.14,R=(-9,-8,24,'fist',0),L=(-9,-10,24,'fist',0),eye=1.35,lid=0,browd=4); s.sfx(W0('e11:training'),'impact' if 0 else 'thump',-2); s.sfx(W0('e11:training')+.02,'dong_low',-13); s.shake(W0('e11:training')+.05,7,.25); hcam(s,y,1.05,1.75,dy=(50,10)); x=0
