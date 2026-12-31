import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
HZ=-5.95; DL,DM,DR=4.37,3.27,2.19
def doors(s,an,wide=1.2):
    """the red gym doors at the far end; an(t) opening angle. Behind them: rain"""
    q=random.Random(4); DR_=[(q.uniform(DR,DL),q.random(),q.uniform(.7,1.3)) for _ in range(46)]
    def beh(c,t):
        if an(t)<1: return
        P_=[pk(s,DL,HZ,0)[:2],pk(s,DL,HZ,2.23)[:2],pk(s,DR,HZ,2.23)[:2],pk(s,DR,HZ,0)[:2]]; a,b=P_[1],P_[0]; pa=poly(P_); c.save(); c.clipPath(pa,sk.ClipOp.kIntersect,True); c.drawPath(pa,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([(0,a[1]),(0,b[1])],[skc('5c7199',1),skc('a9bddb',1),skc('4d6088',1)],[0,.72,1])))
        for x,ph,k in DR_: v=(t*1.9*k+ph)%1; X,Y,_=pk(s,x,HZ,2.3*(1-v)); c.drawPath(poly([(X,Y),(X-3,Y+26*k)],False),stroke('f0f6ff',2.6,.85))
        c.restore()
    s.prop(beh,'back'); swing(s,'gym_rev',(DL,HZ),(DM,HZ),2.23,lambda t:an(t)+.01,'back','8a2a24'); swing(s,'gym_rev',(DR,HZ),(DM,HZ),2.23,lambda t:-an(t)-.01,'back','8a2a24')
    def li(c,t):
        g=smooth(an(t)/60)
        if g>.01: A,B=pk(s,DL,HZ,0),pk(s,DR,HZ,0); c.drawPath(poly([A[:2],B[:2],pk(s,DR-1.0,HZ+4.5,0)[:2],pk(s,DL+.4,HZ+4.5,0)[:2]]),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeLinear([A[:2],pk(s,DL,HZ+4.5,0)[:2]],[skc('9fc4ff',.42*g),skc('9fc4ff',0)])))
    s.prop(li,'back')
@shot('J01','j01-0.12')
def _(s):   # she turns
    s.plate('gym_rev'); s.cx0=1.6; W0=s.T; D=s.dur; k=W0('j01:step')-.10; doors(s,lambda t:0) if 0 else None; y=you(s,(1.55,4.2,0),yaw=-30,emo='determined',look=(-.4,0),order=5,bndl=.41); mq(y); y.do(-1,dur=.01,smile=-.4); y.do(.12,dur=.40,yaw=-160); y.walk(k,k+.45,(1.72,3.5,0)); beep(s,y,k+.42,2); s.sfx(.15,'shoe_squeak',0); s.sfx(k+.40,'thump',2); cm(s,0,1.55,4.2,1.0,1.9); cm(s,.02,1.75,3.8,.95,1.45,dur=D)
@shot('J02','j02-0.40')
def _(s):   # minus one
    s.plate('gym_rev',blur=10,fg=False); W0=s.T; D=s.dur; k=W0('j02:Two')+.02; s.prop(lambda c,t:(c.save(),c.translate(960,620),(lambda g:c.scale(g,g))(1.16+.05*max(0,1-abs(t-k)/.12)),counter(c,.41-.02*(t>k),t,max(0,1-abs(t-k)/.25),.86,hot='ff5a5a'),c.restore()),'screen')
    def b(c,t):
        u=(t-k)/.75
        if 0<u<1: bigbill(c,1080+420*u,620-560*u+260*u*u,330*(1-.25*u),1,-10+50*u,bend=.3*math.sin(t*9))
    s.prop(b,'screen'); s.sfx(k,'beep',4); s.sfx(k+.05,'bills_flutter',-2); s.shake(k,7,.2); s.sfx(.05,'heartbeat',3); s.cam(0,.5,.55,1.0); s.cam(.02,.5,.55,1.12,dur=D,ease='lin')
