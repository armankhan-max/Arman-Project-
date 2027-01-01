from lib_b import *
reset(); R = random.Random(41)
tealw = mat('#2c8f98', .7, '#1f6a7a', ns=.6, bump=.15, world=True); dkw = mat('#2f3150', .75, '#242542', ns=.7, world=True); org = mat('#ff8a2f', .4, coat=.4); wht = mat('#fff3e2', .35, na=.15, coat=.3); blk = mat('#26263a', .45, coat=.2); st = metal('#b4bac8', .25); wd = wood('#d9a262', '#a8693a', 'x'); wz = wood('#d9a262', '#a8693a', 'z')
# room x -6..6, y -4..8 ; reception counter y 0..0.6
def floor(t):
    v = t.pos(); x, y, z = t.xyz(v)[:3]; g = t.mix(t.ramp(t.noise(v, 45, 2), [(.6, 0.), (.68, 1.)]), '#4a4d66', '#8f93b0'); 
    br = t.n('ShaderNodeTexBrick', {'Vector': t.vec(x, y, 0), 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1), 'Mortar': (.5, .5, .5, 1), 'Scale': 1., 'Mortar Size': .003, 'Brick Width': 1.6, 'Row Height': .18}); pv = t.xyz(br.outputs[0])[0]; w = t.mix(t.noise(t.vec(t.math('ADD', x, t.math('MULTIPLY', pv, 9)), t.math('MULTIPLY', y, 14), 0), 1.4, 4), '#d9a262', '#a5663c'); w = t.mix(br.outputs[1], w, '#5a3626')
    b = t.math('GREATER_THAN', y, 2.3); return dict(col=t.mix(b, w, g), rough=t.mix(b, (.28, .28, .28), (.8, .8, .8)), bump=t.noise(v, 70, 2), bstr=.1, coat=.2)
box((0, 2, -.05), (12.4, 12.4, .1), custom(floor), 0)
box((0, 8.1, 1.7), (12.4, .2, 3.6), tealw, 0); box((-6.1, 2, 1.7), (.2, 12.4, 3.6), dkw, 0); box((6.1, 2, 1.7), (.2, 12.4, 3.6), tealw, 0); box((0, 2, 3.45), (12.4, 12.4, .1), mat('#20213a', .9), 0)
box((0, 7.97, .1), (12.2, .06, .2), blk, .005)
# big swoosh stripes on the back wall (orange) + mirror panels
for k in range(3): prism([(-6, 0), (6, 1.5), (6, 1.72), (-6, .22)], .01, mat(('#ff8a2f', '#fff3e2', '#ffc04a')[k], .6), (0, 7.98, 1.55+k*.34), (math.pi/2, 0, 0), 0)
mir = mat('#cfe0ea', .03, metal=1, na=.05, bump=0)
for k in range(4): box((-6+.03, 3.4+k*1.2, 1.55), (.04, 1.14, 2.2), mir, .006)
[box((-5.97, 5.2, z), (.05, 4.9, .05), emit('#ffb04a', 8), .005) for z in (.38, 2.72)]
# LED strips + tracks
for x in (-3.6, 0, 3.6): box((x, 3.6, 3.36), (.12, 8.2, .05), emit('#fff0d8', 9), .01)
for y in (2.6, 7.6): between((-6, y, 3.25), (6, y, 3.25), .05, blk, 12)
box((0, 7.9, 3.2), (12, .05, .06), emit('#ff9a3a', 10), 0)
# treadmills facing back wall / camera
def treadmill(x, y, rz=0):
    with grab() as g:
        box((0, 0, .1), (.8, 1.75, .16), blk, .04); box((0, .05, .19), (.5, 1.5, .02), mat('#3a3a4e', .9), .005); [box((s*.33, .05, .2), (.09, 1.6, .03), st, .008) for s in (-1, 1)]
        for s in (-1, 1): beamb((s*.35, .7, .15), (s*.35, .92, 1.25), .07, .05, st); tube([(s*.35, .88, 1.1), (s*.36, .5, 1.08), (s*.36, .25, 1.02)], .022, blk)
        box((0, .93, 1.32), (.82, .09, .42), blk, .05, rot=(-.3, 0, 0)); box((0, .865, 1.36), (.5, .02, .26), emit('#48d8e8', 3), .01, rot=(-.3, 0, 0)); box((0, 1.0, 1.32), (.5, .03, .25), org, .02, rot=(-.3, 0, 0)); [cyl((-.15+.15*k, .84, 1.18), .02, .02, emit(('#ff5a4a', '#ffc04a', '#6ae08a')[k], 3), rot=(1.2, 0, 0), n=12) for k in range(3)]
    g.move((x, y, 0), rz)
