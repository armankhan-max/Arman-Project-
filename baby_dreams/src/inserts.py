"""Close-up inserts and effects drawn over a (blurred) plate. fn(cv,t,u,d,p): t seconds in shot, u 0..1, d shot length"""
import skia as sk,rig,random
from math import *
from rig import *
import comp
from comp import ease,back,glow,OWD,OHT
def T(cv,x,y,s=1,a=0):cv.save();cv.translate(x,y);cv.scale(s,s);cv.rotate(a);rig.use(cv);rig.LX=-1
def clock(cv,t,u,d,p):
    """analogue clock, no numerals. p: h0,m0 -> m1"""
    m=p['m0']+(p.get('m1',p['m0'])-p['m0'])*ease((t-.15)/max(.4,d*.6));h=3+m/60;R=330;T(cv,960,540,1+.03*u);glow(cv,0,0,620,'ffb060',.16)
    cv.drawCircle(14,24,R+34,P('0a0424',a=.45,blur=22));rig.OW=9;oval(0,0,R+30,R+30,'c2563f',9,22);oval(0,0,R-8,R-8,'fff4dc',6,18)
    for i in range(12):
        a=i*pi/6;cv.save();cv.rotate(i*30);rr(-(11 if i%3==0 else 7),-R+30,22 if i%3==0 else 14,52 if i%3==0 else 32,5,'3a2356');cv.restore()
    s=floor(t*1.0)+back(min(1,(t%1)/.16))*1.0-1
    for a,l,w,col in((h*30,175,26,'3a2356'),(m*6,262,18,'3a2356'),((30+s)*6,280,6,'e2574a')):cv.save();cv.rotate(a);rr(-w/2,-l,w,l+34,w/2,col);cv.restore()
    oval(0,0,20,20,'e2574a',5);cv.restore();rig.OW=2.7
def photo(cv,t,u,d,p):
    """old beach photograph, with Thomas"""
    k=back(t/.5);T(cv,960,560+500*(1-k),1.0+.10*u,-4+2*u);cv.drawRoundRect(sk.Rect.MakeXYWH(-485,-375,1000,780),10,10,P('0a0424',a=.5,blur=24));rig.OW=6;rr(-500,-390,1000,780,10,'fff8ea',6,10)
    r=sk.Rect.MakeXYWH(-455,-345,910,600);cv.save();cv.clipRect(r);cv.drawImageRect(img('beach.wide'),sk.Rect.MakeXYWH(100,40,1700,1121),r,sk.SamplingOptions(sk.FilterMode.kLinear))
    cv.save();cv.translate(-150,290);cv.scale(3.0,3.0);rig.OW=2.7;rig.draw('thomas',p.get('pose','hip'),'laugh',t=0,turn=.2);cv.restore()
    if p.get('nan'):cv.save();cv.translate(70,290);cv.scale(-2.9,2.9);k_=dict(CAST['nan'],hairc='8a4a34',glasses=0,old=0,hair='bob',skirt=1);rig.draw('nan','heart','laugh',t=0,k=k_);cv.restore()
    cv.drawRect(r,P('ffb060',a=.14));cv.restore();cv.drawRect(r,P('3a2356',3,a=.6))
    for h in(-1,1):big_thumb(cv,h*470,330,h)
    cv.restore();rig.OW=2.7
def big_thumb(cv,x,y,h,skin=IV,sl='4f9a5b'):
    cv.save();cv.translate(x,y);cv.scale(-h,1);cv.rotate(18);rig.OW=6;p=smooth([(-150,40),(-60,-20),(30,-75),(80,-86),(100,-50),(60,-6),(20,40),(10,120),(-130,170)],k=.95);shape(p,skin,6,10);curve(dark(skin,.3),4,78,-76,98,-66,92,-44);rr(-330,30,210,170,30,sl,6,10);cv.restore()
_im={}
def img(n):
    if n not in _im:_im[n]=comp.fromnp(comp.plate(n)[0])
    return _im[n]
