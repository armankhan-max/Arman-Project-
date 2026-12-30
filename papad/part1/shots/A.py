import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def leaning(s,X=-1.35,Y=3.4,n=3):
    """the doors that already came off this morning, leaning on the wall"""
    def f(c,t):
        x,y,p=pk(s,X,Y)
        for i in range(n):
            c.save(); c.translate(x+i*p*.17,y+i*4); c.rotate(-5-i*2.5); k=p/62.; c.scale(k*.5,k*.5); R(c,-30,-128,60,128,2.5,['5b7fc4','c9604a','e0a33c'][i],2.2); [R(c,-20,a,40,44,2,mix(['5b7fc4','c9604a','e0a33c'][i],'141426',.2),1.2) for a in(-116,-58)]; c.drawCircle(22,-62,4,fill('ffcf5a')); c.drawCircle(22,-62,4,stroke(INK,1.6)); c.restore()
    s.prop(f,'back')
@shot('A01',0)
def _(s):
    s.plate('hall_door'); leaning(s); t0=.30
    y=s.actor('tum',(-.75,1.95,0),yaw=-24,emo='neutral',look=(-.4,-.2),R=(16,-24,30,'grip',0)); y.hold(0,'R',doorp(s=.98))
    y.do(t0,dur=.12,ease='snap',R=(20,-15,32,'grip',4),lean=-7,emo='shock'); y.do(t0+.35,dur=.35,lean=0,R=(19,-18,32,'grip',0)); y.do(1.35,look='cam',emo='nervous',dur=.2,hroll=4); y.do('a01:haath',emo='shy',look=(-.5,-.5),L=(12,34,-2,'claw',0)); y.wob('a01:haath','a01.end','wristL',0,4) if 0 else None
    h=y.point('handR',t0); s.prop(lambda c,t:(chips(c,h[0]-60,h[1]-150,t-t0,1.4,18),dust(c,h[0]-40,h[1]+260,t-t0,80,10,'fff3df')),'front')
    s.shake(t0,16,.35); s.sfx(t0-.02,'thud_glass',1); s.sfx(t0-.12,'door_creak',-6)
    ap(s,0,-.75,1.95,.95,1.5); ap(s,t0+.15,-.75,1.95,.9,1.28,dur=.4,ease='back'); ap(s,.9,-.7,2.2,.92,1.2,dur=2.6,ease='lin')
@shot('A02','a02-0.10')
def _(s):
    k=cu(s,'hall_cu','kaka',yaw=-16,emo='dry',look=(-.6,.1),R=(16,0,28,'grip',-20)); k.hold(0,'R',PR.screwdriver); k.do('a02:abhi',look=(-.3,-.6),dur=.2); k.do('a02:lagaya',look=(-.7,.1),emo='sad',dur=.2,hpitch=4); k.wob(0,.35,'wristR',0,4) if 0 else None
@shot('A03','a03-0.08')
def _(s):
    y=cu(s,'hall_cu','tum',x=1080,yaw=26,emo='nervous',look=(.6,.1),R=(26,-20,20,'grip',0)); y.hold(0,'R',doorp(s=.95)); y.do('a03:School',emo='warm',dur=.2,look=(.2,.8),L=(20,6,22,'open',-20)); y.do('a03:hai',look=(.6,.1),hroll=5)
@shot('A04','a04-0.08')
def _(s):
    k=cu(s,'hall_cu','kaka',yaw=-12,emo='dry',look=(-.6,.1),R=(10,-26,24,'grip',10),z0=1.3,z1=1.55,cy=.40); k.hold(0,'R',PR.screwdriver); k.do('a04:mahine',lid=.6,dur=.15); k.do('a04.end',look='cam',dur=.12)
