from stage import *
from rig import Actor as _Actor
# ================================================================ helpers (party machinery) — must stay above the first shot
_pi=math.pi
def clk(T):
    """party clock: runs with real time, winds down to a standstill while the narrator says d11b"""
    a,b=when('d11b')+.2,when('d11b.end')-.1
    if T<a: return T
    if T<b: u=(T-a)/(b-a); return a+(b-a)*(u-u*u/2)
    return a+(b-a)/2
GEL=[(1.10,.84,1.00),(.90,.97,1.10),(1.10,.98,.88),(.96,.84,1.14)]; GELSH=[(.60,.42,.86),(.48,.50,.92),(.66,.48,.74),(.50,.44,.94)]; GELRIM=[(.35,.9,1.),(1.,.45,.8),(.6,.5,1.),(1.,.8,.4)]
BEAMC=['ff5fb4','39d6ff','ffc24a','a56bff']
def gel(tab,x):
    i=math.floor(x); f=smooth((x-i-.35)/.3); return tuple(lerp(a,b,f) for a,b in zip(tab[i%4],tab[(i+1)%4]))
def plight(s,w=1.25,ph=0.,ax=1.,mid=0.,col=.42):
    """moving party light: the key swings from side to side over the heads, so the two-tone shadow sweeps across every face"""
    def f(t):
        c=clk(t+s.t0); a=c*w+ph; k=c*col+ph; return dict(dir=(mid+ax*math.sin(a),-.62-.22*math.cos(2*a)),tint=gel(GEL,k),shade=soft(gel(GELSH,k)),rim=gel(GELRIM,k))
    s.light(fn=f); return s
def still(s,d,tint=(.90,.92,1.06),shade=(.46,.44,.86),rim=(.5,.6,1.),swing=0.,hz=.12):
    """the frozen light after the music dies in his head"""
    s.light(fn=lambda t:dict(dir=(d[0]+swing*math.sin((t+s.t0)*hz*6.283),d[1]),tint=tint,shade=soft(shade),rim=rim)); return s
def beams(s,src,floor=((-3,3),(1.2,6)),a=.30,seed=2,pools=True):
    """moving stage beams (additive) from lamp pixels to roaming pools on the floor, drawn behind the people"""
    r=random.Random(seed); S=[(x,y,r.uniform(.5,.95),r.uniform(0,6.28),r.uniform(.4,.8),r.uniform(0,6.28),i) for i,(x,y) in enumerate(src)]
    def draw(c,t):
        T=clk(t+s.t0)
        for x,y,w1,p1,w2,p2,i in S:
            X=lerp(*floor[0],.5+.5*math.sin(T*w1+p1)); Y=lerp(*floor[1],.5+.5*math.sin(T*w2+p2)); u,v=s.project(X,Y,0); pm=s.ppm(X,Y,0); rx,ry=pm*.62,pm*.62*max(.12,math.sin(max(.05,s.pitch(X,Y))))*1.1; col=BEAMC[(i+int(T*.21))%4]
            sh=sk.GradientShader.MakeLinear([(x,y),(u,v)],[sk.Color(255,255,255,int(255*a*1.2)),hexc((*[lerp(1,q,.85) for q in list(mix(col,col,0))[:3]],a*.75)).toColor(),hexc((*mix(col,col,0)[:3],a*.12)).toColor()],[0,.18,1])
            p=sk.Paint(AntiAlias=True,Shader=sh,BlendMode=sk.BlendMode.kScreen); p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,9)); d=(v-y) or 1; n=(-(v-y),(u-x)); L=math.hypot(*n); n=(n[0]/L,n[1]/L)
            c.drawPath(poly([(x-n[0]*10,y-n[1]*10),(x+n[0]*10,y+n[1]*10),(u+rx,v),(u-rx,v)]),p)
            if pools: c.drawOval(sk.Rect.MakeLTRB(u-rx,v-ry,u+rx,v+ry),fill(col,a*1.15,blur=9,blend=sk.BlendMode.kScreen)); c.drawOval(sk.Rect.MakeLTRB(u-rx*.6,v-ry*.6,u+rx*.6,v+ry*.6),fill('ffffff',a*.35,blur=10,blend=sk.BlendMode.kScreen))
    s.prop(draw,'back'); return s
def ballspots(s,n=46,a=.30,size=17,y0=-40,y1=1296,sp=88,seed=4,layer='back'):
    """mirror-ball flecks drifting over walls and floor"""
    r=random.Random(seed); D=[(r.uniform(0,PW+400),r.uniform(y0,y1),r.uniform(.7,1.4),r.choice(['ff9be8','7fdcff','ffd98a','c79bff']),r.uniform(.6,1.25)) for _ in range(n)]
    def draw(c,t):
        T=clk(t+s.t0)
        for x,y,k,col,v in D:
            X=(x+T*sp*v)%(PW+400)-200; sq=1+.5*abs(X/PW-.5); c.save(); c.translate(X,y+math.sin(X*.0021+y)*26); c.rotate(-8+14*(X/PW-.5)); c.drawOval(sk.Rect.MakeLTRB(-size*k*sq,-size*k*.62,size*k*sq,size*k*.62),fill(col,a*(.6+.4*math.sin(T*3+x)),blur=size*.32,blend=sk.BlendMode.kScreen)); c.restore()
    s.prop(draw,layer); return s
def confetti(s,t0,n=90,seed=1,x0=-100,x1=2400,ytop=-300,layer='front',size=11,floor=None,v=250):
    r=random.Random(seed); C=['ff5fb4','39d6ff','ffc24a','a56bff','fff4dc','6fe08a']; K=[(t0+r.uniform(0,1.1),r.uniform(x0,x1),r.uniform(ytop,60),r.uniform(.75,1.35)*v,r.uniform(0,6.28),r.uniform(3,8),r.choice(C),r.uniform(.6,1.4)) for _ in range(n)]
    def draw(c,t):
        for a,x,y,v_,ph,w,col,k in K:
            u=t-a
            if u<0: continue
            Y=y+v_*u+60*(1-math.exp(-3*u)); X=x+34*math.sin(u*2.3+ph)
            if floor and Y>floor: continue
            c.save(); c.translate(X,Y); c.rotate(math.degrees(ph+u*w*.5)); c.scale(1,abs(math.cos(u*w+ph))*.9+.1); c.drawRect(sk.Rect.MakeXYWH(-size*k*.5,-size*k*.32,size*k,size*k*.64),fill(col)); c.restore()
    s.prop(draw,layer); return s
def sil(n=0):
    """dark foreground onlooker (only the rim light draws him)"""
    r=random.Random(n*31+5); b=r.choice(['24164a','2b1850','1f1a4c']); L=Look(h=r.uniform(.96,1.06),skin='4a3570',hair=mix(b,'000000',.12),hairhi=mix(b,'ffffff',.10),style=r.choice(['messy','swoop','flat','bob','long','afro']),outfit=r.choice(['sweater','hoodie','tee']),top=b,inner=b,pants=b,shoe=b); L.fem=0; return L
def pal(n,**k): L=crowd_look(n); L.__dict__.update(k); return L
# ---- dancing: rhythm laid over the normal rig evaluation. ph = own timing in beats
BPM=2.05
def dance(a,kind='bounce',ph=0.,amp=1.,rate=1.):
    f=a.q
    def q(t):
        q=f(t); b=(clk(t+a.sh.t0)*BPM*rate+ph); s1=math.sin(_pi*b); c2=math.cos(2*_pi*b); dn=.5+.5*c2
        q['crouch']+=(.05+.13*dn)*amp; q['sway']+=3.4*s1*amp; q['side']+=4*s1*amp; q['hroll']+=5*math.sin(_pi*b-.7)*amp; q['hpitch']+=4*c2*amp
        def arm(h,o,u,w,sh='fist',wr=0): q['hand'+h]=[o,u,w]; q['shape'+h]=HAND[sh]; q['wrist'+h]=wr
        if kind=='pump': arm('R',21,26+13*c2,8); arm('L',9,-22,16+5*s1)
        elif kind=='pumpL': arm('L',21,26+13*c2,8); arm('R',9,-22,16+5*s1)
        elif kind=='both': arm('R',23,30+9*c2,6,'open'); arm('L',23,30-9*c2,6,'open')
        elif kind=='roof': arm('R',21,34+7*c2,10,'flat',-70); arm('L',21,34+7*c2,10,'flat',-70)
        elif kind=='twist': q['twist']+=24*s1; q['yaw']-=8*s1; arm('R',12,-16,20-13*s1); arm('L',12,-16,20+13*s1); q['crouch']+=.05
        elif kind=='step':
            q['footR']=(8+5*max(0,s1),9*max(0,s1),0); q['footL']=(8+5*max(0,-s1),9*max(0,-s1),0); q['sway']-=4*s1; arm('R',10,-14+7*s1,20); arm('L',10,-14-7*s1,20)
        elif kind=='clap': g=11*(.5+.5*c2); arm('R',-13+g,-6,30,'flat'); arm('L',-13+g,-6,30,'flat')
        elif kind=='wave': arm('R',25+7*s1,34,6,'open',12*s1); arm('L',17+7*s1 if 0 else 8,-26,12)
        elif kind=='phone': arm('R',19,22+2*c2,20,'grip'); q['hyaw']-=6
        return q
    a.q=q; return a
