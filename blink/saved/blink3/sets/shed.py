from lib_b import *
# backyard at night: gravel yard, plank shed with an open side (cutaway), house with a warm back door
reset(); R = random.Random(21)
DAY = 'yd' in sys.argv[2]
OUT = DAY or 'yard' in sys.argv[2] or 'gravel' in sys.argv[2] or 'porch' in sys.argv[2]
st = metal('#aab4d0', .34, na=.08); dkm = mat('#2c2a52', .5); warm = emit('#ffd58a', 6)
wall = wood('#b8794a', '#8a5230', 'z', planks=(.19, 9), gap='#3a2030', rough=.6, coat=.05); floor = wood('#c08a58', '#96613a', 'x', planks=(.16, 2.4), gap='#3a2030', rough=.5, coat=.12); beamw = wood('#8a5533', '#64391f', 'x')
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
def shed_in():
    HX0, HX1, HY0, HY1 = -.62, .62, .55, 1.65   # hatch opening
    for a, b in (((-3, -2.6), (HX0, 3.2)), ((HX1, -2.6), (3, 3.2)), ((HX0, -2.6), (HX1, HY0)), ((HX0, HY1), (HX1, 3.2))): box(((a[0]+b[0])/2, (a[1]+b[1])/2, -.05), (b[0]-a[0], b[1]-a[1], .1), floor, 0)
    box(((HX0+HX1)/2, HY1+.03, -.45), (1.3, .06, .9), mat('#4a4368', .8), 0); [box((s*.65, 1.1, -.45), (.06, 1.2, .9), mat('#4a4368', .8), 0) for s in (-1, 1)]; [box((0, 1.5-i*.22, -.22-i*.2), (1.18, .26, .05), beamw, .008) for i in range(5)]
    for a, b in (((HX0-.06, HY0-.06), (HX1+.06, HY0)), ((HX0-.06, HY1), (HX1+.06, HY1+.06)), ((HX0-.06, HY0), (HX0, HY1)), ((HX1, HY0), (HX1+.06, HY1))): box(((a[0]+b[0])/2, (a[1]+b[1])/2, .008), (b[0]-a[0], b[1]-a[1], .03), st, .004)
    area((0, 1.1, -.85), (0, 1.1, 1), '#ffc070', 9, .8, gloss=False)
    box((0, 3.25, 1.6), (6, .12, 3.4), wall, 0)
    for s in (-1, 1): box((s*3.05, .3, 1.6), (.12, 6, 3.4), wall, 0)
    for x in (-3, -1, 1, 3): box((x, 3.15, 1.6), (.1, .12, 3.3), beamw, .01)
    box((0, 3.14, 2.9), (6, .14, .12), beamw, .01); [box((0, y, 3.05), (6, .10, .14), beamw, .01) for y in (-1.2, 1.0)]
    # window with the moon
    box((-1.98, 3.15, 1.86), (1.15, .1, 1.0), mat('#f3e6d2', .5), .015); box((-1.98, 3.10, 1.86), (1.0, .03, .86), emit('#2e3f9c', 1.3), 0); sph((-1.72, 3.09, 2.04), .15, emit('#fff4d0', 5), scale=(1, .05, 1)); [sph((-2.36+i*.17, 3.085, 1.95+.14*math.sin(i*3)), .011, emit('#ffffff', 6)) for i in range(5)]; box((-1.98, 3.07, 1.86), (.05, .05, .88), mat('#f3e6d2', .5), .005); box((-1.98, 3.07, 1.86), (1.02, .05, .05), mat('#f3e6d2', .5), .005)
    # peg board with tools
    box((1.95, 3.15, 1.86), (1.65, .06, 1.05), mat('#3f8f8a', .6), .015); 
    tm = mat('#e2574c', .4, coat=.4); wm = wood('#d8a060', '#a86a34', 'z')
    for x, k in ((1.35, 0), (1.62, 1), (1.95, 2), (2.25, 3), (2.55, 4)):
        z = 2.0
        if k == 0: box((x, 3.08, z-.18), (.05, .04, .42), wm, .012); box((x, 3.08, z+.07), (.24, .06, .10), st, .015)
        if k == 1: box((x, 3.08, z-.12), (.045, .03, .5), st, .012); o = tube([(x+.055*math.cos(a), 3.08, z+.17+.055*math.sin(a)) for a in np.linspace(-1.2, 4.3, 12)], .02, st)
        if k == 2: prism([(-.02, .22), (.17, -.2), (-.08, -.2)], .015, st, loc=(x, 3.08, z), rot=(math.pi/2, 0, 0)); box((x-.01, 3.08, z+.24), (.13, .04, .11), tm, .02)
        if k == 3: box((x, 3.08, z-.1), (.03, .03, .34), st, .008); box((x, 3.08, z+.14), (.06, .05, .17), mat('#f2b33d', .4, coat=.4), .02)
        if k == 4: cyl((x, 3.08, z), .13, .05, mat('#f08a3c', .5, coat=.4), rot=(math.pi/2, 0, 0)); cyl((x, 3.05, z), .06, .05, dkm, rot=(math.pi/2, 0, 0))
    # shelf, crates, paint cans, broom, home made weights
    box((1.95, 2.95, 1.16), (1.9, .34, .05), beamw, .01)
    for i, c in enumerate(['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#ee8fb0']): cyl((1.25+i*.33, 2.95, 1.185), .10, .19, st, z0=True); cyl((1.25+i*.33, 2.95, 1.21), .103, .11, mat(c, .5), z0=True)
    for x, y, w, c in ((2.35, 2.75, .6, '#c98a4a'), (2.45, 2.72, .46, '#d9a05a')): box((x, y, .28 if w > .5 else .74), (w, w*.8, .52 if w > .5 else .4), wood(c, '#9a5e2c', 'x', planks=(.13, 3), gap='#5a3020'), .01)
    tube([(-2.75, 2.95, .1), (-2.62, 3.08, 1.7)], .018, wm); box((-2.76, 2.93, .16), (.34, .09, .26), mat('#f2b33d', .8), .03)
    for i, r_ in enumerate((.30, .30, .24)): cyl((-1.35+i*.1, 2.95-i*.03, r_), r_, .08, mat(['#e2574c', '#4f86d8', '#f2b33d'][i], .5, coat=.3), rot=(math.pi/2+.18, 0, 0), bevel=.02); cyl((-1.35+i*.1, 2.88-i*.03, r_), .05, .10, dkm, rot=(math.pi/2+.18, 0, 0))
    lathe((0, .9, 2.36), [(0, .24), (.05, .23), (.08, .18), (.24, .02), (.25, 0), (.22, .01), (.05, .16), (0, .18)], mat('#e2574c', .35, coat=.5)); sph((0, .9, 2.40), .07, emit('#ffe2a0', 16)); tube([(0, .9, 2.6), (0, .9, 3.1)], .008, dkm)
    area((0, .9, 2.32), (0, .9, 0), '#ffd9a0', 95, .5, gloss=False); area((0, -4.2, 2.6), (0, 1.5, .9), '#ffdcb8', 78, 4, 2.4, gloss=False); area((-1.98, 2.9, 1.9), (0, .4, .2), '#8fa6ff', 26, 1., gloss=False); area((2.6, -1.5, 2.6), (1.2, 2.6, 1.4), '#ffd0a0', 26, 1.4, gloss=False)
    sky([(0, '#2a2f78'), (1, '#141a52')], .7, 1.)
