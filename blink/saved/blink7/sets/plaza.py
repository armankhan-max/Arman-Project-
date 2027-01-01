from lib_b import *
# the big city plaza on a Saturday afternoon. Stage y 9..12.4 (top z .95), towering clock screen above y 13.5, news vans left and right, crowd (drawn live) y -10..8.4
reset(); R = random.Random(17)
pav = checker('#f3dfc6', '#e6c9ab', 1.1, rough=.6, coat=.15, grout='#b99c86', dirt=.1); dk = mat('#23265a', .4, coat=.5); steel = metal('#aeb6cc', .3); wht = mat('#fbf7f0', .3, coat=.7, na=.08); gold = metal('#e6b650', .25); red = mat('#ff5a4a', .35, coat=.6); blu = mat('#3f6fe0', .3, coat=.6); wd = wood('#c98a52', '#96592f', 'x', planks=(2.2, .22), rough=.4, coat=.4, world=True)
box((0, 6, -.1), (120, 90, .2), pav, 0)
# stage
with into('STG'):
    box((0, 10.7, .47), (10, 3.6, .95), dk, .03); box((0, 10.7, .97), (10.2, 3.7, .06), wd, .02); box((0, 8.84, .5), (10, .04, .7), blu, .01); [box((-4.5+i*1.0, 8.80, .5), (.10, .03, .7), gold, .005) for i in range(10)]; [sph((-4.9+i*.49, 8.80, .93), .045, emit('#ffe6a0', 7), n=2) for i in range(21)]
    [box((-2.2+.0*i, 8.55-.28*i, .78-.22*i), (1.4, .3, .1), wd, .01) for i in range(4)]
    for s in (-1, 1): box((s*4.5, 9.7, 1.75), (.8, .7, 1.5), dk, .05); [cyl((s*4.5, 9.33, z), .26, .03, mat('#4a4e8a', .5), rot=(1.57, 0, 0)) for z in (1.4, 2.05)]
# truss towers + the screen
def truss(x, y, z0, z1):
    for a in (-1, 1):
        for b in (-1, 1): between((x+a*.2, y+b*.2, z0), (x+a*.2, y+b*.2, z1), .035, steel, 8)
    z = z0; k = 0
    while z < z1-.5: [between((x-.2*g, y-.2, z), (x+.2*g, y-.2, z+.5), .018, steel, 6) for g in ((1,) if k % 2 else (-1,))]; z += .5; k += 1
with into('SCR'):
    for x in (-5.0, 5.0): truss(x, 13.4, 0, 10.2)
    box((0, 13.6, 6.5), (9.4, .5, 6.3), dk, .08); box((0, 13.32, 6.5), (8.9, .04, 5.8), mat('#0f1238', .25, coat=.6), .01); box((0, 13.4, 9.95), (10.6, .5, .4), steel, .04); [sph((-4.7+i*.78, 13.2, 10.0), .11, emit('#fff2c8', 9), n=2) for i in range(13)]
    for s in (-1, 1): box((s*5.9, 13.6, 6.4), (1.1, .3, 5.4), (red, blu)[s > 0], .05); [sph((s*5.9, 13.42, 4.4+i*1.0), .22, wht, (1, .1, 1)) for i in range(5)]
    V = [(-4.7+9.4*i/120, 13.5+.09*math.sin(i*.9), z) for z in (3.3, .9) for i in range(121)]; mesh(V, [(i, i+1, 122+i, 121+i) for i in range(120)], fabric('#5a4fd0', '#4038a8'), smooth=True)
    E_ = [(1.75*math.cos(a), .98*math.sin(a)*abs(math.sin(a))**.35) for a in np.linspace(0, math.tau, 49)[:-1]]; prism([(x*1.12, z*1.16) for x, z in E_], .05, gold, (0, 13.34, 2.12), (1.57, 0, 0), .01); prism(E_, .06, wht, (0, 13.32, 2.12), (1.57, 0, 0), .01); cyl((0, 13.24, 2.12), .74, .05, mat('#35b6e6', .3, '#2a86d8', ns=3, coat=.6), rot=(1.57, 0, 0), bevel=.01); cyl((0, 13.20, 2.12), .36, .05, dk, rot=(1.57, 0, 0), bevel=.01); sph((-.26, 13.16, 2.40), .14, wht, (1, .2, 1))
    for s in (-1, 1): [sph((s*(2.5+.42*k), 13.3, 2.9-.35*math.sin(k*1.05)), .06, emit('#ffe6a0', 9), n=2) for k in range(6)]
