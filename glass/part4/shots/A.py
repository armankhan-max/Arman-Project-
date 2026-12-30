import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
@shot('A01','a01')
def _(s):   # the store, then the crew in front of it
    s.plate('corner_wide'); s.cx0=-.9; W0=s.T; D=s.dur; L=crew(s,((-2.55,2.25,22),(-1.75,2.45,12),(.02,2.45,-14),(.82,2.2,-24))); k=s.actor('kira',(-.88,1.95,0),yaw=6,emo='bored',look=(.4,0),R=(12,-14,26,'grip',0)); k.hold(-1,'R',smoothie(.95)); idle(k,5,D)
    L[0].do(-1,dur=.01,pose='crossed'); L[1].do(-1,dur=.01,pose='hips'); L[2].do(-1,dur=.01,pose='phone'); L[2].hold(-1,'R',phonep()); L[3].do(-1,dur=.01,pose='hips',emo='disgust'); L[3].do(1.6,dur=.5,yaw=-50,look=(-.6,0)); L[0].do(1.2,dur=.4,yaw=48,look=(.6,0)); L[1].do(1.5,dur=.3,emo='laugh'); L[1].laugh(1.5,3.2); L[1].do(3.0,dur=.3,emo='smug')
    k.touch(1.9,'R',lambda t:k.bone('head',t,(-3,-26,26)),.35,'grip'); k.touch(2.9,'R',None,.35); k.do(2.0,dur=.3,look=(.5,.1)); leaves(s,9); s.sfx(0,'shop_bell',-10); s.sfx(.2,'birds_day',-14); s.sfx(1.55,'crowd_laugh',-22)
    ap(s,0,-1.2,2.4,2.55,1.55); ap(s,.1,-.86,2.2,1.05,1.42,dur=2.6); ap(s,2.7,-.86,2.2,1.02,1.62,dur=D-2.4)
@shot('A02','a02-0.10')
def _(s):   # along the row of jackets
    s.plate('corner_crew'); s.cx0=-1; D=s.dur; L=crew(s,((-2.3,1.55,14),(-1.45,1.7,4),(-.35,1.7,-6),(.5,1.55,-16))); L[0].do(-1,dur=.01,pose='crossed'); L[1].do(-1,dur=.01,pose='hips',emo='grin'); L[2].do(-1,dur=.01,pose='pockets',emo='smug'); L[3].do(-1,dur=.01,pose='hips',emo='disgust')
    L[0].do(.2,dur=.3,hyaw=22,look='cam'); L[1].do(.6,dur=.3,look='cam',hroll=6); L[2].do(1.3,dur=.2,browd=8,look='cam'); L[2].touch(1.1,'R',lambda t:L[2].bone('chest',t,(-14,4,14)),.25,'grip'); L[2].wob(1.35,1.8,'sh',4,4); L[3].do(1.9,dur=.3,pose='crossed',emo='smug')
    s.prop(lambda c,t:[PR.sparkle(c,*bpx(L[i],'chest',(9,-10,16))(t)[:2],52*math.sin(math.pi*clamp((t-.2-i*.48)/.5)),1,'ffe27a') for i in range(4) if 0<t-.2-i*.48<.5],'mid'); [s.sfx(.2+i*.48,'magic_shimmer',-20) for i in range(4)]; s.sfx(0,'whoosh_soft',-6)
    ap(s,0,-2.1,1.6,1.08,2.15); ap(s,.05,.25,1.6,1.10,2.15,dur=D-.1)
@shot('A03','a03-0.30')
def _(s):   # five bad attitudes step forward
    s.plate('corner_crew'); s.cx0=-1; W0=s.T; D=s.dur; k0=W0('a03:nastiest')-.08; L=crew(s,((-2.35,2.35,16),(-1.65,2.55,8),(-.32,2.55,-8),(.36,2.35,-16))); k=s.actor('kira',(-1.0,2.25,0),yaw=0,emo='bored',look='cam',R=(12,-14,26,'grip',0)); k.hold(-1,'R',smoothie(.95))
    for i,a in enumerate((L[0],L[1],k,L[2],L[3])): p=a.pos.at(0); a.walk(.05+.03*i,.62+.03*i,(p[0]*1.02+.02,p[1]-.62,0),turn=[16,8,0,-8,-16][i]); a.do(k0,dur=.16,emo='smug' if a is k else 'angry',look='cam',lean=3); a.do(k0,dur=.2,**({} if a is k else dict(pose=['crossed','hips','','hips','crossed'][i])))
    leaves(s,8,5,2.2); s.sfx(.1,'footsteps_walk',-4); s.sfx(k0,'dong_low',-4); s.shake(k0,5,.3); ap(s,0,-1,2.0,.92,1.18); ap(s,.1,-1,2.0,1.12,1.42,dur=.7); ap(s,.85,-1,2,1.14,1.5,dur=D-.8)
