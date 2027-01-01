from lib_b import *
reset(); R = random.Random(5)
st = metal('#c2c6d0', .28); stb = mat('#aeb4c2', .35, metal=1, bump=.05, bs=90); teal = mat('#2f9a92', .4, '#1f6f70', ns=1.5, speck=.2, coat=.3); cream = mat('#f2dfba', .75, '#dcbf92', ns=.8, bump=.25, bs=16, world=True); white = mat('#fff3df', .4); dk = mat('#33304a', .5); yel = mat('#f0a92c', .4, coat=.3); red = mat('#d8432f', .4, coat=.3)
# room x -8..7, y -11..3.4
box((-.5, -4, -.05), (16, 16, .1), checker('#e9d5ae', '#4fa39a', .45, rough=.22, grout='#7a6a5a'), 0)
tl = bricks('#e8efe2', '#cfe3da', '#8fa8a2', 'xz', .16, .16, .005, .18, .35, .0, .5, 1); tly = bricks('#e8efe2', '#cfe3da', '#8fa8a2', 'yz', .16, .16, .005, .18, .35, .0, .5, 1); tt = bricks('#2f9a92', '#227a78', '#8fa8a2', 'xz', .16, .16, .005, .18, .35, .0, .5, 1)
box((-.5, 3.5, 1.7), (16, .2, 3.6), cream, 0); box((-.5, 3.38, .85), (16, .06, 1.7), tl, 0); box((-.5, 3.36, 1.62), (16, .07, .16), tt, .005)
box((7.1, -4, 1.7), (.2, 16, 3.6), cream, 0); box((7., -4, .55), (.08, 16, 1.1), mat('#2f9a92', .5, '#1f6f70', world=True), .01); box((6.97, -4, 1.12), (.08, 16, .07), wood(axis='y'), .01)
box((-.5, -4, 3.45), (16, 16, .1), mat('#e6d8bc', .9), 0); [box((-.5, y, 3.38), (16, .06, .06), mat('#cdbb98'), 0) for y in np.arange(-11, 3, 1.4)]
# window wall x=-8
def wwin(y, w=2.3, z0=1.05, h=1.75):
    f = mat('#fff3df', .5); box((-7.95, y, z0+h/2), (.14, w+.2, h+.2), f, .02); box((-7.9, y, z0+h/2), (.1, w, h), emit('#dff1ff', 1.8, 1.5), 0)
    for k in (-1, 0, 1): box((-7.84, y+k*w/3*.98, z0+h/2), (.06, .05, h), f, .01)
    box((-7.84, y, z0+h*.62), (.06, w, .05), f, .01); box((-7.8, y, z0-.1), (.35, w+.3, .06), f, .015)
    for k in range(5): bush((-7.7, y-w/2+.4+k*.4, z0-.05), .1, k, leaf=.05, dens=900) if k in (0, 3) else None
box((-8.05, -4, 1.7), (.2, 16, 3.6), cream, 0); box((-7.95, -4, .5), (.08, 16, 1.), mat('#2f9a92', .5, '#1f6f70', world=True), .01)
for y in (-8.6, -5.6, -2.6, .4): wwin(y)
# ---- kitchen behind counter
box((-3.6, 3.05, .45), (3.4, .6, .9), stb, .02); box((-3.6, 3.05, .92), (3.5, .68, .04), st, .012)
def pot(x, y, z, r, h, m, lid=True):
    lathe((x, y, z), [(0, 0), (r*.92, 0), (r, .03), (r, h), (r*1.05, h+.01), (r*.97, h+.012), (r*.95, h*.6), (0, h*.6)], m)
    if lid: lathe((x, y, z+h+.012), [(r*1.03, 0), (r*.9, .03), (r*.3, .06), (.02, .065), (.02, .09), (.035, .1), (0, .115)], m)
    [tube([(x+s*r, y, z+h*.75), (x+s*(r+.05), y, z+h*.75), (x+s*(r+.05), y, z+h*.6), (x+s*r, y, z+h*.6)], .009, dk) for s in (-1, 1)]
