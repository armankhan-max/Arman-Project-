import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
SIT=(-.80,2.04,0)
def redeye(s,y,a=.4):
    def f(c,t):
        for g in(-1,1): q=y.bone('head',t,(g*8.2,2,25))[1:3]; z=y.bone('head',t,(g*3.,2,25))[1:3]; w=max(1.5,abs(q[0]-z[0])/5.2); c.drawOval(sk.Rect.MakeLTRB(q[0]-w*3.6,q[1]-w*5.6,q[0]+w*3.6,q[1]+w*5.6),sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial(q,w*7,[sk.Color(255,20,40,int(255*a)),sk.Color(255,20,40,0)],[.35,1])))
    s.prop(f,'front')
def table(s,emo='cry',at=(0,2.34,0),**k):
    """her at the kitchen table, seen from the front; the body ends behind the table top"""
    y=s.actor('tum',at,sit=.50,emo=emo,legs=0,shadow=0,order=2,**k); return y
def pile(s,X=.20,w=.62,h=.34,Y=1.62,layer='front',seed=3,grow=lambda t:1.):
    def f(c,t): x,yy=s.project(X,Y,.76); k=s.ppm(X,Y,.76); c.save(); c.translate(x,yy); heap(c,k*w,k*h,150 if w<.8 else 330,seed,k*.026,grow(t)); c.restore()
    s.prop(f,layer)
def fant(s,X=-.50,Y=1.55,yaw=40,layer='front',H=.50): fan3(s,lambda t:(X,Y,.755,1.2*math.sin(t*52)),yaw,lambda t:1.,layer,H,0)
@shot('A01',0.)
def _(s):   # okay, okay. plan B!
    s.plate('aft_rev',blur=5); D=s.dur; W0=s.T; b=W0('a01:plan')-.06; n=nad(s,(.42,1.90,0),yaw=8,emo='nervous',order=2); n.do(-1,dur=.01,sweat=0,R=(13,-8,34,'open',-10),L=(13,-8,34,'open',-10)); [n.do(.15+.28*i,dur=.14,R=(13,-8-7*(i%2),34,'open',-10),L=(13,-8-7*(i%2),34,'open',-10),hpitch=4-8*(i%2)) for i in range(3)]; n.do(b,dur=.2,ease='back',emo='determined',R=(20,18,18,'point',0),L=(3,-33,3,'fist',0),lean=8,hroll=5); n.do(W0('a01:b'),dur=.15,emo='grin',mopen=.3); s.sfx(W0('a01:b'),'magic_shimmer',-2); s.sfx(W0('a01:b'),'pop',0); s.prop(lambda c,t:PR.burst(c,*(lambda a:(a[1],a[2]-30))(n.bone('wrR',t,(0,8,0))),t-W0('a01:b'),r=230,n=12,col='fff07a'),'front'); p=n.bone('head',0,(0,-9,20))[1:]; n.blinks=[.9]; s.cam(0,p[0],p[1]+40,1.25); s.cam(0,p[0],p[1]+20,1.5,dur=D)
@shot('A02','a02-0.10')
def _(s):   # sprint into the kitchen
    s.plate('kit_dwide'); D=s.dur; n=nad(s,(1.75,1.05,0),yaw=-70,emo='determined',order=3,layer=1); n.do(-1,dur=.01,pose='run',lean=14); n.walk(-.1,.95,(-.95,1.00,0),run=True); n.do(1.0,dur=.15,lean=-6); n.do(1.1,dur=.25,yaw=160,lean=12,R=(10,-6,40,'claw',0),L=(10,-6,40,'claw',0)); [n.do(1.3+.16*i,dur=.1,L=(10+12*(i%2),-6+14*(i%2),40,'claw',0),R=(22-12*(i%2),8-14*(i%2),40,'claw',0)) for i in range(6)]
    s.sfx(-.0,'footsteps_run',1); s.sfx(1.0,'shoe_squeak',0); s.sfx(1.35,'clang',-9); s.sfx(1.6,'clink',-3); s.prop(lambda c,t:dust(c,*s.project(-.9,1.,0),t-1.,60,8),'front')
    def junk(c,t):
        for i in range(6):
            u=(t-1.30-.12*i)/.7
            if 0<u<1: x,y=s.project(-.95,1.15,1.1); c.save(); c.translate(x+(-1 if i%2 else 1)*(120+60*i)*u,y-260*u+420*u*u); c.rotate(500*u+i*50); c.scale(1.1,1.1); (R(c,-26,-7,52,14,6,('ff6b5a','5b7fe4','ffc93f')[i%3],5) if i%2 else (c.drawCircle(0,0,26,stroke(INK,7)),c.drawCircle(0,0,26,fill('dfe8f6')))); c.restore()
    s.prop(junk,'front'); a=s.project(.9,1.05,.9); b=s.project(-.75,1.05,.95); s.cam(0,a[0]-120,a[1],1.3); s.cam(0,b[0]+30,b[1]-10,1.55,dur=1.1); s.cam(1.15,b[0]+20,b[1]-10,1.68,dur=D-1.1)
