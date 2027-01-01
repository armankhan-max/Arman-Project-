from lib_b import *
# the sunny side of the gym: brick wall, crash mat airing on the gravel, trash can, equipment cart, bushes
reset(); R = random.Random(5)
white = mat('#fbf6ea', .5); stone = mat('#e9dcc4', .85, '#d9c8a8', ns=1.2, bump=.3, world=True); red = bricks('#c9694a', '#b35640', '#e6cdb0', soot=.05); path = mat('#e2d8c4', .85, '#d0c4aa', ns=1.1, bump=.25, bs=20, world=True); jn = mat('#b0a288', .9); gl = mat('#9fd0ee', .12, '#7fb6de', coat=1); grass = mat('#86bd4f', .95, '#6fa740', ns=1.4, world=True); dkm = mat('#3a3a5c', .5)
grav = mat('#cfc6b8', .95, '#b3a998', ns=6, bump=.6, bs=60, world=True); al = metal('#c9d0dc', .30, na=.08); blu = mat('#3f7fd8', .45, '#3672c8', ns=2, coat=.35); blud = mat('#2f62b4', .5); wh = mat('#fdfaf0', .5); wd = wood('#d59a56', '#a86a34', 'z', coat=.3); yel = mat('#f2b33d', .4, coat=.4); tl = mat('#2f8f8a', .45, coat=.3)
A_ = [('#f0952c', '#c8601f'), ('#e2573a', '#b03a2c'), ('#f4bd3a', '#d98a22')]; r2 = random.Random(3)
box((0, 14, -.06), (70, 60, .1), grass, 0); box((0, -1.6, -.04), (70, 4.4, .1), path, .01); [box((x, -1.6, .012), (.03, 4.4, .006), jn, 0) for x in np.arange(-16, 20, 1.6)]; box((0, .66, .02), (70, .12, .12), stone, .02)
# gravel strip along the wall
box((1.2, 4.15, -.015), (16.5, 2.3, .06), grav, .01); [sph((R.uniform(-6.8, 9.2), R.uniform(3.05, 5.1), .02), R.uniform(.02, .045), mat(R.choice(['#d9d0c2', '#b8ad9c', '#c7bcae', '#a89f92']), .9), scale=(1, 1, .6), n=1) for _ in range(520)]; box((1.2, 2.98, .03), (16.5, .09, .10), stone, .02)
# gym wall
box((1.2, 7.4, 2.7), (22, 4, 5.4), red, .03); box((1.2, 5.36, .30), (22, .1, .6), stone, .02); box((1.2, 5.36, 2.75), (22, .10, .20), white, .02); box((1.2, 5.3, 5.45), (22.6, .5, .30), white, .04)
for x in (-7.2, -4.0, -.8, 2.4, 5.6, 8.8):
    box((x, 5.34, 3.85), (2.1, .1, 1.5), white, .02); box((x, 5.29, 3.85), (1.9, .05, 1.3), gl, 0); [box((x+k*.48, 5.25, 3.85), (.05, .05, 1.3), white, .004) for k in (-1, 0, 1)]; box((x, 5.24, 3.05), (2.3, .2, .08), white, .01)
box((9.6, 5.32, 1.25), (1.9, .12, 2.5), white, .02); [box((9.6+s*.42, 5.25, 1.18), (.80, .08, 2.3), tl, .02) for s in (-1, 1)]
prism([(.0, .62), (.17, .20), (.60, .20), (.26, -.08), (.39, -.50), (0, -.25), (-.39, -.50), (-.26, -.08), (-.60, .20), (-.17, .20)], .05, yel, loc=(.8, 5.30, 1.86), rot=(math.pi/2, 0, 0))
[tube([(x, 5.2, 0), (x, 5.2, 5.3)], .06, tl) for x in (-5.6, 7.3)]
for x, y, h, k in ((-10.2, 4.6, 6., 0), (12.6, 5.0, 6.2, 1), (-14.5, 7, 6.6, 2)): tree((x, y, 0), h, h*.36, k+3, *A_[k], trunk='#7a5038', leaf=.24, dens=60)
[bush((x, y, .3), r, i+31, '#7ab04a', '#4f8a3a', leaf=.13, dens=120) for i, (x, y, r) in enumerate(((-4.9, 4.2, .78), (-3.9, 4.45, .70), (-6.1, 4.5, .66)))]
with into('BF'): [bush((x, y, .24), r, i+41, '#7ab04a', '#4f8a3a', leaf=.13, dens=130) for i, (x, y, r) in enumerate(((-5.3, 3.15, .52), (-4.45, 3.05, .56), (-3.65, 3.2, .48)))]
# trash can without its lid
with into('CAN'):
    cx, cy = -2.35, 3.45; lathe((cx, cy, 0), [(0, .02), (.27, .02), (.30, .30), (.315, .31), (.31, .34), (.33, .62), (.345, .63), (.34, .66), (.355, .88), (.375, .90), (.36, .92), (.335, .90), (.31, .5), (0, .3)], al, n=36); [box((cx+s*.37, cy, .66), (.03, .16, .05), dkm, .01) for s in (-1, 1)]; sph((cx-.08, cy, .74), .17, mat('#f4f0ff', .7), scale=(1, 1, .7)); sph((cx+.12, cy-.05, .74), .13, mat('#f2b33d', .7), scale=(1, 1, .7))
