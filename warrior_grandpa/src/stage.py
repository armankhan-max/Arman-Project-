"""Shot engine: timeline from the voice-over, camera, lighting per set, actor state interpolation."""
import skia as sk, json, os, random, functools, numpy as np
from math import *
import rig as r, props as p
from rig import clamp, lerp, ease, back, outq
W_ = os.environ.get('WORK', '.'); FPS = 25

# ---------------------------------------------------------------- lighting / grade of each set
#  tint: multiply on characters; lx: side the light comes from; sh: cel shadow strength; rim; shc: shadow colour; ov: overlay list
E = lambda tint=(1, 1, 1), lx=1, sh=0, rim=0, shc=0xFFC4A2CC, ov=(), dust=0: dict(tint=tint, lx=lx, sh=sh, rim=rim, shc=shc, ov=ov, dust=dust)
LAMP = ('lamp', 960, -40, 'ffcf7a', .5); DAY = E((1.0, .99, .95), -1, .5, .5, ov=(('sun', -60, -120, 'fff0c0', .42),)); DAYF = E((1.0, .99, .95), -1, 0, 0, ov=(('sun', -60, -120, 'fff0c0', .3),))
SUNS = E((1.06, .9, .8), 1, .85, 1, 0xFFB58BC4, ov=(('sun', 1960, 60, 'ff9a4a', .6),), dust=.6); NIGHT = E((.62, .68, .98), 1, .75, .8, 0xFF8E82C4); WARM = E((1.03, .97, .88), 1, .6, .5, ov=(('lamp', 960, -60, 'ffc97a', .42),), dust=.5)
ENV = {'hosp': E((.98, 1, .97), 1, .5, .4, ov=(('lamp', 960, -120, 'fff0c8', .35),)), 'yard': DAY, 'yard_low': DAY, 'yard_cu': DAY, 'yard_cu2': DAYF, 'yard_fall': SUNS, 'yard_winter': E((.96, .98, 1.02), -1, .3, .4), 'valley': SUNS, 'patch': DAYF, 'patch_cu': DAY, 'patch_morn': E((1.05, .97, .86), -1, .7, .8, ov=(('sun', -60, 0, 'ffca7a', .5),), dust=.4), 'patch_night': NIGHT, 'farm_night': NIGHT, 'farm_storm': E((.62, .7, .86), 1, .8, .5, 0xFF7F86B4), 'farm_dawn': E((1.08, .95, .8), 1, .7, 1, ov=(('sun', 1900, 100, 'ffb860', .6),), dust=.6), 'hillroad': SUNS,
       'kitchen': WARM, 'kit_stove': WARM, 'kit_cu': WARM, 'kit_cu2': WARM, 'kit_table': WARM, 'bed': E((.6, .66, .98), 1, .85, .9, 0xFF7E76C0, ov=(('shaft', 1180, 0, '8fa8ff', .22),)), 'living': E((1.06, .92, .8), -1, .8, .8, ov=(('lamp', 480, 760, 'ff9a40', .42),), dust=.5), 'laundry': E((1.02, .99, .9), -1, .4, .4, ov=(('sun', -60, 0, 'ffe9b0', .3),)), 'barn': E((.86, .8, .86), -1, .85, .8, 0xFF9A80B8, ov=(('lamp', 300, 160, 'ffb050', .4),)), 'barn_dawn': E((1.08, .96, .82), 1, .7, 1, ov=(('shaft', 980, 0, 'ffcf80', .4),), dust=1),
       'gym': E((1.02, 1, .95), -1, .0, .0, ov=(('shaft', 300, 0, 'fff0c8', .22),), dust=.4), 'gym_cu': E((1.02, 1, .95), -1, .5, .5), 'gym_cu2': E((1.02, 1, .95), -1, .5, .5), 'gym_hoop': E(), 'hall': E((1.0, 1, .97), 1, 0, 0), 'hall_cu': E((1.0, 1, .97), 1, .45, .3), 'armory': E((1.05, .88, .74), 1, .85, 1, 0xFF9F7DB0, ov=(('shaft', 960, 0, 'ffd48a', .32),), dust=1), 'ridge': E((.66, .7, .98), -1, .8, 1, 0xFF7F78BE),
       'fair': DAYF, 'fair_cu': DAY, 'fair_cu2': DAY, 'fair_sun': SUNS, 'street': SUNS, 'fair_night': E((.95, .82, .86), 1, .8, .8, 0xFF9A80C0, dust=.3), 'snow': E((.98, 1, 1.03), -1, .35, .4)}


