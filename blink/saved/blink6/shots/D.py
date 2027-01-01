import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
DO=(-2.05,-4.55,0); SY=.40
def sofa2(s,plate='pentd_mid',ye='happy',blur=0,cast='tumb',x=-.95,yaw=6,**k):
    s.plate(plate,blur=blur); y=s.actor('tum',(x,2.66,0),yaw=yaw,emo=ye,sit=.46,order=3,cast=cast,**({'gl':1,**k} if cast=='tumb' else k)); y.do(-1,dur=.01,pose='lap'); return y
def bgl(c,t,s=1.,gleam=0.):
    """the custom blue-light glasses, flat, 400 wide"""
    c.save(); c.scale(s,s)
    for sg in(-1,1):
        c.drawPath(spline([(sg*182,-14),(sg*236,-34),(sg*258,-4)],False),stroke(INK,26)); c.drawPath(spline([(sg*182,-14),(sg*236,-34),(sg*258,-4)],False),stroke('2f7dff',13)); c.drawCircle(sg*102,0,84,stroke(INK,34)); c.drawCircle(sg*102,0,84,fill('5fb0ff',.75)); c.drawCircle(sg*102,0,84,stroke('2f7dff',18)); c.save(); p=sk.Path(); p.addCircle(sg*102,0,74); c.clipPath(p,True); x=sg*102-130+260*gleam; c.drawPath(poly([(x-26,-90),(x+26,-90),(x-14,90),(x-66,90)]),fill('ffffff',.75)); c.drawPath(poly([(sg*102-52,-34),(sg*102-20,-62)],False),stroke('ffffff',13,.9)); c.restore()
    q=spline([(-26,-10),(0,-26),(26,-10)],False); c.drawPath(q,stroke(INK,28)); c.drawPath(q,stroke('2f7dff',14)); c.restore()
def gcase(s_=1.):
    def f(c,a=None,h=None,ang=0): c.save(); c.scale(s_,s_); R(c,-15,-8,30,13,5,'2f7dff',2.6); R(c,-15,-2,30,2,.5,'ffe08a',1.); c.drawCircle(0,-1,2.6,fill('ffe08a')); c.restore()
    return f
@shot('D01','d01-0.14')
def _(s):   # the next morning: two familiar coats at your door
    s.plate('pentd_door'); D=s.dur; W0=s.T; d=s.actor('doc',(-2.0,-6.2,0),yaw=4,emo='happy',order=1,gl=1,speaker='DOC'); r=s.actor('res',(-1.72,-6.6,0),yaw=2,emo='happy',order=0); d.walk(-.2,1.25,(-2.12,-4.1,0)); r.walk(.15,1.75,(-1.42,-4.35,0)); d.do(1.25,dur=.2,yaw=6); r.do(1.75,dur=.2,yaw=8); k=W0('d01:sleep')-.1; d.do(-1,dur=.01,L=(-5,-14,26,'grip',0),R=(-5,-14,26,'grip',0)); r.do(1.6,dur=.25,pose='wave'); g=lambda t:d.bone('chest',t,(0,-15,31))[1:3]
    def bx(c,t): x,y=g(t); z=s.ppm(*d.pos.at(t))/100; c.save(); c.translate(x,y); c.scale(z,z); R(c,-17,-9,34,17,4,'2f7dff',2.6); R(c,-17,-2.4,34,2.4,.6,'ffe08a',1.2); [c.drawPath(limb([(sx*19,-3+j*4),(sx*13.5,-3+j*4)],[2.4,2.2]),stroke(INK,1.8)) or c.drawPath(limb([(sx*19,-3+j*4),(sx*13.5,-3+j*4)],[2.4,2.2]),fill('ffffff')) for sx in(-1,1) for j in(0,1,2)]; c.restore()
    s.prop(bx,'front'); s.sfx(0,'shop_bell',-4); s.sfx(0,'door_creak',-9); s.sfx(.1,'footsteps_walk',-5); s.sfx(0,'birds_day',-8); x=s.project(-1.85,-4.6,1.1); s.cam(0,x[0],x[1],1.05); s.cam(0,x[0]+10,x[1]-20,1.4,dur=D)
