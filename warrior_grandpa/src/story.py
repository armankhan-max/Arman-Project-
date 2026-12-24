"""The shot list: every shot is anchored to a spoken line (and optionally a word in it)."""
import random
from math import *
import rig as r, props as p, stage as st
from stage import S, a, T_
from rig import lerp, clamp, ease, back, outq
at = p.at
tm = lambda k: T_(k) if isinstance(k, str) else k


# ------------------------------------------------------------------ small helpers
def pr(f, x, y, s=1, rot=0, t0=None, t1=None):
    def g(t, d):
        if (t0 is not None and t < tm(t0)) or (t1 is not None and t > tm(t1)): return
        with at(x, y, rot, s): f()
    return g
def fly(f, t0, du, x0, y0, x1, y1, arc=0, s0=1, s1=1, spin=500, stay=0):
    def g(t, d):
        q = (t - tm(t0)) / du
        if q < 0 or (q > 1 and not stay): return
        q = min(q, 1)
        with at(lerp(x0, x1, q), lerp(y0, y1, q) - arc * 4 * q * (1 - q), spin * q * du, lerp(s0, s1, q)): f()
    return g
def boom(x, y, t0, s=1, c='ffd34a', n=8):
    def g(t, d):
        q = t - tm(t0)
        if 0 <= q < .3: p.lines(x, y, 90 * s + 260 * s * q, 150 * s + 480 * s * q, 12, 9 * (1 - q * 3), a=1 - q * 3.2, ph=.2); p.star(x, y, s * (1 + q), c, n, q * 2, q / .1)
    return g
def puff(x, y, t0, s=1, du=.7, seed=0, c='fff4e4'): return lambda t, d: p.puff(x, y, (t - tm(t0)) / du, s, seed=seed, c=c)
def sh(x, y, t0=0, d=1, du=9, n=4): return lambda t, dd: p.shout(x, y, t - tm(t0), d, n=n) if 0 <= t - tm(t0) < du else None
def fl(f, t0=0, t1=99): return lambda t, d: f() if tm(t0) <= t < tm(t1) else None
def splat(x, y, t0, s=1, seed=1): return lambda t, d: (lambda q: [r.C.save(), r.C.translate(x, y), p.splat(s * back(q / .12), seed=seed), r.C.restore()] if q > 0 else None)(t - tm(t0))
def goose(x, y, s=1, d=1, keys=(), **k):
    """keys: (t, {param:value}) eased"""
    def g(t, dd):
        v = dict(x=x, y=y, s=s, ext=0, beak=0, wing=0, angry=1, down=0, walk=0, jy=0, rot=0); v.update({q: w for q, w in k.items() if q in v}); ph = 0; last = 0; wk = v['walk']
        for t0, kk in sorted([(tm(q[0]), q[1]) for q in keys], key=lambda q: q[0]):
            if t < t0: break
            ph += (t0 - last) * wk; last = t0; e = ease((t - t0) / kk.get('dur', .22)) if kk.get('ez') != 'lin' else clamp((t - t0) / kk.get('dur', .22))
            for q in v:
                if q in kk and q != 'walk': v[q] = lerp(v[q], kk[q], e)
            wk = kk.get('walk', wk)
        ph += (t - last) * wk; r.ground_shadow(v['x'], v['y'] + 2, 88 * v['s'], .3)
        with at(v['x'], v['y'] + v['jy'], v['rot'], v['s']): lx = r.LX; r.LX *= d; p.goose(v['ext'], v['beak'] * (1 if v['beak'] < .95 else .8 + .2 * sin(t * 40)), v['wing'], ph if wk else None, v['angry'], v['down'], k.get('sleep', 0), d, chew=k.get('chew', 0) and t > tm(k['chew'] if k['chew'] != 1 else 0), hat=k.get('hat', 0)); r.LX = lx
    return g
def cow(x, y, s=1, d=1, x1=None, y1=None, s1=None, walk=0, gal=0, ez=0, sleep=0, look=0, patch=0, moo=None, t0=0):
    def g(t, dd):
        q = clamp((t - tm(t0)) / max(.01, dd - tm(t0))); q = ease(q) if ez else q; X, Y, Z = lerp(x, x if x1 is None else x1, q), lerp(y, y if y1 is None else y1, q), lerp(s, s if s1 is None else s1, q); r.ground_shadow(X, Y, 215 * Z, .32); lx = r.LX; r.LX *= d
        with at(X, Y, 0, Z): p.cow(t * walk + patch * .3 if walk else None, gal, look, (t % 2.7) < .12, d, 1 if moo is not None and 0 < t - tm(moo) < .9 else 0, 1, sleep, patch=patch)
        r.LX = lx
    return g
def scare(x, y, s=1, spins=(), wob=0, empty=False, rot0=0):
    """spins: (t0, dur, turns)"""
    def g(t, d):
        a_ = rot0; w = 0
        for t0, du, n in spins:
            q = (t - tm(t0)) / du
            if q > 0: a_ += n * (outq(q) if q < 1 else 1); w += sin(q * 9) * max(0, 1 - q)
        r.ground_shadow(x, y, 60 * s, .3)
        with at(x, y, 0, s): p.scarecrow(a_, w + wob * sin(t * 2), empty=empty)
    return g
def crowd(xs, y, s, mood='smile', yaw=0, pose='stand', j0=0, keys=(), jump=0, d=1):
    out = []
    for i, x in enumerate(xs):
        ks = list(keys) + ([(.12 * (i * 7 % 5) + k * .5, dict(jy=-26 * s if k % 2 == 0 else 0, dur=.24, ez='out' if k % 2 == 0 else 'in')) for k in range(16)] if jump else [])
        A_ = a(f'c{(i + j0) % 14}', x, y + (i * 37 % 5) * 5 * s, s * (1 + (i * 13 % 4) * .02), yaw=yaw + (i * 29 % 30) - 15, mood=mood if isinstance(mood, str) else mood[i % len(mood)], pose=pose if isinstance(pose, str) else pose[i % len(pose)], keys=ks, d=d); out.append(A_)
    return out
def linda(x0, y0, R0, x1, y1, R1, ez='in', t0=0, du=None, roll=1, wob=1):
    def g(t, d):
        q = clamp((t - tm(t0)) / (du or max(.01, d - tm(t0)))); e = st.EZ[ez](q); X, Y, R = lerp(x0, x1, e), lerp(y0, y1, e), lerp(R0, R1, e); r.ground_shadow(X, Y + R * .95, R * 1.1, .4)
        with at(X, Y - abs(sin(e * 14 * roll)) * R * .07 * wob, 0, 1): p.pumpkin(R, e * 9 * roll)
    return g
SCR = lambda f: (lambda t, d: f(t))
rain = SCR(lambda t: p.rain()); snow = SCR(lambda t: p.snow())
rays = lambda al=.35, c='fff0c0', x=960, y=540: (lambda t, d: p.speed(22, al, c, x, y, 3, 430))
def F(*fs): return lambda t, d: [f(t, d) for f in fs if f]
def K(*kv): return list(kv)
W = (960, 540, 1.0, 960, 530, 1.07); IN = (960, 540, 1.02, 960, 520, 1.16); FAST = (960, 540, 1.0, 960, 510, 1.28); OUT = (960, 520, 1.16, 960, 540, 1.02); L2R = (920, 540, 1.08, 1000, 535, 1.08); R2L = (1000, 540, 1.08, 920, 535, 1.08); UP = (960, 580, 1.1, 960, 500, 1.1)
G = 'gramps'


