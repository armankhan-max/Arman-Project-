from lib_b import *
reset(); R = random.Random(4); white = mat('#fbf6ea', .5); st = metal('#aab4c6', .3); PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0']
box((0, 3, -.05), (26, 18, .1), wood('#e2ad68', '#cf9350', 'x', planks=(.14, 2.2), rough=.22, coat=.6, gap='#a86f3a', world=True), 0)
for a, b, w, d in ((0, 3.4, .08, 10), (-5.5, 3.4, .08, 10), (5.5, 3.4, .08, 10)): box((a, b, .004), (w, d, .008), white, 0)
for y in (-1.5, 8.3): box((0, y, .004), (11, .08, .008), mat('#d92b4b', .5), 0)
box((0, -6.6, 3.5), (26, .2, 7), mat('#f4e7cc', .85, '#ead9b8', ns=.7, world=True), 0) if 'rev' in sys.argv[2] else None; box((0, -6.48, 1.0), (26, .08, 2.0), mat('#3f7fc4', .6), .01) if 'rev' in sys.argv[2] else None
box((0, 11, 3.5), (26, .2, 7), mat('#f4e7cc', .85, '#ead9b8', ns=.7, world=True), 0); box((0, 10.86, 1.0), (26, .08, 2.0), mat('#3f7fc4', .6), .01); box((0, 10.8, 2.05), (26, .1, .1), white, .01)
for i in range(5): box((-1, 10.4-i*.62, .25+(4-i)*.36), (15, .62, .1), wood('#c98a4a', '#9a5e2c', 'x'), .01); box((-1, 10.4-i*.62-.26, .1+(4-i)*.36), (15, .05, .34), mat('#4f86d8', .6), .005)
for i, x in enumerate((-9, -5.4, -1.8, 1.8, 5.4, 9)): box((x, 10.88, 5.2), (2.4, .1, 1.7), white, .02); box((x, 10.82, 5.2), (2.2, .05, 1.5), emit('#dff2ff', 2.6), 0)
for i, x in enumerate(np.arange(-7.2, 8, 3.6)): prism([(-.45, .6), (.45, .6), (.45, -.35), (0, -.75), (-.45, -.35)], .04, mat(PC[i], .8), loc=(x, 10.78, 3.6), rot=(math.pi/2, 0, 0))
box((9.6, 3, 3.5), (.2, 18, 7), mat('#f4e7cc', .85), 0); box((9.46, 3, 1.0), (.08, 18, 2.0), mat('#3f7fc4', .6), .01); box((9.4, 3, 2.05), (.1, 18, .1), white, .01); box((-9.6, 3, 3.5), (.2, 18, 7), mat('#f4e7cc', .85), 0)
# net
import lib_b as LB
def net():
  for x in (-4.6, 4.6): cyl((x, 3.4, 0), .06, 2.5, mat('#2b2f63', .4), z0=True); cyl((x, 3.4, 0), .22, 1.5, mat('#d92b4b', .7), z0=True)
  nm = mat('#fbfbff', .8)
  for z in np.arange(1.5, 2.4, .13): beamb((-4.6, 3.4, z), (4.6, 3.4, z), .012, .012, nm)
  for x in np.arange(-4.5, 4.6, .13): beamb((x, 3.4, 1.46), (x, 3.4, 2.4), .012, .012, nm)
  for z in (1.46, 2.42): box((0, 3.4, z), (9.2, .03, .07), white, .005)
with into('NET'): net()
# podium
with into('POD'): 
    for x, h, c in ((0, .72, '#ffd23f'), (-1.15, .48, '#cfd6e6'), (1.15, .34, '#e0935a')): box((x, .9, h/2), (1.12, .9, h), mat(c, .4, coat=.4), .02); box((x, .44, h*.55), (.3, .02, h*.4), white, .01)
