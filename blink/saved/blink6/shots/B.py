import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def eyep(c,t,w=880,h=570): c.save(); c.translate(w/2,h*.30); eyei(c,0,0,150,1.1,'ffffff','e8506a'); c.restore()
def yc(s,plate='plaza_cu',emo='determined',blur=2,order=1,**k):
    s.plate(plate,blur=blur); y=s.actor('tum',(0,10.3,1.0),yaw=0,emo=emo,order=order,cast='tumz',**k); y.blinks=[]; y.do(-1,dur=.01,eye=1.2,look=(0,.1),mopen=0,red=.6,gloss=.7); y.mcap=.35; return y
def beats(s,per=1.,g=-3,t0=0): [s.sfx(t0+i*per,'heartbeat',g) for i in range(int((s.dur-t0)/per)+1) if t0+i*per<s.dur-.05]
@shot('B01','b01-0.06')
def _(s):   # 89:50
    s.plate('plaza_low'); D=s.dur; W0=s.T; el(s,lambda t:mmss(5390+t*1.0),col='ffd23f',pic=eyep); stage3(s,'determined','scared'); crowdback(s,n=7,y=1400,ppm=430,seed=9,phones=1,layer='screen',hop=0,t0=-2); beats(s,.5,-9); s.sfx(0,'dong_low',-14); s.sfx(0,'clock_ticks',-9); x=s.project(0,13.2,5.4); s.cam(0,x[0],x[1]+110,1.15); s.cam(0,x[0],x[1]+60,1.45,dur=D)
@shot('B02','b01+1.48')
def _(s):   # 89:55, and your eyes are burning
    y=yc(s,blur=3); D=s.dur; W0=s.T; y.do(-1,dur=.01,tear=.5,wob=.9,sweat=.9,sh=3); y.wob(0,D,'hroll',1.1,9); z=lambda t:mmss(5395+t)
    def clk(c,t): u=back(clamp((t+.02)/.22),1.4); c.save(); c.translate(1500,300-500*(1-u)); c.rotate(4); q=1+.05*max(0,1-(t%1)*5); c.scale(q,q); R(c,-300,-120,600,240,40,'1a1238',15); seg7(c,z(t),0,-76,152,'ff5a4a'); c.restore()
    s.prop(clk,'screen'); beats(s,.5,-8); s.sfx(0,'dong_low',-14); hcam(s,y,1.25,1.6,dy=(40,15),dx=(110,110))
def enter(s,x1,t1,x0=3.3,he='grin',Y=10.0,**k):
    """the host walks in from the right with the giant check"""
    h=host(s,(x0,Y,1.0),yaw=-60,emo=he,order=6,**k); h.walk(-.35,t1,(x1,Y,1.0)); h.do(t1-.1,dur=.3,yaw=-16); return h
@shot('B03','b02-0.10')
def _(s):   # the host marches in with something huge
    s.plate('plzb_duo'); D=s.dur; W0=s.T; y,n,_h=stage3(s,'determined','curious'); y.do(-1,dur=.01,red=.6,gloss=.6); n.do(-1,dur=.01,pose='clasp'); k=W0('b02:front')+.1; h=enter(s,1.42,k); chkhold(s,h,lambda t:(0,-16,0),.90,lambda t:3*math.sin(t*6.2)*(t<k),'front'); h.do(k+.1,dur=.2,bob=0) if 0 else None; n.do(W0('b02:walks')+.2,dur=.3,look=(.8,.1),hyaw=20,emo='wow'); s.sfx(0,'footsteps_walk',-2); s.sfx(k,'thump',-7); s.sfx(.2,'crowd_murmur',-8); a=s.project(.75,10.2,1.95); s.cam(0,.5,.5,1.0); s.cam(0,a[0],a[1],1.12,dur=D)
