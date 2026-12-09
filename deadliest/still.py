import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
from engine import render_frame, SCENES
from gfx import W, H
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for arg in sys.argv[2:]:
    if ":" in arg:
        sid, off = arg.split(":")
        sc = next(s for s in SCENES if s.id == sid)
        T = sc.start + float(off)
    else:
        T = float(arg)
    s = skia.Surface(W, H)
    render_frame(s.getCanvas(), T, s)
    s.makeImageSnapshot().save(os.path.join(out, f"{arg.replace(':','_')}.png"), skia.kPNG)
