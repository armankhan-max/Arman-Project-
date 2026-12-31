import sys,os,cv2,numpy as np;from multiprocessing import Pool
from eng import *; import edl,fast,ant
o=f'{S}/build/st'; os.makedirs(o,exist_ok=True)
def f(k):
    sh=edl.SHOTS[k];d=sh['end']-sh['start']
    try: still(sh,d*.72,edl.TOT,f'{o}/{k:03d}.jpg',.167)
    except Exception as e: print('ERR',k,sh.get('src',sh['kind']),repr(e)[:200],flush=True)
if __name__=='__main__':
    ks=[int(x) for x in sys.argv[1:]] or list(range(len(edl.SHOTS)))
    with Pool(4) as p: p.map(f,ks,chunksize=6)
    N=88
    for b in range(0,len(ks),N):
        T=[]
        for k in ks[b:b+N]:
            a=cv2.imread(f'{o}/{k:03d}.jpg'); a=np.zeros((180,320,3),np.uint8) if a is None else cv2.resize(a,(320,180)); cv2.putText(a,str(k),(4,16),0,.5,(0,255,255),1); T.append(a)
        while len(T)%8: T.append(T[0]*0)
        cv2.imwrite(f'{S}/build/sheet{b//N}.jpg',np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)]),[1,85])
