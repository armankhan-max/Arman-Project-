from shots1 import *
import shots1
from shots1 import s,Q
mn=motes(30,'#cfe0ff',9,.4,6,3); ff=motes(34,'#ffe89a',10,.8,-6,4.5)
CROWDS=lambda seed=30,**k: Crowd(grid(-3.4,3.4,-1.5,10,6,6,.3,7),seed=seed,**k)
# ================= GLEN
def screwin(c,x,y,sc,t,on=False,slv='#f0852d'):
    q=sc/100; c.save(); c.translate(x,y+4*q); c.scale(q*.55,q*.55); c.save(); c.rotate(180); c.scale(1+.0*t,1); p_bulb(c,t,14,on); c.restore(); 
    a=math.sin(t*3.2)*10; p=skia.Path(); p.moveTo(-230,330); p.quadTo(-60,210,-6+a*.4,74); tube(c,p,34,slv); c.save(); c.translate(-2+a*.4,50); c.rotate(180+a); c.scale(1.6,1.6); hand(c,'open',S1,1,None,t); c.restore(); c.restore()
s('f1',-.05,'street_truck.truck',[C('bug',1.5,6.9,walk=(.25,9.7,2.4),leg='walk',yaw=-.6,ex=[(0,'smirk'),(1.0,'happy')],L='rest',R='rest',lean=-4)],mv='in',draw=[mo],tr='whip')
s('f1','this','street_truck.truck',[C('glen',-1.0,9.2,.15,ex='flat',yaw=.5,L='rest',R='mouth' if 0 else 'give',rp='scoop',shadow=0)],fr=('glen','ms'),mv='push',draw=[mo])
s('f1','drives','street_truck.far',[C('bug',-.6,3.6,back_=True)],fr=(.44,.52,2.0),mv='in',draw=[mo])
s('f1','ran','street_truck.truck',[C('glen',-1.0,9.2,.15,ex='sleepy',yaw=.3,L='shrug',R='shrug',lp=None,shadow=0)],fr=('glen','cu'),mv='in')
s('f2',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='dizzy',yaw=.1,L='head',R='head',shadow=0,look=(0,0))],fr=('glen','cu'),mv='push',draw=[notes()]) if 0 else None
def notes(n=9,seed=3):
    r=random.Random(seed); P=[(r.uniform(150,1770),r.uniform(0,1),r.uniform(.7,1.3)) for _ in range(n)]
    def f(c,t,S):
        for i,(x,ph,q) in enumerate(P):
            u=(t*.28*q+ph)%1; y=1000-u*950; xx=x+math.sin(t*2+i)*30; a=1; c.save(); c.translate(xx,y); c.rotate(math.sin(t*3+i)*12); c.scale(q*1.5,q*1.5)
            p=path([(8,0),(8,-44),(30,-36)],False); c.drawPath(p,K(OL,11)); oval(c,0,0,10,8,'#f58fb0',4); c.drawPath(p,K('#f58fb0',5)); c.restore()
    return f
s('f2',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='dizzy',yaw=.1,L='head',R='head',shadow=0)],fr=('glen','cu'),mv='push',draw=[notes()])
s('f3',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='flat',yaw=.4,L='rest',R='rest',look=(.4,.5),shadow=0),C('bug',.25,9.75,ex=[(0,'neutral'),(.6,'awe')],yaw=-.5,look=(-.5,-.6))],fr=(['glen','bug'],'ms'),mv='in',draw=[mo])
s('f4',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='tender',yaw=.4,look=(.5,.5),shadow=0)],fr=('glen','cu'),mv='in',draw=[mo])
s('f5',-.05,'street_truck.truck',[C('bug',.25,9.75,ex='confused',yaw=-.4,look=(-.5,-.7))],fr=('bug','cu'),mv='in',draw=[mo])
s('f6',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='sad',yaw=.3,R='point',rp=None,look=(.9,-.4),shadow=0),C('bug',.25,9.75,ex='confused',yaw=.4,look=(.8,-.5))],fr=(['glen','bug'],'ms'),mv='in',draw=[mo])
s('f6','end+.05','street.light',[],mv='push',draw=[mo],fr=(.54,.42,1.25))
s('f7',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='calm',yaw=0,L='rest',R='rest',shadow=0)],fr=('glen','ms'),mv='in',draw=[notes(6)])
s('f8',-.05,'street.wide',[C('bug',.3,-2.4,walk=(1.6,6,9),leg='walk',back_=True)],mv='push',draw=[mo],fr=(.55,.45,1.1))
s('f8','walked','street.light',[C('bug',2.4,11.0,back_=True,look=(0,-1))],mv='tiltup',draw=[mo],amt=.7)
s('f8','middle','street.lamp',[],mv='in',draw=[mo])
s('f8','size','street.lamp',[],mv='push',fr=(.44,.42,2.0),draw=[ghostball()]) if 0 else None
def ghost(c,t,S):
    a=max(0,min(1,(t-.35)/.4)); 
    if a>0: x,y,sc,_=S.P(3.33,14.72,5.08); c.save(); c.translate(x,y); c.scale(sc/100,sc/100); c.saveLayer(None,skia.Paint(Alphaf=a*.75)); p_ball_big(c); c.restore(); c.restore()