@shot('A03','a02:comes-0.08')
def _(s):   # back again, board first
    s.plate('aft_door'); D=s.dur; W0=s.T; n=nad(s,(2.05,1.0,0),yaw=0,emo='determined',order=2); n.do(-1,dur=.01,R=(10,-16,26,'grip',0),L=(10,-16,26,'grip',0),lean=8); n.walk(-.2,.85,(.55,.86,0),run=True); n.do(.85,dur=.12,lean=-8); n.do(1.0,dur=.25,ease='back',lean=4,emo='grin',R=(11,-10,32,'grip',0),L=(11,-10,32,'grip',0)); boardhold(s,n,.52,3,'mid',0,lambda t:abs(math.sin(t*10))*.8 if t<.9 else 0); s.sfx(0,'footsteps_run',1); s.sfx(.86,'shoe_squeak',-2); a=s.project(1.8,.98,1.05); b=s.project(.55,.86,1.08); s.cam(0,a[0],a[1],1.5); s.cam(0,b[0],b[1]+20,1.28,dur=.9); s.cam(.95,b[0],b[1]+10,1.38,dur=D-.9)
@shot('A04','a02:three-0.10')
def _(s):   # one, two, three
    s.plate('aft_rev',blur=9); D=s.dur; W0=s.T; j=W0('a02:fresh')+.25; n=nad(s,(.30,1.86,0),yaw=2,emo='grin',order=2); n.do(-1,dur=.01,R=(12,-18,34,'grip',0),L=(12,-18,34,'grip',0),look=(0,-.5),lean=6); n.do(j,dur=.2,look=(0,0),browh=6)
    def f(c,t):
        A=n.bone('wrR',t,(0,2,7)); B=n.bone('wrL',t,(0,2,7)); c.save(); c.translate((A[1]+B[1])/2,(A[2]+B[2])/2); w=s.ppm(.3,1.86,1)*.56; kboard(c,w,0)
        for i in range(3):
            k=.02+.22*i; u=clamp((t-k)/.2)
            if t>k: c.save(); c.translate((-.14+.05*i)*w,(-.11+.115*i)*w-(1-u*u)*420-10*abs(math.sin((t-k-.2)*16))*math.exp(-7*(t-k-.2))*(u>=1)); pepper(c,w/170,-5+6*i+(1-u)*120); c.restore()
        c.restore(); PR.sparkle(c,(A[1]+B[1])/2+w*.16,(A[2]+B[2])/2-w*.1,60*max(0,math.sin(clamp((t-j)/.5)*3.14)),1,'ffffff') if t>j else None
    s.prop(f,'front'); [s.sfx(.20+.22*i,'drip2',3+i) for i in range(3)]; s.sfx(j,'magic_shimmer',-4); p=n.bone('wrR',0,(-10,10,0))[1:]; h=n.bone('head',0,(0,-10,20))[1:]; s.cam(0,h[0],lerp(h[1],p[1],.5),1.3); s.cam(0,h[0],lerp(h[1],p[1],.5),1.45,dur=D)
