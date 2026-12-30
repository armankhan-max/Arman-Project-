import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
def doors(s,an,closed='wing_l',t_mid=None):
    [swing(s,closed,(-4.7+g*.99,2.47),(-4.7+g*.005,2.47),2.22,lambda t,g=g:g*an(t),'back','7a2f2c') for g in(-1,1)]
def halfp(g,s_=1.): return lambda c,a=None,h=None,ang=0:(c.translate(0,14),c.rotate(g*6),draw_(c,g,s_))
def wtear(ch):
    for h,g in(('R',-1),('L',1)): ch.do(-1,dur=.01,**{h:(5,-22,24,'pinch',0)}); ch.hold(-1,h,halfp(g,.8))
@shot('D01','d01-0.12')
def _(s):   # click
    s.plate('wing_lo'); s.cx0=-3; W0=s.T; D=s.dur; k=W0('d01:click'); doors(s,lambda t:94*(1-smooth((t-k+.62)/.62))+3*math.sin(clamp((t-k)/.3)*9)*(t>k)*(1-clamp((t-k)/.3))); y=tyl(s,(-4.35,1.3,0),yaw=40,emo='angry',look=(.6,0),order=5); c_=s.actor('chloe',(-2.12,1.06,0),yaw=-36,emo='nervous',look=(-.7,.1),order=3); wtear(c_); m=mayaf(s,look=(-.7,.6),emo='sad'); n=sienp(s,m,emo='nervous',look=(-.8,.5)); tubes(s); q=W0('d01:smirks')-.15; c_.do(k,dur=.12,look=(-.9,.2)); c_.do(q,dur=.3,emo='smug',look=(-.6,.1),hroll=6,lean=-3); s.sfx(k-.6,'door_creak',-4); s.sfx(k,'metalsnap',2); s.sfx(k+.02,'thump',-6); ap(s,0,-4.0,1.6,1.15,1.65); ap(s,k+.1,-2.7,1.3,1.20,1.9,dur=.7)
@shot('D01b','d01:though-0.12')
def _(s):   # the hand has not been told
    s.plate('wing_l',blur=6,fg=False); W0=s.T; D=s.dur; a=W0('d01:shakes')-.2
    def f(c,t): j=7*(.35+.65*smooth((t-a)/.2)); x=1000+j*math.sin(t*41); y=640+j*.8*math.cos(t*47); c.save(); c.translate(x-40,y-10); c.rotate(-8+1.3*math.sin(t*39)*j/7); c.save(); c.translate(-20,330); c.scale(15,15); draw_(c,-1,1.); c.restore(); c.restore(); bighand(c,CL,x+20,y,24,146,'pinch',side='L',sleeve='ffffff',cuff='d92b4b')
    s.prop(f,'screen'); s.sfx(a,'crinkle1',2); s.sfx(a+.3,'crinkle2',-4); s.sfx(a-.1,'heartbeat',2); s.cam(0,.4,.5,1.2); s.cam(.02,.4,.5,1.3,dur=D)
@shot('D02','d02-0.52')
def _(s):   # the bodyguard
    W0=s.T; D=s.dur; q=W0('d02:bodyguard')-.1; y=cu(s,'wing_l','chloe',x=1120,y=1620,ppm=880,blur=6,z0=1.12,z1=1.22,cy=.43,yaw=-16,emo='smug',look=(-.5,.1)); wtear(y); y.do(-1,dur=.01,R=(12,-2,26,'pinch',0)); y.do(.55,dur=.2,hroll=-6,emo='smug',lean=3); y.do(q,dur=.2,hroll=6,hpitch=-4); y.wob(.5,D,'hyaw',4,1.4); s.sfx(.1,'dong_low',-10)