def env(bg):
    if bg in ENV: return ENV[bg]
    c = [k for k in ENV if bg.startswith(k)]; return ENV[max(c, key=len)] if c else E()


@functools.lru_cache(16)
def bgimg(name):
    from PIL import Image, ImageEnhance
    fg = name.endswith('_fg'); im = Image.open(f'{W_}/bg/{name}.{"png" if fg else "jpg"}')
    a = im.split()[-1] if fg else None; im = im.convert('RGB'); im = ImageEnhance.Color(im).enhance(1.28); im = ImageEnhance.Contrast(im).enhance(1.05)
    if fg: im.putalpha(a)
    im = im.convert('RGBA').resize((2112, 1188), Image.LANCZOS); return sk.Image.fromarray(np.array(im), colorType=sk.kRGBA_8888_ColorType)


# ---------------------------------------------------------------- timeline
class Line: pass
LINES, ORDER, TOTAL = {}, [], 0
SPK = []; AMP = AMPS = WID = None


def load(words=f'{W_}/words.json', amp=f'{W_}/amp.npy'):
    """words.json: [{id,who,em,text,start,dur,words:[[s,e,w]..]}]"""
    global TOTAL, AMP, WID, AMPS
    for o in json.load(open(words))['lines']:
        l = Line(); l.__dict__.update(o); LINES[l.id] = l; ORDER.append(l)
    TOTAL = json.load(open(words))['total']; a = np.load(amp); AMP, WID = a[0], a[1]; AMPS = np.convolve(AMP, np.hanning(17) / np.hanning(17).sum(), 'same')


def nrm(w): return ''.join(c for c in w.lower() if c.isalnum())
def wt(lid, word):
    """absolute time of a word in a line; 'word2' = 2nd occurrence; 'end' = end of line; '+0.4' = offset"""
    l = LINES[lid]
    if word is None or word == '': return l.start
    if isinstance(word, (int, float)): return l.start + word
    if word == 'end': return l.start + l.dur
    n = 1; k = word
    if k[-1].isdigit() and not k[:-1].isdigit(): n = int(k[-1]); k = k[:-1]
    c = 0
    for s, e, w in l.words:
        if nrm(w) == nrm(k): c += 1
        if nrm(w) == nrm(k) and c == n: return l.start + s
    raise KeyError(f'{word!r} not in {lid}: {l.text}')


SHOTS = []
def S(lid, word, bg, A, cam=None, fx=None, sh=None, shake=(), env_=None, tint=None, fade=0, over=None, cut=None):
    SHOTS.append(dict(line=lid, word=word, bg=bg, A=A, cam=cam, fx=fx, sh=sh, shake=shake, env=env_, tint=tint, fade=fade, over=over))


def compile_():
    ts = [wt(s['line'], s['word']) for s in SHOTS]; ts[0] = 0
    for i, s in enumerate(SHOTS):
        s['t0'] = ts[i]; s['t1'] = ts[i + 1] if i + 1 < len(SHOTS) else TOTAL
        if s['t1'] - s['t0'] < .3: print('SHORT', i, s['line'], s['word'], round(s['t1'] - s['t0'], 2))
        for a in s['A']:
            if isinstance(a, dict):
                ks = [(resolve(k[0], s), k[1]) for k in a['keys']]; a['K'] = sorted(ks, key=lambda q: q[0])
        s['shk'] = [(resolve(q[0], s), q[1], q[2]) for q in s['shake']]
    # start each shot slightly before its line so cuts lead the voice
    for i, s in enumerate(SHOTS):
        if i and s['word'] is None: d = min(.12, (s['t0'] - SHOTS[i - 1]['t0']) * .2); s['t0'] -= d; SHOTS[i - 1]['t1'] = s['t0']; [None for _ in ()]


