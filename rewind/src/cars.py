"""Blender: build cars + wheel, bake soft dome AO, export npz like geo.py. blender -b -P cars.py -- OUTDIR"""
import bpy,bmesh,sys,json,os,numpy as np
from mathutils import Vector
OUT=sys.argv[sys.argv.index('--')+1]
def build(kind):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;mats=[];ML={}
    def M(n,c,emis=0,gloss=0):
        if n not in ML:m=bpy.data.materials.new(n);ML[n]=len(mats);mats.append(dict(name=n,id=len(mats),col=c,tex=None,emis=emis,scale=1,wet=0,gloss=gloss,tint=[1,1,1],alpha=0,m=m))
        return mats[ML[n]]['m']
    obs=[]
    def add(bm,mat,bev=0,seg=3):
        me=bpy.data.meshes.new('x');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('x',me);S.collection.objects.link(o);me.materials.append(mat)
        if bev:
            b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.5
        for f in me.polygons:f.use_smooth=True
        w=o.modifiers.new('n','WEIGHTED_NORMAL');w.keep_sharp=False
        obs.append(o);return o
    def prism(prof,w0,w1,mat,bev=.08,ztaper=None):
        """prof in (y,z); width half w at bottom z -> w1 at top"""
        bm=bmesh.new();zs=[p[1] for p in prof];a,b=min(zs),max(zs)
        f=lambda z:w0+(w1-w0)*(z-a)/(b-a+1e-6);L=[bm.verts.new((-f(z),y,z)) for y,z in prof];R=[bm.verts.new((f(z),y,z)) for y,z in prof];n=len(prof)
        bm.faces.new(L);bm.faces.new(R[::-1]);[bm.faces.new((L[i],R[i],R[(i+1)%n],L[(i+1)%n])) for i in range(n)];bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return add(bm,mat,bev)
    def bx(x0,y0,z0,x1,y1,z1,mat,bev=.02):
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);
        for v in bm.verts:v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
        return add(bm,mat,bev,2)
    def cy(x,y,z,r,h,mat,ax='x',n=24,bev=0,r2=None):
        bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r2 or r,depth=h)
        for v in bm.verts:
            q=v.co.copy();v.co=Vector((q.z,q.x,q.y)) if ax=='x' else (Vector((q.x,q.z,q.y)) if ax=='y' else q);v.co+=Vector((x,y,z))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return add(bm,mat,bev,2)
    bl=M('black',[.12,.1,.16]);ch=M('chrome',[.78,.8,.86],gloss=1)
    if kind=='wheel':
        cy(0,0,0,.34,.24,M('tyre',[.13,.12,.17]),bev=.05);cy(0,0,0,.21,.26,ch,bev=.02);cy(0,0,0,.06,.28,bl)
        for i in range(5):
            a=i*1.2566;o=bx(-.135,-.03,.05,.135,.03,.19,bl,.01);o.rotation_euler[0]=a
    else:
        P={'taxi':([.97,.70,.12],0),'red':([.8,.2,.18],0),'blue':([.2,.42,.72],0),'white':([.9,.89,.86],0)}[kind];body=M('body',P[0],gloss=1);gl=M('glass',[.10,.13,.22],gloss=1)
        # front is -y
        prism([(-2.35,.36),(-2.38,.62),(-2.25,.84),(-1.15,.98),(1.45,1.0),(2.25,.95),(2.36,.7),(2.32,.36)],.93,.86,body,.13,3)
        prism([(-1.1,.95),(-.42,1.5),(1.0,1.53),(1.75,.97)],.84,.64,body,.09,3)
        # glass
        def face(q,mat):
            bm=bmesh.new();bm.faces.new([bm.verts.new(p) for p in q]);return add(bm,mat)
        fx=lambda z:.84+(.64-.84)*(z-.95)/.58
        def fr(z,o=.012):t=(z-.95)/.55;return -1.1+.68*t-o*1.6
        def rr(z,o=.012):t=(z-.97)/.56;return 1.75-.75*t+o*1.6
        face([(-fx(1.03)+.07,fr(1.03),1.03),(fx(1.03)-.07,fr(1.03),1.03),(fx(1.45)-.07,fr(1.45),1.45),(-fx(1.45)+.07,fr(1.45),1.45)],gl);face([(fx(1.05)-.1,rr(1.05),1.05),(-fx(1.05)+.1,rr(1.05),1.05),(-fx(1.45)+.1,rr(1.45),1.45),(fx(1.45)-.1,rr(1.45),1.45)],gl)
        for s in(-1,1):
            for a,b,c,d in((-.86,.18,.18,-.36),(.27,1.42,.93,.27)):
                q=[(s*(fx(1.04)+.013),a,1.04),(s*(fx(1.04)+.013),b,1.04),(s*(fx(1.43)+.013),c,1.43),(s*(fx(1.43)+.013),d,1.43)];face(q if s>0 else q[::-1],gl)
            for y in(.22,1.2):bx(s*.915-.012,y-.012,.45,s*.915+.012,y+.012,.95,bl,0)
            for y in(-.05,1.0):bx(s*.93-.02,y-.1,.82,s*.93+.02,y+.1,.86,ch,.01)
            bx(s*1.02-.09,-.92,1.0,s*1.02+.09,-.78,1.15,body,.04)
            for y in(-1.45,1.42):cy(s*.86,y,.36,.43,.2,bl,bev=.02)
            cy(s*.66,-2.36,.66,.135,.06,M('head',[1,.96,.8],emis=2.2),ax='y',bev=.015);cy(s*.66,-2.35,.66,.16,.05,ch,ax='y')
            bx(s*.78-.1,2.3,.68,s*.78+.1,2.37,.84,M('tail',[1,.15,.12],emis=.8),.02)
        bx(-.42,-2.41,.55,.42,-2.34,.78,bl,.02)
        for i in range(4):bx(-.4,-2.43,.575+i*.055,.4,-2.4,.595+i*.055,ch,0)
        bx(-.95,-2.5,.34,.95,-2.32,.5,ch,.05);bx(-.95,2.3,.34,.95,2.48,.5,ch,.05);bx(-.8,-2.2,.22,.8,2.2,.4,bl,.02);bx(-.24,-2.515,.37,.24,-2.5,.48,M('plate',[.95,.8,.4]),0)
        if kind=='taxi':
            for s in(-1,1):
                for i in range(20):
                    for j in(0,1):
                        if (i+j)%2==0:bx(s*.932-.006,-1.0+i*.11,.66+j*.07,s*.932+.006,-.89+i*.11,.73+j*.07,bl,0)
            bx(-.42,-.1,1.52,.42,.18,1.78,M('sign',[1,.93,.7],emis=1.2),.05)
        else:pass
    dg=bpy.context.evaluated_depsgraph_get();V=[];F=[];FM=[]
    for o in obs:
        e=o.evaluated_get(dg);me=e.to_mesh();n=len(V);V+=[tuple(o.matrix_world@v.co) if kind!='wheel' else tuple(o.rotation_euler.to_matrix()@v.co) for v in me.vertices];mi=[k for k,q in enumerate(mats) if q['m']==o.data.materials[0]][0]
        for p in me.polygons:F.append([n+i for i in p.vertices]);FM.append(mi)
    me=bpy.data.meshes.new('all');me.from_pydata(V,[],F);ob=bpy.data.objects.new('all',me);
    for o in obs:bpy.data.objects.remove(o)
    S.collection.objects.link(ob)
    for q in mats:me.materials.append(q['m'])
    me.polygons.foreach_set('material_index',FM);me.polygons.foreach_set('use_smooth',[True]*len(F));bpy.context.view_layer.objects.active=ob;ob.select_set(True)
    try:me.set_sharp_from_angle(angle=.7)
    except Exception as x:print(x)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.1,island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
    R=1024;img=bpy.data.images.new('b',R,R,float_buffer=True)
    for q in mats:
        m=q['m'];m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');b=nt.nodes.new('ShaderNodeBsdfDiffuse');b.inputs[0].default_value=(.5,.5,.5,1);nt.links.new(b.outputs[0],o.inputs[0]);i=nt.nodes.new('ShaderNodeTexImage');i.image=img;nt.nodes.active=i
    if kind!='wheel':
        bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.view_layer.objects.active=ob;[x.select_set(x==ob) for x in S.objects]
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);S.render.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=True;S.cycles.max_bounces=2;S.render.threads_mode='FIXED';S.render.threads=2
    b=S.render.bake;b.use_pass_direct=b.use_pass_indirect=True;b.use_pass_color=False;bpy.ops.object.bake(type='DIFFUSE',margin=3)
    x=np.empty(R*R*4,'f4');img.pixels.foreach_get(x);d=OUT+'/car_'+kind;os.makedirs(d,exist_ok=True);np.save(d+'/lm.npy',x.reshape(R,R,4)[...,:3].astype('f2'))
    me.calc_loop_triangles();n=len(me.loop_triangles);li=np.zeros(3*n,'i4');me.loop_triangles.foreach_get('loops',li);vi=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);co=np.zeros(3*len(me.vertices),'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    no=np.array([l.normal[:] for l in me.corner_normals] if 0 else [l.vector[:] for l in me.corner_normals],'f4');uv=np.zeros(2*len(me.loops),'f4');me.uv_layers.active.data.foreach_get('uv',uv);uv=uv.reshape(-1,2);mt=np.zeros(n,'i4');me.loop_triangles.foreach_get('material_index',mt)
    np.savez(d+'/geo.npz',P=co[vi[li]].reshape(n,3,3),L=uv[li].reshape(n,3,2),U=uv[li].reshape(n,3,2),N=no[li].reshape(n,3,3),M=mt);[q.pop('m') for q in mats];json.dump(dict(mats=mats,lights=[],sky=[1,1,1,1],res=R,dyn={}),open(d+'/meta.json','w'));print('CAR',kind,n,'tris')
for k in('taxi','wheel','red','blue','white'):build(k)
