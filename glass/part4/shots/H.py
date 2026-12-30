import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
def bike(s,X,Y,lock=lambda t:None,xf=lambda t:(0,0,0),layer='back'):
    """parked in the rack; lock(t) → (open, broken) or None"""
    def f(c,t):
        dx,rl,ped=xf(t); x,y,p=pk(s,X+dx,Y,0); c.save(); c.translate(x,y); c.scale(p/100,p/100); c.drawOval(sk.Rect.MakeLTRB(-86,-5,88,7),fill('2a2050',.30)); bikep(c,1,rl,ped); l=lock(t)
        if l: c.save(); c.translate(28,-22); c.rotate(14); ulock(c,.92,*l); c.restore()
        c.restore()
    s.prop(f,layer)
@shot('H01','h01-0.12')
def _(s):   # Thursday, rain
    s.plate('rack_wide'); s.cx0=0; D=s.dur; rainy(s,150,.55); bike(s,1.75,1.9); c_=s.actor('chloe',(4.3,1.2,0),yaw=-70,emo='smug',look=(-.7,-.1)); c_.do(-1,dur=.01,R=(8,-20,22,'grip',0)); c_.hold(-1,'R',lambda c,a=None,h=None,ang=0:(c.translate(0,10),ulock(c,.8,.4))); c_.walk(-.3,D+.4,(2.7,1.12,0)); c_.do(0,dur=.1,hyaw=36,look=(-.5,0)); s.sfx(.2,'footsteps_walk',-6); ap(s,0,.6,1.8,1.6,1.25); ap(s,.05,2.1,1.6,1.10,1.62,dur=D)
@shot('H01b','h01:snaps-0.30')
def _(s):   # click
    s.plate('rack_mid'); s.cx0=1.6; W0=s.T; D=s.dur; h=W0('h01:snaps')+.12; rainy(s,130,.5,ground=1.6); bike(s,1.35,1.9,lambda t:(max(0,.9*(1-clamp((t-h+.12)/.12))) if t>h-.5 else .9,0)); c_=s.actor('chloe',(2.50,1.45,0),yaw=-52,emo='smug',look=(-.8,-.8),sit=.40,sitting=1,seat=.40,fwd=-20,lean=22,fpit=-50); LK=lambda t:(1.72,1.55,.30); c_.touch(-1,'R',lambda t:(1.80,1.5,.34),.01,'grip'); c_.touch(-1,'L',lambda t:(1.62,1.5,.62-.16*clamp((t-h+.12)/.12)),.01,'grip'); c_.touch(h+.3,'L',None,.3); c_.touch(h+.3,'R',None,.3); c_.do(h+.05,dur=.2,emo='grin'); c_.do(h+.35,dur=.4,yaw=-30,look=(-.8,.3),emo='smug',lean=6); c_.do(h+.4,dur=.3,pose='clasp')
    s.prop(lambda c,t:PR.burst(c,*pk(s,1.66,1.5,.36)[:2],t-h,r=230,n=14,col='ffe27a'),'mid'); s.sfx(h,'metalsnap',6); s.sfx(h+.02,'clang',-8); s.shake(h,6,.2); ap(s,0,1.95,1.5,.62,1.55); ap(s,h,1.82,1.5,.56,2.0,dur=.15,ease='out'); ap(s,h+.35,1.95,1.5,.70,1.7,dur=.8)
@shot('H02','h02-0.12')
def _(s):   # the audience
    s.plate('rack_oak'); s.cx0=-3.6; W0=s.T; D=s.dur; rainy(s,140,.5,ground=-3.6); q=W0('h02:hide')-.1
    a=s.actor('sienna',(-4.0,3.5,0),yaw=30,emo='grin',look=(.8,.1)); b=bree(s,(-4.2,3.6,0),yaw=-20,emo='grin',look=(.7,.1)); a.do(.25,dur=.35,ease='back',at=(-3.50,3.5,0)); b.do(.45,dur=.35,ease='back',at=(-4.88,3.6,0)); a.do(-1,dur=.01,pose='hidemouth'); a.laugh(.6,D+1); b.laugh(.8,D+1); a.wob(0,D+1,'side',5,.9); b.wob(0,D+1,'side',-5,.8); b.do(1.6,dur=.3,look=(.8,.4)); a.do(D-.5,dur=.2,emo='shock',at=(-3.72,3.5,0),look=(.9,0)); a.do(D-.48,dur=.1,mopen=0)
    trunk(s)
    s.sfx(.25,'whoosh_soft',-6); s.sfx(.8,'crowd_laugh',-20); ap(s,0,-4.1,3.5,1.35,1.35); ap(s,.03,-4.1,3.5,1.25,1.75,dur=D)
