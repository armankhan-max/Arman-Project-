from lib_b import *
# inside the hallway closet, looking at the shut door. y=1 is the door wall
reset(); R = random.Random(3)
wl = mat('#d9a98a', .85, '#c8957a', ns=.8, world=True); fl = wood('#b9783f', '#7d4722', 'y', planks=(1.4, .14), world=True); wd = wood('#c98a50', '#8f5531', 'x'); dm = mat('#fff0d8', .45, '#f0dcb8', ns=1.2); tr = mat('#ffffff', .45); brass = metal('#e0b050', .25)
box((0, 0, -.05), (2.6, 3., .1), fl, 0); box((0, 0, 2.5), (2.6, 3., .1), wl, 0); box((-1.05, 0, 1.2), (.1, 3, 2.6), wl, 0); box((1.05, 0, 1.2), (.1, 3, 2.6), wl, 0)
DW = .46
for a, b, z0, z1 in ((-1.1, -DW, 0, 2.5), (DW, 1.1, 0, 2.5), (-DW, DW, 2.08, 2.5)): cbox((a, 1.0, z0), (b, 1.1, z1), wl, 0)
for s in (-1, 1): box((s*(DW+.05), .985, 1.06), (.10, .05, 2.12), tr, .012)
box((0, .985, 2.13), (2*DW+.2, .05, .10), tr, .012)
with into('DR'):
    box((0, 1.05, 1.06), (2*DW-.01, .05, 2.03), dm, .006)
    for z0, z1 in ((.20, .94), (1.08, 1.94)):
        for s in (-1, 1): box((s*.215, 1.02, (z0+z1)/2), (.33, .016, z1-z0), tr, .012); box((s*.215, 1.012, (z0+z1)/2), (.25, .016, z1-z0-.1), dm, .014)
    sph((-DW+.07, .955, 1.0), .034, brass); cyl((-DW+.07, .99, 1.0), .016, .05, brass, rot=(1.57, 0, 0)); cyl((-DW+.07, 1.02, 1.0), .036, .01, brass, rot=(1.57, 0, 0))
# coats on both sides
PC = ['#e2574c', '#3fb8b0', '#ffb02e', '#5b7fe4', '#8f5fd0', '#f4e2c0', '#4f9a5a', '#ff8fb0']
for s in (-1, 1):
    tube([(s*.72, -1.2, 1.78), (s*.72, .96, 1.78)], .016, brass, smooth=False)
    for k in range(9):
        y = .84-k*.16; c = PC[(k*3+(s > 0)*2) % 8]; L_ = .95 if k % 3 else .72
        cushion((s*.74, y, 1.70-L_/2), (.44, .13, L_), fabric(c, dark(c, .85)), puff=.3, seed=k+s*7); tube([(s*.72, y, 1.69), (s*.72, y, 1.75), (s*.72, y+.02, 1.80)], .006, brass)
    box((s*.78, -.1, 1.98), (.46, 2.2, .03), wd, .008)
    for k in range(5): y = .75-k*.34; c = PC[(k*5+(s > 0)) % 8]; (box((s*.80, y, 2.10), (.34, .28, .20), mat(c, .7), .015), box((s*.80, y, 2.21), (.36, .30, .04), tr, .01)) if k % 2 else [cushion((s*.80, y, 2.03+.07*q), (.34, .26, .07), fabric(PC[(k+q*2) % 8]), puff=.3, seed=q) for q in range(3)]
# shoes and boxes on the floor
for s, y, c in ((-.78, .78, '#ff6b5a'), (-.80, .48, '#5b7fe4'), (.80, .74, '#ffc23d'), (.78, .44, '#3fb8b0')): [(box((s+q*.07, y, .025), (.10, .27, .045), tr, .018), sph((s+q*.07, y-.05, .075), .055, mat(c, .5, coat=.3), (.9, 1.6, .85))) for q in (-1, 1)]
# light leak under the door and round the edges
with into('GAP'): box((0, 1.14, .02), (2*DW+.1, .05, .09), emit('#ffe6b0', 9), 0); area((0, 1.10, .03), (0, .2, 0), '#ffe2a8', 9, .8, .03)
with into('BULB'): between((0, .1, 2.45), (0, .1, 2.22), .006, tr); sph((0, .1, 2.17), .05, emit('#ffe2a0', 16)); cyl((0, .1, 2.22), .022, .05, brass, z0=True); point((0, .1, 2.12), '#ffd28a', 26, .06); area((0, -1.3, 2.0), (0, .6, .8), '#ffcf90', 10, 1.2, gloss=False)
with into('NITE'): area((0, -1.2, 2.2), (0, .9, .7), '#4a5cff', 7, 1.6, 1., gloss=False); area((0, .2, 2.4), (0, .2, 0), '#3a48d8', 3.5, 1.2, gloss=False)
with into('TW'):
    tw = fabric('#ff8fb0', '#f07a9e', pattern='stripe' if 0 else None); cushion((0, .90, .085), (1.0, .20, .17), tw, puff=.55, seed=3); cushion((.06, .84, .05), (.9, .16, .11), fabric('#ffb0c8', '#f59ab8'), puff=.6, seed=5); [box((s*.40, .895, .085), (.05, .215, .182), fabric('#fff0f4'), .05, seg=4) for s in (-1, 1)]
sky([(0, '#101030'), (1, '#101030')], .0, .1)
LOOK.update(exp=1.05, sat=1.12, haze=None, bloom=.25, shadow=(.14, .08, .30))
Lw = dict(dir=[0, -1], tint=[1.08, .96, .80], shade=[.62, .48, .66], rim=[1, .85, .6], rim_side=0, ambient=.6); Ln = dict(dir=[0, -1], tint=[.34, .38, .80], shade=[.16, .17, .46], rim=[.45, .55, 1], rim_side=1, ambient=.5)
M = dict(you_seat=(-.30, .42, .12), nad_seat=(.34, .46, .12), you=(-.28, .45, 0), nad=(.30, .5, 0))
def st(*h):
    def f():
        for k in ('GAP', 'BULB', 'NITE', 'TW', 'DR'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
V = ((0, -1.35, 1.22), (0, 1., 1.06), 25)
cam('lit', *V, None, None, None, Lw, M, 'bulb on', st('NITE', 'TW'))
cam('nite', *V, None, None, None, Ln, M, 'dark', st('BULB', 'GAP'), dict(exp=.8))
cam('towel', (.05, -.42, .46), (0, 1.0, .10), 30, None, None, {'fg': ['TW']}, Lw, {}, 'the gap and the towel', st('BULB') if 0 else st('NITE'))
go('clos')
