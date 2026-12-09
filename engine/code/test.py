import sys, os, time
S = os.environ['SCR']; sys.path.insert(0, S + '/code')
from script import B
import render2, render3
import render as R
from PIL import Image
idx = [int(x) for x in sys.argv[1].split(',')]; fr = [float(x) for x in sys.argv[2].split(',')]
tiles = []; t0 = time.time(); n = 0
for i in idx:
    bt = dict(B[i]); bt['_vd'] = 5.0; bt['_i'] = i; d = bt.get('dur', 6.0)
    for f in fr:
        tt = d * f; im = R.render_frame(bt, tt, d, int(tt * 30) + 7); n += 1
        tiles.append(Image.fromarray(im).resize((640, 360)))
print('sec/frame', (time.time() - t0) / n)
cols = len(fr); rows = len(idx)
sh = Image.new('RGB', (640 * cols, 360 * rows))
for k, t in enumerate(tiles): sh.paste(t, ((k % cols) * 640, (k // cols) * 360))
sh.save(S + '/dl/test.jpg', quality=85)
