import re,json,sys,os,numpy as np,soundfile as sf
os.environ['OMP_NUM_THREADS']='1'
import onnxruntime as ort
from kokoro_onnx import Kokoro
S=os.environ['VIDEO_WORK']; k0,n=int(sys.argv[1]),int(sys.argv[2]); only=set(map(int,sys.argv[3:]))
so=ort.SessionOptions(); so.intra_op_num_threads=1
k=Kokoro.from_session(ort.InferenceSession(f"{S}/tts/kokoro-v1.0.onnx",so,providers=['CPUExecutionProvider']),f"{S}/tts/voices-v1.0.bin")
v=0.55*k.get_voice_style("am_michael")+0.45*k.get_voice_style("am_fenrir")
BASE=1.06
R=[("Belgica","Bell-jih-kah"),("Adrien de Gerlache","Adree-en duh Zher-lahsh"),("Danco","Dahn-koh"),("Roald Amundsen","Roh-ahl Ah-mund-sen"),("Amundsen","Ah-mund-sen"),("Mawson","Maw-son"),("Xavier Mertz","Zah-vee-ay Merts"),("Mertz","Merts"),
("Ninnis","Nin-iss"),("Belgrave","Bell-grave"),("Novolazarevskaya","No-vo-lah-zah-rev-sky-ah"),("Rogozov","Rah-goh-zoff"),("Leonid","Lay-oh-need"),("Erebus","Air-uh-bus"),("Flight 901","Flight nine oh one"),("McMurdo","Mick-Murdoe"),
("Vostok","Vah-stock"),("Karpenko","Kar-pen-ko"),("Alexey","Ah-lek-say"),("Thwaites","Th-waites"),("Antarctic ","Ant-ark-tick "),("Antarctica","Ant-ark-tick-uh"),("12:49","twelve forty-nine"),("1970s","nineteen-seventies"),("In the year 2000","In the year two thousand"),("2008","two thousand eight"),("2012","twenty twelve")]
def yr(m):
    y=int(m[0]); a,b=divmod(y,100)
    W=lambda n:str(n)
    if y==2014:return "twenty fourteen"
    return f"{a} {b}"
def norm(t):
    for a,b in R:t=t.replace(a,b)
    return re.sub(r"\b(19|20)\d\d\b",yr,t)
L=[];sec=None
for r in open(f'{S}/notes/script.txt'):
    r=r.strip()
    if not r: continue
    if r[:2]=='##': sec=r[2:].strip();continue
    m=re.match(r'\{([^}]*)\}\s*',r);o={}
    if m: o=dict((a,float(b)) for a,b in (x.split('=') for x in m[1].split())); r=r[m.end():]
    L.append(dict(sec=sec,text=r,s=o.get('s',1),p=o.get('p',0),wav=f'{S}/build/vo/l{len(L):03d}.wav'))
if __name__=='__main__':
    if k0==0: json.dump(L,open(f'{S}/build/raw_lines.json','w'),indent=1)
    for i,l in enumerate(L):
        if i%n!=k0 or (only and i not in only): continue
        a,sr=k.create(norm(l['text']),voice=v,speed=BASE*l['s'],lang='en-us')
        nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+1600]
        sf.write(l['wav'],a,sr)
    print('ok',k0,len(L))
