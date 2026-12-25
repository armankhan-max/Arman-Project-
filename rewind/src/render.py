"""python render.py N I outdir : renders every chunk c with c%N==I (250-frame chunks, resumable)"""
import sys,os,subprocess
from engine import *
import show,shots2
N,I,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];os.makedirs(OUT,exist_ok=True);F=int(show.TOTAL*25);C=250;E=Engine()
for c in range(0,-(-F//C)):
    p=f'{OUT}/c{c:04d}.mp4'
    if c%N!=I or os.path.exists(p):continue
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-threads','1','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(c*C,min(F,(c+1)*C)):q.stdin.write(E.frame(show.at(i/25)).tobytes())
    q.stdin.close()
    if q.wait()==0:os.rename(p+'.tmp.mp4',p);print(c,flush=True)