@shot('H02b','h02:waiting-0.12')
def _(s):   # and here comes the show
    s.plate('rack_wide'); s.cx0=0; D=s.dur; rainy(s,160,.55); trunk(s); bike(s,1.75,1.9,lambda t:(0,0)); a=s.actor('sienna',(-3.22,3.45,0),yaw=30,emo='smug',look='tum'); b=bree(s,(-4.80,3.5,0),yaw=30,emo='grin',look='tum'); a.wob(0,D+1,'side',5,.9); y=ty(s,(5.0,1.15,0),yaw=-70,emo='gentle',look=(-.6,0),wet=.6); y.walk(-.4,D-.35,(2.75,1.02,0)); y.do(0,dur=.1,hyaw=34); y.do(D-.3,dur=.25,emo='curious',look=(-.6,-.7)); s.sfx(0,'footsteps_walk',-4); s.sfx(1.2,'splash',-16); ap(s,0,-.2,1.8,1.25,1.08); ap(s,.03,-.3,1.8,1.2,1.16,dur=D)
@shot('H03','h03-0.12')
def _(s):   # nobody? nobody
    s.plate('rack_mid'); s.cx0=1.6; W0=s.T; D=s.dur; rainy(s,130,.5,ground=1.6); bike(s,1.35,1.9,lambda t:(0,0)); y=ty(s,(2.42,1.45,0),yaw=-34,emo='suspicious',look=(-.7,-.8),wet=.6,sit=.40,sitting=1,seat=.40,fwd=-22,lean=14,fpit=-50); y.do(.15,dur=.18,hyaw=34,look=(.9,.1)); y.do(.62,dur=.18,hyaw=-26,look=(-.9,.1)); y.do(1.05,dur=.2,hyaw=0,look=(-.7,-.8),emo='bored'); y.touch(1.0,'R',(1.72,1.5,.52),.3,'thumb'); y.do(-1,dur=.01,L=(5,-26,20,'relax',0)); s.sfx(.15,'whoosh_soft',-10); s.sfx(.62,'whoosh_soft',-10); ap(s,0,2.1,1.5,.72,1.75); ap(s,.03,2.0,1.5,.68,1.95,dur=D)
