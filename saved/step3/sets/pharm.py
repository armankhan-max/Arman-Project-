from lib_b import *
# small old pharmacy: 'ext' the front on Elm street in the rain, the others inside (warm)
reset(); R = random.Random(8); EXT = 'ext' in (sys.argv[2] if len(sys.argv) > 2 else '')
white = mat('#fbf6ea', .45, coat=.2); dkm = mat('#3a3a5c', .45); gold = metal('#d9a441', .25); GR = '#3fa07c'; green = mat(GR, .4, coat=.4); dg = mat('#2c7560', .45, coat=.3)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
def cross(x, y, z, s, e=0, d=.06):
    m = emit('#52e0a0', e) if e else green; box((x, y, z), (s, d, s*.34), m, .02); box((x, y, z), (s*.34, d, s), m, .02)
def bott(x, y, z, k, r, h, c): cyl((x, y, z), r, h, mat(c, .18, coat=.8), z0=True, bevel=.012); cyl((x, y, z+h), r*.72, h*.24, white, z0=True, bevel=.006); cyl((x, y, z+h*.25), r*1.02, h*.42, mat('#fff6e2', .5), z0=True)
def stock(x0, x1, y, z, q, hmax=.26):
    x = x0+.05
    while x < x1-.08:
        k = q.random(); c = q.choice(PC)
        if k < .42: r = q.uniform(.035, .055); h = q.uniform(.12, hmax*.75); bott(x+r, y, z, 0, r, h, q.choice(['#c9803a', '#c9803a', '#a8552c', c])); x += 2*r+.015
        elif k < .85: w = q.uniform(.07, .16); h = q.uniform(.09, hmax*.9); box((x+w/2, y, z+h/2), (w, .12, h), mat(c, .5), .006); box((x+w/2, y-.063, z+h*.55), (w*.55, .004, h*.28), white, 0); x += w+.012
        elif k < .94: w = .16; [box((x+w/2, y, z+.03+i*.06), (w, .13, .054), mat(PC[(i*3+int(x*7)) % 8], .5), .005) for i in range(3)]; x += w+.02
        else: lathe((x+.07, y, z), [(0, 0), (.06, 0), (.07, .1), (.05, .17), (.03, .19), (.03, .22), (0, .22)], glass('#a8dcd0')); x += .16
