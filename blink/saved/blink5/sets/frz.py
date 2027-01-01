from lib_b import *
# supermarket freezer aisle: freezers along y 2.6..3.3 (doors at y 2.6), the middle two doors open. x -4..4
reset(); R = random.Random(6)
flo = checker('#f4f6fb', '#dfe7f4', .6, rough=.12, coat=.8, grout='#b9c6dc', dirt=.05); wht = mat('#f6fbff', .3, coat=.5, na=.06); teal = mat('#1f8f9c', .4, coat=.5); dk = mat('#263064', .4, coat=.4); steel = metal('#c9d4e6', .25); ice = mat('#eefaff', .5, '#cfeaff', ns=6, bump=.5, bs=30)
box((0, 0, -.05), (14, 10, .1), flo, 0); box((0, 3.6, 2.9), (14, .2, 1.2), mat('#ffd98a', .7, '#f6c870'), 0); box((0, 0, 3.5), (14, 10, .1), wht, 0)
[box((s*4.6, 0, 1.75), (.2, 10, 3.5), mat('#ffd98a', .7, '#f6c870'), 0) for s in (-1, 1)]; [box((s*4.47, 0, 1.2), (.05, 10, .5), mat('#ff8f5a', .5), 0) for s in (-1, 1)]; box((0, -4.1, 1.75), (14, .2, 3.5), mat('#ffe2a8', .7, '#f8d088'), 0)
W1 = 1.06; n = 7; X0 = -W1*n/2
PK = ['#ff6b5a', '#ffc93f', '#4f8ff0', '#7fd06a', '#ff9fd0', '#8a6fe0', '#ff9a4a', '#5fd0d8']
def prod(x, y, z, k):
    c = mat(PK[k % 8], .4, coat=.4, na=.15); q = k % 4
    if q == 0: box((x, y, z+.13), (.19, .2, .26), c, .01); sph((x, y-.105, z+.14), .055, wht, (1, .1, 1), n=2)
    elif q == 1: cyl((x, y, z), .085, .15, c, r2=.10, z0=True); cyl((x, y, z+.15), .105, .025, wht, z0=True)
    elif q == 2: cushion((x, y, z+.13), (.24, .14, .26), c, puff=.5, seed=k); sph((x, y-.075, z+.13), .05, mat('#fff3c0', .5), (1, .2, 1), n=2)
    else: box((x, y, z+.08), (.23, .2, .16), c, .012); box((x, y-.102, z+.08), (.13, .01, .08), wht, .002)
