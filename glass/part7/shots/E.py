import sys; sys.path.insert(0,'/root/cartoon/films/glass7/shots')
from _pp import *
def memo(s): s.grade(sat=.72); tint(s,'2a4fc0',.20); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1250,[skc('f4f0ff',0),skc('f4f0ff',0),skc('f4f0ff',.75)],[0,.55,1]))),'screen')
@shot('E01','e01-0.14')
def _(s):   # back on that sidewalk
    s.plate('corner_wide'); s.cx0=3; W0=s.T; D=s.dur; memo(s); wallcrack(s,3.95,3.55,1.45,lambda t:1,5,46); y,k=pinned(s,h=.24,face='scared',at=(3.95,3.22)); L=crew(s,((2.45,2.6,44),None,None,(1.75,2.9,50)),'smug'); s.fade(0,.5,.95,0,col='ffffff'); s.sfx(0,'timewarp',2); [s.sfx(.4+.8*i,'heartbeat',2) for i in range(int(D/.8))]; s.sfx(W0('e01:sidewalk'),'car_pass',-10); ap(s,0,1.2,2.9,1.5,1.05); ap(s,.03,3.3,3,1.35,1.85,dur=D-.5,ease='smooth')
@shot('E02','e02-0.10')
def _(s):   # toes
    s.plate('corner_wall'); s.cx0=4.7; W0=s.T; D=s.dur; memo(s); y,k=pinned(s,h=.30,face='scared'); y.do(-1,dur=.01,look=(-.3,-.9)); shad(s,lambda t:(4.72,3.2,.3),.36,.35); y.wob(.0,D,'fRf',13,1.1); y.wob(.0,D,'fLf',13,1.1,2.2); y.wob(0,D,'fRp',10,1.1); s.sfx(.2,'sigh_cloth',-4); [s.sfx(.2+.8*i,'heartbeat',0) for i in range(3)]; ap(s,0,4.65,3,1.15,2.1); ap(s,.03,4.70,3.1,.42,3.4,dur=1.2)
@shot('E02b','e02:backpack-0.16')
def _(s):   # the gutter
    s.plate('corner_gut'); s.cx0=3.4; W0=s.T; D=s.dur; memo(s); k=W0('e02:kicked')-.02; g=W0('e02:gutter')-.05; y,kk=pinned(s,h=.24,face='sad',at=(5.05,3.2)); y.do(-1,dur=.01,look=(-.7,-.5)); a=crew(s,(None,None,None,(1.55,1.25,60)),'smug')[3]; a.do(k-.35,dur=.25,fLf=-20,fLu=12); a.do(k-.06,dur=.12,ease='in',fLf=34,fLu=18,lean=-6); a.do(k+.4,dur=.3,fLf=0,fLu=0,lean=0); X0,X1=2.15,2.95
    def bg(c,t):
        u=clamp((t-k)/max(.2,g-k)); X=lerp(X0,X1,u); Y=lerp(1.15,-.25,u); Z=.9*u*(1-u)*1.4-.12*u; x,yy,p=pk(s,X,Y,Z); c.save(); c.translate(x,yy-20*p/100); c.rotate(300*u); c.translate(0,20*p/100); c.scale(p/100,p/100); groundbag(c,1.05); c.restore()
    s.prop(bg,'mid'); s.prop(lambda c,t:([chips(c,*pk(s,X1,-.3,-.05)[:2],t-g,2.4,22,('b9d4ff','ffffff','a86a3a'))],dust(c,*pk(s,X1,-.3,-.05)[:2],t-g,170,14,'cfe0ff')) if t>g else None,'top'); s.sfx(k,'thump',3); s.sfx(k,'whoosh_soft',2); s.sfx(g,'splash',2); s.shake(g,6,.25); ap(s,0,2.6,1.3,.75,1.5); ap(s,k,2.8,.3,.30,1.45,dur=.5)
def plea(s,name,cast=None,**k):
    W0=s.T; a=cu(s,k.pop('plate'),name,x=1150,y=1600,ppm=880,blur=8,z0=k.pop('z0',1.10),z1=k.pop('z1',1.22),cy=.44,yaw=-20,emo='cry',look=(-.5,.5),**k); mq(a); a.do(-1,dur=.01,R=(-9,-6,26,'flat',0),L=(-9,-7,26,'flat',0)); a.sob(0,s.dur+1,1.); a.tremble(0,s.dur+1,.8); return a
