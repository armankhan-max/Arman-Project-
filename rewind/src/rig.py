"""Tall adult 2D puppets (skia vector). Local units = cm, origin between the feet, y down. Everything is drawn facing right; d=-1 mirrors."""
import skia as sk, random
from math import *
K='2a1744'
def ci(s):return int(('ff' if len(s)==6 else '')+s,16)
def rgb(s):s=s[-6:];return [int(s[i:i+2],16) for i in (0,2,4)]
def hx(v):return ''.join('%02x'%int(min(255,max(0,q))) for q in v)
def dk(s,f=.72,cool=1):r,g,b=rgb(s);return hx((r*f*(.97 if cool else 1),g*f*(.92 if cool else 1),b*f*(1.12 if cool else 1)+(8 if cool else 0)))
def lt(s,f=.25):return hx([v+(255-v)*f for v in rgb(s)])
def P(s,w=0,cap=1):
    p=sk.Paint(AntiAlias=True,Color=ci(s))
    if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap if cap else sk.Paint.kButt_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
    return p
LW=1.75
EX=13 # extra leg length: tall adults
def path(pts,close=True,sm=0):
    """pts: list of (x,y); sm=1 -> smooth Catmull-Rom"""
    p=sk.Path();n=len(pts);p.moveTo(*pts[0])
    if not sm:
        for q in pts[1:]:p.lineTo(*q)
    else:
        R=range(n if close else n-1)
        for i in R:
            g=lambda k:pts[k%n] if close else pts[min(n-1,max(0,k))]
            a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);t=sm/6
            p.cubicTo(b[0]+(c[0]-a[0])*t,b[1]+(c[1]-a[1])*t,c[0]-(d[0]-b[0])*t,c[1]-(d[1]-b[1])*t,*c)
    if close:p.close()
    return p
class Pen:
    def __init__(s,c):s.c=c
    def fill(s,p,col,l=LW,shade=None,off=(3.2,-2.2)):
        if l:s.c.drawPath(p,P(K,l*2))
        if shade is None:s.c.drawPath(p,P(col));return
        s.c.drawPath(p,P(shade));s.c.save();s.c.clipPath(p,sk.ClipOp.kIntersect,True);s.c.translate(*off);s.c.drawPath(p,P(col));s.c.restore()
    def line(s,pts,col,w,sm=1):s.c.drawPath(path(pts,False,sm),P(col,w))
    def limb(s,pts,w,col,shade=None,sm=0):
        q=path(pts,False,sm);s.c.drawPath(q,P(K,w+2*LW));s.c.drawPath(q,P(shade or dk(col),w));s.c.save();s.c.translate(w*.1,-w*.07);s.c.drawPath(q,P(col,w*.74));s.c.restore()
    def oval(s,x,y,a,b,col,l=0):
        r=sk.Rect.MakeLTRB(x-a,y-b,x+a,y+b)
        if l:s.c.drawOval(r,P(K,l*2))
        if col:s.c.drawOval(r,P(col))
    def rr(s,x,y,w,h,r,col,l=0):
        q=sk.Rect.MakeXYWH(x,y,w,h)
        if l:s.c.drawRoundRect(q,r,r,P(K,l*2))
        s.c.drawRoundRect(q,r,r,P(col))
IV='fdf3ea'
SPEC={
'frank':dict(skin='f3cfb4',hair='slick',hc='8d8794',top='plaid',tc='a33a3a',under='f2ead8',leg='4a4a58',shoe='3a2a2a',belly=8,stache='8d8794',h=1.03),
'linda':dict(skin='e9b98e',hair='curly',hc='4a2c26',top='dress',tc='e08a3a',under='e08a3a',leg='e9b98e',shoe='7a3a5a',fem=1,ear='ffd35a',belly=9,h=.95),
'dogman':dict(skin='f6dcc4',hair='fedora',hc='6a6470',cap='7a5a3a',top='cardigan',tc='5a6a8a',under='f2ead8',leg='5a5048',shoe='3a2a2a',stache='6a6470',glasses='rd',h=.97),
'master':dict(skin='d9b08c',hair='beanie',hc='bdb8c4',cap='3f5f7a',top='cardigan',tc='7a4a5a',under='f2ead8',leg='4a4a58',shoe='3a2a2a',beard2='d8d4de',h=.96),
'you':dict(skin=IV,hair='quiff',hc='6b3a26',top='puffer',tc='d8322f',under='f7f4f2',leg='34406b',shoe='f4f1ee',beard=.27),
'you_n':dict(skin=IV,hair='quiff',hc='6b3a26',top='blazer',tc='b3273a',under='f7f4f2',leg='2b3050',shoe='4a2c26',beard=.27),
'you_s':dict(skin=IV,hair='quiff',hc='5a2f22',top='shirt',tc='f3f0f2',under='f7f4f2',leg='2b3050',shoe='4a2c26',beard=.27,wet=1),
'mia':dict(skin='fdefe4',hair='long',hc='b4472c',top='coat',tc='eaa52e',under='f6efe6',leg='3a2c52',shoe='6b3527',fem=1,scarf='1f8f8c',ear='ffd35a'),
'mia_n':dict(skin='fdefe4',hair='long',hc='b4472c',top='dress',tc='1c8583',under='f6efe6',leg='f3dfd4',shoe='b8324a',fem=1,ear='ffd35a'),
'boss':dict(skin='fbe9db',hair='tufts',hc='a9a3b0',top='suit',tc='4b4f78',under='f5f2ee',tie='c43a34',leg='3a3d60',shoe='2b2232',belly=9,glasses='sq',stache='8f8996',h=.97),
'kevin':dict(skin='f3d9c0',hair='side',hc='3a2a30',top='vest',tc='4f9a57',sl='dfeaf5',under='dfeaf5',tie='e0862f',leg='8a7358',shoe='5a3a2a',glasses='rd',h=.98,thin=1),
'sal':dict(skin='edc9a4',hair='cap',hc='4a3a44',cap='8a5a3a',top='plaid',tc='3f7f8a',under='f2ead8',leg='4a4a58',shoe='3a2a2a',belly=10,stache='4a3a44',h=.95),
'old':dict(skin='f8e6da',hair='white',hc='eeeaf2',top='cardigan',tc='6a7f4f',under='efe2c6',leg='6a5648',shoe='4a332a',beard2='eeeaf2',glasses='rd',h=.95),
'waiter':dict(skin='f6dcc4',hair='slick',hc='241c30',top='vest',tc='2d2740',sl='f7f4f2',under='f7f4f2',bow='241c30',leg='2d2740',shoe='1d1828',thinst='241c30',thin=1,h=1.02),
'harold':dict(skin='e7bd95',hair='side',hc='7a5a3a',top='suit',tc='7a6a50',under='f2ead8',tie='2f7f6a',leg='6a5a45',shoe='3a2a22',belly=4,stache='7a5a3a'),
'wife':dict(skin='fbe6d8',hair='bun',hc='e0b04a',top='dress',tc='d94f86',under='d94f86',leg='fbe6d8',shoe='d94f86',fem=1,ear='ffffff',h=.96),
'player':dict(skin='9a623e',hair='fade',hc='241a22',top='jersey',tc='7a3fc0',sl='9a623e',under='f4b52c',leg='7a3fc0',shoe='f4f1ee',band='f4b52c',h=1.04,short=1),
'hustler':dict(skin='efcfae',hair='fedora',hc='33263a',cap='3f3a5a',top='blazer',tc='6b5a86',under='e8c34a',leg='3f3a5a',shoe='2b2232',thinst='33263a',thin=1),
'lady':dict(skin='f8dccb',hair='bun',hc='8f8aa0',top='coat',tc='a03f6a',under='f6efe6',leg='4a3a5a',shoe='3a2a3a',fem=1,glasses='sq',scarf='e8c34a',h=.9),
'x1':dict(skin='b97c52',hair='curly',hc='2e2028',top='hoodie',tc='3f8f6a',under='f2ead8',leg='44506e',shoe='f2f2f2',fem=1,h=.94),
'x2':dict(skin='f6dcc4',hair='slick',hc='c48a3a',top='suit',tc='5a6a8a',under='f5f2ee',tie='7a3a5a',leg='4a5674',shoe='2b2232'),
'x3':dict(skin='8a5636',hair='fade',hc='241a22',top='hoodie',tc='e08a3a',under='f2ead8',leg='3a3f58',shoe='f2f2f2',beard=.5),
'x4':dict(skin='fbe6d8',hair='long',hc='2f2636',top='coat',tc='5a78b8',under='f6efe6',leg='332c44',shoe='332c44',fem=1,h=.95),
'x5':dict(skin='efcfae',hair='beanie',hc='7a4a2a',cap='c9473f',top='hoodie',tc='6a6f7f',under='f2ead8',leg='3f4a66',shoe='d9a441',beard=.6),
'x6':dict(skin='f8e6da',hair='bun',hc='7a3a2a',top='suit',tc='8a4a6a',under='f5f2ee',leg='6a3a54',shoe='3a2232',fem=1,h=.95),
'm1':dict(skin='d9a578',hair='sombrero',hc='241c26',cap='e8b43a',top='suit',tc='2c2438',under='f5f2ee',bow='c93a34',leg='2c2438',shoe='1c1626',stache='241c26'),
}
FACE={ # brow(angle inner-down +, height), eye kind, closed mouth
'normal':(0,0,'open','flat'),'happy':(-4,1.5,'open','smile'),'joy':(-6,3.5,'arc','grin'),'dry':(3,-2.6,'half','flat'),'smug':(6,-1.5,'half','smirk'),'angry':(18,-3.5,'angry','frown'),'sad':(-17,1.5,'sad','frown'),'cry':(-20,1.5,'sad','wob'),
'wow':(-6,6,'wide','o'),'scared':(-16,5,'wide','wob'),'closed':(-3,0,'closed','flat'),'love':(-9,2.5,'big','smile'),'worried':(-14,2,'open','wob'),'focus':(12,-2.5,'open','flat'),'pain':(16,-2,'squeeze','grit')}
def hand(p,x,y,a,shape,skin,s=1.,flip=1):
    c=p.c;c.save();c.translate(x,y);c.rotate(degrees(a));c.scale(s,s*flip);sh=dk(skin,.84)
    F={'relax':[(-26,7.5),(-8,8.5),(10,8.3),(28,7)],'open':[(-34,11),(-12,12.5),(10,12.3),(32,10.5)],'point':[(-8,14.5)],'fist':[],'grip':[],'spread':[(-48,11.5),(-18,13),(10,13),(36,11.5)]}[shape]
    th={'relax':(-70,8),'open':(-82,9.5),'point':(-62,6),'fist':(-60,5),'grip':(-55,7),'spread':(-95,10.5)}[shape]
    def finger(g,l,w=4.2):
        q=(4*cos(radians(g)),4.6*sin(radians(g)));e=(q[0]+l*cos(radians(g*.75)),q[1]+l*sin(radians(g*.75)));return q,e,w
    fs=[finger(*f) for f in F]+[finger(*th,4.4)]
    if shape=='point':fs=[((3,-4.2),(17.5,-5),4.4),((-1,-5),(3.4,-12.6),4.4)]
    for q,e,w in fs:c.drawLine(*q,*e,P(K,w+2.6))
    p.oval(1.5,0,6.6,6.4,K,0);c.drawOval(sk.Rect.MakeLTRB(-6.2,-7.2,9,7.2),P(K));c.drawOval(sk.Rect.MakeLTRB(-4.9,-5.9,7.7,5.9),P(skin))
    for q,e,w in fs:c.drawLine(*q,*e,P(skin,w))
    if shape in('fist','grip'):
        for i in (-2.9,0,2.9):c.drawLine(4.6,i,7.4,i,P(K,.9))
    elif shape!='point':
        for i in (-2.6,.2,3):c.drawLine(6,i,8.2,i*1.25,P(sh,.8))
    if shape=='point':
        for i in (-.8,2.2):c.drawLine(4.2,i,7.4,i,P(K,.9))
    c.restore()
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1];D=max(1e-3,hypot(dx,dy));m=l1+l2-.3
    if D>m:b=(a[0]+dx*m/D,a[1]+dy*m/D);dx,dy=b[0]-a[0],b[1]-a[1];D=m
    k=(l1*l1-l2*l2+D*D)/(2*D);h=sqrt(max(0,l1*l1-k*k));return (a[0]+dx*k/D-dy*h/D*bend,a[1]+dy*k/D+dx*h/D*bend),b
