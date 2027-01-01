from lib_b import *
reset(); R = random.Random(11)
st = metal('#8f96a8', .35); dk = mat('#3a3550', .5); white = mat('#fff3df', .5); cream = mat('#f0d9a8', .8, '#dcbc84', ns=.7, bump=.25, bs=16, world=True); grn = mat('#3f8f7d', .6, '#2f6f68', ns=1, world=True)
wd = wood('#d9a262', '#a8693a', 'x', .9, .35, .2, .4); wz = wood('#b9783f', '#7d4722', 'z'); wx = wood('#b9783f', '#7d4722', 'x')
PC = ['#e2604a', '#f0b545', '#3fa39a', '#5b7fc4', '#8a68b8', '#e98fa0', '#7aa04a']
# room x -5..5, y -1..10.4 ; students face -y
box((0, 4.7, -.05), (10.4, 12, .1), wood('#c98a50', '#8f5531', 'y', planks=(1.8, .16), rough=.35, coat=.35, world=True), 0)
def wall(axis, p, a, b, z0, z1, m, t=.2):
    if axis == 'y': box(((a+b)/2, p, (z0+z1)/2), (b-a, t, z1-z0), m, 0)
    else: box((p, (a+b)/2, (z0+z1)/2), (t, b-a, z1-z0), m, 0)
wall('y', 10.6, -5.2, 5.2, 0, 3.4, cream); wall('y', 10.47, -5.2, 5.2, 0, 1.05, grn, .1); wall('y', 10.44, -5.2, 5.2, 1.03, 1.12, wx, .1)
wall('x', 5.2, -1.4, 10.6, 0, 3.4, cream); wall('x', 5.08, -1.4, 10.6, 0, 1.05, grn, .1); wall('x', 5.05, -1.4, 10.6, 1.03, 1.12, wood(axis='y'), .1)
wall('y', -1.4, -5.2, 5.2, 0, 3.4, cream); wall('y', -1.27, -5.2, 5.2, 0, .8, grn, .1)
box((0, 4.7, 3.45), (10.6, 12.4, .1), mat('#efe4cc', .9), 0)
for y in np.arange(-.8, 10.6, 1.2): box((0, y, 3.39), (10.4, .04, .04), mat('#cfc2a4'), 0)
for x in np.arange(-4.8, 5, 1.2): box((x, 4.7, 3.39), (.04, 12, .04), mat('#cfc2a4'), 0)
for y in (1.6, 4.6, 7.6):
    for x in (-2.4, 1.2): box((x, y, 3.34), (1.3, .5, .07), st, .02); box((x, y, 3.3), (1.2, .4, .02), emit('#fff2d8', 4.5), .005)
# window wall x=-5.2 with 3 big windows
WY = (1.2, 4.6, 8.); ww = 2.7; z0, z1 = 1.0, 2.95
edges = [-1.4]+[v for y in WY for v in (y-ww/2, y+ww/2)]+[10.6]
for a, b in zip(edges[::2], edges[1::2]): wall('x', -5.2, a, b, 0, 3.4, cream)
wall('x', -5.2, -1.4, 10.6, 0, z0, cream); wall('x', -5.2, -1.4, 10.6, z1, 3.4, cream); wall('x', -5.08, -1.4, 10.6, 0, .92, grn, .08)
for y in WY:
    for a, b in ((y-ww/2, y-ww/2+.07), (y+ww/2-.07, y+ww/2), (y-.45, y-.39), (y+.39, y+.45)): box((-5.16, (a+b)/2, (z0+z1)/2), (.12, b-a, z1-z0), white, .008)
    for z in (z0+.03, z0+1.25, z1-.03): box((-5.16, y, z), (.12, ww, .06), white, .008)
    box((-4.98, y, z0-.03), (.4, ww+.1, .05), white, .012)
    cu = fabric('#f0a94a', '#c87a2f'); 
    for s in (-1, 1):
        V = []; n = 26; yy = np.linspace(0, .42, n)
        for j, z in enumerate((3.12, 2., .95)): V += [(-4.98+.05*math.sin(i*1.4), y+s*(ww/2+.12)-s*yy[i]*(1+.1*j*0), z) for i in range(n)]
        mesh(V, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(2) for i in range(n-1)], cu, smooth=True)
    between((-4.98, y-1.75, 3.13), (-4.98, y+1.75, 3.13), .018, wz)
    for k in range(3):
        if R.random() < .75: yy = y-.9+k*.85+R.uniform(-.1, .1); cyl((-4.95, yy, z0), .085, .15, mat(PC[(k*2) % 7], .6), r2=.11, z0=True, bevel=.01); bush((-4.95, yy, z0+.13), .15, k+int(y*3), leaf=.09, dens=700)
