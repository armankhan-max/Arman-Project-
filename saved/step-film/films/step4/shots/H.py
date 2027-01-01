import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
TX,TY=-4.55,3.55
def tend(s,cam_='end',x=TX,y=TY,yaw=0,**k): d=dict(emo='worried',look=(0,.2),order=5); d.update(k); a=tn(s,(x,y,.03),yaw=yaw,**d); a.do(-1,dur=.01,sh=4); return a
@shot('H01','h01-0.10')
def _(s):   # far away, alone
    daw(s,'out'); D=s.dur; a=tend(s); leaves(s,8,4,90); s.sfx(0,'wind_soft',2); s.sfx(1.5,'dong_low',0); cm(s,0,TX-.3,TY,1.0,1.25); cm(s,.02,TX-.1,TY,1.0,1.9,dur=D)
@shot('H02','h02-0.10')
def _(s):   # no boots
    s.plate('dawn_end',blur=12,fg=False); sunny(s); D=s.dur; W0=s.T; k=W0('h02:boots')+.12
    def f(c,t):
        g=back(clamp((t+.06)/.24)); 
        for x in(-150,150): c.save(); c.translate(1150+x,960); c.scale(4.6*g,4.6*g); p=spline([(-24,-128),(22,-128),(20,-40),(40,-24),(58,-12),(58,0),(-24,0),(-22,-40)],True,.07); c.drawPath(p,stroke(INK,4.6)); c.drawPath(p,fill('c9803a')); c.drawRect(sk.Rect.MakeXYWH(-23,-124,44,12),fill('ffe08a')); R(c,-26,-3,86,7,2,'5a3320',3); c.drawPath(spline([(-14,-104),(-13,-60),(-12,-30)],False),stroke('f0b878',4)); c.restore()
        nopelens(c,1190,680,360,(t-k)/.3)
    s.prop(f,'mid'); s.sfx(0,'pop',1); s.sfx(k,'whoosh_fast',-1); s.shake(k+.25,8,.2); s.cam(0,.5,.52,1.0); s.cam(.02,.5,.52,1.1,dur=D)
@shot('H02b','h02:No#2-0.10')
def _(s):   # no coat
    s.plate('dawn_end',blur=12,fg=False); sunny(s); D=s.dur; W0=s.T; k=W0('h02:coat')-.02
    def f(c,t):
        g=back(clamp((t+.06)/.24)); c.save(); c.translate(1150,590); c.scale(4.4*g,4.4*g); b=spline([(-46,-66),(46,-66),(56,40),(60,92),(-60,92),(-56,40)],True,.06); sl=lambda q:spline([(q*44,-64),(q*66,-40),(q*88,44),(q*66,54),(q*48,-10)],True,.10)
        for p,col in((sl(-1),'ffffff'),(sl(1),'ffffff'),(b,'d92b4b')): c.drawPath(p,stroke(INK,5)); c.drawPath(p,fill(col))
        c.drawPath(poly([(0,-64),(0,92)],False),stroke(INK,3)); c.drawPath(spline([(-24,-70),(0,-48),(24,-70)],False),stroke('ffffff',9)); [c.drawCircle(6,y,3,fill('ffd23f')) for y in(-30,0,30,60)]; c.drawPath(poly([(-40,-50),(-30,-50),(-34,80),(-46,80)]),fill('ffffff',.35)); c.restore(); u=(t-.25)/.4
        if 0<u<1: PR.sparkle(c,980,330,120*math.sin(math.pi*u),1,'ffffff')
        nopelens(c,1150,620,360,(t-k)/.3)
    s.prop(f,'mid'); s.sfx(0,'pop',1); s.sfx(.25,'magic_shimmer',-8); s.sfx(k,'whoosh_fast',-1); s.shake(k+.25,8,.2); s.cam(0,.5,.52,1.0); s.cam(.02,.5,.52,1.1,dur=D)
