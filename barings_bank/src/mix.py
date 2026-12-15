import sys, os, subprocess, json
import numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d
WK='/tmp/claude-0/s/318970908325/scratchpad/work'
D=json.load(open(f'{WK}/build/shots.json')); L=json.load(open(f'{WK}/build/lines.json'))
SR=48000; TOTAL=D['total']; N=int(round(TOTAL*SR))
def decode(path, ss=0.0, dur=None, ch=2):
    cmd=['ffmpeg','-v','error','-ss',str(ss),'-i',path]
    if dur: cmd+=['-t',str(dur)]
    cmd+=['-f','f32le','-ac',str(ch),'-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).copy()
def rms(x): return float(np.sqrt(np.mean(np.square(x))+1e-12))
voice=np.zeros(N,np.float32)
for i,st in enumerate(D['starts']):
    a=decode(L[i]['wav'],ch=1)[:,0]; s0=int(round(st*SR)); s1=min(N,s0+len(a)); voice[s0:s1]+=a[:s1-s0]
v_rms=rms(voice[np.abs(voice)>1e-4])
hop=SR//100
fr=np.sqrt(np.add.reduceat(voice**2,np.arange(0,N,hop))/hop)
act=(fr>0.02*fr.max()).astype(np.float32); act=maximum_filter1d(act,size=90)
env=np.zeros_like(act); g=0.0
for k,a in enumerate(act):
    g=g+(a-g)*(0.12 if a>g else 0.015); env[k]=g
env=np.repeat(env,hop)[:N]
if len(env)<N: env=np.pad(env,(0,N-len(env)),mode='edge')
TR={'cold':'Lightless Dawn','ch1':'Heart of Nowhere','ch2':'Echoes of Time','ch3':'Long Note Two','ch4':'Hidden Agenda','ch5':'Despair and Triumph',
    'ch6':'Long Note Four','ch7':'Interloper','ch8':'Gathering Darkness','ch9':'Dark Times','ch10':'Unseen Horrors','ch11':'Ossuary 6 - Air','ch12':'Bittersweet'}
SEC=[(0.0,'cold')]+[(a-0.4,sec) for sec,a,b in D['chapters']]
music=np.zeros((N,2),np.float32); FO=1.5
for k,(st,sec) in enumerate(SEC):
    en=SEC[k+1][0] if k+1<len(SEC) else TOTAL
    s0=int(round(st*SR)); s1=min(N,int(round((en+FO)*SR)))
    seg=decode(f'{WK}/assets/music/{TR[sec]}.mp3',0,(s1-s0)/SR+1)
    nz=np.nonzero(np.abs(seg).max(axis=1)>0.02)[0]
    if len(nz): seg=seg[nz[0]:]
    while len(seg)<s1-s0: seg=np.concatenate([seg,seg])
    seg=seg[:s1-s0]; seg=seg/max(rms(seg),1e-6)
    gain=np.ones(len(seg),np.float32)
    fi=int((0.6 if k else 2.0)*SR); gain[:fi]=np.linspace(0,1,fi)
    fo=int((FO if k+1<len(SEC) else 4.0)*SR); gain[-fo:]*=np.linspace(1,0,fo)
    music[s0:s1]+=seg*gain[:,None]
db_talk,db_gap=-21.0,-11.0
mg=v_rms*10**((db_gap+(db_talk-db_gap)*env)/20)
mix=music*mg[:,None]+voice[:,None]
pk=np.abs(mix).max(); mix*=0.98/pk if pk>0.98 else 1
os.makedirs(f'{WK}/build/audio',exist_ok=True)
raw=f'{WK}/build/audio/mix_raw.wav'; sf.write(raw,mix,SR,subtype='FLOAT')
pre='highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2'
r=subprocess.run(['ffmpeg','-hide_banner','-i',raw,'-af',pre+',loudnorm=I=-14:TP=-1.0:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
js=json.loads(r[r.rfind('{'):r.rfind('}')+1])
ln=(f"loudnorm=I=-14:TP=-1.0:LRA=9:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af',pre+','+ln,'-ar','48000','-c:a','pcm_s16le',f'{WK}/build/audio/mix.wav'],check=True)
print('done',TOTAL)
