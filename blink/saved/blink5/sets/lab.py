from lib_b import *
reset(); R = random.Random(71)
wl = mat('#d9c7a4', .85, '#c4ae88', ns=.7, bump=.25, bs=16, world=True); trim = mat('#efe2c6', .5); dk = mat('#33304a', .5); blk = mat('#24243a', .4, coat=.3); st = metal('#8f96a8', .35); wd = wood('#b9783f', '#7d4722', 'x'); lam = wood('#a8683a', '#7a4526', 'x', .7, .4, .15, .3); org = fabric('#d9763a', '#b0552a'); tealf = fabric('#3f8f8a', '#2c6a6a')
def cpt(t):
    v = t.pos(); a = t.noise(v, 160, 2, .7); return dict(col=t.mix(t.ramp(t.noise(v, 1.1, 5), [(.35, 0.), (.7, 1.)]), t.mix(a, '#7a7f9a', '#565b7a'), '#50557a'), rough=1, bump=a, bstr=.8, bdist=.006, sheen=.3)
box((0, 1.5, -.05), (8, 8, .1), custom(cpt), 0); H = 2.75
box((0, 4.1, H/2), (7.4, .2, H), wl, 0); box((-3.6, 1, H/2), (.2, 7, H), wl, 0); box((3.6, 1, H/2), (.2, 7, H), wl, 0)
def ct(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]; br = t.n('ShaderNodeTexBrick', {'Vector': v, 'Scale': 1., 'Mortar Size': .012, 'Brick Width': .6, 'Row Height': .6}); br.offset = 0; return dict(col=t.mix(br.outputs[1], t.mix(t.math('LESS_THAN', t.n('ShaderNodeTexVoronoi', {'Vector': v, 'Scale': 45.}).outputs[0], .16), '#f0e6d0', '#a89c88'), '#b5aa96'), rough=.95)
box((0, 1, H+.05), (7.4, 7, .1), custom(ct), 0); box((0, 3.97, .07), (7.2, .06, .14), wd, .01); [box((s*3.47, 1, .07), (.06, 7, .14), wood(axis='y'), .01) for s in (-1, 1)]; box((0, 3.98, .98), (7.2, .05, .08), wd, .01)
for x in (-1.5, 1.5): box((x, 1.6, H-.02), (.58, 1.18, .06), trim, .01); box((x, 1.6, H-.045), (.5, 1.1, .03), emit('#fff0cf', 7), 0)
# one-way mirror
box((-.1, 3.97, 1.62), (2.5, .08, 1.2), wd, .015); box((-.1, 3.92, 1.62), (2.32, .03, 1.02), mat('#5a6a86', .04, '#46557a', ns=.5, metal=.9, bump=0, coat=1), 0)
# window with venetian blinds, left wall
box((-3.48, 2.0, 1.65), (.08, 1.7, 1.4), trim, .015); box((-3.44, 2., 1.65), (.03, 1.55, 1.25), emit('#ffe9c0', 3.2, 2.2), 0); [box((-3.39, 2., 1.06+k*.063), (.05, 1.56, .006), mat('#f7ead0', .5), 0, rot=(0, .6, 0)) for k in range(20)]; box((-3.4, 2., 2.32), (.08, 1.62, .07), trim, .01); [between((-3.36, 2+s*.55, 1.05), (-3.36, 2+s*.55, 2.3), .004, trim, 5) for s in (-1, 1)]
# door right on back wall
box((2.55, 3.96, 1.04), (1.02, .1, 2.12), trim, .015); box((2.55, 3.91, 1.02), (.86, .06, 2.02), lam, .01); sph((2.22, 3.84, 1.), .035, metal('#d8a850')); box((2.55, 3.87, 1.62), (.2, .02, .45), mat('#8fb0b8', .1, coat=1), .004)
cyl((1.62, 3.96, 2.2), .19, .06, blk, rot=(1.57, 0, 0), bevel=.02); cyl((1.62, 3.925, 2.2), .165, .03, trim, rot=(1.57, 0, 0)); between((1.62, 3.9, 2.2), (1.62, 3.9, 2.32), .008, dk); between((1.62, 3.9, 2.2), (1.7, 3.9, 2.17), .009, dk); [box((1.62+.14*math.cos(a), 3.905, 2.2+.14*math.sin(a)), (.012, .01, .012), dk, 0) for a in np.arange(12)*.5236]
# chart-like poster: two profile heads facing each other (no text) & colour swatches
box((-2.35, 3.97, 1.65), (.95, .03, 1.2), wd, .01); box((-2.35, 3.95, 1.65), (.87, .02, 1.12), mat('#f2e2bc', .8), 0); [(sph((-2.35+s*.2, 3.94, 1.8), .14, mat(c), (1, .04, 1.1)), box((-2.35+s*.2, 3.94, 1.55), (.12, .01, .2), mat(c), .0), prism([(0, 0), (s*-.07, -.05), (0, -.09)], .008, mat(c), (-2.35+s*.075, 3.945, 1.83), (1.57, 0, 0), 0)) for s, c in ((-1, '#d9763a'), (1, '#3f8f8a'))]; [sph((-2.35+(k-1)*.07, 3.94, 1.98+.03*(k % 2)), .02, mat('#46557a'), (1, .1, 1), n=2) for k in range(3)]; [box((-2.62+k*.135, 3.94, 1.22), (.1, .01, .08+.04*(k % 3)), mat(('#d9763a', '#f0b545', '#3f8f8a', '#7a5f9a', '#c9452f')[k]), 0) for k in range(5)]
# two chairs facing each other
def chair(x, y, rz, f):
    with grab() as g:
        cushion((0, 0, .46), (.52, .5, .1), f, puff=.12); cushion((0, .27, .82), (.5, .08, .42), f, rot=(-.14, 0, 0), puff=.15)
        for s in (-1, 1): tube([(s*.27, -.24, .01), (s*.27, -.2, .62), (s*.27, .14, .66), (s*.27, .24, .6)], .014, st); tube([(s*.23, .3, .95), (s*.23, .24, .44), (s*.25, .3, .01)], .014, st); box((s*.27, -.03, .665), (.05, .32, .03), lam, .012); tube([(s*.24, -.22, .42), (s*.24, .24, .42)], .012, st)
    g.move((x, y, 0), rz)
