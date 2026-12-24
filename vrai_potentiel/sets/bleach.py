from lib_b import *
reset(); R = random.Random(4)
NR, DY, DZ, X0, X1 = 5, .78, .38, -7, 7.4
seat = lambda i: (.55+DY*i, .47+DZ*i)
plank = wood('#d08f56', '#8f5531', 'x', .7, .6, .5, .05); plank2 = wood('#c58450', '#7f4a2e', 'x', .7, .65, .5, .05)
fr = mat('#2f4a86', .45, '#1c2c5c', ns=6, speck=.5); riser = mat('#5577b0', .5, '#3a5590', ns=3, speck=.4); steel = metal('#9aa3b8'); dkfoot = wood('#8a6a5a', '#54404a', 'x', .7, .7, .4, 0)
XS = [X0+.02, -2.2, 2.55, X1-.02]
for i in range(NR):
    y, z = seat(i)
    for a, b in zip(XS[:-1], XS[1:]):
        with into('SEAT%d' % i):
            for k in (0, 1): box(((a+b)/2+R.uniform(-.004, .004), y-.075+.155*k, z-.022), (b-a-.012, .145, .045), plank if (i+k) % 2 else plank2, .008)
        for k in (0, 1, 2): box(((a+b)/2, y-.42+.15*k, z-.45), (b-a-.012, .14, .04), dkfoot, .006)
        box(((a+b)/2, y+.17, z-.33), (b-a-.01, .025, .2), riser, .005)
    x = X0+.3
    while x < X1:
        with into('SEAT%d' % i): box((x, y, z-.07), (.05, .3, .05), fr, .004)
        beamb((x, y+.02, z-.06), (x, y+.1, z-.46), .05, .05, fr); x += 1.6
x = X0+.3
while x < X1:
    y, z = seat(NR-1)
    beamb((x, -.02, .06), (x, y+.35, z-.42), .06, .09, fr); beamb((x, y+.35, 0), (x, y+.35, z+.05), .06, .06, fr)
    for i in range(1, NR): yy, zz = seat(i); beamb((x, yy+.1, 0), (x, yy+.1, zz-.46), .045, .045, fr)
    beamb((x, 1.2, 0), (x, y+.35, z-.6), .03, .03, fr); x += 1.6
# back + side rails
yb, zb = seat(NR-1); yb += .4
for x in np.arange(X0, X1+.1, 1.44): between((x, yb, zb-.45), (x, yb, zb+.62), .024, steel)
for h in (.62, .33, .05): between((X0, yb, zb+h), (X1, yb, zb+h), .024 if h > .5 else .016, steel)
for xs in (X0-.04, X1+.04):
    pts = [(xs, seat(0)[0]-.35, 0), (xs, seat(0)[0]-.35, .95), (xs, yb, zb+.62), (xs, yb, zb-.4)]; tube(pts, .024, steel, smooth=False)
    for i in range(NR): y, z = seat(i); between((xs, y, z-.45), (xs, y, z+.42), .014, steel)
    between((xs, seat(0)[0]-.35, .5), (xs, yb, zb+.2), .016, steel)
# left-behind things
def cup(x, y, z, c, rot=0):
    m = mat(c, .5); l = mat('#fff4e2', .5)
    if rot: cyl((x, y, z+.04), .035, .11, m, r2=.045, rot=(1.57, 0, rot), n=24)
    else: cyl((x, y, z), .035, .11, m, r2=.046, n=24, z0=True); cyl((x, y, z+.11), .048, .012, l, z0=True); cyl((x, y, z+.12), .004, .09, mat('#ff6b5a'), rot=(.2, 0, 0), z0=True, n=8, bevel=0)
def popcorn(x, y, z, rz=0):
    red = mat('#d8392f', .5); wh = mat('#fff1dc', .5)
    for k in range(6): box((x-.05+.02*k, y, z+.075), (.0195, .085, .15), red if k % 2 else wh, .001, rot=(0, 0, 0))
    for k in range(26): sph((x+R.uniform(-.05, .05), y+R.uniform(-.035, .035), z+.15+R.uniform(0, .03)), .014, mat('#ffe9ad', .8), bump=.5, n=2, seed=k)
    for k in range(9): sph((x+R.uniform(-.25, .3), y+R.uniform(-.06, .06), z+.012), .013, mat('#ffe9ad', .8), bump=.5, n=2, seed=k)