def p_ball_big(c): oval(c,0,0,13,13,'#fff6e4',2); c.drawArc(skia.Rect.MakeLTRB(-24,-10,-3,10),-60,120,False,K('#e23b3b',1.6)); c.drawArc(skia.Rect.MakeLTRB(3,-10,24,10),120,120,False,K('#e23b3b',1.6))
s('f8','size','street.lamp',[],mv='push',fr=(.44,.42,1.9),draw=[ghost])
s('f8','end+.25','street.light',[C('bug',2.6,11.2,ex='shock',yaw=.2)],fr=('bug','cu'),mv='in')
s('f9',-.1,'street.light',[],blur=0,fr=(.42,.44,1.15),mv='l',amt=.5,draw=[mo])
s('f9','pink','street.light',[],blur=0,fr=(.40,.60,1.9),mv='in',draw=[mo])
s('f10',-.05,'castle.wide',[],mv='in',blur=0,fr=(.62,.28,1.6))
s('f10','look','tree.wide',[],mv='in',blur=0,fr=(.72,.35,1.5))
s('f10','same','street.wide',[],mv='in',blur=0,fr=(.62,.28,1.7))
s('f10','cloud','top.wide',[],mv='in',blur=0,fr=(.62,.2,1.6))
s('f10','clocks','hall.wide',[],mv='in',blur=0,fr=(.5,.37,2.4))
s('f11',-.1,'kitchen.clock',[],mv='push',amt=.6)
s('f11','seven#2','bunk.clock',[],mv='push',amt=.6)
s('f11','seven#3','door.wide',[],fr=(.24,.23,3.0),mv='push',amt=.6)
s('f12',-.05,'street.wide',[C('bug',0,-2.6,ex=[(0,'flat'),(1.0,'smirk')],yaw=0)],fr=('bug','cu'),mv='push',draw=[mo])
# ================= TRUTH
s('g1',-.05,'hall.floor',[C('bug',.0,3.0 if 0 else 1.9,ex='angry',yaw=.1,L='rest',R='rest'),Crowd(HALL[:52],ex=('worry','sad','scared'),seed=50,yaw=(0,0))],fr=('bug','ms'),mv='push')
s('g1','end+.05','hall.wide',[C('bug',0,3.4,.78,ex='angry',yaw=.1,shadow=0),Crowd(HALL,ex=('worry','sad','flat'),seed=50,yaw=None,look=(.8,.3))],mv='in')
s('g2',-.05,'hall.floor',[C('prof',-.15,1.9,ex=[(0,'shy'),(1.2,'sad')],yaw=.3,L='rest',R='pointup',look=(.4,.6))],fr=('prof','cu'),mv='in')
s('g3',-.05,'yard.wide',[Crowd([(-3.6,3.0,0),(-2.2,4.0,0),(-.7,3.0,0),(.9,3.9,0),(2.4,3.0,0),(3.8,4.2,0)],ex=HAPPY,seed=60,leg='run',vx=.55,yaw=.6,L=('up','swing'),R=('swing','up'),direct=True)],mv='r',tr='flash',draw=[mo])
s('g3','told','yard.wide',[C(rand_boy(110),-.7,2.8,ex='flat',yaw=-.5,look=(-.7,-.5)),C(rand_boy(111),.6,2.9,ex='worry',yaw=-.5,look=(-.7,-.5))],mv='in',fr=(.5,.62,1.6))
s('g4',-.05,'yard.wide',[C('mom2',-1.0,3.6,ex='happy',L='cup',R='wave',yaw=.4),C(rand_boy(110),1.2,3.4,ex='happy',walk=(3.6,3.0,2.6),leg='run',yaw=.7,L='swing',R='wave')],fr=(.47,.56,1.35),mv='in')
s('g5',-.05,'yard.wide',[C(rand_boy(112),-1.6,3,ex='happy',yaw=.2),C(rand_boy(113),-.5,2.8,ex='grin',yaw=0),C(rand_boy(114),.7,2.9,ex='happy',yaw=0),C(rand_boy(115),1.8,3.0,ex='grin',yaw=-.2)],fr=(.5,.6,1.35),mv='r')
s('g6',-.05,'yard.wide',[Crowd(grid(-3.4,3.4,2.2,5.6,7,3,.2,6),ex=('cry','worry','scared','sad'),seed=62,talk=True,L=('pray','cheer'),R=('pray','up'),yaw=0,act='bounce')],mv='push')
s('g7',-.05,'street.lamp',[],mv='in',draw=[mo],fr=(.44,.42,1.3))
s('g7','didn','street.wide',[Crowd(grid(-3,3,-1.5,7,4,4,.3,7),ex=('confused','awe','neutral'),seed=64,yaw=.3,look=(.5,-.8),direct=True)],mv='in',draw=[mo])
s('g7','came','yard.wide',[Crowd([(x,8.4-(i%2)*.1,0) for i,x in enumerate((-6,-4.6,-3.1,-1.7,-.2,1.3,2.7,4.2,5.7))],ex=HAPPY,seed=66,L=('up','rest'),R=('up','wave'),act='hop')],mv='in',draw=[mo])
def leap(i,x,t0,sp=1.6): return C(rand_boy(120+i),x,7.2,lambda t:max(0,1.7*math.sin(max(0,min(1,(t-t0)/.8))*3.14)),walk=(x+.5,3.2,1.6,t0),t0=t0,ex=HAPPY[i%4],L='up',R='up',leg='jump',shadow=1)
s('g8',-.05,'yard.wide',[leap(i,x,i*.14) for i,x in enumerate((-2.6,1.6,-.6,3.2,-4,.6,2.3))],mv='in',draw=[mo])
s('g8','through','castle.wide',[C(rand_boy(130+i),x0,3.4+i*.35,walk=(x1,2.6+i*.3,1.5),leg='run',yaw=.8 if x1>x0 else -.8,ex=HAPPY[i%4],L='swing',R='swing') for i,(x0,x1) in enumerate([(-6.3,-1),(6.6,1.5),(-6.8,-2),(6.9,2.5),(-7,.5)])],mv='in',draw=[mo])
s('g8','fifty','yard.wide',[C('stick',-.3,3.0,ex='grin',yaw=.3,R='stickup',rp='stick',L='hips')],fr=('stick','mf'),mv='snap',post=[lambda o,t,d:sepia(o,.85)])
s('g8','eighty','street.side',[C('dex',3.0,7.0,ex='grin',yaw=.4,L='up',R='cheer',act='bounce')],fr=('dex','mf'),mv='snap',post=[lambda o,t,d:vhs(o,t)])
s('g8','summer','top.wide',[C(dict(CH['prof'],top='#5ad0e0',sleeve='#e6f7fa',pants='#e6f7fa',shoe='#5ad0e0',hair='#b06ad8',hair2='#d09aee',shirt='#ffffff',style='bolt'),0,2.4,1.0+0,ex='smirk',L='wide',R='wide',shadow=0,act='sway')],fr=(.5,.45,1.7),mv='snap',draw=[hover])if 0 else None
def hover(c,t,S):
    x,y,sc,_=S.P(0,2.4,.62); q=sc/100; c.save(); c.translate(x,y); c.scale(q,q); rr(c,-46,-4,92,11,5,'#5ad0e0',4); 
    for s_ in(-28,28): sh(c,smooth([(s_-9,8),(s_+9,8),(s_+3,26+math.sin(t*40)*6),(s_-3,26+math.sin(t*40)*6)]),'#c8f3f8',2.5)
    c.restore()
