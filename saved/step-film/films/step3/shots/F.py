import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from D import upcu,lockfeet
CX,CY=.0,-2.7
def sitme(s,at=(-.25,CY),yaw=52,hyaw=-8,emo='tired',look=(.5,.3),**k):
    y=me(s,(at[0],at[1],0),yaw=yaw,emo=emo,look=look,sit=.12,sitting=1,order=5,bndl=.83,**k); floorpose(y,-9,'sit'); y.do(-5,dur=.01,hyaw=hyaw,seat=.10,fwd=34,lean=2,R=(12,-36,-6,'flat',0),L=(4,-32,20,'relax',0),wet=.8); return y
@shot('F01','f01-0.10')
def _(s):   # I'm sorry
    z=pcu(s,'zoe','elm_rev',yaw=-10,emo='worried',look=(-.2,-.5),z0=1.3,z1=1.42,cy=.48); D=s.dur; z.do(-1,dur=.01,browh=3,hpitch=5); z.mcap=.7; [s.prop(tearp(z,g,t0,sp=.8),'front') for g,t0 in((1,-.6),(-1,-.2))]; z.wob(0,D+.1,'sh',4,2.6)
@shot('F02','f02-0.10')
def _(s):   # tears and rain
    z=pcu(s,'zoe','elm_rev',yaw=-4,emo='worried',look=(0,-.6),y=1960,ppm=1080,z0=1.36,z1=1.62,cy=.47,rn=200); mq(z); D=s.dur; z.do(-1,dur=.01,lid=.35,browh=3,hpitch=5); [s.prop(tearp(z,g,t0,sp=.75,big=1.2),'front') for g,t0 in((1,-.3),(-1,.1),(1,.8),(-1,1.2),(1,1.8),(-1,2.2))]; z.wob(0,D+.1,'sh',6,2.3); splashes(s,[(q,bpx(z,'head',(x,22,12)),1.2,9,-90,75) for q,x in((.3,-10),(.9,8),(1.5,-3),(2.0,12))],'front','cfe6ff',1.); s.sfx(.2,'breath',2); s.sfx(1.1,'gulp',0); s.sfx(1.7,'drip2',2)
@shot('F03','f03-0.10')
def _(s):   # I didn't believe you
    elm(s,'side',140,.5,cx=0,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; y=lying(s,'tired',look=(-.3,.1)); z=zo(s,(-.05,-2.2,0),yaw=20,hyaw=6,emo='worried',look=(.5,-.6),order=3,sit=.36,sitting=1); floorpose(z,-1,'kneel'); z.do(-.5,dur=.01,hyaw=4,lean=20,R=(10,-22,26,'open',0),L=(2,-20,26,'open',0)); z.mcap=.7; k=W0("f03:believe")-.1; z.do(k,dur=.25,R=(-13,-16,17,'flat',0),hroll=-6,browh=3); cm(s,0,.15,CY,.62,2.3); cm(s,.02,.25,CY,.66,2.75,dur=D)
@shot('F03b',"f03:I'm#2-0.10")
def _(s):   # I stayed quiet
    z=pcu(s,'zoe','elm_rev',yaw=-14,emo='worried',look=(-.2,-.5),z0=1.24,z1=1.46,cy=.48); W0=s.T; D=s.dur; z.mcap=.65; z.do(-1,dur=.01,browh=3,hpitch=5); k=W0('f03:quiet')-.1; z.do(k,dur=.25,look=(-.1,-1.),lid=.45,hpitch=12); [s.prop(tearp(z,g,t0,sp=.8,big=1.1),'front') for g,t0 in((1,-.2),(-1,.4),(1,1.2))]; z.wob(0,D+.1,'sh',5,2.2); s.sfx(D-.35,'breath',0)
@shot('F04','f04-0.10')
def _(s):   # click, open
    W0=s.T; D=s.dur; k=W0('f04:clicks')+.02; y=lockfeet(s,topen=k); y.do(k,dur=.05,bndl=.83); arcs(s,bpx(y,'anR',(0,-4,3)),0,k,.9); rings(s,y,k,GRN,4,1.3); y.do(k+.3,dur=.3,fRf=8,fRu=8); an=bpx(y,'anR',(4,6,3))(0); s.sfx(k,'metalsnap',5); s.sfx(k+.05,'clang',-2); s.sfx(k+.06,'beep',4); s.shake(k,9,.2); s.cam(0,an[0],an[1]-60,1.75); s.cam(k,an[0],an[1]-60,1.5,dur=.15); s.cam(k+.16,an[0],an[1]-60,1.62,dur=D)
@shot('F04b','f04:Twenty-0.12')
def _(s):   # twenty green lights
    s.plate('elm_low',blur=12,fg=False); D=s.dur; n=lambda t:min(20,int(max(0,t-.02)/.032)); s.prop(lambda c,t:(c.save(),c.translate(960,590),c.scale(1.1,1.1),counter(c,n(t)/24,t,max(0,1-abs(t-.7)/.2),.9,hot=GRN),c.restore()),'screen'); rain3(s,70,.45,far=0); [s.sfx(.05+i*.09,'beep',-9+i*.6) for i in range(7)]; s.sfx(.68,'coin_ding',2); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.2,dur=D,ease='lin')
