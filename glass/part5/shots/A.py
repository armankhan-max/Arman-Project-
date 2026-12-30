import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
def plant(s,y,c_,t,d=.12):
    c_.touch(t,'R',lambda tt:y.bone('neck',tt,(-9,-5,13)),d,'flat',wrist=0); c_.touch(t,'L',lambda tt:y.bone('neck',tt,(6,-5,13)),d,'flat',wrist=0)
def crowdlk(s,Y=1.45,emo='curious'):
    for i,(X,sd) in enumerate(((5.7,5),(12.6,8),(13.4,13))): k=s.actor('viewer',(X,Y,0),cast=crowd_look(sd),yaw=(9.6-X)*18,emo=emo,look=(.4 if X<9 else -.4,0),speaker=f'C{i}',pose=('pockets','rest','clasp')[i]); idle(k,i,s.dur)
@shot('A01','a01-0.0')
def _(s):   # the way it always went: backwards, into the bin
    s.plate('oak_midc'); s.cx0=0; W0=s.T; D=s.dur; g=.42; f=W0('a01:trash')-.02; f1=max(f,1.75); BX,BY=1.35,1.15; at3(s,BX,BY,0,lambda c,t:binb(c),'back')
    c_=s.actor('chloe',(-1.05,1.0,0),yaw=62,emo='smug',look='tum'); y=ty(s,(-.35,1.1,0),yaw=-30,emo='worried',look='tum'); n=s.actor('sienna',(-2.0,1.15,0),yaw=50,emo='grin',look='tum',pose='crossed',mopen=0,teeth=0); r=bree(s,(-2.6,1.0,0),yaw=50,emo='smug',look='tum',pose='hips')
    c_.do(g-.25,dur=.2,lean=-6,R=(14,2,8,'open',0),L=(14,2,8,'open',0)); plant(s,y,c_,g-.08,.10); c_.do(g,dur=.10,ease='out',lean=20,emo='angry'); c_.touch(g+.22,'R',None,.25); c_.touch(g+.22,'L',None,.25); c_.do(g+.3,dur=.35,lean=0,pose='hips',emo='smug')
    y.do(g,dur=.08,emo='shock',lean=-16,pose='up'); y.do(g+.02,dur=f1-g,ease='lin',at=(BX-.02,BY,0)); y.do(g+.02,dur=(f1-g)*.5,ease='out',lift=.72); y.do(g+.02+(f1-g)*.5,dur=(f1-g)*.5,ease='in',lift=.10); y.do(g+.05,dur=f1-g-.1,rot=26,fRf=46,fLf=38,fRu=30,fLu=22,fRp=30,fLp=20)
    y.do(f1,dur=.10,ease='out',lift=.06,crouch=.30,rot=8,fRf=62,fLf=52,fRu=74,fLu=66,fRp=60,fLp=52,emo='hurt'); y.do(f1+.18,dur=.3,ease='back',rot=-3,R=(30,-14,14,'open',0),L=(30,-14,14,'open',0)); y.do(f1+.55,dur=.25,emo='dry'); y.wob(f1,D,'hroll',7*1,2.2); n.laugh(f1+.1,D+1); r.laugh(f1+.15,D+1); c_.laugh(f1+.2,D+1)
    at3(s,BX,BY,0,lambda c,t:(c.rotate(7*math.sin((t-f1)*13)*math.exp(-3.6*(t-f1)) if t>f1 else 0),binf(c)),'mid'); s.prop(lambda c,t:dust(c,*pk(s,BX,BY,.6)[:2],t-f1,60,10,'fff3dc') if t>f1 else None,'mid'); [fallp(s,lambda c,t,i=i:paper(c,t,i*1.7,.8),(BX-.1+.1*i,BY,.7),(-.8+.42*i,-.5,2.6+.3*(i%2)),f1,g=5.,spin=150-80*i) for i in range(5)]
    s.prop(lambda c,t:PR.burst(c,*pk(s,BX,BY,.75)[:2],t-f1,r=260,n=14,col='ffe27a'),'mid'); speed(s,.60,.5,g+.05,f1,a=.45); s.grade(sat=.82,sepia=.18); dream(s,.5); s.sfx(0,'timewarp',-10); s.sfx(g,'thump',2); s.sfx(g+.05,'whoosh_fast',0); s.sfx(f1,'clang',2); s.sfx(f1,'crinkle4',0); s.sfx(f1+.25,'crowd_laugh',-14); s.shake(f1,12,.35); ap(s,0,-.4,1.1,.98,1.35); ap(s,g,.35,1.1,1.05,1.24,dur=f1-g); ap(s,f1,.7,1.1,.92,1.45,dur=.5)
