from stage import *
S={'you':(2.55,1.33,.47),'nora':(3.45,1.33,.47),'chase':(3.22,2.11,.85)}
def trio(s,chase=True,night='',**k):
    y=s.actor('you',S['you'],sit=.38,yaw=14,order=2,**k.get('you',{})); n=s.actor('nora',S['nora'],sit=.38,yaw=-14,order=3,**k.get('nora',{}))
    c=s.actor('chase',S['chase'],sit=.38,order=1,**k.get('chase',{})) if chase else None
    return y,n,c

@shot('A01',0)
def _(s):
    s.plate('bleach_two')
    y,n,c=trio(s,you=dict(emo='warm',pose='lap',look='nora'),nora=dict(emo='happy',pose='lap',look='you'),chase=dict(emo='smug',pose='knees',look='you'))
    n.laugh(0,.5,.6); c.do(.05,dur=.45,lean=24,yaw=6,shiftb=6); c.do('a01',emo='grin',look='nora',pose='mid'); c.do('a01:two',look='nora',R=(26,-20,34,'open',-20),L=(26,-20,34,'open',-20))
    y.do('a01+0.25',look=(.5,.75),emo='curious',hroll=6); n.do('a01+0.4',look=(-.6,.7),emo='curious')
    n.do('a01:thing',dur=.12,emo='shock',look='you',lean=-5,pose='chest2'); y.do('a01:thing+0.1',emo='nervous',look='nora'); c.do('a01:thing',browd=8,hroll=-9)
    s.cam(0,.50,.43,1.25); s.cam(0,.50,.42,1.5,dur=s.dur,ease='smooth'); s.sfx(0,'crowd_murmur',-16)

@shot('A02','a02-0.10')
def _(s):
    s.plate('bleach_cu_r',blur=2)
    n=s.actor('nora','nora',yaw=-22,emo='shock',look=(-.5,.1),sit=.38 if False else None) if 'nora' in s.meta.get('marks',{}) else s.actor('nora',px=(1250,1560),ppm=900,yaw=-22,emo='shock',look=(-.5,.1))
    n.do('a02:no',dur=.16,ease='snap',emo='nervous',pose='mid',R=(24,-2,30,'open',-30),L=(24,-2,30,'open',-30)); n.shake('a02:no',1.3,18); n.do('a02:ew',dur=.16,emo='disgust',lean=-6,hroll=-7,blush=.7)
    n.do('a02:ew+0.35',dur=.3,emo='nervous',lean=0,hroll=0,blush=1.0)
    s.cam(0,.54,.40,1.25); s.cam(0,.54,.40,1.36,dur=s.dur,ease='out')

@shot('A03','a02:just-0.12')
def _(s):
    s.plate('bleach_two')
    y,n,c=trio(s,you=dict(emo='neutral',pose='lap',look='nora'),nora=dict(emo='nervous',pose='mid',look='chase'),chase=dict(emo='suspicious',pose='chin',look='nora',lean=16))
    n.do('a02:just+0.15',emo='shy',pose='clasp',look=(.2,-1),dur=.4,lean=6); n.do('a02:friends',dur=.5,blush=1,hpitch=8,hyaw=14)
    y.do('a02:friends+0.1',emo='worried',look='nora',dur=.5); c.do('a02:friends+0.2',emo='dry',look='you',hroll=7,dur=.4)
    s.cam(0,.52,.40,1.62); s.cam(0,.535,.40,1.78,dur=s.dur)

@shot('A04','a03-0.16')
def _(s):
    s.plate('bleach_two',blur=9)
    y,n,_=trio(s,chase=False,you=dict(emo='neutral',pose='lap',look='nora'),nora=dict(emo='shy',pose='clasp',look='down')); y.do(0,dur=.01,yaw=2,R=(14,-30,18,'relax',0))
    k='a03:crinkles'; p=y.point('pocket',s.T(k)); y.do(k,bulge=1,dur=.18,ease='snap'); y.do(k,dur=.15,look='down',emo='curious'); y.do(s.T(k)+.35,R=(6,-31,20,'claw',20),dur=.3)
    s.prop(lambda c,t:PR.burst(c,p[0],p[1],t-s.T(k),r=95,n=10),'front'); 
    s.cam(0,p[0]+20,p[1]-150,2.3); s.cam(.05,p[0],p[1]-10,3.9,dur=s.T(k)-.05,ease='smooth'); s.cam(s.T(k)+.1,p[0],p[1]-60,3.5,dur=.7); s.sfx(k,'crinkle_100'); s.shake(k,5,.3)