box((0, 3.36, 1.25), (W1*n+.1, .08, 2.5), wht, 0); box((0, 3.0, 2.44), (W1*n+.14, .86, .14), teal, .03); box((0, 2.98, .12), (W1*n+.14, .82, .24), teal, .02); box((0, 2.56, 2.34), (W1*n, .02, .05), emit('#dff6ff', 7), 0)
for i in range(n+1): x = X0+i*W1; box((x, 2.98, 1.3), (.07, .78, 2.2), wht, .01)
for i in range(n):
    x = X0+(i+.5)*W1
    for j, z in enumerate((.30, .78, 1.26, 1.74)):
        box((x, 3.02, z), (W1-.08, .62, .025), steel, .004)
        for d in (0, 1): [prod(x-.37+q*.25, 2.84+d*.27, z+.014, (i*3+j*5+q//2+d) % 8 if R.random() < .9 else R.randrange(8)) for q in range(4)]
    for g in (-1, 1): box((x+g*.48, 2.68, 1.3), (.02, .02, 2.05), emit('#e6f8ff', 6), 0)
    for q in range(9): sph((x+R.uniform(-.45, .45), R.uniform(2.7, 3.2), .27), R.uniform(.03, .07), ice, (1.4, 1, .5), n=2, bump=.3, seed=q)
def door(i, a, hinge=-1):
    x = X0+i*W1+(.03 if hinge < 0 else W1-.03); s = -hinge
    with grab() as g:
        for zz in (.27, 2.33): box((s*.5, 0, zz), (1.0, .045, .07), dk, .01)
        for xx in (.03, .97): box((s*xx, 0, 1.3), (.06, .045, 2.1), dk, .01)
        box((s*.5, 0, 1.3), (.92, .012, 2.0), glass('#eefaff', .03, .10), 0); tube([(s*.9, -.03, 1.0), (s*.9, -.09, 1.05), (s*.9, -.09, 1.6), (s*.9, -.03, 1.65)], .016, steel)
    g.move((x, 2.57, 0), s*-a)
with into('DRS'): [door(i, 0) for i in (0, 1, 5, 6)]; door(2, 1.75, -1); door(4, 1.75, 1); door(3, 1.9, -1)
# opposite shelves of the shop (seen from inside the freezer), lamps, a trolley
for i in range(6): 
    x = -5+i*2.0; box((x, -3.6, 1.2), (1.9, .6, 2.4), wht, .02)
    for z in (.35, .95, 1.55, 2.1): box((x, -3.32, z), (1.84, .5, .04), mat('#ff8f5a', .5), .005); [box((x-.78+k*.2, -3.25, z+.17), (.17, .22, R.uniform(.2, .34)), mat(PK[(k*3+i) % 8], .5), .01) for k in range(9)]
for x in (-3.5, 0, 3.5): box((x, .2, 3.4), (1.6, .3, .06), emit('#f4fbff', 6), .01)
area((0, .2, 3.3), (0, .4, 0), '#f2f8ff', 230, 8, 3, gloss=False); area((0, 2.5, 2.2), (0, 0, 1.0), '#bfe8ff', 120, 5, .6, gloss=False); area((0, -2.5, 2.8), (0, 2.5, 1.2), '#fff0dc', 130, 6, 1.5, gloss=False)
# the inside edge of one freezer, for the view out of it: shelves near the lens
LOOK.update(exp=.86, sat=1.14, haze=(40, '#d8f0ff', .2, .8), bloom=.25, shadow=(.12, .12, .30))
L = dict(dir=[.3, -.9], tint=[.98, 1.02, 1.07], shade=[.70, .76, .96], rim=[.8, .95, 1.15], rim_side=1, ambient=.7)
with into('SHF'):
    for z in (.94, 1.80): box((0, 2.86, z), (1.1, .30, .025), steel, .004)
    [prod(-.46, 2.90, .955, 0), prod(.44, 2.92, .955, 5), prod(-.40, 2.92, 1.815, 1), prod(.0, 2.95, 1.815, 6), prod(.42, 2.92, 1.815, 3), prod(-.22, 2.93, .955, 6)]; [box((g*.545, 2.9, 1.3), (.05, .5, 2.2), wht, .01) for g in (-1, 1)]; [sph((-.5+k*.125, 2.80, 1.785-.0), .02, ice, (1, .7, R.uniform(1.5, 3.2)), n=2) for k in range(9)]
mk = dict(you=(-.15, 1.75, 0), nad=(-1.3, 1.5, 0), me=(0, 1.55, 0))
def hid(*h):
    def f():
        for k in ('SHF', 'DRS'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('wide', (-2.5, -1.6, 1.55), (.35, 2.6, 1.2), 28, None, None, None, L, mk, 'the freezer aisle', hid('SHF'))
def inn():
    hid()(); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type not in ('LIGHT', 'CAMERA') and o.name not in KEEP and o.location.y > 2.62 and abs(o.location.x) < .60]
KEEP = {o.name for o in bpy.data.collections['SHF'].objects}
cam('in', (.03, 3.55, 1.42), (0, 0, 1.28), 25, None, None, {'fg': ['SHF']}, dict(L, dir=[0, -.9], rim_side=0), mk, 'from inside the freezer', inn)
# ---- a completely blank wall, its own corner at x=40
B = 40.; wl = mat('#f6ead8', .85, '#ecdcc4', ns=.5, world=True); 
with into('SHF'): pass
box((B+1.2, 0, 1.5), (.2, 8, 3), wl, 0); box((B, 3.0, 1.5), (9, .2, 3), mat('#8fc8c0', .85, '#7fb8b0', ns=.5, world=True), 0); box((B, 0, -.05), (9, 8, .1), wood('#d39a62', '#a5683a', 'x', planks=(1.6, .18), rough=.3, coat=.4, world=True), 0); box((B-1.5, 2.88, .09), (7, .05, .18), wht, .01); box((B+1.08, 0, .09), (.05, 8, .18), wht, .01)
box((B-2.1, 2.88, 1.75), (.9, .04, .7), wood('#d79a5c', '#a5683a', 'x'), .01); box((B-2.1, 2.85, 1.75), (.78, .03, .58), mat('#ffb98a', .7), 0); sph((B-2.0, 2.84, 1.82), .12, mat('#fff0b0', .7), (1, .1, 1)); lathe((B-3.1, 2.5, 0), [(0, 0), (.18, 0), (.22, .36), (0, .33)], mat('#ff7f5c', .4, coat=.6)); bush((B-3.1, 2.5, .8), .42, 2, '#5fae5a', '#2a7a4a', leaf=.10, dens=420)
area((B-2.5, -2.5, 2.6), (B+.8, 1, 1.2), '#ffe9c4', 130, 2, 2, gloss=False); area((B, 0, 2.9), (B, 0, 0), '#eef4ff', 60, 4, 4, gloss=False)
cam('wall', (B-.15, -2.6, 1.45), (B-.05, 2.5, 1.22), 30, None, None, None, dict(dir=[-.6, -.8], tint=[1.04, 1.0, .95], shade=[.76, .68, .86], rim=[1, .95, .8], rim_side=-1, ambient=.72), dict(you=(B+.55, .6, 0), nad=(B-.75, .9, 0)), 'the blank wall', hid('SHF'))
go('frz')
