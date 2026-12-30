import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
def rings(s,X,Y,Z,ts,col='fff3c8',layer='mid',R=900):
    def f(c,t):
        x,y,p=pk(s,X,Y,Z)
        for k in ts:
            u=(t-k)/1.1
            if 0<u<1: c.drawArc(sk.Rect.MakeLTRB(x-R*u,y-R*u,x+R*u,y+R*u),0,360,False,stroke(col,16*(1-u)+2,.75*(1-u)))
    s.prop(f,layer)
@shot('C01','c01-0.12')
def _(s):   # paper, being torn, somewhere behind a door
    s.plate('wing_out'); s.cx0=40; W0=s.T; D=s.dur; h=W0('c01:heavy'); y=tyl(s,(36.2,.6,0),yaw=70,emo='determined',look=(.6,0)); y.walk(-.4,h+.3,(38.2,.7,0),run=True); y.do(0,dur=.1,hyaw=-26,lean=12); y.do(h+.2,dur=.25,lean=0,emo='worried',yaw=36); y.do(h+.6,dur=.3,look=(.5,.2),hroll=6); t1=W0('c01:tearing')-.05; rings(s,40,2.4,1.2,(t1,t1+.35,t1+.7,t1+1.05)); s.prop(lambda c,t:[(lambda j:None)(0)],'mid'); s.sfx(.0,'footsteps_run',2); s.sfx(h+.25,'shoe_squeak',-2); s.sfx(t1,'rip_paper',3); ap(s,0,37.6,1,1.1,1.75); ap(s,h,38.6,1.2,1.15,1.6,dur=.6); ap(s,t1,39.0,1.4,1.2,1.45,dur=1.2)
@shot('C01b','c01:down-0.14')
def _(s):   # down the empty hall
    s.plate('wing_out'); s.cx0=40; W0=s.T; D=s.dur; rings(s,40,2.4,1.2,[i*.42-.2 for i in range(5)],R=1300); y=tyl(s,(38.2,.7,0),yaw=50,emo='worried',look=(.5,.1)); y.walk(.45,D+.6,(39.3,1.3,0)); y.do(.4,dur=.1,hyaw=-14); s.sfx(.2,'rip_paper',-4); s.sfx(.5,'footsteps_walk',-4); ap(s,0,39.6,1.4,1.25,1.35); ap(s,.03,39.8,1.4,1.25,1.5,dur=D)
@shot('C01c','c01:followed-0.10')
def _(s):   # that voice
    W0=s.T; D=s.dur; q=W0("c01:maya's")-.12; y=cu(s,'wing_out','tum',x=1120,y=1610,ppm=880,blur=6,z0=1.12,z1=1.40,cy=.43,yaw=20,emo='curious',gl=1,look=(.6,.1)); y.do(q,dur=.14,emo='shock',look=(.7,.1),mopen=0,lid=1.0); y.do(q+.7,dur=.3,emo='worried'); y.tremble(q+.5,D+1,.5); k=W0('c01:broken'); y.do(k,dur=.3,emo='sad',lean=4); s.sfx(q,'heartbeat',5); s.sfx(q+.9,'heartbeat',5); s.sfx(q+1.8,'heartbeat',5); s.sfx(q,'dong_low',-2); hush(s,q,.4,.52,.42)
@shot('C02','c02-0.42')
def _(s):   # a hand on the door
    s.plate('wing_out'); s.cx0=40; W0=s.T; D=s.dur; y=tyl(s,(38.9,1.1,0),yaw=66,emo='scared',look=(.7,0)); y.walk(-.3,.55,(39.55,1.75,0),run=True); y.do(.1,dur=.1,hyaw=-24); y.touch(.55,'R',(40.06,2.36,1.10),.2,'flat'); y.touch(.6,'L',(39.86,2.36,1.02),.2,'flat'); y.do(.6,dur=.2,emo='shock',lean=8,mopen=0); rings(s,40,2.4,1.3,(.45,.8,1.15,1.5),'ffd0d8'); s.sfx(0,'footsteps_run',2); s.sfx(.6,'thump',0); s.sfx(.62,'doorrattle',-6); s.shake(.6,6,.2); ap(s,0,39.6,1.8,1.2,1.7); ap(s,.5,39.8,2,1.22,2.2,dur=1.2)