def pompom(x, y, z, c, r=.13, seed=0):
    rs = np.random.RandomState(seed); d = rs.normal(size=(420, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d[:, 2] = np.abs(d[:, 2])*.8-.15; V = []; F = []
    for k, q in enumerate(d):
        s = np.cross(q, rs.normal(size=3)); s = s/np.linalg.norm(s)*.006; e = q*r*(.8+.4*rs.rand()); e2 = e*.6+np.array([0, 0, .03]); V += [-s*.5, s*.5, e2+s, e2-s, e+s-np.array([0, 0, .03]), e-s-np.array([0, 0, .03])]; F += [(6*k, 6*k+1, 6*k+2, 6*k+3), (6*k+3, 6*k+2, 6*k+4, 6*k+5)]
    mesh(V, F, mat(c, .5), (x, y, z+.06))
y, z = seat(3); cup(4.6, y, z, '#e2503f'); popcorn(5.3, y, z); pompom(.6, y, z, '#ffb52e', seed=1)
y, z = seat(4); pompom(3.95, y, z, '#ffb52e', .15, 2); cup(1.6, y, z, '#3aa0b8'); cup(5.9, y, z, '#e2503f')
y, z = seat(2); cup(-1.3, y, z, '#3aa0b8'); popcorn(5.6, y, z); pompom(-3.5, y, z, '#ffb52e', seed=4)
y, z = seat(1); cup(5.2, y, z, '#e2503f'); popcorn(-2.4, y, z)
y, z = seat(0); cup(4.9, y-.3, z-.43, '#e2503f', .5); pompom(6.3, y, z, '#ffb52e', seed=5)
# folded blanket + backpack
y, z = seat(3); bl = fabric('#c2452f', pattern='gingham', psize=.09, pcol='#5b2a4a'); [cushion((-.9, y, z+.035+.05*k), (.5, .32, .07), bl, puff=.25, seed=k) for k in range(2)]
bp = fabric('#3d6f8f'); y, z = seat(1); cushion((6.1, y+.02, z+.2), (.32, .22, .42), bp, puff=.35); cushion((6.1, y-.11, z+.13), (.24, .1, .2), fabric('#2c5470'), puff=.3)
# ---- ground
def ground(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]
    n = t.ramp(t.noise(v, .35, 5, .6), [(.3, 0.), (.7, 1.)]); f = t.noise(v, 9, 4, .7); bl = t.noise(t.vec(t.math('MULTIPLY', x, 40), t.math('MULTIPLY', y, 40), 0), 1, 3)
    g = t.mix(n, '#5f9a3a', '#3f7a35'); st = t.math('GREATER_THAN', t.math('PINGPONG', x, 5), 2.5); infield = t.math('LESS_THAN', y, -11.6)
    g = t.mix(t.math('MULTIPLY', t.math('MULTIPLY', st, infield), .5), g, '#86b548'); g = t.mix(t.math('MULTIPLY', f, .45), g, '#27502c'); g = t.mix(t.math('MULTIPLY', bl, .3), g, '#a9c65a')
    ln = t.math('LESS_THAN', t.math('PINGPONG', t.math('ADD', x, 0), 5), .07); edge = t.math('LESS_THAN', t.math('ABSOLUTE', t.math('ADD', y, 12.)), .09)
    hs = t.math('MULTIPLY', t.math('LESS_THAN', t.math('PINGPONG', x, .5), .05), t.math('LESS_THAN', t.math('ABSOLUTE', t.math('ADD', y, 14.)), .35))
    L = t.math('MAXIMUM', t.math('MAXIMUM', t.math('MULTIPLY', ln, t.math('LESS_THAN', y, -12.)), edge), hs)
    g = t.mix(t.math('MULTIPLY', L, t.math('ADD', .45, t.math('MULTIPLY', f, .7))), g, '#fff6e4')
    return dict(col=g, rough=.9, bump=t.math('ADD', f, bl), bstr=.7, bdist=.03)
def trackm(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]; n = t.ramp(t.noise(v, .5, 5, .65), [(.3, 0.), (.7, 1.)]); g = t.noise(v, 90, 2, .6)
    c = t.mix(n, '#c4553c', '#9c3f3a'); c = t.mix(t.math('MULTIPLY', g, .5), c, '#6d2a34'); ln = t.math('LESS_THAN', t.math('PINGPONG', t.math('ADD', y, 2.5), .575), .03)
    w = t.ramp(t.noise(v, 5, 4, .7), [(.3, .55), (.6, 1.)]); c = t.mix(t.math('MULTIPLY', ln, w), c, '#fff3e0'); return dict(col=c, rough=.85, bump=g, bstr=.5, bdist=.006)
box((0, -20, -.06), (400, 240, .1), custom(ground), 0)
box((0, -5.95, -.02), (300, 6.9+.08, .06), custom(trackm), 0)
with grab() as gp: grasspatch(1., 700, .075, .005, seed=1)
gp.hide()
scatter(gp, -16, 9, -2.2, -.6, 1., 1); scatter(gp, -16, 10, -13.2, -10, 1., 2); scatter(gp, -12, 14, 4.6, 8, 1., 3); scatter(gp, 7.8, 13, -.5, 4.6, 1, 5)
# goalpost
wh = mat('#ffcf3a', .4); gx, gy = 34, -17
tube([(gx+1.2, gy, 0), (gx+1.2, gy, 2.4), (gx, gy, 3.05)], .09, wh); between((gx, gy-2.8, 3.05), (gx, gy+2.8, 3.05), .07, wh); [between((gx, gy+s*2.8, 3.05), (gx, gy+s*2.8, 9), .06, wh) for s in (-1, 1)]
# benches + cooler + hurdles by the track
for bx in (12, 17): box((bx, -10.7, .45), (2.6, .35, .06), plank, .01); [box((bx+s, -10.7, .21), (.08, .3, .42), fr) for s in (-1, 1)]
cyl((14.6, -10.7, 0), .22, .5, mat('#ff8a2b', .4), z0=True, bevel=.04); cyl((14.6, -10.7, .5), .23, .06, mat('#fff3e0', .4), z0=True, bevel=.02)
for hx in (9, 10.6): [between((hx, yy, 0), (hx, yy, .85), .02, steel) for yy in (-1.9, -.9)]; box((hx, -1.4, .85), (.03, 1.1, .1), mat('#fff3e0'), .01)
# fence behind
fm = mat('#3c4a5e', .5); 
for x in np.arange(-40, 62, 2.5): between((x, 11, 0), (x, 11, 1.6), .035, fm)
for h in (.15, 1.6): between((-40, 11, h), (62, 11, h), .025, fm)
def chain(t):
    x, y, z = t.xyz(t.pos())[:3]; a = t.math('PINGPONG', t.math('ADD', x, z), .06); b = t.math('PINGPONG', t.math('SUBTRACT', x, z), .06); return dict(col='#7a879c', rough=.4, metal=.6, alpha=t.math('LESS_THAN', t.math('MINIMUM', a, b), .008))
mesh([(-40, 11, .1), (62, 11, .1), (62, 11, 1.6), (-40, 11, 1.6)], [(0, 1, 2, 3)], custom(chain))
# trees
with grab() as t1: tree((0, 0, 0), 6, 2., 1, '#6b9a35', '#33602f')
with grab() as t2: tree((0, 0, 0), 7.5, 2.3, 2, '#d08a2e', '#8a4a26')
with grab() as t3: tree((0, 0, 0), 5, 1.8, 3, '#4f8a3a', '#28543a')
with grab() as t4: tree((0, 0, 0), 6.5, 2.1, 5, '#c9603a', '#7a3030')
[g.hide() for g in (t1, t2, t3, t4)]
for i, x in enumerate(np.arange(-34, 70, 4.1)):
    g_ = 4 < x < 26; place((t1, t2, t3, t4, t1, t3)[i*5 % 6], (x+R.uniform(-1, 1), (26 if g_ else 15)+R.uniform(-1.5, 3), 0), R.uniform(0, 6), R.uniform(.7, 1.05)*(.8 if g_ else 1))
for i in range(16): place((t1, t3, t2)[i % 3], (62+R.uniform(-4, 8), 12-6*i, 0), R.uniform(0, 6), R.uniform(.8, 1.3))
with grab() as bu: bush((0, 0, 0), .8, 3)
bu.hide()
for x in np.arange(-30, 60, 2.3): place(bu, (x+R.uniform(-.5, .5), 12.3, 0), R.uniform(0, 6), R.uniform(.7, 1.2))
# town
win = emit('#ffc266', 3.2)
def house(x, y, w, d, h, c, rc, rz=0, seed=0):
    r = random.Random(seed)
    with grab() as g:
        wall = mat(c, .8, ns=.8, na=.4, bump=.3, bs=12); rf = bricks(rc, dark(rc, .6), dark(rc, .35), 'xz', .5, .22, .02, .8, .6, world=False)
        box((0, 0, h/2), (w, d, h), wall, .03); rh = d*.42
        ro = prism([(-d/2-.35, 0), (d/2+.35, 0), (0, rh)], w+.6, rf, (-(w+.6)/2, 0, h-.02), (math.pi/2, 0, math.pi/2), .02); ro.rotation_euler = Euler((math.pi/2, 0, math.pi/2)); 
        box((w*.28, d*.15, h+rh*.8), (.6, .6, 1.4), bricks(), .02)
        for f in range(int(h//2.6)):
            for k in range(int(w//2)):
                xx = -w/2+1+k*(w-2)/max(1, int(w//2)-1); zz = 1.5+f*2.6; box((xx, -d/2-.02, zz), (1, .06, 1.25), mat('#fff0da', .5), .01); box((xx, -d/2-.05, zz), (.82, .05, 1.07), win if r.random() < .6 else mat('#3a4a78', .1), 0); box((xx, -d/2-.09, zz), (.05, .03, 1.1), mat('#fff0da', .5), 0); box((xx, -d/2-.09, zz), (.85, .03, .05), mat('#fff0da', .5), 0)
    g.move((x, y, 0), rz)
cols = ['#e8b98a', '#d99a8a', '#efd3a4', '#b9c4c9', '#d9a56a', '#e3c2b4']; rc = ['#a8473a', '#6b4a5e', '#8a3f38', '#54506e']
for i, x in enumerate(np.arange(-36, 74, 10.5)): house(x+R.uniform(-1, 1), (46 if 0 < x < 42 else 27)+R.uniform(0, 5), R.uniform(7, 9.5), 7, R.choice((5.4, 5.4, 8)) if not 0 < x < 42 else 5.2, cols[i % 6], rc[i % 4], R.uniform(-.1, .1), i)
for i, x in enumerate(np.arange(-40, 90, 12)): house(x, 60+R.uniform(0, 6), 9, 8, R.choice((6, 8)), cols[(i+2) % 6], rc[(i+1) % 4], 0, i+40)
# school building right end
house(75, 6, 34, 12, 8, '#b5583f', '#54506e', -1.45, 77)
# church spire
box((27, 66, 7), (4, 4, 14), mat('#efe0cc', .8), .03); cyl((27, 66, 18), 3.1, 9, mat('#54506e', .6), r2=.05, n=4, rot=(0, 0, .785), bevel=0)
# hills
hm = mat('#5a6f7a', .95, '#3f5668', ns=.05, world=True)
terrain(-200, 260, 90, 200, 60, 8, lambda x, y: (y-90)*.12*(1+.6*math.sin(x*.03)+.4*math.sin(x*.071+2)), hm); terrain(110, 240, -220, 95, 8, 60, lambda x, y: (x-110)*.13*(1+.5*math.sin(y*.04)+.3*math.sin(y*.09)), hm)
# floodlight towers
LMP = emit('#fff1c9', 14); LMN = emit('#f2f6ff', 45)
TW = [(17.5, 10, 13), (4.6, 25, 15), (40, 9, 14), (-16, 10, 13), (58, -30, 14), (12.5, 58, 13.5), (47, 40, 12.5)]; heads = []
for tx, ty, th in TW:
    between((tx, ty, 0), (tx, ty, th), .16, steel, 16, .1); hd = Vector((-tx*.35+2, -16-ty, 0)).normalized(); s = Vector((-hd.y, hd.x, 0))
    for r_ in range(3):
        c = Vector((tx, ty, th-.2-r_*.75))+hd*.2; beamb(c-s*1.7, c+s*1.7, .07, .07, fr)
        for k in range(5):
            p = c+s*(-1.4+.7*k)+hd*.12; q = p+hd*.24+Vector((0, 0, -.12)); between(p, q, .16, mat('#4a5570', .5), 16, r2=.26); u = between(q, q+(q-p)*.12, .24, LMP, 16); u['lamp'] = 1; heads.append(u)
# bunting pennants between tower and bleachers top
pc = ['#e2503f', '#ffb52e', '#2f6fb0', '#fff1dc']
def bunting(a, b, sag, n):
    a, b = Vector(a), Vector(b); f = lambda t: a.lerp(b, t)-Vector((0, 0, sag*4*t*(1-t))); tube([f(i/14) for i in range(15)], .008, mat('#fff1dc'), res=1)
    d = (b-a).normalized()
    for i in range(n): p = f((i+.5)/n); mesh([p-d*.11, p+d*.11, p-Vector((R.uniform(-.03, .03), .03, .3))], [(0, 1, 2)], mat(pc[i % 4], .8))
bunting((X1, yb, zb+1.6), (17.5, 10, 5), .5, 26); bunting((X0, yb, zb+1.2), (X1, yb, zb+1.6), .45, 38)
for x, h in ((X0, 1.2), (X1, 1.6)): between((x, yb, zb), (x, yb, zb+h), .022, steel)
# scoreboard (no letters)
box((52, 3, 5.4), (.5, 7, 3.4), mat('#24407a', .5), .05, rot=(0, 0, -.5)); [between((52, 3+s, 0), (52, 3+s, 4), .12, steel) for s in (-2, 2)]
for i in range(5):
    for j in range(2): box((51.55+.55*(-2+i)*-.0, 3-2.4+i*1.2, 4.7+j*1.3), (.4, .8, .8), emit('#ffab3a', 2.2) if (i+j) % 2 else mat('#101a34', .3), .02, rot=(0, 0, -.5))
# ---- light rigs
az, el = math.radians(24), math.radians(8.5); SD = Vector((math.cos(az)*math.cos(el), math.sin(az)*math.cos(el), math.sin(el)))
with into('SUNSET'):
    sun(SD, '#ffab5e', 8, 1.2); area((-9, -9, 6), (2, 1, 1), '#ffc0a8', 1500, 7); area((2, -6, 4), (3, 1.5, 1.2), '#ffd0c0', 330, 4)
W1 = sky([(0, '#ffb35c'), (.07, '#ff9468'), (.17, '#f7797f'), (.33, '#b3659f'), (.6, '#6a58a6'), (1, '#3f4a94')], .75, 1.05, SD, '#ffc26a', 1.0, 26, ('#ffb38c', '#c25c86', .46, 1.7))
with into('NIGHT'):
    sun((-.4, -.3, .8), '#5f7fff', .35, 3)
    for tx, ty, th in TW[:4]: spot((tx, ty-.6, th-.8), (tx*.35+1.5, -9, 0), '#dfe9ff', 9000, 95, .6, .8)
    spot((17.2, 9.4, 12.5), (3, 1.4, 1), '#fff0d2', 14000, 50, .7, .8); spot((-15, 9, 12), (3, 1.4, 1), '#a9c4ff', 5000, 50, .7, .8)
    area((1.5, -7, 5), (3, 1.4, 1.2), '#9fb4ff', 520, 4); [cone((tx, ty-.6, th-.8), (tx-6, ty-40, 0), '#b9d0ff', .1, 22, 40, 1.4) for tx, ty, th in TW[5:]]
    for tx, ty, th in TW[:4]: cone((tx, ty-.6, th-.9), (tx*.4+1.5, -9, 0), '#b9d0ff', .16, 17, 40, 1.4)
W2 = sky([(0, '#3a5aa8'), (.1, '#2b4590'), (.3, '#1b2d6c'), (1, '#0c1440')], .55, .9, None, stars=2.2, clouds=('#4a62a8', '#2a3a80', .34, 1.6))
with into('NIGHT'):
    d = Vector((math.cos(.87), math.sin(.87), .175)); mo = sph(d*150, 3.6, emit('#fff3cf', 1.6)); mo['nomist'] = 1
with into('DAY'):
    DS = Vector((-.45, -.5, .62)); sun(DS, '#fff0cf', 5., 1.)
    for i, a in enumerate((-14, 4, 20, 33, 52, 75)): cloud((110*math.cos(math.radians(a)), 110*math.sin(math.radians(a)), 22+(i*7 % 16)), 15+(i*5 % 9), i)
W3 = sky([(0, '#c9ecff'), (.12, '#8fd0f7'), (.4, '#4d9fe8'), (1, '#2a6fd0')], .9, 1., DS)
def rig(n):
    def f():
        for k in ('SUNSET', 'NIGHT', 'DAY'):
            for o in bpy.data.collections[k].objects: o.hide_render = (k != n)
        bpy.context.scene.world = {'SUNSET': W1, 'NIGHT': W2, 'DAY': W3}[n]
        for u in heads: u.data.materials[0] = LMN if n == 'NIGHT' else LMP
        win.node_tree.nodes['Emission'].inputs[1].default_value = {'SUNSET': 3.2, 'NIGHT': 4., 'DAY': .5}[n]
    return f
for o in bpy.data.objects:
    if o.type == 'MESH' and (o.matrix_world.translation.x > 24 or o.location.x > 24): o.visible_shadow = False
y1, z1 = seat(1); y2, z2 = seat(2); XL, XR = 2.55, 3.45
M = dict(you_seat=(XL, y1, z1), nora_seat=(XR, y1, z1), chase_seat=(3.0, y2, z2), chase_seat_l=(1.75, y2, z2), chase_seat_r=(4.35, y2, z2))
ls = dict(dir=[.85, -.35], tint=[1.06, .93, .88], shade=[.72, .5, .74], rim=[1., .68, .36], rim_side=1, ambient=.62)
ln = dict(dir=[.6, -.8], tint=[.72, .82, 1.06], shade=[.36, .4, .74], rim=[.95, .95, 1.], rim_side=1, ambient=.45)
sl = dict(haze=(130, '#ff9a88', .5, .8), exp=1.0, sat=1.1); nl = dict(haze=(70, '#3454a8', .6, .7), exp=1.35, bloom=.25, sat=1.0); dl = dict(haze=(220, '#a8d8ff', .4), exp=.8, sat=1.22)
c2 = (1.35, -2.15, 1.62); t2_ = (3.18, 1.4, 1.42)
for sf, r_, l_, k_ in (('', 'SUNSET', ls, sl), ('_n', 'NIGHT', ln, nl)):
    cam('two'+sf, c2, t2_, 37, 1.6, (3, y1, 1.3), {'fg': ['SEAT0']}, l_, M, 'two sit on row 2 (seat marks = hip on plank, facing -y/camera); chase row behind. fg = plank in front (feet)', rig(r_), k_)
    cam('cu_l'+sf, (1.75, -.75, 1.12), (XL+.05, y1, 1.47), 42, .65, (XL, y1, 1.4), None, l_, dict(you_seat=M['you_seat']), 'single on YOU (left)', rig(r_), k_)
    cam('cu_r'+sf, (2.75, -.8, 1.12), (XR-.02, y1, 1.47), 42, .65, (XR, y1, 1.4), None, l_ if sf else {**ls, 'dir': [.7, -.45]}, dict(nora_seat=M['nora_seat']), 'single on NORA (right)', rig(r_), k_)
wm = {'you_seat': M['you_seat'], 'nora_seat': M['nora_seat'], 'chase_seat': M['chase_seat'], 'a': (-2, -1.4, 0), 'b': (5, -4, 0), 'c': (12, -12.5, 0)}
cam('wide', (-10, -13.6, 2.7), (4.6, -4.6, 2.5), 26, None, None, None, ls, wm, 'establishing, sunset', rig('SUNSET'), sl)
cam('track', (-6.5, -7.6, 1.35), (4.5, -3.9, 1.18), 32, 4, 7.5, None, dict(dir=[-.75, -.65], tint=[1.05, 1.02, .96], shade=[.62, .6, .85], rim=[1, .96, .85], rim_side=-1, ambient=.7), dict(run1=(.2, -6.55, 0), run2=(1.6, -5.4, 0), run3=(3.2, -4.25, 0), run4=(5, -3.1, 0), coach=(-1.7, -7.9, 0), far=(12, -5.4, 0)), 'runners come towards/along +-x in lanes; coach on lane edge', rig('DAY'), dl)
LOOK.update(sl); go('bleach')
