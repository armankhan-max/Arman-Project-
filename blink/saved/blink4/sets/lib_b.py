"""lib_b - helper for the public-location sets. Metres, Z up."""
import bpy, bmesh, math, random, json, os, sys, time
import numpy as np
from mathutils import Vector, Matrix, Euler, noise as mnoise
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PL = W + '/plates'; BD = W + '/build/b'
RX, RY = 2304, 1296
os.makedirs(PL, exist_ok=True); os.makedirs(BD, exist_ok=True)
_n = [0]
S = None
def srgb(h):
    if not isinstance(h, str): return tuple(h[:3])
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
def rgba(h): return (*srgb(h), 1)

def reset():
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'
    c = S.cycles; c.device = 'CPU'
    S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ.get('THR', 2))
    c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.adaptive_min_samples = 10
    c.max_bounces = 5; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 4; c.transparent_max_bounces = 12
    c.sample_clamp_indirect = 4; c.sample_clamp_direct = 0; c.caustics_reflective = False; c.caustics_refractive = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    try: c.denoising_prefilter = 'FAST'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
    except Exception as e: print(e)
    S.render.use_persistent_data = True
    S.render.resolution_percentage = 100
    for n in ('SET', 'FG', 'FG2', 'FG3'):
        k = bpy.data.collections.new(n); S.collection.children.link(k)
    return S
_cur = ['SET']
class into:
    """with into('FG'): ... objects created go to that collection"""
    def __init__(s, n): s.n = n
    def __enter__(s):
        if s.n not in bpy.data.collections:
            k = bpy.data.collections.new(s.n); S.collection.children.link(k)
        _cur.append(s.n)
    def __exit__(s, *a): _cur.pop()
def _link(ob):
    bpy.data.collections[_cur[-1]].objects.link(ob); return ob

# ---------------------------------------------------------------- materials
class NT:
    def __init__(s, tree): s.t = tree; s.l = tree.links
    def n(s, typ, inp=None, **kw):
        x = s.t.nodes.new(typ)
        for k, v in kw.items(): setattr(x, k, v)
        for k, v in (inp or {}).items(): s.set(x.inputs[k], v)
        return x
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.l.new(v, sock)
        elif isinstance(v, bpy.types.Node): s.l.new(v.outputs[0], sock)
        else: sock.default_value = v
    def math(s, op, a, b=0, c=None, clamp=False):
        x = s.t.nodes.new('ShaderNodeMath'); x.operation = op; x.use_clamp = clamp
        s.set(x.inputs[0], a); s.set(x.inputs[1], b)
        if c is not None: s.set(x.inputs[2], c)
        return x.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        x = s.t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = mode; x.clamp_factor = True
        s.set(x.inputs[0], f)
        for sk, v in ((x.inputs[6], a), (x.inputs[7], b)):
            s.set(sk, rgba(v) if isinstance(v, (str, tuple)) else v)
        return x.outputs[2]
    def ramp(s, f, stops, interp='LINEAR'):
        x = s.t.nodes.new('ShaderNodeValToRGB'); s.set(x.inputs[0], f); r = x.color_ramp; r.interpolation = interp
        while len(r.elements) < len(stops): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, stops):
            e.position = p; e.color = rgba(c) if not isinstance(c, (int, float)) else (c, c, c, 1)
        return x.outputs[0]
    def noise(s, vec, scale=5, detail=3, rough=.5, dist=0):
        return s.n('ShaderNodeTexNoise', {'Vector': vec, 'Scale': scale, 'Detail': detail, 'Roughness': rough, 'Distortion': dist}).outputs[0]
    def xyz(s, v):
        x = s.n('ShaderNodeSeparateXYZ', {0: v}); return x.outputs
    def vec(s, a=0, b=0, c=0):
        return s.n('ShaderNodeCombineXYZ', {0: a, 1: b, 2: c}).outputs[0]
    def obj(s, rnd=True):
        o = s.n('ShaderNodeTexCoord').outputs['Object']
        if not rnd: return o
        r = s.n('ShaderNodeObjectInfo').outputs['Random']
        return s.n('ShaderNodeVectorMath', {0: o, 1: s.vec(s.math('MULTIPLY', r, 17.3), s.math('MULTIPLY', r, 31.7), s.math('MULTIPLY', r, 11.1))}).outputs[0]
    def pos(s): return s.n('ShaderNodeNewGeometry').outputs['Position']
_mats = {}
def _new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    m.node_tree.nodes.clear(); t = NT(m.node_tree)
    return m, t
def _out(t, m, col, rough=.55, metal=0, bump=None, bstr=.2, bdist=.01, emit=None, estr=0, coat=0, trans=0, alpha=None, sheen=0, sss=0):
    p = t.n('ShaderNodeBsdfPrincipled')
    t.set(p.inputs['Base Color'], rgba(col) if isinstance(col, (str, tuple)) else col)
    t.set(p.inputs['Roughness'], rough); p.inputs['Metallic'].default_value = metal
    p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = .12
    p.inputs['Transmission Weight'].default_value = trans; p.inputs['Sheen Weight'].default_value = sheen
    p.inputs['Subsurface Weight'].default_value = sss
    if emit is not None:
        t.set(p.inputs['Emission Color'], rgba(emit) if isinstance(emit, (str, tuple)) else emit); t.set(p.inputs['Emission Strength'], estr)
    if alpha is not None: t.set(p.inputs['Alpha'], alpha)
    if bump is not None:
        b = t.n('ShaderNodeBump', {'Height': bump, 'Strength': bstr, 'Distance': bdist}); t.set(p.inputs['Normal'], b.outputs[0])
    o = t.n('ShaderNodeOutputMaterial'); t.l.new(p.outputs[0], o.inputs[0])
    return m
def dark(c, k=.6):
    c = srgb(c); return (c[0]*k, c[1]*k, c[2]*min(1, k*1.12))
