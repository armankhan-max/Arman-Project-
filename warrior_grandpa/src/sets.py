"""3D sets, built and lit in Blender/Cycles.  blender -b --python sets.py -- <outdir> <shot> [<shot> ...] [--draft]
Each shot renders <name>.jpg, plus <name>_fg.png (foreground occluders) where the set marks any."""
import bpy, sys, math, random, os
from mathutils import Vector, Matrix
argv = sys.argv[sys.argv.index('--') + 1:]
DRAFT = '--draft' in argv
argv = [a for a in argv if a != '--draft']
OUT, NAMES = argv[0], argv[1:]
R = random.Random(7)
FG = set()


def srgb(h):
    h = h.lstrip('#')
    v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in v) + (1,)


MATS = {}


def mat(color, kind='plain', rough=.55, metal=0, emit=0, scale=1, c2=None, bump=.12):
    key = (color, kind, rough, metal, emit, scale, c2, bump)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(str(len(MATS))); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    col = srgb(color); b.inputs['Base Color'].default_value = col
    if emit:
        b.inputs['Emission Color'].default_value = col; b.inputs['Emission Strength'].default_value = emit
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'], mp.inputs[0])
    def ramp(src, a, z, p0=.3, p1=.7):
        r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = a; r.color_ramp.elements[1].color = z
        r.color_ramp.elements[0].position = p0; r.color_ramp.elements[1].position = p1; l.new(src, r.inputs[0]); return r
    def bumpit(src, s=bump, d=.02):
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = s; bp.inputs['Distance'].default_value = d
        l.new(src, bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    dk = tuple(c * .62 for c in col[:3]) + (1,); lt = tuple(min(1, c * 1.22) for c in col[:3]) + (1,)
    if kind == 'plaster': dk = tuple(c * .86 for c in col[:3]) + (1,); lt = tuple(min(1, c * 1.05) for c in col[:3]) + (1,)
    if c2: dk = srgb(c2)
    if kind == 'wood':
        mp.inputs['Scale'].default_value = (1.2 * scale, 14 * scale, 14 * scale)
        x = n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = 1.6; x.inputs['Detail'].default_value = 5; x.inputs['Distortion'].default_value = 1.2
        l.new(mp.outputs[0], x.inputs[0]); r = ramp(x.outputs[0], dk, lt, .32, .62); l.new(r.outputs[0], b.inputs['Base Color']); bumpit(x.outputs[0], .25)
    elif kind in ('noise', 'grass', 'dirt', 'stone', 'plaster', 'snow'):
        s = {'noise': 4, 'grass': 1.1, 'dirt': 2.2, 'stone': 3, 'plaster': 6, 'snow': 1.2}[kind] * scale
        x = n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = s; x.inputs['Detail'].default_value = 8
        l.new(tc.outputs['Object'], x.inputs[0]); r = ramp(x.outputs[0], dk, lt, .36, .64); l.new(r.outputs[0], b.inputs['Base Color'])
        y = n.new('ShaderNodeTexNoise'); y.inputs['Scale'].default_value = s * 9; l.new(tc.outputs['Object'], y.inputs[0])
        bumpit(y.outputs[0], {'plaster': .15, 'snow': .2}.get(kind, .6), .04)
    elif kind in ('brick', 'tile', 'cobble'):
        x = n.new('ShaderNodeTexBrick'); x.inputs['Color1'].default_value = col; x.inputs['Color2'].default_value = dk
        x.inputs['Mortar'].default_value = srgb('d9c7b4') if kind != 'cobble' else srgb('5a4a52')
        x.inputs['Scale'].default_value = 3 * scale; x.inputs['Mortar Size'].default_value = .018 if kind != 'tile' else .012
        if kind == 'tile': x.offset = 0; x.inputs['Brick Width'].default_value = .5; x.inputs['Row Height'].default_value = .5
        if kind == 'cobble': l.new(mp.outputs[0], x.inputs[0])
        else:   # walls: run the courses along (x+y, z)
            sp = n.new('ShaderNodeSeparateXYZ'); ad = n.new('ShaderNodeMath'); cb = n.new('ShaderNodeCombineXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); l.new(sp.outputs[0], ad.inputs[0]); l.new(sp.outputs[1], ad.inputs[1]); l.new(ad.outputs[0], cb.inputs[0]); l.new(sp.outputs[2], cb.inputs[1]); l.new(cb.outputs[0], x.inputs[0])
        l.new(x.outputs[0], b.inputs['Base Color']); bumpit(x.outputs['Fac'], -.5)
    elif kind == 'check':
        x = n.new('ShaderNodeTexChecker'); x.inputs['Color1'].default_value = col; x.inputs['Color2'].default_value = srgb(c2 or 'f3e6cf')
        x.inputs['Scale'].default_value = 1.6 * scale; mp.inputs['Location'].default_value = (.01, .01, .013); l.new(mp.outputs[0], x.inputs[0]); l.new(x.outputs[0], b.inputs['Base Color'])
    elif kind == 'stripe':
        x = n.new('ShaderNodeTexWave'); x.inputs['Scale'].default_value = 1.5 * scale; x.wave_profile = 'SIN'; l.new(mp.outputs[0], x.inputs[0])
        r = ramp(x.outputs[1], srgb(c2 or 'f3e6cf'), col, .49, .51); l.new(r.outputs[0], b.inputs['Base Color'])
    MATS[key] = m
    return m


def fin(o, m, bev=0, smooth=False, fg=False):
    o.data.materials.append(m)
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'
    if smooth or bev:
        for p in o.data.polygons: p.use_smooth = True
        if bev:
            o.modifiers.new('w', 'WEIGHTED_NORMAL')
    if fg: FG.add(o)
    return o


def box(x, y, z, sx, sy, sz, m, bev=.02, rz=0, fg=False, ry=0, rx=0):
    """centre x,y ; bottom z ; full sizes"""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + sz / 2), rotation=(rx, ry, rz)); o = bpy.context.object
    o.scale = (sx, sy, sz); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return fin(o, m, min(bev, min(sx, sy, sz) * .45), fg=fg)


def cyl(x, y, z, r, h, m, r2=None, rot=(0, 0, 0), bev=.01, v=32, fg=False):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z + h / 2), rotation=rot)
    o = bpy.context.object; return fin(o, m, bev, smooth=not bev, fg=fg)


def ball(x, y, z, r, m, s=(1, 1, 1), fg=False, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, z), segments=seg, ring_count=seg // 2); o = bpy.context.object; o.scale = s
    return fin(o, m, smooth=True, fg=fg)


def tor(x, y, z, r, r2, m, rot=(0, 0, 0), fg=False):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r2, location=(x, y, z), rotation=rot, major_segments=40, minor_segments=12)
    return fin(bpy.context.object, m, smooth=True, fg=fg)


def poly(verts, faces, m, bev=0, smooth=False, fg=False):
    me = bpy.data.meshes.new('p'); me.from_pydata(verts, [], faces); me.update(); o = bpy.data.objects.new('p', me); bpy.context.collection.objects.link(o)
    return fin(o, m, bev, smooth, fg)


def prism(x, y, z, sx, sy, h, m, over=0):  # gable roof: ridge along x
    a, b = sx / 2 + over, sy / 2 + over
    return poly([(x - a, y - b, z), (x + a, y - b, z), (x + a, y + b, z), (x - a, y + b, z), (x - a, y, z + h), (x + a, y, z + h)],
                [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], m)


def light(kind, loc, power, color='ffe2b0', size=.5, target=None, spot=None):
    d = bpy.data.lights.new('l', kind); d.energy = power; d.color = srgb(color)[:3]
    if kind == 'AREA': d.size = size
    elif kind == 'SUN': d.angle = size
    else: d.shadow_soft_size = size
    if spot: d.spot_size = math.radians(spot); d.spot_blend = .5
    o = bpy.data.objects.new('l', d); bpy.context.collection.objects.link(o); o.location = loc
    if target: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o


def world(top, hor, strength=1):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links
    tc = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'], s.inputs[0]); l.new(s.outputs[2], r.inputs[0])
    r.color_ramp.elements[0].color = srgb(hor); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[1].color = srgb(top); r.color_ramp.elements[1].position = .42
    bg = n['Background']; l.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = strength


def cam(loc, tgt, lens=35, dof=None, f=2.0):
    d = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', d); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); d.lens = lens; d.clip_end = 2000
    if dof: d.dof.use_dof = True; d.dof.focus_distance = dof; d.dof.aperture_fstop = f
    bpy.context.scene.camera = o


# ---------------------------------------------------------------- props
def window(x, y, z, w, h, frame='f3e6d0', glass='8fc7ee', emit=1.2, wall='y', cross=True):
    f = mat(frame, 'wood', scale=.6, c2='d8c4a4'); g = mat(glass, emit=emit)
    def b(dx, dz, sx, sz, m, d=.1, off=0):
        if wall == 'y': box(x + dx, y - off, z + dz, sx, d, sz, m)
        else: box(x - off * (1 if wall == 'x' else -1), y + dx, z + dz, d, sx, sz, m)
    b(0, 0, w, h, g, .04); b(0, -.08, w + .3, .1, f, .26, .08); b(0, h, w + .2, .1, f, .16, .04)
    for s in (-1, 1): b(s * (w / 2 + .05), 0, .1, h, f, .16, .04)
    if cross: b(0, 0, .06, h, f, .1, .03); b(0, h * .52, w, .06, f, .1, .03)