if EXT:
    box((0, 2.4, -.06), (60, 3.9, .12), checker('#b4b2c6', '#a4a2ba', .9, rough=.22, coat=.7, grout='#8482a0', dirt=.15), 0); box((0, .40, -.04), (60, .20, .16), mat('#c0c2d0', .4, coat=.5), .02); box((0, -6.6, -.16), (60, 13.8, .1), mat('#4b5272', .16, '#3f4566', ns=1.6, world=True, coat=.9), 0)
    for x, y, r_, z in ((-1.7, 1.5, .55, .002), (1.9, 1.2, .5, .002), (.2, .95, .34, .002), (4.1, 1.8, .5, .002), (-4.4, 1.7, .6, .002)): lathe((x, y, z), [(0, .008), (r_*.8, .008), (r_, 0)], mat('#93a8d0', .03, coat=1.), scale=(1.5, .5, 1))
    red = bricks('#a85c4c', '#8f463e', '#d0c0b4', soot=.05); box((0, 6.8, 3.3), (9.2, 5, 6.6), red, .03); box((0, 4.26, 3.42), (9.3, .3, .3), white, .03); box((0, 4.2, 6.6), (9.5, .5, .32), white, .03)
    box((0, 4.24, 1.65), (8.6, .16, 3.3), dg, .02)
    # windows left and right, door in the middle
    for s in (-1, 1):
        cx = s*2.55; box((cx, 4.14, 1.78), (3.0, .06, 2.16), white, .02); box((cx, 4.11, 1.78), (2.84, .03, 2.0), emit('#ffe2a4', 1.35), 0); box((cx, 4.06, .42), (3.0, .1, .5), green, .02); box((cx, 4.02, .79), (2.9, .22, .05), white, .01); q = random.Random(4+s); stock(cx-1.3, cx+1.3, 4.00, .82, q, .34); box((cx, 4.05, 1.62), (2.8, .16, .035), white, .005); stock(cx-1.3, cx+1.3, 4.03, 1.64, q, .30); box((cx, 4.06, 1.9), (.05, .05, 1.96), white, .005) if 0 else None
    box((0, 4.14, 1.32), (1.5, .08, 2.6), white, .02); box((0, 4.09, 1.28), (1.24, .05, 2.42), green, .015); box((0, 4.06, 1.42), (.98, .03, 1.94), emit('#ffe8b8', 1.5), 0); tube([(-.40, 4.02, 1.05), (-.40, 3.96, 1.08), (-.40, 3.96, 1.42), (-.40, 4.02, 1.45)], .018, gold); box((0, 3.7, .012), (1.3, .7, .02), mat('#5a6a58', .9, ns=30), .01); box((0, 4.0, .05), (1.6, .3, .1), mat('#c0c2d0', .4, coat=.4), .015)
    n = 24
    for i in range(n): x = -4.3+(i+.5)*8.6/n; c = mat(GR if i % 2 else '#fff8ea', .55, coat=.3); box((x, 3.66, 3.04), (8.6/n, 1.15, .04), c, .004, rot=(.42, 0, 0)); prism([(-8.6/n/2, .08), (8.6/n/2, .08), (8.6/n/2*.8, -.10), (0, -.15), (-8.6/n/2*.8, -.10)], .02, c, loc=(x, 3.12, 2.76), rot=(math.pi/2, 0, 0))
    cyl((0, 4.06, 4.5), .74, .12, white, rot=(math.pi/2, 0, 0), bevel=.03); cross(0, 3.98, 4.5, 1.0, 3.2); point((0, 3.4, 4.5), '#7dffc0', 60, .3)
    for x in (-3.1, 3.1): box((x, 4.24, 4.9), (1.3, .12, 1.6), white, .02); box((x, 4.18, 4.9), (1.1, .04, 1.4), mat('#8fa6cc', .1, coat=1), 0); box((x, 4.15, 4.9), (.05, .03, 1.4), white, 0); box((x, 4.10, 4.05), (1.4, .24, .10), white, .012)
    for s, c1, c2, aw in ((-1, '#d8c0a0', '#c8ae8c', '#d9583a'), (1, '#a8b8d4', '#98a8c6', '#e0a030')):
        x = s*7.4; box((x, 6.8, 3.0), (5.4, 5, 6.0), mat(c1, .8, c2, ns=.8, world=True), .02); box((x, 4.2, 1.7), (4.4, .1, 2.1), white, .02); box((x, 4.14, 1.7), (4.2, .04, 1.9), emit('#ffe2a4', .9), 0); [box((x-2.2+(i+.5)*.4, 3.66, 2.98), (.4, 1.15, .04), mat(aw if i % 2 else '#fff8ea', .6), .004, rot=(.42, 0, 0)) for i in range(11)]; box((x, 4.24, 4.7), (1.5, .1, 1.5), white, .02); box((x, 4.18, 4.7), (1.3, .04, 1.3), mat('#8fa6cc', .1, coat=1), 0)
    for x in (-5.2, 5.2): cyl((x, .95, 0), .045, 3.3, dkm, z0=True); sph((x, .95, 3.44), .18, emit('#ffe9b8', 7)); point((x, .9, 3.2), '#ffd9a0', 60, .15)
    for x, c in ((-1.35, '#e0912f'), (1.35, '#cf5a3c')): lathe((x, 3.55, 0), [(0, 0), (.2, 0), (.27, .42), (.29, .46), (.24, .46), (0, .40)], mat('#d9d4e0', .5)); bush((x, 3.55, .62), .33, int(x*3)+8, '#5a8f52', '#2f5f48'); [sph((x+R.uniform(-.24, .24), 3.55+R.uniform(-.3, -.1), .62+R.uniform(-.1, .28)), .05, mat(c, .6)) for _ in range(9)]
    area((0, -9, 10), (0, 2, 0), '#d2deff', 1500, 16, 9, gloss=False); area((0, 2.6, 2.5), (0, 0, 0), '#ffdca0', 90, 5, 1, gloss=False); sun((-.3, -.5, .8), '#cfdcff', 1.3, 20); sky([(0, '#c4cfe6'), (.4, '#98a9cd'), (1, '#7485b4')], 1., 1.)
    LOOK.update(exp=.84, sat=1.14, wb=(.99, 1., 1.02), haze=(42, '#b9c7e6', .30, .8), shadow=(.12, .12, .28), bloom=.20); L = dict(dir=[-.35, -.92], tint=[.96, .97, 1.0], shade=[.78, .78, .96], rim=[1, .92, .7], rim_side=0, ambient=.75)
    cam('ext', (0, -5.2, 1.6), (0, 4, 1.95), 27, None, None, None, L, dict(a=(0, 2, 0)), 'the front'); cam('extm', (0, -1.6, 1.4), (0, 4, 1.45), 27, None, None, None, L, dict(a=(0, 2, 0)), 'at the glass door')
