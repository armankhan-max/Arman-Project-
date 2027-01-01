import sys; from rig import *
def defq(t=0,**k):
    q=dict(t=t,yaw=0,twist=0,hyaw=0,hpitch=0,hroll=0,lean=0,side=0,sway=0,shiftb=0,bob=0,crouch=0,sit=None,wind=0,legs=1,bulge=0,shsize=1,gx=0,gy=0,blink=0,round=0,kneeout=.1,frontR=0,frontL=0,wristR=0,wristL=0)
    q.update({k2:v for k2,v in F0.items() if k2 not in('hp',)}); q['sh']=0
    q.update(footR=(8,0,0),footL=(8,0,0),fpitchR=0,fpitchL=0,poleR=(.45,-.2,-1),poleL=(.45,-.2,-1))
    pose=k.pop('pose','rest'); emo=k.pop('emo','neutral')
    for a,b in EMO[emo].items():
        if a=='hp': q['hpitch']+=b
        else: q[a]=b
    p=POSE[pose]
    for h in'RL': q['hand'+h]=p[h][:3]; q['shape'+h]=HAND[p[h][3]]; q['wrist'+h]=p[h][4]; 
    if 'pole' in p: q['poleR']=q['poleL']=p['pole']
    q.update(k); return q
if __name__=='__main__':
    W,H=1920,1080; s=sk.Surface(W,H); c=s.getCanvas(); c.clear(sk.Color(196,214,205))
    L=Light((-.5,-.82),shade=(.86,.84,.97))
    def put(name,x,y,sc,**k):
        a=Actor(name); c.save(); c.translate(x,y); c.scale(sc*a.look.h,sc*a.look.h); a.draw(c,defq(**k),L); c.restore()
    for i,y in enumerate((-90,-35,0,35,90,180)): put('tum',150+i*320,510,2.75,yaw=y,emo=['neutral','sad','neutral','shock','determined','neutral'][i],pose=['rest','clasp','rest','up','reach','rest'][i])
    for i,(n,y,e,p) in enumerate((('chloe',-30,'smug','hips'),('chloe',25,'laugh','pointR'),('sienna',20,'grin','phone'),('g1',-20,'smug','phone'),('g2',0,'grin','crossed'),('viewer',20,'yell','up'))): put(n,150+i*320,1060,2.75,yaw=y,emo=e,pose=p)
    s.makeImageSnapshot().save(sys.argv[1],sk.kPNG)