def prop(p,n,x,y,a=0,s=1):
    c=p.c;c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    if n=='cup':
        p.fill(path([(-5,-14),(5,-14),(4,3),(-4,3)]),'fbf6ec',1.3,'dccfc6');p.fill(path([(-4.8,-9),(4.8,-9),(4.3,-2.5),(-4.3,-2.5)]),'a8643c',0);p.rr(-5.8,-17,11.6,3.4,1.2,'4a2c26',1.1)
    if n=='mug':p.oval(6,-4,4,4,None,1.2);p.rr(-6,-10,12,13,2,'f3efe8',1.3)
    if n=='phone':p.rr(-4.6,-13,9.2,18,1.8,'2a2438',1.2);p.rr(-3.6,-11.5,7.2,14.6,1,'8fd6ff',0);p.rr(-2.6,-9,4.6,2.4,.8,'ffffff');p.rr(-1.4,-5,4.2,2.4,.8,'3f7fe0')
    if n=='phoneb':p.rr(-4.6,-13,9.2,18,1.8,'2a2438',1.2);p.oval(-1.8,-10,1.6,1.6,'6a6488')
    if n=='bagel':p.oval(0,-3,9,7.4,'d99545',1.4);p.oval(0,-3.4,7.4,5.8,'eab061');p.oval(0,-3,2.8,2.1,'8a5226',.8);[p.oval(5.4*cos(i*1.1),-3.4+4.2*sin(i*1.1),.8,.55,'fff2cf') for i in range(7)]
    if n=='ring':p.fill(path([(-7,0),(7,0),(7,6),(-7,6)]),'5a2348',1.3,'401634');p.fill(path([(-7,0),(7,0),(6,-10),(-6,-10)]),'7a3060',1.3);c.drawCircle(0,-3.4,3,P('ffd35a',1.4));p.fill(path([(0,-10.5),(2.8,-8),(0,-5),(-2.8,-8)]),'c8f4ff',.8)
    if n=='money':
        for i in (-14,0,12):c.save();c.rotate(i);p.rr(-9,-14,18,9,1,'8fc98a',1);p.oval(0,-9.5,2.6,2.6,'5a9a62');c.restore()
    if n=='fork':c.drawLine(0,4,0,-14,P(K,3));c.drawLine(0,4,0,-14,P('d9dbe6',1.4));p.fill(path([(-2.4,-14),(2.4,-14),(2.4,-20),(-2.4,-20)]),'d9dbe6',.8)
    if n=='lamp':p.fill(path([(-2,12),(2,12),(2,-8),(-2,-8)]),'d9a441',1.2);p.fill(path([(-11,-8),(11,-8),(6,-24),(-6,-24)]),'f3a0a8',1.4,'cf6f86');p.oval(0,13,7,2.4,'d9a441',1.2)
    if n=='cake':
        p.oval(0,2,15,3.4,'f5f2ee',1.2);p.fill(path([(-9,1),(9,1),(9,-9),(-9,-9)]),'5a3020',1.3,'42201a');p.oval(0,-9,9,2.6,'7a4630',1);p.oval(0,-11.5,2.4,2.4,'e0343f',.9)
    if n=='tray':p.oval(0,2,17,3.6,'c9ccd9',1.3)
    if n=='violin':c.rotate(-28);p.fill(path([(-9,8),(0,11),(9,8),(6,0),(8,-7),(0,-10),(-8,-7),(-6,0)],sm=1),'c0662c',1.4,'93441c');c.drawLine(0,-8,0,-28,P(K,4));c.drawLine(0,-8,0,-28,P('4a2c26',2))
    if n=='guitar':c.rotate(-60);p.fill(path([(-13,14),(0,18),(13,14),(9,2),(11,-8),(0,-12),(-11,-8),(-9,2)],sm=1),'d98a3a',1.5,'a85c24');p.oval(0,2,4.4,4.4,'4a2418');p.fill(path([(-2,-10),(2,-10),(2,-44),(-2,-44)]),'4a2c26',1)
    if n=='bouquet':
        for i in range(5):c.drawLine(0,8,(i-2)*4,-8,P('3b8a51',1.6))
        for i in range(6):p.oval((i-2.5)*4.4,-12-(i%2)*5,4.4,4.4,['e0405a','ffb03a','ff7fa5'][i%3],1);p.oval((i-2.5)*4.4,-12-(i%2)*5,1.5,1.5,'fff2cf')
    if n=='ball':p.oval(0,-10,12,12,'ea7a2c',1.6);c.drawLine(-12,-10,12,-10,P(K,1.1));c.drawLine(0,-22,0,2,P(K,1.1));c.drawArc(sk.Rect.MakeLTRB(-22,-20,-4,0),-60,120,False,P(K,1.1));c.drawArc(sk.Rect.MakeLTRB(4,-20,22,0),120,120,False,P(K,1.1))
    if n=='watch':p.oval(0,0,6,6,'d9a441',1.2);p.oval(0,0,4.3,4.3,'fff6df')
    if n=='clip':p.rr(-9,-20,18,25,1.4,'a8643c',1.2);p.rr(-7.4,-17,14.8,20,.8,'fbf8f0');[p.rr(-5.6,-14+i*3.6,11-(i%3)*2,1.1,.5,'b9b2c6') for i in range(5)]
    if n=='hook':c.drawLine(0,6,0,-10,P(K,3.6));c.drawLine(0,6,0,-10,P('a8643c',2))
    c.restore()