@shot('E03','e03-0.12')
def _(s):   # word for word
    y=plea(s,'tum',plate='corner_wall',gl=1,smear=1); memo(s); s.sfx(.1,'sad_hit',-6); s.sfx(.6,'heartbeat',0)
@shot('E03b','e03:exact-0.12')
def _(s):   # the same frame, another face
    k=plea(s,'kira',plate='court_cu',z0=1.16,z1=1.34,gl=1,gly=34,smear=0); s.fade(0,.18,.8,0,col='ffffff'); s.sfx(0,'flash',0); s.sfx(.5,'heartbeat',2)
@shot('E04','e04-0.12')
def _(s):   # this time
    s.plate('court_low',fg=False); s.cx0=2; W0=s.T; D=s.dur; q=W0("e04:you're")-.1; k=ksit(s,(3.05,1.5,0),emo='cry',look=(-.6,.6)); k.tremble(0,D+1,1.); k.do(-1,dur=.01,R=(-6,-10,24,'open',0),L=(4,10,28,'open',0)); y=tq(s,(1.75,.75,0),yaw=46,hyaw=-12,emo='dry',look=(.6,-.5),order=6); y.do(q+.6,dur=.5,emo='worried',look=(.6,-.6)); mq(y,q+.62); y.do(D-.8,dur=.4,look=(.2,-.8),hpitch=8); s.sfx(.05,'wind_soft',2); s.sfx(q,'dong_low',-2); leaves(s,6,3,.6); ap(s,0,2.9,1.4,.65,2.7); ap(s,q-.5,2.25,1.1,.95,1.75,dur=1.2,ease='smooth')
TY,KS=(.35,1.25,0),(1.62,1.5,0)
def duo(s,kemo='scared',klook=(-.6,.4),yemo='gentle',**k):
    s.plate('court_mid',fg=False); s.cx0=1; kk=ksit(s,KS,emo=kemo,look=klook,**k); mq(kk); y=tq(s,TY,yaw=48,hyaw=-14,emo=yemo,look=(.6,-.4),order=6); return y,kk
def reach_(y,k,t): y.touch(t,'R',lambda u:k.bone('head',u,(-34,-6,10)),.6 if t>=0 else .01,'open')
@shot('E05','e05-0.12')
def _(s):   # the arm
    W0=s.T; D=s.dur; q=W0('e05:reach')-.05; y,k=duo(s,yemo='dry'); y.do(q,dur=.7,ease='smooth',lean=16,crouch=.12); reach_(y,k,q); k.do(q+.4,dur=.3,look=(-.7,.3),emo='scared'); mq(k,q+.42); k.tremble(0,D+1,1.); s.sfx(q,'sigh_cloth',2); s.sfx(q+.3,'heartbeat',2); ap(s,0,.95,1.4,.95,2.0); ap(s,.03,1.05,1.4,.92,2.45,dur=D)
@shot('E06','e06-0.10')
def _(s):   # flinch
    W0=s.T; D=s.dur; q=W0('e06:flinches')-.08; z=W0('e06:squeezing')-.1; h=W0('e06:throwing')-.1; y,k=duo(s,yemo='dry'); y.do(-1,dur=.01,lean=16,crouch=.12); reach_(y,k,-1); k.do(q,dur=.10,ease='out',lean=-26,hyaw=40,hroll=12); k.do(z,dur=.12,emo='closed',look=(0,0)); k.do(z,dur=.1,browa=12,smile=-.8); mq(k,z+.02,1); k.do(h,dur=.18,ease='back',R=(2,20,24,'open',0),L=(4,18,26,'open',0),crouch=.05); k.touch(h,'R',lambda t:k.bone('head',t,(-10,4,30)),.18,'open'); k.touch(h+.06,'L',lambda t:k.bone('head',t,(9,-1,32)),.18,'open'); k.tremble(q,D+1,1.5); y.do(q+.15,dur=.2,emo='worried',lean=10); mq(y,q+.17); y.touch(q+.15,'R',lambda t:k.bone('head',t,(-46,-10,10)),.3,'open'); y.do(h+1.4,dur=.4,emo='sad'); mq(y,h+1.42); s.sfx(q,'whoosh_fast',0); s.sfx(q+.02,'crowd_gasp',-8); s.sfx(h,'sigh_cloth',2); s.sfx(h+.8,'heartbeat',2); s.sfx(h+1.6,'heartbeat',0); s.shake(q,5,.2); ap(s,0,1.05,1.4,.92,2.45); ap(s,z,1.65,1.5,.80,3.2,dur=.5); ap(s,h+1.3,1.0,1.4,.98,2.2,dur=.9)
