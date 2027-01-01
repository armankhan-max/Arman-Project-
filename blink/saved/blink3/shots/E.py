import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def termcu(s,states,card=None,blur=9,k=1.25,x=900,y=560):
    """card machine in close-up; card(t)->(dx,dy,rot) of the card hand; states(t)->st"""
    s.plate('bout_cash',blur=blur)
    def f(c,t):
        c.save(); c.translate(x,y); c.scale(k,k); termd(c,t,*states(t)); c.restore()
        if card:
            q=card(t)
            if q: c.save(); c.translate(x+q[0],y+q[1]); c.rotate(q[2]); c.scale(k,k); card_(c,1.25); c.restore(); bighand(c,CL,x+q[0]+205*k,y+q[1]+62*k,22,198,'pinch',side='L',sleeve='a9b0c4')
    s.prop(f,'screen'); s.cam(0,.5,.5,1.3)
@shot('E01','e01-0.12')
def _(s):   # one step forward, the card lands
    s.plate('bout_you',blur=2); D=s.dur; W0=s.T; k=W0('e01:tap'); y=s.actor('tum',(.95,4.25,0),emo='smug',order=5); queue(s,(31,8,14)); y.walk(0,.55,(.95,4.62,0),turn=0); y.do(.6,dur=.25,R=(8,-4,34,'pinch',0),emo='determined'); y.hold(.6,'R',lambda c,a=None,h=None,ang=0:(c.save(),c.translate(0,-10),c.rotate(-8),c.scale(.13,.13),card_(c,1.3),c.restore())); y.do(k-.1,dur=.12,ease='out',R=(10,-18,44,'pinch',0),lean=12,hpitch=8,look=(0,-.6)); s.sfx(.15,'footsteps_walk',-2); s.sfx(k+.02,'thump',-2); s.sfx(k+.02,'clink',-3); p=y.bone('head',.6,(0,-16,20))[1:]; s.cam(0,p[0],p[1]+10,1.2); s.cam(0,p[0],p[1]+40,1.5,dur=D)
@shot('E02',"e01:card-0.02")
def _(s):   # DECLINED
    D=s.dur; W0=s.T; b=W0('e01:declined')-.05; g=.18; termcu(s,lambda t:('idle' if t<b else 'no','$480',0,b),lambda t:(lambda u:(250+60*(1-u)+(120*smooth((t-b-.25)/.35)),-40-170*(1-u)-90*smooth((t-b-.25)/.35),-14))(smooth(t/g))); s.sfx(g,'phone_typing',0); s.sfx(b,'dong_low',-7); s.sfx(b+.45,'sad_hit',-9); s.shake(b,12,.35); s.cam(b,.5,.5,1.42,dur=.12)
@shot('E03',"e02-0.12")
def _(s):   # the whole line groans
    s.plate('bout_you',blur=1.5); D=s.dur; W0=s.T; g=W0('e02:groans')-.05; ids=(31,8,14,22); y=s.actor('tum',(.95,4.62,0),emo='shock',order=5); y.do(-1,dur=.01,mopen=0); q=queue(s,ids); y.do(g,dur=.2,emo='nervous',hyaw=-24,look=(-.9,.1),sweat=0); 
    for i,a in enumerate(q or []): a.do(g-.05+.07*i,dur=.2,emo='angry' if i%2 else 'tired',hpitch=-12,hroll=(-8,8)[i%2]); a.wob(g,D,'mopen',.45,2.2)
    s.sfx(g,'crowd_murmur',0); s.sfx(g,'thump',-6); p=y.bone('head',0,(0,-10,20))[1:]; s.cam(0,p[0]-10,p[1],1.5); s.cam(.25,p[0]-10,p[1]-70,1.12,dur=.5); s.cam(.8,p[0]-10,p[1]-80,1.3,dur=max(.1,D-.8))
@shot('E04',"e02:cashier-0.25")
def _(s):   # one eyebrow
    D=s.dur; W0=s.T; c=cashcu(s,'bored',z=(1.5,2.05),jac=False); c.do(-1,dur=.01,pose='crossed'); k=W0('e02:raises')-.05; c.do(k,dur=.25,ease='back',browd=13,hroll=6,emo='dry'); s.sfx(k,'slip_whistle',-8)