def resolve(k, s):
    if isinstance(k, str):
        off = 0
        if '+' in k: k, o = k.split('+'); off = float(o)
        elif '-' in k: k, o = k.split('-'); off = -float(o)
        lid, w = (k.split(':') if ':' in k else (s['line'], k)); return wt(lid, w or None) - s['t0'] + off
    return k


def T_(k, s=None):  # time inside the current shot of a word (for props)
    return resolve(k, s or CUR)


CUR = None
ROLE = {'kid3': 'kid', 'kid6': 'kid', 'kid9': 'kid', 'baby': '-'}


def spk(t):
    for l in ORDER:
        if l.start <= t < l.start + l.dur: return l
    return None


# ---------------------------------------------------------------- actors
NUM = ['x', 'y', 's', 'yaw', 'pitch', 'gx', 'gy', 'rot', 'dirt', 'jx', 'jy']
def a(who, x, y=None, s=1, hy=None, d=1, pose='stand', mood='neutral', yaw=25, keys=(), hold=None, holdf=None, hat=0, walk=0, wphase=0, D=None, shadow=1, talk=None, role=None, **k):
    D = r.dress(who, **(D or {}));
    if hy is not None: y = hy + s * (D['L'] + D['T'] + 78)
    b = dict(x=x, y=y, s=s, yaw=yaw, pitch=k.pop('pitch', 0), gx=k.pop('gx', 0), gy=k.pop('gy', 0), rot=k.pop('rot', 0), dirt=k.pop('dirt', 0), jx=0, jy=0)
    return dict(who=who, D=D, base=b, d=d, pose=pose, mood=mood, keys=list(keys), hold=hold, holdf=holdf, hat=hat, walk=walk, wphase=wphase, shadow=shadow, talk=talk, role=role or ROLE.get(who, who), ex=k, seed=(hash(who) % 97 if False else sum(map(ord, who)) + int(x)))


EZ = {'back': back, 'lin': lambda t: clamp(t), 'out': outq, 'ease': ease, 'in': lambda t: clamp(t) ** 2.2, 'cut': lambda t: 1.0 if t > 0 else 0}
GRIP = ('spoonM', 'spoon', 'spoonB', 'spoonL', 'stir', 'ladle', 'cane', 'broom', 'broom9', 'broom1', 'ridebroom', 'sword', 'swordF', 'baguette', 'baguettS', 'lantern', 'clip', 'note', 'phone', 'letters', 'needles', 'tuba', 'drum')
BALL = ('tomato', 'apple', 'snowball', 'dodge')
def hkind(kind, prop): return 'grip' if prop in GRIP else 'ball' if prop in BALL else kind


def arc(x0, y0, x1, y1, e, front):
    """a hand travels on an arc around its shoulder, not on a straight line"""
    r0, r1 = hypot(x0, y0), hypot(x1, y1); a0, a1 = atan2(y0, x0), atan2(y1, x1); d = (a1 - a0 + pi) % (2 * pi) - pi
    if abs(d) > 2.4: mid = 0 if front else pi; z = (a0 + d / 2 - mid + pi) % (2 * pi) - pi; d = d if abs(z) < pi / 2 else d - copysign(2 * pi, d)
    w = clamp((min(r0, r1) - .12) / .25); r_ = lerp(r0, r1, e); r_ = min(r_, max(r0, r1) + .1); a_ = a0 + d * e; return lerp(lerp(x0, x1, e), r_ * cos(a_), w), lerp(lerp(y0, y1, e), r_ * sin(a_), w)


