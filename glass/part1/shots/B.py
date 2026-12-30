import sys; sys.path.insert(0,'/root/cartoon/films/glass/shots')
from _pp import *
FACE_AT=(.40,.55)   # where she lies, world
@shot('B01',26.62)
def _(s):   # impact
    s.plate('oak_low'); vmshadow(s); hit=.16
    y=s.actor('tum',(-.30,.1,0),yaw=70,sit=.15,sitting=0,emo='scared',look=(.5,-.5)); y.do(-1,dur=.01,rot=58,lean=20,R=(2,20,42,'open',0),L=(6,16,42,'open',0),fRf=-24,fRu=8,fRp=-35)
    y.do(0,dur=hit,ease='grav',rot=0,fRf=0,fRu=0,fRp=0); floorpose(y,.02,'flat',hit); y.touch(.02,'R',(.30,-.12,.04),hit,'flat'); y.touch(.02,'L',(.36,.3,.04),hit,'flat')
    y.do(hit,dur=.12,ease='out',lift=.07,emo='hurt'); y.do(hit+.12,dur=.12,ease='grav',lift=0); y.do(hit+.24,dur=.08,lift=.02); y.do(hit+.32,dur=.08,ease='grav',lift=0); y.do(hit,dur=.1,lids=0) if False else None
    y.do(hit,dur=.06,lid=1); y.do(hit+.55,dur=.2,lid=.2); y.do(hit+.7,dur=.7,lean=60,seat=.15,hpitch=-34); y.touch(hit+.75,'R',(.24,-.10,.04),.5); y.touch(hit+.75,'L',(.30,.3,.04),.5)
    decal(s,.05,.1,lambda c,t:crackd(c,smooth((t-hit)/.18),11,62,11,1.6))
    s.sfx(hit,'thump',10); s.sfx(hit,'crack2',4); s.shake(hit,40,.6)
    def d(c,t):
        for i in range(3): x,yy,p=pk(s,-.15+.25*i,.05); dust(c,x,yy,t-hit,150,10,'f4f1fb',i+1)
        x,yy,p=pk(s,.1,.0); chips(c,x,yy,t-hit,1.5,18,('efe6d6','a9cfc6','ffffff'),4)
    s.prop(d,'mid')
    def it(c,t): # her things keep bouncing
        for X0,vx,Y,z0,fn,sz,rv,dl in((.55,.55,-.3,.5,lambda c:apple(c),1.3,260,0),(.35,.95,.25,.8,lambda c:apple(c),1.3,340,.08),(.7,.75,-.45,.6,lambda c:bottle(1)(c),1.05,200,.05)):
            u=max(0,t-dl); z,uu,v=z0,u,0.; T1=math.sqrt(2*z0/9.8)
            if u<T1: h=z0-4.9*u*u
            else:
                w=u-T1; v=T1*9.8*.45; h=0
                for _i in range(3):
                    T2=2*v/9.8
                    if w<T2: h=v*w-4.9*w*w; break
                    w-=T2; v*=.45
            X=X0+vx*(1-math.exp(-1.6*u)); x,yy,p=pk(s,X,Y,h+.05); c.save(); c.translate(x,yy); c.rotate(rv*(1-math.exp(-1.8*u))); c.scale(p/100*sz,p/100*sz); fn(c); c.restore()
    s.prop(it,'mid')
    ap(s,0,.05,.1,.42,1.18); ap(s,hit,.1,.1,.36,1.34,dur=.12,ease='out'); ap(s,hit+.5,.18,.1,.42,1.62,dur=1.7)
