"""Voice processing + timeline. -> build/voice.wav tl.json env.npy"""
import os,re,json,sys,subprocess,numpy as np,soundfile as sf
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,W+'/src')
import shots
SR=48000; S=shots.load(); FAKE='--fake' in sys.argv
# speaker -> (pitch semitones, tempo)
PR={'N':(-1.6,1.13),'B':(2.2,1.10),'M':(1.0,1.10),'K1':(1.5,1.10),'K2':(1.0,1.10),'G':(0,1.04),'L':(0,1.02),'P':(0,1.08),'D':(0,1.12),'R':(-1,1.08),'W':(0,1.1),'X':(0,1.12)}
K=float(os.environ.get('TEMPO','1'))
EXTRA={'s001_0':.45,'s010_0':.25,'s011_0':.7,'s016_0':.25,'s020_0':.35,'s027_1':.35,'s028_0':.2,'s046_0':.3,'s047_0':.4,'s056a_0':.35,'s057_0':.2,'s061_0':.4,'s063_0':.5,'s064_0':.35,'s065_0':.6,'s067_0':.5,'s068_0':.7,'s069_0':.9,'s070_0':.7,'s072_0':.5,'s074_0':.9,'s076_1':.5,'s077_0':.7,'s079c_1':.4,'s085_1':.3,'s085c_1':.6,'s087_0':.4,'s091_0':.5,'s092_0':.25,'s094_0':.2,'s098_0':.4,'s100_0':.6,'s105_0':.35,'s106_0':.7,'s109_0':.7,'s114_0':.3,'s115_1':.5,'s116_0':.9,'s117_1':.4,'s121_0':.5,'s123_0':.5,'s125_0':.6,'s126_0':.35,'s127_0':.6,'s127_1':.4,'s129_0':.4,'s131_0':.4,'s135_0':.7,'s136_0':1.1,'s137_0':1.0,'s138_0':1.0,'s139_0':1.6,'s140_1':.8,'s141_0':.5,'s145_0':.5,'s146b_0':.7,'s149_0':.6,'s154_0':.5,'s155_0':1.1,'s156_0':.8,'s157_1':.7,'s158_0':1.9}
open_=0
def rms(x): 
    a=np.abs(x);v=x[a>.02*a.max()] if a.max()>0 else x; return float(np.sqrt((v**2).mean())+1e-9)
os.makedirs(W+'/vo/fx',exist_ok=True); wav={}
import librosa
F0C=W+'/f0.json';F0=json.load(open(F0C)) if os.path.exists(F0C) else {}
def f0(f):
    k=f'{f}{os.path.getmtime(f)}'
    if k not in F0:
        x,r=sf.read(f,dtype='float32');x=librosa.resample(x,orig_sr=r,target_sr=8000);p=librosa.yin(x,fmin=70,fmax=700,sr=8000,frame_length=512,hop_length=160);e=librosa.feature.rms(y=x,frame_length=512,hop_length=160)[0];n=min(len(p),len(e));F0[k]=float(np.median(p[:n][e[:n]>.3*e.max()]))
    return F0[k]
def shift(l,f):
    '''pull every line of a speaker toward one register so the voice stays the same person'''
    sp,em=l['spk'],l['emo'];h=f0(f);c=lambda x,a,b:max(a,min(b,x));o=lambda t:12*np.log2(t/h)
    if sp=='B': return c(.8*o({'':265,'~':240,'_':255,'!':h*1.1}[em]),-1,7.5)
    if sp=='N': return -1.6+c(.33*o({'':170,'~':150,'_':135,'!':230}[em]),-3,2.2)
    if sp=='M': return c(.6*o({'!':520}.get(em,420)),-3,4)+.5
    if sp in('K1','K2'): return c(.4*o({'!':560}.get(em,430)),-2,3)+1
    if sp=='G': return c(.5*o(135),-3,3)
    if sp=='P': return c(.6*o({'!':430}.get(em,300)),-5,0)
    return PR[sp][0]
