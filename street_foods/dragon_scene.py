import bpy,math,random,sys
from mathutils import Vector,noise
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; mode=argv[0]; res=float(argv[1]); samp=int(argv[2]); out=argv[3]
random.seed(11); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
N=lambda t,ty,**k:(lambda n:([setattr(n,a,b) for a,b in k.items()],n)[1])(t.nodes.new(ty))
def ball_mat(name,col):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]; L=t.links.new
    tc=N(t,"ShaderNodeTexCoord"); oi=N(t,"ShaderNodeObjectInfo")
    add=N(t,"ShaderNodeVectorMath",operation="ADD"); L(tc.outputs["Object"],add.inputs[0]); L(oi.outputs["Random"],add.inputs[1])
    n1=N(t,"ShaderNodeTexNoise"); n1.inputs["Scale"].default_value=7; n1.inputs["Detail"].default_value=8; n1.inputs["Roughness"].default_value=.65; L(add.outputs[0],n1.inputs["Vector"])
    v=N(t,"ShaderNodeTexVoronoi",feature="SMOOTH_F1"); v.inputs["Scale"].default_value=17; L(add.outputs[0],v.inputs["Vector"])
    f=N(t,"ShaderNodeTexNoise"); f.inputs["Scale"].default_value=60; f.inputs["Detail"].default_value=6; L(add.outputs[0],f.inputs["Vector"])
    # frost: on top faces, broken by noise
    g=N(t,"ShaderNodeNewGeometry"); s=N(t,"ShaderNodeSeparateXYZ"); L(g.outputs["Normal"],s.inputs[0])
    a=N(t,"ShaderNodeMath",operation="MULTIPLY_ADD"); a.inputs[1].default_value=.30; L(s.outputs["Z"],a.inputs[0]); L(n1.outputs["Fac"],a.inputs[2])
    r=N(t,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.60; r.color_ramp.elements[1].position=.92; L(a.outputs[0],r.inputs[0])
    k=N(t,"ShaderNodeMath",operation="MULTIPLY"); k.inputs[1].default_value=.6; L(r.outputs[0],k.inputs[0])
    dk=N(t,"ShaderNodeMix",data_type="RGBA"); dk.inputs[6].default_value=(*[c*.72 for c in col],1); dk.inputs[7].default_value=(*col,1); L(n1.outputs["Fac"],dk.inputs[0])
    mx=N(t,"ShaderNodeMix",data_type="RGBA"); mx.inputs[7].default_value=(.93,.97,1,1); L(k.outputs[0],mx.inputs[0]); L(dk.outputs[2],mx.inputs[6]); L(mx.outputs[2],b.inputs["Base Color"])
    b.inputs["Roughness"].default_value=.55
    b.inputs["Subsurface Weight"].default_value=.25; b.inputs["Subsurface Radius"].default_value=(.1,.07,.05); b.inputs["Subsurface Scale"].default_value=.5
    b1=N(t,"ShaderNodeBump",invert=True); b1.inputs["Strength"].default_value=.32; b1.inputs["Distance"].default_value=.05; L(v.outputs["Distance"],b1.inputs["Height"])
    b2=N(t,"ShaderNodeBump"); b2.inputs["Strength"].default_value=.45; b2.inputs["Distance"].default_value=.02; L(f.outputs["Fac"],b2.inputs["Height"]); L(b1.outputs[0],b2.inputs["Normal"]); L(b2.outputs[0],b.inputs["Normal"])
    return m
cols=[(.95,.13,.33),(1,.55,.03),(.18,.72,.16),(.97,.27,.02),(.42,.14,.78),(.04,.45,.88)]
mats=[ball_mat(f"b{i}",c) for i,c in enumerate(cols)]
# meshes
R0,R1,H=1.0,1.42,2.7
meshes=[]
for i in range(6):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5,radius=.31); o=bpy.context.object
    for v in o.data.vertices:
        p=v.co.normalized(); d=noise.noise(p*1.6+Vector((i*7,0,0)))*.045+noise.noise(p*4+Vector((0,i*5,0)))*.02+noise.noise(p*10+Vector((0,0,i*3)))*.007
        v.co=p*(.31+d)
    for q in o.data.polygons:q.use_smooth=True
    meshes.append(o.data); bpy.data.objects.remove(o)
# packing: simple relaxation under gravity
import numpy as np
rng=np.random.default_rng(5); n=76; r=.315
P=np.zeros((n,3)); P[:,2]=.35+np.arange(n)/n*3.6; th=rng.uniform(0,6.28,n); rr=rng.uniform(0,.8,n); P[:,0]=rr*np.cos(th);P[:,1]=rr*np.sin(th)
for it in range(1500):
    P[:,2]-=.012 if it<1300 else .003
    for _ in range(4):
        d=P[:,None]-P[None]; dist=np.linalg.norm(d,axis=2)+np.eye(n)*9
        ov=np.clip(2*r-dist,0,None); P+=(d/dist[...,None]*ov[...,None]).sum(1)*.32
        P[:,2]=np.maximum(P[:,2],r+.05)
        rad=np.hypot(P[:,0],P[:,1]); ins=P[:,2]<H+.12
        lim=R0+(R1-R0)*np.clip(P[:,2]/H,0,1)-r-.03; k=np.where(ins&(rad>lim),lim/np.maximum(rad,1e-6),1); P[:,0]*=k;P[:,1]*=k
        # heap: above the rim keep within a dome
        lim2=np.clip(1.34-(P[:,2]-H)*.45,.35,None); k=np.where(~ins&(rad>lim2),lim2/np.maximum(rad,1e-6),1); P[:,0]*=k;P[:,1]*=k
