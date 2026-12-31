from lib_b import *
# Oakridge courtyard: lawn with the concrete table, path, oak, glass cafeteria doors; and the front gates
reset(); R = random.Random(21)
MODE = 'gate' if any(k in sys.argv[2] for k in ('ga',)) else 'lawn'
white = mat('#fbf6ea', .5); stone = mat('#e9dcc4', .85, '#d9c8a8', ns=1.2, bump=.3, world=True); red = bricks('#c9694a', '#b35640', '#e6cdb0', soot=.05); path = mat('#e2d8c4', .85, '#d0c4aa', ns=1.1, bump=.25, bs=20, world=True); jn = mat('#b0a288', .9); dkm = mat('#3a3a5c', .5); conc = mat('#c9c7cf', .85, '#b3b1bd', ns=2, bump=.4, bs=24); gl = mat('#9fd0ee', .12, '#7fb6de', coat=1); grass = mat('#86bd4f', .95, '#6fa740', ns=1.4, world=True); iron = mat('#2f3a5c', .45, coat=.3)
A_ = [('#f0952c', '#c8601f'), ('#e2573a', '#b03a2c'), ('#f4bd3a', '#d98a22')]
r2 = random.Random(3); PQ = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#7fb04a']
def leaves(x0, x1, y0, y1, n, z=.03):
    for i in range(n): box((r2.uniform(x0, x1), r2.uniform(y0, y1), z), (.11, .07, .008), mat(r2.choice(['#f0952c', '#e2573a', '#f4bd3a', '#d98a22']), .8), 0, rot=(r2.uniform(-.3, .3), r2.uniform(-.3, .3), r2.uniform(0, 6)))
