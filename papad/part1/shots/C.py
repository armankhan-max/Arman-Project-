import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
RP=[(-3.6,3.3),(-3.0,4.1),(-2.3,4.5),(-3.9,4.6)]
def rteam(s,emo='smug',look='tum',**k):
    r=s.actor('rhea',(-2.4,3.0,0),yaw=34,emo=emo,look=look,pose='hips'); T=[s.actor(n,(x,y,0),cast=crowd_look(sd),yaw=30,emo='grin',look=look,pose=p) for (n,sd),(x,y),p in zip(RTEAM,RP,('crossed','rest','hips','rest'))]; return r,T
@shot('C01','c01-0.14')
def _(s):
    s.plate('yard_mid'); c=s.actor('coach',(0,2.4,0),yaw=6,emo='determined',look='cam',R=(-6,10,26,'grip',0)); k=s.T('c01'); c.do('c01',emo='yell',pose='cheer',dur=.16,ease='back'); c.do('c01:Paanch',R=(24,20,26,'open',0),L=(5,-40,5,'fist',0),dur=.16,ease='snap'); c.do('c01:paanch',R=(28,12,30,'open',0),dur=.12); c.do('c01:banao',pose='hips',dur=.25); c.jump('c01',.07,.25)
    for i,(X,Y) in enumerate(((-2.2,6),(-1.3,7),(1.5,6.4),(2.4,7.2))): a=s.actor(f'b{i}',(X,Y,0),cast=crowd_look(40+i),yaw=(-1)**i*30,emo='happy',look='coach'); a.jump(.3+i*.2,.08,.3)
    ap(s,0,0,2.4,1.25,1.5); ap(s,'c01',0,2.4,1.3,1.9,dur=.18,ease='back'); ap(s,'c01+0.3',0,2.4,1.3,2.05,dur=2,ease='lin'); s.sfx(0,'whistle_coach',-7); s.shake('c01',9,.3)
@shot('C02','c02-0.06')
def _(s):
    s.plate('yard_wide'); r=s.actor('rhea',(-2.4,3.0,0),yaw=40,emo='smug',look=(.5,0),pose='pointR'); y=s.actor('tum',(2.0,3.2,0),yaw=-16,emo='warm',look='rhea')
    for i,((n,sd),(x,yy)) in enumerate(zip(RTEAM,RP)): a=s.actor(n,(1.2-.75*i+.6*(i%2),4.0+.35*i,0),cast=crowd_look(sd),yaw=-10,emo='happy',look='rhea'); t=.04+i*.17; a.jump(t-.05,.1,.25); a.walk(t+.05,t+.85,(x,yy,0),run=True,turn=30); r.do(t,dur=.1,ease='snap',R=(14+5*(i%2),-6+7*(i%2),40,'point',0)); s.sfx(t,'pop',-5+i)
    stick(s,2.95,3.6); y.do(.5,emo='worried',dur=.2,look=(-.5,0)); ap(s,0,-.4,3.4,.95,1.65); ap(s,0,-.2,3.4,.95,1.8,dur=s.dur)
@shot('C02b','c02:Aakhir-0.08')
def _(s):
    s.plate('yard_wide'); y=s.actor('tum',(1.9,1.2,0),yaw=-8,emo='nervous',look='cam',pose='clasp'); k=s.T('c02:jhaadu')-.05; stick(s,2.75,1.2,lambda t:6*math.sin(t*2.2)+(0 if t<k else 9*math.exp(-3*(t-k))*math.sin((t-k)*16))); y.do('c02:ek',look=(.8,.1),emo='suspicious',dur=.15); y.do('c02:jhaadu+0.15',look='cam',emo='dry',dur=.12)
    ap(s,0,2.3,1.2,.9,2.0); ap(s,0,2.3,1.2,.95,2.35,dur=s.dur); s.sfx('c02:jhaadu','sad_hit',-8); s.sfx(0,'wind_soft',-8)
@shot('C03','c03-0.10')
def _(s):
    s.plate('yard_cu',blur=2); c=s.actor('coach',px=(1150,1640),ppm=870,yaw=0,emo='curious',look=(-.7,0),pose='chin'); c.do('c03:ya',look=(.7,0),hyaw=14,emo='curious',dur=.12); c.do('c03:Papad',hyaw=-14,dur=.1); s.cam(0,.5,.42,1.2); s.cam(0,.5,.42,1.3,dur=s.dur)
@shot('C04','c04-0.16')
def _(s):
    s.plate('yard_cu',blur=2); r=s.actor('rhea',px=(1150,1600),ppm=880,yaw=18,emo='smug',look=(.6,.1),pose='crossed'); r.do('c04-0.05',dur=.12,ease='snap',R=(16,0,38,'point',0),emo='grin'); r.do('c04.end',look='cam',emo='smug',dur=.1,hroll=5); s.cam(0,.5,.43,1.25); s.cam('c04-0.03',.5,.43,1.5,dur=.12,ease='back'); s.sfx('c04','pop',-3)