# ================================================================== HOOK / BIRTH
def build():
    S('h1', None, 'yard', [a(G, 1210, 985, 1.25, d=-1, pose='cane', mood='dry', holdf='cane'), a('kid6', 740, 985, 1.2, mood='happy', keys=K((.6, dict(pose='wave'))))], IN)
    S('h1', 'secretly', 'patch', [goose(1330, 960, 1.35, -1, ext=.6, wing=1, beak=.8), a('kid3', 700, 970, 1.6, pose='guard', mood='determined', holdf='lid', yaw=50)], FAST)
    S('h1', 'warrior', 'street_up', [linda(960, 300, 160, 1060, 300, 430, 'lin'), lambda t, d: with_(p.bigdoor, 960, 1130, 1.5, -4), a('teen', 640, 1120, 1.75, pose='brace', mood='strain', yaw=50)], FAST, fx=rays(.4), shake=((0, 14, 1.4),))
    S('h1', 'no', 'living', [a('teen', 960, hy=470, s=1.8, pose='shrug', mood='dry', yaw=5)], IN)
    S('h2', None, 'hosp', [a('baby', 960, 775, 1.25, mood='sleep', yaw=0, pose='stand', shadow=0, noleg=True), 'FG'], (960, 560, 1.0, 960, 590, 1.25))
    S('h3', None, 'hosp', [a('baby', 960, 775, 1.25, mood='neutral', yaw=-40, shadow=0, noleg=True, keys=K(('crib', dict(yaw=-50, mood='wow')))), 'FG', a(G, 250, 1040, 1.45, pose='cane', mood='smile', hold='spoonB', yaw=50, walk=1.1, keys=K((0, dict(x=430, dur=1.3, ez='lin')), (1.3, dict(walk=0, pose='reach', mood='soft'))))], (900, 560, 1.05, 880, 560, 1.16))
    S('h3', 'puts', 'hosp_cu', [a('baby', 960, 1000, 2.7, D=dict(A=62), mood='wow', yaw=-10, gy=.6, shadow=0, noleg=True, pose='hold', fx=.8, fy=.1, keys=K(('spoon', dict(holdf='spoonB', mood='grin', fx=.9, fy=-.5, fa=12)))), 'FG'], IN, fx=boom(1130, 330, 'spoon', .6))
    S('h4', None, 'hosp_cu', [a('baby', 860, 1000, 2.5, D=dict(A=62), mood='dry', yaw=35, gx=.8, shadow=0, noleg=True, pose='hold', holdf='spoonB', fx=.95, fy=-.2, fa=8), 'FG', a('nurse', 1610, hy=330, s=2.1, d=-1, pose='stand', mood='smile', yaw=40, keys=K(('reaches', dict(pose='reach', dur=.9, ez='ease'))))], L2R)
    S('h5', None, 'hosp_cu', [a('nurse', 1590, hy=330, s=2.1, d=-1, pose='reach', mood='shock', yaw=40, keys=K(('block', dict(lean=-8, fy=-.5, mood='pain')))), a('baby', 860, 1000, 2.5, D=dict(A=62), mood='determined', yaw=35, shadow=0, noleg=True, pose='hold', fx=.75, fy=-.7, fa=2, holdf='spoonB', keys=K(('block', dict(fx=1.0, fy=-.1, fa=0, mood='dry', dur=.12)))), 'FG'], FAST, fx=boom(1190, 620, 'block', 1), shake=(('block', 26, .4),))
    S('h6', None, 'hosp_cu', [a('nurse', 330, hy=330, s=2.1, pose='sneak', mood='think', yaw=45, keys=K(('left', dict(pose='reach', mood='determined')), ('block', dict(lean=-12, fy=-.6, mood='shock')))), a('baby', 1060, 1000, 2.5, D=dict(A=62), d=-1, mood='dry', yaw=30, shadow=0, noleg=True, pose='hold', fx=.75, fy=-.7, fa=2, holdf='spoonB', keys=K(('block', dict(fx=1.0, fy=-.1, fa=0, dur=.1)))), 'FG'], IN, fx=boom(740, 620, 'block', 1.1), shake=(('block', 30, .4),))
    S('h7', None, 'hosp_cu', [a(G, 900, hy=430, s=2.3, mood='smug', yaw=22, pose='chin', keys=K(('Elbow', dict(pose='pointup', mood='smile'))))], IN, sh=.7)
    S('h8', None, 'hosp_mom', [a('mom', 1010, hy=440, s=2.2, mood='worry', yaw=-25, pose='cup', keys=K(('Why', dict(pose='talk2', mood='shock'))))], IN)
    S('h9', None, 'hosp_cu', [a(G, 960, hy=420, s=2.6, mood='dry', yaw=8)], (960, 520, 1.0, 960, 480, 1.1), sh=.7)
    S('h10', None, 'hosp_mom', [a('mom', 1010, hy=440, s=2.4, mood='shout', yaw=-20, pose='talk2', keys=K(('teeth', dict(pose='panic'))))], FAST, shake=(('have', 10, .6),))
    S('h11', None, 'hosp_cu', [a(G, 960, hy=420, s=2.6, mood='dry', yaw=5, keys=K(('need', dict(tilt=6, mood='smug'))))], IN, sh=.7)
    S('h12', None, 'hosp_mom', [a('mom', 1010, hy=440, s=2.2, mood='dry', yaw=-15, pose='stand', keys=K((.7, dict(mood='bored')), ('very', dict(mood='sleep', tilt=16, hdy=16, dur=.7, ez='ease'))))], OUT, fx=lambda t, d: p.zzz(1250, 330, t) if t > T_('tired') else None)
    S('h13', None, 'hosp_cu', [a('baby', 960, 1000, 2.8, D=dict(A=62), mood='determined', yaw=0, shadow=0, noleg=True, pose='hold', fx=.9, fy=-.1, fa=8, holdf='spoonB', keys=K(('training', dict(fx=.75, fy=-.9, fa=-4, mood='grin')))), 'FG'], FAST, fx=F(lambda t, d: p.glow(960, 420, 900, 'ffd97a', .35 * ease(t - T_('training')))), sh=.8)

    # ============================================================== AGE 3 — GERALD
    S('a1', None, 'yard', [a('kid3', 560, 1000, 1.25, mood='happy', yaw=30, walk=1.7, keys=K((0, dict(x=900, dur=3.2, ez='lin')))), a('mom', 330, 1000, 1.25, mood='smile', yaw=30, pose='wave')], W)
    S('a1', 'every', 'yard_low', [a('kid3', 700, 1010, 1.9, mood='smile', yaw=40, pose='cheer', keys=K((.8, dict(pose='idle')))), a(G, 1260, 1010, 1.6, d=-1, pose='cane', mood='soft', holdf='cane', yaw=30)], IN)
    S('a2', None, 'patch', [a(G, 960, 985, 1.55, pose='lift', mood='proud', yaw=35, holdf='tomato', keys=K((.7, dict(pose='talk', mood='happy'))))], IN)
    S('a2', 'knits', 'living', [lambda t, d: with_(p.armchair, 960, 1010, 1.55), a(G, 960, 1010, 1.45, pose='sit', mood='dry', yaw=8, holdf='needles', keys=K((0, dict(pose='knit', cr=.62)),)), lambda t, d: with_(lambda: p.armchair(False), 960, 1010, 1.55)], IN)
    S('a2', 'naps', 'living', [lambda t, d: with_(p.armchair, 960, 1010, 1.55), a(G, 960, 1010, 1.45, pose='sit', mood='sleep', yaw=8, tilt=14, hdy=12), lambda t, d: with_(lambda: p.armchair(False), 960, 1010, 1.55)], (960, 560, 1.15, 960, 540, 1.3), fx=lambda t, d: p.zzz(1120, 480, t))
    S('a2', 'walks', 'yard', [a(G, 1080, 1000, 1.5, d=-1, pose='cane', mood='strain', holdf='cane', yaw=45, walk=.55, keys=K((0, dict(x=940, dur=2.4, ez='lin')),))], IN)
    S('a3', None, 'yard_cu', [a(G, 960, hy=440, s=2.3, mood='dry', yaw=12, keys=K(('dangerous', dict(mood='smile', tilt=5)),))], IN)
    S('a4', None, 'yard_low', [a(G, 1180, 1010, 1.7, d=-1, pose='stand', mood='neutral', yaw=25, keys=K(('points', dict(pose='point', yaw=55)),)), a('kid3', 760, 1010, 1.7, mood='wow', yaw=10, keys=K(('across', dict(yaw=-50)),))], IN)
    S('a5', None, 'yard_cu', [a(G, 1040, hy=440, s=2.2, d=-1, pose='point', mood='dry', yaw=45)], R2L)
    S('a6', None, 'yard', [a('kid3', 330, 1010, 1.2, mood='smile', yaw=50, keys=K(('goose', dict(mood='shock')),)), goose(950, 960, 1.15, -1, keys=K(('goose-.1', dict(jy=0)),)), lambda t, d: None], (700, 560, 1.05, 960, 640, 1.5))
    S('a7', None, 'yard_cu', [goose(900, 1130, 3.2, 1, keys=K(('hates', dict(ext=.3, beak=1, wing=.9)), ('everyone+.3', dict(beak=1)))) ], FAST, fx=fl(lambda: p.speed(26, .5, 'fff0c0', 1080, 380), 'hates'), shake=(('hates', 18, .8),), sh=.9)
    S('a8', None, 'yard_low', [a(G, 1180, 1010, 1.7, d=-1, pose='stand', mood='dry', yaw=40, holdf='lidN', keys=K(('lid-.2', dict(pose='talk')),)), a('kid3', 740, 1010, 1.8, mood='worry', yaw=45, keys=K(('trash', dict(pose='guard', mood='wow', holdf='lidN')),))], IN)
    S('a9', None, 'yard_cu', [a(G, 960, hy=440, s=2.3, d=-1, pose='pointup', mood='serious', yaw=25, keys=K(('And', dict(pose='talk', mood='dry')),))], IN)
    S('a10', None, 'yard_cu2', [goose(500, 1090, 2.2, 1, ext=.3), a('kid3', 1200, hy=480, s=2.4, d=-1, pose='guard', mood='worry', yaw=40, holdf='lidN', keys=K(('turn', dict(yaw=-60, mood='smile', dur=.3)),))], IN)
    S('a11', None, 'yard', [goose(560, 990, 1.3, 1, ext=1, beak=1, wing=1, walk=3.2, keys=K((0, dict(x=1560, dur=2.0, ez='lin')),)), a('kid3', 820, 990, 1.4, pose='panic', mood='scream', yaw=30, walk=3.4, holdf='lidN', keys=K((0, dict(x=1900, dur=2.0, ez='lin')),))], W, fx=F(boom(700, 860, 0, .7), lambda t, d: p.feathers(720, 800, t)), shake=((0, 20, .5),))
    S('a12', None, 'yard_cu', [a(G, 960, hy=440, s=2.4, mood='dry', yaw=-20, pose='cane')], IN, sh=0)
    S('a13', None, 'yard_low', [a('kid3', 760, 1010, 2.0, pose='stand', mood='determined', yaw=45, holdf='lid', keys=K(('Lid', dict(pose='guard')), ('Feet', dict(lf=84, lb=-80, cr=.34)), ('Eyes', dict(mood='angry', hdx=12)),)), goose(1420, 1000, 1.6, -1, ext=.2)], IN)
    S('a13', 'Eyes', 'yard_cu', [a('kid3', 900, hy=470, s=3.0, mood='angry', yaw=30, pose='guard')], (960, 480, 1.05, 960, 470, 1.25), sh=.8)
    S('a14', None, 'yard', [a('kid3', 860, 1000, 1.5, pose='guard', mood='strain', yaw=45, holdf='lid', keys=K(('shoes', dict(lf=20, lfy=-50, mood='pain')),)), goose(1180, 1000, 1.45, -1, ext=.9, beak=1, down=.7, wing=.8)], IN, fx=boom(960, 960, 'shoes', .6))
    S('a14', 'fall', 'yard_fall', [a('kid3', 820, 1000, 1.5, pose='guard', mood='smug', yaw=45, holdf='lidD', keys=K((.35, dict(fx=.9, dur=.1)), (.6, dict(fx=.7)), (.95, dict(fx=.95, fy=-.3, dur=.1)), (1.2, dict(fx=.7, fy=0)),)), goose(1210, 1000, 1.45, -1, ext=1, beak=1, wing=1, keys=K((.35, dict(ext=.1)), (.7, dict(ext=1)), (.95, dict(ext=0)),))], IN, fx=F(boom(1000, 780, .35, .7), boom(1010, 700, .95, .8), lambda t, d: p.feathers(1100, 760, max(0, t - .35))), shake=((.35, 16, .3), (.95, 18, .3)))
    S('a15', None, 'yard_winter', [a('kid3', 640, 1010, 1.7, pose='guard', mood='determined', yaw=45, holdf='lidD'), goose(1250, 1010, 1.75, -1, keys=K(('lid', dict(down=.15)),))], IN, fx=snow, over=None)
    S('a15', 'looks2', 'yard_fallcu', [goose(860, 1130, 3.1, 1, angry=.6, keys=K(('lid', dict(down=.12, angry=.2)),))], IN, sh=.6, fx=snow, env_='yard_winter', tint=(.96, .98, 1.02))
    S('a15', 'steps', 'yard_winter', [goose(1150, 1010, 1.7, -1, angry=0, keys=K((0, dict(x=1500, walk=1.6, dur=1.0, ez='lin')), (1.0, dict(walk=0, down=.5)))), a('kid3', 640, 1010, 1.7, pose='guard', mood='wow', yaw=45, holdf='lidD', keys=K((.8, dict(pose='stand', mood='smile')),))], L2R, fx=snow)
    S('a16', None, 'yard_winter', [goose(1420, 1010, 1.7, -1, angry=-.3, down=.35), a('kid3', 700, 1010, 1.8, pose='idle', mood='soft', yaw=40, holdf='lidD', walk=1.2, keys=K((0, dict(x=980, dur=1.6, ez='lin')),))], IN, fx=snow)
    S('a17', None, 'yard', [a('mail', 1330, 1040, 1.35, d=-1, pose='stand', mood='scared', yaw=40, holdf='letters', keys=K(('throws-.3', dict(pose='pointup')), ('throws', dict(pose='point', holdf=None, dur=.12)), (2.2, dict(x=1900, walk=3, dur=1, ez='lin', yaw=-60)))), goose(520, 1000, 1.4, 1, ext=.2, keys=K(('throws+.7', dict(ext=1, beak=1, wing=1)),)), fly(p.letters, 'throws', .75, 1180, 640, 560, 640, 160)], W)

    # ============================================================== AGE 5 — SOUP
    S('b1', None, 'kitchen', [a('kid6', 700, 850, 1.45, D=dict(cost='overall', top='ffc53a', top2='3f74b8', legs='3f74b8'), mood='happy', yaw=20), a(G, 1210, 850, 1.45, d=-1, pose='talk', mood='smile', yaw=25), 'FG'], IN)
    k5 = dict(cost='overall', top='ffc53a', top2='3f74b8', legs='3f74b8', T=104, L=72)
    S('b2', None, 'kit_stove', [a('kid6', 640, 1000, 1.5, D=k5, mood='wow', yaw=45, pitch=14, gy=-.8), pr(p.pot, 1130, 1010, 2.6)], UP)
    S('b2', 'spoon', 'kit_cu2', [a('kid6', 760, 1000, 2.0, D=k5, mood='strain', yaw=30, pose='grab', hold='spoonL', keys=K((.5, dict(tilt=8, lean=-10)), (1.0, dict(lean=8)), (1.5, dict(lean=-6))))], IN)
    crt = pr(p.crate, 770, 1000, 1.9)
    S('b3', None, 'kit_stove', [crt, pr(p.pot, 1210, 1010, 2.0), a('kid6', 770, 856, 1.6, D=k5, mood='determined', yaw=45, pose='grab', fy=0, by=.1, hold='stir', keys=K(('Left', dict(bx=.4, fx=.45)), ('Right', dict(bx=1.0, fx=1.05)), ('Over', dict(by=-.4, fy=-.5)), ('top', dict(by=.1, fy=0)))), a(G, 1640, 1000, 1.6, d=-1, pose='talk', mood='serious', yaw=40)], IN)
    S('b4', None, 'kit_cu2', [a('kid6', 960, hy=500, s=2.6, D=k5, mood='worry', yaw=25, pitch=10, gx=.6, gy=-.6)], IN)
    S('b5', None, 'kit_cu', [a(G, 960, hy=430, s=2.5, mood='dry', yaw=-15)], IN)
    S('b6', None, 'kit_cu', [a(G, 860, hy=440, s=2.2, mood='smug', yaw=30, pose='swing0', hold=None, holdf='tomato', keys=K(('throwing', dict(pose='point', holdf=None, dur=.12)),)), fly(p.tomato, 'throwing', .22, 1250, 420, 1700, 480, 0, 2.2, 4)], IN)
    S('b7', None, 'kit_stove', [a(G, 560, 1010, 1.75, mood='dry', yaw=35, holdf='tomato', pose='talk', keys=K(('pot', dict(pose='point', fy=.1)), ('shirt', dict(pose='talk', mood='smug')),)), a('kid6', 1110, 1000, 1.6, D=k5, d=-1, mood='worry', yaw=30, pose='hold', hold='spoonL', keys=K(('shirt', dict(gy=1, mood='shock')),)), pr(p.pot, 1560, 1010, 1.8)], IN)
    S('b8', None, 'kit_stove', [a('kid6', 960, 1000, 2.0, D=k5, mood='determined', yaw=0, pose='swing0', hold='spoonL', keys=K((.35, dict(mood='pain', dirt=.4, dur=.05)), (.75, dict(dirt=.7, dur=.05)), (1.1, dict(dirt=1, dur=.05)), ('mostly', dict(pose='arms0', mood='dry')),))], IN, fx=F(splat(960, 560, .35, .8), splat(850, 720, .75, .7, 3), splat(1060, 480, 1.1, .7, 5)), shake=((.35, 14, .2), (.75, 14, .2), (1.1, 14, .2)))
    S('b9', None, 'kit_cu2', [a('mom', 1180, hy=420, s=2.2, d=-1, mood='shout', yaw=20, pose='panic', keys=K(('covered', dict(pose='point')),)), a('kid6', 520, hy=640, s=1.9, D=k5, mood='dry', yaw=10, dirt=1, hold='spoonB')], FAST, shake=((.1, 12, .8),))
    S('b10', None, 'kit_cu', [a(G, 960, hy=430, s=2.5, mood='dry', yaw=10)], IN)
    S('b11', None, 'yard', [a('mail', 640, 1000, 1.45, pose='shrug', mood='worry', yaw=30), a(G, 1290, 1000, 1.45, d=-1, mood='smug', yaw=20, pose='cane', holdf='cane')], IN)
    S('b12', None, 'kit_stove', [a('kid6', 830, 1000, 1.8, D=k5, mood='determined', yaw=-40, pose='swing0', hold='spoonL', keys=K(('tomato-.05', dict(pose='swing1', dur=.1)), ('Then', dict(pose='swing0')), ('three-.1', dict(pose='swing1', dur=.1)), ('Then2', dict(pose='swing0', mood='dry')),)), pr(p.pot, 1440, 1010, 2.0), fly(p.tomato, 0, .4, 0, 400, 930, 480, 60, 1.6, 1.4), fly(p.tomato, 'tomato', .4, 960, 480, 1440, 650, 200, 1.4, 1.2), *[fly(p.tomato, f'three+{.1 * i:.2f}', .4, 960, 440, 1400 + 40 * i, 650, 260, 1.4, 1.2) for i in range(3)]], IN, fx=F(boom(980, 470, 'tomato', .6), boom(980, 440, 'three', .8)))
    S('b12', 'Then2', 'kit_cu2', [a('kid6', 860, hy=520, s=2.3, D=k5, mood='dry', yaw=10, pose='hold', hold='spoonL', keys=K(('yawning-.8', dict(mood='yawn', dur=.4)), ('behind', dict(bx=-.6, by=-.5, dur=.1)), ('behind+.2', dict(bx=.3, by=-.8, dur=.1)),)), *[fly(p.tomato, f'six+{.16 * i:.2f}', .3, -80, 260 + i * 70, 640, 340 + 40 * (i % 3), 40, 2, 1.7) for i in range(6)], *[fly(p.tomato, f'six+{.16 * i + .3:.2f}', .3, 640, 340 + 40 * (i % 3), 1400 + 60 * i, -120, 40, 1.7, 1.5) for i in range(6)]], IN, fx=F(*[boom(660, 360 + 40 * (i % 3), f'six+{.16 * i + .3:.2f}', .5) for i in range(6)]))
    S('b13', None, 'kit_stove', [a(G, 380, 1010, 1.7, mood='grin', yaw=45, pose='cheer', keys=K(('basket', dict(pose='swing1')),)), a('kid6', 1060, 1000, 1.7, D=k5, d=-1, mood='smug', yaw=45, pose='swing0', hold='spoonL', keys=[(f'basket+{.18 * i + .1:.2f}', dict(pose='swing1' if i % 2 == 0 else 'swing0', fy=.5 - .3 * i % 1, dur=.09, sq=0)) for i in range(14)]), pr(p.pot, 1580, 1010, 2.0), *[fly(p.tomato, f'basket+{.12 * i:.2f}', .3, 560, 560, 930, 380 + (i * 97 % 300), 60, 1.2, 1.5) for i in range(16)], *[fly(p.tomato, f'basket+{.12 * i + .3:.2f}', .34, 930, 380 + (i * 97 % 300), 1520 + (i * 53 % 120), 640, 230, 1.4, 1.1) for i in range(16)]], W, fx=F(*[boom(920, 380 + (i * 97 % 300), f'basket+{.12 * i + .3:.2f}', .5) for i in range(16)]), shake=(('basket+.3', 9, 2.6),))
    S('b14', None, 'kit_cu2', [a('kid6', 960, hy=500, s=2.5, D=k5, mood='smug', yaw=10, pose='hips', gy=.9)], (960, 720, 1.1, 960, 520, 1.1))
    S('b15', None, 'kit_stove', [a('kid6', 480, 1000, 1.5, D=k5, mood='worry', yaw=45), pr(p.pot, 960, 1010, 1.8), a(G, 1370, 1010, 1.75, d=-1, pose='grab', mood='think', yaw=35, holdf='ladle', keys=K(('tastes', dict(fx=.42, fy=-.12, mood='closed', tilt=-5)),))], IN)
    S('b16', None, 'kit_cu', [a(G, 960, hy=430, s=2.5, mood='closed', yaw=5, keys=K((.1, dict(mood='dry')),))], IN)
    S('c1', None, 'yard', [goose(640, 1000, 1.5, 1, keys=K(('mom', dict(ext=.2, wing=.5)),)), lambda t, d: goose(1330, 1010, 2.7 * back((t - T_("mom") + .1) / .3), -1, ext=.2, wing=.4)(t, d) if t > T_("mom") - .1 else None], (700, 560, 1.15, 960, 540, 1.0), shake=(('mom', 20, .5),))
    S('c1', 'Tell', 'kit_table', [goose(960, 830, 1.9, 1, down=.35, angry=.4, keys=K((.6, dict(down=.5)), (1.2, dict(down=.3)))), lambda t, d: with_(p.phone, 1230, 640, 2.2, 14), 'FG'], IN)
    S('c2', None, 'kit_cu', [goose(820, 1120, 3.2, 1, down=.1, angry=.6, keys=K(('Gerald', dict(ext=.35, angry=1, down=.05)),))], FAST, sh=.9, fx=lambda t, d: glasses_goose(t, d))

    # ============================================================== AGE 6 — SWEATER
    S('d1', None, 'living', [a('kid6', 760, 1000, 1.5, D=dict(cost='shirt', top='4f8fc4'), mood='happy', yaw=35, pose='cheer'), a(G, 1200, 1000, 1.5, d=-1, pose='grab', mood='smile', yaw=35, holdf='sweater')], IN)
    S('d1', 'itchy', 'living_cu', [a('kid6', 900, 1040, 2.2, mood='pain', yaw=5, pose='rub', keys=K((.35, dict(tilt=-8)), (.6, dict(tilt=8)), ('weighs', dict(pose='arms0', mood='strain', cr=.3, dur=.5)), ('turkey', dict(cr=.55, mood='shock')),))], IN, shake=(('turkey', 16, .3),))
    S('d2', None, 'living_cu', [a('kid6', 960, hy=540, s=2.4, mood='worry', yaw=20, pitch=10, pose='arms0', cr=.4)], IN)
    S('d3', None, 'living', [lambda t, d: with_(p.armchair, 960, 1090, 2.0), a(G, 960, 1090, 1.9, pose='sit', mood='dry', yaw=0, holdf='needles', keys=K((0, dict(pose='knit', cr=.62)),)), lambda t, d: with_(lambda: p.armchair(False), 960, 1090, 2.0)], IN)
    S('d4', None, 'living', [a('kid6', 420, 1000, 1.45, mood='smile', yaw=10, pose='idle'), a('kid9', 900, 1000, 1.45, mood='strain', yaw=10, pose='arms0', cr=.12, y_=0, keys=K((0, dict(jy=0)),)), a('teen', 1420, 1000, 1.4, D=dict(T=140, L=125), mood='worry', yaw=-10, pose='arms0', cr=.2)], L2R)
    S('d5', None, 'yard_low', [a('kid6', 300, 1010, 1.8, mood='smile', yaw=45, walk=2.6, keys=K((0, dict(x=1500, dur=3, ez='lin')),))], W, fx=lambda t, d: p.hspeed(10, .3))
    S('d5', 'climb', 'patch', [lambda t, d: r.part(r.thick(r.P((960, 1200), (960, -100)), 60), '8d6138', 8), a('kid6', 960, 900, 1.8, mood='determined', yaw=0, pose='panic', shadow=0, keys=K((.2, dict(y=780, fy=-.3)), (.5, dict(y=640, fy=-.9, by=-.3)), (.8, dict(y=520, by=-.9)),))], UP)
    S('d5', 'sleep', 'bed', [lambda t, d: bed_back(), a('kid6', 1010, 850, 1.7, mood='sleep', yaw=10, rot=-84, shadow=0, pose='stand'), lambda t, d: bed_front(t)], IN, fx=lambda t, d: p.zzz(720, 500, t))
    S('d6', None, 'laundry', [a('mom', 560, 1010, 1.6, pose='carry', mood='smile', yaw=45, holdf='sweater', keys=K(('puts', dict(pose='reach')), ('washing', dict(holdf=None, pose='hips', mood='proud')),))], IN)
    S('d6', 'machine.', 'laundry', [a('mom', 420, 1010, 1.6, pose='hips', mood='shock', yaw=45, keys=K((.5, dict(pose='cover', mood='scared')),)), lambda t, d: washer_shake(t)], (960, 560, 1.1, 960, 600, 1.4), shake=((0, 16, 3.0), (.5, 26, 2.0), (1.0, 30, 1.5)))
    S('d7', None, 'laundry', [a('mom', 960, hy=430, s=2.3, pose='lift', mood='scream', yaw=0, keys=K((.2, dict(pose='carry', holdf='sweater', fy=.5)), ('thing', dict(pose='talk2')),))], FAST, shake=((.1, 14, 1.2),), fx=F(lambda t, d: p.lines(960, 430, 380, 760, 16, 12, a=.5, ph=t)))
    S('d8', None, 'living', [lambda t, d: with_(p.armchair, 960, 1090, 2.0), a(G, 960, 1090, 1.9, pose='sit', mood='dry', yaw=0, holdf='needles', keys=K((0, dict(pose='knit', cr=.62)), ('good', dict(mood='smug', tilt=5)))), lambda t, d: with_(lambda: p.armchair(False), 960, 1090, 2.0)], IN)

    # ============================================================== AGE 7 — THE CALL
    S('e1', None, 'valley', [a('kid6', 760, 1000, 1.5, yaw=150, mood='smile'), a(G, 1130, 1000, 1.5, yaw=-150, pose='cane')], IN)
    S('e1', 'name', 'valley', [cow(960, 960, .55, 1, look=.2)], (960, 700, 1.3, 960, 720, 1.6))
    S('e2', None, 'valley', [a('kid6', 680, 1080, 2.1, yaw=35, mood='worry', pose='cup'), a(G, 1440, 1080, 1.9, d=-1, pose='cane', mood='dry', yaw=35, holdf='cane')], IN)
    S('e3', None, 'valley', [a(G, 960, hy=430, s=2.4, d=-1, mood='dry', yaw=25, pose='talk', keys=K(('cow', dict(pose='shrug', mood='smug')),))], IN)
    S('e4', None, 'valley', [a('kid6', 860, 1080, 2.2, yaw=35, mood='determined', pose='breath', keys=K((.1, dict(pose='roar', mood='shout')),))], IN, fx=sh(1010, 560, .1, n=2))
    S('e5', None, 'valley', [a(G, 960, hy=430, s=2.4, d=-1, mood='serious', yaw=25, pose='pointlow', gy=.8)], IN)
    S('e6', None, 'valley', [a('kid6', 800, 1080, 2.3, yaw=35, mood='angry', pose='breath', keys=K((.08, dict(pose='roar', mood='scream')),))], FAST, fx=sh(980, 560, .08), shake=((.1, 14, 1.0),))
    S('e7', None, 'valley', [lambda t, d: [r.part(r.rr(200, 700, 1500, 34, 6), 'f1e2c8', 7), [r.part(r.rr(x, 600, 60, 620, 8), 'f1e2c8', 7) for x in (330, 760, 1190, 1600)]], lambda t, d: bird(t, d)], IN)
    S('e8', None, 'valley', [a('kid6', 560, 1050, 1.8, yaw=35, mood='shout', pose='roar', keys=K((.7, dict(pose='breath', mood='closed')), (1.0, dict(pose='roar', mood='scream')))), a(G, 1330, 1050, 1.7, d=-1, pose='chin', mood='think', yaw=35)], IN, fx=F(sh(700, 640, 0, du=.6), sh(700, 640, 1.0, du=1)))
    S('e8', 'fall', 'valley', [a('kid9', 860, 1080, 2.2, D=dict(T=120, L=95), yaw=30, mood='closed', pose='stand', keys=K(('take', dict(mood='determined')), ('one', dict(pose='breath', mood='closed', dur=1.1, ez='ease', lean=-18)),))], FAST, sh=1)
    S('e9', None, 'valley', [a('kid9', 760, 1080, 2.5, D=dict(T=120, L=95), yaw=35, mood='scream', pose='breath', keys=K((.05, dict(pose='roar', dur=.12)), ('COME', dict(lean=26, hdx=20)),))], FAST, fx=F(sh(980, 520, 0, n=6), rays(.45, 'fff0c0', 900, 540)), shake=((0, 34, 1.4), ('COME', 38, 1.6)))
    S('e10', None, 'kit_table', [goose(960, 850, 1.7, -1, ext=.1, wing=.9, angry=-.5), 'FG'], IN, shake=((0, 40, 1.8),), fx=lambda t, d: [with_(p.tomato, 700 + i * 140, 200 + 500 * t * t, 1.2, t * 300) for i in range(4)])
    S('e10', 'hay', 'yard', [lambda t, d: hayfall(t, d)], (700, 560, 1.15, 760, 560, 1.3), shake=((0, 18, .6),))
    S('e10', 'over', 'valley', [cow(960, 860, .16, 1, 960, 1000, .7, walk=2.4, gal=1)], (960, 600, 1.1, 960, 620, 1.35))
    S('e11', None, 'valley', [*[cow(180 + (i * 331 % 1560), 700 + i * 17, .2 + i * .012, 1 if i % 2 else -1, 120 + (i * 331 % 1700), 830 + i * 22, .42 + i * .035, walk=2.2 + i % 3 * .3, gal=1, patch=i % 3 + 1 if i % 3 else 0) for i in range(15)]], OUT, shake=((0, 12, 3.0),), fx=lambda t, d: [p.puff(200 + i * 230, 1000, (t * 1.2 + i * .23) % 1, 1.3, seed=i * 2, c='e8c79a') for i in range(8)])
    S('e12', None, 'valley', [*[cow(150 + i * 420, 860, .62, 1 if i % 2 else -1, patch=i % 3) for i in range(5)], a(G, 760, 1080, 1.9, mood='dry', yaw=35, pose='cane', hold=None), a('kid9', 1260, 1080, 1.9, D=dict(T=120, L=95), d=-1, mood='grin', yaw=30, pose='shrug')], IN)

    # ============================================================== AGE 8 — SCARECROW
    k8 = dict(T=122, L=98)
    S('f1', None, 'patch', [scare(960, 1010, 1.75)], (960, 620, 1.35, 960, 520, 1.1), sh=.6)
    S('f2', None, 'patch', [scare(960, 1010, 1.65, spins=(('spins', 1.6, 2),))], IN)
    S('f3', None, 'patch_cu', [a(G, 1230, 1100, 2.0, d=-1, mood='smug', yaw=30, pose='pointlow'), a('kid9', 640, 1100, 2.0, D=k8, mood='smile', yaw=35)], IN)
    S('f4', None, 'patch', [scare(1130, 1010, 1.65, spins=(('left+.1', 1.5, 1.5),)), a('kid9', 700, 1010, 1.7, D=k8, mood='smile', yaw=45, pose='stand', keys=K(('push', dict(pose='reach', dur=.2)), ('spins', dict(pose='hips', mood='smug', yaw=0)), ('slaps', dict(lean=30, hdx=34, mood='pain', dur=.08, x=760)), ('back', dict(pose='rub', lean=10, hdx=0)),))], IN, fx=boom(640, 560, 'slaps', 1.1), shake=(('slaps', 28, .4),))
    S('f5', None, 'patch_cu', [a('kid9', 900, hy=480, s=2.5, D=k8, mood='shout', yaw=20, pose='rub', keys=K(('Why', dict(pose='point', mood='angry')),))], IN)
    S('f6', None, 'patch_cu', [a(G, 960, hy=430, s=2.4, mood='serious', yaw=-20, pose='talk', keys=K(('Duck', dict(pose='pointlow', mood='dry')),))], IN)
    S('f7', None, 'patch', [scare(1130, 1010, 1.65, spins=(('Push', .7, .5), ('Push2', .7, .5), ('Push3', .8, 1),)), a('kid9', 700, 1010, 1.7, D=k8, mood='determined', yaw=45, pose='guard', keys=K(('Push', dict(pose='reach', dur=.1)), ('Bonk', dict(lean=28, hdx=30, mood='pain', dur=.07)), ('Push2-.1', dict(pose='reach', mood='determined', dur=.1)), ('Bonk2', dict(lean=30, hdx=34, mood='pain', dur=.07)), ('Push3-.1', dict(pose='reach', mood='angry', dur=.1)), ('Spin3', dict(pose='guard')), ('Duck', dict(pose='cover', cr=.75, mood='wow', dur=.12)), ('Duck+.5', dict(mood='grin')),))], IN, fx=F(boom(660, 560, 'Bonk', 1), boom(660, 560, 'Bonk2', 1), lambda t, d: r.ln(12, (400, 520), (900, 500), c='ffffff', a=max(0, .8 - abs(t - T_('Duck') - .1) * 5))), shake=(('Bonk', 24, .3), ('Bonk2', 26, .3)))
    S('f8', None, 'yard_fall', [scare(1180, 1000, 1.45, spins=((0, 5, 14),)), a('kid9', 690, 1000, 1.5, D=k8, mood='grin', yaw=45, pose='guard', keys=[(.25 * i, dict(pose=['reach', 'cover', 'swing1', 'sneak'][i % 4], cr=[.1, .7, .15, .55][i % 4], dur=.12)) for i in range(18)])], IN, fx=lambda t, d: p.hspeed(8, .3))
    S('f9', None, 'farm_night', [], (960, 560, 1.0, 860, 560, 1.25))
    S('f9', 'thirsty', 'bed', [a('kid9', 820, 1000, 1.7, D=dict(cost='shirt', top='8fb0e0', T=122, L=98), mood='dry', yaw=20, pose='rub', keys=K(('look', dict(yaw=60, pose='stand', mood='neutral')),))], L2R)
    S('f9', 'window', 'bed_win', [a('kid9', 640, 1200, 2.4, D=dict(cost='shirt', top='8fb0e0', T=122, L=98), yaw=125, mood='neutral')], IN)
    S('f10', None, 'patch_night', [scare(1080, 940, 1.3, empty=True)], (960, 560, 1.0, 1020, 640, 1.35))
    S('f11', None, 'ridge', [walker(500, 860, .9, 1300)], (960, 560, 1.0, 960, 620, 1.12), sh=1)
    S('f11', 'Slowly', 'ridge', [walker(1250, 900, 1.35, 700, d=-1)], IN, sh=1)
    S('f12', None, 'bed', [a('kid9', 960, hy=520, s=2.4, D=dict(cost='shirt', top='8fb0e0', T=122, L=98), mood='scared', yaw=-25, pose='cup', keys=K(('scarecrow', dict(pose='point', yaw=45)),))], IN, sh=1)
    S('f13', None, 'bed', [lambda t, d: door_snore(t, d), a('kid9', 560, 1010, 1.8, D=dict(cost='shirt', top='8fb0e0', T=122, L=98), mood='worry', yaw=50, pose='chin', keys=K(('snoring', dict(mood='dry')),))], IN)
    S('f14', None, 'patch_morn', [scare(960, 1010, 1.65), a('kid9', 440, 1010, 1.6, D=k8, mood='think', yaw=45, pose='chin')], IN)
    S('f14', 'fresh', 'patch_morn', [scare(960, 1290, 4.2), lambda t, d: [r.part(r.ell(x, y, a_, b_), 'b58a4e', 5, .2) for x, y, a_, b_ in [(830, 962, 84, 20), (880, 925, 26, 14), (800, 915, 17, 12), (1100, 962, 92, 20), (1050, 922, 24, 13), (1130, 910, 30, 15)]]], (960, 1050, 1.0, 960, 1180, 1.15) if False else (960, 540, 1.0, 960, 760, 1.18))
    S('f15', None, 'patch_cu', [a('kid9', 960, hy=480, s=2.4, D=k8, mood='worry', yaw=30, pose='idle', keys=K(('walking', dict(pose='point', mood='scared', yaw=-30)),))], IN)
    S('f16', None, 'patch_cu', [a(G, 960, hy=430, s=2.5, mood='dry', yaw=8)], IN)
    S('f17', None, 'patch', [scare(1200, 1010, 1.6, wob=1), a('kid9', 720, 1010, 1.7, D=k8, mood='smile', yaw=30, pose='cheer', keys=K(('stretch-.7', dict(tilt=18, lean=16, dur=.5)), ('stretch', dict(tilt=-18, lean=-16, dur=.5)),))], IN)

    # ============================================================== AGE 9 — DONUTS
    S('g1', None, 'hillroad', [donuts_line(0), a(G, 420, 1010, 1.5, pose='pointup', mood='smile', yaw=40, fy=-.8), a('kid9', 760, 1010, 1.5, mood='wow', yaw=30, pitch=14, gy=-.8, keys=K((1.2, dict(mood='happy', pose='cheer')),))], IN)
    S('g2', None, 'hillroad', [donuts_line(0), a(G, 960, hy=470, s=2.2, mood='smug', yaw=15, pose='talk', keys=K(('No', dict(pose='shrug', mood='dry')),))], IN)
    S('g3', None, 'hillroad', [a(G, 560, 1010, 1.7, pose='reach', fy=.25, fa=35, fk='grip', mood='dry', yaw=40, holdf='broom'), a('kid9', 1240, 1010, 1.7, d=-1, mood='worry', yaw=35, keys=K(('broomstick', dict(pose='grab')),))], IN)
    S('g3', 'Then', 'hillroad', [cow(560, 980, 1.35, 1, look=.3), a('kid9', 1390, 1010, 1.7, d=-1, mood='shock', yaw=30, hold='broom', pose='hold')], IN)
    S('g4', None, 'hillroad', [donuts_line(1), rider(-200, 1650, 990, 1.15, mood='scream', donuts=0)], W, fx=lambda t, d: p.hspeed(12, .35))
    S('g4', 'hit', 'yard', [lambda t, d: with_(p.mailbox, 1260, 1000, 1.7, 0 if t < T_('mailbox') else -26 * back((t - T_('mailbox')) / .25)), a('kid9', 380, 900, 1.6, mood='scream', pose='panic', rot=20, shadow=0, hold='broom', keys=K((0, dict(x=1060, y=860, rot=80, dur=.55, ez='lin')), ('mailbox', dict(mood='pain', rot=95, dur=.1)), ('mailbox+.35', dict(y=1080, dur=.3, ez='in')),))], W, fx=F(boom(1180, 700, 'mailbox', 1.4), lambda t, d: with_(p.letters, 1300 + 500 * max(0, t - T_('mailbox')), 660 - 300 * max(0, t - T_('mailbox')) + 500 * max(0, t - T_('mailbox')) ** 2, 1.2, 200 * t)), shake=(('mailbox', 36, .5),))
    S('g5', None, 'hillroad', [donuts_line(1), rider(-100, 1500, 960, 1.25, mood='determined', donuts=1, grow=9)], W, fx=lambda t, d: (p.hspeed(16, .4), [p.puff(-100 + 1600 * (t / d) - 200 - i * 90, 960, (t * 2 + i * .3) % 1, 1, seed=i * 2, c='e8c79a') for i in range(4)]), shake=((0, 6, 4),))
    S('g5', 'nine', 'hillroad', [a('kid9', 860, 1100, 2.2, mood='proud', yaw=20, pose='cheer', holdf='broom9', fa=-10, keys=K((0, dict(fy=-.35, fx=.7)),))], FAST, fx=rays(.25))
    S('g6', None, 'hillroad', [cow(360, 1010, 1.3, 1, look=.2), a('kid9', 1050, hy=480, s=2.3, d=-1, mood='happy', yaw=10, pose='cheer', holdf='broom9', fa=-38, fx=.75, fy=-.6, keys=K((.3, dict(jy=-40, dur=.15)), (.45, dict(jy=0)), (.8, dict(jy=-50, dur=.15)), (.95, dict(jy=0)),))], IN)
    S('g7', None, 'hillroad', [cow(330, 800, .95, 1), a('kid9', 690, 800, 1.0, mood='smile', yaw=30, pose='wave', hold='broom9', ba=150), lambda t, d: thecar(t, d)], W)

    # ============================================================== AGE 11 — THE DOOR
    k11 = dict(T=142, L=128, A=78)
    S('i1', None, 'farm_storm', [], IN, fx=rain, shake=(('rips', 24, .8),), over=lambda t, d: flash(t, (.5, 'big', 'rips')))
    S('i1', 'rips', 'barn', [lambda t, d: barn_doors(t, ease(t / .4) * (.8 + .2 * sin(t * 14)))], FAST, shake=((0, 26, 1.5),), over=lambda t, d: flash(t, (.2,)))
    S('i2', None, 'barn_cu', [a(G, 960, hy=430, s=2.3, mood='shout', yaw=25, pose='point', keys=K(('Hold', dict(pose='swing1', mood='scream')),))], FAST, shake=((0, 12, 1.5),), fx=sh(1100, 430, 0, n=3), over=lambda t, d: flash(t, (.6,)))
    S('i3', None, 'barn', [lambda t, d: barn_doors(t, .55 - .45 * ease((t - T_('shoulder')) / .3) + .8 * ease((t - T_('throws')) / .15)), a('teen', 560, 1000, 1.7, D=k11, mood='determined', yaw=50, walk=3, keys=K((0, dict(x=880, dur=.6, ez='lin')), ('shoulder', dict(walk=0, pose='brace', mood='strain')), ('throws', dict(pose='panic', x=420, rot=-24, mood='shock', dur=.3, ez='out')),))], W, shake=(('shoulder', 18, .4), ('throws', 40, .6)), fx=boom(960, 620, 'throws', 1))
    S('i4', None, 'barn_cu', [a('teen', 900, hy=470, s=2.4, D=k11, mood='scream', yaw=35, pose='brace', keys=K(('too', dict(mood='cry', tilt=6)),))], IN, shake=((0, 12, 2.0),), over=lambda t, d: flash(t, (.3,)))
    S('i5', None, 'barn', [lambda t, d: barn_doors(t, .3 - .2 * ease((t - 1) / .6)), a(G, 380, 1000, 1.65, mood='serious', yaw=55, walk=1.0, keys=K((0, dict(x=700, dur=1.1, ez='lin')), (1.1, dict(walk=0, pose='brace')),)), a('teen', 930, 1000, 1.65, D=k11, mood='strain', yaw=50, pose='brace', keys=K(('shoulder', dict(yaw=-35, mood='wow')),))], IN, shake=((0, 7, 4),), over=lambda t, d: flash(t, (2.2,)))
    S('i5', 'even', 'barn_cu', [a(G, 900, hy=440, s=2.4, mood='serious', yaw=30, pose='brace', keys=K((.3, dict(mood='soft')),))], IN)
    S('i6', None, 'barn_cu', [a('teen', 1330, hy=540, s=2.0, D=k11, d=-1, mood='worry', yaw=40, pose='stand'), a(G, 640, hy=440, s=2.1, mood='soft', yaw=40, pose='brace', keys=K(('Just', dict(mood='serious')),))], IN, sh=1)
    S('i7', None, 'barn', [lambda t, d: barn_doors(t, .08), a(G, 640, 1000, 1.7, mood='serious', yaw=50, pose='brace'), a('teen', 930, 1000, 1.7, D=k11, mood='strain', yaw=50, pose='brace', keys=K(('stop', dict(mood='closed')), ('plant', dict(mood='determined', cr=.38)),))], IN, shake=((0, 5, 5),))
    S('i7', 'And', 'barn_cu', [a('teen', 900, hy=460, s=2.6, D=k11, mood='determined', yaw=30, pose='brace')], FAST, sh=1, shake=((0, 5, 3),))
    S('i8', None, 'farm_storm', [], (900, 500, 1.3, 960, 540, 1.05), fx=rain, over=lambda t, d: flash(t, (.3, 1.4, 1.6)))
    S('i9', None, 'farm_dawn', [], IN)
    S('i9', 'Behind', 'barn_dawn', [cow(860, 960, 1.15, 1, sleep=1), goose(800, 735, 1.1, 1, sleep=1)], IN, fx=lambda t, d: (p.zzz(1080, 500, t), p.zzz(880, 420, t + .7)))
    S('i10', None, 'barn_dawn', [a('teen', 1060, 1010, 1.8, D=k11, d=-1, mood='dry', yaw=25, pose='arms0', keys=K(('head', dict(mood='touched', hdy=10, gy=-.6)),)), a(G, 700, 1010, 1.75, mood='soft', yaw=40, pose='stand', keys=K(('puts', dict(fx=.8, fy=-.98, fa=20, fk='flat', dur=.5, ez='ease')),))], IN)
    S('i11', None, 'barn_dawn', [a(G, 640, 1080, 2.1, mood='proud', yaw=20, fx=.9, fy=-.05, fa=20, fk='flat', pose='talk'), a('teen', 1130, 1080, 2.1, D=k11, d=-1, mood='smile', yaw=20)], OUT)

    # ============================================================== AGE 13 — SNOWBALLS
    k13 = dict(T=150, L=138, A=82); vil = [f'c{i}' for i in (1, 4, 7, 10, 13)]
    S('j1', None, 'snow_st', [a('teen', 960, 1000, 1.4, D=k13, yaw=10, mood='smile', walk=1.4, keys=K((0, dict(y=1010, dur=3)),))], W, fx=snow)
    S('j1', 'Fourteen', 'snow_st', [*[a(vil[i % 5], 170 + i * 122, 850 + (i % 3) * 40, 1.1, yaw=10, mood=['smug', 'angry', 'grin'][i % 3], pose=['swing0', 'hips', 'grab'][i % 3], holdf='snowball' if i % 3 != 1 else None, D=dict(T=115, L=95, A=66)) for i in range(14)], lambda t, d: None], L2R, fx=snow)
    S('j1', 'you', 'snow_cu', [a('teen', 960, hy=460, s=2.3, D=k13, yaw=0, mood='neutral')], IN, fx=snow)
    S('j2', None, 'snow_cu', [a('teen', 960, hy=460, s=2.3, D=k13, yaw=15, mood='dry', pose='shrug', keys=K(('brought', dict(pose='guard', holdf='lidD', mood='smug')),))], IN, fx=snow)
    S('j3', None, 'snow_st', [a('teen', 620, 1010, 1.7, D=k13, yaw=45, pose='guard', mood='determined', holdf='lidD', keys=K(('Block', dict(fx=1.0, dur=.08)), ('Block+.2', dict(fx=.7)), ('Block2', dict(fx=.95, fy=-.5, dur=.08)), ('Block2+.2', dict(fx=.7, fy=0)), ('Duck', dict(cr=.8, dur=.1)),)), *[a(vil[i % 5], 1250 + i * 130, 960 + (i % 2) * 40, 1.25, d=-1, yaw=45, mood='angry', pose='swing0', D=dict(T=115, L=95, A=66), keys=[(.3 * j + .2 * i, dict(pose='swing1' if j % 2 else 'swing0', dur=.12)) for j in range(12)]) for i in range(5)], *[fly(p.snowball, .22 * i, .38, 1300 + (i * 61 % 500), 700, 760 - (i % 3 == 2) * 700, 640 + (i * 83 % 240) - (i % 3 == 2) * 300, 70, 1, 1.3) for i in range(24)]], IN, fx=F(snow, *[puff(790, 640 + (i * 83 % 240), .22 * i + .38, .5, .35, i, 'ffffff') for i in range(24) if i % 3 != 2]), shake=(('Block', 14, .3), ('Block2', 14, .3)))
    S('j3', 'Everybody', 'snow_cu', [a('teen', 960, hy=460, s=2.3, D=k13, yaw=20, mood='smug', pose='guard', holdf='lidD', keys=K(('duck2', dict(cr=.9, dur=.1)), ('duck2+.5', dict(cr=.1)),)), *[fly(p.snowball, f'duck2+{.12 * i:.2f}', .3, 1900, 380 + 30 * i, -100, 300 + 40 * i, 0, 2, 2.4) for i in range(4)]], IN, fx=snow)
    S('j4', None, 'snow_cu', [a('teen', 960, hy=460, s=2.5, D=k13, yaw=10, mood='closed', pose='stand', keys=K(('breathe', dict(pose='breath', lean=-16, dur=.9, ez='ease')),))], FAST, fx=snow, sh=.9)
    S('j5', None, 'snow_st', [a('teen', 700, 1060, 2.1, D=k13, yaw=30, mood='scream', pose='roar', holdf='lidD')], FAST, fx=F(snow, sh(880, 560, 0, n=6), rays(.5, 'ffffff', 800, 540)), shake=((0, 40, 1.4),))
    S('j6', None, 'snow_st', [*[a(vil[i % 5], 700 + i * 70, 830 + (i % 4) * 45, 1.05, yaw=60, mood='scream', pose='panic', walk=3.2, wphase=i * .3, D=dict(T=115, L=95, A=66), keys=K((0, dict(x=2100 + i * 60, dur=2.0, ez='lin')),)) for i in range(12)], a('c0', 500, 1010, 1.35, yaw=60, mood='scared', pose='panic', walk=3, keys=K(('Two', dict(x=2200, dur=1.6, ez='lin')),)), a('c6', 330, 1030, 1.35, yaw=60, mood='scared', pose='panic', walk=3, keys=K(('Two', dict(x=2050, dur=1.6, ez='lin')),))], W, fx=snow)
    S('j6', 'A', 'snow_cu', [lambda t, d: snowman(t)], IN, fx=snow)
    S('j7', None, 'snow_st', [a('nora', 960, 1010, 1.5, yaw=-10, mood='dry', pose='stand', holdf='snowball')], (960, 540, 1.0, 960, 620, 1.35), fx=snow)
    S('j7', 'eating', 'snow_cu', [a('nora', 960, hy=460, s=2.4, yaw=5, mood='smug', pose='chin', holdf='snowball', keys=K((.5, dict(mood='closed', mo=.4)), (.9, dict(mood='dry')),))], IN, fx=snow)
    S('j8', None, 'snow_cu', [a('nora', 960, hy=460, s=2.4, yaw=15, mood='wow', pose='idle', keys=K(('want', dict(mood='grin', pose='point')),))], IN, fx=snow)
    S('j9', None, 'snow_st', [a('teen', 780, 1010, 1.65, D=k13, yaw=20, mood='smile', pose='shrug', holdf=None), a('nora', 1180, 1010, 1.65, d=-1, yaw=20, mood='dry', pose='crossed')], IN, fx=snow)

    # ============================================================== AGE 15 — SCHOOL
    # ---- the short message in the middle
    S('x1', None, 'yard', [a(G, 800, 1010, 1.7, yaw=20, mood='smile', pose='cane', holdf='cane', keys=K(('Do', dict(mood='grin', yaw=5)),)), goose(1330, 1010, 1.7, -1, keys=K(('animation', dict(ext=.2)),))], FAST)
    S('x2', None, 'yard_cu', [a(G, 700, hy=440, s=2.2, yaw=12, mood='happy', pose='pointlow', keys=K(('Or', dict(mood='grin', yaw=22)),))], IN, fx=lambda t, d: cta_arrow(t))
    S('x3', None, 'yard_cu2', [a(G, 560, hy=470, s=2.0, yaw=28, mood='smug', pose='point', keys=K(('sale', dict(mood='grin')),))], IN, fx=lambda t, d: cta_book(t))
    S('x4', None, 'yard_fallcu', [goose(620, 1010, 3.0, 1, angry=.2, keys=K(('Gerald', dict(angry=1, ext=.15)),))], IN, fx=lambda t, d: cta_sub(t))
    S('k1', None, 'hall', [a('teen', 480, 1010, 1.55, yaw=35, mood='smile', walk=1.4, keys=K((0, dict(x=1060, dur=3.6, ez='lin')),)), *crowd((180, 1500, 1760), 960, 1.35, ['dry', 'think', 'wow'], 0)], W)
    S('k1', 'sweater', 'hall_cu', [a('teen', 960, hy=460, s=2.3, yaw=10, mood='proud', pose='hips')], (960, 800, 1.15, 960, 520, 1.1))
    S('k2', None, 'gym', [*crowd((240, 430, 1530, 1740), 930, 1.2, ['bored', 'dry'], 0), a('coach', 760, 1000, 1.4, yaw=25, mood='serious', pose='write', hold=None, holdf='clip'), lambda t, d: with_(p.scale, 1180, 1000, 1.3)], IN)
    S('k2', 'step', 'gym_cu', [lambda t, d: with_(lambda: p.scale(0, 3 * ease((t - .9) / .3)), 960, 1010, 1.6), a('teen', 600, 1010, 1.65, yaw=35, mood='neutral', walk=1.2, keys=K((0, dict(x=940, dur=.8, ez='lin')), (.8, dict(walk=0, y=940, dur=.12)),)), a('coach', 1500, 1010, 1.6, d=-1, yaw=30, mood='dry', pose='write', holdf='clip')], IN)
    S('k3', None, 'gym_cu', [lambda t, d: with_(lambda: p.scale(1 if t > .25 else 0, 9 * t), 960, 1130, 2.4, 3 * sin(t * 40) * max(0, 1 - t)), a('teen', 900, 1030, 2.0, yaw=20, mood='worry', keys=K((.25, dict(y=1060, mood='shock', dur=.08)),))], (1040, 400, 1.2, 1060, 380, 1.45), fx=F(boom(1140, 340, .3, 1.2), lambda t, d: p.sparks(1140, 340, (t - .3) / .7)), shake=((.25, 30, .5),))
    S('k4', None, 'gym_cu', [a('coach', 960, hy=430, s=2.2, yaw=-20, mood='shock', pose='chin', keys=K(('what', dict(mood='worry', pose='talk')),))], IN)
    S('k5', None, 'gym_cu2', [a('teen', 960, hy=450, s=2.4, yaw=15, mood='dry', pose='shrug')], IN)
    S('k6', None, 'gym', [*[a(f'c{i}', 960 + i * 165, 890 + (i % 3) * 60, 1.3, d=-1, yaw=45, mood='angry', pose='swing0', holdf='dodge', keys=K(('throws', dict(pose='swing1', holdf=None, dur=.14)),)) for i in range(6)], a('teen', 330, 1000, 1.5, yaw=45, mood='neutral', keys=K(('Twelve', dict(mood='shock')),)), *[fly(lambda i=i: p.dodge(['d8302a', 'e8a020', '3a8fc4'][i % 3]), f'throws+{.03 * i:.2f}', 1.2, 1000 + i * 80, 620 + (i % 3) * 60, 560 + (i % 4) * 40, 480 + i * 34, 90, .9, 1.2) for i in range(12)]], W)
    S('k7', None, 'gym_cu', [a('teen', 960, hy=450, s=2.4, yaw=10, mood='worry', keys=K(('lunch-.3', dict(pose='guard', holdf='tray', mood='determined')),))], IN)
    S('k7', 'tray.', 'gym', [a('teen', 760, 1010, 1.8, yaw=45, mood='determined', pose='guard', holdf='tray', keys=[(.11 * i, dict(fx=[.7, .95][i % 2], fy=[0, -.5, .3, -.2, .5, -.7][i % 6], cr=[.2, .1, .5][i % 3], dur=.08)) for i in range(16)]), *[fly(lambda i=i: p.dodge(['d8302a', 'e8a020', '3a8fc4'][i % 3]), .11 * i - .2, .22, 2000, 480 + (i * 97 % 400), 1130, 560 + (i * 61 % 260), 0, 1.5, 1.4) for i in range(12)], *[fly(lambda i=i: p.dodge(['d8302a', 'e8a020', '3a8fc4'][i % 3]), .11 * i + .02, .5, 1130, 560 + (i * 61 % 260), 1400 + (i * 137 % 700), -200, 0, 1.4, 1.1) for i in range(12)]], IN, fx=F(*[boom(1130, 560 + (i * 61 % 260), .11 * i + .02, .6) for i in range(12)], lambda t, d: p.hspeed(12, .3)), shake=((0, 16, 1.8),))
    S('k8', None, 'gym_cu', [a('coach', 960, hy=430, s=2.3, yaw=-15, mood='scream', pose='panic', keys=K(('learn', dict(pose='point')),))], FAST, shake=((0, 18, 1.4),), fx=sh(820, 440, 0, -1, n=3))
    S('k9', None, 'gym_cu2', [a('teen', 960, hy=450, s=2.5, yaw=5, mood='dry')], IN)
    S('k10', None, 'gym_cu', [a('coach', 960, hy=430, s=2.2, yaw=15, mood='serious', pose='write', holdf='clip', gy=1, keys=K(('underlines', dict(mood='determined')),))], IN)
    S('k10', 'underlines', 'gym_cu', [lambda t, d: clip_soup(t, d)], IN)
    S('k11', None, 'gym', [a('champ', 1220, 1000, 1.55, d=-1, yaw=30, mood='smug', pose='talk', holdf='sword'), a('teen', 700, 1000, 1.5, yaw=35, mood='wow', keys=K(('hands', dict(pose='reach', holdf='sword', mood='smile')),)), *crowd((180, 360, 1620, 1800), 900, 1.1, ['wow', 'smile'], 0)], IN)
    S('k12', None, 'gym_cu2', [a('teen', 900, hy=450, s=2.3, yaw=20, mood='think', pose='hold', holdf='sword', gx=.6, keys=K(('spoon', dict(mood='smug', fx=.6, fy=0)),))], IN)
    S('k13', None, 'gym', [a('champ', 1370, 1000, 1.7, d=-1, yaw=45, mood='shock', pose='guard', holdf='swordF', fa=-10, keys=K(('Right', dict(lean=-14, mood='scared')), ('Over', dict(lean=-22, holdf=None, pose='panic')),)), a('teen', 760, 1000, 1.7, yaw=45, mood='dry', pose='swing0', holdf='swordF', keys=K(('Left', dict(pose='swing1', fa=-50, dur=.1)), ('Right', dict(fa=60, fy=.4, dur=.1)), ('Over', dict(pose='swing0', dur=.1)), ('top', dict(pose='swing1', dur=.1)),)), fly(p.sword, 'top', 1.2, 1140, 520, 1500, -300, 100, 1.4, 1, 900)], FAST, fx=F(boom(1080, 640, 'Left', .8), boom(1090, 700, 'Right', .9), boom(1080, 520, 'top', 1.3), lambda t, d: p.sparks(1000, 540, (t - T_('top')) / .6)), shake=(('Left', 12, .2), ('Right', 14, .2), ('top', 30, .4)))
    S('k14', None, 'gym_hoop', [lambda t, d: with_(p.sword, 1010, 560 + 60 * (1 - back(t / .3)), 2.2, 96 + 9 * sin(t * 16) * max(0, 1 - t))], IN, shake=((.05, 16, .4),))
    S('k15', None, 'gym_cu', [a('champ', 960, hy=440, s=2.3, yaw=-15, mood='shock', pose='shrug')], IN)
    S('k16', None, 'hall', [*crowd((240, 420, 620), 940, 1.35, ['shock', 'wow'], 40, keys=()), a('nora', 1100, 1010, 1.6, yaw=-20, mood='dry', pose='write', holdf='note')], IN)
    S('k16', 'taking', 'hall_cu', [a('nora', 960, hy=460, s=2.4, yaw=15, mood='think', pose='write', holdf='note', gy=.9)], IN)
    S('k17', None, 'hall', [a('nora', 700, 1080, 1.95, yaw=40, mood='serious', pose='pointlow', holdf=None, hold='note'), a('teen', 1220, 1080, 1.9, d=-1, yaw=30, mood='neutral')], IN)
    S('k18', None, 'hall_cu', [a('teen', 960, hy=450, s=2.3, yaw=-15, mood='smile', pose='shrug')], IN)
    S('k19', None, 'hall_cu', [a('nora', 960, hy=460, s=2.5, yaw=15, mood='determined', pose='crossed')], FAST, sh=.7)

    # ============================================================== NORA AT THE FARM
    S('l1', None, 'yard', [a('nora', 420, 1000, 1.45, yaw=35, mood='smile', walk=1.4, hold='note', keys=K((0, dict(x=720, dur=2.0, ez='lin')), (2.0, dict(walk=0, mood='wow')),)), goose(1300, 1000, 1.5, -1, keys=K(('Gerald', dict(ext=.3, wing=.4)),))], IN)
    S('l1', 'Gerald', 'yard_cu', [goose(900, 1130, 3.2, 1, keys=K((.1, dict(ext=.35, beak=1, wing=1)),))], FAST, sh=.9, fx=rays(.5, 'fff0c0', 1080, 380), shake=((.1, 20, .8),))
    S('l2', None, 'yard', [goose(420, 1000, 1.5, 1, ext=1, beak=1, wing=1, walk=3.4, keys=K((0, dict(x=1200, dur=1.9, ez='lin')),)), a('nora', 800, 1000, 1.55, yaw=35, pose='panic', mood='scream', walk=3.2, keys=K((0, dict(x=1640, dur=1.9, ez='lin')),))], W, fx=lambda t, d: p.hspeed(10, .3))
    S('l3', None, 'yard_cu', [a('teen', 960, hy=450, s=2.3, yaw=30, mood='shout', pose='point', keys=K(("Don't", dict(pose='panic')),))], IN, fx=sh(1100, 450, 0, n=2))
    S('l4', None, 'yard_cu2', [goose(480, 1090, 2.2, 1, ext=.5, wing=.6, keys=K((.5, dict(ext=1, beak=1, x=640)),)), a('nora', 1200, hy=460, s=2.2, d=-1, pose='guard', mood='determined', yaw=35, holdf='lidD', keys=K((.25, dict(yaw=-60, mood='wow')), (.62, dict(mood='scream', pose='panic', lean=20, dur=.08)),))], IN, fx=F(boom(980, 860, .62, 1), lambda t, d: p.feathers(980, 700, max(0, t - .62))), shake=((.62, 30, .4),))
    S('l5', None, 'kit_stove', [pr(p.pot, 1300, 1010, 2.0), a('nora', 780, 1000, 1.7, yaw=40, mood='determined', pose='lift', holdf='spoonL', keys=K((.6, dict(lean=6, mood='strain')), (1.0, dict(lean=30)), (1.3, dict(lean=2, mood='pain')), ('She2', dict(pose='arms0', mood='bored', holdf=None)),)), pr(lambda: p.spoon(420, 16, bowl=1.9), 720, 985, 1.0, 0, 'She2')], IN)
    S('l6', None, 'patch', [scare(1130, 1010, 1.65, spins=(('pushes', .9, 1.5),)), a('nora', 700, 1010, 1.65, yaw=45, mood='smile', pose='stand', keys=K(('pushes', dict(pose='reach', dur=.12)), ('scarecrow', dict(pose='hips', mood='smug')), ('scarecrow+.55', dict(lean=34, hdx=40, mood='pain', x=800, dur=.07)),))], IN, fx=boom(660, 520, 'scarecrow+.55', 1.2), shake=(('scarecrow+.55', 32, .4),))
    S('l7', None, 'patch', [a('nora', 980, 930, 1.6, yaw=0, rot=-84, mood='bored', dirt=.7, shadow=0, pose='hold', holdf='note', fx=.3, fy=.1), a('teen', 1520, 1010, 1.5, d=-1, yaw=30, mood='smile', pose='idle')], IN, fx=lambda t, d: p.feathers(700, 620, .5 + t * .08, 7))
    S('l8', None, 'patch_cu', [a('nora', 960, hy=460, s=2.3, yaw=10, mood='think', dirt=.6, pose='write', holdf='note', gy=.7, keys=K(('sword', dict(pose='pointup', mood='wow')), ('lance', dict(mood='shock')), ('war', dict(pose='talk2')),))], IN)
    S('l9', None, 'patch_cu', [a('teen', 960, hy=450, s=2.4, yaw=-10, mood='dry')], IN)
    S('l10', None, 'patch_cu', [a('nora', 900, hy=460, s=2.3, yaw=20, mood='shout', dirt=.6, pose='talk2', hold='note', keys=K(('sweater', dict(pose='point')), ('Dude', dict(mood='serious', pose='hold')),))], IN)
    S('l10', 'This2', 'patch', [a('nora', 760, 1010, 1.85, yaw=30, mood='scream', dirt=.6, pose='panic', keys=K(('warrior', dict(pose='point', mood='shout')),)), a('teen', 1220, 1010, 1.85, d=-1, yaw=25, mood='wow')], FAST, fx=F(rays(.3)), sh=.7)
    S('l11', None, 'patch_cu', [a('teen', 960, hy=450, s=2.3, yaw=-5, mood='laugh', pose='hips', talk=None, keys=K(("It's", dict(mood='smile', pose='shrug')),))], IN)
    S('l12', None, 'patch_cu', [a('teen', 1200, 1130, 2.1, d=-1, yaw=30, mood='wow', pose='idle', fx=.7, fy=.2), a('nora', 620, 1130, 2.1, yaw=40, mood='determined', dirt=.6, pose='reach', fx=.55, fk='grip', keys=K(('pulls', dict(fx=.2, lean=-14, dur=.5, ez='out')),)), lambda t, d: thread(t, T_('pulls'))], IN, sh=.8)
    S('l13', None, 'patch_cu', [mailcu], (960, 560, 1.0, 960, 500, 1.2), sh=.8, fx=lambda t, d: p.glow(960, 640, 700, 'ffffff', .3 * ease(t - T_('underneath'))))
    S('l14', None, 'patch_cu', [a('teen', 960, hy=450, s=2.5, D=dict(cost='mail', rip=1), yaw=0, mood='shock', gy=.9, keys=K((.6, dict(gy=0, mood='worry')),))], FAST, sh=.8)
    S('l15', None, 'patch_cu', [a(G, 960, hy=430, s=2.4, yaw=5, mood='serious')], IN, sh=1)
    S('l16', None, 'patch', [a('teen', 480, 1010, 1.55, D=dict(cost='mail', rip=1), yaw=45, mood='shock'), a('nora', 760, 1010, 1.55, yaw=45, mood='shock', dirt=.6), a(G, 1330, 1010, 1.65, d=-1, yaw=30, mood='serious', pose='cane', holdf='cane', keys=K(('cane', dict(pose='stand', holdf=None, dur=.5)), ('bent', dict(pose='hips', D_=0, dur=.5, rise=10)),))], IN, sh=.9)

    # ============================================================== THE REVEAL
    S('m1', None, 'patch', [scare(1180, 1010, 1.65, rot0=0), a(G, 300, 1010, 1.65, yaw=45, mood='serious', walk=1.5, keys=K((0, dict(x=1000, dur=2.0, ez='lin')), (2.0, dict(walk=0, pose='grab')),))], L2R, sh=.8)
    S('m1', 'pulls', 'patch', [lambda t, d: patch_open(t, d), a(G, 700, 1010, 1.65, yaw=45, mood='determined', pose='grab', keys=K((.1, dict(lean=-20, dur=.5)),))], IN, shake=((.3, 20, 3.0),), sh=.9, fx=F(puff(900, 980, .4, 1.6, 1.0, 2, 'd9b48a'), puff(1300, 980, .6, 1.6, 1.0, 4, 'd9b48a')))
    S('m2', None, 'patch_cu', [a('nora', 1140, hy=460, s=2.1, yaw=-20, mood='shock', dirt=.6, pose='panic'), a('teen', 600, hy=450, s=2.1, D=dict(cost='mail', rip=1), yaw=20, mood='shock')], IN)
    S('m3', None, 'armory', [], (960, 460, 1.35, 960, 540, 1.02))
    S('m3', 'The', 'armory', [a('teen', 860, 1080, 1.7, D=dict(cost='mail', rip=1), yaw=170, mood='wow')], FAST)
    S('m4', None, 'armory_cu', [a(G, 960, hy=430, s=2.2, yaw=20, mood='serious', pose='talk', keys=K(('Nobody', dict(mood='dry', pose='idle')), ("That's", dict(mood='proud')),))], IN)
    S('m5', None, 'armory_cu2', [lambda t, d: painting(960, 520, 2.0, 0, t, T_)], (900, 500, 1.0, 960, 520, 1.12))
    S('m5', 'every', 'armory', [a('nora', 640, 1040, 1.5, yaw=160, dirt=.6), a('teen', 960, 1040, 1.5, yaw=-160, D=dict(cost='mail', rip=1)), goose(1330, 1040, 1.4, -1, angry=.7, keys=K(('goose', dict(ext=.1, wing=.35, angry=1)),))], IN)
    S('m6', None, 'armory_cu2', [a('teen', 960, hy=450, s=2.3, D=dict(cost='mail', rip=1), yaw=-15, mood='think', pose='chin', keys=K(('scarecrow', dict(mood='shock', pose='idle')), ('That', dict(pose='point', mood='wow')),))], IN)
    S('m7', None, 'ridge', [walker(700, 900, 1.3, 1000)], IN, sh=1)
    S('m7', 'Every', 'armory_cu', [a(G, 960, hy=430, s=2.4, yaw=15, mood='soft', hat=1)], IN)
    S('m8', None, 'armory_cu2', [a('teen', 960, hy=450, s=2.3, D=dict(cost='mail', rip=1), yaw=-15, mood='shout', pose='talk2')], IN)
    S('m9', None, 'living', [lambda t, d: with_(p.armchair, 960, 1090, 2.0), goose(930, 1000, 1.7, 1, sleep=1), lambda t, d: with_(lambda: p.armchair(False), 960, 1090, 2.0)], IN, fx=lambda t, d: p.zzz(1130, 560, t))
    S('m10', None, 'armory_cu2', [a('teen', 960, hy=450, s=2.5, D=dict(cost='mail', rip=1), yaw=-20, mood='angry', pose='talk2', keys=K(('just', dict(mood='shout', pose='panic')), ('me', dict(mood='sad', pose='arms0')),))], FAST, sh=1)
    S('m11', None, 'armory_cu', [a(G, 960, hy=430, s=2.3, yaw=20, mood='soft', pose='idle', keys=K(('fight', dict(mood='serious', pose='talk')),))], IN, sh=.9)
    S('m11', 'help', 'kit_stove', [pr(p.crate, 770, 1000, 1.9), pr(p.pot, 1210, 1010, 2.0), a('kid6', 770, 856, 1.6, D=k5, mood='happy', yaw=45, pose='grab', fy=0, by=.1, hold='stir', keys=[(.35 * i, dict(bx=[.4, 1.0][i % 2], fx=[.45, 1.05][i % 2], dur=.3)) for i in range(8)]), a(G, 1600, 1000, 1.6, d=-1, mood='soft', yaw=35, pose='cane', holdf='cane')], OUT)
    S('m11', 'So', 'armory_cu', [a(G, 960, hy=430, s=2.5, yaw=20, mood='touched')], IN, sh=.9)
    S('m12', None, 'armory_cu2', [a('teen', 960, hy=450, s=2.5, D=dict(cost='mail', rip=1), yaw=-15, mood='touched', gy=.3)], IN, sh=.9)
    S('m13', None, 'armory', [a(G, 1130, 1060, 1.8, d=-1, yaw=30, mood='smug', pose='pointup', hat=1, keys=K(('Tomorrow', dict(pose='talk')), ('hat', dict(pose='pointup', fx=.2, fy=-.95)),)), a('teen', 640, 1060, 1.75, D=dict(cost='mail', rip=1), yaw=35, mood='wow')], IN)
    S('m14', None, 'armory_cu2', [a('teen', 960, hy=450, s=2.4, D=dict(cost='mail', rip=1), yaw=-15, mood='dry', pose='shrug')], IN)
    S('m15', None, 'armory_cu', [a(G, 960, hy=440, s=2.5, yaw=5, mood='dry', hat=1, pitch=-6, keys=K(('smiles', dict(mood='grin', dur=.6)),))], FAST, sh=1.0, fx=lambda t, d: glint(t - T_('scary')))

    # ============================================================== THE FAIR
    S('n1', None, 'fair', [*crowd((250, 420, 1480, 1660), 900, 1.05, ['smile', 'happy'], 0, ['stand', 'wave']), a('c3', 700, 960, 1.15, walk=1.2, yaw=40, mood='smile', keys=K((0, dict(x=1100, dur=4, ez='lin')),))], W)
    S('n1', 'pie', 'fair_cu', [lambda t, d: with_(p.ptable, 960, 1090, 1.9), ], L2R)
    S('n1', 'brass', 'fair_cu2', [a('c0', 520, 1010, 1.6, yaw=20, mood='closed', pose='hold', holdf='tuba', keys=band()), a('c6', 960, 1010, 1.6, yaw=0, mood='happy', pose='hold', holdf='drum', keys=band()), a('c9', 1400, 1010, 1.6, yaw=-20, mood='closed', pose='hold', holdf='tuba', keys=band())], IN, fx=lambda t, d: p.notes(960, 420, t))
    S('n1', 'And2', 'street_top', [lambda t, d: with_(p.wagon, 960, 930, 1.5), linda(960, 560, 270, 960, 560, 270, 'lin', roll=0)], (960, 560, 1.0, 960, 560, 1.2), env_='fair')
    S('n2', None, 'street_top', [lambda t, d: with_(p.wagon, 960, 1000, 2.0), linda(960, 500, 360, 960, 500, 360, 'lin', roll=0), a('c3', 1620, 1010, 1.25, d=-1, yaw=30, mood='serious', pose='crossed', D=dict(cap='2f4a74', cost='shirt', top='4a6a9a'))], UP, env_='fair')
    S('n3', None, 'fair', [lambda t, d: with_(p.bench, 960, 1010, 1.35), a(G, 960, 990, 1.4, yaw=5, mood='dry', pose='sit', hat=1, keys=K(('tips', dict(fx=.25, fy=-.9, fa=-90, fk='flat', mood='smug')),))], IN)
    S('n4', None, 'fair_cu', [a(G, 960, hy=460, s=2.3, yaw=25, mood='smug', hat=1, pose='talk')], IN)
    bn = lambda t, d: with_(p.bench, 1180, 1010, 1.35)
    S('n5', None, 'fair', [bn, a(G, 1180, 990, 1.4, d=-1, yaw=30, mood='dry', pose='sit', hat=1, keys=K(('leans', dict(lean=-24, tilt=-10, dur=.15)), ('leans+.6', dict(lean=0, tilt=0)),)), a('teen', 420, 1010, 1.5, yaw=45, mood='determined', pose='swing0', holdf='apple', keys=K(('throw', dict(pose='swing1', holdf=None, dur=.1)), ('leans+.3', dict(mood='shock')),)), fly(p.apple, 'apple', .55, 620, 560, 2000, 520, 40, 1.3, 1.3, 900)], IN)
    S('n6', None, 'fair', [bn, a(G, 1180, 990, 1.45, d=-1, yaw=20, mood='closed', pose='sit', hat=1, keys=K(('blocks', dict(fx=.6, fy=-.4, fa=-40, holdf='baguettS', dur=.1)),)), a('teen', 700, 1010, 1.55, yaw=45, mood='angry', pose='swing0', holdf='baguette', keys=K(('swing', dict(pose='swing1', fy=-.3, fa=0, dur=.12)), ('smaller', dict(mood='shock')),))], IN, fx=F(boom(980, 600, 'blocks', .8),), shake=(('blocks', 14, .3),))
    S('n7', None, 'fair', [lambda t, d: with_(p.bench, 960 + 420 * ease((t - T_('He')) / .3), 1010, 1.35), a(G, 960, 990, 1.4, yaw=0, mood='dry', pose='sit', hat=1, keys=K(('He', dict(x=1380, dur=.3)),)), a('teen', 960, -100, 1.5, yaw=20, mood='grin', pose='panic', shadow=0, keys=K(('drop', dict(y=250, dur=.4, ez='out')), ('He', dict(mood='shock')), ('He+.15', dict(y=1040, dur=.35, ez='in')), ('He+.5', dict(pose='lie', rot=80, y=960, x=700, mood='pain', dur=.1)),))], W, fx=F(boom(900, 960, 'He+.5', 1.2), puff(900, 990, 'He+.5', 1.3)), shake=(('He+.5', 30, .5),))
    S('n8', None, 'fair', [rider(-250, 1250, 1010, 1.2, mood='shout', who='teen', donuts=0)], W, fx=lambda t, d: p.hspeed(12, .3), shake=((0, 6, 3),))
    S('n8', "He's", 'fair', [rider(-1000, 300, 1010, 1.15, mood='shock', who='teen', donuts=0), rider(300, 2500, 1010, 1.2, mood='dry', who=G, donuts=0, patch=2, hat=1)], L2R, fx=lambda t, d: p.hspeed(16, .4))
    S('n9', None, 'fair_cu', [lambda t, d: with_(p.ptable, 960, 1180, 1.9), a('dorothy', 960, hy=440, s=1.9, yaw=20, mood='happy', pose='wave', keys=()), ], IN)
    S('n10', None, 'fair_cu2', [a(G, 1050, hy=450, s=2.1, d=-1, yaw=10, mood='smile', pose='wave', hat=1, hold='baguettS', keys=K((.3, dict(bx=-.7, by=-.2, dur=.08)), (.6, dict(bx=-.5, by=.3, dur=.08)), (.85, dict(bx=-.8, by=-.4, dur=.08)),)), a('teen', 1560, hy=520, s=1.8, d=-1, yaw=45, mood='strain', pose='swing1', holdf='baguette', keys=[(.27 * i, dict(pose=['swing0', 'swing1'][i % 2], dur=.1)) for i in range(8)])], IN, fx=F(boom(1380, 480, .3, .6), boom(1380, 620, .6, .6), boom(1390, 420, .85, .6)))
    S('n11', None, 'fair_sun', [bn, a(G, 1180, 990, 1.4, d=-1, yaw=20, mood='closed', pose='sit', hat=1), a('teen', 640, 1010, 1.5, yaw=35, mood='strain', pose='lift', keys=K(('breath', dict(mood='sad', tilt=8)),))], IN)
    S('n11', 'And', 'fair_suncu', [a(G, 960, hy=520, s=2.6, yaw=0, mood='smug', hat=1)], (960, 420, 1.2, 960, 380, 1.4))
    S('n12', None, 'fair_suncu2', [a('teen', 960, hy=450, s=2.4, yaw=-20, mood='strain', pose='lift', mo=.6, keys=K(('so', dict(mood='cry')),))], IN)
    S('n13', None, 'fair_suncu', [a(G, 960, hy=470, s=2.5, yaw=20, mood='dry', hat=1)], IN)
    S('n14', None, 'street_top', [lambda t, d: with_(p.wagon, 960, 930, 1.5), linda(960, 560, 270, 960, 560, 270, 'lin', roll=0)], (960, 560, 1.05, 960, 640, 1.3))
    S('n14', 'crack', 'street_top', [lambda t, d: with_(lambda: p.wagon(ease(t / .25)), 1250, 1080, 3.4, -4 * ease(t / .5)), linda(1250, 100, 560, 1220, 120, 560, 'lin', roll=0)], (900, 800, 1.1, 860, 840, 1.35), fx=F(boom(800, 900, .02, 1.2), lambda t, d: p.sparks(800, 900, t / .7, c='c08a50')), shake=((0, 34, .6),), sh=1)

    # ============================================================== BIG LINDA
    S('o1', None, 'street_top', [lambda t, d: with_(lambda: p.wagon(1), 760, 960, 1.4, -10), linda(900, 560, 270, 1000, 690, 330, 'in', roll=.35)], IN, shake=((.2, 14, 1.5),), sh=1)
    S('o2', None, 'street_down', [linda(960, 960, 330, 960, 700, 210, 'in', roll=.6)], (960, 560, 1.0, 960, 560, 1.1), shake=((.3, 10, 2.0),))
    S('o2', 'then', 'street_up', [linda(960, 330, 60, 960, 420, 260, 'in', roll=1.6)], FAST, shake=((0, 22, 2.0),), fx=rays(.3, 'ffd9a0', 960, 420))
    S('o3', None, 'fair_sun', [*crowd((200, 400, 600, 1330, 1540, 1750), 1040, 1.3, 'happy', 180, ['stand', 'cheer'], jump=1), a('c0', 860, 860, 1.1, yaw=0, mood='closed', pose='hold', holdf='tuba', keys=band()), a('c6', 1070, 860, 1.1, yaw=0, mood='happy', pose='hold', holdf='drum', keys=band())], IN, fx=lambda t, d: p.notes(960, 420, t))
    S('o3', 'Nobody', 'fair_suncu', [*crowd((420, 860, 1300, 1700), 1330, 2.0, 'happy', 10, 'stand', 2), lambda t, d: None], L2R)
    S('o4', None, 'street_up', [linda(960, 380, 50, 960, 395, 85, 'lin', roll=1), a('pip', 860, 1010, 1.45, yaw=40, mood='happy', pose='reach', keys=()), goose(1130, 1010, 1.25, -1, down=.75, angry=0, chew=1)], (960, 620, 1.35, 960, 560, 1.05))
    S('o5', None, 'fair_suncu', [a('teen', 420, hy=560, s=2.0, yaw=45, mood='wow', pose='idle', gy=-.5), a(G, 1130, hy=480, s=2.2, d=-1, yaw=20, mood='serious', hat=1, keys=K(('turns', dict(yaw=-70, mood='shock', dur=.35, ez='ease')),))], IN, sh=1)
    S('o5', 'You', 'fair_suncu', [a('teen', 560, hy=560, s=2.1, yaw=45, mood='think', pose='idle', gy=-.8, keys=K(('reach', dict(pose='reach', fx=.7, fy=-.45, dur=.6, ez='ease')), ('take', dict(yaw=0, mood='shock')),)), a(G, 1200, hy=460, s=2.2, d=-1, yaw=-75, mood='shock', hat=1)], FAST, sh=1)
    S('o6', None, 'fair_sun', [a('teen', 700, 1010, 1.8, yaw=55, mood='determined', walk=3.0, lean=20, cr=.16, pose='stand', fk='fist', bk='fist', keys=K((0, dict(x=1300, dur=1.4, ez='lin')),))], L2R, fx=lambda t, d: p.hspeed(22, .55), shake=((0, 8, 1.6),))
    S('o7', None, 'fair_suncu2', [a('teen', 960, hy=460, s=2.6, yaw=5, mood='serious', pose='stand', keys=K(('breath', dict(mood='closed', pose='breath', lean=-16, dur=1.0, ez='ease')),))], FAST, sh=1)
    S('o8', None, 'fair_sun', [a('teen', 760, 1130, 2.1, yaw=25, mood='scream', pose='roar', keys=K(('MOVE', dict(lean=26, hdx=22)),))], FAST, fx=F(sh(980, 520, 0, n=7), rays(.55, 'ffe0a8', 900, 540)), shake=((0, 34, 1.6), ('MOVE', 46, 1.4)), sh=1)
    S('o9', None, 'street_up', [linda(960, 360, 100, 960, 380, 150, 'lin', roll=1.2)], IN, shake=((0, 40, 1.6),))
    S('o9', 'The', 'fair_suncu2', [a('c0', 640, hy=470, s=2.0, yaw=0, mood='shock', pose='hold', holdf='tuba'), a('c6', 1280, hy=470, s=2.0, yaw=0, mood='shock', pose='hold', holdf='drum')], IN)
    S('o9', 'Three', 'fair_sun', [*crowd([120 + i * 215 for i in range(9)], 1040, 1.3, 'happy', 178, 'stand', keys=[(.35, dict(yaw=0, mood='shock', dur=.3, ez='ease'))])], IN)
    S('o9', 'And', 'fair_sun', [*[a(f'c{i}', 760 + (i * 53 % 400), 1000 + (i % 3) * 20, 1.3, yaw=60, d=1 if i % 2 else -1, mood='scream', pose='panic', walk=3.2, wphase=i * .21, keys=K((0, dict(x=(2300 if i % 2 else -400), dur=2.8, ez='lin')),)) for i in range(10)]], W, shake=((0, 12, 1.5),))
    S('o10', None, 'street_up', [linda(960, 380, 150, 960, 390, 210, 'lin', roll=1), goose(1180, 1010, 1.3, -1, angry=1), a('pip', 860, 1010, 1.5, yaw=20, mood='scared', pose='stand')], (960, 700, 1.3, 960, 640, 1.2), sh=1)
    S('o10', 'Gerald', 'street_up', [linda(960, 390, 210, 960, 400, 260, 'lin', roll=1), a('pip', 760, 1040, 1.5, yaw=20, mood='scared', pose='cover'), goose(1060, 1040, 2.0, 1, ext=.1, wing=1, beak=.7, keys=K(('wide', dict(wing=1.25)),))], FAST, sh=1, shake=((0, 8, 4),))
    S('o11', None, 'fair_suncu', [lambda t, d: with_(p.bigdoor, 960 + 260 * ease((t - T_('off')) / .3), 1080, 2.0, 24 * ease((t - T_('off')) / .3)), a('teen', 760, 1080, 1.9, yaw=45, mood='strain', pose='grab', keys=K(('off', dict(lean=-22, mood='shout', dur=.15)),))], IN, fx=F(boom(960, 560, 'off', 1.3), lambda t, d: p.sparks(960, 560, (t - T_('off')) / .6, c='c08a50')), shake=(('off', 34, .4),), sh=1)
    S('o11', 'You2', 'street_up', [linda(960, 330, 230, 960, 330, 300, 'lin', roll=1), a('pip', 1240, 1050, 1.35, d=-1, yaw=30, mood='scared', pose='cover'), goose(1420, 1050, 1.3, -1, wing=.8, ext=.1), a('teen', 200, 1060, 1.7, yaw=50, mood='determined', pose='brace', holdf=None, keys=K((0, dict(x=760, dur=.5, ez='out')), ('plant', dict(cr=.42, mood='serious')),)), lambda t, d: with_(p.bigdoor, 200 + 160 + 560 * outq(t / .5), 1070, 1.45, 3)], IN, fx=F(puff(700, 1050, .3, 1.4, .8, 2, 'd9b48a')), shake=(('plant', 18, .3),), sh=1)
    S('o12', None, 'fair_suncu2', [a('pip', 960, hy=520, s=2.8, yaw=-25, mood='worry', pitch=12, gy=-.6, pose='hold')], IN, sh=.9)
    S('o13', None, 'fair_suncu', [a('teen', 960, hy=450, s=2.5, yaw=25, mood='soft', pose='brace', keys=K(("I'm", dict(mood='serious')), ('move', dict(mood='determined')),))], IN, sh=1)
    S('o13', 'end', 'street_up', [linda(1100, 330, 300, 1290, 560, 520, 'in', du=.62, roll=1), lambda t, d: with_(lambda: p.bigdoor(crack=.35 * ease((t - .62) / .2)), 850 - 60 * outq((t - .62) / .5), 1080, 1.55, -2 - 5 * outq((t - .62) / .2)), a('teen', 560, 1080, 1.8, yaw=50, mood='determined', pose='brace', keys=K((.62, dict(mood='scream', x=500, lean=14, cr=.45, dur=.12)),))], (960, 540, 1.0, 960, 540, 1.12), fx=F(boom(900, 640, .62, 2.6), lambda t, d: p.sparks(900, 640, (t - .62) / .7, 26), rays(.5, 'ffe0a8', 900, 640)), shake=((.62, 70, 1.0),), sh=1)
    S('o14', None, 'fair_sun', [pushing(0)], L2R, fx=lambda t, d: grind(t), shake=((0, 16, 4.0),), sh=1)
    S('o14', 'The', 'street_up', [lambda t, d: with_(lambda: p.bigdoor(crack=.35 + .65 * ease(t / .5)), 960, 1300, 3.4)], IN, fx=boom(960, 640, .2, 1.4), shake=((.1, 30, .6),), sh=1)
    S('o14', 'Your2', 'fair_suncu', [a('teen', 960, hy=430, s=2.4, D=dict(cost='mail', rip=1), yaw=25, mood='scream', pose='brace')], FAST, fx=F(lambda t, d: p.glow(900, 760, 800, 'fff3c0', .5 * (.7 + .3 * sin(t * 18))), lambda t, d: p.sparks(920, 700, (t * 1.3) % 1, 16, int(t * 1.3), 'fff3c0')), shake=((0, 14, 2.5),), sh=1)
    S('o15', None, 'fair_suncu', [a('teen', 960, hy=460, s=2.8, D=dict(cost='mail', rip=1), yaw=25, mood='cry', pose='brace', keys=K((.05, dict(mood='scream')), ('hold', dict(mood='strain', tilt=5)),))], FAST, shake=((0, 16, 2.0),), sh=1)
    S('o16', None, 'fair_suncu', [a('teen', 1130, hy=500, s=2.2, D=dict(cost='mail', rip=1), yaw=35, mood='closed', pose='brace', keys=K(('shoulder', dict(yaw=-40, mood='wow')),)), a(G, 200, hy=460, s=2.25, yaw=40, mood='serious', pose='brace', hat=1, keys=K(('shoulder-.2', dict(x=640, dur=.35, ez='out')),))], IN, shake=(('shoulder', 12, .4),), sh=1)
    S('o17', None, 'fair_suncu', [a(G, 960, hy=450, s=2.6, yaw=30, mood='soft', pose='brace', hat=1)], IN, sh=1)
    S('o18', None, 'fair_suncu', [a('teen', 960, hy=460, s=2.6, D=dict(cost='mail', rip=1), yaw=25, mood='touched', pose='brace', keys=K(('move', dict(mood='determined')),))], IN, sh=1)
    S('o19', None, 'fair_sun', [pushing(1)], (820, 540, 1.1, 960, 540, 1.0), fx=lambda t, d: grind(t, .5), shake=((0, 10, 6.0),), sh=1)
    S('o20', None, 'fair_suncu', [a('coach', 420, hy=460, s=2.0, yaw=35, mood='strain', pose='brace'), a('nora', 960, hy=470, s=2.4, yaw=25, mood='scream', pose='brace')], FAST, fx=F(sh(1110, 480, 0, n=5)), shake=((0, 24, 1.2),), sh=1)
    S('o21', None, 'fair_sun', [pushing(2)], (960, 540, 1.12, 960, 540, 1.0), fx=lambda t, d: grind(t, .25), shake=((0, 7, 3.0),), sh=1)
    S('o22', None, 'street_up', [lambda t, d: (r.ground_shadow(960, 1020, 620, .5), with_(lambda: p.pumpkin(520, .9 + .12 * outq(t / .9)), 960, 520))], (960, 540, 1.15, 960, 540, 1.0), shake=((0, 8, .6),), sh=1)
    S('o23', None, 'fair_suncu2', [lambda t, d: with_(p.ptable, 420, 1080, 1.9), lambda t, d: with_(lambda: p.pumpkin(620, 1.0), 1790, 460)], (1000, 640, 1.1, 1090, 700, 1.45), sh=1)
    S('o24', None, 'fair_sun', [*crowd((180, 330, 480), 1010, 1.2, 'shock', 40), a('coach', 640, 1010, 1.25, yaw=45, mood='shock'), lambda t, d: with_(lambda: p.pumpkin(330, 1.0), 1330, 690)], IN)
    S('o24', 'Gerald', 'fair_suncu', [lambda t, d: with_(lambda: p.pumpkin(620, 1.0), 1640, 480), goose(250, 1080, 2.2, 1, walk=1.5, angry=.6, keys=K((0, dict(x=720, dur=1.6, ez='lin')), (1.6, dict(walk=0)), ('bites', dict(ext=.5, beak=1, dur=.1)), ('bites+.25', dict(ext=.25, beak=.1)),), chew='bites+.3')], IN, fx=boom(1050, 620, 'bites', .7), sh=1)
    S('o24', 'end', 'fair_sun', [*crowd([120 + i * 190 for i in range(10)], 1020, 1.25, ['happy', 'laugh', 'grin'], 0, 'cheer', jump=1), a('nora', 860, 1050, 1.5, yaw=10, mood='happy', pose='cheer'), a('coach', 1160, 1050, 1.45, yaw=-10, mood='cry', pose='cheer')], OUT, over=lambda t, d: p.confetti(t + 1.6))

    # ============================================================== THE HAT
    S('p1', None, 'fair_suncu', [a('teen', 960, hy=450, s=2.2, D=dict(cost='mail', rip=1), yaw=15, mood='wow', gy=.9, pitch=-12)], IN, sh=.9)
    S('p1', "There's", 'fair_sun', [lambda t, d: (r.ground_shadow(960, 930, 260, .4), with_(lambda: r.straw(0, 0, -6, 1), 960, 890, 2.0))], (960, 640, 1.0, 960, 760, 1.35), sh=.9)
    S('p2', None, 'fair_suncu', [a('teen', 700, 1130, 2.0, D=dict(cost='mail', rip=1), yaw=35, mood='worry', pose='talk', holdf=None), lambda t, d: with_(lambda: r.straw(0, 0, 0, 1), 1010, 640, 1.2), a(G, 1330, 1130, 2.0, d=-1, yaw=30, mood='neutral')], IN, sh=.9)
    S('p3', None, 'fair_suncu2', [a(G, 960, hy=430, s=2.4, yaw=-10, mood='dry', pose='rub', by=-.95, bx=.1, keys=K(('look', dict(mood='smile')),))], IN, sh=.9)
    S('p4', None, 'fair_suncu2', [a(G, 960, hy=430, s=2.3, yaw=-20, mood='soft', pose='talk', keys=K(('looking', dict(yaw=30)), ('Why', dict(yaw=-20, mood='serious')),))], IN, sh=.9)
    S('p5', None, 'fair_suncu', [a('teen', 960, hy=450, s=2.4, D=dict(cost='mail', rip=1), yaw=20, mood='soft', gy=.5, keys=K(('help', dict(gy=-.2, mood='smile')),))], IN, sh=.9)
    S('p6', None, 'fair_suncu2', [a(G, 960, hy=430, s=2.6, yaw=-10, mood='touched', keys=K(('Good', dict(mood='touched', tear=1)),))], FAST, sh=.9)
    S('p7', None, 'fair_sun', [a(G, 800, 1010, 1.8, yaw=35, mood='proud', pose='talk', fx=.8, fy=-.25, fa=20, fk='flat'), a('teen', 1190, 1010, 1.75, D=dict(cost='mail', rip=1), d=-1, yaw=20, mood='touched')], OUT, sh=.9)

    # ============================================================== THE RIDGE
    S('q1', None, 'fair_night', [lambda t, d: with_(p.pot, 960, 1010, 2.4), a('dorothy', 480, 1000, 1.45, yaw=30, mood='happy', pose='wave', holdf='ladle'), a('coach', 1420, 1000, 1.4, d=-1, yaw=25, mood='happy', pose='talk'), a('nora', 1650, 1010, 1.4, d=-1, yaw=25, mood='smile'), a('pip', 260, 1010, 1.35, yaw=30, mood='happy', pose='cheer')], IN, sh=.8, fx=lambda t, d: steam(960, 560, t))
    S('q1', 'up', 'ridge', [walker(420, 900, 1.15, 1000, two=1)], (960, 560, 1.0, 960, 600, 1.12), sh=1)
    S('q1', 'Slowly', 'ridge', [walker(1300, 930, 1.5, 900, d=-1, two=1)], IN, sh=1)
    S('q2', None, 'ridge_cu', [a('teen', 1000, hy=460, s=2.2, D=dict(cost='mail', rip=1), yaw=-30, mood='soft', hat=1)], IN, sh=1)
    S('q3', None, 'ridge_cu', [a(G, 900, hy=450, s=2.3, yaw=35, mood='serious', hat=1, keys=K((.25, dict(mood='touched')),))], (960, 500, 1.0, 960, 480, 1.15), sh=1)
    S('q4', None, 'ridge', [a(G, 820, 960, 1.1, yaw=170, hat=1), a('teen', 1080, 960, 1.1, yaw=-170, D=dict(cost='knit'), hat=1), goose(1280, 960, .9, -1, angry=0)], (960, 640, 1.3, 960, 480, 1.0), sh=1, over=lambda t, d: r.C.drawColor(0x00000000), fade=.9)

    # ============================================================== SOUP
    S('r1', None, 'living', [lambda t, d: with_(p.armchair, 940, 1010, 1.75), a(G, 940, 1010, 1.45, pose='sit', mood='sleep', yaw=12, tilt=10, hdy=10), lambda t, d: with_(lambda: p.armchair(False), 940, 1010, 1.75), a('mom', 1640, 1010, 1.45, d=-1, yaw=25, mood='dry', pose='chin', holdf='phone', gy=.8), a('teen', 1360, 1010, 1.4, yaw=20, mood='smile')], L2R, fx=lambda t, d: p.zzz(1090, 480, t))
    S('r1', "There's", 'kit_table', ['FG', lambda t, d: (r.ground_shadow(1290, 846, 130, .35), with_(p.pie, 1290, 800, 1.5))], IN)
    S('r2', None, 'kit_table', [goose(560, 905, 1.75, 1, walk=1.6, keys=K((0, dict(x=880, dur=.7, ez='lin')), ('bumps', dict(ext=.6, walk=0, dur=.12)),)), 'FG', lambda t, d: with_(p.pie, 1290 + 330 * ease((t - T_('falls')) / .5), 800 + 640 * max(0, t - T_('falls')) ** 2 * 2.4, 1.5, 60 * ease((t - T_('falls')) / .6))], W, shake=(('bumps', 18, .3),), fx=boom(960, 740, 'bumps', .7))
    S('r3', None, 'kit_cu2', [lambda t, d: with_(p.pie, 240, -200 + 860 * clamp((t - T_('catches') + .3) / .3), 1.7, 20 - 20 * clamp((t - T_('catches') + .3) / .3)) if t < T_('catches') else None, a('mom', 1010, hy=440, s=2.1, d=-1, yaw=25, mood='dry', pose='chin', hold='phone', holdf=None, gy=.9, bx=.35, by=.05, fx=.3, fy=.9, keys=K(('catches-.12', dict(fx=1.05, fy=.25, fa=0, fk='grip', holdf='spoonM', dur=.12)),)), lambda t, d: with_(p.pie, 240, 660 + 26 * sin((t - T_('catches')) * 20) * max(0, 1 - 2 * (t - T_('catches'))), 1.7) if t >= T_('catches') else None], IN, fx=boom(240, 700, 'catches', 1.1), shake=(('catches', 24, .4),))
    S('r4', None, 'living_cu', [a('teen', 960, hy=450, s=2.4, yaw=20, mood='shock', keys=K(('Where', dict(mood='worry')),))], IN)
    S('r5', None, 'kit_cu2', [a('mom', 960, hy=440, s=2.4, d=-1, yaw=15, mood='dry', pose='chin', hold='phone', gy=.7, bx=.35, by=.05, keys=K(('looks', dict(yaw=60, mood='smug', gy=0)),))], IN)
    S('r5', 'Grandpa2', 'living', [lambda t, d: with_(p.armchair, 960, 1190, 2.5), a(G, 960, 1190, 2.4, pose='sit', mood='sleep', yaw=8, tilt=8, hdy=6, keys=K(('opens', dict(mood='smug', tilt=0)),)), lambda t, d: with_(lambda: p.armchair(False), 960, 1190, 2.5)], FAST, sh=.9)
    S('r6', None, 'kit_cu2', [a('mom', 960, hy=440, s=2.7, d=-1, yaw=5, mood='dry', keys=K((.5, dict(mood='smug')),))], FAST, sh=.9)
    S('s1', None, 'yard_fall', [a(G, 700, 1000, 1.45, yaw=10, mood='smile', pose='cane', hold=None, holdf='cane'), a('teen', 1010, 1000, 1.45, yaw=0, mood='grin', pose='hips'), a('mom', 1290, 1000, 1.4, yaw=-10, mood='smile', pose='wave', hold='spoonB'), goose(420, 1000, 1.35, 1, keys=K(('training', dict(wing=.7, ext=.1)),)), a('nora', 1560, 1000, 1.4, yaw=-10, mood='happy', pose='wave'), ], IN)
    S('s1', 'Elbow', 'yard_cu', [a(G, 960, hy=430, s=2.4, yaw=5, mood='smug', pose='pointup', keys=K((.5, dict(mood='grin')),))], FAST, fade=1.1, sh=.7)


