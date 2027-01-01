import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
NSP=(-1.71,1.80,.545,66)           # the phone on the bedside cabinet
@shot('A01',0.)
def _(s):   # from the ceiling: morning light crawls over her face, one eye gives up first
    s.plate('morn_top'); W0=s.T; o=W0('a01:open'); D=s.dur; hx,hy=s.project(-1.12,2.62,.74); p=490
    y=s.actor('tum',px=(hx+.30*p,hy),ppm=p,yaw=4,emo='sleepclosed',shadow=0,legs=0); y.clipdn=-43; y.do(-1,dur=.01,rot=-90,R=(7,-30,15,'relax',0),L=(-4,-15,20,'relax',0),hroll=9,mopen=.16)
    y.wob(0,o,'bob',.8,.55); y.do(.55,dur=.25,emo='disgust',lid=1,hroll=3); y.do(.55,dur=.3,mopen=0); y.do(o,dur=.28,ease='lin',emo='tired',lid=.74,hroll=0); y.do(o+.55,dur=.18,lid=.86); y.do(o+.8,dur=.5,lid=.56,look=(.1,.1)); y.do(1.9,dur=.5,hroll=-5,L=(8,-34,14,'relax',0))
    flat(s,lambda t:NSP,scr_off,layer='back')
    bx,by=s.project(-1.72,3.2,.6); sun(s,[(bx-130,by-60),(bx+560,by-60),(bx+330,by+900),(bx-300,by+900)],.20,'front'); s.sfx(.1,'birds_day',-4); s.sfx(.5,'sigh_cloth',-6)
    s.cam(0,.36,.46,1.25,rot=-5); s.cam(0,hx-.35*p,hy+20,2.1,dur=D,rot=0)
@shot('A02','a01:stare-0.06')
def _(s):   # through her eyes: the ceiling swims into focus
    s.plate('morn_ceil'); D=s.dur; b=lambda t:0 if t>1.25 else 22*(1-smooth(t/1.2)); ln=Shot.frame
    def soft_(c,t): s.blur=b(t+1/24)
    s.prop(soft_,'back'); op=lambda t:.10+.62*smooth(t/.45)-.50*smooth((t-.62)/.12)+.78*smooth((t-.80)/.35); eyelids(s,op); s.blur=22
    s.cam(0,.47,.50,1.22,rot=3); s.cam(0,.50,.52,1.10,dur=D,rot=0)
@shot('A03','a02:blink-0.12')
def _(s):   # one blink. very close.
    s.plate('morn_top',blur=5); W0=s.T; b=W0('a02:blink')+.05; D=s.dur; hx,hy=s.project(-1.12,2.62,.74); p=490
    y=s.actor('tum',px=(hx+.30*p,hy),ppm=p,yaw=0,emo='tired',look=(0,0),shadow=0,legs=0); y.clipdn=-43; y.do(-1,dur=.01,rot=-90,lid=.34,R=(7,-30,15,'relax',0),L=(8,-34,14,'relax',0)); y.blink(b,'RL',.09,.10,.13); s.sfx(b+.05,'pop',-14)
    a=y.bone('head',0,(0,-3,20))[1:]; s.cam(0,a[0],a[1],4.6,rot=90); s.cam(0,a[0],a[1],5.2,dur=D,ease='lin',rot=90)
