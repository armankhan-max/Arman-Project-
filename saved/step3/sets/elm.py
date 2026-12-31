from lib_b import *
# Elm street in the rain, late afternoon: wet road along x (y -7..0), zebra crossing at x 0, grass verge, pavement, small houses; blind corner on the right
reset(); R = random.Random(12); K = sys.argv[2] if len(sys.argv) > 2 else 'all'
white = mat('#f3f3f6', .5); dkm = mat('#3a3a5c', .45); gold = metal('#d9a441', .25); warm = emit('#ffd58a', 2.6)
asph = mat('#50556a', .20, '#3d4158', ns=2.4, world=True, coat=.9, bump=.12, bs=70); walkm = checker('#aeb0c4', '#9fa2ba', 1.0, rough=.25, coat=.6, grout='#7f82a0', dirt=.2); kerb = mat('#c0c2d0', .4, coat=.5); grass = mat('#5f9a58', .8, '#4b8450', ns=2.2, world=True); pud = mat('#93a8d0', .03, coat=1.)
box((0, -3.5, -.10), (120, 7.0, .1), asph, 0)
for s, y0 in ((1, 0), (-1, -7)): box((0, y0+s*.09, -.02), (120, .18, .16), kerb, .025); box((0, y0+s*.95, -.03), (120, 1.54, .12), grass, .02); box((0, y0+s*2.75, -.02), (120, 2.05, .12), walkm, 0); box((0, y0+s*13.8, -.03), (120, 20, .12), grass, 0)
zw = mat('#f1f2f8', .22, '#d9dcea', ns=3, world=True, coat=.7)
for i in range(7): box((0, -.62-i*.96, -.046), (3.0, .54, .012), zw, 0)
[box((x, -3.5, -.046), (1.5, .13, .012), mat('#e8bd55', .4, coat=.5), 0) for x in np.arange(-41, 42, 3.0) if abs(x) > 2.6]
q = random.Random(5)
def puddle(x, y, r_, z, sx=1.5, sy=.55): lathe((x, y, z), [(0, .006), (r_*.8, .006), (r_, 0)], pud, scale=(sx, sy, 1))
for x, y, r_ in ((-2.7, -.55, .7), (2.4, -1.3, .62), (-3.6, -4.6, .8), (3.9, -4.9, .7), (.9, -6.3, .5), (-6.5, -1.6, .7), (7.2, -2.2, .8), (-9.5, -4.4, .7), (11, -4.2, .8)): puddle(x, y, r_, -.05)
for x, y, r_ in ((-3.4, 2.5, .5), (1.4, 3.0, .42), (-7.2, 3.0, .55), (-11, 2.3, .6), (5.6, 2.4, .5), (9.5, 3.0, .6), (-15, 2.8, .7), (-2.8, -9.7, .5), (2.2, -9.4, .6)): puddle(x, y, r_, .04)
def win(x, y, z, w, h, lit, fr=white):
    box((x, y-.03, z), (w+.16, .08, h+.16), fr, .015); box((x, y-.07, z), (w, .03, h), warm if lit else mat('#7f97bd', .1, coat=1), 0); box((x, y-.09, z), (.05, .03, h), fr, 0); box((x, y-.09, z), (w, .03, .05), fr, 0); box((x, y-.12, z-h/2-.1), (w+.3, .2, .07), fr, .01)
