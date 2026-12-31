import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _step import *
from H import tend,tfeet,TX,TY
from G import ydoor,zsit
def ystep(s,k,foot='R',plate='dawn_low',yaw=26,ppm=1500,n=0,sn=0):
    y=feetcu(s,plate,x=1130,y=1110,ppm=ppm,blur=8,yaw=yaw,bndl=0.); sunny(s); mq(y); gline(s,y); q='f'+foot; y.do(-1,dur=.01,**{q+'u':24,q+'f':22,q+'p':-16}); y.do(max(0,k-.14),dur=.14,ease='grav',**{q+'u':0,q+'f':14,q+'p':0}); s.sfx(k,'thump',2+sn); s.prop(lambda c,t:dust(c,1150,1110,t-k,130,9,'fff6e2',n+1),'front'); s.shake(k,5,.15); s.cam(0,.5,.74,1.2); s.cam(k,.5,.75,1.32,dur=.1,ease='out'); return y
@shot('J01','j01-0.10')
def _(s):   # off the porch
    daw(s,'step'); D=s.dur; doorleaf(s,'dawn_step',lambda t:80); y=yd(s,(DX,7.6,.34),yaw=8,emo='worried',look=(0,-.8),order=5); z=zd(s,(DX+1.0,6.1,.06),yaw=-30,emo='worried',look=(-.5,.2),order=6); mq(z); z.do(-1,dur=.01,R=(-2,-12,28,'grip',0),L=(-2,-12,28,'grip',0)); z.hold(-1,'R',ICE()); z.hold(-1,'L',ICE()); y.do(.15,dur=.5,at=(DX,7.05,.34),fRf=10); y.do(.7,dur=.3,fRf=22,fRu=8,R=(16,-10,10,'open',0),L=(16,-10,10,'open',0)); cm(s,0,DX+.3,7,1.0,1.45); cm(s,.02,DX+.2,7,.95,1.75,dur=D)
@shot('J01b','j01:porchone+0.22')
def _(s): ystep(s,.35,'R','dawn_stepm',n=0)   # one
@shot('J01c','j01:two-0.16')
def _(s): ystep(s,.22,'L','dawn_stepm',yaw=14,n=1,sn=1)   # two
@shot('J01d','j01:three-0.16')
def _(s): ystep(s,.26,'R','dawn_end',yaw=30,n=2,sn=2)   # three, on the drive
@shot('J02','j02-0.10')
def _(s):   # one eye shut
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=0,emo='worried',look=(0,-.8),bnd=0,z0=1.2,z1=1.32,cy=.49); sunny(s); mq(y); D=s.dur; y.do(-1,dur=.01,sh=8,teeth=1,mopen=.14); y.mcap=.14; y.do(.35,dur=.12,lid=.9,emo='closed'); y.tremble(0,D+.2,.9); s.sfx(.2,'heartbeat',5); s.sfx(.9,'heartbeat',5)
@shot('J02b','j02:waiting#2-0.10')
def _(s):   # the lock does not come
    y=feetcu(s,'dawn_end',x=1130,y=1110,ppm=1500,blur=8,yaw=24,bndl=0.); sunny(s); mq(y); gline(s,y); D=s.dur; y.tremble(0,D+.1,.5); an=bpx(y,'anR',(0,-3,0)); s.prop(lambda c,t:(lambda b:(c.saveLayerAlpha(None,int(110*(1-smooth((t-.45)/.35)))),c.translate(b[0],b[1]+30),c.scale(b[2]*.0105,b[2]*.0105),clampd(c,.25+.1*math.sin(t*9),t,0,1.,1.1),c.restore()))(an(t)) if t<.8 else None,'front'); s.sfx(.05,'metalsqueeze',-8); s.sfx(.5,'whoosh_soft',-4); s.cam(0,.49,.72,1.2); s.cam(.02,.49,.74,1.35,dur=D)
@shot('J03','j03-0.10')
def _(s):   # the whole world with its hand out
    daw(s,'end'); D=s.dur; W0=s.T; k=W0('j03:charge')-.05; L=[(x,y,w,r_) for x,y,w,r_ in((330,360,250,-14),(760,220,210,8),(1500,240,230,-6),(1960,400,260,12),(420,820,240,9),(1900,860,250,-10))]; s.prop(lambda c,t:[(lambda u,g:bigbill(c,x,y+18*math.sin(t*2+i),w*g*(1-u),1,r_+90*u) if g*(1-u)>.02 else None)(smooth((t-k-.55-i*.07)/.3),back(clamp((t-.05-i*.09)/.22))) for i,(x,y,w,r_) in enumerate(L)],'mid'); y=yd(s,(DX+.35,4.9,.05),yaw=0,emo='closed',order=5); y.do(-1,dur=.01,sh=6); y.do(k+.7,dur=.2,sh=0,emo='curious',look=(-.4,.4)); mq(y,k+.7); [s.sfx(.05+i*.09,'pop',-6) for i in range(6)]; s.sfx(k+.55,'whoosh_soft',2); s.sfx(k+.6,'bills_flutter',-2); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.5,1.14,dur=D)
