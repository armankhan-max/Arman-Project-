"""Shots, part 2: sections 7-17."""
from shots1 import *
DAY2=dict(cars=[REDP],dyn=CLK(lambda t:sod(11,44,0)+t*.2))
def seq(sh):
    for q in sh:S(*q[:4] if 0 else q[:3],**q[3])
# ================= 7 GREEDY
HOOP=(8.0,0,3.1)
def shot_ball(t0,t1,hit):return sp(ballspr,0,0,2,mv=[(t0,-.9,.0,2.15),(t1,)+(HOOP if hit else (9.0,-1.1 if hit is None else .9,2.5)),(t1+.7,)+((8.0,0,.12) if hit else (6.6,-1.6,.12))],arc=1.1,show=(0.,t1+.7),r=(20,40,20,40))
CY=lambda **k:a('you',-1.3,0,mood=k.get('y','happy'),pose=k.get('yp','hold'),T=.8,keys=k.get('yk',()),props=k.get('p',{}))
PL=lambda m='dry',p='cross',**k:a('player',3.5,2.6,d=-1,pose=p,mood=m,**k)
S('f01+-.4','court',K(2.5,0,10.5,3.2,-12,38,1.6),K(1.8,0,8.0,1.8,-6,38,1.6),A=[CY(p={'F':'ball'}),PL(),a('x3',5.6,3.2,d=-1,mood='happy')])
S('f01~Panier','court',K(-1.2,0,2.8,1.0,-20,36,1.5),A=[CY(p={'F':'ball'},y='smug')],push=.15)
def miss(anchor,hit,yaw=-6,**k):S(anchor,'court',K(2.9,0,9.4,1.4,yaw,39,1.9),A=[CY(yp='shoot',y='focus',yk=[(.7,dict(mood='pain' if not hit else 'joy',pose='headgrab' if not hit else 'up'))]),PL(**k)],spr=[shot_ball(.02,.62,hit)])
miss('f01$+-.25',False);RW('f02~On','f01$+-.25','f02~On');miss('f02~On+.42',None,6);RW('f02~On#2','f02~On+.42','f02~On#2')
bh=T('f02~pigeon')-T('f02~On#2')-.45
S('f02~On#2+.45','court',K(2.0,0,7.4,1.4,-4,38,2.0),A=[CY(yp='shoot',y='focus',yk=[(bh,dict(mood='wow',pose='stop'))]),PL('wow')],spr=[sp(ballspr,0,0,2,mv=[(0.,-.9,0,2.15),(bh,3.4,-.6,3.1),(bh+.45,2.6,-1,.12)],arc=.5,show=(0.,bh+3)),sp(pig(1,1,-1,2),3.4,-.55,3.0,r=(90,110,90,60),mv=[(0.,6.6,-.5,3.3),(bh,3.5,-.55,3.0)],show=(0.,bh)),sp(lambda c,t:(c.rotate(150),rig.pigeon(c,t,0,0,1,2)),3.4,-.55,3.0,r=(90,90,90,90),mv=[(bh,3.5,-.55,3.0),(bh+.45,3.9,-.9,.25)],show=(bh,bh+4))],shake=[(bh,.03)])
S('f02~Celui','court',CU(-1.2,0,dist=1.8),A=[CY(yp='chin',y='smug')],push=.12)
RW('f02$+.05','f02~On#2+.45','f02~Celui')
S('f03+-.05','court',K(3.6,0,8.6,1.3,-8,40,2.0),A=[CY(yp='shoot',y='smug',yk=[(.75,dict(pose='up',mood='joy'))]),a('player',3.4,2.4,pose='cross',mood='dry',keys=[(.85,dict(pose='headgrab',mood='wow'))])],spr=[shot_ball(.02,.8,True)],shake=[(.8,.03)])
S('f03~Les','court',MS(-1.2,0,dist=2.9),A=[CY(yp='shrug',y='smug'),a('x3',-3,1.6,mood='wow',pose='clap')])
S('f04+-.08','court',CU(1.6,1.0,dist=1.9),A=[a('player',1.6,1.0,d=-1,pose='headgrab',mood='wow',keys=[('f04~Refais',dict(pose='point'))],T=.5)])
S('f05+-.06','court',MS(-.8,.2,dist=2.7),A=[a('you',-1.3,0,mood='dry',T=.6,mv=[('f05~J\'ai',-1.3,0),('f05$+1.',-3.4,0)]),a('player',.3,.7,d=-1,mood='wow',pose='shrug')])
CPS=lambda n=None,**k:[sp(cups(n),0,0,0,mv=[(0.,9.4,-1.2,.15)],r=(90,130,90,20),sh=.7)]
HU=lambda **k:[a('rico',9.4,-.55,.15,mood=k.get('h','smug'),pose=k.get('hp','table'),T=.3,keys=k.get('hk',())),a('you',8.3,-1.5,.15,mood=k.get('y','focus'),pose=k.get('yp','idle'),T=.8,keys=k.get('yk',()))]
CV=lambda dist=3.3,dx=0,h=1.5,tz=1.2,yaw=0:K(9.1+dx,-1,dist,h,yaw,36,tz,0,.15)
S('f06+-.1','nyc',CV(4.4,yaw=8),CV(3.0),A=HU()+[a('victor',10.45,5.8,.15,pose='news',props={'F':'news'},d=-1)],spr=CPS(),**DAY2)
S('f06~En quinze','nyc',CU(9.4,-.55,z=.15,dist=2.0),A=HU(h='smug',hp='table')[:1],spr=CPS(),push=.12,**DAY2)
S('f07+-.06','nyc',CU(9.4,-.55,z=.15,dist=2.3,dx=-.1),A=HU(hp='offer'),spr=CPS(None),**DAY2)
for q,(b,e,n,m) in enumerate((('f08+-.05','f08~On',0,'worried'),('f08~Au mil','f08~On#2',1,'pain'),('f08~À droite','',2,'angry'))):
    S(b,'nyc',CV(2.3,dx=.25,tz=1.05),A=HU(yp='point',y='focus',yk=[(.55,dict(mood=m))],h='smug'),spr=CPS(n),**DAY2)
    if q<2:RW(e,b,e)
