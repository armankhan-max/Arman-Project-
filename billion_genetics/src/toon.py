"""Cel-shaded cartoon characters: thick violet outline, big round heads, shiny eyes, mitten-glove hands."""
import math, random
import skia
W, H = 1920, 1080
INK = '#2a1f45'
def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def lerp(a, b, t): return a + (b - a) * t
def smooth(t): t = clamp(t); return t * t * (3 - 2 * t)
def back(t): t = clamp(t); return 1 + 2.70158 * (t - 1) ** 3 + 1.70158 * (t - 1) ** 2
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def C(h, a=1.): r, g, b = rgb(h); return skia.ColorSetARGB(int(clamp(a) * 255), r, g, b)
def mix(a, b, t): return '#%02x%02x%02x' % tuple(int(lerp(x, y, clamp(t))) for x, y in zip(rgb(a), rgb(b)))
def P(col, sw=None, a=1., cap=True):
    p = skia.Paint(AntiAlias=True, Color=C(col, a))
    if sw is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(sw)
        p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def path(*cmds, close=False):
    p = skia.Path()
    for c in cmds:
        k = c[0]
        if k == 'M': p.moveTo(*c[1:])
        elif k == 'L': p.lineTo(*c[1:])
        elif k == 'Q': p.quadTo(*c[1:])
        elif k == 'C': p.cubicTo(*c[1:])
    if close: p.close()
    return p
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    return p
def rr(x, y, w, h, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p
def ell(cx, cy, rx, ry=None):
    p = skia.Path(); ry = rx if ry is None else ry; p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry)); return p
def shape(c, p, col, ow=9, shade=None, sh=None, ink=INK, hi=None):
    """outline + fill + cel shadow (sh = a path drawn inside, shade = colour)"""
    if ow: c.drawPath(p, P(ink, ow * 2))
    c.drawPath(p, P(col))
    if sh is not None or hi is not None:
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
        if sh is not None: c.drawPath(sh, P(shade or mix(col, '#4a2a7a', .3)))
        if hi is not None: c.drawPath(hi, P(mix(col, '#ffffff', .35)))
        c.restore()
def shd(col, t=.3): return mix(col, '#4a2a7a', t)

SK = dict(pale='#fdebd0', tan='#e8b98c', olive='#d9a273', brown='#9a5f3c', dark='#7a4a32')
CH = dict(
 gabriel=dict(skin='pale', hair='#7a4326', style='messy', top='#c8382e', sleeve='#f6ead2', inner='#fff6e4', kind='jacket', pants='#3f5f9a', shoe='#fff4e4', size=1.),
 gab44=dict(skin='pale', hair='#6b3d28', style='messy', top='#c8382e', sleeve='#f6ead2', inner='#fff6e4', kind='jacket', pants='#3f5f9a', shoe='#fff4e4', size=1., grey=True, stubble=True),
 gabpj=dict(skin='pale', hair='#7a4326', style='messy', top='#5f8fc0', sleeve='#5f8fc0', inner='#dcecff', kind='pyjama', pants='#5f8fc0', shoe='#f6ead2', size=1.),
 gab44pj=dict(skin='pale', hair='#6b3d28', style='messy', top='#5f8fc0', sleeve='#5f8fc0', inner='#dcecff', kind='pyjama', pants='#5f8fc0', shoe='#f6ead2', size=1., grey=True, stubble=True),
 gabgown=dict(skin='pale', hair='#6b3d28', style='messy', top='#bfe0ea', sleeve='#bfe0ea', inner='#e6f6fa', kind='gown', pants='#bfe0ea', shoe='#f6ead2', size=1., grey=True, stubble=True),
 gabkid=dict(skin='pale', hair='#8a4c2a', style='messy', top='#e0483a', sleeve='#e0483a', inner='#fff2dc', kind='stripes', pants='#3f6f9a', shoe='#fff4e4', size=.66, cheeks=1),
 gabswim=dict(skin='pale', hair='#8a4c2a', style='messy', top='#fdebd0', sleeve='#fdebd0', inner='#fdebd0', kind='bare', pants='#e0483a', shoe='#fdebd0', size=.66, cheeks=1),
 gabteen=dict(skin='pale', hair='#7e462a', style='messy', top='#e0483a', sleeve='#e0483a', inner='#ffd84d', kind='jersey', pants='#2a2f48', shoe='#fff4e4', size=.9),
 marcel=dict(skin='pale', hair='#f4f0ea', style='tufts', top='#4f7f52', sleeve='#4f7f52', inner='#f4ead4', kind='cardigan', pants='#7a6248', shoe='#6b4430', size=.97, glasses='round', stache='#f4f0ea', beret='#2f3f6a', old=True),
 marcelold=dict(skin='pale', hair='#ffffff', style='tufts', top='#7f8fa8', sleeve='#7f8fa8', inner='#f4ead4', kind='cardigan', pants='#6a6258', shoe='#6b4430', size=.93, glasses='round', stache='#ffffff', old=True, older=True),
 helene=dict(skin='pale', hair='#b8502a', style='bob', top='#f2b63c', sleeve='#f2b63c', inner='#fff2dc', kind='dress', pants='#f2b63c', shoe='#a8452e', size=.97, lashes=1),
 diallo=dict(skin='brown', hair='#2a1c2e', style='bun', top='#ffffff', sleeve='#ffffff', inner='#3fa39a', kind='coat', pants='#2f7f86', shoe='#fff4e4', size=.98, lashes=1, glasses='gold'),
 camille=dict(skin='tan', hair='#2f2140', style='long', top='#4a78c8', sleeve='#4a78c8', inner='#f6ead2', kind='sweater', pants='#5a4a7a', shoe='#fff4e4', size=.96, lashes=1),
 lina=dict(skin='olive', hair='#3a2030', style='puffs', top='#f6c84a', sleeve='#f6c84a', inner='#fff2c8', kind='gown', pants='#f6c84a', shoe='#fff4e4', size=.6, lashes=1, cheeks=1, star=1),
 linaA=dict(skin='olive', hair='#3a2030', style='curly', top='#8a5ac8', sleeve='#8a5ac8', inner='#f6e4ff', kind='jacket', pants='#3a3f5a', shoe='#fff4e4', size=.96, lashes=1, star=1),
 mere=dict(skin='olive', hair='#3a2030', style='long', top='#c8508a', sleeve='#c8508a', inner='#ffe4ee', kind='sweater', pants='#4a4a6a', shoe='#fff4e4', size=.95, lashes=1),
 officiel=dict(skin='pale', hair='#3a3440', style='slick', top='#5a6278', sleeve='#5a6278', inner='#ffffff', kind='suit', pants='#444a5e', shoe='#22222e', size=1.02, stache='#3a3440'),
 radio=dict(skin='tan', hair='#4a3a30', style='short', top='#ffffff', sleeve='#ffffff', inner='#7ab0d8', kind='coat', pants='#4a6a8a', shoe='#fff4e4', size=1., glasses='square'),
 nurse=dict(skin='tan', hair='#e8b04a', style='bun', top='#7fc8d8', sleeve='#7fc8d8', inner='#e8fafc', kind='scrubs', pants='#7fc8d8', shoe='#ffffff', size=.96, lashes=1),
 jo=dict(skin='pale', hair='#d8cfc4', style='bob', top='#7a5aa8', sleeve='#7a5aa8', inner='#f4e8ff', kind='sweater', pants='#5a5f74', shoe='#a8603a', size=.95, lashes=1, old=True),
 skieur=dict(skin='pale', hair='#c89a4a', style='beanie', top='#3a6ac8', sleeve='#ffffff', inner='#ffffff', kind='jersey', pants='#2a3f7a', shoe='#e8434f', size=1.),
 rival=dict(skin='tan', hair='#4a3a30', style='short', top='#4f9a5c', sleeve='#4f9a5c', inner='#ffffff', kind='jersey', pants='#2a2f48', shoe='#fff4e4', size=.9),
 rival2=dict(skin='dark', hair='#2a1c22', style='curlyshort', top='#4a78c8', sleeve='#4a78c8', inner='#ffd84d', kind='jersey', pants='#2a2f48', shoe='#fff4e4', size=.92),
 colombe=dict(skin='olive', hair='#e8e0dc', style='bun', top='#c8405a', sleeve='#c8405a', inner='#ffd84d', kind='shawl', pants='#4a5a9a', shoe='#8a4a30', size=.92, lashes=1, old=True),
 mereS=dict(skin='tan', hair='#8a5a3a', style='long', top='#4f9a8a', sleeve='#4f9a8a', inner='#e8fff8', kind='sweater', pants='#5a5f74', shoe='#ffffff', size=.96, lashes=1),
 filleS=dict(skin='tan', hair='#9a663f', style='ponytail', top='#f28a5a', sleeve='#f28a5a', inner='#fff0e4', kind='stripes', pants='#4a5a8a', shoe='#ffffff', size=.88, lashes=1),
 cherch=dict(skin='tan', hair='#22202e', style='slick', top='#ffffff', sleeve='#ffffff', inner='#e8a03d', kind='coat', pants='#3a4a6a', shoe='#ffffff', size=.98, glasses='square'),
 cherch2=dict(skin='pale', hair='#d8703a', style='long', top='#ffffff', sleeve='#ffffff', inner='#7a5ac8', kind='coat', pants='#3a4a6a', shoe='#ffffff', size=.95, lashes=1),
 bajau=dict(skin='brown', hair='#2a1c22', style='short', top='#9a5f3c', sleeve='#9a5f3c', inner='#9a5f3c', kind='bare', pants='#f2b63c', shoe='#9a5f3c', size=.96),
 emma=dict(skin='pale', hair='#4a2c3a', style='ponytail', top='#4fb0a0', sleeve='#4fb0a0', inner='#e8fff8', kind='stripes', pants='#4a5a9a', shoe='#ffffff', size=.66, lashes=1, cheeks=1),
 guad=dict(skin='brown', hair='#2a1c22', style='curly', top='#f28a3a', sleeve='#f28a3a', inner='#fff0d8', kind='dress', pants='#f28a3a', shoe='#8a4a30', size=.95, lashes=1, old=True),
)
_rnd = random.Random(11)
for i in range(24):
    st = _rnd.choice(['messy', 'bob', 'long', 'bun', 'short', 'curly', 'slick', 'ponytail', 'curlyshort', 'beanie'])
    CH['x%d' % i] = dict(skin=_rnd.choice(list(SK)), hair=_rnd.choice(['#2a1c2e', '#4a3024', '#8a4c2a', '#d9a24a', '#b8502a', '#c8c0bc', '#5a3a4a']), style=st,
        top=_rnd.choice(['#4f9d94', '#e8793b', '#5b7db1', '#c5537b', '#f2b63c', '#7a5aa8', '#4f9a5c', '#c8483c']), sleeve=None, inner=_rnd.choice(['#fff2dc', '#e8f4ff', '#ffe4ee']),
        kind=_rnd.choice(['jacket', 'sweater', 'stripes', 'cardigan', 'suit']), pants=_rnd.choice(['#3f5f9a', '#4a4a6a', '#6a5a4a', '#2f3f5a']), shoe='#fff4e4', size=_rnd.uniform(.9, 1.03),
        glasses=_rnd.choice([None, None, 'round', 'square']), lashes=st in ('bob', 'long', 'bun', 'ponytail', 'curly'), old=_rnd.random() < .25)
    CH['x%d' % i]['sleeve'] = CH['x%d' % i]['top']

