import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def jit(t,k=1.): return .0035*k*math.sin(t*88),.003*k*math.sin(t*73+1),4*k*math.sin(t*61)
@shot('C01','c01-0.06')
def _(s):   # the phone goes wild on the marble
    s.plate('bathm_sink'); D=s.dur; n=lambda t:13+15*clamp(t/D)
    def P(t): a,b,r=jit(t); u=smooth(t/D); return .10+.06*u+a,1.62+.02*u+b,.866+.004*abs(math.sin(t*44)),104+26*u+r,0,3*math.sin(t*57)
    flat(s,P,scr_count(n),L=.25,W_=.132,th=.014,glow=lambda t:.5+.3*math.sin(t*20)); buzzl(s,lambda t:s.project(*P(t)[:3]),0,D,230); x,y=s.project(.12,1.62,.866); s.cam(0,x,y,1.65,rot=-2); s.cam(0,x+30,y,2.15,dur=D,ease='lin',rot=1)
    s.sfx(.05,'phone_buzz',6); s.sfx(1.5,'phone_buzz',6); [s.sfx(.15+.19*i,'coin_ding',-9+.3*i) for i in range(14)]
@shot('C02','c01:literally-0.10')
def _(s):   # it slides to the edge, teeters, and drops into the toothbrush cup
    s.plate('bathm_sink'); D=s.dur; W0=s.T; e=W0('c01:marble')+.35; f0=W0('c01:toothbrush')-.38; l=f0+.30; n=lambda t:28+12.9*clamp(t/D)
    def P(t):
        a,b,r=jit(t,1 if t<f0 else 0); u=smooth(t/e) if t<e else 1; x=lerp(.16,.40,u); y=lerp(1.64,1.72,u); ro=lerp(130,178,smooth(t/(e*.8))); ti=0; z=.866
        if t>e: w=clamp((t-e)/max(.05,f0-e)); ti=9*math.sin(w*9)*(.4+.6*w)+8*w*w; x+=.045*w; z+=.0+.01*abs(ti)/9
        if t>f0: w=clamp((t-f0)/(l-f0)); ti=lerp(17,80,smooth(w*1.3)); x=lerp(.445,.555,smooth(w*1.1)); z=lerp(.876,.805,w*w)+.05*math.sin(w*math.pi)*(1-w); ro=lerp(178,100,smooth(w))
        if t>l: w=t-l; ti=80+5*math.sin(w*26)*math.exp(-5*w); x=.56; y=1.735; z=.805+.018*max(0,math.sin(min(w/.18,1)*math.pi)); ro=100; a*=0
        return x+a,y+b,z,ro+r*(.5 if t>l else 1),ti,0
    cp=cupclip(s); clipin(s,lambda:flat(s,P,scr_count(n,yo=-170),L=.23,W_=.100,th=.013,layer='front',glow=lambda t:.22*(t<f0)),lambda t:cp if t>l-.03 else None); buzzl(s,lambda t:s.project(*P(t)[:3]),0,f0,190,'front')
    cx,cy=s.project(.565,1.73,.79); water(s,l,lambda:(cx,cy),34,1.05,r=10); s.sfx(.02,'phone_buzz',5); s.sfx(.05,'slide',-4); s.sfx(1.4,'phone_buzz',5); s.sfx(f0,'slip_whistle',-9); s.sfx(l,'splash',4); s.sfx(l+.02,'clink',0); s.shake(l,9,.35); [s.sfx(.2*i+.1,'coin_ding',-12) for i in range(int(D/.2))]
    x,y=s.project(.22,1.66,.866); s.cam(0,x,y,1.55); s.cam(0,x+130,y+20,1.60,dur=e); s.cam(e,cx-170,cy-70,1.75,dur=f0-e+.1); s.cam(l-.1,cx-20,cy-50,2.05,dur=.5)