class SkateRig(_Actor):
    """same bones, but the shoes stand on wheels"""
    def leg(s,h):
        super().leg(h); a=s.B['an'+h]; toe=s.B['toe'+h]; c=s.c; sd=s.B['sd']
        for k in(-4.2,0.4,6.4):
            for w in(-1,1):
                p=s.pr(a+toe*k+sd*w*1.5-V(0,8.8,0)); c.drawCircle(p[0],p[1],3.7,fill(INK))
        for k in(-4.2,0.4,6.4):
            p=s.pr(a+toe*k-V(0,8.8,0)); c.drawCircle(p[0],p[1],2.3,fill('ffd166')); c.drawCircle(p[0],p[1],.8,fill(INK))
def skates(a): a.rig.__class__=SkateRig; a.tr['lift'].v0=.05; return a
def stroke_q(a,speed=lambda t:1.,ph=0.,arms=True,clock=None):
    """skating strokes: glide on one leg, push out and back with the other"""
    f=a.q; ck=clock or (lambda t:clk(t+a.sh.t0))
    def q(t):
        q=f(t); k=speed(t); u=math.sin(2*_pi*(ck(t)*.72+ph)); q['sway']+=4.5*u*k; q['side']-=5*u*k; q['lean']+=11*k; q['crouch']+=(.13+.05*abs(u))*k; q['yaw']+=7*u*k; q['hroll']+=3*u*k
        for h,v in(('R',-u),('L',u)): p=max(0,v)*k; q['foot'+h]=(7+13*p,3.5*p*(1-p)*4*.4,-19*p+4*max(0,-v)*k)
        if arms:
            for h,sg in(('R',-1),('L',1)): q['hand'+h]=[lerp(q['hand'+h][0],9,k),lerp(q['hand'+h][1],-27,k),lerp(q['hand'+h][2],8+17*sg*u,k)]
        return q
    a.q=q; return a
def orbit(s,n,th,w=.42,c=(0.,4.1),r=(5.0,1.9),look=None,emo='happy',**k):
    """crowd skater rolling round the rink on the party clock"""
    a=s.actor(f'k{n}',cast=look or pal(n),emo=emo,at=(0,0,0),**k); skates(a); ang=lambda t:th+w*clk(t+s.t0)
    a.pos.at=lambda t:(c[0]+r[0]*math.cos(ang(t)),c[1]+r[1]*math.sin(ang(t)),0.); sg=1 if w>0 else -1
    a.tr['yaw'].at=lambda t:s.dir_yaw((-r[0]*math.sin(ang(t))*sg,r[1]*math.cos(ang(t))*sg)); stroke_q(a,ph=n*.37); return a
def dancer(s,n,at,kind,yaw=0,ph=0.,emo='happy',look=None,amp=1.,name=None,**k): return dance(s.actor(name or f'x{n}',cast=look or pal(n),at=at,yaw=yaw,emo=emo,**k),kind,ph,amp)
def hpt(a,what,t):
    """fresh hand/pocket point from the frame being drawn (plate px)"""
    x,y,ppm,_=a.root(t); k=ppm/100*a.look.h*a.scale; p=a.rig.info.get(what) or a.rig.info['chest']; return x+p[0]*k,y+(p[1]-a.tr['lift'].at(t)*100)*k,k
def bulbs(c,A,B,sag,k,on=1.,t=0.,n=7):
    P=[(lerp(A[0],B[0],u),lerp(A[1],B[1],u)+sag*4*u*(1-u)) for u in np.linspace(0,1,n+2)]; c.drawPath(spline(P,False),stroke(INK,1.7*k)); C=['ff5fb4','39d6ff','ffc24a','a56bff','6fe08a']
    for i,p in enumerate(P[1:-1]):
        col=C[i%5]; x,y=p[0],p[1]+3.4*k
        if on: c.drawCircle(x,y,9*k,fill(col,.40*on,blur=4*k,blend=sk.BlendMode.kScreen))
        c.drawCircle(x,y,2.9*k,stroke(INK,1.8*k)); c.drawCircle(x,y,2.9*k,fill(mix('6d6488',col,.25+.75*on))); c.drawCircle(x-.9*k,y-.9*k,.9*k,fill('ffffff',.8))
MIDL=[(262,40),(780,36),(1475,36),(1998,36)]; WIDL=[(505,300),(840,310),(1685,395),(2118,118),(60,268)]
def party(s,w=1.25,ph=0.,wide=False,a=.30,mid=0.):
    plight(s,w,ph,mid=mid); beams(s,WIDL if wide else MIDL,a=a); ballspots(s,60 if wide else 44,size=11 if wide else 17); return s
def bgcrowd(s,emo='happy',orb=3,seed=0,kinds=('pump','twist','both','clap','step','roof'),marks=((-3.1,2.9),(-1.15,3.7),(1.05,3.9),(3.05,3.1))):
    out=[]
    for i,(x,y) in enumerate(marks): out.append(dancer(s,10+seed+i,(x,y,0),kinds[(i+seed)%len(kinds)],yaw=[20,-15,15,-25][i%4],ph=.27*i+.1*seed,emo=[emo,'grin','laugh','happy'][i%4]))
    for i in range(orb): out.append(orbit(s,30+i+seed,i*2.1+seed*.7,.42 if i%3 else .36))
    return out
def tinted(c,L,fn):
    p=sk.Paint(); p.setColorFilter(sk.ColorFilters.Matrix([L.tint[0],0,0,0,0, 0,L.tint[1],0,0,0, 0,0,L.tint[2],0,0, 0,0,0,1,0])); c.saveLayer(None,p); fn(c); c.restore()
def inpocket(s,a,t0,t1,h='R'):
    """while t0<t<t1 the front of the hip pocket is drawn over the hand: the hand is really inside"""
    def f(c,t):
        x,y,k=hpt(a,'pocket',t); L=s.getlight(t); b=a.tr['bulge'].at(t)
        def g(c):
            c.translate(x,y); c.scale(k,k); w,hh=4.9*(1+.3*b),5.0*(1+.3*b); P=spline([(-w,-hh*.55),(w,-hh*.55),(w*.98,hh+2),(0,hh+3+b*2),(-w*.98,hh+2)],True,.12)
            c.drawPath(P,stroke(INK,2.3)); c.drawPath(P,fill(mix('d9822b','ffffff',.12))); c.save(); c.clipPath(P,True)
            for i in range(-5,6): c.drawPath(poly([(i*1.3,-9),(i*1.3,12)],False),stroke(mix('d9822b',INK,.16),.5,.5))
            q=sk.Path(P); q.offset(L.dx*3,L.dy*3); c.clipPath(q,sk.ClipOp.kDifference,True); c.drawPath(P,fill((*L.shade,1),blend=sk.BlendMode.kMultiply)); c.restore(); c.drawPath(poly([(-w,-hh*.55),(w,-hh*.55)],False),stroke(INK,1.6))
        tinted(c,L,g)
    s.prop(f,'mid',t0,t1); return s
def mirrored(s,r):
    """take actor r off the stage and draw him flipped, as a reflection clipped to the mirror glass; returns nothing, bones/timing are the same as the real one's"""
    s.actors.remove(r); M=s.meta['mirror']; cx=sum(p[0] for p in M)/4; cy=sum(p[1] for p in M)/4; q=[(cx+(x-cx)*.985,cy+(y-cy)*.985) for x,y in M]
    G=sk.Path(); P=[]; n=len(q)
    for i in range(n): a,b,c=[np.array(q[(i+k)%n]) for k in(-1,0,1)]; u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); P.append((b+u*46,b,b+v*46))
    G.moveTo(*map(float,P[0][0])); 
    for i,(a,b,c) in enumerate(P): (G.lineTo(*map(float,a)) if i else None); G.quadTo(*map(float,b),*map(float,c))
    G.close(); px=lambda x,y:(660+x,780+y)
    items=[[(573,300),(573,222),(585,205),(597,185),(595,165),(612,154),(630,160),(633,185),(652,205),(652,300)],[(700,300),(702,268),(713,258),(713,236),(722,226),(752,226),(762,238),(762,260),(768,270),(768,300)],[(799,300),(799,244),(845,244),(845,300)],[(103,300),(103,226),(122,216),(108,104),(130,102),(142,205),(158,205),(176,106),(196,98),(206,120),(188,205),(200,225),(188,300)]]
    I=sk.Path(); [I.addPath(spline([px(*k) for k in it],True,.10)) for it in items]
    def f(c,t):
        L=s.getlight(t); Lm=Light((-L.dx,L.dy),shade=L.shade,tint=tuple(v*k for v,k in zip(L.tint,(.90,.95,1.02))),rim=L.rim,rim_a=.35); x=r.root(t)[0]; c.save(); c.clipPath(G,True); c.save(); c.translate(2*x,0); c.scale(-1,1); s.drawactor(c,r,t,Lm); c.restore()
        for k in((820,-40,120),(990,-40,46)): c.drawPath(poly([(k[0]+400,-50),(k[0]+400+k[2],-50),(k[0]-120+k[2],1100),(k[0]-120,1100)]),fill('ffffff',.055))
        c.restore(); c.save(); c.clipPath(I,True); c.drawImageRect(s.img,sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.CubicResampler.Mitchell()),sk.Paint()); c.restore()
    s.prop(f,'back')
def grab(a,h,b,hb,t0,t1,z=12):
    """a's hand h holds on to b's hand hb (bone target follows the other hand every frame)"""
    f=a.q
    def q(t):
        q=f(t); w=smooth((t-t0)/.2)*smooth((t1-t)/.2)
        if w>0 and b.rig.info.get('hand'+hb): X,Y,_=hpt(b,'hand'+hb,t); x,y,ppm,_=a.root(t); k=ppm/100*a.look.h*a.scale; q['abs'+h]=V((X-x)/k,-(Y-y)/k,z); q['absw'+h]=w
        return q
    a.q=q; return a
