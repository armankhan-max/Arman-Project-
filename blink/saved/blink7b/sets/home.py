from lib_b import *
reset(); R = random.Random(21)
wallc = mat('#efd9b4', .85, '#e2c493', ns=.6, bump=.2, bs=18, world=True); trim = mat('#fff6e6', .45, na=.15); oak = wood('#dcaa70', '#b27a48', 'x', planks=(1.7, .17), rough=.32, coat=.4, world=True); lw = wood('#d9a262', '#a8693a', 'x'); lz = wood('#d9a262', '#a8693a', 'z'); brass = metal('#e2b45a', .25); dk = mat('#4a3f55', .5)
sofa = fabric('#e6cfa6', '#c9a878'); teal = fabric('#4fa39a'); cor = fabric('#e8805a'); must = fabric('#f0b04a')
# room x -4.6..4.6 , y -3.5..5  back wall y=5 ; closet door on back wall right x 1.55..2.45
box((0, .75, -.05), (9.4, 8.6, .1), oak, 0); H = 2.85
DX0, DX1, DH = 1.5, 2.42, 2.08
for a, b, z0, z1 in ((-4.7, DX0, 0, H), (DX1, 4.7, 0, H), (DX0, DX1, DH, H)): cbox((a, 5, z0), (b, 5.15, z1), wallc, 0)
cbox((4.6, -3.6, 0), (4.75, 5.1, H), wallc, 0); cbox((-4.7, -3.7, 0), (4.7, -3.6, H), wallc, 0)
box((0, .75, H+.05), (9.5, 8.8, .1), mat('#fff3dc', .9), 0)
# left wall with big window
WY0, WY1, WZ0, WZ1 = .2, 3.6, .55, 2.35
for a, b, z0, z1 in ((-3.6, WY0, 0, H), (WY1, 5.1, 0, H), (WY0, WY1, 0, WZ0), (WY0, WY1, WZ1, H)): cbox((-4.75, a, z0), (-4.6, b, z1), wallc, 0)
for y in np.linspace(WY0, WY1, 4): box((-4.62, y, (WZ0+WZ1)/2), (.14, .08, WZ1-WZ0+.1), trim, .01)
for z in (WZ0, 1.75, WZ1): box((-4.62, (WY0+WY1)/2, z), (.14, WY1-WY0+.12, .07), trim, .01)
box((-4.5, (WY0+WY1)/2, WZ0-.02), (.36, WY1-WY0+.25, .05), trim, .015)
def drape(x, y, w, z0, z1, m, n=30, amp=.05):
    V = [(x+amp*math.sin(i*1.25)+.01*j, y+w*(i/(n-1)-.5)*(1+.12*j), z) for j, z in enumerate((z1, (z0+z1)/2, z0)) for i in range(n)]; mesh(V, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(2) for i in range(n-1)], m, smooth=True)
