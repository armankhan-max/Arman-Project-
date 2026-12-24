from zero import *
@shot('G01','g01-0.5')
def _(s): pl(s,'suds_win'); a=act(s,'walt','l',yaw=-52,emo='determined',pose='work'); a.hold(0,'R',wrench); fr(s,a,1.8,1.7); s.sfx(.1,'ratchet',-8)
@shot('G02',"g01:nine-0.25")
def _(s): pl(s,'suds_mid'); a=act(s,'walt',(-.6,3.4,0),yaw=-40,emo='determined',pose='work',look='down',crouch=.2,lean=12); a.hold(0,'R',wrench); s.cam(0,.4,.6,1.5); s.cam(0,.5,.6,1.5,dur=s.dur); a.walk("g01:eleven-0.35","g01:eleven+0.25",(1.2,3.4,0),run=True,turn=30); s.sfx(.1,'ratchet',-8); s.sfx("g01:eleven-0.2",'whoosh',-10)
@shot('G03',"g01:sign-0.35")
def _(s): pl(s,'walk_night'); T=s.T("g01:sign+0.1"); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('ffd98a',.18*(1 if t>T+.25 else (int(t*18)%2)*(t>T)))),'back'); s.cam(0,.5,.28,1.8); s.cam(0,.5,.28,1.95,dur=s.dur); s.sfx(T,'bulb_on',-4)
@shot('G04',"g01:clock-0.3")
def _(s): pl(s,'suds_cu'); a=act(s,'walt','m',yaw=0,emo='proud',pose='holdboth',look='cam'); a.hold(0,'R',lambda c,ac,h,an:(c.translate(8,-6),clock(c,ac,h,an,True,.95))); fr(s,a,1.45,1.35); s.sfx(.1,'ding',-10)
@shot("G05","g01:And#4-0.1")
def _(s): pl(s,'suds_wide'); a=act(s,'walt','m',yaw=0,emo='nervous',pose='rest',look=(-.9,0)); a.do(.8,look=(.9,0)); a.do("g01:for",emo='worried',look='down',R=(-10,-24,28,'grip',0),L=(-12,-24,28,'pinch',0)); a.wob("g01:for",9,'handR0' if 0 else 'sway',1.,3); a.do("g01:dangerous-0.2",look='cam',emo='frozen'); fr(s,a,2.1,1.3,dy=.02); s.sfx("g01:dangerous",'tick',-8)
@shot('G06','g02-0.5')
def _(s): pl(s,'walk_wide'); a=act(s,'waltc',(1.7,1.7,0),yaw=-60,emo='determined',pose='holdlow'); a.walk(0,2.6,'w',turn=0); s.cam(0,.44,.52,1.12); s.cam(0,.42,.56,1.35,dur=s.dur); s.prop(snow(60)); s.sfx(.1,'doorbell',-12); s.sfx(2.2,'clunk',-8)
@shot('G07',"g02:cardboard-0.9")
def _(s): # writing the sign (drawn icons, no words)
    pl(s,'walk_sign'); s.meta; T=s.T("g02:Broken-0.2"); q=s.meta['card']; x0=max(120,q[0][0]); 
    def f(c,t):
        c.save(); c.translate(1010-290*0,820); u=clamp((t-T)/.5); m=stroke('5a2a1a',13)
        cx=150; P=sk.Path(); P.addRoundRect(sk.Rect.MakeXYWH(-560,-120,300,220),30,30); P.addCircle(-470,-10,56); P.moveTo(-370,-60); P.lineTo(-300,-60); P.moveTo(-370,-10); P.lineTo(-300,-10); P.moveTo(-540,-120); P.lineTo(-440,-200); P.moveTo(-250,-150); P.lineTo(-200,-190); P.moveTo(-240,-60); P.lineTo(-170,-60)
        P.moveTo(-60,-30); P.lineTo(60,-30); P.moveTo(20,-80); P.lineTo(70,-30); P.lineTo(20,20)
        P.addPath(heartp(330,-10,130))
        L=sk.PathMeasure(P,False); acc=[]; 
        while True:
            acc.append(L.getLength()); 
            if not L.nextContour(): break
        tot=sum(acc)*clamp((t-T)/(s.dur-T-.9)); L=sk.PathMeasure(P,False)
        for l in acc:
            if tot<=0: break
            d=sk.Path(); L.getSegment(0,min(l,tot),d,True); c.drawPath(d,m); e=L.getPosTan(min(l,tot)); tot-=l; L.nextContour(); f.tip=(1010+e[0].x(),820+e[0].y()) if e and hasattr(e[0],'x') else f.tip
        c.restore()
    f.tip=(450,700); s.prop(f,'mid'); s.cam(0,.46,.62,1.15); s.cam(0,.46,.62,1.25,dur=s.dur)
    def pen(c,t):
        if t<s.dur-.8: x,y=f.tip; c.save(); c.translate(x,y); ol(c,limb([(40,-60),(150,40),(420,330)],[52,64,100]),SKIN,7); c.rotate(28); c.scale(9,9); c.translate(0,9); pencil(c); c.restore()
    s.prop(pen,'front'); s.sfx(max(0,T),'pen',-6); s.sfx(T+1.2,'pen',-6)