@shot('A05','a05-0.12')
def _(s):
    s.plate('hall_wide')
    r=s.actor('rhea',(.45,5.2,0),yaw=-10,emo='smug',look='tum'); r.walk(0,.8,(.25,3.1,0),turn=-34); f=[s.actor(n,(.45+dx,6+dy,0),cast=crowd_look(sd),yaw=-15,emo='grin',look='tum') for (n,sd),dx,dy in zip(RTEAM[:2],(.55,-.35),(0,.3))]
    f[0].walk(0,.95,(.95,3.9,0),turn=-30); f[1].walk(0,1.0,(-.15,4.3,0),turn=-20); y=s.actor('tum',(-.85,2.5,0),yaw=48,emo='nervous',look='rhea',R=(16,-22,24,'grip',0)); y.hold(0,'R',doorp(s=.95))
    r.do('a05:Tujhse',pose='pointR',emo='laugh',dur=.25); [a.laugh('a05:Tujhse',9) or a.do('a05:darwaza',emo='laugh',pose='hidemouth') for a in f]; y.do('a05:Tujhse',emo='ashamed',lean=5,dur=.3)
    ap(s,0,-.1,3.2,1.05,1.55); ap(s,0,-.2,3.0,1.08,1.85,dur=s.dur,ease='smooth'); s.sfx('a05:darwaza','crowd_laugh',-6); s.sfx(0,'footsteps_walk',-6)
@shot('A06','a06-0.08')
def _(s):
    s.plate('hall_wide'); y=s.actor('tum',(0,1.75,0),yaw=6,emo='sad',look='down',R=(12,-22,24,'grip',0)); y.hold(0,'R',doorp(s=.9))
    for i,(X,Y,sd,yw) in enumerate(((-1.15,2.7,21,50),(1.0,2.6,22,-48),(-.8,4.0,23,30),(.75,4.2,24,-30),(1.25,3.3,25,-50))): a=s.actor(f'c{i}',(X,Y,0),cast=crowd_look(sd),yaw=yw,emo='laugh',look='tum',pose=['pointR','hidemouth','rest','pointR','tummy'][i]); a.laugh(0,9,1); a.jump(.3+i*.17,.05,.3)
    y.do('a06:papad',emo='hurt',look='cam',dur=.2); ap(s,0,0,1.9,1.2,1.75); ap(s,0,0,1.8,1.25,2.25,dur=s.dur); s.sfx(0,'crowd_laugh',-3)
@shot('A06b','a06:Haath-0.05')
def _(s):
    s.plate('hall_cu',blur=9,fg=False); k=s.T('a06:toot')-.02
    a=s.actor('tum',px=(560,1330),ppm=900,yaw=84,emo='curious',look=(.8,-.1),R=(2,-6,44,'point',0),shadow=0,layer=0); a.do(k-.32,dur=.3,at=(0,0,0)) if 0 else None
    s.prop(lambda c,t:(c.translate(1320,560),c.rotate(4*math.sin(t*3)),papad(c,clamp((t-k)/.5) if t>k else 0,11)),'mid'); a.do(k-.25,dur=.22,ease='snap',R=(0,-4,52,'point',0),lean=8)
    s.prop(lambda c,t:chips(c,1320,560,t-k,2,22,('f3d38a','e0b45c')),'front'); s.shake(k,9,.3); s.sfx(k-.03,'seam_rip',0); s.sfx(k,'crinkle3',3); s.cam(0,.47,.42,1.25); s.cam(k,.55,.44,1.42,dur=.2,ease='back'); a.do(k+.1,emo='shock',dur=.1)
