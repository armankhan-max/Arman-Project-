from lib_b import *
reset(); R = random.Random(61)
trim = mat('#fff3e0', .6, na=.25); wd = wood('#c98a50', '#8f5531', 'x'); dk = mat('#3a3550', .5); red = mat('#d8432f', .4, coat=.3); st = metal('#c2c6d0', .28); PC = ['#e2604a', '#f0b545', '#3fa39a', '#e98fa0', '#7aa04a', '#fff0d8']
# park spot around origin; ice cream truck scene around x=60
gz = lambda x, y: .18*math.sin(x*.18+1)*math.sin(y*.15)*min(1, max(0, (y-6)/8))+max(0, y-14)*.05
def gr(t):
    v = t.pos(); n = t.ramp(t.noise(v, .3, 5, .6), [(.3, 0.), (.7, 1.)]); f = t.noise(v, 11, 4, .7); c = t.mix(n, '#8fb548', '#5f9640'); c = t.mix(t.math('MULTIPLY', f, .45), c, '#3f7436'); return dict(col=c, rough=.95, bump=f, bstr=.8, bdist=.03)
grm = custom(gr); terrain(-45, 38, -10, 75, 83, 85, gz, grm)
with grab() as g1: grasspatch(1., 620, .1, .006, leafmat('#a4c458', '#5f9440'), 1, .6)
with grab() as g2:
    grasspatch(1., 480, .13, .006, leafmat('#a4c458', '#5f9440'), 2, .6)
    for k in range(5): a, b = R.uniform(-.45, .45), R.uniform(-.45, .45); between((a, b, 0), (a, b, .13), .003, leafmat('#a4c458', '#5f9440'), 5); sph((a, b, .14), .022, mat(('#fff6e4', '#ffd23f')[k % 2], .7), (1, 1, .5), n=2)
g1.hide(); g2.hide()
BL = [(-2.1, 3.1, 1.9, 1.5, .25, '#d8432f'), (2.3, 3.7, 1.9, 1.5, -.3, '#3f78b0'), (-4.7, 7.4, 2, 1.6, .1, '#f0a92c'), (4.6, 9.2, 2, 1.6, .4, '#d8432f'), (.4, 11.5, 2, 1.6, 0, '#3f8f6a')]
onb = lambda x, y: any(abs(x-a) < w*.62 and abs(y-b) < h*.66 for a, b, w, h, _, _ in BL)
rs = random.Random(3)
for y in np.arange(-2, 13, 1.):
    for x in np.arange(-9, 10, 1.):
        o_ = onb(x, y); place(g1 if o_ else (g1, g2)[rs.random() < .4], (x, y, gz(x, y)), rs.choice((0, 1, 2, 3))*1.5708, (1, 1, .22 if o_ else rs.uniform(.7, 1.1)*(1 if y < 7 else .6)))
def blanket(x, y, w, h, rz, c, seed):
    n = 22; V = [(w*(i/n-.5), h*(j/n-.5), .035+.022*mnoise.noise(Vector((i*.35+seed, j*.35, 0)))+.0) for j in range(n+1) for i in range(n+1)]; o = mesh(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)], fabric(c, pattern='gingham', psize=.1, pcol='#fff3e0'), (x, y, gz(x, y)+.03), True); o.rotation_euler = (0, 0, rz); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .015
for k, b in enumerate(BL): blanket(*b, k)
def basket(x, y, z, rz=0, s=1):
    wk = bricks('#c98f4a', '#a86f35', '#6a4426', 'xz', .06, .022, .003, .8, .9, .5, .5, 0, False, .3)
    with grab() as g: b = prism(rrect(.46, .3, .06), .24, wk, bevel=.015); tube([(-.22, 0, .22), (-.18, 0, .42), (0, 0, .5), (.18, 0, .42), (.22, 0, .22)], .013, mat('#a86f35', .8)); box((.0, -.02, .25), (.3, .26, .03), fabric('#d8432f', pattern='gingham', psize=.04), .01, rot=(.15, .1, .3)); cyl((.12, .02, .34), .035, .22, mat('#2f6f4a', .15, coat=1), rot=(.2, .3, 0)); cushion((-.08, 0, .3), (.24, .1, .1), mat('#d99a4e', .7, '#b5702f'), rot=(0, 0, .5), puff=.5)
    g.move((x, y, z), rz, s)