@shot('D02','d01:deliver-0.14')
def _(s):   # a case opens: custom blue-light glasses
    s.plate('pentd_door',blur=18,fg=False); D=s.dur; W0=s.T; k=.18; b=W0('d01:blue-light')-.05
    def f(c,t):
        u=back(clamp((t-k)/.35),1.15); c.save(); c.translate(960,640); z=1.28+.05*t; c.scale(z,z); c.rotate(-2+1.2*math.sin(t*1.6)); h=300*u
        if u>.03: p=poly([(-330,-60),(330,-60),(300,-60-h),(-300,-60-h)]); c.drawPath(p,stroke(INK,18)); c.drawPath(p,fill('2f6fe8')); q=poly([(-300,-72),(300,-72),(276,-42-h),(-276,-42-h)]); c.drawPath(q,fill('ffe9c8'))
        R(c,-340,-60,680,250,34,'2f7dff',16); R(c,-310,-44,620,176,26,'ffe9c8',7); [c.drawPath(spline([(-290+j*145,-30),(-250+j*145,50),(-290+j*145,122)],False),stroke('f2cfa0',7)) for j in range(5)]
        v=clamp((t-k-.12)/.3); c.save(); c.translate(0,44-46*back(v,1.4)-6*math.sin(t*2)); gl=((t-b)/.55) if t>b else -1; bgl(c,t,1.0,gl if 0<=gl<=1.4 else -3); c.restore(); R(c,-340,112,680,80,26,'2f7dff',14); c.drawCircle(0,152,20,stroke(INK,8)); c.drawCircle(0,152,20,fill('ffd25a')); c.restore(); [PR.sparkle(c,x,y,(54+10*i)*abs(math.sin((t-b)*3+i)),1,'ffffff') for i,(x,y) in enumerate(((620,420),(1330,440),(1010,330))) if t>b]
        for sx in(-1,1):
            for j in range(3): g=limb([(960+sx*520,690+j*72),(960+sx*462,676+j*72),(960+sx*400,682+j*72)],[46,46,38]); c.drawPath(g,stroke(INK,17)); c.drawPath(g,fill('ffffff'))
    s.prop(f,'screen'); s.sfx(k,'clink',-2); s.sfx(k+.05,'whoosh_soft',-9); s.sfx(b,'magic_shimmer',-4); s.cam(0,.5,.5,1.2)
@shot('D03','d01:glasses-0.10')
def _(s):   # on they go
    y=sofa2(s,'pentd_cu','curious',1,cast=None,x=-1.0,yaw=0); D=s.dur; W0=s.T; k=W0('d01:loft')-.15; y.do(-1,dur=.01,red=.35,emo='warm',look=(0,-.3)); y.cast2=None
    G=lambda t:y.bone('head',t,(0,lerp(-22,6.5,smooth(clamp(t/k))),25))
    def gf(c,t): p=G(t); z=s.ppm(-1.0,2.66,1.2)*y.look.h/100; c.save(); c.translate(p[1],p[2]); c.scale(z*.098,z*.098); bgl(c,t,1,(t-k-.05)/.4 if t>k else -3); c.restore()
    s.prop(gf,'front'); [y.touch(-1,hd,(lambda sg:lambda t:('px',G(t)[1]+sg*27*s.ppm(-1.0,2.66,1.2)*y.look.h/100,G(t)[2]+4,24))(sg),.01,'pinch') for hd,sg in(('R',-1),('L',1))]; y.touch(k+.15,'R',None,.3); y.touch(k+.15,'L',None,.3); y.do(k,dur=.2,emo='wow',look=(0,0),red=0,eye=1.2); y.do(k+.3,dur=.2,emo='happy'); s.sfx(k,'clink',-3); s.sfx(k+.05,'magic_shimmer',-6); hcam(s,y,1.1,1.5,dy=(50,25))
@shot('D04','d02-0.14')
def _(s):   # everything feels amazing
    y=sofa2(s,'pentd_mid','laugh',0); D=s.dur; W0=s.T; y.do(-1,dur=.01,lean=-9,L=(26,10,2,'relax',0),R=(26,10,2,'relax',0),emo='happy'); k=W0('d02:amazing')-.05; y.do(k,dur=.25,pose='up',emo='laugh'); y.wob(0,D,'hroll',5,1.6); H=lambda t:y.bone('head',t,(0,34,8))[1:3]; ts=[.1+.16*i for i in range(int((D-.1)/.16))]; flutter(s,y,.05,int((k-.05)/.16),.16,False); coinpop(s,H,ts,r=24,up=190); [s.sfx(t,'coin_ding',-13) for t in ts[::2]]; s.sfx(k,'magic_shimmer',-8); shn=s.project(-.9,4.8,2.2); s.prop(lambda c,t:rays(s,*shn,t) if 0 else shine(c,shn[0]+200,shn[1],700,.22,(255,240,200)),'back'); x=s.project(-.95,2.6,1.05); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1]-10,1.25,dur=D)