@shot('C02b',"c02:that's-0.14")
def _(s):   # eight months
    s.plate('wing_l'); s.cx0=-2.5; W0=s.T; D=s.dur; m=mayaf(s,emo='happycry' if 0 else 'cry',look=(-.6,.7)); n=sienp(s,m); k=W0('c02:eight')-.1; m.wob(0,D,'hroll',5,1.6); m.wob(0,D,'sway',1.4,2.3); m.sob(0,D+1,1.); m.do(k,dur=.2,emo='hurt',look=(-.5,.8),lean=14); m.do(k+.5,dur=.25,hpitch=10,emo='cry'); n.do(.8,dur=.3,look=(-.6,.6),emo='grin'); n.do(.8,dur=.1,mopen=0,teeth=0)
    s.prop(lambda c,t:[c.drawCircle(*(lambda b,u:(b[0]+g*(26+8*u)*1.0*b[2]/300,b[1]+b[2]*.30*u))(bpx(m,'head',(g*7,-4,20))(t),(t*1.3+i)%1),7*s.ppm(-1.5,1.5,.7)/300*(1-(t*1.3+i)%1)+2,fill('8fd3ff')) for i,g in((0,-1),(.5,1))],'mid'); s.sfx(.4,'breath',-4); ap(s,0,-1.40,1.5,.62,2.9); ap(s,.03,-1.42,1.5,.60,3.5,dur=D)
@shot('C03','c02.end+0.08')
def _(s):   # both doors
    s.plate('wing_lo'); s.cx0=-3; W0=s.T; D=s.dur; k=W0('c03:shove')+.02; an=lambda t:92*back(clamp((t-k)/.22),1.5)-6*math.sin(clamp((t-k-.22)/.5)*3.14) if t>k else 1.5*abs(math.sin(t*30))*smooth((t-k+.25)/.2)
    [leaf2(s,an,layer_=ly) if 0 else [swing(s,'wing_l',(-4.7+g*.99,2.47),(-4.7+g*.005,2.47),2.22,lambda t,g=g:g*an(t),ly,'7a2f2c',t0=a0,t1=a1) for g in(-1,1)] for ly,a0,a1 in(('mid',-1,k+.10),('back',k+.10,99))]
    y=tyl(s,(-4.7,3.3,0),yaw=0,emo='angry',look=(.2,0),lean=8); y.do(-1,dur=.01,R=(14,-4,34,'flat',0),L=(14,-4,34,'flat',0)); y.do(k-.05,dur=.16,at=(-4.7,2.62,0),lean=14,R=(20,-4,36,'flat',0),L=(20,-4,36,'flat',0)); y.walk(k+.25,k+1.0,(-4.55,1.7,0)); y.do(k+.45,dur=.35,pose='rest',lean=2); y.do(k+1.0,dur=.3,look=(.7,-.4),emo='shock',mopen=0)
    m=mayaf(s,look=(-.7,.6),emo='sad'); n=sienp(s,m,emo='shock',look=(-.8,.5)); n.do(k+.2,dur=.1,mopen=0); 
    s.prop(lambda c,t:PR.burst(c,*pk(s,-4.7,2.3,1.2)[:2],t-k,r=480,n=20,col='ffffff'),'mid'); s.prop(lambda c,t:rays(s,*pk(s,-4.7,2.6,1.3)[:2],t,'fff6d8',.28*smooth((t-k)/.2)*(1-smooth((t-k-.8)/.8)),14,1700)(c,t),'mid'); [s.prop(lambda c,t,x=x:dust(c,*pk(s,x,2.1,.05)[:2],t-k-.1,60,10,'fff3dc') if t>k+.1 else None,'mid') for x in(-5.6,-3.8)]
    s.sfx(k-.05,'whoosh_fast',2); s.sfx(k+.02,'doorcrash',5); s.sfx(k+.05,'thump',4); s.shake(k,16,.4); ap(s,0,-4.7,2.4,1.18,1.95); ap(s,k,-4.7,2.4,1.12,1.65,dur=.12,ease='out'); ap(s,k+.5,-4.4,2.2,1.05,1.75,dur=1)