def state(A, t):
    v = dict(A['base']); Q = dict(r.POSES[A['pose']]); Q.update({k: q for k, q in A['ex'].items() if k in Q}); M = dict(r.MOODS[A['mood']]); disc = dict(fk=Q.pop('fk'), bk=Q.pop('bk'), hold=A['hold'], holdf=A['holdf'], hat=A['hat'], walk=A['walk']); sq = 0; wph = A['wphase'] + 0.0; last = 0; wk = A['walk']
    HV = {'f': np.array(r.HP[hkind(disc['fk'], disc['holdf'])], float), 'b': np.array(r.HP[hkind(disc['bk'], disc['hold'])], float)}
    for t0, k in A['K']:
        if t < t0: break
        wph += (t0 - last) * wk; last = t0
        dur = k.get('dur', .32 if 'pose' in k else .26); ez = EZ[k.get('ez', 'back')]; lg = min(1, dur / .28); at_ = lambda lag: ez((t - t0 - lag * lg) / dur); e = at_(0); ea = at_(.03); ew = at_(.07); em = ease((t - t0) / min(.18, dur))      # body leads, then arm, wrist, fingers
        N = {}
        if 'pose' in k:
            N = dict(r.POSES[k['pose']]); disc['fk'], disc['bk'] = N.pop('fk'), N.pop('bk'); u = (t - t0) / .3
            if 0 < u < 1 and k.get('sq', 1): sq += .045 * sin(u * 2 * pi)
        N.update({q: k[q] for q in Q if q in k})
        for s_ in 'fb':
            if s_ + 'x' in N or s_ + 'y' in N: Q[s_ + 'x'], Q[s_ + 'y'] = arc(Q[s_ + 'x'], Q[s_ + 'y'], N.pop(s_ + 'x', Q[s_ + 'x']), N.pop(s_ + 'y', Q[s_ + 'y']), ea, s_ == 'f')
        for q, z in N.items(): Q[q] = lerp(Q[q], z, ew if q in ('fa', 'ba') else ea if q in ('tilt', 'hdx', 'hdy', 'fe', 'be') else e)
        if 'mood' in k: N = r.MOODS[k['mood']]; M = {q: lerp(M[q], N[q], em) for q in M}
        for q in NUM:
            if q in k: v[q] = lerp(v[q], k[q], e)
        for q in ('hold', 'holdf', 'hat', 'fk', 'bk'):
            if q in k: disc[q] = k[q]
        for s_, h_ in (('f', 'holdf'), ('b', 'hold')):
            if 'pose' in k or s_ + 'k' in k or h_ in k: HV[s_] = HV[s_] + (np.array(r.HP[hkind(disc[s_ + 'k'], disc[h_])]) - HV[s_]) * ease((t - t0 - .05 * lg) / max(.1, dur * .8))
        if 'walk' in k: wk = k['walk']; disc['walk'] = wk
    wph += (t - last) * wk; Q['sq'] += sq; disc['HV'] = HV; return v, Q, M, disc, wph


HOLD = {'spoon': lambda: (r.C.rotate(-58), p.spoon(150)), 'spoonB': lambda: (r.C.rotate(-70), p.spoon(90, 8, bowl=.8)), 'spoonL': lambda: (r.C.rotate(-24), p.spoon(330, 13, bowl=1.7)), 'spoonM': lambda: (r.C.rotate(-Q_ANG[0]), p.spoon(170, 13, bowl=1.7)), 'stir': lambda: (r.C.rotate(-Q_ANG[0] + 5), r.part(r.thick(r.P((-60, 0), (150, 0)), 14), 'c88a4e', 5, .3), r.part(r.ell(152, 3, 20, 7), 'e0562f', 0, sh=False)), 'ladle': lambda: (r.C.rotate(-100), p.spoon(110)),
        'lid': lambda: p.lid(.82, 2), 'lidN': lambda: p.lid(.82, 0), 'lidD': lambda: p.lid(.86, 7), 'lidS': lambda: p.lid(.8, 4, .45), 'cane': lambda: (r.C.rotate(-Q_ANG[0]), r.C.translate(20, 46), p.cane()), 'broom': lambda: p.broom(380), 'broom9': lambda: p.broom(420, 9), 'broom1': lambda: p.broom(400, 1), 'sword': lambda: (r.C.rotate(-62), p.sword()), 'swordF': lambda: p.sword(), 'baguette': lambda: (r.C.rotate(-64), p.baguette()), 'baguettS': lambda: (r.C.rotate(-70), p.baguette(110)), 'apple': lambda: (r.C.translate(16, -12), p.apple()), 'tomato': lambda: (r.C.translate(22, -10), p.tomato(1.1)), 'tray': lambda: p.tray(.9), 'trayS': lambda: p.tray(.5), 'clip': lambda: (r.C.rotate(-Q_ANG[0]), r.C.translate(14, -26), p.clipb()), 'note': lambda: (r.C.rotate(-Q_ANG[0]), r.C.translate(20, -20), p.notebook()), 'phone': lambda: (r.C.rotate(-Q_ANG[0] + 8), r.C.translate(10, -24), p.phone()), 'letters': lambda: (r.C.rotate(-Q_ANG[0]), r.C.translate(10, -10), p.letters()), 'lantern': lambda: (r.C.rotate(-Q_ANG[0] + 5 * sin(r.T * 3)), r.C.translate(8, 14), p.lantern()), 'cup': lambda: 0, 'snowball': lambda: (r.C.translate(24, -6), p.snowball()), 'sweater': lambda: (r.C.rotate(-Q_ANG[0]), r.C.translate(-10, 40), p.sweater(0, .72)), 'pie': lambda: (r.C.rotate(-Q_ANG[0]), r.C.translate(20, -40), p.pie(.8)), 'dodge': lambda: (r.C.translate(30, 0), p.dodge()), 'needles': lambda: (r.C.rotate(-Q_ANG[0]), r.ln(6, (-34, -34), (22, 10), c='d5d8de'), r.ln(6, (34, -34), (-18, 12), c='d5d8de')), 'steto': lambda: p.steto(), 'tuba': lambda: (r.C.rotate(-Q_ANG[0]), p.tuba()), 'drum': lambda: (r.C.rotate(-Q_ANG[0]), p.drum()), 'corn': lambda: 0, 'thread': lambda: 0}
