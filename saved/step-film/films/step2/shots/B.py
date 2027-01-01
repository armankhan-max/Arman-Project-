import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
RED_=dict(sat=1.15,tint=(1.22,.74,.74),contrast=1.05)
@shot('B01','b01-0.12')
def _(s):   # teeth
    y=yc(s,'oak_lkm',yaw=16,emo='angry',look=(.6,0),z0=1.25,z1=1.62,cy=.47); W0=s.T; k=W0('b01:tight')-.05; t2=W0('b01:teeth')-.05; y.do(-1,dur=.01,lid=.2); y.do(k,dur=.10,teeth=1,mopen=.16,smile=-.55,sh=7); y.mcap=.2; y.tremble(k,s.dur+.2,.7); y.do(t2,dur=.10,hroll=4,lid=.5); y.wob(t2,s.dur,'hroll',1.2,9)
    def z(c,t):
        x,yy,p=bpx(y,'head',(17,-13,16))(t)
        for i in range(3): u=((t-t2)*2.4+i*.33)%1; (c.drawPath(poly([(x+p*(.05+.10*u)*math.cos(a),yy+p*(.05+.10*u)*math.sin(a)) for a in(-.5+i*.6,-.35+i*.6)],False),stroke('ff5a6e',9*(1-u)+2,1-u)) if t>t2 else None)
    s.prop(z,'mid'); s.sfx(k,'metalcreak',-6); s.sfx(t2,'crack2',-4); s.sfx(.1,'heartbeat',2); vign(s,.45)
def fistshot(name,start,plate,x0,ang,side,c2):
    @shot(name,start)
    def _(s):
        s.plate(plate,blur=10,fg=False); W0=s.T; D=s.dur; k=W0(c2)-.05; L=lambda t:s.getlight(t)
        def f(c,t):
            u=smooth((t-k)/.22); q=smooth((t-k-.3)/(max(.4,D-k-.3))); j=(3+6*q)*math.sin(t*46)*u; bighand(c,L(t),x0+j,610+12*q,25+1.6*q,ang+j*.2,shapemix('relax','fist',u),side)
            if u>.9:
                for i in range(5): v=((t-k)*1.6+i*.2)%1; a=math.radians(-150+30*i); c.drawPath(limb([(x0+math.cos(a)*(250+90*v),640+math.sin(a)*(250+90*v)),(x0+math.cos(a)*(320+90*v),640+math.sin(a)*(320+90*v))],[3,12*(1-v)+2]),fill('ffffff',.85*(1-v)))
        s.prop(f,'mid'); s.sfx(k,'sigh_cloth',5); s.sfx(k+.05,'crack1',-3); s.sfx(k+.4,'metalcreak',-9); s.cam(0,.5,.50,1.0); s.cam(.02,.5,.50,1.20,dur=D,ease='lin')
fistshot('B02','b02-0.10','oak_lkm',1180,78,'R','b02:clench'); fistshot('B02b','b02:until-0.10','oak_cu',1080,102,'L','b02:nails')
@shot('B03','b03-0.12')
def _(s):   # that smile
    a=tc(s,'oak_lkm',yaw=2,emo='smug',look=(0,0),z0=1.10,z1=1.75,cy=.46); W0=s.T; k=W0('b03:smiling')-.08; a.do(k,dur=.35,emo='grin',mopen=0,teeth=1,smile=1.2); a.do(k+.25,dur=.3,hroll=7); s.prop(lambda c,t:(lambda b:PR.sparkle(c,b[0]+30,b[1],62*math.sin(math.pi*clamp((t-k-.35)/.5)),1,'ffffff'))(bpx(a,'head',(5,-11,24))(t)),'mid'); s.sfx(k+.35,'coin_ding',-4); s.sfx(.0,'heartbeat',5); s.sfx(1.0,'heartbeat',7); vign(s,.7,'3a0820',1.6)