drape(-4.44, WY0-.25, .6, .03, 2.6, must); drape(-4.44, WY1+.25, .6, .03, 2.6, must); between((-4.44, WY0-.8, 2.62), (-4.44, WY1+.8, 2.62), .018, brass); [sph((-4.44, y, 2.62), .04, brass) for y in (WY0-.8, WY1+.8)]
# skirting, crown, wainscot frames
cbox((-4.6, 4.97, 0), (DX0-.1, 5, .14), trim, .008); cbox((DX1+.1, 4.97, 0), (4.6, 5, .14), trim, .008); cbox((4.57, -3.6, 0), (4.6, 5, .14), trim); cbox((-4.6, -3.6, 0), (-4.57, 5, .14), trim)
cbox((-4.6, 4.92, H-.1), (4.6, 5, H), trim, .02); cbox((4.52, -3.6, H-.1), (4.6, 5, H), trim, .02); cbox((-4.6, -3.6, H-.1), (-4.52, 5, H), trim, .02)
# closet: door + dark interior
fr = .1
cbox((DX0-fr, 4.95, 0), (DX0, 5.15, DH+fr), trim, .012); cbox((DX1, 4.95, 0), (DX1+fr, 5.15, DH+fr), trim, .012); cbox((DX0-fr, 4.94, DH), (DX1+fr, 5.15, DH+fr), trim, .012)
blk = mat('#1d1626', .95, na=.2)
cbox((DX0-.4, 6.2, 0), (DX1+.4, 6.25, 2.4), blk, 0); cbox((DX0-.45, 5.15, 0), (DX0-.4, 6.25, 2.4), blk, 0); cbox((DX1+.4, 5.15, 0), (DX1+.45, 6.25, 2.4), blk, 0); cbox((DX0-.45, 5.15, 2.4), (DX1+.45, 6.25, 2.45), blk, 0); cbox((DX0-.45, 5.1, -.02), (DX1+.45, 6.25, 0.002), blk, 0)
between((DX0-.4, 5.65, 1.85), (DX1+.4, 5.65, 1.85), .016, brass)
for k, x in enumerate((1.62, 1.74, 1.95)): cushion((x, 5.65, 1.33), (.07, .42, .85), fabric(('#5a3a4a', '#3a4a5a', '#6a4a3a')[k]), puff=.2, seed=k); tube([(x, 5.65, 1.74), (x, 5.65, 1.84), (x+.0, 5.68, 1.88)], .006, brass)
with grab() as gd:   # hinge at origin, door extends to -x
    w = DX1-DX0-.02; dm = mat('#f4e2c0', .42, '#e0c49a', ns=1.5, na=.35, bump=.08, coat=.15); box((-w/2, 0, DH/2), (w, .045, DH-.02), dm, .006)
    for z0, z1 in ((.16, .92), (1.06, 1.94)):
        for s in (-1, 1):
            c = -w/2+s*w*.225; box((c, -.024, (z0+z1)/2), (w*.36, .014, z1-z0), trim, .01); box((c, -.03, (z0+z1)/2), (w*.28, .016, z1-z0-.09), dm, .012)
    sph((-w+.08, -.075, 1.0), .034, brass); cyl((-w+.08, -.04, 1.0), .016, .06, brass, rot=(1.57, 0, 0)); cyl((-w+.08, -.027, 1.), .036, .01, brass, rot=(1.57, 0, 0)); [box((-.005, -.02, z), (.02, .03, .1), brass, .003) for z in (.25, 1.05, 1.85)]
gd.move((DX1-.01, 4.985, .012), math.radians(17))
# ---- fireplace-ish shelf wall / console center-left on back wall
box((-1.6, 4.78, .42), (1.9, .4, .06), lw, .012); box((-1.6, 4.78, .2), (1.8, .36, .38), mat('#fff3dc', .5), .015); [box((-2.05+k*.45*2, 4.585, .2), (.86, .02, .32), lw, .008) for k in range(2)]
def art(x, z, w, h, k, wall='y', p=4.96):
    g0 = set(bpy.data.objects); r = random.Random(k); box((0, 0, 0), (w, .04, h), lz if k % 2 else trim, .01); box((0, -.018, 0), (w-.08, .012, h-.08), mat('#fff3dc', .8), 0)
    cc = ['#e8805a', '#4fa39a', '#f0b04a', '#e9bfa0', '#6a7fae', '#b5654a']
    if k % 3 == 0:
        for i in range(3): sph((r.uniform(-w*.18, w*.18), -.026-.002*i, r.uniform(-h*.22, h*.22)), min(w, h)*r.uniform(.16, .27), mat(cc[(i+k) % 6], .8), (1, .02, r.uniform(.8, 1.3)), bump=.12, freq=1, seed=i+k)
    elif k % 3 == 1:
        for i in range(4): a = r.uniform(.5, 1); prism([(-w*.42, -h*.42), (w*.42, -h*.42), (w*.42, h*(.25-.18*i)), (w*.1, h*(.32-.17*i-.08*a)), (-w*.15, h*(.22-.15*i)), (-w*.42, h*(.3-.2*i))], .002, mat(cc[(i+k) % 6], .8), (0, -.026-.002*i, 0), (1.57, 0, 0), 0)
        sph((w*.2, -.026, h*.3), w*.07, mat('#f0b04a'), (1, .02, 1))
    else:
        for i in range(4): tube([(w*(.38-.08*i)*math.cos(a), -.028, -h*.3+h*(.62-.13*i)*math.sin(a)) for a in np.linspace(0, 3.14, 9)], w*.025, mat(cc[(i+k) % 6], .8), res=1)
    bpy.context.view_layer.update(); M = (Matrix.Translation((x, p, z)) if wall == 'y' else Matrix.Translation((p, x, z)) @ Matrix.Rotation(-math.pi/2, 4, 'Z'))
    for o in [o for o in bpy.data.objects if o not in g0]: o.matrix_world = M @ o.matrix_world
