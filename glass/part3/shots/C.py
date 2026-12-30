import sys; sys.path.insert(0,'/root/cartoon/films/glass3/shots')
from _pp import *
def table(s,mx=.42,y=None): 
    """things on the lunch table"""
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),trayside(c,((-7,lambda c,t:bowls(c,1.5*math.sin(t*2),.9,t,0)),(8,TOAST)),q[2]/100*1.05,t,20,'4f9fe0'),c.restore()))(pk(s,mx,.26,.775)),'top')
@shot('C01','c01-0.12')
def _(s):   # she sees the stain, and sighs
    s.plate('caf_table'); W0=s.T; D=s.dur; st=W0('c01:stain')-.1; sg=W0('c01:sighs')-.1; kids(s,(1,2)); y=tyl(s,(-.50,.80,0),yaw=30,emo='nervous',look='maya',stain=1.15); y.do(-1,dur=.01,L=(12,-10,24,'open',0)); y.do(st,dur=.3,look=(.4,-.8),hpitch=8); y.do(st+.1,dur=.3,L=(13,-6,28,'open',0)); m=s.actor('maya',(.50,.72,0),yaw=-30,sit=.40,sitting=1,emo='curious',look='tum'); m.do(st-.15,dur=.3,look=(-.8,.0),emo='worried'); m.do(sg,dur=.3,bulge=0,sh=6,hpitch=-6,lid=.3); m.do(sg+.32,dur=.4,sh=-5,hpitch=10,lean=5,emo='tired',lid=.45); m.touch(-1,'R',(.30,.42,.80),.01,'flat'); m.touch(-1,'L',(.72,.42,.80),.01,'flat')
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),trayside(c,((-9,milk),(5,applei)),q[2]/100*1.05,t,20),c.restore()))(pk(s,-.50,.26,.775)),'top'); table(s,.55)
    def puff(c,t):
        u=(t-sg-.35)/.7
        if 0<u<1: x,yy,p=bpx(m,'head',(-14,-16,24))(sg+.35); [c.drawCircle(x-p*(.10+.25*u)*(1+j*.35),yy+p*.05*j*u,p*.05*(1+u)*(1-.2*j),fill('ffffff',.8*(1-u))) for j in range(3)]
    s.prop(puff,'mid'); s.prop(lambda c,t:shine(c,*bpx(y,'elL',(8,0,6))(t)[:2],170,.35*smooth((t-st)/.2)*(1-smooth((t-sg)/.3))),'mid'); s.sfx(sg+.25,'breath',2); s.sfx(0,'cafeteria_ambience',-13); s.sfx(st,'pop',-10); ap(s,0,-.05,.6,1.15,1.35); ap(s,.1,.0,.6,1.18,1.75,dur=D)
