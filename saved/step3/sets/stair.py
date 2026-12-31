from lib_b import *
# hallway at the foot of the stairwell. Back wall y=2, wide opening x -1.25..1.25 with red steps going up to a landing window
reset(); R = random.Random(12)
st = metal('#c3cbda', .36, na=.06); dkm = mat('#3a3a5c', .5); cream = mat('#f7eddd', .8, '#efe1c9', ns=.7, bump=.15, bs=16, world=True); mint = mat('#7fb7a4', .55, '#6fa795', ns=1, coat=.25, world=True); white = mat('#fbf6ea', .45); peach = mat('#f8d9b4', .8, '#f1caa0', ns=.6, world=True)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']; oakw = wood('#c98a4a', '#9a5e2c', 'x'); red = mat('#e2574c', .45, coat=.35); red2 = mat('#c9463f', .5, coat=.2)
box((0, -.1, -.05), (16, 4.6, .1), checker('#efe6d6', '#a9cfc6', .5, rough=.16, coat=.65, grout='#8f9a9a', dirt=.1), 0)
OW = 1.35; H = 3.2; WT = .3
for a, b in ((-8, -OW), (OW, 8)): box(((a+b)/2, 2+WT/2, H/2), (b-a, WT, H), cream, 0); box(((a+b)/2, 1.98, .5), (b-a, .06, 1.0), mint, 0); box(((a+b)/2, 1.955, 1.03), (b-a, .09, .07), oakw, .01); box(((a+b)/2, 1.95, .06), (b-a, .08, .12), dkm, .01)
box((0, 2+WT/2, 2.92), (2*OW, WT, .56), cream, 0)
for s in (-1, 1): box((s*(OW+.04), 2.1, 1.32), (.14, .5, 2.64), red, .02)
box((0, 2.1, 2.68), (2*OW+.22, .5, .14), red, .02)
# steps
n = 9; rise = .17; run = .29
for i in range(n): box((0, 2.55+i*run+.4, (i+1)*rise/2), (2*OW, run+.8, (i+1)*rise), red2, .008); box((0, 2.55+i*run+.02, (i+1)*rise+.002), (2*OW, .07, .02), mat('#ffd25a', .5), .004); box((0, 2.55+i*run-.004, (i+.5)*rise), (2*OW, .012, rise-.02), red, 0)
LY = 2.55+n*run; LZ = n*rise
box((0, LY+.8, LZ/2), (2*OW, 1.8, LZ), mat('#efe6d6', .3, coat=.4), 0); box((0, LY+1.62, 3.0), (2*OW+.6, .2, 6), peach, 0)
for s in (-1, 1): box((s*(OW+.08), 4.4, 2.4), (.16, 5.2, 4.8), peach, 0); box((s*(OW-.01), 4.4, 0.9), (.04, 5.2, .02), white, 0); tube([(s*(OW-.12), 2.35, .95), (s*(OW-.12), 2.6, 1.02), (s*(OW-.12), LY, LZ+.98), (s*(OW-.12), LY+.5, LZ+.98)], .032, metal('#d9a441', .24)); [tube([(s*(OW-.12), 2.55+i*run, (i+1)*rise+.86), (s*(OW-.01), 2.55+i*run, (i+1)*rise+.80)], .014, st) for i in (1, 4, 7)]
# landing window, autumn outside, plant
wz = LZ+1.42; box((0, LY+1.50, wz), (1.75, .08, 1.55), white, .02); box((0, LY+1.45, wz), (1.58, .03, 1.38), emit('#cfeaff', 3.0), 0); [sph((a, LY+1.44, wz-.68+b), rr, emit(cc, .85), scale=(1, .03, 1)) for a, b, rr, cc in ((-.52, .1, .28, '#f0a040'), (-.14, .06, .24, '#e2763a'), (.22, .12, .3, '#f4b848'), (.6, .07, .25, '#e2763a'))]
for z in (0,): box((0, LY+1.42, wz), (.05, .04, 1.4), white, .006); box((0, LY+1.42, wz), (1.6, .04, .05), white, .006)
box((0, LY+1.38, wz-.78), (1.85, .24, .05), white, .012)
lathe((.95, LY+1.15, LZ), [(0, 0), (.15, 0), (.19, .28), (.17, .28), (0, .24)], mat('#4f86d8', .4, coat=.4)); [sph((.95+R.uniform(-.17, .17), LY+1.15+R.uniform(-.12, .12), LZ+.42+R.uniform(0, .42)), .12, mat('#4f9d5a', .7), scale=(1, 1, 1.4)) for _ in range(13)]
# stairs pictogram on a round sign (no words)
def sign(x, z):
    cyl((x, 1.965, z), .19, .03, mat('#3f7fc4', .4, coat=.4), rot=(math.pi/2, 0, 0)); [box((x-.085+i*.057, 1.945, z-.075+i*.028), (.057, .012, .035+i*.056), white, .002) for i in range(4)]