@shot('B02','b02-0.22')
def _(s):   # yogurt, looking straight down
    s.plate('oak_floor'); W0=s.T; k=W0('b02:explodes'); 
    def cup(c,t):
        if t>=k: return
        z=.98*(1-(max(t,0)/k)**2.4); x,yy,p=pk(s,.02,-.08,max(z*.8,0)+.05); c.translate(x,yy); c.rotate(-40+200*(t/k)); yogurt(1)(c,None) if False else None; c.scale(p/100*1.5,p/100*1.5); yogurt(1)(c)
    decal(s,.03,-.08,lambda c,t:c.drawOval(sk.Rect.MakeXYWH(-7,-7,14,14),fill(INK,.35*clamp(t/k),blur=2)),t1=k)
    decal(s,.02,-.08,lambda c,t:splatd(c,(t-k)/.28,34,5))
    s.prop(cup,'mid'); s.sfx(k,'splat',6); s.sfx(k-.35,'whoosh_soft',-4); s.shake(k,16,.35)
    q=random.Random(3); DR=[(q.uniform(0,6.28),q.uniform(.4,1.7),q.uniform(1.2,3.6),q.uniform(1.4,4.4)) for _ in range(30)]
    def drops(c,t):
        u=t-k
        if u<0: return
        for a,v,vz,r in DR:
            T=2*vz/9.8; uu=min(u,T); X=.02+math.cos(a)*v*uu; Y=-.08+math.sin(a)*v*uu; z=max(0,vz*uu-4.9*uu*uu); x,yy,p=pk(s,X,Y,z*.8); rr=r*p/100; ln=1+.5*(u<T)
            c.drawCircle(x,yy,rr+2,fill(INK)); c.drawCircle(x,yy,rr,fill('ffe3ee'))
    s.prop(drops,'mid')
    def cup2(c,t): # the empty cup rolls off
        u=t-k
        if u<0: return
        e=1-math.exp(-2.2*u); x,yy,p=pk(s,.05+.62*e,-.05+.2*e,.05+.25*abs(math.sin(min(u*7,math.pi)))*(u<.45)); c.translate(x,yy); c.rotate(80+420*e); c.scale(p/100*1.5,p/100*1.5); yogurt(1,0,0)(c)
    s.prop(cup2,'mid')
    ap(s,0,.02,0,.1,1.15); ap(s,k,.04,0,0,1.42,dur=.18,ease='out'); ap(s,k+.3,.08,.02,0,1.55,dur=1.5)
@shot('B03','b03-0.15')
def _(s):   # ribs against the corner
    s.plate('oak_side'); vmshadow(s); W0=s.T; k=W0('b03:slam')+.10
    y=s.actor('tum',(-.75,.95,0),yaw=72,sit=.15,sitting=1,emo='scared',look=(.6,0)); floorpose(y,-9,'flat'); y.do(-5,seat=.24,lean=64,dur=.01,R=(8,2,40,'open',0),L=(10,-6,40,'open',0))
    y.do(0,dur=k,ease='lin',at=(.38,1.0,0)); y.do(k,dur=.16,ease='out',at=(.26,1.0,0)); y.do(k+.16,dur=.3,ease='grav',seat=.15)
    y.do(k-.04,dur=.07,lean=34,emo='shock',ease='out'); y.do(k,dur=.09,squash=.10,side=12); y.do(k+.10,dur=.3,squash=0); y.do(k+.12,emo='hurt',dur=.15); y.do(k+.3,dur=.5,lean=48,side=0,hpitch=6)
    y.do(k+.35,L=(-14,-30,17,'flat',0),dur=.3); y.touch(k+.3,'R',(.62,.72,.04),.35,'flat')
    s.sfx(0,'slide',0); s.sfx(k,'clang',2); s.sfx(k,'thump',8); s.shake(k,34,.55); rattle(s,k,16,.9,1.6)
    def lines(c,t):
        if t<k: 
            for i in range(6): x,yy,p=pk(s,-1.0+1.2*t/k,.95,.12+.12*i); c.drawPath(poly([(x-260-30*(i%3),yy),(x-60,yy)],False),stroke('ffffff',6,.7))
        x,yy,p=pk(s,.86,1.02,.55); PR.burst(c,x,yy,t-k,r=260,n=12,col='ffffff'); PR.burst(c,x,yy,t-k-.04,r=180,n=9,col='ffd95a')
        dust(c,*pk(s,.1,.95)[:2],t-k*.6,90,7,'f4f1fb')
    s.prop(lines,'mid'); ap(s,0,.1,1.0,.62,1.2); ap(s,k-.1,.5,1.05,.6,1.5,dur=.2,ease='out'); ap(s,k+.4,.42,1.05,.55,1.78,dur=2.2)
