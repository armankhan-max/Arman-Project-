import sys;from engine import *;import show,shots2
E=Engine()
for q in sys.argv[2:]:
    n,t=q.split('=');t=float(t) if t[0].isdigit() else show.T(t);Image.fromarray(E.frame(show.at(t)).copy()).save(sys.argv[1]+'/'+n+'.png')
