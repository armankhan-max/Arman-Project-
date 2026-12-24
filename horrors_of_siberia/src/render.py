from eng import *; import edl,sys
from multiprocessing import Pool
if __name__=='__main__':
    o=f'{S}/build/seg'; os.makedirs(o,exist_ok=True); n=int(sys.argv[1]) if len(sys.argv)>1 else 32
    G=[[] for _ in range(n)]; 
    for sh in edl.SHOTS: G[min(n-1,int(sh['start']/edl.TOT*n))].append(sh)
    J=[(i,g,edl.TOT,f'{o}/s{i:02d}.mp4') for i,g in enumerate(G)]
    only=[int(x) for x in sys.argv[2:]]
    if only: J=[J[i] for i in only]
    with Pool(4,maxtasksperchild=4) as p: p.map(seg,J,chunksize=1)
    open(f'{o}/l.txt','w').write(''.join(f"file 's{i:02d}.mp4'\n" for i in range(n)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{o}/l.txt','-c','copy',f'{S}/build/v.mp4'],check=True); print('DONE')
