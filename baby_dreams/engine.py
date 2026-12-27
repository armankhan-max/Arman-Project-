"""Shot compositor: 3D plate + depth parallax + rigged cartoon layers + light and weather."""
import os, json, math, random; os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"
import numpy as np, cv2, skia
cv2.setNumThreads(1)
from rig import *; import rig, props
W, H, FPS = 1920, 1080, 25; UNIT = .0045
PL = os.environ.get('PLATES', '/tmp/claude-0/s/479561631047/scratchpad/work/pl')
# ambience: multiply rgb for figures, shadow strength/skew, contour stays readable
AMB = dict(park=((1, 1, 1), .34, -.9), street=((1, 1, 1), .34, .8), garden=((1, 1, 1), .34, .8), sky=((1, 1, 1), 0, 0), storm=((.90, .925, 1.0), .3, .4), kitchen=((1, .95, .88), .3, -.3), kitchenN=((.82, .84, .98), .32, -.4),
           pool=((.97, 1, 1), .0, 0), hall=((.93, .92, .99), .34, .3), parents=((.93, .92, .99), .34, .3), roomN=((.90, .91, .99), .34, -.4), roomD=((1, .97, .92), .3, -.4), shed=((1, .955, .915), .4, -.5), dream=((1, .95, .86), .3, .9), none=((1, 1, 1), 0, 0))
GRASSY = {'park', 'street', 'garden', 'storm', 'dream'}
_pc = {}
def read_exr(f):
    c = f[:-3] + 'npy'
    if not os.path.exists(c):
        import OpenEXR
        ch = OpenEXR.File(f).channels(); np.save(c, np.asarray(next(iter(ch.values())).pixels, dtype='float32'))
    return np.load(c)
def plate(name):
    if name not in _pc:
        if len(_pc) > 5: _pc.pop(next(iter(_pc)))
        im = cv2.cvtColor(cv2.imread(f'{PL}/{name}.png'), cv2.COLOR_BGR2RGBA); z = read_exr(f'{PL}/{name}_z_0001.exr'); z = z if z.ndim == 2 else z[..., 0]
        z = np.clip(cv2.resize(z.astype('float32'), (480, 270), interpolation=cv2.INTER_AREA), .2, 300); z = cv2.erode(z, np.ones((5, 5), np.uint8)); z = cv2.GaussianBlur(z, (0, 0), 2.6)
        g = dict(storm=.70, kitchenN=.82, shed=.86).get(name.split('_')[0], .74 if name == 'garden_house' else 1)
        if g != 1: im = np.round(255 * (np.arange(256) / 255.) ** g).astype('uint8')[im]; im[..., 3] = 255
        if name == 'garden_house': f = im[..., :3].astype('float32'); m = f.mean(2, keepdims=True); f = (m + (f - m) * 1.45 - 118) * 1.22 + 128; f *= np.array([1.05, 1., .93], 'float32'); im[..., :3] = np.clip(f, 0, 255).astype('uint8')
        if im.shape[1] != W: im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
        _pc[name] = (im, z, json.load(open(f'{PL}/{name}.json')))
    return _pc[name]
def ground_px(cam, u, d, z=0.):
    """screen position of a point at screen-x fraction u, ground distance d, height z; returns x, y, px per metre"""
    V = np.array(cam['view']); C = np.array(cam['loc']); Rm = V[:3, :3]; f = -Rm[2]; g = np.array([f[0], f[1], 0]); g /= np.linalg.norm(g) + 1e-9; r = Rm[0]
    def pr(p): q = Rm @ (p - C); return W / 2 + cam['f'] * q[0] / -q[2], H / 2 - cam['f'] * q[1] / -q[2], cam['f'] / -q[2]
    p = C + g * d; p[2] = z; s = pr(p)[2]; p = p + r * (u * W / 2 / s); return pr(p)
class A:
    """actor. size: None=stands on the 3D ground at distance d; 'cu','mcu','ms','mw' or a head radius in px = framed by the head."""
    def __init__(s, who, u=0., d=6., pose='stand', mood='normal', yaw=.35, size=None, hy=None, **k): s.__dict__.update(who=who, u=u, d=d, pose=pose, mood=mood, yaw=yaw, size=size, hy=hy, k=k, prop=None)
