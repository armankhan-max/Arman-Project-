import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def note(c,x,y,s,col='ffd95a'): c.save(); c.translate(x,y); c.scale(s,s); [ (c.drawCircle(-4,8,4.4,stroke(INK,3)),c.drawPath(poly([(-.6,8),(-.6,-10),(7,-7)],False),stroke(INK,5.4))),c.drawCircle(-4,8,4.4,fill(col)),c.drawPath(poly([(-.6,8),(-.6,-10),(7,-7)],False),stroke(col,2.6)) ]; c.restore()
def notes(s,a,t0,t1,layer='mid'):
    def f(c,t):
        for i in range(7):
            u=(t-t0-i*.34)/1.3
            if 0<u<1 and t<t1+1: x,y,p=bpx(a,'head',(0,20,0))(max(0,t-u*.5)); note(c,x+p*(.30*math.sin(i*2+u*4)+.12*(-1)**i),y-p*.75*u,p/100*1.05*math.sin(math.pi*u)**.4,('ffd95a','8fe0ff','ff9ec2')[i%3])
    s.prop(f,layer)
def circle(s,a,cx,cy,rx,ry,per,t0,t1,ph=0.,hz=2.5,amp=17,di=1):
    """pacing round and round (planted enough at this size)"""
    P=lambda t:(cx+rx*math.cos(ph+di*2*math.pi*t/per),cy+ry*math.sin(ph+di*2*math.pi*t/per),0); st=per/28; t=t0; a.do(t0-1,dur=.01,at=P(t0)); y0=None
    while t<t1:
        p,q=P(t),P(t+st); y=s.dir_yaw((q[0]-p[0],q[1]-p[1])); y=y if y0 is None else y0+((y-y0+180)%360-180); y0=y; a.do(t,dur=st,ease='lin',at=q,yaw=y); t+=st
    a.wob(t0-1,t1+1,'fRf',amp,hz); a.wob(t0-1,t1+1,'fLf',amp,hz,math.pi); a.do(t0-1,dur=.01,fRu=3.5,fLu=3.5); a.wob(t0-1,t1+1,'fRu',4.2,hz,math.pi/2); a.wob(t0-1,t1+1,'fLu',4.2,hz,-math.pi/2); a.wob(t0-1,t1+1,'fRp',14,hz,math.pi); a.wob(t0-1,t1+1,'fLp',14,hz); a.wob(t0-1,t1+1,'bob',1.5,hz*2); return P
@shot('C01','c01-0.12')
def _(s):   # mom waltzes with the coffee
    s.plate('kitchen_am'); s.light(tint=(1.03,1.0,.97),shade=(.84,.77,.84)); W0=s.T; D=s.dur; a=W0('c01:around')-.15; w=W0('c01:without')-.1; m=s.actor('mom',(-1.75,.75,0),yaw=78,emo='happy',speaker='MOM',order=9); m.layer=1; m.do(-1,dur=.01,R=(8,-10,30,'grip',0)); m.hold(-1,'R',PR.cup); m.walk(-.3,a+.42,(.55,.75,0),swing=.4)
    m.do(a+.42,dur=.55,ease='lin',yaw=78+360); m.do(a+.42,dur=.2,L=(26,24,8,'open',0),lift=.03); m.do(a+.95,dur=.2,lift=0,L=(5,-43,5,'relax',0)); m.jump(a+.45,.10,.4); m.walk(w-.02,D+.4,(-1.3,.75,0),swing=.4); m.do(a+.9,dur=.2,emo='closed',smile=1)
    y=you(s,(-.95,1.75,0),sit=.45,yaw=40,emo='bored',look=(.4,.1),order=3); y.do(-1,dur=.01,pose='chin'); [y.do(tt,dur=.35,look=v) for tt,v in((.5,(.7,.1)),(a+.3,(.9,.0)),(w+.5,(.1,.0)),(w+.9,(-.5,0)))]; y.do(w+.1,dur=.2,emo='dry'); notes(s,m,.1,D,'front')
    s.sfx(0,'footsteps_walk',0); s.sfx(a+.4,'whoosh_soft',-1); s.sfx(0,'soup_spoon',-10); cm(s,0,-.35,1.2,.95,1.12); cm(s,.02,.0,1.2,.95,1.22,dur=D,ease='lin')