@shot('A04','a02:and-0.05')
def _(s):   # the phone wakes up on the cabinet, she turns her head to it
    s.plate('morn_night'); s.hand=.6; W0=s.T; v=W0('a02:vibrates')-.25; e=v+1.15; n=W0('a02:nightstand'); D=s.dur; J=lambda t:(v<t<v+.42 or v+.62<t<e)
    y=abed(s,C=(-1.16,2.62,.62),rot=-86,yaw=26,emo='tired',look=(0,.3)); y.do(-1,dur=.01,R=(7,-34,14,'relax',0),L=(4,-20,20,'relax',0),lid=.45); y.do(v+.15,dur=.18,emo='curious',lid=.2,look=(-.4,-.3)); y.do(v+.30,dur=.45,hyaw=-34,hroll=-12); y.do(v+.9,dur=.3,look=(-.2,-.7),hpitch=10)
    fn=scr_bal(1,v,0,card=False); sc=lambda c,t:fn(c,t) if t>v else scr_off(c,t)
    X=lambda t:(NSP[0]+(.005*math.sin(t*95) if J(t) else 0)+.016*smooth((t-v)/1.1),NSP[1]+(.003*math.sin(t*83) if J(t) else 0),NSP[2],NSP[3]+(2.2*math.sin(t*70) if J(t) else 0)-9*smooth((t-v)/1.1))
    flat(s,X,sc,layer='front',glow=lambda t:.9*(t>v)*(.75+.25*math.sin(t*12))); buzzl(s,lambda t:s.project(*X(t)[:3]),v,v+.42,150,'front'); buzzl(s,lambda t:s.project(*X(t)[:3]),v+.62,e,150,'front'); s.sfx(v,'phone_buzz',5); s.sfx(v+.62,'phone_buzz',5)
    def reach(c,t):    # her hand comes down from above and takes it
        k=smooth((t-n+.10)/.42)
        if k<=0: return
        x,yy=s.project(*X(t)[:3]); bighand(c,s.getlight(t),lerp(x+900,x+120,k),lerp(yy-330,yy-70,k),lerp(15.5,14.5,k),155,shapemix('open','claw',smooth((t-n-.25)/.2)),'R',wrist=-6)
    s.prop(reach,'top'); x,yy=s.project(*NSP[:3]); s.cam(0,.52,.56,1.06); s.cam(.05,x+170,yy-170,1.36,dur=D-.1)
@shot('A05','a03-0.10')
def _(s):   # one dollar
    s.plate('morn_side',blur=14,fg=True); W0=s.T; k=W0('a03:one'); dp=W0('a03:deposited'); f0=scr_bal(1,k+.02,0)
    phoneh(s,f0,x=980,y=570,k=.98,rise=-.12,ang=-8,zoom=((0,0,1.0,0,0),(0,0,1.16,0,-60,'lin'))); ding(s,k+.02,4); s.shake(k+.05,7,.25); s.cam(0,.40,.48,1.25); s.cam(0,.42,.50,1.40,dur=s.dur,ease='lin')
    s.prop(lambda c,t:PR.burst(c,980,330,t-k-.2,r=330,n=14,col='fff3b0'),'screen')
@shot('A06','a04-0.12')
def _(s):   # wait. what?
    s.plate('morn_side'); W0=s.T; w=W0('a04'); q=W0('a05'); D=s.dur
    y=abed(s,rot=-52,yaw=14,emo='curious',look=(-.1,-.5)); y.do(-1,dur=.01,R=(20,-12,30,'grip',0),L=(4,-30,18,'relax',0),lid=.3); y.hold(-1,'R',phb(1.45))
    y.do(w-.05,dur=.12,emo='shock',mopen=0); turn(y,w-.05,-40,.18,e=back); y.do(q-.05,dur=.14,hroll=10,emo='curious',eye=1.2); y.do(q-.05,dur=.2,R=(18,-10,25,'grip',0)); y.do(-1,dur=.01,blush=.1); s.sfx(w-.02,'sigh_cloth',-4)
    a=s.project(-1.45,2.6,1.05); s.cam(0,a[0],a[1],1.45); s.cam(.02,a[0]+10,a[1]-20,1.72,dur=D,ease='lin')