art(-1.6, 1.62, 1.25, .95, 1); art(-3.6, 1.7, .62, .82, 3); art(.35, 1.65, .7, .95, 5); art(3.55, 1.68, .75, 1., 9); art(1.9, 1.6, 1.3, .9, 4, 'x', 4.56)
def vase(x, y, z, r, h, c, fl=True, seed=0):
    lathe((x, y, z), [(0, 0), (r*.6, 0), (r, h*.35), (r*.8, h*.7), (r*.35, h*.9), (r*.45, h), (r*.38, h), (r*.28, h*.88), (0, h*.8)], mat(c, .3, coat=.5))
    q = random.Random(seed)
    if fl:
        for k in range(9): a = k*2.4; e = (x+math.cos(a)*r*1.4*q.uniform(.5, 1.2), y+math.sin(a)*r*1.4*q.uniform(.5, 1), z+h+q.uniform(.15, .32)); tube([(x, y, z+h*.9), ((x+e[0])/2, (y+e[1])/2, z+h*1.2), e], .004, mat('#6f9a4a')); sph(e, .035, mat(('#ffe3c0', '#f3a07a', '#fff6e6')[k % 3], .8), bump=.3, n=2, seed=k)
        o = leafblob([((x, y, z+h+.1), r*1., .7)], leafmat('#7fa85a', '#4a7a4a'), .06, 700, seed, core=.4)
vase(-2.25, 4.76, .45, .1, .28, '#4fa39a', True, 1); [box((-1.45+k*.012, 4.76, .47+k*.035), (.34-.02*k, .24, .032), mat(('#e8805a', '#fff3dc', '#6a7fae')[k]), .004) for k in range(3)]; sph((-1.45, 4.74, .6), .055, brass, bump=.0); cyl((-.95, 4.76, .45), .045, .14, mat('#fff3dc'), z0=True); sph((-.95, 4.76, .61), .012, emit('#ffc060', 30), (1, 1, 2))
# ---- sofa under the window side, facing +x... placed along left, facing right/back
with grab() as gs:
    box((0, 0, .2), (2.3, .9, .22), sofa, .06, seg=4); [cushion((-.55+1.1*k, -.05, .39), (1.08, .82, .22), sofa, puff=.14, seed=k) for k in range(2)]; [cushion((-.55+1.1*k, .33, .68), (1.06, .26, .56), sofa, rot=(-.16, 0, 0), puff=.2, seed=k+3) for k in range(2)]; [box((s*1.2, 0, .36), (.24, .95, .5), sofa, .09, seg=4) for s in (-1, 1)]; [cyl((s*1.1, t*.35, 0), .025, .1, lz, r2=.035, z0=True) for s in (-1, 1) for t in (-1, 1)]
    cushion((-.85, .12, .68), (.44, .16, .44), teal, rot=(-.25, .15, .2), puff=.45); cushion((.82, .12, .68), (.44, .16, .44), cor, rot=(-.25, -.2, -.2), puff=.45); cushion((.45, .05, .64), (.36, .14, .34), fabric('#f0b04a', pattern='stripes', psize=.06, plane='xz'), rot=(-.3, .1, 0), puff=.45)
    cushion((-1.2, -.02, .63), (.3, .7, .05), fabric('#e8805a', pattern='gingham', psize=.07, pcol='#fff3dc'), puff=.1)
gs.move((-2.75, 3.1, 0), math.radians(8))
# rug + coffee table
def rugm(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]; a = t.math('PINGPONG', t.math('ADD', x, y), .22); b = t.math('PINGPONG', t.math('SUBTRACT', x, y), .22); f = t.math('LESS_THAN', t.math('MINIMUM', a, b), .022); c = t.mix(t.noise(v, 5, 4), '#f6e3c0', '#dcbb8c'); c = t.mix(f, c, '#4fa39a'); return dict(col=c, rough=1, bump=t.noise(v, 220, 2), bstr=.7, bdist=.006, sheen=.4)
box((-2.55, 1.75, .008), (3., 2.1, .02), custom(rugm), .008); [between((-2.55+s*1.5, .72+k*.05, .012), (-2.55+s*1.57, .72+k*.05+R.uniform(-.01, .01), .006), .006, trim, 5) for s in (-1, 1) for k in range(42)]
with into('CT'):
  cyl((-2.5, 1.75, .38), .55, .045, lw, bevel=.015); [between((-2.5+.35*math.cos(a), 1.75+.35*math.sin(a), 0), (-2.5+.25*math.cos(a), 1.75+.25*math.sin(a), .37), .022, lz) for a in (.5, 2.6, 4.7)]; vase(-2.35, 1.85, .405, .075, .2, '#e8805a', True, 5); [box((-2.72, 1.7, .415+k*.028), (.3, .22, .026), mat(('#6a7fae', '#f0b04a')[k]), .004, rot=(0, 0, .3+k*.2)) for k in range(2)]
