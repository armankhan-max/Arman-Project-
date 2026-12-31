import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
@shot('D01','d01-0.10')
def _(s):   # the secret weapon: wool
    W0=s.T; D=s.dur; w=W0('d01:wool'); y=feetcu(s,'house_sock',x=1160,y=1110,ppm=1700,blur=8,yaw=36,sock=1,bndl=.7); y.do(-1,dur=.01,fRu=16,fRf=10,fRp=-20); y.wob(.1,w-.1,'fRp',12,2.4); y.do(w-.05,dur=.14,ease='grav',fRu=0,fRp=0); y.do(w+.09,dur=.05,squash=.02); y.do(w+.15,dur=.15,squash=0); y.do(w+.35,dur=.2,fRp=16); y.do(w+.6,dur=.14,fRp=0); y.do(w+.35,dur=.2,fLp=16); y.do(w+.6,dur=.14,fLp=0)
    def hd(c,t): x,yy,p=bpx(y,'anR',(0,6,8))(t); u=smooth(t/.28); v=smooth((t-w+.15)/.25); bighand(c,s.getlight(t),x+250+260*v+500*(1-u),yy-120-330*v-420*(1-u),13,150,'pinch','R')
    s.prop(hd,'mid'); s.sfx(.05,'sigh_cloth',4); s.sfx(w+.08,'pop',2); s.sfx(w+.1,'thump',-6); s.cam(0,.51,.72,1.45); s.cam(.02,.50,.74,1.72,dur=D,ease='lin')
@shot('D01b','d01:slide-0.16')
def _(s):   # whee, and not one beep
    s.plate('house_wide'); W0=s.T; D=s.dur; st=W0('d01:hardwood'); fr=W0('d01:free')
    y=you(s,(-2.9,1.05,0),yaw=78,emo='grin',look=(.6,0),order=5,sock=1,bndl=.7); y.do(-1,dur=.01,R=(28,4,-8,'open',0),L=(28,10,22,'open',0),fRf=-15,fLf=16,crouch=.24,lean=-6,wind=-3); y.do(0,dur=1.85,ease='out',at=(.12,1.05,0)); y.wob(0,1.5,'lean',5,1.6); y.wob(0,1.6,'side',4,1.1); y.do(.6,dur=.3,emo='laugh'); y.do(1.35,dur=.4,wind=1.5,crouch=.05,lean=0,fRf=0,fLf=0); y.do(fr-.05,dur=.2,pose='cheer',emo='happy',yaw=22,wind=0); y.jump(fr,.10,.3); y.mcap=.8
    speedl(s,0,1.2,1.05,(.2,1.5),1.2,X0=-4,X1=1); s.prop(lambda c,t:[dust(c,*pk(s,-2.4+.75*i,1.05,.02)[:2],t-.08-.16*i,60,6,'fff6e2',i) for i in range(5)],'mid'); s.sfx(0,'slide',6); s.sfx(.02,'whoosh_soft',4); s.sfx(1.25,'shoe_squeak',-4); s.sfx(fr,'magic_shimmer',-4); s.sfx(fr+.02,'pop',1)
    cm(s,0,-1.9,1.05,.90,1.5); cm(s,.02,-.35,1.05,.92,1.55,dur=1.7,ease='out'); cm(s,1.75,-.05,1.05,.95,1.85,dur=.7)
@shot('D02','d02-0.12')
def _(s):   # leaning is free
    s.plate('oak_lkm'); W0=s.T; D=s.dur; l=W0('d02:lean')-.02; y=you(s,(9.75,1.45,0),yaw=20,emo='bored',look=(-.4,0),pack=0,order=5); y.do(l,dur=.28,ease='back',rot=11,lean=0,pose='crossed'); y.do(l+.05,dur=.25,fRf=12,fRu=1,fRp=20,emo='dry'); s.sfx(l+.18,'thump',0); s.sfx(l+.18,'doorrattle',-9); s.shake(l+.18,6,.2)
    walkers(s,((8.75,.55,-1,34),(10.75,.45,1,45)),D,sp=1.0); [setattr(a,'order',20) for a in s.actors[1:]]; [y.do(tt,dur=.25,look=v) for tt,v in((1.0,(-.8,0)),(1.5,(.2,.1)),(1.9,(.8,0)))]; s.sfx(0,'crowd_murmur',-10); cm(s,0,9.8,1.4,.92,1.25); cm(s,.02,9.8,1.4,.95,1.45,dur=D,ease='lin')
