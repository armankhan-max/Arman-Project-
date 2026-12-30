import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
def wristcu(s,k=lambda t:0.,x=960,y=560):
    """her small hand resting on the forearm that pins her"""
    def f(c,t):
        g=k(t); c.save(); c.translate(x,y+4*math.sin(t*2.2)); A=(-900,330); B_=(250,-30); arm=limb([A,(-330,120),B_],[255,205,168]); c.drawPath(arm,stroke(INK,30)); c.drawPath(arm,fill('fbfaff')); c.save(); c.clipPath(arm,sk.ClipOp.kIntersect,True); q=sk.Path(arm); q.offset(-24,-64); c.drawPath(arm,fill('d9d4f0')); c.drawPath(q,fill('fbfaff'))
        for i in range(5): xx=-640+i*150; c.drawPath(spline([(xx,-90+260-i*46),(xx+30,60+190-i*40),(xx-6,300-i*30)],False),stroke('c3bde6',11,.8))
        if g>0: [c.drawPath(spline([(-60+j*34,-190+20*j),(-30+j*22-30*g,-60),(-70+j*40,130)],False),stroke(INK,7,.55*g)) for j in range(4)]
        c.save(); c.translate(-600,170); [c.drawPath(blobpath(sd,rr_,18,.22,.62),fill(cc)) for sd,rr_,cc in((4,210,'ffc4d3'),(6,165,PINK),(9,90,'f0557f'))]; [c.drawCircle(dx,dy,r_,fill('ff9db8')) for dx,dy,r_ in((240,-40,16),(270,20,9),(200,90,12))]; c.restore(); c.restore()
        cf=limb([(170,-6),(300,-44)],[186,180]); c.drawPath(cf,stroke(INK,30)); c.drawPath(cf,fill('f2b632')); [c.drawPath(poly([(190+j*3,-150+j*56),(300+j*3,-184+j*56)],False),stroke('b9801a',9,.7)) for j in range(6)]
        fs=limb([(420,-76),(590,-104)],[150,166]); c.drawPath(fs,stroke(INK,30)); c.drawPath(fs,fill('f0dfbf')); c.save(); c.clipPath(fs,sk.ClipOp.kIntersect,True); [c.drawPath(poly([(370+j*62,-300),(420+j*62,140)],False),stroke('c9b48a',10)) for j in range(6)]; c.restore()
        for j in range(4): kn=limb([(650-j*6,-196+j*62),(716-j*8,-190+j*60)],[40,38]); c.drawPath(kn,stroke(INK,22)); c.drawPath(kn,fill('ffffff')); 
        c.restore()
        c.save(); c.translate(x+40+4*math.sin(t*40)*g*(g<.99),y+18+4*math.sin(t*2.2)); 
        # her sleeve from below, palm on the cuff, four fingers wrapped over the top, thumb in front
        sl=limb([(300,760),(180,470),(118,300)],[150,132,118]); c.drawPath(sl,stroke(INK,30)); c.drawPath(sl,fill('a9b0c4')); cu_=limb([(142,330),(112,232)],[122,116]); c.drawPath(cu_,stroke(INK,30)); c.drawPath(cu_,fill('c0c6d8')); pm=limb([(104,190),(76,60),(66,-20)],[100,106,96]); c.drawPath(pm,stroke(INK,30)); c.drawPath(pm,fill('ffffff')); q=limb([(120,190),(100,60),(92,-10)],[80,84,72]); c.save(); c.clipPath(pm); c.drawPath(pm,fill('e4e1f8')); q.offset(-34,-14); c.drawPath(q,fill('ffffff')); c.restore()
        for j in range(4): X=-54+j*66; dy=-210-[0,22,16,-14][j]+20*g; fg=limb([(X+20,-30),(X+6,-120),(X-10*g,dy)],[37,35,31-3*g]); c.drawPath(fg,stroke(INK,26)); c.drawPath(fg,fill('ffffff')); c.drawPath(spline([(X-14,dy+66),(X+4,dy+72),(X+20,dy+66)],False),stroke('cfcbe8',8))
        th=limb([(20,70),(-70,18),(-128-6*g,-46+14*g)],[44,40,33]); c.drawPath(th,stroke(INK,26)); c.drawPath(th,fill('ffffff')); c.restore()
    s.prop(f,'screen')
@shot('D01','d01-0.12')
def _(s):   # the hand on the wrist
    s.plate('corner_wall',blur=8,fg=False); D=s.dur; wristcu(s); s.sfx(0,'whoosh_soft',-4); [s.sfx(.4+.95*i,'heartbeat',0) for i in range(4)]; tint(s,'2a2a80',.08); s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.16,dur=D)
