import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def glare(s,a=.16,x=-1.9,layer='mid'):
    """light sliding over the shop window (over the things behind the glass)"""
    def f(c,t):
        A=[s.project(*q) for q in((-3.66,-.02,.46),(-.14,-.02,.46),(-.14,-.02,2.72),(-3.66,-.02,2.72))]; c.save(); c.clipPath(poly(A),True); w=A[1][0]-A[0][0]; h=A[0][1]-A[3][1]
        for u,ww in((.18,.10),(.34,.04),(.72,.07)): X=A[0][0]+w*((u+.03*t)%1); c.drawPath(poly([(X,A[0][1]),(X+w*ww,A[0][1]),(X+w*ww+h*.5,A[3][1]),(X+h*.5,A[3][1])]),fill('ffffff',a))
        c.restore()
    s.prop(f,layer)
WJ=(-1.95,.70,1.42)
def window_(s,tag='$480',layer='back',**k): jackw(s,WJ,.74,layer,1,0,tag,1.15,**k); glare(s,.13,layer=layer)
@shot('C01','c01-0.14')
def _(s):   # the next afternoon, downtown
    s.plate('bout_ext'); D=s.dur; window_(s); n=nad(s,(-3.7,-1.3,0),yaw=70,emo='happy',order=1); y=s.actor('tum',(-4.7,-1.45,0),yaw=70,emo='happy',order=2); n.walk(-.3,D+.3,(-.9,-1.25,0)); y.walk(-.3,D+.3,(-2.0,-1.45,0)); n.do(.6,dur=.3,hyaw=-50,emo='wow'); s.sfx(0,'birds_day',-8); s.sfx(.05,'footsteps_walk',-3); s.sfx(.2,'car_pass',-16)
    def wp(c,t):
        u=t/.35
        if u<1: c.save(); c.translate(1920*1.3*u-300,0); c.drawPath(poly([(0,0),(2600,0),(2400,1080),(-200,1080)]),fill('ffc93f')); c.restore()
    s.prop(wp,'screen'); s.sfx(0,'whoosh_soft',-4); s.cam(0,.42,.48,1.04); s.cam(0,.44,.54,1.3,dur=D)
@shot('C02','c02-0.12')
def _(s):   # Nadia points through the glass
    s.plate('bout_win'); D=s.dur; W0=s.T; p_=W0('c02:points')-.05; window_(s); n=nad(s,(-.74,-.36,0),yaw=-40,emo='wow',order=2); y=s.actor('tum',(-2.84,-.40,0),yaw=40,emo='curious',order=1); y.do(-1,dur=.01,pose='pockets',look='nadia'); n.do(-1,dur=.01,pose='hips'); n.do(p_,dur=.2,ease='back',R=(34,-2,26,'point',0),L=(4,-33,3,'fist',0),lean=10,side=6); n.do(p_+.3,dur=.2,emo='grin'); y.do(p_+.25,dur=.25,yaw=70,hyaw=20,emo='wow',mopen=0,look=(.6,.2)); s.sfx(p_+.1,'clink',-3); a=s.project(-1.95,-.3,1.25); s.cam(0,a[0]+30,a[1]+40,1.01); s.cam(0,a[0]+40,a[1]+20,1.09,dur=D)
@shot('C03','c02:luxury-0.10')
def _(s):   # the jacket, lit like a saint
    s.plate('bout_win',blur=3); D=s.dur; W0=s.T; window_(s,None); h=W0('c02:shiny')-.1; j=s.project(*WJ); s.prop(lambda c,t:rays(s,j[0],j[1],t) if 0 else shine(c,j[0],j[1]-40,620*(1+.05*math.sin(t*3)),.55*smooth((t-h)/.4),(255,235,170)),'back'); rays(s,j[0],j[1],0) if 0 else None
    def ry(c,t):
        a=.34*smooth((t-h)/.4)
        for i in range(14): q=i*.4488+t*.25; c.drawPath(poly([j[:2],(j[0]+math.cos(q)*1500,j[1]+math.sin(q)*1500),(j[0]+math.cos(q+.16)*1500,j[1]+math.sin(q+.16)*1500)]),fill('ffe9a0',a)) if a>0 else None
    s.props.insert(0,('back',ry,-1,1e9)); s.sfx(h,'magic_shimmer',0); s.cam(0,j[0]+30,j[1]-180,2.3); s.cam(0,j[0]+20,j[1]+20,1.55,dur=D)
