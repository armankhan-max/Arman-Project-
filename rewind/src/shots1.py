"""Shots, part 1: sections 1-6."""
from kit import *
sod=lambda h,m,s:h*3600+m*60+s
NCLK={'clock':clock(lambda t:sod(20,47,0)+(t%50),'PM')}
# ================= 1. HOOK : night, rain
YS=lambda x,y=-1.0,z=0,**k:a('you_s',x,y,z,**k)
MI=lambda x,y=-.6,z=0,**k:a('mia',x,y,z,**{**dict(mood='sad',d=-1),**k})
PH=dict(props={'F':'phoneb'},pose='call',fixF=1)
RED=lambda y=23,x=5.5,ang=.42,**k:car('red',x,y,ang,**k)
NC=[car('blue',-5.4,31,0),car('white',-5.3,44,0)]
W1=[(0.,10.9,-1.0),(4.,8.1,-1.0)]
S(0.,'nyc_n',None,A=[a('x2',9.6,16,.15,mv=[(0.,9.6,16),(5.,9.4,4)],keepd=1,back=0)],cars=[RED(27,5.0,.1,to=[(.55,5.7,23.4,.55),(.75,5.7,23.4,.55),(1.25,5.0,26.6,.12),(1.75,5.8,22.7,.62),(2.4,5.8,22.7,.62)])]+NC,path=[(0.,((-2.6,4,2.3),(3.6,24,1.2),40,0)),(1.,((-.4,9,1.6),(5,24,1.0),40,0)),(2.4,((2.0,14.0,1.2),(5.6,24,.9),40,0))],shake=[(.62,.05),(1.8,.06)],hand=.02)
SH[-1]['t']=0
S('a01~ta femme','nyc_n',None,A=[MI(10.9,-1.0,.15,mv=[(0.,10.4,-1.0),(4.,6.6,-1.0)],**PH)],path=[(0.,((10.0,-3.3,.36),(10.2,-1,.40),34,0)),(4.,((6.2,-3.3,.36),(6.4,-1,.40),34,0))],lin=1,focus=2.3)
S('a01~Et tu es','nyc_n',None,A=[MI(8.4,-.8,.15,back=1,front=.75,keepd=1,mv=[(0.,7.3,-.8),(4.,4.3,-.8)],**PH)],path=[(0.,((10.5,-1.6,1.75),(6.7,-.6,1.42),36,0)),(4.,((7.4,-1.4,1.7),(3.7,-.6,1.38),36,0))],lin=1,cars=NC)
S('a01~à savoir','nyc_n',K(6.6,0,6.4,2.0,-12,40,1.15),K(5.6,0,5.2,1.7,-10,40,1.1),A=[MI(6.4,-.6,mv=[(0.,6.6,-.6),(3.,4.6,-.6)],**PH)],cars=[RED(17,5.5,.3)]+NC)
def track(x0,x1,d,dist=2.6,h=1.55,tz=1.4,y=-.6,dx=0):return dict(path=[(0.,K(x0+dx,y,dist,h,-6,36,tz)),(d,K(x1+dx,y,dist,h,-6,36,tz))],lin=1)
S('a02+-.05','nyc_n',None,A=[MI(6,mv=[(0.,5.8,-.6),(5.,3.2,-.6)],**PH)],cars=[RED(24,5.5,.3)]+NC,**track(5.7,3.1,5.,2.3))
S('a02~Non, je','nyc_n',K(3.9,3,7.6,1.35,-4,40,1.3),K(3.9,3,6.8,1.3,-4,40,1.25),A=[MI(4.4,mv=[(0.,4.5,-.6),(3.,3.3,-.6)],**PH)],cars=[RED(24,5.5,.3,to=[(1.6,4.2,19,.05)])]+NC)
S('a03+-.12','nyc_n',K(9.2,-1,3.6,1.45,8,38,1.3),K(7.7,-1,2.6,1.5,4,38,1.45),A=[YS(10.6,-1.0,.15,d=-1,mood='scared',mv=[(0.,10.6,-1.0,'run'),(2.8,6.0,-1.0,'run')],props={'F':'box'},ps=1.0)],shake=[(0.,.03)],hand=.03)
S('a03~La voiture','nyc_n',CU(6.9,-1.0,dist=1.75),A=[YS(7.2,-1.0,d=-1,mood='scared',pose='shout',mv=[(0.,7.5,-1,'run'),(1.6,6.6,-1,'run')])],push=.14,hand=.03)
S('a04+-.08','nyc_n',CU(3.6,-.6,dist=1.7,dx=-.1),A=[MI(3.6,mood='closed',keys=[(1.0,dict(mood='sad')),('a04$',dict(mood='wow',T=.9,d=1))],**PH)],ov=lights(.2,T('a04$')-T('a04')+.35),cars=[RED(14,3.6,0,to=[('a04$+.3',3.4,3.5,0)])],push=.12)
FL=lambda n,x,y,t0,z0,x1,s=1.4,**k:sp(pr(n,s,lambda t:max(0,(t0+.5-t))*520),0,0,0,r=(40,60,40,40),mv=[(t0-.02,x,y,z0),(t0+.5,x1,y,.12),(t0+.72,x1-.14,y,.10)],arc=.35)
def scarf(c,t):p=Pen(c,1);w=[(-26+i*9,6*sin(t*7+i)) for i in range(7)];c.drawPath(path(w,False,1),P_(KK[2:],13));c.drawPath(path(w,False,1),P_('1f8f8c',10))
S('a04$+.34','nyc_n',K(-.6,.2,4.0,.75,4,40,.55),K(-.6,.2,3.4,.6,4,40,.45),A=[],spr=[FL('phoneb',2.2,-.4,.28,1.5,-.9,1.6),FL('bag',2.4,.2,.12,1.7,-.1,1.5),sp(scarf,0,0,0,r=(50,40,50,40),mv=[(.1,1.6,.1,2.2),(1.3,-1.5,-.2,.18)])],fx=dict(flash=lambda t,u:max(0,.95-t*4)),shake=[(0.,.12),(.78,.02)],cars=NC,hand=.012)
S('a05+-.25','nyc_n',K(4.6,-.9,3.6,1.3,0,38,1.05),K(4.6,-.9,2.8,1.15,0,38,.95),A=[YS(4.6,-.9,d=-1,mood='scared',pose='shout',keys=[(.35,dict(pose='collapse',mood='cry'))])],cars=NC,hand=.014)
S('a05~Je te l#2','nyc_n',K(4.5,-.9,1.7,1.2,4,36,1.18),A=[YS(4.6,-.9,d=-1,pose='collapse',mood='cry')],push=.12,hand=.016)
S('a06+-.06','nyc_n',CU(0,0),A=[],ov=phone_ins('Papa',1),dry=1)
S('a06~Toi','nyc_n',K(4.5,-.9,1.9,1.2,-6,36,1.12),A=[YS(4.6,-.9,d=-1,pose='calck',mood='cry',keys=[(.9,dict(mood='calc'))])],push=.12)
S('a07+-.15','nyc_n',CU(0,0),A=[],ov=calc_ins('60 × 2'),dry=1)
S('a07~deux','nyc_n',K(4.55,-.9,1.35,1.18,0,34,1.22),A=[YS(4.6,-.9,d=-1,pose='calck',mood='calc',calc=('60 × 2',0.),eqd=0)],push=.2)
RW('a07$+.12','a02+.3','a07$','- 2 min')
S('a08+-.1','nyc_n',None,A=[MI(5.2,mv=[(0.,5.4,-.6),(5.,3.0,-.6)],**PH)],cars=[RED(24,5.5,.3)]+NC,**track(5.3,2.9,5.,2.3))
S('a08@.72','nyc_n',K(4.6,2,7.4,1.3,-2,40,1.3),A=[MI(4.1,mood='wow',pose='headgrab',props={},mv=[(0.,4.3,-.6),(.4,4.1,-.6),(.75,6.7,-.7,'run')],keepd=1,keys=[(0.,dict(mood='sad')),(.4,dict(mood='wow'))]),YS(8,-.8,d=-1,mood='scared',pose='grab',mv=[(0.,8.6,-.8,'run'),(.4,4.9,-.8,'run'),(.75,7.4,-.8,'run')],keepd=1)],cars=[RED(26,3.6,0,to=[(.62,3.4,6,0),(1.0,3.2,-16,0)])]+NC,shake=[(.72,.10)],hand=.02)
HUG=lambda **k:[MI(7.35,-1.02,.15,d=1,pose='hugged',mood=k.get('m','wow'),keys=k.get('mk',())),YS(7.85,-1.06,.15,d=-1,pose='hug',mood=k.get('y','cry'),keys=k.get('yk',()))]
S('a09+-.2','nyc_n',K(7.6,-1,3.4,1.5,8,36,1.4,0,.15),K(7.6,-1,2.4,1.55,3,36,1.5,0,.15),A=HUG(),cars=NC)
S('a09~aller','nyc_n',CU(7.8,-1,z=.15,dist=1.6,dx=.1),A=HUG(),push=.08)
HT=lambda **k:[MI(7.1,-1.0,.15,d=1,mood=k.get('m','wow'),pose=k.get('mp','idle'),T=.7),YS(8.1,-1.0,.15,d=-1,mood=k.get('y','worried'),pose=k.get('yp','idle'),T=.7,keys=k.get('yk',()),sweat=k.get('sw'))]
S('a10+-.08','nyc_n',CU(7.15,-1,z=.15,dist=1.8),A=HT(mp='talk2'),push=.1)
S('a11+-.08','nyc_n',CU(8.0,-1,z=.15,dist=1.8),A=HT(yp='shrug',sw=1,yk=[('a11~Dans',dict(pose='idle',mood='wow'))]),push=.1)
S('a12+-.05','nyc_n',MS(7.6,-1,z=.15,dist=3.0),A=HT(yp='shrug',y='happy',m='dry',mp='hips'))
S('a12~Tu peux','nyc_n',K(6,2,9,3.0,-6,40,1.6),K(4,4,13,6.2,-2,42,2.4),A=HT(y='happy',m='dry',mp='hips'),cars=NC,hand=.008)
S('a12~Et pers','nyc_n',CU(8.0,-1,z=.15,dist=2.1,h=1.4),A=HT(yp='behind',y='worried',m='dry'),push=.12)
VIC=lambda x=-8.4,y=-.6,z=.15,**k:a('victor',x,y,z,**{**dict(mood='cold',pose='news',props={'F':'news'},d=1),**k})
S('a13+-.05','nyc_n',CU(8.0,-1,z=.15,dist=1.7),A=HT(y='worried',yk=[(.4,dict(mood='wow',T=.05,d=-1))]),push=.14)
S('a13~quelqu','nyc_n',K(-7,-.6,7.5,1.3,24,40,1.5),K(-8.2,-.6,3.6,1.5,12,38,1.5,0,.15),A=[VIC(pose='pockets',props={})],cars=[RED(-3.5,-4.2,.3)])
S('a13~Et il','nyc_n',CU(-8.4,-.6,z=.15,dist=1.55,h=1.62),A=[VIC(pose='pockets',props={},keys=[(.15,dict(mood='coldsmile'))])],push=.16)
S('a14+-.12','nyc_n',None,A=[],cars=[RED(20,-3.6,0,to=[(5.,-3.6,-30)]),car('taxi',3.6,-6,pi,to=[(6.,3.6,60)])],path=[(0.,((0,6,3.4),(0,60,9),42,0)),('a14$',((0,34,17),(0,70,20.5),38,0)),('a14$+1.',((0,37,19),(0,70,21),38,0))],ov=lambda c,t:title(c,t,.15,T('a14~Pour')-T('a14')+1.3),dof=.4)
# ================= 2 YARD SALE
OLD_=lambda **k:a('old',.5,3.5,.15,**{**dict(d=-1,mood='happy',T=.6),**k});YB=lambda **k:a('you',-1.0,1.8,.15,**{**dict(T=.7),**k});MB=lambda **k:a('mia',-3.75,1.8,.15,**{**dict(pose='offer',mood='angry',props={'F':'lamp'},T=.8),**k});X4=lambda **k:a('x4',-2.2,3.35,.15,**{**dict(pose='cross',mood='dry',d=-1,T=.8),**k})
S('b01+-.45','brook',K(-1,3,12,3.2,-8,38,2.4),K(-1,3,8.0,2.0,-2,38,1.6),A=[MB(pose='talk2',props={}),X4(),YB(x=-1.2) if 0 else a('you',-1.2,1.7,.15,mood='dry'),OLD_(),a('x3',4.0,2.3,.15,mv=[(0.,8,1.5),(5.,4.4,2.3)])],fx=dict(fade=lambda t,u:1-cl(t/.3)))
S('b01~Mia','brook',MS(-3.0,2.2,z=.15,dist=3.4),A=[MB(),X4()],push=.1)
S('b01~La lampe','brook',CU(-3.0,1.8,z=.15,dist=1.5,h=1.35),A=[MB(mood='focus'),X4(mood='smug')],push=.1)
S('b02+-.06','brook',CU(-3.6,1.8,z=.15,dist=1.9,yaw=10,dx=.2),A=[MB(pose='talk2',props={},T=.6),X4(pose='shrug',mood='closed')])
S('b03+-.05','brook',K(-.4,2.2,5.2,1.6,10,36,1.3),K(-.2,2.4,4.2,1.5,4,36,1.3),A=[a('you',.0,1.7,.15,mood='worried',T=.6,mv=[(0.,-2.6,1.5),('b03@.95',-1.0,1.8)]),OLD_(mood='closed'),MB(pose='talk2',props={})])
S('b04+-.08','brook',MS(-.2,2.4,z=.15,dist=2.8),A=[YB(pose='offer',props={'F':'watch'},mood='happy'),OLD_(mood='closed')])
S('b05+-.05','brook',CU(.5,3.5,z=.15,dist=1.9,yaw=6,dx=-.1),A=[OLD_(mood='closed',keys=[('b05@.3',dict(mood='smug'))]),YB()],push=.12)
def engraved(c,t):
    dimbg(c,130);u=sm(t/.25);p=Pen(c,1);c.save();c.translate(960,540+(1-u)*600);c.rotate(-6+2*sin(t));p.fill(path([(-110,-520),(110,-520),(120,-190),(120,190),(110,520),(-110,520),(-120,190),(-120,-190)]),'7a4630',9,'53301f',(9,-7));p.oval(0,0,330,330,'d9a441',10);p.oval(10,-12,304,302,'f2c65c');p.oval(0,0,266,266,'e4b34e',3)
    for i,(s,t0) in enumerate((('Compte en',T('b06~Compte')),('secondes.',T('b06~secondes')),('À voix basse.',T('b06~À voix')))):
        k=cl((T('b06')-.05+t-t0)/.35) if 0 else cl((t+T('b06~Au dos')-t0)/.35);F=font('Kalam-Bold',80);w=F.measureText(s);c.drawString(s,-w/2+3,-62+i*92+3,F,P_('%02xfff0b8'%int(200*k)));c.drawString(s,-w/2,-62+i*92,F,P_('%02x5a3512'%int(255*k)))
    [p.oval(296*cos(i*pi/3),296*sin(i*pi/3),13,13,'a8742c',3) for i in range(6)];c.restore()
