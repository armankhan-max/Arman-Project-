import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def yc(s,plate='plaza_cu',emo='sad',blur=2,order=1,yaw=0,**k):
    s.plate(plate,blur=blur); y=s.actor('tum',(0,10.3,1.0),yaw=yaw,emo=emo,order=order,cast='tumz',**k); y.blinks=[]; y.do(-1,dur=.01,red=.9,gloss=.8); return y
def settle(s,n=90,seed=4,top=0,v=90,layer='front',k=1.):
    """confetti sinking slowly to the floor"""
    q=random.Random(seed); D=[(q.uniform(0,PW),q.uniform(-.2,1.)*PH,q.uniform(.6,1.3),q.uniform(6,14)*k,q.uniform(0,6),q.choice(('ffd23f','ff6f61','35b56c','5fb8ff','ffffff','b58cff'))) for _ in range(n)]
    def f(c,t):
        for x,y,w,r,a,col in D: c.save(); c.translate(x+26*math.sin(t*1.6*w+a),y+v*t*w); c.rotate(math.degrees(a+t*1.8*w)); c.scale(1,.3+.7*abs(math.cos(a+t*2.4*w))); c.drawRect(sk.Rect.MakeLTRB(-r,-r*.6,r,r*.6),stroke(INK,2)); c.drawRect(sk.Rect.MakeLTRB(-r,-r*.6,r,r*.6),fill(col)); c.restore()
    s.prop(f,layer)
def red04(t): return ('0.4',9)
@shot('C01','c01-0.10')
def _(s):   # ding. one dollar
    s.plate('plaza_cu',blur=16,fg=False); D=s.dur; W0=s.T; k=.10; n0=614238; pr=lambda t:(0,0,1.8*math.sin(t*50)*max(0,1-(t-k)/.35) if t>k else 0)
    def scr(c,t):
        wallp(c,1,t); v=n0+(t>k+.9); z=1+.10*max(0,1-abs(t-k-.95)/.12); c.save(); c.translate(0,150); c.scale(z,z); txt(c,f'${v:,}',3,27,74,'2a1f6a',.5,1,.5); txt(c,f'${v:,}',0,24,74); c.restore()
        if t>k: u=back(clamp((t-k)/.3),1.5); q=1.0+.12*max(0,1-abs(t-W_ONE)/.14); c.save(); c.translate(0,-110-160*(1-u)); c.scale(1.04*q,1.04*q); c.drawRoundRect(sk.Rect.MakeXYWH(-174,-96,348,192),34,34,fill('1a1140',.3,blur=9)); c.drawRoundRect(sk.Rect.MakeXYWH(-174,-102,348,192),34,34,fill('ffffff',.98)); coinic(c,-112,-6,44); txt(c,'+$1',-54,31,100,'2f9f5f',0.); c.restore()
    W_ONE=W0('c01:one')+.05
    phoneh(s,scr,x=985,y=600,k=1.12,ang=-4,grip_y=150,follow=pr,zoom=((0,0,1.,0,0),(0,0,1.18,0,-90))); ding(s,k,4); s.sfx(k,'phone_buzz',-6); s.sfx(W_ONE,'coin_ding',-4); s.cam(0,.5,.5,1.2)
@shot('C02','c02-0.12')
def _(s):   # dead silence
    s.plate('plaza_wide'); D=s.dur; W0=s.T; el(s,lambda t:'89:59',red=red04); mob(s,(-9.5,9.5,-8.5,7.2),150,180,seed=3,hop=0,pose=('rest','rest','rest','rest')); stage3(s,'shock','shock','shock'); settle(s,110,4,0,70); s.sfx(.1,'wind_soft',-3); s.sfx(D*.62,'coo',-4); x=s.project(0,11.5,3.6); s.cam(0,x[0],x[1],1.55); s.cam(0,x[0],x[1]+60,1.08,dur=D)
@shot('C03','c02:entire-0.16')
def _(s):   # nobody moves, one paper flake lands on a nose
    s.plate('plzb_ots'); D=s.dur; mob(s,(-9,9,-8,7.6),150,0,emo=('shock','wow','hurt','shock'),seed=5,hop=0,pose=('rest','hidemouth','rest','chest2')); settle(s,60,7,0,80,'front',1.3); s.sfx(.2,'clink',-14); s.cam(0,.44,.82,1.6); s.cam(0,.50,.82,1.72,dur=D)