@shot('B04','b02:holding-0.12')
def _(s):   # a giant cardboard check
    s.plate('plzb_hcu',blur=10,fg=False); D=s.dur; W0=s.T; k=W0('b02:one')-.12; q=W0('b02:dollars')-.05
    def f(c,t):
        u=back(clamp((t+.05)/.3),1.1); z=(1.34+.05*t)*(.6+.4*u)*(1+.07*max(0,1-abs(t-q-.06)/.1)); c.save(); c.translate(960,545+16*math.sin(t*1.7)); c.rotate(-3+2.2*math.sin(t*1.5)); checkd(c,t,z)
        for sx in(-1,1):
            for y_ in(-62,8,78): g=limb([(sx*486*z,y_*z+26),(sx*450*z,y_*z),(sx*402*z,y_*z+6)],[42,42,35]); c.drawPath(g,stroke(INK,17)); c.drawPath(g,fill('ffffff'))
        w=((t-.25)/.75); 
        if 0<w<1.3: c.save(); c.clipRect(sk.Rect.MakeXYWH(-450*z,-200*z,900*z,400*z)); x=lerp(-700,700,w)*z; c.drawPath(poly([(x-60,-220*z),(x+70,-220*z),(x-40,220*z),(x-170,220*z)]),fill('ffffff',.5)); c.restore()
        c.restore(); PR.sparkle(c,1480,300,70*abs(math.sin(t*2.4)),1,'fffbe0'); PR.sparkle(c,430,760,54*abs(math.sin(t*2.9+1)),1,'fffbe0')
    s.prop(f,'screen'); s.sfx(0,'crinkle2',-3); s.sfx(.3,'magic_shimmer',-9); s.sfx(q,'coin_ding',0); s.sfx(q,'crowd_cheer',-10); s.cam(0,.5,.5,1.2)
@shot('B05','b02:dollars-0.02')
def _(s):   # held right under your nose
    y=yc(s,blur=3); D=s.dur; y.do(-1,dur=.01,sweat=.9,wob=.6,look=(0,.1)); y.do(.12,dur=.12,eye=1.36,lid=0,browh=5)
    def f(c,t): u=back(clamp(t/.25),1.1); c.save(); c.translate(960,1330-240*u); c.rotate(-2+1.5*math.sin(t*3)); checkd(c,t,1.35); c.restore()
    s.prop(f,'screen'); s.sfx(0,'whoosh_soft',-8); s.sfx(.12,'clink',-9); hcam(s,y,1.2,1.3,dy=(70,60))
@shot('B06','b02:grinning-0.14')
def _(s):   # grinning at the cameras
    s.plate('plzb_hcu',blur=1); D=s.dur; W0=s.T; h=host(s,(2.15,10.1,1.0),yaw=-6,emo='grin',order=2); h.do(-1,dur=.01,hroll=-5,look=(-.2,0)); h.do(.45,dur=.25,hroll=6,yaw=10,lean=-4,look=(.2,0)); h.blink(.75,'R',.06,.12,.08); chkhold(s,h,lambda t:(0,-15,0),.66,lambda t:2*math.sin(t*3),'front'); fl=[(.08,.2,.3),(.34,.82,.25),(.60,.35,.6),(.85,.7,.5),(1.1,.15,.5)]
    s.prop(lambda c,t:[c.drawCircle(a*1920,b*1080,420,sk.Paint(Shader=sk.GradientShader.MakeRadial((a*1920,b*1080),420,[sk.Color(255,255,255,int(235*max(0,1-abs(t-k)/.09))),sk.Color(255,255,255,0)]),BlendMode=sk.BlendMode.kPlus)) for k,a,b in fl if abs(t-k)<.09],'screen'); [s.sfx(k,'shutter',-4) for k,_a,_b in fl]; s.sfx(.75,'clink',-5); p=h.bone('head',.75,(-8,0,24)); s.prop(lambda c,t:PR.sparkle(c,p[1],p[2]-30,60*max(0,1-abs(t-.9)/.25),1,'fffbe0'),'front'); hcam(s,h,1.0,1.18,dy=(150,140))
def num(s,W0):
    K=[(W0('b03:four')-.03,'4'),(W0('b03:three')-.03,'3'),(W0('b03:two')-.03,'2')]
    def red(t): q=[(n,t-k) for k,n in K if t>=k]; return q[-1] if q else None
    return K,red