@shot('C02','c02-0.12')
def _(s):   # two at a time
    s.plate('stair_mid'); W0=s.T; D=s.dur; q=W0('c02:sprint')-.3
    Zs=lambda Y:max(0,.17+(Y-2.55)*.586)
    for i,(x,sd,t0) in enumerate(((-.75,34,-.25),(.55,52,.1),(-.1,63,.55),(.85,45,1.0),(-.7,21,1.35))):
        a=s.actor(f'r{i}',((3.3 if x>0 else -3.3),.9,0),cast=crowd_look(sd),yaw=178,emo='yell',speaker='NOBODY',order=5+i,pack=1 if i%2 else 0); t1=t0+.62; a.walk(t0,t1,(x,2.35,0),run=True); a.pos.key(t1,(x,5.2,Zs(5.2)),.62,'lin'); 
        for k in range(4): a.jump(t1+.155*k,.16,.15)
        a.wob(t1,t1+.7,'fRf',24,3.2); a.wob(t1,t1+.7,'fLf',24,3.2,math.pi); a.do(t1,dur=.05,lean=16,pose='run'); a.do(t1+.55,dur=.12,alpha=0); [s.sfx(t1+.155*k,'thump',-9) for k in range(4)]; s.prop(lambda c,t,x=x,t1=t1:dust(c,*pk(s,x,2.3,.02)[:2],t-t1,60,7,'f4f1fb'),'mid')
    s.sfx(0,'footsteps_run',4); s.sfx(.3,'whoosh_fast',-3); s.sfx(1.0,'whoosh_fast',-3); cm(s,0,.1,2,1.0,1.10); cm(s,.02,.05,2.6,1.25,1.42,dur=D,ease='lin')
@shot('C02b','c02:time-0.10')
def _(s):   # she stays at the bottom and does the sum
    s.plate('stair_mid'); W0=s.T; D=s.dur; b=W0('c02:bell')-.10; y=you(s,(-.35,-.55,0),yaw=150,emo='worried',look=(.2,.5),order=9,pack=1); y.do(.40,dur=.35,yaw=28,look='cam',emo='dry'); 
    z=s.actor('late',(2.9,.7,0),cast=crowd_look(14),yaw=-78,emo='scared',speaker='NOBODY',order=2); z.walk(-.05,.72,(.35,1.9,0),run=True); z.pos.key(.72,(.35,5.2,1.7),.75,'lin'); z.do(.70,dur=.12,yaw=-178); z.wob(.72,D,'fRf',24,3.2); z.wob(.72,D,'fLf',24,3.2,3.1); z.wob(.72,D,'bob',4,6.4); y.do(.2,dur=.12,wind=2.5); y.do(.5,dur=.4,wind=0); y.do(b+.02,dur=.08,emo='shock',look=(.4,.8))
    def bl(c,t):
        x,yy=s.project(1.95,1.95,2.62) if 0 else s.project(-1.85,1.9,2.38); c.translate(x,yy); r=20*math.sin(t*46) if t>b else 0; belli(c,1.15,'f2b33d',5,r); 
        if t>b: [c.drawPath(arc(0,-10,62+26*i,a0,a0+50),stroke('ffd95a',7,.9*(1-((t-b)*3+i*.3)%1))) for i in range(2) for a0 in(-25,155)]
    s.prop(bl,'back'); s.sfx(0,'footsteps_run',0); s.sfx(b,'bell',2); cm(s,0,-.35,.2,1.30,1.12); cm(s,.02,-.35,.2,1.32,1.24,dur=D,ease='lin')
@shot('C03','c03-0.10')
def _(s):   # round and round and round
    s.plate('oak_midc'); W0=s.T; D=s.dur; z=zoe(s,(1,1,0),pose='call',emo='grin'); z.hold(-1,'R',phonep(1.0)); circle(s,z,.55,.85,1.15,.75,2.0,0,D+.3,ph=2.6,hz=2.7); z.tr['yaw'].k=[(a,b,d,e) for a,b,d,e in z.tr['yaw'].k]
    y=you(s,(.55,.85,0),yaw=-20,emo='bored',look=(-.6,0),pack=1); y.do(-1,dur=.01,pose='crossed'); 
    for i in range(12): t=i*.33; an=2.6+2*math.pi*t/2.0; y.do(t,dur=.33,ease='lin',yaw=24*math.cos(an)); y.do(t,dur=.2,look=(math.cos(an)*.9,-.05))
    z.wob(0,D,'mopen',.45,3.1); z.mcap=.8; y.do(W0('c03:gossips'),dur=.2,emo='dry'); 
    def bl(c,t): # chatter
        for i in range(5):
            u=(t*1.1-i*.42)%2.1/1.0
            if u<1: x,yy,p=bpx(z,'head',(18,14,0))(t); c.save(); c.translate(x+p*.25*u*(1 if i%2 else -1),yy-p*.45*u); k=p/100*math.sin(math.pi*u)**.5; c.scale(k,k); b=blobpath(3+i,9,12,.05,.75); c.drawPath(b,stroke(INK,3)); c.drawPath(b,fill('ffffff')); [c.drawCircle(-4+4*j,0,1.2,fill(('7a3fc0','ff5d73','2fb7a6')[i%3])) for j in range(3)]; c.restore()
    s.prop(bl,'mid'); s.sfx(0,'footsteps_walk',2); [s.sfx(i*.42,'pop',-8) for i in range(8)]; cm(s,0,.55,.85,.86,1.42); cm(s,.02,.55,.85,.86,1.62,dur=D,ease='lin')