@shot('C04','c02:four-0.16')
def _(s):   # four hundred and eighty dollars
    s.plate('bout_win',blur=12); D=s.dur; W0=s.T; k=.14; j=s.project(*WJ); kk=s.ppm(*WJ)*.74/220
    def f(c,t):
        c.save(); c.translate(j[0],j[1]); c.scale(kk*1.0,kk*1.0); jackd(c,1.,1); c.restore(); u=back(clamp((t-k+.14)/.2),2.); c.save(); c.translate(j[0]+kk*112,j[1]-kk*62-300*(1-u)); tagd(c,t,99,'$480','',kk*1.12,1.3,1,40); c.restore()
    s.prop(f,'mid'); s.sfx(k,'clink',2); s.sfx(k+.05,'coin_ding',-2); s.sfx(W0('c02:designer'),'sigh_cloth',-4); s.shake(k,6,.25); s.cam(0,j[0]+kk*80,j[1]+20,2.5); s.cam(0,j[0]+kk*60,j[1]+10,1.9,dur=D)
@shot('C05','c03-0.10')
def _(s):   # here's the dare
    s.plate('bout_mat',blur=4); D=s.dur; W0=s.T; z=W0('c03:zero')-.05; d=W0('c03:dare')-.05; n=nad(s,(1.75,-1.35,0),yaw=-10,emo='smug',order=2); n.do(-1,dur=.01,pose='crossed',lean=4); n.do(d,dur=.16,ease='back',R=(12,2,36,'point',0),L=(4,-33,3,'fist',0),lean=14,emo='determined'); n.do(W0('c03:walk'),dur=.2,R=(30,-2,14,'flat',0),hroll=6,lean=2,emo='curious'); n.do(z,dur=.16,ease='back',R=(13,6,30,'pinch',0),hroll=0,lean=10,emo='grin'); n.wob(z,D,'hroll',5,2.5); s.sfx(d,'pop',-5); s.sfx(z,'sad_hit',-8); q=lambda t:n.bone('wrR',t,(4,16,8))[1:3]
    def o(c,t):
        k=pop(t,z,.25,2.2)
        if k>0: x,yy=q(t); c.save(); c.translate(x-40,yy-150); c.scale(k,k); R(c,-130,-76,260,152,40,'ffffff',11); c.drawPath(poly([(10,70),(56,70),(48,116)]),fill('ffffff')); txt(c,'$0',0,44,120,'e8385a'); c.restore()
    s.prop(o,'front'); p=n.bone('head',0,(0,-12,20))[1:]; s.cam(0,p[0]-20,p[1]+60,1.3); s.cam(0,p[0]-60,p[1]+10,1.6,dur=D)
@shot('C06','c04-0.12')
def _(s):   # no way out
    s.plate('bout_mat',blur=1.5); D=s.dur; W0=s.T; b=W0('c04:leave')-.10; y=s.actor('tum',(1.12,-.85,0),yaw=50,emo='nervous',order=2); n=nad(s,(2.14,-.85,0),yaw=-48,emo='smug',order=1); y.do(-1,dur=.01,look='nadia',sweat=0); n.do(-1,dur=.01,look='tum',pose='hips'); n.do(b,dur=.16,R=(30,2,20,'flat',0),L=(30,2,20,'flat',0),emo='determined',lean=8); n.do(W0('c04:buy')-.05,dur=.16,ease='back',R=(10,-2,40,'point',0),L=(4,-33,3,'fist',0),lean=18,emo='grin'); y.do(b+.1,dur=.14,lean=-9,emo='shock',mopen=0); y.do(W0('c04:buy')+.1,dur=.2,emo='determined',lean=6,R=(6,-20,14,'fist',0),L=(6,-20,14,'fist',0)); s.sfx(b,'whoosh_soft',0); s.sfx(W0('c04:buy')+.1,'gulp',0); a=s.project(1.62,-.85,1.16); s.cam(0,a[0],a[1]+20,1.2); s.cam(0,a[0],a[1],1.35,dur=D)
@shot('C07','c05-0.10')
def _(s):   # feet on the doormat
    s.plate('bout_ext',blur=2); D=s.dur; y=s.actor('tum',(.75,-.80,0),yaw=60,emo='determined',order=2); y.walk(-.25,.5,(1.6,-.66,0),turn=4); y.do(.5,dur=.2,emo='determined'); y.hold(.4,'R',phb(1.5)); y.do(.6,dur=.3,R=(-8,-10,30,'grip',0),L=(-8,-16,30,'relax',0),look=(0,-.5),hpitch=8); s.sfx(.15,'footsteps_walk',-1); s.sfx(.48,'thump',-4); s.prop(lambda c,t:dust(c,*s.project(1.6,-.7,0),t-.48,30,7),'front'); a=s.project(1.55,-.66,.22); b=s.project(1.6,-.66,1.08); s.cam(0,a[0]-60,a[1],3.0); s.cam(.45,a[0],a[1],3.1,dur=.1); s.cam(.72,b[0],b[1],2.7,dur=.7); s.cam(1.45,b[0],b[1],2.85,dur=max(.1,D-1.45))