@shot('D02b','d02:what-0.12')
def _(s):   # what are you gonna do
    s.plate('wing_l'); s.cx0=-3; W0=s.T; D=s.dur; t2=W0('d02:tripwire')-.08; b=W0('d02:drop')-.08; y=tyl(s,(-3.95,1.25,0),yaw=46,hyaw=-16,emo='angry',look=(.6,.1),order=5); c_=s.actor('chloe',(-2.35,1.06,0),yaw=-40,emo='smug',look='tum',order=3); wtear(c_); m=mayaf(s,look=(-.7,.6),emo='scared'); n=sienp(s,m,emo='smug',look=(-.8,.5)); tubes(s); c_.do(.05,dur=.25,R=(26,-6,20,'pinch',0),L=(26,-6,20,'pinch',0),lean=4); c_.do(t2,dur=.2,lean=11,hpitch=5,pose='rest',emo='smug',R=(6,-22,24,'pinch',0),L=(6,-22,24,'pinch',0)); c_.do(b,dur=.25,lean=-4,hroll=8,emo='smug'); c_.hold(b+.15,'R',None); c_.do(b,dur=.2,R=(16,6,20,'pinch',0)); c_.do(b+.18,dur=.12,R=(18,0,22,'open',0)); y.do(t2+.1,dur=.08,lid=.4); y.do(t2+.3,dur=.3,look=(.6,-.5)); y.do(D-.9,dur=.3,look=(.6,.1))
    def fl(c,t):
        u=t-b-.15
        if u>0:
            x,yy,p=bpx(c_,'wrR',(0,-14,5))(b+.12); x1,y1,_=pk(s,-2.75,.95,.03); k=clamp(u/1.0); c.save(); c.translate(lerp(x,x1,k)+40*math.sin(u*7)*(1-k),lerp(yy,y1,k*k)); c.rotate(40*math.sin(u*6)*(1-k)-14); c.scale(p/100,p/100*(1-.62*k**6)); draw_(c,-1,.85); c.restore()
    s.prop(fl,'mid'); s.sfx(b+.2,'crinkle2',-4); s.sfx(b+1.15,'sigh_cloth',-10); ap(s,0,-3.0,1.2,1.16,1.95); ap(s,.03,-3.0,1.2,1.16,2.2,dur=D)
@shot('D03','d03-0.14')
def _(s):   # no yelling, no breath
    W0=s.T; D=s.dur; q=W0("d03:you#2")-.05; y=cu(s,'wing_lo','tum',x=1130,y=1620,ppm=890,blur=6,z0=1.16,z1=1.40,cy=.42,yaw=10,emo='dry',gl=1,look=(.4,.05)); y.blinks[:]=[1.1]; y.wob(0,D+1,'bulge',.05,.28); y.do(q,dur=.4,look=(.3,.0),emo='dry',browd=3); s.sfx(q,'heartbeat',2); s.sfx(q+1.5,'heartbeat',0); hush(s,0,.35,.5,.42)
@shot('D04','d04-0.12')
def _(s):   # quieter than quiet
    s.plate('wing_l'); s.cx0=-3; W0=s.T; D=s.dur; y=tyl(s,(-3.95,1.25,0),yaw=46,hyaw=-16,emo='dry',look=(.6,.1),order=5); c_=s.actor('chloe',(-2.35,1.06,0),yaw=-40,emo='smug',look='tum',order=3,L=(6,-22,24,'pinch',0)); c_.hold(-1,'L',halfp(1,.8)); m=mayaf(s,look=(-.7,.6),emo='sad'); n=sienp(s,m,emo='smug',look=(-.8,.5)); r=bree(s,WD['bree'],yaw=-50,emo='curious',look=(-.6,.1)); r.do(-1,dur=.01,R=(6,-4,32,'grip',0)); r.hold(-1,'R',phonep(1.0,rec=lambda:True)); tubes(s); q=W0('d04:quieter')-.1; c_.do(q,dur=.3,emo='nervous',lean=-3); n.do(q+.3,dur=.3,emo='nervous'); r.do(q+.4,dur=.3,emo='worried'); s.prop(lambda c,t:c.drawPath(spline([(1152+ (i-24)*50, 250+ (70*(1-smooth(t/1.6))+5)*math.sin(i*1.9+t*9)*math.exp(-((i-24)/13)**2)) for i in range(49)],False),stroke('ffffff',9,.8*(1-smooth((t-2.0)/.5)))),'mid') if 0 else None; s.sfx(.1,'wind_soft',-10); hush(s,.2,.42,.42,.45); ap(s,0,-2.4,1.3,1.12,1.45); ap(s,.03,-3.3,1.3,1.15,2.2,dur=D)