def mat(col, rough=.55, col2=None, ns=2.5, na=.55, metal=0, bump=.15, bs=60, coat=0, sheen=0, speck=0, world=False, key=None, bdist=.004):
    """painted / plaster / generic: two-tone noise + fine bump + optional specks"""
    k = key or ('mat', col, rough, col2, ns, na, metal, bump, bs, coat, sheen, speck, world)
    if k in _mats: return _mats[k]
    m, t = _new('m')
    v = t.pos() if world else t.obj()
    n = t.ramp(t.noise(v, ns, 5, .6), [(.35, 0.0), (.68, 1.0)])
    c = t.mix(t.math('MULTIPLY', n, na), col, col2 or dark(col, .68))
    if speck:
        s = t.ramp(t.noise(v, 55, 2, .5), [(.66, 0.), (.72, 1.)]); c = t.mix(t.math('MULTIPLY', s, speck), c, dark(col, .35))
    r = t.math('ADD', rough-.08, t.math('MULTIPLY', n, .16))
    _mats[k] = _out(t, m, c, r, metal, t.noise(v, bs, 3) if bump else None, bump, bdist, coat=coat, sheen=sheen)
    return _mats[k]
def emit(col, s=5, camera=None):
    k = ('emit', col, s, camera)
    if k in _mats: return _mats[k]
    m, t = _new('e'); st = s
    if camera is not None:
        lp = t.n('ShaderNodeLightPath').outputs[0]; st = t.math('ADD', t.math('MULTIPLY', lp, camera-s), s)
    e = t.n('ShaderNodeEmission', {0: rgba(col), 1: st}); o = t.n('ShaderNodeOutputMaterial'); t.l.new(e.outputs[0], o.inputs[0])
    _mats[k] = m; return m
def metal(col='#b8bcc8', rough=.32, ns=5, na=.22): return mat(col, rough, ns=ns, na=na, metal=1, bump=.05, bs=120)
def glass(col='#dff2f5', rough=.03, alpha=.25):
    k = ('glass', col, rough, alpha)
    if k in _mats: return _mats[k]
    m, t = _new('g')
    a = t.n('ShaderNodeBsdfTransparent', {0: rgba(col)}); b = t.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': rough})
    f = t.n('ShaderNodeLayerWeight', {0: alpha}).outputs[1]
    x = t.n('ShaderNodeMixShader', {0: t.math('ADD', f, .06), 1: a.outputs[0], 2: b.outputs[0]}); o = t.n('ShaderNodeOutputMaterial'); t.l.new(x.outputs[0], o.inputs[0])
    _mats[k] = m; return m
def beam(col, s=.5, L=4., power=1.6):
    """fake volumetric cone: additive emission, fades with local -z distance and at silhouettes"""
    m, t = _new('beam')
    x, y, z = t.xyz(t.n('ShaderNodeTexCoord').outputs['Object'])[:3]
    f = t.math('SUBTRACT', 1, t.math('DIVIDE', t.math('ABSOLUTE', z), L), clamp=True); f = t.math('POWER', f, 1.3)
    fac = t.math('SUBTRACT', 1, t.n('ShaderNodeLayerWeight', {0: .5}).outputs[1], clamp=True); fac = t.math('POWER', fac, power)
    lp = t.n('ShaderNodeLightPath').outputs[0]
    st = t.math('MULTIPLY', t.math('MULTIPLY', t.math('MULTIPLY', f, fac), s), lp)
    e = t.n('ShaderNodeEmission', {0: rgba(col), 1: st}); a = t.n('ShaderNodeBsdfTransparent')
    q = t.n('ShaderNodeAddShader', {0: e.outputs[0], 1: a.outputs[0]}); o = t.n('ShaderNodeOutputMaterial'); t.l.new(q.outputs[0], o.inputs[0])
    return m
def wood(c1='#b9783f', c2='#7d4722', axis='x', scale=1., rough=.45, bump=.25, coat=.15, planks=None, gap='#3a1f14', world=False, var=.35):
    """grain along axis. planks=(length,width) adds plank floor using plane (axis, other)"""
    k = ('wood', c1, c2, axis, scale, rough, bump, coat, planks, gap, world, var)
    if k in _mats: return _mats[k]
    m, t = _new('w'); v = t.pos() if world else t.obj()
    x, y, z = t.xyz(v)[:3]
    a, b, c = {'x': (x, y, z), 'y': (y, x, z), 'z': (z, x, y)}[axis]
    off = 0; gapf = None; pv = None
    if planks:
        L, w_ = planks
        br = t.n('ShaderNodeTexBrick', {'Vector': t.vec(a, b, 0), 'Color1': (0, 0, 0, 1), 'Color2': (1, 1, 1, 1), 'Mortar': (.5, .5, .5, 1), 'Scale': 1., 'Mortar Size': .004, 'Mortar Smooth': .3, 'Brick Width': L, 'Row Height': w_, 'Bias': 0.})
        br.offset = .37; br.offset_frequency = 2
        pv = t.xyz(br.outputs[0])[0]; gapf = br.outputs[1]; off = t.math('MULTIPLY', pv, 23)
    q = t.vec(t.math('ADD', t.math('MULTIPLY', a, 1.1*scale), off), t.math('ADD', t.math('MULTIPLY', b, 11*scale), off), t.math('MULTIPLY', c, 11*scale))
    n = t.noise(q, 1.0, 5, .6, .8); fine = t.noise(t.vec(t.math('MULTIPLY', a, 6*scale), t.math('MULTIPLY', b, 160*scale), t.math('MULTIPLY', c, 160*scale)), 1, 3)
    rings = t.math('PINGPONG', t.math('MULTIPLY', n, 5), 1)
    col = t.mix(t.ramp(rings, [(.1, 0.), (.95, 1.)]), c1, c2)
    col = t.mix(t.math('MULTIPLY', fine, .35), col, dark(c2, .7))
    if pv is not None:
        col = t.mix(t.math('MULTIPLY', pv, var), col, dark(c2, .8)); col = t.mix(gapf, col, gap)
        h = t.math('SUBTRACT', t.math('MULTIPLY', rings, .15), gapf)
    else: h = t.math('ADD', t.math('MULTIPLY', rings, .5), t.math('MULTIPLY', fine, .5))
    _mats[k] = _out(t, m, col, t.math('ADD', rough-.07, t.math('MULTIPLY', n, .2)), 0, h, bump, .004, coat=coat); return _mats[k]