@shot('D01b','d01:right-0.10')
def _(s):   # nobody has noticed
    s.plate('corner_wall'); s.cx0=4.7; D=s.dur; wallcrack(s,4.72,3.55,1.45,lambda t:1,5,50); y,k=pinned(s,h=.30,face='dry'); y.do(-1,dur=.01,hyaw=-14,look=(-.5,-.7)); y.do(.5,dur=.3,look=(-.75,.2)); L=crew(s,((3.25,2.7,44),None,(5.45,2.5,-54),(6.0,2.95,-46)),'smug'); L[2].do(-1,dur=.01,R=(6,8,30,'grip',0)); L[2].hold(-1,'R',phonep(1,True,lambda:1)); [s.sfx(.1+.95*i,'heartbeat',-2) for i in range(2)]; ap(s,0,4.62,3,1.26,1.72); ap(s,.03,4.6,3,1.30,2.0,dur=D)
@shot('D02','d02-0.14')
def _(s):   # one gentle squeeze
    s.plate('corner_wall',blur=8,fg=False); W0=s.T; D=s.dur; q=W0('d02:squeeze'); wristcu(s,lambda t:smooth((t-q)/.5)); tint(s,'2a2a80',.10); s.prop(lambda c,t:[c.drawCircle(1010,450,300+i*150+520*((t-q)%1.),stroke('ffffff',9,.45*(1-((t-q)%1.)))) for i in range(2) if t>q],'screen'); s.sfx(q,'seat_creak',2); s.sfx(q+.2,'crack3',-14); s.sfx(.1,'heartbeat',2); s.sfx(q+.3,'heartbeat',2); s.cam(0,.5,.5,1.20); s.cam(.02,.52,.47,1.42,dur=D)
@shot('D03','d03-0.12')
def _(s):   # like a clothespin
    s.plate('corner_wall',blur=10,fg=False); W0=s.T; D=s.dur; h=W0('d03:pop')+.02
    s.prop(lambda c,t:(c.drawRect(sk.Rect.MakeWH(PW,PH),fill('ffd98a')),[c.drawPath(poly([(PW/2,PH*.52),(PW/2+math.cos(a+t*.12)*3400,PH*.52+math.sin(a+t*.12)*3400),(PW/2+math.cos(a+.13+t*.12)*3400,PH*.52+math.sin(a+.13+t*.12)*3400)]),fill('ffe6b0')) for a in np.arange(0,6.28,math.pi/12)]),'back')
    def f(c,t):
        u=t-h; sq=smooth((t-h+.5)/.45) if u<0 else 0; strap=limb([(-60,250),(400,520),(600,610)],[84,84,84]); 
        c.save(); c.translate(0,0 if u<0 else 60*(1-math.exp(-6*u))*math.cos(u*13)*math.exp(-2*u)); st_=limb([(-120,430),(420,520),(1000,690),(2040,820)],[62,62,62,62]); c.drawPath(st_,stroke(INK,22)); c.drawPath(st_,fill('3f66c8')); c.drawPath(spline([(-120,430),(420,520),(1000,690),(2040,820)],False),stroke('8fb0ff',9)); c.restore()
        if u<0:
            c.save(); c.translate(1010+3*math.sin(t*60)*sq,500); c.rotate(-24); pegp(c,8.2,0); c.restore()
            # her two fingers on the wings
            for g in(-1,1): c.save(); c.translate(1420,290); a0=lerp(170,108,sq); tip=(-30,g*a0*.9); fg=limb([(420,g*230-160),(180,g*(a0+60)-40),tip],[62,58,48]); c.drawPath(fg,stroke(INK,24)); c.drawPath(fg,fill('ffffff')); c.restore()
        else:
            u*=.62
            for g in(-1,1): c.save(); c.translate(1010+g*330*u*2.0-140*u,500-g*180*u-900*u*(1-0)+1500*u*u); c.rotate(-24+g*520*u); c.save(); c.scale(8.2,8.2); p=spline([(-46,g*.6),(-44,g*7),(-22,g*10.5),(4,g*9),(50,g*19),(52,g*11),(8,g*1.4),(-18,g*2.2),(-34,g*.6)],True,.10); c.drawPath(p,stroke(INK,4)); c.drawPath(p,fill('e8b46a')); c.restore(); c.restore()
            c.save(); c.translate(1010+90*u,500-1500*u+1700*u*u); c.rotate(900*u); [c.drawCircle(0,0,r_*8.2,stroke(INK if i==0 else 'c9d2e4',30 if i==0 else 16)) for i,r_ in enumerate((6,6))]; c.restore(); PR.burst(c,1010,500,t-h,r=640,n=22,col='ffffff')
            for g in(-1,1): c.save(); c.translate(1420+40*u,290); fg=limb([(420,g*230-160),(180,g*110-40),(-30,g*60)],[62,58,48]); c.drawPath(fg,stroke(INK,24)); c.drawPath(fg,fill('ffffff')); c.restore()
    s.prop(f,'screen'); s.sfx(h-.45,'seat_creak',0); s.sfx(h,'pop',8); s.sfx(h,'metalsnap',-6); [s.sfx(h+.45+.16*i,'clink',-6-3*i) for i in range(3)]; s.shake(h,10,.25); s.cam(0,.5,.5,1.06); s.cam(h-.02,.5,.5,1.12,dur=.1); s.cam(h+.12,.5,.5,1.05,dur=.6)
