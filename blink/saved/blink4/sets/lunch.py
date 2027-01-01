from lib_b import *
reset(); R = random.Random(5)
st = metal('#c2c6d0', .28); stb = mat('#aeb4c2', .35, metal=1, bump=.05, bs=90); teal = mat('#2f9a92', .4, '#1f6f70', ns=1.5, speck=.2, coat=.3); cream = mat('#f2dfba', .75, '#dcbf92', ns=.8, bump=.25, bs=16, world=True); white = mat('#fff3df', .4); dk = mat('#33304a', .5); yel = mat('#f0a92c', .4, coat=.3); red = mat('#d8432f', .4, coat=.3)
# room x -8..7, y -11..3.4
box((-.5, -4, -.05), (16, 16, .1), checker('#e9d5ae', '#4fa39a', .45, rough=.22, grout='#7a6a5a'), 0)
tl = bricks('#e8efe2', '#cfe3da', '#8fa8a2', 'xz', .16, .16, .005, .18, .35, .0, .5, 1); tly = bricks('#e8efe2', '#cfe3da', '#8fa8a2', 'yz', .16, .16, .005, .18, .35, .0, .5, 1); tt = bricks('#2f9a92', '#227a78', '#8fa8a2', 'xz', .16, .16, .005, .18, .35, .0, .5, 1)
box((-.5, 3.5, 1.7), (16, .2, 3.6), cream, 0); box((-.5, 3.38, .85), (16, .06, 1.7), tl, 0); box((-.5, 3.36, 1.62), (16, .07, .16), tt, .005)
box((7.1, -4, 1.7), (.2, 16, 3.6), cream, 0); box((7., -4, .55), (.08, 16, 1.1), mat('#2f9a92', .5, '#1f6f70', world=True), .01); box((6.97, -4, 1.12), (.08, 16, .07), wood(axis='y'), .01)
SX0, SX1, SY0, SY1 = -2.7, 1.3, -4.9, -1.9; cl = mat('#f4ead2', .9); wfr = mat('#ffffff', .4, coat=.2)
cbox((-8.5, -12, 3.4), (SX0, 4, 3.5), cl, 0); cbox((SX1, -12, 3.4), (7.5, 4, 3.5), cl, 0); cbox((SX0, -12, 3.4), (SX1, SY0, 3.5), cl, 0); cbox((SX0, SY1, 3.4), (SX1, 4, 3.5), cl, 0)
for x in (SX0, SX1): box((x, (SY0+SY1)/2, 3.62), (.1, SY1-SY0+.1, .5), wfr, .012)
for y in (SY0, SY1): box(((SX0+SX1)/2, y, 3.62), (SX1-SX0+.1, .1, .5), wfr, .012)
for k in range(1, 4): box((SX0+(SX1-SX0)*k/4, (SY0+SY1)/2, 3.82), (.05, SY1-SY0, .07), wfr, .006)
for k in range(1, 3): box(((SX0+SX1)/2, SY0+(SY1-SY0)*k/3, 3.82), (SX1-SX0, .05, .07), wfr, .006)
SKY = box(((SX0+SX1)/2, (SY0+SY1)/2, 4.1), (9, 8, .02), emit('#d8f0ff', 2.6, 1.5), 0)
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
    chs = mat('#ffc94a', .35, '#f59a2e', ns=9, coat=.35, bump=.4, bs=30); cru = mat('#d98e42', .6, '#b5662a', ns=8, bump=.3); pep = mat('#d8382a', .35, '#b02a22', ns=6, coat=.4); ckm = mat('#d99a4e', .75, '#b5702f', ns=14, na=.8, bump=.6, bs=40); chp = mat('#4a2a1e', .4, coat=.3); tea = mat('#c8641e', .08, '#a84a14', ns=1, coat=1); wt = mat('#fffdf6', .3, coat=.4)
    def slic(x, y, z, rz, sd=0, s=1.):
        r = random.Random(sd)
        with grab() as g:
            prism([(-.115*s, .15*s), (.115*s, .15*s), (0, -.17*s)], .022, chs, (0, 0, 0), bevel=.006); tube([(-.125*s, .155*s, .016), (0, .18*s, .018), (.125*s, .155*s, .016)], .026*s, cru)
            for a, b in ((-.045, .09), (.05, .07), (0, -.01)): cyl((a*s, b*s, .023), .03*s, .007, pep, bevel=.002)
            for q in range(5): sph((r.uniform(-.05, .05)*s, r.uniform(-.06, .12)*s, .026), .008, mat('#5f9a3a', .5), (1.4, .8, .5), n=2)
        g.move((x, y, z), rz)
    for cx in (-3.05, -2.1): box((cx, .40, .955), (.84, .52, .03), st, .012); [slic(cx-.29+.145*k, .40+.03*(k % 2)-.01, .972, 3.14*(k % 2)+R.uniform(-.05, .05), k, 1.2) for k in range(5)]
    box((1.3, .40, .955), (.72, .50, .03), wt, .012)
    for k in range(15): x_, y_, z_ = 1.04+.13*(k % 5), .25+.15*((k//5) % 3), .985+R.uniform(0, .01); cyl((x_, y_, z_), .062, .022, ckm, rot=(R.uniform(-.1, .1), R.uniform(-.1, .1), 0), bevel=.009); [cyl((x_+R.uniform(-.035, .035), y_+R.uniform(-.035, .035), z_+.012), .008, .006, chp) for _ in range(6)]
    for k in range(10):
        x_, y_ = 1.86+.145*(k % 5), .28+.2*(k//5); cyl((x_, y_, .945), .042, .135, tea, r2=.05, z0=True, bevel=.006); cyl((x_, y_, .944), .045, .165, glass('#f4fbff', .03, .18), r2=.054, z0=True); [box((x_+R.uniform(-.018, .018), y_+R.uniform(-.018, .018), 1.075), (.026, .026, .024), glass('#ffffff', .05, .5), .004, rot=(.4, .3, k)) for _ in range(2)]; cyl((x_, y_, 1.105), .056, .008, wt, bevel=.002); between((x_+.01, y_, 1.0), (x_+.03, y_, 1.21), .006, mat('#ff5a4a', .5)); sph((x_-.045, y_-.02, 1.10), .026, mat('#ffe14a', .4), (.3, 1, 1))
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
    for j, x in enumerate((-5.6, -2.2, 1.8, 5.0)):
      with into('T1' if (i, j) == (2, 1) else 'TX' if i == 1 else 'TY'): table(x, y, 0, ('#f0b545', '#e8694a', '#4fb0a5')[(i+j) % 3])
def tray(x, y, z, rz, seed, c='#e8694a'):
    r = random.Random(seed)
    with grab() as g: box((0, 0, .012), (.4, .3, .018), mat(c, .4), .008); cyl((-.06, 0, .02), .1, .015, white, z0=True); sph((-.07, .01, .04), .05, mat(r.choice(('#c98f4a', '#7aa04a', '#e2c27a'))), (1.2, 1, .5), bump=.3); box((.12, .06, .08), (.065, .065, .12), white, .006); cyl((.12, -.07, .02), .03, .09, mat('#e58a2f'), z0=True)
    g.move((x, y, z), rz)
for k in range(11):
  i, j = k % 3, (k*5) % 4
  if (i, j) != (2, 1):
   with into('TX' if i == 1 else 'TY'): tray((-5.6, -2.2, 1.8, 5.)[j]+R.uniform(-.8, .8), (-9.2, -6.8, -4.4)[i]+R.choice((-.2, .2)), .745, R.uniform(-.2, .2), k, R.choice(('#e8694a', '#4fb0a5', '#f0b545')))
# pennants, posters, plants, bin
pc = ['#e8694a', '#f0b545', '#4fb0a5', '#fff3df']
for x0, x1, y in ((-7.8, 6.9, -1.2), (-7.8, 6.9, -6.2)):
    f = lambda t: Vector((x0+(x1-x0)*t, y, 3.2-.3*abs(math.sin(t*math.pi*3)))); tube([f(i/40) for i in range(41)], .008, white, res=1, smooth=False)
    for i in range(44): p = f((i+.5)/44); mesh([p-Vector((.12, 0, 0)), p+Vector((.12, 0, 0)), p-Vector((0, .02, .28))], [(0, 1, 2)], mat(pc[i % 4], .8))
cyl((5.9, -.6, 0), .28, .75, mat('#4a5570', .5), z0=True, r2=.32, bevel=.03); cyl((5.9, -.6, .75), .33, .1, mat('#33304a', .5), z0=True, bevel=.04)
cyl((-6.9, 1.7, 0), .26, .5, red, r2=.33, z0=True, bevel=.03); bush((-6.9, 1.7, .5), .42, 7, n=6, leaf=.14, dens=200)
box((-.5, -12, 1.7), (16, .2, 3.6), cream, 0); box((-.5, -11.88, .55), (16, .08, 1.1), mat('#2f9a92', .5, '#1f6f70', world=True), .01); box((-.5, -11.85, 1.12), (16, .08, .07), wood(axis='x'), .01)
for sx in (-1, 1): box((-.4+sx*.56, -11.86, 1.1), (1.08, .08, 2.2), red, .02); box((-.4+sx*.56, -11.8, 1.5), (.5, .05, .7), emit('#dff1ff', 1.2), .02); tube([(-.4+sx*.12, -11.78, .9), (-.4+sx*.12, -11.72, .95), (-.4+sx*.12, -11.72, 1.2), (-.4+sx*.12, -11.78, 1.25)], .016, st)
for k, x in enumerate((-4.6, 3.6)): box((x, -11.84, 1.95), (1.3, .06, .9), wood('#a8683a', '#6f3f26'), .02); box((x, -11.8, 1.95), (1.16, .04, .78), mat(('#ffcf5a', '#ff9a7a')[k], .7), .01); [cyl((x-.3+.3*q, -11.77, 1.95), .11, .02, mat(('#ff5a4a', '#ffffff', '#3fb8b0')[(q+k) % 3], .6), rot=(1.57, 0, 0)) for q in range(3)]
# pendant lamps over the counter
for x in (-2.9, -.45, 2.):
    between((x, .5, 2.55), (x, .5, 3.4), .01, dk); lathe((x, .5, 2.3), [(.24, 0), (.23, .06), (.14, .17), (.05, .22), (.04, .28), (0, .28)], yel); cyl((x, .5, 2.31), .2, .02, emit('#ffdf9f', 9)); spot((x, .5, 2.28), (x, .5, 0), '#ffc678', 210, 105, .7, .1)
# ---- lights
with into('ROOM'):
    sun((-.75, -.38, .52), '#ffd894', 7, 1); area((-7.6, -3.5, 1.9), (0, -2.5, .8), '#dcecff', 330, 9, 1.8); area((-1, -4.5, 3.3), (-1, -4.5, 0), '#fff0d5', 130, 9, 7, gloss=False); area((-.4, -2.6, 3.), (-.3, 1.2, 1.2), '#ffe6c4', 110, 3); area((-.5, 1.9, 3.2), (-.5, 3.4, 1.2), '#ffd9a8', 95, 7, .7)
    area((3.8, 1.8, 2.6), (0, 1.3, 1.4), '#ffb870', 60, .8)
# hide wall x=-8 from sun
for o in bpy.data.objects:
    if o.type == 'MESH' and (o.location.x < -7.4 or o.location.z > 3.3): o.visible_shadow = False
sky([(0, '#cfe8ff'), (1, '#7fb8f0')], .55)

area((-.7, -3.4, 3.5), (-.7, -3.4, 0), '#f2faff', 420, 3.8, 2.8, gloss=False); area((-.5, 1.3, 3.1), (-.5, -2., 1.2), '#fff0dc', 90, 6, 1, gloss=False)
LOOK.update(exp=.60, sat=1.20, haze=(70, '#fff2d0', .22, .7), bloom=.17, shadow=(.16, .09, .26))
L = dict(dir=[-.5, -.9], tint=[1.05, 1.02, .97], shade=[.76, .68, .84], rim=[1, .95, .8], rim_side=-1, ambient=.72)
mk = dict(lady=(-.2, 1.15, 0), you=(-.45, -.62, 0), q1=(-1.5, -.7, 0), q2=(-2.4, -.75, 0)); mt = dict(you_seat=(-2.2, -3.68, .45), sen_seat=(-1.45, -3.68, .45), t=(-2.2, -4.4, .745))
def hid(*h):
    def f():
        for k in ('T1', 'TX', 'TY', 'FG'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('counter', (-.3, -3.9, 1.50), (-.3, 1., 1.24), 32, None, None, {'fg': ['FG']}, L, mk, 'counter', hid('T1'))
cam('cu', (-.1, -1.1, 1.58), (-.22, 1.15, 1.44), 40, .9, 2.2, None, L, dict(lady=mk['lady']), 'lady single', hid('FG'))
cam('you', (-.2, 2.55, 1.66), (-.42, -2.6, 1.22), 29, None, None, {'fg': ['FG']}, dict(L, dir=[.3, -.95], rim_side=1), dict(you=(-.42, -.62, 0), k1=(-1.6, -.9, 0)), 'from behind the counter', hid('TX') if 0 else hid())
cam('low', (-.7, -6.1, .62), (-.7, -3.2, 1.72), 27, None, None, None, dict(L, dir=[0, -1], tint=[1.1, 1.07, 1.02]), dict(you=(-.7, -3.4, 0)), 'under the skylight, from below', hid('TX', 'T1'))
cam('sky', (-.7, -3.5, 1.5), (-.7, -3.35, 4.), 24, None, None, None, L, {}, 'the skylight from below', hid(), up=None)
cam('table', (-1.85, -6.75, 1.34), (-1.85, -3.6, 1.0), 30, None, None, {'fg': ['T1']}, L, mt, 'two on the far bench', hid('TX'))
cam('wide', (4.6, -10.6, 2.35), (-1.6, -1.4, 1.0), 25, None, None, None, dict(L, rim_side=1), dict(you=(-.45, -.8, 0), sk=(-.7, -3.4, 0), t1=(-2.2, -4.4, .74)), 'the whole hall', hid())
cam('fpz', (-3.05, -.52, 1.52), (-3.05, .40, .98), 34, None, None, None, L, {}, 'pizza', hid())
cam('fck', (1.3, -.42, 1.42), (1.3, .40, 1.0), 34, None, None, None, L, {}, 'cookies', hid())
cam('ftea', (2.15, -.62, 1.34), (2.15, .38, 1.05), 36, None, None, None, L, {}, 'iced tea', hid())
go('lunch')
