# mini.sh N out SEC SEC ... : one frame of every shot of some sections, 4 at once, one dense page
cd ~/glassgirl; N=$1; O=$2; shift 2; cd films/step$N; . ../../env/picture/bin/activate
printf "%s\n" "$@" | xargs -P 4 -I{} sh -c "L=\$(python anim/stage.py list {} 2>/dev/null | grep -o '\b{}[0-9][0-9a-z]*\b' | sort -u | tr '\n' ' '); python anim/stage.py sheet {} build/m{}.jpg 1 \$L > build/m{}.log 2>&1 || tail -n 2 build/m{}.log"
python - $O "$@" <<'P'
import cv2,numpy as np,sys
I=[]
for S in sys.argv[2:]:
    a=cv2.imread(f'build/m{S}.jpg')
    if a is None: print('no',S); continue
    n=max(1,round(a.shape[1]/400)) if a.shape[1]%640 else a.shape[1]//640
    w=a.shape[1]//n; h=w*9//16
    for k in range(0,a.shape[0]-h//2,h):
        for j in range(n):
            f=a[k:k+h,j*w:(j+1)*w]
            if f.mean()>3: I.append(cv2.resize(f,(400,225),interpolation=cv2.INTER_AREA))
I+=[I[0]*0]*(-len(I)%5); cv2.imwrite(f'build/{sys.argv[1]}.jpg',np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)])); print(len(I))
P
