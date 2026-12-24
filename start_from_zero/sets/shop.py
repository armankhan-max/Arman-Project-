import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_a import *; from lib_a import _stack
T = f'{W}/build/la/'
reset(); world('#6a5a90', .35)
YB = 4.2; X = 3.1; H = 2.85
# ---- shell
slab(-X, X, -3, YB, 0, planks('#4a2a17', '#8a5630', .13, 1.3, rough=.42))
wt = plaster('#2f7f78', '#1f5f60', dirt=.45)
wall_hole(-X, X, H, [], wt, YB)
with At(-X, 0, 0, rz=pi/2): wall_hole(-3, YB, H, [(1.75, 1.5, .95, 1.35)], wt, 0)
with At(X, 0, 0, rz=-pi/2): wall_hole(-YB, 3, H, [], wt, 0)
slab(-X, X, -3, YB, H+.05, paint('#6b4a34', .8, bump=.2))
for x in (-2, 0, 2): box(.16, 8, .16, walnut('y'), x, .8, H-.16, .02)
wc = planks('#5a3018', '#8a4f28', .11, 3., 'zx', rough=.45)
wcy = planks('#5a3018', '#8a4f28', .11, 3., 'zx', rough=.45)
box(2*X, .03, .95, wc, 0, YB-.015, 0, .003); box(2*X, .06, .05, walnut(), 0, YB-.02, .93, .012); skirting(-X, X, walnut(), YB-.02, .14)
for s in (-1, 1):
    with At(s*X, 0, 0, rz=-s*pi/2): box(7, .03, .95, wcy, -s*.8, -.015, 0, .003); box(7, .06, .05, walnut(), -s*.8, -.02, .93, .012); skirting(-4.3, 4.3, walnut(), -.02, .14)
# ---- left window (dusk) + ledge plants
with At(-X, 1.75, 0, rz=pi/2):
    window(1.5, 1.35, T+'city_dusk.png', .95, em=1.5, panes=(3, 2), vscale=1.6)
    with At(-.45, -.09, .935): plant(.28, n=10, r=.07, wide=.09)
    with At(.1, -.09, .935): alarm_clock(hands=(7, 5))
    with At(.5, -.09, .935): radio_portable('#c9622f')
light('AREA', (-X+.25, 1.75, 1.65), 26, '#8f7ae0', 1.3, (0, 2.2, .7), sy=1.2)
# ---- back door to the stairs (warm light above)
with At(-2.42, YB): door(.86, 2.02, '#a3472e'); 
with At(-2.42, YB-.05, 2.3): tablelampless = lathe([(.03, .1), (.1, 0)], shade('#ffd9a0', 3.)); 
light('POINT', (-2.42, YB-.25, 2.3), 5, '#ffb765', .05)
with At(-1.72, YB, 1.95): wall_clock(.15, hands=(4, 50), pend=True)
with At(-3.02, YB-.02, 1.9): pass
# ---- shelving on the back wall
SX0, SX1 = -1.38, 2.95; sw = SX1-SX0; scx = (SX0+SX1)/2
sm = wood('#6a3a1c', '#a8683a', 'x', scuff=.2); smz = wood('#5a3018', '#8f562e', 'z')
levels = [.42, .98, 1.42, 1.86, 2.3]
for z in levels: box(sw, .36, .035, sm, scx, YB-.2, z-.035, .006)
for x in np.linspace(SX0, SX1, 4): box(.04, .37, 2.62, smz, x, YB-.2, 0, .006)
box(sw+.1, .42, .05, sm, scx, YB-.2, 2.62, .01); box(sw, .36, .06, smz, scx, YB-.2, 0, .004)
Y = YB-.22; B = [SX0+.02+i*(sw/3) for i in range(4)]; bay = sw/3
def put(x, z, f, *a, rz=0, y=0, **k):
    with At(x, Y+y, z, rz=rz): f(*a, **k)
