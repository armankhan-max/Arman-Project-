from lib_b import *
reset(); R = random.Random(4)
white = mat('#fbf6ea', .5); stone = mat('#e9dcc4', .85, '#d9c8a8', ns=1.2, bump=.3, world=True); red = bricks('#c9694a', '#b35640', '#e6cdb0', soot=.05)
box((0, 14, -.05), (60, 60, .1), mat('#8fc255', .95, '#79b046', ns=1.5, world=True), 0)
box((0, 1.2, .0), (60, 3.6, .06), mat('#e7dcc6', .85, '#d6c8ac', ns=1, world=True), .01); [box((x, 1.2, .032), (.03, 3.6, .006), mat('#b9aa90', .9), 0) for x in np.arange(-15, 16, 1.5)]
box((0, -3.25, -.035), (60, 5.2, .1), mat('#6b7390', .9, '#5f6783', ns=2, world=True), 0); [box((x, -3.9, .018), (1.4, .12, .01), white, 0) for x in np.arange(-14, 15, 2.6)]; box((0, -.66, .03), (60, .16, .14), mat('#cfc6b4', .8), .02)
box((0, 10, 2.9), (17, 5, 5.8), red, .03); box((0, 7.6, 5.95), (17.6, 5.6, .35), white, .04); box((0, 7.42, .35), (17.2, .1, .7), stone, .02); box((0, 7.42, 3.1), (17.2, .12, .22), white, .02)
for x in (-7, -5, -3, 3, 5, 7):
    for z in (1.75, 4.45): box((x, 7.46, z), (1.35, .1, 1.6), white, .02); box((x, 7.42, z), (1.15, .06, 1.4), mat('#9fd0ee', .12, '#7fb6de', coat=1), 0); box((x, 7.37, z), (.06, .05, 1.4), white, .004); box((x, 7.37, z+.1), (1.15, .05, .06), white, .004); box((x, 7.36, z-.82), (1.5, .2, .08), white, .01)
box((0, 7.2, 3.3), (3.6, 1.2, .3), white, .03); [cyl((x, 6.85, 0), .16, 3.2, white, z0=True) for x in (-1.5, 1.5)]; [box((s*.55, 7.44, 1.15), (1.05, .1, 2.3), mat('#2f8f8a', .45, coat=.3), .02) for s in (-1, 1)]; [box((s*.55, 7.38, 1.5), (.7, .04, 1.0), mat('#cfe9f7', .15, coat=1), 0) for s in (-1, 1)]
[box((0, 6.6-i*.35, .06+.1*(2-i)), (3.8+i*.4, .5, .14), stone, .02) for i in range(3)]; box((0, 4.4, .02), (2.6, 4.4, .05), mat('#e7dcc6', .85), .01)
sph((0, 7.35, 4.6), .55, mat('#f2b33d', .4), scale=(1, .1, 1)); sph((0, 7.3, 4.6), .42, white, scale=(1, .1, 1))
A = [('#f0952c', '#c8601f'), ('#e2573a', '#b03a2c'), ('#f4bd3a', '#d98a22')]
for x, y, h, k in ((-6.2, 4.4, 5.6, 0), (6.4, 4.6, 5.2, 1), (-10.5, 6, 6.4, 2), (10.6, 5.6, 6.2, 0), (-14, 9, 7, 1), (14.5, 9, 7, 2)): tree((x, y, 0), h, h*.36, k+int(x) % 5, *A[k], trunk='#7a5038', leaf=.24, dens=60)
r2 = random.Random(3)
for i in range(330): x, y = r2.uniform(-12, 12), r2.uniform(-.4, 6.5); box((x, y, .045), (.11, .07, .008), mat(r2.choice(['#f0952c', '#e2573a', '#f4bd3a', '#d98a22']), .8), 0, rot=(r2.uniform(-.3, .3), r2.uniform(-.3, .3), r2.uniform(0, 6)))
box((-3.4, 2.6, .45), (1.7, .42, .07), wood('#c98a4a', '#9a5e2c', 'x'), .015); box((-3.4, 2.82, .8), (1.7, .06, .34), wood('#c98a4a', '#9a5e2c', 'x'), .015); [box((-3.4+s*.7, 2.6, .22), (.07, .36, .44), mat('#3a3a5c', .5), .01) for s in (-1, 1)]
# school bus on its own layer, side view
with into('BUS'):
    Y = mat('#ffc021', .3, coat=.6, na=.1); K = mat('#2b2a48', .5); bx, by = 1.9, -2.2
    box((bx, by, 1.55), (6.2, 2.1, 1.9), Y, .16); box((bx-3.75, by, 1.05), (1.5, 1.9, .95), Y, .16); [box((bx, by-1.06, z), (6.15, .03, .06), K, .006) for z in (.85, 1.12)]
    for i in range(6): box((bx-2.35+i*.92, by-1.05, 1.92), (.78, .05, .66), K, .03); box((bx-2.35+i*.92, by-1.075, 1.92), (.68, .03, .56), mat('#a8dcf4', .1, coat=1), .02)
    box((bx-3.12, by, 1.95), (.06, 1.8, .75), mat('#a8dcf4', .1, coat=1), .02); box((bx-4.5, by, .72), (.12, 2.0, .22), K, .03); [sph((bx-4.5, by+s*.68, 1.1), .15, emit('#fff6d0', 1.5), scale=(.3, 1, 1)) for s in (-1, 1)]; sph((bx-4.2, by-.96, 1.1), .1, emit('#ff8a3a', 1.6), scale=(1, .3, 1))
    [sph((bx-2.8+i*5.6, by-.7, 2.53), .1, emit('#ff5a4a', 1.5)) for i in (0, 1)]; box((bx, by, .62), (7.4, 1.8, .2), K, .03)
    for x in (bx-3.55, bx+1.75):
        for s in (-1, 1): cyl((x, by+s*.92, .46), .46, .26, mat('#2b2a48', .75), rot=(math.pi/2, 0, 0), bevel=.05); cyl((x, by+s*1.06, .46), .24, .04, metal('#d6dcea', .3), rot=(math.pi/2, 0, 0)); cyl((x, by+s*1.09, .46), .08, .03, mat('#e03b41', .4), rot=(math.pi/2, 0, 0))
sun((-.55, -.6, .62), '#ffe9c0', 5.2, 1.); area((0, -9, 5), (0, 4, 1), '#fff4e0', 700, 9)
sky([(0, '#e6f4ff'), (.4, '#8ccaf6'), (1, '#4f9fe8')], .75, 1.)
for x, y, z, s, k in ((-9, 40, 15, 8, 1), (12, 44, 18, 9, 2), (1, 50, 21, 7, 3)): cloud((x, y, z), s, k)
LOOK.update(exp=.72, sat=1.12, wb=(1.01, 1., .99), haze=(60, '#eaf4ff', .25, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.6, -.78], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
def busoff(v):
    def f():
        for o in bpy.data.collections['BUS'].objects: o.hide_render = v
    return f
cam('wide', (0, -7.6, 1.55), (0, 4, 1.5), 32, None, None, None, L, dict(tum=(0, .9, 0)), 'autumn school front', pre=busoff(True))
cam('mid', (-3.6, -8.6, 1.35), (-2.6, 4, 1.55), 36, None, None, {'bus': ['BUS']}, L, dict(tum=(-3.0, -2.2, 0)), 'front of the bus', pre=busoff(False))
go('front')