def tree(x, y, z=0, s=1, c='6fa53a', trunk='6b4128', fruit=None, snow=False):
    t = mat(trunk, 'wood'); L = mat(c, 'noise', rough=.8, scale=1.2, bump=.5, c2=None)
    cyl(x, y, z, .22 * s, 2.1 * s, t, r2=.13 * s, bev=0)
    rr = random.Random(int(x * 100 + y * 10))
    for i in range(9):
        a = rr.uniform(0, 6.28); d = rr.uniform(.1, .95) * s; r = rr.uniform(.65, 1.0) * s
        px, py, pz = x + math.cos(a) * d, y + math.sin(a) * d, z + rr.uniform(2.1, 3.5) * s
        ball(px, py, pz, r, L, seg=24)
        if snow: ball(px, py, pz + r * .35, r * .82, mat('f2f6ff', 'snow'), (1, 1, .85), seg=20)


def bush(x, y, z=0, s=1, c='5d9440'):
    L = mat(c, 'noise', rough=.8, bump=.5)
    for i in range(5): ball(x + R.uniform(-.5, .5) * s, y + R.uniform(-.3, .3) * s, z + .3 * s, R.uniform(.35, .55) * s, L, seg=20)


def fence(x0, y0, x1, y1, z=0, c='f1e2c8', step=.55, h=1.0):
    n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step)); a = math.atan2(y1 - y0, x1 - x0); m = mat(c, 'wood', c2='cdb48f')
    for i in range(n + 1):
        t = i / n; box(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z, .14, .05, h + R.uniform(-.05, .05), m, rz=a)
    L = math.hypot(x1 - x0, y1 - y0)
    for hh in (.3, .72): box((x0 + x1) / 2, (y0 + y1) / 2 + .04, z + hh * h, L, .05, .1, m, rz=a)


def jar(x, y, z, c, r=.09, h=.26):
    cyl(x, y, z, r, h, mat(c, rough=.2)); cyl(x, y, z + h, r * 1.05, .04, mat('b98343', 'wood'))


def pot_plant(x, y, z, s=1, c='4f8f3f'):
    cyl(x, y, z, .11 * s, .22 * s, mat('c8623a', 'noise'), r2=.15 * s)
    for i in range(9):
        a = i * .7; b = cyl(x + math.cos(a) * .1 * s, y + math.sin(a) * .1 * s, z + .2 * s, .035 * s, .42 * s, mat(c, 'noise'), r2=.004, rot=(math.sin(a) * -.5, math.cos(a) * .5, 0), bev=0, v=8)


def books(x, y, z, w):
    px = x - w / 2
    while px < x + w / 2 - .05:
        t = R.uniform(.04, .085); h = R.uniform(.26, .4); box(px + t / 2, y, z, t, .24, h, mat(R.choice(['c94f3a', '3a6d8f', 'd9a441', '4c8060', '7a4a7f', 'e0cfa8', '9b3f55']), rough=.6), .008); px += t + .004


def picture(x, y, z, w, h, c='d9a441', wall='y', frame='5b3626'):
    a, b = (w, .05) if wall == 'y' else (.05, w)
    box(x, y, z, a, b, h, mat(frame, 'wood')); o = -.03 if wall == 'y' else (-.03 if wall == 'x' else .03)
    if wall == 'y': box(x, y + o, z + .05, w - .1, .03, h - .1, mat(c, 'noise', scale=1.5), 0)
    else: box(x + o, y, z + .05, .03, w - .1, h - .1, mat(c, 'noise', scale=1.5), 0)


def pendant(x, y, z, c='d8452b', power=90, col='ffcf8a'):
    cyl(x, y, z + .3, .012, 3, mat('2a1a22'), bev=0); cyl(x, y, z, .42, .3, mat(c, rough=.3), r2=.12, bev=0); ball(x, y, z + .02, .1, mat('fff0c0', emit=14)); light('POINT', (x, y, z - .15), power, col, .15)


def shelf(x, y, z, w, m, d=.3):
    box(x, y, z, w, d, .06, m)


def lantern(x, y, z, s=1, power=40):
    cyl(x, y, z, .13 * s, .05 * s, mat('3b2a2a', metal=.6)); cyl(x, y, z + .05 * s, .1 * s, .24 * s, mat('ffcf6a', emit=9)); cyl(x, y, z + .29 * s, .14 * s, .1 * s, mat('3b2a2a', metal=.6), r2=.04 * s); light('POINT', (x, y, z + .2 * s), power, 'ffb255', .12)


def room(w, d, h, wall, floor, trim='f0e0c4', wains=None):
    box(0, d / 2 + .1, 0, w + .4, .2, h, wall, 0); box(-w / 2 - .1, 0, 0, .2, d, h, wall, 0); box(w / 2 + .1, 0, 0, .2, d, h, wall, 0)
    box(0, 0, -.1, w, d + 6, .1, floor, 0); box(0, 0, h, w + .4, d + .2, .1, mat('f3ead8'), 0); t = mat(trim, 'wood', c2='d6bf99')
    box(0, d / 2 - .03, 0, w, .06, .2, t);
    for s in (-1, 1): box(s * (w / 2 - .03), 0, 0, .06, d, .2, t)
    box(0, d / 2 - .06, h - .14, w, .12, .14, t)
    if wains:
        n = int(w / .3)
        for i in range(n): box(-w / 2 + (i + .5) * w / n, d / 2 - .02, .2, w / n - .02, .05, 1.0, wains, .015)
        box(0, d / 2 - .04, 1.2, w, .1, .07, t)


def planks(x0, x1, y0, y1, z, m, wid=.32, along='x'):
    n = int((y1 - y0) / wid) if along == 'x' else int((x1 - x0) / wid)
    for i in range(n):
        if along == 'x': o = box((x0 + x1) / 2, y0 + (i + .5) * wid, z - .05, x1 - x0, wid - .012, .05, m, .008)
        else: o = box(x0 + (i + .5) * wid, (y0 + y1) / 2, z - .05, y1 - y0, wid - .012, .05, m, .008, rz=math.pi / 2)


# ---------------------------------------------------------------- lighting presets
def sky(kind):
    if kind == 'day': world('2f86ee', 'bfe6ff', 1.0); light('SUN', (0, 0, 10), 4.2, 'fff0cf', .03, None).rotation_euler = (math.radians(48), 0, math.radians(-38))
    if kind == 'morning': world('4fa4f0', 'ffdca8', .95); light('SUN', (0, 0, 10), 4.4, 'ffd79a', .03).rotation_euler = (math.radians(66), 0, math.radians(-50))
    if kind == 'sunset': world('6a4fc0', 'ff8a48', .95); light('SUN', (0, 0, 10), 4.6, 'ff9a4a', .04).rotation_euler = (math.radians(74), 0, math.radians(-58))
    if kind == 'night': world('0c1440', '34439a', .55); light('SUN', (0, 0, 10), 1.1, '8fa8ff', .05).rotation_euler = (math.radians(50), 0, math.radians(35))
    if kind == 'storm': world('1b2238', '4b5b78', .6); light('SUN', (0, 0, 10), .7, '9fb4d8', .2).rotation_euler = (math.radians(40), 0, math.radians(20))
    if kind == 'winter': world('6fa8ee', 'e6efff', .85); light('SUN', (0, 0, 10), 3.0, 'ffeccc', .05).rotation_euler = (math.radians(58), 0, math.radians(-42))


def clouds(c='ffffff', y=95, e=.35):
    m = mat(c, rough=1, emit=e); r = random.Random(3)
    for i in range(9):
        cx, cz = -95 + i * 25 + r.uniform(-6, 6), r.uniform(24, 52)
        for k in range(7): ball(cx + (k - 3) * 3.2 + r.uniform(-1, 1), y + r.uniform(0, 5), cz + r.uniform(-.8, 1.4), r.uniform(1.8, 4.2) * (1 - abs(k - 3) * .14), m, (1.2, .5, .75), seg=20)


def hills(c1='7cab45', c2='5f933f', c3='4f7f52', snow=False):
    if snow: c1, c2, c3 = 'eef3ff', 'dfe8fb', 'cad8f2'
    k = 'snow' if snow else 'grass'
    for x, y, r, h, c in [(-38, 62, 34, 9, c2), (18, 72, 42, 12, c3), (60, 58, 32, 9, c2), (-75, 80, 40, 14, c3), (0, 46, 30, 4.5, c1)]:
        ball(x, y, -1.5, 1, mat(c, k, rough=.9, scale=.12), (r, r * .55, h), seg=48)
    for i in range(26):
        x = R.uniform(-70, 70); y = R.uniform(40, 60); tree(x, y, 1.5, R.uniform(.9, 1.6), R.choice(['6b9a3a', '4f8440', '86a83c']), snow=snow)


