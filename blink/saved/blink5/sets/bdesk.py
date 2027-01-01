import re, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bank.py')).read(); i = src.index("mk = dict(tell="); exec(src[:i])
# the mortgage desk in the same hall, behind the counter line: teller right, parents left, you behind the desk
lea = mat('#2f8a7c', .4, '#24756a', coat=.4); red_ = fabric('#e0655a', '#c84f48')
with into('DSK'):
    box((0, 2.05, .74), (1.9, .95, .07), wd, .025, seg=3); box((0, 2.05, .785), (1.3, .62, .012), lea, .005); box((0, 1.64, .40), (1.7, .05, .60), wdz, .01); [box((-.56+i*.56, 1.61, .40), (.48, .02, .48), wd, .015) for i in range(3)]; [box((g*.86, 2.05, .36), (.08, .86, .72), wdz, .015) for g in (-1, 1)]; [sph((-.56+i*.56, 1.59, .40), .022, gold) for i in range(3)]
    cyl((.62, 2.38, .775), .07, .02, gold, z0=True); cyl((.62, 2.38, .79), .012, .30, gold, z0=True); lathe((.62, 2.38, 1.06), [(.13, 0), (.125, .05), (.08, .10), (0, .11)], mat('#1f9a78', .2, coat=.9)); sph((.62, 2.38, 1.08), .045, emit('#ffe2a0', 8))
    lathe((-.66, 2.36, .775), [(0, 0), (.045, 0), (.05, .12), (.042, .12), (0, .02)], gold); [between((-.66, 2.36, .8), (-.66+.05*math.cos(a), 2.36+.05*math.sin(a), 1.0), .006, mat(c, .4)) for a, c in ((.5, '#ff6b5a'), (2.4, '#4f6fd0'), (4.2, '#ffc93f'))]
def chair(x, y, rz):
    with grab() as g:
        box((0, 0, .42), (.56, .54, .12), red_, .05, seg=4); box((0, .27, .82), (.56, .10, .72), red_, .05, rot=(-.10, 0, 0), seg=4); [box((a*.24, b*.22, .18), (.05, .05, .36), wdz, .008) for a in (-1, 1) for b in (-1, 1)]; [box((a*.29, 0, .62), (.05, .50, .05), wd, .015) for a in (-1, 1)]; [box((a*.29, -.2, .5), (.05, .05, .26), wdz, .01) for a in (-1, 1)]
    g.move((x, y, 0), rz)
with into('DCH'): chair(-1.42, 2.55, 1.57); chair(-1.42, 1.72, 1.57); chair(1.45, 2.05, -1.57)
with into('DSK'): pass
# art, plants and a lamp for the side walls
for s in (-1, 1):
    box((s*6.27, 2.0, 2.0), (.06, 1.9, 1.3), gold, .02); box((s*6.24, 2.0, 2.0), (.05, 1.7, 1.1), mat('#9fd0e8', .7), 0); sph((s*6.22, 2.4, 2.2), .18, mat('#ffe08a', .7), (.05, 1, 1)); [sph((s*6.21, 1.5+.5*k, 1.45), .42, mat(c, .7), (.04, 1, .6)) for k, c in enumerate(('#7fb84a', '#5fa04a', '#8fc455'))]
    cyl((s*4.9, 3.6, 0), .28, .55, grn, r2=.34, z0=True, bevel=.03); bush((s*4.9, 3.6, .95), .55, 3+s, '#6fae4a', '#2f7a44', leaf=.11, dens=420)
area((-3.2, -1.5, 3.2), (0, 2, 1), '#fff0d2', 120, 3, 2, gloss=False)
mk = dict(dad=(-1.34, 1.72, .48), mom=(-1.34, 2.55, .48), tell=(1.38, 2.05, .48), you=(-.1, 2.95, 0), fold=(-.1, 1.95, .792))
def hid(*h):
    def f():
        for k in ('FG', 'GR', 'MON', 'EXT', 'INL', 'DSK', 'DCH'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
B_ = ('EXT', 'FG', 'GR', 'MON')
cam('wide', (-.1, -3.0, 1.62), (0, 2.6, 1.15), 28, None, None, {'fg': ['DSK']}, L, mk, 'the mortgage desk', hid(*B_))
cam('mid', (-.05, -1.05, 1.52), (0, 2.5, 1.10), 29, None, None, {'fg': ['DSK']}, L, mk, 'closer', hid(*B_))
cam('par', (1.15, .55, 1.45), (-1.45, 2.25, 1.10), 32, None, None, {'fg': ['DSK']}, dict(L, dir=[.4, -.9], rim_side=1), mk, 'the parents', hid(*B_))
cam('tel', (-1.05, .75, 1.45), (1.45, 2.15, 1.12), 34, None, None, {'fg': ['DSK']}, L, mk, 'the teller', hid(*B_))
cam('top', (-.35, .95, 1.75), (-.08, 1.98, .79), 36, None, None, None, L, mk, 'folder on the desk', hid(*B_, 'DCH'))
go('bdesk')