@shot('C04','c04-0.10')
def _(s):   # on the floor
    s.plate('wing_l'); s.cx0=-2; W0=s.T; D=s.dur; tubes(s); scraps(s); m=mayaf(s,look=(-.7,.6),emo='sad'); m.sob(0,D+1,.8); n=sienp(s,m,look=(-.8,.4)); idle(n,1,D); c_=s.actor('chloe',WD['chloe'],yaw=40,emo='smug',look=(-.6,.1),order=3); cart(s,c_,lambda t:0.); r=bree(s,WD['bree'],yaw=-46,emo='grin',look=(-.4,-.2),mopen=0,teeth=0); r.do(-1,dur=.01,R=(6,-4,32,'grip',0),L=(4,-10,30,'relax',0)); r.hold(-1,'R',phonep(1.0,rec=lambda:True)); s.sfx(.1,'heartbeat',2); ap(s,0,-3.6,1.6,1.1,1.75); ap(s,.05,-1.55,1.6,.62,2.1,dur=1.6); ap(s,2.0,-1.45,1.5,.50,2.3,dur=D-2)
@shot('C04b','c04:paint-0.14')
def _(s):   # tubes across the tiles
    s.plate('wing_fl'); s.cx0=0; W0=s.T; D=s.dur; CX,CY=1000,640; k=W0('c04:scattered')
    T_=[(560,380,'e2574c',30,1.0),(1480,330,'4f86d8',-40,1.1),(1050,860,'f2b33d',12,1.),(1820,820,'3fa9a0',160,1.),(420,880,'9a6fd0',70,1.05),(1250,520,'ee8fb0',-15,.95)]
    def f(c,t):
        for i,(x,y,cc,r,z) in enumerate(T_):
            c.save(); c.translate(x,y); c.save(); c.rotate(r); c.scale(11*z,11*z); g_=min(1,.55+.45*t/D); q=spline([(13+math.cos(a)*(7+2.4*math.sin(a*3+i))*g_,math.sin(a)*(5.5+1.6*math.sin(a*2+i))*g_) for a in np.linspace(0,6.28,11,endpoint=False)],True,.17); c.drawPath(q,fill(INK,.18)); c.translate(0,-.5); c.drawPath(q,fill(cc)); c.drawCircle(11.6,-2.2,1.3*g_,fill('ffffff',.75)); c.restore(); c.save(); c.translate(6,12); c.rotate(r); c.scale(11*z,11*z); c.drawPath(poly([(-9,-3.4),(9,-2.8),(9,2.8),(-9,3.4)]),fill(INK,.22)); c.restore(); tubep(c,cc,11*z,r); c.restore()
        u=clamp(t/1.1); e=1-(1-u)**2; x=lerp(2500,900,e); c.save(); c.translate(x,600); c.rotate(-8); c.scale(12,12); a=-(1-e)*900; sq=abs(math.cos(math.radians(a))); c.drawPath(poly([(-9,-2.8),(9,-2.4),(9,3.6),(-9,4)]),fill(INK,.20)); tubep(c,'7fb04a',1.); c.drawRect(sk.Rect.MakeXYWH(-5,-2.8+4.2*sq,7,1.1),fill('4d7a2a')); c.restore()
    s.prop(f,'back'); s.prop(lambda c,t:(c.save(),c.translate(1560,1060),c.rotate(14),c.scale(10,10),draw_(c,0,1.1),c.restore()),'back'); s.sfx(0,'slide',-8); s.sfx(.15,'clink',-6); s.sfx(1.0,'clink',-8); s.cam(0,.62,.52,1.30); s.cam(.02,.44,.50,1.12,dur=D)
@shot('C05','c05-0.14')
def _(s):   # filming
    D=s.dur; r=cu(s,'wing_r','g1',x=1100,y=1600,ppm=880,blur=6,z0=1.14,z1=1.26,cy=.44,yaw=-14,emo='grin',look=(-.2,-.2)); r.do(-1,dur=.01,mopen=0,teeth=0,R=(8,-7,33,'grip',0)); r.hold(-1,'R',phonep(1.25,rec=lambda:True)); r.laugh(0,D+1,.6); frec(s); s.sfx(0,'pop',-4); s.sfx(.1,'shutter',-8)
