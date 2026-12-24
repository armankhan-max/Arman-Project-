from lib_b import *
reset(); R = random.Random(31); NP = np.random.RandomState(2)
# camera looks +y over the lake. shore at y<0, dock along +y from y=-1 to 9, water z=-.45
pl = wood('#b98a63', '#7d5a48', 'x', .8, .75, .7, 0); pl2 = wood('#a97c5c', '#6b4c42', 'x', .8, .8, .7, 0); post = wood('#8a664e', '#523a36', 'z', 1, .85, .8, 0); rope = mat('#d9bd8a', .95, bump=.8, bs=120)
y = -2.4
while y < 8.2:
    w = R.uniform(.135, .16); box((R.uniform(-.03, .03), y+w/2, -.02), (2.3+R.uniform(-.05, .06), w, .05), pl if R.random() < .6 else pl2, .008, rot=(R.uniform(-.012, .012), R.uniform(-.006, .006), R.uniform(-.012, .012))); y += w+.014
nail = mat('#4a4048', .5, metal=.6)
for s in (-1, 1): box((s*.95, 2.9, -.13), (.1, 10.6, .16), post, .01); [cyl((s*.95+R.uniform(-.02, .02), -2.3+k*.1665, .007), .009, .005, nail, bevel=0, n=8) for k in range(63)]
for k, yy in enumerate((-1.2, 1.2, 3.6, 6., 8.)):
    for s in (-1, 1):
        h = .62 if k in (1, 3) else (.85 if k == 4 else .35); cyl((s*1.22, yy, -2), .085, 2+h, post, z0=True, bevel=.015, n=18); cyl((s*1.22, yy, h), .09, .03, mat('#efe4d0', .8, bump=.4), z0=True, bevel=.01); [tube([(s*1.22+.1*math.cos(a+q*.6), yy+.1*math.sin(a+q*.6), h-.16+a*.006) for a in np.linspace(0, 18.8, 40)], .014, rope, res=2) for q in (0,)]
for s in (-1, 1): f = [(s*1.22, 6+2*t, .62-.12*0+.23*t-.28*4*t*(1-t)) for t in np.linspace(0, 1, 10)]; tube(f, .016, rope, res=2)
# water
def water(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]; q = t.vec(t.math('MULTIPLY', x, .55), t.math('MULTIPLY', y, 1.7), 0); a = t.noise(q, 1.2, 4, .5, .4); b = t.noise(q, 6, 3, .5); return dict(col='#1f5560', rough=.06, bump=t.math('ADD', a, t.math('MULTIPLY', b, .16)), bstr=.12, bdist=.09, coat=.0)
box((0, 100, -.5), (500, 230, .1), custom(water), 0)
# shore (near) + reeds, rocks
def sh(x, y): d = -y-1.2+.6*math.sin(x*.7)+.35*math.sin(x*1.9+1); return -.75+min(1.1, max(0, (d+1.2)*.42))+.05*mnoise.noise(Vector((x, y, 0)))
terrain(-22, 22, -9, 1.8, 88, 30, sh, mat('#6f9a48', .95, '#4a6f3c', ns=.9, na=.9, bump=.6, bs=20, world=True, bdist=.03))
with grab() as g: grasspatch(.9, 260, .26, .008, leafmat('#86a84e', '#4a7a40'), 1, .6)
g.hide(); scatter(g, -10, 11, -5, -1.2, .8, 1, lambda x, y: abs(x+.4) < 1.35, sh)
def reeds(cx, cy, n, r, seed):
    rs = random.Random(seed); lm = leafmat('#8fae52', '#4f7f48')
    for k in range(n):
        x, y = cx+rs.gauss(0, r), cy+rs.gauss(0, r*.6); h = rs.uniform(.7, 1.6); l = rs.uniform(-.25, .25); V = []; 
        for j in range(6): q = j/5; w = .013*(1-q*.95); V += [(x-w+l*q*q, y, -.6+h*q), (x+w+l*q*q, y, -.6+h*q)]
        mesh(V, [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(5)], lm, smooth=True)
        if k % 6 == 0: xx = x+.05; between((xx, y, -.6), (xx, y, h-.3), .005, lm, 6); cyl((xx, y, h-.22), .022, .17, mat('#7a4a30', .95, bump=.6, bs=90), bevel=.01, n=12)