def yard():
    global mat, emit
    if DAY:
        M_, E_ = mat, emit; CM = {'#b9b6dc':'#e2d2b4','#8f8cc0':'#cbb692','#4a7fa0':'#8fc255','#3a6a92':'#79b046','#d9d6f2':'#efe4cc','#a9a6d6':'#cdbb9c','#8481b8':'#b09c80','#c8b9dc':'#dcc8b4','#efeaff':'#fbf4e4','#e9d9e4':'#fbeccb','#d9c6da':'#f3deb2','#c4b2d0':'#e2c994','#8f88c8':'#fbf6ea','#7f78b8':'#e6dcc8','#7a5a7a':'#9a6a48'}
        mat = lambda c, *a, **k: M_(CM.get(c, c), *[CM.get(x, x) if isinstance(x, str) else x for x in a], **k)
        emit = lambda c, st_=5, *a: E_('#a9d6f4' if c in ('#ffdf9a', '#5a68c0') else '#6a4a3a' if c == '#ffcf86' else c, .7 if c in ('#ffdf9a', '#5a68c0') else .5 if c == '#ffcf86' else st_, *a)
    gravel = mat('#b9b6dc', .95, '#8f8cc0', ns=26, bump=.6, bs=40, world=True); grass = mat('#4a7fa0', .95, '#3a6a92', ns=2, world=True)
    box((0, 6, -.06), (50, 40, .1), grass, 0); box((0, 1.1, -.025), (40, 3.4, .06), gravel, .01)
    pal = [mat(c, .8) for c in ('#d9d6f2', '#a9a6d6', '#8481b8', '#c8b9dc', '#efeaff')]; r = random.Random(5)
    proto = [sph((0, -60-i, 0), .05, pal[i % 5], scale=(1, r.uniform(.7, 1), .6), n=2) for i in range(10)]
    for i in range(1500):
        o = r.choice(proto); n = o.copy(); bpy.context.scene.collection.objects.link(n); s_ = r.uniform(.45, 1.15); n.location = (r.uniform(-6.5, 6.5), r.uniform(-.55, 2.75), .012); n.scale = (s_*o.scale[0], s_*o.scale[1], s_*o.scale[2]); n.rotation_euler = (0, 0, r.uniform(0, 6))
    # shed exterior on the left, door open, light spilling
    w2 = wood('#c0563f', '#9c3f32', 'z', planks=(.22, 9), gap='#4a1a28', rough=.6); wh = mat('#fbf0dc', .5)
    sx, sy = -4.0, 4.9; box((sx, sy+1.1, 1.25), (3.2, 2.2, 2.5), w2, .01); [box((sx+s*1.6, sy, 1.25), (.12, .12, 2.5), wh, .01) for s in (-1, 1)]; prism([(-1.95, 0), (1.95, 0), (0, 1.15)], 2.5, w2, loc=(sx, sy+2.3, 2.5), rot=(math.pi/2, 0, 0)); 
    for s in (-1, 1): box((sx+s*.98, sy+1.05, 3.12), (2.42, 2.75, .10), mat('#4a4f96', .7), .02, rot=(0, s*.535, 0))
    box((sx, sy-.01, 1.02), (1.15, .06, 2.04), emit('#ffcf86', 3.4), 0); [box((sx+s*.62, sy-.03, 1.05), (.10, .1, 2.12), wh, .01) for s in (-1, 1)]; box((sx, sy-.03, 2.12), (1.36, .1, .1), wh, .01); box((sx+1.18, sy-.42, 1.02), (.07, .98, 2.0), w2, .01, rot=(0, 0, .35))
    cyl((sx, sy-.03, 2.9), .22, .05, wh, rot=(math.pi/2, 0, 0)); cyl((sx, sy-.06, 2.9), .17, .03, emit('#ffcf86', 3), rot=(math.pi/2, 0, 0)); area((sx, sy-.3, 1.2), (sx+.8, 0, 0), '#ffc878', 1 if DAY else 120, 1.1, 1.6, gloss=False)
    # house on the right with the back door and porch
    hs = mat('#e9d9e4', .7, '#d9c6da', ns=.6, world=True); hx, hy = 4.6, 5.4
    box((hx, hy+2, 2.6), (6.2, 4, 5.2), hs, .02); [box((hx, hy-.012, .25+i*.26), (6.2, .02, .02), mat('#c4b2d0', .7), 0) for i in range(19)]; box((hx, hy-.9, 3.05), (3.2, 1.9, .14), mat('#4a4f96', .7), .03, rot=(-.12, 0, 0)); [box((hx+s*1.45, hy-1.7, 1.45), (.12, .12, 2.9), wh, .012) for s in (-1, 1)]
    box((hx, hy-.85, .14), (3.4, 1.9, .28), wood('#b98a68', '#8a6048', 'x', planks=(.16, 3)), .01); box((hx, hy-1.95, .07), (1.5, .4, .14), wood('#b98a68', '#8a6048', 'x'), .01)
    box((hx-.45, hy-.02, 1.33), (1.0, .08, 2.1), mat('#3fa6a3', .4, coat=.3), .015); box((hx-.45, hy-.07, 1.75), (.62, .03, .85), emit('#ffdf9a', 4), .004); [box((hx-.45+s*.55, hy-.04, 1.35), (.1, .12, 2.2), wh, .01) for s in (-1, 1)]; box((hx-.45, hy-.04, 2.44), (1.2, .12, .1), wh, .01); sph((hx-.10, hy-.09, 1.25), .035, metal('#e8b850'))
    for x, z in ((hx+.95, 1.65), (hx-2.1, 1.65), (hx-1.6, 4.1), (hx+1.6, 4.1)): box((x, hy-.03, z), (1.05, .08, 1.15), wh, .015); box((x, hy-.07, z), (.88, .03, .98), emit('#ffdf9a' if z < 3 else '#5a68c0', 3 if z < 3 else 1), 0); box((x, hy-.09, z), (.05, .03, 1.0), wh, 0); box((x, hy-.09, z), (.9, .03, .05), wh, 0)
    sph((hx, hy-.9, 2.72), .10, emit('#fff0c0', 14)); point((hx, hy-1.0, 2.5), '#ffd08a', 1 if DAY else 95, .1)
    # fence, trees, wood pile, moon
    for x in np.arange(-11, 12, .30): 
        if -2.2 < x < 1.4: prism([(-.13, 0), (.13, 0), (.13, 1.45), (0, 1.62), (-.13, 1.45)], .04, mat('#8f88c8', .7), loc=(x, 7.6, 0), rot=(math.pi/2, 0, 0))
    box((-.4, 7.62, .5), (3.8, .04, .1), mat('#7f78b8', .7), .005); box((-.4, 7.62, 1.15), (3.8, .04, .1), mat('#7f78b8', .7), .005)
    TG = ('#f0952c', '#c8601f') if DAY else ('#3f7f9a', '#2c5a86'); TT = '#7a5038' if DAY else '#4a3a6a'
    tree((-.9, 10.5, 0), 6.6, 2.2, 3, *TG, trunk=TT, leaf=.24, dens=50); tree((-8.4, 9, 0), 7, 2.4, 5, *TG, trunk=TT, leaf=.24, dens=50); tree((9.6, 11, 0), 7.4, 2.4, 7, *TG, trunk=TT, leaf=.24, dens=50)
    for i, (a, b) in enumerate(((0, 0), (.36, 0), (.72, 0), (.18, .31), (.54, .31), (.36, .62))): cyl((-1.75+a, 4.6, .17+b), .175, 1.0, mat('#7a5a7a', .8), rot=(math.pi/2, 0, 0)); cyl((-1.75+a, 4.09, .17+b), .15, .02, mat('#e8c49a', .7, '#d0a478', ns=8), rot=(math.pi/2, 0, 0))
    if DAY:
        sun((-.55, -.6, .62), '#ffe9c0', 5.0, 1.); area((0, -9, 5), (0, 4, 1), '#fff4e0', 560, 9, gloss=False); sky([(0, '#e6f4ff'), (.4, '#8ccaf6'), (1, '#4f9fe8')], .75, 1.); [cloud((x, y, z), s_, k) for x, y, z, s_, k in ((-9, 40, 15, 8, 1), (12, 44, 18, 9, 2), (1, 50, 21, 7, 3))]
    else:
        sph((1.3, 60, 23), 3.1, emit('#fff3d0', 3.2)); sun((-.35, -.45, .82), '#9fb0ff', 1.9, 1.5); area((0, -8, 5), (0, 3, 1), '#a9b4ff', 420, 9, 4, gloss=False); sky([(0, '#5a62c4'), (.35, '#3a43a4'), (1, '#1a2070')], 1.1, 1., stars=1)
