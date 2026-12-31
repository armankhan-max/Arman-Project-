import sys; sys.path.insert(0,'/root/cartoon/films/glass1b/shots')
from _pp import *
LY=dict(R=(13,-16,16,'open',0),L=(8,34,12,'flat',0),fRp=-50,fLp=-50)
def lying(s,X=.0,Y=.1,yaw=66,emo='hurt',rot=88,**k):
    """flat on the floor, cheek down, face to us. X = middle of her body"""
    y=s.actor('tum',(X,Y,0),yaw=yaw,emo=emo,order=k.pop('order',4),**k); y.do(-5,dur=.01,hyaw=-42,hpitch=-6,**LY); body(y,-5,rot,(X,Y,.20)); bshad(s,y,.72,.42); return y
def flop(y,s,hit,X,Y,dx=.42,A=.20):
    """slam, bounce, second bounce, slide"""
    n=20
    def C(u): # height of the middle of her body after the slam
        T1,T2=.30,.17
        if u<T1: q=u/T1; return .20+A*4*q*(1-q)
        if u<T1+T2: q=(u-T1)/T2; return .20+A*.26*4*q*(1-q)
        return .20
    def Rr(u): return 88+(9*math.sin(math.pi*u/.30) if u<.30 else -4*math.sin(math.pi*(u-.30)/.17) if u<.47 else 0)
    for i in range(n): u=(i+1)/n*.62; body(y,hit+.62*i/n,Rr(u),(X+dx*(1-math.exp(-4.2*u)),Y,C(u)),dur=.62/n,ease='lin')
    y.do(hit,dur=.05,squash=.16); y.do(hit+.06,dur=.16,squash=-.03); y.do(hit+.24,dur=.10,squash=0); y.do(hit+.30,dur=.04,squash=.07); y.do(hit+.36,dur=.12,squash=0)
    y.do(hit+.01,dur=.12,ease='out',fRf=-34,fRu=30,fRp=-60,fLf=-26,fLu=20,fLp=-60); y.do(hit+.15,dur=.18,ease='grav',fRf=0,fRu=0,fRp=-50,fLf=0,fLu=0,fLp=-50); y.do(hit+.33,dur=.08,ease='out',fRu=6,fLu=4); y.do(hit+.42,dur=.08,ease='grav',fRu=0,fLu=0)
