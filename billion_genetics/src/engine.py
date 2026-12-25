"""Shot engine: 3D set + 2D cel characters + light matching + camera + lip-sync."""
from props import *
import numpy as np, functools
from script import L as LINES
OV = 1.1
TL = json.load(open(HERE + '/tl.json')) if os.path.exists(HERE + '/tl.json') else None
if TL is None:
    TL = []; T_ = 0.6
    for l in LINES: d = max(.7, len(l['tts']) / 15.5); TL.append(dict(id=l['id'], spk=l['spk'], a=T_, b=T_ + d, sec=l['sec'])); T_ += d + l['gap']
IDX = {l['id']: i for i, l in enumerate(TL)}
TOTAL = TL[-1]['b'] + 2.6
VOX = np.load(HERE + '/vis.npy') if os.path.exists(HERE + '/vis.npy') else None  # 24 Hz: open, round
FPS = 24
WHO = dict(G=('gabriel', 'gabpj', 'gab44', 'gab44pj', 'gabgown'), T=('gabteen',), K=('gabkid', 'gabswim'), P=('marcel', 'marcelold'), M=('helene',), D=('diallo',), C=('camille',), L=('lina',), A=('linaA',), O=('officiel',), R=('radio',), F=('mere',))
# multiply colour for characters, light colour, light side (-1 left / 1 right), strength
LIT = dict(kitchen=('#fff4e4', '#ffd48a', -1, .3), kitchen_night=('#ecd8e8', '#ffc078', 1, .32), bedroom=('#b4bcf0', '#a8c4ff', 1, .34), bedroom_dawn=('#f8d4c4', '#ffcf98', 1, .35), maternity=('#fff2e0', '#ffe0a0', -1, .35), garden=('#fffaf0', '#fff0b0', -1, .3), garden_broken=('#fffaf0', '#fff0b0', -1, .3), garden_spring=('#fff4f0', '#ffe8c8', -1, .35),
  cabinet=('#fff4e2', '#ffe8b0', -1, .3), pool=('#f8fcff', '#fff4c0', -1, .3), reef=('#a4d8f8', '#b8f4ff', -1, .36), mountain=('#fffaf0', '#fff0b0', -1, .3), mountain_finish=('#fffaf0', '#fff0b0', -1, .3), locker=('#ccd6f4', '#e4f0ff', -1, .3), salon=('#f8d6c0', '#ffcc88', 1, .34), salon_day=('#fff0dc', '#ffe0a0', -1, .35),
  hospital=('#b0c4f0', '#a8d8ff', -1, .36), hospital_kid=('#ccc8ee', '#ffd0a0', 1, .36), hospital_dawn=('#ffe0cc', '#ffd8a0', 1, .45), corridor=('#dcecf4', '#f4ffff', 1, .24), surgery=('#d0ecec', '#f0ffff', -1, .35), nightroad=('#a0aae4', '#ffe0a0', 1, .34), lab=('#ccd6fa', '#c0e4ff', 1, .3), restaurant=('#fcd8c0', '#ffd090', -1, .32),
  snow=('#dce0ff', '#ffd8b8', -1, .4), scotland=('#f4f6fc', '#fff4d8', -1, .3), colombia=('#ffdcb4', '#ffc870', -1, .45), street=('#fff8ee', '#ffecb8', -1, .3), sea=('#fff8ee', '#fff0b8', -1, .3), bathroom=('#ffe8d4', '#ffd8a0', -1, .4), bathroom_late=('#b0b8ea', '#a8c4ff', -1, .36), dark=('#b4b0e4', '#a8b4ff', 1, .36), sci=('#ffffff', '#fff0c0', -1, .15))
@functools.lru_cache(maxsize=14)
def bgimg(name, bl):
    for d in ('bgf', 'bg', 'pv'):
        p = f'{HERE}/{d}/{name}.png' if d != 'bgf' else f'{HERE}/bgf/{name}.jpg'
        if os.path.exists(p): break
    im = skia.Image.open(p); 
    if d == 'pv' or bl: 
        k = 1 if not bl else .5; w, h = int(W * OV * k), int(H * OV * k); s = skia.Surface(w, h); pt = skia.Paint()
        if bl: pt.setImageFilter(skia.ImageFilters.Blur(bl * k, bl * k, skia.TileMode.kClamp))
        cv = s.getCanvas(); cv.scale(w / im.width(), h / im.height())
        if bl: pt.setImageFilter(skia.ImageFilters.Blur(bl * k * im.width() / w, bl * k * im.width() / w, skia.TileMode.kClamp))
        cv.drawImage(im, 0, 0, skia.SamplingOptions(skia.CubicResampler.Mitchell()), pt); im = s.makeImageSnapshot()
    return im.makeRasterImage()
