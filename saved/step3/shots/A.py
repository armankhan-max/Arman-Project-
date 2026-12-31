import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def shopglow(s): s.prop(lambda c,t:glow(c,PW/2,250,520,'52e0a0',.16+.10*math.sin(t*4)),'back')
@shot('A01','a01')
def _(s):   # the green cross in the rain
    s.plate('pharm_ext'); rain3(s,190,.6,0,1.2,w=4.6,d=1.2); shopglow(s); D=s.dur; y=me(s,(-3.7,1.5,0),yaw=70,hyaw=-14,emo='tired',look=(.5,0),order=4); y.do(-1,dur=.01,lean=9,sh=6,R=(-10,-14,18,'grip',0),L=(-10,-16,18,'grip',0)); y.walk(-.4,D+.6,(-1.4,1.9,0),swing=.4); splashes(s,[(.25+.45*i,(lambda t,i=i:pk(s,-3.2+.5*i,1.5,.02)),1.8,14,-90,60) for i in range(3)],'front','cfe6ff',1.1); [s.sfx(.25+.45*i,'splash',-8) for i in range(3)]; cm(s,0,.0,3.2,2.9,1.12); cm(s,.02,-.6,3.0,1.5,1.55,dur=D)
@shot('A01b','a01:pharmacy-0.10')
def _(s):   # under the awning
    s.plate('pharm_extm'); rain3(s,150,.55,0,1.4,w=3,d=1); D=s.dur; y=me(s,(-1.5,2.0,0),yaw=60,hyaw=16,emo='tired',look=(.5,.2),order=4); y.do(-1,dur=.01,lean=7,sh=5,R=(-10,-14,18,'grip',0),L=(-10,-16,18,'grip',0)); y.walk(-.3,.95,(-.35,2.7,0),swing=.4,turn=-28); y.do(.95,dur=.3,R=(10,38,14,'flat',-20),lean=0,look=(-.1,.8),hpitch=-8); s.sfx(.2,'footsteps_walk',-2); cm(s,0,-.7,3,1.3,1.22); cm(s,.02,-.3,3,1.4,1.5,dur=D)
@shot('A01c','a01:your-0.10')
def _(s):   # jeans like two wet towels
    y=feetcu(s,'pharm_extm',x=1150,y=1130,ppm=1350,blur=7,yaw=24,bndl=.17,wet=1.); W0=s.T; D=s.dur; mq(y); rain3(s,90,.5)
    s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(650,1090,1680,1220),fill('8fb0dc',.55)),'back'); wet_=[bpx(y,'kn'+h,(dx,dy,7)) for h in'RL' for dx,dy in((-3,-6),(4,-14),(0,-24))]; drips(s,wet_,0,D,.30,lambda x,p:1150,'mid',.0075,3,'bfe0ff'); drips(s,[bpx(y,'wrR',(0,-6,0)),bpx(y,'wrL',(0,-6,0))],0,D,.4,lambda x,p:1150,'mid',.008,5,'bfe0ff'); k=.55; y.do(k-.3,dur=.25,fLu=14,fLp=-10); y.do(k,dur=.10,ease='grav',fLu=0,fLp=0); ringp(s,k,1290,1150,420); wsp(s,k,1290,1140,700,1.8,18); s.sfx(k,'splat',-8); s.sfx(.1,'drip1',0); s.sfx(.9,'drip2',0); s.sfx(1.2,'drip3',0); s.cam(0,.5,.52,1.12); s.cam(.02,.5,.66,1.34,dur=D)
@shot('A02','a02-0.10')
def _(s):   # bright red
    W0=s.T; f=W0('a02:flashing')-.05; cnt(s,'pharm_extm',24,None,hot=RED,blink=0,z1=1.12); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.30*max(0,math.sin((t-f)*9))) if t>f else fill(RED,.04)),'screen'); [s.sfx(f+i*.35,'beep_low',2) for i in range(3)]; s.shake(f,6,.2); s.shake(f+.7,8,.2)