# skyscrapers all round
def tower(x, y, w, d, h, c, c2, seed):
    F_ = 1 if y > -20 else -1
    r = random.Random(seed); box((x, y, h/2), (w, d, h), mat(c, .6, c2, ns=.3, world=True), .1); box((x, y, h+.3), (w*.6, d*.6, .9), mat(c2, .7), .05)
    nx = max(2, int(w/1.5)); nz = int(h/2.0); wm = mat('#8fd0f4', .10, '#6fb4e4', ns=.4, coat=1); wl = emit('#ffe6b0', 1.2)
    for i in range(nx):
        for k in range(nz):
            m = wl if r.random() < .14 else wm; box((x-w/2+(i+.5)*w/nx, y-F_*(d/2+.02), 1.6+k*2.0), (w/nx*.66, .08, 1.35), m, .0)
            if abs(x) > 9: box((x-math.copysign(w/2+.02, x), y-d/2+(i+.5)*d/nx, 1.6+k*2.0), (.08, d/nx*.66, 1.35), m, 0)
C = [('#f2a98e', '#e08f78'), ('#9fc8dc', '#86b2ca'), ('#f6d9a0', '#e8c484'), ('#b9a4e0', '#a08acc'), ('#f4c0b0', '#e4a594'), ('#a8d8c0', '#8cc4aa')]
for i, (x, w, h) in enumerate(((-26, 9, 11), (-16.5, 8, 15.5), (-8, 7, 9), (.5, 8, 8), (9, 7, 11), (17.5, 8, 14), (27, 9, 17))): tower(x, 27+(i % 2)*3, w, 8, h, *C[i % 6], i)
for i, y in enumerate((-16, -5, 6, 17)):
    for s in (-1, 1): tower(s*(24+(i % 2)*1.5), y, 9, 9.5, (12, 15, 10, 14)[(i+(s > 0)*2) % 4], *C[(i*2+(s > 0)) % 6], 20+i*2+(s > 0))
for i, x in enumerate((-20, -10, 0, 10, 20)): tower(x, -34, 9, 8, (12, 16, 10, 15, 11)[i], *C[(i+3) % 6], 50+i)
for x, y, s in ((-14.5, 14, 3), (14.5, 14.5, 5), (-16, 2, 7), (16, 1, 9), (-15.5, -9, 11), (15.5, -10, 13)): tree((x, y, 0), 5.4, 1.7, s, '#8fc045', '#4f9a3a', dens=45); cyl((x, y, 0), 1.0, .4, mat('#f0dcc4', .6), z0=True, bevel=.05)
# bunting over the square
for y0, z0 in ((17.5, 8.6), (-22, 8.)):
    P = [Vector((-19+38*i/40, y0, z0-1.5*math.sin(math.pi*i/40))) for i in range(41)]; tube(P, .02, wht)
    for i in range(1, 40): prism([(-.24, 0), (.24, 0), (0, -.5)], .02, mat(('#ff6b5a', '#ffc93f', '#3fb8b0', '#4f7ff0')[i % 4], .6), P[i], (1.57, 0, 0), 0)
# news vans
def nvan(x, y, rz, c, seed):
    tyre = mat('#2a2940', .8)
    with grab() as g:
        box((0, 0, 1.15), (1.9, 4.4, 1.5), wht, .22, seg=5); box((0, -1.75, .80), (1.86, 1.5, .8), wht, .20, seg=5); box((0, -1.72, 1.50), (1.72, .9, .62), mat('#6fb8e8', .08, coat=1), .12, rot=(.35, 0, 0), seg=4); box((0, .1, .98), (1.94, 3.6, .30), c, .02); box((0, .35, 1.46), (1.93, 2.1, .12), c, .02)
        for s in (-1, 1): [cyl((s*.86, q, .36), .36, .24, tyre, rot=(0, 1.57, 0), bevel=.05) for q in (-1.45, 1.35)]; [cyl((s*.98, q, .36), .2, .03, steel, rot=(0, 1.57, 0)) for q in (-1.45, 1.35)]; sph((s*.66, -2.46, .86), .15, emit('#fff3cf', 2), (1, .4, 1)); box((s*.955, .5, 1.5), (.03, 1.1, .5), mat('#6fb8e8', .08, coat=1), .05); cyl((s*.97, -.55, 1.02), .24, .03, gold, rot=(0, 1.57, 0), bevel=.01)
        cyl((0, .6, 1.9), .12, .3, steel, z0=True); cyl((0, .6, 2.2), .05, 1.5, steel, z0=True); lathe((0, .45, 3.75), [(0, 0), (.4, .07), (.72, .24), (.78, .33), (.72, .30), (.38, .12), (0, .05)], wht, rot=(.95, 0, 0)); between((0, .4, 3.8), (0, -.05, 4.15), .025, steel); sph((0, -.05, 4.15), .07, red)
        box((0, 1.3, 1.94), (1.3, 1.2, .08), dk, .02)
    g.move((x, y, 0), rz)
