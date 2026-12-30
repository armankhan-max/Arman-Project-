import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def duel(s,gap=.62,y=2.4,**k):
    r=s.actor('rhea',(-gap,y,0),yaw=66,look='tum',**k.get('r',dict(emo='smug'))); t=s.actor('tum',(gap,y,0),yaw=-62,look='rhea',**k.get('t',dict(emo='nervous'))); return r,t
@shot('D01','d01-0.12')
def _(s):
    s.plate('yard_mid'); mob(s,40,x0=-1,x1=6,y0=6.5); r,y=duel(s,.8); r.do(.05,crouch=.12,lean=10,pose='brace',dur=.2); r.wob(0,9,'side',5,1.8); r.do('d01:pakad',R=(8,2,36,'open',0),emo='grin',dur=.15); r.do('d01:dikha',emo='laugh',R=(14,-4,30,'open',0),dur=.15); y.do('d01:pakad',emo='worried',lean=-4,dur=.2); ap(s,0,0,2.4,1.1,1.55); ap(s,0,-.1,2.4,1.15,1.85,dur=s.dur); s.sfx(0,'drums_neighbor',-9)
@shot('D02','d02-0.06')
def _(s):
    s.plate('yard_mid',blur=2); r,y=duel(s,.42,r=dict(emo='grin',R=(6,-10,30,'open',0)),t=dict(emo='neutral')); k=s.T('d02:haath'); y.do(k-.1,dur=.18,ease='snap',R=(-2,-10,42,'pinch',0)); r.do(k+.1,emo='curious',dur=.15,look=(.5,-.6)); ap(s,0,0,2.4,1.15,1.8); ap(s,k,0,2.4,1.1,2.3,dur=.25,ease='back'); s.sfx(k,'pop',0)
@shot('D02b','d02:Bas-0.05')
def _(s):   # insert: two fingers
    s.plate('yard_cu',blur=8); r=s.actor('rhea',px=(450,1690),ppm=1250,yaw=74,emo='curious',look=(.5,-.5),R=(-2,-14,44,'open',0),shadow=0); y=s.actor('tum',px=(1850,1690),ppm=1250,yaw=-74,emo='bored',look=(-.4,-.4),R=(-2,-12,46,'pinch',0),shadow=0,order=9); r.do(.2,dur=.15,shapeR=1) if 0 else None; r.tremble(.25,9,1.2); s.cam(0,.5,.52,1.45); s.cam(0,.5,.50,1.7,dur=s.dur); s.sfx('d02:do','thud_glass',-8); k=s.T('d02:do'); s.prop(lambda c,t:PR.burst(c,PW*.5,PH*.52,t-k,r=130,n=10),'front')
@shot('D03','d03-0.10')
def _(s):
    s.plate('yard_mid'); mob(s,40,x0=-1,x1=6,y0=6.5); r,y=duel(s,.43,r=dict(emo='angry',R=(-2,-8,42,'open',0)),t=dict(emo='curious',R=(-2,-10,42,'pinch',0))); r.do(.05,yaw=60,lean=-20,dur=.15,ease='snap',L=(26,6,-6,'open',0)); r.wob(0,9,'lean',8,4.5); r.wob(0,9,'bob',2.5,6); r.do('d03:Chhod#2',emo='scared',lean=-28,crouch=.15,dur=.12,ease='snap'); r.do('d03:Iske',emo='shock',look=(.4,-1),lean=-12,dur=.15); r.do('d03:gond',look='cam',emo='worried',dur=.15); y.do('d03:Iske',look='down',emo='curious',dur=.2,hpitch=10); y.do('d03:kya',look='rhea',hroll=7,dur=.15)
    q=s.project(-.55,2.4,0); s.prop(lambda c,t:[dust(c,q[0]+(-30 if i else 30),q[1],((t*3+i*.5)%1)*.9,46,7) for i in(0,1)],'front'); ap(s,0,0,2.4,1.0,1.7); ap(s,0,0,2.4,1.05,1.95,dur=s.dur); s.sfx(0,'shoe_squeak',0); s.sfx('d03:Chhod#2','shoe_squeak',2); s.shake('d03:Chhod#2',7,.3)
