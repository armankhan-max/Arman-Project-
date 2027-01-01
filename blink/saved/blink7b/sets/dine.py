from lib_b import *
# Nadia's birthday dinner at her parents' home, evening. Long table along x at y 1.35..2.25; guests behind it (y 2.75) and at both ends; wall y=4
reset(); R = random.Random(12); H = 2.9
wp = fabric('#2f7f86', '#296f78', pattern='dots', psize=.16, pcol='#58b0ae', plane='xz', world=True, weave=20); wn = mat('#fbe8cf', .5, coat=.2); wx = wood('#b9703a', '#8a4a24', 'x', coat=.5); wz = wood('#b9703a', '#8a4a24', 'z', coat=.4); gold = metal('#e6b650', .25); crm = mat('#fff3e0', .4, coat=.5)
box((0, 1, -.05), (11, 9, .1), wood('#c98a52', '#9a5e34', 'x', planks=(1.8, .16), coat=.5, rough=.3, world=True), 0); box((0, 4.1, H/2), (11, .2, H), wp, 0); box((0, 1, H+.05), (11, 9, .1), mat('#fff0dc', .8), 0); [box((s*4.3, 1, H/2), (.2, 9, H), wp if 0 else mat('#f2c8a0', .8, '#e8b88e', ns=.8, world=True), 0) for s in (-1, 1)]
box((0, 3.97, .45), (11, .06, .9), wn, .01); box((0, 3.94, .92), (11, .1, .07), wn, .02); box((0, 3.95, .08), (11, .1, .16), wn, .02); [box((-4.0+i*.8, 3.93, .5), (.62, .03, .60), mat('#f4dcc0', .5), .02) for i in range(11)]; box((0, 3.95, H-.08), (11, .12, .16), wn, .03)
# window with the night outside, curtains
box((-2.55, 3.96, 1.75), (1.5, .08, 1.3), wn, .02); box((-2.55, 3.93, 1.75), (1.3, .06, 1.12), emit('#2a2f7a', .8), 0); [sph((-3.1+R.random()*1.1, 3.895, 1.3+R.random()*.9), .012, emit('#fff3c8', 7), n=1) for i in range(22)]; sph((-2.25, 3.89, 2.05), .11, emit('#fff2c8', 2.4), (1, .1, 1)); box((-2.55, 3.89, 1.75), (.05, .04, 1.14), wn, .005); box((-2.55, 3.89, 1.75), (1.3, .04, .05), wn, .005)
for s in (-1, 1): V = [(-2.55+s*(.58+.42*i/24), 3.84+.04*math.sin(i*1.5), z) for z in (2.52, .95) for i in range(25)]; mesh(V, [(i, i+1, 26+i, 25+i) for i in range(24)], fabric('#ff8a5a', '#f07648'), smooth=True)
between((-3.7, 3.82, 2.52), (-1.4, 3.82, 2.52), .022, gold)
# sideboard with presents, framed family pictures, lamp
box((2.5, 3.68, .44), (1.9, .5, .84), wx, .03); box((2.5, 3.68, .88), (2.0, .56, .05), wx, .015); [box((2.5+s*.47, 3.42, .46), (.86, .03, .66), wz, .02) for s in (-1, 1)]; [sph((2.5+s*.10, 3.39, .5), .028, gold) for s in (-1, 1)]
def gift(x, y, z, w, h, c, c2, rz=0):
    with grab() as g: box((0, 0, h/2), (w, w, h), mat(c, .5, coat=.3), .015); box((0, 0, h/2), (w+.01, .05, h+.01), mat(c2, .4, coat=.4), .004); box((0, 0, h/2), (.05, w+.01, h+.01), mat(c2, .4, coat=.4), .004); [sph((s*.05, 0, h+.035), .045, mat(c2, .4, coat=.4), (1.2, .6, .8), rot=(0, s*.5, 0)) for s in (-1, 1)]
    g.move((x, y, z), rz)