def key(cv,t,u,d,p):
    k=back((t-.05)/.45);T(cv,960,520,(.4+.6*k)*(1+.06*u),-14+5*sin(t*1.6));glow(cv,0,0,520,'ffc860',.34);rig.OW=9
    for w,cc in((62,INK),(44,'f2c040')):line(cc,w,-60,0,300,0)
    for x,l in((200,86),(262,118)):line(INK,58,x,0,x,l);line('f2c040',40,x,0,x,l)
    line('ffe79a',10,-40,-12,290,-12);oval(-170,0,128,128,'f2c040',9,20);oval(-170,0,62,62,'2a1a4a',9);oval(-170,-128,18,18,'f2c040',7);oval(-170,128,18,18,'f2c040',7);oval(-298,0,18,18,'f2c040',7);cv.restore();rig.OW=2.7
    for i in range(7):a=i*.9+t;s=8+6*sin(t*5+i);star4(cv,960+430*cos(a+i),500+260*sin(a*1.3+i),max(2,s*1.6))
def star4(cv,x,y,r,col='fff3b8',a=.95):
    p=path(('m',x,y-r),('q',x,y,x+r,y),('q',x,y,x,y+r),('q',x,y,x-r,y),('q',x,y,x,y-r));cv.drawPath(p,P(col,a=a))
def tape(cv,t,u,d,p):
    """tape machine close-up, finger presses the button"""
    T(cv,960,560,1.0+.07*u);cv.drawRoundRect(sk.Rect.MakeXYWH(-410,-235,850,560),40,40,P('0a0424',a=.5,blur=26));rig.OW=8
    shape(smooth([(-620,190),(-480,60),(-200,120),(100,80),(420,70),(640,200),(560,420),(-540,420)],k=.95),'ffc928',8,20)
    rr(-420,-250,840,500,44,'4a4468',8,18);rr(-340,-190,680,250,26,'f2e0c0',6,8);rr(-250,-140,500,150,70,'2a1a4a',6);run=p.get('run',1);on=t>p.get('at',0) if run else 0;tt=max(0,t-p.get('at',0))
    for h in(-1,1):
        cv.save();cv.translate(h*150,-65);cv.rotate(tt*130 if on else 0);oval(0,0,62,62,'fffaf0',5);[ (rr(-9,-52,18,28,3,'3a2356'),cv.rotate(60)) for _ in range(6)];oval(0,0,22,22,'3a2356');cv.restore()
    pr=ease((t-p.get('at',0)+.18)/.18) if run else 0
    for i in range(4):rr(-330+i*170,110+(16*pr if i==0 else 0),140,84,14,('e2574a','fff0d8','fff0d8','fff0d8')[i],6,6)
    if on:oval(372,-205,14,14,'ff5a4a',4);glow(cv,372,-205,90,'ff5a4a',.5)
    if p.get('finger'):
        q=ease((t-p['at']+.9)/.75)-ease((t-p['at']-.5)/.6);x,y=-260+(1-q)*-260,150+(1-q)*330+16*pr
        rig.OW=8;limb([(x-280,y+520),(x-150,y+300),(x-52,y+120)],120,'8a4f9e');cv.save();cv.translate(x,y);
        for w,cc in((74,INK),(56,IV)):line(cc,w,0,30,-46,140)
        for a,b in((50,150),(10,185)):
            for w,cc in((66,INK),(50,IV)):line(cc,w,a-20,b,a-44,b+24)
        curve('e8b8c0',5,-14,18,2,10,14,22);cv.restore()
    cv.restore();rig.OW=2.7
def hands(cv,t,u,d,p):
    """old hand closes round a baby hand, through crib bars"""
    q=ease((t-.3)/1.5);T(cv,960,560,1.05+.08*u);rig.OW=8;glow(cv,40,-20,560,'ffc070',.22)
    for x in(-560,-300,300,560):rr(x-19,-700,38,1500,14,'e8d2b6' if p.get('lit') else 'b8a2b4',8,10)
    cv.save();cv.translate(70-20*q,60);limb([(720,250),(380,110),(120,30)],150,p.get('bc','b79af0'));curl=q;o=IV
    for i in range(4):a=2.55+.32*i;L=110-62*curl;[line(cc,w,30+38*cos(a),18+38*sin(a)-10,30+(38+L)*cos(a),8+(38+L)*sin(a)*1) for w,cc in((62,INK),(46,o))]
    oval(44,14,78,70,o,8,10);[line(cc,w,40,-40,-8+curl*-14,-98+curl*30) for w,cc in((56,INK),(40,o))];oval(44,14,70,62,o);cv.restore()
    cv.save();cv.translate(-430*(1-q)-52,40+90*(1-q));limb([(-760,330),(-440,190),(-190,60)],190,p.get('oc','8a4f9e'));sk_=p.get('os','f6dccf')
    for i in range(4):y=-64+i*46;e=150-20*abs(i-1.2)+20*q;[line(cc,w,-60,y,40+e*.45,y-6,e+20,y+22*q) for w,cc in((62,INK),(46,sk_))]
    oval(-100,8,108,100,sk_,8,12);[line(cc,w,-60,-60,40+30*q,-118+60*q) for w,cc in((70,INK),(53,sk_))];oval(-100,8,100,92,sk_)
    for i in range(3):curve(dark(sk_,.3),4,-150+i*36,-30,-138+i*36,-14,-150+i*36,6)
    cv.restore();cv.restore();rig.OW=2.7