@shot('D04','d04-0.06')
def _(s):
    s.plate('yard_wide'); mob(s,50,x0=2.4,x1=8.5,y0=5.5); y=s.actor('tum',(1.5,2.6,0),yaw=-70,emo='bored',look='rhea',R=(-2,-10,42,'pinch',0)); C=[s.actor('rhea',(.68,2.6,0),yaw=70,emo='angry',look='tum',R=(-2,-10,44,'open',0),L=(10,-8,-34,'open',0))]
    for i,(n,sd) in enumerate(RTEAM): C.append(s.actor(n,(.02-.60*i,2.6+.02*i,0),cast=crowd_look(sd),yaw=72,emo='angry',look='rhea',R=(-6,-14,38,'grip',0),L=(-6,-18,38,'grip',0)))
    c0=s.T('d04:chheenk'); k=s.T('d04.end')+.10
    for i,a in enumerate(C): a.do(0,dur=.2,lean=-24); a.wob(0,k,'lean',7,3.2,-i*.5); a.wob(0,k,'bob',2,5,i); a.do(c0+.1,emo='worried' if i%2 else 'scared',dur=.2)
    y.do('d04:Aur',emo='curious',look='up',dur=.2); y.do(c0,emo='disgust',hpitch=-16,lean=-10,dur=.35,L=(-10,2,24,'flat',0)); y.do(k-.05,dur=.07,ease='snap',hpitch=22,lean=22,emo='closed',mopen=.8)
    for i,a in enumerate(C):
        x0=a.pos.v0[0]; x1=-2.0-.95*i; a.do(k,dur=.34,ease='out',at=((x0+x1)/2-.3,3.0+.3*i,1.5+.25*(i%3)),emo='shock',pose='wide'); a.do(k+.34,dur=.34,ease='in',at=(x1,3.4+.4*i,.12)); a.do(k,dur=.68,ease='lin',rot=-450+(180 if i%2 else 0))
    m=s.project(1.15,2.6,1.35); 
    def puff(c,t):
        if t<k: return
        u=clamp((t-k)/.6); [c.drawCircle(m[0]-u*900*(.4+.12*i),m[1]+math.sin(i*2.1)*60*u,(20+70*u)*(1-u*.6),fill('ffffff',.55*(1-u))) for i in range(7)]; [c.drawPath(poly([(m[0]-80-900*u-i*30,m[1]-110+i*36),(m[0]-300-1100*u-i*20,m[1]-120+i*40)],False),stroke('ffffff',7,.8*(1-u))) for i in range(7)]
    s.prop(puff,'front'); ap(s,0,-.4,2.6,.85,1.75); ap(s,c0,1.0,2.6,1.05,2.3,dur=.5); ap(s,k,-.6,3.0,1.2,1.35,dur=.22,ease='snap'); s.shake(k,34,.6); s.sfx(k-.03,'whoosh_fast',5); s.sfx(k,'money_thud',3); s.sfx(k+.12,'crowd_gasp',2); s.sfx(0,'shoe_squeak',-3)
@shot('D05','d04.end+0.80')
def _(s):
    y=cu(s,'yard_cu','tum',yaw=-10,emo='shy',look=(-.6,.1),R=(-10,0,24,'fist',0)); y.do('d05:Sorry',emo='nervous',dur=.12); y.do('d05:Dhool',R=(18,0,26,'open',-20),emo='shy',dur=.2); s.prop(lambda c,t:[dust(c,700+i*300,1100,t-.05*i,120,6) for i in range(5)],'front')