box((-4.75, 4.6, .42), (.4, 9.6, .06), wood('#d9a262', '#a8693a', 'y'), .015)
for i in range(3): box((-4.75, 4.6+(i-1)*3.2, .2), (.36, 3.1, .4), wood('#c48a50', '#8f5531', 'y'), .01)
def books(x, y, z, L, ax, seed, dep=.17):
    r = random.Random(seed); u = 0
    while u < L-.04:
        t = r.uniform(.02, .05); h = r.uniform(.17, .27); lean = r.uniform(-.03, .03) if r.random() < .85 else .25; c = mat(r.choice(PC+['#efe0c0', '#6a4a3a']), .6, ns=4)
        p = (x+u+t/2, y, z+h/2) if ax == 'x' else (x, y+u+t/2, z+h/2); s = (t, dep, h) if ax == 'x' else (dep, t, h); box(p, s, c, .004, rot=(0, lean, 0) if ax == 'x' else (lean, 0, 0))
        if r.random() < .5: box((p[0], p[1]-(dep/2+.001 if ax == 'x' else 0), p[2]+h*.22), (t*1.01 if ax == 'x' else dep*1.01, .003 if ax == 'x' else t*1.01, .015), white, 0)
        u += t+.003+(.05 if lean > .1 else 0)
books(-4.78, .3, .45, 1.6, 'y', 1); books(-4.78, 5.2, .45, 1.2, 'y', 2); books(-4.78, 7.6, .45, 2., 'y', 3)
gl = sph((-4.75, 3.6, .72), .19, mat('#4a8fc4', .3, '#5fa35a', ns=3, na=1, coat=.5, bump=0)); cyl((-4.75, 3.6, .45), .12, .04, wz, z0=True); tube([(-4.75, 3.6+.23*math.cos(a), .72+.23*math.sin(a)) for a in np.linspace(-1.4, 1.9, 9)], .012, metal('#d8a850'))
# back wall : bookcase, cork board with drawings, cabinets, door
def case(x, w, h, seed):
    box((x, 10.36, h/2), (w, .06, h), wood('#8f5a34', '#5f3822'), 0); [box((x+s*(w/2-.02), 10.2, h/2), (.05, .34, h), wz, .01) for s in (-1, 1)]; n = int(h/.36)
    for k in range(n+1): box((x, 10.2, .05+k*(h-.08)/n), (w, .34, .04), wx, .008)
    for k in range(n): books(x-w/2+.07, 10.17, .07+k*(h-.08)/n, w*(.92 if k % 2 else .7), 'x', seed+k, .2)