# ------------------------------------------------ emotions (all numeric -> can be interpolated)
#      brow height, brow angle(+ = angry), upper lid, lower lid, pupil, mouth curve, mouth width, mouth open, tears, sweat, blush
K = ('bh', 'ba', 'lu', 'll', 'pu', 'mc', 'mw', 'mo', 'tear', 'sweat', 'blush')
E = dict(
 neutral=(0, 0, .16, 0, 1, .12, .8, 0, 0, 0, 0), happy=(.25, -.1, .06, .25, 1.08, .8, 1.05, .12, 0, 0, .5), smile=(.12, -.1, .14, .16, 1.05, .6, .95, 0, 0, 0, .35),
 laugh=(.35, -.15, 1, .0, 1, 1, 1.25, .75, 0, 0, .7), sad=(.12, -.75, .28, .05, 1.05, -.6, .75, 0, 0, 0, 0), cry=(.18, -.9, .3, .25, 1.12, -.75, .9, .25, 1, 0, .3),
 tears=(.2, -.6, .18, .25, 1.15, .45, .85, 0, .8, 0, .5), shock=(.75, -.2, 0, 0, .68, -.1, .6, .75, 0, 0, 0), scared=(.6, -.85, 0, .05, .66, -.6, .95, .35, 0, 1, 0),
 angry=(-.35, .95, .26, .1, .95, -.55, .9, .1, 0, 0, 0), worry=(.3, -.7, .08, 0, .92, -.35, .7, 0, 0, .8, 0), tender=(.15, -.35, .3, .2, 1.12, .5, .8, 0, 0, 0, .5),
 sleepy=(-.05, -.1, .62, .05, 1, 0, .6, 0, 0, 0, 0), closed=(0, -.2, 1, 0, 1, .15, .7, 0, 0, 0, 0), sleep=(0, -.1, 1, 0, 1, .1, .5, .1, 0, 0, .2), confused=(.35, .25, .1, .05, .92, -.2, .55, 0, 0, .3, 0),
 smug=(.1, .35, .42, .1, 1, .55, .8, 0, 0, 0, 0), serious=(-.12, .4, .22, .05, .98, -.12, .7, 0, 0, 0, 0), lost=(.2, -.45, .2, 0, .82, -.12, .55, 0, 0, 0, 0), pain=(-.1, -.5, 1, .2, 1, -.8, 1.1, .35, 0, 1, .4), awe=(.6, -.35, 0, .05, 1.25, .25, .6, .35, 0, 0, .3),
)
E = {k: dict(zip(K, v)) for k, v in E.items()}
def emix(a, b, t):
    a = E[a] if isinstance(a, str) else a; b = E[b] if isinstance(b, str) else b
    return {k: lerp(a[k], b[k], t) for k in K}

# ------------------------------------------------ hair. r = head radius, f = facing (-1..1)
def star(cx, cy, r, rot=0, n=5, k=.48):
    return poly([(cx + (r if i % 2 == 0 else r * k) * math.sin(rot + i * math.pi / n), cy - (r if i % 2 == 0 else r * k) * math.cos(rot + i * math.pi / n)) for i in range(2 * n)])
