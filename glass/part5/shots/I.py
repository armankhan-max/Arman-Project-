import sys; sys.path.insert(0,'/root/cartoon/films/glass5/shots')
from _pp import *
@shot('I01','i01-0.10')
def _(s):   # not the coach
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0('i01:not')-.08; k=s.actor('kira',px=(420,1780),ppm=880,yaw=46,emo='curious',look=(.6,.05),smear=0,gl=1,gly=34,order=4); c_=s.actor('chloe',px=(1230,1590),ppm=860,cast=CHH,speaker='CHLOE',yaw=-10,emo='scared',look=(.3,.1),order=3); k.touch(-1,'R',lambda t:c_.bone('neck',t,(-3,-9,14)),.01,'fist'); c_.do(-1,dur=.01,pose='mid'); c_.do(.02,dur=.14,emo='yell',lean=5,pose='up'); c_.do(q,dur=.2,yaw=12,look=(-.6,0),pose='mid'); c_.wob(q,D,'hyaw',13,2.4); c_.wob(0,D,'sway',1.2,7); k.do(.1,dur=.12,lean=-6,emo='shock'); k.do(.1,dur=.05,mopen=0); k.do(.7,dur=.3,emo='curious',lean=0); s.sfx(.02,'whoosh_soft',0); s.shake(.03,8,.25); s.cam(0,.52,.42,1.15); s.cam(.03,.53,.41,1.35,dur=D)
@shot('I01b','i01:her-0.14')
def _(s):   # HER
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; g=W0('i01:girl')-.05; e=W0('i01:gray')-.08; c_=s.actor('chloe',px=(960,1620),ppm=880,cast=CHH,speaker='CHLOE',yaw=22,emo='yell',look=(.5,0),order=3); c_.do(-1,dur=.01,L=(20,-16,20,'open',0)); c_.do(.0,dur=.16,R=(8,-2,40,'point',0)); c_.do(0,dur=.15,lean=7); c_.wob(0,D,'sway',1.4,8); c_.do(e,dur=.2,lean=12,hroll=-5); s.prop(lambda c,t:bighand(c,CL,820+3*math.sin(t*9),1000,17,-22,'grip',side='R',sleeve='ffffff',cuff='f2b632',who='kira'),'mid'); pt=lambda c,t:(lambda u:bighand(c,CL,1500+10*math.sin(t*23),lerp(1300,770,u),24,-24+3*math.sin(t*19),'point',side='L',sleeve='d92b4b'))(back(clamp(t/.2),1.4)); s.prop(pt,'screen'); c_.do(-1,dur=.01,R=(6,-30,4,'relax',0)); s.sfx(.0,'whoosh_fast',0); s.sfx(e,'dong_low',-4); s.shake(.12,8,.2); s.cam(0,.47,.42,1.2); s.cam(.03,.48,.41,1.5,dur=D)
def duo(s,X=4.55,cup=True,pack=1,**k):
    y=ty(s,(X,1.0,0),yaw=-46,hyaw=14,emo='bored',look=(-.6,0),order=5,**{**dict(pack=pack),**k}); m=s.actor('maya',(X+.85,1.25,0),yaw=-40,hyaw=10,emo='worried',look=(-.6,0),order=4)
    if cup: y.do(-1,dur=.01,R=(2,-12,30,'grip',0)); y.hold(-1,'R',teaprop(1.))
    return y,m
@shot('I02','i02-0.14')
def _(s):   # four inches of nothing
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; a=W0('i02:dangling')-.1; b=W0('i02:pointing')-.1; k,c_=hoist(s,emo='yell'); c_.do(-1,dur=.01,mopen=0,teeth=1); y,m=duo(s,4.75); c_.touch(b,'L',lambda t:('px',c_.bone('shL',t)[1]+210,c_.bone('shL',t)[2]+30,30),.2,'point'); c_.do(b,dur=.2,yaw=30); k.do(b+.4,dur=.4,look=(.9,0)); m.do(b+.3,dur=.2,emo='shock',mopen=0); y.do(b+.5,dur=.05,lid=.1); y.do(b+.62,dur=.06,lid=.55); leaves(s,6,5)
    def ruler(c,t):   # the gap under her boots
        if a<t<b: 
            x,yy,p=pk(s,2.62,1.45,.0); x1,y1,_=pk(s,2.62,1.45,.24); u=smooth((t-a)/.25); [c.drawPath(poly([(x,yy),(x,lerp(yy,y1,u))],False),stroke(q,w)) for q,w in((INK,13),('ffe27a',6))]; [c.drawPath(poly([(x-16,z),(x+16,z)],False),stroke('ffe27a',6)) for z in(yy,lerp(yy,y1,u))]
    s.prop(ruler,'mid'); s.sfx(0,'whoosh_soft',-6); [s.sfx(.4+.45*i,'sigh_cloth',-10) for i in range(6)]; s.sfx(b,'whoosh_fast',0); s.sfx(b+.15,'pop',-2); ap(s,0,2.2,1.4,1.2,2.1); ap(s,a,2.3,1.4,.55,2.4,dur=.5); ap(s,b-.1,3.35,1.3,1.1,1.55,dur=.45)
