import re,json,sys,os,numpy as np,soundfile as sf
os.environ['OMP_NUM_THREADS']='1'
import onnxruntime as ort
from kokoro_onnx import Kokoro
S=os.environ['VIDEO_WORK']; k0,n=int(sys.argv[1]),int(sys.argv[2]); only=set(map(int,sys.argv[3:]))
so=ort.SessionOptions(); so.intra_op_num_threads=1
k=Kokoro.from_session(ort.InferenceSession(f"{S}/tts/kokoro-v1.0.onnx",so,providers=['CPUExecutionProvider']),f"{S}/tts/voices-v1.0.bin")
v=0.55*k.get_voice_style("am_michael")+0.45*k.get_voice_style("am_fenrir")
BASE=1.06
R=[("Nazino","Nah-zeeno"),("Oymyakon","Oy-mya-kone"),("Vasily Velichko","Vah-seely Vel-ich-ko"),("Vanavara","Vah-nah-vara"),("Khamar-Daban","Hamar Dah-bahn"),
("Lyudmila Korovina","Lood-meela Kor-o-veena"),("Lyudmila","Lood-meela"),("Utochenko","Oo-toe-chenko"),("Kolyma","Koh-lee-mah"),("Mezhdurechensk","Mezh-doo-retchensk"),
("Kudrinsky","Koo-drin-skee"),("Batagaika","Bah-tah-guy-kah"),("Yamal","Yah-mahl"),("Karp Lykov","Karp Lee-kov"),("Agafia","Ah-gah-fya"),("Akulina","Ah-koo-leena"),
("Evenki","Eh-venk-ee"),("Ogdy","Og-dee"),("R504","R five oh four"),("Yakutsk","Yah-kootsk"),("Magadan","Mah-gah-dahn"),("Semenov","Sem-yo-nov"),("Flight 593","Flight five ninety-three"),
("1960s","nineteen-sixties"),("1930s","nineteen-thirties"),("12:58","twelve fifty-eight"),("1908","nineteen oh eight"),("Baikal","By-kahl"),("Kulik","Koo-leek")]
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