@shot('B01',26.62)
def _(s):   # the floor comes up in slow motion, then the slam
    s.plate('oak_low'); vmshadow(s); W0=s.T; D=s.dur; hit=W0('b01:hit')+.05; X,Y=-.30,.05
    y=s.actor('tum',(X,Y,0),yaw=70,emo='scared',look='cam',order=4); y.do(-5,dur=.01,hyaw=-40,**LY); y.mcap=.9; y.do(-1,dur=.01,mopen=.75)
    n=20; C=lambda u:(lerp(-.78,X,u),Y,lerp(.86,.20,u**3.0)); [body(y,-.02+(hit+.02)*i/n,lerp(62,88,((i+1)/n)**1.2),C((i+1)/n),dur=(hit+.02)/n,ease='lin') for i in range(n)]; body(y,-3,62,C(0)); bshad(s,y,.74,.44)
    y.do(-1,dur=.01,fRf=-24,fRu=18,fLf=-12,fLu=8,R=(22,-16,30,'open',0),L=(10,22,36,'open',0),wind=1.8); y.do(hit-.22,dur=.2,R=(24,-14,24,'open',0),L=(8,34,12,'flat',0)); y.wob(0,hit,'fRf',5,2.); y.wob(0,hit,'fLf',6,1.7,2)
    flop(y,s,hit,X,Y,.40,.22); y.do(hit,dur=.04,emo='hurt',lid=1,mopen=.0,wind=0); y.do(hit+.05,dur=.2,hyaw=-46); y.do(hit+1.0,dur=.3,lid=.45); y.do(hit+.95,dur=.2,hroll=-4); y.tremble(hit+.7,D,.35)
    decal(s,X+.10,Y,lambda c,t:crackd(c,smooth((t-hit)/.12),11,78,12,1.5)); s.sfx(0,'whoosh_soft',4); s.sfx(.15,'heartbeat',3); s.sfx(hit-.12,'whoosh_fast',2); s.sfx(hit,'thump',12); s.sfx(hit+.01,'crack2',7); s.sfx(hit+.02,'dong_low',-4); s.sfx(hit+.30,'thump',3); s.sfx(hit+.36,'slide',-3); s.shake(hit,62,.7); s.shake(hit+.30,14,.25); flash(s,hit,.8,.10); impact(s,hit,(X+.30,Y,.10),300)
    def d(c,t):
        for i in range(5): x,yy,p=pk(s,X-.55+.32*i,Y,.03); dust(c,x,yy,t-hit-.02*abs(i-2),210,12,'f4f1fb',i+1)
        for i in range(2): x,yy,p=pk(s,X+.1+.3*i,Y,.05); chips(c,x,yy,t-hit,2.1,18,('efe6d6','a9cfc6','ffffff'),4+i)
        for i in range(4): x,yy,p=pk(s,X+.55+.10*i,Y,.02); dust(c,x,yy,t-hit-.36-.05*i,70,6,'f4f1fb',i+7)
    s.prop(d,'mid')
    # what she carried lands around her, one apple right on her head
    for k,A,v,t0,sp,sc in((lambda c,t:binderp(1)(c),(-.95,Y+.55,1.55),(-.2,-.05,0),hit-.10,120,1.1),(lambda c,t:bottle(1)(c),(.55,Y-.30,1.7),(.35,-.05,0),hit-.02,230,1.05),(lambda c,t:apple(c),(.75,Y+.2,1.9),(.55,.0,0),hit+.05,300,1.3)): fallp(s,k,A,v,t0,9.8,sp,z0=.05,sc=sc,b=.4,layer='mid')
    bk=hit+.80
    def bonk(c,t):
        hx,hy,p=bpx(y,'head',(-6,17,6))(min(max(t,.05),bk)); 
        if t<hit+.35: return
        u=t-bk
        if u<0: x=hx+30; yy=hy+4.9*p*-(u*u)*1.0
        else: x=hx+30+p*.62*u; yy=hy-p*1.9*u+4.9*p*u*u; gy=pk(s,.6,Y-.1,.05)[1]; yy=min(yy,gy)
        c.save(); c.translate(x,yy); c.rotate(-60+420*min(max(u,0),.62)); apple(c,s=p/100*1.35); c.restore(); PR.burst(c,hx+20,hy,u,r=90,n=8)
    s.prop(bonk,'mid'); s.sfx(bk,'pop',4); s.sfx(bk,'thump',-4); y.do(bk,dur=.05,hroll=7,squash=.03); y.do(bk+.07,dur=.25,hroll=0,squash=0); s.sfx(hit+.45,'clang',-6); s.sfx(hit+.42,'thump',-3); s.sfx(hit+.62,'thump',-5)
    for i in range(4): fallp(s,lambda c,t,i=i:paper(c,t*.6,i*1.7,1.),(-.7+.45*i,Y+.5-.2*i,1.5+.2*i),(.1*(-1)**i,-.1,.3),hit-.2+.1*i,1.3,40)
    cm(s,0,-.42,Y,.62,1.45,rot=6); cm(s,.02,-.20,Y,.48,1.65,dur=hit-.04,ease='in',rot=3); cm(s,hit,-.02,Y,.42,1.42,dur=.08,ease='out',rot=-2); cm(s,hit+.12,.14,Y,.40,2.0,dur=D-hit,ease='smooth',rot=0)