@shot('D04','d04-0.12')
def _(s):   # five of them, one bag, in her head
    s.plate('corner_wide'); s.cx0=0; W0=s.T; D=s.dur; k0=W0('d04:drop')-.05; F=D-.35; y=tyl(s,(-.05,2.0,0),yaw=0,emo='determined',look='cam',pose='self',order=1); 
    H=[k0+.02+i*.30 for i in range(5)]; Q=(('kira',(-.85,1.75),-1),('j1',(.85,1.8),1),('j2',(-1.45,2.4),-1),('j3',(1.45,2.4),1),('j4',(.55,2.9),1)); 
    for i,((n,(X,Y),g),h) in enumerate(zip(Q,H)):
        a=s.actor(n,(X,Y,0),yaw=-g*50,emo='angry',look='tum',pose='chest',speaker=n.upper(),smear=1 if n=='kira' else 0,smw=1.3); a.do(h,dur=.06,emo='shock',pose='up'); a.do(h,dur=1.1,ease='out',at=(X+g*(.95+.25*(i%2)),Y+.25,0),yaw=-g*50,lean=-10); a.do(h,dur=.42,ease='out',lift=.42); a.do(h+.42,dur=.36,ease='in',lift=.03); a.do(h,dur=.78,rot=g*84); a.do(h+.8,dur=.2,emo='closed',pose='wide'); s.prop(lambda c,t,h=h,X=X,Y=Y,g=g:PR.burst(c,*pk(s,X-g*.25,Y,1.15)[:2],t-h,r=250,n=14,col='ffe27a'),'mid'); s.prop(lambda c,t,h=h,X=X,Y=Y,g=g:dust(c,*pk(s,X+g*1.0,Y,.05)[:2],t-h-.8,90,10,'fff3dc'),'mid'); s.sfx(h-.06,'whoosh_fast',-4); s.sfx(h,'thump',1); s.sfx(h+.8,'thump',-6)
    for i,h in enumerate(H): g=Q[i][2]; hd='R' if g<0 else 'L'; y.do(h-.10,dur=.10,ease='out',yaw=g*46,**{hd:(6,-2,34,['flat','point','flat','fist','flat'][i],0)}); y.do(h+.12,dur=.14,**{hd:(8,-18,18,'fist',0)})
    y.do(H[4]+.4,dur=.35,yaw=0,emo='dry',pose='hips')
    def bag(c,t):
        u=clamp((t-.05)/(F-.05)); Z=1.75+.62*math.sin(min(1,u*1.6)*math.pi/2)-(1.75+.62)*(clamp((u-.55)/.45)**2)*.93; x,yy,p=pk(s,.02,1.35,max(.0,Z)); c.save(); c.translate(x,yy); c.rotate(18*math.sin(t*1.6)); c.scale(p/100,p/100); groundbag(c,1.0); c.restore()
        if t<F: [c.drawPath(poly([(x+d,yy-p*.62-30),(x+d,yy-p*.62-30-70*abs(math.sin(t*3)))],False),stroke('ffffff',6,.6)) for d in(-30,0,30)]
    s.prop(bag,'front'); s.sfx(.05,'timewarp',-8); s.sfx(F,'thump',0); s.sfx(F,'crowd_gasp',-30); s.prop(lambda c,t:dust(c,*pk(s,.02,1.35,0)[:2],t-F,60,9,'fff3dc'),'front'); s.fade(0,.16,.8,0,col='ffffff'); dream(s); ap(s,0,0,2,1.25,1.5); ap(s,.1,0,2,1.15,1.62,dur=k0); ap(s,H[1],0,2,1.12,1.34,dur=1.2)