S('b06+-.05','brook',MS(-.2,2.4,z=.15,dist=2.6),A=[YB(pose='offer',props={'F':'money'},mood='happy'),OLD_(pose='offer')])
S('b06~Au dos','brook',CU(0,2.4,z=.15),A=[OLD_()],ov=engraved)
S('b06~Tu te','brook',CU(-1.0,1.8,z=.15,dx=.15),A=[YB(pose='watch',mood='dry'),OLD_(mood='smug')])
S('b07+-.08','brook',CU(.5,3.5,z=.15,dist=1.8,dx=-.05),A=[OLD_(mood='worried',pose='grab',T=.8)],push=.14)
S('b07~Pas','brook',MS(-2.0,2.2,z=.15,dist=4.0),A=[YB(mood='dry'),OLD_(mood='worried',T=.9),MB(pose='talk2',props={})])
S('b08+-.06','brook',CU(-1.0,1.8,z=.15,dx=.1,dist=1.9),A=[YB(mood='smug',pose='shrug')])
S('b09+-.06','brook',CU(.5,3.5,z=.15,dist=1.65,dx=-.05),A=[OLD_(mood='sad',T=.4)],push=.15)
S('b10+-.05','brook',K(-2.5,1.5,7,1.8,-10,38,1.4),A=[a('you',-4,1.4,.15,mood='happy',mv=[(0.,-3.0,1.4),(3.,-7.5,1.4)]),a('mia',-3,1.5,.15,mood='closed',props={'F':'lamp'},fixF=1,mv=[(0.,-2.0,1.5),(3.,-6.4,1.5)]),OLD_(mood='sad')])
S('b10~À dix','brook',K(1.2,2.2,2.6,.42,0,36,.36),A=[a('victor',2.6,1.9,.15,d=-1,mv=[(0.,3.1,1.9),(1.2,1.0,2.0)])],hand=.02)
S('b10~un homme','brook',K(1.0,2.2,3.6,.9,-14,38,1.6),K(1.0,2.2,3.0,.9,-10,38,1.7),A=[a('victor',1.75,2.0,.15,d=-1,mood='cold',pose='pockets',T=.7),OLD_(d=1,mood='wow')])
S('b11+-.05','brook',CU(1.75,2.0,z=.15,dist=1.6,h=1.62),A=[a('victor',1.75,2.0,.15,d=-1,mood='cold',pose='pockets',T=.7)],push=.12)
S('b12+-.05','brook',CU(.5,3.5,z=.15,dist=1.8),A=[OLD_(mood='sad',d=1,T=.6)],push=.08)
S('b13+-.05','brook',CU(1.75,2.0,z=.15,dist=1.45,h=1.62),A=[a('victor',1.75,2.0,.15,d=-1,mood='cold',pose='pockets',T=.5,keys=[('b13@.5',dict(mood='rage'))])],push=.1)
S('b13~Et il','brook',K(-2,2,8.6,2.4,14,40,1.6),A=[a('victor',1.75,2.0,.15,d=-1,mood='cold',pose='pockets'),OLD_(d=1,mood='sad'),a('you',-7.6,1.4,.15,mood='happy',mv=[(0.,-6.2,1.4),(3.,-9.5,1.4)]),a('mia',-6.6,1.5,.15,mv=[(0.,-5.2,1.5),(3.,-8.5,1.5)])],fx=dict(fade=lambda t,u:cl((u-.8)*5)))
# ================= 3 COUCH
COU=lambda **k:[a('you',-.5,2.35,mood=k.get('y','happy'),sit=1,pose=k.get('yp','table'),T=.4,keys=k.get('yk',()),**k.get('ya',{})),a('mia',.52,2.35,d=-1,sit=1,mood=k.get('m','happy'),pose=k.get('mp','table'),T=.4,keys=k.get('mk',()))]
BW=lambda f:sp(bowl(f),0,1.05,.42,(30,50,30,10))
def popfly(t0,t1):
    def f(c,t):
        r=random.Random(9);p=Pen(c)
        for i in range(26):u=cl((t-t0-r.random()*.3)/(t1-t0));x=r.uniform(-90,90)*(1-u);y=-20-r.uniform(20,120)*sin(u*pi)-(1-u)*r.uniform(-40,10);u<1 and p.oval(x,y,4.4,4,'fff3c9',.9)
    return f
