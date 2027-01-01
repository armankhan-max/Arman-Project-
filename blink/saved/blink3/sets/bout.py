from lib_b import *
# luxury streetwear boutique in the downtown mall. street side y<0, front wall y=0, shop y 0..7, counter at y 5.3
reset(); R = random.Random(8)
white = mat('#fbf6ee', .45); gold = metal('#e0b04a', .2); dk = mat('#2b2850', .4, coat=.3); blk = mat('#232044', .35, coat=.5); pink = mat('#ef6f9a', .5); teal = mat('#2f9a9a', .6, '#27868a', ns=.8, world=True); plum = mat('#5a3f8f', .7, '#4d357e', ns=.8, world=True)
terr = checker('#fff4e6', '#f3ddd0', .9, rough=.10, coat=.8, grout='#d9b98a', dirt=.04); PC = ['#ff6b5a', '#ffc23d', '#3fb8b0', '#5b7fe4', '#a06ae0', '#ff8fb8', '#f4f0ff', '#8fd05a']
box((0, 3.5, -.05), (8.4, 7.2, .1), terr, 0); box((0, 3.5, 3.45), (8.4, 7.2, .1), mat('#3a2f6a', .8), 0)
box((-4.1, 3.5, 1.7), (.2, 7.2, 3.4), plum, 0); box((4.1, 3.5, 1.7), (.2, 7.2, 3.4), teal, 0); box((0, 7.1, 1.7), (8.4, .2, 3.4), plum, 0)
# slatted wood panel behind the till
for i in range(25): box((-.35+i*.115, 6.97, 1.7), (.07, .07, 3.3), wood('#d9a262', '#a8693a', 'z'), .01)
# ---- front wall with window and glass doors
fw = mat('#2f2a5f', .45, '#3a3474', ns=1, coat=.2, world=True)
with into('FR'):
    def fr(x0, x1, z0, z1): box(((x0+x1)/2, 0, (z0+z1)/2), (x1-x0, .24, z1-z0), fw, .012)
    fr(-4.2, -3.7, 0, 3.4); fr(-3.7, -.1, 0, .42); fr(-.1, .55, 0, 3.4); fr(2.65, 4.2, 0, 3.4); fr(-3.7, -.1, 2.75, 3.4); fr(.55, 2.65, 2.45, 3.4)
    for a, b, z0, z1 in ((-3.7, -.1, .42, 2.75), (.55, 2.65, 0, 2.45)):
        for x in (a, b): box((x, -.04, (z0+z1)/2), (.07, .30, z1-z0), gold, .012)
        for z in (z0, z1): box(((a+b)/2, -.04, z), (b-a+.07, .30, .07), gold, .012)
    box((-1.9, -.16, .36), (3.8, .16, .1), white, .02)
with into('GL'):
    box((-1.9, 0, 1.58), (3.6, .012, 2.3), glass('#f2fbff', .02, .05), 0)
with into('DR'):
    for s in (-1, 1):
        x = 1.6+s*.51
        for q in (-1, 1): box((x+q*.47, 0, 1.2), (.055, .06, 2.34), gold, .012)
        for z in (.05, 2.36): box((x, 0, z), (.98, .06, .08), gold, .012)
        box((x, 0, 1.2), (.92, .012, 2.28), glass('#f2fbff', .02, .05), 0); tube([(x-s*.34, -.10, .85), (x-s*.34, -.10, 1.5)], .02, gold); tube([(x-s*.34, .10, .85), (x-s*.34, .10, 1.5)], .02, gold)
# ---- outside
box((0, -3.2, -.06), (30, 6.2, .1), checker('#efe2d4', '#e2cfc2', .7, rough=.35, coat=.3, grout='#b59a8a'), 0)
box((1.6, -.62, .012), (1.7, .85, .03), fabric('#3a3474', '#2b2850'), .012); box((1.6, -.62, .03), (1.5, .66, .01), fabric('#ffc23d', '#e8a82e'), .004); box((1.6, -.62, .036), (1.34, .5, .01), fabric('#3a3474', '#2b2850'), .004)
with into('FR'):
    for a, b, c in ((-4.0, .2, '#ff6b8f'), (.35, 2.85, '#ff6b8f')):     # awnings
        n = int((b-a)/.3); w = (b-a)/n
        for i in range(n): box((a+w*(i+.5), -.50, 2.98), (w*.995, .95, .04), mat('#fff3e6' if i % 2 else c, .7), .006, rot=(.34, 0, 0)); cyl((a+w*(i+.5), -.955, 2.80), w*.5, .03, mat('#fff3e6' if i % 2 else c, .7), rot=(1.57, 0, 0), bevel=.004)
    box((0, -.05, 3.9), (8.6, .3, 1.1), mat('#fff1de', .7, '#f4dfc8', ns=1), .02); box((0, -.2, 3.38), (8.6, .3, .1), gold, .02)
    for x in (-.0+.22, 3.0, -3.95): lathe((x, -.26, 2.02), [(0, .0), (.07, .02), (.09, .22), (.06, .26), (0, .27)], emit('#ffe2a8', 4)); box((x, -.16, 2.15), (.05, .12, .3), gold, .01)