@shot('J03','j03-0.14')
def _(s):   # come back here
    y=cc(s,'gym_bl',yaw=-6,emo='angry',look=(0,0),z0=1.10,z1=1.18); W0=s.T; b=W0('j03:here')-.05; y.do(.03,dur=.12,ease='back',R=(26,16,20,'open',0),L=(10,-10,24,'fist',0),lean=9); y.do(b,dur=.12,R=(10,-18,34,'point',-60),lean=14); s.shake(.05,14,.3); s.shake(b,14,.3); s.sfx(.05,'whoosh_fast',2)
@shot('J04','j04-0.02')
def _(s):   # small coach, big back
    s.plate('gym_bl'); s.cx0=0; W0=s.T; D=s.dur; stands(s,((9,0),(9,1)),emo=('shock','worried','curious'),seed=8,xs=(-4.4,4.4),yaw=0,skip=((.55,1.5),)); c_=coach(s,(.85,7.3,0),yaw=-10,emo='angry',look=(-.3,-.1),order=3); c_.do(-1,dur=.01,R=(20,14,20,'open',0),L=(20,14,20,'open',0),lean=8); c_.wob(0,D,'hroll',4,5); mq(c_); y=you(s,(-.35,5.6,0),yaw=8,emo='determined',look=(0,0),order=6,bndl=.39); mq(y); y.do(-1,dur=.01,smile=-.5); y.walk(-.2,D+.5,(-.30,4.7,0),swing=.7); s.sfx(0,'footsteps_walk',0); cm(s,0,.0,6.2,1.1,1.45); cm(s,.02,.0,5.6,1.1,1.6,dur=D,ease='lin')
@shot('J04b','j04:You-0.12')
def _(s):   # no
    y=yc(s,'gym_bl',x=PW/2,yaw=0,emo='determined',look=(0,0),z0=1.20,z1=1.42,cy=.46); W0=s.T; k=W0("j04:turn")-.05; mq(y); y.do(-1,dur=.01,smile=-.5); y.wob(0,s.dur+.2,'bob',1.4,1.9); y.wob(0,s.dur+.2,'side',2.,.95); s.prop(tearp(y,1,.2,sp=1.0),'front'); y.do(k,dur=.12,lid=.8); y.do(k+.14,dur=.16,lid=.2); s.sfx(0,'footsteps_walk',1); s.sfx(k,'heartbeat',5)
@shot('J05','j05-0.12')
def _(s):   # straight for the doors
    s.plate('gym_rev'); s.cx0=1.6; W0=s.T; D=s.dur; k=W0('j05:double')-.02; an=lambda t:78*back(clamp((t-k)/.35),1.1) if t>k else 0.; doors(s,an); y=you(s,(2.05,3.0,0),yaw=-165,emo='determined',order=5,bndl=.38); y.walk(-.3,k,(3.05,-4.9,0),run=False); y.walk(k,D+.5,(3.3,-7.0,0)); y.do(k-.12,dur=.12,R=(8,2,42,'flat',0),L=(8,2,42,'flat',0),lean=12); y.do(k+.3,dur=.25,R=(5,-41,6,'relax',0),L=(5,-41,6,'relax',0),lean=4); s.sfx(0,'footsteps_walk',3); s.sfx(k,'doorcrash',2); s.sfx(k+.05,'rain',0); s.shake(k,14,.3); cm(s,0,2.3,1.5,.95,1.35); cm(s,.02,3.2,HZ,1.1,2.9,dur=k); cm(s,k,3.25,HZ,1.1,3.3,dur=D)
