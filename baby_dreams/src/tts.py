import sys,os,re,json,time,torch,numpy as np,soundfile as sf
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,W+'/src')
import shots
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
import librosa,difflib
mode=sys.argv[1]; torch.set_num_threads(int(os.environ.get('TH','4')))
S=shots.load(); os.makedirs(W+'/vo/raw',exist_ok=True)
def sec(i): return int(re.match(r's(\d+)',i)[1])
def nar(e,i):
    n=sec(i)
    if e=='_': return "Very quiet, low, intimate and heartbroken storyteller, slow, tender, voice full of emotion, close to tears."
    if e=='~': return "Suspenseful whisper, close to the microphone."
    if n<=22: return "Energetic YouTube storyteller, very fast pace, excited, breathless, dramatic, playful, very expressive."
    if n<=29: return "Fascinated storyteller, full of wonder and mystery, fast pace, expressive."
    if n<=43: return "Funny energetic storyteller, fast comedic timing, playful, amused, very expressive."
    if n<=53: return "Mysterious storyteller, intrigued, rising suspense, fast pace, slightly lower voice."
    if n<=57: return "Funny energetic storyteller, fast comedic timing, playful, very expressive."
    if n<=68: return "Tense suspenseful storyteller at night, scared, low voice, holding his breath, dramatic."
    if n<=85: return "Emotional storyteller, sincere, rising urgency, expressive."
    if n<=106: return "Panicked breathless storyteller in the middle of the action, very fast pace, shouting with adrenaline, extremely dramatic."
    if n<=130: return "Emotional storyteller, full of hope and wonder, rising intensity, expressive."
    return "Warm, joyful, deeply moved storyteller, smiling voice with tears, sincere, expressive."
B={'':"A ten year old boy, curious and nervous, fast, very expressive.",'!':"A boy screaming at the top of his lungs, desperate, panicked, shouting very loudly, voice cracking.",'~':"A scared boy whispering, tense, breathy.",'_':"A boy with a trembling voice, crying softly, very emotional, heartbroken."}
D={'M':"A tiny three year old girl with a very high pitched cute childish voice, American accent, clear pronunciation, bossy and sarcastic like an adult",
'K1':"A tiny two year old toddler boy with a very high pitched, cute, squeaky little baby voice, American accent",
'K2':"A tiny two year old toddler girl with a very high pitched, soft, cute little baby voice, American accent",
'G':"An eighty year old grandfather with a deep, warm, raspy, slightly trembling old voice, American accent, tender",
'L':"An elderly grandmother with a soft, warm, gentle, loving voice, American accent, slow and tender, smiling through tears",
'P':"A thirty five year old mother with a warm natural voice, American accent, very expressive",
'D':"A relaxed clumsy father with a friendly baritone voice, American accent, talking casually over breakfast",
'R':"A gigantic construction worker with an extremely deep, gruff, booming bass voice, American accent",
'W':"A fifty year old woman with an expressive theatrical voice, American accent",
'X':"A nervous middle aged man with an expressive voice, American accent"}
EM={'':", expressive",'!':", screaming and shouting very loudly in panic",'~':", whispering sleepily and mysteriously",'_':", very sad, voice trembling, holding back tears"}
wm=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1)
nz=lambda s:re.sub(r"[^a-z ]","",s.lower().replace('-',' ')).split()
m=Qwen3TTSModel.from_pretrained(W+('/qt/cv' if mode=='cv' else '/qt/vd'),device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa')
only=set(sys.argv[2:]); SI,SN=map(int,os.environ.get('SHARD','0/1').split('/')); CNT=-1
for s in S:
    for j,l in enumerate(s['lines']):
        isn=l['spk'] in 'NB'
        if isn!=(mode=='cv'): continue
        CNT+=1
        if CNT%SN!=SI: continue
        fn=f"{W}/vo/raw/{s['id']}_{j}.wav"; key=l['spk']+l['emo']+l['t']
        k=f"{s['id']}_{j}"
        if only and k not in only: continue
        if os.path.exists(fn) and not only and open(fn+'.txt').read().split('\n')[0]==key: continue
        t0=time.time();best=None
        for a in range(3):
            seed=(7 if not only else int(time.time()))+a*101; torch.manual_seed(seed)
            tx=l['t']
            if mode=='cv':
                ins=nar(l['emo'],s['id']) if l['spk']=='N' else B[l['emo']]
                w,sr=m.generate_custom_voice(text=tx,language='English',speaker='aiden',instruct=ins,max_new_tokens=60+len(tx)*2)
            else:
                d=D[l['spk']]
                if s['id']=='s085b': d="A fat pompous bored old mayor with a slow arrogant nasal baritone voice, American accent"
                w,sr=m.generate_voice_design(text=tx,language='English',instruct=d+EM[l['emo']]+'.',max_new_tokens=60+len(tx)*2)
            x=np.asarray(w[0],np.float32)
            g,_=wm.transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),language='en');h=' '.join(q.text for q in g)
            r=difflib.SequenceMatcher(None,nz(tx),nz(h)).ratio(); wps=len(nz(tx))/(len(x)/sr)
            sc=r-(0.3 if wps<1.1 and len(nz(tx))>4 else 0)-(.3 if wps>6 else 0)
            if best is None or sc>best[0]: best=(sc,x,sr,h)
            if sc>=.88: break
        sf.write(fn,best[1],best[2]);open(fn+'.txt','w').write(key+'\n'+f'{best[0]:.2f} '+best[3])
        print(k,l['spk']+l['emo'],round(best[0],2),round(len(best[1])/best[2],1),'s in',round(time.time()-t0),a+1,'|',best[3][:80] if best[0]<.88 else '',flush=True)