def house(x, y, w, col, roof, door, lits, flip=0, k=0):
    c = mat(col, .7, dark(col, .92), ns=.6, world=True); H = 3.0+(.25 if k % 2 else 0); H2 = H+2.6; rm = mat(roof, .6, coat=.3)
    box((x, y+3, H2/2), (w, 6, H2), c, .02); [box((x, y-.012, .25+i*.26), (w, .02, .02), mat(dark(col, .8), .7), 0) for i in range(int(H2/.26))]
    prism([(-w/2-.4, 0), (w/2+.4, 0), (0, 2.1)], 6.6, rm, loc=(x, y+6.2, H2), rot=(math.pi/2, 0, 0)); prism([(-w/2, .0), (w/2, .0), (0, 1.85)], .12, c, loc=(x, y+.0, H2), rot=(math.pi/2, 0, 0)); [beamb((x+g*(w/2+.45), y-.46, H2-.08), (x, y-.46, H2+2.2), .10, .22, white) for g in (-1, 1)]
    sph((x, y-.05, H2+.85), .34, mat(dark(col, .7), .5), scale=(1, .12, 1)); g = -1 if flip else 1; dx = x+g*w*.22
    # porch: floor, steps, posts, roof
    pw = 2.9; box((dx, y-.85, .17), (pw, 1.7, .34), wood('#a8785a', '#7d5440', 'x', planks=(.16, 3)), .012); box((dx, y-1.85, .10), (1.5, .36, .2), wood('#a8785a', '#7d5440', 'x'), .012); [box((dx+s*(pw/2-.1), y-1.6, 1.55), (.13, .13, 2.5), white, .015) for s in (-1, 1)]; box((dx, y-.9, 2.86), (pw+.4, 2.0, .14), rm, .03, rot=(-.13, 0, 0)); box((dx, y-1.68, 2.70), (pw+.1, .1, .16), white, .015)
    [(box((dx+s*(pw/2-.42), y-1.62, z), (.62, .05, .06), white, .01), [box((dx+s*(pw/2-.16-i*.14), y-1.62, .74), (.05, .04, .6), white, .006) for i in range(4 if z < 1 else 0)]) for s in (-1, 1) for z in (.42, 1.06)]
    dc = mat(door, .4, coat=.4); box((dx, y-.03, 1.4), (1.0, .08, 2.12), dc, .015); box((dx, y-.08, 1.86), (.6, .03, .8), warm if lits[0] else mat('#7f97bd', .1, coat=1), .004); [box((dx+s*.56, y-.05, 1.42), (.12, .12, 2.3), white, .012) for s in (-1, 1)]; box((dx, y-.05, 2.54), (1.24, .13, .12), white, .012); sph((dx+.36, y-.12, 1.3), .036, gold); box((dx, y-.08, .82), (.6, .02, .5), mat(dark(door, .75), .4, coat=.4), .01)
    box((dx, y-.62, .352), (.95, .5, .03), mat('#8a5a3c', .95, '#6e4630', ns=30), .01); sph((dx, y-.8, 2.66), .09, emit('#ffe6b0', 9 if lits[0] else .6)); 
    if lits[0]: point((dx, y-1.0, 2.45), '#ffce88', 60, .1)
    win(x-g*w*.24, y, 1.75, 1.5, 1.35, lits[1]); [win(x+s*w*.25, y, H+1.35, 1.0, 1.25, lits[2+i]) for i, s in enumerate((-1, 1))]
    box((x-g*w*.24, y-.2, .93), (1.6, .3, .22), wood('#a8785a', '#7d5440', 'x'), .01); [sph((x-g*w*.24-.65+i*.16, y-.22, 1.1), .11, mat(R.choice(['#d9583a', '#e58aa8', '#6fa04a', '#6fa04a', '#e8b84a']), .7)) for i in range(9)]
    for s in (-1, 1): bush((x+s*(w/2+.2), y-.5, .35), .5, int(abs(x)*3+s+9), '#5a8f52', '#2f5f48')
    return dx