@shot('D05','d03-0.14')
def _(s):   # except...
    y=sofa2(s,'pentd_cu','happy',2,x=-1.0,yaw=0); D=s.dur; W0=s.T; k=W0('d03:something')-.1; b=W0('d03:bothering')-.1; y.do(k,dur=.35,emo='curious',look=(.3,-.2)); y.do(b,dur=.45,emo='worried',look=(-.5,-.4),hpitch=6,hroll=-5); y.touch(b,'R',lambda t:y.bone('chest',t,(4,3,18)),.4,'flat'); dark(s,lambda t:.28*smooth((t-k)/1.2)); s.sfx(k,'sad_hit',-15); s.sfx(b+.1,'heartbeat',-4); hcam(s,y,1.15,1.6,dy=(50,20))
@shot('D06','d04-0.14')
def _(s):   # friends wave, you never look up
    s.plate('town_long'); D=s.dur; W0=s.T; y0=s.project(0,0,0); S=globals().get('TLM')
    M=s.J if hasattr(s,'J') else {}; y=s.actor('tum',(-1.0,3.9,0),yaw=10,emo='neutral',order=5,cast='tumb',gl=1); y.walk(-.2,D+.2,(-1.35,.9,0)); y.do(-1,dur=.01,L=(-5,-9,30,'grip',0),R=(0,-26,18,'relax',0),hpitch=12,look=(0,-.7)); y.hold(-1,'L',phb(1.5)); flutter(s,y,.1,int((D-.1)/.2),.2,True,-15)
    for i,(nm,x,yy,yw) in enumerate((('sienna',-2.35,3.0,40),('noah',.15,3.3,-45),('g2',.45,2.2,-50))): a=s.actor(nm,(x,yy,0),yaw=yw,emo='happy',order=i); a.do(.15+.25*i,dur=.25,pose='wave'); a.do(1.2+.2*i,dur=.4,emo='hurt' if 0 else 'sad',pose='rest')
    s.sfx(0,'footsteps_walk',-3); s.sfx(0,'birds_day',-9); h=y.bone('head',0)[1:3]; s.cam(0,h[0]+30,h[1]+60,1.5); h=y.bone('head',D)[1:3]; s.cam(0,h[0]+110,h[1]+70,1.7,dur=D)
@shot('D07','d04:stopped-0.14')
def _(s):   # Nadia talks. you look at a screen
    y=sofa2(s,'pentd_mid','neutral',0,x=-1.5,yaw=26); D=s.dur; W0=s.T; n=nad(s,(-.42,2.66,0),yaw=-36,emo='warm',sit=.46,order=1); y.do(-1,dur=.01,L=(-4,-8,30,'grip',0),R=(0,-20,24,'relax',0),hpitch=11,look=(-.1,-.7)); y.hold(-1,'L',phb(1.5)); flutter(s,y,.1,int((D-.1)/.2),.2,True,-14); k=W0('d04:looking')-.1; n.mcap=.8; n.do(-1,dur=.01,browa=6,R=(10,0,26,'open',0),L=(18,4,22,'open',0)); n.wob(0,k,'armR' if 0 else 'hroll',4,1.8); [n.do(.08*i,dur=.07,mopen=(.5,.1,.35,.2)[i%4]) for i in range(int(k/.08))]; n.do(k,dur=.15,mopen=0,emo='curious'); n.touch(k,'R',lambda t:y.bone('head',t,(13+6*math.sin(t*13),4+2*math.cos(t*13),32)),.25,'open'); n.do(W0('d04:people')-.1,dur=.25,emo='sad'); s.sfx(k+.2,'whoosh_soft',-10); s.sfx(k+.6,'whoosh_soft',-12); x=s.project(-.98,2.6,1.08); s.cam(0,x[0],x[1],1.25); s.cam(0,x[0]-20,x[1]-10,1.55,dur=D)
