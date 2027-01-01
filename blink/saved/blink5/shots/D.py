import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('D01','d01-0.14')
def _(s):   # and then...
    s.plate('bank_ext',blur=4); D=s.dur; y=you3(s,(59.9,-4.0,0),1,yaw=8,emo='neutral',order=2); y.do(-1,dur=.01,look=(0,0),pose='rest'); y.do(.28,dur=.4,emo='smug',hroll=5); hcam(s,y,2.2,2.7,dy=(60,40)); s.sfx(.3,'pop',-9); s.sfx(0,'birds_day',-10)
def cari(c,s=1.,col='2b48c0'):
    c.save(); c.scale(s,s); p=spline([(-62,10),(-58,-8),(-30,-12),(-16,-14),(8,-14),(22,-10),(52,-6),(64,2),(64,12),(-62,12)],True,.10); c.drawPath(p,stroke(INK,8)); c.drawPath(p,fill(col)); c.drawPath(poly([(14,-12),(2,-34)],False),stroke(INK,8)); c.drawPath(poly([(14,-12),(2,-34)],False),stroke('dff3ff',4)); R(c,-28,-26,12,15,4,'fff0d8',5); [(c.drawCircle(x,13,14,fill(INK)),c.drawCircle(x,13,7,fill('e9ecfa'))) for x in(-36,38)]; c.restore()
def lofti(c,s=1.): c.save(); c.scale(s,s); R(c,-44,-44,88,84,6,'ffb56a',8); [R(c,-36+i*26,-34,20,52,2,'bfe6ff',4) for i in range(3)]; R(c,-54,-54,108,13,4,'5b4a9e',7); R(c,-30,24,46,14,5,'ff6f61',5); c.restore()
def filmi(c,s=1.,t=0): c.save(); c.scale(s,s); R(c,-54,-36,108,70,8,'2b2f63',8); R(c,-46,-28,92,54,4,'9fd0ff',.01); c.drawPath(poly([(-12,-16),(18,0),(-12,16)]),fill('ffffff')); c.restore()
@shot('D02','d01:finally-0.14')
def _(s):   # everything goes into the basket: pay!
    s.plate('bank_ext',blur=16,fg=False); D=s.dur; W0=s.T; b=W0('d01:buy')+.02; K=[.10,.26,.42]
    def scr(c,t):
        c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),fill('eef0fb')); R(c,-200,-380,400,92,0,'5b48c8',.01); coinic(c,-146,-332,24); bars(c,-108,-344,(120,70),10,'c9c2ff',18)
        for i,(k,ic) in enumerate(zip(K,(lambda:cari(c,1.15),lambda:lofti(c,.95),lambda:filmi(c,1.05)))):
            z=pop(t,k,.26,1.8); c.save(); c.translate(0,-206+162*i); c.scale(max(.01,z),max(.01,z)); c.drawRoundRect(sk.Rect.MakeXYWH(-172,-70,344,142),28,28,fill('ffffff')); c.save(); c.translate(-76,4); ic(); c.restore(); bars(c,24,-16,(110,74),13,'c9cde8',26); q=pop(t,b+.10+.07*i,.2,2.2); 
            if q>0: c.save(); c.translate(126,38); c.scale(q,q); c.drawCircle(0,0,24,fill('35c070')); c.drawPath(poly([(-10,0),(-3,8),(11,-9)],False),stroke('ffffff',7)); c.restore()
            c.restore()
        pr=max(0,1-abs(t-b)/.10); c.save(); c.translate(0,300); c.scale(1-.08*pr,1-.08*pr); c.drawRoundRect(sk.Rect.MakeXYWH(-150,-48,300,96),48,48,fill('35c070' if t>b else 'ff7f3c')); txt(c,'$$$',0,24,66); c.restore()
    phoneh(s,scr,x=985,y=555,k=1.02,ang=-5,grip_y=150,thumb=lambda t:smooth((t-b+.22)/.20)*(1-smooth((t-b-.14)/.2)),zoom=((0,0,1.,0,0),(0,0,1.1,0,0))); [s.sfx(k,'pop',-6) for k in K]; s.sfx(b,'clink',0); s.sfx(b+.05,'coin_ding',-2); s.sfx(b+.1,'bills_flutter',-3); bills(s,lambda t:(985,820),(960,-200,900,260),b+.05,D,26,'screen',5,120,330,.9,60); s.cam(0,.5,.5,1.2)