for k in range(4): treadmill(-3.9+k*1.35, 5.3, math.pi)
def bike(x, y, rz):
    with grab() as g:
        box((0, -.5, .05), (.5, .1, .08), blk, .02); box((0, .5, .05), (.5, .1, .08), blk, .02); beamb((0, -.5, .08), (0, .5, .08), .08, .06, st); cyl((0, .33, .42), .28, .07, org, rot=(0, 1.57, 0), bevel=.02); cyl((0, .33, .42), .2, .09, st, rot=(0, 1.57, 0)); beamb((0, -.25, .1), (0, -.35, .95), .06, .08, blk); beamb((0, .2, .3), (0, .42, 1.05), .06, .08, blk); cushion((0, -.37, .99), (.26, .3, .1), blk, puff=.3); tube([(-.24, .25, 1.18), (-.22, .45, 1.1), (.22, .45, 1.1), (.24, .25, 1.18)], .02, blk); box((0, .5, 1.2), (.24, .04, .16), emit('#48d8e8', 2.5), .01, rot=(-.4, 0, 0)); cyl((0, .02, .36), .1, .1, blk, rot=(0, 1.57, 0)); [box((s*.13, .02+s*.15, .36+s*.06), (.1, .1, .03), blk, .01) for s in (-1, 1)]
    g.move((x, y, 0), rz)
for k in range(3): bike(2.2+k*.95, 4.3, math.pi+.25)
# dumbbell rack on back wall right
def dumb(x, y, z, r, c):
    between((x, y-.1, z), (x, y+.1, z), .016, st); [cyl((x, y+s*.12, z), r, .09, mat(c, .4, coat=.3), rot=(1.57, 0, 0), n=6, bevel=.012) for s in (-1, 1)]
