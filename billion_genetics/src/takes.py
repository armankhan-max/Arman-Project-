import re,sys
src=open('tts.py').read()
pre=src[:src.index("job,nj=")]; exec(pre)
import soundfile as sf
m=M.from_pretrained(torch.device('cpu')); T=eval(sys.argv[1]); D={l['id']:l for l in L}
for i,txt,n in T:
    l=D[i]; ref,p=CAST[l['spk']]; m.prepare_conditionals(f'../v/{ref}.wav',exaggeration=l['ex'])
    for k in range(n):
        a=m.generate(txt or l['tts'],'fr',exaggeration=l['ex'],cfg_weight=.5,temperature=.65).squeeze().numpy()
        if p!=1.0: a=librosa.resample(a,orig_sr=int(m.sr*p),target_sr=m.sr)
        sf.write(f'tk/{i}_{k}.wav',a,m.sr); print(i,k,round(len(a)/m.sr,2),flush=True)
