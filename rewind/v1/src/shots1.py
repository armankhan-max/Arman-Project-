"""Shots, part 1: sections 1-6 + all 2D props."""
from show import *
P_=rig.P;Pen=rig.Pen;path=rig.path;KK='ff2a1744'
IMG={}
def img(p):
    if p not in IMG:IMG[p]=sk.Image.open(p)
    return IMG[p]
# ---------- dynamic quads
def clock(hms,ap='AM'):
    """hms: fn(t)->seconds of the day"""
    def f(c,w,h,t):
        c.clear(C('140f24'));s=hms(t);H=int(s//3600)%12 or 12;M=int(s//60)%60
        for i in range(0,w,16):c.drawLine(i,0,i,h,sk.Paint(Color=C('18ffffff')))
        col='ff4a3a';text(c,'%d:%02d'%(H,M),w*.5,h*.80,h*.80,col,'ArchivoBlack-Regular');text(c,'%02d'%int(s%60),w*.955,h*.93,h*.2,'ffb14a','ArchivoBlack-Regular',1);text(c,ap,w*.955,h*.25,h*.17,'ffb14a','ArchivoBlack-Regular',1)
    return (f,(1180,620),1.5)
CLK=lambda b:{'clock':clock(b)}
def watch_big(c,x,y,r,red,left,frac,t,arm=1,label=None,slv='d8322f'):
    """hero close-up of the watch"""
    p=Pen(c);c.save();c.translate(x,y);c.scale(r/100,r/100)
    if arm:
        c.save();c.rotate(-14);p.fill(path([(-520,-78),(-120,-84),(150,-70),(330,-58),(330,66),(150,76),(-120,86),(-520,96)],sm=.4),'fdf3ea',6,'e3cbd2',(8,-10));p.fill(path([(-560,-120),(-215,-104),(-205,0),(-215,112),(-560,140)],sm=.3),slv,6,rig.dk(slv,.7),(8,-10));[p.line([(-235-i*62,-104),(-250-i*62,0),(-238-i*62,112)],rig.dk(slv,.7),5) for i in range(4 if slv=='d8322f' else 0)]
        for k,(yy,l) in enumerate(((-34,96),(-8,112),(18,104),(42,82))):p.fill(path([(310,yy-15),(320+l,yy-13),(330+l,yy),(320+l,yy+13),(310,yy+14)],sm=.7),'fdf3ea',5,'e3cbd2',(4,-4))
        p.fill(path([(200,-62),(250,-112),(292,-132),(306,-112),(276,-70),(250,-40)],sm=.8),'fdf3ea',5,'e3cbd2',(4,-4));c.restore()
    p.fill(path([(-42,-170),(42,-170),(48,-80),(48,80),(42,170),(-42,170),(-48,80),(-48,-80)]),'7a4630',5,'53301f',(5,-4))
    for yy in(-150,-132,132,150):c.drawLine(-32,yy,32,yy,P_('c8905a',2.4))
    p.rr(100,-11,20,22,5,'d9a441',4);p.oval(0,0,104,104,'d9a441',5);p.oval(4,-5,96,95,'f2c65c');p.oval(0,0,84,84,'fff6df',3)
    for i in range(60):
        q=i*pi/30;L=8 if i%5 else 15;c.drawLine(80*sin(q),-80*cos(q),(80-L)*sin(q),-(80-L)*cos(q),P_('5a4636',1.4 if i%5 else 3.2))
    col='e23b36' if red else '35b86b';c.drawArc(sk.Rect.MakeLTRB(-58,-58,58,58),-90,360,False,P_('26'+col,13));c.drawArc(sk.Rect.MakeLTRB(-58,-58,58,58),-90,max(1,360*frac),False,P_(col,13,0))
    if label is None and left is not None:label='%d:%02d'%(int(left)//60,int(left)%60)
    if label:text(c,label,0,13,36 if len(label)<5 else 30,col)
    else:
        q=-t*1.2;c.drawLine(0,0,42*sin(q),-42*cos(q),P_('2a1744',5));c.drawLine(0,0,28*sin(q/12+2),-28*cos(q/12+2),P_('2a1744',7))
    if not label:p.oval(0,0,6,6,'d9a441',2)
    c.drawArc(sk.Rect.MakeLTRB(-74,-74,74,74),200,50,False,P_('80ffffff',7));c.restore()
def dimbg(c,al=120):c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Color=C('%02x140c26'%al)))
def watch_ov(red,l0,l1,dur,full,x=1010,y=560,r=250,label=None,slv='d8322f'):
    def f(c,t):
        u=sm(t/.28);dimbg(c,int(110*u));left=lerp(l0,l1,cl(t/dur));watch_big(c,x,y+(1-u)*700,r*(1+.02*sin(t*2)),red(t) if callable(red) else red,left if (red(t) if callable(red) else red) else None,left/full if (red(t) if callable(red) else red) else 1,t,1,label,slv)
    return f
def pop(c,t,t0,x,y):
    u=cl((t-t0)/.22);k=1+.25*sin(u*pi) if u<1 else 1;c.translate(x,y);c.scale(max(.01,u*k),max(.01,u*k))
def title(c,t,t0,t1):
    if not t0<t<t1:return
    al=sm((t-t0)/.35)*sm((t1-t)/.35);y=880+30*(1-al)
    for i,(s,z,col,f) in enumerate((('WHAT IF YOU COULD GO BACK',62,'ffffff','ArchivoBlack-Regular'),('5 MINUTES IN TIME?',118,'ffd23f','ArchivoBlack-Regular'))):
        F=font(f,z);w=F.measureText(s);yy=y+i*112;b=sk.TextBlob.MakeFromString(s,F)
        q=sk.Paint(Color=C('%02x1c1030'%int(255*al)),AntiAlias=True,Style=sk.Paint.kStroke_Style,StrokeWidth=z*.2,StrokeJoin=sk.Paint.kRound_Join);c.drawTextBlob(b,960-w/2,yy+5,q);c.drawTextBlob(b,960-w/2,yy,sk.Paint(Color=C('%02x'%int(255*al)+col),AntiAlias=True))
