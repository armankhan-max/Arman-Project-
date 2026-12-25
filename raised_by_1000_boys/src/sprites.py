from rig import *
import rig
# all sprites: fn(c,x,y,sc,t,S) with y = ground contact, sc = px per metre.  drawn in units of 1/100 m
def U(f):
    def g(*a,**k):
        def h(c,x,y,sc,t,S): c.save(); c.translate(x,y); c.scale(sc/100,sc/100); f(c,t,*a,**k); c.restore()
        return h
    return g
def _tint(c,S): pass
def dogp(c,t,glass=False,bark=0):
    w=math.sin(t*14)*8; f='#d99a55'
    c.drawPath(smooth([(-34,-30),(-52,-44+w),(-56,-58+w)],False),K(OL,13)); c.drawPath(smooth([(-34,-30),(-52,-44+w),(-56,-58+w)],False),K(f,8))
    for x in(-26,-14,14,26): rr(c,x-6,-22,12,23,5,f,4)
    sh(c,smooth([(-40,-42),(-20,-50),(24,-52),(38,-40),(36,-16),(-36,-16)]),f); 
    c.save(); c.translate(34,-62+math.sin(t*3)*1.5); oval(c,0,0,25,23,f); sh(c,smooth([(-22,-14),(-32,-2),(-28,20),(-14,14),(-12,-10)]),'#8a5636',4); sh(c,smooth([(8,-2),(30,-4),(36,6),(24,16),(6,12)]),'#f3d9b0',4); oval(c,31,-1,5,4,OL,0)
    if glass: rr(c,-6,-12,16,11,4,OL,2); rr(c,12,-12,15,11,4,OL,2); c.drawPath(path([(-6,-8),(-20,-10)],False),K(OL,3))
    else: oval(c,4,-6,4,5.5,OL,0); oval(c,18,-7,4,5.5,OL,0); c.drawCircle(5,-8,1.6,F('#ffffff')); c.drawCircle(19,-9,1.6,F('#ffffff'))
    sh(c,smooth([(20,11),(28,11),(28,22+math.sin(t*9)*2),(20,22+math.sin(t*9)*2)]),'#f0707a',2.6); c.restore(); rr(c,14,-48,18,7,3,'#e23b3b',3)
dog=U(lambda c,t,**k: dogp(c,t,**k))
def _couch(c,t,who=None,glass=True,seed=0):
    b=math.sin(t*22)*2; c.translate(0,b)
    for x in(-78,78): oval(c,x,-13,15,15,'#4a4a5e'); oval(c,x,-13,5,5,'#c9ccd6',2.5)
    rr(c,-100,-112,200,80,18,'#2f9d94'); 
    if who=='dog': c.save(); c.translate(-10,-52); c.scale(1.15,1.15); dogp(c,t,glass=glass); c.restore()
    if who and who!='dog':
        for i,(n,kw) in enumerate(who): rig.draw(c,CH[n],t+i,-48+i*52,-16,.66,leg='sit',**kw)
    rr(c,-96,-62,192,34,10,'#37b0a6'); c.drawPath(path([(0,-60),(0,-30)],False),K(OL,4)); rr(c,-116,-80,30,56,12,'#2f9d94'); rr(c,86,-80,30,56,12,'#2f9d94')
    # steering wheel
    c.save(); c.translate(66,-92); c.rotate(math.sin(t*5)*25); c.drawOval(skia.Rect.MakeLTRB(-19,-19,19,19),K(OL,10)); c.drawOval(skia.Rect.MakeLTRB(-19,-19,19,19),K('#e8573d',5)); c.drawPath(path([(-17,0),(17,0)],False),K(OL,5)); c.restore(); c.drawPath(path([(70,-74),(80,-52)],False),K(OL,6))
