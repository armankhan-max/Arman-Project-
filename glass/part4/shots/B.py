import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
@shot('B01','b01-0.10')
def _(s):   # sorry
    y=cu(s,'corner_wall','tum',x=1150,y=1600,ppm=900,blur=5,z0=1.10,z1=1.26,cy=.42,yaw=-26,emo='shock',gl=1,pack=1,look=(-.5,.3)); y.do(-1,dur=.01,pose='up'); W0=s.T; y.do(.30,dur=.2,emo='worried'); y.do(W0('b01:SO')-.05,dur=.18,pose='clasp',lean=7,hroll=6); y.wob(W0('b01:SO'),s.dur,'hyaw',8,2.6); sweatp(s,y,.1,s.dur,3,.3); s.sfx(0,'whoosh_fast',-6); y.wob(0,s.dur,'sway',.7,9)
@shot('B02','b02-0.12')
def _(s):   # a receipt, of all things
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; r0=W0('b02:patting')-.15; k=kira(s,(4.25,2.3,0),yaw=50,emo='shock',look='tum'); k.do(-1,dur=.01,pose='shrug'); y=ty(s,(5.05,2.3,0),yaw=-50,look='kira',emo='worried'); y.do(-1,dur=.01,pose='up'); y.touch(.1,'R',lambda t:y.bone('pel',t,(-9,2,12)),.2,'grip'); y.hold(.36,'R',lambda c,a=None,h=None,ang=0:receipt(c,.95,1.2,.25)); T_=lambda t:k.bone('chest',t,(3+4*math.sin(t*9),-15+5*math.sin(t*18),18)); y.touch(r0-.10,'R',T_,.25,'grip'); y.do(r0,dur=.3,lean=8,emo='nervous',look=(-.8,-.2)); y.touch(r0+.2,'L',lambda t:k.bone('chest',t,(9,-24+2*math.sin(t*18),17)),.25,'flat')
    k.do(r0+.1,dur=2.0,ease='lin',smw=1.30); k.do(r0+.5,dur=.3,emo='disgust',look=(.5,-.9),hpitch=12,lean=-4); k.wob(r0,D+1,'lean',1.6,3); sweatp(s,y,0,D,2,.3); s.sfx(.2,'crinkle1',2); [s.sfx(r0+.1+.35*i,f'crinkle{1+i%4}',-4) for i in range(7)]; ap(s,0,4.72,2.3,1.16,1.60); ap(s,.05,4.62,2.3,1.22,2.02,dur=D)
@shot('B03','b03-0.10')
def _(s):   # the crew cannot watch
    s.plate('corner_crew'); s.cx0=-1; W0=s.T; D=s.dur; L=crew(s,((-1.85,1.35,20),(-1.15,1.5,8),(-.45,1.5,-4),(.22,1.35,-14)),emo='shock'); L[0].do(.10,dur=.18,pose='hidemouth',emo='disgust'); L[1].do(.16,dur=.18,pose='facepalm',emo='closed'); L[2].do(.22,dur=.18,emo='grin',R=(6,-8,28,'grip',0)); L[2].hold(-1,'R',phonep(1,True,lambda:1)); L[3].do(.12,dur=.2,emo='disgust',pose='crossed',lean=-7); [a.shake(.45+.05*i,2,9) for i,a in enumerate(L[:2])]; s.sfx(0,'crowd_gasp',-6); s.sfx(.15,'sad_hit',-6); ap(s,0,-.8,1.4,1.10,1.9); ap(s,.05,-.8,1.4,1.16,2.12,dur=D)
