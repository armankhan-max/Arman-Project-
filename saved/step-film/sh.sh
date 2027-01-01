# sh.sh N SEC k shots... : sheet split over 4 processes, joined to build/SEC.jpg
cd ~/glassgirl/films/step$1; . ../../env/picture/bin/activate; S=$2; K=$3; shift 3; L=("$@"); [ ${#L[@]} = 0 ] && L=($(python anim/stage.py list $S 2>/dev/null | grep -o "\b$S[0-9][0-9a-z]*\b" | sort -u)); for p in 0 1 2 3; do M=(); for i in "${!L[@]}"; do [ $((i*4/${#L[@]})) = $p ] && M+=("${L[$i]}"); done; rm -f build/_$S$p.jpg; [ ${#M[@]} -gt 0 ] && (python anim/stage.py sheet $S build/_$S$p.jpg $K ${M[@]} 2>&1 | grep -v -i font | tail -5) & done; wait
python - <<P
import cv2,numpy as np,os
I=[cv2.imread(f'build/_$S{p}.jpg') for p in range(4) if os.path.exists(f'build/_$S{p}.jpg')]; w=1280; I=[cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA) for i in I]; a=np.vstack(I); H=2200
for n,k in enumerate(range(0,a.shape[0],H)): cv2.imwrite(f'build/$S'+str(n)+'.jpg',a[k:k+H])
print('pages',-(-a.shape[0]//H))
P