def hundred(s,a,t,hand='R',w=20,bend=.3,n=1,glow=1,rot=-6):
    """hand holds n hundreds"""
    def f(c,act,h,g):
        for i in range(n): c.save(); c.rotate((i-(n-1)/2)*17); c.translate(0,-8); c.rotate(rot if n==1 else 90); PR.bill(c,100,w,bend=bend*math.sin(act.q['t']*5+i),glow=glow if i==0 else 0); c.restore()
    a.hold(t,hand,f); return a
YC=dict(px=(1130,1640),ppm=900); NC=dict(px=(1200,1640),ppm=900); YOU=(-.55,.6,0); NORA=(.75,.7,0); CH=(-1.35,.95,0)

# ================================================================ THE PARTY
@shot('D01','d01-0.5')
def _(s): # the whole rink, mirror ball down to him; Chase rolls in out of control
    s.plate('rink_wide'); party(s,ph=.4,wide=True)
    bgcrowd(s,orb=4); dancer(s,21,(2.6,1.3,0),'twist',yaw=-40,ph=.4); dancer(s,22,(-3.2,.9,0),'clap',yaw=60,ph=.8)
    y=s.actor('you',(-.1,1.3,0),yaw=12,emo='smug',pose='hips',look='chase'); 
    c=skates(s.actor('chase',(-3.6,-.6,0),yaw=60,emo='yell',look='you')); c.do(0,dur=1.5,ease='out',at=(-1.02,1.0,0)); stroke_q(c,lambda t:clamp(1.3-t),arms=False)
    c.wob(0,1.6,'hroll',9,1.6); c.wob(0,1.5,'side',9,1.3); c.do(0,dur=.01,R=(34,12,4,'open',0),L=(34,-4,4,'open',0)); c.do(.45,dur=.4,R=(34,-6,4,'open',0),L=(34,16,4,'open',0)); c.do(.95,dur=.4,R=(24,20,16,'open',0),L=(20,-4,34,'open',0))
    y.do(.9,dur=.25,emo='curious'); y.do(1.3,emo='grin',dur=.2)
    s.cam(0,.50,.30,1.25); s.cam(0,.50,.545,1.95,dur=min(1.7,s.dur),ease='smooth'); s.sfx(0,'crowd_cheer',-10); s.sfx(0,'skates_roll',-4)

@shot('D02','d01:Do#2-0.06')
def _(s): # Chase works the crowd: point, point, point at the pocket
    s.plate('rink_mid',blur=4); party(s,ph=2.4); bgcrowd(s,seed=1,orb=2); [dancer(s,120+i,p,k,yaw=yw,ph=.3*i,emo='laugh') for i,(p,k,yw) in enumerate([((.42,1.55,0),'pump',-14),((.95,2.3,0),'both',-18),((-2.3,2.0,0),'clap',24)])]
    y=s.actor('you',YOU,yaw=10,emo='smug',look='cam',pose='rest'); c=skates(s.actor('chase',(-1.24,.62,0),yaw=34,emo='yell',look='cam'))
    c.do(0,dur=.01,R=(24,24,14,'open',0),L=(20,-2,30,'open',0)); c.do(.12,dur=.2,ease='snap',look='you',R=(2,-20,34,'point',0),L=(0,-24,40,'point',0),lean=11); c.wob(.3,2,'crouch',.07,4); c.do('d01:jacket-0.05',dur=.18,ease='snap',R=(-2,-26,40,'point',0),lean=15); c.do('d01:thing#2+0.1',dur=.25,emo='grin',R=(24,24,8,'fist',0),L=(24,24,8,'fist',0),lean=-3)
    y.do('d01:jacket',look='down',dur=.2); y.do('d01:thing#2',look='cam',emo='grin',dur=.2,pose='hips',hroll=5)
    s.cam(0,.40,.52,1.75); s.cam(0,.405,.51,1.9,dur=s.dur,ease='lin')

@shot('D03','d02-0.08')
def _(s): # magician patter: nothing up the sleeve
    s.plate('rink_cu_l',blur=3); plight(s,1.6,.9); ballspots(s,20,size=34)
    y=s.actor('you',**YC,yaw=14,emo='smug',look='cam',L=(-6,-6,34,'open',0),R=(8,-20,26,'relax',0))
    y.do(.12,dur=.3,R=(-14,-10,33,'pinch',0),look=(.5,-.5)); y.do(.45,dur=.35,R=(6,-14,30,'pinch',0),L=(4,2,36,'open',0)); y.do('d02:telling',dur=.3,look='cam',R=(18,2,30,'open',-20),L=(18,2,30,'open',-20),emo='grin'); y.wob('d02:telling','d02:magic+0.2','wristx',0,1) if 0 else None
    y.do("d02:it's",dur=.2,emo='smug',R=(-4,-6,34,'claw',0),L=(-4,-10,34,'claw',0),lean=6); y.do('d02:magic-0.05',dur=.22,ease='snap',R=(26,18,18,'open',0),L=(26,14,18,'open',0),lean=-4,emo='wow'); y.do('d02:trick',dur=.25,emo='smug',browd=9,hroll=-6)
    def puff(c,t):
        u=t-s.T('d02:magic')
        if 0<u<.9:
            for h in('handR','handL'):
                x,yy,k=hpt(y,h,t)
                for i in range(7): a=i*.9+u; r=k*(10+34*(1-math.exp(-4*u))); PR.sparkle(c,x+math.cos(a)*r,yy+math.sin(a)*r-10*k*u,k*(4.5-(i%3))*(1-u/.9),1-u/.9,['fff3b0','ff9bd2','a8ecff'][i%3])
    s.prop(puff,'front'); s.push(1.04,1.14,.5,.47)

@shot('D04','d02:Somebody-0.08')
def _(s): # a volunteer lies: claims huge muscles
    s.plate('rink_mid',blur=4); party(s,ph=1.0); bgcrowd(s,seed=2,orb=2,marks=((-3.0,2.9),(3.0,3.1),(.05,3.0),(-.75,3.6)))
    y=s.actor('you',YOU,yaw=34,emo='curious',look='g',pose='chin'); g=s.actor('g',(.62,.68,0),cast=pal(41,style='flat',outfit='tee',top='f0a63a',skin='f6dcc0',hair='5a3420',fem=0,lash=0,sw=13.5,ww=12,h=.94),yaw=-30,emo='proud',look='you',R=(26,8,4,'fist',0),L=(26,8,4,'fist',0),poleR=(.5,-1,0),poleL=(.5,-1,0))
    c=skates(s.actor('chase',(1.62,1.25,0),yaw=-34,emo='dry',look='g',pose='crossed')); x=s.actor('x7',(-1.55,1.4,0),cast=pal(6),yaw=34,emo='grin',look='g',pose='clasp')
    g.wob(0,1.5,'mopen',.32,3.6); g.wob(.1,1.6,'crouch',.05,3.2); g.do('d02:lie-0.1',dur=.2,ease='snap',R=(28,15,4,'fist',0),L=(28,15,4,'fist',0),emo='grin',lean=-5,sweat=.7)
    y.do('d02:lie',dur=.15,ease='snap',emo='smug',R=(8,14,26,'point',0),L=(2,-38,8,'relax',0),bulge=.6,look='cam'); c.do('d02:lie+0.1',emo='smug',dur=.2,hyaw=8)
    s.sfx('d02:lie+0.05','crinkle2',-3); s.cam(0,.50,.52,1.6); s.cam(0,.50,.52,1.72,dur=s.dur,ease='lin')

@shot('D05','d02:and-0.06')
def _(s): # insert: pocket → bill, camera rides up with the hand
    s.plate('rink_cu_l',blur=10); plight(s,1.6,2.2); ballspots(s,20,size=34)
    y=s.actor('you',**YC,yaw=6,emo='smug',look='cam',R=(0,-24,15,'fist',0),L=(6,-36,10,'relax',0),bulge=.7); inpocket(s,y,-1,s.T('d02:pull')+.05); T0=s.T('d02:pull')
    hundred_=lambda c,act,h,g:(c.translate(-2,-7),c.rotate(-8),PR.bill(c,20,21,bend=.35*math.sin(act.q['t']*6),glow=1)); y.hold(T0,'R',hundred_)
    y.do(T0,dur=.42,ease='back',R=(28,6,28,'pinch',0)); y.do(T0,dur=.3,bulge=0); y.do(T0+.25,dur=.2,emo='grin',lean=-3); y.do('d02:money',dur=.25,ease='snap',R=(29,15,24,'pinch',0),hroll=6)
    p=y.point('pocket',0); s.prop(lambda c,t:PR.burst(c,*y.point('handR',T0+.4),t-T0-.36,r=170,n=11),'front')
    s.cam(0,p[0]-10,p[1]-40,2.5); s.cam(T0,.475,.45,1.28,dur=.42,ease='smooth'); s.cam('d02:money',.475,.45,1.38,dur=1.,ease='lin'); s.sfx(T0,'bills_flutter',-4)

