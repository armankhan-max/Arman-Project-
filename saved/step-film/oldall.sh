cd ~/glassgirl; N=$1; (bash oldsh.sh $N "A E" & bash oldsh.sh $N "B F I" & bash oldsh.sh $N "C G J" & bash oldsh.sh $N "D H" & wait); cd films/step$N; . ../../env/picture/bin/activate; python - <<'P'
import cv2,numpy as np,os
I=[]
for S in 'ABCDEFGHIJ':
    if not os.path.exists(f'build/o{S}.jpg'): continue
    a=cv2.imread(f'build/o{S}.jpg'); c=round(a.shape[1]/a.shape[0]*9/16*99)/99; n=max(1,a.shape[1]//400 if a.shape[1]<=2000 else a.shape[1]//640); w=a.shape[1]//n; h=w*9//16
    for k in range(0,a.shape[0]-h//2,h):
        for j in range(n):
            f=a[k:k+h,j*w:(j+1)*w]
            if f.mean()>3: I.append(cv2.resize(f,(300,169),interpolation=cv2.INTER_AREA))
W=6; I+=[np.zeros_like(I[0])]*(-len(I)%W); b=np.vstack([np.hstack(I[i:i+W]) for i in range(0,len(I),W)]); print(b.shape); H=169*13
for p,k in enumerate(range(0,b.shape[0],H)): cv2.imwrite(f'build/all{p}.jpg',b[k:k+H])
P
