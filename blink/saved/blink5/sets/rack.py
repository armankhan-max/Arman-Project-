from lib_b import *
# school side yard in the rain: bike rack, wet path, huge oak
reset(); R = random.Random(4)
white = mat('#eef0f2', .5); stone = mat('#cfcdd2', .5, '#bdbcc6', ns=1.2, bump=.2, world=True, coat=.4); red = bricks('#b05f4c', '#9c4d42', '#d4c4b8', soot=.05); st = metal('#c3cbda', .22); dkm = mat('#3a3a5c', .4)
box((0, 14, -.05), (60, 60, .1), mat('#6fa860', .8, '#5b954f', ns=1.5, world=True), 0)
box((0, 1.0, .0), (60, 3.4, .06), mat('#b9b7c6', .22, '#a3a2b6', ns=1, world=True, coat=.8), .01); [box((x, 1.0, .032), (.03, 3.4, .006), mat('#8f8ea6', .6), 0) for x in np.arange(-15, 16, 1.5)]; box((0, -.72, .03), (60, .16, .14), mat('#b4b2be', .5, coat=.5), .02)
box((0, -4.3, -.035), (60, 7, .1), mat('#525a7c', .25, '#495172', ns=2, world=True, coat=.8), 0)
pud = mat('#8fa6cf', .04, coat=1.); q = random.Random(2)
for x, y, r_ in ((-1.6, .1, .5), (2.9, .6, .62), (.9, -.2, .34), (-4.9, .3, .5), (5.2, 0, .45)): lathe((x, y, .028), [(0, .008), (r_*.8, .008), (r_, 0)], pud, scale=(1.5, .5, 1))
box((0, 8.0, 2.9), (26, 3, 5.8), red, .03); box((0, 6.44, .35), (26, .1, .7), stone, .02); box((0, 6.44, 3.1), (26, .12, .22), white, .02); box((0, 6.6, 5.95), (26.4, 3.6, .35), white, .04)
for x in np.arange(-11, 12, 2.2):
    for z in (1.85, 4.45): box((x, 6.46, z), (1.35, .1, 1.6), white, .02); box((x, 6.42, z), (1.15, .06, 1.4), emit('#ffe2a8', .85) if (int(x*3)+int(z)) % 3 else mat('#8fb4d4', .12, coat=1), 0); box((x, 6.37, z), (.06, .05, 1.4), white, .004); box((x, 6.37, z+.1), (1.15, .05, .06), white, .004); box((x, 6.36, z-.82), (1.5, .2, .08), white, .01)
# rack: five steel hoops
for i in range(5): x = .1+i*.72; tube([(x, 2.05, .03), (x, 2.05, .70), (x+.04, 2.05, .80), (x+.22, 2.05, .84), (x+.40, 2.05, .80), (x+.44, 2.05, .70), (x+.44, 2.05, .03)], .026, mat('#f2b33d', .3, coat=.6))
box((1.75, 2.05, .045), (3.9, .12, .04), dkm, .01)
cyl((4.7, 2.1, 0), .2, .62, mat('#3fa9a0', .4, coat=.3), r2=.24, z0=True); cyl((4.7, 2.1, .62), .245, .03, st, z0=True)
# the oak: thick enough for two
bark = mat('#7a5a4a', .8, '#5e4238', ns=6, bump=.6, bs=14, world=True); ox, oy = -4.1, 2.9
lathe((ox, oy, 0), [(.85, 0), (.62, .12), (.52, .4), (.47, 1.0), (.46, 1.8), (.52, 2.6), (.4, 3.4), (0, 3.6)], bark, n=28); [tube([(ox+.4*math.cos(a), oy+.4*math.sin(a), .2), (ox+.8*math.cos(a), oy+.8*math.sin(a), .06), (ox+1.15*math.cos(a+.2), oy+1.15*math.sin(a+.2), -.02)], .10, bark) for a in (-2.7, -1.9, -.9, -.2)]
[tube([(ox, oy, 2.4), (ox+dx*.5, oy, 3.3), (ox+dx, oy+.3, 4.2)], .17, bark) for dx in (-1.6, -.5, .9, 1.9)]
lm = leafmat('#e0912f', '#b8601f'); q = random.Random(7); leafblob([((ox+q.uniform(-2.5, 2.7), oy+q.uniform(-.7, 1.2), q.uniform(3.6, 5.6)), q.uniform(.85, 1.25), .8) for _ in range(15)], lm, leaf=.22, dens=46, seed=2)
for x, y, h, k in ((9.5, 4.8, 5.6, 1), (13, 5.5, 6.4, 2), (-11, 5, 6, 0)): tree((x, y, 0), h, h*.36, k, *[('#e0912f', '#b8601f'), ('#cf5a3c', '#96382c'), ('#e2ac3a', '#c07c22')][k], trunk='#6a4a3c', leaf=.24, dens=55)
r2 = random.Random(3)
for i in range(260): x, y = r2.uniform(-9, 8), r2.uniform(-.5, 5.8); box((x, y, .045), (.11, .07, .008), mat(r2.choice(['#e0912f', '#cf5a3c', '#e2ac3a']), .5), 0, rot=(0, 0, r2.uniform(0, 6)))
area((0, -7, 9), (0, 2, 0), '#d6e2ff', 1500, 14, 8, gloss=False); area((0, -6, 3), (0, 3, 1.2), '#eef0ff', 260, 8, 3, gloss=False); sun((-.3, -.5, .8), '#cfdcff', 1.7, 20)
sky([(0, '#c9d3e8'), (.5, '#9fb0d2'), (1, '#8496c0')], 1.0, 1.)
LOOK.update(exp=.80, sat=1.12, wb=(.99, 1., 1.02), haze=(38, '#c3d0ea', .30, .8), shadow=(.13, .12, .28), bloom=.14)
L = dict(dir=[-.35, -.92], tint=[.95, .97, 1.0], shade=[.78, .78, .96], rim=[.9, .95, 1], rim_side=0, ambient=.75)
cam('wide', (-.9, -5.6, 1.5), (-.9, 4, 1.45), 30, None, None, None, L, dict(tum=(1.2, 1.2, 0), tree=(-3.6, 3.4, 0)), 'yard with rack and oak')
cam('mid', (1.6, -2.7, 1.05), (1.6, 4, .95), 31, None, None, None, L, dict(tum=(.8, 1.4, 0), c=(2.4, 1.4, 0)), 'at the rack')
cam('oak', (-3.6, -1.7, 1.42), (-3.6, 4, 1.42), 32, None, None, None, L, dict(s=(-3.4, 3.4, 0), b=(-4.8, 3.4, 0)), 'the oak')
go('rack')