S('f09+-.08','nyc',CV(2.7),A=HU(y='smug',yp='cross',h='smug',hk=[('f09~manche',dict(mood='wow',pose='heart'))]),spr=CPS(),**DAY2)
S('f10+-.08','nyc',CU(9.4,-.55,z=.15,dist=1.7,dx=-.05),A=HU(h='angry',hp='grab')[:1],spr=CPS(),push=.16,**DAY2)
S('f11+-.05','nyc',CU(9.4,-.55,z=.15,dist=2.2),A=HU(h='angry',hp='think')[:1],push=.2,**DAY2)
CHX=lambda **k:[a('master',-12.9,3.1,sit=1,mood=k.get('m','dry'),pose=k.get('mp','table'),T=.7,keys=k.get('mk',())),a('you',-11.1,3.1,sit=1,d=-1,mood=k.get('y','happy'),pose=k.get('yp','table'),T=.7,keys=k.get('yk',()))]
CHS=lambda n=0:[sp(lambda c,t:chess(c,t,n if not callable(n) else n(t)),-12,2.8,0,(80,110,80,10),sh=.7)]
CC=lambda dist=3.6,yaw=0,dx=0,h=1.4,tz=1.05:K(-12+dx,3,dist,h,yaw,36,tz)
S('m01+-.1','court',CC(5.4,10),CC(3.4,2),A=CHX(),spr=CHS())
S('m01~Il te','court',CU(-12.9,3.1,sit=1,dist=1.9,dx=.1),A=CHX(m='smug',mp='cross',y='wow'),spr=CHS(1))
RW('m02+-.1','m01+1.','m02+-.1','- 5 min')
S('m02~Il te','court',CC(2.8,6),A=CHX(y='worried',m='smug',yp='chin'),spr=CHS(1));RW('m02~On#2','m02~Il te','m02~On#2','- 5 min')
S('m02~En neuf','court',CC(2.6,-4),A=CHX(y='pain',m='smug',yp='face'),spr=CHS(2))
S('m02~Au tr','court',CC(3.2,0),A=CHX(y='dry',m='focus',yp='point',mp='chin'),spr=CHS(lambda t:int(t*4)));S('m02~là où','court',CU(-11.1,3.1,sit=1,dist=2.0,dx=-.1),A=CHX(y='closed',yp='cross'),spr=CHS(4))
S('m03+-.08','court',CU(-12.9,3.1,sit=1,dist=1.9,dx=.1),A=CHX(m='wow',mp='headgrab',y='dry'),spr=CHS(4));S('m04+-.08','court',CU(-11.1,3.1,sit=1,dist=1.7,dx=-.1),A=CHX(y='dry',m='wow'),spr=CHS(4),push=.12)
S('m05+-.05','court',K(-12,3,3.8,1.5,4,36,1.25),A=[a('master',-12.8,2.9,mood='sad',pose='offer',T=.7,props={'F':'money'},keys=[('m05~l\'éch',dict(props={'F':'board'},pose='offer')),('m05~Il va',dict(props={},mood='happy',pose='wave')),]),a('you',-11.2,2.9,d=-1,mood='smug',pose='hold',T=.7)])
S('f12+-.05','nyc',CU(9,0,z=.15,dist=2.2),A=[a('you',9,0,.15,mood='focus',pose='chin',T=.3,keys=[('f12~Celle',dict(mood='wow',pose='pointup'))])],push=.2,**DAY2)
S('f13+-.08','nyc',CU(9,0,z=.15,dist=1.6),A=[a('you',9,0,.15,mood='joy',pose='up')],shake=[(0.,.03)],**DAY2)
NOON=dict(sp=dict(expo=1.55),cars=[car('blue',-3.5,40,0,to=[(9.,-3.5,-20)]),REDP],dyn=CLK(lambda t:sod(12,6,0)+t*.2))
S('f14+-.05','nyc',None,A=[a('you',-9.4,14,.15,mood='focus',mv=[(0.,-9.6,8.6,'run'),(3.2,-9.6,-6,'run')],keepd=1,d=-1)],path=[(0.,((-8.7,3.2,1.3),(-9.5,9,1.3),36,0)),(3.2,((-8.7,-10.4,1.3),(-9.5,-4.6,1.3),36,0))],lin=1,hand=.03,**NOON)
LW_=lambda y0,**k:K(-11,y0,k.get('dist',4),1.5,90+k.get('yaw',0),36,k.get('tz',1.35),0,.15)
LOT=lambda h=0:[sp(lotto(h),-11.2,-1.3,1.0,r=(110,170,110,10))]
S('f14~Les num','nyc',LW_(-1,dist=4.6,yaw=8),LW_(-1,dist=3.3),A=[a('you',-10.4,-2.6,.15,pose='point',mood='joy',T=.9,d=1,keys=[('f14~Tu les',dict(pose='think',mood='focus'))])],spr=LOT(),**NOON)
S('f14~L\'heure','nyc',LW_(-1.3,dist=2.0,tz=1.75),LW_(-1.3,dist=1.35,tz=1.38),A=[],spr=LOT(1),focus=2.,**NOON)
S('f15+-.05','nyc',CU(-10.4,-2.6,yaw=90,z=.15,dist=1.9),A=[a('you',-10.4,-2.6,.15,mood='happy',T=.8,keys=[('f15~Il est',dict(mood='wow'))])],spr=LOT(1),push=.1,**NOON)
S('f16+-.08','nyc',CU(-10.4,-2.6,yaw=90,z=.15,dist=1.4),A=[a('you',-10.4,-2.6,.15,mood='wow',T=.3,still=1)],push=.2,**NOON)
OY=lambda **k:[a('you',-10.4,-2.6,.15,mood=k.get('y','dry'),pose=k.get('yp','idle'),T=.8,keys=k.get('yk',())),a('old',-10.2,-1.0,.15,d=-1,mood=k.get('o','happy'),pose=k.get('op','cup'),T=.6,keys=k.get('ok',()),props=k.get('opr',{}))]
HD=[sp(hotdog,-10.1,-1.28,1.34,r=(20,20,20,20))]
OV=lambda d=3.3,yaw=0:LW_(-1.8,dist=d,yaw=yaw)
OC=lambda d=1.9,y=94:CU(-10.2,-1.0,yaw=y,z=.15,dist=d);UC=lambda d=1.9:CU(-10.4,-2.6,yaw=86,z=.15,dist=d)
S('f17+-.08','nyc',OV(3.4),A=OY(yk=[('f17@.3',dict(mood='wow'))]),spr=LOT()+HD,**NOON)
S('f18+-.05','nyc',OC(2.3,90),A=OY(o='closed'),spr=HD,**NOON)
S('f19+-.08','nyc',OC(),A=OY(o='smug'),spr=HD,push=.12,**NOON)
S('f20+-.08','nyc',UC(2.1),A=OY(y='worried',yp='shrug'),**NOON);S('f21+-.08','nyc',OC(1.6),A=OY(o='dry'),spr=HD,**NOON);S('f22+-.08','nyc',UC(1.9),A=OY(y='worried',yp='behind'),**NOON)
S('f23+-.08','nyc',OV(2.8,6),A=OY(o='worried',y='worried'),spr=HD,**NOON);S('f24+-.08','nyc',UC(2.1),A=OY(y='worried',yp='talk2'),**NOON)
S('f25+-.1','nyc',OC(1.9,96),A=OY(o='worried',op='stop'),push=.18,**NOON);S('f25~Surtout','nyc',OC(1.5,96),A=OY(o='focus',op='pointup'),push=.1,**NOON)
S('f26+-.05','nyc',UC(1.7),A=[a('you',-10.4,-2.6,.15,mood='worried',keys=[(.35,dict(d=-1,mood='wow'))])],**NOON)
S('f27+-.05','nyc',K(5.2,12,11,2.0,14,38,1.0),K(5.8,12,7.0,1.6,8,38,.9),A=[],cars=[car('red',6.0,12,.5)],dyn=NOON['dyn'],sp=NOON['sp'],focus=8)
S('f27~Et dev','nyc',OV(3.6),K(-10.1,-1.2,1.6,.8,90,36,.35,0,.15),A=OY(y='wow')[:1],spr=[sp(hotdog,-10.1,-1.2,.2,r=(20,20,20,20),sh=.12)],**NOON)
# ================= 8 PHONE CALL
THREE=dict(cars=[REDP],dyn=CLK(lambda t:sod(15,0,0)+t*.2))
YP=lambda **k:a('you',9.0,0,.15,pose=k.get('yp','call'),mood=k.get('y','happy'),T=.5,keys=k.get('yk',()),props={'F':'phoneb'},sweat=k.get('sw'))
MP=lambda **k:a('mia',3.2,1.8,.15,pose=k.get('mp','call'),mood=k.get('m','joy'),T=.4,d=-1,keys=k.get('mk',()),props={'F':'phoneb'},hop=k.get('hop',0.))
MC=lambda dist=2.2,yaw=0:K(3.2,1.8,dist,1.6,yaw,36,1.58,0,.15)
def truck(c,t):
    p=Pen(c,1);[p.rr(x-17,-44,34,44,6,'2a2438',2) for x in(-88,88)];q=path([(-120,-300),(120,-300),(120,-44),(-120,-44)],sm=.04);p.fill(q,'4f9a57',3);p.cel(q,30);p.rr(-104,-236,208,104,10,'2a3a5a',3);c.drawPath(path([(-80,-228),(-20,-228),(-60,-140),(-96,-140)]),P_('40ffffff'));p.rr(-104,-120,208,54,6,'f4b52c',2.4);tag(c,'PROPRETÉ',0,-84,30,'2a1744');[p.oval(x,-54,11,11,'fff1c4',2) for x in(-86,86)];p.rr(-124,-318,248,20,6,'e0862f',2.4)
TRK=lambda t0,t1,x=5.2:sp(truck,x,20,0,r=(140,330,140,10),mv=[(t0,x,34,0),(t1,x,-6,0)],sh=1.8,show=(0.,t1))
S('p01+-.3','nyc',MS(9,0,z=.15,dist=3.2),A=[YP(y='wow')],**THREE)
S('p02+-.08','brook',K(3.0,1.8,3.4,1.6,-6,36,1.3,0,.15),MC(2.2),A=[MP(hop='p02~Ils')])
S('p02~Et... il','brook',MC(1.7),A=[MP(m='love',mk=[('p02~Et... il+.1',dict(mood='worried'))])],push=.1)
S('p03+-.05','nyc',K(8.4,-.2,3.6,1.6,-14,40,1.45,0,.15),A=[YP(y='pain',yk=[('p03~Alors',dict(pose='calc',mood='calc'))])],spr=[TRK(-.1,'p03~Tu n\'e',4.6)],shake=[(.7,.05),(1.1,.04)],**THREE)
S('p03~Alors','nyc',CU(9,0,z=.15,dist=1.6),A=[a('you',9,0,.15,pose='calc',mood='calc',calc=('5 + 5',0.))],push=.12,**THREE)
RW('p03$+.08','p02','p02$','- 20 s')
S('p04+-.05','brook',MC(2.4,-3),A=[MP(hop='p04@.4')])
S('p05+-.1','nyc',CU(9,0,z=.15,dist=1.8),A=[YP(y='joy')],**THREE);S('p05~Je suis','brook',MC(1.8),A=[MP(m='wow',mk=[('p05$',dict(mood='worried'))])],push=.1)
S('p05$+.35','brook',K(3.2,1.8,2.6,1.6,0,36,1.5,0,.15),K(3.2,1.8,3.6,1.6,0,36,1.4,0,.15),A=[MP(m='sad')])
S('p07+-.1','brook',MC(1.7),A=[MP(m='sad')]);S('p08+-.08','nyc',CU(9,0,z=.15,dist=1.8),A=[YP(y='worried',sw=1)],**THREE)
S('p09+-.08','brook',K(3.2,1.8,2.7,1.5,0,36,1.32,0,.15),A=[a('mia',3.2,1.8,.15,d=-1,pose='call',mood='sad',props={'F':'phoneb'},T=.4,keys=[('p09~je te',dict(d=1))])],push=.1)
S('p10+-.08','brook',K(3.2,1.8,3.4,1.6,6,36,1.3,0,.15),K(3.2,1.8,5.6,2.0,10,36,1.4,0,.15),A=[a('mia',3.2,1.8,.15,d=1,pose='belly',mood='sad',T=.5)])
S('p11+-.05','nyc',CU(9,0,z=.15),A=[],ov=watch_ov(False,0,0,1,1),**THREE);S('p11~C\'est tout','nyc',CU(9,0,z=.15,dist=1.8),A=[a('you',9,0,.15,pose='watch',mood='worried',T=.3)],push=.1,**THREE)
S('p12+-.05','nyc',MS(9.2,0,z=.15,dist=3.0),A=[a('you',9,0,.15,mood='worried',T=.4,keys=[('p12~Et tu',dict(mood='smug',pose='hips'))])],**THREE)
# ================= 9 THE JEALOUS
BX,BY=-4.6,4.6
def TRI(kv='angry',vi='cold',ri='angry',kp='table',vp='news',rp='table',kk=(),vk=(),rk=(),kpr={'N':'notebook'}):
    return [a('kevin',BX-.78,BY-.1,sit=1,mood=kv,pose=kp,T=.6,d=1,keys=kk,props=kpr if kp=='write' else {}),a('victor',BX,BY-.12,sit=1,mood=vi,pose=vp,T=.5,d=1,keys=vk,props={'F':'news'} if vp=='news' else {},still=1),a('rico',BX+.8,BY-.1,sit=1,d=-1,mood=ri,pose=rp,T=.6,keys=rk)]
