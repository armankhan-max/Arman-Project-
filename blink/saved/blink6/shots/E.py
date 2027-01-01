import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def flames(s,k=1.,n=7,on=lambda t:1.):
    """seven live flames on the unlit candles of the cake"""
    P=[s.project(.095*math.cos(i*math.tau/7+.3),1.62+.095*math.sin(i*math.tau/7+.3),1.163) for i in range(n)]
    def f(c,t):
        z=s.ppm(0,1.62,1.2)/100*k*.55
        for i,(x,y) in enumerate([p[:2] for p in P]):
            a=on(t); 
            if a<=0: continue
            shine(c,x,y-4*z,15*z,.22*a,(255,214,130)); w=1+.14*math.sin(t*17+i*2.1); l=1.1*math.sin(t*11+i); q=spline([(x-1.9*z,y),(x-1.3*z,y-4*z*w),(x+l*.5*z,y-9*z*w*a),(x+1.5*z,y-3.6*z*w),(x+1.9*z,y),(x,y+1.4*z)],True,.17); c.drawPath(q,stroke(INK,1.4*z)); c.drawPath(q,fill('ffae2e')); c.drawOval(sk.Rect.MakeLTRB(x-.9*z,y-4*z*w,x+.9*z,y),fill('fff6b8'))
    s.prop(f,'front')
def notes_(s,src,t0,t1,every=.35,layer='front',seed=2):
    q=random.Random(seed); N=[(t0+i*every,q.randrange(len(src)),q.uniform(-70,70),q.choice(('ffd23f','ff8fb0','5fb8ff','8be0a8'))) for i in range(int((t1-t0)/every))]
    def f(c,t):
        for k,j,dx,col in N:
            u=(t-k)/1.3
            if 0<u<1: x,y=src[j](t); x+=dx*u+14*math.sin(u*8+j); y-=40+170*u; c.save(); c.translate(x,y); c.rotate(12*math.sin(u*7)); z=1.25*min(1,u*6); c.scale(z,z); a=1 if u<.7 else (1-u)/.3
            else: continue
            for cc,w in((INK,13),(col,0)):
                p=(stroke(cc,w,a) if w else fill(cc,a)); c.drawOval(sk.Rect.MakeLTRB(-15,-9,5,8),p); c.drawOval(sk.Rect.MakeLTRB(17,-15,37,2),p); c.drawPath(poly([(1,0),(1,-46),(37,-54),(37,-6),(31,-6),(31,-42),(7,-36),(7,0)]),p)
            c.restore()
    s.prop(f,layer)
def dinner(s,plate,sing=True,ye='happy',hats=True):
    """everyone at Nadia's birthday table, seats as in the set; you sit alone at the end"""
    s.plate(plate); A={}
    for k,(nm,x,emo) in dict(N=(None,0,'grin'),A=('sienna',-.66,'happy'),B=('noah',.66,'happy'),C=('nmom',-1.28,'happy'),E=('g2',1.28,'grin')).items(): A[k]=(nad(s,(x,2.62,0),yaw=0,emo=emo,sit=.47,order=5) if nm is None else s.actor(nm,(x,2.62,0),yaw=-10*np.sign(x),emo=emo,sit=.47,order=2 if abs(x)<1 else 1))
    A['Y']=s.actor('tum',(2.0,1.8,0),yaw=-40,emo=ye,sit=.47,order=6,cast='tumb',gl=1); A['Z']=s.actor('dad',(-2.0,1.8,0),yaw=40,emo='happy',sit=.47,order=6)
    if sing:
        for i,(k,a) in enumerate(A.items()):
            if k in 'NY': continue
            a.mcap=.9; [a.do(.05*i+.27*j,dur=.12,mopen=(.75,.15,.55,.3)[(j+i)%4]) for j in range(int(s.dur/.27)+1)]; a.wob(0,s.dur,'hroll',6,1.7+.1*i); a.do(-1,dur=.01,pose='clasp' if i%2 else 'rest')
    for i,(k,a) in enumerate(A.items()):
        if k in 'YZN' or not hats: continue
        pc=('ff6f61','5fb8ff','ffd23f','8be0a8','b58cff')[i%5]
        def hat(c,t,a=a,pc=pc):
            p=a.bone('head',t,(0,26,10)); z=s.ppm(*a.pos.at(t))*a.look.h/100; c.save(); c.translate(p[1],p[2]); c.rotate(a.ang(t) if hasattr(a,'ang') else 0); c.scale(z,z); q=poly([(-10,3),(10,3),(0,-24)]); c.drawPath(q,stroke(INK,3)); c.drawPath(q,fill(pc)); [c.drawCircle(x,y,1.8,fill('ffffff')) for x,y in((-3,-3),(3,-9),(0,-15),(5,0))]; c.drawCircle(0,-25,4.4,stroke(INK,2.4)); c.drawCircle(0,-25,4.4,fill('ffffff')); c.restore()
        s.prop(hat,'front')
    return A
def crown(s,a,num=None):
    def f(c,t): p=a.bone('head',t,(0,24,10)); z=s.ppm(*a.pos.at(t))*a.look.h/100; c.save(); c.translate(p[1],p[2]); c.scale(z,z); q=poly([(-15,4),(-19,-15),(-9,-7),(0,-20),(9,-7),(19,-15),(15,4)]); c.drawPath(q,stroke(INK,3)); c.drawPath(q,fill('ffd25a')); [c.drawCircle(x,y,2,fill(cc)) for x,y,cc in((-8,0,'ff4f6d'),(0,-3,'3fb8ff'),(8,0,'35c070'))]; c.restore()
    s.prop(f,'front')
@shot('E01','e01-0.16')
def _(s):   # Nadia's nineteenth birthday dinner
    A=dinner(s,'dine_wide'); D=s.dur; W0=s.T; crown(s,A['N']); flames(s); y=A['Y']; y.do(-1,dur=.01,look=(-.4,.1),pose='lap',emo='curious'); flutter(s,y,.5,int((D-.5)/.24),.24,False); A['N'].do(-1,dur=.01,pose='clasp'); A['N'].wob(0,D,'bob',1.5,2.); src=[(lambda a:lambda t:a.bone('head',t,(0,26,10))[1:3])(A[k]) for k in 'ABCEZ']; notes_(s,src,.1,D,.33); s.sfx(0,'crowd_murmur',-8); s.sfx(.3,'clink',-10); x=s.project(0,2.4,1.15); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1]+10,1.28,dur=D)
@shot('E02','e01:while-0.14')
def _(s):   # everyone singing around the cake
    A=dinner(s,'dine_mid'); D=s.dur; W0=s.T; crown(s,A['N']); flames(s); n=A['N']; n.do(-1,dur=.01,pose='clasp',look=(0,-.3)); n.do(W0('e01:cake')-.2,dur=.35,look=(0,-.6),hpitch=6,emo='wow'); n.wob(0,D,'bob',1.5,2.); src=[(lambda a:lambda t:a.bone('head',t,(0,26,10))[1:3])(A[k]) for k in 'ABCE']; notes_(s,src,0,D,.28,seed=5); s.sfx(0,'crowd_murmur',-8); x=s.project(0,2.4,1.18); s.cam(0,x[0],x[1],1.05); s.cam(0,x[0],x[1]+10,1.4,dur=D)
