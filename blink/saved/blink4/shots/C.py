import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
DS=(.95,1.42,0); MS=(-.95,1.42,0); YS=(.0,2.35,0)   # dad right, mom left, she stands behind the table
FP=(-.10,1.06,.775,82)
def fam(s,dad='curious',mom='curious',you='smug',gl=1,phone=True,sh=.45):
    """the three of them round the evening table"""
    d=s.actor('dad',DS,yaw=-52,emo=dad,sit=sh,order=3); m=s.actor('mom',MS,yaw=52,emo=mom,sit=sh,order=2,gl=gl); y=s.actor('tum',YS,yaw=0,emo=you,order=0)
    for a in(d,m): a.do(-1,dur=.01,R=(-4,-20,28,'flat',0),L=(-4,-20,28,'flat',0),lean=8,hpitch=10,look=((-.5 if a is d else .5),-.6))
    y.do(-1,dur=.01,pose='hips',look=(0,-.4),hpitch=5)
    if phone: tphone(s)
    return d,m,y
def tphone(s,fn=None,glow=.28):
    flat(s,lambda t:FP,fn or scr_bank(lambda t:14000,-9,80),L=.25,W_=.13,layer='front',glow=lambda t:glow+.1*math.sin(t*5))
def glowup(s,a=.22):
    """phone light on the faces from below"""
    x,y=s.project(FP[0],FP[1],1.0); s.prop(lambda c,t:shine(c,x,y,430,.42*a*(.9+.1*math.sin(t*7)),(170,160,255)),'front')
@shot('C01','c01-0.20')
def _(s):   # evening at home
    s.plate('kitchen_wide'); D=s.dur; W0=s.T; d,m,y=fam(s,'suspicious','worried'); glowup(s); s.sfx(0,'cicadas_evening',-9); s.sfx(.1,'clock_ticks',-10); d.wob(0,D,'hroll',1.5,.5); m.wob(0,D,'hroll',1.5,.43); x=s.project(0,1.5,1.0); s.cam(0,.5,.5,1.0); s.cam(0,x[0],x[1]+10,1.35,dur=D)
@shot('C02','c01:table-0.10')
def _(s):   # staring at the app
    s.plate('kitchen_table',blur=.5); D=s.dur; W0=s.T; d,m,y=fam(s,'shock','shock','smug'); [a.do(-1,dur=.01,mopen=0) for a in(d,m)]; glowup(s,.3); d.do(.5,dur=.3,lean=16,eye=1.2); m.do(.75,dur=.3,lean=15); y.do(.9,dur=.2,look=(-.6,-.3)); y.do(1.25,dur=.2,look=(.6,-.3)); x=s.project(0,1.5,1.0); s.cam(0,x[0],x[1]+20,1.12); s.cam(0,x[0],x[1]+10,1.32,dur=D)
@shot('C03','c01:banking-0.14')
def _(s):   # fourteen thousand
    D=s.dur; W0=s.T; k=W0('c02:fourteen')-.1; e=W0('c02:dollars')+.1; cph(s,'kitchen_table',scr_bank(lambda t:13870+130*smooth((t-k+.6)/(e-k+.6)),-9,80),x=960,y=560,k=1.,ang=-3,zoom=((0,0,1.0,0,0),(k-.1,.5,1.65,0,-150)),sleeve='fff0dc' if 0 else None) if 0 else None
    s.plate('kitchen_table',blur=16,fg=False); f=scr_bank(lambda t:13860+140*smooth((t-.3)/(e-.3)),-9,80); tk=lambda t:smooth((t-k+.1)/.6)
    def g(c,t):
        u=tk(t); z=1.10+.75*u; c.save(); c.translate(960,560+190*u*1.); c.scale(z,z); c.rotate(-4+4*u); phoneface(c,lambda c,t:(f(c,t),dayrow(c,t,k+1.15)),t); c.restore()
        if u<.98: bighand(c,CL,1330+300*u,930+300*u,20,205,'grip',side='R',sleeve='e08a3c')
    s.prop(g,'screen'); [s.sfx(.3+.11*i,'pop',-15) for i in range(int((e-.3)/.11))]; s.sfx(e,'coin_ding',1); s.sfx(e,'money_thud',-7); s.cam(0,.5,.5,1.2)
