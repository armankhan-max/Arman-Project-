from lib_b import *
reset(); R = random.Random(8); NP = np.random.RandomState(3)
pk, cy, am, vi = '#ff3fa4', '#2fd8ff', '#ffb03a', '#8a4dff'
# ---- floor
def floor(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]
    br = t.n('ShaderNodeTexBrick', {'Vector': v, 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1), 'Mortar': (.5, .5, .5, 1), 'Scale': 1., 'Mortar Size': .003, 'Brick Width': 1.9, 'Row Height': .11}); br.offset = .37
    pv = t.xyz(br.outputs[0])[0]; q = t.vec(t.math('ADD', t.math('MULTIPLY', x, 1.5), t.math('MULTIPLY', pv, 19)), t.math('MULTIPLY', y, 16), 0); n = t.noise(q, 1, 5, .6, .6)
    c = t.mix(n, '#c98a5c', '#8a5036'); c = t.mix(t.math('MULTIPLY', pv, .4), c, '#6e3c30')
    r = t.math('SQRT', t.math('ADD', t.math('MULTIPLY', t.math('DIVIDE', x, 1.25), t.math('DIVIDE', x, 1.25)), t.math('MULTIPLY', t.math('SUBTRACT', y, 1.4), t.math('SUBTRACT', y, 1.4))))
    band = lambda a, w: t.math('LESS_THAN', t.math('ABSOLUTE', t.math('SUBTRACT', r, a)), w)
    for a, w, col in ((5.05, .13, pk), (4.7, .13, am), (4.35, .13, '#20b8c8'), (1.5, .07, '#fff0e0')): c = t.mix(band(a, w), c, col)
    c = t.mix(t.math('LESS_THAN', r, .9), c, vi); c = t.mix(br.outputs[1], c, '#3a1f2a')
    sc = t.ramp(t.noise(v, 1.4, 6, .7), [(.4, 0.), (.7, 1.)]); return dict(col=c, rough=t.math('ADD', .1, t.math('MULTIPLY', sc, .22)), bump=t.math('SUBTRACT', 1, br.outputs[1]), bstr=.12, bdist=.002, coat=.8)
box((0, 1, -.05), (19, 14.4, .1), custom(floor), 0)
def carpet(t):
    v = t.pos(); c = t.mix(t.noise(v, 3, 3), '#3a1f66', '#251345')
    for s, col, o in ((1.6, pk, 0), (1.9, cy, 7), (2.2, am, 13)):
        vo = t.n('ShaderNodeTexVoronoi', {'Vector': t.n('ShaderNodeVectorMath', {0: v, 1: (o, o*1.7, 0)}).outputs[0], 'Scale': s*1.6, 'Randomness': 1.}).outputs[0]; ring = t.math('LESS_THAN', t.math('ABSOLUTE', t.math('SUBTRACT', vo, .17)), .028); c = t.mix(ring, c, col)
    return dict(col=c, rough=.95, bump=t.noise(v, 200, 2), bstr=.4)
box((0, 1, -.07), (30, 24, .1), custom(carpet), 0)
# ---- shell
wallm = mat('#5a3590', .8, '#38206a', ns=.7, bump=.3, bs=14, world=True); wains = bricks('#4a2b80', '#3a2068', '#24123f', 'xz', .6, .3, .01, .6, .6); wainsy = bricks('#4a2b80', '#3a2068', '#24123f', 'yz', .6, .3, .01, .6, .6)
box((0, 12, 2.6), (28, .3, 5.4), wallm, 0); box((-13, 1, 2.6), (.3, 24, 5.4), wallm, 0); box((13, 1, 2.6), (.3, 24, 5.4), wallm, 0); box((0, 11.8, .6), (28, .14, 1.2), wains, .02); [box((s*12.8, 1, .6), (.14, 24, 1.2), wainsy, .02) for s in (-1, 1)]
box((0, 11.7, 1.23), (28, .1, .08), mat(pk, .4), .02); [box((s*12.7, 1, 1.23), (.1, 24, .08), mat(pk, .4), .02) for s in (-1, 1)]
box((0, 1, 5.35), (28, 24, .2), mat('#1c1038', .9), 0)
beamm = mat('#2a1850', .7)
for y in range(-8, 12, 4): box((0, y, 5.05), (28, .35, .45), beamm, .03)
# painted wall swooshes + neon
NEON = []
def neon(pts, c, r=.028, s=9, cyc=False, sm=True):
    o = tube(pts, r, emit(c, s), cyc, sm); NEON.append(o); o['c'] = c; return o
