import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('B01','b01:nothing-0.10')
def _(s):   # only the eyes move, down to the phone
    s.plate('morn_side'); D=s.dur; y=s.actor('tum',(-1.26,2.62,.08),yaw=40,emo='blank',shadow=0,legs=0,look=(.1,0),sweat=.6); y.clipdn=-43; y.do(-1,dur=.01,pose='lap',eye=1.14,red=.8,browh=6,wob=.4); y.tremble(0,D,.5)
    y.do(.45,dur=.16,look=(.5,-.9)); y.do(1.1,dur=.14,look=(.2,0)); y.do(1.45,dur=.14,look=(.5,-.95)); y.do(1.5,dur=.35,hpitch=8,hroll=4)
    flat(s,lambda t:(-.72,2.34,.72,96),scr_off,layer='front',L=.22,W_=.115); a=s.project(-1.1,2.5,1.10); s.cam(0,a[0],a[1],1.40); s.cam(0,a[0]+40,a[1]+20,1.62,dur=D,ease='lin'); s.sfx(.1,'clock_ticks',1)
@shot('B02','b02-0.08')
def _(s):   # a dark phone. nothing. one bit of fluff drifts by.
    s.plate('morn_lap'); D=s.dur; flat(s,lambda t:LP,scr_off,L=.25,W_=.132,th=.014); x,y=s.project(*LP[:3])
    def fl(c,t):
        u=t/D; px=x-420+760*u; py=y-250+300*u+40*math.sin(t*2.6); c.save(); c.translate(px,py); c.rotate(60*t); [c.drawPath(spline([(0,0),(9*math.cos(i*1.05),9*math.sin(i*1.05)),(20*math.cos(i*1.05+.5),20*math.sin(i*1.05+.5))],False),stroke('ffffff',2.4,.85)) for i in range(6)]; c.restore()
    s.prop(fl,'front'); s.cam(0,x,y-20,1.25,rot=2); s.cam(0,x,y,1.85,dur=D,ease='lin',rot=0); s.sfx(.3,'seat_creak',-12)
@shot('B03','b03-0.10')
def _(s):   # the lids weigh a ton
    s.plate('morn_front',blur=5); D=s.dur; W0=s.T; y=stare(s,sweat=1.,wob=.7); y.do(-1,dur=.01,red=1.,gloss=.8,sh=5,smile=-.6); y.tremble(0,D,1.1); y.wob(0,D,'hroll',1.6,10); l=W0('b03:let')
    y.do(.15,dur=.5,lid=.34,browh=2); y.do(.7,dur=.18,lid=.0,browh=12,eye=1.24); y.do(1.15,dur=.6,lid=.42,browh=3,eye=1.14); y.do(1.85,dur=.16,lid=.05,browh=12,eye=1.22); y.do(l+.05,dur=.5,lid=.45,browh=4,eye=1.1,sh=0,smile=-.2); y.do(l,dur=.4,emo='tired',lid=.45)
    a=s.project(-1.5,2.62,1.25); s.cam(0,a[0],a[1],1.45); s.cam(0,a[0],a[1]-8,2.15,dur=D,ease='lin'); s.sfx(.1,'heartbeat',4); s.sfx(1.3,'heartbeat',6); s.sfx(.2,'metalsqueeze',-14)
@shot('B04','b03:eyelids-0.06')
def _(s):   # they drop ... and snap back open
    s.plate('morn_front',blur=12); D=s.dur; W0=s.T; y=stare(s,emo='tired',eye=1.18); d=W0('b03:drop')-.05; o=W0('b03:snap')+.12; y.do(-1,dur=.01,red=1.,gloss=.9,lid=.40); y.do(0,dur=d,ease='lin',lid=.55); y.do(d,dur=.01,lid=.1); y.blink(d,'RL',.16,max(.1,o-d-.16),.07); y.do(o,dur=.10,emo='shock',mopen=0,eye=1.26,lid=0,red=.35,gloss=.2,browh=12)
    p=y.bone('head',0,(0,-1,20)); s.cam(0,p[1],p[2],3.4); s.cam(0,p[1],p[2],4.0,dur=o-.02,ease='lin'); s.cam(o,p[1],p[2]-14,2.8,dur=.14,ease='out'); s.cam(o+.16,p[1],p[2]-14,2.95,dur=D-o,ease='lin'); s.sfx(d+.1,'sigh_cloth',-4); s.sfx(o,'boing',-6); s.sfx(o,'whoosh_fast',-6); s.shake(o,10,.3)
    s.prop(lambda c,t:speed(c,o,t) if 0 else None,'screen')