@shot('B07','b03-0.10')
def _(s):   # five seconds left!
    s.plate('plzb_hcu',blur=1); D=s.dur; W0=s.T; h=host(s,(2.15,10.1,1.0),yaw=-10,emo='happy',order=2); h.mcap=1.; h.do(-1,dur=.01,R=(-6,-2,26,'grip',0),L=(20,10,18,'relax',0)); h.do(-1,dur=.01,R=(-2,-10,28,'grip',0)); micf(s,h,'R',10); k=W0('b03:five')-.02; h.do(k,dur=.16,L=(24,34,12,'open',0),lean=7,emo='grin',hroll=-6); h.do(W0('b03:left'),dur=.2,lean=12,browh=6); micwave(s,lambda t:h.bone('head',t,(0,-10,26))[1:3],0,D,'back','ffe08a'); s.sfx(k,'thump',-4); s.sfx(0,'crowd_cheer',-9); s.shake(k,8,.3); hcam(s,h,1.05,1.35,dy=(70,40))
@shot('B08','b03:four-0.10')
def _(s):   # four! three!
    s.plate('plaza_low'); D=s.dur; W0=s.T; K,red=num(s,W0); el(s,lambda t:'89:55',col='ffd23f',pic=eyep,red=red); stage3(s,'determined','scared'); crowdback(s,n=7,y=1380,ppm=430,seed=11,phones=0,layer='screen',hop=2.2,t0=-2,pose='cheer'); [(s.sfx(k,'dong_low',-8),s.sfx(k,'thump',-5),s.shake(k,13,.3)) for k,_n in K if k<D]; s.sfx(0,'crowd_cheer',-11); x=s.project(0,13.2,5.6); s.cam(0,x[0],x[1]+70,1.35); s.cam(K[1][0]-.02,x[0],x[1]+40,1.62,dur=.12)
@shot('B09','b03:two-0.10')
def _(s):   # two... you are almost there
    y=yc(s,blur=4); D=s.dur; W0=s.T; k=W0('b03:two')-.02; y.do(-1,dur=.01,tear=.8,wob=1,sweat=1,sh=4,eye=1.35,lid=0); y.do(k+.25,dur=.3,smile=.5,browa=3); y.wob(0,D,'hroll',1.5,10)
    def n2(c,t): u=clamp((t-k)/.12); z=lerp(2.2,1,u); c.save(); c.translate(1570,330); c.rotate(7); c.scale(z,z); c.drawCircle(0,0,185,stroke(INK,16)); c.drawCircle(0,0,185,fill('e8203f')); seg7(c,'2',0,-115,230,'ffe08a',off='b8152f'); c.restore()
    s.prop(n2,'screen',k); s.sfx(k,'dong_low',-8); s.sfx(k,'thump',-5); s.sfx(k+.3,'heartbeat',-4); hcam(s,y,1.4,1.7,dy=(20,5),dx=(90,100))
KX,KY=.93,7.05
def frontrow(s,ke='happy',pose='rest',skipx=(.55,2.05)):
    """the kid at the barrier among the front row, crowd behind"""
    s.plate('plzb_kid'); mob(s,(-7,8,-7,5.9),110,0,emo=('happy','wow','grin','happy'),seed=8,hop=.09,pose=('cheer','up','rest','upR','cheer'),layer='back'); P=[]
    for i,(x,sd,em) in enumerate(((-.95,4,'happy'),(-.1,11,'wow'),(2.45,7,'grin'),(3.3,15,'happy'))): a=npc(s,sd,(x,6.75+.1*(i%2),0),yaw=8-8*i,emo=em,order=i); a.do(-1,dur=.01,pose=('cheer','clasp','cheer','up')[i]); a.wob(0,s.dur,'bob',2.2,2.3+.2*i); P.append(a)
    crate(s,KX,KY+.02); k=s.actor('kidb',(KX,KY,.28),yaw=0,emo=ke,order=9); k.do(-1,dur=.01,pose=pose); return k,P
@shot('B10','b04-0.10')
def _(s):   # a kid in the front row with a giant silver balloon
    k,P=frontrow(s,'happy'); D=s.dur; W0=s.T; z=s.ppm(KX,KY,1.); sw=lambda t:.16*math.sin(t*2.1); k.do(-1,dur=.01,R=(20,20,14,'grip',0),L=(-4,-10,22,'fist',0)); k.wob(0,D,'bob',3.2,2.6); hd=lambda t:k.bone('wrR',t,(0,3,2))[1:3]
    def f(c,t): x,y=hd(t); bx,by=x+(-.10+sw(t))*z,y-.80*z; r=.33*z; c.save(); c.translate(bx,by); c.rotate(7*math.sin(t*2.1)); sbal(c,t,r,True,[(0,r*.70),(10,r*1.2),(x-bx-6,(y-by)*.75),(x-bx,y-by)]); c.restore()
    s.prop(f,'mid'); s.sfx(0,'record_scratch',-10); s.sfx(0,'kidsrun',-8); s.sfx(.3,'crowd_cheer',-11); a=s.project(KX,KY,1.42); s.cam(0,a[0]-60,a[1]+10,1.3); s.cam(0,a[0]-30,a[1],1.75,dur=D)