def head(p,S,st):
    c=p.c;T=st['T'];hc=S['hc'];sk_=S['skin'];R=22.6;back=st.get('back');mood=st['mood'];F=FACE[mood];hs=S['hair'];hd=dk(hc,.68);hl=lt(hc,.22);sw=st.get('sway',0)
    H=path([(-R,0),(-R*.93,-R*.55),(0,-R*1.02),(R*.93,-R*.55),(R,0),(R*.86,R*.62),(0,R*1.0),(-R*.86,R*.62)],sm=1.12)
    if hs=='long' and not back:
        q=path([(-24,-8),(-30,12),(-33+sw,34),(-29+sw*1.5,50),(-19+sw*1.4,45),(-10,30),(8,30),(19+sw*1.2,46),(28+sw*1.4,48),(31+sw,32),(28,10),(23,-10)],sm=1);p.fill(q,hd,LW,dk(hc,.52))
    if hs=='curly':
        for i in range(11):a=-pi*1.12+i*pi*1.24/10;p.oval(26*cos(a),24*sin(a)-1,10,10,hc,LW)
        for i in range(11):a=-pi*1.12+i*pi*1.24/10;p.oval(26*cos(a),24*sin(a)-1,9.6,9.6,hc);p.oval(26*cos(a)+2,24*sin(a)-3,5,5,hl)
    if hs=='bun':p.oval(-8,-31,11,10,hc,LW);p.line([(-15,-32),(-8,-37),(0,-33)],hd,1.3)
    if S.get('ear') and not back:pass
    # ears for men
    if not S.get('fem') and hs not in('tufts',):
        p.oval(-R+.6-T*1.5,3,4.6,6,sk_,LW);p.oval(-R+.4-T*1.5,3.4,2,3.2,dk(sk_,.82))
    p.fill(H,sk_,LW)
    c.save();c.clipPath(H,sk.ClipOp.kIntersect,True)
    p.oval(0,0,30,30,dk(sk_,.80));p.oval(4.2,-4.2,24,23.4,sk_);p.oval(9,-9,13,11,'30ffffff')
    fx=T*8.6
    if not back:
        if S.get('beard'):
            a='%02x'%int(255*S['beard']);c.drawPath(path([(-30,0),(fx-18,3),(fx-13,9),(fx-7,8.6),(fx,9.6),(fx+7,8.6),(fx+13,9),(fx+18,3),(34,0),(30,34),(-30,34)],sm=.7),P(a+hc))
        if S.get('beard2'):
            q=path([(-30,-2),(fx-16,2),(fx-11,8.6),(fx,7),(fx+11,8.6),(fx+16,2),(34,-2),(30,34),(-30,34)],sm=.6);c.drawPath(q,P(S['beard2']));p.line([(fx-10,22),(fx-4,17)],dk(S['beard2'],.8),1.2);p.line([(fx+9,21),(fx+4,17)],dk(S['beard2'],.8),1.2)
        for h in (-1,1):p.oval(fx+h*13.5,8.2,3.6,2.1,'38ff6f7f' if S.get('fem') else '20ff6f7f')
    c.restore()
    if S.get('beard2') and not back:p.line([(fx-13+0,24),(fx,30),(fx+13,24)],K,LW*0+0.01) if 0 else None
    # ---- face
    if not back:
        br,bh,ek,mk=F;gx,gy=st.get('gaze',(0,0));bl=st.get('blink',0);a=st.get('mouth',0)
        for h in (-1,1):
            ex=fx+h*(9.0-abs(T)*1.0);ew=4.3*(1-.22*max(0,h*T))*(1.06 if S.get('fem') else .97);eh=6.4*(1.04 if S.get('fem') else .95);ey=0.6;k=ek
            if bl and k not in('arc','closed','squeeze'):k='closed'
            if k in('wide','big'):ew*=1.14;eh*=1.17
            if k in('arc','closed'):
                y0=2.4 if k=='closed' else 3;d=3.6 if k=='closed' else -5
                p.line([(ex-ew-.4,y0),(ex,y0+d*.9),(ex+ew+.4,y0)],K,2.2)
                if S.get('fem'):p.line([(ex+h*(ew+.3),y0),(ex+h*(ew+3),y0-1.4+(1.6 if k=='closed' else 0))],K,1.5)
            elif k=='squeeze':p.line([(ex-h*4.4,-1.6),(ex+h*-0.2+h*2.6*0,1.4),(ex-h*4.4,4.4)],K,2.2,0) if 0 else (p.line([(ex+h*4.2,-2.2),(ex-h*3.4,1.4),(ex+h*4.2,4.8)],K,2.2,0))
            else:
                if k=='wide':p.oval(ex,ey,ew+2,eh+2,'ffffff',1.1);ew*=.72;eh*=.74
                e=path([(ex-ew,ey),(ex-ew*.72,ey-eh*.78),(ex,ey-eh),(ex+ew*.72,ey-eh*.78),(ex+ew,ey),(ex+ew*.72,ey+eh*.78),(ex,ey+eh),(ex-ew*.72,ey+eh*.78)],sm=1.1)
                c.save();c.translate(gx*1.7,gy*1.7);p.fill(e,'2b1a3e',0);c.save();c.clipPath(e,sk.ClipOp.kIntersect,True);p.oval(ex,ey+eh*.95,ew*.95,eh*.62,S.get('iris','7a5aa8'));c.restore()
                p.oval(ex+ew*.28,ey-eh*.42,ew*.36,eh*.27,'ffffff');p.oval(ex-ew*.36,ey+eh*.34,ew*.17,eh*.13,'d8ffffff')
                if mood in('love','cry','sad','scared'):p.oval(ex-ew*.1,ey+eh*.5,ew*.36,eh*.17,'90ffffff')
                c.restore()
                cut={'half':.50,'angry':.36,'sad':.22}.get(k,0)
                if cut:
                    y1=ey-eh+2*eh*cut;sl={'angry':2.6,'sad':-2.4}.get(k,0)
                    ya,yb=y1-h*sl*-1*-1,y1+h*sl*-1*-1
                    # inner side is at -h
                    yi=y1+sl;yo=y1-sl;q=path([(ex-h*(ew+1.4),yi),(ex+h*(ew+1.4),yo),(ex+h*(ew+1.8),ey-eh-3),(ex-h*(ew+1.8),ey-eh-3)]);c.drawPath(q,P(sk_));c.drawLine(ex-h*(ew+.6),yi,ex+h*(ew+.9),yo,P(K,2))
                elif S.get('fem') or 1:
                    p.line([(ex-h*(ew*.75),ey-eh*.82),(ex+h*ew*.1,ey-eh*1.08),(ex+h*(ew+.7),ey-eh*.52)],K,1.9 if S.get('fem') else 1.2)
                if S.get('fem'):
                    for j in (0,1):p.line([(ex+h*(ew*.8),ey-eh*(.62-.32*j)),(ex+h*(ew+3.2),ey-eh*(.95-.42*j))],K,1.35)
            # brow
            by=-10.6-bh*.62-(1.2 if a>.5 else 0)*.6;bx=fx+h*(9.4-abs(T));w=6.2 if not S.get('fem') else 5.6;t=(2.9 if not S.get('fem') else 1.9)*(1.25 if S.get('beard2') or S.get('stache') else 1)
            c.save();c.translate(bx,by);c.rotate(h*-br);p.line([(-w*h*-1*-1,1.0 if 1 else 0),(0,-1.0),(w*h,.9)],S.get('beard2') and dk(S['beard2'],.72) or (hd if hs not in('tufts',) else dk(hc,.62)),t);c.restore()
        # nose hint
        p.line([(fx+T*2+.6,6.2),(fx+T*2+2.0,7.4),(fx+T*2+.4,8.1)],dk(sk_,.62),1.05)
        mx,my=fx+T*.8,13.2
        if a>.06:
            v=st.get('vis',0);w=(5.2+2.6*v)*(1+.12*a);hh=1.6+6.6*a*(1-.28*v);w=max(3.2,w-1.6*(1-v)*a)
            if mood in('happy','joy','smug','love'):q=path([(mx-w,my-1.4),(mx,my-.6),(mx+w,my-1.4),(mx+w*.62,my+hh*.75),(mx,my+hh),(mx-w*.62,my+hh*.75)],sm=.95)
            elif mood in('angry','sad','cry','scared','worried','pain'):q=path([(mx-w*.75,my-hh*.42),(mx,my-hh*.62),(mx+w*.75,my-hh*.42),(mx+w,my+hh*.55),(mx,my+hh*.66),(mx-w,my+hh*.55)],sm=.95)
            else:q=path([(mx-w,my),(mx,my-hh*.5),(mx+w,my),(mx,my+hh*.75)],sm=1.1)
            p.fill(q,'6a1f3c',.85);c.save();c.clipPath(q,sk.ClipOp.kIntersect,True);b=q.getBounds();p.oval(mx,b.bottom()+.6,w*.72,hh*.42,'f0787f')
            if a>.32:c.drawRect(sk.Rect.MakeLTRB(b.left(),b.top()-1,b.right(),b.top()+1.9),P('ffffff'))
            c.restore()
        else:
            lip=K
            if mk=='smile':p.line([(mx-6.6,my-2),(mx-4.2,my+.6),(mx,my+1.9),(mx+4.2,my+.6),(mx+6.6,my-2)],lip,2)
            elif mk=='smirk':p.line([(mx-4.6,my+.8),(mx+1,my+1.4),(mx+6.6,my-2.4)],lip,2)
            elif mk=='flat':p.line([(mx-4.6,my+.2),(mx+4.6,my+.2)],lip,2)
            elif mk=='frown':p.line([(mx-5.4,my+2.2),(mx-3.2,my+.2),(mx,my-.7),(mx+3.2,my+.2),(mx+5.4,my+2.2)],lip,2)
            elif mk=='wob':p.line([(mx-6,my+1),(mx-3,my-.9),(mx,my+.8),(mx+3,my-.9),(mx+6,my+1)],lip,1.9)
            elif mk=='o':p.oval(mx,my+1.4,3.4,4.4,'6a1f3c',.9)
            elif mk=='grin':
                q=path([(mx-8,my-2),(mx,my-.6),(mx+8,my-2),(mx+5,my+4.6),(mx,my+6.4),(mx-5,my+4.6)],sm=.9);p.fill(q,'6a1f3c',.9);c.save();c.clipPath(q,sk.ClipOp.kIntersect,True);c.drawRect(sk.Rect.MakeLTRB(mx-9,my-3,mx+9,my+1.4),P('ffffff'));p.oval(mx,my+6.6,4.6,2.8,'f0787f');c.restore()
            elif mk=='grit':p.rr(mx-6,my-2.4,12,5.4,2,'ffffff',.9);[c.drawLine(mx+i,my-2.2,mx+i,my+2.8,P(K,.8)) for i in (-3,0,3)];c.drawLine(mx-6,my+.3,mx+6,my+.3,P(K,.8))
            if S.get('fem') and mk in('smile','flat','smirk','frown'):p.line([(mx-2,my+3.6 if mk!='smile' else my+4.6),(mx+2,my+3.6 if mk!='smile' else my+4.6)],dk(sk_,.75),1.1)
        if S.get('stache'):p.fill(path([(mx-9.5,my-2),(mx-4,my-6),(mx,my-4.6),(mx+4,my-6),(mx+9.5,my-2),(mx+4,my-1.6),(mx,my-2.6),(mx-4,my-1.6)],sm=.9),S['stache'],1)
        if S.get('beard2'):p.fill(path([(mx-10,my-1.2),(mx-4,my-5.6),(mx,my-4.4),(mx+4,my-5.6),(mx+10,my-1.2),(mx+4,my-1.2),(mx,my-2.4),(mx-4,my-1.2)],sm=.9),'ffffff',.8)
        if S.get('thinst'):p.line([(mx-6,my-3),(mx-1,my-4.4)],S['thinst'],1.5);p.line([(mx+6,my-3),(mx+1,my-4.4)],S['thinst'],1.5)
        g=S.get('glasses')
        if g:
            for h in (-1,1):
                ex=fx+h*(9.2-abs(T))
                r=sk.Rect.MakeLTRB(ex-7.8,-6.4,ex+7.8,7.6);rd=7.6 if g=='rd' else 3
                c.drawRoundRect(r,rd,rd,P('38bfe6ff'));c.drawRoundRect(r,rd,rd,P(K,1.7));c.drawLine(ex-3,-3.6,ex-5,.8,P('b0ffffff',1.4))
            c.drawLine(fx-1.8,-.4,fx+1.8,-.4,P(K,1.7));c.drawLine(fx-16.4,-.4,-22,-1.4,P(K,1.7))
        if st.get('tears') or mood=='cry':
            for h in (-1,1):
                ph=(st['t']*.8+h*.23)%1;ex=fx+h*11.4;p.line([(ex,7),(ex+h*.6,8+10*ph)],'a8dcff',2.4);p.oval(ex+h*.6,8+11*ph,1.9,2.5,'c8ecff',.5)
        if st.get('sweat'):
            ph=(st['t']*.7)%1;y=-9+9*ph;q=path([(fx-17,y-4),(fx-14.8,y),(fx-17,y+2.4),(fx-19.2,y)],sm=.9);p.fill(q,'a8dcff',.8)
        if st.get('blush'):
            for h in (-1,1):p.oval(fx+h*13.5,8,4.6,2.6,'70ff5f78')
    # ---- front hair
    if hs=='quiff':
        if back:p.fill(path([(-22.6,6),(-23.4,-8),(-15,-23),(0,-29),(16,-24),(23.4,-8),(22.6,6),(14,12),(0,14),(-14,12)],sm=1),hc,LW,hd);[p.line([(x,-20),(x*1.05,-4),(x*.9,9)],hd,1.2) for x in (-12,-4,5,13)]
        else:
            s=T*3.4;w=st.get('wet',0) or S.get('wet')
            if w:q=path([(-22.8,1),(-24.2,-10),(-16,-23),(2,-26.4),(17,-22),(23.6,-10),(22.6,-3),(19+s*.4,-10),(15+s,-3.6),(11+s,-12),(5+s,-4.4),(0+s,-12.4),(-7+s,-5.2),(-11+s,-12),(-17.5,-5),(-19,2)],sm=.7)
            else:q=path([(-22.8,3),(-24.6,-8),(-20,-21),(-9,-28),(4,-30),(13,-36.5),(23,-33.6),(27.4,-24.5),(24.6,-14),(21.6,-7.6),(18+s*.5,-13.6),(9+s,-15.4),(0+s,-13.4),(-8+s,-15.2),(-14.6+s*.5,-9.8),(-18.4,-1),(-19.6,3.6)],sm=.85)
            p.fill(q,hc,LW,hd,(2.4,-2.6));c.save();c.clipPath(q,sk.ClipOp.kIntersect,True)
            if not w:
                p.line([(-12,-16),(0,-23),(14,-27),(22,-25)],hl,2.2);p.line([(-4,-15.5),(7,-20),(20,-20)],hd,1.4);p.line([(-19,-9),(-13,-19),(-3,-25)],hd,1.4);p.line([(8,-30),(16,-32),(22,-30)],hl,1.4)
            c.restore()
    if hs=='long':
        if back:p.fill(path([(-23,-6),(-15,-24),(0,-28),(15,-24),(23,-6),(29,14),(32+sw,36),(26+sw,51),(10+sw,46),(0+sw,53),(-10+sw,46),(-26+sw,51),(-32+sw,36),(-29,14)],sm=1),hc,LW,hd);[p.line([(x*.6,-18),(x,8),(x*1.1+sw,40)],hd,1.3) for x in (-18,-8,3,14)]
        else:
            s=T*3
            q=path([(-23,10),(-25.4,-6),(-17,-22),(0,-28.4),(17,-23),(25,-6),(24.6,12),(20.6,8),(19+s*.4,-4),(9+s,-9.6),(-4+s,-18.6),(-7+s,-9),(-15+s*.3,0),(-19.2,12)],sm=.85)
            p.fill(q,hc,LW,hd,(2.2,-2.4));c.save();c.clipPath(q,sk.ClipOp.kIntersect,True);p.line([(-3+s,-19),(-12,-13),(-19,-2)],hd,1.3);p.line([(-2+s,-21),(10,-16),(20,-6)],hl,1.9);p.line([(0,-25),(-13,-19),(-21,-6)],hl,1.6);c.restore()
            for h in (-1,1):
                l=path([(h*24.8,2),(h*28.4,16),(h*29+sw,32),(h*23+sw*1.2,42),(h*18.6+sw,33),(h*21,18),(h*20.8,8)],sm=1);p.fill(l,hc,LW,hd,(1.6,-1.6));p.line([(h*24.6,8),(h*25.4,22),(h*23.4+sw,35)],hl,1.3)
    if S.get('ear') and not back and hs!='long':
        for h in (-1,1):p.oval(h*22.4,12,2.2,2.8,S['ear'],.8)
    if hs=='tufts':
        for h in (-1,1):p.fill(path([(h*21,-9),(h*28,-7),(h*31,1),(h*28,9),(h*22,10),(h*20,2)],sm=1),hc,LW,hd,(1,-1))
        p.line([(-5,-24),(-1,-30),(5,-27)],hc,1.6);p.line([(1,-24),(5,-29),(11,-25)],hc,1.4)
        if back:p.fill(path([(-23,-4),(-10,2),(10,2),(23,-4),(21,12),(0,18),(-21,12)],sm=.9),hc,LW,hd)
    if hs in('side','slick','white','fade'):
        s=T*3
        if back:q=path([(-22.8,5),(-23.6,-9),(-13,-24),(0,-27),(13,-24),(23.6,-9),(22.8,5),(12,12),(-12,12)],sm=1)
        elif hs=='side':q=path([(-22.8,2),(-24.6,-9),(-15,-24),(2,-28.6),(18,-24),(25,-9),(22.6,-1),(19,-7),(13+s,-12),(-3+s,-13),(-11+s,-19),(-15+s*.4,-8),(-19,3)],sm=.8)
        elif hs=='slick':q=path([(-22.8,2),(-24.2,-9),(-15,-23.5),(2,-27),(17,-23),(24.2,-9),(22.8,0),(19.6,-8),(12+s,-16),(0+s,-13),(-12+s,-16),(-19,-7)],sm=.85)
        elif hs=='fade':q=path([(-22.6,-3),(-23.6,-12),(-19,-24),(0,-28.6),(19,-24),(23.6,-12),(22.6,-3),(19,-12),(12+s,-14),(-12+s,-14),(-19,-12)],sm=.5)
        else:q=path([(-23,6),(-28,-2),(-25,-12),(-17,-23),(-3,-29),(9,-27),(20,-22),(27,-10),(27,0),(22.6,5),(20,-6),(11+s,-13),(3+s,-10),(-5+s,-15),(-15+s*.4,-9),(-20,2)],sm=.9)
        p.fill(q,hc,LW,hd,(2,-2.4))
        if hs in('side','slick'):p.line([(-9+s,-19),(3,-23),(16,-18)],hl,1.7)
    if hs=='bun':
        q=path([(-22.8,4),(-24.4,-8),(-15,-23.6),(0,-27.4),(15,-23.6),(24.4,-8),(22.8,4),(18,-7),(8+T*3,-14),(-6+T*3,-13),(-17,-6)],sm=.9) if not back else path([(-22.8,5),(-23.6,-9),(-13,-24),(0,-27),(13,-24),(23.6,-9),(22.8,5),(0,14)],sm=1);p.fill(q,hc,LW,hd,(2,-2.4));p.line([(-14,-14),(-2,-21),(12,-18)],hl,1.6)
    if hs=='curly':
        for i in range(7):a=-pi*.93+i*pi*.86/6;p.oval(18.6*cos(a)+T*2,17.4*sin(a)-5.6,7,6,hc,.0);p.oval(18.6*cos(a)+T*2+1.4,17.4*sin(a)-7,3.4,2.8,hl)
        if back:p.oval(0,-2,23,22,hc);
    if S.get('band'):p.fill(path([(-23,-6),(-22,-12),(0,-16),(22,-12),(23,-6),(0,-10)],sm=.8),S['band'],1.1)
    if hs in('cap','beanie','fedora','sombrero'):
        cc=S['cap'];cd=dk(cc,.7);p.fill(path([(-22.6,2),(-24,-6),(-20,-10),(-18.6,0)],sm=.7),hc,1.1)
        if hs=='cap':p.fill(path([(-24,-7),(-22,-20),(-6,-29),(10,-27),(22,-18),(25,-8),(10,-10),(-8,-10)],sm=.9),cc,LW,cd);p.fill(path([(8,-12),(24,-13),(36,-7),(33,-4.6),(20,-7.6),(6,-8)],sm=.8),cd,LW)
        if hs=='beanie':p.fill(path([(-24,-6),(-23,-20),(-8,-32),(8,-32),(23,-20),(24,-6)],sm=.9),cc,LW,cd);p.fill(path([(-25,-4),(-25,-12),(0,-15),(25,-12),(25,-4),(0,-8)],sm=.5),lt(cc,.15),LW,cd)
        if hs=='fedora':p.fill(path([(-19,-11),(-17,-31),(-6,-36),(0,-33),(7,-36),(18,-31),(20,-11)],sm=.8),cc,LW,cd);p.fill(path([(-19,-12),(-18.4,-18),(19,-18),(20,-12)],sm=.2),'c9a03a',1);p.fill(path([(-34,-10),(-20,-15),(0,-14),(20,-15),(35,-11),(20,-7),(0,-6),(-20,-7)],sm=.9),cc,LW,cd)
        if hs=='sombrero':p.fill(path([(-15,-13),(-12,-34),(0,-41),(12,-34),(15,-13)],sm=.9),cc,LW,cd);p.fill(path([(-46,-15),(-30,-9),(0,-12),(30,-9),(46,-15),(38,-3),(0,-5),(-38,-3)],sm=.9),cc,LW,cd);[p.oval(-36+i*9,-6.4-abs(i-4)*.2,1.6,1.6,'c93a34') for i in range(9)]