def bricks(c1='#a8472f', c2='#7c2f27', mortar='#b59a86', plane='xz', w=.24, h=.08, ms=.008, rough=.8, bump=.5, off=.5, var=.5, glossy=0, world=True, soot=.35):
    """brick / tile / paving. plane picks coordinates."""
    k = ('br', c1, c2, mortar, plane, w, h, ms, rough, bump, off, var, glossy, world, soot)
    if k in _mats: return _mats[k]
    m, t = _new('b'); v = t.pos() if world else t.obj(False); d = dict(zip('xyz', t.xyz(v)[:3]))
    br = t.n('ShaderNodeTexBrick', {'Vector': t.vec(d[plane[0]], d[plane[1]], 0), 'Color1': rgba(c1), 'Color2': rgba(c2), 'Mortar': rgba(mortar), 'Scale': 1., 'Mortar Size': ms, 'Mortar Smooth': .25, 'Brick Width': w, 'Row Height': h, 'Bias': -.1})
    br.offset = off
    n = t.ramp(t.noise(v, 1.3, 5, .6), [(.35, 0.), (.7, 1.)]); n2 = t.noise(v, 25, 3)
    col = t.mix(t.math('MULTIPLY', n, soot), br.outputs[0], dark(c2, .55)); col = t.mix(t.math('MULTIPLY', n2, .3), col, dark(c1, .7))
    hh = t.math('ADD', t.math('SUBTRACT', 1, br.outputs[1]), t.math('MULTIPLY', n2, .25 if not glossy else .03))
    _mats[k] = _out(t, m, col, t.math('ADD', rough, t.math('MULTIPLY', br.outputs[1], .2)), 0, hh, bump, .008, coat=glossy); return _mats[k]
def checker(c1, c2, size=.4, plane='xy', rough=.25, grout='#554a55', world=True, coat=.3, dirt=.3):
    k = ('ch', c1, c2, size, plane, rough, grout, world)
    if k in _mats: return _mats[k]
    m, t = _new('c'); v = t.pos() if world else t.obj(False); d = dict(zip('xyz', t.xyz(v)[:3]))
    q = t.vec(t.math('DIVIDE', d[plane[0]], size), t.math('DIVIDE', d[plane[1]], size), .5)
    ch = t.n('ShaderNodeTexChecker', {'Vector': q, 'Scale': 1., 'Color1': rgba(c1), 'Color2': rgba(c2)})
    br = t.n('ShaderNodeTexBrick', {'Vector': q, 'Scale': 1., 'Mortar Size': .008, 'Brick Width': 1, 'Row Height': 1, 'Mortar Smooth': .3}); br.offset = 0
    n = t.ramp(t.noise(v, 1.1, 6, .65), [(.35, 0.), (.75, 1.)])
    c = t.mix(t.math('MULTIPLY', n, dirt), ch.outputs[0], dark(c2, .5)); c = t.mix(br.outputs[1], c, grout)
    _mats[k] = _out(t, m, c, t.math('ADD', rough, t.math('MULTIPLY', n, .25)), 0, t.math('SUBTRACT', 1, br.outputs[1]), .3, .003, coat=coat); return _mats[k]
def fabric(col, col2=None, rough=.9, weave=350, pattern=None, psize=.05, pcol='#ffffff', plane='xy', world=False):
    """pattern: None | 'gingham' | 'stripes' | 'dots'"""
    k = ('fab', col, col2, rough, weave, pattern, psize, pcol, plane, world)
    if k in _mats: return _mats[k]
    m, t = _new('f'); v = t.pos() if world else t.obj(False); x = dict(zip('xyz', t.xyz(v)[:3])); a, b = x[plane[0]], x[plane[1]]
    n = t.noise(v, 6, 4); c = t.mix(t.math('MULTIPLY', n, .55), col, col2 or dark(col, .65))
    if pattern in ('gingham', 'stripes'):
        fa = t.math('GREATER_THAN', t.math('PINGPONG', a, psize), psize/2)
        if pattern == 'gingham':
            fb = t.math('GREATER_THAN', t.math('PINGPONG', b, psize), psize/2); f = t.math('MULTIPLY', t.math('ADD', fa, fb), .5)
        else: f = fa
        c = t.mix(f, pcol, c)
    if pattern == 'dots':
        vo = t.n('ShaderNodeTexVoronoi', {'Vector': v, 'Scale': 1/psize, 'Randomness': .3}).outputs[0]; c = t.mix(t.math('LESS_THAN', vo, .3), c, pcol)
    we = t.math('ADD', t.math('SINE', t.math('MULTIPLY', a, weave*3)), t.math('SINE', t.math('MULTIPLY', b, weave*3)))
    _mats[k] = _out(t, m, c, rough, 0, t.math('ADD', t.math('MULTIPLY', we, .2), t.math('MULTIPLY', t.noise(v, 30, 3), 1.)), .3, .004, sheen=.35); return _mats[k]
def custom(fn, key=None):
    """fn(t)-> dict for _out(col=..., ...)"""
    m, t = _new('x'); return _out(t, m, **fn(t))

# ---------------------------------------------------------------- geometry
def _ob(me, loc=(0, 0, 0), rot=(0, 0, 0), m=None, name='o', scale=(1, 1, 1)):
    ob = bpy.data.objects.new(name, me); ob.location = loc; ob.rotation_euler = rot; ob.scale = scale
    if m is not None:
        for x in (m if isinstance(m, (list, tuple)) else [m]): me.materials.append(x)
    return _link(ob)
def _smooth(me, on=True): me.polygons.foreach_set('use_smooth', [on]*len(me.polygons))
def _bev(ob, w, seg=2):
    if w <= 0: return
    b = ob.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); b.harden_normals = True
    _smooth(ob.data)
