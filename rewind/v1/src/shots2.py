"""Shots, part 2: greedy / phone call / father / restaurant / 31 seconds / taxi / ending / not forwards"""
from shots1 import *
SF=lambda y0,**k:K(11.2,y0,k.get('dist',5),k.get('h',1.55),-90+k.get('yaw',0),36,k.get('tz',1.35),0,.15)
DAY=dict(DAY,dyn=CLK(lambda t:sod(11,44,0)+t*.2))
# ================= 7 GREEDY : court
HOOP=(8.0,0,3.1)
def shot_ball(t0,t1,hit):return sp(ballspr,0,0,2,mv=[(t0,-.9,.0,2.15),(t1,)+(HOOP if hit else (9.0,-1.1 if hit is None else .9,2.5)),(t1+.7,)+((8.0,0,.12) if hit else (6.6,-1.6,.12))],arc=1.1,show=(0.,t1+.7),r=(20,40,20,40))
CY=lambda **k:a('you',-1.3,0,mood=k.get('y','happy'),pose=k.get('yp','hold'),T=.8,keys=k.get('yk',()),props=k.get('p',{}))
S('f01+-.5','court',K(2.5,0,10.5,3.2,-12,38,1.6),K(1.8,0,8.0,1.8,-6,38,1.6),A=[CY(p={'F':'ball'}),a('player',3.5,2.6,d=-1,pose='cross',mood='dry'),a('x3',5.6,3.2,d=-1,mood='happy')])
S('f01@.6','court',K(-1.2,0,3.0,1.0,-20,36,1.5),A=[CY(p={'F':'ball'},y='focus')],push=.15)
def miss(anchor,hit,yaw=-6):S(anchor,'court',K(2.9,0,9.9,1.4,yaw,39,1.9),A=[CY(yp='shoot',y='focus',yk=[(.75,dict(mood='pain' if not hit else 'joy',pose='headgrab' if not hit else 'up'))]),a('player',3.5,2.6,d=-1,pose='cross',mood='dry')],spr=[shot_ball(.05,.75,hit)])
miss('f02+-.1',False);S('f02@.12','court',None,rew=('f02','f02@.12'),A=[],lab='-0:10');miss('f02@.22',None,6);S('f02@.34','court',None,rew=('f02@.22','f02@.34'),A=[],lab='-0:10')
S('f02@.44','court',K(2.0,0,8.0,1.4,-4,38,2.0),A=[CY(yp='shoot',y='focus',yk=[('f02@.52',dict(mood='wow',pose='stop')),('f02@.75',dict(mood='smug',pose='think'))]),a('player',3.5,2.6,d=-1,pose='cross',mood='wow')],spr=[sp(ballspr,0,0,2,mv=[('f02@.44',-.9,0,2.15),('f02@.52',3.4,-.6,3.1),('f02@.60',2.6,-1,.12)],arc=.5,show=(0.,'f02$+.6')),sp(pig(1,1,-1,2),3.4,-.55,3.0,mv=[('f02@.44',6.2,-.5,3.2),('f02@.52',3.5,-.55,3.0)],show=(0.,'f02@.52')),sp(lambda c,t:(c.rotate(150),rig.pigeon(c,t,0,0,1,2)),3.4,-.55,3.0,mv=[('f02@.52',3.5,-.55,3.0),('f02@.60',3.9,-.9,.25)],show=('f02@.52','f02$+.6'))],shake=[('f02@.52',.03)])
S('f02@.72','court',CU(-1.2,0,dist=2.0),A=[CY(yp='think',y='smug')],push=.12)
S('f02$+.1','court',None,rew=('f02@.44','f02@.62'),A=[],lab='-0:10')
S('f03+-.05','court',K(3.6,0,9.0,1.3,-8,40,2.0),A=[CY(yp='shoot',y='focus',yk=[(.9,dict(pose='up',mood='joy'))]),a('player',3.4,2.4,d=1,pose='cross',mood='dry',keys=[(.95,dict(pose='headgrab',mood='wow'))])],spr=[shot_ball(.1,.95,True)],shake=[(.95,.03)])
S('f03@.55','court',MS(-1.2,0,dist=3.2),A=[CY(yp='shrug',y='smug'),a('x3',-3,1.6,mood='wow',pose='clap')])
S('f04+-.1','court',CU(1.6,1.0,dist=2.2),A=[a('player',1.6,1.0,d=-1,pose='headgrab',mood='wow',keys=[('f04@.5',dict(pose='point'))],T=.5)])
S('f05+-.1','court',MS(-.8,.2,dist=3.0),A=[a('you',-1.3,0,mood='dry',T=.5,mv=[('f05$',-1.3,0),('f05$+1.2',-3.6,0)]),a('player',.3,.7,d=-1,mood='wow',pose='shrug')])
CPS=lambda n=None,**k:[sp(cups(n),0,0,0,mv=[(0.,9.4,-1.2,.15)],r=(90,130,90,20),sh=.7)]
HU=lambda **k:[a('hustler',9.4,-.55,.15,mood=k.get('h','smug'),pose=k.get('hp','table'),T=.3,keys=k.get('hk',())),a('you',8.35,-1.5,.15,mood=k.get('y','focus'),pose=k.get('yp','idle'),T=.8,keys=k.get('yk',()))]
CV=lambda dist=3.3,dx=0,h=1.5,tz=1.2,yaw=0:K(9.1+dx,-1,dist,h,yaw,36,tz,0,.15)
S('f06+-.1','nyc',CV(4.4,yaw=8),CV(3.2),A=HU(),spr=CPS(),**DAY)
S('f07+-.1','nyc',CU(9.4,-.55,z=.15,dist=2.4,dx=-.1),A=HU(hp='offer'),spr=CPS(None),**DAY)
for q,(b,e,n,m) in enumerate((('f08+-.05','f08@.22',0,'worried'),('f08@.36','f08@.58',1,'worried'),('f08@.74','f08$+.2',2,'angry'))):
    S(b,'nyc',CV(2.3,dx=.25,tz=1.05),A=HU(yp='point',y='focus',yk=[(.45,dict(mood=m))],h='smug'),spr=CPS(n),**DAY)
    if q<2:S(e,'nyc',None,rew=(b,e),A=[],lab='-0:10')