@shot('A04','a04-0.08')
def _(s):   # Kira
    W0=s.T; k0=W0('a04:kira')-.04; k=cu(s,'corner_crew','kira',x=1120,y=1720,ppm=880,blur=6,z0=1.14,z1=1.18,cy=.42,yaw=-46,emo='bored',look=(-.6,.1)); k.do(-1,dur=.01,R=(5,-24,28,'grip',0)); k.hold(-1,'R',smoothie(.95)); k.do(k0-.12,dur=.24,yaw=8,look=(0,0),hroll=-5); k.do(k0+.06,dur=.18,emo='smug',browd=7); k.wob(k0,k0+1,'wind',5,1.4); s.cam(k0-.05,1120/PW,.42,1.42,dur=.30,ease='back')
    s.prop(lambda c,t:t>k0 and rays(s,1120,560,t,'ffffff',.28*smooth((t-k0)/.2),16)(c,t),'back'); s.sfx(k0-.1,'whoosh_fast',-4); s.sfx(k0,'dong_low',-2)
@shot('A05','a05-0.10')
def _(s):   # from the shoes all the way up
    s.plate('corner_crew'); s.cx0=-1; W0=s.T; D=s.dur; k=s.actor('kira',(-1.0,1.9,0),yaw=10,emo='smug',pose='hips',look=(-.3,-.7)); j=s.actor('j3',(-.10,2.2,0),yaw=-28,emo='wow',look='kira',pose='clasp'); idle(k,1,D); j.do(.7,dur=.4,hpitch=-14); s.sfx(0,'whoosh_soft',-4); s.sfx(.75,'coin_ding',-16)
    ap(s,0,-1,1.9,.34,3.2); ap(s,.16,-.92,1.9,1.40,2.5,dur=1.0,ease='smooth'); ap(s,1.2,-.88,1.9,1.34,2.35,dur=1.)