couch=U(_couch)
def _cow(c,t,surprised=False):
    f='#fffaf0'; 
    for x in(-48,-30,28,46): rr(c,x-7,-42,14,42,4,f,4); rr(c,x-7,-9,14,9,3,'#5a4a5e',3)
    b=skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-66,-100,58,-32),30,30); c.drawRRect(b,F(f)); c.save(); c.clipRRect(b,True); 
    for x,y,r in((-40,-86,22),(6,-52,20),(34,-92,18)): c.drawOval(skia.Rect.MakeLTRB(x-r*1.2,y-r,x+r*1.2,y+r),F('#4a3a4e'))
    c.restore(); c.drawRRect(b,K(OL,OW)); c.drawPath(smooth([(-64,-84),(-80,-70),(-78,-44+math.sin(t*4)*5)],False),K(OL,5)); oval(c,-10,-30,16,9,'#f7a8b8',4)
    c.save(); c.translate(66,-108+(math.sin(t*40)*1.5 if surprised else math.sin(t*2)*2)); 
    for s in(-1,1): sh(c,smooth([(s*20,-20),(s*44,-26),(s*40,-8),(s*22,-8)]),f,4); c.drawPath(smooth([(s*12,-26),(s*18,-40),(s*10,-46)],False),K(OL,9)); c.drawPath(smooth([(s*12,-26),(s*18,-40),(s*10,-46)],False),K('#f0d9a8',5))
    oval(c,0,-4,27,30,f); oval(c,0,18,25,16,'#f7a8b8'); oval(c,-9,17,3,4,OL,0); oval(c,9,17,3,4,OL,0)
    for s in(-1,1):
        R=11 if surprised else 7; oval(c,s*11,-10,R,R*1.15,'#ffffff',3.4); oval(c,s*11,-10,3.2 if surprised else 5,3.6 if surprised else 6.5,OL,0)
    if surprised: oval(c,0,28,6,7,'#5a1e34',3)
    c.restore(); rr(c,58,-76,14,14,4,'#ffc93c',3)
cow=U(_cow)
def _cart(c,t,rider=None,fire=True):
    if fire:
        k=1+.25*math.sin(t*50); sh(c,smooth([(-86,-52),(-120*k-20,-62),(-190*k,-46),(-120*k-20,-32),(-86,-38)]),'#ff8f3a',4); sh(c,smooth([(-86,-50),(-110*k-10,-54),(-150*k,-46),(-110*k-10,-38),(-86,-41)]),'#ffe27a',0)
    if rider: rig.draw(c,CH[rider],t,2,-12,.72,L='up',R='up',ex='grin',yaw=.6,lean=8)
    p=path([(-52,-78),(58,-70),(46,-22),(-40,-22)]); c.drawPath(p,F('#c9ccd6',.45)); 
    for i in range(7): x=-48+i*16; c.drawPath(path([(x,-77+i),(x*.82,-23)],False),K(OL,3))
    for y in(-60,-42): c.drawPath(path([(-48,y),(52,y+4)],False),K(OL,3))
    c.drawPath(p,K(OL,5.5)); c.drawPath(path([(-52,-78),(-74,-86)],False),K(OL,7))
    for x in(-34,40): oval(c,x,-9,9,9,'#4a4a5e')
    sh(c,path([('M',-88,-58),('L',-30,-58),('C',-14,-56,-6,-50,0,-45),('C',-6,-40,-14,-34,-30,-32),('L',-88,-32)]),'#e8573d'); sh(c,path([(-88,-58),(-104,-72),(-72,-58)]),'#ffc93c',4); sh(c,path([(-88,-32),(-104,-18),(-72,-32)]),'#ffc93c',4); oval(c,-42,-45,7,7,'#8fe0ef',3.4)
cart=U(_cart)
def _wagon(c,t,load=None,laugh=False):
    if load=='baby': rig.draw(c,CH['baby'],t,0,-20,.62,ex='laugh' if laugh else 'sob',tears=0 if laugh else 1,L='up' if laugh else 'chest',R='up' if laugh else 'chest',noleg=True,talk=0,act='bounce' if laugh else 'tremble')
    if load=='boxes':
        for i,(x,y,a,cc) in enumerate(((-34,-46,-8,0),(-8,-52,5,1),(22,-48,12,0),(-20,-78,-4,1),(10,-82,9,1))): c.save(); c.translate(x,y); c.rotate(a); cbox(c,0,0,.85,['#ef5a3c','#2f9d94'][i%2],wr=bool(cc)); c.restore()
    rr(c,-60,-44,120,28,5,'#e23b3b'); c.drawPath(path([(-54,-36),(54,-36)],False),K('#ff7a6a',4)); 
    for x in(-38,38): oval(c,x,-12,13,13,'#4a4a5e'); oval(c,x,-12,5,5,'#fff6e4',2.5)
    c.drawPath(path([(60,-26),(92,-60)],False),K(OL,8)); c.drawPath(path([(60,-26),(92,-60)],False),K('#c9ccd6',4)); c.drawPath(path([(84,-64),(100,-54)],False),K(OL,8))