@shot('G08','g03-0.4')
def _(s): pl(s,'walk_table'); a=act(s,'waltc','w',yaw=0,emo='nervous',pose='clasp',look=(-.9,0)); a.do(1.2,look=(.9,0)); a.do("g03:nobody",emo='tired'); s.prop(snow(60)); s.cam(0,.42,.5,1.05); s.cam(0,.42,.52,1.2,dur=s.dur); breath(a)
@shot('G09',"g03:second-0.4")
def _(s): pl(s,'walk_table'); a=act(s,'waltc','w',yaw=16,emo='tired',pose='clasp',look='down'); T=s.T("g03:pigeon-0.4"); a.do(T+.1,emo='dry',look=(.8,-.4)); a.do(T+.9,look='cam'); P2(s,lambda t:lerp(2100,1130,smooth((t-T+.5)/.5)),lambda t:lerp(500,985,smooth((t-T+.5)/.5)),5.6,lambda c,t:pigeon(c,t=t)); s.prop(snow(60)); s.cam(0,.44,.56,1.45); s.cam(0,.44,.56,1.6,dur=s.dur); s.sfx(T-.4,'flap',-6); s.sfx(T+.4,'coo',-4)
@shot('G10','g04-0.35')
def _(s): # shade in the shop window
    pl(s,'walk_cu',grade=dict(sat=.7,tint=(.8,.8,1.02))); h=act(s,'shade',px=(1660,1520),ppm=600,yaw=-30,emo='disgust',pose='crossed',alpha=.0); h.do(0,alpha=.82,dur=.4); a=act(s,'waltc',px=(860,1540),ppm=600,yaw=30,emo='sad',pose='clasp',look='down'); a.do("g04:embarrassing",emo='ashamed'); s.cam(0,.5,.46,1.12); s.cam(0,.52,.44,1.25,dur=s.dur); s.sfx(0,'dread',-10)
@shot('G11','g05-0.6')
def _(s): pl(s,'walk_cu_c'); b=act(s,'alvac','m',yaw=-26,emo='shy',pose='holdboth',look=(-.6,0)); b.hold(0,'R',lambda c,*k:(c.translate(8,-7),radio(c,s=.95))); b.do("g05:husband's",emo='sad',look='down'); b.do("g05:talk",emo='hurt',look=(-.6,0)); fr(s,b,1.45,1.25)
@shot('G12','g06-0.3')
def _(s): pl(s,'walk_table'); a=act(s,'waltc','w',yaw=38,emo='warm',pose='rest',look='alvac'); b=act(s,'alvac','fr' if 0 else (.95,.9,0),yaw=-42,emo='gentle',pose='hug' if 0 else 'holdboth',look='down'); b.hold(0,'R',lambda c,*k:(c.translate(6,-9),radio(c,s=.9))); s.cam(0,.46,.52,1.1); s.cam(0,.5,.52,1.25,dur=s.dur); s.prop(snow(60))
@shot('G13',"g06:way-0.25")
def _(s): pl(s,'walk_cu'); a=act(s,'waltc','m',yaw=10,emo='hurt',pose='rest',look='down'); a.do("g06:hat",look='cam',emo='gentle'); fr(s,a,1.15,1.05)
@shot('G14','g07-0.3')
def _(s):
    pl(s,'walk_sign',blur=8); T=s.T("g07:You-0.1"); P2(s,1152,760,lambda t:28,lambda c,t:radio(c)); 
    P2(s,lambda t:lerp(1750,1330,smooth((t-T)/.5)),lambda t:lerp(560,760,smooth((t-T)/.5)),lambda t:lerp(24,9,smooth((t-T)/.5)) if t<T+.55 else .001,lambda c,t:fuse(c),rot=-20); s.cam(0,.5,.54,1.1); s.cam(0,.5,.56,1.3,dur=s.dur); s.sfx(T+.5,'clunk',-6)
