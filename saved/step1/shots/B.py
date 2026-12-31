import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
@shot('B01','b01-0.12')
def _(s):   # to the kitchen, one bill at a time
    s.plate('house_wide'); W0=s.T; D=s.dur; y=you(s,(-2.7,.75,0),yaw=78,emo='worried',look=(.5,-.3),order=5); y.walk(-.25,D+.15,(1.25,.75,0),swing=.6); n=7; per=(D-.12)/n
    feewalk(s,y,.10,n,per,d=.36,w=24,hop=16,off=(-11,-2,12)); [s.sfx(.10+i*per,'beep',-6) for i in range(n)]; s.sfx(0,'footsteps_walk',-5)
    cm(s,0,-2.0,.75,.80,1.55); cm(s,.02,.35,.75,.90,1.55,dur=D,ease='lin')
@shot('B01b','b01:water-0.05')
def _(s):   # twelve dollars, in one gulp
    s.plate('house_mid'); W0=s.T; D=s.dur; k=W0('b01:Twelve')-.08; lv=lambda T:1-.45*clamp((T-s.t0-.15)/(k-.15))
    y=you(s,(1.20,.72,0),yaw=8,emo='closed',order=5); y.do(-1,dur=.01,R=(-9,19,27,'grip',0),hpitch=-9); y.hold(-1,'R',glasswater(lv)); y.do(k,dur=.10,emo='shock',look=(0,-.6)); y.do(k+.02,dur=.2,R=(2,-6,30,'grip',0),hpitch=4); y.do(k+1.05,dur=.2,emo='dry',look='cam')
    for i in range(12): fee(s,y,k+.10+i*.085,snd=-6 if i%3 else -2,d=.52,w=19,layer='front',off=(-36 if i%2 else 34,14,16),hop=95,flash=0,src='pel')
    s.sfx(.05,'gulp',4); s.sfx(k,'record_scratch',-7); s.sfx(k+.05,'bills_flutter',4); s.shake(k,8,.2); cm(s,0,1.36,.72,1.16,1.30); cm(s,k,1.36,.72,1.16,1.46,dur=.16,ease='out')
@shot('B02','b02-0.12')
def _(s):   # back for the charger
    s.plate('bedroom_wide'); morning(s); W0=s.T; D=s.dur; g=W0('b02:charger')-.05; y=you(s,(-1.75,1.5,0),yaw=78,emo='worried',look=(.6,.1),order=5); y.walk(-.2,g-.32,(.42,1.62,0),swing=.5,turn=60); n=5; per=(g-.4)/n; feewalk(s,y,.12,n,per,d=.36,w=22,hop=16,off=(-11,-2,12)); [s.sfx(.12+i*per,'beep',-6) for i in range(n)]
    y.touch(g-.35,'R',(.80,1.75,.80),.30,'pinch'); y.hold(g,'R',charger); y.touch(g+.04,'R',None,.25); y.do(g+.02,dur=.28,R=(20,14,26,'pinch',0),emo='warm',look=(.4,.4),yaw=30); s.sfx(g,'pop',2); at3(s,.80,1.75,.80,lambda c,t:(c.rotate(80),charger(c)),'back',None,g)
    cm(s,0,-1.2,1.5,.85,1.45); cm(s,.02,.45,1.6,.88,1.62,dur=g,ease='smooth')