@shot('A05','a03-0.10')
def _(s):   # chop these
    s.plate('aft_rev',blur=5); D=s.dur; W0=s.T; r=W0('a03:rub')-.06; n=nad(s,(.42,1.90,0),yaw=4,emo='determined',order=2); n.do(-1,dur=.01,R=(2,4,34,'flat',0),L=(6,-16,32,'flat',0)); [n.do(.06+.15*i,dur=.08,R=(2,4-16*(i%2==0),34,'flat',0)) for i in range(max(2,int((r-.1)/.15)))]; C=lambda g:(lambda t:n.bone('head',t,(g*(29+2.*math.sin(t*20)),-3+3*math.cos(t*20),16))); n.touch(r,'R',C(-1),.14,'flat'); n.touch(r,'L',C(1),.14,'flat'); n.do(r,dur=.15,emo='grin',hroll=5); n.wob(r,D,'hroll',4,3.2); [s.sfx(.1+.3*i,'seam_rip',-12) for i in range(2)]; s.sfx(r,'sigh_cloth',0); p=n.bone('head',0,(0,-8,20))[1:]; s.cam(0,p[0],p[1]+40,1.5); s.cam(0,p[0],p[1]+10,1.9,dur=D)
@shot('A06','a03:cheeks+0.16')
def _(s):   # you want me to WHAT?
    s.plate('aft_face'); D=s.dur; y=s.actor('tum',(-.72,2.02,0),yaw=6,emo='shock',sit=.55,order=2); y.do(-1,dur=.01,mopen=0,red=.7,look=(.4,.1),R=(6,-4,24,'flat',0),L=(6,-4,24,'flat',0)); y.touch(-1,'R',lambda t:y.bone('head',t,(-29,-4,14)),.01,'flat'); y.touch(-1,'L',lambda t:y.bone('head',t,(29,-4,14)),.01,'flat'); y.do(.25,dur=.15,hyaw=-14,emo='scared'); y.do(.45,dur=.15,hyaw=14); redeye(s,y,.22); s.sfx(.1,'gulp',2); p=y.bone('head',0,(0,-5,20))[1:]; s.cam(0,p[0],p[1]-10,1.75); s.cam(0,p[0],p[1]-10,2.05,dur=D)
@shot('A07','a04-0.14')
def _(s):   # five minutes later
    s.plate('kit_dwide'); D=s.dur; W0=s.T; y=table(s,'cry',(0,2.36,0)); y.do(-1,dur=.01,R=(8,-2,26,'grip',0),L=(4,-6,24,'flat',0),mopen=.35); y.hold(-1,'R',knifeh(1.)); [y.do(.05+.2*i,dur=.1,R=(8,-2-9*(i%2),26,'grip',0)) for i in range(int(D/.2))]; y.sob(0,D,1.2); sobjets(s,y,-1,D+1,15); pile(s,.25,.60,.30); fant(s); s.sfx(0,'wind_soft',-6); s.sfx(.05,'clock_ticks',0)
    def wipe(c,t):
        u=t/.42
        if u<1: c.save(); a=-90+360*u; c.drawArc(sk.Rect.MakeLTRB(-400,-800,2320,1880),a,360*(1-u),True,fill('ffc93f',1)); c.drawCircle(960,540,46,fill(INK)); c.drawPath(poly([(960,540),(960+math.cos(math.radians(a))*700,540+math.sin(math.radians(a))*700)],False),stroke(INK,26)); c.restore()
    s.prop(wipe,'screen'); q=s.project(0,2.0,1.0); s.cam(0,q[0],q[1]-20,1.25); s.cam(0,q[0],q[1]-20,1.55,dur=D)
@shot('A08','a04:sobbing-0.08')
def _(s):   # sobbing her eyes out
    s.plate('kit_dfront',blur=2); D=s.dur; W0=s.T; y=table(s,'cry'); y.do(-1,dur=.01,mopen=.55,hpitch=-4,R=(10,-10,24,'grip',0),L=(6,-12,24,'flat',0)); y.hold(-1,'R',knifeh(1.)); y.sob(0,D,1.6); y.tremble(0,D,.6); y.do(.9,dur=.25,hpitch=-14,mopen=.85,lid=.9); redeye(s,y,.30); flutter(s,y,.1,int((D-.1)/.17),.17,g=-11); sobjets(s,y,-1,D+1,22,1.15); pile(s,.16,.72,.34); fant(s,-.52,1.5); s.sfx(0,'splash',-9); s.sfx(.7,'splash',-10); s.sfx(1.4,'splash',-10); p=y.bone('head',0,(0,-8,20))[1:]; s.cam(0,p[0]-10,p[1]+90,1.25); s.cam(0,p[0]-10,p[1]+50,1.5,dur=D)