# ------------------------------------------------------------------ bespoke drawing
def with_(f, x, y, s=1, rot=0):
    with at(x, y, rot, s): f()
def band(): return [(.24 * i, dict(jy=-14 if i % 2 else 0, tilt=5 if i % 4 < 2 else -5, dur=.2)) for i in range(40)]
def flash(t, ts):
    for k in ts:
        q = t - tm(k)
        if 0 <= q < .35: r.C.drawColor(r.sk.ColorSetARGB(int(150 * (1 - q / .35) * (1 if q < .06 or q > .12 else .3)), 220, 230, 255))
def walker(x, y, s, x1, d=1, two=0):
    def g(t, dd):
        q = t / max(dd, .01); X = lerp(x, x1, q)
        sc = lambda X, who, D: st.draw_actor(dict(a(who, X, y, s, d=d, yaw=50, mood='serious', walk=.62, hat=1, holdf='lantern', D=D, pose='stand', fx=.55, fy=.35, fa=70, fk='grip'), K=[]), t, r.T)
        if two: sc(X + d * 210 * s, 'teen', dict(cost='jacket', top='8a5a9a', top2='c8452e')); sc(X, 'gramps', dict(cost='jacket', top='8a5a9a', top2='c8452e'))
        else: sc(X, 'gramps', dict(cost='jacket', top='8a5a9a', top2='c8452e', beard=1, _x=1)) if False else silhouette(X, y, s, d, t)
    return g