# armchair, floor lamp, plant
with grab() as ga: box((0, 0, .22), (.8, .8, .2), teal, .06, seg=4); cushion((0, -.05, .4), (.62, .66, .2), teal, puff=.15); cushion((0, .32, .74), (.74, .24, .66), teal, rot=(-.18, 0, 0), puff=.25); [box((s*.4, 0, .42), (.16, .8, .42), teal, .07, seg=4) for s in (-1, 1)]; [cyl((s*.3, t*.3, 0), .02, .14, lz, r2=.03, z0=True) for s in (-1, 1) for t in (-1, 1)]
ga.move((-.45, 3.6, 0), math.radians(-28))
cyl((-4.05, 4.45, 0), .17, .03, brass, z0=True); between((-4.05, 4.45, 0), (-4.05, 4.45, 1.55), .014, brass); lathe((-4.05, 4.45, 1.5), [(.24, 0), (.15, .32)], custom(lambda t: dict(col='#fff0cf', rough=.9, emit='#ffcf8a', estr=2.2))); point((-4.05, 4.45, 1.62), '#ffc070', 45, .08)
def plant(x, y, s, seed, pot='#fff3dc'):
    r = random.Random(seed); lathe((x, y, 0), [(0, 0), (.15*s, 0), (.2*s, .34*s), (.18*s, .35*s), (.17*s, .3*s), (0, .3*s)], mat(pot, .4, coat=.3)); V = []; F = []
    for k in range(17):
        a = k*2.4; L = r.uniform(.6, 1.1)*s; h = r.uniform(.6, 1.25)*s; b = len(V)
        for j in range(8): q = j/7; rr = L*.6*q; z = .3*s+h*math.sin(q*1.9); w = .11*s*math.sin(math.pi*min(1, max(0, q*1.15-.15))**.8)+.006; sx, sy = -math.sin(a)*w, math.cos(a)*w; V += [(x+rr*math.cos(a)-sx, y+rr*math.sin(a)-sy, z+.02), (x+rr*math.cos(a), y+rr*math.sin(a), z), (x+rr*math.cos(a)+sx, y+rr*math.sin(a)+sy, z+.02)]
        for j in range(7): F += [(b+3*j, b+3*j+1, b+3*j+4, b+3*j+3), (b+3*j+1, b+3*j+2, b+3*j+5, b+3*j+4)]
    mesh(V, F, leafmat('#5f9f52', '#2f6a4a'), smooth=True)
plant(.72, 4.5, .95, 1, '#e8805a'); plant(4.05, 4.4, 1.25, 2); plant(-4.05, -.4, 1.1, 3, '#4fa39a')
# right wall console with lamp
box((4.33, 1.9, .78), (.4, 1.5, .05), wood('#d9a262', '#a8693a', 'y'), .012); [box((4.33+s*.15, 1.9+t*.68, .38), (.05, .05, .76), lz, .006) for s in (-1, 1) for t in (-1, 1)]; vase(4.33, 1.4, .805, .1, .24, '#f0b04a', False); lathe((4.33, 2.35, .805), [(0, 0), (.09, 0), (.1, .1), (.03, .22), (.02, .32)], mat('#4fa39a', .3, coat=.5)); lathe((4.33, 2.35, 1.1), [(.18, 0), (.11, .24)], custom(lambda t: dict(col='#fff0cf', rough=.9, emit='#ffcf8a', estr=2.2))); point((4.33, 2.35, 1.2), '#ffc070', 22, .06); [box((4.33, 1.85, .82+k*.03), (.2, .28, .028), mat(('#6a7fae', '#e8805a', '#fff3dc')[k]), .004) for k in range(3)]
box((1.25, 2.55, .006), (3.2, 2.3, .02), custom(lambda t: dict(col=t.mix(t.noise(t.pos(), 4, 5), '#f3dfba', '#d9bb8c'), rough=1, bump=t.noise(t.pos(), 230, 2), bstr=.8, bdist=.008, sheen=.5)), .01)
marble = None
# exterior
box((-40, 2, -.4), (70, 90, .1), mat('#7fb04a', .9), 0); [tree((-11-R.uniform(0, 7), -5+k*3.3, -.4), 5, 1.8, k, '#7fb545', '#3f7a35') for k in range(6)]
fw = mat('#fff3dc', .6); [box((-8, -6+k*.22, .2), (.03, .14, 1.1), fw, .01) for k in range(70)]; [box((-8.03, 2, z), (.03, 17, .08), fw, .005) for z in (.0, .45)]
box((-17, 1.5, 2.2), (6, 8, 5), mat('#d9806a', .8), .03); prism([(-3.6, 0), (3.6, 0), (0, 2.4)], 8.6, mat('#5f5a7a', .8), (-17, 5.8, 4.7), (math.pi/2, 0, 0), .02); [box((-13.98, .2+k*2.6, 2.6), (.05, 1.1, 1.3), fw, .01) for k in range(2)]; [box((-13.95, .2+k*2.6, 2.6), (.05, .9, 1.1), mat('#3a4a6a', .1), 0) for k in range(2)]
# ---- lights
sun((-.86, .16, .5), '#ffdc9c', 7, .8); area((-4.45, 1.9, 1.5), (0, 1.9, .9), '#e6f0ff', 210, 3.3, 1.7); area((.2, .8, 2.75), (0, .8, 0), '#fff0d8', 170, 6, 6, gloss=False); area((-.8, -3.1, 2.4), (1, 3, 1.1), '#ffe9d0', 170, 2.6)
sky([(0, '#c8e8ff'), (.4, '#7fc0f5'), (1, '#4a98e4')], .7, 1.3)
for o in bpy.data.objects:
    if o.location.x < -6 and o.type != 'LIGHT': o.visible_shadow = False