class Pr:
    """prop. s = scale multiplier; if px is given it is placed in screen space at (x,y) with scale px."""
    def __init__(s, name, u=0., d=6., z=0., s_=1., rot=0., xy=None, px=None, **k): s.__dict__.update(prop=name, u=u, d=d, z=z, s_=s_, rot=rot, xy=xy, px=px, k=k, who=k.get('who'))
SIZES = dict(ecu=(400, .52), cu=(262, .5), mcu=(182, .44), ms=(118, .37), mw=(88, .36))
def val(v, u):
    if isinstance(v, tuple) and v and all(isinstance(x, (int, float)) for x in v):
        n = len(v) - 1; i = min(int(u * n), n - 1); return lerp(v[i], v[i + 1], ease(u * n - i))
    return v(u) if callable(v) else v
def lin(a, b): return lambda u: a + (b - a) * u
def headh(who, pose):
    D = DIM[CAST[who]['kind']]; q = pose_at(pose.split('>')[-1].split('@')[0], 0, D); return D['leg'] + D['tor'] + D['R'] * (.8 if CAST[who]['kind'] != 'baby' else .74) - q['root'][1]
NOSH = ('rope', 'traytop', 'planks', 'beach', 'photo', 'sleeper', 'handprints', 'grassclump', 'castlefloor', 'mudlines', 'blanket')
def tint(mul3, warm=0):
    r, g, b = mul3; return skia.ColorFilters.Matrix([r, 0, 0, 0, 0, 0, g, 0, 0, 0, 0, 0, b, 0, 0, 0, 0, 0, 1, 0])
class Shot:
    def __init__(s, view, items=(), push=.05, pan=(0, 0), focus=(.5, .45), blur=None, shake=0., fx=(), dream=False, dark=0., zoom=1., amb=None, rot=0., flash=0, bright=1.):
        s.__dict__.update(view=view, items=list(items), push=push, pan=pan, focus=focus, blur=blur, shake=shake, fx=fx if isinstance(fx, (list, tuple)) else [fx], dream=dream, dark=dark, zoom=zoom, amb=amb, rot=rot, flash=flash, bright=bright)
BGS = dict(sunburst=('#FFD23F', '#FF9A3C'), blue=('#2A3FA8', '#141B5E'), purple=('#6B3FC4', '#2B1470'), pink=('#FF8FB4', '#D9447A'), green=('#7CCB4E', '#2F8F3A'), night=('#1B2A78', '#0A0F3A'), warm=('#F6B45E', '#B5602F'))
def flat_bg(name, t):
    a, b = BGS[name]; s = skia.Surface(W, H); cv = s.getCanvas(); cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W / 2, H * .45), 1200, [hexc(a), hexc(b)])))
    cv.save(); cv.translate(W / 2, H * .5); cv.rotate(t * 9)
    for i in range(14): cv.rotate(360 / 14); cv.drawPath(poly([(0, 0), (-150, -1500), (150, -1500)]), P(0x18FFFFFF))
    cv.restore(); return s.makeImageSnapshot()