def bow(c,s=1.,t=0):
    c.save(); c.scale(s,s)
    for g in(-1,1): p=spline([(0,0),(g*20,-20),(g*40,-16),(g*38,10),(g*18,12)],True,.17); c.drawPath(p,stroke(INK,5)); c.drawPath(p,fill('ff4f5f')); q=poly([(g*3,4),(g*20,34),(g*8,32)]); c.drawPath(q,stroke(INK,5)); c.drawPath(q,fill('e03a4c'))
    R(c,-9,-10,18,18,6,'ff7f8a',5); c.restore()
@shot('D03','d02-0.14')
def _(s):   # sleek, midnight blue
    s.plate('townb_car'); D=s.dur; W0=s.T; s.sfx(0,'whoosh_fast',-7); s.sfx(.15,'magic_shimmer',-6); a=s.project(5.9,-.3,.84); b=s.project(3.2,-.3,.78); [s.prop(lambda c,t,x=x,y=y,k=k:PR.sparkle(c,x,y,70*pop(t,k,.2,2.)*(1-smooth((t-k-.35)/.2)),1,'ffffff') if t>k else None,'front') for x,y,k in((a[0],a[1]-20,.55),(b[0],b[1],.3))]; x=s.project(4.4,-.5,.75); s.cam(0,x[0]-330,x[1]+20,1.75); s.cam(0,x[0]+120,x[1],1.5,dur=D)
def carclip(s):
    """rough outline of the car body in plate px (measured on the 640 preview)"""
    k=PW/640; return poly([(x*k,y*k) for x,y in((40,170),(78,156),(180,166),(300,166),(420,182),(490,186),(505,230),(480,236),(60,232))])
@shot('D04','d02:convertible-0.10')
def _(s):   # for Nadia, bow and all
    s.plate('townb_car'); D=s.dur; W0=s.T; k=W0('d02:nadia')-.12; n=nad(s,(3.05,1.35,0),yaw=-150,emo='wow',order=3,layer=1); y=you3(s,(2.15,1.45,0),1,yaw=30,emo='smug',order=2,layer=1); y.do(-1,dur=.01,R=(8,6,34,'open',0),look=(.6,.1)); B=s.project(4.95,.10,.92); s.prop(lambda c,t:(c.save(),c.translate(B[0],B[1]),c.rotate(3*math.sin(t*5)),bow(c,2.1,t),c.restore()),'front'); n.do(-1,dur=.01,pose='hidemouth'); n.mcap=.9; n.do(k-.1,dur=.25,yaw=-40,emo='happy',mopen=.7,pose='cheer'); n.jump(k,.24,.45); n.jump(k+.5,.18,.4); s.sfx(k,'kidscream',-15); s.sfx(k+.4,'boing',-12); confetti(s,k,960,420,40); x=s.project(3.6,.6,.95); s.cam(0,x[0]+40,x[1]+10,1.12); s.cam(0,x[0]+20,x[1]-50,1.25,dur=D)
def riders(s):
    M=s.meta['marks'] if hasattr(s,'meta') else None
    import json
    M=json.load(open(next(p for p in(f'{W5}/plates/townb_drv.json',f'{W5}/build/b/townb_drv.json') if os.path.exists(p))))['marks']; L_,Rr=M['seatL'],M['seatR']
    n=nad(s,(Rr[0]-.05,Rr[1],Rr[2]-.52),yaw=0,emo='grin',order=1,shadow=0,legs=0,layer=11); y=you3(s,(L_[0]-.05,L_[1],L_[2]-.52),1,yaw=0,emo='laugh',order=2,shadow=0,legs=0,layer=11)
    for a,yw in((n,8),(y,-8)): a.do(-1,dur=.01,yaw=yw)
    n.do(-1,dur=.01,R=(-4,-12,30,'grip',0),L=(4,-12,30,'grip',0)); y.do(-1,dur=.01,pose='up'); [a.wob(0,s.dur+1,'bob',1.3,6+i) for i,a in enumerate((n,y))]; [a.wob(0,s.dur+1,'hroll',5,2.1+i*.3) for i,a in enumerate((n,y))]; return y,n
