import sys,os,time,re,json,torch,numpy as np,soundfile as sf,difflib,unicodedata
torch.set_num_threads(2)
_l=torch.load
def _p(*a,**k): k['map_location']='cpu'; return _l(*a,**k)
torch.load=_p
import tqdm
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
import librosa
from script import L; from cast import CAST
job,nj=int(sys.argv[1]),int(sys.argv[2]); only=set(sys.argv[3].split(',')) if len(sys.argv)>3 else None
todo=[l for l in L if (l['id'] in only if only else True) and not(os.path.exists(f"vo/{l['id']}.wav") and not only)]
todo.sort(key=lambda l:(l['spk'],l['id']))
# contiguous split by estimated length
tot=sum(len(l['tts']) for l in todo); acc=0; mine=[]
for l in todo:
    if int(acc/tot*nj)==job: mine.append(l)
    acc+=len(l['tts'])
m=M.from_pretrained(torch.device('cpu')); cur=None
for l in mine:
    ref,p=CAST[l['spk']]
    t=time.time()
    k=(l['spk'],l['ex'])
    if cur!=k: m.prepare_conditionals(f'../v/{ref}.wav',exaggeration=l['ex']); cur=k
    a=m.generate(l['tts'],'fr',exaggeration=l['ex'],cfg_weight=.5 if l['ex']<.8 else .35,temperature=.75).squeeze().numpy()
    if p!=1.0:
        n=len(a); a=librosa.resample(a,orig_sr=int(m.sr*p),target_sr=m.sr); a=librosa.effects.time_stretch(a,rate=len(a)/n*1.0) if False else a
    sf.write(f"vo/{l['id']}.tmp.wav",a,m.sr); os.replace(f"vo/{l['id']}.tmp.wav",f"vo/{l['id']}.wav")
    print(l['id'],l['spk'],round(len(a)/m.sr,1),'took',round(time.time()-t),flush=True)