HY = 8.6
house(-13.6, HY, 6.0, '#c7cfe6', '#5a5f92', '#c0503f', (0, 1, 0, 0), 1, 0); DX = house(-6.6, HY, 5.8, '#e8c7a8', '#7a4f62', '#3f8f8c', (1, 1, 0, 1), 0, 1); house(.4, HY, 6.0, '#b9d3c4', '#4f6a86', '#d9963f', (0, 0, 1, 0), 1, 0); house(7.3, HY, 5.8, '#dfb9bd', '#5f5488', '#4f6fb8', (0, 1, 0, 0), 0, 1)
house(-20.6, HY, 6.0, '#dcd0b0', '#5a6a80', '#7a5fae', (0, 0, 1, 0), 0, 1); house(-27.6, HY, 6.0, '#c9a898', '#4f5486', '#3f8f6c', (0, 1, 0, 0), 0, 0)
# picket fences with a gate at every porch
def fence(x0, x1, y):
    pm = mat('#eceef6', .5, coat=.2); n = int((x1-x0)/.24)
    for i in range(n): prism([(-.075, 0), (.075, 0), (.075, .72), (0, .84), (-.075, .72)], .03, pm, loc=(x0+(i+.5)*(x1-x0)/n, y, .04), rot=(math.pi/2, 0, 0))
    [box(((x0+x1)/2, y+.03, z), (x1-x0, .03, .07), pm, .004) for z in (.26, .60)]
for a, b in ((-16.8, -15.5), (-13.9, -10.4), (-9.8, -6.0), (-4.4, -3.4), (-2.8, -1.6), (0, 3.9), (4.4, 7.9), (9.4, 10.5), (-23.6, -20), (-18.4, -17.2), (-30, -26.4), (-25, -24)): fence(a, b, 4.05)
for x in (DX, .4-1.32, 7.3+1.28, -13.6-1.32, -20.6+1.32): [box((x, y, .035), (1.1, .52, .03), mat('#b7b9ca', .4, coat=.4), .02) for y in np.arange(4.1, 6.8, .62)]
# blind corner on the right: brick shop that hides the side road
red = bricks('#b06250', '#96473f', '#d4c4b8', soot=.05); box((15.4, 7.2, 3.1), (6.2, 6.8, 6.2), red, .03); box((15.4, 7.2, 6.25), (6.5, 7.1, .3), white, .03); [win(12.28-.0, 0, 0, .01, .01, 0) for _ in ()]
for x in (13.7, 16.6): box((x, 3.78, 1.6), (2.1, .08, 1.7), white, .02); box((x, 3.73, 1.6), (1.9, .04, 1.5), warm, 0); box((x, 3.72, 4.6), (1.2, .08, 1.4), white, .02); box((x, 3.67, 4.6), (1.0, .04, 1.2), mat('#7f97bd', .1, coat=1), 0)
for y in (5.2, 8.2): box((12.27, y, 1.7), (.08, 1.7, 1.6), white, .02); box((12.22, y, 1.7), (.04, 1.5, 1.4), warm, 0)
for i in range(16): box((12.35+i*.4, 3.32, 2.75), (.4, .95, .04), mat('#4f86a8' if i % 2 else '#eef0f6', .5, coat=.3), .004, rot=(.42, 0, 0))
# lamps, sign post, trees, bin, letter boxes
def lamp(x, y, on=1): cyl((x, y, 0), .045, 3.3, dkm, z0=True); cyl((x, y, 0), .12, .3, dkm, z0=True, r2=.06); sph((x, y, 3.44), .18, emit('#ffe9b8', 7 if on else 1)); cyl((x, y, 3.63), .14, .05, dkm); point((x, y-.05, 3.2), '#ffd9a0', 70, .15)
lamp(-3.9, .75); lamp(8.6, .75); lamp(-13.5, .75); lamp(4.6, -7.8); lamp(-8.6, -7.8)
def xsign(x, y, f): cyl((x, y, 0), .035, 2.3, metal('#aeb6cc', .3), z0=True); prism([(-.34, 0), (0, .34), (.34, 0), (0, -.34)], .03, mat('#ffcf3a', .35, coat=.5), loc=(x, y-.05*f, 2.2), rot=(math.pi/2, 0, 0)); [sph((x+dx, y-.09*f, 2.2+dz), r_, dkm, scale=(1, .2, 1)) for dx, dz, r_ in ((0, .14, .05), (0, 0, .07), (-.06, -.13, .04), (.07, -.13, .04))]
xsign(2.0, .7, 1); xsign(2.6, -7.75, -1)
AC = [('#e0912f', '#b8601f'), ('#cf5a3c', '#96382c'), ('#e2ac3a', '#c07c22')]
for i, (x, y, h) in enumerate(((-9.8, .95, 4.2), (6.2, .95, 4.4), (-17.5, .95, 4.4), (-24, .95, 4.2), (11, 1.0, 4.2))): tree((x, y, 0), h, 1.25, i+2, *AC[i % 3], trunk='#6a4a3c', leaf=.17, dens=80)
for i, x in enumerate((-10.2, 3.9, -3.2, 11.0)): tree((x, 15.5, 0), 8, 2.6, i+3, *AC[(i+1) % 3], trunk='#6a4a3c', leaf=.26, dens=45)
for x, c in ((-4.75, '#c0503f'), (3.2, '#4f6fb8'), (-15.2, '#4f8f6c')): cyl((x, 3.95, 0), .04, 1.0, dkm, z0=True); box((x, 3.92, 1.1), (.24, .42, .26), mat(c, .4, coat=.4), .08)
r2 = random.Random(3)
for i in range(300): x = r2.uniform(-18, 13); y = r2.choice((r2.uniform(.2, 3.8), r2.uniform(.2, 3.8), r2.uniform(-1.6, 0), r2.uniform(-10, -7))); box((x, y, .045 if not -7 < y < 0 else -.044), (.10, .065, .008), mat(r2.choice(['#e0912f', '#cf5a3c', '#e2ac3a']), .5), 0, rot=(0, 0, r2.uniform(0, 6)))
# grass blades on the verge near the crossing
gp = grasspatch(1., 520, .10, .009, mat('#6fae5e', .7, '#4f8f50'), 3)
for x in np.arange(-6.5, 7, 1.0):
    for yy in (.62, 1.30): clone([gp], (x, yy, .02), rz=r2.choice((0, 1.57, 3.14)), s=1.) 
