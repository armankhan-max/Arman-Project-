# Infinite book-domino spiral loop (Blender, Cycles).
# Usage: blender -b -P scene.py -- OUTDIR [res_percent] [samples] [frame_start] [frame_end]
import bpy, math, sys
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "/tmp/frames"
RES = int(argv[1]) if len(argv) > 1 else 100
SAMPLES = int(argv[2]) if len(argv) > 2 else 64
F0 = int(argv[3]) if len(argv) > 3 else 0
F1 = int(argv[4]) if len(argv) > 4 else 215

STEPS = 36            # books per loop (also = one full turn)
FPS_STEP = 6          # frames per book -> 0.2 s at 30 fps
LOOP = STEPS * FPS_STEP
DTH = 2 * math.pi / STEPS
S = 0.955             # size ratio between neighbours
G = 6.0               # global scale
UMIN, UMAX = -14, 120 # visible index range (relative)
LEAD = 21.0           # u of the falling front

# element dims in units of sigma*G
PED_T, PED_N, PED_H = 0.12, 0.17, 0.42
BK_T, BK_W, BK_H = 0.045, 0.135, 0.25

PALETTE = [(0.62, 0.05, 0.06), (0.03, 0.12, 0.38), (0.02, 0.33, 0.20),
           (0.85, 0.55, 0.06), (0.30, 0.06, 0.32), (0.85, 0.25, 0.04)]

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
try:
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception:
    pass
sc.cycles.max_bounces = 6
sc.cycles.device = 'CPU'
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
sc.render.resolution_percentage = RES
sc.render.image_settings.file_format = 'PNG'
sc.view_settings.view_transform = 'Filmic' if 'Filmic' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Standard'
sc.view_settings.look = 'None'
sc.render.film_transparent = False

world = bpy.data.worlds.new("W"); sc.world = world
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.020, 0.028, 0.032, 1); bg.inputs[1].default_value = 1.0

def mat(name, col, rough, metal=0.0, spec=0.5):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    return m

M_FLOOR = mat("floor", (0.035, 0.075, 0.085), 0.30)
M_PED = mat("ped", (0.80, 0.78, 0.74), 0.38)
M_PAGES = mat("pages", (0.93, 0.88, 0.74), 0.75)
M_GOLD = mat("gold", (1.0, 0.72, 0.32), 0.22, 1.0)
M_COV = [mat(f"cov{i}", c, 0.33) for i, c in enumerate(PALETTE)]

bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0))
bpy.context.object.data.materials.append(M_FLOOR)

def box_mesh(name, x0, x1, y0, y1, z0, z1):
    me = bpy.data.meshes.new(name)
    v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    me.from_pydata(v, [], f); me.update()
    return me

def bevel(ob, w):
    md = ob.modifiers.new("b", 'BEVEL'); md.width = w; md.segments = 2; md.limit_method = 'ANGLE'

col = bpy.data.collections.new("els"); sc.collection.children.link(col)
# shared meshes, unit sigma*G = 1
ME_PED = box_mesh("ped", -PED_T/2, PED_T/2, -PED_N/2, PED_N/2, 0, PED_H)
c = 0.006
ME_COVER_B = box_mesh("cb", -BK_T, -BK_T + c, -BK_W/2, BK_W/2, 0, BK_H)          # back cover
ME_COVER_F = box_mesh("cf", -c, 0, -BK_W/2, BK_W/2, 0, BK_H)                     # front cover
ME_SPINE = box_mesh("sp", -BK_T, 0, BK_W/2 - c, BK_W/2, 0, BK_H)                 # spine (outer side)
ME_PAGES = box_mesh("pg", -BK_T + c, -c, -BK_W/2 + 0.004, BK_W/2 - c, 0.006, BK_H - 0.006)
ME_BAND1 = box_mesh("b1", -BK_T - 0.001, 0.001, BK_W/2 - c - 0.001, BK_W/2 + 0.001, BK_H*0.78, BK_H*0.82)
ME_BAND2 = box_mesh("b2", -BK_T - 0.001, 0.001, BK_W/2 - c - 0.001, BK_W/2 + 0.001, BK_H*0.18, BK_H*0.22)

def make_obj(name, me, m):
    me2 = me.copy(); me2.materials.append(m)
    o = bpy.data.objects.new(name, me2); col.objects.link(o)
    return o

KMIN, KMAX = UMIN - 1, STEPS + UMAX + 1
els = {}
for k in range(KMIN, KMAX + 1):
    cm = M_COV[k % len(PALETTE)]
    ped = make_obj(f"ped{k}", ME_PED, M_PED)
    parts = [make_obj(f"bk{k}_{n}", me, m) for n, me, m in
             (("cb", ME_COVER_B, cm), ("cf", ME_COVER_F, cm), ("sp", ME_SPINE, cm),
              ("pg", ME_PAGES, M_PAGES), ("b1", ME_BAND1, M_GOLD), ("b2", ME_BAND2, M_GOLD))]
    els[k] = (ped, parts)

