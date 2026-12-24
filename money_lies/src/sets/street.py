from lib_b import *
reset(); R = random.Random(51)
# street runs along x. sidewalk far side y 0..3, shops at y>=3 ; road y -7..0 ; near sidewalk y<-7
BR = bricks('#b5563c', '#8f3f34', '#c9a88c', 'xz', .24, .08, .008, .8, .5, .5, .5, 0, True, .3); BR2 = bricks('#d9a26a', '#b8824e', '#e2c9a2', 'xz', .24, .08, .008, .8, .5); BR3 = bricks('#7f95a8', '#667a90', '#b8c4cc', 'xz', .24, .08, .008, .8, .5)
trim = mat('#fff0d8', .5, na=.3); dk = mat('#3a3550', .5); grn = mat('#2f7f6f', .4, '#215c58', ns=2, speck=.35, coat=.3); red = mat('#c9452f', .4, '#94302a', ns=2, speck=.3, coat=.3); blu = mat('#3f78b0', .4, '#2c5688', ns=2, speck=.3, coat=.3); mus = mat('#e8a83a', .45, coat=.3); st = metal('#8f96a8', .35); wd = wood('#c98a50', '#8f5531', 'x'); brass = metal('#d8a850', .3)
def asph(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]; n = t.ramp(t.noise(v, .6, 5, .6), [(.3, 0.), (.7, 1.)]); g = t.noise(v, 70, 2, .6); c = t.mix(n, '#5f6072', '#474a60'); c = t.mix(t.math('MULTIPLY', g, .5), c, '#33344a')
    cr = t.n('ShaderNodeTexVoronoi', {'Vector': t.n('ShaderNodeVectorMath', {0: v, 1: t.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': 1.5}).outputs[1]}).outputs[0], 'Scale': .45}, feature='DISTANCE_TO_EDGE').outputs[0]; c = t.mix(t.math('MULTIPLY', t.math('LESS_THAN', cr, .008), .7), c, '#25263a')
    ln = t.math('MULTIPLY', t.math('LESS_THAN', t.math('ABSOLUTE', t.math('ADD', y, 3.6)), .06), t.math('GREATER_THAN', t.math('PINGPONG', x, 1.5), .6)); zx = t.math('MULTIPLY', t.math('LESS_THAN', t.math('ABSOLUTE', t.math('SUBTRACT', x, 7.2)), 1.3), t.math('MULTIPLY', t.math('GREATER_THAN', t.math('PINGPONG', y, .5), .24), t.math('LESS_THAN', t.math('ABSOLUTE', t.math('ADD', y, 3.6)), 3.3)))
    w = t.ramp(t.noise(v, 7, 4, .7), [(.3, .45), (.6, .95)]); c = t.mix(t.math('MULTIPLY', ln, w), c, '#f7d06a'); c = t.mix(t.math('MULTIPLY', zx, w), c, '#fff3e0'); return dict(col=c, rough=t.math('SUBTRACT', .85, t.math('MULTIPLY', n, .3)), bump=g, bstr=.5, bdist=.008)
box((0, -3.6, -.17), (120, 7.4, .1), custom(asph), 0)
pav = bricks('#cdbfae', '#b8a898', '#8a7c78', 'xy', .8, .8, .012, .75, .5, .5, .4); curb = mat('#b8b0b0', .7, '#8f8a96', bump=.4, speck=.3)
box((0, 6.9, -.06), (120, 13.6, .12), pav, 0); box((0, .06, -.07), (120, .2, .18), curb, .02); box((0, -10.6, -.06), (120, 6.6, .12), pav, 0); box((0, -7.35, -.07), (120, .2, .18), curb, .02)
GLOW = {}
def lit(c, day, night):
    m = emit(c, day); mm = m.copy(); GLOW[mm.name] = (mm, day, night); return mm
WIN = [lit('#ffc26a', .25, 3.4), lit('#ffd79a', .2, 2.6)]; WOFF = mat('#3a5070', .08, coat=1, na=.4); SHOPL = lit('#ffc67a', .6, 1.7)
def window(x, y, z, w, h, on, box_=True, seed=0):
    box((x, y-.03, z), (w+.18, .1, h+.18), trim, .015); box((x, y-.06, z), (w, .08, h), WIN[seed % 2] if on else WOFF, 0); box((x, y-.105, z), (.05, .03, h), trim, 0); box((x, y-.105, z+h*.12), (w, .03, .05), trim, 0); box((x, y-.12, z-h/2-.1), (w+.34, .26, .07), trim, .012)
    r = random.Random(seed)
    if on: [mesh([(x+s*w/2, y-.102, z+h/2), (x+s*w*.18, y-.102, z+h/2), (x+s*w*.4, y-.102, z-h/2), (x+s*w/2, y-.102, z-h/2)], [(0, 1, 2, 3)], fabric('#f0c08a')) for s in (-1, 1)]
    if box_: box((x, y-.24, z-h/2-.02), (w+.1, .2, .16), wd, .01); [bush((x-w/2+.12+k*w/4.2, y-.24, z-h/2+.02), .1, k+seed, *(('#5f9a45', '#3a6f3a')), n=3, leaf=.05, dens=900) for k in range(4)]; [sph((x-w/2+r.random()*w, y-.3+r.uniform(-.05, .05), z-h/2+.17+r.uniform(-.03, .06)), .035, mat(r.choice(('#e2503f', '#ffb52e', '#fff0d8', '#e98fb0')), .7), bump=.3, n=2) for k in range(9)]
def cornice(x0, x1, y, z, c=trim): box(((x0+x1)/2, y-.12, z), (x1-x0+.2, .4, .16), c, .03); box(((x0+x1)/2, y-.06, z-.18), (x1-x0+.1, .25, .12), c, .02); [box((x, y-.1, z-.3), (.1, .22, .2), c, .02) for x in np.arange(x0+.3, x1-.1, .62)]
def awning(x0, x1, y, z, c1, c2, d=1.1, n=None):
    n = n or int((x1-x0)/.28); w = (x1-x0)/n
    for k in range(n):
        m = fabric(c1 if k % 2 else c2, plane='xz'); a, b = x0+k*w, x0+(k+1)*w; mesh([(a, y, z), (b, y, z), (b, y-d, z-.5), (a, y-d, z-.5)], [(0, 1, 2, 3)], m); mesh([(a, y-d, z-.5), (b, y-d, z-.5), (b, y-d-.01, z-.68), ((a+b)/2, y-d-.01, z-.75), (a, y-d-.01, z-.68)], [(0, 1, 2, 3, 4)], m)
    [between((x, y, z-.5), (x, y-d, z-.5), .015, st) for x in (x0+.03, x1-.03)]
def body(x0, x1, h, m, d=8): box(((x0+x1)/2, 3+d/2, h/2), (x1-x0, d, h), m, .01)
Y = 3.0
def shopwin(x0, x1, z0, z1, fm, inside):
    """display window with recess"""
    cbox((x0-.1, Y-.12, z0-.1), (x1+.1, Y+.0, z0), fm, .012); cbox((x0-.1, Y-.12, z1), (x1+.1, Y, z1+.1), fm, .012); [cbox((x-.05, Y-.12, z0), (x+.05, Y, z1), fm, .012) for x in (x0-.05, x1+.05)]
    cbox((x0, Y-.02, z0), (x1, Y-.01, z1), SHOPL, 0); box(((x0+x1)/2, Y-.09, (z0+z1)/2), (x1-x0, .01, z1-z0), glass(alpha=.12), 0)
    inside()
# ============ POP'S SHOP x -3.4..3.4
body(-3.4, 3.4, 7.0, BR); cornice(-3.5, 3.5, Y, 7.0, grn)
cbox((-3.3, Y-.14, 0), (3.3, Y, .55), grn, .01); [cbox((x-.14, Y-.18, 0), (x+.14, Y, 3.25), grn, .015) for x in (-3.25, .15, 1.65, 3.25)]; cbox((-3.4, Y-.24, 2.75), (3.4, Y, 3.4), grn, .02); cbox((-3.45, Y-.34, 3.38), (3.45, Y, 3.5), trim, .015); cbox((-3.2, Y-.26, 2.85), (3.2, Y-.22, 3.3), mat('#e8a83a', .5, '#c9822c', speck=.3), .01)
# picture icons on the sign board: gear, clock, radio, wrench, bulb (no letters)
sg = mat('#2b3a5a', .5)
def gear(x, z, r, y=Y-.29):
    p = []
    for i in range(40): a = i*2*math.pi/40; q = r if (i//2) % 2 else r*.78; p.append((x+q*math.cos(a), z+q*math.sin(a)))
    prism(p, .03, sg, (0, y+.015, 0), (math.pi/2, 0, 0), .004); cyl((x, y-.02, z), r*.3, .03, mus, rot=(1.57, 0, 0))
gear(-2.5, 3.075, .18); gear(2.5, 3.075, .18); cyl((-1.25, Y-.28, 3.075), .17, .04, sg, rot=(1.57, 0, 0)); cyl((-1.25, Y-.305, 3.075), .135, .02, trim, rot=(1.57, 0, 0)); between((-1.25, Y-.32, 3.075), (-1.25, Y-.32, 3.17), .009, sg); between((-1.25, Y-.32, 3.075), (-1.19, Y-.32, 3.05), .01, sg)
box((1.25, Y-.28, 3.06), (.42, .04, .24), sg, .03); cyl((1.15, Y-.305, 3.06), .075, .02, trim, rot=(1.57, 0, 0)); box((1.34, Y-.305, 3.1), (.14, .02, .05), trim, .005); between((1.4, Y-.28, 3.17), (1.52, Y-.28, 3.27), .006, sg)
beamb((-.32, Y-.28, 2.98), (.32, Y-.28, 3.17), .06, .03, sg); [cyl((s*.36, Y-.28, 3.075+s*.108), .075, .035, sg, rot=(1.57, 0, 0), n=6) for s in (-1, 1)]; [cyl((s*.385, Y-.3, 3.075+s*.115), .035, .03, mus, rot=(1.57, 0, 0), n=6) for s in (-1, 1)]
def disp():
    r = random.Random(4)
    for z in (.62, 1.45): cbox((-3., Y-.09, z-.03), (-.1, Y+.0, z), wd, .004)
    y = Y-.07
    def radio(x, z, w, h, c): box((x, y, z+h/2), (w, .08, h), mat(c, .4, coat=.3), min(w, h)*.2, seg=4); cyl((x-w*.2, y-.045, z+h*.5), h*.3, .015, mat('#e2c08a', .8, bump=1, bs=120), rot=(1.57, 0, 0)); cyl((x+w*.28, y-.045, z+h*.65), h*.12, .02, brass, rot=(1.57, 0, 0)); cyl((x+w*.28, y-.045, z+h*.3), h*.09, .02, brass, rot=(1.57, 0, 0)); between((x+w*.4, y, z+h), (x+w*.55, y, z+h+.2), .006, st)
    def clock(x, z, rr, c): cyl((x, y, z+rr), rr, .07, mat(c, .4, coat=.3), rot=(1.57, 0, 0)); cyl((x, y-.035, z+rr), rr*.82, .02, trim, rot=(1.57, 0, 0)); a = r.random()*6; between((x, y-.05, z+rr), (x+rr*.6*math.cos(a), y-.05, z+rr+rr*.6*math.sin(a)), .007, dk); between((x, y-.05, z+rr), (x+rr*.4*math.cos(a+2), y-.05, z+rr+rr*.4*math.sin(a+2)), .009, dk)
    radio(-2.62, .62, .5, .36, '#a8452f'); clock(-2.1, .62, .15, '#2f7f6f'); box((-1.35, y, .92), (.78, .08, .6), wood('#8f5a34', '#5f3822'), .05, seg=4); box((-1.45, y-.04, .93), (.5, .03, .42), mat('#4a6a70', .1, coat=1), .06, seg=4); [cyl((-1.08, y-.05, 1.05-k*.12), .035, .02, brass, rot=(1.57, 0, 0)) for k in range(2)]; [between((-1.35, y, 1.22), (-1.35+s*.18, y, 1.42), .006, st) for s in (-1, 1)]; clock(-.72, .62, .19, '#e8a83a'); radio(-.32, .62, .3, .42, '#3f78b0')
    clock(-2.72, 1.45, .13, '#c9452f'); radio(-2.25, 1.45, .44, .3, '#e8a83a'); box((-1.65, y, 1.56), (.34, .09, .22), st, .05, seg=4); [box((-1.65+s*.07, y, 1.69), (.05, .05, .1), mat('#c98a50'), .01) for s in (-1, 1)]; radio(-1.12, 1.45, .4, .4, '#2f7f6f'); clock(-.6, 1.45, .17, '#fff0d8'); clock(-.28, 1.45, .1, '#3f78b0')
    for x in (-2.4, -1.5, -.6): between((x, y, 2.7), (x, y, 2.3), .006, dk); lathe((x, y, 2.18), [(.12, 0), (.05, .1), (.02, .14)], mus); sph((x, y, 2.19), .035, lit('#ffd79a', 1, 14))
shopwin(-3.05, -.05, .6, 2.6, grn, disp)
# door, step
cbox((.3, Y-.08, .1), (1.5, Y, 2.6), red, .012); cbox((.45, Y-.11, 1.0), (1.35, Y-.06, 2.45), SHOPL, .0); cbox((.88, Y-.12, 1.0), (.92, Y-.07, 2.45), red, .004); cbox((.45, Y-.12, 1.7), (1.35, Y-.07, 1.74), red, .004); cbox((.5, Y-.1, .25), (1.3, Y-.06, .85), mat('#a83a2c', .45), .015); sph((.42, Y-.16, 1.05), .045, brass); cbox((.2, Y-.6, 0), (1.6, Y, .12), curb, .02); box((.9, Y-.55, .125), (.8, .45, .02), mat('#7a5a3a', .95, bump=1, bs=90), .005); sph((1.32, Y-.12, 2.52), .05, brass)
def d2():
    box((2.45, Y-.07, .85), (.9, .08, .45), mat('#c9452f', .4, coat=.4), .06, seg=4); lathe((2.0, Y-.08, .62), [(0, 0), (.1, 0), (.03, .15), (.2, .5), (.21, .5)], brass, rot=(0, 0, 0)); clock_ = cyl((2.85, Y-.08, 1.75), .2, .06, mus, rot=(1.57, 0, 0)); cyl((2.85, Y-.115, 1.75), .16, .02, trim, rot=(1.57, 0, 0)); between((2.85, Y-.13, 1.75), (2.85, Y-.13, 1.86), .008, dk); between((2.85, Y-.13, 1.75), (2.78, Y-.13, 1.7), .008, dk); cyl((2.2, Y-.08, 1.9), .16, .06, blu, rot=(1.57, 0, 0)); cyl((2.2, Y-.115, 1.9), .13, .02, trim, rot=(1.57, 0, 0)); between((2.2, Y-.13, 1.9), (2.28, Y-.13, 1.93), .008, dk)
shopwin(1.95, 3.0, .6, 2.6, grn, d2)
awning(-3.3, 3.3, Y-.2, 3.55-.75+.0, '#c9452f', '#fff0d8', .0001, 1) if False else None
for k, x in enumerate((-2.3, 0., 2.3)): window(x, Y, 5.15, 1.1, 1.6, k != 1, True, k+1)
# hanging round sign with a gear, iron bracket
tube([(3.2, Y, 4.05), (3.2, Y-1.0, 4.05)], .02, dk, smooth=False); tube([(3.2, Y, 3.7), (3.2, Y-.5, 3.85), (3.2, Y-.8, 4.05)], .014, dk); [between((3.2, Y-q, 4.05), (3.2, Y-q, 3.92), .008, dk) for q in (.4, .8)]; cyl((3.2, Y-.6, 3.62), .34, .06, mus, rot=(0, 1.57, 0), bevel=.015)
# gooseneck lamps over the sign
LP = lit('#ffdca0', 1, 30)
for x in (-2.4, -.8, .8, 2.4): tube([(x, Y-.1, 3.55), (x, Y-.3, 3.85), (x, Y-.6, 3.8), (x, Y-.62, 3.66)], .013, dk); lathe((x, Y-.62, 3.55), [(.13, 0), (.05, .1), (.02, .13)], dk); sph((x, Y-.62, 3.56), .045, LP, n=2)
# side stuff: bench, barrel planters, crates with old tvs, bike
box((-2.3, 2.1, .45), (1.4, .4, .05), wd, .012); box((-2.3, 2.32, .78), (1.4, .05, .3), wd, .012, rot=(-.15, 0, 0)); [box((-2.3+s*.6, 2.12, .22), (.06, .36, .44), dk, .01) for s in (-1, 1)]
def planter(x, y, s=1, seed=0, c='#5f9a45'): cyl((x, y, 0), .24*s, .42*s, wood('#b9783f', '#7d4722', 'z'), r2=.28*s, z0=True, bevel=.02); [cyl((x, y, z*s), .27*s, .03, dk) for z in (.12, .32)]; bush((x, y, .36*s), .3*s, seed, c, dark(c, .5), leaf=.09, dens=500); [sph((x+R.uniform(-.25, .25)*s, y+R.uniform(-.25, .1)*s, (.7+R.uniform(-.1, .12))*s), .04, mat(('#e2503f', '#ffb52e', '#fff0d8')[k % 3], .7), bump=.3, n=2) for k in range(8)]
planter(1.85, 2.45, .9, 1); planter(-3.3, 2.4, 1, 2); planter(4.6, 2.35, 1.1, 3, '#7aa04a')
# ============ neighbours
def shop(x0, x1, h, wall, fc, a1, a2, seed, floors=1, kind=0):
    r = random.Random(seed); body(x0, x1, h, wall); cornice(x0, x1, Y, h, trim if seed % 2 else fc); w = x1-x0
    cbox((x0+.05, Y-.14, 0), (x1-.05, Y, .5), fc, .01); cbox((x0, Y-.2, 2.75), (x1, Y, 3.3), fc, .02); [cbox((x-.13, Y-.18, 0), (x+.13, Y, 3.), fc, .012) for x in (x0+.15, x1-1.6, x1-.15)]
    def ins():
        for z in (.55, 1.2, 1.85):
            cbox((x0+.35, Y-.09, z-.03), (x1-1.8, Y, z), wd, .003); u = x0+.5
            while u < x1-1.95:
                q = r.uniform(.08, .13); c = mat(r.choice(('#e2503f', '#ffb52e', '#fff0d8', '#3f78b0', '#7aa04a', '#c98a50')), .5)
                if kind == 0: sph((u+q, Y-.07, z+q*.6), q, mat(r.choice(('#d99a4e', '#c07a3a', '#e8c07a')), .7), (1, .5, .65), bump=.2, seed=int(u*9))
                elif kind == 1: box((u+q, Y-.07, z+q*1.3), (q*1.5, .06, q*2.6), c, .01)
                else: cyl((u+q, Y-.07, z), q*.6, q*1.3, c, r2=q*.8, z0=True); bush((u+q, Y-.07, z+q), q*.8, int(u*9), n=3, leaf=.05, dens=900)
                u += q*2+.06
    shopwin(x0+.35, x1-1.8, .55, 2.55, fc, ins); cbox((x1-1.45, Y-.08, .1), (x1-.35, Y, 2.55), fc, .01); cbox((x1-1.3, Y-.11, .95), (x1-.5, Y-.06, 2.4), SHOPL, 0); sph((x1-1.36, Y-.15, 1.05), .04, brass); awning(x0+.1, x1-.1, Y-.2, 3.2, a1, a2, 1.05)
    n = int(w//2)
    for f in range(floors): [window(x0+w*(k+.5)/n, Y, 4.75+f*2.6, 1., 1.5, r.random() < .5, r.random() < .5, seed*7+k+f) for k in range(n)]
shop(3.6, 9.2, 6.4, BR2, blu, '#f0a92c', '#fff0d8', 11, 1, 0); shop(-9.4, -3.6, 9.2, BR3, red, '#2f7f8f', '#fff0d8', 12, 2, 2); shop(9.4, 15, 9., mat('#e8b98f', .85, '#d09a70', ns=.6, bump=.4, bs=14, world=True), grn, '#c9452f', '#fff0d8', 13, 2, 1); shop(-15.4, -9.6, 6.6, BR, mus, '#7aa04a', '#fff0d8', 14, 1, 1); shop(15.2, 21, 6.6, BR3, red, '#3f78b0', '#fff0d8', 15, 1, 0); shop(21.2, 27, 9, BR, blu, '#e8a83a', '#fff0d8', 16, 2, 2); shop(-21.5, -15.6, 9, BR2, grn, '#c9452f', '#fff0d8', 17, 2, 0); shop(27.2, 34, 6.6, BR2, grn, '#e2503f', '#fff0d8', 18, 1, 0); shop(34.2, 41, 9.4, BR3, mus, '#2f7f6f', '#fff0d8', 19, 2, 1)
# opposite row end closing the street: park + church on the far right end, trees
def far(x, y, w, h, m, rc, rz=0): 
    with grab() as g: box((0, 0, h/2), (w, 7, h), m, .02); prism([(-3.9, 0), (3.9, 0), (0, 2.6)], w+.5, rc, (-(w+.5)/2, 0, h-.02), (0, 0, 0), .02).rotation_euler = Euler((math.pi/2, 0, math.pi/2)); [[(box((-w/2+1.1+k*1.9, s*3.53, 1.5+f*2.6), (1., .08, 1.3), trim, .01), box((-w/2+1.1+k*1.9, s*3.57, 1.5+f*2.6), (.84, .08, 1.14), WIN[k % 2] if (k+f) % 3 else WOFF, 0)) for k in range(int((w-1)//1.9))] for f in range(int(h//2.6)) for s in (-1, 1)]
    g.move((x, y, 0), rz)
rf = mat('#7a4a4e', .8, '#5a384a'); rf2 = mat('#54597a', .8, '#3f4262')
for k in range(6): far(47+k*9, 7-k*5.5, 8, 5.4, mat(('#e8b98f', '#d9897a', '#efd3a4')[k % 3], .85), (rf, rf2)[k % 2], -.9)
box((60, 14, 6), (4, 4, 12), mat('#f7e6cc', .8), .02); cyl((60, 14, 15.5), 3., 7, rf2, r2=.05, n=4, rot=(0, 0, .785), bevel=0)
for k in range(8): far(-26-k*0, 6-k*8.5, 8, 5.4, mat(('#e8b98f', '#d9897a', '#efd3a4')[k % 3], .85), (rf, rf2)[k % 2], 1.57)
# trees + lamps on sidewalk
T1 = [('#7fae45', '#3f7a3a'), ('#8fb54a', '#4a7f3c'), ('#d9952f', '#9a5528')]
def pitted(x, y, k, h=4.6): tree((x, y, 0), h, 1.45, k, *T1[k % 3], leaf=.17, dens=80, bare=.52); box((x, y, .02), (1.0, 1.0, .05), dk, .01); box((x, y, .035), (.8, .8, .05), mat('#5a4038', .95, bump=.8), 0)
for k, x in enumerate((-6.6, 10.4, 17, 24, 31, -13.5)): pitted(x, 1.05, k)
for k, x in enumerate((-15, 14.5, 23, 32)): pitted(x, -8.6, k+3, 5)
LG = lit('#ffd48a', .8, 26); lampsp = []
def lamp(x, y, night=True):
    lathe((x, y, 0), [(.17, 0), (.16, .12), (.09, .2), (.075, .55), (.05, .62), (.04, 3.1), (.07, 3.16), (.05, 3.22)], dk, n=20); lathe((x, y, 3.22), [(.09, 0), (.17, .36), (.16, .38)], glass(), n=6); sph((x, y, 3.4), .1, LG); lathe((x, y, 3.58), [(.24, 0), (.2, .05), (.06, .18), (.03, .26), (0, .3)], dk, n=20); [between((x+.1*math.cos(a), y+.1*math.sin(a), 3.22), (x+.18*math.cos(a), y+.18*math.sin(a), 3.6), .008, dk, 6) for a in np.arange(6)*1.047]
    tube([(x-.3, y, 2.75), (x+.3, y, 2.75)], .015, dk, smooth=False)
    for s in (-1, 1): bush((x+s*.3, y, 2.32), .2, int(x)+s+9, '#6f9f45', '#3f6f3a', n=4, leaf=.07, dens=600)
    lampsp.append((x, y))
for x in (-9.6, 3.9, 13.7, 20.5, 27.5): lamp(x, .55)
for x in (-3., 10.5, 19, 28): lamp(x, -7.9)
# mailbox, hydrant, bin
box((5.6, 1.0, .75), (.5, .45, .8), blu, .04); cyl((5.6, 1.0, 1.15), .25, .45, blu, rot=(1.57, 0, 0), bevel=.03); [box((5.6+a*.2, 1+b*.17, .17), (.06, .06, .36), dk) for a in (-1, 1) for b in (-1, 1)]; box((5.6, .765, 1.12), (.32, .02, .05), dk, .005)
lathe((-5.2, .6, 0), [(0, 0), (.17, 0), (.17, .06), (.12, .08), (.12, .48), (.16, .5), (.16, .54), (.12, .56), (.1, .66), (.03, .72), (.03, .78), (0, .78)], red); [cyl((-5.2+s*.15, .6, .4), .055, .1, red, rot=(0, 1.57, 0)) for s in (-1, 1)]; cyl((-5.2, .46, .36), .07, .1, red, rot=(1.57, 0, 0))
cyl((7.9, 1.2, 0), .26, .8, grn, r2=.3, z0=True); cyl((7.9, 1.2, .8), .31, .08, dk, z0=True, bevel=.03)
# parked car (rounded retro)
def car(x, y, rz, c, seed=0):
    cm = mat(c, .22, na=.15, coat=1, bump=0); gl = mat('#35506a', .06, coat=1, na=.4); 
    with grab() as g:
        b = prism([(-2.05, .32), (2.05, .32), (2.1, .6), (2.0, .86), (1.25, .95), (.7, 1.42), (.4, 1.5), (-.85, 1.5), (-1.15, 1.42), (-1.65, .98), (-2.05, .92), (-2.12, .6)], 1.62, cm, (0, .81, 0), (math.pi/2, 0, 0), .13); b.modifiers[0].segments = 5
        for s in (-1, 1):
            prism([(-1.42, .99), (-1.06, 1.38), (-.35, 1.4), (-.35, .99)], .02, gl, (0, s*.815+.01, 0), (math.pi/2, 0, 0), .01); prism([(-.24, .99), (-.24, 1.4), (.36, 1.4), (.62, 1.34), (1.05, .99)], .02, gl, (0, s*.815+.01, 0), (math.pi/2, 0, 0), .01); box((0, s*.82, .62), (3.7, .03, .05), st, .01); [box((-.3+k*.0+q, s*.83, .84), (.16, .03, .035), st, .01) for k, q in enumerate((-.35, .5))]
        mesh([(.78, -.66, 1.39), (.78, .66, 1.39), (1.24, .7, .99), (1.24, -.7, .99)], [(0, 1, 2, 3)], gl); mesh([(-1.19, -.66, 1.4), (-1.19, .66, 1.4), (-1.68, .7, 1.0), (-1.68, -.7, 1.0)], [(3, 2, 1, 0)], gl)
        for q in (-1.3, 1.3):
            for s in (-1, 1): cyl((q, s*.74, .33), .33, .2, mat('#26263a', .8), rot=(1.57, 0, 0), bevel=.05); cyl((q, s*.85, .33), .19, .03, trim, rot=(1.57, 0, 0), bevel=.01); cyl((q, s*.865, .33), .1, .03, st, rot=(1.57, 0, 0), bevel=.012)
        for q in (-1, 1): box((q*2.12, 0, .42), (.12, 1.6, .12), st, .04)
        for s in (-1, 1): cyl((2.03, s*.58, .68), .13, .08, st, rot=(0, 1.57, 0)); cyl((2.07, s*.58, .68), .105, .04, lit('#fff3d0', .8, 1.5), rot=(0, 1.57, 0)); box((-2.08, s*.62, .7), (.05, .16, .22), mat('#d8322a', .2, coat=1), .03)
        box((2.09, 0, .66), (.04, .7, .16), st, .02)
    g.move((x, y, -.12), rz)
car(11.2, -1.25, 0, '#4fb0a5'); car(-7.6, -1.3, math.pi, '#e8a83a'); car(20.5, -1.3, 0, '#d8523f')
# bunting across the street
pc = ['#e2503f', '#ffb52e', '#3f78b0', '#fff0d8']
for x0, x1 in ((6.5, 9.5), (15, 18), (25, 27)):
    f = lambda t: Vector((x0+(x1-x0)*t, 3-11*t, 5.6-1.0*4*t*(1-t)*.6)); tube([f(i/14) for i in range(15)], .01, trim, res=1)
    for i in range(24): p = f((i+.5)/24); mesh([p+Vector((0, .13, 0)), p-Vector((0, .13, 0)), p-Vector((.02, 0, .34))], [(0, 1, 2)], mat(pc[i % 4], .8))
# hills
hm = mat('#7fa86a', .95, '#5a8560', ns=.05, world=True); terrain(-160, 260, 60, 170, 60, 8, lambda x, y: (y-60)*.2*(1+.5*math.sin(x*.03)+.3*math.sin(x*.07)), hm); terrain(75, 230, -200, 90, 8, 60, lambda x, y: (x-75)*.24*(1+.4*math.sin(y*.04)+.3*math.sin(y*.09+1)), hm)
# leaves on pavement
for k in range(120): x, y = R.uniform(-9, 16), R.choice((R.uniform(-.9, 2.6), R.uniform(-9, -6.5))); a = R.random()*6; s = R.uniform(.03, .06); z = .012 if (y > .2 or y < -7.4) else -.105; mesh([(x, y-s, z), (x+s*.6, y, z+.012), (x, y+s, z), (x-s*.6, y, z+.01)], [(0, 1, 2, 3)], mat(('#d9952f', '#c9602f', '#a8b54a')[k % 3], .8))
# ---- light
with into('DAY'):
    DS = Vector((-.55, -.62, .62)); sun(DS, '#ffe9c0', 5.2, 1); [cloud((120*math.cos(a), 120*math.sin(a), 26+(i*9 % 22)), 15+(i*5 % 9), i) for i, a in enumerate((.05, .32, .6, .95, 1.35, 1.8, 2.2, 2.6))]
WD = sky([(0, '#d4f0ff'), (.12, '#94d2f7'), (.4, '#4d9fe8'), (1, '#2a6fd0')], .95, 1., DS)
with into('NIGHT'):
    sun((-.5, -.4, .7), '#6a8aff', .5, 3)
    for x, y in lampsp: point((x, y, 3.4), '#ffb45e', 170 if x < 15 else 110, .12); cone((x, y, 3.55), (x, y, 0), '#ffb45e', .16, 3.7, 62, .12)
    for x in (-2.4, -.8, .8, 2.4): point((x, Y-.66, 3.5), '#ffc880', 9, .04)
    area((-1.5, Y-.3, 1.7), (-1.5, 0, .2), '#ffc070', 60, 2.8, 1.8); [area((x, Y-.3, 1.6), (x, 0, .2), '#ffc070', 45, 3, 1.8) for x in (5.6, 11.3, -7.4)]; area((0, -12, 8), (0, 0, 1), '#6f86ff', 380, 10)
    mv = Vector((.8, .42, .37)).normalized(); mo = sph(mv*160, 5.5, emit('#fff3cf', 1.7)); mo['nomist'] = 1
WN = sky([(0, '#46589e'), (.1, '#33458a'), (.3, '#202e6c'), (1, '#0e1644')], .5, .9, None, stars=2.4, clouds=('#5668a8', '#303f80', .36, 1.5))
def rig(n):
    def f():
        for k in ('DAY', 'NIGHT'):
            for o in bpy.data.collections[k].objects: o.hide_render = k != n
        bpy.context.scene.world = WD if n == 'DAY' else WN
        for m, d, nn in GLOW.values(): m.node_tree.nodes['Emission'].inputs[1].default_value = d if n == 'DAY' else nn
    return f
Ld = dict(dir=[-.65, -.75], tint=[1.05, 1.02, .95], shade=[.64, .6, .84], rim=[1, .95, .8], rim_side=-1, ambient=.7); Ln = dict(dir=[.15, -.98], tint=[.84, .78, .92], shade=[.36, .38, .72], rim=[1., .74, .42], rim_side=1, ambient=.4)
mk = dict(you=(-.6, .9, 0), pop=(.9, 1.7, 0), walk1=(-4., 1.3, 0), walk2=(-1., 1.2, 0), walk3=(3., 1.3, 0), walk4=(8.5, 1.5, 0), road=(2., -3.5, -.12))
cam('wide', (-5.4, -8.2, 1.95), (2.6, 2.4, 2.55), 26, None, None, None, Ld, mk, 'day, Pop shop at centre; walk1..4 along far sidewalk', rig('DAY'), dict(haze=(170, '#b8e0ff', .45, .9), exp=.82, sat=1.18))
cam('n_wide', (-5.4, -8.2, 1.95), (2.6, 2.4, 2.55), 26, None, None, None, Ln, mk, 'same view at night, lonely walk along the sidewalk under the lamps', rig('NIGHT'), dict(haze=(120, '#4a5aa8', .6, .6), exp=1.2, bloom=.3, sat=1.08))
cam('n_walk', (-5.7, 1.5, 1.4), (5, 1.35, 1.45), 30, None, None, None, dict(Ln, dir=[.3, -.95]), dict(w1=(-1.8, 1.4, 0), w2=(.6, 1.5, 0), w3=(4.5, 1.5, 0), w4=(9, 1.5, 0)), 'extra: looking down the sidewalk at night', rig('NIGHT'), dict(haze=(70, '#4a5aa8', .7, .6), exp=1.2, bloom=.3, sat=1.08))
go('street')