def lerp(a,b,u):return a+(b-a)*u
POSE={ # near hand (x,y,angle,shape), far hand, extras
'idle':dict(N=(-25,-80,95,'relax'),F=(25,-80,85,'relax')),
'talk':dict(N=(-25,-80,95,'relax'),F=(50,-120,-40,'open')),
'talk2':dict(N=(-50,-120,-140,'open'),F=(51,-121,-40,'open')),
'shout':dict(N=(-46,-134,-125,'spread'),F=(48,-140,-50,'spread'),lean=5,hy=4),
'point':dict(N=(-25,-80,95,'relax'),F=(66,-134,-6,'point'),lean=3),
'pointup':dict(N=(-25,-80,95,'relax'),F=(42,-146,-80,'point')),
'shrug':dict(N=(-50,-116,-150,'open'),F=(50,-116,-30,'open'),tilt=6),
'cross':dict(N=(15,-112,-20,'fist'),F=(-13,-107,200,'fist')),
'hips':dict(N=(-21,-90,20,'fist'),F=(21,-90,160,'fist'),eb=1),
'phone':dict(N=(-25,-80,95,'relax'),F=(24,-118,-80,'grip'),nod=2,tilt=5),
'cup':dict(N=(-25,-80,95,'relax'),F=(27,-112,-20,'grip')),
'watch':dict(N=(-8,-110,-20,'point'),F=(6,-116,195,'fist'),nod=3,tilt=6),
'face':dict(N=(-25,-80,95,'relax'),F=(20,-172,-125,'open'),nod=5,tilt=8),
'headgrab':dict(N=(-22,-176,-70,'spread'),F=(22,-176,-110,'spread')),
'clap':dict(N=(4,-122,-50,'open'),F=(14,-122,-120,'open')),
'hold':dict(N=(6,-108,-10,'grip'),F=(28,-108,-20,'grip')),
'offer':dict(N=(-24,-82,95,'relax'),F=(48,-122,-10,'open'),lean=4),
'up':dict(N=(-34,-186,-100,'fist'),F=(34,-186,-80,'fist'),hy=-3),
'wave':dict(N=(-25,-80,95,'relax'),F=(38,-168,-80,'spread')),
'think':dict(N=(12,-106,-10,'fist'),F=(13,-126,-75,'fist'),tilt=6,nod=2),
'grab':dict(N=(-25,-84,95,'relax'),F=(58,-112,0,'grip'),lean=-7),
'heart':dict(N=(4,-122,-30,'open'),F=(22,-90,85,'relax')),
'stop':dict(N=(-40,-126,-110,'spread'),F=(56,-138,-65,'spread'),lean=-4),
'reach':dict(N=(-30,-100,160,'open'),F=(64,-128,-12,'spread'),lean=16),
'shoot':dict(N=(6,-196,-80,'open'),F=(22,-200,-80,'open'),hy=-4),
'table':dict(N=(-20,-98,20,'relax'),F=(26,-98,160,'relax')),
'chin':dict(N=(-14,-98,10,'relax'),F=(15,-138,-100,'fist'),tilt=8),
'kneel':dict(N=(-20,-84,60,'relax'),F=(46,-128,-15,'grip'),kneel=1),
}
def pose_mix(a,b,u):
    A,B=POSE[a],POSE[b];o={}
    for k in('N','F'):o[k]=tuple(lerp(A[k][i],B[k][i],u) for i in range(3))+((B if u>.45 else A)[k][3],)
    for k in('lean','hy','tilt','nod','kneel','eb'):o[k]=lerp(A.get(k,0),B.get(k,0),u)
    return o