@shot('A07','a07-0.12')
def _(s):
    s.plate('hall_wide'); k=s.T('a07.end')-.22; L=.42
    y=s.actor('tum',(-.55,2.5,0),yaw=62,emo='curious',look='rhea'); r=s.actor('rhea',(1.15,3.0,0),yaw=-80,emo='angry',look='tum'); r.walk(.05,k,(.05,2.55,0),run=True,turn=-84); r.do(k-.2,dur=.18,pose='pushR',ease='snap',lean=14)
    r.do(k+.05,dur=.55,ease='out',at=(1.25,2.75,0),emo='shock',lean=-16,pose='wide'); r.do(k+.6,dur=.25,emo='worried',lean=4,look='down',pose='mid'); y.do(k,dur=.08,emo='neutral',look='rhea'); y.do(k+.3,emo='curious',hroll=7,dur=.25)
    p=s.project(.05,2.55,1.0); s.prop(lambda c,t:PR.burst(c,p[0]-60,p[1],t-k,r=110,n=10),'front'); q=s.project(.8,2.7,0); s.prop(lambda c,t:dust(c,q[0],q[1],t-k-.05,60,9,'ffffff'),'front')
    s.shake(k,12,.35); s.sfx(k,'money_thud',2); s.sfx(k+.05,'shoe_squeak',0); ap(s,0,.25,2.6,1.05,1.7); ap(s,k+.1,.4,2.6,1.0,1.82,dur=.4)
@shot('A08','a08-0.08')
def _(s):
    y=cu(s,'hall_cu','tum',x=1130,yaw=20,emo='nervous',look=(.6,-.05),pose='mid'); y.do('a08:Main',emo='shy',pose='clasp',dur=.25,hroll=-5); y.do('a08:aa',look=(.6,-.3))
@shot('A09','a09-0.06')
def _(s):
    s.plate('hall_wide'); X,Y=.62,2.5; k=s.T('a09:sabse'); d=s.T('a09:ladki')
    y=s.actor('tum',(-.15,2.35,0),yaw=55,emo='neutral',look=(.6,-.8),crouch=.16,lean=16,R=(16,-30,30,'open',0),L=(6,-34,30,'relax',0)); lift=lambda t:clamp((t-k)/.28)*(1-clamp((t-d-.42)/.25))
    def f(c,t): x,yy,p=pk(s,X,Y); u=back(lift(t)) if t<d else lift(t); c.save(); c.translate(x,yy-u*p*.60); c.rotate(-5*u); lockerblock(c,3,p/88.); c.restore(); c.drawOval(sk.Rect.MakeLTRB(x-p*.6,yy-p*.03,x+p*.6,yy+p*.07),fill('1c0f3c',.35,blur=5))
    s.prop(f,'back'); y.do(k-.05,dur=.28,R=(22,-17,24,'flat',-60),lean=2,crouch=0,emo='neutral',look=(.5,-.9)); y.do(k+.35,dur=.25,L=(16,-40,34,'pinch',0),lean=10,crouch=.1); y.do(d,dur=.3,L=(12,-2,30,'pinch',0),lean=0,crouch=0,look=(.1,-.2),emo='happy'); y.hold(d-.05,'L',lambda c,a,h,g:(c.rotate(-20),R(c,-1.3,-14,2.6,20,.6,'ffc23d',1.2)))
    y.do(d+.42,dur=.22,R=(14,-24,26,'open',0)); s.shake(d+.66,8,.25); s.sfx(k,'door_creak',-3); s.sfx(d+.62,'money_thud',2); ap(s,0,.25,2.4,.85,1.55); ap(s,0,.25,2.4,.95,1.8,dur=s.dur,ease='lin'); q=s.project(X,Y,0); s.prop(lambda c,t:dust(c,q[0],q[1],t-d-.64,80,9,'ffffff'),'front')
@shot('A09b','a09:Bas-0.08')
def _(s):
    y=cu(s,'hall_cu','tum',x=1150,yaw=4,emo='neutral',look='cam',L=(16,-4,28,'pinch',0),z0=1.25,z1=1.5); y.hold(0,'L',lambda c,a,h,g:(c.rotate(-20),R(c,-1.3,-14,2.6,20,.6,'ffc23d',1.2))); y.do('a09:tumhe',emo='curious',hroll=8,dur=.25); y.do('a09:bataayi',pose='shrug',emo='warm',dur=.25); y.do('a09:nahi',look=(.7,.2),dur=.2)