@shot('I03','i03-0.14')
def _(s):   # what you see, one
    s.plate('court_r',blur=1,fg=False); s.cx0=2; W0=s.T; D=s.dur; k,c_=hoist(s); ap(s,0,2.2,1.4,.8,1.9); ap(s,.03,2.3,1.4,.58,2.9,dur=D); [s.sfx(.2+.35*i,'sigh_cloth',-6) for i in range(4)]; hush(s,0,.4,.5,.5); s.sfx(.05,'whoosh_soft',-10)
@shot('I04','i04-0.14')
def _(s):   # what you see, two
    s.plate('court_cu',blur=3); W0=s.T; D=s.dur; q=W0('i04:white')-.1; f=W0('i04:jacket')+.05; k=s.actor('kira',px=(1130,1480),ppm=930,yaw=30,emo='smug',look=(-.2,0),smear=0,gl=1,gly=34); k.do(f,dur=.05,smear=1.,smw=1.35); k.do(f+.45,dur=.06,smear=0); s.fade(f,f+.12,.7,0,col='ffd6e2'); s.prop(lambda c,t:[PR.sparkle(c,*(lambda b:b[:2])(bpx(k,'chest',(x,y,14))(t)),80*math.sin(math.pi*clamp((t-q-d)/.5)),1,'ffffff') for x,y,d in((-9,3,0),(10,-9,.25))],'mid'); s.sfx(q,'coin_ding',-8); s.sfx(f,'splat',0); s.sfx(f,'timewarp',-6); s.cam(0,.5,.46,1.2); s.cam(.03,.5,.49,1.42,dur=D)
@shot('I05','i05-0.14')
def _(s):   # click
    W0=s.T; D=s.dur; q=W0('i05:clicks')-.02; y=cu(s,'court_cu','tum',x=1120,y=1620,ppm=900,blur=3,z0=1.18,z1=1.46,cy=.42,yaw=-8,emo='neutral',gl=1,pack=1,look=(-.3,.05)); y.do(.5,dur=.4,look=(-.1,-.5)); y.do(q-.05,dur=.10,look=(0,0),emo='determined'); y.do(q+.4,dur=.4,emo='dry')
    def gear(c,x,y_,r,n,a,col):
        p=poly([(x+(r*(1.18 if (j%4) in(1,2) else .96))*math.cos(a+j*math.pi/(2*n)),y_+(r*(1.18 if (j%4) in(1,2) else .96))*math.sin(a+j*math.pi/(2*n))) for j in range(4*n)]); c.drawPath(p,stroke(INK,12)); c.drawPath(p,fill(col)); c.drawCircle(x,y_,r*.42,stroke(INK,10)); c.drawCircle(x,y_,r*.42,fill('fff8ea'))
    def gs(c,t):
        u=back(clamp((t-.25)/.35),1.4); v=smooth((t-q+.45)/.45)
        if u<=0: return
        a=min(t,q)*1.6; al=u; c.save(); c.translate(1500,330); c.scale(al,al); gear(c,0,0,120,9,a,'ffc23d'); gear(c,lerp(330,214,v),lerp(-90,34,v),88,7,-a*9/7+.16,'4fc0ae'); c.restore()
        PR.burst(c,1500+112,350,t-q,r=330,n=18,col='ffffff')
    s.prop(gs,'screen'); s.sfx(.3,'clock_ticks',-6); s.sfx(q,'metalsnap',6); s.sfx(q,'clink',2); s.sfx(q+.05,'dong_low',2); s.shake(q,5,.15)
@shot('I06','i06-0.12')
def _(s):   # the cup
    s.plate('court_r',fg=False); s.cx0=4; W0=s.T; D=s.dur; g=W0('i06:maya')+.1; y,m=duo(s,4.45,cup=False); y.do(-1,dur=.01,R=(2,-12,30,'grip',0),L=(4,-14,30,'grip',0)); y.hold(-1,'L',teaprop(1.)); y.do(.0,dur=.3,yaw=20,hyaw=0,look=(.4,-.1)); y.touch(.05,'L',lambda t:m.bone('chest',t,(-17,-8,30)),g-.05,'grip'); m.touch(.1,'R',lambda t:m.bone('chest',t,(-14,-9,30)),g-.05,'grip'); y.hold(g+.05,'L',None); m.hold(g+.05,'R',teaprop(1.)); y.touch(g+.2,'L',None,.3); m.do(g,dur=.2,look=(-.3,-.6),emo='curious'); m.do(g+.45,dur=.25,look=(-.6,.1),emo='worried'); s.sfx(g+.05,'clink',0); s.sfx(g,'drip1',-8); ap(s,0,4.85,1.1,1.15,2.2); ap(s,.03,4.9,1.1,1.15,2.6,dur=D)