@shot('C08','c05:transfer-0.10')
def _(s):   # every last cent goes to mum
    D=s.dur; W0=s.T; a=.25; b=W0('c05:account')+.15; cph(s,'bout_mat',scr_send(410,a,b,b+.12,14),k=.98,ang=-6,zoom=((0,0,1.0,0,0),(a,b-a,1.25,0,60,'lin'),(b,.25,1.5,0,-90))); [s.sfx(a+.05+i*(b-a)/14,'coin_ding',-8-.3*i) for i in range(14)]; s.sfx(b+.12,'message_send',1); s.sfx(a,'slip_whistle',-12); s.cam(0,.48,.5,1.3)
@shot('C09','c05:mom-0.04')
def _(s):   # whoosh: bills fly to mum
    D=s.dur; W0=s.T; cph(s,'bout_mat',scr_send(410,-2,-1,-.5),k=1.,ang=-6,zoom=((0,0,1.5,0,110),(0,D,1.8,0,150))); s.sfx(.05,'magic_shimmer',-5); s.prop(lambda c,t:[(c.save(),c.translate(985+math.cos(i*.7)*(160+700*((t*1.1+i*.13)%1)),640+math.sin(i*.7)*(160+500*((t*1.1+i*.13)%1))),c.scale(1.2,1.2),PR.heart(c,26*(1-((t*1.1+i*.13)%1)),'ff6b8f',5),c.restore()) for i in range(9)],'screen'); s.cam(0,.48,.5,1.3)
@shot('C10','c06-0.14')
def _(s):   # Nadia checks
    s.plate('bout_mat',blur=3); D=s.dur; W0=s.T; z=.45; y=s.actor('tum',(1.15,-.95,0),yaw=24,emo='smug',order=1); n=nad(s,(1.95,-1.05,0),yaw=-42,emo='suspicious',order=2); y.do(-1,dur=.01,R=(2,-12,34,'grip',0),L=(4,-33,3,'fist',0),look='nadia'); y.hold(-1,'R',phb(1.5)); sc=lambda t:y.bone('wrR',t,(0,6,6)); n.do(-1,dur=.01,lean=14,look=(-.6,-.5),hpitch=8); n.touch(.1,'R',lambda t:('px',sc(t)[1]+70,sc(t)[2]-20,30),.2,'point'); n.do(z-.15,dur=.15,emo='wow',mopen=0,hpitch=0,look=(-.6,-.3)); s.sfx(.15,'sigh_cloth',-3); a=s.project(1.55,-1.0,1.16); s.cam(0,a[0],a[1]+10,1.5); s.cam(0,a[0]-10,a[1]+10,1.8,dur=D)
@shot('C11','c06:your-0.05')
def _(s):   # $0.00
    D=s.dur
    def f(c,t): scr_bank(lambda q:0,-9,99)(c,t); c.drawRoundRect(sk.Rect.MakeXYWH(-170,-276,340,210),34,34,fill('5a46b8')); k=1+.25*math.exp(-9*t); c.save(); c.translate(0,-171); c.scale(k,k); txt(c,'$0.00',4,38,88,'2a1f6a',.5,1,.45); txt(c,'$0.00',0,32,88); c.restore()
    cph(s,'bout_mat',f,k=1.,ang=-5,zoom=((0,0,1.5,0,-120),(0,D,1.75,0,-150,'lin'))); s.sfx(.05,'sad_hit',-5); s.sfx(.05,'thump',0); s.shake(.05,8,.3); s.cam(0,.5,.5,1.3)
@shot('C12','c07-0.12')
def _(s):   # one... two... bzzt
    s.plate('bout_mat',blur=3); D=s.dur; W0=s.T; k=W0('c07:mom')-.05; y=s.actor('tum',(1.15,-.95,0),yaw=20,emo='smug',order=1); n=nad(s,(1.95,-1.05,0),yaw=-30,emo='smug',order=2); y.do(-1,dur=.01,R=(-2,-10,32,'grip',0),L=(4,-33,3,'fist',0),look=(.5,0)); y.hold(-1,'R',phb(1.5)); [n.do(k0,dur=.14,L=(33,4,14,sh,0),hroll=h) for k0,sh,h in((W0('c07:two')-.15,'point',3),(W0('c07:seconds')-.1,'peace',-3))]; y.wob(k,k+.5,'sway',.9,17); y.do(k+.05,dur=.14,emo='shock',mopen=0,look=(0,-.6),hpitch=8); n.do(k+.12,dur=.15,emo='shock',mopen=0,look=(-.7,-.4)); pp=lambda t:y.bone('wrR',t,(0,6,8))[1:3]; buzzl(s,pp,k,k+.5,120,'front'); s.sfx(k,'phone_buzz',3); s.sfx(k,'message_send',-2); a=s.project(1.55,-1.0,1.16); s.cam(0,a[0],a[1]+10,1.55); s.cam(0,a[0]-50,a[1]+20,1.95,dur=D)
