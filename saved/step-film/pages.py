"""pages of a finished film: pages.py film.mp4 step_seconds out_prefix"""
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]); st=int(float(sys.argv[2])*24); I=[]; i=0
while c.grab():
    if i%st==8:
        _,f=c.retrieve(); f=cv2.resize(f,(384,216),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{i/24:.1f}',(4,16),0,.5,(0,0,0),3); cv2.putText(f,f'{i/24:.1f}',(4,16),0,.5,(255,255,255),1); I.append(f)
    i+=1
W=7; I+=[I[0]*0]*(-len(I)%W); R=[np.hstack(I[k:k+W]) for k in range(0,len(I),W)]
for p,k in enumerate(range(0,len(R),12)): cv2.imwrite(f'{sys.argv[3]}{p}.jpg',np.vstack(R[k:k+12]))
print(i,'frames',p+1,'pages')