case(-3.7, 1.7, 1.9, 10); case(-1.9, 1.7, 1.55, 20)
for k in range(3): cyl((-4.3+k*.55, 10.2, 1.93), .1, .22, mat(PC[k+1], .4, coat=.4), r2=.07, z0=True, bevel=.02)
bush((-1.6, 10.2, 1.62), .2, 4, leaf=.09, dens=500); box((-2.4, 10.2, 1.68), (.35, .25, .2), mat(PC[0]), .02)
cork = mat('#c99560', .95, '#a87444', ns=30, na=.9, bump=.6, bs=90); box((1.35, 10.4, 1.95), (3.3, .05, 1.35), wx, .02); box((1.35, 10.37, 1.95), (3.16, .04, 1.21), cork, 0)
def drawing(x, y, z, w, h, k, ax='y'):
    """child-like picture without letters"""
    r = random.Random(k); rot = r.uniform(-.06, .06); g0 = set(bpy.data.objects); bgc = r.choice(['#fff3df', '#cfe8f2', '#f7e2a4', '#f2cfc4', '#d8ecc8'])
    box((0, 0, 0), (w, .006, h), mat(bgc, .8), 0); t = k % 5
    if t == 0: sph((w*.22, -.004, h*.22), w*.13, mat('#f0b545'), (1, .02, 1)); prism([(-w*.45, -h*.45), (w*.45, -h*.45), (w*.45, -h*.1), (.0, h*.02), (-w*.45, -h*.15)], .003, mat('#7aa04a'), (0, -.004, 0), (1.57, 0, 0), 0); box((-w*.15, -.008, -h*.05), (w*.25, .004, h*.2), mat('#e2604a'), 0)
    if t == 1: [box((-w*.33+w*.165*i, -.005, -h*.4+h*q/2), (w*.11, .004, h*q), mat(PC[i]), 0) for i, q in enumerate((.3, .55, .45, .75, .62))]
    if t == 2: [tube([(w*.4*math.cos(a)*q, -.005, -h*.2+h*.55*math.sin(a)*q) for a in np.linspace(.1, 3.04, 8)], w*.03, mat(PC[i]), res=1) for i, q in enumerate((1, .84, .68, .52))]
    if t == 3: [sph((r.uniform(-w*.35, w*.35), -.004, r.uniform(-h*.35, h*.35)), w*r.uniform(.05, .13), mat(r.choice(PC)), (1, .03, 1)) for i in range(9)]
    if t == 4: cyl((0, -.004, 0), w*.36, .004, mat('#5b7fc4'), rot=(1.57, 0, 0), bevel=0); [sph((w*.36*a, -.007, h*.3*b), w*.12, mat('#7aa04a'), (1.3, .03, .8), bump=.4, seed=i) for i, (a, b) in enumerate(((-.4, .3), (.3, -.1), (-.1, -.55), (.35, .55)))]
    sph((0, -.012, h*.45), .012, mat(PC[k % 7], .3), n=2)
    new = [o for o in bpy.data.objects if o not in g0]; bpy.context.view_layer.update(); M = Matrix.Translation((x, y, z)) @ (Matrix.Rotation(-math.pi/2, 4, 'Z') if ax == 'x' else Matrix()) @ Matrix.Rotation(rot, 4, 'Y')
    for o in new: o.matrix_world = M @ o.matrix_world