# ---------------------------------------------------------------- sets
def farm(sk='day', autumn=False, snow=False, scare=True, door=True, night_window=False, small=False):
    sky(sk); g = mat('eef3ff', 'snow', c2='c8d6f0') if snow else mat('7fae3f' if not autumn else 'a9a043', 'grass', rough=.9, scale=.5, c2='55852f' if not autumn else '7f7d33')
    box(0, 20, -.3, 260, 260, .3, g, 0); hills(snow=snow, **({'c1': 'b08f3f', 'c2': 'a5703a', 'c3': '7f6d45'} if autumn else {}))
    if sk in ('day', 'morning', 'winter'): clouds()
    if sk == 'sunset': clouds('ffb58a', e=.5)
    if sk == 'night':
        ball(-26, 90, 40, 4.2, mat('fff6d8', emit=6)); st = mat('ffffff', emit=8)
        for i in range(150): ball(R.uniform(-110, 110), 110, R.uniform(14, 75), R.uniform(.08, .22), st, seg=8)
    # path
    dirt = mat('c99a62' if not snow else 'dfe6f5', 'dirt', rough=.95, scale=.6, c2='a87846' if not snow else 'c9d5ee')
    poly([(-1.4, -14, .012), (1.8, -14, .012), (1.3, 0, .012), (-3.2, 7.6, .012), (-5.0, 7.6, .012), (-1.0, -1, .012)], [(0, 1, 2, 3, 4, 5)], dirt)
    # farmhouse
    wall = mat('f0dfbf', 'wood', scale=.4, c2='dcc59b'); red = mat('b43a2c', 'wood', scale=.5, c2='8e2a24'); roof = mat('7a4a44' if not snow else 'f1f5ff', 'brick' if not snow else 'snow', scale=1.2, c2='5d3638')
    hx, hy = -6.5, 11
    for i in range(12): box(hx, hy, i * .3, 7, 6, .29, wall, .03)
    prism(hx, hy, 3.6, 7, 6, 2.6, roof, .5)
    box(hx + 2, hy + .5, 4.4, .8, .8, 2.4, mat('a8553e', 'brick', scale=2)); trim = mat('fff4dc', 'wood', c2='e4cfa6')
    # porch
    box(hx, hy - 4, 0, 7.2, 2, .25, mat('9c6a40', 'wood'));
    for sx in (-3.4, -1.1, 1.1, 3.4): box(hx + sx, hy - 4.85, .25, .16, .16, 2.4, trim)
    poly([(hx - 3.9, hy - 5.2, 2.6), (hx + 3.9, hy - 5.2, 2.6), (hx + 3.7, hy - 2.9, 3.5), (hx - 3.7, hy - 2.9, 3.5)], [(0, 1, 2, 3)], roof)
    box(hx, hy - 5.1, 2.5, 7.6, .14, .16, trim); box(hx, hy - 3.02, .25, 1.1, .1, 2.1, mat('3f7a6b', 'wood', c2='2d5a50')); ball(hx + .4, hy - 3.12, 1.25, .06, mat('e8b84a', metal=.9, rough=.3))
    we = 5 if (night_window or sk in ('night', 'sunset')) else .5
    for sx in (-2.2, 2.2): window(hx + sx, hy - 3.05, 1.1, 1.0, 1.2, glass='ffd27a' if we > 1 else '9fd0ee', emit=we)
    window(hx, hy - 3.06, 4.0 - .3, .9, .1, glass='ffd27a')
    box(hx - 2.5, hy - 4.2, .25, .9, .8, .45, mat('a8703f', 'wood')); box(hx - 2.5, hy - 3.85, .7, .9, .1, .7, mat('a8703f', 'wood'))
    pot_plant(hx + 1.0, hy - 4.6, .25, 1.6); pot_plant(hx - 1.0, hy - 4.6, .25, 1.6)
    # barn
    bx, by = 7.5, 13
    for i in range(20): box(bx - 4 + (i + .5) * .4, by - 3.5, 0, .385, .15, 5, red, .02)
    box(bx, by, 0, 7.9, 6.8, 5, red, 0); prism(bx, by, 5, 8, 7, 3.2, roof, .5)
    poly([(bx - 4, by - 3.6, 5), (bx + 4, by - 3.6, 5), (bx, by - 3.6, 5)], [(0, 1, 2)], red)
    dk = mat('2a1720');
    if door:
        for s in (-1, 1):
            box(bx + s * .95, by - 3.65, .05, 1.85, .12, 3.4, mat('a03226', 'wood', c2='7c241f'))
            for (dx, dz, sx, sz) in [(0, .05, 1.85, .16), (0, 3.25, 1.85, .16), (-.86, .05, .14, 3.3), (.86, .05, .14, 3.3)]: box(bx + s * .95 + dx, by - 3.74, dz, sx, .06, sz, trim)
            box(bx + s * .95, by - 3.74, 1.6, 3.5, .05, .14, trim, ry=s * 1.08)
    else: box(bx, by - 3.62, 0, 3.8, .1, 3.5, dk, 0)
    box(bx, by - 3.66, 5.1, 1.3, .1, 1.4, trim); box(bx, by - 3.72, 5.2, 1.1, .1, 1.2, dk)
    cyl(bx + 6.3, by + 2, 0, 1.5, 8, mat('c9ccd2', 'stripe', metal=.3, scale=.6, c2='a9adb8')); ball(bx + 6.3, by + 2, 8, 1.5, mat('a34b3b', rough=.4), (1, 1, .7))
    # fences, trees, garden
    fence(-14, 4.4, -10, 4.4); fence(2.6, 6.2, 5.0, 6.2); fence(10.5, 5.5, 18, 5.5); fence(-20, 18, 20, 18.5)
    lc = ['d9822b', 'c9552b', 'e0a83a'] if autumn else ['6fa53a', '5b9438', '83ad3e']
    for x, y, s in [(-12, 8, 1.3), (-15, 13, 1.6), (13.5, 8, 1.3), (17, 14, 1.7), (1, 19, 1.4), (-1.5, 17, 1.2), (19, 7, 1.2)]: tree(x, y, 0, s, R.choice(lc), snow=snow)
    # tomato patch right-front
    soil = mat('6b4029', 'dirt', scale=2, c2='4b2a1e') if not snow else mat('e6ecfb', 'snow')
    for r in range(4):
        box(6.2, 1.2 + r * 1.15, -.05, 7.5, .6, .2, soil, .08)
        for c in range(9):
            px, py = 2.9 + c * .82, 1.2 + r * 1.15
            if abs(px - 6.2) < .8 and r in (1, 2): continue
            box(px, py, .1, .04, .04, 1.1, mat('b98a55', 'wood'))
            if not snow:
                for k in range(4): ball(px + R.uniform(-.16, .16), py + R.uniform(-.14, .14), .35 + k * .2, .19, mat('4e8a34', 'noise', bump=.5), seg=14)
                for k in range(3): ball(px + R.uniform(-.24, .24), py - .2, R.uniform(.35, .95), .075, mat('e23c22', rough=.25), seg=16)
    box(6.2, 2.95, .05, .5, .5, .12, mat('8a8a90', 'stone'))
    if scare: cyl(6.2, 2.95, .1, .07, 2.5, mat('8d6138', 'wood')); scarecrow(6.2, 2.95)
    # props: wagon w/ hay, trough, milk cans, coop
    hay = mat('e0b14a', 'noise', scale=3, c2='b8862f', bump=.8)
    box(-1.6, 9.8, .7, 2.6, 1.4, .15, mat('8d5a34', 'wood'))
    for s in (-1, 1):
        tor(-1.6 + s * .9, 9.05, .55, .5, .06, mat('6b4128', 'wood'), (math.pi / 2, 0, 0))
        for a in range(4): box(-1.6 + s * .9, 9.05, .1, .05, .05, .9, mat('6b4128', 'wood'), ry=a * .785)
    for x, z in [(-2.2, .85), (-1.2, .85), (-1.7, 1.45)]: box(x, 9.8, z, .95, 1.1, .6, hay, .1)
    box(4.2, 9.2, 0, .95, .8, .6, hay, .1)
    for x in (10.2, 10.7): cyl(x, 8.8, 0, .2, .55, mat('c8ccd4', metal=.8, rough=.35), r2=.17); cyl(x, 8.8, .55, .12, .14, mat('c8ccd4', metal=.8, rough=.35))
    if not snow:
        gm = mat('6fa03a' if not autumn else 'b09a45', rough=.9)
        for i in range(0 if small else 420):
            x, y = R.uniform(-12, 12), R.uniform(-7, 9)
            if abs(x) < 2.6 and y < 8 or (2.4 < x < 10.3 and .5 < y < 5.4): continue
            cyl(x, y, 0, .035, R.uniform(.14, .34), gm, r2=.003, rot=(R.uniform(-.3, .3), R.uniform(-.3, .3), 0), bev=0, v=5)
        for i in range(46):
            x, y = R.uniform(-12, 12), R.uniform(-4, 8)
            if abs(x) < 2.6 or (2.4 < x < 10.3 and .5 < y < 5.4): continue
            ball(x, y, .3, .06, mat(R.choice(['ffffff', 'ffd34a', 'f08bb0', 'e9604a'])), seg=10); cyl(x, y, 0, .012, .3, gm, bev=0, v=6)


def scarecrow(x, y, z=0, arm=0):
    sh = mat('8a5a9a', 'noise', c2='6d4480'); st = mat('e6bf62', 'noise', scale=4, c2='c0913c', bump=.8); bur = mat('d8b98a', 'noise', scale=3, c2='b8955f')
    box(x, y, z + 1.62, 2.5, .09, .09, mat('8d6138', 'wood')); box(x, y, z + 1.0, .62, .34, .85, sh, .12)
    for s in (-1, 1): box(x + s * .62, y, z + 1.52, .75, .26, .28, sh, .1); ball(x + s * 1.1, y, z + 1.66, .17, st, (1.3, 1, 1)); cyl(x + s * .17, y, z + .35, .15, .7, mat('4a5f8a', 'noise'), bev=.03)
    for s in (-1, 1): box(x + s * .17, y - .08, z + .16, .24, .42, .22, mat('4b2f25', rough=.5), .06)
    ball(x, y, z + 2.2, .36, bur, (1, 1, 1.05)); cyl(x, y, z + 2.38, .72, .05, st, bev=.02); cyl(x, y, z + 2.4, .38, .36, st, r2=.3, bev=.04); cyl(x, y, z + 2.45, .385, .08, mat('a83a2c'), r2=.37)
    for s in (-1, 1): ball(x + s * .13, y - .33, z + 2.26, .055, mat('1f1420', rough=.2))
    for i in range(5): box(x - .16 + i * .08, y - .345, z + 2.03 + abs(i - 2) * .02, .02, .03, .08, mat('1f1420'))
    tor(x, y, z + 1.88, .27, .07, mat('c8452e', 'noise'))


