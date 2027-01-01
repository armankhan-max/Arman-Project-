from lib_b import *
# main street, golden afternoon. Shops y>=4.2 facing the camera, sidewalk y .6..4.2, road y<.45. Zebra crossing at x=-3.4
reset(); R = random.Random(31)
white = mat('#fbf6ea', .5); dkm = mat('#3a3a5c', .5); st = metal('#c3cbda', .32); gold = metal('#d9a441', .25)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, 2.4, -.06), (90, 3.7, .12), checker('#efe0c8', '#e4d2b6', .9, rough=.8, coat=.05, grout='#c4ae92', dirt=.12), 0); box((0, .50, -.05), (90, .20, .16), mat('#d6cbbc', .7), .02)
box((0, -6.4, -.16), (90, 13.6, .1), mat('#767e9c', .9, '#6a7190', ns=2, world=True), 0)
[box((x, -3.2, -.105), (1.5, .13, .012), mat('#ffd25a', .6), 0) for x in np.arange(-40, 41, 3.0) if not -5.4 < x < -1.4]
ZX = -3.4
for y in np.arange(-6.6, .3, .78): box((ZX, y, -.102), (2.6, .44, .014), white, 0)
box((ZX, .56, -.02), (2.5, .5, .10), mat('#ffd25a', .7, '#f0bf3f', ns=8), .02)
def post(x, y):
    cyl((x, y, 0), .05, 2.7, dkm, z0=True); cyl((x, y, 0), .12, .16, dkm, z0=True, r2=.07); box((x, y-.10, 2.42), (.34, .16, .62), mat('#f2b33d', .4, coat=.4), .04)
    for z, c in ((2.56, '#ff5648'), (2.28, '#3fae74')): box((x, y-.19, z), (.24, .02, .24), mat('#2b2a48', .4), .01); sph((x, y-.20, z), .085, emit(c, 3.4 if z > 2.4 else .5), scale=(1, .25, 1)); box((x+.18, y-.10, z), (.02, .12, .24), mat('#2b2a48', .4), .004); sph((x+.19, y-.10, z), .075, emit(c, 3.4 if z > 2.4 else .5), scale=(.25, 1, 1)); 
    box((x, y-.07, 1.12), (.13, .09, .2), mat('#f2b33d', .4), .02); cyl((x, y-.13, 1.12), .035, .02, st, rot=(math.pi/2, 0, 0))
