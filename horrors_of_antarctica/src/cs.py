import cv2,sys,numpy as np,os,subprocess
out,cols=sys.argv[1],int(sys.argv[2]);T=[]
for f in sys.argv[3:]:
    if f.endswith('.mp4'):
        c=cv2.VideoCapture(f);n=c.get(7);c.set(1,int(n*.4));ok,a=c.read();lab=os.path.basename(f)[:-4]+f' {n/max(1,c.get(5)):.0f}s'
        if not ok: continue
    else: a=cv2.imread(f);lab=os.path.basename(f).rsplit('.',1)[0]
    if a is None: continue
    s=min(300/a.shape[1],190/a.shape[0]);a=cv2.resize(a,None,fx=s,fy=s,interpolation=3);t=np.zeros((215,304,3),np.uint8);t[:a.shape[0],:a.shape[1]]=a;cv2.putText(t,lab[:40],(2,208),0,.42,(255,255,255),1);T.append(t)
while len(T)%cols:T.append(np.zeros((215,304,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]))