def neigh(x0, x1, c, c2, aw):                     # the next shops of the mall
    box(((x0+x1)/2, .05, 2.3), (x1-x0, .3, 4.6), mat(c, .7, c2, ns=1, world=True), .02); m = (x0+x1)/2; box((m-.5, -.12, 1.5), (2., .06, 1.9), emit('#ffe9c4', 1.2), .01); box((m-.5, -.15, 1.5), (2.14, .05, 2.04), white, .02) if 0 else None
    for q in (-1.05, 0, 1.05): box((m-.5+q, -.16, 1.5), (.06, .07, 2.), white, .01)
    for z in (.52, 2.48): box((m-.5, -.16, z), (2.2, .09, .08), white, .01)
    box((m+1.15, -.12, 1.1), (.9, .08, 2.2), mat(aw, .5), .02); box((m+1.15, -.17, 1.5), (.6, .04, 1.), emit('#ffe9c4', 1.0), .01)
    for i in range(8): w = (x1-x0-.2)/8; box((x0+.1+w*(i+.5), -.48, 2.86), (w*.99, .9, .04), mat('#fff3e6' if i % 2 else aw, .7), .006, rot=(.34, 0, 0))
    for k in range(4): sph((m-1.2+k*.45, -.2, .68+.05*(k % 2)), .13+.03*(k % 2), mat(PC[(k*3+int(x0)) % 8], .4, coat=.4))
neigh(-8.6, -4.3, '#f4c98a', '#e8b878', '#3fb8b0'); neigh(4.3, 8.6, '#9fd0c8', '#8cc0ba', '#ffb02e'); neigh(-13, -8.7, '#f0a89a', '#e0988a', '#5b7fe4'); neigh(8.7, 13, '#c4b0e8', '#b49fe0', '#ff6b5a')
box((0, .3, 6.4), (30, .3, 4), mat('#f6dcc0', .8, '#ecd0b2', ns=.5), 0)
for x, s in ((-4.25, 3), (4.1, 5), (-.0+.05, 9)): 
    if s != 9: cyl((x, -.85, 0), .24, .5, white, r2=.32, z0=True, bevel=.03); bush((x, -.85, .78), .42, s, '#5aa04a', '#2c6e3c', leaf=.09, dens=420)
# across the street
for i, (c, c2, aw) in enumerate((('#f4c98a','#e8b878','#3fb8b0'),('#f0a89a','#e0988a','#5b7fe4'),('#9fd0c8','#8cc0ba','#ff6b5a'),('#c4b0e8','#b49fe0','#ffb02e'),('#f6dcc0','#ecd0b2','#ef6f9a'))):
    x = -14+i*7.; h = 7.5+(i*3 % 4)*.8; box((x, -17, h/2), (6.9, 1, h), mat(c, .7, c2, ns=1, world=True), .03); box((x, -16.45, 1.5), (4.6, .1, 2.2), emit('#ffe9c4', .9), .02); box((x, -16.0, 3.0), (6., 1.1, .12), mat(aw, .6), .03, rot=(-.3, 0, 0))
    for k in range(3):
        for z in (4.6, 6.4): box((x-2+k*2, -16.47, z), (1.1, .08, 1.2), mat('#8fc4e8', .2, coat=.5), .02); box((x-2+k*2, -16.44, z-.66), (1.3, .2, .1), white, .01)