def box(loc, size, m, bevel=.008, rot=(0, 0, 0), seg=2, z0=False):
    """loc=centre (or bottom centre if z0)"""
    sx, sy, sz = [x/2 for x in size]
    v = [(x*sx, y*sy, z*sz) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]
    f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    me = bpy.data.meshes.new('box'); me.from_pydata(v, [], f)
    l = Vector(loc)
    if z0: l = l+Vector((0, 0, sz))
    ob = _ob(me, l, rot, m); _bev(ob, min(bevel, min(sx, sy, sz)*.95), seg); return ob
def cbox(a, b, m, bevel=.008): # corners
    a, b = Vector(a), Vector(b); return box((a+b)/2, [abs(x) for x in (b-a)], m, bevel)
def cushion(loc, size, m, rot=(0, 0, 0), puff=.35, seed=0):
    me = bpy.data.meshes.new('cush'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=6, use_grid_fill=True)
    for v in bm.verts:
        c = v.co; p = Vector(c); r = p.normalized()*1.15
        q = p.lerp(Vector((r.x, r.y, r.z)), puff); q += Vector(mnoise.noise_vector(p*1.3+Vector((seed*3.1, 0, 0))))*.05
        v.co = (q.x*size[0]/2, q.y*size[1]/2, q.z*size[2]/2)
    bm.to_mesh(me); bm.free(); _smooth(me); ob = _ob(me, loc, rot, m); s = ob.modifiers.new('s', 'SUBSURF'); s.levels = 1; s.render_levels = 1; return ob
def cyl(loc, r, h, m, r2=None, rot=(0, 0, 0), bevel=.006, n=32, z0=False, smooth=True):
    r2 = r if r2 is None else r2; me = bpy.data.meshes.new('cyl'); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=max(r, 1e-5), radius2=max(r2, 1e-5), depth=h); bm.to_mesh(me); bm.free()
    l = Vector(loc)
    if z0: l = l+Vector((0, 0, h/2))
    ob = _ob(me, l, rot, m)
    if bevel: _bev(ob, min(bevel, h*.45, max(r, r2)*.45))
    else:
        _smooth(me); me.set_sharp_from_angle(angle=math.radians(40))
    return ob
def between(a, b, r, m, n=12, r2=None):
    a, b = Vector(a), Vector(b); d = b-a; ob = cyl((a+b)/2, r, d.length, m, r2=r2, bevel=0, n=n); ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = d.to_track_quat('Z', 'Y'); return ob
def beamb(a, b, w, h, m, bevel=.004):
    """box beam from a to b"""
    a, b = Vector(a), Vector(b); d = b-a; ob = box((a+b)/2, (w, h, d.length), m, bevel); ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = d.to_track_quat('Z', 'Y'); return ob
def sph(loc, r, m, scale=(1, 1, 1), rot=(0, 0, 0), n=3, bump=0, freq=2, seed=0, flat=False):
    me = bpy.data.meshes.new('sph'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=1)
    if bump:
        for v in bm.verts: v.co *= 1+bump*mnoise.fractal(v.co*freq+Vector((seed*7.7, seed*1.3, 0)), 1., 2., 3)
    bm.to_mesh(me); bm.free(); _smooth(me, not flat); return _ob(me, loc, rot, m, scale=[r*s for s in scale])
def tube(pts, r, m, cyclic=False, smooth=True, res=4):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True; cu.resolution_u = 8
    if smooth and len(pts) > 2:
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
        for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    else:
        sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1)
        for b, p in zip(sp.points, pts): b.co = (*p, 1)
    sp.use_cyclic_u = cyclic; cu.materials.append(m); ob = bpy.data.objects.new('t', cu); return _link(ob)
def lathe(loc, prof, m, n=40, rot=(0, 0, 0), scale=(1, 1, 1), sharp=40):
    v = []; f = []; k = len(prof)
    for i in range(n):
        a = 2*math.pi*i/n
        for r, z in prof: v.append((r*math.cos(a), r*math.sin(a), z))
    for i in range(n):
        for j in range(k-1): f.append((i*k+j, ((i+1) % n)*k+j, ((i+1) % n)*k+j+1, i*k+j+1))
    me = bpy.data.meshes.new('l'); me.from_pydata(v, [], f); me.validate(); _smooth(me); me.set_sharp_from_angle(angle=math.radians(sharp)); return _ob(me, loc, rot, m, scale=scale)
