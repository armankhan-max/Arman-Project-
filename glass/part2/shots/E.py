import sys; sys.path.insert(0,'/root/cartoon/films/glass2/shots')
from _pp import *
@shot('E01','e01-0.12')
def _(s):   # the chest, the fight
    W0=s.T; ti=W0('e01:tightens')-.1; f=W0('e02:fight')-.05; dr=W0('e02:drains')-.1; D=s.dur
    y=cu(s,'rest_front','tum',x=1150,y=1610,ppm=840,blur=9,z0=1.14,z1=1.30,cy=.43,yaw=0,emo='scared',gl=1,look=(.6,.1)); y.do(-1,dur=.01,lean=6); y.do(.15,look=(0,-.2),dur=.3,emo='hurt'); y.do(ti-.25,dur=.25,R=(-13,-14,18,'claw',0)); y.do(ti,dur=.12,sh=10,squash=.04,R=(-13,-14,17,'fist',0),hpitch=5); y.tremble(ti,f+.2,1.2); y.do(ti+.1,emo='scared',dur=.2)
    y.do(f+.1,emo='sad',dur=.4,sh=0,squash=0); y.do(dr,dur=.7,slump=1.2,hpitch=15,lean=11,R=(5,-43,6,'relax',0),emo='tired',lid=.62); y.do(dr+.5,look=(0,-.9),dur=.3)
    for sd,x,ph in((-1,560,0),(1,1740,1)): pass
    def dk(c,t):
        a=smooth((t-ti)/.4)*(1-.35*smooth((t-dr)/.8))*(.75+.25*math.sin(t*9)); c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1060,[sk.Color(40,16,110,0),sk.Color(40,16,110,0),sk.Color(36,14,96,int(205*a))],[0,.42,1])))
    s.prop(dk,'screen')
    def drainp(c,t):   # colour runs out of the picture from the top down
        k=smooth((t-dr+.05)/.95)
        if k<=0: return
        Y=1080*k*1.15; wv=[(x,Y+16*math.sin(x*.012+t*7)) for x in range(-20,1960,60)]; p=poly([(-20,-20)]+wv+[(1960,-20)]); q=sk.Paint(Color=sk.Color(150,156,190,255),BlendMode=sk.BlendMode.kSaturation); q.setAlphaf(.80); c.drawPath(p,q); c.drawPath(poly(wv,False),stroke('ffffff',5,.7*(1-k)))
    s.prop(drainp,'screen')
    [s.sfx(.1+.62*i,'heartbeat',5-2*i) for i in range(4)]; s.sfx(ti,'metalcreak',-14); s.sfx(dr,'drain',3); s.sfx(dr+.3,'breath',-2)