# ---------- sprites (cm units, origin = ground / anchor)
def tag(c,s,x,y,z,col,f='ArchivoBlack-Regular',al=.5):text(c,s,x,y,z,col,f,al)
def bowl(fill):
    def f(c,t):
        v=fill(t) if callable(fill) else fill;p=Pen(c)
        for i in range(int(34*v)):
            r=random.Random(i);x=r.uniform(-17,17);y=-15-r.random()*13*v*(1-abs(x)/22);p.oval(x,y,4,3.6,'fff3c9',.9);p.oval(x+1,y-1,1.6,1.4,'ffffff')
        p.fill(path([(-23,-15),(23,-15),(15,0),(-15,0)],sm=.25),'d8322f',1.5,'99242f');[c.drawLine(-14+i*9,-14,-10+i*6.6,-1,P_('fff3c9',2.6)) for i in range(4)]
    return f
def dogs(walk=0,shoes=4,d=1,s=1.5):return lambda c,t:rig.dog(c,t,d,s,walk,shoes)
def pig(bagel=0,fly=0,d=1,s=1.4,mood=0):return lambda c,t:rig.pigeon(c,t,bagel,fly,d,s,mood)
def pr(n,s=1,a_=0):return lambda c,t:rig.prop(Pen(c),n,0,0,a_(t) if callable(a_) else a_,s)
def speech(s,z=20,col='2a1744',w=None,d=1,bg='ffffff'):
    def f(c,t):
        c.save();pop(c,t,0,0,0);F=font('ArchivoBlack-Regular',z);W_=(w or F.measureText(s)+z*1.6);p=Pen(c);p.fill(path([(d*W_*.2,-z*.4),(d*W_*.34,-z*.4),(d*W_*.42,z*.7)]),bg,1.6);p.rr(-W_/2,-z*2,W_,z*1.7,z*.6,bg,1.6);c.drawPath(path([(d*W_*.21,-z*.6),(d*W_*.33,-z*.6),(d*W_*.40,z*.4)]),P_(bg));tag(c,s,0,-z*.8,z,col);c.restore()
    return f
def laptop(c,t):p=Pen(c);p.fill(path([(-18,0),(18,0),(15,-22),(-15,-22)]),'3a3550',1.4);p.oval(0,-11,2,2,'8fd6ff');p.rr(-21,-1,42,3,1,'a9b1bd',1.2)
def chess(c,t,n=0):
    p=Pen(c);p.fill(path([(-26,0),(26,0),(20,-72),(-20,-72)]),'a9a3b0',1.6,'858096');p.rr(-62,-80,124,9,3,'c9c4cf',1.6)
    p.rr(-34,-84,68,4.6,1,'5a3a2a',1.2);[c.drawRect(sk.Rect.MakeXYWH(-32+i*8,-83.4,8,3.4),P_('f3e6c8' if i%2 else '7a4a32')) for i in range(8)]
    r=random.Random(5+n)
    for i in range(9-n%5):
        x=-29+r.random()*58;h=r.choice([8,10,13]);w=x<0;co='f7f0e2' if w else '3a2f4a';p.fill(path([(x-3,-84),(x+3,-84),(x+1.4,-84-h*.6),(x-1.4,-84-h*.6)]),co,.9);p.oval(x,-84-h*.75,2.4,2.4,co,.9)
