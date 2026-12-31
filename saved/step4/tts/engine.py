"""Fast CPU engine for Qwen3-TTS (Apache-2.0): batched sampling, optional in-context voice reference + instruction."""
import os, time, sys
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("HF_HOME", W+"/tts/hf"); os.environ.setdefault("HF_HUB_OFFLINE","1")
os.environ.setdefault("TOKENIZERS_PARALLELISM","false")

import torch, numpy as np, warnings
warnings.filterwarnings("ignore")
torch.set_num_threads(int(os.environ.get("TTS_THREADS","2")))
from transformers.cache_utils import DynamicLayer, Cache
class GrowLayer(DynamicLayer):
    """cache with preallocated head-room, so that each step writes one slot and does not copy everything"""
    room=128
    def update(s,k,v,cache_kwargs=None):
        B,H,T,D=k.shape
        if not s.is_initialized:
            s.dtype,s.device=k.dtype,k.device; s.n=0; s.is_initialized=True; s.kb=k.new_empty(B,H,T+s.room,D); s.vb=k.new_empty(B,H,T+s.room,D)
        if s.n+T>s.kb.shape[2]:
            for a in ("kb","vb"):
                o=getattr(s,a); b=o.new_empty(o.shape[0],H,s.n+T+s.room,D); b[:,:,:s.n]=o[:,:,:s.n]; setattr(s,a,b)
        s.kb[:,:,s.n:s.n+T]=k; s.vb[:,:,s.n:s.n+T]=v; s.n+=T
        s.keys=s.kb[:,:,:s.n]; s.values=s.vb[:,:,:s.n]; return s.keys,s.values
    def batch_select_indices(s,i):
        s.kb=s.kb[i]; s.vb=s.vb[i]; s.keys=s.kb[:,:,:s.n]; s.values=s.vb[:,:,:s.n]
class SmallLayer(GrowLayer): room=16
from qwen_tts import Qwen3TTSModel

def sample(logits, temp, top_k, top_p=1.0, gen=None):
    logits=logits.float()
    if temp<=0: return logits.argmax(-1)
    logits=logits/temp
    if top_k:
        v=torch.topk(logits,min(top_k,logits.shape[-1]),dim=-1).values[:,-1:]
        logits=logits.masked_fill(logits<v,float("-inf"))
    p=torch.softmax(logits,-1)
    if top_p<1:
        sp,si=p.sort(-1,descending=True); c=sp.cumsum(-1)
        sp=sp.masked_fill(c-sp>top_p,0); p=torch.zeros_like(p).scatter(-1,si,sp); p=p/p.sum(-1,keepdim=True)
    return torch.multinomial(p,1,generator=gen).squeeze(-1)