@shot('C02','c02-0.12')
def _(s):   # half of the sandwich crosses the table
    s.plate('caf_top'); W0=s.T; D=s.dur; pl=W0('c02:half')-.1; go_=W0('c02:cheese')-.05; en=W0('c02:tray')+.05; hx=lambda t:lerp(.335,-.30,smooth((t-go_)/(en-go_)))+0; HY=lambda t:.115+.05*math.sin(math.pi*clamp((t-go_)/(en-go_)))
    decalz(s,-.36,.04,.772,lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(-20,-10,24,19),fill(INK,.22,blur=2)),traytop(c),c.save(),c.translate(10,-3),c.drawCircle(0,0,4.6,stroke(INK,2)),c.drawCircle(0,0,4.6,fill('f0483e')),c.drawCircle(-1.4,-1.6,1.3,fill('ffd9d0')),c.drawPath(poly([(0,0),(1,-2.4)],False),stroke('6b3a22',1.4)),c.restore(),R(c,8,5,7,7,.8,'ffffff',1.6),R(c,9.2,6.2,4.6,4.6,.5,'4f9fe0',0)),rot=-4)
    decalz(s,.36,.05,.772,lambda c,t:(c.drawOval(sk.Rect.MakeLTRB(-20,-10,24,19),fill(INK,.22,blur=2)),traytop(c,'4f9fe0'),c.save(),c.translate(9,-2),bowltop(c,.5*math.sin(t*3)),c.restore(),c.drawOval(sk.Rect.MakeLTRB(-15,-8,1,9),fill('ffffff',.9))),rot=3)
    decalz(s,.31,.03,.785,lambda c,t:toastw(c,.86),rot=184); X=lambda t:hx(t); Y=lambda t:.115-.02*smooth((t-pl)/.3)-.045*smooth((t-go_)/(en-go_)); ln=lambda t:smooth((t-pl)/.3)
    def pull(c,t):   # cheese strings
        k=ln(t)*(1-smooth((t-go_-.25)/.2))
        if t>pl and k>.02:
            for i in(-3,0,3): a=pk(s,.30+i*.012,.045,.79); b=pk(s,X(t)+i*.014,Y(t)-.02,.80); c.drawPath(spline([a[:2],((a[0]+b[0])/2,(a[1]+b[1])/2+14),b[:2]],False),stroke(INK,15*k)); c.drawPath(spline([a[:2],((a[0]+b[0])/2,(a[1]+b[1])/2+14),b[:2]],False),stroke('ffc42e',9*k))
    s.prop(pull,'mid'); decalz(s,lambda t:X(t)+.004,lambda t:Y(t)-.012,.774,lambda c,t:c.drawOval(sk.Rect.MakeLTRB(-10,-7,11,9),fill(INK,.28,blur=2)),layer='mid'); decalz(s,X,Y,lambda t:.785+.03*ln(t)*(1-smooth((t-en+.1)/.12)),lambda c,t:toastw(c,.86),rot=lambda t:4+18*smooth((t-go_)/(en-go_)))
    L=Light((-.42,-.86),shade=(.93,.92,.985),rim=(1,1,1))
    def hd(c,t):
        o=smooth((t-en-.08)/.35); i=smooth((t+.05)/.35); x,yy,p=pk(s,X(t)+.02,Y(t)+.055,.82); bighand(c,L,x+o*260,yy-330*(1-i)-o*250,p/100*.50,112,shapemix('open','grip',ln(t+.1)*(1-o)),side='R',sleeve='ffffff')
    s.prop(hd,'top'); s.prop(lambda c,t:PR.burst(c,*pk(s,-.30,.05,.8)[:2],t-en,r=230,n=12,col='fff3c0'),'top'); s.sfx(pl,'sigh_cloth',-4); s.sfx(go_,'slide',-2); s.sfx(en,'pop',0); ap(s,0,.22,.04,.78,1.30); ap(s,go_,-.18,.04,.78,1.42,dur=en-go_)
@shot('C03','c03-0.30')
def _(s):   # Maya
    y=cu(s,'caf_cu','maya',x=1090,y=1600,ppm=900,blur=3,z0=1.14,z1=1.26,cy=.43,yaw=-26,emo='dry',look=(-.5,.1),speaker='MAYA'); W0=s.T; y.do(-1,dur=.01,R=(10,-24,24,'fist',0),L=(5,-20,24,'fist',0)); y.do(W0('c03:Honestly')-.05,dur=.3,hroll=-7,browh=4); y.do(W0('c03:sweater')-.1,dur=.25,R=(8,4,34,'point',0),look=(-.6,-.35)); y.do(W0('c03:begging')-.1,dur=.3,R=(24,2,24,'open',10),hroll=6,look=(-.3,0),emo='smug'); y.do(W0('c03:retired')-.1,dur=.25,hroll=-4,pose='shrug'); y.nod(W0('c03:begging'),2,6); s.sfx(0,'cafeteria_ambience',-15)
@shot('C04','c04-0.26')
def _(s):   # sit down. she sits down
    s.plate('caf_table'); W0=s.T; D=s.dur; k=W0('c04:down')+.15; kids(s,(1,2)); y=tyl(s,(-.50,.80,0),yaw=20,emo='nervous',look='maya',stain=1.15,sit=.40); y.do(-1,dur=.01,sitting=0); y.do(k,dur=.34,ease='smooth',sitting=1,emo='shock'); y.touch(k+.3,'R',(-.70,.42,.80),.2,'flat'); y.touch(k+.3,'L',(-.30,.42,.80),.2,'flat'); m=s.actor('maya',(.50,.72,0),yaw=-34,sit=.40,sitting=1,emo='dry',look='tum',speaker='MAYA'); m.touch(-1,'L',(.72,.42,.80),.01,'flat'); m.do(-1,dur=.01,R=(16,-6,26,'open',0)); m.touch(W0('c04:down')-.12,'R',(-.02,.40,.80),.16,'flat'); m.do(W0('c04:down'),dur=.15,hpitch=8); m.do(k+.1,dur=.3,emo='warm',hpitch=0)
    s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),trayside(c,((-13,milk),(0,TOAST),(12,applei)),q[2]/100*1.05,t,20),c.restore()))(pk(s,-.50,.26,.775)),'top'); table(s,.55); s.sfx(W0('c04:down')+.03,'thump',0); s.sfx(k+.3,'seat_creak',0); s.shake(W0('c04:down')+.03,5,.18); ap(s,0,.02,.6,1.2,1.62); ap(s,k,.0,.6,1.08,1.75,dur=.5)