if MODE == 'lawn':
    box((0, 14, -.06), (60, 60, .1), grass, 0)
    box((0, -1.2, -.04), (60, 4.6, .1), path, .01); [box((x, -1.2, .012), (.03, 4.6, .006), jn, 0) for x in np.arange(-15, 16, 1.6)]; [box((0, y, .012), (60, .03, .006), jn, 0) for y in (-2.3, -.7)]
    box((0, 1.12, .02), (60, .12, .12), stone, .02)
    # building with cafeteria doors on the right and main doors on the left
    box((0, 13, 3.2), (34, 5, 6.4), red, .03); box((0, 10.6, 6.55), (34.6, 5.6, .35), white, .04); box((0, 10.42, .35), (34, .1, .7), stone, .02); box((0, 10.42, 3.3), (34, .12, .22), white, .02)
    for x in (-13, -10.6, -4.4, -2, .4, 2.8, 11.8, 14.2):
        for z in (1.85, 4.85): box((x, 10.46, z), (1.5, .1, 1.7), white, .02); box((x, 10.42, z), (1.3, .06, 1.5), gl, 0); box((x, 10.37, z), (.06, .05, 1.5), white, .004); box((x, 10.37, z+.1), (1.3, .05, .06), white, .004); box((x, 10.36, z-.88), (1.65, .2, .08), white, .01)
    for x in (7.3,): [box((x+k*1.9, 10.46, 4.85), (1.5, .1, 1.7), white, .02) and box((x+k*1.9, 10.42, 4.85), (1.3, .06, 1.5), gl, 0) for k in (-1, 0, 1)]
    # cafeteria front: striped awning, tall glass
    box((7.3, 10.40, 1.45), (5.6, .14, 2.9), white, .02); [box((7.3+k*1.32, 10.32, 1.42), (1.2, .06, 2.6), mat('#bfe6f2', .1, '#9fd2e6', coat=1), .01) for k in (-1.5, 1.5)]; box((7.3, 10.315, 1.42), (2.56, .02, 2.6), emit('#ffe6bc', 1.15), 0); box((7.3, 10.30, .62), (2.56, .02, .55), emit('#f07c66', .95), 0); box((7.3, 10.30, .92), (2.56, .02, .06), emit('#fff2dc', 1.3), 0); [cyl((6.35+i*.38, 10.295, 1.02), .07, .16+.05*(i % 3), emit(PQ[i % 6], 1.1), z0=True) for i in range(6)]; [sph((6.6+i*.7, 10.29, 2.35), .13, emit('#fff6da', 1.5), scale=(1, .1, .8)) for i in range(3)]; [box((7.3+s_*1.30, 10.26, 1.42), (.09, .10, 2.6), white, .01) for s_ in (-1, 1)]
    for i in range(12): box((4.66+i*.48, 9.85, 3.05), (.48, 1.1, .06), mat('#e2574c' if i % 2 else '#fff4e0', .7), .01, rot=(.42, 0, 0))
    box((-7.6, 10.35, 1.3), (2.6, .12, 2.6), white, .02); [box((-7.6+s*.58, 10.27, 1.2), (1.1, .08, 2.4), mat('#2f8f8a', .45, coat=.3), .02) for s in (-1, 1)]; [box((-7.6+s*.58, 10.21, 1.55), (.7, .04, 1.0), gl, 0) for s in (-1, 1)]
    box((7.3, 6.2, -.02), (3.2, 8.2, .1), path, .01); box((-7.6, 6.2, -.02), (2.6, 8.2, .1), path, .01)
    for x, y, h, k in ((4.9, 4.2, 5.6, 0), (-11.5, 5.6, 6.0, 1), (12.4, 6.6, 6.0, 2), (24.2, 7.5, 6.4, 0), (-3.4, 8.3, 4.4, 2), (1.6, 8.6, 4.2, 1)): tree((x, y, 0), h, h*.36, k+int(x) % 5, *A_[k], trunk='#7a5038', leaf=.24, dens=60)
    [bush((x, 9.5, .3), .62, i, '#7ab04a', '#4f8a3a', leaf=.13, dens=120) for i, x in enumerate((-5.4, -4.3, -.4, 3.6, 10.8, 11.9))]
    # low wall + benches far back
    for x in (-10.2, 9.6): box((x, 2.6, .45), (1.7, .42, .07), wood('#c98a4a', '#9a5e2c', 'x'), .015); box((x, 2.82, .8), (1.7, .06, .34), wood('#c98a4a', '#9a5e2c', 'x'), .015); [box((x+s*.7, 2.6, .22), (.07, .36, .44), dkm, .01) for s in (-1, 1)]
    leaves(-12, 24, -3.2, 6.5, 640)
    # bleachers on the right of the lawn
    al = mat('#c9d3e2', .35, coat=.4); bl = mat('#3f7fd0', .5, coat=.2); dk2 = mat('#47557c', .5)
    for k in range(5):
        yb, zb = 4.2+k*.72, .42+k*.40; box((18.2, yb, zb), (6.4, .34, .07), bl if k % 2 == 0 else al, .015); box((18.2, yb+.36, zb-.22), (6.4, .30, .05), al, .01); box((18.2, yb+.53, zb-.05), (6.4, .02, .34), dk2, 0)
    for x in (15.2, 17.2, 19.2, 21.2):
        for k in range(5): box((x, 4.2+k*.72, (.42+k*.40)/2), (.07, .07, .42+k*.40), dk2, .01)
        tube([(x, 4.0, .05), (x, 7.4, 1.95)], .04, dk2)
    for x in (14.98, 21.42): [tube([(x, 4.2+k*.72, .42+k*.4), (x, 4.2+k*.72, 1.30+k*.4)], .026, al) for k in range(5)]; tube([(x, 4.2, 1.30), (x, 7.08, 2.90)], .03, al)
    bush((13.6, 4.6, .3), .7, 21, '#7ab04a', '#4f8a3a', leaf=.13, dens=120); bush((22.9, 4.8, .3), .8, 22, '#7ab04a', '#4f8a3a', leaf=.13, dens=120)
    # a puddle on the concrete
    pd = mat('#8fc0ee', .10, '#7fb2e2', ns=1, coat=1); pts = [(1.75+(.74+.10*math.sin(3*k)+.05*math.sin(5*k+1))*math.cos(k), -.52+(.36+.05*math.sin(2*k+1))*math.sin(k)) for k in np.linspace(0, 2*math.pi, 60, endpoint=False)]; prism(pts, .004, pd, loc=(0, 0, .014), bevel=0); [sph((1.75+a, -.52+b, .018), rr, mat('#d8ecff', .2), scale=(1, .22, .02)) for a, b, rr in ((-.3, .12, .16), (.2, .18, .10))]
    # concrete picnic table + two benches on their own layer
    with into('TB'):
        tx, ty = -1.2, 2.35
        box((tx, ty, .80), (2.1, .86, .13), conc, .035); [box((tx+s*.62, ty, .38), (.26, .62, .74), conc, .04) for s in (-1, 1)]
        box((tx, ty-.78, .46), (2.0, .34, .10), conc, .03); [box((tx+s*.62, ty-.78, .21), (.22, .28, .42), conc, .03) for s in (-1, 1)]
        q = random.Random(4); [sph((tx+q.uniform(-.95, .95), ty-.432, .80+q.uniform(-.04, .04)), .012, mat('#8f8c9c', .9), scale=(1, .3, 1)) for i in range(24)]
    with into('TT'):      # after the kick: slab on its edge, bench on its side
        box((-2.75, 3.15, .45), (2.1, .13, .86), conc, .035, rot=(-.10, .05, .10)); [box((-2.75+s*.62, 3.55, .40), (.26, .74, .62), conc, .04, rot=(-.10, 0, .10)) for s in (-1, 1)]
        box((-.35, 2.05, .19), (2.0, .10, .34), conc, .03, rot=(0, 0, -.12)); [box((-.35+s*.62, 2.27, .16), (.22, .42, .28), conc, .03, rot=(0, 0, -.12)) for s in (-1, 1)]
        q = random.Random(9); [sph((-2.75+q.uniform(-1.4, 1.6), 2.6+q.uniform(-.5, .3), .03), q.uniform(.02, .06), conc, bump=.4, n=2) for i in range(16)]
    sun((-.52, -.62, .62), '#ffe9c0', 5.0, 1.)