gift(1.9, 3.66, .905, .34, .26, '#ff5f7a', '#fff3e0', .2); gift(2.35, 3.70, .905, .26, .38, '#ffc93f', '#4f7ff0', -.15); gift(1.95, 3.66, 1.165, .2, .16, '#4fc0b8', '#ff7a5a', -.3); gift(2.78, 3.66, .905, .30, .2, '#8f6fe0', '#ffd25a', .1)
lathe((3.25, 3.68, .905), [(0, 0), (.09, 0), (.10, .02), (.03, .05), (.03, .25)], gold); lathe((3.25, 3.68, 1.14), [(.10, .24), (.19, 0)], emit('#ffd9a0', 2.6)); point((3.25, 3.5, 1.3), '#ffbe78', 22, .1)
for x, z, w, h, c in ((1.45, 1.75, .5, .62, '#ffb070'), (2.1, 1.9, .6, .46, '#8fd0c0'), (2.75, 1.85, .46, .56, '#ff9fb0')): box((x, 3.97, z), (w, .05, h), gold, .01); box((x, 3.94, z), (w-.08, .03, h-.08), crm, 0); sph((x-.07, 3.925, z-.02), .10, mat(c, .6), (1, .06, 1)); sph((x+.09, 3.925, z-.05), .08, mat('#5f6fc8', .6), (1, .06, 1))
# bunting and balloons
P = [Vector((-4.1+8.2*i/32, 3.78, 2.72-.42*math.sin(math.pi*((i % 16)/16)))) for i in range(33)]; tube(P, .008, crm); cs = ('#ff6b5a', '#ffc93f', '#4fc0b8', '#8f6fe0', '#ff9fc0')
for i in range(1, 32): prism([(-.10, 0), (.10, 0), (0, -.20)], .008, mat(cs[i % 5], .6), P[i], (1.57, 0, 0), 0)
for x, y, z, c in ((-.75, 3.55, 2.15, 0), (-.45, 3.62, 2.42, 1), (-1.02, 3.6, 2.45, 3), (.62, 3.58, 2.28, 2), (.92, 3.55, 2.5, 4), (.36, 3.62, 2.52, 0), (3.9, 3.4, 2.3, 1), (3.7, 3.55, 2.55, 2), (-3.95, 3.4, 2.35, 4)): sph((x, y, z), .165, mat(cs[c], .15, coat=1, bump=0), (1, 1, 1.18)); sph((x, y, z-.20), .022, mat(cs[c], .3)); tube([(x, y, z-.2), (x+.03, y, z-.5), (x, y, z-.8)], .004, crm)
# pendant over the table
cyl((0, 1.8, 2.55), .008, .7, gold); lathe((0, 1.8, 2.02), [(.04, .24), (.10, .22), (.34, .02), (.35, 0)], mat('#ffb52e', .35, coat=.6)); sph((0, 1.8, 2.06), .09, emit('#fff0c8', 9))
# table with cloth
with into('TB'):
    box((0, 1.8, .745), (3.5, .95, .03), fabric('#fff8ee', '#fbe8d4'), .01); V = [(-1.76+3.52*i/88, 1.315-.02*math.sin(i*.8), z) for z in (.75, .44) for i in range(89)]; V = [(x, y-(.02*math.sin(i*.8) if z < .5 else 0), z) for i, (x, y, z) in enumerate(V)]; mesh(V, [(i, i+1, 90+i, 89+i) for i in range(88)], fabric('#fff8ee', '#fbe8d4'), smooth=True); box((0, 1.31, .47), (3.52, .012, .035), fabric('#ff8a5a'), .002)
    for s in (-1, 1): mesh([(s*1.76, y, z) for z in (.75, .44) for y in (1.315, 2.28)], [(0, 1, 3, 2)], fabric('#fff8ee', '#fbe8d4')); [cyl((s*1.6, y, 0), .035, .74, wz, z0=True) for y in (1.42, 2.18)]
    box((0, 1.8, .763), (3.5, .30, .006), fabric('#ffc93f', '#ffb52e'), .001)
    def plate_(x, y):
        lathe((x, y, .762), [(0, 0), (.07, 0), (.125, .014), (.125, .018), (.07, .006), (0, .006)], crm); lathe((x, y, .768), [(.10, .004), (.118, .0125)], mat('#4fc0b8', .4)) if 0 else None
    [plate_(x, y) for x, y in ((-1.15, 2.08), (-.62, 2.10), (.62, 2.10), (1.15, 2.08), (-1.1, 1.50), (.55, 1.48), (1.15, 1.52), (-.5, 1.48), (-1.55, 1.8), (1.55, 1.8))]
    for i, (x, y) in enumerate(((-1.34, 1.98), (-.82, 1.96), (.82, 1.96), (1.34, 2.0), (-.85, 1.58), (.85, 1.6), (1.44, 1.60), (-1.42, 1.62))): lathe((x, y, .762), [(0, 0), (.032, 0), (.040, .11), (.036, .11), (.030, .01)], mat(('#ff8fa8', '#ffd25a', '#8fd0f4', '#a8e0b0')[i % 4], .1, coat=1))