@shot('D02b','d02:have-0.08')
def _(s):   # one millimetre too much
    W0=s.T; D=s.dur; k=W0('d02:shift')+.04; y=feetcu(s,'oak_lkm',x=1130,y=1110,ppm=1800,blur=8,yaw=30,bndl=.5); y.do(k-.22,dur=.24,fRu=5,fRp=9); y.do(k,dur=.05,bndf=1); y.tremble(k,k+.25,.5); y.do(k+.22,dur=.16,fRu=0,fRp=0,bndf=0); rings(s,y,k,'ff3b4e',R=.9); s.sfx(k-.2,'shoe_squeak',-5); s.sfx(k,'beep_low',4); s.sfx(k+.24,'thump',-5); s.cam(0,.47,.76,1.5); s.cam(.02,.47,.77,1.75,dur=D,ease='lin')
def deskfg(s): im=load(f'{W}/plates/class_front_fg3.png'); s.prop(lambda c,t:c.drawImageRect(im,sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)),'top')
@shot('D03','d03-0.10')
def _(s):   # everybody else goes to lunch
    s.plate('class_front'); W0=s.T; D=s.dur; b=W0('d03:stay')-.2; y=you(s,(.74,4.2,0),sit=.45,yaw=-6,emo='bored',look=(-.3,0),layer=1); y.do(-1,dur=.01,pose='knees'); 
    for i,(x,yy,sd,t0,dx) in enumerate(((-.72,4.2,34,.15,-4.6),(2.14,4.2,52,.35,5.),(-2.1,4.2,63,.02,-3.4))): a=s.actor(f'q{i}',(x,yy-.55,0),cast=crowd_look(sd),yaw=0,emo='happy',speaker='NOBODY',layer=1); a.walk(t0,t0+abs(dx)/1.9,(x+dx,yy-.75,0),run=False); a.jump(t0-.02,.05,.2)
    for i,(x,sd,t0,dx) in enumerate(((1.38,45,.3,4.4),(-1.38,21,.45,-4.4))): a=s.actor(f'u{i}',(x,5.3,0),cast=crowd_look(sd),yaw=0,emo='grin',speaker='NOBODY'); a.walk(t0,t0+2.4,(x+dx,5.2,0))
    deskfg(s); y.do(.8,dur=.3,look=(-.8,0)); y.do(1.4,dur=.3,look=(.8,0)); y.do(1.9,dur=.25,look=(0,-.6),emo='sad'); s.sfx(0,'bell',-5); s.sfx(.2,'footsteps_walk',2); s.sfx(.1,'seat_creak',2); s.sfx(0,'class_murmur',-6); cm(s,0,.2,4.2,.95,1.12); cm(s,.02,.62,4.2,.92,1.85,dur=D,ease='smooth')
@shot('D03b','d03:lunch-0.05')
def _(s):   # the stomach has other plans
    s.plate('class_cu'); W0=s.T; D=s.dur; g=W0('d03:pretending'); h=W0('d03:hungry')-.10; y=you(s,(.74,4.2,0),sit=.45,yaw=-8,emo='nervous',look=(.6,.1),order=2); y.do(-1,dur=.01,pose='knees'); y.do(g-.02,dur=.10,emo='shock',look=(0,-.8)); y.do(g+.05,dur=.2,pose='tummy'); y.wob(g,g+1.1,'sway',1.6,9); y.wob(g,g+1.1,'bob',1.0,7); y.do(g+.45,dur=.2,emo='frozen',look=(.8,.1)); y.do(h,dur=.18,emo='frozen',look='cam')
    def gr(c,t):
        x,yy,p=bpx(y,'chest',(0,-20,12))(t)
        for i in range(3):
            u=(t-g-i*.16)/.75
            if 0<u<1: r=p*(.16+.42*u); [c.drawPath(spline([(x+sg*(r+8*math.sin(j*2.2+t*20)),yy-r*.5+j*r*.25) for j in range(5)],False),stroke('ffd23f',11*(1-u)+2,1-u)) for sg in(-1,1)]
    s.prop(gr,'top'); s.sfx(g-.02,'tummy',9); s.sfx(h-.35,'tummy',2); s.shake(g,8,.9); cm(s,0,.74,4.2,1.05,1.02); cm(s,.02,.74,4.2,1.05,1.16,dur=D,ease='lin')
@shot('D04','d04-0.10')
def _(s):   # forty dollars, twice twenty
    a=cu(s,'class_cu','tum',x=1150,y=1960,ppm=980,blur=8,z0=1.14,z1=1.26,cy=.54,yaw=4,emo='gentle',look=(-.5,-.3),gl=1); W0=s.T; k=W0('d04:forty')-.12; a.do(-1,dur=.01,R=(17,-2,33,'pinch',0),L=(17,-14,30,'fist',0)); a.hold(-1,'R',PR.held_bill(20,27)); a.do(k,dur=.16,L=(17,-2,33,'pinch',0),look=(.5,-.3)); a.hold(k,'L',PR.held_bill(20,27)); a.do(k+.42,dur=.22,R=(-9,-8,24,'pinch',0),L=(-9,-10,25,'pinch',0),emo='closed',smile=.8,hroll=7); s.sfx(.05,'crinkle2',2); s.sfx(k,'crinkle4',4); s.sfx(k+.45,'sigh_cloth',1)