@shot('D08','d05-0.16')
def _(s):   # sunday morning: dad at the door
    s.plate('pentd_door'); D=s.dur; W0=s.T; d=s.actor('dad',(-1.95,-6.3,0),yaw=3,emo='happy',order=2,speaker='DAD'); d.walk(-.1,1.5,(-1.95,-4.0,0)); d.do(1.5,dur=.2,yaw=8); b=W0('d05:holding')-.15; rbox3(s,d,lambda t:0,.44,'front'); d.do(b,dur=.25,lean=5,emo='grin'); d.do(b+.9,dur=.3,hroll=6,emo='warm',smile=.9,browh=4); s.sfx(0,'door_creak',-7); s.sfx(.1,'footsteps_walk',-5); s.sfx(.2,'bell',-12); s.sfx(0,'birds_day',-7); x=s.project(-1.95,-4.5,1.12); s.cam(0,x[0]+40,x[1]+10,1.05); s.cam(0,x[0],x[1]-40,1.75,dur=D)
@shot('D09','d05:warm-0.14')
def _(s):   # a warm box of homemade cinnamon rolls
    s.plate('pentd_door',blur=18,fg=False); D=s.dur; W0=s.T; k=.15; L=lambda t:smooth((t-k)/.45)
    def f(c,t):
        c.save(); c.translate(960,690); c.rotate(-2+1.2*math.sin(t*1.5)); rollb(c,t,1.22+.06*t,L(t),6,1.); z=1.22+.06*t
        for sx in(-1,1):
            for j in range(3): g=limb([(sx*360*z,(-60+j*66)*z),(sx*306*z,(-66+j*66)*z),(sx*250*z,(-60+j*66)*z)],[44,44,36]); c.drawPath(g,stroke(INK,17)); c.drawPath(g,fill('ffffff'))
        c.restore(); [PR.heart(c) if 0 else None]
    s.prop(f,'screen'); s.prop(lambda c,t:shine(c,960,560,760,.12*L(t),(255,214,150)),'screen'); s.sfx(k,'crinkle1',-3); s.sfx(k+.2,'steamhiss',-15); s.sfx(k+.3,'magic_shimmer',-12); s.cam(0,.5,.5,1.2)
def esc(s,plate='fesc_two',ye='neutral',de='happy',blur=0,box=True,**k):
    """dad left, you right on the bench of the fire escape; the box between them"""
    s.plate(plate,blur=blur,**k); y=s.actor('tum',(.22,-.66,0),yaw=16,emo=ye,sit=SY,order=3,cast='tumb',gl=1); d=s.actor('dad',(-.92,-.66,0),yaw=5,emo=de,sit=SY,order=2,speaker='DAD'); d.do(-1,dur=.01,R=(-2,-24,24,'flat',0),L=(-2,-22,26,'flat',0)); y.do(-1,dur=.01,L=(-3,-6,32,'grip',0),R=(0,-22,24,'relax',0)); y.hold(-1,'L',phb(1.5)); return y,d
def boxb(s,lid=lambda t:1.,X=-.36,Y=-.72,layer='front'):
    """the open box standing on the bench between them"""
    def f(c,t):
        x,y=s.project(X,Y,.42); z=s.ppm(X,Y,.42)/100*.40; c.save(); c.translate(x,y-12*z); c.scale(z,z); L=lid(t); h=44*L
        if L>.02: p=poly([(-50,-26),(50,-26),(54,-26-h),(-54,-26-h)]); c.drawPath(p,stroke(INK,6)); c.drawPath(p,fill('f4d0a0')); [(c.drawCircle(-32+i*32,-27,15.5,stroke(INK,5)),c.drawCircle(-32+i*32,-27,15.5,fill('dd8f45')),c.drawOval(sk.Rect.MakeLTRB(-41+i*32,-40,-23+i*32,-31),fill('fff8ee'))) for i in range(3)]; [c.drawPath(spline([(-26+i*26+6*math.sin(((t*.5+i/3)%1)*7+i+j),-50-60*((t*.5+i/3)%1)-j*7) for j in range(5)],False),stroke('ffffff',6,.65*math.sin(((t*.5+i/3)%1)*math.pi))) for i in range(3)]
        R(c,-50,-26,100,38,4,'e0a868',6); c.drawRect(sk.Rect.MakeXYWH(-6,-24,12,35),fill('ff7a6a')); (R(c,-52,-32,104,9,3,'f0c48c',5) if L<=.02 else None); c.restore()
    s.prop(f,layer)
