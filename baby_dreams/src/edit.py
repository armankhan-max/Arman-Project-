"""Face edits with klein: closed / open mouth for talking shots, blinks for others. Writes transparent overlays in pre/<k>/.  edit.py enc | gen"""
import sys,os,json,re,glob,time,cv2,numpy as np,torch
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,W+'/src')
import shots
E={'mc':"Edit the image: the character's mouth is closed, lips together in a simple line. Keep everything else exactly identical: same face, same eyes, same hair, same line art, same colors, same position.",
'mo':"Edit the image: the character is talking with the mouth wide open, tongue visible. Keep everything else exactly identical: same face, same eyes, same hair, same line art, same colors, same position.",
'bl':"Edit the image: both of the character's eyes are closed, simple curved eyelid lines. Keep everything else exactly identical: same mouth, same hair, same line art, same colors, same position."}
if sys.argv[1]=='enc':
    json.dump({'e_'+k:v for k,v in E.items()},open(W+'/ed.json','w'));sys.exit()
from diffusers import Flux2KleinPipeline
from PIL import Image
import prep
FC=json.load(open(W+'/face.json')) if os.path.exists(W+'/face.json') else {}
SKIP=json.load(open(W+'/skip.json')) if os.path.exists(W+'/skip.json') else {}
emb={k:torch.load(f'{W}/emb/e_{k}.pt')['e'] for k in E}
pipe=Flux2KleinPipeline.from_pretrained(W+'/klein',text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16);pipe.set_progress_bar_config(disable=True)
S=shots.load();only=set(sys.argv[2:])
for s in S:
    k=s['id']
    if only and k not in only: continue
    d=f'{W}/pre/{k}'
    if not os.path.exists(d+'/f.json') or (os.path.exists(d+'/ed.json') and not only): continue
    J=json.load(open(d+'/f.json'));F=J['faces'];sk=SKIP.get(k,'')
    if not F or sk=='all': continue
    i=FC.get(k)
    nt=i==-1
    if isinstance(i,dict): i=list(i.values())[0]
    if nt: i=None
    f=F[i] if i is not None and i<len(F) else max(F,key=lambda f:f[2]*f[3])
    talk=not nt and any(l['spk']!='N' for l in s['lines']); slp=bool(re.search('asleep|sleep|snor|eyes closed|eyes shut|squeezed',s['p']))
    todo=(['mc','mo'] if talk and 'm' not in sk else [])+(['bl'] if not slp and 'b' not in sk else [])
    if f[3]<45: todo=[]
    im=cv2.imread(d+'/full.jpg');H,WW=im.shape[:2];q=WW/1024
    cx,cy=(f[0]+f[2]/2)*q,(f[1]+f[3]/2)*q;R=max(f[2],f[3])*q*.68;x0,y0=int(cx-R),int(cy-R);n=int(2*R)
    pad=cv2.copyMakeBorder(im,n,n,n,n,cv2.BORDER_REPLICATE);cr=pad[y0+n:y0+2*n,x0+n:x0+2*n]
    sz=256 if f[3]<230 else 384
    ref=Image.fromarray(cv2.resize(cr,(sz,sz),interpolation=cv2.INTER_AREA)[:,:,::-1]);res={}
    for e in todo:
        t=time.time();sz=256 if e=='bl' or f[3]<230 else 384;ref=Image.fromarray(cv2.resize(cr,(sz,sz),interpolation=cv2.INTER_AREA)[:,:,::-1])
        with torch.inference_mode(): o=pipe(prompt_embeds=emb[e],image=[ref],width=sz,height=sz,num_inference_steps=int(os.environ.get('ST','4')),generator=torch.Generator().manual_seed(5)).images[0]
        o=np.asarray(o)[:,:,::-1]; r0=np.asarray(ref)[:,:,::-1].astype(np.float32)
        yy,xx=np.mgrid[0:sz,0:sz]/sz; fh=f[3]*q/n;fw=f[2]*q/n
        if e=='bl': m=np.clip(1.6-np.sqrt(((xx-.5)/(fw*.56))**2+((yy-(.5-fh*.03))/(fh*.33))**2)*1.6,0,1)*1.0
        else: m=np.clip(1.6-np.sqrt(((xx-.5)/(fw*.36))**2+((yy-(.5+fh*.31))/(fh*.24))**2)*1.6,0,1)
        m=np.clip(m*2.2,0,1);df=np.abs(o.astype(np.float32)-r0).mean(2)
        out=float(df[(m<.02)&(np.hypot(xx-.5,yy-.5)<.42)].mean());ins=float(df[m>.5].mean())
        ring=(m>.02)&(m<.6);off=np.median(r0[ring]-o[ring],axis=0);res[e]=[round(out,1),round(ins,1),round(time.time()-t,1)]
        up=prep.upscale(o.copy(),n).astype(np.float32)[:n,:n];up=cv2.resize(up,(n,n))+(off if np.abs(off).max()<25 else 0)
        A=np.zeros((H,WW,4),np.uint8);mu=cv2.resize(m.astype(np.float32),(n,n));P=np.dstack([np.clip(up,0,255),mu*255]).astype(np.uint8)
        a0,b0=max(0,x0),max(0,y0);a1,b1=min(WW,x0+n),min(H,y0+n);A[b0:b1,a0:a1]=P[b0-y0:b1-y0,a0-x0:a1-x0]
        cv2.imwrite(d+'/'+{'mc':'mo_a','mo':'mo_b','bl':'blink'}[e]+'.png',A,[16,2])
        cv2.imwrite(f'{W}/edq/{k}_{e}.jpg',np.hstack([np.asarray(ref)[:,:,::-1],o,(r0*(1-m[...,None])+(o+off*(np.abs(off).max()<25))*m[...,None]).clip(0,255).astype(np.uint8)]))
    json.dump(res,open(d+'/ed.json','w'));print(k,res,flush=True)
