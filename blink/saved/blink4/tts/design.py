"""Make anchor candidates. usage: design.py N CHAR..."""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *; from voices import V; import soundfile as sf
first_priority(); n=int(sys.argv[1]); chars=sys.argv[2:] or list(V); os.makedirs(W+"/tts/cand",exist_ok=True); e=Engine()
jobs=[(c,k) for c in chars for k in range(n)]
for b in range(0,len(jobs),32):
    J=jobs[b:b+32]; cs=e.generate([dict(text=V[c]["ref"],instruct=V[c]["desc"]+" "+V[c]["st"]) for c,k in J],seed=100+b,max_frames=200); print(J[0],e.stats,flush=True)
    for (c,k),x in zip(J,cs):
        w,sr=e.decode(x); sf.write(f"{W}/tts/cand/{c}_{k}.wav",w,sr); torch.save(x,f"{W}/tts/cand/{c}_{k}.pt")
