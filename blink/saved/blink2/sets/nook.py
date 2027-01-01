from lib_b import *
# the tiny corner table by the cafeteria window
reset(); R = random.Random(9)
st = metal('#c3cbda', .30, na=.06); dkm = mat('#3a3a5c', .5); white = mat('#fbf6ea', .45); wall_ = mat('#fbe3bd', .8, '#f5d6a6', ns=.6, bump=.12, bs=14, world=True); aqua = mat('#3fa6a3', .5, coat=.25); por = mat('#fdfdff', .15, coat=.8); oakw = wood('#d59a56', '#a86a34', 'x', coat=.5)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, 0, -.05), (20, 14, .1), checker('#f7efe0', '#f2b98e', .5, rough=.14, coat=.7, grout='#b9a28c', dirt=.08), 0)
Y = 2.7; X = 3.4
box((-3, Y+.1, 1.9), (13, .2, 3.8), wall_, 0); box((-3, Y-.02, .5), (13, .06, 1.0), aqua, 0); box((-3, Y-.045, 1.03), (13, .09, .07), white, .01)
box((X+.1, -2, 1.9), (.2, 10, 3.8), wall_, 0); box((X-.02, -2, .5), (.06, 10, 1.0), aqua, 0); box((X-.045, -2, 1.03), (.09, 10, .07), white, .01)
def win(wx, w=2.9):
    box((wx, Y-.02, 2.14), (w+.18, .1, 1.95), white, .02); box((wx, Y-.08, 2.14), (w, .03, 1.77), emit('#cdeaff', 2.4), 0)
    for i in range(6): a = -w/2+.25+i*(w-.5)/5; sph((wx+a, Y-.09, 1.36+.06*(i % 3)), .26+.09*((i*2) % 3), emit(['#f0a040', '#e2763a', '#f4b848'][i % 3], .85), scale=(1, .02, 1))
    [box((wx+k*w/6, Y-.11, 2.14), (.05, .04, 1.8), white, .006) for k in (-1, 1)]; box((wx, Y-.14, 1.24), (w+.3, .26, .06), white, .012)
win(.35, 3.1); win(-3.9, 2.2)
# plant in the corner, shelf with trophies-free pots
lathe((2.85, 2.1, 0), [(0, 0), (.24, 0), (.3, .42), (.27, .42), (0, .36)], mat('#4f86d8', .4, coat=.4)); [sph((2.85+R.uniform(-.28, .28), 2.1+R.uniform(-.2, .2), .75+R.uniform(0, .8)), .19, mat('#4f9d5a', .7), scale=(1, 1, 1.4)) for _ in range(17)]
for i, (x, c) in enumerate(((-.8, '#e2574c'), (1.5, '#3fa9a0'))): lathe((x, Y-.16, 1.27), [(0, 0), (.08, 0), (.10, .14), (.09, .14), (0, .12)], mat(c, .4, coat=.4)); [sph((x+R.uniform(-.08, .08), Y-.16, 1.46+R.uniform(0, .10)), .07, mat('#6fb04a', .7)) for _ in range(5)]
for i, x in enumerate(np.arange(-8.6, 3.2, .62)): prism([(-.2, .14), (.2, .14), (0, -.24)], .02, mat(PC[i % 5], .8), loc=(x, Y-.25, 3.55-.16*math.cos((x % 3.1-1.55)/1.55*1.5)), rot=(math.pi/2, 0, 0))
lathe((.35, 1.0, 2.75), [(0, .26), (.05, .25), (.09, .2), (.27, .02), (.28, 0), (.25, .01), (.05, .18), (0, .2)], mat('#f2b33d', .35, coat=.5)); sph((.35, 1.0, 2.80), .075, emit('#fff2d0', 9)); tube([(.35, 1.0, 3.0), (.35, 1.0, 4)], .008, dkm)
box((0, 0, 3.86), (20, 14, .1), mat('#fff4e2', .9), 0)
# two chairs (behind the figures) and the tiny round table on its own layer
def chair(x, y, c, s):
    m = mat(c, .4, coat=.5); box((x, y, .44), (.42, .42, .05), m, .02); box((x+s*.20, y, .74), (.045, .38, .34), m, .02); [tube([(x+a*.17, y+b*.17, .43), (x+a*.20, y+b*.20, 0)], .018, st) for a in (-1, 1) for b in (-1, 1)]; [tube([(x+s*.20, y+b*.16, .44), (x+s*.20, y+b*.16, .62)], .016, st) for b in (-1, 1)]
chair(-.62, 1.0, '#f2b33d', -1); chair(1.32, 1.0, '#e2574c', 1)
with into('MT'):
    cyl((.35, .78, .74), .50, .045, oakw, bevel=.02, n=48); cyl((.35, .78, .715), .515, .02, mat('#3fa9a0', .4, coat=.4), n=48); cyl((.35, .78, .03), .035, .69, st, z0=True); cyl((.35, .78, 0), .26, .03, dkm, z0=True)
for x in (-4, .5): area((x, 0, 3.7), (x, 0, 0), '#fff2dc', 150, 2.6, 2.4, gloss=False)
area((0, -6.5, 3), (0, 2, .9), '#fff4e6', 230, 6.5, 3, gloss=False); area((.35, 2.3, 2.5), (.35, .2, .5), '#eaf6ff', 70, 3, 1.4, gloss=False)
sky([(0, '#dff0ff'), (1, '#7fc0f4')], .55, 1.)
LOOK.update(exp=.88, sat=1.14, wb=(1.0, 1., .99), haze=(40, '#fff0d8', .16, .8), shadow=(.14, .10, .24), bloom=.14)
L = dict(dir=[-.5, -.82], tint=[1., 1., 1.], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7); M = dict(a=(-.62, 1., 0), b=(1.32, 1., 0), t=(.35, .78, .76))
F = {'fg': ['MT']}
cam('wide', (-.3, -4.6, 1.5), (-.3, 2, 1.12), 30, None, None, F, L, M, 'corner')
cam('mid', (.35, -2.5, 1.36), (.35, 2, 1.0), 32, None, None, F, L, M, 'the two chairs')
cam('top', (.35, -.45, 1.55), (.35, .74, .76), 34, None, None, None, L, M, 'table top')
cam('cu', (.35, -1.6, 1.5), (.35, 5, 1.62), 50, .9, 1.6, None, L, M, 'soft')
go('nook')