def kitchen(night=False, pot=True):
    wall = mat('3f8f86', 'stripe', scale=.9, c2='4a9c92', rough=.8); room(9, 6, 3.6, wall, mat('c8603a', 'check', scale=1.0, c2='f0dcb8', rough=.35), wains=mat('f2e4c8', 'wood', c2='dcc79c'))
    if night: world('0c1440', '34439a', .25)
    else: world('8fc4ee', 'ffe9c4', .5); light('AREA', (-4.0, -1.0, 3.0), 160, 'ffe0a8', 2.2, (0, 1, .8))
    light('AREA', (0, -3.6, 3.4), 90 if not night else 25, 'ffd9a8', 3, (0, 1.5, 1)); cb = mat('d9582f', 'wood', c2='b5421f', rough=.4); top = mat('b87a43', 'wood', c2='94592c'); br = mat('e8b84a', metal=.9, rough=.3)
    def cabinet(x, w, y=2.6, up=False):
        z, h, d = (2.15, 1.1, .5) if up else (0, 1.0, .8)
        box(x, y + (.15 if up else 0), z, w, d, h, cb)
        n = max(1, round(w / .7))
        for i in range(n):
            cx = x - w / 2 + (i + .5) * w / n; yy = y + (.15 if up else 0) - d / 2 - .02
            box(cx, yy, z + .07, w / n - .08, .05, h - .14, cb, .02); box(cx, yy - .025, z + .17, w / n - .28, .03, h - .34, mat('c94c26', 'wood', c2='a63a1a'), .015); ball(cx + (w / n / 2 - .13) * (1 if i % 2 == 0 else -1), yy - .05, z + h * (.75 if not up else .25), .035, br)
    cabinet(-3.2, 2.4); cabinet(.05, 1.5); cabinet(3.5, 1.9); box(-3.2, 2.58, 1.0, 2.5, .9, .08, top); box(.05, 2.58, 1.0, 1.6, .9, .08, top); box(3.5, 2.58, 1.0, 2.0, .9, .08, top)
    cabinet(-3.6, 1.5, up=True); cabinet(3.6, 1.6, up=True);
    box(0, 2.96, 1.1, 9, .05, .95, mat('f5ead6', 'tile', scale=1.3, c2='ecdcc0', rough=.25), 0)
    window(0, 2.92, 1.45, 1.6, 1.35, glass='24398f' if night else 'a9dcff', emit=1.0 if night else 2.4)
    for s in (-1, 1): box(s * 1.0, 2.82, 1.35, .35, .08, 1.65, mat('f2e4d0', 'stripe', scale=3, c2='d8452b'), .03)
    box(0, 2.8, 2.86, 2.4, .1, .3, mat('f2e4d0', 'stripe', scale=3, c2='d8452b')); pot_plant(-.5, 2.75, 1.45, .8); pot_plant(.45, 2.75, 1.45, .8)
    # stove
    sx = 1.75; en = mat('f4ead8', rough=.25)
    box(sx, 2.55, 0, 1.55, .95, 1.05, en, .05); box(sx, 2.05, .2, 1.1, .05, .5, mat('4a3a40', rough=.2)); box(sx, 2.02, .76, 1.2, .05, .05, mat('d5d8de', metal=.9, rough=.25)); box(sx, 2.55, 1.05, 1.5, .9, .05, mat('2f2a33', rough=.3)); box(sx, 2.92, 1.1, 1.5, .1, .35, en)
    for i in range(4): ball(sx - .5 + i * .33, 2.04, .92, .05, mat('2f2a33'))
    cyl(sx, 2.5, 2.35, .85, .5, en, r2=.35, v=4, rot=(0, 0, math.pi / 4)); box(sx, 2.7, 2.8, .5, .4, .9, en)
    if pot:
        bl = mat('2f66a8', rough=.22); cyl(sx, 2.45, 1.1, .56, .72, bl, bev=.05); tor(sx, 2.45, 1.82, .56, .035, bl); cyl(sx, 2.45, 1.76, .52, .03, mat('d8421f', rough=.3))
        for s in (-1, 1): tor(sx + s * .62, 2.45, 1.55, .12, .035, bl, (math.pi / 2, 0, 0))
    # fridge
    fr = mat('d9ede2', rough=.22); box(-4.0, 1.4, 0, .95, 1.0, 2.0, fr, .14); box(-3.5, 1.4, 1.3, .03, .98, .02, mat('8fa79c')); box(-3.47, 1.05, 1.45, .05, .05, .35, mat('d5d8de', metal=.9, rough=.2)); box(-3.47, 1.05, .8, .05, .05, .4, mat('d5d8de', metal=.9, rough=.2))
    for i, c in enumerate(['e23c22', 'd9a441', '6f9a3f', 'c98a5a']): jar(-2.7 + i * .26, 2.75, 1.08, c)
    box(-3.7, 2.6, 1.08, .5, .3, .3, mat('f0c14a', rough=.25), .07); shelf(-1.75, 2.85, 2.1, 1.0, top)
    for i, c in enumerate(['e23c22', 'c94f3a', 'd9421f', 'e2622a']): jar(-2.1 + i * .23, 2.85, 2.16, c)
    for i in range(7): ball(3.0 + i * .14, 2.45 + (i % 2) * .16, 1.16 + (.11 if i % 3 == 0 else 0), .09, mat('e23c22', rough=.2))
    box(3.4, 2.5, 1.08, 1.05, .5, .06, mat('a86b3a', 'wood')); picture(2.95, 2.96, 2.35, .01, .01)
    cyl(-1.2, 2.5, 1.08, .1, .3, mat('4a7fb0', rough=.3))
    for i in range(5): cyl(-1.2 + (i - 2) * .035, 2.5, 1.3, .012, .35, mat('c08a50', 'wood'), rot=(0, (i - 2) * .12, 0), bev=0);
    pendant(-.2, .2, 2.5, power=170 if night else 60)
    tor(0, .2, .012, 1.8, .03, mat('f0d9a8')); cyl(0, .2, 0, 1.8, .012, mat('b8403a', 'noise', rough=.95, scale=2, c2='962f30'), bev=0)


def kitchen_table():
    t = mat('b06a38', 'wood', c2='8a4c22', rough=.35); box(0, -.55, .82, 3.4, 1.25, .1, t, .03, fg=True)
    for x in (-1.5, 1.5):
        for y in (-1.0, -.1): box(x, y, 0, .13, .13, .82, t, fg=True)
    box(0, -.55, .921, .75, 1.27, .006, mat('f5ead6', 'stripe', scale=2, c2='d8452b'), 0, fg=True)


def bedroom():
    world('0c1440', '3d51b5', .35); room(6.5, 5, 3.2, mat('4a5fa8', 'stripe', scale=.8, c2='5269b4', rough=.85), mat('8a5a3c', 'wood', c2='6b4128', scale=.4))
    planks(-3.2, 3.2, -4, 2.5, .01, mat('9a6640', 'wood', c2='774a2a')); window(0.6, 2.42, 1.0, 1.9, 1.7, glass='2b4bc0', emit=.9)
    for s in (-1, 1): box(.6 + s * 1.25, 2.32, .8, .5, .1, 2.15, mat('c8503c', 'noise', c2='a83d30'), .05)
    box(-2.1, 1.0, .2, 1.5, 2.6, .35, mat('7a4a2c', 'wood')); box(-2.1, 1.0, .5, 1.45, 2.5, .28, mat('e8dcc8'), .12); box(-2.1, .7, .6, 1.52, 1.9, .26, mat('c8893a', 'check', scale=1.6, c2='a3402f'), .12); box(-2.1, 2.0, .75, 1.1, .5, .22, mat('fbf5ea'), .1); box(-2.1, 2.33, .2, 1.6, .12, 1.3, mat('7a4a2c', 'wood'))
    box(-1.0, 2.1, 0, .55, .5, .7, mat('8a5630', 'wood')); lantern(-1.0, 2.1, .7, .9, 14); box(2.6, 2.1, 0, 1.0, .5, 1.6, mat('8a5630', 'wood')); books(2.6, 2.1, 1.6, .9); picture(-2.1, 2.46, 1.9, .7, .5, '3f7a6b')
    light('AREA', (.6, 2.0, 2.0), 60, '6f8cff', 1.6, (.2, -2, .4))


def living():
    room(8, 5.5, 3.4, mat('a8483a', 'stripe', scale=.9, c2='b35242', rough=.85), mat('8a5a3c', 'wood'), wains=mat('6b4128', 'wood', c2='4f2e1e')); planks(-4, 4, -4, 2.75, .01, mat('9a6640', 'wood', c2='774a2a'))
    world('1a2350', '4a5aa0', .3); st = mat('9a8f88', 'brick', scale=1.6, c2='7d726e')
    box(-1.9, 2.5, 0, 2.2, .6, 3.4, st); box(-1.9, 2.18, .1, 1.2, .1, 1.0, mat('1a1016')); box(-1.9, 2.1, 1.35, 2.5, .5, .14, mat('6b4128', 'wood'))
    for i in range(6): cyl(-2.2 + i * .12, 2.12, .15, .09, .3 + (i % 3) * .16, mat('ff8a2a', emit=16), r2=.005, bev=0)
    light('POINT', (-1.9, 1.7, .6), 110, 'ff8a3a', .3)
    for i in range(3): cyl(-2.4 + i * .5, 2.05, 1.05, .1, .3, mat(['c83a2c', '3f7a4b', 'e8e0d0'][i], 'noise'), bev=.03)
    # tree
    for i in range(5): cyl(2.6, 1.8, .4 + i * .42, 1.0 - i * .17, .62, mat('2f6b3c', 'noise', scale=2, bump=.9), r2=.12, bev=0)
    for i in range(46):
        a = i * 2.4; h = i / 46; r = (1.0 - h * .85); ball(2.6 + math.cos(a) * r * .86, 1.8 + math.sin(a) * r * .86, .52 + h * 2.0, .055, mat(R.choice(['ff5a3a', 'ffd24a', '5ac8ff', 'ff8ac0']), emit=5), seg=10)
    ball(2.6, 1.8, 2.72, .12, mat('ffe07a', emit=10))
    for x, y, c, s in [(1.9, 1.0, 'd8452b', .5), (2.5, .8, '3a8f6b', .4), (3.2, 1.0, 'e0a83a', .55)]: box(x, y, 0, s, s, s * .8, mat(c)); box(x, y, 0, s + .01, .08, s * .81, mat('fff0d0'))
    window(.5, 2.7, 1.1, 1.4, 1.5, glass='2b3f9a', emit=.8); cyl(0, -.4, .01, 1.9, .015, mat('4a6b8a', 'noise', scale=2, rough=.95), bev=0); tor(0, -.4, .02, 1.7, .03, mat('f0d9a8'))
    pendant(.4, 0, 2.6, 'e0a83a', 80); light('AREA', (0, -3.4, 3), 45, 'ffc890', 2.5, (0, 1, 1))
