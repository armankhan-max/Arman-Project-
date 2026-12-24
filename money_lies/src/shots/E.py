import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stage import *
from _ef import *
PL=(-1.08,1.72,0); YS=(1.32,1.22,0); SW=(1.10,1.72,0)       # Pop's chair, your standing spot, your chair
FT=((9,0,-13),(8,0,-10))
def popseat(s,**k): return s.actor('pop',PL,sit=.45,cast=GOOD,**dict(dict(yaw=58,emo='gentle',pose='lap',feet=FT),**k))
def field(s,n=1.,seed=11,front=1.22,layer='front'):
    """the hundreds after the flood: one drift round your feet, the rest across the tiles"""
    M=Money(s,seed); M.rest(int(150*n),(1.05,.95),(.55,.34),.05).rest(int(110*n),(.1,.85),(.95,.35),.02).rest(int(46*n),(-.5,1.25),(.6,.5),0); return money(s,M,front,layer)

@shot('E01','e01-0.5')
def _(s):
    s.plate('kitchen_wide'); lamp(s)
    p=popseat(s,emo='sad',pose='clasp',look='down',yaw=50); p.do(0,dur=.01,R=(-12,-22,27,'grip',0),L=(-11,-21,28,'grip',0))
    y=s.actor('you',(2.75,.95,0),yaw=-80,emo='tired',look=(-.2,-.7),layer=0); y.walk(.15,1.75,YS,turn=-38); y.do(1.6,look='pop',emo='curious',dur=.3); y.do('e01:kitchen',emo='worried',dur=.4,lean=2)
    p.do(1.5,dur=.35,look='you'); p.do(1.75,dur=.4,emo='gentle')
    s.cam(0,.53,.52,1.03); s.cam(0,.50,.53,1.22,dur=s.dur,ease='smooth'); s.sfx(.15,'footsteps_walk',-10)

@shot('E02','e01:good-0.22')
def _(s):
    s.plate('kitchen_cu_l',blur=2); lamp(s,.9)
    p=s.actor('pop',(-.95,1.75,0),sit=.45,cast=GOOD,yaw=16,emo='nervous',look=(.45,.05),pose='lap',sweat=0,blush=0); p.quiet()
    p.do('e01:good',dur=.4,R=(-10,-9,15,'pinch',10),L=(-13,-9,15,'pinch',10),look='down',hroll=-3) # squares the bow tie
    p.wob('e01:shirt','e01:shirt+0.7','hroll',2.5,2.6); p.do('e01:shirt+0.7',dur=.45,R=(-6,-27,17,'flat',0),L=(-12,-38,26,'relax',0),emo='gentle',look=(.5,.05)) # smooths the front down
    p.do("e01:one",dur=.3,look='cam',emo='dry',hroll=4); p.do('e01:one+0.75',dur=.4,look='down',emo='sad',hroll=0,lean=3)
    s.cam(0,.475,.47,1.06); s.cam(0,.475,.45,1.2,dur=s.dur)

@shot('E03','e01:funerals-0.12')
def _(s):
    pick(s,'park_mid','bleach_cu_l',blur=6,fg=False,grade=dict(sat=.18,tint=(.62,.68,.88),bright=-.05)); s.light(dir=(-.7,-.6),tint=(.80,.84,.98),shade=(.62,.60,.80),rim=None)
    for i,(x,y_,pp) in enumerate(((560,1500,560),(1810,1520,600))):
        a=s.actor(f'm{i}',px=(x,y_),ppm=pp,cast=variant('pop',top='3a3350',outfit='blazer',inner='e8e4ee',pants='2b2440',hair=('6b4a38','a8a4b4')[i]),emo='sad',look='down',yaw=(25,-25)[i],pose='clasp',blur=5); a.do(0,dur=.01,R=(6,-14,22,'grip',0)); a.hold(0,'R',umbrella)
    p=s.actor('pop',**headat('pop',GOOD,1110,560,1180),yaw=16,emo='sad',look='down',pose='holdR',lean=2); p.do(0,dur=.01,R=(14,-16,18,'grip',0),L=(-4,-12,24,'pinch',0)); p.hold(0,'R',umbrella).hold(0,'L',flower); p.quiet('b02')
    s.prop(lambda c,t:rain2d(c,t),'front'); s.cam(0,.475,.45,1.14); s.cam(0,.475,.45,1.18,dur=s.dur,ease='lin'); s.sfx(0,'wind_soft',-12)