def prism(poly, h, m, loc=(0, 0, 0), rot=(0, 0, 0), bevel=.006):
    """extrude 2D polygon (xy) by h along z"""
    n = len(poly); v = [(x, y, 0) for x, y in poly]+[(x, y, h) for x, y in poly]
    f = [tuple(range(n))[::-1], tuple(range(n, 2*n))]+[(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]
    me = bpy.data.meshes.new('p'); me.from_pydata(v, [], f)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = _ob(me, loc, rot, m); _bev(ob, bevel); return ob
def rrect(w, h, r, n=5):
    p = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for i in range(n+1): a = math.radians(a0+90*i/n); p.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return p
def mesh(v, f, m, loc=(0, 0, 0), smooth=False, mi=None):
    me = bpy.data.meshes.new('m'); me.from_pydata([tuple(x) for x in v], [], [tuple(int(j) for j in x) for x in f]); ob = _ob(me, loc, m=m)
    if smooth: _smooth(me)
    if mi is not None: me.polygons.foreach_set('material_index', np.asarray(mi, dtype=np.int32))
    return ob
def terrain(x0, x1, y0, y1, nx, ny, fn, m):
    v = [(x0+(x1-x0)*i/nx, y0+(y1-y0)*j/ny) for j in range(ny+1) for i in range(nx+1)]; v = [(x, y, fn(x, y)) for x, y in v]
    f = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    return mesh(v, f, m, smooth=True)
def clone(obs, loc=(0, 0, 0), rz=0, s=1):
    """linked copy of a list of objects, transformed about the world origin"""
    M = Matrix.Translation(loc) @ Matrix.Rotation(rz, 4, 'Z') @ (Matrix.Scale(s, 4) if not isinstance(s, (tuple, list)) else Matrix.Diagonal((*s, 1)))
    bpy.context.view_layer.update(); r = []
    for o in (obs if isinstance(obs, (list, tuple)) else [obs]):
        c = o.copy(); _link(c); c.matrix_world = M @ o.matrix_world; r.append(c)
    return r
class grab:
    """with grab() as g: build...  -> g.obs list of created objects; g.hide() removes the originals from render"""
    def __enter__(s): s.b = set(bpy.data.objects); s.obs = []; return s
    def __exit__(s, *a): s.obs = [o for o in bpy.data.objects if o not in s.b]
    def move(s, loc=(0, 0, 0), rz=0, k=1):
        bpy.context.view_layer.update(); M = Matrix.Translation(loc) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Scale(k, 4)
        for o in s.obs: o.matrix_world = M @ o.matrix_world
        return s
    def hide(s):
        for o in s.obs: o.hide_render = True
def place(proto, loc, rz=0, s=1):
    r = clone(proto.obs, loc, rz, s)
    for o in r: o.hide_render = False
    return r

# ---------------------------------------------------------------- nature
def leafmat(c1='#4f8f35', c2='#2c5e2e', tr=.35):
    k = ('leaf', c1, c2)
    if k in _mats: return _mats[k]
    m, t = _new('leaf'); v = t.pos(); n = t.ramp(t.noise(v, 1.6, 4), [(.3, 0.), (.7, 1.)]); f = t.noise(v, 14, 2)
    c = t.mix(n, c1, c2); c = t.mix(t.math('MULTIPLY', f, .5), c, dark(c1, .6))
    d = t.n('ShaderNodeBsdfDiffuse', {0: c}); q = t.n('ShaderNodeBsdfTranslucent', {0: c}); x = t.n('ShaderNodeMixShader', {0: tr, 1: d.outputs[0], 2: q.outputs[0]})
    o = t.n('ShaderNodeOutputMaterial'); t.l.new(x.outputs[0], o.inputs[0]); _mats[k] = m; return m
def leafblob(blobs, m, leaf=.16, dens=60, seed=0, core=.93):
    """blobs: [(centre, radius, zscale)] -> one mesh: bumpy cores + leaf cards"""
    rs = np.random.RandomState(abs(int(seed))); V = []; F = []; nb = 0
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1); iv = np.array([v.co for v in bm.verts]); ifc = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free()
    for bi, (c, r, zs) in enumerate(blobs):
        k = np.array([1+.13*mnoise.noise(Vector(p)*2.2+Vector((bi*3.3+seed, 0, 0))) for p in iv])
        p = iv*k[:, None]*r*core; p[:, 2] *= zs; V.append(p+np.array(c)); F += [tuple(x+nb) for x in ifc]; nb += len(p)
        n = int(dens*r*r*4); d = rs.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
        q = d*r*(.9+.16*rs.rand(n, 1)); q[:, 2] *= zs; q += np.array(c)
        a = rs.normal(size=(n, 3)); a -= .75*(a*d).sum(1)[:, None]*d; a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(d, a); b /= np.linalg.norm(b, axis=1)[:, None]
        s = leaf*(.6+.8*rs.rand(n, 1)); a = a*s; b = b*s*.45
        quad = np.stack([q-a*.5, q+b*.5+d*s*.1, q+a*.5, q-b*.5+d*s*.1], 1).reshape(-1, 3); V.append(quad)
        F += [(nb+4*i, nb+4*i+1, nb+4*i+2, nb+4*i+3) for i in range(n)]; nb += 4*n
    return mesh(np.concatenate(V), F, m, smooth=True)
def tree(loc, h=5, r=1.7, seed=0, c1='#5a9a35', c2='#2c5e2e', trunk='#6b4430', leaf=.2, dens=55, nb=7, bare=.38):
    rs = random.Random(seed); bk = wood(trunk, dark(trunk, .5), 'z', 1.2, .9, .8, 0)
    x, y, z = loc; th = h*bare; top = h-r*.9; tr = .05*h*.62
    tube([(x, y, z-.1), (x+rs.uniform(-.08, .08), y, z+th*.5), (x+rs.uniform(-.15, .15), y, z+th*1.05), (x, y, z+top)], tr, bk)
    cyl((x, y, z), tr*1.5, .25*h*.2, bk, r2=tr*.95, bevel=0, z0=True)
    bl = [((0, 0, top), r, .85)]
    for i in range(nb):
        a = i*2.4+rs.random(); q = r*rs.uniform(.55, .8); bl.append(((math.cos(a)*r*.75, math.sin(a)*r*.75, top+rs.uniform(-.45, .4)*r), q, .85))
        if i < 4: tube([(x, y, z+th*.8), (x+math.cos(a)*r*.35, y+math.sin(a)*r*.35, z+th*1.2), (x+math.cos(a)*r*.7, y+math.sin(a)*r*.7, z+top)], tr*.35, bk)
    ob = leafblob(bl, leafmat(c1, c2), leaf, dens, seed); ob.location = loc; return ob
def bush(loc, r=.5, seed=0, c1='#4f8f35', c2='#24532c', n=5, leaf=.09, dens=220, zs=.8):
    rs = random.Random(seed); bl = [((0, 0, r*.6), r, zs)]
    for i in range(n): a = i*2.4; bl.append(((math.cos(a)*r*.7, math.sin(a)*r*.7, r*rs.uniform(.35, .7)), r*rs.uniform(.5, .7), zs))
    ob = leafblob(bl, leafmat(c1, c2), leaf, dens, seed); ob.location = loc; return ob
