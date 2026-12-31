import subprocess as sp,sys,os
from concurrent.futures import ThreadPoolExecutor
exec(open('enc.py').read().split('def job(')[0].split('import os,glob')[0])
import os
OFF={4:0,5:104,7:0}; DUP={4:4092,5:4041,7:5823}
def keys(i): return [k for k,l in enumerate(x for x in sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=flags','-of','csv=p=0',f'p{i}.ts'],capture_output=True,text=True).stdout.split() if x) if l[0]=='K']
def job(i,lim=0):
    n=N[i-1]; K=max(k for k in keys(i) if k<=DUP[i]-OFF[i]); s=K+OFF[i]; ff=f'mt{i}'; os.path.exists(ff) and os.remove(ff); os.mkfifo(ff)
    nn=['nice','-n','3','ffmpeg','-v','error','-y']; raw=['-f','rawvideo','-pix_fmt']; f=[]; inp=['-i',SRC[i]]
    if i in TAIL: e=TAIL[i][0]; inp+=['-i',NF+TAIL[i][1]+'.mp4']; f.append(f'[0:v]trim=start_frame={s-24}:end_frame={e},setpts=N/24/TB,fps=24,settb=1/24,format=yuv420p[h];[1:v]trim=start_frame=0:end_frame={n-e},setpts=N/24/TB,fps=24,settb=1/24,format=yuv420p[t];[h][t]concat=n=2:v=1:a=0,settb=1/24,setpts=N[full]')
    else: f.append(f'[0:v]settb=1/24,setpts=N,trim=start_frame={s-24},setpts=N,format=yuv420p[full]')
    f.append('[full]hqdn3d=1:1:2.5:2.5,unsharp=lx=5:ly=5:la=0.7:cx=3:cy=3:ca=0,format=yuv420p,trim=start_frame=24,setpts=N[pre]')
    q0=sp.Popen(nn+['-i',f'M{i}.mkv','-vf',f'trim=start_frame={s},setpts=N','-fps_mode','passthrough',*raw,'gray',ff]); q1=sp.Popen(nn+[*inp,'-filter_complex',';'.join(f),'-map','[pre]',*raw,'yuv420p','-'],stdout=sp.PIPE); q2=sp.Popen(['nice','-n','3','./look',ff],stdin=q1.stdout,stdout=sp.PIPE); q1.stdout.close()
    vf='null'
    if i==5: vf=f"select='not(between(n,{8630-s},{8663-s}))',setpts=N/24/TB"
    sp.run([*nn,*raw,'yuv420p','-s','1920x1080','-r','24','-i','-','-vf',vf,'-c:v','libx264','-threads','2','-preset','medium','-profile:v','high','-level','4.0','-refs','4','-aq-mode','3','-aq-strength','0.9','-psy-rd','0.6:0','-r','24','-b:v','1885k','-maxrate','4000k','-bufsize','9000k','-g','120','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-bsf:v','h264_mp4toannexb','-f','mpegts',f't{i}.ts'],stdin=q2.stdout,check=True); r=[q.wait() for q in(q0,q1,q2)]
    sp.run(['ffmpeg','-v','error','-y','-i',f'p{i}.ts','-c','copy','-frames:v',str(K),'-f','mpegts',f'h{i}.ts'],check=True); print('tail',i,'from',K,'exit',r,flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(job,[int(x) for x in sys.argv[1].split(',')]))
