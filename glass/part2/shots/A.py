import sys; sys.path.insert(0,'/root/cartoon/films/glass2/shots')
from _pp import *
@shot('A01',0)
def _(s):   # the binder, the print
    s.plate('oak_floor',blur=7); W0=s.T; d=W0('a01:dusty')-.05; ch=W0('a01:Chloe'); he=W0('a01:heel')-.05
    def f(c,t):
        L=s.getlight(t); k=back(clamp(t/.55),1.2); z=26*lerp(.55,1,k)*(1+.018*t)*(1+.42*smooth((t-d+.3)/1.3)); a=lerp(-34,-7,k)+1.6*math.sin(t*1.3)+6*smooth((t-ch)/.5); c.translate(PW*.5+10*math.sin(t*1.1),PH*lerp(1.25,.49,k)-190*smooth((t-d+.3)/1.3)+6*math.sin(t*1.7)); c.rotate(a)
        kh=18*lerp(.7,1,k)
        c.save(); c.scale(z,z); c.translate(.55,.8); R(c,-13,-16,26,32,1.8,INK,0) if False else c.drawRoundRect(sk.Rect.MakeXYWH(-13,-16,26,32),1.8,1.8,fill(INK,.35,blur=1.0)); c.restore()
        c.save(); c.translate(-13*z,5*z); bighand(c,L,-26,0,z*.62,24,'flat','L'); c.restore()
        c.save(); c.scale(z,z); binderc(c,1,smooth((t-d-.25)/.3)); c.restore()
        # the thumb rubs across the dust, blows a little of it away
        u=smooth((t-d+.25)/.35)*(1-smooth((t-d-.75)/.3)); rb=math.sin(clamp((t-d)/.55)*math.pi*2)*3.4 if d<t<d+.55 else 0
        c.save(); c.translate(lerp(17,8.4,u)*z+rb*z*.6,lerp(15,5.0,u)*z); bighand(c,L,0,0,z*.62,lerp(196,204,u),shapemix('grip','point',u),'R'); c.restore()
        q=random.Random(3)
        for i in range(40):
            t0=d+q.uniform(0,.6); w=t-t0; 
            if 0<w<1.6: c.drawCircle((3+q.uniform(-4,5))*z+q.uniform(-50,130)*w,(2+q.uniform(-7,8))*z-q.uniform(20,150)*w+60*w*w,q.uniform(2.5,7)*(1-w/1.6)+1,fill('fff1d0',.85*(1-w/1.6)))
        if t>he:   # ghost of the boot that did it
            w=clamp((t-he)/.16); a2=clamp((s.dur-.02-t)/.18)
    s.prop(f,'mid'); s.sfx(.02,'whoosh_soft',-4); s.sfx(.42,'paper_unfold',-6); s.sfx(d,'slide',-12); s.sfx(he,'thump',-2); s.shake(he,9,.35); s.cam(0,.5,.5,1.06); s.cam(0,.5,.5,1.16,dur=s.dur,ease='lin'); s.cam(he,.5,.5,1.24,dur=.14,ease='out')
@shot('A02','a02-0.24')
def _(s):   # through the door
    s.plate('oak_rdo'); W0=s.T; k=W0('a02:slip')+.55; q_=W0('a02:end')+.12
    ang=lambda t:78*smooth((t-k)/.42)*(1-smooth((t-q_)/.55))+7*math.sin((t-q_-.55)*13)*math.exp(-5*(t-q_-.55))*(t>q_+.55); swing(s,'oak_rdc',(4.45,1.915),(5.35,1.915),2.09,ang)
    y=s.actor('tum',(2.9,.55,0),yaw=80,emo='nervous',look=(.2,-.1)); y.do(-1,dur=.01,L=(-9,-16,20,'flat',0),lean=5); y.hold(-1,'L',binderd2()); y.walk(-.1,k-.02,(4.78,1.32,0)); y.do(k-.2,look=(-1,.0),dur=.25,emo='worried',hyaw=-30); y.do(k-.18,dur=.2,R=(0,-10,40,'flat',0)); y.do(k+.32,hyaw=0,look=(0,0),dur=.2); y.walk(k+.18,k+1.05,(4.98,2.75,0)); y.do(k+.8,dur=.3,R=(5,-43,5,'relax',0)); y.tr['yaw'].key(k-.3,150,.3)
    dr=lambda:poly([s.project(4.46,1.93,0),s.project(4.46,1.93,2.1),s.project(5.34,1.93,2.1),s.project(5.34,1.93,0)]); y.clipp=lambda t:dr() if y.pos.at(t)[1]>1.86 else None
    y.do(k+1.0,dur=.1,alpha=0) if False else None
    s.sfx(.1,'footsteps_walk',-8); s.sfx(k,'door_creak',-2); s.sfx(q_+.5,'thump',-6); ap(s,0,3.4,1.2,1.0,1.30); ap(s,.05,4.75,1.7,1.06,1.62,dur=k+.5); ap(s,k+.6,4.9,1.9,1.10,1.86,dur=1.7)
