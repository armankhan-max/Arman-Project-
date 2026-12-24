"""Expressive multi-speaker voice-over (Chatterbox, MIT). Best-of-N takes per line, scored by speech recognition.
usage: tts.py <worker> <nworkers>   (run inside the work dir)"""
import sys,time,re,difflib,os,json,random,torch,numpy as np,librosa,soundfile as sf
W,NW=int(sys.argv[1]),int(sys.argv[2]); torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'script.txt')
EM={'n':(.5,.5),'hook':(.7,.4),'dry':(.38,.5),'slow':(.55,.35),'soft':(.42,.4),'whisper':(.35,.45),'excited':(.85,.35),'shout':(1.15,.35),'scream':(1.35,.35),'worried':(.75,.4),'angry':(.95,.35),'laugh':(1.0,.35),'serious':(.6,.35)}
REF={'champ':'champ','pip':'kid'}
L=[l.rstrip('\n').split('|') for l in open(SRC) if l.strip() and l[0]!='#']
nt=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
m=ChatterboxTTS.from_local('cb/base','cpu')
m.t3.tfmr=torch.ao.quantization.quantize_dynamic(m.t3.tfmr,{torch.nn.Linear},dtype=torch.qint8)   # int8 + bf16: ~2x faster on CPU
est=m.s3gen.flow.decoder.estimator; ef=est.forward
def fw(*a,**k):
    with torch.autocast('cpu',dtype=torch.bfloat16): return ef(*a,**k).float()
est.forward=fw
asr=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1)
L=sorted(L,key=lambda l:l[1])            # group by speaker
for i,(id_,who,em,text,_) in enumerate(L):
    out=f'raw/{id_}.wav'
    if i%NW!=W or os.path.exists(out): continue
    ex,cfg=EM[em]; hot=em in('shout','scream'); best=None; t0=time.time()
    say=text.replace('!!','!')
    if len(nt(say))==1 and not hot: say=say       # single words are fragile: more takes
    n=4 if (hot or len(nt(say))<=3) else 2
    m.prepare_conditionals(f'ref/{REF.get(who,who)}.wav',exaggeration=ex)
    for k in range(n+2):
        torch.manual_seed(1000*k+len(text)); random.seed(k)
        w=m.generate(say,exaggeration=ex,cfg_weight=cfg,temperature=.8 if k<n else .6).squeeze().numpy()
        w,_ix=librosa.effects.trim(w,top_db=38); a16=librosa.resample(w,orig_sr=m.sr,target_sr=16000)
        hyp=' '.join(s.text for s in asr.transcribe(a16,language='en')[0]); A,B=nt(text),nt(hyp)
        r=difflib.SequenceMatcher(None,' '.join(A),' '.join(B)).ratio()
        wps=len(A)/max(.1,len(w)/m.sr); pen=.25*max(0,wps-4.2)+.3*max(0,1.3-wps)*(len(A)>3)+.15*max(0,len(w)/m.sr-1.6)*(len(A)<=1)
        f0=librosa.yin(a16,fmin=70,fmax=600,sr=16000); s=r-pen+(.00035*np.percentile(f0,80) if hot else 0)
        if best is None or s>best[0]: best=(s,w,hyp,r)
        if best[3]>.9 and (k+1>=n or (not hot and best[0]>.95)): break
    sf.write(out,best[1],m.sr); print(id_,round(best[3],2),round(len(best[1])/m.sr,1),round(time.time()-t0),'|',best[2],flush=True)
print('DONE',flush=True)