pot(-4.7, 3., .94, .2, .3, st); pot(-4.15, 3.05, .94, .16, .2, mat('#d8432f', .3, coat=.5)); pot(-3.55, 3., .94, .22, .36, st); pot(-2.9, 3.05, .94, .14, .18, mat('#f0a92c', .3, coat=.5)); pot(-2.45, 3., .94, .17, .26, st, False)
# hood
prism([(-.55, 0), (.55, 0), (.25, .55), (.25, 1.2), (-.25, 1.2), (-.25, .55)], 3.4, stb, (-5.3, 3., 2.2), (math.pi/2, 0, math.pi/2), .015); box((-3.6, 2.5, 2.2), (3.5, .06, .1), st, .01)
# steel rack shelves with stuff
def shelf(x, y, w, zs, seed, d=.34):
    r = random.Random(seed)
    for z in zs:
        box((x, y, z), (w, d, .03), wood('#c98a50', '#8f5531'), .006); [box((x+s*(w/2-.12), y+.05, z-.07), (.03, d*.7, .1), dk, .005) for s in (-1, 1)]; u = x-w/2+.1
        while u < x+w/2-.12:
            t = r.random(); rr = r.uniform(.05, .085)
            if t < .35: h = r.uniform(.13, .22); cyl((u+rr, y, z+.015), rr, h, mat(r.choice(('#d8432f', '#f0a92c', '#2f9a92', '#7aa04a', '#e8dcc0')), .35, coat=.3), z0=True, bevel=.01); cyl((u+rr, y, z+.015+h), rr*.96, .012, st, z0=True)
            elif t < .6: h = r.uniform(.12, .2); cyl((u+rr, y, z+.015), rr, h, mat(r.choice(('#c98f4a', '#a5482f', '#e2c27a', '#6f8a3a')), .5), z0=True, bevel=.02); cyl((u+rr, y, z+.015), rr*1.05, h+.03, glass(), z0=True, bevel=.01); cyl((u+rr, y, z+.045+h), rr*.8, .03, red, z0=True)
            elif t < .82:
                for k in range(r.randint(3, 7)): lathe((u+rr*1.3, y, z+.015+k*.014), [(0, 0), (rr*.8, 0), (rr*1.35, .02), (rr*1.33, .025), (rr*.75, .008), (0, .008)], white)
                rr *= 1.35
            else: box((u+rr, y, z+.1), (rr*2, .16, .17), mat(r.choice(('#e8dcc0', '#f0a92c', '#2f9a92')), .7), .01)
            u += rr*2+r.uniform(.02, .06)
shelf(.7, 3.2, 3., (1.95, 2.4), 3); shelf(4.4, 3.2, 2.4, (1.95, 2.4), 4)
# utensil rail
tube([(-1.7+.0, 3.3, 1.5), (2.2, 3.3, 1.5)], .012, st, smooth=False)
for k in range(9):
    x = -.6+k*.3; L = R.uniform(.25, .36); between((x, 3.27, 1.49), (x, 3.27, 1.49-L), .009, st if k % 2 else wood(axis='z'))
    if k % 3 == 0: sph((x, 3.25, 1.45-L), .05, st, (1, .5, 1))
    elif k % 3 == 1: box((x, 3.26, 1.43-L), (.08, .012, .13), st, .02)
    else: cyl((x, 3.25, 1.45-L), .02, .12, st, r2=.05)