def dayrow(c,t,k):
    """one single day: sun to moon"""
    u=clamp((t-k)/.9)
    if t<k-.3: return
    a=smooth((t-k+.3)/.25); c.save(); c.translate(0,92); c.drawRoundRect(sk.Rect.MakeXYWH(-170,-70,340,160),30,30,fill('3a3088',a)); c.drawArc(sk.Rect.MakeLTRB(-110,-36,110,150),180,180,False,stroke('8f86d8',7,a)); q=math.pi*(1-u); x,y=110*math.cos(q),57-93*math.sin(q); (suni(c,x,y,20,t) if u<.9 else mooni(c,x-4,y,24)); c.drawCircle(-110,57,9,fill('8f86d8',a)); c.drawCircle(110,57,9,fill('8f86d8',a)); c.restore()
@shot('C04','c02:single-0.10')
def _(s):   # both of them look up at her
    s.plate('kitchen_table',blur=.5); D=s.dur; W0=s.T; d,m,y=fam(s,'shock','shock','smug'); glowup(s,.3); [a.do(.12+.1*i,dur=.25,hpitch=-6,lean=2,hyaw=(-22 if a is d else 22)*1.1,look=((-.4 if a is d else .4),.6)) for i,a in enumerate((d,m))]; y.do(.45,dur=.3,pose='shrug',emo='grin',look=(0,0),hroll=6); s.sfx(.45,'pop',-7); x=s.project(0,1.7,1.25); s.cam(0,x[0],x[1]+10,1.35); s.cam(0,x[0],x[1],1.5,dur=D)
@shot('C05','c03-0.20')
def _(s):   # dad leans back. here it comes
    s.plate('kitchen_cu_r',blur=1); D=s.dur; W0=s.T; d=s.actor('dad',DS,yaw=-16,emo='curious',sit=.45,order=3); d.do(-1,dur=.01,R=(-4,-20,28,'flat',0),L=(-4,-20,28,'flat',0),lean=10,hpitch=4); a=W0('c03:leans')-.08; b=W0('c03:crosses')-.1; d.do(a,dur=.55,lean=-11,hpitch=-4,emo='smug',at=(.98,1.5,0)); s.sfx(a+.1,'seat_creak',0); d.do(b,dur=.4,pose='crossed',sh=3); s.sfx(b+.1,'sigh_cloth',-4); d.do(b+.45,dur=.3,emo='proud',hroll=-5); hcam(s,d,.98,1.15,dy=(110,75))
@shot('C06','c03:gives-0.10')
def _(s):   # a hundred times: mom mouths along, you die inside
    s.plate('kitchen_table',blur=.5); D=s.dur; W0=s.T; d,m,y=fam(s,'proud','bored','bored'); d.do(-1,dur=.01,pose='crossed',lean=-9,hpitch=-6,look=(-.3,.4)); m.do(-1,dur=.01,pose='chin',hpitch=2,look=(.5,0),lean=5); y.do(-1,dur=.01,pose='rest',look=(0,0),hpitch=0); y.do(.35,dur=.5,look=(.3,1.),hpitch=-9,lid=.3); y.do(1.2,dur=.4,look=(0,0),hpitch=8,lid=.6,slump=.6); m.wob(.2,D,'hroll',5,1.3); m.wob(.3,D,'mopen',.12,5); ry=y.bone('head',0,(0,40,0))
    def f(c,t):
        v=int(lerp(1,100,smooth((t-.15)/(D-.5)))); k=pop(t,.1,.25,2.); c.save(); c.translate(ry[1]+250,ry[2]-20); c.scale(k,k); bubble(c,0,0,120,1.,'ffffff',(-120,70)); txt(c,f'x{v}' if 0 else str(v),0,24,70,'2a1f6a'); c.restore()
    s.prop(f,'front'); [s.sfx(.2+.12*i,'pop',-16) for i in range(int((D-.5)/.12))]; x=s.project(0,1.7,1.2); s.cam(0,x[0],x[1]-10,1.15); s.cam(0,x[0]+10,x[1]-20,1.3,dur=D)
