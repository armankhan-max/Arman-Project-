"""3D reconstructions for OBSIDIAN FILES, rendered with Blender Eevee (headless).

Usage: blender -b --factory-startup -P blender_scenes.py -- <out_dir> [name ...]
Each scene is built from scratch in code (no external assets), so everything is original.
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/renders"
ONLY = set(argv[1:])
os.makedirs(OUT, exist_ok=True)
RW, RH = int(os.environ.get("RW", 2400)), int(os.environ.get("RH", 1350))


# ------------------------------------------------------------------ basics
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = RW, RH
    sc.render.resolution_percentage = 100
    e = sc.eevee
    e.taa_render_samples = 48
    e.use_gtao = True
    e.gtao_distance = 1.2
    e.use_bloom = True
    e.bloom_intensity = 0.06
    e.bloom_threshold = 0.9
    e.use_soft_shadows = True
    e.shadow_cube_size = "2048"
    e.shadow_cascade_size = "2048"
    e.use_ssr = True
    e.use_ssr_refraction = True
    e.use_volumetric_lights = True
    e.volumetric_tile_size = "8"
    sc.view_settings.view_transform = "Filmic"
    sc.view_settings.look = "High Contrast"
    sc.view_settings.exposure = 0.0
    w = bpy.data.worlds.new("W")
    sc.world = w
    w.use_nodes = True
    return sc


def world_color(col, strength=1.0):
    bg = bpy.context.scene.world.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (*col, 1)
    bg.inputs[1].default_value = strength


def world_gradient(stops, strength=1.0):
    """stops: list of (pos 0..1 bottom->top elevation, rgb)."""
    nt = bpy.context.scene.world.node_tree
    n = nt.nodes
    tc = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ")
    mr = n.new("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = -0.15, 0.6
    cr = n.new("ShaderNodeValToRGB")
    els = cr.color_ramp.elements
    els[0].position, els[0].color = stops[0][0], (*stops[0][1], 1)
    els[1].position, els[1].color = stops[-1][0], (*stops[-1][1], 1)
    for p, c in stops[1:-1]:
        el = els.new(p)
        el.color = (*c, 1)
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs[2], mr.inputs[0])
    nt.links.new(mr.outputs[0], cr.inputs[0])
    bg = n["Background"]
    nt.links.new(cr.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength


def mat(name, col=(0.5, 0.5, 0.5), metal=0.0, rough=0.5, emit=None, es=0.0, alpha=1.0, trans=0.0, ior=1.45):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*col, 1)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    p.inputs["IOR"].default_value = ior
    if emit is not None:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = es
    if trans:
        p.inputs["Transmission Weight"].default_value = trans
        m.use_screen_refraction = True
        m.blend_method = "BLEND" if alpha < 1 else "OPAQUE"
    if alpha < 1:
        p.inputs["Alpha"].default_value = alpha
        m.blend_method = "BLEND"
        m.shadow_method = "HASHED"
        m.show_transparent_back = False
    return m


def emis(name, col, s):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*col, 1)
    e.inputs[1].default_value = s
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def put(obj, m):
    obj.data.materials.clear()
    obj.data.materials.append(m)
    return obj


def box(loc, size, m=None, name="box"):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if m:
        put(o, m)
    return o


def cyl(loc, r, d, m=None, verts=48, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d, location=loc, rotation=rot)
    o = bpy.context.object
    if m:
        put(o, m)
    bpy.ops.object.shade_smooth()
    return o


def sphere(loc, r, m=None, scale=(1, 1, 1), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc)
    o = bpy.context.object
    o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.shade_smooth()
    if m:
        put(o, m)
    return o


def plane(loc, size, m=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=size, location=loc, rotation=rot)
    o = bpy.context.object
    if m:
        put(o, m)
    return o


def bevel(o, w=0.02, seg=3):
    md = o.modifiers.new("bev", "BEVEL")
    md.width, md.segments = w, seg
    return o


def camera(loc, look, lens=35, dof=None, fstop=2.8, shift=(0, 0)):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object
    d = Vector(look) - Vector(loc)
    c.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    c.data.lens = lens
    c.data.shift_x, c.data.shift_y = shift
    c.data.clip_end = 2000
    if dof:
        c.data.dof.use_dof = True
        c.data.dof.focus_distance = dof
        c.data.dof.aperture_fstop = fstop
    bpy.context.scene.camera = c
    return c


def light(kind, loc, energy, col=(1, 1, 1), size=1.0, look=None, spot=None):
    bpy.ops.object.light_add(type=kind, location=loc)
    l = bpy.context.object
    l.data.energy = energy
    l.data.color = col
    if kind in ("AREA",):
        l.data.size = size
    elif kind in ("POINT", "SPOT"):
        l.data.shadow_soft_size = size
    elif kind == "SUN":
        l.data.angle = size
    if spot and kind == "SPOT":
        l.data.spot_size = spot
        l.data.spot_blend = 0.6
    if look is not None:
        d = Vector(look) - Vector(loc)
        l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return l


def fog(density=0.02, col=(0.6, 0.65, 0.75), size=200):
    bpy.ops.mesh.primitive_cube_add(size=size, location=(0, 0, size / 2 - 5))
    o = bpy.context.object
    m = bpy.data.materials.new("fog")
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    v = nt.nodes.new("ShaderNodeVolumePrincipled")
    v.inputs["Density"].default_value = density
    v.inputs["Color"].default_value = (*col, 1)
    nt.links.new(v.outputs[0], out.inputs["Volume"])
    put(o, m)
    bpy.context.scene.eevee.volumetric_end = size
    return o


def noise_ground(size, m, scale=2.0, strength=0.6, sub=7, loc=(0, 0, 0)):
    o = plane(loc, size, m)
    md = o.modifiers.new("sub", "SUBSURF")
    md.subdivision_type = "SIMPLE"
    md.levels = md.render_levels = sub
    tx = bpy.data.textures.new("n", "CLOUDS")
    tx.noise_scale = scale
    d = o.modifiers.new("disp", "DISPLACE")
    d.texture = tx
    d.strength = strength
    return o


def tex_mat(name, base, rough=0.9, noise_scale=8.0, var=0.25, bump=0.3, metal=0.0):
    """Principled with noise-varied color and bump."""
    m = mat(name, base, metal, rough)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = noise_scale
    nz.inputs["Detail"].default_value = 8
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (*[c * (1 - var) for c in base], 1)
    cr.color_ramp.elements[1].color = (*[min(1, c * (1 + var)) for c in base], 1)
    nt.links.new(nz.outputs["Fac"], cr.inputs[0])
    nt.links.new(cr.outputs[0], p.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs[0], p.inputs["Normal"])
    return m


def render(name):
    sc = bpy.context.scene
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name, flush=True)


# ------------------------------------------------------------------ scenes
def tablets(macro=False):
    reset()
    random.seed(4)
    world_color((0.01, 0.012, 0.016), 1)
    surf = tex_mat("surf", (0.05, 0.055, 0.065), rough=0.55, noise_scale=40, var=0.3, bump=0.05)
    plane((0, 0, 0), 40, surf)
    foil = tex_mat("foil", (0.75, 0.76, 0.78), rough=0.28, noise_scale=60, var=0.08, bump=0.15, metal=1.0)
    card = box((0, 0, 0.02), (6.4, 2.8, 0.04), foil)
    bevel(card, 0.05)
    pillm = tex_mat("pill", (0.92, 0.92, 0.9), rough=0.6, noise_scale=90, var=0.05, bump=0.08)
    glass = mat("blister", (0.9, 0.93, 1.0), 0, 0.05, alpha=0.32, trans=0.0)
    for i in range(5):
        for j in range(2):
            x, y = -2.5 + i * 1.25, -0.62 + j * 1.24
            sphere((x, y, 0.04), 0.52, glass, scale=(1, 1, 0.42))
            if (i, j) not in ((3, 1),):
                sphere((x, y, 0.13), 0.38, pillm, scale=(1, 1, 0.24))
    # loose pill
    sphere((3.9, -1.7, 0.09), 0.38, pillm, scale=(1, 1, 0.24))
    o = bpy.context.object
    o.rotation_euler = (0.0, 0.25, 0.4)
    card.rotation_euler = (0, 0, 0.32)
    for ob in bpy.data.objects:
        if ob.type == "MESH" and ob.name not in ("Plane",) and ob != card and (ob.location - Vector((3.9, -1.7, 0.09))).length > 0.1 and ob.location.z < 1 and abs(ob.location.x) < 3.3:
            ob.parent = card
    light("AREA", (-4, 3, 6), 900, (0.8, 0.88, 1.0), size=4, look=(0, 0, 0))
    light("AREA", (5, -4, 2.5), 250, (1.0, 0.75, 0.5), size=2, look=(0, 0, 0))
    light("POINT", (0, 6, 1.0), 120, (0.6, 0.7, 1.0), size=1)
    if macro:
        camera((2.2, -3.6, 2.2), (0.3, 0.1, 0.0), lens=85, dof=4.6, fstop=1.4)
    else:
        camera((3.2, -6.5, 5.2), (0.2, 0.2, 0), lens=50, dof=8.8, fstop=2.2)
    render("tablets_macro" if macro else "tablets")


def city(variant=1):
    reset()
    random.seed(11 + variant)
    world_color((0.006, 0.008, 0.014), 1)
    ground = tex_mat("asphalt", (0.025, 0.027, 0.03), rough=0.8, noise_scale=30, var=0.3, bump=0.05)
    plane((0, 0, 0), 400, ground)
    # window emission material: brick texture as mask
    m = bpy.data.materials.new("facade")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.05, 0.05, 0.055, 1)
    p.inputs["Roughness"].default_value = 0.7
    tc = nt.nodes.new("ShaderNodeTexCoord")
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.2
    br.inputs["Mortar Size"].default_value = 0.09
    br.offset = 0.0
    br.inputs["Color1"].default_value = (1, 0.72, 0.42, 1)
    br.inputs["Color2"].default_value = (0.0, 0.0, 0.0, 1)
    br.inputs["Mortar"].default_value = (0, 0, 0, 1)
    br.inputs["Brick Width"].default_value = 0.55
    br.inputs["Row Height"].default_value = 0.32
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 6
    mul = nt.nodes.new("ShaderNodeMixRGB")
    mul.blend_type = "MULTIPLY"
    mul.inputs[0].default_value = 1
    th = nt.nodes.new("ShaderNodeValToRGB")
    th.color_ramp.elements[0].position = 0.52
    th.color_ramp.elements[1].position = 0.56
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], th.inputs[0])
    nt.links.new(br.outputs["Color"], mul.inputs[1])
    nt.links.new(th.outputs["Color"], mul.inputs[2])
    nt.links.new(mul.outputs[0], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = 4.5
    roof = mat("roof", (0.04, 0.042, 0.045), 0, 0.8)
    N = 15
    for i in range(-N, N):
        for j in range(-N, N):
            if i % 4 == 0 or j % 5 == 0:
                continue  # streets
            if random.random() < 0.12:
                continue
            h = random.choice([3, 4, 5, 6, 8, 10, 14]) * random.uniform(0.8, 1.2)
            b = box((i * 3.0, j * 3.0, h / 2), (2.5, 2.5, h), m)
            b.data.materials.append(roof)
            for f in b.data.polygons:
                if f.normal.z > 0.9:
                    f.material_index = 1
    # street lights
    sl = emis("street", (1.0, 0.6, 0.3), 6)
    for i in range(-N, N, 4):
        for j in range(-N, N, 2):
            plane((i * 3.0, j * 3.0, 0.05), 0.35, sl)
    fog(0.0025, (0.5, 0.55, 0.7), 300)
    light("SUN", (0, 0, 50), 0.5, (0.5, 0.6, 1.0), size=0.1, look=(10, 20, 0))
    if variant == 1:
        camera((-30, -52, 40), (2, 2, 0), lens=38, dof=None)
    else:
        camera((24, -28, 16), (-5, 8, 4), lens=30)
    render("city_night" if variant == 1 else "city_night2")


def dome_site(mode="dusk"):
    reset()
    random.seed(3)
    if mode == "night":
        world_gradient([(0.0, (0.01, 0.012, 0.02)), (0.35, (0.03, 0.04, 0.07)), (1.0, (0.005, 0.007, 0.015))], 1.0)
    else:
        world_gradient([(0.0, (0.02, 0.02, 0.025)), (0.22, (0.55, 0.2, 0.06)), (0.3, (0.25, 0.12, 0.09)),
                        (0.5, (0.05, 0.06, 0.11)), (1.0, (0.01, 0.015, 0.035))], 1.0)
    sand = tex_mat("sand", (0.16, 0.12, 0.085) if mode != "night" else (0.06, 0.055, 0.05), rough=0.95, noise_scale=3, var=0.25, bump=0.2)
    noise_ground(1200, sand, scale=60, strength=4, sub=7, loc=(0, 0, -1.5))
    concrete = tex_mat("concrete", (0.32, 0.31, 0.29), rough=0.85, noise_scale=12, var=0.15, bump=0.1)
    silver = mat("dome", (0.75, 0.76, 0.78), 1.0, 0.25)
    # reactor dome
    cyl((0, 0, 7), 14, 14, concrete)
    sphere((0, 0, 14), 14, silver, scale=(1, 1, 0.82))
    # stack
    cyl((30, 18, 30), 2.4, 60, concrete, verts=32)
    # long low buildings
    for k in range(10):
        x = random.uniform(-120, 140)
        y = random.uniform(-30, 90)
        if abs(x) < 25 and abs(y) < 25:
            continue
        L = random.uniform(20, 60)
        box((x, y, 4), (L, random.uniform(10, 22), random.uniform(5, 9)), concrete)
    box((-55, 10, 6), (70, 22, 12), concrete)  # windowless building
    # fence posts
    pm = mat("post", (0.1, 0.1, 0.1), 0.5, 0.6)
    for k in range(70):
        cyl((-180 + k * 5.5, -70, 1.3), 0.12, 2.6, pm, verts=8)
    if mode == "night":
        lampc = (1.0, 0.55, 0.2)
        for k in range(12):
            x = -150 + k * 28
            light("POINT", (x, -60, 9), 9000, lampc, size=0.3)
            sphere((x, -60, 9), 0.5, emis("lamp", lampc, 40))
        light("SUN", (0, 0, 10), 0.08, (0.4, 0.5, 0.9), size=0.05, look=(30, 50, 0))
        camera((-40, -260, 22), (5, 10, 12), lens=60)
        render("dome_night")
        return
    sun = light("SUN", (0, 0, 10), 3.2, (1.0, 0.55, 0.28), size=0.02, look=(-0.2, -1, -0.12))
    sun.rotation_euler = (math.radians(86), 0, math.radians(200))
    light("SUN", (0, 0, 10), 0.25, (0.4, 0.5, 0.9), size=0.3, look=(0.3, 1, -1))
    fog(0.0012, (0.9, 0.6, 0.45), 900)
    if mode == "dusk":
        camera((-30, -330, 10), (10, 0, 16), lens=70)
        render("dome_dusk")
    else:
        camera((140, -160, 35), (-10, 10, 10), lens=50)
        render("dome_dusk2")


def machon2():
    reset()
    world_gradient([(0.0, (0.004, 0.005, 0.01)), (0.3, (0.025, 0.035, 0.07)), (1.0, (0.003, 0.004, 0.01))], 1)
    ground = tex_mat("g", (0.05, 0.045, 0.04), rough=0.95, noise_scale=6, var=0.3, bump=0.1)
    plane((0, 0, 0), 600, ground)
    wall = tex_mat("wall", (0.22, 0.2, 0.18), rough=0.9, noise_scale=4, var=0.2, bump=0.15)
    box((0, 30, 8), (220, 30, 16), wall)
    box((0, 30, 16.6), (222, 31, 1.2), mat("cap", (0.08, 0.08, 0.08), 0, 0.7))
    pm = mat("pole", (0.04, 0.04, 0.04), 0.6, 0.5)
    lampc = (1.0, 0.58, 0.22)
    for k in range(6):
        x = -90 + k * 36
        cyl((x, 8, 5), 0.18, 10, pm, verts=12)
        sphere((x, 8.6, 10.1), 0.45, emis("lamp", lampc, 60))
        light("SPOT", (x, 9, 10), 60000, lampc, size=0.4, look=(x, 15, 3), spot=math.radians(95))
    cyl((70, 50, 22), 1.6, 44, mat("stack", (0.15, 0.15, 0.15), 0, 0.8), verts=24)
    sphere((75, 52, 44.5), 0.25, emis("red", (1, 0.05, 0.02), 80))
    fog(0.008, (0.5, 0.55, 0.7), 400)
    camera((-25, -85, 6), (0, 25, 9), lens=38)
    render("machon2")


def corridor(dim=False):
    reset()
    world_color((0, 0, 0), 0)
    wm = tex_mat("w", (0.03, 0.03, 0.032), rough=0.35, noise_scale=20, var=0.2, bump=0.05)
    L = 120
    box((0, L / 2, -0.05), (6, L, 0.1), wm)
    box((0, L / 2, 4.05), (6, L, 0.1), wm)
    box((-3.05, L / 2, 2), (0.1, L, 4.2), wm)
    box((3.05, L / 2, 2), (0.1, L, 4.2), wm)
    strip = emis("strip", (1.0, 0.93, 0.82), 14 if not dim else 6)
    for k in range(14):
        y = 6 + k * 8.5
        box((-2.98, y, 2), (0.05, 0.14, 3.0), strip)
        box((2.98, y, 2), (0.05, 0.14, 3.0), strip)
    fog(0.03 if not dim else 0.05, (0.7, 0.7, 0.75), 140)
    camera((0, -2, 1.8), (0, 60, 1.7), lens=28)
    render("corridor_dim" if dim else "corridor")


def schematic(variant):
    reset()
    world_color((0.004, 0.006, 0.01), 1)
    # glowing grid floor
    gm = bpy.data.materials.new("grid")
    gm.use_nodes = True
    nt = gm.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (0.01, 0.012, 0.016, 1)
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 0.25
    br.inputs["Mortar Size"].default_value = 0.012
    br.offset = 0.0
    br.inputs["Brick Width"].default_value = 1
    br.inputs["Row Height"].default_value = 1
    br.inputs["Color1"].default_value = (0, 0, 0, 1)
    br.inputs["Color2"].default_value = (0, 0, 0, 1)
    br.inputs["Mortar"].default_value = (0.25, 0.55, 0.6, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = 0.6
    plane((0, 0, 0), 400, gm)
    edge = emis("edge", (0.35, 0.85, 0.9), 3.0)
    glass = mat("glass", (0.25, 0.6, 0.65), 0, 0.2, alpha=0.07)
    slab = mat("slab", (0.3, 0.7, 0.75), 0, 0.3, alpha=0.12)
    W, D, FH = 40, 18, 4.0
    levels = 8  # 2 above ground + 6 below; draw ground at z=0, building shifted so it is "cut away"
    z0 = 0.0
    for lv in range(levels):
        z = z0 + lv * FH
        box((0, 0, z + 0.1), (W, D, 0.2), slab)
    shell = box((0, 0, z0 + levels * FH / 2), (W, D, levels * FH), glass)
    wf = box((0, 0, z0 + levels * FH / 2), (W, D, levels * FH), edge)
    md = wf.modifiers.new("wf", "WIREFRAME")
    md.thickness = 0.12
    for lv in range(levels + 1):
        r = box((0, 0, z0 + lv * FH), (W, D, 0.05), edge)
        m2 = r.modifiers.new("wf", "WIREFRAME")
        m2.thickness = 0.1
    # equipment per level (levels 0..5 are underground levels from bottom: 0 = deepest)
    dim_eq = mat("eqdim", (0.25, 0.2, 0.12), 0, 0.6, emit=(0.8, 0.5, 0.2), es=0.15)
    hot_eq = mat("eqhot", (0.9, 0.55, 0.2), 0, 0.5, emit=(1.0, 0.55, 0.18), es=2.2)
    red_eq = mat("eqred", (0.9, 0.15, 0.1), 0, 0.5, emit=(1.0, 0.12, 0.08), es=3.0)
    red_slab = mat("redslab", (0.8, 0.1, 0.08), 0, 0.4, emit=(1, 0.1, 0.06), es=1.2, alpha=0.6)
    for lv in range(levels - 2):  # six underground levels: index 0 deepest .. 5 top underground
        z = z0 + lv * FH
        hot = False
        if variant == "hall" and lv >= 2:
            hot = True
        if variant == "parts" and lv == 1:
            hot = True
        mm = hot_eq if hot else dim_eq
        if variant == "bottom" and lv == 0:
            mm = red_eq
            box((0, 0, z + 0.3), (W - 1, D - 1, 0.3), red_slab)
        if variant == "ghost":
            mm = dim_eq
        for k in range(9):
            x = -W / 2 + 3 + k * (W - 6) / 8
            box((x, -2, z + 1.2), (2.2, 3.5, 2.0 if lv != 1 else 1.2), mm)
            box((x, 4, z + 1.0), (1.6, 2.0, 1.6), mm)
    # ground line (cut plane) at top of level 6
    gz = z0 + 6 * FH
    gl = emis("ground", (0.9, 0.9, 0.85), 2.5)
    box((0, -D / 2 - 0.05, gz), (W + 30, 0.08, 0.08), gl)
    light("AREA", (0, -30, 60), 3000, (0.6, 0.8, 1.0), size=30, look=(0, 0, 10))
    if variant == "ghost":
        camera((48, -62, 40), (0, 0, 14), lens=42)
    else:
        camera((52, -58, 30), (0, 0, 13), lens=40)
    render("schematic_" + variant)


def drums():
    reset()
    random.seed(8)
    world_color((0, 0, 0), 0)
    steel = tex_mat("steel", (0.2, 0.22, 0.22), rough=0.5, noise_scale=3, var=0.3, bump=0.03, metal=0.85)
    floor = tex_mat("floor", (0.05, 0.05, 0.05), rough=0.6, noise_scale=8, var=0.3, bump=0.2, metal=0.5)
    plane((0, 0, 0), 80, floor)
    box((0, 12, 6), (60, 0.5, 12), floor)
    for i in range(-6, 7):
        for j in range(-3, 5):
            o = cyl((i * 1.35 + (0.3 if j % 2 else 0), j * 1.35, 0.9), 0.6, 1.8, steel, verts=32)
            o.rotation_euler.z = random.random() * 6
            cyl((o.location.x, o.location.y, 0.6), 0.615, 0.06, steel, verts=32)
            cyl((o.location.x, o.location.y, 1.2), 0.615, 0.06, steel, verts=32)
    light("SPOT", (1, -2, 12), 30000, (0.85, 0.9, 1.0), size=0.5, look=(0, 1, 0), spot=math.radians(60))
    light("POINT", (-8, -8, 3), 300, (1.0, 0.6, 0.3), size=1)
    fog(0.04, (0.8, 0.85, 0.9), 60)
    camera((6, -11, 6), (0, 1.5, 0.8), lens=35, dof=13, fstop=4)
    render("drums")


def krytron():
    reset()
    world_color((0.003, 0.004, 0.007), 1)
    surf = tex_mat("surf", (0.03, 0.032, 0.036), rough=0.4, noise_scale=30, var=0.2, bump=0.03)
    plane((0, 0, 0), 30, surf)
    glass = mat("glass", (0.9, 0.95, 1.0), 0, 0.03, alpha=0.18)
    metal = mat("metal", (0.7, 0.66, 0.6), 1.0, 0.3)
    glow = emis("glow", (0.45, 0.6, 1.0), 25)
    t = cyl((0, 0, 0.45), 0.42, 2.4, glass, rot=(0, math.radians(90), 0))
    sphere((1.2, 0, 0.45), 0.42, glass, scale=(0.5, 1, 1))
    cyl((-1.25, 0, 0.45), 0.43, 0.25, metal, rot=(0, math.radians(90), 0))
    cyl((-0.3, 0, 0.45), 0.05, 0.9, metal, rot=(0, math.radians(90), 0))
    cyl((0.45, 0, 0.45), 0.05, 0.9, metal, rot=(0, math.radians(90), 0))
    sphere((0.07, 0, 0.45), 0.08, glow)
    light("POINT", (0.07, 0, 0.45), 30, (0.45, 0.6, 1.0), size=0.05)
    for k, y in enumerate((-0.15, 0.0, 0.15)):
        cyl((-2.4, y, 0.45), 0.02, 2.0, metal, rot=(0, math.radians(90), 0))
    light("AREA", (-2, 3, 4), 300, (0.8, 0.85, 1.0), size=3, look=(0, 0, 0))
    light("AREA", (3, -3, 2), 120, (1.0, 0.7, 0.45), size=2, look=(0, 0, 0))
    camera((2.4, -3.8, 2.0), (-0.2, 0, 0.4), lens=60, dof=4.6, fstop=1.8)
    render("krytron")


def control_room():
    reset()
    random.seed(2)
    world_color((0, 0, 0), 0)
    panel = tex_mat("panel", (0.16, 0.17, 0.17), rough=0.45, noise_scale=20, var=0.15, bump=0.05, metal=0.3)
    floor = tex_mat("floor", (0.03, 0.03, 0.03), rough=0.3, noise_scale=10, var=0.2, bump=0.02)
    plane((0, 0, 0), 80, floor)
    box((0, 6, 3), (40, 0.6, 6), panel)
    gface = mat("gauge", (0.85, 0.83, 0.78), 0, 0.4, emit=(0.9, 0.85, 0.7), es=0.25)
    rim = mat("rim", (0.05, 0.05, 0.05), 0.8, 0.3)
    for i in range(-18, 19):
        for j in range(0, 5):
            x, z = i * 1.0, 1.4 + j * 0.95
            cyl((x, 5.66, z), 0.34, 0.1, rim, rot=(math.radians(90), 0, 0))
            cyl((x, 5.6, z), 0.28, 0.06, gface, rot=(math.radians(90), 0, 0))
            if random.random() < 0.25:
                c = random.choice([(1, 0.25, 0.1), (0.2, 1, 0.4), (1, 0.7, 0.2)])
                sphere((x + 0.42, 5.62, z - 0.3), 0.05, emis("led", c, 30))
    box((0, 4.5, 0.6), (40, 2.2, 1.2), panel)  # desk console
    light("AREA", (0, 0, 7), 900, (0.75, 0.85, 1.0), size=12, look=(0, 6, 3))
    light("POINT", (-6, 2, 2), 150, (1.0, 0.6, 0.3), size=1)
    fog(0.02, (0.6, 0.65, 0.7), 60)
    camera((-12, -2, 2.4), (6, 6, 2.8), lens=32, dof=14, fstop=2.0)
    render("control_room")


def bricks():
    reset()
    world_color((0, 0, 0), 0)
    m = bpy.data.materials.new("brick")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 2.2
    br.inputs["Color1"].default_value = (0.13, 0.12, 0.11, 1)
    br.inputs["Color2"].default_value = (0.09, 0.085, 0.08, 1)
    br.inputs["Mortar"].default_value = (0.03, 0.03, 0.03, 1)
    br.inputs["Mortar Size"].default_value = 0.015
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (math.radians(90), 0, 0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], p.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.6
    nt.links.new(br.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs[0], p.inputs["Normal"])
    p.inputs["Roughness"].default_value = 0.9
    box((0, 0.3, 2.2), (2.6, 0.2, 4.4), m)
    frame = mat("frame", (0.25, 0.26, 0.27), 0.9, 0.35)
    box((-1.45, 0, 2.3), (0.3, 0.8, 4.6), frame)
    box((1.45, 0, 2.3), (0.3, 0.8, 4.6), frame)
    box((0, 0, 4.7), (3.2, 0.8, 0.3), frame)
    wall = tex_mat("wall", (0.07, 0.07, 0.072), rough=0.7, noise_scale=6, var=0.2, bump=0.05)
    box((0, 0.6, 3), (20, 0.3, 8), wall)
    plane((0, -5, 0), 30, tex_mat("fl", (0.04, 0.04, 0.04), rough=0.4))
    light("SPOT", (0, -1.2, 6.5), 1500, (1.0, 0.85, 0.65), size=0.2, look=(0, 0.3, 1.5), spot=math.radians(55))
    fog(0.03, (0.7, 0.7, 0.7), 40)
    camera((0.8, -7.5, 2.2), (0, 0.3, 2.3), lens=40)
    render("bricks")


def tanker():
    reset()
    world_gradient([(0.0, (0.02, 0.025, 0.03)), (0.24, (0.5, 0.18, 0.06)), (0.32, (0.18, 0.09, 0.08)),
                    (0.55, (0.04, 0.05, 0.09)), (1.0, (0.01, 0.012, 0.03))], 1.0)
    sea = mat("sea", (0.01, 0.015, 0.02), 0, 0.12)
    noise_ground(3000, sea, scale=8, strength=0.5, sub=8, loc=(0, 0, 0))
    hullm = tex_mat("hull", (0.12, 0.05, 0.04), rough=0.6, noise_scale=3, var=0.3, bump=0.1)
    deck = mat("deck", (0.2, 0.2, 0.2), 0.2, 0.7)
    h = box((0, 0, 3), (240, 42, 16), hullm)
    bevel(h, 6, 4)
    box((0, 0, 11.2), (232, 38, 0.6), deck)
    box((-100, 0, 22), (22, 34, 22), mat("super", (0.75, 0.74, 0.7), 0, 0.6))
    cyl((-108, 0, 40), 3, 14, mat("funnel", (0.1, 0.1, 0.1), 0, 0.5))
    for k in range(8):
        sphere((-60 + k * 20, 0, 11.6), 0.4, emis("deckl", (1, 0.8, 0.5), 20))
    sun = light("SUN", (0, 0, 10), 2.5, (1.0, 0.5, 0.25), size=0.02)
    sun.rotation_euler = (math.radians(87), 0, math.radians(160))
    fog(0.0006, (0.8, 0.55, 0.45), 2000)
    camera((420, -620, 40), (0, 0, 14), lens=85)
    render("tanker")


SCENES = {
    "tablets": lambda: tablets(False), "tablets_macro": lambda: tablets(True),
    "city_night": lambda: city(1), "city_night2": lambda: city(2),
    "dome_dusk": lambda: dome_site("dusk"), "dome_dusk2": lambda: dome_site("dusk2"), "dome_night": lambda: dome_site("night"),
    "machon2": machon2, "corridor": lambda: corridor(False), "corridor_dim": lambda: corridor(True),
    "schematic_ghost": lambda: schematic("ghost"), "schematic_hall": lambda: schematic("hall"),
    "schematic_parts": lambda: schematic("parts"), "schematic_bottom": lambda: schematic("bottom"),
    "drums": drums, "krytron": krytron, "control_room": control_room, "bricks": bricks, "tanker": tanker,
}

for name, fn in SCENES.items():
    if ONLY and name not in ONLY:
        continue
    fn()