Q_ANG = [0]


def mkhold(name):
    if not name: return None
    def h(when, x, y, ang):
        if when != 'under' or name in ('lid', 'lidN', 'lidD', 'tray', 'lidS', 'trayS'):
            if when == 'over' and name not in ('lid', 'lidN', 'lidD', 'tray', 'lidS', 'trayS'): return
        if name in ('lid', 'lidN', 'lidD', 'tray', 'lidS', 'trayS') and when == 'under': return
        r.C.save(); r.C.translate(x, y); r.C.rotate(ang); Q_ANG[0] = ang + LEAN[0]; r.C.rotate(-Q_ANG[0]) if name[:3] in ('lid', 'tra') else None; HOLD[name](); r.C.restore()
    return h
LEAN = [0]


def draw_actor(A, t, gt):
    v, Q, M, ds, wph = state(A, t); D = dict(A['D']); D['_fk'], D['_bk'] = ds['fk'], ds['bk']; sd = A['seed']; l = spk(gt); i = int(gt * FPS); talk, wide = 0, .5
    on = A['talk'] if A['talk'] is not None else (l is not None and l.who == A['role'])
    if on: talk, wide = float(AMP[min(i, len(AMP) - 1)]), float(WID[min(i, len(WID) - 1)])
    ph = (gt + sd * .37) % (2.6 + sd % 3 * .5); M['blink'] = 1 - .97 * max(0, 1 - abs(ph - .1) / .09) if ph < .25 else 1
    yaw = v['yaw'] + 1.6 * sin(gt * 1.1 + sd); jig = 1.1 * sin(gt * 1.7 + sd) + (talk * 3.2 * sin(gt * 9) if on else 0); M['bh'] += .28 * talk; pitch = v['pitch'] - talk * 3
    g_ = float(AMPS[min(i, len(AMPS) - 1)]) if on else 0; free = 0 if ds['holdf'] or ds['hold'] else 1; D['_fh'], D['_bh'] = ds['HV']['f'].copy(), ds['HV']['b'].copy()      # living hands: slow drift, gesture beats, fingers never frozen
    Q['fx'] += .012 * sin(gt * 1.3 + sd); Q['fy'] += .012 * sin(gt * 1.05 + sd * 2) - g_ * .07 * (.5 + .5 * sin(gt * 4.6 + sd)) * (.4 + .6 * free); Q['bx'] += .01 * sin(gt * 1.15 + sd * 3); Q['by'] += .01 * sin(gt * .95 + sd) - g_ * .035 * (.5 + .5 * sin(gt * 4.6 + sd - .9)) * free; Q['fa'] += free * (2.5 * sin(gt * 1.2 + sd) + g_ * 11 * sin(gt * 4.6 + sd - .8)); Q['ba'] += free * (2 * sin(gt * 1.1 + sd + 2) + g_ * 7 * sin(gt * 4.6 + sd - 1.6)); Q['hdy'] -= g_ * 2.5
    for h_, p_ in ((D['_fh'], ds['holdf']), (D['_bh'], ds['hold'])):
        if not p_: h_[[1, 5, 9, 13]] += [(3.2 + 5 * g_) * sin(gt * (1.4 + 2.2 * g_) + sd + j * .55) for j in range(4)]; h_[[2, 6, 10, 14]] += [2.6 * sin(gt * 1.4 + sd + j * .55 - .5) for j in range(4)]
    C = r.C; LEAN[0] = Q['lean'] + v['rot']; C.save(); C.translate(v['x'] + v['jx'], v['y'] + v['jy']);
    if A['shadow']: g = v['jy']; r.ground_shadow(-v['jx'] * 0, -g + 4 * v['s'], 92 * v['s'] * D['W'] / 130 * (1 - min(.5, abs(g) / 900)), .34 * (1 - min(.7, abs(g) / 600)))
    C.scale(v['s'] * A['d'], v['s']);
    if v['rot']: C.rotate(v['rot'])
    lx = r.LX; r.LX = lx * A['d']; r.body(D, Q, yaw, M, talk, wide, v['gx'], v['gy'], mkhold(ds['hold']), mkhold(ds['holdf']), hat=ds['hat'], dirt=v['dirt'], pitch=pitch, walk=wph, wspd=min(1.6, ds['walk'] * .55) if ds['walk'] else 0, jig=jig, noleg=A['ex'].get('noleg', False), hatk=A['ex'].get('hatk', (0, 0, 0)))
    r.LX = lx; C.restore()


