from lib_b import *
# corner store on a golden afternoon: big window, awning, fruit crates; a long brick side wall to the right; curb, muddy gutter
reset(); R = random.Random(31)
white = mat('#fbf6ea', .5); dkm = mat('#3a3a5c', .5); st = metal('#c3cbda', .32); gold = metal('#d9a441', .25)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, 2.4, -.06), (90, 3.9, .12), checker('#efe0c8', '#e4d2b6', .9, rough=.8, coat=.05, grout='#c4ae92', dirt=.12), 0); box((0, .40, -.05), (90, .20, .16), mat('#d6cbbc', .7), .02)
box((0, -6.6, -.16), (90, 13.8, .1), mat('#767e9c', .9, '#6a7190', ns=2, world=True), 0)
[box((x, -3.6, -.105), (1.5, .13, .012), mat('#ffd25a', .6), 0) for x in np.arange(-40, 41, 3.0)]
# muddy gutter: puddle along the curb with a grate
mud = mat('#6a4430', .42, '#4e3024', ns=3, coat=.35, bump=.25, bs=20, world=True)
lathe((2.7, -.18, -.112), [(0, .035), (.55, .032), (.80, .018), (.95, .0)], mud, scale=(1.75, .48, 1)); lathe((1.2, -.10, -.112), [(0, .03), (.3, .025), (.45, 0)], mud, scale=(1.5, .4, 1))
box((4.6, -.05, -.105), (.8, .42, .02), dkm, .01); [box((4.28+i*.13, -.05, -.092), (.05, .36, .02), mat('#1c1830', .6), .004) for i in range(6)]
def shop(x0, w, h, c1, c2, awn, kind=0, brick=True):
    x = x0+w/2; y = 4.25; m = bricks(c1, c2, '#f0dcc4', soot=.03) if brick else mat(c1, .8, c2, ns=.8, world=True)
    box((x, y+2.5, h/2), (w-.02, 5, h), m, .02); box((x, y-.10, h+.02), (w+.06, .5, .28), white, .03); box((x, y-.05, 3.35), (w-.1, .24, .22), white, .02)
    box((x, y-.03, 1.6), (w-.36, .12, 3.2), mat(dark(awn, .86), .45, coat=.3), .02); dw = 1.02; ddx = x0+w-.32-dw/2; ww = w-.36-dw-.42; wx = x0+.30+ww/2
    box((wx, y-.10, 1.62), (ww, .06, 1.86), white, .02); box((wx, y-.13, 1.62), (ww-.14, .03, 1.72), emit('#ffe9bd', 1.15), 0); box((wx, y-.14, .38), (ww, .06, .48), mat(dark(awn, .7), .5), .015)
    box((ddx, y-.10, 1.24), (dw, .06, 2.4), white, .015); box((ddx, y-.13, 1.2), (dw-.16, .04, 2.24), mat(awn, .4, coat=.4), .012); box((ddx, y-.16, 1.5), (dw-.36, .02, 1.3), emit('#ffe9bd', 1.1), 0); tube([(ddx-dw*.33, y-.20, 1.0), (ddx-dw*.33, y-.20, 1.34)], .014, gold)
    n = int(w/.36)
    for i in range(n): box((x0+.18+(i+.5)*(w-.36)/n, y-.62, 2.90), ((w-.36)/n, 1.12, .04), mat(awn if i % 2 else '#fff8ea', .7), .004, rot=(.42, 0, 0)); prism([(-(w-.36)/n/2, .08), ((w-.36)/n/2, .08), ((w-.36)/n/2*.8, -.10), (0, -.15), (-(w-.36)/n/2*.8, -.10)], .02, mat(awn if i % 2 else '#fff8ea', .7), loc=(x0+.18+(i+.5)*(w-.36)/n, y-1.14, 2.62), rot=(math.pi/2, 0, 0))
    if h > 4.4:
        for j in range(max(1, int(w/1.7))): xx = x0+(j+.5)*w/max(1, int(w/1.7)); box((xx, y-.03, 4.65), (1.0, .12, 1.5), white, .02); box((xx, y-.08, 4.65), (.82, .04, 1.32), mat('#8fc6ea', .12, '#79b2dc', coat=1), 0); box((xx, y-.11, 4.65), (.05, .03, 1.32), white, 0); box((xx, y-.16, 3.84), (1.1, .24, .10), white, .012); [sph((xx+R.uniform(-.42, .42), y-.2, 3.98), .10, mat(R.choice(['#e2574c', '#ee8fb0', '#7fb04a', '#7fb04a']), .7)) for _ in range(7)]
    if kind == 1:   # bubble tea: a giant cup over the door, cups in the window
        def cupg(cx, cy, cz, s, em=0):
            tea = mat('#f3b98a', .3, coat=.5); lathe((cx, cy, cz), [(0, 0), (.30*s, 0), (.40*s, .86*s), (0, .86*s)], tea); [sph((cx+.24*s*math.sin(k*1.9)*.95, cy-.27*s+.06*s*math.cos(k*3), cz+.09*s+.085*s*(k % 3)), .058*s, mat('#4a2a3a', .25, coat=.8)) for k in range(12)]; lathe((cx, cy, cz+.86*s), [(.43*s, 0), (.43*s, .05*s), (.36*s, .16*s), (.2*s, .24*s), (0, .26*s)], mat('#fffdf6', .2, coat=.8)); tube([(cx+.05*s, cy, cz+.9*s), (cx+.17*s, cy, cz+1.52*s)], .045*s, mat('#ee5f8a', .4, coat=.4)); 
            [sph((cx+g*.12*s, cy-.345*s, cz+.52*s), .028*s, dkm) for g in (-1, 1)]; tube([(cx-.06*s, cy-.352*s, cz+.44*s), (cx, cy-.355*s, cz+.41*s), (cx+.06*s, cy-.352*s, cz+.44*s)], .010*s, dkm)
        cupg(ddx, y-.75, 3.42, 1.05); [cupg(wx-ww*.32+i*ww*.32, y-.30, .72, .52) for i in range(3)]
    elif kind == 2: [box((wx-ww*.34+i*ww*.17, y-.28, .86+.12*(i % 2)), (.16, .14, .44+.24*(i % 2)), mat(PC[(i*3) % 8], .5), .03) for i in range(5)]
    elif kind == 3: [lathe((wx-ww*.34+i*ww*.17, y-.30, .64), [(0, 0), (.09, 0), (.12, .2), (.1, .2), (0, .17)], mat(PC[i], .5)) for i in range(5)]; [sph((wx-ww*.34+i*ww*.17+R.uniform(-.07, .07), y-.30, .92+R.uniform(0, .3)), .085, mat(R.choice(PC), .6)) for i in range(5) for _ in range(6)]
    else: [sph((wx-ww*.34+i*ww*.17, y-.28, .82), .13, mat(PC[(i*2+1) % 8], .5)) for i in range(5)]

