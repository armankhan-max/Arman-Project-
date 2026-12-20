import sys, os, glob
from rembg import remove, new_session
from PIL import Image
S = os.environ['VIDEO_WORK']; A = f'{S}/assets'
sess = new_session('u2net')
for arg in sys.argv[1:]:
    name, sub = arg.split('=', 1)
    out = f'{A}/cut/{name}.png'
    if os.path.exists(out): continue
    src = [f for f in sorted(glob.glob(f'{A}/commons/*')) if sub in os.path.basename(f) and not f.endswith('.json')]
    if not src: print('missing', name, sub); continue
    im = Image.open(src[0]).convert('RGB')
    im.thumbnail((1600, 1600))
    o = remove(im, session=sess)
    bb = o.getbbox(); o = o.crop(bb)
    o.save(out)
    open(f'{A}/cut/{name}.src', 'w').write(os.path.basename(src[0]))
    print(name, o.size, os.path.basename(src[0]), flush=True)