@shot('E04','e01:doctors-0.08')
def _(s):
    pick(s,'hosp_wide','shop_cu_bench',blur=11,fg=False,grade=dict(sat=.75,tint=(1.0,1.05,1.0),bright=.03)); s.light(dir=(-.65,-.75),tint=(.96,1.02,1.0),shade=(.66,.68,.86),rim=None)
    p=s.actor('pop',**headat('pop',GOOD,1110,580,1180),yaw=16,emo='frozen',look=(.7,.1),pose='lap',teeth=0,mopen=0,smile=-.05,mw=.6,blush=.7,lean=-3); p.do(0,dur=.01,sh=7) # holding his breath for her
    d=s.actor('doctor',**headat('doctor',None,1850,560,1080),yaw=-62,emo='gentle',look=(-.3,-.35),R=(-6,-12,60,'pinch',0),L=(4,-30,20,'relax',0)); d.quiet()
    d.hold(0,'R',lambda c,a,h,g:(c.drawCircle(-6,0,4.4,stroke(INK,2.6)),c.drawCircle(-6,0,4.4,fill('dfe6f5'))))
    p.do('e02-0.42',dur=.1,sh=0,mopen=.35,emo='gentle'); s.cam(0,.475,.45,1.18); s.cam(0,.475,.45,1.22,dur=s.dur,ease='lin')

@shot('E05','e02-0.16')
def _(s):
    s.plate('kitchen_cu_r',blur=5); lamp(s,-.9)
    y=s.actor('you',**headat('you',None,1190,560,1080),yaw=-24,emo='worried',look=(-.55,-.35),pose='rest'); y.do(0,dur=.35,R=(-14,-28,20,'grip',0),L=(-11,-27,22,'grip',0),lean=4)
    y.do('e02.end',dur=.3,emo='nervous',sweat=0,blush=0); y.wob('e02.end-0.1','e02.end+0.4','bob',.8,3)
    s.cam(0,.50,.45,1.08); s.cam(0,.50,.44,1.16,dur=s.dur)

@shot('E06','e03-0.1')
def _(s):
    s.plate('kitchen_cu_l',blur=3); lamp(s,.9)
    p=s.actor('pop',(-.95,1.75,0),sit=.45,cast=GOOD,yaw=20,emo='gentle',look='down',pose='lap'); p.do('e03:looks-0.1',dur=.5,look=(.5,.28),emo='gentle',lean=2); p.do('e03:you+0.1',dur=.5,smile=.15,browa=10,gloss=.7)
    s.cam(0,.475,.42,1.22); s.cam(0,.475,.41,1.34,dur=s.dur)

@shot('E07','e03:Then-0.08')
def _(s): # what he sees: the old jacket, on somebody else
    s.plate('kitchen_cu_r',blur=8); lamp(s,-.9)
    y=s.actor('you',**headat('you',None,1180,250,1150),yaw=-14,emo='worried',look=(-.5,-.2),pose='rest'); y.do('e03:jacket+0.7',look='down',dur=.4)
    q=y.point('pocket',.3); s.cam(0,.50,.42,1.25); s.cam(.05,q[0]+130,q[1]-90,1.95,dur=1.9,ease='smooth')

@shot('E08','e03:takes-0.35')
def _(s): # the pause before the lie
    s.plate('kitchen_cu_l',blur=9); lamp(s,.9)
    p=s.actor('pop',(-.95,1.75,0),sit=.45,cast=GOOD,yaw=14,emo='sad',look=(.45,-.35),pose='lap',hpitch=-3); p.do(.7,dur=.5,look='down',lid=.75,smile=-.3); p.do(1.0,dur=.5,sh=5); p.do(1.6,dur=.7,sh=0) # breath in, breath out
    p.wob(1.25,1.62,'hpitch',-3.5,1.4) # swallows
    p.do(s.dur-.75,dur=.4,look=(.5,.2),emo='gentle',lid=.2)
    s.cam(0,.49,.42,1.46); s.cam(0,.49,.42,1.68,dur=s.dur,ease='smooth')

@shot('E09','e04-0.1')
def _(s):
    s.plate('kitchen_cu_l',blur=4); lamp(s,.9)
    p=s.actor('pop',(-.95,1.75,0),sit=.45,cast=GOOD,yaw=22,emo='gentle',look=(.5,.2),pose='lap'); p.do(.05,dur=.4,emo='warm',browa=5); p.nod('e04:health',1,5); p.do('e04:kiddo',dur=.35,L=(2,-14,34,'open',-30),hroll=4) 
    p.do("e04:I'm-0.1",dur=.3,hroll=0,emo='gentle',browa=3,smile=.42,lid=.08,low=.12,mw=.85); p.do("e04:I'm-0.02",dur=.35,L=(-5,-36,24,'flat',0))
    s.cam(0,.475,.43,1.2); s.cam(0,.475,.42,1.36,dur=s.dur)