@shot('A05b','a05:regional-0.12')
def _(s):   # champion: an orange, one kick
    s.plate('corner_crew'); s.cx0=-1; W0=s.T; D=s.dur; h=W0('a05:kickboxing')+.02; k=s.actor('kira',(-1.25,1.55,0),yaw=30,emo='determined',look=(.6,.3),pose='self'); j=s.actor('j2',(.42,1.85,0),yaw=-34,emo='grin',look='kira'); o=lambda t:(-.02,1.55,1.60+.05*math.sin(t*3))
    j.do(-1,dur=.01,R=(6,-20,26,'open',0)); j.do(h-.66,dur=.16,R=(8,0,28,'open',0)); j.do(h-.05,dur=.2,emo='shock',lean=-6); j.do(h+.5,dur=.3,emo='happy',pose='clasp',lean=0)
    k.do(h-.42,dur=.28,crouch=.14,twist=-22,lean=4); k.do(h-.16,dur=.16,ease='out',crouch=.02,twist=28,lean=-34,yaw=56,fRf=70,fRu=112,fRp=24,emo='yell',mopen=.2); k.do(h+.16,dur=.30,fRf=0,fRu=0,fRp=0,lean=0,twist=0,yaw=20,pose='hips',emo='smug'); k.wob(h-.16,h+.6,'wind',3,2)
    hit=lambda t:(k.bone('anR',h+.01,(0,6,8))[1],k.bone('anR',h+.01,(0,6,8))[2],s.ppm(-.5,1.5,1.2))
    def f(c,t):
        if t<h-.60: X=(.42-.20,1.62,1.05)
        elif t<h: u=(t-h+.6)/.6; X=(lerp(.22,-.36,u),1.55,1.05+1.9*u*(1-u)+.40*u)
        else: return
        x,y,p=pk(s,*X)
        if t>h-.60: a_,b_,_p=hit(0)[0],hit(0)[1],0; x0,y0,_=pk(s,.22,1.55,1.05); x=lerp(x0,a_,u); y=lerp(y0,b_,u)-p*.42*4*u*(1-u); c.save(); c.translate(x,y); c.rotate(t*300); r=p*.045; c.drawCircle(0,0,r,stroke(INK,6)); c.drawCircle(0,0,r,fill('ff9a3c')); c.drawCircle(-r*.3,-r*.3,r*.3,fill('ffc98a')); c.restore()
    s.prop(f,'mid'); splashes(s,[(h,hit,3.2,26,-20,60),(h,hit,2.2,14,-90,80)],col='ff9a3c',big=1.8); s.prop(lambda c,t:PR.burst(c,*hit(t)[:2],t-h,r=300,n=16,col='ffe27a'),'mid')
    s.prop(lambda c,t:t>h+.42 and [(c.save(),c.translate(*bpx(k,'chest',(0,-12,20))(t)[:2]),c.scale(2.6*pop(t,h+.42),2.6*pop(t,h+.42)),medal(c,1.7),c.restore())],'mid')
    s.sfx(h-.62,'whoosh_soft',-4); s.sfx(h-.1,'whoosh_fast',0); s.sfx(h,'splat',2); s.sfx(h,'thump',-3); s.sfx(h+.44,'coin_ding',-6); s.shake(h,9,.3); ap(s,0,-.6,1.6,1.08,1.7); ap(s,h-.1,-.62,1.6,1.16,1.95,dur=.14); ap(s,h+.3,-.95,1.6,1.12,2.15,dur=.7)
@shot('A06','a06-0.10')
def _(s):   # the knuckles
    s.plate('corner_crew',blur=11,fg=False); W0=s.T; D=s.dur; h=W0('a06:knuckles')-.02
    def f(c,t):
        u=smooth((t-h+.16)/.16) if t<h+.10 else 1-.10*smooth((t-h-.10)/.3); d=lerp(330,0,u); j=9*math.sin(t*90)*math.exp(-14*max(0,t-h)) if t>h else 0
        for g in(-1,1): 
            c.save(); c.translate(960+j,560); c.scale(g,1); bighand(c,CL,-318-d,30,33,-4,'fist',side='R',sleeve='ffffff',who='kira',cuff='f2b632'); c.restore()
    s.prop(f,'screen'); s.prop(lambda c,t:PR.burst(c,960,560,t-h,r=520,n=18,col='ffe27a'),'screen'); s.sfx(h-.12,'whoosh_fast',-4); s.sfx(h,'thump',2); s.sfx(h+.4,'crinkle2',-8); s.shake(h,10,.25); s.cam(0,.5,.5,1.12); s.cam(.02,.5,.5,1.22,dur=D)
@shot('A06b','a06:white-0.50')
def _(s):   # the jacket, spotless for the last time
    W0=s.T; D=s.dur; q=W0('a06:satin')-.1; k=cu(s,'corner_crew','kira',x=1120,y=1560,ppm=860,blur=6,z0=1.05,z1=1.16,cy=.50,yaw=-14,emo='proud',look=(-.3,-.4)); k.touch(-.1,'R',lambda t:k.bone('chest',t,(-9,1,15)),.2,'grip'); k.touch(-.1,'L',lambda t:k.bone('chest',t,(9,1,15)),.2,'grip'); k.wob(.15,.75,'sh',5,3.4); k.do(q,dur=.3,yaw=14,emo='smug',look=(0,0)); 
    def g(c,t):
        u=(t-q)/.55
        if 0<u<1 and getattr(k.rig,'bodypath',None):
            pass
        for i,(dx,dy) in enumerate(((-13,-12),(14,-20),(4,-34),(-10,-40))):
            v=clamp((t-q-.05-i*.13)/.55); x,y,p=bpx(k,'chest',(dx,dy,18))(t)
            if 0<v<1: PR.sparkle(c,x,y,78*math.sin(math.pi*v),1,'ffffff'); PR.sparkle(c,x,y,46*math.sin(math.pi*v),1,'ffe27a')
    s.prop(g,'mid'); s.prop(lambda c,t:rays(s,1120,600,t,'ffffff',.26,16)(c,t),'back'); s.sfx(q,'magic_shimmer',-6); s.sfx(.1,'sigh_cloth',-4)