BE=[BENCH(BX,BY)]
def BC(i,d=1.9,yaw=0):return K(BX+(-.75,0,.78)[i],BY-.1,d,1.22,yaw,36,1.17)
S('q01+-.1','court',K(BX,BY,7.4,2.0,10,38,1.4),K(BX,BY,4.0,1.3,2,38,1.0),A=TRI(),spr=BE)
S('q02+-.06','court',BC(0),A=TRI(kp='write'),spr=BE,push=.1)
S('q02~Et juste','office',CU(-1.75,7.7,dist=1.5),A=mee('smug',yp='pointup'),push=.14,sp=dict(sat=.55),**D('chart'))
S('q02~Trois ans','court',BC(0,1.6),A=TRI(kv='rage',kp='pointup'),spr=BE,push=.12)
S('q03+-.06','court',BC(2),A=TRI(rp='talk2'),spr=BE,push=.08);S('q03~Même','court',BC(2,1.5),A=TRI(rp='heart',ri='sad'),spr=BE,push=.08)
S('q04+-.06','court',K(BX,BY,3.0,1.3,-4,38,1.0),A=TRI(kp='pointup'),spr=BE)
S('q05+-.08','court',BC(1,1.9),A=TRI(vk=[('q05~Il rec',dict(mood='coldsmile'))]),spr=BE,push=.16)
S('q05b+-.05','court',K(BX,BY,2.8,1.25,0,38,1.05),A=TRI(kv='wow',ri='wow'),spr=BE)
S('q06+-.05','court',BC(1,1.35),A=[a('victor',BX,BY-.12,sit=1,mood='cold',pose='pockets',T=.5,still=1,hdx=0,gaze=(0,0))],spr=BE,push=.22)
S('q07+-.06','court',BC(1,1.9),A=TRI(vp='table'),spr=BE,push=.1);S('q07~Aidez','court',K(BX,BY,2.9,1.2,4,38,1.05),A=TRI(kv='focus',ri='smug',vp='pointup',vi='coldsmile',kk=[('q07~chacun',dict(mood='joy'))],rk=[('q07~chacun',dict(mood='joy'))]),spr=BE,push=.12)
# ================= 10 FATHER-IN-LAW
FR=lambda **k:[a('frank',-.45,2.6,mood=k.get('f','angry'),pose=k.get('fp','cross'),d=k.get('fd',1),T=.6,keys=k.get('fk',()),tears=k.get('tr')),a('you',1.15,2.5,d=-1,mood=k.get('y','worried'),pose=k.get('yp','idle'),T=.6,keys=k.get('yk',()),mv=k.get('ymv'),props=k.get('p',{}),sweat=k.get('sw'),**k.get('ya',{}))]
GB=lambda bag=0:[sp(pig(bag,0,1,1.5),-2.5,3.3,.62,r=(50,80,50,10)),sp(pig(0,0,-1,1.2),-4.1,3.3,.62,r=(50,80,50,10)),sp(pig(0,0,1,1.2),-4.6,3.3,1.5,r=(50,80,50,10))]
FF=lambda dist=1.9:CU(-.45,2.6,dist=dist,dx=.08);FY=lambda dist=2.0:CU(1.15,2.5,dist=dist,dx=-.08)
S('k01+-.4','roof',K(0,3,8.6,3.0,8,38,1.9),K(.2,2.8,5,1.7,2,38,1.4),A=FR(f='closed',ymv=[(0.,4.2,1.8),(2.2,1.15,2.5)]),spr=GB())
S('k01~Trente','roof',FF(1.9),A=FR(),spr=GB(),push=.14)
S('k02+-.06','roof',MS(.35,2.5,dist=3.0),A=FR(),spr=GB());S('k03+-.05','roof',FY(1.7),A=FR(y='dry'),spr=GB(),push=.08)
S('k04+-.05','roof',FY(2.0),A=FR(yp='behind',sw=1),spr=GB());S('k05+-.06','roof',FF(1.6),A=FR(f='dry'),spr=GB(),push=.1)
RW('k06+-.05','k04','k05$');S('k06+.75','roof',MS(.35,2.5,dist=3.0),A=FR(y='joy',yp='cast' if 'cast' in rig.POSE else 'talk2'),spr=GB())
S('k07+-.08','roof',FF(1.6),A=FR(f='sad'),spr=GB(),push=.14);S('k08+-.08','roof',FY(1.6),A=FR(y='calc',yp='calc',ya=dict(calc=('30 + 30',0.))),spr=GB(),push=.1)
RW('k08$+.06','k06+.75','k08$','- 1 min')
S('k09+-.05','roof',MS(.35,2.5,dist=3.0),A=FR(y='happy',yp='offer',p={'F':'beer'},fk=[('k09~Il a',dict(pose='stop'))]),spr=GB())
S('k09~Des','roof',MS(.35,2.5,dist=2.7),A=FR(y='happy',yp='offer',p={'F':'bouquet'},f='pain',fp='face'),spr=GB())
S('k09~Au six','roof',K(.35,2.5,5.2,1.6,4,36,1.35),A=FR(y='dry',f='dry'),spr=GB());S('k09~Et c','roof',K(.35,2.5,3.2,1.5,-4,36,1.35),A=FR(y='dry',f='sad',fk=[('k09~De son',dict(mood='love',pose='point',d=-1))]),spr=GB())
S('k10+-.06','roof',K(-2.45,3.3,1.5,1.0,0,36,.85),A=[],spr=GB(1),push=.16,focus=1.5);S('k10~Ce matin','roof',FF(1.8),A=FR(f='love',fp='heart',y='dry'),spr=GB(1),push=.1)
S('k11+-.05','roof',FY(1.7),A=FR(y='dry'),spr=GB(1),push=.1);S('k12+-.08','roof',FF(1.6),A=FR(f='cry',fp='heart',tr=1),spr=GB(1),push=.1)
S('k13+-.05','roof',MS(.3,2.5,dist=2.7),A=[a('frank',.05,2.6,mood='cry',pose='hug',T=.6),a('you',.55,2.5,d=-1,mood='wow',pose='hugged',T=.4)],spr=GB(1))
S('k13~Tu as','roof',CU(.45,2.5,dist=1.6),A=[a('frank',.05,2.6,mood='closed',pose='hug',T=.6),a('you',.55,2.5,d=-1,mood='pain',pose='hugged',T=.4)],spr=GB(1)+[sp(lambda c,t:(c.rotate(-20+14*sin(t*4)),Pen(c).fill(path([(-7,0),(0,-4),(9,-1),(0,3)],sm=.8),'b8bfd4',1.1)),.40,2.2,1.55,r=(15,15,15,15))])
S('k14+-.06','roof',FF(2.0),A=FR(f='happy',fp='offer',y='happy',yp='behind'),spr=GB(1));S('k14~Ma fille','roof',MS(.5,2.5,dist=2.7),A=FR(f='happy',fp='pointup',y='focus',yp='watch'),spr=GB(1));S('k14~Alors','roof',FF(1.6),A=FR(f='love'),spr=GB(1),push=.08)
S('k15+-.08','roof',FY(1.7),A=FR(yp='watch',y='focus',yk=[('k15~Oui',dict(mood='happy',pose='behind'))]),spr=GB(1));S('k16+-.05','roof',FY(2.0),A=[],ov=watch_ov(False,0,0,1,1),spr=GB(1),fx=dict(fade=lambda t,u:cl((u-.88)*9)))
# ================= 11 THE CHASE
DUSK=dict(gr=(1.12,.93,.86),expo=1.0);EV=dict(dyn=CLK(lambda t:sod(18,0,0)+t*.2),sp=DUSK)
def E3(cars=None,**k):return dict(EV,cars=cars if cars is not None else [REDP],**k)
def MEN(x,y,m=('angry','cold','angry'),p=('guard','pockets','guard'),z=0,**k):return [a('kevin',x-.95,y+.15,z,mood=m[0],pose=p[0],T=.5,**k),a('victor',x,y+.35,z,mood=m[1],pose=p[1],T=.5,**k),a('rico',x+.95,y,z,d=-1,mood=m[2],pose=p[2],T=.5,**k)]
S('r01+-.3','nyc',K(6.0,9,12,2.6,12,38,1.6),K(6.0,9,7.5,1.7,6,38,1.4),A=[],**E3([car('red',6.0,9,.5)]),focus=9)
S('r01~Sauf','nyc',K(6.6,8.2,5.4,1.2,0,38,1.5),K(6.6,8.2,4.4,1.3,0,38,1.5),A=MEN(6.6,8.2,p=('idle','pockets','fist' if 'fist' in rig.POSE else 'hips')),**E3([car('red',5.0,11.4,.5)]),shake=[('r01~trois',.03)])
S('r02+-.06','nyc',CU(7.5,8.2,dist=1.8),A=[a('rico',7.5,8.2,d=-1,mood='angry',pose='shout')],push=.14,**E3())
RUN_=lambda x,y0,y1,n,t1=3.,**k:a(n,x,y0,.15,mv=[(0.,x,y0,'run'),(t1,x,y1,'run')],keepd=1,front=.5,**{**dict(mood='scared'),**k})
def chase(t0,y0=9,y1=-6,d=3.,men=1,**k):
    A=[RUN_(9.0,y0,y1,'you',d,d=-1)]+([RUN_(8.4,y0+3.2,y1+3.0,'rico',d,mood='angry',d=1),RUN_(9.7,y0+3.8,y1+3.8,'kevin',d,mood='angry',d=-1),RUN_(9.0,y0+4.8,y1+4.6,'victor',d,mood='cold',d=1)] if men else [])
    S(t0,'nyc',None,A=A,path=[(0.,K(9.1,y0-4.6,.01,1.5,0,38,1.4,0,.15)),(d,K(9.1,y1-4.6,.01,1.5,0,38,1.4,0,.15))] if 0 else [(0.,((8.6,y0-4.4,1.5),(9.1,y0,1.45),40,0)),(d,((8.6,y1-4.4,1.5),(9.1,y1,1.45),40,0))],lin=1,hand=.04,**E3([REDP]),**k)
chase('r03+-.05',0.2,-11,3.)
# left: dead end
def wall(c,t):
    p=Pen(c,1);p.fill(path([(-260,0),(260,0),(260,-360),(-260,-360)]),'b8553a',3);r=random.Random(4)
    for j in range(15):
        for i in range(-6,6):c.drawRoundRect(sk.Rect.MakeXYWH(i*44+(j%2)*22-4,-356+j*24,41,21),2,2,P_(['a84a34','c0603f','b45038','9c4430'][r.randrange(4)]))
    p.rr(20,-262,190,64,6,'f4f1ee',3);tag(c,'IMPASSE',115,-218,32,'c93a34')
S('r03~À gauche','court',K(-13,6,4.4,1.5,0,38,1.4),A=[a('you',-13.6,6,mood='scared',mv=[(0.,-16,5.6,'run'),(.45,-13.4,6)],keys=[(.45,dict(mood='wow',pose='stop'))],back=0)],spr=[sp(wall,-12.6,7,0,r=(280,380,280,10))],shake=[(.45,.05)],sp=DUSK)
RW('r03~On','r03~À gauche','r03~On')
SID=lambda x0=8.2,d=5.0,h=1.4:K(9.6,-3.0,d,h,-4,40,1.3,0,.15)
def cartrun(anchor,t0,over_,two):
    hit=T(anchor+'~'+t0)