sign(-1.85, 1.78)
# lockers left, art board and bench right
def lockers(xa, k, c, w=.42):
    for i in range(k):
        x = xa+(i+.5)*w; y = 2-.21; f = y-.215
        box((x, y, 1.03), (w-.015, .42, 1.96), mat(c, .38, coat=.4, na=.15), .015); box((x, f, 1.03), (w-.06, .02, 1.86), mat(dark(c, .94), .35, coat=.5), .012)
        for j in range(4): box((x, f-.014, 1.7+j*.05), (.2, .012, .014), dkm, .003); box((x, f-.014, .25+j*.05), (.2, .012, .014), dkm, .003)
        box((x+.12, f-.02, 1.05), (.035, .035, .13), st, .008)
    box((xa+k*w/2, 1.79, 2.06), (k*w, .44, .1), mat(dark(c, .8), .5), .01); box((xa+k*w/2, 1.8, .03), (k*w, .38, .06), dkm, 0)
lockers(-5.85, 8, '#3f7fc4'); lockers(4.1, 8, '#3f7fc4')
bx = 2.72; box((bx, 1.97, 1.82), (1.75, .05, 1.1), oakw, .015); box((bx, 1.94, 1.82), (1.63, .03, .98), mat('#5fa07c', .95, '#4c8a68', ns=20), 0); r = random.Random(4)
for i in range(6):
    xx = bx-.54+(i % 3)*.54; zz = 2.06-(i//3)*.47; box((xx, 1.92, zz), (.42, .006, .38), mat(['#fff8ea', '#cfe8f8', '#ffe9a8', '#ffd3cc', '#dcd2fa', '#fff8ea'][i], .8), 0, rot=(0, r.uniform(-.08, .08), 0))
    for _ in range(4): sph((xx+r.uniform(-.13, .13), 1.915, zz+r.uniform(-.1, .1)), r.uniform(.035, .08), mat(r.choice(PC), .7), scale=(1, .05, 1))
    sph((xx, 1.91, zz+.16), .014, mat(r.choice(PC), .3))
box((bx, 1.62, .44), (1.7, .36, .06), oakw, .015); [box((bx+s*.68, 1.62, .21), (.06, .3, .42), dkm, .01) for s in (-1, 1)]
box((0, -.1, 3.25), (16, 4.6, .1), mat('#fbf6ec', .9), 0)
for x in (-4.8, -2.4, 0, 2.4, 4.8): box((x, -.1, 3.16), (1.3, .5, .07), st, .02); box((x, -.1, 3.12), (1.2, .4, .02), emit('#fff6e2', 5), .005)
for x in np.arange(-6, 7, 3.): area((x, -.2, 3.0), (x, 0, 0), '#fff4e2', 88, 2.6, 1.2, gloss=False)
area((0, -5.2, 2.4), (0, 2, .9), '#fff6ea', 170, 5.5, 2.4, gloss=False); area((0, LY+1.2, LZ+1.6), (0, 2.2, .4), '#fff0d2', 120, 1.6, 1.4, gloss=False); area((0, 4.4, 4.6), (0, 4.4, 0), '#fff4e2', 90, 1.8, gloss=False)
sky([(0, '#dff0ff'), (1, '#7fc0f4')], .55, 1.)
LOOK.update(exp=.80, sat=1.14, wb=(1.0, 1., 1.0), haze=(40, '#fff0d8', .12, .8), shadow=(.14, .10, .24), bloom=.14)
L = dict(dir=[-.5, -.82], tint=[1., 1., 1.], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
cam('mid', (.25, -4.1, 1.42), (.25, 2, 1.16), 31, None, None, None, L, dict(tum=(-.8, .4, 0), maya=(.7, .5, 0)), 'foot of the stairs')
cam('cu', (-.3, -2.2, 1.5), (.9, 4, 1.62), 48, .9, 1.7, None, L, dict(), 'soft')
go('stair')