def plate(x, y, z, k): cyl((x, y, z), .11, .012, trim, z0=True); (box((x, y, z+.04), (.12, .09, .05), mat('#f0cf8a'), .01, rot=(0, 0, k)), box((x, y, z+.04), (.125, .095, .012), mat('#7aa04a'), 0, rot=(0, 0, k))) if k % 2 else prism([(-.07, -.05), (.07, -.05), (0, .09)], .05, mat('#d99a4e', bump=.4), (x, y, z+.012))
z = .09; basket(-2.55, 3.4, z, .4); basket(2.75, 4.1, z, -.5); basket(-4.9, 7.6, z+.02); basket(4.9, 9.4, z+.05)
for k, (x, y) in enumerate(((-1.8, 2.8), (-2.3, 2.75), (2.0, 3.4), (2.5, 3.3), (-4.4, 7.1))): plate(x, y, z, k)
for x, y in ((-1.55, 3.3), (1.75, 3.9)): cyl((x, y, z), .06, .2, custom(lambda t: dict(col='#f7d25a', rough=.08, trans=.4, coat=.6), 'lem'), r2=.075, z0=True); [cyl((x+.18, y+s*.1, z), .03, .1, glass(), z0=True) for s in (-1, 1)]
sph((-1.6, 2.95, z+.09), .1, mat('#4f9a45', .35, '#2f6a35', ns=14, na=.9, coat=.3), (1.35, 1, 1))
# big tree (hero) right of centre back
tree((5.4, 7.6, gz(5.4, 7.6)), 9.5, 3.9, 4, '#86b545', '#3f7a35', leaf=.24, dens=60, nb=11, bare=.42)
for a, L in ((2.6, 1.7), (3.6, 1.4), (5., 1.5), (.6, 1.3)): tube([(5.4, 7.6, .55), (5.4+L*.4*math.cos(a), 7.6+L*.4*math.sin(a), .15), (5.4+L*math.cos(a), 7.6+L*math.sin(a), -.05)], .13, wood('#6b4430', dark('#6b4430', .5), 'z', 1.2, .9, .8, 0))
# swing from the tree
for s in (-1, 1): between((3.1+s*.22, 7., .62), (3.1+s*.18, 7.1, 5.6), .012, mat('#e0c08a', .9), 6)
box((3.1, 7., .6), (.56, .22, .04), wd, .01)
# chapel
def chapel(x, y, rz):
    sid = bricks('#fff7e8', '#f2e4cc', '#cdbba2', 'xz', 6, .17, .008, .7, .5, .5, .3, 0, False, .12); sidy = bricks('#fff7e8', '#f2e4cc', '#cdbba2', 'yz', 6, .17, .008, .7, .5, .5, .3, 0, False, .12); rf = bricks('#6f6a86', '#54506e', '#3a3650', 'yx', .4, .22, .015, .8, .6, .5, .5, 0, False); wn = mat('#5fb0c8', .1, '#f0b545', ns=6, na=.9, coat=1)
    with grab() as g:
        box((0, 5, 2.2), (6.4, 10, 4.4), sidy, .02); prism([(-3.2, 0), (3.2, 0), (0, 2.7)], .1, sid, (0, .02, 4.4), (math.pi/2, 0, 0), .0)
        for s in (-1, 1): o = box((s*1.85, 4.9, 5.75), (4.6, 10.8, .14), rf, .02, rot=(0, s*.70, 0))
        box((0, -.05, 3.2), (2.2, 2.2, 6.4), sid, .02); box((0, -.05, 6.45), (2.5, 2.5, .18), trim, .03); box((0, -.05, 7.4), (1.7, 1.7, 1.8), sid, .02); [box((0, -.05+s*.86, 7.4), (.8, .05, 1.2), dk, .0) for s in (-1, 1)]; box((0, -.05, 8.35), (2., 2., .14), trim, .02); cyl((0, -.05, 10.1), 1.25, 3.4, rf, r2=.03, n=4, rot=(0, 0, .785), bevel=0); sph((0, -.05, 7.35), .3, metal('#d8a850')); between((0, -.05, 11.7), (0, -.05, 12.5), .035, metal('#d8a850')); between((-.24, -.05, 12.2), (.24, -.05, 12.2), .035, metal('#d8a850'))
        box((0, -1.2, 1.2), (1.4, .08, 2.4), red, .02); box((0, -1.24, 1.2), (.03, .04, 2.3), dk, 0); cyl((0, -1.2, 2.4), .7, .08, red, rot=(1.57, 0, 0)); cyl((0, -1.17, 4.4), .5, .06, trim, rot=(1.57, 0, 0)); cyl((0, -1.2, 4.4), .4, .06, wn, rot=(1.57, 0, 0)); [box((0, -1.5-k*.3, .36-k*.12), (2.2, .5, .12), mat('#cfc4b8'), .01) for k in range(3)]
        for s in (-1, 1):
            box((s*2.2, -.02, 2.), (.7, .08, 1.7), trim, .01); box((s*2.2, -.05, 2.), (.5, .06, 1.5), wn, 0); cyl((s*2.2, -.04, 2.78), .25, .06, wn, rot=(1.57, 0, 0))
            for k in range(4): box((s*3.22, 1.5+k*2.3, 2.2), (.08, .8, 2.), trim, .01); box((s*3.25, 1.5+k*2.3, 2.2), (.06, .6, 1.8), wn, 0)
    g.move((x, y, gz(x, y)-.1), rz)