@shot('B02b','b02:Another-0.14')
def _(s):   # another ten
    a=cu(s,'bedroom_wide','tum',x=1150,y=1900,ppm=940,blur=8,z0=1.2,z1=1.32,cy=.52,yaw=12,emo='warm',look=(-.5,.1),gl=1); morning(s); W0=s.T; k=W0('b02:ten')+.02; a.do(-1,dur=.01,R=(27,6,30,'pinch',0),L=(20,0,30,'pinch',0)); a.hold(-1,'R',charger); a.do(.05,dur=.12,look=(.6,.0)); a.do(k-.02,dur=.10,emo='shock',look=(.4,-.8)); a.do(k,dur=.12,L=(18,4,30,'open',0))
    def b(c,t):
        x0,y0,p=bpx(a,'wrL',(0,12,14))(min(t,k)); u=clamp((t-k)/.30); c.translate(x0+120*u,y0-60*math.sin(u*3.1)*1.4+1100*u*u); c.rotate(-8+260*u); PR.bill(c,10,270,bend=.2*math.sin(t*9),ink=9)
    s.prop(b,'mid'); s.sfx(k,'whoosh_fast',1); s.sfx(k,'crinkle2',2); s.sfx(k+.26,'beep_low',1)
@shot('B03','b03-0.10')
def _(s):   # the lights go out one by one
    s.plate('court_wide',blur=14); W0=s.T; D=s.dur; b=W0('b03:balance'); h=W0('b03:hits'); z=W0('b03:zero')+.06
    lv=lambda t:lerp(.62,.0,1-(1-clamp((t-.05)/(z-.05)))**.8); 
    def f(c,t): c.translate(960+(6*math.sin(t*60) if t>z else 0),545); counter(c,lv(t) if t<z else 0,t,0,1.12+.10*t,blink=t>z)
    s.prop(f,'screen'); [s.sfx(.05+i*(z-.1)/14,'beep',-7+i*.35) for i in range(14)]; s.sfx(z,'beep_low',6); s.sfx(z+.2,'beep_low',5); s.sfx(z,'sad_hit',-4); s.sfx(.4,'heartbeat',4); s.shake(z,16,.4); s.prop(lambda c,t:c.drawRect(SCREEN,fill('ff2040',.20*(int(t*6)%2)) if t>z else fill('ffffff',0)),'screen')
@shot('B04','b04-0.12')
def _(s):   # magnets
    W0=s.T; D=s.dur; k=W0('b04:snaps')+.03; y=feetcu(s,'court_wide',x=1150,y=1080,ppm=1650,blur=9,yaw=58,bndl=0,order=5); y.do(-1,dur=.01,fRu=12,fRf=16,fRp=14,fLf=-13,fLp=-6); y.wob(0,k,'fRu',1.3,9); y.wob(0,k,'fLf',.8,11)
    def mag(c,t):
        if t<k:
            for i in range(5):
                u=(t*2.2+i*.2)%1; x=1000+70*i+30*math.sin(i*2.); c.drawPath(spline([(x-16,1100),(x+18*math.sin(t*30+i),1100-90*u-20),(x+10,1100-190*u)],False),stroke('9fe8ff',9*(1-u)+2,.9*(1-u)*smooth((t-.15)/.2)))
        PR.burst(c,1190,1085,t-k,r=620,n=16,col='9fe8ff'); [dust(c,1190+dx,1090,t-k,150,9,'f4f1fb',i) for i,dx in enumerate((-260,0,260))]; chips(c,1190,1080,t-k,3.2,16,('d8d2c4','b8b2a8','ffffff'),4)
    s.prop(mag,'mid'); y.do(k-.09,dur=.09,ease='in',fRu=0,fRp=0,fLp=0); y.do(k,dur=.04,squash=.10); y.do(k+.05,dur=.22,ease='back',squash=0); y.do(k-.02,dur=.05,bndf=1); y.wob(k+.35,D,'bndf',.45,3); y.do(k+.3,dur=.2,bndf=.4)
    s.prop(lambda c,t:(c.translate(1190,1100),c.scale(9,2.6),crackd(c,smooth((t-k)/.12),7,60,9,.7)) if t>k else None,'back')
    s.sfx(0,'beep_low',2); s.sfx(.25,'metalcreak',-3); s.sfx(k,'clang',7); s.sfx(k,'thump',10); s.sfx(k+.02,'metalsnap',6); s.shake(k,44,.6); flash(s,k,.7,.09); s.cam(0,.50,.62,1.45); s.cam(k,.505,.66,1.30,dur=.10,ease='out'); s.cam(k+.12,.505,.68,1.60,dur=D-k,ease='smooth')