@shot('A05','a04-0.05')
def _(s):
    s.plate('bleach_cu_l',blur=3)
    y=s.actor('you',px=(1120,1600),ppm=930,yaw=12,emo='curious',look='down',R=(3,-31,16,'fist',0)); y.do(.05,dur=.45,ease='back',R=(10,-6,34,'pinch',0)); y.hold(0,'R',lambda c,a,h,g:(c.translate(-3,-7),c.rotate(-8+3*math.sin(a.q['t']*4)),PR.bill(c,100,23,bend=.35*math.sin(a.q['t']*2.6),glow=1)))
    y.do(.2,look=(-.15,-.35),dur=.2); y.do('a04:hundred',emo='shock',dur=.15,lean=-4,look=(-.15,-.25)); y.do('a04:hundred+0.7',emo='wow',lean=3)
    s.cam(0,.49,.44,1.16); s.cam('a04:hundred-0.05',.49,.43,1.42,dur=.28,ease='back'); s.cam('a04:hundred+0.4',.49,.43,1.5,dur=2,ease='lin'); s.sfx('a04:hundred','magic_shimmer',-8)

@shot('A06','a04:That-0.08')
def _(s):
    s.plate('bleach_two')
    y,n,c=trio(s,you=dict(emo='shock',pose='showR',look='down'),nora=dict(emo='shy',pose='clasp',look=(.9,-.4)),chase=dict(emo='bored',pose='phone',look='down'))
    y.hold(0,'R',PR.held_bill(100,19)); c.hold(0,'R',PR.phone); n.do(0,dur=.01,hyaw=24)
    y.do('a04:pocket',L=(4,-31,14,'pinch',0),look=(.1,-.9),dur=.3,emo='suspicious',lean=8); y.do('a04:empty',L=(13,-25,22,'open',-40),look=(.8,.2),dur=.3,emo='curious',lean=0); y.do('a04:sat',look='cam',emo='wow',dur=.2)
    s.cam(0,.46,.44,1.85); s.cam(0,.45,.42,2.05,dur=s.dur)

@shot('A07','a05-0.06')
def _(s):
    s.plate('bleach_cu_l',blur=5)
    y=s.actor('you',px=(1150,1580),ppm=880,yaw=-6,emo='smug',look='cam',pose='rest'); y.do(0,dur=.35,ease='back',lean=9); y.do(.1,dur=.3,L=(8,6,24,'flat',40)) # whispers behind a hand
    y.do('a05:lies',dur=.25,hroll=-6,emo='suspicious',look=(.7,0)); y.do('a05:you#1',look='cam',emo='smug',hroll=0,dur=.25)
    y.do('a05:paid-0.12',dur=.28,ease='snap',emo='grin',R=(24,0,26,'grip',0),L=(4,-40,8,'relax',0)); y.hold('a05:paid-0.12','R',PR.fan((1,5,20,100),20)); y.sfx=None
    s.sfx('a05:paid-0.1','bills_flutter',-4); s.cam(0,.49,.42,1.2); s.cam('a05:paid-0.12',.49,.42,1.34,dur=.3,ease='back'); s.prop(lambda c,t:PR.burst(c,*y.point('handR',s.T('a05:paid')),t-s.T('a05:paid-0.12'),r=150,n=12),'mid')

