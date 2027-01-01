from lib_b import *
# home cinema: screen on the wall y=-3.2 (drawn live), two rows of seats facing it, projector glow at the back wall y=4
reset(); R = random.Random(4)
wl = fabric('#7a2f5e', '#62244e'); wl2 = mat('#4a2a6a', .8, '#3b2058', ns=.8, world=True); gold = metal('#e6b650', .25); dk = mat('#221a3e', .5, coat=.3); rd = fabric('#f04030', '#c82a24'); rd2 = fabric('#d8352c', '#a8221e'); crm = mat('#ffe9c8', .5); carp = fabric('#3a2a6a', '#4a3580', pattern='stripes', psize=.3); H = 3.1
box((0, .4, -.05), (8.4, 8, .1), carp, 0); box((0, .4, H+.05), (8.4, 8, .1), mat('#1a1438', .9), 0); box((0, 4.1, H/2), (8.4, .2, H), wl2, 0); [box((s*4.1, .4, H/2), (.2, 8, H), wl2, 0) for s in (-1, 1)]; box((0, -3.4, H/2), (8.4, .2, H), dk, 0)
# padded panels with gold trims on the back and the side walls, wall lamps
for i in range(6): cushion((-3.3+i*1.32, 3.94, 1.45), (1.16, .14, 2.1), wl, puff=.10, seed=i)
for s in (-1, 1):
    for i in range(5): cushion((s*3.95, -2.5+i*1.4, 1.45), (.14, 1.24, 2.1), wl, puff=.10, seed=i+9)
    for y in (-1.8, 1.0, 3.3): cyl((s*3.84, y, 1.9), .06, .28, gold, z0=True); sph((s*3.80, y, 1.95), .05, emit('#ffc070', 6)); _ = spot((s*3.70, y, 1.95), (s*3.95, y, 3.0), '#ffb060', 16, 90, .8, .05); _ = spot((s*3.70, y, 2.1), (s*3.95, y, .6), '#ffb060', 12, 90, .8, .05)
box((0, 3.9, .32), (8, .16, .08), gold, .01); box((0, 3.9, 2.62), (8, .16, .08), gold, .01); [box((s*3.9, .4, z), (.16, 8, .08), gold, .01) for s in (-1, 1) for z in (.32, 2.62)]
for i in range(120): x, y = R.uniform(-4, 4), R.uniform(-3, 4); sph((x, y, H-.005), R.uniform(.008, .02), emit('#dfe8ff', 7), n=1)
# projector niche
box((0, 3.95, 2.35), (.7, .3, .36), dk, .03); cyl((0, 3.77, 2.35), .09, .08, gold, rot=(1.57, 0, 0)); sph((0, 3.74, 2.35), .07, emit('#eaf4ff', 22), (1, .4, 1))
# plinth of the 2nd row
box((0, 2.75, .10), (7.6, 2.3, .2), carp, .02); box((0, 1.60, .12), (7.6, .05, .25), gold, .01); [sph((-3.5+i*.7, 1.56, .07), .022, emit('#ffd08a', 9)) for i in range(11)]
def seat(x, y, z, m, n):
    with into(n): box((x, y, z+.22), (.78, .74, .34), m, .07, seg=4); cushion((x, y-.05, z+.44), (.74, .74, .20), m, puff=.2, seed=int(x*3+9))
    with into(n+'B'): cushion((x, y+.36, z+.80), (.80, .24, .92), m, rot=(-.14, 0, 0), puff=.22, seed=int(x*5+20)); cushion((x, y+.40, z+1.20), (.56, .22, .26), m, rot=(-.14, 0, 0), puff=.35, seed=int(x*7+30))
def arm(x, y, z, n):
    with into(n): box((x, y-.02, z+.34), (.17, .84, .56), rd2, .07, seg=4); cyl((x, y-.30, z+.625), .055, .02, gold, z0=True)
for i in range(5): seat(-1.96+i*.98, .25, 0, rd, 'R1')
for i in range(6): arm(-2.45+i*.98, .25, 0, 'R1A')
for i in range(6): seat(-2.45+i*.98, 2.35, .2, rd, 'R2')
for i in range(7): arm(-2.94+i*.98, 2.35, .2, 'R2')
# screen wall: curtains and a frame; the picture is drawn live
for s in (-1, 1): V = [(s*(2.75+.95*i/40), -3.16+.07*math.sin(i*1.1), z) for z in (2.95, .1) for i in range(41)]; mesh(V, [(i, i+1, 42+i, 41+i) for i in range(40)], rd, smooth=True)
box((0, -3.2, 2.98), (7.6, .25, .24), rd2, .05); box((0, -3.24, 1.62), (5.3, .05, 2.5), gold, .02); box((0, -3.20, 1.62), (5.1, .05, 2.3), emit('#aebfff', 1.3), 0); box((0, -2.9, .16), (7.4, .6, .32), dk, .03)
area((0, -3.0, 1.65), (0, 1, 1), '#b8ccff', 150, 4.8, 2.1, gloss=False); area((0, 1, 3.0), (0, 1, 0), '#9a80ff', 32, 6, 5, gloss=False)
LOOK.update(exp=1.25, sat=1.15, haze=(40, '#8a6fd8', .18, .5), bloom=.28, shadow=(.12, .07, .30))
L = dict(dir=[.0, -.75], tint=[.90, .92, 1.10], shade=[.50, .42, .74], rim=[1, .72, .5], rim_side=1, ambient=.5)
mk = dict(you=(0, .20, .54), nad=(.98, .20, .54), s2=(-.49, 2.30, .74), s0=(2.55, -3.17, 2.77), s1=(-2.55, -3.17, 2.77))
cam('back', (.75, 2.35, 1.98), (.1, -3.2, 1.48), 27, None, None, {'fg': ['R1', 'R1B', 'R1A']}, dict(L, dir=[0, -.9], rim=[.75, .85, 1.1], rim_side=0), mk, 'from the second row to the screen', lambda: [setattr(o, 'hide_render', o.name in R2N) for o in bpy.data.objects if o.type != 'CAMERA'])
cam('front', (.35, -2.35, 1.38), (.18, 1.6, 1.12), 27, None, None, {'fg': ['R1A']}, L, mk, 'the rows from the screen', lambda: [setattr(o, 'hide_render', False) for o in bpy.data.objects if o.type != 'CAMERA'])
cam('cu', (.15, -1.15, 1.32), (.05, 1.6, 1.22), 34, .9, 1.4, None, L, mk, 'single', lambda: [setattr(o, 'hide_render', False) for o in bpy.data.objects if o.type != 'CAMERA'])
R2N = {o.name for k in ('R2', 'R2B') for o in bpy.data.collections[k].objects}
go('cine')
