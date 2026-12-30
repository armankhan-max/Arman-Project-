import sys; sys.path.insert(0,'/root/cartoon/films/glass2/shots')
from _pp import *
@shot('F01','f01-0.16')
def _(s):   # a full minute; the camera does not move
    s.plate('rest_front',fg=False); s.hand=.25; W0=s.T; D=s.dur; fl=W0('f01:floor')-.6; sm=W0('f02:small')-.25; mk=W0('f02:make'); be=W0('f02:belong')
    y=s.actor('tum',(0,-1.20,0),yaw=0,emo='sad',gl=1,wet=1,look=(0,-.7)); y.do(-1,dur=.01,glr=3,gly=-5,slump=1.,hpitch=12,crouch=.03); y.wob(0,sm,'sh',1.4,.38); y.do(fl,dur=.6,hpitch=17,look=(0,-.95)); y.do(sm+.1,emo='hurt',dur=.4); y.do(sm+.3,dur=.6,pose='clasp',sh=6)
    k=lambda t:1-.66*(.55*smooth((t-sm)/.7)+.45*smooth((t-mk-.15)/1.1)); s.prop(lambda c,t:setattr(y,'scale',k(t)*(1+.03*math.sin((t-sm)*24)*math.exp(-3*max(0,t-sm))*(t>sm))),'back')
    G=lambda x,p:pk(s,0,-1.18)[1]; s.prop(lambda c,t:(c.translate(*pk(s,0,-1.16)[:2]),c.scale(pk(s,0,-1.2)[2]/100*1.7,pk(s,0,-1.2)[2]/100*.42),puddle(c,.25+.75*smooth(t/6.5),4,42)),'back')
    drips(s,[bpx(y,'head',(-16,-18,8)),bpx(y,'head',(0,-25,8)),bpx(y,'head',(16,-18,8)),bpx(y,'wrR',(0,-9,2)),bpx(y,'wrL',(0,-9,2)),bpx(y,'pel',(-9,0,12)),bpx(y,'pel',(9,0,12))],0,D,.62,r=.013,floor=G)
    def lt(c,t):   # the minute passes: window light crawls over the doors, a tube flickers
        x=lerp(PW*.80,PW*.14,t/D); c.drawPath(poly([(x-130,250),(x+130,220),(x+20,980),(x-240,1010)]),sk.Paint(Color=sk.Color(255,236,190,58),BlendMode=sk.BlendMode.kScreen,AntiAlias=True)); a=.16 if (t%2.3)<.07 or 1.30<(t%3.1)<1.36 else 0; c.drawRect(sk.Rect.MakeWH(PW,PH),fill('1c1050',a))
    s.prop(lt,'back2' if False else 'back'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,560),1120,[sk.Color(30,20,110,0),sk.Color(30,20,110,20),sk.Color(30,20,110,int(110+60*smooth((t-sm)/1.5)))],[0,.4,1]))),'screen'); s.grade(sat=.80)
    [s.sfx(.25+.58*i,f'drip{1+(i*2)%3}',2) for i in range(int((D-.3)/.58))]; s.sfx(sm,'drain',-6); s.sfx(mk+.15,'drain',-9); s.sfx(1.2,'sigh_cloth',-10); ap(s,0,0,-1.2,1.02,1.30)
