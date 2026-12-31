import subprocess,sys,json
from concurrent.futures import ThreadPoolExecutor
F='/root/cartoon/films/'; H='/home/user/Arman-Project-/glass/'; NF='/tmp/claude-0/s/185612084532/scratchpad/nofade/'
SRC={1:F+'glass1b/out/p1.mp4',2:F+'glass2/out/GlassGirl_Part2.mp4',3:F+'glass3/out/GlassGirl_Part3.mp4',**{i:H+f'part{i}/GlassGirl_Part{i}.mp4' for i in(4,5,6,7)}}
N=[3110,3848,3060,5654,10101,3096,8042]; TAIL={1:(3056,'glass1b'),2:(3759,'glass2'),3:(2962,'glass3'),4:(5592,'glass4'),5:(9983,'glass5'),6:(2990,'glass6')}; CUT={5:[(782,838,8),(1094,1134,0),(8630,8664,0)],6:[(2784,2815,0)]}
LOOK="hqdn3d=1:1:2.5:2.5,unsharp=lx=13:ly=13:la=0.30:cx=3:cy=3:ca=0,lut3d=toi.cube:interp=tetrahedral,cas=0.30,scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p"
import os,glob,time
LOOK=open('look2.txt').read().strip()
def job(i,br='1885k',extra=(),out=None):
    g={1:'glass1b'}.get(i,f'glass{i}')
    while not os.path.exists(f'm_{g}.done'): time.sleep(5)
    n=N[i-1]
    if not os.path.exists(f'M{i}.ok'):
        ms=sorted(glob.glob(f'm/{g}/??????.mkv')); open(f'm_{g}.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in ms))
        c=sum(int(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(',')) for p in ms); assert c==n,(i,c,n)
        # masks as one constant-rate stream
        subprocess.run(['ffmpeg','-v','error','-y','-r','24','-f','concat','-safe','0','-i',f'm_{g}.txt','-c','copy',f'M{i}.mkv'],check=True); [os.remove(p) for p in ms]
        open(f'M{i}.ok','w').close()
    inp=['-i',SRC[i]]; f=[]; C=CUT.get(i,[]); fr=lambda src,a,b,o:f'{src}trim=start_frame={a}:end_frame={b},setpts=N/24/TB,fps=24,settb=1/24,format=yuv420p[{o}]'
    if i in TAIL: e=TAIL[i][0]; inp+=['-i',NF+TAIL[i][1]+'.mp4']; f+=[fr('[0:v]',0,e,'h'),fr('[1:v]',0,n-e,'t'),'[h][t]concat=n=2:v=1:a=0,settb=1/24,setpts=N[full]']; k=2
    else: f+=['[0:v]settb=1/24,setpts=N,format=yuv420p[full]']; k=1
    f.append('[full]hqdn3d=1:1:2.5:2.5,unsharp=lx=5:ly=5:la=0.7:cx=3:cy=3:ca=0,format=yuv420p[pre]'); f1=f; f=['[0:v]settb=1/24,setpts=N,format=yuv420p[g]']; cur='g'; L=n
    if C:
        seg=[]; s=0
        for a,b,x in C: seg.append((s,a,x)); s=b
        seg.append((s,n,0)); m=len(seg); f.append(f'[g]split={m}'+''.join(f'[r{j}]' for j in range(m))); f+=[fr(f'[r{j}]',a,b,f's{j}') for j,(a,b,x) in enumerate(seg)]; cur='s0'; L=seg[0][1]
        for j in range(1,m):
            x=seg[j-1][2]; l=seg[j][1]-seg[j][0]; f.append(f'[{cur}][s{j}]xfade=transition=fade:duration={x/24:.5f}:offset={(L-x)/24:.5f},settb=1/24[c{j}]' if x else f'[{cur}][s{j}]concat=n=2:v=1:a=0,settb=1/24[c{j}]'); L+=l-x; cur=f'c{j}'
    f.append(f'[{cur}]format=yuv420p[v]'); o=out or f'p{i}.ts'
    ff=f'mf{i}'; os.path.exists(ff) and os.remove(ff); os.mkfifo(ff); nn=['nice','-n','3','ffmpeg','-v','error','-y']; raw=['-f','rawvideo','-pix_fmt']; PI=subprocess.PIPE
    q0=subprocess.Popen(nn+['-i',f'M{i}.mkv',*raw,'gray',ff]); q1=subprocess.Popen(nn+[*inp,'-filter_complex',';'.join(f1),'-map','[pre]',*raw,'yuv420p','-'],stdout=PI); q2=subprocess.Popen(['nice','-n','3','./look',ff],stdin=q1.stdout,stdout=PI); q1.stdout.close()
    subprocess.run([*nn,*raw,'yuv420p','-s','1920x1080','-r','24','-i','-','-filter_complex',';'.join(f),'-map','[v]','-pix_fmt','yuv420p',*extra,'-c:v','libx264','-threads','2','-preset','medium','-profile:v','high','-level','4.0','-refs','4','-aq-mode','3','-aq-strength','0.9','-psy-rd','0.6:0','-r','24','-b:v',br,'-maxrate','4000k','-bufsize','9000k','-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','12288','-bsf:v','h264_mp4toannexb','-f','mpegts',o],stdin=q2.stdout,check=True); assert [q.wait() for q in(q0,q1,q2)]==[0,0,0]; os.remove(ff); os.remove(f'M{i}.mkv'); print('part',i,L,flush=True); return L
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex: print('total',sum(ex.map(job,(int(x) for x in sys.argv[1].split(',')))),flush=True)