@shot('D06','d02:It#2-0.06')
def _(s): # it kills. one of them literally drops
    s.plate('rink_mid',blur=4); party(s,ph=3.0,w=2.2); D=dancer
    a=D(s,51,(-1.35,1.0,0),'both',yaw=14,emo='wow',ph=.2,look='you' if 0 else None); b=D(s,52,(-.42,.72,0),'both',yaw=6,emo='laugh',ph=.7); b.laugh(0,2)
    c=s.actor('x53',cast=pal(53,style='bob'),at=(.52,.9,0),yaw=-10,emo='shock',L=(24,27,6,'claw',0),R=(24,27,6,'claw',0),look='cam'); c.wob(0,2,'sway',1.5,5)
    d=s.actor('x54',cast=pal(58,h=1.05,top='4f9d5a',outfit='sweater',style='afro',hair='2d2433',skin='8c5a3c'),at=(1.42,1.1,0),yaw=-6,emo='wow',pose='rest'); d.do(.10,dur=.14,emo='closed',R=(16,20,12,'flat',-30)); d.do(.24,dur=.58,ease='in',rot=84); c.do(.62,dur=.15,look=(1,-.4),emo='curious')
    D(s,55,(-2.35,2.0,0),'clap',yaw=30,ph=.4); D(s,56,(2.3,2.2,0),'pump',yaw=-30,ph=.1,emo='laugh'); s.cam(0,.50,.50,1.62); s.cam(0,.50,.50,1.7,dur=s.dur,ease='lin'); s.shake(.8,9,.3); s.sfx(.8,'money_thud',-6); s.sfx(0,'crowd_cheer',-6)

@shot('D07','d03-0.10')
def _(s): # drunk on it, he calls her over
    s.plate('rink_cu_l',blur=3); plight(s,1.25,1.3); ballspots(s,20,size=34)
    y=s.actor('you',**YC,yaw=20,emo='grin',look='cam',R=(24,-6,26,'grip',0)); y.hold(0,'R',PR.fan((1,5,20,20),19)); y.laugh(0,.5,.7)
    y.do(.05,dur=.25,yaw=30,look=(.55,.1),emo='yell'); y.do(.15,dur=.25,L=(26,24,14,'open',0)); y.wob('d03:Get-0.1','d03:Tell','side',4,2.4); y.do('d03:Get',dur=.2,ease='snap',L=(6,10,30,'open',0),emo='grin'); y.do('d03:over',dur=.2,ease='snap',L=(26,22,20,'open',0)); y.do('d03:here',dur=.2,ease='snap',L=(4,8,30,'open',0),lean=6)
    s.cam(0,.52,.46,1.08); s.cam(0,.55,.46,1.16,dur=s.dur)

@shot('D08','d03:Tell-0.06')
def _(s): # Nora, alone at the rail, fixing the string of lights she hung. the spotlight finds her
    s.plate('rink_cu_r',blur=4); k=s.T('d04')-.18
    def lf(t):
        x=smooth((t-k)/.16); return dict(dir=(lerp(.75,-.35,x),lerp(-.45,-.95,x)),tint=tuple(lerp(a,b,x) for a,b in zip((.74,.72,.98),(1.12,1.06,1.0))),shade=soft(tuple(lerp(a,b,x) for a,b in zip((.45,.40,.85),(.50,.40,.82)))),rim=tuple(lerp(a,b,x) for a,b in zip((1.,.45,.8),(.5,.8,1.))))
    s.light(fn=lf); ballspots(s,20,size=34)
    n=s.actor('nora',**NC,yaw=-14,emo='neutral',look=(-.1,.75),R=(20,20,20,'pinch',0),L=(20,14,20,'pinch',0)); n.do('d03:what',dur=.25,look=(-.75,.1),emo='curious'); n.do('d03:we+0.1',dur=.3,emo='worried')
    n.do(k,dur=.12,ease='snap',emo='shock',look='cam',L=(12,-20,24,'open',0),R=(12,-8,26,'claw',0),lean=-4,sh=5); n.do(k+.45,dur=.3,emo='nervous',look=(-.8,.05)); drop=k+.02
    for i,(at,yw) in enumerate((((2.15,2.7,0),-50),((-.35,3.0,0),20),((3.1,3.6,0),-40))): # heads turn
        x=s.actor(f'x{60+i}',cast=pal(60+i),at=at,yaw=yw+50*(1 if i!=1 else -1),emo='happy',look='cam',blur=5); x.do(k-.1+.13*i,dur=.3,yaw=yw*.8,look='nora',emo='curious')
    def cone(c,t):
        x=smooth((t-k)/.10)
        if x>0: px,py=n.root(t)[:2]; c.drawPath(poly([(px-120,-300),(px+20,-300),(px+430,1500),(px-430,1500)]),fill('fff2d8',.24*x,blur=26,blend=sk.BlendMode.kScreen))
    s.prop(cone,'back')
    def st(c,t):
        A=hpt(n,'handR',t); B=hpt(n,'handL',t); kk=A[2]; u=max(0,t-drop)
        if u<=0: bulbs(c,A,B,14*kk,kk*.8,1.,t)
        else: f=min(1,.5*9.8*u*u/1.0); bulbs(c,A,(lerp(B[0],A[0]-6*kk+14*kk*math.sin(u*7)*math.exp(-1.6*u),smooth(u/.5)),lerp(B[1],A[1]+62*kk,min(1,f*1.4))),lerp(14,3,min(1,f))*kk,kk*.8,1.,t)
    s.prop(st,'front'); s.sfx(k,'record_scratch',-7); s.cam(0,.53,.44,1.05); s.cam(k,.53,.44,1.26,dur=.35,ease='out'); s.cam(k+.35,.53,.44,1.32,dur=1.5,ease='lin')

@shot('D09','d05-0.08')
def _(s): # he tows her out onto the floor; she is half a step behind all the way
    s.plate('rink_mid',blur=2); party(s,ph=.2); bgcrowd(s,seed=3,orb=3,kinds=('clap','pump','clap','both'))
    e=min(s.dur-.25,2.1); y=s.actor('you',(1.10,.62,0),yaw=-60,emo='laugh',look='cam',L=(8,-24,-36,'grip',0),order=5000); n=s.actor('nora',(1.81,.74,0),yaw=-60,emo='nervous',look='cam',L=(4,-24,38,'grip',0),order=5001)
    y.walk(0.02,e,(-.62,.62,0),turn=36); n.walk(.05,e+.05,(.44,.74,0),turn=-26); y.laugh(.2,s.dur,.7); n.do(.5,look=(-.4,-.6)); n.do(1.2,look=(.7,.2),emo='worried'); grab(n,'L',y,'L',-1,e-.12)
    y.do(e-.1,dur=.35,L=(6,-24,20,'relax',0),R=(22,-2,28,'open',-30)); n.do(e,dur=.35,pose='clasp'); n.do(e+.05,look='you',emo='nervous')
    y.do(.9,look=(.9,.1)); y.do(1.4,look='cam')
    s.cam(0,.67,.52,1.5); s.cam(.05,.51,.52,1.55,dur=e,ease='smooth')

@shot('D10','d05:Like-0.08')
def _(s): # does an impression of her on the bleachers, for laughs
    s.plate('rink_cu_l',blur=4); plight(s,1.25,2.0); ballspots(s,20,size=34)
    y=s.actor('you',px=(900,1640),ppm=880,yaw=22,emo='laugh',look=(.5,0),R=(20,-2,30,'open',-30),L=(11,-6,28,'open',-30)); n=s.actor('nora',px=(1560,1660),ppm=850,yaw=-30,emo='worried',look='you',pose='clasp',order=0,crouch=.03)
    y.wob(0,1.0,'hyaw',12,2.6); y.do('d05:bleachers-0.1',dur=.2,ease='snap',R=(-15,-15,16,'flat',0),L=(12,-10,24,'open',-40),look='cam',hroll=-9,emo='grin'); y.do('d05:bleachers+0.35',dur=.25,emo='laugh',lean=-7)
    n.do('d05:Like',dur=.4,emo='sad',look=(-.2,-.8),lean=4); n.do('d05:bleachers+0.2',dur=.3,look=(.6,.2),emo='worried')
    s.cam(0,.51,.46,1.12); s.cam(0,.53,.46,1.22,dur=s.dur,ease='lin')

# ---------------------------------------------------------------- just friends
def lampwalk(s,y,lamp,warm=(1.12,.93,.72),cold=(.56,.62,.94)):
    """walking under street lamps: key direction, warmth and shadow all follow his distance to the nearest lamp"""
    def f(t):
        X=y.pos.at(t); u,v=s.project(X[0],X[1],1.2); w=[(math.dist(X[:2],l),l) for l in lamp]; tot=[0,0]; k=0
        for d,l in w: a,b=s.project(l[0],l[1],3.4); g=1/(.5+d*d*.30)**1.2; n=math.hypot(a-u,b-v)+1; tot[0]+=g*(a-u)/n; tot[1]+=g*(b-v)/n; k+=g
        k=clamp(k*.62); return dict(dir=(tot[0]*1.0,min(tot[1],-.12)),tint=tuple(lerp(a,b,k) for a,b in zip(cold,warm)),shade=soft(tuple(lerp(a,b,k) for a,b in zip((.44,.46,.86),(.46,.36,.62)))),rim=(1.,.76,.45))
    s.light(fn=f); return s
def breathfog(s,a,hz=.42,side=1):
    def f(c,t):
        x,y,k=hpt(a,'head',t)
        for i in(0,1):
            u=((t+s.t0)*hz+i*.5)%1
            if i==0 or 1: c.drawCircle(x+side*k*(20+26*u),y+k*(14-16*u),k*(3+9*u),fill('e6ecff',.26*math.sin(_pi*u)**1.2,blur=max(1,k*3)))
    s.prop(f,'mid'); return s
def pxroam(a,x,y,ppm):
    """plate-pixel close-up actor that can still walk with real bones (world metres → pixels at this scale)"""
    def root(t): X=a.pos.at(t); k=1/(1+.22*X[1]); return x+X[0]*ppm*k,y-(1-k)*ppm*1.1,ppm*k,.10
    a.root=root; a.shadow=0; return a
def noracu(s,n,small,**k):
    """same frame every time, and every time she fills less of it"""
    s.plate('rink_cu_r',blur=4+small*2); return s.actor('nora',px=(1200,1640+50*small),ppm=900-70*small,yaw=-20,crouch=.10*small,lean=5*small,pose='clasp',**k)
