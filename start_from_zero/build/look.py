"""look.py out.jpg SHOT:t ... -> grid"""
import sys; sys.path.insert(0,'anim')
from zero import *
import skia as sk, io
from PIL import Image
load_shots(); S={d['name']:d for d in ST.SHOTS}; I=[]
for a in sys.argv[2:]:
    n,_,t=a.partition(':'); d=S[n]; L=(d['f1']-d['f0'])/24; t=float(t) if t else L*.6
    im=still(d,[min(t,L-.05)])[0]; I.append(Image.open(io.BytesIO(bytes(im.resize(1280,720).encodeToData(sk.kJPEG,92)))))
c=2 if len(I)<=4 else 3; W_=2560//c; H_=W_*9//16; o=Image.new('RGB',(W_*c,H_*((len(I)+c-1)//c)))
for i,x in enumerate(I): o.paste(x.convert('RGB').resize((W_,H_)),(i%c*W_,i//c*H_))
o.save(sys.argv[1])
