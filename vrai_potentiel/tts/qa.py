import os,re,glob,json,warnings; warnings.filterwarnings("ignore")
W="/tmp/claude-0/s/074992182571/scratchpad/w/film"; os.environ.setdefault("HF_HOME",W+"/tts/hf"); os.environ["HF_HUB_OFFLINE"]="1"
import numpy as np, torch, soundfile as sf, librosa, jiwer
HUB=W+"/tts/hf/hub/"; snap=lambda r: glob.glob(HUB+"models--"+r.replace("/","--")+"/snapshots/*")[0]
_a=_e=_h=None
import unicodedata
NUM={"17":"dix sept","78":"soixante dix huit","5":"cinq","31":"trente et un","120":"cent vingt","2":"deux","3":"trois","10":"dix","40":"quarante","58":"cinquante huit","68":"soixante huit","4":"quatre","20":"vingt","100":"cent","100000":"cent mille","1":"un","9":"neuf","3e":"troisieme","10e":"dixieme","12":"douze","8":"huit","7":"sept"}
def norm(t):
    t=t.lower().replace("œ","oe").replace("’","'"); t=re.sub(r"(\d)[ .](\d{3})",r"\1\2",t); t="".join(c for c in unicodedata.normalize("NFD",t) if not unicodedata.combining(c)); t=re.sub(r"[^a-z0-9]"," ",t)
    t=" ".join(NUM.get(w,w) for w in t.split()); t=t.replace("monsieur","m").replace("kilos","kg"); return re.sub(r"\s+"," ",t).strip()
def asr(w16,prompt=None):
    global _a
    if _a is None:
        from faster_whisper import WhisperModel; _a=WhisperModel(snap("Systran/faster-whisper-small"),device="cpu",compute_type="int8",cpu_threads=2)
    seg,_=_a.transcribe(w16,language="fr",beam_size=3,word_timestamps=True,initial_prompt=prompt,condition_on_previous_text=False)
    seg=list(seg); return " ".join(s.text.strip() for s in seg),[(x.word.strip(),float(x.start),float(x.end),float(x.probability)) for s in seg for x in s.words]
def wer(ref,hyp):
    r,h=norm(ref),norm(hyp); r2,h2=r.replace(" ",""),h.replace(" ","")
    return 0. if r2==h2 else min(jiwer.wer(r,h or "x"),jiwer.cer(r,h or "x")*3)
def emb(w16):
    global _e
    if _e is None:
        from speechbrain.inference.speaker import EncoderClassifier; p=snap("speechbrain/spkrec-ecapa-voxceleb"); _e=EncoderClassifier.from_hparams(source=p,savedir=W+"/tts/ecapa",overrides={"pretrained_path":p})
    with torch.inference_mode(): v=_e.encode_batch(torch.tensor(w16)[None])[0,0].numpy()
    return v/np.linalg.norm(v)
HEADS="Age Gender Recording_Quality Authenticity Monotone_vs._Expressive Warm_vs._Cold Arousal Valence Serious_vs._Humorous Vulnerable_vs._Emotionally_Detached Sadness Fear Amusement Background_Noise".split()
class Heads:
    def __init__(s,names=HEADS):
        from transformers import WhisperModel,WhisperFeatureExtractor; p=snap("mkrausio/EmoWhisper-AnS-Small-v0.1")
        s.fe=WhisperFeatureExtractor.from_pretrained(p); s.w=WhisperModel.from_pretrained(p,dtype=torch.float32).encoder.eval(); s.h={}
        for n in names:
            d=torch.load(snap("laion/Empathic-Insight-Voice-Small")+f"/model_{n}_best.pth",map_location="cpu",weights_only=True); d={k.replace("_orig_mod.",""):v for k,v in d.items()}
            d["proj.weight"]=d["proj.weight"].half(); s.h[n]=d
    @torch.inference_mode()
    def __call__(s,w16):
        x=s.w(s.fe(w16,sampling_rate=16000,return_tensors="pt").input_features).last_hidden_state.flatten(); o={}
        for n,d in s.h.items():
            y=d["proj.weight"].float()@x+d["proj.bias"].float(); L=sorted({int(k.split(".")[1]) for k in d if k.startswith("mlp.")})
            for i in L: y=torch.relu(y); y=d[f"mlp.{i}.weight"].float()@y+d[f"mlp.{i}.bias"].float()
            o[n]=round(float(y),2)
        return o
def f0(w16):
    f=librosa.yin(w16.astype(float),fmin=60,fmax=600,sr=16000,frame_length=1024,hop_length=256); r=librosa.feature.rms(y=w16,frame_length=1024,hop_length=256)[0][:len(f)]; f=f[:len(r)][r>r.max()*.15]; f=f[(f>62)&(f<590)]
    return (float(np.median(f)),float(np.std(12*np.log2(f/np.median(f))))) if len(f)>3 else (0,0)
def mos(w16):
    from speechmos import dnsmos
    w=np.clip(w16/max(1e-6,abs(w16).max())*.7,-1,1); d=dnsmos.run(w.astype(np.float32),16000); return round(float(d["ovrl_mos"]),2),round(float(d["sig_mos"]),2)
def load16(p): w,sr=sf.read(p,dtype="float32"); return librosa.resample(w,orig_sr=sr,target_sr=16000) if sr!=16000 else w
