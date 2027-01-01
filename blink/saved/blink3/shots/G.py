import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SLV='fff0d8'
def note_w(c,x,y,k,rot=0,fold=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); h=1-.5*fold; R(c,-30,-30*h,60,60*h,2,'ffe86a',4); (c.drawPath(poly([(-29,0),(29,0)],False),stroke('c9a92a',2.5)) if fold<.5 else None); c.restore()
@shot('G01','g01-0.14')
def _(s):   # five minutes later
    s.plate('class_two',blur=1); D=s.dur; W0=s.T; y=sit_(s,'tum','r1_3',emo='determined'); desk(y); n=sit_(s,'nad','r1_2',emo='curious'); desk(n); A=kids(s,(2,),skip=('r2_1','r2_5','r2_3')); n.do(.45,dur=.25,hyaw=34,look=(.8,0),hpitch=2); n.do(.8,dur=.2,hyaw=-20,look=(-.6,.2)); n.do(1.05,dur=.2,hyaw=30,look=(.8,-.2),emo='grin'); [s.sfx(.3+.5*i,'thump',-15) for i in range(2)]; clock_tick(s,-3); [y.blink(.2+.24*i,'RL',.04,.03,.05) for i in range(int(D/.24))]; x=s.project(0,4.2,1.1); s.cam(0,x[0],x[1]+30,1.15); s.cam(0,x[0]-90,x[1]+50,1.35,dur=D)
@shot('G02','g01:slides-0.25')
def _(s):   # the folded note crosses the aisle
    s.plate('class_two',blur=1); D=s.dur; W0=s.T; a=W0('g01:slides')-.05; z=W0('g01:aisle')-.15; y=sit_(s,'tum','r1_3',emo='determined'); desk(y); n=sit_(s,'nad','r1_2',emo='grin'); desk(n); A=kids(s,(2,),skip=('r2_1','r2_5','r2_3')); n.do(-1,dur=.01,hyaw=26,look=(.8,-.4),hpitch=6)
    P0=s.project(-.42,3.62,.80); P1=s.project(.48,3.62,.80); u=lambda t:smooth((t-a)/(z-a)); N=lambda t:(lerp(P0[0],P1[0],u(t)),lerp(P0[1],P1[1],u(t))-34*math.sin(u(t)*3.14)); S_=lambda t:n.bone('head',t,(20,-36,10))[1:3]
    n.touch(a-.35,'L',lambda t:('px',N(t)[0]-40,N(t)[1]+4,30),.3,'point'); n.touch(z+.05,'L',None,.3)
    def f(c,t): note_w(c,*N(t),1.5,-6+10*u(t),.55)
    s.prop(f,'front'); y.do(z-.1,dur=.2,hyaw=-20,look=(-.7,-.6),emo='curious',hpitch=10); s.sfx(a,'paper_unfold',-2); s.sfx(z-.05,'paper_unfold',-4); s.cam(0,(P0[0]+P1[0])/2-60,P0[1]-150,1.5); s.cam(0,(P0[0]+P1[0])/2+80,P0[1]-150,1.75,dur=D)
@shot('G03','g02-0.14')
def _(s):   # the question
    s.plate('class_top',blur=3); D=s.dur; W0=s.T; o=.30
    def f(c,t):
        c.save(); c.translate(560,560); c.rotate(-4); examp(c,t,.5,1.2); c.restore(); k=smooth(t/o); c.save(); c.translate(1010,540+60*(1-k)); c.rotate(3-9*(1-k)); c.scale(1.35,1.35*(.5+.5*k)); notef(c,t,1.); 
        if k<1: R(c,-280,-280,560,280*(1-k)+1,8,'f2cf3a',7)
        c.restore(); bighand(c,CL,1440,900,20,205,'pinch',side='R',sleeve=SLV)
    s.prop(f,'screen'); s.sfx(.05,'paper_unfold',0); [s.sfx(.3+.5*i,'pop',-10) for i in range(int(D/.5))]; s.cam(0,.5,.5,1.2)
@shot('G04','g03-0.14')
def _(s):   # flips the paper
    s.plate('class_top',blur=3); D=s.dur; W0=s.T; a=W0('g03:flip')-.1; b=W0('g03:scribble')-.15; L_=[(-250,-260,250),(-250,-150,150)]
    def f(c,t):
        u=smooth((t-a)/.55); w=math.cos(u*3.14159); c.save(); c.translate(860,560-120*math.sin(u*3.14)); c.rotate(-3+6*math.sin(u*3.14)); c.scale(1.2*max(.03,abs(w)),1.2)
        if w>0: examp(c,t,.5,1.)
        else: blank(c)
        c.restore()
        if t>b-.1:
            i=max(0,t-b); x=720+((i*900)%420); y=300+70*math.sin(i*36); pa=[(720+q*14,300+34*math.sin(q*1.3)) for q in range(int(min(30,i*64))+1)]; (c.drawPath(spline(pa,False),stroke('2a1f6a',9)) if len(pa)>2 else None); x,y=pa[-1]; hand_(c,x,y)
        else: bighand(c,CL,1330-260*math.sin(u*3.14),760-160*math.sin(u*3.14),20,205,'pinch',side='R',sleeve=SLV)
    s.prop(f,'screen'); s.sfx(a,'paper_unfold',3); [s.sfx(b+.13*i,'phone_typing',-3) for i in range(int(max(0,D-b)/.13))]; s.cam(0,.5,.5,1.2)