@shot('D05','d05-0.12')
def _(s):   # bag down, past her, down beside Maya
    s.plate('wing_l'); s.cx0=-3; W0=s.T; D=s.dur; b=W0('d05:down')+.02; w=W0('d05:walk')-.10; k=W0('d05:kneel')-.02; tubes(s); y=s.actor('tum',(-3.95,1.0,0),yaw=40,sit=.36,sitting=0,emo='dry',gl=1,pack=1,look=(.5,0),order=6); y.do(.05,dur=.25,R=(8,2,14,'grip',0)); y.do(b-.42,dur=.3,crouch=.20,lean=20,yaw=30,R=(10,-34,22,'grip',0)); y.do(b-.45,dur=.05,pack=0); y.do(b+.05,dur=.3,crouch=0,lean=0,pose='rest')
    def bg(c,t):
        u=clamp((t-b+.42)/.40); 
        if u<=0: return
        x0,y0,p=pk(s,-3.72,.9,.55*(1-smooth(u))+.0); c.save(); c.translate(x0,y0); c.rotate(-6*math.exp(-5*max(0,t-b))*math.cos((t-b)*16) if t>b else 0); c.scale(p/100*1.05,p/100*1.05); groundbag(c); c.restore()
    s.prop(bg,'mid'); c_=s.actor('chloe',(-2.75,1.35,0),yaw=-40,emo='nervous',look='tum',order=1,L=(6,-22,24,'pinch',0)); c_.hold(-1,'L',halfp(1,.8)); y.walk(w,k-.05,(-2.24,1.12,0)); y.do(w+.1,dur=.1,hyaw=-18); floorpose(y,k,'kneel',.4); y.do(k,dur=.4,yaw=50,hyaw=-36); y.do(k+.1,dur=.3,look=(.6,.1),emo='gentle'); c_.do(w+.45,dur=.6,ease='smooth',yaw=36,look=(.6,0),lean=-5,emo='shock',at=(-2.95,1.5,0)); c_.do(w+.45,dur=.05,mopen=0)
    m=mayaf(s,pin=0,look=(-.7,.6),emo='sad'); m.do(-5,dur=.01,R=(-8,-26,-15,'fist',0),L=(-8,-26,-15,'fist',0)); n=sienp(s,m,emo='nervous',look=(-.8,.4)); n.touch(w+.55,'R',None,.2); n.touch(w+.55,'L',None,.2); n.do(w+.5,dur=.45,sitting=0,at=(-.05,1.45,0),emo='worried',lean=0,look=(-.7,0)); n.do(w+.6,dur=.25,pose='chest2'); m.do(w+.75,dur=.3,R=(-6,-24,22,'relax',0),L=(-6,-26,22,'relax',0),emo='happycry',mopen=0); m.touch(k+.2,'R',lambda t:y.bone('elL',t,(0,0,5)),.3,'grip')
    s.sfx(b,'thump',0); s.sfx(b+.02,'sigh_cloth',-2); s.sfx(w+.05,'footsteps_walk',0); s.sfx(k+.2,'sigh_cloth',-6); ap(s,0,-3.6,1.2,1.02,1.75); ap(s,w,-3.0,1.2,.98,1.7,dur=.9); ap(s,k-.2,-1.8,1.3,.72,2.3,dur=.9)
@shot('D06','d06-0.12')
def _(s):   # two halves, brought together
    s.plate('wing_fl'); s.cx0=0; W0=s.T; D=s.dur; g=W0('d06:gather')-.05; k=W0('d06:halves')+.05; tb_=[(300,420,'e2574c',30),(1900,300,'4f86d8',-40),(1980,980,'f2b33d',150)]; s.prop(lambda c,t:[(c.save(),c.translate(x,y),(c.save(),c.rotate(r),c.scale(10,10),c.drawOval(sk.Rect.MakeLTRB(8,-5,22,5),fill(cc)),c.restore()),tubep(c,cc,10,r),c.restore()) for x,y,cc,r in tb_],'back')
    def f(c,t):
        v=1-smooth((t-g)/(k-g))
        for q in(-1,1): c.save(); c.translate(1010+q*(330*v+1.5),470+(70 if q<0 else -30)*v); c.rotate(q*(20*v)); c.scale(17,17); c.save(); c.translate(.6,.9); c.drawPath(poly([(q*14,-19)]+JAG+[(q*14,19)]),fill(INK,.22)); c.restore(); draw_(c,q,1.); c.restore()
        if t>k: PR.sparkle(c,1010,300,70*math.sin(math.pi*clamp((t-k)/.5)),1,'ffffff')
        for q,h in((-1,'R'),(1,'L')): bighand(c,CL,1010+q*(330*v+210),470+(70 if q<0 else -30)*v+300,22,-90+q*-16-q*14*v,'relax' if t<g else 'flat',side=h,sleeve='a9b0c4')
    s.prop(f,'screen'); s.sfx(g+.2,'crinkle1',2); s.sfx(k-.05,'crinkle2',0); s.sfx(k,'coin_ding',-12); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.14,dur=D)