for k, (c, o) in enumerate(((pk, 0), (am, .32), (cy, .64))):
    f = lambda x: 2.55+o+.75*math.sin(x*.42+.5)
    xs = np.linspace(-12.8, 12.8, 80); V = [(x, 11.83, f(x)+h) for x in xs for h in (-.12, .12)]; mesh(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(79)], mat(c, .6))
    f2 = lambda y: 2.55+o+.75*math.sin(y*.42-1); ys = np.linspace(-10, 11.8, 60)
    for s in (-1, 1): V = [(s*12.83, y, f2(y)+h) for y in ys for h in (-.12, .12)]; mesh(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(59)], mat(c, .6))
def star(x, y, z, r, c, ry=0, ax='y', a0=math.pi/2):
    p = []
    for i in range(10): a = a0+i*math.pi/5; q = r if i % 2 == 0 else r*.45; p.append((x+q*math.cos(a), y, z+q*math.sin(a)) if ax == 'y' else (x, y+q*math.cos(a), z+q*math.sin(a)))
    neon(p, c, .03, 9, True, False)
def ring(x, y, z, r, c, ax='y'): neon([(x+r*math.cos(a), y, z+r*math.sin(a)) if ax == 'y' else (x, y+r*math.cos(a), z+r*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)[:-1]], c, .03, 9, True)
star(-7.6, 11.7, 4.1, .55, am); ring(6.4, 11.7, 3.75, .5, cy); ring(6.4, 11.7, 3.75, .36, pk); star(9.6, 11.7, 4.2, .38, pk, a0=1.8)
# neon roller skate (wall centre)
sx, sz = -.4, 3.2; kk = 1.15
sk = [(-.55, 1.), (-.05, 1.), (0, .45), (.5, .3), (.68, .05), (.62, -.12), (-.6, -.12), (-.62, .3)]; neon([(sx+a*kk, 11.68, sz+b*kk) for a, b in sk], cy, .035, 11, True); neon([(sx-.62*kk, 11.68, sz-.26*kk), (sx+.66*kk, 11.68, sz-.26*kk)], am, .03, 10)
for a in (-.4, .42): neon([(sx+(a+.17*math.cos(q))*kk, 11.68, sz+(-.45+.17*math.sin(q))*kk) for q in np.linspace(0, 2*math.pi, 9)[:-1]], pk, .03, 11, True)
for h in (.62, .8): neon([(sx+(-.02)*kk, 11.68, sz+h*kk), (sx+(.12)*kk, 11.68, sz+(h+.05)*kk)], am, .02, 9)
for s, r in ((1.35, .5), (1.6, .3)): neon([(sx-s*kk, 11.68, sz+(.1)*kk), (sx-(s+r)*kk, 11.68, sz+.1*kk)], pk, .025, 9)
neon([(sx-1.45*kk, 11.68, sz+.4*kk), (sx-2.1*kk, 11.68, sz+.4*kk)], vi, .025, 9)
star(12.7, 5.5, 4., .5, cy, ax='x'); ring(12.7, 8.2, 3.9, .45, pk, 'x'); star(-12.7, 6.5, 4.1, .5, pk, ax='x'); ring(-12.7, 3., 4., .5, am, 'x'); ring(-12.7, 3., 4., .36, cy, 'x')
# ---- barrier with openings
bw = mat('#2f7fa8', .4, '#22557f', ns=2, speck=.3, coat=.3); rail = metal('#d6c9e8', .25); stp = mat(am, .4)
def barrier(a, b):
    a, b = Vector(a), Vector(b); d = (b-a); L = d.length; an = math.atan2(d.y, d.x); c = (a+b)/2
    box((c.x, c.y, .45), (L, .16, .9), bw, .03, (0, 0, an)); box((c.x, c.y, .62), (L, .175, .1), stp, .005, (0, 0, an)); box((c.x, c.y, .5), (L, .175, .05), mat(pk, .4), .005, (0, 0, an)); box((c.x, c.y, .93), (L+.04, .24, .07), wood('#c58450', '#7f4a2e'), .02, (0, 0, an)); box((c.x, c.y, .06), (L, .19, .12), mat('#1c1038'), .01, (0, 0, an))
    n = max(2, int(L/1.4)); [between(a.lerp(b, i/n)+Vector((0, 0, .95)), a.lerp(b, i/n)+Vector((0, 0, 1.12)), .018, rail) for i in range(n+1)]; between(a+Vector((0, 0, 1.13)), b+Vector((0, 0, 1.13)), .03, rail)