S('f09+-.12','nyc',CV(2.9),A=HU(y='smug',yp='cross',h='smug',hk=[('f09@.6',dict(mood='wow'))]),spr=CPS(),**DAY)
S('f10+-.1','nyc',CU(9.4,-.55,z=.15,dist=2.0,dx=-.05),A=HU(h='worried',hp='watch')[:1],spr=CPS(),**DAY)
CHX=lambda **k:[a('master',-12.9,3.1,sit=1,mood=k.get('m','dry'),pose=k.get('mp','table'),T=.7,keys=k.get('mk',())),a('you',-11.1,3.1,sit=1,d=-1,mood=k.get('y','happy'),pose=k.get('yp','table'),T=.7,keys=k.get('yk',()))]
CHS=lambda n=0:[sp(lambda c,t:chess(c,t,n if not callable(n) else n(t)),-12,2.8,0,(80,110,80,10),sh=.7)]
CC=lambda dist=3.6,yaw=0,dx=0,h=1.4,tz=1.05:K(-12+dx,3,dist,h,yaw,36,tz)
S('m01+-.1','court',CC(5.4,10),CC(3.4,2),A=CHX(mk=[('m01@.75',dict(mood='smug',pose='cross'))],yk=[('m01@.8',dict(mood='wow'))]),spr=CHS())
S('m02+-.05','court',CC(3.0,-8),A=CHX(y='worried',m='smug',yp='chin'),spr=CHS(1));S('m02@.12','court',CC(3.0,6),A=CHX(y='worried',m='dry',yp='think'),spr=CHS(2));S('m02@.26','court',None,rew=('m02@.12','m02@.26'),A=[],lab='-5:00');S('m02@.34','court',CC(2.6,-4),A=CHX(y='pain',m='smug',yp='face'),spr=CHS(3))
S('m02@.5','court',CC(3.2,0),A=CHX(y='dry',m='focus',yp='point',mp='chin'),spr=CHS(lambda t:int(t*3)));S('m02@.76','court',CU(-11.1,3.1,sit=1,dist=2.0,dx=-.1),A=CHX(y='closed',yp='cross'),spr=CHS(4))
S('m03+-.1','court',CU(-12.9,3.1,sit=1,dist=2.0,dx=.1),A=CHX(m='wow',mp='headgrab',y='dry'),spr=CHS(4));S('m04+-.1','court',CU(-11.1,3.1,sit=1,dist=1.8,dx=-.1),A=CHX(y='dry',m='wow'),spr=CHS(4),push=.12)
S('m05+-.05','court',K(-12,3,4.0,1.5,4,36,1.25),A=[a('master',-12.8,2.9,mood='sad',pose='offer',T=.7,props={'F':'money'},keys=[('m05@.5',dict(props={},mood='happy',pose='wave')),]),a('you',-11.2,2.9,d=-1,mood='smug',pose='hold',T=.7)])
S('f11+-.05','nyc',CU(9,0,z=.15,dist=2.6),A=[a('you',9,0,.15,mood='smug',pose='think',T=.3,keys=[('f11@.4',dict(mood='wow',pose='pointup'))])],push=.3,**DAY)
S('f12+-.12','nyc',CU(9,0,z=.15,dist=1.7),A=[a('you',9,0,.15,mood='joy',pose='up')],shake=[(0.,.03)],**DAY)
NOON=dict(sp=dict(expo=1.55),cars=[car('blue',-3.5,40,0,to=[(9.,-3.5,-20)])],dyn=CLK(lambda t:sod(12,6,0)+t*.2))
S('f13+-.05','nyc',None,A=[a('you',-9.4,14,.15,mood='focus',mv=[(0.,-9.6,8.6,'run'),(3.2,-9.6,-6,'run')],keepd=1,d=-1)],path=[(0.,((-8.7,3.2,1.3),(-9.5,9,1.3),36,0)),(3.2,((-8.7,-10.4,1.3),(-9.5,-4.6,1.3),36,0))],lin=1,hand=.03,**NOON)
LW_=lambda y0,**k:K(-11,y0,k.get('dist',4),1.5,90+k.get('yaw',0),36,k.get('tz',1.35),0,.15)
LOT=lambda h=0:[sp(lotto(h),-11.2,-1.3,1.0,r=(110,170,110,10))]
S('f13@.3','nyc',LW_(-1,dist=4.6,yaw=8),LW_(-1,dist=3.3),A=[a('you',-10.4,-2.6,.15,pose='point',mood='joy',T=.9,d=1,keys=[('f13@.6',dict(pose='think',mood='focus'))])],spr=LOT(),**NOON)
S('f13@.72','nyc',LW_(-1.3,dist=2.0,tz=1.75),LW_(-1.3,dist=1.35,tz=1.38),A=[],spr=LOT(1),focus=2.,**NOON)
S('f14+-.1','nyc',CU(-10.4,-2.6,yaw=90,z=.15,dist=2.0),A=[a('you',-10.4,-2.6,.15,mood='happy',T=.8,keys=[('f14@.5',dict(mood='wow'))])],spr=LOT(1),push=.1,**NOON)
S('f15+-.12','nyc',CU(-10.4,-2.6,yaw=90,z=.15,dist=1.55),A=[a('you',-10.4,-2.6,.15,mood='wow',T=.3,still=1)],push=.2,**NOON)
S('f16+-.05','nyc',LW_(-1.6,dist=4.6),LW_(-1.6,dist=7.5),A=[a('you',-10.4,-2.4,.15,mood='wow',T=.2,back=1),a('x4',-9.6,0,.15,mv=[(0.,-9.6,5),(4.5,-9.6,-9)],keepd=1,d=-1)],spr=LOT(1),**NOON)
OY=lambda **k:[a('you',-10.4,-2.6,.15,mood=k.get('y','dry'),pose=k.get('yp','idle'),T=.8,keys=k.get('yk',())),a('old',-10.2,-1.0,.15,d=-1,mood=k.get('o','happy'),pose=k.get('op','cup'),T=.6,keys=k.get('ok',()),props=k.get('opr',{}))]
HD=[sp(hotdog,-10.1,-1.28,1.34,r=(20,20,20,20))]
OV=lambda d=3.3,yaw=0:LW_(-1.8,dist=d,yaw=yaw)
S('f17+-.1','nyc',OV(3.4),A=OY(yk=[('f17@.3',dict(mood='wow'))]),spr=LOT()+HD,**NOON)
S('f18+-.05','nyc',CU(-10.2,-1.0,yaw=90,z=.15,dist=2.4),A=OY(o='closed'),spr=HD,**NOON)
S('f19+-.1','nyc',CU(-10.2,-1.0,yaw=94,z=.15,dist=1.9),A=OY(o='smug'),spr=HD,push=.12,**NOON)
S('f20+-.1','nyc',CU(-10.4,-2.6,yaw=86,z=.15),A=OY(y='worried',yp='shrug'),**NOON);S('f21+-.1','nyc',CU(-10.2,-1.0,yaw=94,z=.15,dist=1.7),A=OY(o='dry'),spr=HD,**NOON);S('f22+-.1','nyc',CU(-10.4,-2.6,yaw=86,z=.15,dist=2.0),A=OY(y='worried',yp='watch'),**NOON)
S('f23+-.1','nyc',OV(3.0,6),A=OY(o='closed',y='worried'),spr=HD,**NOON);S('f24+-.1','nyc',CU(-10.4,-2.6,yaw=84,z=.15,dist=2.2),A=OY(y='focus',yp='point'),**NOON)
S('f25+-.15','nyc',CU(-10.2,-1.0,yaw=96,z=.15,dist=1.9),A=OY(o='sad',op='idle'),push=.18,**NOON)
S('f26+-.05','nyc',CU(-10.4,-2.6,yaw=88,z=.15),A=OY(y='worried',yp='watch')[:1],ov=lambda c,t:watch_ov(False,0,0,1,1)(c,t) if t<T('f26@.45')-T('f26') else None,**NOON)
S('f26@.5','nyc',OV(3.6),K(-10.1,-1.2,1.6,.8,90,36,.35,0,.15),A=OY(y='wow')[:1],spr=[sp(hotdog,-10.1,-1.2,.2,r=(20,20,20,20),sh=.12)],**NOON)
# ================= 7B PHONE CALL (split: YOU nyc / MIA on the stoop)
THREE=dict(cars=[],dyn=CLK(lambda t:sod(15,0,0)+t*.2))
YP=lambda **k:a('you',9.0,0,.15,pose=k.get('yp','phone'),mood=k.get('y','happy'),T=.5,keys=k.get('yk',()),props={'F':'phoneb'})
MP=lambda **k:a('mia',3.2,1.8,.15,pose=k.get('mp','phone'),mood=k.get('m','joy'),T=.4,d=-1,keys=k.get('mk',()),props={'F':'phoneb'},hop=k.get('hop',0.))
S('p01+-.4','nyc',MS(9,0,z=.15,dist=3.4),A=[YP(y='normal',yk=[('p01@.6',dict(mood='wow'))])],**THREE)
MC=lambda dist=2.2,yaw=0:K(3.2,1.8,dist,1.6,yaw,36,1.58,0,.15)
S('p02+-.1','brook',K(3.0,1.8,3.6,1.6,-6,36,1.3,0,.15),MC(2.2),A=[MP(hop='p02@.25',mk=[('p02@.35',dict(pose='phone'))])])
S('p03+-.05','nyc',MS(9,-.2,z=.15,dist=3.4),A=[YP(y='pain',yp='headgrab',yk=[('p03@.55',dict(pose='phone',mood='dry')),('p03@.75',dict(pose='watch',mood='focus'))])],cars=[car('white',5.2,-14,pi,to=[('p03@.5',5.2,30)])],dyn=THREE['dyn'],shake=[(.8,.03)])
S('p03$+.05','brook',None,rew=('p02','p02$'),A=[],lab='-0:20')
S('p04+-.05','brook',MC(2.4,-3),A=[MP(hop='p04@.4')])
S('p05+-.15','nyc',CU(9,0,z=.15,dist=2.0),A=[YP(y='joy')],**THREE);S('p05@.35','brook',MC(1.9),A=[MP(m='wow',mk=[('p05@.8',dict(mood='worried'))])],push=.1)
S('p06+-.4','brook',K(3.2,1.8,2.6,1.6,0,36,1.5,0,.15),K(3.2,1.8,3.8,1.6,0,36,1.4,0,.15),A=[MP(m='sad')])
S('p07+-.15','brook',MC(1.8),A=[MP(m='sad')]);S('p08+-.1','nyc',CU(9,0,z=.15,dist=2.0),A=[YP(y='worried')],**THREE);S('p09+-.1','brook',MC(2.0),A=[MP(m='sad',mk=[('p09@.6',dict(pose='idle'))])],push=.1)
S('p10+-.1','brook',K(3.2,1.8,4.2,1.7,6,36,1.3,0,.15),K(3.2,1.8,6.4,2.2,10,36,1.4,0,.15),A=[a('mia',3.2,1.8,.15,d=-1,pose='idle',mood='sad',props={'F':'phoneb'},T=.2)])
S('p11+-.05','nyc',CU(9,0,z=.15),A=[YP(yp='watch',y='worried')],ov=watch_ov(False,0,0,1,1),**THREE);S('p11@.55','nyc',CU(9,0,z=.15,dist=1.9),A=[a('you',9,0,.15,pose='watch',mood='worried',T=.3)],push=.1,**THREE)
S('p12+-.05','nyc',MS(9.2,0,z=.15,dist=3.2),A=[a('you',9,0,.15,mood='worried',T=.4,keys=[('p12@.5',dict(mood='smug',pose='shrug')),])],**THREE)
# ================= 8 FATHER : roof
FR=lambda **k:[a('frank',-.45,2.6,mood=k.get('f','angry'),pose=k.get('fp','cross'),T=.6,keys=k.get('fk',()),tears=k.get('tr')),a('you',1.15,2.5,d=-1,mood=k.get('y','worried'),pose=k.get('yp','idle'),T=.6,keys=k.get('yk',()),mv=k.get('ymv'),props=k.get('p',{}),sweat=k.get('sw'))]
GB=lambda bag=0:[sp(pig(bag,0,1,1.5),-2.5,3.3,.62,r=(50,80,50,10)),sp(pig(0,0,-1,1.2),-4.1,3.3,.62,r=(50,80,50,10)),sp(pig(0,0,1,1.2),-4.6,3.3,1.5,r=(50,80,50,10))]
FF=lambda dist=1.9:CU(-.45,2.6,dist=dist,dx=.08);FY=lambda dist=2.0:CU(1.15,2.5,dist=dist,dx=-.08)
S('k01+-.5','roof',K(0,3,9,3.0,8,38,1.9),K(.2,2.8,5,1.7,2,38,1.4),A=FR(f='closed',ymv=[(0.,5.2,1.6),(3.2,1.15,2.5)]),spr=GB())
S('k01@.55','roof',FY(2.0),A=FR(yp='grab',y='smug',p={'F':'ring'}),spr=GB(),push=.12)
S('k02+-.05','roof',K(-.45,2.6,3.2,1.0,-10,36,1.5),A=FR(),spr=GB(),push=.12);S('k03+-.1','roof',FF(),A=FR(),spr=GB());S('k04+-.05','roof',FY(),A=FR(y='dry'),spr=GB(),push=.12)
S('k05+-.1','roof',MS(.35,2.5,dist=3.2),A=FR(y='worried',sw=1,yp='offer',p={'F':'ring'}),spr=GB());S('k06+-.1','roof',FF(1.55),A=FR(),spr=GB())
S('k07+-.05','roof',None,rew=('k05','k06$'),A=[]);S('k07@.35','roof',MS(.35,2.5,dist=3.4),A=FR(y='joy',yp='up'),spr=GB());S('k08+-.1','roof',FF(1.7),A=FR(f='sad'),spr=GB(),push=.12);S('k09+-.1','roof',FY(1.8),A=FR(y='scared',yp='shout'),spr=GB());S('k09@.6','roof',None,rew=('k07@.35','k09@.6'),A=[])
S('k10+-.05','roof',MS(.35,2.5,dist=3.2),A=FR(y='happy',yp='offer',p={'F':'mug'},fk=[('k10@.12',dict(pose='stop',mood='angry'))]),spr=GB())
S('k10@.24','roof',MS(.35,2.5,dist=3.0),A=FR(y='happy',yp='offer',p={'F':'bouquet'},f='pain',fp='face'),spr=GB())
S('k10@.44','roof',K(.35,2.5,5.2,1.6,4,36,1.35),A=FR(y='dry',f='dry'),spr=GB());S('k10@.72','roof',K(.35,2.5,3.4,1.5,-4,36,1.35),A=FR(y='dry',f='sad',fk=[('k10@.8',dict(mood='love',pose='point',d=-1))]),spr=GB())
S('k11+-.05','roof',MS(-1.3,2.8,dist=3.3,h=1.4),A=FR(f='love',fp='point',fk=[(0.,dict(d=-1)),('k11@.5',dict(pose='heart'))],y='dry'),spr=GB(1))
S('k11b+-.05','roof',K(-2.45,3.3,1.5,1.0,0,36,.85),A=[],spr=GB(1),push=.2,focus=1.5);S('k11b@.55','roof',FY(1.8),A=FR(y='dry'),spr=GB(1))
S('k12+-.08','roof',CU(1.15,2.5,dist=1.6),A=FR(yp='watch',y='smug'),spr=GB(1),dyn={});S('k12$','roof',None,rew=('k10@.72','k12$'),A=[])
S('k13+-.05','roof',FF(),A=FR(),spr=GB(1));S('k14+-.1','roof',FY(),A=FR(y='smug',yp='shrug'),spr=GB(1))
S('k15+-.05','roof',FF(1.7),A=FR(f='sad',fp='idle',fk=[('k15@.6',dict(mood='cry'))]),spr=GB(1),push=.2);S('k16+-.05','roof',FF(1.5),A=FR(f='cry',fp='heart'),spr=GB(1),push=.12)
S('k17+-.05','roof',MS(.3,2.5,dist=3.0),A=[a('frank',.05,2.6,mood='cry',pose='grab',T=.6),a('you',.65,2.5,d=-1,mood='wow',pose='grab',T=.4,keys=[('k17@.6',dict(mood='pain'))])],spr=GB(1)+[sp(lambda c,t:(c.rotate(-20+14*sin(t*4)),Pen(c).fill(path([(-7,0),(0,-4),(9,-1),(0,3)],sm=.8),'b8bfd4',1.1)),.5,2.3,1.5,r=(15,15,15,15),show=('k17@.75','k17$+1'))])
S('k18+-.05','roof',FF(2.0),A=FR(f='happy',fp='offer',y='happy',yp='watch'),spr=GB(1));S('k18@.5','roof',MS(.5,2.5,dist=2.8),A=FR(f='happy',fp='pointup',y='focus',yp='watch'),spr=GB(1))
S('k19+-.1','roof',FY(1.8),A=FR(y='dry',yp='watch',yk=[('k19',dict(mood='wow')),('k19@.5',dict(mood='happy',pose='idle'))]),spr=GB(1));S('k20+-.05','roof',FY(2.0),A=FR(yp='watch'),ov=watch_ov(False,0,0,1,1),spr=GB(1))
EVE=dict(cars=[car('red',-3.5,40,0,to=[(9.,-3.5,-20)])],dyn=CLK(lambda t:sod(17,0,0)+t*.2),sp=dict(gr=(1.08,.97,.9),expo=.95))
S('k21+-.05','nyc',None,A=WK(3,-3,0.,9.,y='smug')[:1]+[a('x2',10.6,6,.15,mv=[(0.,10.4,-1),(9.,10.4,14)],back=1,keepd=1)],**fol(3,-3,9.,4.4,-8,off=-.4),**EVE)
S('k21@.72','nyc',CU(8.8,-2,z=.15,dist=2.0),A=[a('you',8.8,-2,.15,mood='worried',pose='watch',T=.3,keys=[('k21@.85',dict(mood='smug',pose='hips'))])],push=.15,fx=dict(fade=lambda t,u:cl((u-.88)*8)),**EVE)
# ================= 9 RESTAURANT
STREET=W+'/build/street.png'
def street(car_t=None,mia=None,only=None,light=None):
    """backdrop seen through the window: 20 m x 6 m, 64 px/m. car_t: list of (time,y); mia: fn(t)->dict"""
    def f(c,w,h,t):
        if os.path.exists(STREET):c.drawImageRect(img(STREET),sk.Rect.MakeWH(w,h),sk.SamplingOptions(sk.FilterMode.kLinear))
        else:c.clear(C('141a34'));[R(c,40+i*160,60+(i%3)*30,90,120,'ffb65c' if i%2 else '3a4a7a') for i in range(8)]
        q=lambda y,z:((y+9)*64,h-(z+.6)*64)
        if car_t:
            for (ta,ya),(tb,yb) in zip(car_t,car_t[1:]):
                a_,b_=T(ta),T(tb)
                if a_<=t<b_:
                    y=lerp(ya,yb,(t-a_)/(b_-a_));x,v=q(y,0);d=-1 if yb<ya else 1;c.save();c.translate(x,v+12);c.scale(d,1);p=Pen(c);p.fill(path([(-150,-34),(-140,-70),(-80,-78),(-50,-118),(40,-118),(80,-78),(140,-70),(150,-34)],sm=.35),'f0ae22',3,'b87a14');p.fill(path([(-70,-80),(-44,-110),(34,-110),(66,-80)]),'22284a',1.5);[p.oval(z,-32,21,21,'2a2438',2) or p.oval(z,-32,9,9,'c9ccd9') for z in(-88,88)];p.rr(-24,-130,44,13,4,'fff1c4',2);c.drawPath(path([(150,-66),(520,-120),(520,0),(150,-46)]),sk.Paint(Color=C('55fff0b0'),AntiAlias=True));c.restore()
        if mia:
            m=mia(t)
            if m:x,v=q(m['y'],m.get('z',.15));rig.draw(c,'mia',dict(x=x,y=v,s=.70,d=m.get('d',1),T=.5,pose=rig.pose_mix(m.get('pose','idle'),m.get('pose','idle'),1),mood=m.get('mood','sad'),t=t,gait=m.get('g'),ph=t*7,back=m.get('back')))
        p=sk.Paint(Color=C('60b8d0ff'),StrokeWidth=1.3,AntiAlias=True);r=random.Random(4)
        for i in range(90):x=r.random()*w;y=(r.random()*h+t*r.uniform(500,800))%h;c.drawLine(x,y,x-3,y+20,p)
        c.drawRect(sk.Rect.MakeWH(w,h),sk.Paint(Color=C('300c1230')))
    return dict(dyn={'street':(lambda c,w,h,t:(c.scale(2,2),f(c,1280,384,t)),(2560,768),1.15)})
