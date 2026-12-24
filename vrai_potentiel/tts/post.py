"""vo/ (raw takes) -> vof/ : shorten long inner pauses, light tempo lift. python tts/post.py [tempo]"""
import json,os,sys,subprocess,numpy as np,soundfile as sf
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TEMPO=float(sys.argv[1]) if len(sys.argv)>1 else json.load(open(W+'/notes/tempo.json'))['tempo']; json.dump({'tempo':TEMPO},open(W+'/notes/tempo.json','w'))
TXT={l.split('|')[0]:l.strip('\n').split('|',3)[3].strip() for l in open(W+'/notes/script.txt') if '|' in l}
SOFT=('sad','tender','epic','cry','cold','whisper'); os.makedirs(W+'/vof',exist_ok=True); O=[]; IDS={l.split('|')[0] for l in open(W+'/notes/script.txt') if '|' in l}
old={d['id']:d for d in json.load(open(W+'/vof/lines.json'))} if os.path.exists(W+'/vof/lines.json') else {}
for l in json.load(open(W+'/vo/lines.json')):
    if TXT.get(l['id'])!=l['text']: continue
    src=f"{W}/vo/{l['id']}.wav"; dst=f"{W}/vof/{l['id']}.wav"; tp=(TEMPO if l['id'][0] in 'oabcdef' else 1.02) if l['spk']=='NARR' else 1+(TEMPO-1)*.4; tp=tp if l['id'] not in('g18','g19','g20','g08','k15') else (.8 if l['id'] in('g18','g19') else 1.); sig=[os.path.getmtime(src),tp,4]
    if old.get(l['id'],{}).get('sig')==sig and os.path.exists(dst): O.append(old[l['id']]); continue
    x,sr=sf.read(src,always_2d=True); G=.46 if l['note'] in SOFT else .36; n=len(x); h=int(.01*sr); m=np.abs(x).max(1); r=np.sqrt((x[:n//h*h].mean(1).reshape(-1,h)**2).mean(1)); q=r<max(r.max()*10**(-28/20),2e-4); cuts=[]; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if i>0 and j<len(q) and (j-i)*.01>G+.04: c=(j-i)*.01-G; mid=(i+j)*.005; cuts.append((mid-c/2,mid+c/2))
            i=j
        else: i+=1
    out=[]; last=0; f=int(.012*sr)
    for a,b in cuts: a,b=int(a*sr),int(b*sr); out.append(x[last:a-f]); w=np.linspace(0,1,f)[:,None]; out.append(x[a-f:a]*(1-w)+x[b-f:b]*w); last=b
    y=np.concatenate(out+[x[last:]]); sf.write(dst+'.t.wav',y,sr,subtype='FLOAT')
    nw_=len(l['text'].split()); rate=nw_/(len(y)/sr); tp=max(.86,min(tp,3.6/rate)) if nw_>=6 else tp
    if abs(tp-1)>.004: subprocess.run(['ffmpeg','-v','error','-y','-i',dst+'.t.wav','-af',f'rubberband=tempo={tp}:transients=smooth:formant=preserved:pitchq=quality:window=standard','-ar',str(sr),'-c:a','pcm_s24le',dst],check=True); os.remove(dst+'.t.wav')
    else: os.replace(dst+'.t.wav',dst)
    def mp(t): return max(0,(t-sum(min(max(t-a,0),b-a) for a,b in cuts)))/tp
    d=sf.info(dst).duration; e=np.array(l['env']); N=int(np.ceil(d*24)); inv=np.interp(np.arange(N)/24,[mp(i/24) for i in range(len(e))],np.arange(len(e)))
    O.append(dict(l,dur=round(d,3),words=[[w,round(mp(a),3),round(min(mp(b),d),3)] for w,a,b in l['words']],env=[float(e[min(len(e)-1,int(round(k)))]) for k in inv],file=dst,sig=sig))
json.dump(O,open(W+'/vof/lines.json.t','w')); os.replace(W+'/vof/lines.json.t',W+'/vof/lines.json'); print(len(O),'lines',round(sum(o['dur'] for o in O),1),'s')