else:
    X, YB, H = 3.4, 2.6, 3.0; box((0, -.6, -.05), (2*X, 7, .1), checker('#f4ecd8', '#7fbfa6', .45, rough=.2, coat=.4, grout='#6a8f80', dirt=.1), 0); wl = mat('#f6e6c2', .8, '#efdcb2', ns=.8, world=True)
    box((0, YB+.05, H/2), (2*X, .1, H), wl, 0); [box((s*(X+.05), -.6, H/2), (.1, 7, H), wl, 0) for s in (-1, 1)]; box((0, -.6, H+.04), (2*X, 7, .08), mat('#fff4dc', .8), 0); box((0, YB-.02, .08), (2*X, .05, .16), white, .01); [box((s*(X-.02), -.6, .08), (.05, 7, .16), white, .01) for s in (-1, 1)]
    # wall of shelves behind the counter
    wd = wood('#b9783f', '#8a5228', 'x', coat=.3); wz = wood('#b9783f', '#8a5228', 'z', coat=.3); q = random.Random(6)
    box((0, YB-.02, 1.55), (4.9, .03, 2.2), dg, 0); box((0, YB-.17, 2.68), (5.1, .4, .10), wd, .015); [box((x, YB-.17, 1.5), (.07, .34, 2.3), wz, .01) for x in (-2.48, -.83, .83, 2.48)]
    for zi, z in enumerate((.92, 1.36, 1.80, 2.24)):
        for a, b in ((-2.44, -.87), (-.79, .79), (.87, 2.44)):
            box(((a+b)/2, YB-.17, z-.02), (b-a, .32, .035), wd, .005)
            if not (a == -.79 and zi in (2, 3)): stock(a, b, YB-.2, z, q, .36)
    cross(0, YB-.10, 2.12, .60, 2.6); box((0, YB-.17, .44), (4.9, .36, .88), wd, .01); [(box((-2.05+i*.82, YB-.36, .46), (.74, .03, .66), wd, .012), sph((-2.05+i*.82+.25, YB-.39, .6), .02, gold)) for i in range(6)]
    # glass door on the left wall with the wet street, window on the right wall
    box((-X+.02, .2, 1.2), (.08, 1.25, 2.4), white, .02); box((-X+.07, .2, 1.18), (.05, 1.08, 2.24), green, .015); box((-X+.10, .2, 1.32), (.02, .84, 1.8), emit('#a9bddf', 1.4), 0); tube([(-X+.14, .52, .95), (-X+.19, .52, .98), (-X+.19, .52, 1.32), (-X+.14, .52, 1.35)], .016, gold); sph((-X+.2, .45, 2.5), .06, gold); box((-X+.55, .2, .01), (.8, 1.2, .02), mat('#5a6a58', .9, ns=30), .01)
    box((X-.02, .3, 1.6), (.08, 1.9, 1.5), white, .02); box((X-.07, .3, 1.6), (.03, 1.75, 1.35), emit('#a9bddf', 1.3), 0); box((X-.09, .3, 1.6), (.04, .05, 1.35), white, 0); box((X-.09, .3, 1.6), (.04, 1.75, .05), white, 0)
    # free shelf right, scale and chair left
    box((2.95, 1.25, .5), (.5, .9, 1.0), wd, .012); lathe((2.95, 1.25, 1.0), [(0, 0), (.13, 0), (.17, .22), (.15, .22), (0, .18)], mat('#d9583a', .4, coat=.4)); bush((2.95, 1.25, 1.35), .24, 3, '#5a9a52', '#2f6f48')
    box((-2.8, 1.75, .42), (.46, .44, .06), mat('#d9583a', .6, coat=.2), .025); box((-2.8, 1.95, .75), (.46, .06, .5), mat('#d9583a', .6, coat=.2), .025); [cyl((-2.8+a, 1.75+b, 0), .015, .4, dkm, z0=True) for a in (-.19, .19) for b in (-.18, .18)]
    # counter (in front of the pharmacist)
    with into('CT'):
        box((.15, .95, .50), (3.3, .62, 1.0), mat('#fbf6ea', .4, coat=.4), .02); box((.15, .93, 1.02), (3.5, .74, .06), wd, .02); [box((-1.22+i*.685, .62, .52), (.60, .03, .74), green, .012) for i in range(5)]; cross(.15, .60, .54, .34, 0, .03) if 0 else None; box((.15, .64, .06), (3.3, .03, .12), dg, 0)
        # till, bell, pens, scale, jars of sweets
        box((1.42, .98, 1.17), (.40, .36, .22), mat('#5f8fb8', .4, coat=.5), .03); box((1.42, 1.02, 1.36), (.34, .10, .22), mat('#5f8fb8', .4, coat=.5), .03, rot=(-.3, 0, 0)); box((1.42, .965, 1.375), (.26, .01, .12), emit('#8fe0b0', .8), 0, rot=(-.3, 0, 0)); [cyl((1.31+i*.075, .79, 1.19+j*.05), .02, .02, white, rot=(math.pi/2, 0, 0)) for i in range(4) for j in range(2)]
        lathe((-1.2, .95, 1.05), [(0, 0), (.11, 0), (.13, .06), (.13, .22), (.09, .27), (.09, .29), (.0, .29)], glass('#d8f0ea')); [sph((-1.2+R.uniform(-.08, .08), .95+R.uniform(-.08, .08), 1.09+R.uniform(0, .14)), .028, mat(R.choice(PC), .3, coat=.6)) for _ in range(34)]; cyl((-1.2, .95, 1.34), .10, .03, gold, z0=True)
        lathe((-.82, .82, 1.05), [(0, 0), (.065, 0), (.065, .012), (.05, .04), (.02, .06), (0, .06)], gold); sph((-.82, .82, 1.12), .012, gold)
    lathe((0, .9, 2.45), [(0, .28), (.05, .27), (.08, .22), (.26, .03), (.27, 0), (.24, .01), (.05, .19), (0, .2)], mat(GR, .35, coat=.5)); sph((0, .9, 2.48), .075, emit('#ffe2a0', 14)); tube([(0, .9, 2.7), (0, .9, 3.)], .008, dkm)
    area((0, .9, 2.4), (0, .9, 0), '#ffdca4', 70, .6, gloss=False); area((0, -3.2, 2.6), (0, 1.6, 1.0), '#ffe6c4', 105, 4, 2.2, gloss=False); area((0, 1.6, 2.9), (0, 2.6, 1.2), '#ffdca4', 40, 4, .5, gloss=False); area((-X+.4, .2, 1.6), (0, .4, 1), '#a9c4ff', 26, 1., 1.8, gloss=False); area((X-.4, .3, 1.6), (0, .4, 1), '#a9c4ff', 20, 1.6, 1.2, gloss=False); sky([(0, '#c4cfe6'), (1, '#7485b4')], .4, 1.)
    LOOK.update(exp=.86, sat=1.14, wb=(1.01, 1., .97), haze=(40, '#ffe6b8', .14, .8), shadow=(.14, .10, .24), bloom=.18); L = dict(dir=[-.15, -.95], tint=[1., .97, .92], shade=[.80, .73, .86], rim=[1, .92, .7], rim_side=0, ambient=.72)
    FG = {'fg': ['CT']}; mk = dict(boss=(.1, 1.65, 0), you=(-.3, .1, 0), door=(-3.0, .2, 0))
    cam('in', (0, -3.55, 1.5), (0, 2.5, 1.32), 28, None, None, FG, L, mk, 'the whole shop'); cam('ct', (.05, -1.7, 1.55), (.05, 2.4, 1.22), 30, None, None, FG, L, mk, 'at the counter'); cam('door', (1.9, -.9, 1.45), (-3.4, .35, 1.25), 28, None, None, None, L, mk, 'the glass door from inside'); cam('top', (-.05, .28, 1.95), (-.05, .92, 1.05), 32, None, None, None, L, mk, 'the counter top')
go('pharm')