def grasspatch(size=1., n=900, h=.09, w=.006, m=None, seed=0, lean=.5):
    """returns object at origin (use grab + place)"""
    rs = np.random.RandomState(abs(int(seed))); p = np.zeros((n, 3)); p[:, :2] = (rs.rand(n, 2)-.5)*size; a = rs.rand(n)*6.283; hh = h*(.5+.8*rs.rand(n)); l = lean*hh*rs.rand(n)
    side = np.stack([np.cos(a), np.sin(a), 0*a], 1)*w; dr = np.stack([-np.sin(a), np.cos(a), 0*a], 1); up = np.array([0, 0, 1.])
    V = np.stack([p-side, p+side, p+side*.6+dr*(l*.35)[:, None]+up*(hh*.6)[:, None], p-side*.6+dr*(l*.35)[:, None]+up*(hh*.6)[:, None], p+dr*l[:, None]+up*hh[:, None]], 1).reshape(-1, 3)
    F = [];
    for i in range(n): F += [(5*i, 5*i+1, 5*i+2, 5*i+3), (5*i+3, 5*i+2, 5*i+4)]
    return mesh(V, F, m or leafmat('#6bab3c', '#3b7a2e'), smooth=True)
def scatter(proto, x0, x1, y0, y1, step, seed=0, skip=None, zf=None, js=.2):
    rs = random.Random(seed); y = y0
    while y < y1:
        x = x0
        while x < x1:
            if not (skip and skip(x, y)): place(proto, (x, y, zf(x, y) if zf else 0), rs.choice((0, 1, 2, 3))*math.pi/2, (1, 1, 1+rs.uniform(-js, js)))
            x += step
        y += step
def cloud(loc, s=6, seed=0, col='#ffffff', e=.35, ecol='#cfe4ff', flat=.55, n=11):
    rs = random.Random(seed); k = ('cl', col, e, ecol)
    if k not in _mats: 
        m, t = _new('cl'); _mats[k] = _out(t, m, col, 1, emit=ecol, estr=e)
    bm = bmesh.new()
    for i in range(n):
        u = (i/(n-1))*2-1; r = (1-abs(u)*.7)*rs.uniform(.28, .42)
        M = Matrix.Translation((u, rs.uniform(-.15, .15), r*.6+rs.uniform(0, .12))) @ Matrix.Diagonal((r, r*.8, r*.85, 1)); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1, matrix=M)
    for v in bm.verts:
        v.co += Vector(mnoise.noise_vector(v.co*4))*.03
        if v.co.z < 0: v.co.z *= .15
    me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); _smooth(me); ob = _ob(me, loc, m=_mats[k], scale=(s, s*.7, s*flat)); ob.visible_shadow = False
    d = Vector(loc); ob.rotation_euler = (0, 0, math.atan2(d.y, d.x)+math.pi/2); return ob

# ---------------------------------------------------------------- light
def aim(ob, tgt):
    ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = (Vector(tgt)-Vector(ob.location)).to_track_quat('-Z', 'Y'); return ob
def _light(kind, loc, col, e, **kw):
    l = bpy.data.lights.new('L', kind); l.color = srgb(col); l.energy = e
    for k, v in kw.items(): setattr(l, k, v)
    ob = bpy.data.objects.new('L', l); ob.location = loc; _link(ob); ob.visible_camera = False; return ob
def area(loc, tgt, col, e, size=1., sy=None, spread=None, gloss=True):
    o = _light('AREA', loc, col, e, size=size)
    if sy: o.data.shape = 'RECTANGLE'; o.data.size_y = sy
    if spread: o.data.spread = math.radians(spread)
    o.visible_glossy = gloss; return aim(o, tgt)
def spot(loc, tgt, col, e, angle=50, blend=.4, r=.05): return aim(_light('SPOT', loc, col, e, spot_size=math.radians(angle), spot_blend=blend, shadow_soft_size=r), tgt)
def point(loc, col, e, r=.05): return _light('POINT', loc, col, e, shadow_soft_size=r)
def sun(d, col, e, ang=1.5):
    """d = direction TOWARDS the sun"""
    o = _light('SUN', Vector(d)*30, col, e, angle=math.radians(ang)); return aim(o, (0, 0, 0))
def sky(stops, light=1., cam=1., sund=None, glow='#ffd9a0', gs=1.5, gp=18, clouds=None, stars=0, lightcol=None):
    """stops [(elev 0..1, col)]; clouds=(col_lit,col_dark,coverage,scale)"""
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes.clear(); t = NT(w.node_tree)
    d = t.n('ShaderNodeTexCoord').outputs['Generated']; x, y, z = t.xyz(d)[:3]; zc = t.math('MAXIMUM', z, 0)
    c = t.ramp(zc, stops)
    if stars:
        vo = t.n('ShaderNodeTexVoronoi', {'Vector': d, 'Scale': 120.}); rnd = t.xyz(vo.outputs[1])[0]
        f = t.math('MULTIPLY', t.math('LESS_THAN', vo.outputs[0], .06), t.math('GREATER_THAN', rnd, .55)); c = t.mix(t.math('MULTIPLY', f, t.math('MULTIPLY', rnd, 1.)), c, (stars, stars, stars*1.1))
    if clouds:
        lit, dk, cov, sc = clouds; k = t.math('ADD', zc, .12)
        q = t.vec(t.math('DIVIDE', x, k), t.math('DIVIDE', y, k), 0)
        n = t.noise(q, sc, 6, .55, .3); f = t.ramp(n, [(1-cov-.06, 0.), (1-cov+.1, 1.)]); f = t.math('MULTIPLY', f, t.ramp(zc, [(0.0, .25), (.12, 1.)]))
        sh = t.ramp(t.noise(t.n('ShaderNodeVectorMath', {0: q, 1: (.12, .1, 0)}).outputs[0], sc, 6, .55, .3), [(1-cov-.05, 0.), (1-cov+.22, 1.)])
        c = t.mix(f, c, t.mix(sh, lit, dk))
    if sund:
        s = Vector(sund).normalized(); dp = t.n('ShaderNodeVectorMath', {0: d, 1: tuple(s)}, operation='DOT_PRODUCT').outputs[1]
        g = t.math('POWER', t.math('MAXIMUM', dp, 0), gp); g2 = t.math('POWER', t.math('MAXIMUM', dp, 0), gp*14)
        gc = srgb(glow); c = t.mix(1., c, t.mix(t.math('MULTIPLY', g, 1.), (0, 0, 0), tuple(v*gs for v in gc)), 'ADD'); c = t.mix(1., c, t.mix(g2, (0, 0, 0), tuple(v*gs*4 for v in gc)), 'ADD')
    a = t.n('ShaderNodeBackground', {0: c, 1: cam}); b = t.n('ShaderNodeBackground', {0: rgba(lightcol) if lightcol else c, 1: light})
    lp = t.n('ShaderNodeLightPath').outputs[0]; m = t.n('ShaderNodeMixShader', {0: lp, 1: b.outputs[0], 2: a.outputs[0]}); o = t.n('ShaderNodeOutputWorld'); t.l.new(m.outputs[0], o.inputs[0])
    return w