def silhouette(X, y, s, d, t):
    """the walking scarecrow: straw hat, sack head, lantern"""
    r.ground_shadow(X, y, 80 * s, .4); lx = r.LX; r.LX *= d
    with at(X, y, 0, s):
        r.C.scale(d, 1); ph = t * .62 * 2 * pi; bob = -abs(sin(ph)) * 7
        for k in (0, pi): fx, fy = 46 * cos(ph + k), -20 * max(0, -sin(ph + k)); r.part(r.thick(r.P((0, -130 + bob), (8, -70), (fx, fy - 18)), 40), '3f4f78', 6, .3); r.shoe(fx, fy, 0, '5a3524', .95)
        r.C.translate(0, bob - 118); r.C.rotate(4); r.part(r.P((-60, -170), (60, -170), (64, 4), (-64, 4), close=True), '8a5a9a', 6.5, .2); r.part(r.rr(10, -70, 38, 38, 4), 'd8a04a', 4.5); r.part(r.ell(0, -168, 46, 16), 'c8452e', 5.5)
        with at(0, 0): r.part(r.ell(0, -240, 72, 74), 'dcbd8c', 7, .24); [r.ln(7, (x - 7, -254), (x + 7, -240)) or r.ln(7, (x + 7, -254), (x - 7, -240)) for x in (22, 56)]; r.ln(5, (14, -212), (40, -204, 64, -214)); r.straw(4, -296, 2, .92)
        r.part(r.thick(r.P((44, -146), (84, -96), (116, -104)), 44), '8a5a9a', 6, .3); r.part(r.ell(124, -104, 18, 18), 'e6bf62', 5.5)
        with at(126, -90, -4 + 5 * sin(t * 3)): p.lantern()
    r.LX = lx
