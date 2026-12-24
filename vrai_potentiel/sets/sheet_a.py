import cv2,sys,numpy as np
W='/tmp/claude-0/s/074992182571/scratchpad/w/film/build/la/'
s=sys.argv[1]; t=[]
for c in sys.argv[2].split(','):
    im=cv2.imread(W+f'{s}_{c}_chk.jpg'); t.append(cv2.resize(im,(840,472)))
while len(t)%2: t.append(t[0]*0)
cv2.imwrite(W+f'{s}_sheet.jpg',np.vstack([np.hstack(t[i:i+2]) for i in range(0,len(t),2)]))