@shot('C07','c04-0.12')
def _(s):   # when I was your age
    s.plate('kitchen_cu_r',blur=1); D=s.dur; W0=s.T; d=s.actor('dad',(.98,1.5,0),yaw=-16,emo='proud',sit=.45,order=3); d.do(-1,dur=.01,pose='crossed',lean=-9,hpitch=-4,hroll=-4); k=W0('c04:when')-.1; d.do(k,dur=.3,R=(10,12,22,'point',0),L=(-10,-22,20,'flat',0),emo='warm',hroll=4,look=(-.3,.7)); d.wob(k+.3,D,'hroll',3,1.4); hcam(s,d,1.05,1.2,dy=(85,65)); s.sfx(W0('c04:age')+.1,'timewarp',-9); s.fades.append((s.T(D-.28),s.T(D),0.,.9,'fff1dd'))
# ---- the school bus, long ago
def scenery(s,v=900,seed=3):
    """fields and trees run past the windows"""
    q=random.Random(seed); T=[(q.uniform(0,3000),q.uniform(.7,1.25),q.choice(('6fae4a','8fbf4f','e0a83a'))) for _ in range(9)]; Hs=[(q.uniform(0,3200),q.choice(('f0a89a','f4e2c0','9fd0c8'))) for _ in range(3)]
    def f(c,t):
        c.drawRect(sk.Rect.MakeWH(PW,PH),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,150),(0,800)],[hexc('8fccf4').toColor(),hexc('fff0cf').toColor()]))); [c.drawOval(sk.Rect.MakeXYWH((x-t*60)%2900-400,y,w,w*.3),fill('ffffff',.85)) for x,y,w in((200,250,300),(1300,330,240),(2200,220,340))]
        c.drawPath(spline([(-100,900)]+[(i*230,640+40*math.sin(i*1.3+(t*v*.12)/230*1.3)) for i in range(0,12)]+[(2500,900)],True,.15),fill('b8d888'))
        for x,w in Hs: X=(x-t*v*.45)%3200-400; R(c,X,560,170,130,6,w,6); p=poly([(X-20,562),(X+85,490),(X+190,562)]); c.drawPath(p,stroke(INK,6)); c.drawPath(p,fill('d2604a'))
        c.drawRect(sk.Rect.MakeLTRB(0,690,PW,1000),fill('8fc45a'))
        for x,z,col in T: X=(x-t*v*z)%3000-300; c.save(); c.translate(X,760); c.scale(z*1.5,z*1.5); R(c,-9,-120,18,130,4,'8a5a3a',5); [(c.drawCircle(a,b,r,stroke(INK,9))) for a,b,r in((-34,-130,42),(34,-136,44),(0,-176,52))]; [(c.drawCircle(a,b,r,fill(col))) for a,b,r in((-34,-130,42),(34,-136,44),(0,-176,52))]; c.restore()
        [R(c,(i*420-t*v*1.5)%2600-200,720,26,120,4,'fff8ea',5) for i in range(7)]
    s.prop(f,'back')
def busk(s,emoa='determined',emob='determined'):
    """young dad on the left seat, his friend kneels backwards on the seat in front"""
    a=s.actor('dad8',(-.50,.52,0),yaw=72,emo=emoa,sit=.46,order=2,layer=11); b=s.actor('bud8',(.16,.52,.10),yaw=-72,emo=emob,order=1,layer=11); b.do(-1,dur=.01,R=(-4,-14,26,'grip',0),L=(-4,-14,26,'grip',0),lean=10); a.do(-1,dur=.01,R=(-4,-20,26,'fist',0),L=(-4,-20,26,'fist',0),lean=10,eye=1.2,lid=0); b.do(-1,dur=.01,eye=1.2,lid=0); a.blinks=[]; b.blinks=[]
    for x in(a,b): x.wob(0,s.dur+1,'bob',.9,4.3); x.wob(0,s.dur+1,'sway',.8,1.1)
    return a,b
def zap(s,a,b):
    """the line between their eyes"""
    def f(c,t):
        p,q=a.bone('head',t,(16,3,18))[1:3],b.bone('head',t,(-16,3,18))[1:3]; n=9; r=random.Random(int(t*14)); P=[(lerp(p[0],q[0],i/n),lerp(p[1],q[1],i/n)+(r.uniform(-13,13) if 0<i<n else 0)) for i in range(n+1)]; c.drawPath(poly(P,False),stroke('ff9a2e',17,.9)); c.drawPath(poly(P,False),stroke('fff6b0',8)); x,y=(p[0]+q[0])/2,(p[1]+q[1])/2; PR.sparkle(c,x,y,40+12*math.sin(t*20),1,'fff6b0')
    s.prop(f,'top')