def bird(t, d):
    q = max(0, t - T_('falls')); y = 640 + 900 * q * q * 1.4; rot = -95 * ease(q / .35)
    with at(960 - 60 * ease(q / .4), y, rot, 1.8):
        r.part(r.blob([(-60, -10), (-20, -50), (30, -60), (60, -30), (40, 4), (-10, 12)]), '5aa0d8', 6); r.part(r.P((-40, -20), (0, -40, 20, -8), (-10, 6, -40, -20), close=True), '3f7fb8', 5); r.part(r.P((58, -34), (84, -26), (56, -18), close=True), 'f59a23', 5); r.part(r.ell(38, -36, 12, 13), 'ffffff', 4); r.C.drawPath(r.ell(40, -36, 6, 7), r.pt(r.INK)); [r.ln(5, (x, 8), (x, 28), c=0xFFF59A23) for x in (-6, 12)]
def hayfall(t, d):
    for i in range(3):
        q = clamp(t - .12 * i, 0, .55)
        with at(640 + i * 95 - 120 * q * (i - 1), 640 + 1150 * q * q, 160 * q * (i - 1.4), 1): r.part(r.rr(-75, -46, 150, 92, 18), 'e0b14a', 7, .2); [r.ln(4, (-55 + j * 26, -30 + (j % 2) * 12), (-38 + j * 26, 22), c='b8862f') for j in range(5)]; r.ln(6, (-30, -46), (-30, 46), c='c8452e'); r.ln(6, (34, -46), (34, 46), c='c8452e')
    p.puff(700, 980, (t - .55) / .7, 1.5, c='f0d28a')