@shot('C13','c08-0.12')
def _(s):   # sweetheart...
    s.plate('kit_mom',blur=3); D=s.dur; W0=s.T; g=W0('c08:four')-.05; m=s.actor('mom',(.60,1.72,0),yaw=-14,emo='curious',order=2); m.hold(-1,'R',phb(1.5)); m.do(-1,dur=.01,R=(-8,-8,30,'grip',0),L=(-4,-16,28,'relax',0),look=(-.1,-.5),hpitch=7); m.do(g,dur=.14,emo='shock',mopen=.2,look=(0,-.5),lean=-5,L=(16,6,22,'open',0)); q=m.bone('head',0,(0,0,20))[1:]
    def f(c,t):
        k=pop(t,g,.25,2.); 
        if k>0: c.save(); c.translate(q[0]-590,q[1]-60+8*math.sin(t*5)); c.scale(k,k); R(c,-230,-120,460,240,60,'ffffff',12); c.drawPath(poly([(190,40),(290,70),(190,90)]),fill('ffffff')); txt(c,'+$410',0,46,124,'2fa85a'); c.restore()
    s.prop(f,'front'); s.sfx(g,'coin_ding',2); s.sfx(g,'pop',0); s.cam(0,q[0]-120,q[1]+110,1.35); s.cam(g-.05,q[0]-290,q[1]+80,1.25,dur=.3); s.cam(g+.3,q[0]-290,q[1]+80,1.36,dur=D-g)
@shot('C14','c08:did#2-0.10')
def _(s):   # ...did you rob a piggy bank?!
    s.plate('kit_mom',blur=8); D=s.dur; W0=s.T; h=W0('c08:piggy')+.12; m=s.actor('mom',(.60,1.72,0),yaw=-6,emo='worried',order=2); m.hold(-1,'R',phb(1.5)); m.do(-1,dur=.01,R=(-8,-8,30,'grip',0),L=(-14,2,22,'flat',0)); m.do(h,dur=.12,emo='shock',mopen=.4,lean=-6); q=m.bone('head',0,(0,0,20))[1:]; X,Y=q[0]-600,q[1]-50
    def f(c,t):
        k=back(clamp((t-.02)/.25),1.6); bubble(c,X,Y,300,k,'ffffff',(300,120)); 
        if k<=.2: return
        c.save(); c.translate(X,Y+30); c.scale(k*1.5,k*1.5); u=max(0,t-h)
        if u<=0: piggy(c,1.+.02*math.sin(t*30),t); c.save(); c.translate(95,-150); a=-50+70*smooth((t-h+.16)/.16) if t>h-.16 else -50-14*smooth((t-.2)/.3); c.translate(20,130); c.rotate(a+20); c.translate(0,-130); hammer(c,.8); c.restore()
        else:
            for i in range(9): r=min(1,u/.5); an=i*.7; c.save(); c.translate(math.cos(an)*120*r,math.sin(an)*70*r-60*math.sin(r*3.14)+40*r*r); c.rotate(an*60+300*r); c.drawPath(poly([(-20,-14),(18,-20),(24,12),(-10,20)]),stroke(INK,7)); c.drawPath(poly([(-20,-14),(18,-20),(24,12),(-10,20)]),fill('ff9fbf')); c.restore()
            for i in range(14): r=min(1,u/.6); an=i*.45; c.save(); c.translate(math.cos(an)*90*r,math.sin(an)*56*r-90*math.sin(r*3.14)+30*r); c.drawCircle(0,0,14,stroke(INK,5)); c.drawCircle(0,0,14,fill('ffc93f')); c.restore()
            PR.burst(c,0,0,u,r=190,n=12,col='ffd95a')
        c.restore()
    s.prop(f,'front'); s.sfx(.02,'pop',-2); s.sfx(h,'crack1',2); s.sfx(h+.03,'money_thud',0); s.shake(h,10,.3); s.cam(0,q[0]-290,q[1]+70,1.25); s.cam(0,q[0]-290,q[1]+60,1.38,dur=D)