@shot('A03','a03-0.24')
def _(s):   # one stall, five breaths
    s.plate('rest_stall'); W0=s.T; b=W0('a03:breathe')-.1; D=s.dur
    y=s.actor('tum',(0,-1.98,0),yaw=38,emo='scared',look=(-.6,.1)); y.do(-1,dur=.01,R=(-2,-8,30,'grip',0),L=(-12,-18,16,'flat',0),lean=2,crouch=.02); y.hold(-1,'L',binderd2(.9))
    y.touch(-.5,'R',lambda t:(.30,-1.64,1.10),.02,'pinch'); y.do(.28,emo='worried',look=(0,.2),dur=.2,yaw=0); y.touch(.42,'R',None,.3); y.do(.42,dur=.3,R=(-14,-15,18,'flat',0),lean=-7,shiftb=-3); s.sfx(.18,'clink',2); s.sfx(.42,'thump',-8)
    y.do(b-.1,emo='closed',dur=.25); n=5; P_=(D-b-.05)/n
    for i in range(n): t=b+i*P_; y.do(t,dur=P_*.42,sh=9-i,hpitch=-9,lean=-9,squash=-.035); y.do(t+P_*.46,dur=P_*.50,sh=0,hpitch=6,lean=-3,squash=.022,mopen=.10,mw=.5); y.do(t+P_*.96,dur=.05,mopen=0); s.sfx(t+P_*.40,'breath',-6-i)
    q=random.Random(2); PF=[(i,q.uniform(0,.12),q.uniform(-.3,.5),q.uniform(.8,1.2)) for i in range(n) for _ in range(5)]
    def puff(c,t):
        for i,dl,a,r_ in PF:
            u=t-(b+i*P_+P_*.5)-dl
            if 0<u<.55: x,yy,p=bpx(y,'head',(4,-9,24))(t); e=1-math.exp(-4*u); c.drawCircle(x+p*.20*e*(1+a),yy+p*.05*a+p*.03*e,p*.05*r_*(.4+e)*(1-smooth((u-.25)/.3)),fill('ffffff',.75))
    s.prop(puff,'mid'); ap(s,0,.05,-1.95,1.05,1.16); ap(s,.1,0,-1.95,1.24,1.78,dur=D-.1,ease='smooth')
@shot('A04','a04-0.1')
def _(s):   # up to the mirror
    s.plate('rest_mir'); s.mir=True; W0=s.T; m=W0('a04:mirror')
    y=s.actor('tum',(-.42,-.72,0),yaw=170,emo='worried',look=(0,0)); y.walk(-.55,m-.1,(0,1.10,0),stride=.45); y.tr['yaw'].key(m-.3,180,.3); y.do(m-.12,dur=.35,L=(-2,-24,30,'flat',0),R=(-2,-24,30,'flat',0),lean=9,emo='sad'); y.touch(m-.1,'L',(-.27,1.50,.88),.32,'flat'); y.touch(m-.06,'R',(.27,1.50,.88),.32,'flat')
    s.sfx(0,'footsteps_walk',-8); s.sfx(m+.15,'thump',-14); ap(s,0,-.05,1.9,1.52,1.18); ap(s,.1,.02,1.9,1.48,1.42,dur=s.dur)