@shot('B02','b02-0.22')
def _(s):   # the yogurt cup, right in front of her nose
    s.plate('oak_low'); vmshadow(s); W0=s.T; D=s.dur; k=W0('b02:explodes')+.04; CX,CY=.62,-.45
    y=lying(s,-.35,.25,66,'worried',look=(.6,.9)); y.do(k-.5,dur=.4,look=(.9,.2),emo='scared'); y.do(k,dur=.06,lid=1,emo='hurt'); y.do(k+.5,dur=.2,lid=.35); y.do(k+.02,dur=.12,hroll=-8); y.do(k+.3,dur=.4,hroll=0); facesplat(s,y,k+.05,((-10,-3,5.6),(-15,4,3.),(-5,-12,3.2),(3,-15,2.))); 
    def z(t): return 1.62*(1-(clamp(t/k))**2.1)+.02
    def cup(c,t):
        if t>=k: return
        x,yy,p=pk(s,lerp(.10,CX,clamp(t/k)),CY,z(t)); c.translate(x,yy); c.rotate(lerp(-150,-352,clamp(t/k))); c.scale(p/100*1.75,p/100*1.75); c.translate(0,5); yogurt(1)(c)
        q=random.Random(2)
        for i in range(5): u=((t*1.9+i*.2)%1); c.drawCircle(q.uniform(-4,4),-12-13*u,2.2*(1-u)+.6,fill(INK)); c.drawCircle(q.uniform(-4,4),-12-13*u,1.7*(1-u)+.3,fill('ffe3ee'))
    decal(s,CX,CY,lambda c,t:c.drawOval(sk.Rect.MakeXYWH(-12,-12,24,24),fill(INK,.42*clamp(t/k),blur=2)),t1=k)
    decal(s,CX,CY,lambda c,t:splatd(c,(t-k)/.20,44,5)); decal(s,CX-.75,CY+.12,lambda c,t:splatd(c,(t-k-.14)/.16,13,8)); decal(s,CX+.72,CY+.3,lambda c,t:splatd(c,(t-k-.16)/.16,17,9)); s.prop(cup,'mid')
    q=random.Random(3); DR=[(q.uniform(0,6.28),q.uniform(.4,2.1),q.uniform(1.6,4.6),q.uniform(1.6,5.6)) for _ in range(64)]
    def drops(c,t):
        u=t-k
        if u<0: return
        for a,v,vz,r in DR:
            T=2*vz/9.8
            if u>T: continue
            X=CX+math.cos(a)*v*u; Y=CY+math.sin(a)*v*u*.7; z_=vz*u-4.9*u*u; x,yy,p=pk(s,X,Y,z_); rr=r*p/100; an=math.degrees(math.atan2(-(vz-9.8*u),math.cos(a)*v)); c.save(); c.translate(x,yy); c.rotate(an); c.scale(1.35,.85); c.drawCircle(0,0,rr+3,fill(INK)); c.drawCircle(0,0,rr,fill('ffe3ee')); c.drawCircle(-rr*.2,-rr*.25,rr*.5,fill('fff8fb')); c.restore()
        if u<.26: # crown of yogurt
            x,yy,p=pk(s,CX,CY,.02); e=math.sin(math.pi*clamp(u/.26)); pts=[]
            for i in range(17): a=math.pi*i/16; rr=p*(.12+.24*clamp(u/.12)); h_=p*(.34 if i%2 else .12)*e; pts.append((x-math.cos(a)*rr*1.0,yy-math.sin(a)*rr*.10-h_))
            pa=spline(pts+[(x+p*.18,yy+p*.04),(x-p*.18,yy+p*.04)],True,.12); c.drawPath(pa,stroke(INK,9)); c.drawPath(pa,fill('ffe3ee'))
    s.prop(drops,'mid')
    def cup2(c,t):
        u=t-k
        if u<0: return
        e=1-math.exp(-2.4*u); x,yy,p=pk(s,CX+.50*e,CY-.05,.06+.50*abs(math.sin(min(u*5,math.pi)))*(u<.63)); c.translate(x,yy); c.rotate(-352+90+560*e); c.scale(p/100*1.75,p/100*1.75); c.translate(0,5); yogurt(1,0,0)(c)
    s.prop(cup2,'mid'); lens(s,k+.06,3,8); s.sfx(k-.55,'whoosh_soft',0); s.sfx(k,'splat',9); s.sfx(k+.08,'splat',3); s.sfx(k+.2,'pop',0); s.sfx(k+.55,'clink',-6); s.shake(k,26,.4)
    cm(s,0,.25,-.2,.62,1.45); cm(s,.02,.25,-.2,.34,1.85,dur=k-.02,ease='in'); cm(s,k,.25,-.2,.42,1.5,dur=.10,ease='out'); cm(s,k+.2,.22,-.2,.34,2.15,dur=D-k-.2)