s('g8','summer','street.wide',[C(dict(CH['prof'],top='#5ad0e0',sleeve='#e6f7fa',pants='#e6f7fa',shoe='#5ad0e0',hair='#b06ad8',hair2='#d09aee',shirt='#ffffff',style='bolt'),0,2.4 if 0 else -1.6,lambda t:.75+math.sin(t*4)*.08,ex='smirk',L='wide',R='wide',shadow=1,act='sway')],fr=(.5,.55,1.35),mv='snap',draw=[lambda c,t,S:hover2(c,t,S)])
def hover2(c,t,S):
    x,y,sc,_=S.P(0,-1.6,.75+math.sin(t*4)*.08); q=sc/100; c.save(); c.translate(x,y+4*q); c.scale(q,q); rr(c,-46,-4,92,11,5,'#5ad0e0',4)
    for s_ in(-28,28): sh(c,smooth([(s_-9,8),(s_+9,8),(s_+3,26+math.sin(t*40)*6),(s_-3,26+math.sin(t*40)*6)]),'#c8f3f8',2.5)
    c.restore()
s('g8','every','street.wide',[Crowd(grid(-3.6,3.6,-3,16,8,11,.3,7),ex=HAPPY,seed=30,act='hop',R=('up','cheer','wave'),L=('rest','up'),yaw=0)],mv='pull',draw=[mo])
s('g9',-.05,'street.wide',[C('cap',0,-3.0,ex='sad',yaw=-.2,L='hold',R='rest',look=(-.3,.5)),Crowd(grid(-3.4,3.4,0,14,7,7,.3,7),ex=HAPPY,seed=30,act='hop',R=('up','cheer'))],fr=('cap','ms'),mv='in',draw=[mo])
s('g10',-.05,'kitchen.close',[C('stick',-.1,1.5,ex='flat',yaw=.2,R=(24,4,'fist',180),L='hips')],fr=('stick','ms',None,.08),mv='in',draw=[item(U(lambda c,t:(oval(c,0,0,30,30,'#c9ccd6',5),oval(c,0,0,22,22,'#dfe2ea',2.5),oval(c,-2,-3,9,11,'#c9ccd6',2.5))),1400,430,330,.2)])
s('g10','dex','kitchen.close',[C('dex',-.1,1.5,ex='worry',yaw=-.3,L=(20,6,'fist',160),R='rest',look=(-.6,.4))],fr=('dex','ms'),mv='in')
s('g10','line','door.wide',[C('cap',-.9,2.3,ex='sad',yaw=.5,look=(.7,.1)),C('stick',-1.7,2.4,ex='sad',yaw=.5,look=(.7,0)),C('tiny',1.15,2.2,ex='sad',yaw=-.5,look=(-.7,0))],mv='push',fr=(.5,.56,1.15))
s('g11',-.05,'door.wide',[C('bug',-.05,2.0,ex='sad',yaw=.4,look=(.8,.1),L='chest',R='rest')],fr=('bug','cu'),mv='in')
s('g12',-.05,'door.wide',[C('bug',-.05,2.0,ex='worry',yaw=.1,look=(0,.4),L='chest',R='chest',tears=.2)],fr=('bug','cu'),mv='push')
s('g12','baby','street.wide',[(0,1.5,0,sp.wagon('baby',laugh=True))],fr=(.47,.76,3.0),blur=5,mv='in',tr='x',post=[lambda o,t,d:sepia(o,.35)],draw=[mo])
# ================= CLIMB
s('h1',-.05,'tree.wide',[C('bug',.3,-5.0,back_=True)],mv='push',draw=[leaves()],amt=.6)
s('h1','climb','tree.base',[C('bug',.62,2.3,lambda t:.2+t*.9,leg='climb',back_=True,L='reach',R='reach',shadow=0)],mv='up',draw=[leaves(14)])
s('h2',-.05,'tree.wide',[C('bug',.55,2.6,lambda t:2.2+t*1.5,leg='climb',back_=True,L='reach',R='reach',shadow=0),Crowd(BALP,ex=('awe','worry','shock'),seed=6,yaw=(0,0))],fr=(.5,.55,1.75),mv='up',draw=[leaves()],amt=1.6)
s('h2','last','tree.wide',[C('bug',.3,3.4,lambda t:9.8+t*1.3,leg='climb',back_=True,L='reach',R='reach',shadow=0)],fr=(.5,.2,1.9),mv='up',draw=[leaves()])
s('h2','where','top.wide',[C('bug',0,2.5,lambda t:min(0,-1.4+t*1.3),ex='determined',L='reach',R='reach',shadow=0)],mv='in',draw=[leaves()])
s('h3',-.05,'top.wide',[C('bug',0,2.2,ex=[(0,'worry'),(.7,'shock')],yaw=-.1,look=(-.3,-.3),L='rest',R=(40,-24,'open',165))],fr=('bug','cu'),mv='push',draw=[leaves(10)])
s('h4',-.1,'yard.wide',[C('mom2',-.3,4.2,ex='happy',L='cup',R='cup',yaw=.3)],fr=('mom2','ms'),mv='push',tr='x',draw=[ff],post=[lambda o,t,d:dream(o)])
s('h5',-.05,'street.left',[C('mom3',-4.9,8.6,ex='laugh',L='cup',R='cup',yaw=.2)],fr=('mom3','ms'),mv='push',draw=[ff],post=[lambda o,t,d:dream(o)])
s('h6',-.05,'street.side',[C('mom4',4.6,8.6,ex='angry',L='hips',R='pointup',yaw=-.2)],fr=('mom4','ms'),mv='push',draw=[ff],post=[lambda o,t,d:dream(o)])
s('h7',-.05,'top.wide',[C('bug',0,2.9,back_=True,L='rest',R='rest')],mv='in',draw=[callrings,ff])if 0 else None
def callrings(c,t,S):
    r=random.Random(8)
    for i in range(16):
        x,y=r.uniform(120,1800),r.uniform(560,790); u=(t*.7+r.random())%1
        for k in(0,.3): 
            v=(u+k)%1; a=round((1-v)*.8,1)
            if a>0: c.drawArc(skia.Rect.MakeLTRB(x-70*v,y-70*v,x+70*v,y+70*v),200,140,False,K('#fff0b8',5,a))
