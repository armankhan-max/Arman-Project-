import sys, json, numpy as np, soundfile as sf
sys.path.insert(0, sys.argv[1]+'/code')
from script import B
from kokoro_onnx import Kokoro
S=sys.argv[1]
k=Kokoro(S+'/tts/kokoro-v1.0.onnx',S+'/tts/voices-v1.0.bin')
v=k.get_voice_style('am_michael')*0.75+k.get_voice_style('am_onyx')*0.25
durs=[]
for i,bt in enumerate(B):
    if bt['say']:
        a,sr=k.create(bt['say'],voice=v,speed=1.0,lang='en-us')
        # trim silence
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-240):idx[-1]+1200]
        sf.write(f'{S}/vo/{i:03d}.wav',a,sr)
        d=len(a)/sr
    else: d=0
    durs.append(d); print(i,round(d,2),flush=True)
json.dump(durs,open(S+'/vo/durs.json','w'))
print('TOTAL',sum(durs))