@shot('E06',"e03-0.12")
def _(s):   # Nadia peeks at the phone
    s.plate('bout_you',blur=5); D=s.dur; W0=s.T; y=s.actor('tum',(.70,4.62,0),yaw=-10,emo='scared',order=4); y.do(-1,dur=.01,R=(-2,-10,30,'grip',0),L=(4,-33,3,'fist',0),look=(0,-.5),hpitch=6,mopen=.1); y.hold(-1,'R',phb(1.5)); n=nad(s,(1.75,4.55,0),yaw=34,emo='curious',order=5); n.do(0,dur=.45,at=(1.36,4.62,0),lean=14,look=(.8,-.5),hpitch=7); w=W0('e03:screen')+.1; n.do(w,dur=.15,emo='wow',mopen=0,lean=4); a=s.project(1.02,4.62,1.16); s.sfx(.1,'sigh_cloth',-3); s.cam(0,a[0],a[1]+10,1.25); s.cam(0,a[0],a[1]+10,1.5,dur=D)
@shot('E07',"e04-0.12")
def _(s):   # $479
    D=s.dur; W0=s.T; k=W0('e04:four'); 
    def f(c,t):
        scr_count(lambda q:479)(c,t); u=clamp((t-.1)/(D*.8)); R(c,-150,176,300,46,23,'ffffff',0); R(c,-142,184,284*.985*smooth(u*1.4),30,15,'ffc93f',0); a=.5+.5*math.sin(t*12); c.drawCircle(139,199,15,fill('ff5a5f',a))
    cph(s,'bout_you',f,k=1.,ang=-6,zoom=((0,0,1.1,0,0),(0,D,1.45,0,-60,'lin')),hue=None) if 0 else cph(s,'bout_you',f,k=1.,ang=-6,zoom=((0,0,1.1,0,0),(0,D,1.45,0,-60,'lin'))); s.sfx(k-.05,'clink',-2); s.cam(0,.5,.5,1.3)
@shot('E08',"e04:short-0.40")
def _(s):   # short. by. one.
    s.plate('bout_you',blur=5); D=s.dur; W0=s.T; b=W0('e04:short')-.05; c2=W0('e04:one')-.05; n=nad(s,(1.36,4.62,0),yaw=26,emo='shock',order=5); n.do(-1,dur=.01,mopen=0,look='tum'); y=s.actor('tum',(.70,4.62,0),yaw=-26,emo='scared',order=4); y.do(-1,dur=.01,look='nadia',mopen=.1,pose='lap'); n.do(b,dur=.14,ease='back',R=(28,10,14,'point',0),lean=8,emo='angry'); n.do(c2,dur=.10,lean=14,R=(28,16,16,'point',0)); n.do(c2+.18,dur=.2,lean=8); y.do(b+.1,dur=.2,emo='wow',mopen=0); s.sfx(b,'pop',-3); s.sfx(c2,'thump',-3); a=s.project(1.05,4.62,1.18); s.cam(0,a[0],a[1]+10,1.4); s.cam(0,a[0]+30,a[1],1.65,dur=D)
@shot('E10',"e05-0.12")
def _(s):   # you meet the cashier's eyes
    s.plate('bout_two',blur=2); D=s.dur; W0=s.T; c=cash(s,'dry',at=(1.02,6.05,0),yaw=12); c.do(-1,dur=.01,pose='crossed',look=(.6,0)); y=s.actor('tum',(1.30,4.9,0),yaw=-160,emo='determined',order=5,layer=1); y.do(.3,dur=.5,lean=8); q=c.bone('head',0,(0,-10,20))[1:]; s.cam(0,q[0]+180,q[1]+80,1.25); s.cam(0,q[0]+130,q[1]+50,1.6,dur=D); s.sfx(.2,'whoosh_soft',-5)
@shot('E11',"e05:eyes-0.45")
def _(s):   # duel: eyes against eyes
    D=s.dur; a=s.cut('bout_cash',0,1,w=2.,line=10) if 0 else None; c=cashcu(s,'suspicious',blur=7,z=(2.3,2.9),jac=False); c.blinks=[9]; c.do(-1,dur=.01,lid=.25); [s.sfx(.25+.5*i,'clink',-12) for i in range(int(D/.5))]