@shot('F02','f03-0.20')
def _(s):   # the tap
    s.plate('rest_tap'); W0=s.T; D=s.dur; r=W0('f03:reach')-.05; sh=W0('f03:shut'); tw=W0('f04:twist')-.05; cl=W0('f04:clean')-.02; pa=W0('f04:palm')-.35; HX,HY,HZ=.13,1.875,.988
    on=lambda t:1-.55*smooth((t-sh)/.35)-.45*smooth((t-tw)/.4)+(.0 if t<cl else 0)
    A=lambda t:45*smooth((t-sh)/.35)+100*smooth((t-tw)/.45)+75*smooth((t-tw-.5)/max(.2,cl-tw-.55))+7*math.sin(t*40)*(tw+.3<t<cl)
    up=lambda t:back(clamp((t-cl)/.34),1.6)
    stream(s,on); s.prop(lambda c,t:None,'mid')
    def f(c,t):
        L=s.getlight(t); X,Y,p=pk(s,HX,HY,HZ); u=up(t) if t>cl else 0; e=back(clamp((t-r)/.45),1.1); trm=3.5*math.sin(t*46)*(tw+.25<t<cl)
        hx=lerp(X,PW*.50,u); hy=lerp(Y,PH*.40,u)+5*math.sin(t*2.2)*u
        if t>cl-.02:   # water spits from the naked stem
            for i in range(9):
                v=((t-cl)*2.6+i/9)%1; an=-1.57+(-.5+.125*i); q=math.exp(-2.4*(t-cl)); xx=X+math.cos(an)*p*.55*v*q; yy=Y+p*.03-math.sin(-an)*p*.62*v*q+p*.60*v*v*q; drop_(c,xx,yy,p*.014*(1-v)*q+1.) if q>.12 else None
        c.save(); c.translate(hx,hy); c.rotate(-16*u*(1 if t<pa else 1)); c.scale(1+.55*u,1+.55*u); c.translate(-X,-Y)
        handle3(c,s,HX,HY,HZ,A(min(t,cl)),1.,.55*smooth((t-tw-.1)/.6)*(1-smooth((t-cl)/.5)),0); c.restore()
        hs=p*.0066*(1+.35*u); ox=lerp(PW*.74,hx+p*(.062+.03*u)+trm,e); oy=lerp(PH*1.2,hy+p*(.052+.06*u),e); wr=-24*smooth((t-sh)/.35)-16*smooth((t-tw)/.5)
        bighand(c,L,ox,oy,hs,lerp(-128,-134,e)+wr*.30,shapemix('open','grip',clamp((t-r-.3)/.18)) if t<pa else shapemix('grip','open',smooth((t-pa)/.25)),'R',ol=.85)
        if t>pa: c.save(); c.translate(hx,hy); c.rotate(-16); c.scale(1.55,1.55); c.translate(-X,-Y); handle3(c,s,HX,HY,HZ,A(cl)+20*math.sin(t*3),1.,0); c.restore()
    s.prop(f,'front')
    def bits(c,t):
        x,yy,p=pk(s,HX,HY,HZ); PR.burst(c,x,yy,t-cl,r=p*.26,n=13,col='ffffff'); PR.burst(c,x,yy,t-cl-.03,r=p*.18,n=10,col='ffd95a'); chips(c,x,yy,t-cl,1.4,12,('e0a53a','fff0b8','b9791f'),5)
    s.prop(bits,'front'); s.sfx(0,'faucet',-10); s.sfx(sh,'metalsqueeze',-10); s.sfx(tw,'metalcreak',4); s.sfx(tw+.75,'metalcreak',2); s.sfx(cl,'metalsnap',10); s.sfx(cl,'splash',-4); s.sfx(cl+.02,'thump',2); s.shake(tw+.1,4,cl-tw); s.shake(cl,24,.5); ap(s,0,.03,1.75,1.0,1.10); ap(s,r,.07,1.8,.98,1.40,dur=1.); ap(s,tw,.10,1.84,.98,1.95,dur=cl-tw); ap(s,cl,.05,1.8,1.06,1.18,dur=.22,ease='out')
@shot('F03','f05-0.24')
def _(s):   # great.
    y=rcu(s,'tum',yaw=4,emo='dry',gl=1,wet=.9,look=(.5,-.1),z0=1.14,z1=1.22); W0=s.T; g=W0('f05:Great')
    def hp(c,a=None,h=None,ang=0):
        c.rotate(-ang*0); c.scale(1.2,1.2)
        for i in(0,1): q=limb([(-9,0),(9,0)] if i else [(0,-9),(0,9)],[2.2,2.2]); c.drawPath(q,stroke(INK,2.8)); c.drawPath(q,fill(BR))
        for x,y_ in((-9,0),(9,0),(0,-9),(0,9)): c.drawCircle(x,y_,2.7,stroke(INK,2.4)); c.drawCircle(x,y_,2.7,fill(BR)); c.drawCircle(x-.8,y_-.8,.8,fill('fff6d0'))
        c.drawCircle(0,0,3.6,stroke(INK,2.2)); c.drawCircle(0,0,3.6,fill('f0c25a')); c.drawCircle(0,0,1.7,fill('5aa7e8'))
    y.do(-1,dur=.01,R=(9,4,30,'grip',0),poleR=(1,-.5,0),glr=3,gly=-4); y.hold(-1,'R',hp); y.do(g-.12,look='cam',dur=.14,emo='bored'); y.do(g+.3,dur=.2,hroll=5); drips(s,[bpx(y,'head',(-14,-20,12)),bpx(y,'head',(12,-20,12))],0,s.dur,.4,r=.008); s.sfx(.05,'drip1',0); s.sfx(g+.42,'drip3',2)
