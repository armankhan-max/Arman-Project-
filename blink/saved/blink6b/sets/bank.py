from lib_b import *
# bank hall: doors at y -7, counter along y 0..0.75, tellers behind at y 1.25, vault at the back wall y 4.6
reset(); R = random.Random(12)
mar = custom(lambda t: (lambda v, n: dict(col=t.mix(t.ramp(t.math('ABSOLUTE', t.math('SUBTRACT', n, .5)), [(0., .8), (.035, 0.)]), t.mix(t.noise(v, 2, 4), '#fff6ea', '#f0dfd0'), '#c39a86'), rough=.14, coat=.7))(t.pos(), t.noise(t.pos(), 2.2, 8, .62, 1.6)))
grn = custom(lambda t: (lambda v, n: dict(col=t.mix(t.ramp(t.math('ABSOLUTE', t.math('SUBTRACT', n, .5)), [(0., .34), (.018, 0.)]), t.mix(t.noise(v, 2, 4), '#1f8a78', '#14665e'), '#8fd0bc'), rough=.14, coat=.7))(t.pos(), t.noise(t.pos(), 2.6, 8, .62, 1.6)))
gold = metal('#e6b650', .2); wd = wood('#b5703c', '#7d4424', 'x', coat=.4, rough=.35); wdz = wood('#b5703c', '#7d4424', 'z', coat=.4, rough=.35); wall = mat('#f3dfc0', .8, '#e8cda4', ns=.6, world=True); cream = mat('#fff4e2', .5, na=.1); dk = mat('#2b2850', .4, coat=.4); steel = metal('#b9c2d6', .25)
terr = checker('#fff0dc', '#e9b98a', .8, rough=.10, coat=.8, grout='#c98f5a', dirt=.04); H = 4.2
box((0, -1.5, -.05), (13, 13, .1), terr, 0); box((0, -1.5, H+.05), (13, 13, .1), cream, 0)
box((-6.4, -1.5, H/2), (.2, 13, H), wall, 0); box((6.4, -1.5, H/2), (.2, 13, H), wall, 0); box((0, 4.9, H/2), (13, .2, H), wall, 0)
# wooden wainscot and mouldings of the back wall
box((0, 4.76, .6), (12.8, .08, 1.2), wd, .01); box((0, 4.70, 1.23), (12.8, .14, .08), wd, .02); [box((-6+i*1.0, 4.70, .62), (.78, .04, .86), wdz, .02) for i in range(13)]
for z in (H-.14, H-.34): box((0, 4.72, z), (12.8, .2+.12*(z > H-.2), .12), cream, .03)
# ---- the round vault door
VX, VZ = -2.35, 1.95
cyl((VX, 4.70, VZ), 1.42, .22, gold, rot=(1.57, 0, 0), bevel=.03, n=64); cyl((VX, 4.60, VZ), 1.26, .24, steel, rot=(1.57, 0, 0), bevel=.05, n=64); cyl((VX, 4.47, VZ), .92, .08, metal('#9aa6c0', .3), rot=(1.57, 0, 0), bevel=.03, n=64); cyl((VX, 4.42, VZ), .30, .12, gold, rot=(1.57, 0, 0), bevel=.03)
for k in range(16): a = k*math.pi/8; cyl((VX+1.09*math.cos(a), 4.46, VZ+1.09*math.sin(a)), .06, .08, gold, rot=(1.57, 0, 0), bevel=.015)
for k in range(5): a = k*math.tau/5+.3; between((VX, 4.34, VZ), (VX+.58*math.cos(a), 4.34, VZ+.58*math.sin(a)), .035, gold); sph((VX+.60*math.cos(a), 4.34, VZ+.60*math.sin(a)), .065, gold)
for z in (-.8, .8): box((VX+1.38, 4.52, VZ+z), (.3, .26, .34), steel, .04)
# safe-deposit boxes on the right
for i in range(8):
    for j in range(5): x, z = 1.15+i*.5, 1.5+j*.36; box((x, 4.72, z), (.46, .10, .32), metal('#d9b266' if (i+j) % 2 else '#cfd6e4', .28), .015); cyl((x+.13, 4.66, z), .03, .03, dk, rot=(1.57, 0, 0)); box((x-.08, 4.665, z), (.16, .012, .07), cream, .004)
box((2.9, 4.7, 3.25), (4.3, .18, .10), wd, .02); box((2.9, 4.7, 1.3), (4.3, .18, .10), wd, .02)
# columns
def column(x, y):
    cyl((x, y, 0), .36, .22, grn, z0=True, bevel=.03); cyl((x, y, .22), .25, H-.62, mar, r2=.23, z0=True, bevel=.01, n=48); lathe((x, y, H-.42), [(.24, 0), (.27, .03), (.25, .07), (.33, .2), (.40, .28), (.40, .42), (0, .42)], gold)
