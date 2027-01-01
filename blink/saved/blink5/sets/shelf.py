from lib_b import *
# the bathroom shelf, empty: bottles are drawn live. Mint tiles, wooden shelf y .0..0.2, top z=1.20
reset(); R = random.Random(3)
tile = checker('#a8ded0', '#9ad4c6', .17, 'xz', rough=.12, coat=.9, grout='#e8fff6', dirt=.04); tr = mat('#2f8f86', .3, coat=.6); cream = mat('#ffe9cf', .7, '#f4d6b2', ns=1); wd = wood('#dcaa70', '#b27a48', 'x', coat=.5, rough=.3); wht = mat('#ffffff', .25, coat=.7, na=.05); gold = metal('#e6b650', .25); pk = mat('#ff8f7a', .4, coat=.5)
box((0, .26, .9), (4.4, .06, 1.9), tile, 0); box((0, .24, 1.88), (4.4, .09, .08), tr, .02); box((0, .27, 2.5), (4.4, .05, 1.2), cream, 0)
box((0, .10, 1.18), (1.78, .26, .045), wd, .012, seg=3); [(box((g*.66, .16, 1.10), (.035, .15, .12), gold, .01), box((g*.66, .215, 1.04), (.035, .02, .22), gold, .006)) for g in (-1, 1)]
# above: a round mirror edge; left: plant; right: tooth mug, rolled towels
tube([(-.1+.62*math.cos(a), .205, 2.32+.62*math.sin(a)) for a in np.linspace(0, math.tau, 40)[:-1]], .035, wd, True); cyl((-.1, .215, 2.32), .60, .015, mat('#cdeaf4', .08, coat=1), rot=(1.57, 0, 0), bevel=0)
lathe((-1.16, .02, 1.02), [(0, 0), (.10, 0), (.13, .17), (.115, .17), (0, .14)], pk); box((-1.16, .08, 1.0), (.34, .24, .035), wd, .01); bush((-1.16, .02, 1.29), .17, 5, '#6fbe5a', '#2f8a54', leaf=.06, dens=1300)
between((.98, .19, 1.45), (1.62, .19, 1.45), .012, gold); [cushion((1.30+(k-.5)*.02, .12, 1.18), (.46, .07, .58), fabric(('#ff9f8a', '#ffffff')[k], pattern=None), puff=.12, seed=k) for k in (0,)]; box((1.30, .078, 1.02), (.46, .012, .05), fabric('#ffffff'), 0)
# sink edge at the very bottom
box((0, -.10, .62), (2.6, .62, .06), mat('#fffaf4', .15, '#e6e2f0', ns=2, coat=.9), .02, seg=3); 
area((-1.3, -1.9, 2.5), (0, .2, 1.2), '#fff2d8', 62, 1.2, 1.2, gloss=False); area((1.5, -1.5, 1.6), (0, .2, 1.2), '#d8f4ff', 22, 1.5, 1.5, gloss=False); area((0, -.3, 2.9), (0, .1, 1.2), '#fff6e6', 18, 1.4, .5)
LOOK.update(exp=1.0, sat=1.14, bloom=.15)
L = dict(dir=[-.5, -.8], tint=[1.03, 1, .97], shade=[.72, .74, .86], rim=[1, 1, .9], rim_side=-1, ambient=.7)
cam('row', (-.06, -1.78, 1.46), (0, .12, 1.28), 31, None, None, None, L, dict(a=(-.74, .08, 1.203), b=(.74, .08, 1.203)), 'the shelf', None)
go('shelf')