RS=street()
DN=lambda **k:[a(k.get('yw','you_n'),-1.0,1.65,sit=1,mood=k.get('y','happy'),pose=k.get('yp','table'),T=.8,keys=k.get('yk',()),tears=k.get('tr'),props=k.get('p',{})),a('mia_n',1.0,1.65,d=-1,sit=1,mood=k.get('m','happy'),pose=k.get('mp','table'),T=.8,keys=k.get('mk',()))]
KN=lambda **k:[a('you_n',-.62,1.25,mood=k.get('y','love'),pose='kneel',T=.8,props={'F':'ring'},keys=k.get('yk',())),a('mia_n',1.0,1.65,d=-1,sit=1,mood=k.get('m','wow'),pose=k.get('mp','heart'),T=.8,keys=k.get('mk',()))]
R2=lambda d=4.2,yaw=0,h=1.55,tz=1.05,dx=0:K(dx,1.6,d,h,yaw,36,tz)
RY=lambda d=2.0,yaw=-4:K(-.9,1.65,d,1.2,yaw,36,1.14);RM=lambda d=2.0,yaw=4:K(.92,1.65,d,1.2,yaw,36,1.14)
KY=lambda d=2.0:K(-.5,1.25,d,1.15,0,36,1.2)
HX=[a('harold',-4.6,4.25,sit=1,mood='dry',pose='table',T=.8),a('wife',-2.6,4.25,d=-1,sit=1,mood='happy',pose='table',T=.8)]
S('g01+-.6','rest',K(.4,1.6,7,2.5,16,38,1.3),R2(4.4,2),A=DN(y='smug')+HX,fx=dict(fade=lambda t,u:1-cl(t/.6)),**RS)
S('g01@.42','rest',K(-2.2,3.2,3.2,1.5,0,36,1.3),A=[a('waiter',-2.6,3.0,pose='offer',mood='smug',props={'F':'cake'},mv=[(0.,-1.2,3.1),(1.6,-1.9,3.3)])]+HX,**RS)
S('g01@.75','rest',RY(1.9),A=DN(y='smug',yp='chin'),**RS)
S('g02+-.05','rest',K(-3.6,4.2,3.4,1.5,0,36,1.15),A=[a('waiter',-3.1,4.9,d=-1,pose='offer',mood='smug',props={'F':'cake'})]+HX,**RS)
S('g03+-.12','rest',K(-4.5,4.25,1.8,1.2,0,36,1.12),A=[a('harold',-4.6,4.25,sit=1,mood='pain',pose='face',T=.6),HX[1]],shake=[(0.,.02)],**RS)
S('g04+-.1','rest',K(-3.5,4.2,2.9,1.4,0,36,1.2),A=[a('harold',-4.6,4.25,sit=1,mood='wow',pose='table',T=.8,props={'F':'ring'}),a('wife',-2.6,4.25,d=-1,mood='joy',pose='up',T=.7,hop='g04@.4')],**RS)
S('g05+-.05','rest',K(-4.3,4.3,2.7,1.45,0,36,1.38),A=[a('harold',-4.6,4.25,sit=1,mood='scared',pose='table',T=.4),a('wife',-3.75,4.4,d=-1,mood='love',pose='grab',T=.7)],push=.18,**RS)
S('g06+-.1','rest',RY(1.8),A=DN(y='scared',yp='shout'),**RS);S('g06$+.05','rest',None,rew=('g01@.42','g06$'),A=[])
S('g07+-.05','rest',R2(4.0,-4),A=KN(m='normal',mk=[('g07@.4',dict(mood='wow'))],mp='table'),**RS)
S('g08+-.12','rest',KY(1.9),A=KN(),push=.1,**RS);S('g09+-.05','rest',RM(1.9),A=KN(m='wow',mk=[('g09@.55',dict(mood='worried'))]),push=.15,**RS);S('g10+-.15','rest',RM(1.6),A=KN(m='sad',mp='table'),**RS)
S('g11+-.1','rest',KY(1.7),A=KN(y='wow',yk=[('g11@.3',dict(mood='dry'))]),**RS);S('g12+-.1','rest',KY(1.5),A=[a('you_n',-.62,1.25,mood='focus',pose='kneel',T=.6)],**RS);S('g12$+.05','rest',None,rew=('g08','g12$'),A=[],lab='-1:00')
VI=a('waiter',-2.0,2.3,pose='hold',mood='closed',props={'F':'violin'})
S('g13+-.05','rest',R2(4.4,-6),A=KN(m='worried',mp='table')+[VI],**RS);S('g13@.36','rest',RM(1.7),A=KN(m='sad'),**RS);S('g13@.48','rest',None,rew=('g13','g13@.48'),A=[],lab='-1:00')
S('g13@.6','rest',K(-.4,1.3,2.6,1.2,0,36,1.2),A=[a('you_n',-.62,1.25,mood='smug',pose='kneel',T=.6,props={'F':'ring'}),a('x2',-1.7,1.9,mood='closed',pose='heart')]+KN(m='dry')[1:],**RS)
MA=[a('m1',-2.2+i*.95,2.75+.2*(i%2),pose='hold',mood='joy',props={'F':'guitar' if i!=1 else 'violin'},T=.5,d=1 if i<2 else -1,hop=float(i)*.4+.2) for i in range(4)]
S('g14+-.05','rest',K(0,2,5.2,1.6,0,40,1.35),A=KN(m='wow',mp='table')+MA,**RS);S('g14@.5','rest',RM(1.8),A=KN(m='sad',mp='table')+MA,**RS);S('g14@.75','rest',K(1.2,2.2,3.2,1.4,0,36,1.3),A=[a('mia_n',1.0,1.65,d=-1,sit=1,pose='offer',mood='happy',props={'F':'money'},T=.7),a('m1',-.1,1.9,pose='offer',mood='joy')],**RS)
S('g15+-.05','rest',K(2.1,3.4,3.2,1.5,0,36,1.35),A=[a('you_n',1.5,3.2,mood='worried',pose='shrug',T=.8),a('waiter',2.8,3.3,d=-1,mood='closed',pose='heart',T=.6)],**RS);S('g15@.55','rest',None,rew=('g15','g15@.55'),A=[]);S('g15@.75','rest',K(2.1,3.4,3.0,1.5,0,36,1.35),A=[a('you_n',1.5,3.2,mood='worried',pose='talk2',T=.8),a('x6',2.8,3.3,d=-1,mood='dry',pose='hold',T=.6,props={'F':'tray'})],**RS)
def tally(c,t):
    dimbg(c,150);n=min(11,int(t*5.2)+1)
    for i in range(n):
        g=i//5;x=520+g*330+(i%5)*56;p=P_('ffd35a',15)
        c.drawLine(x,420,x-6,640,p) if i%5<4 else c.drawLine(x-250,600,x-20,450,p)
    tag(c,'NO',960,860,150,'ff6a5a')