@shot('A03','a03-0.10')
def _(s):   # forty-two
    y=ycu(s,'pharm_extm',yaw=10,emo='worried',look=(.1,-.9),z0=1.16,z1=1.32); W0=s.T; k=W0('a03:left'); y.do(-1,dur=.01,hpitch=11,sh=5); y.do(k,dur=.12,lid=1); y.do(k+.16,dur=.18,lid=.1,emo='determined',look=(.1,.1),hpitch=0); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((960,1150),760,[skc(RED,.34*(.6+.4*math.sin(t*9))),skc(RED,0)]))),'screen'); s.sfx(k+.1,'breath',0); s.sfx(.1,'heartbeat',1)
@shot('A04','a04-0.10')
def _(s):   # the bell over the door
    s.plate('pharm_door'); W0=s.T; D=s.dur; k=W0('a04:push')-.05; an=lambda t:-82*back(clamp((t-k)/.45),1.) if t>k else -.01
    q=random.Random(2); RN=[(q.uniform(-.42,.82),q.random(),q.uniform(.7,1.3)) for _ in range(40)]
    def beh(c,t):
        P_=[pk(s,-3.33,-.34,.02)[:2],pk(s,-3.33,-.34,2.30)[:2],pk(s,-3.33,.74,2.30)[:2],pk(s,-3.33,.74,.02)[:2]]; pa=poly(P_); c.save(); c.clipPath(pa,sk.ClipOp.kIntersect,True); c.drawPath(pa,sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,P_[1][1]),(0,P_[0][1])],[skc('8fa2cb'),skc('bccbe6'),skc('66789f')],[0,.7,1])))
        for y_,ph,m in RN: v=(t*1.9*m+ph)%1; X,Y,_=pk(s,-3.33,y_,2.4*(1-v)); c.drawPath(poly([(X,Y),(X-4,Y+34*m)],False),stroke('f0f6ff',3,.85))
        c.restore()
    s.prop(beh,'back'); swing(s,'pharm_door',(-3.30,.74),(-3.30,-.34),2.30,an,'back','2c7560'); y=me(s,(-3.15,.2,0),yaw=30,emo='tired',look=(.4,.1),order=5); y.do(-1,dur=.01,R=(2,-4,40,'flat',0),lean=8,sh=4); y.walk(k+.12,D+.5,(-1.5,.0,0),swing=.4); y.do(k+.6,dur=.4,R=(5,-41,6,'relax',0),lean=3); y.clipp=lambda t:poly([(0,0)]) if t<k+.10 else None
    s.prop(lambda c,t:(lambda b,a_:(c.save(),c.translate(b[0]+20,b[1]+12),c.rotate(a_),PR.sparkle(c,0,0,46*max(0,1-(t-k-.15)/.5),1,'ffe27a') if t>k+.15 else None,c.restore()))(pk(s,-3.2,.45,2.5),20*math.sin(t*22)*math.exp(-3*max(0,t-k)) if t>k else 0),'mid'); s.sfx(k+.05,'shop_bell',3); s.sfx(k,'door_creak',-6); drips(s,[bpx(y,'wrL',(0,-6,0)),bpx(y,'pel',(8,-10,8))],k+.6,D,.25,None,'mid',.008,2,'bfe0ff'); cm(s,0,-3.2,.2,1.3,1.35); cm(s,.02,-2.6,.2,1.2,1.65,dur=D)
@shot('A04b','a04:hand-0.15')
def _(s):   # everything she has
    s.plate('pharm_ct'); W0=s.T; D=s.dur; ph=s.actor('rx',(.55,1.65,.30),cast=RXM,yaw=-14,emo='warm',look=(-.5,-.2),speaker='NOBODY',order=1); mq(ph); ph.do(-1,dur=.01,R=(-8,-20,30,'relax',0),L=(-8,-22,30,'relax',0)); y=me(s,(-.55,.18,0),yaw=128,hyaw=18,emo='worried',look=(.5,-.4),order=6); y.layer=1; TC=(.12,.80,1.06); y.do(.0,dur=.3,R=(-4,-14,40,'pinch',0),lean=6)
    for i in range(4):
        k=.30+i*.26
        def b(c,t,i=i,k=k):
            u=clamp((t-k)/.22); 
            if t<k: return
            x0,y0,p=bpx(y,'wrR',(0,2,0))(k); x1,y1,p1=pk(s,.02+.13*i,.84-.05*(i%2),1.07); e=u*u*(3-2*u); c.save(); c.translate(lerp(x0,x1,e),lerp(y0,y1,e)-60*math.sin(math.pi*u)); c.rotate((-18,12,-6,24)[i]+140*(1-u)); c.scale(1,.55); crumple(c,(1,5,1,1)[i],p1*.17,i); c.restore()
        s.prop(b,'front'); s.sfx(k,'crinkle%d'%(1+i),0)
    ph.do(.9,dur=.3,emo='worried',look=(-.6,.1),hroll=5); cm(s,0,.0,1.2,1.35,1.25); cm(s,.02,.05,1.2,1.3,1.5,dur=D)