@shot('D06','d06-0.10')
def _(s):
    s.plate('yard_wide'); mob(s,50,x0=2.4,x1=8.5,y0=5.5,quiet='shock'); y=s.actor('tum',(1.5,2.6,0),yaw=-20,emo='nervous',look=(-.5,0)); fx,fy,fp=pk(s,-9.5*.62,13.2)
    H=[('rhea',(-2.6,3.2,.0),88),('r1',(-3.6,3.8,.0),92),('r2',(-4.6,4.6,.0),-90)]
    for n,at,ro in H: a=s.actor(n,at,cast=None if n=='rhea' else crowd_look(dict(RTEAM)[n]),yaw=0,emo='sleepclosed' if n!='rhea' else 'shock',rot=ro,pose='wide',shadow=0); a.tremble(0,9,.3)
    w=s.actor('r3',(-1.6,14.75,1.68),cast=crowd_look(12),yaw=180,rot=180,emo='shock',shadow=0,pose='rest'); w.wob(0,9,'sway',2,1.5); co=s.actor('coach',(-.2,4.6,0),yaw=20,emo='shock',look='tum',R=(-4,-2,26,'open',0)); q=s.project(-2.0,3.2,.5); s.prop(lambda c,t:stars(c,q[0]-90,q[1]-10,t,50),'front'); stick(s,2.3,3.0,lambda t:2*math.sin(t*2)); y.do('d06:koi',look='cam',emo='worried',dur=.2)
    ap(s,0,-.6,3.6,1.0,1.5); ap(s,0,-.4,3.4,1.0,1.75,dur=s.dur,ease='lin'); s.sfx(0,'wind_soft',2); s.sfx('d06:ground','cicadas_evening',-6)
@shot('D07','d07-0.06')
def _(s):
    y=cu(s,'yard_cu','tum',yaw=-6,emo='worried',look=(-.4,-.2),z0=1.2,z1=1.42); y.do('d07:deewar-0.05',look=(.9,.2),yaw=30,emo='curious',dur=.22); y.do('d07:koi',emo='suspicious',lean=8,dur=.2)
def wall(s,**k):
    s.plate('yard_wall'); m=s.actor('maa',(1.9,15.75,.98),yaw=-8,**k); return m
@shot('D07b','d07:dikhta-0.12')
def _(s):
    m=wall(s,emo='nervous',look=(-.4,-.3),R=(14,-4,26,'grip',0)); m.do(0,dur=.01,at=(1.9,15.75,-.1)); m.do(.06,dur=.3,ease='back',at=(1.9,15.75,.98)); m.hold(0,'R',lambda c,a,h,g:(c.translate(0,6),jar(0,1.05)(c))); m.do('d07:achaar',R=(20,14,26,'grip',0),dur=.2); m.do('d07:dibba',look='cam',emo='frozen',dur=.12); ap(s,0,1.9,15.5,1.75,1.5); ap(s,'d07:achaar-0.1',1.9,15.5,1.8,2.1,dur=.3,ease='back'); s.sfx(.05,'pop',-2); s.sfx('d07:achaar','thud_glass',-7)
@shot('D08','d08-0.10')
def _(s):
    m=wall(s,emo='shock',look=(-.5,-.3),R=(12,-2,26,'grip',0),L=(-8,2,24,'flat',0)); m.hold(0,'R',lambda c,a,h,g:(c.translate(0,6),jar(0,1.05)(c))); m.do('d08:Itni',emo='worried',look=(-.2,.6),dur=.15,hroll=6); m.do('d08.end-0.05',dur=.16,ease='in',at=(1.9,15.75,-.1)); ap(s,0,1.9,15.5,1.85,2.3); ap(s,0,1.9,15.5,1.85,2.6,dur=s.dur)
@shot('D09','d09-0.02')
def _(s):
    y=cu(s,'yard_cu','tum',yaw=14,emo='curious',look=(.5,.1),z0=1.3,z1=1.4); y.do('d09:Mummy',emo='suspicious',dur=.2,hroll=-5); y.do('d09:sab',emo='shock',look='cam',hroll=0,dur=.12,yaw=0); s.cam('d09:sab-0.03',.5,.40,2.0,dur=.16,ease='back'); s.cam('d09:sab+0.2',.5,.39,2.3,dur=2.5,ease='lin'); s.shake('d09:sab',10,.35); s.sfx('d09:sab','sad_hit',2); s.sfx('d09.end','heartbeat',0); s.light(fn=lambda t:dict(amount=1)) if 0 else None; s.fade(s.dur-.45,s.dur-.05,0,1)
