import sys; sys.path.insert(0,'anim')
from lueur import *
import cProfile,pstats
load_shots(); S={d['name']:d for d in ST.SHOTS}
for n in sys.argv[1:]:
    d=dict(S[n]); d['f1']=min(d['f1'],d['f0']+16); d['t1']=d['f1']/24
    p=cProfile.Profile(); p.enable(); ST.render_shot(d,'build/t.mp4',1.); p.disable(); st=pstats.Stats(p); print(n,round(st.total_tt,1)); st.sort_stats('tottime').print_stats(11)