@shot('B11','b04:accidentally-0.12')
def _(s):   # the fingers slip open
    k,P=frontrow(s,'happy'); D=s.dur; W0=s.T; z=s.ppm(KX,KY,1.); g=W0('b04:lets')+.05; k.do(-1,dur=.01,R=(20,20,14,'grip',0),L=(-4,-10,22,'fist',0)); k.do(.0,dur=.2,pose='cheer' if 0 else 'rest',R=(22,30,10,'open',0),L=(22,30,10,'open',0)) if 0 else None; k.do(g-.06,dur=.08,R=(22,26,12,'open',0)); k.do(g+.18,dur=.14,emo='shock',look=(-.1,.9),hpitch=-14); k.do(g+.5,dur=.2,R=(16,38,12,'open',0),L=(18,36,12,'open',0),emo='scared',look=(-.2,1)); hd=lambda t:k.bone('wrR',t,(0,3,2))[1:3]; h0=hd(g)
    def f(c,t):
        u=max(0,t-g); x,y=hd(t) if u==0 else h0; r=.33*z; bx,by=x-.10*z+(.16*math.sin(t*2.1))*z-.35*u*z,y-.80*z-(.35*u+1.15*u*u)*z; tail=[(0,r*.70),(10,r*1.2),(-8*math.sin(t*6),r*1.8),(14*math.sin(t*6+1),r*2.35)] if u>0 else [(0,r*.70),(10,r*1.2),(x-bx-6,(y-by)*.75),(x-bx,y-by)]; c.save(); c.translate(bx,by); c.rotate(7*math.sin(t*2.1)); sbal(c,t,r,True,tail); c.restore()
    s.prop(f,'mid'); [a.do(g+.35+.08*i,dur=.2,emo='shock',look=(.2*(1-i),.9),hpitch=-10) for i,a in enumerate(P)]; s.sfx(g,'slip_whistle',-6); s.sfx(g+.25,'crowd_gasp',-7); a=s.project(KX,KY,1.40); s.cam(0,a[0]-30,a[1],1.9); s.cam(g+.15,a[0]-60,a[1]-170,1.5,dur=D-g-.15)
@shot('B12','b04:giant-0.06')
def _(s):   # it sails up to the stage, toward the spiky gold truss
    s.plate('plaza_stage'); D=s.dur; W0=s.T; y,n,_h=stage3(s,'determined','shock'); y.do(-1,dur=.01,red=.7,gloss=.7); h=host(s,(1.95,10.35,1.0),yaw=-20,emo='grin',order=-2); chkhold(s,h,lambda t:(0,-18,0),.86,lambda t:0,'mid'); z=s.ppm(0,10,2.); A=s.project(-2.1,9.4,1.15); B=s.project(-.72,9.6,2.72)
    def f(c,t): u=clamp(t/(D-.02)); e=smooth(u); x=lerp(A[0],B[0],e); yy=lerp(A[1],B[1],u**.8)+26*math.sin(t*5); c.save(); c.translate(x,yy); c.rotate(-10+12*math.sin(t*3.2)); r=lerp(.50,.40,u)*z; sbal(c,t,r,True,[(0,r*.7),(12*math.sin(t*6),r*1.2),(-14*math.sin(t*6),r*1.7),(16*math.sin(t*6+1),r*2.2)]); c.restore()
    s.prop(f,'front'); n.do(.0,dur=.2,look=(-.3,.8),hpitch=-8); n.do(D*.5,dur=.2,look=(.3,.9),L=(22,26,18,'open',0)); h.do(.5,dur=.2,emo='shock',look=(-.7,.6)); s.sfx(0,'whoosh_soft',-6); s.sfx(.2,'slip_whistle',-12); q=s.project(-.5,10.2,2.45); s.cam(0,q[0]-60,q[1]+20,1.1); s.cam(0,q[0]-20,q[1]-30,1.32,dur=D)
