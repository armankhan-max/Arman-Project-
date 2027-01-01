from lib_b import *
# a quiet maternity room, first light. wall y=3.2, bed on the left, glass bassinet, curtain, armchair right, window with the sunrise
reset(); R = random.Random(51)
wall = mat('#ffe6cc', .8, '#fbdcbc', ns=.8); low = mat('#a8dcc8', .6, '#98d0ba', ns=1); wht = mat('#fffaf2', .4, coat=.5); wd = wood('#d8a468', '#b47c42', 'x', coat=.4); gold = metal('#e6b650', .25); flo = checker('#fff0dc', '#f0d8bc', .5, coat=.5); steel = metal('#c8ccd8', .25); lin = fabric('#ffffff', '#f4eef4')
box((0, 1, -.05), (8.4, 6, .1), flo, 0); box((0, 3.3, 1.5), (8.4, .2, 3.2), wall, 0); box((-4.2, 1, 1.5), (.2, 6, 3.2), wall, 0); box((4.2, 1, 1.5), (.2, 6, 3.2), wall, 0); box((0, 1, 3.05), (8.4, 6, .1), mat('#fff4e4', .8), 0); box((0, 3.17, .5), (8.4, .04, 1.0), low, 0); box((0, 3.15, 1.03), (8.4, .07, .09), wd, .01); box((0, 3.14, .06), (8.4, .06, .12), wht, .01)
# window
with into('W'):
    box((1.0, 3.16, 1.95), (2.3, .12, 1.56), wht, .02); box((1.0, 3.10, 1.13), (2.5, .28, .08), wht, .02)
    N_ = 24; cs = ['#ffd08a', '#ffc49a', '#ffd8c0', '#cfe0f4', '#a8d0f4']
    for i in range(N_): f = i/(N_-1)*(len(cs)-1); a, b = cs[int(min(f, len(cs)-2))], cs[int(min(f, len(cs)-2))+1]; u = f-int(min(f, len(cs)-2)); A_, B_ = [tuple(int(q[k:k+2], 16) for k in (1, 3, 5)) for q in (a, b)]; box((1.0, 3.092, 1.24+1.42*(i+.5)/N_), (2.06, .004, 1.42/N_+.002), emit('#%02x%02x%02x' % tuple(int(A_[k]+(B_[k]-A_[k])*u) for k in range(3)), 1.05), 0)
    sph((1.45, 3.085, 1.50), .17, emit('#fff4c8', 5), (1, .02, 1)); [box((.05+i*.21, 3.083, 1.24+h/2), (.19, .006, h), emit(c, .62), 0) for i, (h, c) in enumerate(((.36, '#b48ac0'), (.55, '#a07ab8'), (.30, '#c090c0'), (.48, '#a880b8'), (.24, '#c898c0'), (.20, '#b890c4'), (.26, '#c898c0'), (.42, '#a880b8'), (.30, '#b48ac0'), (.5, '#a07ab8')))]
    box((1.0, 3.06, 1.95), (.05, .05, 1.44), wht, .005); box((1.0, 3.06, 2.1), (2.08, .05, .05), wht, .005)
    for s in (-1, 1): V = [(1.0+s*(1.42-.46*i/24), 3.02+.035*math.sin(i*1.4), z) for z in (2.85, .72) for i in range(25)]; mesh(V, [(i, i+1, 26+i, 25+i) for i in range(24)], fabric('#ff9f7a', '#f48a66'), smooth=True)
    cyl((1.0, 3.02, 2.88), .022, 3.2, gold, rot=(0, 1.57, 0)); lathe((.35, 3.02, 1.17), [(0, 0), (.06, 0), (.08, .14), (.05, .18), (.06, .2), (0, .18)], mat('#7fc8e0', .1, coat=1)); [(tube([(.35, 3.02, 1.34), (.35+.10*(k-1.5), 3.0, 1.58+.03*(k % 2))], .006, mat('#4f9a3a', .6)), sph((.35+.10*(k-1.5), 3.0, 1.60+.03*(k % 2)), .06, mat(('#ff8fb0', '#ffd25a', '#ffffff', '#ff7a5a')[k], .5))) for k in range(4)]
