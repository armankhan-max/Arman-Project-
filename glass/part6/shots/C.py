import sys; sys.path.insert(0,'/root/cartoon/films/glass6/shots')
from _pp import *
@shot('C01','c01-0.10')
def _(s):   # her own team
    s.plate('court_mid',fg=False); s.cx0=-1; W0=s.T; D=s.dur; tt(s); q=W0('c01:put')-.1; L=[s.actor(n,(x,.75+.15*(i%2),0),yaw=yw,emo='yell',look=(.5,0),speaker='MATES',order=4+i%2) for i,(n,x,yw) in enumerate((('j1',-1.95,34),('j2',-1.05,28),('j3',-.15,24),('j4',.75,20)))]
    L[0].do(.05,dur=.2,pose='up'); L[1].do(.1,dur=.2,pose='hips'); L[2].do(.05,dur=.2,pose='cheer'); L[3].do(.1,dur=.2,R=(24,0,20,'point',0)); [(a.jump(.15+.4*i,.05,.3),a.wob(0,D,'sway',2,1.8,i)) for i,a in enumerate(L)]; L[1].do(q,dur=.2,L=(20,0,28,'point',0)); s.sfx(0,'crowd_cheer',-10); ap(s,0,-.6,.9,1.15,1.75); ap(s,.03,-.6,.9,1.2,1.95,dur=D)
def quad(s,emo,yaw=-30):
    return [s.actor(n,(x,1.55+.18*(i%2),0),yaw=yaw,emo=emo,look=(-.6,0),speaker='MATES',order=1) for i,(n,x) in enumerate((('j1',4.35),('j2',5.0),('j3',5.65),('j4',6.3)))]
@shot('C02','c02-0.10')
def _(s):   # around to the front
    s.plate('court_r',fg=False); s.cx0=3.4; W0=s.T; D=s.dur; g=W0('c03:see')-.15; k=kq6(s,fl=1.,emo='tired'); k.do(-1,dur=.01,mopen=0,lean=8); sweatp(s,k,0,D,2); k.wob(0,D,'sway',2,2.2); y=tq6(s); L=[s.actor(n,(x,1.5+.18*(i%2),0),yaw=50,hyaw=-14,emo='grin',look=(.6,0),speaker='MATES',order=1) for i,(n,x) in enumerate((('j1',-.6),('j2',.1),('j3',.8),('j4',1.5)))]
    for i,a in enumerate(L): a.do(-1,dur=.01,mopen=0,teeth=0); a.walk(.1+.05*i,g-.15+.05*i,(4.25+.62*i,1.62+.18*(i%2),0)); a.do(g-.05,dur=.25,yaw=-44,hyaw=10,look=(-.6,-.05)); a.do(g+.15+.06*i,dur=.12,emo='shock'); a.do(g+.15+.06*i,dur=.05,mopen=0,teeth=0)
    s.sfx(.1,'footsteps_walk',0); s.sfx(1.2,'footsteps_walk',0); s.sfx(g+.15,'record_scratch',-6); s.sfx(g+.3,'crowd_gasp',-6); ap(s,0,2.2,.8,1.15,1.5); ap(s,.1,3.5,.8,1.15,1.55,dur=g); ap(s,g+.1,4.6,1.2,1.3,2.0,dur=.4)
@shot('C04','c04-0.12')
def _(s):   # crimson
    s.plate('court_cu',blur=2); W0=s.T; D=s.dur; w=W0('c05:sweat')-.1; k=s.actor('kira',px=(1080,1690),ppm=930,yaw=6,emo='determined',look=(.2,0),smear=0,gl=1,gly=34,flush=.25,sweat=1); k.do(.05,dur=.5,flush=1.25); k.do(w,dur=.3,emo='tired',look=(0,.1)); k.do(w,dur=.05,mopen=0); k.wob(0,D,'sway',2.,2.4); k.wob(0,D,'lean',4,2.4,1.); k.blinks[:]=[1.7]
    def streams(c,t):
        for i,(x,l,sp) in enumerate(((-21,0,.9),(-17,.35,1.1),(21,.15,1.0),(17,.5,1.2),(-23,.65,1.),(23,.75,.9))):
            u=((t-w)*sp+l)
            if t<w or u<0: continue
            u%=1; b=bpx(k,'head',(x,14-34*u,12))(t); r=15*(1-.25*u); q_=spline([(b[0],b[1]-r*2.0),(b[0]+r,b[1]),(b[0],b[1]+r),(b[0]-r,b[1])],True,.17); c.drawPath(q_,stroke(INK,5)); c.drawPath(q_,fill('8fd3ff')); c.drawCircle(b[0]-r*.3,b[1]+r*.1,r*.28,fill('ffffff'))
    s.prop(streams,'mid')
    def steam(c,t):
        for g in(-1,1):
            for i in range(4): u=(t*1.1+i/4)%1; b=bpx(k,'head',(g*27,6,0))(t); c.drawCircle(b[0]+g*(30+150*u),b[1]-70*u,16+34*u,fill('ffffff',.75*(1-u)*clamp(t/.4)))
    s.prop(steam,'back'); s.sfx(.05,'steamhiss',-4); s.sfx(.05,'dong_low',0); [s.sfx(w+.3*i,('drip1','drip2','drip3')[i%3],-4) for i in range(6)]; s.cam(0,.565,.42,1.5); s.cam(.02,.565,.42,1.25,dur=w); s.cam(w,.565,.40,1.7,dur=1.4)
@shot('C06','c06-0.12')
def _(s):   # and you
    s.plate('court_r',fg=False); s.cx0=3; W0=s.T; D=s.dur; q=W0("c06:haven't")-.35; k=kq6(s,(2.35,.25,0),fl=1.2,emo='tired'); k.do(-1,dur=.01,lean=26,crouch=.10,pose='tummy',mopen=.3,look=(.2,.4)); k.wob(-1,D+1,'lean',6,1.7); k.wob(-1,D+1,'sway',3,1.7); [k.do(.1+.6*i,dur=.28,mopen=.45) or k.do(.4+.6*i,dur=.25,mopen=.12) for i in range(5)] if 0 else k.do(-1,dur=.01,mopen=0); sweatp(s,k,0,D,7); bag6(s); y=tq6(s); y.do(q,dur=.3,yaw=-14,hyaw=0,look=(0,0),emo='bored'); y.touch(q+.3,'L',lambda t:y.bone('head',t,(21,0,16)),.25,'pinch'); y.touch(q+.8,'L',None,.3); s.prop(lambda c,t:[(lambda u:c.drawCircle(bpx(k,'head',(4,-10,22))(t)[0]+80*u,bpx(k,'head',(4,-10,22))(t)[1]+30*u,10+24*u,fill('ffffff',.7*(1-u))))((t*1.7+i/3)%1) for i in range(3)],'mid'); s.prop(lambda c,t:PR.sparkle(c,*(lambda b:(b[0]+90,b[1]-60))(bpx(y,'head',(0,10,10))(t)),100*math.sin(math.pi*clamp((t-q-.55)/.6)),1,'ffffff'),'mid'); [s.sfx(.05+.62*i,'breath',4) for i in range(4)]; s.sfx(q+.55,'coin_ding',-6); ap(s,0,2.5,.3,1.1,2.4); ap(s,q-.1,3.15,.3,1.2,2.5,dur=.5)
