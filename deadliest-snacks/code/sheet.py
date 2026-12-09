import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
src, out, step, start = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]) if len(sys.argv)>4 else 0
dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
ts = np.arange(start, dur-1, step)[:48]; ims=[]
for t in ts:
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',src,'-frames:v','1','-vf','scale=240:180','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    im = Image.frombytes('RGB',(240,180),raw[:240*180*3]) if len(raw)>=240*180*3 else Image.new('RGB',(240,180))
    ImageDraw.Draw(im).text((4,4),f'{t:.0f}',fill=(255,255,0)); ims.append(im)
cols=8; rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(cols*240,rows*180))
for i,im in enumerate(ims): sh.paste(im,((i%cols)*240,(i//cols)*180))
sh.save(out); print(dur)
