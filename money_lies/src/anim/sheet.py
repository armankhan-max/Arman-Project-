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
    W,H=1920,1080; s=sk.Surface(W,H); c=s.getCanvas(); c.clear(sk.Color(150,140,175))
    L=Light((-.6,-.75),shade=(.72,.64,.88),rim='ffd9a0')
    def put(name,x,y,sc,**k):
        a=Actor(name); a.jacket_on=k.pop('jk',False); c.save(); c.translate(x,y); c.scale(sc*a.look.h,sc*a.look.h); a.draw(c,defq(**k),L); c.restore()
    if sys.argv[1]=='a':
        for i,y in enumerate((-90,-50,0,35,90,180)): put('you',150+i*320,500,2.7,yaw=y,emo=['neutral','smug','happy','shock','curious','neutral'][i],pose=['rest','pockets','shrug','up','rest','rest'][i])
        for i,y in enumerate((-60,-20,15,50,90,180)): put('nora',150+i*320,1040,2.7,yaw=y,emo=['sad','cry','shy','laugh','hurt','neutral'][i],pose=['clasp','wipe','hips','crossed','pointR','rest'][i])
    else:
        for i,n in enumerate(['pop','chase','dot','coach','bell','agent','fisher']): put(n,140+i*275,500,2.5,yaw=[-25,20,0,-35,30,-20,25][i],emo=['gentle','grin','bored','yell','dry','frozen','proud'][i],pose=['work','pointR','rest','cheer','rest','clasp','wide'][i])
        for i,n in enumerate(['gymguy','doctor','kid','rep','grandma','popyoung','popmid']): put(n,140+i*275,1040,2.5,yaw=[-25,20,0,-35,30,-20,60][i],emo=['frozen','gentle','proud','happy','smug','wow','warm'][i],pose=['hips','holdboth','hips','call','chest','rest','chest'][i])
    s.makeImageSnapshot().save(sys.argv[2],sk.kPNG)
