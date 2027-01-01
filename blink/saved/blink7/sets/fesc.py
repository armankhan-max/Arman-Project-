from lib_b import *
# fire escape on a brick house, sunday morning. wall y=0, platform y -1.5..0 at z=0, street far below, the streetlamp right outside
reset(); R = random.Random(8)
br = bricks('#d8694a', '#b84f3a', '#e8c4a4', rough=.75, bump=.5); iron = mat('#2f4a5c', .4, '#263c4c', ns=3, coat=.5); iron2 = mat('#3a5a6e', .4, coat=.5); cr = mat('#fff0da', .5, coat=.2); gold = metal('#e6b650', .25)
box((0, .15, 1.0), (22, .3, 12), br, 0)
# windows with warm rooms; the middle one is open to the loft
def win(x, z, open_=0):
    box((x, .0, z), (1.36, .12, 1.72), cr, .02); box((x, -.02, z-.93), (1.56, .3, .12), cr, .02); box((x, -.02, z+.95), (1.56, .24, .16), cr, .02)
    box((x, -.03, z), (1.14, .10, 1.50), mat('#7fb8dc', .08, '#5f98c4', ns=.6, coat=1) if not open_ else mat('#ffd9a0', .9), 0)
    if open_: box((x, -.085, z), (1.14, .01, 1.50), emit('#ffd49a', .75), 0); box((x-.18, -.088, z+.18), (.34, .01, .42), emit('#ff9f70', .8), 0); box((x-.18, -.090, z+.18), (.26, .01, .34), emit('#fff0d8', .9), 0); sph((x+.24, -.09, z+.10), .11, emit('#fff3c8', 2.2), (1, .1, .8)); box((x+.24, -.088, z-.25), (.02, .01, .6), emit('#a86a3a', .6), 0); [mesh([(x+s*(.57-.26*i/14), -.10+.02*math.sin(i*1.5), zz) for zz in (z+.74, z-.74) for i in range(15)], [(i, i+1, 16+i, 15+i) for i in range(14)], fabric('#fff6e8'), smooth=True) for s in (-1, 1)]
    else: box((x, -.10, z), (.05, .04, 1.5), cr, .005); box((x, -.10, z), (1.14, .04, .05), cr, .005)
win(-1.25, 1.25, 1); win(1.55, 1.25); win(-4.4, 1.25); win(4.7, 1.25); win(-1.25, 4.6); win(1.55, 4.6); win(-4.4, 4.6); win(4.7, 4.6); win(-4.4, -2.1); win(1.55, -2.1); win(-1.25, -2.1); win(4.7, -2.1)
# platform: slats + frame, rail as a front layer
def deck(z, x0, x1, n):
    with into(n):
        box(((x0+x1)/2, -.78, z-.05), (x1-x0, 1.5, .03), iron2, .005); [box((x0+.06+i*.13, -.78, z-.02), (.07, 1.46, .04), iron, .005) for i in range(int((x1-x0)/.13))]; box(((x0+x1)/2, -1.53, z-.05), (x1-x0+.1, .07, .14), iron, .01); [box((x, -.76, z-.05), (.07, 1.55, .14), iron, .01) for x in (x0, x1)]; [between((x, -1.45, z-.1), (x, -.02, z-1.0), .025, iron) for x in (x0+.2, x1-.2)]
def rail(z, x0, x1, n, nb=.17):
    with into(n):
        [box(((x0+x1)/2, -1.53, z+h), (x1-x0+.1, .05, .05), iron, .01) for h in (.92, .12)]; [cyl((x0+i*nb, -1.53, z+.12), .012, .80, iron, z0=True, n=10) for i in range(int((x1-x0)/nb)+1)]; [cyl((x, -1.53, z), .03, 1.0, iron, z0=True) for x in (x0, (x0+x1)/2, x1)]; [sph((x, -1.53, z+1.02), .05, gold) for x in (x0, (x0+x1)/2, x1)]
def srail(z, x, n):
    with into(n): [box((x, -.76, z+h), (.05, 1.5, .05), iron, .01) for h in (.92, .12)]; [cyl((x, -1.5+i*.17, z+.12), .012, .80, iron, z0=True, n=10) for i in range(9)]
deck(0, -2.6, 2.6, 'DK'); rail(0, -2.6, 2.6, 'RL'); srail(0, -2.6, 'DK'); srail(0, 2.6, 'DK'); deck(3.4, -2.6, 2.6, 'DK'); rail(3.4, -2.6, 2.6, 'DK')
# the ladder up to the next floor on the right
with into('DK'):
    for y in (-1.25, -.75): beamb((.85, y, 3.35), (2.45, y, .0), .05, .12, iron)
    [box((.85+1.6*(i+.5)/11, -1.0, 3.35-3.35*(i+.5)/11), (.20, .5, .03), iron2, .005) for i in range(11)]
# a wooden bench box to sit on, cushions, flower pots
with into('DK'):
    box((-.35, -.62, .17), (1.95, .48, .32), wood('#c98a4a', '#9a5e2c', 'x', planks=(1.95, .1)), .02); cushion((-.83, -.62, .37), (.84, .46, .12), fabric('#3fb8b0'), puff=.2, seed=1); cushion((.15, -.62, .37), (.84, .46, .12), fabric('#ffc93f', '#ffb02e'), puff=.2, seed=2)
    for x, c, k in ((-2.25, '#ff7a5a', 1), (-1.9, '#ffffff', 2)): lathe((x, -.35, 0), [(0, 0), (.10, 0), (.15, .24), (.13, .24), (0, .2)], mat(c, .4, coat=.5)); bush((x, -.35, .40), .2, k, '#7fc045', '#3f8a3a', leaf=.07, dens=500); [sph((x+.16*math.cos(j*2.1), -.45+.1*math.sin(j*2.1), .46+.04*(j % 3)), .035, mat(('#ff8fd0', '#ffd25a')[k-1], .5)) for j in range(7)]