@shot('E02','e03-0.20')
def _(s):   # she lets go
    s.plate('rest_side'); W0=s.T; k=W0('e03:completely')+.10; D=s.dur; stream(s,lambda t:1.,hit=lambda t:(lambda h:(pk(s,0,1.66,1.0)[0],h[1]-h[2]*.20))(bpx(y,'head')(t)) if t>k+.12 else None)
    y=tumlean(s,emo='tired',look=(.2,-.7)); y.do(W0('e03:let')-.1,emo='closed',dur=.3); y.do(k-.35,dur=.3,hpitch=6); y.do(k,dur=.17,ease='grav',lean=58,hpitch=30,at=(0,1.02,0)); y.do(k+.17,dur=.12,lean=53); y.do(k+.30,dur=.15,lean=57); y.do(k+.1,emo='hurt',dur=.1); y.do(k+.05,dur=.5,wet=.6)
    c=s.actor('chloe',(-.05,.42,0),yaw=60,emo='angry',look=(.4,-.1),order=1,pink=.8); a=s.actor('sienna',(.22,.38,0),yaw=64,emo='angry',look=(.4,-.1),order=0)
    for g,ln in((c,34),(a,36)): g.do(-1,dur=.01,lean=ln); strain(g,0,k,1.5); slip(s,g,0,k-.05,3.6)
    pushon(c,y,(('R',(-11,2,-4)),('L',(-13,-5,-6)))); pushon(a,y,(('R',(-9,6,-8)),('L',(2,10,-13))))
    for g,dl in((c,.02),(a,.06)): [g.touch(k+.02+dl,h,None,.12) for h in'RL']; g.do(k+dl,dur=.16,ease='out',lean=50,emo='shock',at=(g.pos.v0[0],g.pos.v0[1]+.12,0),R=(18,22,20,'open',0),L=(20,18,18,'open',0)); g.wob(k+.15,k+.75,'lean',9,2.6); g.do(k+.35,dur=.35,lean=12,emo='wow',pose='rest'); g.do(k+.8,dur=.25,emo='grin',pink=.15)
    splashes(s,[(k+.15,lambda t:pk(s,0,1.60,.98),3.2,50,-100,75),(k+.22,lambda t:pk(s,0,1.70,.95),2.2,30,-70,50)]); s.sfx(0,'faucet',-13); s.sfx(k,'whoosh_soft',2); s.sfx(k+.15,'splash',9); s.sfx(k+.15,'thump',0); s.shake(k+.15,20,.4)
    headwater(s,y,lambda t:smooth((t-k-.16)/.2)*.8); ap(s,0,0,1.0,1.12,1.65); ap(s,.05,0,1.12,1.14,1.85,dur=k-.1); ap(s,k+.05,0,1.18,1.06,1.60,dur=.2,ease='out')
@shot('E03','e04-0.14')
def _(s):   # straight up the nose
    s.plate('rest_side',blur=2.5); W0=s.T; k=W0('e04:shoots')-.05; n=W0('e04:nose')-.1; D=s.dur
    y=s.actor('tum',(0,1.24,0),yaw=52,emo='hurt',gl=1,look=(.2,.1),wet=.75,order=2); y.do(-1,dur=.01,lean=46,hpitch=6,R=(4,-40,14,'relax',0),L=(4,-40,14,'relax',0)); y.do(k-.2,dur=.25,hpitch=-20,lean=40); y.do(k,emo='scared',dur=.08,lid=.0,wet=1); y.wob(k,D,'hroll',5,6); y.wob(k,D,'hyaw',6,4.5); y.do(k+.05,dur=.1,glr=9,gly=-5); y.wob(k+.1,D,'gly',1.4,8); y.do(n,emo='shock',mopen=.1,dur=.1)
    nose=lambda t:bpx(y,'head',(19,-5,18))(t); stream(s,hit=lambda t:nose(t)[:2]); splashes(s,[(k,nose,3.4,40,-110,60)]+[(k+.18*i,nose,2.6,12,-95-10*(i%3),60) for i in range(1,11)]); s.sfx(0,'faucet',-8); s.sfx(k,'splash',8); s.sfx(n,'gulp',4); s.sfx(n+.4,'splash',0); s.shake(k,10,1.4); ap(s,0,0,1.55,1.04,2.0); ap(s,.05,0,1.62,1.04,2.45,dur=D)
