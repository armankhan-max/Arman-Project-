import sys; sys.path.insert(0,'anim')
from lueur import *
from sheet import defq
def sheet_(names,path,poses,cols=4,z=5.2):
    n=len(names); rows=(n+cols-1)//cols; W_,H_=480,560; S=sk.Surface(cols*W_,rows*H_); c=S.getCanvas(); c.clear(sk.Color(196,204,224))
    for i,nm in enumerate(names):
        L=LOOKS[nm]; a=Actor(nm,L); po,em,yw=poses[i%len(poses)]; q=defq(1+i*.3,pose=po,emo=em,yaw=yw); c.save(); c.clipRect(sk.Rect.MakeXYWH(i%cols*W_,i//cols*H_,W_,H_)); c.translate(i%cols*W_+W_/2,i//cols*H_+H_-40); k=2.75*L.h*(1 if L.h>.9 else 1.25); c.scale(k,k)
        for _ in range(3): a.draw(sk.Surface(4,4).getCanvas(),q,Light())
        a.draw(c,q,Light((-.6,-.8),rim=(1,.85,.5)),pitch=.1); c.restore()
    S.makeImageSnapshot().save(path,sk.kJPEG,90)
if __name__=='__main__':
    P_=[('rest','neutral',0),('chest','gentle',-25),('pointup','curious',20),('holdR','warm',-15)]
    sheet_(sys.argv[2:] or list(LOOKS)[-24:],sys.argv[1],P_,int(__import__("os").environ.get("C","6")))
