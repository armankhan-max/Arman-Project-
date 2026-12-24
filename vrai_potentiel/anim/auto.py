"""renders every shot whose plates and lines are final; loops until all are done. auto.py [jobs]"""
import sys,os,re,json,time,pickle,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import stage,build as B; from stage import *
from concurrent.futures import ProcessPoolExecutor,as_completed
def ready():
    ds=stage.load_shots(); D=timeline(); V={d['id'] for d in json.load(open(f'{W}/vof/lines.json'))}; ids=[k for k in D if k!='_end']; out=[]
    from lueur import Shot as S_
    for i,d in enumerate(ds):
        L=[j for j,k in enumerate(ids) if D[k]['start']<d['t1']+.6 and D[k]['end']>d['t0']-.6] or [min(range(len(ids)),key=lambda j:abs(D[ids[j]]['start']-d['t0']))]
        need=set(ids[max(0,min(L)-1):max(L)+2])
        if need-V: continue
        k=B.key(d,1.); q=f"{B.SEG}/1.0_{d['name']}"
        if os.path.exists(q+'.mp4') and os.path.exists(q+'.key') and open(q+'.key').read()==k: continue
        try: S_(d,d['f0']/24,d['f1']/24)
        except Exception as e:
            if 'File not found' not in str(e): print('ERR',d['name'],repr(e)[:150],flush=True)
            continue
        out.append((i,k,q+'.key',d['f1']-d['f0'],d['name']))
    return out,len(ds)
if __name__=='__main__':
    J=int(sys.argv[1]); os.makedirs(B.SEG,exist_ok=True)
    import auto as A_
    while True:
        subprocess.run([sys.executable,f'{W}/tts/post.py','1.08'],stdout=subprocess.DEVNULL)
        r,n=A_.ready(); print(time.strftime('%H:%M:%S'),len(r),'ready of',n,sum(x[3] for x in r),'frames',flush=True); t=time.time()
        if not r:
            if os.path.exists(f'{W}/build/vo.done') and os.path.exists(f'{W}/build/plates.done'): break
            time.sleep(20); continue
        r=sorted(r[:90],key=lambda x:-x[3]) # short rounds so that new lines and plates are picked up
        with ProcessPoolExecutor(J) as ex:
            F={ex.submit(B.job,(i,1.)):(k,kp,nm) for i,k,kp,_,nm in r}
            for f in as_completed(F):
                k,kp,nm=F[f]
                try: x=f.result(); open(kp,'w').write(k)
                except Exception as e: print('FAILED',nm,repr(e)[:200],flush=True); time.sleep(1)
        print('  round',sum(x[3] for x in r),'f',round(time.time()-t),'s',flush=True)