post(-1.95, .78); post(-4.95, .78)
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
X = -21.
for w, h, c1, c2, aw, k, b in ((4.4, 6.0, '#c9694a', '#b35640', '#3fa9a0', 0, True), (4.0, 6.6, '#f0cf8f', '#e6bf78', '#e2574c', 2, False), (4.6, 6.0, '#a8c4d8', '#98b6cc', '#4f86d8', 3, False), (4.4, 6.6, '#c9694a', '#b35640', '#f2b33d', 0, True), (4.2, 6.0, '#f6c4b4', '#eeb4a4', '#3fa9a0', 2, False), (4.8, 6.4, '#f6dca8', '#efcf92', '#ee5f8a', 1, False), (4.2, 6.0, '#c9694a', '#b35640', '#3fa9a0', 3, True), (4.4, 6.6, '#a9d0c0', '#98c2b2', '#f08a3c', 0, False), (4.6, 6.0, '#f0cf8f', '#e6bf78', '#4f86d8', 2, False), (4.4, 6.6, '#c9694a', '#b35640', '#e2574c', 3, True)): shop(X, w, h, c1, c2, aw, k, b); X += w
A = [('#f0952c', '#c8601f'), ('#e2573a', '#b03a2c'), ('#f4bd3a', '#d98a22')]
for i, x in enumerate((-13.5, -8.2, 1.6, 7.4, 13)): tree((x, 1.15, 0), 4.0, 1.15, i+2, *A[i % 3], trunk='#7a5038', leaf=.17, dens=80); box((x, 1.15, .01), (.9, .9, .03), mat('#8a6a58', .9), .01)
def lamp(x): cyl((x, .92, 0), .045, 3.1, dkm, z0=True); cyl((x, .92, 0), .12, .3, dkm, z0=True, r2=.06); sph((x, .92, 3.24), .17, emit('#fff1c8', 1.6)); cyl((x, .92, 3.42), .13, .05, dkm)
[lamp(x) for x in (-10.8, -6.2, 10.4)]
box((9.6, 3.5, .45), (1.5, .4, .06), wood('#c98a4a', '#9a5e2c', 'x'), .015); [box((9.6+s*.6, 3.5, .22), (.06, .34, .44), dkm, .01) for s in (-1, 1)]
r2 = random.Random(3)
for i in range(170): x, y = r2.uniform(-12, 12), r2.uniform(.6, 4.0); box((x, y, .012), (.10, .065, .008), mat(r2.choice(['#f0952c', '#e2573a', '#f4bd3a']), .8), 0, rot=(r2.uniform(-.3, .3), r2.uniform(-.3, .3), r2.uniform(0, 6)))
# parked car across, far buildings at the end of the street
def far(x, c): box((x, 1, 3.5), (.4, 40, 7), mat(c, .8), 0)
for i, y in enumerate(np.arange(-22, 5, 4.4)): box((-33, y, 3.2+(i % 2)*.5), (4, 4.3, 6.4+(i % 2)), mat(['#f0cf8f', '#c9694a', '#a8c4d8', '#f6c4b4'][i % 4], .8), .03); [box((-30.9, y+g, z), (.1, .9, 1.2), white, .01) for g in (-1, 1) for z in (2, 4.3)]
for i, x in enumerate(np.arange(-30, 26, 4.6)): box((x, -17, 3+(i % 2)*.4), (4.5, 5, 6+(i % 2)*.8), mat(['#f6dca8', '#c9694a', '#a9d0c0', '#f6c4b4', '#a8c4d8'][i % 5], .8), .03); [box((x+g, -14.45, z), (1.1, .1, 1.2), white, .01) for g in (-1, 1) for z in (1.6, 4.3)]
sun((-.62, -.60, .52), '#ffd9a0', 5.0, 1.); area((0, -9, 5), (0, 3, 1), '#fff0dc', 640, 12, 4, gloss=False); area((9, 1.5, 4), (0, 2, 1), '#ffe8cc', 260, 4, 3, gloss=False)
sky([(0, '#fff0d4'), (.35, '#a9d6f4'), (1, '#5aa6e6')], .8, 1.)
for x, y, z, s, k in ((-60, 8, 18, 9, 1), (-70, -14, 24, 10, 2), (-6, 60, 26, 9, 3)): cloud((x, y, z), s, k)
LOOK.update(exp=.86, sat=1.14, wb=(1.02, 1., .97), haze=(70, '#ffeccc', .28, .8), shadow=(.15, .10, .24), bloom=.14)

# a cherry-red vintage convertible at the kerb, nose towards -x. Camera on the pavement. FG = the side nearest the pavement, people sit behind it
red = mat('#e0322f', .16, na=.12, coat=1, bump=0); crm = mat('#fff1da', .35, coat=.4); ch = metal('#dfe5ee', .14); tyre = mat('#2a2940', .8); wht = mat('#fffaf0', .5); lea = mat('#f7e3c0', .5, coat=.3)
side = [(-2.15, .36), (-1.72, .33), (-1.69, .55), (-1.55, .72), (-1.30, .78), (-1.05, .72), (-.91, .55), (-.88, .31), (.95, .31), (.98, .55), (1.12, .72), (1.37, .78), (1.62, .72), (1.76, .55), (1.79, .34), (2.22, .40), (2.34, .72), (2.36, 1.10), (1.9, 1.02), (1.3, .93), (.75, .88), (-.25, .86), (-.75, .95), (-1.5, .93), (-2.05, .84), (-2.2, .66)]
CX, CY = 4.7, -.72; G = (CX, CY, -.12)
def at(x, y, z): return (CX+x, CY+y, -.12+z)
def panel(y):
    prism(side, .10, red, at(0, y+.05, 0), (math.pi/2, 0, 0), .03)
    box(at(-.05, y+(.07 if y > 0 else -.07), .66), (1.75, .025, .035), ch, .008); box(at(1.75, y+(.07 if y > 0 else -.07), .84), (.9, .025, .035), ch, .008, rot=(0, -.06, 0)); box(at(-1.75, y+(.07 if y > 0 else -.07), .80), (.6, .025, .03), ch, .008)
    box(at(.55, y+(.08 if y > 0 else -.08), .76), (.17, .03, .035), ch, .01); box(at(.05, y, .885), (1.5, .12, .03), ch, .012)
    for q in (-1.30, 1.37):
        yy = y-(.06 if y > 0 else -.06); cyl(at(q, yy, .36), .36, .20, tyre, rot=(1.57, 0, 0), bevel=.06); k = .10 if y > 0 else -.10; cyl(at(q, yy+k, .36), .275, .03, wht, rot=(1.57, 0, 0), bevel=.01); cyl(at(q, yy+k*1.12, .36), .20, .03, ch, rot=(1.57, 0, 0), bevel=.012); cyl(at(q, yy+k*1.25, .36), .09, .03, red, rot=(1.57, 0, 0), bevel=.012)
    sph(at(2.36, y, .98), .075, mat('#ff3b30', .12, coat=1), scale=(1.2, .8, 1.4))
    box(at(-.55, y+(.16 if y > 0 else -.16), 1.02), (.07, .16, .10), ch, .04)