W5=os.path.expanduser('~/glassgirl/films/blink5')
@shot('D06','d03-0.12')
def _(s):   # the loft
    s.plate('pent_wide'); D=s.dur; W0=s.T; n=nad(s,(1.55,.9,0),yaw=-150,emo='wow',order=3); y=you3(s,(2.8,-.1,0),1,yaw=-120,emo='grin',order=4); y.walk(-.2,D*.8,(.55,1.0,0),run=True); y.do(D*.75,dur=.25,yaw=-10,pose='wide',emo='laugh'); n.walk(-.1,D*.9,(1.45,1.9,0)); n.do(D*.5,dur=.3,pose='facepalm' if 0 else 'hidemouth'); s.sfx(0,'elevator_ding',-6); s.sfx(.1,'footsteps_run',-5); x=s.project(.6,2.4,1.3); s.cam(0,.5,.5,1.); s.cam(0,x[0]-60,x[1],1.2,dur=D)
@shot('D07','d03:with-0.10')
def _(s):   # floor to ceiling
    s.plate('pent_wide'); D=s.dur; W0=s.T; y=you3(s,(1.75,2.75,0),1,yaw=180,emo='happy',order=3); n=nad(s,(2.45,2.8,0),yaw=180,emo='happy',order=2); [a.do(-1,dur=.01,pose='rest') for a in(y,n)]; y.do(.35,dur=.35,R=(10,10,30,'open',0) if 0 else (34,14,10,'open',0)); w=s.project(1.7,2.8,1.1); s.cam(0,w[0],w[1],1.8); s.cam(0,w[0]-60,w[1]-130,1.35,dur=D); s.sfx(0,'wind_soft',-6); s.sfx(.2,'magic_shimmer',-12)
SC=((2.55,-3.17,2.77),(-2.55,-3.17,2.77),(-2.55,-3.17,.47),(2.55,-3.17,.47))
def movie(c,t,W_=1020,H_=460,prog=None,beat=None):
    """the film: a little rocket races past planets"""
    c.drawRect(sk.Rect.MakeWH(W_,H_),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,H_)],[hexc('2a1f7a').toColor(),hexc('e0508a').toColor()]))); q=random.Random(4)
    for i in range(50): x=(q.uniform(0,W_)-t*(60+240*q.random()))%W_; y=q.uniform(0,H_); c.drawCircle(x,y,q.uniform(1.5,4),fill('ffffff',.9))
    for i,(x0,y,r,a,b) in enumerate(((900,330,130,'ffb54a','ff7f5c'),(300,90,60,'7fe0d0','3fa8b8'),(1500,120,90,'ff9fd0','c860b0'))): x=(x0-t*90*(1+i*.3))%(W_+500)-250; c.drawCircle(x,y,r,fill(a)); c.drawCircle(x+r*.2,y+r*.18,r*.8,fill(b,.55)); c.drawOval(sk.Rect.MakeLTRB(x-r*1.6,y-r*.22,x+r*1.6,y+r*.22),stroke('fff0c0',r*.10)) if i!=1 else None
    X,Y=W_*.42+30*math.sin(t*1.3),H_*.48+46*math.sin(t*2.1); c.save(); c.translate(X,Y); c.rotate(8*math.cos(t*2.1)); fl=70+30*math.sin(t*31); p=poly([(-70,-20),(-70-fl,0),(-70,20)]); c.drawPath(p,fill('ffd25a')); p=spline([(-74,-30),(20,-34),(96,0),(20,34),(-74,30)],True,.14); c.drawPath(p,stroke(INK,9)); c.drawPath(p,fill('fff4e6')); [(c.drawPath(w,stroke(INK,8)),c.drawPath(w,fill('ff4f5f'))) for w in(poly([(-70,-28),(-96,-62),(-30,-32)]),poly([(-70,28),(-96,62),(-30,32)]))]; c.drawCircle(22,-2,17,stroke(INK,8)); c.drawCircle(22,-2,17,fill('7fd0ff')); c.restore()
    if prog is not None: u=prog(t); c.drawRoundRect(sk.Rect.MakeXYWH(60,H_-58,W_-120,14),7,7,fill('ffffff',.35)); c.drawRoundRect(sk.Rect.MakeXYWH(60,H_-58,(W_-120)*u,14),7,7,fill('ff4f5f')); c.drawCircle(60+(W_-120)*u,H_-51,16,fill('ffffff')); m=int(120*u+.5); txt(c,f'{m//60}:{m%60:02d}',60,H_-76,46,'ffffff',0.); txt(c,'2:00',W_-60,H_-76,46,'ffffff',1.)
    if beat is not None:
        for i in range(24): h=30+150*beat(t,i); c.drawRoundRect(sk.Rect.MakeXYWH(40+i*(W_-80)/24,H_-20-h,(W_-80)/24-10,h),8,8,fill(('ffd25a','7fe0d0','ff9fd0')[i%3],.88))
