import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
TIPZ=18.1
def yc(s,plate='plaza_cu',emo='determined',blur=2,order=1,**k):
    """single of you on the stage"""
    s.plate(plate,blur=blur); y=s.actor('tum',(0,10.3,1.0),yaw=0,emo=emo,order=order,cast='tumz',**k); y.blinks=[]; y.do(-1,dur=.01,eye=1.15,look=(0,.1),mopen=0); y.mcap=.35; return y
def frozen(s,n=150,emo='happy',hop=0.,seed=3): mob(s,(-9.5,9.5,-8.5,7.2),n,180,emo=emo,seed=seed,hop=hop)
@shot('A01','a01-0.0')
def _(s):   # your eyes search, then lock
    y=yc(s); D=s.dur; W0=s.T; k=W0('a01:lock')+.05; y.do(-1,dur=.01,look=(-.7,.2),hyaw=-8); y.do(.02,dur=.16,look=(.7,.3),hyaw=6); y.do(k,dur=.10,look=(0,.25),hyaw=0,eye=1.34,lid=0,browd=3); s.sfx(k,'clang',-15); s.sfx(k,'heartbeat',-4); s.sfx(0,'crowd_murmur',-9); hcam(s,y,1.05,1.75,dy=(50,10))
@shot('A02','a01:onto-0.10')
def _(s):   # past you, over the whole crowd, across the street
    s.plate('plzb_ots'); D=s.dur; W0=s.T; mob(s,(-9,9,-8,7.0),150,0,emo=('happy','wow','grin','curious'),seed=5,hop=.05,layer='back'); y=s.actor('tum',(.10,10.3,1.0),yaw=180,emo='determined',order=4,cast='tumz'); y.do(-1,dur=.01,hpitch=-5); s.sfx(0,'crowd_murmur',-4); s.sfx(0,'whoosh_soft',-6); x=s.project(0,-33,13); s.cam(0,.56,.56,1.12); s.cam(.25,x[0]+30,x[1]+130,1.75,dur=D-.25,ease='smooth')
@shot('A03','a01:golden-0.14')
def _(s):   # up the courthouse roof
    s.plate('plzb_crt'); D=s.dur; W0=s.T; a=s.project(0,-33,9.5); b=s.project(0,-33,15.2); s.cam(0,a[0],a[1],1.25); s.cam(0,b[0],b[1]+40,1.65,dur=D,ease='smooth'); s.sfx(0,'whoosh_soft',-9); s.sfx(D*.5,'coo' if 0 else 'coo',-10)
    s.prop(lambda c,t:[(c.save(),c.translate(300+520*u+i*130,760-210*u-60*i+16*math.sin(t*5+i)),pigeon(c,t+i*.3,1.5,1,1),c.restore()) for i in range(3) for u in (t*.5,)],'front')
@shot('A04','a01:roof-0.10')
def _(s):   # one golden tip
    s.plate('plzb_tip'); D=s.dur; W0=s.T; p=s.project(0,-33,17.9); k=W0('a01:street')-.1
    def g(c,t): u=.55+.45*math.sin(t*3.2); shine(c,p[0],p[1],300,.16+.14*u,(255,214,110)); PR.sparkle(c,p[0]+10,p[1]-16,(130+60*u)*back(clamp(t/.35),1.3),1,'fffbe0'); PR.sparkle(c,p[0]-95,p[1]+290,42*abs(math.sin(t*2.3)),1,'fffbe0')
    s.prop(g,'front')
    def ring(c,t): u=clamp(t/.45); r=lerp(620,205,1-(1-u)**3); c.save(); c.translate(960,470); c.rotate(40*(1-u)); [c.drawArc(sk.Rect.MakeLTRB(-r,-r,r,r),a+18,54,False,stroke(INK,20)) or c.drawArc(sk.Rect.MakeLTRB(-r,-r,r,r),a+18,54,False,stroke('ffffff',11)) for a in(0,90,180,270)]; c.restore()
    s.prop(ring,'screen'); s.sfx(.02,'magic_shimmer',-8); s.sfx(.40,'clink',-4); s.cam(0,p[0],p[1]+90,1.15); s.cam(0,p[0],p[1]+50,1.7,dur=D)
@shot('A05','a02-0.16')
def _(s):   # twenty minutes in
    s.plate('plaza_low'); D=s.dur; W0=s.T; k=W0('a02:minutes')+.25; el(s,lambda t:mmss(lerp(6*60+14,1200,smooth(clamp(t/k))))+'' if t<k else mmss(1200+t-k),pic=eyep); y,n,h=stage3(s,'determined','nervous'); crowdback(s,n=7,y=1390,ppm=430,seed=7,phones=1,layer='screen',hop=.5,t0=-2); s.sfx(0,'timewarp',-8); s.sfx(k,'dong',-10); x=s.project(0,13.2,5.6); s.cam(0,x[0],x[1]+120,1.12); s.cam(0,x[0],x[1]+70,1.4,dur=D)
