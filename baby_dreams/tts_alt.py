import sys,os,torch,time,copy,warnings,multiprocessing as mp;warnings.filterwarnings('ignore')
torch.set_num_threads(1)
from chatterbox.tts import ChatterboxTTS
import soundfile as sf
from lines import load
REF=dict(KID='kid2',MILO='bella6r',OTIS='heart6r',B1='nicole6r',B2='lily6r',B3='heart4r',DAD='michael',DUCKMAN='fenrir',SISTER='lily',GRANDPA='george')
SOFT={'milo':0,'truth':1}
def main():
    L=load(); ids=[int(x) for x in sys.argv[2:]] or [l['i'] for l in L]; seed=int(sys.argv[1])
    todo=[l for l in L if l['i'] in ids and (seed or not os.path.exists(f"vo/{l['i']:03d}.wav")) and not l['text'].startswith('Pss')]
    m=ChatterboxTTS.from_pretrained('cpu'); C={}
    default=m.conds
    for who in {l['who'] for l in todo}:
        for md in ('x','s'):
            if who=='N': C[who,md]=default
            else: m.prepare_conditionals(f'refs/{REF[who]}_{md}.wav'); C[who,md]=m.conds
    done=set()
    for c in C.values():   # shorter timbre prompt, fewer solver steps: same voice, much less work
        g=c.gen
        if id(g) in done: continue
        done.add(id(g)); n=125
        if g['prompt_token'].shape[1]>n: g['prompt_token']=g['prompt_token'][:,:n]; g['prompt_token_len']=torch.tensor([n]); g['prompt_feat']=g['prompt_feat'][:,:2*n]
    inf=m.s3gen.inference; m.s3gen.inference=lambda **k: inf(n_cfm_timesteps=6,**k)
    ctx=mp.get_context('fork'); nx=ctx.Value('i',0)
    def work():
        while 1:
            with nx.get_lock(): k=nx.value; nx.value+=1
            if k>=len(todo): return
            l=todo[k]; md=l['mood']; ex={'n':.55,'!':.72,'~':.45}[md]
            if l['who']=='N' and l['sec'] in('truth',): ex=.45
            m.conds=copy.deepcopy(C[l['who'],'s' if md=='~' else 'x'])
            t=l.get('say',l['text']).replace('Heh, heh, heh','Ha ha ha').replace('Goo.','Goo goo.')
            torch.manual_seed(seed*1000+l['i']); t0=time.time()
            w=m.generate(t,exaggeration=ex,cfg_weight=.35 if md!='~' else .45,temperature=.75)[0].numpy()
            sf.write(f"alt/{l['i']:03d}_{seed}.wav",w,m.sr); print(l['i'],l['who'],round(len(w)/m.sr,2),round(time.time()-t0),flush=True)
    P=[ctx.Process(target=work) for _ in range(int(os.environ.get('NP',3)))]; [p.start() for p in P]; [p.join() for p in P]
with torch.inference_mode(): main()
