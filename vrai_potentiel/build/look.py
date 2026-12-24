"""look.py SEC out.jpg [NAME[:t] ...] -> grid; missing plates are reported"""
import sys,io,os; sys.path.insert(0,'anim')
from lueur import *
import skia as sk
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
def one(a):
    n,_,t=a.partition(':'); n=n if n in S else next(iter(S)); d=S[n]; L=(d['f1']-d['f0'])/24
    try: im=still(d,[min(float(t) if t else L*.65,L-.05)],3)[0]; return n,L,bytes(im.resize(640,360).encodeToData(sk.kJPEG,90))
    except Exception as e: return n,L,repr(e)[-110:]
load_shots(sys.argv[1]); S={d['name']:d for d in ST.SHOTS}
if __name__=='__main__':
    A=sys.argv[3:] or [d['name'] for d in ST.SHOTS]
    with ProcessPoolExecutor(int(os.environ.get('J','2'))) as ex: R=list(ex.map(one,A))
    for n,L,b in R:
        if isinstance(b,str): print('ERR',n,b)
    R=[r for r in R if not isinstance(r[2],str)]; c=int(os.environ.get('C','4')); o=Image.new('RGB',(640*c,360*((len(R)+c-1)//c)))
    for i,(n,L,b) in enumerate(R): im=Image.open(io.BytesIO(b)); ImageDraw.Draw(im).text((6,4),f'{n} {L:.1f}s',fill='yellow',stroke_width=2,stroke_fill='black'); o.paste(im,(i%c*640,i//c*360))
    o.save(sys.argv[2],quality=88); print(len(R),'ok')