# ---------------------------------------------------------------- frame
_noise = None
def grain(c, i):
    global _noise
    if _noise is None:
        rng = np.random.default_rng(1); n = rng.normal(128, 26, (540, 960)).clip(0, 255).astype(np.uint8); z = np.dstack([n, n, n, np.full_like(n, 255)]); _noise = sk.Image.fromarray(z.copy(), colorType=sk.kRGBA_8888_ColorType)
    q = sk.Paint(BlendMode=sk.BlendMode.kOverlay); q.setAlphaf(.11); ox, oy = (i * 137) % 200, (i * 91) % 120
    c.drawImageRect(_noise, sk.Rect.MakeXYWH(-ox, -oy, 2160, 1215), sk.SamplingOptions(), q)


def overlay(c, e, t):
    for o in e['ov']:
        k = 1 + .05 * sin(t * 2.3) + .03 * sin(t * 5.1)
        if o[0] == 'lamp':
            _, x, y, col, al = o; p.glow(x, y, 900, col, al * k)
            v = int(col, 16); q = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kPlus); q.setShader(sk.GradientShader.MakeLinear([(x, y), (x, y + 1150)], [sk.Color(v >> 16, (v >> 8) & 255, v & 255, int(70 * al * k)), sk.Color(v >> 16, (v >> 8) & 255, v & 255, 0)]))
            if y < 100: q.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 22)); c.drawPath(r.P((x - 130, y), (x + 130, y), (x + 760, y + 1150), (x - 760, y + 1150), close=True), q)
        if o[0] in ('sun', 'shaft'):
            _, x, y, col, al = o; v = int(col, 16)
            if o[0] == 'sun': p.glow(x, y, 1250, col, al * k)
            q = sk.Paint(AntiAlias=True, BlendMode=sk.BlendMode.kPlus); q.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle, 26)); dx = 1 if x < 960 else -1
            for j in range(4):
                w = 60 + 34 * j; b = al * 34 * (1 + .5 * sin(t * .7 + j * 1.7)); q.setShader(sk.GradientShader.MakeLinear([(x, y), (x + dx * 900, y + 1100)], [sk.Color(v >> 16, (v >> 8) & 255, v & 255, int(max(0, b * 1.6))), sk.Color(v >> 16, (v >> 8) & 255, v & 255, 0)])); x0 = x + dx * j * 150; c.drawPath(r.P((x0, y - 60), (x0 + dx * w, y - 60), (x0 + dx * (w + 900 + j * 90), 1200), (x0 + dx * (560 + j * 110), 1200), close=True), q)
    if e['dust']:
        random.seed(12)
        for i in range(int(46 * e['dust'])):
            x = (random.uniform(0, 1920) + t * random.uniform(-16, 22)) % 1920; y = (random.uniform(0, 1080) - t * random.uniform(4, 22)) % 1080; q = r.pt('fff2c8'); q.setAlphaf(.16 + .3 * (.5 + .5 * sin(t * 1.4 + i * 2.1))); c.drawCircle(x, y, random.uniform(1.6, 4.2), q)