@shot('A07','a06-0.06')
def _(s):   # she rubs one eye, then the other
    s.plate('morn_side'); W0=s.T; e=W0('a06:eyes'); D=s.dur; y=abed(s,rot=-50,yaw=38,emo='tired',look=(.2,0)); y.do(-1,dur=.01,R=(2,-32,20,'grip',0),L=(6,-22,20,'relax',0),lid=.3); y.hold(-1,'R',phb(1.45)); turn(y,.0,-30,.5)
    u=lambda c,sg:(lambda t:y.bone('head',t,(sg*9+2.2*math.sin(t*19)+6,-2+2.0*math.cos(t*19),23)))
    y.touch(.05,'L',u(0,1),.22,'fist'); y.blink(.14,'L',.10,.36,.10); y.do(.2,dur=.2,hroll=10); y.touch(e+.02,'L',None,.25); y.do(e+.02,dur=.2,hroll=-9); y.touch(e+.02,'R',u(0,-1),.20,'fist'); y.hold(e-.05,'R',None); y.blink(e+.10,'R',.10,1.0,.10); s.sfx(.15,'sigh_cloth',-8); s.sfx(e+.1,'sigh_cloth',-8)
    a=s.project(-1.36,2.6,1.12); s.cam(0,a[0],a[1],1.55); s.cam(0,a[0]+14,a[1]-24,1.75,dur=D,ease='lin')
@shot('A08','a06:squint-0.08')
def _(s):   # squinting over the edge of the phone
    s.plate('morn_front',blur=7); W0=s.T; D=s.dur; gl=W0('a06:assume'); g2=W0('a06:glitch')
    y=s.actor('tum',(-1.5,2.62,.06),yaw=-8,emo='suspicious',look=(-.05,-.35),shadow=0,legs=0,order=1); y.clipdn=-43; y.do(-1,dur=.01,R=(-9,-13,31,'grip',0),L=(5,-32,22,'relax',0),lid=.38,low=.5,lean=10,hpitch=6); y.hold(-1,'R',phb(1.5)); y.do(.3,dur=.5,lean=16,lid=.44); y.do(.75,dur=.3,hroll=7); y.tremble(.3,1.0,.3)
    y.do(gl-.35,dur=.2,emo='dry',lean=4,hroll=0); y.wob(gl-.1,gl+.55,'handR' if 0 else 'hroll',3,5); y.do(gl-.1,dur=.12,R=(-2,-10,30,'grip',0)); [y.do(gl+.02+.13*i,dur=.10,R=((-2 if i%2 else -12),-10+(2 if i%2 else -2),30,'grip',14*(1 if i%2 else -1))) for i in range(4)]; [s.sfx(gl+.02+.13*i,'phone_typing',-8) for i in range(2)]
    y.do(g2-.16,dur=.25,emo='bored',pose='shrug',look=(.3,.1)); y.hold(g2-.02,'R',None); y.do(g2+.45,dur=.3,pose='lap')
    A,B=s.project(-1.05,2.35,1.02),s.project(-.55,2.30,.70)     # tossed on to the blanket
    def fl(c,t):
        u=(t-g2+.02)/.42
        if u<0 or u>1.0: return
        x,yy=lerp(A[0],B[0],u),lerp(A[1],B[1],u*u)-150*u*(1-u); c.save(); c.translate(x,yy); c.rotate(-300*u); c.scale(.24+.07*u,(.24+.07*u)*(.5+.5*abs(math.cos(u*5)))); phoneface(c,scr_off,t); c.restore()
    s.prop(fl,'front'); s.sfx(g2+.38,'thump',-12); s.sfx(g2-.05,'whoosh_soft',-8)
    a=s.project(-1.5,2.62,1.24); s.cam(0,a[0],a[1],1.35); s.cam(0,a[0],a[1]-8,1.55,dur=gl-.3); s.cam(gl-.25,a[0],a[1]+40,1.28,dur=.5); s.cam(gl+.3,a[0],a[1]+40,1.36,dur=D-gl,ease='lin')
@shot('A10','a07-0.06')
def _(s):   # until you blink again
    s.plate('morn_front',blur=10); W0=s.T; b=W0('a07:blink')+.02; D=s.dur
    y=s.actor('tum',(-1.5,2.62,.06),yaw=-6,emo='bored',look=(.35,.15),shadow=0,legs=0); y.clipdn=-43; y.do(-1,dur=.01,pose='lap'); y.do(.25,dur=.2,look=(-.2,.05)); y.blink(b,'RL',.08,.07,.11); y.do(b+.25,dur=.15,look=(.1,-.5)); s.sfx(b+.04,'pop',-12); s.sfx(b+.22,'phone_buzz',-2)
    a=s.project(-1.5,2.62,1.30); s.cam(0,a[0],a[1],2.1); s.cam(0,a[0],a[1]-2,2.55,dur=D,ease='lin'); y.do(b+.28,dur=.12,emo='curious')
