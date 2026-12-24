from lib_b import *
reset(); R = random.Random(5); NP = np.random.RandomState(3)
# sea at z=0, rock + lighthouse at (3.2, 22), little beach in front
def sea(t):
    v = t.pos(); n = t.noise(t.n('ShaderNodeVectorMath', {0: v, 1: (1, 2.6, 1)}, operation='MULTIPLY').outputs[0], .55, 5, .6); return dict(col=t.mix(n, '#1d3f78', '#3f7fae'), rough=.16, bump=n, bstr=.9, bdist=.25, coat=.3)
box((0, 160, -.05), (600, 330, .1), custom(sea), 0)
sand = mat('#d8b98a', .95, '#b8946a', ns=1.2, bump=.4, bs=30, world=True)
terrain(-30, 30, -8, 6.5, 90, 40, lambda x, y: .55-.10*max(0, y+1)-.02*abs(x)*.2+.05*math.sin(x*.8+y*1.3)-(.25*max(0, y-3.5)), sand)
rock = mat('#6a6478', .85, '#3f3a52', ns=1.4, na=.8, bump=.7, bs=14)
for k in range(26):
    a = R.random()*6.28; d = R.uniform(0, 3.6); r = R.uniform(.7, 1.9)*(1.2-d/6); sph((4.6+d*math.cos(a), 24+d*math.sin(a), .1+(.9-d*.2)), r, rock, (1.2, 1, .8), bump=.3, freq=1.2, seed=k)
for k in range(12): x = R.choice((-1, 1))*R.uniform(3, 12); sph((x, R.uniform(3.6, 6.5), 0), R.uniform(.2, .6), rock, (1.3, 1, .7), bump=.3, freq=1.4, seed=60+k)
LX, LY, LZ = 4.6, 24, 1.7; wh = mat('#fff0dc', .55, '#e2cdb4', ns=1.5, bump=.2); rd = mat('#e2503f', .5, '#b83a34', ns=1.5, bump=.2); dk = mat('#33304e', .5)
for i in range(6): z0, z1 = i*1.25, (i+1)*1.25; r0 = 1.25-.09*i; cyl((LX, LY, LZ+z0), r0, 1.25, (wh, rd)[i % 2], r2=r0-.09, z0=True, bevel=0, n=48)
cyl((LX, LY, LZ+7.5), 1.05, .14, dk, z0=True, bevel=.02); [between((LX+1.0*math.cos(a), LY+1.0*math.sin(a), LZ+7.6), (LX+1.0*math.cos(a), LY+1.0*math.sin(a), LZ+8.05), .02, dk, 8) for a in np.arange(16)*.3927]; tube([(LX+1.0*math.cos(a), LY+1.0*math.sin(a), LZ+8.05) for a in np.arange(24)*.2618], .025, dk, cyclic=True)
LAMP = cyl((LX, LY, LZ+7.65), .5, .95, emit('#ffd070', 22), z0=True, bevel=0); LAMP['nomist'] = 1
[between((LX+.56*math.cos(a), LY+.56*math.sin(a), LZ+7.6), (LX+.56*math.cos(a), LY+.56*math.sin(a), LZ+8.65), .025, dk, 8) for a in np.arange(8)*.785]
cyl((LX, LY, LZ+8.6), .74, .7, rd, r2=.08, z0=True, bevel=.02); sph((LX, LY, LZ+9.38), .1, dk)
box((LX-.02, LY-1.24, LZ+.7), (.55, .2, 1.1), wood('#8a4a2c', '#5f3020'), .03); [box((LX-.05, LY-1.2+.09*i*1.0, LZ+2.9+i*2.3), (.3, .12, .45), emit('#ffc060', 3), .02) for i in range(2)]
point((LX, LY-1.2, LZ+8.1), '#ffc868', 900, .3)
for k in range(5): cloud((-40+k*24+R.uniform(-5, 5), 150, 12+R.uniform(-3, 9)), 9+R.random()*5, k, '#8f86c8', .12, '#6a6ac8')
def night(): pass
sun((-.5, -.4, .75), '#8fa2ff', 1.5, 2); area((-4, -7, 5), (0, 1, .8), '#ffcf9a', 420, 4); 
sky([(0, '#6a6ac0'), (.12, '#4a4aa0'), (.35, '#2a2c78'), (1, '#10123f')], .75, 1., stars=1)
LOOK.update(exp=1.25, sat=1.15, haze=(140, '#6a68c0', .6, .8), bloom=.34, bth=.8)
L = dict(dir=[.55, -.8], tint=[.92, .88, 1.02], shade=[.46, .44, .78], rim=[1., .84, .5], rim_side=1, ambient=.5)
mk = dict(l=(-.75, 1.2, .3), r=(.35, 1.2, .3), m=(-.3, 1.2, .3))
ex = dict(m=mk['m'], **{k: v for k, v in mk.items() if k != 'm'}, lamp=(LX, LY, LZ+8.1))
cam('wide', (-1.2, -7., 1.9), (1.5, 24, 5.2), 30, None, None, None, L, ex, 'beach by night, lighthouse right')
cam('mid', (.1, -2.6, 1.45), (.9, 24, 3.6), 32, 3.2, 4., None, L, ex, 'people on the beach')
cam('far', (-7, 1, 2.6), (3.2, 24, 6.6), 38, None, None, None, L, ex, 'lighthouse alone')
go('phare')
