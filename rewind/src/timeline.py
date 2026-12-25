"""Trim voices, build the timeline. -> build/voc/<id>.wav (48k), build/timeline.json {lines:{id:[start,end]},total}, build/env.npz (25fps mouth envelopes)"""
import os,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
W=os.environ['VIDEO_WORK'];H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS=25
# silence AFTER a line (seconds); default .15, section end .5
GAP={'a01':.08,'a02':.05,'a03':.12,'a04':1.7,'a05':.35,'a06':.35,'a07':1.5,'a08':.95,'a09':.3,'a10':.12,'a11':.45,'a12':.2,'a13':.55,'a14':.9,'b01':.2,'b02':.1,'b05':.45,'b06':.25,'b09':.4,'b10':.25,'b12':.35,'b13':.6,
'c02':.2,'c03':.75,'c04':.35,'c05':.2,'c06':.35,'c07':.2,'d02':1.1,'d04':.35,'d06':.35,'d07':.3,'d08b':1.1,'d09':.35,'d10':.35,'d11':.3,'d12':.3,'d13':.25,'d15':.25,'d16':.5,'s01':.2,'s03':.2,'s04':.25,'s06':.35,'s07':.4,'s08':.6,
'e03':1.0,'e04':.25,'e06':.1,'e07':.3,'e08':.45,'e10':.35,'e11':.9,'e13':.35,'e15':1.0,'e17':.15,'e19':.9,'e22':.3,'e24':.3,'e25':.5,'f01':.45,'f02':.4,'f05':.35,'f07':.2,'f09':.3,'f10':.25,'f11':.5,'m04':.3,'m05':.45,'f12':.12,'f13':.2,'f14':.35,'f15':.5,'f16':.55,'f21':.4,'f22':.3,'f24':.15,'f26':.55,'f27':.6,
'p01':.2,'p02':.15,'p03':.85,'p04':.02,'p05':.8,'p06':.3,'p08':.3,'p09':.4,'p10':.35,'p12':.5,'q05':.3,'q05b':.4,'q07':.6,'k02':.2,'k03':.2,'k05':.25,'k07':.3,'k08':.8,'k09':.2,'k11':.3,'k12':.3,'k13':.35,'k15':.35,'k16':.5,'r01':.2,'r03':.25,'r05':.25,'r07':.3,'r08':.35,'r11':.25,'r13':.15,'r13b':.45,'r14':.6,
'g01':.25,'g02':.45,'g04':.2,'g04b':.35,'g05':.25,'g06':1.0,'g07':.35,'g08':.45,'g09':.3,'g10':.15,'g11':.4,'g12':.25,'g12b':.55,'g13':1.1,'g14':.25,'g15':.45,'g16':.4,'g17':.45,'g18':.4,'g19':.5,'g20':.9,'g21':.5,'g22':.9,'h01':.15,'h02':.15,'h03':.3,'h04':.25,'h05':.35,'h06':.4,'h07':.6,'h08':.3,'h10':.3,'h11':.25,'h13':.25,'h14':.3,
'i01':.3,'i02':.3,'i03':.35,'i04':.8,'i05':.3,'i06':.8,'i07':.35,'i08':.2,'i09':.15,'i09b':.25,'i10':.35,'i11':.2,'i12':.7,'v01':.6,'v02':.5,'v03':.5,'v04':.4,'v05':.35,'v06':.35,'v07':.5,'v08':.45,'v09':.45,'v10':.35,'v11':.9,'w01':.45,'w02':.25,'w03':.3,'w04':.3,'w05':.45,'w06':1.5,'w07':1.1,'w08':.7,'w09':.35,'w10':.4,'w11':.5,
'j01':.4,'j02':.35,'j03':.2,'j04':.4,'j05':.35,'j06':.3,'j07':.3,'j08':1.7,'j09':.8,'j10':.5,'j11':.25,'j12':.25,'j13':.8,'l01':.2,'l02':.3,'l03':.4,'l04':.45,'l05':.3,'l07':.35,'l08':.15,'l09':.05,'l10':1.2,'l11':.3,'l12':2.8}
PRE={'a01':.5}
TEMPO={'N':1.0,'YOU':1.0,'OLD':1.1,'BOSS':1.1,'MASTER':1.1,'FRANK':1.08,'VICTOR':1.05}   # others 1.05
def main():
    L=json.load(open(W+'/build/script.json'));os.makedirs(W+'/build/voc',exist_ok=True);t=0;T={};E={};miss=[];CH={};J=json.load(open(W+'/xi/chars.json'))
    for i,l in enumerate(L):
        p=f"{W}/build/vo/{l['id']}.wav"
        if os.path.exists(p):
            a,sr=sf.read(p,dtype='float32');a=a if a.ndim==1 else a.mean(1);n=int(sr*.02);e=np.sqrt(np.convolve(a*a,np.ones(n)/n,'same'));k=np.where(e>max(.012,.05*e.max()))[0]
            off=max(0,k[0]-int(.03*sr));a=a[off:k[-1]+int(.09*sr)];mp=[]
            tp=TEMPO.get(l['spk'],1.05)
            if tp!=1:import subprocess;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'atempo={tp}','-f','f32le','-'],input=a.tobytes(),capture_output=True).stdout,'f4').copy()
            # shorten internal pauses > .5 s
            e=np.sqrt(np.convolve(a*a,np.ones(n)/n,'same'));q=e<.02*e.max()+.004;out=[];j=0;m=len(a)
            while j<m:
                if q[j]:
                    z=j
                    while z<m and q[z]:z+=1
                    keep=min(z-j,int((.42 if l['emo'] in('cry','sad','whisper','cold','love','desperate') else .27)*sr));mp.append((j/sr,sum(map(len,out))/sr));out.append(a[j:j+keep//2]);out.append(a[z-(keep-keep//2):z]);j=z
                else:
                    z=j
                    while z<m and not q[z]:z+=1
                    mp.append((j/sr,sum(map(len,out))/sr));out.append(a[j:z]);j=z
            a=np.concatenate(out);f=int(.006*sr);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f)
            a=resample_poly(a,48000,sr).astype('f4');a*=10**(-20/20)/max(1e-4,np.sqrt(np.mean(a[np.abs(a)>.02*np.abs(a).max()]**2)));sf.write(f"{W}/build/voc/{l['id']}.wav",a,48000);d=len(a)/48000
            h=48000//FPS;v=np.array([np.sqrt(np.mean(a[z*h:(z+1)*h]**2)) for z in range(len(a)//h+1)]);v=np.nan_to_num(v);v=np.clip(v/(np.percentile(v,92)+1e-6),0,1)**.8;v[v<.13]=0;E[l['id']]=v
        else:
            miss.append(l['id']);d=.35+len(l['text'].split())/2.75;v=np.abs(np.sin(np.arange(int(d*FPS)+1)*.9))*.7;E[l['id']]=v
        t+=PRE.get(l['id'],0);T[l['id']]=[round(t,3),round(t+d,3)]
        if l['id'] in J and l['id'] not in miss and mp:
            def wp(x):
                x=max(0,x-off/sr);q=[p for p in mp if p[0]<=x][-1];nx=[p[1] for p in mp if p[0]>x];return round(min(q[1]+x-q[0],nx[0] if nx else d),3)
            CH[l['id']]=[wp(x) for x in J[l['id']]]
        g=GAP.get(l['id'],.15)
        if i+1<len(L) and L[i+1]['sec']!=l['sec']:g=max(g,.5)
        t+=d+g
    json.dump(dict(lines=T,total=t,missing=miss,chars=CH),open(W+'/build/timeline.json','w'));np.savez(W+'/build/env.npz',**E);print('total %.1f s = %d:%02d, missing voices: %d'%(t,t//60,t%60,len(miss)))
if __name__=='__main__':main()