barrier((-9.4, 8.2, 0), (-2.2, 8.2, 0)); barrier((1., 8.2, 0), (9.4, 8.2, 0)); barrier((-9.5, -6, 0), (-9.5, 8.1, 0)); barrier((9.5, 4.5, 0), (9.5, 8.1, 0)); barrier((9.5, -6, 0), (9.5, 2.6, 0))
# ---- snack counter at the back left
ctr = mat('#e2467e', .35, '#a82a66', coat=.5); wht = mat('#ffeedd', .4)
box((-7.8, 10., .5), (5.6, .7, 1.), ctr, .05); box((-7.8, 10., 1.03), (5.8, .85, .07), wht, .03); [box((-10.4+k*.65, 9.64, .5), (.06, .02, .9), emit(cy, 3), .005) for k in range(9)]
for k in range(3): box((-7.8, 11.55, 1.75+k*.5), (4.6, .3, .05), wood(), .01)
for k in range(3):
    x = -9.9
    while x < -5.6:
        r = R.uniform(.05, .09); h = R.uniform(.16, .34); cyl((x, 11.5, 1.78+k*.5), r, h, mat(R.choice((pk, cy, am, '#fff0dd', '#7fd35a', '#ff6a3d')), .3, coat=.4), z0=True, bevel=.02); x += r*2+R.uniform(.03, .12)
box((-7.8, 11.6, 3.2), (4.8, .08, .05), emit(am, 8), 0)
cyl((-9.5, 10, 1.06), .22, .5, glass(), z0=True); [sph((-9.5+R.uniform(-.15, .15), 10+R.uniform(-.15, .15), 1.1+R.uniform(0, .3)), .05, mat('#ffe9ad', .8), bump=.5, n=2, seed=k) for k in range(40)]; cyl((-9.5, 10, 1.56), .25, .1, mat('#d8392f'), z0=True, bevel=.03)
for k in range(4): x = -8.4+k*.32; cyl((x, 9.9, 1.06), .045, .16, mat(R.choice((pk, cy, am))), r2=.06, z0=True)
for k in range(5): x = -10+k*1.1; cyl((x, 9.1, 0), .03, .7, rail, z0=True); cyl((x, 9.1, .7), .19, .09, mat(vi, .4, coat=.4), z0=True, bevel=.035); cyl((x, 9.1, 0), .17, .03, rail, z0=True)
# ---- arcade cabinets (back right)
def arcade(x, y, rz, c, c2, seed):
    r = random.Random(seed)
    with grab() as g:
        prof = [(-.38, 0), (.38, 0), (.38, .85), (.5, .92), (.5, 1.), (.26, 1.12), (.17, 1.62), (.36, 1.78), (.36, 2.), (-.38, 2.)]
        for s in (-1, 1): o = prism(prof, .05, mat(c, .35, coat=.4), (s*.36-.025, 0, 0), (math.pi/2, 0, -math.pi/2), .012)
        box((0, .0, .45), (.68, .72, .88), mat('#231540', .5), .01); box((0, -.42, .95), (.68, .28, .07), mat(c2, .4), .015, rot=(-.42+.8, 0, 0)); box((0, .1, 1.5), (.68, .5, .95), mat('#120a24', .4), .01); s = box((0, -.21, 1.38), (.56, .02, .44), emit(r.choice((cy, pk, '#6affb0')), 3.2), .0, rot=(-.18, 0, 0))
        for k in range(12): box((r.uniform(-.22, .22), -.235-.0, 1.38+r.uniform(-.17, .17)), (.05, .012, .04), emit(r.choice((am, '#ffffff', vi)), 6), 0, rot=(-.18, 0, 0))
        box((0, -.3, 1.88), (.66, .06, .18), emit(c2, 3), .01); between((-.15, -.43, .98), (-.15, -.47, 1.1), .012, rail); sph((-.15, -.475, 1.12), .03, mat('#ff3b3b', .3)); [cyl((.05+k*.08, -.46, .985), .022, .02, emit(cc, 3), n=16, rot=(.38, 0, 0)) for k, cc in enumerate((am, cy, pk))]
        box((-.12, -.365, .5), (.12, .02, .2), metal('#8a86a0'), .004); box((.12, -.365, .5), (.12, .02, .2), metal('#8a86a0'), .004)
    g.move((x, y, 0), rz)