def hair_back(c, d, r, f, ow, sway):
    s, h = d['style'], d['hair']; hs = shd(h, .28); x = -f * r * .12
    if s == 'long':
        shape(c, path(('M', x - r * 1.02, -r * .3), ('C', x - r * 1.25, r * .6, x - r * 1.12 + sway, r * 1.5, x - r * .78 + sway, r * 1.75), ('Q', x + sway, r * 1.9, x + r * .78 + sway, r * 1.75), ('C', x + r * 1.12 + sway, r * 1.5, x + r * 1.25, r * .6, x + r * 1.02, -r * .3), close=True), hs, ow)
    elif s == 'bob':
        shape(c, path(('M', x - r * 1.02, -r * .4), ('C', x - r * 1.35, r * .3, x - r * 1.3 + sway * .6, r * .8, x - r * .95 + sway * .6, r * .95), ('Q', x, r * 1.05, x + r * .95 + sway * .6, r * .95), ('C', x + r * 1.3 + sway * .6, r * .8, x + r * 1.35, r * .3, x + r * 1.02, -r * .4), close=True), hs, ow)
    elif s == 'bun':
        shape(c, ell(x * 1.2, -r * 1.16, r * .42, r * .38), h, ow, sh=ell(x * 1.2 + r * .1, -r * .98, r * .42, r * .3))
    elif s == 'puffs':
        for k in (-1, 1):
            p = skia.Path(); cx, cy = k * r * .98 + x, -r * .52
            for i in range(9): a = i * math.pi * 2 / 9; p.addCircle(cx + math.cos(a) * r * .28 + sway * .3, cy + math.sin(a) * r * .28, r * .19)
            p.addCircle(cx + sway * .3, cy, r * .34); p = skia.Simplify(p) or p; shape(c, p, h, ow, sh=ell(cx + r * .1, cy + r * .3, r * .5, r * .3))
    elif s in ('curly', 'curlyshort'):
        p = skia.Path(); R = 1.12 if s == 'curly' else 1.0; n = 15
        for i in range(n):
            a = math.pi * (-.1 if s == 'curlyshort' else -.3) + i * (math.pi * (1.2 if s == 'curlyshort' else 1.6)) / (n - 1); p.addCircle(x - math.cos(a) * r * R, -r * .08 - math.sin(a) * r * R, r * .26)
        p.addCircle(x, -r * .1, r * 1.05); p = skia.Simplify(p) or p; shape(c, p, hs, ow)
    elif s == 'ponytail':
        k = -1 if f >= 0 else 1
        shape(c, path(('M', k * r * .7, -r * .75), ('C', k * r * 1.7, -r * .9, k * r * 1.75 + sway, r * .3, k * r * 1.35 + sway * 1.4, r * .8), ('C', k * r * 1.3, r * .3, k * r * 1.1, -r * .1, k * r * .75, -r * .2), close=True), h, ow, sh=ell(k * r * 1.2, r * .5, r * .4, r * .5))
def hair_front(c, d, r, f, ow, head, t):
    s, h = d['style'], d['hair']; hs = shd(h, .26); x = f * r * .14; sw = r * .05
    def strands(pts):
        for q in pts: c.drawPath(q, P(mix(h, INK, .45), max(2.2, r * .028)))
    if s in ('messy',):
        p = path(('M', -r * 1.04, r * .02), ('C', -r * 1.16, -r * .75, -r * .75, -r * 1.12, -r * .3, -r * 1.12), ('L', -r * .42, -r * 1.36), ('Q', -r * .1, -r * 1.3, r * .02, -r * 1.14), ('L', r * .22, -r * 1.36), ('Q', r * .36, -r * 1.22, r * .42, -r * 1.05), ('L', r * .78, -r * 1.1), ('C', r * .85, -r * .95, r * 1.12, -r * .6, r * 1.04, r * .02),
                 ('Q', r * .98, -r * .2, r * .84 + x * .3, -r * .34), ('Q', r * .66 + x, -r * .16, r * .5 + x, -r * .44), ('Q', r * .3 + x, -r * .2, r * .1 + x, -r * .52), ('Q', -r * .14 + x, -r * .2, -r * .34 + x, -r * .5), ('Q', -r * .5 + x, -r * .18, -r * .72 + x * .4, -r * .4), ('Q', -r * .96, -r * .2, -r * 1.04, r * .02), close=True)
        shape(c, p, h, ow, hs, path(('M', -r * 1.2, r * .1), ('C', -r * .9, -r * .5, r * .5, -r * .62, r * 1.2, r * .1), ('L', r * 1.2, -r * .75), ('C', r * .6, -r * .5, -r * .6, -r * .7, -r * 1.2, -r * .3), close=True) if 0 else ell(r * .75, -r * .15, r * .62, r * .75))
        if d.get('grey'):
            c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
            for k in (-1, 1): c.drawPath(ell(k * r * 1.02, -r * .12, r * .22, r * .4), P('#b8b0b4'))
            c.restore()
        strands([path(('M', -r * .2, -r * 1.05), ('Q', -r * .5 + x, -r * .85, -r * .56 + x, -r * .5)), path(('M', r * .1, -r * 1.08), ('Q', r * .0 + x, -r * .8, r * .0 + x, -r * .62)), path(('M', r * .4, -r * 1.0), ('Q', r * .52 + x, -r * .8, r * .5 + x, -r * .56))])
    elif s in ('long', 'bob', 'bun', 'puffs', 'ponytail'):
        lo = {'long': .55, 'bob': .5, 'bun': .02, 'puffs': .02, 'ponytail': .02}[s]
        p = path(('M', -r * 1.03, r * lo), ('C', -r * 1.2, -r * .7, -r * .7, -r * 1.14, 0, -r * 1.12), ('C', r * .7, -r * 1.14, r * 1.2, -r * .7, r * 1.03, r * lo), ('Q', r * .92, -r * .1, r * .8 + x * .3, -r * .36), ('Q', r * .35 + x, -r * .42, -r * .12 + x, -r * .74), ('Q', -r * .38 + x, -r * .38, -r * .82 + x * .4, -r * .3), ('Q', -r * .94, -r * .1, -r * 1.03, r * lo), close=True)
        shape(c, p, h, ow, hs, ell(r * .85, -r * .1, r * .6, r * .8), hi=path(('M', -r * .7, -r * .72), ('Q', -r * .2, -r * 1.05, r * .35, -r * .9), ('Q', -r * .1, -r * .9, -r * .62, -r * .6), close=True))
        strands([path(('M', -r * .05, -r * 1.08), ('Q', -r * .1 + x, -r * .95, -r * .12 + x, -r * .76)), path(('M', r * .2, -r * 1.05), ('Q', r * .5 + x, -r * .85, r * .6 + x, -r * .48))])
    elif s in ('curly', 'curlyshort'):
        p = skia.Path()
        for i in range(8): a = math.pi * (.06 + .88 * i / 7); p.addCircle(-math.cos(a) * r * .86 + x * .3, -r * .12 - math.sin(a) * r * .82, r * .25)
        p.addPath(path(('M', -r * .95, -r * .35), ('Q', 0, -r * 1.5, r * .95, -r * .35), ('Q', x, -r * .95, -r * .95, -r * .35), close=True)); p = skia.Simplify(p) or p
        shape(c, p, h, ow, hs, ell(r * .8, -r * .1, r * .5, r * .8))
        strands([path(('M', cx * r, cy * r), ('q' if 0 else 'Q', (cx + .1) * r, (cy - .12) * r, (cx + .18) * r, (cy + .02) * r)) for cx, cy in ((-.6, -.7), (-.15, -.98), (.35, -.86), (.62, -.55))])
    elif s == 'slick':
        p = path(('M', -r * 1.02, -r * .05), ('C', -r * 1.14, -r * .8, -r * .6, -r * 1.16, r * .1, -r * 1.12), ('C', r * .8, -r * 1.1, r * 1.12, -r * .7, r * 1.02, -r * .05), ('L', r * .9, -r * .4), ('Q', r * .3, -r * .62, -r * .5 + x, -r * .74), ('Q', -r * .8, -r * .6, -r * .9, -r * .3), close=True)
        shape(c, p, h, ow, hs, ell(r * .85, -r * .2, r * .5, r * .7)); strands([path(('M', -r * .45 + x, -r * .78), ('Q', r * .1, -r * 1.0, r * .75, -r * .72))])
    elif s == 'short':
        p = path(('M', -r * 1.02, -r * .02), ('C', -r * 1.12, -r * .8, -r * .6, -r * 1.14, 0, -r * 1.12), ('C', r * .6, -r * 1.14, r * 1.12, -r * .8, r * 1.02, -r * .02), ('L', r * .88 + x * .2, -r * .42), ('Q', r * .4 + x, -r * .6, r * .1 + x, -r * .52), ('Q', -r * .4 + x, -r * .46, -r * .86 + x * .2, -r * .4), close=True)
        shape(c, p, h, ow, hs, ell(r * .85, -r * .2, r * .5, r * .7)); strands([path(('M', -r * .3 + x, -r * .9), ('Q', -r * .2 + x, -r * .75, -r * .25 + x, -r * .56)), path(('M', r * .2 + x, -r * .92), ('Q', r * .35 + x, -r * .78, r * .32 + x, -r * .6))])
    elif s == 'tufts':
        for k in (-1, 1):
            shape(c, path(('M', k * r * .9, -r * .42), ('C', k * r * 1.5, -r * .5, k * r * 1.45, -r * .1, k * r * 1.32, 0), ('C', k * r * 1.5, r * .15, k * r * 1.2, r * .42, k * r * .9, r * .28), close=True), h, ow, sh=ell(k * r * 1.15, r * .25, r * .35, r * .2), shade=shd(h, .2))
        if not d.get('beret'): shape(c, path(('M', -r * .1, -r * .98), ('Q', -r * .18, -r * 1.3, r * .1, -r * 1.34), ('Q', -r * .02, -r * 1.18, r * .1, -r * .98), close=True), h, ow * .7)
    elif s == 'beanie':
        p = path(('M', -r * 1.02, -r * .3), ('C', -r * 1.1, -r * 1.3, r * 1.1, -r * 1.3, r * 1.02, -r * .3), close=True); shape(c, p, d['top'], ow, sh=ell(r * .8, -r * .5, r * .5, r * .7))
        shape(c, rr(-r * 1.08, -r * .52, r * 2.16, r * .32, r * .14), '#ffffff', ow, sh=ell(r * .9, -r * .3, r * .6, r * .3)); shape(c, ell(0, -r * 1.16, r * .2), '#ffffff', ow)
    if d.get('beret'):
        b = d['beret']; shape(c, path(('M', -r * .98, -r * .5), ('C', -r * 1.35, -r * 1.05, -r * .5, -r * 1.42, r * .25, -r * 1.36), ('C', r * 1.1, -r * 1.3, r * 1.35, -r * .8, r * .95, -r * .54), ('Q', 0, -r * .82, -r * .98, -r * .5), close=True), b, ow, sh=ell(r * .6, -r * .6, r * .9, r * .35)); shape(c, path(('M', r * .02, -r * 1.36), ('L', r * .1, -r * 1.54), ('L', r * .2, -r * 1.36), close=True), b, ow * .6)
    if d.get('star'): shape(c, star(-r * .62 + x, -r * .68, r * .24, .2), '#ffd23f', ow * .6, sh=ell(-r * .5 + x, -r * .55, r * .2, r * .12), shade='#f0a020')