wagon=U(_wagon)
def _base(c,t,R=5,spin=1,glow=False):
    if glow: c.drawCircle(0,0,R*3,F('#fff3c4',.35))
    c.rotate(t*500*spin); oval(c,0,0,R,R,'#fff6e4',R*.24); c.drawArc(skia.Rect.MakeLTRB(-R*1.7,-R*.8,-R*.1,R*.8),-60,120,False,K('#e23b3b',R*.16)); c.drawArc(skia.Rect.MakeLTRB(R*.1,-R*.8,R*1.7,R*.8),120,120,False,K('#e23b3b',R*.16))
ball=U(_base)
bulb=U(lambda c,t,on=False,spin=0,s=1: (c.scale(s,s),c.rotate(t*spin),p_bulb(c,t,0,on)))
def _frog(c,t):
    y=-abs(math.sin(t*4))*10; c.translate(0,y); sh(c,smooth([(-22,0),(-24,-18),(0,-28),(24,-18),(22,0)]),'#6cc04a',4)
    for s in(-1,1): oval(c,s*11,-27,8,8,'#6cc04a',3.6); oval(c,s*11,-27,3.4,4.5,OL,0)
    c.drawPath(path([('M',-11,-13),('Q',0,-5,11,-13)],False),K(OL,3))
frog=U(_frog)
# ------- screen-space fx
def poof(x,y,s,t0=0,n=14,cols=('#fff4e2','#ffd9a0','#ffb86a'),seed=1,dur=.9):
    r=random.Random(seed); P=[(r.uniform(0,6.28),r.uniform(.4,1),r.uniform(.5,1.1),r.choice(cols)) for _ in range(n)]
    def f(c,t,S):
        u=(t-t0)/dur
        if u<0 or u>1: return
        for a,d,q,cc in P: k=1-(1-u)**3; R=s*.34*q*(1-u**2.2); oval(c,x+math.cos(a)*d*s*k,y+math.sin(a)*d*s*k*.7-u*s*.25,R,R,cc,max(1.5,s*.02))
        if u<.18: burst(c,x,y,s*1.1,'#ffffff')
    return f
def burst(c,x,y,s,colr,n=11,rot=0,ol=6):
    p=[]
    for i in range(n*2): a=i*math.pi/n+rot; R=s if i%2==0 else s*.55; p.append((x+math.cos(a)*R,y+math.sin(a)*R))
    sh(c,path(p),colr,ol)
def lines(n=36,colr='#fff4e2',a=.85,inner=.62,seed=2):
    def f(c,t,S):
        r=random.Random(int(t*14)+seed)
        for i in range(n):
            an=r.uniform(0,6.283); q=r.uniform(inner,inner+.2); w=r.uniform(.006,.02); p=path([(960+math.cos(an)*1200*q,540+math.sin(an)*900*q),(960+math.cos(an-w)*1500,540+math.sin(an-w)*1200),(960+math.cos(an+w)*1500,540+math.sin(an+w)*1200)]); c.drawPath(p,F(colr,a))
    return f
def motes(n=26,colr='#fff0b8',seed=3,a=.55,rise=12,size=4):
    r=random.Random(seed); P=[(r.uniform(0,1920),r.uniform(0,1080),r.uniform(.4,1.2),r.uniform(0,6)) for _ in range(n)]
    def f(c,t,S):
        for x,y,q,ph in P: xx=(x+math.sin(t*.5+ph)*40)%1920; yy=(y-t*rise*q)%1080; c.drawCircle(xx,yy,size*q,F(colr,round(a*(.45+.55*abs(math.sin(t*1.1+ph))),1)))
    return f