LOOK.update(exp=.8, sat=1.12, haze=(40, '#ffe8c0', .35, .7), bloom=.18)
L = dict(dir=[-.8, -.5], tint=[1.05, 1.01, .93], shade=[.76, .66, .74], rim=[1, .92, .7], rim_side=-1, ambient=.72)

def door(deg):
    def f():
        for o, m in DM: o.matrix_world = Matrix.Translation((DX1-.01, 4.985, .012)) @ Matrix.Rotation(math.radians(deg), 4, 'Z') @ m
    return f
bpy.context.view_layer.update(); _inv = (Matrix.Translation((DX1-.01, 4.985, .012)) @ Matrix.Rotation(math.radians(17), 4, 'Z')).inverted(); DM = [(o, _inv @ o.matrix_world) for o in gd.obs]
# the live rig: tripod, phone, ring light
dk2 = mat('#2b2850', .4, coat=.4)
with into('RIG'):
    TX, TY = -1.55, .72
    for k in range(3): a = k*math.tau/3+.4; between((TX, TY, .62), (TX+.34*math.cos(a), TY+.34*math.sin(a), 0), .014, dk2)
    between((TX, TY, .6), (TX, TY, 1.16), .013, dk2); tube([(TX+.19*math.cos(a), TY+.02, 1.34+.19*math.sin(a)) for a in np.linspace(0, math.tau, 33)[:-1]], .022, emit('#fff4e0', 6), cyclic=True); box((TX, TY, 1.34), (.085, .014, .17), dk2, .012); box((TX-.02, TY-.010, 1.395), (.034, .006, .036), mat('#4a4878', .3, coat=.6), .006); [sph((TX-.028+.016*(q%2), TY-.014, 1.387+.016*(q//2)), .006, mat('#0f0e20', .1, coat=1), n=2) for q in range(4)]; box((TX, TY+.009, 1.34), (.076, .004, .158), emit('#ffb0c8', 2.2), .008)
def pre(d, *h):
    def f():
        door(d)()
        for k in ('CT', 'RIG'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
ms = dict(you_seat=(-3.18, 2.92, .48), nad_seat=(-2.34, 3.04, .48)); md = dict(you=(1.55, 4.2, 0), nad=(.95, 4.0, 0), clo=(1.96, 5.3, 0))
cam('couch', (-1.95, -1.25, 1.42), (-2.62, 3.2, .92), 31, None, None, {'fg': ['CT', 'RIG']}, L, ms, 'the couch with the live rig', pre(0))
cam('live', (-2.66, .55, 1.22), (-2.76, 3.3, .98), 30, None, None, None, L, ms, 'what the phone sees', pre(0, 'CT', 'RIG'))
cam('ccu', (-2.7, 1.0, 1.25), (-2.78, 3.3, 1.18), 36, .9, 2.0, None, L, ms, 'single soft', pre(0, 'CT', 'RIG'))
cam('hallo', (1.25, 1.1, 1.42), (1.72, 5, 1.10), 31, None, None, None, L, md, 'closet door open', pre(78, 'CT', 'RIG'))
cam('hallc', (1.25, 1.1, 1.42), (1.72, 5, 1.10), 31, None, None, None, L, md, 'closet door shut', pre(0, 'CT', 'RIG'))
go('home')