S('c01+-.4','apt',K(0,2,5.6,1.7,8,36,1.15),K(0,2,4.2,1.35,2,36,1.1),A=COU(),spr=[BW(.8)],fx=dict(fade=lambda t,u:1-cl(t/.3)))
S('c01~Et Mia','apt',CU(.52,2.35,sit=1,dist=2.0,dx=-.1),A=COU(m='focus',mp='think'),spr=[BW(.8)])
S('c02+-.05','apt',CU(.52,2.35,sit=1,dist=2.1,dx=-.05),A=COU(m='happy',mp='pointup'),spr=[BW(.8)],push=.08)
S('c02~Ça fait','apt',K(0,2,3.6,1.3,-4,36,1.1),A=COU(m='smug',mp='chin',y='worried'),spr=[BW(.8)])
S('c03+-.06','apt',CU(-.45,2.35,sit=1,dist=1.8,dx=.1),A=COU(y='focus',yp='think',yk=[('c03~euh',dict(mood='wow',pose='calcsit'))],ya=dict(calc=('60 × 5','c03~euh'))),spr=[BW(.8)],push=.12)
RW('c03$+.1','c01+1.','c03$','- 5 min')
S('c04+-.05','apt',K(0,1.4,3.0,1.1,0,38,.85),K(0,1.4,2.2,1.0,0,38,.75),A=COU(y='wow',m='happy'),spr=[BW(lambda t:cl(t/1.4)),sp(popfly(0.,1.3),0,1.05,.7,r=(110,150,110,30))])
S('c04~Et ta','apt',CU(-.45,2.35,sit=1,dist=1.9,dx=.2),A=COU(y='wow',m='happy',mp='pointup'),spr=[BW(1)],push=.1)
S('c05+-.05','apt',CU(.52,2.35,sit=1,dist=2.1,dx=-.05),A=COU(m='happy',mp='pointup'),spr=[BW(1)],push=.08)
S('c06+-.06','apt',CU(-.45,2.35,sit=1,dist=1.7,dx=.1),A=COU(y='wow',yp='shrug'),spr=[BW(1)],push=.12)
S('c07+-.05','apt',CU(.52,2.35,sit=1,dist=1.9,dx=-.1),A=COU(y='worried',m='wow'),spr=[BW(1)])
def report(c,t):
    c.drawRect(sk.Rect.MakeWH(1920,1080),P_('b98a5a'));p=Pen(c,1);c.save();c.translate(960,540);c.rotate(-4+t);c.scale(1+.03*t,1+.03*t);p.rr(-420,-470,840,940,10,'fbf6ea',8);[c.drawLine(-360,-250+i*92,360,-250+i*92,P_('a8c4e0',3)) for i in range(8)];tag(c,'BULLETIN',0,-340,82,'2a1744');tag(c,'Mathématiques',-350,-40,62,'2a1744','Kalam-Bold',0)
    k=cl((t-.35)/.15);c.save();c.translate(190,-60);c.scale(2.2-1.2*k,2.2-1.2*k);c.rotate(-8);k>0 and (tag(c,'4/20',0,20,120,'e0343f','Kalam-Bold'),c.drawOval(sk.Rect.MakeLTRB(-150,-100,150,60),P_('e0343f',8)));c.restore();tag(c,'« Présent. C\'est déjà ça. »',0,190,54,'3a5aa8','Kalam-Bold') if t>1.0 else 0;c.restore()
