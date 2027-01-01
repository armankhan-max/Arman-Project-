import sys,json,cv2,numpy as np
out=sys.argv[1]; names=sys.argv[2:]; T=[]
for n in names:
    m=json.load(open(f'plates/{n}.json')); im=cv2.imread(f'plates/{n}.png'); h,w=im.shape[:2]; im=cv2.resize(im,(800,450)); P=np.array(m['P'])if 'P' in m else None
    if P is not None:
        for X in np.arange(-8,8.1,1):
            for Y in np.arange(-6,14,1):
                q=P@np.array([X,Y,0,1]); 
                if q[2]<=.3: continue
                x,y=q[0]/q[2]*800/2304,q[1]/q[2]*450/1296
                if 0<x<800 and 0<y<450: cv2.circle(im,(int(x),int(y)),2,(0,0,255),-1); cv2.putText(im,f'{X:g},{Y:g}',(int(x)+2,int(y)-2),0,.34,(0,0,0),2); cv2.putText(im,f'{X:g},{Y:g}',(int(x)+2,int(y)-2),0,.34,(255,255,255),1)
    cv2.putText(im,n,(6,20),0,.7,(0,0,0),4); cv2.putText(im,n,(6,20),0,.7,(0,255,255),2); T.append(im)
while len(T)%2: T.append(np.zeros_like(T[0]))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+2]) for i in range(0,len(T),2)]))
