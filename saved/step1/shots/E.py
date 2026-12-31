import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
def gang(s,look=(-.6,-.1),emo=('curious','warm','happy'),pose=('hips','pockets','clasp')):
    z=zoe(s,(.35,.15,0),yaw=-42,look=look,emo=emo[0],pose=pose[0],order=6); n=s.actor('noah',(1.02,.55,0),cast=LOOKS['cap'],yaw=-40,look=look,emo=emo[1],pose=pose[1],speaker='N',order=4) if 0 else s.actor('noah',(1.05,.45,0),yaw=-42,look=look,emo=emo[1],pose=pose[1],speaker='NOBODY',order=4); m=s.actor('maya',(-1.75,.35,0),yaw=52,look=(-look[0],look[1]),emo=emo[2],pose=pose[2],speaker='NOBODY',order=4); [idle(a,i,s.dur) for i,a in enumerate((z,n,m))]; return z,n,m
@shot('E01','e01-0.12')
def _(s):   # once she tried to tell them
    s.plate('court_mid'); s.cx0=-.4; W0=s.T; D=s.dur; x=W0('e01:explain')-.12; y=you(s,(-.65,.2,0),yaw=30,emo='nervous',look=(.7,0),order=5,bndl=.6); g=gang(s); y.do(.15,dur=.25,R=(14,-8,30,'open',0),L=(14,-10,28,'open',0)); y.do(x,dur=.2,R=(6,-26,34,'point',60),look=(.1,-.8),emo='worried'); y.do(x+.5,dur=.2,R=(16,-6,28,'open',-30),look=(.7,0)); y.do(x+.85,dur=.2,look=(-.7,0))
    for i,a in enumerate(g): a.do(x+.12+.07*i,dur=.2,look=((-.6,-.7),(-.6,-.7),(.6,-.7))[i])
    leaves(s,8,4); s.sfx(0,'birds_day',-4); s.sfx(.15,'sigh_cloth',-3); cm(s,0,-.35,.2,.88,1.35); cm(s,.02,-.35,.2,.88,1.55,dur=D,ease='lin')
@shot('E02','e02-0.12')
def _(s):   # the pant leg goes up
    W0=s.T; D=s.dur; l=W0('e02:lifted')-.05; e=W0('e02:leg'); y=feetcu(s,'court_wide',x=1120,y=1130,ppm=1900,blur=9,yaw=26,bnd=0,bndl=.6); y.do(l+.10,dur=.01,bnd=1); y.do(l,dur=e-l+.25,ease='smooth',roll=1); PT=lambda t:bpx(y,'anR',(lerp(2,3,y.tr['roll'].at(t)),lerp(4,25,y.tr['roll'].at(t)),9))(t)
    s.prop(lambda c,t:(lambda q,u:bighand(c,s.getlight(t),q[0]+30+260*(1-u),q[1]-10-420*(1-u),14.5,118,'pinch','R'))(PT(t),smooth(t/.22)),'mid')
    s.prop(lambda c,t:(lambda q,u:PR.sparkle(c,q[0]+90,q[1]-24,90*math.sin(math.pi*u),1,'ffffff') if 0<u<1 else None)(bpx(y,'anR',(0,5,6))(t),(t-e-.12)/.5),'mid'); beep(s,y,e+.35,3,R=.8); s.sfx(l,'sigh_cloth',5); s.sfx(e+.1,'magic_shimmer',-6); s.cam(0,.48,.66,1.30); s.cam(.02,.48,.70,1.62,dur=D,ease='lin')
@shot('E02b','e02:showed-0.10')
def _(s):   # three faces looking down at it
    s.plate('court_cu'); W0=s.T; D=s.dur; b=W0('e02:silver'); z=zoe(s,px=(1180,1900),ppm=900,yaw=-4,emo='curious',look=(0,-.8),order=5); n=s.actor('noah',px=(1660,1880),ppm=860,yaw=-22,emo='curious',look=(-.3,-.8),speaker='NOBODY',order=4); m=s.actor('maya',px=(700,1910),ppm=860,yaw=22,emo='curious',look=(.3,-.8),speaker='NOBODY',order=4)
    for i,a in enumerate((m,z,n)): a.do(-1,dur=.01,hpitch=8); a.do(.05+.1*i,dur=.45,lean=9,hpitch=12); a.do(b-.05+.08*i,dur=.2,emo='wow',look=(.2*(1-i),-.9)); a.do(b+.55+.1*i,dur=.3,look=((.8,0),(-.7,.0),(-.8,0))[i],emo=('curious','suspicious','smug')[i],hpitch=0)
    s.prop(lambda c,t:glow(c,1152,1400,820,'5dff9a',.34*(max(0,1-((t-b)%.62)/.4) if t>b else .12)),'top'); s.sfx(b,'beep',-1); s.sfx(b+.62,'beep',-3); s.cam(0,.5,.50,1.10); s.cam(.02,.5,.50,1.24,dur=D,ease='lin')