@shot('B04b','b04:straight-0.10')
def _(s):   # the rest of her keeps going
    s.plate('court_wide'); W0=s.T; D=s.dur; y=you(s,(0,-.6,0),yaw=78,emo='shock',look=(.6,.2),order=5,bndl=0,pack=1); y.do(-1,dur=.01,fRf=13,fLf=-12,L=(14,30,18,'open',0),R=(16,26,22,'open',0),wind=-2)
    y.do(0,dur=.22,ease='out',rot=38,lean=16); y.do(.26,dur=.30,rot=-30,lean=-14,wind=2); y.do(.60,dur=.26,rot=20,lean=8); y.do(.90,dur=.22,rot=-8,lean=-4); y.do(1.14,dur=.2,rot=0,lean=0,emo='dry',look='down')
    for i in range(5): y.do(.02+.17*i,dur=.16,ease='lin',R=((10,32,10) if i%2 else (18,-6,26))+('open',0),L=((16,-4,28) if i%2 else (12,34,8))+('open',0))
    y.do(1.10,dur=.2,pose='rest'); s.sfx(0,'whoosh_fast',2); s.sfx(.05,'boing',5); s.sfx(.62,'boing',1); s.sfx(0,'thump',3); s.shake(0,16,.3); s.cx0=0; leaves(s,6,5); y.do(0,dur=.05,bndf=.6); y.wob(0,D,'bndf',.4,3); crackg(s,0,-.62,-1,7,40); speedl(s,0,.3,-.6,(.3,1.6),1.2,X0=-3.5,X1=0)
    cm(s,0,.1,-.6,.80,1.72); cm(s,.02,0,-.6,.84,1.95,dur=D,ease='lin')
@shot('B05','b05-0.12')
def _(s):   # not one inch
    s.plate('court_mid'); W0=s.T; D=s.dur; m=W0('b05:move')-.05; y=you(s,(-.6,-.35,0),yaw=30,emo='determined',look='down',order=5,bndl=0,pack=1,lean=24,crouch=.18); y.do(-1,dur=.01,fRf=5,fLf=-4,bndf=.3)
    y.touch(-1,'R',lambda t:y.bone('knR',t,(-4,3,7)),.01,'grip'); y.touch(-1,'L',lambda t:y.bone('knR',t,(5,2,7)),.01,'grip'); strain(y,0,D,2.2); y.wob(0,D,'crouch',.05,2.6); y.do(m,dur=.12,crouch=.05,lean=14,emo='yell',teeth=1); y.mcap=.7; y.do(m+.5,dur=.3,crouch=.26,lean=28,emo='tired'); sweatp(s,y,.05,D,3)
    L_=m+.42
    def pg(c,t):
        x,yy,p=bpx(y,'head',(0,25,0))(t); u=clamp(t/L_); xx=lerp(x+900,x,u); y_=lerp(yy-420,yy,u*u*(3-2*u)); c.translate(xx,y_); pigeon(c,t,p/100*1.25,1-smooth((t-L_+.05)/.15),-1)
    s.prop(pg,'mid'); s.sfx(.2,'wings',0); s.sfx(L_+.05,'coo',3); s.sfx(0,'metalsqueeze',0); y.do(L_+.1,dur=.15,look='up',emo='dry'); s.cx0=-1; leaves(s,5,8); cm(s,0,-.6,-.35,.86,1.36); cm(s,.02,-.6,-.35,.98,1.48,dur=D,ease='lin')