@shot('A09','a05-0.10')
def _(s):   # tchk tchk tchk
    s.plate('kit_dfront',blur=14,fg=False); D=s.dur; per=.17
    def f(c,t):
        c.save(); c.translate(960,760); c.scale(1.,1.); R(c,-1100,-60,2200,700,0,'c98a4c',10); [c.drawPath(spline([(-1000,y),(0,y+10),(1000,y-6)],False),stroke('b5713a',7,.7)) for y in(60,160,290)]; R(c,-760,-190,1520,420,60,'a8693a',18); R(c,-760,-230,1520,420,60,'e2ab6a',16); [c.drawPath(spline([(-650,y),(0,y+12),(650,y-8)],False),stroke('c98d4c',9,.8)) for y in(-150,-40,80)]; c.restore()
        n=int(t/per); x0=1010; cut=min(n,9)
        c.save(); c.translate(250,770); heap(c,520,300,130,5,32); c.restore()
        for i in range(n+1): 
            k=i*per; u=clamp((t-k)/.3)
            if t>k+.02: X=x0-30-60*u-(i*97)%210; Y=730+((i*61)%130)-90*math.sin(u*3.14); c.save(); c.translate(X,Y); ringj(c,40,-20+40*u,.62); c.restore()
        c.save(); c.clipRect(sk.Rect.MakeLTRB(x0-6,0,1920,1080)); c.translate(x0+170-((t%per)/per)*46,700); pepper(c,7.2,0); c.restore(); e=sk.Rect.MakeLTRB(x0-20,634,x0+18,742); c.drawOval(e,stroke(INK,10)); c.drawOval(e,fill('d9f0b0')) 
        b=abs(math.cos(t/per*3.1416))**.7; c.save(); c.translate(x0+14,752-170*b); c.rotate(-84+6*b); c.translate(250,0); knifeb(c,1.35); c.restore() if 0 else c.restore()
        bighand(c,CL,x0+360,600,22,172,'claw',sleeve='a9b0c4'); bighand(c,CL,x0+92,752-170*b-330,20,205,'fist',side='L',sleeve='a9b0c4')
        for i in range(8): u=((t*1.1+i*.31)%1); c.save(); c.translate(560+i*130+30*math.sin(i*5),-60+860*u*u); r=17; d=spline([(0,-r*1.9),(r,0),(r*.6,r*.95),(-r*.6,r*.95),(-r,0)],True); c.drawPath(d,stroke(INK,7)); c.drawPath(d,fill('8fdcff')); c.restore()
    s.prop(f,'screen'); [s.sfx(i*per+.01,'phone_typing',4) for i in range(int(D/per)+1)]; [s.sfx(i*per+.02,'crack3',-16) for i in range(int(D/per)+1)]; s.shake(0,3,D); s.cam(0,.5,.5,1.2)
def ph_lie(s,f,yo=0,sc=1.):
    pass
@shot('A10','a05:phone-0.12')
def _(s):   # the phone will not shut up
    s.plate('kit_mom',blur=5); D=s.dur; W0=s.T; k0=W0('a05:buzzes')-.25; px,py=1010,720
    def f(c,t):
        j=1. if t>k0 else .5; a=-8+2.2*j*math.sin(t*70); x=px+70*math.sin(t*1.9)+4*j*math.sin(t*83); R(c,-200,py+96,2800,560,0,'d9a262',12); [c.drawPath(spline([(-200,y),(1000,y+12),(2500,y-10)],False),stroke('b9803f',6,.6)) for y in(py+150,py+205,py+290)]; c.drawOval(sk.Rect.MakeLTRB(x-200,py+176,x+250,py+232),fill('5a3420',.35,blur=10))
        c.save(); c.translate(1590,py+190); heap(c,620,330,150,8,34); c.restore(); c.save(); c.translate(x,py-120); c.rotate(a); c.scale(.86,.86); q=sk.Path(); q.addRoundRect(sk.Rect.MakeXYWH(-196,-386,392,772),44,44); c.drawPath(q,stroke(INK,34)); c.drawPath(q,stroke('3c4184',18)); c.save(); c.clipPath(q,True); wallp(c,1,t); v=int(140+t*26); txt(c,f'${v}',0,-180,104)
        for i in range(5): u=(t*2.2+i*.2)%1; c.save(); c.translate(0,-100+i*84+(1-smooth(u*4))*-30); R(c,-160,-32,320,66,20,'ffffff',.01); c.drawCircle(-122,1,20,fill('ffc93f')); txt(c,'+$1',40,17,46,'2fa85a'); c.restore()
        c.restore(); c.restore()
        for g in(-1,1): [c.drawArc(sk.Rect.MakeLTRB(x-r,py-120-r,x+r,py-120+r),(-30 if g>0 else 150),60,False,stroke('ffffff',12,.85*(int(t*12+i)%3>0))) for i,r in enumerate((330,390))]
    s.prop(f,'front'); [ding(s,.1+.24*i,-4) for i in range(int(D/.24))]; s.shake(0,4,D); s.cam(0,.46,.50,1.2); s.cam(0,.46,.47,1.45,dur=D)
