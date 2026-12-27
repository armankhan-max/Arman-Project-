import sys,os,re,json,difflib,numpy as np,soundfile as sf,scipy.signal as ss
from lines import load
from faster_whisper import WhisperModel
m=WhisperModel('small.en',compute_type='int8',cpu_threads=1); D=json.load(open('ver.json')) if os.path.exists('ver.json') else {}
nm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ').replace('—',' ')).split()
a0,a1=int(sys.argv[1]),int(sys.argv[2]); import time; T=time.time()
for l in load()[a0:a1]:
    f=f"vo/{l['i']:03d}.wav"; k=str(l['i'])
    if not os.path.exists(f) or time.time()-T>100: continue
    mt=os.path.getmtime(f)
    if k in D and D[k][0]==mt: continue
    a,sr=sf.read(f); a=ss.resample_poly(a,16000,sr).astype('float32'); s=' '.join(x.text for x in m.transcribe(a,beam_size=2)[0]); r=difflib.SequenceMatcher(None,nm(l['text']),nm(s)).ratio(); w=len(nm(l['text'])); D[k]=[mt,round(r,2),round(len(a)/16000,2),w,s.strip()]
    json.dump(D,open('ver.json','w'))
for l in load()[a0:a1]:
    d=D.get(str(l['i']))
    if d and (d[1]<.86 or d[2]/d[3]>.62 and d[3]>3): print(l['i'],l['who'],d[1],d[2],'|',l['text'],'=>',d[4])
print(len(D))