yard() if OUT else shed_in()
if DAY: LOOK.update(exp=.76, sat=1.14, wb=(1.01, 1., .98), haze=(60, '#eaf4ff', .22, .8), shadow=(.14, .10, .24), bloom=.12)
else: LOOK.update(exp=.84 if OUT else .98, sat=1.16, wb=(1., 1., 1.02) if OUT else (1.02, 1., .96), haze=(40, '#8f9af0' if OUT else '#ffd9a8', .16, .8), shadow=(.12, .09, .30), bloom=.24)
LN = dict(dir=[-.5, -.82], tint=[.90, .92, 1.0], shade=[.70, .68, .95], rim=[1, .88, .6], rim_side=1, ambient=.7)
LI = dict(dir=[-.2, -.95], tint=[1., .965, .90], shade=[.78, .70, .86], rim=[1, .9, .65], rim_side=0, ambient=.7)
LD = dict(dir=[-.6, -.78], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
if DAY:
    cam('yd', (-.2, -5.6, 1.62), (.05, 6, 1.75), 27, None, None, None, LD, dict(tum=(0, 1.0, 0)), 'the yard by day'); cam('ydm', (-1.0, -3.6, 1.15), (-1.0, 5, 1.15), 29, None, None, None, LD, dict(tum=(-1, 1.0, 0)), 'closer')
elif OUT:
    cam('yard', (-.2, -5.6, 1.62), (.05, 6, 1.75), 27, None, None, None, LN, dict(tum=(0, 1.0, 0)), 'the whole yard')
    cam('yardm', (-1.0, -3.6, 1.15), (-1.0, 5, 1.15), 29, None, None, None, LN, dict(tum=(-1, 1.0, 0)), 'log walk')
    cam('gravel', (0, -.35, .62), (0, 1.35, .03), 34, 5.6, 1.5, None, LN, dict(a=(0, 1.0, 0)), 'stones close')
    cam('porch', (4.1, .3, 1.35), (4.35, 6, 1.32), 32, None, None, None, dict(LN, tint=[1., .97, .93], shade=[.78, .70, .92]), dict(mom=(4.55, 4.5, .28), kid=(3.85, 4.4, .28)), 'back porch')
else:
    cam('in', (0, -5.0, 1.45), (0, 3, 1.12), 31, None, None, None, LI, dict(tum=(0, 1.9, 0), hatch=(0, 1.1, 0)), 'inside the shed')
    cam('low', (.1, -2.9, .62), (0, 1.2, .55), 30, 5.6, 2.7, None, LI, dict(tum=(0, -.2, 0)), 'push ups')
go('shed')