@shot('H03','h03-0.10')
def _(s):   # plain sneakers
    a=feetcu(s,'dawn_end',x=1130,y=1110,ppm=1500,blur=9,name='tesn',cast=TESN,speaker='TESSA',yaw=-20,bnd=0,emo='worried',wet=.4); sunny(s); mq(a); D=s.dur; a.do(-1,dur=.01,fLf=10); a.do(.5,dur=.2,fRp=8); a.do(.8,dur=.2,fRp=0); s.sfx(.3,'splash',-10); s.cam(0,.5,.76,1.25); s.cam(.02,.5,.76,1.4,dur=D)
@shot('H03b','h03:soaked-0.10')
def _(s):   # soaked hoodie
    a=scu(s,'tesn','dawn_end',yaw=-10,emo='worried',look=(-.2,-.3),y=1800,ppm=900,z0=1.12,z1=1.24,cy=.58,wet=.9); sunny(s); mq(a); D=s.dur; a.do(-1,dur=.01,sh=6,R=(-10,-14,20,'fist',0),L=(-10,-14,20,'fist',0),browh=3); a.tremble(0,D+.2,.9); drips(s,[bpx(a,'head',(-18,-16,8)),bpx(a,'head',(17,-14,8)),bpx(a,'elR',(0,-6,2)),bpx(a,'elL',(0,-6,2))],0,D,.3,None,'mid',.012,3,'cfe6ff'); s.sfx(.3,'drip1',2); s.sfx(1.0,'drip3',2)
def tfeet(s,x=1130,y=1110,ppm=1700,yaw=-20,lv=1.,plate='dawn_end',blur=9): a=feetcu(s,plate,x=x,y=y,ppm=ppm,blur=blur,name='tesn',cast=TESN,speaker='TESSA',yaw=yaw,bnd=1,bndl=lv,emo='worried',wet=.4); sunny(s); mq(a); return a
@shot('H04','h04-0.10')
def _(s):   # round her right ankle
    a=tfeet(s); D=s.dur; b=bpx(a,'anR',(0,2,4))(0); s.sfx(.3,'metalsnap',2); s.shake(.3,7,.2); s.cam(0,.5,.60,1.0); s.cam(.02,b[0],b[1],1.55,dur=D)
@shot('H04b','h04:gleaming-0.12')
def _(s):   # the same band
    a=tfeet(s,y=1230,ppm=3100,blur=12); D=s.dur; an=bpx(a,'anR',(0,4.2,5)); b=an(0); s.prop(lambda c,t:[(lambda p,u:PR.sparkle(c,p[0]-150+300*u,p[1]-36,130*math.sin(math.pi*u),1,'ffffff') if 0<u<1 else None)(an(t),(t-q)/.55) for q in(.2,1.0)],'mid'); s.sfx(.2,'magic_shimmer',-7); s.cam(0,b[0],b[1]-60,1.05); s.cam(.02,b[0],b[1]-30,1.4,dur=D,ease='lin')
@shot('H05','h05-0.10')
def _(s):   # full, red, counting
    cnt(s,'dawn_end',24,None,z0=1.0,z1=1.2,rn=0,drops=1,blink=1); [s.sfx(.05+i*.42,'beep_low',4) for i in range(3)]; s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,.12+.12*math.sin(t*15))),'screen'); s.shake(.05,7,.2)
@shot('H05b','h05:ONE-0.12')
def _(s):   # one hundred
    a=scu(s,'tesn','dawn_end',yaw=0,emo='shock',look=(0,-.9),z0=1.2,z1=1.3,cy=.49); sunny(s); mq(a); a.do(-1,dur=.01,sh=6,hpitch=8); s.prop(lambda c,t:glow(c,PW/2,PH+100,1500,'ff3b4e',.42+.32*math.sin(t*15)),'front'); s.prop(lambda c,t:(lambda g:bigbill(c,PW*.78,PH*.36,560*g,100,-8+3*math.sin(t*3)))(back(clamp((t+.02)/.22))),'front') if 0 else None; s.sfx(.05,'beep_low',4)
