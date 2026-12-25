"""French voice-over with emotion (Chatterbox Multilingual, MIT). python tts.py I N [ids..] -> build/vo/<id>.wav   (SEED=.., THR=..)"""
import os,sys,json,time,warnings;warnings.filterwarnings('ignore')
W=os.environ['VIDEO_WORK'];H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(W+'/build/vo',exist_ok=True);
# emotion -> (exaggeration, cfg weight, temperature)
E={'hook':(.7,.45,.75),'tense':(.65,.45,.75),'calm':(.5,.5,.7),'dry':(.45,.5,.7),'happy':(.75,.45,.8),'curious':(.6,.45,.75),'warm':(.5,.5,.7),'sad':(.55,.45,.7),'playful':(.75,.4,.8),'shout':(1.15,.3,.8),'panic':(1.0,.35,.8),'shock':(1.0,.35,.8),'nervous':(.75,.4,.8),
'angry':(.95,.35,.8),'whisper':(.35,.5,.65),'confident':(.6,.45,.7),'sly':(.65,.4,.75),'pain':(1.1,.3,.8),'joy':(1.0,.35,.8),'love':(.6,.45,.7),'cry':(.95,.35,.75),'worried':(.7,.4,.75),'cold':(.4,.5,.65),'desperate':(1.1,.3,.8),'determined':(.7,.45,.7)}
def script():
    L=[];sec=''
    for r in open(H+'/script.txt'):
        r=r.strip()
        if r.startswith('## '):sec=r[3:]
        if not r or r[0]=='#':continue
        i,s,e,t=r.split('|',3);L.append(dict(id=i,spk=s,emo=e,text=t,sec=sec))
    json.dump(L,open(W+'/build/script.json','w'),indent=1,ensure_ascii=False);return L
if __name__=='__main__':
    I,N=int(sys.argv[1]),int(sys.argv[2]);only=sys.argv[3:];L=script();todo=[l for l in L if (l['id'] in only or l['spk'] in only) or (not only and l['spk'] not in('N','YOU') and not os.path.exists(f"{W}/build/vo/{l['id']}.wav"))];todo.sort(key=lambda l:l['spk']);todo=todo[I::N]
    import torch,soundfile as sf;torch.set_num_threads(int(os.environ.get('THR','2')));import chatterbox.models.t3.t3 as t3m;t3m.tqdm=lambda x,*a,**k:x
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
    m=M.from_local(W+'/mtl','cpu');cur=None
    for l in todo:
        if l['spk']!=cur:cur=l['spk'];m.prepare_conditionals(f"{W}/ref/{cur}.wav",exaggeration=.5)
        t=l['text'].replace('...','…').replace('pleu…','pleu');ex,cf,te=E[l['emo']];t0=time.time();torch.manual_seed(int(os.environ.get('SEED','7'))+sum(map(ord,l['id'])));a=m.generate(t,'fr',exaggeration=ex,cfg_weight=cf,temperature=te).squeeze().numpy();sf.write(f"{W}/build/vo/{l['id']}.wav",a,m.sr);print(l['id'],cur,round(len(a)/m.sr,2),'s took',round(time.time()-t0,1),flush=True)
    print('TTS DONE')