def noise1(t, s): return math.sin(t * 7.3 + s) * .5 + math.sin(t * 12.7 + s * 2.1) * .3 + math.sin(t * 19.1 + s * 3.3) * .2
def render(sh, lt, dur, talk=None, t0=0., cv=None):
    """lt local time in shot; talk = {who: aperture}"""
    u = clamp(lt / max(dur, .01)); t = t0 + lt; surf = skia.Surface(W, H); cv = surf.getCanvas(); talk = talk or {}; props.TALK = talk
    setn = sh.view.split('_')[0]; real = sh.view not in BGS; amb, shs, skew = AMB.get(sh.amb or setn, AMB['none'])
    settle = .035 * math.exp(-lt * 11); z = sh.zoom * (1 + sh.push * (u if sh.push >= 0 else u - 1) + settle); px, py = val(sh.pan[0], u) if isinstance(sh.pan[0], tuple) else sh.pan[0] * (u - .5), val(sh.pan[1], u) if isinstance(sh.pan[1], tuple) else sh.pan[1] * (u - .5)
    px += 5 * math.sin(t * 1.3); py += 3.5 * math.sin(t * 1.7 + 1); shk = val(sh.shake, u)
    if shk: px += shk * noise1(t * 3, 1); py += shk * noise1(t * 3, 5)
    fx, fy = sh.focus[0] * W, sh.focus[1] * H; ds = [val(it.d, 0) for it in sh.items if getattr(it, 'who', None)] or [6.]; d0 = float(min(max(ds, key=lambda q: 1), 9)); cam = None
    fr = [it for it in sh.items if not it.prop and it.size]
    if fr: d0 = 2.6
    zz = min(z, 3)
    zd = math.sqrt(max(zz, .05)); low = sh.view.endswith(('_low', '_up')); rigid = low or sh.view.endswith(('_shed', '_house')); track = not isinstance(sh.pan[0], tuple) and abs(sh.pan[0]) > 150; kl, kh = (0., 0.) if track else (1., 1.) if rigid else (.15, 1.6); dq = 0. if low or sh.view.endswith(('_shed', '_house')) else clamp((1 - 1 / zd) * .6, -.03, .03); dl = min(d0, 4.) * dq   # mostly lens zoom, a little dolly; ground-level views never dolly (grass would smear)
    zd = zz * (1 - dq)
    def S_of(D): return zd * D / max(D - min(dl, D * .3), .1)
    if real:
        im, dep, cam = plate(sh.view); bl = sh.blur if sh.blur is not None else (5 if fr and isinstance(fr[0].size, str) and fr[0].size in ('cu', 'ecu') else 2.4 if fr else 0)
        s_ = (zd * dep / np.maximum(dep - np.minimum(dl, dep * .3), .1)).astype('float32')
        k = .62 if track else np.clip(d0 / dep, kl, kh);   # tracking shot: the runner stays in frame and the whole place slides past
        yy, xx = np.mgrid[0:270, 0:480].astype('float32'); xx = xx * 4 + 1.5; yy = yy * 4 + 1.5
        base = 1.12 if track else 1.05; mx = (fx + (xx - fx - px * k) / (s_ * base)).astype('float32'); my = (fy + (yy - fy - py * k) / (s_ * base)).astype('float32')
        if lt < .001 or not hasattr(sh, '_bl') : sh._bl = cv2.GaussianBlur(im, (0, 0), bl) if bl else im
        bg = cv2.remap(sh._bl, cv2.resize(mx, (W, H)), cv2.resize(my, (W, H)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if sh.bright != 1: bg = np.clip(bg.astype('float32') * [sh.bright] * 1, 0, 255).astype('uint8'); bg[..., 3] = 255
        cv.drawImage(skia.Image.fromarray(bg, skia.ColorType.kRGBA_8888_ColorType), 0, 0)
    else: cv.drawImage(flat_bg(sh.view, t), 0, 0); base = 1.
    def T(x, y, D, k=1.):
        s = S_of(D) * base; kk = clamp(d0 / D, kl, kh); return fx + (x - fx) * s + px * kk, fy + (y - fy) * s + py * kk, s
    back_fx(cv, sh, t, lt, u, dur)
    lay = skia.Paint(ColorFilter=tint(amb)) if amb != (1, 1, 1) else None
    if sh.rot: cv.save(); cv.translate(W / 2, H / 2); cv.rotate(val(sh.rot, u)); cv.translate(-W / 2, -H / 2)
    jobs = []
    for n, it in enumerate(sh.items):
        uu = val(it.u, u); d = val(it.d, u); shadow = shs > 0; k = dict(it.k); zoff = val(k.pop('z', 0) if not it.prop else it.z, u); foot = False
        for q in list(k):
            if q in ('look',): continue
            if isinstance(k[q], tuple) or callable(k[q]) and q != 'hold': k[q] = val(k[q], u)
        rot = val(it.rot, u) if it.prop else k.pop('rot', 0); ty = k.pop('ty', 0); fl = k.pop('flip', 1); ink_a = k.pop('alpha', 1)
        if not it.prop and it.size:
            Rp, hy = SIZES[it.size] if isinstance(it.size, str) else (it.size, .42); hy = it.hy if it.hy is not None else hy; hy = val(hy, u); s = Rp / DIM[CAST[it.who]['kind']]['R']; x = W / 2 + uu * W / 2; y = hy * H + headh(it.who, it.pose) * s; shadow = False; x, y, ss = T(x, y, d0); s *= ss
        elif it.prop and it.xy is not None:
            X = val(it.xy[0], u) if not isinstance(it.xy[0], (int, float)) else it.xy[0]; Y = val(it.xy[1], u) if not isinstance(it.xy[1], (int, float)) else it.xy[1]; x, y, ss = T(X * W, Y * H, d0); s = val(it.px, u) * ss; shadow = False
        elif cam is None: s = 1.6 * 6 / d; x, y = W / 2 + uu * W / 2, H * .86 - zoff / UNIT * s; x, y, ss = T(x, y, d); s *= ss
        else:
            x, y, sm = ground_px(cam, uu, d, 0); x, y, ss = T(x, y, d); s = sm * UNIT * ss; gy = y; y -= zoff / UNIT * s; foot = zoff < .05
        s *= val(it.s_, u) if it.prop else val(k.pop('s_', 1), u)
        def draw(c, it=it, s=s, fl=fl, rot=rot, k=k):
            c.save(); c.scale(s * fl, s)
            if rot: c.rotate(rot) if it.prop else (c.translate(0, -150), c.rotate(rot), c.translate(0, 150))
            if it.prop:
                kk = dict(k)
                if it.who and it.prop in ('stroller', 'highchair', 'crib', 'mower') : kk['talk'] = talk.get(it.who); kk.setdefault('lt', lt); kk.setdefault('dur', dur)
                if it.prop == 'sleeper' and it.who in talk: kk['talk'] = talk[it.who]
                props.REG[it.prop](c, t, **kk)
            else: figure(c, it.who, t, it.pose, it.mood, val(it.yaw, u), talk=talk.get(it.who), lt=lt, dur=dur, **k)
            c.restore()
        jobs.append((it, x, y, s, draw, zoff, shadow, gy if (it.size is None if not it.prop else it.xy is None) and cam is not None else y, ty, ink_a, foot))
    # cast shadows: every figure flattened onto the floor, drawn small and soft in one pass
    if shs and cam is not None:
        q = .2; ss_ = skia.Surface(int(W * q), int(H * q)); sc = ss_.getCanvas(); sc.scale(q, q); any_ = False
        for it, x, y, s, draw, zoff, shadow, gy, ty, ink_a, foot in jobs:
            if not shadow or s > 2.4 or it.prop in NOSH: continue
            any_ = True; a = 1 if zoff < .1 else max(.25, 1 - zoff * .16); sc.save(); lift = max(0., zoff / UNIT * s * .25); sc.translate(x + skew * lift, gy + lift * .1)
            m = skia.Matrix(); m.setAll(1, -skew * .9, 0, 0, .22, 0, 0, 0, 1); sc.concat(m); lp = skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(22, 6, 60, 255), skia.BlendMode.kSrcIn)); lp.setAlphaf(a); sc.saveLayer(None, lp); draw(sc); sc.restore(); sc.restore()
        if any_:
            sa = cv2.GaussianBlur(ss_.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., 3], (0, 0), 1.5); o = np.zeros(sa.shape + (4,), 'uint8'); o[..., 0] = 22; o[..., 1] = 6; o[..., 2] = 60; o[..., 3] = (sa * shs).astype('uint8')
            cv.drawImageRect(skia.Image.fromarray(o, skia.ColorType.kRGBA_8888_ColorType), skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear))
    for it, x, y, s, draw, zoff, shadow, gy, ty, ink_a, foot in jobs:
        cv.save(); cv.translate(x, y + ty)
        if lay or ink_a != 1:
            p = skia.Paint(ColorFilter=tint(amb)); p.setAlphaf(ink_a); cv.saveLayer(None, p); draw(cv); cv.restore()
        else: draw(cv)
        cv.restore()
        if foot and setn in GRASSY and cam is not None and s < 2.2 and it.prop not in ('rope', 'handprints', 'grassclump', 'realduck') and 'low' not in sh.view + '':
            cv.save(); cv.translate(x, y + 5 * s); cv.scale(s, s)
            if lay: cv.saveLayer(None, lay)
            c_ = ('#2F9A2C', '#43B03A', '#5CC43F') if setn != 'storm' else ('#1F5A34', '#2A6E3E', '#38824A'); props.grassclump(cv, t, 22 if not it.prop else 34, 62 if not it.prop else 125, c_, 24)
            if lay: cv.restore()
            cv.restore()
    if sh.rot: cv.restore()
    front_fx(cv, sh, t, lt, u, dur); return finish(surf, sh, t, lt, u, setn)