def seq(v, u):
    """'a>b@.5>c@.8' -> (a, b, blend)"""
    if not isinstance(v, str) or '>' not in v: return v, v, 0.
    parts = v.split('>'); cur = parts[0]; t0 = -9
    for p in parts[1:]:
        n, w = p.split('@'); w = float(w)
        if u < w: return cur, cur, 0.
        if u < w + .14: return cur, n, smooth((u - w) / .14)
        cur = n
    return cur, cur, 0.
class Ctx: pass
SHOTS = []
def ch(who, x, y=1000, s=1., pose='idle', emo='neutral', f=.3, hy=None, **k): return dict(who=who, x=x, y=y, s=s, pose=pose, emo=emo, f=f, hy=hy, **k)
def S(id, w, bg, *chars, **k): SHOTS.append(dict(id=id, w=w, bg=bg, chars=chars, **k))
def finalize():
    by = {}
    for s in SHOTS: by.setdefault(s['id'], []).append(s)
    miss = [l['id'] for l in TL if l['id'] not in by]
    if miss: print('MISSING', miss)
    out = []
    for i, l in enumerate(TL):
        a = l['a'] - (.12 if i else l['a']); b = TL[i + 1]['a'] - .12 if i + 1 < len(TL) else TOTAL; q = by.get(l['id'], []); tw = sum(s['w'] for s in q) or 1; t = a
        for s in q: s['a'] = t; t += (b - a) * s['w'] / tw; s['b'] = t; s['line'] = i; out.append(s)
    return out
def talkof(who, T):
    i = getattr(talkof, 'i', 0)
    for l in TL:
        if l['a'] - .02 <= T <= l['b'] + .05:
            if who in WHO.get(l['spk'], ()):
                if VOX is not None: k = min(int(T * FPS), len(VOX) - 1); return (float(VOX[k][0]), float(VOX[k][1]))
                return (abs(math.sin(T * 13)) * .8, .5 + .5 * math.sin(T * 5))
            return None
def lv(v, u): return lerp(v[0], v[1], u) if isinstance(v, (tuple, list)) else v
def drawchars(c, sh, x, lit):
    mul, lc, side, st = lit
    m = rgb(mul); cf = skia.ColorFilters.Matrix([m[0] / 255, 0, 0, 0, 0, 0, m[1] / 255, 0, 0, 0, 0, 0, m[2] / 255, 0, 0, 0, 0, 0, 1, 0]); p = skia.Paint(ColorFilter=cf); c.saveLayer(None, p)
    if sh.get('mid'): sh['mid'](c, x)
    for d in sh['chars']:
        if callable(d): d(c, x); continue
        u = smooth(x.u) if not d.get('lin') else x.u; t = x.T; s = lv(d['s'], u); X = lv(d['x'], u); y = d['y']
        y = lv(y, u) if d['hy'] is None else lv(d['hy'], u) + headh(d['who'], d.get('legs') == 'sit') * s
        ea, eb, k = seq(d['emo'], x.u); pa, pb, k2 = seq(d['pose'], x.u); f = d['f']
        if isinstance(f, str): fa, fb, k3 = seq(f, x.u); f = lerp(float(fa), float(fb), k3)
        else: f = lv(f, u)
        kw = {q: d[q] for q in ('look', 'legs', 'tilt', 'htilt', 'hold', 'holdl', 'back_view', 'energy', 'noarms', 'shadow', 'walk') if q in d}
        if isinstance(kw.get('look'), str): q = kw['look']; la, lb, lk = seq(q, x.u); pp = lambda z: tuple(float(v) for v in z.split(',')); la, lb = pp(la), pp(lb); kw['look'] = (lerp(la[0], lb[0], lk), lerp(la[1], lb[1], lk))
        elif 'look' not in kw: kw['look'] = (f * 1.1 + .12 * math.sin(t * .7), .08 * math.sin(t * .9))
        for q in ('tilt', 'htilt', 'walk'):
            if q in kw: kw[q] = lv(kw[q], u)
        tk = talkof(d['who'], t) if not d.get('mute') else None
        em = emix(ea, eb, k)
        if 'phone' in d.get('pose', '') and 'hold' not in kw: kw['hold'] = (lambda cc, tt: phone(cc, tt), 'behind')
        if d.get('a', 1) != 1: c.saveLayerAlpha(None, int(255 * clamp(lv(d['a'], u))))
        c.save(); rot = d.get('rot', 0)
        if d.get('flip', any(q in d['pose'] for q in ('hug', 'reach', 'give', 'point')) and f < 0): c.translate(X, 0); c.scale(-1, 1); c.translate(-X, 0); f = -f; kw['look'] = (-kw['look'][0], kw['look'][1])
        if rot: r_ = lv(rot, u); hh = headh(d['who']) * s * .55; c.translate(X, y - hh); c.rotate(r_); c.translate(-X, -(y - hh))
        char(c, d['who'], X, y, s, pmix(pa, pb, k2) if k2 else pa, em, t, f, talk=tk, **kw); c.restore()
        if d.get('a', 1) != 1: c.restore()
    if sh.get('front'): sh['front'](c, x)
    # scene light painted on the characters only
    q = skia.Paint(Shader=lin(0 if side < 0 else W, 100, W if side < 0 else 0, 900, [C(lc, st), C(lc, 0), C('#2a1a6a', st * .7)], [0, .5, 1])); q.setBlendMode(skia.BlendMode.kSrcATop); c.drawRect(skia.Rect(-600, -600, W + 600, H + 600), q); c.restore()