else:
    box((0, 14, -.06), (60, 60, .1), grass, 0); box((0, 3, -.03), (4.6, 30, .1), path, .01); [box((0, y, .022), (4.6, .03, .006), jn, 0) for y in np.arange(-8, 18, 1.5)]
    box((0, 17.2, -.02), (60, 6, .1), mat('#6b7390', .9, '#5f6783', ns=2, world=True), 0)
    for s in (-1, 1):
        x = s*2.75; box((x, 7, 1.45), (.85, .85, 2.9), red, .02); box((x, 7, 2.98), (1.05, 1.05, .16), white, .03); sph((x, 7, 3.30), .26, white); box((x, 7, .16), (.98, .98, .32), stone, .02)
        box((s*7.6, 7, .55), (8.8, .4, 1.1), red, .02); box((s*7.6, 7, 1.14), (8.8, .5, .10), white, .02)
        for i in range(22): xx = s*(3.4+i*.38); cyl((xx, 7, 1.15), .026, 1.2, iron, z0=True); sph((xx, 7, 2.40), .05, iron, scale=(1, 1, 1.6))
        [box((s*7.6, 7, z), (8.6, .05, .05), iron, .01) for z in (1.4, 2.2)]
        # open gate leaf, folded towards the camera
        for i in range(8): yy = 6.55-i*.27; tube([(s*2.30, yy, .12), (s*2.30, yy, 2.0+.5*math.sin(math.pi*(i+.5)/16+math.pi/2))], .024, iron)
        [tube([(s*2.30, 6.6, z), (s*2.30, 4.6, z)], .030, iron) for z in (.15, 1.2, 1.9)]
    tube([(-2.75+5.5*k/24, 7, 3.55+.75*math.sin(math.pi*k/24)) for k in range(25)], .05, iron); tube([(-2.75+5.5*k/24, 7, 3.40+.62*math.sin(math.pi*k/24)) for k in range(25)], .035, iron)
    sph((0, 6.95, 4.22), .34, mat('#f2b33d', .4), scale=(1, .25, 1)); prism([(.0, .22), (.06, .07), (.21, .07), (.09, -.03), (.14, -.18), (0, -.09), (-.14, -.18), (-.09, -.03), (-.21, .07), (-.06, .07)], .05, white, loc=(0, 6.86, 4.22), rot=(math.pi/2, 0, 0))
    for x, y, h, k in ((-5.6, 9.6, 6.2, 0), (5.8, 9.4, 6.0, 1), (-10.5, 10, 6.6, 2), (10.8, 10.4, 6.4, 0), (-4.9, 2.8, 5.2, 2), (5.1, 3.0, 5.4, 0)): tree((x, y, 0), h, h*.36, k+int(x) % 5, *A_[k], trunk='#7a5038', leaf=.24, dens=60)
    for i, c in enumerate(('#e9b98a', '#9cc4d8', '#e6a0a0', '#cbb8e6', '#f0d28a')): xx = -12+i*6; box((xx, 25, 2.6), (5.2, 4, 5.2), mat(c, .8), .03); prism([(-2.9, 0), (2.9, 0), (0, 1.9)], 4.4, mat(dark(c, .62), .7), loc=(xx, 25, 5.2+.0), rot=(math.pi/2, 0, 0)); [box((xx+a*1.2, 22.96, 2.9+b*1.3), (.9, .05, .9), gl, .01) for a in (-1, 1) for b in (-.9, .6)]
    leaves(-9, 9, -4, 12, 420); sun((-.45, -.70, .60), '#ffe9c0', 5.0, 1.)