CY = 1.75; chair(-1.02, CY, math.pi/2+.25, org); chair(1.02, CY, -math.pi/2-.25, tealf)
# low table between w/ tissue box, water glasses, mic, recorder
box((0, 2.25, .42), (.7, .5, .04), lam, .012); [between((s*.3, 2.25+q*.2, 0), (s*.3, 2.25+q*.2, .41), .014, st) for s in (-1, 1) for q in (-1, 1)]; [cyl((s*.2, 2.3, .44), .032, .11, glass(), z0=True) for s in (-1, 1)]; [cyl((s*.2, 2.3, .445), .029, .06, mat('#a8d8e0', .05), z0=True) for s in (-1, 1)]; box((0, 2.2, .475), (.24, .15, .06), blk, .01); [cyl((-.05+k*.1, 2.19, .506), .024, .008, trim, z0=True) for k in range(2)]; [box((-.08+k*.04, 2.13, .51), (.025, .02, .012), mat('#d8322a' if k == 0 else '#c2c6d0'), .002) for k in range(5)]; box((.02, 2.4, .49), (.2, .11, .1), mat('#6fb0c0'), .01); cushion((.02, 2.4, .57), (.1, .03, .08), trim, puff=.3); cyl((-.0, 2.09, .45), .03, .02, blk, z0=True); between((0, 2.09, .45), (0, 2.09, .58), .005, st); sph((0, 2.09, .6), .022, blk)
# AV cart with CRT & VCR on the right back, plant, bookcase left back, file cabinet
box((-3.05, 3.62, .62), (.62, .55, 1.24), mat('#8a94a0', .45, '#6f7888', metal=.3), .012); [(box((-3.05, 3.335, .22+k*.4), (.56, .02, .36), mat('#97a1ad', .45, metal=.3), .008), box((-3.05, 3.32, .3+k*.4), (.16, .02, .03), st, .005)) for k in range(3)]; [box((-3.05, 3.6, 1.265+k*.045), (.4-.03*k, .28, .042), mat(('#c9452f', '#f0b545', '#3f8f8a')[k]), .004, rot=(0, 0, .1*k)) for k in range(3)]
for z in (.15, .55, .92): box((3.12, 2.5, z), (.62, .8, .03), blk, .006)
[between((3.12+a*.29, 2.5+b*.37, .05), (3.12+a*.29, 2.5+b*.37, .95), .014, st) for a in (-1, 1) for b in (-1, 1)]; box((3.14, 2.5, 1.2), (.5, .62, .52), mat('#3a3a50', .45, coat=.2), .05, seg=4); box((2.875, 2.45, 1.21), (.03, .46, .4), emit('#6fa8c8', 1.4), .03); box((3.1, 2.5, .62), (.45, .5, .1), blk, .01); box((2.87, 2.42, .63), (.01, .2, .03), mat('#101020'), 0); box((2.87, 2.62, .63), (.012, .07, .025), emit('#48e08a', 3), 0); [box((3.1, 2.3+k*.045, .28), (.2, .035, .22), blk if k % 2 else mat('#4a4a66'), .003) for k in range(9)]
def plant(x, y, s, seed):
    r = random.Random(seed); cyl((x, y, 0), .16*s, .34*s, mat('#c9693f', .7), r2=.21*s, z0=True, bevel=.02); V = []; F = []
    for k in range(17):
        a = k*2.4; L = r.uniform(.6, 1.)*s; h = r.uniform(.7, 1.4)*s; b = len(V)
        for j in range(8): q = j/7; rr = L*.5*q; z = .3*s+h*math.sin(q*1.8); w = .09*s*math.sin(math.pi*min(1, max(0, q*1.15-.15))**.8)+.006; sx, sy = -math.sin(a)*w, math.cos(a)*w; V += [(x+rr*math.cos(a)-sx, y+rr*math.sin(a)-sy, z+.02), (x+rr*math.cos(a)+sx, y+rr*math.sin(a)+sy, z)]
        F += [(b+2*j, b+2*j+1, b+2*j+3, b+2*j+2) for j in range(7)]
    mesh(V, F, leafmat('#6f9f52', '#3a6a4a'), smooth=True)