def money(cv,t,u,d,p):
    k=ease((t-.15)/.55);T(cv,960,600,1.05+.05*u);glow(cv,0,-60,640,'ffe28a',.35*k);rig.OW=8
    a=1-k;cv.save();cv.translate(0,-170);cv.scale(1,max(.06,1-1.0*a*.9));rr(-440,-330,880,330,30,'3a2f48',8,14);rr(-400,-295,800,270,18,'7a3a5a',5);cv.restore()
    rr(-440,-190,880,400,34,'3a2f48',8,14);rr(-405,-160,810,320,20,'7a3a5a',5)
    if k>.25:
        for j in range(3):
            for i in range(5):x=-392+i*158;y=-152+j*104;rr(x,y,146,96,8,'7fc08a',5,6);rr(x+12,y+12,122,72,6,'a9dcae',2.5);oval(x+73,y+48,22,22,'7fc08a',2.5);rr(x+56,y-1,34,98,2,'f6e6b8',4)
    cv.restore();rig.OW=2.7
def smash(cv,t,u,d,p):
    """plate falls and shatters on the kitchen floor; impact at p['at']"""
    at=p.get('at',.34);r=random.Random(5);cx,cy=930,850;rig.use(cv);rig.OW=6
    if t<at:
        q=(t/at)**2;cv.save();cv.translate(cx,-160+q*(cy+130));cv.rotate(-30+q*55);oval(0,0,150,52,'fffaf4',6,8);oval(0,-5,98,30,'dfe6f6',3);cv.restore()
    else:
        s=t-at
        if s<.12:cv.drawCircle(cx,cy,260*s/.12,P('ffffff',a=.7*(1-s/.12),blur=10))
        for i in range(22):
            a=-pi*r.uniform(.03,.97);v=r.uniform(420,1150);g=2600;vx,vy=cos(a)*v*1.05,sin(a)*v;lim=r.uniform(-20,130);x=cx+vx*s;y=cy+vy*s+g*s*s/2;land=(-vy+sqrt(vy*vy+2*g*max(0,lim)))/g
            if s>land:k=1-exp(-(s-land)*7);x=cx+vx*land+vx*.10*k;y=cy+lim;rot=r.uniform(0,360)+land*400
            else:rot=r.uniform(0,360)+s*400
            z=r.uniform(24,66);cv.save();cv.translate(x,y);cv.scale(1,.62);cv.rotate(rot);shape(path(('m',-z,-z*.3),('l',z*.2,-z*.7),('l',z*.9,z*.1),('l',-z*.1,z*.6)),'fffaf4',5,5);cv.restore()
    rig.OW=2.7
def drawer(cv,t,u,d,p):
    """drawer pulls open; empty (or holding things), hands on it"""
    q=ease(t/.55)-(ease((t-d+.5)/.4) if p.get('close',1) else 0);T(cv,960,470+150*q,1.05+.03*u);rig.OW=8;w=560
    shape(path(('m',-w+60,-210*q-6),('l',w-60,-210*q-6),('l',w,0),('l',-w,0)),'3a2038',8,0)
    items=p.get('items',0)
    if q>.4:
        for i in range(items):x=-340+i*230;y=-110*q+18*(i%2);[lambda:(oval(x,y,66,34,'e58a5a',6,6)),lambda:rr(x-60,y-40,120,64,8,'6fb0c8',6,6),lambda:(rr(x-20,y-50,40,76,6,'f2c86a',6,4)),lambda:oval(x,y,50,40,'8a4f9e',6,6)][i%4]()
    rr(-w,0,2*w,230,14,'96583c',8,14);rr(-w+40,34,2*w-80,162,8,'a8683f',4)
    for h in(-1,1):
        oval(h*250,116,34,34,'e5b04d',7,8);cv.save();cv.translate(h*300,190);cv.scale(h,1);limb([(300,520),(190,300),(40,90)],130,'8a4f9e')
        for i in range(4):[line(cc,ww,30,20-i*2,-50+i*30,-60+i*8) for ww,cc in((54,INK),(38,'f6dccf'))]
        oval(30,30,70,62,'f6dccf',7,8);cv.restore()
    cv.restore();rig.OW=2.7
