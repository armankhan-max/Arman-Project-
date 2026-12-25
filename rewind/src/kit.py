"""Shared stage kit: overlays, sprites, inserts."""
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
    if label:text(c,label,0,13,36 if len(label)<5 else 15,col)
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
    for i,(s,z,col,f) in enumerate((('ET SI TU POUVAIS REVENIR',66,'ffffff','ArchivoBlack-Regular'),('5 MINUTES EN ARRIÈRE ?',112,'ffd23f','ArchivoBlack-Regular'))):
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
def pig(bagel=0,fly=0,d=1,s=1.4,mood=0,walk=0,hat=0):return lambda c,t:rig.pigeon(c,t,bagel,fly,d,s,mood,walk,1,hat)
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
        p=Pen(c);p.fill(path([(-62,0),(-56,0),(-40,-74),(-46,-74)]),'7a4a32',1.4);p.fill(path([(62,0),(56,0),(40,-74),(46,-74)]),'7a4a32',1.4);p.fill(path([(-66,-74),(66,-74),(66,-50),(-66,-50)]),'1f8a88',1.6,'17565f');p.rr(-70,-80,140,7,2,'2aa5a0',1.6);tag(c,'ARGENT FACILE',0,-56,13,'ffe9a8','PermanentMarker-Regular')
        q=t*5
        for i in range(3):
            x=(-34+34*i) if ball is not None or t>1.6 else 34*sin(q+i*2.094);lift=(16*sm(cl((t-.25)/.25)) if ball==i else 0);p.fill(path([(x-10,-80-lift),(x+10,-80-lift),(x+7,-102-lift),(x-7,-102-lift)],sm=.15),'e0343f',1.5,'99242f');c.drawLine(x-8.6,-88-lift,x+8.6,-88-lift,P_('ffd35a',1.8))
    return f
def lotto(hl=0):
    def f(c,t):
        p=Pen(c);p.rr(-95,-150,190,150,6,'fff6df',2);p.rr(-95,-150,190,38,6,'e0343f',0);tag(c,'LOTO',0,-121,30,'ffffff');[p.oval(-70+i*28,-82,12.4,12.4,'ffd23f',1.5) or tag(c,str(n),-70+i*28,-76.5,15,'2a1744') for i,n in enumerate((4,8,15,16,23,42))]
        tag(c,'GROS LOT  212 000 000 $',0,-48,13,'1f8a88');p.rr(-62,-40,124,30,5,'2a1744' if not hl or sin(t*9)>0 else 'e0343f',1.5);tag(c,'TIRAGE : 12 H 00',0,-20,11.5,'ffd23f')
    return f
def hotdog(c,t):p=Pen(c);p.fill(path([(-11,-4),(11,-4),(10,3),(-10,3)],sm=.8),'e0a050',1.2);p.limb([(-12,-5),(12,-5)],4.6,'c0502f');p.line([(-9,-6),(-5,-4.4),(-1,-6.4),(3,-4.4),(7,-6.4)],'ffd23f',1.4)
def ballspr(c,t):c.save();c.rotate(t*400);c.translate(0,10);rig.prop(Pen(c),'ball',0,0);c.restore()
def person(*q,**k):return a(*q,**k)

RS_=lambda n,x,y,z,r=(30,40,30,20),s=1,**k:sp(pr(n,s),x,y,z,r=r,**k)
def RW(at_,a_,b,lab='- 10 s'):S(at_,'nyc',None,rew=(a_,b),A=[],lab=lab)
def hdcart(c,t):
    p=Pen(c,1);[p.oval(x,-16,17,17,'2a2438',2) or p.oval(x,-16,7,7,'c9ccd9') for x in(-36,36)];q=path([(-62,-95),(62,-95),(60,-34),(-60,-34)],sm=.1);p.fill(q,'d9dce6',2);p.cel(q,14);p.rr(-61,-64,122,20,0,'e0343f',0);tag(c,'HOT-DOGS',0,-49,15,'ffffff');c.drawLine(0,-95,0,-190,P_('2a1744',6));c.drawLine(0,-95,0,-190,P_('a8a4b6',3.4));q=path([(-86,-184),(-50,-214),(0,-234),(50,-214),(86,-184),(43,-190),(0,-184),(-43,-190)],sm=.6);p.fill(q,'f4b52c',2);p.cel(q,14);[p.fill(path([(x0,-186),(x0*.5,-222),(0,-234),(x1*.5,-222),(x1,-186),((x0+x1)/2,-189)],sm=.5),'fff1d0',0) for x0,x1 in((-43,0),)];[p.limb([(-30+i*18,-98),(-18+i*18,-98)],5,'c0502f') for i in range(4)]
HDC=lambda x,y,z=.15,**k:sp(hdcart,x,y,z,r=(100,250,100,10),sh=.7,**k)
def bench(c,t):
    p=Pen(c,1);[p.fill(path([(x,0),(x+7,0),(x+7,-44),(x,-44)]),'3a3550',1.6) for x in(-108,-4,100)];[(p.rr(-125,-86+i*13,250,9.4,2,'a8643c',1.6),c.drawLine(-120,-84+i*13,120,-84+i*13,P_('c98a5a',1.6))) for i in range(3)];p.rr(-128,-47,256,9,2,'8a4e2c',1.6)