@shot('H06','h06-0.10')
def _(s):   # his door, last night
    z=scu(s,'zoe','dawn_stepm',yaw=14,emo='worried',look=(.4,.2),z0=1.18,z1=1.32,cy=.48); sunny(s); z.do(-1,dur=.01,browh=3); z.mcap=.75; z.do(.6,dur=.3,look=(-.5,-.1),hyaw=-10); z.do(1.3,dur=.3,look=(.4,.2),hyaw=0)
@shot('H07','h07-0.10')
def _(s):   # you listen
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=-14,emo='curious',look=(-.4,.0),bnd=0,z0=1.22,z1=1.28,cy=.48); sunny(s); mq(y)
def office(s,dadlook=None):
    """Tessa in front of her father's desk at night"""
    s.plate('house_sock',blur=12,fg=False,grade=dict(sat=.7,tint=(.62,.62,.92),bright=-.03)); s.light(tint=(.90,.90,1.06),shade=(.66,.62,.86)); s.prop(lambda c,t:glow(c,560,560,900,'ffc070',.30),'back')
DADL=Look(**{**LOOKS['mom'].__dict__,'h':1.2,'hair':'5a4a3a','hairhi':'8f765a','style':'swoop','outfit':'blazer','top':'2f3560','inner':'ffffff','sleeve':None,'fem':0,'lash':0,'sw':27,'ww':19,'pants':'2a2740','shoe':'2a2740'})
def dad(s,**k): d=dict(cast=DADL,speaker='NOBODY',emo='shock',order=3); d.update(k); a=s.actor('dadt',**d); mq(a); return a
def deskd(s,Y=930): deskf(s,Y,'7a4a34','4e2c28')
@shot('H08','h08-0.10')
def _(s):   # everything
    office(s); D=s.dur; d=dad(s,px=(640,1470),ppm=740,yaw=48,look=(.6,0)); a=tn(s,px=(1620,1470),ppm=780,yaw=-50,emo='hurt',look=(-.6,.1),bnd=0,wet=.9,order=4); a.do(-1,dur=.01,R=(4,-4,34,'open',0),L=(8,-8,30,'open',0)); a.wob(0,D,'hpitch',4,3); a.do(.1,dur=.1,mopen=.5); a.do(.3,dur=.1,mopen=.1); a.do(.5,dur=.1,mopen=.6); a.do(.75,dur=.1,mopen=.05); s.prop(tearp(a,-1,.25,sp=1.1),'front'); s.cam(0,.5,.5,1.05); s.cam(.02,.5,.5,1.15,dur=D); s.sfx(0,'timewarp',-10)
@shot('H09','h09-0.10')
def _(s):   # shut it down
    office(s); deskd(s,1010); D=s.dur; W0=s.T; k=W0('h09:shut')+.12
    def f(c,t):
        c.save(); c.translate(1150,640); R(c,-520,-400,1040,690,34,'3a3f5c',18); R(c,-480,-362,960,610,14,'101a38',6); R(c,-90,290,180,70,8,'3a3f5c',14); on=t<k; col='ff3b4e' if on else '3a4468'
        for i in range(4): c.drawPath(poly([(-470,-230+i*130),(470,-230+i*130)],False),stroke('24305a',5))
        P_=[(-440+i*44,60-150*abs(math.sin(i*1.7+ (t if on else k)*4))*(1 if on else 0)) for i in range(21)]; c.drawPath(poly(P_,False),stroke(col if on else '5dff9a',14)); b=.6+.4*math.sin(t*16) if on else 0
        c.drawCircle(400,-290,28,fill('ff3b4e',.3+.7*b) if on else fill('2a3560'))
        if not on: glow(c,0,60,460,'5dff9a',.28)
        c.restore(); v=smooth((t-k+.3)/.25); w=smooth((t-k-.15)/.25); c.drawCircle(1890,930,70-0,stroke(INK,16)); c.drawCircle(1890,930+ (14 if t>k else 0),66,fill('ff3b4e' if on else '7a2a3c')); bighand(c,s.getlight(t),1890+300*(1-v)+260*w,780-260*(1-v)-200*w,19,130,'point','R',who='mom',sleeve='2f3560')
    s.prop(f,'mid'); s.sfx(k,'thump',2); s.sfx(k+.05,'beep_low',1); s.sfx(k+.1,'metalsnap',-3); s.shake(k,8,.2); s.cam(0,.5,.5,1.0); s.cam(.02,.52,.52,1.1,dur=D)