def leaves(n=22,seed=5,sp=520,cols=('#6fae5a','#f0a04a','#e8573d')):
    r=random.Random(seed); P=[(r.uniform(0,2300),r.uniform(0,1080),r.uniform(.7,1.4),r.uniform(0,6),r.choice(cols)) for _ in range(n)]
    def f(c,t,S):
        for i in range(9):
            y=90+i*118; x=((t*1500+i*377)%3000)-600; a=.4; c.drawPath(smooth([(x,y),(x+160,y-14),(x+330,y+10),(x+460,y)],False),K('#ffffff',4,a))
        for x,y,q,ph,cc in P:
            xx=(x+t*sp*q)%2300-190; yy=y+math.sin(t*3+ph)*50; c.save(); c.translate(xx,yy); c.rotate(t*200*q+ph*50); c.scale(q,q); sh(c,path([('M',-15,0),('Q',0,-13,15,0),('Q',0,13,-15,0)]),cc,3); c.restore()
    return f
def glass(x,y,s,t0=0,seed=4):
    r=random.Random(seed); P=[(r.uniform(-1,1),r.uniform(-1.2,.2),r.uniform(6,20),r.uniform(-400,400)) for _ in range(26)]
    def f(c,t,S):
        u=t-t0
        if u<0 or u>1.3: return
        if u<.12: burst(c,x,y,s*.8,'#ffffff')
        for vx,vy,z,w in P: c.save(); c.translate(x+vx*s*2.2*u,y+vy*s*2*u+900*u*u); c.rotate(w*u); sh(c,path([(-z,-z*.4),(z*.7,-z*.7),(z*.3,z*.8)]),'#eaf8fb',2.6); c.restore()
    return f
def sparkle(x,y,s=1,t0=0,colr='#fff3b0'):
    def f(c,t,S):
        u=(t-t0)
        if u<0: return
        for i in range(6): 
            a=i*1.05+.4; k=(math.sin(u*5+i*1.7)+1)/2; R=22*s*k; xx=x+math.cos(a)*150*s; yy=y+math.sin(a)*120*s; c.drawPath(path([(xx,yy-R),(xx+R*.22,yy-R*.22),(xx+R,yy),(xx+R*.22,yy+R*.22),(xx,yy+R),(xx-R*.22,yy+R*.22),(xx-R,yy),(xx-R*.22,yy-R*.22)]),F(colr))
    return f
def confetti(n=70,seed=6):
    r=random.Random(seed); P=[(r.uniform(0,1920),r.uniform(-1000,400),r.uniform(160,330),r.uniform(0,6),r.choice(['#e8573d','#2f9d94','#ffc93c','#5a7fc0','#f58fb0'])) for _ in range(n)]
    def f(c,t,S):
        for x,y,v,ph,cc in P: c.save(); c.translate(x+math.sin(t*2+ph)*30,y+v*t); c.rotate(t*220+ph*60); c.drawRect(skia.Rect.MakeXYWH(-9,-5,18,10),F(cc)); c.restore()
    return f
def firework(t0,x,y,s,colr,seed=1):
    def f(c,t,S):
        u=(t-t0)/1.3
        if u<0 or u>1: return
        k=1-(1-u)**3
        for i in range(26):
            a=i*2*math.pi/26; R=s*k*(1 if i%2 else .62); xx=x+math.cos(a)*R; yy=y+math.sin(a)*R+90*u*u; c.drawPath(path([(lerp(x,xx,.75),lerp(y,yy,.75)),(xx,yy)],False),K(colr,7*(1-u)+1.5,round(1-u*u,1)))
    return f
def flashw(t0,d=.25,colr='#ffffff'):
    def f(c,t,S):
        u=(t-t0)/d
        if 0<=u<1: c.drawPaint(F(colr,round(1-u,2)))
    return f
def fade(t0,d,colr='#0c0818',out=True):
    def f(c,t,S):
        u=max(0,min(1,(t-t0)/d)); u=u if out else 1-u
        if u>0: c.drawPaint(F(colr,round(u,2)))
    return f