for k in range(6): arcade(3.4+k*.98, 11., 0, (vi, '#e2467e', '#2f7fa8', '#e8862e', vi, '#2fa88a')[k], (am, cy, pk, cy, pk, am)[k], k)
for k in range(3): arcade(12.1, 1.2+k*1.05, -math.pi/2, ('#e2467e', '#2f7fa8', vi)[k], (cy, am, pk)[k], k+9)
# ---- booths along left wall and right back
seatm = mat('#e2467e', .35, '#9a2458', coat=.5); seat2 = mat('#28a0b8', .35, '#1a6a88', coat=.5)
def booth(x, y, rz, m):
    with grab() as g:
        for s in (-1, 1): box((s*.85, 0, .24), (.55, 1.3, .48), mat('#2a1850'), .03); cushion((s*.85, 0, .5), (.6, 1.34, .2), m, puff=.12); [cushion((s*1.08, -.44+.44*k, .92), (.2, .46, .8), m, puff=.2, seed=k) for k in range(3)]
        cyl((0, 0, 0), .05, .72, rail, z0=True); cyl((0, 0, 0), .28, .03, rail, z0=True); box((0, 0, .75), (.8, 1.25, .05), wht, .02); cyl((.15, .2, .775), .04, .15, mat(cy), r2=.055, z0=True); cyl((-.15, -.25, .775), .04, .15, mat(am), r2=.055, z0=True); box((.05, -.1, .79), (.25, .2, .03), mat('#e2503f'), .01)
    g.move((x, y, 0), rz)
for k in range(4): booth(-11.6, -5+k*2.9, math.pi/2, (seatm, seat2)[k % 2])
for k in range(2): booth(11.4, 6+k*2.8, math.pi/2, (seat2, seatm)[k % 2])
# potted palm-ish plants
for x, y in ((-3.2, 11), (1.6, 11), (12, 10.9), (-12, 9.6)):
    cyl((x, y, 0), .22, .45, mat(am, .5), r2=.28, z0=True, bevel=.03); V = []; F = []
    for k in range(16):
        a = k*2.4; L = R.uniform(.7, 1.1); b = len(V)
        for j in range(7): q = j/6; rr = L*q*.75; z = .45+1.1*L*math.sin(q*2.2); w = .09*math.sin(math.pi*min(1, q*.9+.1)); s = (-math.sin(a)*w, math.cos(a)*w); V += [(x+rr*math.cos(a)-s[0], y+rr*math.sin(a)-s[1], z), (x+rr*math.cos(a)+s[0], y+rr*math.sin(a)+s[1], z)]
        F += [(b+2*j, b+2*j+1, b+2*j+3, b+2*j+2) for j in range(6)]
    mesh(V, F, leafmat('#3f9a5a', '#1f5a4a'), smooth=True)