with into('VANS'): nvan(-10.4, 7.4, .75, red, 1); nvan(-12.6, 2.6, .95, blu, 2); nvan(10.6, 7.6, -.75, mat('#ffb52e', .35, coat=.6), 3); nvan(12.8, 2.4, -.95, mat('#3fb89a', .35, coat=.6), 4)
# a van up close at x=80 for the reporters
with into('VCU'): nvan(81.6, 3.2, .95, red, 1); nvan(77.0, 5.2, -.7, blu, 2); box((80, 3, -.1), (40, 40, .2), pav, 0); [tower(66+i*8.5, 22, 8, 8, (18, 25, 16, 22)[i], *C[i], 70+i) for i in range(4)]; tree((74.5, 9, 0), 5, 1.6, 3, '#8fc045', '#4f9a3a'); tree((86, 10, 0), 5.4, 1.7, 6, '#8fc045', '#4f9a3a')
# barriers in front of the stage
with into('BAR'):
    for i in range(7): x = -6.6+i*2.2; tube([(x-1.0, 7.9, .1), (x-1.0, 7.9, 1.05), (x+1.0, 7.9, 1.05), (x+1.0, 7.9, .1)], .03, steel, smooth=False); [between((x-.8+k*.27, 7.9, .25), (x-.8+k*.27, 7.9, 1.03), .012, steel, 6) for k in range(7)]; between((x-1, 7.9, .25), (x+1, 7.9, .25), .02, steel, 6)
sun((-.55, -.62, .56), '#ffdfa8', 5.2, 1.2); area((0, -6, 14), (0, 8, 0), '#dfeaff', 1500, 24, 10, gloss=False)
sky([(0, '#fff0d8'), (.28, '#a4d8fa'), (1, '#3f8fe8')], .95, 1.15, clouds=('#ffffff', '#cfe2fa', .42, 1.1))
for x, y, z, s, k in ((-40, 90, 44, 16, 1), (34, 100, 52, 18, 2), (4, 110, 60, 15, 3)): cloud((x, y, z), s, k)
LOOK.update(exp=.84, sat=1.15, haze=(120, '#ffe9cc', .28, .85), shadow=(.15, .10, .26), bloom=.16)
L = dict(dir=[-.5, -.85], tint=[1.04, 1.0, .95], shade=[.78, .70, .90], rim=[1, .95, .8], rim_side=-1, ambient=.72)
mk = dict(you=(0, 10.3, 1.0), s0=(-4.4, 13.29, 9.35), s1=(4.4, 13.29, 9.35), s2=(4.4, 13.29, 3.65), s3=(-4.4, 13.29, 3.65), nad=(-1.5, 10.5, 1.0))
def hid(*h):
    def f():
        for k in ('STG', 'SCR', 'VANS', 'VCU', 'BAR'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('wide', (0, -15.5, 6.2), (0, 11, 4.6), 27, None, None, None, L, mk, 'the whole plaza', hid('VCU'))
cam('low', (-2.9, 1.2, 1.5), (.3, 12.5, 4.5), 26, None, None, {'fg': ['BAR']}, L, mk, 'up at the screen from the crowd', hid('VCU'))
cam('stage', (.25, 6.9, 2.15), (0, 11, 1.95), 30, None, None, None, L, mk, 'you on the stage', hid('VCU', 'BAR'))
cam('cu', (.1, 8.4, 2.4), (0, 11, 2.28), 36, .8, 1.9, None, L, mk, 'single', hid('VCU', 'BAR'))
cam('rev', (.9, 12.7, 2.9), (-.2, 0, 1.3), 27, None, None, None, dict(L, dir=[.5, -.85], rim_side=1), mk, 'from the stage over the crowd', hid('VCU', 'SCR', 'BAR'))
cam('van', (79.2, -3.6, 1.5), (79.4, 3.5, 1.55), 30, None, None, None, L, dict(a=(78.6, -.2, 0), b=(80.3, -.4, 0)), 'news vans', hid('STG', 'SCR', 'VANS', 'BAR'))
go('plaza')
