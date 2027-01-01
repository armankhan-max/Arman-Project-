from lib_b import *
# the big shed by day with the bakery van backed in; the van is its own layer
reset(); R = random.Random(21)
st = metal('#aab4d0', .34, na=.08); dkm = mat('#2c2a52', .5); white = mat('#fbf6ea', .5)
wall = wood('#d09a62', '#a86f40', 'z', planks=(.19, 9), gap='#5a3428', rough=.6, coat=.05); floor = mat('#c9b8a6', .7, '#b7a490', ns=1.2, bump=.15, world=True); beamw = wood('#9a6238', '#744426', 'x'); wm = wood('#d8a060', '#a86a34', 'z')
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, 0, -.05), (12, 8, .1), floor, 0); [box((x, 0, .002), (.02, 8, .004), mat('#97826e', .8), 0) for x in (-3, 0, 3)]
q = random.Random(3); [cyl((q.uniform(-1.2, 3), q.uniform(-.5, 2), .002), q.uniform(.05, .18), .004, mat('#8f7f72', .3), n=20) for _ in range(5)]
WY = 3.4; DX0, DX1 = -3.25, -2.15
for a, b in ((-6, DX0), (DX1, 6)): box(((a+b)/2, WY+.06, 1.8), (b-a, .12, 3.6), wall, 0)
box(((DX0+DX1)/2, WY+.06, 2.86), (DX1-DX0, .12, 1.48), wall, 0)
[box((x, WY-.04, 1.06), (.10, .14, 2.16), white, .01) for x in (DX0, DX1)]; box(((DX0+DX1)/2, WY-.04, 2.15), (DX1-DX0+.2, .14, .10), white, .01)
box(((DX0+DX1)/2, WY+3.0, -.04), (9, 6, .1), mat('#8fc255', .95, '#79b046', ns=1.5, world=True), 0); [prism([(-.13, 0), (.13, 0), (.13, 1.2), (0, 1.36), (-.13, 1.2)], .04, white, loc=(x, WY+4.4, 0), rot=(math.pi/2, 0, 0)) for x in np.arange(-6, 0, .30)]
for x in (-4.6, -1.6, .4, 2.6, 4.6): box((x, WY-.05, 1.8), (.1, .12, 3.5), beamw, .01)
box((1.8, WY-.06, 3.1), (8.0, .14, .12), beamw, .01); [box((0, y, 3.62), (12, .10, .14), beamw, .01) for y in (-1.2, .6, 2.4)]
for s in (-1, 1): box((s*5.4, 0, 1.8), (.12, 8, 3.6), wall, 0)
box((0, 0, 3.80), (12, 8, .08), wood('#8a5836', '#6a3f26', 'x', planks=(.22, 9), gap='#3a2018', rough=.7), 0)
# daylight window
for wx in (-.6, ): box((wx, WY-.05, 2.35), (1.35, .1, 1.0), white, .015); box((wx, WY-.10, 2.35), (1.2, .03, .86), emit('#cfeaff', 2.4), 0); [box((wx+g*.3, WY-.13, 2.35), (.04, .04, .88), white, .005) for g in (-1, 0, 1)]; box((wx, WY-.13, 2.35), (1.22, .04, .04), white, .005)
# shelf with glue, cans, tools (left of the window)
box((-1.55+.0, WY-.18, 1.34), (.9, .34, .05), beamw, .01)
for i, c in enumerate(['#e2574c', '#fff3da', '#3fa9a0', '#4f86d8']): cyl((-1.88+i*.21, WY-.18, 1.365), .07, .16, mat(c, .4, coat=.4), z0=True); cyl((-1.88+i*.21, WY-.18, 1.525), .03 if i == 1 else .072, .05, mat('#f08a3c' if i == 1 else dark(c, .8), .5), z0=True)
# workbench right (mostly behind the van) and pegboard
box((-4.6, 2.9, .86), (1.3, .8, .08), beamw, .015); [box((-4.6+a*.55, 2.9+b*.3, .42), (.09, .09, .84), beamw, .01) for a in (-1, 1) for b in (-1, 1)]; box((-4.6, WY-.10, 1.75), (1.3, .04, .9), mat('#3f8f8a', .6), .012); [box((-5.05+i*.28, WY-.14, 1.75), (.05, .03, .5-.06*(i % 3)), [st, wm][i % 2], .01) for i in range(4)]; [cyl((-4.95+i*.25, 2.8, .90), .07, .17, mat(PC[i*2], .5), z0=True) for i in range(3)]
# spare tyre stack, weights, broom
[cyl((-3.75, 2.95, .10+i*.19), .32, .18, mat('#34325c', .7), bevel=.06) for i in range(2)]; tube([(-1.05, 3.1, .1), (-.92, 3.28, 1.75)], .018, wm); box((-1.06, 3.08, .16), (.34, .09, .26), mat('#f2b33d', .8), .03)
# the van: rear bumper at x=-.55, length to x=4.6, axle rear x=.35, front x=3.55, y centre 2.0
with into('VAN'):
    B = mat('#fff3da', .28, coat=.8, na=.08); T = mat('#ee6f8f', .3, coat=.8, na=.08); K = mat('#2b2a48', .5); G = mat('#8fc6ea', .08, coat=1); cy = 2.05; W2 = .95; f = cy-W2
    prism([(-.45, .52), (4.55, .52), (4.62, .95), (4.35, 1.28), (3.62, 1.42), (3.05, 2.18), (2.8, 2.28), (-.30, 2.28), (-.42, 2.16)], 2*W2, B, loc=(0, cy+W2, 0), rot=(math.pi/2, 0, 0), bevel=.05)
    prism([(-.465, .50), (4.57, .50), (4.62, .93), (-.465, .93)], 2*W2+.03, T, loc=(0, cy+W2+.015, 0), rot=(math.pi/2, 0, 0), bevel=.03); box((1.6, f-.02, 1.02), (4.1, .02, .05), T, .006)
    prism([(2.55, 1.36), (3.50, 1.36), (3.0, 2.06), (2.55, 2.06)], .03, K, loc=(0, f-.01, 0), rot=(math.pi/2, 0, 0)); prism([(2.61, 1.41), (3.38, 1.41), (2.96, 2.01), (2.61, 2.01)], .03, G, loc=(0, f-.025, 0), rot=(math.pi/2, 0, 0))
    [box((x, f-.012, 1.42), (.014, .02, 1.62), mat('#cfa98a', .6), 0) for x in (.95, 2.45)]; box((1.15, f-.03, 1.18), (.20, .04, .05), st, .01); box((3.4, f-.03, 1.16), (.16, .04, .045), st, .01); box((1.7, f-.02, 2.14), (1.4, .02, .03), st, .004)
    # cupcake emblem
    ex, ez = 1.72, 1.55; cyl((ex, f-.012, ez), .40, .02, mat('#ffd9e2', .5), rot=(math.pi/2, 0, 0), bevel=.004); prism([(-.17, .02), (.17, .02), (.12, -.24), (-.12, -.24)], .02, mat('#4f86d8', .5), loc=(ex, f-.035, ez), rot=(math.pi/2, 0, 0)); [sph((ex+dx, f-.045, ez+dz), r_, mat('#fff8ea', .5), scale=(1, .15, 1)) for dx, dz, r_ in ((-.12, .06, .10), (.12, .06, .10), (0, .09, .12), (0, .19, .085))]; sph((ex, f-.06, ez+.29), .045, mat('#e2574c', .3, coat=1), scale=(1, .4, 1))
    # rear bumper, lights, plate, wheel wells
    box((-.52, cy, .50), (.17, 2*W2+.06, .17), st, .04); box((-.43, f-.0, 1.18), (.08, .08, .42), emit('#ff5a4a', .9), .02); box((-.43, f-.0, .86), (.08, .08, .16), emit('#ffb03a', .9), .02); box((4.6, cy, .50), (.16, 2*W2+.06, .20), st, .05); sph((4.52, f+.12, .90), .12, emit('#fff6d0', 1.6), scale=(.6, 1, 1))
    for x in (.35, 3.55): cyl((x, f+.06, .40), .43, .16, mat('#1d1b38', .8), rot=(math.pi/2, 0, 0), bevel=.01)
    cyl((3.55, f+.06, .36), .36, .22, mat('#34325c', .7), rot=(math.pi/2, 0, 0), bevel=.06); cyl((3.55, f-.05, .36), .20, .03, st, rot=(math.pi/2, 0, 0)); cyl((3.55, f-.07, .36), .07, .03, T, rot=(math.pi/2, 0, 0))
    cyl((.35, f+.02, .36), .13, .12, st, rot=(math.pi/2, 0, 0), bevel=.01); [cyl((.35+.08*math.cos(a), f-.05, .36+.08*math.sin(a)), .014, .05, dkm, rot=(math.pi/2, 0, 0)) for a in np.arange(0, 6.2, 2*math.pi/5)]
    box((2.0, cy, .44), (4.4, 1.2, .10), K, .02); tube([(-.62, cy-.55, .40), (.6, cy-.55, .40)], .04, st)
