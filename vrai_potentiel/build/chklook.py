import sys; sys.path.insert(0,'anim')
from lueur import *
import stage as ST2
load_shots(); import os
class D(dict):
    pass
_o=open
bad=[]
for d in ST.SHOTS:
    try: s=Shot(d,d['f0']/24,d['f1']/24)
    except Exception as e:
        if 'File not found' in str(e): print(d['name'],end=' '); continue
        print('ERR',d['name'],repr(e)[:150]); continue
    n={a.name for a in s.actors}
    for a in s.actors:
        for t,v,_ in a.lookkeys:
            if isinstance(v,str) and v not in n and v not in('up','down','cam','back'): bad.append((d['name'],a.name,v))
print('\nbad',bad)