@shot('C04','c03-0.14')
def _(s):   # the giant check sinks
    s.plate('plzb_hcu',blur=1); D=s.dur; W0=s.T; h=host(s,(2.15,10.1,1.0),yaw=-8,emo='shock',order=2); k=W0('c03:lowers')-.1; h.do(-1,dur=.01,mopen=.1); dy=lambda t:-15-33*smooth((t-k)/.9); chkhold(s,h,lambda t:(0,dy(t),0),.72,lambda t:-11*smooth((t-k)/.9)+1.2*math.sin(t*2),'front'); h.do(k,dur=.5,emo='sad',hpitch=8,sh=-2); settle(s,40,9,0,80,'back',1.4); s.sfx(k,'slide',-9); s.sfx(k+.7,'crinkle2',-8); hcam(s,h,1.0,1.3,dy=(150,110))
@shot('C05','c03:looking-0.12')
def _(s):   # genuinely heartbroken
    s.plate('plzb_hcu',blur=3); D=s.dur; W0=s.T; h=host(s,(2.15,10.1,1.0),yaw=-6,emo='hurt',order=2); k=W0('c03:heartbroken')-.1; h.do(-1,dur=.01,hpitch=5,mopen=0); h.touch(.2,'R',lambda t:h.bone('chest',t,(3,2,19)),.35,'flat'); h.do(k,dur=.3,emo='cry',mopen=0,tear=.8,hroll=-7); h.sob(k+.1,D,.8); s.sfx(k,'sad_hit',-7); s.sfx(k+.4,'drip1',-2); hcam(s,h,1.35,1.7,dy=(50,25))
@shot('C06','c04-0.14')
def _(s):   # bright red, stinging like fire
    y=yc(s,emo='hurt',blur=4); D=s.dur; W0=s.T; r=W0('c04:red')-.05; f_=W0('c04:fire')-.1; y.do(-1,dur=.01,red=1.,mopen=0,wob=.6); [y.blink(.25+.22*i,'RL',.05,.05,.07) for i in range(3)]; y.do(r,dur=.15,eye=1.25,browh=6); [y.blink(W0('c04:stinging')+.2*i,'RL',.05,.06+.02*i,.06) for i in range(3)]; y.do(W0('c04:stinging')-.05,dur=.2,tear=.9,emo='hurt',L=(20,4,22,'open',0),R=(20,4,22,'open',0)); y.wob(W0('c04:stinging'),D,'armR' if 0 else 'hroll',2.4,7); E=lambda t,sg:y.bone('head',t,(sg*10,2,25))[1:3]
    def fl(c,t):
        u=clamp((t-f_+.25)/.3); z=s.ppm(0,10.3,2.)/100
        if u<=0: return
        for sg in(-1,1):
            x,yy=y.bone('head',t,(sg*20,1,22))[1:3]; yy-=0*z
            for j,(w,h_,col) in enumerate(((8.5,15,'ff5a2a'),(5.6,10,'ffb02e'),(2.8,5.5,'fff3a0'))): q=h_*z*u*(1+.16*math.sin(t*19+j*2+sg)); p=spline([(x-w*z*.5,yy),(x-w*z*.42,yy-q*.45),(x+2*z*math.sin(t*13+j),yy-q),(x+w*z*.46,yy-q*.42),(x+w*z*.5,yy),(x,yy+2.2*z)],True,.17); c.drawPath(p,stroke(INK,5)) if j==0 else None; c.drawPath(p,fill(col))
    s.prop(fl,'front'); [s.sfx(W0('c04:stinging')+.2*i,'pop',-15) for i in range(5)]; s.sfx(f_-.2,'steamhiss',-5); hcam(s,y,1.45,1.9,dy=(30,-5))
def trio(s,plate='plzb_duo',ye='hurt',ne='determined',he='sad',hx=1.35,nx=-.95,**k):
    s.plate(plate,**k); y=s.actor('tum',(0,10.3,1.0),yaw=0,emo=ye,order=3,cast='tumz'); y.blinks=[]; y.do(-1,dur=.01,red=.8,gloss=.7); n=nad(s,(nx,10.2,1.0),yaw=10,emo=ne,order=4); h=host(s,(hx,10.3,1.0),yaw=-20,emo=he,order=1); return y,n,h
@shot('C07','c05-0.14')
def _(s):   # Nadia storms across and takes the microphone
    y,n,h=trio(s,hx=1.55,nx=-1.5); D=s.dur; W0=s.T; k=W0('c05:grabs')+.02; e=W0('c05:hand')-.05; n.walk(-.1,k-.02,(.80,9.75,1.0)); n.do(k-.02,dur=.15,yaw=58); h.do(-1,dur=.01,hpitch=8); h.touch(-1,'R',lambda t:h.bone('chest',t,(-15,2,26)),.01,'grip'); M=lambda t:h.bone('wrR',t,(0,4,3)); n.touch(k-.22,'L',lambda t:M(min(t,k+.28)),.22,'grip'); micf(s,h,'R',-8,t1=k+.28); h.touch(k+.30,'R',None,.3); h.do(k+.15,dur=.12,emo='shock',lean=-8,hpitch=-4); h.do(k+.3,dur=.3,R=(8,-8,28,'open',0)); n.touch(k+.28,'L',None,.18); n.do(k+.28,dur=.22,L=(8,-4,28,'grip',0),lean=-7,emo='smug',hroll=-5); micf(s,n,'L',12,t0=k+.28); n.do(e+.1,dur=.3,yaw=14); y.do(k,dur=.3,look=(.7,0),hyaw=14); s.sfx(0,'footsteps_run',-4); s.sfx(k+.26,'whoosh_fast',-3); s.sfx(k+.28,'catch',0); s.sfx(k+.35,'metalcreak' if 0 else 'clang',-15); x=s.project(.55,10.1,2.0); s.cam(0,x[0]-60,x[1]+10,1.05); s.cam(0,x[0]+40,x[1]-20,1.4,dur=D)