@shot('B04','b04-0.10')
def _(s):   # one second
    y=yc(s,'oak_lkm',yaw=10,emo='angry',look=(.4,0),z0=1.5,z1=2.1,cy=.43); W0=s.T; a=W0('b04:ounce')-.1; s.grade(sat=1.05,tint=(1.10,.88,.88)); y.do(a,dur=.25,lid=.05,eye=1.12,browa=-17,look=(0,0)); y.tremble(a,s.dur+.2,.9); y.do(-1,dur=.01,teeth=0)
    def fl(c,t):
        g=smooth((t-a)/.5)
        for sg in(-1,1):
            x,yy,p=bpx(y,'head',(sg*9.6+2.6,1.0,24))(t)
            for j in range(3): h=p*.10*g*(.8+.25*math.sin(t*17+j*2)); xx=x+(j-1)*p*.026; q=spline([(xx-p*.018,yy+p*.035),(xx-p*.02,yy),(xx+p*.006*math.sin(t*13+j),yy-h),(xx+p*.02,yy),(xx+p*.018,yy+p*.035)]); c.drawPath(q,fill(('ff5a2a','ffb52e','ff7a2a')[j],.85*g))
    s.prop(fl,'mid'); s.sfx(a,'steamhiss',-7); s.sfx(.1,'heartbeat',6); s.shake(a,6,1.2); vign(s,.7,'4a0818',.8)
@shot('B04b','b04:swallowed-0.12')
def _(s):   # three years, from the shoes up to the throat
    s.plate('oak_lkm'); W0=s.T; D=s.dur; r=W0('b04:rises')-.1; e=W0('b04:throat')+.05; y=you(s,(9.8,1.0,0),yaw=8,emo='angry',look='cam',order=5,bndl=.5); y.do(-1,dur=.01,R=(7,-36,8,'fist',0),L=(7,-36,8,'fist',0)); y.tremble(0,D+.2,.8); y.do(e-.1,dur=.12,mopen=.35,teeth=1,browh=2,hpitch=-7,sh=9); y.mcap=.35; s.grade(sat=1.0,tint=(1.06,.90,.90))
    def lv(t): return .10+.12*smooth(t/.6)+.12*smooth((t-.9)/.5)+.62*smooth((t-r)/(e-r))
    def f(c,t):
        x,yb,p=pk(s,9.8,1.0,0); H=p*1.28*lv(t); top=yb-H; q=spline([(x-p*.05,yb),(x-p*.075,(yb+top)/2),(x-p*.05,top),(x,top-p*.05-8*math.sin(t*12)),(x+p*.05,top),(x+p*.075,(yb+top)/2),(x+p*.05,yb)]); c.drawPath(q,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kScreen,Color=fill('ff3a2a',.55).getColor(),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,p*.05))); c.drawPath(q,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kScreen,Color=fill('ff8a3a',.55).getColor(),MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,p*.018)))
        for i in range(12): u=(t*1.3+i*.083)%1; xx=x+p*.16*math.sin(i*2.4+t*2); yy=yb-(H+p*.3)*u; c.drawCircle(xx,yy,p*.014*(1-u)+1,fill('ffd06a',.9*(1-u)))
    s.prop(f,'mid'); s.sfx(0,'heartbeat',5); s.sfx(1.0,'heartbeat',6); s.sfx(2.0,'heartbeat',7); s.sfx(r,'steamhiss',-5); s.sfx(r+.2,'magic_shimmer',-10); s.shake(r,7,1.6); vign(s,.6,'4a0818',.8); cm(s,0,9.8,1.0,.55,1.7); cm(s,r,9.8,1.0,.70,1.8,dur=.1); cm(s,r+.12,9.8,1.0,1.18,2.7,dur=e-r,ease='smooth')
