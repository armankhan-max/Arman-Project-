"""every half second of the finished shots on pages: filmcheck.py [step]"""
import sys,cv2,numpy as np; sys.path.insert(0,'anim'); import stage,build
I=[]; st=float(sys.argv[1]) if len(sys.argv)>1 else .5
for d in stage.load_shots():
    c=cv2.VideoCapture(f"{build.SEG}/1.0_{d['name']}.mp4"); n=d['f1']-d['f0']; want={min(n-1,int(k*24*st+4)) for k in range(int(n/24/st)+1)}; m=int(c.get(7))
    if m!=n: print('length',d['name'],m,n)
    for i in range(m):
        ok,f=c.read()
        if i in want: f=cv2.resize(f,(320,180),interpolation=cv2.INTER_AREA); cv2.putText(f,d['name'],(4,14),0,.45,(0,0,0),3); cv2.putText(f,d['name'],(4,14),0,.45,(255,255,255),1); I.append(f)
W=8; I+=[I[0]*0]*(-len(I)%W); R=[np.hstack(I[i:i+W]) for i in range(0,len(I),W)]; 
for p,k in enumerate(range(0,len(R),12)): cv2.imwrite(f'build/fc{p}.jpg',np.vstack(R[k:k+12]))
print(len(I),'frames',p+1,'pages')