@shot('D11','d06-0.20')
def _(s): # she tries to make it a joke
    n=noracu(s,0,0,emo='nervous',look=(-.8,.15)); plight(s,1.25,.6); ballspots(s,20,size=34); [dancer(s,64+i,p,'clap',yaw=[-40,30][i],ph=.3*i,blur=6,emo='grin') for i,p in enumerate([(2.3,2.9,0),(-.3,3.2,0)])]
    n.do('d06-0.12',dur=.2,look=(-.75,.1),emo='nervous'); n.do('d06:just',dur=.3,look=(-.2,-.35),hroll=5); n.do('d06:friends+0.1',dur=.3,look=(-.8,.1),emo='gentle',blush=.6); n.do('d06:friends+0.55',dur=.35,emo='worried',look=(-.75,.05))
    s.cam(0,.54,.45,1.12); s.cam(0,.54,.45,1.2,dur=s.dur)

@shot('D12','d07-0.10')
def _(s): # the hundred goes up like a trophy, over her head
    s.plate('rink_mid',blur=4); party(s,ph=1.6,w=1.8); bgcrowd(s,seed=4,orb=1,emo='wow')
    y=s.actor('you',YOU,yaw=24,emo='wow',look='down',R=(6,-32,18,'fist',0),bulge=1); n=s.actor('nora',(.62,.74,0),yaw=-24,emo='worried',look='you',pose='clasp'); T0=s.T('d07:hundred')-.1
    hundred(s,y,T0,w=24,rot=-4); y.do(T0,dur=.34,ease='snap',R=(29,40,6,'pinch',0),bulge=0,emo='laugh',look='cam',lean=-6); n.do(T0+.12,dur=.3,look=(-.7,.75)); n.do(T0+.9,dur=.4,emo='sad',look=(-.2,-.8))
    y.jump(T0+.4,.10,.34); s.prop(lambda c,t:PR.burst(c,*hpt(y,'handR',t)[:2],t-T0-.2,r=190,n=13),'front'); s.sfx(T0,'crinkle_100',-1); s.cam(0,.40,.62,2.3); s.cam(T0,.46,.45,1.62,dur=.35,ease='out'); s.cam(T0+.4,.46,.45,1.7,dur=1.4,ease='lin')

@shot('D13','d07:The-0.06')
def _(s): # the whole rink goes off. one person in the middle does not move
    s.plate('rink_wide'); party(s,ph=2.6,w=2.4,wide=True,a=.42); T=s.dur
    y=s.actor('you',(-.35,1.1,0),yaw=14,emo='laugh',look='cam',R=(20,44,8,'pinch',0),L=(24,30,8,'fist',0)); hundred(s,y,0,w=30); n=s.actor('nora',(.62,1.0,0),yaw=-8,emo='sad',look='down',pose='clasp',crouch=.05)
    for i,(p,k) in enumerate([((-1.75,.9),'both'),((2.35,.35),'pump'),((-2.7,1.9),'pumpL'),((3.1,1.6),'both'),((-1.3,2.9),'roof'),((.35,3.3),'both'),((1.7,3.2),'pump'),((-3.6,2.9),'both'),((3.6,3.3),'roof'),((-.6,4.4),'both'),((2.6,4.6),'pump'),((-3.2,.1),'pump')]):
        x=dancer(s,70+i,(*p,0),k,yaw=(-p[0]*16),ph=i*.31,emo=['laugh','wow','yell','happy'][i%4]); [x.jump(j*.62+.17*(i%4)+.05,.16+.03*(i%3),.4) for j in range(5)]
    c=skates(s.actor('chase',(-3.9,.7,0),yaw=80,emo='yell',R=(34,20,4,'fist',0),L=(34,20,4,'fist',0))); c.do(0,dur=T,ease='out',at=(-2.5,-.7,0)); stroke_q(c,lambda t:.6*clamp(1.6-t),arms=False); c.do(T*.3,dur=.7,yaw=20)
    confetti(s,.05,130,3,v=330); s.sfx(0,'crowd_cheer',-2); s.sfx(.05,'pop',-4); s.cam(0,.52,.52,1.28); s.cam(0,.535,.565,1.72,dur=T,ease='smooth'); s.shake(0,8,.5)

@shot('D14','d08-0.14')
def _(s): # again!
    s.plate('rink_cu_l',blur=3); plight(s,2.0,.3); ballspots(s,20,size=34)
    y=s.actor('you',**YC,yaw=18,emo='laugh',look=(.35,0),R=(29,30,14,'pinch',0),L=(8,-20,22,'relax',0)); hundred(s,y,0,w=21); c=s.actor('chase',px=(640,1610),ppm=720,yaw=30,emo='laugh',look='cam',order=0,L=(6,2,24,'flat',0),R=(20,26,8,'fist',0)); c.laugh(0,2); y.laugh(0,s.dur,1.3)
    y.do('d08-0.02',dur=.14,ease='snap',L=(6,-6,42,'point',0),lean=9,emo='yell'); y.do('d08.end-0.1',dur=.25,emo='laugh',lean=0)
    s.cam(0,.50,.46,1.12); s.cam('d08-0.05',.52,.46,1.32,dur=.2,ease='out')

@shot('D15','d09-0.18')
def _(s): # smaller. the smile is gone
    n=noracu(s,0,.75,emo='worried',look=(-.75,.1)); plight(s,1.25,2.2); ballspots(s,20,size=34); [dancer(s,64+i,p,'both',yaw=[-40,30][i],ph=.3*i,blur=7,emo='laugh') for i,p in enumerate([(2.3,2.9,0),(-.3,3.2,0)])]
    n.do('d09-0.05',dur=.3,emo='sad',look=(-.3,-.5)); n.do('d09:friends',dur=.35,look=(-.1,-.95),sh=4); n.do('d09.end+0.0',dur=.3,look=(-.7,.05),emo='hurt')
    s.cam(0,.54,.45,1.12); s.cam(0,.54,.45,1.17,dur=s.dur)

@shot('D16','d10-0.08')
def _(s): # the chant, seen from inside it: a wall of open mouths and phones
    s.plate('rink_mid',blur=5); party(s,ph=3.4,w=2.4,a=.4); H=['d10','d10:Again#2','d10:Again#3']
    P=[(-1.75,.75,14),(-.92,.52,8),(0.02,.42,0),(.92,.54,-8),(1.78,.8,-14),(-1.35,1.45,10),(-.45,1.35,4),(.5,1.35,-4),(1.38,1.5,-10)]
    for i,(x,yy,yw) in enumerate(P):
        a=s.actor(f'c{i}',cast=pal(83+i),at=(x,yy,0),yaw=yw,emo=['grin','laugh','happy'][i%3],look='cam',speaker='CROWD',R=(21,20,12,'fist',0),L=(6,-34,10,'relax',0) if i%2 else (21,14,14,'fist',0)); dy=.035*(i%4)
        if i in(1,4,6): a.do(0,dur=.01,L=(18,18,26,'grip',0)); a.hold(0,'L',lambda c,act,h,g:(c.translate(0,2),PR.phone(c,back_=True),c.drawCircle(-2,-12,9,fill('ffffff',.5,blur=5))))
        for h in H: a.do(s.T(h)-.13+dy,dur=.12,R=(21,12,14,'fist',0),crouch=.10); a.do(s.T(h)-.01+dy,dur=.11,ease='snap',R=(21,42,8,'fist',0),crouch=0,lean=7); a.do(s.T(h)+.15+dy,dur=.12,lean=0)
    for i,h in enumerate(H): s.shake(h,7,.25); s.cam(s.T(h)-.02,.5,.50-.01*i,[1.45,1.62,1.8][i],dur=.12,ease='out') if i else s.cam(0,.5,.50,1.45)
    s.sfx(0,'crowd_cheer',-7)

@shot('D17','d11-0.08')
def _(s): # five times. every flash of the light: one more bill, and less of her
    s.plate('rink_mid',blur=4); T=s.dur; F=[T*x for x in(0,.21,.41,.60,.79)]
    def lf(t): i=max(j for j in range(5) if t>=F[j]-1e-6); d=[(-.9,-.5),(.9,-.45),(-.35,-.95),(.95,-.7),(-.8,-.35)][i]; return dict(dir=d,tint=GEL[i%4],shade=soft(GELSH[i%4]),rim=GELRIM[i%4])
    s.light(fn=lf); beams(s,MIDL,a=.25); [dancer(s,90+i,p,k,yaw=yw,ph=.4*i,emo='laugh',blur=5) for i,(p,k,yw) in enumerate([((-2.4,2.6,0),'both',30),((-1.1,3.0,0),'pump',12),((1.7,3.1,0),'both',-12),((3.0,2.7,0),'clap',-30)])]
    n=s.actor('nora',(.28,.55,0),yaw=-10,emo='worried',look=(-.8,.1),pose='clasp')
    for i,t0 in enumerate(F):
        n.do(t0,dur=.09,at=(.28,.55+.62*i,0),crouch=.055*i,lean=3.2*i,sh=1.4*i,emo=['worried','sad','hurt','hurt','ashamed'][i],look=[(-.8,.1),(-.5,-.4),(-.6,0),(0,-.8),(0,-1)][i],hroll=[0,4,-3,5,0][i]); n.wob(t0+.06,t0+.06+T*.15,'mopen',.24,3.2+.4*i)
    y=s.actor('you',px=(330,2140),ppm=1050,yaw=158,emo='laugh',R=(20,34,14,'grip',0),layer=1); y=y; y.do(0,dur=.01,L=(14,40,10,'grip',0))
    for i,t0 in enumerate(F): hundred(s,y,t0,'R' if 1 else 'L',w=26,n=i+1); y.do(t0,dur=.12,ease='snap',R=(20,38,14,'grip',0)); y.do(t0+.14,dur=.12,R=(20,30,14,'grip',0)); s.sfx(t0+.02,'crinkle_100',-5+i*.5)
    def fl(c,t):
        for i,t0 in enumerate(F):
            u=t-t0
            if 0<=u<.16: c.drawRect(sk.Rect.MakeWH(1920,1080),fill(BEAMC[i%4],.42*(1-u/.16),blend=sk.BlendMode.kScreen))
    s.prop(fl,'screen'); s.cam(0,.52,.50,1.42); s.cam(0,.52,.50,1.30,dur=T,ease='lin')