@shot('B13','b05-0.06')
def _(s):   # POP!
    s.plate('plaza_stage',blur=5); D=s.dur; W0=s.T; y,n,_h=stage3(s,'determined','scared'); y.do(-1,dur=.01,red=.7,gloss=.7); n.do(-1,dur=.01,pose='hidemouth'); k=.10; B=s.project(-.72,9.6,2.72); z=s.ppm(0,10,2.); q=random.Random(3); S=[(q.uniform(0,math.tau),q.uniform(.5,1.3),q.uniform(.07,.19),q.uniform(-9,9)) for _ in range(26)]
    def f(c,t):
        if t<k: c.save(); c.translate(*B); zz=1+.25*t/k; c.scale(zz,zz); sbal(c,t,.40*z); c.restore(); return
        u=t-k; r=(1-math.exp(-7*u))*1.5*z; a=max(0,1-u/.42)
        if u<.16: P=[(B[0]+(1.0 if i%2 else .45)*z*(.6+4*u)*math.cos(i*math.pi/11),B[1]+(1.0 if i%2 else .45)*z*(.6+4*u)*math.sin(i*math.pi/11)) for i in range(22)]; p=poly(P); c.drawPath(p,stroke(INK,16)); c.drawPath(p,fill('ffffff')); c.drawCircle(B[0],B[1],.36*z*(.6+4*u),fill('ffe08a'))
        c.drawCircle(B[0],B[1],r*1.1,stroke('ffffff',34*a,.8*a))
        for an,v,w,sp in S: x,y_=B[0]+math.cos(an)*r*v,B[1]+math.sin(an)*r*v+500*u*u; c.save(); c.translate(x,y_); c.rotate(math.degrees(an)+sp*60*u); p=poly([(-w*z,-w*z*.5),(w*z*.8,-w*z*.3),(w*z*.2,w*z*.6)]); c.drawPath(p,stroke(INK,6)); c.drawPath(p,fill('dfe4f4' if sp>0 else 'aab2d0')); c.restore()
    s.prop(f,'front'); flash(s,k,.7,.12); s.shake(k,26,.35); s.sfx(k-.02,'pop',6); s.sfx(k,'crack1',0); s.sfx(k,'thump',2); q_=s.project(-.4,10.2,2.6); s.cam(0,q_[0],q_[1],1.4); s.cam(k,q_[0],q_[1],1.28,dur=.25)
@shot('B14','b06-0.12')
def _(s):   # the gust sweeps everything off the stage floor
    s.plate('plaza_stage'); D=s.dur; W0=s.T; y,n,_h=stage3(s,'determined','scared'); y.do(-1,dur=.01,red=.7,gloss=.7); h=host(s,(1.95,10.35,1.0),yaw=-24,emo='shock',order=-2); tl=lambda t:-9*smooth((t-.3)/.4)+4*math.sin(t*16)*(t>.3); chkhold(s,h,lambda t:(0,-18,0),.86,tl,'mid'); B=s.project(-2.6,9.4,3.0); E_=s.project(2.6,10.,1.7); confblast(s,B,E_,.02,1.5,120,5,'front',330,1.25); confblast(s,B,E_,.5,1.5,110,6,'front',360,1.3); n.do(.2,dur=.2,lean=-10,wind=1,R=(4,18,26,'open',0),L=(-8,16,28,'flat',0),hroll=-6); y.do(.35,dur=.25,wind=1,lean=-5,hroll=4); h.do(.5,dur=.25,lean=-8,wind=1); s.sfx(0,'whoosh_fast',2); s.sfx(.15,'wind_soft',5); s.sfx(.3,'bills_flutter',-3); q=s.project(0,10.3,2.15); s.cam(0,q[0]-60,q[1],1.3); s.cam(0,q[0]+10,q[1]-10,1.75,dur=D); s.shake(.05,8,1.2)