s('h7',-.05,'top.wide',[C('bug',0,2.9,back_=True)],mv='push',draw=[callrings,ff],amt=.7)
s('h7','porches','top.wide',[],fr=(.5,.66,2.2),mv='r',draw=[callrings,ff],blur=0)
s('h7','calling','top.wide',[C('bug',0,2.2,ex='cry',yaw=.1,L='chest',R='chest',look=(0,.2),tears=.25)],fr=('bug','cu'),mv='in',draw=[ff])
s('h8',-.05,'bunk.low',[C('stick',.1,2.4,ex='shy',yaw=.2,look=(-.8,.2),rp='stick',R='rest',blush=1)],fr=('stick','cu'),mv='snap')
s('h9',-.1,'porch.wide',[C('mom',0,3.7,.4,ex='worry',L='cup',R='cup',yaw=.1,shadow=0)],fr=('mom','mf'),mv='push',tr='x',draw=[ff],tint='#d8d4f0')
s('h9','end+.1','top.wide',[C('bug',0,2.2,ex='shock',yaw=0,L='rest',R='rest')],fr=('bug','cu'),mv='in',draw=[ff])
s('h10',-.05,'top.wide',[C('bug',0,2.2,ex=[(0,'awe'),(1.0,'cry')],yaw=0,L='rest',R='face',tears=lambda t:.2 if t<1.2 else 1)],fr=('bug','cu'),mv='push',draw=[ff])
s('h11',-.05,'top.wide',[C('bug',0,2.7,back_=True)],mv='pull',draw=[ff,leaves(8)],amt=.8)
# ================= CAPTAIN
s('i1',-.1,'bunk.low',[C('bug',-.55,2.8,ex='sad',yaw=.6,look=(.6,0)),C('cap',.75,2.9,ex=[(0,'neutral'),(.8,'shock')],yaw=-.4,L='hold')],fr=(['bug','cap'],'ms'),mv='in',dim=.12)
s('i1','end+.1','bunk.low',[C('cap',.5,2.4,ex=[(0,'shock'),(.5,'scared')],yaw=-.2,L='hold',R='rest')],fr=('cap','cu'),mv='push',dim=.12)
s('i2',-.05,'bunk.low',[C('cap',.5,2.4,ex='scared',yaw=.6,look=(.9,0),L='hold',R='rest',sweat=1)],fr=('cap','cu'),mv='in',dim=.12)
s('i3',-.05,'bunk.low',[C('bug',-.2,2.4,ex='angry',yaw=.4,tears=.2,look=(.4,0))],fr=('bug','cu'),mv='snap',dim=.12)
s('i4',-.05,'bunk.low',[C('cap',.5,2.4,ex='sad',yaw=0,L='hold',R='rest',look=(-.3,.7))],fr=('cap','ms'),mv='in',dim=.12)
s('i4','takes','bunk.low',[C('cap',.5,2.4,ex='sad',yaw=0,L=(-10,24,'open',160),R=[(0,(-12,26,'open',150)),(1.0,(2,34,'open',150))],glove=False,look=(0,.8))],fr=('cap','ms'),mv='push',dim=.12,draw=[lambda c,t,S:gloveoff(c,t,S)])
def gloveoff(c,t,S):
    x,y,sc,_=S.P(.5,2.4,.52); q=sc*1.38/193*1.0; u=min(1,t/1.0); c.save(); c.translate(x+q*(-8+14*ease(u)),y+q*(6)); c.scale(q*1.3,q*1.3); c.rotate(-14*ease(u)); hand(c,'fist',S1,1,None,t,glove=True); c.restore()
s('i4','supposed','bunk.low',[],fr=(.5,.62,3.0),mv='in',dim=.35,draw=[lambda c,t,S:(c.save(),c.translate(960,420),c.scale(9.5,9.5),hand(c,'fist',S1,1,None,t,glove=True),oval(c,-2,12,11,10,'#7a3f1c',0),oval(c,-2,12,8,7,'#5f2f14',0),c.restore())])
s('i5',-.05,'bunk.low',[C('cap',.5,2.4,ex='cry',yaw=-.1,L='rest',R='rest',glove=False,look=(-.2,.6),tears=.2)],fr=('cap','cu'),mv='in',dim=.12)
s('i5','watch','porch.wide',[C('mom',.35,3.6,.4,ex='happy',yaw=-.4,L='point',R='hips',shadow=0),C('cap',-1.0,1.2,ex='flat',yaw=.4,glove=True,L='hold',R='holdup',rp='ball'),(1.4,1.2,0,sp.wagon('baby'))],mv='in',tr='x',post=[lambda o,t,d:memory(o)],tint='#ffe6cc')
s('i5','wagon','street_ok.wide',[(1.0,2.4,0,sp.wagon('baby')),C('cap',-.4,2.4,ex='worry',yaw=.6,look=(.5,.5),L='hold',R='rest')],mv='in',post=[lambda o,t,d:memory(o)],fr=(.52,.66,1.9))
s('i5','stop','street.side',[(2.45,6.0,0,sp.wagon('baby'))],fr=(.50,.74,2.6),mv='hand',post=[lambda o,t,d:memory(o)])
s('i5','said#2','street_ok.light',[C('cap',1.6,11.0,ex='smirk',yaw=.1,L='hold',R=[(0,'hold'),(.4,(44,-8,'fist',175))],rp='ball')],fr=('cap','ms'),mv='push',post=[lambda o,t,d:memory(o)])
s('i6',-.05,'bunk.low',[C('cap',.5,2.4,ex='cry',yaw=0,L='rest',R='rest',glove=False,look=(0,.7),tears=1)],fr=('cap','cu'),mv='in',dim=.12)
s('i7',-.1,'street_ok.light',[C('cap',1.7,11.0,1.25,shadow=0,ex=[(0,'determined'),(.5,'yell')],yaw=.4,L='wide',R=[(0,(-20,-30,'fist',190)),(.45,(48,-40,'open',160))],lean=lambda t:-12 if t<.45 else 12,leg='wide'),(lambda t:2.0+max(0,t-.45)*.8,11.1,lambda t:2.7+max(0,t-.45)*6,lambda c,x,y,sc,t,S:sp.ball(6)(c,x,y,sc,t,S) if t>.45 else None)],mv='shake',post=[lambda o,t,d:memory(o)],amt=.5,tr='x')
s('i7','best','street_ok.lamp',[],mv='in',fr=(.5,.4,1.2),post=[lambda o,t,d:memory(o)],draw=[lambda c,t,S:arcball(c,t,S)])
def arcball(c,t,S):
    u=min(1,t/1.75); x=lerp(150,850,u); y=lerp(1150,430,u)-420*math.sin(u*math.pi)*.55; r=lerp(95,42,u)
    for k in range(7): v=max(0,u-.018*k); xx=lerp(150,850,v); yy=lerp(1150,430,v)-420*math.sin(v*math.pi)*.55; c.drawCircle(xx,yy,lerp(95,42,v)*(1-k*.1),F('#fff3c4',round(.3-.035*k,2)))
    if u<1: c.save(); c.translate(x,y); c.rotate(t*420); c.scale(r/13,r/13); p_ball_big(c); c.restore()