def donuts_line(go):
    def g(t, d):
        for i in range(7):
            x = 150 + i * 280; y = 330 + 22 * sin(i * 2.1); sw = 7 * sin(t * 2 + i); r.C.save(); r.C.translate(x, -20); r.C.rotate(sw); r.ln(4, (0, 0), (0, y - 10), c='fff4dc'); p.donut(0, y + 26, i, 1.25); r.C.restore()
    return g
def rider(x0, x1, y, s, mood='smile', donuts=0, who='kid9', grow=0, patch=0, hat=0):
    def g(t, d):
        q = t / max(d, .01); X = lerp(x0, x1, q); ph = t * 2.5; bob = -abs(sin(ph * 2 * pi)) * 44 * s; r.ground_shadow(X, y, 230 * s, .3)
        with at(X, y, 0, s): p.cow(ph, 1, 0, 0, 1, 0, 1, 0, patch=patch)
        n = donuts if not grow else int(1 + (grow - 1) * q)
        h = 'broom9' if False else 'broom'; A = a(who, X - 30 * s, y - 238 * s + bob, s * .92, yaw=45, mood=mood, pose='ride', cr=.9, lf=60, lb=30, shadow=0, hat=hat, D=dict(L=80)); A['K'] = []; st.HOLD['ridebroom'] = lambda: p.broom(430, n); A['holdf'] = 'ridebroom' if who != G or True else None; st.draw_actor(A, t, r.T)
    return g
