import sys,json,os,re,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
from scipy import signal
import difflib
L=json.load(open('lines.json'));m=WhisperModel(os.environ.get('WM','small.en'),device='cpu',compute_type='int8',cpu_threads=int(sys.argv[1]) if len(sys.argv)>1 else 2)
R=json.load(open('qc.json')) if os.path.exists('qc.json') else {}
nrm=lambda s:re.sub(r"[^a-z0-9 ]","",s.lower().replace("'","").replace('-',' ')).split()
for l in L:
    for k in range(9):
        f=f"vo/{l['id']}_{k}.wav";key=f"{l['id']}_{k}"
        if key in R or not os.path.exists(f):continue
        try:x,sr=sf.read(f)
        except Exception:continue
        y=signal.resample_poly(x,2,3).astype(np.float32)
        y=np.concatenate([np.zeros(4000,np.float32),y/(np.abs(y).max()+1e-6)*.8,np.zeros(6000,np.float32)])
        sg,_=m.transcribe(y,language='en',word_timestamps=True,beam_size=4,initial_prompt=None,condition_on_previous_text=False);ws=[[w.word.strip(),round(max(0,w.start-.25),3),round(max(0,w.end-.25),3)] for s in sg for w in s.words]
        a,b=nrm(l['text']),nrm(' '.join(w[0] for w in ws));r=difflib.SequenceMatcher(None,a,b).ratio()
        R[key]=dict(r=round(r,3),d=round(len(x)/sr,2),wps=round(len(a)/(len(x)/sr),2),h=' '.join(w[0] for w in ws),w=ws)
        json.dump(R,open('qc.tmp','w'));os.replace('qc.tmp','qc.json')
        if r<.85:print(key,round(r,2),round(len(x)/sr,1),'|',l['text'],'=>',R[key]['h'],flush=True)