@shot('D07','d07-0.14')
def _(s):   # wait outside
    s.plate('wing_l'); s.cx0=-1.8; W0=s.T; D=s.dur; tubes(s); y=s.actor('tum',(-2.24,1.12,0),yaw=50,sit=.36,sitting=1,emo='gentle',gl=1,look='maya',order=4); floorpose(y,-9,'kneel'); y.do(-1,dur=.01,hyaw=-36); m=mayaf(s,pin=0,emo='worried',look=(-.5,.4),yaw=-22); m.touch(-1,'R',lambda t:m.bone('chest',t,(-4,-13,16)),.01,'flat'); m.touch(-1,'L',lambda t:m.bone('chest',t,(7,-15,16)),.01,'flat'); s.prop(lambda c,t:(lambda b:(c.save(),c.translate(b[0],b[1]),c.scale(b[2]/100,b[2]/100),c.rotate(8),draw_(c,0,.62),c.restore()))(bpx(m,'chest',(2,-16,15))(t)),'mid') if 0 else None; y.touch(-1,'L',lambda t:m.bone('shR',t,(-2,-3,9)),.01,'flat'); m.nod(W0('d07:maya'),1,8); s.sfx(.1,'breath',-6); ap(s,0,-1.75,1.3,.74,2.6); ap(s,.03,-1.75,1.3,.76,2.9,dur=D)
@shot('D08','d08-0.42')
def _(s):   # Maya is out; the way out is not
    s.plate('wing_l'); s.cx0=-3.5; W0=s.T; D=s.dur; k=W0('d08:steps')-.05; doors(s,lambda t:70*math.exp(-2.4*max(0,t-.15))*abs(math.cos(max(0,t-.15)*3.1)),'wing_l') if 0 else None; y=tyl(s,(-2.0,1.0,0),yaw=-52,emo='dry',look=(-.6,0),order=5); y.walk(-.2,.9,(-2.6,.95,0)); y.do(0,dur=.1,hyaw=34); c_=s.actor('chloe',(-3.2,1.9,0),yaw=-30,emo='determined',look='tum',order=2); c_.walk(k-.1,k+.55,(-4.55,1.35,0)); c_.do(k+.55,dur=.3,yaw=44,emo='smug',pose='hips',look='tum'); s.sfx(.05,'doorrattle',-6); s.sfx(k,'footsteps_walk',-2); s.sfx(k+.6,'shoe_squeak',-8); s.prop(lambda c,t:(lambda q:c.drawRect(sk.Rect.MakeLTRB(*q),fill('fff6d8',.0)))( (0,0,1,1)),'back') if 0 else None; ap(s,0,-3.4,1.4,1.1,1.7); ap(s,.03,-3.7,1.4,1.1,1.95,dur=D)
@shot('D09','d09-0.14')
def _(s):   # all three of us?
    s.plate('wing_l'); s.cx0=-3.5; W0=s.T; D=s.dur; q=W0('d09:all')-.15; c_=s.actor('chloe',(-4.45,1.30,0),yaw=30,emo='smug',look=(.5,.0),pose='hips',order=4); y=tyl(s,(-2.75,.95,0),yaw=-44,hyaw=20,emo='bored',look=(-.6,.1),order=5); n=s.actor('sienna',(-1.35,1.30,0),yaw=-52,emo='smug',look='tum',pose='crossed',order=3); r=bree(s,(-.75,.95,0),yaw=-50,emo='smug',look='tum',order=4); r.do(-1,dur=.01,R=(6,-4,30,'grip',0)); r.hold(-1,'R',phonep(1.0,rec=lambda:True)); c_.do(.1,dur=.25,R=(10,-6,30,'open',0),lean=5); c_.do(q,dur=.3,R=(30,2,14,'open',0),L=(30,2,14,'open',0),emo='smug',hroll=-6); n.do(q,dur=.35,at=(-1.65,1.2,0)); r.do(q+.1,dur=.35,at=(-1.0,.9,0)); s.sfx(q,'shoe_squeak',-8); ap(s,0,-4.1,1.3,1.22,2.6); ap(s,q-.55,-4.0,1.3,1.22,2.7,dur=.1); ap(s,q-.3,-2.75,1.2,1.12,1.62,dur=.5)
