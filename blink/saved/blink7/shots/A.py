import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
N0=2999990
def me(s,ye='happy',plate='bwlk_rcu',blur=1,**k): s.plate(plate,blur=blur); return youch(s,ye,**k)
def eyes(s,y,ts,d=(.07,.06,.09)): [y.blink(t,'RL',*d) for t in ts]
@shot('A01','a01-0.06')
def _(s):   # the boardwalk is packed, all eyes on you
    s.plate('bwlk_wide'); D=s.dur; bws(s,cntscr(lambda t:N0)); fcrowd(s,150,box=(-9.5,9.5,2.4,14.6)); d=s.actor('dad',(0,4.9,0),emo='happy',order=1); d.do(-1,dur=.01,pose='clasp'); y=youch(s,'happy',True); n=nad(s,(.95,-1.5,0),yaw=180,emo='happy',order=6); n.do(-1,dur=.01,pose='cheer'); n.wob(0,D,'bob',2.5,2.4); s.sfx(0,'crowd_cheer',-7); x=s.project(0,4,2.4); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1]+150,1.3,dur=D)
@shot('A02','a01:every-0.10')
def _(s):   # every single blink you take
    y=me(s,'determined'); D=s.dur; W0=s.T; y.do(-1,dur=.01,emo='warm',eye=1.15,mopen=0); k=W0('a01:blink')-.02; eyes(s,y,[k]); y.do(k+.15,dur=.25,emo='happy'); s.sfx(k,'pop',-6); s.sfx(0,'crowd_murmur',-9); hcam(s,y,1.15,1.45,dy=(40,20))
@shot('A03','a02-0.10')
def _(s):   # one! two! three!
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; ks=[W0('a02')+.02,W0('a02:two')-.02,W0('a02:three')-.02]; bws(s,cntscr(lambda t:N0+sum(t>=k for k in ks),ks)); crowdback(s,n=7,y=1420,ppm=430,seed=12,phones=0,layer='screen',hop=1.6,t0=-2,pose='cheer'); bigd(s,[(k,str(i+1)) for i,k in enumerate(ks)],lambda i:((330,560),(1590,520),(330,540))[i]); [(s.sfx(k,'coin_ding',-4),s.sfx(k,'thump',-5),s.shake(k,8,.25)) for k in ks]; s.sfx(0,'crowd_cheer',-8); s.cam(0,.5,.47,1.06); [s.cam(k,.5,.46,1.10+.05*i,dur=.12) for i,k in enumerate(ks)]
@shot('A04','a03-0.12')
def _(s):   # Nadia, cheering
    s.plate('bwlk_rev'); D=s.dur; W0=s.T; y=youch(s,'happy'); n=nad(s,(.92,-1.35,0),yaw=-8,emo='grin',order=6); k=W0('a03:cheering')-.3; y.do(.1,dur=.25,yaw=14,look=(.7,.1),hyaw=14); n.do(-1,dur=.01,pose='clasp'); n.do(.15,dur=.16,pose='cheer',emo='laugh'); n.wob(.2,D,'bob',5,3.2); mob(s,(-6,6,-4.8,-2.6),34,0,('happy','grin','wow'),('cheer','upR','up'),7,.1,'back',lambda x,y:abs(x-.3)<1.1,phones=.1); s.sfx(.1,'crowd_cheer',-9); x=n.bone('head',0)[1:3]; s.cam(0,x[0]-150,x[1]+90,1.25); s.cam(0,x[0]-60,x[1]+60,1.55,dur=D)
@shot('A05','a04-0.10')
def _(s):   # four! five! six!
    y=me(s,'happy',blur=2); D=s.dur; W0=s.T; ks=[W0('a04')+.02,W0('a04:five')-.02,W0('a04:six')-.02]; eyes(s,y,ks); y.do(-1,dur=.01,eye=1.15,emo='happy',mopen=0); [y.do(k,dur=.1,hroll=(-5,5,-4)[i]) for i,k in enumerate(ks)]; bigd(s,[(k,str(i+4)) for i,k in enumerate(ks)],lambda i:((350,420),(1570,400),(350,440))[i]); [(s.sfx(k,'coin_ding',-4),s.sfx(k,'thump',-5),s.shake(k,8,.25)) for k in ks]; s.sfx(0,'crowd_cheer',-9); hcam(s,y,1.25,1.55,dy=(35,15))