# the cake in the middle: three tiers
with into('CK'):
    lathe((0, 1.62, .765), [(0, .05), (.05, .05), (.06, 0), (.10, 0)], crm); cyl((0, 1.62, .825), .24, .016, crm, bevel=.006)
    for r, z, h, c, c2 in ((.20, .833, .13, '#ff9fb8', '#fff3e4'), (.135, .963, .11, '#fff3e4', '#ff7f9f')):
        cyl((0, 1.62, z), r, h, mat(c, .55, coat=.3), z0=True, bevel=.02, n=48); cyl((0, 1.62, z+h-.012), r+.006, .02, mat(c2, .5, coat=.4), z0=True, bevel=.01, n=48)
        for k in range(int(r*120)): a = k*math.tau/int(r*120); sph((r*1.0*math.cos(a), 1.62+r*1.0*math.sin(a), z+h-.02-.018*(k % 2)), .016, mat(c2, .5, coat=.4), (1, 1, 1.5+.6*(k % 2)), n=2); sph((r*1.02*math.cos(a), 1.62+r*1.02*math.sin(a), z+.008), .014, mat(c2, .5, coat=.4), n=2)
    for k in range(7): a = k*math.tau/7+.3; cyl((.095*math.cos(a), 1.62+.095*math.sin(a), 1.073), .007, .085, mat(('#4f7ff0', '#ffc93f', '#4fc0b8')[k % 3], .5), z0=True, n=10, bevel=.001); sph((.105*math.cos(a+.45), 1.62+.105*math.sin(a+.45), 1.083), .018, mat('#ff3f5a', .25, coat=.8), n=2)
# chairs behind the table and at the ends
def chair(x, y, rz):
    with grab() as g: box((0, 0, .44), (.44, .42, .05), wx, .02); [cyl((a*.18, b*.17, 0), .02, .43, wz, z0=True) for a in (-1, 1) for b in (-1, 1)]; [cyl((a*.18, .19, .45), .02, .50, wz, z0=True) for a in (-1, 1)]; box((0, .19, .90), (.44, .035, .12), wx, .03); box((0, .19, .70), (.36, .025, .06), wx, .015)
    g.move((x, y, 0), rz)
with into('CH'): [chair(x, 2.68, 0) for x in (-1.15, -.58, 0, .58, 1.15)]; chair(-2.1, 1.8, 1.57); chair(2.1, 1.8, -1.57)
area((0, 1.8, 1.95), (0, 1.8, 0), '#ffd49a', 46, .7, .7, gloss=False); area((0, -2.6, 2.4), (0, 3, 1.0), '#ffe2c0', 165, 5, 1.8, gloss=False); area((0, 2.6, 2.8), (0, 3.9, .8), '#ffc890', 42, 6, .6, gloss=False); point((0, 1.5, 1.25), '#ffb060', 7, .05)
LOOK.update(exp=1.02, sat=1.15, haze=(60, '#ffcf9a', .12, .6), shadow=(.17, .08, .22), bloom=.26)
L = dict(dir=[-.15, -.95], tint=[1.06, .99, .90], shade=[.76, .60, .78], rim=[1, .80, .55], rim_side=1, ambient=.68)
mk = dict(seatN=(0, 2.62, .47), seatA=(-.58, 2.62, .47), seatB=(.58, 2.62, .47), seatC=(-1.15, 2.62, .47), seatE=(1.15, 2.62, .47), seatY=(2.0, 1.8, .47), seatZ=(-2.0, 1.8, .47), cake=(0, 1.62, 1.16))
cam('wide', (.1, -2.5, 1.52), (.05, 2.6, 1.12), 27, None, None, {'fg': ['TB', 'CK']}, L, mk, 'the whole table')
cam('mid', (0, -.35, 1.42), (0, 2.6, 1.14), 32, None, None, {'fg': ['TB', 'CK']}, L, mk, 'Nadia behind the cake')
cam('end', (1.15, -.15, 1.32), (1.75, 2.1, 1.08), 32, None, None, {'fg': ['TB']}, L, mk, 'you at the end')
cam('cu', (1.6, .25, 1.28), (1.75, 3.0, 1.22), 36, .9, 1.6, None, L, mk, 'single', lambda: [setattr(o, 'hide_render', True) for k in ('TB', 'CK', 'CH') for o in bpy.data.collections[k].objects])
go('dine')