@shot('A11','a06-0.10')
def _(s):   # two hundred. three hundred.
    D=s.dur; W0=s.T; a=W0('a06:two'); b=W0('a06:three'); fn=lambda t:np.interp(t,[0,a+.15,b-.05,b+.2,D],[172,200,214,300,306]); cph(s,'kit_dfront',scr_count(fn),k=1.,ang=-6,zoom=((0,0,1.05,0,0),(a-.02,.25,1.25,0,-20),(b-.02,.25,1.55,0,-20))); [(s.sfx(k,'coin_ding',1),s.sfx(k,'money_thud',-4),s.shake(k,8,.25)) for k in(a+.12,b+.15)]; [s.sfx(.09*i,'clink',-13) for i in range(int(D/.09))]; s.prop(lambda c,t:PR.burst(c,985,560,t-b-.15,r=520,n=18,col='fff3b0'),'screen'); s.cam(0,.5,.5,1.3)
@shot('A12','a07-0.12')
def _(s):   # mum, with the laundry
    s.plate('kit_ddoor'); D=s.dur; W0=s.T; m=s.actor('mom',(2.05,.55,0),yaw=-60,emo='warm',order=2); m.do(-1,dur=.01,R=(12,-20,24,'grip',0),L=(12,-20,24,'grip',0)); m.walk(-.3,1.15,(1.32,1.20,0),turn=-50); m.do(1.15,dur=.12,emo='shock',mopen=0,lean=-5); m.do(1.3,dur=.2,look=(-.7,-.1))
    def bask(c,t):
        A=m.bone('wrR',t,(0,0,6)); B=m.bone('wrL',t,(0,0,6)); k=s.ppm(1.5,1.2,1)*.0026; c.save(); c.translate((A[1]+B[1])/2,(A[2]+B[2])/2); c.scale(k,k); [(c.drawOval(sk.Rect.MakeXYWH(x,-62+d,90,60),stroke(INK,8)),c.drawOval(sk.Rect.MakeXYWH(x,-62+d,90,60),fill(cc))) for x,d,cc in((-90,0,'ffffff'),(-30,-18,'8fd0ff'),(20,2,'ff8fa8'))]; p=poly([(-104,-26),(104,-26),(84,64),(-84,64)]); c.drawPath(p,stroke(INK,10)); c.drawPath(p,fill('e0b06a')); [c.drawPath(poly([(-98+j*3,y),(98-j*3,y)],False),stroke('b5803f',5)) for j,y in enumerate((-4,18,40))]; c.restore()
    s.prop(bask,'mid'); s.sfx(0,'footsteps_walk',-2); s.sfx(0,'door_creak',-7); s.sfx(1.15,'record_scratch',-7); a=s.project(1.5,1.,1.1); s.cam(0,a[0]+60,a[1],1.15); s.cam(0,a[0]-10,a[1]-20,1.45,dur=D)
@shot('A13','a07:sees-0.08')
def _(s):   # what mum sees
    s.plate('kit_dfront'); D=s.dur; W0=s.T; m=W0('a07:mountain')-.06; y=table(s,'cry'); y.do(-1,dur=.01,mopen=.4,R=(9,0,22,'grip',0),L=(4,-8,24,'flat',0)); y.hold(-1,'R',knifeh(1.)); y.sob(0,D,1.5); redeye(s,y,.25); [y.do(.05+.18*i,dur=.09,R=(9,2-9*(i%2),22,'grip',0)) for i in range(int(D/.18))]; sobjets(s,y,-1,D+1,16); g=lambda t:lerp(.86,1.,back(clamp((t-m)/.3),2.)); pile(s,.27,.98,.44,1.58,grow=g); fant(s,-.56,1.50); s.sfx(m,'dong_low',-4); [s.sfx(.05+.18*i,'phone_typing',-3) for i in range(int(D/.18))]; p=y.bone('head',0,(0,-16,20))[1:]; s.cam(0,p[0],p[1]+30,1.55); s.cam(m-.1,p[0]-10,p[1]+110,1.10,dur=.4); s.cam(m+.35,p[0]-10,p[1]+110,1.16,dur=D-m)