with into('NEAR'): panel(.78)
panel(-.78)
box(at(-1.43, 0, .74), (1.42, 1.50, .34), red, .14, seg=6); box(at(-1.43, 0, .925), (1.0, .10, .03), ch, .012); box(at(1.75, 0, .78), (1.05, 1.5, .36), red, .14, seg=6)
box(at(0, 0, .28), (3.0, 1.5, .10), mat('#5a2a33', .8), .02); box(at(-.74, 0, .84), (.16, 1.46, .20), red, .05, seg=4); [cyl(at(-.65, g, .88), .06, .03, crm, rot=(0, 1.57, 0)) for g in (-.5, -.3, -.1)]
for g in (-.38, .38): cushion(at(.28, g, .50), (.62, .66, .20), lea, puff=.25); cushion(at(.64, g, .82), (.20, .66, .58), lea, (0, .18, 0), .25)
torus = tube([(CX-.36+.02*math.cos(a), CY-.38+.19*math.cos(a), -.12+.95+.17*math.sin(a)) for a in np.linspace(0, 6.283, 30)[:-1]], .016, crm, True)
tube([at(-.36, -.38, .95), at(-.66, -.38, .85)], .018, ch)
# windscreen
W0_ = [at(-.72, -.70, .94), at(-.44, -.64, 1.36), at(-.44, .64, 1.36), at(-.72, .70, .94)]; tube(W0_, .022, ch); mesh(W0_, [(0, 1, 2, 3)], glass('#dff2f5', .03, .13)); tube([at(-.46, 0, 1.33), at(-.44, 0, 1.25)], .012, ch)
# front: grille, round lamps, bumpers
box(at(-2.17, 0, .60), (.10, 1.06, .24), mat('#2b2a48', .4), .05); [box(at(-2.22, 0, .52+i*.055), (.04, 1.02, .018), ch, .006) for i in range(4)]
for g in (-1, 1): cyl(at(-2.15, g*.64, .72), .145, .16, ch, rot=(0, 1.57, 0), bevel=.03); sph(at(-2.22, g*.64, .72), .115, emit('#fff3cf', 1.5), scale=(.5, 1, 1))
for q in (-2.30, 2.40): box(at(q, 0, .42), (.13, 1.74, .13), ch, .06, seg=5); [box(at(q, g*.45, .46), (.17, .09, .22), ch, .04, seg=4) for g in (-1, 1)]
L = dict(dir=[.55, -.80], tint=[1., .985, .95], shade=[.80, .76, .94], rim=[1, .95, .8], rim_side=0, ambient=.7)
area((CX-1, 5.5, 4.5), (CX, CY, .5), '#fff0dc', 420, 5, 3, gloss=True)
cam('car', (2.75, 4.05, 1.42), (4.30, -.9, .80), 27, None, None, {'fg': ['NEAR']}, L, dict(seatL=at(.28, .38, .58), seatR=at(.28, -.38, .58), stand=(3.4, 1.3, 0)), 'the convertible from the pavement; fg = near side')
go('townc')