@shot('C04','c04-0.10')
def _(s):   # fifty steps in ten seconds
    W0=s.T; D=s.dur; q=W0('c04:ten'); s.plate('oak_midc',blur=7,fg=False); y=s.actor('tum',px=(820,1130),ppm=1250,yaw=20,emo='bored',bnd=1,bndl=.6,order=1); [y.do(tt,dur=.2,fRp=v) for tt,v in((.7,8),(.95,0),(1.6,8),(1.85,0))]
    z=s.actor('zf',px=(1500,1170),ppm=1330,cast=LOOKS['sienna'],yaw=78,speaker='NOBODY',order=3)
    def leg(tt,hz,am): z.wob(tt[0],tt[1],'fRf',am,hz); z.wob(tt[0],tt[1],'fLf',am,hz,math.pi); z.wob(tt[0],tt[1],'fRu',6,hz,math.pi/2); z.wob(tt[0],tt[1],'fLu',6,hz,-math.pi/2); z.wob(tt[0],tt[1],'bob',1.6,hz*2); z.wob(tt[0],tt[1],'fRp',22,hz,math.pi); z.wob(tt[0],tt[1],'fLp',22,hz)
    z.do(-1,dur=.01,fRu=5,fLu=5); leg((-1,q),3.6,21); leg((q,D+1),6.2,23); X=lambda t:1500+330*math.sin(t*2.4+.6)
    z.px=None; z.root=lambda t:(X(t),1170,1330,.10); z.point=None
    s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeLTRB(x-300,1130,x+300,1230),fill('1c0f3c',.36,blur=16)) for x in(X(t),)]+[c.drawOval(sk.Rect.MakeLTRB(540,1095,1100,1180),fill('1c0f3c',.36,blur=16))],'back')
    s.prop(lambda c,t:[dust(c,X(t0)+60*(-1)**i,1160,t-t0,130,7,'f4f1fb',i) for i in range(16) for t0 in(.05+i*.17,)],'mid'); s.sfx(0,'footsteps_run',5); s.sfx(q,'clock_ticks',3); s.sfx(q,'whoosh_fast',0); s.cam(0,.50,.66,1.18); s.cam(.02,.52,.70,1.34,dur=D,ease='lin')
@shot('C05','c05-0.12')
def _(s):   # nothing
    s.plate('oak_midc'); W0=s.T; D=s.dur; n=W0('c05:nothing')-.05; z=zoe(s,(1.15,.75,0),yaw=-24,hyaw=26,emo='grin',look=(-.2,0),pose='call'); z.hold(-1,'R',phonep(1.0)); z.do(n,dur=.2,L=(24,-12,14,'open',-50),sh=5,emo='happy'); z.wob(0,n,'mopen',.4,3.); z.mcap=.7
    y=you(s,(-.10,.75,0),yaw=40,emo='bored',look=(.7,0),pack=1); y.do(n+.1,dur=.2,emo='dry'); y.do(n+.35,dur=.2,look=(0,-.8)); y.do(n+.75,dur=.2,look='cam'); s.prop(lambda c,t:[PR.sparkle(c,*(lambda b:(b[0]+dx*b[2],b[1]+dy*b[2]))(bpx(z,'anR',(0,0,0))(t)),34*math.sin(math.pi*clamp((t-n-d)/.5)),1,'ffffff') for dx,dy,d in((-.2,-.1,.0),(.2,-.25,.15),(.05,-.4,.3))],'mid'); s.sfx(n,'magic_shimmer',-6); cm(s,0,.55,.75,.82,1.55); cm(s,.02,.55,.75,.82,1.75,dur=D,ease='lin')