box((1., 3.05, .45), (4.6, .6, .9), stb, .02); box((1., 3.05, .92), (4.7, .68, .04), wood('#c98a50', '#8f5531'), .012)
box((.2, 3.05, 1.06), (.5, .34, .24), red, .05); [cyl((.1+k*.2, 2.87, 1.06), .03, .02, st, rot=(1.57, 0, 0)) for k in range(2)]
for k in range(4): sph((1.+R.uniform(-.1, .1), 3.+R.uniform(-.08, .08), .99+(.07 if k == 3 else 0)), .055, mat(('#d8432f', '#7aa04a', '#f0a92c', '#d8432f')[k], .35, coat=.4))
box((2.2, 3., 1.2), (.7, .5, .55), st, .03); box((2.12, 2.74, 1.2), (.46, .02, .36), mat('#1c1a2a', .1, coat=1), .02); [cyl((2.46, 2.74, 1.33-k*.1), .025, .03, dk, rot=(1.57, 0, 0)) for k in range(3)]
box((5.4, 2.95, 1.02), (1.2, .8, 2.04), stb, .03); box((5.4, 2.54, 1.02), (.02, .02, 1.9), dk, 0); [box((5.4+s*.1, 2.5, 1.2), (.03, .05, .5), st, .01) for s in (-1, 1)]
# food-picture boards (no text)
def board(x, z, k):
    box((x, 3.33, z), (1., .05, .62), wood('#a8683a', '#6f3f26'), .015); box((x, 3.3, z), (.9, .03, .52), mat(('#2f5a52', '#f7d98a', '#e98a5a')[k % 3], .7), .005); y = 3.28
    if k == 0: cyl((x, y, z), .19, .012, white, rot=(1.57, 0, 0)); sph((x-.05, y, z-.02), .09, mat('#c98f4a'), (1.2, .15, .7)); [sph((x+.08+R.uniform(-.04, .04), y-.005, z+R.uniform(-.06, .05)), .022, mat('#7aa04a'), n=2) for _ in range(10)]
    if k == 1: prism([(-.2, .12), (.2, .12), (0, -.2)], .02, mat('#f0b545'), (x, y, z), (1.57, 0, 0)); tube([(x-.21, y-.01, z+.13), (x, y-.01, z+.16), (x+.21, y-.01, z+.13)], .03, mat('#b5703a')); [cyl((x+a, y-.02, z+b), .035, .012, red, rot=(1.57, 0, 0)) for a, b in ((-.06, .05), (.07, .04), (0, -.06))]
    if k == 2: sph((x, y, z+.02), .15, red, (1, .15, .95)); between((x, y-.01, z+.15), (x+.03, y-.01, z+.22), .01, dk); sph((x+.08, y-.01, z+.19), .05, mat('#5a9a3a'), (1.2, .2, .5))