for k in range(12): drawing(-.02+(k % 6)*.55, 10.34, 2.24-(k//6)*.56, .42, .44, k)
def picture(x, z, w, h, k): box((x, 10.42, z), (w+.08, .04, h+.08), dk, .01); drawing(x, 10.39, z, w, h, k)
picture(-3.7, 2.55, .9, .65, 5); picture(-2.2, 2.45, .8, .85, 9)
# door right side of back wall
box((4.05, 10.44, 1.08), (1.1, .1, 2.16), white, .02); box((4.05, 10.4, 1.05), (.92, .08, 2.06), mat('#c9604a', .5, '#a0452f'), .02); box((4.05, 10.35, 1.6), (.4, .04, .6), white, .01); box((4.05, 10.33, 1.6), (.32, .04, .52), emit('#fbe3b0', 1.1), 0); sph((3.7, 10.31, 1.0), .04, metal('#e0b050')); box((4.05, 10.35, .16), (.8, .02, .22), metal('#d8a850'), .005)
cyl((3.0, 10.44, 2.95), .2, .06, dk, rot=(1.57, 0, 0), bevel=.02); cyl((3.0, 10.41, 2.95), .175, .05, white, rot=(1.57, 0, 0), bevel=0); between((3., 10.37, 2.95), (3.0, 10.37, 3.07), .008, dk); between((3., 10.37, 2.95), (2.92, 10.37, 2.9), .009, dk)
box((1.35, 10.15, .45), (3., .5, .9), wood('#c48a50', '#8f5531'), .02); box((1.35, 10.12, .92), (3.1, .58, .05), white, .015); [box((.1+k*.62, 9.89, .45), (.58, .03, .76), wood('#d9a262', '#a8693a'), .015) for k in range(5)]; [sph((.32+k*.62, 9.86, .55), .018, st) for k in range(5)]
books(.0, 10.1, .945, .6, 'x', 31); cyl((1.1, 10.1, .945), .12, .3, glass(), z0=True); cyl((1.1, 10.1, .945), .11, .12, mat('#6fb8d8', .1), z0=True); [box((1.7+k*.02, 10.1, .97+k*.045), (.34, .25, .04), mat(PC[k]), .005) for k in range(4)]; bush((2.5, 10.15, 1.05), .2, 9, leaf=.1, dens=500); cyl((2.5, 10.15, .945), .1, .16, mat(PC[0]), r2=.13, z0=True)
# right wall : shelves, coat hooks with bags, posters
box((5., 6.5, 1.75), (.05, 3., .12), wood(axis='y'), .01)
for k in range(8):
    y = 5.2+k*.37; tube([(4.97, y, 1.75), (4.9, y, 1.72), (4.88, y, 1.78)], .012, st)
    if k in (0, 1, 3, 4, 6): cushion((4.85, y, 1.38), (.2, .3, .42), fabric(PC[(k*3) % 7]), puff=.35, seed=k); cushion((4.74, y, 1.28), (.1, .22, .2), fabric(dark(PC[(k*3) % 7], .7), dark(PC[(k*3) % 7], .5)), puff=.3); tube([(4.88, y-.05, 1.56), (4.89, y, 1.74), (4.88, y+.05, 1.56)], .012, dk)
    else: cushion((4.88, y, 1.3), (.16, .3, .8), fabric(PC[(k*2) % 7]), puff=.25, seed=k)
for k, y in enumerate((5.4, 6.5, 7.6, 8.7, 3.6, 2.5)): drawing(5.08, y, 2.45, .75, .85, k+3, 'x')
box((4.8, 2.6, .5), (.6, 2.2, 1.), wood('#c48a50', '#8f5531', 'y'), .02); [cyl((4.75, 1.8+k*.4, 1.), .07+.01*(k % 2), .16, mat(PC[k]), z0=True, bevel=.02) for k in range(5)]
# hanging paper planets
for k, (x, y, z, r) in enumerate(((-2.2, 8.4, 2.6, .19), (-.9, 8.9, 2.75, .12), (.3, 8.3, 2.55, .24), (1.6, 8.8, 2.78, .13), (2.8, 8.2, 2.6, .17), (-3.4, 7.8, 2.8, .11))):
    sph((x, y, z), r, mat(PC[k], .8, PC[(k+1) % 7], ns=5, na=.5, bump=.3, bs=40)); between((x, y, z), (x, y, 3.4), .004, white)
    if k == 2: lathe((x, y, z), [(r*1.25, 0), (r*1.7, .006), (r*1.7, -.006), (r*1.25, 0)], mat('#f0b545'), rot=(.35, .2, 0))
# ---- blackboard wall y=-1.3 (for board cam)
box((-.3, -1.24, 1.85), (5.4, .08, 1.6), wx, .02); box((-.3, -1.2, 1.85), (5.2, .05, 1.4), mat('#2c6a55', .75, '#4a8a74', ns=1.1, na=.8, bump=.05), 0); box((-.3, -1.12, 1.03), (5.2, .14, .04), wx, .01)
[cyl((-1.8+k*.23, -1.1, 1.06), .009, .07, mat(('#fff3df', '#f0b545', '#e98fa0')[k % 3], .9), rot=(0, 1.57, k), bevel=0, n=8) for k in range(8)]; box((.9, -1.1, 1.08), (.16, .06, .05), mat('#5b7fc4'), .01)
ch = mat('#f2efe0', .95); 
def chalk(p, c=ch): tube(p, .008, c, res=1)
def flip(o, L=[]): pass
chalk([(-1.9+.0, -1.17, 1.55), (-1.75, -1.17, 2.0), (-1.4, -1.17, 2.2), (-1.0, -1.17, 2.1), (-.8, -1.17, 1.6)]); chalk([(-2., -1.17, 1.5), (-.5, -1.17, 1.5)]); chalk([(.5+.28*math.cos(a), -1.17, 1.9+.28*math.sin(a)) for a in np.linspace(0, 6.28, 14)]); chalk([(1.2, -1.17, 1.4), (1.9, -1.17, 2.3), (2.1, -1.17, 1.5)], mat('#f0b545', .9)); [chalk([(-2.6+.0, -1.17, 2.35-.09*k), (-2.2-.05*(k % 2), -1.17, 2.35-.09*k)]) for k in range(4)]
with into('TD'):
    box((-.4, .25, .74), (1.7, .75, .06), wood('#b9783f', '#7d4722'), .02); box((-.4, .55, .38), (1.55, .04, .68), wood('#a8683a', '#6f3f26'), .01); [box((-.4+s*.75, .25, .36), (.06, .65, .72), wz, .01) for s in (-1, 1)]
    [box((-.95+R.uniform(-.01, .01), .25, .79+k*.04), (.24, .32, .038), mat(PC[k]), .005, rot=(0, 0, R.uniform(-.1, .1))) for k in range(4)]; sph((-.95, .25, .985), .045, mat('#d8432f', .3, coat=.6)); cyl((-.95, .25, 1.03), .004, .03, wz, bevel=0, n=8); cyl((.2, .3, .77), .045, .11, mat(PC[2]), z0=True); [between((.2, .3, .8), (.2+R.uniform(-.04, .04), .3+R.uniform(-.03, .03), .98), .005, mat(PC[k])) for k in range(5)]; [box((-.4+k*.01, .3, .775+k*.004), (.21, .29, .003), white, 0, rot=(0, 0, .1*k)) for k in range(4)]
# ---- desks. row 1 nearest teacher
def desk(x, y, k):
    r = random.Random(k)
    box((x, y, .7), (.72, .46, .035), wd, .015, seg=3); box((x, y, .62), (.64, .4, .1), mat('#5b7fa0', .45, coat=.2), .015)
    for sx in (-1, 1): tube([(x+sx*.3, y-.18, .6), (x+sx*.33, y-.2, .02)], .015, st, smooth=False); tube([(x+sx*.3, y+.18, .6), (x+sx*.33, y+.2, .02)], .015, st, smooth=False)
    between((x-.32, y-.19, .12), (x+.32, y-.19, .12), .01, st)
    q = r.random(); zt = .72
    box((x+r.uniform(-.08, .04), y+.02, zt+.004), (.22, .3, .006), white, 0, rot=(0, 0, r.uniform(-.15, .15)))
    c = mat(r.choice(PC), .5); box((x+.22, y+r.uniform(-.05, .05), zt+.014), (.15, .21, .028), c, .004, rot=(0, 0, r.uniform(-.3, .3)))
    between((x-.05, y-.1, zt+.012), (x+.09, y-.04, zt+.012), .005, mat(r.choice(PC)))
    if q < .4: cushion((x-.26, y-.1, zt+.02), (.08, .17, .045), fabric(r.choice(PC)), rot=(0, 0, .3), puff=.3)
def chair(x, y, k):
    c = mat(PC[(k*3+1) % 5], .4, coat=.4); yy = y+.52
    box((x, yy, .43), (.4, .38, .03), c, .014, seg=3); o = box((x, yy+.2, .72), (.38, .025, .26), c, .012, rot=(-.1, 0, 0), seg=3)
    for s in (-1, 1): tube([(x+s*.17, yy+.215, .8), (x+s*.17, yy+.17, .43), (x+s*.18, yy+.2, .01)], .012, st, smooth=False); tube([(x+s*.17, yy-.15, .42), (x+s*.19, yy-.2, .01)], .012, st, smooth=False)
ROWS = [(3.7, (-2.1, -.7, .7, 2.1)), (5.35, (-2.8, -1.4, 0, 1.4, 2.8)), (7.0, (-2.9, -1.45, 0, 1.45, 2.9))]; marks = {}
LAY = {2: 'D3', 1: 'D2', 0: 'D1'}
for r_, (y, xs) in enumerate(ROWS):
    for i, x in enumerate(xs):
        x += R.uniform(-.04, .04)
        with into(LAY[r_]): desk(x, y, r_*10+i)
        with into({2: 'SET', 1: 'D3', 0: 'D2'}[r_]): chair(x, y, r_*10+i)
        marks[f'r{r_+1}_{i+1}_seat'] = (x, y+.5, .45)
        if (i+r_) % 2:
            with into(LAY[r_]): cushion((x+.42, y+.25, .2), (.18, .3, .38), fabric(PC[(i*2+r_) % 7]), puff=.35, seed=i)
marks['walk'] = (0, 2.4, 0)
# ---- lights
sun((-.8, -.28, .5), '#ffd494', 6.5, .8)
for y in WY: area((-5., y, 2.), (0, y, .8), '#dcecff', 90, 2.4, 1.7)
area((0, 4.5, 3.25), (0, 4.5, 0), '#fff0d8', 210, 8, 8, gloss=False); area((1.5, .2, 2.7), (0, 5, .8), '#ffe8cc', 130, 2.5); area((0, 8.6, 3.), (0, 10.5, 1.4), '#ffd9a8', 60, 7, .6); area((-.5, 1.8, 2.9), (-.4, -1.3, 1.4), '#ffe8cc', 60, 2.5)
sky([(0, '#bfe4ff'), (.4, '#6fb8f5'), (1, '#3f8fe0')], .7, 1.4)
box((-60, 5, -1), (100, 200, .1), mat('#7fb04a', .9), 0); [tree((-14-R.uniform(0, 8), -8+k*4.5, -1), 6, 2, k, '#7fb545', '#3f7a35') for k in range(6)]
for o in bpy.data.objects:
    if o.location.x < -9 and o.type != 'LIGHT': o.visible_shadow = False
LOOK.update(exp=.9, sat=1.14, haze=(45, '#ffe6b8', .38, .7), bloom=.16)
L = dict(dir=[-.85, -.45], tint=[1.05, 1.0, .92], shade=[.72, .62, .78], rim=[1, .9, .66], rim_side=-1, ambient=.68)
FG = {'fg': ['D3'], 'fg2': ['D2'], 'fg3': ['D1']}
cam('front', (.35, -.75, 1.78), (.02, 6, .98), 30, None, None, FG, L, marks, 'draw order: bg, r3 students, _fg, r2 students, _fg2, r1 students, _fg3. rN_i_seat = hip on chair, facing camera', None)
n = marks['r1_3_seat']; m2 = marks['r1_2_seat']
cam('cu', (n[0]-.22, 2.28, 1.24), (n[0]+.02, 4.3, 1.06), 40, .9, 2.0, {'fg': ['D1']}, L, dict(r1_3_seat=n, r1_2_seat=m2, r2_3_seat=marks['r2_3_seat'], r2_4_seat=marks['r2_4_seat']), 'single at r1_3 (NORA); _fg = her desk', None)
cam('board', (.45, 3.3, 1.42), (-.2, -1.2, 1.36), 34, 2.4, 3.7, {'fg': ['TD']}, dict(L, dir=[.85, -.45], rim_side=1), dict(bell=(-.35, -.55, 0), bell_r=(.9, -.4, 0)), 'extra: MR BELL behind his desk (fg) at the blackboard', None)
r3 = marks['r1_2_seat']; r4 = marks['r1_3_seat']
cam('two', (.02, .95, 1.40), (.0, 4.3, 1.0), 30, None, None, {'fg': ['D1']}, L, dict(r1_2_seat=r3, r1_3_seat=r4, r2_3_seat=marks['r2_3_seat'], aisle=(0, 4.0, 0), aisle2=(0, 6.2, 0)), 'two desks and the aisle between them', None)
cam('teach', (.95, 4.55, 1.16), (.22, 2.2, 1.62), 31, None, None, None, dict(L, dir=[.85, -.45], rim_side=1), dict(t=(.05, 3.0, 0)), 'from her seat up at the teacher', None)
cam('bag', (.55, 2.55, .62), (1.13, 3.95, .24), 38, None, None, None, L, dict(bag=(1.12, 3.9, 0)), 'floor beside her desk', None)
cam('top', (n_:=marks['r1_3_seat'])[:1]+(3.60, 1.62), (n_[0], 3.74, .72), 34, None, None, None, dict(L, dir=[-.9, .2]), dict(d=(n_[0], 3.7, .72)), 'desk from above', None)
def pre_front():
    for o in bpy.data.collections['TD'].objects: o.hide_render = True
def pre_board():
    for o in bpy.data.collections['TD'].objects: o.hide_render = False
CAMS['front']['pre'] = CAMS['cu']['pre'] = CAMS['two']['pre'] = CAMS['bag']['pre'] = CAMS['top']['pre'] = pre_front; CAMS['board']['pre'] = CAMS['teach']['pre'] = pre_board
go('class')