@shot('C03','c02-0.10')
def _(s):   # forty-two dollars, standing on its head in a cup
    s.plate('bathm_cup'); D=s.dur; n=lambda t:min(42,40.9+t*3); cp=cupclip(s); P=lambda t:(.569+.0012*math.sin(t*80),1.742,.822+.0015*abs(math.sin(t*41)),82,80+1.5*math.sin(t*70),1.5*math.sin(t*55)); clipin(s,lambda:flat(s,P,scr_count(n,yo=-170),L=.26,W_=.094,th=.013,layer='front',glow=lambda t:.35),lambda t:cp)
    cx,cy=s.project(.565,1.73,.79); water(s,.02,lambda:(cx,cy),14,.9,r=11,seed=9); [water(s,.45+.42*i,lambda:(cx,cy),5,.55,r=8,seed=20+i) for i in range(4)]; buzzl(s,lambda t:s.project(.56,1.74,.86),0,D,260,'front'); s.sfx(0,'phone_buzz',3); s.sfx(1.2,'phone_buzz',2); [s.sfx(.08+.2*i,'coin_ding',-4+i) for i in range(4)]; s.sfx(.5,'drip1',-4); s.sfx(1.1,'drip2',-6)
    px,py=s.project(.56,1.74,.87); s.cam(0,px,py+50,1.45,rot=-3); s.cam(0,px,py+10,2.05,dur=D,ease='lin',rot=0)
@shot('C04','c02:seconds-0.38')
def _(s):   # she cannot believe it
    s.plate('bathm_front'); D=s.dur; y=s.actor('tum',(-.12,.20,0),yaw=-10,emo='shock',look=(-.55,-.7)); y.do(-1,dur=.01,R=(2,-30,28,'flat',0),L=(4,-36,28,'flat',0),lean=10,mopen=.1,eye=1.0); y.do(.05,dur=.2,mopen=.7,eye=1.1,browh=9); y.touch(.35,'R',lambda t:y.bone('head',t,(-19,-13,16)),.22,'flat'); y.touch(.40,'L',lambda t:y.bone('head',t,(19,-13,16)),.22,'flat'); y.do(.62,dur=.16,look=(0,0),yaw=0); y.do(.75,dur=.2,emo='wow',eye=1.1); y.tremble(.5,D,.6)
    p=y.bone('head',0,(0,-3,20))[1:]; s.cam(0,p[0],p[1]+10,1.55); s.cam(0,p[0],p[1],2.1,dur=D); s.sfx(.05,'breath',0)
@shot('C05','c03-0.06')
def _(s):   # brushing and blinking, both at full speed
    D=s.dur; y=inmirror(s); y.do(-1,dur=.01,emo='determined',eye=1.0,lean=6,L=(4,-40,26,'flat',0)); brushing(s,y); t=.05; i=0
    while t<D-.1: y.blink(t,'RL',.045,.03,.045); s.sfx(t+.04,'coin_ding',-13) if i%2 else None; t+=.135; i+=1
    foamfly(s,.1,D,lambda t:y.bone('head',t,(0,-12,24))[1:],.8,13,'mid'); p=y.bone('head',0,(0,0,20))[1:]; s.cam(0,p[0],p[1]+10,1.45); s.cam(0,p[0],p[1],2.05,dur=D,ease='lin'); [s.sfx(.05+i*.55,'rip_paper',-20) for i in range(4)]; s.sfx(.2,'faucet',-10)
@shot('C06','c03:84-0.42' if 0 else 89.86)
def _(s):   # eighty-four
    k=.36; n=lambda t:lerp(66,84,smooth(t/.55)); f=scr_count(n); g=scr_bal(84,-9,83); cz(s,lambda c,t:f(c,t) if t<.56 else g(c,t),x=985,y=590,k=.98,ang=-7,rise=-.15,zoom=((0,0,1.,0,0),(0,0,1.10,0,20,'lin')),follow=lambda t:(3*math.sin(t*70)*math.exp(-2*t),0,1.2*math.sin(t*60)*math.exp(-2*t)))
    q=random.Random(4); W_=[(q.uniform(-170,170),q.uniform(-340,330),q.uniform(6,15),q.uniform(0,1)) for _ in range(16)]
    def wet(c,t):
        c.save(); c.translate(985,590); c.rotate(-7)
        for x,y,r,d in W_: yy=y+max(0,t-d)*26*(r/15); c.drawOval(sk.Rect.MakeLTRB(x-r,yy-r*1.1,x+r,yy+r*1.2),fill('dff4ff',.42)); c.drawOval(sk.Rect.MakeLTRB(x-r,yy-r*1.1,x+r,yy+r*1.2),stroke('ffffff',1.6,.7)); c.drawCircle(x-r*.35,yy-r*.4,r*.24,fill('ffffff',.95))
        c.restore()
    s.prop(wet,'screen'); [s.sfx(.04+.07*i,'coin_ding',-9+i*.8) for i in range(8)]; ding(s,.56,3); s.prop(lambda c,t:PR.burst(c,985,560,t-.58,r=470,n=18,col='fff3b0'),'screen'); s.shake(.57,8,.3); s.cam(0,.48,.50,1.2); s.cam(0,.48,.50,1.38,dur=s.dur,ease='lin')
