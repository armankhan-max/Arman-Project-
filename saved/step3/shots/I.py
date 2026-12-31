import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from G import pair,walk2
DX=-5.32; DY=8.54
def warm(s,a=1.): s.light(tint=(1.05,.97,.90),shade=(.80,.70,.84),rim=(1,.86,.6)); return s
@shot('I01','i01-0.10')
def _(s):   # up the path
    elm(s,'lawn',170,.55,cx=DX,cy=5.4,w=3,d=1.); D=s.dur; a,l=pair(s,DX-.2,5.5,yaw=178,g=1,arm=0,lv=.25); a.walk(-.3,D+.4,(DX-.25,6.75,0),stride=.5,swing=.3); l.walk(-.3,D+.4,(DX+.25,6.7,0),stride=.4,swing=.1); [s.sfx(.3+.6*i,'splash',-10) for i in range(3)]; cm(s,0,DX+.1,5.6,.9,1.7); cm(s,.02,DX+.1,6.6,1.15,2.0,dur=D)
@shot('I01b','i01:the#2-0.10')
def _(s):   # the last step up
    s.plate('elm_porch',blur=8,fg=False); warm(s); D=s.dur; k=.42; rain3(s,60,.35,far=0); y=me(s,px=(1130,1090),ppm=1500,yaw=30,bndl=.21,order=4); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,1040,PW,PH),fill('8a4a3c')),c.drawRect(sk.Rect.MakeLTRB(0,1030,PW,1052),fill('b0654e')),[c.drawPath(poly([(x,1052),(x-60,PH)],False),stroke('6d382f',7)) for x in range(80,2400,230)]),'back'); y.do(-1,dur=.01,fRu=26,fRf=16,fRp=-14); y.do(k-.13,dur=.13,ease='grav',fRu=0,fRp=0); beep(s,y,k,2,low=1); splashes(s,((k,lambda t:(1180,1110,700),1.7,16,-90,70),),'front','cfe6ff',1.2); s.sfx(k,'thump',2); s.sfx(k,'splash',-6); s.cam(0,.49,.70,1.2); s.cam(.02,.49,.74,1.42,dur=D)
@shot('I01c','i01:blinks-0.12')
def _(s): cnt(s,'elm_porch',4,None,hot=RED,z0=1.05,z1=1.22); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.10+.12*max(0,math.sin(t*13)))),'screen'); [s.sfx(.05+.48*i,'beep_low',3) for i in range(3)]
@shot('I02','i02-0.12')
def _(s): cnt(s,'elm_porch',4,3,.10,hot=RED,z0=1.2,z1=1.4); s.sfx(.10,'beep_low',4); s.sfx(.6,'heartbeat',4); s.shake(.1,8,.2)
def feetmat(s,k0=.5,lv=.125):
    s.plate('elm_porch',blur=9,fg=False); warm(s); s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeLTRB(0,960,PW,PH),fill('8a4a3c')),c.drawRect(sk.Rect.MakeLTRB(0,950,PW,970),fill('b0654e')),[c.drawPath(poly([(PW/2+(x-PW/2)*.8,970),(x*1.25-PW*.125,PH)],False),stroke('6d382f',7)) for x in range(-200,2600,230)],c.drawPath(poly([(560,1030),(1740,1030),(1900,1220),(400,1220)]),stroke(INK,12)),c.drawPath(poly([(560,1030),(1740,1030),(1900,1220),(400,1220)]),fill('c98a4a')),[c.drawPath(poly([(560+x*1180-x*0,1030),(400+x*1500,1220)],False),stroke('a86c34',9)) for x in(.08,.92)]),'back'); return s
@shot('I03','i03-0.10')
def _(s):   # the mat
    s.plate('elm_porch'); warm(s); rain3(s,70,.4,far=0); D=s.dur; W0=s.T; k=W0('i03:taking')-.1; a,l=pair(s,DX-.28,7.15,yaw=180,g=1,arm=0,lv=.125); [(setattr(q,'pos',q.pos)) for q in(a,l)]; a.do(-1,dur=.01,at=(DX-.28,7.25,.34)); l.do(-1,dur=.01,at=(DX+.22,7.21,.34)); a.do(k,dur=.3,hpitch=12,sh=-2); a.do(k+.6,dur=.25,hpitch=0); drips(s,[bpx(a,'wrL'),bpx(a,'pel',(9,-12,-4)),bpx(l,'pel',(-6,-8,-4))],0,D,.25,None,'mid',.012,3,'cfe6ff'); s.sfx(.3,'drip1',1); s.sfx(.9,'drip2',1); cm(s,0,DX,7.5,1.15,1.05); cm(s,.02,DX,7.5,1.05,1.25,dur=D)