def eye(c, cx, cy, r, e, look, side, d, skin, seed, t, sx=1.):
    rx, ry = r * .215 * sx, r * .27
    lu = e['lu']; bl = ((t * .24 + seed) % 1.);
    if bl < .03: lu = max(lu, 1 - abs(bl - .015) / .015 * .5)
    if lu > .9:
        k = 1 if e['mc'] > .5 else -1
        c.drawPath(path(('M', cx - rx, cy + r * .02), ('Q', cx, cy - k * r * .2, cx + rx, cy + r * .02)), P(INK, r * .075))
        if d.get('lashes') and k < 0:
            for q in (.55, .95): c.drawLine(cx + side * rx * q, cy + r * .06, cx + side * rx * (q + .35), cy + r * .15, P(INK, r * .045))
        return
    ep = ell(cx, cy, rx, ry); c.drawPath(ep, P('#ffffff')); c.save(); c.clipPath(ep, skia.ClipOp.kIntersect, True)
    pu = e['pu']; px, py = cx + look[0] * rx * .42, cy + look[1] * ry * .35 + ry * .04; irx, iry = rx * .8 * pu, ry * .82 * pu
    c.drawPath(ell(px, py, irx, iry), P(INK)); c.drawPath(ell(px, py + iry * .42, irx * .72, iry * .46), P('#6a55a8'))
    c.drawPath(ell(px - irx * .28, py - iry * .38, irx * .36, iry * .32), P('#ffffff')); c.drawPath(ell(px + irx * .36, py + iry * .36, irx * .17, iry * .15), P('#ffffff'))
    if e['tear'] > .2: c.drawPath(ell(cx, cy + ry * .95, rx * 1.1, ry * .34), P('#9adcff', a=.85 * e['tear']))
    if lu > 0:
        y = cy - ry + 2 * ry * lu; a = e['ba'] * r * .12 * side
        c.drawPath(poly([(cx - rx * 1.3, cy - ry * 1.4), (cx + rx * 1.3, cy - ry * 1.4), (cx + rx * 1.3, y - a), (cx - rx * 1.3, y + a)]), P(skin)); c.drawLine(cx - rx * 1.2, y + a, cx + rx * 1.2, y - a, P(INK, r * .07))
    if e['ll'] > .02: y = cy + ry - 2 * ry * e['ll'] * .75; c.drawPath(path(('M', cx - rx * 1.4, cy + ry * 1.5), ('L', cx - rx * 1.4, y + r * .1), ('Q', cx, y - r * .1, cx + rx * 1.4, y + r * .1), ('L', cx + rx * 1.4, cy + ry * 1.5), close=True), P(skin))
    c.restore(); c.drawPath(ep, P(INK, r * .042))
    c.drawPath(path(('M', cx - rx * 1.02, cy - ry * .3), ('Q', cx, cy - ry * 1.32, cx + rx * 1.02, cy - ry * .3)), P(INK, r * .075)) if lu < .3 else None
    if d.get('lashes'):
        for q, l in ((.75, .2), (1.02, .16)): c.drawLine(cx + side * rx * q, cy - ry * (1.05 - q * .55), cx + side * (rx * q + r * l * .8), cy - ry * (1.05 - q * .55) - r * l * .7, P(INK, r * .05))