rr = random.Random(3)
b0, b1, b2 = [b+bay/2 for b in B[:3]]
# level 0 (floor) + .42 : big stuff
put(b0-.36, .06, carton, .42, .3, .26); put(b0+.2, .06, carton, .5, .3, .3, '#a8743f'); put(b1-.3, .06, carton, .45, .3, .28, '#c08d58'); put(b1+.3, .06, typewriter); put(b2-.3, .06, carton, .5, .3, .24); put(b2+.3, .06, carton, .4, .3, .3, '#a87242')
put(b0-.4, .42, tv_small, '#4f8f8a', .42, rz=.1); put(b0+.12, .42, radio_a, .4, .26, '#d99a35'); put(b0+.52, .42, fan, '#c9583a', .11)
put(b1-.42, .42, fan, r=.15); put(b1, .42, tv_small, '#c9824a', .46, rz=-.05); put(b1+.48, .42, toaster, '#8fc0b0', .28)
put(b2-.42, .42, radio_cathedral, rz=.1); put(b2+.05, .42, typewriter, '#b04a34'); put(b2+.5, .42, radio_portable, rz=-.2)
# .98
put(b0-.48, .98, radio_cathedral, True, rz=.15); put(b0-.1, .98, toaster, None); put(b0+.2, .98, alarm_clock, '#2f7f90', hands=(2, 25)); put(b0+.5, .98, radio_a, .36, .22, '#8a3b2a')
put(b1-.5, .98, alarm_clock, '#d9a02a', .07, (11, 35)); put(b1-.18, .98, radio_a, .4, .24, '#3f7f86', True); put(b1+.2, .98, toaster, '#d9583a', .3); put(b1+.52, .98, mantel_clock, (1, 20), .16)
put(b2-.48, .98, fan, '#d9a53a', .12); put(b2-.12, .98, radio_portable, '#a33d2c'); put(b2+.3, .98, radio_cathedral, False, .19, rz=-.1)
# 1.42
put(b0-.42, 1.42, mantel_clock, (7, 40), .22); put(b0+.02, 1.42, tv_small, '#e0c890', .32); put(b0+.42, 1.42, radio_portable, '#4f7f4a', rz=-.15)
put(b1-.4, 1.42, radio_cathedral, False, .16); put(b1-.02, 1.42, gramophone); put(b1+.4, 1.42, alarm_clock, '#c85a7a', .075, (5, 55))
put(b2-.4, 1.42, radio_a, .42, .25, '#d08a3a', True, rz=.05); put(b2+.02, 1.42, toaster, '#4f8f9a', .28); put(b2+.42, 1.42, alarm_clock, '#3f8f6a', .08, (9, 15))
# 1.86
put(b0-.35, 1.86, books, .55, .26, seed=2); put(b0+.25, 1.86, radio_portable, '#c9a24a'); 
put(b1-.45, 1.86, radio_portable, '#b8553a', rz=.1); put(b1, 1.86, radio_a, .44, .26, '#5a3a6a'); put(b1+.46, 1.86, fan, '#cfc4a4', .12)
put(b2-.45, 1.86, mantel_clock, (3, 5), .2); put(b2-.02, 1.86, toaster, None, .3); put(b2+.4, 1.86, radio_cathedral, True, .16)
for i, c in enumerate(('#c9a27a', '#8fa0a8', '#a8553a')): put(b0+.44+i*.095, 1.86, jar, .13, .04, c)
# 2.3
put(b0-.4, 2.3, carton, .4, .3, .22); put(b0+.1, 2.3, radio_a, .36, .22, '#7a8f4a'); put(b0+.48, 2.3, carton, .3, .3, .18, '#c79a62')
put(b1-.35, 2.3, tv_small, '#a33d2c', .3); put(b1+.15, 2.3, carton, .5, .3, .2); put(b1+.52, 2.3, fan, r=.1)
put(b2-.4, 2.3, radio_a, .36, .22, '#c96a35'); put(b2+.1, 2.3, mantel_clock, (6, 30), .24); put(b2+.5, 2.3, carton, .26, .3, .2)
light('AREA', (scx, YB-1.15, 2.6), 14, '#ff9f55', .4, (scx, YB, 1.2), sy=.3)
# ---- right wall pegboard with tools
with At(X, 2.6, 0, rz=-pi/2):
    box(1.7, .03, 1.1, paint('#d8a860', .7, scuff=.2), 0, -.02, 1.15, .006); box(1.76, .05, .05, walnut(), 0, -.025, 2.25); box(1.76, .05, .05, walnut(), 0, -.025, 1.1)
    for i in range(7):
        x = -.72+i*.2
        with At(x, -.06, 1.72):
            box(.03, .025, .2, paint(['#c23b2b', '#2f7fa0', '#d9a02a'][i % 3], .3, coat=.5), z=0, bev=.01); box(.018, .012, .2, chrome(), z=.2); 
            if i % 2: box(.1, .03, .04, iron(), z=.36)
            else: torus(.032, .01, chrome(), z=.42, rot=RT)
        with At(x+.05, -.05, 1.25): screwdriver(.26, ['#d9a02a', '#4f8f4a', '#c23b2b'][i % 3], up=True)
    tube([(.55, -.05, 1.9), (.62, -.05, 1.6), (.72, -.05, 1.55), (.78, -.05, 1.8), (.68, -.05, 1.95), (.58, -.05, 1.7), (.7, -.05, 1.5)], .012, paint('#d9622a', .5))