def blank(c): R(c,-310,-410,620,820,10,'fffdf6',8); [c.drawPath(poly([(-280,-330+i*74),(280,-330+i*74)],False),stroke('bcd2f2',3,.8)) for i in range(10)]; c.drawPath(poly([(-225,-400),(-225,400)],False),stroke('ff9a9a',3,.7))
def hand_(c,x,y):
    bighand(c,CL,x+135,y+85,14,205,'pinch',side='R',sleeve=SLV); c.save(); c.translate(x+135,y+85); c.rotate(25); R(c,820,-133,1900,266,0,SLV,.01); R(c,820,62,1900,71,0,mix(SLV,'b9a0c8',.55),.01); [c.drawPath(poly([(820,k),(2700,k)],False),stroke(INK,17)) for k in(-133,133)]; [c.drawPath(poly([(820,k),(2700,k)],False),stroke(mix(SLV,INK,.25),8,.5)) for k in(-62,-21,21,62)]; c.restore()
    c.save(); c.translate(x,y); pencil(c,1.5); c.restore()
@shot('G05','g04-0.14')
def _(s):   # $2 a second = $120 a minute = $7,200 an hour
    s.plate('class_top',blur=3); D=s.dur; W0=s.T; T1=W0('g04:two')+.0; E1=W0('g04:equals')-.1; T2=W0('g04:one')-.05; E2=W0('g04:equals#2')-.1; T3=E2+.42; TH=W0('g04:an')
    W=[(T1,.75,'$2',650,300,120,'2a1f6a'),(T1+.85,.35,'/ 1s',930,300,86,'e8385a'),(E1,.18,'=',520,470,110,'2a1f6a'),(T2,.80,'$120',650,470,120,'2a1f6a'),(T2+.95,.35,'/ 60s',1030,470,86,'e8385a'),(E2,.18,'=',520,690,110,'2a1f6a'),(T3,.95,'$7,200',650,700,150,'1f9a50')]
    def f(c,t):
        c.save(); c.translate(900,560); c.scale(1.5,1.5); c.rotate(0); blank(c); c.restore(); c.drawPath(spline([(640+q*14,170+28*math.sin(q*1.3)) for q in range(31)],False),stroke('2a1f6a',9)); pen=(1180,840)
        for a,d,tx,x,y,sz,col in W:
            if t>=a: p=clamp((t-a)/d); q=wr(c,tx,x,y,sz,p,col); pen=q if p<1 else (x+40 if 0 else q[0]+30,q[1]+50)
        if t>TH-.1: k=pop(t,TH-.05,.3,2.); c.save(); c.translate(1420,640); c.scale(k,k); clockf(c,0,0,70,t*7); c.restore()
        if t>W0('g04:seven'): u=clamp((t-W0('g04:seven'))/.35); c.drawPath(poly([(640,735),(640+600*u,725)],False),stroke('e8385a',12)); pen=(640+600*u,728) if u<1 else (1330,850)
        hand_(c,*pen)
    s.prop(f,'screen'); [s.sfx(a+.12*i,'phone_typing',-3) for a,d,*_ in W for i in range(max(1,int(d/.12)))]; s.sfx(T2+.8,'coin_ding',-2); s.sfx(W0('g04:seven')+.02,'money_thud',-5); s.sfx(W0('g04:seven')+.02,'coin_ding',-2); s.cam(0,.5,.5,1.2)
@shot('G06','g04:an+0.45')
def _(s):   # the two faces. it stays on them
    s.plate('class_two',blur=1.5); D=s.dur; y=sit_(s,'tum','r1_3',emo='wow'); n=sit_(s,'nad','r1_2',emo='wow'); A=kids(s,(2,),skip=('r2_1','r2_5','r2_3')); [a.do(-1,dur=.01,mopen=0,R=(-2,-12,24,'pinch',0),L=(-4,-16,22,'flat',0),hpitch=10,look=(0,-.6)) for a in(y,n)]; y.do(.15,dur=.2,hpitch=0,hyaw=-26,look=(-.8,0)); n.do(.22,dur=.2,hpitch=0,hyaw=26,look=(.8,0)); y.do(.55,dur=.2,emo='grin'); n.do(.6,dur=.2,emo='grin'); s.sfx(.1,'magic_shimmer',-2); s.sfx(.1,'coin_ding',2); x=s.project(0,4.2,1.1); s.prop(lambda c,t:ndcount(c,min(t,.7),.06,'$7,200',x[0]+5,x[1]-95,120),'front'); s.cam(0,x[0],x[1]+10,1.3); s.cam(0,x[0],x[1]-10,1.45,dur=D)