def awnstripe(x0, w, y, col):
    n = int(w/.36)
    for i in range(n): xx = x0+(i+.5)*w/n; m = mat(col if i % 2 else '#fff8ea', .7); box((xx, y-.62, 2.98), (w/n, 1.25, .04), m, .004, rot=(.42, 0, 0)); prism([(-w/n/2, .08), (w/n/2, .08), (w/n/2*.8, -.10), (0, -.15), (-w/n/2*.8, -.10)], .02, m, loc=(xx, y-1.20, 2.67), rot=(math.pi/2, 0, 0))
# the store: x -4.6 .. 1.6, facing the camera
Y = 4.3; tq = '#2f9fa0'
box((-1.5, Y+2.6, 2.3), (6.2, 5, 4.6), mat('#f3d9a4', .8, '#ecca8c', ns=.8, world=True), .02); box((-1.5, Y-.06, 4.62), (6.4, .5, .26), white, .03); box((-1.5, Y-.03, 1.62), (6.0, .12, 3.24), mat(tq, .45, coat=.3), .02)
box((-2.35, Y-.10, 1.72), (3.9, .06, 1.96), white, .02); box((-2.35, Y-.13, 1.72), (3.76, .03, 1.82), emit('#ffe9bd', 1.1), 0); box((-2.35, Y-.14, .38), (3.9, .06, .56), mat(dark(tq, .75), .5), .015); [box((-2.35+g*.95, Y-.15, 1.72), (.05, .04, 1.82), white, .006) for g in (-1, 0, 1)]
for z in (.86, 1.42, 1.98):   # shelves with goods in the window
    box((-2.35, Y-.17, z-.03), (3.7, .10, .03), white, .004)
    for i in range(17):
        x = -4.08+i*.216; c_ = PC[(i*3+int(z*10)) % 8]; h = .20+.14*((i*7+int(z*9)) % 3)/2
        (cyl((x, Y-.20, z-.01), .065, h, mat(c_, .4, coat=.4), z0=True) if (i+int(z*5)) % 3 else box((x, Y-.20, z-.01+h/2), (.15, .08, h), mat(c_, .5), .02)); 
