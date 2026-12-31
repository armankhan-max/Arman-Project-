from lib_b import *
# Oakridge cafeteria. Window wall y=6, table row 2 at y=2.4, lane y -.6..1.2 (trip lane), main table y=0 only for the table cams
reset(); R = random.Random(9)
st = metal('#c3cbda', .30, na=.06); dkm = mat('#3a3a5c', .5); white = mat('#fbf6ea', .45); wall_ = mat('#fbe3bd', .8, '#f5d6a6', ns=.6, bump=.12, bs=14, world=True); aqua = mat('#3fa6a3', .5, coat=.25); oakw = wood('#d59a56', '#a86a34', 'x', coat=.5); por = mat('#fdfdff', .15, coat=.8)
PC = ['#e2574c', '#f2b33d', '#3fa9a0', '#4f86d8', '#9a6fd0', '#ee8fb0', '#7fb04a', '#f08a3c']
box((0, 2, -.05), (20, 14, .1), checker('#f7efe0', '#f2b98e', .5, rough=.14, coat=.7, grout='#b9a28c', dirt=.08), 0)
box((0, 6.1, 1.9), (20, .2, 3.8), wall_, 0); box((0, 5.98, .5), (20, .06, 1.0), aqua, 0); box((0, 5.955, 1.03), (20, .09, .07), white, .01)
# windows with autumn trees
for wx in (-6.3, -3.1, 3.1, 6.3):
    box((wx, 5.98, 2.12), (2.3, .1, 1.75), white, .02); box((wx, 5.92, 2.12), (2.12, .03, 1.57), emit('#cdeaff', 2.6), 0)
    for a, b, rr, cc in ((-.8, .1, .34, '#f0a040'), (-.3, .05, .28, '#e2763a'), (.2, .14, .36, '#f4b848'), (.72, .06, .3, '#e2763a')): sph((wx+a, 5.91, 1.36+b), rr, emit(cc, .8), scale=(1, .02, 1))
    for k in (-.53, .53): box((wx+k, 5.89, 2.12), (.05, .04, 1.6), white, .006)
    box((wx, 5.86, 1.24), (2.4, .24, .06), white, .012)
# serving hatch in the middle, lit
box((0, 5.96, 1.75), (3.2, .1, 1.5), st, .02); box((0, 5.90, 1.75), (3.0, .03, 1.3), emit('#fff0cc', 1.4), 0); box((0, 5.6, .55), (3.4, .8, 1.1), mat('#e2574c', .4, coat=.4), .02); box((0, 5.55, 1.12), (3.5, .95, .06), st, .02)
for i, c in enumerate(['#e2574c', '#f2b33d', '#7fb04a', '#f08a3c']): lathe((-1.1+i*.72, 5.45, 1.15), [(0, 0), (.20, 0), (.24, .16), (.22, .16), (.2, .1), (0, .1)], st); sph((-1.1+i*.72, 5.45, 1.25), .19, mat(c, .6, bump=.4, bs=30), scale=(1, 1, .35))
for i in range(7): box((-1.5+i*.5, 5.55, 2.72), (.5, .55, .05), mat(PC[0] if i % 2 else '#fff8ea', .6), .008, rot=(.5, 0, 0))
# round clock and pennants
cyl((0, 5.96, 3.28), .30, .06, white, rot=(math.pi/2, 0, 0)); cyl((0, 5.92, 3.28), .26, .03, mat('#fffdf6', .4), rot=(math.pi/2, 0, 0)); box((0, 5.90, 3.35), (.02, .01, .15), dkm, 0); box((.05, 5.90, 3.28), (.12, .01, .02), dkm, 0)
for i, x in enumerate(np.arange(-8, 9, .62)): prism([(-.2, .14), (.2, .14), (0, -.24)], .02, mat(PC[i % 5], .8), loc=(x, 5.7, 3.55-.16*math.cos((x % 3.1-1.55)/1.55*1.5)), rot=(math.pi/2, 0, 0))
def pend(x, y, z=2.75, c='#f2b33d'): lathe((x, y, z), [(0, .26), (.05, .25), (.09, .2), (.27, .02), (.28, 0), (.25, .01), (.05, .18), (0, .2)], mat(c, .35, coat=.5)); sph((x, y, z+.05), .075, emit('#fff2d0', 9)); tube([(x, y, z+.25), (x, y, 4)], .008, dkm)
[pend(x, 3.9, 2.9, c) for x, c in ((-4.4, '#e2574c'), (-1.5, '#f2b33d'), (1.5, '#3fa6a3'), (4.4, '#e2574c'))]
box((0, 2, 3.86), (20, 14, .1), mat('#fff4e2', .9), 0); [box((x, 2, 3.78), (.14, 14, .12), mat('#f0dcc0', .8), .01) for x in np.arange(-9, 10, 3)]
box((0, 5.87, 1.98), (2.8, .05, .04), oakw, .004); [lathe((-1.2+i*.3, 5.84, 2.0), [(0, 0), (.07, 0), (.075, .13), (.05, .17), (.05, .20), (0, .20)], mat(PC[(i*3) % 8], .4, coat=.6)) for i in range(9)]
def table(x, y, c, coll, L_=2.6, clutter=True, stools=True):
    with into(coll):
        box((x, y, .745), (L_, .78, .05), oakw, .022); box((x, y, .742), (L_+.03, .81, .03), mat(c, .4, coat=.4), .012)
        for s in (-1, 1): box((x+s*(L_/2-.4), y, .37), (.09, .5, .72), st, .02); box((x+s*(L_/2-.4), y, .03), (.12, .72, .06), dkm, .015)
        if stools:
            for s in (-1, 1):
                for i in range(4): xx = x-L_/2+.32+i*(L_-.64)/3; cyl((xx, y+s*.72, .43), .17, .05, mat(c, .4, coat=.5), bevel=.02); cyl((xx, y+s*.72, 0), .03, .42, st, z0=True); cyl((xx, y+s*.72, 0), .13, .02, st, z0=True)
        if clutter:
            for i in range(3):
                xx = x-L_/2+.45+i*(L_-.9)/2+R.uniform(-.1, .1); cc = R.choice(PC); box((xx, y+R.uniform(-.12, .12), .785), (.40, .29, .022), mat(cc, .4, coat=.4), .02); cyl((xx-.09, y, .80), .075, .03, por, z0=True); sph((xx-.09, y, .835), .06, mat(R.choice(['#f2b33d', '#7fb04a', '#e2574c']), .6), scale=(1, 1, .5)); box((xx+.11, y+.03, .84), (.06, .06, .10), mat(R.choice(PC), .5), .008)