def st(name,start,i,foot):
    @shot(name,start)
    def _(s):   # one, two, three, on wet stone
        rainset(s,'rack_wide',0,130,.5,blur=7,fg=False); D=s.dur; k=.12; q='f'+foot; y=you(s,px=(1130+30*i,1120),ppm=1450+120*i,yaw=(32,-24,28)[i],bndl=.38-.02*i,order=4); y.do(-1,dur=.01,wet=.6,**{q+'u':22,q+'f':22,q+'p':-16}); y.do(.0,dur=k,ease='grav',**{q+'u':0,q+'f':16,q+'p':0})
        an=lambda t:bpx(y,'an'+foot,(5,-6,8))(t); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(620,1080,1720,1210),fill('8fb0dc',.55)),'back'); s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeLTRB(an(k)[0]-r,1150-r*.16,an(k)[0]+r,1150+r*.16),stroke('eaf4ff',8*(1-u)+1,.9*(1-u))) for r,u in((60+620*v,v) for v in(clamp((t-k-.12*j)/.8) for j in range(3))) if 0<u<1],'back')
        splashes(s,((k,lambda t:(lambda b:(b[0],1140,b[2]*.55))(an(t)),2.4,30,-90,62),),'front','cfe6ff',1.6); beep(s,y,k,3,low=1 if i==2 else 0); fee(s,y,k+.16,d=.26,w=30,snd=-2,hop=30); s.sfx(k,'splash',3); s.sfx(k,'thump',2); s.shake(k,9,.2); s.sfx(0,'rain',-6); s.cam(0,.5,.74,1.25); s.cam(k,.5,.75,1.36,dur=.08,ease='out'); s.cam(k+.1,.5,.75,1.42,dur=D,ease='lin')
    return _
st('J06','j06-0.05',0,'R'); st('J06b','j06:Thirty-0.12',1,'L'); st('J06c','j06:Thirty#2-0.12',2,'R')
@shot('J07','j07-0.12')
def _(s):   # the pouring rain
    rainset(s,'rack_wide',0,230,.7); W0=s.T; D=s.dur; y=you(s,(-1.4,1.1,0),yaw=70,hyaw=-22,emo='determined',look=(.5,0),order=5,bndl=.34); mq(y); y.do(-1,dur=.01,wet=.6,lean=7,smile=-.5); y.walk(-.3,D+.5,(1.6,1.1,0),swing=.8); s.sfx(0,'rain',2); s.sfx(.1,'splash',-6); s.sfx(.75,'splash',-6); splashes(s,[(.25+.42*i,(lambda t,i=i:pk(s,-1.0+.45*i,1.0,.02)),2.0,16,-90,60) for i in range(4)],'front','cfe6ff',1.2); cm(s,0,-.8,1.4,1.2,1.75); cm(s,.02,.3,1.6,1.4,1.12,dur=D)
@shot('J08','j08-0.12')
def _(s):   # freezing, and still better
    rainset(s,'rack_mid',0,170,.6,blur=6,fg=False); W0=s.T; D=s.dur; f=W0('j08:freeze')-.05; y=you(s,px=(PW/2,1940),ppm=940,yaw=8,emo='determined',look=(.1,0),order=5,bndl=.34); mq(y); y.do(-1,dur=.01,wet=.6,smile=-.4); y.do(f-.1,dur=.3,R=(-12,-16,18,'grip',0),L=(-12,-16,18,'grip',0),sh=9,emo='hurt'); y.tremble(f,D+.2,1.7)
    def br(c,t):
        for i in range(3):
            u=(t-f-.05-.6*i)/1.1
            if 0<u<1: x,yy,p=bpx(y,'head',(3,-13,24))(t); [c.drawCircle(x+p*(.10+.40*u)+j*p*.07,yy+p*(.02-.12*u)+(j%2)*p*.05,p*(.05+.07*u),fill('ffffff',.55*(1-u))) for j in range(3)]
    s.prop(br,'front'); s.sfx(0,'rain',0); s.sfx(f,'breath',3); s.cam(0,.5,.52,1.14); s.cam(.02,.5,.51,1.26,dur=D,ease='lin')
@shot('J08b','j08:spend-0.12')
def _(s):   # the warm windows behind her
    rainset(s,'rack_mid',0,190,.6); W0=s.T; D=s.dur; y=you(s,(1.0,.7,0),yaw=22,emo='determined',look=(.3,0),order=6,bndl=.34); mq(y); y.do(-1,dur=.01,wet=.6,smile=-.5,lean=4); y.do(W0('j08:minute')-.6,dur=.35,yaw=150,hyaw=20); y.wob(0,D,'side',1.,1.); s.prop(lambda c,t:[glow(c,x,y_,360,'ffd98a',.34) for x,y_ in((322,449),(806,449),(1282,449),(1766,449))],'back'); s.sfx(0,'rain',0); cm(s,0,.9,1.2,1.1,1.7); cm(s,.02,.6,2.2,1.6,1.35,dur=D)