with At(X-.22, 1.35, 0, rz=-pi/2): box(.5, .4, .7, paint('#8a2f26', .35, metal=.3, scuff=.5), bev=.01); [box(.44, .02, .13, paint('#a33a2e', .35, metal=.3), 0, -.21, .05+i*.16, .006) for i in range(4)]; [box(.16, .02, .015, chrome(), 0, -.23, .12+i*.16) for i in range(4)]
with At(X-.25, 1.35, .7, rz=-pi/2+.3): gramophone()
with At(X-.35, 3.35): plant(.7, '#3f6f8a', 16, 4, r=.15, wide=.22)
# ---- floor
rug(2.5, 1.5, '#8a2f2a', '#b5522f', '#e2c890', .7, 1.0)
with At(-2.6, 3.2): carton(.45, .4, .36); 
with At(-2.62, 3.2, .36, rz=.3): radio_a(.34, .2, '#4f7f8a')
with At(-2.55, .75, rz=.2): carton(.5, .45, .4, '#c08d58')
with At(-2.5, .75, .4, rz=.5): toaster('#d9a53a')
# ---- workbench (FG)
BX, BY0, BY1, BZ = .7, 1.9, 2.62, .9
bt = wood('#8a5526', '#c48847', 'x', scuff=.35); bl = wood('#6a3a1c', '#9a6034', 'z', scuff=.25); bx = wood('#6a3a1c', '#9a6034', 'x', scuff=.2)
with Tag('FG'):
    box(2.5, BY1-BY0, .07, bt, BX, (BY0+BY1)/2, BZ-.07, .014, seg=3)
    for s in (-1, 1):
        for y in (BY0+.09, BY1-.09): box(.1, .1, BZ-.07, bl, BX+s*1.14, y, 0, .012)
    box(2.2, .03, .2, bx, BX, BY0+.08, BZ-.28, .006); box(2.2, BY1-BY0-.1, .035, bx, BX, (BY0+BY1)/2, .2, .006)
    box(2.18, .02, .45, planks('#5a3018', '#8a4f28', .11, 3., 'zx'), BX, BY1-.12, .2, .003)
    for x, c in ((-.75, '#a8743f'), (-.2, '#c08d58')):
        with At(BX+x, BY0+.33, .235): carton(.42, .36, .27, c)
    with At(BX+.4, BY0+.33, .235, rz=.1): radio_a(.4, .26, '#c96a35')
    with At(BX+.88, BY0+.33, .235): toaster(None, .32)
    # on top
    with At(BX+1.02, BY0+.5, BZ, rz=0): desklamp('#d9622a', on=0, reach=.36, h=.44)
    with At(BX-1.0, BY0+.34, BZ, rz=.35): radio_cathedral(True, .16)
    with At(BX-.62, BY0+.14, BZ): mug('#e0b040')
    with At(BX+.62, BY0+.12, BZ, rz=.4): screwdriver(.22, '#c23b2b')
    with At(BX+.3, BY0+.12, BZ, rz=-.5): screwdriver(.17, '#2f7fa0')
    with At(BX+.86, BY0+.2, BZ): toolcan()
    # opened radio being repaired
    with At(BX+.12, BY0+.34, BZ, rz=-.12):
        box(.4, .22, .015, iron(), bev=.003); 
        for i, (x, y, h) in enumerate(((-.14, .03, .09), (-.07, .05, .11), (0, .02, .08), (.07, .06, .1))): cyl(.017, .02, black(), x, y, .015); cyl(.015, h, glass('#ffd9a8', .15), x, y, .035, bev=.007); sph(.006, emit('#ff9a3a', 25), x, y, .035+h*.45)
        box(.07, .06, .07, iron(), .15, .04, .015); cyl(.045, .03, brass(), .13, -.06, .02); 
        for i, c in enumerate(('#c23b2b', '#2f7fa0', '#d9a02a', '#4f8f4a')): tube([(-.15+i*.05, -.03, .02), (-.1+i*.07, -.09, .05+.01*i), (.02+i*.05, -.03, .02)], .003, paint(c, .4))
    for i in range(9): cyl(.006, .006, brass(), BX+.42+rr.uniform(-.09, .09), BY0+.2+rr.uniform(-.1, .1), BZ, bev=0, seg=10)
    with At(BX-.38, BY0+.17, BZ): lathe([(0, 0), (.05, 0), (.06, .025), (.055, .025), (.045, .006), (0, .006)], paint('#c9c2b0', .4)); [cyl(.007, .008, chrome(), rr.uniform(-.03, .03), rr.uniform(-.03, .03), .007, bev=0, seg=8) for _ in range(10)]
    with At(BX-.3, BY0+.45, BZ): jar(.11, .04, '#b8894a')
    with At(BX-.42, BY0+.5, BZ): jar(.13, .045, '#8fa0a8')