gp.hide_render = True
for i in range(46): x = r2.uniform(-3.6, 3.6); y = r2.uniform(-5.4, -.8); box((x, y, -.036), (.12, .075, .008), mat(r2.choice(['#e0912f', '#cf5a3c', '#e2ac3a']), .5), 0, rot=(0, 0, r2.uniform(0, 6)))
for x, y, r_ in ((-1.0, -2.3, .34), (1.2, -3.9, .42), (.2, -4.7, .26), (-2.4, -3.3, .5), (2.3, -2.7, .4)): puddle(x, y, r_, -.047, 1.4, .8)
# other side: hedge, park trees, far houses
hd = mat('#4f8558', .9, '#346a50', ns=7, bump=.7, bs=16, world=True)
for x in np.arange(-30, 24, 3.1): box((x+1.5, -11.6, .55), (2.9, .8, 1.1), hd, .16)
for i, (x, y, h) in enumerate(((-6.4, -13.4, 6.4), (-1.0, -15.2, 7.2), (4.6, -13.6, 6.2), (9.6, -14.5, 7), (-12.4, -14.4, 7))): tree((x, y, 0), h, 2.2, i+4, *AC[(i*2+1) % 3], trunk='#6a4a3c', leaf=.24, dens=50)
for i, x in enumerate((-15, -8, 0, 7.5, 15)):
    c = ('#c7cfe6', '#e8c7a8', '#b9d3c4', '#dfb9bd', '#dcd0b0')[i]; box((x, -26, 2.6), (5.6, 5, 5.2), mat(c, .8), .03); prism([(-3.2, 0), (3.2, 0), (0, 2.0)], 5.4, mat('#5a5f92', .6), loc=(x, -23.2, 5.2), rot=(math.pi/2, 0, 0)); [(box((x+g*1.3, -23.45, z), (1.1, .1, 1.2), white, .01), box((x+g*1.3, -23.38, z), (.95, .06, 1.05), warm if (i+g+int(z)) % 3 == 0 else mat('#7f97bd', .1, coat=1), 0)) for g in (-1, 1) for z in (1.6, 4.0)]