# streetlamp: tall post from the street, lantern head right of the platform
with into('LMP'):
    cyl((3.75, -2.1, -7), .07, 9.2, iron, z0=True); tube([(3.75, -2.1, 2.1), (3.72, -2.1, 2.5), (3.45, -2.1, 2.68), (3.2, -2.1, 2.55)], .035, iron); lathe((3.2, -2.1, 2.08), [(.0, .50), (.05, .48), (.10, .40), (.26, .30), (.27, .26), (0, .26)], iron); lathe((3.2, -2.1, 2.04), [(0, 0), (.10, .02), (.16, .12), (.19, .29), (0, .30)], emit('#fff0b8', 3.2)); sph((3.2, -2.1, 2.62), .05, gold); cyl((3.75, -2.1, 2.0), .11, .1, gold, bevel=.02); tube([(3.75, -2.1, 1.7), (4.0, -2.1, 1.85), (4.05, -2.1, 2.1)], .02, iron)
# the other side of the street (seen past the lamp)
def house(x, y, w, h, c, c2, seed, s=1):
    r = random.Random(seed); box((x, y, -8+h/2), (w, 6, h), mat(c, .7, c2, ns=.4, world=True), .05); box((x, y+s*.1, -8+h+.15), (w+.3, 6.2, .3), cr, .03)
    for i in range(int(w/1.7)):
        for k in range(int(h/2.5)): X = x-w/2+(i+.5)*w/int(w/1.7); Z = -8+1.6+k*2.5; box((X, y+s*3.02, Z), (1.0, .08, 1.5), cr, .01); box((X, y+s*3.06, Z), (.82, .06, 1.32), emit('#ffe2a8', 1) if r.random() < .15 else mat('#8fd0f4', .1, '#6fb4e4', ns=.4, coat=1), 0)
with into('OPP'):
    for i, (x, w, h, c, c2) in enumerate(((-16, 9, 11, '#f2a98e', '#e08f78'), (-7, 8.6, 14, '#9fc8dc', '#86b2ca'), (1.5, 8, 10.5, '#f6d9a0', '#e8c484'), (10, 8.6, 13, '#b9a4e0', '#a08acc'), (19, 9, 11, '#a8d8c0', '#8cc4aa'))): house(x, -19, w, h, c, c2, i)
    tree((7.5, -9, -8), 8.5, 2.6, 3, '#8fc045', '#4f9a3a', dens=40); tree((-3.5, -10, -8), 7.4, 2.4, 5, '#9fca4a', '#5fa53a', dens=40)
box((0, -10, -8.1), (60, 20, .2), mat('#8a86a8', .8), 0)
with into('TRE'): tree((-5.2, -2.6, -7), 9.4, 2.0, 7, '#8fc045', '#4f9a3a', dens=60); tree((7.2, -2.4, -7), 8.2, 1.8, 9, '#a8cc4a', '#6fae3a', dens=60)
sun((-.55, -.62, .50), '#ffd9a0', 5.0, 1.2); area((0, -7, 5), (0, 0, 1), '#dfeaff', 420, 9, 6, gloss=False)
sky([(0, '#ffe9cc'), (.22, '#bfe4fa'), (1, '#5fa8ee')], 1.0, 1.2, clouds=('#ffffff', '#dfeafa', .44, 1.1))
LOOK.update(exp=.86, sat=1.15, haze=(70, '#ffe9cc', .22, .85), shadow=(.15, .10, .26), bloom=.18)
L = dict(dir=[-.5, -.85], tint=[1.05, 1.0, .94], shade=[.78, .68, .88], rim=[1, .92, .75], rim_side=-1, ambient=.72)
mk = dict(seatY=(.18, -.64, .40), seatP=(-.82, -.64, .40), stand=(-1.5, -.9, 0), lamp=(3.2, -2.1, 2.2))
cam('wide', (.9, -8.2, 1.4), (.75, 0, 1.05), 30, None, None, {'fg': ['RL']}, L, mk, 'the fire escape from the air')
cam('two', (-.2, -3.9, 1.12), (-.25, 0, .98), 32, None, None, {'fg': ['RL']}, L, mk, 'two on the bench')
cam('twoc', (-.25, -2.75, 1.12), (-.3, 0, 1.05), 32, None, None, None, L, mk, 'closer, inside the rail', lambda: [setattr(o, 'hide_render', True) for o in bpy.data.collections['RL'].objects])
cam('cu', (.05, -2.7, 1.25), (.12, 0, 1.15), 36, .9, 2.0, None, L, mk, 'single', lambda: [setattr(o, 'hide_render', True) for o in bpy.data.collections['RL'].objects])
cam('lamp', (1.0, -1.45, 1.05), (3.25, -2.15, 2.1), 30, None, None, None, dict(L, dir=[.5, -.8], rim_side=1), mk, 'up at the lamp', lambda: [setattr(o, 'hide_render', True) for o in bpy.data.collections['RL'].objects])
go('fesc')