@shot('B05','b04-0.14')
def _(s):   # three
    s.plate('morn_lap'); D=s.dur; W0=s.T; k=.10; lapph(s,3,k); ding(s,k,4); x,y=s.project(*LP[:3]); buzzl(s,lambda t:(x,y),k,k+.45,250); s.shake(k+.03,9,.3); s.prop(lambda c,t:PR.burst(c,x,y-20,t-k-.1,r=300,n=16,col='fff3b0'),'front'); s.cam(0,x,y,1.9,rot=3); s.cam(.02,x,y+6,2.35,dur=D,ease='lin',rot=0)
@shot('B06','b05-0.10')
def _(s):   # you look at the phone; then at the mirror across the room
    s.plate('morn_side'); D=s.dur; W0=s.T; m=W0('b06:mirror')-.45; y=s.actor('tum',(-1.26,2.62,.08),yaw=12,emo='shock',shadow=0,legs=0,look=(.4,-.8)); y.clipdn=-43; y.do(-1,dur=.01,pose='lap',mopen=0,eye=.98,hpitch=8,lean=10); y.do(.35,dur=.35,lean=18,emo='curious',L=(6,-34,30,'open',0)); y.do(m,dur=.12,look=(.9,.1)); y.do(m+.10,dur=.32,hyaw=26,lean=0,hpitch=0,emo='shock',mopen=0,eye=1.0)
    f=scr_bal(3,-9,card=False); flat(s,lambda t:(-.72,2.34,.72,96),f,layer='front',L=.22,W_=.115,glow=lambda t:.5); a=s.project(-1.05,2.5,1.08); s.cam(0,a[0],a[1]+10,1.50); s.cam(.02,a[0]+10,a[1],1.58,dur=m-.05); s.cam(m+.08,a[0]+150,a[1]-60,1.50,dur=.5); s.sfx(m+.1,'whoosh_soft',-10)
@shot('B07','b06:mirror-0.02')
def _(s):   # the girl in the mirror looks just as shocked
    s.plate('morn_mirr'); D=s.dur; X,Y,Z=s.mark('hip'); M=poly([tuple(p) for p in s.meta['mirror']]); y=s.actor('tum',(X,Y,Z-.54),yaw=-4,emo='shock',shadow=0,legs=0,look=(0,0)); y.clipp=lambda t:M; y.clipdn=-43; y.do(-1,dur=.01,pose='lap',mopen=0,eye=1.16)
    y.clipdn=-36
    def fold(c,t):
        x0,y0=s.project(X,Y,Z-.54); k=s.ppm(X,Y,Z)/100*y.look.h; yy=y0+31*k; w=44*k; p=spline([(x0-w*1.25,yy+22*k),(x0-w*.9,yy+1*k),(x0-w*.3,yy-4*k),(x0+w*.35,yy-3*k),(x0+w*.95,yy+2*k),(x0+w*1.3,yy+24*k),(x0,yy+34*k)],True); c.save(); c.clipPath(M,True); c.drawPath(p,sk.Paint(AntiAlias=True,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,1.6*k*.5),Shader=sk.GradientShader.MakeLinear([(0,yy-5*k),(0,yy+30*k)],[hexc(h).toColor() for h in('cfdcd8','aebfc0','5fa9b0','4f9fa8')],[0,.42,.48,1]))); c.restore()
    s.prop(fold,'mid'); y.do(.45,dur=.3,hroll=9); y.do(.95,dur=.3,hroll=-9,emo='curious'); x,yy=s.project(X,Y,Z+.50); s.cam(0,x,yy+40,1.25); s.cam(0,x,yy,2.3,dur=D); s.sfx(.05,'magic_shimmer',-12)