@shot('E04','e05-0.18')
def _(s):   # hair, glasses, cardigan
    s.plate('rest_front',fg=False,blur=1.5); W0=s.T; h=W0('e05:hair'); g=W0('e05:glasses'); ca=W0('e05:cardigan')-.3; so=W0('e05:soaked'); w=W0('e05:waist'); D=s.dur
    y=s.actor('tum',(0,1.0,0),yaw=0,emo='closed',gl=1,wet=1,look=(0,-.2),order=5); y.do(-1,dur=.01,lean=10,hpitch=10,glr=7,gly=-4); y.do(.05,dur=.35,lean=2,hpitch=-2); y.do(g-.1,emo='tired',dur=.2); y.do(g+.1,dur=.25,glr=2,gly=-6); y.wob(ca,D,'sway',1.1,5); y.do(ca,dur=.35,R=(12,-34,14,'open',20),L=(12,-34,14,'open',-20),look=(0,-.8),hpitch=9); y.do(so,emo='sad',dur=.3); y.do(w,look=(0,-.2),dur=.3,hpitch=3)
    c=s.actor('chloe',(.62,.05,0),yaw=-22,emo='laugh',order=1); a=s.actor('sienna',(-.66,.0,0),yaw=22,emo='laugh',order=2); b=bree(s,(-1.35,.2,0),yaw=36,emo='grin',pose='phone',order=3); b.hold(-1,'R',phonep(1.2)); c.do(.1,pose='hidemouth',dur=.3); a.do(.1,pose='tummy',dur=.3); [x.laugh(0,D,v) for x,v in((c,1.3),(a,1.5),(b,1.))]; c.do(so,emo='wow',dur=.2); c.do(so+.5,emo='laugh',dur=.2)
    drips(s,[bpx(y,'head',o) for o in((-16,-18,8),(0,-25,8),(16,-18,8),(-22,-6,4),(22,-6,4))],0,D,.20,r=.011,seed=2); drips(s,[bpx(y,o,p) for o,p in(('wrR',(0,-9,2)),('wrL',(0,-9,2)),('elR',(0,-8,2)),('elL',(0,-8,2)),('pel',(-9,2,12)),('pel',(9,2,12)),('pel',(0,2,13)))],.2,D,.24,r=.012,seed=5)
    def sheet_(c_,t):   # rivulets down the wool
        for i,(x0,sp,ph) in enumerate(((-13,1.2,0),(-8,.9,.4),(8.6,1.05,.2),(13,1.3,.7),(4,.8,.5))):
            for j in range(2): u=((t*sp*.62+ph+j*.5)%1); a_=bpx(y,'chest',(x0+1.2*math.sin(u*7+i),lerp(12,-27,u),13))(t); drop_(c_,a_[0],a_[1],a_[2]*.0085)
    s.prop(sheet_,'mid'); s.prop(lambda c_,t:(c_.translate(*pk(s,0,1.02)[:2]),c_.scale(pk(s,0,1.)[2]/100*1.4,pk(s,0,1.)[2]/100*.36),puddle(c_,.3+.7*smooth(t/3),4,40)),'back'); splashes(s,[(.02,bpx(y,'head',(0,10,14)),2.6,40,-90,95)]); s.sfx(0,'splash',4); s.sfx(.4,'crowd_laugh',-14); [s.sfx(.3+.37*i,f'drip{1+i%3}',-5) for i in range(14)]
    ap(s,0,0,1.0,1.24,2.2); ap(s,g-.35,0,1.0,1.12,2.7,dur=.5); ap(s,ca-.05,0,1.0,1.02,2.35,dur=.8); ap(s,w-.3,0,1.,.98,1.55,dur=1.1)