light('SPOT', (BX+.62, BY0+.42, BZ+.5), 55, '#ffb765', .06, (BX+.1, BY0+.3, BZ), 125, .8)
light('POINT', (BX+.2, BY0+.55, BZ+.42), 9, '#ffb060', .12)
with At(BX-.05, 2.05): 
    with Tag('pend'): pendant(2.12, H, '#3f8a7c', .21, 85, beamz=1.0, bs=.35)
with At(BX+.9, 3.1): cyl(.17, .05, paint('#8a3b2a', .5), z=.62, bev=.02); [tube([(0, 0, .62), (.17*math.cos(a), .17*math.sin(a), 0)], .014, bl, False) for a in (0.8, 2.37, 3.94, 5.5)]
light('AREA', (.3, 1.2, 2.7), 95, '#ffb27a', 3.4, (.3, 2.2, 0), sy=2.4, spec=.3)
light('AREA', (-.6, -2.6, 2.3), 60, '#9a8cf0', 3., (0, 3, .9), sy=1.6, spec=.3)
light('SPOT', (-1.0, .9, 2.6), 60, '#ffbf85', .15, (-1.7, 2.6, .5), 60, 1.)
# ---- dead television
TVX, TVY, TVR = -1.55, 2.45, .28; TW, TD, TH, TZ = .78, .46, .6, .3
tvm = wood('#5a2c14', '#96562a', 'x', coat=.35); tvd = paint('#2a1a14', .8)
with At(TVX, TVY, 0, rz=TVR):
    for s in (-1, 1):
        for y in (-.15, .15): cyl(.014, TZ, bl, s*.3, y, 0, r2=.022, rot=(0, 0, 0))
    F = -TD/2+.03
    with Tag('tvbox'):
        for zz in (0, TH-.025): box(TW, TD-.03, .025, tvm, 0, .015, TZ+zz, .008)
        for s in (-1, 1): box(.025, TD-.03, TH, wood('#5a2c14', '#96562a', 'y', coat=.35), s*(TW/2-.0125), .015, TZ, .008)
        box(TW-.04, .012, TH-.04, planks('#4a2614', '#7a4524', .09, 2, 'zx'), 0, TD/2-.02, TZ+.02, 0)
        # interior: chassis leftovers
        box(TW-.05, TD-.06, .012, paint('#7a4a2a', .8, bump=.3), 0, .01, TZ+.025, 0)
        for x, h in ((.26, .1), (.32, .07)): cyl(.018, .02, black(), x, .1, TZ+.037); cyl(.016, h, glass('#e8f0f0', .2), x, .1, TZ+.057, bev=.008)
        for i, c in enumerate(('#c23b2b', '#d9a02a', '#3f8a7c')): tube([(.3-.02*i, .16, TZ+TH-.03), (.25-.05*i, .13, TZ+.42-.03*i), (.31-.03*i, .15, TZ+.28)], .004, paint(c, .4))
    with Tag('tvframe'):
        SW, SH = .52, .43; ox = -.09
        ringframe(TW, TH, .03, SW, SH, .07, .03, tvm, 0, -TD/2, TZ+TH/2, ox, 0)
        ringframe(SW+.05, SH+.05, .09, SW-.012, SH-.012, .065, .014, brass(), ox, -TD/2-.012, TZ+TH/2, bev=.004)
        with At(.275, -TD/2, TZ+TH/2):
            panel_rr(.15, .5, .02, .01, paint('#d8c08a', .4, metal=.2), 0, -.01, 0)
            for zz in (.17, .06): cyl(.036, .03, black(), 0, -.01, zz, rot=RT); cyl(.022, .045, brass(), 0, -.01, zz, rot=RT); box(.006, .01, .04, paint('#f0e6cc'), 0, -.055, zz, .001)
            for i in range(6): box(.11, .008, .008, black(), 0, -.012, -.05-i*.03, .002)
    with Tag('tvscreen'): soft(SW-.0, .07, SH-.0, paint('#2c3a3a', .1, coat=1., bump=0, var=.05), ox, -TD/2+.02, TZ+TH/2-SH/2, r=.42)
    with At(.12, .02, TZ+TH, rz=-.1): fan('#c9583a', .1)
    with At(-.2, 0, TZ+TH): books(.26, .02, .2, 5); 
    with At(-.18, 0, TZ+TH): box(.26, .19, .04, paint('#2f6f78', .6), bev=.004); box(.22, .17, .035, paint('#d79a35', .6), .01, 0, .04, .004, (0, 0, .15)); mug('#c23b2b') if 0 else None
    TVM = _stack[-1].copy()