def sepia(s,a=.30): s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Color4f=sk.Color4f(1.,.82,.52,a),BlendMode=sk.BlendMode.kMultiply)),c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1180,[sk.Color(70,36,16,0),sk.Color(70,36,16,0),sk.Color(70,36,16,170)],[0,.58,1])))),'screen')
@shot('C08','c04:used-0.06')
def _(s):   # the staring contest
    s.plate('sbus_mid'); D=s.dur; W0=s.T; scenery(s); a,b=busk(s); zap(s,a,b); k=npc(s,7,(-1.42,.55,0),yaw=60,emo='wow',sit=.46,order=0,layer=11,scale=.76); k.wob(0,D,'hroll',4,1.3); sepia(s); s.fades.append((s.T(0),s.T(.25),.9,0.,'fff1dd')); s.sfx(0,'car_pass',-6); s.sfx(.5,'kidscream' if 0 else 'crowd_laugh',-20); x=s.project(-.15,.5,1.05); s.cam(0,x[0]-40,x[1]-10,1.12); s.cam(0,x[0],x[1],1.5,dur=D)
@shot('C09','c04:twenty-0.10')
def _(s):   # twenty minutes. not one blink
    s.plate('sbus_mid',blur=5); D=s.dur; W0=s.T; scenery(s,500); a,b=busk(s,'angry','angry'); [q.do(-1,dur=.01,eye=1.35,lid=0,browa=-8,wob=.6,sweat=1,mopen=0) for q in(a,b)]; a.tremble(0,D,.6); b.tremble(.1,D,.6); zap(s,a,b); sepia(s); e=W0('c04:once')
    def f(c,t): v=clamp(t/(e*.85)); ring50(c,960,210,118,20*v,20)
    s.prop(f,'screen'); s.sfx(0,'clock_ticks',0); s.sfx(e,'dong',-7); x=s.project(-.17,.5,1.12); s.cam(0,x[0],x[1]-20,1.7); s.cam(0,x[0],x[1]-30,2.1,dur=D)
def ring50(c,x,y,r,v,mx=50):
    c.drawCircle(x,y,r,fill('1a1140',.62)); c.drawCircle(x,y,r,stroke('ffffff',r*.14,.35)); c.drawArc(sk.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,360*clamp(v/mx),False,stroke('ffc93f',r*.16)); txt(c,str(int(v+.01)),x,y+r*.30,r*.86)
@shot('C10','c04.end+0.06')
def _(s):   # so proud
    s.plate('kitchen_cu_r',blur=1); D=s.dur; d=s.actor('dad',(.98,1.5,0),yaw=-16,emo='proud',sit=.45,order=3); d.do(-1,dur=.01,pose='crossed',lean=-9,hpitch=-7,hroll=-4,smile=.8); d.nod(.1,1,6); hcam(s,d,1.2,1.3,dy=(45,35)); PRs=d.bone('head',0,(24,8,10)); s.prop(lambda c,t:PR.sparkle(c,PRs[1]+20,PRs[2]-60,44*pop(t,.12,.25,2.)*(1-smooth((t-.4)/.2)),1,'fff3b0'),'front'); s.sfx(.14,'magic_shimmer',-8)
@shot('C11','c05-0.14')
def _(s):   # pure horror
    s.plate('kitchen_table',blur=5); D=s.dur; W0=s.T; y=s.actor('tum',YS,yaw=10,emo='dry',order=0); k=W0('c05:look')-.1; y.do(-1,dur=.01,look=(.5,0)); y.do(k,dur=.5,hyaw=12,emo='worried'); h=W0('c05:horror')-.25; y.do(h,dur=.25,emo='scared',mopen=.45,mw=.9,eye=1.42,browh=9,R=(8,2,20,'claw',0),L=(8,2,20,'claw',0)); y.tremble(h,D,.8); hcam(s,y,1.7,2.5,dy=(50,10)); s.sfx(h,'dong_low',-8); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[sk.Color(30,16,90,0),sk.Color(30,16,90,0),sk.Color(30,16,90,int(215*smooth((t-h+.5)/.6)))],[0,.42,1]))),'screen')