@shot('E10','e04:fine+0.12')
def _(s): # you want to believe it
    s.plate('kitchen_cu_r',blur=5); lamp(s,-.9)
    y=s.actor('you',**headat('you',None,1190,560,1120),yaw=-20,emo='worried',look=(-.5,-.3),pose='clasp'); y.do(.1,dur=.45,emo='warm',sh=0,pose='rest',lean=-2)
    y.do('e05:crinkle-0.25',dur=.5,smile=.15,browa=6,look=(-.12,-.95),emo='curious'); y.do('e05:time',dur=.35,emo='scared',sweat=0,wob=0,mopen=0,lean=-2)
    s.cam(0,.50,.45,1.14); s.cam(0,.50,.45,1.3,dur=s.dur)

@shot('E11','e05.end-0.42')
def _(s): # the held second
    s.plate('kitchen_cu_r',blur=6); SWL=lambda t:.10*smooth((t-.25)/.3); s.prop(lambda c,t:bigpocket(c,t,SWL(t)),'front'); s.cam(0,.44,.52,1.12); s.cam(0,.44,.52,1.2,dur=s.dur)

@shot('E12','e06:swells-0.5')
def _(s):
    s.plate('kitchen_cu_r',blur=6); T=s.dur; a=s.T('e06:swells'); f=s.T('e06:fist')
    def sw(t): # three shoves, each bigger, then the clench
        return .10+.30*back((t-a+.1)/.28)+.32*back((t-lerp(a,f,.55))/.26)+.46*back((t-f+.05)/.25,2.2)
    s.prop(lambda c,t:bigpocket(c,t,sw(t),strain=clamp((t-a)/(T-a))**1.5),'front')
    s.cam(0,.44,.52,1.2); s.cam(0,.44,.55,1.42,dur=T,ease='in'); s.shake('e06:swells-0.1',8,.3); s.shake('e06:fist-0.05',18,.5); s.sfx('e06:swells-0.1','crinkle_100',-4); s.sfx('e06:fist-0.05','money_thud',-4); s.sfx('e06:fist','seam_rip',-6)

@shot('E13','e06:button-0.18')
def _(s): # button: pocket -> pendant lamp -> empty soup bowl
    s.plate('kitchen_table'); k=s.T('e06:button')+.14; LX=(1168,118); B=s.project(-.42,1.70,.80); G=8200; h1=.13
    y=s.actor('you',(1.02,1.98,0),yaw=-40,emo='scared',look='down',pose='brace',bulge=1,order=1); p=s.actor('pop',(-1.02,1.72,0),sit=.45,cast=GOOD,yaw=52,emo='worried',look='you',pose='lap',order=2)
    P0=y.point('pocket',k); v=((LX[0]-P0[0])/h1,(LX[1]-P0[1])/h1); t2=k+h1; fall=(-lerp(-260,-260,1)+math.sqrt(260**2+2*G*(B[1]-LX[1])))/G; fall=(260+math.sqrt(260**2+2*G*(B[1]-LX[1])))/G; vx=(B[0]-LX[0])/fall; t3=t2+fall
    lamp(s,swing=lambda t:(0 if t<t2 else .55*math.exp(-(t-t2)*.9)*math.sin((t-t2)*7.5)))
    def btn(c,t):
        if t<k: return
        if t<t2: x,yy=lerp(P0[0],LX[0],(t-k)/h1),lerp(P0[1],LX[1],(t-k)/h1); c.drawPath(poly([(x,yy),(x-v[0]*.05,yy-v[1]*.05)],False),stroke('ffe9b0',9,.6)); r=0
        elif t<t3: x,yy=ball(LX,(vx,-260),G,t-t2); r=(t-t2)*1500
        else: # rattles round the bowl and settles
            u=t-t3; e=math.exp(-u*2.6); a=u*17+1; x,yy=B[0]+math.cos(a)*44*e,B[1]+4+math.sin(a)*13*e-abs(math.sin(u*19))*26*e*e; r=u*900*e
        c.save(); c.translate(x,yy); c.rotate(r); c.scale(1,1 if t<t3 else .62); PR.button(c,28); c.restore()
    s.prop(btn,'front'); s.prop(lambda c,t:PR.burst(c,*LX,t-t2,r=70,n=7),'front'); s.prop(lambda c,t:PR.burst(c,*P0,t-k,r=90,n=9),'mid')
    y.do(k,dur=.1,ease='out',lean=-9,emo='shock',look=(-.3,.6)); y.do(k+.3,dur=.4,lean=-3,look=(-.8,-.1)); p.do(t2,dur=.12,look=(.5,.8),emo='shock',lean=-5,sh=4); p.do(t3,dur=.14,look=(.55,-.75)); p.do(t3+.15,dur=.3,lean=0,emo='worried')
    s.cam(0,.535,.46,1.10); s.cam(k,.50,.44,1.02,dur=.3,ease='out'); s.shake(k,14,.3); s.sfx(k,'pop',0); s.sfx(t2,'pop',-7); s.sfx(t3,'soup_spoon',-3)