@shot('D18','d11:You#2-0.06')
def _(s): # laughing, bills over his head, and she backs out of the light behind him
    s.plate('rink_mid',blur=3); party(s,ph=.9,w=1.9); w0=s.T('d11:waving')
    y=s.actor('you',(-.42,.25,0),yaw=8,emo='laugh',look='cam',R=(20,34,14,'grip',0),L=(20,30,12,'fist',0)); y.laugh(0,s.dur,1.4); y.hold(0,'R',lambda c,act,h,g:[(c.save(),c.rotate((i-2)*19+4*math.sin(act.q['t']*9)),c.translate(0,-10),c.rotate(90),PR.bill(c,100,21,bend=.4*math.sin(act.q['t']*8+i)),c.restore()) for i in range(5)])
    f=y.q
    def q(t):
        q=f(t); k=smooth((t-w0+.2)/.3); a=(t+s.t0)*2*_pi*1.25; q['handR']=[20+13*math.sin(a)*k,36+5*math.cos(2*a)*k,12]; q['wristR']+=22*math.cos(a)*k; q['sway']+=3*math.sin(a)*k; q['side']+=5*math.sin(a)*k; q['crouch']+=.05+.05*math.cos(2*a); return q
    y.q=q
    n=s.actor('nora',(1.12,1.15,0),yaw=-22,emo='ashamed',look='down',pose='clasp',crouch=.06); n.do(w0,dur=.3,emo='hurt',look='you'); n.do(w0+.7,dur=.4,emo='sad',look='down')
    c=skates(s.actor('chase',(-1.45,1.05,0),yaw=22,emo='laugh',look='you')); dance(c,'both',.3); [dancer(s,96+i,p,k,yaw=yw,ph=.35*i,emo='laugh') for i,(p,k,yw) in enumerate([((-2.7,2.4,0),'pump',20),((.2,2.9,0),'both',0),((2.6,2.5,0),'clap',-24)])]
    confetti(s,.0,60,8,v=300); s.sfx(w0,'bills_flutter',-5); s.cam(0,.44,.47,1.6); s.cam(w0-.1,.52,.50,1.36,dur=max(.6,s.dur-w0),ease='smooth')

@shot('D19','d11b-0.10')
def _(s): # the party runs down like a clock. rack focus: the bill → the girl behind it
    s.plate('rink_mid',blur=8,grade=dict(sat=.8)); party(s,ph=1.9,a=.26); K=s.T('d11b:always')-.15; E=.7
    for i,(p,k,yw) in enumerate([((-2.5,2.7,0),'both',20),((-1.2,3.3,0),'pump',10),((2.5,2.9,0),'roof',-24)]): dancer(s,96+i,p,k,yaw=yw,ph=.35*i,emo='laugh',blur=6)
    orbit(s,33,3.6,.42,blur=6,look=pal(47))
    n=s.actor('nora',(.72,.75,0),yaw=-24,emo='sad',look='down',pose='clasp',blur=9); n.do(K,dur=E,blur=0); n.do(K+.35,dur=.4,look=(-.75,.35),emo='blank')
    y=s.actor('you',px=(275,2130),ppm=1080,yaw=158,emo='happy',R=(24,30,14,'pinch',0),L=(8,-38,8,'relax',0),layer=1); hundred(s,y,0,'R',w=34,rot=-9); y.do(K,dur=E,blur=11)
    s.cam(0,.45,.50,1.5); s.cam(0,.50,.49,1.72,dur=s.dur,ease='smooth')

@shot('D20','d12-0.12')
def _(s): # it crosses Nora's
    s.plate('rink_cu_r',blur=9,grade=dict(sat=.62,bright=-.03))
    s.light(fn=lambda t:dict(dir=(lerp(.95,-.45,smooth(t/max(.8,s.dur*.8))),-.62),tint=(.96,.94,1.05),shade=soft((.44,.42,.84)),rim=(.6,.65,1.)))
    n=s.actor('nora',**NC,yaw=-18,emo='blank',look=(-.75,.45),pose='clasp'); n.do(.25,dur=.4,emo='worried',look=(-.75,.4)); n.do('d12:crosses',dur=.3,eye=1.15,browa=9,gloss=.7,mopen=.12); n.do('d12:Nora',dur=.35,look=(-.45,-.45)); n.do('d12:Nora+0.45',dur=.25,look=(-.85,.05),gloss=1.)
    s.hand=.5; s.cam(0,.54,.43,1.25); s.cam(0,.54,.42,1.55,dur=s.dur,ease='smooth')

# ---------------------------------------------------------------- she works it out: no music, nobody moves
FROZ=dict(sat=.60,bright=-.035)
def frozen(s,seed=0,look='nora',marks=((-3.0,2.5),(-1.75,2.9),(.15,3.3),(1.75,2.7),(3.0,3.0)),blur=0):
    P=['rest','clasp','crossed','hidemouth','rest','tummy']; out=[]
    for i,(x,y) in enumerate(marks): a=s.actor(f'z{i}',cast=pal(10+seed+i),at=(x,y,0),yaw=clamp(-x*14,-45,45),emo=['worried','blank','nervous','ashamed','curious'][(i+seed)%5],pose=P[(i+seed)%6],look=look,blur=blur); out.append(a)
    return out
@shot('D21','d13-0.16')
def _(s): # the two of them in the dead quiet. his fan of hundreds sinks. somebody on skates is still rolling
    s.plate('rink_mid',blur=4,grade=FROZ); still(s,(-.75,-.62)); beams(s,MIDL,a=.13); ballspots(s,30,a=.2); Z=frozen(s,marks=((-3.0,2.5),(-1.85,2.7),(2.05,2.7),(3.0,3.0)))
    r=skates(s.actor('roll',cast=pal(33),at=(-2.6,3.6,0),yaw=70,emo='frozen',look=(-.3,0),R=(30,-6,6,'open',0),L=(30,-10,6,'open',0),order=-1)); r.do(0,dur=s.dur+1.5,ease='out',at=(2.4,3.7,0)); r.wob(0,s.dur,'side',3,.9)
    y=s.actor('you',YOU,yaw=32,emo='grin',look='nora',R=(24,24,14,'grip',0)); hundred(s,y,0,w=19,n=5,glow=0); n=s.actor('nora',NORA,yaw=-32,emo='worried',look=(-.55,.45),pose='clasp')
    n.do('d13:only',dur=.4,R=(-4,-16,34,'open',-10),look=(-.6,-.5)); n.do('d13:pays',dur=.3,look='you'); n.do("d13:somebody's",dur=.35,emo='hurt',lean=5); n.do("d13:lying",dur=.4,R=(-15,-15,16,'flat',0),L=(-14,-18,18,'flat',0))
    y.do('d13:pays',dur=.7,ease='smooth',R=(14,-8,26,'grip',0),emo='happy'); y.do("d13:somebody's+0.2",dur=.4,emo='curious',lean=-2); y.do('d13:lying+0.1',dur=.5,emo='nervous',R=(8,-22,20,'grip',0))
    s.hand=.6; s.cam(0,.52,.52,1.55); s.cam(0,.52,.51,1.76,dur=s.dur)

@shot('D22',"d13:That's-0.08")
def _(s): # her voice goes
    s.plate('rink_cu_r',blur=9,grade=FROZ); still(s,(-.6,-.6)); [a.do(0,dur=.01) for a in frozen(s,2,marks=((2.4,3.1),(-.5,3.4)),blur=7)]
    n=s.actor('nora',**NC,yaw=-20,emo='hurt',look=(-.8,.05),R=(-15,-15,16,'flat',0),L=(-14,-18,18,'flat',0)); n.do('d13:how',dur=.3,look=(-.5,-.35)); n.do('d13:right',dur=.25,look=(-.85,.08),browa=15,lean=4,hroll=-5); n.do('d13.end',dur=.5,tear=.35,lean=0); n.tremble('d13:works',s.dur,.35)
    s.hand=.5; s.cam(0,.54,.43,1.38); s.cam(0,.54,.43,1.5,dur=s.dur)

@shot('D23','d14-0.10')
def _(s): # we watch it reach him while she talks
    s.plate('rink_cu_l',blur=8,grade=FROZ); still(s,(.65,-.6)); frozen(s,4,marks=((-2.6,3.6),(1.2,3.6)),look='you',blur=7)
    y=s.actor('you',**YC,yaw=18,emo='nervous',look=(.6,.05),R=(18,-6,26,'grip',0)); hundred(s,y,0,w=19,n=5,glow=0); y.do('d14:now',dur=.35,emo='curious',look=(.2,-.7)); y.do('d14:you',dur=.4,emo='worried',look=(.6,.05)); y.do('d14:know',dur=.35,emo='scared',R=(12,-26,22,'grip',0),lean=-3)
    s.hand=.5; s.cam(0,.50,.45,1.18); s.cam(0,.50,.44,1.32,dur=s.dur)