for x in (-5.2, 5.2):
    for y in (-5.2, -2.4): column(x, y)
for x in (-4.3, .45, 5.6): column(x, 4.25)
# ---- the marble counter
with into('FG'):
    box((0, .40, .52), (10.4, .62, 1.04), grn, .02); box((0, .36, 1.08), (10.7, .86, .07), mar, .025, seg=3); box((0, .05, .06), (10.5, .1, .12), gold, .01)
    for i in range(13): box((-4.8+i*.8, .075, .58), (.62, .03, .74), mat('#26a08c', .35, '#1b8272', ns=1, coat=.5), .02); box((-4.8+i*.8, .065, .58), (.44, .03, .54), grn, .015)
with into('GR'):   # brass frames with glass left and right; open in the middle
    for a, b in ((-5.1, -1.25), (1.25, 5.1)):
        n = 3
        for i in range(n+1): x = a+(b-a)*i/n; cyl((x, .30, 1.115), .028, .80, gold, z0=True); sph((x, .30, 1.94), .05, gold)
        for z in (1.90, 1.36): tube([(a, .30, z), (b, .30, z)], .018, gold, smooth=False)
        box(((a+b)/2, .30, 1.63), (b-a, .012, .5), glass('#e8faff', .02, .14), 0)
    for x in (-1.05, 3.1): cyl((x, .36, 1.115), .10, .02, gold, z0=True); cyl((x, .36, 1.13), .016, .30, gold, z0=True); g = mat('#1f9a78', .2, coat=.9); lathe((x, .36, 1.42), [(.17, 0), (.165, .05), (.10, .11), (0, .12)], g); sph((x, .36, 1.44), .05, emit('#ffe2a0', 8))
    cyl((.98, .22, 1.115), .035, .012, dk, z0=True); tube([(.98, .22, 1.12), (.96, .2, 1.24), (.93, .16, 1.34)], .008, gold)
    for k in range(3): box((-.72, .26, 1.13+k*.028), (.20, .13, .02), mat(('#ffffff', '#ffd9a0', '#9fe0ff')[k], .6), .004, rot=(0, 0, .12*k))
# ---- teller desk behind and the monitor (customer sees its back)
with into('MON'):
    box((.62, .52, 1.135), (.26, .18, .02), dk, .01); box((.62, .55, 1.22), (.05, .04, .18), dk, .01); box((.62, .52, 1.43), (.58, .045, .37), cream, .03, rot=(.06, 0, -.12)); sph((.62, .49, 1.43), .045, gold, (1, .3, 1))
# brass chandeliers
for x, y in ((-2.2, -2.6), (2.2, -2.6)):
    between((x, y, H), (x, y, 3.35), .015, gold); tube([(x+.55*math.cos(a), y+.55*math.sin(a), 3.3) for a in np.linspace(0, math.tau, 25)[:-1]], .02, gold, cyclic=True)
    for k in range(8): a = k*math.tau/8; sph((x+.55*math.cos(a), y+.55*math.sin(a), 3.40), .085, emit('#fff0c8', 7)); between((x, y, 3.35), (x+.55*math.cos(a), y+.55*math.sin(a), 3.3), .010, gold)
# ---- entrance wall with doors and big windows y=-7.6
Y = -7.7
def fr(x0, x1, z0, z1): box(((x0+x1)/2, Y, (z0+z1)/2), (x1-x0, .24, z1-z0), wall, 0)
fr(-6.4, -5.2, 0, H); fr(-2.4, -1.2, 0, H); fr(1.2, 2.4, 0, H); fr(5.2, 6.4, 0, H); fr(-5.2, -2.4, 0, .8); fr(2.4, 5.2, 0, .8); fr(-5.2, 5.2, 3.3, H)
for a, b, z0 in ((-5.2, -2.4, .8), (2.4, 5.2, .8), (-1.2, 1.2, 0)):
    for k in range(4): x = a+(b-a)*k/3; box((x, Y+.06, (z0+3.3)/2), (.07, .2, 3.3-z0), gold, .01)
    for z in (z0+.03, 2.35, 3.28): box(((a+b)/2, Y+.06, z), (b-a, .2, .07), gold, .01)