@shot('E14','e06:Hundreds-0.10')
def _(s):
    s.plate('kitchen_wide'); lamp(s,swing=lambda t:.3*math.exp(-t*.9)*math.sin(t*7.5+2))
    y=s.actor('you',YS,yaw=-34,emo='shock',look='down',bulge=1,R=(24,-8,20,'open',-20),L=(24,-6,20,'open',-20)); p=popseat(s,emo='worried',look='you',lean=-3)
    M=Money(s,5).fountain(-.15,s.dur+.3,int(95*(s.dur+.45)),(1.18,1.10,.74),spread=.55,up=(.5,2.5),bias=(-1.15,-.75)); money(s,M,1.20)
    y.do(.05,dur=.25,ease='out',lean=-10,hpitch=6); y.tremble(0,s.dur,.7); y.do(.7,dur=.3,R=(4,-24,26,'open',20),L=(-8,-24,28,'open',20),emo='scared',sweat=0) # tries to catch them
    s.cam(0,.68,.56,1.75); s.cam(0,.60,.55,1.32,dur=.8,ease='out'); s.cam(.8,.59,.55,1.26,dur=s.dur); s.shake(0,12,.5); s.sfx(0,'bills_pour',0); s.sfx(.02,'whoosh_fast',-8)

@shot('E15','e06:floor-0.25')
def _(s): # tile level: they land
    s.plate('kitchen_floor'); lamp(s,.2,1.75,1.75)
    X=(-.42,.95,0); y=s.actor('you',X,yaw=18,feet=((9,0,1),(10,0,-3))); y.do(0,dur=.01,look='down')
    y.do(.35,dur=.22,crouch=.05); y.do(.6,dur=.3,crouch=0)
    M=Money(s,8).rest(34,(-.3,.75),(.55,.28)); M.rain(-.5,s.dur,int(70*(s.dur+.5)),(-1.1,.9),(.25,1.5),(1.0,1.7)); money(s,M,.93)
    s.cam(0,.46,.60,1.32); s.cam(0,.44,.64,1.52,dur=s.dur); s.sfx(0,'bills_flutter',-3)

@shot('E16','e06:they-0.12')
def _(s): # and he watches it say what he couldn't
    s.plate('kitchen_cu_l',blur=4); lamp(s,.9)
    p=s.actor('pop',(-.95,1.75,0),sit=.45,cast=GOOD,yaw=20,emo='worried',look=(.5,-.3),pose='lap'); M=Money(s,21,size=.24)
    M.rain(-.8,s.dur,int(16*(s.dur+.8)),(-.6,.0),(.95,1.16),(1.75,2.3)); M.rain(-.8,s.dur,int(26*(s.dur+.8)),(-1.0,-.4),(2.25,2.8),(1.75,2.3)); money(s,M,1.75)
    p.do(.45,dur=.6,emo='ashamed',look=(.35,-.7)); s.cam(0,.475,.43,1.2); s.cam(0,.475,.43,1.32,dur=s.dur); s.sfx(0,'bills_flutter',-7)

@shot('E17','e07-0.08')
def _(s):
    s.plate('kitchen_wide',blur=1.5); lamp(s); M=field(s,1.,front=1.17)
    y=s.actor('you',YS,yaw=-24,emo='shock',look='down',mopen=.25,R=(-3,-34,17,'flat',0),L=(-26,-32,20,'flat',0),bulge=.35); p=popseat(s,emo='ashamed',look='down',pose='clasp')
    T=Money(s,9).fountain(-.9,.35,16,(1.16,1.06,.78),spread=.5,up=(.8,2.2),bias=(-.4,-.3)); s.prop(lambda c,t:T.draw(c,t),'front')
    y.do('e07:thousand',dur=.4,look=(-.4,-.95),lean=3); y.do('e07:dollars+0.1',dur=.45,emo='hurt',look=(-.1,-.9),R=(6,-38,8,'relax',0),L=(6,-38,8,'relax',0))
    s.cam(0,.735,.55,2.05); s.cam(0,.575,.58,1.22,dur=s.dur,ease='smooth')