light('POINT', tuple(TVM @ Vector((ox, 0, TZ+TH-.07))), 2.6, '#ffb060', .05, tag='tvlight'); OPT.add('tvlight')
fw = TVM.to_3x3() @ Vector((0, -1, 0)); sc_ = TVM @ Vector((ox, -TD/2, TZ+TH/2))
def tv(x, y, z): return tuple(TVM @ Vector((x, y, z)))
# ---- drawer mini set (Pop's side of a bench, at x=50)
with At(50, 0, 0):
    dw, dd, dh = .56, .42, .1; dz = .72
    box(1.8, .75, .05, bt, 0, .62, .9-.05, .012, seg=3)                       # bench top, edge at y=.245
    box(1.8, .03, .06, bx, 0, .28, .79, .006); box(.6, .03, .8, bx, -.62, .28, 0, .006); box(.6, .03, .8, bx, .62, .28, 0, .006); box(.65, .03, .7, bx, 0, .28, 0, .006)
    for s in (-1, 1): box(.5, .03, .11, bt, s*.62, .255, .69, .01); cyl(.018, .03, brass(), s*.62, .245, .745, rot=RT); box(.5, .03, .2, bt, s*.62, .255, .44, .01)
    slab(-2, 2, -2, 1, 0, planks('#4a2a17', '#8a5630', .13, 1.3))
    with At(0, .27-dd/2, dz):
        ply = wood('#a8743c', '#d6a466', 'x'); box(dw, dd, .012, paint('#4a6f5e', .95, bump=.4, var=.12, bs=200), z=0, bev=0)
        for s in (-1, 1): box(.016, dd, dh, wood('#a8743c', '#d6a466', 'y'), s*(dw/2), 0, -.01, .003)
        box(dw, .016, dh, ply, 0, dd/2, -.01, .003); box(dw+.05, .025, dh+.035, bt, 0, -dd/2, -.025, .009); cyl(.02, .03, brass(), 0, -dd/2-.012, .03, rot=RT)
        z = .012; r5 = random.Random(11)
        box(.012, dd-.02, .05, ply if 0 else wood('#a8743c', '#d6a466', 'y'), .13, 0, z, .002); box(.14, .012, .05, ply, .205, .03, z, .002)
        def cell(x, y, R, zz=z): cyl(R, .0045, chrome(), x, y, zz, bev=.001, seg=28); cyl(R*.8, .0012, metal('#e6e2d6', .2), x, y, zz+.0045, bev=0, seg=28)
        for i in range(26): cell(.205+r5.uniform(-.05, .05), -.09+r5.uniform(-.07, .09), r5.choice([.006, .008, .01, .0125]), z+r5.choice([0, 0, .005]))
        for x, y, R in ((-.235, -.17, .01), (-.2, -.155, .0125), (-.165, -.175, .008), (-.225, .16, .0125), (.07, -.18, .01), (.095, -.165, .0125), (.1, .17, .01), (-.02, -.185, .008), (.045, -.17, .006)): cell(x, y, R)
        for i in range(4): cyl(.012, .02, brass() if i % 2 else paint('#a33d2c', .5), .165+i*.027, .15-.02*(i % 2), z)
        for x, y, n in ((.17, .08, 14), (.235, .085, 10)):
            cyl(.018, .003, brass(), x, y, z, seg=24, bev=0); [box(.004, .006, .003, brass(), x+.02*math.cos(a), y+.02*math.sin(a), z, 0, (0, 0, a+pi/2)) for a in np.linspace(0, 2*pi, n, False)]
        # wristwatch + tools at left
        with At(-.225, .03, z, rz=.15):
            box(.022, .2, .005, paint('#6a3a1c', .6), bev=.002)
            with At(rx=-pi/2, z=.006): clock_face(.022, rim=chrome(), hands=(5, 10))
        with At(-.18, -.09, z, rz=1.45): screwdriver(.13, '#d9a02a')
        with At(-.255, -.1, z, rz=1.6): screwdriver(.12, '#c23b2b')
    # bench-top dressing at frame top
    with At(-.42, .5, .9, rz=.2): radio_a(.36, .2, '#8a3b2a')
    with At(.05, .45, .9): mug('#3e7c8c')
    with At(.36, .47, .9): jar(.12, .045, '#b8894a')
    with At(.5, .5, .9): jar(.14, .05, '#8fa0a8')
    with At(.2, .36, .9, rz=.3): screwdriver(.2, '#2f7fa0')
    light('SPOT', (.55, .05, 1.75), 48, '#ffb765', .07, (0, .06, .74), 60, .9); light('AREA', (-1.1, -.8, 1.6), 5, '#6f74d8', .8, (0, .1, .7))