def board(cv,t,u,d,p):
    """June & Noah's detective board: drawings only, no writing"""
    T(cv,960,540,1.02+.08*u,-1);rig.OW=5;rr(-800,-440,1600,880,20,'c8935a',10,14);rr(-764,-404,1528,808,8,'dcab72',4);r=random.Random(2)
    [cv.drawCircle(r.uniform(-750,750),r.uniform(-390,390),r.uniform(2,5),P('b57c46',a=.6)) for _ in range(150)]
    N=[(-560,-210,-6,'door'),(-160,-250,4,'whale'),(300,-220,-3,'coat'),(600,-120,6,'moon'),(-500,190,5,'note'),(-60,150,-4,'baby'),(400,190,3,'eye')];ed=[(0,5),(1,5),(2,5),(3,5),(4,5),(6,5),(1,2)];n=p.get('n',7)
    for i,(x,y,a,k) in enumerate(N):
        q=back((t-.12*i)/.3) if not p.get('still') else 1
        if q<=0:continue
        cv.save();cv.translate(x,y);cv.rotate(a);cv.scale(q,q);cv.drawRect(sk.Rect.MakeXYWH(-112,-98,240,216),P('3a1a2a',a=.35,blur=8));rr(-120,-106,240,212,4,('fff8e6','fff2c0','e8f6ff')[i%3],5,4)
        if k=='door':rr(-42,-72,84,142,6,'d2362f',6,5);oval(22,4,7,7,'f2c040',3)
        if k=='whale':cv.scale(1.15,1.15);shape(smooth([(-86,-6),(-60,-26),(0,-44),(58,-26),(76,10),(40,38),(-20,34),(-62,8)],k=.95),'5a94d8',6,6);oval(48,-4,5,7,INK);shape(smooth([(-70,-4),(-104,-34),(-86,-2),(-104,24)],k=.9),'5a94d8',5,2);[curve('5ab0e8',6,30,-48,30+h*8,-74,30+h*26,-66) for h in(-1,1)]
        if k=='coat':cv.save();cv.translate(0,84);cv.scale(.82,.82);rig.OW=4;kk=dict(CAST['thomas']);rig.draw('thomas','idle','sleep',t=0,view='b');cv.restore();rig.OW=5
        if k=='moon':oval(0,-10,52,52,'ffe08a',5,8);oval(24,-24,42,42,'fff8e6');[star4(cv,a_,b_,14,'f2b030') for a_,b_ in((-70,-60),(66,40),(-60,66))]
        if k=='note':[(oval(-60+i_*32,30-[0,16,26,36,60,36,26][i_]*.9,13,10,'3a2356'),line('3a2356',5,-48+i_*32,28-[0,16,26,36,60,36,26][i_]*.9,-48+i_*32,-22-[0,16,26,36,60,36,26][i_]*.9)) for i_ in range(5)]
        if k=='baby':cv.translate(0,14);cv.scale(3.1,3.1);rig.OW=2;rig.head(CAST['mila'],'normal',t=1);rig.OW=5
        if k=='eye':oval(0,0,72,40,'ffffff',6);oval(0,0,28,28,'22999a',5);oval(0,0,12,12,INK)
        cv.restore()
    for i,(a,b) in enumerate(ed):
        q=ease((t-.7-.14*i)/.4) if not p.get('still') else 1
        if q>0:x0,y0=N[a][0],N[a][1]-92;x1,y1=N[b][0],N[b][1]-92;line('e2362f',6,x0,y0,x0+(x1-x0)*q,y0+(y1-y0)*q)
    for x,y,*_ in N:oval(x,y-92,11,11,'e2362f',4)
    cv.restore();rig.OW=2.7