@shot('H03b','h03:hook-0.14')
def _(s):   # one thumb against hardened steel
    s.plate('rack_mid',blur=9,fg=False); W0=s.T; D=s.dur; k=W0('h03:inside')-.1; p0=W0('h04:pull')-.05; h=W0('h04:pull')+.52
    def f(c,t):
        g=clamp((t-p0)/(h-p0)) if t<h else 0; br=back(clamp((t-h)/.16),1.6) if t>h else 0; jj=5*math.sin(t*80)*g+(16*math.sin((t-h)*70)*math.exp(-10*(t-h)) if t>h else 0); c.save(); c.translate(960+jj,540)
        # the wheel behind: tyre and spokes
        hx,hy=-520,360; c.drawCircle(hx,hy,1010,stroke(INK,150)); c.drawCircle(hx,hy,1010,stroke('4a4668',118)); c.drawCircle(hx,hy,925,stroke('e6ebfa',30)); [ (c.drawPath(poly([(hx,hy),(hx+math.cos(a)*915,hy+math.sin(a)*915)],False),stroke(INK,17)),c.drawPath(poly([(hx,hy),(hx+math.cos(a)*915,hy+math.sin(a)*915)],False),stroke('c9d2e4',8))) for a in np.arange(.1,6.3,math.pi/9)]
        # her hand from the right, thumb hooked under the arch
        u=smooth((t-.02)/max(.2,k-.02)); px,py=lerp(760,96,u)+ (70*back(clamp((t-h)/.14),1.4) if t>h else 26*g), lerp(40,10,u)-(150*back(clamp((t-h)/.14),1.4) if t>h else 34*g)
        c.save(); c.translate(px,py); sl=limb([(1000,520),(560,260),(330,120)],[190,170,150]); c.drawPath(sl,stroke(INK,34)); c.drawPath(sl,fill('a9b0c4')); cu_=limb([(420,170),(320,115)],[160,152]); c.drawPath(cu_,stroke(INK,34)); c.drawPath(cu_,fill('c0c6d8')); 
        for j in range(4): X=130+j*8; Y=-60+j*74; fg=limb([(260,Y+20),(X-10,Y),(X+70,Y+38)],[52,48,42]); c.drawPath(fg,stroke(INK,28)); c.drawPath(fg,fill('ffffff'))
        pm=limb([(280,90),(180,60)],[150,140]); c.drawPath(pm,stroke(INK,30)); c.drawPath(pm,fill('ffffff')); [c.drawPath(spline([(90+j*4,-40+j*66),(150,-30+j*66),(196,-14+j*62)],False),stroke('cfcbe8',10)) for j in range(1,4)]
        th=limb([(200,-10),(20,-70),(-150,-66)],[72,62,54]); c.drawPath(th,stroke(INK,30)); c.drawPath(th,fill('ffffff')); c.drawPath(spline([(-176,-92),(-150,-102),(-118,-98)],False),stroke('ffe0e6',16)); c.restore()
        c.save(); c.translate(-90,330); st=1+.10*g; c.scale(15*(1-.03*g),15*st); ulock(c,1,0,br); c.restore()
        c.restore()
        if t>h: PR.burst(c,1090,560,t-h,r=720,n=24,col='ffe27a'); chips(c,1090,600,t-h,3.4,22,('c9d2e4','8f99c0','ffd23f'))
    s.prop(f,'screen'); rainy(s,60,.35); s.sfx(k,'clink',-6); s.sfx(p0,'metalsqueeze',4); s.sfx(h,'metalsnap',10); s.sfx(h,'crack3',2); s.shake(h,14,.3); s.cam(0,.5,.5,1.04); s.cam(p0,.5,.5,1.16,dur=h-p0); s.cam(h,.5,.5,1.06,dur=.15,ease='out')
@shot('H05','h05-0.12')
def _(s):   # evidence, gone
    s.plate('rack_mid'); s.cx0=1.6; W0=s.T; D=s.dur; rainy(s,130,.5,ground=1.6); bike(s,1.0,1.9); q=W0('h05:broken')+.15; e=W0('h05:bag')+.05; y=ty(s,(2.10,1.45,0),yaw=20,emo='bored',look=(.3,-.8),wet=.6,pack=0,sit=.40,sitting=1,seat=.40,fwd=-22,lean=12,fpit=-50); P=lambda t:(lerp(1.72,2.62,smooth((t-q)/(e-q))),1.15,lerp(.52,.56,smooth((t-q)/(e-q)))+.22*math.sin(math.pi*clamp((t-q)/(e-q)))-.16*smooth((t-e)/.15)); y.touch(-1,'R',lambda t:P(min(t,e)),.01,'grip'); y.touch(-1,'L',(2.78,1.12,.50),.01,'grip')
    def lk(c,t):
        if t<e+.14: x,yy,p=pk(s,*P(t)); c.save(); c.translate(x,yy+p*.10); c.rotate(-20+40*smooth((t-q)/(e-q))); c.scale(p/100*.85,p/100*.85); ulock(c,1,.1,1); c.restore()
    s.prop(lk,'mid'); s.prop(lambda c,t:(lambda x,yy,p:(c.save(),c.translate(x,yy+3*math.exp(-8*max(0,t-e-.1))*math.sin(40*(t-e-.1))*(t>e+.1)),c.scale(p/100*1.08,p/100*1.08),groundbag(c),c.restore()))(*pk(s,2.66,1.05,0)),'front'); y.touch(e+.1,'R',(2.62,1.05,.52),.2,'flat'); y.do(e+.25,dur=.25,emo='smug',look=(0,.1),hroll=5); y.do(e+.25,dur=.1,mopen=0); s.sfx(e+.1,'clink',2); s.sfx(e+.14,'sigh_cloth',0); ap(s,0,2.2,1.3,.72,2.0); ap(s,.03,2.3,1.3,.74,2.2,dur=D)