def eyep(c,t,w=880,h=570): c.save(); c.translate(w/2,h*.30); eyei(c,0,0,150,1.1,'ffffff','2fa8d8'); c.restore()
@shot('A06','a02:your-0.14')
def _(s):   # your eyes start to water
    y=yc(s,blur=3); D=s.dur; W0=s.T; k=W0('a02:watering')-.25; y.do(-1,dur=.01,red=.25,gloss=.5); y.do(.1,dur=.5,gloss=1,wob=.6,red=.4); y.do(k,dur=.3,tear=.7,browa=5,browh=3); y.wob(.2,D,'hroll',.8,6); s.sfx(k,'drip1',0); s.sfx(k+.35,'drip2',-3); s.sfx(0,'heartbeat',-7); hcam(s,y,1.5,1.9,dy=(15,5))
@shot('A07','a03-0.16')
def _(s):   # forty minutes in
    s.plate('plaza_wide'); D=s.dur; W0=s.T; k=W0('a03:minutes')+.2; el(s,lambda t:mmss(lerp(1290,2400,smooth(clamp(t/k)))) if t<k else mmss(2400+t-k),pic=eyep); frozen(s,160,hop=.03); stage3(s,'determined','nervous')
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),sk.Paint(Shader=sk.GradientShader.MakeLinear([(lerp(-1500,PW+300,t/D),0),(lerp(-1500,PW+300,t/D)+1100,500)],[sk.Color(40,30,90,0),sk.Color(40,30,90,70),sk.Color(40,30,90,0)]))),'front'); s.sfx(0,'timewarp',-9); s.sfx(k,'dong',-11); x=s.project(0,12,4.6); s.cam(0,x[0],x[1]+30,1.5); s.cam(0,x[0],x[1]+10,1.95,dur=D)
@shot('A08','a03:a-0.14')
def _(s):   # a breeze blows dust over the stage
    s.plate('plzb_side'); D=s.dur; W0=s.T; y=s.actor('tum',(.12,10.35,1.0),yaw=-38,emo='determined',order=2,cast='tumz'); y.blinks=[]; k=W0('a03:blows')-.12; y.do(-1,dur=.01,look=(-.2,.1),eye=1.15,red=.35,gloss=.5); y.do(k+.25,dur=.3,lean=-5,wind=1,hroll=3); h=y.bone('head',0)[1:3]; dustgust(s,h[1]-260,h[1]+420,k-.15,D+.3,64,3,'front',1.15); dustgust(s,h[1]-360,h[1]+420,k-.05,D+.3,30,9,'back',.9,stuff=False); s.sfx(k-.2,'wind_soft',0); s.sfx(k,'whoosh_soft',-8); s.sfx(W0('a03:dust'),'sigh_cloth',-10); s.cam(0,h[0]-60,h[1]+150,1.25); s.cam(0,h[0]-10,h[1]+70,1.65,dur=D)
@shot('A09','a04-0.16')
def _(s):   # you do not even twitch
    y=yc(s,blur=3); D=s.dur; W0=s.T; y.do(-1,dur=.01,red=.45,gloss=.6,wind=.3); h=y.bone('head',0)[1:3]; dustgust(s,h[1]-330,h[1]+330,-.6,.55,46,5,'front',1.3,stuff=False); F_=[(-17,-12,4.6),(12,-15,3.6),(20,-4,3.),(-6,-17,2.8),(3,15,3.2)]; lf=.34
    def sm(c,t):
        for a,b,r in F_: p=y.bone('head',t,(a,b,21)); z=s.ppm(0,10.3,2.)/100; c.drawOval(sk.Rect.MakeLTRB(p[1]-r*z*1.5,p[2]-r*z*.8,p[1]+r*z*1.5,p[2]+r*z*.8),fill('b98d5e',.55,blur=1.5*z))
        if t>lf-.25: u=clamp((t-lf+.25)/.25); p=y.bone('head',t,(12,31,14)); z=s.ppm(0,10.3,2.)/100; c.save(); c.translate(lerp(p[1]-700,p[1],u),lerp(p[2]-240,p[2],u)); c.rotate(-200*(1-u)-18+4*math.sin(t*7)*max(0,1-(t-lf))); leafp(c,z*1.55,'e8703a'); c.restore()
    s.prop(sm,'front'); s.sfx(lf,'pop',-5); s.sfx(W0('a04:twitch'),'heartbeat',-3); hcam(s,y,1.45,1.65,dy=(5,-5))