@shot('F04','f06-0.18')
def _(s):   # two fingers of plumbing
    s.plate('rest_tap'); W0=s.T; D=s.dur; p0=W0('f06:press')-.05; on_=W0('f06:stem')-.08; se=W0('f06:seal')-.05; tw=W0('f06:two')-.1; fi=W0('f06:fingers'); HX,HY,HZ=.13,1.875,.988; K=[se+.02,se+.52,tw,fi]
    def f(c,t):
        L=s.getlight(t); X,Y,p=pk(s,HX,HY,HZ); d=smooth((t-p0)/max(.2,on_-p0-.12)); dr=clamp((t-on_+.12)/.12)**2; hz=p*(.22*(1-d)+.05*(1-dr)*(d>.0)); hx=X+p*.10*(1-d); sq=max(0,1-min(abs(t-k-.06) for k in K)/.12)*(t>se-.05)
        c.save(); c.translate(hx-X,-hz); handle3(c,s,HX,HY,HZ,10+18*(1-d),1.,.85*sq+.35*smooth((t-se)/.4)*(1-smooth((t-fi-.2)/.7)),-8*(1-d)); c.restore()
        ys=Y+p*.055   # the threads
        b=smooth((t-se+.28)/.26); hs=p*.0066; ex=smooth((t-fi-.55)/.4); 
        x1,y1=lerp(hx+p*.060,X+p*(.062+.020*(1-sq)),b)+p*.5*ex,lerp(Y-hz+p*.052,ys+p*.010,b)+p*.35*ex; bighand(c,L,x1,y1,hs,lerp(-134,-172,b),shapemix('grip','pinch',b),'R',ol=.85)
        if sq>.05: x,yy=X,ys; [c.drawPath(poly([(x+math.cos(a)*p*.05,yy+math.sin(a)*p*.05),(x+math.cos(a+(.2*math.sin(i*7+t*50)))*p*(.09+.05*sq),yy+math.sin(a+(.2*math.sin(i*7+t*50)))*p*(.09+.05*sq))],False),stroke('fff0b0',p*.004,sq)) for i,a in enumerate(np.arange(0,6.2,.52))]
        u=(t-fi-.45)/.5
        if 0<u<1: PR.sparkle(c,X-p*.03,Y-p*.02,p*.10*math.sin(math.pi*u),1,'ffffff')
    s.prop(f,'front'); drips(s,[lambda t:pk(s,0,1.672,1.055)],0,D,.75,r=.012); s.sfx(on_,'clink',6); s.sfx(on_,'thump',-4); [s.sfx(k_,'metalsqueeze',5-2*i) for i,k_ in enumerate(K)]; [s.shake(k_,8,.16) for k_ in K]; s.sfx(fi+.45,'coin_ding',-5); ap(s,0,.07,1.8,1.05,1.30); ap(s,p0,.11,1.85,.98,2.05,dur=1.5); ap(s,se,.12,1.86,.97,2.35,dur=1.6); ap(s,fi+.4,.08,1.8,1.0,1.7,dur=.5)