@shot('E12',"e05:give-0.10")
def _(s):   # the slowest blink in history
    s.plate('bout_you',blur=12); D=s.dur; W0=s.T; k=W0('e05:slow')+.1; o=W0('e05:blink')+.05; y=s.actor('tum',(.95,4.62,0),yaw=0,emo='determined',order=5); y.do(-1,dur=.01,eye=1.12,lid=0); y.blink(k,'RL',o-k,9,.3); p=y.bone('head',0,(0,2,20))[1:]; s.prop(lambda c,t:bars(c,smooth(t/.4)) if 'bars' in globals() else (R(c,-10,-10,1940,120*smooth(t/.4),0,'120a2e',0),R(c,-10,1090-120*smooth(t/.4),1940,140,0,'120a2e',0)),'screen'); s.sfx(k,'metalcreak',-3); s.sfx(k-.1,'whoosh_soft',0); s.sfx(o,'thump',3); s.shake(o,7,.3); s.cam(0,p[0],p[1],2.2); s.cam(0,p[0],p[1],3.5,dur=D)
@shot('E12b','e06-0.14')
def _(s):   # DING: the last dollar
    D=s.dur; b=.14
    def f(c,t):
        scr_count(lambda q:479+(q>=b))(c,t); R(c,-150,176,300,46,23,'ffffff',0); R(c,-142,184,284*(.985+.015*(t>=b)),30,15,'ffc93f' if t<b else '3fd67a',0); u=(t-b)/.8
        if 0<u<1: txt(c,'+$1',0,-62-26*u,76,'b9ffcf',.5,1,1-u*u)
    cph(s,'bout_you',f,k=1.,ang=-6,zoom=((0,0,1.3,0,-20),(b,.16,1.5,0,-40),(b+.16,D,1.56,0,-40))); s.sfx(b,'coin_ding',6); s.sfx(b,'magic_shimmer',-2); s.shake(b,7,.25); s.prop(lambda c,t:PR.burst(c,960,540,t-b,r=700,n=22,col='ffe26a') if t>b else None,'screen'); s.cam(0,.5,.5,1.3)
@shot('E13',"e06:tap-0.20")
def _(s):   # tap again: green
    D=s.dur; W0=s.T; b=W0('e06:again')-.05; termcu(s,lambda t:('idle' if t<b else 'ok','$480',0,b),lambda t:(lambda u:(250+70*(1-u),-40-190*(1-u),-14))(smooth((t-.08)/(b-.15)))); s.sfx(b,'coin_ding',6); s.sfx(b,'magic_shimmer',-1); s.prop(lambda c,t:PR.burst(c,900,560,t-b,r=620,n=20,col='9dffb8') if t>b else None,'screen'); s.cam(b,.5,.5,1.42,dur=.14)
@shot('E14',"e06:receipt-0.35")
def _(s):   # the receipt prints
    D=s.dur; W0=s.T; termcu(s,lambda t:('ok','$480',clamp((t-.05)/(D-.25)),-1),None,x=960,y=620); s.sfx(.05,'paper_unfold',0); [s.sfx(.05+.13*i,'phone_typing',-5) for i in range(int(D/.13))]; s.cam(0,.5,.5,1.3); s.cam(0,.5,.46,1.4,dur=D)
@shot('E15',"e07-0.12")
def _(s):   # a brand-new jacket
    s.plate('bout_ext'); D=s.dur; W0=s.T; y=you3(s,(1.55,-.72,0),1,yaw=8,emo='grin',order=2); n=nad(s,(.55,-.80,0),yaw=20,emo='happy',order=1); y.walk(-.2,D*.9,(1.25,-1.55,0),turn=0); n.walk(-.15,D*.95,(.25,-1.5,0)); s.sfx(0,'shop_bell',-2); s.sfx(W0('e07:shut')-.1,'thud_glass',0); s.sfx(.05,'footsteps_walk',-3); s.sfx(.25,'magic_shimmer',-5); s.sfx(.05,'birds_day',-10); a=s.project(.95,-.9,.9); s.cam(0,a[0]-10,a[1]-20,1.7); s.cam(0,a[0]-20,a[1]+20,1.55,dur=D); s.prop(lambda c,t:[PR.sparkle(c,*y.bone('head',t,(g[0],g[1],12))[1:3],46*max(0,math.sin((t*1.3+g[2])%1*3.14)),1,'ffffff') for g in((-16,-42,0),(18,-56,.4),(10,-34,.7))],'front')
