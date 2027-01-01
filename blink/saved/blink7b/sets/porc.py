from lib_b import *
# the parents' little house, sunday 8 am. house wall y=0, porch floor z=.60 (y -2.1..0), three steps down to the lawn (y -2.1..-3.0), street at y -11; the sun comes up over the houses opposite
reset(); R = random.Random(31)
sid = mat('#fff0d6', .6, '#f6e0bc', ns=.6, world=True); wht = mat('#fffaf0', .42, coat=.4); teal = mat('#2fa39a', .35, '#26897f', ns=3, coat=.7); gold = metal('#e6b650', .22); fl = wood('#c99460', '#a06c3c', 'y', planks=(2.2, .16), rough=.55, coat=.2); roof = mat('#8a5560', .8, '#6f4250', ns=2); cr = mat('#ffe9c8', .6)
# siding
with into('WL'):
    box((0, .16, 2.6), (13, .3, 5.4), sid, 0); [box((0, -.005, .55+i*.20), (13, .035, .17), sid, .008, rot=(.10, 0, 0)) for i in range(24)]
    for s in (-1, 1): box((s*6.5, -.02, 2.6), (.22, .12, 5.4), wht, .02)
# door (open / shut) and frame
with into('DF'):
    box((0, -.05, 1.72), (1.28, .16, 2.36), wht, .02); box((0, -.04, 2.98), (1.5, .24, .14), wht, .02)
    box((1.05, -.07, 1.95), (.16, .06, .28), gold, .02); sph((1.05, -.12, 2.0), .045, emit('#fff2c0', 1.5))
with into('DS'):
    box((0, -.12, 1.66), (1.02, .07, 2.12), teal, .012); [box((x, -.16, z), (.38, .03, h), mat('#35b5ab', .35, coat=.7), .015) for x in (-.24, .24) for z, h in ((1.02, .62), (1.78, .68))]; prism([(.40*math.cos(a), .24*math.sin(a)) for a in np.linspace(0, math.pi, 15)], .03, mat('#bfe8f8', .08, coat=1), (0, -.145, 2.32), (1.57, 0, 0), .004); sph((.40, -.20, 1.58), .05, gold); lathe((0, -.175, 1.98), [(0, 0), (.05, 0), (.05, .01), (0, .01)], gold, rot=(1.57, 0, 0)); tube([(.05*math.sin(a), -.19, 1.94+.055*math.cos(a)) for a in np.linspace(0, math.tau, 17)[:-1]], .012, gold, cyclic=True)
with into('DO'):
    box((0, -.135, 1.66), (1.02, .012, 2.12), mat('#e8c48a', .9), 0); box((0, -.143, 1.66), (1.02, .01, 2.12), emit('#ffcf90', .5), 0); box((-.25, -.152, 1.95), (.34, .012, .44), emit('#c9744a', .5), 0); box((-.25, -.158, 1.95), (.26, .012, .36), emit('#ffe9c8', .6), 0); box((0, -.152, .72), (1.02, .012, .24), emit('#a8683a', .45), 0); box((.27, -.152, 1.18), (.06, .012, 1.0), emit('#8a4f2a', .4), 0); sph((.27, -.152, 1.78), .13, emit('#fff0c0', 1.6), (1, .05, .8))
    with grab() as g: box((-.49, 0, 0), (.98, .06, 2.10), teal, .012); [box((x-.49, -.04, z), (.36, .03, h), mat('#35b5ab', .35, coat=.7), .015) for x in (-.23, .23) for z, h in ((-.62, .62), (.12, .68))]; sph((-.88, -.08, -.08), .05, gold)
    g.move((-.50, -.14, 1.66), math.radians(70))
# windows
def win(x, z, w=1.3, h=1.4):
    box((x, -.06, z), (w+.26, .14, h+.26), wht, .02); box((x, -.10, z-h/2-.14), (w+.4, .26, .09), wht, .02); box((x, -.10, z), (w, .10, h), mat('#9fd0ec', .07, '#7fb4dc', ns=.8, coat=1), 0); box((x, -.16, z), (.05, .04, h), wht, .005); box((x, -.16, z), (w, .04, .05), wht, .005)
    for s in (-1, 1): V = [(x+s*(w/2-.40*i/14), -.155+.012*math.sin(i*1.5), zz) for zz in (z+h/2, z-h/2) for i in range(15)]; mesh(V, [(i, i+1, 16+i, 15+i) for i in range(14)], fabric('#ffd9b8'), smooth=True); box((x+s*(w/2+.34), -.06, z), (.36, .06, h+.1), teal, .02); [box((x+s*(w/2+.34), -.10, z-h/2+.1+i*.13), (.28, .03, .07), teal, .005) for i in range(int(h/.13))]