@shot('D04b','d04:would-0.08')
def _(s):   # there, tray, and back again
    s.plate('caf_lane'); W0=s.T; D=s.dur; m=D*.50; y=you(s,(-2.35,.25,0),yaw=78,emo='worried',look=(.6,0),order=9); y.walk(-.05,m-.10,(2.35,.25,0),run=True); y.hold(m-.02,'R',lambda c,a=None,h=None,ang=0:trayside(c,((-9,milk),(5,applei)),1.05,0,20)); y.walk(m+.08,D+.15,(-2.5,.25,0),run=True); n=int(D/.105)
    for i in range(n): fee(s,y,.10+i*.105,d=.34,w=26,snd=None,flash=0,hop=40)
    [s.sfx(.10+i*.21,'coin_ding',-7) for i in range(int(D/.21))]; [s.sfx(.10+i*.21,'beep',-8) for i in range(int(D/.21))]; [y.do(.1+i*.21,dur=.04,bndf=1) for i in range(12)]; [y.do(.18+i*.21,dur=.08,bndf=0) for i in range(12)]
    for i,(x,yy,yw,sd) in enumerate(((-2.7,2.6,20,34),(-1.6,2.8,-20,52),(2.2,2.7,15,21),(3.2,2.6,-30,63))): a=s.actor(f'e{i}',(x,yy,0),cast=crowd_look(sd),yaw=yw,emo='happy',speaker='NOBODY',order=0); idle(a,i,D); a.do(.4+i*.3,dur=.3,look=(.4*(-1)**i,-.1))
    speedl(s,0,m-.2,.25,(.2,1.5),1.1,X0=-3,X1=3); speedl(s,m+.2,D,.25,(.2,1.5),1.1,vx=-7,X0=-3,X1=3,seed=3)
    def dream_(c,t):
        p=sk.Path(); p.addRect(sk.Rect.MakeLTRB(-50,-50,1970,1130)); q=spline([(960+(860+24*math.sin(i*2.3+t*2))*math.cos(i*math.pi/14),540+(480+20*math.sin(i*1.7+t*2.4))*math.sin(i*math.pi/14)*1.0) for i in range(28)]); p.addPath(q); p.setFillType(sk.PathFillType.kEvenOdd); c.drawPath(p,fill('fffaf0',.92)); c.drawPath(q,stroke('ffffff',16,.9)); c.drawPath(q,stroke('c9b8ff',5,.8))
    s.prop(dream_,'screen'); s.sfx(0,'cafeteria_ambience',-7); s.sfx(0,'footsteps_run',1); s.sfx(m,'catch',1); s.sfx(0,'bills_flutter',1); cm(s,0,.0,.25,.95,1.22); cm(s,.02,.0,.25,.95,1.32,dur=D,ease='lin')
@shot('D05','d05-0.12')
def _(s):   # heads together
    s.plate('stair_mid',blur=3); W0=s.T; D=s.dur; c_=W0('d05:call')-.1; a=s.actor('g2',(-.55,-.35,0),yaw=42,emo='smug',speaker='G2',look=(.5,0),order=3); b=s.actor('cap',(.85,-.30,0),yaw=-42,emo='curious',speaker='CAP',look=(-.5,0),order=3); g=s.actor('g1',(.15,.25,0),yaw=0,emo='wow',speaker='G1',look=(-.4,0),order=2)
    a.do(-1,dur=.01,R=(-6,6,30,'flat',0),lean=9); b.do(-1,dur=.01,lean=8,pose='chin'); a.wob(0,c_,'mopen',.4,4); a.mcap=.6; g.do(.5,dur=.2,look=(.4,0)); 
    for i,q in enumerate((a,g,b)): q.do(c_+.05*i,dur=.18,look='cam',yaw=(20,0,-20)[i],hyaw=0,emo=('smug','grin','smug')[i],lean=0); 
    b.laugh(c_+.3,D,.7); s.sfx(0,'class_murmur',-1); s.sfx(c_,'whoosh_fast',-3); cm(s,0,.15,0,1.20,1.55); cm(s,.02,.15,0,1.22,1.78,dur=D,ease='lin')