@shot('B04','b04-0.10')
def _(s):   # deeper into the fabric
    s.plate('corner_crew',blur=9,fg=False); W0=s.T; D=s.dur; q=random.Random(5)
    def bg(c,t):
        c.save(); c.scale(1/PLATE,1/PLATE) if False else None; c.drawRect(sk.Rect.MakeWH(PW,PH),fill('fbfaff')); [c.drawPath(spline([(x-120,-20),(x+40,360),(x-60,760),(x+90,PH+20)],False),stroke('dfe0f4',26,.8)) for x in range(-40,int(PW)+300,240)]; [c.drawPath(spline([(x-70,-20),(x+90,360),(x-10,760),(x+140,PH+20)],False),stroke('ffffff',12,.9)) for x in range(-40,int(PW)+300,240)]; c.restore()
    s.prop(bg,'back')
    cx,cy=960,520; P_=lambda t:(cx+150*math.cos(t*8.6),cy+70*math.sin(t*8.6)+20*math.sin(t*3))
    def f(c,t):
        c.save(); c.translate(cx,cy); g=1+.62*smooth(t/D); 
        def blob(r,col,seed,sy=.68): p=blobpath(seed,r,22,.16,sy); c.drawPath(p,fill(col))
        for i in range(26): a=i*.241*3.7; d=(330+40*(i%5))*g; c.drawCircle(math.cos(a)*d*1.05,math.sin(a)*d*.66,8+(i*7%16),fill('ff9db8'))
        blob(372*g,'ffc4d3',4); blob(330*g,'ff9db8',4); blob(262*g,PINK,6); blob(190*g,'f0557f',9)
        for i in range(24): a=i*2.399; d=(40+i*13)*g; c.drawOval(sk.Rect.MakeXYWH(math.cos(a)*d-5,math.sin(a)*d*.66-7,10,14),fill('4a2030' if i%2 else '7fb04a'))
        for i in range(3): a0=t*8.6-1.0-i*.35; pts=[(math.cos(a0-j*.12)*(190+i*26),math.sin(a0-j*.12)*(100+i*16)) for j in range(9)]; c.drawPath(spline(pts,False),stroke('ffffff',9-2*i,.5))
        c.restore()
        x,y=P_(t); c.save(); c.translate(x-26,y-34); c.rotate(10*math.sin(t*8.6)); c.scale(17,17); receipt(c,1,1.3,.35+.5*smooth(t/D)); c.restore(); bighand(c,CL,x+215,y+130,31,-148+7*math.sin(t*8.6),'grip',side='R')
    s.prop(f,'screen'); [s.sfx(.08+.36*i,'crinkle%d'%(1+i%4),2) for i in range(9)]; [s.sfx(.2+.73*i,'splat',-12) for i in range(4)]
@shot('B05','b05-0.14')
def _(s):   # cold
    W0=s.T; D=s.dur; q=W0('b05:cold')-.12; k=cu(s,'corner_crew','kira',x=1120,y=2270,ppm=1200,blur=10,z0=1.12,z1=1.12,cy=.45,yaw=4,emo='shock',look=(0,-1),smear=1,smw=1.3,hpitch=16); k.do(.10,dur=.35,hpitch=-3,look=(0,0)); k.do(q,dur=.22,emo='determined',lid=.42,browd=12,low=.32); cold(s,q,.34); s.cam(q-.05,1120/PW,.42,1.55,dur=.9)
    def fr(c,t):
        g=smooth((t-q)/.8); r=random.Random(3)
        if g>0:
            for i in range(54):
                a=r.uniform(0,6.283); L_=r.uniform(120,330)*g; x,y=960+math.cos(a)*1130,540+math.sin(a)*690; c.drawPath(poly([(x+math.sin(a)*26,y-math.cos(a)*26),(x-math.cos(a)*L_,y-math.sin(a)*L_*.8),(x-math.sin(a)*26,y+math.cos(a)*26)]),fill('e8f4ff',.8))
    s.prop(fr,'screen'); s.sfx(q,'dong_low',2); s.sfx(q+.1,'wind_soft',2); s.sfx(q,'magic_shimmer',-14)