@shot('G15',"g07:turn-0.3")
def _(s):
    pl(s,'walk_sign',blur=8); T=s.T("g07:And-0.05"); P2(s,1152,760,lambda t:32+.5*math.sin(t*9)*(t>T),lambda c,t:radio(c,lit=smooth((t-T)/.4))); s.prop(lambda c,t:vol(c,1660,700,t,s=1.4) if t>T else None); s.prop(notes_(1500,560,2.0,8),'front',T); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('ffb95a',.22*smooth((t-T)/.6))),'mid'); s.cam(0,.5,.55,1.25); s.cam(0,.5,.52,1.08,dur=s.dur); s.sfx(.1,'click',-4); s.sfx(T-.2,'radio_on',-6)
@shot('G16',"g07:same-0.15")
def _(s): pl(s,'walk_cu_c'); b=act(s,'alvac','m',yaw=-15,emo='wow',pose='hidemouth',look='down'); b.do(.7,emo='happycry'); fr(s,b,1.2,1.05); s.prop(notes_(700,900,1.6,6),'front')
@shot('G17','g08-0.35')
def _(s): pl(s,'walk_table'); a=act(s,'waltc','w',yaw=38,emo='warm',pose='rest',look='alvac'); b=act(s,'alvac',(.95,.9,0),yaw=-42,emo='happycry',pose='reach'); b.do(.8,pose='holdboth'); b.hold(.8,'R',lambda c,*k:(c.translate(6,-9),radio(c,s=.9,lit=1))); b.do(1.4,emo='closed',hroll=8); s.cam(0,.48,.52,1.15); s.cam(0,.5,.52,1.3,dur=s.dur); s.prop(snow(60))
@shot('G18',"g08:And-0.1")
def _(s):
    pl(s,'walk_wide',grade=dict(tint=(1.08,1.,.9))); a=act(s,'waltc','w',yaw=30,emo='happy',pose='chest',look='alvac'); b=act(s,'alvac',(1.35,-.6,0),yaw=0,emo='closed',pose='holdboth'); b.hold(0,'R',lambda c,*k:(c.translate(6,-9),radio(c,s=.9,lit=1))); b.wob(0,20,'yaw',62,.24); b.wob(0,20,'sway',3.4,.48); b.wob(0,20,'bob',1.4,.96); b.wob(0,20,'hroll',7,.24)
    s.prop(notes_(1500,820,1.4,9),'front'); s.prop(snow(120)); s.cam(0,.55,.6,1.35); s.cam(0,.56,.6,1.6,dur=s.dur,ease='lin')
@shot('G19','g09-0.3')
def _(s): pl(s,'walk_cu',grade=dict(tint=(1.05,1.,.92))); a=act(s,'waltc','m',yaw=18,emo='wow',pose='chest',look=(.7,0)); a.do("g09:get",emo='hurt',look='cam'); fr(s,a,1.35,1.1)
@shot('G20',"g09:All-0.12")
def _(s):
    pl(s,'porch_wide',grade=dict(sepia=.35)); w=act(s,'waltw','deck',yaw=10,emo='warm',pose='rest'); C=crowd(s,[(-1.9,-.9,0),(-.75,-1.25,0),(.6,-1.2,0),(1.8,-.9,0)],31,items=[lambda c,*k:(c.translate(8,-5),radio(c,s=.7)),lambda c,*k:(c.translate(8,-4),toaster(c)),doll,lambda c,*k:(c.translate(8,-7),clock(c))],yaw=lambda i:170 if i in(1,2) else(150,0,0,-150)[i]); s.push(1.05,1.2,.5,.55)
