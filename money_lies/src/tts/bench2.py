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
for B in (1,8,12):
    acc.update(t=0,c=0); e.generate([dict(text=T,instruct=D,max=40)]*B,seed=1); print(B,e.stats,acc,flush=True)
with profile(activities=[ProfilerActivity.CPU]) as p: e.generate([dict(text=T,instruct=D,max=8)],seed=1)
print(p.key_averages().table(sort_by="self_cpu_time_total",row_limit=14))