box((0, -11, -.12), (60, 9.4, .1), mat('#7f7aa8', .8, '#746f9c', ns=2), 0); [box((-12+i*3, -11, -.06), (1.3, .16, .01), mat('#fff3e6'), 0) for i in range(10)]
for x in (-5.5, 4.5): tree((x, -7.4, 0), 4.6, 1.5, int(x+9), '#e8a93a', '#c9762a')
# ---- window platform
box((-1.9, .72, .21), (3.5, 1.1, .42), mat('#fff3e6', .4, coat=.3), .03); box((-1.9, .72, .44), (3.3, 1.0, .03), fabric('#ef8fb0', '#e27fa2'), .01)
for x, h, c in ((-3.15, .5, '#ffc23d'), (-.55, .36, '#3fb8b0')): cyl((x, .78, .45), .26, h, mat(c, .4, coat=.4), z0=True, bevel=.02)
def shoe(x, y, z, c, rz=0, s=1.):
    """a chunky sneaker, toe to -y"""
    g0 = set(bpy.data.objects); a = mat(c, .4, coat=.4); w = mat('#ffffff', .4); d = mat(R.choice(PC), .4)
    box((0, 0, .022), (.105, .30, .044), w, .018, seg=3); sph((0, -.085, .062), .052, a, (1, 1.35, .75)); sph((0, .06, .085), .055, a, (.92, 1.35, 1.05)); sph((0, .10, .135), .042, d, (1, 1.05, .8)); box((.051, .02, .075), (.006, .11, .025), d, .003, rot=(.35, 0, 0)); box((-.051, .02, .075), (.006, .11, .025), d, .003, rot=(.35, 0, 0)); [box((0, -.055+i*.03, .105+i*.014), (.06, .009, .008), w, .003) for i in range(3)]
    new = [o for o in bpy.data.objects if o not in g0]; bpy.context.view_layer.update(); M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Scale(s, 4)
    for o in new: o.matrix_world = M @ o.matrix_world
shoe(-3.2, .70, .95, '#ff6b5a', .5, 1.3); shoe(-3.0, .72, .95, '#ff6b5a', .3, 1.3); shoe(-.6, .7, .81, '#5b7fe4', -.5, 1.3); shoe(-.42, .74, .81, '#5b7fe4', -.7, 1.3)
# ---- shoe wall, left
wl = wood('#d9a262', '#a8693a', 'y')
for k in range(5):
    z = .42+k*.44; box((-3.84, 3.4, z), (.34, 3.6, .04), wl, .01); box((-3.96, 3.4, z-.03), (.03, 3.5, .015), emit('#ffdba0', 5), 0)
    for j in range(8):
        y = 1.85+j*.445
        if R.random() < .93: c = R.choice(PC); [shoe(-3.84, y+q, z+.02, c, -1.57+R.uniform(-.15, .15)) for q in (-.065, .065)]
for y in (1.58, 5.22): box((-3.84, y, 1.35), (.36, .05, 2.6), wl, .01)
with into('SET'): box((-2.9, 3.4, .22), (.5, 1.5, .40), fabric('#ffc23d', '#e8a82e'), .08, seg=4)
# ---- rails of clothes, right
for y0 in (1.3, 3.3):
    for z in (1.02, 2.1):
        tube([(3.95, y0, z+.0), (3.55, y0, z), (3.55, y0+1.7, z), (3.95, y0+1.7, z)], .016, gold, smooth=False)
        for i in range(13):
            y = y0+.12+i*.122; c = R.choice(PC); cushion((3.55, y, z-.43), (.50, .085, .72), fabric(c, dark(c, .85)), puff=.25, seed=i); tube([(3.55, y, z+.03), (3.55, y, z-.05), (3.36, y, z-.13)], .007, gold)
# ---- glass show case
VX, VY = -1.75, 4.55
box((VX, VY, .25), (1.5, .62, .5), blk, .02); box((VX, VY, .52), (1.44, .56, .03), fabric('#ef6f9a', '#e05f8c'), .005)
with into('VG'):
    box((VX, VY, .80), (1.5, .62, .56), glass('#eaf8ff', .02, .10), .01); box((VX, VY, 1.09), (1.54, .66, .03), glass('#ffffff', .02, .28), .006)
    for sx in (-1, 1):
        for sy in (-1, 1): box((VX+sx*.755, VY+sy*.315, .8), (.03, .03, .58), gold, .006)
    for sy in (-1, 1): box((VX, VY+sy*.325, 1.09), (1.56, .03, .035), gold, .006)
    for sx in (-1, 1): box((VX+sx*.77, VY, 1.09), (.03, .66, .035), gold, .006)