@shot('B06','b06-0.10')
def _(s):   # the strap
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; g=W0('b06:grabs')+.02; k=kira(s,(4.12,2.35,0),yaw=54,emo='determined',look='tum',smw=1.3); y=ty(s,(4.84,2.35,0),yaw=-44,emo='nervous',look='kira'); y.do(-1,dur=.01,R=(6,-22,24,'grip',0),L=(8,-24,20,'open',0)); y.hold(-1,'R',lambda c,a=None,h=None,ang=0:receipt(c,.95,1.2,.8))
    k.do(g-.16,dur=.14,twist=16); k.touch(g-.10,'R',lambda t:y.bone('chest',t,(-12,0,15)),.14,'fist'); k.do(g,dur=.14,twist=-10,lean=8); y.do(g+.02,dur=.10,ease='out',tug=1,lean=10,emo='shock',look=(-.7,.4)); y.hold(g+.1,'R',None); y.do(g+.12,dur=.2,pose='up'); y.touch(g+.12,'R',lambda t:k.bone('wrR',t,(2,-2,4)),.18,'grip'); y.wob(g+.3,D+1,'sway',1.2,7); fallp(s,lambda c,t:receipt(c,1.05,1.2,.8),(4.8,2.2,1.0),(.25,-.2,.6),g+.12,3.2,200)
    s.sfx(g-.08,'whoosh_fast',-2); s.sfx(g,'sigh_cloth',4); s.sfx(g,'catch',2); s.shake(g,8,.25); ap(s,0,4.6,2.3,1.22,1.7); ap(s,g-.05,4.66,2.3,1.26,2.35,dur=.16,ease='out'); ap(s,g+.2,4.68,2.3,1.27,2.5,dur=D-g)
@shot('B07','b07-0.12')
def _(s):   # off the ground with one arm
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; g=W0('b07:yanks')+.04; k=kira(s,(4.12,2.35,0),yaw=54,emo='determined',look='tum',smw=1.3,lean=8); y=ty(s,(4.76,2.35,0),yaw=-30,emo='shock',look=(-.7,.4),lean=8); y.do(-1,dur=.01,pose='up',tug=1); k.touch(-1,'R',lambda t:y.bone('chest',t,(-12,1,15)),.01,'fist')
    k.do(g-.12,dur=.12,crouch=.08); k.do(g,dur=.22,ease='back',crouch=0,lean=-7,twist=-8,emo='angry'); y.do(g,dur=.26,ease='back',lift=.27,lean=-3,fRp=-52,fLp=-44); y.do(g+.05,dur=.12,emo='scared'); y.wob(g+.2,D+2,'fRf',11,2.1); y.wob(g+.2,D+2,'fLf',11,2.1,3.1); y.wob(g+.2,D+1,'rot',2.6,1.3); y.touch(-1,'R',lambda t:k.bone('wrR',t,(2,-2,4)),.01,'grip')
    s.sfx(g-.05,'whoosh_fast',2); s.sfx(g+.05,'sigh_cloth',4); s.sfx(g+.3,'crinkle3',-6); [s.sfx(g+.5+.4*i,'seat_creak',-14) for i in range(3)]; s.prop(lambda c,t:dust(c,*pk(s,4.76,2.25,0)[:2],t-g,46,8,'fff3dc'),'mid'); s.shake(g,7,.25); ap(s,0,4.6,2.3,1.02,1.62); ap(s,g,4.6,2.3,1.16,1.62,dur=.3,ease='out'); ap(s,g+.5,4.6,2.3,1.16,1.76,dur=2)