S('c08+-.05','apt',CU(0,2),A=[],ov=report)
S('c08~De tous','apt',CU(-.5,2.35,sit=1,dist=1.7),A=COU(y='smug',yp='watch'),push=.16,fx=dict(fade=lambda t,u:cl((u-.88)*9)))
# ================= 4 RULES (walk to work)
WK=lambda y0,y1,t0,t1,**k:[a('you',9.0,y0,.15,mood=k.get('y','happy'),mv=[(t0,8.7,y0),(t1,8.7,y1)],keepd=1,d=1,front=.5,keys=k.get('yk',()),T=.6,fixF=k.get('fix')),a('mia',9.9,y0+.1,.15,mood=k.get('m','happy'),mv=[(t0,9.7,y0+.1),(t1,9.7,y1+.1)],keepd=1,d=-1,front=.5,T=.6,keys=k.get('mk',()))]
REDP=car('red',6.0,12,.5)
DAY=dict(cars=[REDP,car('blue',4.0,-14,pi,to=[(9.,4.0,50)])],dyn=CLK(lambda t:sod(8,51,0)+t))
def fol(y0,y1,t1,dist=4.2,yaw=0,h=1.55,off=0):return dict(path=[(0.,K(9.25+off,y0,dist,h,yaw,36,1.3,0,.15)),(t1,K(9.25+off,y1,dist,h,yaw,36,1.3,0,.15))],lin=1)
S('d01+-.4','nyc',None,A=WK(1.2,-4.5,0.,7.,y='smug')+[a('victor',10.4,9.5,.15,pose='news',props={'F':'news'},mood='cold',d=-1)],**fol(1.2,-4.5,7.,4.4),**DAY)
S('d01~Discr','nyc',K(9.4,-1,3.0,1.4,4,36,1.45,0,.15),A=[a('you',8.7,-1,.15,pose='behind',mood='smug',T=.8),a('mia',10.0,-.8,.15,mood='happy',T=.9)],push=.12,**DAY)
S('d02+-.08','nyc',CU(8.8,-1,z=.15,dist=1.7),A=[a('you',8.8,-1,.15,pose='calc',mood='calc',calc=('60 × 3',0.)),a('mia',10.1,.4,.15,back=1)],push=.12,**DAY)
RW('d02$+.08','d01','d02$','- 3 min')
S('d03+-.05','nyc',None,A=WK(1.2,-3.8,0.,6.,y='smug'),**fol(1.2,-3.8,6.,3.4,8),**DAY)
def board(rows,title_=None):
    """green chalk board, rows = [(text, appear time, colour)]"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(1920,1080),P_('8a5a34'));c.drawRect(sk.Rect.MakeLTRB(50,50,1870,1030),P_('23503f'));c.drawRect(sk.Rect.MakeLTRB(50,50,1870,1030),P_('2a1744',8));r=random.Random(2);[c.drawOval(sk.Rect.MakeXYWH(r.random()*1700,r.random()*900,400,120),P_('0cffffff')) for _ in range(9)]
        y=540-(len(rows)-1)*115+60
        for s,t0,co in rows:
            k=cl((t-t0)/.3);F=font('Kalam-Bold',150);w=F.measureText(s);k>0 and (c.save(),c.clipRect(sk.Rect.MakeXYWH(960-w/2-20,y-170,(w+40)*k,240)),c.drawString(s,960-w/2,y,F,P_(co)),c.restore());y+=230
    return f
tb=T('d03~La montre')-.05
S(tb,'nyc',CU(9,0),A=[],ov=board([('180',.05,'f3efe4'),('60 × 3',T('d03~calcul')-tb-.1,'ffe28a')]) if 0 else (lambda c,t:(board([('3 min  =  60 × 3',T('d03~secondes')-tb,'ffe28a'),('180',T('d03~résultat')-tb,'f3efe4')])(c,t),[c.drawLine(790,560+h*50,1130,680-h*50+40,P_('ff7a6a',18)) for h in(0,1)] if t>T('d03~marche')-tb else 0)))
S('d03~Elle a d','nyc',CU(9,0,z=.15,dist=2.0),A=[a('you',9,0,.15,pose='watch',mood='dry')],push=.1,**DAY)
S('d04+-.05','nyc',MS(9,0,z=.15,dist=2.8),A=[a('you',9,0,.15,mood='worried',pose='calc')],**DAY)
S('d04~Tes yeux','nyc',K(9,0,.95,1.72,0,34,1.72,0,.0),A=[a('you',9,0,.15,pose='calc',mood='calc',glow=1,half=.8,calc=('',.1),eqd=0)],push=.1,**DAY)
S('d04~Tes poils','nyc',CU(9,0,z=.15,dist=1.6),A=[a('you',9,0,.15,pose='headgrab',mood='wow',calc=('',0.),eqd=0)],**DAY)
S('d04~C\'est','nyc',CU(9,0,z=.15,dist=2.0),A=[a('you',9,0,.15,pose='face',mood='pain',lean=8,keys=[('d04~Mais',dict(lean=-12,mood='wow'))])],**DAY)
TWO=lambda **k:[a('you',8.75,-1,.15,pose=k.get('yp','idle'),mood=k.get('y','happy'),T=.7,keys=k.get('yk',()),props=k.get('p',{}),sweat=k.get('sw')),a('mia',9.95,-.9,.15,d=-1,pose=k.get('mp','idle'),mood=k.get('m','happy'),T=.7,keys=k.get('mk',()))]
S('d05+-.06','nyc',CU(9.85,-.9,z=.15,dist=1.9,dx=-.1),A=TWO(m='worried',y='worried'),**DAY)
S('d06+-.06','nyc',MS(9.3,-1,z=.15,dist=2.6),A=TWO(y='worried',yp='shrug',m='dry',sw=1),push=.1,**DAY)
BG=[a('you',9.1,0,.15,pose='cup',mood='happy',props={'F':'bagel'},T=.5,keys=[('d07@.55',dict(pose='stop',mood='wow',props={})),('d08',dict(pose='shout',mood='angry'))])]
PG=[sp(pig(0,1,-1),10,0,2,r=(70,90,70,40),mv=[('d07@.2',12.2,.0,3.2),('d07@.55',9.62,0,1.32)],show=('d07@.2','d07@.55')),sp(pig(1,1,1),10,0,2,r=(70,90,70,40),mv=[('d07@.55',9.62,0,1.32),('d07$+1.4',12.8,.6,3.3)],show=('d07@.55','d08$+.3'))]
S('d07+-.05','nyc',MS(9.5,0,z=.15,dist=3.0),A=BG,spr=PG,shake=[('d07@.55',.03)],**DAY)
S('d08+-.06','nyc',CU(9.1,0,z=.15,dist=1.8),A=BG,spr=PG,push=.1,**DAY)
S('d08b+-.06','nyc',CU(9.1,0,z=.15,dist=1.6),A=[a('you',9.1,0,.15,pose='calc',mood='calc',calc=('5 + 5',0.))],push=.14,**DAY)
RW('d08b$+.08','d07@.15','d08$','- 10 s')
S('d09+-.05','nyc',MS(9.5,0,z=.15,dist=2.9),A=[a('you',9.0,0,.15,pose='offer',mood='wow',T=.8,keys=[('d09~rend',dict(pose='cup',mood='happy',props={'F':'bagel'}))])],spr=[sp(pig(1,1,1),10,0,2,r=(70,90,70,40),mv=[(0.,12.2,.2,3),('d09~rend',9.75,0,1.35)],show=(0.,'d09~rend')),sp(pig(0,1,1,hat=1),10,0,2,r=(70,90,70,40),mv=[('d09~rend',9.75,0,1.35),('d09$+.8',12.4,.4,3)],show=('d09~rend','d09$+.5'))],**DAY)
S('d10+-.05','nyc',CU(9,0,z=.15,dist=2.2),A=[a('you',9,0,.15,pose='pointup',mood='smug')],**DAY)
def shake_w(c,t):dimbg(c,130);watch_big(c,1010+14*sin(t*70)*max(0,1-t/.7),560,260,True,None,1,t,1,'MAX 5 MIN')
S('d10~Un.','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch',mood='worried')],ov=shake_w,**DAY)
S('d10~Deux.','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch',mood='focus')],ov=watch_ov(True,120,96,2.6,120),**DAY)
def redgreen(c,t):
    dimbg(c,150);q=T('d10~Vert')-T('d10~Rouge')
    watch_big(c,600,540,200,True,121,.4,t,0);tag(c,'ATTENDS',600,980,72,'ff6a5a')
    if t>q:c.save();pop(c,t,q,1320,540);c.translate(-1320,-540);watch_big(c,1320,540,200,False,None,1,t,0);c.restore();tag(c,'VAS-Y',1320,980,72,'5fe08a')
S('d10~Rouge','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch')],ov=redgreen,**DAY)
S('d11+-.06','nyc',CU(9.9,-.9,z=.15,dist=1.8,dx=-.1),A=TWO(m='worried',mp='chin'),push=.1,**DAY)
S('d12+-.05','nyc',CU(8.8,-1,z=.15,dist=1.9,dx=.05),A=TWO(y='worried'),push=.12,**DAY)
S('d12~Tu ouvres','nyc',CU(8.8,-1,z=.15,dist=1.45),A=[a('you',8.75,-1,.15,mood='worried',T=.7,mouth=.35)],push=.1,**DAY)
S('d13+-.05','nyc',MS(9.3,-1,z=.15,dist=2.6),A=TWO(y='happy',yp='behind',m='dry'),**DAY)
S('d14+-.05','nyc',None,A=[],path=[(0.,((0,41,22.4),(0,70,21.6),36,0)),(4.,((0,46,22.6),(0,70,21.6),36,0))],**DAY)
S('d14~Note','nyc',CU(8.8,-1,z=.15,dist=1.8),A=TWO(y='dry',yp='behind'),push=.1,**DAY)
S('d15+-.06','nyc',CU(9.9,-.9,z=.15,dist=1.8,dx=-.05),A=TWO(m='happy',mk=[('d15~Rien',dict(mood='worried',pose='heart'))]),push=.12,**DAY)
S('d16+-.05','nyc',K(9.3,-.6,3.2,1.5,0,36,1.4,0,.15),K(9.3,-.6,4.6,1.6,0,36,1.4,0,.15),A=[a('you',8.75,-.6,.15,mood='happy',pose='watch',d=-1,T=.6),a('mia',9.95,-.6,.15,mood='sad',pose='belly',d=1,T=.5)],**DAY)
# ================= 5 SUBWAY
def tunnel(c,w,h,t):
    c.clear(C('141022'));o=(t*900)%400
    for i in range(-1,6):x=i*400-o;R(c,x,h*.3,130,8,'5a5470');R(c,x+40,h*.55,60,14,'ffcf7a',4);R(c,x+220,0,24,h,'241d38')
TUN=dict(dyn={'tunnel':(tunnel,(1500,200),.9)},hand=.022)
SB=lambda **k:[a('you',k.get('yx',-.28),1.42,mood=k.get('y','dry'),pose=k.get('yp','table'),sit=1,T=k.get('yt',.4),keys=k.get('yk',()),props=k.get('ypr',{}))]
CROWD=[a('x5',-1.4,1.42,sit=1,mood='dry',pose='phone',props={'F':'phoneb'}),a('x6',1.95,1.42,sit=1,d=-1,mood='closed',pose='table')]
VS=a('victor',3.35,.9,pose='news',props={'F':'news'},mood='cold',d=-1,T=.5,still=1)
S('s01+-.4','subway',K(.4,1.2,3.9,1.5,0,38,1.15),A=[a('you',0,1.0,mv=[(0.,-2.6,.7),(1.0,-.25,1.0)],mood='happy',keys=[(1.1,dict(mood='smug'))]),a('dogman',2.6,.9,d=-1,mv=[(.3,3.6,.7),(1.4,.6,1.0)],mood='focus')]+CROWD,spr=[sp(dogs(1,4,-1),3,.75,0,mv=[(.3,4.2,.6,0),(1.4,1.2,.75,0)])],**TUN)
S('s01~Un mons','subway',K(.1,1.2,3.4,1.5,0,38,1.22),A=[a('dogman',-.28,1.42,sit=1,mood='smug',pose='cross'),a('you',-1.1,.8,mood='wow',pose='shrug',T=.7)]+CROWD[1:],spr=[sp(dogs(0),.5,1.0,0)],**TUN)
S('s01~Petit','subway',CU(-1.0,.8,dist=1.7),A=[a('you',-1.0,.8,mood='calc',pose='calc',calc=('5 + 5',0.))],**TUN)
RW('s01~Il reste','s01','s01~Petit','- 10 s')
S('s01~Il reste+.45','subway',K(.1,1.2,3.4,1.5,0,38,1.22),A=SB(y='smug',yp='cross')+[a('dogman',1.0,.7,d=-1,mood='angry',pose='hips')]+CROWD[:1],spr=[sp(dogs(0,4,-1),1.8,.5,0)],**TUN)
S('s02+-.06','subway',CU(1.0,.7,dist=1.8,dx=-.1),A=[a('dogman',1.0,.7,d=-1,mood='angry')]+SB(y='closed'),push=.08,**TUN)
S('s03+-.05','subway',K(1.35,.6,2.2,.55,0,36,.40),K(1.35,.6,1.6,.42,8,36,.28),A=[a('dogman',2.3,1.42,sit=1,d=-1,mood='happy')],spr=[sp(dogs(1,4,-1,1.7),1.3,.55,0,r=(110,90,110,20))],focus=1.7,**TUN)
PP=dict(y='focus',yp='phone',ypr={'F':'phone'},yt=.2)
S('s04+-.05','subway',CU(.62,1.42,sit=1,dist=1.9,dx=-.05),A=SB(**PP)+[a('mia',.62,1.42,sit=1,d=1,mood='love',pose='heart',T=.6)],push=.12,**TUN)
S('s05+-.05','subway',CU(.62,1.42,sit=1,dist=1.6),A=[a('mia',.62,1.42,sit=1,d=1,mood='love',pose='heart',T=.6,tears=1)],push=.1,**TUN)
def game(c,t):
    dimbg(c,140);p=Pen(c,1);c.save();c.translate(960,590);c.rotate(-6);p.rr(-210,-420,420,800,44,'2a2438',9);p.rr(-184,-380,368,700,20,'22345f');[p.rr(-184+((i*97)%320),-380+((t*260+i*140)%640),46,60,10,['e0343f','f4b52c','35b86b','8fd6ff'][i%4]) for i in range(8)];x=110*sin(t*3);p.rr(x-50,230,100,34,14,'ffd23f',4);tag(c,str(98210+int(t*430)),0,-310,62,'ffffff');c.restore();c.save();c.translate(790,1010);c.scale(9,9);rig.hand(p,0,0,-1.25,'point','fdf3ea',1,1,1);c.restore()
S('s05~Toi','subway',CU(-.28,1.42,sit=1),A=SB(),ov=game,**TUN)
S('s06+-.08','subway',CU(-.1,1.42,sit=1,dist=2.0,dx=.1),A=SB(**PP)+[a('mia',.62,1.42,sit=1,d=-1,mood='happy',pose='point',keys=[('s06$',dict(mood='sad'))])],**TUN)
S('s07+-.1','subway',K(.2,1.4,2.6,1.2,0,36,1.12),K(.2,1.4,4.2,1.4,0,36,1.2),A=SB(**PP)+[a('mia',.62,1.42,sit=1,d=1,mood='sad',pose='belly',T=.8)]+CROWD[:1],**TUN)
S('s08+-.05','subway',K(2.4,1.0,4.4,1.4,-26,38,1.35),K(2.9,1.0,3.0,1.45,-16,38,1.45),A=SB(**PP)+[VS],**TUN)
S('s08~il n','subway',K(3.35,.9,1.7,1.55,-6,36,1.62),A=[a('victor',3.35,.9,pose='news',props={'F':'news'},mood='cold',d=-1,T=.5,hdx=0,keys=[('s08@.85',dict(mood='coldsmile'))])],push=.2,**TUN)
# ================= 6 OFFICE
def lob(**k):return [a('you',k.get('yx',-1.2),2.2,mood=k.get('y','normal'),pose=k.get('yp','idle'),T=.7,mv=k.get('ymv'),keys=k.get('yk',()),**k.get('ya',{})),a('boss',1.0,2.0,d=-1,mood=k.get('b','angry'),pose=k.get('bp','hips'),T=.6,keys=k.get('bk',()))]
S('e01+-.4','lobby',K(0,2,6.6,1.7,0,38,1.5),K(0,2,4.6,1.6,0,38,1.35),A=lob(ymv=[(0.,-2.2,4.2),(2.0,-1.2,2.2)],yk=[(2.0,dict(mood='wow'))]))
S('e02+-.06','lobby',CU(1.0,2.0,dist=1.8,h=1.35),A=lob(bp='watch'),push=.12)
S('e03+-.06','lobby',CU(-1.2,2.2,dist=1.7),A=lob(y='calc',yp='calc',ya=dict(calc=('60 × 5',0.))),push=.12)
RW('e03$+.08','e01','e03$','- 5 min')
S('e04+-.05','lobby',CU(1.0,2.0,dist=1.6,h=1.35),A=lob(bp='watch'),push=.12)
S('e05+-.06','lobby',MS(0,2,dist=3.2),A=lob(y='dry',yp='shrug'))
LI=lambda **k:[a('you',-.75,2.0,mood=k.get('y','happy'),pose=k.get('yp','idle'),T=.7,keys=k.get('yk',()),sweat=k.get('sw')),a('linda',.75,2.0,d=-1,mood=k.get('l','happy'),pose=k.get('lp','belly'),T=.6,mv=k.get('lmv'),keys=k.get('lk',()),props=k.get('p',{}))]
S('e06+-.05','lobby',K(.2,2,4.6,1.6,-6,36,1.35),A=LI(lmv=[(0.,3.4,2.4),(1.8,.75,2.0)]))
S('e07+-.08','lobby',MS(0,2,dist=2.6),A=LI(yp='offer',y='joy',lk=[('e07@.75',dict(mood='dry'))]))
S('e08+-.12','lobby',CU(.75,2,dist=1.8,h=1.4),A=LI(l='dry',lp='cup',p={'F':'burrito'}),push=.14)
S('e08$+.08','lobby',CU(-.75,2,dist=1.6),A=LI(y='wow',sw=1),push=.1)
S('e09+-.05','lobby',CU(-.75,2),A=LI(y='scared',yp='watch'),ov=watch_ov(True,257,250,5,300))
S('e09~Il te','lobby',MS(0,2,dist=4.0),A=LI(y='worried',l='angry',lp='cup',p={'F':'burrito'},sw=1),push=.1)
S('e10+-.06','lobby',MS(0,2,dist=2.6),A=LI(y='worried',yp='point',l='angry',lp='cup',p={'F':'burrito'},sw=1),push=.1)
def scr(kind):
    def f(c,w,h,t):
        if kind=='msg':
            c.clear(C('dfe8f2'));R(c,0,0,w,84,'2f62c4');tag(c,'MIA',90,60,46,'ffffff',al=0);O(c,46,42,26,'ffd23f');R(c,w*.28,104,w*.68,206,'2f7ff0',34);text(c,'Mon patron ressemble à une',w*.62,180,50,'ffffff');text(c,'patate bouillie. Avec une cravate.',w*.62,262,42,'ffffff')
            q=Pen(c);q.oval(w*.14,190,62,78,'e2bd84',4);q.oval(w*.14-18,172,6,9,KK);q.oval(w*.14+18,172,6,9,KK);q.fill(path([(w*.14-12,240),(w*.14+12,240),(w*.14+16,304),(w*.14,324),(w*.14-16,304)]),'c43a34',4);R(c,60,h-56,w-120,42,'ffffff',21)
        if kind=='chart':
            c.clear(C('fdf8ee'));tag(c,'VENTES',70,96,64,'2a1744',al=0);v=[.3,.42,.55,.5,.7,.86];[R(c,130+i*150,h-60-v[i]*380,100,v[i]*380,['1f8a88','2f62c4','ea7a2c','f4b52c','c93a34','3b8a51'][i],8) for i in range(6)];R(c,90,h-60,w-170,8,'2a1744')
    return (f,(1120,404),1.0)
def mee(ys='happy',**k):
    return [a('you',-1.75,7.7,mood=ys,pose=k.get('yp','idle'),T=.5,keys=k.get('yk',()),sweat=k.get('sw'),props=k.get('ypr',{}),**k.get('ya',{})),a('boss',2.75,3.35,d=-1,sit=1,mood=k.get('b','dry'),pose=k.get('bp','table'),T=.7,keys=k.get('bk',())),a('kevin',-2.75,4.6,sit=1,mood=k.get('kv','happy'),pose=k.get('kp','table'),T=.7,keys=k.get('kk',()),props=k.get('kpr',{})),a('x6',2.75,4.65,d=-1,sit=1,mood=k.get('x','normal'),pose='table',T=.8,keys=k.get('xk',())),a('x2',-2.75,5.9,sit=1,mood=k.get('x','normal'),pose='table',T=.8,keys=k.get('xk',())),a('linda',2.75,5.9,d=-1,sit=1,mood=k.get('ln','dry'),pose='table',T=.8,keys=k.get('xk',()))]
D=lambda k:dict(dyn={'screen':scr(k)},hand=.01,**({'dof':.12} if k=='msg' else {}))
S('e11+-.3','office',K(0,5,8.0,2.2,-5,38,1.4),K(0,6,6.6,1.9,0,38,1.5),A=mee('happy',yp='offer'),spr=[sp(laptop,-1.6,6.35,.8)],**D('chart'))
S('e11~Et sur','office',K(0,8,5.0,1.7,0,38,1.95),K(0,8.4,3.8,1.8,0,38,2.05),A=mee('happy',yk=[('e11@.85',dict(mood='wow',pose='headgrab'))]),**D('msg'))
S('e12+-.05','office',K(2.6,3.35,1.9,1.25,-8,36,1.15),A=mee('scared',b='angry'),push=.12,**D('msg'))
S('e12~patate','office',CU(-1.75,7.7,dist=1.8),A=mee('scared',yp='headgrab',sw=1),push=.12,**D('msg'))
S('e12~Avec','office',K(2.6,3.35,1.6,1.25,-6,36,1.15),A=mee('scared',b='angry'),push=.12,**D('msg'))
S('e13+-.05','office',K(0,5,5.8,1.9,0,40,1.45),A=mee('scared',b='angry',x='wow',ln='wow',kv='wow',yp='stop'),**D('msg'))
S('e13~Puis','office',K(2.72,3.35,1.6,1.12,0,36,1.05),K(2.72,3.35,1.0,1.02,0,36,.94),A=mee('scared',b='angry'),focus=1.2,**D('msg'))
S('e14+-.06','office',CU(-2.75,4.6,sit=1,dist=1.9,yaw=6),A=mee('scared',kv='worried',kp='pointup'),**D('msg'))
S('e15+-.06','office',CU(-1.75,7.7,dist=1.7),A=mee('calc',yp='calc',ya=dict(calc=('60 × 1',0.))),push=.12,**D('msg'))
RW('e15$+.08','e11','e15$','- 1 min')
S('e16+-.05','office',CU(2.75,3.35,sit=1,dist=2.0,yaw=-6),A=mee(b='normal',bp='chin'),**D('chart'))
S('e17+-.05','office',CU(-1.75,7.7,dist=1.7),A=mee('worried',sw=1),push=.12,**D('chart'))
S('e18+-.06','office',CU(-2.75,4.6,sit=1,dist=2.0,yaw=8),A=mee('dry',kv='joy',kp='pointup'),push=.08,**D('chart'))
S('e19+-.06','office',CU(-1.75,7.7,dist=1.6),A=mee('calc',yp='calc',ya=dict(calc=('5 + 5',0.))),push=.12,**D('chart'))
RW('e19$+.06','e16','e19$','- 10 s')
S('e20+-.05','office',CU(2.75,3.35,sit=1,dist=2.0,yaw=-6),A=mee(b='normal',bp='chin'),**D('chart'))
S('e21+-.06','office',K(-1.9,7,3.0,1.6,10,36,1.45),A=mee('smug',yp='pointup',kv='wow',kp='pointup'),push=.1,**D('chart'))
S('e22+-.05','office',CU(-2.75,4.6,sit=1,dist=2.0,yaw=4),A=mee('smug',kv='worried',kp='pointup',kk=[('e22~Kevin b',dict(pose='table',mood='sad'))]),**D('chart'))
S('e23+-.06','office',K(0,5.4,5.8,1.9,0,38,1.4),A=mee('joy',yp='up',b='joy',bp='clap',x='joy',ln='happy',kv='sad'),**D('chart'))
S('e24+-.05','office',CU(-2.75,4.6,sit=1,dist=1.7,yaw=2),A=mee('smug',kv='focus',kp='think'),push=.18,**D('chart'))
S('e25+-.05','office',CU(-2.75,4.6,sit=1,dist=2.0),A=mee('smug',kv='angry',kp='table'),push=.08,**D('chart'))
S('e25~Et main','office',K(-2.6,4.6,2.0,1.3,4,36,1.0),A=mee('smug',kv='angry',kp='write',kpr={'N':'notebook'}),push=.2,**D('chart'))
