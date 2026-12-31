from lib_b import *
reset(); R = random.Random(8)
st = metal('#c4cad6', .25); dk = mat('#33304a', .5); cream = mat('#f6e3b6', .5, '#e6cc94', ns=1.2, coat=.3); yel = mat('#f2b134', .45, coat=.4); pole = mat('#ffcf4a', .25, coat=.6)
# side view: far wall at y=1.6, camera at y<0; x -4..4
box((0, .3, -.05), (9, 3.4, .1), mat('#5a5a72', .7, '#4a4a60', ns=30), 0); [box((x, .1, .004), (.03, 1.1, .008), mat('#7a7a92'), 0) for x in np.arange(-4, 4, .12)]
box((0, 1.7, .5), (9, .16, 1.0), cream, 0); box((0, 1.7, 2.3), (9, .16, .5), cream, 0); box((0, .3, 2.55), (9, 3.4, .1), mat('#fff3df', .6), .0); box((0, 1.58, .98), (9, .1, .06), st, .01)
for k in range(6): x = -3.75+k*1.5; box((x-.75, 1.68, 1.5), (.14, .16, 1.1), cream, .02); box((x, 1.62, 1.95), (1.36, .03, .04), st, .005)
box((0, 1.6, 2.13), (9, .05, .1), yel, .01)
def seat(x, k):
    c = fabric(('#2f8f8a', '#e2604a')[k % 2], ('#24716f', '#b8432f')[k % 2]); cushion((x, 1.15, .45), (.48, .85, .14), c, puff=.3); cushion((x-.24, 1.15, .82), (.13, .85, .72), c, rot=(0, -.12, 0), puff=.3); box((x, 1.15, .2), (.36, .7, .36), dk, .02); tube([(x-.27, .78, 1.0), (x-.29, .78, 1.24), (x-.29, 1.5, 1.24), (x-.27, 1.5, 1.0)], .018, st)
[seat(x, k) for k, x in enumerate((-3.5, -2.35, -1.2, 1.35, 2.5, 3.6))]
for x in (-1.9, .75, 2.9): between((x, .55, 0), (x, .55, 2.5), .022, pole)
between((-4.5, .55, 2.28), (4.5, .55, 2.28), .02, pole)
for k in range(9): x = -3.6+k*.85; tube([(x, .55, 2.27), (x, .55, 2.05)], .01, dk); tube([(x+.07*math.cos(a), .55, 1.97+.07*math.sin(a)) for a in np.linspace(0, 6.28, 12)], .012, yel)
[box((x, .3, 2.48), (1.1, .3, .04), emit('#fff0d0', 5), .01) for x in (-3, -1, 1, 3)]
# outside
box((0, 30, -1.2), (300, 50, .1), mat('#d8b070', .9), 0)
for k in range(12): x = -26+k*4.6; h = R.uniform(3, 7); box((x, 14+R.uniform(0, 6), h/2-1), (4.2, 4, h), mat(('#e8a05a', '#e2806a', '#f0c878', '#8fb8b0')[k % 4], .8, ns=.6), .05); [box((x-1.2+j*1.2, 11.9+R.uniform(0, .1), z), (.6, .1, .8), mat('#5a6a8a', .3), .01) for j in range(3) for z in (1, 2.8) if z < h-1.2]
[tree((-12+k*5.5, 8, -1.2), 5, 1.7, k, '#8ab545', '#4a7a35') for k in range(6)]
sun((-.5, .55, .6), '#ffdba0', 5, 1.); area((0, -2.2, 1.9), (0, 1, 1), '#fff0dc', 170, 5, 1.4); area((0, .3, 2.44), (0, .3, 0), '#fff0d8', 90, 7, .8, gloss=False)
sky([(0, '#ffeccb'), (.3, '#a8dcec'), (1, '#4f9fd8')], .9, 1.1)
LOOK.update(exp=.8, sat=1.12, wb=(1.03, 1., .95), haze=(60, '#ffeccb', .4, .8), shadow=(.16, .07, .18), bloom=.2)
L = dict(dir=[-.5, -.8], tint=[1.04, 1.01, .94], shade=[.70, .60, .76], rim=[1, .92, .7], rim_side=-1, ambient=.65)
cam('in', (0, -3.4, 1.32), (0, 1.4, 1.2), 25, 5, 3.7, None, L, dict(tum=(-.3, .2, 0), p1=(-2.6, .25, 0), p2=(-1.5, .3, 0), p3=(1.2, .3, 0), p4=(2.3, .25, 0)), 'bus interior from the side; travels to the right')
go('bus')