@shot('C07','c04-0.10')
def _(s):   # the headphones
    D=s.dur; t1=.30; f=scr_shop(bal=lambda t:84); g=scr_bal(84,-9,card=False)
    def sw(c,t):
        u=smooth((t-t1)/.30); c.save(); c.translate(-400*u,0); g(c,t) if u<1 else None; c.restore(); c.save(); c.translate(400*(1-u),0); f(c,t) if u>0 else None; c.restore()
    cz(s,sw,x=985,y=560,k=.98,ang=-7,thumb=lambda t:0,zoom=((0,0,1.1,0,0),(.55,1.0,1.75,0,-110))); s.sfx(t1,'whoosh_soft',-10); s.sfx(t1+.1,'magic_shimmer',-7); s.cam(0,.48,.50,1.38); s.cam(0,.48,.47,1.6,dur=D); s.prop(lambda c,t:[PR.sparkle(c,960+dx*1.6,560+dy*1.6,24*pop(t,.75+i*.12,.2)*(1-smooth((t-1.15-i*.12)/.2)),1,'ffffff') for i,(dx,dy) in enumerate(((-150,-60),(130,-120),(160,60)))],'screen')
@shot('C08','c04:spent-0.14')
def _(s):   # last night, in the kitchen
    s.plate('kitchen_wide',blur=1.5,fg=False); D=s.dur; W0=s.T; b=W0('c04:begging'); m=s.actor('mom',(.52,.55,0),yaw=-34,emo='dry',look=(-.3,.1)); m.do(-1,dur=.01,pose='hips'); y=s.actor('tum',(-.42,.40,0),yaw=34,emo='sad',look=(.3,.2),gl=1); y.do(-1,dur=.01,R=(4,-12,26,'grip',0),L=(-8,-16,26,'grip',0),lean=6,eye=1.0); y.hold(-1,'R',phb(1.45)); y.do(.25,dur=.25,R=(2,-2,36,'grip',0),lean=14)
    y.jumps.append((s.T(.35),.05,.22)); y.jumps.append((s.T(.62),.05,.22)); k=b-.02; y.hold(k,'R',None); y.do(k,dur=.3,lean=10,at=(-.36,.36,-.20),R=(-13,-14,26,'flat',20),L=(-12,-14,26,'flat',-20),emo='sad',eye=1.08,gloss=1.,mopen=.1,hpitch=-8); y.tremble(k+.2,D,.7); m.shake(W0('c04:mom')-.35,1.1) if hasattr(m,'shake') else None; m.do(W0('c04:mom')-.1,dur=.25,emo='bored',hroll=-6)
    s.sfx(k+.15,'thump',-12); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1120,[sk.Color4f(1,1,1,0).toColor(),sk.Color(255,236,214,0),sk.Color(255,236,214,200)],[0,.66,1]))),'screen'); flash(s,0,.22) if 0 else s.fades.append((s.T(0),s.T(.24),.95,0.,'fff1dd')); s.fades.append((s.T(D-.14),s.T(D),0.,.95,'fff1dd')); a=s.project(.05,.5,1.12); s.cam(0,a[0],a[1],1.50); s.cam(0,a[0]-10,a[1]+20,1.9,dur=D); s.sfx(0,'timewarp',-10)