for i, c in enumerate(('#ffc23d', '#a06ae0', '#3fb8b0')): cyl((VX-.48+i*.48, VY, .535), .14, .1, white, z0=True, bevel=.01); shoe(VX-.48+i*.48, VY, .64, c, .6, 1.05)
# ---- counter
with into('CT'):
    box((1., 5.3, .47), (2.5, .62, .94), mat('#fff3e6', .4, '#f6e4d4', ns=1, coat=.3), .03); box((1., 5.28, .97), (2.66, .74, .06), mat('#3a3474', .12, '#4a4290', ns=3, coat=.8), .02)
    for i in range(12): box((-.12+i*.204, 4.985, .5), (.10, .03, .8), gold if i % 2 else pink, .012)
    box((1.85, 5.38, 1.05), (.42, .36, .10), blk, .02); box((1.85, 5.46, 1.27), (.46, .05, .32), blk, .02, rot=(.22, 0, 0)); box((1.85, 5.495, 1.275), (.40, .02, .26), emit('#9fe0ff', 1.6), .01, rot=(.22, 0, 0))
    cyl((-.02, 5.38, 1.0), .09, .17, mat('#3fb8b0', .3, coat=.7), r2=.11, z0=True, bevel=.02); [sph((-.02+.07*math.cos(a), 5.38+.07*math.sin(a), 1.24+.04*(k % 2)), .07, mat(c, .6)) for k, (a, c) in enumerate(((0, '#ff8fb8'), (2.1, '#ffc23d'), (4.2, '#ff6b5a')))]
# shelves with folded clothes and boxes behind the till
for k, z in enumerate((1.15, 1.62, 2.09)):
    for s in (-1, 1):
        cx = -2.1 if s < 0 else 3.05; box((cx, 6.82, z), (1.7 if s < 0 else 1.3, .36, .04), white, .01); box((cx, 6.95, z-.035), (1.6 if s < 0 else 1.2, .03, .015), emit('#ffdba0', 5), 0)
        for j in range(5 if s < 0 else 4):
            x = cx-(.66 if s < 0 else .46)+j*.33
            if (j+k) % 2: [cushion((x, 6.82, z+.05+q*.06), (.28, .28, .07), fabric(PC[(j+k+q*3) % 8]), puff=.3, seed=q) for q in range(4)]
            else: box((x, 6.82, z+.11), (.28, .22, .17), mat(PC[(j*2+k) % 8], .5), .01); box((x, 6.82, z+.205), (.30, .24, .03), mat('#ffffff', .5), .008)
box((-2.1, 6.8, .5), (1.7, .4, 1.), blk, .02); box((3.05, 6.8, .5), (1.3, .4, 1.), blk, .02)
# ---- neon sign: a hanger with a lightning bolt
NX, NZ = 1.02, 2.52; Y = 6.86
def neon(p, c, s=9., r=.022, cyc=False): tube([(NX+x, Y, NZ+z) for x, z in p], r, emit(c, s), cyclic=cyc, smooth=False)
box((NX, 6.90, NZ+.02), (1.75, .03, 1.02), mat('#1d1a3f', .3, coat=.6), .05, seg=4)
neon([(-.66, -.20), (0, .17), (.66, -.20)], '#ff5fa8', cyc=True); tube([(NX+x, Y, NZ+z) for x, z in ((0, .17), (0, .25), (.07, .30), (.08, .38), (0, .43), (-.08, .37))], .022, emit('#ff5fa8', 9.)); neon([(.07, .08), (-.10, -.11), (.0, -.11), (-.07, -.33), (.13, -.06), (.02, -.06)], '#ffe066', 10, .018, True)
tube([(NX-.80, Y, NZ-.42), (NX+.80, Y, NZ-.42)], .016, emit('#5fe0ff', 8)); tube([(NX-.80, Y, NZ+.47), (NX-.25, Y, NZ+.47)], .016, emit('#5fe0ff', 8)); tube([(NX+.25, Y, NZ+.47), (NX+.80, Y, NZ+.47)], .016, emit('#5fe0ff', 8))
# ceiling lamps
for y in (1.6, 3.4, 5.1):
    for x in (-2.4, 0, 2.4): between((x, y, 3.4), (x, y, 2.86), .008, gold); lathe((x, y, 2.66), [(0, .2), (.06, .2), (.17, .02), (.18, 0)], mat('#ffc23d' if (x+y) % 2 > 1 else '#fff3e6', .4, coat=.4)); sph((x, y, 2.70), .075, emit('#fff0cc', 7))