def thecar(t, d):
    a1, a2 = T_('looks'), T_('rolls'); go = T_('drives'); x = lerp(-420, 1050, r.outq(t / 1.6)) if t < go else 1050 + 900 * max(0, t - go) ** 2
    win = 1 - ease((t - a2) / .9)
    with at(x, 1040, 0, 1.45):
        p.car()
        r.C.save(); r.C.clipPath(r.P((8, -160), (8, -238), (68, -238), (110, -232, 140, -160), close=True), True); lk = -1 if t < a1 else -1; A = a('driver', 66, -52, .42, yaw=-70 if a1 < t < go else 40, mood='dry' if t < T_('cow') else 'shock' if t < go else 'scared', shadow=0); A['K'] = []; st.draw_actor(A, t, r.T); r.C.restore(); p.car2('', 1 - win if False else ease((t - a2) / .9))
    if t > go: p.puff(x - 520, 1020, ((t - go) * 1.4) % 1, 1.2, c='dcd6e4')
def barn_doors(t, o):
    """two leaves blown inward by o (0 shut..1 open), night behind"""
    C = r.C; x0, x1, y0, y1 = 652, 1268, 316, 930; C.drawRect(r.sk.Rect.MakeLTRB(x0, y0, x1, y1), r.pt('1d2747'))
    C.save(); C.clipRect(r.sk.Rect.MakeLTRB(x0, y0, x1, y1)); C.save(); C.translate(500, 200); C.scale(.55, .8); p.rain(70); C.restore(); C.restore(); w = (x1 - x0) / 2
    for s, x in ((1, x0), (-1, x1)):
        k = 1 - .72 * clamp(o); sk_ = 110 * clamp(o); wx = x + s * w * k; q = r.P((x, y0), (wx, y0 - sk_ * .5), (wx, y1 + sk_), (x, y1), close=True); r.part(q, 'a03a2a', 8, .1); [r.ln(4, (lerp(x, wx, j / 5), y0 - sk_ * .5 * j / 5), (lerp(x, wx, j / 5), y1 + sk_ * j / 5), c='74251c') for j in range(1, 5)]
        for f in (.14, .5, .86): r.ln(30, (lerp(x, wx, .06), lerp(y0, y1, f)), (lerp(x, wx, .94), lerp(y0 - sk_ * .5, y1 + sk_, f))); r.ln(20, (lerp(x, wx, .06), lerp(y0, y1, f)), (lerp(x, wx, .94), lerp(y0 - sk_ * .5, y1 + sk_, f)), c='f0dfbf')
    if o > .2: [r.ln(5, (X, Y), (X - 150 * (1 if X < 960 else -1), Y + 26), c='dfe8ff', a=.5) for X, Y in [(660 + (i * 211 + int(t * 25) * 47) % 600, 360 + (i * 97 + int(t * 25) * 31) % 560) for i in range(10)]]
def washer_shake(t):
    x, y = 14 * sin(t * 60), 10 * cos(t * 47)
    with at(960 + x, 720 + y, t * 700):
        r.part(r.ell(0, 0, 170, 170), '8fd0ea', 9, .1);
        with at(20, 30): p.sweater(0, .8)
    for i in range(9): q = (t * 1.3 + i * .11) % 1; r.C.drawPath(r.ell(960 + 420 * cos(i * 2.4) * q, 700 - 260 * q + 90 * sin(i * 1.7), 24 * (1 - q) + 8, 24 * (1 - q) + 8), r.pt('ffffff', a=.8 * (1 - q)))
    p.lines(960, 720, 260 + 30 * sin(t * 40), 380, 12, 12, 'ffd34a', .9, t * 3)
    if t > .5: [with_(lambda: r.part(r.P(*[((15 if j % 2 else 24) * cos(j * .524), (15 if j % 2 else 24) * sin(j * .524)) for j in range(12)], close=True), 'b9c2cf', 4), 960 + (260 + 520 * (t - .5)) * cos(i * 1.1 + 3.5), 640 + 300 * sin(i * 1.1 + 3.5) * (t - .5) + 420 * (t - .5) ** 2, 1.3, t * 400) for i in range(5)]
def door_snore(t, d):
    r.part(r.rr(1080, 210, 420, 800, 8), '9a6a3c', 9, .06); [r.part(r.rr(1125, y, 330, 320, 6), '8a5a30', 6, .06) for y in (260, 640)]; r.part(r.ell(1120, 640, 18, 18), 'e8b84a', 5); k = 1 + .012 * sin(t * 5); p.zzz(1290, 420, t); p.zzz(1390, 520, t + .8)
