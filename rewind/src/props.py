"""Hand props (skia vector, cm units)."""
import skia as sk
from math import *
from ink import *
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
    if n=='box':
        q=path([(-11,-9),(11,-9),(11,6),(-11,6)]);p.fill(q,'fbf8f4',1.4);p.cel(q,5);q=path([(-12.4,-13),(12.4,-13),(12.4,-7.4),(-12.4,-7.4)]);p.fill(q,'ffffff',1.3);p.cel(q,4);c.drawRect(sk.Rect.MakeXYWH(-2,-13,4,19),P('e8748a'));p.fill(path([(0,-13),(-9,-19),(-8,-12.6)],sm=.7),'e8748a',1);p.fill(path([(0,-13),(9,-19),(8,-12.6)],sm=.7),'e8748a',1)
    if n in('shoe','shoes'):
        for i,x0 in enumerate((0,) if n=='shoe' else (-5.4,4.6)):
            c.save();c.translate(x0,i*1.2);q=path([(-4,-6),(.8,-6.2),(2,-3.4),(6.4,-1.8),(6.8,1.4),(-4.4,1.4)],sm=.45);p.fill(q,'ffd35a',1.1);p.cel(q,2);c.drawLine(-4,.8,6.4,.8,P('ffffff',1.3));p.line([(1.4,-4.8),(4.2,-2.4)],'ffffff',.9);p.line([(0,-3.6),(2.6,-1.6)],'ffffff',.9);p.line([(1.4,-5.4),(-.6,-8),(2.2,-8.4),(1.4,-5.4)],'e0343f',.8);c.restore()
    if n=='notebook':p.rr(-7,-15,14,18,1.4,'e0862f',1.3);p.rr(-5,-13,10,14,.6,'fbf8f0');[c.drawLine(-4,-10.5+i*3,3.6-(i%2)*2,-10.5+i*3,P('6a6488',.9)) for i in range(4)];[c.drawCircle(-5+i*3.4,-15,.9,P(K)) for i in range(4)]
    if n=='news':
        for h in(-1,1):q=path([(0,-20),(h*21,-24),(h*21,8),(0,12)]);p.fill(q,'efe9dd',1.4,'cfc6c8' if h<0 else None);[c.drawLine(h*3,-13+i*4,h*18,-15+i*4,P('8a8496',1)) for i in range(5)]
        c.drawLine(3,-17,18,-20,P(K,2.6));c.drawLine(-18,-20,-3,-17,P(K,2.6))
    if n=='beer':p.fill(path([(-3.6,3),(3.6,3),(3.6,-9),(1.5,-14),(1.5,-20),(-1.5,-20),(-1.5,-14),(-3.6,-9)],sm=.3),'8a4a1c',1.3,'5e3014');p.rr(-3.4,-7,6.8,6,.4,'ffe9a8',.6)
    if n=='burrito':q=path([(-4.6,5),(4.6,5),(5.4,-12),(0,-15),(-5.4,-12)],sm=.6);p.fill(q,'eed7a2',1.3);p.cel(q,3);p.fill(path([(-5,5),(5,5),(5.4,-4),(-5.4,-4)],sm=.2),'c9ccd9',1.1);[p.oval(x,-13+abs(x)*.3,1.2,1,co) for x,co in((-2,'79b545'),(0,'c0502f'),(2.4,'f4b52c'))]
    if n=='bag':q=path([(-15,-12),(15,-12),(17,8),(-17,8)],sm=.3);p.fill(q,'b04a5a',1.5);p.cel(q,5);c.drawPath(path([(-9,-12),(-7,-25),(7,-25),(9,-12)],False,.8),P(K,3.6));c.drawPath(path([(-9,-12),(-7,-25),(7,-25),(9,-12)],False,.8),P('8a3446',2));p.rr(-3,-9,6,4,1,'f4c95d',.8)
    if n=='wallet':p.rr(-9,-10,18,13,1.6,'6b4630',1.3);p.rr(-7.6,-12.4,14,4,.6,'8fc98a',.8)
    if n=='key':c.drawCircle(0,-3,3,P(K,3.4));c.drawCircle(0,-3,3,P('d9dbe6',1.6));c.drawLine(0,0,0,9,P(K,3));c.drawLine(0,0,0,9,P('d9dbe6',1.4))
    if n=='board':p.rr(-14,-9,28,16,1,'5a3a2a',1.3);[c.drawRect(sk.Rect.MakeXYWH(-12+i*4,-7+j*4,4,4),P('f3e6c8' if (i+j)%2 else '7a4a32')) for i in range(6) for j in range(3)]
    c.restore()
