from lib_b import *
reset(); R = random.Random(4); white = mat('#fbf6ea', .5); st = metal('#aab4c6', .3); PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0']
box((0, 3, -.05), (26, 18, .1), wood('#e2ad68', '#cf9350', 'x', planks=(.14, 2.2), rough=.22, coat=.6, gap='#a86f3a', world=True), 0)
for a, b, w, d in ((0, 3.4, .08, 10), (-5.5, 3.4, .08, 10), (5.5, 3.4, .08, 10)): box((a, b, .004), (w, d, .008), white, 0)
for y in (-1.5, 8.3): box((0, y, .004), (11, .08, .008), mat('#d92b4b', .5), 0)
box((0, 11, 3.5), (26, .2, 7), mat('#f4e7cc', .85, '#ead9b8', ns=.7, world=True), 0); box((0, 10.86, 1.0), (26, .08, 2.0), mat('#3f7fc4', .6), .01); box((0, 10.8, 2.05), (26, .1, .1), white, .01)
for i in range(5): box((-1, 10.4-i*.62, .25+(4-i)*.36), (15, .62, .1), wood('#c98a4a', '#9a5e2c', 'x'), .01); box((-1, 10.4-i*.62-.26, .1+(4-i)*.36), (15, .05, .34), mat('#4f86d8', .6), .005)
for i, x in enumerate((-9, -5.4, -1.8, 1.8, 5.4, 9)): box((x, 10.88, 5.2), (2.4, .1, 1.7), white, .02); box((x, 10.82, 5.2), (2.2, .05, 1.5), emit('#dff2ff', 2.6), 0)
for i, x in enumerate(np.arange(-7.2, 8, 3.6)): prism([(-.45, .6), (.45, .6), (.45, -.35), (0, -.75), (-.45, -.35)], .04, mat(PC[i], .8), loc=(x, 10.78, 3.6), rot=(math.pi/2, 0, 0))
box((9.6, 3, 3.5), (.2, 18, 7), mat('#f4e7cc', .85), 0); box((9.46, 3, 1.0), (.08, 18, 2.0), mat('#3f7fc4', .6), .01); box((9.4, 3, 2.05), (.1, 18, .1), white, .01); box((-9.6, 3, 3.5), (.2, 18, 7), mat('#f4e7cc', .85), 0)
# net
for x in (-4.6, 4.6): cyl((x, 3.4, 0), .06, 2.5, mat('#2b2f63', .4), z0=True); cyl((x, 3.4, 0), .22, 1.5, mat('#d92b4b', .7), z0=True)
nm = mat('#fbfbff', .8)
for z in np.arange(1.5, 2.4, .13): beamb((-4.6, 3.4, z), (4.6, 3.4, z), .012, .012, nm)
for x in np.arange(-4.5, 4.6, .13): beamb((x, 3.4, 1.46), (x, 3.4, 2.4), .012, .012, nm)
for z in (1.46, 2.42): box((0, 3.4, z), (9.2, .03, .07), white, .005)
# podium
with into('POD'): 
    for x, h, c in ((0, .72, '#ffd23f'), (-1.15, .48, '#cfd6e6'), (1.15, .34, '#e0935a')): box((x, .9, h/2), (1.12, .9, h), mat(c, .4, coat=.4), .02); box((x, .44, h*.55), (.3, .02, h*.4), white, .01)
for x in (-6, 0, 6): area((x, 3, 6.6), (x, 3, 0), '#fff6e6', 420, 3, 2, gloss=False)
area((0, -8, 4), (0, 4, 1), '#fff6ea', 700, 8); sky([(0, '#dff0ff'), (1, '#7fc0f4')], .5, 1.)
LOOK.update(exp=.80, sat=1.12, wb=(1., 1., 1.), haze=(40, '#fff0d8', .15, .8), shadow=(.14, .10, .24), bloom=.12)
L = dict(dir=[-.5, -.82], tint=[1, 1, 1], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
def pod(v):
    def f():
        for o in bpy.data.collections['POD'].objects: o.hide_render = v
    return f
cam('net', (-3.0, -4.2, 1.1), (.4, 4, 1.75), 28, None, None, None, L, dict(chloe=(-1.0, 1.9, 0)), 'low, across the net', pre=pod(True))
cam('pod', (0, -4.4, 1.2), (0, 5, 1.35), 38, 2.8, 5.3, None, L, dict(first=(0, .9, .72), second=(-1.15, .9, .48), third=(1.15, .9, .34)), 'podium', pre=pod(False))
go('gym')