s('i7','end+.1','street.lamp',[],mv='rumble',fr=(.46,.42,1.6),post=[lambda o,t,d:memory(o)],draw=[flashw(0,.25),glass(860,430,520,0)])
s('i8',-.25,'street.side',[(2.45,6.0,0,sp.wagon('baby',laugh=True))],fr=(.50,.74,2.6),mv='in',post=[lambda o,t,d:memory(o)],draw=[sparkle(960,430,2,.1)])
s('i9',-.05,'street.wide',[C('cap',-.7,.6,ex='confused',yaw=.4,look=(.5,-.9),L='hold',R='rest'),(.6,.6,0,sp.wagon('baby',laugh=True))],mv='in',fr=(.5,.62,1.7),post=[lambda o,t,d:memory(o)])
s('i9','thought','bunk.low',[C('cap',.5,2.4,ex='cry',yaw=-.2,glove=False,L='chest',R='rest',look=(-.4,.3),tears=1)],fr=('cap','cu'),mv='in',dim=.12,tr='x')
s('i10',-.05,'bunk.low',[C('bug',-.3,2.3,ex='yell',yaw=.4,L='wide',R='wide',tears=1)],fr=('bug','ms'),mv='shake',dim=.12)
s('i11',-.05,'bunk.low',[C('cap',.5,2.3,ex='sob',yaw=-.3,L='wide',R='wide',glove=False,tears=1,act='tremble')],fr=('cap','ms'),mv='shake',dim=.12)
s('i11','fix','bunk.low',[C('cap',.5,2.3,ex='sob',yaw=0,L='head',R='head',glove=False,tears=1,act='tremble')],fr=('cap','cu'),mv='push',dim=.12)
s('i12',-.05,'bunk.wide',[C('cap',.45,3.0,leg='sit',ex='cry',L='knee',R='face',glove=False,tears=1,yaw=-.2),C('bug',-.75,3.0,ex='sad',yaw=.4,look=(.4,.4))],mv='in',dim=.18,fr=(.5,.6,1.5))
s('i12','supposed','bunk.low',[C('cap',.5,2.3,leg='sit',ex='cry',L='chest',R='chest',glove=False,tears=1,look=(0,.5))],fr=('cap','cu'),mv='in',dim=.12)
s('i13',-.05,'bunk.low',[C('bug',-.2,2.4,ex='cry',yaw=.3,tears=.25,L='chest',R='chest',look=(.3,.2))],fr=('bug','cu'),mv='in',dim=.12)
s('i14',-.05,'bunk.low',[C('cap',.5,2.4,leg='sit',ex='sob',L='face',R='rest',glove=False,tears=1,yaw=.1)],fr=('cap','cu'),mv='push',dim=.12)
s('i15',-.1,'door.wide',[C('bug',-.5,2.2,ex='sad',yaw=.3,look=(.4,0)),C('cap',.55,2.2,ex='sad',yaw=-.3,look=(-.4,0),glove=False)],fr=(['bug','cap'],'ms'),mv='in',draw=[mo])
s('i15','same','door.wide',[C('bug',-.5,2.2,ex='tender',yaw=.4,L=(6,-46,'open',90),look=(.4,0)),C('cap',.55,2.2,ex='tearsmile',yaw=-.4,look=(-.4,0),glove=False)],fr=(['bug','cap'],'ms'),mv='push',draw=[mo])
# ================= VOTE
s('j1',-.05,'hall.wide',[Crowd(HALL,ex=('neutral','worry','flat','determined'),seed=50,yaw=(0,0)),C('bug',.0,3.4,.78,ex='determined',L='rest',R='rest',shadow=0),C('judge' if 0 else 'prof',-1.6,2.6,ex='determined',yaw=.4,R='pump',rp='gavel')],mv='pull')
s('j2',-.05,'hall.wide',[Crowd(HALL,ex=('yell','angry','determined'),seed=50,yaw=(0,0),talk=True,L=('cheer','rest'),R=('cheer','up')),C('bug',.0,3.4,.78,ex='worry',shadow=0)],mv='rumble',fr=(.5,.52,1.25),amt=.6)
s('j3',-.05,'hall.floor',[C('bug',.0,2.0,ex='sad',yaw=.1,look=(.2,-.3))],fr=('bug','ms'),mv='push')
s('j3','three','hall.wide',[Crowd(HALL,ex=('happy','tender','happy'),seed=50,yaw=(0,0),L=('fwd','rest'),R=('fwd','give')),C('bug',.0,3.4,.78,back_=True,shadow=0)],mv='in')
s('j3','school','castle.wide',[C('bug',0,1.4,ex='laugh',L='up',R='up',act='jump'),C('cap',-1.2,1.8,ex='laugh',R='up',L='rest',act='hop'),C('stick',1.2,1.8,ex='grin',R='stickup',rp='stick',act='hop'),C('dex',2.3,2.4,ex='grin',L='up',R='up',act='jump')],mv='in',tr='x',draw=[mo,confetti(40)])
s('j3','last','street.wide',[C('bug',-.6,-1.8,back_=True,R=(30,40,'fist',0)),C('cap',.55,-1.8,back_=True)],mv='in',tr='x',draw=[mo])
s('j4',-.1,'hall.floor',[C('bug',.0,2.0,ex='cry',yaw=0,tears=1,L='pray',R='pray')],fr=('bug','cu'),mv='push')
s('j5',-.1,'hall.floor',[C('tiny',.35,2.2,ex='worry',yaw=-.4,look=(-.5,-.7),L='chest',R='chest'),C('bug',-.7,2.2,ex='shock',yaw=.4,look=(.5,.5))],fr=(['tiny','bug'],'ms'),mv='in')
s('j5','heard','hall.floor',[C('tiny',.35,2.0,ex='cry',yaw=-.3,look=(-.4,-.6),L='chest',R='chest',tears=.25,act='tremble')],fr=('tiny','cu'),mv='push')
s('j6',-.05,'hall.floor',[C('bug',-.45,2.2,leg='crouch',ex='tearsmile',yaw=.5,look=(.5,.2),L='rest',R=(44,16,'open',-90)),C('tiny',.4,2.2,ex='worry',yaw=-.5,look=(-.5,-.3),L='chest',R='chest')],fr=(['bug','tiny'],'ms'),mv='in')
s('j6','spaghetti','hall.floor',[C('bug',-.3,2.1,ex='tender',yaw=.4,look=(.4,.3),tears=.2)],fr=('bug','cu'),mv='in')
s('j7',-.05,'hall.floor',[C('tiny',.35,2.0,ex=[(0,'awe'),(.7,'tender')],yaw=-.2,look=(-.3,-.4),L='chest',R='chest')],fr=('tiny','cu'),mv='in')
s('j8',-.05,'hall.floor',[C('tiny',.35,2.0,ex='tender',L='hold',R='hold',rp='helmet',look=(0,.6))],fr=('tiny','ms'),mv='in')
s('j9',-.05,'hall.floor',[C('stick',.1,2.0,ex='cry',yaw=.3,look=(.6,.3),rp='stick',R='rest',tears=.2)],fr=('stick','cu'),mv='in')
s('j10',-.05,'hall.floor',[C('prof',-.1,2.0,ex='sad',look=(0,.6),L='rest',R='rest',tears=.2)],fr=('prof','cu'),mv='in')
s('j11',-.05,'hall.floor',[C('dex',.1,2.0,ex='sad',yaw=-.3,L=(16,14,'fist',160),R=(-24,16,'fist',90),look=(-.5,.5))],fr=('dex','cu'),mv='in')
s('j11','end+.2','hall.wide',[Crowd(HALL,ex=('tender','sad','tearsmile'),seed=50,yaw=(0,0)),C('bug',.0,3.4,.78,ex='tearsmile',shadow=0),C('tiny',-.9,2.4,ex='happy'),C('cap',1.1,2.4,ex='sad',yaw=-.3,glove=True)],mv='in')
# ================= BULB
s('k1',-.05,'street.light',[C('bug',1.4,10.6,back_=True),C('cap',2.4,10.9,back_=True),C('stick',.4,11,back_=True),C('tiny',3.2,10.8,back_=True)],mv='tiltup',amt=.5,draw=[mo],tr='flash')
s('k1','how','street.wide',[C('bug',0,-2.6,ex=[(0,'smirk'),(1.4,'confused')],L='hips',R='mouth',yaw=.1)],fr=('bug','ms'),mv='in',draw=[mo])
s('k2',-.05,'street.wide',[Crowd(grid(-3.6,3.6,-4.2,18,8,12,.25,7),ex=('determined','grin','happy'),seed=30,L=('hips','cross'),R=('hips','cross'),yaw=0),C('bug',0,-5.2,ex='determined',L='hips',R='hips')],mv='pull',draw=[lines(24,'#ffe8a0',.4)])
s('k3',-.05,'street_truck.truck',[C('glen',-1.0,9.2,.15,ex='tender',yaw=.5,L='rest',R=(46,8,'fist',180),rp='bulb',shadow=0),C('bug',.25,9.75,ex='awe',yaw=-.5,L='chest',R='chest')],fr=(['glen','bug'],'ms'),mv='in',draw=[mo])
def pyramid(n=6,x=2.35,y=13.2,top=True,shake=1,upto=99,cap=True):
    o=[]; k=0
    for r in range(n):
        m=n-r
        for i in range(m):
            k+=1
            if k>upto: break
            o.append(C(rand_boy(150+k),x+(i-(m-1)/2)*.56,y+r*.02,r*.83,ex=('grit','determined','scared','grit','sleepy')[k%5],L='up' if r<n-1 else 'up',R='up',shadow=1 if r==0 else 0,act='tremble' if shake else None,yaw=random.Random(k).uniform(-.3,.3)))
    return o