# light: afternoon sun through the open front, fill
sun((-.45, -.70, .55), '#fff0cf', 3.4, 1.4); area((0, -4.8, 2.8), (0, 2, .9), '#fff4e2', 230, 6, 3, gloss=False); area((-2.7, 4.2, 2.0), (-2.2, 0, .6), '#e6f4ff', 90, 1.2, 2, gloss=False); area((1.0, 0, 3.4), (1.0, 1.5, 0), '#ffe9c8', 90, 3, 2, gloss=False)
sky([(0, '#e6f4ff'), (.4, '#8ccaf6'), (1, '#4f9fe8')], .8, 1.)
LOOK.update(exp=.96, sat=1.14, wb=(1.02, 1., .97), haze=(40, '#fff0d8', .10, .8), shadow=(.14, .09, .24), bloom=.14)
L = dict(dir=[-.5, -.80], tint=[1., .985, .96], shade=[.80, .75, .90], rim=[1, .95, .8], rim_side=0, ambient=.7); V = {'van': ['VAN']}
cam('in', (-.55, -5.0, 1.50), (-.55, 3, 1.42), 29, None, None, V, L, dict(tum=(-.72, .92, 0), maya=(-2.7, 3.2, 0), b=(-.52, 1.1, .5)), 'shed with the van')
cam('cu', (-.75, -2.0, 1.45), (-.75, 3, 1.35), 32, None, None, V, L, dict(tum=(-.72, .92, 0)), 'under the bumper')
cam('door', (-2.5, -.9, 1.45), (-2.75, 4, 1.32), 33, None, None, None, L, dict(maya=(-2.7, 3.2, 0)), 'the door')
if 'doorc' in sys.argv[2]:
    box(((DX0+DX1)/2, WY-.02, 1.05), (DX1-DX0-.08, .06, 2.06), wood('#4fa3a0', '#3a8784', 'z', planks=(.18, 9), gap='#22504f', rough=.5), .01); [box(((DX0+DX1)/2, WY-.06, z), (DX1-DX0-.14, .03, .12), mat('#3a8784', .5), .01) for z in (.4, 1.7)]; sph((DX1-.14, WY-.09, 1.02), .035, metal('#e8b850'))
    cam('doorc', (-2.5, -.9, 1.45), (-2.75, 4, 1.32), 33, None, None, None, L, dict(maya=(-2.7, 3.2, 0)), 'the door, closed')
go('van')
