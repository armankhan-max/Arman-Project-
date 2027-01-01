from lib_b import *
# a penthouse at sunset: glass wall at y=5, room y -1..5, the city far below
reset(); R = random.Random(5)
white = mat('#fbf6ee', .5); gold = metal('#d9a441', .2); dk = mat('#2f2d4f', .4, coat=.3); wal = mat('#f3e4d6', .8, '#ead8c8', ns=.8, world=True)
box((0, 1, -.05), (12, 13, .1), checker('#fbf3ea', '#f0e2d6', 1.1, rough=.12, coat=.7, grout='#d9b98a', dirt=.05), 0)
box((0, 1.5, 3.25), (12, 13, .1), wal, 0); box((-5.2, 1, 1.6), (.2, 13, 3.4), wal, 0); box((5.2, 1, 1.6), (.2, 13, 3.4), mat('#3f6f8f', .8, '#376484', ns=.8, world=True), 0)
for z in (.05, 3.14): box((0, 5, z), (10.4, .16, .12), dk, .01)
for x in np.linspace(-5.1, 5.1, 7): box((x, 5, 1.6), (.07, .14, 3.2), dk, .008)
box((0, 5.02, 1.6), (10.2, .01, 3.1), glass('#ffffff', .02, .02), 0)
# balcony rail
box((0, 6.5, -.08), (12, 3, .1), mat('#e6d6c6', .7), 0); box((0, 7.9, 1.0), (12, .07, .07), gold, .02); box((0, 7.9, .5), (12, .02, .92), glass('#dff2f5', .02, .10), 0)
# city
def tower(x, y, w, h, c, lit_):
    m = bricks(lit_, '#4a4f86', c, w=2.3, h=1.9, ms=.34, rough=.35, bump=0, off=0., var=.3, soot=0)
    box((x, y, -70+h/2), (w, w, h), m, .1); box((x, y, -70+h+1), (w*.5, w*.5, 2.4), mat(c, .7), .1); tube([(x, y, -70+h), (x, y, -70+h+9)], .12, dk) if R.random() < .35 else None
for i in range(74): x = R.uniform(-120, 120); y = R.uniform(38, 150); w = R.uniform(10, 17); tower(x, y, w, R.uniform(44, 66)+ (y-38)*.16+(18 if R.random() < .16 else 0), R.choice(['#c98aa0', '#a77fb8', '#e0a088', '#8f86c8', '#f0b48a', '#7f8fd0']), R.choice(['#ffd98a', '#ffe9b0', '#ffb870']))
# big sofa
so = fabric('#fff3e4', '#f6e4d0'); S_ = (-.9, 3.05)
box((S_[0], S_[1], .17), (3.0, .95, .22), so, .06, seg=4); [cushion((S_[0]+g*.72, S_[1]-.05, .37), (1.40, .88, .24), so, puff=.18, seed=g+2) for g in (-1, 1)]; [cushion((S_[0]+g*.72, S_[1]+.38, .68), (1.38, .28, .56), so, (-.15, 0, 0), .22, g+5) for g in (-1, 1)]
[box((S_[0]+g*1.58, S_[1], .36), (.24, .98, .58), so, .10, seg=5) for g in (-1, 1)]; cushion((S_[0]+1.15, S_[1]+.12, .68), (.46, .20, .44), fabric('#ee6f8f'), (-.3, .2, .2), .5, 1); cushion((S_[0]-1.2, S_[1]+.12, .68), (.46, .20, .44), fabric('#3fa9a0'), (-.3, -.2, -.2), .5, 3)
# rug, low table, lamp, plant, telescope, art
lathe((-.8, 1.75, .0), [(0, 0), (2.0, 0), (2.0, .02), (0, .022)], fabric('#f2b6a0', '#e89a88', pattern=None)); lathe((-.8, 1.75, .0), [(1.55, .022), (1.55, .027), (1.68, .027), (1.68, .022)], fabric('#fff3e4'))
cyl((.95, 1.95, .36), .42, .05, white, bevel=.02); cyl((.95, 1.95, .18), .05, .34, gold); cyl((.95, 1.95, .02), .24, .03, gold); lathe((.85, 1.9, .385), [(0, 0), (.06, 0), (.09, .16), (.07, .24), (.05, .24), (0, .2)], mat('#5fb8c8', .2, coat=.8)); [sph((.85+.07*math.sin(i*2.1), 1.9+.07*math.cos(i*2.1), .70+.03*(i % 2)), .05, mat(['#ff8fa8', '#ffd25a', '#ffffff'][i % 3], .6)) for i in range(7)]
tube([(-3.3, 3.5, 0), (-3.3, 3.5, 1.5), (-3.2, 3.45, 2.0), (-2.8, 3.3, 2.2), (-2.45, 3.15, 2.05)], .022, gold); cyl((-3.3, 3.5, .02), .2, .04, gold); lathe((-2.45, 3.15, 1.80), [(.0, .24), (.06, .23), (.24, .04), (.25, 0)], white); sph((-2.45, 3.15, 1.84), .09, emit('#fff0c8', 5))
def palm(x, y):
    lathe((x, y, 0), [(0, 0), (.2, 0), (.28, .5), (.25, .5), (0, .44)], mat('#ffffff', .3, coat=.6)); g = mat('#3f9a62', .5, '#2f7a52', coat=.2)
    for i in range(13):
        a = i*2.4; r = .5+.35*(i % 3)/2; h = 1.0+.8*((i*7) % 5)/5; p0 = Vector((x, y, .45)); p1 = Vector((x+.25*math.cos(a), y+.25*math.sin(a), .5+h)); p2 = Vector((x+r*math.cos(a), y+r*math.sin(a), .35+h)); tube([p0, p0.lerp(p1, .6), p1], .012, g); d = (p2-p1); s_ = Vector((-math.sin(a), math.cos(a), 0))*.15; mesh([p1-d*.35, p1+d*.3+s_, p2+d*.15, p1+d*.3-s_], [(0, 1, 2, 3)], g)