# ---- ceiling: string lights, truss, mirror ball
SM = [emit(c, 14) for c in ('#ffd08a', pk, cy, '#ffd08a', am)]; bulbs = []
def string(a, b, sag, n):
    a, b = Vector(a), Vector(b); f = lambda t: a.lerp(b, t)-Vector((0, 0, sag*4*t*(1-t))); tube([f(i/12) for i in range(13)], .009, mat('#1a0f30'), res=1)
    for i in range(n): p = f((i+.5)/n); cyl(p-Vector((0, 0, .03)), .016, .05, mat('#1a0f30'), n=8, bevel=0); bulbs.append(sph(p-Vector((0, 0, .09)), .042, SM[i % 5], n=2))
hub = (0, 2.2, 4.75)
for k in range(12): a = 2*math.pi*k/12+.15; string(hub, (max(-12.6, min(12.6, 14*math.cos(a))), max(-9, min(11.6, 2.2+13*math.sin(a))), 4.3), .55, 17)
for k in range(5): string((-12.6+k*5, 11.6, 4.4), (-12.6+(k+1)*5, 11.6, 4.4), .35, 9)
tr = metal('#8a86a8', .4)
def truss(a, b):
    a, b = Vector(a), Vector(b); n = int((b-a).length/.5)
    for o in ((0, .12), (0, -.12), (.2, 0)): between(a+Vector((0, o[1], o[0])), b+Vector((0, o[1], o[0])), .02, tr, 8)
    for i in range(n): p, q = a.lerp(b, i/n), a.lerp(b, (i+1)/n); between(p+Vector((0, .12, 0)), q+Vector((0, 0, .2)), .01, tr, 6); between(p+Vector((0, -.12, 0)), q+Vector((0, 0, .2)), .01, tr, 6)
truss((-8, 5.6, 4.35), (8, 5.6, 4.35)); truss((-8, -1.5, 4.4), (8, -1.5, 4.4))
BALL = (.0, 3.6, 3.75); between(BALL, (0, 3.6, 5), .015, tr)
me_ball = bpy.data.meshes.new('b'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=34, v_segments=20, radius=.52); bmesh.ops.inset_individual(bm, faces=bm.faces[:], thickness=.006, depth=.006); bm.to_mesh(me_ball); bm.free()
mir = mat('#eef0ff', .06, metal=1, na=.1, bump=0)
bl = bpy.data.objects.new('ball', me_ball); bpy.data.collections['SET'].objects.link(bl); bl.location = BALL; me_ball.materials.append(mir); cyl((0, 3.6, 4.28), .08, .06, tr)
# ---- lights
PARTY = into('PARTY')
def par(p, tgt, c, e, ang=24, L=7, bs=.55):
    p = Vector(p); d = (Vector(tgt)-p).normalized(); between(p-d*.32, p, .09, mat('#1a1030', .4), 16, r2=.13); cyl(p-d*.3+Vector((0, 0, .15)), .012, .25, tr, bevel=0, n=8)
    with into('PARTY'):
        u = between(p, p+d*.012, .12, emit(c, 30), 16); spot(p+d*.05, tgt, c, e, ang+6, .5, .1); cone(p+d*.02, tgt, c, bs, L, ang, .11)
