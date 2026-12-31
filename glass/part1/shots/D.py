import sys; sys.path.insert(0,'/root/cartoon/films/glass1b/shots')
from _pp import *
def glow(s,X,Y,Z,col='9fd4ff',r=620,a=.30): s.prop(lambda c,t:(lambda x,y:c.drawCircle(x,y,r,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((x,y),r,[sk.Color(159,212,255,int(255*a*(.9+.1*math.sin(t*17)))),sk.Color(159,212,255,0)],[0,1]))))(*s.project(X,Y,Z)),'front')
@shot('D01',72.30)
def _(s):   # the viewer
    s.plate('bedroom_wide'); W0=s.T; h=W0('d01:Hold'); y_=W0('d01:yelling')
    v=s.actor('viewer',(-.75,1.98,0),yaw=50,sit=.55,sitting=1,emo='shock',look='down'); v.do(-1,dur=.01,R=(-9,-6,30,'grip',0),L=(-9,-8,30,'grip',0),lean=10); v.hold(-1,'R',phonep(1.15)); v.do(-1,hyaw=-24,dur=.01); v.do(h+.3,look='cam',emo='curious',dur=.2,hpitch=-6); s.sfx(h+.3,'record_scratch',-2)
    v.do(y_-.1,emo='angry',look='down',lean=20,dur=.25); v.tremble(y_,s.dur,.6); v.wob(y_,s.dur,'bob',.8,6); v.do(s.dur-.35,dur=.3,crouch=0,lean=26)
    s.L0=dict(s.L0,tint=(1,1,1)); glow(s,-.62,1.6,.95); ap(s,0,-.55,1.8,1.1,1.10); ap(s,.3,-.75,1.9,1.02,1.55,dur=2.8)
@shot('D02','d02-0.15')
def _(s):   # yells
    W0=s.T; hi=W0('d02:HIT')-.05
    v=cu(s,'bedroom_cu','viewer',x=1130,y=1720,ppm=880,blur=5,z0=1.05,z1=1.22,cy=.44,yaw=6,emo='angry',look='cam'); v.do(0,dur=.2,R=(10,2,34,'open',0),L=(10,2,34,'open',0),lean=9,emo='angry'); v.wob(.1,hi-.1,'hpitch',3,3.2); s.L0=dict(s.L0,tint=(1,1,1)); v.do(hi,mw=1.35,dur=.1); v.do(W0('d02:TAKING'),dur=.2,R=(24,18,18,'open',30),L=(24,18,18,'open',-30))
    v.do(hi,dur=.14,R=(8,0,40,'fist',0),L=(6,-14,18,'fist',0),lean=17); v.do(hi+.22,dur=.16,R=(8,-4,22,'fist',0),L=(6,4,42,'fist',0)); v.do(hi+.44,dur=.16,R=(4,4,44,'fist',0),L=(6,-10,20,'fist',0)); v.do(hi+.75,dur=.2,R=(24,24,14,'claw',0),L=(24,24,14,'claw',0),lean=8)
    s.shake(hi,12,.5); s.shake(hi+.44,12,.5); s.sfx(hi,'whoosh_fast',0); s.sfx(hi+.22,'whoosh_fast',0); s.sfx(hi+.44,'whoosh_fast',2)
    s.prop(lambda c,t:[(lambda a,r0,r1:c.drawPath(poly([(PW/2+math.cos(a-.012)*r1,PH*.42+math.sin(a-.012)*r1),(PW/2+math.cos(a)*r0,PH*.42+math.sin(a)*r0),(PW/2+math.cos(a+.012)*r1,PH*.42+math.sin(a+.012)*r1)]),fill('ffffff',.5)))(i*.349+.1*math.floor(t*12),620+50*math.sin(i*3+math.floor(t*12)),1500) for i in range(18)] if t>hi else None,'mid')
@shot('D03','d03-0.2')
def _(s):   # her right hand wants to
    s.plate('oak_side'); vmshadow(s); W0=s.T; r=W0('d03:right')-.1; w=W0('d03:wants')
    y=s.actor('tum',(.34,1.18,0),yaw=64,sit=.40,sitting=1,emo='dry',look='cam',order=2); floorpose(y,-9,'kneel'); y.do(-5,dur=.01,seat=.36,lean=22,hpitch=4); hp=lambda t:(.66,1.0,.03+(.035*abs(math.sin((t-w)*26)) if w<t<w+.5 else 0)); y.touch(-5,'R',hp,.01,'flat'); y.touch(-5,'L',(.89,1.40,.62),.01,'flat',-70)
    y.do(r,look=(.35,-.9),emo='nervous',dur=.2,hpitch=14); y.do(w,dur=.12,R=(4,-10,30,'claw',0)); y.do(w+.35,dur=.2,R=(4,-10,30,'fist',0)); y.do(w+.5,emo='determined' if 'determined' in EMO else 'angry',dur=.2); y.tremble(w,s.dur,.4)
    c=s.actor('chloe',(-.35,1.05,0),yaw=66,emo='smug',pose='hips',look='tum',order=1); s.sfx(w,'crack1',-4); s.sfx(w+.3,'heartbeat',0)
    ap(s,0,.40,1.15,.90,2.3); ap(s,r-.05,.52,1.08,.56,1.72,dur=.75); ap(s,w+.1,.58,1.05,.46,1.95,dur=1.3)