@shot('G21',"g09:Nobody-0.15")
def _(s): pl(s,'shop_bench'); a=act(s,'waltw','pop',yaw=0,emo='gentle',pose='holdboth',look='down'); a.hold(0,'R',lambda c,*k:(c.translate(8,-7),radio(c))); fr(s,a,1.7,1.5); s.grade(sepia=.3)
@shot('G22',"g09:They-0.15")
def _(s): # each of them stands with somebody they missed
    s.color_bg('2a2458','6a4a80'); L=[(520,41),(1152,44),(1790,47)]; I=[lambda c,*k:(c.translate(8,-7),radio(c,s=.9,lit=1)),doll,lambda c,*k:(c.translate(8,-7),clock(c))]
    for i,(x,sd) in enumerate(L):
        g=s.actor(f'gh{i}',px=(x+150,1235),ppm=395,cast=crowd_look(sd+20),yaw=-28,emo='happy',alpha=0,look=f'q{i}',pose='rest'); g.do(.5+.5*i,alpha=.55,dur=.7); glow(g,1.15)
        q=s.actor(f'q{i}',px=(x-110,1260),ppm=400,cast=crowd_look(sd),yaw=24,emo='sad',pose='holdboth',look='down'); q.hold(0,'R',I[i]); q.do(.9+.5*i,emo='happycry',look=f'gh{i}')
    s.push(1.02,1.12); s.sfx(.5,'sparkle',-8)
def line(s,n,seed=88,items=None,spread=1.):
    IT=[None,lambda c,*k:(c.translate(8,-9),lampp(c)),doll,lambda c,*k:(c.translate(8,-6),toaster(c)),None,lambda c,*k:(c.translate(8,-7),clock(c)),lambda c,*k:(c.translate(8,-7),radio(c,s=.8)),lambda c,*k:(c.translate(6,-6),laptop(c,s=.8))]
    return crowd(s,[f'q{i}' for i in range(n)],seed,items=[IT[i%8] for i in range(n)],yaw=lambda i:(-60,-40,-72)[i%3])
@shot('G23','g10-0.35')
def _(s): pl(s,'walk_line'); line(s,6); s.prop(snow(80)); s.cam(0,.4,.5,1.1); s.cam(0,.45,.5,1.15,dur=s.dur); s.sfx(0,'crowd',-14)
@shot('G24',"g10:Then-0.12")
def _(s): pl(s,'walk_line'); A=line(s,12,88); s.prop(snow(80)); s.cam(0,.45,.5,1.3); s.cam(0,.5,.5,1.05,dur=s.dur); A[2].jump(.5); A[5].jump(.9); s.sfx(0,'crowd',-8)
@shot('G25',"g10:lamp-0.35")
def _(s): pl(s,'walk_cu_c'); q=act(s,'l1','m',cast=crowd_look(71),yaw=-10,emo='happy',pose='holdboth'); q.look.scarf='3f8fb0'; q.hold(0,'R',lambda c,*k:(c.translate(0,-13),lampp(c,on=1,s=1.15))); q.do(0,R=(17,-12,20,'grip',0),dur=.02); fr(s,q,1.2,1.12); s.sfx(.1,'pop',-10)
@shot('G26',"g10:doll-0.3")
def _(s): pl(s,'walk_cu_c'); q=act(s,'theo','m',yaw=-14,emo='worried',pose='holdboth',speaker='-'); q.look.scarf='e8b23a'; q.hold(0,'R',lambda c,*k:(c.translate(0,-13),c.scale(1.35,1.35),doll(c))); q.do(0,R=(16,-12,20,'grip',0),dur=.02); fr(s,q,1.2,1.12); s.sfx(.1,'pop',-10)
@shot('G27',"g10:tuba-0.3")
def _(s): pl(s,'walk_cu_c'); q=act(s,'l3','m',cast=crowd_look(76),yaw=-10,emo='proud',pose='holdboth'); q.look.scarf='c8432f'; q.hold(0,'R',lambda c,*k:(c.translate(6,-8),tuba(c,s=1.25))); fr(s,q,1.2,1.12); s.sfx(.1,'tuba',-4)
@shot('G28',"g10:And-0.12")
def _(s): pl(s,'walk_cu_c'); m=act(s,'marcusc','m',yaw=-22,emo='worried',pose='holdboth',look='down'); m.hold(0,'R',lambda c,*k:(c.translate(8,-5),laptop(c))); m.do("g10:dead",emo='sad',look=(-.6,0)); m.do("g10:no#1",emo='shy'); fr(s,m,1.45,1.3)
@shot('G29','g11-0.3')
def _(s): pl(s,'walk_table'); a=act(s,'waltc','w',yaw=35,emo='curious',pose='rest',look='marcusc'); m=act(s,'marcusc',(.95,.95,0),yaw=-40,emo='curious',pose='holdboth',look='waltc'); m.hold(0,'R',lambda c,*k:(c.translate(8,-5),laptop(c))); a.do('g12-0.1',emo='determined',pose='hips'); a.do("g12:What",emo='curious',pose='chin',look='down',lean=9); s.cam(0,.5,.5,1.25); s.cam(0,.5,.5,1.4,dur=s.dur); s.prop(snow(60))
@shot('G30','g13-0.3')
def _(s): pl(s,'suds_cu_r'); w=act(s,'walt',px=(1560,1540),ppm=580,yaw=-30,emo='shock',pose='chin',look='down',speaker='-'); m=act(s,'marcus',px=(700,1540),ppm=580,yaw=30,emo='happy',pose='pointR',speaker='-'); P2(s,1130,1120,17,lambda c,t:laptop(c,on=1)); w.wob(.4,9,'hpitch',4,1.3); s.cam(0,.49,.52,1.08); s.cam(0,.49,.53,1.2,dur=s.dur); s.sfx(.3,'keys',-12)
@shot('G31',"g13:And-0.12")
def _(s):
    pl(s,'suds_cu'); w=act(s,'walt',px=(760,1500),ppm=560,yaw=30,emo='proud',pose='rest',look='marcus',speaker='-'); m=act(s,'marcus',px=(1420,1500),ppm=560,yaw=-15,emo='determined',pose='work',look='down',speaker='-'); m.hold(0,'R',solder)
    def smoke(c,t):
        x,y=m.point('handR',t); [c.drawCircle(x-30+18*math.sin(t*2+i),y-80-((t*110+i*60)%240),10+((t*110+i*60)%240)*.09,fill('ffffff',.4*(1-((t*110+i*60)%240)/240))) for i in range(4)]
    s.prop(smoke,'front'); s.cam(0,.48,.52,1.15); s.cam(0,.48,.52,1.28,dur=s.dur); s.sfx(.2,'sizzle',-10)
