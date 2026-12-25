"""Pigeon and dachshund on real skeletons: jointed legs, folding wings, head bob, four-beat gaits."""
import skia as sk
from math import *
from ink import *
from props import prop
def _l(p,a,b,c_,w,col,d=1):
    q=path([a,b,c_],False,.5);p.c.drawPath(q,P(K,w+2.4));p.c.drawPath(q,P(col,w))
def pigeon(c,t,bagel=0,fly=0,d=1,s=1,mood=0,walk=0,L=1,hat=0):
    """origin = feet, ~28 cm"""
    p=Pen(c,L*d);c.save();c.scale(d*s,s);ph=t*13;ST=lambda q:((q%1)*2-1 if (q%1)<.55 else 1-((q%1)-.55)/.45*2) # head: thrust then hold
    hb=0;by=0
    if walk:u=(ph/pi)%1;hb=(4.4*(u/.4) if u<.4 else 4.4*(1-(u-.4)/.6))-2;by=.7*sin(ph*2)
    if fly:
        c.translate(0,-10+2.4*sin(t*20+1));c.rotate(-14)
        for x in(-6,-3):_l(p,(x,-8),(x-5,-4),(x-10,-3),1.5,'e8745a')
    else:
        for i,x in enumerate((-2.5,3)):
            a=ph+i*pi;fx=x+(5*cos(a) if walk else 0);fy=-max(0,3.6*sin(a)) if walk else 0;_l(p,(x-1,-10),(x-2.6+(fx-x)*.4,-5.6+fy*.6),(fx,-1+fy),1.7,'e8745a')
            for g in(-1.6,1.2,4.4):c.drawLine(fx,-1+fy,fx+g+(.6 if g>0 else -.6),-.2+fy*.8,P(K,2.6));
            for g in(-1.6,1.2,4.4):c.drawLine(fx,-1+fy,fx+g+(.6 if g>0 else -.6),-.2+fy*.8,P('e8745a',1.3))
    c.translate(0,by)
    q=path([(-24,-7.5),(-11,-6),(-7,-13),(-22,-12)],sm=.3);p.fill(q,'6d7390',1.2);[c.drawLine(-22,-8.5-i*1.2,-11,-7.5-i*2,P('4d5270',.8)) for i in range(3)] # tail fan
    q=path([(-13,-10),(-6,-5),(5,-5.4),(11.4,-12),(11,-19),(4,-20.5),(-8,-15)],sm=1);p.fill(q,'a3abc4',1.3);p.cel(q,5)
    n=path([(4,-13),(3+hb*.4,-22),(6+hb,-30),(13+hb,-29),(14+hb*.7,-22),(12,-13)],sm=.9);p.fill(n,'5f8f8c',1.3);c.save();c.clipPath(n,IN,True)
    for i in range(4):c.drawPath(path([(2,-14-i*3.4),(8,-12-i*3.4),(16,-15-i*3.4)],False,1),P(['7a55a0','4fa08a','8a5fb0','55908a'][i],1.7))
    c.restore();p.cel(n,3.4)
    if fly:
        w=sin(t*20);w2=sin(t*20-.8)
        for far in(1,0): # humerus - forearm - hand, primaries fan out
            k=.86 if far else 1;sh=(3,-17);el=(sh[0]-7,sh[1]-9*w*k);wr=(el[0]+3-4*(1-w),el[1]-12*w2*k);tip=(wr[0]-15,wr[1]-15*w2*k+2);F=[(-10-i*2.4+wr[0]*.4+tip[0]*.35,lerp(wr[1],tip[1],.25+i*.18)+6+i*.5) for i in range(5)][::-1];q=path([sh,(el[0]+2,el[1]-2.4),wr,tip]+F+[(-7,-11)],sm=.45);p.fill(q,'c2c9dc' if not far else '8d95b2',1.3)
            if not far:p.cel(q,3);[c.drawLine(lerp(el[0],wr[0],i/4),lerp(el[1],wr[1],i/4)+2,f[0]+1,f[1]-1,P('7e86a4',.9)) for i,f in enumerate(F[::-1])]
    else:
        q=path([(5,-17),(-1,-18.4),(-12,-13.6),(-21,-9.4),(-12,-7.8),(1,-8.8)],sm=.8);p.fill(q,'c2c9dc',1.1);p.cel(q,2.8);[c.drawPath(path([(-1-i*4.6,-9),(-4-i*4.6,-13.4),(-2.4-i*4.6,-16.6)],False,1),P('4d5270',1.6)) for i in(0,1)]
    c.save();c.translate(10+hb,-30);c.rotate(7*sin(t*1.7) if not walk else 0);h=path([(-6,1),(-5,-5),(0,-7),(5,-5),(6.4,-.6),(3,4),(-3,5)],sm=1);p.fill(h,'8a93b0',1.3);p.cel(h,2.6);p.oval(1.6,-1.6,2.5,2.6,'ff9f3a',.8);p.oval(2,-1.5,1.3,1.5,K);p.oval(2.6,-2.2,.5,.5,'ffffff');c.drawLine(-1.4,-5.2 if mood else -3.8,4.2,-3.4,P(K,1.4))
    q=path([(5.6,-1.8),(12,.8),(11,2),(5.6,2.2)],sm=.4);p.fill(q,'f0b050',.9);p.oval(6.4,-1.6,1.5,1.1,'f7f0f4',.5)
    if hat:p.fill(path([(-6,-5.4),(-1,-15),(6,-6)],sm=.3),'7f9ec4',1);p.oval(-1,-15.4,1.9,1.9,'ffffff',.8)
    if bagel:prop(p,'bagel',13,5,12,.92)
    c.restore();c.restore()