def letter(P):  # px corners of a 0.21 x 0.13 envelope lying in the drawer (TL,TR,BR,BL)
    return [[float(v) for v in proj(P, (50+x, .27-dd/2+y, dz+.018))] for x, y in ((-.155, .10), (.075, .12), (.09, -.02), (-.14, -.04))]

warm = dict(dir=[.5, -.8], tint=[1.0, .9, .74], shade=[.52, .42, .56], rim=[.62, .55, 1.0], rim_side=-1, ambient=.42)
M_ = dict(you_front=(-.35, 1.2, 0), pop=(.75, 3.05, 0), you_behind=(0.0, 3.1, 0), you_right=(1.7, 3.1, 0), tv_side=(-2.15, 1.95, 0), kid_front=(-.35, 1.2, 0))
cam('wide', (.15, -1.75, 1.55), (-.05, 3, 1.18), 28, fg=('FG',), light=warm, marks=M_, notes='Pop stands behind the bench (draw between bg and fg). you_front/kid_front/tv_side stand in front of everything (draw after fg). TV with screen in at left.')
cam('bench', (.6, -.55, 1.42), (.6, 3, 1.2), 35, fg=('FG',), light=warm, marks=dict(pop=(.75, 3.02, 0), you_behind=(-.1, 3.05, 0), you_right=(1.55, 3.05, 0), you_front=(-.2, 1.25, 0)), notes='bench is FG; pop / you_behind / you_right stand behind it; you_front stands on camera side (draw after fg).')
cam('cu_bench', (.55, .75, 1.45), (.55, 3, 1.42), 50, .42, 2.25, nocam=('FG', 'pend'), light=dict(warm, dir=[.6, -.5]), marks=dict(pop=(.55, 3.0, 0), you=(.55, 3.0, 0), pop_right=(.95, 3.0, 0), you_left=(.15, 3.0, 0)), notes='blurred shelves, no fg; frame head at 1.6 m.')
L = Vector(sc_)+fw*1.12+Vector((.10, 0, .16))
cam('tv', tuple(L), tuple(Vector(sc_)+Vector((.06, 0, .0))), 40, 2.0, 1.2, fg=('tvframe',), hide=('tvscreen', 'FG', 'pend'), only=('tvlight',), layers=[('_screen', ('tvscreen',))], light=dict(warm, dir=[.3, -1]),
    marks=dict(cash_spot_l=tv(ox-.2, 0, TZ+.04), cash_spot_r=tv(ox+.2, 0, TZ+.04), cash_spot_backtop=tv(ox, .15, TZ+.4), hand_spot=tv(ox, -.3, TZ+.25)), notes='hollow TV: draw cash between bg and fg (cabinet front frame). Interior floor from cash_spot_l to cash_spot_r. shop_tv_screen.png = the glass front alone (RGBA) to slide on/off above the cash, under the frame.',
    extra=dict(opening=lambda P: [[float(v) for v in proj(P, tv(ox+a*SW/2, -TD/2, TZ+TH/2+b*SH/2))] for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))]))
cam('drawer', (50.0, -.36, 1.50), (50.0, .085, .75), 37, 2.8, .82, light=dict(dir=[.6, -.8], tint=[1.0, .9, .72], shade=[.55, .45, .6], rim=[1, .8, .5], rim_side=1, ambient=.45),
    marks=dict(letter_spot=(49.96, .10, .74), hand_spot=(50.05, -.25, .8)), notes='open drawer from above; "letter" = 4 px corners TL,TR,BR,BL for the envelope lying in it.', extra=dict(letter=letter))
if __name__ == '__main__': main('shop', exposure=.8)