@shot('G32',"g13:He's-0.12")
def _(s): pl(s,'suds_mid'); m=act(s,'marcus',(1.0,3.2,0),yaw=-12,emo='smug',pose='crossed',look='cam',speaker='-'); w=act(s,'walt',(-.2,3.2,0),yaw=12,emo='smug',pose='crossed',look='cam',speaker='-'); T=s.T("g13:Put-0.1"); m.do(T,look='walt',emo='happy',R=(-20,6,26,'fist',0)); w.do(T,look='marcus',emo='happy',L=(-20,6,26,'fist',0)); fr(s,[w,m],1.75,1.5); s.sfx(T+.3,'pop',-6)
@shot('G33','g14-0.4')
def _(s): pl(s,'work_lib'); a=act(s,'walt','seat',sit=.0,yaw=16,emo='suspicious',pose='chin',look='cam'); s.cam(0,.33,.55,1.5); s.cam(0,.33,.55,1.7,dur=s.dur); a.do("g14:scientists",emo='curious')
def brain(c,s_,cols,t):
    c.save(); c.scale(s_,s_); p=ov(-31,-27,31,13)
    for i in range(15): a=i/15*6.283; p=sk.Op(p,ov(27*math.cos(a)-9,-7+18*math.sin(a)-9,27*math.cos(a)+9,-7+18*math.sin(a)+9),sk.PathOp.kUnion_PathOp)
    ol(c,limb([(8,8),(14,20)],[9,7]),'e88aa8',2); ol(c,p,'f0a0b8',2); c.save(); c.clipPath(p,sk.ClipOp.kIntersect,True)
    for (x,y,r),(col,a) in zip(((-18,-12,17),(4,-18,17),(20,-4,16),(-2,4,16)),cols): c.drawCircle(x,y,r,fill(col,a(t)))
    c.restore()
    for q in(((-24,-10),(-14,-14),(-12,-4),(-20,2)),((-6,-24),(-2,-14),(8,-16),(10,-8)),((16,-18),(22,-12),(16,-4),(24,2)),((-8,2),(2,-2),(8,6))): c.drawPath(spline(list(q),False),stroke(INK,1.6,.7))
    c.restore()