for k, (x, tx, ty, c) in enumerate(((-6.5, -4, 1, pk), (-4, .5, .5, cy), (-1.6, -2.6, 2.6, am), (1.6, 3.2, 3, vi), (4, .2, 1.2, pk), (6.5, 4.8, .5, cy))): par((x, 5.55, 4.2), (tx, ty, 0), c, 900, 20, 6.5)
for k, (x, tx, ty, c) in enumerate(((-6, -3, 5, cy), (-2.4, 1, 6, pk), (2.4, -1.5, 5.5, vi), (6, 3, 6, am))): par((x, -1.5, 4.25), (tx, ty, 0), c, 700, 24, 5.5, .28)
with into('PARTY'):
    area((-7, -3.5, 3.6), (0, 1.5, .8), pk, 520, 3); area((7.5, -3, 3.4), (0, 1.5, .8), '#38b8ff', 480, 3); area((0, -6, 4.2), (0, 2, .8), '#ffcfa0', 260, 3); area((-7.8, 9.4, 3.2), (-7.8, 11, 1.), am, 120, 3, .5); area((5.8, 9.6, 3.4), (5.8, 11, 1.), pk, 130, 4, .5)
    area((0, 4, 4.9), (0, 4, 0), vi, 420, 12, gloss=False); [area((s*11, 2, 4.4), (s*12.8, 2, 2), c, 260, 9, 1, gloss=False) for s, c in ((-1, cy), (1, pk))]; area((0, 10.4, 4.6), (0, 11.9, 2.6), vi, 330, 16, .6, gloss=False)
    sp = point((BALL[0], BALL[1]-.0, BALL[2]), '#ffe6ff', 2600, .0); sp.data.use_nodes = True; t = NT(sp.data.node_tree); e = [n for n in sp.data.node_tree.nodes if n.type == 'EMISSION'][0]
    vo = t.n('ShaderNodeTexVoronoi', {'Vector': t.n('ShaderNodeTexCoord').outputs['Normal'], 'Scale': 8.5, 'Randomness': .35}); t.set(e.inputs[1], t.math('LESS_THAN', vo.outputs[0], .11)); bl.visible_shadow = False
    spot((2.5, -1.2, 4.1), BALL, '#ffffff', 500, 14, .3); spot((-2.5, -1.2, 4.1), BALL, cy, 400, 14, .3)
with into('EMPTY'):
    spot((3.1, 1.22, 4.44), (1.6, 1.6, 0), '#ffd9a0', 2300, 62, .8, .15); cone((3.2, 1.2, 4.6), (1.6, 1.6, 0), '#ffd9a0', .22, 5, 46, .1); area((-7, -5, 4.5), (0, 3, 0), '#6a6cff', 1000, 6, gloss=False); area((0, 10, 4.6), (0, 6, 0), '#6a5aff', 700, 10, 2, gloss=False)
    cyl((3.2, 1.2, 4.75), .06, .22, mat('#1a1030'), r2=.05); cyl((3.2, 1.2, 4.62), .22, .14, mat('#1a1030'), r2=.08); sph((3.2, 1.2, 4.57), .08, emit('#ffe0a8', 40)); area((-7.8, 9.4, 3.), (-7.8, 11, 1.2), '#7a8aff', 120, 3, .5)
    # fallen balloons, cups
    for k in range(9): x, y = R.uniform(-6, 7), R.uniform(-2.2, 7); sph((x, y, .15), .16, mat((pk, cy, am, vi)[k % 4], .25, coat=.5), (1, 1, 1.1), (R.random()*3, 1.3, 0))
    for k in range(12): x, y = R.uniform(-5, 6), R.uniform(-2.5, 7); cyl((x, y, .045), .035, .11, mat((pk, cy, '#e2503f')[k % 3], .5), r2=.047, rot=(1.57, 0, R.random()*6))
# balloon bunches on the barrier (party)
with into('BALLOON'):
    for bx, by in ((-9.3, 8.1), (-2.3, 8.1), (1.2, 8.1), (9.3, 8.1), (-9.4, 2.), (9.4, 2.5)):
        for k in range(6): p = Vector((bx+R.uniform(-.38, .38), by+R.uniform(-.25, .25), R.uniform(1.9, 2.7))); sph(p, .19, mat((pk, cy, am, vi, '#ff6a3d')[k % 5], .22, coat=.6), (1, 1, 1.2)); tube([(bx, by, 1.1), (p.x*.5+bx*.5, by, 1.5), p-Vector((0, 0, .22))], .004, mat('#ffffff'), res=1)