@shot('B04','b04-0.3')
def _(s):   # the breath leaves
    W0=s.T; k=W0('b04:breath'); y=cu(s,'oak_cu','tum',x=1120,y=1640,ppm=900,blur=2,z0=1.10,z1=1.34,cy=.42,yaw=14,emo='hurt',look=(.1,-.3)); g=W0('b04:straight')
    y.do(k-.1,emo='shock',look='cam',dur=.15,lean=6,sh=6); y.do(k,mopen=.10,mw=.5,smile=0,dur=.14); y.do(g,R=(-12,-12,20,'claw',0),L=(-11,-16,20,'claw',0),dur=.3); y.do(W0('b04:lungs'),emo='hurt',lean=12,sh=9,dur=.3,mopen=.25); y.tremble(k,s.dur,.35)
    q=random.Random(2); PF=[(q.uniform(0,.5),q.uniform(-.5,.25),q.uniform(260,560),q.uniform(34,80)) for _ in range(16)]
    def puff(c,t):
        hx,hy=y.point('head',max(t,.1)); mx,my=hx+20,hy+128
        A=[]
        for d,a,v,r in PF:
            u=t-k-d
            if 0<u<1.6: e=1-math.exp(-2.4*u); A.append((mx+v*e*math.cos(a)*1.1+30*u,my+v*e*math.sin(a+.12)-70*u*u,r*(.35+.95*e)*clamp(u*7)*(1-smooth((u-.9)/.7))))
        c.saveLayerAlpha(None,225)
        for x,yy,r_ in A: c.drawCircle(x,yy,r_+5,fill('b9b2ee'))
        for x,yy,r_ in A: c.drawCircle(x,yy,r_,fill('e9e6ff'))
        for x,yy,r_ in A: c.drawCircle(x-r_*.14,yy-r_*.16,r_*.78,fill('ffffff'))
        c.restore()
    s.prop(puff,'mid'); s.sfx(k,'breath',6); [s.sfx(k+.2+.75*i,'heartbeat',2) for i in range(3)]; s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,520),1050,[sk.Color(36,18,107,0),sk.Color(36,18,107,0),sk.Color(36,18,107,int(120*smooth((t-k)/.5)*(.75+.25*math.sin(t*8))))],[0,.55,1]))),'screen')
@shot('B05','b05-0.25')
def _(s):   # Chloe from the floor, camera does not move
    s.plate('oak_up',blur=1.2); W0=s.T; g=W0('b05:Glass'); d=W0("b05:didn't")
    c=s.actor('chloe',px=(1130,2230),ppm=1240,yaw=-14,emo='smug',look=(-.1,-.5),lean=4); c.do(0,dur=.3,pose='hidemouth',emo='wow'); c.do(W0('b05:sorry')-.05,dur=.25,pose='shrug',emo='smug',hroll=8); c.do(g-.05,dur=.25,lean=15,hroll=-7,emo='grin',R=(4,2,34,'point',0)); c.wob(g,g+.8,'hpitch',4,2.2); c.do(d,dur=.3,pose='wave',emo='smug',lean=9,hroll=6); c.do(d+.9,dur=.2,emo='laugh'); c.laugh(d+1.0,s.dur,1.2); s.sfx(d+1.1,'crowd_laugh',-10)
    s.hand=.5; s.cam(0,.50,.44,1.12)
