import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
CX,CY=.0,-2.7
def duo(s,x,y=2.7,yaw=-78,hy=0,gap=.42,lv=.75,emo='tired',back_=0,order=5):
    """you and Lily side by side; Lily holds your thumb"""
    a=me(s,(x,y,0),yaw=yaw,hyaw=hy,emo=emo,bndl=lv,order=order); l=li(s,(x+(.0 if back_ else gap),y-(.0 if not back_ else 0),0),yaw=yaw,hyaw=hy,emo='worried',pack=1,order=order+1); return a,l
def pair(s,x,y,yaw=0,g=1,emo='tired',le='worried',lv=.7,arm=1,ax=0,**k):
    """seen from the front or the back, Lily on side g, your arm round her"""
    a=me(s,(x,y,0),yaw=yaw,emo=emo,bndl=lv,order=5,**k); l=li(s,((x+.50*g,y-.04,0) if not ax else (x-.04*(1 if abs(yaw)<90 else -1),y+.46*ax,0)),yaw=yaw,emo=le,pack=1,order=4 if arm else 6); h='L' if (g>0)==(abs(yaw)<90) else 'R'
    if arm: a.touch(-1,h,lambda t:l.bone('neck',t,(13 if (g>0)==(abs(yaw)<90) else -13,-4,8 if abs(yaw)<90 else -8)),.01,'flat')
    else: a.do(-1,dur=.01,**{h:(9,-40,4,'fist',0)}); l.touch(-1,'R' if h=='L' else 'L',lambda t:a.bone('wr'+h,t,(0,-4,2)),.01,'fist')
    return a,l
def walk2(a,l,t0,t1,to,g=1,ax=0,**k):
    y0=a.tr['yaw'].v0; a.walk(t0,t1,(to[0],to[1],0),turn=y0,**k); l.walk(t0,t1,((to[0]+.50*g,to[1]-.04,0) if not ax else (to[0],to[1]+.46*ax,0)),turn=y0,**k)
@shot('G01','g01-0.10')
def _(s):   # out of the cardigan
    y=ycu(s,'elm_side',yaw=6,emo='gentle',look=(-.2,-.7),y=1760,ppm=1000,bndl=.83,z0=1.12,z1=1.24,cy=.60); W0=s.T; D=s.dur; k=.62; y.do(-1,dur=.01,hpitch=8,smile=0,R=(-16,-16,12,'grip',0),L=(12,-22,14,'relax',0)); y.do(.1,dur=.25,R=(-18,-20,11,'grip',0)); y.hold(k-.12,'R',RXB(1.25)); y.do(k-.12,dur=.4,ease='back',R=(-4,-8,32,'grip',0)); y.do(k,dur=.3,L=(4,-14,30,'open',0)); s.sfx(.15,'sigh_cloth',2); s.sfx(k-.1,'crinkle2',3)
@shot('G01b','g01:medicine-0.10')
def _(s):   # dry
    s.plate('elm_side',blur=11,fg=False); rain3(s,120,.5); D=s.dur; s.prop(lambda c,t:(lambda q:(bighand(c,s.getlight(t),PW/2-20,960+q,30,-90,'open','L',wrist=0),c.save(),c.translate(PW/2,560+q),rxbag(c,24,0,-3+2*math.sin(t*2)),c.restore(),bighand(c,s.getlight(t),PW/2+400,900+q,24,-160,'flat','R')))(220*(1-smooth(t/.22))),'mid'); splashes(s,[(.35+.4*i,(lambda t,x=x:(x,560,900)),1.5,9,-90,80) for i,x in enumerate((1420,1480,1440))],'front','cfe6ff',1.2); s.prop(lambda c,t:[PR.sparkle(c,PW/2+dx,470+dy,60*max(0,math.sin(math.pi*clamp((t-.3-d)/.5))),1,'ffffff') for dx,dy,d in((-190,-190,0),(170,-230,.2),(210,120,.35))],'front'); s.sfx(.3,'magic_shimmer',-10); s.sfx(.05,'crinkle3',2); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.18,dur=D)