LP=(-.86,2.45,.735,100)
def lapph(s,n,k,old=None,card=True,jump=1.):
    f=scr_bal(n,k,old,card); P=lambda t:(LP[0],LP[1],LP[2]+jump*.05*max(0,math.sin(clamp((t-k)/.22)*math.pi)),LP[3]+(5*math.sin(t*64)*math.exp(-4*(t-k)) if t>k else 0),0,(4*math.sin(t*50)*math.exp(-4*(t-k)) if t>k else 0)); sc=lambda c,t:f(c,t) if t>k else scr_off(c,t); flat(s,P,sc,L=.25,W_=.132,th=.014,glow=lambda t:.8*smooth((t-k)/.1)); return P
@shot('A11','a07.end-0.02')
def _(s):   # two dollars, on the blanket
    s.plate('morn_lap'); W0=s.T; k=.10; P=lapph(s,2,k); ding(s,k,3); x,y=s.project(*LP[:3]); buzzl(s,lambda t:(x,y),k,k+.45,250); s.shake(k+.05,6,.25); D=s.dur; tw=W0('a08'); s.cam(0,x,y-10,1.45,rot=-3); s.cam(0,x,y+6,1.80,dur=tw+.1,ease='lin',rot=-1); s.cam(tw+.12,x,y+10,2.35,dur=.35); s.cam(tw+.5,x,y+10,2.5,dur=D-tw-.5,ease='lin'); s.prop(lambda c,t:PR.burst(c,x,y-40,t-tw,r=250,n=14,col='fff3b0'),'front')
@shot('A12','a09-0.10')
def _(s):   # bolt upright
    s.plate('morn_side'); W0=s.T; h=W0('a09'); u=W0('a10:straight')-.04; D=s.dur
    y=abed(s,rot=-30,yaw=42,emo='curious',look=(.5,-.5)); y.do(-1,dur=.01,pose='lap',lid=.25); y.do(h-.05,dur=.15,emo='suspicious',look=(.7,-.5)); y.do(h+.35,dur=.25,look=(0,.1)); turn(y,u-.28,-38,.24); turn(y,u,8,.16,C=(-1.30,2.62,.64),e=lambda k:k*k*(3-2*k)); turn(y,u+.16,-2,.30,e=lambda k:back(k,1.2)); y.do(u,dur=.1,emo='shock',mopen=0,L=(10,-26,20,'open',0),R=(10,-26,20,'open',0)); y.do(u+.45,dur=.4,pose='lap')
    flat(s,lambda t:(-.72,2.34,.70,96,0,0),scr_bal(2,-3,card=False),layer='front',L=.20); s.sfx(u-.02,'whoosh_fast',-1); s.sfx(u+.12,'seat_creak',0); s.sfx(u+.02,'sigh_cloth',0); s.shake(u+.12,12,.35)
    s.prop(lambda c,t:dust(c,*s.project(-1.35,2.2,.62),t-u-.1,130,9,'ffffff'),'front'); a=s.project(-1.36,2.6,1.0); s.cam(0,a[0],a[1],1.50); s.cam(u-.02,a[0]+80,a[1]-20,1.16,dur=.20,ease='out'); s.cam(u+.3,a[0]+80,a[1]-20,1.24,dur=D-u,ease='lin')
@shot('A13','a10:staring-0.08')
def _(s):   # wide-eyed
    s.plate('morn_front',blur=3); D=s.dur; y=stare(s); y.do(-1,dur=.01,eye=1.1); y.do(.25,dur=.25,ease='back',eye=1.22,browh=10,sh=3); s.sfx(.3,'boing',-14); a=s.project(-1.5,2.62,1.18); s.cam(0,a[0],a[1]+30,1.12); s.cam(0,a[0],a[1]-20,1.60,dur=D); y.tremble(.8,D,.25)