def mouth(c, mx, my, r, e, talk, skin, d):
    """talk: (open 0..1, round 0..1) or None"""
    w = r * .3 * e['mw']; o = e['mo']; mc = e['mc']; rd = 0
    if talk: o = max(o * .35, talk[0]); rd = talk[1]; w *= lerp(1.08, .62, rd)
    if o < .06:
        k = mc * r * .17; c.drawPath(path(('M', mx - w, my - k * .5), ('Q', mx, my + k * 1.5, mx + w, my - k * .5)), P(INK, r * .062)); return
    h = r * .42 * o; up = my - h * (.18 + .25 * rd) - (r * .07 * mc if mc > 0 else 0) * (1 - rd); dn = my + h * .95; cr = -mc * r * .1
    p = path(('M', mx - w, my + cr), ('Q', mx - w * .55, up, mx, up + (r * .04 * max(mc, 0))), ('Q', mx + w * .55, up, mx + w, my + cr), ('C', mx + w * .8, dn, mx - w * .8, dn, mx - w, my + cr), close=True)
    c.drawPath(p, P(INK, r * .085)); c.drawPath(p, P('#7a1f3d')); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    c.drawPath(ell(mx, dn, w * .62, h * .42), P('#f2707a'))
    if rd < .5: c.drawPath(rr(mx - w * .72, up - r * .1, w * 1.44, r * .1 + h * .2, r * .03), P('#ffffff'))
    c.restore()

def head(c, d, r, e, t, f=.3, look=(0, 0), talk=None, seed=0., ow=9, back_view=False, sway=0., lite=1):
    skin = SK[d['skin']]; sk2 = mix(skin, '#6a3a8a', .3)
    if d['style'] != 'long': hair_back(c, d, r, f if not back_view else 0, ow, sway)
    for k in (-1, 1):  # ears
        if d['style'] in ('long', 'bob', 'curly', 'puffs'): break
        if abs(f) > .55 and k == (1 if f > 0 else -1): continue
        shape(c, ell(k * r * .99 - f * r * .12, r * .12, r * .16, r * .2), skin, ow)
    hp = ell(0, 0, r, r * .985)
    cres = skia.Path(); cres.addOval(skia.Rect(-r * 1.6, -r * 1.6, r * 1.6, r * 1.6)); cres.addOval(skia.Rect(-r * 1.14 - r * .12 * lite, -r * 1.2, r * 1.0 - r * .12 * lite, r * .8)); cres.setFillType(skia.PathFillType.kEvenOdd)
    shape(c, hp, skin if not back_view else d['hair'], ow, sk2 if not back_view else shd(d['hair']), cres)
    if back_view:
        if d['style'] == 'tufts':
            shape(c, hp, skin, ow, sk2, cres)
            for k in (-1, 1): shape(c, path(('M', k * r * .8, -r * .3), ('C', k * r * 1.4, -r * .4, k * r * 1.4, r * .4, k * r * .7, r * .55), ('Q', k * r * .4, r * .1, k * r * .8, -r * .3), close=True), d['hair'], ow * .8)
            if d.get('beret'): hair_front(c, {**d, 'style': 'none'}, r, 0, ow, hp, t)
        else:
            for k in range(-2, 3): c.drawPath(path(('M', k * r * .12, -r * .95), ('Q', k * r * .42, -r * .2, k * r * .33, r * .62)), P(mix(d['hair'], INK, .4), r * .03))
            if d['style'] == 'messy': shape(c, path(('M', -r * .5, -r * .86), ('L', -r * .42, -r * 1.3), ('L', -r * .02, -r * 1.02), ('L', r * .22, -r * 1.34), ('L', r * .5, -r * .86), close=True), d['hair'], ow); c.drawPath(ell(0, -r * .7, r * .55, r * .25), P(d['hair']))
            if d.get('star'): shape(c, star(-r * .6, -r * .6, r * .24, .2), '#ffd23f', ow * .6)
        return
    fx = f * r * .34
    if e['blush'] > .02 or d.get('cheeks'):
        a = max(e['blush'], .45 if d.get('cheeks') else 0)
        for k in (-1, 1): c.drawPath(ell(fx + k * r * .56, r * .36, r * .15, r * .1), P('#ff7a6a', a=.42 * a))
    if d.get('stubble'):
        c.save(); c.clipPath(hp, skia.ClipOp.kIntersect, True); c.drawPath(path(('M', -r, r * .3), ('Q', fx - r * .4, r * .42, fx - r * .32, r * .32), ('Q', fx, r * .2, fx + r * .32, r * .32), ('Q', fx + r * .4, r * .42, r, r * .3), ('L', r, r * 1.1), ('L', -r, r * 1.1), close=True), P('#6b5560', a=.2)); c.restore()
    if d.get('old'):
        for k in (-1, 1): c.drawPath(path(('M', fx + k * r * .36, r * .24), ('Q', fx + k * r * .5, r * .3, fx + k * r * .6, r * .22)), P(sk2, r * .035))
        for q in ((-.62, -.7) if d['style'] == 'tufts' and not d.get('beret') else ()): c.drawPath(path(('M', fx * .6 - r * .25, r * q), ('Q', fx * .6, r * (q - .06), fx * .6 + r * .25, r * q)), P(sk2, r * .035))
    sep = r * .37
    for k in (-1, 1):
        sx = 1 - max(0, k * f) * .28; eye(c, fx + k * sep * (1 - abs(f) * .12), r * .02, r, e, look, k, d, skin, seed, t, sx)
    c.drawPath(path(('M', fx + f * r * .1 - r * .035, r * .26), ('Q', fx + f * r * .16, r * .33, fx + f * r * .1 + r * .05, r * .26)), P(mix(skin, INK, .6), r * .045))
    if not d.get('stache') or talk or e['mo'] > .1: mouth(c, fx + f * r * .05, r * (.56 if not d.get('stache') else .62), r, e, talk, skin, d)
    if d.get('stache'):
        mx, my = fx + f * r * .06, r * .43; w = r * (.42 if d['style'] == 'tufts' else .26); m = d['stache']; dy = r * .06 * (talk[0] if talk else 0); cu = e['mc'] * r * .06
        shape(c, path(('M', mx, my - r * .08), ('Q', mx - w * .5, my - r * .15, mx - w, my + r * .08 - cu), ('Q', mx - w * .5, my + r * .16, mx, my + r * .03 - dy), ('Q', mx + w * .5, my + r * .16, mx + w, my + r * .08 - cu), ('Q', mx + w * .5, my - r * .15, mx, my - r * .08), close=True), m, ow * .5, sh=ell(mx + w * .4, my + r * .12, w * .7, r * .07), shade=shd(m, .2))
    if d.get('glasses'):
        g = d['glasses']; col = {'round': '#3a2a4a', 'gold': '#e0a83a', 'square': '#2a2f48'}[g]
        for k in (-1, 1):
            sx = 1 - max(0, k * f) * .24; q = rr(fx + k * sep - r * .31 * sx, -r * .27, r * .62 * sx, r * .56, r * .16) if g == 'square' else ell(fx + k * sep, r * .02, r * .33 * sx, r * .33)
            c.drawPath(q, P('#dff4ff', a=.16)); c.drawPath(q, P(col, r * .06)); c.drawPath(path(('M', fx + k * sep - r * .18, r * -.06), ('L', fx + k * sep - r * .06, -r * .2)), P('#ffffff', r * .045, .8))
        c.drawLine(fx - r * .06, -r * .02, fx + r * .06, -r * .02, P(col, r * .06))
        for k in (-1, 1):
            if k * f < .5: c.drawLine(fx + k * (sep + r * .32), -r * .02, k * r * .97, -r * .05, P(col, r * .05))
    hair_front(c, d, r, f, ow, hp, t)
    bc = mix(d['hair'], INK, .25 if d['style'] != 'tufts' else .05)
    for k in (-1, 1):  # brows above hair
        bx = fx + k * sep; by = -r * .42 - e['bh'] * r * .16 + (r * .04 if d.get('glasses') else 0); a = e['ba'] * r * .13
        q = path(('M', bx - k * r * .19, by + a), ('Q', bx, by - r * .07, bx + k * r * .2, by - a * .75))
        if d['style'] in ('tufts',): c.drawPath(q, P(INK, r * .17))
        c.drawPath(q, P(bc, r * (.1 if not d.get('lashes') else .07)))
    if e['tear'] > .05:
        for k in (-1, 1):
            for j in range(2):
                ph = (t * .55 + j * .5 + (k > 0) * .27) % 1; x0 = fx + k * (sep + r * .08); y0 = r * .3 + ph * r * .6; a = e['tear'] * clamp((1 - ph) * 3) * clamp(ph * 6)
                q = path(('M', x0, y0 - r * .13), ('C', x0 + r * .1, y0, x0 + r * .07, y0 + r * .1, x0, y0 + r * .1), ('C', x0 - r * .07, y0 + r * .1, x0 - r * .1, y0, x0, y0 - r * .13), close=True)
                c.drawPath(q, P(INK, r * .035, a)); c.drawPath(q, P('#8ad8ff', a=a))
    if e['sweat'] > .05:
        ph = (t * .6) % 1; k = -1 if f > 0 else 1; x0 = k * r * .82; y0 = -r * .35 + ph * r * .45; a = e['sweat'] * clamp((1 - ph) * 3)
        q = path(('M', x0, y0 - r * .17), ('C', x0 + r * .13, y0, x0 + r * .09, y0 + r * .12, x0, y0 + r * .12), ('C', x0 - r * .09, y0 + r * .12, x0 - r * .13, y0, x0, y0 - r * .17), close=True); c.drawPath(q, P(INK, r * .05, a)); c.drawPath(q, P('#a8e4ff', a=a))