@shot('A05','a05-0.14')
def _(s):   # freezing water
    s.plate('rest_side'); W0=s.T; w=W0('a05:water')-.1; face=W0('a05:face')
    y=girl(s,yaw=66,emo='tired',look=(.5,-.6)); y.do(-1,dur=.01,lean=26,hpitch=10,at=(0,1.10,0)); y.touch(-1,'R',lambda t:(-.05,1.64,.93+.012*math.sin(t*11)),.01,'claw'); y.touch(-1,'L',lambda t:(.05,1.66,.93+.012*math.sin(t*11+1)),.01,'claw')
    for h,o in(('R',(12,-4,22)),('L',(22,-3,10))): y.touch(w-.24,h,lambda t,o=o:y.bone('head',t,o),.22,'open'); y.touch(w+.16,h,lambda t,o=o:y.bone('head',t,(o[0]+4,-24,o[2])),.35,'open')
    y.do(w-.40,dur=.16,lean=34,hpitch=12); y.do(w-.22,dur=.2,lean=9,hpitch=-14,emo='closed'); y.do(w,dur=.06,squash=.05,emo='shock',lean=3); y.do(w+.08,dur=.25,squash=0,hpitch=2,wet=.22); y.do(w+.12,emo='frozen',dur=.15,sh=8); y.tremble(w+.1,s.dur,1.1); y.wob(w+.1,s.dur,'hroll',2.4,9)
    y.touch(w+.95,'R',None,.3); y.touch(w+.95,'L',None,.3); y.do(w+.95,dur=.3,R=(-6,-28,26,'open',-20),L=(-4,-26,28,'open',20)); y.wob(w+1.1,w+1.6,'wristR',26,7); y.wob(w+1.1,w+1.6,'wristL',26,7,1); y.do(face+.1,emo='hurt',dur=.2,lean=10)
    stream(s,lambda t:1-smooth((t-w-.7)/.25),hit=lambda t:pk(s,0,1.66,.955)[:2] if t<w-.3 else None); hd=lambda t:bpx(y,'head',(18,-2,18))(t); splashes(s,[(w,hd,3.0,46,-80,80),(w+.05,hd,2.0,30,-110,60),(w-.16,lambda t:pk(s,0,1.60,1.0),1.4,12,-120,40)])
    drips(s,[bpx(y,'head',(0,-23,8)),bpx(y,'head',(8,-21,10)),bpx(y,'head',(16,-15,10))],w+.35,s.dur,.2,floor=lambda x,p:pk(s,0,1.2,0)[1])
    s.sfx(0,'faucet',-5); s.sfx(w,'splash',7); s.shake(w,16,.4); ap(s,0,0,1.35,1.10,1.50); ap(s,w-.3,0,1.28,1.18,1.75,dur=.3); ap(s,w+.2,0,1.15,1.20,1.9,dur=1.6)
@shot('A06','a06-0.16')
def _(s):   # it stings
    W0=s.T; g=W0('a06:stings')-.08; y=rcu(s,'tum',yaw=12,emo='tired',wet=.22,z0=1.12,z1=1.34); y.do(-1,dur=.01,look=(-.1,-.2),lean=4); y.do(g-.35,dur=.3,L=(-3,20,30,'point',0)); y.touch(g-.4,'L',lambda t:y.bone('head',t,(17,-6,20)),.35,'point'); y.do(g,emo='hurt',dur=.07,mark=1,hyaw=-9,squash=.02); y.touch(g+.10,'L',lambda t:y.bone('head',t,(31,-4,20)),.10,'open'); y.do(g+.5,emo='worried',look=(.45,-.2),dur=.25,hyaw=0)
    def zap(c,t):
        x,yy,p=bpx(y,'head',(17,-6,20))(t); PR.burst(c,x,yy,t-g,r=230,n=11,col='ff5a78'); PR.burst(c,x,yy,t-g-.05,r=150,n=9,col='ffffff')
    s.prop(zap,'mid'); s.sfx(g,'crack1',-8); s.sfx(g,'clink',-4); s.shake(g,14,.3); drips(s,[bpx(y,'head',(-14,-20,14)),bpx(y,'head',(3,-24,12))],.1,s.dur,.5,r=.0065)