@shot('A02','a02-0.10')
def _(s):   # today
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; y=ty(s,(9.90,1.30,0),yaw=-12,emo='dry',look=(-.45,-.05)); c_=s.actor('chloe',(9.24,1.06,0),yaw=58,emo='angry',look='tum',order=2,lean=20); c_.do(-1,dur=.01,mopen=0,teeth=0); plant(s,y,c_,-1,.01); n=s.actor('sienna',(10.95,1.1,0),yaw=-50,emo='shock',look='tum',mopen=0); r=bree(s,(11.5,.85,0),yaw=-50,emo='shock',look='tum',pose='hidemouth',mopen=0); c_.wob(0,D,'sway',.9,11); c_.wob(0,D,'lean',1.6,2.2); slip(s,c_,0,D-.1); sweatp(s,c_,.3,D,3,.22); y.blinks[:]=[]
    s.prop(lambda c,t:dust(c,*pk(s,9.10,.95,.02)[:2],t%.5,40,7,'ffffff'),'mid'); s.sfx(0,'whoosh_soft',-4); [s.sfx(.25+.42*i,'shoe_squeak',-6) for i in range(5)]; q=W0('a02:you')-.25; ap(s,0,9.55,1.1,1.1,1.45); ap(s,.03,9.62,1.1,1.15,1.70,dur=q); s.sfx(.1,'heartbeat',2)
@shot('A02b','a02:you-0.20')
def _(s):   # not one blink
    s.plate('oak_lkm',blur=6,fg=False); W0=s.T; D=s.dur; y=s.actor('tum',px=(1050,1640),ppm=930,yaw=-3,emo='dry',gl=1,pack=1,look=(-.35,-.12)); y.blinks[:]=[]; q=W0('a02:blink')-.1; y.do(q-.35,dur=.35,look=(0,0)); c_=s.actor('chloe',px=(270,1830),ppm=940,yaw=60,emo='determined',look=(.8,.2),order=3,lean=26); plant(s,y,c_,-1,.01); c_.wob(0,D,'sway',.9,11); s.sfx(.3,'heartbeat',5); s.sfx(1.15,'heartbeat',5); s.sfx(2.0,'heartbeat',5); s.sfx(q+.1,'dong_low',-2); hush(s,.2,.35); s.cam(0,.51,.42,1.12); s.cam(.02,.53,.40,1.62,dur=D-.1)
@shot('A03','a02.end+0.35')
def _(s):   # move
    s.plate('oak_lkm',blur=5,fg=False); W0=s.T; D=s.dur; a=W0('a03'); y=s.actor('tum',px=(1060,1600),ppm=880,yaw=-8,emo='dry',gl=1,pack=1,look=(-.4,.12)); y.do(a+.62,dur=.3,hroll=6,look=(-.1,.2),emo='bored'); c_=s.actor('chloe',px=(300,1790),ppm=900,yaw=60,emo='shock',look=(.8,.1),order=3,lean=22,mopen=0); plant(s,y,c_,-1,.01); c_.wob(0,D,'sway',.7,9); q=W0('a03:late')-.1; y.touch(q,'L',lambda t:y.bone('shL',t,(3,-6,14)),.3,'grip'); s.sfx(q,'sigh_cloth',-6); s.cam(0,.51,.43,1.14); s.cam(.02,.52,.43,1.30,dur=D)