def glowm(s,a=.12,layer='front'): s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),sk.Paint(Color4f=sk.Color4f(.55+.25*math.sin(t*2.3),.45,.9+.1*math.sin(t*3.1),a*(.8+.2*math.sin(t*5.3))),BlendMode=sk.BlendMode.kPlus)),layer)
def popc(c,a=None,h=None,ang=0):
    """bucket of popcorn"""
    c.save(); c.translate(0,4); q=random.Random(5); [(c.drawCircle(x,y,3.6,stroke(INK,2)),) for x,y in((-7,-16),(0,-18),(7,-16),(-4,-20),(4,-20))]; [c.drawCircle(x,y,3.6,fill('fff0b8')) for x,y in((-7,-16),(0,-18),(7,-16),(-4,-20),(4,-20))]; p=poly([(-11,-14),(11,-14),(8,12),(-8,12)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('ffffff')); [c.drawPath(poly([(x,-14),(x+3.6,-14),(x*.75+2.6,12),(x*.75,12)]),fill('ff4f5f')) for x in(-9.5,-2,5.5)]; c.restore()
def viewers(s,ye='happy',ne='happy',yb=.20,yw=0):
    y=s.actor('tum',(0,yb,0),yaw=yw,emo=ye,sit=.54,order=2,layer=10); n=nad(s,(.98,yb,0),yaw=yw,emo=ne,sit=.54,order=1,layer=10); return y,n
@shot('D08','d03:home-0.16')
def _(s):   # the home theatre
    s.plate('cine_back'); D=s.dur; quad(s,SC,1020,460,lambda c,t:movie(c,t),'back'); y,n=viewers(s); [a.do(-1,dur=.01,yaw=s.dir_yaw((0,-1)) if 0 else 180,pose='lap') for a in(y,n)]; n.wob(0,D,'hroll',5,1.4); y.wob(0,D,'hroll',4,1.1); glowm(s,.10); s.sfx(0,'whoosh_soft',-6); s.sfx(.1,'timewarp',-14); x=s.project(0,-3.2,1.55); s.cam(0,x[0],x[1]+70,1.28); s.cam(0,x[0],x[1]+50,1.08,dur=D)
@shot('D09','d04-0.14')
def _(s):   # halfway through a two-hour movie
    s.plate('cine_back'); D=s.dur; W0=s.T; h=W0('d04:halfway')+.1; quad(s,SC,1020,460,lambda c,t:movie(c,t+3,prog=lambda t:lerp(.10,.5,smooth((t-3+.1)/(h+.35)))),'back'); y,n=viewers(s); [a.do(-1,dur=.01,yaw=180,pose='lap') for a in(y,n)]; glowm(s,.10); s.sfx(0,'timewarp',-9); x=s.project(0,-3.2,1.35); s.cam(0,x[0],x[1]+40,1.15); s.cam(0,x[0],x[1]+30,1.42,dur=D)
@shot('D10','d04:two-0.10')
def _(s):   # popcorn, glued to the picture
    s.plate('cine_front'); D=s.dur; y,n=viewers(s,'wow','happy'); y.do(-1,dur=.01,eye=1.15,look=(0,.1),R=(-4,-18,24,'relax',0),L=(4,-20,26,'grip',0)); y.hold(-1,'L',popc); n.do(-1,dur=.01,pose='lap',look=(0,.1)); [y.do(.1+.42*i,dur=.16,R=(-2,2,20,'pinch',0)) or y.do(.28+.42*i,dur=.16,R=(4,-16,26,'pinch',0)) for i in range(3)]; glowm(s,.13); x=s.project(.49,.3,1.15); s.cam(0,x[0],x[1],1.05); s.cam(0,x[0]-60,x[1]-10,1.28,dur=D); y.blinks=[]
@shot('D11','d05-0.14')
def _(s):   # wide-eyed, not one blink
    s.plate('cine_cu',blur=2); D=s.dur; W0=s.T; y=s.actor('tum',(0,.20,0),yaw=0,emo='wow',sit=.54,order=2); y.blinks=[]; k=W0('d05:staring')-.2; y.do(-1,dur=.01,eye=1.1,look=(0,.1),L=(4,-20,26,'grip',0),R=(-4,-20,24,'relax',0),mopen=.08); y.hold(-1,'L',popc); y.do(k,dur=.4,eye=1.42,browh=9,lid=0,red=.35); glowm(s,.14)
    def refl(c,t):
        for g in(-1,1): p=y.bone('head',t,(g*9.2,1.5,24))[1:3]; c.save(); c.translate(p[0],p[1]-6); c.scale(.085,.085); c.translate(-510,-230); c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeWH(1020,460),160,160),True); movie(c,t+5); c.restore() if 1 else None
    s.prop(refl,'front') if 0 else None; hcam(s,y,1.05,1.75,dy=(70,15)); s.sfx(k,'heartbeat',-5)