chapel(-6.2, 25, -.28)
V = []  # path to chapel
pth = [(-3.6-.02*(y-23.)**1-.9*math.sin((y-10)*.17), y) for y in np.linspace(8.5, 23.3, 26)]; V = [(x+s*.65, y, gz(x, y)+.035) for x, y in pth for s in (-1, 1)]; mesh(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(25)], mat('#e2c79a', .95, '#c9a676', bump=.6, world=True), smooth=True)
# trestle table with pies, benches, bunting
def ttable(x, y, rz):
    with grab() as g:
        box((0, 0, .74), (2.6, .8, .04), fabric('#fff3e0', '#ecd9bc'), .01); mesh([(-1.31, -.41, .75), (1.31, -.41, .75), (1.33, -.45, .38), (-1.33, -.45, .38)], [(0, 1, 2, 3)], fabric('#d8432f', pattern='gingham', psize=.12, plane='xz')); [beamb((s*1, -.3, 0), (s*1, .3, .72), .05, .05, wd) for s in (-1, 1)]; [beamb((s*1, .3, 0), (s*1, -.3, .72), .05, .05, wd) for s in (-1, 1)]
        for k in range(4): cyl((-1.+k*.62, .0, .76), .15, .05, mat('#d99a4e', .7, '#a8642a', ns=9, bump=.6, bs=30), r2=.18, z0=True, bevel=.015); sph((-1.+k*.62, 0, .81), .13, mat(('#a8322f', '#d99a4e')[k % 2], .4, coat=.3), (1, 1, .25))
        cyl((1.1, .1, .76), .1, .26, custom(lambda t: dict(col='#f7d25a', rough=.08, trans=.4, coat=.6), 'lem'), r2=.12, z0=True); [cyl((.85+k*.09, -.25, .76), .035, .1, mat(PC[k]), z0=True) for k in range(4)]
    g.move((x, y, gz(x, y)), rz)
ttable(-1.2, 8.9, .12); ttable(-7.6, 11., .5)
for x, y in ((-9.6, 6.), (-3.2, 10.6), (1.6, 13), (-8.5, 15)): cyl((x, y, gz(x, y)), .045, 3., trim, z0=True)
def bunt(a, b, sag, n):
    a, b = Vector(a), Vector(b); f = lambda t: a.lerp(b, t)-Vector((0, 0, sag*4*t*(1-t))); tube([f(i/12) for i in range(13)], .009, trim, res=1); d = (b-a).normalized()
    for i in range(n): p = f((i+.5)/n); mesh([p-d*.11, p+d*.11, p-Vector((R.uniform(-.03, .03), .03, .28))], [(0, 1, 2)], mat(PC[i % 6], .8))