# ------------------------------------------------ hands & limbs
def hand(c, x, y, ang, s, skin, kind='open', flip=1, ow=8):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * flip, s)
    F = dict(open=[(-24, -4, -34, 26), (-13, 14, -17, 46), (2, 18, 2, 52), (16, 13, 20, 44)], relax=[(-20, 0, -24, 22), (-10, 12, -10, 34), (3, 14, 4, 37), (15, 10, 16, 30)], fist=[(-18, 6, -4, 18), (-9, 12, -7, 18), (3, 14, 4, 19), (14, 10, 13, 16)],
             point=[(-19, 4, -8, 18), (0, 14, 0, 62), (11, 12, 11, 20), (17, 6, 16, 14)], hold=[(-22, 2, -28, 20), (-8, 14, 4, 26), (4, 14, 14, 24), (14, 8, 20, 16)], splay=[(-24, -4, -46, 14), (-14, 12, -28, 48), (3, 16, 4, 56), (16, 10, 34, 44)], thumb=[(-14, -8, -20, -44), (-8, 12, 2, 18), (4, 14, 10, 18), (14, 8, 16, 14)])[kind]
    b = skia.Path(); b.addOval(skia.Rect(-23, -20, 23, 24)); c.drawPath(b, P(INK, ow * 2))
    for q in F: c.drawLine(*q, P(INK, 19 + ow * 2))
    c.drawPath(b, P(skin))
    for q in F: c.drawLine(*q, P(skin, 19))
    sk2 = mix(skin, '#6a3a8a', .28)
    for q in F[1:-1]: c.drawLine(q[0] + 8, q[1] + 4, lerp(q[0], q[2], .7) + 8, lerp(q[1], q[3], .7), P(sk2, 3.5))
    c.restore()
def ik(x, y, tx, ty, l1, l2, bend):
    dx, dy = tx - x, ty - y; D = max(1e-3, math.hypot(dx, dy)); m = (l1 + l2) * .999
    if D > m: tx, ty = x + dx / D * m, y + dy / D * m; D = m
    D = max(D, abs(l1 - l2) + 1); a = math.acos(clamp((l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), -1, 1)); b = math.atan2(ty - y, tx - x) + bend * a
    return x + math.cos(b) * l1, y + math.sin(b) * l1, tx, ty
def limb(c, x, y, ex, ey, tx, ty, w, col, ow, shade_side=1):
    p = path(('M', x, y), ('Q', ex, ey, tx, ty)) if 0 else path(('M', x, y), ('L', lerp(x, ex, .72), lerp(y, ey, .72)), ('Q', ex, ey, lerp(ex, tx, .28), lerp(ey, ty, .28)), ('L', tx, ty))
    c.drawPath(p, P(INK, w + ow * 2)); c.drawPath(p, P(col, w))
    c.save(); q = skia.Path(p); q.offset(w * .3 * shade_side, w * .12); full = skia.Path(); P(col, w).getFillPath(p, full); c.clipPath(full, skia.ClipOp.kIntersect, True); c.drawPath(q, P(shd(col), w * .55)); c.restore()

# pose: hand targets relative to shoulders centre (body units ~ px at s=1), kinds, lean, hip etc.
PO = dict(
 idle=dict(l=(-104, 172), r=(104, 172), lk='relax', rk='relax'), hips=dict(l=(-74, 128), r=(74, 128), lk='fist', rk='fist', el=1, er=1), talk=dict(l=(-104, 168), r=(128, 74), lk='relax', rk='open', ra=-120), talk2=dict(l=(-130, 82), r=(130, 78), lk='open', rk='open', la=120, ra=-120),
 shrug=dict(l=(-168, 66), r=(168, 66), lk='splay', rk='splay', la=110, ra=-110), think=dict(l=(-6, 112), r=(40, 44), lk='relax', rk='fist', la=-70, ra=170), point=dict(l=(-104, 168), r=(212, 6), lk='relax', rk='point', ra=-92), up=dict(l=(-150, -128), r=(150, -128), lk='splay', rk='splay', la=165, ra=-165),
 wave=dict(l=(-104, 168), r=(168, -96), lk='relax', rk='splay', ra=-170), heart=dict(l=(-16, 66), r=(22, 58), lk='relax', rk='relax', la=-95, ra=95), cover=dict(l=(-62, -14), r=(62, -14), lk='relax', rk='relax', la=170, ra=-170), phone=dict(l=(-96, 160), r=(132, -52), lk='relax', rk='fist', ra=178),
 hold=dict(l=(-40, 106), r=(64, 98), lk='hold', rk='hold', la=-70, ra=70), give=dict(l=(-104, 164), r=(196, 64), lk='relax', rk='hold', ra=-88), reach=dict(l=(150, 60), r=(214, 40), lk='open', rk='open', la=-85, ra=-92), cross=dict(l=(48, 74), r=(-48, 88), lk='relax', rk='relax', la=-100, ra=100),
 look=dict(l=(-22, 40), r=(48, 36), lk='open', rk='open', la=176, ra=-176), sad=dict(l=(-70, 186), r=(70, 186), lk='relax', rk='relax'), hug=dict(l=(120, 40), r=(120, 90), lk='open', rk='open', la=-90, ra=-90), pray=dict(l=(-8, 52), r=(14, 52), lk='relax', rk='relax', la=178, ra=178), belly=dict(l=(-20, 120), r=(24, 124), lk='relax', rk='relax', la=-60, ra=60),
 card=dict(l=(-104, 168), r=(120, 20), lk='relax', rk='hold', ra=-150), sit=dict(l=(-52, 178), r=(56, 176), lk='relax', rk='relax'), dive=dict(l=(-30, -190), r=(30, -190), lk='relax', rk='relax', la=180, ra=180), swim=dict(l=(-150, -60), r=(160, 20), lk='open', rk='open', la=140, ra=-90), lap=dict(l=(-16, 150), r=(22, 150), lk='relax', rk='relax', la=-60, ra=60),
)
def pmix(a, b, t):
    a = PO[a] if isinstance(a, str) else a; b = PO[b] if isinstance(b, str) else b; o = dict(b if t > .5 else a)
    for k in ('l', 'r'): o[k] = (lerp(a[k][0], b[k][0], t), lerp(a[k][1], b[k][1], t))
    for k in ('la', 'ra'): o[k] = lerp(a.get(k, 0), b.get(k, 0), t)
    return o