# ends of the road
for i, y in enumerate(np.arange(-14, 6, 4.6)): box((-46, y, 3), (5, 4.4, 6+(i % 2)), mat(('#dcd0b0', '#c9a898', '#c7cfe6', '#b9d3c4')[i % 4], .8), .03); [box((-43.4, y+g, z), (.1, .9, 1.2), warm if (i+g) % 2 else white, .01) for g in (-1, 1) for z in (1.8, 4.4)]
for i, y in enumerate(np.arange(-16, 16, 5.0)): box((34, y, 3), (5, 4.8, 6+(i % 2)), mat(('#c9a898', '#dcd0b0', '#b9d3c4', '#c7cfe6')[i % 4], .8), .03); [box((31.4, y+g, z), (.1, .9, 1.2), warm if (i+g) % 2 else white, .01) for g in (-1, 1) for z in (1.8, 4.4)]
area((0, -9, 11), (0, 2, 0), '#d2deff', 2300, 18, 10, gloss=False); area((0, 2, 9), (0, -6, 0), '#d6e0ff', 900, 16, 6, gloss=False); area((-14, -3, 8), (0, 0, 0), '#cfdcff', 900, 10, 6, gloss=False); sun((-.3, -.5, .8), '#cfdcff', 1.5, 20)
sky([(0, '#c4cfe6'), (.4, '#98a9cd'), (1, '#7485b4')], 1.0, 1.)
LOOK.update(exp=.84, sat=1.14, wb=(.99, 1., 1.02), haze=(42, '#b9c7e6', .42, .8), shadow=(.12, .12, .28), bloom=.18)
L = dict(dir=[-.35, -.92], tint=[.95, .97, 1.0], shade=[.78, .78, .96], rim=[.9, .95, 1], rim_side=0, ambient=.75)
cam('side', (0, -7.6, 1.55), (0, 4, 1.35), 28, None, None, None, L, dict(a=(0, -2, 0)), 'over the road, crossing in the middle, grass and houses behind')
cam('wide', (-3.2, -9.6, 3.0), (2.2, 2, .9), 25, None, None, None, L, dict(a=(0, -2, 0)), 'the whole place with the corner')
cam('run', (-1.6, 2.7, 1.15), (-14, 2.75, 1.05), 30, None, None, None, L, dict(a=(-6, 2.7, 0)), 'pavement, runner comes to us')
cam('walk', (-14.2, 2.4, 1.5), (0, 3.0, 1.15), 28, None, None, None, L, dict(a=(-10, 2.7, 0)), 'pavement towards the crossing')
cam('long', (-7.0, -2.7, 1.35), (6, -3.1, .95), 30, None, None, None, L, dict(a=(0, -3, 0)), 'middle of the road, crossing ahead, corner behind')
cam('longr', (7.0, -2.9, 1.2), (-6, -2.9, 1.0), 30, None, None, None, L, dict(a=(0, -3, 0)), 'what the driver sees')
cam('top', (0, -3.0, 5.4), (0, -2.98, 0), 34, None, None, None, dict(L, dir=[-.5, -.8]), dict(a=(0, -3, 0)), 'straight down on the crossing')
cam('low', (.1, -6.0, .34), (.1, -1, .55), 27, 5.6, 2.7, None, L, dict(a=(0, -3.2, 0)), 'at the wet asphalt')
cam('rev', (.3, 2.9, 1.5), (0, -8, 1.05), 28, None, None, None, L, dict(a=(0, -3, 0)), 'from the grass over the road')
cam('porch', (DX-.2, 4.3, 1.45), (DX, HY, 1.45), 25, None, None, None, dict(L, tint=[1., .97, .94], shade=[.80, .74, .92], rim=[1, .88, .6]), dict(a=(DX, HY-1.0, .34), step=(DX, HY-1.85, .2), path=(DX, 6, .05)), 'her front door')
cam('lawn', (DX+2.6, .4, 1.5), (DX-.4, HY, 1.45), 28, None, None, None, L, dict(a=(DX, HY-1.0, .34), path=(DX, 6, .05)), 'her house from the pavement')
go('elm')
