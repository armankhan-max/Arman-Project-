import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
@shot('B01','b01-0.12')
def _(s):
    s.plate('kitchen_wide',fg=False); m=s.actor('maa',(-.15,.95,0),yaw=150,emo='gentle',look='cam',pose='work'); m.do(.1,dur=.45,ease='back',yaw=8,pose='clasp'); m.do('b01:mummy',emo='happy',hroll=6,dur=.2); m.do('b01.end-0.1',emo='smug',hroll=-3,dur=.18)
    ap(s,0,-.15,.95,1.05,1.7); ap(s,.35,-.15,.95,1.25,2.3,dur=1.2); s.sfx('b01.end-0.1','magic_shimmer',-12); s.sfx(0,'whoosh_soft',-6)
@shot('B02','b02-0.06')
def _(s):
    s.plate('kitchen_wide',fg=False,blur=3); m=s.actor('maa',(-.1,.8,0),yaw=20,emo='happy',look='down',L=(-2,-24,30,'grip',0),R=(-8,-10,30,'grip',0)); m.hold(0,'L',lambda c,a,h,g:(c.translate(0,8),jar(0,1.05)(c))); m.jump(.1,.05,.3); m.do('b02:dibba',emo='smug',look='cam',dur=.15); s.sfx(.05,'thud_glass',-8)
    ap(s,0,-.1,.8,1.05,2.1); ap(s,0,-.1,.8,1.1,2.35,dur=s.dur,ease='lin')
@shot('B02b','b02:Aur-0.05')
def _(s):
    s.plate('kitchen_wide',fg=False,blur=3); m=s.actor('maa',(0,.8,0),yaw=-22,emo='determined',look='down',L=(-10,-26,28,'grip',0),R=(20,2,26,'grip',-60),crouch=.12); m.hold(0,'L',lambda c,a,h,g:(c.translate(0,8),jar(0,1.05)(c))); m.hold(0,'R',wrench(1.25)); m.wob(0,9,'lean',9,2.6); m.wob(0,9,'twist',16,2.6); m.tremble(0,9,.8); m.do('b02:tight-0.1',emo='angry',lean=12,crouch=.2,dur=.2,ease='snap'); m.do(.2,sweat=1,dur=.4)
    ap(s,0,0,.8,1.0,2.0); ap(s,0,0,.8,1.0,2.35,dur=s.dur); s.sfx(0,'door_creak',-2); s.sfx('b02:tight','seam_rip',-6); s.shake('b02:tight',7,.3)
@shot('B03','b03-0.10')
def _(s):
    s.plate('kitchen_wide',fg=False); m=s.actor('maa',(-.55,.75,0),yaw=42,emo='gentle',look='tum',R=(8,-10,36,'grip',0),L=(4,-40,-14,'fist',0)); m.hold(0,'R',lambda c,a,h,g:(c.translate(0,8),jar(0,1.0)(c))); y=s.actor('tum',(.55,.75,0),yaw=-44,emo='neutral',look='maa'); 
    m.do('b03:Mera',emo='sad',dur=.2,hroll=-7); y.do('b03:de',emo='warm',R=(6,-10,34,'open',0),dur=.3); ap(s,0,0,.75,1.12,2.0); ap(s,0,0,.75,1.15,2.15,dur=s.dur,ease='lin')
@shot('B04','b03.end+0.05')
def _(s):
    s.plate('kitchen_cu_r',blur=4,fg=False); k=.30; y=s.actor('tum',px=(1150,1600),ppm=880,yaw=-8,emo='bored',look=(.7,.2),L=(-8,-14,28,'grip',0),R=(-4,-2,28,'pinch',0)); y.hold(0,'L',lambda c,a,h,g:(c.translate(0,9),jar(0 if a.q['t']-s.t0<k else 1,1.05)(c))); y.do(k,dur=.12,ease='snap',R=(18,16,24,'pinch',0)); y.hold(k,'R',lidp); p=y.point('handR',k); s.prop(lambda c,t:PR.burst(c,1150,760,t-k,r=130,n=11),'front'); y.do(k+.15,look='down',emo='happy',dur=.2)
    s.sfx(k,'pop',4); s.cam(0,.5,.45,1.25); s.cam(k,.5,.45,1.4,dur=.15,ease='back')
@shot('B04b','b04:itna-0.10')
def _(s):
    s.plate('kitchen_wide',fg=False); m=s.actor('maa',(-.35,.75,0),yaw=-150,emo='gentle',look=(0,0),R=(16,-30,-14,'grip',115),L=(4,-40,2,'relax',0)); m.hold(0,'R',wrench(1.7)); m.do('b04:paana',hyaw=70,emo='frozen',look='cam',dur=.15); y=s.actor('tum',(.75,1.0,0),yaw=-40,emo='happy',look='maa',R=(-6,-8,28,'pinch',0)); y.do('b04:tumne',look='cam',emo='curious',hroll=6,dur=.2); y.do('b04:nahi',emo='happy',look='maa',hroll=0,dur=.2)
    ap(s,0,.1,.8,.95,1.8); ap(s,'b04:paana-0.1',.0,.75,.95,2.15,dur=.35,ease='back'); s.sfx('b04:paana','record_scratch',-8)