@shot('E03','e03-0.08')
def _(s):   # they laughed
    s.plate('court_mid'); W0=s.T; D=s.dur; k=W0('e03:laughed')-.04; y=you(s,(-.65,.2,0),yaw=12,emo='worried',look=(.6,0),order=5,roll=1,bndl=.6); y.touch(-1,'R',lambda t:y.bone('knR',t,(-3,0,7)),.01,'pinch'); y.do(-1,dur=.01,lean=9); y.do(k+.12,dur=.15,emo='hurt',look=(-.6,0)); y.do(k+.5,dur=.2,emo='ashamed',look=(0,-.8))
    for i,a in enumerate(gang(s,emo=('grin',)*3)): a.do(k-.03+.05*i,dur=.12,emo='laugh',mopen=.8); a.mcap=.95; a.laugh(k,D+.3,1.6); a.do(k+.05,dur=.2,lean=(14,-12,12)[i],pose=('tummy','rest','hidemouth')[i]); (a.do(k+.05,dur=.2,L=(12,-4,40,'point',0)) if i==1 else None)
    s.cx0=-.4; leaves(s,5,4); s.sfx(k-.05,'crowd_laugh',7); s.shake(k,7,.4); cm(s,0,-.35,.2,.90,1.45); cm(s,.02,-.35,.2,.92,1.66,dur=D,ease='lin')
@shot('E04','e04-0.10')
def _(s):   # now she is a clip on somebody's phone
    s.plate('court_mid'); W0=s.T; D=s.dur; f=W0('e04:fake')-.1; y=you(s,(-.55,.2,0),yaw=8,emo='ashamed',look=(.2,-.4),order=5,roll=1,bndl=.6); y.do(-1,dur=.01,pose='mid'); y.do(.5,dur=.2,look='cam',emo='worried'); y.do(f+.7,dur=.25,R=(-13,20,26,'open',0),L=(-10,18,28,'open',0),emo='closed'); 
    z=zoe(s,(.25,.05,0),yaw=-50,emo='laugh',look=(-.5,-.8),order=6); z.mcap=.8; z.do(-1,dur=.01,crouch=.30,lean=20); z.touch(f-.2,'R',lambda t:y.bone('anR',t,(9,5,8)),.2,'point'); z.wob(f,f+.7,'side',2.5,5); z.laugh(0,D,1.); [s.sfx(f+.02+.2*i,'clink',-3) for i in range(3)]; flashb(y,f+.05,.3); n=s.actor('noah',(.95,.5,0),yaw=-40,emo='laugh',look=(-.5,0),speaker='NOBODY',order=3); n.mcap=.8; n.laugh(0,D,1.2); n.do(.4,dur=.2,pose='pointR')
    phframe(s,like=lambda t:2+7*clamp(t/D)); frec(s); s.sfx(0,'shutter',2); s.sfx(.05,'crowd_laugh',-1); [s.sfx(.6+.25*i,'pop',-6) for i in range(6)]; cm(s,0,-.15,.2,.78,1.45); cm(s,W0('e04:attention')-.1,-.45,.2,.95,2.0,dur=.3,ease='out')
@shot('E05','e05-0.12')
def _(s):   # a beep for an audience of one
    s.plate('oak_midc'); W0=s.T; D=s.dur; b=W0('e05:beep')-.04; y=you(s,(.35,.55,0),yaw=10,emo='bored',look=(.4,0),order=6,pack=1,bndl=.45); 
    q=[s.actor(f'o{i}',(x,yy,0),cast=crowd_look(sd),yaw=yw,emo=e,speaker='NOBODY',look=lk,pose=pz,order=2) for i,(x,yy,sd,yw,e,lk,pz) in enumerate(((-1.25,.95,34,38,'happy',(.6,0),'clasp'),(-.45,1.05,52,-38,'warm',(-.6,0),'hips'),(1.2,1.05,21,36,'warm',(.6,0),'pockets'),(1.95,.95,63,-38,'happy',(-.6,0),'clasp')))]; [idle(a,i,D) for i,a in enumerate(q)]
    for i,tt in enumerate((b,b+.30,W0('e05:except')+.05)):
        beep(s,y,tt,6 if i<2 else 3,low=0,R=5.2); y.do(tt,dur=.07,emo='hurt',lid=.9,sh=5)
    y.do(b+.02,dur=.14,R=(3,18,6,'flat',0),L=(3,18,6,'flat',0)); y.do(W0('e05:you'),dur=.2,emo='dry',look='cam'); s.sfx(0,'crowd_murmur',-5); s.shake(b,5,.5); cm(s,0,.35,.6,.86,1.28); cm(s,.02,.35,.6,.86,1.50,dur=D,ease='lin')