area((0, -9, 5), (0, 4, 1), '#fff4e0', 640, 9)
sky([(0, '#e6f4ff'), (.4, '#8ccaf6'), (1, '#4f9fe8')], .75, 1.)
for x, y, z, s, k in ((-9, 40, 15, 8, 1), (12, 44, 18, 9, 2), (1, 50, 21, 7, 3)): cloud((x, y, z), s, k)
LOOK.update(exp=.72, sat=1.14, wb=(1.01, 1., .99), haze=(60, '#eaf4ff', .22, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.6, -.78], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
M = dict(table=(-1.2, 2.35, 0), oak=(4.9, 4.2, 0), puddle=(1.75, -.55, 0), a=(0, 0, 0), caf=(7.3, 9.8, 0))
def tb(v):
    def f():
        for n_ in ('TB', 'TT'):
            for o in bpy.data.collections[n_].objects: o.hide_render = not v
    return f
V = {'tb': ['TB'], 'tt': ['TT']}
if MODE == 'lawn':
    cam('wide', (0, -7.8, 1.65), (0, 4, 1.45), 29, None, None, V, L, M, 'courtyard')
    cam('mid', (-.6, -4.9, 1.35), (-.6, 4, 1.18), 31, None, None, V, L, M, 'table and lawn')
    cam('r', (3.0, -4.9, 1.35), (3.0, 4, 1.18), 31, None, None, V, L, M, 'path, puddle, oak')
    cam('low', (1.5, -3.4, .42), (1.5, 4, 1.05), 28, None, None, V, L, M, 'low on the concrete')
    cam('caf', (7.3, 4.2, 1.45), (7.3, 11, 1.42), 32, None, None, None, L, M, 'glass doors', pre=tb(0))
    cam('main', (-7.6, 4.2, 1.45), (-7.6, 11, 1.42), 32, None, None, None, L, M, 'main doors', pre=tb(0))
    cam('pud', (1.8, -2.35, 1.15), (1.8, -.45, 0), 34, None, None, None, L, M, 'the puddle', pre=tb(0))
    cam('ble', (18.0, -3.6, 1.40), (18.0, 6, 1.22), 31, None, None, None, L, M, 'bleachers', pre=tb(0))
    cam('ball', (16.6, 1.0, .34), (16.9, 5, .34), 34, None, None, None, L, M, 'under the bleachers', pre=tb(0))
    cam('sq', (3.4, -2.55, 1.20), (3.4, .20, .10), 34, None, None, None, L, M, 'one square of concrete', pre=tb(0))
    cam('sl', (3.4, -2.5, .72), (3.4, 1.2, .30), 34, None, None, None, L, M, 'sneaker height', pre=tb(1) if 0 else tb(0))
    cam('cu', (1.0, -1.7, 1.5), (1.4, 8, 1.62), 55, 1.4, 2.0, None, L, M, 'soft lawn', pre=tb(0))
else:
    cam('ga', (0, -3.4, 1.45), (0, 7, 1.72), 30, None, None, None, L, dict(k=(0, 3.4, 0), g=(0, 7, 0)), 'front gates')
    cam('gal', (0, .2, .45), (0, 7, 1.45), 28, None, None, None, L, dict(k=(0, 3.4, 0)), 'front gates low')
go('court')