@shot('A14','a08-0.10')
def _(s):   # desk fan, pointed at the face
    s.plate('kit_dside'); D=s.dur; y=s.actor('tum',(-.60,1.95,0),yaw=42,emo='cry',sit=.50,legs=0,order=1,shadow=0); y.do(-1,dur=.01,mopen=.3,wind=-2.,R=(6,-6,26,'grip',0),L=(6,-10,26,'flat',0)); y.sob(0,D,1.3); sobjets(s,y,-1,D+1,16); fan3(s,lambda t:(.02,2.07,.755,1.2*math.sin(t*52)),-52,lambda t:1.,'front',.52); pile(s,.10,.52,.20,1.60,seed=6); q=s.project(.0,2.07,1.14); h=y.bone('head',0,(0,0,20))[1:]; gust(s,q[:2],(h[0]-60,h[1]),-1,99,14,110,'front',4,1,1.5); s.sfx(0,'wind_soft',0); s.cam(0,(q[0]+h[0])/2,h[1]+60,1.35); s.cam(0,(q[0]+h[0])/2-20,h[1]+50,1.6,dur=D)
@shot('A15','a08:and-0.06')
def _(s):   # quietly, in reverse
    s.plate('kit_ddoor'); D=s.dur; W0=s.T; m=s.actor('mom',(1.30,1.15,0),yaw=-24,emo='shock',order=2); m.do(-1,dur=.01,mopen=0,R=(12,-14,26,'open',-30),L=(12,-14,26,'open',-30),look=(-.6,0),lean=-4); m.do(.25,dur=.2,emo='dry'); m.do(.25,dur=1.5,ease='lin',at=(2.02,.66,0)); m.wob(.25,1.75,'bob',1.6,2.6); m.wob(.25,1.75,'sway',2.2,1.3); m.wob(.25,1.75,'fRu',5,1.3); m.wob(.25,1.75,'fLu',5,1.3,3.14); [s.sfx(.3+.38*i,'seat_creak',-12) for i in range(4)]; a=s.project(1.45,1.05,1.12); s.cam(0,a[0],a[1],1.45); s.cam(.3,a[0]+150,a[1]-10,1.35,dur=D-.3)
@shot('A16','a09-0.20')
def _(s):   # I'm not even gonna ask
    s.plate('kit_ddoor',blur=5); D=s.dur; W0=s.T; e=W0('a09.end'); X0=s.project(1.9,1.0,0)[0]; m=s.actor('mom',(1.92,.98,0),yaw=-16,emo='bored',order=2); m.do(-1,dur=.01,side=10,lean=4,look=(-.5,0),lid=.5); m.do(W0('a09:not'),dur=.2,hyaw=-12); m.do(W0('a09:even'),dur=.2,hyaw=8); m.do(W0('a09:ask')+.1,dur=.25,lid=.75); m.do(e+.05,dur=.35,ease='smooth',at=(2.75,.55,0)); p=m.bone('head',0,(0,-4,20))[1:]
    def dr(c,t): x=p[0]+150; R(c,x,-50,1500,1500,0,'f0e0b8',12); R(c,x+6,-50,40,1500,0,'fff3d8',8); R(c,x+130,p[1]-420,420,520,16,'e4d0a0',8); R(c,x+130,p[1]+190,420,620,16,'e4d0a0',8); c.drawCircle(x+80,p[1]+130,24,stroke(INK,8)); c.drawCircle(x+80,p[1]+130,24,fill('e0a93a'))
    s.prop(dr,'front'); H=lambda t:('px',p[0]+150,p[1]+150,0); m.touch(-1,'L',H,.01,'grip'); m.touch(e+.0,'L',None,.2); s.sfx(e+.1,'door_creak',-6); s.cam(0,p[0]+30,p[1]+50,1.7); s.cam(0,p[0]+30,p[1]+40,1.95,dur=D)