@shot('A07','a07-0.10')
def _(s):   # was spotless
    W0=s.T; D=s.dur; h=W0('a07:massive')-.12; k=cu(s,'corner_crew','kira',x=1120,y=1560,ppm=860,blur=6,z0=1.10,z1=1.10,cy=.50,yaw=6,emo='smug',look=(0,0)); k.do(-1,dur=.01,R=(16,-20,22,'grip',0)); k.hold(-1,'R',smoothie(.95)); k.hold(h-.03,'R',smoothie(.95,-30,0,.15))
    k.do(h-.03,dur=.07,ease='out',smear=1.0,lean=-9,emo='shock',R=(18,-12,24,'grip',40)); k.do(h+.25,dur=.45,lean=4,hpitch=20,look=(0,-1)); k.do(h+.05,dur=2.6,ease='lin',smw=1.22); k.wob(h+1.0,D+1,'sh',1.6,8); k.do(h+2.1,dur=.35,emo='angry',look=(0,-.9)); src=bpx(k,'chest',(0,-14,18)); splashes(s,[(h,src,3.6,34,-90,150),(h+.03,src,2.6,20,-90,100)],col=PINK,big=1.7); s.prop(lambda c,t:PR.burst(c,*src(t)[:2],t-h,r=520,n=18,col=PINK),'mid')
    drips(s,[bpx(k,'chest',(-5,-30,18)),bpx(k,'chest',(6,-34,18)),bpx(k,'wrR',(0,-10,6))],h+.3,D,.34,r=.014,col=PINK)
    s.sfx(h-.16,'whoosh_fast',-4); s.sfx(h,'splat',6); s.sfx(h,'splash',0); s.sfx(h+.15,'record_scratch',-4); [s.sfx(h+.8+.5*i,f'drip{1+i%3}',-2) for i in range(7)]; s.shake(h,14,.35); s.cam(h-.02,1120/PW,.50,1.30,dur=.12,ease='out'); s.cam(h+.5,1120/PW,.54,1.62,dur=1.6); s.cam(h+2.2,1120/PW,.43,1.22,dur=1.0)
@shot('A08','a08-0.16')
def _(s):   # how it happened
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; h=W0('a08:bumped')-.02; k=s.actor('kira',(5.2,2.35,0),yaw=-30,emo='smug',look=(.4,.1)); k.do(-1,dur=.01,R=(12,-19,22,'grip',0)); k.hold(-1,'R',smoothie(.95)); y=ty(s,(3.35,1.95,0),yaw=70,emo='happy',look=(.3,.2)); y.walk(-.6,h+.05,(4.46,2.0,0)); y.do(h-.30,dur=.22,twist=-20,yaw=48,L=(22,-6,20,'fist',0),poleL=(1,.3,.4)); y.do(h+.06,dur=.12,emo='shock',look='kira',yaw=40,twist=0,pose='hidemouth',lean=-5)
    k.hold(h,'R',smoothie(.95,58,0,.2)); k.do(h,dur=.08,ease='out',R=(-4,-6,18,'grip',0),smear=1,emo='shock',lean=-8,look=(0,-1)); src=bpx(k,'chest',(0,-12,18)); splashes(s,[(h,src,3.0,30,-90,140)],col=PINK,big=1.7); s.prop(lambda c,t:PR.burst(c,*src(t)[:2],t-h,r=320,n=16,col='ffd0de'),'mid')
    s.sfx(h-.05,'thump',0); s.sfx(h,'splat',4); s.sfx(-.05,'timewarp',-10); s.shake(h,10,.3); s.fade(0,.14,.7,0,col='ffffff'); ap(s,0,4.5,2.1,1.12,1.42); ap(s,.05,4.85,2.1,1.18,1.62,dur=h); ap(s,h,4.9,2.1,1.24,1.95,dur=.16,ease='out')