def cone(loc, tgt, col, s=.6, L=6, ang=22, r0=.08):
    d = Vector(tgt)-Vector(loc); r1 = r0+L*math.tan(math.radians(ang/2)); n = 48; v = []; f = []
    for i in range(n): a = 2*math.pi*i/n; v += [(r0*math.cos(a), r0*math.sin(a), 0), (r1*math.cos(a), r1*math.sin(a), -L)]
    for i in range(n): j = (i+1) % n; f.append((2*i, 2*j, 2*j+1, 2*i+1))
    o = mesh(v, f, beam(col, s, L), loc, True); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('-Z', 'Y')
    o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False; o['nomist'] = 1; return o

# ---------------------------------------------------------------- camera + render
CAMS = {}
def cam(name, loc, tgt, lens=35, fstop=None, focus=None, fg=None, light=None, marks=None, notes='', pre=None, look=None, roll=0, up=None, spp=None):
    """fg: dict suffix->list of collection names, e.g. {'fg':['FG']}"""
    c = bpy.data.cameras.new(name); c.lens = lens; c.sensor_width = 36; c.clip_end = 2000; o = bpy.data.objects.new(name, c); S.collection.objects.link(o); o.location = loc
    aim(o, tgt)
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus if isinstance(focus, (int, float)) else (Vector(focus)-Vector(loc)).length; c.dof.aperture_blades = 0
    CAMS[name] = dict(o=o, fg=fg or {}, light=light or {}, marks=marks or {}, notes=notes, pre=pre, look=look or {}, spp=spp); return o
def P(o):
    bpy.context.view_layer.update(); f = o.data.lens/36*RX; V = np.array(o.matrix_world.inverted())[:3]
    # x right, y up, -z forward
    return np.array([[f, 0, -RX/2], [0, -f, -RY/2], [0, 0, -1.]]) @ V
def proj(p, X): q = p @ np.array([*X, 1.]); return q[0]/q[2], q[1]/q[2], q[2]
def _render(path, w, h, spp, alpha=False):
    r = S.render; r.resolution_x = w; r.resolution_y = h; S.cycles.samples = spp; r.film_transparent = alpha
    r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '32'; r.filepath = path
    S.view_settings.view_transform = 'Standard'; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(path, check_existing=False); im.colorspace_settings.name = 'Non-Color'; a = np.empty(w*h*4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); os.remove(path)
    return a.reshape(h, w, 4)[::-1].copy()
def _mistmat():
    k = 'mist'
    if k in _mats: return _mats[k]
    m, t = _new('mist'); d = t.n('ShaderNodeCameraData').outputs['View Distance']; z = t.xyz(t.pos())[2]
    e = t.n('ShaderNodeEmission', {0: t.n('ShaderNodeCombineColor', {0: t.math('DIVIDE', d, 100), 1: t.math('DIVIDE', z, 10), 2: 1.}).outputs[0], 1: 1.}); o = t.n('ShaderNodeOutputMaterial'); t.l.new(e.outputs[0], o.inputs[0]); _mats[k] = m; return m
def tone(c, L):
    import cv2
    x = np.maximum(c, 0)*L.get('exp', 1.)
    x = x*np.array(L.get('wb', (1, 1, 1)), np.float32)
    f = lambda v: np.clip((v*(2.51*v+.03))/(v*(2.43*v+.59)+.14), 0, 1)
    pc = f(x*.72); mx = x.max(2, keepdims=True)+1e-6; hp = x/mx*f(mx*.72)
    y = pc*.72+hp*.28
    lum = (y*np.array([.25, .62, .13], np.float32)).sum(2, keepdims=True); y = lum+(y-lum)*L.get('sat', 1.08)
    y = np.clip(y, 0, 1); y = np.where(y <= .0031308, y*12.92, 1.055*np.power(y, 1/2.4)-.055)
    l2 = y.mean(2, keepdims=True); sh = np.array(L.get('shadow', (.13, .06, .22)), np.float32)*L.get('lift', .55)
    y = y+(1-y)*sh*(1-l2)**4
    g = L.get('gamma', 1.); return np.clip(y, 0, 1)**g
def finish(name, img, mist, path, L):
    import cv2
    h, w = img.shape[:2]; a = img[..., 3:4]; c = img[..., :3]
    if mist is not None and L.get('haze'):
        D, col, mxh = L['haze'][:3]; m = mist[..., :1]*100/np.maximum(mist[..., 2:3], 1e-3); f = (1-np.exp(-m/D))*mxh*np.clip(mist[..., 2:3], 0, 1)
        c = c*(1-f)+np.array(srgb(col), np.float32)*f*(L['haze'][3] if len(L['haze']) > 3 else 1.)
    if mist is not None:
        b = L.get('bloom', .12); hi = np.minimum(np.maximum(c*L.get('exp', 1)-L.get('bth', .9), 0), 6); s = w/2304
        g = sum(cv2.GaussianBlur(hi, (0, 0), q*s) for q in (8, 28, 90))/3; c = c+g*b*3/L.get('exp', 1)
        y = tone(c, L)
        y = (y*255+np.random.RandomState(1).rand(h, w, 1)-.5).clip(0, 255).astype(np.uint8); cv2.imwrite(path, y[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 4])
    else:
        c = c/np.maximum(a, 1e-3); y = tone(c, L); y = (np.concatenate([y[..., ::-1], np.clip(a, 0, 1)], 2)*255+.5).clip(0, 255).astype(np.uint8); y[a[..., 0] < .004] = 0; cv2.imwrite(path, y, [cv2.IMWRITE_PNG_COMPRESSION, 4])