@shot('I03b','i03:wet-0.10')
def _(s):   # not worth a step
    feetmat(s); D=s.dur; y=me(s,px=(1060,1130),ppm=1350,yaw=14,bndl=.125,wet=1.,order=4); l=li(s,px=(1560,1140),ppm=1350,yaw=-8,wet=1.,order=4); s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeLTRB(x-w*u,1120-24*u,x+w*u,1150+44*u),fill('7a4a2c',.55)) for x,w in((1070,300),(1560,240)) for u in(smooth((t+.3)/1.4),)],'back'); drips(s,[bpx(y,'knR',(3,-10,6)),bpx(y,'knL',(-2,-14,6)),bpx(l,'knR',(0,-8,5))],0,D,.26,lambda x,p:1150,'mid',.009,3,'cfe6ff'); y.do(.3,dur=.15,fRf=10,fRp=-14); y.do(.5,dur=.12,fRf=6,fRp=0); s.sfx(.2,'drip1',2); s.sfx(.5,'splat',-8); s.sfx(.9,'drip3',2); s.cam(0,.55,.82,1.45); s.cam(.02,.55,.82,1.6,dur=D)
@shot('I04','i04-0.10')
def _(s):   # light falls out
    s.plate('elm_porch'); warm(s); rain3(s,70,.4,far=0); D=s.dur; k=W0=s.T('i04:front')-.05; an=lambda t:78*back(clamp((t-k)/.5),.8)
    A=[(DX-.5,DY),(DX+.5,DY)]; z0,z1=.34,2.46; q=[s.project(A[0][0],DY,z0)[:2],s.project(A[0][0],DY,z1)[:2],s.project(A[1][0],DY,z1)[:2],s.project(A[1][0],DY,z0)[:2]]
    s.prop(lambda c,t:(c.drawPath(poly(q),sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([q[1],q[0]],[skc('ffe9a8'),skc('ffb35a')]))),c.save(),c.clipPath(poly(q),sk.ClipOp.kIntersect,True),c.drawRect(sk.Rect.MakeLTRB(q[0][0],q[0][1]-70,q[3][0],q[0][1]),fill('c9573a')),c.drawRect(sk.Rect.MakeLTRB(q[0][0]+(q[3][0]-q[0][0])*.45,q[0][1]-330,q[3][0],q[0][1]-60),fill('e06a34')),c.restore()) if t>k else None,'back')
    swing(s,'elm_porch',A[0],A[1],z1,an,'back',edge='256b66',z0=z0,t0=k); s.prop(lambda c,t:(lambda u:(glow(c,(q[0][0]+q[3][0])/2,(q[0][1]+q[1][1])/2,900,'ffcf7a',.50*u),c.drawPath(poly([q[0],q[3],(q[3][0]+260,PH),(q[0][0]-260,PH)]),fill('ffd98a',.30*u))))(smooth((t-k)/.5)),'back')
    a,l=pair(s,DX-.28,6.9,yaw=180,g=1,arm=0,lv=.125); a.do(-1,dur=.01,at=(DX-.34,7.2,.34)); l.do(-1,dur=.01,at=(DX+.20,7.16,.34)); a.do(k-.3,dur=.3,R=(2,-8,38,'flat',0),L=(2,-8,38,'flat',0)) if 0 else None; s.sfx(k,'door_creak',3); s.sfx(k+.1,'magic_shimmer',-14); cm(s,0,DX,7.5,1.2,1.05); cm(s,.02,DX,7.8,1.2,1.35,dur=D)
@shot('I04b','i04:step-0.10')
def _(s):   # the warm kitchen
    s.plate('kitchen_wide'); warm(s); D=s.dur; W0=s.T; y=me(s,(2.0,1.62,0),yaw=-72,emo='tired',look=(.3,0),bndl=.125,wet=1.,order=4); y.do(-1,dur=.01,R=(-6,-14,24,'grip',0)); y.hold(-1,'R',RXB(1.)); y.do(.15,dur=.5,at=(1.72,1.66,0),fRf=24,fRu=10); y.do(.62,dur=.12,ease='grav',fRf=8,fRu=0); l=li(s,(2.28,1.85,0),yaw=-66,emo='worried',pack=1,order=3); l.do(.4,dur=.6,at=(2.08,1.78,0)); drips(s,[bpx(y,'pel',(6,-12,0)),bpx(y,'wrL'),bpx(l,'pel',(4,-10,0))],0,D,.2,None,'mid',.011,3,'cfe6ff'); s.sfx(.62,'thump',-2); s.sfx(.3,'doors_swing',-4); cm(s,0,1.4,1.7,1.0,1.45); cm(s,.02,1.5,1.7,.92,1.85,dur=D)