def fant(s): s.grade(**RED_); speed(s,.5,.48,a=.22,col='ffd0c0',r0=760,n=26); vign(s,.75,'3a0010',.05); return s
@shot('B05','b05-0.10')
def _(s):   # what it would look like: collar
    s.plate('oak_lkm',blur=4,fg=False); fant(s); W0=s.T; D=s.dur; k=W0('b05:grab')-.02; y=you(s,px=(760,2010),ppm=930,yaw=52,hyaw=-6,emo='angry',look=(.8,0),order=6,bnd=0); a=tessa(s,px=(1500,1990),ppm=930,yaw=-48,emo='smug',look=(-.7,0),order=5); y.do(k-.22,dur=.18,R=(12,-16,-6,'claw',0),L=(12,-16,-6,'claw',0),lean=-8); y.touch(k-.04,'L',lambda t:a.bone('chest',t,(-4,14,15)),.07,'fist'); y.touch(k-.04,'R',lambda t:a.bone('chest',t,(6,14,16)),.07,'fist'); y.do(k-.04,dur=.1,lean=12); a.do(k+.02,dur=.10,emo='shock',lean=-4,lift=.0,sh=12,hpitch=-7); a.do(k+.2,dur=.25,lift=.05,R=(22,4,6,'open',0),L=(22,4,6,'open',0)); y.tremble(k,D,.6); mq(a,k+.05); 
    s.sfx(0,'timewarp',-6); s.sfx(k,'catch',5); s.sfx(k,'sigh_cloth',4); s.shake(k,16,.3); flash(s,0,.8,.14,'ff6a5a'); s.cam(0,.5,.52,1.08); s.cam(k,.5,.52,1.24,dur=.12,ease='out'); s.cam(k+.14,.5,.52,1.30,dur=D)
@shot('B05b','b05:slam-0.10')
def _(s):   # lockers
    s.plate('oak_lkm'); fant(s); W0=s.T; D=s.dur; k=W0('b05:slam')+.10; y=you(s,(9.0,1.15,0),yaw=70,hyaw=-16,emo='angry',look=(.8,0),order=6,bnd=0); a=tessa(s,(9.95,1.20,0),yaw=-62,hyaw=14,emo='scared',look=(-.7,0),order=5); y.do(-1,dur=.01,R=(-2,2,42,'fist',0),L=(2,2,42,'fist',0),lean=8); y.do(0,dur=k,ease='in',at=(9.45,1.40,0)); a.do(0,dur=k,ease='in',at=(10.25,1.62,0),lift=.10); a.do(k,dur=.06,squash=.05,hpitch=-12,emo='shock',R=(28,8,4,'open',0),L=(28,8,4,'open',0)); a.do(k+.1,dur=.2,squash=0); y.do(k,dur=.1,lean=17)
    def dent(c,t):
        if t<k: return
        x,yy,p=pk(s,10.3,1.78,1.05); g=back(clamp((t-k)/.12)); q=blobpath(8,p*.44*g,16,.22,1.35); q.offset(x,yy); c.drawPath(q,fill('14306a',.55)); [c.drawPath(poly([(x+math.cos(b)*p*.42*g,yy+math.sin(b)*p*.56*g),(x+math.cos(b)*p*.66*g,yy+math.sin(b)*p*.86*g)],False),stroke('14306a',7,.8)) for b in np.linspace(0,6.1,11)]
    s.prop(dent,'back'); impact(s,k,(10.25,1.7,1.1),420,'back'); flash(s,k,.7,.10); s.sfx(k,'clang',5); s.sfx(k,'thump',9); s.sfx(k+.05,'doorrattle',3); s.shake(k,34,.5); cm(s,0,9.6,1.3,.95,1.5); cm(s,k,9.95,1.4,.95,2.0,dur=.1,ease='out')
@shot('B05c','b05:scream-0.10')
def _(s):   # until your lungs give out
    s.plate('oak_lkm',blur=6,fg=False); fant(s); W0=s.T; D=s.dur; k=.12; e=W0('b05:give')+.05; y=you(s,px=(1150,1950),ppm=960,yaw=22,emo='yell',look=(.3,.1),order=5,bnd=0,speaker='NOBODY'); y.mcap=1.; y.do(-1,dur=.01,mopen=.1); y.do(k,dur=.12,mopen=1.,smile=-.7,hpitch=-14,sh=8,R=(12,-14,16,'fist',0),L=(12,-14,16,'fist',0),lid=.9); y.wob(k,e,'hroll',2.4,13); y.do(e,dur=.25,mopen=.12,hpitch=8,sh=-2,emo='tired',lid=.6); s.prop(lambda c,t:rays(s,*bpx(y,'head',(0,-8,20))(t)[:2],t,'ffd9a0',.30*(1 if k<t<e else 0),18)(c,t),'back')
    for i in range(4): s.prop(lambda c,t,i=i:(lambda u,b:c.drawOval(sk.Rect.MakeLTRB(b[0]-900*u,b[1]-700*u,b[0]+900*u,b[1]+700*u),stroke('ffffff',26*(1-u)+2,.8*(1-u))) if 0<u<1 else None)((t-k-.2*i)/.6,bpx(y,'head',(0,-8,20))(max(t,.02))),'mid')
    s.sfx(k,'steamhiss',0); s.sfx(k,'whoosh_fast',4); s.sfx(e,'breath',4); s.shake(k,20,e-k); s.cam(0,.5,.47,1.15); s.cam(k,.5,.47,1.42,dur=.14,ease='out'); s.cam(e,.5,.47,1.25,dur=.4)