@shot('D10','d06-0.14')
def _(s):   # the two of you on the fire escape
    y,d=esc(s,'fesc_wide','neutral','happy'); D=s.dur; W0=s.T; boxb(s,layer='mid'); y.do(-1,dur=.01,look=(.6,.5),hpitch=-8,hyaw=14); d.do(.3,dur=.3,look=(.7,0),hyaw=16); s.sfx(0,'birds_day',-4); s.sfx(.2,'seat_creak',-8); x=s.project(.3,-.6,1.1); s.cam(0,.5,.5,1.0); s.cam(0,x[0]+30,x[1]-10,1.5,dur=D)
@shot('D11','d06:talk-0.14')
def _(s):   # like you used to
    s.plate('kit_dwide'); D=s.dur; d=s.actor('dad',(-.42,1.35,0),yaw=30,emo='laugh',order=2,sit=.42,speaker='DADQ'); t8=s.actor('tum8',(.42,1.35,0),yaw=-30,emo='laugh',order=3,sit=.66,speaker='T8'); [s.prop(lambda c,t,X=X:at3 and None,'mid') for X in ()]; d.do(-1,dur=.01,R=(-6,-4,28,'pinch',0)); t8.do(-1,dur=.01,R=(-6,-4,26,'pinch',0),L=(-6,-6,26,'pinch',0)); rl=lambda c,a=None,h=None,ang=0:(c.drawCircle(0,-4,7.5,stroke(INK,2.4)),c.drawCircle(0,-4,7.5,fill('dd8f45')),c.drawPath(spline([(5.6*(1-j/14)*math.cos(j*.8),-4+5.6*(1-j/14)*math.sin(j*.8)) for j in range(14)],False),stroke('8a4418',1.6)),c.drawOval(sk.Rect.MakeLTRB(-4.5,-11,3.5,-7),fill('fff8ee'))); d.hold(-1,'R',rl); t8.hold(-1,'R',rl); [a.laugh(0,D,1.) for a in(d,t8)]; s.grade(sat=.55,tint=(1.10,.98,.78),sepia=.35)
    def vg(c,t): c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1120,[sk.Color(255,240,214,0),sk.Color(255,240,214,0),sk.Color(255,244,224,255)],[0,.62,1]))); c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',max(0,.8-t/.25)))
    s.prop(vg,'screen'); s.sfx(0,'magic_shimmer',-8); s.sfx(.2,'crowd_laugh',-24); x=s.project(0,1.35,.95); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1]-5,1.7,dur=D)
@shot('D12','d07-0.14')
def _(s):   # but you stare up at the streetlamp
    y,d=esc(s,'fesc_cu','determined','happy'); D=s.dur; W0=s.T; d.do(-1,dur=.01,alpha=0); k=W0('d07:staring')-.1; y.do(-1,dur=.01,emo='neutral',look=(-.4,-.2)); y.do(.12,dur=.22,look=(.7,.8),hpitch=-15,hyaw=14,emo='wow',mopen=0); y.do(k,dur=.2,eye=1.25); H=lambda t:y.bone('head',t,(8,0,24))[1:3]; s.prop(lambda c,t:[c.drawCircle(H(t)[0]+sg*30,H(t)[1]-16,9,fill('ffe9a0',.9)) for sg in ()],'front'); flutter(s,y,k,int((D-k)/.2)+1,.2,True,-14); s.sfx(0,'birds_day',-10); hcam(s,y,1.05,1.45,dy=(50,20),dx=(40,20))
@shot('D13','d07:streetlamp-0.12')
def _(s):   # the lamp, through fluttering lids
    s.plate('fesc_lamp'); D=s.dur; W0=s.T; p=s.project(3.2,-2.1,2.2); s.prop(lambda c,t:(shine(c,p[0],p[1],520,.20+.05*math.sin(t*9),(255,236,170)),shine(c,p[0],p[1],200,.16,(255,250,220))),'front'); fl=[.12+.2*i for i in range(6)]; eyelids(s,lambda t:1-.86*max([0]+[max(0,1-abs(t-k)/.07) for k in fl]),20); [s.sfx(k,'coin_ding',-12) for k in fl if k<D]; s.cam(0,p[0]-60,p[1]+60,1.1); s.cam(0,p[0],p[1]+30,1.4,dur=D)
