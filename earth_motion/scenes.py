"""Scene table + per-frame render (scene, captions, fades)."""
import skia

from engine import W, H, Fr, Cam, caption, clamp
from tl import S, E, NX, DUR, ORDER, CAP
import scenes_a as A

try:
    import scenes_b as B
except ImportError:
    B = None
try:
    import scenes_c as C
except ImportError:
    C = None

SCENES = [("h1", A.sc_hook), ("a1", A.sc_axes), ("s1", A.sc_spin)]
if B:
    SCENES += B.SCENES
if C:
    SCENES += C.SCENES
NO_CAPTION = {"r11"}
LEAD = 0.45


def _windows():
    out = []
    for k, (sid, fn) in enumerate(SCENES):
        a = 0.0 if k == 0 else S[sid] - LEAD
        b = DUR if k + 1 == len(SCENES) else S[SCENES[k + 1][0]] - LEAD
        out.append((a, b, fn))
    return out


WIN = _windows()


def render_frame(surface, t):
    c = surface.getCanvas()
    c.clear(skia.ColorBLACK)
    fr = Fr(c, t, Cam())
    fade = 1.0
    for k, (a, b, fn) in enumerate(WIN):
        if a <= t < b or (k == len(WIN) - 1 and t >= b):
            fn(fr, t)
            fi = 1.0 if k == 0 else clamp((t - a) / 0.32)
            fo = 1.0 if k == len(WIN) - 1 else clamp((b - t) / 0.32)
            fade = min(fi, fo)
            break
    # captions
    for i, lid in enumerate(ORDER):
        if lid in NO_CAPTION:
            continue
        st = S[lid]
        nx = S[ORDER[i + 1]] if i + 1 < len(ORDER) else DUR
        if st - 0.1 <= t <= nx:
            caption(fr, CAP[lid], t, st, E[lid], nx - 0.18)
    # end fade
    fade *= clamp((DUR - t) / 1.2)
    fade *= clamp(t / 0.4)
    return fr.finish(surface, fade_=fade)