S('g16+-.05','rest',R2(),A=DN(y='worried',m='sad'),ov=tally,**RS);S('g16@.45','rest',RY(1.8),A=DN(y='worried',yp='watch',m='sad',yk=[('g16@.75',dict(pose='table',mood='sad'))]),push=.12,**RS)
S('g17+-.15','rest',RY(1.6),A=DN(y='sad',m='sad'),push=.12,**RS)
S('g18+-.12','rest',RM(1.9),A=DN(y='sad',m='sad'),push=.14,**RS);S('g18@.3','rest',R2(3.4,4),A=DN(y='worried',m='sad',mp='heart'),**RS);S('g18@.55','rest',RM(1.7),A=DN(y='sad',m='sad',mp='table'),push=.1,**RS);S('g18@.72','rest',RY(1.8),A=DN(y='sad',m='sad'),push=.1,**RS);S('g18@.85','rest',RM(1.45),A=DN(m='cry'),push=.1,**RS)
S('g19+-.12','rest',RY(1.8),A=DN(y='scared',yp='shout',m='sad'),**RS);S('g19$+.05','rest',None,rew=('g16@.45','g19$'),A=[])
S('g20+-.05','rest',R2(3.8,-4),R2(2.9,-2),A=DN(y='normal',m='normal',yk=[('g20@.6',dict(mood='smug',pose='offer'))]),**RS)
S('g21+-.1','rest',RY(1.8),A=DN(y='love',yp='offer'),push=.1,**RS);S('g21@.55','rest',RM(1.9),A=DN(y='love',yp='offer',m='love',mk=[('g21@.85',dict(mood='worried'))]),push=.1,**RS)
S('g22+-.2','rest',RM(1.5),A=DN(m='worried'),push=.1,**RS);S('g23+-.1','rest',RM(1.7),A=DN(m='sad'),**RS)
S('g24+-.05','rest',R2(3.2),R2(5.4),A=DN(y='worried',m='sad'),**RS);S('g25+-.15','rest',RM(1.5),A=DN(m='cry'),push=.15,**RS)
# ================= 10 THIRTY-ONE SECONDS
def mia_walk(t):
    a_,b=T('h01@.5'),T('h02@.5')
    if t<a_:return None
    if t<b:u=(t-a_)/(b-a_);return dict(y=lerp(-6,2.2,u),g='walk',mood='sad')
    return dict(y=2.2,mood='sad',z=-.0)