with into('WL'): win(-2.7, 2.0); win(2.9, 2.0); win(-4.2, 4.3, 1.1, 1.2); win(0, 4.6, 1.1, 1.0); win(4.2, 4.3, 1.1, 1.2)
# porch
box((0, -1.05, .30), (9.0, 2.1, .56), mat('#e8d4b4', .8), .01); box((0, -1.05, .585), (9.2, 2.25, .05), fl, .01); [box((-4.2+i*.35, -2.12, .28), (.05, .03, .5), wht, .004) for i in range(25) if abs(-4.2+i*.35) > 1.15]
with into('PT'):
    for x in (-4.3, -1.5, 1.5, 4.3): box((x, -1.98, 1.95), (.16, .16, 2.7), wht, .02); box((x, -1.98, .72), (.24, .24, .24), wht, .02); box((x, -1.98, 3.2), (.24, .24, .18), wht, .02)
    for a, b in ((-4.3, -1.5), (1.5, 4.3)): [box(((a+b)/2, -1.98, z), (b-a, .07, .07), wht, .01) for z in (.78, 1.42)]; [cyl((a+.2+i*.2, -1.98, .78), .022, .64, wht, z0=True, n=10) for i in range(int((b-a-.3)/.2)+1)]
with into('RF'): box((0, -1.1, 3.42), (9.5, 2.5, .18), wht, .02); mesh([(-4.9, -2.5, 3.50), (4.9, -2.5, 3.50), (4.9, 0, 4.0), (-4.9, 0, 4.0)], [(0, 1, 2, 3)], roof); box((0, -2.42, 3.44), (9.8, .1, .2), wht, .02)
# steps
for i in range(3): box((0, -2.28-.32*i, .225-.0*i-.075*i+.0), (2.5, .36, .45-.15*i), cr, .01); box((0, -2.30-.32*i, .46-.15*i), (2.6, .38, .05), wht, .012)
# things on the porch: swing, pots, mat, boots
with into('PR'):
    box((0, -.75, .62), (1.1, .6, .03), mat('#c98a4a', .95, '#a86a34', ns=20), .01)
    with grab() as g: box((0, 0, 0), (1.5, .5, .06), wood('#c98a4a', '#9a5e2c'), .02); [box((0, .24, .16+i*.14), (1.5, .04, .10), wood('#c98a4a', '#9a5e2c'), .015) for i in range(3)]; [box((s*.74, 0, .2), (.05, .5, .05), wood('#c98a4a', '#9a5e2c'), .01) for s in (-1, 1)]; cushion((-.35, .08, .16), (.44, .18, .40), fabric('#ff8f6a'), seed=3); cushion((.38, .08, .16), (.44, .18, .40), fabric('#ffd25a', '#ffc03a'), seed=4)
    g.move((-2.95, -.75, 1.05), 0); [cyl((-2.95+s*.70, -.75, 1.1), .012, 2.3, mat('#8a8fa8', .4), z0=True) for s in (-1, 1)]
    for x, y, k, c, c2 in ((1.95, -1.55, 1, '#ff7a5a', '#ff8fd0'), (-1.95, -1.55, 2, '#4f8fe0', '#ffd25a'), (3.7, -.5, 3, '#ffffff', '#ff6b5a')): lathe((x, y, .61), [(0, 0), (.13, 0), (.19, .30), (.165, .30), (0, .26)], mat(c, .4, coat=.5)); bush((x, y, 1.12), .27, k, '#7fc045', '#3f8a3a', leaf=.07, dens=500); [sph((x+.24*math.cos(j*1.1), y-.16+.1*math.sin(j*1.9), 1.14+.06*((j*3) % 5)), .05, mat(c2, .5)) for j in range(9)]
# garden
def grab_gp():
    with grab() as g: grasspatch(1.0, 900, .07, .008, mat('#86c450', .9, '#5f9f3c', ns=4), 2)
    scatter(g, -9, 9, -7.5, -2.9, .9, 1, skip=lambda x, y: abs(x) < 1.35)
with into('GD'):
    box((0, -7, -.1), (60, 9.6, .2), mat('#7cb84a', .9, '#5f9f3c', ns=1.2, bump=.6, bs=40, world=True), 0); gp = grab_gp()
    box((0, -6.9, .005), (1.9, 8, .03), mat('#f0dcc0', .8, '#dcc4a4', ns=2), .01)
    for s in (-1, 1): [bush((s*(2.0+i*.95), -2.75, .30), .42, 10+i+int(s), '#7fc045', '#3f8a3a', leaf=.08, dens=420) for i in range(3)]; [sph((s*(1.7+i*.24), -3.08+.10*math.sin(i*2.2), .30+.12*((i*2) % 3)), .055, mat(('#ff8fb0', '#ffd25a', '#ffffff', '#ff7a5a')[i % 4], .5)) for i in range(13)]
    for s in (-1, 1): [(box((s*(1.3+i*.34), -10.4, .45), (.20, .05, .9), wht, .01), prism([(-.10, 0), (.10, 0), (0, .14)], .05, wht, (s*(1.3+i*.34), -10.38, .9), (1.57, 0, 0), 0)) for i in range(26)]; [box((s*5.6, -10.36, z), (8.8, .04, .07), wht, .01) for z in (.3, .68)]
    box((0, -11.5, -.05), (70, 2, .1), mat('#e8dcc8', .9), .01); box((0, -16, -.12), (70, 7, .1), mat('#8a86a8', .8), 0); [box((-30+i*4, -16, -.065), (2, .14, .01), wht, 0) for i in range(16)]
    tree((-7.4, -5.0, 0), 5.8, 2.1, 4, '#8fc045', '#4f9a3a', dens=55); tree((8.0, -6.0, 0), 5.4, 1.9, 6, '#a8cc4a', '#5fa53a', dens=55)
    box((1.25, -10.9, .55), (.08, .08, 1.1), wht, .01, ); box((1.25, -10.9, 1.2), (.24, .44, .24), mat('#ff6b5a', .4, coat=.6), .05)