for k, x in enumerate((-.9, .35, 1.6)): board(x, 2.98, k)
c = cyl((3.1, 3.34, 2.75), .24, .06, white, rot=(1.57, 0, 0), bevel=.02); cyl((3.1, 3.37, 2.75), .27, .05, teal, rot=(1.57, 0, 0), bevel=.02); between((3.1, 3.29, 2.75), (3.1, 3.29, 2.9), .008, dk); between((3.1, 3.29, 2.75), (3.2, 3.29, 2.7), .01, dk)
# ---- counter (FG): y 0..0.75
with into('FG'):
    for k in range(9): box((-4.6+k*1.02, .37, .47), (1.0, .7, .86), teal, .02); box((-4.6+k*1.02, .005, .5), (.86, .02, .62), mat('#38aca2', .4, '#268582', coat=.3), .02)
    box((-.5, .36, .05), (9.3, .66, .1), dk, .01); box((-.5, .37, .92), (9.4, .82, .05), st, .015); box((-.5, .0, .74), (9.3, .03, .07), yel, .005)
    for h in (0, .08, .16): tube([(-5.1, -.13-h, .84), (4.1, -.13-h, .84)], .013, st, smooth=False)
    for k in range(6): box((-4.8+k*1.7, -.15, .8), (.03, .3, .03), st, .004)
    # food pans
    def pan(x, m, kind, seed):
        r = random.Random(seed); box((x, .42, .955), (.56, .46, .035), st, .015); box((x, .42, .968), (.5, .4, .02), mat('#5a5a68', .4, metal=1), .01)
        if kind == 'heap':
            for k in range(9): sph((x+r.uniform(-.16, .16), .42+r.uniform(-.12, .12), .975+r.uniform(0, .03)), r.uniform(.07, .11), m, (1, 1, .6), bump=.25, seed=k)
        elif kind == 'peas': [sph((x+r.uniform(-.23, .23), .42+r.uniform(-.18, .18), .985+r.uniform(0, .04)), .021, m, n=2) for k in range(170)]
        elif kind == 'lumps': [sph((x-.16+.16*(k % 3), .32+.18*(k//3), 1.), .085, m, (1, .85, .6), bump=.35, freq=2.5, seed=k+seed) for k in range(6)]
        elif kind == 'sticks': [between((x+r.uniform(-.2, .2), .42+r.uniform(-.15, .15), .98+r.uniform(0, .05)), (x+r.uniform(-.2, .2), .42+r.uniform(-.15, .15), 1.+r.uniform(0, .05)), .011, m, 6) for k in range(60)]
    gb = mat('#8d7b6c', .32, '#5e5249', ns=9, na=.8, bump=.6, bs=22, coat=.6, bdist=.01)
    pan(-3.1, mat('#f3dfa8', .5, coat=.2), 'heap', 1); pan(-2.45, mat('#6f9e3a', .35, coat=.3), 'peas', 2); pan(-1.8, mat('#e58a2f', .35, coat=.3), 'sticks', 3); pan(1.25, mat('#f2c23a', .35, coat=.3), 'peas', 4); pan(1.9, gb, 'lumps', 5); pan(2.55, mat('#c0492f', .3, coat=.6), 'heap', 6)
    # sneeze guards left and right, leaving the serving gap in the middle
    for a, b in ((-3.6, -1.35), (.85, 3.0)):
        for x in (a, b): tube([(x, .72, .94), (x, .72, 1.38), (x, .55, 1.5), (x, .1, 1.5)], .014, st, smooth=False)
        box(((a+b)/2, .4, 1.5), (b-a, .62, .015), glass(), .003); tube([(a, .1, 1.5), (b, .1, 1.5)], .014, st, smooth=False); g = box(((a+b)/2, .1, 1.33), (b-a, .012, .3), glass(), .003, rot=(.25, 0, 0))
        [cyl(((a+b)/2+s*.55, .42, 1.47), .07, .04, emit('#ffb45a', 9), z0=True) for s in (-1, 1)]
    # tray stack + napkins + tongs + bell
    [box((3.6, .35, .955+k*.018), (.46, .36, .016), mat(('#d8432f', '#f0a92c', '#2f9a92')[k % 3], .5), .008, rot=(0, 0, R.uniform(-.04, .04))) for k in range(13)]
    lathe((.62, .22, .945), [(.0, 0), (.055, 0), (.055, .008), (.045, .02), (.03, .04), (.008, .048), (.008, .06), (0, .062)], metal('#e0b050', .2)); box((-1.1, .25, .99), (.14, .11, .1), st, .015); box((-1.1, .25, 1.045), (.11, .08, .02), white, .004)
# extra ladle pot near server
# ---- lunch tables
def table(x, y, rz, c):
    with grab() as g:
        box((0, 0, .72), (2.4, .8, .05), mat(c, .3, coat=.4), .02, seg=3); box((0, 0, .715), (2.42, .82, .025), st, .01)
        for s in (-1, 1):
            tube([(s*.8, -.7, .02), (s*.8, -.55, .4), (s*.8, -.1, .69), (s*.8, .1, .69), (s*.8, .55, .4), (s*.8, .7, .02)], .02, st); box((0, s*.72, .43), (2.4, .3, .04), wood('#d9a262', '#a8693a'), .015); [box((k*.8, s*.6, .4), (.04, .4, .03), st, .005) for k in (-1, 1)]
    g.move((x, y, 0), rz)
for i, y in enumerate((-9.2, -6.8, -4.4)):
    for j, x in enumerate((-5.6, -2.2, 1.8, 5.0)): table(x, y, 0, ('#f0b545', '#e8694a', '#4fb0a5')[(i+j) % 3])
def tray(x, y, z, rz, seed, c='#e8694a'):
    r = random.Random(seed)
    with grab() as g: box((0, 0, .012), (.4, .3, .018), mat(c, .4), .008); cyl((-.06, 0, .02), .1, .015, white, z0=True); sph((-.07, .01, .04), .05, mat(r.choice(('#c98f4a', '#7aa04a', '#e2c27a'))), (1.2, 1, .5), bump=.3); box((.12, .06, .08), (.065, .065, .12), white, .006); cyl((.12, -.07, .02), .03, .09, mat('#e58a2f'), z0=True)
    g.move((x, y, z), rz)
for k in range(11): i, j = k % 3, (k*5) % 4; tray((-5.6, -2.2, 1.8, 5.)[j]+R.uniform(-.8, .8), (-9.2, -6.8, -4.4)[i]+R.choice((-.2, .2)), .745, R.uniform(-.2, .2), k, R.choice(('#e8694a', '#4fb0a5', '#f0b545')))
# pennants, posters, plants, bin
pc = ['#e8694a', '#f0b545', '#4fb0a5', '#fff3df']
for x0, x1, y in ((-7.8, 6.9, -1.2), (-7.8, 6.9, -5.6)):
    f = lambda t: Vector((x0+(x1-x0)*t, y, 3.2-.3*abs(math.sin(t*math.pi*3)))); tube([f(i/40) for i in range(41)], .008, white, res=1, smooth=False)
    for i in range(44): p = f((i+.5)/44); mesh([p-Vector((.12, 0, 0)), p+Vector((.12, 0, 0)), p-Vector((0, .02, .28))], [(0, 1, 2)], mat(pc[i % 4], .8))
cyl((5.9, -.6, 0), .28, .75, mat('#4a5570', .5), z0=True, r2=.32, bevel=.03); cyl((5.9, -.6, .75), .33, .1, mat('#33304a', .5), z0=True, bevel=.04)
cyl((-6.9, 1.7, 0), .26, .5, red, r2=.33, z0=True, bevel=.03); bush((-6.9, 1.7, .5), .42, 7, n=6, leaf=.14, dens=200)
# pendant lamps over the counter
for x in (-2.9, -.45, 2.):
    between((x, .5, 2.55), (x, .5, 3.4), .01, dk); lathe((x, .5, 2.3), [(.24, 0), (.23, .06), (.14, .17), (.05, .22), (.04, .28), (0, .28)], yel); cyl((x, .5, 2.31), .2, .02, emit('#ffdf9f', 14)); spot((x, .5, 2.28), (x, .5, 0), '#ffc678', 210, 105, .7, .1)
# ---- tray hero (on table near camera), at (30,0)
X = 30
box((X, 0, -.03), (3, 2, .06), wood('#d9a262', '#a8693a', 'x', planks=(1.4, .19), rough=.35, coat=.4), .01)
tr = mat('#e8694a', .4, '#c04a34', ns=5, na=.5, bump=.25, bs=160, speck=.5, coat=.2)
def dish(x, y, w, h, rimh=.022):
    p = rrect(w, h, min(w, h)*.28); q = rrect(w-.03, h-.03, min(w, h)*.24); n = len(p); V = [(a, b, rimh) for a, b in p]+[(a, b, .006) for a, b in q]; F = [(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]+[tuple(range(n, 2*n))]; o = mesh(V, F, tr, (x, y, .004), True); o.data.set_sharp_from_angle(angle=.6)
outer = prism(rrect(.46, .345, .035, 8), .02, mat('#c9503a', .4), (X, 0, 0), bevel=.006)
# tray built as a slab with boolean-free inset dishes: rim plate pieces
tb = prism(rrect(.45, .335, .03, 8), .009, tr, (X, 0, .017), bevel=.004)
cells = [(X-.095, -.045, .225, .2), (X+.13, -.075, .165, .14), (X+.13, .075, .165, .13), (X-.155, .108, .1, .075), (X-.035, .108, .11, .075)]
cut = []
for x, y, w, h in cells: o = prism(rrect(w, h, .028, 6), .06, tr, (x, y, .008), bevel=0); cut.append(o)
for o in cut:
    for q in (tb, outer): b = q.modifiers.new('c', 'BOOLEAN'); b.object = o; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
    o.hide_render = True
for q in (tb, outer): mods = [m for m in q.modifiers if m.type == 'BEVEL']; q.modifiers.move(0, len(q.modifiers)-1); q.modifiers[-1].width = .003
box((X, 0, .004), (.44, .325, .009), tr, .002)
# the lump
def lumpm(t):
    v = t.obj(False); n = t.noise(v, 26, 6, .65, .4); f = t.noise(v, 110, 4, .6); c = t.mix(t.ramp(n, [(.3, 0.), (.7, 1.)]), '#b39c82', '#7d6c5e'); c = t.mix(t.ramp(f, [(.58, 0.), (.7, 1.)]), c, '#cdb894'); c = t.mix(t.ramp(t.noise(v, 44, 3), [(.62, 0.), (.7, 1.)]), c, '#6d7a55')
    return dict(col=c, rough=t.ramp(n, [(.3, .16), (.7, .5)]), bump=t.math('ADD', n, t.math('MULTIPLY', f, .4)), bstr=.9, bdist=.008, coat=.22, sss=.1)
lm = custom(lumpm); sph((X-.1, -.04, .034), .066, lm, (1.15, .95, .72), bump=.42, freq=1.6, seed=3, n=5); sph((X-.052, -.075, .024), .032, lm, (1.2, 1, .7), bump=.4, seed=8, n=4); sph((X-.15, -.078, .02), .022, lm, (1.2, 1, .7), bump=.4, seed=9, n=4)
gravy = mat('#7a5636', .12, '#573a26', ns=20, coat=1, bump=0); sph((X-.095, -.045, .0125), .1, gravy, (1, .82, .035), bump=.25, freq=1.7, seed=4, n=4)
for k in range(75): a, b = R.uniform(-.06, .06), R.uniform(-.048, .048); sph((X+.13+a, -.075+b, .02+R.uniform(0, .014)*(1-abs(a)*12)), .0072, mat('#6f9e3a', .3, '#4d7a2c', coat=.4), n=2)
sph((X+.13, .075, .02), .05, mat('#f6e6b8', .45, coat=.2), (1.15, .9, .55), bump=.3, freq=2, n=4, seed=2); sph((X+.13, .072, .046), .012, mat('#ffcf4a', .2, coat=.6), (1.2, 1, .5))
for k in range(7): cyl((X-.18+.022*(k % 4)+R.uniform(-.004, .004), .1+.022*(k//4), .018), .013, .008, mat('#e8792f', .35, coat=.4), rot=(R.uniform(-.4, .4), .2, 0), n=16)
box((X-.035, .108, .03), (.06, .045, .035), mat('#8a4a2a', .5, '#5f3020', bump=.6, bs=30), .008)
fk = metal('#d5d8e2', .18)
box((X+.3, -.06, .006), (.013, .12, .005), fk, .002); box((X+.3, .01, .006), (.02, .035, .005), fk, .004); [box((X+.292+.0055*k, .045, .006), (.003, .05, .004), fk, .001) for k in range(4)]
cushion((X+.31, -.01, .003), (.13, .24, .005), fabric('#fff3df', '#e8d6b8', plane='xy'), rot=(0, 0, .06), puff=.05)
# milk carton + juice cup, orange
box((X-.32, .1, .045), (.07, .07, .09), white, .003); box((X-.32, .1, .04), (.0705, .0705, .03), mat('#3a8fc8', .5), .003); prism([(-.035, 0), (.035, 0), (0, .035)], .07, white, (X-.355, .1, .09), (math.pi/2, 0, math.pi/2), .002); box((X-.32, .1, .13), (.07, .004, .018), white, .001)
sph((X-.36, -.1, .036), .037, mat('#f08a24', .4, '#d86a18', bump=.5, bs=220, coat=.2), n=4); sph((X-.36, -.1, .072), .005, mat('#5a7a2a'))
[sph((X+R.uniform(-.4, .4), R.choice((-.24, .23))+R.uniform(-.03, .03), .003), R.uniform(.002, .005), mat('#c98f4a'), bump=.4, n=2, seed=k) for k in range(26)]
# ---- lights
with into('ROOM'):
    sun((-.75, -.38, .52), '#ffd894', 7, 1); area((-7.6, -3.5, 1.9), (0, -2.5, .8), '#dcecff', 330, 9, 1.8); area((-1, -4.5, 3.3), (-1, -4.5, 0), '#fff0d5', 130, 9, 7, gloss=False); area((-.4, -2.6, 3.), (-.3, 1.2, 1.2), '#ffe6c4', 110, 3); area((-.5, 1.9, 3.2), (-.5, 3.4, 1.2), '#ffd9a8', 95, 7, .7)
    area((3.8, 1.8, 2.6), (0, 1.3, 1.4), '#ffb870', 60, .8)
with into('TRAYL'): area((X-1.1, .8, 1.3), (X, 0, 0), '#fff0d8', 34, .7); area((X+1., -.9, 1.), (X, 0, 0), '#7fb8ff', 12, 1.); spot((X-.9, 1.4, 1.1), (X-.05, 0, 0), '#ffd08a', 45, 40, .6, .06)
# hide wall x=-8 from sun
for o in bpy.data.objects:
    if o.type == 'MESH' and (o.location.x < -7.4 or o.location.z > 3.3): o.visible_shadow = False
sky([(0, '#cfe8ff'), (1, '#7fb8f0')], .55)
def rig(n):
    def f():
        for k in ('ROOM', 'TRAYL'):
            for o in bpy.data.collections[k].objects: o.hide_render = k != n
    return f
LOOK.update(exp=.74, sat=1.15, haze=(80, '#ffe2b0', .25, .6), bloom=.2)
L = dict(dir=[-.7, -.7], tint=[1.04, 1., .93], shade=[.7, .6, .74], rim=[1, .86, .6], rim_side=-1, ambient=.65)
mk = dict(dot=(-.2, 1.15, 0), you=(-1.2, -.62, 0), you_r=(.95, -.65, 0))
cam('counter', (.15, -3.45, 1.52), (-.2, 1., 1.2), 31, 5, 4.4, {'fg': ['FG']}, L, dict(mk, queue=(-2.4, -.9, 0)), 'DOT stands behind counter (bg < dot < fg), student in front of counter drawn AFTER fg', rig('ROOM'))
cam('cu_dot', (.12, -.9, 1.62), (-.22, 1.15, 1.42), 42, .9, 2.1, {'fg': ['FG']}, L, dict(dot=mk['dot']), 'single on DOT; fg only a sliver if at all', rig('ROOM'))
cam('tray', (X, -.17, .92), (X, .005, 0), 42, 5, .86, None, dict(dir=[-.6, -.6], tint=[1.05, 1, .92], shade=[.6, .55, .8], ambient=.6), dict(lump=(X-.1, -.04, .05), tray=(X, 0, 0), napkin=(X+.31, 0, 0)), 'top-down tray, units are real metres; lump at mark', rig('TRAYL'), dict(haze=None, exp=1.12))
cam('wide', (-5.2, -10.4, 2.05), (.9, -1.2, 1.15), 26, None, None, None, L, dict(dot=mk['dot'], you=(-1.1, -.95, 0), table1=(1.4, -5.1, 0), table2=(-1.6, -7.5, 0), aisle=(-.2, -3., 0)), 'extra: cafeteria establishing (counter baked into bg)', rig('ROOM'))
go('cafe')
