"""YouTube thumbnail (1920x1080 render, saved 1280x720 JPG too)."""
import math, sys
import skia
import scenes  # noqa: F401  (registers styles/shots)
from stage import mk, stage, kc, W, H
from core import P, INK, glow, text, path_poly, circle
from rig import draw_actor

t = 3.0
mom = mk("mom_l", 640, 1010, 1.25, 1, "shock", "shock", talk=False)
lea = mk("lea_m", 1330, 1010, 1.2, -1, "hips", "smug", talk=False)
for a in (mom, lea):
    a.extra["front_face"] = True


def bg(c, tt):
    pass


def ui(c, tt):
    # swap arrows
    for k, (y, col, d) in enumerate(((330, "#25d0bd", 1), (470, "#e0405a", -1))):
        glow(c, 985, y, 160, col, 0.5)
        x0, x1 = (850, 1120) if d > 0 else (1120, 850)
        p = skia.Path(); p.moveTo(x0, y); p.quadTo(985, y - 70 * d, x1, y)
        c.drawPath(p, P(INK, 30)); c.drawPath(p, P(col, 18))
        tip = [(x1 + 40 * d, y), (x1 - 10 * d, y - 40), (x1 - 10 * d, y + 40)]
        c.drawPath(path_poly(tip), P(col)); c.drawPath(path_poly(tip), P(INK, 6))
    text(c, "KÖRPER", W / 2, 150, 150, "#ffffff", "Inter-Black", "center", 1, stroke=INK, sw=22)
    text(c, "GETAUSCHT?!", W / 2, 1040, 150, "#ffd23f", "Inter-Black", "center", 1, stroke=INK, sw=22)
    # labels
    for x, lb, col in ((330, "ICH", "#25b8a8"), (1620, "MAMA", "#d7263d")):
        c.save(); c.translate(x, 420); c.rotate(-8 if x < 900 else 8)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-130, -60, 260, 110), 20, 20), P(col))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-130, -60, 260, 110), 20, 20), P(INK, 8))
        text(c, lb, 0, 25, 80, "#ffffff", "Inter-Black", "center", 1, stroke=INK, sw=8)
        c.restore()


surf = skia.Surface(W, H)
c = surf.getCanvas()
stage(c, t, "lea_room", [mom, lea], kc((0, 980, 600, 1.0)), ui=ui, grade_kind="warm", grade_a=0.5, vig=0.7)
img = surf.makeImageSnapshot()
out = sys.argv[1]
img.save(out)