@shot('A04c','a04:wrinkled-0.10')
def _(s):   # wrinkled ones, and the last coin
    s.plate('pharm_top',blur=2); W0=s.T; D=s.dur; L=lambda t:s.getlight(t); B_=[(690,640,-14,1,0),(980,560,9,1,.10),(1290,660,-6,5,.22),(1150,800,17,1,.40),(820,830,-22,1,.58)]
    def f(c,t):
        for x,y_,r_,v,k in B_:
            u=clamp((t-k+.2)/.16)
            if u>0: c.save(); c.translate(x,y_-90*(1-u)); c.rotate(r_+30*(1-u)); z=1+.3*(1-u); c.scale(z,z); c.drawRect(sk.Rect.MakeXYWH(-180,-60,360,140),fill('1c0f3c',.22*u,blur=16)); crumple(c,v,390,int(x),1.2); c.restore()
        e=smooth((t-.05)/.3); q=math.sin(max(0,t)*13)*9*(t<.9); bighand(c,L(t),1500+q,980-60*e,20,-150,'open','R',sleeve='a9b0c4')
        for i,(x,y_,k) in enumerate(((1040,720,.72),(1130,742,.95))):
            if t>k: u=t-k; z=abs(math.cos(u*16))*math.exp(-3*u) if u<1.2 else 1; c.save(); c.translate(x,y_); c.scale(1,.55+.45*abs(math.cos(u*15))*math.exp(-4*u)+.35*(1-math.exp(-4*u))); c.drawCircle(0,0,40,stroke(INK,8)); c.drawCircle(0,0,40,fill('d98a4a' if i else 'd7deee')); c.drawCircle(0,0,29,stroke('ffffff',4,.6)); c.restore()
    s.prop(f,'mid'); s.sfx(.05,'crinkle2',2); s.sfx(.35,'crinkle4',1); s.sfx(.72,'coin_ding',2); s.sfx(.95,'coin_ding',3); s.cam(0,.5,.55,1.05); s.cam(.02,.48,.55,1.25,dur=D)
@shot('A05','a05-0.08')
def _(s):   # one small white bag
    s.plate('pharm_ct',blur=3); W0=s.T; D=s.dur; k=W0('a05:white')-.30; ph=s.actor('rx',(.50,1.65,.30),cast=RXM,yaw=-20,emo='gentle',look=(-.6,-.1),speaker='NOBODY',order=1); mq(ph); ph.do(-1,dur=.01,R=(-6,-22,24,'grip',0)); ph.do(.05,dur=.5,R=(-12,-9,42,'grip',0),lean=8); y=me(s,(-.62,.20,0),yaw=118,hyaw=6,emo='gentle',look=(.6,-.1),order=6); y.layer=1; g=W0('a05:prescription')-.05; y.do(-1,dur=.01,smile=-.1); y.do(k,dur=.3,R=(-4,-8,44,'open',0),lean=5); y.hold(g,'R',RXB(1.15)); y.do(g+.05,dur=.4,R=(16,16,34,'grip',0),lean=0); y.layer=1
    def bg(c,t):
        if t>=g: return
        u=smooth((t-.05)/.55); v=smooth((t-g+.25)/.25); x,yy,p=pk(s,lerp(.36,.02,u),lerp(1.35,.85,u),lerp(1.22,1.24,u)); x1,y1,p1=bpx(y,'wrR',(0,2,0))(g); x,yy,p=lerp(x,x1,v),lerp(yy,y1,v),lerp(p,p1,v); c.save(); c.translate(x,yy); rxbag(c,p/100*1.15,0,-6*math.sin(t*3)); c.restore()
    s.prop(bg,'front'); ph.do(W0('a05:prescription')+.05,dur=.3,R=(-4,-24,28,'open',0),lean=2); s.sfx(k+.1,'crinkle3',0); s.sfx(W0('a05:prescription'),'paper_unfold',-4); cm(s,0,.0,1.2,1.38,1.42); cm(s,.02,-.05,1.2,1.38,1.72,dur=D)