BENCH=lambda x,y,z=0:sp(bench,x,y,z,r=(140,110,140,10),sh=1.1)
def phone_ins(name='Papa',crack=0):
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(1920,1080),P_('1a1c38'));r=random.Random(3)
        for i in range(26):x=r.random()*1920;y=r.random()*1080;q=(t*1.6+r.random())%1;c.drawOval(sk.Rect.MakeLTRB(x-60*q,y-22*q,x+60*q,y+22*q),P_('%02x8fa8e0'%int(110*(1-q)),3))
        k=6*sin(t*60)*(1 if (t%1.1)<.6 else 0);p=Pen(c,1);c.save();c.translate(960+k,560);c.rotate(-16);c.scale(1+.02*t,1+.02*t);p.rr(-190,-370,380,740,44,'2a2438',9);p.rr(-166,-336,332,672,22,'2f4a8a');p.oval(0,-130,84,84,'f3cfb4',6);p.fill(path([(-60,-170),(-30,-206),(40,-204),(62,-168),(30,-184),(-30,-182)],sm=.8),'8d8794',4);p.fill(path([(-40,-104),(-14,-120),(14,-120),(40,-104),(0,-98)],sm=.8),'8d8794',4);[p.oval(x,-140,6,8,KK) for x in(-26,26)];tag(c,name,0,20,76,'ffffff');[p.oval(x,220,52,52,co,5) for x,co in((-88,'e0343f'),(88,'35b86b'))]
        if crack:
            for i in range(9):a_=i*.7+.2;c.drawPath(path([(60,-20),(60+90*cos(a_),-20+90*sin(a_)),(60+190*cos(a_+.2),-20+230*sin(a_+.2))],False),P_('d8ffffff',3.4))
        c.restore()
    return f
def wrist(txt=None,red=False,l0=0,l1=0,dur=3,full=300,slv='d8322f'):return watch_ov(red,l0,l1,dur,full,slv=slv)
def calc_ins(txt,slv='f3f0f2'):
    """insert: two fingers on the pulse, the dial lights up, the sum writes itself in chalk"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(1920,1080),P_('1b1638'));g=sk.Paint(AntiAlias=True);u=cl(t/.5);watch_big(c,980,600,290,False,None,1,t,1,None,slv)
        c.drawCircle(980,600,420,P_('%02xffd35a'%int(38*u*(1+.3*sin(t*20)))));c.drawCircle(980,600,320,P_('%02xffe9a0'%int(46*u)))
        F=font('Kalam-Bold',190);w=F.measureText(txt);c.save();c.translate(960,220);c.rotate(-4);c.clipRect(sk.Rect.MakeXYWH(-w/2-20,-190,(w+40)*cl(t/.6),260));c.drawString(txt,-w/2,0,F,P_('ffe28a'));c.restore()
    return f
def bigbox(open_=0):
    """insert: the little white box, then what is inside"""
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(1920,1080),P_('6a2a20'));p=Pen(c,1);c.drawRect(sk.Rect.MakeLTRB(0,700,1920,1080),P_('f3e6dc'));c.save();c.translate(960,760);u=sm((t-.35)/.6) if open_ else 0;c.save();c.scale(1.0,1.0)
        q=path([(-330,-250),(330,-250),(330,90),(-330,90)]);p.fill(q,'fbf8f4',9);p.cel(q,120)
        if u>0:
            p.fill(path([(-300,-250),(300,-250),(270,-200),(-270,-200)]),'d8c8d8',6);c.save();c.translate(0,-250-90*u);c.scale(24*(.6+.4*u),24*(.6+.4*u));rig.prop(p,'shoes',0,0);c.restore();p.fill(path([(-330,-214),(330,-214),(330,90),(-330,90)]),'fbf8f4',9);q=path([(-330,-214),(330,-214),(330,90),(-330,90)]);p.cel(q,120)
        c.drawRect(sk.Rect.MakeLTRB(-46,-214 if u else -250,46,90),P_('e8748a'));c.translate(300*u,-250-420*u);c.rotate(38*u);q=path([(-356,-90),(356,-90),(356,10),(-356,10)]);p.fill(q,'ffffff',9);p.cel(q,90);c.drawRect(sk.Rect.MakeLTRB(-46,-86,46,6),P_('e8748a'))
        for h in(-1,1):q=path([(0,-90),(h*190,-210),(h*170,-70)],sm=.7);p.fill(q,'e8748a',8);p.cel(q,30)
        c.restore();c.restore()
    return f
def lights(t0,t1,x=960):
    """headlights growing on the picture (soft light cones, no hard discs)"""
    def f(c,t):
        u=cl((t-t0)/(t1-t0));k=u**2
        for h in(-1,1):
            cx=x+h*(120+500*k)
            for r_,al in((1000,70),(300,150)):
                R_=max(4,r_*(.25+1.6*k));q=sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeRadial((cx,620),R_,[C('%02xfff6d8'%int(al*u)),C('%02xffe9b0'%int(al*u*.35)),C('00ffe9b0')],[0,.4,1]));c.drawCircle(cx,620,R_,q)
    return f
def speedl(c,t,col='ffffff',n=26):
    r=random.Random(int(t*12))
    for i in range(n):a_=r.random()*2*pi;r0=r.uniform(620,820);r1=r0+r.uniform(160,420);c.drawLine(960+r0*1.25*cos(a_),540+r0*.75*sin(a_),960+r1*1.25*cos(a_),540+r1*.75*sin(a_),P_('c8'+col,r.uniform(3,8)))
def hitfx(t0,x=960,y=480):
    def f(c,t):
        u=t-t0
        if 0<=u<.34:
            k=u/.34;p=Pen(c);pts=[]
            for i in range(20):a_=i*pi/10;R_=(230 if i%2 else 120)*(.5+k);pts.append((x+R_*cos(a_),y+R_*sin(a_)))
            c.drawPath(path(pts),P_('%02xffffff'%int(235*(1-k))));c.drawPath(path([(x+(a-x)*.6,y+(b-y)*.6) for a,b in pts]),P_('%02xffd23f'%int(255*(1-k))))
    return f
