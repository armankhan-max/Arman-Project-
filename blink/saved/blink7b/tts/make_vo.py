"""Voice-over maker. python make_vo.py [--ids a01 b02] [--redo] [--takes N] [--seed S] [--pick-only] ; resumable: finished ids are skipped.
Anchors: tts/anchor/<SPK>.pt/.txt . Optional per-id tweaks: tts/tweaks.json {id:{"say","note","temp","gain","pick","rate","anchor","pad"}}"""
import sys,argparse; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *; from voices import V; import qa, json, re, glob, difflib, soundfile as sf, scipy.signal as ss, pyloudnorm as pyln, librosa
T=W+"/tts/takes"; os.makedirs(T,exist_ok=True); VO=W+"/vo"
def script():
    o=[]
    for l in open(W+"/notes/script.txt"):
        if l.strip() and l[0]!="#" and l.count("|")>=3:
            a=[x.strip() for x in l.split("|",3)]; o.append(dict(id=a[0],spk=a[1],note=a[2],text=a[3]))
    return o
S=script(); BY={l["id"]:l for l in S}
tw=lambda i: (json.load(open(W+"/tts/tweaks.json")) if os.path.exists(W+"/tts/tweaks.json") else {}).get(i,{})
nw=lambda t: len(re.findall(r"[A-Za-z']+",t))
big=lambda l: l["id"][0] in "adefg"
SLOW="Speak slowly and softly, with room to breathe. "; 
PACE=float(open(W+"/notes/pace.txt").read()) if os.path.exists(W+"/notes/pace.txt") else 1.0   # 1.1 = ten percent quicker film
def pace(l): return pace0(l)*PACE
def tempo(w,sr,r):   # speech speed-up without changing the voice
    import subprocess; o=subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-af",f"atempo={r:.3f}","-f","f32le","-"],input=w.astype(np.float32).tobytes(),stdout=subprocess.PIPE,check=True).stdout; return np.frombuffer(o,np.float32).copy()
def pace0(l):   # target words per minute
    n=l["note"]; s=l["id"][0]
    if l["spk"]=="POP": return 135
    if re.search("slow|whisper|hushed|quiet|very|barely|dread|devastat|exhaust|unhurried|gentle|tender|lands",n): return 140
    if re.search("quick|fast|brisk|rising|rushing|snowball|building|climbing|too",n): return 185
    return 155 if s in "efg" else 168
def instruct(l):
    n=tw(l["id"]).get("note",l["note"]); v=V[l["spk"] if l["spk"]!="CROWD" else "CROWD0"]
    return f"{v['desc']} He is acting in a film, real and human. Acting direction: {n}.".replace("He is","She is" if l["spk"] in("NORA","DOT","REP","AGENT","DOCTOR") else "He is")
def anchor(k):
    p=f"{W}/tts/anchor/{k}"; return torch.load(p+".pt",weights_only=True),open(p+".txt").read(),np.load(p+".npy")
_an={}
def an(k):
    if k not in _an: _an[k]=anchor(k)
    return _an[k]
def trim(w,sr,pad=.03):
    e=ss.sosfiltfilt(ss.butter(4,80,"hp",fs=sr,output="sos"),w); h=int(.005*sr); n=len(e)//h; r=np.sqrt((e[:n*h].reshape(n,h)**2).mean(1)+1e-12); r=np.convolve(r,np.ones(3)/3,"same")
    on=np.where(r>max(r.max()*10**(-38/20),1e-4))[0]
    if len(on)<4: return np.zeros(int(.2*sr),np.float32)+1e-5
    a=max(0,int(on[0]*h-pad*sr)); b=min(len(e),int((on[-1]+1)*h+pad*sr)); return e[a:b]
def gaps(w,sr,mx=.8):   # shorten over-long inner pauses
    h=int(.01*sr); n=len(w)//h; r=np.sqrt((w[:n*h].reshape(n,h)**2).mean(1)); q=r<r.max()*10**(-36/20); out=[]; i=0; last=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            if (j-i)*.01>mx:
                a=int((i*h+mx*sr/2)); b=int(j*h-mx*sr/2); f=int(.01*sr); x=w[a:a+f]*np.linspace(1,0,f)+w[b:b+f]*np.linspace(0,1,f); out+= [w[last:a],x]; last=b+f
            i=j
        else: i+=1
    return np.concatenate(out+[w[last:]])
