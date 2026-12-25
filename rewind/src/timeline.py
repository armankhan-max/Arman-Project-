"""Trim voices, build the timeline. -> build/voc/<id>.wav (48k), build/timeline.json {lines:{id:[start,end]},total}, build/env.npz (25fps mouth envelopes)"""
import os,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
W=os.environ['VIDEO_WORK'];H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS=25
# silence AFTER a line (seconds); default .26, section end 1.0
GAP={'a01':.45,'a02':.35,'a03':.05,'a04':2.6,'b01':.3,'b03':.15,'b05':.9,'b06':.35,'b07':1.4,'c04':.7,'c05':.6,'c09':1.3,'c12':.7,'c13':1.2,'d02':1.1,'d06':.5,'d08':1.0,'d09':1.0,'d11':.9,'d14':1.2,'s02':.7,'s04':.5,'s06':.7,'s08':1.3,
'e02':.35,'e03':1.2,'e05':.7,'e09':1.0,'e10':.5,'e11':.9,'e13':.5,'e14':.9,'e15':.4,'e16':1.3,'e19':.4,'e21':1.1,'e23':.6,'e25':.7,'e26':.4,'e28':1.0,'e30':.5,'e31':1.2,'f02':.6,'f05':.8,'f08':.4,'f10':.6,'f13':.6,'f14':.9,'f15':.9,'f16':1.2,'f22':.6,'f25':.8,'f26':1.3,
'm03':.5,'m04':.6,'p03':1.1,'p05':1.2,'p06':1.0,'p07':.7,'p08':.5,'p09':1.1,'p10':.9,'p11':.7,'p12':1.3,'k04':.5,'k06':.6,'k09':1.1,'k12':1.1,'k15':.6,'k16':.8,'k18':.5,'k19':.6,'k20':.9,'k21':1.3,'g02':.5,'g04':.6,'g05':.7,'g06':1.3,'g08':.7,'g09':1.0,'g10':1.1,'g11':.5,'g12':1.0,'g16':.5,'g17':.7,'g18':1.2,'g19':1.4,'g21':.8,'g22':1.0,'g23':.9,'g24':.8,'g25':1.5,
'h01':.7,'h02':.8,'h03':1.3,'h04':.6,'h05':.8,'h07':2.6,'h08':1.8,'i02':.6,'i06':.8,'i07':1.0,'i08':.9,'i09':1.6,'i10':.6,'i11':.8,'i12':1.6,'i17':.5,'i19':.4,'i22':.6,'i24':.5,'i27':.9,'i28':.8,'i29':1.0,'i31':.5,'i33':.9,'i35':1.0,'i37':1.2,'j01':1.0,'j02':.8,'j03':.6,'j04':.7,'j05':.9,'j06':.8,'j07':.6,'j08':.9,'j09':2.4,'j10':1.4,'j12':.2,'j13':2.0,'j14':.9,'j15':.9,'j16':.7,'j17':1.0,'j18':1.4,'l03':.7,'l05':.9,'l07':.1,'l08':.15,'l09':1.3,'l10':3.2}
PRE={'a01':.35}
def main():
    L=json.load(open(W+'/build/script.json'));os.makedirs(W+'/build/voc',exist_ok=True);t=0;T={};E={};miss=[]
    for i,l in enumerate(L):
        p=f"{W}/build/vo/{l['id']}.wav"
        if os.path.exists(p):
            a,sr=sf.read(p,dtype='float32');a=a if a.ndim==1 else a.mean(1);n=int(sr*.02);e=np.sqrt(np.convolve(a*a,np.ones(n)/n,'same'));k=np.where(e>max(.012,.05*e.max()))[0]
            a=a[max(0,k[0]-int(.03*sr)):k[-1]+int(.09*sr)]
            # shorten internal pauses > .5 s
            e=np.sqrt(np.convolve(a*a,np.ones(n)/n,'same'));q=e<.02*e.max()+.004;out=[];j=0;m=len(a)
            while j<m:
                if q[j]:
                    z=j
                    while z<m and q[z]:z+=1
                    keep=min(z-j,int(.42*sr));out.append(a[j:j+keep//2]);out.append(a[z-(keep-keep//2):z]);j=z
                else:
                    z=j
                    while z<m and not q[z]:z+=1
                    out.append(a[j:z]);j=z
            a=np.concatenate(out);f=int(.006*sr);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f)
            a=resample_poly(a,48000,sr).astype('f4');a*=10**(-20/20)/max(1e-4,np.sqrt(np.mean(a[np.abs(a)>.02*np.abs(a).max()]**2)));sf.write(f"{W}/build/voc/{l['id']}.wav",a,48000);d=len(a)/48000
            h=48000//FPS;v=np.array([np.sqrt(np.mean(a[z*h:(z+1)*h]**2)) for z in range(len(a)//h+1)]);v=np.nan_to_num(v);v=np.clip(v/(np.percentile(v,92)+1e-6),0,1)**.8;v[v<.13]=0;E[l['id']]=v
        else:
            miss.append(l['id']);d=.35+len(l['text'].split())/2.75;v=np.abs(np.sin(np.arange(int(d*FPS)+1)*.9))*.7;E[l['id']]=v
        t+=PRE.get(l['id'],0);T[l['id']]=[round(t,3),round(t+d,3)];g=GAP.get(l['id'],.29)*1.1
        if i+1<len(L) and L[i+1]['sec']!=l['sec']:g=max(g,1.0)
        t+=d+g
    json.dump(dict(lines=T,total=t,missing=miss),open(W+'/build/timeline.json','w'));np.savez(W+'/build/env.npz',**E);print('total %.1f s = %d:%02d, missing voices: %d'%(t,t//60,t%60,len(miss)))
if __name__=='__main__':main()
