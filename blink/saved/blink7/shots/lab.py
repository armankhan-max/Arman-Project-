import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../anim']
from _pp import *; import stage
def show(fns,out,cols=4,t=.5,w=560):
    it=[]
    for i,f in enumerate(fns):
        d=dict(name=f'x{i}',fn=f); s=Shot(d,30.,33.)
        for j in range(4,0,-1): s.frame(sk.Surface(8,8).getCanvas(),t-j/24)
        su=sk.Surface(1920,1080); s.frame(su.getCanvas(),t); it.append((su.makeImageSnapshot(),str(i)))
    sheet(it,out,cols,w)