@shot('J09','j09-0.12')
def _(s):   # a room full of people, through the glass
    rainset(s,'rack_mid',0,0,.6); W0=s.T; D=s.dur; q=random.Random(8); wx,wy,ww,wh=1284,449,300,372; DP=[(q.uniform(wx-ww*.45,wx+ww*.45),q.uniform(wy-wh*.45,wy+wh*.45),q.uniform(3,7),q.uniform(0,6)) for _ in range(34)]
    def f(c,t):
        r=sk.Rect.MakeLTRB(wx-ww*.42,wy-wh*.43,wx+ww*.42,wy+wh*.43); c.save(); c.clipRect(r,sk.ClipOp.kIntersect,True); c.drawRect(r,fill('ffcf84')); c.drawRect(sk.Rect.MakeLTRB(r.left(),wy+wh*.08,r.right(),r.bottom()),fill('5f93d6'))
        for i in range(9): X=wx-ww*.40+i*ww*.10; person(c,X,wy+wh*(.62 if i%2 else .74),150,(34,23,47,52,8,29,41,11,15)[i],('rest','cheer','hips','rest')[i%4],('laugh','happy','grin','laugh')[i%4],yaw=(22,-22,0)[i%3],hop=.02*abs(math.sin(t*5+i)))
        c.drawRect(r,fill('ffc870',.16)); c.restore(); [c.drawPath(poly(p_,False),stroke('d7deee',9)) for p_ in([(wx,r.top()),(wx,r.bottom())],[(r.left(),wy),(r.right(),wy)])]; c.drawRect(r,stroke('d7deee',10))
        for x,y_,r_,ph in DP: yy=y_+((t*20*(r_-2)+ph*9)%60 if r_>5.4 else 0); c.drawCircle(x,yy,r_*.8,fill('dff0ff',.75)); c.drawCircle(x-r_*.2,yy-r_*.2,r_*.25,fill('ffffff'))
        glow(c,wx,wy,360,'ffd98a',.22)
    s.prop(f,'back'); s.sfx(0,'rain',-3); s.sfx(.3,'crowd_laugh',-18); rainy(s,150,.5,ground=None); s.cam(0,wx/PW,wy/PH+.03,2.2) ; s.cam(.02,wx/PW,wy/PH,2.8,dur=D,ease='lin')
@shot('J10','j10-0.12')
def _(s):   # what it costs
    rainset(s,'rack_wide',0,240,.75); W0=s.T; D=s.dur; y=you(s,(.35,1.0,0),yaw=14,emo='sad',look=(.1,-.4),order=6,bndl=.33); mq(y); y.do(-1,dur=.01,wet=.6,smile=-.4); y.do(W0('j10:costs')-.1,dur=.35,look=(.05,-.9),hpitch=8); y.do(W0('j10:stand')-.1,dur=.4,look=(0,0),hpitch=0,emo='determined',smile=-.5); [ (flashb(y,.5+.8*i,.35),s.sfx(.5+.8*i,'beep_low',-3)) for i in range(4)]
    s.prop(lambda c,t:(lambda q:[c.drawOval(sk.Rect.MakeLTRB(q[0]-r*q[2],q[1]-r*q[2]*.2,q[0]+r*q[2],q[1]+r*q[2]*.2),stroke('ff6a7a',7*(1-r/1.3)+1,.8*(1-r/1.3))) for r in(((t-.5)%.8)*1.6,) if t>.5 and r<1.3])(pk(s,.35,1.0,.05)),'back'); s.sfx(0,'rain',2); cm(s,0,.35,1.0,.95,2.3); cm(s,.02,.25,1.3,1.25,1.08,dur=D)