@functools.lru_cache(maxsize=2)
def vig():
    return skia.Paint(Shader=rad(W / 2, H * .48, W * .68, [C('#140a30', 0), C('#140a30', 0), C('#140a30', .5)], [0, .55, 1]))
def drawshot(c, sh, T):
    x = Ctx(); x.T = T; x.t = T - sh['a']; x.d = sh['b'] - sh['a']; x.u = clamp(x.t / max(x.d, .01)); x.sh = sh
    c0 = sh.get('cam', (1.0, W / 2, H / 2)); c1 = sh.get('cam1') or (c0[0] * 1.06, c0[1], c0[2]); e = smooth(x.u) * .55 + x.u * .45; z, cx, cy = (lerp(a, b, e) for a, b in zip(c0, c1)); sk = sh.get('shake', 0) * (1 if not sh.get('shd') else math.exp(-x.t * sh['shd']))
    cx += 5 * math.sin(T * .6) + sk * 14 * math.sin(T * 47); cy += 3 * math.sin(T * .8 + 1) + sk * 14 * math.cos(T * 53)
    c.save(); bg = sh['bg']
    if callable(bg): c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy); bg(c, x); c.restore(); lit = LIT[sh.get('lit', 'sci')]
    else:
        im = bgimg(bg, sh.get('blur', 0)); bz = 1 + (z - 1) * sh.get('par', .72); k = W * OV / im.width(); c.save(); c.translate(W / 2 + sh.get('bx', 0) + (sh.get('bxv', 0) * x.t), H / 2 + sh.get('by', 0)); s_ = bz * k * sh.get('bs', 1.)
        c.scale(s_, s_); c.translate(-im.width() / 2 - (cx - W / 2) * .72 / k, -im.height() / 2 - (cy - H / 2) * .72 / k); c.drawImage(im, 0, 0, skia.SamplingOptions(skia.CubicResampler.Mitchell()) if not sh.get('blur') else skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore(); n = bg.rsplit('_', 1)[0]; lit = LIT[sh.get('lit', n)]
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    if sh.get('pre'): sh['pre'](c, x)
    drawchars(c, sh, x, lit)
    if sh.get('fx'): sh['fx'](c, x)
    c.restore()
    if sh.get('over'): sh['over'](c, x)
    # finishing: light leak, vignette
    q = skia.Paint(Shader=lin(0 if lit[2] < 0 else W, 0, W / 2, H, [C(lit[1], .16), C(lit[1], 0)])); q.setBlendMode(skia.BlendMode.kScreen); c.drawRect(skia.Rect(0, 0, W, H), q)
    if sh.get('dust', not callable(bg)): dust(c, T, 20, lit[1], .3)
    if sh.get('tint'): col, a = sh['tint']; c.drawRect(skia.Rect(0, 0, W, H), P(col, a=lv(a, x.u)))
    c.drawRect(skia.Rect(0, 0, W, H), vig())
    fi, fo = sh.get('fin', 0), sh.get('fout', 0); k = max(1 - x.t / fi if fi else 0, 1 - (x.d - x.t) / fo if fo else 0)
    if k > 0: c.drawRect(skia.Rect(0, 0, W, H), P(sh.get('fcol', '#0a0618'), a=smooth(k)))
    if sh.get('flash') and x.t < .35: c.drawRect(skia.Rect(0, 0, W, H), P('#fffbe8', a=(1 - x.t / .35) * sh['flash']))
FIN = None
def frame(c, T):
    global FIN
    if FIN is None: import shots; FIN = finalize()
    c.clear(skia.ColorBLACK); i = next((i for i, s in enumerate(FIN) if s['a'] <= T < s['b']), len(FIN) - 1); s = FIN[i]
    xf = s.get('xf', 0)
    if xf and i and T - s['a'] < xf:
        drawshot(c, FIN[i - 1], min(T, FIN[i - 1]['b'] + xf)); c.saveLayerAlpha(None, int(255 * smooth((T - s['a']) / xf))); drawshot(c, s, T); c.restore()
    else: drawshot(c, s, T)
