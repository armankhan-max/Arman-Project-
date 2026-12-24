import sys; sys.path.insert(0,"/tmp/claude-0/s/185612084532/scratchpad/w/tts")
from engine import *
e=Engine()
D="Male storyteller in his late twenties, American accent. Warm, dry, youthful voice."
T="It starts three weeks earlier, on your sixteenth birthday."
from torch.profiler import profile, ProfilerActivity
acc={'t':0,'c':0}
import time
def wrap(m,k):
    f=m.forward
    def g(*a,**kw):
        t=time.time(); r=f(*a,**kw); acc[k]+=time.time()-t; return r
    m.forward=g
wrap(e.t.model,'t'); wrap(e.cp.model,'c')
for B in (1,12,32):
    acc.update(t=0,c=0); e.generate([dict(text=T,instruct=D,max=24)]*B,seed=1); print(B,e.stats,acc,flush=True)