def finish(l,w,sr):
    t=tw(l["id"]); n=l["note"]; w=gaps(trim(w,sr),sr,t.get("maxgap",.8 if big(l) else .55)); 
    if t.get("rate"): w=librosa.effects.time_stretch(w,rate=t["rate"])
    if PACE>1 and nw(l["text"])>=5:
        r=pace(l)/(nw(l["text"])/(len(w)/sr)*60)
        if r>1.02: w=tempo(w,sr,min(r,1.12))
    w=librosa.resample(w,orig_sr=sr,target_sr=48000,res_type="soxr_vhq"); sr=48000
    if t.get("reverb"): w=w  # effects belong to the mix
    g=-18+(2 if re.search("yell|shout|chant",n) else -2.5 if re.search("whisper|barely (voiced|breath)",n) else -1 if re.search("tiny,|hushed|very (quiet|gentle)",n) else 0)+t.get("gain",0)
    m=pyln.Meter(sr); x=w
    while len(x)<sr*1.2: x=np.concatenate([x,w])
    for _ in range(2):
        w=w*10**((g-m.integrated_loudness(x))/20); c=10**(-1.5/20)   # look-ahead limiter
        p=ss.resample_poly(np.abs(w),1,1); k=int(.004*sr); from scipy.ndimage import maximum_filter1d,uniform_filter1d
        gr=np.minimum(1,c/np.maximum(maximum_filter1d(p,2*k+1),1e-9)); w=w*uniform_filter1d(gr,k+1); x=w
        while len(x)<sr*1.2: x=np.concatenate([x,w])
    f=int(.006*sr); w[:f]*=np.linspace(0,1,f); w[-2*f:]*=np.linspace(1,0,2*f); return w.astype(np.float32),sr
def words(text,hw,dur):
    tk=text.split(); a=[qa.norm(x).replace(" ","") for x in tk]; b=[qa.norm(x[0]).replace(" ","") for x in hw]; T_=[None]*len(tk)
    for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for k in range(m.size): T_[m.a+k]=[hw[m.b+k][1],hw[m.b+k][2]]
    i=0
    while i<len(tk):
        if T_[i] is None:
            j=i
            while j<len(tk) and T_[j] is None: j+=1
            s=T_[i-1][1] if i else .02; e=T_[j][0] if j<len(tk) else max(dur-.03,s+.05); L=np.cumsum([0]+[len(x)+1 for x in tk[i:j]]); L=L/L[-1]
            for k in range(i,j): T_[k]=[s+(e-s)*L[k-i],s+(e-s)*L[k-i+1]]
            i=j
        else: i+=1
    return [[x,round(min(p[0],dur),3),round(min(p[1],dur),3)] for x,p in zip(tk,T_)]
def env(w,sr):
    x=ss.sosfiltfilt(ss.butter(3,[180,3800],"bp",fs=sr,output="sos"),w); n=int(np.ceil(len(w)/sr*24)); r=np.array([np.sqrt((x[int(i*sr/24):int((i+1)*sr/24)]**2).mean()+1e-12) for i in range(n)])
    r=np.clip(r/np.percentile(r,92),0,1)**.7; r[r<.12]=0; return [round(float(v),2) for v in r]
PR="Nora, Pop, Mr. Bell, kiddo, hon."
def asr_many(xs):   # several takes per whisper window (much faster); doubtful ones are re-checked alone
    H=[""]*len(xs); i=0
    while i<len(xs):
        buf=[]; at=[]; t=0
        while i<len(xs) and (not at or t+len(xs[i])/16000<27): at.append((i,t,t+len(xs[i])/16000)); buf+=[xs[i]/max(abs(xs[i]).max(),1e-6)*.6,np.zeros(11200,np.float32)]; t+=len(xs[i])/16000+.7; i+=1
        for x in qa.asr(np.concatenate(buf),PR)[1]:
            m=(x[1]+x[2])/2; j=min(at,key=lambda a:max(a[1]-m,m-a[2],0))[0]; H[j]+=" "+x[0]
    return H