@shot('C09','c05-0.14')
def _(s):   # eighty-five. she has eighty-four.
    D=s.dur; k=.14; cz(s,scr_shop(bal=lambda t:84,pulse=k),x=985,y=560,k=.98,ang=-5,thumb=lambda t:0,zoom=((0,0,1.5,-20,20),(.02,.35,2.1,-60,110),(.62,.38,2.1,90,-300),(1.02,.6,2.2,90,-300,'lin'))); s.fades.append((s.T(0),s.T(.16),.95,0.,'fff1dd')); s.sfx(k,'pop',-2); s.sfx(k+.62,'clink',-4); px=985; s.cam(0,.47,.50,1.45); s.cam(.02,.46,.55,1.6,dur=.4); s.cam(.62,.50,.45,1.6,dur=.40)
@shot('C10',97.55)
def _(s):   # the slowest smile
    s.plate('bathm_front'); D=s.dur; y=s.actor('tum',(-.12,.20,0),yaw=0,emo='neutral',look=(-.1,-.7)); y.do(-1,dur=.01,R=(-4,-12,30,'grip',0),L=(4,-38,24,'flat',0),hpitch=8,eye=1.0,foam=0,lean=5); y.hold(-1,'R',phb(1.5)); y.do(.25,dur=.22,look=(0,0),hpitch=0); y.do(.45,dur=.55,emo='smug',smile=1.,mw=1.1,lid=.22,hroll=6); y.do(.9,dur=.2,browh=6); p=y.bone('head',0,(0,-3,20))[1:]; s.cam(0,p[0],p[1]+20,1.5); s.cam(0,p[0],p[1],2.15,dur=D); s.sfx(.5,'magic_shimmer',-9)
@shot('C11','c06-0.14')
def _(s):   # she looks up at the mirror
    D=s.dur; W0=s.T; u=W0('c06:up')-.05; y=mirshot(s); y.do(-1,dur=.01,emo='smug',foam=0,hpitch=20,look=(0,-.9),lid=.25,lean=10,smile=.6); y.do(u,dur=.45,hpitch=-3,look=(0,0),lean=5); y.do(u+.5,dur=.2,browh=6); p=s.mirpoint(y,'head',1.6,(0,0,0)); s.cam(0,p[0],p[1]+40,1.35); s.cam(0,p[0],p[1],2.0,dur=D); s.sfx(u,'sigh_cloth',-8)
@shot('C12','c06:give-0.08')
def _(s):   # one slow, dramatic blink
    D=s.dur; W0=s.T; d=W0('c06:dramatic')-.38; y=face(s,2.5,3.5,'smug'); y.do(-1,dur=.01,foam=0,eye=1.0,lid=.10); y.do(d-.1,dur=.7,hpitch=7,ease='smooth'); y.blink(d,'RL',.55,.30,.45); y.do(d+.9,dur=.45,hpitch=0,eye=1.06); s.sfx(d-.2,'whoosh_soft',-8); s.sfx(d+.55,'dong_low',-9); s.sfx(d+.85,'magic_shimmer',-10)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[sk.Color(30,10,50,0),sk.Color(30,10,50,0),sk.Color(30,10,50,int(170*smooth((t-d+.2)/.5)))],[0,.5,1]))),'screen')
def face(s,z0,z1,emo='smug',**k):
    y=mirshot(s); y.do(-1,dur=.01,emo=emo,lid=0,**k); p=s.mirpoint(y,'head',0,(0,1,0)); s.cam(0,p[0],p[1],z0); s.cam(0,p[0],p[1]-4,z1,dur=s.dur,ease='lin'); return y
@shot('C13','c07-0.16')
def _(s):   # eighty-five!
    D=s.dur; k=.20; cz(s,scr_shop(bal=lambda t:85 if t>k else 84,pulse=k),x=985,y=560,k=.98,ang=-5,thumb=lambda t:0,zoom=((0,0,2.1,90,-300),(0,k,2.25,90,-300,'lin'),(k,.4,1.05,0,-20,'out'),(k+.45,1.2,1.15,0,-20,'lin'))); ding(s,k,6); s.sfx(k+.05,'bell',-6); s.cam(0,.50,.45,1.6); s.cam(k,.49,.47,1.30,dur=.45,ease='out'); s.cam(k+.5,.49,.47,1.40,dur=D-k-.5,ease='lin'); s.shake(k,12,.35); s.prop(lambda c,t:PR.burst(c,1045,270,t-k-.12,r=330,n=18,col='fff3b0'),'screen')