def frame(c, gt):
    """draw the film at absolute time gt"""
    global CUR
    s = next((q for q in reversed(SHOTS) if q['t0'] <= gt + 1e-6), SHOTS[0]); CUR = s; t = gt - s['t0']; d = s['t1'] - s['t0']; u = clamp(t / d); r.setc(c); r.T = gt
    e = dict(env(s['env'] or s['bg'])); e['sh'] = s['sh'] if s['sh'] is not None else e['sh']
    if s['tint']: e['tint'] = s['tint']
    if s['sh'] is not None and s['sh'] == 0: e['rim'] = 0
    cam = s['cam'] or (960, 540, 1.0, 960, 530, 1.06); x0, y0, z0, x1, y1, z1 = cam if len(cam) == 6 else (*cam, *cam); k = lerp(u, ease(u), .5); cx, cy, z = lerp(x0, x1, k), lerp(y0, y1, k), lerp(z0, z1, k); jx = jy = 0
    for st, am, du in s['shk']:
        q = (t - st) / du
        if 0 <= q < 1: jx += am * (1 - q) ** 2 * sin(t * 71); jy += am * (1 - q) ** 2 * cos(t * 83)
    c.clear(0xFF140A22); c.save(); m = .72; zb = 1 + (z - 1) * m; ox, oy = 960 + jx * .7 - zb * (960 + (cx - 960) * m), 540 + jy * .7 - zb * (540 + (cy - 540) * m); c.translate(clamp(ox, 1920 - zb * 2016, zb * 96), clamp(oy, 1080 - zb * 1134, zb * 54)); c.scale(zb, zb); q = sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kNone)
    img = bgimg(s['bg']); c.drawImage(img, -96, -54, q); c.restore()
    r.light(e['lx'], e['sh'], e['shc'], e['rim'])
    def world(): c.translate(960 + jx, 540 + jy); c.scale(z, z); c.translate(-cx, -cy)
    tr, tg, tb = e['tint']; f = sk.ColorFilters.Matrix([tr, 0, 0, 0, 0, 0, tg, 0, 0, 0, 0, 0, tb, 0, 0, 0, 0, 0, 1, 0]); P0 = sk.Paint(ColorFilter=f); c.save(); world(); c.saveLayer(None, P0)
    for A in s['A']:
        if A == 'FG': c.restore(); c.drawImage(bgimg(s['bg'] + '_fg'), -96, -54, q); c.saveLayer(None, P0)
        elif callable(A): c.save(); A(t, d); c.restore()
        else: draw_actor(A, t, gt)
    c.restore()
    if s['fx']: c.save(); s['fx'](t, d); c.restore()
    c.restore(); overlay(c, e, gt)
    if s['over']: c.save(); s['over'](t, d); c.restore()
    # vignette + grain
    vg = sk.Paint(); vg.setShader(sk.GradientShader.MakeRadial((960, 520), 1180, [0x00000000, 0x00000000, 0x7A12061F], [0, .56, 1])); c.drawPaint(vg); grain(c, int(gt * FPS))
    if s['fade'] and t > d - s['fade']: c.drawColor(sk.ColorSetARGB(int(255 * clamp((t - d + s['fade']) / s['fade'])), 8, 4, 16))
    if gt < .35: c.drawColor(sk.ColorSetARGB(int(255 * (1 - gt / .35)), 8, 4, 16))