# neighbours across the street
with into('OPP'):
    for i, (x, w, h, c) in enumerate(((-22, 7, 4.4, '#f6c8a8'), (-13, 7, 5.2, '#a8d0e4'), (-4.2, 6.6, 4.2, '#f8e0a8'), (4.6, 6.8, 5.0, '#c8b8ec'), (13.4, 7, 4.3, '#f8c8c0'), (22, 7, 5, '#b8e0c8'))):
        box((x, -24, h/2), (w, 5, h), mat(c, .8), .04); prism([(-w/2-.4, 0), (w/2+.4, 0), (0, 2.3)], 5.4, mat(('#a86a6a', '#7a6a9a')[i % 2], .8), (x, -21.3, h), (1.57, 0, 0), .02); [(box((x+a*1.9, -21.46, h*.5), (1.3, .1, 1.3), wht, .02), box((x+a*1.9, -21.40, h*.5), (1.1, .06, 1.1), mat('#ffd9a0', .3), 0)) for a in (-1, 1)]; box((x, -21.46, .95), (1.0, .1, 1.9), teal if i % 2 else mat('#d8604a', .5), .02)
        tree((x+4.5, -20.4, 0), 4.6, 1.5, 20+i, '#8fc045', '#4f9a3a', dens=40)
sun((.50, -.72, .34), '#ffc98a', 5.2, 1.4); area((-2, -8, 5), (0, 0, 1), '#dfe8ff', 300, 9, 6, gloss=False)
sky([(0, '#ffdca0'), (.10, '#ffcf9a'), (.30, '#ffe0c8'), (.55, '#a8d4f4'), (1, '#6fb0ee')], 1.05, 1.0, (.50, -.85, .10), '#ffe6a8', 1.0, 18, clouds=('#fff2dc', '#ffc8b0', .44, 1.1))
LOOK.update(exp=.80, sat=1.15, haze=(70, '#ffe0b8', .26, .85), shadow=(.15, .10, .26), bloom=.2)
L = dict(dir=[.5, -.8], tint=[1.07, 1.0, .91], shade=[.80, .68, .84], rim=[1, .88, .62], rim_side=1, ambient=.72); LR = dict(L, dir=[-.3, -.9], tint=[1.0, .95, .92], rim=[1, .86, .5], rim_side=-1, ambient=.66)
mk = dict(door=(0, -.45, .61), you=(0, -1.35, .61), walk=(0, -4.6, 0), seatY=(.45, -2.20, .62), seatD=(-.45, -2.20, .62), feet=(0, -2.85, .17))
def hid(*h):
    def f():
        for k in ('DS', 'DO', 'PT', 'RF', 'PR', 'GD', 'OPP', 'DF', 'WL'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('wide', (-1.6, -9.6, 1.5), (-.1, 0, 1.95), 27, None, None, None, L, mk, 'the house in the morning', hid('DO'))
cam('doors', (.9, -4.1, 1.75), (.05, 0, 1.55), 32, None, None, None, L, mk, 'the front door, shut', hid('DO', 'PT'))
cam('dooro', (.9, -4.1, 1.75), (.05, 0, 1.55), 32, None, None, None, L, mk, 'the front door, open', hid('DS', 'PT'))
cam('rev', (0, .25, 1.85), (0, -5, 1.45), 32, None, None, None, LR, mk, 'from the doorway: you on the porch, morning street', hid('DS', 'DO', 'DF', 'RF', 'PT', 'PR', 'WL'))
cam('revc', (.05, -.15, 1.85), (0, -5, 1.72), 36, .9, 1.3, None, LR, mk, 'single on the porch', hid('DS', 'DO', 'DF', 'RF', 'PT', 'PR', 'WL'))
cam('step', (0, -6.6, 1.15), (0, -1.6, 1.15), 32, None, None, None, L, mk, 'two on the porch steps', hid('DO'))
cam('stepc', (0, -5.1, 1.35), (0, -2, 1.28), 34, .9, 2.9, None, L, mk, 'closer', hid('DO'))
cam('sunv', (0, .1, 2.15), (.5, -14, 1.9), 26, None, None, None, LR, mk, 'over their shoulders at the sunrise', hid('DS', 'DO', 'DF', 'PR', 'WL'))
go('porc')