@shot('A05b','a05:inside-0.15')
def _(s):   # next to the heart
    y=ycu(s,'pharm_door',yaw=12,emo='gentle',look=(.2,-.9),rn=0,z0=1.10,z1=1.24,cy=.60); W0=s.T; D=s.dur; k=W0('a05:jacket')-.05; y.do(-1,dur=.01,hpitch=11,smile=0,R=(6,-14,30,'grip',0)); y.hold(-1,'R',RXB(1.05,-8)); y.do(.12,dur=.42,R=(-13,-21,15,'grip',0)); y.hold(k,'R',None); y.do(k,dur=.15,R=(-13,-20,16,'flat',0)); y.do(k+.20,dur=.12,R=(-12,-19,20,'flat',0)); y.do(k+.34,dur=.12,R=(-13,-20,15,'flat',0)); s.prop(lambda c,t:(lambda b:(c.save(),c.translate(b[0],b[1]),c.scale(b[2]/100,b[2]/100),c.clipRect(sk.Rect.MakeLTRB(-20,-22,20,-3)),rxbag(c,1.0,0,-8),c.restore()))(bpx(y,'chest',(-3,-25,16))(t)) if t>k else None,'mid'); s.sfx(.2,'crinkle1',0); s.sfx(k,'sigh_cloth',2); s.sfx(k+.3,'thump',-8)
@shot('A05c','a05:so-0.10')
def _(s):   # a roof made of arms
    s.plate('pharm_extm'); rain3(s,190,.6,0,1.2,w=3,d=1); W0=s.T; D=s.dur; y=me(s,(.05,3.1,0),yaw=6,emo='determined',look=(.1,.3),order=4); y.do(-1,dur=.01,R=(-14,-18,18,'flat',0),L=(-13,-23,18,'flat',0),sh=3); y.do(.55,dur=.3,sh=8,lean=9,look=(0,-.1),hpitch=5); y.walk(.45,D+.5,(.25,1.5,0),swing=0); s.prop(lambda c,t:[(lambda b:(c.drawCircle(b[0]+dx+90*math.cos(a)*u*2,b[1]-40-60*math.sin(math.pi*u)*k_,5*(1-u)+2,fill('eaf4ff',.9))))(bpx(y,'head',(0,20,0))(t)) for dx,a,k_,ph in((-30,2.6,1,.1),(20,.4,1.3,.5),(0,1.4,1.6,.8),(40,.2,.8,.3)) for u in((t*2.4+ph)%1,)],'mid'); s.sfx(.5,'footsteps_walk',-3); cm(s,0,.05,3,1.3,1.25); cm(s,.02,.12,2.4,1.15,1.42,dur=D)
@shot('A06','a06-0.10')
def _(s):   # the way home, counted
    s.plate('elm_walk'); rain3(s,170,.55,-10,2.7,w=3.6,d=1); W0=s.T; D=s.dur; y=me(s,(-11.0,3.35,0),yaw=170,emo='determined',order=5); y.do(-1,dur=.01,R=(-12,-18,18,'flat',0),L=(-12,-22,18,'flat',0),sh=4); y.do(.5,dur=.4,lean=4)
    prints(s,trail(-10.9,2.45,-1.2,2.7,22,.16),.05,.055,k=1.6); [s.sfx(.05+i*.11,'pop',-12) for i in range(10)]; cm(s,0,-9.8,2.8,1.2,1.35); cm(s,.02,-7,2.8,1.0,1.18,dur=D)
