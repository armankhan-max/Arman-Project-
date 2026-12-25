import sys,os,json,re,unicodedata,difflib,numpy as np,soundfile as sf
from math import gcd
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
from script import L
nm=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s.lower().replace("'",' ').replace('’',' ').replace('-',' ')).encode('ascii','ignore').decode()).split()
R=json.load(open('asr.json')) if os.path.exists('asr.json') else {}
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for l in L:
    p=f"vo/{l['id']}.wav"
    if not os.path.exists(p): continue
    mt=os.path.getmtime(p)
    if R.get(l['id'],{}).get('mt')==mt: continue
    x,sr=sf.read(p,dtype='float32'); x=x if x.ndim==1 else x.mean(1); g=gcd(sr,16000); y=resample_poly(x,16000//g,sr//g).astype('float32')
    t=' '.join(s.text for s in m.transcribe(y,language='fr',beam_size=2)[0]); a,b=nm(l['tts']),nm(t); r=difflib.SequenceMatcher(None,''.join(a),''.join(b)).ratio()
    R[l['id']]=dict(mt=mt,r=round(r,3),dur=len(x)/sr,cps=len(l['tts'])/(len(x)/sr),t=t); print(l['id'],l['spk'],round(r,2),'%.1fs cps %.1f'%(len(x)/sr,R[l['id']]['cps']),'|',l['tts'][:70],'|',t[:90],flush=True)
    json.dump(R,open('asr.json','w'))