@shot('C04b','c04.end+0.10')
def _(s):
    s.plate('yard_wide'); r,T=rteam(s,emo='laugh',look=(.4,.1)); stick(s,-1.75,3.3,lambda t:14*math.sin(t*9),lambda t:abs(math.sin(t*9))*.18,'mid'); [a.jump(.02+i*.09,.14,.32) or a.do(0,pose='cheer',emo='laugh',dur=.1) for i,a in enumerate(T)]; r.do(.0,pose='up',dur=.12); r.jump(.05,.1,.3); ap(s,0,-2.7,3.6,.95,1.95); ap(s,0,-2.6,3.6,1.0,2.15,dur=s.dur); s.sfx(0,'crowd_cheer',-8)
@shot('C05','c05-0.06')
def _(s):   # the longest shot of the film: one take from nobody to a hundred
    s.plate('yard_wide'); r,T=rteam(s); W0=s.T; stick(s,-1.75,3.3,lambda t:3*math.sin(t*2))
    y=s.actor('tum',(1.3,2.2,0),yaw=-10,emo='sad',look='down',order=50); y.do('c05:koi',look=(-.6,0),emo='hurt',dur=.2)
    k=W0('c05:Ek')-.05; pr=W0('c05:subscribe'); bx,by,bp=pk(s,2.35,1.9)
    def btn(c,t):
        u=back(clamp((t-k)/.3)); 
        if t<k: return
        c.save(); c.clipRect(sk.Rect.MakeLTRB(0,0,PW,by+8)); c.translate(bx,by+(1-u)*bp*.9); subbtn(c,clamp((t-pr)/.07)-clamp((t-pr-.18)/.15),bp/62.,glow=clamp((t-pr)/.1)); c.restore(); dust(c,bx,by,t-k,60,9); PR.burst(c,bx,by-bp*.45,t-pr,r=150,n=14)
    s.prop(btn,'mid'); s.sfx(k,'pop',2); s.sfx(pr,'shop_bell',0); s.sfx(pr-.02,'thud_glass',-6)
    y.do(k+.1,look=(.8,-.4),emo='curious',yaw=26,dur=.2); y.do(pr-.35,dur=.25,L=(18,8,24,'flat',20),lean=2); y.do(pr-.05,dur=.08,ease='snap',L=(24,-14,30,'flat',10),lean=12,emo='determined'); y.do(pr+.25,dur=.25,L=(8,-34,8,'relax',0),lean=0,emo='curious',look=(.9,.1),yaw=12)
    n1,n2,n3,n10,n15,n100=[W0(x)-.04 for x in('c06:ek','c06:Do','c06:Teen','c06:Dus','c06:Pandrah','c06:poore')]
    def come(nm,seed,t,X,Y,dur=.62,pose='cheer',order=None,x0=6.3):
        a=s.actor(nm,(x0,Y+.25,0),cast=crowd_look(seed),yaw=-70,emo='happy',look='tum',order=order,alpha=0); a.do(t-dur*.8,alpha=1,dur=.01); a.walk(t-dur*.75,t+dur*.25,(X,Y,0),run=True,turn=-14); a.order=40-Y*4; a.do(t+dur*.25,pose=pose,emo='laugh',dur=.18); a.jump(t+dur*.3,.12,.3); return a
    come('m1',61,n1,2.05,2.75); come('m2',62,n2,2.8,2.9,pose='wave'); come('m3',63,n3,.55,3.0,pose='up')
    for i in range(7): come(f'd{i}',64+i,n10-.1+i*.05,.9+(i%4)*.85+.2*(i//4),3.7+.75*(i//4),dur=.7,x0=7.6+.25*i,pose=['cheer','up','wave','rest'][i%4])
    for i in range(5): come(f'e{i}',72+i,n15-.1+i*.05,.6+i*.95,5.4,dur=.7,x0=9+.3*i,pose=['up','cheer'][i%2])
    rr=random.Random(4); G=[]
    for i in range(96): G.append((.2+rr.random()*7.4-(.0 if i%3 else .3),6.2+(i%8)*.95+rr.uniform(-.2,.2),rr.uniform(0,.75),100+i%34,rr.choice(['cheer','up','wave','cheer']),rr.choice(['happy','laugh','grin']),rr.random(),i%5))
    G.sort(key=lambda g:-g[1])
    def flood(c,t):
        for X,Y,d,sd,po,em,ph,md in G:
            t1=n100-.15+d; 
            if t<t1: continue
            u=clamp((t-t1)/.55); e=1-(1-u)**3; x1,yy,p=pk(s,X,Y)
            if md==0: xx=x1; hop=(1-e)*9. if u<1 else abs(math.sin((t+ph)*8))*.13   # some simply drop out of the sky
            else: xx=lerp(PW+200+ph*300,x1,e); hop=abs(math.sin(u*9))*.2 if u<1 else abs(math.sin((t+ph)*8))*.13
            person(c,xx,yy,p,sd,po,em,-12,hop,(1-e)*8 if md else 0)
            if md==0: dust(c,x1,yy,t-t1-.5,p*.3,6,seed=sd)
    s.prop(flood,'back')
    y.do(n1+.15,emo='wow',look=(.8,0),dur=.15); y.do(n3,look=(-.7,.1),dur=.15,emo='happy'); y.do(n10+.2,emo='shock',look='cam',dur=.12); y.do(n100+.1,emo='wow',pose='up',dur=.2); y.jump(n100+.3,.12,.3)
    r.do(n2,emo='suspicious',dur=.2); r.do(n10+.2,emo='shock',pose='rest',dur=.12); [a.do(n15+.1*i,emo='shock',pose='rest',dur=.12) for i,a in enumerate(T)]; r.do(n100+.2,lean=-8,emo='scared',dur=.2)
    ap(s,0,.9,2.2,.95,2.15); ap(s,k,1.6,2.2,.85,2.35,dur=.35); ap(s,n1-.2,1.7,2.6,1.0,1.95,dur=.6); ap(s,n10-.2,1.4,3.2,1.1,1.6,dur=.7); ap(s,n100-.1,.8,4.2,1.35,1.12,dur=1.0,ease='out')
    for q,g in((n1,-3),(n2,-2),(n3,-1),(n10,0),(n15,1),(n100,3)): s.sfx(q,'pop',g)
    s.sfx(n10-.2,'footsteps_run',-3); s.sfx(n100-.1,'crowd_cheer',2); s.shake(n100,9,1.0); s.shake(n10,5,.4)
@shot('C07','c07-0.12')
def _(s):
    s.plate('yard_mid'); mob(s,60,x0=-4,x1=5); c=s.actor('coach',(-.1,2.3,0),yaw=8,emo='shock',look=(.4,.2),pose='rest'); c.do('c07',emo='yell',dur=.1,pose='cheer'); c.do('c07:Paanch',dur=.12,ease='snap',R=(20,22,28,'open',0),L=(20,22,28,'open',0),lean=8); c.jump('c07:Paanch',.12,.3); c.jump('c07:paanch',.08,.25); c.do('c07:tha',R=(30,8,20,'open',0),L=(30,8,20,'open',0),dur=.15)
    ap(s,0,-.1,2.3,1.3,1.7); ap(s,'c07:Paanch-0.05',-.1,2.3,1.35,2.3,dur=.15,ease='back'); s.shake('c07:Paanch',12,.35); s.sfx(0,'whistle_coach',-9)
@shot('C08','c08-0.08')
def _(s):
    s.plate('yard_mid',blur=3); mob(s,60,x0=-4,x1=5); y=s.actor('tum',(0,1.0,0),yaw=-18,emo='nervous',look=(-.6,.2),pose='mid'); a=s.actor('m1',(.75,1.5,0),cast=crowd_look(61),yaw=-30,emo='happy',look='tum',pose='wave'); b=s.actor('m3',(-.85,1.6,0),cast=crowd_look(63),yaw=30,emo='grin',look='tum',pose='thumb' if 0 else 'cheer'); a.jump(.3,.1,.3); b.jump(.6,.1,.3); y.do('c08:waapas',R=(24,6,-2,'thumb',30),dur=.2); y.do('c08:nahi',emo='shy',pose='shrug',dur=.2); ap(s,0,0,1.0,1.28,1.5); ap(s,0,0,1.0,1.3,1.68,dur=s.dur)
@shot('C09','c09-0.08')
def _(s):
    s.plate('yard_wide'); r,T=rteam(s,emo='shock'); mob(s,50,x0=1.2,x1=8,y0=5); y=s.actor('tum',(2.3,3.0,0),yaw=-20,emo='curious',look='rhea'); D=s.dur; a0,a1=s.T('c09:jhaadu'),s.T('c09.end')+.12; u=lambda t:clamp((t-a0+.1)/(a1-a0))
    stick(s,0,2.9,lambda t:12*math.sin(t*20)*(0<u(t)<1),lambda t:abs(math.sin(u(t)*math.pi*4))*.3,'mid',xf=lambda t:lerp(-1.6,1.55,u(t))); r.do(a0+.1,look=(.6,0),emo='shock',yaw=60,R=(16,-4,42,'open',0),dur=.25); r.do(a1,emo='angry',pose='rest',dur=.2); y.do(a1-.1,emo='happy',R=(20,-4,24,'open',0),dur=.2)
    [s.sfx(a0+(i+.6)*(a1-a0)/4,'pop',-6) for i in range(4)]; ap(s,0,-1.0,3.0,.85,2.0); ap(s,a0,.4,3.0,.9,1.8,dur=a1-a0+.1); s.sfx(a1,'crowd_cheer',-7)
