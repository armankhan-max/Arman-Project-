import torch,sys,json,os,time
from diffusers import Flux2KleinPipeline
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(sys.argv[1])); os.makedirs(W+'/emb',exist_ok=True)
todo={k:v for k,v in P.items() if not os.path.exists(f'{W}/emb/{k}.pt') or torch.load(f'{W}/emb/{k}.pt')['p']!=v}
if todo:
    pipe=Flux2KleinPipeline.from_pretrained(W+'/klein',transformer=None,vae=None,torch_dtype=torch.bfloat16)
    with torch.inference_mode():
        for k,v in todo.items():
            t=time.time(); e,_=pipe.encode_prompt(prompt=v,device='cpu',max_sequence_length=256)
            torch.save({'p':v,'e':e.clone()},f'{W}/emb/{k}.pt'); print(k,tuple(e.shape),round(time.time()-t,1),flush=True)