@shot('B06','b06-0.10')
def _(s):   # instead
    s.plate('oak_lkm'); W0=s.T; D=s.dur; dn=W0('b06:down')-.2; y=you(s,(9.35,1.05,0),yaw=26,emo='angry',look=(.7,0),order=5,pack=1,bndl=.42); a=tessa(s,(10.45,1.0,0),yaw=-40,emo='smug',look=(-.6,0),order=4,pose='hips'); y.do(-1,dur=.01,R=(7,-36,8,'fist',0),L=(7,-36,8,'fist',0),sh=6); y.do(.45,dur=.5,emo='tired',sh=-2,R=(5,-41,6,'relax',0),L=(5,-41,6,'relax',0)); y.do(dn,dur=.25,R=(9,-21,33,'grip',-10),look=(-.3,-.7),hpitch=9); y.hold(dn+.08,'R',phonep(1.25)); a.do(1.2,dur=.3,look=(.3,.4)); a.do(1.6,dur=.3,look=(-.6,-.3),emo='curious'); flash(s,0,.9,.16); s.prop(lambda c,t:(lambda b:glow(c,b[0],b[1],b[2]*.36,'ffc36a',.40*smooth((t-dn-.2)/.2)))(bpx(y,'head',(0,-14,22))(t)),'top')
    s.sfx(0,'record_scratch',-4); s.sfx(.5,'breath',5); s.sfx(dn,'pop',-3); s.cx0=9.8; cm(s,0,9.8,1.0,1.0,1.6); cm(s,.02,9.45,1.0,1.02,2.1,dur=D,ease='smooth')
@shot('B06b','b06:screen-0.15')
def _(s):   # what is left
    s.plate('oak_lkm',blur=12,fg=False); W0=s.T; D=s.dur; n=W0('b06:Two')-.05; f=W0('b06:left')-.1; lv=lambda t:lerp(1.,.955,smooth((t-n)/1.0)); s.prop(lambda c,t:c.drawRect(SCREEN,fill('1b1240',.35)),'screen')
    def p(c,t): c.save(); c.translate(960,590+18*math.sin(t*1.6)); c.rotate(-5+1.2*math.sin(t*1.3)); c.scale(1.13+.04*t,1.13+.04*t); phoneview(c,t,lv(t),max(0,1-abs(t-f)/.4)); c.restore(); L=s.getlight(t); bighand(c,L,690+4*math.sin(t*1.6),930+18*math.sin(t*1.6),19,-58,'grip','R')
    s.prop(p,'screen'); [s.sfx(n+.25*i,'beep',-7) for i in range(4)]; s.sfx(f,'dong_low',-2); s.sfx(.05,'phone_typing',-12)
@shot('B07','b07-0.12')
def _(s):   # the price of a fight
    y=yc(s,'oak_lkm',yaw=10,emo='angry',look=(-.6,-.2),z0=1.12,z1=1.24,cy=.5); W0=s.T; k=W0('b07:afford')-.05; y.do(-1,dur=.01,R=(20,4,28,'fist',0)); y.do(k,dur=.35,R=(20,-2,28,'open',0),emo='sad',look=(-.6,-.4)); y.do(k+.55,dur=.3,look=(0,0),emo='tired')
    A=bpx(y,'wrR',(0,6,6))
    def f(c,t):
        for i in range(5):
            u=(t-k-.10-.06*i)
            if u<0: continue
            x,yy,p=A(k+.12); a=(-3.5+.36*i); r=p*.40*(1-math.exp(-5*u)); gfx_bill_leaf(c,x+math.cos(a)*r+16*math.sin(t*3+i),yy-p*.10+math.sin(a)*r+p*.42*u*u,p*.24,30*math.sin(t*2.6+i*1.4))
    s.prop(f,'mid'); s.sfx(k,'bills_flutter',2); s.sfx(k+.5,'breath',2)
