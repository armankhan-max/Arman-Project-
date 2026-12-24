import subprocess,os,sys,io
from PIL import Image,ImageDraw
N=sys.argv[2:]; L=[]
for a in N:
    n,_,t=a.partition(':'); p=f'build/seg/1.0_{n}.mp4'
    if not os.path.exists(p): continue
    if not t: t=str(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)*.6)
    b=subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',p,'-frames:v','1','-vf','scale=512:-1','-f','image2pipe','-c:v','mjpeg','-'],capture_output=True).stdout
    if b: im=Image.open(io.BytesIO(b)); ImageDraw.Draw(im).text((4,2),n,fill='red'); L.append(im)
o=Image.new('RGB',(2560,288*((len(L)+4)//5)))
for i,m in enumerate(L): o.paste(m,(i%5*512,i//5*288))
o.save(sys.argv[1]); print(len(L))