def dog(c,t,d=1,s=1,walk=0,shoes=4,L=1):
    """dachshund: scapula-elbow-wrist and hip-stifle-hock legs, lateral walk"""
    p=Pen(c,L*d);c.save();c.scale(d*s,s);co='b06a3c';dc=dk(co,.8);w=sin(t*9);ph=t*9;br=.5*sin(t*4);C4=['e0343f','f4b52c','1f8a88','2f62c4']
    tl=[(-24,-22),(-31,-25-4*w),(-36,-33-6*w)];c.drawPath(path(tl,False,1),P(K,6));c.drawPath(path(tl,False,1),P(co,3.4))
    def leg(i,hx,hy,hind,far):
        a=ph+[0,pi,pi*.5,pi*1.5][i];fx=hx+(-1 if hind else 1)+(6.5*cos(a) if walk else 0);fy=-3-max(0,4.4*sin(a)) if walk else -3;kn,_=ik((hx,hy),(fx-(2.4 if hind else 0),fy-3.4),8,7.4,1 if hind else -1);H=(fx-(2.4 if hind else .4),fy-3.4);col=dc if far else co;q=[(hx,hy),kn,H,(fx,fy)]
        c.drawPath(path(q,False,.45),P(K,8.6));c.drawPath(path(q[:3],False,.45),P(col,6.2));c.drawPath(path(q[1:],False,.4),P(col,4.6))
        c.save();c.translate(fx,fy+3);c.rotate(-14*max(0,sin(a)) if walk else 0);z=path([(-3.6,-6.6),(1.6,-6.8),(3,-4),(7,-2.6),(7.4,0),(-3.8,0)],sm=.45);p.fill(z,C4[i] if i<shoes else 'e8c49a',1.2);c.drawLine(-3.2,-.9,6.8,-.9,P('ffffff',1.5));p.line([(1.6,-5.4),(4.4,-3.4)],'ffffff',1);p.line([(.4,-4),(3,-2.4)],'ffffff',.9);c.restore()
    leg(1,-15,-16,1,1);leg(3,16,-16,0,1)
    b=path([(-27,-20),(-22,-27.6),(-10,-27+br),(4,-26.4),(17,-29),(25,-26),(26,-17),(18,-10.4),(4,-11.4-br),(-8,-12.6),(-20,-10.6)],sm=.95);p.fill(b,co,1.5);p.cel(b,6);c.save();c.clipPath(b,IN,True);c.drawPath(path([(-24,-12),(-14,-15),(-10,-22)],False,1),P(dk(co,.66),1.1));c.drawPath(path([(12,-12),(12,-20),(17,-25)],False,1),P(dk(co,.66),1.1));[c.drawPath(path([(x,-15),(x+1.4,-19),(x+.6,-23)],False,1),P('70'+dk(co,.7),1)) for x in(-3,2,7)];c.restore()
    leg(0,-19,-15,1,0);leg(2,19,-15,0,0)
    n=path([(16,-26),(21,-37),(31,-34),(27,-20)],sm=.8);p.fill(n,co,1.3);p.cel(n,4);p.line([(17.6,-26),(27.4,-23)],'e0343f',3.6);p.oval(23.4,-20.6,2,2,'f4c95d',.9)
    c.save();c.translate(27,-38);c.rotate(4*sin(t*2)-3);h=path([(-9,3),(-8,-6),(-1,-10),(6,-8),(12,-3),(23,-.6),(25,2.6),(22,6.4),(8,8),(-4,9)],sm=.75);p.fill(h,co,1.5);p.cel(h,4.4);p.oval(24,.6,2.9,2.4,K);p.oval(23.4,-.2,.9,.7,'a0ffffff');p.oval(7,-3.4,2.5,2.9,K);p.oval(7.8,-4.4,.95,1.05,'ffffff');p.line([(3.6,-7.6),(7,-8.4),(9.6,-7)],dk(co,.55),1.5);p.line([(11,5.4),(16,6),(21.6,4)],K,1.3)
    q=path([(14,6),(19.4,5.4),(19,12+w*.6),(15.4,12.4+w*.6)],sm=.8);p.fill(q,'f0787f',.9)
    q=path([(-5,-8),(1.4,-5),(1,6),(-3,14+1.4*w),(-10,9+w),(-9.6,-2)],sm=.9);p.fill(q,'7d4226',1.3);p.cel(q,3);c.restore();c.restore()