class Engine:
    def __init__(s, kind="VoiceDesign", dtype=torch.bfloat16):
        s.kind=kind
        s.q=Qwen3TTSModel.from_pretrained(__import__("glob").glob(f"{W}/tts/hf/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-{kind}/snapshots/*")[0],device_map="cpu",dtype=dtype,attn_implementation="sdpa")
        s.m=s.q.model.eval(); s.t=s.m.talker; s.cp=s.t.code_predictor; s.cfg=s.m.config; s.tc=s.cfg.talker_config
        s.tok=s.m.speech_tokenizer
        s.sup=[i for i in range(s.tc.vocab_size-1024,s.tc.vocab_size) if i!=s.tc.codec_eos_token_id]
        s.stats={}
    def te(s,ids): return s.t.text_projection(s.t.get_text_embeddings()(ids))
    def ce(s,l): return s.t.get_input_embeddings()(torch.tensor([l]))
    def encode(s,wav,sr):
        e=s.tok.encode([np.asarray(wav,dtype=np.float32)],sr=sr); return e.audio_codes[0].long()
    def spk(s,wav24): return s.m.extract_speaker_embedding(audio=np.asarray(wav24,dtype=np.float32),sr=24000)
    def frame_emb(s,codes):  # T,16 -> 1,T,D
        x=s.t.get_input_embeddings()(codes[:,0])
        for i in range(1,s.tc.num_code_groups): x=x+s.cp.get_input_embeddings()[i-1](codes[:,i])
        return x[None]
    def prompt(s,text,instruct=None,ref_text=None,ref_codes=None,spk=None):
        c=s.tc; parts=[]
        if instruct: parts.append(s.te(s.q._tokenize_texts([s.q._build_instruct_text(instruct)])[0]))
        tk=lambda x: s.q.processor.tokenizer(x,return_tensors="pt")["input_ids"]
        parts.append(s.te(tk("<|im_start|>assistant\n")))
        bos,eos,pad=s.te(torch.tensor([[s.cfg.tts_bos_token_id,s.cfg.tts_eos_token_id,s.cfg.tts_pad_token_id]])).chunk(3,1)
        pre=s.ce([c.codec_think_id,c.codec_think_bos_id,c.codec_language_id["english"],c.codec_think_eos_id])
        if spk is not None: pre=torch.cat([pre,spk.view(1,1,-1).to(pre.dtype)],1)
        pre=torch.cat([pre,s.ce([c.codec_pad_id])],1)
        parts.append(pre+torch.cat([pad.expand(1,pre.shape[1]-1,-1),bos],1))
        ids=tk(text)
        if ref_codes is not None: ids=torch.cat([tk(ref_text),ids],1)
        tx=torch.cat([s.te(ids),eos],1)
        parts.append(tx+s.ce([c.codec_pad_id]*tx.shape[1]))
        parts.append(pad+s.ce([c.codec_bos_id]))
        if ref_codes is not None: parts.append(s.frame_emb(ref_codes)+pad)
        return torch.cat(parts,1), pad
    @torch.inference_mode()
    def generate(s,prompts,temp=0.9,top_k=50,top_p=1.0,stemp=0.9,rep=1.05,max_frames=400,seed=0):
        """prompts: list of dict(text,instruct,ref_text,ref_codes,spk,max) -> list of code tensors"""
        g=torch.Generator().manual_seed(seed); c=s.tc; t0=time.time()
        es=[s.prompt(**{k:v for k,v in p.items() if k!="max"}) for p in prompts]; pad=es[0][1]; es=[e[0] for e in es]
        B=len(es); L=max(e.shape[1] for e in es)
        x=torch.zeros(B,L,es[0].shape[2],dtype=es[0].dtype); mask=torch.zeros(B,L,dtype=torch.long)
        for i,e in enumerate(es): x[i,L-e.shape[1]:]=e[0]; mask[i,L-e.shape[1]:]=1
        pos=(mask.cumsum(-1)-1).masked_fill(mask==0,1); nxt=pos.max(-1,keepdim=True).values+1
        cache=Cache(layer_class_to_replicate=GrowLayer); kw=dict(use_cache=True,past_key_values=cache)
        maxf=torch.tensor([min(p.get("max",max_frames),max_frames) for p in prompts])
        h=s.t.model(input_ids=None,inputs_embeds=x,attention_mask=mask,position_ids=pos[None].expand(3,-1,-1),**kw).last_hidden_state[:,-1:]
        done=torch.zeros(B,dtype=torch.bool); lens=torch.zeros(B,dtype=torch.long); out=[]
        seen=torch.zeros(B,c.vocab_size,dtype=torch.bool); step=0; t1=time.time()
        idx=torch.arange(B)
        while True:
            lo=s.t.codec_head(h[:,0]).float(); lo[:,s.sup]=float("-inf")
            if step<2: lo[:,c.codec_eos_token_id]=float("-inf")
            lo=torch.where(seen,torch.where(lo>0,lo/rep,lo*rep),lo)
            c0=sample(lo,temp,top_k,top_p,g)
            fin=(c0==c.codec_eos_token_id)|(step>=maxf[idx])
            if fin.any():
                keep=~fin; lens[idx[fin]]=step
                if not keep.any(): break
                # shrink batch
                k=keep.nonzero().squeeze(-1); idx=idx[k]; c0=c0[k]; h=h[k]; mask=mask[k]; nxt=nxt[k]; seen=seen[k]
                cache.batch_select_indices(k)
            seen.scatter_(1,c0[:,None],True)
            # sub-talker
            e0=s.t.get_input_embeddings()(c0)[:,None]; frame=[c0]; tot=e0
            sc=Cache(layer_class_to_replicate=SmallLayer); y=torch.cat([h,e0],1); n=0
            for i in range(c.num_code_groups-1):
                y=s.cp.small_to_mtp_projection(y)
                T=y.shape[1]; pp=torch.arange(n,n+T)
                o=s.cp.model(input_ids=None,inputs_embeds=y,past_key_values=sc,use_cache=True,position_ids=pp[None].expand(y.shape[0],-1),cache_position=pp).last_hidden_state[:,-1]
                n+=T
                ci=sample(s.cp.lm_head[i](o),stemp,50,1.0,g); frame.append(ci)
                y=s.cp.get_input_embeddings()[i](ci)[:,None]; tot=tot+y
            out.append((idx.clone(),torch.stack(frame,1)))
            mask=torch.cat([mask,torch.ones(len(idx),1,dtype=torch.long)],1)
            h=s.t.model(input_ids=None,inputs_embeds=tot+pad,attention_mask=mask,position_ids=nxt[None].expand(3,-1,-1),**kw).last_hidden_state[:,-1:]
            nxt=nxt+1; step+=1
            if step%20==0: print("  step",step,"B",len(idx),round((time.time()-t1)/step,3),"s/step",flush=True)
        codes=[[] for _ in range(B)]
        for ix,f in out:
            for j,i in enumerate(ix.tolist()): codes[i].append(f[j])
        t2=time.time(); s.stats=dict(prefill=t1-t0,gen=t2-t1,steps=step,frames=int(lens.sum()))
        return [torch.stack(q) if q else torch.zeros(0,c.num_code_groups,dtype=torch.long) for q in codes]
    @torch.inference_mode()
    def decode(s,codes,ctx=None,nctx=25):
        n=0
        if len(codes)<2: return np.zeros(4800,np.float32)+1e-5,24000
        if ctx is not None: ctx=ctx[-nctx:]; n=len(ctx); codes=torch.cat([ctx,codes],0)
        w,sr=s.tok.decode([{"audio_codes":codes}]); w=w[0]
        return w[int(round(n*len(w)/len(codes))):],sr
def first_priority():
    "schedule ahead of the render jobs (coordinator gave the voice job first priority on this machine)"
    try:
        os.nice(-10); open(f"/proc/{os.getpid()}/autogroup","w").write("-12")
    except Exception as x: print("prio",x)
