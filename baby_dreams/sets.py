"""3D sets, rendered to plate + depth + camera json.  python sets.py OUT SET[:view,view] ... [--fast]"""
import bpy, sys, math, random, json, os
import numpy as np
from mathutils import Vector, noise
OUT = sys.argv[1]; TINY = '--tiny' in sys.argv; FAST = '--fast' in sys.argv or TINY; WANT = [a for a in sys.argv[2:] if not a.startswith('--')]
R = random.Random(4)
def col(h, k=1.):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple(((x / 12.92) if x < .04045 else ((x + .055) / 1.055) ** 2.4) * k for x in c) + (1,)
MATS = {}
def mat(c, rough=.75, kind=None, sc=4., c2=None, emit=0, bump=.0):
    key = (c, rough, kind, sc, c2, emit, bump)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new('m'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .25
    b.inputs['Base Color'].default_value = col(c)
    if emit: b.inputs['Emission Color'].default_value = col(c); b.inputs['Emission Strength'].default_value = emit
    if kind:
        tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'], mp.inputs[0]); c2 = c2 or c
        if kind == 'noise':
            t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = 6; f = t.outputs['Fac']; a, z = .38, .62
        elif kind == 'wood':
            mp.inputs['Scale'].default_value = (1, 9, 9); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = 5; t.inputs['Distortion'].default_value = .8; f = t.outputs['Fac']; a, z = .35, .65
        elif kind == 'stripe':
            t = n.new('ShaderNodeTexWave'); t.inputs['Scale'].default_value = sc; f = t.outputs['Fac']; a, z = .49, .51
        elif kind == 'stripez':
            t = n.new('ShaderNodeTexWave'); t.bands_direction = 'Z'; t.inputs['Scale'].default_value = sc; f = t.outputs['Fac']; a, z = .49, .51
        elif kind == 'check':
            t = n.new('ShaderNodeTexChecker'); t.inputs['Scale'].default_value = sc; f = t.outputs['Fac']; a, z = .49, .51
        elif kind in ('brick', 'tile', 'plank'):
            t = n.new('ShaderNodeTexBrick'); t.inputs['Scale'].default_value = sc; t.inputs['Mortar Size'].default_value = .012 if kind != 'tile' else .02; t.offset = .5 if kind != 'tile' else 0
            if kind == 'tile': t.inputs['Brick Width'].default_value = .5; t.inputs['Row Height'].default_value = .5
            if kind == 'plank': t.inputs['Brick Width'].default_value = 3; t.inputs['Row Height'].default_value = .3; t.inputs['Mortar Size'].default_value = .008
            t.inputs['Color1'].default_value = col(c); t.inputs['Color2'].default_value = col(c, .84); t.inputs['Mortar'].default_value = col(c2); f = None
        l.new(mp.outputs[0], t.inputs[0])
        if f:
            r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = a; r.color_ramp.elements[1].position = z; r.color_ramp.elements[0].color = col(c); r.color_ramp.elements[1].color = col(c2); l.new(f, r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
        if bump:
            bu = n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump; l.new(f or t.outputs['Fac'], bu.inputs['Height']); l.new(bu.outputs[0], b.inputs['Normal'])
    MATS[key] = m; return m
def fin(o, m, bev=0, sm=False):
    if m: o.data.materials.clear(); o.data.materials.append(m if not isinstance(m, str) else mat(m))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3
    if sm or bev: 
        for p in o.data.polygons: p.use_smooth = sm
    return o
def box(x, y, z, sx, sy, sz, m, bev=.02, rot=0, tilt=(0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + sz / 2), rotation=(tilt[0], tilt[1], rot)); o = bpy.context.object; o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); return fin(o, m, bev)
def cyl(x, y, z, r, h, m, r2=None, rot=(0, 0, 0), bev=0, v=32):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z + h / 2), rotation=rot); return fin(bpy.context.object, m, bev, sm=not bev)
def ball(x, y, z, r, m, s=(1, 1, 1), sub=4, disp=0, ns=1.5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=(x, y, z)); o = bpy.context.object; o.scale = s
    if disp:
        off = Vector((x * 3.1, y * 1.7, z))
        for v in o.data.vertices: v.co *= 1 + disp * noise.noise(v.co / r * ns + off) + disp * .5 * noise.noise(v.co / r * ns * 3 + off)
    return fin(o, m, sm=True)
def tree(x, y, h=5, c='#3E8E3A', c2='#7CC44A', s=1.):
    cyl(x, y, -.1, .2 * s, h * .55, mat('#6B4630', kind='wood', c2='#8A5E3E', sc=3), r2=.12 * s); m = mat(c, .9, 'noise', 3.5, c2, bump=.9)
    for i in range(6):
        a = i * 1.05 + x; rr = (.95 if i else 0) * s; ball(x + math.cos(a) * rr, y + math.sin(a) * rr, h * .62 + (i % 3) * .5 * s + (.6 * s if i == 0 else 0), (1.15 + .25 * (i % 2)) * s, m, disp=.28, ns=2.2, sub=5)
