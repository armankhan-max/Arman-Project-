"""preview: python prev.py out.png cols w  anchor|time ..."""
import sys,time,os
from engine import *
import show
import shots1
try:
    if not os.environ.get('P1'):import shots2
except ImportError as x:print(x)
def T(s):
    try:return float(s)
    except ValueError:return show.T(s)
if __name__=='__main__':
    out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);A=sys.argv[4:]
    if A[0]=='shots':
        a,b=int(A[1]),int(A[2]);n=len(show.SH);ts=[(lambda s,e:s+(e-s)*float(A[3]) if len(A)>3 else (s+e)/2)(show.SH[i]['t'],show.SH[i+1]['t'] if i+1<n else show.TOTAL) for i in range(a,min(b,n))]
    else:ts=[T(x) for x in A]
    E=Engine();h=w*9//16;O=Image.new('RGB',(cols*w,-(-len(ts)//cols)*h));t0=time.time()
    from PIL import ImageDraw
    for i,t in enumerate(ts):
        f=show.at(t);im=Image.fromarray(E.frame(f).copy()).resize((w,h));ImageDraw.Draw(im).text((4,4),'%.1f #%d'%(t,max(k for k,s in enumerate(show.SH) if s['t']<=t+1e-6)),fill=(255,255,0));O.paste(im,(i%cols*w,i//cols*h))
    O.save(out);print(round((time.time()-t0)/len(ts),2),'s/frame')