@shot('B05b','b05:until-0.10')
def _(s):   # somebody has to pay
    s.plate('court_wide'); W0=s.T; D=s.dur; k=W0('b05:someone')+.02; y=you(s,(-.2,-.5,0),yaw=40,emo='sad',look=(.8,0),order=5,bndl=0,pack=1); y.do(-1,dur=.01,bndf=.3); y.do(.05,dur=.25,pose='clasp'); 
    a=s.actor('p0',(-3.6,.6,0),cast=crowd_look(34),yaw=78,emo='neutral',speaker='NOBODY',order=1); a.walk(-.3,D+.6,(1.0,.6,0)); 
    n=s.actor('noah',(3.0,-.35,0),yaw=-78,emo='warm',look='tum',speaker='NOAH',order=4); n.walk(-.3,k+.12,(.75,-.35,0),turn=-62); n.do(k+.10,dur=.25,R=(8,-4,32,'pinch',0)); n.hold(k+.10,'R',PR.held_bill(20,17)); s.sfx(k+.10,'crinkle1',3); y.do(k+.1,dur=.15,emo='wow'); cm(s,0,.1,-.5,.80,1.70); cm(s,.02,.25,-.5,.86,1.95,dur=D,ease='lin')
@shot('B05c','b05:feeds-0.06')
def _(s):   # the slot
    W0=s.T; D=s.dur; k=W0('b05:into')+.02; e=W0('b05:counter')+.10; y=feetcu(s,'court_wide',x=1000,y=1240,ppm=3300,blur=12,yaw=30,bndl=0,order=5); y.do(-1,dur=.01,bndf=.25); BX=bpx(y,'anR',(9,4,6))
    def hd(c,t):
        x,yy,p=BX(t); u=smooth(t/(k-.05)); v=smooth((t-k)/.42); w=smooth((t-k-.5)/.35); hx=x+lerp(720,250,u)-150*v+520*w; hy=yy-lerp(180,10,u)-60*w; c.save(); c.clipRect(sk.Rect.MakeLTRB(x-6,-200,3000,2000)); 
        if t<k+.44: c.save(); c.translate(hx-190,hy+6); c.rotate(-2); PR.bill(c,20,330,bend=.08*math.sin(t*8),ink=9); c.restore()
        c.restore(); bighand(c,s.getlight(t),hx+60,hy+20,15,184,'pinch','R',sleeve='58b06a',who='noah')
    s.prop(hd,'mid'); y.do(k+.45,dur=.25,bndl=.42); flashb(y,k+.5,.5); y.do(e+.15,dur=.3,bndf=.0); s.sfx(k,'crinkle3',5); s.sfx(k+.05,'slide',-4); s.sfx(k+.46,'coin_ding',5); s.sfx(k+.5,'beep',4); s.sfx(e,'metalsnap',4); s.sfx(e+.05,'pop',0); rings(s,y,k+.5,R=.5); y.do(e,dur=.12,fRu=3,fRp=-8); y.do(e+.2,dur=.12,fRu=0,fRp=0)
    s.cam(0,.52,.80,1.15); s.cam(.02,.50,.80,1.42,dur=D,ease='smooth')