def torso(c, d, w, h, ow, f):
    k = d['kind']; top = d['top']; inn = d['inner']; fx = f * w * .22
    if k in ('dress',): p = path(('M', -w * .72, 0), ('Q', 0, -16, w * .72, 0), ('C', w * .95, h * .4, w * 1.05, h * .9, w * 1.32, h * 1.42), ('Q', 0, h * 1.55, -w * 1.32, h * 1.42), ('C', -w * 1.05, h * .9, -w * .95, h * .4, -w * .72, 0), close=True)
    else:
        lo = {'coat': 1.42, 'gown': 1.35, 'cardigan': 1.08}.get(k, 1.02); p = path(('M', -w * .74, 0), ('Q', 0, -16, w * .74, 0), ('C', w * 1.04, h * .2, w * 1.0, h * .7, w * (1.02 if lo < 1.3 else 1.14), h * lo), ('Q', 0, h * lo + 12, -w * (1.02 if lo < 1.3 else 1.14), h * lo), ('C', -w * 1.0, h * .7, -w * 1.04, h * .2, -w * .74, 0), close=True)
    c.drawPath(p, P(INK, ow * 2)); c.drawPath(p, P(top)); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); ln = P(mix(top, INK, .75), 5)
    if k in ('jacket', 'coat', 'suit', 'cardigan'):
        g = .3 if k != 'cardigan' else .34; c.drawPath(poly([(fx - w * g, -20), (fx + w * g, -20), (fx + w * (g if k != 'suit' else .06), h * 1.6), (fx - w * (g if k != 'suit' else .06), h * 1.6)]), P(inn));
        if k == 'suit': c.drawPath(poly([(fx - 9, 0), (fx + 9, 0), (fx + 13, h * .6), (fx, h * .72), (fx - 13, h * .6)]), P('#b83a4a'))
        for q in (-1, 1): c.drawLine(fx + q * w * g, -10, fx + q * w * (g if k != 'suit' else .06), h * 1.6, ln)
        if k in ('coat', 'suit'):
            for q in (-1, 1): c.drawPath(poly([(fx + q * w * .3, -14), (fx + q * w * .62, h * .16), (fx + q * w * .28, h * .44)]), P(mix(top, INK, .1))); c.drawPath(poly([(fx + q * w * .3, -14), (fx + q * w * .62, h * .16), (fx + q * w * .28, h * .44)]), P(mix(top, INK, .75), 4))
        if k == 'jacket':
            for q in (-1, 1): c.drawPath(rr(fx * .5 + q * w * .64 - w * .16, h * .52, w * .32, h * .2, 6), ln)
            c.drawRect(skia.Rect(-w * 2, h * .9, w * 2, h * 1.2), P(mix(top, '#ffffff', .75) if d['sleeve'] != top else mix(top, INK, .3))); c.drawLine(-w * 2, h * .9, w * 2, h * .9, ln)
        if k == 'cardigan':
            for q in range(3): c.drawCircle(fx + w * .46, h * (.4 + .24 * q), 6, P('#f2c14e'))
    elif k == 'pyjama':
        for q in range(-4, 5): c.drawLine(q * w * .26, -20, q * w * .28, h * 1.2, P(mix(top, '#ffffff', .4), 5))
        c.drawPath(poly([(fx - w * .3, -20), (fx + w * .3, -20), (fx, h * .34)]), P(SK[d['skin']])); c.drawPath(poly([(fx - w * .3, -20), (fx + w * .3, -20), (fx, h * .34)]), P(INK, 5)); c.drawLine(fx, h * .34, fx, h * 1.2, ln)
    elif k == 'stripes':
        for q in range(5): c.drawPath(path(('M', -w * 1.3, h * (.12 + q * .24)), ('Q', 0, h * (.2 + q * .24), w * 1.3, h * (.12 + q * .24))), P(inn, h * .1))
    elif k == 'jersey': c.drawPath(poly([(-w * 1.3, h * .3), (w * 1.3, h * .3), (w * 1.3, h * .56), (-w * 1.3, h * .56)]), P(inn)); c.drawLine(fx, -10, fx, h * .3, ln)
    elif k == 'sweater': c.drawPath(ell(fx, -8, w * .42, h * .14), P(inn)); c.drawPath(ell(fx, -8, w * .42, h * .14), P(INK, 5)); c.drawRect(skia.Rect(-w * 2, h * .88, w * 2, h * 1.2), P(mix(top, INK, .18)))
    elif k in ('gown', 'scrubs'):
        c.drawPath(poly([(fx - w * .3, -20), (fx + w * .3, -20), (fx, h * .28)]), P(SK[d['skin']])); c.drawPath(path(('M', fx - w * .34, -20), ('L', fx, h * .3), ('L', fx + w * .34, -20)), P(inn, 10))
        if k == 'gown':
            for q in range(14): c.drawCircle(-w + (q * 53 % 100) / 50 * w, h * (.35 + (q * 37 % 100) / 100), 5, P(mix(top, '#ffffff', .6)))
        else: c.drawPath(rr(fx + w * .2, h * .35, w * .4, h * .26, 5), ln)
    elif k == 'dress': c.drawPath(ell(fx, -8, w * .4, h * .15), P(inn)); c.drawPath(ell(fx, -8, w * .4, h * .15), P(INK, 5)); c.drawRect(skia.Rect(-w * 2, h * .68, w * 2, h * .8), P(mix(top, '#b83a2a', .6)))
    elif k == 'shawl': c.drawPath(poly([(-w * 1.4, -20), (w * 1.4, -20), (fx, h * .85)]), P(inn)); c.drawPath(poly([(-w * 1.4, -20), (w * 1.4, -20), (fx, h * .85)]), P(INK, 6)); c.drawPath(poly([(-w * 1.1, -20), (w * 1.1, -20), (fx, h * .6)]), P('#3fa39a', 8))
    elif k == 'bare': c.drawPath(path(('M', -w * .3, h * .35), ('Q', -w * .1, h * .42, 0, h * .35)), P(mix(top, INK, .4), 4))
    c.drawPath(path(('M', w * .5, -20), ('C', w * .72, h * .4, w * .55, h, w * .72, h * 1.7), ('L', w * 2, h * 1.7), ('L', w * 2, -20), close=True), P('#4a2a7a', a=.3)); c.restore()

