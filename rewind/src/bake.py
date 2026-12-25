import bpy,sys,json,numpy as np,os,time
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:];d=a[0];spp=int(a[1]);thr=int(a[2]) if len(a)>2 else 4
g=np.load(d+'/geo.npz');m=json.load(open(d+'/meta.json'));R=int(m['res']*(float(a[3]) if len(a)>3 else 1))
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
P=g['P'];n=len(P);me=bpy.data.meshes.new('m')
me.vertices.add(4*n);me.vertices.foreach_set('co',P.reshape(-1));me.loops.add(4*n);me.loops.foreach_set('vertex_index',np.arange(4*n));me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,4*n,4))
for nm,k in(('UV','U'),('LM','L')):me.uv_layers.new(name=nm).data.foreach_set('uv',g[k].reshape(-1))
me.update();me.polygons.foreach_set('material_index',g['M']);me.polygons.foreach_set('use_smooth',np.ones(n,bool))
me.normals_split_custom_set(g['N'].reshape(-1,3).tolist())
ob=bpy.data.objects.new('o',me);S.collection.objects.link(ob)
img=bpy.data.images.new('bake',R,R,alpha=False,float_buffer=True)
for q in m['mats']:
    mt=bpy.data.materials.new(q['name']);mt.use_nodes=True;nt=mt.node_tree;nt.nodes.clear();N=nt.nodes.new;o=N('ShaderNodeOutputMaterial')
    b=N('ShaderNodeBsdfDiffuse');col=[x*y for x,y in zip(q['col'],q['tint'])];lin=[x**2.2 for x in col]+[1]
    b.inputs[0].default_value=lin
    if q['tex']:
        t=N('ShaderNodeTexImage');t.image=bpy.data.images.load(q['tex']);mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[7].default_value=lin
        nt.links.new(t.outputs[0],mx.inputs[6]);nt.links.new(mx.outputs[2],b.inputs[0])
        uv=N('ShaderNodeUVMap');uv.uv_map='UV';nt.links.new(uv.outputs[0],t.inputs[0])
    if q['emis']:
        e=N('ShaderNodeEmission');e.inputs[1].default_value=q['emis'];nt.links.new((mx.outputs[2] if q['tex'] else b.inputs[0]) if q['tex'] else None,e.inputs[0]) if q['tex'] else None
        if not q['tex']:e.inputs[0].default_value=lin
        ad=N('ShaderNodeAddShader');nt.links.new(b.outputs[0],ad.inputs[0]);nt.links.new(e.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],o.inputs[0])
    else:nt.links.new(b.outputs[0],o.inputs[0])
    i=N('ShaderNodeTexImage');i.image=img;uv=N('ShaderNodeUVMap');uv.uv_map='LM';nt.links.new(uv.outputs[0],i.inputs[0]);nt.nodes.active=i;i.select=True
    me.materials.append(mt)
for i,l in enumerate(m['lights']):
    L=bpy.data.lights.new('l%d'%i,l['t']);L.color=l['c'];L.energy=l['e'];O=bpy.data.objects.new('l%d'%i,L);S.collection.objects.link(O)
    if 'p' in l:O.location=l['p']
    if 'd' in l:O.rotation_euler=Vector(l['d']).to_track_quat('-Z','Y').to_euler()
    if l['t']=='SUN':L.angle=l['a']*3.14159/180
    if l['t']=='SPOT':L.spot_size=l['a']*3.14159/180;L.spot_blend=.6
    if l['t']=='POINT':L.shadow_soft_size=l['r']
    if l['t']=='AREA':L.shape='RECTANGLE';L.size=l['sx'];L.size_y=l['sy']
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;s=m['sky'];w.node_tree.nodes['Background'].inputs[0].default_value=(*s[:3],1);w.node_tree.nodes['Background'].inputs[1].default_value=s[3]
S.render.engine='CYCLES';c=S.cycles;c.samples=spp;c.use_denoising=True;c.max_bounces=3;c.diffuse_bounces=3;c.sample_clamp_indirect=3;S.render.threads_mode='FIXED';S.render.threads=thr
c.use_adaptive_sampling=False
b=S.render.bake;b.use_pass_direct=b.use_pass_indirect=True;b.use_pass_color=False;b.margin=2
bpy.context.view_layer.objects.active=ob;ob.select_set(True);me.uv_layers.active=me.uv_layers['LM'];t=time.time()
bpy.ops.object.bake(type='DIFFUSE',uv_layer='LM',margin=2,use_clear=True)
x=np.empty(R*R*4,'f4');img.pixels.foreach_get(x);np.save(d+'/lm.npy',x.reshape(R,R,4)[...,:3].astype('f2'))
print('BAKED',d,round(time.time()-t,1),'s mean',x.mean())