plant(1.55, 3.5, .95, 2)
# cable on the floor
tube([(.35, -.9, .012), (.9, -.2, .012), (1.9, .4, .012), (2.6, 1.6, .012), (3.1, 2.1, .012)], .009, blk)
# ---- camcorder on tripod FG (seen from behind, pointing +y)
with into('FG'):
    cx, cy, cz = .62, -.95, 1.13
    with grab() as g:
        box((0, 0, 0), (.13, .36, .15), blk, .02, seg=3); box((.0, -.03, .1), (.1, .22, .06), blk, .015); box((-.075, .02, 0), (.02, .24, .1), mat('#4a4a62', .4), .008); cyl((0, .24, .005), .055, .14, blk, rot=(1.57, 0, 0), bevel=.01); cyl((0, .33, .005), .068, .05, mat('#3a3a52', .4), rot=(1.57, 0, 0)); cyl((-.0, -.17, .125), .028, .14, blk, rot=(1.57+.25, 0, 0)); cyl((0, -.25, .143), .038, .05, mat('#1a1a2a', .9), rot=(1.57+.25, 0, 0)); cushion((.085, 0, 0), (.035, .2, .1), fabric('#3a3a50'), puff=.2)
        tube([(0, .1, .14), (0, .08, .19), (0, -.08, .19), (0, -.1, .14)], .012, blk); cyl((.0, .2, .125), .018, .12, mat('#5a5a72', .8, bump=1, bs=200), rot=(1.57, 0, 0)); sph((-.045, -.182, .03), .009, emit('#ff3a2a', 14), n=2); box((.02, -.183, .0), (.07, .008, .05), mat('#5a5a76', .3), .004); [cyl((.045-k*.022, -.185, -.045), .006, .006, trim, rot=(1.57, 0, 0), n=10) for k in range(4)]
    g.move((cx, cy, cz), .06)
    cyl((cx, cy, cz-.1), .045, .05, st); box((cx, cy, cz-.082), (.1, .12, .015), blk, .004); between((cx, cy, cz-.45), (cx, cy, cz-.1), .018, st); between((cx+.03, cy-.05, cz-.12), (cx+.12, cy-.38, cz-.2), .008, st); between((cx+.12, cy-.38, cz-.2), (cx+.15, cy-.46, cz-.22), .015, blk)
    for a in (.4, 2.5, 4.6): e = (cx+.42*math.cos(a), cy+.42*math.sin(a), .01); m_ = (cx+.2*math.cos(a), cy+.2*math.sin(a), .42); between((cx+.03*math.cos(a), cy+.03*math.sin(a), cz-.3), m_, .016, blk); between(m_, e, .011, st); sph(e, .02, blk); between((cx, cy, cz-.55), m_, .007, st)
    cyl((cx, cy, cz-.33), .04, .06, blk)
# ---- light
area((-3.3, 2., 1.7), (0, 1.8, .7), '#ffdca4', 170, 1.6, 1.2); spot((-3.3, 1.2, 2.4), (.6, 1.6, 0), '#ffcf8a', 260, 55, .5, .15); area((0, 1.4, 2.6), (0, 1.7, 0), '#fff0d4', 120, 3.6, 2.4, gloss=False); area((.5, -1.8, 2.3), (0, 2, .9), '#c4d4ff', 45, 1.6); area((0, 3.4, 2.65), (0, 4, 1.2), '#ffd9a0', 24, 5, .4)
sky([(0, '#8a8fa8'), (1, '#8a8fa8')], .35)
LOOK.update(exp=.92, sat=1.05, haze=(30, '#ffe0b0', .3, .6), bloom=.18)
L = dict(dir=[-.75, -.6], tint=[1.03, .98, .9], shade=[.62, .56, .74], rim=[1, .88, .62], rim_side=-1, ambient=.6)
cam('wide', (.12, -2.15, 1.42), (.02, 2.2, 1.0), 29, 4, 3.9, {'fg': ['FG']}, L, dict(left_seat=(-1.0, CY, .5), right_seat=(1.0, CY, .5), stand=(0, 3.1, 0)), 'two strangers sit facing each other (turned a little to camera); camcorder on tripod = fg')
go('lab')