@shot('D12','d05:screen-0.10')
def _(s):   # dollars that never come: they fade out one by one
    s.plate('cine_cu',blur=2); D=s.dur; W0=s.T; y=s.actor('tum',(0,.20,0),yaw=0,emo='worried',sit=.54,order=2); y.blinks=[]; y.do(-1,dur=.01,eye=1.38,browh=6,lid=0,red=.5,look=(.6,.5),L=(4,-20,26,'grip',0),mopen=.0); y.hold(-1,'L',popc); k=W0('d05:costing')-.12; y.do(k,dur=.14,emo='shock',mopen=.3,look=(0,0),pose='wide' if 0 else None) if 0 else y.do(k,dur=.14,emo='shock',look=(0,0),eye=1.45); glowm(s,.12); h=y.bone('head',0,(30,20,0))[1:3]; q=random.Random(3); E=[(.05+.17*i,q.uniform(-1,1),q.uniform(.8,1.3)) for i in range(int(D/.17))]
    def f(c,t):
        for i,(a,b,v) in enumerate(E):
            u=(t-a)/1.15
            if 0<u<1: x=430+b*210+30*math.sin(u*5+i); yy=1000-560*u*v; c.save(); c.translate(x,yy); c.rotate(20*math.sin(t*4+i)); z=1.7; c.scale(z,z); PR.bill(c,1,60) if 0 else None; c.drawCircle(0,0,24,stroke(INK,7,1-u)); c.drawCircle(0,0,24,fill('b9bcd6',1-u)); txt(c,'$',0,11,30,'6a6f98',.5,1,1-u); c.drawPath(poly([(-26,26),(26,-26)],False),stroke('ff4a5f',7,1-u)); c.restore()
    s.prop(f,'screen'); v=lambda t:int(lerp(0,1740,smooth((t-.1)/(k+.5)))); s.prop(lambda c,t:otxt(c,f'-${v(t):,}',430,300,150*(1+.12*max(0,1-abs(t-k-.1)/.15)),'ff5a6a'),'screen'); [s.sfx(.08+.12*i,'pop',-15) for i in range(int((k+.4)/.12))]; s.sfx(k,'sad_hit',-7); hcam(s,y,1.12,1.22,dy=(40,30),dx=(-250,-250))