WS_=lambda d=5.2,h=1.6:K(-6,1.0,d,h,90-8,40,1.35)
HR=street(car_t=[('h02@.7',11.5),('h03$',5.6)],mia=mia_walk)
S('h01+-.05','rest',K(.3,2,4.6,1.6,4,38,1.25),A=[a('you_n',-1.0,1.65,sit=1,mood='sad',pose='table',T=.8),a('mia',1.4,2.0,mood='sad',d=1,mv=[(.4,1.2,2.0),(3.6,6.4,3.0)])],**HR)
S('h01@.75','rest',WS_(5.4),WS_(4.4),A=[a('you_n',-3.0,1.4,mood='sad',back=1)],focus=6.,dof=.4,**HR)
S('h02+-.05','rest',WS_(3.6,1.5),WS_(2.5,1.4),A=[],focus=4.5,dof=.3,**HR);S('h02@.62','rest',CU(-2.4,1.2,dist=1.8),A=[a('you_n',-2.4,1.2,mood='worried',keys=[('h02@.8',dict(mood='wow'))])],push=.18,**HR)
NT=dict(hand=.02)
S('h03+-.12','nyc_n',K(4.2,.5,5.2,1.2,-6,40,1.5),A=[a('mia',4.4,0,mood='wow',pose='headgrab',d=-1)],cars=[car('taxi',4.4,24,0,to=[('h03$+.35',4.4,3.4)])],shake=[(0.,.02)],**NT)
S('h03$+.35','nyc_n',K(4.2,.5,5.2,1.2,-6,40,1.5),A=[],fx=dict(flash=lambda t,u:max(0,1-t*2.2),fade=lambda t,u:cl((t-.45)*3)))
S('h04+-.12','nyc_n',K(8.6,-1.4,2.6,1.6,0,38,1.5,0,.15),A=[a('you_n',8.6,-1.4,.15,mood='scared',pose='shout',tears=1)],shake=[(0.,.03)],**NT)
S('h05+-.1','nyc_n',CU(8.6,-1.4,z=.15),A=[a('you_n',8.6,-1.4,.15,pose='watch',mood='scared')],ov=lambda c,t:(watch_ov(True,33,31,1.8,300,slv='b3273a')(c,t) if t<1.8 else watch_ov(True,31,29,2,300,slv='b3273a')(c,t+3)),**NT)
LY=[a('you_n',4.6,.2,mood='cry',pose='kneel',T=.8,props={}),a('mia',5.6,.2,rot=-88,mood='closed',d=1,pose='idle',noshadow=1,air=1,z=.12)]
S('h06+-.05','nyc_n',K(5,.2,4.6,1.5,0,38,1.0),K(5,.2,7.5,3.4,0,38,1.0),A=LY,cars=[car('taxi',2.2,-9.5,-.5)],**NT)
def count(c,t):
    n=T('h08')-T('h07')-.4;v=max(0,28*(1-t/n));watch_big(c,1560,300,120,True,v,v/300,t,0)
S('h07+-.05','nyc_n',K(4.7,.2,2.3,1.1,0,36,1.0),K(4.7,.2,1.7,1.1,0,36,1.05),A=LY[:1],ov=count,**NT)
S('h08+-.25','nyc_n',K(4.7,.2,1.5,1.15,0,36,1.1),A=[a('you_n',4.6,.2,mood='cry',pose='kneel',T=.5,tears=1)],ov=lambda c,t:watch_big(c,1560,300,120,False,None,1,t,0),push=.1,**NT)
S('h08$+.05','nyc_n',None,rew=('h02@.62','h08$'),A=[])
# ================= 11 TAXI
S('i01+-.05','rest',R2(4.4),R2(3.4),A=DN(y='cry',m='normal'),**RS);S('i02+-.1','rest',RM(1.8),A=DN(y='cry',m='worried'),**RS);S('i03+-.1','rest',RY(1.7),A=DN(y='cry',yp='offer'),push=.12,**RS)
S('i04+-.1','rest',RM(1.9),A=DN(m='happy',mk=[('i04@.45',dict(pose='talk2',mood='joy'))]),**RS)
S('i05+-.05','rest',R2(3.2,4),A=DN(y='sad',m='joy',mp='point'),**RS)
def shoewalk(c,t):
    p=Pen(c);c.drawRect(sk.Rect.MakeWH(1920,1080),P_('efe4d6'));p.oval(960,1300,1500,560,'ffffff',4);x=700+t*90;c.save();c.translate(x,850);c.scale(3.4,3.4);p.limb([(8,-330),(6,-120)],50,'fdefe4','e3cbd2');p.fill(path([(-44,-330),(60,-330),(52,-232),(-36,-232)],sm=.3),'1c8583',2.6,'125a5a')
    p.fill(path([(-34,-140),(6,-152),(44,-138),(46,-92),(28,-58),(-16,-58),(-36,-90)],sm=1),'fdefe4',2.6,'e3cbd2');p.limb([(-26,-84),(-4,-70),(18,-74)],13,'fdefe4','e3cbd2');p.limb([(40,-84),(30,-62)],14,'fdefe4','e3cbd2')
    for i in(0,1):
        q=22*sin(t*6+i*pi);p.limb([(-6+i*18,-66),(-6+i*18+q*.5,-32),(-4+i*18+q,0)],15,'fdefe4','e3cbd2');c.save();c.translate(-4+i*18+q,2);p.fill(path([(-9,-10),(5,-10),(17,-3),(17,4),(-9,4)],sm=.5),['e0343f','2f62c4'][i],2);c.drawLine(-8,2,16,2,P_('ffffff',2.6));p.line([(1,-9),(7,-5)],'ffffff',1.6);c.restore()
    c.restore();c.drawRect(sk.Rect.MakeWH(1920,1080),P_('20ff9a40'))
S('i05@.15','rest',R2(),A=[],ov=shoewalk,**RS);S('i05@.42','rest',RM(1.9),A=DN(m='joy',mp='talk2'),**RS);S('i05@.72','rest',RY(1.7),A=DN(y='sad',m='joy'),push=.12,**RS)
S('i06+-.05','rest',R2(3.4,-4),A=DN(y='joy',m='joy',mp='clap'),**RS);S('i06@.6','rest',RY(1.7),A=DN(y='joy',tr=1),push=.1,**RS)
PB=street(car_t=[('i07@.5',11.5),('i07$+.9',-9)])
S('i07+-.05','rest',K(-3,1.4,6.2,1.6,60,40,1.3),A=[a('you_n',-1.0,1.65,sit=1,mood='worried',pose='table',T=0,d=-1),a('mia_n',.6,2.4,sit=1,d=-1,mood='happy',pose='table')],focus=6.,dof=.35,**PB)
S('i08+-.05','rest',R2(3.6),R2(3.0),A=DN(y='joy',yp='up',m='happy'),**RS)
def shards(c,t):
    r=random.Random(2);t=t-IMP
    if t<0:return
    for i in range(70):
        a_=r.uniform(-1.2,1.0);v=r.uniform(300,1500);x=380+cos(a_)*v*t*1.3;y=520+sin(a_)*v*t+700*t*t;s_=r.uniform(12,60);c.save();c.translate(x,y);c.rotate(r.random()*360+t*r.uniform(-500,500));c.drawPath(path([(-s_,0),(0,-s_*.6),(s_*.8,s_*.4)]),sk.Paint(Color=C('b0d8f2ff'),AntiAlias=True));c.restore()