@shot('D05','d05-0.12')
def _(s):   # the lens
    s.plate('corner_wall',blur=11,fg=False); W0=s.T; D=s.dur; y=s.actor('tum',px=(560,1900),ppm=880,alpha=0,yaw=6,emo='dry',gl=1,look=(0,0),hyaw=4); 
    def f(c,t):
        g=smooth(t/D); c.save(); c.translate(960,540); r=430+26*g; R(c,-1500,-900,3000,1900,150,'2b2440',14); R(c,-660,-560,1320,1120,220,'46406a',12); c.drawCircle(0,0,r+50,fill(INK)); c.drawCircle(0,0,r+34,fill('8f99c0')); c.drawCircle(0,0,r+6,fill(INK)); cl=sk.Path(); cl.addCircle(0,0,r-14); c.save(); c.clipPath(cl,sk.ClipOp.kIntersect,True); c.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeRadial((-90,-120),r*1.35,[skc('5a7ad8'),skc('2a2f7a'),skc('140f38')],[0,.6,1])))
        c.restore(); c.restore()
    s.prop(f,'screen')
    def refl(c,t):
        g=smooth(t/D); sf=sk.Surface(900,900); d=sf.getCanvas(); d.clear(sk.ColorTRANSPARENT); d.translate(450,1180); d.scale(5.1,5.1); a=Actor('tum'); from sheet import defq; em='dry' if t<W0('d05:lens') else 'sad'; q=defq(yaw=-4,pose='clasp',emo=em,gl=1,pack=1,tug=.4); q['t']=t; q['lid']=min(q.get('lid',1),1) if (t%2.1)>.12 else .05; a.draw(d,q,CL); im=sf.makeImageSnapshot(); c.save(); c.translate(960,540); cl=sk.Path(); cl.addCircle(0,0,416); c.clipPath(cl,sk.ClipOp.kIntersect,True); k=1+.10*g; c.scale(k,k); c.drawImage(im,-450,-450,sk.SamplingOptions(sk.FilterMode.kLinear),sk.Paint(Alphaf=.80)); c.restore()
        c.save(); c.translate(960,540); c.drawCircle(-190,-215,64,fill('ffffff',.75)); c.drawCircle(-96,-290,24,fill('ffffff',.6)); c.drawPath(spline([(210,268),(292,190),(335,92)],False),stroke('bfe4ff',26,.5)); c.drawCircle(560,-430,26,fill('ff3048',.5+.5*math.sin(t*8))); c.restore()
    s.prop(refl,'screen'); s.sfx(0,'whoosh_soft',-4); s.sfx(.1,'shutter',-10); [s.sfx(.5+1.0*i,'heartbeat',0) for i in range(3)]; s.cam(0,.5,.5,1.0); s.cam(.02,.5,.5,1.05,dur=D)
def knot(c,x,y,r,t,k):
    c.save(); c.translate(x,y); c.rotate(12*math.sin(t*2)); c.scale(r*k,r*k); w=1+.05*math.sin(t*7)
    for cc,wd in((INK,.62),('8a5cf0',.42),('b79bff',.12)):
        for j in range(3): c.save(); c.rotate(j*60+t*14); c.drawPath(spline([(-w,-.25),(-.3,.52),(.4,-.5),(w,.2),(.35,.62),(-.45,-.6)],True,.17),stroke(cc,wd*.5)); c.restore()
    c.restore()
@shot('D06','d06-0.12')
def _(s):   # the knot, now
    W0=s.T; D=s.dur; q=W0('d06:feel'); y=cu(s,'corner_wall','tum',x=1130,y=1420,ppm=900,blur=5,z0=1.12,z1=1.30,cy=.50,yaw=4,emo='sad',gl=1,pack=1,look=(0,-.6),pose='tummy'); y.wob(0,D+1,'sway',.7,8); y.do(q,dur=.3,emo='hurt',hpitch=10); s.prop(lambda c,t:knot(c,*bpx(y,'pel',(0,20,22))(t)[:2],64,t,pop(t,q,.4)),'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('2a1f70',.16*smooth((t-q)/.6))),'screen'); s.sfx(q,'dong_low',0); s.sfx(q+.05,'seat_creak',-4); [s.sfx(.2+.8*i,'heartbeat',2) for i in range(3)]
@shot('D06b','d06:eight-year-old-0.10')
def _(s):   # the same knot at eight
    s.plate('old_wide'); s.cx0=0; W0=s.T; D=s.dur; s.grade(sat=.62,sepia=.30); y=s.actor('tum8',(.1,.9,0),yaw=8,emo='sad',look=(0,-.8),pose='tummy',hpitch=9); y.sob(0,D+1); y.do(D-.75,dur=.4,look=(0,.1),hpitch=0,emo='cry'); s.prop(lambda c,t:knot(c,*bpx(y,'pel',(0,18,22))(t)[:2],s.ppm(.1,.9,.6)*.085,t,1),'mid'); s.fade(0,.18,.9,0,col='ffffff'); s.sfx(0,'timewarp',-6); s.sfx(.4,'heartbeat',2); s.sfx(1.3,'heartbeat',2); s.sfx(2.1,'heartbeat',2); s.prop(lambda c,t:c.drawPaint(sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1150,[skc('1a1040',0),skc('1a1040',.62)],[.45,1]))),'screen'); ap(s,0,.1,.9,.66,2.5); ap(s,.03,.1,.9,.70,3.3,dur=D)
