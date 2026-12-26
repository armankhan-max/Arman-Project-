import skia as sk,random
from math import *
import rig,comp,inserts
from rig import *
from comp import ease,back,glow,OWD,OHT
def clock3(cv,t,u,d,p):
    """3:00, 3:05, 3:07"""
    i=0 if u<.24 else (1 if u<.5 else 2);inserts.clock(cv,t-[0,.24*d,.5*d][i],u,.8,{'m0':[-1,0,5][i],'m1':[0,5,7][i]})
def dogfx(cv,t,u,d,p):
    """Biscuit the dog, waiting by a gate"""
    rig.use(cv);cv.save();cv.translate(620,1010);cv.scale(2.5,2.5);rig.OW=2.6;cv.drawOval(sk.Rect.MakeLTRB(-60,-8,75,10),P('6a2a4a',a=.35,blur=5))
    for x in(-150,-60):rr(x-6,-150,12,150,3,'fff4e6',2.6,3);oval(x,-154,9,9,'fff4e6',2.6)
    for y in(-120,-70,-25):rr(-150,y,90,9,2,'fff4e6',2.2,2)
    for x in(-130,-112,-95,-78):rr(x-3,-138,7,132,2,'fff4e6',2.0,2)
    w=sin(t*13);b='d99a52';p_=sk.Path();p_.moveTo(-26,-14);p_.quadTo(-58,-20,-54-6*w,-52);c=cv;cv.drawPath(p_,P(INK,14));cv.drawPath(p_,P(b,9))
    shape(smooth([(-32,-4),(-34,-34),(-12,-66),(16,-72),(28,-40),(30,-4)],k=.95),b,2.6,6);[rr(x,-26,13,27,6,b,2.6,3) for x in(4,20)];shape(smooth([(8,-62),(24,-62),(24,-30),(14,-22),(6,-34)],k=.9),'fff0d8',0,0)
    cv.save();cv.translate(16,-88);cv.rotate(-6+4*sin(t*1.7));oval(0,0,27,25,b,2.6,5);shape(smooth([(-24,-16),(-40,-8),(-42,16),(-30,22),(-20,4)],k=.95),'8a4f2a',2.6,3);shape(smooth([(14,-20),(30,-24),(38,-4),(32,10),(22,-4)],k=.95),'8a4f2a',2.6,3)
    oval(15,8,16,12,'fff0d8',2.4);oval(22,1,6,4.6,'2a1446');[oval(x,-6,3.6,4.8,'2a1446') for x in(0,16)];[cv.drawCircle(x-1,-8,1.3,P('ffffff')) for x in(0,16)];shape(path(('m',10,15),('q',18,18,22,14),('q',22,28+2*sin(t*9),15,27),('q',9,26,10,15)),'f07f8c',1.8,0);cv.restore()
    rr(-2,-70,34,7,3,'e2574a',2.2);oval(16,-60,5,5,'ffd35a',1.8);cv.restore();rig.OW=2.7
def birdfx(cv,t,u,d,p):
    rig.use(cv);q=ease(t/max(1,d));x=760+520*q;y=560-300*q+18*sin(t*5);cv.save();cv.translate(x,y);s=1.9-.9*q;cv.scale(s,s);rig.OW=3;f=sin(t*17)
    shape(smooth([(-34,-16),(-62,-46*f-8),(-22,-34*f),(4,-10)],k=.9),'3f7fd0',3,2);shape(smooth([(-46,6),(-24,-14),(10,-18),(34,-8),(30,12),(0,20),(-26,14)],k=.95),'5aa0e8',3,4);shape(path(('m',-42,4),('l',-72,-6),('l',-66,14)),'3f7fd0',3,0);oval(8,8,16,9,'ffd8a0');shape(path(('m',32,-4),('l',48,2),('l',31,7)),'f2b030',2.4,0);oval(22,-6,3.4,4,'2a1446');shape(smooth([(-18,-6),(-40,-52*f),(-4,-44*f),(12,-8)],k=.9),'74b8f4',3,2);cv.restore();rig.OW=2.7
def petals(cv,t,u,d,p):
    rig.use(cv);r=random.Random(12);k=p.get('k',1)
    for i in range(int(34*k)):
        x=(r.uniform(0,OWD)+t*r.uniform(10,46))%OWD;y=(r.uniform(0,OHT)-t*r.uniform(30,80))%OHT;s=r.uniform(5,15)*(1+.35*sin(t*4+i));glow(cv,x,y,s*3.6,'ffd880',.38);inserts.star4(cv,x,y,s,'fff6cc',.95)
def snow(cv,t,u,d,p):
    r=random.Random(2)
    for i in range(130):x=(r.uniform(0,OWD)+26*sin(t*.8+i)+t*14)%OWD;y=(r.uniform(0,OHT)+t*r.uniform(40,110))%OHT;cv.drawCircle(x,y,r.uniform(1.5,5),P('ffffff',a=r.uniform(.4,.9),blur=1))
def fadein(cv,t,u,d,p):comp.fade(cv,1-ease(t/p.get('d',.6)))
def fadeout(cv,t,u,d,p):comp.fade(cv,ease((t-d+p.get('d',.6))/p.get('d',.6)))
def dust(cv,t,u,d,p):comp.dust(cv,t,n=p.get('n',30),a=p.get('a',.42))
def rain(cv,t,u,d,p):comp.rain(cv,t)
FN=dict(inserts.FN);FN.update({k:v for k,v in globals().items() if callable(v)})
PRE={'shadowfig','wake','ghosts'}       # drawn behind the actors
LAST={'fadein','fadeout','lightning'}   # after vignette