@shot('D24','d14:Now#2-0.10')
def _(s): # everybody knows. nobody can look at her
    s.plate('rink_wide',grade=dict(sat=.55,bright=-.05)); still(s,(-.5,-.75)); beams(s,WIDL,a=.12); ballspots(s,40,a=.2,size=11)
    n=s.actor('nora',(.72,1.0,0),yaw=-14,emo='hurt',look='you',pose='chest2'); y=s.actor('you',(-.50,1.0,0),yaw=36,emo='worried',look='nora',R=(8,-26,20,'grip',0)); hundred(s,y,0,w=19,n=5,glow=0)
    R=[(-2.35,.25),(-2.6,1.7),(-1.9,2.8),(-.7,3.3),(.6,3.5),(1.9,3.2),(2.8,2.3),(2.6,.9)]
    for i,(x,yy) in enumerate(R):
        a=s.actor(f'z{i}',cast=pal(70+i),at=(x,yy,0),yaw=clamp(-x*24,-60,60),emo=['worried','blank','ashamed','nervous'][i%4],pose=['rest','clasp','crossed','rest','hidemouth'][i%5],look='nora'); a.do(s.T('d14:everybody')+.09*((i*5)%8),dur=.35,look='down',emo='ashamed',hyaw=[-18,20][i%2])
    c=skates(s.actor('chase',(-1.25,2.3,0),yaw=30,emo='dry',look='nora',pose='rest')); c.do('d14:everybody+0.2',dur=.35,look=(-.7,.4),pose='scratch',emo='nervous')
    n.do('d14:everybody',dur=.35,look=(-.9,.1),hyaw=-10); n.do('d14:everybody+0.45',dur=.4,look=(.9,.1),hyaw=14); n.do('d14:knows+0.1',dur=.3,emo='cry',look='down',L=(-13,-28,22,'grip',0),R=(-12,-27,23,'grip',0))
    def pool(c,t): u,v=s.project(.72,1.0); pm=s.ppm(.72,1.0); c.drawOval(sk.Rect.MakeLTRB(u-pm*.85,v-pm*.22,u+pm*.85,v+pm*.24),fill('ffe9d0',.34,blur=14,blend=sk.BlendMode.kScreen)); c.drawPath(poly([(u-30,-200),(u+40,-200),(u+pm*.85,v),(u-pm*.85,v)]),fill('fff0dc',.10,blur=18,blend=sk.BlendMode.kScreen))
    s.prop(pool,'back'); s.hand=.5; s.cam(0,.545,.56,1.95); s.cam(0,.54,.54,1.5,dur=max(1.4,s.dur),ease='out')

@shot('D25','d15-0.14')
def _(s): # she walks straight past us
    s.plate('rink_mid',blur=5,grade=FROZ); still(s,(-.75,-.6)); beams(s,MIDL,a=.10); frozen(s,1,marks=((-3.0,2.6),(-1.5,3.0),(2.6,3.0)))
    n=s.actor('nora',(.55,.55,0),yaw=20,emo='cry',look='down',order=5000); d=min(1.3*s.dur,1.75); n.walk(0,s.dur+.15,(.55+.22*d,.55-d,0)); n.do(.3,dur=.3,R=(-10,21,19,'fist',0)); n.do(.3+.75,dur=.4,R=(5,-43,5,'relax',0))
    y=s.actor('you',(-.55,.75,0),yaw=40,emo='worried',look='nora',R=(8,-26,20,'grip',0)); hundred(s,y,0,w=19,n=5,glow=0); y.do('d15-0.05',dur=.25,emo='scared',L=(2,-6,42,'open',0),lean=9,yaw=32); y.do(.35,dur=.01,sh=2)
    s.hand=.8; s.cam(0,.52,.50,1.5); s.cam(0,.54,.50,1.42,dur=s.dur)

@shot('D26','d15:Nora#2-0.10')
def _(s): # the crowd opens for her. he runs three steps and stops at the edge of the light
    s.plate('rink_wide',grade=dict(sat=.5,bright=-.06)); still(s,(-.3,-.85)); ballspots(s,40,a=.16,size=11); frozen(s,0,marks=((-1.9,3.2),(-2.6,4.4),(1.25,3.0),(1.75,4.4),(2.9,2.6),(-3.3,2.2)))
    n=s.actor('nora',(-.05,2.6,0),yaw=180,emo='cry',look='down'); n.walk(-.3,s.dur+.3,(-.25,2.6+1.25*(s.dur+.6),0)); y=s.actor('you',(.55,-.5,0),yaw=150,emo='scared',look=(0,.1),R=(8,-24,20,'grip',0)); hundred(s,y,0,w=19,n=5,glow=0)
    y.walk(-.1,min(.75,s.dur*.8),(.28,1.25,0),run=True); y.do(min(.75,s.dur*.8),dur=.3,L=(6,4,40,'open',0),lean=6)
    PR_=PR.Falling([(.25,*s.project(.5,-.1,.95),-120,-160,100),(.42,*s.project(.45,.2,.95),90,-130,100)],s.project(.5,.1)[1],w=40,g=1300,seed=6,spread=16); s.prop(lambda c,t:PR_.draw(c,t),'back')
    s.hand=.7; s.cam(0,.60,.56,1.5); s.cam(0,.58,.53,1.72,dur=max(1,s.dur))

@shot('D27','d15:friends-0.12')
def _(s): # asking for the one thing he could check
    s.plate('rink_cu_l',blur=8,grade=FROZ); still(s,(.7,-.5),shade=(.40,.38,.80)); frozen(s,3,marks=((-2.8,3.6),),look='you',blur=7)
    y=s.actor('you',**YC,yaw=18,emo='scared',look=(.6,.1),L=(4,-10,34,'open',0),R=(6,-32,16,'relax',0)); y.do("d15:still",dur=.3,emo='nervous',smile=.7,lean=4); y.do('d15:friends+0.1',dur=.35,L=(-14,-16,18,'flat',0),browa=13,hroll=6); y.do('d15:right',dur=.25,emo='hurt',smile=.35,look=(.78,.05),hroll=0); y.tremble(.2,s.dur,.3)
    s.hand=.6; s.cam(0,.50,.44,1.3); s.cam(0,.50,.44,1.45,dur=s.dur)

@shot('D28','d16-0.28')
def _(s): # at the edge of the dark, over her shoulder. calm. then gone
    s.plate('rink_cu_r',blur=9,grade=dict(sat=.38,bright=-.13)); s.light(fn=lambda t:dict(dir=(-.92,-.35),tint=(.80,.80,1.0),shade=soft((.30,.28,.70)),rim=(.95,.75,.9)))
    n=pxroam(s.actor('nora',(0,0,0),yaw=-128,emo='sad',look='down'),1180,1640,900); n.do(.05,dur=.35,hyaw=64,look=(.2,.1),emo='tired',dark=0,slump=.2); n.do('d16:No+0.05',dur=.25,emo='sad',browa=7,smile=-.2,hpitch=-6); n.do('d16:not',dur=.3,look=(.15,.05),tear=.8); e=s.T('d16.end')+.06
    n.do(e,dur=.35,hyaw=0,look='down'); n.walk(e+.18,e+2.2,(2.1,1.0,0)); s.fade(e+.3,e+2.3,0,.25)
    s.hand=.4; s.cam(0,.54,.43,1.22); s.cam(0,.54,.43,1.32,dur=max(1.5,s.dur))

@shot('D29','d17-0.10')
def _(s): # he does not want to, but his hand is already going
    s.plate('rink_cu_l',blur=9,grade=dict(sat=.45,bright=-.08)); still(s,(.35,-.8),shade=(.38,.36,.78))
    y=s.actor('you',**YC,yaw=10,emo='worried',look=(.6,.05),pose='rest'); y.do('d17:check',dur=.4,look=(-.25,-.9),emo='scared'); y.do('d17:check+0.15',dur=.6,R=(9,-30,20,'claw',0)); y.do('d17:pocket-0.35',dur=.4,R=(0,-22,19,'claw',0),sh=3)
    s.hand=.4; s.cam(0,.49,.46,1.18); s.cam(0,.485,.50,1.4,dur=s.dur,ease='in')

@shot('D30','d17:pocket-0.12')
def _(s): # the flat pocket. his hand goes in and keeps going
    s.plate('rink_cu_l',blur=12,grade=dict(sat=.45,bright=-.08)); still(s,(.35,-.8),shade=(.38,.36,.78))
    y=s.actor('you',**YC,yaw=8,emo='worried',look=(-.25,-.9),R=(0,-14,19,'relax',0),L=(8,-42,2,'relax',0)); p=y.point('pocket',0); y.do(0,dur=.30,ease='out',R=(0,-23,15,'fist',0)); inpocket(s,y,.0,max(.5,s.dur-.30)); y.wob(.3,s.dur-.35,'bulge',.35,2.6); y.do(s.dur-.40,dur=.36,ease='smooth',R=(0,-20,30,'open',35))
    s.hand=.3; s.cam(0,p[0]-20,p[1]-70,2.7); s.cam(0,p[0]-20,p[1]-80,2.95,dur=s.dur)