box((.9, 2.55, .012), (1.3, 3.9, .02), fabric('#ef8fb0', '#e27fa2'), .01); [box((.9+s*.56, 2.55, .024), (.06, 3.8, .006), fabric('#fff3e6'), 0) for s in (-1, 1)]
# ---- lights
sun((-.45, -.75, .62), '#ffe0b0', 5.5, 1.5); area((0, -6.5, 4.4), (0, 0, 1.2), '#fff0dc', 260, 8, 4, gloss=False)
area((0, 3.4, 3.3), (0, 3.4, 0), '#ffeed8', 190, 7, 6, gloss=False); area((1, 3.2, 2.9), (1, 6.4, 1.2), '#ffe6c8', 70, 2.4, gloss=False); area((NX, 6.6, NZ), (NX, 4.5, 1.1), '#ff7fc0', 34, 1.4, .7, gloss=False); area((-1.9, .5, 2.7), (-1.9, .8, 1), '#fff0cc', 45, 2.6, .5, gloss=False); area((1, 6.3, 2.6), (1, 2, 1.1), '#ffdcd0', 60, 3, 1, gloss=False)
sky([(0, '#dff0ff'), (.4, '#8fccf8'), (1, '#4f98e8')], .9, 1.4)
LOOK.update(exp=.9, sat=1.16, haze=(60, '#ffe0d0', .30, .7), bloom=.2, shadow=(.16, .08, .28))
Li = dict(dir=[.25, -.95], tint=[1.05, 1.0, .97], shade=[.74, .62, .84], rim=[1, .68, .86], rim_side=1, ambient=.72); Lo = dict(dir=[-.5, -.85], tint=[1.05, 1.02, .96], shade=[.76, .68, .84], rim=[1, .93, .74], rim_side=-1, ambient=.72)
mo = dict(you=(1.25, -.62, 0), nad=(.1, -.75, 0), jac=(-1.9, .62, .45), mat=(1.6, -.62, 0)); mi = dict(you=(.85, 4.5, 0), cash=(1.0, 6.05, 0), nad=(-.85, 4.35, 0), wom=(-3.0, 3.0, 0), l1=(1.1, 3.5, 0), l2=(.75, 2.7, 0), l3=(1.25, 1.9, 0))
def only(*hide):
    def f():
        for n in ('FR', 'GL', 'DR', 'CT', 'VG'):
            for o in bpy.data.collections[n].objects: o.hide_render = n in hide
    return f
cam('ext', (-.35, -6.3, 1.55), (-.35, 0, 1.62), 30, None, None, None, Lo, mo, 'storefront in the mall', only())
cam('win', (-1.75, -2.9, 1.42), (-1.75, 0, 1.38), 32, None, None, None, Lo, mo, 'shop window', only())
cam('mat', (1.6, -3.3, 1.42), (1.6, 0, 1.22), 33, None, None, None, Lo, mo, 'glass doors, doormat', only())
cam('peek', (1.05, -1.3, 1.45), (1.0, 5.9, 1.36), 46, 3.2, (1, 5.9, 1.3), {'fg2': ['DR'], 'fg': ['CT']}, Li, mi, 'through the glass doors', only('GL', 'FR'))
cam('wide', (-.75, .35, 1.75), (.35, 6, 1.02), 24, None, None, {'fg': ['CT']}, Li, mi, 'whole shop from the door', only('FR', 'GL', 'DR'))
cam('cash', (1.0, 3.35, 1.42), (1.0, 6.5, 1.38), 32, None, None, {'fg': ['CT']}, Li, mi, 'cashier behind the counter', only('FR', 'GL', 'DR'))
cam('two', (-1.55, 3.15, 1.42), (1.05, 5.45, 1.14), 31, None, None, {'fg': ['CT']}, Li, mi, 'across the counter, from the side', only('FR', 'GL', 'DR', 'VG'))
cam('you', (1.05, 6.35, 1.5), (.95, 1, 1.02), 32, None, None, None, dict(Li, dir=[-.1, -1], rim=[1, .9, .7], rim_side=1), mi, 'what the cashier sees', only('CT'))
cam('disp', (.75, 2.75, 1.32), (-1.6, 4.75, 1.02), 34, None, None, {'fg': ['VG']}, Li, mi, 'glass case', only('FR', 'GL', 'DR', 'CT'))
cam('rack', (-.9, 2.6, 1.38), (-4, 3.5, 1.2), 32, None, None, None, Li, mi, 'shoe wall', only('FR', 'GL', 'DR', 'VG'))
cam('neon', (1.0, 4.3, 1.3), (1.02, 6.9, 2.5), 40, None, None, None, Li, mi, 'the neon sign from below', only('FR', 'GL', 'DR', 'CT'))
go('bout')