@shot('B06','b06-0.10')
def _(s):   # an empty wallet with a tenant
    s.plate('corner_wide',blur=8); W0=s.T; D=s.dur; k=W0('b06:pain')-.45; a=W0('b06:account'); y=you(s,px=(1130,2010),ppm=1010,yaw=6,emo='worried',look=(0,-.8)); y.do(-1,dur=.01,R=(-2,-9,34,'grip',0),L=(-2,-9,34,'grip',0))
    op=lambda t:.18+.82*back(clamp((t-.25)/.3)); wb=lambda t:(lambda b:(b[0],b[1]+15,b[2]))(bpx(y,'chest',(0,-12,36))(t))
    s.prop(lambda c,t:(lambda q:(c.translate(q[0],q[1]-30),c.scale(q[2]/100*1.75*op(t),q[2]/100*1.75),emptywallet(c)))(wb(t)),'mid')
    def mt(c,t):
        if t<k: return
        x0,y0,p=wb(k); hx,hy,_=bpx(y,'head',(4,13,24))(t); u=clamp((t-k)/(a-k-.05)); th=u*9; r=300*math.sin(math.pi*u); x=lerp(x0,hx,smooth(u))+r*math.sin(th); yy=lerp(y0-60,hy-10,smooth(u))-r*.75*(1-math.cos(th))*.7; c.translate(x,yy); c.rotate(18*math.sin(t*7)); moth(c,t if u<1 else t*.12,p/100*1.0)
    s.prop(mt,'mid'); s.sfx(.28,'seat_creak',0); s.sfx(k,'wings',-3); s.sfx(a,'pop',0); [y.do(k+.12+i*.2,dur=.2,look=v) for i,v in enumerate(((.3,.2),(.6,.7),(-.5,.8),(-.5,.1),(.2,.3)))]; y.do(a,dur=.12,emo='dry',look=(0,-.15)); y.do(k,dur=.2,emo='curious'); s.cam(0,.49,.52,1.18); s.cam(.02,.49,.52,1.32,dur=D,ease='lin')
@shot('B07','b07-0.12')
def _(s):   # ankles, ankles, ankles
    s.plate('court_wide'); W0=s.T; D=s.dur; 
    for i,(x,yy,di,sd) in enumerate(((-2.6,-1.6,1,34),(-1.5,-1.2,1,52),(1.9,-1.4,-1,21),(2.9,-1.7,-1,63),(.9,-1.0,-1,14),(-3.6,-1.1,1,45))): a=s.actor(f'k{i}',(x,yy,0),cast=crowd_look(sd),yaw=78*di,speaker='NOBODY',order=int(-yy*10)); a.walk(-.4,D+.4,(x+di*2.1,yy,0))
    s.sfx(0,'footsteps_run',0); s.sfx(0,'footsteps_walk',0); s.cx0=0; leaves(s,4,3); cm(s,0,-.5,-1.4,.30,3.2); cm(s,.02,.45,-1.4,.30,3.2,dur=D,ease='lin')
@shot('B07b','b07:NOBODY-0.12')
def _(s):   # a whole chorus line of bare ankles, and one band
    s.plate('stair_mid'); W0=s.T; D=s.dur; k=W0('b07:nobody')-.02; o=W0('b07:one')-.03; e=W0('b07:else')
    for i,(x,sd) in enumerate(((-1.75,34),(-1.05,52),(1.05,21),(1.75,63))):
        a=s.actor(f'n{i}',(x,.85,0),cast=crowd_look(sd),yaw=-14+7*i,emo='grin',look='cam',speaker='NOBODY',order=2,roll=1,pose='hips'); a.do(k+.03*i,dur=.18,ease='back',fRu=30,fRf=22,fRp=34,side=-5,emo='happy'); a.wob(k+.2,o-.1,'fRf',2.5,2.4,i); a.do(o-.12+.03*i,dur=.18,fRu=0,fRf=0,fRp=0,side=0); a.do(o+.12,dur=.15,look=(.5 if i<2 else -.5,-.5),emo='curious')
    y=you(s,(0,.62,0),yaw=8,emo='worried',look=(.6,-.6),order=5,bndl=.3); y.do(k+.15,dur=.2,look=(-.6,-.6)); y.do(e,dur=.2,look=(.7,-.6)); beep(s,y,o,5,low=1,R=1.4); y.do(o+.05,dur=.12,emo='dry',look='cam')
    s.sfx(k,'whoosh_fast',1); s.sfx(k+.16,'pop',2); s.sfx(o-.02,'thump',0); s.shake(o,7,.2); cm(s,0,0,.8,.80,1.18); cm(s,.02,0,.8,.78,1.26,dur=o,ease='lin'); cm(s,o,0,.7,.72,1.75,dur=.25,ease='out')
