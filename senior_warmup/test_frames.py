import sys, time, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import character as CHR
from timeline import *
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
pp = os.path.join(out, 'poses.npy')
if not os.path.exists(pp):
    t0 = time.time(); arr = CHR.simulate(); np.save(pp, arr); print('sim', time.time()-t0, arr.shape)
arr = np.load(pp)
import scene
R = scene.Renderer(arr)
ts = [float(x) for x in sys.argv[2:]]
for t in ts:
    t0 = time.time()
    s = R.frame(t)
    dt = time.time()-t0
    s.makeImageSnapshot().save(os.path.join(out, 'f_%07.2f.png' % t))
    print('t=%.2f %.3fs %s' % (t, dt, section_at(t)['kind']))