@shot('B08','b07-0.10')
def _(s):   # are you seriously getting paid ...
    s.plate('morn_side'); D=s.dur; W0=s.T; p=W0('b07:paid'); se=W0('b07:seriously'); y=s.actor('tum',(-1.26,2.62,.08),yaw=32,emo='curious',shadow=0,legs=0,look=(.3,-.6)); y.clipdn=-43; y.do(-1,dur=.01,pose='lap'); f=scr_bal(3,-9,card=False); pk=se+.30
    y.touch(.05,'L',lambda t:(-.80,2.34,.78),.30,'open'); y.touch(pk,'L',None,.35); y.do(pk,dur=.35,L=(-14,-10,30,'grip',0),hpitch=6); y.hold(pk-.02,'L',phb(1.5)); y.do(pk+.3,dur=.25,emo='shock',mopen=.0); y.do(p-.1,dur=.25,emo='grin',R=(-8,-8,20,'open',0),sh=4,hroll=8); y.tremble(p,D,.5)
    flat(s,lambda t:(-.72,2.34,.72,96),f,layer='front',L=.22,W_=.115,t1=pk-.02); a=s.project(-1.15,2.5,1.10); s.cam(0,a[0]+40,a[1],1.40); s.cam(0,a[0],a[1]-14,1.66,dur=D); s.sfx(pk,'pop',-12)
@shot('B09','b07:one-0.06')
def _(s):   # ... one dollar ... every single time you blink?
    s.plate('morn_front',blur=6); D=s.dur; W0=s.T; e=W0('b07:every'); t_=W0('b07:time'); y=stare(s,emo='grin',eye=1.1); y.do(-1,dur=.01,R=(-4,-14,30,'grip',0),L=(-4,-16,20,'open',0),mopen=0,smile=.6); y.hold(-1,'R',phb(1.5)); y.do(.1,dur=.2,look=(-.3,-.4)); y.do(e,dur=.2,look=(0,0)); y.do(e,dur=.8,ease='lin',smile=1.,mw=1.25,eye=1.2,browh=8); y.do(t_,dur=.35,emo='smug',lid=.12,eye=1.12,smile=1.,hroll=7); y.do(t_+.1,dur=.3,R=(-12,-20,20,'grip',0),L=(-14,-18,18,'fist',0)); y.tremble(e,D,.45)
    a=s.project(-1.5,2.62,1.22); s.cam(0,a[0],a[1]+10,1.45); s.cam(0,a[0],a[1]-6,2.15,dur=D,ease='lin'); s.sfx(t_,'magic_shimmer',-8)