def dims(kid): return (128, 64, 164, 146) if kid else (108, 73, 208, 212)
def headh(who, sit=False):
    """height of the head centre above (x, y), in px at s=1"""
    d = CH[who]; r, w, h, L = dims(d['size'] < .75); return d['size'] * ((58 if sit else L) + h + r * .8)
def char(c, who, x, y, s=1., pose='idle', emo='neutral', t=0., f=.3, look=None, talk=None, legs='stand', tilt=0., htilt=0., hold=None, holdl=None, back_view=False, seed=None, energy=1., noarms=False, rim=None, walk=0., shadow=True, lhand=None):
    """(x, y) = floor point between the feet (or hip when legs is None). Units: adult is ~ 560 px tall at s=1."""
    d = CH[who]; k = d['size']; s = s * k; seed = (hash(who) % 97) / 97 if seed is None else seed; e = E[emo] if isinstance(emo, str) else emo; po = PO[pose] if isinstance(pose, str) else pose
    seed = sum(ord(q) for q in who) % 97 / 97 if seed is None or True else seed
    kid = k < .75; r, w, h, L = dims(kid); ow = 7.5 / max(s, .55) ** .35
    br = math.sin(t * 1.9 + seed * 6) * 3.2; look = look or (f * .5, 0)
    if shadow and legs: c.drawPath(ell(x, y + 4 * s, 120 * s, 20 * s), P('#1a1030', a=.34))
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(tilt)
    hip = -L if legs == 'stand' else (-58 if legs == 'sit' else 0)
    pc = d['pants']
    if legs == 'stand':
        for q in (-1, 1):
            ph = math.sin(t * 8 + (q > 0) * math.pi) * walk; fx_ = q * 30 + ph * 46; fy = -max(0, -math.cos(t * 8 + (q > 0) * math.pi)) * 22 * walk
            limb(c, q * 28, hip - 14, q * 30 + ph * 16, hip * .5, fx_, -20 + fy, 46, pc if d['kind'] not in ('gown', 'dress') else SK[d['skin']], ow)
            sd = 1 if f >= 0 else -1
            shape(c, path(('M', fx_ - 27 * sd, 2 + fy), ('Q', fx_ - 32 * sd, -32 + fy, fx_, -34 + fy), ('Q', fx_ + 22 * sd, -28 + fy, fx_ + 46 * sd, -14 + fy), ('Q', fx_ + 54 * sd, 0 + fy, fx_ + 44 * sd, 3 + fy), close=True), d['shoe'], ow, sh=ell(fx_ + 10 * sd, 6 + fy, 60, 10))
    elif legs == 'sit':
        for q in (-1, 1):
            sd = 1 if f >= 0 else -1; limb(c, q * 28, hip - 10, q * 34 + sd * 60, hip - 6, q * 34 + sd * 62, hip + 100, 48, pc if d['kind'] not in ('gown',) else SK[d['skin']], ow); shape(c, path(('M', q * 34 + sd * 36, hip + 122), ('Q', q * 34 + sd * 36, hip + 90, q * 34 + sd * 66, hip + 90), ('Q', q * 34 + sd * 100, hip + 98, q * 34 + sd * 108, hip + 122), close=True), d['shoe'], ow)
    ty = hip - h + br * .5; f2 = f
    # far arm / near arm
    def arm(side):
        q = -1 if side == 'l' else 1; sx, sy = q * (w * .8), ty + 26; hx, hy = po[side]; hx *= 1.04 if not kid else .84; hy = hy * (1.17 if hy > 60 else 1) * (1 if not kid else .8); hy += br * .8 + math.sin(t * 2.3 + q + seed * 5) * 3 * energy
        if talk and energy and po.get(side + 'a') and pose in ('talk', 'talk2', 'shrug'): hy -= talk[0] * 16; hx += q * talk[0] * 7
        l1, l2 = (108, 104) if not kid else (82, 78); bend = 1 if (abs(hx) > 115 and hx * q > 0) or hy < 10 else -1; bend *= q
        ex, ey, tx, tyy = ik(sx, sy, hx, ty + hy, l1, l2, bend)
        limb(c, sx, sy, ex, ey, tx, tyy, 48 if not kid else 42, d['sleeve'], ow, 1); ang = math.degrees(math.atan2(tyy - ey, tx - ex)) - 90
        if po.get(side + 'a') is not None and po.get(side + 'a') != 0: ang = lerp(ang, po[side + 'a'], .55) if abs(ang - po[side + 'a']) < 180 else ang
        cu = math.radians(ang + 90); c.drawLine(tx - math.sin(cu) * 15, tyy + math.cos(cu) * 15, tx + math.sin(cu) * 15, tyy - math.cos(cu) * 15, P(INK, 20 + ow)); c.drawLine(tx - math.sin(cu) * 15, tyy + math.cos(cu) * 15, tx + math.sin(cu) * 15, tyy - math.cos(cu) * 15, P(mix(d['sleeve'], d['top'], .5) if d['kind'] == 'jacket' else mix(d['sleeve'], '#ffffff', .25), 20))
        hx2, hy2 = tx + math.cos(cu) * 24, tyy + math.sin(cu) * 24; H_ = hold if side == 'r' else holdl
        if H_ and H_[1] == 'behind': c.save(); c.translate(hx2, hy2); H_[0](c, t); c.restore()
        hand(c, hx2, hy2, ang, .98 if not kid else .86, SK[d['skin']], po.get(side + 'k', 'relax'), -q, ow)
        if H_ and H_[1] == 'front': c.save(); c.translate(hx2, hy2); H_[0](c, t); c.restore()
    over = pose in ('up', 'cover', 'phone', 'think', 'dive', 'look', 'pray', 'wave')
    farm = 'l' if f >= 0 else 'r'; near = 'r' if f >= 0 else 'l'
    if not noarms and not over and pose not in ('heart', 'hold', 'cross', 'belly', 'lap', 'hug', 'reach'): arm(farm)
    hy_ = ty - r * .8 + br * .5
    def hd():
        c.save(); c.translate(f * 8, hy_); nod = (talk[0] * 3 if talk else 0) + math.sin(t * 1.3 + seed * 9) * 1.4 * energy; c.rotate(htilt + nod); c.translate(0, -(talk[0] * 5 if talk else 0)); head(c, d, r, e, t, f, look, talk, seed, ow, back_view, sway=math.sin(t * 1.7 + seed) * 5 - htilt * .6); c.restore()
    if d['style'] == 'long': c.save(); c.translate(f * 8, hy_); c.rotate(htilt); hair_back(c, d, r, f, ow, math.sin(t * 1.7) * 4); c.restore()
    c.save(); c.translate(0, 0); shape(c, rr(-20, ty - 26, 40, 50, 12), mix(SK[d['skin']], '#6a3a8a', .25), ow); c.translate(0, ty); torso(c, d, w, h, ow, 0 if back_view else f); c.restore()
    if not noarms and not over:
        if pose in ('heart', 'hold', 'cross', 'belly', 'lap', 'hug', 'reach'): arm(farm)
        arm(near)
    if over and not noarms and pose in ('phone', 'wave') : arm('l')
    hd_done = False
    if over and not noarms and pose in ('up', 'dive', 'wave'):
        if pose == 'wave': arm('r')
        else: arm('l'); arm('r')
    hd()
    if over and not noarms:
        if pose in ('phone',): arm('r')
        elif pose in ('cover', 'think', 'look', 'pray'): arm('l'); arm('r')
    c.restore()