@shot('A06','a05-0.12')
def _(s):   # your mom, wiping a tear
    s.plate('bwlk_cu',blur=1); D=s.dur; W0=s.T; fcrowd(s,60,box=(-5,5,5.4,13),cl=0,hop=.07); m=s.actor('mom',(0,4.9,0),emo='warm',order=3); k=W0('a05:wiping')-.15; m.do(-1,dur=.01,tear=.7,pose='clasp',smile=.8); m.touch(k,'R',lambda t:m.bone('head',t,(-10+2.5*math.sin(t*7),-4,26)),.28,'flat'); m.do(k+.1,dur=.3,hroll=-6,emo='happy',lid=.4,tear=.5); s.sfx(k+.2,'sigh_cloth',-9); s.sfx(0,'crowd_murmur',-8); hcam(s,m,1.2,1.5,dy=(50,25))
@shot('A07','a06-0.10')
def _(s):   # seven! eight! nine!
    s.plate('bwlk_mid'); D=s.dur; W0=s.T; ks=[W0('a06')+.02,W0('a06:eight')-.02,W0('a06:nine')-.02]; fcrowd(s,70,box=(-7,7,6,14.4),cl=0,hop=.12); A=[s.actor(nm,(x,4.5+.15*(i%2),0),yaw=-7*x,emo=em,order=i,speaker='X') for i,(nm,x,em) in enumerate((('sienna',-1.45,'laugh'),('noah',-.5,'grin'),('g2',.5,'laugh'),('chloe',1.4,'grin')))]
    for i,a in enumerate(A): a.mcap=1; a.do(-1,dur=.01,pose=('up','cheer','upR','cheer')[i]); [(a.do(k-.1,dur=.09,hpitch=6,mopen=.1),a.do(k,dur=.08,hpitch=-9,mopen=.9),a.do(k+.16,dur=.2,hpitch=0,mopen=.1),a.jump(k,.10,.3) if hasattr(a,'jump') else None) for k in ks]
    bigd(s,[(k,str(i+7)) for i,k in enumerate(ks)],lambda i:((300,250),(1620,240),(960,200))[i],250); [(s.sfx(k,'coin_ding',-3),s.sfx(k,'thump',-3),s.shake(k,10,.25)) for k in ks]; s.sfx(0,'crowd_cheer',-7); x=s.project(0,4.5,1.25); s.cam(0,x[0],x[1],1.25); [s.cam(k,x[0],x[1]-10*i,1.32+.08*i,dur=.12) for i,k in enumerate(ks)]
@shot('A08','a07-0.10')
def _(s):   # you stop. eyes wide open
    y=me(s,'shock',blur=3); D=s.dur; W0=s.T; k=W0('a07:stop')-.02; y.do(-1,dur=.01,emo='happy',mopen=0); y.do(k,dur=.12,emo='determined',eye=1.35,lid=0,browh=7,browa=5,mopen=0,L=(20,14,16,'open',0),R=(20,14,16,'open',0)); s.sfx(k,'record_scratch',-9); s.sfx(k+.1,'thump',-6); hcam(s,y,1.3,1.55,dy=(35,15))
@shot('A09','a07:two-0.12')
def _(s):   # 2,999,999
    s.plate('bwlk_scr'); D=s.dur; bws(s,cntscr(lambda t:N0+9)); crowdback(s,n=7,y=1430,ppm=430,seed=12,phones=0,layer='screen',hop=0,t0=-2,pose='rest'); [s.sfx(.25+.85*i,'heartbeat',-4) for i in range(4)]; s.sfx(0,'wind_soft',-8); s.cam(0,.5,.48,1.1); s.cam(0,.5,.44,1.55,dur=D)
def guests(s,emo='scared',y0=4.5,pose=None):
    L=(('cash',-1.75),('tell',-.88),('lunch',0),('brooks',.90),('nmom',1.78)); return [s.actor(nm,(x,y0+.12*(i%2),0),yaw=-6*x,emo=emo,order=i,speaker='X') for i,(nm,x) in enumerate(L)]
@shot('A10','a08-0.12')
def _(s):   # everyone holds their breath
    s.plate('bwlk_mid'); D=s.dur; fcrowd(s,60,('shock','wow','scared'),('hidemouth','rest','clasp'),0,box=(-7,7,6,14.4),cl=0); A=guests(s); [(a.do(-1,dur=.01,emo='wow',mopen=.25),a.do(.05+.06*i,dur=.25,sh=5,emo='scared',mopen=0,eye=1.2),a.touch(.25+.07*i,'R',(lambda a:lambda t:a.bone('head',t,(-3,-17,26)))(a),.25,'flat') if i%2==0 else a.do(.3,dur=.2,pose='clasp')) for i,a in enumerate(A)]; s.sfx(.05,'crowd_gasp',-5); x=s.project(0,4.5,1.2); s.cam(0,x[0],x[1]-10,1.2); s.cam(0,x[0],x[1]-20,1.42,dur=D)