@shot('B10','b08-0.08')
def _(s):   # off goes the blanket, and she runs
    W0=s.T; D=s.dur; k=W0('b08:kick')+.02; g=W0('b08:sprint')-.42; s.plate('morn_wideb'); X1=k+.26
    y=s.actor('tum',(-1.36,2.55,.06),yaw=40,emo='grin',shadow=0,legs=0,order=1); y.clipdn=-43; y.do(-1,dur=.01,R=(4,-34,20,'grip',0),L=(4,-34,20,'open',0)); y.hold(-1,'R',phb(1.45)); y.do(0,dur=k,ease='in',lean=-12,R=(14,-16,10,'grip',0),L=(14,-16,10,'open',0)); y.do(X1,dur=.01,alpha=0)
    g=k+.74; z=s.actor('tum',(-.95,1.95,0),yaw=30,emo='grin',order=2); z.do(-1,dur=.01,alpha=0,R=(20,16,10,'grip',0),L=(24,20,8,'open',0),lean=-8); z.hold(-1,'R',phb(1.45)); z.do(X1,dur=.01,alpha=1); z.jump(X1-.10,.34,.44); z.do(X1+.30,dur=.12,crouch=.38,lean=14,R=(10,-20,14,'grip',0),L=(12,-20,14,'fist',0)); z.do(g-.14,dur=.14,lean=-14,crouch=.16,yaw=70,emo='determined'); z.do(g+.02,dur=.14,crouch=0,lean=20,pose='run',emo='grin'); z.walk(g,g+1.12,(2.75,.40,0),run=True); s.sfx(X1+.32,'thump',-8)
    def q(u,v,t,x,yy):
        if t<k: return x+0,yy-26*smooth(t/k)*math.sin(u*math.pi)*(1-v),1
        a=t-k; f=clamp(a/.95); w=a*9+u*5; lag=clamp(a*3.2-.9*(1-u if a<.5 else 0)-.25*v,0,9); e=clamp(lag/2.2); cx,cy=850,900; px,py=x-cx,yy-cy
        gz=1+1.05*math.sin(clamp(a/.9)*math.pi)**.8; r=math.radians(-38*smooth(a/.45)+74*smooth((a-.35)/.7)); py*=1+.55*math.sin(clamp(a/.8)*math.pi); px,py=px*math.cos(r)-py*math.sin(r),px*math.sin(r)+py*math.cos(r)
        mx=cx+820*(1-(1-f)**2); my=cy-690*math.sin(clamp(a/.98)*math.pi*.93)+330*f*f; fl=(1-f*.6)*34*math.sin(w)*smooth(a/.12); sg=.80+.22*math.cos(w+v*1.4) if a>.05 else 1
        return mx+px*gz+14*math.sin(w*.8+v*4),my+py*gz*(1-.72*smooth((f-.72)/.28))+fl,lerp(1,sg,smooth(a/.15))
    cloth(s,'morn_wide',(495,750,1150,1050),q,'front',None,k+.74); cloth(s,'morn_wide',(495,750,1150,1050),q,'back',k+.7401,99.); s.sfx(k-.05,'whoosh_fast',2); s.sfx(k,'sigh_cloth',4); s.sfx(k+.95,'thump',-10); s.sfx(g,'footsteps_run',0); s.shake(k+.05,8,.3); s.shake(X1+.32,7,.3); s.prop(lambda c,t:dust(c,*s.project(-.95,1.9,0),t-g-.02,120,9,'ffffff'),'front')
    s.cam(0,.27,.62,1.75); s.cam(k-.02,.36,.56,1.30,dur=.45,ease='out'); s.cam(g-.05,.66,.62,1.25,dur=.95)
@shot('B11','b08:sprint+0.15')
def _(s):   # into the bathroom, she skids across the tiles
    W0=s.T; D=s.dur; b=.86; s.plate('bathm_front'); y=s.actor('tum',(.02,-2.9,0),yaw=0,emo='grin'); y.do(-1,dur=.01,pose='run'); y.hold(-1,'R',phb(1.45)); y.walk(-.1,b,(-.10,.10,0),run=True); y.do(b-.02,dur=.10,lean=-22,R=(30,10,6,'grip',0),L=(30,12,6,'open',0),emo='shock',mopen=.2); y.do(b,dur=.42,ease='out',at=(-.12,.34,0)); y.do(b+.40,dur=.25,ease='back',lean=6,R=(4,-34,30,'grip',0),L=(6,-38,28,'flat',0),emo='curious',mopen=0); y.do(b+.62,dur=.3,lean=10)
    s.sfx(0,'footsteps_run',2); s.sfx(b,'shoe_squeak',1); s.sfx(b+.44,'thump',-6); s.shake(b+.44,10,.3); s.prop(lambda c,t:dust(c,*s.project(-.12,.2,0),t-b-.05,120,8,'ffffff'),'front'); s.prop(lambda c,t:dust(c,*s.project(-.3,.3,0),t-b-.18,90,7,'ffffff'),'front')
    s.cam(0,.50,.58,1.36); s.cam(0,.48,.55,1.18,dur=b); s.cam(b+.25,.465,.60,1.50,dur=.7)
@shot('B12','b08:stare-0.06')
def _(s):   # both hands on the counter: her and the girl in the mirror
    s.plate('bathm_mir'); s.mir=True; D=s.dur; y=s.actor('tum',(-.20,1.14,.15),yaw=180,emo='blank',layer=1,shadow=0); y.do(-1,dur=.01,R=(7,-36,30,'flat',0),L=(7,-36,30,'flat',0),lean=6); y.do(.1,dur=.9,lean=11); y.do(1.1,dur=.35,hroll=10); y.do(1.65,dur=.35,hroll=-8)
    s.cam(0,.50,.46,1.10); s.cam(0,.49,.38,1.42,dur=D)
