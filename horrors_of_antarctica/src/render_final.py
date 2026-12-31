from eng import *; import edl,sys,fast,ant
from multiprocessing import Pool
def segf(a):
    n,shots,tot,out=a; surf=skia.Surface(W,H); c=surf.getCanvas()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,hqdn3d=3:2:5:4']+ENC+[out],stdin=subprocess.PIPE)
    for sh in shots:
        X={}; f0,f1=frames(sh)
        for f in range(f0,f1): draw(c,sh,(f-f0)/FPS,X,f,tot); B=finish(surf,f); B=B if not sh.get('tx') or f-f0>8 else np.ascontiguousarray(ant.trans(np.frombuffer(B,np.uint8).reshape(H,W,-1) if not isinstance(B,np.ndarray) else B,sh,(f-f0)/FPS)); p.stdin.write(B)
        if 'r' in X: X['r'].close()
    p.stdin.close(); p.wait(); print('seg',n,'ok',flush=True); return out
ENC='-c:v libx264 -preset veryfast -profile:v high -crf 22 -maxrate 670k -bufsize 3000k -x264-params aq-mode=3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -threads 2'.split()
if __name__=='__main__':
    o=f'{S}/build/fin'; os.makedirs(o,exist_ok=True); n=int(sys.argv[1]) if len(sys.argv)>1 else 32
    G=[[] for _ in range(n)]; 
    for sh in edl.SHOTS: G[min(n-1,int(sh['start']/edl.TOT*n))].append(sh)
    J=[(i,g,edl.TOT,f'{o}/s{i:02d}.mp4') for i,g in enumerate(G)]
    only=[int(x) for x in sys.argv[2:]]
    if only: J=[J[i] for i in only]
    with Pool(4,maxtasksperchild=4) as p: p.map(segf,J,chunksize=1)
    open(f'{o}/l.txt','w').write(''.join(f"file 's{i:02d}.mp4'\n" for i in range(n)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{o}/l.txt','-c','copy',f'{S}/build/vf.mp4'],check=True); print('DONE')