def armed(s,plate='plzb_ncu',ye='hurt',ne='determined',blur=1,x=-1.95):
    """Nadia's arm around your shoulders, microphone in her other hand"""
    s.plate(plate,blur=blur); y=s.actor('tum',(x+.36,10.3,1.0),yaw=-10,emo=ye,order=2,cast='tumz'); y.blinks=[]; y.do(-1,dur=.01,red=.75,gloss=.7); n=nad(s,(x-.36,10.25,1.0),yaw=10,emo=ne,order=1); return y,n
@shot('C08','c06-0.14')
def _(s):   # an arm around your shoulders
    y,n=armed(s,ye='hurt',ne='warm'); D=s.dur; W0=s.T; k=W0('c06:arm')-.12; m=W0('c06:yells')-.15; n.do(-1,dur=.01,R=(-2,-10,28,'grip',0),L=(10,10,16,'open',0)); n.touch(k,'L',lambda t:y.bone('shL',t,(2,1,9)),.28,'flat'); micf(s,n,'R',8); y.do(k+.24,dur=.14,side=-5,hroll=-8,lean=2,emo='shock'); y.do(k+.5,dur=.4,emo='curious',look=(-.7,.1)); n.do(k+.2,dur=.25,side=4,hroll=5); n.touch(m,'R',lambda t:n.bone('head',t,(-15,-33,26)),.25,'grip'); n.do(m,dur=.3,lean=-6,hpitch=-7,emo='grin',mopen=.05); s.sfx(k+.2,'thump',-5); s.sfx(k+.2,'sigh_cloth',-3); s.sfx(m+.3,'breath',0); s.sfx(m+.15,'clink',-9); a=s.project(-1.95,10.3,2.2); s.cam(0,a[0]+30,a[1]+60,1.0); s.cam(0,a[0],a[1]+30,1.25,dur=D)
@shot('C09','c07-0.18')
def _(s):   # CONGRATULATIONS!
    y,n=armed(s,ye='shock',ne='laugh'); D=s.dur; W0=s.T; n.mcap=1.; n.touch(-1,'L',lambda t:y.bone('shL',t,(2,1,9)),.01,'flat'); n.do(-1,dur=.01,R=(-2,-10,28,'grip',0)); micf(s,n,'R',10); k=.18; n.do(-1,dur=.01,lean=-4); n.do(k,dur=.14,lean=9,hpitch=-9,emo='laugh'); y.do(k,dur=.10,hroll=12,lid=.5,sh=5); y.do(k+.5,dur=.3,hroll=4,sh=0,emo='curious',look=(-.7,.1),browa=7); micwave(s,lambda t:n.bone('head',t,(-4,-10,26))[1:3],k,D,'back','ffe08a'); s.sfx(k,'thump',-1); s.sfx(k+.05,'crowd_gasp',-16); s.shake(k,10,.35); a=s.project(-1.95,10.3,2.3); s.cam(0,a[0]-20,a[1]+50,1.2); s.cam(0,a[0]-30,a[1]+40,1.4,dur=D)