@shot('I07','i07-0.14')
def _(s):   # don't spill
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; q=W0("i07:don't")-.12; m=s.actor('maya',px=(1690,1620),ppm=830,yaw=-34,emo='worried',look=(-.6,.05),order=3); m.do(-1,dur=.01,R=(2,-10,32,'grip',0)); m.hold(-1,'R',teaprop(1.)); y=s.actor('tum',px=(860,1600),ppm=860,yaw=24,emo='dry',gl=1,pack=1,look=(.5,0),order=4); y.do(q,dur=.25,L=(6,0,34,'point',0),emo='bored',hroll=4); y.do(q+.75,dur=.3,pose='rest',hroll=0,yaw=-10,look=(-.4,0)); m.do(q+.35,dur=.2,look=(-.3,-.6)); s.sfx(q,'pop',-8); s.cam(0,.52,.43,1.14); s.cam(.03,.50,.43,1.26,dur=D)
@shot('I08','i08-0.14')
def _(s):   # the bag comes off
    s.plate('court_r',fg=False); s.cx0=3.4; W0=s.T; D=s.dur; a=W0('i08:slip')-.1; b=W0('i08:drop'); h=346.77-s.t0; X,Y=3.72,.62; y=ty(s,(4.25,.85,0),yaw=-30,emo='bored',look=(-.4,0),order=4); y.touch(a,'L',lambda t:y.bone('shL',t,(1,-4,13)),.25,'grip'); y.do(a+.35,dur=.5,twist=16,lean=4); y.do(b-.15,dur=.05,pack=0); y.touch(b-.15,'L',None,.3); y.do(b-.15,dur=.35,R=(20,-14,20,'grip',0),twist=0); y.do(h-.32,dur=.12,R=(22,-14,20,'open',0)); y.do(h+.05,dur=.35,pose='rest')
    m=s.actor('maya',(5.25,1.15,0),yaw=-36,emo='worried',look='tum',order=3); m.do(-1,dur=.01,R=(2,-10,32,'grip',0)); m.hold(-1,'R',teaprop(1.)); m.do(h,dur=.07,lift=.07,emo='shock',mopen=0); m.do(h+.08,dur=.1,lift=0)
    H0=lambda t:bpx(y,'wrR',(0,-4,2))(t)
    def bag(c,t):
        if t<b-.12: return
        x0,y0,p=H0(min(t,h-.30)); x1,y1,_=pk(s,X,Y,.0); p1=s.ppm(X,Y,0); u=clamp((t-h+.30)/.30); off=.42*p; c.save()
        if t<h-.30: c.translate(x0,y0+off); c.rotate(5*math.sin(t*6))
        else: c.translate(lerp(x0,x1,u),lerp(y0+off,y1,u*u)); c.rotate(-3 if t>h else 0); sq=1-.13*math.exp(-9*(t-h))*math.cos((t-h)*30) if t>h else 1.04; c.scale(2-sq if t>h else .98,sq)
        c.scale(p1/100*1.12,p1/100*1.12); groundbag(c); c.restore()
    s.prop(bag,'mid'); crackg(s,X,Y,h,4,70); s.prop(lambda c,t:PR.burst(c,*pk(s,X,Y,.1)[:2],t-h,r=300,n=20,col='ffe27a'),'mid'); [s.prop(lambda c,t,g=g:dust(c,pk(s,X,Y,.03)[0]+g*170,pk(s,X,Y,.03)[1],t-h,100,14,'e9e2d2') if t>h else None,'mid') for g in(-1,1)]; s.prop(lambda c,t:chips(c,*pk(s,X,Y,.05)[:2],t-h,1.5,16,('d9d5cc','b5ae9f','f4f0e6')) if t>h else None,'mid')
    s.sfx(a+.1,'sigh_cloth',0); s.sfx(b,'metalcreak',-8); s.sfx(h-.28,'whoosh_soft',0); s.sfx(h,'thump',10); s.sfx(h,'crack1',6); s.sfx(h+.02,'dong_low',6); s.shake(h,30,.55); ap(s,0,4.3,1,1.15,2.3); ap(s,b-.1,4.05,.9,.9,1.75,dur=.6); ap(s,h+.02,3.95,.9,.75,1.95,dur=.12,ease='out')