def clocktime(v):
    m=int(v//60);return '%d:%02d'%((m//60)%12 or 12,m%60)
def cups(ball=None):
    def f(c,t):
        p=Pen(c);p.fill(path([(-62,0),(-56,0),(-40,-74),(-46,-74)]),'7a4a32',1.4);p.fill(path([(62,0),(56,0),(40,-74),(46,-74)]),'7a4a32',1.4);p.fill(path([(-66,-74),(66,-74),(66,-50),(-66,-50)]),'1f8a88',1.6,'17565f');p.rr(-70,-80,140,7,2,'2aa5a0',1.6);tag(c,'EASY MONEY',0,-56,13,'ffe9a8','PermanentMarker-Regular')
        q=t*5
        for i in range(3):
            x=(-34+34*i) if ball is not None or t>1.6 else 34*sin(q+i*2.094);lift=(16*sm(cl((t-.25)/.25)) if ball==i else 0);p.fill(path([(x-10,-80-lift),(x+10,-80-lift),(x+7,-102-lift),(x-7,-102-lift)],sm=.15),'e0343f',1.5,'99242f');c.drawLine(x-8.6,-88-lift,x+8.6,-88-lift,P_('ffd35a',1.8))
    return f
def lotto(hl=0):
    def f(c,t):
        p=Pen(c);p.rr(-95,-150,190,150,6,'fff6df',2);p.rr(-95,-150,190,38,6,'e0343f',0);tag(c,'LOTTO',0,-121,30,'ffffff');[p.oval(-70+i*28,-82,12.4,12.4,'ffd23f',1.5) or tag(c,str(n),-70+i*28,-76.5,15,'2a1744') for i,n in enumerate((4,8,15,16,23,42))]
        tag(c,'JACKPOT  $212,000,000',0,-48,13,'1f8a88');p.rr(-62,-40,124,30,5,'2a1744' if not hl or sin(t*9)>0 else 'e0343f',1.5);tag(c,'DRAW: 12:00',0,-19,18,'ffd23f')
    return f
def hotdog(c,t):p=Pen(c);p.fill(path([(-11,-4),(11,-4),(10,3),(-10,3)],sm=.8),'e0a050',1.2);p.limb([(-12,-5),(12,-5)],4.6,'c0502f');p.line([(-9,-6),(-5,-4.4),(-1,-6.4),(3,-4.4),(7,-6.4)],'ffd23f',1.4)
def ballspr(c,t):c.save();c.rotate(t*400);c.translate(0,10);rig.prop(Pen(c),'ball',0,0);c.restore()
def person(*q,**k):return a(*q,**k)
# ================= 1. COLD OPEN: ONE unbroken camera move, no cuts, a01 -> rewind end
Y0=T('a04@.35');sod=lambda h,m,s:h*3600+m*60+s
clkA=lambda t:sod(8,47,0)+min(t,30)*1.0
CAR0=[(T('a03')-1.5,-.1,66),(T('a03@.4'),0,34),(T('a03@.75'),.08,17),(T('a03$'),.1,8.2),(T('a04$')+.02,.1,3.0)]
taxi=car('taxi',-.1,69,0,to=CAR0)
B1=dict(cars=[taxi,car('blue',4.7,30,pi),car('white',-4.9,44,0),car('red',5.0,48,pi)],
 A=[a('you',-.62,0,pose='phone',mood='normal',T=.35,props={'F':'phoneb'},gaze=(.4,1),keys=[('a02@.9',dict(mood='happy')),('a04+-.55' if 0 else 'a03$+-.35',dict(mood='wow',T=.1,props={},gaze=(1,0))),('a04+-.02',dict(pose='shout',mood='scared',gaze=(0,0)))]),
    a('mia',.72,.05,d=-1,mood='happy',keys=[('a02+-.1',dict(pose='wave',mood='joy')),('a02$',dict(pose='hips',mood='happy')),('a04',dict(mood='wow',pose='headgrab'))]),
    a('x1',-9,9,.15,mv=[(0.,-9.2,14),(14.,-8.6,-6)],keepd=1),a('x2',9.0,3,.15,mv=[(0.,9.3,-3),(14.,8.8,12)],back=1,keepd=1),a('x4',9.8,20,.15,mv=[(0.,9.8,24),(14.,9.2,8)],keepd=1),a('x3',-10,2,.15,mood='happy',pose='phone',props={'F':'phoneb'})])
def ov1(c,t):title(c,t,.55,T('a01$')+.25)
S('a01+-9','nyc',None,A=B1['A'],cars=B1['cars'],dyn=CLK(clkA),ov=ov1,path=[(0.,((0,45.5,22.6),(0,70,21.6),36,0)),(T('a01@.8'),((0,41.5,22.4),(0,70,21.6),36,0)),(T('a02+-.1'),((.6,2,7.6),(0,40,6),40,0)),(T('a02@.6'),((.5,-5.4,1.7),(.1,3,1.5),36,0)),(T('a03@.35'),((-.9,-3.0,1.62),(-.2,0,1.5),36,0)),(T('a03@.62'),((.35,-3.0,1.6),(.1,0,1.5),36,0)),(T('a03$'),((.02,-3.7,1.45),(.05,1,1.42),38,0)),(T('a04@.3'),((-.35,-2.15,1.5),(-.45,0,1.58),40,0)),(T('a04$')+.3,((-.2,-2.3,1.4),(-.3,0,1.6),42,0))],shake=[('a04',.05)],hand=.012,dof=.42)
SH[-1]['t']=0
S('a04$+.12','nyc',None,rew=(0.0 if 0 else 'a01+-.3','a04$+.1'),A=[])
# ================= 2
clkB=lambda t:sod(8,42,3)+(t-T('b01')+1)*1.0
S('a04$+2.0','nyc',None,A=[a('you',-.55,0,pose='watch',mood='wow',T=.3,keys=[('b01@.5',dict(pose='idle',mood='worried'))]),a('mia',.62,.05,d=-1,mood='happy',keys=[('b02+-.1',dict(pose='wave',mood='joy'))])]+B1['A'][2:],cars=[car('blue',4.7,30,pi),car('white',-4.9,60,0)],dyn=CLK(clkB),dof=.5,path=[(0.,((0,45.5,22.8),(0,70,22.6),36,0)),('b01@.25',((0,43.5,22.6),(0,70,22.6),36,0)),('b01@.62',((.3,-1,5),(0,30,4),40,0)),('b01$',((.2,-4.2,1.6),(.05,3,1.45),36,0)),('b02$',((.35,-3.5,1.55),(.2,3,1.45),36,0))])
S('b03+-.1','nyc',CU(-.55,0,yaw=12,dx=.15),A=[a('you',-.55,0,mood='scared',pose='stop',T=.7,sweat=1),a('mia',.62,.3,d=-1,mood='happy')],dyn=CLK(clkB),shake=[(0.,.02)])
S('b04+-.1','nyc',MS(.4,0,dist=3.0),A=[a('you',-.65,.1,pose='point',mood='worried',sweat=1),a('mia',.62,0,d=-1,pose='hips',mood='dry')],dyn=CLK(clkB))
S('b04@.75','nyc',K(.6,-.2,1.5,.55,0,38,.32),A=[a('you',-.65,.1),a('mia',.62,0,d=-1,pose='hips',mood='dry')])
S('b05+-.05','nyc',K(-3.2,1,8.5,1.1,8,42,1.5),K(-3.0,1,7.4,1.0,6,42,1.4),A=[a('you',-7.4,.4,.15,pose='grab',mood='scared',mv=[(0.,-4.6,.3,'run'),(.9,-7.9,.4,'run')],keepd=1,d=1),a('mia',-7,.4,.15,mood='wow',d=-1,mv=[(0.,-3.6,.35,'run'),(.9,-6.9,.45,'run')],keepd=1)],cars=[car('taxi',0,75,0,to=[('b05$',0,14),('b05$+.62',0,-16)])],dyn=CLK(clkB),shake=[('b05$+.25',.10)])
S('b06+-.12','nyc',MS(-7.4,.4,z=.15,dist=2.9,yaw=8),A=[a('you',-7.9,.4,.15,mood='dry',T=.2,sweat=1),a('mia',-6.8,.45,.15,d=-1,pose='headgrab',mood='wow',keys=[('b06@.5',dict(pose='point',d=1))])],dyn=CLK(clkB))
S('b07+-.1','nyc',CU(-7.9,.4,z=.15,yaw=-6,dist=1.9,dx=.12),A=[a('you',-7.9,.4,.15,mood='dry',T=.4,still=1),a('mia',-6.75,.8,.15,d=1,pose='idle',mood='wow',back=0)],push=.12)
S('b07$+.35','nyc',K(-7.9,.4,1.5,1.5,0,36,1.4),A=[a('you',-7.9,.4,.15,pose='watch',mood='worried')],ov=watch_ov(True,284,281.5,2.5,300))
# ================= 3 YARD SALE + COUCH
S('c01+-.45','brook',K(-1,3,13,3.4,-8,38,2.6),K(-1,3,8.5,2.0,-2,38,1.7),A=[a('mia',-3.4,1.75,.15,pose='talk2',mood='angry'),a('x4',-2.1,3.35,.15,pose='cross',mood='dry',d=-1),a('you',-1.2,1.6,.15,mood='dry'),a('old',.5,3.5,.15,mood='happy',d=-1),a('x3',4.0,2.3,.15,mood='normal',mv=[(0.,8,1.5),(6.,4.4,2.3)])],fx=dict(fade=lambda t,u:1-cl(t/.5)))
S('c02+-.05','brook',MS(-3.0,2.2,z=.15,dist=3.6),A=[a('mia',-3.75,1.8,.15,pose='offer',mood='angry',props={'F':'lamp'},T=.8),a('x4',-2.2,3.35,.15,pose='cross',mood='dry',d=-1,T=.8)])
S('c02@.6','brook',CU(-3.0,1.8,z=.15,dist=1.5,h=1.35),A=[a('mia',-3.75,1.9,.15,pose='offer',mood='angry',props={'F':'lamp'},T=.8)])
S('c02b+-.08','brook',CU(-3.6,1.8,z=.15,dist=2.0,yaw=10,dx=.2),A=[a('mia',-3.75,1.8,.15,pose='talk2',mood='angry',T=.6),a('x4',-2.3,3.35,.15,pose='shrug',mood='closed',d=-1)])
S('c02c+-.05','brook',K(-.4,2.2,5.6,1.6,10,36,1.3),K(-.2,2.4,4.2,1.5,4,36,1.3),A=[a('you',.0,1.7,.15,mood='normal',mv=[(0.,-2.6,1.5),('c02c@.85',-1.0,1.75)]),a('old',.5,3.55,.15,mood='closed',d=-1),a('mia',-3.9,1.8,.15,pose='talk2',mood='angry')])
S('c03+-.08','brook',MS(-.2,2.4,z=.15,dist=3.1),A=[a('you',-1.0,1.8,.15,pose='offer',props={'F':'watch'},T=.8,mood='normal'),a('old',.5,3.5,.15,d=-1,mood='closed',T=.6)])
S('c04+-.08','brook',CU(.5,3.5,z=.15,dist=2.0,yaw=6,dx=-.12),A=[a('old',.5,3.5,.15,d=-1,mood='closed',T=.6,keys=[('c04',dict(mood='happy')),('c04$+.1',dict(mood='smug'))]),a('you',-1.0,1.8,.15)],push=.12)
def engraved(c,t):
    dimbg(c,130);u=sm(t/.3);p=Pen(c);c.save();c.translate(960,540+(1-u)*600);c.rotate(-8+2*sin(t));p.fill(path([(-110,-520),(110,-520),(120,-190),(120,190),(110,520),(-110,520),(-120,190),(-120,-190)]),'7a4630',9,'53301f',(9,-7));p.oval(0,0,300,300,'d9a441',10);p.oval(10,-12,276,274,'f2c65c');p.oval(0,0,236,236,'e4b34e',3);k=cl((t-.9)/.6);q=sk.Paint(Color=C('%02x6b451a'%int(255*k)),AntiAlias=True);F=font('Kalam-Bold',128);w=F.measureText('Rewind');c.drawString('Rewind',-w/2,40,F,q);[p.oval(265*cos(i*pi/3),265*sin(i*pi/3),13,13,'a8742c',3) for i in range(6)];c.drawArc(sk.Rect.MakeLTRB(-268,-268,268,268),200,48,False,P_('90ffffff',18));c.restore()
S('c05+-.05','brook',MS(-.2,2.4,z=.15,dist=2.7),A=[a('you',-1.0,1.8,.15,pose='offer',props={'F':'money'},T=.8,mood='happy'),a('old',.5,3.5,.15,d=-1,mood='happy',pose='offer')])
S('c05@.2','brook',CU(0,2.4,z=.15),A=[a('old',.5,3.5,.15,d=-1)],ov=engraved)
S('c06+-.08','brook',CU(-1.0,1.8,z=.15,dx=.15),A=[a('you',-1.0,1.8,.15,pose='watch',mood='dry',T=.6),a('old',.5,3.5,.15,d=-1,mood='smug')])
S('c07+-.08','brook',CU(.5,3.5,z=.15,dist=1.7,dx=-.05),A=[a('old',.5,3.5,.15,d=-1,mood='smug',T=.3)],push=.15)
COU=lambda **k:[a('you',-.5,2.35,mood=k.get('y','happy'),sit=1,pose=k.get('yp','table'),T=.4,keys=k.get('yk',())),a('mia',.52,2.35,d=-1,sit=1,mood=k.get('m','happy'),pose=k.get('mp','table'),T=.4,keys=k.get('mk',()))]
TV=dict(tint=(.95,.93,1.0));BW=lambda f:sp(bowl(f),0,1.05,.42,(30,50,30,10))
S('c08+-.6','apt',K(0,2,5.6,1.7,8,36,1.15),K(0,2,4.3,1.35,2,36,1.1),A=COU(yk=[('c08@.62',dict(pose='face',mood='pain')),('c08@.75',dict(pose='table',mood='worried'))],mk=[('c08@.8',dict(mood='joy'))]),spr=[BW(.12)],shake=[('c08@.66',.03)])
S('c09+-.1','apt',CU(-.45,2.35,sit=1,dist=2.2,dx=.2),A=COU(y='normal',m='joy'),spr=[BW(.12)])
S('c09$+.05','apt',None,rew=('c08+.2','c09$'),A=[])
S('c10+-.05','apt',K(0,2,4.4,1.3,0,36,1.05),A=COU(y='wow',m='happy',yk=[('c10@.45',dict(mood='dry'))]),spr=[BW(1)])
S('c10@.5','apt',K(0,1.1,1.5,.95,0,38,.62),A=COU(y='wow'),spr=[BW(1)],push=.12,focus=1.5)
S('c11+-.08','apt',CU(-.4,2.35,sit=1,dist=2.4,dx=.3),A=COU(y='worried'),spr=[BW(1)])
S('c12+-.08','apt',CU(.52,2.35,sit=1,dist=2.2,dx=-.1),A=COU(y='worried',m='dry'),spr=[BW(1)])
S('c13+-.1','apt',K(0,2,3.0,1.3,0,36,1.1),K(0,2,6.2,1.8,-6,36,1.2),A=COU(y='dry',yp='watch',m='joy'),spr=[BW(.9)])
S('c13@.72','apt',CU(-.5,2.35,sit=1,dist=1.7),A=COU(y='smug',yp='watch'),fx=dict(fade=lambda t,u:cl((u-.75)*4)))
# ================= 4 RULES (walk to work)
WK=lambda y0,y1,t0,t1,**k:[a('you',9.0,y0,.15,mood=k.get('y','happy'),mv=[(t0,8.7,y0),(t1,8.7,y1)],keepd=1,d=1,keys=k.get('yk',()),T=.6,fixF=k.get('fix')),a('mia',9.9,y0+.1,.15,mood=k.get('m','happy'),mv=[(t0,9.7,y0+.1),(t1,9.7,y1+.1)],keepd=1,d=-1,T=.6,keys=k.get('mk',()))]
DAY=dict(cars=[car('red',-3.5,40,0,to=[(9.,-3.5,-20)]),car('blue',4.7,-14,pi,to=[(9.,4.7,50)])],dyn=CLK(lambda t:sod(8,51,0)+t))
def fol(y0,y1,t1,dist=4.2,yaw=0,h=1.55,off=0):return dict(path=[(0.,K(9.25+off,y0,dist,h,yaw,36,1.3,0,.15)),(t1,K(9.25+off,y1,dist,h,yaw,36,1.3,0,.15))],lin=1)
S('d01+-.5','nyc',None,A=WK(3,-2.5,0.,9.,y='smug')+[a('x2',10.6,6,.15,mv=[(0.,10.8,0),(9.,10.8,14)],back=1,keepd=1)],**fol(3,-2.5,9.,4.6),**DAY)
S('d02+-.1','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='pointup',mood='happy',T=.4),a('mia',10.1,.6,.15,mood='happy',back=1)],**DAY)
S('d02$+.05','nyc',None,rew=('d01','d02$'),A=[])
S('d03+-.05','nyc',None,A=WK(3,-4,0.,12.,y='smug',mk=[(1.2,dict(mood='joy')),(3.5,dict(mood='happy'))]),**fol(3,-4,12.,3.6,10),**DAY)
S('d04+-.08','nyc',CU(9.7,-1,z=.15,dx=-.1),A=[a('you',8.8,-1,.15,mood='smug',T=.8),a('mia',9.8,-1,.15,d=-1,mood='joy')],**DAY)
S('d05+-.12','nyc',CU(8.9,-1,z=.15,dx=.1),A=[a('you',8.8,-1,.15,pose='pointup',mood='joy',T=.6),a('mia',9.95,-.8,.15,d=-1,mood='wow')],**DAY)
S('d06+-.08','nyc',MS(9.3,-1,z=.15,dist=2.9),A=[a('you',8.8,-1,.15,pose='shrug',mood='smug',T=.6),a('mia',9.8,-1,.15,d=-1,pose='clap',mood='joy')],**DAY)
S('d07+-.05','nyc',CU(9.35,-1,z=.15,dist=2.5),A=[a('you',8.85,-1,.15,mood='smug',T=.6),a('mia',9.75,-1,.15,d=-1,pose='heart',mood='love',keys=[('d07@.6',dict(mood='normal'))])],**DAY)
BG=[a('you',9.1,0,.15,pose='cup',mood='happy',props={'F':'bagel'},T=.5,keys=[('d08@.55',dict(pose='stop',mood='wow',props={})),('d09',dict(pose='shout',mood='angry'))])]
PG=[sp(pig(0,1,-1),10,0,2,mv=[('d08@.2',12.2,.0,3.2),('d08@.55',9.62,0,1.32)],show=('d08@.2','d08@.55')),sp(pig(1,1,1),10,0,2,mv=[('d08@.55',9.62,0,1.32),('d08$+.8',12.4,.6,3.1)],show=('d08@.55','d09$+.3'))]
S('d08+-.05','nyc',MS(9.5,0,z=.15,dist=3.2),A=BG,spr=PG,shake=[('d08@.55',.03)],**DAY)
S('d09+-.1','nyc',MS(9.4,0,z=.15,dist=2.7),A=BG,spr=PG,**DAY)
S('d09$+.05','nyc',None,rew=('d08@.15','d09$'),A=[],lab='-0:10')
S('d10+-.05','nyc',MS(9.4,0,z=.15,dist=3.1),A=[a('you',9.0,0,.15,pose='offer',mood='wow',T=.8,keys=[('d10@.75',dict(pose='cup',mood='happy',props={'F':'bagel'}))])],spr=[sp(pig(1,1,1),10,0,2,mv=[(0.,12.2,.2,3),('d10@.62',9.75,0,1.35)],show=(0.,'d10@.75')),sp(pig(0,1,1),10,0,2,mv=[('d10@.75',9.75,0,1.35),('d10$+.3',12.4,.4,3)],show=('d10@.75','d10$+.5'))],**DAY)
S('d11+-.1','nyc',CU(9,0,z=.15,dist=2.0),A=[a('you',9,0,.15,pose='up',mood='joy',T=.4)],**DAY)
def shake_w(c,t):dimbg(c,110);watch_big(c,1010+14*sin(t*70)*max(0,1-t/.7),560,250,True,None,1,t,1,'MAX 5')
S('d11$+.1','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch',mood='worried')],ov=shake_w,**DAY)
S('d12@.35','nyc',CU(9,0,z=.15,dist=2.0),A=[a('you',9,0,.15,pose='shrug',mood='dry',T=.4,keys=[('d12@.62',dict(pose='think',mood='worried'))])],spr=[],**DAY)
S('d13+-.05','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch',mood='focus')],ov=watch_ov(True,300,287,5,300),**DAY)
S('d13@.42','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch')],ov=watch_ov(True,10,4,4,10),**DAY)
def redgreen(c,t):
    dimbg(c,150);q=T('d13@.86')-T('d13@.7')
    watch_big(c,600,560,190,True,121,.4,t,0)
    if t>q:c.save();pop(c,t,q,1320,560);c.translate(-1320,-560);watch_big(c,1320,560,190,False,None,1,t,0);c.restore()
    tag(c,'WAIT',600,1000,64,'ff6a5a');tag(c,'GO',1320,1000,64,'5fe08a') if t>q else 0