def armchair():
    g = mat('4f7a5a', 'noise', scale=2, c2='3d6248', rough=.9); box(-.0, 1.0, .15, 1.3, 1.1, .45, g, .12); box(0, 1.5, .3, 1.35, .35, 1.5, g, .16)
    for s in (-1, 1): box(s * .68, 1.0, .15, .3, 1.15, .8, g, .13)


def hospital():
    world('0c1440', '3d51b5', .35); room(7.5, 5, 3.2, mat('a9d6cc', 'plaster', c2='98c8be'), mat('e6efe6', 'check', scale=.9, c2='b9d9cf', rough=.25), wains=mat('6fb3a6', 'plaster', c2='62a497'))
    window(-1.9, 2.42, 1.2, 1.7, 1.4, glass='26409f', emit=.9); w = mat('f6f3ea', rough=.4); ch = mat('d5d8de', metal=.9, rough=.25)
    for i in range(24): box(-2.7 + (i % 12) * .14, 2.4, 1.25 + (i // 12) * .25, .07, .02, .1, mat('ffd98a', emit=5), 0)
    box(2.0, 1.5, .35, 1.3, 2.0, .3, w, .08); box(2.0, 1.2, .6, 1.34, 1.4, .16, mat('7fb7d8', 'noise'), .06); box(2.0, 2.1, .62, .9, .4, .2, mat('ffffff'), .08); box(2.0, 2.42, .2, 1.35, .08, 1.2, ch)
    for s in (-1, 1): box(2.0 + s * .68, 1.6, .75, .04, .9, .04, ch)
    box(3.2, 2.1, 0, .5, .5, .8, w); cyl(3.2, 2.1, .8, .1, .2, mat('5aa8d8', rough=.1)); pot_plant(3.2, 2.0, .8, 1.0, 'd86a8a')
    box(.35, 2.46, .1, 1.1, .08, 2.2, mat('d8a25a', 'wood')); ball(.75, 2.4, 1.1, .05, ch); cyl(1.0, 1.9, 0, .02, 1.9, ch); box(1.0, 1.9, 1.5, .18, .06, .28, mat('cfe8ff', rough=.1))
    picture(3.2, 2.46, 1.6, .7, .55, 'f0b84a'); box(-3.0, 2.0, 0, .8, .7, .9, mat('e8a05a', 'wood'));
    light('AREA', (0, 0, 3.1), 120, 'fff0d0', 2.4, (0, 0.2, 0)); light('AREA', (0, -3.5, 2.6), 40, 'ffe0c0', 2.5, (0, 1, 1)); box(0, 0, 3.12, 1.6, 1.0, .05, mat('fff6e0', emit=4))
def crib():
    w = mat('f3e2c4', 'wood', c2='dcc298'); bl = mat('8fc7e6', 'noise')
    box(0, -.4, .55, 1.9, 1.0, .1, w); box(0, -.4, .62, 1.8, .9, .16, mat('fdfaf2'), .07);
    box(0, -.92, .5, 2.0, .06, .1, w, fg=True); box(0, -.92, 1.05, 2.0, .08, .08, w, fg=True); box(0, .12, 1.2, 2.0, .06, .08, w)
    for i in range(13): cyl(-.94 + i * .157, -.92, .55, .022, .52, w, bev=0, fg=True); cyl(-.94 + i * .157, .12, .55, .022, .68, w, bev=0)
    for s in (-1, 1): box(s * 1.0, -.92, 0, .1, .1, 1.25, w, fg=True); box(s * 1.0, .12, 0, .1, .1, 1.4, w); ball(s * 1.0, -.92, 1.3, .08, bl, fg=True); ball(s * 1.0, .12, 1.45, .08, bl)


def laundry():
    world('8fc4ee', 'ffe9c4', .5); room(6, 4, 3, mat('e0b75a', 'stripe', scale=.8, c2='e8c26a'), mat('5a8fa0', 'check', scale=1.2, c2='e8efe6', rough=.25)); w = mat('f4f4ee', rough=.2)
    box(0, 1.4, 0, 1.3, 1.1, 1.35, w, .07); tor(0, .84, .68, .42, .06, mat('c8ccd4', metal=.8, rough=.3), (math.pi / 2, 0, 0)); cyl(0, .86, .29, .4, .05, mat('3a5f80', rough=.05), rot=(math.pi / 2, 0, 0)); ball(0, .87, .68, .39, mat('38586f', rough=.08), (1, .15, 1)); box(0, .84, 1.12, 1.2, .04, .16, mat('dfe4e4'))
    for x in (-.4, -.2, .4): cyl(x, .8, 1.17, .05, .05, mat('d8452b'), rot=(math.pi / 2, 0, 0))
    box(1.6, 1.4, 0, 1.2, 1.1, 1.35, w, .07); box(0.6, 1.85, 2.0, 3.6, .35, .07, mat('a86b3a', 'wood'))
    for i, c in enumerate(['4a90c8', 'e2622a', '6fae5a', 'f0c14a']): box(-.6 + i * .45, 1.85, 2.07, .28, .2, .42, mat(c, rough=.4), .04)
    window(-1.9, 1.92, 1.2, 1.1, 1.2, emit=2.2); cyl(-1.9, 1.0, 0, .45, .6, mat('d9b27a', 'noise', scale=5), r2=.55); [ball(-1.9 + R.uniform(-.25, .25), 1.0 + R.uniform(-.2, .2), .65, .25, mat(c, 'noise')) for c in ('e8e0d0', '4a7fb0', 'd8452b', 'e0a83a')]
    light('AREA', (-2.5, -1.5, 2.6), 130, 'ffe6b8', 2, (0, 1, .7)); light('AREA', (2, -2.5, 2.8), 50, 'ffd9a8', 2, (0, 1, 1))


def barn_in(storm=True):
    wd = mat('9a5f38', 'wood', c2='6f3f24', scale=.5); world('1b2238', '4b5b78', .3); box(0, 0, -.1, 12, 14, .1, mat('b98f55', 'dirt', scale=2, c2='8f6a3a'), 0)
    n = 26
    for i in range(n):
        x = -5 + (i + .5) * 10 / n
        if abs(x) > 1.7: box(x, 3.0, 0, 10 / n - .015, .12, 4.6, wd, .015)
        else: box(x, 3.0, 3.3, 10 / n - .015, .12, 1.3, wd, .015)
    for s in (-1, 1):
        for i in range(20): box(s * 5, -4 + i * .37, 0, .12, .355, 4.6, wd, .015)
        box(s * 1.8, 2.9, 0, .22, .25, 3.4, mat('6b4128', 'wood')); box(s * 3.4, 0, 0, .3, .3, 4.6, mat('6b4128', 'wood')); box(s * 2.7, .02, 3.3, 1.9, .2, .2, mat('6b4128', 'wood'), ry=s * -.8)
    for y in (-2, 0, 2): box(0, y, 4.3, 10, .28, .28, mat('6b4128', 'wood'))
    box(0, 2.9, 3.3, 3.9, .28, .22, mat('6b4128', 'wood')); hay = mat('e0b14a', 'noise', scale=3, c2='b8862f', bump=.8)
    for x, y, z in [(-4, 2, 0), (-4, 2, .6), (-3.0, 2.2, 0), (4, 2.2, 0), (4, 2.2, .6), (4, 1.2, 0), (-4.1, 1.0, 0)]: box(x, y, z, 1.0, .85, .58, hay, .1)
    lantern(-1.95, 2.6, 2.3, 1.3, 90); lantern(2.6, 1.0, 3.2, 1.3, 120); tor(3.2, 2.9, 2.2, .32, .06, mat('8a8a90', metal=.7, rough=.4), (math.pi / 2, 0, 0)); light('AREA', (0, -4, 3.5), 45, 'ffb878', 3, (0, 2, 1))
    d = mat('a03226', 'wood', c2='7c241f'); t = mat('f0dfbf', 'wood', c2='dcc59b')
    for s in (-1, 1):
        for i in range(5): box(s * (.17 + i * .335), 2.98, .05, .32, .1, 3.2, d, .015)
        box(s * .84, 2.9, .35, 1.6, .08, .2, t); box(s * .84, 2.9, 2.7, 1.6, .08, .2, t); box(s * .84, 2.9, 1.5, 2.9, .07, .18, t, ry=s * 1.0)
    if storm: light('AREA', (0, 4.2, 2), 200, '7f9cff', 3, (0, 0, 1))
    else: light('AREA', (0, 5, 3), 500, 'ffc070', 3, (0, 0, .5)); light('AREA', (-3, -3, 4), 120, 'ffd9a0', 3, (0, 2, 0))


def gym():
    world('8fc4ee', 'ffe9c4', .4); wall = mat('e9d3a6', 'brick', scale=1.0, c2='dcc391'); box(0, 7, 0, 22, .2, 8, wall, 0)
    for s in (-1, 1): box(s * 10, 0, 0, .2, 14, 8, wall, 0)
    box(0, 6.88, 0, 22, .1, 1.8, mat('2f66a8', rough=.6), .03); planks(-10, 10, -6, 7, .01, mat('d99a55', 'wood', c2='c07f3d', rough=.18), .3); fl = mat('f7f0e0', rough=.3)
    tor(0, 1.5, .012, 1.9, .05, mat('d8452b', rough=.3)); box(0, 1.5, .008, 20, .1, .008, fl, 0)
    for s in (-1, 1): tor(s * 7, 4.0, .012, 1.4, .05, fl)
    # hoop
    box(4.6, 6.5, 3.6, 1.9, .08, 1.3, mat('fbfbf6', rough=.2)); box(4.6, 6.44, 3.8, .7, .04, .5, mat('d8452b'), 0); box(4.6, 6.42, 3.85, .6, .05, .4, mat('fbfbf6'), 0); tor(4.6, 6.05, 3.75, .33, .03, mat('e2622a', rough=.3))
    for i in range(12): a = i * .5236; cyl(4.6 + math.cos(a) * .27, 6.05 + math.sin(a) * .27, 3.25, .01, .5, mat('f5f5f0'), bev=0, v=6)
    for i in range(5): window(-8 + i * 4, 6.88, 5.0, 2.6, 1.6, glass='bfe6ff', emit=3)
    for r in range(4): box(-6, 6.2 - r * .6, .3 + (3 - r) * -.0 + (3 - r) * .42 * 0 + (3 - r) * .4, 6.5, .5, .08, mat('b5723a', 'wood')); [box(-6 + s * 3, 6.2 - r * .6, 0, .08, .08, .3 + (3 - r) * .4, mat('4a5f7a', metal=.5)) for s in (-1, 0, 1)]
    for i, c in enumerate(['d8452b', '2f66a8', 'e0a83a']): poly([(-2 + i * 1.4, 6.8, 4.4), (-1.0 + i * 1.4, 6.8, 4.4), (-1.5 + i * 1.4, 6.8, 2.9)], [(0, 1, 2)], mat(c))
    cyl(8.6, 5.6, 0, .55, .9, mat('4a5f7a', metal=.4)); [ball(8.6 + R.uniform(-.35, .35), 5.6 + R.uniform(-.3, .3), .95 + i * .05, .2, mat(R.choice(['d8452b', 'e2622a', '3a8f6b']))) for i in range(6)]
    light('AREA', (-5, 5, 7), 700, 'fff0cc', 5, (0, 1, 0)); light('AREA', (4, -4, 7), 500, 'ffe6c0', 5, (0, 2, 1))


def hallway():
    world('8fc4ee', 'ffe9c4', .4); box(0, 3, 0, 14, .2, 3.6, mat('f0e2c4', 'plaster', c2='e6d5b2'), 0); box(0, 0, -.1, 14, 10, .1, mat('d9d0c0', 'check', scale=.9, c2='8fb0a8', rough=.2), 0)
    for i in range(16):
        x = -6 + i * .72
        if 6 <= i <= 8: continue
        box(x, 2.7, .1, .7, .5, 2.2, mat(['3a7fb0', '3a7fb0', 'e0a83a'][i % 3], rough=.35), .03)
        for k in range(4): box(x, 2.43, 1.75 + k * .1, .4, .03, .03, mat('24506f'), 0)
        box(x + .22, 2.43, 1.2, .06, .05, .18, mat('d5d8de', metal=.9, rough=.2))
    box(-1.0, 2.88, 0, 1.6, .1, 2.4, mat('b5723a', 'wood')); box(-1.0, 2.82, 1.3, .9, .04, .8, mat('bfe6ff', emit=1.4)); box(0, 2.88, 2.75, 14, .06, .3, mat('d8452b'));
    light('AREA', (-3, -1, 3.4), 160, 'fff0d0', 2, (0, 1, 0)); light('AREA', (4, -1, 3.4), 160, 'fff0d0', 2, (0, 1, 0))


def house(x, y, w, d, h, c, roofc='8a4a40', rz=0, snow=False, shop=None, lit=True, z=0):
    wall = mat(c, 'plaster', c2=None, scale=.4); before = set(bpy.context.scene.objects)
    box(0, 0, 0, w, d, h, wall, .03); tim = mat('6b4128', 'wood', c2='4f2e1e')
    # gable to street (front = -y)
    m = mat(roofc if not snow else 'f1f5ff', 'brick' if not snow else 'snow', scale=1.4, c2='6d3834' if not snow else None); a, b = w / 2 + .25, d / 2 + .3; rh = w * .62
    poly([(-a, -b, h), (0, -b, h + rh), (0, b, h + rh), (-a, b, h)], [(0, 1, 2, 3)], m); poly([(a, -b, h), (0, -b, h + rh), (0, b, h + rh), (a, b, h)], [(0, 1, 2, 3)], m); poly([(-w / 2, -d / 2, h), (w / 2, -d / 2, h), (0, -d / 2, h + rh * .96)], [(0, 1, 2)], wall)
    for s in (-1, 1): L = math.hypot(a, rh); box(s * a / 2, -b, h + rh / 2 - .1, L, .1, .2, mat('fff4dc', 'wood'), ry=s * math.atan2(rh, a))
    for s in (-1, 1): box(s * (w / 2 - .08), -d / 2 - .03, 0, .16, .08, h, tim)
    box(0, -d / 2 - .03, h - .12, w, .08, .16, tim); box(0, -d / 2 - .03, 2.6, w, .08, .16, tim)
    e = 3.0 if lit else .6; gl = 'ffcf78' if lit else 'a9d4ee'
    fl = int((h - 2.8) / 1.9)
    for f in range(max(1, fl)):
        for s in (-1, 1): window(s * w * .24, -d / 2 - .02, 3.1 + f * 1.9, w * .2, 1.0, glass=gl, emit=e); box(s * w * .24, -d / 2 - .2, 2.95 + f * 1.9, w * .24, .25, .18, mat('8d5a34', 'wood')); [ball(s * w * .24 + k * .13, -d / 2 - .25, 3.18 + f * 1.9, .09, mat(R.choice(['e9604a', 'f08bb0', 'ffd34a', 'ffffff'])), seg=10) for k in (-2, -1, 0, 1, 2) if not snow]
    if shop:
        window(-w * .16, -d / 2 - .02, .7, w * .5, 1.4, glass='ffdf9a', emit=1.6); box(w * .33, -d / 2 - .04, 0, .9, .1, 2.1, mat('3f6f5f', 'wood'))
        n = 9;
        for i in range(n): poly([(-w / 2 + i * w / n, -d / 2, 2.6), (-w / 2 + (i + 1) * w / n, -d / 2, 2.6), (-w / 2 + (i + 1) * w / n, -d / 2 - .95, 2.2), (-w / 2 + i * w / n, -d / 2 - .95, 2.2)], [(0, 1, 2, 3)], mat(shop if i % 2 else 'fbf1de'))
    else:
        box(0, -d / 2 - .04, 0, 1.0, .1, 2.1, mat(R.choice(['3f6f5f', '8a3f35', '3a5f8a']), 'wood'));
        for s in (-1, 1): window(s * w * .32, -d / 2 - .02, .9, w * .18, 1.1, glass=gl, emit=e)
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z')
    bpy.context.view_layer.update()
    for o in set(bpy.context.scene.objects) - before: o.matrix_world = M @ o.matrix_world


def bunting(x0, y0, z0, x1, y1, z1, n=16, sag=.8, sc=1):
    p = None
    for i in range(n + 1):
        t = i / n; q = Vector((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z0 + (z1 - z0) * t - sag * 4 * t * (1 - t)))
        if p:
            d = (q - p); mid = (p + q) / 2; poly([tuple(p), tuple(p + d * .8), tuple(p + d * .4 + Vector((0, 0, -.42 * sc)))], [(0, 1, 2)], mat(['d8452b', 'ffd34a', '3a8f9b', 'fbf1de'][i % 4], rough=.8))
        p = q


def village(sk='day', snow=False, fair=True, slope=.11):
    """Church Street climbs along +y from the square."""
    sky(sk); lit = sk in ('sunset', 'night')
    if sk == 'day': clouds(y=170)
    if sk == 'sunset': clouds('ffb58a', y=170, e=.6)
    zz = lambda y: max(0, y - 6) * slope
    road = mat('b9a08a' if not snow else 'eaf0fd', 'cobble' if not snow else 'snow', scale=1.1, c2='a08772' if not snow else None)
    box(0, -9, -.3, 60, 30, .3, road, 0); L = 80; poly([(-30, 6, 0), (30, 6, 0), (30, 6 + L, L * slope), (-30, 6 + L, L * slope)], [(0, 1, 2, 3)], road)
    cs = ['f0c98f', 'e59a6b', 'f3e2c0', 'd97b62', 'a9c2a4', 'e8b75f', 'c9a0a8']; roofs = ['8a4a40', '7a4a5a', 'a8553e', '5f5a78']
    for i in range(9):
        y = 9 + i * 5.4
        for s in (-1, 1): house(s * (6.6 + (i % 2) * .3), y, 4.8, 5, 4.6 + (i * 7 % 3) * .9, cs[(i * 2 + (s > 0) * 3) % 7], roofs[(i + (s > 0)) % 4], rz=s * -math.pi / 2 * -1 if False else (math.pi / 2 if s > 0 else -math.pi / 2) * -1, snow=snow, shop=['d8452b', '3a8f9b', None, 'e0a83a'][(i + (s > 0)) % 4], lit=lit, z=zz(y) - .3)
    # church on top
    cy = 62; box(0, cy, zz(cy), 7, 7, 9, mat('ecdcc0', 'brick', scale=.8, c2='d8c4a0')); cyl(0, cy, zz(cy) + 9, 5.2, 11, mat('5f5a78' if not snow else 'f1f5ff', 'noise'), r2=.1, v=4, rot=(0, 0, math.pi / 4), bev=0); cyl(0, cy - 3.6, zz(cy) + 5.6, 1.3, .15, mat('fff4dc', emit=.6), rot=(math.pi / 2, 0, 0));
    ball(-40, 110, 0, 1, mat('6f9a4a' if not snow else 'e6edfb', 'grass' if not snow else 'snow', scale=.1), (55, 30, 24), seg=48); ball(40, 120, 0, 1, mat('5f8a4f' if not snow else 'dbe5f8', 'grass' if not snow else 'snow', scale=.1), (60, 30, 28), seg=48)
    for x, y in [(-9.5, 3), (10, 2.6), (-14, 0), (14, -1)]: tree(x, y, 0, 1.3, R.choice(['d9822b', 'e0a83a', 'c9552b']) if not snow else '6b7f8f', snow=snow)
    for s in (-1, 1):
        for y in (4.5, 15, 26): cyl(s * 3.9, y, zz(y), .06, 3.0, mat('2f2a33', metal=.5)); ball(s * 3.9, y, zz(y) + 3.1, .2, mat('ffdf9a', emit=10 if lit else 1.5)); lit and light('POINT', (s * 3.7, y, zz(y) + 3), 60, 'ffb860', .2)
    if fair:
        for k, y in enumerate((5, 12, 20, 29, 38)): bunting(-4.6, y, 5.0 + zz(y), 4.6, y, 5.2 + zz(y))
        for s, c in ((-1, 'd8452b'), (1, '3a8f9b')): stall(s * 7.5, 2.5, c)
        hay = mat('e0b14a', 'noise', scale=3, c2='b8862f', bump=.8); [box(x, y, 0, 1.0, .6, .55, hay, .1, rz=r) for x, y, r in [(-4.6, 1.2, .3), (4.9, .6, -.4), (5.4, 1.4, .1)]]
        pm = mat('e8812a', 'noise', rough=.4); [pumpkin(x, y, 0, s) for x, y, s in [(-4.4, .4, .3), (-3.9, .7, .22), (4.4, -.1, .34), (5.7, .5, .26), (-5.4, .6, .36)]]


def stall(x, y, c, w=3.4):
    wd = mat('a86b3a', 'wood'); box(x, y - .6, 0, w, .7, 1.0, wd); box(x, y - .62, 1.0, w + .2, .85, .07, mat('f5ead6', 'noise'))
    for s in (-1, 1): box(x + s * w / 2, y - .9, 0, .1, .1, 2.6, wd); box(x + s * w / 2, y + .8, 0, .1, .1, 3.1, wd)
    n = 10
    for i in range(n): a0, a1 = x - w / 2 - .15 + i * (w + .3) / n, x - w / 2 - .15 + (i + 1) * (w + .3) / n; poly([(a0, y + .9, 3.15), (a1, y + .9, 3.15), (a1, y - 1.25, 2.5), (a0, y - 1.25, 2.5)], [(0, 1, 2, 3)], mat(c if i % 2 else 'fbf1de')); poly([(a0, y - 1.25, 2.5), (a1, y - 1.25, 2.5), ((a0 + a1) / 2, y - 1.25, 2.22)], [(0, 1, 2)], mat(c if i % 2 else 'fbf1de'))
    for i in range(6): cyl(x - w / 2 + .35 + i * .54, y - .65, 1.07, .2, .1, mat('d99a4a', 'noise'), r2=.23)


def pumpkin(x, y, z, r, fg=False):
    m = mat('ee7f22', 'noise', rough=.35, scale=.8, c2='d9621a')
    for i in range(12): a = i * math.pi / 6; ball(x + math.cos(a) * r * .5, y + math.sin(a) * r * .5, z + r * .78, r * .62, m, (1, 1, 1.2), fg=fg, seg=20)
    cyl(x, y, z + r * 1.4, r * .13, r * .4, mat('6f8a3a', 'wood'), r2=r * .08, rot=(.2, .1, 0))


def armory():
    world('3a3560', '6a4a5a', .5); st = mat('8f8a94', 'brick', scale=.9, c2='6f6a78', rough=.85)
    box(0, 5, 0, 16, .3, 5, st, 0); [box(s * 5.2, 0, 0, .3, 14, 5, st, 0) for s in (-1, 1)]; box(0, 0, -.1, 16, 16, .1, mat('77707c', 'cobble', scale=.7, c2='5f5968'), 0); wd = mat('6b4128', 'wood')
    for y in (-3, 0, 3): box(0, y, 4.4, 11, .3, .35, wd); [box(s * 4.9, y, 0, .35, .35, 4.6, wd) for s in (-1, 1)]
    steel = mat('c4cad6', metal=.6, rough=.3); dst = mat('8f97a8', metal=.6, rough=.35); gold = mat('e0a83a', metal=.9, rough=.3)
    def suit(x, y, s, plume, rz=0):
        b = set(bpy.context.scene.objects); cyl(0, 0, 0, .4, .12, wd); [cyl(k * .15, 0, .12, .11, .85, steel, r2=.13) for k in (-1, 1)]; ball(0, 0, 1.35, .36, steel, (1, .75, 1.25)); box(0, 0, .92, .62, .45, .22, dst, .08); [ball(k * .42, 0, 1.62, .2, steel) for k in (-1, 1)]; [cyl(k * .47, 0, .95, .09, .6, dst) for k in (-1, 1)]; [ball(k * .47, -.03, .92, .12, steel) for k in (-1, 1)]
        ball(0, 0, 2.0, .27, steel, (1, 1, 1.1)); box(0, -.24, 1.98, .36, .1, .05, mat('15101c')); box(0, -.27, 1.78, .04, .06, .4, gold); cyl(0, .02, 2.28, .07, .4, mat(plume, 'noise'), r2=.12, rot=(-.3, 0, 0)); cyl(0, -.42, 1.0, .33, .05, mat(plume, rough=.35), rot=(math.pi / 2, 0, 0)); tor(0, -.45, 1.025, .33, .035, gold, (math.pi / 2, 0, 0)); ball(0, -.46, 1.025, .08, gold)
        M = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Scale(s, 4); bpy.context.view_layer.update()
        for o in set(bpy.context.scene.objects) - b: o.matrix_world = M @ o.matrix_world
    pc = ['c83a2c', '3a5f8a', 'e0a83a', '3f7a4b', '7a4a7f']
    for i in range(5): suit(-3.6, 3.4 - i * 1.5, 1, pc[i % 5], .9);
    for i in range(5): suit(3.6, 3.4 - i * 1.5, 1, pc[(i + 2) % 5], -.9)
    suit(0, 3.7, .92, 'c83a2c'); light('AREA', (0, -3, 4.2), 260, 'ffb87a', 4, (0, 3, 1)); light('AREA', (-3, 1, 4.2), 120, 'ffa860', 2.5, (-3, 1, 0)); light('AREA', (3, 1, 4.2), 120, 'ffa860', 2.5, (3, 1, 0)); light('SPOT', (0, 1.5, 4.3), 900, 'ffd48a', .3, (0, 3.7, 1), 40)
    for s in (-1, 1): picture(s * 1.9, 4.82, 1.7, 1.2, 1.5, ['b98a4a', '8a6a4a'][s > 0], frame='c8963a')
    for x, y in [(-4.7, 1.5), (4.7, 1.5), (-1.05, 4.7), (1.05, 4.7), (-4.7, -1.5), (4.7, -1.5)]:
        cyl(x, y, 2.1, .06, .5, wd); [cyl(x + R.uniform(-.03, .03), y, 2.6 + k * .06, .09 - k * .02, .3, mat('ff9a2a', emit=20), r2=.005, bev=0) for k in range(3)]; light('POINT', (x * .95, y - .2, 2.8), 70, 'ff9540', .15)


def paintings():
    armory()


def ridge(sk='night'):
    sky(sk); box(0, 60, -14, 400, 300, .3, mat('2f4a4a', 'grass', scale=.1, c2='24394a'), 0); g = mat('4a7a48', 'grass', scale=.6, c2='35603f'); ball(0, 0, -6, 1, g, (26, 9, 6), seg=64)
    if sk == 'night':
        st = mat('ffffff', emit=8); [ball(R.uniform(-150, 150), 190, R.uniform(4, 110), R.uniform(.12, .34), st, seg=8) for i in range(260)]; ball(38, 180, 62, 9, mat('fff6d8', emit=5))
        [(box(x, y, -13.7, 2.6, 2, 1.7, mat('3a4468'), 0), prism(x, y, -12.0, 3.0, 2.4, 1.3, mat('2a3154'), .1), [box(x + q * .65, y - 1.05, -13.1, .62, .1, .7, mat('ffcf6a', emit=9), 0) for q in (-1, 1)]) for x, y in [(R.gauss(-6, 24), R.uniform(34, 100)) for i in range(75)]]
    for i in range(300): cyl(R.uniform(-12, 12), R.uniform(-5, 2), R.uniform(-.55, -.25), .03, R.uniform(.35, .6), mat('5a8f55', rough=.9), r2=.003, rot=(R.uniform(-.3, .3), R.uniform(-.3, .3), 0), bev=0, v=5)
    tree(-7.5, 1.5, -.5, 1.4, '3f6b45'); fence(4, 1.5, 11, .5, -.55, c='b9a487')


# ---------------------------------------------------------------- shots
def S(build, c, **k): return dict(build=build, cam=c, **k)
F = lambda *a, **k: (lambda: farm(*a, **k))
def also(*fs): return lambda: [f() for f in fs]
SHOTS = {
    'hosp': S(also(hospital, crib), dict(loc=(0, -6.6, 1.75), tgt=(0, 0, 1.35), lens=38)),
    'hosp_cu': S(also(hospital, crib), dict(loc=(.2, -3.6, 2.0), tgt=(0, 0, 1.15), lens=36, dof=3.0)),
    'hosp_mom': S(hospital, dict(loc=(.6, -2.6, 1.7), tgt=(2.0, 1.8, 1.25), lens=38, dof=3.6)),
    'yard': S(F('morning'), dict(loc=(0, -9, 2.3), tgt=(0, 6, 2.0), lens=30)),
    'yard_low': S(F('day'), dict(loc=(-1, -5.5, 1.1), tgt=(-4.5, 7, 1.7), lens=34, dof=8, f=2.8)),
    'yard_cu': S(F('day'), dict(loc=(-2, -1, 1.5), tgt=(-5.8, 8, 1.6), lens=50, dof=3, f=1.4)),
    'yard_cu2': S(F('day'), dict(loc=(2, -2, 1.5), tgt=(9, 9, 1.8), lens=50, dof=3, f=1.4)),
    'yard_fall': S(F('sunset', autumn=True), dict(loc=(0, -9, 2.3), tgt=(0, 6, 2.0), lens=30)),
    'yard_fallcu': S(F('sunset', autumn=True), dict(loc=(-2, -1, 1.5), tgt=(-5.8, 8, 1.6), lens=50, dof=3, f=1.4)),
    'yard_winter': S(F('winter', snow=True), dict(loc=(0, -9, 2.0), tgt=(-1, 6, 1.9), lens=32)),
    'valley': S(F('sunset', autumn=False, scare=False), dict(loc=(0, 21, 2.2), tgt=(0, 60, 5.2), lens=30)),
    'patch': S(F('day', scare=False), dict(loc=(6.2, -4.6, 1.75), tgt=(6.2, 6, 1.55), lens=32)),
    'patch_cu': S(F('day', scare=False), dict(loc=(6.0, -.6, 1.7), tgt=(6.6, 6, 1.6), lens=42, dof=3.2, f=1.8)),
    'patch_morn': S(F('morning', scare=False), dict(loc=(6.2, -4.6, 1.75), tgt=(6.2, 6, 1.55), lens=32)),
    'patch_night': S(F('night', scare=False), dict(loc=(4.6, -5.4, 2.3), tgt=(5.6, 8, 2.8), lens=30)),
    'farm_night': S(F('night', scare=False), dict(loc=(0, -11, 2.6), tgt=(0, 6, 3.6), lens=28)),
    'farm_storm': S(F('storm', scare=False, small=True), dict(loc=(2.2, -6.5, 2.0), tgt=(6.0, 9, 3.6), lens=30), exp=1.9),
    'farm_dawn': S(F('morning', scare=False), dict(loc=(2.6, -5.0, 1.8), tgt=(6.6, 9, 3.2), lens=30)),
    'hillroad': S(F('sunset', autumn=True, scare=False), dict(loc=(-1, -12, 1.7), tgt=(-9.5, 9, 2.2), lens=30)),
    'kitchen': S(also(kitchen, kitchen_table), dict(loc=(0, -5.4, 1.75), tgt=(0, 1, 1.4), lens=34)),
    'kit_stove': S(kitchen, dict(loc=(1.2, -2.6, 1.6), tgt=(1.5, 2.5, 1.5), lens=34)),
    'kit_cu': S(kitchen, dict(loc=(-.6, -2.0, 1.65), tgt=(-1.6, 2.5, 1.6), lens=42, dof=2.2, f=1.6)),
    'kit_cu2': S(kitchen, dict(loc=(1.6, -2.0, 1.65), tgt=(3.0, 2.5, 1.65), lens=42, dof=2.2, f=1.6)),
    'kit_table': S(also(kitchen, kitchen_table), dict(loc=(.5, -4.0, 1.55), tgt=(.1, 1, 1.25), lens=40)),
    'bed': S(bedroom, dict(loc=(.3, -3.6, 1.55), tgt=(0, 2, 1.45), lens=32)),
    'bed_win': S(bedroom, dict(loc=(.5, -.9, 1.7), tgt=(.6, 2.4, 1.75), lens=34)),
    'living': S(also(living, armchair), dict(loc=(0, -4.4, 1.6), tgt=(.1, 1.5, 1.3), lens=32)),
    'living_cu': S(living, dict(loc=(1.0, -1.6, 1.5), tgt=(2.0, 2.5, 1.5), lens=40, dof=2.2, f=1.6)),
    'laundry': S(laundry, dict(loc=(-.2, -3.4, 1.45), tgt=(-.1, 1.5, 1.2), lens=34)),
    'barn': S(barn_in, dict(loc=(0, -4.2, 1.7), tgt=(0, 3, 1.75), lens=30)),
    'barn_cu': S(barn_in, dict(loc=(-.4, -1.0, 1.6), tgt=(0.3, 3, 1.6), lens=36, dof=2.4, f=2)),
    'barn_dawn': S(lambda: barn_in(False), dict(loc=(0, -4.2, 1.5), tgt=(-1.2, 3, 1.4), lens=30)),
    'gym': S(gym, dict(loc=(0, -7.5, 1.9), tgt=(0, 5, 2.2), lens=30)),
    'gym_cu': S(gym, dict(loc=(-1.5, -2.5, 1.7), tgt=(-4.5, 6, 2.0), lens=45, dof=3, f=1.4)),
    'gym_cu2': S(gym, dict(loc=(1.5, -2.5, 1.7), tgt=(4.4, 6, 2.6), lens=42, dof=3, f=1.8)),
    'gym_hoop': S(gym, dict(loc=(3.4, 1.5, 2.6), tgt=(4.6, 6.2, 3.8), lens=40)),
    'hall': S(hallway, dict(loc=(0, -3.4, 1.6), tgt=(-.2, 3, 1.5), lens=32)),
    'hall_cu': S(hallway, dict(loc=(2, -1.2, 1.6), tgt=(2.8, 3, 1.6), lens=40, dof=2.5, f=1.6)),
    'armory': S(armory, dict(loc=(0, -5.4, 1.8), tgt=(0, 4, 1.75), lens=28)),
    'armory_cu': S(armory, dict(loc=(-.6, -.6, 1.6), tgt=(-2.4, 4.6, 1.7), lens=40, dof=2.4, f=1.8)),
    'armory_cu2': S(armory, dict(loc=(.6, -.6, 1.6), tgt=(2.6, 4.6, 1.7), lens=40, dof=2.4, f=1.8)),
    'ridge': S(ridge, dict(loc=(0, -8.5, 1.5), tgt=(0, 20, 1.2), lens=32)),
    'ridge_cu': S(ridge, dict(loc=(0, -5, 1.6), tgt=(1.5, 30, 1.0), lens=45, dof=5, f=1.2)),
    'fair': S(lambda: village('day'), dict(loc=(0, -9, 2.4), tgt=(0, 12, 2.9), lens=28)),
    'fair_cu': S(lambda: village('day'), dict(loc=(-2.5, -3.5, 1.6), tgt=(-7.5, 5, 1.9), lens=42, dof=3, f=1.4)),
    'fair_cu2': S(lambda: village('day'), dict(loc=(2.5, -3.5, 1.6), tgt=(7.8, 5, 1.9), lens=42, dof=3, f=1.4)),
    'fair_sun': S(lambda: village('sunset'), dict(loc=(0, -9, 2.2), tgt=(0, 12, 2.7), lens=28)),
    'fair_suncu': S(lambda: village('sunset'), dict(loc=(-2.5, -3.5, 1.6), tgt=(-7.5, 5, 1.9), lens=42, dof=3, f=1.4)),
    'fair_suncu2': S(lambda: village('sunset'), dict(loc=(2.5, -3.5, 1.6), tgt=(7.8, 5, 1.9), lens=42, dof=3, f=1.4)),
    'street_up': S(lambda: village('sunset'), dict(loc=(0, 1.5, .75), tgt=(0, 30, 5.4), lens=34)),
    'street_top': S(lambda: village('sunset'), dict(loc=(0, 40, 6.6), tgt=(0, 56, 8.2), lens=30)),
    'street_down': S(lambda: village('sunset'), dict(loc=(0, 40, 9.2), tgt=(0, 6, 1.2), lens=30)),
    'fair_night': S(lambda: village('night'), dict(loc=(0, -9, 2.2), tgt=(0, 12, 2.7), lens=28)),
    'snow_st': S(lambda: village('winter', snow=True, fair=False), dict(loc=(0, -9, 2.2), tgt=(0, 12, 2.7), lens=28)),
    'snow_cu': S(lambda: village('winter', snow=True, fair=False), dict(loc=(-1.5, -4, 1.5), tgt=(-4, 7, 2.0), lens=42, dof=3, f=1.4)),
}


def render(name):
    global FG
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); FG = set(); R.seed(7)
    s = bpy.context.scene; sh = SHOTS[name]; sh['build'](); cam(**sh['cam'])
    s.render.engine = 'CYCLES'; s.cycles.samples = 12 if DRAFT else 18; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .04; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2; s.cycles.transmission_bounces = 1; s.cycles.sample_clamp_indirect = 4; s.cycles.caustics_reflective = False
    s.render.resolution_x, s.render.resolution_y = (640, 360) if DRAFT else (1536, 864); s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Punchy'; s.view_settings.exposure = sh.get('exp', .5)
    s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 94; s.render.filepath = f'{OUT}/{name}.jpg'; bpy.ops.render.render(write_still=True)
    if FG:
        for o in s.objects:
            if o.type == 'MESH' and o not in FG: o.visible_camera = False
        s.render.film_transparent = True; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.filepath = f'{OUT}/{name}_fg.png'; bpy.ops.render.render(write_still=True)


if NAMES == ['list']: print('SHOTS', ' '.join(SHOTS))
else:
    for nm in NAMES:
        if DRAFT or not os.path.exists(f'{OUT}/{nm}.jpg'): render(nm); print('OK', nm, flush=True)