BP=.3
@shot('D13','d06-0.12')
def _(s):   # so: front row, nose to the screen
    s.plate('cine_back'); D=s.dur; W0=s.T; bt=lambda t,i:abs(math.sin(t*math.pi/.45+i*.5))*(.5+.5*math.sin(i*1.7)**2); quad(s,SC,1020,460,lambda c,t:movie(c,t+6,beat=bt),'back'); y=s.actor('tum',(.10,-.75,0),yaw=180,emo='happy',order=-1,layer=0,sit=.50); k=.35; y.do(-1,dur=.01,pose='lap'); y.do(0,dur=.4,at=(.05,-1.0,0)); y.wob(.2,D,'hroll',9,1.11); y.wob(.2,D,'bob',1.5,2.22); n=nad(s,(.98,.20,0),yaw=180,emo='happy',sit=.54,order=1,layer=10); n.do(.3,dur=.3,hyaw=20); chairb(s,(.05,-1.05)); glowm(s,.11); s.sfx(.05,'seat_creak',-3); x=s.project(0,-3.2,1.3); s.cam(0,x[0],x[1]+60,1.15); s.cam(0,x[0],x[1]+60,1.35,dur=D)
def chairb(s,at):
    """a small folding seat seen from behind"""
    at3(s,at[0],at[1]+.25,0,lambda c,t:(R(c,-26,-46,52,46,6,'2b2f63',2.6),R(c,-30,-100,60,58,12,'ff5a48',2.8),c.drawRoundRect(sk.Rect.MakeXYWH(-22,-92,44,8),4,4,fill('ff8a78'))),'mid')
@shot('D14','d06:blinking-0.12')
def _(s):   # blink, blink on the beat
    s.plate('cine_cu',blur=3); D=s.dur; W0=s.T; y=s.actor('tum',(0,-.10,0),yaw=0,emo='grin',sit=.54,order=2); y.blinks=[]; per=.225; ts=[.06+per*i for i in range(int(D/per))]; [y.blink(t-.04,'RL',.05,.04,.06) for t in ts]; y.wob(0,D,'hroll',11,1.11); y.wob(0,D,'bob',2.2,2.22); y.wob(0,D,'sway',2,1.11); y.do(-1,dur=.01,pose='knees' if 0 else 'mid',look=(0,0)); [s.sfx(t,'coin_ding',-5 if i%2==0 else -9) for i,t in enumerate(ts)]; [s.sfx(t,'thump',-10) for t in ts[::2]]; coinpop(s,lambda t:y.bone('head',t,(0,32,10))[1:3],ts,r=40,up=210); glowm(s,.16)
    def notes(c,t):
        for i in range(9):
            u=(t*.8+i/9)%1; g=-1 if i%2 else 1; x=960+g*(430+230*u+40*math.sin(u*7+i)); y_=900-760*u; z=1.5*(1-.3*u); col=('ffd25a','7fe0d0','ff9fd0')[i%3]; a=math.sin(u*math.pi); c.save(); c.translate(x,y_); c.rotate(14*math.sin(t*5+i)); c.scale(z,z)
            for P_,o in((stroke(INK,16,a),0),(stroke(col,8,a),1)): c.drawPath(poly([(16,20),(16,-44),(44,-34)],False),P_)
            c.drawOval(sk.Rect.MakeLTRB(-14,8,20,34),stroke(INK,8,a)); c.drawOval(sk.Rect.MakeLTRB(-14,8,20,34),fill(col,a)); c.restore()
    s.prop(notes,'screen'); hcam(s,y,1.15,1.35,dy=(40,25))