@shot('E05','e05.end-0.05')
def _(s):   # one last photo
    s.plate('rest_front',fg=False); W0=s.T; k=W0('e06:photo')-.02; ca=W0('e06:cackle'); D=s.dur
    y=s.actor('tum',(0,.95,0),yaw=0,emo='sad',gl=1,wet=1,look=(0,-.6),order=5); y.do(-1,dur=.01,glr=3,gly=-5,slump=.6,hpitch=8)
    c=s.actor('chloe',(.44,.62,0),yaw=-18,emo='laugh',order=3); a=s.actor('sienna',(-.44,.60,0),yaw=18,emo='laugh',order=2); b=bree(s,(-.98,.98,0),yaw=20,emo='laugh',order=6); b.do(-1,dur=.01,R=(9,-8,30,'grip',0)); b.hold(-1,'R',phonep(1.4)); [x.laugh(0,k-.3,1.4) for x in(c,a,b)]
    c.touch(k-.55,'L',(.02,.80,1.66),.25,'peace'); c.do(k-.55,dur=.25,emo='grin',lean=5,hroll=-9,look='cam',R=(-14,-4,26,'relax',0)); a.do(k-.5,dur=.25,L=(17,24,14,'peace',0),emo='grin',hroll=9,look='cam'); b.do(k-.65,dur=.3,R=(26,28,18,'grip',-10),emo='grin',look=(-.7,.45),lean=-5,hroll=-8); b.do(k+.35,emo='laugh',dur=.2); y.do(k-.1,look='cam',dur=.12); y.do(k,emo='closed',dur=.05); y.do(k+.3,emo='sad',dur=.3,look=(0,-.7)); a.laugh(k+.4,D,1.3); c.laugh(k+.4,D,1.3); c.do(k+.4,emo='laugh',dur=.2); a.do(k+.4,emo='laugh',dur=.2)
    drips(s,[bpx(y,'head',(-16,-18,8)),bpx(y,'head',(0,-25,8)),bpx(y,'head',(16,-18,8)),bpx(y,'wrR',(0,-9,2)),bpx(y,'wrL',(0,-9,2))],0,D,.3,r=.011); s.prop(lambda c_,t:(c_.translate(*pk(s,0,.97)[:2]),c_.scale(pk(s,0,1.)[2]/100*1.5,pk(s,0,1.)[2]/100*.36),puddle(c_,1,4,40)),'back')
    def fl(c_,t):
        u=t-k
        if u<0: return
        c_.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',.95*math.exp(-u*7.5)))
        a_=clamp(u/.05)*(1-smooth((u-.55)/.25))
        if a_>.01:
            q=sk.Paint(Color=sk.Color(255,255,255),AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=46); q.setAlphaf(a_); c_.drawRect(sk.Rect.MakeXYWH(22,22,1876,1036),q)
    s.prop(fl,'screen'); s.sfx(k,'shutter',5); s.sfx(k,'flash',-4); s.sfx(ca-.1,'crowd_laugh',-11); ap(s,0,-.12,.8,1.10,1.55); ap(s,k-.6,-.14,.8,1.16,1.72,dur=.35); ap(s,k+.5,-.10,.8,1.12,1.62,dur=.7)
