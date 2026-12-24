import cv2,sys,glob,os,numpy as np
W='/tmp/claude-0/s/074992182571/scratchpad/w/film/'; t=[]
for s in sys.argv[1].split(','):
    for j in sorted(glob.glob(W+f'plates/{s}_*.json')):
        b=cv2.imread(j[:-5]+'.png'); assert b.shape==(1296,2304,3),j
        for q in ('_fg','_fg2'):
            if os.path.exists(j[:-5]+q+'.png'): f=cv2.imread(j[:-5]+q+'.png',-1).astype(np.float32); a=f[...,3:]/255; b=(b*(1-a)+f[...,:3]*a).astype(np.uint8)
        t.append(cv2.resize(b,(640,360),interpolation=cv2.INTER_AREA)); print(len(t),os.path.basename(j)[:-5],end=' ')
while len(t)%3: t.append(t[0]*0)
cv2.imwrite(W+'build/la/final.jpg',np.vstack([np.hstack(t[i:i+3]) for i in range(0,len(t),3)]))