@shot('A04','a04-0.14')
def _(s):   # harder, all of her
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; g=W0('a04:shoves')+.10; b=W0('a04:harder')-.05; h=W0('a04:body')+.05; y=ty(s,(9.90,1.30,0),yaw=-22,emo='dry',look=(-.5,.1)); c_=s.actor('chloe',(9.0,1.02,0),yaw=58,emo='angry',look='tum',order=2,R=(12,6,10,'open',0),L=(12,6,10,'open',0)); n=s.actor('sienna',(10.95,1.1,0),yaw=-50,emo='worried',look='tum',pose='clasp'); r=bree(s,(11.5,.85,0),yaw=-50,emo='shock',look='tum',pose='hidemouth',mopen=0)
    c_.do(g-.16,dur=.16,at=(9.24,1.06,0)); plant(s,y,c_,g-.10,.10); c_.do(g,dur=.1,ease='out',lean=18); c_.touch(b-.25,'R',None,.2); c_.touch(b-.25,'L',None,.2); c_.do(b-.25,dur=.4,at=(8.55,.95,0),lean=-10,R=(16,8,2,'open',0),L=(16,8,2,'open',0),emo='determined'); c_.do(b+.25,dur=.3,crouch=.14); 
    c_.do(h-.30,dur=.28,ease='in',at=(9.02,1.02,0),lean=12,crouch=.06); plant(s,y,c_,h-.11,.11); c_.do(h,dur=.10,ease='out',lean=25,hpitch=16,emo='closed',teeth=1,mopen=0); c_.wob(h,D,'sway',1.1,12); y.wob(h,h+.25,'bob',.5,14); y.do(h+.25,dur=.3,hyaw=12,look=(.5,.7),emo='bored')
    s.prop(lambda c,t:[c.drawCircle(*bpx(y,'neck',(0,-4,14))(h)[:2],60+900*((t-h-i*.08)),stroke('ffffff',14*(1-(t-h-i*.08)/.5),.7*(1-(t-h-i*.08)/.5))) for i in range(3) if 0<t-h-i*.08<.5],'mid'); s.prop(lambda c,t:PR.burst(c,*bpx(y,'neck',(0,-4,14))(g)[:2],t-g,r=170,n=12,col='ffffff'),'mid'); s.sfx(g-.08,'whoosh_soft',0); s.sfx(g,'thump',2); s.sfx(b+.1,'shoe_squeak',-6); s.sfx(h-.12,'whoosh_fast',2); s.sfx(h,'thump',7); s.sfx(h+.02,'doorrattle',2); s.shake(h,14,.35); speed(s,.52,.5,h-.28,h+.05,a=.5); ap(s,0,9.55,1.1,1.15,1.75); ap(s,b-.2,9.35,1.1,1.05,1.42,dur=.4); ap(s,h,9.52,1.1,1.15,1.85,dur=.14,ease='out')
@shot('A05','a05-0.14')
def _(s):   # she bounces off; the bag strap goes past
    s.plate('oak_lk'); s.cx0=9.6; W0=s.T; D=s.dur; b=W0('a05:stumbles')-.1; e=W0('a05:heels')+.05; w=W0('a05:you')-.35; crowdlk(s)
    y=ty(s,(9.90,1.30,0),yaw=-22,emo='dry',look=(-.5,.1)); c_=s.actor('chloe',(9.24,1.06,0),yaw=58,emo='shock',look='tum',order=2,lean=28,mopen=0); plant(s,y,c_,-1,.01); c_.touch(b,'R',None,.15); c_.touch(b,'L',None,.15); c_.do(b,dur=.12,lean=-12,R=(34,6,6,'open',0),L=(34,0,10,'open',0)); 
    for i in range(4): u0=b+i*(e-b)/4; c_.do(u0,dur=(e-b)/4,ease='out',at=(9.24-.38*(i+1),1.06+.09*(i+1),0),lean=(-16,-6,-18,-10)[i],side=(8,-9,9,-4)[i]); c_.do(u0,dur=.12,**{('fRu' if i%2 else 'fLu'):16,('fRf' if i%2 else 'fLf'):-14}); c_.do(u0+.14,dur=.10,**{('fRu' if i%2 else 'fLu'):0,('fRf' if i%2 else 'fLf'):0}); s.sfx(u0+.12,'thump',-8); s.sfx(u0+.06,'shoe_squeak',-6)
    c_.wob(b,e+.6,'twist',12,2.6); c_.do(e,dur=.3,lean=6,side=0,pose='mid',emo='shock',mopen=0); y.do(w-.3,dur=.25,yaw=-70,hyaw=26,emo='bored',look=(-.3,.0)); y.walk(w,D+1.0,(6.9,.95,0)); y.do(w+.2,dur=.1,hyaw=28); s.sfx(w+.1,'footsteps_walk',-2); ap(s,0,9.45,1.2,1.05,1.95); ap(s,b,8.85,1.4,.98,1.72,dur=.8); ap(s,w,8.7,1.4,.98,1.72,dur=.3); ap(s,w+.4,7.9,1.4,.98,1.85,dur=D-w-.4,ease='lin')