for s in S:
    for j,l in enumerate(s['lines']):
        k=f"{s['id']}_{j}";f=f'{W}/vo/raw/{k}.wav'
        if not os.path.exists(f):
            assert FAKE,k; wav[k]=np.random.randn(int(SR*len(l['t'].split())/3.0)).astype(np.float32)*.05; continue
        tp=PR[l['spk']][1]*K; st=round(shift(l,f),2)
        if l['emo']=='_' : tp=min(tp,1.04*K)
        if l['emo']=='~': tp*=.98
        o=f'{W}/vo/fx/{k}.wav'; key=f'{st} {tp:.3f} {os.path.getmtime(f)}'
        if not(os.path.exists(o) and os.path.exists(o+'.k') and open(o+'.k').read()==key):
            subprocess.check_call(['ffmpeg','-y','-v','error','-i',f,'-af',f'rubberband=pitch={2**(st/12):.5f}:tempo={tp:.4f}:formant={'shifted' if l['spk']=='B' and st>2 else 'preserved'},aresample={SR},highpass=f=75','-ac','1',o]);open(o+'.k','w').write(key)
        x,_=sf.read(o,dtype='float32'); e=np.abs(x);nz=np.where(e>.012*max(.2,e.max()))[0];x=x[max(0,nz[0]-int(.02*SR)):nz[-1]+int(.09*SR)]
        g={'':-17.5,'!':-14.5,'~':-20.5,'_':-19.5}[l['emo']]; x=x*(10**(g/20)/rms(x)); x=np.tanh(x*1.05)/1.05
        n=int(.012*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n); wav[k]=x
json.dump(F0,open(F0C,'w'))
MOOD=[(14,'fun'),(22,'fun'),(29,'std'),(45,'fun'),(53,'sus'),(56,'fun'),(58,'std'),(68,'sus'),(77,'sad'),(83,'std'),(86,'std'),(88,'sus'),(107,'act'),(113,'fun'),(118,'std'),(120,'fun'),(130,'std'),(140,'sad'),(147,'std'),(156,'sad'),(158,'fun')]
MO={}
for k,v in {'act':'s005_2 s006 s007 s008 s009 s010 s014b s022 s038 s056b s058 s059 s060 s060_1 s085 s085a s104 s105 s128','sus':'s003 s005 s005_1 s015 s016 s016_1 s020 s044 s046 s046_1 s047 s048 s056a s061 s087 s092 s098 s099 s100 s109 s114','sad':'s012 s028 s039 s040 s041 s042 s043 s072 s076_1 s079c s085c s091 s114 s115 s115_1 s117 s117_1 s125 s126 s070 s077','std':'s001 s002 s024 s025 s026 s071 s151','fun':'s095b s095c s097 s110 s111 s112 s120 s153 s152'}.items():
    for i in v.split(): MO[i]=k
def mood(i):
    if i in MO: return MO[i]
    n=int(re.match(r's(\d+)',i)[1]); return next(m for a,m in MOOD if n<=a)
def fxs(i,p,m):
    p=p.lower();n=int(re.match(r's(\d+)',i)[1]);F=[]
    if 'rain ' in p+' ' and 'stopping' not in p and 'raincoat' not in p.replace('rain ','') or re.search(r'\brain\b',p) and 'stopping' not in p: F.append('rain')
    if 'lightning' in p: F.append('light')
    if re.search('flames|oven with',p): F.append('ember')
    if 'smoke' in p: F.append('smoke')
    if re.search('golden|magical|dream vision|dreamy|glowing',p) and 'rain' not in F: F.append('mote')
    elif re.search('night|moonlight|attic|dark',p) and 'rain' not in F: F.append('dustm')
    elif re.search('lawn',p) and 'rain' not in F: F.append('leaf')
    if re.search('pigeon|feathers',p): F.append('feather')
    if 'confetti' in p or i in('s145','s147'): F.append('conf')
    if 'flour' in p and 'everywhere' in p: F.append('flour')
    if m=='act' and i not in('s059','s091','s101_1','s103_1','s098','s099','s100') and re.search('sprint|run|burst|leap|throws|action|slam|scream|shout|jump|rises|extinguisher|excavator',p): F.append('speed')
    if i=='s093': F=['rain','wave']
    return F
