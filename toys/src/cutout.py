import sys, os, numpy as np
from rembg import remove, new_session
from PIL import Image
S = os.environ['VIDEO_WORK']
sess = new_session('bria-rmbg')
for arg in sys.argv[1:]:
    src, name = arg.split('=')
    im = Image.open(src).convert('RGB')
    out = remove(im, session=sess)
    a = np.array(out)[:, :, 3]
    ys, xs = np.where(a > 20)
    if len(xs) == 0: print('EMPTY', name); continue
    out = out.crop((max(0, xs.min() - 8), max(0, ys.min() - 8), min(out.width, xs.max() + 8), min(out.height, ys.max() + 8)))
    out.save(f'{S}/assets/cut/{name}')
    print(name, 'fg=%.2f' % ((a > 20).mean()), out.size, flush=True)