RB=(.86,1.02)
@shot('B03','b03-0.15')
def _(s):   # she skids sideways into the machine: ribs first
    s.plate('oak_side'); vmshadow(s); W0=s.T; k=W0('b03:slam')+.08; D=s.dur; Y=.98
    y=s.actor('tum',(-1.6,Y,0),yaw=30,emo='scared',look=(.8,0),order=3); y.mcap=.9; y.do(-1,dur=.01,R=(16,26,8,'open',0),L=(18,30,10,'open',0),mopen=.7,fRf=-14,fRu=10,fRp=-30,fLf=12,fLu=4)
    n=16; r=lambda u:lerp(-215,47,1-(1-u)**1.5); C=lambda u:(lerp(-1.35,.44,u**1.15),Y,.52+.16*math.sin(u*math.pi*2)*(1-u)); [body(y,-.1+(k+.1)*i/n,r((i+1)/n),C((i+1)/n),dur=(k+.1)/n,ease='lin') for i in range(n)]; body(y,-3,r(0),C(0)); bshad(s,y,.6,.36,t1=k+.9); y.do(0,dur=k,yaw=2)
    # ribs meet steel: the body folds round the corner, the feet swing on
    y.do(k-.01,dur=.05,squash=.12,emo='shock',mopen=.9,lid=0); y.do(k+.05,dur=.16,squash=0); y.do(k,dur=.09,ease='out',side=16,hroll=26,fLf=0,fRf=0,sway=5); body(y,k,30,(.50,Y,.55),dur=.09,ease='out'); y.do(k,dur=.09,fLu=12,fRu=17)
    y.do(k,dur=.10,R=(24,34,4,'open',0),L=(22,38,6,'claw',0)); y.do(k+.12,dur=.22,side=6,hroll=-14); body(y,k+.10,20,(.38,Y,.62),dur=.22); y.do(k+.12,dur=.12,emo='hurt',lid=1,mopen=.25); y.do(k+.3,dur=.2,fLu=0,fRu=0)
    y.do(k+.34,dur=.30,hroll=4,side=9); body(y,k+.34,17,(.46,Y,.56),dur=.30,ease='grav'); y.touch(k+.40,'L',lambda t:y.bone('chest',t,(12,-24,10)),.22,'claw'); y.touch(k+.45,'R',lambda t:y.bone('chest',t,(6,-29,15)),.25,'claw'); y.do(k+.6,dur=.5,crouch=.35,lean=10); y.tremble(k+.5,D,.8)
    s.sfx(0,'slide',4); s.sfx(0,'shoe_squeak',-3); s.sfx(k,'clang',6); s.sfx(k,'thump',11); s.sfx(k+.02,'dong_low',2); s.sfx(k+.35,'vending_drop',-1); s.shake(k,60,.65); rattle(s,k,26,1.3,2.8); flash(s,k,.8,.10); impact(s,k,(.90,.80,.72),330); speedl(s,0,k+.05,.9,(.1,1.4),1.3,X0=-2.4,X1=1.2)
    s.prop(lambda c,t:[dust(c,*pk(s,-1.5+.42*i,Y,.02)[:2],t-k*i/5,90,8,'f4f1fb',i) for i in range(6)],'back')
    cm(s,0,-.75,1.0,.55,1.25,rot=-5); cm(s,.02,.30,1.0,.52,1.32,dur=k,ease='in',rot=-3); cm(s,k,.55,1.0,.56,1.55,dur=.09,ease='out',rot=5); cm(s,k+.14,.50,1.0,.60,1.72,dur=D-k,rot=1)