reeds(-3.2, .4, 60, .6, 1); reeds(3.4, .9, 60, .7, 2); reeds(-6, 1.2, 70, 1., 3); reeds(7, 1.4, 60, 1., 4); reeds(-2.1, 3.4, 22, .3, 5)
for k in range(16): x = R.uniform(-9, 9); 
for k in range(26):
    x = R.choice((-1, 1))*R.uniform(1.7, 9); yy = R.uniform(-.8, 1.2); r = R.uniform(.12, .42); sph((x, yy, -.5), r, mat('#8f8f95', .85, '#63636f', ns=3, bump=.5, bs=30), (1.2, 1, .75), bump=.25, freq=1.3, seed=k)
# lily pads
lp = mat('#6f9f4a', .5, '#4a7a44', coat=.2)
for k in range(38):
    x, yy = R.choice((-1, 1))*R.uniform(1.7, 6), R.uniform(2, 9); r = R.uniform(.09, .2); n = 18; V = [(x, yy, -.443)]+[(x+r*math.cos(a), yy+r*math.sin(a), -.44) for a in np.linspace(.25, 6.03, n)]; mesh(V, [(0, i, i+1) for i in range(1, n)], lp)
    if k % 7 == 0: [sph((x+.03*math.cos(a), yy+.03*math.sin(a), -.4), .035, mat('#ffd9df', .6), (.5, .5, 1), (.6*math.sin(-a), .6*math.cos(a), 0), n=2) for a in np.arange(6)*1.05]
# rowing boat moored left
def boat(x, y, z, rz):
    with grab() as b:
        n = 22; V = []; F = []; hull = mat('#d8523f', .5, '#a83c34', speck=.5); inn = wood('#c98f5a', '#8f5a3c', 'x')
        for i in range(n):
            t = i/(n-1); xx = (t-.5)*3.2; w = .62*math.sin(math.pi*min(1, .1+t*.93))**.55*(1-.12*t); hh = .42+.16*abs(2*t-1)**3
            for a in np.linspace(-1, 1, 11): V.append((xx, w*a, -.12+(hh+.12)*abs(a)**2.4))
        F = [(i*11+j, i*11+j+1, (i+1)*11+j+1, (i+1)*11+j) for i in range(n-1) for j in range(10)]; o = mesh(V, F, [inn, hull], smooth=True); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .035; s.offset = 1; s.material_offset = 1; s.material_offset_rim = 0
        for s_ in (0, 10): tube([V[i*11+s_] for i in range(n)], .028, mat('#fff0d8', .5))
        for xx in (-.8, .15, .95): box((xx, 0, .26), (.24, 1.02, .035), inn, .008)
        for s_ in (-1, 1): between((-.7, s_*.35, .33), (1.2, s_*.25, .36), .018, inn); box((1.4, s_*.235, .365), (.42, .1, .018), inn, .008)
        mesh([(-1.52, .12*a, .1+.3*b_) for a in (-1, 1) for b_ in (0, 1)], [(0, 1, 3, 2)], hull)
    g_ = b.move((x, y, z), rz)
