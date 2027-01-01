from lib_b import *
# inside a yellow school bus, long ago: looking across the aisle at the seats, windows behind
reset(); R = random.Random(6)
yel = mat('#ffc23d', .45, '#f0aa2a', ns=1, coat=.3, world=True); cr = mat('#fff0cf', .5, '#f4deb0', ns=1, coat=.2, world=True); gr = fabric('#3f9a6a', '#2f7f56'); dk = mat('#33304a', .5); st = metal('#d5d8e2', .25); rb = mat('#4a4668', .8, '#3f3b5c', ns=3)
box((0, 0, -.03), (9, 3, .06), rb, 0); [box((0, -1.2+k*.12, .004), (9, .03, .008), mat('#5a5678', .8), 0) for k in range(20)]
W0, W1 = .86, 1.66
with into('FG'):
    box((0, 1.05, W0/2), (9, .1, W0), yel, .01); box((0, .985, W0-.02), (9, .07, .06), st, .01); box((0, 1.05, (W1+2.2)/2), (9, .1, 2.2-W1), cr, .01); box((0, .985, W1+.03), (9, .06, .05), st, .01)
    for i in range(-3, 5):
        x = -.45+i*.90; box((x, 1.03, (W0+W1)/2), (.11, .12, W1-W0), cr, .015); [cyl((x+s*.03, .97, W0+.1), .012, .02, st, rot=(1.57, 0, 0)) for s in (-1, 1)]
        box((x+.45, 1.03, W0+(W1-W0)*.52), (.8, .05, .035), st, .006)
    mesh([(-4.5, 1.0, 2.2), (4.5, 1.0, 2.2), (4.5, .5, 2.42), (-4.5, .5, 2.42)], [(0, 1, 2, 3)], cr); mesh([(-4.5, .5, 2.42), (4.5, .5, 2.42), (4.5, -2, 2.46), (-4.5, -2, 2.46)], [(0, 1, 2, 3)], cr)
    for x in range(-4, 5): box((x*1.0, .1, 2.42), (.06, 1.6, .03), yel, .006)
    for x in (-1.9, .0, 1.9): box((x, .0, 2.40), (.5, .16, .04), emit('#fff6dc', 3), .01)
    tube([(-4.5, .78, 1.98), (4.5, .78, 1.98)], .014, st, smooth=False)
def seat(x):   # facing +x : backrest on the -x side
    box((x, .52, .36), (.46, .84, .15), gr, .05, seg=4); box((x-.25, .52, .68), (.12, .84, .66), gr, .05, seg=4, rot=(0, -.10, 0)); [between((x+a, .2, .3), (x+a, .2, 0), .018, st) for a in (-.18, .18)]; tube([(x-.31, .1, .3), (x-.33, .1, 1.0), (x-.33, .94, 1.0)], .016, st)
with into('FS'):
    for x in (-2.35, -1.45, -.55, .35, 1.25, 2.15): seat(x)
area((0, -1.6, 2.2), (0, .6, .9), '#fff0d0', 90, 6, 1, gloss=False); area((0, 2.2, 1.9), (0, 0, .7), '#fff2cf', 200, 6, 1.2, gloss=False); sun((-.35, .62, .55), '#ffe0a0', 4, 1); area((0, .2, 2.38), (0, .4, 0), '#ffe9c4', 50, 6, 1, gloss=False)
sky([(0, '#dff0ff'), (.4, '#a8d8f8'), (1, '#6fb8f0')], .8, 1.2)
LOOK.update(exp=.9, sat=1.05, haze=(30, '#ffe8b8', .30, .8), bloom=.2, shadow=(.20, .12, .18))
L = dict(dir=[-.3, -.9], tint=[1.06, 1.0, .88], shade=[.78, .66, .70], rim=[1, .95, .75], rim_side=-1, ambient=.72)
M = dict(a_seat=(-.55, .50, .46), b_seat=(.35, .50, .46), kid=(1.2, .5, .46))
cam('mid', (-.05, -2.0, 1.22), (-.05, .6, 1.10), 33, None, None, {'fg': ['FG'], 'fg2': ['FS']}, L, M, 'two kids over the backrest')
go('sbus')