@shot('F05','f05-0.10')
def _(s):   # sit up
    elm(s,'side',140,.5,cx=0,cy=CY,w=3,d=1.); D=s.dur; W0=s.T; y=sitme(s); y.do(-.9,dur=.01,lean=-70,hpitch=10); y.do(.05,dur=.75,lean=4,hpitch=2); y.do(.05,dur=.3,R=(14,-30,-14,'flat',0)); z=zo(s,(.75,-2.2,0),yaw=-50,hyaw=4,emo='worried',look=(-.5,-.2),order=3,sit=.36,sitting=1); floorpose(z,-1,'kneel'); mq(z); z.do(-.5,dur=.01,lean=16,R=(6,-24,22,'open',0),L=(2,-24,22,'open',0)); drips(s,[bpx(y,'wrL'),bpx(y,'head',(-20,-10,0)),bpx(y,'head',(14,-22,8))],.2,D,.18,None,'mid',.010,3,'cfe6ff'); s.sfx(.1,'sigh_cloth',2); s.sfx(.4,'drip2',2); s.sfx(.6,'splash',-10); cm(s,0,.2,CY,.62,2.1); cm(s,.02,.2,CY,.70,2.35,dur=D)
@shot('F05b','f05:wipe-0.12')
def _(s):   # wipe
    y=ycu(s,'elm_side',yaw=12,emo='tired',look=(.1,-.2),bndl=.83,z0=1.2,z1=1.3,cy=.49); D=s.dur; y.do(-1,dur=.01,lid=.5,R=(-10,10,24,'fist',0)); y.do(.02,dur=.22,R=(-6,24,22,'fist',0),lid=1,hroll=-6); y.do(.35,dur=.35,R=(-26,22,22,'fist',0),hroll=6); y.do(.85,dur=.25,R=(4,-24,18,'relax',0),lid=0,hroll=0); wsp(s,.55,PW*.40,560,700,1.6,12); s.sfx(.1,'sigh_cloth',3); s.sfx(.5,'sigh_cloth',-2)
@shot('F05c','f05:and-0.10')
def _(s):   # eye to eye
    elm(s,'side',140,.5,cx=.3,cy=CY,w=3,d=1.); D=s.dur; y=sitme(s,yaw=60,hyaw=-4,emo='blank',look=(.6,.1)); y.do(-1,dur=.01,smile=-.2); y.do(.1,dur=.3,hyaw=4,look=(.8,.15)); z=zo(s,(.75,-2.3,0),yaw=-56,hyaw=2,emo='worried',look=(-.6,0),order=3,sit=.36,sitting=1); floorpose(z,-1,'kneel'); mq(z); z.do(-.5,dur=.01,lean=12,R=(6,-26,20,'relax',0),L=(2,-26,20,'relax',0)); z.do(.9,dur=.4,look=(-.4,-.7),hpitch=8); cm(s,0,.25,CY,.75,2.8); cm(s,.02,.25,CY,.78,3.2,dur=D)
@shot('F06','f06-0.10')
def _(s):   # up at Tessa
    s.plate('elm_rev',blur=5,fg=False); rain3(s,150,.55); D=s.dur; t_=te(s,px=(PW/2,1330),ppm=760,yaw=-6,emo='worried',look=(-.1,-.7),order=4); t_.do(-1,dur=.01,sh=6,R=(-8,-22,18,'grip',0),L=(-8,-22,18,'grip',0),hpitch=8); t_.tremble(0,D+.2,.4); drips(s,[bpx(t_,b,(0,-6,6)) for b in('wrR','head','knL')],0,D,.25,None,'mid',.011,3,'cfe6ff'); s.cam(0,.5,.80,1.5); s.cam(.02,.5,.42,1.4,dur=.75); s.cam(.8,.5,.41,1.5,dur=D)
@shot('F06b','f06:who-0.10')
def _(s):   # the glass breaks inside her eyes
    t_=pcu(s,'tessa','elm_rev',yaw=0,emo='shock',look=(-.5,-.5),z0=1.4,z1=1.7,cy=.46); W0=s.T; D=s.dur; mq(t_); k=W0('f06:finally')-.05; t_.do(k,dur=.3,look=(.4,-.5)); t_.do(k+.5,dur=.3,look=(0,-.35),emo='worried'); mq(t_,k+.5); s.prop(tearp(t_,1,k+.6,sp=.8),'front'); s.prop(lambda c,t:[(lambda b,u:PR.sparkle(c,b[0]+g*6,b[1]-10,46*math.sin(math.pi*u),1,'ffffff') if 0<u<1 else None)(bpx(t_,'head',(g*9,3,26))(t),(t-k-.1)/.6) for g in(-1,1)],'front'); s.sfx(k,'magic_shimmer',-12); s.sfx(k+.6,'drip1',1)