S('d13@.7','nyc',CU(9,0,z=.15),A=[a('you',9,0,.15,pose='watch')],ov=redgreen,**DAY)
S('d14+-.1','nyc',CU(9.0,0,z=.15,dist=2.2),A=[a('you',9,0,.15,pose='watch',mood='worried',T=.2)],push=.25,**DAY)
# ================= 5 SUBWAY
def tunnel(c,w,h,t):
    c.clear(C('141022'));o=(t*900)%400
    for i in range(-1,6):x=i*400-o;R(c,x,h*.3,130,8,'5a5470');R(c,x+40,h*.55,60,14,'ffcf7a',4);R(c,x+220,0,24,h,'241d38')
TUN=dict(dyn={'tunnel':(tunnel,(1500,200),.9)},hand=.022)
SB=lambda **k:[a('you',k.get('yx',-.28),1.42,mood=k.get('y','dry'),pose=k.get('yp','table'),sit=1,T=k.get('yt',.4),keys=k.get('yk',()),props=k.get('ypr',{}))]
CROWD=[a('x5',-1.4,1.42,sit=1,mood='dry',pose='phone',props={'F':'phoneb'}),a('x6',1.95,1.42,sit=1,d=-1,mood='closed',pose='table')]
MS_=a('mia',.62,1.42,sit=1,d=-1,mood='happy',pose='table')
S('s01+-.5','subway',K(.4,1.2,3.9,1.5,0,38,1.15),A=[a('you',0,1.0,mv=[(0.,-3.6,.7),(1.5,-.25,1.0)],mood='happy',keys=[(1.6,dict(mood='smug'))]),a('dogman',2.6,.9,d=-1,mv=[(.4,4.6,.7),(2.2,.6,1.0)],mood='focus')]+CROWD,spr=[sp(dogs(1,4,-1),3,.75,0,mv=[(.4,5.2,.6,0),(2.2,1.2,.75,0)])],**TUN)
S('s01@.38','subway',K(.1,1.2,3.6,1.5,0,38,1.22),A=[a('dogman',-.28,1.42,sit=1,mood='smug',pose='cross'),a('you',-1.1,.8,mood='wow',pose='shrug',T=.7)]+CROWD[1:],spr=[sp(dogs(0),.5,1.0,0)],**TUN)
S('s01@.62','subway',None,rew=('s01','s01@.45'),A=[],lab='-0:10')
S('s01@.76','subway',K(.1,1.2,3.6,1.5,0,38,1.22),A=SB(y='smug',yp='cross')+[a('dogman',1.0,.7,d=-1,mood='angry',pose='hips')]+CROWD[:1],spr=[sp(dogs(0,4,-1),1.8,.5,0)],**TUN)
S('s02+-.08','subway',CU(1.0,.7,dist=2.0,dx=-.1),A=[a('dogman',1.0,.7,d=-1,mood='angry',pose='idle')]+SB(y='closed'),**TUN)
S('s02b+-.05','subway',K(.4,1.1,3.2,1.4,4,36,1.2),A=SB(y='dry',yk=[('s02b@.7',dict(mood='scared',pose='headgrab'))])+[a('dogman',.75,.75,d=-1,mood='angry',pose='talk2',keys=[('s02b@.72',dict(mood='pain',lean=22))]),MS_],spr=[sp(dogs(0,4,-1),1.75,.45,0)],**TUN)
S('s03+-.05','subway',K(1.35,.6,1.9,.55,0,36,.34),K(1.35,.6,1.5,.42,8,36,.24),A=[a('dogman',2.3,1.42,sit=1,d=-1,mood='happy')],spr=[sp(dogs(0,4,-1,1.7),1.3,.55,0)],focus=1.6,**TUN)
S('s04+-.1','subway',K(.35,1.4,2.7,1.2,6,36,1.12),A=SB(y='focus',yp='phone',yt=.1,ypr={'F':'phone'})+[a('mia',.62,1.42,sit=1,d=1,mood='joy',pose='point',T=.6,keys=[('s04@.45',dict(d=-1,pose='grab')),('s04@.75',dict(d=1,pose='point'))])],spr=[sp(dogs(0,4,-1),2.1,.6,0)],**TUN)
def game(c,t):
    dimbg(c,140);p=Pen(c);c.save();c.translate(960,590);c.rotate(-6);p.rr(-210,-420,420,800,44,'2a2438',9);p.rr(-184,-380,368,700,20,'22345f');[p.rr(-184+((i*97)%320),-380+((t*260+i*140)%640),46,60,10,['e0343f','f4b52c','35b86b','8fd6ff'][i%4]) for i in range(8)];x=110*sin(t*3);p.rr(x-50,230,100,34,14,'ffd23f',4);tag(c,str(98210+int(t*430)),0,-310,62,'ffffff');c.restore()
    p.fill(path([(700,1100),(720,900),(790,820),(850,850),(830,960),(850,1100)],sm=.7),'fdf3ea',7,'e3cbd2')