boat(-2.35, 5.4, -.46, 1.45); tube([(-1.22, 6., .45), (-1.6, 6.4, -.1), (-2.1, 6.8, -.05)], .012, rope)
# dock props
def bucket(x, y, c='#7f93a8'): lathe((x, y, .005), [(0, 0), (.11, 0), (.15, .26), (.16, .265), (.145, .25), (.12, .03), (0, .03)], metal(c, .4)); tube([(x-.15, y, .25), (x-.12, y-.06, .4), (x+.12, y-.06, .4), (x+.15, y, .25)], .006, nail)
bucket(.86, 3.0); [sph((.86+R.uniform(-.05, .05), 3+R.uniform(-.04, .04), .25), .05, mat('#a8c4cc', .25, '#6f8fa0', metal=.5), (.6, 1.6, .5), (.8, 0, k)) for k in range(3)]
box((-.88, 2.75, .12), (.42, .24, .2), mat('#3f8f7d', .45, coat=.3, speck=.6), .02); box((-.88, 2.75, .235), (.44, .26, .04), mat('#f0a92c', .45, coat=.3), .015); tube([(-.98, 2.75, .25), (-.96, 2.75, .31), (-.8, 2.75, .31), (-.78, 2.75, .25)], .01, nail)
cyl((-.92, 3.35, .0), .055, .24, mat('#d8523f', .35, coat=.4), z0=True); cyl((-.92, 3.35, .24), .045, .06, st_ := metal('#d5d8e2'), z0=True)
def lantern(x, y, z): cyl((x, y, z), .08, .03, nail, z0=True); cyl((x, y, z+.03), .06, .13, custom(lambda t: dict(col='#ffd28a', rough=.2, emit='#ffb24a', estr=5)), r2=.055, z0=True, bevel=.02); cyl((x, y, z+.16), .075, .05, nail, r2=.03, z0=True); tube([(x-.07, y, z+.1), (x-.05, y, z+.3), (x+.05, y, z+.3), (x+.07, y, z+.1)], .005, nail)
lantern(-1.22, 3.6, .38); point((-1.22, 3.45, .5), '#ffae50', 9, .05)
between((1.0, 4.3, .02), (1.45, 5.6, 1.5), .009, wood(axis='z')); tube([(1.45, 5.6, 1.5), (1.9, 7.6, .4), (2.1, 8.2, -.44)], .002, mat('#ffffff'), res=1)
cushion((.0, 6.9, .3), (.42, .4, .05), fabric('#3f8f7d'), puff=.1); [tube([(s*.2, 6.75, 0), (-s*.2, 7.05, .3)], .012, st_, smooth=False) for s in (-1, 1)]; [tube([(s*.21, 6.73, .3), (s*.21, 7.08, .3), (s*.2, 7.12, .62)], .012, st_, smooth=False) for s in (-1, 1)]; cushion((0, 7.12, .53), (.42, .03, .2), fabric('#3f8f7d'), puff=.1)
# far shores: pine silhouettes in layers
def pinemesh(seed, m):
    rs = np.random.RandomState(seed); V = []; F = []; n = 11
    for l in range(6):
        z = .16+l*.14; r = .2*(1-l/6.6); b = len(V)
        for i in range(n*2): a = math.pi*i/n; q = r*(1 if i % 2 else .62)*(1+.2*rs.rand()); V.append((q*math.cos(a), q*math.sin(a), z-.05*(i % 2)+.02*rs.rand()))
        V.append((0, 0, z+.24)); F += [(b+i, b+(i+1) % (2*n), b+2*n) for i in range(2*n)]
    return mesh(V, F, m, smooth=False)
pines = []
for i, c in enumerate(('#2f5f4a', '#3a6a52', '#4a7a5a')):
    with grab() as g: pinemesh(i, leafmat(c, dark(c, .6))); between((0, 0, 0), (0, 0, .3), .02, post, 6)
    g.hide(); pines.append(g)
def ridge(y0, zf, m, x0=-160, x1=160): terrain(x0, x1, y0, y0+60, 80, 10, lambda x, y: -.6+min(1, (y-y0)/22)*zf(x), m)
def rowp(y0, n, x0, x1, h0, h1, zf, seed):
    r = random.Random(seed)
    for k in range(n): x = r.uniform(x0, x1); d = r.uniform(0, 16); place(pines[k % 3], (x, y0+1+d, -.6+min(1, (d+1)/22)*zf(x)-.2), r.random()*6, r.uniform(h0, h1))
gm = mat('#5f8a58', .95, '#3f6a4a', ns=.1, world=True)
z1 = lambda x: 5+3*math.sin(x*.05+1)+2*math.sin(x*.11); ridge(52, z1, gm); rowp(52, 170, -62, 62, 6, 10.5, z1, 1)
z2 = lambda x: 24+10*math.sin(x*.03+2)+5*math.sin(x*.08); ridge(105, z2, gm, -220, 220); rowp(105, 200, -110, 110, 8, 13, z2, 2)
z3 = lambda x: 58+22*math.sin(x*.018+.6)+9*math.sin(x*.05+2); terrain(-400, 400, 190, 330, 90, 10, lambda x, y: -.6+min(1, (y-190)/90)*z3(x), mat('#6a80a0', .95, '#4f6488', ns=.03, world=True))
for s in (-1, 1):  # near side points
    zs = lambda x: 1.6; r = random.Random(s+5)
    terrain(s*14 if s > 0 else -46, 46 if s > 0 else -14, 12, 44, 20, 20, lambda x, y: -.9+1.9*max(0, 1-((abs(x)-34)/19)**2)*max(0, 1-((y-28)/15)**2), gm)
    for k in range(26): x = s*r.uniform(20, 44); yy = r.uniform(17, 38); place(pines[k % 3], (x, yy, .1), r.random()*6, r.uniform(5, 9))
