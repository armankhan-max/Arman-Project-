import sys, os
from shots import *
FT = next((skia.Typeface.MakeFromFile(p) for p in ('fnt/lb.ttf','fnt/lg.ttf') if os.path.exists(p) and os.path.getsize(p) > 9000), None) or skia.Typeface('Inter', skia.FontStyle.Bold())
def word(c, s, x, y, size, col='#ffffff', edge='#15102e', rot=0, glow_=None, center=True, w=.2):
    f = skia.Font(FT, size); f.setSkewX(-.12); tw = f.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot); X = -tw / 2 if center else 0; b = skia.TextBlob.MakeFromString(s, f)
    def st(cc, ww, blur=0):
        p = skia.Paint(AntiAlias=True, Color=C(cc), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=ww, StrokeJoin=skia.Paint.kRound_Join)
        if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
        return p
    if glow_: c.drawTextBlob(b, X, 0, st(glow_, size * .34, size * .13))
    c.drawTextBlob(b, X + size * .03, size * .06, st(edge, size * w)); c.drawTextBlob(b, X, 0, st(edge, size * w))
    m = f.getMetrics(); c.drawTextBlob(b, X, 0, skia.Paint(AntiAlias=True, Shader=lin(0, m.fAscent * .8, 0, 0, col if isinstance(col, list) else [col, col]))); c.restore()
def bg(c, n, blur, z=1.05, dx=0, dy=0, sat=1.35, br=1.08):
    im = bgimg(n, blur); k = 1920 * 1.1 * z / im.width(); c.save(); c.translate(960 + dx, 540 + dy); c.scale(k, k); a = (1 - sat); r, g, b = .213 * a, .715 * a, .072 * a
    m = [(r + sat) * br, g * br, b * br, 0, 0, r * br, (g + sat) * br, b * br, 0, 0, r * br, g * br, (b + sat) * br, 0, 0, 0, 0, 0, 1, 0]
    c.drawImage(im, -im.width() / 2, -im.height() / 2, skia.SamplingOptions(skia.CubicResampler.Mitchell()), skia.Paint(ColorFilter=skia.ColorFilters.Matrix(m))); c.restore()
class rim:
    """bright halo round a foreground figure"""
    def __init__(s, c, col='#ffffff', r=16): s.c, s.col, s.r = c, col, r
    def __enter__(s): s.c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 0, s.r, s.r, C(s.col))))
    def __exit__(s, *_): s.c.restore()
def fig(c, who, x, hy, s, pose, emo, f=0, rot=0, **k):
    c.save(); c.translate(x, hy); c.rotate(rot); 
    if k.pop('flip', 0): c.scale(-1, 1)
    char(c, who, 0, headh(who) * s, s, pose, emo, 1.3, f, shadow=False, **k); c.restore()
def arrow(c, pts, col):
    p = path(('M', *pts[0]), ('Q', *pts[1], *pts[2])); a = math.atan2(pts[2][1] - pts[1][1], pts[2][0] - pts[1][0]); x, y = pts[2]; h = path(*[('M' if i == 0 else 'L', x + 44 * math.cos(a + q), y + 44 * math.sin(a + q)) for i, q in enumerate((0, 2.4, -2.4))], close=True)
    for cc, w in (('#15102e', 40), ('#ffffff', 26), (col, 14)): c.drawPath(p, P(cc, w)); c.drawPath(h, P(cc, w)); c.drawPath(h, P(cc))
def marks(c, x, y, a0, col='#ffe23a', k=1):
    for d in (-24, 0, 24):
        a = math.radians(a0 + d); q = (x + math.cos(a) * 60 * k, y + math.sin(a) * 60 * k, x + math.cos(a) * 125 * k, y + math.sin(a) * 125 * k); c.drawLine(*q, P(INK, 30 * k)); c.drawLine(*q, P(col, 15 * k))
def A(c):  # burning hand, no pain
    bg(c, 'kitchen_w', 5, 1.15); glow(c, 1130, 560, 800, '#ff9a2a', .75)
    with rim(c, '#fff0c0', 10): fig(c, 'helene', 1570, 610, 1.9, 'up', 'shock', -.4, look=(-.8, .1))
    marks(c, 1570, 395, -90, k=.8)
    with rim(c, '#ffffff', 16): fig(c, 'gabkid', 500, 590, 3.5, 'give', 'smug', .35, look=(.9, .1), hold=(lambda cc, t: (flame(cc, 0, -14, 1.15, .3), flame(cc, -30, 0, .7, .9), flame(cc, 32, 0, .7, .6)), 'front'))
    word(c, 'ZÉRO DOULEUR', 1130, 205, 200, ['#fff36a', '#ffc400'], rot=-4, glow_='#ff3a1a')
def B(c):  # split: ordinary / one in a billion
    bg(c, 'hospital_w', 6, 1.2, sat=1.1)
    fig(c, 'x7', 390, 620, 2.45, 'belly', 'pain', .3)
    c.save(); d = poly([(900, -20), (1960, -20), (1960, 1100), (700, 1100)]); c.clipPath(d, skia.ClipOp.kIntersect, True); full(c, rad(1400, 560, 1050, ['#ffe25a', '#ff9a1a', '#a02a7a'], [0, .45, 1])); rays(c, 0, 1400, 560, '#fff6c0', 18, 1500, .6); dna(c, 1420, 640, 1500, 230, 1.0, ang=-24, r=26, n=26, turns=1.5)
    with rim(c, '#ffffff', 22): fig(c, 'gabriel', 1370, 640, 2.85, 'hips', 'smug', -.15)
    c.restore(); c.drawLine(900, -20, 700, 1100, P(INK, 36)); c.drawLine(900, -20, 700, 1100, P('#ffffff', 20))
    word(c, 'NORMAL', 400, 190, 165, '#ffffff', rot=-3, glow_='#2a6aff'); word(c, '1 SUR 1 MILLIARD', 1410, 195, 128, ['#fff36a', '#ffd000'], rot=-3, glow_='#ff2a2a')
def D(c):  # fell from the tree, broke the bench
    bg(c, 'garden_broken_w' if os.path.exists('bgf/garden_broken_w.jpg') else 'garden_broken_b', 2, 1.12)
    for i in range(11): a = math.pi + i * .314; c.drawCircle(860 + math.cos(a) * 560, 1010 + math.sin(a) * 170, 120, P('#f4e4c4', a=.9))
    R = random.Random(4)
    for i in range(16):
        a = -math.pi * R.uniform(.03, .97); r = R.uniform(430, 760); x, y = 860 + math.cos(a) * r, 860 + math.sin(a) * r * .8
        with at(c, x, y, 1, R.uniform(0, 180)): shape(c, rr(-62, -17, 124, 34, 5), '#c8743a', 9, sh=rr(-62, 3, 124, 14, 4))
    with rim(c, '#fff0c0', 10): fig(c, 'helene', 1570, 640, 1.8, 'up', 'shock', -.4, look=(-.8, .1))
    marks(c, 1570, 435, -90, k=.8)
    with rim(c, '#ffffff', 16): fig(c, 'gabkid', 740, 640, 3.0, 'shrug', 'smug', .25)
    word(c, 'OS INCASSABLES', 960, 205, 215, ['#ffffff', '#bfeaff'], rot=-3, glow_='#1a6aff')
for n, f in (('A', A), ('B', B), ('C', D)):
    s = skia.Surface(1280, 720); c = s.getCanvas(); c.scale(2 / 3, 2 / 3); f(c); s.makeImageSnapshot().save(f'thumb_{n}.png', skia.kPNG)