S('r03~À droite','nyc',K(-.4,0,5.4,1.4,0,40,1.25),A=[a('you',-3,-.1,mood='scared',mv=[(0.,-3.6,-.1,'run'),(.62,-1.0,-.1,'run')],keys=[(.62,dict(mood='pain',pose='hit',lean=-10))])],spr=[HDC(.3,.3,0)],shake=[(.62,.09)],ov=hitfx(.62,980,470),**E3([]))
RW('r03~On#2','r03~À droite','r03~On#2')
j0=T('r03~Tu sautes')-.02
S('r03~On#2+.42','nyc',K(.6,0,6.0,1.4,0,40,1.3),A=[a('you',-3,-.1,mood='focus',mv=[(0.,-3.6,-.35,'run'),('r03~chariot#2',1.5,-.35,'run'),('r03~Il y av',2.2,-.35)],hop='r03~sautes',keys=[('r03~chariot#2',dict(mood='joy',pose='up')),('r03~Il y av',dict(mood='worried',pose='idle')),('r03~deux',dict(mood='pain',pose='hit',lean=-14))])],spr=[HDC(-.6,.3,0),HDC(3.6,.3,0,mv=[(0.,3.6,.3,0),('r03~Il y av',3.6,.3,0),('r03~deux',2.9,.3,0)])],shake=[('r03~deux',.09)],**E3([]))
RW('r04+-.05','r03~On#2+.42','r03$')
def lady(m='angry',p='point'):return a('lady',6.9,1.0,mood=m,pose=p,d=-1,T=.6)
TX=lambda y=2.6,**k:car('taxi',5.6,y,.35)
S('r04~Tu sautes','nyc',K(5.6,1,5.4,1.4,-4,38,1.2),A=[a('you',2,0,mood='scared',mv=[(0.,2.6,-.2,'run'),(.6,4.6,.6,'run')],keys=[(.6,dict(pose='reach'))])],**E3([TX()]))
S('r04~Occ','nyc',MS(6.0,1.0,dist=2.8,h=1.4),A=[a('you',5.1,.9,mood='wow',pose='stop'),lady()],**E3([TX(3.6)]),shake=[(0.,.03)])
S('r05+-.06','nyc',CU(6.8,1.0,dist=1.7,h=1.35),A=[lady('rage')],push=.14,**E3([TX(3.6)]))
RW('r06+-.05','r04~Tu sautes','r05$')
S('r06~Un autre','nyc',K(-5.6,1,5.2,1.4,4,38,1.2),A=[a('you',-2,0,d=-1,mood='smug',mv=[(0.,-1.8,-.2,'run'),(.6,-4.2,.7,'run')],keys=[(.6,dict(pose='reach')),('r06~M',dict(pose='stop',mood='wow'))]),a('lady',-6.4,1.0,mood='angry',pose='hips',T=.6)],**E3([car('taxi',-5.2,3.4,.2)]))
S('r07+-.06','nyc',CU(-6.3,1.0,dist=1.7,h=1.35),A=[a('lady',-6.4,1.0,mood='angry',pose='talk2',T=.6)],push=.16,**E3([car('taxi',-5.2,3.4,.2)]))
MOU=sp(lambda c,t:(c.scale(.42,.42),Pen(c).fill(path([(-13,-3),(-3,-8),(9,-4),(14,4),(6,9),(4,20),(0,10),(-9,7)],sm=.9),'f4c52c',1.6)),0,0,0,r=(20,20,20,30))
S('r08+-.05','court',K(BX,BY,4.4,1.3,0,38,1.05),A=[a('you',BX+.55,BY-.1,sit=1,mood='smug',pose='news',props={'F':'news'},T=.7),a('rico',-9,2.6,mood='angry',mv=[(.1,-9.4,2.7,'run'),(1.7,2.5,2.7,'run')]),a('kevin',-10,2.4,mood='angry',mv=[(.25,-10.4,2.5,'run'),(1.95,2.0,2.5,'run')])],spr=BE,sp=DUSK)
S('r08~Avec','court',CU(BX+.55,BY-.1,sit=1,dist=1.6),A=[a('you',BX+.55,BY-.1,sit=1,mood='smug',pose='cross',T=.7)],spr=BE+[dict(MOU,wx=BX+.36,wy=BY-.35,wz=.98)],push=.12,sp=DUSK)
S('r09+-.08','nyc',CU(7.6,-1,dist=1.9),A=[a('rico',7.6,-1,d=-1,mood='wow',pose='talk2')],hand=.03,**E3());S('r09b+-.06','nyc',MS(6.9,-1,dist=2.6),A=[a('kevin',6.4,-1,mood='scared',pose='point',keys=[('r09b~Et là',dict(d=-1)),('r09b~Et après',dict(d=1,pose='shrug'))]),a('rico',7.7,-.9,d=-1,mood='worried',pose='headgrab')],**E3())
VCU=lambda d=1.8,**k:K(5.0,-1,d,1.66,0,36,1.68)
VG=lambda m='cold',p='pockets',kv='worried',ri='worried',kp='idle',rp='cross',**k:[a('victor',5.0,-1,mood=m,pose=p,T=.6,keys=k.get('vk',())),a('kevin',6.5,-.9,d=-1,mood=kv,pose=kp,T=.7,keys=k.get('kk',())),a('rico',3.7,-.6,mood=ri,pose=rp,T=.7)]
CR=[car('red',5.2,2.0,pi/2)]
S('r10+-.08','nyc',K(5.1,-1,3.4,1.5,-4,38,1.4),A=VG(),**E3(CR));S('r10~Mais','nyc',VCU(1.7),A=VG(p='pointup'),push=.14,**E3(CR))
S('r11+-.08','nyc',VCU(2.1),A=VG(m='coldsmile'),push=.1,**E3(CR));S('r11~Il rec','nyc',VCU(1.35),A=VG(m='coldsmile'),push=.14,**E3(CR));S('r12+-.05','nyc',K(5.1,-1,3.2,1.5,4,38,1.4),A=VG(),**E3(CR))
S('r13+-.08','nyc',CU(6.5,-.9,dist=1.7),A=VG(kv='joy',kp='up')[1:2],**E3(CR));S('r13b+-.06','nyc',VCU(1.6),A=VG(),**E3(CR));S('r14+-.35','nyc',CU(6.5,-.9,dist=1.7),A=VG(kv='happy',kp='behind',kk=[('r14+.1',dict(mood='worried'))])[1:2],push=.12,**E3(CR))
# ================= 12 DINNER
STREET=W+'/build/street.png'
def street():
    def f(c,w,h,t):
        c.drawImageRect(img(STREET),sk.Rect.MakeWH(w,h),sk.SamplingOptions(sk.FilterMode.kLinear)) if os.path.exists(STREET) else c.clear(C('141a34'))
        q=lambda y,z:((y+9)*64,h-(z+.6)*64);x,v=q(6.4,0);c.save();c.translate(x,v+12);p=Pen(c);p.fill(path([(-150,-34),(-140,-70),(-80,-78),(-50,-118),(40,-118),(80,-78),(140,-70),(150,-34)],sm=.35),'d8322f',3,'8a1f24');p.fill(path([(-70,-80),(-44,-110),(34,-110),(66,-80)]),'22284a',1.5);[p.oval(z,-32,21,21,'2a2438',2) or p.oval(z,-32,9,9,'c9ccd9') for z in(-88,88)];c.restore()
        p=sk.Paint(Color=C('60b8d0ff'),StrokeWidth=1.3,AntiAlias=True);r=random.Random(4)
        for i in range(90):x=r.random()*w;y=(r.random()*h+t*r.uniform(500,800))%h;c.drawLine(x,y,x-3,y+20,p)
        c.drawRect(sk.Rect.MakeWH(w,h),sk.Paint(Color=C('300c1230')))
    return dict(dyn={'street':(lambda c,w,h,t:(c.scale(2,2),f(c,1280,384,t)),(2560,768),1.15)})