def trio(cv,t,u,d,p):
    """coat / door / song medallions appearing one by one (cues in p['at'])"""
    rig.use(cv)
    for i,k in enumerate(('coat','door','note')):
        q=back((t-p['at'][i])/.4)
        if q<=0:continue
        cv.save();cv.translate(430+i*530,540+10*sin(t*2+i));cv.scale(q,q);glow(cv,0,0,330,('ffd050','ff6a5a','8ab0ff')[i],.4);rig.OW=8;oval(0,0,210,210,('6a4fc0','4a3fa0','5a45b0')[i],8,16);cv.save();cv.clipPath(sk.Path().addCircle(0,0,204) or rig._circ(0,0,204),sk.ClipOp.kIntersect,True)
        if k=='coat':cv.translate(0,235);cv.scale(2.35,2.35);rig.OW=2.7;rig.draw('thomas','idle','normal',t=0,view='b')
        if k=='door':rr(-86,-128,172,270,8,'7a4a34',8);rr(-68,-110,136,252,4,'d2362f',7,10);oval(40,20,13,13,'f2c040',5);[rr(-68,-80+j*150,56,18,3,'f2c040',4) for j in(0,1)]
        if k=='note':
            for j,(x,y) in enumerate(((-110,60),(-20,20),(70,-24))):y+=8*sin(t*4+j);oval(x,y+40,34,26,'fff0d0',7);line(INK,20,x+30,y+34,x+30,y-70);line('fff0d0',8,x+30,y+34,x+30,y-70);curve(INK,20,x+30,y-70,x+66,y-52,x+58,y-16);curve('fff0d0',8,x+30,y-70,x+66,y-52,x+58,y-16)
        cv.restore();cv.restore()
    rig.OW=2.7
def memory(cv,t,u,d,p):
    """a glowing memory drifts from an old hand/mind to a baby. two profiles + light"""
    rig.use(cv);k=p.get('k',1);q=ease((t-p.get('at',.6))/max(.6,d*.55))
    for who,x,dd,s,m,lk in((p.get('old','nan'),430,1,6.5,'sleep' if q<.3 else 'soft',(.6,0)),(p.get('baby','mila'),1500,-1,11.5,'wow' if q>.6 else 'sleep',(.7,-.3))):
        cv.save();cv.translate(x,1270 if dd==1 else 1130);cv.scale(s*dd,s);r=sk.Rect.MakeLTRB(-110,-230,110,40);cv.saveLayer(r,sk.Paint(ColorFilter=sk.ColorFilters.Matrix([.82,0,0,0,0,0,.76,0,0,0,0,0,1,0,0,0,0,0,1,0])));rig.OW=1.5 if dd==1 else 1.2;rig.draw(who,'idle' if dd==1 else 'reachup',m,t=t,turn=.8,look=lk);cv.restore();cv.restore()
    rig.OW=2.7;r=random.Random(3)
    for i in range(p.get('n',26)):
        o=min(1,max(0,q*1.5-i*.018));a=2*pi*r.random();x=560+(1390-560)*ease(o);y=470-260*sin(pi*ease(o))+30*sin(t*3+i)+(r.uniform(-60,60));x+=r.uniform(-50,50);s=r.uniform(8,26)*(1+.3*sin(t*6+i));glow(cv,x,y,s*3.4,'ffd880',.42);star4(cv,x,y,s,'fff4c0')
def doorhand(cv,t,u,d,p):
    """key turns in the little red door"""
    q=ease((t-.25)/.5);tr=ease((t-p.get('at',1.0))/.35);T(cv,960,540,1.05+.1*u);rig.OW=9;rr(-900,-700,1800,1400,8,'c8322f',0,0)
    for i in range(7):line('8e1d25',5,-780+i*250,-700,-770+i*250,700,al=.7)
    oval(0,-10,170,170,'d9a441',10,22);oval(0,-40,34,34,'1a0a24');rr(-15,-30,30,110,8,'1a0a24')
    cv.save();cv.translate(0,-10+(1-q)*380);cv.rotate(92*tr);
    if q>0:
        for w,cc in((58,INK),(40,'f2c040')):line(cc,w,0,10,0,230)
        oval(0,320,100,88,'f2c040',9,16);oval(0,320,50,42,'c8322f',8)
        cv.save();cv.translate(30,400);limb([(520,560),(330,330),(110,90)],150,'8a4f9e');sk_='f6dccf';oval(60,50,96,84,sk_,9,12);[ [line(cc,w,40,20+i*30,-60+i*8,-50+i*32) for w,cc in((64,INK),(46,sk_))] for i in range(3)];oval(60,50,86,74,sk_);cv.restore()
    cv.restore()
    if tr>=1:glow(cv,0,-10,700,'ffd890',.35*min(1,(t-p.get('at',1)-.35)*3))
    cv.restore();rig.OW=2.7