def back_fx(cv, sh, t, lt, u, dur):
    for f in sh.fx:
        if f == 'wind':
            for i in range(9): y = 90 + i * 100; x = ((t * (1500 + i * 130) + i * 577) % 3200) - 700; cv.drawLine(x, y, x + 330, y - 8, P(0x55FFFFFF, 5))
def front_fx(cv, sh, t, lt, u, dur):
    r = random.Random(11)
    for f in sh.fx:
        if f == 'speed':
            for i in range(26):
                y = r.uniform(0, H); L = r.uniform(180, 620); x = W + 700 - ((t * r.uniform(3600, 5600) + r.uniform(0, 3000)) % 3700)
                if 330 < y < 760 and i % 3: continue
                cv.drawLine(x, y, x + L, y, P(0xFFFFFFFF, r.uniform(3, 9), .5))
        elif f == 'zoomlines':
            for i in range(44): a = r.uniform(0, 6.283); q = 640 + 120 * r.random() + 50 * math.sin(t * 40 + i); x, y = W / 2 + math.cos(a) * q * 1.35, H / 2 + math.sin(a) * q * .9; w = r.uniform(.006, .022); X = 2200; cv.drawPath(poly([(x, y), (W / 2 + math.cos(a - w) * X, H / 2 + math.sin(a - w) * X), (W / 2 + math.cos(a + w) * X, H / 2 + math.sin(a + w) * X)]), P(0xFFFFFFFF, 0, .75))
        elif f == 'rain':
            for i in range(150): q = r.uniform(.5, 1.3); x = (r.uniform(0, 2300) - t * 420 * q) % 2300 - 150; y = (r.uniform(0, 1300) + t * 2300 * q) % 1300 - 120; cv.drawLine(x, y, x - 13 * q, y + 62 * q, P(0xFFBFD4FF, 2.6 * q, .42))
            for i in range(16): uu = (t * 2.4 + i * .37) % 1; x = r.uniform(0, W); y = r.uniform(H * .68, H); cv.drawOval(skia.Rect.MakeLTRB(x - 26 * uu, y - 7 * uu, x + 26 * uu, y + 7 * uu), P(0xFFBFD4FF, 2.5, .6 * (1 - uu)))
        elif f == 'confetti': cv.save(); cv.translate(W / 2, H / 2); props.confetti(cv, t); cv.restore()
        elif f == 'dust':
            for i in range(60): x = (r.uniform(0, W) + 26 * math.sin(t * .5 + i)) ; y = (r.uniform(0, H) - t * r.uniform(8, 28)) % H; cv.drawCircle(x, y, r.uniform(1.5, 4), P(0xFFFFE2A8, 0, .25 + .35 * abs(math.sin(t + i))))
        elif f == 'petals':
            for i in range(34): x = (r.uniform(0, W + 200) + t * r.uniform(50, 130)) % (W + 200) - 100; y = (r.uniform(0, H) + t * r.uniform(18, 50)) % H; cv.save(); cv.translate(x, y); cv.rotate(t * 70 + i * 50); cv.drawOval(skia.Rect.MakeLTRB(-10, -5, 10, 5), P(r.choice(['#FFFFFF', '#FFD9E6', '#FFF0B8']), 0, .85)); cv.restore()
        elif f == 'puff':
            q = clamp(lt / .5)
            for i in range(12): a = i * .5236; cv.drawCircle(W / 2 + math.cos(a) * 520 * back(q), H * .72 + math.sin(a) * 190 * q, 74 * (1 - q) + 2, P(0xFFFFFFFF, 0, .85 * (1 - q)))
        elif f == 'hearts':
            for i in range(9): q = (t * .45 + i / 9) % 1; cv.save(); cv.translate(W * (.2 + .6 * r.random()) + 30 * math.sin(t * 2 + i), H * (.95 - q * .8)); cv.scale(.5 + .5 * r.random(), .5 + .3 * r.random()); cv.saveLayerAlphaf(None, min(1, 2.4 * (1 - q))) if hasattr(cv, 'saveLayerAlphaf') else cv.save(); props.heart(cv, t); cv.restore(); cv.restore()
        elif f == 'sparkle':
            for i in range(26): q = (t * .8 + r.random()) % 1; star(cv, r.uniform(80, W - 80), r.uniform(60, H - 60), 15 * math.sin(q * math.pi) + .1, 0xFFFFF6C8)
        elif f == 'splash': cv.save(); cv.translate(W / 2, H * .72); cv.scale(2, 2); props.splash(cv, t, g=min(1, lt / .7)); cv.restore()
        elif f == 'mist': 
            cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, H), (0, H * .35)], [0xCCFFF4DC, 0x00FFF4DC])))