@shot('F05','f06:and-0.10')
def _(s):   # out
    s.plate('oak_rdo'); W0=s.T; D=s.dur; k=.02
    ang=lambda t:74*smooth((t-k+.25)/.40)*(1-smooth((t-k-.95)/.5)); swing(s,'oak_rdc',(4.45,1.915),(5.35,1.915),2.09,ang)
    y=s.actor('tum',(4.95,2.55,0),yaw=0,emo='tired',gl=1,wet=.85,look=(0,-.3)); dr=lambda:poly([s.project(4.46,1.93,0),s.project(4.46,1.93,2.1),s.project(5.34,1.93,2.1),s.project(5.34,1.93,0)]); y.clipp=lambda t:dr() if y.pos.at(t)[1]>1.86 else None; y.do(-1,dur=.01,glr=2,gly=-3); y.walk(-.2,D+.5,(4.62,-.35,0)); y.do(.4,look=(-.6,-.3),dur=.3); y.do(.75,look=(.5,-.2),dur=.3)
    drips(s,[bpx(y,'head',(0,-25,8)),bpx(y,'wrR',(0,-9,2)),bpx(y,'wrL',(0,-9,2))],0,D,.22,r=.012,floor=lambda x,p:PH*.86); s.sfx(0,'door_creak',-6); s.sfx(.1,'footsteps_walk',-7); s.sfx(1.0,'crowd_murmur',-22); ap(s,0,4.85,1.4,1.05,1.75); ap(s,.05,4.72,.9,1.08,1.60,dur=D)
@shot('F06','f07-0.14')
def _(s):   # hey, catch
    W0=s.T; v=W0('f07:Hey'); ca=W0('f07:catch')+.42; k=ca+.30; END=s.dur; stop=lambda t:t if t<k+.02 else k+.02+(t-k-.02)*.12
    y=cu(s,'oak_cu','tum',x=1100,y=1640,ppm=900,blur=7,z0=1.14,z1=1.20,cy=.42,yaw=-6,emo='tired',gl=1,wet=.85,look=(-.2,-.5)); y.do(-1,dur=.01,glr=2,gly=-3); y.do(v+.06,dur=.14,look=(1.05,.1),emo='curious',hyaw=16); y.do(ca-.05,dur=.08,emo='shock'); y.touch(k-.13,'L',lambda t:y.bone('head',t,(25,1,30)),.12,'claw'); y.do(k,dur=.05,squash=.012,emo='frozen'); y.do(k+.35,emo='blank',dur=.2,look=(.55,0)); y.do(k+.75,emo='worried',dur=.25,look='cam')
    P1=lambda t:bpx(y,'head',(31,4,34))(t)
    def fb(c,t):
        if t<ca-.02: return
        x1,y1,p=P1(t); u=clamp((t-ca)/(k-ca)); w=max(0,t-k); x=lerp(2500,x1,u); yy=lerp(250,y1,u)-150*math.sin(math.pi*u); r=lerp(150,104,u); jt=9*math.exp(-6*w)*math.sin(w*70) if t>k else 0
        if u<1: [c.drawPath(poly([(x+70,yy-50+34*i),(x+420+60*(i%2),yy-120+30*i)],False),stroke('ffffff',11,.8)) for i in range(4)]
        c.save(); c.translate(x+jt,yy); football(c,r,-18+720*(1-u) if u<1 else -18+jt); c.restore(); PR.burst(c,x1,y1,t-k,r=360,n=16,col='ffffff'); PR.burst(c,x1,y1,t-k-.03,r=250,n=12,col='ffd95a')
        if t>k:   # five dents in the leather
            for i in range(3): q=limb([(x1-88+jt,y1-34+34*i),(x1-26+jt,y1-38+34*i)],[17,15]); c.drawPath(q,stroke(INK,10)); c.drawPath(q,fill('fdfcff')); c.drawPath(spline([(x1-10,y1-52+34*i),(x1+6,y1-38+34*i),(x1-10,y1-22+34*i)],False),stroke('7a3418',5,.8))
    s.prop(fb,'mid'); drips(s,[bpx(y,'head',(-14,-20,12)),bpx(y,'head',(4,-24,12))],0,END,.45,r=.008); splashes(s,[(k,bpx(y,'head',(0,4,12)),2.0,26,-150,60)])
    s.sfx(ca-.05,'whoosh_fast',4); s.sfx(k,'catch',11); s.sfx(k,'thump',7); s.sfx(k+.55,'heartbeat',4); s.sfx(k+1.15,'heartbeat',5); s.shake(k,30,.5); speed(s,.58,.42,k,k+.5,'ffffff',.55,560,26); s.cam(k+.1,.485,.41,1.44,dur=1.6); s.fade(END-.50,END-.46,0,1,'0d0820')