S('s05+-.05','subway',CU(-.28,1.42,sit=1,dist=1.9),A=SB(y='focus',yp='phone',ypr={'F':'phone'},yt=.2)+[a('mia',.62,1.42,sit=1,d=1,mood='joy',pose='point')],**TUN)
S('s05@.5','subway',CU(-.28,1.42,sit=1),A=SB(),ov=game,**TUN)
S('s06+-.1','subway',CU(-.1,1.42,sit=1,dist=2.2,dx=.1),A=SB(y='dry',yp='phone',ypr={'F':'phone'},yt=.2)+[a('mia',.62,1.42,sit=1,d=-1,mood='happy',pose='point',keys=[('s06$',dict(mood='worried'))])],**TUN)
S('s07+-.3','subway',CU(.62,1.42,sit=1,dist=2.1,dx=-.05),A=SB(y='focus',yp='phone',ypr={'F':'phone'})+[a('mia',.62,1.42,sit=1,d=1,mood='sad',pose='point',T=.3,keys=[('s07@.45',dict(pose='table',mood='sad'))])],push=.15,**TUN)
S('s08+-.05','subway',K(.2,1.4,2.6,1.2,0,36,1.12),K(.2,1.4,5.2,1.5,0,36,1.2),A=SB(y='focus',yp='phone',ypr={'F':'phone'},yk=[('s08@.55',dict(pose='up',mood='joy'))])+[a('mia',.62,1.42,sit=1,d=1,mood='sad',pose='table',T=.8)]+CROWD[:1],**TUN)
# ================= 6 OFFICE
OFX=dict(hand=.010)
def lob(**k):return [a('you',k.get('yx',-1.4),2.2,mood=k.get('y','normal'),pose=k.get('yp','idle'),T=.7,mv=k.get('ymv'),keys=k.get('yk',())),a('boss',1.0,2.0,d=-1,mood=k.get('b','angry'),pose=k.get('bp','hips'),T=.6,keys=k.get('bk',()))]
S('e01+-.5','lobby',K(0,2,7,1.7,0,38,1.5),K(0,2,4.6,1.6,0,38,1.35),A=lob(ymv=[(0.,-2.2,4.2),(2.6,-1.2,2.2)],yk=[(2.6,dict(mood='wow'))]))
S('e02+-.1','lobby',CU(1.0,2.0,dist=1.9,h=1.35),A=lob(),push=.12)
S('e03+-.1','lobby',CU(-1.2,2.2,dist=2.0),A=lob(yx=-1.2,y='scared',yp='shout'))
S('e03$+.05','lobby',None,rew=('e01','e03$'),A=[])
S('e04+-.05','lobby',K(0,2,5.4,1.6,0,38,1.4),K(0,2,4.6,1.6,0,38,1.35),A=lob(ymv=[(0.,-2.2,4.2),(1.6,-1.2,2.2)],y='smug'))
S('e05+-.1','lobby',CU(1.0,2.0,dist=1.7,h=1.35),A=lob(),push=.12)
S('e06+-.1','lobby',CU(-1.2,2.2,dist=2.1),A=lob(yx=-1.2,y='dry',yp='shrug'))
LI=lambda **k:[a('you',-.75,2.0,mood=k.get('y','happy'),pose=k.get('yp','idle'),T=.7,keys=k.get('yk',()),sweat=k.get('sw')),a('linda',.75,2.0,d=-1,mood=k.get('l','happy'),pose='heart',T=.6,mv=k.get('lmv'),keys=k.get('lk',()))]
S('e07+-.05','lobby',K(.2,2,4.6,1.6,-6,36,1.35),A=LI(lmv=[(0.,4.2,2.4),(2.6,.75,2.0)]))
S('e08+-.1','lobby',MS(0,2,dist=2.9),A=LI(yp='offer',y='joy'))
S('e09+-.15','lobby',CU(.75,2,dist=2.0),A=LI(l='dry'),push=.14)
S('e09$+.15','lobby',CU(-.75,2,dist=1.8),A=LI(y='wow',yp='idle',sw=1),push=.12)
S('e10+-.05','lobby',CU(-.75,2),A=LI(y='scared',yp='watch'),ov=watch_ov(True,257,250,5,300))
S('e10@.62','lobby',MS(0,2,dist=4.2),A=LI(y='worried',l='angry',sw=1))
S('e11+-.1','lobby',MS(0,2,dist=2.7),A=LI(y='worried',yp='shrug',l='angry',sw=1),push=.1)
def scr(kind):
    def f(c,w,h,t):
        if kind=='msg':
            c.clear(C('dfe8f2'));R(c,0,0,w,84,'2f62c4');tag(c,'MIA',90,60,46,'ffffff',al=0);O(c,46,42,26,'ffd23f');R(c,w*.30,104,w*.66,206,'2f7ff0',34);tag(c,'MY BOSS LOOKS LIKE',w*.63,240,58,'ffffff',maxw=0) if 0 else text(c,'My boss looks like a',w*.63,186,62,'ffffff');text(c,'boiled potato in a tie',w*.63,270,62,'ffffff')
            q=Pen(c);q.oval(w*.14,190,62,78,'e2bd84',4);q.oval(w*.14-18,172,6,9,KK);q.oval(w*.14+18,172,6,9,KK);q.fill(path([(w*.14-12,240),(w*.14+12,240),(w*.14+16,304),(w*.14,324),(w*.14-16,304)]),'c43a34',4);R(c,60,h-56,w-120,42,'ffffff',21)
        if kind=='chart':
            c.clear(C('fdf8ee'));tag(c,'SALES',70,96,64,'2a1744',al=0);v=[.3,.42,.55,.5,.7,.86];[R(c,130+i*150,h-60-v[i]*380*cl(1),100,v[i]*380,['1f8a88','2f62c4','ea7a2c','f4b52c','c93a34','3b8a51'][i],8) for i in range(6)];R(c,90,h-60,w-170,8,'2a1744')
    return (f,(1120,404*1),1.0)