@shot('C05b','c05:Zero-0.12')
def _(s):   # zero: the penny stays in her pocket
    s.plate('oak_cu'); W0=s.T; D=s.dur; c1=W0('c05:Not')-.05; k=W0('c05:cent')+.05; z=zoe(s,px=(1180,1960),ppm=990,yaw=-10,emo='smug',look=(0,0)); z.do(-1,dur=.01,L=(27,0,28,'fist',0),R=(16,-20,20,'relax',0)); z.do(.02,dur=.16,hyaw=-22,emo='closed'); z.do(.22,dur=.16,hyaw=20); z.do(.42,dur=.16,hyaw=0,emo='smug'); z.do(c1,dur=.1,L=(27,9,28,'thumb',0),look=(.4,.7),emo='wow'); z.do(k-.05,dur=.12,L=(27,4,28,'grip',0),emo='grin',look=(.3,-.1)); z.do(k+.18,dur=.15,skew=.5,lid=.4)
    def coin(c,t):
        x,yy,p=bpx(z,'wrL',(0,10,16))(c1); u=clamp((t-c1)/(k-c1)); 
        if t<c1 or t>k: return
        c.translate(x,yy-p*4*.62*u*(1-u)); w=math.cos(t*26); c.scale(1.5*max(.12,abs(w)),1.5); c.drawCircle(0,0,40,stroke(INK,15)); c.drawCircle(0,0,40,fill('d98a4a')); c.drawCircle(0,0,28,stroke('f6bd86',5)); c.drawCircle(-10,-12,8,fill('ffe0c0',.8))
    s.prop(coin,'mid'); s.sfx(c1,'coin_ding',3); s.sfx(k,'catch',2); s.cam(0,.50,.46,1.12); s.cam(.02,.51,.46,1.28,dur=D,ease='lin')
@shot('C06','c06-0.10')
def _(s):   # nineteen candles
    s.plate('kitchen_am'); s.light(tint=(1.03,1.0,.97),shade=(.84,.77,.84)); W0=s.T; D=s.dur; b=W0('c06:years')+.05; o=W0('c06:old')-.12; y=you(s,(0,2.25,0),yaw=4,emo='gentle',look=(0,-.5),order=3); y.do(b-.1,dur=.18,lean=-5,hpitch=-6,sh=5); y.do(b+.15,dur=.12,lean=16,hpitch=6,emo='determined',mopen=.35,mw=.5); y.mcap=.5; y.do(o+.25,dur=.25,emo='dry',lean=0,mopen=0,look='cam',hpitch=0)
    C=[(-25+i*5.6,0,i) for i in range(10)]+[(-22+i*5.6,6,i+10) for i in range(9)]
    def cake(c,t):
        x,yy,p=pk(s,0,1.50,.76); c.translate(x,yy); k=p/100*.70; c.scale(k,k); c.drawOval(sk.Rect.MakeLTRB(-40,-6,40,6),stroke(INK,3)); c.drawOval(sk.Rect.MakeLTRB(-40,-6,40,6),fill('ffffff'))
        for q,h in(('back',0),): [cand(c,cx,-32+cy-4,t,i) for cx,cy,i in C[:10]]
        R(c,-32,-27,64,26,6,'ffb3cc',2.4); ic=spline([(-32,-26),(-30,-33),(0,-36),(30,-33),(32,-26),(31,-17),(26,-13),(21,-19),(14,-11),(7,-18),(-1,-12),(-9,-19),(-16,-11),(-23,-18),(-29,-13)],True,.16); c.drawPath(ic,stroke(INK,2.4)); c.drawPath(ic,fill('fffaf2')); [cand(c,cx,-26+cy*.6-5,t,i) for cx,cy,i in C[10:]]; [c.drawCircle(-24+8*i,-7,1.7,fill(('ffd23f','8fe0ff','ffffff')[i%3])) for i in range(7)]
    def cand(c,x,y,t,i):
        R(c,x-1,y-11,2,11,.6,('ff5d73','4fb4ee','ffd23f','6cc45a')[i%4],1.1); off=b+.22+.012*i+.10*abs(x)/28
        if t<off: f=1+.18*math.sin(t*17+i*2); glow(c,x,y-14,9,'ffd070',.55); d=spline([(x,y-19*1-1.5*f),(x+2,y-14),(x,y-11.4),(x-2,y-14)],True,.2); c.drawPath(d,fill('ff9a3c')); c.drawCircle(x,y-13.4,1.1,fill('fff6c8'))
        elif t<off+1.2: u=(t-off)/1.2; c.drawPath(spline([(x,y-12),(x+2*math.sin(u*6+i),y-18-10*u),(x-1.5,y-24-20*u)],False),stroke('dfe3f2',1.6,.7*(1-u)))
    s.prop(cake,'top'); s.sfx(b+.12,'breath',6); s.sfx(b+.15,'whoosh_soft',2); s.sfx(o+.3,'beep',-3); cm(s,0,0,1.9,1.18,1.75); cm(s,.02,0,1.9,1.16,2.05,dur=D,ease='lin')
