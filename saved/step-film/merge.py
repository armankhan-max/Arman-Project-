"""Joins finished parts into one film: python merge.py OUT.mp4 PART1.mp4 PART2.mp4 ...   (parts from finish.py, picture is not re-encoded)"""
import sys,os,subprocess as sp,tempfile
out,P=sys.argv[1],sys.argv[2:]; d=tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(out))); F=['ffmpeg','-v','error','-y']; L=''; A=[]; tot=0
cnt=lambda p:int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],capture_output=True,text=True).stdout.split()[-1].strip(','))
for i,p in enumerate(P):
    n=cnt(p); tot+=n; sp.run(F+['-i',p,'-an','-c:v','copy','-bsf:v','h264_mp4toannexb','-f','mpegts',f'{d}/{i}.ts'],check=True); L+=f"file '{i}.ts'\nduration {n/24:.6f}\n"
    sp.run(F+['-i',p,'-vn','-af',f'apad,atrim=0:{n/24:.6f}','-ar','48000','-ac','2',f'{d}/{i}.wav'],check=True); A+=[f"file '{i}.wav'\n"]
open(d+'/v.txt','w').write(L); open(d+'/a.txt','w').write(''.join(A))
sp.run(F+['-f','concat','-i',d+'/v.txt','-f','concat','-i',d+'/a.txt','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-video_track_timescale','12288','-movflags','+faststart',out],check=True)
got=cnt(out); [os.remove(f'{d}/{f}') for f in os.listdir(d)]; os.rmdir(d); print(out,'frames',got,'of',tot,'MB',round(os.path.getsize(out)/1e6,1)); assert got==tot