@shot('B05','b05-0.12')
def _(s):
    s.plate('bedroom_wide'); y=s.actor('tum',(-.1,1.15,0),yaw=-30,emo='worried',look='maa',R=(-6,-12,16,'grip',0),L=(-6,-12,16,'grip',0),lean=8,crouch=.08); m=s.actor('maa',(1.15,1.0,0),yaw=-46,emo='gentle',look='tum',pose='clasp'); 
    def f(c,t): x,yy,p=pk(s,-.1,1.2,.72); u=.6*math.sin(t*3); c.save(); c.translate(x+p*.21,yy+p*.12+u); bag(p/62.)(c); c.restore()
    s.prop(f,'back'); q=s.project(-.1,1.15,0); s.prop(lambda c,t:crack(c,q[0],q[1]+6,clamp((t-s.T('b05:bhaari'))/.4),1.1),'back'); y.do('b05:bhaari',crouch=.2,lean=14,dur=.2,emo='hurt'); y.do('b05:kyun',crouch=.1,lean=6,dur=.3,emo='curious'); m.do(.3,emo='nervous',dur=.2)
    s.shake('b05:bhaari',8,.3); s.sfx('b05:bhaari','money_thud',0); ap(s,0,.4,1.1,.95,1.6); ap(s,0,.4,1.1,1.0,1.8,dur=s.dur)
@shot('B06','b06-0.08')
def _(s):
    s.plate('bedroom_cu',blur=5,fg=False); m=s.actor('maa',px=(1150,1600),ppm=880,yaw=-14,emo='gentle',look=(-.6,.1),R=(10,-40,-10,'fist',0),L=(14,-6,26,'grip',0)); m.hold(0,'L',lambda c,a,h,g:dumbbell(c,s=1.35)); m.do('b06:kitaab-0.05',L=(16,-38,16,'open',0),dur=.18,ease='snap'); m.hold('b06:kitaab','L',None); m.do('b06:kitaab+0.15',emo='frozen',look='cam',dur=.12); k=s.T('b06:kitaab')
    F=lambda c,t:(c.translate(1450,900+max(0,t-k)**2*3200),c.rotate(200*max(0,t-k)),dumbbell(c,s=8.5)) if k<=t<k+.5 else None; s.prop(F,'front'); s.shake(k+.38,14,.35); s.sfx(k+.36,'money_thud',4); s.cam(0,.5,.43,1.2); s.cam(k+.3,.5,.40,1.5,dur=.25,ease='back')
def road(s,X,sit=0,**k):
    pass
@shot('B07','b07-0.10')
def _(s):
    s.plate('street_wide'); D=s.dur; v=1.25; x0=-2.6; y=s.actor('tum',(x0+1.9,.2,0),yaw=80,emo='happy',look=(.6,.2),L=(4,-26,-26,'grip',0),R=(8,2,22,'relax',0)); y.walk(0,D+.2,(x0+1.9+v*(D+.2),.2,0)); y.do(.05,dur=.2,L=(4,-26,-26,'grip',0),R=(8,-6,22,'grip',0)); y.hold(0,'R',PR.phone)
    def f(c,t):
        X=x0+v*t; x,yy,p=pk(s,X,.25); h=y.point('handL',t); c.save(); c.translate(x,yy); k=p/100*1.02; c.scale(k,k); buffalo(c,t,.9); c.restore(); a=(x+k*96,yy-k*96); c.drawPath(spline([a,((a[0]+h[0])/2,(a[1]+h[1])/2+3),h],False),stroke(INK,5.5)); c.drawPath(spline([a,((a[0]+h[0])/2,(a[1]+h[1])/2+3),h],False),stroke('d8a860',3)); [dust(c,x+k*(dx),yy,((t*2.2+i*.31)%1)*.9,k*20,6) for i,dx in enumerate((-58,34))]
        for dx in(-58,34): c.drawPath(poly([(s.project(x0-.5,.25,0)[0],s.project(x0-.5,.25,0)[1]),(x+k*dx,yy+2)],False),stroke('3a2f3a',3.5,.5))
    s.prop(f,'back'); ap(s,0,x0+1.0,.3,.8,1.75); ap(s,0,x0+1.0+v*D*.9,.3,.8,1.75,dur=D,ease='lin'); s.sfx(0,'scooter',-14)