bunt((-9.6, 6., 2.95), (-3.2, 10.6, 3.05), .4, 26); bunt((-3.2, 10.6, 3.05), (1.6, 13, 3.), .35, 17); bunt((1.6, 13, 3.), (5.2, 7.7, 4.2), .6, 20); bunt((-8.5, 15, 3), (-3.2, 10.6, 3.05), .4, 20)
# background trees, fence, hills, 70s car far
with grab() as t1: tree((0, 0, 0), 6.5, 2.2, 1, '#86b545', '#3f7a35')
with grab() as t2: tree((0, 0, 0), 8, 2.6, 2, '#a3bf4a', '#5a8a3a')
t1.hide(); t2.hide()
for k in range(26): x = -42+k*3.2+R.uniform(-1, 1); y = 40+R.uniform(-4, 9); (place((t1, t2)[k % 2], (x, y, gz(x, y)), R.random()*6, R.uniform(.8, 1.3)))
for x, y in ((-17, 22), (-14, 12), (12, 20), (15, 13), (9, 27), (19, 24), (2.5, 31)): place((t1, t2)[int(x) % 2], (x, y, gz(x, y)), x, R.uniform(.8, 1.1))
for x in np.arange(-30, 34, .3): box((x, 20.5 if x > 0 else 33, gz(x, 20.5 if x > 0 else 33)+.45), (.13, .03, .9), trim, .01) if x > .5 else None
box((17, 20.55, gz(17, 20.5)+.65), (33, .04, .09), trim); box((17, 20.55, gz(17, 20.5)+.25), (33, .04, .09), trim)
hm = mat('#8fae7a', .95, '#6f9478', ns=.04, world=True); terrain(-160, 160, 75, 190, 60, 8, lambda x, y: 3+(y-75)*.22*(1+.5*math.sin(x*.03+1)+.3*math.sin(x*.07)), hm)
# =================== ICE CREAM TRUCK at x=60
X = 60
def asp(t):
    v = t.pos(); n = t.noise(v, .6, 5); g = t.noise(v, 70, 2); return dict(col=t.mix(t.math('MULTIPLY', g, .5), t.mix(n, '#7a7684', '#5f5f74'), '#46465c'), rough=.85, bump=g, bstr=.5, bdist=.008)
