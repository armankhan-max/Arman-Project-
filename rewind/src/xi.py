"""Narrator + hero voices: ElevenLabs v3 with emotion tags (key is read from $XI_KEY_FILE, never stored here). python xi.py N|YOU [max groups]"""
import os,sys,json,base64,subprocess,re,numpy as np,soundfile as sf
import tts
W=os.environ['VIDEO_WORK'];D=W+'/xi';os.makedirs(D,exist_ok=True);LIM=9850
VOICE={'N':'TX3LPaxmHKxFdv7VOQHJ','YOU':'bIHbv24MWmeRgasZH58o'}
TAG={'hook':'[urgent, intense]','tense':'[tense, quietly]','calm':'[storytelling]','dry':'[deadpan]','happy':'[excited]','curious':'[curious]','warm':'[warmly]','sad':'[sadly]','playful':'[playful]','shout':'[shouting, desperate]','panic':'[panicked, shouting]','shock':'[shocked]','nervous':'[nervous, stammering]','angry':'[angry]','whisper':'[whispers]','confident':'[confident]','joy':'[laughing, overjoyed]','love':'[softly, tenderly]','cry':'[crying, voice breaking]','worried':'[worried]','determined':'[firm, determined]'}
SAME={'g06':'d02','g13':'e03','e19':'d08b','i04':'d08b','i06':'d08b','h05':'a09'}
OV={'a02':'','a04':'[whispers]','a05':'[sobbing]','a12':'[amused, excited]','a14':'[excited]','d04':'[amused]','d09':'[laughing]','f02':'[amused, fast]','f16':'[deadpan, slow]','g18':'[sadly, slow]','g22':'[softly, moved]','h06':'[relieved, moved]','i05':'[excited, fast]','i07':'[excited, fast]','j10':'[moved, softly]','w07':'[whispers]','w11':'[softly, moved]','w04':'[tense, fast]','w03':'[tense, urgent]','i02':'[shouting]','r03':'[breathless, fast]','f14':'[breathless, fast]','w10':'[crying, relieved]','i04':'[whispers, breathless]'}
def groups(spk):
    G=[];sec=None;n=0
    for l in tts.script():
        if l['spk']!=spk or l['id'] in SAME:continue
        k=len(l['text'])
        if l['sec']!=sec and n>260 or n+k>620 or not G:G.append([]);n=0
        sec=l['sec'];G[-1].append(l);n+=k
    return G
def used():
    u=110
    for f in os.listdir(D):
        if f.endswith('.cost'):u+=int(open(D+'/'+f).read())
    return u
def fix(name,ch,b,e):
    """the API's timestamps drift now and then: pull them back onto the words whisper hears (median of 7 neighbours)"""
    f=f'{D}/{name}.w'
    if not os.path.exists(f):return b,e
    import unicodedata,difflib;n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode());w=json.load(open(f))
    tw=[(n(x.group()),x.start()) for x in re.finditer(r"\S+",re.sub(r'\[[^\]]*\]',lambda q:' '*len(q.group()),ch))];q=[]
    for i,j,l in difflib.SequenceMatcher(None,[x[0] for x in tw],[x[0] for x in w],autojunk=False).get_matching_blocks():q+=[(tw[i+k][1],w[j+k][1]-b[tw[i+k][1]]) for k in range(l) if len(tw[i+k][0])>1]
    if len(q)<8:return b,e
    p=[x[0] for x in q];d=np.array([x[1] for x in q])-.06;m=np.array([np.median(d[max(0,i-3):i+4]) for i in range(len(d))]);m=np.where(abs(m)<.22,0,m);o=np.interp(range(len(ch)),p,m)
    if abs(m).max()>0:print(name,'corrected by up to',round(float(m[abs(m).argmax()]),2),'s at',round(b[p[int(abs(m).argmax())]],1))
    B=np.maximum.accumulate(np.array(b)+o);return list(B),list(np.maximum(B+.02,np.array(e)+o))
def split(name,g):
    d=json.load(open(f'{D}/{name}.json'));open(f'{D}/{name}.mp3','wb').write(base64.b64decode(d['audio_base64']));subprocess.run(['ffmpeg','-y','-v','error','-i',f'{D}/{name}.mp3','-ac','1',f'{D}/{name}.wav'],check=True)
    a,sr=sf.read(f'{D}/{name}.wav',dtype='float32');A=d['alignment'];ch=''.join(A['characters']);b=A['character_start_times_seconds'];e=A['character_end_times_seconds'];pos=0;P=[];CT=[]
    b,e=fix(name,ch,b,e)
    for l in g:i=ch.index(l['text'],pos);pos=i+len(l['text']);P.append((b[i],e[pos-1]));CT.append(b[i:pos])
    env=np.sqrt(np.convolve(a*a,np.ones(int(.02*sr))/int(.02*sr),'same'));cut=[0]
    for (s,x),(s2,_) in zip(P,P[1:]):lo,hi=int(max(0,x-.12)*sr),int((s2+.10)*sr);hi=max(hi,lo+200);w=env[lo:hi]<max(1e-3,env[lo:hi].min()*1.6+1e-4);ii=np.where(w)[0];cut.append(lo+int(np.median(ii)))
    cut.append(len(a))
    f=D+'/chars.json';J=json.load(open(f)) if os.path.exists(f) else {}
    for l,x,y,q in zip(g,cut,cut[1:],CT):sf.write(f"{W}/build/vo/{l['id']}.wav",a[x:y],sr);J[l['id']]=[round(t-x/sr,3) for t in q]
    json.dump(J,open(f,'w'))
if __name__=='__main__':
    spk=sys.argv[1];mx=int(sys.argv[2]) if len(sys.argv)>2 else 99;G=groups(spk);print(len(G),'groups, used',used())
    for i,g in enumerate(G):
        name=f'{spk}_{g[0]["id"]}'
        if not os.path.exists(f'{D}/{name}.json'):
            if mx<=0:break
            mx-=1;n=sum(len(l['text']) for l in g)
            if used()+n>LIM:print('budget reached at',name);break
            t='\n\n'.join((OV.get(l['id'],TAG[l['emo']])+' '+l['text']).strip() for l in g);json.dump(dict(text=t,model_id='eleven_v3',language_code='fr',voice_settings=dict(stability=.5,similarity_boost=.8)),open(D+'/req.json','w'),ensure_ascii=False)
            subprocess.run(['curl','-s','-m','180','-D',D+'/h.txt','-o',D+'/r.json','-H','@'+os.environ['XI_KEY_FILE'],'-H','content-type: application/json','-d','@'+D+'/req.json',f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE[spk]}/with-timestamps?output_format=mp3_44100_128'],check=True);r=json.load(open(D+'/r.json'))
            if 'audio_base64' not in r:print(name,'FAILED',str(r)[:400]);break
            c=re.search(r'character-cost: (\d+)',open(D+'/h.txt').read());os.rename(D+'/r.json',f'{D}/{name}.json');open(f'{D}/{name}.cost','w').write(c[1] if c else str(n));print(name,n,'chars cost',c and c[1],'used',used(),flush=True)
        split(name,g)
    for k,v in SAME.items():
        p=f'{W}/build/vo/{v}.wav'
        if os.path.exists(p):subprocess.run(['cp',p,f'{W}/build/vo/{k}.wav'])