@shot('A07','a07-0.24')
def _(s):   # the hem
    s.plate('rest_front',fg=False); W0=s.T; l=W0('a07:lift')-.08; h=W0('a07:hem'); r=W0('a07:ribs')-.05; n=W0('a08:mark')-.10
    y=girl(s,yaw=14,emo='worried',look=(.2,-.6),wet=.12,mark=.8); y.do(-1,dur=.01,at=(-.30,.70,0),L=(-4,-36,14,'pinch',0)); hm=lambda t:y.bone('chest',t,(9,lerp(-30,-18,y.tr['hem'].at(t)),17)); y.touch(l-.35,'L',hm,.32,'pinch'); y.do(l,dur=h-l+.5,hem=1,ease='smooth',hpitch=15,lean=5); y.wob(l+.2,l+1.,'sway',1,3)
    y.touch(r-.25,'R',lambda t:y.bone('chest',t,(5+2.2*math.sin((t-r)*7)*(t<r+.7),-22,18)),.35,'point'); y.do(r,emo='curious',dur=.2); y.do(r+.8,emo='worried',look=(.2,-.7),dur=.3)
    y.do(n-.55,dur=.3,emo='wow',look=(.2,-.6)); y.do(n,emo='curious',dur=.2,lean=2); y.touch(n+.35,'R',None,.35); y.do(n+.7,look='cam',emo='dry',dur=.25,hpitch=0)
    def shine(c,t):
        x,yy,p=bpx(y,'chest',(9,-31,18))(t)
        for i,(dx,dy,dl) in enumerate(((0,0,0),(.05,.05,.12),(-.035,.07,.22))): 
            u=(t-n-dl)/.55
            if 0<u<1: PR.sparkle(c,x+dx*p,yy+dy*p,p*.09*math.sin(math.pi*u),1,'fff3b0')
    s.prop(shine,'mid'); s.sfx(l,'sigh_cloth',2); s.sfx(r,'clink',-8); s.sfx(r+.45,'clink',-8); s.sfx(n,'coin_ding',0); s.sfx(n,'magic_shimmer',-10)
    ap(s,0,-.26,.7,1.04,1.45); ap(s,l-.1,-.33,.7,.90,1.80,dur=1.7); ap(s,n-.5,-.37,.7,.90,2.0,dur=.8); ap(s,n+.55,-.31,.7,1.02,1.9,dur=.6)
@shot('A08','a09-0.22')
def _(s):   # carved
    s.plate('rest_front',fg=False); W0=s.T; so=W0('a09:Just')+.28; ca=W0('a09:carved')-.05; co=W0('a09:core')-.05; sh=W0('a09:shoulders')-.12
    y=girl(s,yaw=-8,emo='curious',look=(.0,-.7),hem=1,mark=.5); y.do(-1,dur=.01,at=(.05,.62,0)); hm=lambda t:y.bone('chest',t,(9,lerp(-30,-18,y.tr['hem'].at(t)),17)); y.touch(-1,'L',hm,.01,'pinch')
    K=[so,ca,co]; kn=lambda t:y.bone('chest',t,(4,-20,lerp(17,27,max(0,1-min(abs(t-k_) for k_ in K)/.13)*-1+1))); y.touch(-1,'R',kn,.01,'fist'); y.do(-1,dur=.01,poleR=(1,0,.2),poleL=(1,-.1,.2))
    for k_ in K: y.do(k_,dur=.05,squash=.012); y.do(k_+.05,dur=.2,squash=0); s.sfx(k_,'clink',2); s.sfx(k_,'dong',-14); s.shake(k_,7,.2)
    y.do(ca,emo='wow',dur=.15); y.do(sh-.45,dur=.3,hem=0); y.touch(sh-.5,'R',None,.25); y.touch(sh-.45,'L',None,.25)
    y.do(sh-.35,dur=.35,R=(17,24,10,'fist',0),L=(17,24,10,'fist',0),poleR=(1,.1,0),poleL=(1,.1,0),emo='shock',look=(.9,.25)); y.do(sh,dur=.10,bulge=1,shsize=1.24,ease='snap'); y.do(sh+.10,emo='grin',dur=.2,look=(-.8,.25)); y.wob(sh,sh+.8,'shsize',.05,5)
    def fx(c,t):
        for k_ in K: x,yy,p=bpx(y,'chest',(4,-20,20))(t); PR.burst(c,x,yy,t-k_,r=p*.30,n=9,col='ffd95a'); PR.burst(c,x,yy,t-k_-.03,r=p*.2,n=7,col='ffffff')
        for w in('elR','elL'): x,yy,p=bpx(y,w,(0,6,4))(t); PR.burst(c,x,yy,t-sh,r=p*.34,n=11,col='ffffff')
        q=random.Random(4)
        for i in range(7):   # a cardigan button gives up
            if i: continue
            u=t-sh
            if 0<u<1.: x,yy,p=bpx(y,'chest',(4,-12,16))(sh); c.save(); c.translate(x+p*1.6*u,yy-p*1.9*u+4.9*p*u*u); c.rotate(u*700); c.scale(p/150,p/150); PR.button(c,4); c.restore()
    s.prop(fx,'mid'); s.sfx(sh,'pop',2); s.sfx(sh,'seam_rip',-6); ap(s,0,.02,.62,.88,2.05); ap(s,sh-.5,.03,.62,1.12,1.8,dur=.45)
