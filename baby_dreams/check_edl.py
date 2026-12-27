import sys;sys.path.insert(0,'/tmp/claude-0/s/479561631047/scratchpad/work')
from lines import load; import edl
Q=load(); print(len(Q),len(edl.E),sum(map(len,edl.E)))
for i in map(int,sys.argv[1:]):
    if i<len(edl.E): print(i,Q[i]['who'],Q[i]['text'][:44],'|',edl.E[i][0].view,[getattr(a,'who',None) or a.prop for a in edl.E[i][0].items])