for s in (-1, 1): tube([(s*.1, Y+.2, .95), (s*.1, Y+.26, 1.0), (s*.1, Y+.26, 1.5), (s*.1, Y+.2, 1.55)], .02, gold)
for x, s in ((-1.8, 3), (1.8, 5)): cyl((x, -7.0, 0), .26, .55, grn, r2=.32, z0=True, bevel=.03); bush((x, -7.0, .85), .5, s, '#6fae4a', '#2f7a44', leaf=.11, dens=380)
# rope stanchions
for x in (-1.25, 1.25):
    for k in range(4): y = -1.5-k*1.25; cyl((x, y, 0), .15, .03, gold, z0=True); cyl((x, y, 0), .022, .95, gold, z0=True); sph((x, y, .97), .045, gold)
    for k in range(3): y = -1.5-k*1.25; tube([(x, y-1.25*i/10, .88-.24*math.sin(math.pi*i/10)) for i in range(11)], .024, fabric('#e0455a', '#b82c46'))
box((0, -3.4, .008), (1.5, 7., .02), fabric('#e0455a', '#c8384e'), .006); [box((s*.68, -3.4, .020), (.06, 6.9, .006), fabric('#ffd060'), 0) for s in (-1, 1)]
# waiting bench on the left
for x in (-4.7, 4.7): box((x, -3.8, .42), (.7, 1.7, .12), fabric('#2f9a8a', '#23806f'), .05, seg=4); [box((x+s*.28, -3.8+q*.72, .18), (.06, .06, .36), gold, .01) for s in (-1, 1) for q in (-1, 1)]
# street outside
box((0, -14, -.1), (40, 12, .1), mat('#ece0d4', .8), 0)
for i, (c, c2) in enumerate((('#f4c98a', '#e8b878'), ('#f0a89a', '#e0988a'), ('#9fd0c8', '#8cc0ba'), ('#c4b0e8', '#b49fe0'), ('#f6dcc0', '#ecd0b2'))): box((-12+i*6, -20, 4), (5.9, 1, 8.5), mat(c, .7, c2, ns=1, world=True), .03); [box((-13.6+i*6+k*1.6, -19.46, z), (.9, .08, 1.2), mat('#8fc4e8', .2, coat=.5), .02) for k in range(3) for z in (2, 4.2, 6.4)]
for x in (-5.5, -2.2, 3.4): tree((x, -13.5, 0), 4.6, 1.4, int(x+9), '#8fc045', '#4f9a3a')
# ---- the facade, its own corner at x=60
F = 60.; st = mat('#fbeed8', .7, '#eedbbd', ns=1, world=True, bump=.1)
with into('EXT'):
    box((F, 1.2, 3.), (11, 2, 6), st, .02); box((F, -1.2, .0), (30, 9, .1), checker('#efe2d4', '#e2cfc2', .7, rough=.5, coat=.2, grout='#b59a8a'), 0)
    for k in range(4): box((F, -.9-.0+.3*k-.4, .09+.16*k), (8.6-.0*k, 2.6-.6*k+.8, .16), st, .02)
    for x in (-3.5, -2.1, 2.1, 3.5): cyl((F+x, -.55, .7), .34, .2, st, z0=True, bevel=.03); cyl((F+x, -.55, .9), .27, 3.0, mar, r2=.24, z0=True, bevel=.01, n=40); lathe((F+x, -.55, 3.88), [(.25, 0), (.29, .05), (.36, .2), (.42, .28), (.42, .36), (0, .36)], gold)
    box((F, -.3, 4.45), (8.9, 1.7, .5), st, .03); box((F, -.45, 4.74), (9.3, 1.8, .12), gold, .02); prism([(-4.6, 0), (4.6, 0), (0, 1.55)], 1.4, st, (F, .25, 4.8), (1.57, 0, 0), .03)
    cyl((F, -1.20, 5.42), .52, .12, gold, rot=(1.57, 0, 0), bevel=.03, n=48); cyl((F, -1.28, 5.42), .40, .06, metal('#f4cf6e', .25), rot=(1.57, 0, 0), bevel=.02, n=48)   # a coin
    tube([(F+x*.14, -1.35, 5.42+z*.16) for x, z in ((1, .9), (.3, 1.25), (-.7, 1.15), (-1, .6), (-.5, .1), (.5, -.15), (1, -.6), (.6, -1.15), (-.3, -1.25), (-1, -.9))], .032, gold); between((F, -1.35, 5.12), (F, -1.35, 5.72), .024, gold)
    for a, b in ((-1.25, 1.25),):
        box((F, .12, 2.1), (2.5, .1, 2.8), emit('#ffe6ba', 1.1), 0)
        for k in range(3): box((F-1.25+1.25*k, .02, 2.1), (.10, .16, 2.9), gold, .02)
        for z in (.72, 2.7, 3.5): box((F, .02, z), (2.6, .16, .10), gold, .02)
        for s in (-1, 1): tube([(F+s*.16, -.08, 1.45), (F+s*.16, -.16, 1.5), (F+s*.16, -.16, 2.0), (F+s*.16, -.08, 2.05)], .025, gold)
    for x in (-2.8, 2.8): box((F+x, .16, 2.3), (.9, .1, 2.0), mat('#8fc4e8', .15, coat=.6), .02); [box((F+x+q*.45, .10, 2.3), (.08, .14, 2.1), cream, .01) for q in (-1, 0, 1)]; [box((F+x, .10, z), (1.0, .14, .08), cream, .01) for z in (1.28, 2.3, 3.34)]
    for x, s in ((-4.9, 3), (4.9, 5)): cyl((F+x, -1.6, 0), .34, .6, grn, r2=.42, z0=True, bevel=.03); bush((F+x, -1.6, .95), .62, s, '#6fae4a', '#2f7a44', leaf=.12, dens=380)
    for i, (c, c2, aw) in enumerate((('#f0a89a', '#e0988a', '#3fb8b0'), ('#9fd0c8', '#8cc0ba', '#ff6b5a'))): s = (-1, 1)[i]; box((F+s*9.4, 1.4, 3.6), (7.6, 2, 7.2), mat(c, .7, c2, ns=1, world=True), .03); box((F+s*8.6, .36, 1.6), (4, .1, 2.2), emit('#ffe9c4', .9), .02); box((F+s*8.6, -.1, 3.0), (4.6, 1.1, .12), mat(aw, .6), .03, rot=(.3, 0, 0)); [box((F+s*(7+k*1.7), .36, 5.2), (1., .1, 1.3), mat('#8fc4e8', .2, coat=.5), .02) for k in range(3)]
