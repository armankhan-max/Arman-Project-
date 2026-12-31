"""lib_a: shared helpers for the interior sets (shop, kitchen, hosp, wait, bath, bedroom)."""
import bpy, bmesh, math, random, json, os, sys, time, argparse
import numpy as np
from mathutils import Matrix, Vector, noise, Euler
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RW, RH = 2304, 1296
R = random.Random(7)
pi = math.pi

# ------------------------------------------------------------------ scene
_stack = [Matrix.Identity(4)]
_tags = ['']
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _stack[:] = [Matrix.Identity(4)]; _tags[:] = ['']; _mats.clear()
class At:
    def __init__(s, x=0, y=0, z=0, rz=0, rx=0, ry=0, sc=1):
        s.m = Matrix.Translation((x, y, z)) @ Euler((rx, ry, rz)).to_matrix().to_4x4() @ Matrix.Scale(sc, 4)
    def __enter__(s): _stack.append(_stack[-1] @ s.m)
    def __exit__(s, *a): _stack.pop()
class Tag:
    def __init__(s, t): s.t = t
    def __enter__(s): _tags.append(s.t)
    def __exit__(s, *a): _tags.pop()

def _link(o, loc=(0, 0, 0), rot=(0, 0, 0)):
    bpy.context.scene.collection.objects.link(o)
    o.matrix_world = _stack[-1] @ Matrix.Translation(loc) @ Euler(rot).to_matrix().to_4x4()
    o['tag'] = _tags[-1]
    return o
def _obj(bm, mat, loc, rot, bev=0, seg=2, smooth=True, sub=0):
    me = bpy.data.meshes.new('m'); bm.to_mesh(me); bm.free()
    if smooth:
        me.shade_smooth()
        me.set_sharp_from_angle(angle=math.radians(40))
    o = bpy.data.objects.new('o', me)
    if mat: me.materials.append(mat)
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.harden_normals = True
    if sub:
        s = o.modifiers.new('s', 'SUBSURF'); s.levels = sub; s.render_levels = sub
    return _link(o, loc, rot)

