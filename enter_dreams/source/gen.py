import torch,json,os,sys,soundfile as sf,random
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(int(sys.argv[1]));part,parts=int(sys.argv[2]),int(sys.argv[3])
m=ChatterboxTTS.from_pretrained('cpu');L=json.load(open('lines.json'))
for take in range(int(sys.argv[4]),int(sys.argv[5])):
    for i,l in enumerate(L):
        if i%parts!=part: continue
        o=f"vo/{l['id']}_{take}.wav"
        if os.path.exists(o): continue
        if take>=1 and l['sp']=='N' and len(l['text'].split())>14: continue
        torch.manual_seed(1000*take+i)
        e=l['ex'];t=l['text']
        w=m.generate(t,audio_prompt_path=f"refs/{l['sp']}.wav",exaggeration=e,cfg_weight=.5 if e<.6 else .4 if e<.9 else .3,temperature=.75)
        sf.write(o,w.squeeze().numpy(),m.sr);print(o,flush=True)