def judge(l,x,w16,h,sr):
    say=tw(l["id"]).get("say",l["text"]); e=qa.wer(say,h)
    if e>.02: h2=qa.asr(w16,PR)[0]; e2=qa.wer(say,h2); h,e=(h2,e2) if e2<e else (h,e)
    d=len(x)/sr; k=nw(l["text"]); wp=k/d*60
    sim=float(an(l["spk"])[2]@qa.emb(w16)); a,b=qa.f0(w16); mos=qa.mos(np.tile(w16,int(np.ceil(9.1*16000/len(w16)))) if len(w16)<9.1*16000 else w16)[0]
    r=np.log(wp/pace(l)) if k>=5 else (max(0,.28+.13*k-d)*3+max(0,d-(1.1+.4*k))); 
    sc=-6*max(0,e-.02)+2.2*sim+.5*mos-1.2*abs(r)-(2 if abs(r)>.45 else 0)+.12*min(b,4)
    return dict(score=round(float(sc),2),wer=round(e,2),sim=round(sim,2),wpm=round(wp),f0=round(a),sd=round(b,1),mos=mos,dur=round(d,2),asr=h)
def save(l,w,sr):
    y,r=finish(l,w,sr); sf.write(f"{VO}/{l['id']}.wav",y,r,subtype="PCM_24"); d=len(y)/r; _,hw=qa.asr(librosa.resample(y,orig_sr=r,target_sr=16000),"Nora, Pop, Mr. Bell, kiddo, hon.")
    json.dump(dict(id=l["id"],spk=l["spk"],text=l["text"],note=l["note"],file=f"{VO}/{l['id']}.wav",dur=round(d,3),words=words(l["text"],hw,d),env=env(y,r)),open(f"{T}/{l['id']}.line.json","w"))
def lines():
    o=[json.load(open(p)) for l in S if os.path.exists(p:=f"{T}/{l['id']}.line.json") and os.path.exists(f"{VO}/{l['id']}.wav")]
    json.dump(o,open(VO+"/.lines.tmp","w")); os.replace(VO+"/.lines.tmp",VO+"/lines.json"); return len(o)
def choose(l):
    M=json.load(open(f"{T}/{l['id']}.json")); k=tw(l["id"]).get("pick") or max(M,key=lambda k:M[k]["score"]); w,sr=sf.read(f"{T}/{l['id']}_{k}.wav",dtype="float32"); save(l,w,sr); return k,M[k]