@shot('J04','j04-0.10')
def _(s):   # nothing
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=0,emo='shock',look=(0,-.1),bnd=0,z0=1.4,z1=1.46,cy=.47); sunny(s); mq(y); y.do(.42,dur=.12,lid=1); y.do(.56,dur=.12,lid=0,emo='gentle'); mq(y,.56)
@shot('J05','j05-0.10')
def _(s):   # sneakers on concrete
    s.plate('dawn_low',blur=6,fg=False); a=runfeet(s,'dawn_low',who='tum',per=.42,x=1130,y=1110,ppm=1350,yaw=40,blur=8,wet=0,bndl=0.) if 0 else None; y=feetcu(s,'dawn_low',x=1130,y=1110,ppm=1450,blur=8,yaw=36,bndl=0.); sunny(s); mq(y); gline(s,y); D=s.dur; ks=[.35+.42*i for i in range(5)]
    for i,q in enumerate(ks): f='f'+('R' if i%2==0 else 'L'); o='f'+('L' if i%2==0 else 'R'); y.do(q-.26,dur=.14,ease='out',**{f+'u':18,f+'f':14,f+'p':-14}); y.do(q-.10,dur=.10,ease='grav',**{f+'u':0,f+'f':12,f+'p':0}); y.do(q-.26,dur=.26,**{o+'f':-8}); s.sfx(q,'thump',1); s.prop(lambda c,t,q=q,i=i:dust(c,1080+90*(i%2),1112,t-q,100,7,'fff6e2',i),'front')
    s.cam(0,.5,.74,1.2); s.cam(.02,.5,.74,1.3,dur=D,ease='lin')
@shot('J05b','j05:free-0.14')
def _(s):   # free as the wind
    daw(s,'side'); D=s.dur; y=yd(s,(DX+.1,6.2,.05),yaw=-78,emo='happy',look=(-.5,.3),order=5); y.do(-1,dur=.01,L=(26,14,16,'open',0),R=(26,14,16,'open',0)); y.walk(-.2,D+.3,(DX+.1,4.6,.05),swing=.7); mq(y); y.do(-.1,dur=.01,L=(28,12,14,'open',0),R=(28,12,14,'open',0),wind=2,emo='happy'); y.do(.05,dur=.2,yaw=-48); mq(y); leaves(s,16,9,-420); speedl(s,.05,D,5.6,(.4,1.7),1.4,X0=-9,X1=-1) if 0 else None; s.sfx(0,'wind_soft',5); s.sfx(.05,'magic_shimmer',-6); s.sfx(.05,'footsteps_walk',0); s.cam(0,.56,.52,1.35); s.cam(.02,.50,.52,1.35,dur=D,ease='lin')
def duo(s,cam_='step',**k):
    daw(s,cam_); doorleaf(s,'dawn_'+cam_,lambda t:80); y=yd(s,(DX-.38,6.0,.05),yaw=38,order=5,emo='gentle',look=(.6,.1)); z=zd(s,(DX+.50,6.0,.05),yaw=-38,emo='worried',look=(-.6,.1),order=5); mq(z); z.do(-1,dur=.01,R=(-2,-10,30,'grip',0),L=(4,-14,24,'grip',0)); return y,z
@shot('J06','j06-0.10')
def _(s):   # down the steps
    daw(s,'step'); D=s.dur; doorleaf(s,'dawn_step',lambda t:80); z=zd(s,(DX+.50,6.0,.05),yaw=-38,emo='worried',look=(-.6,.3),order=6); mq(z); z.do(-1,dur=.01,R=(-2,-10,30,'grip',0),L=(4,-14,24,'grip',0)); z.hold(-1,'R',ICE()); z.hold(-1,'L',ICE()); y=yd(s,(DX-.25,7.4,.34),yaw=14,emo='gentle',look=(.4,-.3),order=5); y.do(.1,dur=.3,at=(DX-.28,6.95,.34),fRf=12,fRu=5); y.do(.4,dur=.2,ease='grav',at=(DX-.32,6.65,.2),fRf=0,fRu=0,fLf=12,fLu=5); y.do(.75,dur=.22,ease='grav',at=(DX-.38,6.1,.05),fLf=0,fLu=0); y.do(1.0,dur=.25,yaw=38); s.sfx(.55,'thump',0); s.sfx(.95,'thump',0); cm(s,0,DX,6.6,1.0,1.55); cm(s,.02,DX,6.3,.95,1.75,dur=D)