@shot('B15','b06:blasts-0.14')
def _(s):   # straight into your face
    y=yc(s,blur=4); D=s.dur; W0=s.T; k=W0('b06:blasts')-.02; h=y.bone('head',0)[1:3]; y.do(-1,dur=.01,wind=1,wob=1,eye=1.3,lid=0); y.do(k,dur=.08,hpitch=-9,emo='scared',eye=1.38,lid=0,wob=1); y.wob(k,D,'hroll',2.2,11); confblast(s,(h[0]-1500,h[1]-420),(h[0]+60,h[1]+10),-.55,.9,130,11,'front',330,1.9); confblast(s,(h[0]-1500,h[1]-420),(h[0]+60,h[1]+10),-.1,.95,110,15,'front',300,2.); q=random.Random(5); St=[(q.uniform(-20,20),q.uniform(-18,16),k+q.uniform(0,.5),q.uniform(1.6,2.8),q.choice(('ffd23f','ff6f61','5fb8ff','35b56c')),q.uniform(0,180)) for _ in range(9)]
    def stk(c,t):
        z=s.ppm(0,10.3,2.)/100
        for a,b,t0,r,col,an in St:
            if t>t0 and not(abs(abs(a)-9)<5 and -6<b<8): p=y.bone('head',t,(a,b,23)); c.save(); c.translate(p[1],p[2]); c.rotate(an); c.drawRect(sk.Rect.MakeLTRB(-r*z,-r*z*.6,r*z,r*z*.6),stroke(INK,3)); c.drawRect(sk.Rect.MakeLTRB(-r*z,-r*z*.6,r*z,r*z*.6),fill(col)); c.restore()
    s.prop(stk,'front'); s.sfx(k-.1,'whoosh_fast',3); s.sfx(k,'bills_flutter',0); s.sfx(k+.3,'wind_soft',4); s.shake(k,18,.9); hcam(s,y,1.25,1.6,dy=(30,5))
@shot('B16','b07-0.14')
def _(s):   # zero point four seconds
    s.plate('plaza_low'); D=s.dur; W0=s.T; k=W0('b07:zero')-.05; el(s,lambda t:'89:59',col='ffd23f',pic=None,red=lambda t:('0.4' if t>k else '0.'+str(max(5,9-int(t*26))),max(0,t-k) if t>k else 1)); stage3(s,'scared','scared'); q=random.Random(9); H=[(q.uniform(0,1920),q.uniform(0,1080),q.uniform(9,24),q.uniform(0,6),q.choice(('ffd23f','ff6f61','35b56c','5fb8ff','ffffff','b58cff'))) for _ in range(70)]
    def hang(c,t):
        for x,y_,r,a,col in H: c.save(); c.translate(x+10*t*math.cos(a),y_+12*t); c.rotate(math.degrees(a)+10*t); c.scale(1,.4+.6*abs(math.cos(a*2))); c.drawRect(sk.Rect.MakeLTRB(-r,-r*.6,r,r*.6),stroke(INK,3)); c.drawRect(sk.Rect.MakeLTRB(-r,-r*.6,r,r*.6),fill(col)); c.restore()
    s.prop(hang,'screen'); s.sfx(0,'timewarp',-8); s.sfx(k,'dong_low',-7); beats(s,.8,-6,.2); x=s.project(0,13.2,5.9); s.cam(0,x[0],x[1]+60,1.25); s.cam(0,x[0],x[1]+10,1.85,dur=D)
@shot('B17','b08-0.14')
def _(s):   # snap shut... and open
    y=yc(s,blur=7); D=s.dur; W0=s.T; a=W0('b08:snap')+.06; b=W0('b08:open')-.02; y.do(-1,dur=.01,tear=.9,wob=1,eye=1.38,lid=0,emo='scared'); y.do(0,dur=.01,red=.8,mopen=0); y.wob(0,a,'hroll',1.8,13); y.blink(a,'RL',.055,b-a-.10,.10); y.do(a,dur=.06,hpitch=7); y.do(b,dur=.12,hpitch=-2,emo='shock',mopen=.3,red=.8,eye=1.3); h=lambda t:y.bone('head',t,(0,3,25))[1:3]
    s.prop(lambda c,t:[c.drawPath(poly([(h(t)[0]+sg*(190+40*i),h(t)[1]-120+i*90),(h(t)[0]+sg*(290+60*i*(t-a<.2)),h(t)[1]-170+i*110)],False),stroke('ffffff',12,max(0,1-(t-a)/.35))) for sg in(-1,1) for i in range(3)] if t>a else None,'front'); s.sfx(a,'metalsnap',0); s.sfx(a,'thump',3); s.sfx(b,'pop',-3); s.sfx(a-.35,'breath',1); s.shake(a,12,.25); hcam(s,y,1.9,2.35,dy=(8,-4))
