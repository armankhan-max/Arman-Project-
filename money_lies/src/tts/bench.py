import sys; sys.path.insert(0,"/tmp/claude-0/s/185612084532/scratchpad/w/tts")
from engine import *; import soundfile as sf
D="Male storyteller in his late twenties, American accent. Warm, dry, youthful voice with a slight rasp, close to the microphone. Relaxed and conversational, like telling a friend a funny true story."
T="It starts three weeks earlier, on your sixteenth birthday. Your grandpa gives you his old jacket."
for dt in (torch.bfloat16,torch.float32):
    t=time.time(); e=Engine(dtype=dt); print("load",dt,round(time.time()-t,1),flush=True)
    for B in ((1,4) if dt==torch.bfloat16 else (1,)):
        cs=e.generate([dict(text=T,instruct=D)]*B,seed=1); s=e.stats
        t=time.time(); w=[e.decode(c) for c in cs]; td=time.time()-t
        au=sum(len(x)/sr for x,sr in w); print(B,s,"decode",round(td,1),"audio",round(au,1),"RTF",round((s['prefill']+s['gen']+td)/au,2),flush=True)
        for i,(x,sr) in enumerate(w): sf.write(f"{W}/tts/logs/b{B}_{i}_{str(dt)[-7:]}.wav",x,sr)
    del e