IMP=T('i09@.55')-T('i09')+.05
S('i09+-.05','rest',K(-1.6,1.4,6.0,1.7,10,42,1.3),A=[a('you_n',-1.0,1.65,sit=1,mood='joy',pose='table',T=.8,keys=[(IMP,dict(mood='wow',pose='shout',d=-1))]),a('mia_n',1.0,1.65,d=-1,sit=1,mood='joy',pose='table',T=.8,keys=[(IMP,dict(mood='scared',pose='headgrab'))])]+HX,cars=[car('taxi',-13,.6,pi/2,to=[(IMP-.25,-10.5,.6),(IMP+.5,-3.4,.7)])],ov=shards,shake=[(IMP,.22)],fx=dict(flash=lambda t,u:.8*max(0,1-abs(t-IMP)*7)),**street(car_t=[('i09',11.5),('i09@.55',3)]))
S('i10+-.1','rest',K(-3.6,.6,3.2,.9,14,40,.8),A=[],cars=[car('taxi',-3.4,.7,pi/2)],spr=[sp(lambda c,t:[Pen(c).oval(30*sin(i*2+t)+i*5-20,-30-((t*40+i*30)%130),16+((t*40+i*30)%130)*.2,14+((t*40+i*30)%130)*.18,'%02xd8d4e4'%int(110*(1-((t*40+i*30)%130)/130))) for i in range(6)],-1.4,.4,.7,r=(110,240,110,10))],push=.12,focus=3,**RS)
S('i11+-.05','nyc',K(-1,1,8.5,1.1,-2,40,1.4),A=[a('you',-7.9,.4,.15,mood='scared'),a('mia',-6.9,.45,.15,mood='wow',d=-1)],cars=[car('taxi',0,46,0,to=[('i11@.5',0,-14)])],dyn=CLK(clkB),sp=dict(sat=.35,gr=(1.05,1,.92)))
S('i11@.5','rest',K(.2,1.2,2.2,1.5,0,36,1.5),A=[a('you_n',.2,1.3,mood='sad',T=.2,tint=(.9,.85,.9))],push=.15,**RS)
S('i12+-.12','rest',CU(.2,1.3,dist=1.55),A=[a('you_n',.2,1.3,mood='focus',T=.4)],push=.1,**RS);S('i12$+.05','rest',None,rew=('i08','i12$'),A=[])
S('i13+-.05','rest',R2(3.6),R2(2.8),A=DN(y='focus',m='happy'),**RS)
S('i13@.45','nyc_n',K(2,6,17,7.5,-6,42,4),K(1,6,13,6.0,2,42,4),A=[a('x2',9.4,2,.15,mv=[(0.,9.4,-4),(9.,9.4,9)],back=1,keepd=1)],cars=[car('taxi',-3.5,44,0,to=[(5.,-3.5,-16)]),car('taxi',4.4,-12,pi,to=[(5.,4.4,50)]),car('taxi',-1.4,62,0,to=[(5.,-1.4,8)]),car('taxi',1.6,10,pi,to=[(5.,1.6,60)]),car('blue',-5.6,30,0)])
OUTY=lambda **k:a('you_s',k.get('x',8.4),k.get('yy',-1.4),.15,mood=k.get('y','focus'),pose=k.get('yp','idle'),T=k.get('T',.6),keys=k.get('yk',()),props=k.get('p',{}),d=k.get('d',1),mv=k.get('mv'),sweat=k.get('sw'))
S('i14+-.05','nyc_n',CU(8.4,-1.4,z=.15,dist=2.4),A=[OUTY(yp='phone',p={'F':'phoneb'},y='focus')]);S('i15+-.1','nyc_n',CU(8.4,-1.4,z=.15,dist=1.9),A=[OUTY(yp='phone',p={'F':'phoneb'},y='dry')],push=.15)
CABW=lambda **k:dict(cars=[car('taxi',5.6,.2,k.get('ang',0))])
S('i16+-.05','nyc_n',K(5.6,-1,6.2,1.5,-8,40,1.3),A=[OUTY(mv=[(0.,9.4,-6,'run'),(1.3,4.6,-3.2,'run')],yk=[(1.3,dict(pose='stop',mood='scared'))])],cars=[car('taxi',5.4,26,0,to=[(1.7,5.4,.6)])],shake=[(1.7,.03)])
LD=lambda x=6.6,y=-1.2,**k:a('lady',x,y,mood='angry',pose=k.get('p','point'),d=-1,T=.6,keys=k.get('k',()))
S('i17+-.1','nyc_n',MS(6.0,-1.3,dist=3.0,h=1.4),A=[a('you_s',5.2,-1.4,mood='scared',pose='stop',T=.8),LD(6.7,-1.2)],cars=[car('taxi',6.0,1.6,.5)])
S('i18+-.05','nyc_n',MS(5.0,-1.3,dist=3.2,h=1.4),A=[a('you_s',4.0,-1.4,mood='worried',pose='shrug',T=.8)],cars=[car('taxi',4.6,1.8,-.6)]);S('i18@.5','nyc_n',MS(6.2,-1.3,dist=2.8,h=1.4),A=[a('you_s',5.4,-1.4,mood='wow',pose='stop',T=.8),LD(6.8,-1.2,p='hips')],cars=[car('taxi',6.4,1.6,.3)])
S('i19+-.1','nyc_n',CU(6.7,-1.2,dist=2.0,h=1.35),A=[LD(6.7,-1.2)],cars=[car('taxi',6.4,1.6,.3)],push=.1)
HDC=lambda x,y:sp(lambda c,t:(tag(c,'HOT DOGS',0,-112,17,'ffd23f','PermanentMarker-Regular') if 0 else 0,Pen(c).rr(-60,-95,120,62,4,'c9ccd9',2),Pen(c).rr(-60,-62,120,18,0,'e0343f',0),tag(c,'HOT DOGS',0,-49,14,'ffffff'),Pen(c).oval(-36,-16,17,17,'2a2438',2),Pen(c).oval(36,-16,17,17,'2a2438',2),c.drawLine(0,-95,0,-190,P_('8a8696',4)),Pen(c).fill(path([(-84,-186),(0,-232),(84,-186)],sm=.4),'f4b52c',2,'c98a1c')),x,y,.15,r=(100,250,100,10),sh=.7)
S('i19b+-.05','nyc_n',K(-9.2,1,6.6,1.5,0,40,1.4,0,.15),A=[a('you_s',-9.3,1,.15,mood='scared',mv=[(0.,-12.2,-.6,'run'),('i19b@.36',-9.6,-.6,'run')],keys=[('i19b@.36',dict(mood='pain',pose='headgrab',lean=-18)),('i19b@.5',dict(mood='focus',lean=0))]),],spr=[HDC(-8.6,-.5)],shake=[('i19b@.36',.06)])
S('i19b@.5','nyc_n',K(-9.0,1,6.6,1.5,0,40,1.4,0,.15),A=[a('you_s',-9.3,-.7,.15,mood='focus',mv=[('i19b@.5',-12.4,-.7,'run'),('i19b@.8',-7.9,-.7,'run')],hop='i19b@.62',keys=[('i19b@.8',dict(mood='pain',pose='shout',lean=-16))])],spr=[HDC(-9.9,-.4),HDC(-7.0,-.4)],shake=[('i19b@.8',.06)])
S('i20+-.05','nyc_n',K(5.4,1,4.0,2.1,-10,34,1.75),A=[],cars=[car('taxi',5.4,3,.0,to=[(3.5,5.4,1.6)])],ov=lambda c,t:(lambda u:(c.save(),pop(c,t,.3,1330,330),Pen(c).rr(-190,-85,380,150,26,'ffd23f',7),tag(c,'472',0,38,130,'2a1744'),c.restore()))(0) if t>.3 else None,push=.12,focus=5)
SAL=lambda **k:a('sal',-.45,-2.75,.10,d=k.get('d',-1),mood=k.get('s','dry'),pose=k.get('sp','idle'),T=k.get('T',.5),keys=k.get('sk',()),clip=1.02,noshadow=1,sit=1,hy=-22,still=1)
PARK=[car('taxi',0,-2.0,-pi/2)]
S('i20@.42','brook_n',K(-1,1,11,2.8,10,40,1.9),K(-.4,0,7.4,1.7,4,40,1.4),A=[SAL()],cars=PARK)
S('i21+-.05','rest',R2(4.4),R2(3.6),A=DN(y='cry',m='normal'),**RS);S('i21@.42','rest',R2(3.0),A=DN(y='sad',m='normal'),**RS);S('i21@.7','rest',RY(1.7),A=DN(y='sad'),push=.1,**RS);S('i22+-.1','rest',RM(1.7),A=DN(m='worried'),push=.1,**RS)
S('i23+-.05','rest',K(0,1.8,4.2,1.5,0,38,1.2),A=[a('you_s',-1.0,1.3,mood='focus',mv=[(.7,-.7,1.2,'run'),(2.4,6.5,1.0,'run')],keepd=1),a('mia_n',1.0,1.65,d=-1,sit=1,mood='wow',pose='table')],spr=[sp(pr('ring',1.1),-.35,1.3,.80,r=(20,20,20,20),bias=.3)],**RS)
S('i23@.5','nyc_n',None,A=[a('you_s',-9.6,8,.15,mood='focus',mv=[(0.,-9.6,14,'run'),(5.,-9.6,-8,'run')],keepd=1)],path=[(0.,((-8.7,8.6,1.3),(-9.5,14,1.3),38,0)),(5.,((-8.7,-13.4,1.3),(-9.5,-8,1.3),38,0))],lin=1,hand=.035,cars=[car('red',-4,30,0,to=[(5.,-4,-30)])])
YT=lambda **k:a('you_s',k.get('x',1.5),-3.2,mood=k.get('y','scared'),pose=k.get('yp','idle'),d=-1,T=.7,keys=k.get('yk',()),mv=k.get('mv'),sweat=1)
TW=lambda d=4.4,yaw=0,dx=0,h=1.5,tz=1.2:K(.3+dx,-2.8,d,h,yaw,38,tz)
S('i24+-.12','brook_n',TW(6.4,6),TW(4.6,2),A=[SAL(sk=[(1.0,dict(mood='wow'))]),YT(yp='shout',mv=[(0.,7,-3.3,'run'),(1.1,1.4,-3.2,'run')])],cars=PARK)
S('i25+-.12','brook_n',K(-.3,-2.75,2.2,1.45,0,36,1.42),A=[SAL(s='angry'),YT()],cars=PARK);S('i26+-.12','brook_n',K(1.4,-3.2,2.0,1.6,0,36,1.6),A=[SAL(s='angry'),YT(yp='point')],cars=PARK)
def pedal(c,t):
    p=Pen(c);c.drawRect(sk.Rect.MakeWH(1920,1080),P_('1d1830'));p.fill(path([(0,820),(1920,760),(1920,1080),(0,1080)]),'3a3350',5);u=sm((t-.75)/.2);c.save();c.translate(1000,360+330*u);c.rotate(-10);p.rr(-150,-40,300,86,20,'8a8696',7);[p.rr(-120+i*52,-26,26,58,8,'5a5668') for i in range(5)];c.drawLine(110,-20,420,-420-330*u,P_('6a6678',30));p.fill(path([(-230,-60),(60,-66),(180,-46),(186,-14),(-230,-10)],sm=.4),'3a2a2a',7,'241a20',(3,-6));p.limb([(-160,-80),(-240,-360)],110,'4a4a58');c.restore();tag(c,'CLUNK',1480,560,120,'ff6a5a','PermanentMarker-Regular') if t>.95 else 0