@shot('I09','i09-0.14')
def _(s):   # the whole courtyard feels it
    s.plate('court_wide',fg=False); s.cx0=1; W0=s.T; D=s.dur; q=W0('i09:vibrates')-.1; tt(s); n,r=heap(s); L=students(s,[(-5.0,2.2,40,3)],'worried'); k,c_=hoist(s); y=ty(s,(4.25,.85,0),yaw=-46,hyaw=14,emo='bored',look=(-.6,0),order=5,pack=0); m=s.actor('maya',(5.2,1.15,0),yaw=-36,emo='shock',look=(-.5,0),order=4,mopen=0); m.do(-1,dur=.01,R=(2,-10,32,'grip',0)); m.hold(-1,'R',teaprop(1.)); at3(s,3.72,.62,0,lambda c,t:groundbag(c,1.12),'mid'); crackg(s,3.72,.62,-1,4,70)
    for i,a in enumerate([n,r,k,c_,m]+L): a.do(q+.03*i,dur=.07,lift=a.tr['lift'].at(0)+.06); a.do(q+.08+.03*i,dur=.1,lift=a.tr['lift'].at(0)); a.do(q+.1,dur=.12,emo='shock'); a.do(q+.1,dur=.05,mopen=0,teeth=0)
    ripple(s,3.72,.62,q-.05,4,3.2,.2,'back',.9); leaves(s,14,8,1.0); s.sfx(q-.05,'thump',4); s.sfx(q,'dong_low',4); s.sfx(q+.05,'metalcreak',-10); s.sfx(q+.2,'crowd_gasp',-8); s.shake(q-.05,22,.9); ap(s,0,3.9,1,.9,1.9); ap(s,.05,2.4,1.2,1.25,1.42,dur=.8)
@shot('I09b','i09:so-0.12')
def _(s):   # rings on water
    s.plate('court_pud'); s.cx0=1.8; W0=s.T; D=s.dur; q=W0('i09:puddle')-.7; ripple(s,1.75,-.52,.1,10,.62,.2,'back',.95); lf=[(1.35,-.75,'f0952c'),(2.2,-.45,'e0503a')]; [s.prop(lambda c,t,X=X,Y=Y,cc=cc:(lambda P:(c.save(),c.translate(P[0],P[1]-5*math.sin(t*17+X)),c.rotate(20*math.sin(t*11+X)),c.scale(P[2]/100,P[2]/100*.7),leafp(c,1.1,cc),c.restore()))(pk(s,X,Y,.02)),'back') for X,Y,cc in lf]; [s.sfx(.15+.28*i,('drip1','drip2','drip3')[i%3],-2) for i in range(6)]; [s.shake(.1+.4*i,7-i,.3) for i in range(4)]; s.sfx(.1,'dong_low',-2); ap(s,0,1.9,-.5,.0,1.25); ap(s,.03,1.75,-.5,.0,1.55,dur=D)
@shot('I10','i10-0.12')
def _(s):   # Bree, from the grass
    s.plate('court_mid',blur=2,fg=False); s.cx0=-1; W0=s.T; D=s.dur; tt(s); n,r=heap(s,'worried'); q=W0('i10:whisper')-.1; r.do(0,dur=.2,look=(.8,.1)); r.do(q,dur=.3,lean=9,yaw=-10,look=(-.5,.1)); r.touch(q,'R',lambda t:r.bone('head',t,(-15,-15,20)),.3,'flat'); n.do(q+.4,dur=.3,look=(.6,.1),yaw=34); [a.do(0,dur=.01,mopen=0,teeth=0) for a in(n,r)]; s.sfx(q,'sigh_cloth',-8); ap(s,0,-1.0,1.6,.55,2.2); ap(s,.03,-1.05,1.6,.50,2.8,dur=D)
@shot('I11','i11-0.34')
def _(s):   # definitely NOT textbooks
    s.plate('court_mid',blur=3,fg=False); s.cx0=-1; W0=s.T; D=s.dur; tt(s); n,r=heap(s,'worried'); q=W0('i11:not')-.08; r.do(-1,dur=.01,lean=9,yaw=-6,look=(-.4,.1)); r.touch(-1,'R',lambda t:r.bone('head',t,(-22,-14,18)),.01,'flat'); r.touch(q,'R',None,.25); r.do(q,dur=.2,look=(.1,.0),emo='shock',yaw=8,lean=4); n.do(-1,dur=.01,yaw=34,look=(.6,.1)); n.do(q+.1,dur=.25,emo='shock',mopen=0); n.nod(q+.6,2,8); s.sfx(q,'heartbeat',0); ap(s,0,-.95,1.7,.58,3.0); ap(s,.03,-.9,1.7,.60,3.5,dur=D)