@shot('A10','a05-0.16')
def _(s):   # seventy minutes. something tiny is coming
    s.plate('plaza_low'); D=s.dur; W0=s.T; k=W0('a05:minutes')+.25; el(s,lambda t:mmss(lerp(2520,4200,smooth(clamp(t/k)))) if t<k else mmss(4200+t-k),pic=eyep); stage3(s,'determined','nervous'); s.sfx(0,'timewarp',-9); s.sfx(k,'dong',-11)
    def lb(c,t): u=t/D; x,y=lerp(420,1180,u)+60*math.sin(t*5),lerp(250,640,u)+70*math.sin(t*6.3); c.save(); c.translate(x,y); c.rotate(14*math.sin(t*7)); ladyb(c,t,2.2+.7*u,1,0,0,(.5,.2)); c.restore()
    s.prop(lb,'screen'); s.sfx(.1,'wings',-9); x=s.project(0,13.2,5.4); s.cam(0,x[0],x[1]+80,1.2); s.cam(0,x[0],x[1]+60,1.35,dur=D)
@shot('A11','a05:tiny-0.30')
def _(s):   # a ladybug picks its landing place
    y=yc(s,blur=3); D=s.dur; W0=s.T; k=W0('a05:lands')+.05; y.do(-1,dur=.01,red=.45,gloss=.5); N=lambda t:y.bone('head',t,(0,2.2,25)); z=s.ppm(0,10.3,2.)/100
    def lb(c,t):
        u=clamp(t/k); e=1-(1-u)**2; p=N(t); ox,oy=lerp(620,0,e)+120*math.sin(u*9)*(1-u),lerp(-420,0,e)+110*math.cos(u*8)*(1-u); c.save(); c.translate(p[1]+ox,p[2]+oy); c.rotate(16*math.sin(t*8)*(1-u)); ladyb(c,t,z*.24,1-clamp((t-k)/.15),clamp((t-k)*5)*.3,0,(-.6*(1-u),.5*(1-u))); c.restore()
    s.prop(lb,'front'); y.do(k,dur=.06,hpitch=3); y.do(k+.06,dur=.2,hpitch=0); [s.sfx(.25*i,'wings',-9) for i in range(int(k/.25))]; s.sfx(k,'pop',-2); hcam(s,y,1.15,1.7,dy=(40,15),dx=(70,0))
@shot('A12','a05:right-0.02')
def _(s):   # right on the bridge of your nose
    y=yc(s,blur=5); D=s.dur; W0=s.T; z=s.ppm(0,10.3,2.)/100; k=W0('a05:nose')-.1; y.do(-1,dur=.01,red=.5,gloss=.7,eye=1.3,lid=0); y.do(.5,dur=.3,wob=.8,sweat=.7); L=lambda t:(0,0) if t<.7 else (-.9,-.2) if t<1.25 else (.9,-.2) if t<1.75 else (0,.3)
    def lb(c,t): p=y.bone('head',t,(0,2.2,25)); c.save(); c.translate(p[1],p[2]); ladyb(c,t,z*.24,.9*max(0,1-abs(t-k)/.12),.25+.6*(t>1.9),0,L(t)); c.restore()
    s.prop(lb,'front'); s.sfx(.68,'clink',-12); s.sfx(1.25,'clink',-12); s.sfx(0,'heartbeat',-3); s.sfx(1.1,'heartbeat',-1); hcam(s,y,2.1,2.6,dy=(0,-8))
@shot('A13','a06-0.16')
def _(s):   # Nadia freezes and holds her breath
    s.plate('plzb_ncu',blur=1); D=s.dur; W0=s.T; n=nad(s,(-1.95,10.5,1.0),yaw=24,emo='nervous',order=1); n.blinks=[]; k=W0('a06:freezes')-.02; b=W0('a06:holding')-.05; n.do(-1,dur=.01,pose='clasp',look=(.5,0)); n.do(k,dur=.10,emo='shock',L=(20,-4,24,'open',0),R=(18,-2,24,'open',0),lean=-6,mopen=.35); n.touch(b,'R',lambda t:n.bone('head',t,(-3,-15,25)),.16,'flat'); n.touch(b+.03,'L',lambda t:n.bone('head',t,(5,-17,26)),.16,'flat'); n.do(b,dur=.16,emo='scared',mopen=0,blush=.9,sh=6,eye=1.35,lid=0); n.wob(b+.25,D,'hroll',1.1,9); s.sfx(k,'record_scratch' if 0 else 'crowd_gasp',-9); s.sfx(b,'breath',2); hcam(s,n,1.2,1.5,dy=(70,40),dx=(60,20))