@shot('B07b','b07:until-0.10')
def _(s):   # three inches of nothing
    s.plate('corner_gut'); s.cx0=2.4; W0=s.T; D=s.dur; h=.24; y=ty(s,(2.98,1.55,0),yaw=-24,emo='scared',lift=h,fRp=-50,fLp=-42,look=(0,-1)); y.do(-1,dur=.01,pose='up'); y.wob(-1,D+1,'fRf',9,1.7); y.wob(-1,D+1,'fLf',9,1.7,3.1); y.wob(-1,D+1,'rot',1.6,1.1); k=kira(s,(2.36,1.45,0),yaw=54,look='tum',smw=1.3,lean=-6); k.touch(-1,'R',lambda t:y.bone('chest',t,(-12,1,15)),.01,'fist'); q=W0('b07:three')-.1
    def gap(c,t):
        e=pop(t,q,.35)
        if e<=0: return
        x,y0,p=pk(s,3.52,1.35,0); y1=pk(s,3.52,1.35,.20)[1]; c.save(); c.translate(x,0)
        for yy,g_ in((y0,-1),(y1,1)): c.drawPath(poly([(-34*e,yy),(34*e,yy)],False),stroke(INK,13)); c.drawPath(poly([(-34*e,yy),(34*e,yy)],False),stroke('ff5d5d',6))
        c.drawPath(poly([(0,y0),(0,y1)],False),stroke(INK,12)); c.drawPath(poly([(0,y0),(0,y1)],False),stroke('ff5d5d',5)); [c.drawPath(poly([(-14*e,yy+d*20),(0,yy),(14*e,yy+d*20)],False),stroke('ff5d5d',5)) for yy,d in((y0,-1),(y1,1))]; c.restore()
    s.prop(gap,'mid'); decal(s,2.98,1.45,lambda c,t:c.drawOval(sk.Rect.MakeXYWH(-26,-13,52,26),fill('5a3a5a',.35))); [s.sfx(.1+.36*i,'shoe_squeak',-16) for i in range(4)]; s.sfx(q,'pop',2); ap(s,0,2.95,1.5,.75,1.7); ap(s,.05,3.1,1.5,.42,2.5,dur=1.0); ap(s,1.1,3.12,1.5,.40,2.75,dur=D)
@shot('B08','b08-0.12')
def _(s):   # little girl?!
    W0=s.T; D=s.dur; s.plate('corner_wall',blur=6,fg=False); k=s.actor('kira',px=(700,1660),ppm=860,yaw=38,emo='angry',look=(.8,.2),smear=1,smw=1.3); y=s.actor('tum',px=(1290,1560),ppm=800,yaw=-46,hyaw=14,emo='scared',gl=1,pack=1,look=(-.8,.2),order=-1); y.do(-1,dur=.01,pose='up'); k.touch(-1,'R',lambda t:y.bone('chest',t,(-10,0,16)),.01,'fist'); y.do(-1,dur=.01,tug=1); y.touch(.2,'R',lambda t:k.bone('wrR',t,(-3,-1,5)),.2,'grip')
    e=W0('b08:jacket'); q=W0('b08:little')-.05; k.do(.02,dur=.2,lean=9,emo='yell'); k.wob(0,D,'hpitch',5,2.2); k.do(e,dur=.2,look=(.2,-.9),hpitch=10); k.do(q,dur=.16,look=(.8,.2),hpitch=-4,lean=15,emo='yell'); y.do(.1,dur=.2,lean=-8,lid=.6); y.do(q,dur=.14,lean=-16,emo='closed'); y.wob(0,D,'sway',1.5,8); s.shake(.1,5,.5); s.shake(q,10,.5); 
    s.prop(lambda c,t:[c.drawPath(poly([(1010+ (t*900+i*130)%260,470+(i-2)*46),(1070+(t*900+i*130)%260,466+(i-2)*52)],False),stroke('ffffff',7,.75)) for i in range(5) if t>q],'mid'); s.sfx(0,'whoosh_soft',-4); s.sfx(q,'dong_low',-6); s.cam(0,.46,.42,1.16); s.cam(.05,.46,.42,1.28,dur=q); s.cam(q,.43,.42,1.44,dur=.15,ease='out'); s.cam(q+.2,.43,.42,1.50,dur=1)
