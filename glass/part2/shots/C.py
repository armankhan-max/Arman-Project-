import sys; sys.path.insert(0,'/root/cartoon/films/glass2/shots')
from _pp import *
@shot('C01','c01-0.30')
def _(s):   # she pushes. nothing.
    s.plate('rest_side'); W0=s.T; k=W0('c01:pushes')-.06; n=W0('c02:Nothing')-.1; D=s.dur
    y=tumlean(s,emo='worried'); c=s.actor('chloe',(-.05,.40,0),yaw=60,emo='smug',look=(.4,-.2),order=1); c.do(-1,dur=.01,lean=14); pushon(c,y,(('R',(-11,2,-4)),('L',(5,8,-12))))
    c.do(k-.25,dur=.2,lean=2,crouch=.08); c.do(k,dur=.12,lean=30,crouch=.03,emo='angry',ease='out',at=(-.05,.50,0)); strain(c,k+.1,n+.1,1.3); slip(s,c,k+.15,n+.05,3.6); c.do(k,dur=.1,squash=.05); c.do(k+.12,dur=.2,squash=0); s.sfx(k,'thump',2); s.sfx(k,'sigh_cloth',4); s.sfx(k+.2,'shoe_squeak',-2); s.shake(k,12,.25)
    y.do(k+.05,emo='bored',dur=.2); y.do(n+.1,look=(-.2,.05),dur=.3,hyaw=-22); c.do(n+.05,dur=.25,emo='curious',lean=20,look=(.5,-.1),fRf=0,fLf=0,fRu=0,fLu=0,fRp=0,fLp=0); s.sfx(n+.45,'drip1',2); s.sfx(n+.95,'drip3',2); stream(s); s.sfx(0,'faucet',-17); ap(s,0,0,.86,1.14,1.42); ap(s,k,0,.9,1.14,1.55,dur=.15,ease='out'); ap(s,n+.2,0,1.05,1.20,1.85,dur=1.1)
@shot('C02','c03-0.24')
def _(s):   # Sienna adds her whole weight
    s.plate('rest_sidew'); W0=s.T; la=W0('c03:laughs'); k=W0('c03:slams')+.04; le=W0('c04:leaning')-.05; w=W0('c04:weight')-.1; D=s.dur
    y=tumlean(s); c=s.actor('chloe',(-.10,.42,0),yaw=62,emo='angry',look=(.4,-.1),order=1); c.do(-1,dur=.01,lean=28); pushon(c,y,(('R',(-11,2,-4)),('L',(-13,-5,-6)))); strain(c,0,D); slip(s,c,le,D,3.)
    a=s.actor('sienna',(.18,-.75,0),yaw=82,emo='laugh',look=(.3,0),order=3); a.laugh(0,k-.3,1.2); a.do(.05,pose='tummy',dur=.2); a.walk(k-.95,k-.30,(.18,-.02,0),run=True); a.jump(k-.28,.38,.42); a.do(k-.26,dur=.2,R=(6,40,20,'open',0),L=(6,40,20,'open',0),emo='grin'); a.do(k-.28,dur=.40,ease='lin',at=(.18,.56,0)); a.touch(k-.10,'R',lambda t:y.bone('neck',t,(-17,-3,10)),.10,'flat'); a.touch(k-.10,'L',lambda t:y.bone('neck',t,(-15,5,2)),.10,'flat'); a.do(k-.1,dur=.12,lean=24); a.tr['yaw'].key(k-.3,60,.2)
    y.do(k,dur=.05,squash=.015); y.do(k+.06,dur=.15,squash=0); a.do(k+.2,emo='smug',dur=.2); a.do(le,dur=.35,lift=.24,lean=44,emo='angry',at=(.18,.50,0)); a.do(w,dur=.25,lift=.40,lean=54,emo='determined'); a.wob(le+.2,D,'fRf',20,2.6); a.wob(le+.2,D,'fLf',20,2.6,3.14); a.do(le,dur=.3,fRf=-20,fLf=-16,fRp=-40,fLp=-40,fRu=6); a.wob(le+.2,D,'rot',2.2,1.9); a.wob(le+.2,D,'lift',.02,3.8)
    y.do(le+.3,look=(-.3,.4),dur=.3,hyaw=-24); y.do(w+.3,look=(.2,.3),dur=.2,hyaw=-10); b=bree(s,(-1.1,-.55,0),yaw=70,emo='laugh',look=(.3,0),pose='phone',order=0); b.hold(-1,'R',phonep(1.2)); b.laugh(0,D,.8)
    def f(c_,t): x,yy,p=bpx(y,'neck',(0,8,-4))(max(k,.02)); PR.burst(c_,x,yy,t-k,r=p*.62,n=14,col='ffffff'); PR.burst(c_,x,yy,t-k-.03,r=p*.42,n=10,col='ffd95a')
    s.prop(f,'mid'); s.sfx(la,'crowd_laugh',-14); s.sfx(k-.28,'whoosh_soft',2); s.sfx(k,'thump',10); s.sfx(k,'dong_low',-8); s.shake(k,24,.45); s.sfx(le+.2,'shoe_squeak',-4); stream(s); s.sfx(0,'faucet',-19); ap(s,0,0,.15,1.08,1.55); ap(s,k-.3,0,.60,1.10,1.95,dur=.4); ap(s,le,0,.62,.86,1.85,dur=.6); ap(s,le+.6,0,.70,.90,2.05,dur=1.7)