@shot('C07','c07-0.10')
def _(s):   # the only one on the planet
    space(s); W0=s.T; D=s.dur; o=W0('c07:only'); e=W0('c07:earth')-.06; CX,CY,Rr=960,900,470; N=12
    def f(c,t):
        z=1+.32*smooth((t-o)/1.1); c.translate(960,470); c.scale(z,z); c.translate(-960,-470); globe(c,CX,CY,Rr,t,-9)
        for i in range(1,N):
            a=math.radians(i*360/N+(16*math.sin(t*1.1+i)*.4)); r=Rr-4; c.save(); c.translate(CX+math.sin(a)*r,CY-math.cos(a)*r); c.rotate(math.degrees(a)); person(c,0,0,124,(34,52,63,21,45,14,8,70,71,33,29,55)[i],pose=('rest','wave','cheer','up')[i%4],emo=('happy','grin','laugh')[i%3],yaw=60*(-1)**i,hop=.16*abs(math.sin(t*8+i)),sh=0); c.restore()
        k=smooth((t-o)/.25); bm=poly([(900,-200),(1020,-200),(1090,440),(830,440)]); c.drawPath(bm,fill('fff0b0',.26*k))
    s.prop(f,'screen'); st=s; Y=Actor('tum',LOOKS['tum'],3); from sheet import defq
    def me(c,t):
        z=1+.32*smooth((t-o)/1.1); c.translate(960,470); c.scale(z,z); c.translate(-960,-470); k=1.32; c.translate(960,434); c.scale(k,k); q=defq(yaw=12,pose='rest',emo='worried' if t<e+.1 else 'dry'); q.update(gl=1,bnd=1,bndl=.3,bndf=max(0,1-abs(t-e-.05)*5),roll=0,sock=0,t=t); Y.draw(c,q,Light((-.5,-.82),shade=(.86,.84,.97)),ol=1.9)
        for i in range(3):
            u=(t-e-i*.09)/.5
            if 0<u<1: c.drawOval(sk.Rect.MakeLTRB(-8-60*u,-14-34*u,-8+60*u,-6+34*u),stroke('ff3b4e',4*(1-u)+.5,1-u))
    s.prop(me,'screen'); s.sfx(0,'whoosh_soft',0); s.sfx(o,'thump',0); s.sfx(e+.05,'beep_low',4)
@shot('C07b','c07:paying-0.10')
def _(s):   # a room with a price
    s.plate('gym_court'); W0=s.T; D=s.dur; q=W0('c07:cross')-.05; n=9; X=lambda i:-2.25+.60*i; T_=[.42+i*.27 for i in range(n)]
    for i in range(n): decal(s,X(i),1.55,lambda c,t,i=i:(lambda k:(c.scale(k,k),PR.bill(c,1,46,ink=1.6)) if k>.01 else None)(pop(t,.03*i,.25)*(1-smooth((t-T_[i])/.10))),rot=8*(-1)**i)
    y=you(s,(-2.85,1.5,0),yaw=78,emo='worried',look=(.5,-.5),order=5,pack=1); y.walk(.12,T_[-1]+.2,(X(8),1.5,0),swing=.5); y.do(T_[0]-.1,dur=.2,emo='scared')
    for i in range(6): fee_=T_[i]; s.sfx(fee_,'coin_ding',-4); s.sfx(fee_,'beep',-5); flashb(y,fee_,.15); s.prop(lambda c,t,i=i:PR.burst(c,*pk(s,X(i),1.55,.03)[:2],t-T_[i],r=90,n=8),'mid')
    s.sfx(0,'bills_flutter',2); cm(s,0,-1.1,1.5,.70,1.45); cm(s,.02,.9,1.5,.70,1.62,dur=D,ease='lin')