def mee(ys='happy',**k):
    A=[a('you',-1.75,7.7,mood=ys,pose=k.get('yp','idle'),T=.5,keys=k.get('yk',()),sweat=k.get('sw'),props=k.get('ypr',{})),a('boss',2.75,3.35,d=-1,sit=1,mood=k.get('b','dry'),pose=k.get('bp','table'),T=.7,keys=k.get('bk',())),a('kevin',-2.75,4.6,sit=1,mood=k.get('kv','happy'),pose=k.get('kp','table'),T=.7,keys=k.get('kk',()),props={}),a('x6',2.75,4.65,d=-1,sit=1,mood=k.get('x','normal'),pose='table',T=.8,keys=k.get('xk',())),a('x2',-2.75,5.9,sit=1,mood=k.get('x','normal'),pose='table',T=.8,keys=k.get('xk',())),a('linda',2.75,5.9,d=-1,sit=1,mood=k.get('ln','dry'),pose='table',T=.8,keys=k.get('xk',()))];return A
D=lambda k:dict(dyn={'screen':scr(k)},hand=.01,**({'dof':.12} if k=='msg' else {}))
S('e12+-.4','office',K(0,5,8.4,2.3,-5,38,1.4),K(0,6,6.6,1.9,0,38,1.5),A=mee('happy',yp='offer'),spr=[sp(laptop,-1.6,6.35,.8)],**D('chart'))
S('e12@.55','office',K(0,8,5.2,1.7,0,38,1.9),A=mee('happy',yk=[('e12@.85',dict(mood='wow',pose='headgrab'))]),**D('msg'))
S('e13+-.05','office',K(2.6,3.35,1.9,1.25,-8,36,1.15),A=mee('scared',b='angry'),push=.1,**D('msg'))
S('e13@.5','office',K(.4,8.6,3.2,1.8,0,38,2.05),A=mee('scared',yp='headgrab',sw=1),push=.12,**D('msg'))
S('e14+-.05','office',K(0,5,5.6,1.9,0,40,1.45),A=mee('scared',b='angry',x='wow',ln='wow',kv='wow',yp='stop'),**D('msg'))
S('e14@.62','office',K(2.72,3.35,1.35,1.12,0,36,.98),A=mee('scared',b='angry'),push=.18,focus=1.2,**D('msg'))
S('e15+-.1','office',CU(-2.75,4.6,sit=1,dist=2.0,yaw=6),A=mee('scared',kv='worried',kp='pointup'),**D('msg'))
S('e16+-.1','office',CU(-1.75,7.7,dist=2.1),A=mee('scared',yp='shout'),**D('msg'))
S('e16$+.05','office',None,rew=('e12','e16$'),A=[])
S('e17+-.05','office',K(0,6,6.8,1.9,4,38,1.5),K(-.4,7,5.2,1.75,0,38,1.55),A=mee('smug',yp='offer',kv='happy',b='normal'),**D('chart'))
S('e18+-.1','office',CU(2.75,3.35,sit=1,dist=2.1,yaw=-6),A=mee(b='normal',bp='chin'),**D('chart'))
S('e19+-.1','office',CU(-1.75,7.7,dist=1.9),A=mee('worried',sw=1),push=.12,**D('chart'))
S('e20+-.1','office',CU(-2.75,4.6,sit=1,dist=2.1,yaw=8),A=mee('dry',kv='joy',kp='pointup'),**D('chart'))
S('e21+-.1','office',CU(-1.75,7.7,dist=1.7),A=mee('smug',yp='watch'),**D('chart'))
S('e21$+.05','office',None,rew=('e18','e21$'),A=[],lab='-0:10')
S('e22+-.05','office',CU(2.75,3.35,sit=1,dist=2.1,yaw=-6),A=mee(b='normal',bp='chin'),**D('chart'))
S('e23+-.1','office',K(-1.9,7,3.2,1.6,10,36,1.45),A=mee('smug',yp='pointup',kv='wow',kp='pointup'),**D('chart'))
S('e24+-.05','office',CU(-2.75,4.6,sit=1,dist=2.1,yaw=4),A=mee('smug',kv='worried',kp='pointup',kk=[('e24@.55',dict(pose='table',mood='sad'))]),**D('chart'))
S('e25+-.1','office',CU(2.75,3.35,sit=1,dist=2.0,yaw=-6),A=mee(b='joy',bp='clap'),**D('chart'))
S('e26+-.1','office',K(0,5.4,6.4,1.9,0,38,1.4),A=mee('joy',yp='up',b='happy',bp='clap',x='joy',ln='happy',kv='sad'),**D('chart'))
S('e27+-.1','office',K(2.6,3.35,2.4,1.25,-10,36,1.15),A=mee('wow',b='joy',bp='talk2'),**D('chart'))
S('e27@.6','office',CU(-1.75,7.7,dist=2.0),A=mee('joy',yk=[('e27@.75',dict(mood='wow'))]),push=.2,**D('chart'))
S('e28+-.1','office',CU(-1.75,7.7,dist=1.8),A=mee('scared',yp='shout'),**D('chart'))
S('e28$+.05','office',None,rew=('e25','e28$'),A=[],lab='-0:20')
S('e29+-.05','office',CU(2.75,3.35,sit=1,dist=2.0,yaw=-6),A=mee(b='joy',bp='clap'),**D('chart'))
S('e30+-.12','office',K(-2.1,6.4,3.6,1.7,14,36,1.45),A=mee('scared',yp='point',kv='wow'),shake=[(0.,.02)],**D('chart'))
S('e31+-.05','office',CU(-2.75,4.6,sit=1,dist=2.1),A=mee('dry',kv='joy',kp='heart',kk=[('e31@.5',dict(mood='cry'))])[:3],push=.12,**D('chart'))