@shot('B07b','b07:Bhains-0.06')
def _(s):
    s.plate('street_wide',blur=9); D=s.dur
    def f(c,t): c.save(); c.translate(560+3*math.sin(t*38),1290); c.scale(7.2,7.2); buffalo(c,t,1.); c.restore(); a=(560+7.2*110,1290-7.2*92); c.drawPath(poly([(a[0]-60,a[1]+30),(2400,360+6*math.sin(t*30))],False),stroke(INK,26)); c.drawPath(poly([(a[0]-60,a[1]+30),(2400,360+6*math.sin(t*30))],False),stroke('d8a860',17)); 
    s.prop(f,'mid'); s.cam(0,.50,.52,1.5); s.cam(0,.52,.50,1.7,dur=D); s.shake(0,4,D); s.sfx(0,'shoe_squeak',-5)
@shot('B07c','b07:Tumne-0.06')
def _(s):
    s.plate('street_wide',blur=5); y=s.actor('tum',px=(1250,1560),ppm=800,yaw=50,emo='happy',look=(.2,-.7),R=(-2,-4,28,'grip',0),L=(10,-24,-22,'grip',0)); y.hold(0,'R',PR.phone); y.wob(0,9,'bob',1.6,3.6); y.wob(0,9,'side',2,1.8); y.laugh(.2,.9,.7)
    def f(c,t): x=640-20*t; yy=1180; c.save(); c.translate(x,yy); c.rotate(-7); c.scale(3.0,3.0); buffalo(c,t,1.); c.restore(); h=y.point('handL',t); c.drawPath(poly([(x+300,yy-330),h],False),stroke(INK,13)); c.drawPath(poly([(x+300,yy-330),h],False),stroke('d8a860',8)); dust(c,x-160,yy,(t*2.4%1)*.9,70,8); dust(c,x+110,yy,((t*2.4+.5)%1)*.9,70,8)
    s.prop(f,'back'); s.cam(0,.47,.48,1.2); s.cam(0,.46,.47,1.32,dur=s.dur,ease='lin')
def bus(s,k):
    P=[]
    for i,(X,sd) in enumerate(((-2.7,31),(-1.55,32),(1.15,33),(2.2,34))):
        a=s.actor(f'p{i}',(X,.3,0),cast=crowd_look(sd),yaw=[20,-15,25,-20][i],emo=['bored','neutral','happy','bored'][i],R=(14,44,6,'grip',0)); P.append(a); a.wob(0,k,'sway',1.2,1.1,i)
    return P
@shot('B08','b08-0.08')
def _(s):
    s.plate('bus_in'); k=s.T('b08:kuch')-.05; P=bus(s,k); y=s.actor('tum',(-.25,.1,0),yaw=12,emo='neutral',look='down',R=(-6,-10,26,'grip',0),L=(-6,-12,26,'grip',0),order=9); y.hold(0,'R',lambda c,a,h,g:(R(c,-11,-13,22,15,1,'e2604a',1.5),c.drawPath(poly([(0,-13),(0,2)],False),stroke(INK,1.2))))
    for i,a in enumerate(P): a.do(k,dur=.42,ease='in',at=((-1.0,1.3,3.4,4.0)[i],.3,0),rot=62+i*7,emo='scared',pose='wide',lift=.16); a.do(k+.42,dur=.12,lift=0,rot=86); 
    s.shake(k,26,.6); s.cam(0,.47,.5,1.12); s.cam(k,.49,.5,1.16,dur=.16,ease='snap'); s.sfx(k,'shoe_squeak',3); s.sfx(k+.1,'crowd_gasp',0); s.sfx(k+.42,'money_thud',3); s.sfx(0,'scooter',-10); y.do(k+.55,dur=.2,emo='curious',look=(.6,-.3)); y.do(k+.1,dur=.15,lean=1)
@shot('B09','b09-0.08')
def _(s):
    s.plate('bus_in'); y=s.actor('tum',(-.55,.15,0),yaw=34,emo='curious',look=(.7,-.7),R=(4,-24,24,'grip',0)); y.hold(0,'R',lambda c,a,h,g:R(c,-9,-6,18,13,1,'e2604a',1.5)); y.do('b09:neeche',hroll=9,lean=10,dur=.25)
    for i,(X,Y,r,sd,em) in enumerate(((.75,.35,88,31,'hurt'),(1.15,.2,97,32,'cry'),(1.0,.0,80,33,'shock'),(1.7,-.05,101,34,'sad'))): a=s.actor(f'p{i}',(X-.6,Y,.10+.17*(3-i)*.6),cast=crowd_look(sd),yaw=0,emo=em,rot=r,pose=['wide','up','rest','mid'][i],shadow=0,look='cam',legs=1); a.tremble(0,9,.4)
    q=s.project(1.1,.1,.75); s.prop(lambda c,t:stars(c,q[0]+60,q[1],t,90),'front'); ap(s,0,.35,.2,.72,1.45); ap(s,0,.35,.2,.75,1.65,dur=s.dur,ease='lin')