@shot('C12','c06-0.10')
def _(s):   # TWENTY MINUTES?!
    s.plate('kitchen_table',blur=.5); D=s.dur; W0=s.T; d,m,y=fam(s,'curious','curious','yell'); d.do(-1,dur=.01,pose='crossed',lean=-9,hpitch=-4,look=(-.5,.3)); y.do(-1,dur=.01,pose='wide',yaw=16,lean=10,browh=9,eye=1.3,look=(.5,-.1)); d.do(.12,dur=.12,lean=-15,emo='shock',mopen=.2); m.do(.12,dur=.15,lean=-4,emo='shock',mopen=.1,hpitch=-4,look=(.5,.5)); s.shake(.05,16,.4); s.sfx(.0,'whoosh_fast',-4); x=s.project(0,1.8,1.3); s.cam(0,x[0],x[1],1.02); s.cam(0,x[0],x[1]-10,1.2,dur=.3,ease='out')
@shot('C13','c07-0.12')
def _(s):   # Dad, that's like...
    s.plate('kitchen_table',blur=2); D=s.dur; W0=s.T; y=s.actor('tum',YS,yaw=24,emo='worried',order=0); d=s.actor('dad',DS,yaw=-52,emo='shock',sit=.45,order=3); d.do(-1,dur=.01,pose='crossed',lean=-12,mopen=0,look=(-.5,.3)); y.do(-1,dur=.01,lean=14,R=(2,-6,38,'open',0),L=(2,-6,38,'open',0),look=(.6,-.1),browh=7); y.wob(0,D,'armR' if 0 else 'hroll',5,3); p=s.project(.45,1.9,1.35); s.cam(0,p[0],p[1]+10,1.7); s.cam(0,p[0]+10,p[1],1.85,dur=D); tphone(s)
@shot('C14','c07:throwing-0.12')
def _(s):   # throwing two thousand dollars out of a bus window
    s.plate('sbus_mid'); D=s.dur; W0=s.T; scenery(s,1300); a,b=busk(s,'happy','shock'); a.do(-1,dur=.01,yaw=50,pose='up',look=(.2,.6),hpitch=-8,eye=1.,at=(-.46,.70,0)); a.wob(0,D,'hroll',7,2.4); b.do(-1,dur=.01,hyaw=10); W_=s.project(-.45,1.02,1.28); q=random.Random(5); E=[(.05+i*.055,q.uniform(-60,60),q.uniform(-40,50),q.uniform(520,980),q.uniform(-260,40),q.uniform(0,6)) for i in range(40)]
    def f(c,t):
        for k,dx,dy,vx,vy,ph in E:
            u=t-k
            if 0<u<2.4: c.save(); c.translate(W_[0]+dx-vx*u*1.3,W_[1]+dy+vy*u+120*u*u); c.rotate(60*math.sin(u*5+ph)); z=1.7+.45*u; c.scale(z,z*(.45+.55*abs(math.cos(u*6+ph)))); PR.bill(c,100,62); c.restore()
    s.prop(f,'back'); HP=lambda t:a.bone('wrR',t,(0,8,0))[1:3]; s.prop(lambda c,t:[(c.save(),c.translate(HP(t)[0]+14*j-10,HP(t)[1]-26-9*j),c.rotate(-20+20*j+14*math.sin(t*9)),PR.bill(c,100,56),c.restore()) for j in range(3)],'mid1' if 0 else 'front'); sepia(s,.22); k=W0('c07:two')-.05; s.prop(lambda c,t:otxt(c,f'$2,000',960,250-30*smooth((t-k)/1.),190*max(.01,pop(t,k,.25,2.))) if t>k else None,'screen'); s.sfx(0,'bills_flutter',2); s.sfx(0,'car_pass',-5); s.sfx(k,'sad_hit',-4); x=s.project(-.2,.6,1.15); s.cam(0,x[0]-20,x[1]-20,1.15); s.cam(0,x[0]-40,x[1]-30,1.38,dur=D)
