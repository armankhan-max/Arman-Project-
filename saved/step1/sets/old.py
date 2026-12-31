from lib_b import *
# the old town's gym, eight years ago: amber light, green lockers, one door gone
reset(); R = random.Random(12); white = mat('#f6ecd8', .5); st = metal('#b8bccb', .35); dk = mat('#2c2a48', .7); PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0']
box((0, 0, -.05), (18, 12, .1), wood('#d99a52', '#bd7d3c', 'x', planks=(.12, 1.8), rough=.2, coat=.7, gap='#8f5a2a', world=True), 0)
box((0, -.9, .003), (18, .07, .006), white, 0); box((-2.9, 0, .003), (.07, 12, .006), white, 0); box((3.2, 0, .003), (.07, 12, .006), mat('#d9574b', .5), 0)
box((0, 2.75, 3), (18, .2, 6), mat('#f1d9ac', .85, '#e4c48e', ns=.6, world=True), 0); box((0, 2.62, 2.25), (18, .08, .10), wood('#b9783f', '#8d5228', 'x'), .01)
gr = mat('#4f9a7c', .4, '#448a6e', coat=.35, na=.3); gr2 = mat('#5aab8b', .4, coat=.35)
W_ = .46
for i in range(-9, 10):
    x = i*W_; box((x, 2.62, 1.02), (.02, .5, 2.0), gr, .005); box((x+W_/2, 2.62, .05), (W_, .46, .1), dk, 0)
    if i == 0:   # the torn one: open, dark, bent hinges
        box((x+W_/2, 2.63, 1.02), (W_-.02, .02, 1.94), mat('#26324a', .8), 0); box((x+W_/2, 2.5, 1.66), (W_-.03, .36, .02), gr, .004)
        [box((x+.03, 2.355, z), (.05, .05, .11), st, .008, rot=(0, .5, .6)) for z in (.35, 1.05, 1.75)]
        box((x+W_/2, 2.55, 1.76), (.24, .16, .14), mat('#e2574c', .7), .03); tube([(x+.14, 2.45, 1.62), (x+.14, 2.45, 1.2), (x+.30, 2.45, 1.05), (x+.33, 2.45, .7)], .035, mat('#f2b33d', .8)); box((x+W_/2, 2.5, .16), (.3, .24, .12), mat('#4f86d8', .7), .04)
        continue
    if i == 9: continue
    c = gr if i % 2 else gr2; box((x+W_/2, 2.375, 1.05), (W_-.025, .03, 1.92), c, .012)
    for j in range(5): box((x+W_/2, 2.355, 1.72+j*.045), (.2, .012, .014), dk, .003); box((x+W_/2, 2.355, .28+j*.045), (.2, .012, .014), dk, .003)
    box((x+W_-.07, 2.35, 1.05), (.03, .035, .13), st, .008)
box((0, 2.6, 2.06), (19*W_, .56, .1), mat('#3f7f68', .5), .01)
[box((x, 2.35, 2.13+h/2), (w, .3, h), mat(c, .7), .03) for x, w, h, c in ((-2.6, .5, .22, '#d9574b'), (-1.9, .34, .3, '#f2b33d'), (2.3, .6, .2, '#4f86d8'))]
for x in (-6, -3, 0, 3, 6): box((x, 2.64, 4.15), (2.1, .08, 1.5), white, .02); box((x, 2.6, 4.15), (1.9, .04, 1.3), emit('#ffe6b0', 2.6), 0); [box((x+k*.62, 2.57, 4.15), (.04, .04, 1.3), white, 0) for k in (-.5, .5)]
for i, x in enumerate(np.arange(-4.5, 5, 3)): prism([(-.35, .45), (.35, .45), (.35, -.25), (0, -.55), (-.35, -.25)], .03, mat(PC[i % 5], .8), loc=(x, 2.6, 2.9), rot=(math.pi/2, 0, 0))
# right wall with the side exit, wide open, daylight outside
EX = 5.0
for a, b in ((-6, -.95), (.95, 3)): box((EX+.1, (a+b)/2, 3), (.2, b-a, 6), mat('#f1d9ac', .85, '#e4c48e', ns=.6, world=True), 0); box((EX-.02, (a+b)/2, .55), (.05, b-a, 1.1), mat('#3fa08f', .5), .008)
box((EX+.1, 0, 4.2), (.2, 1.9, 3.6), mat('#f1d9ac', .85, '#e4c48e', ns=.6, world=True), 0)
for s in (-1, 1): box((EX, s*1.0, 1.2), (.3, .12, 2.4), white, .015); box((EX-.42, s*(1.0+.05), 1.13), (.86, .06, 2.2), mat('#d9574b', .45, coat=.35), .012, rot=(0, 0, s*.18)); box((EX-.42, s*(.99+.02), 1.05), (.7, .05, .06), st, .015, rot=(0, 0, s*.18))
box((EX, 0, 2.44), (.3, 2.12, .12), white, .015); box((EX-.12, 0, 2.72), (.06, .55, .24), emit('#58e08c', 2.0), .01)
box((EX+1.2, 0, 1.6), (.05, 6, 4), emit('#fff4d2', 5.0), 0); box((EX+.7, 0, -.02), (1.2, 2, .06), mat('#fff0cc', .6), 0)
# left: a basketball hoop, mats, bench
box((-4.6, 2.55, 3.35), (1.3, .06, .85), white, .02); box((-4.6, 2.51, 3.2), (.5, .02, .36), mat('#d9574b', .5), 0); o = tube([(-4.6+.23*math.cos(a), 2.25+.23*math.sin(a), 3.0) for a in np.linspace(0, 6.283, 17)[:-1]], .014, mat('#f08a3c', .4), True)
box((-3.6, 1.7, .42), (1.7, .34, .06), wood('#c98a4a', '#9a5e2c', 'x'), .012); [box((-3.6+s*.7, 1.7, .2), (.06, .3, .4), st, .01) for s in (-1, 1)]; sph((-2.4, 1.75, .13), .13, mat('#f08a3c', .5))
sky([(0, '#ffe8c0'), (1, '#f0c890')], .35, 1.); area((0, .3, 5.4), (0, .3, 0), '#ffe2b0', 330, 5, 3, gloss=False); area((0, -5.5, 3.2), (0, 2, 1), '#ffe8c8', 260, 6, 3, gloss=False); area((EX+.6, 0, 1.6), (0, .2, .4), '#fff0c4', 240, 1.8, 2.2, gloss=False)
LOOK.update(exp=.72, sat=1.14, wb=(1.02, 1., .95), haze=(22, '#ffe4b0', .30, .8), shadow=(.16, .09, .22), bloom=.2)
L = dict(dir=[-.42, -.86], tint=[1., .975, .92], shade=[.80, .74, .90], rim=[1, .93, .7], rim_side=0, ambient=.7)
cam('wide', (.35, -4.9, 1.05), (.30, 2.6, 1.32), 30, None, None, None, L, dict(kid=(.2, 1.1, 0), friend=(-1.3, .8, 0)), 'lockers')
cam('exit', (-2.6, -1.2, 1.15), (5, .25, 1.12), 32, None, None, None, L, dict(kid=(1.6, 0, 0), mom=(2.2, .1, 0)), 'side exit')
cam('low', (-.55, -.75, .42), (.45, 2.4, .62), 27, None, None, None, L, dict(kid=(.45, 1.35, 0)), 'floor level')
go('old')