def pcount(s,ts,n0,plate='fesc_cu',big=False,**k):
    s.plate(plate,blur=16,fg=False)
    def scr(c,t):
        n=n0+sum(1 for q in ts if t>=q); last=max([q for q in ts if t>=q],default=-9); wallp(c,1,t); z=1+.13*max(0,1-(t-last)/.16); c.save(); c.translate(0,150); c.scale(z,z); txt(c,f'${n:,}',3,27,68,'2a1f6a',.5,1,.5); txt(c,f'${n:,}',0,24,68); c.restore()
        for q in ts:
            u=(t-q)/.75
            if 0<u<1: c.save(); c.translate(0,20-330*u); e=back(clamp(u*4),1.5); c.scale(e,e); c.drawRoundRect(sk.Rect.MakeXYWH(-150,-58,300,116),34,34,fill('ffffff',.97*(1-u**3))); coinic(c,-88,0,38) if u<.8 else None; txt(c,'+$1',-36,28,82,'2f9f5f',0.,1,1-u**3); c.restore()
    phoneh(s,scr,x=985,y=590,k=1.1,ang=-4,grip_y=150,follow=lambda t:(0,0,1.3*math.sin(t*50)*max([0]+[max(0,1-(t-q)/.2) for q in ts if t>=q])),**k)
@shot('D14','d07:watching-0.12')
def _(s):   # the phone ticks up
    D=s.dur; W0=s.T; ts=[.15+.17*i for i in range(int((D-.1)/.17))]; pcount(s,ts,652310,zoom=((0,0,1.,0,0),(0,0,1.12,0,-60))); [s.sfx(t,'coin_ding',-9) for t in ts]; s.cam(0,.5,.5,1.2)
@shot('D15','d08-0.10')
def _(s):   # ding, ding, ding
    D=s.dur; W0=s.T; ts=[W0('d08')+.02,W0('d08:ding#2')+.02,W0('d08:ding#3')+.02]; pcount(s,ts,652338,zoom=((0,0,1.25,0,-60),)+tuple((t,.10,1.35+.14*i,0,-70) for i,t in enumerate(ts))); [ding(s,t,2) for t in ts]; [s.sfx(t,'pop',-8) for t in ts]; s.cam(0,.5,.5,1.2)
@shot('D16','d09-0.12')
def _(s):   # counting instead of listening
    y,d=esc(s,'fesc_twoc','neutral','happy'); D=s.dur; W0=s.T; k=W0('d09:instead')-.1; boxb(s); y.do(-1,dur=.01,look=(.7,.8),hpitch=-13,hyaw=14,emo='wow',mopen=0); flutter(s,y,.05,int(D/.2),.2,True,-15); coinpop(s,lambda t:y.bone('head',t,(0,34,8))[1:3],[.1+.2*i for i in range(int(D/.2))],r=17,up=130); d.do(-1,dur=.01,hyaw=15,look=(.7,.05),R=(12,-4,26,'open',0)); [d.do(.09*i,dur=.08,mopen=(.45,.1,.3,.15)[i%4]) for i in range(int(k/.09))]; d.do(.35,dur=.3,R=(20,6,22,'open',0)); d.do(k,dur=.3,mopen=0,emo='worried',R=(4,-20,24,'relax',0)); d.do(k+.6,dur=.3,emo='sad'); s.sfx(0,'birds_day',-10); x=s.project(-.32,-.6,1.06); s.cam(0,x[0],x[1],1.15); s.cam(0,x[0]-20,x[1]-10,1.4,dur=D)
@shot('D17','d10-0.12')
def _(s):   # dad looks at your phone
    y,d=esc(s,'fesc_twoc','wow','warm'); D=s.dur; W0=s.T; k=W0('d10:looks')-.1; boxb(s); y.do(-1,dur=.01,look=(.7,.8),hpitch=-13,hyaw=14,mopen=0); flutter(s,y,.05,int(D/.24),.24,True,-17); d.do(-1,dur=.01,hyaw=9,look=(.7,0)); d.do(k,dur=.3,look=(.8,-.5),hpitch=8,lean=6,emo='worried'); p=lambda t:y.bone('hand_L',t,(0,4,0))[1:3] if 0 else y.bone('wrL',t,(0,8,4))[1:3]; s.prop(lambda c,t:shine(c,*p(t),150,.35+.25*math.sin(t*26),(160,255,190)),'front'); h=d.bone('head',0)[1:3]; s.cam(0,h[0]+150,h[1]+70,1.35); s.cam(0,h[0]+90,h[1]+40,1.8,dur=D); s.sfx(k+.2,'sigh_cloth',-10)