@shot('A11','a09-0.10')
def _(s):   # a thousand people, staring straight at your eyes
    s.plate('bwlk_wide'); D=s.dur; bws(s,cntscr(lambda t:N0+9)); mob(s,(-9.5,9.5,-3.6,14.6),230,0,('wow','shock','scared','wow'),('rest','rest','clasp','rest'),6,0,'back',lambda x,y:x*x+(y-8)**2<2.75**2 or (y>=8 and abs(x)<2.9+.3*(y-8)),phones=.1); d=s.actor('dad',(0,-3.9,0),emo='warm',order=3) if 0 else None; s.sfx(.3,'coo',-9); s.sfx(0,'wind_soft',-6); x=s.project(0,0,1.5); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1]-30,1.5,dur=D)
@shot('A12','a09:eyes-0.10')
def _(s):   # pin-drop silence
    y=me(s,'nervous' if 0 else 'determined',blur=4); D=s.dur; W0=s.T; k=W0('a09:pin-drop')+.1; y.do(-1,dur=.01,eye=1.35,lid=0,browh=7,browa=6,mopen=0,sweat=.5,look=(0,0),gloss=.5); y.do(.35,dur=.12,look=(-.6,0)); y.do(.75,dur=.12,look=(.6,0)); y.do(1.2,dur=.15,look=(0,0)); y.wob(0,D,'hroll',.8,7)
    def pin(c,t): u=t-k; yy=-60+1500*u*u; c.save(); c.translate(1530,yy); c.rotate(20+500*u); c.drawLine(0,0,0,64,stroke(INK,12)); c.drawLine(0,0,0,64,stroke('dfe6f8',6)); c.drawCircle(0,0,15,stroke(INK,7)); c.drawCircle(0,0,15,fill('ff5a6a')); c.restore()
    s.prop(pin,'screen',k); s.sfx(k+.72,'clink',0); hcam(s,y,1.7,2.05,dy=(12,2))
@shot('A13','a10-0.10')
def _(s):   # you look at your dad
    s.plate('bwlk_cu',blur=1); D=s.dur; W0=s.T; fcrowd(s,60,('wow','scared','wow'),('clasp','rest','hidemouth'),0,box=(-5,5,5.4,13),cl=0); d=s.actor('dad',(0,4.9,0),emo='warm',order=3); d.do(-1,dur=.01,pose='clasp',gloss=.6); d.do(W0('a10:dad')-.1,dur=.4,emo='happy',hpitch=5,smile=1); d.do(W0('a10:dad')+.3,dur=.3,hpitch=-2); hcam(s,d,1.15,1.4,dy=(60,40))
@shot('A14','a10:smile-0.25')
def _(s):   # you smile
    y=me(s,'determined',blur=3); D=s.dur; W0=s.T; k=W0('a10:smile')-.1; y.do(-1,dur=.01,eye=1.3,lid=0,browh=6,browa=6,mopen=0,gloss=.5); y.do(k,dur=.6,emo='happy',eye=1.1,smile=1,browa=6,hroll=-4,sh=0); s.sfx(k,'heartbeat',-5); hcam(s,y,1.45,1.6,dy=(25,18))
@shot('A15','a10:give-0.12')
def _(s):   # one slow, peaceful blink
    y=me(s,'happy',blur=6); D=s.dur; W0=s.T; a=W0('a10:slow')-.05; b=W0('a10:blink')+.05; y.do(-1,dur=.01,eye=1.1,smile=1,browa=6,mopen=0,gloss=.5); y.blink(a,'RL',.75,max(.1,b-a-.75),.35); y.do(a,dur=1.,hpitch=4,sh=-3); s.sfx(a,'breath',-5); s.sfx(a+.2,'magic_shimmer',-14); hcam(s,y,1.9,2.5,dy=(5,-6))
@shot('A16','a11-0.12')
def _(s):   # THREE MILLION!
    s.plate('bwlk_scr'); D=s.dur; W0=s.T; k=W0('a11')+.0; bws(s,cntscr(lambda t:3000000 if t>=k else N0+9,(k,),1.)); crowdback(s,n=7,y=1400,ppm=430,seed=12,phones=0,layer='screen',hop=2.6,t0=-2,pose='cheer'); flash(s,k,.7,.15); s.shake(k,22,.5); s.sfx(k,'coin_ding',4); s.sfx(k,'thump',3); s.sfx(k,'crowd_cheer',-1); s.sfx(k,'magic_shimmer',-3); s.cam(0,.5,.46,1.25); s.cam(k,.5,.46,1.05,dur=.25)
