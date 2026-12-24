"""strip.py SECTIONS out.jpg : first / middle / last frame of each rendered shot"""
import sys,glob,os,subprocess,numpy as np
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
P=[p for c in sys.argv[1] for p in sorted(glob.glob(f'build/seg/1.0_{c}[0-9][0-9].mp4'))]
def f(p):
    n=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',p],capture_output=True,text=True).stdout); o=[]
    for k in(0,n//2,n-1):
        r=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',f'{max(0,k/24-.001):.3f}','-i',p,'-frames:v','1','-vf','scale=256:144','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        o.append(Image.frombytes('RGB',(256,144),r) if len(r)==256*144*3 else Image.new('RGB',(256,144),'red'))
    return o
with ThreadPoolExecutor(3) as ex: R=list(ex.map(f,P))
C=3; rows=(len(P)+C-1)//C; im=Image.new('RGB',(C*(256*3+8),rows*146)); d=ImageDraw.Draw(im)
for i,(p,o) in enumerate(zip(P,R)):
    x,y=i%C*(776),i//C*146
    for j,q in enumerate(o): im.paste(q,(x+j*256,y))
    d.text((x+3,y+2),os.path.basename(p)[4:7],fill='yellow',stroke_width=2,stroke_fill='black')
im.save(sys.argv[2],quality=88)