@shot('B13','b08:like-0.08')
def _(s):   # like you've completely lost your mind
    y=mirshot(s); D=s.dur; W0=s.T; c_=W0('b08:completely'); l=W0('b08:lost'); y.do(-1,dur=.01,eye=1.1,hroll=-6); y.do(c_-.1,dur=.3,hroll=9,emo='curious'); y.do(c_+.25,dur=.35,emo='grin',mopen=0,smile=1,mw=1.2,hroll=-10,look=(.25,.1)); y.do(l,dur=.15,eyeL=1.25 if 0 else None) if 0 else None
    y.do(l-.05,dur=.2,emo='grin',smile=1,mw=1.35,mopen=0,eye=1.22,hroll=12,look=(-.3,.2)); y.tremble(l,l+.9,1.1); y.do(l+.75,dur=.25,hroll=0,look=(0,0),emo='smug',smile=.7,eye=1.05); p=s.mirpoint(y,'head',0,(0,2,0)); s.cam(0,p[0],p[1],1.30); s.cam(0,p[0],p[1]-6,1.95,dur=l); s.cam(l+.02,p[0],p[1]-6,2.15,dur=D-l,ease='lin'); s.sfx(l,'boing',-10)
SP=(.10,1.62,.866,104)
def sinkph(s,f,pos=None,**k):
    s.plate('bathm_sink'); P=pos or (lambda t:SP); flat(s,P,f,L=.25,W_=.132,th=.014,**k); return s.project(*SP[:3])
def face(s,z0,z1,emo='smug',dz=0,**k):
    """her reflection, close"""
    y=mirshot(s); y.do(-1,dur=.01,emo=emo,lid=0,**k); p=s.mirpoint(y,'head',0,(0,1,0)); s.cam(0,p[0],p[1],z0); s.cam(0,p[0],p[1]-4,z1,dur=s.dur,ease='lin'); return y
@shot('B14','b09-0.14')
def _(s):   # blink
    y=face(s,2.3,2.55,'neutral',eye=1.0); y.blink(.14,'RL',.07,.08,.10); y.do(.14,dur=.1,hpitch=6); s.sfx(.17,'pop',-9)
@shot('B15','b09:four-0.13')
def _(s):   # four
    D=s.dur; k=.08; P=lambda t:(SP[0],SP[1],SP[2],SP[3]+(4*math.sin(t*66)*math.exp(-4*(t-k)) if t>k else 0)); x,y=sinkph(s,scr_bal(4,k,3),P,glow=lambda t:.5*smooth((t-k)/.1)); ding(s,k,3); buzzl(s,lambda t:(x,y),k,k+.4,190); s.cam(0,x,y-20,1.5,rot=-2); s.cam(0,x,y,1.95,dur=D,ease='lin'); s.shake(k,6,.25)
@shot('B16','b09#2-0.14' if 0 else 61.20)
def _(s):   # blink
    y=face(s,2.55,2.85,'neutral',eye=1.1); y.blink(.15,'RL',.07,.08,.10); y.do(.15,dur=.1,hpitch=6); s.sfx(.18,'pop',-9); y.do(.5,dur=.2,emo='smug')
@shot('B17','b09:five-0.13')
def _(s):   # five
    D=s.dur; k=.08; P=lambda t:(SP[0],SP[1],SP[2],SP[3]+(4*math.sin(t*66)*math.exp(-4*(t-k)) if t>k else 0)); x,y=sinkph(s,scr_bal(5,k,4),P,glow=lambda t:.5*smooth((t-k)/.1)); ding(s,k,4); buzzl(s,lambda t:(x,y),k,k+.4,190); s.cam(0,x,y-10,1.9,rot=2); s.cam(0,x,y+6,2.25,dur=D,ease='lin'); s.shake(k,6,.25)
@shot('B18','b09:you-0.05')
def _(s):   # can one eye earn?
    D=s.dur; W0=s.T; w=W0('b09:left')+.02; y=face(s,1.75,2.2,'suspicious',eye=1.05); y.do(.05,dur=.3,hroll=7,look=(.4,.1)); y.do(.5,dur=.2,look=(0,0)); y.blink(w,'L',.10,.85,.12); y.do(w,dur=.12,hroll=10,smile=.5); y.do(w+1.0,dur=.2,hroll=0,look=(.2,-.8),emo='curious'); s.sfx(w+.05,'pop',-7)