for x in (-6, 0, 6): area((x, 3, 6.6), (x, 3, 0), '#fff6e6', 420, 3, 2, gloss=False)
area((0, -8, 4), (0, 4, 1), '#fff6ea', 700, 8); sky([(0, '#dff0ff'), (1, '#7fc0f4')], .5, 1.)
area((0, 5.2, 6.2), (0, 11, 2.4), '#fff6ea', 520, 12, 2, gloss=False); area((0, -1, 6.2), (0, -6.6, 2.4), '#fff6ea', 420, 12, 2, gloss=False) if 'rev' in sys.argv[2] else None
LOOK.update(exp=.96, sat=1.12, wb=(1., 1., 1.), haze=(40, '#fff0d8', .15, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.5, -.82], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
def rack(x, y, coll='RACK'):
    with into(coll):
        rd = mat('#e2453f', .45, coat=.4, bump=.3, bs=90); r2 = mat('#f2b33d', .45, coat=.4); r3 = mat('#4f86d8', .45, coat=.4)
        for z in (.30, .72): [tube([(x-.62, y+d, z), (x+.62, y+d, z)], .014, st) for d in (-.10, .10)]; [sph((x-.46+i*.31, y, z+.125), .135, [rd, r2, rd, r3][(i+int(z*3)) % 4]) for i in range(4)]
        for q in (-.62, .62): tube([(x+q, y-.16, .06), (x+q, y-.10, 1.02), (x+q, y+.10, 1.02), (x+q, y+.16, .06)], .018, st); sph((x+q, y-.16, .05), .045, mat('#3a3a5c', .5)); sph((x+q, y+.16, .05), .045, mat('#3a3a5c', .5))
rack(3.0, 7.3); rack(-4.2, 7.3)
with into('LINE'): box((0, 3.4, .006), (11, .10, .008), mat('#f2b33d', .5), 0); [cyl((x, 3.4, .0), .13, .28, mat('#ff7a3a', .5), r2=.02, z0=True) for x in (-5.5, 5.5)]
with into('BK'):
    [box((x, -6.45, 5.0), (2.4, .1, 1.6), white, .02) for x in (-6, -2, 2, 6)]; [box((x, -6.38, 5.0), (2.2, .05, 1.4), emit('#dff2ff', 2.4), 0) for x in (-6, -2, 2, 6)]
    for s_ in (-1, 1): box((3.4+s_*.56, -6.40, 1.12), (1.08, .08, 2.24), mat('#e2574c', .45, coat=.35), .012); box((3.4+s_*.56, -6.34, 1.55), (.5, .03, .7), white, .01); box((3.4+s_*.56, -6.32, 1.55), (.42, .02, .62), emit('#eaf6ff', 2), 0)
    box((3.4, -6.42, 2.32), (2.44, .12, .14), white, .01); box((0, -6.40, 2.05), (26, .1, .1), white, .01)
    box((-1.2, -6.3, 3.5), (1.5, .06, 1.0), white, .02); box((-1.2, -6.26, 3.32), (.55, .02, .42), mat('#d9574b', .5), 0); tube([(-1.2+.23*math.cos(a), -5.98+.23*math.sin(a), 3.1) for a in np.linspace(0, 6.283, 17)[:-1]], .016, mat('#f08a3c', .4), True)
    [box((x, -5.9, .32), (1.5, .8, .62), mat(c, .7), .06) for x, c in ((-5.4, '#4f86d8'), (-3.8, '#f2b33d'))]
def pre(podium=False, netv=False, rk=True):
    def f():
        for n, v in (('POD', podium), ('NET', netv), ('RACK', rk), ('LINE', rk), ('BK', 'rev' in sys.argv[2])):
            for o in bpy.data.collections[n].objects: o.hide_render = not v
    return f
MK = dict(tum=(-.55, 7.2, 0), noah=(.55, 7.2, 0), cap=(1.9, 4.6, 0))
cam('bl', (.15, 2.35, 1.38), (-.10, 10, 1.22), 33, None, None, None, L, MK, 'against the bleachers', pre=pre())
cam('blw', (-1.0, -.9, 1.62), (-.2, 10, 1.30), 30, None, None, None, L, MK, 'draft, wide', pre=pre())
cam('rev', (-1.1, 9.3, 1.62), (1.5, 1.0, 1.02), 32, None, None, None, L, dict(cap=(1.6, 4.4, 0)), 'from the bleachers to the captain', pre=pre())
cam('court', (0, -4.2, 3.35), (0, 6.2, .55), 27, None, None, None, L, dict(a=(0, 3.4, 0)), 'the whole floor from above', pre=pre(rk=False))
go('gym')