palm(3.9, 4.1); palm(-4.5, 4.3)
with into('SET'):
    for a in (0, 2.1, 4.2): tube([(2.75, 4.2, 1.05), (2.75+.42*math.cos(a), 4.2+.3*math.sin(a), 0)], .018, wood('#c98a4a', '#9a5e2c'))
    between((2.45, 4.0, .98), (3.1, 4.45, 1.38), .07, mat('#3f4fa0', .25, coat=.8)); between((3.0, 4.38, 1.32), (3.22, 4.53, 1.46), .09, gold)
box((-5.07, 1.9, 1.75), (.05, 1.7, 1.2), gold, .01); box((-5.04, 1.9, 1.75), (.04, 1.6, 1.1), mat('#fff3e4', .7), 0); [sph((-5.02, 1.55+.36*i, 1.65+.16*(i % 2)), .24, mat(c, .6), scale=(.05, 1, 1)) for i, c in enumerate(('#ff8f6a', '#ffd25a', '#5fb8c8'))]
for i, (x, z, r) in enumerate(((1.3, 2.35, .17), (1.65, 2.1, .13), (1.0, 2.0, .11))): tube([(x, 2.0, z), (x, 2.0, 3.2)], .006, gold); sph((x, 2.0, z), r, emit('#ffe6b8', 2.2))
# light: low sun through the glass
sun((.42, .80, .30), '#ffb070', 5.5, 1.2); area((0, 4.7, 2.4), (0, 0, .8), '#ffc0a0', 190, 8, 2.4, gloss=False); area((0, -3.2, 2.6), (0, 3, .8), '#ffe2d0', 190, 5, 2., gloss=False)
sky([(0, '#ffd9a0'), (.10, '#ffb08a'), (.26, '#f08aa8'), (.5, '#9a7ad0'), (1, '#5a5ab8')], 1.9, 2.1, (.42, .80, .16), '#ffd9a0', .7, 20, clouds=('#ffe0c8', '#e890a8', .40, 1.2))
LOOK.update(exp=.92, sat=1.14, wb=(1.02, 1., .98), haze=(190, '#ffc8b0', .55, .9), shadow=(.18, .10, .26), bloom=.22)
L = dict(dir=[.45, -.85], tint=[1.03, .97, .93], shade=[.78, .66, .86], rim=[1, .80, .55], rim_side=1, ambient=.7)
cam('wide', (.15, -3.3, 1.42), (-.1, 4, 1.38), 27, None, None, None, L, dict(seatL=(-1.55, 2.72, .46), seatR=(-.3, 2.72, .46), stand=(1.9, 2.3, 0)), 'sofa in front of the glass wall')
go('pent')