print("top",P[:,2].max(),"over rim",(P[:,2]>H).sum())
last=[-1]
for i in range(n):
    o=bpy.data.objects.new(f"p{i}",meshes[i%6]); sc.collection.objects.link(o); o.location=P[i]; o.rotation_euler=[random.uniform(0,6.28) for _ in range(3)]
    s=random.uniform(.93,1.05); o.scale=(s,s,s)
    near=[j for j in range(i) if np.linalg.norm(P[i]-P[j])<.75]; used=[bpy.data.objects[f"p{j}"]["c"] for j in near]
    ch=min(range(6),key=lambda c:(used.count(c),random.random())); o["c"]=ch
    o.data=o.data if False else o.data
    if not o.data.materials:o.data.materials.append(mats[0])
    o.material_slots[0].link="OBJECT"; o.material_slots[0].material=mats[ch]
# cup: thin wall
prof=[(0,0),(R0-.03,0),(R0,.05)]+[(R0+(R1-R0)*z/H,z) for z in np.linspace(.1,H,24)]+[(R1+.07,H+.02),(R1+.09,H+.07),(R1+.05,H+.1),(R1,H+.08)]
S=128;vs=[];fs=[]
for x,z in prof:
    for j in range(S):vs.append((x*math.cos(2*math.pi*j/S),x*math.sin(2*math.pi*j/S),z))
for a in range(len(prof)-1):
    for j in range(S):fs.append((a*S+j,a*S+(j+1)%S,(a+1)*S+(j+1)%S,(a+1)*S+j))
me=bpy.data.meshes.new("cup");me.from_pydata(vs,[],fs);cup=bpy.data.objects.new("cup",me);sc.collection.objects.link(cup)
for q in me.polygons:q.use_smooth=True
m=bpy.data.materials.new("cup");m.use_nodes=True;t=m.node_tree;t.nodes.clear();L=t.links.new
oo=N(t,"ShaderNodeOutputMaterial");tr=N(t,"ShaderNodeBsdfTransparent");tr.inputs[0].default_value=(.95,.97,.98,1);gl=N(t,"ShaderNodeBsdfGlossy");gl.inputs["Roughness"].default_value=.06
fr=N(t,"ShaderNodeFresnel");fr.inputs[0].default_value=1.5;mx=N(t,"ShaderNodeMixShader");L(fr.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(gl.outputs[0],mx.inputs[2])
df=N(t,"ShaderNodeBsdfDiffuse");df.inputs[0].default_value=(.9,.96,1,1);tc=N(t,"ShaderNodeTexCoord");no=N(t,"ShaderNodeTexNoise");no.inputs["Scale"].default_value=3.2;no.inputs["Detail"].default_value=12;no.inputs["Roughness"].default_value=.75;L(tc.outputs["Object"],no.inputs["Vector"])
rp=N(t,"ShaderNodeValToRGB");rp.color_ramp.elements[0].position=.5;rp.color_ramp.elements[1].position=.85;rp.color_ramp.elements[1].color=(.34,.34,.34,1);L(no.outputs["Fac"],rp.inputs[0])
m2=N(t,"ShaderNodeMixShader");L(rp.outputs[0],m2.inputs[0]);L(mx.outputs[0],m2.inputs[1]);L(df.outputs[0],m2.inputs[2]);L(m2.outputs[0],oo.inputs[0]);me.materials.append(m)
# table
bpy.ops.mesh.primitive_plane_add(size=40);pl=bpy.context.object;m=bpy.data.materials.new("t");m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(.012,.014,.02,1);b.inputs["Roughness"].default_value=.6;pl.data.materials.append(m);pl.visible_camera=False
def area(loc,tgt,size,e,c):
    l=bpy.data.lights.new("a","AREA");l.size=size;l.energy=e;l.color=c;o=bpy.data.objects.new("a",l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
area((-4.5,-5,6.5),(0,0,2.4),2.6,900,(1,.96,.9)); area((4.5,3.5,4.5),(0,0,2.2),2,1000,(.55,.8,1)); area((-4.5,3.5,3),(0,0,2),1.6,520,(.6,.75,1)); area((3.5,-6,1.8),(0,0,1.8),4,170,(1,.95,.95))
w=bpy.data.worlds.new("w");sc.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.02,.03,.05,1)
cam=bpy.data.cameras.new("c");co=bpy.data.objects.new("c",cam);sc.collection.objects.link(co);sc.camera=co
if mode=="main": loc,tgt,cam.lens=(0,-9.2,4.7),(0,0,2.15),82; W,HH=1100,1080
else: loc,tgt,cam.lens=(.5,-5.2,5.3),(0.1,-.2,3.05),95; W,HH=900,900; cam.dof.use_dof=True; cam.dof.focus_distance=(Vector(loc)-Vector((0,-.6,3.1))).length; cam.dof.aperture_fstop=1.6
co.location=loc;co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
sc.render.engine="CYCLES";c=sc.cycles;c.device="CPU";c.samples=samp;c.max_bounces=8;c.transparent_max_bounces=12;c.sample_clamp_indirect=4
try:c.use_denoising=True;c.denoiser="OPENIMAGEDENOISE"
except Exception as e:print("nodenoise",e);c.use_denoising=False
sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=HH;sc.render.resolution_percentage=int(res*100)
sc.view_settings.view_transform="Standard"; sc.view_settings.look="None"
sc.view_settings.exposure=.3; sc.render.filepath=out;bpy.ops.render.render(write_still=True)