def ribs(c,w,g=1.):
    """rib cage from the front, cm, origin = breastbone"""
    B='f4fbff'; o=2.6
    def bn(P_,W): p=limb(P_,W); c.drawPath(p,stroke('0b1746',o*2)); c.drawPath(p,fill(B)); 
    for i in range(9): R(c,-3.2,-30+i*9.2,6.4,7.2,2.,'dcecff',1.5)
    for i in range(7):
        y=-24+i*8.2; a=[13,18,21.5,23.5,24,22.5,19][i]
        for sg in(-1,1):
            q=w*math.exp(-((y-4)/15)**2) if sg>0 else 0; P_=[(sg*2.5,y-6),(sg*a*.62,y-7.5),(sg*a-q,y),(sg*a*.86-q*.8,y+7),(sg*a*.36,y+8.4)] if i<5 else [(sg*2.5,y-6),(sg*a*.62,y-7),(sg*a-q,y),(sg*a*.9-q*.8,y+5)]; bn(P_,[1.9,2.0,2.1,1.9,1.6][:len(P_)])
    R(c,-3.0,-31,6.0,38,3.,'ffffff',1.6)
    for sg in(-1,1): bn([(sg*2,-33),(sg*13,-37.5),(sg*24,-35.5),(sg*31,-38)],[2.4,2.0,2.1,2.8]); bn([(sg*33,-33),(sg*36,-10),(sg*34,8)] if sg<0 else [(33,-40),(41,-58),(47,-80)],[3.6,2.4,2.8])
    for i in range(3): R(c,-3.4,-48+i*5.2,6.8,4.2,1.8,'dcecff',1.5)
@shot('B03x','b03:metal-0.12')
def _(s):   # x-ray: it is the steel that gives way
    s.color_bg('10245e','081238'); W0=s.T; D=s.dur; k=W0('b03:corner'); s.vig=.3
    def bgx(c,t):
        for i in range(26): c.drawRect(sk.Rect.MakeXYWH(-40,i*48+((t*60)%48),2400,2),fill('7fb4ff',.08))
        for i in range(12): c.drawCircle(PW*.40,PH*.52,150+i*120+((t*260)%120),stroke('8fd0ff',5,.13*max(0,1-i/11)))
    s.prop(bgx,'back')
    P_=lambda t:1.0*math.exp(-3.0*(t-k))*math.cos(24*(t-k)) if t>k else 0.
    X=lambda t:(lerp(700,1085,clamp(t/k)**2) if t<k else 1105-30*(1-math.exp(-5*(t-k)))+20*P_(t))
    def bod(c,t):
        c.save(); c.translate(X(t),PH*.55+6*math.sin(t*3)); c.rotate(7+3*P_(t)); c.scale(10.4,10.4); sil=spline([(-9,-58),(-10,-45),(-34,-39),(-42,-26),(-40,6),(-31,10),(-29,-14),(-27,14),(-28,44),(28,44),(27,14),(28,-10),(27,-26),(37,-44),(54,-84),(42,-86),(27,-46),(10,-46),(9,-58)],True,.13); c.drawPath(sil,fill('9ccaff',.22)); c.drawPath(sil,stroke('bfe0ff',1.0,.8))
        hd=sk.Path(); hd.addCircle(0,-78,27); c.drawPath(hd,fill('9ccaff',.22)); c.drawPath(hd,stroke('bfe0ff',1.0,.8)); w=(5.0*math.exp(-9*(t-k)) if t>k else 0)+.7*P_(t); ribs(c,max(-1,w)); c.restore()
    s.prop(bod,'back')
    dn=lambda t:smooth((t-k)/.09)
    def st(c,t): # machine corner, bends round her side
        x0=1262; d=dn(t)*(128+10*P_(t)); y0=PH*.55; pts=[(x0,-60),(x0,y0-330)]+[(x0+d*math.exp(-(yy/150.)**2)+dn(t)*9*math.sin(yy*.045),y0+yy) for yy in range(-270,300,45)]+[(x0,y0+350),(x0,PH+60)]; e=spline(pts,False,.15); q=sk.Path(e); q.lineTo(PW+80,PH+60); q.lineTo(PW+80,-60); q.close(); c.drawPath(q,fill('c43a4e')); c.save(); c.clipPath(q,sk.ClipOp.kIntersect,True); c.drawRect(sk.Rect.MakeXYWH(x0+300,-60,1400,PH+200),fill('9c2740')); c.drawPath(e,stroke('e9f0ff',90)); c.drawPath(e,stroke('aab6d8',34)); c.restore(); c.drawPath(e,stroke(INK,16)); g=sk.Path(e); g.offset(24,0); c.drawPath(g,stroke('ffffff',7,.9))
        for i,(yy,l) in enumerate(((-150,150),(-60,230),(40,210),(140,140))): u=dn(t-.02*i); c.drawPath(spline([(x0+130,y0+yy),(x0+130+l*.5*u,y0+yy*1.2-14),(x0+130+l*u,y0+yy*1.5)],False),stroke(INK,8)) if u>.05 else None
    s.prop(st,'back')
    def bo(c,t):
        u=t-k; x,y=1215,PH*.55; PR.burst(c,x,y,u,r=430,n=18,col='ffffff'); PR.burst(c,x,y,u-.03,r=300,n=14,col='ffd95a'); chips(c,x,y,u,3.0,18,('ffd95a','e9f0ff','c43a4e'),4)
        for i in range(3):
            v=(u-i*.12)/.55
            if 0<v<1: c.drawCircle(x,y,120+760*v,stroke('8fd0ff',16*(1-v)+2,.8*(1-v)))
    s.prop(bo,'mid'); s.sfx(0,'record_scratch',-12) if False else None; s.sfx(0,'whoosh_soft',2); s.sfx(k,'clang',4); s.sfx(k,'thump',8); s.sfx(k+.1,'crinkle_100',0); s.sfx(k+.25,'heartbeat',4); s.shake(k,40,.5); flash(s,0,.9,.12,'bfe0ff'); flash(s,k,.7,.10)
    s.hand=1.2; s.cam(0,.50,.52,1.06); s.cam(.01,.52,.50,1.16,dur=k,ease='in'); s.cam(k,.55,.52,1.32,dur=.08,ease='out',rot=2); s.cam(k+.1,.54,.52,1.20,dur=D-k,rot=0)
