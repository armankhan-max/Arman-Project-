import sys; sys.path.insert(0,'anim')
from lueur import *
load_shots(); D=timeline(); print(len(ST.SHOTS),'shots end',D['_end'])
for d in ST.SHOTS:
    if d['t1']-d['t0']<.8 or d['t1']-d['t0']>12: print('len',d['name'],round(d['t1']-d['t0'],2))
    try: s=Shot(d,d['f0']/24,d['f1']/24)
    except Exception as e:
        if 'File not found' not in str(e): print('ERR',d['name'],repr(e)[:160])
N=[d['name'] for d in ST.SHOTS]
if N!=sorted(N,key=lambda n:('OABCDEFGHIJKL'.index(n[0]),n)): print('ORDER',[ (a,b) for a,b in zip(N,sorted(N,key=lambda n:('OABCDEFGHIJKL'.index(n[0]),n))) if a!=b][:8])
