from lib_b import *
# behind the party stage on the boardwalk, quiet. purple drape + truss at y=0, planks, crates, road cases, a string of bulbs; the sea with the low sun on the left
reset(); R = random.Random(41)
pl = wood('#d79a5c', '#a86a38', 'x', planks=(2.6, .24), rough=.5, coat=.3, world=True); wht = mat('#fff6ea', .4, coat=.5); gold = metal('#e6b650', .25); dk = mat('#2a2f63', .4, coat=.5); steel = mat('#b9c0d8', .35, '#9aa2c0', ns=3, coat=.4); red = mat('#ff5a4a', .35, coat=.6); yel = mat('#ffbf3a', .35, coat=.6); tq = mat('#3fb0b0', .35, coat=.6)
box((0, 0, -.1), (60, 24, .2), pl, 0)
V = [(-2.6+9.4*i/130, .09*math.sin(i*.95), z) for z in (4.8, .03) for i in range(131)]; mesh(V, [(i, i+1, 132+i, 131+i) for i in range(130)], fabric('#5a4fd0', '#4038a8'), smooth=True); box((2.1, .16, 2.4), (9.4, .04, 4.8), mat('#40389a', .9), 0)
def truss(x, y, z0, z1):
    for a in (-1, 1):
        for b in (-1, 1): between((x+a*.2, y+b*.2, z0), (x+a*.2, y+b*.2, z1), .035, steel, 8)
    z = z0; k = 0
    while z < z1-.5: [between((x-.2*g, y-.2, z), (x+.2*g, y-.2, z+.5), .018, steel, 6) for g in ((1,) if k % 2 else (-1,))]; z += .5; k += 1
for x in (-2.75, 2.4, 6.9): truss(x, -.35, 0, 7)
between((-3, -.35, 4.7), (7, -.35, 4.7), .05, steel); between((-3, -.35, 4.3), (7, -.35, 4.3), .05, steel)
P = [Vector((-2.75+5.15*i/20, -.55, 3.75-.5*math.sin(math.pi*i/20))) for i in range(21)]; tube(P, .012, dk); [sph((p.x, p.y, p.z-.07), .07, emit(('#ffd98a', '#ffe6b0')[i % 2], 7), n=2) for i, p in enumerate(P[1:-1])]
P = [Vector((2.4+4.5*i/18, -.55, 3.75-.5*math.sin(math.pi*i/18))) for i in range(19)]; tube(P, .012, dk); [sph((p.x, p.y, p.z-.07), .07, emit(('#ffd98a', '#ffe6b0')[i % 2], 7), n=2) for i, p in enumerate(P[1:-1])]
# cases and crates
def case(x, y, z, w, d, h, c, rz=0):
    with grab() as g: box((0, 0, h/2), (w, d, h), c, .02); [box((a*w/2, b*d/2, h/2), (.05, .05, h+.02), steel, .008) for a in (-1, 1) for b in (-1, 1)]; [box((0, b*d/2, k*h), (w, .04, .04), steel, .006) for b in (-1, 1) for k in (.01, .68, .99)]; [sph((a*w*.3, -d/2-.01, h*.68), .035, gold, (1, .4, 1)) for a in (-1, 1)]
    g.move((x, y, z), rz)
case(2.35, -1.0, 0, 1.3, .7, .75, mat('#3a3f7a', .45, coat=.5)); case(2.2, -.95, .75, .8, .55, .5, red, .12); case(3.6, -1.1, 0, 1.0, .7, .55, tq, -.1); case(-1.95, -.85, 0, .8, .6, .62, yel, .15)
lathe((3.6, -1.1, .55), [(0, 0), (.22, 0), (.22, .08), (.12, .1), (0, .1)], dk); [tube([(3.6+(.16+.02*k)*math.cos(a), -1.1+(.16+.02*k)*math.sin(a), .67+.03*k) for a in np.linspace(0, math.tau, 25)[:-1]], .018, mat('#1f2350', .5), cyclic=True) for k in range(3)]
tube([(3.4, -1.5, .02), (2.6, -2.0, .02), (1.2, -1.7, .02), (.2, -.5, .02), (-.4, -.1, .02)], .018, mat('#1f2350', .5))
# confetti that blew over
for i in range(190): x, y = R.uniform(-5, 6), R.uniform(-4.5, -.3); box((x, y, .012+.002*(i % 3)), (.07, .045, .006), mat(('#ffd23f', '#ff6f61', '#35b56c', '#5fb8ff', '#ffffff', '#b58cff')[i % 6], .6), 0, rot=(R.uniform(-.2, .2), R.uniform(-.2, .2), R.uniform(0, 3)))
# balloons tied to the case
for i, (x, z, c) in enumerate(((2.9, 2.35, '#ffd23f'), (3.25, 2.7, '#ff7a6a'), (2.65, 2.75, '#5fb8ff'))): sph((x, -.8, z), .25, mat(c, .15, coat=1), (1, 1, 1.18)); tube([(x, -.8, z-.3), ((x+2.95)/2, -.82, 1.8), (2.95, -.95, .76)], .006, wht)
# sea, rail, sun side
box((0, 16.5, -.55), (200, 8, .3), mat('#ffe0a8', .9), 0); box((0, 120, -.75), (600, 196, .3), mat('#2f9fc8', .10, '#237fb4', ns=.25, coat=1, bump=.5, bs=3, world=True), 0)
for x in np.arange(-24, -2, 2): cyl((x, 9, 0), .07, 1.1, wht, z0=True); sph((x, 9, 1.14), .10, gold)
for z in (.35, .7, 1.0): box((-13, 9, z), (22, .05, .06), wht, .01)
cyl((-4.6, 4, 0), .06, 3.7, dk, z0=True); [tube([(-4.6, 4, 3.7), (-4.6+s*.35, 4, 4.0), (-4.6+s*.55, 4, 3.75)], .035, dk) for s in (-1, 1)]; [sph((-4.6+s*.55, 4, 3.5), .20, emit('#fff0c0', 2.6)) for s in (-1, 1)]
sun((-.62, -.50, .36), '#ffbe7a', 4.6, 1.4); area((1, -6, 4), (0, 0, 1), '#e4dcff', 240, 7, 5, gloss=False)
sky([(0, '#ffd28a'), (.10, '#ffbf9a'), (.32, '#e8b8d8'), (.6, '#a8c0f0'), (1, '#6f90e0')], 1.0, .72, (-.45, .85, .10), '#ffe0a0', .5, 24, clouds=('#ffe6d0', '#ffb0b0', .44, 1.1))
LOOK.update(exp=.9, sat=1.15, haze=(140, '#ffc8a0', .16, .9), shadow=(.16, .10, .28), bloom=.24)
L = dict(dir=[-.55, -.8], tint=[1.07, .98, .90], shade=[.76, .64, .88], rim=[1, .84, .58], rim_side=-1, ambient=.70)
mk = dict(dad=(.35, -1.7, 0), you=(-.55, -1.9, 0), far=(-4.2, -2.2, 0))
cam('wide', (-.6, -7.2, 1.55), (-.5, 0, 1.55), 29, None, None, None, L, mk, 'behind the stage')
cam('two', (-.1, -4.7, 1.42), (-.1, 0, 1.38), 32, None, None, None, L, mk, 'two')
cam('cu', (.25, -4.2, 1.5), (.2, 0, 1.5), 36, .9, 2.4, None, L, mk, 'single')
go('bkst')