def chant(l,e):   # crowd = layered synthetic teens
    P=[]
    for v in range(4):
        P+= [dict(text=l["text"],instruct=V[f"CROWD{v}"]["desc"]+" Shouting a chant with a big crowd at a party, gleeful, loud, rhythmic.",max=60)]*6
    out=[]; 
    for c in e.generate(P,seed=77,max_frames=60):
        w,sr=e.decode(c); w=trim(w,sr,.0); h,_=qa.asr(librosa.resample(w,orig_sr=sr,target_sr=16000)); 
        if qa.wer(l["text"],h)<.05: out.append(w)
    D=np.median([len(w) for w in out]); out=sorted(out,key=lambda w:abs(np.log(len(w)/D)))[:12]; D=int(np.median([len(w) for w in out])); rng=np.random.default_rng(3); mix=np.zeros(D+sr//2); print("crowd voices",len(out),D/sr)
    # align the three shouts to a common beat
    grid=[0,D/3,2*D/3,D]
    for i in range(18):
        w=out[i%len(out)]; en=np.convolve(np.abs(w),np.ones(sr//12)/(sr//12),"same"); c=[0]
        for q in (1/3,2/3): a,b=int(len(w)*(q-.13)),int(len(w)*(q+.13)); c.append(a+int(en[a:b].argmin()))
        c.append(len(w)); y=np.zeros(D+sr//2)
        for j in range(3):
            s=w[c[j]:c[j+1]]; s=librosa.effects.time_stretch(s,rate=np.clip(len(s)/(D/3),.75,1.35)); s=librosa.effects.pitch_shift(s,sr=sr,n_steps=float(rng.uniform(-1.5,1.5)) if i>=len(out) else 0); f=int(.012*sr); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); a=int(grid[j]+rng.uniform(0,.045)*sr); s=s[:len(y)-a]; y[a:a+len(s)]+=s
        mix+=y/np.sqrt((y**2).mean())*rng.uniform(.6,1)
    mix=mix/abs(mix).max()*.9; ir=rng.normal(size=int(.35*sr))*np.exp(-np.arange(int(.35*sr))/(.07*sr)); wet=ss.fftconvolve(mix,ir)[:len(mix)]; mix=mix+.25*wet/np.sqrt((wet**2).mean())*np.sqrt((mix**2).mean()); mix=(mix/abs(mix).max()*.8).astype(np.float32)
    sf.write(f"{T}/{l['id']}_0.wav",mix,sr); save(l,mix,sr)
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--ids",nargs="*"); ap.add_argument("--redo",action="store_true"); ap.add_argument("--takes",type=int); ap.add_argument("--seed",type=int,default=1); ap.add_argument("--pick-only",action="store_true"); ap.add_argument("--batch",type=int,default=32); A=ap.parse_args()
    L=[l for l in S if not A.ids or l["id"] in A.ids]
    if A.pick_only:
        for l in L:
            if os.path.exists(f"{T}/{l['id']}.json"): print(l["id"],choose(l))
        print(lines()); return
    if not (A.redo or A.ids): L=[l for l in L if not os.path.exists(f"{T}/{l['id']}.line.json")]
    first_priority(); e=Engine(); t0=time.time()
    for l in [x for x in L if x["spk"]=="CROWD"]: chant(l,e)
    L=[l for l in L if l["spk"]!="CROWD"]; groups=[[l for l in L if l["id"][0] in g] for g in (("abcdefgh",) if A.takes else ("ab","cd","ef","gh"))]; J=[]
    for G in groups:
        j=[(l,k) for l in G for k in range((A.takes+(2 if nw(l["text"])<=3 else 0)) if A.takes else (4 if nw(l["text"])<=3 else 3 if big(l) else 2 if l["spk"]=="NARR" else 1))]; j.sort(key=lambda q:len(q[0]["text"])); J+= [j[i:i+A.batch] for i in range(0,len(j),A.batch)]
    for bi,B in enumerate(J):
        P=[]; 
        for l,k in B:
            c,rt,_=an(tw(l["id"]).get("anchor",l["spk"])); P.append(dict(text=tw(l["id"]).get("say",l["text"]),instruct=instruct(l),ref_text=rt+" ",ref_codes=c,max=int(12.5*(nw(l["text"])/1.35+2.2))))
        cs=e.generate(P,seed=A.seed*1000+bi,temp=float(os.environ.get("TTS_TEMP",".9")),max_frames=330); g=dict(e.stats); ids=[]
        t1=time.time(); DW=[e.decode(c,p["ref_codes"],nctx=12) for c,p in zip(cs,P)]; t2=time.time(); X=[trim(w,sr) for w,sr in DW]; X16=[librosa.resample(x,orig_sr=24000,target_sr=16000) for x in X]; HY=asr_many(X16); g["decode"]=t2-t1; g["asr"]=time.time()-t2
        for (l,k),(w,sr),x,x16,h in zip(B,DW,X,X16,HY):
            i=l["id"]; k=f"s{A.seed}t{k}"; sf.write(f"{T}/{i}_{k}.wav",w,sr); j=f"{T}/{i}.json"; M=json.load(open(j)) if os.path.exists(j) else {}
            try: M[k]=judge(l,x,x16,h,sr)
            except Exception as x: M[k]=dict(score=-9,wer=9,sim=0,wpm=0,f0=0,sd=0,mos=0,dur=0,asr=repr(x))
            json.dump(M,open(j,"w")); ids.append(i)
        for i in sorted(set(ids),key=ids.index): k,m=choose(BY[i]); print(i,k,{a:b for a,b in m.items() if a!="asr"},"" if m["wer"]<.03 else "ASR: "+m["asr"],flush=True)
        print(f"== batch {bi+1}/{len(J)}",{a:round(b,1) for a,b in g.items()},"ready",lines(),"elapsed",round(time.time()-t0),flush=True)
if __name__=="__main__": main()