# confetti + streamers on the floor
V = []; F = {c: [] for c in (pk, cy, am, '#fff0e0')}
for c in F:
    v = []; f = []
    for k in range(330): x, y = NP.normal(0, 3.6), NP.uniform(-5.5, 7.6); a = NP.rand()*6; s = .02+.012*NP.rand(); ca, sa = math.cos(a)*s, math.sin(a)*s; h = .004+.008*NP.rand(); b = len(v); v += [(x-ca, y-sa, h), (x+sa*.5, y-ca*.5, .003), (x+ca, y+sa, h*.6), (x-sa*.5, y+ca*.5, .003)]; f.append((b, b+1, b+2, b+3))
    mesh(v, f, mat(c, .5))
LOOK.update(exp=1.0, sat=1.12, bloom=.3, bth=.8, haze=(26, '#5a2aa8', .5, .5), shadow=(.10, .04, .2))
NOFF = {}
def rig(on):
    def f():
        for n in ('PARTY', 'BALLOON'):
            for o in bpy.data.collections[n].objects: o.hide_render = not on
        for o in bpy.data.collections['EMPTY'].objects: o.hide_render = on
        for o in NEON: o.data.materials[0].node_tree.nodes['Emission'].inputs[1].default_value = 9 if on else .12
        for m, b in zip(SM, (14, 14, 14, 14, 14)): m.node_tree.nodes['Emission'].inputs[1].default_value = b if on else .25
        for m in bpy.data.materials:
            if m.name.startswith('e') and m not in SM and not on and 'dim' not in m:
                n_ = m.node_tree.nodes['Emission'].inputs[1]
                if not n_.is_linked and n_.default_value < 20: m['dim'] = n_.default_value; n_.default_value *= .05
            elif on and 'dim' in m: m.node_tree.nodes['Emission'].inputs[1].default_value = m['dim']; del m['dim']
    return f
sky([(0, '#0a0618'), (1, '#0a0618')], .6)
LP = dict(dir=[-.55, -.8], tint=[1.04, .88, 1.05], shade=[.56, .42, .9], rim=[.35, .9, 1.], rim_side=1, ambient=.55)
LE = dict(dir=[.35, -.94], tint=[.86, .78, .92], shade=[.36, .34, .72], rim=[1., .85, .6], rim_side=1, ambient=.35)
mk = dict(you=(-.55, .6, 0), nora=(.75, .7, 0), chase=(-1.7, 1.2, 0), c4=(1.9, 1.3, 0), crowd1=(-3.1, 2.8, 0), crowd2=(-1., 3.6, 0), crowd3=(1., 3.8, 0), crowd4=(3.1, 3.0, 0))
wm = dict(mk, far1=(-4.6, 5.2, 0), far2=(3.6, 6, 0), door=(-.6, 8.6, 0), nora_exit=(-.6, 7., 0))
cam('wide', (-4.6, -6.2, 1.95), (.35, 4.4, 1.85), 25, None, None, None, LP, wm, 'party wide', rig(True))
cam('mid', (.1, -3.6, 1.38), (.1, 3, 1.38), 31, 2.8, 4.3, None, LP, mk, '3-4 people on open floor + crowd marks behind', rig(True))
cam('cu_l', (.35, -1.4, 1.42), (-.62, .7, 1.36), 45, .9, 2.2, None, dict(LP, tint=[1.05, .86, 1.0]), dict(you=mk['you'], back1=(-2.6, 4.2, 0), back2=(-3.6, 5, 0)), 'single, person at left mark', rig(True))
cam('cu_r', (-.25, -1.3, 1.42), (.82, .75, 1.36), 45, .9, 2.2, None, dict(LP, dir=[.6, -.75], rim=[1, .4, .75], rim_side=-1, tint=[.9, .92, 1.08]), dict(nora=mk['nora'], back1=(2.6, 4.6, 0), back2=(3.9, 5.6, 0)), 'single, person at right mark', rig(True))
cam('empty', (-4.6, -6.2, 1.95), (.35, 4.4, 1.85), 25, None, None, None, LE, dict(alone=(1.6, 1.6, 0), **wm), 'party over; pool of light at mark alone', rig(False), dict(exp=1.45, haze=(30, '#3a3aa0', .45, .6)))
go('rink')