@shot('C03','c05-0.20')
def _(s):   # four shoes, no grip
    s.plate('rest_sidew'); W0=s.T; D=s.dur; e=W0("c05:everything")-.1
    y=tumlean(s); c=s.actor('chloe',(-.10,.36,0),yaw=64,emo='angry',look=(.4,-.1),order=1); a=s.actor('sienna',(.18,.44,0),yaw=66,emo='angry',look=(.4,-.1),order=3)
    for g,ln in((c,34),(a,32)): g.do(-1,dur=.01,lean=ln,crouch=.05); strain(g,0,D,1.5); g.do(e,dur=.2,lean=ln+6,crouch=.09)
    slip(s,c,0,D,4.2,19); slip(s,a,.05,D,3.7,19); pushon(c,y,(('R',(-11,2,-4)),('L',(-13,-5,-6)))); a.touch(-1,'R',lambda t:y.bone('neck',t,(-17,-3,10)),.01,'flat'); a.touch(-1,'L',lambda t:y.bone('neck',t,(-15,5,2)),.01,'flat')
    decal(s,.02,1.08,lambda c_,t:crackd(c_,.30+.55*smooth(t/D),7,52,10,1.1))
    def f(c_,t):
        for X,Y,ph in((-.10,.05,0),(.18,.10,.13),(-.10,.22,.27),(.18,.0,.36)):
            for n in range(int(t/.42)+1): x,yy,p=pk(s,X,Y,.02); dust(c_,x,yy,t-n*.42-ph,95,6,'fffaf4',n+3)
    s.prop(f,'mid'); [s.sfx(.12+.55*i,'shoe_squeak',-1-i%2*3) for i in range(5)]; s.sfx(e,'crack1',-2); sweatp(s,c,e-.4,D,2); sweatp(s,a,e-.4,D,5); stream(s); ap(s,0,0,.42,.26,2.55); ap(s,.15,0,.62,.22,2.6,dur=e-.4); ap(s,e-.25,0,.72,1.05,1.9,dur=.75)