for j, z in enumerate((.45, .85, 1.25)):
    box((3.9, 7.5, z-.09), (3.2, .4, .04), blk, .01, rot=(.15, 0, 0))
    for k in range(9): dumb(2.5+k*.35, 7.5, z+.02, .055+.006*k+.0*j, ('#ff8a2f', '#48c8d8', '#ffc04a')[(k//3+j) % 3])
[box((3.9+s*1.6, 7.5, .65), (.06, .5, 1.3), blk, .01) for s in (-1, 1)]
# squat rack, barbell
for x in (-1.6, -.3): [beamb((x, y, 0), (x, y, 2.3), .07, .07, org) for y in (7.1, 7.6)]; beamb((x, 7.1, 2.28), (x, 7.6, 2.28), .07, .07, org)
beamb((-1.6, 7.6, 2.28), (-.3, 7.6, 2.28), .07, .07, org); between((-2., 7.02, 1.4), (.1, 7.02, 1.4), .016, st)
for s in (-1, 1): [cyl((-.95+s*(.92+q*.07), 7.02, 1.4), rr, .06, mat(c, .5), rot=(0, 1.57, 0), bevel=.012) for q, (rr, c) in enumerate(((.24, '#26263a'), (.2, '#e2503f'), (.14, '#ffc04a')))]
# yoga balls, mats rack, punch bag, plants, water cooler
for x, y, r, c in ((4.9, 6.2, .34, '#48c8d8'), (5.35, 5.55, .28, '#ff8a2f'), (4.4, 6.4, .24, '#e98fc0')): sph((x, y, r), r, mat(c, .35, coat=.3, na=.2))
between((-4.7, 7.2, 2.4), (-4.7, 7.2, 3.4), .012, st); cyl((-4.7, 7.2, 1.55), .2, 1.2, mat('#e2503f', .45, coat=.3), bevel=.05); [cyl((-4.7, 7.2, z), .205, .06, blk) for z in (1.15, 1.95)]
box((-5.35, 1.6, .5), (.36, .36, 1.), wht, .03); cyl((-5.35, 1.6, 1.0), .15, .42, custom(lambda t: dict(col='#8fd8f0', rough=.05, trans=.6, coat=.5)), z0=True, bevel=.05); box((-5.16, 1.6, .75), (.03, .2, .12), blk, .01)
def plant(x, y, s, seed):
    r = random.Random(seed); cyl((x, y, 0), .16*s, .36*s, wht, r2=.21*s, z0=True, bevel=.02); V = []; F = []
    for k in range(18):
        a = k*2.4; L = r.uniform(.6, 1.)*s; h = r.uniform(.6, 1.3)*s; b = len(V)
        for j in range(8): q = j/7; rr = L*.6*q; z = .3*s+h*math.sin(q*1.9); w = .1*s*math.sin(math.pi*min(1, max(0, q*1.15-.15))**.8)+.006; sx, sy = -math.sin(a)*w, math.cos(a)*w; V += [(x+rr*math.cos(a)-sx, y+rr*math.sin(a)-sy, z+.02), (x+rr*math.cos(a)+sx, y+rr*math.sin(a)+sy, z)]
        F += [(b+2*j, b+2*j+1, b+2*j+3, b+2*j+2) for j in range(7)]
    mesh(V, F, leafmat('#5fae5a', '#2f704a'), smooth=True)
plant(-3.4, 2.3, 1.15, 1); plant(5.4, 2., 1.3, 2); plant(1.2, 7.4, 1., 3)
# half wall with wood slats and pillar behind the desk at the side
for k in range(14): box((3.05+k*.13, 2.35, 1.7), (.06, .1, 3.4), wz, .006)
box((3.9, 2.42, .5), (1.95, .04, 1.), dkw, 0)
# towels shelf behind desk right
box((4.05, 2.1, 1.05), (1.5, .34, .04), wd, .01); box((4.05, 2.1, 1.6), (1.5, .34, .04), wd, .01)
for k in range(5): [cyl((3.5+k*.27, 2.08, 1.13+j*.13), .062, .3, fabric(('#fff3e2', '#ff9a4a', '#58c0c8')[(k+j) % 3]), rot=(1.57, 0, 0), bevel=.02) for j in range(2)]
for k in range(7): cyl((3.45+k*.2, 2.08, 1.62), .04, .2, mat(('#48c8d8', '#ff8a2f', '#e2503f', '#ffc04a')[k % 4], .3, coat=.5), z0=True, bevel=.02); cyl((3.45+k*.2, 2.08, 1.82), .025, .04, blk, z0=True)
# ---- counter FG
with into('FG'):
    n = 26; f = lambda a: (0, 0); 
    top = [(-2.2, .72), (-2.2, .15), (-2.0, -.08), (-1.6, -.18), (2.2, -.18), (2.6, -.08), (2.8, .15), (2.8, .72)]
    prism(top, .06, wht, (0, 0, 1.04), bevel=.02); prism([(x*.96+.0, y*.92+.04) for x, y in top], .98, mat('#2f3150', .5, '#242542', coat=.2), (0, 0, .06), bevel=.01); prism([(x*.94+.01, y*.9+.05) for x, y in top], .08, blk, bevel=0)
    for k in range(29): box((-1.62+k*.137, -.14, .55), (.075, .04, .9), wz, .008)
    box((.3, -.13, 1.015), (4.1, .03, .025), emit('#ffb04a', 9), .003); box((.3, -.13, .1), (4.1, .03, .025), emit('#ffb04a', 7), .003)
    # things on the counter
    [cyl((-1.55+j*.13, .3, 1.165+0), .06, .26, fabric(('#fff3e2', '#ff9a4a', '#58c0c8')[j]), rot=(1.57, 0, 0), bevel=.02) for j in range(3)]; [cyl((-1.485+j*.13, .3, 1.27), .06, .26, fabric(('#58c0c8', '#fff3e2')[j]), rot=(1.57, 0, 0), bevel=.02) for j in range(2)]
    lathe((2.1, .25, 1.1), [(0, 0), (.08, 0), (.17, .08), (.18, .1), (.16, .085), (0, .02)], mat('#48c8d8', .3, coat=.5)); [sph((2.1+.07*math.cos(k*2.1), .25+.07*math.sin(k*2.1), 1.17+.045*(k//3)), .048, mat(('#8fc04a', '#e2503f')[k % 2], .3, coat=.4)) for k in range(5)]
    cyl((1.62, .2, 1.1), .04, .1, blk, z0=True); [between((1.62, .2, 1.12), (1.62+.04*math.cos(k*2), .2+.03*math.sin(k*2), 1.29), .005, mat(('#ff8a2f', '#48c8d8', '#ffc04a')[k])) for k in range(3)]
    box((.3, .3, 1.115), (.3, .22, .02), blk, .006, rot=(0, 0, .1)); box((.3, .3, 1.127), (.22, .3, .004), wht, 0, rot=(0, 0, .1)); between((.38, .22, 1.135), (.5, .3, 1.135), .006, org)
    cyl((-1.05, .2, 1.1), .035, .02, blk, z0=True); 
# ---- lights
area((-3.5, -3, 3.1), (0, 1, 1.2), '#ffe6c8', 260, 2.6); area((0, 4.4, 3.2), (0, 4.4, 0), '#ffe9d0', 260, 8, 5, gloss=False); area((4.5, .5, 2.9), (0, 1, 1.2), '#58d0e8', 90, 2); area((0, 6.6, 3.2), (0, 8, 1.6), '#ff9a4a', 110, 10, .5); area((-5.6, 5.2, 2.7), (-2, 5, .8), '#ffb45a', 60, 4, .4); spot((.6, -.9, 3.3), (.4, .3, 1.0), '#ffd9a8', 160, 75, .8, .2); area((-5, 0, 1.8), (0, 1, 1.2), '#5a78ff', 60, 2.5)
sky([(0, '#30345a'), (1, '#30345a')], .5)
LOOK.update(exp=1.1, sat=1.15, haze=(35, '#ffb890', .3, .5), bloom=.24)
L = dict(dir=[-.6, -.8], tint=[1.05, .98, .92], shade=[.6, .52, .8], rim=[.45, .92, 1.], rim_side=1, ambient=.6)
mk = dict(gymguy=(.35, 1.15, 0), you=(-.62, -.62, 0))
cam('mid', (.7, -3.15, 1.62), (.12, 2., 1.3), 32, 4, 3.6, {'fg': ['FG']}, L, mk, 'GYMGUY behind counter (fg); YOU in front of it (draw after fg)')
cam('cu', (.72, -.85, 1.58), (.32, 1.2, 1.5), 45, .9, 2.0, None, L, dict(gymguy=mk['gymguy']), 'single on GYMGUY')
go('fit')