@shot('B08','b08-0.10')
def _(s):   # five steps, five dollars
    s.plate('oak_lk'); W0=s.T; D=s.dur; a0=W0('b08:five')-.05; sh=W0('b08:shove')-.1; y=you(s,(8.05,.95,0),yaw=60,hyaw=-20,emo='worried',look=(.7,-.3),order=5,pack=1,bndl=.42); a=tessa(s,(11.1,1.05,0),yaw=-40,emo='smug',look=(-.6,0),order=5,pose='crossed')
    for i in range(5):
        X=8.55+.46*i; k=a0+.22*i; decal(s,X,.80+.22*(i%2),lambda c,t,k=k:(lambda g:(shoeprint(c,2.1*g,'ffd23f',1-.8*smooth((t-sh)/.5)) if g>.01 else None))(pop(t,k,.2)),rot=-90); s.sfx(k,'beep',-1); s.sfx(k,'pop',-3)
        s.prop(lambda c,t,X=X,k=k,i=i:(lambda g,q:gfx_bill_leaf(c,q[0],q[1]-8*math.sin(t*4+i)-260*smooth((t-sh-.05*i)/.6)**2,q[2]*.33*g*(1-smooth((t-sh-.05*i)/.6)),(-8,6)[i%2]) if g>.01 else None)(pop(t,k+.05,.22),pk(s,X,.9,.42)),'mid')
    y.do(sh,dur=.35,emo='tired',look=(0,-.7)); a.do(sh+.1,dur=.25,emo='laugh'); a.laugh(sh+.1,D,.8); mq(a,sh+.12); s.sfx(sh,'bills_flutter',0); s.cx0=9.6; cm(s,0,8.6,1.0,.75,1.7); cm(s,.1,9.6,1.0,.75,1.5,dur=1.7); cm(s,sh,8.7,1.0,.85,1.9,dur=.8)
@shot('B09','b09-0.10')
def _(s):   # turn round
    s.plate('oak_lkm'); W0=s.T; D=s.dur; k=W0('b09:turn')-.05; y=you(s,(9.55,.95,0),yaw=40,emo='tired',look=(.3,-.6),order=6,pack=1,bndl=.42); a=tessa(s,(10.5,1.1,0),yaw=-40,emo='smug',look=(-.6,0),order=4,pose='hips'); y.do(k,dur=.45,yaw=-74); y.walk(k+.5,D+.7,(8.3,.95,0),swing=.4); a.do(k+.6,dur=.25,L=(34,12,4,'open',0),emo='grin'); a.wob(k+.8,D,'hroll',5,3); mq(a,k+.65); s.sfx(k,'shoe_squeak',-4); s.sfx(k+.7,'footsteps_walk',-3); beep(s,y,k+.85,-1); s.cx0=9.8; cm(s,0,9.9,1.0,.95,1.55); cm(s,.02,9.5,1.0,.95,1.7,dur=D,ease='lin')
@shot('B09b','b09:limp-0.12')
def _(s):   # one leg in front of the other
    s.plate('oak_rev'); W0=s.T; D=s.dur; y=you(s,(1.3,-.35,0),yaw=-118,emo='tired',look=(0,-.6),order=6,pack=1,bndl=.41); y.walk(-.2,D+.5,(-.55,.05,0),swing=.3); y.wob(0,D+.5,'side',6,1.35); y.wob(0,D+.5,'crouch',.05,1.35,1.); y.do(-1,dur=.01,lean=10,slump=.7); a=s.actor('h1',(-2.6,.9,0),cast=crowd_look(34),yaw=40,emo='curious',look=(.4,0),speaker='NOBODY',order=2); b=s.actor('h2',(-2.1,-.6,0),cast=crowd_look(52),yaw=30,emo='neutral',look=(.4,0),speaker='NOBODY',order=3); idle(a,1,D); idle(b,2,D); s.sfx(0,'footsteps_walk',-2); [beep(s,y,.25+.62*i,-3) for i in range(3)]; s.sfx(D-.35,'bell',-6); s.cx0=0; cm(s,0,.6,-.2,.95,1.45); cm(s,.02,-.4,0,.95,1.6,dur=D,ease='lin')