@shot('A14','a10:without-0.06')
def _(s):   # the wall in front of her: clock, mirror, door. nothing moves but the clock.
    s.plate('morn_wall'); D=s.dur; y=s.actor('tum',(-1.35,2.50,.06),yaw=-88 if 0 else 176,emo='blank',shadow=0,legs=0,look=(0,0)); y.clipdn=-43; y.do(-1,dur=.01,pose='lap'); clockh(s,'morn_wall',lambda t:int(t*1.)*6.); s.sfx(.25,'clock_ticks',2); x,yy=s.project(2.25,1.70,1.72); s.cam(0,.46,.52,1.04); s.cam(0,lerp(.46*PW,x,.55),lerp(.52*PH,yy,.5),1.42,dur=D)
def clockh(s,plate,sec,layer='back',big=1.):
    """hands of the wall clock, ten past seven; sec(t) in degrees"""
    X,Y,Z=s.mark('clock') if 'clock' in s.meta['marks'] else (2.26,1.70,1.72); P=lambda a,r:s.project(X,Y-math.sin(math.radians(a))*r,Z+math.cos(math.radians(a))*r)
    def f(c,t):
        p=s.ppm(X,Y,Z)
        for a,L,w,col in((215,.062,.0115,'2a2440'),(60,.094,.009,'2a2440'),(sec(t),.108,.0042,'e8392e')):
            A,B=P(a+180,.018 if col!='e8392e' else .03),P(a,L); c.drawPath(poly([(A[0]+p*.004,A[1]+p*.005),(B[0]+p*.004,B[1]+p*.005)],False),stroke('3a2a60',p*w,.28)); c.drawPath(poly([A,B],False),stroke(col,p*w))
        x,y=P(0,0); c.drawCircle(x,y,p*.010,fill('e8392e')); c.drawCircle(x,y,p*.0045,fill('ffffff'))
    s.prop(f,layer)
def tick(t0,a0,n,hz=1.):
    def f(t):
        k=max(0,(t-t0)*hz); i=min(n,math.floor(k)+1) if t>t0 else 0; u=clamp((k-math.floor(k))/.16) if k<n else 1; return a0+6*(i-1+back(u,2.4)) if i>0 else a0
    return f
@shot('A15','a11-0.10')
def _(s):   # five seconds
    s.plate('morn_clock'); D=s.dur; clockh(s,'morn_clock',tick(.06,0,9,4.)); x,y=s.project(*s.mark('clock')); [s.sfx(.06+.25*i,'clink',-15) for i in range(5)]; s.sfx(0,'clock_ticks',4); s.cam(0,x,y,1.20,rot=-2); s.cam(0,x,y,1.62,dur=D,ease='lin',rot=0)
@shot('A16','a12-0.08')
def _(s):   # ten seconds
    s.plate('morn_front',blur=6); D=s.dur; y=stare(s,sweat=.9,wob=.5); y.do(-1,dur=.01,red=.25,browh=9); y.do(0,dur=D,ease='lin',red=.7); y.tremble(0,D,.7); y.wob(0,D,'hroll',1.0,9); y.do(.5,dur=.5,smile=-.5,mw=.7); a=s.project(-1.5,2.62,1.27); s.cam(0,a[0],a[1],1.55); s.cam(0,a[0],a[1]-6,2.05,dur=D,ease='lin'); s.sfx(.1,'heartbeat',2)
@shot('A17','b01:eyes-0.10')
def _(s):   # the eye burns
    s.plate('morn_front',blur=12); D=s.dur; y=stare(s,sweat=.0); y.do(-1,dur=.01,red=.6,eye=1.2,gloss=.35,browh=8,browa=3); y.do(0,dur=D,ease='lin',red=1.,gloss=1.); y.wob(0,D,'eye',.035,7); y.wob(0,D,'browh',.8,9); y.wob(.2,D,'hyaw',.5,10); p=y.bone('head',0,(8.4,0,20)); s.hand=2.; s.cam(0,p[1],p[2]-4,4.1); s.cam(0,p[1],p[2]-4,5.0,dur=D,ease='lin'); s.sfx(.0,'heartbeat',5); s.sfx(.3,'metalsqueeze',-16)