@shot('A09','a10-0.14')
def _(s):   # who is that in the mirror
    s.plate('rest_mir'); s.mir=True; W0=s.T; o=W0('a10:looks')-.05; ol=W0('a10:Olympic')-.08; D=s.dur
    y=s.actor('tum',(0,1.02,0),yaw=180,emo='curious'); y.do(-1,dur=.01,R=(17,24,10,'fist',0),L=(17,24,10,'fist',0),poleR=(1,.1,0),poleL=(1,.1,0)); y.mirror=lambda t:1-smooth((t-o)/.16); y.do(ol-.35,dur=.3,pose='rest',lean=-5,hyaw=16); y.do(ol+.5,dur=.3,hyaw=-14)
    g=s.actor('lift',(0,1.02,0),yaw=180,emo='determined',look=(0,0)); g.onlymir=True; g.mirror=lambda t:smooth((t-o)/.16)
    g.do(-1,dur=.01,R=(17,24,10,'fist',0),L=(17,24,10,'fist',0),poleR=(1,.1,0),poleL=(1,.1,0)); U=lambda z,sg:(lambda t:(sg*.36,1.06,z(t))); zz=lambda t:lerp(1.36,1.93,back(clamp((t-ol)/.34),1.5))+.012*math.sin((t-ol)*16)*math.exp(-2*max(0,t-ol))*(t>ol)
    g.do(o+.05,dur=.25,R=(15,14,14,'fist',0),L=(15,14,14,'fist',0)); g.do(ol-.3,dur=.25,crouch=.16); g.do(ol-.03,dur=.26,crouch=0,emo='yell',R=(16,43,6,'fist',0),L=(16,43,6,'fist',0),poleR=(1,-.3,0),poleL=(1,-.3,0)); g.wob(ol+.25,s.dur,'sway',.8,5); g.do(ol+.5,emo='grin',dur=.2); g.do(ol+1.2,emo='proud',dur=.2,hyaw=14)
    YM_=1.95
    def bar(c,t):
        if t<o+.02: return
        a,b=s.mirpoint(g,'wrR',t),s.mirpoint(g,'wrL',t); a,b=(a,b) if a[0]>b[0] else (b,a); p=s.ppm(0,2*YM_-1.02,1.5); c.save(); c.translate((a[0]+b[0])/2,(a[1]+b[1])/2-p*.055); c.rotate(math.degrees(math.atan2(a[1]-b[1],a[0]-b[0]))); c.scale(p/100,p/100); barbell(c,1.+.8*math.sin((t-ol)*17)*math.exp(-2.6*max(0,t-ol))*(t>ol)); c.restore()
        if t>ol+.3: x,yy=s.mirpoint(g,'chest',t); c.save(); c.translate(x,yy+p*.02); c.rotate(8*math.sin(t*6)*math.exp(-(t-ol-.3)*1.5)); medal(c,p/100*1.05*back(clamp((t-ol-.3)/.25))); c.restore()
        q=random.Random(6)
        for i in range(16):
            tt=ol+.1+i*.16; u=(t-tt)/.22; x,yy=s.project(q.uniform(-2.5,2.5),2*YM_+q.uniform(.5,1.4),q.uniform(1.15,2.2))
            if 0<u<1: PR.sparkle(c,x,yy,p*.16*math.sin(math.pi*u),1,'ffffff')
    s.prop(bar,'mirror')
    def bk(c,t):   # stage lights inside the glass
        a=smooth((t-o)/.2)
        if a<=0: return
        c.drawRect(sk.Rect.MakeWH(PW,PH),fill('4a2f9e',.80*a)); x,yy=s.project(0,3.0,1.2)
        for i in range(12): an=i*math.pi/6+t*.35; c.drawPath(poly([(x,yy),(x+math.cos(an)*2000,yy+math.sin(an)*2000),(x+math.cos(an+.26)*2000,yy+math.sin(an+.26)*2000)]),fill('ffd257',.30*a))
        c.drawCircle(x,yy,560,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,yy),560,[sk.Color(255,240,190,int(150*a)),sk.Color(255,200,120,0)],[0,1])))
        q=random.Random(9)
        for i in range(46):
            u=t-ol-q.uniform(0,.5)
            if u>0: X=x+q.uniform(-900,900); Y=yy-620+q.uniform(-80,0)+330*u+30*math.sin(u*5+i); c.save(); c.translate(X,Y); c.rotate(u*300+i*40); c.drawRect(sk.Rect.MakeXYWH(-9,-5,18,10),fill(['ff5d73','ffc93f','5fd0c0','ffffff'][i%4])); c.restore()
    s.prop(bk,'mirback'); s.sfx(o,'magic_shimmer',-4); s.sfx(ol,'whoosh_fast',0); s.sfx(ol+.3,'clang',-4); s.sfx(ol+.35,'crowd_cheer',-8); s.shake(ol+.32,14,.4); ap(s,0,.05,2.88,1.40,1.5); ap(s,ol-.1,.05,2.88,1.62,1.45,dur=.35,ease='out'); ap(s,ol+.4,.05,2.88,1.60,1.62,dur=1.6)