# bed
with into('B'):
    box((-2.0, 1.75, .42), (1.15, 2.2, .12), steel, .02); [cyl((-2.0+a*.5, 1.75+b*.95, 0), .03, .4, steel, z0=True) for a in (-1, 1) for b in (-1, 1)]; cushion((-2.0, 1.75, .58), (1.12, 2.15, .24), lin, puff=.12, seed=1); box((-2.0, 2.92, .95), (1.3, .08, 1.1), wd, .03); cushion((-2.0, 2.62, .86), (.86, .30, .52), lin, rot=(-.35, 0, 0), puff=.4, seed=2)
    box((-2.9, 2.85, .35), (.5, .5, .7), wd, .03); lathe((-2.9, 2.85, .7), [(0, 0), (.08, 0), (.05, .1), (.03, .24), (0, .24)], mat('#4fb0a8', .2, coat=1)); lathe((-2.9, 2.85, .92), [(.17, 0), (.10, .22), (.09, .22), (.16, 0)], emit('#ffe2ae', 2.4))
    box((-2.6, 3.12, 2.0), (.55, .04, .42), wd, .01); box((-2.6, 3.095, 2.0), (.47, .01, .34), emit('#ffe9d0', .6), 0); sph((-2.6, 3.085, 2.0), .10, mat('#ff8f8a', .6), (1, .05, 1))
# bassinet
with into('BS'):
    box((-.55, 2.2, .40), (.9, .5, .06), wd, .02); [cyl((-.55+a*.38, 2.2+b*.19, .04), .018, .36, steel, z0=True) for a in (-1, 1) for b in (-1, 1)]; [sph((-.55+a*.38, 2.2+b*.19, .04), .04, mat('#3a3f7a', .5)) for a in (-1, 1) for b in (-1, 1)]; gl = glass('#e4f6ff', .04, .22); [box((-.55, 2.2+b*.22, .60), (.84, .012, .32), gl, .004) for b in (-1, 1)]; [box((-.55+a*.42, 2.2, .60), (.012, .44, .32), gl, .004) for a in (-1, 1)]; cushion((-.55, 2.2, .50), (.78, .40, .12), lin, puff=.25, seed=5); cushion((-.45, 2.2, .56), (.50, .38, .07), fabric('#ffc8d4'), puff=.3, seed=6)
# armchair
with into('AC'): cushion((2.95, 2.2, .34), (.85, .8, .34), fabric('#4fb8b0'), puff=.2, seed=7); cushion((2.95, 2.58, .78), (.85, .24, .72), fabric('#4fb8b0'), puff=.25, seed=8); [cushion((2.95+s*.45, 2.2, .52), (.18, .8, .46), fabric('#45aaa2'), puff=.25, seed=9+s) for s in (-1, 1)]
area((1.0, 2.9, 2.0), (-.3, 0, .9), '#ffcf98', 90, 1.8, 1.2, gloss=False); area((0, -2.6, 2.6), (0, 3, 1.0), '#ffe8d4', 150, 5, 2, gloss=False); area((0, 1.2, 2.95), (0, 1.4, 0), '#fff0e0', 40, 4, 3, gloss=False)
LOOK.update(exp=1.0, sat=1.12, haze=(40, '#ffe0c0', .14, .7), shadow=(.18, .10, .22), bloom=.26)
L = dict(dir=[.5, -.85], tint=[1.06, 1.0, .93], shade=[.80, .68, .80], rim=[1, .86, .62], rim_side=1, ambient=.72)
mk = dict(mom=(-2.0, 2.35, .72), dad=(.55, 1.6, 0), crib=(-.55, 2.2, .6))
cam('wide', (-.3, -3.3, 1.5), (-.4, 3, 1.22), 29, None, None, None, L, mk, 'the whole room')
cam('mid', (.15, -.9, 1.45), (.2, 3, 1.35), 31, None, None, None, L, mk, 'dad at the window')
cam('cu', (.55, -.2, 1.5), (.55, 3, 1.45), 36, .9, 2.0, None, L, mk, 'single')
go('ward')