@shot('J06b','j06:one-0.12')
def _(s):   # one of the coffees
    y,z=duo(s); D=s.dur; W0=s.T; k=W0('j06:out')-.05; z.do(.05,dur=.3,R=(4,-2,44,'grip',0)); z.hold(-1,'L',ICE()); z.hold(-1,'R',ICE(),None,k) if 0 else None; at=lambda t:z.bone('wrR',t,(0,0,4)); y.touch(k-.35,'L',lambda t:z.bone('wrR',t,(-3,-1,5)),.3,'grip'); s.prop(lambda c,t:(lambda b:(c.save(),c.translate(b[0],b[1]+b[2]*.06),c.scale(b[2]*.0112,b[2]*.0112),icec(c,1.35),c.restore()))(bpx(z,'wrR',(-2,2,8))(t) if t<k+.05 else bpx(y,'wrL',(1,2,8))(t)),'front'); y.touch(k+.08,'L',None,.3); y.do(k+.08,dur=.3,L=(4,-20,22,'grip',0),emo='gentle'); z.do(k+.3,dur=.2,R=(2,-24,18,'relax',0),emo='gentle',look=(-.5,.3)); mq(z,k+.3); mq(y,k+.08); s.sfx(k,'pop',0); s.sfx(k+.1,'coin_ding',-14); cm(s,0,DX+.05,6,1.05,2.3); cm(s,.02,DX+.05,6,1.05,2.6,dur=D)
@shot('J07','j07-0.10')
def _(s):   # back to Tessa
    daw(s,'out'); D=s.dur; a=tend(s,yaw=0,emo='worried'); y=s.actor('tum',px=(1720,1950),ppm=1150,yaw=178,emo='gentle',gl=1,speaker='NOBODY',order=9); y.do(.2,dur=.4,hyaw=-14); s.sfx(0,'wind_soft',2); cm(s,0,TX-.5,TY,1.0,1.35); cm(s,.02,TX-.45,TY,1.0,1.6,dur=D)
@shot('J08','j08-0.10')
def _(s):   # don't waste your steps
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=-16,emo='smug' if 0 else 'gentle',look=(-.5,.1),bnd=0,z0=1.15,z1=1.26,cy=.50); sunny(s); y.do(-1,dur=.01,hpitch=-4,browh=2); y.mcap=.95; y.do(.9,dur=.3,hroll=-6)
@shot('J09','j09-0.10')
def _(s):   # a slow sip
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=-8,emo='dry',look=(-.6,.1),bnd=0,y=1900,ppm=950,z0=1.15,z1=1.28,cy=.54); sunny(s); mq(y); D=s.dur; k=.75; 
    def f(c,t):
        m=bpx(y,'head',(-5,-11,16))(t); S=m[2]*.0125; u=smooth((t-.15)/.5); bx,by=m[0]-4.6*S-60*(1-u),m[1]+30*S+190*(1-u); c.save(); c.translate(bx,by); icec(c,S,1-.18*clamp((t-k)/1.2)); c.restore(); bighand(c,s.getlight(t),bx-S*1.2,by-4.8*S,S*.80,-78,'grip','R',who='tum')
    s.prop(f,'mid'); y.do(k,dur=.2,emo='smug',lid=.4,hpitch=4); mq(y,k); s.sfx(k,'slurp',5)
@shot('J10','j10-0.10')
def _(s):   # walk home
    y=scu(s,'tum','dawn_stepm',x=1080,yaw=-6,emo='smug',look=(-.3,.1),bnd=0,z0=1.35,z1=1.48,cy=.47); sunny(s); y.mcap=.9; y.do(-1,dur=.01,hpitch=-3)
@shot('J10b','j10:hit-0.02')
def _(s):   # her counter drops by one
    daw(s,'end'); D=s.dur; a=tend(s,x=-4.35,y=3.6,yaw=0,emo='shock'); k=.42; a.do(k-.2,dur=.2,fRf=12,fRu=5); a.do(k,dur=.08,ease='grav',fRu=0); beep(s,a,k+.05,4,low=1,R=2.2); a.do(k+.12,dur=.12,emo='worried',look=(0,-.9)); mq(a,k+.12); s.shake(k+.05,8,.2); cm(s,0,-4.3,3.6,.88,1.1); cm(s,.02,-4.32,3.6,.86,1.3,dur=D); s.sfx(k,'thump',0); s.sfx(D-.5,'dong_low',2)