@shot('A06b','a06:if-0.10')
def _(s):   # like a giant
    elm(s,'side',150,.5,cx=-1,cy=2.6,w=4,d=.8); W0=s.T; D=s.dur; y=me(s,(-3.5,2.7,0),yaw=86,hyaw=-26,emo='determined',look=(.5,-.3),order=5); y.do(-1,dur=.01,R=(-12,-18,18,'flat',0)); L_=[-3.5,-2.2,-.9,.4,1.7]
    for i in range(3):
        a=.05+i*.72; y.do(a,dur=.30,lean=-6,crouch=.10); f='RL'[i%2]; g='LR'[i%2]; y.do(a+.10,dur=.30,**{f'f{f}f':62,f'f{f}u':16,f'f{f}p':20,f'f{g}f':-34,f'f{g}p':-34}); y.do(a+.22,dur=.42,ease='smooth',at=(L_[i+1],2.7,0),lean=9); y.do(a+.50,dur=.16,**{f'f{f}u':0,f'f{f}p':0}); y.do(a+.62,dur=.16,crouch=0,lean=3,**{f'f{f}f':0,f'f{g}f':0,f'f{g}p':0}); splashes(s,((a+.52,(lambda t,i=i:pk(s,L_[i+1]+.35,2.6,.02)),2.0,18,-90,60),),'front','cfe6ff',1.2); s.sfx(a+.52,'splash',-4); beep(s,y,a+.54,-3,low=1); y.wob(a,a+.6,'L',0,1) if 0 else None
    y.do(-1,dur=.01,L=(30,-8,-6,'open',0)); y.wob(0,D,'sway',2.,1.4); cm(s,0,-3.0,2.7,.95,1.9); cm(s,.05,-.2,2.7,.95,1.75,dur=D,ease='lin')
@shot('A06c','a06:absolute-0.15')
def _(s):   # the last millimetre
    y=feetcu(s,'elm_low',x=960,y=1120,ppm=1150,blur=7,yaw=74,bndl=.17,wet=1.); W0=s.T; D=s.dur; k=W0('a06:limit')-.02; mq(y); rain3(s,110,.5); y.do(-1,dur=.01,crouch=.13,lean=6,fRf=10,fRu=16,fRp=16); y.do(.0,dur=k-.02,ease='out',fRf=78,fRu=20,fRp=34,fLf=-20,fLp=-38,fLu=4); y.tremble(k-.45,k,.6); y.do(k,dur=.10,ease='grav',fRu=0,fRp=6); X0=bpx(y,'anR',(14,-6,4))
    s.prop(lambda c,t:(lambda x:[c.drawPath(poly([(1010,1240),(x,1240)],False),stroke('ffffff',9,.9)),[c.drawPath(poly([(1010+i*(x-1010)/10,1222),(1010+i*(x-1010)/10,1240-(-18 if i%5 else -30))],False),stroke('ffffff',7,.9)) for i in range(11)]])(X0(t)[0]),'front'); ringp(s,k,1560,1150,460); wsp(s,k,1600,1140,800,2.4,26); s.sfx(.1,'metalcreak',-10); s.sfx(k,'splash',2); beep(s,y,k+.04,1,low=1); s.shake(k,9,.2); s.cam(0,.52,.60,1.10); s.cam(.02,.56,.66,1.28,dur=D)
@shot('A07','a07-0.10')
def _(s): stepcu(s,'elm_run',.12,'R',yaw=30,lv=.17)   # thirty-five
@shot('A07b','a07:Thirty#2-0.12')
def _(s): stepcu(s,'elm_low',.14,'L',x=1180,yaw=-28,lv=.16,ppm=1650)   # thirty
@shot('A07c','a07:Twenty-0.12')
def _(s):   # twenty-five, from the side
    elm(s,'side',160,.55,cx=-1,cy=2.6,w=4,d=.8); D=s.dur; k=.14; y=me(s,(-2.6,2.7,0),yaw=84,hyaw=-18,emo='determined',look=(.6,0),order=5); y.do(-1,dur=.01,lean=9,sh=4,R=(-12,-18,18,'flat',0)); y.walk(-.4,D+.6,(-.3,2.7,0),stride=.66,swing=.7); [ (beep(s,y,k+i*.46,0,low=1),s.sfx(k+i*.46,'splash',-3)) for i in range(2)]; splashes(s,[(k+i*.46,(lambda t,i=i:pk(s,-1.7+.7*i,2.6,.02)),2.0,18,-90,60) for i in range(3)],'front','cfe6ff',1.2); cm(s,0,-1.7,2.7,1.0,2.0); cm(s,.02,-.7,2.7,1.0,1.85,dur=D,ease='lin')