@shot('E06','e07-0.16')
def _(s):   # the shove
    s.plate('rest_sidew'); W0=s.T; k=W0('e07:shove')-.02; h=k+.40; D=s.dur
    y=s.actor('tum',(.05,.38,0),yaw=62,emo='sad',gl=1,wet=1,look=(.2,-.4),order=3); y.do(-1,dur=.01,glr=3,gly=-5); c=s.actor('chloe',(-.05,1.02,0),yaw=-70,emo='smug',order=2,look='tum'); c.do(k-.30,dur=.22,R=(-2,-6,20,'flat',0),L=(-2,-6,20,'flat',0),lean=-5); c.do(k,dur=.10,R=(-2,-4,45,'flat',0),L=(-2,-4,45,'flat',0),lean=20,emo='angry',ease='out'); c.do(k+.4,dur=.3,pose='hips',lean=0,emo='smug'); c.do(k+.5,dur=.4,yaw=-20)
    a=s.actor('sienna',(-.75,1.25,0),yaw=-66,emo='laugh',order=1); a.laugh(0,D); b=bree(s,(-1.3,.62,0),yaw=-60,emo='laugh',pose='phone',order=0); b.hold(-1,'R',phonep(1.2)); c.do(k-.05,dur=.2,at=(-.05,.80,0))
    y.do(k-.02,dur=.40,ease='lin',at=(.12,-1.36,0)); y.do(k-.02,dur=.10,lean=-22,R=(16,8,36,'open',0),L=(16,8,36,'open',0),emo='shock',ease='out'); y.do(k,dur=.12,fRf=24,fLf=10,fRp=30,fLp=24,fRu=8); y.do(h,dur=.07,lean=-4,squash=.09,hpitch=-14,emo='hurt'); y.do(h+.08,dur=.3,squash=0,lean=6,hpitch=14,fRf=6,fLf=4,fRp=0,fLp=0,fRu=0); y.do(h+.05,dur=.35,ease='grav',R=(6,-42,8,'relax',0),L=(6,-42,8,'relax',0)); y.do(h+.35,emo='sad',dur=.3,crouch=.05,slump=.8)
    def f(c_,t):
        x,yy,p=pk(s,.12,-1.5,1.25); PR.burst(c_,x,yy,t-h,r=p*.95,n=15,col='ffffff'); PR.burst(c_,x,yy,t-h-.03,r=p*.65,n=11,col='ffd95a')
    s.prop(f,'mid'); splashes(s,[(k+.02,bpx(y,'chest',(0,0,12)),2.4,30,-60,70),(h,bpx(y,'head',(0,4,0)),2.8,36,-90,90)]); drips(s,[bpx(y,'head',(0,-25,8)),bpx(y,'wrR',(0,-9,2)),bpx(y,'wrL',(0,-9,2))],h+.2,D,.25,r=.012,floor=lambda x,p:pk(s,.12,-1.36)[1])
    def door(c_,t):   # the stall door shakes in its frame
        u=t-h
        if not 0<u<1.1: return
        im=s.img; a_=3.6*math.exp(-3.4*u)*math.sin(u*52); g=[s.project(X,-1.56,Z) for X,Z in((-.42,.25),(-.42,1.95),(.42,1.95),(.42,.25))]; o=[(q[0]+a_*(2.6 if i>1 else .4),q[1]+a_*.4) for i,q in enumerate(g)]; m=sk.Matrix(); k_=PW/im.width(); m.setPolyToPoly([sk.Point(q[0]/k_,q[1]/k_) for q in g],[sk.Point(*q) for q in o]); c_.drawPath(poly(g),fill('8a3b3a')); c_.save(); c_.clipPath(poly(o),sk.ClipOp.kIntersect,True); c_.concat(m); c_.drawImage(im,0,0,sk.SamplingOptions(sk.FilterMode.kLinear)); c_.restore()
    s.prop(door,'back'); s.sfx(k,'whoosh_fast',2); s.sfx(k,'thump',2); s.sfx(h,'doorrattle',7); s.sfx(h,'thump',9); s.shake(h,32,.6); ap(s,0,0,.7,1.10,1.75); ap(s,k,0,-.60,1.02,1.40,dur=.42,ease='out'); ap(s,h+.4,.05,-1.0,1.0,1.7,dur=D-h-.4)
@shot('E07','e07:before-0.10')
def _(s):   # they leave
    s.plate('rest_dooro'); W0=s.T; D=s.dur; w=W0('e07:walking'); q_=W0('e07:out')+.14
    entry(s,lambda t:-88*(1-smooth((t-q_)/.42))-5*abs(math.sin((t-q_-.42)*12))*math.exp(-5*(t-q_-.42))*(t>q_+.42))
    for n,p0,t0,o in(('chloe',(-1.5,-.30,0),-.35,3),('sienna',(-1.05,.20,0),-.15,2),('g1',(-.75,-.75,0),.0,1)):
        a=s.actor(n,p0,yaw=180,emo='laugh',speaker='BREE' if n=='g1' else None); doorclip(s,a,-2.9); a.walk(t0,q_+.05+t0*.2,(-3.75,-.35+.12*(o-2),0)); a.wob(0,D,'hroll',3,2.2,o); a.wob(0,D,'bob',.8,5,o)
        if n=='chloe': a.do(.05,dur=.25,R=(22,30,6,'peace',0)); a.do(w,dur=.3,pose='rest')
        if n=='g1': a.do(.1,dur=.25,L=(18,28,8,'open',0)); a.wob(.2,w+.2,'wristL',20,3)
    s.sfx(0,'crowd_laugh',-12); s.sfx(0,'footsteps_walk',-6); s.sfx(q_+.40,'doorcrash',-6); ap(s,0,-1.8,-.3,1.12,1.35); ap(s,.05,-2.6,-.35,1.12,1.62,dur=D)