@shot('A10','a11-0.12')
def _(s):   # hide it all again
    s.plate('rest_front',fg=False); W0=s.T; b=W0('a11:baggy')-.08; sl=W0('a11:sleeves'); g=W0('a11:glasses')-.45
    y=girl(s,yaw=0,emo='worried',look=(.6,.1)); y.do(-1,dur=.01,at=(0,.80,0),R=(17,24,10,'fist',0),L=(17,24,10,'fist',0),bulge=1,shsize=1.2); y.do(.12,dur=.22,pose='rest',bulge=0,shsize=1,slump=.8); y.do(b,dur=.16,R=(18,-20,18,'relax',0),L=(18,-20,18,'relax',0),emo='dry',look=(0,-.5)); y.wob(b+.1,sl+.35,'wristR',20,5); y.wob(b+.1,sl+.35,'wristL',20,5,1.5)
    y.do(sl+.3,dur=.16,R=(-4,-40,14,'fist',0),L=(5,-43,5,'relax',0),look=(-.2,-.5)); y.hold(sl+.44,'R',glassesp(.9)); y.do(sl+.48,dur=.2,R=(-10,8,30,'pinch',0),look='cam'); y.touch(g+.02,'R',lambda t:y.bone('head',t,(-15,2,25)),.2,'pinch'); y.hold(g+.2,'R',None); y.do(g+.19,dur=.01,gl=1,glr=5,gly=-3); y.do(g+.34,dur=.12,glr=0,gly=0); y.do(g+.40,emo='bored',dur=.15); y.touch(g+.5,'R',None,.35); y.do(g+.5,pose='rest',dur=.35)
    def sp(c,t):
        u=(t-g-.42)/.4
        if 0<u<1: x,yy,p=bpx(y,'head',(13,3,26))(t); PR.sparkle(c,x,yy,p*.16*math.sin(math.pi*u),1,'ffffff')
    s.prop(sp,'mid'); s.sfx(.1,'sigh_cloth',2); s.sfx(b+.1,'bills_flutter',-10); s.sfx(g+.2,'pop',-6); s.sfx(g+.42,'coin_ding',-3); ap(s,0,0,.8,1.10,1.60); ap(s,sl+.2,0,.8,1.24,2.2,dur=.7)
