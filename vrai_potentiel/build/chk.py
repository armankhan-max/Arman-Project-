import sys; sys.path.insert(0,'anim')
from zero import *
import json
I={e['name'] for e in json.load(open('sfx/INDEX.json'))}; load_shots(); miss={}; short=[]; pl_=set()
for d in ST.SHOTS:
    try: s=ST.Shot(d,d['f0']/ST.FPS,d['f1']/ST.FPS)
    except Exception as e: print('ERR',d['name'],repr(e)[:120]); continue
    for x in s.sfxs:
        if x[1] not in I: miss.setdefault(x[1],[]).append(d['name'])
    if s.dur<.75 or s.dur>8.5: short.append(f"{d['name']}:{s.dur:.1f}")
    if getattr(s,'pname',None): pl_.add(s.pname)
print(len(ST.SHOTS),'miss',miss,'\nodd lengths',short); open('build/used.txt','w').write('\n'.join(sorted(pl_))); print('end',timeline()['_end'])