def bush(x, y, r=.6, c='#2F7D3A', c2='#5FB446'): ball(x, y, r * .55, r, mat(c, .9, 'noise', 6, c2, bump=.9), (1.2, 1, .85), disp=.25, ns=2.5, sub=5)
def plane(sx, sy, m, x=0, y=0, z=0, sub=0, amp=0, ns=.05, flat=8):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=max(2, sub), y_subdivisions=max(2, sub), size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (sx, sy, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if amp:
        for v in o.data.vertices:
            d = max(0, math.hypot(v.co.x, v.co.y) - flat); v.co.z = amp * min(1, d / 40) * (noise.noise(Vector((v.co.x * ns, v.co.y * ns, 3))) + .35)
    return fin(o, m, sm=True)
def grass(cx, cy, rx, ry, n, c=('#3FA535', '#6CCB3F'), h=.09, holes=()):
    """instanced tufts"""
    if FAST: n //= 6
    tufts = []
    for k in range(4):
        vs, fs = [], []
        for i in range(12):
            a = R.uniform(0, 6.28); r = R.uniform(0, .05); x, y = r * math.cos(a), r * math.sin(a); w = .0055; H = h * R.uniform(.6, 1.25); b = R.uniform(.01, .05); b2 = R.uniform(0, 6.28); i0 = len(vs)
            dx, dy = math.cos(b2) * b, math.sin(b2) * b; px, py = -math.sin(b2) * w, math.cos(b2) * w
            vs += [(x - px, y - py, 0), (x + px, y + py, 0), (x + px * .8 + dx * .4, y + py * .8 + dy * .4, H * .6), (x - px * .8 + dx * .4, y - py * .8 + dy * .4, H * .6), (x + dx, y + dy, H)]; fs += [(i0, i0 + 1, i0 + 2, i0 + 3), (i0 + 3, i0 + 2, i0 + 4)]
        me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], fs); m = mat(c[0], .6, 'noise', .9, c[1]); me.materials.append(m); o = bpy.data.objects.new('tuft', me); bpy.context.collection.objects.link(o); o.location = (0, 0, -50); tufts.append(o)
    for k in range(4):
        vs, fs = [], []
        for i in range(n // 4):
            x, y = cx + R.uniform(-rx, rx), cy + R.uniform(-ry, ry)
            if any(a < x < b and c_ < y < d for a, b, c_, d in holes): continue
            a = R.uniform(0, 6.28); s = R.uniform(.8, 1.5) * .95; i0 = len(vs)
            vs += [(x + s * math.cos(a + q * 2.094), y + s * math.sin(a + q * 2.094), 0) for q in range(3)]; fs.append((i0, i0 + 1, i0 + 2))
        me = bpy.data.meshes.new('g'); me.from_pydata(vs, [], fs); e = bpy.data.objects.new('g', me); bpy.context.collection.objects.link(e); e.instance_type = 'FACES'; e.use_instance_faces_scale = True; e.show_instancer_for_render = False; tufts[k].parent = e; tufts[k].location = (0, 0, 0)
def flowers(n, x0, x1, y0, y1):
    for i in range(n):
        x, y = R.uniform(x0, x1), R.uniform(y0, y1); c = R.choice(['#FFFFFF', '#FFD23F', '#FF7FA8', '#B48CFF']); ball(x, y, .1, .028, mat(c), (1, 1, .5), sub=2)
def house(x, y, w, d, h, wall='#F2D6A8', roof='#C4533A', rot=0):
    e = bpy.data.objects.new('h', None); bpy.context.collection.objects.link(e); obs = [box(0, 0, 0, w, d, h, mat(wall, kind='noise', sc=2, c2=wall, bump=.1))]
    me = bpy.data.meshes.new('r'); a, b = w / 2 + .3, d / 2 + .3; H = h + w * .38; me.from_pydata([(-a, -b, h), (a, -b, h), (0, -b, H), (-a, b, h), (a, b, h), (0, b, H)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]); o = bpy.data.objects.new('r', me); bpy.context.collection.objects.link(o); obs.append(fin(o, mat(roof, kind='brick', sc=2.2, c2='#7A2E22')))
    for i in range(2):
        for k in range(max(1, int(h // 2.6))): obs += [box((i - .5) * w * .5, -d / 2 - .02, 1 + k * 2.5, .95, .1, 1.2, '#FFFFFF'), box((i - .5) * w * .5, -d / 2 - .06, 1.08 + k * 2.5, .78, .1, 1.04, mat('#9CCBEA', .15))]
    for q in obs: q.parent = e
    e.location = (x, y, 0); e.rotation_euler[2] = rot
def bunting(a, b, n=14, sag=.7):
    cs = ['#F04F4F', '#FFD23F', '#3FA9F5', '#7ED957', '#FF8FC0']
    vs = []
    for i in range(n + 1):
        u = i / n; p = Vector(a).lerp(Vector(b), u); p.z -= sag * 4 * u * (1 - u); vs.append(p)
        if i < n:
            q = Vector(a).lerp(Vector(b), (i + .8) / n); q.z -= sag * 4 * (i + .8) / n * (1 - (i + .8) / n); me = bpy.data.meshes.new('f'); mid = (p + q) / 2; me.from_pydata([p, q, (mid.x, mid.y + .02, mid.z - .42)], [], [(0, 1, 2)]); o = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(o); fin(o, cs[i % 5])
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .015; s = cu.splines.new('POLY'); s.points.add(n)
    for i, p in enumerate(vs): s.points[i].co = (*p, 1)
    o = bpy.data.objects.new('c', cu); bpy.context.collection.objects.link(o); cu.materials.append(mat('#FFFFFF'))
def stall(x, y, c='#E8453C', rot=0):
    n0 = set(bpy.data.objects); box(0, 0, 0, 2.6, .8, .95, mat(c, kind='stripe', sc=1.2, c2='#FFF4E2')); box(0, 0, .95, 2.8, 1., .07, mat('#B57A47', kind='wood', c2='#D59B62'))
    for sx in (-1.25, 1.25): cyl(sx, -.4, 0, .04, 2.5, '#FFFFFF'); cyl(sx, .7, 0, .04, 2.7, '#FFFFFF')
    box(0, .1, 2.45, 3., 1.7, .1, mat(c, kind='stripe', sc=1.2, c2='#FFF4E2'), tilt=(-.18, 0))
    for i in range(6): ball(-1 + i * .4, 0, 1.1, .1, R.choice(['#FFD23F', '#FF7F50', '#7ED957', '#E8453C']), sub=3)
    e = bpy.data.objects.new('s', None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects) - n0 - {e}: o.parent = e
    e.location = (x, y, 0); e.rotation_euler[2] = rot
def fence(x0, y0, x1, y1, h=1.4, c='#E9D9BC'):
    L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0); n = int(L / .22); m = mat(c, kind='wood', c2='#CDB78F', sc=2)
    for i in range(n): u = i / n; box(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, 0, .17, .04, h + .04 * math.sin(i * 7), m, .01, rot=a)
    for z in (.35, h - .3): box((x0 + x1) / 2, (y0 + y1) / 2, z, L, .05, .1, m, .01, rot=a)
def cloud(x, y, z, s=1.):
    m = mat('#FFFFFF', 1, emit=.25)
    for i in range(7): ball(x + (i - 3) * .75 * s + R.uniform(-.2, .2), y + R.uniform(-.4, .4) * s, z + (1.2 - abs(i - 3) * .38) * s * .5, (1.25 - abs(i - 3) * .22) * s, m, (1, 1, .8), sub=3)
def world(top, hor, st=1., stars=False):
    w = bpy.context.scene.world; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; n.clear(); g = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); b = n.new('ShaderNodeBackground'); o = n.new('ShaderNodeOutputWorld')
    l.new(g.outputs['Generated'], s.inputs[0]); l.new(s.outputs['Z'], r.inputs[0]); r.color_ramp.elements[0].position = 0; r.color_ramp.elements[1].position = .55; r.color_ramp.elements[0].color = col(hor); r.color_ramp.elements[1].color = col(top); b.inputs[1].default_value = st; l.new(b.outputs[0], o.inputs[0])
    if stars:
        t = n.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value = 90; q = n.new('ShaderNodeValToRGB'); q.color_ramp.elements[0].position = .0; q.color_ramp.elements[1].position = .07; q.color_ramp.elements[0].color = (4, 4, 4.5, 1); q.color_ramp.elements[1].color = (0, 0, 0, 1); l.new(g.outputs['Generated'], t.inputs[0]); l.new(t.outputs['Distance'], q.inputs[0]); a = n.new('ShaderNodeMixRGB'); a.blend_type = 'ADD'; a.inputs[0].default_value = 1; l.new(r.outputs[0], a.inputs[1]); l.new(q.outputs[0], a.inputs[2]); l.new(a.outputs[0], b.inputs[0])
    else: l.new(r.outputs[0], b.inputs[0])
def sun(e=4, rot=(50, 0, -40), c='#FFE9C4', ang=1.2):
    d = bpy.data.lights.new('s', 'SUN'); d.energy = e; d.color = col(c)[:3]; d.angle = math.radians(ang); o = bpy.data.objects.new('s', d); o.rotation_euler = [math.radians(a) for a in rot]; bpy.context.collection.objects.link(o)
def area(x, y, z, e, size=1., c='#FFD9A0', to=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = e; d.size = size; d.color = col(c)[:3]; o = bpy.data.objects.new('a', d); o.location = (x, y, z); o.rotation_euler = (Vector(to or (x, y, 0)) - Vector((x, y, z))).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; bpy.context.collection.objects.link(o)
def lamp(x, y, z, e, c='#FFC46B', r=.12):
    d = bpy.data.lights.new('p', 'POINT'); d.energy = e; d.color = col(c)[:3]; d.shadow_soft_size = r; o = bpy.data.objects.new('p', d); o.location = (x, y, z); bpy.context.collection.objects.link(o)
VIEWS = {}
def view(name, loc, to, lens=30): VIEWS[name] = (loc, to, lens)
DAY = ('#2C86EE', '#BFE6FF'); NIGHT = ('#070B33', '#1B2A78')
def room(w, d, h, wall, floor, back=True, left=True, right=True, wains=None, ceil=True):
    if ceil: box(0, d / 2, h, w + .4, d + .4, .1, '#F3ECE4', 0)
    box(0, d / 2, -.1, w + .4, d + .4, .1, floor, 0); W = []
    if back: box(0, d + .05, 0, w + .2, .1, h, wall, 0)
    if left: box(-w / 2 - .05, d / 2, 0, .1, d, h, wall, 0)
    if right: box(w / 2 + .05, d / 2, 0, .1, d, h, wall, 0)
    for (x, y, sx, sy) in ((0, d - .03, w, .06), (-w / 2 + .03, d / 2, .06, d), (w / 2 - .03, d / 2, .06, d)):
        box(x, y, 0, sx, sy, .16, '#F5EEDF', .01)
        if wains: box(x, y, 0, sx if sx > .1 else .03, sy if sy > .1 else .03, 1., wains, 0); box(x, y, 1., sx, sy, .07, '#F5EEDF', .01)
def window(x, y, z, w, h, glow='#BFE6FF', e=1.2, side=0):
    if side == 0: box(x, y, z, w + .2, .1, h + .2, '#FFFFFF'); box(x, y - .04, z + .1, w, .06, h, mat(glow, emit=e), 0); box(x, y - .08, z + .1, .06, .05, h, '#FFFFFF'); box(x, y - .08, z + .1 + h / 2, w, .05, .06, '#FFFFFF'); box(x, y - .12, z - .02, w + .4, .22, .07, '#FFFFFF')
    else: box(x, y, z, .1, w + .2, h + .2, '#FFFFFF'); box(x - .04 * side, y, z + .1, .06, w, h, mat(glow, emit=e), 0); box(x - .08 * side, y, z + .1, .05, .06, h, '#FFFFFF'); box(x - .08 * side, y, z + .1 + h / 2, .05, w, .06, '#FFFFFF')
def picture(x, y, z, w, h, c, c2):
    box(x, y, z, w, .05, h, '#7A4B2C'); box(x, y - .02, z + .05, w - .1, .05, h - .1, c, 0); ball(x - w * .1, y - .05, z + h * .5, h * .2, c2, (1, .08, 1), sub=3)
def books(x, y, z, w, n=12):
    u = x - w / 2
    while u < x + w / 2 - .06: t = R.uniform(.035, .075); box(u + t / 2, y, z, t * .92, .2, R.uniform(.2, .32), R.choice(['#D94F4F', '#3E77C9', '#F0B83C', '#4FA36B', '#8A5FC2', '#EFE6D5', '#2F9D9B']), .005); u += t
def bed(x, y, w, l, c, c2, pillow=1, rot=0):
    box(x, y, 0, w + .1, l + .1, .3, mat('#8B5A38', kind='wood', c2='#A87148')); box(x, y, .3, w, l, .22, '#F5F0F8', .08); box(x, y - l * .13, .4, w + .06, l * .74, .2, mat(c, .9, 'check' if c2 != c else 'noise', 3, c2), .09); box(x, y + l / 2 + .05, 0, w + .15, .1, 1.05, mat('#8B5A38', kind='wood', c2='#A87148'), .04)
    for i in range(pillow): box(x + (i - (pillow - 1) / 2) * w * .48, y + l * .36, .5, w * (.44 if pillow > 1 else .7), .42, .16, '#FFFFFF', .07)
# ------------------------------------------------------------------ sets
def s_park():
    world(*DAY, 1.); sun(4.2, (48, 6, -38)); g = mat('#3C9B33', .9, 'noise', .5, '#63BF3C'); plane(260, 260, g, sub=140, amp=9, flat=38)
    grass(0, 7, 12, 11, 60000); grass(0, 24, 22, 12, 26000, h=.12); flowers(130, -11, 11, 1, 17)
    for x, y, h, s in ((-13, 20, 6, 1.5), (-17, 27, 7, 1.8), (12, 25, 6.5, 1.6), (18, 21, 6, 1.5), (-24, 18, 7, 1.7), (25, 30, 7, 1.8), (3, 40, 7, 1.8), (-8, 42, 7, 1.7), (-34, 38, 8, 2), (36, 44, 8, 2), (-14, -16, 6, 1.5), (13, -18, 6, 1.6), (0, -30, 7, 1.8), (22, -8, 6, 1.5), (-22, -6, 6, 1.5)): tree(x, y, h, s=s)
    for i, (x, y, r) in enumerate(((-8.5, 19, .15), (-4.4, 21, .05), (6.6, 20, -.2), (10.5, 17, -.45), (-11.5, 15, .5), (-9, -14, 3.3), (-4, -16, 3.1), (5, -15, 2.9), (9.5, -12, 2.6))): stall(x, y, ['#E8453C', '#3E8FE0', '#F0A92E', '#8A5FC2', '#2FA58B'][i % 5], r)
    for a, b in (((-10, 14, 4.8), (10, 14, 4.8)), ((-10, -10, 4.8), (10, -10, 4.8))): bunting(a, b, 24, 1.)
    for x, y in ((-10, 14), (10, 14), (-10, -10), (10, -10)): cyl(x, y, 0, .07, 4.7, mat('#FFFFFF', kind='stripez', sc=1.4, c2='#E8453C'))
    for i in range(9): house(-40 + i * 10 + R.uniform(-2, 2), 62 + R.uniform(-5, 5), 6, 6, R.choice([5, 6.5, 8]), R.choice(['#F2D6A8', '#F3B8A0', '#EFE6D5', '#BFD9E8']), R.choice(['#C4533A', '#A8453A', '#6A5A8C']), R.uniform(-.3, .3))
    # bouncy castle on the right hand side
    m1, m2 = mat('#FF5A6E', .35), mat('#FFC93C', .35); box(30, 6, 0, 7, 6, .8, m1, .35); box(30, 8.7, .8, 7, .7, 2.4, m2, .3)
    for x, y in ((26.8, 3.4), (33.2, 3.4), (26.8, 8.7), (33.2, 8.7)): cyl(x, y, .4, .6, 3.4, mat('#4F8CFF', .35), bev=.15); cyl(x, y, 3.8, .85, 1.3, m1, r2=.05)
    for x in (26.8, 33.2): box(x, 6, .8, .5, 5, 1.2, m2, .2)
    # lake
    cyl(-46, 12, -.02, 15, .12, mat('#2E9BD6', .06), v=96); cyl(-46, 12, -.04, 15.8, .1, mat('#E5D29A'), v=96)
    for i in range(7): cloud(-60 + i * 20 + R.uniform(-5, 5), 95 + R.uniform(-10, 20), 30 + R.uniform(-6, 12), R.uniform(2.6, 4.6)); cloud(-60 + i * 20, -90, 30 + R.uniform(-6, 12), R.uniform(2.6, 4.4))
    grass(30, 0, 9, 4, 22000)
    view('wide', (0, -1.6, 1.75), (0, 12, 1.35), 28); view('rev', (0, 8.5, 1.7), (0, -12, 1.4), 28); view('low', (1.5, 0, .32), (-.5, 12, 1.5), 24); view('side', (-9, 4, 1.6), (12, 13, 1.6), 28)
    view('air', (4, -20, 26), (0, 14, 0), 24); view('top', (0, 5, 24), (0, 7.5, 0), 26); view('castle', (30, -5.5, 1.7), (30, 6, 1.7), 26); view('lake', (-30, -9, 12), (-48, 16, 0), 26); view('up', (0, 0, .5), (0, 12, 9), 22)
def garden(night):
    if night: world(*NIGHT, .85); sun(.7, (40, 10, 30), '#8FA8FF', 4)
    else: world(*DAY, 1.); sun(4.2, (46, -8, 35)); area(0, 6, 9, 900, 8, '#FFF1D9', (0, -7, 2))
    g = mat('#3C9B33', .9, 'noise', .5, '#63BF3C'); plane(200, 200, g, sub=60); grass(0, 6, 11, 9, 60000, holes=((3.6, 6.5, 8.6, 11.4),)); grass(0, -8, 11, 6, 22000); flowers(110, -9, 9, 0, 14)
    # shed at (5,10)
    w = mat('#2F7A57', kind='wood', c2='#3F946B', sc=2.5); box(5, 10, 0, 2.7, 2.4, 2.15, w)
    for i in range(12): box(3.75 + i * .228, 8.76, .02, .205, .06, 2.1, w, .012)
    me = bpy.data.meshes.new('r'); a, b, h = 1.6, 1.45, 2.1; me.from_pydata([(-a, -b, h), (a, -b, h), (0, -b, 3.1), (-a, b, h), (a, b, h), (0, b, 3.1)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]); o = bpy.data.objects.new('r', me); o.location = (5, 10, 0); bpy.context.collection.objects.link(o); fin(o, mat('#8A4A3A', kind='brick', sc=3, c2='#54281F'))
    d = mat('#24634A', kind='wood', c2='#317A5C', sc=2.5)
    for i in range(5): box(4.62 + i * .19, 8.68, .05 if i else .42, .175, .06, 1.75 if i else 1.38, d, .012)
    box(5, 8.63, .5, .95, .04, .12, d); box(5, 8.63, 1.45, .95, .04, .12, d); box(5.38, 8.58, .98, .1, .05, .16, mat('#C9A23A', .3)); box(4.62, 8.72, .04, .17, .05, .38, '#0A0716', 0)
    window(3.98, 8.72, 1.1, .34, .42, '#3A4A78' if night else '#7FA8C8', .3)
    fence(-11, 14, 11, 14); 
    for x, y, h_, s in ((-8, 11.5, 5, 1.4), (9.5, 12.5, 5, 1.3), (-14, 18, 7, 1.8), (0, 20, 7, 1.8), (7, 21, 7, 1.8), (15, 17, 7, 1.7), (-7, 24, 8, 2)): tree(x, y, h_, s=s)
    for x in (-10, -6.2, -4.4, 1.2, 2.4, 7.8, 9.6): bush(x, 13.2, .7)
    # house at the back side (y<0)
    hw = mat('#F3E2C0', kind='noise', sc=2, c2='#EBD5AC', bump=.1); box(0, -9, 0, 11, 5, 5.4, hw); box(0, -9, 5.4, 11.8, 5.8, .3, '#B3503A'); box(0, -6.47, 0, 1.15, .12, 2.15, '#FFFFFF'); box(0, -6.42, .02, .98, .1, 2.05, mat('#3E77C9')); cyl(.36, -6.33, 1., .05, .08, mat('#F2C53D', .3)); box(0, -6.36, .1, .36, .03, .4, '#2A1B3D', .02); box(0, -5.7, 0, 2, 1.4, .08, mat('#C9BBA8', kind='tile', sc=2, c2='#948672'))
    for x in (-3.4, 3.4): window2(x, -6.45, 1., 1.5, 1.2, '#FFC873' if night else '#A9D6F2', 2.2 if night else .5); window2(x, -6.45, 3.4, 1.3, 1.1, '#2C3A78' if night else '#A9D6F2', .5)
    if night: lamp(0, -6., 2.6, 60); area(5, 6.5, 4, 40, 2, '#9DB4FF', (5, 9, 1))
    # river behind left gate
    m = mat('#1E4C9A' if night else '#2E9BD6', .08, 'noise', 1.5, '#2F66B8' if night else '#55B8E6', bump=.35); box(-22, 5, -.02, 12, 80, .05, m, 0); box(-15.8, 5, -.02, .9, 80, .1, mat('#8A6A45', kind='noise', c2='#6B4E30'), .04)
    grass(-13, 5, 2.4, 8, 14000); 
    for i in range(24): cyl(-15.9 + R.uniform(-.3, .3), R.uniform(-4, 14), 0, .02, R.uniform(.6, 1.2), '#4C8A3A')
    for i in range(10): house(-34 - R.uniform(0, 5), -20 + i * 9, 6, 6, 5, R.choice(['#F2D6A8', '#F3B8A0', '#EFE6D5']), '#A8453A', 1.57)
    if not night:
        for i in range(6): cloud(-50 + i * 20 + R.uniform(-5, 5), 80 + R.uniform(-10, 20), 28 + R.uniform(-6, 10), R.uniform(2.6, 4.2))
    view('wide', (0, -1.5, 1.7), (1.2, 12, 1.3), 28); view('shed', (4.7, 4.3, 1.45), (5, 10, 1.3), 28); view('house', (0, 3.4, 1.6), (0, -9, 1.7), 28); view('low', (3.2, 5.2, .28), (5.2, 10, 1.15), 26); view('river', (-7.2, -1, 1.7), (-16.5, 9, .5), 28); view('air', (0, -5, 13), (1, 7, 0), 26); view('up', (3, 3, .5), (5, 11, 5), 22)
def window2(x, y, z, w, h, glow, e):
    box(x, y, z, w + .2, .1, h + .2, '#FFFFFF'); box(x, y + .04, z + .1, w, .06, h, mat(glow, emit=e), 0); box(x, y + .08, z + .1, .06, .05, h, '#FFFFFF'); box(x, y + .08, z + .1 + h / 2, w, .05, .06, '#FFFFFF')
def s_garden(): garden(False)
def s_storm(): garden(True)
def s_kitchen():
    world('#9DB8E8', '#FFE9C9', .5); room(6.4, 5, 2.8, mat('#F6CE8E', kind='noise', sc=9, c2='#F3C680'), mat('#D9774E', kind='tile', sc=1.6, c2='#8E4430'), wains=mat('#4FA18E', kind='stripe', sc=3.4, c2='#58AC98'))
    cb = mat('#3F8F7D', .5); tp = mat('#EADBC2', .3)
    for i in range(4): box(-2.6 + i * .82, 4.65, 0, .8, .62, .88, cb); box(-2.6 + i * .82, 4.32, .1, .68, .03, .7, mat('#4FA592', .5)); cyl(-2.35 + i * .82, 4.29, .66, .025, .05, mat('#F2C53D', .3), rot=(1.57, 0, 0))
    box(-1.38, 4.62, .88, 3.4, .7, .07, tp); 
    for x in (-2.6, -1.8): box(x, 4.8, 1.75, .78, .36, .8, cb); box(x, 4.61, 1.83, .66, .03, .64, mat('#4FA592', .5))
    window(-.2, 4.95, 1.25, 1.5, 1.1, '#CFF0C2', 1.8); box(1.75, 4.6, 0, .85, .75, 1.95, mat('#F4F1EE', .25), .06); box(1.75, 4.2, 1.2, .8, .03, .02, '#9A93A8'); box(1.42, 4.18, 1.35, .04, .05, .4, mat('#B9B4C6', .2)); box(-2.6, 4.6, .96, .5, .4, .28, mat('#D94F4F', .3), .08)
    for i in range(3): cyl(-1.2 + i * .22, 4.8, .95, .07, .2 + .05 * i, ['#F0B83C', '#D9634F', '#4F8CC9'][i], bev=.02)
    box(-2.7, 2.2, .72, 1., 1.7, .07, mat('#B9763F', kind='wood', c2='#D3925A'), .02)
    for a, b in ((-3.05, 1.5), (-3.05, 2.9), (-2.35, 1.5), (-2.35, 2.9)): box(a, b, 0, .08, .08, .72, '#A86A38')
    # door to the hall on the right wall
    box(3.17, 3.2, 0, .1, 1.15, 2.2, '#FFFFFF'); box(3.14, 3.2, 0, .1, .95, 2.08, '#3A2C52', 0); picture(2.7, 4.97, 1.5, .5, .4, '#8FD0F0', '#FFD23F')
    cyl(0, 2.5, 2.05, .32, .26, mat('#E8453C', .4), r2=.08); cyl(0, 2.5, 2.3, .012, .5, '#33284A'); lamp(0, 2.5, 1.98, 45); area(-1, .3, 2.6, 80, 2, '#FFE2B8', (0, 3, .8)); area(-.2, 4.6, 2., 60, 1.4, '#E8FFDD', (0, 1.5, .5))
    view('wide', (0, -1.2, 1.35), (.1, 5, 1.1), 26); view('door', (-1.6, .6, 1.3), (3.2, 3.6, 1.2), 26); view('win', (.9, 1.6, 1.4), (-.7, 5, 1.45), 30); view('floor', (1.6, .2, .3), (0, 5, .9), 24)
def s_kitchenN():
    s_kitchen(); 
    for o in list(bpy.data.objects):
        if o.type == 'LIGHT': bpy.data.objects.remove(o)
    k = mat('#CFF0C2', emit=1.8).node_tree.nodes['Principled BSDF']; k.inputs['Emission Color'].default_value = col('#5F7FF0'); k.inputs['Emission Strength'].default_value = 1.1; k.inputs['Base Color'].default_value = col('#5F7FF0')
    world(*NIGHT, .35); area(-.2, 4.6, 2., 50, 1.4, '#8FA8FF', (0, 1.5, .1)); area(0, 0, 2.6, 8, 2, '#8FA8FF', (0, 3, .5))
    # the cat flap door
    box(1.75, 4.1, 0, 1.1, .12, 2.2, '#FFFFFF'); box(1.75, 4.05, .02, .94, .1, 2.08, mat('#3E77C9')); box(1.75, 3.98, .1, .4, .03, .44, '#070414', .02); cyl(2.08, 3.97, 1., .05, .08, mat('#F2C53D', .3))
    view('flap', (1.2, 1.1, .55), (1.75, 4.2, .6), 30)
def s_pool():
    world('#7CC8F0', '#E8FAFF', .7); wall = mat('#BFE9F2', .3, 'tile', 2.2, '#FFFFFF'); box(0, 11, 0, 18, .2, 5, wall, 0); box(-9, 5, 0, .2, 12, 5, wall, 0); box(9, 5, 0, .2, 12, 5, wall, 0); box(0, 9.6, -.4, 18, 2.8, .55, mat('#F2E7D2', .4, 'tile', 2, '#D0BE9E'))
    box(0, 3, -.5, 18, 11, .5, mat('#2FB4E4', .05, 'noise', 1.6, '#7FE3F5', bump=.4), 0)
    for i in range(3): window(-5.5 + i * 5.5, 10.85, 1.6, 3.6, 2.4, '#DDF6FF', 1.6)
    for x in (-3, 3):
        for i in range(26): ball(x, -1 + i * .4, .03, .1, mat('#FF5A5A' if i % 4 < 2 else '#FFFFFF', .3), (1, 1.6, 1), sub=2)
    for x, y, c in ((-5, 5, '#FF7FA8'), (5.4, 6, '#FFD23F'), (-1.2, 7.5, '#7ED957')): bpy.ops.mesh.primitive_torus_add(location=(x, y, .08), major_radius=.55, minor_radius=.2); fin(bpy.context.object, mat(c, .3), sm=True)
    for x in (-7.5, 7.5): cyl(x, 9.4, .15, .35, .6, '#E0805A', r2=.42); bush(x, 9.4, .7); 
    sun(2.5, (40, 10, 20)); area(0, 2, 5, 350, 6, '#FFFFFF'); view('wide', (0, -3.6, 1.5), (0, 8, .7), 28); view('near', (1, -1, .75), (-.6, 9, .9), 28)
def s_hall():
    world(*NIGHT, .25); w = mat('#5B6FB8', kind='stripe', sc=2.6, c2='#6377C0'); room(2.4, 11, 2.7, w, mat('#8A5636', kind='plank', sc=1.3, c2='#4A2A1C'), wains='#E5DCEB')
    for y in (2.6, 6.6):
        for sd in (-1, 1): box(sd * 1.17, y, 0, .08, 1.1, 2.15, '#EFE8F2'); box(sd * 1.14, y, 0, .08, .9, 2.05, mat('#8E6BB0' if sd < 0 else '#4F8CA8', .5)); ball(sd * 1.06, y - .32, 1, .045, mat('#F2C53D', .3), sub=3)
    window(0, 10.93, 1., 1., 1.2, '#5F7FF0', 1.1); box(0, 5, .001, 1.1, 8.5, .015, mat('#B0405A', kind='check', sc=2.2, c2='#C9506A'), .004)
    for y, c in ((4.6, '#F0B83C'), (8.6, '#7FD0C0')): o = box(1.12, y, 1.35, .05, .55, .42, '#7A4B2C'); box(1.09, y, 1.39, .05, .47, .34, c, 0)
    box(-.95, 4.6, 0, .4, .7, .75, mat('#A8693E', kind='wood', c2='#C08050')); cyl(-.95, 4.6, .75, .07, .25, '#EDE3F2'); cyl(-.95, 4.6, .98, .2, .22, mat('#FFD48A', emit=2.5), r2=.12); lamp(-.8, 4.6, 1.3, 16)
    area(0, 10.6, 1.6, 45, 1, '#8FA8FF', (0, 4, 0)); area(0, .2, 2.5, 6, 1.4, '#9FB0FF', (0, 4, .5)); view('wide', (0, -1.6, 1.3), (0, 9, 1.05), 28); view('low', (.5, .4, .3), (-.2, 8, 1.), 26)
def s_parents():
    world(*NIGHT, .3); room(5.4, 4.6, 2.7, mat('#6A5AA8', kind='noise', sc=7, c2='#7263B0'), mat('#7D4C34', kind='plank', sc=1.3, c2='#46281C'), wains=None); bed(0, 3.2, 2.3, 2.4, '#C4506A', '#D8687E', 2)
    window(-1.9, 4.55, 1.05, 1., 1.25, '#5F7FF0', 1.1); picture(.5, 4.57, 1.7, .9, .55, '#F0A95E', '#D9536A')
    for x in (-1.6, 1.6): box(x, 4.2, 0, .5, .45, .55, mat('#8B5A38', kind='wood', c2='#A87148')); 
    cyl(1.6, 4.2, .55, .06, .22, '#EDE3F2'); cyl(1.6, 4.2, .76, .19, .22, mat('#FFD48A', emit=2.), r2=.11); lamp(1.55, 4.0, 1.1, 14); box(2.4, 2., 0, .55, 1.2, 2., mat('#8B5A38', kind='wood', c2='#A87148'))
    cyl(0, 1.2, .001, 1.3, .02, mat('#4F6FC0', kind='noise', sc=20, c2='#5F80D0'), v=64); area(-1.8, 4.2, 2, 45, 1, '#8FA8FF', (0, 1.5, .2)); area(0, 0, 2.6, 10, 1.6, '#9FB0FF', (0, 3, .5)); view('wide', (0, -1.7, 1.55), (0, 4.6, .95), 28); view('close', (.6, .7, 1.25), (-.2, 4.6, .9), 30)
def bedroom(night):
    room(5.6, 4.8, 2.7, mat('#3F63C4', kind='noise', sc=8, c2='#486CCB'), mat('#A06A44', kind='plank', sc=1.3, c2='#5E3A26'), wains='#EDE6F4'); bed(-1.7, 3.4, 1.2, 2.3, '#2A49B8', '#3558CC'); window(.4, 4.75, 1.05, 1.3, 1.25, '#5F7FF0' if night else '#CDEEFF', 1.1 if night else 2.5)
    for sd in (-1, 1): box(.4 + sd * .92, 4.62, .85, .42, .1, 1.75, mat('#F0B83C', kind='stripe', sc=6, c2='#E5A92C'), .04)
    box(2.35, 3.4, 0, .4, 1.4, 1.9, mat('#A8693E', kind='wood', c2='#C08050'))
    for z in (.35, .85, 1.35): box(2.14, 3.4, z, .06, 1.25, .4, '#4A2C1C', 0)
    for z in (.37, .87, 1.37):
        u = 2.85
        while u < 3.95: t = R.uniform(.04, .08); box(2.1, u, z, .16, t * .9, R.uniform(.22, .33), R.choice(['#D94F4F', '#3E77C9', '#F0B83C', '#4FA36B', '#8A5FC2', '#EFE6D5']), .005); u += t
    for k, (r, c) in enumerate(((1.25, '#F0B83C'), (1., '#EDE6F4'), (.75, '#3E8FE0'), (.45, '#F0B83C'))): cyl(.2, 1.7, .001 + k * .006, r, .012, c, v=64)
    picture(-1.7, 4.77, 1.65, .7, .5, '#2C3A88', '#FFD23F'); ball(1.5, 4.3, .2, .2, mat('#E8453C', .4), sub=4); box(-2.55, 4.5, 0, .4, .4, .5, mat('#A8693E', kind='wood', c2='#C08050'))
    if night: world(*NIGHT, .3); area(.4, 4.4, 2, 60, 1.2, '#8FA8FF', (.3, 1, 0)); area(0, 0, 2.6, 10, 1.6, '#9FB0FF', (0, 3, .5)); ball(-2.55, 4.5, .62, .12, mat('#FFD48A', emit=3), sub=3); lamp(-2.45, 4.3, .8, 6)
    else: world('#9DB8E8', '#FFF1D9', .7); area(.4, 4.3, 2.2, 90, 1.2, '#FFF1D0', (.3, 1, 0)); area(0, 0, 2.6, 110, 2.4, '#FFF0DC', (0, 3, .5))
    view('wide', (0, -1.5, 1.35), (0, 4.8, 1.05), 26); view('crib', (-.6, .9, 1.2), (1.5, 4.8, 1.05), 30); view('bed', (.7, .9, 1.25), (-1.9, 4.6, .85), 30)
def s_roomN(): bedroom(True)
def s_roomD(): bedroom(False)
def s_shed():
    world(*NIGHT, .2); w = mat('#8A5F3C', kind='plank', sc=1.6, c2='#3A2416'); room(4.2, 3.6, 2.5, w, mat('#7A5636', kind='plank', sc=1.3, c2='#3A2416'), ceil=False)
    box(-1.45, 2.4, .8, .8, 1.9, .08, mat('#B9804F', kind='wood', c2='#CF9A66')); 
    for y in (1.6, 3.2): box(-1.45, y, 0, .7, .09, .8, '#9A6A40')
    for i, (x, h, c) in enumerate(((-1.55, .22, '#D94F4F'), (-1.3, .16, '#F0B83C'), (-1.6, .3, '#4F8CC9'))): cyl(x, 1.9 + i * .4, .88, .08, h, c, bev=.02)
    cyl(1.4, 3.1, 0, .28, .7, mat('#A8693E', kind='wood', c2='#8A5030'), bev=.02); lamp(1.35, 2.85, 1.25, 26, '#FFB555'); cyl(1.4, 3.1, .7, .1, .05, '#4A3A2A'); cyl(1.4, 3.1, .75, .08, .2, mat('#FFC870', emit=6)); cyl(1.4, 3.1, .95, .1, .08, '#4A3A2A', r2=.03)
    for i in range(60): ball(R.uniform(-1.8, 1.8), R.uniform(.3, 3.3), .01, R.uniform(.03, .1), mat('#E0B87A'), (1, 1, .18), sub=2)
    for i, a in enumerate((-.35, -.1, .2)): box(1.95, 1.2 + i * .35, .9 + .1 * i, .05, .07, .8, mat('#C08A55', kind='wood', c2='#D9A56E')); box(1.93, 1.2 + i * .35, 1.65 + .1 * i, .08, .24, .1, mat('#9AA3B8', .3))
    box(0, 3.52, .95, 2.4, .04, 1.35, mat('#A87248', kind='wood', c2='#B98458'))
    area(.2, 1.8, 3.6, 70, .9, '#9DB4FF', (0, 1.9, 0)); area(0, -.4, 2.3, 16, 1.6, '#FFD09A', (0, 3, .8)); view('wide', (0, -1.7, 1.2), (0, 3.6, 1.05), 26); view('wall', (-.1, .9, 1.45), (0, 3.6, 1.55), 30); view('door', (.4, 3.3, 1.1), (0, -4, 1.1), 26)
    # doorway behind camera (seen by 'door')
    box(-1.55, -.06, 0, 1.2, .1, 2.5, w, 0); box(1.55, -.06, 0, 1.2, .1, 2.5, w, 0); box(0, -.06, 2.05, 2., .1, .5, w, 0); plane(60, 40, mat('#2A6A3C', .9, 'noise', .6, '#3C8248'), 0, -21, -.05)
    global HIDE; HIDE = {'wide': lambda o: o.location.y < 0 and o.type == 'MESH'}
    area(0, -5, 4, 60, 2, '#8FA8FF', (0, -1, 0))
def s_dream():
    world('#3A6FE0', '#FFD9A8', 1.); sun(4.5, (62, 0, 150), '#FFC98A', 2); g = mat('#46B04A', .9, 'noise', .35, '#8ADB55'); plane(300, 300, g, sub=150, amp=16, flat=16, ns=.035); grass(0, 7, 13, 12, 64000, ('#4CBF4A', '#A6EA62'), .13); flowers(420, -12, 12, 1, 18); tree(-7.5, 14, 6.5, '#4FA84A', '#A8DE5E', 1.7)
    for i in range(6): cloud(-50 + i * 20 + R.uniform(-5, 5), 85 + R.uniform(-10, 20), 22 + R.uniform(-6, 12), R.uniform(3, 5.5))
    view('wide', (0, -1.8, 1.6), (0, 12, 1.9), 27); view('low', (1.2, 0, .35), (-.4, 12, 2.2), 24); view('close', (.8, 1.5, 1.5), (-.6, 12, 1.5), 32)
def s_sky():
    world('#1E78E8', '#A8DCFF', 1.); sun(3.5, (50, 0, -30)); 
    for i in range(16): cloud(R.uniform(-26, 26), 34 + R.uniform(0, 30), R.uniform(-16, 18), R.uniform(1., 2.6))
    view('wide', (0, 0, 0), (0, 10, .5), 26)
def s_street():
    world(*DAY, 1.); sun(4.2, (46, -8, 35)); plane(200, 200, mat('#3C9B33', .9, 'noise', .5, '#63BF3C')); grass(0, 5, 12, 5.4, 56000); flowers(80, -10, 10, 0, 9); box(0, 12, 0, 60, 2.2, .1, mat('#D8CFC4', kind='tile', sc=1, c2='#A89C8E'), 0); box(0, 16.2, 0, 60, 6, .03, mat('#5A5870', kind='noise', sc=3, c2='#625F78'), 0); box(0, 20.4, 0, 60, 2.2, .1, mat('#D8CFC4', kind='tile', sc=1, c2='#A89C8E'), 0)
    for i in range(7): house(-27 + i * 9, 26, 7, 6, R.choice([5.2, 7.7]), ['#F3B8A0', '#F2D6A8', '#BFD9E8', '#EFE6D5', '#F0C987', '#C9DDB0', '#E8B8C8'][i], ['#A8453A', '#C4533A', '#6A5A8C'][i % 3])
    for i in range(7): tree(-24 + i * 8 + R.uniform(-1, 1), 11.4, 4.6, s=1.1)
    fence(-12, 10.4, -3, 10.4, .9, '#FFFFFF'); fence(3, 10.4, 12, 10.4, .9, '#FFFFFF')
    for i in range(6): cloud(-50 + i * 20, 85 + R.uniform(-10, 20), 28 + R.uniform(-6, 10), R.uniform(2.6, 4.2))
    view('wide', (0, -2, 1.75), (0, 12, 1.4), 28); view('side', (-7, 1, 1.5), (6, 12, 1.4), 28); view('air', (0, -7, 11), (0, 9, 0), 26)
HIDE = {}
def render(name, views):
    global HIDE, VIEWS, MATS; HIDE = {}; VIEWS = {}; MATS = {}; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.world = bpy.data.worlds.new('w'); globals()['s_' + name]()
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 6 if TINY else 12 if FAST else int(os.environ.get("SPP", 18)); sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.max_bounces = 5; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .04; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2 if not FAST else 4
    sc.render.resolution_x, sc.render.resolution_y = (480, 270) if TINY else (960, 540) if FAST else tuple(map(int, os.environ.get("RES", "1920x1080").split("x"))); sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_layers[0].use_pass_z = True; sc.render.use_persistent_data = True
    sc.use_nodes = True; t = sc.node_tree; t.nodes.clear(); rl = t.nodes.new('CompositorNodeRLayers'); vw = t.nodes.new('CompositorNodeOutputFile'); vw.format.file_format = 'OPEN_EXR'; vw.format.color_mode = 'BW'; vw.format.color_depth = '16'; vw.base_path = OUT; t.links.new(rl.outputs['Depth'], vw.inputs[0]); co = t.nodes.new('CompositorNodeComposite'); t.links.new(rl.outputs['Image'], co.inputs[0])
    for v, (loc, to, lens) in VIEWS.items():
        if views and v not in views: continue
        n = f'{name}_{v}'
        if not FAST and os.path.exists(f'{OUT}/{n}.json'): continue
        for o in bpy.data.objects: o.hide_render = bool(v in HIDE and HIDE[v](o)) or (v != 'door' and 'wide' in HIDE and HIDE['wide'](o))
        c = bpy.data.cameras.new('c'); c.lens = lens; c.clip_end = 600; o = bpy.data.objects.new('c', c); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o); sc.camera = o; bpy.context.view_layer.update()
        vw.file_slots[0].path = n + '_z_'; sc.frame_set(1); sc.render.filepath = f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
        mw = [list(r) for r in o.matrix_world.inverted()]; json.dump(dict(view=mw, f=lens / 36 * 1920, loc=loc), open(f'{OUT}/{n}.json', 'w')); print('DONE', n, flush=True)
for w in WANT: a = w.split(':'); render(a[0], a[1].split(',') if len(a) > 1 else None)