# cabin w/ lit window at the far left point
with grab() as g:
    box((0, 0, 1.2), (4, 3, 2.4), wood('#a8683a', '#6f3f26', 'x', .4, planks=(6, .3)), .02); prism([(-2, 0), (2, 0), (0, 1.5)], 4.8, mat('#6a4a4a', .8), (-2.4, 0, 2.35), (math.pi/2, 0, math.pi/2), .02); box((-.9, -1.53, 1.3), (.9, .05, .8), emit('#ffbf5f', 5), 0); box((.9, -1.53, 1.), (.8, .06, 1.9), mat('#3f6a5a'), .01); box((1.2, .4, 3.7), (.5, .5, 1.2), bricks(), .02)
g.move((-17.5, 25, .35), .35)
# birds far away
for k in range(5): x, yy, z = -5+k*2.2+R.uniform(-.5, .5), 46, 13+R.uniform(-1, 1.2)+abs(k-2)*-.4; tube([(x-.55, yy, z+.18), (x-.2, yy, z+.22), (x, yy, z), (x+.2, yy, z+.22), (x+.55, yy, z+.18)], .035, mat('#3a3a58'), res=1)
# low mist sheets
def mist(t):
    pass
def mistmat(s, k):
    m, t = lib_new(); u = t.n('ShaderNodeTexCoord').outputs['Generated']; x, y_, z = t.xyz(u)[:3]; v = t.pos(); n = t.ramp(t.noise(t.n('ShaderNodeVectorMath', {0: v, 1: (k, 0, 0)}).outputs[0], .09, 5, .55), [(.35, 0.), (.75, 1.)])
    f = t.math('MULTIPLY', t.math('MULTIPLY', t.math('POWER', t.math('SUBTRACT', 1, z), 1.5), t.math('MINIMUM', t.math('MULTIPLY', z, 9), 1)), t.math('MULTIPLY', n, s)); f = t.math('MULTIPLY', f, t.n('ShaderNodeLightPath').outputs[0])
    a = t.n('ShaderNodeBsdfTransparent'); e = t.n('ShaderNodeEmission', {0: rgba('#ffe9de'), 1: 1.05}); q = t.n('ShaderNodeMixShader', {0: f, 1: a.outputs[0], 2: e.outputs[0]}); o = t.n('ShaderNodeOutputMaterial'); t.l.new(q.outputs[0], o.inputs[0]); return m
from lib_b import _new
lib_new = lambda: _new('mist_')
for k, (yy, h, s) in enumerate(((13, 1.3, .55), (24, 2.6, .7), (40, 4.5, .85), (50, 6.5, .9), (85, 16, .85))):
    W_ = yy*2.2; o = mesh([(-W_, yy, -.45), (W_, yy, -.45), (W_, yy, h), (-W_, yy, h)], [(0, 1, 2, 3)], mistmat(s, k*31)); o['nomist'] = 1; o.visible_shadow = False
# light
SD = Vector((.42, .86, .2)).normalized(); sun(SD, '#ffc98a', 4.2, 3); area((-5, -5, 5), (0, 3, .8), '#ffe3cf', 700, 5); area((6, 1, 4), (0, 3, .8), '#ffd2a0', 120, 4)
sky([(0, '#ffe0b8'), (.1, '#ffd0b0'), (.24, '#f4b8b4'), (.45, '#b5b8d8'), (1, '#7a9ad0')], .85, 1., SD, '#ffd9a0', .7, 30, ('#fff0dc', '#e8b0a8', .42, 1.3))
LOOK.update(exp=1.12, sat=1.16, haze=(120, '#ffd6cc', .7, 1.12), bloom=.2, bth=.95)
L = dict(dir=[.6, -.7], tint=[1.02, .96, .92], shade=[.66, .62, .8], rim=[1., .85, .6], rim_side=1, ambient=.7)
mk = dict(fisherman=(.42, 2.35, 0), you=(-.5, 2.2, 0))
cam('wide', (.95, -4.6, 1.75), (-.25, 8, .95), 28, None, None, None, L, dict(fisherman=(.35, 5.6, 0), you=(-.45, 5., 0), near=(-.2, 1.5, 0)), 'dock leading into misty lake')
cam('mid', (-.05, -.75, 1.34), (.0, 8, 1.16), 32, 3.2, 3.2, None, L, mk, 'two-shot on the dock; open space both sides for fish arms')
go('lake')
