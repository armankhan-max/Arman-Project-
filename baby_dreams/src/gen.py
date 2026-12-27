import torch,sys,json,os,time
from diffusers import Flux2KleinPipeline
from PIL import Image
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(sys.argv[1])); w,h=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; steps=int(sys.argv[5]) if len(sys.argv)>5 else 4
os.makedirs(out,exist_ok=True)
pipe=Flux2KleinPipeline.from_pretrained(W+'/klein',text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16)
REF=json.load(open(W+'/refs.json')) if os.path.exists(W+'/refs.json') else {}
with torch.inference_mode():
    for k in (sys.argv[6].split(',') if len(sys.argv)>6 else list(P)):
        fn=f'{out}/{k}.png'
        if os.path.exists(fn): continue
        t=time.time(); e=torch.load(f'{W}/emb/{k}.pt')['e']
        im=[Image.open(x).convert('RGB') for x in REF.get(k,[])] or None
        r=pipe(prompt_embeds=e,image=im,width=w,height=h,num_inference_steps=steps,generator=torch.Generator().manual_seed(sum(map(ord,k)))).images[0]
        if (w,h)==(896,512): r=r.crop((0,4,896,508)).resize((1024,576),Image.LANCZOS)
        r.save(fn); print(k,round(time.time()-t,1),flush=True)
