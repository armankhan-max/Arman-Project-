import glob,sys,os,numpy as np,soundfile as sf,re
sys.path.insert(0,'./src')
from voices import V
from faster_whisper import WhisperModel
import scipy.signal as ss
S='./work/'
def f0(x,sr):
    x=ss.resample_poly(x,16000,sr) if sr!=16000 else x; o=[]
    for i in range(0,len(x)-1024,320):
        w=x[i:i+1024]*np.hanning(1024)
        if np.sqrt((w**2).mean())<.012: continue
        a=np.fft.irfft(np.abs(np.fft.rfft(w,4096))**2)[:512]; a/=a[0]+1e-9; lo,hi=16000//500,16000//65; k=lo+np.argmax(a[lo:hi])
        if a[k]>.45: o.append(16000/k)
    return (np.median(o),np.percentile(o,10),np.percentile(o,90)) if o else (0,0,0)
if __name__=='__main__':
    m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
    for f in sorted(glob.glob(S+'tts/ref/*.wav')):
        k=os.path.basename(f)[:-6]; x,sr=sf.read(f); seg,_=m.transcribe(ss.resample_poly(x,16000,sr).astype(np.float32),beam_size=1); t=' '.join(s.text.strip() for s in seg)
        print(os.path.basename(f),round(len(x)/sr,1),'f0 %.0f [%.0f-%.0f]'%f0(x,sr),'|',t,flush=True)