for o in bpy.data.objects:
    if o.type == 'MESH' and (o.location.y < -7 and abs(o.location.x) < 20 or o.location.z > 4.1): o.visible_shadow = False
# ---- lights
with into('INL'):
    area((0, -6.6, 2.6), (0, 0, 1.1), '#fff0d2', 330, 8, 2.6, gloss=False); area((0, -2.4, 4.0), (0, -2.4, 0), '#fff2dc', 230, 9, 7, gloss=False); area((0, 2.6, 3.9), (0, 2.6, 0), '#ffe6c0', 170, 9, 2.6, gloss=False); area((0, 3.0, 3.2), (-1, 4.9, 2.), '#ffe0b0', 80, 7, .6, gloss=False)
    sp = spot((-4.5, -7.2, 3.9), (.5, -2, 0), '#ffe0a0', 500, 60, .5, .3)
sun((.35, -.72, .6), '#ffe2b0', 4.6, 1.5)
sky([(0, '#dff0ff'), (.4, '#8fccf8'), (1, '#4f98e8')], .8, 1.4)
LOOK.update(exp=.68, sat=1.16, haze=(60, '#ffe8c8', .28, .7), bloom=.18, shadow=(.16, .08, .28))
L = dict(dir=[-.4, -.9], tint=[1.05, 1.0, .95], shade=[.74, .64, .84], rim=[1, .9, .7], rim_side=-1, ambient=.72)
mk = dict(tell=(.0, 1.2, 0), you=(-.1, -.62, 0))
def hid(*h):
    def f():
        for k in ('FG', 'GR', 'MON', 'EXT', 'INL'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('ext', (F-.6, -10.2, 1.5), (F, 0, 2.55), 27, None, None, None, dict(L, dir=[.5, -.85], rim_side=1), dict(you=(F-.2, -4.2, 0)), 'the facade', hid('INL'))
cam('wide', (-.9, -6.9, 1.75), (.25, 2, 1.35), 24, None, None, {'fg': ['FG', 'GR', 'MON']}, L, dict(mk, walk=(0, -3.6, 0)), 'the hall', hid('EXT'))
cam('tell', (-.35, -1.55, 1.58), (.06, 1.6, 1.40), 33, None, None, {'fg': ['FG', 'GR', 'MON']}, L, mk, 'teller across the counter', hid('EXT'))
cam('tcu', (-.25, -.5, 1.58), (.03, 1.4, 1.48), 40, .9, 1.75, None, L, mk, 'teller single', hid('EXT', 'MON', 'FG', 'GR'))
cam('you', (.10, 2.3, 1.62), (-.12, -2, 1.25), 31, None, None, {'fg': ['FG']}, dict(L, dir=[.2, -1], rim_side=1), mk, 'what the teller sees', hid('EXT', 'GR', 'MON'))
cam('two', (-2.6, -1.35, 1.5), (.25, .75, 1.22), 31, None, None, {'fg': ['FG']}, L, mk, 'across the counter from the side', hid('EXT', 'GR', 'MON'))
cam('top', (-.05, -.42, 1.86), (.02, .42, 1.11), 32, None, None, None, dict(L, dir=[-.5, -.7]), dict(c=(0, .36, 1.115)), 'the marble top', hid('EXT', 'GR', 'MON'))
go('bank')