def coatbox(cv,t,u,d,p):
    """inside: folded raincoat with the tape machine on top"""
    T(cv,960,600,1+.08*u);glow(cv,0,0,800,'ffc860',.3);rig.OW=9
    for i in range(4):shape(smooth([(-470+i*12,150-i*70),(-440,90-i*70),(0,70-i*70),(440,90-i*70),(480-i*12,150-i*70),(440,212-i*70),(0,226-i*70),(-440,212-i*70)],k=.95),('f2b81e','ffc928','ffc928','ffd23a')[i],9,14)
    [oval(-30+j*0,-120+j*60+40,15,15,'3a4a70',6) for j in range(4)];q=ease((t-.35)/.5) if p.get('drop') else 1
    cv.save();cv.translate(70,-190-120*(1-q));cv.scale(6.4,6.4);rig.OW=1.6;PROPS['tape'](0);cv.restore();cv.restore();rig.OW=2.7
def notes(cv,t,u,d,p):
    """music notes drifting from (x,y) while someone hums"""
    rig.use(cv);x0,y0=p.get('x',960),p.get('y',500);dr=p.get('dir',1);g=p.get('step',.36)
    for i in range(p.get('n',9)):
        s=t-i*g
        if s<0 or s>2.6:continue
        a=min(1,s*5)*min(1,(2.6-s)*1.6);x=x0+dr*(s*150+30)+24*sin(s*3+i);y=y0-s*150-[0,14,24,34,50,34,20][i%7];z=.8+.25*(i%2);cv.saveLayerAlpha(sk.Rect.MakeXYWH(x-70,y-90,140,150),int(255*a));glow(cv,x,y,64,'ffe08a',.30)
        cv.save();cv.translate(x,y);cv.scale(z,z);cv.rotate(10*sin(s*4+i));line(INK,13,16,2,16,-54);line('fff2c4',6,16,2,16,-54);oval(0,4,19,14,'fff2c4',6)
        if i%2:curve(INK,13,16,-54,36,-44,32,-24);curve('fff2c4',6,16,-54,36,-44,32,-24)
        cv.restore();cv.restore()
def bubbles(cv,t,u,d,p):
    rig.use(cv);r=random.Random(4)
    for i in range(p.get('n',16)):
        s=t-p.get('at',0)-i*.09
        if s<0 or s>1.7:continue
        z=r.uniform(12,38)*min(1,s*4);x=p.get('x',960)+r.uniform(-50,50)+(r.uniform(-170,170))*s;y=p.get('y',600)-190*s*r.uniform(.7,1.3)
        if s>1.55:cv.drawCircle(x,y,z*1.4,P('ffffff',3,.6));continue
        cv.drawCircle(x,y,z,P('c8ecff',a=.28));cv.drawCircle(x,y,z,P('ffffff',3,.85));cv.drawCircle(x-z*.35,y-z*.35,z*.2,P('ffffff',a=.9))
def shadowfig(cv,t,u,d,p):
    """vague tall shadow bending over the crib"""
    x,y,s=p.get('x',1180),p.get('y',900),p.get('s',5.0);a=.78*ease(t/1.2);cv.saveLayerAlpha(None,int(255*a));cv.save();cv.translate(x,y);cv.scale(-s,s);cv.rotate(8+1.5*sin(t));p_=P('0a0628',blur=3.0)
    cv.drawPath(smooth([(-34,0),(-42,-90),(-34,-128),(-26,-176),(0,-204),(26,-176),(32,-128),(44,-90),(38,0)],k=.95),p_);cv.drawPath(smooth([(26,-118),(70,-96),(96,-54),(104,-46),(96,-40),(62,-76),(28,-92)],k=.9),p_)
    for h in(-1,1):cv.drawCircle(8+h*8,-172,2.0+.2*sin(t*3),P('ffd860',a=.9,blur=1))
    cv.restore();cv.restore()
def lightning(cv,t,u,d,p):
    for a in p.get('at',[.5]):
        s=t-a
        if 0<=s<.5:cv.drawRect(sk.Rect.MakeWH(OWD,OHT),P('dfe6ff',a=.75*exp(-s*9)+(.35*exp(-(s-.16)*12) if s>.16 else 0)))