@shot('C14','c07:hit-0.10')
def _(s):   # BUY
    D=s.dur; W0=s.T; p=W0('c07:buy')-.02; cz(s,scr_shop(t_press=p,ok=p+.20,bal=lambda t:85 if t<p+.25 else int(lerp(85,0,smooth((t-p-.25)/.5)))),x=985,y=500,k=1.0,ang=-5,thumb=lambda t:.45*smooth(t/.35)+.55*smooth((t-p+.12)/.12)-.75*smooth((t-p-.20)/.25),zoom=((0,0,1.05,0,0),(0,p-.02,1.75,0,190),(p+.18,.45,1.0,0,0,'out'),(p+.7,1.2,1.08,0,0,'lin'))); s.sfx(p,'clink',0); s.sfx(p+.20,'message_send',3); s.sfx(p+.22,'bell',-3); confetti(s,p+.22,985,640); s.shake(p+.02,10,.25); s.cam(0,.49,.50,1.35); s.cam(0,.49,.54,1.55,dur=p-.02); s.cam(p+.20,.49,.50,1.30,dur=.5,ease='out'); s.cam(p+.75,.49,.50,1.36,dur=D-p-.75,ease='lin')
def jambs(s): return poly([(-500,-300),(1487,-300),(1487,1700),(-500,1700)])
@shot('C15','c07:and-0.06')
def _(s):   # she bursts out into the hallway
    s.plate('bathm_hall'); D=s.dur; W0=s.T; h=.80; y=s.actor('tum',(.06,-2.22,0),yaw=-10,emo='grin'); J=poly([(1289,-300),(1487,-300),(1487,1700),(1289,1700)]); y.clipp=lambda t:J if t<.16 else None; y.do(-1,dur=.01,pose='run',foam=.8); y.hold(-1,'R',phb(1.45)); y.hold(-1,'L',tbrush); y.walk(0,h,(.02,-2.86,0),run=True); y.do(h-.1,dur=.2,yaw=32,R=(22,30,8,'grip',0),L=(16,-4,18,'fist',0),lean=-10,emo='happy'); y.do(h+.15,dur=.2,ease='back',lean=14,sh=3); y.do(W0('c07:hallway'),dur=.2,emo='grin',mopen=.5); s.sfx(0,'footsteps_run',1); s.sfx(.05,'door_creak',-8); s.sfx(h,'shoe_squeak',-2)
    a=s.project(.05,-2.8,.95); s.cam(0,.50,.52,1.10); s.cam(0,a[0]+60,a[1],1.55,dur=D); foamfly(s,.3,D,lambda t:s.project(.02,-2.9,1.12),.5,7,'front',r=8)
@shot('C16','c08-0.10')
def _(s):   # MOM! ...
    s.plate('bathm_hallcu'); D=s.dur; W0=s.T; hp=W0('c08:headphones'); br=W0('c08:brushing'); y=s.actor('tum',(.20,-2.55,.24),yaw=6,emo='grin',look=(.35,.05)); y.do(-1,dur=.01,foam=.8,lean=10,R=(18,20,16,'grip',0),L=(14,-16,22,'fist',0),sh=4,hyaw=14); y.hold(-1,'R',phb(1.5)); y.hold(-1,'L',tbrush); y.wob(.1,1.0,'handR' if 0 else 'hroll',2.5,4); y.do(W0('c08:bought'),dur=.2,R=(6,10,34,'grip',-10),lean=16); y.do(hp+.2,dur=.25,R=(20,4,18,'grip',0),lean=6); y.do(br-.05,dur=.2,ease='back',L=(4,8,28,'fist',0),hroll=-7); y.do(W0('c08:teeth'),dur=.25,emo='grin',sh=6)
    foamfly(s,.1,D,lambda t:y.bone('head',t,(0,-12,22))[1:],.7,11,'front',r=10); p=y.bone('head',0,(2,-6,20))[1:]; s.cam(0,p[0]+30,p[1]-10,1.15); s.cam(0,p[0]+10,p[1]-10,1.60,dur=D)