@shot('D05b','d05:when-0.10')
def _(s):   # the statue
    s.plate('stair_mid'); W0=s.T; D=s.dur; b=(2.75,1.45); y=you(s,(b[0],b[1],0),sit=.46,yaw=-6,emo='blank',look=(0,0),order=4,pack=1); y.do(-1,dur=.01,pose='knees'); y.blinks=[D-.35]; k=W0('d05:still')
    for i in range(6): 
        a=s.actor(f'z{i}',(6.0 if i%2 else -1.,.55-.1*i,0),cast=crowd_look((34,52,63,45,21,14)[i]),yaw=0,speaker='NOBODY',order=9+i,blur=7,alpha=.8); a.walk(.05+i*.27,.75+i*.27,((-1. if i%2 else 6.0),.55-.1*i,0),run=True)
    def web(c,t):
        g=smooth((t-.5)/1.1); x0,y0,p=bpx(y,'head',(-23,8,0))(t); x1,y1=s.project(2.0,1.95,1.75); q=random.Random(2)
        for i in range(5): u=i/4; ax,ay=lerp(x0,x0+30,u),lerp(y0-60,y0+110,u); bx,by=lerp(x1,x1+20,u),lerp(y1-20,y1+200,u); c.drawPath(spline([(ax,ay),((ax+bx)/2,(ay+by)/2+14),(lerp(ax,bx,g),lerp(ay,by,g))],False),stroke('ffffff',3.2,.85*g))
        for j in range(4): v=.2+.2*j; c.drawPath(spline([(lerp(lerp(x0,x0+30,i/4),lerp(x1,x1+20,i/4),v),lerp(lerp(y0-60,y0+110,i/4),lerp(y1-20,y1+200,i/4),v)+(9 if i%2 else 0)) for i in range(5)],False),stroke('ffffff',2.4,.8*smooth((t-.8-.15*j)/.3)))
    s.prop(web,'mid'); s.prop(lambda c,t:[(lambda b_:dust(c,b_[0]+dx,b_[1]-10,t-k+.05,46,6,'d9d4c8',i))(bpx(y,'head',(0,22,0))(t)) for i,dx in enumerate((-40,40))],'mid'); y.do(k,dur=.10,look=(.7,.1)); [s.sfx(.1+i*.27,'whoosh_fast',-5) for i in range(6)]; s.sfx(0,'clock_ticks',3); cm(s,0,2.75,1.45,.90,1.30); cm(s,.02,2.75,1.45,.88,1.72,dur=D,ease='lin')
def face(s,name,plate,col,**k):
    s.plate(plate,blur=10,fg=False); a=s.actor(name,px=(1150,1930),ppm=1010,speaker='NOBODY',**k)
    def bg(c,t):
        c.save(); c.translate(1152,648); c.rotate(t*14)
        for i in range(14): c.rotate(360/14); c.drawPath(poly([(0,0),(1900,-210),(1900,210)]),fill(col,.42))
        c.restore()
    s.prop(bg,'back'); s.sfx(0,'whoosh_fast',-1); s.sfx(.05,'thump',-1); s.shake(.03,14,.25); s.cam(0,.5,.48,1.5); s.cam(.02,.5,.46,1.18,dur=.14,ease='out'); s.cam(.17,.5,.46,1.26,dur=s.dur,ease='lin'); return a
@shot('D06','d06-0.10')
def _(s):
    a=face(s,'g1','oak_lkm','ffb04a',yaw=-12,emo='bored',look=(-.4,0)); a.do(.08,dur=.25,emo='sleepclosed',mopen=.62,hpitch=-10,hroll=6); a.mcap=.8; a.do(.10,dur=.2,R=(-9,10,28,'flat',0)); a.do(.55,dur=.15,emo='bored',mopen=0,hpitch=0); s.sfx(.08,'breath',2)
@shot('D06b','d06:Dramatic-0.10')
def _(s):
    a=face(s,'g2','oak_lkm','ff6fae',yaw=14,emo='worried',look=(.3,.8)); a.do(.05,dur=.2,R=(12,42,8,'open',0),hroll=-14,hpitch=-14,side=-8,emo='closed',mopen=.35); a.mcap=.6; a.do(.55,dur=.15,emo='smug',look='cam',hroll=0,hpitch=0); s.sfx(.05,'sad_hit',-8)
@shot('D06c','d06:Weird-0.10')
def _(s):
    a=face(s,'cap','oak_lkm','7fd0ff',yaw=-10,emo='disgust',look='cam'); a.do(.05,dur=.16,R=(16,24,14,'point',0)); a.wob(.15,s.dur,'wristR' if 0 else 'hroll',5,2.6); a.do(.12,dur=.2,lean=-5,hroll=6)
    def sw(c,t): x,y,p=bpx(a,'head',(-30,10,10))(t); c.drawPath(spline([(x+math.cos(t*14+j*.55)*(10+13*j),y+math.sin(t*14+j*.55)*(10+13*j)*.8) for j in range(9)],False),stroke('ffffff',11,.95))
    s.prop(sw,'mid'); s.sfx(.1,'boing',2)