@shot('C06','c06-0.14')
def _(s):   # wrists
    s.plate('wing_l'); s.cx0=-1.5; W0=s.T; D=s.dur; q=W0('c06:pinned')-.05; m=mayaf(s,look=(-.4,.5),emo='hurt',yaw=-34); n=sienp(s,m,at=(-.86,1.60,0),emo='grin',yaw=-64); n.do(-1,dur=.01,mopen=0,teeth=0); m.wob(0,D,'twist',10,1.5); m.wob(0,D,'hroll',7,1.5,.8); m.do(q,dur=.14,lean=17,emo='closed'); n.do(q,dur=.14,lean=26,emo='smug'); m.do(q+.5,dur=.3,emo='cry',look=(-.5,.3)); s.sfx(.2,'sigh_cloth',-4); s.sfx(q,'thump',-4); s.shake(q,5,.2); ap(s,0,-1.2,1.5,.66,2.7); ap(s,q,-1.18,1.5,.60,3.3,dur=.4)
@shot('C07','c07-0.12')
def _(s):   # standing over her
    s.plate('wing_l'); s.cx0=-2; W0=s.T; D=s.dur; tubes(s); scraps(s); m=mayaf(s,look=(-.7,.8),emo='scared'); n=sienp(s,m,look='chloe'); c_=s.actor('chloe',(-2.42,1.0,0),yaw=36,emo='smug',look=(.6,-.6),order=3,lean=4); cart(s,c_,lambda t:0.,off=(0,-10,31)); m.do(1.0,dur=.3,emo='cry'); m.tremble(0,D+1,.6); c_.do(.9,dur=.4,hroll=6); s.sfx(1.1,'crinkle1',0); ap(s,0,-2.0,1.4,.95,1.75); ap(s,.03,-2.05,1.4,.98,2.15,dur=D)
@shot('C07b','c07:tearing-0.12')
def _(s):   # straight down the middle
    W0=s.T; D=s.dur; a=W0('c07:charcoal')-.1; b=W0('c07:middle')+.10; c_=cu(s,'wing_l','chloe',x=1130,y=1590,ppm=880,blur=6,z0=1.10,z1=1.22,cy=.50,yaw=4,emo='smug',look=(.3,-.7)); c_.do(b,dur=.2,emo='grin',look=(0,-.1)); c_.do(b,dur=.1,mopen=0); 
    def u_(t): return clamp((t-b)/.35)
    P0=lambda t:(1130,985)
    for h,g in(('R',-1),('L',1)): c_.touch(-5,h,lambda t,g=g:('px',1130+g*(190+190*u_(t)),800-10*u_(t)+(14*math.sin(t*9) if a<t<b else 0)*g,30),.01,'pinch')
    def f(c,t):
        x,y=P0(t); v=clamp((t-a)/(b-a)); w=u_(t); c.save(); c.translate(x,y); c.scale(15.4,15.4)
        for g in(-1,1): 
            c.save(); th=g*(5*v+22*w); c.translate(g*10*w,19*(1-v)*0-3*w); c.translate(0,19); c.rotate(th); c.translate(0,-19); draw_(c,g,1.); h_=limb([(g*15.4,-10.6),(g*10.6,-8.8)],[1.9,1.7]); c.drawPath(h_,stroke(INK,1.5)); c.drawPath(h_,fill('ffffff')); c.restore()
        c.restore()
        if a<t<b: 
            yy=y+15.4*(-19+38*v); [c.drawCircle(x+40*math.sin(i*2.1+t*30),yy-20-24*i*((t*7+i*.3)%1),5-.6*i,fill('fffdf4')) for i in range(5)]
    s.prop(f,'mid'); s.sfx(a-.05,'rip_paper',7); s.sfx(b,'crinkle3',2); s.shake(b,6,.2)
@shot('C08','c08-0.12')
def _(s):   # flash: the dents
    steel(s); s.prop(lambda c,t:(c.save(),c.translate(1120,640),c.scale(32,32),dent5(c),c.restore()),'back'); s.sfx(0,'shutter',2); s.sfx(0,'thump',-2); s.cam(0,.5,.48,1.1); s.cam(.01,.5,.48,1.22,dur=.6); s.fade(0,.14,.8,0,col='ffffff')