@shot('C17','c09-0.12')
def _(s):   # mom, at the stove
    s.plate('kit_mom'); D=s.dur; W0=s.T; m=s.actor('mom',(.52,1.75,0),yaw=140,emo='dry'); m.do(-1,dur=.01,R=(8,-12,30,'grip',0),L=(4,-26,24,'relax',0)); m.hold(-1,'R',ladle); m.wob(-1,.15,'handR' if 0 else 'hroll',1.,2); m.do(.02,dur=.28,yaw=-24,hyaw=-16,emo='dry',look=(-.5,.1),L=(4,-33,4,'fist',0)); a_=W0('c09:actually'); m.do(a_-.1,dur=.2,ease='back',R=(18,6,24,'grip',0),lean=8,emo='yell',mopen=0); m.do(a_+.45,dur=.2,R=(14,-2,26,'grip',0)); m.do(a_+.7,dur=.16,R=(18,8,24,'grip',0)); m.do(D-.5,dur=.25,emo='dry',lean=0,hroll=-5)
    steam(s,1.05,2.3,1.18); p=m.bone('head',.6,(0,-10,20))[1:]; s.cam(0,p[0]-60,p[1]+70,1.15); s.cam(0,p[0]-20,p[1]+30,1.42,dur=D); s.sfx(0,'soup_spoon',-14); s.sfx(a_,'whoosh_soft',-14)
def ladle(c,a=None,h=None,ang=0):
    c.save(); c.rotate(-50); l=poly([(-8,0),(24,0)],False); c.drawPath(l,stroke(INK,4.2)); c.drawPath(l,stroke('c98a4a',2.4)); e=sk.Rect.MakeLTRB(20,-5.5,33,5.5); c.drawOval(e,fill('c98a4a')); c.drawOval(e,stroke(INK,1.2)); c.drawOval(sk.Rect.MakeLTRB(22.5,-3.2,30.5,3.2),fill('a86d34')); c.restore()
def steam(s,X,Y,Z,n=5):
    def f(c,t):
        x,y=s.project(X,Y,Z); k=s.ppm(X,Y,Z)
        for i in range(n): u=(t*.45+i/n)%1; c.drawCircle(x+math.sin(t*1.6+i*2)*k*.05+k*.03*i-k*.06,y-k*.55*u,k*(.05+.10*u),fill('ffffff',.20*math.sin(u*math.pi),blur=k*.04))
    s.prop(f,'back')
@shot('C18','c10-0.06')
def _(s):   # caught. she pops the brush in and really brushes. one more blink.
    s.plate('bathm_hallcu'); D=s.dur; y=s.actor('tum',(.20,-2.55,.24),yaw=6,emo='frozen',look=(.5,.1)); y.do(-1,dur=.01,foam=.8,lean=6,R=(18,-16,18,'grip',0),L=(14,-16,22,'fist',0),hyaw=14,mopen=0); y.hold(-1,'R',phb(1.5)); y.hold(-1,'L',tbrush); y.do(.30,dur=.16,look=(0,0),hyaw=0); y.do(.55,dur=.3,emo='ashamed',sh=-2,mopen=0,hroll=5); y.do(.5,dur=.3,R=(10,-30,20,'grip',0)); tb=.85; y.hold(tb+.16,'L',None); brushing(s,y,3.4,tb,'L',(.8,1.)); y.do(tb+.2,dur=D-tb-.2,ease='lin',foam=1.); y.do(tb+.3,dur=.25,emo='bored',look=(.1,.2)); b=D-.62; y.blink(b,'RL',.08,.08,.11); ding(s,b+.16,0); y.do(b+.20,dur=.12,look=(-.8,-.6),emo='smug')
    foamfly(s,tb+.3,D,lambda t:y.bone('head',t,(4,-12,22))[1:],.55,8,'front',r=9); p=y.bone('head',0,(0,-4,20))[1:]; s.cam(0,p[0]+20,p[1]+10,1.25); s.cam(0,p[0],p[1]+0,1.55,dur=D,ease='lin'); [s.sfx(tb+.25+.3*i,'rip_paper',-22) for i in range(4)]