@shot('G01c','g01:stand-0.12')
def _(s):   # on your feet
    elm(s,'side',150,.5,cx=0,cy=CY,w=3,d=1.); D=s.dur; k=.08; y=me(s,(-.15,CY,0),yaw=34,emo='determined',look=(.4,.2),sit=.12,sitting=1,order=5,bndl=.83); floorpose(y,-9,'sit'); y.do(-5,dur=.01,hyaw=-4,seat=.10,fwd=34,lean=6,L=(4,-32,20,'relax',0),R=(-6,-14,24,'grip',0),wet=.8); y.hold(-1,'R',RXB(1.0)); y.do(k,dur=.42,ease='out',sitting=0,fwd=0,lean=0,seat=.5); y.do(k+.42,dur=.2,crouch=0); drips(s,[bpx(y,'wrL'),bpx(y,'pel',(8,-10,0)),bpx(y,'knR')],k,D,.12,None,'mid',.011,4,'cfe6ff'); splashes(s,((k+.1,lambda t:pk(s,-.1,CY-.1,.02),1.8,16,-90,70),),'front','cfe6ff',1.1); s.sfx(k,'sigh_cloth',2); s.sfx(k+.1,'splash',-4); cm(s,0,0,CY,.5,2.5); cm(s,k,0,CY,.85,1.95,dur=.5)
@shot('G02','g02-0.10')
def _(s):   # one arm round your little sister
    elm(s,'side',150,.5,cx=0,cy=2.5,w=3,d=.8); W0=s.T; D=s.dur; k=W0('g02:arm')-.05; y=me(s,(-.55,2.45,0),yaw=22,hyaw=8,emo='gentle',look=(.6,-.6),bndl=.83,order=5); y.do(-1,dur=.01,hpitch=8,smile=.1); y.hold(-1,'R',RXB(.95)); l=li(s,(.35,2.42,0),yaw=-26,emo='worried',look=(-.5,.6),pack=1,order=4); l.do(-1,dur=.01,R=(-8,-20,18,'grip',0),L=(-8,-20,18,'grip',0)); y.touch(k,'L',lambda t:l.bone('neck',t,(13,-4,8)),.40,'flat'); l.do(k+.15,dur=.4,at=(.02,2.40,0),yaw=-8,emo='gentle',hroll=8); mq(l,k+.15); l.touch(k+.35,'R',lambda t:y.bone('chest',t,(8,-14,13)),.3,'flat'); y.do(k+.35,dur=.35,hroll=-7,lid=.3); s.sfx(k,'sigh_cloth',2); cm(s,0,-.1,2.45,.82,2.9); cm(s,.02,-.2,2.45,.82,3.5,dur=D)
@shot('G03','g03-0.10')
def _(s):   # toward home
    elm(s,'side',150,.5,cx=-1,cy=2.5,w=4,d=.8); W0=s.T; D=s.dur; k=W0('g03:slow')-.1; y=me(s,(-.2,2.55,0),yaw=-74,emo='determined',look=(.5,0),bndl=.83,order=5); l=li(s,(.38,2.5,0),yaw=-74,emo='worried',look=(.4,.1),pack=1,order=6); y.do(-1,dur=.01,L=(6,-36,-8,'fist',0),R=(6,-36,-8,'fist',0)); y.hold(-1,'L',RXB(.95)); l.touch(-1,'R',lambda t:y.bone('wrR' if 1 else 'wrL',t,(0,-4,1)),.01,'fist'); y.walk(k,k+1.0,(-.80,2.55,0),swing=.3); l.walk(k+.1,k+1.1,(-.22,2.5,0),swing=0); s.sfx(k+.9,'splash',-9); cm(s,0,0,2.5,.78,2.4); cm(s,.02,-.55,2.5,.78,2.7,dur=D)
@shot('G03b','g03:quiet-0.10')
def _(s):   # one quiet step
    stepcu(s,'elm_side',.30,'R',x=1130,yaw=-52,lv=.80,low=0,snd=-7,ppm=1300,z=(1.15,1.22,1.32))
@shot('G04','g04-0.12')
def _(s): cnt(s,'elm_side',20,19,.22,hot=GRN,z0=1.05,z1=1.2); s.sfx(.22,'beep',2)
@shot('G05','g05-0.10')
def _(s):   # counting
    y=ycu(s,'elm_run',yaw=-8,emo='tired',look=(0,-.5),bndl=.8,z0=1.06,z1=1.2,cy=.46); D=s.dur; y.do(-1,dur=.01,lid=.35); y.wob(0,D+.2,'bob',1.6,1.6)
    def f(c,t):
        n=7
        for i in range(n):
            k=.12+i*.26; u=clamp((t-k)/.16); a=math.radians(-168+156*i/(n-1)); x,yy,p=bpx(y,'head',(0,2,0))(t); X,Y=x+math.cos(a)*p*.46,yy+math.sin(a)*p*.40
            if u>0: c.save(); c.translate(X,Y+8*math.sin(t*3+i)); c.rotate(math.degrees(a)+90); g=back(u)*4.2; c.scale(g,g); shoeprint(c,1.,'7dffb0',.95); c.restore()
    s.prop(f,'mid'); [s.sfx(.12+i*.26,'pop',-9) for i in range(7)]