s('k4',-.05,'tree.base',[],mv='up',fr=(.55,.4,1.4)) 
s('k4','one','street.light',pyramid(4,upto=0)+[C(rand_boy(151+i),1.5+ (i%3)*.55,12.4,(i//3)*.85+.5,t0=i*.16,ex='grit',L='up',R='up',shadow=0) for i in range(9)],mv='in',draw=[mo])
s('k5',-.05,'street.light',[C(rand_boy(161),1.55,11.6,.95,ex='grit',shadow=0,act='tremble'),C('cereal',1.35,11.6,0,ex='sleepy',L='up',R='up',act='tremble',yaw=.1),C('stick',2.65,11.7,0,ex='grit',L='up',R='up',act='tremble',yaw=-.3),C(rand_boy(162),2.3,11.7,.95,ex='scared',shadow=0,act='tremble')],fr=(['cereal','stick'],'cu',None,-.1),mv='hand')
s('k6',-.05,'street.light',[C(rand_boy(161),1.55,11.6,.95,ex='grit',shadow=0,act='tremble'),C('cereal',1.35,11.6,0,ex='sleepy',L='up',R='up',act='tremble',yaw=.4),C('stick',2.65,11.7,0,ex='angry',L='up',R='up',act='tremble',yaw=-.5),C(rand_boy(162),2.3,11.7,.95,ex='scared',shadow=0,act='tremble')],fr=('stick','cu'),mv='hand')
PYT=[C(rand_boy(170+i),3.4+x,15.0,z,ex=e,L='up',R='up',shadow=0,act='tremble') for i,(x,z,e) in enumerate([(-.28,2.4,'grit'),(.3,2.4,'scared'),(-.85,1.55,'grit'),(0,1.55,'determined'),(.85,1.55,'grit'),(-1.15,.7,'scared'),(-.55,.7,'grit'),(.55,.7,'grit'),(1.15,.7,'determined')])]
s('k7',-.05,'street.light',pyramid(5,2.6,14.0)+[C('cap',2.6,14.0,4.15,ex='determined',L='rest',R='reach',rp='bulb',shadow=0,glove=True)],mv='up',draw=[mo])
LX,LY,LZ=3.4,15,5.08
s('k7','bulb','street.lamp',[C('cap',2.55,14.55,3.45,ex='determined',L='rest',R='behind',shadow=0,yaw=.4,look=(.6,-.8)),(lambda t:3.0+min(1,t/1.2)*.16,14.5,lambda t:4.45+min(1,t/1.2)*.30,lambda c,x,y,sc,t,S:screwin(c,x,y,sc,t*.3,slv='#2f6fc0')),C(rand_boy(171),2.35,14.65,2.9,ex='grit',shadow=0,L='up',R='up'),C(rand_boy(172),2.95,14.65,2.9,ex='scared',shadow=0,L='up',R='up')],mv='in',fr=(.42,.55,1.15))
s('k7','inch','street.lamp',[(3.22,14.5,lambda t:4.76+abs(math.sin(t*5))*.05,lambda c,x,y,sc,t,S:screwin(c,x,y,sc,t*2,slv='#2f6fc0'))],mv='push',fr=(.42,.45,1.6),amt=.5)
s('k8',-.05,'street.lamp',[C('cap',2.65,14.6,3.0,ex='sad',L='rest',R='rest',rp='bulb',shadow=0,yaw=.1,look=(.2,.4))],fr=('cap','cu'),mv='in')
s('k9',-.05,'street.light',[C('tiny',1.9,11.2,0,ex=[(0,'worry'),(.8,'dizzy')],L='up',R='mouth',yaw=0,look=(0,-.6)),C(rand_boy(163),1.9,11.25,.98,ex='shock',shadow=0,look=(0,1))],fr=('tiny','ms',None,0),mv='in')
s('k10',-.05,'street.light',[Crowd([(1.0+i*.62,11.6+(i%2)*.2,.55) for i in range(5)]+[(1.3+i*.62,11.8,1.4) for i in range(4)],ex=('shock','scared','yell'),seed=70,talk=True,L=('up','flail'),R=('up','flail'),yaw=(1.9,0))],mv='snap',fr=(.40,.62,1.35))
s('k10','end+.02','street.light',[C('tiny',1.9,11.0,0,ex='yell',lean=12,L='rest',R='rest',act='sneeze')],fr=('tiny','ms'),mv='shake',amt=2,draw=[poof(960,700,330,.12,22,cols=('#e6fbff','#c8f3f8')),lines(30,'#ffffff',.6)])
SKY=lambda *ch,**k: None
def fall(t,x0=960,y0=-120,v=900): return y0+v*t
def bigbulb(fx,fy,rot=220,sc=3.4,on=False,t0=0):
    def f(c,t,S):
        if t<t0: return
        t-=t0; c.save(); c.translate(fx(t),fy(t)); c.rotate(rot*t); c.scale(sc,sc); p_bulb(c,t,0,on); c.restore()
    return f
s('k11',-.55,'street.lamp',[C('cap',2.75,14.6,3.0,ex='shock',L='wide',R='reach',shadow=0,yaw=.2,look=(.5,.7),lean=-6)],fr=('cap','ms'),mv='rumble',draw=[bigbulb(lambda t:1250+t*70,lambda t:330-260*t+330*t*t,160)])
s('k11',-.02,'street.wide',[Crowd(grid(-3.2,3.2,-3.4,6,6,5,.25,7),ex=('shock','scared'),seed=30,yaw=0,look=(0,-1),L=('head','up','face'),R=('head','up'))],mv='push',draw=[bigbulb(lambda t:960+math.sin(t)*30,lambda t:120+t*110,70,4.2)],amt=.6)
s('k12',-.05,'street.wide',[(.25,1.0,0,lambda c,x,y,sc,t,S:sp.dog(glass=True)(c,x,y,sc*1.9,t,S))],fr=(.5,.70,2.2),mv='shake',draw=[bigbulb(lambda t:1000+max(0,t-.42)*900,lambda t:-150+t*1650 if t<.42 else 545-900*(t-.42)+900*(t-.42)**2,300),lambda c,t,S:burst(c,1000,600,90,'#ffc93c') if .4<t<.52 else None])
s('k12','bounces#2','street.side',[C('dex',3.2,6.8,ex='shock',yaw=-.5,look=(-.7,-.7),L=(46,-10,'fist',165),R='rest')],fr=('dex','ms'),mv='shake',draw=[bigbulb(lambda t:100+t*1300 if t<.4 else 620+(t-.4)*700,lambda t:200+t*620 if t<.4 else 448-1300*(t-.4)+800*(t-.4)**2,340),lambda c,t,S:burst(c,640,470,90,'#ffc93c') if .4<t<.52 else None])
s('k12','stick','tree.base',[C('stick',.0,.9,ex='yell',yaw=.5,L='rest',R=[(0,(-10,-30,'fist',230)),(.45,(56,-14,'fist',110))],rp='stick',leg='wide',lean=lambda t:-10 if t<.45 else 12)],fr=('stick','mf'),mv='shake',draw=[bigbulb(lambda t:1500-t*560 if t<.5 else 1220+(t-.5)*1500,lambda t:-60+t*900 if t<.5 else 390-900*(t-.5),340),lambda c,t,S:burst(c,1240,400,100,'#ffc93c') if .48<t<.62 else None])
s('k12','lands','kitchen.close',[C('cereal',.0,1.5,ex=[(0,'sleepy'),(.45,'shock')],L='hold',R='hold',rp='helmet',look=(0,.3))],fr=('cereal','ms'),mv='shake',draw=[bigbulb(lambda t:960,lambda t:-200+t*1900 if t<.45 else 700,200) if 0 else (lambda c,t,S:bowlbulb(c,t))]) 
def bowlbulb(c,t):
    if t<.42: y=-150+t*2100; bigbulb(lambda q:985,lambda q:y,300)(c,t,None)
    elif t<.9: poof(985,720,150,.42,12,cols=('#e8b04a','#ffd98a','#fffaf0'))(c,t,None)
    else: bigbulb(lambda q:985+(q-.9)*240,lambda q:720-(q-.9)*1700+500*(q-.9)**2,300)(c,t,None)
s('k12','captain','street.lamp',[C('cap',2.8,14.6,2.9,ex='determined',yaw=.3,L=[(0,'rest'),(.7,(30,-50,'open',178))],R='rest',shadow=0,glove=True,look=(.2,-1))],fr=('cap','ms',None,0),mv='push',draw=[bigbulb(lambda t:760+t*16,lambda t:1250-t*900+215*t*t if 0 else 60+40*math.sin(t*2),60,3.0,t0=.9)],amt=.7)
s('k12','old','bunk.low',[],mv='push',dim=.55,draw=[lambda c,t,S:rays(c,t,960,560),lambda c,t,S:(c.save(),c.translate(960,380+math.sin(t*2)*8),c.scale(9.5,9.5),hand(c,'fist',S1,1,None,t,glove=True),oval(c,-2,12,11,10,'#7a3f1c',0),oval(c,-2,12,8,7,'#5f2f14',0),c.restore())])
s('k13',-.12,'bunk.low',[],mv='shake',dim=.55,draw=[lambda c,t,S:rays(c,t,960,560,'#ffe27a'),lambda c,t,S:catch(c,t)])
def catch(c,t):
    k=1+.14*math.exp(-t*7)*math.cos(t*26); c.save(); c.translate(960,380); c.scale(9.5*k,9.5*k); hand(c,'fist',S1,1,None,t,glove=True); c.restore(); c.save(); c.translate(945,470); c.rotate(-18); c.scale(5.6*k,5.6*k); p_bulb(c,t,0,False); c.restore()
    if t<.14: burst(c,950,470,430,'#ffffff')
s('k13','catches','street.lamp',[C('cap',2.8,14.6,2.95,ex=[(0,'shock'),(.5,'tearsmile')],yaw=.1,L='holdup',lp='bulb',R='rest',shadow=0,glove=True,look=(-.5,-.4))],fr=('cap','ms'),mv='in',draw=[sparkle(700,300,1.4,.2)])
s('k13','end+.2','street.wide',[Crowd(grid(-3.6,3.6,-4,14,8,9,.25,7),ex=('grin','laugh','wow'),seed=30,act='hop',L=('up','cheer'),R=('cheer','up'),yaw=0)],mv='shake',draw=[confetti(60)])
s('k14',-.05,'street.lamp',[C('cap',2.6,14.6,2.95,ex='tearsmile',yaw=.5,L='rest',R=(44,14,'fist',180),rp='bulb',shadow=0,look=(.5,-.2)),C('bug',3.55,14.6,2.98,ex='awe',yaw=-.5,L='rest',R='rest',shadow=0,look=(-.5,.2))],fr=(['cap','bug'],'ms'),mv='in',draw=[ff])
s('k15',-.05,'street.lamp',[C('cap',2.75,14.62,2.85,ex='tearsmile',yaw=.1,L='up',R='up',shadow=0,glove=True),C('bug',2.75,14.6,3.72,ex='determined',yaw=.3,look=(.5,-.6),L='rest',R='hold',rp='bulb',shadow=0)],mv='in',fr=(.40,.62,1.0),draw=[ff])
s('k15','jump','street.lamp',[C('bug',2.75,14.6,3.02,ex='tender',yaw=.4,look=(.6,-.8),L='rest',R=(42,-50,'fist',175),rp='bulb',shadow=0)],fr=('bug','ms',None,.08),mv='in',draw=[ff])
s('k16',-.05,'street.lamp',[C('cap',2.75,14.6,2.4,ex='cry',yaw=.1,L='up',R='up',shadow=0,tears=1,look=(0,-1))],fr=('cap','cu'),mv='in',draw=[ff])
s('k17',-.05,'street.lamp',[C('bug',2.75,14.6,3.02,ex='tearsmile',yaw=.1,look=(0,.8),L='rest',R=(42,-50,'fist',175),rp=None,shadow=0,tears=1)],fr=('bug','cu'),mv='in',draw=[ff])
def lampbulb(on=False,screw=True,z0=0):
    def f(c,t,S):
        x,y,sc,_=S.P(3.33,14.66,5.0); c.save(); c.translate(x,y+ (0 if not screw else 0)); c.scale(sc/160,sc/160); c.rotate(180); p_bulb(c,t,0,on); c.restore()
    return f
s('k18',-.1,'street.lamp',[(3.33,14.7,5.0,lambda c,x,y,sc,t,S:screwin(c,x,y,sc,t))],fr=(.47,.47,1.5),mv='push',amt=.7,draw=[ff])
s('k18','end+.35','street.lamp',[(3.33,14.7,5.0,lambda c,x,y,sc,t,S:screwin(c,x,y,sc,0,(math.sin(t*37)*math.sin(t*23)>.1)))],mv='in',draw=[halo(3.4,14.9,5.0,1.7,'#ffe6a0',.8,t0=.1,flick=1.3)])
s('k18','end+1.75','street_night.lamp',[],mv='out',tr='xs',draw=[halo(3.4,14.9,5.05,3.0,'#ffdf9a',.7)])