def snowman(t):
    q = max(0, t - T_('falls') + .1); rot = 92 * ease(q / .5) ** 1.6
    r.ground_shadow(760, 900, 200, .3)
    with at(760, 890, rot, 1.35):
        r.part(r.ell(0, -90, 118, 108), 'f7faff', 7, .22); r.part(r.ell(0, -260, 88, 84), 'f7faff', 7, .22); r.part(r.ell(0, -390, 66, 64), 'f7faff', 7, .22); [r.C.drawPath(r.ell(x, -404, 8, 10), r.pt(r.INK)) for x in (-20, 24)]; r.part(r.P((4, -392), (70, -380), (4, -374), close=True), 'f08a2a', 5); r.ln(6, (-16, -358), (4, -366 if q > 0 else -352, 26, -358)); r.part(r.rr(-62, -346, 124, 26, 12), 'd8452b', 5.5); r.part(r.rr(-46, -496, 92, 62, 6), '3a2f4a', 6); r.part(r.rr(-70, -446, 140, 16, 6), '3a2f4a', 6)
        for s in (-1, 1): r.ln(9, (s * 80, -270), (s * 170, -330), c='6b4128')
    p.puff(1250, 890, (q - .5) / .7, 1.6, c='ffffff')
FACE = r.sk.Typeface.MakeFromFile('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf')
def txt(s, x, y, z, c='fffaf0', o=None, w=0):
    f = r.sk.Font(FACE, z); f.setEdging(r.sk.Font.Edging.kSubpixelAntiAlias); b = r.sk.TextBlob.MakeFromString(s, f); x -= f.measureText(s) / 2
    if o: q = r.pt(o, w); q.setStrokeJoin(r.sk.Paint.kRound_Join); r.C.drawTextBlob(b, x, y, q)
    r.C.drawTextBlob(b, x, y, r.pt(c))


def cta_arrow(t):
    q = back(clamp(t / .3)); y = 26 * abs(sin(t * 4.2)); two = t > T_('Or')
    with at(1390, 330, -3, q): r.part(r.rr(-330, -100, 660, 200, 40), 'e8463a' if not two else '3f7fd0', 11, .12); txt('FIRST LINK' if not two else 'FIRST COMMENT', 0, 32, 92 if not two else 66)
    with at(1390, 560 + y, 0, q): r.part(r.P((-60, -60), (60, -60), (60, 130), (150, 130), (0, 320), (-150, 130), (-60, 130), close=True), 'ffc83a', 11, .16)


def cta_book(t):
    q = back(clamp((t - T_('PDF') + .25) / .35)); s = t - T_('sale') + .1
    if q > 0:
        with at(1330, 560, 5 + 1.5 * sin(t * 2), q):
            r.part(r.rr(-262, -345, 540, 720, 18), 'fffaf0', 10, .05); r.part(r.rr(-290, -370, 540, 720, 22), 'd8432f', 11, .12); r.part(r.rr(-290, -370, 60, 720, 20), '9c2b22', 8)
            txt('ANIMATION', 10, -225, 66); txt('GUIDE', 10, -135, 92, 'ffd34a'); txt('PDF', 10, 300, 70)
            with at(20, 90, 0, 1.05): r.part(r.P((-92, -110), (120, 10), (-92, 130), close=True), 'fffaf0', 11, .1)
    if s > 0:
        with at(1590, 800, -8, back(clamp(s / .3)) * (1 + .03 * sin(t * 6))): r.part(r.rr(-185, -120, 370, 240, 60), 'ffd34a', 11, .12); txt('SALE', 0, 12, 112, '3a1c4a'); txt('ends Jan 31', 0, 78, 54, '3a1c4a')


def cta_sub(t):
    q = back(clamp((t - .15) / .35)); k = t - T_('subscribe') - .25; dn = 1 - .1 * sin(pi * clamp(k / .25)); on = k > .12
    with at(1360, 400, 0, q * dn): r.part(r.rr(-370, -95, 740, 190, 48), 'e0262e' if not on else '7d8392', 12, .14); txt('SUBSCRIBE' if not on else 'SUBSCRIBED', 0, 34, 98 if not on else 88)
    if 0 < k - .1 < .4: p.lines(1360, 400, 420, 420 + 300 * (k - .1), 16, 10 * (1 - (k - .1) * 2.4), a=1 - (k - .1) * 2.4, ph=.1)


def bed_back():
    r.part(r.rr(350, 520, 60, 560, 24), '7a4a30', 9, .15); r.part(r.rr(380, 850, 1160, 190, 30), 'e9e2f2', 9, .12); r.part(r.rr(405, 700, 300, 190, 80), 'f7f2ff', 9, .2)


def bed_front(t):
    b = 7 * sin(t * 2.2)
    r.part(r.P((905, 1000), (880, 860, 925, 760 - b), (1010, 700 - b, 1150, 742 - b), (1330, 770, 1545, 800), (1580, 900, 1555, 1010), close=True), 'b8483e', 9, .16)
    for i in range(4): r.ln(7, (1010 + i * 140, 742 + i * 12), (1000 + i * 142, 1004), c='e0a860')
    r.part(r.P((900, 1000), (872, 860, 918, 752 - b), (960, 728 - b, 985, 738 - b), (945, 860, 968, 1000), close=True), 'f3e6d0', 8, .1)
    r.part(r.rr(370, 990, 1210, 70, 20), '7a4a30', 9, .15); r.part(r.rr(1545, 700, 56, 400, 22), '7a4a30', 9, .15)


def clip_soup(t, d):
    r.part(r.rr(560, 90, 800, 1050, 24), 'b07a45', 10, .05); r.part(r.rr(620, 190, 680, 1000, 10), 'fffdf4', 7, .02); r.part(r.rr(820, 50, 280, 100, 20), 'c3c9d4', 9, .1)
    pts = {'s': [(150, 40), (60, -10, 40, 60), (40, 110, 110, 120), (180, 140, 150, 200), (110, 250, 30, 200)]}
    g = r.pt('2f3f9a', 20)
    def pth(q, x): c_ = r.sk.Path(); c_.addPath(r.P(*q), x, 380); r.C.drawPath(c_, g)
    pth(pts['s'], 640); pth([(110, 80), (20, 80, 25, 150), (30, 225, 110, 215), (185, 205, 180, 145), (172, 75, 110, 80)], 795); pth([(30, 80), (20, 215, 95, 215), (165, 210, 165, 85), (160, 160, 180, 220)], 955); pth([(35, 85), (40, 300)], 1110); pth([(38, 120), (90, 60, 125, 130), (130, 215, 40, 200)], 1110)
    for i in (0, 1):
        q = ease((t - .08 - i * .55) / .32)
        if q > 0: r.ln(16, (680, 680 + i * 44), (680 + 580 * q, 670 + i * 44 + 6 * sin(q * 9)), c='d8302a')
    q0 = ease((t - .08) / .32); q1 = ease((t - .63) / .32); X = 680 + 580 * (q1 if t > .55 else q0); Y = 680 + 44 * (t > .55)
    with at(X + 20, Y - 10, -50): r.part(r.rr(0, -13, 260, 26, 6), 'f2b01e', 6); r.part(r.P((0, -13), (-34, 0), (0, 13), close=True), 'f6e0b8', 5);
    r.hand(X + 200, Y - 120, 150, 'grip', 'e8b48c', 3.0, -1)
def glasses_goose(t, d):
    x, y = 820 + 58 * 3.2 + 45, 1120 - 238 * 3.2 + 30; q = back((t - T_('Gerald') + .2) / .3)
    if t > T_('Gerald') - .2:
        with at(x + 18, y - 26 - 200 * (1 - min(1, q)), 6, 3.0): r.C.drawPath(r.ell(6, 0, 17, 17), r.pt('cfefff', a=.45)); r.C.drawPath(r.ell(6, 0, 17, 17), r.pt('6b3a1e', 5)); r.ln(5, (-10, -2), (-30, -6), c='6b3a1e')
def thread(t, t0):
    q = ease((t - t0) / .8); x1, y1 = lerp(830, 700, q), lerp(640, 600, q); r.ln(9, (985, 620), ((985 + x1) / 2, 680 - 60 * q, x1, y1)); r.ln(5, (985, 620), ((985 + x1) / 2, 680 - 60 * q, x1, y1), c='e8483a')
    if t > t0: random.seed(3); [r.ln(5, (900 + 60 * cos(i) + 20 * sin(t * 9 + i), 640 + 130 * (t - t0) * i * .3), (880 + 80 * cos(i + 1), 690 + 120 * (t - t0) * i * .3, 930 + 60 * sin(i * 2), 660 + 130 * (t - t0) * i * .3), c='e8483a') for i in range(6)]
def mailcu(t, d):
    """sleeve and chest close-up: the wool unravels over the steel"""
    q = ease((t - .1) / max(.5, T_('underneath') + .3)); C = r.C; w = r.rr(420, -60, 1080, 1300, 90); r.part(w, 'aab4c8', 11, .06); C.save(); C.clipPath(w, True)
    for j in range(24):
        for i in range(24): x, y = 410 + i * 50 + (j % 2) * 25, -40 + j * 44; C.drawArc(r.sk.Rect.MakeXYWH(x, y, 54, 54), 0, 360, False, r.pt('66718a', 10)); C.drawArc(r.sk.Rect.MakeXYWH(x, y, 54, 54), 200, 90, False, r.pt('eef3fb', 5))
    g = r.sk.Paint(BlendMode=r.sk.BlendMode.kPlus); X = (t * 700) % 2200 - 300; g.setShader(r.sk.GradientShader.MakeLinear([(X, 0), (X + 340, 160)], [0x00FFFFFF, 0x88FFFFFF, 0x00FFFFFF])); C.drawPaint(g)
    y = lerp(-80, 1250, q); e = r.P((300, y), *[(300 + i * 60, y + (34 if i % 2 else -18) + 14 * sin(i * 3)) for i in range(1, 24)], (1700, 1300), (300, 1300), close=True); C.drawPath(e, r.pt('d63a30')); C.save(); C.clipPath(e, True)
    for k in range(9): yy = 60 + k * 140; z = r.P((300, yy), *[(300 + i * 50, yy + (26 if i % 2 else -26)) for i in range(1, 28)]); C.drawPath(z, r.pt('ffe2b0' if k % 3 else 'a82c24', 20 if k % 3 else 10))
    C.restore(); C.drawPath(e, r.pt(r.INK, 9)); C.restore(); C.drawPath(w, r.pt(r.INK, 12))
    if q < 1: r.ln(12, (1500 * .5, y), (1300, y - 160, 1980, 300)); r.ln(7, (1500 * .5, y), (1300, y - 160, 1980, 300), c='e8483a')
def patch_open(t, d):
    q = ease((t - .35) / 1.3); C = r.C; w = 330 * q
    hole = r.P((1130 - w, 1000), (1130 - w * .86, 880), (1130 + w * .86, 880), (1130 + w, 1000), close=True)
    if w > 6:
        C.drawPath(hole, r.pt('1a0f22')); C.save(); C.clipPath(hole, True); p.glow(1130, 1010, 420, 'ffa84a', .9); [r.part(r.P((860 + i * 22, 900 + i * 24), (1400 - i * 22, 900 + i * 24), (1410 - i * 22, 926 + i * 24), (850 + i * 22, 926 + i * 24), close=True), '8f8a94', 5, .1) for i in range(4)]; C.restore(); C.drawPath(hole, r.pt(r.INK, 9))
        g = r.sk.Paint(BlendMode=r.sk.BlendMode.kPlus); g.setMaskFilter(r.sk.MaskFilter.MakeBlur(r.sk.kNormal_BlurStyle, 24)); g.setShader(r.sk.GradientShader.MakeLinear([(1130, 960), (1130, 260)], [r.sk.Color(255, 180, 90, int(150 * q)), r.sk.Color(255, 180, 90, 0)])); C.drawPath(r.P((1130 - w * .9, 960), (1130 + w * .9, 960), (1130 + w * 1.7, 200), (1130 - w * 1.7, 200), close=True), g)
    for s in (-1, 1):
        x = 1130 + s * (170 + w); r.part(r.P((x - 170, 985), (x - 150, 880), (x + 150, 880), (x + 170, 985), (x + 160, 1012), (x - 160, 1012), close=True), '6b4029', 7, .1)
        for j in range(3):
            X = x - 90 + j * 90; r.ln(7, (X, 900), (X, 770), c='b98a55'); [r.part(r.ell(X + dx, Y, 34, 30), '4e8a34', 5, .25) for dx, Y in ((-14, 860), (16, 830), (0, 790))]; [p.at(X + dx, Y, 0, .62).__enter__() or p.tomato() or r.C.restore() for dx, Y in ((-20, 838), (22, 866), (4, 806))]
    with at(860, 1010, -34 * ease(t / .5) + 6): p.scarecrow(0, .3)
def painting(x, y, s, k, t, T):
    for i, (dx) in enumerate((-430, 430)):
        with at(x + dx, y, (-1.5, 1.5)[i], 1.0):
            r.part(r.rr(-370, -420, 740, 840, 8), 'c8963a', 10, .04); r.part(r.rr(-325, -375, 650, 750, 4), ['7a9a86', 'b98a5a'][i], 8, 0, sh=False); r.C.save(); r.C.clipRect(r.sk.Rect.MakeLTRB(-322, -372, 322, 372)); r.C.drawPath(r.ell(0, 420, 520, 190), r.pt(['5a7a4a', '8a6a3a'][i])); p.glow(120, -260, 330, 'ffe9b0', .4)
            if i == 0:
                A = a('dorothy', -60, 330, 1.15, yaw=35, mood='determined', pose='guard', holdf='lidD', shadow=0, D=dict(cost='dress', top='9a3f3a', hair='8a4a2c', brow='5a2f1c', glasses=0)); A['K'] = []; st.draw_actor(A, t, 0); goose(210, 335, .85, 1, angry=1)(t, 9)
            else:
                with at(-10, 335, 0, .95): p.cow(None, 0, 0, 0)
                A = a('coach', -40, 128, .82, yaw=30, mood='serious', pose='ride', cr=.9, lf=60, lb=30, shadow=0, D=dict(L=80, cost='shirt', top='4a5f8a', cap='7a5a3a')); A['K'] = []; st.draw_actor(A, t, 0); goose(-240, 340, .7, 1, angry=1)(t, 9)
            r.C.restore()
def glint(t):
    if 0 < t < .6: x, y = 1050, 420; q = sin(t / .6 * pi); [r.C.drawPath(r.P((x - a_ * q, y), (x, y - b_ * q * .12), (x + a_ * q, y), (x, y + b_ * q * .12), close=True), r.pt('ffffff')) for a_, b_ in ((150, 110),)]; r.C.drawPath(r.P((x, y - 150 * q), (x + 14 * q, y), (x, y + 150 * q), (x - 14 * q, y), close=True), r.pt('ffffff')); p.glow(x, y, 200 * q + 1, 'ffffff', .7)
def steam(x, y, t):
    for i in range(4): f = (t * .4 + i / 4) % 1; r.C.drawPath(r.blob([(x - 160 + i * 100 + 20 * sin(f * 9), y - 260 * f), (x - 130 + i * 100, y - 60 - 260 * f), (x - 170 + i * 100, y - 120 - 260 * f), (x - 140 + i * 100, y - 180 - 260 * f)], close=False), r.pt('ffffff', 16, .3 * sin(f * pi)))
_line = ['teen', G, 'nora', 'coach', 'mail', 'dorothy', 'c0', 'c6', 'c9', 'c3', 'c12']
def pushing(k):
    """the shield wall. 0: alone, 1: they arrive one by one, 2: everybody"""
    def g(t, d):
        times = ['', '', 'Nora', 'Coach', 'mailman', 'pie', 'whole', 'brass', 'band', 'band', 'band']; sl = 46 * t if k == 0 else 12 * t if k == 1 else 5 * outq(t / d)
        X0 = 1010 - sl; n = 1 if k == 0 else 11; r.ground_shadow(X0 + 420, 985, 400, .45)
        with at(X0 + 420, 650 + 3 * sin(t * 50), 0): p.pumpkin(345, .8 + (0 if k else .15 * t))
        for i in range(n - 1, -1, -1):
            x = X0 - 215 - i * 118 - (20 if i > 1 else 0); w = _line[i]; t0 = 0 if i < 2 or k == 2 else tm(times[i]) + .12 * (i > 7) * (i - 7)
            if t < t0: continue
            q = r.outq((t - t0) / .3) if t0 else 1; A = a(w, lerp(-300, x, q), 1000 + (i % 3) * 14, 1.28, yaw=48, mood=['strain', 'determined', 'shout', 'strain'][i % 4] if k == 1 else ['determined', 'strain', 'scream', 'strain', 'pain'][i % 5], pose='brace', lean=[24, 18, 22][i % 3] + 2 * sin(t * 30 + i), hat=1 if w == G else 0, D=dict(cost='mail', rip=1) if w == 'teen' and k else {}); A['K'] = []; st.draw_actor(A, t, r.T)
        with_(lambda: p.bigdoor(crack=.0 if k == 0 and t < .8 else .99 if k else .3), X0 + 22, 1010 + 4 * sin(t * 44), 1.28, -5)
    return g
def grind(t, k=1):
    for i in range(5): p.puff(760 - 46 * t * k + i * 26, 1010, (t * 2.2 + i * .2) % 1, .8 * k + .3, 5, 'e3c39a', i * 2)
    r.ln(12 * k + 3, (760 - 46 * t * k, 1016), (980, 1018), c='4a3440', a=.7); r.ln(12 * k + 3, (700 - 46 * t * k, 1032), (930, 1036), c='4a3440', a=.7); p.sparks(1010 - 46 * t * k, 980, (t * 2.3) % 1, 9, int(t * 2.3))