@shot('D31','d18-0.10')
def _(s): # nothing
    s.plate('rink_empty'); a=s.mark('alone'); a=(a[0]+.28,a[1],a[2]); y=s.actor('you',a,yaw=-8,emo='hurt',look='down',R=(2,-22,30,'open',30)); y.do(.75,dur=.5,emo='sad',R=(5,-40,8,'relax',0)); y.do(1.6,dur=.5,look=(-.8,.3))
    r=random.Random(3); B=[(a[0]+r.uniform(-1.1,1.1),a[1]+r.uniform(-.9,.7),r.uniform(-70,70)) for _ in range(9)]
    def floor(c,t):
        for x,yy,ro in B:
            if abs(x-a[0])<.3 and abs(yy-a[1])<.3: continue
            u,v=s.project(x,yy); k=s.ppm(x,yy)*.17; c.save(); c.translate(u,v); c.scale(1,.34); c.rotate(ro); PR.bill(c,100,k,bend=.1,ink=1.6); c.restore()
        A=s.project(a[0]+.7,a[1]-.5); Bq=s.project(a[0]+1.7,a[1]-.15); bulbs(c,A,Bq,10,s.ppm(*a[:2])/115,0.)
    s.prop(floor,'back'); s.hand=.4; u,v=s.project(*a[:2]); s.cam(0,.5+.6*(u/PW-.5),.53,1.55); s.cam(0,.5+.4*(u/PW-.5),.52,1.24,dur=max(1.6,s.dur),ease='out')

# ---------------------------------------------------------------- the long way home
_w0=when('d18.end')+.16; _w1=when('d19:You#2')-.10; LAMPS=[(-9.6,.55),(3.9,.55),(13.7,.55),(-3.,-7.9),(10.5,-7.9)]
@shot('D32',_w0)
def _(s): # small under the lamps
    s.plate('street_n_wide'); v=.95; x0=3.9-v*s.dur*(.62 if s.dur<3 else .55); y=s.actor('you',(x0-.4,.32,0),yaw=70,emo='tired',look='down',pose='rest',lean=6); y.walk(-.4,s.dur+.4,(x0+v*(s.dur+.4),.32,0),stride=.46,swing=.55)
    lampwalk(s,y,LAMPS); breathfog(s,y); s.sfx(0,'footsteps_walk',-9); s.sfx(0,'wind_soft',-12); a,b=s.project(3.9,.2,1.0); s.hand=.5; s.cam(0,a-110,b-70,2.05); s.cam(0,a+70,b-110,1.7,dur=s.dur,ease='lin')
if _w1-_w0>3.0:
    @shot('D33',_w0+(_w1-_w0)*.52)
    def _(s): # and he keeps going. the light comes over him and leaves him again
        s.plate('street_n_walk',blur=3); v=1.0; x0=3.9+v*s.dur*.42; y=s.actor('you',(x0+.4,1.45,0),yaw=0,emo='sad',look='down',pose='rest',lean=5); y.walk(-.4,s.dur+.4,(x0-v*(s.dur+.4),1.38,0),stride=.48,swing=.55); y.do(s.dur*.5,dur=.5,tear=.5,look=(.1,-.6))
        lampwalk(s,y,LAMPS[:3]); breathfog(s,y,side=.4); s.sfx(0,'footsteps_walk',-5); a,b=s.project(3.9,1.4,1.1); s.hand=.7; s.cam(0,a,b,2.7); s.cam(0,a,b-20,2.3,dur=s.dur,ease='lin')

BATH=dict(tint=(1.02,.94,.84),shade=(.42,.36,.62),rim=(.6,.62,1.))
def bulb(s,kick=(),base=-.55):
    """the bare bulb over the mirror: hangs almost still, swings when he hits the shelf"""
    def f(t):
        x=base+.05*math.sin(t*1.7)
        for k in kick:
            u=t-k
            if u>0: x+=.85*math.exp(-1.3*u)*math.sin(u*9.5)
        return dict(dir=(x,-.80),tint=BATH['tint'],shade=soft(BATH['shade']),rim=BATH['rim'])
    s.light(fn=f); return s
@shot('D34','d19:You#2-0.10')
def _(s): # locks the door, stands there with his back to us, then has to turn round and face it
    s.plate('bath_front'); bulb(s,base=-.35); y=s.actor('you',(.02,-1.55,.16),yaw=180,emo='tired',look='down',R=(-2,-14,34,'fist',0),lean=6); k=min(s.T('d19:lock')+.12,.6)
    y.do(k,dur=.12,ease='snap',R=(-2,-14,36,'fist',60),lean=9); y.do(k+.25,dur=.3,R=(5,-40,8,'relax',0),lean=12,slump=.9); e=max(k+.95,s.dur*.52); y.walk(e,max(s.dur+.1,e+1.0),(.0,-1.55+1.05*max(s.dur+.1-e,1.0),.16),stride=.44,swing=.5); y.do(e+.25,dur=.3,emo='hurt',look=(0,-.35))
    s.sfx(k,'seat_creak',-8); s.hand=.5; s.cam(0,.5,.52,1.30); s.cam(0,.5,.50,1.16,dur=s.dur)

def mirrorpair(s,act,x=-.12,**k):
    """the real one from behind and his reflection, driven by the very same acting calls"""
    a=s.actor('you',(x-.10,1.10,.13),yaw=172,**k); b=s.actor('you',(x+.02,2.81,.30),yaw=8,**k); act(a); act(b); a.quiet(*[i for i in('d20',) if 0]); a.do(0,dur=.01,blur=3.2); mirrored(s,b); a.shadow=0; return a,b
@shot('D35','d19:tell-0.10')
def _(s): # tells the mirror
    s.plate('bath_mirror'); h=s.T('d20:care')
    def act(a):
        a.do(0,dur=.01,emo='tired'); a.do(.35,dur=.4,emo='sad',look=(0,.05)); a.do('d20-0.25',dur=.3,emo='angry',lean=3,sh=4); a.do('d20:care',dur=.2,emo='angry',browa=-15); a.shake('d20:care-0.05',1.3,8); a.do('d20:care.end' if 0 else s.T('d20:care')+.5,dur=.35,emo='hurt'); a.tremble('d20',s.dur,.35)
    bulb(s); mirrorpair(s,act,look=(0,-.6),pose='rest'); s.hand=.5; s.cam(0,.52,.44,1.12); s.cam(0,.53,.41,1.36,dur=s.dur)

@shot('D36','d20:I#2-0.10')
def _(s): # furious at himself, and it breaks in the middle
    s.plate('bath_front'); k=s.T('d20:even'); c=s.T('d20:care#2'); bulb(s,(k,)); y=s.actor('you',px=(1152,1660),ppm=930,yaw=-5,emo='angry',look='cam',R=(6,-20,30,'fist',0),L=(6,-20,30,'fist',0),lean=5)
    y.do(k-.14,dur=.12,R=(10,-6,28,'fist',0),L=(10,-6,28,'fist',0)); y.do(k-.02,dur=.09,ease='in',R=(5,-32,32,'fist',0),L=(5,-32,32,'fist',0),lean=12,emo='yell',smile=-.65,browa=-15,browh=-2); s.shake(k,20,.45); s.sfx(k+.03,'money_thud',-5)
    y.do(c,dur=.25,emo='hurt',lean=8); y.do(c+.28,dur=.35,emo='cry',look=(0,-.4),lean=6); y.tremble(k,s.dur,.7); y.sob(c+.3,s.dur,1.)
    s.hand=.8; s.cam(0,.5,.44,1.35); s.cam(k,.5,.44,1.48,dur=.15,ease='out'); s.cam(k+.2,.5,.45,1.6,dur=1.4)

@shot('D37','d21-0.24')
def _(s): # crinkle. caught
    s.plate('bath_front',blur=4); bulb(s); y=s.actor('you',px=(1152,1640),ppm=900,yaw=4,emo='cry',look='down',pose='rest'); p=y.point('pocket',0); H=s.T('d21:hundred'); y.do(.10,dur=.14,ease='snap',bulge=1,emo='shock',tear=.8); y.do(.12,dur=.25,look=(-.3,-.95)); s.sfx(.10,'crinkle_100',0); s.prop(lambda c,t:PR.burst(c,p[0],p[1],t-.10,r=95,n=9),'front')
    g=max(H,.66); y.do(g-.28,dur=.24,R=(0,-24,15,'fist',0)); inpocket(s,y,g-.08,g+.10); hundred(s,y,g+.08,w=21,rot=-7,glow=0); y.do(g+.08,dur=.5,ease='smooth',bulge=0,R=(8,-7,34,'pinch',0),look=(-.2,-.45),emo='hurt',tear=.7); y.do(g+.75,dur=.4,emo='ashamed',tear=.6,look=(-.2,-.5))
    s.hand=.4; s.cam(0,p[0]+20,p[1]-60,2.5); s.cam(max(.35,g-.1),.49,.46,1.38,dur=.55,ease='smooth')

@shot('D38','d22-0.12')
def _(s): # even the mirror gets paid. a breath of a laugh, then his forehead goes to the glass
    s.plate('bath_mirror'); e=s.T('d22.end')
    def act(a):
        a.do('d22:counts-0.1',dur=.3,emo='happycry',mopen=.12,look=(0,.05)); a.wob('d22:counts',s.T('d22:counts')+.45,'bob',.9,5); a.do('d22:too',dur=.5,emo='cry',mopen=.05,look=(0,-.3)); a.do(e+.05,dur=.8,emo='closed',tear=.7,browa=11,smile=-.5,lean=13,hpitch=12,sh=4); a.sob(e+.3,s.dur,.9)
        hundred(s,a,0,w=19,rot=-6,glow=0,bend=.15); a.do('d22:too',dur=.6,ease='smooth',R=(8,-30,26,'pinch',0))
    bulb(s,base=.5); mirrorpair(s,act,emo='ashamed',tear=.5,look=(-.2,-.5),R=(12,-3,30,'pinch',0)); s.hand=.4; s.cam(0,.53,.42,1.34); s.cam(0,.52,.44,1.16,dur=s.dur); s.fade(s.dur-.5,s.dur,0,1)
