from lib_b import *
reset(); R = random.Random(21)
st = metal('#8f96a8', .35); dk = mat('#33304a', .5); white = mat('#fff3df', .6); PC = ['#e2604a', '#f0b545', '#3fa39a', '#5b7fc4', '#8a68b8', '#e98fa0', '#7aa04a']
# sandy kabaddi ground y -6..14, boundary brick wall y=15, school building left/back
def sand(t):
    v = t.pos(); a = t.noise(v, .5, 3); b = t.noise(v, 40, 2); return dict(col=t.mix(a, '#e3ab6a', '#c9854a'), rough=.95, bump=b, bstr=.35)
box((0, 4, -.05), (90, 60, .1), custom(sand), 0)
ln = mat('#fff6e4', .9); [box((0, y, .004), (13, .09, .008), ln, 0) for y in (1.2, 11.2)]; [box((x, 6.2, .004), (.09, 10, .008), ln, 0) for x in (-6.5, 0, 6.5)]; [box((x, 6.2, .004), (.06, 10, .008), ln, 0) for x in (-3.8, 3.8)]
wallm = bricks('#c8603f', '#9a4030', '#d8b898'); box((3, 15.2, .8), (44, .35, 1.6), wallm, 0); box((3, 15.2, 1.64), (44, .5, .1), white, .02); [box((-18+k*4.4, 15.1, .95), (.6, .6, 1.9), wallm, 0) or box((-18+k*4.4, 15.1, 1.95), (.74, .74, .12), white, .02) for k in range(11)]
# school building behind the wall
bm = mat('#f6d99a', .85, '#e8c078', ns=.4, world=True)
box((-9, 27, 4.2), (26, 8, 8.4), bm, .05); box((-9, 26, 8.55), (27, 10.5, .4), mat('#c9604a', .7), .05); [box((-9, 22.9, z), (26.2, .25, .22), white, .02) for z in (2.9, 5.7)]
for k in range(8):
    for z in (1.6, 4.4, 7.2): x = -20+k*3.15; box((x, 22.95, z), (1.7, .16, 1.6), white, .02); box((x, 22.88, z), (1.5, .1, 1.4), mat('#4a86a8', .12, '#7fb8cc', ns=.8, coat=.8), 0); box((x, 22.8, z), (.07, .08, 1.4), white, 0); box((x, 22.6, z-.85), (1.9, .5, .1), mat('#c9604a'), .01)
box((9, 24, 2.2), (8, 5, 4.4), mat('#e58a5a', .85, '#cf7044', ns=.5, world=True), .05); box((9, 23.6, 4.5), (8.8, 6, .3), white, .03); box((9, 21.45, 1.3), (2., .1, 2.6), mat('#3f8f7d', .5), .02)
# water tank on the roof (planted for later)
cyl((-3, 25, 8.7), 1.5, 2.4, mat('#3a3a4e', .5), z0=True, bevel=.15); cyl((-3, 25, 11.1), 1.1, .25, mat('#2e2e40', .5), z0=True, bevel=.05)
for x, y, h, k in ((15, 18, 7, 1), (19, 14, 8, 2), (-15.5, 17, 7.5, 3), (13, 27, 9, 4), (-19, 12, 8, 5), (4, 30, 9, 6)): tree((x, y, 0), h, h*.36, k, '#7fae3f', '#3f7a35', leaf=.26, dens=34)
[bush((x, 14.6, 0), .55, i, '#7aae45', '#3f7a3a', leaf=.12, dens=120) for i, x in enumerate((-9, -7.4, 7.6, 10.5, 12))]
# bench + broom place + ropes of flags
box((-5.2, 13.6, .45), (2.6, .42, .07), wood(), .02); [box((-5.2+s*1.1, 13.6, .22), (.08, .4, .44), dk, .01) for s in (-1, 1)]
between((-9.5, 13.2, 0), (-9.5, 13.2, 4.4), .05, st); between((9.5, 13.2, 0), (9.5, 13.2, 4.4), .05, st)
for k in range(34):
    a = k/33; x = -9.5+19*a; z = 4.3-1.1*4*a*(1-a); prism([(-.17, 0), (.17, 0), (0, -.38)], .012, mat(PC[k % 7], .8), (x, 13.2, z), (1.57, 0, 0), 0)
tube([(-9.5+19*a, 13.2, 4.3-1.1*4*a*(1-a)) for a in np.linspace(0, 1, 22)], .012, dk)
DS = Vector((-.6, -.35, .6)).normalized(); sun(DS, '#ffdc9a', 5.4, 1.); area((-3, -9, 6), (0, 4, 1), '#ffe9cc', 420, 6)
[cloud((120*math.cos(a), 120*math.sin(a), 26+(i*9 % 24)), 15+(i*5 % 9), i, '#fff8ea', ecol='#ffeed8') for i, a in enumerate((.75, 1.05, 1.4, 1.75, 2.1, 2.45))]
sky([(0, '#fff0cf'), (.14, '#bfe6ea'), (.4, '#74bde6'), (1, '#4590d0')], .85, 1., DS)
LOOK.update(exp=.86, sat=1.14, wb=(1.04, 1., .93), haze=(110, '#ffeccb', .45, .9), shadow=(.16, .07, .18), bloom=.2)
L = dict(dir=[-.62, -.76], tint=[1.06, 1.01, .9], shade=[.71, .61, .74], rim=[1, .92, .68], rim_side=-1, ambient=.68)
cam('wide', (.2, -7.6, 2.5), (0, 8, 1.05), 27, None, None, None, L, dict(tum=(2.0, 3.2, 0), rhea=(-2.4, 3.2, 0), coach=(-.1, 4.6, 0), broom=(2.8, 4.4, 0)), 'kabaddi ground, whole')
cam('mid', (.1, -2.2, 1.42), (.05, 6, 1.32), 32, 3.2, 5.2, None, L, dict(tum=(1.0, 3.0, 0), rhea=(-1.0, 3.0, 0), coach=(0, 3.8, 0)), 'two people face to face')
cam('wall', (.8, 8.6, 1.5), (2.2, 15, 1.62), 45, None, None, None, L, dict(maa=(2.1, 16.1, 0)), 'over the wall: only the head of whoever stands behind'  )
CAMS['wall']['fg'] = {'fg': ['WALLFG']}
with into('WALLFG'): box((3, 15.2, .8), (44, .36, 1.6), wallm, 0); box((3, 15.2, 1.64), (44, .52, .1), white, .02)
cam('cu', (-.9, .4, 1.5), (1.4, 6.5, 1.44), 50, 1.0, 2.2, None, L, dict(tum=(-.05, 2.6, 0)), 'soft ground, for close ups')
go('yard')
