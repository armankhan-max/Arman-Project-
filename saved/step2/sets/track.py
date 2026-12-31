from lib_b import *
reset(); R = random.Random(2)
white = mat('#fbf6ea', .5); tr = mat('#d9583c', .85, '#c64c33', ns=3, bump=.35, bs=60, world=True); PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, 20, -.07), (80, 60, .1), mat('#86bd4f', .95, '#6fa740', ns=1.4, world=True), 0); box((0, 1.2, -.04), (80, 6.2, .1), tr, 0); [box((0, y, .012), (80, .07, .006), white, 0) for y in (-1.8, -.6, .6, 1.8, 3.0, 4.2)]
for i in range(12):
    for j in range(2): box((2.2+j*.22, -1.7+i*.5, .014), (.22, .5, .007), white if (i+j) % 2 else mat('#2f3152', .6), 0)
# finish arch, colours only
for y in (4.6,): box((2.32, y, 1.6), (.28, .28, 3.2), mat('#2f6fd0', .4, coat=.4), .03)
box((2.32, 1.25, 3.3), (.34, 7.0, .5), mat('#f2b33d', .4, coat=.4), .04); [box((2.14, -1.9+i*.45, 3.3), (.02, .225, .5), mat('#2f3152', .5), 0) for i in range(15)]
# stands with a crowd of dots
for k in range(6): box((0, 9+k*.8, .35+k*.42), (26, .8, .42), mat('#8fa3c8', .6), .02)
q = random.Random(5)
for k in range(6):
    for i in range(52):
        if q.random() < .82: x = -12.7+i*.5+q.uniform(-.1, .1); z = .56+k*.42; c = mat(q.choice(PC), .8); sph((x, 8.85+k*.8, z+.26), .20, c, scale=(1, .8, 1.25)); sph((x, 8.80+k*.8, z+.66), .155, mat('#fff8f2', .6))
for i in range(9): x = -12+i*3; cyl((x, 13.8, 0), .05, 5.2, white, z0=True); prism([(0, 0), (1.1, -.3), (0, -.6)], .02, mat(PC[i % 8], .7), loc=(x, 13.8, 5.1), rot=(math.pi/2, 0, 0))
for x, h, k in ((-17, 7, 0), (17, 7, 1), (-22, 8, 2), (23, 8, 0)): tree((x, 16, 0), h, h*.36, k, *[('#f0952c', '#c8601f'), ('#e2573a', '#b03a2c'), ('#f4bd3a', '#d98a22')][k], trunk='#7a5038', leaf=.26, dens=50)
sun((-.5, -.62, .62), '#ffe9c0', 5.0, 1.); area((0, -9, 5), (0, 4, 1), '#fff4e0', 600, 9); sky([(0, '#e6f4ff'), (.4, '#8ccaf6'), (1, '#4f9fe8')], .75, 1.); cloud((-9, 40, 15), 8, 1); cloud((12, 44, 18), 9, 2)
LOOK.update(exp=.72, sat=1.14, wb=(1.01, 1., .99), haze=(60, '#eaf4ff', .22, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.6, -.78], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
cam('side', (.6, -5.6, 1.35), (.6, 4, 1.25), 31, None, None, None, L, dict(k=(0, 1.2, 0), line=(2.3, 1.2, 0)), 'finish line')
go('track')