def tabletop(s,button=1):
    M=Money(s,31,size=.2,floor=.757).rest(3,(-.12,1.55),(.16,.06)); s.prop(lambda c,t:M.draw(c,t),'front')
    if button: B=s.project(-.42,1.70,.80); s.prop(lambda c,t:(c.translate(B[0]+3,B[1]+4),c.scale(1,.62),PR.button(c,23)),'front')
    return M
@shot('E18','e07:From-0.1')
def _(s): # one last bill comes down between them
    s.plate('kitchen_table'); lamp(s); p=s.actor('pop',(-1.02,1.72,0),sit=.45,cast=GOOD,yaw=40,emo='ashamed',look='down',pose='clasp'); p.do(0,dur=.01,R=(-12,-20,30,'grip',0),L=(-11,-19,31,'grip',0))
    tabletop(s)
    F=Money(s,33,size=.2,floor=.757); F._add(-.1,(-.62,1.50,1.75),(.25,0,-.4),100); s.prop(lambda c,t:F.draw(c,t),'front')
    p.do('e07:never',dur=.5,look=(.45,-.45)); p.do('e07:cent',dur=.5,lid=.85); y=s.actor('you',(1.02,1.98,0),yaw=-30,emo='hurt',look='pop')
    s.cam(0,.27,.46,1.62); s.cam(0,.27,.47,1.8,dur=s.dur)

@shot('E19','e08-0.45')
def _(s): # sixteen, and then five
    s.plate('kitchen_wide',blur=2.5); lamp(s); field(s,1.,front=1.17); k=s.T('e08')-.02
    y=s.actor('you',YS,yaw=-26,emo='hurt',look=(-.6,-.15),pose='rest'); b=s.actor('b5',YS,cast=LOOKS['kid'],jacket=True,yaw=-26,emo='hurt',look=(-.6,.25),speaker='YOU',alpha=0,L=(-11,-26,16,'grip',0)); y.quiet('e08')
    y.do(k,dur=.16,alpha=0); b.do(k-.02,dur=.16,alpha=1); b.tremble(k,s.dur,.35)
    s.cam(0,.73,.52,1.9); s.cam(k-.12,.73,.69,1.9,dur=.5); s.cam(k+.4,.73,.69,2.05,dur=max(.3,s.dur-k-.4))

@shot('E20','e09-0.24')
def _(s):
    s.plate('kitchen_table'); lamp(s); tabletop(s)
    p=s.actor('pop',(-1.02,1.72,0),sit=.45,cast=GOOD,yaw=48,emo='ashamed',look=(.5,-.1),pose='clasp',order=5); p.do(.12,dur=.4,look=(-.55,-.45),hyaw=-34,emo='sad',lid=.45) # can't look at him
    p.do('e09:stove-0.1',dur=.3,R=(6,-20,26,'flat',0),L=(4,-20,28,'flat',0),lean=20); p.do('e09:stove+0.1',dur=.5,sitting=0,lean=6); p.do('e09:stove+0.35',dur=.3,yaw=120,hyaw=0,pose='rest',look=(.2,-.5))
    y=s.actor('you',(1.02,1.98,0),yaw=-34,emo='hurt',look='pop',order=1)
    s.cam(0,.36,.46,1.34); s.cam(0,.38,.44,1.24,dur=s.dur)

@shot('E21','e10-0.12')
def _(s): # his back; you, ankle deep
    s.plate('kitchen_wide'); field(s,1.); lamp(s)
    p=s.actor('pop',(.22,2.42,0),cast=GOOD,yaw=165,emo='sad'); p.walk(-.8,1.15,(.92,2.42,0),turn=176); p.do(1.3,dur=.5,R=(-4,-16,26,'grip',0),L=(4,-24,18,'relax',0),hpitch=14); p.sob(1.9,s.dur+.2,.55); p.wob(1.6,s.dur+.5,'side',.8,.5)
    y=s.actor('you',YS,yaw=-60,emo='hurt',look='down',hyaw=0); y.do('e10:picks',dur=.6,yaw=-150,look=(0,.1)) # turns to him, says nothing
    s.cam(0,.58,.60,1.12); s.cam(0,.60,.60,1.24,dur=s.dur)