table(-3.3, 3.4, '#e2574c', 'T'); table(0, 3.4, '#f2b33d', 'T'); table(3.3, 3.4, '#4f86d8', 'T'); table(-6.8, 3.4, '#3fa9a0', 'T'); table(6.8, 3.4, '#7fb04a', 'T')
table(-1.75, 1.35, '#3fa9a0', 'N', clutter=True); table(2.6, 1.35, '#e2574c', 'N')
# the lunch table (its own foreground layer)
table(0, 0, '#3fa9a0', 'MT', L_=3.0, clutter=False, stools=False)
with into('MT'): 
    for x in (-1.02, 1.05): pass
lathe((-8.6, 5.2, 0), [(0, 0), (.24, 0), (.3, .42), (.27, .42), (0, .36)], mat('#4f86d8', .4, coat=.4)); [sph((-8.6+R.uniform(-.28, .28), 5.2+R.uniform(-.2, .2), .75+R.uniform(0, .8)), .19, mat('#4f9d5a', .7), scale=(1, 1, 1.4)) for _ in range(17)]
for x in (-6, -2, 2, 6): area((x, 1.4, 3.7), (x, 1.4, 0), '#fff2dc', 150, 2.6, 2.4, gloss=False)
area((0, -6.5, 3), (0, 2, .9), '#fff4e6', 230, 6.5, 3, gloss=False); area((0, 5.4, 2.6), (0, .5, .5), '#eaf6ff', 90, 9, 1.4, gloss=False)
sky([(0, '#dff0ff'), (1, '#7fc0f4')], .55, 1.)
LOOK.update(exp=.88, sat=1.14, wb=(1.0, 1., .99), haze=(40, '#fff0d8', .16, .8), shadow=(.14, .10, .24), bloom=.14)
L = dict(dir=[-.5, -.82], tint=[1., 1., 1.], shade=[.80, .78, .95], rim=[1, 1, 1], rim_side=0, ambient=.7)
def pre(near=True, main=False):
    def f():
        for n, v in (('N', near), ('MT', main)):
            for o in bpy.data.collections[n].objects: o.hide_render = not v
    return f
cam('lane', (.4, -5.4, 1.38), (.4, 3, 1.02), 32, None, None, None, L, dict(tum=(-1.2, .1, 0), maya=(1.0, .15, 0), bree=(.1, .62, 0)), 'the trip lane', pre=pre())
cam('low', (.2, -2.6, .42), (.35, 1.0, .52), 27, 4, 2.6, None, L, dict(tum=(-.6, .1, 0), bree=(.1, .62, 0)), 'legs and floor', pre=pre())
cam('table', (0, -3.35, 1.46), (0, 1.2, 1.05), 34, 4.5, 3.9, {'fg': ['MT']}, L, dict(tum=(-.55, .62, 0), maya=(.55, .62, 0)), 'lunch table, both on the far side', pre=pre(False, True))
cam('top', (0, -.62, 1.62), (0, .02, .76), 34, None, None, None, L, dict(a=(0, 0, .77)), 'table top close', pre=pre(False, True))
cam('cu', (0, -3.0, 1.5), (.2, 5, 1.55), 50, .9, 2.0, None, L, dict(), 'soft', pre=pre(False))
go('caf')