def finish(surf, sh, t, lt, u, setn):
    cv = surf.getCanvas(); night = setn in ('storm', 'hall', 'parents', 'roomN', 'kitchenN', 'shed', 'night')
    if 'lightning' in sh.fx:
        q = max(0, math.exp(-max(0, lt - .12) * 7) * (lt > .12)) + .7 * math.exp(-max(0, lt - .42) * 9) * (lt > .42); cv.drawColor(skia.Color(205, 215, 255, int(min(.8, q) * 200)), skia.BlendMode.kScreen)
    if not night and setn in ('park', 'street', 'garden', 'dream', 'roomD'):
        cv.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W * .86, -60), 1250, [0x4AFFEFB8, 0x00FFEFB8]), BlendMode=skia.BlendMode.kScreen))
    v = skia.GradientShader.MakeRadial((W / 2, H / 2), 1230, [0x00000000, 0x00000000, skia.Color(14, 4, 46, 150 if night else 84)], [0, .55, 1]); cv.drawPaint(skia.Paint(Shader=v))
    if sh.dream:   # soft cloud frame: we are inside somebody's dream
        p = skia.Path(); n = 22
        for i in range(n): a = i * 2 * math.pi / n; r = 1 + .035 * math.sin(t * 2 + i * 1.9); x, y = W / 2 + math.cos(a) * 960 * r, H / 2 + math.sin(a) * 555 * r; p.addCircle(x, y, 120 + 22 * math.sin(i * 2.7))
        cv.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(7, 7))); q = skia.Path().addRect(skia.Rect.MakeLTRB(-300, -300, W + 300, H + 300)); hole = skia.Path().addOval(skia.Rect.MakeLTRB(-10, -30, W + 10, H + 30)); cv.drawPath(skia.Op(q, hole, skia.PathOp.kDifference_PathOp), P('#F3EEFF')); cv.drawPath(p, P('#F3EEFF')); cv.restore()
    if sh.flash: cv.drawColor(skia.Color(255, 255, 255, int(255 * val(sh.flash, 0) * math.exp(-lt * 12))))
    if sh.dark: cv.drawColor(skia.Color(6, 3, 24, int(255 * clamp(val(sh.dark, u)))))
    return surf
def save(sh, lt, dur, f, talk=None): render(sh, lt, dur, talk, t0=3.).makeImageSnapshot().save(f, skia.kPNG if f.endswith('png') else skia.kJPEG, 92)