@shot('E22','e10:You-0.1')
def _(s):
    s.plate('kitchen_floor'); lamp(s,0,1.75,1.5)
    p=s.actor('pop',(-1.02,1.72,0),sit=.45,cast=GOOD,yaw=60,emo='sad',R=(-2,-39,17,'relax',0),L=(-6,-39,17,'relax',0),feet=((9,0,-12),(8,0,-15)))
    y=s.actor('you',(1.02,1.72,0),sit=.45,yaw=-56,emo='sad',R=(-5,-39,17,'relax',0),L=(-3,-39,17,'relax',0),feet=((9,0,-11),(8,0,-14)))
    M=Money(s,14).rest(120,(.75,1.35),(.45,.30),.06).rest(110,(-.2,1.1),(.8,.4),.02).rest(50,(-.8,1.4),(.35,.3),.03).rest(34,(.2,.55),(.5,.12)).rest(34,(.72,1.40),(.17,.05),.09).rest(24,(-.74,1.42),(.16,.05),.08); money(s,M,1.50)
    s.cam(0,.53,.60,1.2); s.cam(0,.60,.63,1.4,dur=s.dur)

@shot('E23','e10:and-0.15')
def _(s):
    s.plate('kitchen_table'); lamp(s)
    p=s.actor('pop',(-1.02,1.72,0),sit=.45,cast=GOOD,yaw=42,emo='sad',look='down',lean=6); y=s.actor('you',(1.02,1.72,0),sit=.45,yaw=-42,emo='hurt',look='down',tear=.8,lean=6)
    for a,h,o in((y,'R',0.),(p,'L',.75)):
        ot='L' if h=='R' else 'R'; a.do(0,dur=.01,**{ot:(0,-22,30,'relax',0),h:(-6,-20,36,'pinch',0)}); a.hold(0,h,silspoon)
        for i in range(-1,4):
            t=o+i*1.75; a.do(max(0,t+.1),dur=.5,**{h:(-15,3,25,'pinch',0)}); a.do(max(0,t+.75),dur=.5,**{h:(-6,-20,36,'pinch',0)}); a.do(max(0,t+.45),dur=.12,mopen=.25); a.do(max(0,t+.75),dur=.15,mopen=0)
    y.do('e10:eat+0.3',dur=.5,look=(-.7,.05)); y.do('e10:soup+0.2',dur=.4,look='down')
    tabletop(s,0)
    for X in(-.42,.42):
        B=s.project(X,1.70,.80); s.prop((lambda B:lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(B[0]-52,B[1]-14,B[0]+52,B[1]+12),fill('e2893a')),[c.drawPath(spline([(B[0]+k+math.sin(t*1.8+j*.8+k)*9,B[1]-20-j*30) for j in range(6)],False),stroke('ffffff',9,.16)) for k in(-26,10)]))(B),'front')
    s.cam(0,.50,.48,1.0); s.cam(0,.50,.48,1.10,dur=s.dur); s.sfx('e10:eat','soup_spoon',-12)