@shot('E06','e06-0.10')
def _(s):   # everybody else's afternoon
    s.plate('nook_wide'); W0=s.T; D=s.dur
    a=s.actor('u1',(-.62,1.0,0),cast=crowd_look(34),sit=.45,yaw=52,emo='closed',speaker='NOBODY',order=1); a.do(-1,dur=.01,R=(-6,8,28,'grip',0),smile=.8); a.hold(-1,'R',lambda c,a=None,h=None,ang=0:boba(c,0,.9)); b=s.actor('u2',(1.32,1.0,0),cast=crowd_look(63),sit=.45,yaw=-52,emo='grin',look=(-.3,-.5),speaker='NOBODY',order=1,pose='phone'); b.hold(-1,'R',phonep(.95)); idle(a,1,D); idle(b,2,D)
    c_=s.actor('u3',(-2.6,.5,0),cast=crowd_look(21),yaw=78,emo='happy',speaker='NOBODY',order=8,pack=1); c_.walk(-.2,D+.3,(-.55,.5,0)); c_.layer=1; s.sfx(0,'cafeteria_ambience',-4); s.sfx(.3,'slurp',-2); cm(s,0,.2,1,.80,1.35); cm(s,.02,.25,1,.80,1.55,dur=D,ease='lin')
@shot('E06b','e06:shock-0.12')
def _(s):   # and hers
    s.plate('oak_midc'); W0=s.T; D=s.dur; k=.12; e=W0('e06:account')+.28; u=W0('e06:you'); y=you(s,(.35,.45,0),yaw=8,emo='bored',look=(.3,0),order=6,pack=0,bndl=.45)
    for i,(x,yy,sd,yw) in enumerate(((-1.35,1.25,45,40),(-.65,1.3,14,-40),(1.75,1.2,52,-30))): idle(s.actor(f'o{i}',(x,yy,0),cast=crowd_look(sd),yaw=yw,emo='happy',speaker='NOBODY',pose=('clasp','hips','phone')[i],look=(.5 if yw>0 else -.5,-.1),order=1),i,D)
    y.do(k,dur=.06,emo='scared',R=(30,16,4,'open',0),L=(30,16,4,'open',0),lift=.10,teeth=1,mopen=.6,bndf=1); y.mcap=.8; n=int((e-k)/.07)
    for i in range(n): t=k+i*.07; y.do(t,dur=.03,side=5*(-1)**i,hroll=9*(-1)**(i//2),wind=3*(-1)**i,fRf=9*(-1)**i,fLf=-9*(-1)**i)
    y.do(e,dur=.12,lift=0,side=0,hroll=0,wind=0,fRf=0,fLf=0,mopen=0,teeth=0,emo='tired',pose='rest',bndf=0); y.do(u,dur=.2,emo='dry',look='cam')
    def bolts(c,t):
        if not k<t<e: return
        q=random.Random(int(t*18)); x,yy,p=bpx(y,'chest',(0,-10,8))(t)
        c.drawOval(sk.Rect.MakeLTRB(x-p*.75,yy-p*.95,x+p*.75,yy+p*.95),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,yy),p*.95,[fill('7fe0ff',.45).getColor(),fill('7fe0ff',0).getColor()],[0,1])))
        for j in range(7):
            a=q.uniform(0,6.28); r=p*q.uniform(.30,.42); P_=[(x+math.cos(a)*r,yy+math.sin(a)*r*1.6)]
            for m in range(5): a+=q.uniform(-.5,.5); r+=p*.10; P_.append((x+math.cos(a)*r+q.uniform(-14,14),yy+math.sin(a)*r*1.3+q.uniform(-14,14)))
            c.drawPath(poly(P_,False),stroke(INK,17)); c.drawPath(poly(P_,False),stroke('fff27a' if j%2 else '9ff0ff',9)); c.drawPath(poly(P_,False),stroke('ffffff',3))
    s.prop(bolts,'mid'); s.prop(lambda c,t:c.drawRect(SCREEN,fill('bfeaff',.30 if int(t*18)%3==0 else 0)) if k<t<e else None,'screen')
    for i in range(6): fee(s,y,k+.35+i*.13,d=.40,w=26,snd=-5,flash=0,hop=80)
    for i in range(3): s.prop(lambda c,t,i=i:(lambda v,b:c.drawCircle(b[0]+(i-1)*40+22*math.sin(v*6+i),b[1]-120*v,16+30*v,fill('8f93b8',.55*(1-v))) if 0<v<1 else None)((t-e-.12*i)/1.0,bpx(y,'head',(0,24,0))(t)),'mid')
    s.sfx(k,'zap',9); s.sfx(k+.30,'zap',7); s.sfx(k+.62,'zap',6); s.sfx(e,'steamhiss',-3); s.sfx(e,'thump',0); s.shake(k,16,1.); cm(s,0,.35,.5,.86,1.45); cm(s,k,.35,.5,.90,1.75,dur=.12,ease='out'); cm(s,e,.35,.5,1.0,2.15,dur=.5)
