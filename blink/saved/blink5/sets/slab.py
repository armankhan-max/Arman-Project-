from lib_b import *
# sleep lab: same bed place as the girl's own room (head at left, x -2.15..0, y 2.14..3.12); observation window in the back wall. At x=30 the researchers' desk.
reset(); R = random.Random(8)
wall = mat('#2f8f95', .8, '#277e88', ns=.7, world=True); wal2 = mat('#f4e6cf', .8, '#e8d3b2', ns=.7, world=True); trim = mat('#fff4e2', .45, na=.12); oak = wood('#c98a52', '#96592f', 'x', planks=(1.6, .2), rough=.3, coat=.5, world=True); wd = wood('#d79a5c', '#a5683a', 'x', coat=.3); wz = wood('#d79a5c', '#a5683a', 'z', coat=.3); dk = mat('#2b2f5c', .4, coat=.4); wht = mat('#f6f4f0', .35, coat=.4, na=.1); steel = metal('#c3cbdc', .28); cor = mat('#ff7f5c', .4, coat=.4); gold = metal('#e6b650', .25)
H = 2.9; YB = 3.45
box((.6, .5, -.05), (7.4, 7, .1), oak, 0); box((.6, .5, H+.05), (7.4, 7, .1), trim, 0)
# back wall with the observation window x .55..2.75, z 1.0..2.15
def bw(x0, x1, z0, z1): box(((x0+x1)/2, YB+.08, (z0+z1)/2), (x1-x0, .16, z1-z0), wall, 0)
OX0, OX1, OZ0, OZ1 = .62, 3.0, 1.02, 2.2
bw(-3, OX0, 0, H); bw(OX1, 4.3, 0, H); bw(OX0, OX1, 0, OZ0); bw(OX0, OX1, OZ1, H); box((-3.05, .5, H/2), (.1, 7, H), wall, 0); box((4.25, .5, H/2), (.1, 7, H), wall, 0)
for z in (OZ0-.03, OZ1+.03): box(((OX0+OX1)/2, YB-.02, z), (OX1-OX0+.2, .2, .09), trim, .02)
for x in (OX0-.03, OX1+.03, (OX0+OX1)/2): box((x, YB-.02, (OZ0+OZ1)/2), (.08, .18, OZ1-OZ0), trim, .015)
box(((OX0+OX1)/2, YB+.05, (OZ0+OZ1)/2), (OX1-OX0, .01, OZ1-OZ0), glass('#e6fbff', .02, .16), 0)
# control room behind the glass: warm
box((1.8, 5.6, 1.5), (9, .1, 3), mat('#ffcf96', .8, '#f2b87c', ns=.8), 0); box((1.8, 4.5, .95), (2.6, .5, .05), wd, .01)
for i, x in enumerate((1.05, 1.75, 2.45)): box((x, 4.6, 1.26), (.56, .05, .38), dk, .02); box((x, 4.57, 1.26), (.50, .01, .32), emit(('#6fe8ff', '#ffe08a', '#8affc0')[i], 1.6), 0)
area((1.8, 4.9, 2.8), (1.8, 4.6, .8), '#ffd9a0', 130, 4, 1, gloss=False); [box((.9+i*.34, 5.5, 2.2), (.28, .2, .36+.1*(i % 3)), mat(('#e8593a', '#3f8a94', '#f0b04a', '#8a6fd0')[i % 4], .6), .01) for i in range(12)]
# wainscot + rail
box((.6, YB-.01, .45), (7.2, .03, .9), wz, .0); [box((-2.7+i*.62, YB-.035, .47), (.5, .03, .72), wd, .015) for i in range(12)]; box((.6, YB-.05, .93), (7.2, .09, .07), trim, .02); box((.6, YB-.04, .07), (7.2, .06, .14), trim, .01)
# round acoustic panels / moon art above the bed
for x, z, r, c in ((-2.35, 1.75, .30, '#f0b04a'), (-1.72, 2.2, .22, '#ff8f6a'), (-.1, 2.28, .20, '#ffd98a')): cyl((x, YB-.03, z), r, .07, fabric(c), rot=(1.57, 0, 0), bevel=.03)
cyl((-1.0, YB-.03, 1.9), .36, .07, fabric('#fff0c8'), rot=(1.57, 0, 0), bevel=.03); cyl((-.84, YB-.06, 1.97), .29, .06, fabric('#2f8f95', '#277e88'), rot=(1.57, 0, 0), bevel=.03)
# ---- bed
bx0, bx1, by0, by1 = -2.15, -.02, 2.14, 3.12; cx, cy = (bx0+bx1)/2, (by0+by1)/2
box((cx, cy, .24), (bx1-bx0, .98, .16), wht, .03); [cyl((x, y, .09), .07, .05, dk, rot=(1.57, 0, 0)) for x in (bx0+.14, bx1-.14) for y in (by0+.06, by1-.06)]; [cyl((x, y, .1), .025, .1, steel, z0=True) for x in (bx0+.14, bx1-.14) for y in (by0+.1, by1-.1)]
box((bx0, cy, .58), (.07, 1.04, .86), wz, .05, seg=4); box((bx1+.02, cy, .42), (.06, 1.02, .46), wz, .04, seg=4)
box((cx, cy, .42), (bx1-bx0-.08, .95, .2), fabric('#fffaf2', '#efe6dc'), .06, seg=4); cushion((bx0+.33, cy, .60), (.50, .78, .20), fabric('#ffffff', '#e9eefc'), (0, -.25, 0), .5, 3)
with into('QUILT'):
    V = []; nx, ny = 60, 46
    for j in range(ny+1):
        for i in range(nx+1):
            u, v = i/nx, j/ny; x = -1.36+u*1.40; t = v; b = .15*math.exp(-((.5-max(0, (t-.34)/.66))/.27)**2)*min(1, .55+.6*min(1, u*5))*(1-.35*u); n = mnoise.noise(Vector((x*4, t*5, 2)))
            if t < .34: k = t/.34; y = by0-.06-.022*math.sin(x*17)*(1-k); z = .20+.34*k
            else: k = (t-.34)/.66; y = by0-.05+k*1.03; z = .55+b*(1 if k < .97 else .6)+.022*n-.02*(1-min(1, k*9))**2
            z -= .16*max(0, (u-.93)/.07)**2*(1 if t >= .34 else k); V.append((x-.04*(1-v)*n, y, z))
    F = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; o = mesh(V, F, fabric('#ffb057', '#f09a3e', pattern='gingham', psize=.16, pcol='#ffd79a'), smooth=True); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .03
    V2 = [(x-.0 if 0 else -1.40+(i % 9)/8*.17, y-.012, z+.024) for i, (x, y, z) in enumerate([V[j*(nx+1)+min(3, q//2)] for j in range(3, ny+1) for q in range(9)])]; F2 = [(j*9+i, j*9+i+1, (j+1)*9+i+1, (j+1)*9+i) for j in range(ny-3) for i in range(8)]; o = mesh(V2, F2, fabric('#fff6e6'), smooth=True); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .03
# ---- the pulsing lamp: a round head on a jointed arm above the pillow
with into('LMP'):
    cyl((-2.55, 3.15, 0), .22, .06, wht, z0=True, bevel=.02); cyl((-2.55, 3.15, .06), .03, 1.95, steel, z0=True); sph((-2.55, 3.15, 2.03), .055, cor); between((-2.55, 3.15, 2.03), (-2.02, 2.86, 2.10), .022, steel); sph((-2.02, 2.86, 2.10), .05, cor); between((-2.02, 2.86, 2.10), (-1.42, 2.60, 1.92), .022, steel)
    lathe((-1.30, 2.56, 1.74), [(0, .17), (.07, .17), (.10, .12), (.27, .06), (.30, 0), (.27, -.015)], wht, rot=(0, .28, 0)); lathe((-1.30, 2.56, 1.735), [(0, -.005), (.26, -.005)], emit('#fff0c0', 5), rot=(0, .28, 0)); tube([(-1.30+.285*math.cos(a), 2.56+.285*math.sin(a), 1.74-.28*.285*math.cos(a)) for a in np.linspace(0, math.tau, 30)[:-1]], .016, cor, True)
# ---- monitors on a trolley (screens are drawn live)
with into('TRO'):
    box((.34, 2.95, .80), (.62, .46, .05), wht, .02); box((.34, 2.95, .35), (.58, .42, .04), wht, .02); [between((.34+a*.27, 2.95+b*.19, .08), (.34+a*.27, 2.95+b*.19, .82), .018, steel) for a in (-1, 1) for b in (-1, 1)]; [cyl((.34+a*.27, 2.95+b*.19, .05), .05, .03, dk, rot=(1.57, 0, 0)) for a in (-1, 1) for b in (-1, 1)]
    box((.34, 3.02, .86), (.24, .18, .04), dk, .01); box((.34, 3.04, .96), (.06, .05, .2), dk, .01); box((.34, 3.0, 1.30), (.74, .06, .50), wht, .03, seg=3); box((.34, 2.965, 1.30), (.66, .012, .42), mat('#151a42', .15, coat=.8), .004)
    box((.34, 2.95, .44), (.44, .32, .14), cor, .03); [sph((.2+.09*i, 2.785, .44), .018, emit(c, 3)) for i, c in enumerate(('#7fffb0', '#ffe070', '#7fd0ff'))]
# plant, stool, rug
lathe((3.55, 2.9, 0), [(0, 0), (.2, 0), (.26, .42), (.23, .42), (0, .36)], cor)
for i in range(13): a = i*2.4; h = .7+.5*((i*7) % 5)/5; p0 = Vector((3.55, 2.9, .4)); p2 = p0+Vector((.5*math.cos(a), .5*math.sin(a)*.7, h)); tube([p0, p0.lerp(p2, .5)+Vector((0, 0, .18)), p2], .012, mat('#3f9a62', .5)); sph(p2, .17, leafmat('#4fa862', '#2f7a52'), (1, .18, .55), (0, -.5, a))
lathe((.5, 1.0, 0), [(0, .012), (1.35, .012), (1.35, 0)], fabric('#ffd08a', '#f0b866')); lathe((.5, 1.0, 0), [(.95, .014), (.95, .018), (1.08, .018), (1.08, .014)], fabric('#fff3dc')); 
# ---- lights
with into('INL'):
    area((-.2, -2.2, 2.4), (-.4, 2.4, .8), '#cfe6ff', 130, 4, 2, gloss=False); area((.3, 1.2, 2.84), (.3, 1.6, 0), '#dff2ff', 75, 4, 3, gloss=False); spot((-1.30, 2.56, 1.70), (-1.45, 2.58, .6), '#ffe6a8', 75, 95, .8, .25); area((3.9, 1.5, 1.9), (0, 2.6, .8), '#ffc890', 60, 1.4, 1.4, gloss=False)
# ================= researchers' office, x=30
O = 30.
with into('OFF'):
    box((O, .5, -.05), (7, 7, .1), oak, 0); box((O, 3.5, 1.5), (7, .1, 3.2), wal2, 0); box((O-3.1, .5, 1.5), (.1, 7, 3.2), wal2, 0); box((O+3.1, .5, 1.5), (.1, 7, 3.2), wall, 0); box((O, .5, 3.0), (7, 7, .1), trim, 0)
    box((O, 3.43, .45), (6.2, .06, .9), wz, .0); box((O, 3.40, .93), (6.2, .12, .07), trim, .02)
    # brain poster, charts, shelf of books
    box((O-1.55, 3.42, 1.85), (1.0, .04, 1.1), trim, .015); box((O-1.55, 3.39, 1.85), (.9, .02, 1.0), mat('#dff4f2', .8), 0)
    bp = mat('#ff9fb0', .6, '#f07f98', ns=6); [sph((O-1.55+x, 3.37, 1.93+z), r, bp, (1, .12, 1), bump=.10, freq=3, seed=i) for i, (x, z, r) in enumerate(((-.14, .04, .2), (.1, .08, .22), (.2, -.06, .15), (-.02, -.1, .17)))]; box((O-1.50, 3.37, 1.62), (.09, .03, .2), bp, .02)
    for j, z in enumerate((1.45, 1.95, 2.42)): box((O+1.35, 3.26, z), (1.9, .30, .04), wd, .01)
    for j, z in enumerate((1.47, 1.97)):
        x = O+.45
        while x < O+2.15:
            w = R.uniform(.05, .10); hh = R.uniform(.26, .38); box((x+w/2, 3.26, z+hh/2), (w*.92, .22, hh), mat(R.choice(['#e8593a', '#3f8a94', '#f0b04a', '#8a6fd0', '#f4e6cf', '#4f6fd0']), .6), .006); x += w
            if R.random() < .12: sph((x+.12, 3.24, z+.11), .11, mat(R.choice(['#ff8f6a', '#5fc0b0']), .3, coat=.7)); x += .28
    lathe((O+2.0, 3.24, 2.44), [(0, 0), (.08, 0), (.11, .16), (0, .14)], cor); bush((O+2.0, 3.24, 2.68), .18, 4, '#6fae4a', '#2f7a44', leaf=.07, dens=900)
    cyl((O+.05, 3.42, 2.25), .22, .06, cor, rot=(1.57, 0, 0), bevel=.02); cyl((O+.05, 3.39, 2.25), .19, .05, trim, rot=(1.57, 0, 0), bevel=.005); between((O+.05, 3.355, 2.25), (O+.05, 3.355, 2.38), .010, dk); between((O+.05, 3.355, 2.25), (O+.14, 3.355, 2.22), .010, dk)
    with into('ODK'):
        box((O, 1.05, .74), (2.6, .86, .06), wd, .02, seg=3); box((O, .68, .40), (2.4, .05, .62), wz, .01); [box((O+g*1.2, 1.05, .36), (.07, .78, .72), wz, .01) for g in (-1, 1)]; [box((O-.8+i*.8, .648, .40), (.70, .02, .50), wd, .015) for i in range(3)]
        box((O+.98, 1.0, .785), (.34, .24, .03), mat('#3f8a94', .5), .005, rot=(0, 0, .15)); box((O+.97, 1.0, .815), (.32, .22, .03), mat('#f0b04a', .5), .005, rot=(0, 0, -.1)); lathe((O-1.0, .95, .77), [(0, 0), (.05, 0), (.055, .11), (.048, .11), (.042, .02), (0, .02)], cor); lathe((O+.60, .86, .77), [(0, 0), (.05, 0), (.055, .11), (.048, .11), (.042, .02), (0, .02)], mat('#5fc0b0', .4, coat=.5))
        cyl((O-1.05, 1.28, .77), .09, .02, gold, z0=True); tube([(O-1.05, 1.28, .78), (O-1.05, 1.30, 1.05), (O-.95, 1.24, 1.24), (O-.84, 1.16, 1.22)], .011, gold); lathe((O-.82, 1.14, 1.12), [(.03, .12), (.05, .11), (.11, 0)], mat('#2f8f95', .3, coat=.6)); sph((O-.82, 1.14, 1.14), .035, emit('#ffe0a0', 8))
    area((O, -2.4, 2.5), (O, 1.5, 1.), '#fff0dc', 190, 4, 2, gloss=False); area((O, 1.2, 2.9), (O, 1.4, 0), '#ffe9cc', 90, 4, 3, gloss=False); spot((O-.82, 1.14, 1.16), (O-.8, 1.0, .7), '#ffd08a', 20, 110, .7, .1)
LOOK.update(exp=.9, sat=1.14, haze=(50, '#bfe0e8', .15, .6), bloom=.2, shadow=(.10, .10, .28))
L = dict(dir=[.15, -.95], tint=[.98, 1.0, 1.02], shade=[.60, .62, .86], rim=[1, .82, .55], rim_side=1, ambient=.6); L2 = dict(dir=[-.3, -.9], tint=[1.05, 1.0, .95], shade=[.76, .66, .84], rim=[1, .9, .7], rim_side=-1, ambient=.72)
mk = dict(hip=(-1.16, 2.62, .70), lamp=(-1.3, 2.56, 1.735), doc=(.95, 2.3, 0), scr=(.34, 2.958, 1.30))
def hid(*h):
    def f():
        for k in ('OFF', 'ODK', 'INL', 'TRO'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('wide', (.25, -1.75, 1.5), (-.02, 2.6, 1.06), 27, None, None, {'fg': ['QUILT']}, L, mk, 'the lab', hid('OFF', 'ODK'))
cam('side', (-1.00, .25, 1.48), (-1.10, 2.65, .98), 31, None, None, {'fg': ['QUILT']}, L, mk, 'the bed from the side', hid('OFF', 'ODK'))
cam('cu', (-1.15, .9, 1.45), (-1.35, 2.7, .98), 34, 1.2, 1.9, {'fg': ['QUILT']}, L, mk, 'close on the pillow', hid('OFF', 'ODK'))
cam('doc', (.35, .7, 1.52), (1.05, 3.2, 1.45), 34, 1.0, 1.6, None, L, dict(mk, doc=(.95, 2.3, 0)), 'doctor in front of the window', hid('OFF', 'ODK', 'TRO'))
cam('off', (O+.05, -1.55, 1.45), (O, 2.2, 1.12), 31, None, None, {'fg': ['ODK']}, L2, dict(a=(O-.5, 1.85, 0), b=(O+.45, 1.85, 0)), 'the desk', hid('INL'))
go('slab')