@shot('E24','e11-0.12')
def _(s): # by torchlight, the drawer
    s.plate('shop_drawer'); Q=s.meta['letter']; cx=sum(q[0] for q in Q)/4; cy=sum(q[1] for q in Q)/4; k=s.T('e11:letter')-.35
    tl=lambda t:(cx+lerp(620,40,smooth(t/(k+.2)))+26*math.sin(t*1.7),cy+lerp(120,0,smooth(t/(k+.2)))+18*math.sin(t*1.3))
    def env(c,t):
        c.save(); c.translate(cx,cy); c.rotate(-4-2*smooth((t-k-.3)/.4)); c.translate(0,-40*smooth((t-k-.35)/.5)); r=sk.Rect.MakeXYWH(-330,-190,660,380); q=sk.Path(); q.addRect(r); c.save(); c.translate(10,14); c.drawPath(q,fill('0c0620',.5,blur=12)); c.restore(); c.drawPath(q,stroke(INK,9)); c.drawPath(q,fill('f6efdd')); c.drawPath(poly([(-330,-190),(0,30),(330,-190)],False),stroke('b7a78e',6)); c.drawRect(sk.Rect.MakeXYWH(-300,130,52,-0+36),fill('d6524a')); c.drawRect(sk.Rect.MakeXYWH(-279,134,10,28),fill('fff')) if 0 else None
        c.drawPath(spline([(-220+i*22,148+4*math.sin(i*2.3)) for i in range(9)],False),stroke('8f93ad',8,.8)); PR.heart(c,1,'d6524a'); c.restore()
    s.prop(env,'back')
    y=s.actor('you',px=(1500,2350),ppm=1500,yaw=180,emo='worried',legs=0,alpha=1,shadow=0) if 0 else None
    def handp(c,t): # your hand slides in from below
        u=smooth((t-k)/.45); x,y_=cx+230+220*(1-u),cy+150+700*(1-u)-40*smooth((t-k-.35)/.5); r=HANDRIG; r.hand_big(c,x,y_,-1.95,s.getlight(t),13.5,'relax')
    s.prop(handp,'front')
    def dark(c,t):
        x,y_=tl(t); c.saveLayer(None,None); c.drawRect(sk.Rect.MakeLTRB(-300,-300,2600,1600),fill('0b0626',.80)); p=sk.Paint(BlendMode=sk.BlendMode.kDstOut); p.setShader(sk.GradientShader.MakeRadial((x,y_),620,[sk.Color(0,0,0,255),sk.Color(0,0,0,225),sk.Color(0,0,0,0)],[0,.55,1])); c.drawRect(sk.Rect.MakeLTRB(-300,-300,2600,1600),p); c.restore(); c.drawCircle(x,y_,430,fill('fff0b8',.10,blur=90))
    s.prop(dark,'front'); s.cam(0,.52,.50,1.08); s.cam(0,cx,cy,1.36,dur=s.dur); s.sfx(0,'door_creak',-14); s.sfx(k,'paper_unfold',-6)

@shot('E25',"e11:watch-0.1")
def _(s): # you read it in his chair, one clock lit
    s.plate('shop_cu_bench',blur=5,grade=dict(sat=.7,tint=(.42,.42,.68))); s.light(dir=(.45,-.45),tint=(.96,.86,.80),shade=(.42,.38,.62),rim=(.45,.5,.95)); s.lightfn=None
    y=s.actor('you',**headat('you',None,1150,560,1130),yaw=12,emo='worried',look=(.05,-.75),pose='holdboth',lean=5)
    y.do(0,dur=.01,R=(-2,-17,31,'grip',0),L=(-2,-17,31,'grip',0)); y.hold(0,'L',lambda c,a,h,g:(c.translate(-17,-6),c.rotate(-3+1.2*math.sin(a.q['t']*9)*a.q['wob']),PR.rr(c,-17,-13,35,30,.6,'e9dfc6',1.5),c.drawPath(poly([(-17,1),(18,1)],False),stroke('b7a78e',.8)),c.drawRect(sk.Rect.MakeLTRB(-17,1,18,17),fill(INK,.10))))
    y.wob(.1,s.dur,'gx',2.2,1.1); y.do("e11:It's-0.55",dur=.4,emo='shock',mopen=.08,look=(.05,-.7)); y.do("e11:It's-0.2",dur=.3,mopen=0,emo='hurt')
    s.cam(0,.50,.45,1.15); s.cam(0,.50,.44,1.34,dur=s.dur)

@shot('E26',"e11:It's-0.10")
def _(s):
    s.plate('shop_cu_bench',blur=14,grade=dict(sat=.7,tint=(.42,.42,.66))); L=s.getlight(0)
    def g(c,t):
        c.translate(1120,690+4*math.sin(t*2)); c.rotate(-3+.5*math.sin(t*7)); big_letter(c,860,t+s.t0); LL=Light((.45,-.6),shade=(.62,.54,.76))
        HANDRIG.hand_big(c,-560,330,-.55,LL,13,shape='grip',h='L'); HANDRIG.hand_big(c,560,400,math.pi+.55,LL,13,shape='grip',h='R')
    s.prop(g,'front'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kMultiply,Shader=sk.GradientShader.MakeRadial((1010,560),900,[sk.Color(255,244,214),sk.Color(255,236,200),sk.Color(110,96,150)],[0,.45,1]))),'screen')
    s.cam(0,1140,660,1.15); s.cam(0,1260,700,1.75,dur=s.dur+.2,ease='smooth'); s.sfx(0,'paper_unfold',-10); s.sfx('e11:heart','heartbeat',-8)