def panja(s,**k):
    s.plate('kitchen_table'); y=s.actor('tum',(-.45,1.75,0),sit=.45,yaw=62,look='maa',emo='determined',R=(-2,7,46,'grip',0),L=(4,-26,28,'fist',0)); m=s.actor('maa',(.45,1.75,0),sit=.45,yaw=-62,look='tum',emo='gentle',L=(-2,7,46,'grip',0),R=(4,-26,28,'fist',0)); return y,m
@shot('B10','b10-0.10')
def _(s):
    y,m=panja(s); y.tremble(0,9,.9); m.do('b10:panja',emo='smug',dur=.2); y.do('b10:panja',emo='angry',lean=8,dur=.2,sweat=1); y.wob(0,9,'lean',3,3); s.cam(0,.5,.43,1.4); s.cam(0,.5,.43,1.62,dur=s.dur); s.sfx(0,'door_creak',-7); s.shake(0,3,s.dur)
@shot('B10b','b10:Aur-0.05')
def _(s):
    y,m=panja(s); k=s.T('b10:haar'); y.tremble(0,k,1.2); y.do(0,emo='angry',dur=.05,sweat=1); m.do(.1,emo='happy',dur=.2); y.do(k,dur=.13,ease='snap',R=(16,-8,38,'open',0),lean=16,side=6,emo='shock'); m.do(k,dur=.13,ease='snap',L=(-20,-6,42,'grip',0),lean=12); y.do(k+.45,emo='sad',look='down',dur=.25); m.do(k+.4,L=(8,-18,30,'relax',0),lean=0,emo='gentle',dur=.3)
    p=(PW*.47,PH*.60); s.prop(lambda c,t:(PR.burst(c,p[0],p[1],t-k,r=170,n=13),crack(c,p[0],p[1]+60,clamp((t-k)/.2),1.6,5)),'front'); s.shake(k,24,.45); s.sfx(k,'money_thud',5); s.cam(0,.5,.45,1.6); s.cam(k,.49,.47,1.75,dur=.12,ease='snap')
@shot('B11','b11-0.08')
def _(s):
    s.plate('kitchen_cu_r',blur=3,fg=False); m=s.actor('maa',px=(1150,1600),ppm=880,yaw=-20,emo='gentle',look=(-.6,-.1),R=(12,-2,30,'thumb',0),L=(6,-40,-14,'relax',0)); m.do('b11:Agli',emo='happy',hroll=6,dur=.2); s.cam(0,.5,.43,1.2); s.cam(0,.5,.43,1.3,dur=s.dur,ease='lin')
@shot('B11b','b11.end+0.02')
def _(s):
    s.plate('kitchen_cu_r',blur=3,fg=False); m=s.actor('maa',px=(1150,1600),ppm=880,yaw=30,emo='hurt',look='down',L=(-4,4,28,'claw',0),R=(-8,-8,26,'grip',0)); m.wob(0,9,'handL',0,1) if 0 else None; m.tremble(0,9,1.6); p=m.point('handL',.2); s.prop(lambda c,t:c.drawCircle(p[0],p[1],78,fill('ff3a2a',.35+.15*math.sin(t*16),blur=22)),'front'); s.cam(0,.5,.43,1.35); s.sfx(0,'sad_hit',-9)
@shot('B12','b12-0.06')
def _(s):
    s.plate('bedroom_wide'); k=s.T('b12:kamzor')-.05; X,Y=1.3,2.2; y=s.actor('tum',(.9,1.5,0),yaw=20,emo='sad',look='down',pose='rest'); y.do(k-.35,dur=.35,side=-12 if 0 else 12,lean=2,L=(26,4,6,'flat',0)); h=None
    def f(c,t): q=y.point('handL',k+.1); [crack(c,q[0]+22,q[1]-26,clamp((t-k)/.35),sz,8,col,w) for sz,col,w in((2.1,'d9d2f2',2.6),(2.1,'120a26',1))]; dust(c,q[0]+10,q[1]+60,t-k,60,9,'e6dcf5')
    s.prop(f,'back'); y.do(k+.12,emo='shock',look=(.8,.3),dur=.12); y.do(k+.55,emo='nervous',look='cam',dur=.2,L=(8,-34,8,'relax',0),side=0); s.shake(k,12,.35); s.sfx(k,'seam_rip',2); s.sfx(k,'money_thud',-4); ap(s,0,.75,1.5,.95,1.8); ap(s,0,.85,1.5,1.05,2.2,dur=s.dur)
