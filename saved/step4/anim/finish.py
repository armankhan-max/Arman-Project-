"""Final picture: python anim/finish.py OUT.mp4 [mb]     (after build.py render + audio)
Characters about 7 percent brighter, background about 5 percent dimmer, thin dark line around every body, cleaner and sharper. mb = largest file size, default no limit."""
import sys,os,subprocess as sp
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import matte; from matte import W,O
K=os.path.realpath(W+'/look')+'/'; out=os.path.abspath(sys.argv[1]); mb=float(sys.argv[2]) if len(sys.argv)>2 else 0
if not os.path.exists(K+'ch.bin'): sp.run([sys.executable,K+'make_look.py'],check=True)
if not os.path.exists(K+'look'): sp.run('gcc -O3 -march=native -o look look.c',shell=True,cwd=K,check=True)
ds=matte.masks(); n=ds[-1]['f1']; T=n/24
for name,f in (('v',[f"{W}/build/seg/1.0_{d['name']}.mp4" for d in ds]),('m',[f"{O}/{d['f0']:06d}.mkv" for d in ds])): open(f'{W}/build/{name}.txt','w').write(''.join(f"file '{p}'\n" for p in f))
ff=f'{W}/build/mask.pipe'; os.path.exists(ff) and os.remove(ff); os.mkfifo(ff); F=['ffmpeg','-v','error','-y']; R=['-fps_mode','passthrough','-f','rawvideo','-pix_fmt'] # passthrough: never repeat or drop a frame, or the masks slip
q0=sp.Popen(F+['-f','concat','-safe','0','-i',f'{W}/build/m.txt',*R,'gray',ff],stderr=sp.DEVNULL)
q1=sp.Popen(F+['-f','concat','-safe','0','-i',f'{W}/build/v.txt','-vf','hqdn3d=1:1:2.5:2.5,unsharp=lx=5:ly=5:la=0.7:cx=3:cy=3:ca=0',*R,'yuv420p','-'],stdout=sp.PIPE,stderr=sp.DEVNULL)
q2=sp.Popen([K+'look',ff],cwd=K,stdin=q1.stdout,stdout=sp.PIPE,stderr=sp.PIPE); q1.stdout.close()
rate=['-b:v',f'{int((mb*8e6/T-170e3)*.98)}','-maxrate','9000k','-bufsize','12000k'] if mb else ['-crf','18','-maxrate','12000k','-bufsize','16000k']
sp.run(F+['-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-r','24','-i','-','-i',f'{W}/build/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-profile:v','high','-aq-mode','3',*rate,'-g','120','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','12288','-c:a','aac','-b:a','160k','-t',f'{T:.4f}','-movflags','+faststart',out],stdin=q2.stdout,check=True)
q0.wait(); q1.wait(); e=q2.stderr.read().decode().strip(); os.remove(ff); got=int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip().strip(','))
print(out,'| frames',got,'of',n,'|',e,'| MB',round(os.path.getsize(out)/1e6,1)); assert got==n and e.split()[-1]==str(n),'frame count is wrong'
