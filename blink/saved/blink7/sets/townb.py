import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'townc.py')).read(); src = src.replace("red = mat('#e0322f', .16, na=.12, coat=1, bump=0)", "red = mat('#1a35a8', .14, '#2a55d0', na=.25, coat=1, bump=0)").replace("mat('#5a2a33', .8)", "mat('#2a2f5a', .8)"); i = src.index("cam('car'")
src = src[:i].replace("with into('NEAR'): panel(.78)\npanel(-.78)", "with into('NEAR'): panel(.78)\nwith into('CAR'): panel(-.78)")
a = src.index("box(at(-1.43, 0, .74)"); b = src.index("# windscreen"); blk = src[a:b]; lines = blk.split('\n'); out = []
for l in lines:
    if not l.strip(): continue
    out.append(("with into('SEAT'): " if l.startswith('for g in (-.38') else "with into('CAR'): ")+l if not l.startswith('for') else "with into('SEAT'):\n    "+l)
src = src[:a]+'\n'.join(out)+'\n'+src[b:]
c = src.index("# windscreen"); d = src.index("L = dict(dir", c); w = src[c:d].replace('\n', '\n    '); src = src[:c]+"with into('CAR'):\n    "+w.rstrip()+'\n'+src[d:]
exec(src)
mk = dict(seatL=at(.28, .38, .58), seatR=at(.28, -.38, .58), stand=(3.4, 1.3, 0))
def hid(*h):
    def f():
        for k in ('CAR', 'SEAT', 'NEAR'):
            for o in bpy.data.collections[k].objects: o.hide_render = k in h
    return f
cam('car', (2.75, 4.05, 1.42), (4.30, -.9, .80), 27, None, None, {'fg': ['NEAR']}, L, mk, 'the convertible from the pavement; fg = near side', hid())
cam('drv', (CX-2.75, CY+.22, 1.42), (CX+.6, CY, 1.06), 33, None, None, {'fg': ['SEAT'], 'fg2': ['CAR', 'NEAR']}, dict(L, dir=[-.4, -.9]), mk, 'from the bonnet; bg = street only, fg seats, fg2 car', hid())
go('townb')