def draw(c,who,st):
    """st: x,y (px feet), s(px per cm), d, T, pose dict (from pose_mix), mood, t, gait('walk'/'run'/None), ph, mouth, vis, blink, gaze, props{N:..,F:..}, back, sit"""
    S=SPEC[who];p=Pen(c);k=st['s']*S.get('h',1);t=st['t'];po=dict(st['pose']);c.save();c.translate(st['x'],st['y']);c.scale(k*st['d'],k);c.rotate(st.get('rot',0));back=st.get('back')
    fem=S.get('fem');bel=S.get('belly',0);tc=S['tc'];td=dk(tc,.7);top=S['top'];br=sin(t*2.1+sum(map(ord,who))%7)*.7
    sw=17 if fem else 20;sw-=2 if S.get('thin') else 0
    g=st.get('gait');ph=st.get('ph',0);lean=po.get('lean',0)+st.get('lean',0);hy=-86-EX+po.get('hy',0)+st.get('hy',0);hx=0;kn=po.get('kneel',0)
    fN=[-9,0,0];fF=[10,0,0]
    if g=='walk':
        for f,o in((fN,0),(fF,pi)):f[0]=24*cos(ph+o);f[1]=-max(0,-sin(ph+o))*11;f[2]=-18*max(0,-sin(ph+o))+8*max(0,cos(ph+o))*-1
        hy+=2.2*cos(2*ph);lean+=3;po['N']=(-14-26*cos(ph),-86-5*abs(cos(ph)),90+22*cos(ph),'relax') if not st.get('fixN') else po['N'];po['F']=(14+26*cos(ph),-86-5*abs(cos(ph)),90-22*cos(ph),'relax') if not st.get('fixF') else po['F']
    if g=='run':
        for f,o in((fN,0),(fF,pi)):f[0]=40*cos(ph+o)-4;f[1]=-max(0,-sin(ph+o))*34-4;f[2]=58*max(0,-sin(ph+o))
        hy+=5*cos(2*ph)-1;lean+=15
        if not st.get('fixN'):po['N']=(2-34*cos(ph),-112-10*cos(ph)*-1,-20+40*cos(ph),'fist')
        if not st.get('fixF'):po['F']=(12+34*cos(ph),-112-10*cos(ph),-20-40*cos(ph),'fist')
    if st.get('sit'):hy=-54;fN=[30,0,0];fF=[40,0,0]
    if kn>0:hy=lerp(hy,-58,kn);fN=[lerp(-9,-38,kn),0,lerp(0,50,kn)];fF=[lerp(10,24,kn),0,0]
    lc=S['leg'];ld=dk(lc,.72);lw=11.5 if fem else 13.5
    # back arm / legs
    def leg(f,ox,shade):
        a=(hx+ox,hy);b=(f[0],f[1]-7);L=1. if (g=='run' or kn>0 or st.get('sit') or (g and f[1]<-2)) else min(1,max(.9,(hypot(a[0]-b[0],a[1]-b[1])+.7)/94.5));kk,b=ik(a,b,49*L,45.5*L,-1)
        col=dk(lc,.86) if shade else lc
        if S.get('short'):
            p.limb([a,kk,b],9.5,S['skin']);p.limb([a,(lerp(a[0],kk[0],.8),lerp(a[1],kk[1],.8))],17,col)
            c.drawLine(lerp(kk[0],b[0],.62),lerp(kk[1],b[1],.62),b[0],b[1],P('ffffff',9.6))
        elif S.get('fem') and top=='dress':p.limb([a,kk,b],9,lc)
        else:p.limb([a,kk,b],lw,col)
        boot=fem and top=='coat'
        c.save();c.translate(b[0],b[1]);c.rotate(f[2]);sc=S['shoe'];m=1
        if boot:p.fill(path([(-6.2,-24),(6.2,-24),(6,-2),(14,1),(15.5,7),(-6.5,7)],sm=.35),sc,LW*.9,dk(sc,.7),(1.5,-1.5));c.drawRect(sk.Rect.MakeLTRB(-6.5,5.4,15.5,7.6),P(K))
        elif fem:p.fill(path([(-5,-2),(4,-3),(14,4),(15,7),(-4,7)],sm=.6),sc,LW*.9,dk(sc,.7),(1,-1))
        else:
            p.fill(path([(-7,-5),(4,-6),(9,-2),(17,1),(18,7),(-7.5,7)],sm=.6),sc,LW*.95,dk(sc,.78),(1.4,-1.4));p.rr(-8,4.6,26,3,1.4,'ffffff' if sc[0] in 'fd' else dk(sc,.6),.7)
            if sc[0]=='f':[c.drawLine(3+i*2.6,-4+i*1.1,6+i*2.6,-1.6+i*1.1,P(K,1)) for i in range(3)]
        c.restore()
    shN=(-sw+3,-133-0);shF=(sw-3,-133)
    # torso frame: rotate about hip
    def tf(q,l=lean):
        a=radians(l);x,y=q[0]-hx,q[1]+86;return (hx+x*cos(a)-y*sin(a),hy+x*sin(a)+y*cos(a))
    slv=S.get('sl') or tc;aw=11.5 if fem else (15 if top=='puffer' else 12.5);bare=top in('jersey',) or (top=='dress' and who!='wife')
    def arm(key,behind):
        sh=shN if key=='N' else shF;x,y,a,shp=po[key];b=tf((x,y+br*.6));s0=tf((sh[0],sh[1]+br*.4));bend=(-1 if key=='F' else 1)
        if po.get('eb',0)>.5:bend=-bend
        if g=='run':bend=1
        bend=st.get('bend'+key,bend)
        side=1 if key=='F' else -1
        if g!='run' and 'bend'+key not in st:
            e1,_=ik(s0,b,28,27,1);e2,_=ik(s0,b,28,27,-1);bend=1 if e1[1]+.3*side*e1[0]>e2[1]+.3*side*e2[0] else -1
        e,b=ik(s0,b,28,27,bend);col=S['skin'] if bare else slv;cd=dk(col,.62 if behind else .72)
        if behind:col=dk(col,.86)
        ha=radians(a+lean);cf=(lerp(e[0],b[0],.82),lerp(e[1],b[1],.82));u=(b[0]-e[0],b[1]-e[1]);U=hypot(*u)+1e-6
        pr=st.get('props',{}).get(key)
        if pr and pr not in('phoneb','ring','watch','money','fork','cup'):pass
        # forearm skin near the wrist
        p.limb([(lerp(e[0],b[0],.6),lerp(e[1],b[1],.6)),b],7.5,S['skin'])
        if bare:p.limb([s0,e,b],8.8 if fem else 11,S['skin']);p.limb([s0,(lerp(s0[0],e[0],.3),lerp(s0[1],e[1],.3))],13 if fem else 15,tc)
        elif who=='you_s':p.limb([s0,e,b],9.5,S['skin']);p.limb([s0,e],aw,col,cd)
        else:
            p.limb([s0,e,cf],aw,col,cd)
            if top=='puffer':
                for A,B,n in((s0,e,3),(e,cf,2)):
                    for i in range(n):
                        v=(i+.6)/n;m=(lerp(A[0],B[0],v),lerp(A[1],B[1],v));q=(B[0]-A[0],B[1]-A[1]);l=hypot(*q)+1e-6;nx,ny=-q[1]/l,q[0]/l;c.drawLine(m[0]-nx*6.6,m[1]-ny*6.6,m[0]+nx*6.6,m[1]+ny*6.6,P(cd,1.5))
            if top in('puffer','hoodie','coat','suit','blazer','cardigan','vest','plaid'):
                w=(lerp(e[0],b[0],.76),lerp(e[1],b[1],.76));cc={'suit':S['under'],'blazer':S['under'],'vest':slv}.get(top,dk(tc,.82));c.drawLine(*w,*cf,P(K,aw+2*LW-1,0)) if 0 else None;p.limb([w,(lerp(e[0],b[0],.84),lerp(e[1],b[1],.84))],aw*.86,cc)
        if key=='F' and (who[:3]=='you') and st.get('watchon',1):
            w=(lerp(e[0],b[0],.9),lerp(e[1],b[1],.9));c.save();c.translate(*w);c.rotate(degrees(atan2(u[1],u[0])));p.rr(-2.4,-5.2,4.8,10.4,1.5,'6b3a26',1);p.oval(0,0,4.4,4.4,'d9a441',1);p.oval(0,0,3,3,st.get('wc','a8f0c0'));c.restore()
        hs=1.02 if not fem else .86
        OH=dict(mug=1.35,cake=1.25,ring=1.75,watch=1.7,tray=1.2)
        if pr and pr not in('money',) and pr not in OH:prop(p,pr,b[0]+cos(ha)*4,b[1]+sin(ha)*4,st.get('pa',0),st.get('ps',1.15))
        hand(p,b[0]+u[0]/U*2,b[1]+u[1]/U*2,ha,shp,S['skin'],hs,(1 if key=='F' else -1)*(-1 if shp=='relax' and y>-100 else 1))
        if pr in OH:prop(p,pr,b[0]+cos(ha)*(9 if pr!='cake' else 13),b[1]-(9 if pr!='cake' else 6),0,OH[pr])
        if pr=='money':prop(p,pr,b[0]+cos(ha)*8,b[1]-4,0,1.1)
    far_b=st.get('farback',g in('walk','run'));near_b=st.get('nearback',0)
    if hasattr(st,'x'):pass
    hc_=S['hair'];a=radians(lean)
    if far_b:arm('F',1)
    if near_b:arm('N',1)
    leg(fF,5.5,1);leg(fN,-5.5,0)
    # torso
    c.save();c.translate(hx,hy);c.rotate(lean);c.translate(0,86)
    bl=bel;hip=15 if fem else 15.5;wa=(12 if fem else 15.6)+bl*.9
    if top in('coat',):hem=-44;q=path([(-sw,-137),(-sw-1,-128),(-wa-1,-106),(-hip-6-1.2*sin(t*3),hem),(hip+7+1.2*sin(t*3+1),hem),(wa+1,-106),(sw+1,-128),(sw,-137),(7,-141),(-7,-141)],sm=.55)
    elif top=='dress':hem=-50;q=path([(-sw+2,-137),(-sw+1,-126),(-wa,-106),(-hip-7-1.4*sin(t*3),hem),(hip+8+1.4*sin(t*3+1),hem),(wa,-106),(sw-1,-126),(sw-2,-137),(7,-134),(-7,-134)],sm=.55)
    else:
        hem=-82 if top not in('shirt','jersey') else -80;w2=hip+(3.2 if top in('puffer','hoodie') else 1.4);q=path([(-sw,-137.5),(-sw-1.6,-127),(-wa-(2 if top=='puffer' else 0),-104),(-w2-bl*.55,hem),(w2+bl,hem),(wa+bl*.5+(2 if top=='puffer' else 0),-103),(sw+1.6,-127),(sw,-137.5),(7,-142),(-7,-142)],sm=.5)
    base=S['under'] if (top in('puffer','suit','blazer','cardigan') and not back) else tc
    p.fill(q,base,LW,dk(base,.78));c.save();c.clipPath(q,sk.ClipOp.kIntersect,True);o=st['T']*4
    if back:
        c.drawLine(0,-138,0,hem,P(td,1.3)) if top in('suit','blazer','coat') else None
        if top=='puffer':[p.line([(-26,y),(0,y+2.4),(26,y)],td,1.6) for y in range(-128,-82,11)]
    elif top=='puffer':
        for h in(-1,1):
            j=path([(o+h*6.5,-143),(o+h*8.5,-120),(o+h*9.5,-78),(h*34,-78),(h*34,-145)],sm=0);c.drawPath(j,P(K,2.8));c.drawPath(j,P(tc if h>0 else dk(tc,.86)))
            for y in range(-127,-82,11):p.line([(o+h*9.4,y),(h*17,y+2.6),(h*29,y+.4)],td,1.6);p.line([(o+h*11,y-6),(h*18,y-4)],lt(tc,.28),1.5) if h>0 else 0
            c.drawLine(o+h*8.5,-120,o+h*9.5,-80,P('f2c25a',1))
        p.line([(o-3,-120),(o-1,-112)],'d9d2da',1.2)
    elif top in('suit','blazer'):
        for h in(-1,1):
            j=path([(o+h*8,-144),(o+h*5,-122),(o+h*1.2,-102),(o+h*2.6,-78),(h*40,-78),(h*40,-145)]);c.drawPath(j,P(K,2.4));c.drawPath(j,P(tc if h>0 else dk(tc,.86)));l=path([(o+h*7,-143),(o+h*15,-131),(o+h*10.6,-127),(o+h*2,-103),(o+h*4.4,-122)]);c.drawPath(l,P(K,2));c.drawPath(l,P(lt(tc,.12)))
        p.oval(o+2.6,-95,1.2,1.2,K);p.oval(o+2.6,-88,1.2,1.2,K);c.drawRect(sk.Rect.MakeXYWH(11+o*.4,-122,7,1.8),P('f7f4f2'))
        if S.get('tie'):p.fill(path([(o-2.4,-139),(o+2.4,-139),(o+1.8,-134),(o+3.6,-110),(o,-104),(o-3.6,-110),(o-1.8,-134)]),S['tie'],1,dk(S['tie'],.7),(1,-1));[c.drawLine(o-3,-130+i*8,o+3,-127+i*8,P(lt(S['tie'],.4),1.2)) for i in range(3)]
    elif top=='coat':
        c.drawLine(o+2,-128,o+3,hem,P(K,1.8));p.rr(-30,-108,60,5.4,1,dk(tc,.62),.9);p.rr(o-2,-109,8,7.4,1.4,'f7dd8a',1)
        for h in(-1,1):l=path([(o+h*2,-142),(o+h*15,-136),(o+h*12.4,-126),(o+h*3,-113)]);c.drawPath(l,P(K,2));c.drawPath(l,P(lt(tc,.16)));p.line([(h*9,-84),(h*15,-86)],td,1.6)
        for y in(-98,-84,-70):p.oval(o+7.4,y,1.4,1.4,K)
    elif top in('vest',):
        c.drawPath(path([(-40,-145),(40,-145),(40,-120),(0,-120),(-40,-120)]),P(slv)) if 0 else None
        v=path([(o-11,-144),(o,-117),(o+11,-144)]);c.drawPath(v,P(K,2.6));c.drawPath(v,P(S['under']))
        if S.get('tie'):p.fill(path([(o-2.2,-139),(o+2.2,-139),(o+3,-122),(o,-117),(o-3,-122)]),S['tie'],1)
        [p.oval(o+.5,y,1.1,1.1,'f2c25a') for y in(-108,-99,-90)]
        if who=='kevin':[p.line([(-30,y),(30,y)],lt(tc,.25),1.4) for y in(-106,-101)]
    elif top=='cardigan':
        for h in(-1,1):j=path([(o+h*9,-145),(o+h*3,-112),(o+h*2,-78),(h*40,-78),(h*40,-145)]);c.drawPath(j,P(K,2.4));c.drawPath(j,P(tc if h>0 else dk(tc,.86)));c.drawLine(o+h*9,-143,o+h*3.2,-112,P(dk(tc,.7),2.4));[p.line([(h*x,-128),(h*x,-82)],dk(tc,.86),1) for x in(12,17,22)]
        [p.oval(o+3.4,y,1.4,1.4,'f0dfb0',.5) for y in(-108,-99,-90)]
    elif top=='plaid':
        for i in range(-3,5):c.drawLine(i*7,-145,i*7+bl*.2*i,-78,P(lt(tc,.25),1.5));c.drawLine(-34,-140+(i+3)*8,38,-140+(i+3)*8,P(dk(tc,.6),1.7))
        c.drawLine(o,-140,o+2,-80,P(K,1.5));[p.oval(o+3,y,1,1,'ffffff') for y in(-128,-117,-106,-95)]
    elif top=='hoodie':
        for h in(-1,1):p.line([(o+h*4,-136),(o+h*4.6,-120)],'ffffff',1.6)
        p.line([(-12,-84),(-8,-98),(10,-98),(14,-84)],td,1.6)
    elif top=='shirt':
        c.drawLine(o,-140,o+1,-78,P('b9b2c6',1.3));[p.oval(o+2.4,y,1,1,'b9b2c6') for y in(-126,-114,-102,-90)];p.line([(-14,-118),(-8,-108)],'d5cfdc',1.5);p.line([(12,-104),(7,-94)],'d5cfdc',1.5)
    elif top=='dress':
        p.line([(-wa-2,-105),(0,-103),(wa+2,-105)],dk(tc,.6),2.6);[p.line([(x*.7,-100),(x*1.1,-54)],td,1.3) for x in(-14,-5,6,15)]
    elif top=='jersey':
        c.drawLine(-18,-140,-17,-80,P(S['under'],2.4));c.drawLine(18,-140,17,-80,P(S['under'],2.4))
        F=sk.Font(sk.Typeface.MakeDefault() if 0 else None,20);p.line([(o-5,-124),(o-1,-124),(o-1,-104)],S['under'],3,0);p.line([(o+4,-124),(o+10,-124),(o+5,-104)],S['under'],3,0)
    c.restore()
    # neck, collar
    ty=-141;p.limb([(0,-134),(st['T']*1.5,-146)],10 if fem else 12.5,S['skin'],dk(S['skin'],.72))
    if top=='dress' and not back:p.fill(path([(o-10,-139),(o,-127),(o+10,-139)],sm=.4),S['skin'],0,dk(S['skin'],.86))
    if top=='puffer':
        for h in(-1,1):p.fill(path([(o*.6+h*3,-133.5),(h*12.5+o*.3,-150),(h*17,-146),(h*18,-134),(h*11,-129.5)],sm=.6),lt(tc,.05) if h>0 else dk(tc,.86),LW,td,(1.4,-1.4))
    elif top in('suit','blazer','shirt','plaid','cardigan','vest'):
        u=S['under'] if top!='plaid' else tc
        for h in(-1,1):p.fill(path([(o*.8,-135),(h*8+o*.3,-145),(h*11,-139),(h*7+o*.6,-131)]),u,1.1,dk(u,.85),(1,-1))
        if S.get('bow'):p.fill(path([(o-7,-139),(o,-136),(o+7,-139),(o+7,-131),(o,-134),(o-7,-131)]),S['bow'],1)
    elif top=='hoodie':p.fill(path([(-14,-134),(-13,-145),(0,-140),(13,-145),(14,-134),(0,-127)],sm=.8),dk(tc,.9),LW,td)
    if S.get('scarf'):
        sc=S['scarf'];p.fill(path([(-14,-134),(-13,-146),(0,-141),(13,-146),(14,-134),(0,-127)],sm=.9),sc,LW,dk(sc,.7),(1.5,-2));f=st.get('sway',0);p.fill(path([(o+3,-132),(o+11,-133),(o+12+f*1.5,-106),(o+4+f*1.5,-105)],sm=.4),sc,LW,dk(sc,.7),(1.4,-1.4));[c.drawLine(o+4.5+f*1.3,-110-i*7,o+11.5+f*1.3,-111-i*7,P(lt(sc,.4),1.4)) for i in range(2)]
    # head
    c.save();c.translate(st['T']*2.4,-141+po.get('nod',0)*.6);c.scale(.92,.92);c.rotate(po.get('tilt',0)+st.get('tilt',0)-lean*.55+sin(t*1.7+1)*.7);c.translate(0,-23.2+br*.35);head(p,S,dict(st));c.restore()
    c.restore()
    if not near_b:arm('N',0)
    if not far_b:arm('F',0)
    c.restore()