DX=(9.62,1.60,1.30)
@shot('A06','a06-0.14')
def _(s):   # a hand looking for something solid
    s.plate('oak_lkm'); s.cx0=9.8; W0=s.T; D=s.dur; r=W0('a06:reaches')-.05; h=W0('a06:against')+.05; f=W0('a06:she#2')-.05; at3(s,*DX,lambda c,t:dent5(c,1.0),'back'); c_=s.actor('chloe',(8.62,1.12,0),yaw=30,emo='hurt',look=(.3,0),lean=5); c_.wob(0,h,'sway',2.,1.5); c_.do(0,dur=.4,hroll=5); c_.do(r,dur=h-r,at=(9.06,1.18,0),yaw=48); c_.touch(r+.1,'L',lambda t:(DX[0]-.02,DX[1],DX[2]-.03),h-r-.1,'flat'); c_.do(h,dur=.2,lean=10,emo='tired'); c_.do(h+.55,dur=.25,emo='curious',look=(.6,.1)); c_.do(f,dur=.10,emo='shock',look=(.75,.1),mopen=0,lean=3); c_.do(f+.05,dur=.15,hyaw=16)
    n=s.actor('sienna',(10.9,1.05,0),yaw=-50,emo='worried',look='chloe',pose='clasp'); s.sfx(h,'thump',-6); s.sfx(h+.02,'metalcreak',-10); s.sfx(f,'record_scratch',-14); s.sfx(f+.05,'heartbeat',4); s.sfx(f+.02,'dong_low',2); ap(s,0,8.95,1.2,1.12,1.42); ap(s,h,9.25,1.2,1.24,1.85,dur=.8); ap(s,f,9.24,1.2,1.32,2.45,dur=.22,ease='out')
@shot('A07','a06.end+0.02')
def _(s):   # five of them
    steel(s); W0=s.T; D=s.dur; o=W0('a07:pressed')+.10; k0=W0('a07:five')-.05
    def f(c,t):
        c.save(); c.translate(1120,640); c.scale(30,30); dent5(c); c.restore()
        for i,(x,y) in enumerate(((-7.6,-1),(-3.2,-5.4),(1.2,-6.2),(5.4,-4.6),(9.4,3.4))):
            u=(t-k0-i*.16)
            if 0<u<.45: c.drawCircle(1120+30*x,640+30*y,62+70*u/.45,stroke('ffe27a',12*(1-u/.45),1-u/.45))
    s.prop(f,'back')
    def hd(c,t):
        u=smooth((t-o)/.9); j=5*math.sin(t*38)*(1-.4*u); x=lerp(1000,1330,u)+j; y=lerp(980,1130,u)+4*math.sin(t*31); bighand(c,CL,x,y,25,lerp(-92,-74,u),shapemix('flat','open',u),side='L',sleeve='ffffff',cuff='d92b4b')
    s.prop(hd,'screen'); [s.sfx(k0+i*.16,'clink',-8+i) for i in range(5)]; s.sfx(o+.1,'metalcreak',-6); s.sfx(W0('a07:finger')-.05,'sad_hit',0); s.cam(0,.5,.5,1.06); s.cam(o,.51,.47,1.12,dur=2.0); s.cam(k0,.52,.45,1.42,dur=1.6)