@shot('F06c','f06:real-0.10')
def _(s):   # what she sees
    elm(s,'side',140,.5,cx=.6,cy=CY,w=4,d=1.); D=s.dur; W0=s.T; y=sitme(s,at=(-.5,CY),emo='tired',look=(.7,.4)); y.do(-1,dur=.01,smile=-.2); z=zo(s,(.55,-2.2,0),yaw=-50,emo='worried',look=(-.4,-.6),order=3,sit=.36,sitting=1); floorpose(z,-1,'kneel'); mq(z); z.do(-.5,dur=.01,lean=14,R=(6,-24,22,'open',0),L=(2,-24,22,'open',0)); l=li(s,(-1.9,.9,0),yaw=40,emo='worried',look=(.5,-.3),order=2,pack=1); l.do(-1,dur=.01,R=(-8,-20,18,'grip',0),L=(-8,-20,18,'grip',0)); s.prop(lambda c,t:(lambda q:(c.save(),c.translate(q[0],q[1]),c.scale(q[2]/100,q[2]/100),c.drawOval(sk.Rect.MakeLTRB(-24,-4,24,6),fill('1c0f3c',.35)),groundbag(c,.95,0,-8),c.restore()))(pk(s,1.5,-2.45,0)),'mid'); s.prop(lambda c,t:c.drawRect(SCREEN,fill('fff0c8',.10*smooth(t/D))),'screen'); cm(s,0,-1.7,.6,.6,2.9); cm(s,.05,-.4,CY,.65,2.5,dur=D*.45); cm(s,.05+D*.5,.7,CY,.65,2.2,dur=D*.45)
@shot('F07','f07-0.10')
def _(s):   # no smile
    y=ycu(s,'elm_side',yaw=0,emo='blank',look=(.1,0),bndl=.83,z0=1.3,z1=1.52,cy=.47); y.do(-1,dur=.01,smile=-.15,lid=.18); s.blinks=[.9]; y.do(.9,dur=.4,look=(0,-.3)); s.sfx(.3,'heartbeat',1)
@shot('F07b','f07:You#2-0.10')
def _(s):   # a hand that stays in the air
    elm(s,'side',140,.5,cx=.3,cy=CY,w=3,d=1.); W0=s.T; D=s.dur; k=.12; f_=W0('f07:instantly')+.1; y=sitme(s,yaw=56,hyaw=4,emo='blank',look=(.7,-.2)); y.do(-1,dur=.01,smile=-.2); z=zo(s,(.80,-2.3,0),yaw=-56,emo='worried',look=(-.6,0),order=6,sit=.36,sitting=1); floorpose(z,-1,'kneel'); mq(z); z.do(-.5,dur=.01,lean=12,R=(2,-24,20,'open',0),L=(2,-24,20,'relax',0)); z.do(k,dur=.4,R=(2,-12,42,'open',0)); y.do(f_,dur=.35,hyaw=-46,look=(-.7,-.3)); z.do(f_+.5,dur=.5,R=(4,-28,18,'relax',0),look=(-.2,-.9),hpitch=12); s.sfx(k,'sigh_cloth',-3); s.sfx(f_,'sigh_cloth',-1); cm(s,0,.28,CY,.72,2.7); cm(s,.02,.28,CY,.74,3.05,dur=D)
@shot('F08','f08-0.10')
def _(s):   # a bill is too small for a crack like this
    s.plate('elm_top',blur=2,fg=False); W0=s.T; D=s.dur; k=W0('f08:twenty')-.10; q_=W0('f08:fix')-.1; rain3(s,90,.45,0,-2.7)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('3b4163',.55)),'back')
    def cr(c,t):
        u=smooth(t/.7); R_=random.Random(8); P_=[(PW*(-.05+1.1*i/16),PH*(.50+.10*math.sin(i*1.7)+R_.uniform(-.05,.05))) for i in range(17)]; W_=[R_.uniform(26,60)+40*math.sin(math.pi*i/16) for i in range(17)]; m=max(2,int(1+u*16)+1); up=[(x,y-w) for (x,y),w in zip(P_[:m],W_)]; dn=[(x,y+w) for (x,y),w in zip(P_[:m],W_)][::-1]; p=poly(up+dn); c.drawPath(p,stroke('6d7599',26)); c.drawPath(p,stroke(INK,12)); c.drawPath(p,fill('0e0830')); [c.drawPath(poly([P_[i],(P_[i][0]+R_.uniform(-90,90),P_[i][1]+R_.choice((-1,1))*R_.uniform(140,300))],False),stroke('0e0830',9)) for i in range(2,m-1,3)]
    s.prop(cr,'back'); s.prop(lambda c,t:(lambda u,v:(c.save(),c.translate(PW*.5,PH*.48-500*(1-u)*(1-u)+30*v),c.rotate(14*(1-u)*math.sin(t*9)+7*v),crumple(c,20,430,3,1.,9),c.restore()) if t>k else None)(clamp((t-k)/.4),smooth((t-q_)/.4)),'mid'); s.sfx(.05,'crack2',2); s.sfx(k+.35,'crinkle3',0); s.sfx(k+.38,'pop',-6); s.cam(0,.5,.5,1.35); s.cam(.02,.5,.5,1.04,dur=D)