def pigeon(c,t,bagel=0,fly=0,d=1,s=1,mood=0):
    """origin = feet; ~26 cm tall (cartoon)"""
    p=Pen(c);c.save();c.scale(d*s,s);b=sin(t*3)*.6
    if fly:c.translate(0,-6+2*sin(t*22))
    else:
        for x in(-2,3):c.drawLine(x,-6,x+.5,-1,P('e8745a',1.5));c.drawLine(x-1.5,-.6,x+3,-.6,P('e8745a',1.4))
    p.fill(path([(-19,-7),(-8,-6),(-6,-13),(-17,-11)],sm=.4),'6d7390',1.2,'4d5270')
    p.fill(path([(-12,-9),(-4,-4.5),(7,-6),(11,-14),(8,-20),(0,-17),(-9,-14)],sm=1),'9aa3bd',1.3,'757d9c')
    p.fill(path([(4,-16),(3,-25),(9,-30),(15,-26),(14,-19),(11,-13)],sm=1),'5f8f8c',1.3,'6b4a94')
    c.save();c.translate(9+b*.6,-28);p.oval(0,0,6,5.6,'8a93b0',1.3);p.oval(2,-1.4,2.4,2.6,'ff9f3a',.7);p.oval(2.4,-1.3,1.2,1.4,K);c.drawLine(-.4,-4.4 if mood else -3.6,4.6,-3.2,P(K,1.3))
    p.fill(path([(5,-1.6),(11,.6),(5,2)]),'f0b050',.9)
    if bagel:prop(p,'bagel',12,4,10,.9)
    c.restore()
    if fly:
        w=sin(t*24);p.fill(path([(4,-15),(-3,-19-20*w),(-18,-22-22*w),(-12,-12-6*w),(-6,-11)],sm=.7),'b8bfd4',1.3,'7e86a4');p.line([(-14,-19-19*w),(-7,-14-8*w)],'5a607c',1.4)
    else:p.fill(path([(4,-15),(-3,-17),(-15,-10),(-8,-8),(3,-8)],sm=.8),'b8bfd4',1.1,'8d95b2');p.line([(-11,-10),(-2,-9)],'5a607c',1.5);p.line([(-8,-12.6),(1,-11)],'5a607c',1.3)
    c.restore()