@shot('C04','c06-0.16')
def _(s):   # the spine
    s.plate('rest_side'); W0=s.T; D=s.dur; m=W0("c06:doesn't")-.1; mm=W0('c06:millimeter')
    y=tumlean(s); c=s.actor('chloe',(-.05,.44,0),yaw=60,emo='angry',look=(.4,-.1),order=1); a=s.actor('sienna',(.22,.42,0),yaw=64,emo='angry',look=(.4,-.1),order=0)
    for g,ln in((c,32),(a,36)): g.do(-1,dur=.01,lean=ln); strain(g,0,D,1.6)
    slip(s,c,0,D,4.); slip(s,a,0,D,3.4); pushon(c,y,(('R',(-11,2,-4)),('L',(-13,-5,-6)))); pushon(a,y,(('R',(-9,6,-8)),('L',(2,10,-13)))); sweatp(s,c,0,D,2)
    def xr(c_,t):
        o=back(clamp((t-.12)/.25))*(1-smooth((t-D+.12)/.12))
        if o<=.02: return
        P0=np.array(y.bone('pel',t,(0,4,-3))[1:3]); P1=np.array(y.bone('neck',t,(0,-1,-3))[1:3]); p=y.root(t)[2]; v=P1-P0; L_=np.linalg.norm(v); u=v/L_; n=np.array([-u[1],u[0]]); ctr=lerp(P0,P1,.52); R_=p*.265*o
        cl=sk.Path(); cl.addCircle(*map(float,ctr),R_); c_.save(); c_.clipPath(cl,sk.ClipOp.kIntersect,True); c_.drawRect(sk.Rect.MakeLTRB(ctr[0]-R_,ctr[1]-R_,ctr[0]+R_,ctr[1]+R_),fill('16357e',.97))
        for i in range(-6,7): q_=ctr+u*i*p*.055; c_.drawPath(poly([q_-n*R_*2,q_+n*R_*2],False),stroke('3f7be0',2,.45)); q_=ctr+n*i*p*.055; c_.drawPath(poly([q_-u*R_*2,q_+u*R_*2],False),stroke('3f7be0',2,.45))
        for i in range(5): q_=P0+u*L_*(.45+.12*i); w=p*(.17-.012*i); c_.drawPath(spline([q_-n*w*.1,q_-n*w*.75+u*p*.02,q_-n*w+(-u)*p*.03],False),stroke('bfe0ff',p*.016,.75)); c_.drawPath(spline([q_+n*w*.1,q_+n*w*.75+u*p*.02,q_+n*w+(-u)*p*.03],False),stroke('bfe0ff',p*.016,.75))
        ml=limb([P0-u*p*.1,P1+u*p*.1],[p*.016,p*.016]); c_.drawPath(ml,fill('dfe9ff'))
        for i in range(9):
            q_=P0+u*L_*(i+.5)/9; w=p*(.050-.0022*i); h_=p*.0185; b_=poly([q_-n*w-u*h_,q_+n*w-u*h_,q_+n*w*.86+u*h_,q_-n*w*.86+u*h_]); c_.drawPath(b_,stroke('16357e',p*.010)); c_.drawPath(b_,fill('ffffff')); c_.drawPath(poly([q_-n*w*.7-u*h_*.3,q_+n*w*.7-u*h_*.3],False),stroke('a9c4ee',p*.005))
        k_=(t-m)/.6
        if 0<k_<1.2: q_=lerp(P0,P1,clamp(k_)); PR.sparkle(c_,q_[0],q_[1],p*.13*math.sin(math.pi*clamp(k_/1.2)),1,'fff6c8'); 
        c_.restore(); c_.drawCircle(*map(float,ctr),R_,stroke(INK,p*.034)); c_.drawCircle(*map(float,ctr),R_,stroke('ffc93f',p*.017)); hv=np.array([.72,.70]); a_,b_=ctr+hv*R_*1.03,ctr+hv*(R_+p*.20); 
        ha=limb([a_,b_],[p*.017,p*.026]); c_.drawPath(ha,stroke(INK,p*.016)); c_.drawPath(ha,fill('e8443a')); c_.drawPath(sk.Path().addArc(sk.Rect.MakeLTRB(ctr[0]-R_*.86,ctr[1]-R_*.86,ctr[0]+R_*.86,ctr[1]+R_*.86),200,46),stroke('ffffff',p*.013,.7))
    s.prop(xr,'mid'); stream(s); s.sfx(.12,'pop',0); s.sfx(m,'coin_ding',-2); s.sfx(mm,'clink',2); s.sfx(.4,'shoe_squeak',-6); s.sfx(1.3,'shoe_squeak',-5); y.do(mm,dur=.2,look=(-.2,.05),hyaw=-22); ap(s,0,0,.80,1.02,1.55); ap(s,.1,0,.86,.98,1.95,dur=D)
@shot('C05','c07-0.15')
def _(s):   # marble
    s.plate('rest_front'); W0=s.T; m=W0('c07:marble')-.35; pg=W0('c07:statue')-.12; D=s.dur
    y=s.actor('tum',(0,1.02,0),yaw=8,emo='bored',gl=1,look=(0,0),order=2); y.do(-1,dur=.01,lean=16,hpitch=-6); y.touch(-1,'L',(.30,1.50,.90),.01,'flat'); y.touch(-1,'R',(-.30,1.50,.90),.01,'flat'); y.do(m,dur=.35,marble=1,lean=8); y.do(m,emo='blank',dur=.1)
    c=s.actor('chloe',(.42,.66,0),yaw=-30,emo='angry',look=(-.3,-.1),order=1); a=s.actor('sienna',(-.42,.64,0),yaw=30,emo='angry',look=(.3,-.1),order=0)
    for g,o in((c,((9,4,-4),(5,7,-10))),(a,((-9,4,-4),(-5,7,-10)))): g.do(-1,dur=.01,lean=22); strain(g,0,D,1.7); pushon(g,y,(('R',o[0]),('L',o[1])))
    c.wob(0,D,'bob',1.4,3.3); a.wob(0,D,'bob',1.4,2.9,1); sweatp(s,c,0,D,2); sweatp(s,a,0,D,4)
    def f(c_,t):
        u=(t-m)/.45
        x,yy,p=bpx(y,'head',(0,21,2))(t)
        if 0<u<1: c_.drawCircle(x,yy+p*.4,p*(.2+1.0*u),stroke('ffffff',12*(1-u)+1,.8*(1-u))); [PR.sparkle(c_,x+math.cos(i*1.05+u)*p*.55,yy+p*.35+math.sin(i*1.05+u)*p*.55,p*.10*math.sin(math.pi*u),1,'ffffff') for i in range(6)]
        v=clamp((t-pg+.55)/.55)
        if t>pg-.55: e=1-(1-v)**2; land=max(0,1-abs(t-pg-.06)/.08); c_.save(); c_.translate(lerp(x+p*1.5,x,e),lerp(yy-p*1.0,yy-p*.02+land*p*.015,e)); c_.scale(p/100*1.15,p/100*1.15*(1-.18*land)); pigeon(c_,t,1.,1-smooth((v-.9)/.1),-1); c_.restore()
    s.prop(f,'mid'); s.sfx(m,'magic_shimmer',-8); s.sfx(m+.1,'dong',-10); s.sfx(max(0,pg-.55),'wings',2); s.sfx(pg+.15,'coo',0); ap(s,0,0,.9,1.20,1.62); ap(s,m,0,.9,1.27,1.85,dur=1.5)
