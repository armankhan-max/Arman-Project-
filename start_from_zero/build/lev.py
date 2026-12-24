import sys; sys.path.insert(0,'anim')
from stage import *; import soundfile as sf
D=timeline(); X={k:sf.read(f'build/{k}_only.wav',dtype='float32')[0].mean(1) for k in('vo','fx','mu')}; r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-6)
import collections; P=collections.defaultdict(list); bad=[]
for k,l in D.items():
    if k=='_end' or not os.path.exists(f'vof/{k}.wav'): continue
    a,b=int(l['start']*48000),int(l['end']*48000); v,f,m=[r(X[z][a:b]) for z in('vo','fx','mu')]; P['vo'].append(v);P['fx'].append(f);P['mu'].append(m)
    if v-f<9 or v-m<12: bad.append((k,round(v),round(f),round(m)))
print({k:(np.percentile(v,[5,50,95]).round(1)) for k,v in P.items()}); print('masking risk',bad)