def bars(h=70):
    def f(c,t,S): k=ease(t/.4); c.drawRect(skia.Rect.MakeXYWH(0,0,1920,h*k),F('#0c0818')); c.drawRect(skia.Rect.MakeXYWH(0,1080-h*k,1920,h*k+1),F('#0c0818'))
    return f
def halo(X,Y,Z,s,colr='#ffdf9a',a=.5,t0=0,flick=False):
    def f(c,t,S):
        x,y,sc,_=S.P(X,Y,Z); k=1 if t>t0 else 0
        if flick: k=1 if (t>flick or (t>t0 and math.sin(t*37)*math.sin(t*23)>.1)) else 0
        if not k: return
        R=s*sc; c.drawCircle(x,y,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x,y),R,[col(colr,a),col(colr,a*.35),col(colr,0)],[0,.35,1])))
    return f
def noise_letters(txt,x,y,s=64,colr='#ffc93c'):
    def f(c,t,S):
        for i,ch in enumerate(txt):
            u=t*1.7-i*.22
            if u<0: continue
            k=back(min(1,u/.3)); c.save(); c.translate(x+i*s*1.05+u*30,y-u*70+math.sin(u*5)*10); c.rotate(math.sin(u*4+i)*14); c.scale(k,k); f0=skia.Font(TF,s); w=f0.measureText(ch); c.drawString(ch,-w/2,0,f0,K(OL,11)); c.drawString(ch,-w/2,0,f0,F(colr)); c.restore()
    return f
def item(fn,x,y,sc,t0=0,bob=8,rot=0):   # pop-in sprite in screen space
    def f(c,t,S):
        if t<t0: return
        k=back(min(1,(t-t0)/.25)); c.save(); c.translate(x,y+math.sin(t*3+x)*bob); c.rotate(rot+math.sin(t*2+x)*3); c.scale(k,k); fn(c,0,0,sc,t,S); c.restore()
    return f
def _tooth(c,t,colr='#fffaf0'): sh(c,smooth([(-14,-16),(0,-11),(14,-16),(18,-2),(11,20),(4,6),(-4,6),(-11,20),(-18,-2)]),colr,4); c.drawPath(path([('M',-6,-2),('Q',0,3,6,-2)],False),K(OL,2.4))
tooth=U(_tooth)
def _bill(c,t): rr(c,-34,-17,68,34,3,'#8fc98a',4); oval(c,0,0,10,10,'#cfe8c4',2.6); c.drawRect(skia.Rect.MakeLTRB(-28,-11,-18,-6),F(OL)); c.drawRect(skia.Rect.MakeLTRB(18,6,28,11),F(OL))
bill=U(_bill)
def think(x,y,fn,s=1,t0=0):
    def f(c,t,S):
        if t<t0: return
        k=back(min(1,(t-t0)/.3)); 
        for i,(dx,dy,R) in enumerate(((-230,250,13),(-195,205,22),(-150,150,32))): oval(c,x+dx*s,y+dy*s,R*s*k,R*s*k,'#fffaf0',5)
        c.save(); c.translate(x,y); c.scale(k*s,k*s); p=skia.Path()
        for dx,dy,R in((-120,10,75),(-60,-50,85),(30,-60,90),(110,-10,82),(60,45,85),(-40,50,85)): q=skia.Path(); q.addCircle(dx,dy,R); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp)
        sh(c,p,'#fffaf0',7); fn(c,t); c.restore()
    return f
def dinner_think(c,t):
    c.save(); c.scale(1.05,1.05); rr(c,-120,20,240,16,6,'#b9703f',5)
    for x in(-75,0,75): c.save(); c.translate(x,14); c.scale(1.2,1.2); p_plate(c); c.restore()
    for i,x in enumerate((-85,-28,28,85)): oval(c,x,-52,21,21,[S1,S4,S2,S3][i],4.5); c.drawArc(skia.Rect.MakeLTRB(x-9,-56,x+9,-42),20,140,False,K(OL,3.4)); c.drawCircle(x-7,-56,2.6,F(OL)); c.drawCircle(x+7,-56,2.6,F(OL))
    c.restore()