@shot('C10','c07:most-0.14')
def _(s):   # the most expensive dollar in human history
    s.plate('plaza_low'); D=s.dur; W0=s.T; k=W0('c07:dollar')-.05
    def scr(c,t):
        c.drawRect(sk.Rect.MakeWH(880,570),sk.Paint(Shader=sk.GradientShader.MakeRadial((440,285),560,[hexc('8a4fe0').toColor(),hexc('221458').toColor()]))); c.save(); c.translate(440,300); c.rotate(t*14); [c.drawPath(poly([(0,0),(700*math.cos(a-.10),700*math.sin(a-.10)),(700*math.cos(a+.10),700*math.sin(a+.10))]),fill('ffe08a',.20)) for a in np.linspace(0,math.tau,13)[:-1]]; c.restore()
        u=back(clamp((t-.02)/.35),1.5); q=u*(1+.14*max(0,1-abs(t-k-.07)/.14)); c.save(); c.translate(440,320); c.rotate(-3+3*math.sin(t*2.4)); c.scale(q,q); coinic(c,0,0,172) if 0 else (c.drawCircle(0,0,186,stroke(INK,18)),c.drawCircle(0,0,186,fill('ffc93f')),c.drawCircle(0,0,150,stroke('e09a1f',11)),c.drawOval(sk.Rect.MakeLTRB(-120,-140,-40,-70),fill('ffffff',.75)),txt(c,'$1',0,70,200,'8a5210')); w=clamp((t-.3)/.2); p=poly([(-110,-172-60*(1-w)),(-136,-278-60*(1-w)),(-62,-226-60*(1-w)),(0,-304-60*(1-w)),(62,-226-60*(1-w)),(136,-278-60*(1-w)),(110,-172-60*(1-w))]); (c.drawPath(p,stroke(INK,16)),c.drawPath(p,fill('ffe08a')),[c.drawCircle(x,y-60*(1-w),13,fill(cc)) for x,y,cc in((-58,-194,'ff4f6d'),(0,-200,'3fb8ff'),(58,-194,'35c070'))]) if w>0 else None; c.restore(); [PR.sparkle(c,x,y,34*abs(math.sin(t*3+x)),1,'ffffff') for x,y in((130,120),(760,150),(700,470),(170,440))]
    bigscr(s,scr); stage3(s,'curious','laugh','shock'); crowdback(s,n=7,y=1400,ppm=430,seed=7,phones=1,layer='screen',hop=.5,t0=-2); s.sfx(.02,'whoosh_soft',-6); s.sfx(.3,'clink',-3); s.sfx(k,'coin_ding',2); s.sfx(k,'magic_shimmer',-9); x=s.project(0,13.2,5.9); s.cam(0,x[0],x[1]+110,1.15); s.cam(0,x[0],x[1]+40,1.5,dur=D)
@shot('C11','c07:human-0.14')
def _(s):   # and you start to laugh
    y,n=armed(s,ye='curious',ne='grin'); D=s.dur; W0=s.T; n.touch(-1,'L',lambda t:y.bone('shL',t,(2,1,9)),.01,'flat'); n.do(-1,dur=.01,R=(-2,-10,28,'grip',0)); micf(s,n,'R',10); k=W0('c07:history')-.05; n.mcap=1.; n.do(k,dur=.15,emo='laugh',hpitch=-8); y.do(-1,dur=.01,look=(-.7,.1),mopen=0,browa=7); y.do(.45,dur=.25,emo='warm',lid=.2); y.do(k+.15,dur=.25,emo='laugh',red=.5,tear=.3,hroll=-9); y.laugh(k+.2,D,1.); n.laugh(k+.4,D,.8); s.sfx(k,'thump',-3); s.shake(k,7,.3); a=s.project(-1.95,10.3,2.3); s.cam(0,a[0]-10,a[1]+50,1.2); s.cam(0,a[0]+20,a[1]+30,1.5,dur=D)
@shot('C12','c08-0.14')
def _(s):   # the whole plaza bursts
    s.plate('plzb_ots'); D=s.dur; W0=s.T; k=W0('c08:bursts')-.1; mob(s,(-9,9,-8,7.6),150,0,emo=('laugh','grin','laugh','happy'),seed=5,hop=.13,pose=('cheer','up','cheer','wave','upR','hips')); [confetti(s,k+.1*i,x,760,60,i) for i,x in enumerate((240,1680,960))]; s.sfx(0,'crowd_laugh',0); s.sfx(k,'crowd_cheer',-1); s.cam(0,.44,.76,1.6); s.cam(0,.50,.58,1.12,dur=D)
@shot('C13','c08:out-0.05')
def _(s):   # even the host
    y,n,h=trio(s,'plaza_stage',ye='laugh',ne='laugh',he='laugh',hx=.98,nx=-.80); D=s.dur; y.do(-1,dur=.01,red=.45,tear=.35); n.touch(-1,'L',lambda t:y.bone('shL',t,(-3,1,9)) if 0 else y.bone('shR',t,(0,2,9)),.01,'flat'); [a.laugh(0,D,1.) for a in(y,n,h)]; h.do(-1,dur=.01,pose='tummy'); y.do(-1,dur=.01,L=(-12,-30,18,'flat',0),R=(-10,-28,20,'flat',0),lean=5); confetti(s,.05,300,500,60,3); confetti(s,.25,1620,500,60,5); s.sfx(0,'crowd_laugh',-2); s.sfx(0,'crowd_cheer',-3); x=s.project(.05,10.3,2.0); s.cam(0,x[0],x[1],1.5); s.cam(0,x[0],x[1]+10,1.25,dur=D)