@shot('I05','i05-0.10')
def _(s): stepcu(s,'kitchen_floor',.16,'R',yaw=-38,lv=.083,low=1,snd=0,ppm=1500,z=(1.2,1.34,1.44),mat_=0,rn=0); warm(s); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(800,1100,1460,1180),fill('8fb0dc',.40*smooth((t-.16)/.3))),'back'); wsp(s,.16,1090,1140,600,1.6,14); s.sfx(.16,'splat',-6)
@shot('I05b','i05:one-0.12')
def _(s): stepcu(s,'kitchen_floor',.16,'L',x=1180,yaw=36,lv=.042,low=1,snd=1,ppm=1700,z=(1.25,1.42,1.55),mat_=0,rn=0); warm(s); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(840,1100,1540,1180),fill('8fb0dc',.40*smooth((t-.16)/.3))),'back'); wsp(s,.16,1200,1140,600,1.6,14); s.sfx(.16,'splat',-6); s.sfx(.5,'heartbeat',5)
def kchair(s,at=(1.10,1.72),yaw=-40,**k): y=me(s,(at[0],at[1],0),sit=.46,yaw=yaw,wet=1.,order=4,**k); return y
@shot('I06','i06-0.10')
def _(s):   # the nearest chair
    s.plate('kitchen_wide'); warm(s); D=s.dur; W0=s.T; k=W0('i06:onto')+.02; y=me(s,(1.45,1.70,0),sit=.46,sitting=0,yaw=-40,emo='tired',look=(0,-.2),bndl=.042,wet=1.,order=4); y.do(-1,dur=.01,R=(-6,-14,24,'grip',0),lean=6); y.hold(-1,'R',RXB(1.)); y.do(.02,dur=k-.05,at=(1.12,1.70,0),lean=-4); y.do(k-.12,dur=.18,ease='grav',sitting=1,lean=10); y.do(k+.08,dur=.14,lean=-6,hpitch=-10,sh=-4); y.do(k+.3,dur=.4,hpitch=10,lean=12,lid=.6); splashes(s,((k+.05,bpx(y,'pel',(0,-4,10)),1.7,20,-90,80),),'front','cfe6ff',1.2); l=li(s,(1.88,1.75,0),yaw=-60,emo='worried',look=(-.5,.2),pack=1,order=3); s.sfx(k+.05,'seat_creak',4); s.sfx(k+.05,'thump',4); s.shake(k+.05,9,.25); cm(s,0,1.1,1.7,.90,1.7); cm(s,k,.95,1.7,.78,2.1,dur=.3)
@shot('I07','i07-0.10')
def _(s):   # one, zero
    W0=s.T; k=W0('i07:ZERO')-.04; cnt(s,'kitchen_floor',1,0,k,hot=RED,z0=1.05,z1=1.4,rn=0,drops=1); s.sfx(k,'beep_low',6); s.sfx(k,'dong_low',3); s.shake(k,12,.3); s.sfx(max(0,k-.9),'heartbeat',5); s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.45*max(0,1-(t-k)/.4))) if t>k else None,'screen')
@shot('I07b','i07:and-0.10')
def _(s):   # clicks shut
    W0=s.T; D=s.dur; k=W0('i07:clicks')+.06; y=feetcu(s,'kitchen_floor',x=1080,y=1060,ppm=1700,blur=9,yaw=-24,bndl=0.,wet=.9); warm(s); mq(y); s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(620,1030,1600,1150),fill('8fb0dc',.40)),'back'); lockon(s,y,'R',k,1e9,'mid',1.25,(0,-5,4)); an=bpx(y,'anR',(0,-4,4)); arcs(s,an,k,k+.6,1.5); s.sfx(k,'metalsnap',7); s.sfx(k+.02,'clang',2); s.shake(k,16,.3); s.cam(0,.47,.72,1.2); s.cam(k,.47,.74,1.45,dur=.08,ease='out'); s.cam(k+.1,.47,.74,1.58,dur=D)
@shot('I07c','i07:against-0.05')
def _(s):   # home
    s.plate('kitchen_wide'); warm(s); D=s.dur; y=kchair(s,emo='tired',look=(.1,-.3),bndl=0.); y.do(-1,dur=.01,lean=8,hpitch=6,lid=.35,R=(-6,-22,22,'grip',0)); y.hold(-1,'R',RXB(1.)); lockon(s,y,'R',-9,sc=1.1); l=li(s,(1.80,1.62,0),yaw=-50,emo='worried',look=(-.5,.1),pack=1,order=6); l.walk(.05,.55,(1.46,1.60,0),swing=.2); l.touch(.5,'R',lambda t:y.bone('chest',t,(-8,-6,8)),.3,'flat'); l.touch(.5,'L',lambda t:y.bone('neck',t,(10,-4,-6)),.3,'flat'); l.do(.7,dur=.4,emo='gentle',lid=1,hroll=10,lean=8); mq(l,.7); y.do(.9,dur=.5,hroll=-8,hpitch=8,emo='gentle'); mq(y,.9); s.sfx(.55,'sigh_cloth',1); s.sfx(1.2,'heartbeat',1); s.sfx(1.6,'drip1',0); vign(s,.5,'12041c',t1=.8); cm(s,0,.95,1.7,.72,2.35); cm(s,.02,.75,1.7,.95,1.5,dur=D+.3)
