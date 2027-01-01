"""platefloor.py plate X0,X1,Y0,Y1 out.png [px per metre] : the floor of a plate seen from straight above"""
import sys,os,json; sys.path.insert(0,os.getcwd()+'/anim'); import numpy as np,cv2
import stage; from stage import *
n,box,out=sys.argv[1:4]; X0,X1,Y0,Y1=map(float,box.split(',')); px=int(sys.argv[4]) if len(sys.argv)>4 else 560
@stage.shot('t',0.)
def _(s): s.plate(n)
class D_: pass
s=stage.Shot(dict(name='t',start=0.,fn=_,t0=0.,t1=1.,f0=0,f1=24),0.,1.) if 0 else None
m=json.load(open(f'plates/{n}.json')) if os.path.exists(f'plates/{n}.json') else None; P=np.array(m['P']).reshape(3,4); a=cv2.imread(f'plates/{n}.png'); k=a.shape[1]/PW; W_,H_=int((X1-X0)*px),int((Y1-Y0)*px)
H=np.diag([k,k,1.])@P[:,[0,1,3]]@np.array([[1/px,0,X0],[0,-1/px,Y1],[0,0,1.]]); q=lambda u,v:(H@np.array([u,v,1.]))[:2]/(H@np.array([u,v,1.]))[2]; print([q(*c).round() for c in((0,0),(W_,0),(W_,H_),(0,H_))],a.shape)
o=cv2.warpPerspective(a[...,:3],H,(W_,H_),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); cv2.imwrite(out,o); json.dump([X0,X1,Y0,Y1],open(out[:-4]+'.json','w'))