box((.55, Y-.10, 1.28), (1.2, .06, 2.5), white, .015); box((.55, Y-.13, 1.24), (1.04, .04, 2.34), mat('#e2574c', .4, coat=.4), .012); box((.55, Y-.16, 1.52), (.80, .02, 1.42), emit('#ffe9bd', 1.1), 0); tube([(.14, Y-.20, 1.0), (.14, Y-.20, 1.4)], .016, gold)
awnstripe(-4.6, 6.2, Y-.02, '#e2574c')
# sign: a shopping basket with fruit (no words)
box((-1.5, Y-.20, 3.92), (3.2, .14, .92), mat('#e2574c', .4, coat=.4), .06); box((-1.5, Y-.28, 3.92), (3.04, .02, .78), mat('#fff3da', .5), .04)
prism([(-.34, .10), (.34, .10), (.24, -.24), (-.24, -.24)], .05, mat('#2f9fa0', .5), loc=(-1.5, Y-.31, 3.90), rot=(math.pi/2, 0, 0)); tube([(-1.76, Y-.33, 4.0), (-1.68, Y-.33, 4.22), (-1.32, Y-.33, 4.22), (-1.24, Y-.33, 4.0)], .022, mat('#2f9fa0', .5)); [sph((-1.5+dx, Y-.33, 4.05), .085, mat(c_, .5), scale=(1, .4, 1)) for dx, c_ in ((-.2, '#e2574c'), (0, '#f2b33d'), (.2, '#7fb04a'))]
[sph((x_, Y-.31, 3.92), .15, mat(c_, .5), scale=(1, .3, 1)) for x_, c_ in ((-2.6, '#ee8fb0'), (-.4, '#7fb04a'))]
# fruit stand and ice box out front
for i, c_ in enumerate(('#e2574c', '#f2b33d', '#7fb04a', '#f08a3c')):
    x = -4.1+i*.62; box((x, Y-.66, .42), (.56, .62, .12), wood('#d8a060', '#a86a34', 'x', planks=(.1, 2), gap='#6a4020'), .01, rot=(.34, 0, 0)); box((x, Y-.52, .20), (.54, .4, .40), wood('#c98a4a', '#9a5e2c', 'x', planks=(.1, 2), gap='#6a4020'), .01); [sph((x-.19+.127*j+R.uniform(-.01, .01), Y-.84+.15*k, .50+.052*k), .075, mat(c_, .35, coat=.5)) for j in range(4) for k in range(4)]
box((1.34, Y-.45, .52), (.46, .62, 1.0), mat('#4f86d8', .35, coat=.6), .04); box((1.34, Y-.45, 1.04), (.48, .64, .06), white, .02); sph((1.34, Y-.77, .62), .13, white, scale=(1, .1, 1))
# side building with the brick wall: x 1.7 .. 9.5
br = bricks('#c9694a', '#b35640', '#f0dcc4', w=.30, h=.10, ms=.010, soot=.05)
box((5.6, 3.82, 2.4), (7.8, .4, 4.8), br, .01); box((5.6, 3.58, 4.75), (8.0, .5, .24), white, .03); box((5.6, 3.60, .11), (7.8, .08, .30), mat('#cfc0ae', .8), .01)
tube([(2.05, 3.55, .05), (2.05, 3.55, 4.7)], .055, mat('#3a8f8d', .5)); [box((2.05, 3.57, z), (.18, .06, .07), dkm, .01) for z in (.9, 2.4, 3.9)]
box((7.9, 3.58, 2.2), (1.0, .10, 1.2), white, .02); box((7.9, 3.54, 2.2), (.84, .04, 1.04), mat('#8fc6ea', .12, '#79b2dc', coat=1), 0); box((7.9, 3.51, 2.2), (.05, .03, 1.04), white, 0); box((7.9, 3.42, 1.55), (1.2, .34, .12), white, .012); [sph((7.9+r_*.13-.4, 3.42, 1.70), .11, mat(PC[r_ % 2*5], .7)) for r_ in range(7)]
def flyer(x, z, bg, fn, r=0): box((x, 3.605, z), (.44, .012, .58), mat(bg, .8), 0, rot=(0, r, 0)); fn(x, z)
flyer(3.0, 1.95, '#fff3da', lambda x, z: [sph((x, 3.595, z), .13, mat('#ee5f8a', .6), scale=(1, .06, 1)), sph((x, 3.59, z), .06, mat('#fff3da', .6), scale=(1, .06, 1))], .05); flyer(3.55, 2.05, '#a9d8f0', lambda x, z: [prism([(-.13, -.12), (.13, -.12), (0, .15)], .01, mat('#f2b33d', .6), loc=(x, 3.595, z), rot=(math.pi/2, 0, 0))], -.06)
# neighbours to the left so the street goes on; corner to the right
X = -21.
 