def calmarks(): return [(c_,r_,lambda c,z:cross_out(c,z)) for r_ in range(4) for c_ in range(7) if (0,5)<(r_,c_)<(3,5)]
def calshot(s,marks,tl,oy=330):
    """wall calendar by torchlight; tl(t) = torch centre in calendar pixels"""
    s.plate('shop_cu_bench',blur=14,grade=dict(sat=.6,tint=(.42,.42,.66))); w=1700
    def g(c,t):
        c.translate(300,oy); c.rotate(-2.2); calendar(c,w,5,7,marks(t)); x,y=tl(t); x+=14*math.sin(t*1.9); y+=10*math.sin(t*1.4)
        c.drawPath(poly([(-90,w*.42),(w*1.06,w*.18),(w*1.06,w*1.0),(-90,w*1.0)]),fill((.86,.78,.92,1),blend=sk.BlendMode.kMultiply))
        p=sk.Paint(BlendMode=sk.BlendMode.kMultiply); p.setShader(sk.GradientShader.MakeRadial((x,y),560,[sk.Color(255,240,205),sk.Color(255,232,190),sk.Color(120,100,150),sk.Color(66,56,112)],[0,.42,.75,1])); c.drawRect(sk.Rect.MakeLTRB(-800,-900,2600,1900),p)
    s.prop(g,'front'); return w/7
@shot('E27',"e11:Surgery's-0.12")
def _(s): # the kitchen calendar: crossed days, a red ring on the next Thursday
    k=s.T('e11:Thursday')-.12; z=1700/7
    calshot(s,lambda t:calmarks()+[(5,0,lambda c,q:jacket_doodle(c,q*.95)),(3,4,lambda c,q:ring(c,q,(t-k)/.38))],lambda t:(lerp(z*4.6,z*3.5,smooth(t/max(.3,k))),lerp(z*3.3,z*4.4,smooth(t/max(.3,k)))),oy=-380)
    s.cam(0,300+z*4.4,-380+z*3.3,1.8); s.cam(0,300+z*3.7,-380+z*4.3,2.4,dur=k+.35); None

@shot('E28','e12-0.12')
def _(s): # and up: a small heart, ringed. One square later, the jacket
    z=1700/7; a=s.T('e12:day'); X=lambda t:lerp(4.45,5.35,smooth((t-a+.05)/.9))*z
    calshot(s,lambda t:calmarks()+[(4,0,lambda c,q:(PR.heart(c,q*.17,'e8776d'),ring(c,q,(t-.25)/.45,'3f5fa8'))),(5,0,lambda c,q:jacket_doodle(c,q*.95))],lambda t:(X(t),z*.5))
    s.cam(0,300+z*4.45,330+z*.36,2.8); s.cam('e12:day-0.05',300+z*5.35,330+z*.33,2.9,dur=.9,ease='smooth'); None

@shot('E29','e12:before+0.25')
def _(s): # he already knew
    s.plate('kitchen_day_wide',blur=1.2); s.light(dir=(-.6,-.7)); p=s.actor('pop',(-.62,1.18,0),layer=1,yaw=34,emo='happy',look='you',pose='rest',R=(14,-26,20,'open',0)); y=s.actor('you',(.48,1.12,0),layer=1,yaw=-30,emo='happy',look='down',pose='wide',sway=0)
    y.do(.35,dur=.5,yaw=150,ease='smooth'); y.do(.9,dur=.6,yaw=205); p.do(.5,dur=.5,emo='warm'); p.do(.95,dur=.6,emo='sad',R=(-16,-13,16,'flat',0),look=(.2,-.55),lean=3,hpitch=4); p.do(max(1.7,s.dur-.7),dur=.4,emo='gentle',look='you')
    s.cam(0,.46,.56,1.5); s.cam(.4,.39,.50,1.95,dur=max(1.6,s.dur-.4)); s.grade(sat=1.0,tint=(1.06,1.0,.92)); s.bloom=.3

@shot('E30','e12.end-0.35')
def _(s):
    s.plate('shop_cu_bench',blur=5,grade=dict(sat=.7,tint=(.42,.42,.68))); s.light(dir=(.45,-.45),tint=(.96,.86,.80),shade=(.42,.38,.62),rim=(.45,.5,.95))
    y=s.actor('you',**headat('you',None,1150,560,1130),yaw=6,emo='hurt',look='down',pose='chest2',lean=3,tear=.5); y.do(0,dur=.01,R=(-14,-31,18,'flat',0),L=(-20,-16,17,'grip',0)); y.do(.15,dur=.6,emo='cry',mopen=.08); y.sob(.3,s.dur,.8)
    s.cam(0,.50,.45,1.3); s.cam(0,.50,.45,1.42,dur=s.dur); s.fade(s.dur-.5,s.dur,0,1)