@shot('G05b','g05:walk-0.10')
def _(s):   # down the flooded sidewalk
    elm(s,'run',190,.6,cx=-5,cy=2.7,w=4,d=.9); D=s.dur; a,l=pair(s,-5.6,2.5,yaw=180,g=1,arm=0,lv=.75,ax=1); walk2(a,l,-.3,D+.4,(-7.8,2.5),ax=1,stride=.55,swing=.3); [(s.sfx(.35+.62*i,'splash',-8),ringp(s,.35+.62*i,*pk(s,-5.8-.45*i,2.8,0)[:2],150,n=2)) for i in range(4)]; cm(s,0,-5.8,2.75,.85,1.75); cm(s,.02,-7.0,2.75,.95,1.6,dur=D)
@shot('G06','g06-0.10')
def _(s):   # her thumb
    s.plate('elm_run',blur=11,fg=False); rain3(s,140,.5); D=s.dur; k=.42
    def f(c,t):
        b=9*math.sin(t*4.6); u=smooth((t-.05)/(k-.05)); bighand(c,s.getlight(t),PW*.55,470+b,30,96,'relax','R'); x,yy=lerp(PW*.24,PW*.455,u),lerp(1230,790,u)+b; bighand(c,s.getlight(t),x,yy,20,-52,'fist' if t>k else 'open','L',sleeve='e58fb4',who='sienna')
    s.prop(f,'mid'); drips(s,[lambda t:(PW*.58,760,900)],.1,D,.4,None,'front',.012,4,'cfe6ff'); s.sfx(k,'sigh_cloth',0); s.sfx(k+.5,'heartbeat',1); s.cam(0,.5,.55,1.05); s.cam(.02,.49,.58,1.25,dur=D)
@shot('G07','g07-0.10')
def _(s): stepcu(s,'elm_run',.22,'R',yaw=30,lv=.75,low=0,snd=-5,ppm=1400,z=(1.12,1.2,1.3))
@shot('G07b','g07:Seventeen-0.12')
def _(s):   # small yellow shoes
    s.plate('elm_run',blur=7,fg=False); D=s.dur; rain3(s,110,.5); k=.34; s.prop(lambda c,t:c.drawOval(sk.Rect.MakeLTRB(620,1090,1760,1220),fill('8fb0dc',.45)),'back'); y=me(s,px=(860,1110),ppm=1250,yaw=24,bndl=.71,order=3); l=li(s,px=(1430,1130),ppm=1250,yaw=-10,order=4); l.do(-1,dur=.01,fRu=24,fRp=-10,fRf=10); l.do(k-.13,dur=.13,ease='grav',fRu=0,fRp=0); y.do(-1,dur=.01,fRu=16,fRp=-10,fRf=10); y.do(k-.12,dur=.13,ease='grav',fRu=0,fRp=0); beep(s,y,k,-1); ringp(s,k,1400,1160,420); wsp(s,k,1400,1150,700,1.9,20); wsp(s,k,880,1140,700,1.9,16); s.sfx(k,'splash',-4); s.cam(0,.5,.80,1.45); s.cam(.02,.5,.80,1.58,dur=D)
@shot('G07c','g07:Sixteen-0.12')
def _(s):   # smaller and smaller
    elm(s,'side',170,.55,cx=-2,cy=2.5,w=5,d=.8); D=s.dur; y=me(s,(-1.7,2.6,0),yaw=-76,emo='tired',look=(.4,-.2),bndl=.67,order=5); l=li(s,(-1.12,2.55,0),yaw=-76,emo='worried',look=(.4,.1),pack=1,order=6); y.do(-1,dur=.01,R=(6,-36,-8,'fist',0),L=(6,-36,-8,'fist',0)); l.touch(-1,'R',lambda t:y.bone('wrR',t,(0,-4,1)),.01,'fist'); y.walk(-.4,D+.5,(-3.3,2.6,0),stride=.55,swing=.3); l.walk(-.4,D+.5,(-2.72,2.55,0),stride=.42,swing=0); beep(s,y,.30,-1); s.sfx(.3,'splash',-7); s.sfx(.95,'splash',-9); cm(s,0,-1.6,2.5,.8,2.1); cm(s,.02,-2.6,2.5,.95,1.6,dur=D)