HIT={'s004':0,'s007':.1,'s010':.9,'s018':None,'s022':0,'s047':0,'s056b':0,'s059':0,'s068':0,'s084':0,'s093':.1,'s101':0,'s106':.05,'s127':0,'s014b':.2}
IRIS={'s015','s030','s049','s059','s078','s086','s107','s146a','s150'}
FC=json.load(open(W+'/face.json')) if os.path.exists(W+'/face.json') else {}
t=.35;out=[];place=[];iris=[]
for q,s in enumerate(S):
    i=s['id'];m=mood(i)
    if i in IRIS: t+=.45;iris.append(t-.02)
    a=t if q else 0; t+=.05 if q else 0; lt=[];talk=[];spk=set()
    for j,l in enumerate(s['lines']):
        k=f'{i}_{j}';x=wav[k];d=len(x)/SR;place.append((t,k));lt.append((t,t+d))
        if l['spk']!='N': talk.append((t,t+d));spk.add(l['spk'])
        t+=d+{'':.13,'!':.10,'~':.18,'_':.24}[l['emo']]+EXTRA.get(k,0)
    cuts=[];_f=FC.get(i)
    if isinstance(_f,dict): tf=[_f.get(l['spk']) for l in s['lines'] if l['spk']!='N']
    else: tf=[_f]*len(talk)
    if _f==-1: talk=[];tf=[]
    cuts=[]
    # re-frame long shots at sentence breaks
    D=t-a
    if D>3.3 and m!='x':
        c=[u for u,_ in lt[1:]]
        for (u,v),l in zip(lt,s['lines']):
            x=wav[f"{i}_{s['lines'].index(l)}"];sen=re.split(r'(?<=[.!?])\s+',l['t'])
            if len(sen)>1:
                h=SR//100;en=np.sqrt(np.add.reduceat(x**2,np.arange(0,len(x),h))/h);en=np.convolve(en,np.ones(12)/12,'same');tot=len(l['t']);cc=0
                for z in sen[:-1]:
                    cc+=len(z)+1;g=int(cc/tot*len(en));lo,hi=max(5,g-35),min(len(en)-5,g+35)
                    if hi>lo: c.append(u+(lo+int(np.argmin(en[lo:hi])))/100+.04)
        c=sorted(c);last=a;mn=1.5 if m in('fun','act') else 2.0
        for u in c:
            if u-last>=mn and t-u>=1.3: cuts.append(u);last=u
        if not cuts and D>4.6: cuts=[a+D*.52]
    out.append({'id':i,'k':i,'a':a,'b':t,'cuts':cuts,'mood':m,'fx':fxs(i,s['p'],m),'talk':talk,'tf':tf,'mf':list(_f.values())[0] if isinstance(_f,dict) else None,'shout':any(l['emo']=='!' and l['spk']!='N' for l in s['lines']),'hits':[a+.05+HIT[i]] if HIT.get(i) is not None else [],'lt':lt})
TOTAL=t+.6; out[-1]['b']=TOTAL
for s in out:
    if isinstance(FC.get(s['id']),int) and FC[s['id']]>=0: s['face']=FC[s['id']]
    if s['id']!=s['k'] : pass
v=np.zeros(int(TOTAL*SR)+SR,np.float32)
for u,k in place: n=int(u*SR);v[n:n+len(wav[k])]+=wav[k]
sf.write(W+'/build/voice.wav',v[:int(TOTAL*SR)],SR)
N=int(TOTAL*30)+2;h=SR//30;e=np.array([np.sqrt((v[n*h:(n+1)*h]**2).mean()+1e-12) for n in range(N)]);e=np.clip(e/.22,0,1);np.save(W+'/env.npy',e.astype(np.float32))
json.dump({'shots':out,'total':TOTAL,'iris':iris,'black':[]},open(W+'/tl.json','w'))
nc=sum(1+len(s['cuts']) for s in out);print('total',round(TOTAL,1),f'{TOTAL/60:.2f} min shots',len(out),'cuts',nc,'avg',round(TOTAL/nc,2),'max',max((round(b-a,1),s['id']) for s in out for a,b in zip([s['a']]+s['cuts'],s['cuts']+[s['b']])))