@shot('C05','c05-0.16')
def _(s):   # the weight goes
    y=cu(s,'caf_cu','tum',x=1000,y=1580,ppm=860,blur=3,z0=1.10,z1=1.24,cy=.44,yaw=0,emo='dry',gl=1,look=(0,-.5),stain=1.15); W0=s.T; f=W0("c05:feel")-.35; y.do(-1,dur=.01,R=(2,-8,24,'grip',0),L=(5,-26,22,'fist',0),slump=.5,sh=-3); y.hold(-1,'R',lambda c,a=None,h=None,ang=0:toastw(c,.62)); y.do(.35,dur=.3,R=(-6,16,26,'grip',0),mopen=.5); y.do(.72,dur=.1,mopen=0); y.do(.78,dur=.3,R=(10,-8,24,'grip',0)); y.wob(.8,1.8,'bulge',.5,2.6); y.do(1.2,dur=.4,look=(0,0),emo='curious'); y.do(f+.15,dur=.6,slump=0,sh=2,emo='gentle',hpitch=-3); y.do(f+.9,dur=.4,emo='warm',look=(.6,.2))
    ch=bpx(y,'chest',(0,-15,17))
    def wt(c,t):   # an iron weight that has been sitting on her heart turns into a balloon of light
        x,yy,p=ch(t); u=smooth((t-f)/.35); lift=max(0,t-f-.15); q=p/100; Y=yy-lift**1.7*q*62; X=x+q*34*smooth(lift/1.1)+math.sin(lift*2.4)*q*5*min(1,lift); a=smooth((t-.05)/.3)
        if u<1:
            c.save(); c.translate(X,Y); c.scale(q*.82,q*.82); k=a*(1-u); 
            if k>.02: c.scale(k,k); c.drawPath(spline([(-5,-9),(-6,-17),(0,-20),(6,-17),(5,-9)],False),stroke(INK,6)); c.drawPath(spline([(-5,-9),(-6,-17),(0,-20),(6,-17),(5,-9)],False),stroke('7a84b0',3)); b_=poly([(-9,-9),(9,-9),(13,11),(-13,11)]); c.drawPath(b_,stroke(INK,3.6)); c.drawPath(b_,fill('5a6390')); c.drawPath(poly([(-7,-7),(-3,-7),(-6,9),(-10,9)]),fill('8f99c0'))
            c.restore()
        if u>0:
            shine(c,X,Y,q*46*u,.75); shine(c,x,yy,q*60*u,.4*(.8+.2*math.sin(t*5)))
            h_=sk.Path(); r=q*10*back(u,1.8); h_=spline([(X,Y+r*.9),(X-r*1.05,Y-r*.15),(X-r*.55,Y-r*.95),(X,Y-r*.45),(X+r*.55,Y-r*.95),(X+r*1.05,Y-r*.15)],True,.15); c.drawPath(h_,stroke(INK,q*2.6)); c.drawPath(h_,fill('ff6f91')); c.drawOval(sk.Rect.MakeXYWH(X-r*.65,Y-r*.7,r*.4,r*.28),fill('ffffff',.85)); [PR.sparkle(c,X+math.cos(i*1.26+t)*q*24,Y+math.sin(i*1.26+t*1.3)*q*20,q*5*(.6+.4*math.sin(t*6+i)),1,'ffe27a') for i in range(5)]
    s.prop(wt,'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffb45a',.14*smooth((t-f)/.8))),'screen'); s.sfx(.62,'gulp',-6); s.sfx(f,'metalcreak',-14); s.sfx(f+.1,'magic_shimmer',-2); s.sfx(f+.3,'breath',-2)
