import subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor
def f(m):
    b=subprocess.run(['ffmpeg','-v','error','-i',f'music/{m}.mp3','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(b,'f4'); n=len(x)//80000*80000; r=20*np.log10(np.sqrt((x[:n].reshape(-1,80000)**2).mean(1))+1e-6); return f"{m:32s}{len(x)/8000:5.0f}s "+' '.join(f'{v:.0f}' for v in r[:22])
with ThreadPoolExecutor(2) as e: print('\n'.join(e.map(f,open(sys.argv[1]).read().split('\n')[:-1])))