def rider(s,X0,X1,Y,D,wave=None):
    v=(X1-X0)/D; X=lambda t:X0+v*t; ped=lambda t:t*7.
    bike(s,0,Y,lambda t:None,lambda t:(X(t),v*t/.33,ped(t)),'mid'); y=ty(s,(X0-.16,Y+.02,0),yaw=74,emo='happy',look=(.7,.1),wet=.6,sit=.86,sitting=1,seat=.86,fwd=12,flift=20,lean=14,fpit=0,order=-1); y.do(0,dur=D,ease='lin',at=(X1-.16,Y+.02,0)); 
    y.wob(-1,D+1,'fRu',7,1.12); y.wob(-1,D+1,'fLu',7,1.12,3.14); return y,X,ped
@shot('H06','h06-0.12')
def _(s):   # bye
    s.plate('rack_wide'); s.cx0=0; W0=s.T; D=s.dur; rainy(s,160,.55); a=s.actor('sienna',(-3.22,3.45,0),yaw=40,emo='shock',look='tum',mopen=0); b=bree(s,(-4.80,3.5,0),yaw=40,emo='shock',look='tum'); a.wob(0,D+1,'side',3,.9); trunk(s); y,X,ped=rider(s,.45,2.9,1.35,D); y.touch(-1,'L',lambda t:(X(t)+.24,1.35,.99),.01,'grip'); w=W0('h06:wave')-.1; y.touch(-1,'R',lambda t:(X(t)+.22,1.2,.99),.01,'grip'); y.touch(w,'R',None,.2); y.do(w,dur=.25,R=(6,34,-22,'open',0),hyaw=-92,look=(-.8,.1),twist=-16); y.wob(w+.2,D+1,'hroll',5,2.4); [y.do(w+.3+.22*i,dur=.2,R=(6,35,-24+(9 if i%2 else -7),'open',18 if i%2 else -18)) for i in range(8)]
    s.prop(lambda c,t:[(lambda x,yy,p:c.drawPath(spline([(x,yy),(x-20-14*j,yy-30-12*j),(x-60-20*j,yy-26-10*j)],False),stroke('e6f0ff',5,.7)))(*pk(s,X(t)-.80,1.3,.02+.03*(int(t*16+j)%3))) for j in range(3)],'mid'); s.sfx(0,'bike_pass',4); s.sfx(w+.1,'coin_ding',-8); s.sfx(w+.35,'coin_ding',-10); ap(s,0,.1,1.8,1.10,1.55); ap(s,.03,1.9,1.5,1.05,1.95,dur=D)
@shot('H06b','h06:toward-0.02')
def _(s):   # three jaws
    s.plate('rack_oak'); s.cx0=-3.6; W0=s.T; D=s.dur; rainy(s,140,.5,ground=-3.6); a=s.actor('sienna',(-3.02,2.5,0),yaw=40,emo='shock',look=(.8,0)); b=bree(s,(-5.15,2.6,0),yaw=36,emo='shock',look=(.8,0)); d=s.actor('chloe',(-4.1,2.1,0),yaw=30,emo='shock',look=(.8,0)); d.do(-1,dur=.01,R=(16,-14,22,'open',0),L=(16,-14,22,'open',0)); d.do(.6,dur=.25,emo='angry'); a.do(-1,dur=.01,pose='hidemouth'); b.do(.35,dur=.2,look=(-.2,0),hyaw=-20); b.do(.9,dur=.25,pose='shrug',emo='worried'); [x_.do(0,dur=.01,mopen=.5) for x_ in(a,b)]; d.do(.65,dur=.1,pose='chest2'); s.sfx(.02,'record_scratch',-6); s.sfx(.6,'thump',-6); s.fade(0,.08,.35,0,col='ffffff'); ap(s,0,-4.1,2.3,1.15,1.55); ap(s,.02,-4.1,2.3,1.2,1.75,dur=D)