def wake(cv,t,u,d,p):
    """windows lighting up across the city, at 3:07"""
    r=random.Random(8);rig.use(cv)
    for i in range(p.get('n',120)):
        x=r.uniform(30,1890);y=530+r.random()**.8*500;s=t-p.get('at',.3)-r.random()*p.get('over',1.4)
        if s>0:k=min(1,s*6);z=6+(y-500)*.016;cv.drawRect(sk.Rect.MakeXYWH(x,y,z,z*1.4),P('ffd070',a=.95*k));glow(cv,x+z/2,y+z*.7,z*4.5,'ffb040',.42*k)
def crowdphotos(cv,t,u,d,p):pass
def socks(cv,t,u,d,p):pass
def whalekey(cv,t,u,d,p):
    q=ease((t-.4)/.6);T(cv,960,560,1.06+.1*u);rig.OW=10
    shape(smooth([(-1100,-420),(-300,-520),(420,-360),(760,-60),(700,300),(200,520),(-600,560),(-1200,480)],k=.95),'5a8fb4',10,30);shape(smooth([(-1100,300),(-300,240),(300,220),(690,200),(640,340),(200,520),(-600,560),(-1200,520)],k=.95),'f3e6cf',9,14)
    for i in range(6):curve('4a7a9c',7,-900+i*220,-330+abs(i-3)*20,-700+i*220,-300,-600+i*230,-200)
    oval(330,-150,42,56,'20143a',0);oval(318,-172,13,13,'ffffff')
    p_=smooth([(-260,150),(0,220),(320,210),(610,60),(600,110),(320,290),(-20,300)],k=.95);shape(p_,'2a1430',9)
    cv.save();cv.translate(250,215-10*q);cv.rotate(-20+6*sin(t*2));cv.scale(.52,.52);glow(cv,0,0,420,'ffc860',.5*q);rig.OW=12
    for w,cc in((62,INK),(44,'f2c040')):line(cc,w,-60,0,300,0)
    for x,l in((200,86),(262,118)):line(INK,58,x,0,x,l);line('f2c040',40,x,0,x,l)
    oval(-170,0,128,128,'f2c040',12,20);oval(-170,0,62,62,'2a1430',12);cv.restore()
    if q>=1:[star4(cv,250+190*cos(i*1.6+t),190+110*sin(i*2.1+t),16+9*sin(t*6+i)) for i in range(5)]
    cv.restore();rig.OW=2.7
def dreamveil(cv,t,u,d,p):
    """soft edge for dream shots"""
    cv.drawRect(sk.Rect.MakeWH(OWD,OHT),sk.Paint(Dither=True,Shader=sk.GradientShader.MakeRadial((960,540),1050,[hx('fff0ff',0),hx('f8d8ff',0),hx('f6d0ff',.75)],[0,.6,1])));comp.dust(cv,t,'ffffff',50,4,.9)
def sun(cv,t,u,d,p):
    cv.save();cv.translate(p.get('x',300),p.get('y',-60));cv.rotate(p.get('a',28))
    for i in range(4):cv.drawRect(sk.Rect.MakeXYWH(-170+i*110+10*sin(t*.5+i),0,70,1700),sk.Paint(Dither=True,Shader=sk.GradientShader.MakeLinear([(0,0),(0,1500)],[hx('fff0b8',.22),hx('fff0b8',0)]),BlendMode=sk.BlendMode.kPlus,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,12)))
    cv.restore()
def blackout(cv,t,u,d,p):cv.clear(hx('05031a'));comp.dust(cv,t,'8a9aff',46,9,.6)
def ghosts(cv,t,u,d,p):
    rig.use(cv)
    for i,(w,x,y,s) in enumerate((('thomas',380,900,3.6),('oldman',1560,880,3.4))):
        a=.34+.12*sin(t*1.4+i*2);cv.saveLayer(None,sk.Paint(Color=hx('ffffff',a),ColorFilter=sk.ColorFilters.Matrix([.2,.3,.2,0,.18,.25,.4,.25,0,.25,.35,.45,.4,0,.35,0,0,0,1,0])));cv.save();cv.translate(x,y+18*sin(t*1.2+i));cv.scale(s*(1 if i%2==0 else -1),s);rig.draw(w,'idle','soft',t=t);cv.restore();cv.restore()
FN={k:v for k,v in globals().items() if callable(v)}