def box(w, d, h, mat, x=0, y=0, z=0, bev=.008, rot=(0, 0, 0), seg=2, taper=1, c=False):
    """box, z = bottom (or centre with c=True)."""
    bm = bmesh.new(); z0 = -h/2 if c else 0
    v = [bm.verts.new((sx*w/2*k, sy*d/2*k, z0+zz)) for zz, k in ((0, 1), (h, taper)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): bm.faces.new([v[i] for i in f])
    return _obj(bm, mat, (x, y, z), rot, min(bev, .45*min(w, d, h)), seg)
def soft(w, d, h, mat, x=0, y=0, z=0, rot=(0, 0, 0), r=.4, puff=.0, wr=0, n=10, seed=0):
    """soft cushion: rounded inflated box with optional wrinkles"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True)
    hw, hd, hh = w/2, d/2, h/2; rr = min(hw, hd, hh)*2*r
    for v in bm.verts:
        p = Vector((v.co.x*hw, v.co.y*hd, v.co.z*hh))
        q = Vector((max(-hw+rr, min(hw-rr, p.x)), max(-hd+rr, min(hd-rr, p.y)), max(-hh+rr, min(hh-rr, p.z))))
        dd = p-q
        if dd.length > 1e-6: p = q+dd.normalized()*rr
        a = (1-(p.x/hw)**2)*(1-(p.y/hd)**2)
        p.z += puff*a*(1 if p.z > 0 else -.3)
        if wr:
            nn = noise.noise(Vector((p.x*7+seed, p.y*7, p.z*7)))+.5*noise.noise(Vector((p.x*16+seed, p.y*13, p.z*15)))
            p += (dd.normalized() if dd.length > 1e-6 else Vector((0, 0, math.copysign(1, p.z))))*nn*wr
        v.co = p+Vector((0, 0, hh))
    return _obj(bm, mat, (x, y, z), rot, 0, sub=1)
def cyl(r, h, mat, x=0, y=0, z=0, r2=None, bev=.004, seg=36, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h/2), verts=bm.verts[:])
    return _obj(bm, mat, (x, y, z), rot, min(bev, .4*h, .4*r))
def sph(r, mat, x=0, y=0, z=0, s=(1, 1, 1), rot=(0, 0, 0), seg=28):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r)
    for v in bm.verts: v.co = Vector((v.co.x*s[0], v.co.y*s[1], v.co.z*s[2]))
    o = _obj(bm, mat, (x, y, z), rot); return o
def lathe(prof, mat, x=0, y=0, z=0, rot=(0, 0, 0), seg=40, solid=0):
    bm = bmesh.new(); rings = []
    for r, zz in prof: rings.append([bm.verts.new((max(r, 1e-5)*math.cos(2*pi*i/seg), max(r, 1e-5)*math.sin(2*pi*i/seg), zz)) for i in range(seg)])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg): bm.faces.new((a[i], a[(i+1) % seg], b[(i+1) % seg], b[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = _obj(bm, mat, (x, y, z), rot)
    if solid: m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = solid
    return o
def torus(Rr, r, mat, x=0, y=0, z=0, rot=(0, 0, 0), s1=40, s2=12):
    bm = bmesh.new(); g = [[bm.verts.new(((Rr+r*math.cos(2*pi*j/s2))*math.cos(2*pi*i/s1), (Rr+r*math.cos(2*pi*j/s2))*math.sin(2*pi*i/s1), r*math.sin(2*pi*j/s2))) for j in range(s2)] for i in range(s1)]
    for i in range(s1):
        for j in range(s2): bm.faces.new((g[i][j], g[(i+1) % s1][j], g[(i+1) % s1][(j+1) % s2], g[i][(j+1) % s2]))
    return _obj(bm, mat, (x, y, z), rot)
def tube(pts, r, mat, smooth=True, cyc=False):
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True; cu.resolution_u = 10
    s = cu.splines.new('BEZIER' if smooth else 'POLY')
    if smooth:
        s.bezier_points.add(len(pts)-1)
        for p, q in zip(s.bezier_points, pts): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
    else:
        s.points.add(len(pts)-1)
        for p, q in zip(s.points, pts): p.co = (*q, 1)
    s.use_cyclic_u = cyc
    cu.materials.append(mat); return _link(bpy.data.objects.new('t', cu))
def prism(pts, d, mat, x=0, y=0, z=0, rot=(0, 0, 0), bev=.006):
    """extrude polygon given in (x,z) along +y by d"""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((a, 0, b)) for a, b in pts])
    r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, d, 0), verts=[g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return _obj(bm, mat, (x, y, z), rot, bev)
def sheet(fn, nu, nv, mat, thick=.0, x=0, y=0, z=0, rot=(0, 0, 0), sub=0):
    """parametric surface fn(u,v)->(x,y,z), u,v in 0..1, has UVs"""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('uv')
    g = [[bm.verts.new(fn(i/nu, j/nv)) for j in range(nv+1)] for i in range(nu+1)]
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((g[i][j], g[i+1][j], g[i+1][j+1], g[i][j+1]))
            for l, (a, b) in zip(f.loops, ((i, j), (i+1, j), (i+1, j+1), (i, j+1))): l[uvl].uv = (a/nu, b/nv)
    o = _obj(bm, mat, (x, y, z), rot)
    if thick: m = o.modifiers.new('so', 'SOLIDIFY'); m.thickness = thick; m.offset = 0
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    return o
def pic(w, h, mat, x=0, y=0, z=0, rot=(0, 0, 0)):
    """upright image plane facing -y, centre at x,y,z"""
    return sheet(lambda u, v: ((u-.5)*w, 0, (v-.5)*h), 1, 1, mat, 0, x, y, z, rot)
def nz(x, y=0, z=0, s=1): return noise.noise(Vector((x*s, y*s, z*s)))

# ------------------------------------------------------------------ materials
_mats = {}
def srgb(c):
    if isinstance(c, str):
        c = c.lstrip('#'); c = [int(c[i:i+2], 16)/255 for i in (0, 2, 4)]
        return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
    return tuple(c)+(1,)*(4-len(c))
class N:
    avg = None
    """tiny node builder"""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name)
        try: s.m.use_nodes = True
        except Exception: pass
        s.t = s.m.node_tree; s.t.nodes.clear()
        s.out = s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s, ty, inp=None, **kw):
        x = s.t.nodes.new('ShaderNode'+ty)
        for k, v in kw.items(): setattr(x, k, v)
        for k, v in (inp or {}).items(): s.set(x, k, v)
        return x
    def set(s, x, k, v):
        i = x.inputs[k]
        if hasattr(v, 'outputs'): v = v.outputs[0]
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        else: i.default_value = v
    def mix(s, a, b, f, mode='MIX'):
        x = s.t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; x.clamp_factor = True
        s.set(x, 0, f); s.set(x, 6, a); s.set(x, 7, b); return x.outputs[2]
    def math(s, op, a, b=0.0, c=None, clamp=False):
        x = s.t.nodes.new('ShaderNodeMath'); x.operation = op; x.use_clamp = clamp
        s.set(x, 0, a); s.set(x, 1, b)
        if c is not None: s.set(x, 2, c)
        return x.outputs[0]
    def coord(s, plane='xy', scale=(1, 1, 1), rnd=True, world=False):
        tc = s.n('NewGeometry').outputs['Position'] if world else s.n('TexCoord').outputs['Object']
        if plane != 'xy':
            sp = s.n('SeparateXYZ', {0: tc}).outputs
            o = {'xz': (0, 2, 1), 'yz': (1, 2, 0), 'yx': (1, 0, 2), 'zx': (2, 0, 1)}[plane]
            tc = s.n('CombineXYZ', {0: sp[o[0]], 1: sp[o[1]], 2: sp[o[2]]}).outputs[0]
        mp = s.n('Mapping', {'Vector': tc, 'Scale': scale})
        if rnd:
            r = s.math('MULTIPLY', s.n('ObjectInfo').outputs['Random'], 37.0)
            s.set(mp, 'Location', s.n('CombineXYZ', {0: r, 1: r, 2: r}).outputs[0])
        return mp.outputs[0]
    def noise(s, vec, scale, detail=3, rough=.55, dist=0):
        return s.n('TexNoise', {'Vector': vec, 'Scale': scale, 'Detail': detail, 'Roughness': rough, 'Distortion': dist}).outputs[0]
    def ramp(s, f, a, b):
        return s.n('MapRange', {0: f, 1: a, 2: b, 3: 0.0, 4: 1.0}).outputs[0]
    def bump(s, h, st, dist=.01, prev=None):
        b = s.n('Bump', {'Strength': st, 'Distance': dist, 'Height': h})
        if prev is not None: s.set(b, 'Normal', prev)
        return b.outputs[0]
    def zdirt(s, col, z0=0, z1=.6, amt=.35, dirt=(.03, .02, .02, 1)):
        zz = s.n('SeparateXYZ', {0: s.n('NewGeometry').outputs['Position']}).outputs[2]
        nn = s.noise(s.n('NewGeometry').outputs['Position'], 3.0)
        f = s.math('MULTIPLY', s.math('SUBTRACT', 1.0, s.ramp(s.math('ADD', zz, s.math('MULTIPLY', nn, .25)), z0, z1)), amt)
        return s.mix(col, dirt, f)
    def bsdf(s, col, rough=.6, normal=None, **kw):
        p = s.n('BsdfPrincipled'); s.set(p, 'Base Color', col); s.set(p, 'Roughness', rough)
        if normal is not None: s.set(p, 'Normal', normal)
        for k, v in kw.items(): s.set(p, k.replace('_', ' '), v)
        # indirect diffuse bounces see a cheap flat shader (SVM skips the unused branch)
        lp = s.n('LightPath').outputs; f = s.math('MAXIMUM', lp[0], s.math('MAXIMUM', lp[4], lp[3]))
        c0 = s.avg if s.avg else (.3, .22, .16, 1); d = s.n('BsdfDiffuse', {0: c0})
        mx = s.n('MixShader', {0: f}); s.t.links.new(d.outputs[0], mx.inputs[1]); s.t.links.new(p.outputs[0], mx.inputs[2])
        s.t.links.new(mx.outputs[0], s.out.inputs[0]); return p
def avgc(*a):
    v = [srgb(c) for c in a]; return tuple(sum(c[i] for c in v)/len(v) for i in range(3))+(1,)
def cached(f):
    def g(*a, **k):
        key = (f.__name__, repr(a), repr(sorted(k.items())))
        if key not in _mats: _mats[key] = f(*a, **k)
        return _mats[key]
    return g
def dk(c, k): return tuple(min(1, x*k) for x in c[:3])+(1,)

@cached
def paint(c, rough=.5, metal=0., var=.18, vs=3., bump=.15, bs=70., rnd=0., coat=0., dirt=0., sheen=0., scuff=0.):
    t = N('paint'); t.avg = avgc(c); c = srgb(c); co = t.coord()
    f = t.ramp(t.noise(co, vs, 4), .3, .7)
    col = t.mix(dk(c, 1-var), dk(c, 1+var), f)
    if rnd:
        r = t.n('ObjectInfo').outputs['Random']
        h = t.n('HueSaturation', {'Color': col, 'Hue': t.math('ADD', .5, t.math('MULTIPLY', t.math('SUBTRACT', r, .5), rnd*.4)), 'Value': t.math('ADD', 1-rnd*.5, t.math('MULTIPLY', r, rnd))})
        col = h.outputs[0]
    ro = t.math('ADD', rough-.08, t.math('MULTIPLY', t.noise(co, vs*4), .16))
    if scuff:
        k = t.ramp(t.noise(t.coord(scale=(1, 6, 1)), 9, 6, .7, 1.), .60, .68)
        col = t.mix(col, dk(c, .45), t.math('MULTIPLY', k, scuff))
    if dirt: col = t.zdirt(col, amt=dirt)
    nn = t.bump(t.noise(co, bs, 3), bump, .004) if bump else None
    t.bsdf(col, ro, nn, Metallic=metal, Coat_Weight=coat, Sheen_Weight=sheen)
    return t.m
@cached
def plaster(c, c2=None, dirt=.35, bump=.35, zsplit=None):
    t = N('plaster'); t.avg = avgc(c); c = srgb(c); c2 = srgb(c2) if c2 else dk(c, .78); co = t.coord(rnd=False)
    f = t.ramp(t.noise(co, 1.3, 6, .62), .32, .68)
    col = t.mix(c, c2, f)
    col = t.mix(col, dk(c, .6), t.math('MULTIPLY', t.ramp(t.noise(co, 6, 8, .7), .6, .72), .35))
    if dirt: col = t.zdirt(col, amt=dirt, z1=.9)
    h = t.math('ADD', t.noise(co, 9, 6, .6), t.math('MULTIPLY', t.noise(co, 60, 3), .35))
    t.bsdf(col, .82, t.bump(h, bump, .012)); return t.m
@cached
def wallpaper(c, c2, w=.12, plane='xz', c3=None, dirt=.25):
    """vertical soft stripes with small diamond motif"""
    t = N('wallpaper'); t.avg = avgc(c, c2); co = t.coord(plane, rnd=False); sp = t.n('SeparateXYZ', {0: co}).outputs
    a = t.math('FRACT', t.math('DIVIDE', sp[0], w*2))
    f = t.ramp(t.math('ABSOLUTE', t.math('SUBTRACT', a, .5)), .24, .26)
    col = t.mix(srgb(c), srgb(c2), f)
    if c3:
        u = t.math('ABSOLUTE', t.math('SUBTRACT', t.math('FRACT', t.math('DIVIDE', sp[0], w*2)), .5))
        v = t.math('ABSOLUTE', t.math('SUBTRACT', t.math('FRACT', t.math('DIVIDE', sp[1], w*2)), .5))
        d = t.math('ADD', u, v); g = t.math('SUBTRACT', 1., t.ramp(d, .10, .115))
        col = t.mix(col, srgb(c3), t.math('MULTIPLY', g, .8))
    col = t.mix(col, dk(srgb(c), .5), t.math('MULTIPLY', t.ramp(t.noise(co, 1.6, 6, .65), .45, .8), .45))
    if dirt: col = t.zdirt(col, amt=dirt, z1=.9)
    t.bsdf(col, .75, t.bump(t.noise(co, 45, 4), .2, .006)); return t.m
@cached
def wood(c1, c2, axis='x', scale=1., rough=.45, bump=.25, rnd=.25, coat=.0, scuff=.0, rot=0):
    t = N('wood'); t.avg = avgc(c1, c2); k = 14*scale; s = {'x': (1.1*scale, k, k), 'y': (k, 1.1*scale, k), 'z': (k, k, 1.1*scale)}[axis]
    co = t.coord(scale=s)
    g = t.noise(co, 1.0, 5, .6, 1.2); g2 = t.noise(co, 5.0, 4, .7)
    f = t.ramp(t.math('ADD', t.math('MULTIPLY', g, .75), t.math('MULTIPLY', g2, .25)), .36, .64)
    col = t.mix(srgb(c1), srgb(c2), f)
    r = t.n('ObjectInfo').outputs['Random']
    col = t.n('HueSaturation', {'Color': col, 'Value': t.math('ADD', 1-rnd/2, t.math('MULTIPLY', r, rnd))}).outputs[0]
    if scuff:
        kk = t.ramp(t.noise(t.coord(scale=(3, 9, 3)), 6, 6, .7), .58, .66); col = t.mix(col, dk(srgb(c2), 1.35), t.math('MULTIPLY', kk, scuff))
    t.bsdf(col, t.math('ADD', rough, t.math('MULTIPLY', g2, .15)), t.bump(f, bump, .003), Coat_Weight=coat); return t.m
@cached
def planks(c1, c2, w=.12, l=1.1, plane='xy', rough=.42, gap=.004, coat=.0, dirt=0, gapc='#1a0d08'):
    t = N('planks'); t.avg = avgc(c1, c2); co = t.coord(plane, rnd=False)
    b = t.n('TexBrick', {'Vector': co, 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1), 'Mortar': (.5, .5, .5, 1), 'Scale': 1., 'Mortar Size': gap, 'Mortar Smooth': .3, 'Bias': 0., 'Brick Width': l, 'Row Height': w}, offset=.37)
    val = t.n('RGBToBW', {0: b.outputs[0]}).outputs[0]; mor = b.outputs[1]
    sh = t.n('VectorMath', {0: t.n('Mapping', {'Vector': co, 'Scale': (1.2, 15, 15)}).outputs[0], 1: t.n('CombineXYZ', {0: t.math('MULTIPLY', val, 31.), 1: t.math('MULTIPLY', val, 17.)}).outputs[0]}).outputs[0]
    g = t.ramp(t.noise(sh, 1., 6, .62, 1.3), .32, .68)
    col = t.mix(srgb(c1), srgb(c2), t.math('ADD', t.math('MULTIPLY', g, .55), t.math('MULTIPLY', val, .45)))
    col = t.mix(col, dk(srgb(c1), .55), t.math('MULTIPLY', t.ramp(t.noise(co, 1.1, 6, .7), .52, .78), .5))
    col = t.mix(col, srgb(gapc), mor)
    if dirt: col = t.zdirt(col, amt=dirt)
    h = t.math('SUBTRACT', t.math('MULTIPLY', g, .12), mor)
    t.bsdf(col, t.math('ADD', rough-.08, t.math('MULTIPLY', t.noise(co, 5, 4), .22)), t.bump(h, .5, .004), Coat_Weight=coat); return t.m
@cached
def tiles(c1, c2, s=.3, sy=None, grout='#6b5a4c', gw=.006, plane='xy', checker=False, rough=.25, offset=0., var=.12, dirt=.0, wear=.35, bump=.5):
    t = N('tiles'); t.avg = avgc(c1, c2); sy = sy or s; co = t.coord(plane, rnd=False)
    b = t.n('TexBrick', {'Vector': co, 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1), 'Mortar': (.5, .5, .5, 1), 'Scale': 1., 'Mortar Size': gw, 'Mortar Smooth': .25, 'Bias': 0., 'Brick Width': s, 'Row Height': sy}, offset=offset, squash=1.)
    val = t.n('RGBToBW', {0: b.outputs[0]}).outputs[0]; mor = b.outputs[1]
    if checker:
        mp = t.n('Mapping', {'Vector': co, 'Scale': (1/s, 1/sy, 0.), 'Location': (1000., 1000., .5)}).outputs[0]
        ch = t.n('TexChecker', {'Vector': mp, 'Scale': 1., 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1)}).outputs[1]
        col = t.mix(srgb(c1), srgb(c2), ch)
        col = t.mix(col, t.mix(col, (.0, .0, .0, 1), var*2), val)
    else: col = t.mix(srgb(c1), srgb(c2), val)
    col = t.mix(col, dk(srgb(grout), .7), t.math('MULTIPLY', t.ramp(t.noise(co, 2.2, 8, .7), .5, .8), wear))
    col = t.mix(col, srgb(grout), mor)
    if dirt: col = t.zdirt(col, amt=dirt)
    h = t.math('ADD', t.math('SUBTRACT', 1., mor), t.math('MULTIPLY', t.noise(co, 4, 2), .25))
    ro = t.math('ADD', t.math('ADD', rough, t.math('MULTIPLY', mor, .5)), t.math('MULTIPLY', t.ramp(t.noise(co, 3, 6, .7), .4, .8), .25))
    t.bsdf(col, ro, t.bump(h, bump, .004)); return t.m
@cached
def fabric(c, c2=None, rough=.9, weave=240., stripes=0., plaid=None, plane='xy', bump=.4, sheen=.3, rnd=0., sw=.5):
    t = N('fabric'); t.avg = avgc(c); c = srgb(c); co = t.coord(plane); sp = t.n('SeparateXYZ', {0: co}).outputs
    col = t.mix(dk(c, .8), dk(c, 1.15), t.ramp(t.noise(co, 5, 5), .3, .7))
    if stripes:
        a = t.math('FRACT', t.math('DIVIDE', sp[0], stripes)); col = t.mix(col, srgb(c2), t.math('LESS_THAN', a, sw))
    if plaid:
        for ax in (0, 1):
            a = t.math('FRACT', t.math('DIVIDE', sp[ax], plaid)); col = t.mix(col, srgb(c2), t.math('MULTIPLY', t.math('LESS_THAN', a, .38), .5))
            b = t.math('FRACT', t.math('ADD', t.math('DIVIDE', sp[ax], plaid), .3)); col = t.mix(col, (.9, .8, .6, 1), t.math('MULTIPLY', t.math('LESS_THAN', b, .06), .5))
    if rnd:
        r = t.n('ObjectInfo').outputs['Random']; col = t.n('HueSaturation', {'Color': col, 'Hue': t.math('ADD', .5-rnd/2, t.math('MULTIPLY', r, rnd))}).outputs[0]
    h = t.math('ADD', t.math('SINE', t.math('MULTIPLY', sp[0], weave*6.28/2)), t.math('SINE', t.math('MULTIPLY', sp[1], weave*6.28/2)))
    n1 = t.bump(t.noise(co, 14, 5), .25, .012)
    t.bsdf(col, rough, t.bump(h, bump*.4, .0015, n1), Sheen_Weight=sheen); return t.m
@cached
def metal(c='#b9bcc4', rough=.28, brush='x', var=.12, spots=0.):
    t = N('metal'); t.avg = avgc(c); s = {'x': (2, 90, 90), 'y': (90, 2, 90), 'z': (90, 90, 2)}[brush]
    g = t.noise(t.coord(scale=s), 1., 3); c = srgb(c)
    col = t.mix(dk(c, 1-var), dk(c, 1+var), t.noise(t.coord(), 4, 5)); ro = t.math('ADD', rough-.08, t.math('MULTIPLY', g, .2))
    if spots: col = t.mix(col, srgb('#5a2f18'), t.math('MULTIPLY', t.ramp(t.noise(t.coord(), 7, 8, .7), .56, .66), spots))
    t.bsdf(col, ro, t.bump(g, .05, .001), Metallic=1.); return t.m
@cached
def emit(c, s=1., cam=None):
    """emission; cam = different strength seen by camera"""
    t = N('emit'); e = t.n('Emission', {0: srgb(c), 1: s})
    if cam is not None:
        e2 = t.n('Emission', {0: srgb(c), 1: cam}); lp = t.n('LightPath').outputs[0]
        mx = t.n('MixShader', {0: lp}); t.t.links.new(e.outputs[0], mx.inputs[1]); t.t.links.new(e2.outputs[0], mx.inputs[2]); e = mx
    t.t.links.new(e.outputs[0], t.out.inputs[0]); return t.m
@cached
def glass(c='#dff0f5', a=.12, rough=.05):
    t = N('glass'); tr = t.n('BsdfTransparent', {0: srgb(c)}); gl = t.n('BsdfGlossy', {0: (1, 1, 1, 1), 1: rough})
    f = t.n('LayerWeight', {0: .25}).outputs[1]; mx = t.n('MixShader', {0: t.math('ADD', t.math('MULTIPLY', f, .6), a, clamp=True)})
    t.t.links.new(tr.outputs[0], mx.inputs[1]); t.t.links.new(gl.outputs[0], mx.inputs[2]); t.t.links.new(mx.outputs[0], t.out.inputs[0]); return t.m
@cached
def shade(c, s=1.2, tr=.5):
    """lampshade: translucent, self-lit"""
    t = N('shade'); d = t.n('BsdfDiffuse', {0: srgb(c)}); r = t.n('BsdfTranslucent', {0: srgb(c)}); e = t.n('Emission', {0: srgb(c), 1: s})
    m1 = t.n('MixShader', {0: tr}); t.t.links.new(d.outputs[0], m1.inputs[1]); t.t.links.new(r.outputs[0], m1.inputs[2])
    a = t.n('AddShader'); t.t.links.new(m1.outputs[0], a.inputs[0]); t.t.links.new(e.outputs[0], a.inputs[1]); t.t.links.new(a.outputs[0], t.out.inputs[0]); return t.m
@cached
def image(path, em=0., rough=.7):
    t = N('image'); im = bpy.data.images.load(path, check_existing=True); x = t.n('TexImage', {0: t.n('TexCoord').outputs['UV']}, image=im, extension='EXTEND')
    if em:
        e = t.n('Emission', {0: x.outputs[0], 1: em}); t.t.links.new(e.outputs[0], t.out.inputs[0])
    else: t.bsdf(x.outputs[0], rough)
    return t.m
@cached
def beam(c, s=.4, z0=0., z1=1.):
    """fake volumetric light: additive emission fading along local z (z0 = 0 strength, z1 = full), soft at silhouettes; camera only"""
    t = N('beam'); sp = t.n('SeparateXYZ', {0: t.n('TexCoord').outputs['Object']}).outputs[2]
    f = t.ramp(sp, z0, z1); f = t.math('MULTIPLY', f, f)
    fc = t.math('SUBTRACT', 1., t.n('LayerWeight', {0: .5}).outputs[1]); fc = t.math('MULTIPLY', fc, fc)
    st = t.math('MULTIPLY', t.math('MULTIPLY', t.math('MULTIPLY', f, fc), s), t.n('LightPath').outputs[0])
    e = t.n('Emission', {0: srgb(c), 1: st}); a = t.n('AddShader'); tr = t.n('BsdfTransparent')
    t.t.links.new(tr.outputs[0], a.inputs[0]); t.t.links.new(e.outputs[0], a.inputs[1]); t.t.links.new(a.outputs[0], t.out.inputs[0]); return t.m

# common materials
def brass(): return metal('#c98f3a', .28)
def chrome(): return metal('#c9ced6', .16)
def iron(): return metal('#4a4a52', .42)
def black(): return paint('#1d1a22', .4)
def walnut(ax='x'): return wood('#3d1f10', '#7a4524', ax, coat=.15)
def oak(ax='x'): return wood('#8a5526', '#c98d4c', ax)
def pine(ax='x'): return wood('#a8743c', '#dcab6b', ax)

# ------------------------------------------------------------------ lights
def light(kind, loc, energy, color=(1, 1, 1), size=.2, target=None, spot=80, blend=.6, sy=None, tag=None, spec=1.):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = [.72*v+.28*max(srgb(color)[:3]) for v in srgb(color)[:3]] if kind != 'SUN' else srgb(color)[:3]
    if kind == 'AREA':
        l.size = size
        if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    if kind == 'SPOT': l.spot_size = math.radians(spot); l.spot_blend = blend
    l.specular_factor = spec
    o = bpy.data.objects.new('L', l); bpy.context.scene.collection.objects.link(o); o['tag'] = tag or _tags[-1]
    M = Matrix.Translation(loc)
    if target is not None: M = M @ (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    o.matrix_world = _stack[-1] @ M; o.visible_camera = False
    return o
def world(c, s):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w
    try: w.use_nodes = True
    except Exception: pass
    b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    if not any(l.from_node == b for l in w.node_tree.links):
        o = w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0], o.inputs[0])
    b.inputs[0].default_value = srgb(c); b.inputs[1].default_value = s

# ------------------------------------------------------------------ cameras + rendering
CAMS = {}
def cam(name, loc, target, lens=35, fstop=None, focus=None, fg=(), fg2=(), hide=(), nocam=(), only=(), light=None, marks=None, notes='', extra=None, setup=None, ev=0., layers=()):
    """fg/fg2: tags in foreground layer; hide: tags removed; nocam: tags invisible to camera; only: tags normally off that this cam turns on"""
    CAMS[name] = dict(loc=loc, target=target, lens=lens, fstop=fstop, focus=focus, fg=fg, fg2=fg2, hide=hide, nocam=nocam, only=only, light=light or {}, marks=marks or {}, notes=notes, extra=extra or {}, setup=setup, ev=ev, layers=layers)
OPT = set()          # tags that are off unless a cam lists them in `only`
def _P(c):
    f = c['lens']*RW/36.
    M = Matrix.Translation(c['loc']) @ (Vector(c['target'])-Vector(c['loc'])).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
    V = np.array(M.inverted()); K = np.array([[f, 0, -RW/2], [0, -f, -RH/2], [0, 0, -1.]])
    return M, K @ V[:3]
def proj(P, p):
    q = np.array(P) @ np.array([*p, 1.]); return q[:2]/q[2]
def grade(im, bloom=.35, sat=1.08, thr=.72):
    import cv2
    im = im.astype(np.float32)
    if bloom:
        h, w = im.shape[:2]; sm = cv2.resize(im, (w//4, h//4), interpolation=cv2.INTER_AREA)
        b = np.clip(sm-thr, 0, 1)/(1-thr); s = w/4/576
        g = .5*cv2.GaussianBlur(b, (0, 0), 5*s)+.35*cv2.GaussianBlur(b, (0, 0), 18*s)+.25*cv2.GaussianBlur(b, (0, 0), 55*s)
        g += .05*cv2.GaussianBlur(sm, (0, 0), 40*s)
        g = cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR)*bloom
        im = 1-(1-np.clip(im, 0, 1))*(1-np.clip(g, 0, 1))
    l = im @ np.array([.114, .587, .299], np.float32); im = l[..., None]+(im-l[..., None])*sat
    return np.clip(im, 0, 1)
def _save(tmp, out, alpha, bloom):
    import cv2
    im = cv2.imread(tmp, cv2.IMREAD_UNCHANGED).astype(np.float32)/65535
    if '/plates' in out and im.shape[1] < RW:
        if alpha: im[..., :3] *= im[..., 3:]
        im = np.clip(cv2.resize(im, (RW, RH), interpolation=cv2.INTER_CUBIC), 0, 1)
        if alpha: im[..., :3] = np.clip(im[..., :3]/np.maximum(im[..., 3:], 1e-4), 0, 1)
        im[..., :3] = np.clip(im[..., :3]+.55*(im[..., :3]-cv2.GaussianBlur(im[..., :3], (0, 0), 1.5)), 0, 1)
    rgb = grade(im[..., :3], 0 if alpha else bloom)
    rgb += (np.random.default_rng(1).random(rgb.shape[:2]+(1,), dtype=np.float32)-.5)/255
    if alpha: rgb = np.dstack([rgb, im[..., 3]])
    cv2.imwrite(out, (np.clip(rgb, 0, 1)*255+.5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 5])
def main(setname, spp=16, bloom=.4, look='AgX - Medium High Contrast', exposure=0., gamma=1.):
    ap = argparse.ArgumentParser(); ap.add_argument('--cams', default=''); ap.add_argument('--test', type=float, default=0); ap.add_argument('--spp', type=int, default=spp)
    ap.add_argument('--res', type=float, default=.7); ap.add_argument('--threads', type=int, default=2); ap.add_argument('--marks', type=int, default=1)
    ap.add_argument('--skip', type=int, default=0)
    a = ap.parse_args([x for x in sys.argv[1:] if x != '--'])
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'
    cy.samples = a.spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .07; cy.adaptive_min_samples = 8
    cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 4; cy.transparent_max_bounces = 12
    cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 3; cy.blur_glossy = 1.
    sc.render.threads_mode = 'FIXED'; sc.render.threads = a.threads; sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = RW, RH; k = a.test or a.res; sc.render.resolution_percentage = int(round(k*100))
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = look; sc.view_settings.gamma = gamma
    im = sc.render.image_settings; im.file_format = 'PNG'; im.color_depth = '16'; im.compression = 5
    cd = bpy.data.cameras.new('cam'); co = bpy.data.objects.new('cam', cd); sc.collection.objects.link(co); sc.camera = co
    objs = [o for o in bpy.data.objects if o.type != 'CAMERA']
    names = [x for x in a.cams.split(',') if x] or list(CAMS)
    out = f'{W}/build/la' if a.test else f'{W}/plates'
    for nm in names:
        c = CAMS[nm]; t0 = time.time(); M, P = _P(c)
        if a.skip and not a.test and os.path.exists(f'{out}/{setname}_{nm}.json'): continue      # json is written last = plate complete
        co.matrix_world = M; cd.lens = c['lens']; cd.sensor_width = 36; cd.clip_start = .02
        cd.dof.use_dof = bool(c['fstop'])
        if c['fstop']: cd.dof.aperture_fstop = c['fstop']; cd.dof.focus_distance = c['focus']
        sc.view_settings.exposure = exposure+c['ev']
        if c['setup']: c['setup']()
        if not a.test and c['fstop'] and nm.startswith('cu'): sc.render.resolution_percentage = 42; cy.samples = int(a.spp*1.7)
        elif not a.test: sc.render.resolution_percentage = int(round(k*100)); cy.samples = a.spp
        layers = [('', None)]+([('_fg', c['fg'])] if c['fg'] else [])+([('_fg2', c['fg2'])] if c['fg2'] else [])+list(c['layers'])
        for suf, tags in layers:
            for o in objs:
                tg = o['tag']; off = (tg in c['hide'] and tg not in (tags or ())) or (tg in OPT and tg not in c['only']); o.hide_render = off
                if o.type == 'LIGHT': continue
                o.visible_camera = (tg not in c['fg'] and tg not in c['fg2'] and tg not in c['nocam']) if tags is None else tg in tags
            sc.render.film_transparent = tags is not None
            im.color_mode = 'RGBA' if tags is not None else 'RGB'
            tmp = f'{W}/build/la/_tmp_{setname}_{nm}{suf}.png'; sc.render.filepath = tmp
            bpy.ops.render.render(write_still=True)
            _save(tmp, f'{out}/{setname}_{nm}{suf}.png', tags is not None, bloom); os.remove(tmp)
        L = dict(dir=[0, -1], tint=[1, 1, 1], shade=[.7, .65, .8], rim=[1, .9, .7], rim_side=0, ambient=.5); L.update(c['light'])
        d = np.array(L['dir'], float); L['dir'] = [round(float(x), 3) for x in d/max(1e-6, np.linalg.norm(d))]
        J = dict(P=[[float(x) for x in r] for r in P], light=L, marks={k: list(map(float, v)) for k, v in c['marks'].items()}, notes=c['notes'])
        for ek, ev in c['extra'].items(): J[ek] = ev(P) if callable(ev) else ev
        json.dump(J, open(f'{out}/{setname}_{nm}.json', 'w'), indent=1)
        if a.marks: marksheet(f'{out}/{setname}_{nm}', J, f'{W}/build/la/{setname}_{nm}_chk.jpg', c['fg'], c['fg2'])
        print(f'== {setname}_{nm} {time.time()-t0:.1f}s', flush=True)
def marksheet(base, J, out, fg, fg2):
    import cv2
    im = cv2.imread(base+'.png'); s = im.shape[1]/RW
    def pt(p): q = proj(J['P'], p)*s; return tuple(int(v) for v in np.clip(q, -5000, 5000))
    def sticks(im, near):
        for k, m in J['marks'].items():
            if k.startswith('_'): continue
            if not (k.startswith('front') or k.endswith('_front')) == near:
                h = .85 if 'seat' in k else 1.05 if 'kid' in k else 1.6
                if 'spot' in k: cv2.circle(im, pt(m), 6, (0, 0, 255), -1)
                else:
                    a, b = pt(m), pt((m[0], m[1], m[2]+h)); cv2.line(im, a, b, (0, 0, 255), 3); r = int(abs(a[1]-b[1])*.13); cv2.circle(im, (b[0], b[1]+r), r, (0, 255, 255), 2)
                cv2.putText(im, k, pt(m), 0, .45, (255, 255, 0), 1)
    sticks(im, True)
    for f, sf in ((fg, '_fg'), (fg2, '_fg2')):
        if f:
            g = cv2.imread(base+sf+'.png', -1).astype(np.float32); al = g[..., 3:]/255; im = np.ascontiguousarray((im*(1-al)+g[..., :3]*al).astype(np.uint8))
    sticks(im, False)
    for k in ('mirror', 'letter'):
        if k in J: cv2.polylines(im, [np.array(np.array(J[k])*s, np.int32)], True, (0, 255, 0), 2)
    if im.shape[1] > 960: im = cv2.resize(im, (960, 540), interpolation=cv2.INTER_AREA)
    cv2.imwrite(out, im)
def ready_set(setname):
    ls = [f'{setname}:']
    for nm, c in CAMS.items():
        f = f'{W}/plates/{setname}_{nm}'
        if os.path.exists(f+'.json'): J = json.load(open(f+'.json')); ls.append(f"{nm}{' +fg' if c['fg'] else ''}{' +fg2' if c['fg2'] else ''} [{', '.join(J['marks'])}]")
    if len(ls) == len(CAMS)+1: ready(ls[0]+' '+' | '.join(ls[1:]))
def ready(line):
    with open(f'{W}/plates/READY.txt', 'a') as f: f.write(line.strip()+'\n')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib_a_props.py')).read())