@shot('G34',"g14:thousands-0.4")
def _(s):
    s.color_bg('24407a','4a6ab8'); T=s.T("g14:different-0.2"); C=['ffd23a','4fd0a0','6ab0ff','ff7a5a']; s.prop(lambda c,t:(c.save(),c.translate(1152,640+10*math.sin(t*1.6)),brain(c,15,[(k,(lambda i:lambda t:.9*clamp((t-T-.35*i)/.25)*(.75+.25*math.sin(t*4+i)))(i)) for i,k in enumerate(C)],t),c.restore()),'back'); s.push(1.02,1.14); [s.sfx(T+.35*i,'pop',-10) for i in range(4)]
@shot('G35',"g14:Speed-0.15")
def _(s): s.color_bg('e2652a','f4b04a'); m=act(s,'marcus',px=(300,1240),ppm=460,yaw=75,emo='determined',pose='run',speaker='-'); m.root=lambda t:(-100+1500*t,1240,460,.1); s.prop(lambda c,t:[c.drawLine(PW-(t*3600+i*397)%3000,260+i*83,PW-(t*3600+i*397)%3000+420,260+i*83,stroke('ffffff',9,.55)) for i in range(12)],'back'); m.wob(0,9,'bob',5,3.2); m.wob(0,9,'lean',4,3.2); m.do(0,lean=16,dur=.01); s.sfx(.1,'whoosh',-4); s.cam(0,.5,.55,1.04)
@shot('G36',"g14:But#1-0.12")
def _(s): # the tower of books keeps growing
    s.color_bg('3a2f6a','7a4a7a'); R=random.Random(8); C=['c8432f','3f7fb0','e8b23a','4f9a7a','8a5ac0','e2652a']; H=62; B=[(R.uniform(-26,26),R.uniform(330,430),C[i%6]) for i in range(24)]; n=lambda t:3+max(0,(t-.3))*3.0
    def f(c,t):
        N=n(t)
        for i,(dx,w,col) in enumerate(B):
            u=clamp(N-i); 
            if u<=0: break
            y=1230-(i+1)*H; dx+=(1-smooth(u))*(1 if i%2 else -1)*1500; p=bx(1152+dx-w/2,y,w,H,8); ol(c,p,col,7); c.drawRect(sk.Rect.MakeXYWH(1152+dx-w/2+30,y+6,18,H-12),fill('ffffff',.35)); c.drawRect(sk.Rect.MakeXYWH(1152+dx+w/2-60,y+6,10,H-12),fill('ffffff',.35))
    s.prop(f,'back'); a=act(s,'walt',px=(1152,1000),ppm=360,yaw=10,emo='wow',pose='wide',speaker='-'); a.root=lambda t:(1152,1230-min(24,math.floor(n(t))+smooth(clamp((n(t)%1)*2.2)))*H+4,360,.1); a.wob(0,9,'sway',2,.7); a.do("g14:still",emo='grin',pose='cheer')
    s.cam(0,.5,.62,1.5); s.cam(0,.5,.44,1.0 if 0 else 1.04,dur=s.dur); [s.sfx(.4+.45*i,'book',-10) for i in range(9)]
@shot('G37','g15-0.35')
def _(s): pl(s,'suds_cu'); a=act(s,'walt','m',yaw=0,emo='dry',pose='rest',look='cam'); a.do("g15:You've",emo='smug',R=(20,34,8,'point',0),L=(5,-43,5,'relax',0)); fr(s,a,1.3,1.15)
@shot('G38',"g15:It-0.15")
def _(s): pl(s,'work_lib'); a=act(s,'walt',(198.9,2.5,0),yaw=70,emo='curious',pose='chin',look=(.3,.6)); a.walk(0,s.dur-.9,(200.7,2.5,0),turn=10); a.do(s.dur-.8,emo='proud',pose='showR',look='cam'); a.hold(s.dur-.8,'R',lambda c,*k:rr(c,-7,-20,14,18,1,'c8432f',1.4)); s.cam(0,.38,.5,1.35); s.cam(0,.55,.5,1.35,dur=s.dur); s.sfx(0,'steps',-14); s.sfx(s.dur-.8,'ding',-8)
