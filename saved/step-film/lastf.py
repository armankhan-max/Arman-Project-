"""first and last frame of finished shots, large: lastf.py SHOT ..."""
import sys,cv2,numpy as np
R=[]
for n in sys.argv[1:]:
    c=cv2.VideoCapture(f'build/seg/1.0_{n}.mp4'); F=[]
    while 1:
        ok,f=c.read()
        if not ok: break
        F.append(f)
    o=[cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA) for x in(F[2],F[-1])]; cv2.putText(o[0],n,(8,30),0,1,(0,0,255),3); R.append(np.hstack(o))
cv2.imwrite('build/t.jpg',np.vstack(R))