def dog(c,t,d=1,s=1,walk=0,shoes=4):
    """small dachshund in laced shoes; origin = feet"""
    p=Pen(c);c.save();c.scale(d*s,s);w=sin(t*9)
    c.save();c.translate(-22,-19);c.rotate(-40+14*w);p.fill(path([(0,-2),(-15,-1),(-16,1),(0,3)],sm=.6),'a8623a',1.3);c.restore()
    for i,x in enumerate((-17,-11,12,18)):
        o=(5*sin(t*11+i*1.7) if walk else 0);u=max(0,(3*cos(t*11+i*1.7))) if walk else 0;c.save();c.translate(x+o,-u);cc=dk('a8623a',.85) if i%2 else 'a8623a'
        p.fill(path([(-2.6,-13),(2.6,-13),(2.2,-3),(-2.2,-3)]),cc,1.2)
        if i<shoes:p.fill(path([(-3.4,-6.4),(1.8,-6.4),(6.4,-2.6),(6.4,0),(-3.4,0)],sm=.5),['e0343f','f4b52c','1f8a88','2f62c4'][i],1.2);c.drawLine(-3,-.8,6,-.8,P('ffffff',1.4));p.line([(0,-6),(3,-4)],'ffffff',1);p.line([(1.4,-7.4),(3.2,-5)],'ffffff',.9)
        c.restore()
    p.fill(path([(-24,-18),(-18,-25),(0,-24.4),(18,-26),(24,-20),(20,-10),(0,-10),(-20,-10)],sm=.9),'b87042',1.5,'8d5030');p.fill(path([(4,-26),(14,-27),(18,-9),(6,-9)],sm=.5),'e0343f',1.1) if 0 else None
    c.save();c.translate(24,-30);c.rotate(4*sin(t*2));p.fill(path([(-9,2),(-7,-9),(4,-11),(11,-4),(20,-1),(20,5),(8,8),(-4,9)],sm=.8),'b87042',1.5,'8d5030');p.oval(20,-.4,2.6,2.2,K);p.oval(5.4,-4,2.5,3,K);p.oval(6.2,-5.2,.9,1,'ffffff');p.line([(9,5),(14,5.6),(18,3.6)],K,1.2);p.fill(path([(12,5.6),(17,5),(16,11),(13,11)],sm=.8),'f0787f',.9)
    p.fill(path([(-6,-9),(1,-7),(0,7),(-6,12+w),(-11,5)],sm=.9),'7d4226',1.3);c.restore()
    p.line([(9,-24),(15,-12)],'e0343f',3.4);c.restore()
