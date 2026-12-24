import sys; sys.path.insert(0,"/tmp/claude-0/s/185612084532/scratchpad/w/tts")
from qa import *; from voices import V
os.nice(-10); open(f"/proc/{os.getpid()}/autogroup","w").write("-12"); torch.set_num_threads(3); H=Heads(); S=["Age","Gender","Recording_Quality","Authenticity","Monotone_vs._Expressive","Warm_vs._Cold","Amusement","Background_Noise"]
print("cand dur wer f0 f0sd mos",*S)
for c in sys.argv[1:]:
    P=sorted(glob.glob(f"{W}/tts/cand/{c}_*.wav")); E=[]
    for p in P:
        w=load16(p); t,_=asr(w); h=H(w); a,b=f0(w); E.append(emb(w)); print(os.path.basename(p)[:-4],round(len(w)/16000,1),round(wer(V[c]["ref"],t),2),round(a),round(b,1),mos(w),*[h[k] for k in S],flush=True)
    print("   mean sim",(np.array(E)@np.array(E).T).round(2)[0])