S('i27+-.05','brook_n',TW(),A=[],ov=pedal,dry=1,shake=[(.95,.03)],cars=PARK);S('i27@.6','brook_n',K(-.3,-2.75,2.0,1.45,0,36,1.42),A=[SAL(s='wow',T=.3),YT(y='worried')],cars=PARK,push=.12)
def photo(c,t):
    p=Pen(c);c.drawRect(sk.Rect.MakeWH(1920,1080),P_('241d38'));p.fill(path([(0,700),(1920,640),(1920,1080),(0,1080)]),'3f3858',5);c.save();c.translate(960,520);k=1+.03*t;c.scale(k,k);c.rotate(-4);p.rr(-330,-290,660,560,12,'fbf6ec',7);p.rr(-290,-250,580,430,6,'8fd0ea')
    p.oval(0,330,420,240,'79b545') if 0 else c.drawRect(sk.Rect.MakeLTRB(-290,90,290,180),P_('79b545'))
    for i,(who,x) in enumerate((('x1',-115),('mia_n',115))):
        c.save();c.clipRect(sk.Rect.MakeLTRB(-290,-250,290,180));rig.draw(c,who,dict(x=x,y=560,s=2.9,d=1 if i==0 else -1,T=.4,pose=rig.pose_mix('idle','idle',1),mood='joy',t=1.));c.restore();c.drawRect(sk.Rect.MakeXYWH(x+(8 if i==0 else -14),68,7,9),P_('6a1f3c')) if 0 else None
    c.restore();[p.fill(path([(960+x-70,240+y-20),(960+x+70,240+y-34),(960+x+74,240+y+4),(960+x-66,240+y+18)]),'c0fff1c4',0) for x,y in((-250,20),(260,-20))]