def up(im, w, h, sharp=True):
    import cv2
    if im.shape[1] == w: return im
    im = np.where(np.isfinite(im), im, 0); lo = im
    x = np.log1p(np.maximum(im[..., :3], 0)*4); a = im[..., 3:]; r = lambda q: cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC)
    x = r(x); a = np.clip(r(a if a.shape[2] > 1 else a[..., 0]).reshape(h, w, -1), 0, 1)
    if sharp: x = x+.45*(x-cv2.GaussianBlur(x, (0, 0), 1.3))
    return np.concatenate([np.maximum(np.expm1(x)/4, 0), a], 2).astype(np.float32)
def vis(show):
    for o in bpy.data.objects:
        if o.type in ('LIGHT', 'CAMERA'): continue
        o.visible_camera = show(o) and CAMNOW[0] not in o.get('hidecam','').split(',')
LOOK = {}; CAMNOW = ['']
def hidefrom(names):
    for o in bpy.data.objects:
        if o.name not in _SEEN: o['hidecam'] = names
_SEEN = set()
def mark_seen(): _SEEN.update(o.name for o in bpy.data.objects)
def go(setname):
    """CLI: script.py [test|final] [cams comma list] [spp]"""
    import cv2
    a = sys.argv[1:]; final = bool(a) and a[0] == 'final'; pick = a[1].split(',') if len(a) > 1 and a[1] != 'all' else list(CAMS)
    w, h = (RX, RY) if final else (768, 432); spp0 = int(a[2]) if len(a) > 2 else (56 if final else 20)
    out = PL if final else BD
    colof = {o.name: [c.name for c in o.users_collection] for o in bpy.data.objects}
    for name in pick:
        CAMNOW[0] = name; C = CAMS[name]; S.camera = C['o']; L = {**LOOK, **C['look']}; t0 = time.time()
        if C['pre']: C['pre']()
        colof = {o.name: [c.name for c in o.users_collection] for o in bpy.data.objects}
        dof = C['o'].data.dof; cu = dof.use_dof and dof.aperture_fstop < 1.4; rs = (.5 if cu else float(os.environ.get('RS', .75))) if final else 1
        fw, fh = w, h; rw, rh = int(w*rs), int(h*rs)
        base = f'{out}/{setname}_{name}'; allfg = set(sum(C['fg'].values(), []))
        spp = C['spp'] if (C['spp'] and final and len(a) < 3) else spp0
        vis(lambda o: not (set(colof[o.name]) & allfg))
        img = _render(f'{BD}/_{setname}{name}.exr', rw, rh, spp); S.cycles.use_denoising = False
        no = [o for o in bpy.data.objects if o.get('nomist') and o.visible_camera]
        for o in no: o.visible_camera = False
        vl = bpy.context.view_layer; vl.material_override = _mistmat(); mist = _render(f'{BD}/_{setname}{name}m.exr', rw, rh, 8); vl.material_override = None; S.cycles.use_denoising = True
        finish(name, up(img, w, h), up(mist, w, h, False), base+'.png', L)
        for sfx, cols in C['fg'].items():
            vis(lambda o: bool(set(colof[o.name]) & set(cols)))
            finish(name, up(_render(f'{BD}/_{setname}{name}f.exr', rw, rh, max(16, spp*3//4), True), w, h), None, f'{base}_{sfx}.png', L)
        p = P(C['o']); li = dict(dir=[-.6, -.8], tint=[1, 1, 1], shade=[.6, .5, .8], rim=[1, .9, .8], rim_side=0, ambient=.6); li.update(C['light'])
        json.dump(dict(P=p.tolist(), light=li, marks={k: [round(float(x), 3) for x in v] for k, v in C['marks'].items()}, notes=C['notes']), open(base+'.json', 'w'), indent=1)
        # stick check
        im = cv2.imread(base+'.png'); k = w/RX
        def over(im):
            for sfx in C['fg']:
                f = cv2.imread(f'{base}_{sfx}.png', -1).astype(np.float32); al = f[..., 3:]/255; im = (im*(1-al)+f[..., :3]*al).astype(np.uint8)
            return im
        for mk, X in C['marks'].items():
            hh = .82 if 'seat' in mk else (1.05 if 'kid' in mk else 1.6)
            u, v, q = proj(p, X); u2, v2, q2 = proj(p, (X[0], X[1], X[2]+hh))
            if q > 0 and q2 > 0:
                cv2.line(im, (int(u*k), int(v*k)), (int(u2*k), int(v2*k)), (60, 255, 60), max(1, int(3*w/768))); r = int(abs(v2-v)*k*.13/hh*1.2)+1; cv2.circle(im, (int(u2*k), int(v2*k+r)), r, (255, 255, 255), max(1, int(2*w/768))); cv2.putText(im, mk, (int(u2*k)+4, int(v2*k)), 0, .4*w/768, (0, 255, 255), max(1, int(w/768)))
        im = over(im); 
        cv2.imwrite(f'{BD}/{setname}_{name}_chk.jpg', cv2.resize(im, (768, 432), interpolation=cv2.INTER_AREA))
        print(f'## {setname}_{name} {time.time()-t0:.1f}s', flush=True)
def sheet(names, out, cols=2):
    import cv2
    ims = [cv2.resize(cv2.imread(n), (768, 432), interpolation=cv2.INTER_AREA) for n in names]
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[i:i+cols]) for i in range(0, len(ims), cols)]))