def slumped(s,X=.62,Y=1.12,yaw=10,emo='hurt',**k):
    """sitting on the floor with her side against the machine, holding her ribs"""
    y=s.actor('tum',(X,Y,0),yaw=yaw,sit=.10,sitting=1,emo=emo,order=3,**k); floorsit(y,-9,fwd=22,fside=9,lean=9); y.do(-5,dur=.01,side=7,hroll=5); y.touch(-5,'L',lambda t:y.bone('chest',t,(12,-24,10)),.01,'claw'); y.touch(-5,'R',lambda t:y.bone('chest',t,(5,-29,16)),.01,'claw'); return y
@shot('B04','b04-0.3')
def _(s):   # every bit of air leaves at once
    s.plate('oak_side',blur=1.5); vmshadow(s); W0=s.T; D=s.dur; k=W0('b04:breath')+.06; y=slumped(s,.50,.98,8,'hurt',look=(.1,-.4)); y.mcap=1.
    y.do(.35,dur=.3,emo='worried'); y.do(k-.38,dur=.32,sh=9,lean=-3,emo='shock',look='cam',hpitch=-10,mopen=.35); y.do(k,dur=.08,ease='out',lean=26,sh=-3,hpitch=12,mopen=1.0,mw=.62,smile=0,squash=.05); y.do(k+.1,dur=.3,squash=0); y.do(k+.55,dur=.3,lean=17,hpitch=2,emo='scared',mopen=.55,mw=.55)
    for i,t in enumerate((k+.85,k+1.22,k+1.55)): y.do(t,dur=.10,ease='out',sh=11,lean=10,mopen=.25,hpitch=-7); y.do(t+.14,dur=.18,sh=3,lean=16,mopen=.7,hpitch=3); s.sfx(t,'breath',-3-i)
    y.do(k+.7,look='cam',dur=.2); y.tremble(k,D,.7); s.sfx(k,'breath',9); s.sfx(k,'whoosh_soft',6); s.sfx(k,'thump',4); [s.sfx(k+.25+.62*i,'heartbeat',4) for i in range(4)]; s.shake(k,18,.4)
    q=random.Random(2); PF=[(q.uniform(0,.42),q.uniform(-.42,.34),q.uniform(.7,2.0),q.uniform(.035,.095)) for _ in range(30)]; m0=[None]
    def puff(c,t):
        if t<k: return
        if m0[0] is None: m0[0]=bpx(y,'head',(-4,-8,20))(k+.09)
        mx,my,p=m0[0]; A=[]
        for d,a,v,r in PF:
            u=t-k-d
            if 0<u<1.5: e=1-math.exp(-2.7*u); A.append((mx-p*v*e*math.cos(a)*.62,my+p*v*e*(math.sin(a)*.55+.10)-p*.16*u*u,p*r*(.45+1.1*e)*clamp(u*9)*(1-smooth((u-.75)/.75))))
        for x,yy,r_ in A: c.drawCircle(x,yy,r_+7,fill('9a92e0'))
        for x,yy,r_ in A: c.drawCircle(x,yy,r_,fill('e4e1ff'))
        for x,yy,r_ in A: c.drawCircle(x-r_*.14,yy-r_*.18,r_*.76,fill('ffffff'))
    s.prop(puff,'mid'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1050,[skc('24126b',0),skc('24126b',0),skc('24126b',.62*smooth((t-k)/.4)*(.75+.25*math.sin((t-k)*10)))],[0,.45,1]))),'screen')
    cm(s,0,.45,1.0,.50,1.9); cm(s,.02,.42,1.0,.58,2.25,dur=k-.05); cm(s,k,.36,1.0,.56,1.95,dur=.10,ease='out'); cm(s,k+.15,.44,1.0,.62,2.55,dur=D-k)