@shot('C15','c07.end+0.04')
def _(s):   # dad does the math. one slow blink
    s.plate('kitchen_cu_r',blur=1); D=s.dur; d=s.actor('dad',(.98,1.5,0),yaw=-16,emo='worried',sit=.45,order=3); d.blinks=[]; d.do(-1,dur=.01,pose='crossed',lean=-7,mopen=.1,eye=1.15); d.blink(.16,'RL',.12,.08,.14); d.do(.3,dur=.2,emo='sad'); hcam(s,d,1.2,1.3,dy=(45,35)); s.sfx(.2,'pop',-10)
@shot('C16','c08-0.10')
def _(s):   # mom pushes her glasses up
    s.plate('kitchen_cu_l',blur=1); D=s.dur; W0=s.T; m=s.actor('mom',MS,yaw=16,emo='curious',sit=.45,order=3,gl=1,gly=-7); m.do(-1,dur=.01,hold=0) if 0 else None; m.do(-1,dur=.01,L=(-6,-16,30,'grip',0),R=(0,-22,22,'relax',0),hpitch=6,look=(.3,-.6)); m.hold(-1,'L',phb(1.5)); k=W0('c08:pushes')-.1; u=W0('c08:up')+.1; m.do(k-.05,dur=.25,hpitch=3); m.touch(k,'R',lambda t:m.bone('head',t,(0,0 if t<u else lerp(0,7,smooth((t-u)/.35)),29)),.35,'point'); m.do(u,dur=.35,gly=1); m.touch(u+.75,'R',None,.35); GX=lambda t:m.bone('head',t,(-9,6,24))[1:3]; s.prop(lambda c,t:PR.sparkle(c,*GX(t),60*pop(t,u+.35,.2,2.)*(1-smooth((t-u-.65)/.25)),1,'ffffff') if t>u+.35 else None,'front'); s.sfx(u,'slide',-9); s.sfx(u+.35,'magic_shimmer',-7); hcam(s,m,1.15,1.35,dy=(110,90))
@shot('C17','c08:narrows-0.12')
def _(s):   # eyes narrow at the phone
    s.plate('kitchen_cu_l',blur=5); D=s.dur; W0=s.T; m=s.actor('mom',MS,yaw=16,emo='curious',sit=.45,order=3,gl=1,gly=1); m.blinks=[]; m.hold(-1,'L',phb(1.5)); m.do(-1,dur=.01,L=(-6,-12,32,'grip',0),hpitch=8,look=(.1,-.5)); m.do(.1,dur=.5,emo='suspicious',lean=8); m.do(W0('c08:phone')-.1,dur=.35,lid=.58,low=.45,lean=13); hcam(s,m,1.9,2.4,dy=(20,0)); s.sfx(.3,'dong_low',-7); gl=lambda t:m.bone('head',t,(0,1,26))[1:3]; s.prop(lambda c,t:shine(c,gl(t)[0],gl(t)[1]+190,420,.16,(170,160,255)),'front')
@shot('C18','c09-0.14')
def _(s):   # whose bank account?
    s.plate('kitchen_table',blur=.5); D=s.dur; W0=s.T; d,m,y=fam(s,'sad','suspicious','curious',phone=False); d.do(-1,dur=.01,pose='crossed',lean=-5,look=(-.5,0),hpitch=3); m.hold(-1,'L',phb(1.45)); m.do(-1,dur=.01,L=(-4,-10,32,'grip',0),hpitch=3,look=(.5,.1),lean=10); k=W0('c09:whose')-.12; m.do(k,dur=.3,hyaw=18,hpitch=-7,look=(.5,.6),L=(10,0,34,'grip',0)); y.do(k+.15,dur=.2,hyaw=-14,look=(-.5,-.2),pose='rest'); z=W0('c09:actually')-.1; d.do(z,dur=.3,hyaw=-12,emo='suspicious',lean=6,look=(-.5,.5)); y.do(W0('c09:money'),dur=.2,emo='nervous'); y.do(W0('c09:from')+.15,dur=.3,look=(0,0),hyaw=0,pose='scratch'); s.sfx(W0('c09:from')+.35,'gulp',-9); x=s.project(0,1.7,1.25); s.cam(0,x[0]-60,x[1]+10,1.25); s.cam(0,x[0],x[1]-10,1.6,dur=D)
