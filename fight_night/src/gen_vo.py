import sys, json, torch, soundfile as sf, numpy as np, os
torch.set_num_threads(4)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
lang=sys.argv[1]; ncand=int(sys.argv[2]); only=[int(x) for x in sys.argv[3:]]
S=json.load(open('script.json'))
ref={'en':'../tts/ref_am_puck.wav','hi':'../tts/ref_hm_omega.wav'}[lang]
m=ChatterboxMultilingualTTS.from_pretrained(device="cpu")
os.makedirs(f'vo_{lang}',exist_ok=True)
for i,txt in enumerate(S[lang]):
    if only and i not in only: continue
    for c in range(ncand):
        torch.manual_seed(1000*i+c)
        w=m.generate(txt, language_id=lang, audio_prompt_path=ref, exaggeration=0.65, cfg_weight=0.5, temperature=0.8)
        a=w.squeeze().numpy()
        sf.write(f'vo_{lang}/l{i}_c{c}.wav',a,m.sr); print(lang,i,c,round(len(a)/m.sr,2),flush=True)