@shot('E07','e07-0.20')
def _(s):   # hey
    W0=s.T; D=s.dur; y=cu(s,'court_cu','tum',x=1080,y=1600,ppm=880,blur=3,z0=1.05,z1=1.16,cy=.43,yaw=24,emo='gentle',gl=1,look=(.5,-.35)); y.do(.2,dur=.5,hroll=6,hpitch=5); s.sfx(.05,'breath',-6); leaves(s,3,3,.3) if 0 else None
@shot('E09','e09-0.20')
def _(s):   # open your eyes
    W0=s.T; D=s.dur; y,k=duo(s,yemo='gentle'); y.do(-1,dur=.01,lean=12,crouch=.34); y.do(-1,dur=.01,hroll=5); y.touch(-1,'R',lambda t:k.bone('head',t,(-44,-16,14)),.01,'open'); k.do(-1,dur=.01,emo='closed',lean=-22,hyaw=30,hroll=8,browa=12,smile=-.8); mq(k,-.9,1); k.touch(-1,'R',lambda t:k.bone('head',t,(-10,4,30)),.01,'open'); k.touch(-1,'L',lambda t:k.bone('head',t,(9,-1,32)),.01,'open'); k.tremble(0,D+1,1.2); ap(s,0,.95,1.4,.95,2.5); ap(s,.03,.85,1.4,1.0,2.8,dur=D)
@shot('E10','e10-0.10')
def _(s):   # a peek
    W0=s.T; D=s.dur; q=W0('e10:peeks')-.05; u=W0('e10:up—')-.05 if 0 else W0('e10:peeks')+.9; k=cu(s,'court_cu','kira',x=1100,y=1560,ppm=860,blur=2,z0=1.16,z1=1.28,cy=.42,yaw=-14,emo='closed',gl=1,gly=34,smear=0); k.do(-1,dur=.01,browa=12,smile=-.8); mq(k,-.9,1); k.touch(-1,'R',lambda t:k.bone('head',t,(-11,2,30)),.01,'open'); k.touch(-1,'L',lambda t:k.bone('head',t,(11,-1,31)),.01,'open'); k.tremble(0,q+.8,1.); k.do(q,dur=.35,lid=.35); k.do(q,dur=.01,look=(-.3,.3)); k.touch(q+.1,'R',lambda t:k.bone('head',t,(-24,-9,30)),.5,'open'); k.touch(q+.5,'L',lambda t:k.bone('head',t,(20,-22,30)),.5,'open'); k.do(q+.6,dur=.4,emo='worried',look=(-.4,.35)); mq(k,q+.62,0); s.sfx(q,'sigh_cloth',-2); s.sfx(q+.6,'breath',-4)
@shot('E10b','e10:open-0.30')
def _(s):   # an open palm
    s.plate('court_low',blur=7,fg=False); s.cx0=2; W0=s.T; D=s.dur
    y=s.actor('tum',px=(1330,1420),ppm=640,yaw=-6,emo='gentle',look=(.0,-.5),gl=1,order=1,lean=8,hpitch=6)
    def f(c,t): u=back(clamp((t+.1)/.45),1.); bighand(c,CL,lerp(1050,760,u),lerp(1400,800,u)+6*math.sin(t*1.6),25,-128,'open',side='L',sleeve='a9b0c4')
    s.prop(f,'screen'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((960,380),900,[skc('fff0c0',.30*smooth(t/.6)),skc('fff0c0',0)]))),'screen'); s.sfx(.05,'magic_shimmer',-8); s.sfx(.1,'sigh_cloth',-2); s.cam(0,.5,.5,1.04); s.cam(.02,.5,.5,1.14,dur=D)
@shot('E11','e11-0.18')
def _(s):   # do you understand
    W0=s.T; D=s.dur; q=W0('e11:how')-.1; y,k=duo(s,yemo='gentle',kemo='worried'); y.do(-1,dur=.01,lean=12,crouch=.40); y.touch(-1,'R',lambda t:k.bone('chest',t,(-26,2,30)),.01,'open'); k.do(-1,dur=.01,R=(-10,-16,22,'relax',0),L=(-8,-20,22,'relax',0),lean=-4); k.do(q,dur=.4,emo='sad',look=(-.3,-.6)); mq(k,q+.02); k.tremble(0,q,.6); s.sfx(D-.5,'heartbeat',-4); ap(s,0,.95,1.4,.95,2.5); ap(s,.03,.8,1.4,1.0,3.0,dur=D)