@shot('A14','a07-0.16')
def _(s):   # the whole square, and eight million at home, stop breathing
    s.plate('plzb_ots',fg=False); D=s.dur; W0=s.T; mob(s,(-9,9,-8,7.6),150,0,emo=('shock','scared','wow','shock'),seed=5,hop=0,pose=('rest','hidemouth','rest','chest2','hidemouth'))
    def ui(c,t): c.drawRoundRect(sk.Rect.MakeXYWH(70,52,120,76),38,38,fill('ff3048')); c.drawCircle(130,90,18,fill('ffffff',.6+.4*math.sin(t*6))); c.drawRoundRect(sk.Rect.MakeXYWH(212,34,640,112),56,56,fill('1a1140',.72)); eyei(c,292,90,42,1.,'ffffff','2a1f6a',.12,0); txt(c,'8,000,000',358,118,78,'ffffff',0.)
    s.prop(ui,'screen'); s.sfx(0,'crowd_gasp',-5); s.cam(0,.47,.80,1.5); s.cam(0,.47,.80,1.7,dur=D)
@shot('A15','a07:stop-0.10')
def _(s):   # twelve living rooms, one held breath
    D=s.dur; s.plate('plaza_cu',blur=16,fg=False); nm=['viewer','g1','x3','boy1','sen','x9','noah','g2','lunch','x12','dad8','tell']; nm=[n if n in LOOKS else 'c'+n[1:] for n in nm]
    s.prop(vgrid(nm,lambda i,t:'scared' if (i*7)%3 else 'shock'),'screen'); s.sfx(.05,'breath',3); s.sfx(.55,'heartbeat',0); s.cam(0,.5,.5,1.2)
@shot('A16','a08-0.14')
def _(s):   # you look straight past it
    y=yc(s,blur=5); D=s.dur; W0=s.T; z=s.ppm(0,10.3,2.)/100; y.do(-1,dur=.01,red=.55,gloss=.7,eye=1.3,lid=0,wob=.3); w=W0('a08:past')-.1
    def lb(c,t):
        p=y.bone('head',t,(0,2.2,25)); c.save(); c.translate(p[1],p[2]); j=7*math.sin((t-w)*16)*(w<t<w+.8); c.rotate(j); ladyb(c,t,z*.24,.5*(w<t<w+.8)*abs(math.sin(t*9)),.3,0,(0,-.3)); c.restore()
    s.prop(lb,'front'); s.sfx(w,'clink',-11); s.sfx(w+.3,'clink',-12); s.sfx(.1,'heartbeat',-2); hcam(s,y,1.7,2.3,dy=(10,-4))
@shot('A17','a08:until-0.10')
def _(s):   # it gets bored and leaves
    y=yc(s,blur=6); D=s.dur; W0=s.T; z=s.ppm(0,10.3,2.)/100; b=W0('a08:bored')-.25; k=W0('a08:flies')-.04; y.do(-1,dur=.01,red=.55,gloss=.7,eye=1.28,lid=0); y.do(k+.55,dur=.3,emo='determined',smile=.4,eye=1.2)
    def lb(c,t):
        p=y.bone('head',t,(0,2.2,25)); u=max(0,t-k); c.save(); c.translate(p[1]+520*u*u+60*math.sin(u*9)*min(1,u*3),p[2]-330*u-700*u*u); c.rotate(12*math.sin(t*8)*(u>0)); q=clamp((t-b)/.25); yw=max(0,1-abs(t-b-.28)/.3); ladyb(c,t,z*.24,clamp((t-k+.16)/.14),.2,q*(1-clamp((t-k)*6)),(.3*(u>0),-.5*yw))
        if yw>0 and u==0: c.save(); c.scale(z*.24,z*.24); c.drawOval(sk.Rect.MakeLTRB(-3.5*yw,-28-3*yw,3.5*yw,-27+4*yw),fill('ff7f9f')); c.restore()
        c.restore()
    s.prop(lb,'front'); zzz(s,lambda t:(y.bone('head',t,(4,12,25))[1]+20,y.bone('head',t,(4,12,25))[2]-40),b+.05) if 0 else None; s.sfx(b+.1,'slip_whistle',-14); s.sfx(k,'wings',-3); s.sfx(k+.15,'whoosh_soft',-9); s.sfx(k+.5,'breath',0); hcam(s,y,2.2,1.5,dy=(-6,25)); 