def watchp(c,open_=0.,tick=0):
    """your watch, 30 cm across the screen; drawn from above"""
    for g in(-1,1): 
        c.save(); c.translate(0,g*7); c.rotate(g*-26*open_); st_=poly([(-3.4,0),(3.4,0),(2.9,g*15),(-2.9,g*15)]); c.drawPath(st_,stroke(INK,1.6)); c.drawPath(st_,fill('ff8a4a')); [c.drawCircle(0,g*(6+i*2.6),.55,fill('a84e26')) for i in range(3)]; c.restore()
    c.drawCircle(0,0,8.6,stroke(INK,2.)); c.drawCircle(0,0,8.6,fill('dfe5f2')); c.drawCircle(0,0,6.9,fill('ffffff')); [c.drawPath(poly([(5.4*math.sin(i*.5236),-5.4*math.cos(i*.5236)),(6.3*math.sin(i*.5236),-6.3*math.cos(i*.5236))],False),stroke(INK,.7)) for i in range(12)]; c.drawPath(poly([(0,0),(0,-4.6)],False),stroke(INK,.9)); c.drawPath(poly([(0,0),(3,1.2)],False),stroke(INK,1.1)); a=tick; c.drawPath(poly([(0,0),(5*math.sin(a),-5*math.cos(a))],False),stroke('ff4a5a',.5)); c.drawCircle(0,0,.7,fill(INK)); c.drawPath(spline([(-5,-2.6),(-3.6,-4.8),(-1.6,-5.8)],False),stroke('ffffff',1.1,.9))
@shot('D10','d10-0.62')
def _(s):   # the watch
    s.plate('wing_l',blur=9,fg=False); W0=s.T; D=s.dur; k=W0('d10:unclip')+.15; w=W0('d10:scratch')-.1; o=lambda t:smooth((t-k)/.3)
    def f(c,t):
        u=smooth((t-k-.25)/.5); y=560-150*u; bighand(c,CL,1010,880,27,-104,'relax',side='L',sleeve='a9b0c4')
        c.save(); c.translate(lerp(985,1070,u),lerp(910,560,u)); c.rotate(lerp(-14,20+3*math.sin(t*4),u)); c.scale(17,17); watchp(c,o(t),math.floor(t*2)*.5236); c.restore()
        bighand(c,CL,lerp(1420,1275,u)+(6*math.sin(t*22) if k-.3<t<k else 0),lerp(780,235,u),25,lerp(168,178,u),'pinch',side='R',sleeve='a9b0c4')
        if t>w: PR.sparkle(c,1030,520,90*math.sin(math.pi*clamp((t-w)/.5)),1,'ffffff')
    s.prop(f,'screen'); s.sfx(k,'metalsnap',0); s.sfx(k+.02,'clink',-6); s.sfx(w,'coin_ding',-6); [s.sfx(.2+i*.5,'clock_ticks',-16) for i in range(1)]; s.cam(0,.5,.5,1.1); s.cam(.02,.5,.5,1.2,dur=D)
@shot('D11','d11-0.62' if 0 else 'd10.end+0.02')
def _(s):   # I can wait
    W0=s.T; D=s.dur; a=W0('d11:i')-.12; y=cu(s,'wing_r','tum',x=1130,y=1610,ppm=885,blur=6,z0=1.14,z1=1.30,cy=.43,yaw=-14,emo='bored',gl=1,look=(-.5,.05)); y.do(.0,dur=.01,R=(4,-24,26,'grip',0)); y.do(.1,dur=.4,pose='pockets'); y.do(W0('d11:call'),dur=.25,hroll=5); y.do(a-.3,dur=.3,look=(0,0),emo='dry',hroll=0); y.do(a+.25,dur=.3,emo='smug',browd=6); s.sfx(a-.05,'dong_low',0)