RS=street()
DN=lambda **k:[a('you_n',-1.0,1.65,sit=1,mood=k.get('y','happy'),pose=k.get('yp','table'),T=.8,keys=k.get('yk',()),tears=k.get('tr'),props=k.get('p',{}),**k.get('ya',{})),a('mia_n',1.0,1.65,d=-1,sit=1,mood=k.get('m','happy'),pose=k.get('mp','table'),T=.8,keys=k.get('mk',()),props=k.get('mpr',{}))]
R2=lambda d=4.2,yaw=0,h=1.55,tz=1.05,dx=0:K(dx,1.6,d,h,yaw,36,tz)
RY=lambda d=2.0,yaw=-4:K(-.9,1.65,d,1.2,yaw,36,1.14);RM=lambda d=2.0,yaw=4:K(.92,1.65,d,1.2,yaw,36,1.14)
HX=[a('harold',-4.6,4.25,sit=1,mood='dry',pose='table',T=.8),a('wife',-2.6,4.25,d=-1,sit=1,mood='happy',pose='table',T=.8)]
S('g01+-.5','rest',K(.4,1.6,6.4,2.4,14,38,1.3),R2(4.2,2),A=DN(y='smug')+HX,fx=dict(fade=lambda t,u:1-cl(t/.35)),**RS)
S('g01~Une bague','rest',K(-1.6,3.2,3.0,1.5,0,36,1.3),A=[a('waiter',-2.4,3.0,pose='offer',mood='smug',props={'F':'cake'},fixF=1,d=-1,mv=[(0.,-.6,3.1),(1.6,-1.7,3.3)],keepd=1)]+HX,**RS)
S('g01~Une vraie','rest',RY(1.8),A=DN(y='smug',yp='offer',p={'F':'ring'}),push=.1,**RS)
S('g02+-.05','rest',K(-3.6,4.2,3.4,1.5,0,36,1.15),A=[a('waiter',-3.1,4.9,d=-1,pose='offer',mood='smug',props={'F':'cake'})]+HX,**RS)
S('g03+-.08','rest',K(-4.5,4.25,1.7,1.2,0,36,1.12),A=[a('harold',-4.6,4.25,sit=1,mood='pain',pose='face',T=.6),HX[1]],shake=[(0.,.03)],**RS)
S('g04+-.08','rest',K(-3.5,4.2,2.8,1.4,0,36,1.2),A=[a('harold',-4.6,4.25,sit=1,mood='wow',pose='table',T=.8,props={'F':'ring'}),a('wife',-2.6,4.25,d=-1,mood='joy',pose='up',T=.7,hop='g04@.4')],**RS)
S('g04b+-.06','rest',K(-4.3,4.3,2.4,1.45,0,36,1.3),A=[a('harold',-4.6,4.25,sit=1,mood='scared',pose='table',T=.8,keys=[('g04b~Enfin',dict(mood='worried'))]),a('wife',-3.75,4.4,d=-1,mood='love',pose='hug',T=.7)],push=.1,**RS)
S('g05+-.05','rest',K(-4.5,4.25,1.5,1.2,0,36,1.15),A=[a('harold',-4.6,4.25,sit=1,mood='sad',pose='table',T=.3)],push=.14,**RS)
S('g06+-.08','rest',RY(1.7),A=DN(y='calc',yp='calcsit',ya=dict(calc=('60 × 3',0.))),push=.12,**RS);RW('g06$+.06','g01~Une vraie','g06$','- 3 min')
S('g07+-.05','rest',R2(3.4,-4),A=DN(y='wow',yp='reach',m='wow',mp='headgrab'),shake=[(.3,.03)],spr=[sp(lambda c,t:Pen(c).fill(path([(-30*cl(t*3),0),(-10,-5),(18*cl(t*3),-3),(34*cl(t*3),1),(6,6)],sm=1),'a8243f',1.4),.1,1.35,.80,r=(50,20,50,20))],**RS)
S('g07~Troi','rest',RM(1.7),A=DN(y='joy',m='dry'),**RS)
S('g07~À la','rest',R2(3.8,3),A=DN(y='smug',yp='cup',m='happy'),**RS);S('g07~Le vin','rest',RY(1.7),A=DN(y='smug',yp='cup'),push=.1,**RS)
S('g08+-.06','rest',RM(2.0),RM(1.5),A=DN(y='smug',m='sad'),**RS)
S('g09+-.08','rest',RM(1.7),A=DN(m='sad'),push=.08,**RS);S('g10+-.08','rest',RY(1.8),A=DN(y='happy',yp='calcsit',m='sad'),**RS)
S('g11+-.05','rest',RY(1.8),A=[],ov=watch_ov(False,0,0,1,1,slv='b3273a'),**RS)
S('g12+-.08','rest',RM(1.8),A=DN(y='worried',m='sad'),push=.1,**RS);S('g12~Tu ris','rest',R2(3.2,4),A=DN(y='worried',m='sad',mp='talk2'),**RS);S('g12~J\'avais','rest',RM(1.5),A=DN(m='sad',mp='heart'),push=.1,**RS);S('g12~c\'est toi','rest',RY(1.7),A=DN(y='sad',m='sad'),push=.1,**RS)
S('g12b+-.08','rest',RM(1.6),A=DN(m='sad'),push=.1,**RS);S('g12b~Et que','rest',RM(1.25),A=DN(m='cry'),push=.08,**RS)
S('g13+-.08','rest',RY(1.7),A=DN(y='calc',yp='calcsit',ya=dict(calc=('60 × 5',0.)),m='sad'),push=.12,**RS);RW('g13$+.06','g07~Le vin','g13$','- 5 min')
S('g14+-.05','rest',R2(3.8,-4),R2(2.9,-2),A=DN(y='normal',m='normal',yk=[('g14~sais',dict(mood='smug'))]),**RS)
S('g15+-.08','rest',RY(1.7),A=DN(y='love',yp='offer'),push=.08,**RS);S('g15~Tu n\'es','rest',RM(1.8),A=DN(y='love',yp='offer',m='love',mk=[('g15~redif',dict(mood='worried'))]),push=.1,**RS)
S('g16+-.1','rest',RM(1.45),A=DN(m='worried'),push=.08,**RS);S('g17+-.08','rest',RM(1.6),A=DN(m='sad'),push=.06,**RS)
S('g18+-.05','rest',R2(3.0),R2(5.0),A=DN(y='worried',m='sad'),**RS);S('g19+-.1','rest',RM(1.35),A=DN(m='cry'),push=.12,**RS)
S('g20+-.05','rest',K(.1,1.6,1.9,1.25,0,36,.9),A=DN(y='sad',m='cry',mp='reach'),spr=[sp(pr('box',1.2),.15,1.35,.80,r=(30,40,30,20),bias=.3)],**RS)
S('g20~Elle prend','rest',K(.3,2,4.4,1.6,4,38,1.25),A=[a('you_n',-1.0,1.65,sit=1,mood='sad',pose='reach',T=.8),a('mia',1.4,2.0,mood='cry',d=1,mv=[(.4,1.2,2.0),(2.8,6.0,3.0)])],spr=[sp(pr('box',1.2),.15,1.35,.80,r=(30,40,30,20),bias=.3)],**RS)
S('g21+-.05','rest',R2(),A=[],ov=bigbox(1),**RS);S('g21~Six','rest',RY(1.5),A=[a('you_n',-1.0,1.65,sit=1,mood='wow',pose='table',T=.3)],spr=[sp(pr('shoes',1.5),-.45,1.3,.82,r=(30,40,30,20),bias=.3)],push=.12,**RS)
S('g22+-.05','rest',RY(1.25),A=[a('you_n',-1.0,1.65,sit=1,mood='wow',pose='table',T=.3,keys=[('g22@.6',dict(mood='cry'))])],push=.1,fx=dict(fade=lambda t,u:cl((u-.86)*9)),**RS)
# ================= 13 SIXTY TIMES TWO
def PLAY(at_,src,spd=1):S(at_,'nyc_n',None,A=[],play=src,spd=spd)
S('h01+-.1','nyc_n',None,A=[MI(8.4,-.8,.15,back=1,front=.75,keepd=1,mv=[(0.,7.3,-.8),(4.,4.3,-.8)],**PH)],path=[(0.,((10.5,-1.6,1.75),(6.7,-.6,1.42),36,0)),(4.,((7.4,-1.4,1.7),(3.7,-.6,1.38),36,0))],lin=1,cars=NC)
S('h02+-.06','nyc_n',None,A=[MI(6,mood='cry',mv=[(0.,6.2,-.6),(5.,3.6,-.6)],**PH)],cars=[RED(24,5.5,.3)]+NC,**track(6.1,3.5,5.,1.8))
S('h03+-.05','nyc_n',K(5.5,18,8.0,1.3,8,38,1.0),K(5.2,18,6.2,1.0,4,38,.9),A=[],cars=[RED(18,5.5,.3,to=[(.9,5.5,18,.3),(2.2,4.4,14.2,.05),(3.,4.0,9,0)])]+NC,ov=lambda c,t:None,focus=7,shake=[(.9,.03)])
S('h04+-.05','nyc_n',K(9.4,-1,4.4,1.5,0,38,1.4,0,.15),A=[YS(10.6,-1.0,.15,d=-1,mood='scared',pose='idle',mv=[(0.,11.6,-1.0,'run'),(1.6,8.0,-1.0,'run')])],hand=.03)
PLAY('h04~Tu cries','a03~La voiture');PLAY('h04~Tu tombes','a05+.15');PLAY('h04~Tu calc','a07~deux');PLAY('h04~Et tu la','a08@.72')
S('h05+-.1','nyc_n',CU(7.75,-1,z=.15,dist=1.7,dx=.05),A=HUG(),push=.1)
S('h06+-.05','nyc_n',K(7.6,-1,2.6,1.5,0,36,1.4,0,.15),K(7.6,-1,4.6,1.7,0,38,1.35,0,.15),A=HUG(y='love',m='sad'),cars=NC)
S('h06~Tu les','nyc_n',K(7.5,-1,2.3,1.35,0,36,1.28,0,.15),A=[a('mia',7.1,-1.0,.15,d=1,pose='belly',mood='sad',T=.6),a('you_s',8.0,-1.0,.15,d=-1,mood='love',pose='reach',T=.7)],push=.08)
S('h07+-.05','nyc_n',CU(0,0),A=[],ov=watch_ov(True,120,117,3.,300,slv='f3f0f2'))
VX=-8.4
S('h07~Et en','nyc_n',K(-7,-.6,7.0,1.3,24,40,1.5),K(-8.2,-.6,3.6,1.5,12,38,1.5,0,.15),A=[a('victor',VX,-.6,.15,mood='coldsmile',pose='clapslow',T=.5)])
S('h08+-.08','nyc_n',CU(VX,-.6,z=.15,dist=1.8,h=1.62),A=[a('victor',VX,-.6,.15,mood='coldsmile',pose='clapslow',T=.5,keys=[('h08~Et main',dict(mood='cold',pose='pockets'))])],push=.12)
S('h09+-.08','nyc_n',K(-5.2,.6,3.2,1.5,0,38,1.4),A=[a('kevin',-5.0,.6,mood='scared',pose='talk2',d=-1,mv=[(0.,-1.6,.9,'run'),(.8,-4.7,.6,'run')]),a('victor',-6.6,.2,mood='cold',pose='pockets',T=.5)],hand=.03)
S('h09~et ça','nyc_n',CU(-4.7,.6,dist=1.6),A=[a('kevin',-4.7,.6,mood='scared',pose='headgrab',d=-1)],push=.12)
S('h10+-.05','nyc_n',K(4,-7,6.4,1.3,-10,38,.9),A=[],cars=[car('red',4.0,-6,.7)],spr=[sp(lambda c,t:[Pen(c).oval(30*sin(i*2+t)+i*5-20,-30-((t*50+i*30)%130),16+((t*50+i*30)%130)*.2,14+((t*50+i*30)%130)*.18,'%02xd8d4e4'%int(120*(1-((t*50+i*30)%130)/130))) for i in range(6)],3.5,-8,.7,r=(110,240,110,10))],focus=6)
S('h10~Pers','nyc_n',K(-5.6,.4,3.0,1.5,2,38,1.45),A=[a('kevin',-4.7,.6,mood='worried',pose='behind',d=-1),a('victor',-6.5,.4,mood='rage',pose='idle',T=.7),a('rico',-5.5,1.0,mood='worried',pose='shrug')])
S('h11+-.08','nyc_n',K(-1.5,-.4,1.8,1.66,0,36,1.68),A=[a('victor',-1.5,-.4,mood='cold',pose='offer',T=.6)],push=.18)
GRD=lambda **k:[a('you_s',6.0,-1.0,d=-1,mood=k.get('y','focus'),pose=k.get('yp','stop'),T=.6,keys=k.get('yk',())),a('mia',7.0,-.7,d=-1,mood=k.get('m','scared'),pose=k.get('mp','heart'),T=.5)]
S('h12+-.08','nyc_n',K(6.3,-.9,2.8,1.45,0,36,1.4),A=GRD(),push=.12);S('h13+-.08','nyc_n',CU(7.0,-.7,dist=1.7),A=GRD(m='wow',mp='talk2')[1:],push=.08)
S('h14+-.05','nyc_n',CU(0,0),A=[],ov=watch_ov(True,108,106,2.,300,slv='f3f0f2'));S('h14~C\'est','nyc_n',K(0,.4,6.2,1.0,0,40,1.35),K(0,.4,4.8,1.0,0,40,1.4),A=[a('kevin',-1.5,1.4,mood='angry',pose='guard',mv=[(0.,-1.6,3.2),(4.,-1.5,.6)],keepd=1,front=1),a('victor',0,1.6,mood='cold',mv=[(0.,0,3.4),(4.,0,.8)],keepd=1,front=1),a('rico',1.5,1.4,d=-1,mood='angry',mv=[(0.,1.6,3.2),(4.,1.5,.6)],keepd=1,front=1)])
S('h14~quand','nyc_n',CU(6.0,-1.0,dist=1.6),A=GRD(y='worried',yp='guard')[:1],push=.12)
# ================= 14 THE FIGHT
CX,CY0=0.2,1.4
def ring(ph,rx=1.7,ry=1.25,w=2.6,n=48,dur=9.):return [(i*dur/n,CX+rx*cos(ph+w*i*dur/n),CY0+ry*sin(ph+w*i*dur/n),'run') for i in range(n+1)]
S('i01+-.05','nyc_n',K(.2,1.2,6.6,2.2,0,40,1.15),K(.2,1.2,5.4,1.6,0,40,1.2),A=[a('you_s',0,0,mood='scared',mv=ring(0)),a('rico',0,0,mood='angry',mv=ring(-1.5)),a('kevin',0,0,mood='pain',mv=ring(-2.6))],spr=[HDC(CX,CY0,0)],hand=.02)
S('i01~autour','nyc_n',K(.2,1.2,4.8,1.2,0,42,1.2),A=[a('you_s',0,0,mood='scared',mv=ring(1.8)),a('rico',0,0,mood='angry',mv=ring(.3)),a('kevin',0,0,mood='pain',mv=ring(-.7)),a('victor',4.0,2.2,d=-1,mood='dry',pose='cross',T=.5)],spr=[HDC(CX,CY0,0)],hand=.02)
S('i02+-.12','nyc_n',CU(0,0),A=[],ov=lambda c,t:watch_ov(lambda q:q<.18,1,0,.2,300,slv='f3f0f2')(c,t+.3))
FY0=-.4
def FT(r=(),y=(),rm='angry',ym='scared',rp='guard',yp='guard',yx=-.62,rx=.62,**k):
    return [a('you_s',yx,FY0,mood=ym,pose=yp,T=.6,keys=list(y),pt=.11,mv=k.get('ymv'),keepd=1,**k.get('ya',{})),a('rico',rx,FY0-.02,d=-1,mood=rm,pose=rp,T=.6,keys=list(r),pt=.11,mv=k.get('rmv'),keepd=1)]