@shot('D18','d10:slowly-0.12')
def _(s):   # the lid closes, slowly
    s.plate('fesc_twoc',blur=18,fg=False); D=s.dur; W0=s.T; a=.25; e=D-.35; L=lambda t:1-smooth((t-a)/(e-a))
    def f(c,t):
        c.save(); c.translate(960,700); c.rotate(-2); z=1.24; rollb(c,t,z,L(t),6,1-clamp((t-a)/(e-a)*1.3)); hy=lerp(-200-300,200,1-L(t))*z if L(t)<=.5 else (-200-300*(L(t)-.5)*2)*z
        for sx in(-1,1):
            for j in range(4): x=sx*(120+j*46)*z; g=limb([(x,hy-46),(x,hy-6),(x,hy+34)],[36,36,31]); c.drawPath(g,stroke(INK,16)); c.drawPath(g,fill('ffffff'))
            g=limb([(sx*190*z,hy-60),(sx*(230)*z,hy-190),(sx*330*z,hy-900)],[104,84,96]); c.drawPath(g,stroke(INK,17)); c.drawPath(g,fill('e08a3c'))
            for j in range(4): x=sx*(120+j*46)*z; g=limb([(x,hy-46),(x,hy-6),(x,hy+34)],[36,36,31]); c.drawPath(g,stroke(INK,16)); c.drawPath(g,fill('ffffff'))
        c.restore()
    s.prop(f,'screen'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Color4f=sk.Color4f(.42,.44,.72,.42*(1-L(t))),BlendMode=sk.BlendMode.kMultiply)) if 0 else None,'screen'); s.sfx(a,'slide',-9); s.sfx(e-.05,'paper_unfold',-9); s.sfx(e,'thump',-9); s.cam(0,.5,.5,1.2)
@shot('D19','d10:and-0.12')
def _(s):   # and says quietly...
    y,d=esc(s,'fesc_twoc','wow','sad'); D=s.dur; W0=s.T; k=W0('d11')-.05; boxb(s,lambda t:0); d.mcap=.55; y.do(-1,dur=.01,look=(.7,.8),hpitch=-13,hyaw=14,mopen=0); flutter(s,y,.1,int(D/.3),.3,False); d.do(-1,dur=.01,hyaw=6,look=(.1,-.6),hpitch=10); d.do(.5,dur=.35,hyaw=6,look=(.7,.05),hpitch=0,emo='warm',browa=9,smile=.35); h=d.bone('head',.8)[1:3]; s.sfx(.2,'breath',-6); s.cam(0,h[0]+70,h[1]+60,1.7); s.cam(0,h[0]+40,h[1]+30,2.1,dur=D)
@shot('D20','d11:maybe-0.14')
def _(s):   # maybe next sunday: an empty place on the bench
    y,d=esc(s,'fesc_two','neutral','sad'); D=s.dur; W0=s.T; boxb(s,lambda t:0,layer='mid'); d.do(-1,dur=.01,alpha=0); e=s.actor('dad',(-1.05,-1.0,0),yaw=-30,emo='sad',order=5,speaker='DAD'); e.mcap=.5; e.do(-1,dur=.01,hyaw=42,hpitch=6,look=(.5,-.1)); k=W0('d11:sunday')-.12; e.do(k,dur=.35,hyaw=0,hpitch=10,emo='sad'); e.walk(k+.15,D+1.0,(-2.3,-.9,0)); y.do(-1,dur=.01,look=(.7,.8),hpitch=-10,hyaw=20); y.do(k+.05,dur=.25,look=(-.3,0),hyaw=-14,hpitch=0,emo='curious'); y.do(k+.45,dur=.3,emo='worried',look=(-.8,0)); s.sfx(k+.15,'footsteps_walk',-6); s.sfx(.1,'sad_hit',-14); x=s.project(-.3,-.7,1.15); s.cam(0,x[0]-40,x[1]-20,1.25); s.cam(0,x[0]-10,x[1]+10,1.05,dur=D)