@shot('B19','b10-0.04')
def _(s):   # nothing
    D=s.dur; x,y=sinkph(s,scr_bal(5,-9,card=False)); s.cam(0,x,y,1.55); s.cam(0,x,y,1.7,dur=D,ease='lin'); s.sfx(.1,'drip1',-4)
@shot('B20','b10:right-0.06')
def _(s):   # the other one
    D=s.dur; W0=s.T; w=.22; n=W0('b10:still'); y=face(s,2.0,2.35,'suspicious',eye=1.05); y.do(.05,dur=.2,hroll=-5); y.blink(w,'R',.10,.95,.12); y.do(w,dur=.12,hroll=-11,smile=.5); y.do(w+1.1,dur=.18,hroll=0,emo='curious',look=(.2,-.9)); y.do(n+.0,dur=.25,emo='dry',look=(.2,-.9)); y.do(n+.5,dur=.2,look=(0,0)); s.sfx(w+.05,'pop',-7); s.sfx(n+.1,'drip1',-6)
@shot('B21','b11-0.10')
def _(s):   # both: close ... open together
    D=s.dur; W0=s.T; c_=W0('b11:close'); o=W0('b11:open')+.02; y=face(s,1.9,2.9,'neutral',eye=1.08); y.do(.1,dur=.4,sh=4,hpitch=-3); y.blink(c_,'RL',.22,max(.1,o-c_-.22),.10); y.do(c_,dur=.3,hpitch=5,sh=0); y.do(o,dur=.12,emo='grin',mopen=0,smile=.8,eye=1.18,hpitch=0); s.sfx(c_,'magic_shimmer',-9); s.sfx(o,'boing',-10)
@shot('B22','b11:together-0.02')
def _(s):   # six
    D=s.dur; k=.10; P=lambda t:(SP[0],SP[1],SP[2],SP[3]+(4*math.sin(t*66)*math.exp(-4*(t-k)) if t>k else 0)); x,y=sinkph(s,scr_bal(6,k,5),P,glow=lambda t:.5*smooth((t-k)/.1)); ding(s,k,5); buzzl(s,lambda t:(x,y),k,k+.4,190); s.prop(lambda c,t:PR.burst(c,x,y-20,t-k-.1,r=260,n=14,col='fff3b0'),'front'); s.cam(0,x,y-10,1.7); s.cam(0,x,y,2.1,dur=D,ease='lin'); s.shake(k,8,.3)
@shot('B23','b12-0.10')
def _(s):   # she gets ready like a boxer
    s.plate('bathm_front'); D=s.dur; y=s.actor('tum',(-.12,.22,0),yaw=0,emo='determined',look=(0,0)); y.do(-1,dur=.01,R=(-2,-20,24,'fist',0),L=(-2,-20,24,'fist',0),lean=6); y.do(.05,dur=.20,hroll=20); y.do(.40,dur=.20,hroll=-20); y.do(.78,dur=.25,hroll=0,sh=6,lean=-4); y.do(1.06,dur=.16,ease='back',sh=0,lean=16,eye=1.15); s.sfx(.12,'clink',-16); s.sfx(.47,'clink',-16); s.sfx(1.05,'whoosh_soft',-4); p=y.bone('head',0,(0,-6,20))[1:]; s.cam(0,p[0],p[1]+40,1.35); s.cam(0,p[0],p[1]+10,1.85,dur=D)
@shot('B24','b12:blinking-0.06')
def _(s):   # as fast as humanly possible
    D=s.dur; y=face(s,2.4,3.3,'determined',eye=1.12); t=.06; i=0
    while t<D-.1: y.blink(t,'RL',.045,.03,.045); s.sfx(t+.03,'pop',-13) if i%2==0 else None; s.sfx(t+.05,'coin_ding',-11+min(6,i*.4)) if i%2 else None; t+=.150 if i<6 else .125; i+=1
    y.tremble(.2,D,1.2); y.wob(.1,D,'hroll',2.,11); y.do(.1,dur=D,ease='lin',sh=7,smile=.6); s.prop(lambda c,t:rays(c,t) if 0 else None,'screen'); s.sfx(.05,'whoosh_soft',-6)