FS=lambda d=3.0,yaw=0,h=1.35:K(0,FY0,d,h,yaw,38,1.22)
pr_=T('i03~Tu prends')-T('i03')-.0
S('i03+-.05','nyc_n',FS(3.4),FS(2.8),A=FT(r=[(.25,dict(pose='windup')),(pr_,dict(pose='punch'))],y=[(pr_+.05,dict(pose='hit',mood='pain'))]),shake=[(pr_+.05,.13)],ov=hitfx(pr_+.03,890,440),hand=.02)
S('i03~pleine','nyc_n',CU(-.62,FY0,dist=1.35),A=[a('you_s',-.62,FY0,mood='pain',pose='hit',bruise=1,T=.6)],shake=[(0.,.05)],push=-.06)
S('i04+-.05','nyc_n',CU(-.62,FY0,dist=1.45),A=[a('you_s',-.62,FY0,mood='calc',pose='calc',calc=('5 + 5',0.),bruise=1)],push=.12);RW('i04$+.05','i03','i04$')
d1=T('i05~Tu te')-T('i05')-.02;d2=T('i05~Il attaque')-T('i05')+.45
S('i05+-.05','nyc_n',FS(3.2,-4),FS(2.8,2),A=FT(r=[(.2,dict(pose='windup')),(d1,dict(pose='punch')),(d1+.5,dict(pose='guard')),(d2,dict(pose='punch2'))],y=[(d1-.03,dict(pose='duck',mood='focus')),(d1+.55,dict(pose='guard',mood='smug')),(d2+.04,dict(pose='hit',mood='pain'))],ym='focus'),shake=[(d2+.04,.13)],ov=hitfx(d2+.02,890,440),hand=.02)
S('i05~Ah','nyc_n',CU(-.62,FY0,dist=1.4),A=[a('you_s',-.62,FY0,mood='pain',pose='face',T=.6,bruise=1,keys=[('i05~Ça,',dict(mood='dry'))])],push=.06)
S('i06+-.05','nyc_n',CU(-.62,FY0,dist=1.35),A=[a('you_s',-.62,FY0,mood='calc',pose='calc',calc=('5 + 5',0.),bruise=1)],push=.12);RW('i06$+.05','i05','i06$')
g1=T('i07~Gauche')-T('i07');g2=T('i07~Coup')-T('i07');g3=T('i07~Au')-T('i07')
S('i07+-.1','nyc_n',FS(3.2,4),FS(2.7,-2),A=FT(ym='smug',r=[(.02,dict(pose='punch')),(g1-.1,dict(pose='windup')),(g1+.08,dict(pose='punch2')),(g2-.05,dict(pose='windup')),(g2+.15,dict(pose='kick')),(g3,dict(pose='guard',mood='wow'))],y=[(.05,dict(pose='duck')),(g1-.05,dict(pose='guard')),(g1+.1,dict(pose='dodge')),(g2+.12,dict(pose='duck')),(g3-.05,dict(pose='guard',mood='closed'))]),hand=.02,ov=lambda c,t:speedl(c,t,n=14) if t<g3 else None)
S('i07~Au','nyc_n',FS(2.9,-3),A=FT(ym='closed',yp='behind',r=[(.15,dict(pose='punch',mood='angry')),(.55,dict(pose='windup')),(.85,dict(pose='punch2')),(1.25,dict(pose='windup')),(1.5,dict(pose='punch',mood='wow'))],y=[(.12,dict(pose='dodge')),(.5,dict(pose='behind')),(.82,dict(pose='duck')),(1.2,dict(pose='behind')),(1.47,dict(pose='dodge',mood='smug'))]),hand=.015)
k0=.35
S('i07~Lui','nyc_n',FS(3.6,2),A=FT(ym='smug',yp='dodge',rp='punch',rm='wow',y=[(k0,dict(pose='punch'))],r=[(k0+.05,dict(pose='hit',mood='pain'))],rmv=[(k0+.05,.62,FY0),(k0+.6,2.1,FY0+.1)]),shake=[(k0+.05,.12)],ov=hitfx(k0+.04,1010,440))
S('i08+-.08','nyc_n',K(1.9,-.3,2.6,1.1,0,38,.95),A=[a('rico',1.9,-.3,d=-1,mood='wow',pose='collapse',bruise=1)],push=.12)
nb=T('i09~Kevin rep')-T('i09')
S('i09+-.05','nyc_n',K(-.4,-.4,3.6,1.4,0,38,1.25),A=[a('you_s',.3,-.4,d=-1,mood='dry',pose='idle',T=.6,keys=[(nb-.35,dict(pose='grab')),(nb,dict(pose='offer',mood='smug',props={'F':'notebook'}))]),a('kevin',-3,-.4,mood='angry',pose='hold',props={'F':'notebook'},mv=[(0.,-3.6,-.4,'run'),(nb-.4,-.75,-.4),(nb,-.75,-.4),(nb+1.1,-4.2,-.4)],keys=[(nb-.3,dict(props={},mood='wow')),(nb,dict(mood='sad'))])])
S('i09b+-.06','nyc_n',CU(-2.6,-.4,dist=1.8),A=[a('kevin',-2.6,-.4,mood='scared',pose='headgrab',tears=1)],push=.1)
S('i10+-.05','nyc_n',K(1.2,.6,1.5,1.66,0,36,1.68),A=[a('victor',1.2,.6,d=-1,mood='closed',pose='pockets',T=.5,hdx=0)],push=.12);S('i10~Il compte','nyc_n',CU(-.3,-.4,dist=1.5),A=[a('you_s',-.3,-.4,mood='calc',pose='calc',calc=('5 + 5',.1),T=.6)],push=.1)
wr=T('i10~il t\'at')-T('i10~Et juste')
S('i10~Et juste','nyc_n',K(.2,-.4,3.0,1.4,0,38,1.3),K(.2,-.4,2.2,1.35,0,38,1.3),A=[a('you_s',-.4,-.4,mood='calc',pose='calc',T=.6,keys=[(wr,dict(mood='wow',pose='held'))]),a('victor',2,-.3,d=-1,mood='cold',mv=[(0.,2.6,-.2,'run'),(wr,.72,-.42,'run')],keepd=1,keys=[(wr,dict(pose='wrist',mood='cold'))])],shake=[(wr,.08)])
VW=[a('you_s',-.4,-.4,mood='scared',pose='held',T=.6),a('victor',.72,-.42,d=-1,mood='cold',pose='wrist',T=.6)]
S('i11+-.08','nyc_n',CU(.6,-.42,dist=1.6,h=1.62),A=VW,push=.12);S('i11~Je conn','nyc_n',CU(-.4,-.4,dist=1.6),A=VW,push=.08)
S('i12+-.05','nyc_n',K(.3,-.4,2.6,1.4,0,38,1.3),A=[a('you_s',-.4,-.4,mood='scared',pose='reach',T=.6,watchon=0),a('victor',1.0,-.42,d=-1,mood='coldsmile',pose='offer',props={'F':'watch'},T=.5,mv=[(0.,.8,-.42),(1.2,1.5,-.42)],keepd=1)],push=.12)
# ================= 15 VICTOR
VB=lambda **k:a('victor',-1.5,.6,mood=k.get('m','calc'),pose=k.get('p','calc'),T=.5,d=k.get('d',1),keys=k.get('vk',()),tears=k.get('tr'),watchF=1,**k.get('va',{}))
def bigsum(c,t):
    r=random.Random(3);L=[('60 × 60','v01'),('× 24','v01~Fois'),('× 365','v01~Fois tr'),('× 30','v01~Fois trente')]
    for i,(s,an) in enumerate(L):
        u=cl((t+T('v01')-.1-T(an))/.35)
        if u>0:F=font('Kalam-Bold',96+i*16);x=240+(i%2)*1040;y=300+(i//2)*330+8*sin(t*2+i);c.save();c.clipRect(sk.Rect.MakeXYWH(x-10,y-130,(F.measureText(s)+30)*u,190));c.drawString(s,x+4,y+4,F,P_('a01c1030'));c.drawString(s,x,y,F,P_('ffe28a'));c.restore()
S('v01+-.1','nyc_n',K(-1.45,.6,2.2,1.62,0,36,1.55),K(-1.45,.6,1.5,1.66,0,36,1.62),A=[VB(va=dict(calc=('',.1),eqd=0))],ov=bigsum)
def maxw(c,t):
    c.drawRect(sk.Rect.MakeWH(1920,1080),P_('1b1638'));k=max(0,1-t/2.2);watch_big(c,980+16*sin(t*66)*k,560+8*sin(t*81)*k,290,True,None,1,t,1,'MAX' if t>.9 else '300','34314a')
S('v02+-.05','nyc_n',CU(0,0),A=[],ov=maxw,dry=1);S('v02~Trois','nyc_n',CU(-1.5,.6,dist=1.5,h=1.62),A=[VB(m='wow',p='watch')],push=.12)
S('v03+-.08','nyc_n',CU(-1.5,.6,dist=1.7,h=1.55),A=[VB(m='rage',p='calc',vk=[('v03~Encore',dict(mood='cry',pose='watch'))])],hand=.04,push=.16)
S('v04+-.05','nyc_n',K(-1.5,.6,5.6,1.9,0,38,1.3),K(-1.5,.6,6.8,2.2,0,38,1.3),A=[VB(m='cry',p='collapse')],cars=NC)
S('v05+-.1','nyc_n',K(-3.9,.7,2.2,1.55,0,36,1.5),A=[a('old',-3.9,.7,mood='sad',T=.5)],push=.08)
S('v06+-.05','nyc_n',K(-3.9,.7,4.0,1.5,-4,38,1.3),A=[a('old',-4.1,.7,mood='sad',T=.5),VB(m='wow',p='collapse',d=-1),a('you_s',1.2,.9,d=-1,mood='wow',T=.6,watchon=0)])
S('v07+-.1','nyc_n',K(-1.45,.6,1.6,1.15,0,36,1.18),A=[VB(m='cry',p='collapse',d=-1,tr=1)],push=.12);S('v08+-.1','nyc_n',CU(1.2,.9,dist=1.4),A=[a('you_s',1.2,.9,d=-1,mood='wow',T=.4,watchon=0)],push=.05)
S('v09+-.08','nyc_n',K(-1.45,.6,1.9,1.15,0,36,1.15),A=[VB(m='cry',p='collapse',d=-1,tr=1)],push=.08);S('v09~Pendant','nyc_n',K(-3.9,.7,1.6,1.55,0,36,1.52),A=[a('old',-3.9,.7,mood='cry',T=.4)],push=.08);S('v09~Et le','nyc_n',K(-1.45,.6,1.35,1.15,0,36,1.18),A=[VB(m='cry',p='collapse',d=-1,tr=1)],push=.1)
S('v10+-.08','nyc_n',K(-2.9,.7,2.8,1.4,0,36,1.25),A=[a('old',-3.5,.7,mood='cry',pose='heart',T=.5),VB(m='cry',p='collapse',d=-1)],push=.08);S('v10~Elles','nyc_n',K(-3.5,.7,1.5,1.55,0,36,1.52),A=[a('old',-3.5,.7,mood='cry',pose='heart',T=.5)],push=.06)
S('v11+-.08','nyc_n',K(-3.5,.7,1.8,1.55,0,36,1.5),A=[a('old',-3.5,.7,mood='sad',pose='offer',T=.6)],push=.08)
HGV=[a('old',-2.55,.7,mood='closed',pose='hug',T=.6),a('victor',-1.95,.66,d=-1,mood='cry',pose='hugged',T=.6,kneel=0)]
S('v11~Mais','nyc_n',K(-2.2,.7,2.4,1.5,0,36,1.4),K(-2.2,.7,3.6,1.6,0,36,1.35),A=HGV,spr=[sp(pr('watch',1.6),-1.2,.2,.05,r=(20,20,20,20))])
# ================= 16 ONE TRY
WD=sp(pr('watch',1.7),1.6,-1.0,.05,r=(20,20,20,20))
S('w01+-.05','nyc_n',K(-2.2,.7,4.4,1.6,4,38,1.35),K(-2.2,.7,6.4,2.2,8,38,1.4),A=HGV+[a('rico',.4,1.8,d=-1,mood='cry',pose='heart',T=.6)],spr=[WD],cars=NC)
S('w02+-.08','nyc_n',CU(-.4,.6,dist=1.6),A=[a('kevin',-.4,.6,mood='scared',pose='headgrab')],shake=[(0.,.05)],push=.14)
RC=lambda t1,y0=26,y1=8,x=3.4,x1=3.4:car('red',x,y0,0,to=[(t1,x1,y1,0)])
S('w03+-.05','nyc_n',K(3.4,16,8.5,1.1,4,38,1.0),K(3.4,16,6.0,.9,0,38,.9),A=[],cars=[RC(3.2,26,13)]+NC,focus=7)
SHO=sp(pr('shoe',1.5),3.2,-.75,.03,r=(20,30,20,20))
S('w03~Et au','nyc_n',K(3.4,-.6,4.2,1.1,0,38,1.0),A=[a('mia',3.4,-.6,mood='sad',pose='crouch',d=-1,T=.5)],spr=[SHO],cars=[RC(4.,30,17)]+NC,push=.12)
S('w03~ramasse','nyc_n',K(3.2,-.75,1.15,.45,0,34,.18),A=[],spr=[SHO],focus=1.2,push=.12)
S('w04+-.05','nyc_n',K(.5,-1.0,2.6,.6,0,38,.35),K(1.5,-1.0,1.5,.45,0,36,.15),A=[a('you_s',-1.2,-.9,mood='scared',T=.6,watchon=0)],spr=[WD],focus=2.)
S('w04~Mia','nyc_n',K(3.6,-.6,7.4,1.5,4,34,1.0),A=[a('mia',3.4,-.6,mood='sad',pose='crouch',d=1,T=.4),a('you_s',-.6,-3.2,mood='scared',back=1,T=.5,watchon=0)],spr=[SHO],cars=[RC(3.,18,11)]+NC,ov=lights(0,3.,1000))
S('w05+-.05','nyc_n',CU(-1.2,-.9,dist=1.5),A=[a('you_s',-1.2,-.9,mood='scared',T=.6,watchon=0,keys=[('w05@.55',dict(mood='focus'))])],push=.14)
S('w06+-.1','nyc_n',K(.6,-.9,3.2,1.4,0,38,1.35),A=[a('you_s',-1.2,-.9,mood='scared',pose='shout',mv=[(0.,-1.2,-.9,'run'),(1.6,3.0,-.8,'run')],watchon=0)],hand=.04,path=[(0.,K(-.9,-.9,2.6,1.4,0,38,1.4)),(1.6,K(2.7,-.9,2.8,1.4,0,38,1.35))],lin=1)
S('w06$+.12','nyc_n',CU(3.4,-.6,dist=1.6),A=[a('mia',3.4,-.6,mood='wow',d=-1,T=.6)],ov=lights(-.4,.7,960))
S('w06$+.55','nyc_n',K(5,.4,6.8,1.2,0,40,1.2),A=[a('mia',3.4,-.6,mood='scared',pose='held',d=-1,mv=[(.28,3.4,-.6),(.7,7.0,-.7,'run')],keepd=1),a('you_s',1.4,-.6,mood='focus',pose='grab',mv=[(0.,.9,-.6,'run'),(.28,2.8,-.6,'run'),(.7,6.4,-.7,'run')],watchon=0)],cars=[car('red',3.4,20,0,to=[(.62,3.4,2.5,0),(.95,3.0,-14,0)])]+NC,shake=[(.6,.13)],hand=.02)
S('w06$+1.42','nyc_n',K(7.4,-1.1,2.8,.9,0,38,.6,0,.15),A=[a('you_s',7.0,-1.0,.15,mood='closed',pose='hug',kneel=1,sit=0,T=.6,watchon=0),a('mia',7.55,-1.05,.15,d=-1,mood='closed',pose='hugged',T=.6)],push=.06) if 0 else S('w06$+1.42','nyc_n',K(7.4,-1.1,3.2,1.4,0,38,1.3,0,.15),K(7.4,-1.1,2.4,1.45,0,38,1.4,0,.15),A=[a('you_s',7.05,-1.0,.15,mood='closed',pose='hug',T=.6,watchon=0),a('mia',7.55,-1.05,.15,d=-1,mood='closed',pose='hugged',T=.6)],cars=NC)
S('w08+-.05','nyc_n',K(-1.2,-1,6.6,1.6,0,40,1.0),A=[],cars=[car('red',-1.2,14,0,to=[(.5,-1.2,2.4,0),(9.,-1.2,2.2,0)])],spr=[HDC(-1.2,-.2,0,mv=[(0.,-1.2,-.2,0),(.5,-1.2,-.2,0),(.75,-1.0,-1.4,0)]),sp(hotdog,0,0,0,r=(20,20,20,20),mv=[(.5,-1.2,-.4,1),(1.2,.6,-1.6,.05)],arc=1.2,show=(.5,9.)),sp(hotdog,0,0,0,r=(20,20,20,20),mv=[(.5,-1.2,-.4,1),(1.1,-2.8,-1.4,.05)],arc=1.4,show=(.5,9.))],shake=[(.5,.2)],focus=6)
def crush(c,t):
    c.drawRect(sk.Rect.MakeWH(1920,1080),P_('22284a'));p=Pen(c,1);r=random.Random(3)
    for i in range(40):x=r.random()*1920;y=r.random()*1080;q=(t*1.6+r.random())%1;c.drawOval(sk.Rect.MakeLTRB(x-50*q,y-18*q,x+50*q,y+18*q),P_('%02x8fa8e0'%int(100*(1-q)),3))
    x=2600-3600*cl(t/.95);cr=x<960;c.save();c.translate(960,620);c.scale(1,.62 if not cr else .5);watch_big(c,0,0,230,cr,None,1,t if not cr else 0,0);c.restore()
    if cr:
        for i in range(11):a_=i*.6;c.drawPath(path([(960,620),(960+110*cos(a_),620+60*sin(a_)),(960+230*cos(a_+.2),620+120*sin(a_+.2))],False),P_('ff2a1744',5))
        for i in range(9):a_=i*.75+.3;u=cl((t-.6)/.4);p.oval(960+(250+240*u)*cos(a_),620+(140+120*u)*sin(a_),12,12,'d9a441',4)
    if x>-700:p.oval(x,380,420,420,'2a2438',14);p.oval(x,380,250,250,'a9b1bd',9);[c.drawLine(x,380,x+240*cos(x/420+i*1.256),380+240*sin(x/420+i*1.256),P_('5a5668',26)) for i in range(5)]
S('w08~En rou','nyc_n',CU(0,0),A=[],ov=crush,shake=[(.4,.06)])
YM=lambda **k:[a('you_s',k.get('yx',8.15),-1.0,.15,d=-1,mood=k.get('y','cry'),pose=k.get('yp','idle'),T=.7,keys=k.get('yk',()),watchon=0),a('mia',7.0,-1.0,.15,d=1,mood=k.get('m','wow'),pose=k.get('mp','idle'),T=.7,keys=k.get('mk',()))]
Y2=lambda d=2.8:K(7.55,-1,d,1.5,0,36,1.4,0,.15);YA=lambda d=1.6:CU(8.05,-1,z=.15,dist=d);MA_=lambda d=1.6:CU(7.1,-1,z=.15,dist=d)
S('w09+-.08','nyc_n',MA_(1.7),A=YM(),push=.08);S('w10+-.1','nyc_n',YA(1.5),A=YM(y='cry'),push=.08);S('w11+-.05','nyc_n',Y2(2.6),Y2(4.2),A=YM(y='cry',m='love'),cars=NC)
# ---- the truth
S('j01+-.08','nyc_n',YA(1.9),A=YM(y='worried',yp='talk2'),push=.08);S('j01~J\'ai','nyc_n',Y2(2.7),A=YM(y='worried',yp='talk',m='dry',mp='cross'));S('j01~J\'ai rec#2','nyc_n',YA(1.5),A=YM(y='sad'),push=.08)
S('j02+-.1','nyc_n',MA_(1.6),A=YM(m='happy'),push=.06);S('j03+-.06','nyc_n',YA(1.4),A=YM(y='wow'),push=.12);S('j04+-.08','nyc_n',MA_(1.7),A=YM(m='smug',mp='pointup'),push=.08)
S('j05+-.05','nyc_n',Y2(2.6),A=YM(y='worried',yp='face',m='smug',mp='cross'));S('j06+-.08','nyc_n',MA_(1.6),A=YM(m='love',mp='belly'),push=.08);S('j07+-.08','nyc_n',YA(1.6),A=YM(y='love'),push=.08)
S('j08+-.05','nyc_n',YA(1.5),A=YM(y='love'),push=.06);S('j08~Tu les','nyc_n',MA_(1.45),A=YM(m='love',mk=[(1.2,dict(mood='cry'))]),push=.08)
S('j09+-.12','nyc_n',MA_(1.35),A=YM(m='joy'),push=.05);S('j09$+.12','nyc_n',YA(1.4),A=YM(y='wow',yk=[(.45,dict(mood='cry'))]),push=.05)
S('j10+-.05','nyc_n',Y2(2.4),K(7.55,-1,5.2,2.2,0,38,1.5,0,.15),A=[a('you_s',7.95,-1.02,.15,d=-1,mood='cry',pose='hug',T=.6,watchon=0),a('mia',7.4,-1.0,.15,mood='closed',pose='hugged',T=.6)],cars=NC)
DAD=lambda x=5.2,**k:a('dad',x,-1.0,k.get('z',0),mood=k.get('m','angry'),pose=k.get('p','shout'),T=.6,keys=k.get('fk',()),mv=k.get('mv'),d=k.get('d',1),tears=k.get('tr'))
GER=lambda x,y=-1.1,z=0,**k:sp(pig(0,0,1,1.5,hat=1),x,y,z,r=(50,90,50,10),**k)
S('j11+-.08','nyc_n',K(4.8,-1,3.0,1.4,0,38,1.35),A=[DAD(mv=[(0.,2.2,-1.0,'run'),(.55,4.8,-1.0,'run')])],shake=[(0.,.05)],hand=.03)
S('j12+-.05','nyc_n',K(5.6,-1,5.2,1.5,0,38,1.1),K(5.2,-1,3.6,1.2,0,38,1.0),A=[DAD(4.8,p='hips'),*YM(y='worried',m='wow')],spr=[GER(5.45)]);S('j12~Avec','nyc_n',K(5.45,-1.1,1.4,.5,0,36,.28),A=[DAD(4.75,p='idle')],spr=[GER(5.45)],focus=1.4,push=.1)
S('j13+-.08','nyc_n',CU(4.8,-1,dist=1.6,h=1.6),A=[DAD(4.8,m='cry',p='heart',tr=1)],spr=[],push=.08);S('j13$+.12','nyc_n',K(6.6,-1,3.8,1.5,0,40,1.3),K(6.6,-1,8,3.4,0,40,1.8),A=[DAD(6.3,m='closed',p='hug'),a('you_s',7.55,-1.02,.15,d=-1,mood='joy',pose='hugged',T=.6,watchon=0),a('mia',6.95,-.85,.15,mood='joy',pose='hugged',T=.6)],spr=[GER(5.6)],cars=NC,fx=dict(fade=lambda t,u:cl((u-.75)*4)))
# ================= 17 ONLY FORWARDS
def TBL(t0=0):
    def f(c,t):
        p=Pen(c,1);q=path([(-150,-92),(150,-92),(150,-84),(-150,-84)]);p.fill(q,'2aa5a0',2);q=path([(-146,-84),(146,-84),(146,-24),(-146,-24)]);p.fill(q,'1f8a88',2);p.cel(q,20);p.rr(-100,-78,200,46,5,'fff3d2',2);tag(c,'VIDE-GRENIER',0,-46,24,'c93a34','PermanentMarker-Regular');[p.rr(x,-24,7,24,1,'5a3a2a',1.6) for x in(-140,133)]
        for i,(n,x) in enumerate((('lamp',-120),('mug',-84),('violin',-44),('box',96),('cup',128))):c.save();c.translate(x,-98 if n!='lamp' else -105);rig.prop(p,n,0,0,0,1.1);c.restore()
    return f
TB=[sp(TBL(),0,2.35,.15,r=(170,160,170,10),sh=1.4)]
SEL=lambda **k:[a('you_l',-.75,2.8,.15,mood=k.get('y','happy'),pose=k.get('yp','idle'),T=.6,keys=k.get('yk',()),watchon=0),a('mia_l',.75,2.8,.15,d=-1,mood=k.get('m','happy'),pose=k.get('mp','idle'),T=.6,keys=k.get('mk',()))]
BB=lambda x=0.0,**k:a('baby',x,1.75,.15,mood=k.get('b','happy'),pose=k.get('bp','idle'),T=k.get('T',.5),keys=k.get('bk',()),d=1)
S('l01+-.1','brook',K(0,2.4,11,3.0,-8,38,2.2),K(0,2.4,5.6,1.7,-2,38,1.35),A=SEL()+[BB(),a('x3',4.2,2.3,.15,d=-1,mood='happy'),a('x6',-4.4,2.4,.15,mood='happy')],spr=TB,fx=dict(fade=lambda t,u:1-cl(t/.4)))
S('l02+-.06','office',K(-2.0,7.2,3.2,1.5,0,36,1.4),A=[a('kevin_l',-1.75,7.7,mood='joy',pose='up',T=.6,hop=.2),a('linda',-3.0,7.4,mood='dry',pose='clap',T=.6)],**D('chart'))
S('l02~Rico','nyc',K(5.6,-1,4.0,1.4,0,38,1.3),A=[a('rico_l',6.6,-.6,d=-1,mood='joy',pose='offer',T=.6),a('lady',4.5,-1,mood='dry',pose='idle',T=.7)],spr=[HDC(6.0,-1.0,0),sp(hotdog,5.98,-.95,1.28,r=(20,20,20,20))],cars=[],dyn=DAY['dyn'])
S('l02~Et Vic','apt',K(0,2,4.0,1.4,0,36,1.1),K(0,2,3.2,1.3,0,36,1.1),A=[a('victor',.55,2.35,d=-1,sit=1,mood='happy',pose='table',T=.7),a('old',-.55,2.35,sit=1,mood='joy',pose='table',T=.7)],spr=[sp(pr('cake',1.5),0,1.05,.46,r=(50,60,50,10)),sp(lambda c,t:[Pen(c).oval(9*sin(i*2+t)+i*3-9,-20-((t*30+i*22)%80),7+((t*30+i*22)%80)*.12,6+((t*30+i*22)%80)*.1,'%02x5a5468'%int(130*(1-((t*30+i*22)%80)/80))) for i in range(5)],0,1.0,.7,r=(60,140,60,10))])
S('l02~Ils n','apt',CU(.55,2.35,sit=1,dist=1.7,dx=-.2,h=1.55),A=[a('victor',.55,2.35,d=-1,sit=1,mood='joy',pose='table',T=.7),a('old',-.55,2.35,sit=1,mood='joy',pose='clap',T=.7)],push=.08)
S('l03+-.06','brook',K(0,1.75,3.2,.95,0,36,.95),K(0,1.75,1.9,.9,0,36,.88),A=[BB(b='happy')]+SEL(),spr=TB)
S('l04+-.12','brook',K(0,1.75,1.55,.95,0,36,.95),A=[BB(b='joy',bp='up')],spr=TB,push=.1)
S('l04$+.08','brook',K(0,2.8,2.7,1.6,0,36,1.5),A=SEL(y='wow',m='wow',yk=[('l05@.45',dict(d=1,mood='dry'))],mk=[('l05@.45',dict(d=-1,mood='dry'))]),spr=TB,push=.08)
BO=lambda **k:a('boss',2.0,1.9,.15,d=-1,mood=k.get('b','normal'),pose=k.get('bp','offer'),T=.6,keys=k.get('bk',()),props=k.get('p',{}),**k.get('ba',{}))
BCU=lambda d=1.9:CU(1.95,1.9,z=.15,dist=d,h=1.45)
S('l06+-.08','brook',K(.7,2.4,3.4,1.5,0,38,1.35,0,.15),A=SEL(y='happy')+[BO(p={'F':'watch'})],spr=TB)
S('l07+-.08','brook',CU(-.7,2.8,z=.15,dist=1.8),A=SEL(y='love'),spr=TB,push=.08)
S('l08+-.05','brook',BCU(2.1),A=[BO(bp='hold',p={'F':'wallet'})]);S('l09+-.06','brook',BCU(1.7),A=[BO(bp='hold',p={'F':'money'},b='focus',bk=[('l09~plus',dict(mood='calc',pose='calc',props={}))],ba=dict(calc=('5 + 5','l09~plus')))],push=.14)
S('l10+-.06','brook',K(-.1,2.8,1.9,1.6,0,36,1.55,0,.1),A=SEL(y='scared',yp='stop',m='scared',mp='headgrab'),spr=TB,push=.12,shake=[(0.,.04)])
RW('l10$+.05','l06','l10$')
S('l11+-.05','brook',K(.7,2.4,3.4,1.5,0,38,1.35,0,.15),A=SEL(y='happy')+[BO(p={'F':'watch'})],spr=TB)
S('l12+-.1','nyc',None,A=[],cars=[car('blue',4.7,30,pi),car('taxi',-3.6,44,0,to=[(8.,-3.6,-10)])],dyn=CLK(lambda t:sod(8,42,0)+(t-T('l12'))),path=[(0.,((0,20,12),(0,70,16),40,0)),('l12$',((0,43,22.4),(0,70,21.6),36,0)),('l12$+3.2',((0,45,22.6),(0,70,21.6),36,0))],ov=lambda c,t:title(c,t,.4,T('l12$')-T('l12')+2.6),fx=dict(fade=lambda t,u:cl((u-.88)*9)),dof=.4)
for s_ in SH:
    if s_['set']=='nyc_n' and 'dyn' not in s_['o'] and 'rew' not in s_['o']:s_['o']['dyn']=NCLK
SH.sort(key=lambda s:s['t'])