for w, h, c1, c2, aw, k, b in ((4.4, 6.0, '#c9694a', '#b35640', '#3fa9a0', 0, True), (4.0, 6.6, '#f6c4b4', '#eeb4a4', '#4f86d8', 2, False), (4.2, 6.0, '#a8c4d8', '#98b6cc', '#f2b33d', 3, False), (3.7, 6.6, '#a9d0c0', '#98c2b2', '#ee5f8a', 2, False)): shop(X, w, h, c1, c2, aw, k, b); X += w
A = [('#f0952c', '#c8601f'), ('#e2573a', '#b03a2c'), ('#f4bd3a', '#d98a22')]
for i, x in enumerate((-9.2, -5.4, 11.5)): tree((x, 1.05, 0), 4.0, 1.15, i+2, *A[i % 3], trunk='#7a5038', leaf=.17, dens=80); box((x, 1.05, .01), (.9, .9, .03), mat('#8a6a58', .9), .01)
def lamp(x): cyl((x, .92, 0), .045, 3.1, dkm, z0=True); cyl((x, .92, 0), .12, .3, dkm, z0=True, r2=.06); sph((x, .92, 3.24), .17, emit('#fff1c8', 1.6)); cyl((x, .92, 3.42), .13, .05, dkm)
lamp(-7.2); lamp(9.9)
cyl((8.9, 1.0, 0), .16, .62, mat('#e2574c', .4, coat=.5), z0=True); sph((8.9, 1.0, .66), .17, mat('#e2574c', .4, coat=.5)); [cyl((8.9+g*.17, 1.0, .46), .06, .08, mat('#ffd25a', .4), rot=(0, math.pi/2, 0)) for g in (-1, 1)]
r2 = random.Random(3)
for i in range(120): x, y = r2.uniform(-12, 11), r2.uniform(.55, 4.0); box((x, y, .012), (.10, .065, .008), mat(r2.choice(['#f0952c', '#e2573a', '#f4bd3a']), .8), 0, rot=(r2.uniform(-.3, .3), r2.uniform(-.3, .3), r2.uniform(0, 6)))
for i, y in enumerate(np.arange(-22, 5, 4.4)): box((-33, y, 3.2+(i % 2)*.5), (4, 4.3, 6.4+(i % 2)), mat(['#f0cf8f', '#c9694a', '#a8c4d8', '#f6c4b4'][i % 4], .8), .03); [box((-30.9, y+g, z), (.1, .9, 1.2), white, .01) for g in (-1, 1) for z in (2, 4.3)]
sun((-.62, -.60, .52), '#ffd9a0', 5.0, 1.); area((0, -9, 5), (0, 3, 1), '#fff0dc', 640, 12, 4, gloss=False); area((9, 1.5, 4), (0, 2, 1), '#ffe8cc', 200, 4, 3, gloss=False)
sky([(0, '#fff0d4'), (.35, '#a9d6f4'), (1, '#5aa6e6')], .8, 1.)
for x, y, z, s, k in ((-60, 8, 18, 9, 1), (-70, -14, 24, 10, 2), (-6, 60, 26, 9, 3)): cloud((x, y, z), s, k)
LOOK.update(exp=.86, sat=1.14, wb=(1.02, 1., .97), haze=(70, '#ffeccc', .28, .8), shadow=(.15, .10, .24), bloom=.14)
L = dict(dir=[-.62, -.76], tint=[1., .985, .95], shade=[.80, .76, .94], rim=[1, .95, .8], rim_side=0, ambient=.7)
cam('wide', (-.6, -5.8, 1.55), (-.6, 4, 1.66), 30, None, None, None, L, dict(kira=(-.9, 2.0, 0), a=(-2.4, 2.4, 0), b=(.6, 2.4, 0), tum=(1.6, 1.8, 0)), 'the store')
cam('crew', (-1.0, -2.3, 1.20), (-1.0, 4, 1.42), 30, None, None, None, L, dict(kira=(-1.0, 1.8, 0)), 'the crew, low and wide')
cam('wall', (4.7, -2.2, 1.45), (4.7, 4, 1.42), 32, None, None, None, L, dict(tum=(4.7, 3.2, 0), kira=(3.9, 2.7, 0)), 'against the bricks')
cam('gut', (2.4, -2.9, .55), (2.4, 1.6, .28), 30, None, None, None, L, dict(tum=(3.4, 1.4, 0), bag=(2.6, -.2, -.1)), 'gutter, low')
cam('long', (8.4, 1.6, 1.55), (-10, 2.2, 1.20), 30, None, None, None, L, dict(tum=(4.0, 2.6, 0), far=(-4, 2.2, 0)), 'down the block')
go('corner')