@shot('D04','d04-0.2')
def _(s):   # the hand on the floor
    s.plate('oak_floor'); W0=s.T; cl=W0('d04:curl')-.05; ti=W0('d04:tight'); kn=W0('d05:knuckles'); wh=W0('d05:white'); li=W0('d05:linoleum'); sp=W0('d05:splinter')-.35; D=s.dur; X,Y=.02,.0
    G=lambda t:.27*smooth((t-ti)/.5)+.12*smooth((t-kn)/.5)+.10*smooth((t-wh)/.4)+.18*smooth((t-li)/1.6)+.33*clamp((t-sp)/.3)
    decal(s,X,Y,lambda c,t:crackd(c,G(t),17,64,13,1.1)); decal(s,X,Y,lambda c,t:c.drawOval(sk.Rect.MakeXYWH(-15,-11,30,24),fill(INK,.30*smooth((t-cl)/1.),blur=3)))
    q=random.Random(12); SH=[(i*.6283+q.uniform(-.2,.2),q.uniform(13,27),q.uniform(5,9),q.uniform(0,.5)) for i in range(10)]
    def shards(c,t): # flaps of linoleum that lift
        for a,r,l,d in SH:
            k=back(clamp((t-sp-d*.6)/.25)); 
            if t<=sp+d*.6: continue
            b=(X+math.cos(a)*r*.01,Y+math.sin(a)*r*.01); n=(-math.sin(a)*l*.006,math.cos(a)*l*.006); p0=s.project(b[0]+n[0],b[1]+n[1],0); p1=s.project(b[0]-n[0],b[1]-n[1],0); tip=s.project(b[0]+math.cos(a)*l*.004,b[1]+math.sin(a)*l*.004,.085*k*l/7); sd=s.project(b[0]+math.cos(a)*l*.013,b[1]+math.sin(a)*l*.013,0); c.drawPath(poly([p0,sd,p1]),fill(INK,.4)); pp=poly([p0,tip,p1]); c.drawPath(pp,stroke(INK,7)); c.drawPath(pp,fill('f2ead8' if int(a*7)%2 else 'a9d6cb')); c.drawPath(poly([p1,tip],False),stroke('ffffff',3,.8))
    s.prop(shards,'back')
    def hand(c,t):
        x,y,p=pk(s,X-.02,Y,.02); a=smooth((t-cl)/.55); b=smooth((t-ti)/.6); tr=(1.2*smooth((t-ti)/.5)+2.2*smooth((t-li)/1.5)+2.5*clamp((t-sp)*4)*(t<sp+.8)); x+=tr*math.sin(t*61); y+=tr*math.cos(t*53)
        sh=shapemix('flat','claw',a) if t<ti else shapemix('claw','fist',b*.42); bighand(c,s.getlight(t),x-10*b,y+6*b,p/100*2.0,24+6*a,sh,'R',wrist=6*a)
        if t>kn: # strain marks at the knuckles
            for i in range(4): u=((t-kn)*1.7+i*.25)%1; aa=-1.9+i*.42; r0=120+70*u; c.drawPath(poly([(x+40+math.cos(aa)*r0,y-10+math.sin(aa)*r0),(x+40+math.cos(aa)*(r0+46),y-10+math.sin(aa)*(r0+46))],False),stroke('ffffff',9,(1-u)*smooth((t-kn)/.3)))
    s.prop(hand,'mid')
    s.prop(lambda c,t:(chips(c,*pk(s,X,Y,.05)[:2],t-sp,2.2,26,('efe6d6','a9cfc6','ffffff'),6),dust(c,*pk(s,X,Y)[:2],t-sp,150,11,'f4f1fb')),'front')
    for i,(tt,g) in enumerate(((ti,-2),(kn+.2,-3),(li,0),(li+.6,1),(li+1.2,2),(sp,7),(sp+.12,5),(sp+.4,1))): s.sfx(tt,'crack%d'%(1+i%3),g)
    s.sfx(kn,'heartbeat',0); s.sfx(kn+1.0,'heartbeat',2); s.sfx(kn+2.0,'heartbeat',3); s.shake(sp,26,.8); s.shake(li,5,1.6)
    ap(s,0,X,Y,.1,1.25); ap(s,.3,X,Y,.03,1.62,dur=2.6); ap(s,3.2,X+.01,Y,.03,1.95,dur=3.2); ap(s,sp-.05,X,Y,.03,1.42,dur=.35,ease='out')
@shot('D06',89.12)
def _(s):   # only in her head: one finger
    s.plate('oak_long'); vmshadow(s); W0=s.T; k=W0('d06:Chloe')+.05
    y,ch=pushscene(s,k); dream(s); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',1-smooth(t/.35))),'screen'); s.sfx(0,'magic_shimmer',2); s.sfx(k-.4,'heartbeat',1); s.sfx(k,'thump',10); s.sfx(k,'whoosh_fast',7); s.sfx(k+.3,'whoosh_soft',4); s.sfx(k+1.05,'clang',2); s.sfx(k+1.05,'doors_swing',4); s.shake(k,34,.7); s.shake(k+1.05,12,.4)
    ch.do(1.4,emo='bored',dur=.2); y.do(W0('d06:ONE')-.1,look='cam',dur=.2); y.do(k-.6,look=(.5,.1),dur=.2)
    ap(s,0,-.1,.1,1.1,1.0); ap(s,.2,-.05,.12,1.18,1.22,dur=k-.5); ap(s,k,1.5,.0,1.2,1.35,dur=.35,ease='out'); ap(s,k+.5,2.5,0,1.2,1.1,dur=1.6)