@shot('B05','b05-0.25')
def _(s):   # Chloe from the floor
    s.plate('oak_up',blur=1.0); W0=s.T; D=s.dur; so=W0('b05:sorry'); g=W0('b05:Glass'); d=W0("b05:didn't"); dn=W0('b05:down')
    c=s.actor('chloe',px=(1130,2260),ppm=1240,yaw=-14,emo='wow',look=(-.1,-.5),order=5); c.do(-1,dur=.01,rot=26,pose='hidemouth'); c.do(.0,dur=.42,ease='back',rot=0); c.do(so-.05,dur=.22,pose='shrug',emo='smug',hroll=9); c.do(g-.05,dur=.2,lean=17,hroll=-8,emo='grin',R=(4,2,36,'point',0)); c.do(g,dur=.25,rot=-4); c.wob(g,g+.8,'hpitch',5,2.2); c.do(d-.02,dur=.25,rot=2,R=(8,14,20,'flat',-20),L=(20,6,12,'open',0),emo='wow',hroll=7); c.do(dn,dur=.2,R=(6,-6,34,'point',30),emo='smug',lean=20,look=(-.1,-.9)); c.do(dn+.5,dur=.2,pose='hips',emo='laugh',lean=4,hroll=-5); c.laugh(dn+.5,D,1.5)
    for nm,x,t0,r0,sz in(('sienna',420,.55,-24,1000),): n=s.actor(nm,px=(x,2130),ppm=sz,yaw=24,emo='smug',look=(.4,-.5),order=2); n.do(-1,dur=.01,rot=r0-14); n.do(t0,dur=.45,ease='back',rot=-6); n.do(dn+.55,emo='laugh',dur=.2); n.laugh(dn+.6,D,1.2)
    s.sfx(0,'whoosh_soft',0); s.sfx(dn+.5,'crowd_laugh',-6); s.hand=1.4; s.cam(0,.47,.40,1.08,rot=-2); s.cam(.02,.50,.43,1.20,dur=D,ease='lin',rot=2)
