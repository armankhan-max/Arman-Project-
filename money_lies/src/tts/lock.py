import sys; sys.path.insert(0,"/tmp/claude-0/s/185612084532/scratchpad/w/tts")
from qa import *; from voices import V; import shutil
for a in sys.argv[1:]:
    c,k=a.split(":"); d=f"{W}/tts/anchor/{c}"; s=f"{W}/tts/cand/{c}_{k}"; shutil.copy(s+".pt",d+".pt"); shutil.copy(s+".wav",d+".wav"); open(d+".txt","w").write(V[c]["ref"]); np.save(d+".npy",emb(load16(s+".wav")))