@shot('C08b','c08-0.12+0.42' if 0 else 'c08+0.32')
def _(s):   # flash: the tape
    s.plate('oak_mid',blur=9,fg=False); hphone(s,lambda c,t:vmscr(c,t,1.),rise=None); s.sfx(0,'shutter',2); s.sfx(0,'phone_buzz',-8); s.cam(0,.52,.50,1.2); s.cam(.01,.52,.50,1.32,dur=.6); s.fade(0,.14,.8,0,col='ffffff')
@shot('C08c','c08+0.78')
def _(s):   # flash: the empty place
    s.plate('caf_table'); s.cx0=0; y=tyl(s,(-.50,.80,0),yaw=22,sit=.40,sitting=1,emo='sad',look=(.7,-.2)); y.touch(-1,'R',(-.70,.42,.80),.01,'flat'); y.touch(-1,'L',(-.30,.42,.80),.01,'flat'); s.sfx(0,'shutter',2); ap(s,0,-.2,.6,1.24,1.8); ap(s,.01,-.1,.6,1.24,1.95,dur=.6); s.fade(0,.14,.8,0,col='ffffff')
@shot('C08d','c08+1.24')
def _(s):   # click, click, click
    W0=s.T; D=s.dur; q=W0('c08:makes')-.1; y=cu(s,'wing_lo','tum',x=1130,y=1610,ppm=890,blur=6,z0=1.18,z1=1.5,cy=.42,yaw=4,emo='shock',gl=1,look=(.2,-.2),mopen=0); y.do(q,dur=.35,emo='worried',look=(0,-.5)); y.do(q+.45,dur=.3,emo='determined',look=(0,0)); s.sfx(0,'timewarp',-8); s.sfx(q+.4,'dong_low',2); hush(s,0,.45,.5,.42); s.fade(0,.14,.8,0,col='ffffff')
@shot('C09','c09-0.12')
def _(s):   # too scared of YOU
    s.plate('wing_l'); s.cx0=-3; W0=s.T; D=s.dur; q=W0('c09:touch')-.05; y=tyl(s,(-4.25,1.25,0),yaw=40,emo='angry',look=(.6,0),order=5); m=mayaf(s,look=(-.8,.6),emo='sad'); n=sienp(s,m,emo='worried',look=(-.8,.5)); tubes(s); c_=s.actor('chloe',(-2.42,1.0,0),yaw=-30,emo='shock',look=(-.7,.1),order=3,mopen=0); 
    c_.do(q,dur=.25,at=(-2.12,1.06,0),lean=-7,emo='nervous'); cart(s,c_,lambda t:1.,sp=.8); y.do(q-.3,dur=.4,at=(-4.0,1.2,0)); s.sfx(q,'heartbeat',4); s.sfx(q+.1,'shoe_squeak',-10); ap(s,0,-3.2,1.3,1.1,1.75); ap(s,.03,-3.2,1.3,1.1,1.95,dur=D)
@shot('C09b','c09:so-0.14')
def _(s):   # the ONE person
    s.plate('wing_l'); s.cx0=-1.5; W0=s.T; D=s.dur; k=W0('c09:one')-.1; m=mayaf(s,look=(-.5,.7),emo='cry'); n=sienp(s,m,look=(-.6,.6),emo='nervous'); tubes(s); m.sob(0,D+1,1.); m.do(k,dur=.3,look=(-.15,.5),emo='sad',hroll=5); s.prop(lambda c,t:c.drawCircle(*(lambda b,u:(b[0],b[1]+b[2]*.34*u))(bpx(m,'head',(-8,-5,20))(t),(t*.8)%1),9*(1-(t*.8)%1)+3,fill('8fd3ff')),'mid'); s.sfx(k,'heartbeat',4); s.sfx(k+.9,'heartbeat',4); hush(s,.2,.6,.5,.45); ap(s,0,-1.45,1.5,.60,2.4); ap(s,.03,-1.48,1.5,.68,4.2,dur=D)