S('i28+-.05','brook_n',TW(),A=[],ov=photo,dry=1,cars=PARK);S('i29+-.15','brook_n',K(-.3,-2.75,1.9,1.45,0,36,1.42),A=[SAL(s='sad',T=.2),YT(y='sad')],cars=PARK,push=.14)
OT=lambda **k:a('old',-1.9,-3.3,mood=k.get('o','happy'),pose=k.get('op','idle'),T=.7,keys=k.get('ok',()),mv=k.get('omv'),keepd=1)
S('i30+-.05','brook_n',K(-.6,-2.8,5.4,1.6,0,38,1.25),K(-.6,-2.8,4.2,1.5,0,38,1.25),A=[OT(omv=[('i30@.4',-3.1,-2.2),('i30$',-1.9,-3.3)]),SAL(s='sad'),YT(y='wow',x=.9)],cars=PARK)
OO=lambda d=2.0:K(-1.8,-3.3,d,1.55,0,36,1.52);YY_=lambda d=2.0:K(.8,-3.2,d,1.6,0,36,1.6)
S('i31+-.12','brook_n',OO(),A=[OT(o='smug')],cars=PARK);S('i32+-.1','brook_n',YY_(),A=[YT(y='wow',x=.9)],cars=PARK);S('i33+-.1','brook_n',OO(2.1),A=[OT(o='happy',ok=[('i33@.72',dict(mood='sad'))])],cars=PARK,push=.14);S('i34+-.1','brook_n',YY_(1.9),A=[YT(y='sad',x=.9)],cars=PARK)
S('i35+-.1','brook_n',OO(2.0),A=[OT(o='sad')],cars=PARK,push=.12);S('i35@.5','brook_n',K(-.5,-3.2,3.6,1.5,0,38,1.3),A=[OT(o='sad'),YT(y='sad',x=.9)],cars=PARK);S('i35@.75','brook_n',OO(1.7),A=[OT(o='closed')],cars=PARK,push=.1)
S('i36+-.05','brook_n',K(-.6,-3.2,3.4,1.5,0,38,1.3),A=[OT(o='sad',op='heart',ok=[('i36@.55',dict(pose='idle',d=1,mood='happy'))]),YT(y='sad',x=.9)],cars=PARK);S('i37+-.1','brook_n',OO(1.8),A=[OT(o='happy',ok=[('i37@.45',dict(mood='love'))])],cars=PARK,push=.1)
# ================= 12 ONE SECOND, TWO SECONDS
S('j01+-.3','nyc_n',K(8,-1,8,1.6,4,38,1.4),K(7.4,-1,5.4,1.5,0,38,1.35),A=[a('mia',6.6,-1.0,mood='sad',mv=[(0.,8.8,-1.0),('j01@.6',6.2,-1.0)],d=-1),a('you_s',11,-5,.15,mood='scared',mv=[(0.,10.4,2.6,'run'),('j01@.75',8.4,-1.1,'run')],keepd=1,d=-1)])
S('j02+-.1','nyc_n',K(6.6,8,8,1.3,0,40,1.6),A=[a('mia',5.9,3.4,mood='normal',d=-1,back=1)]);S('j03+-.1','nyc_n',K(6.6,-1.1,2.4,1.6,0,36,1.5),A=[a('mia',6.7,-1.1,mood='angry',pose='hips',d=1),a('you_s',8.0,-1.1,.15,d=-1,mood='happy')],cars=[])
NY_=lambda **k:a('you_s',7.9,-1.1,.15,d=-1,mood=k.get('y','love'),pose=k.get('yp','idle'),T=.7,keys=k.get('yk',()),wc=k.get('wc','a8f0c0'),watchon=k.get('wo',1),props=k.get('p',{}));NM=lambda **k:a('mia',6.5,-1.1,mood=k.get('m','angry'),pose=k.get('mp','idle'),d=1,T=.7,keys=k.get('mk',()))
N2=lambda d=3.4,yaw=0:K(7.2,-1.1,d,1.5,yaw,36,1.35);NY1=lambda d=2.0:K(7.85,-1.1,d,1.65,0,36,1.7);NM1=lambda d=2.0:K(6.6,-1.1,d,1.55,0,36,1.55)
S('j04+-.05','nyc_n',NY1(),A=[NY_()],ov=watch_ov(False,0,0,1,1,slv='f3f0f2'));S('j04@.42','nyc_n',NY1(1.9),A=[NY_(yp='watch',y='sad')],push=.1)
S('j05+-.1','nyc_n',N2(3.0),A=[NY_(yp='hold',p={'F':'watch'},wo=0,y='closed'),NM(m='worried')]);S('j06+-.1','nyc_n',NY1(1.8),A=[NY_(wo=0,y='worried')],push=.12);S('j07+-.1','nyc_n',NM1(1.8),A=[NM(m='sad',mk=[('j07',dict(mood='happy'))])])
JK=lambda **k:a('you_s',7.75,-1.2,d=-1,mood=k.get('y','love'),pose='kneel',T=.8,watchon=0,props={'F':'ring'},keys=k.get('yk',()))
S('j08+-.3','nyc_n',K(7.2,-1.1,3.6,1.3,0,36,1.2),A=[JK(),NM(m='wow',mp='heart')])
S('j09+-.05','nyc_n',NM1(1.7),A=[NM(m='wow',mp='heart',mk=[('j09$+.6',dict(mood='love'))])],push=.12);S('j09@.5','nyc_n',K(7.6,-1.2,1.9,1.2,0,36,1.25),A=[JK(y='worried')],push=.12);S('j09$+.5','nyc_n',NM1(1.6),A=[NM(m='wow',mp='heart',mk=[(.9,dict(mood='cry'))])],push=.1)
S('j10+-.15','nyc_n',NM1(1.5),A=[NM(m='joy',mp='heart')],push=.08);S('j10$+.1','nyc_n',K(7.2,-1.1,3.0,1.5,0,38,1.4),K(7.2,-1.1,7,3.6,0,38,2.6),A=[a('you_s',7.4,-1.15,d=-1,mood='joy',pose='grab',watchon=0),a('mia',6.95,-1.1,mood='closed',pose='grab')])
S('j11+-.05','nyc_n',K(9.4,-1.1,3.8,1.5,-6,36,1.35,0,.15),A=[a('you_s',9.9,-1.2,.15,d=-1,mood='joy',pose='talk2',T=.7,watchon=0),a('mia',8.8,-1.1,.15,mood='wow',T=.7,pose='heart')]);S('j12+-.1','nyc_n',CU(8.8,-1.1,z=.15,dist=2.2),A=[a('mia',8.8,-1.1,.15,mood='wow',T=.7,pose='pointup',keys=[('j12@.3',dict(pose='offer',mood='happy',props={'F':'watch'}))])],push=.08)
S('j13+-.12','nyc_n',MS(9.3,-1.1,z=.15,dist=2.8),A=[a('you_s',9.9,-1.2,.15,d=-1,mood='scared',pose='stop',T=.7,watchon=0),a('mia',8.8,-1.1,.15,mood='smug',pose='offer',props={'F':'watch'},T=.7)],shake=[(0.,.03)]);S('j13@.8','nyc_n',None,rew=('j09','j13@.8'),A=[],lab='-2:00')
S('j14+-.15','nyc_n',K(7.2,-1.1,3.6,1.3,0,36,1.2),A=[JK(),NM(m='wow',mp='heart',mk=[('j14$',dict(mood='smug'))])])
S('j15+-.05','nyc_n',NM1(1.8),A=[NM(m='smug')],push=.1);S('j15@.6','nyc_n',K(7.6,-1.2,1.8,1.2,0,36,1.25),A=[JK(y='worried')],push=.1);S('j16+-.12','nyc_n',NM1(1.6),A=[NM(m='smug',mp='hips')],push=.08);S('j17+-.1','nyc_n',K(7.6,-1.2,1.7,1.2,0,36,1.25),A=[JK(y='wow')],push=.3)
S('j18+-.1','nyc_n',K(7.2,-1.1,3.2,1.4,0,36,1.25),A=[JK(y='wow'),NM(m='joy',mp='pointup')]);S('j18@.55','nyc_n',NM1(1.6),A=[NM(m='smug',mp='pointup')],push=.08,fx=dict(fade=lambda t,u:cl((u-.85)*7)))
# ================= 13 NOT FORWARDS
SEL=lambda **k:[a('you',-.35,3.5,.15,mood=k.get('y','happy'),pose=k.get('yp','idle'),T=.6,keys=k.get('yk',()),watchon=0),a('mia',.58,3.5,.15,d=-1,mood=k.get('m','happy'),pose=k.get('mp','idle'),T=.6,keys=k.get('mk',()))]
TB=[sp(pr('lamp',1.6),-.95,2.8,1.2,r=(30,50,30,30)),sp(lambda c,t:(c.scale(2,2),Pen(c).fill(path([(-6,-7),(2,-7),(8,-3),(8,1),(-6,1)],sm=.5),'e0343f',1),c.drawLine(-5,0,7,0,P_('ffffff',1.5)),Pen(c).line([(0,-6),(4,-4)],'ffffff',1)),.6,2.55,.98,r=(20,20,20,10)),sp(pr('watch',1.5),.95,2.5,1.03,r=(20,20,20,20),show=(0.,'l05$'))]
BO=lambda **k:a('boss',1.75,2.1,.15,d=-1,mood=k.get('b','normal'),pose=k.get('bp','idle'),T=.6,keys=k.get('bk',()),props=k.get('p',{}),mv=k.get('mv'))
S('l01+-.6','brook',K(.2,3,11,2.8,6,38,2.2),K(.2,3,5.0,1.7,0,38,1.35),A=SEL(mp='wave',m='joy')+[a('x1',4.5,1.6,.15,mv=[(0.,4,1.4),(7.,9,1.2)])],spr=TB,fx=dict(fade=lambda t,u:1-cl(t/.6)))
S('l02+-.05','brook',K(-.3,2.7,2.9,1.65,0,38,1.36,0,0),K(.45,2.6,2.3,1.6,0,38,1.36,0,0),A=SEL(),spr=TB,focus=2.);S('l02b+-.1','brook',CU(.58,3.5,z=.15,dist=2.2),A=SEL(mp='talk2',m='smug')+[a('x4',2.4,2.2,.15,d=-1,mood='dry',pose='cross',T=.2)],spr=TB)
S('l02c+-.05','brook',K(-.8,2.8,1.9,1.55,0,38,1.45),A=SEL(),spr=TB,push=.15,focus=1.5)
S('l03+-.15','brook',K(1.0,2.6,3.0,1.5,4,36,1.35,0,.15),A=SEL(y='wow',m='wow')+[BO(bp='offer',p={'F':'watch'})],spr=TB[:2]);S('l04+-.05','brook',CU(.12,3.5,z=.15,dist=2.4),A=SEL(y='wow',m='wow',yk=[('l04@.6',dict(mood='dry'))],mk=[('l04@.6',dict(mood='dry'))]),spr=TB[:2],push=.12)
S('l05+-.12','brook',CU(-.35,3.5,z=.15,dist=1.8),A=SEL(y='smug'),spr=TB[:2],push=.12);S('l06+-.05','brook',K(.7,2.8,3.4,1.5,0,38,1.3,0,.15),A=SEL(y='smug',m='smug')+[BO(bp='offer',p={'F':'money'},bk=[('l06@.45',dict(pose='watch',props={}))])],spr=TB[:2])
S('l07+-.1','brook',CU(1.75,2.1,z=.15,dist=2.0),A=[BO(bp='watch',b='focus')],push=.1);S('l08+-.15','brook',CU(.12,3.5,z=.15,dist=2.3),A=SEL(y='scared',yp='stop',m='scared',mp='stop'),spr=TB[:2],shake=[(0.,.03)])
S('l09+-.1','brook',CU(1.75,2.1,z=.15,dist=1.6),A=[BO(bp='watch',b='normal')],push=.1);S('l09$+.05','brook',None,rew=('l03','l09$'),A=[])
S('l10+-.1','nyc',None,A=[],cars=[car('blue',4.7,30,pi),car('taxi',-3.6,44,0,to=[(8.,-3.6,-10)])],dyn=CLK(lambda t:sod(8,42,0)+(t-T('l10'))),path=[(0.,((0,20,12),(0,70,16),40,0)),('l10$',((0,43,22.4),(0,70,21.6),36,0)),('l10$+3.2',((0,45,22.6),(0,70,21.6),36,0))],ov=lambda c,t:title(c,t,.4,T('l10$')-T('l10')+2.6),fx=dict(fade=lambda t,u:cl((u-.88)*9)),dof=.4)
for s_ in SH:
    if s_['set']=='nyc_n' and 'dyn' not in s_['o'] and 'rew' not in s_['o']:s_['o']['dyn']={'clock':clock(lambda t:sod(20,47,0)+(t%50),'PM')}
SH.sort(key=lambda s:s['t'])