@shot('A08','a06-0.06')
def _(s):
    s.plate('bleach_cu_l',blur=12)
    y=s.actor('you',px=(1120,1580),ppm=800,yaw=8,emo='smug',look=(-.6,-.2),R=(19,-4,30,'pinch',0),L=(12,-26,18,'open',-40))
    st=[('a06:one',1,14),('a06:the',5,20),('a06:lie#2',20,27),('a06:bigger#2',50,36),('a06:bill',100,52)]
    for i,(k,v,w) in enumerate(st):
        y.hold(k+('-0.05'),'R',(lambda v,w,k:lambda c,a,h,g:(c.translate(-w*.30,-w*.28),c.rotate(-7+2*math.sin(a.q['t']*4)),c.scale(*(2*[.4+.6*back((a.q['t']-when(k)+.05)/.22,2.4)])),PR.bill(c,v,w,bend=.25*math.sin(a.q['t']*3),glow=1 if v==100 else 0)))(v,w,k)); s.sfx(k+'-0.05','pop' if i<4 else 'crinkle_100',-7+i)
    y.do('a06:the',emo='curious',dur=.2); y.do('a06:bigger#2',emo='wow',lean=-3,R=(22,0,28,'pinch',0)); y.do('a06:bill-0.05',emo='shock',lean=-11,R=(27,3,24,'grip',0),L=(20,2,20,'open',-30),dur=.22,ease='snap'); s.shake('a06:bill',12,.35)
    s.cam(0,.50,.44,1.3); s.cam('a06:The',.47,.43,1.16,dur=2.0) if 0 else s.cam('a06:the',.45,.43,1.12,dur=1.8)

@shot('A09','a07-0.08')
def _(s):
    s.plate('bleach_two')
    y,n,c=trio(s,chase=False,you=dict(emo='curious',pose='showR',look=(-.2,-.4)),nora=dict(emo='shy',pose='clasp',look='you')); y.hold(0,'R',PR.held_bill(100,19)); n.do(0,dur=.01,blush=.9)
    y.do('a07:friend-0.1',look='nora',dur=.3,yaw=26,emo='curious'); n.do('a07:friend+0.12',dur=.16,ease='snap',look=(1,.1),hyaw=26,emo='nervous',sh=5) # caught staring
    n.do('a07:just',dur=.4,L=(-4,8,22,'pinch',0),emo='shy'); y.do('a07:hundred',look=(-.2,-.4),yaw=12,dur=.3); y.do('a07:bucks',dur=.35,emo='suspicious',hroll=9,look=(-.2,-.3))
    s.cam(0,.50,.41,1.5); s.cam(0,.505,.41,1.68,dur=s.dur)

@shot('A10','a08-0.10')
def _(s):
    s.plate('bleach_wide')
    X=(-1.2,-1.6,0)
    y=s.actor('you',X,yaw=0,emo='curious',look='up',pose='mid'); px,py,pm,_=y.root(0)
    r=random.Random(5); k=s.T('a08:money')-.5
    sp=[(k+r.uniform(0,3.4)*(i/90)**.7,px+r.uniform(-900,900),py-pm*3.4-r.uniform(0,260),r.uniform(-60,60),r.uniform(80,240),r.choice([1,1,5,10,20,100])) for i in range(90)]
    far=[(k+r.uniform(0,3.6)*(i/70)**.7,px+r.uniform(-1000,1000),py-pm*3.6-r.uniform(0,300),0,120,r.choice([1,5,20])) for i in range(70)]
    B=PR.Falling(far,py-pm*.25,g=1100,w=pm*.13,seed=3,spread=pm*.18); F=PR.Falling(sp,py+pm*.5,g=1500,w=pm*.24,seed=9,spread=pm*.42)
    s.prop(lambda c,t:B.draw(c,t),'back'); s.prop(lambda c,t:F.draw(c,t),'mid')
    y.do('a08:money',emo='wow',look='up',dur=.3); y.do('a08:every-0.1',pose='wide',emo='happy',lean=-6,dur=.4); y.jump('a08:time',.28,.5); y.do('a08:someone',look='cam',emo='grin',lean=0,pose='shrug'); s.sfx(k,'bills_flutter',-4)
    s.cam(0,px,py-pm*1.0,4.2); s.cam(0,px+pm*.3,py-pm*1.05,2.5,dur=s.dur*.75,ease='smooth')
