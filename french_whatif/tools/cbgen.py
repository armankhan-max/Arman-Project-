import sys, os, re, torch, torchaudio as ta, json, random
torch.set_num_threads(int(os.environ.get('NT','4')))
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
S='/tmp/claude-0/s/101591319666/scratchpad'
lines=[]
for raw in open(sys.argv[1], encoding='utf-8'):
    raw=raw.rstrip('\n')
    if not raw or raw.startswith('#'): continue
    sp,txt=raw.split('|',1); lines.append((sp.lstrip('+'),txt))
only=set(int(x) for x in sys.argv[2].split(',')) if len(sys.argv)>2 and sys.argv[2] else None
seed_off=int(sys.argv[3]) if len(sys.argv)>3 else 0
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu")
EX={'N':0.55,'M':0.6,'T':0.6,'L':0.7,'S':0.6,'B':0.65,'D':0.55,'O':0.5,'P':0.5,'K':0.65,'I':0.6}
conds={}
for i,(sp,txt) in enumerate(lines):
    if only is not None and i not in only: continue
    out=f'{S}/tts/raw/{i:03d}_{sp}.wav'
    if only is None and os.path.exists(out): continue
    t=txt.replace('«','').replace('»','').replace('…','...').strip()
    t=re.sub(r'\s+',' ',t)
    ex=EX[sp]+(0.15 if t.endswith('!') else 0)
    torch.manual_seed(1000+i+seed_off*7919); random.seed(i+seed_off)
    w=m.generate(t, language_id='fr', audio_prompt_path=f'{S}/refs/{sp}.wav', exaggeration=min(ex,0.9), cfg_weight=0.5, temperature=0.8)
    ta.save(out, w, m.sr); print('done',i,sp,round(w.shape[-1]/m.sr,2),t[:50],flush=True)