# the crash mat
with into('MT'):
    mx, my = 3.0, 3.55; box((mx, my, .20), (2.6, 1.35, .34), blu, .06, seg=4); box((mx, my, .385), (2.5, 1.25, .012), blu, .004); [box((mx+k*.86, my-.68, .20), (.06, .02, .30), wh, .004) for k in (-1, 0, 1)]; box((mx, my-.682, .33), (2.5, .012, .03), wh, .002); [tube([(mx+s*.55-.14, my-.69, .20), (mx+s*.55-.07, my-.75, .15), (mx+s*.55+.07, my-.75, .15), (mx+s*.55+.14, my-.69, .20)], .018, wh) for s in (-1, 1)]
# equipment cart
with into('CT'):
    cx, cy = 6.6, 3.15; fr = mat('#e2574c', .4, coat=.4)
    for x in (-.72, .72):
        for y in (-.36, .36): tube([(cx+x, cy+y, .14), (cx+x, cy+y, .98)], .028, fr); sph((cx+x, cy+y, .08), .085, dkm, scale=(1, .5, 1))
    for z in (.20, .62, .97): tube([(cx-.72, cy-.36, z), (cx+.72, cy-.36, z), (cx+.72, cy+.36, z), (cx-.72, cy+.36, z)], .024, fr, cyclic=True)
    box((cx, cy, .19), (1.42, .70, .04), dkm, .01); [tube([(cx-.72+.144*i, cy+s*.36, .2), (cx-.72+.144*i, cy+s*.36, .97)], .009, wh) for i in range(1, 10) for s in (-1, 1)]
    for i in range(15): x, y = cx-.52+(i % 5)*.24, cy-.18+(i//5 % 2)*.30; sph((x, y, .36+.24*(i//10)+(i % 2)*.04), .125, mat(['#f2b33d', '#ffffff', '#ff7a3a', '#7fd04a', '#4f86d8'][(i*2+i//5) % 5], .5))
    for i, (x, a) in enumerate(((.38, .10), (.54, -.03), (.62, .16))): # hockey sticks
        tube([(cx+x, cy+.12*i-.1, .3), (cx+x+a*1.2, cy+.12*i-.08, 1.42)], .024, wd); tube([(cx+x+a*1.2-.0, cy+.12*i-.08, 1.40), (cx+x+a*1.2+.05, cy+.12*i-.08, 1.52), (cx+x+a*1.2+.16, cy+.12*i-.08, 1.54), (cx+x+a*1.2+.24, cy+.12*i-.08, 1.46)], .030, wd)
for i in range(520): box((r2.uniform(-10, 13), r2.uniform(-3.6, 5.1), .03), (.11, .07, .008), mat(r2.choice(['#f0952c', '#e2573a', '#f4bd3a', '#d98a22']), .8), 0, rot=(r2.uniform(-.3, .3), r2.uniform(-.3, .3), r2.uniform(0, 6)))
sun((-.52, -.62, .62), '#ffe9c0', 5.0, 1.); area((0, -9, 5), (0, 4, 1), '#fff4e0', 640, 9)
sky([(0, '#e6f4ff'), (.4, '#8ccaf6'), (1, '#4f9fe8')], .75, 1.)
for x, y, z, s, k in ((-9, 40, 15, 8, 1), (12, 44, 18, 9, 2)): cloud((x, y, z), s, k)
LOOK.update(exp=.72, sat=1.14, wb=(1.01, 1., .99), haze=(60, '#eaf4ff', .22, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.6, -.78], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
M = dict(mat=(3.0, 3.55, .38), can=(-2.35, 3.45, 0), cart=(6.6, 3.15, 0), bush=(-4.5, 3.6, 0), a=(0, 0, 0))
B, C, K, T = {'bf': ['BF']}, {'ct': ['CT']}, {'can': ['CAN']}, {'mt': ['MT']}
cam('wide', (1.0, -7.6, 1.65), (1.0, 4, 1.35), 29, None, None, B, L, M, 'gym wall')
cam('l', (-2.4, -4.4, 1.35), (-2.4, 4, 1.15), 31, None, None, B, L, M, 'bushes and trash can')
cam('m', (2.4, -4.4, 1.35), (2.4, 4, 1.15), 31, None, None, T, L, M, 'crash mat')
cam('r', (5.0, -4.4, 1.35), (5.0, 4, 1.15), 31, None, None, C, L, M, 'cart')
cam('mat', (2.9, .35, .55), (2.9, 3.4, .22), 34, None, None, T, L, M, 'mat edge and gravel')
cam('cart', (6.5, -.5, 1.25), (6.6, 3.1, .86), 34, None, None, C, L, M, 'cart close')
cam('cu', (0, -1.2, 1.5), (.3, 8, 1.62), 55, 1.4, 2.0, None, L, M, 'soft wall')
go('gy')