# ---------- geometry of the log spiral ----------
LNS = math.log(S)
def place(u):
    sg = S ** u
    ph = u * DTH
    p = Vector((math.cos(ph), math.sin(ph), 0)) * (sg * G)
    t = Vector((LNS * math.cos(ph) - DTH * math.sin(ph), LNS * math.sin(ph) + DTH * math.cos(ph), 0)).normalized()
    return sg, p, t

def fall_target(u):
    p = LEAD - u            # how long (in steps) since it got pushed
    if p <= 0: return 0.0
    x = min(p / 1.45, 1.0)
    return math.radians(86) * x * x

def corner_ok(a, b, sp):
    """book k tilted a, next book (scale S) tilted b; local units of book k."""
    tip = Vector((BK_H * math.sin(a), BK_H * math.cos(a)))
    px = sp - BK_T/2 + S*BK_T/2
    pz = -PED_H * (1 - S)
    st, sh = S*BK_T, S*BK_H
    # back face of next book: from back-bottom to back-top corner, rotated about pivot
    p0 = Vector((px - st*math.cos(b), pz + st*math.sin(b)))
    d = Vector((math.sin(b), math.cos(b)))  # up direction of next book
    nrm = Vector((-d.y, d.x))               # points toward -x side (book k side) when b=0 -> (-1,0)
    return (tip - p0).dot(nrm) >= -1e-4

def angles(us):
    res = {}
    nxt = None
    for u in sorted(us, reverse=True):  # inner first
        a = fall_target(u)
        if nxt is not None and a > 0:
            _, p0, _ = place(u); _, p1, _ = place(u + 1)
            sp = (p1 - p0).length / (S ** u * G)
            if not corner_ok(a, nxt, sp):
                lo, hi = 0.0, a
                for _ in range(30):
                    mid = (lo + hi) / 2
                    if corner_ok(mid, nxt, sp): lo = mid
                    else: hi = mid
                a = lo
        res[u] = a; nxt = a
    return res

# ---------- camera & lights ----------
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 30; cam_d.sensor_fit = 'VERTICAL'; cam_d.sensor_height = 36
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (1.4, -4.4, 5.6)
target = Vector((0.0, 0.45, 0.2))
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam_d.dof.use_dof = True; cam_d.dof.focus_distance = (target - cam.location).length; cam_d.dof.aperture_fstop = 4.5

ld = bpy.data.lights.new("key", 'AREA'); ld.energy = 1600; ld.size = 6; ld.color = (1.0, 0.93, 0.85)
lo_ = bpy.data.objects.new("key", ld); sc.collection.objects.link(lo_)
lo_.location = (-1, 4, 9); lo_.rotation_euler = (Vector((0.5, 0.5, 0)) - lo_.location).to_track_quat('-Z', 'Y').to_euler()
ld2 = bpy.data.lights.new("rim", 'AREA'); ld2.energy = 900; ld2.size = 4; ld2.color = (0.6, 0.8, 1.0)
l2 = bpy.data.objects.new("rim", ld2); sc.collection.objects.link(l2)
l2.location = (6, 7, 5); l2.rotation_euler = (Vector((0, 0, 0)) - l2.location).to_track_quat('-Z', 'Y').to_euler()

# ---------- per-frame posing ----------
def pose(frame):
    w = frame / FPS_STEP
    us = {k: k - w for k in els}
    vis = {k: (UMIN <= u <= UMAX) for k, u in us.items()}
    ang = angles([u for k, u in us.items() if vis[k]] )
    for k, (ped, parts) in els.items():
        u = us[k]
        if not vis[k]:
            ped.hide_render = True
            for o in parts: o.hide_render = True
            continue
        sg, p, t = place(u)
        n = Vector((0, 0, 1)).cross(t)
        basis = Matrix(((t.x, n.x, 0, 0), (t.y, n.y, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
        scl = Matrix.Diagonal((sg*G, sg*G, sg*G, 1))
        ped.hide_render = False
        ped.matrix_world = Matrix.Translation(p) @ basis @ scl
        pivot = p + t * (BK_T/2 * sg * G) + Vector((0, 0, PED_H * sg * G))
        m = Matrix.Translation(pivot) @ basis @ Matrix.Rotation(ang[u], 4, 'Y') @ scl
        for o in parts:
            o.hide_render = False; o.matrix_world = m

import os
os.makedirs(OUT, exist_ok=True)
for f in range(F0, F1 + 1):
    pose(f)
    sc.render.filepath = os.path.join(OUT, f"f{f:04d}.png")
    bpy.ops.render.render(write_still=True)