box((X, .9, -.16), (60, 5.2, .1), custom(asp), 0); pav = bricks('#e0cfb4', '#cdb99c', '#9c8a7c', 'xy', .9, .9, .012, .75, .5, .5, .3); box((X, -3.4, -.06), (60, 3.4, .12), pav, 0); box((X, -1.66, -.07), (60, .18, .18), mat('#cfc4bc', .7, bump=.4), .02); box((X, 3.6, -.07), (60, .18, .18), mat('#cfc4bc', .7, bump=.4), .02)
box((X, 13.6, -.06), (60, 20, .12), grm, 0)
for x in np.arange(-9, 10, 1.): [place((g1, g2)[int(x) % 2], (X+x, 4.3+k, 0), x) for k in range(3)]
cr = mat('#fff0d6', .25, na=.12, coat=1, bump=0); pk = mat('#f08fa8', .25, na=.15, coat=1, bump=0); mn = mat('#6fc4b4', .25, na=.15, coat=1, bump=0); gl = mat('#4a7a90', .06, coat=1, na=.4)
with grab() as T:   # faces -y, length along x, front at +x
    b = prism(rrect(3.7, 2.05, .28, 7), 1.75, cr, (-.35, .88, 1.42), (math.pi/2, 0, 0), .05); b2 = prism(rrect(3.74, .75, .2, 6), 1.8, pk, (-.35, .905, .72), (math.pi/2, 0, 0), .05); box((-.35, 0, 1.1), (3.78, 1.83, .06), mn, .01)
    prism([(1.4, .4), (2.55, .4), (2.6, .95), (2.4, 1.18), (1.95, 1.32), (1.62, 2.15), (1.4, 2.2)], 1.66, pk, (0, .83, 0), (math.pi/2, 0, 0), .09); prism([(1.45, 1.35), (1.85, 1.35), (1.6, 2.02), (1.45, 2.02)], .02, gl, (0, -.835, 0), (math.pi/2, 0, 0), .005); mesh([(1.95, -.7, 1.36), (1.95, .7, 1.36), (1.66, .66, 2.08), (1.66, -.66, 2.08)], [(0, 1, 2, 3)], gl)
    for q in (-1.45, 1.75):
        for s in (-1, 1): cyl((q, s*.8, .28), .36, .22, mat('#2a2a3e', .8), rot=(1.57, 0, 0), bevel=.05); cyl((q, s*.915, .28), .21, .03, trim, rot=(1.57, 0, 0)); cyl((q, s*.93, .28), .1, .03, st, rot=(1.57, 0, 0))
    box((2.62, 0, .45), (.12, 1.7, .14), st, .04); [cyl((2.58, s*.55, .82), .13, .08, st, rot=(0, 1.57, 0)) for s in (-1, 1)]; [cyl((2.62, s*.55, .82), .1, .05, emit('#fff3d0', 1.2), rot=(0, 1.57, 0)) for s in (-1, 1)]
    # serving window
    box((-.55, -.9, 1.72), (1.75, .06, .95), trim, .02); box((-.55, -.915, 1.72), (1.58, .06, .8), mat('#6a4a5a', .8), 0); box((-.55, -.93, 1.98), (1.5, .03, .22), emit('#ffd79a', 1.6), 0)
    for k in range(6): cyl((-1.15+k*.24, -.94, 1.42), .07, .16, mat(('#f3a0b8', '#fff0d8', '#8a5636', '#9fd8b8', '#f0c04a', '#e2604a')[k], .4), z0=True); cyl((-1.15+k*.24, -.945, 1.58), .075, .02, st, z0=True)
    box((-.55, -1.08, 1.27), (1.85, .34, .05), st, .012)
    for k in range(3): xx = -.2+k*.2; lathe((xx, -1.1, 1.295), [(0, 0), (.02, 0), (.045, .12), (0, .12)], mat('#d99a4e', .8)); sph((xx, -1.1, 1.45), .048, mat(('#f3a0b8', '#fff0d8', '#8a5636')[k], .5), bump=.12)
    n = 10; w = 1.95/n
    for k in range(n): m = fabric('#e2604a' if k % 2 else '#fff3e0', plane='xz'); a = -1.525+k*w; mesh([(a, -.9, 2.36), (a+w, -.9, 2.36), (a+w, -1.62, 2.08), (a, -1.62, 2.08)], [(0, 1, 2, 3)], m); mesh([(a, -1.62, 2.08), (a+w, -1.62, 2.08), (a+w, -1.62, 1.98), (a+w/2, -1.625, 1.92), (a, -1.62, 1.98)], [(0, 1, 2, 3, 4)], m)
    # painted pictures : popsicles, cones, dots
    def pop(x, z, c, s=1): prism(rrect(.16*s, .3*s, .075*s), .02, mat(c, .4), (x, -.9, z), (math.pi/2, 0, 0), .004); box((x, -.91, z-.2*s), (.035*s, .015, .12*s), mat('#e2c08a'), .004)
    pop(-1.85, 1.86, '#e2604a'); pop(-1.62, 1.5, '#3fa39a'); pop(.62, 1.85, '#f0b545'); pop(.98, 1.55, '#e2604a')
    prism([(-.08, 0), (.08, 0), (0, -.24)], .02, mat('#d99a4e', bump=.5), (.95, -.9, 1.95), (math.pi/2, 0, 0), .003); sph((.95, -.9, 2.0), .1, mat('#f3a0b8'), (1, .2, 1)); prism([(-.08, 0), (.08, 0), (0, -.24)], .02, mat('#d99a4e', bump=.5), (-1.93, -.9, 1.45), (math.pi/2, 0, 0), .003); sph((-1.93, -.9, 1.5), .1, mat('#fff0d8', .5, '#e2c8a0'), (1, .2, 1))
    [sph((-2.05+k*.17, -.9, .72+(k % 2)*.12), .035, mat(PC[k % 6]), (1, .25, 1)) for k in range(21)]
    # giant cone on roof
    lathe((-.7, 0, 2.42), [(0, 0), (.06, 0), (.36, .72), (.4, .74), (.4, .82), (0, .82)], bricks('#e0a55a', '#c98a40', '#8a5426', 'xz', .13, .13, .012, .7, .8, .5, .3, 0, False)); zz = 3.24
    for r_, h in ((.42, .2), (.33, .2), (.23, .17), (.12, .15)): lathe((-.7, 0, zz-.03), [(r_*.9, 0), (r_, h*.4), (r_*.85, h*.85), (r_*.5, h)], mat('#ffd9e2', .35, '#f3a0b8', na=.3, coat=.5)); zz += h*.88
    sph((-.7, 0, zz+.05), .1, mat('#d8322a', .15, coat=1)); [between((-.7+.3*math.cos(a), .3*math.sin(a), 3.3+.12*k), (-.7+.34*math.cos(a)+.06, .34*math.sin(a), 3.36+.12*k), .014, mat(PC[k % 6]), 6) for k, a in enumerate(np.linspace(3.4, 6, 5))]
    cyl((1.0, 0, 2.55), .07, .2, st); lathe((1.0, -.05, 2.72), [(.05, 0), (.2, .3)], mn, rot=(1.57, 0, 0)); lathe((1.0, -.05, 2.72), [(.05, 0), (.2, .3)], mn, rot=(1.57, 0, .9))
