"""Emotional multi-speaker voice-over (Chatterbox Turbo, MIT). python tts.py [ids..]  -> build/vo/<id>.wav, build/lines.json"""
import os,sys,json,re,numpy as np,soundfile as sf,torch,time,warnings;warnings.filterwarnings('ignore')
W=os.environ['VIDEO_WORK'];H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(W+'/build/vo',exist_ok=True)
torch.set_num_threads(int(os.environ.get('THR','1')))
from chatterbox.tts_turbo import ChatterboxTurboTTS as TT
import glob,copy
E={'hook':'[dramatic]','playful':'[happy]','tense':'[dramatic]','shout':'[angry]','calm':'[narration]','panic':'[fear]','dry':'[sarcastic]','shock':'[gasp] [surprised]','curious':'[surprised]','warm':'','happy':'[happy]','angry':'[angry]','nervous':'[fear]','whisper':'[whispering]','confident':'[happy]','sly':'[sarcastic]','pain':'[angry]','joy':'[gasp] [happy]','love':'','sad':'[sigh]','cry':'[crying]','worried':'[fear]','determined':'[dramatic]'}
NE=dict(E,sad='[narration]',warm='[narration]',curious='[narration]',happy='[happy]')
L=[];sec=''
for r in open(H+'/script.txt'):
    r=r.strip()
    if r.startswith('## '):sec=r[3:]
    if not r or r[0]=='#':continue
    i,s,e,t=r.split('|',3);L.append(dict(id=i,spk=s,emo=e,text=t,sec=sec))
json.dump(L,open(W+'/build/script.json','w'),indent=1)
only=sys.argv[1:];todo=[l for l in L if (l['id'] in only or l['spk'] in only) or (not only and not os.path.exists(f"{W}/build/vo/{l['id']}.wav"))]
if todo:
    m=TT.from_local(glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--ResembleAI--chatterbox-turbo/snapshots/*'))[0],'cpu');todo.sort(key=lambda l:l['spk']);cur=None
    for l in todo:
        if l['spk']!=cur:cur=l['spk'];m.prepare_conditionals(f"{W}/ref/{cur}.wav",exaggeration=.0)
        t=l['text'].replace('REWIND','Rewind').replace('p.m.','P M').replace('Nohn','Non');t0=time.time()
        torch.manual_seed(int(os.environ.get('SEED','7'))+sum(map(ord,l['id'])))
        a=m.generate((( NE if cur=='N' else E)[l['emo']]+' '+t).strip(),temperature=.75).squeeze().numpy()
        sf.write(f"{W}/build/vo/{l['id']}.wav",a,m.sr);print(l['id'],cur,round(len(a)/m.sr,2),'s took',round(time.time()-t0,1),flush=True)
print('TTS DONE')