@shot('H09b','h09:account-0.45')
def _(s):   # your light goes out
    a=tn(s,px=(1150,1960),ppm=980,yaw=-10,emo='angry',look=(-.3,0),bnd=0,wet=.9); office(s); a.do(-1,dur=.01,sh=2,lid=.2); s.sfx(.1,'breath',0); s.cam(0,.5,.48,1.2); s.cam(.02,.5,.48,1.32,dur=s.dur)
@shot('H10','h10-0.10')
def _(s):   # she holds out the band
    office(s); D=s.dur; W0=s.T; d=dad(s,px=(640,1470),ppm=740,yaw=52,emo='worried',look=(.6,-.3)); a=tn(s,px=(1580,1470),ppm=780,yaw=-46,emo='determined',look=(-.6,-.1),bnd=0,wet=.9,order=4); a.do(.2,dur=.3,ease='back',R=(6,4,42,'open',0)); d.do(.9,dur=.3,R=(4,0,40,'grip',0)); d.hold(.9,'R',lambda c,a_=None,h=None,ang=0:(c.save(),c.translate(0,-15),c.drawOval(sk.Rect.MakeLTRB(-12,-9,12,5),stroke(INK,8.4)),c.drawOval(sk.Rect.MakeLTRB(-12,-9,12,5),stroke('e6ecfb',5.6)),R(c,-6,1,12,6,1.4,'1c1440',1.6),R(c,-4,3,2,2.6,.4,'5dff9a',0.1),R(c,-1,3,2,2.6,.4,'5dff9a',0.1),R(c,2,3,2,2.6,.4,'5dff9a',0.1),c.restore())); s.sfx(.9,'magic_shimmer',-8); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.52,1.2,dur=D)
@shot('H10b','h10:band-0.30')
def _(s):   # click
    a=tfeet(s,plate='house_sock',y=1130,ppm=1900,blur=12); s.plate_grade=dict(sat=.7,tint=(.62,.62,.92),bright=-.03); s.light(tint=(.90,.90,1.06),shade=(.66,.62,.86)); D=s.dur; W0=s.T; k=W0('h10:ankle')-.05; a.do(-1,dur=.01,bnd=0); a.do(k,dur=.02,bnd=1); beep(s,a,k+.15,0); an=bpx(a,'anR',(0,0,4))
    s.prop(lambda c,t:(lambda b,u:[bighand(c,s.getlight(t),b[0]+g*lerp(520,190,u)+g*500*smooth((t-k-.15)/.3),b[1]-60*(1-u)-10,17,0 if g<0 else 180,'pinch','L' if g<0 else 'R',who='chloe',sleeve='8a90b0') for g in(-1,1)])(an(t),smooth(t/max(.1,k))),'mid'); s.sfx(k,'metalsnap',5); s.shake(k,9,.2); b=an(0); s.cam(0,b[0],b[1]-40,1.1); s.cam(.02,b[0],b[1]-30,1.35,dur=D)
@shot('H11','h11-0.10')
def _(s):   # to understand
    z=scu(s,'zoe','dawn_stepm',yaw=10,emo='sad',look=(.3,.2),z0=1.25,z1=1.4,cy=.48); sunny(s); z.do(-1,dur=.01,browh=3); z.mcap=.7
@shot('H11b','h11:what-0.10')
def _(s):   # what she laughed at: Tessa now
    a=scu(s,'tesn','dawn_end',yaw=-6,emo='sad' if 0 else 'worried',look=(0,.1),z0=1.2,z1=1.42,cy=.48); sunny(s); mq(a); a.do(-1,dur=.01,browh=4,sh=4); s.prop(tearp(a,1,.7,sp=1.1),'front'); s.sfx(.7,'drip1',0); s.sfx(.1,'wind_soft',0)