T.move((X, .15, -.11))
# background: picket fence, houses, trees
for x in np.arange(-15, 16, .24): box((X+x, 6.3, .5), (.13, .03, 1.), trim, .01)
[box((X, 6.33, z), (30, .04, .09), trim) for z in (.3, .72)]
def hs(x, y, c, rc):
    with grab() as g:
        box((0, 0, 1.7), (7, 6, 3.4), bricks(c, dark(c, .85), dark(c, .5), 'xz', 6, .2, .01, .8, .5, .5, .3, 0, False, .15), .02); o = prism([(-3.5, 0), (3.5, 0), (0, 2.3)], 7.8, bricks(rc, dark(rc, .7), dark(rc, .4), 'xz', .5, .22, .02, .8, .5, world=False), (-3.9, 0, 3.35), bevel=.02); o.rotation_euler = Euler((math.pi/2, 0, math.pi/2)); box((2, .6, 5.4), (.6, .6, 1.6), bricks(), .02)
        for q in (-2.2, 2.2): box((q, -3.02, 1.8), (1.4, .08, 1.4), trim, .01); box((q, -3.06, 1.8), (1.2, .06, 1.2), gl, 0); box((q, -3.1, 1.8), (.05, .03, 1.2), trim, 0); box((q, -3.2, 1.02), (1.5, .24, .18), wd, .01); [sph((q-.55+k*.16, -3.22, 1.18), .08, mat(PC[k % 5], .8), bump=.4, n=2) for k in range(8)]
        box((0, -3.03, 1.1), (1, .08, 2.2), red, .015); box((0, -3.5, .1), (1.8, 1., .2), trim, .02); [cyl((s*.8, -3.8, .2), .06, 2.3, trim, z0=True) for s in (-1, 1)]; box((0, -3.45, 2.55), (2.1, 1.2, .12), trim, .02)
    g.move((X+x, y, 0))
hs(-8.2, 13, '#f0d9a0', '#7a5a5e'); hs(1.6, 14, '#a8cfc8', '#6a4a54'); hs(11, 13, '#f0b8a0', '#5f5a7a')
for x, y in ((-4, 9.5), (6.6, 9.2), (-13, 9), (15.5, 9), (-3.5, 21), (5.6, 22), (13, 22), (-13, 22)): place((t1, t2)[int(x*2) % 2], (X+x, y, 0), x, .85)
for x in (-6.4, -1, 3.4, 9): bush((X+x, 7.1, 0), .6, int(x)+9, '#7aae45', '#3f7a3a')
cyl((X-4.4, -2.3, 0), .05, 2.6, dk, z0=True) if False else None
cyl((X+3.6, -2.2, 0), .22, .7, mn, r2=.26, z0=True); cyl((X+3.6, -2.2, .7), .28, .07, st, z0=True)
# ---- light: warm 1971
DS = Vector((-.55, -.42, .68)).normalized(); sun(DS, '#ffe2ac', 5., 1.); area((-3, -7, 5), (0, 3, 1), '#ffe9cc', 380, 5); area((X-3, -8, 5), (X, 0, 1), '#ffe9cc', 380, 5)
for cx in (0, X): [cloud((cx+120*math.cos(a), 120*math.sin(a), 24+(i*9 % 22)), 15+(i*5 % 9), i, '#fff8ea', ecol='#ffeed8') for i, a in enumerate((.75, 1.05, 1.4, 1.75, 2.1, 2.45))]
sky([(0, '#fff0cf'), (.12, '#c4e6e6'), (.4, '#7cbfe0'), (1, '#4a92cc')], .85, 1., DS)
LOOK.update(exp=.84, sat=1.12, wb=(1.05, 1., .9), haze=(120, '#ffeccb', .5, .9), shadow=(.16, .07, .16), bloom=.2)
L = dict(dir=[-.65, -.75], tint=[1.07, 1.01, .88], shade=[.72, .62, .72], rim=[1, .92, .68], rim_side=-1, ambient=.7)
cam('mid', (.15, -1.3, 1.42), (-.1, 6, 1.42), 30, 3.5, 3.6, None, L, dict(pop=(-.45, 2.0, 0), grandma=(.5, 2.05, 0), fella=(1.75, 2.7, 0), crowd1=(-3.4, 5.6, 0), crowd2=(.9, 7.3, 0), crowd3=(-6, 9.6, 0), sit1_seat=(-2.1, 3.3, .12), sit2_seat=(2.2, 3.8, .12)), '1971 church picnic, warm faded; couple at centre')
cam('ice', (X+.6, -6.5, 1.3), (X+.02, .5, 1.62), 30, 4, 5., None, L, dict(kid=(X+.25, -2.55, 0), pop=(X+1.1, -2.45, 0), kid_l=(X-1.4, -2.7, 0)), 'ice-cream truck by the kerb; serving window left of centre')
go('park')