def outside(s,z=(1.5,1.7),by='happy',bn='smug',jk=1,cx=.0,**k):
    s.plate('bout_mat',blur=2); y=you3(s,(1.16,-.95,0),jk,yaw=18,emo=by,order=1); n=nad(s,(1.98,-.95,0),yaw=-24,emo=bn,order=2); a=s.project(1.55+cx,-.95,1.16); s.cam(0,a[0],a[1]+10,z[0]); s.cam(0,a[0],a[1],z[1],dur=s.dur); return y,n
@shot('E16',"e07:nadia-0.15")
def _(s):   # the elbow
    D=s.dur; W0=s.T; y,n=outside(s); k=W0('e07:elbows')+.05; y.do(-1,dur=.01,look=(0,-.4),hpitch=8,emo='proud',L=(-8,-6,24,'flat',0)); n.do(-1,dur=.01,look=(.5,.1)); n.do(k,dur=.10,ease='out',lean=4,side=-8,R=(24,-6,8,'fist',0),emo='wow',mopen=0); n.do(k+.2,dur=.2,side=0); y.do(k+.06,dur=.10,side=-8,emo='shock',mopen=0,hpitch=0,look='nadia'); y.do(k+.3,dur=.25,side=0,emo='curious'); s.sfx(k+.05,'thump',-1); n.do(k+.45,dur=.2,yaw=12,hyaw=20,R=(-14,-2,28,'flat',0),emo='grin')
@shot('E17',"e08-0.16")
def _(s):   # turn around. slowly
    D=s.dur; W0=s.T; y,n=outside(s,(1.7,1.95),'curious','smug'); k=.25; n.do(-1,dur=.01,lean=10,look='tum'); n.do(.05,dur=.2,R=(8,2,30,'point',0),emo='grin'); y.do(-1,dur=.01,look='nadia'); y.do(k,dur=.5,yaw=150); n.do(k,dur=.4,R=(16,2,26,'flat',0),look=(-.8,.2)); s.sfx(k,'shoe_squeak',-9)
@shot('E18',"e09-0.12")
def _(s):   # through the glass: nobody watching? good
    s.plate('bout_peek',blur=0); D=s.dur; W0=s.T; nsign(s,.5); c=cash(s,'nervous',at=(.66,5.98,0)); l=W0('e09:left')-.10; r=W0('e09:right')-.08; u=W0('e09:nobody')-.05; c.do(-1,dur=.01,lean=4,look=(0,0)); c.do(l,dur=.16,hyaw=-48,look=(-.9,0)); c.do(r,dur=.16,hyaw=48,look=(.9,0)); c.do(u,dur=.25,hyaw=0,look=(0,0),emo='smug',lean=8); q=c.bone('head',0,(0,-10,20))[1:]; s.sfx(l,'whoosh_soft',-6); s.sfx(r,'whoosh_soft',-6); s.cam(0,.5,.5,1.05); s.cam(0,q[0],q[1]+60,1.7,dur=D*.8)
@shot('E19',"e10-0.12")
def _(s):   # the cashier tries it
    D=s.dur; W0=s.T; c=cashcu(s,'determined',blur=5,z=(1.5,2.0),jac=False); nsign(s,.5); c.do(-1,dur=.01,hpitch=-14,look=(0,.8),eye=1.12,lean=4); c.blinks=[9]
    t=.1; i=0
    while t<D-.35: c.blink(t,'RL',.05,.03,.06); s.sfx(t+.03,'pop',-12); t+=.2
    c.do(D-.5,dur=.15,emo='curious',hpitch=8,look=(0,-.8)); c.touch(D-.5,'R',lambda q:c.bone('head',q,(16,-34,26)),.2,'open') if D>1.6 else None
@shot('E20','e10:neon-0.40')
def _(s):   # the two at the glass
    D=s.dur; W0=s.T; y,n=outside(s,(1.55,1.75),'shock','happy'); y.do(-1,dur=.01,look=(0,.1),mopen=0); n.do(-1,dur=.01,lean=2); n.do(.2,dur=.2,emo='grin',side=-6,lean=6,R=(-4,-4,24,'flat',0)); n.wob(.2,D,'bob',1.5,5); y.do(.55,dur=.2,emo='grin',look='nadia'); [y.blink(.15+.18*i,'RL',.04,.03,.05) for i in range(2)]; s.sfx(.2,'pop',-8)