@shot('C06','c08-0.10')
def _(s):   # neon
    W0=s.T; h=W0('c09:Chloe')-.05; pk_=W0('c09:turning')-.1; ne=W0('c09:neon'); ef=W0('c09:effort'); D=s.dur
    c=cu(s,'rest_door','chloe',x=1150,y=1690,ppm=890,blur=9,z0=1.12,z1=1.40,cy=.43,yaw=24,emo='angry',look=(.5,-.1)); c.do(-1,dur=.01,lean=16,R=(0,-10,44,'flat',0),L=(0,-8,44,'flat',0)); c.do(0,dur=.15,emo='yell',hyaw=-30,look=(-.4,0)); c.do(0,pink=.18,dur=.5); c.shake(.05,2,6)
    c.do(h,dur=.2,emo='angry',hyaw=0,look=(.4,-.1),teeth=1,mopen=.10,mw=1.35,lean=20); strain(c,h,D,1.8); c.wob(h,D,'hpitch',2,7); c.do(pk_,dur=ne-pk_+.35,pink=.75); c.do(ne+.2,dur=ef-ne,pink=1); c.do(ne,emo='yell',dur=.1); c.do(ne+.1,emo='angry',teeth=1,mopen=.10,mw=1.4,dur=.15); c.do(ef,dur=.3,lean=26,sh=9,squash=.03)
    y=s.actor('tum',px=(1800,1800),ppm=900,yaw=60,emo='bored',gl=1,look=(.5,-.2),order=5); y.do(-1,dur=.01,lean=16); s.sfx(ne+.1,'steamhiss',4); s.sfx(pk_,'metalcreak',-9); steam(s,bpx(c,'head',(-21,4,0)),ne+.1,-1,'mid',1.6,2); steam(s,bpx(c,'head',(17,8,0)),ne+.15,1,'mid',1.4,3); sweatp(s,c,h+.3,D,3,.13)
    s.prop(lambda k,t:k.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1100,[sk.Color(255,60,150,0),sk.Color(255,60,150,0),sk.Color(255,40,140,int(120*smooth((t-pk_)/1.5)))],[0,.5,1]))),'screen'); s.shake(ne,8,2.4); s.shake(0,12,.5)
@shot('C07','c10-0.08')
def _(s):   # WHY
    s.plate('rest_front'); W0=s.T; D=s.dur
    y=s.actor('tum',(0,1.02,0),yaw=6,emo='bored',gl=1,look=(0,0),order=2); y.do(-1,dur=.01,lean=12,hpitch=-6); y.touch(-1,'L',(.30,1.50,.90),.01,'flat'); y.touch(-1,'R',(-.30,1.50,.90),.01,'flat'); y.do(.7,look=(.8,.1),dur=.2)
    c=s.actor('chloe',(.45,.66,0),yaw=-24,emo='yell',look=(-.3,0),order=1,pink=1); c.do(-1,dur=.01,lean=10); c.do(0,dur=.15,R=(20,30,14,'claw',0),L=(20,30,14,'claw',0)); c.wob(0,D,'bob',2,5); c.wob(0,D,'hpitch',5,4); c.do(W0("c10:ISN'T"),dur=.12,R=(22,14,24,'open',-40),L=(22,14,24,'open',40)); c.do(W0('c10:MOVING'),dur=.14,R=(4,-4,36,'fist',0),L=(4,-4,36,'fist',0)); c.do(W0('c10:MOVING')+.22,dur=.14,R=(16,30,14,'fist',0),L=(16,30,14,'fist',0))
    a=s.actor('sienna',(-.46,.56,0),yaw=26,emo='tired',look=(.3,.2),order=0); a.do(-1,dur=.01,lean=14); pushon(a,y,(('R',(-9,4,-4)),('L',(-5,7,-10)))); a.wob(0,D,'bob',1.6,2.4); a.do(.6,emo='scared',dur=.2); sweatp(s,a,0,D,4); sweatp(s,c,0,D,2,.1)
    s.shake(0,18,1.2); speed(s,.36,.42,0,D,'ffffff',.35,700); ap(s,0,.15,.9,1.28,1.75); ap(s,.05,.05,.9,1.25,1.95,dur=D)
