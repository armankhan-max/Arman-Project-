"""Tiny Blender kit for warm, toy-like cartoon sets."""
import bpy, math, random
from mathutils import Vector
R=random.Random(7)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MAT.clear(); R.seed(7)
def hexc(h):
    h=h.lstrip('#'); h=''.join(c*2 for c in h) if len(h)==3 else h; f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in (0,2,4))+(1,)
MAT={}
def mat(col,kind='plain',rough=.55,s=1.0,col2=None,e=0,metal=0):
    k=(col,kind,rough,s,col2,e,metal)
    if k in MAT: return MAT[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n.get('Principled BSDF')
    b.inputs['Base Color'].default_value=hexc(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    def ramp(fac,c1,c2,p=(.35,.65)):
        r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=hexc(c1); r.color_ramp.elements[1].color=hexc(c2)
        r.color_ramp.elements[0].position=p[0]; r.color_ramp.elements[1].position=p[1]; l.new(fac,r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'],mp.inputs[0])
    dark=col2 or shade(col,.78 if col[1:3]!='ff' else .93)
    if kind=='wood':
        mp.inputs['Scale'].default_value=(1*s,9*s,9*s); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.2; t.inputs['Detail'].default_value=5; t.inputs['Distortion'].default_value=.6
        l.new(mp.outputs[0],t.inputs[0]); ramp(t.outputs[0],dark,col)
    elif kind=='planks':
        t=n.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value=hexc(col); t.inputs['Color2'].default_value=hexc(dark); t.inputs['Mortar'].default_value=hexc(shade(col,.4))
        t.inputs['Scale'].default_value=1.0*s; t.inputs['Mortar Size'].default_value=.006; t.inputs['Brick Width'].default_value=1.6; t.inputs['Row Height'].default_value=.18
        l.new(mp.outputs[0],t.inputs[0]); l.new(t.outputs[0],b.inputs['Base Color'])
    elif kind=='tile':
        t=n.new('ShaderNodeTexBrick'); t.offset=0; t.inputs['Color1'].default_value=hexc(col); t.inputs['Color2'].default_value=hexc(shade(col,.94)); t.inputs['Mortar'].default_value=hexc(dark)
        t.inputs['Scale'].default_value=1.0*s; t.inputs['Mortar Size'].default_value=.02; t.inputs['Brick Width'].default_value=.5; t.inputs['Row Height'].default_value=.5
        l.new(mp.outputs[0],t.inputs[0]); l.new(t.outputs[0],b.inputs['Base Color'])
    elif kind=='checker':
        t=n.new('ShaderNodeTexChecker'); t.inputs['Color1'].default_value=hexc(col); t.inputs['Color2'].default_value=hexc(dark); t.inputs['Scale'].default_value=1.6*s
        l.new(mp.outputs[0],t.inputs[0]); l.new(t.outputs[0],b.inputs['Base Color'])
    elif kind in('noise','grass'):
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=(3 if kind=='noise' else 1.3)*s; t.inputs['Detail'].default_value=6
        l.new(mp.outputs[0],t.inputs[0]); ramp(t.outputs[0],dark,col)
    if e:
        b.inputs['Emission Color'].default_value=hexc(col); b.inputs['Emission Strength'].default_value=e
    if kind=='glass': b.inputs['Alpha'].default_value=.25; b.inputs['Roughness'].default_value=.05
    if kind=='water': b.inputs['Roughness'].default_value=.06; bm=n.new('ShaderNodeBump'); t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=2.5*s; bm.inputs['Strength'].default_value=.35; l.new(tc.outputs['Object'],t.inputs[0]); l.new(t.outputs[0],bm.inputs['Height']); l.new(bm.outputs[0],b.inputs['Normal'])
    MAT[k]=m; return m
def shade(h,f):
    h=h.lstrip('#'); return '#'+''.join('%02x'%max(0,min(255,int(int(h[i:i+2],16)*f))) for i in (0,2,4))
def M(m): return m if not isinstance(m,str) else mat(m)
def fin(o,m,bev=0,sm=False,rot=None):
    o.data.materials.append(M(m))
    if rot: o.rotation_euler=[math.radians(a) for a in rot]
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    if sm or bev: 
        for p in o.data.polygons: p.use_smooth=True
        if bev:
            w=o.modifiers.new('w','WEIGHTED_NORMAL'); w.keep_sharp=True
    return o
def box(x,y,z,sx,sy,sz,m,bev=.02,rot=None):
    """x,y center, z bottom"""
    me=bpy.data.meshes.new('b'); a,b,c=sx/2,sy/2,sz/2
    v=[(i*a,j*b,k*c) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
    me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.update()
    o=bpy.data.objects.new('b',me); bpy.context.collection.objects.link(o); o.location=(x,y,z+c); return fin(o,m,min(bev,min(sx,sy,sz)*.45),rot=rot)
def cyl(x,y,z,r,h,m,r2=None,rot=None,bev=0,v=32):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z+h/2)); o=bpy.context.object
    fin(o,m,bev,rot=rot)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4 or r2==0
    return o
def sph(x,y,z,r,m,sc=(1,1,1),sub=3,rough=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=(x,y,z)); o=bpy.context.object; o.scale=sc
    if rough:
        for v in o.data.vertices: v.co*=1+R.uniform(-rough,rough)
    return fin(o,m,sm=True)
def tor(x,y,z,r,r2,m,rot=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=r2,location=(x,y,z)); return fin(bpy.context.object,m,sm=True,rot=rot)
def area(x,y,z,look,size,col,e,sy=None):
    d=bpy.data.lights.new('a','AREA'); d.energy=e; d.color=hexc(col)[:3]; d.size=size
    if sy: d.shape='RECTANGLE'; d.size_y=sy
    o=bpy.data.objects.new('a',d); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(Vector(look)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; return o
def point(x,y,z,col,e,r=.12):
    d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=hexc(col)[:3]; d.shadow_soft_size=r; o=bpy.data.objects.new('p',d); bpy.context.collection.objects.link(o); o.location=(x,y,z); o.visible_camera=False
def sun(rx,ry,rz,col,e,ang=3):
    d=bpy.data.lights.new('s','SUN'); d.energy=e; d.color=hexc(col)[:3]; d.angle=math.radians(ang); o=bpy.data.objects.new('s',d); bpy.context.collection.objects.link(o); o.rotation_euler=[math.radians(a) for a in(rx,ry,rz)]
def world(top,bot=None,e=1.0):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; bg=n.get('Background') or n.new('ShaderNodeBackground')
    bg.inputs[1].default_value=e
    if not bot: bg.inputs[0].default_value=hexc(top); return
    tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],r.inputs[0])
    r.color_ramp.elements[0].color=hexc(bot); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[1].color=hexc(top); r.color_ramp.elements[1].position=.45; l.new(r.outputs[0],bg.inputs[0])
# ---- furniture
def room(w,d,h,wall,floor,wall2=None,base='#f2e6d0',ceil='#e9dcc4',wains=None):
    box(0,0,-.1,w,d,.1,floor,0); box(0,d/2+.05,0,w,.1,h,wall,0); box(-w/2-.05,0,0,.1,d,h,wall2 or wall,0); box(w/2+.05,0,0,.1,d,h,wall2 or wall,0)
    if ceil: box(0,0,h,w,d,.1,ceil,0)
    if wains:
        box(0,d/2-.02,0,w,.05,1.1,wains,0); box(-w/2+.02,0,0,.05,d,1.1,wains,0); box(w/2-.02,0,0,.05,d,1.1,wains,0); box(0,d/2-.04,1.1,w,.08,.07,base)
    box(0,d/2-.03,0,w,.07,.14,base); box(-w/2+.03,0,0,.07,d,.14,base); box(w/2-.03,0,0,.07,d,.14,base)
def window(x,y,z,w,h,sky='day',frame='#f6ead2',cross=True,curt=None,e=None):
    """on back wall, y = wall face"""
    c,c2,en={'day':('#bfe6ff','#fff3cf',1.5),'night':('#1c2f7a','#3a4fa8',.55),'sunset':('#ff9a5a','#ffd58a',1.6),'dawn':('#4a5fb0','#f0a890',.9)}[sky]
    m=bpy.data.materials.new('sky'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n.get('Principled BSDF')
    tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs[2],r.inputs[0]); r.color_ramp.elements[0].color=hexc(c2); r.color_ramp.elements[1].color=hexc(c)
    l.new(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=en if e is None else e; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Roughness'].default_value=1
    box(x,y-.005,z,w,.02,h,m,0)
    if sky in('night','dawn','sunset'):
        xx=x-w/2+.02
        while xx<x+w/2-.08:
            bw=R.uniform(.12,.3); bw=min(bw,x+w/2-xx); bh=R.uniform(.2,.55)*h; box(xx+bw/2,y-.03,z,bw-.01,.02,bh,mat('#141d4a' if sky=='night' else '#5a4a78',e=.12),0)
            for i in range(int(bw/.05)):
                for j in range(int(bh/.07)):
                    if R.random()<.4: box(xx+.03+i*.05,y-.045,z+.03+j*.07,.022,.01,.034,mat('#ffd36a',e=3 if sky=='night' else 1.4),0)
            xx+=bw
        if sky=='night': cyl(x+w*.28,y-.03,z+h*.78,.09,.01,mat('#fff6d8',e=3),rot=(90,0,0))
    else:
        for i in range(6): sph(x-w/2+w*(i+.5)/6,y-.02,z+.02,w*.13,mat('#7fbf6a',e=.4),sc=(1,.05,R.uniform(.7,1.3)))
    for a in(-1,1): box(x+a*w/2,y-.05,z-.05,.09,.12,h+.1,frame)
    box(x,y-.05,z+h,w+.2,.14,.1,frame); box(x,y-.09,z-.1,w+.3,.24,.08,frame)
    if cross: box(x,y-.05,z,.05,.06,h,frame); box(x,y-.05,z+h*.55,w,.06,.05,frame)
    if curt:
        for a in(-1,1): curtain(x+a*(w/2+.12),y-.18,z-.35,.55,h+.6,curt)
        cyl(x-w/2-.5,y-.18,z+h+.26,.025,w+1,'#7a4a2a',rot=(0,90,0)).location=(x,y-.18,z+h+.28)
def curtain(x,y,z,w,h,m,n=5):
    vs=[];fs=[];N=n*10
    for i in range(N+1):
        u=i/N; yy=.05*math.sin(u*n*2*math.pi)
        vs+=[(u*w-w/2,yy,0),(u*w*.96-w/2*.96,yy*.8,h)]
    for i in range(N): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    me=bpy.data.meshes.new('c'); me.from_pydata(vs,[],fs); me.update(); o=bpy.data.objects.new('c',me); bpy.context.collection.objects.link(o); o.location=(x,y,z); fin(o,m,sm=True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.01
def table(x,y,w,d,h,m,leg=None,t=.06):
    box(x,y,h-t,w,d,t,m,.02)
    for a in(-1,1):
        for b in(-1,1): box(x+a*(w/2-.08),y+b*(d/2-.08),0,.07,.07,h-t,leg or m)
def chair(x,y,m,rot=0,seat=None):
    a=math.radians(rot); 
    def P(px,py): return x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)
    q=(0,0,rot)
    box(*P(0,0),.44,.46,.46,.06,seat or m,.025,q)
    for i in(-1,1):
        box(*P(i*.19,-.19),0,.05,.05,.44,m,.01,q); box(*P(i*.19,.2),0,.05,.05,1.0,m,.01,q)
    for z in(.62,.78,.93): box(*P(0,.2),z,.4,.035,.08,m,.01,q)
def armchair(x,y,m,rot=0,s=1):
    a=math.radians(rot); q=(0,0,rot)
    def P(px,py): return x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)
    box(*P(0,0),.12,.95*s,.85*s,.32,m,.1,q); box(*P(0,-.02),.4,.68*s,.72*s,.16,m,.07,q); box(*P(0,.36*s),.3,.95*s,.24,.85,m,.11,q)
    for i in(-1,1): box(*P(i*.43*s,0),.2,.2,.85*s,.48,m,.09,q)
def plant(x,y,s=1,pot='#c9653a',leaf='#3f8f52'):
    cyl(x,y,0,.13*s,.3*s,pot,.19*s); cyl(x,y,.28*s,.2*s,.05*s,pot)
    for i in range(16):
        a=R.uniform(0,6.28); t=R.uniform(.25,.95); h=R.uniform(.5,1.15)*s; r=.32*s*t
        o=sph(x+math.cos(a)*r*.7,y+math.sin(a)*r*.7,.3*s+h*.55,.1*s,mat(leaf if i%2 else shade(leaf,1.2)),sc=(.55,.18,2.4)); o.rotation_euler=(math.radians(30)*t,0,a+1.57); o.rotation_euler=(-.7*t,0,a-1.57)
def lamp(x,y,z=0,h=1.5,sh='#ffd9a0',e=60,stand='#6b4430',r=.2):
    cyl(x,y,z,.13*(r/.2),.03,stand); cyl(x,y,z,.018,h,stand); cyl(x,y,z+h-.05,r,.3*(r/.2),mat(sh,e=2.2),r*.65); point(x,y-.02,z+h+.05,'#ffb868',e)
def picture(x,y,z,w,h,kind=0,frame='#7a4a2a'):
    box(x,y-.02,z,w,.04,h,frame,.01); box(x,y-.045,z+.05,w-.1,.01,h-.1,'#fbf3e2',0)
    cols=[('#f2a65a','#4f9d94','#e4572e'),('#5b7db1','#f7d08a','#92b06a'),('#c5537b','#f4c95d','#3c6e71')][kind%3]
    if kind<3:
        box(x,y-.052,z+.05,w-.14,.004,(h-.1)*.42,cols[1],0); cyl(x+w*.15,y-.056,z+h*.62,h*.12,.004,cols[0],rot=(90,0,0)); sph(x-w*.12,y-.05,z+h*.4,h*.2,cols[2],sc=(1.4,.03,1))
    else:
        sph(x-w*.14,y-.05,z+h*.5,h*.15,'#e8b48c',sc=(1,.05,1)); sph(x+w*.14,y-.05,z+h*.46,h*.12,'#e8b48c',sc=(1,.05,1)); box(x-w*.14,y-.052,z+.05,w*.3,.004,h*.3,'#a33b3b',0); box(x+w*.15,y-.052,z+.05,w*.24,.004,h*.27,'#3f7a6a',0)
def books(x,y,z,w,h=.24,d=.18):
    xx=x-w/2
    while xx<x+w/2-.03:
        t=R.uniform(.025,.055); hh=h*R.uniform(.7,1)
        box(xx+t/2,y,z,t-.003,d,hh,R.choice(['#c44536','#e8a33d','#2f6f73','#5b7db1','#8a4f7d','#ede0c8','#3f8f52']),.004); xx+=t
def shelf(x,y,w,h,m,n=4,d=.3,fill=1):
    for a in(-1,1): box(x+a*w/2,y,0,.05,d,h,m)
    box(x,y+d/2-.01,0,w,.02,h,m)
    for i in range(n+1):
        z=i*h/n; box(x,y,min(z,h-.05),w,d,.05,m)
        if i<n and fill:
            books(x-w*.12,y-.02,z+.05,w*.6,h/n*.72)
            if i%2: cyl(x+w*.32,y-.03,z+.05,.05,.16,R.choice(['#e8a33d','#4f9d94','#c44536']),.035)
            else: sph(x+w*.32,y-.03,z+.12,.07,R.choice(['#e8a33d','#4f9d94','#c5537b']))
def bed(x,y,w,l,m,sheet='#f4efe6',rot=0,wood='#8a5a35',head=1.1,hosp=False):
    # head toward +y
    if hosp:
        for a in(-1,1):
            for b in(-1,1): cyl(x+a*w*.42,y+b*l*.42,0,.05,.1,'#333a4a'); cyl(x+a*w*.42,y+b*l*.42,.08,.025,.4,'#cfd6dc')
        box(x,y,.42,w,l,.1,'#cfd6dc'); box(x,y+l/2,.4,w,.06,.75,'#b98a5c',.05); box(x,y-l/2,.4,w,.05,.45,'#b98a5c',.05)
        for a in(-1,1): 
            for k in range(5): cyl(x+a*w*.52,y-.3+k*.2,.5,.012,.35,'#dfe5ea')
            box(x+a*w*.52,y+.1,.85,.03,.95,.03,'#dfe5ea')
    else: box(x,y,.12,w,l,.25,wood); box(x,y+l/2,0,w+.1,.08,head,wood,.04); box(x,y-l/2,0,w+.1,.07,.5,wood,.03)
    z=.5 if hosp else .36
    box(x,y,z,w*.96,l*.97,.2,sheet,.08); box(x,y-l*.16,z+.08,w*1.03,l*.66,.2,m,.09); box(x,y+l*.36,z+.18,w*.7,.42,.16,'#ffffff',.08)
def clock(x,y,z,r=.17):
    cyl(x,y-.02,z,r,.05,'#5b3a26',rot=(90,0,0)); cyl(x,y-.045,z,r*.86,.02,'#fff8e6',rot=(90,0,0)); 
def clouds(n,y,zr,xr,s=1,col='#fff6ea'):
    for i in range(n):
        x=R.uniform(*xr); z=R.uniform(*zr); k=R.uniform(.7,1.4)*s
        for j in range(6): sph(x+R.uniform(-2,2)*k,y+R.uniform(-.5,.5),z+R.uniform(-.25,.5)*k,R.uniform(.6,1.2)*k,mat(col,e=.35),sc=(1.3,.6,.8))
def tree(x,y,s=1,trunk='#7a4b32',leaf='#5da24f',fruit=None,n=60,spread=1.5):
    cyl(x,y,0,.26*s,1.9*s,mat(trunk,'wood'),.17*s)
    for a,l in((40,1.3),(-45,1.2),(10,1.4)): o=cyl(x+math.sin(math.radians(a))*l*s*.45,y,1.6*s,.12*s,l*s,mat(trunk,'wood'),.06*s,rot=(0,a,0))
    for i in range(n):
        a=R.uniform(0,6.28); r=R.uniform(.2,1)*spread*s; z=2.9*s+R.uniform(-.7,1.1)*s*(1.2-r/(spread*s)*.6)
        sph(x+math.cos(a)*r,y+math.sin(a)*r*.7,z,R.uniform(.28,.52)*s,(mat(R.choice([leaf,'#ff9cc0','#ffa8ca']),'plain',.85,e=.3) if leaf[:3]=='#ff' else mat(R.choice([leaf,shade(leaf,1.18),shade(leaf,.86)]),'noise',.8,3)),rough=.03)
    if fruit:
        for i in range(60):
            a=R.uniform(3.4,6.0); r=R.uniform(.3,1.25)*spread*s; sph(x+math.cos(a)*r,y+math.sin(a)*r-.3*s,2.6*s+R.uniform(-.6,1.3)*s,.055*s,mat(fruit,rough=.2),sub=2)
def grass(x0,x1,y0,y1,n,col='#6fae4a'):
    vs=[];fs=[]
    for i in range(n):
        x=R.uniform(x0,x1); y=R.uniform(y0,y1); h=R.uniform(.05,.16); a=R.uniform(0,3.14); dx=.012*math.cos(a); dy=.012*math.sin(a); k=len(vs); l=R.uniform(-.05,.05)
        vs+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+l,y+l,h)]; fs.append((k,k+1,k+2))
    me=bpy.data.meshes.new('g'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('g',me); bpy.context.collection.objects.link(o); fin(o,mat(col,rough=.9))
def flowers(x0,x1,y0,y1,n,cols=('#ffffff','#ffd84d','#f28ab2')):
    for i in range(n): x,y=R.uniform(x0,x1),R.uniform(y0,y1); cyl(x,y,0,.006,.16,'#4a8a3c',v=6); sph(x,y,.17,.035,R.choice(cols),sc=(1,1,.6),sub=2)
def hill(x,y,rx,ry,h,m): return sph(x,y,0,1,m,sc=(rx,ry,h),sub=5)
def pine(x,y,s=1,c='#2f6b4a',snow=None):
    cyl(x,y,0,.1*s,.5*s,'#5a3a28')
    for i in range(4): cyl(x,y,(.4+i*.5)*s,(.8-i*.17)*s,.85*s,mat(shade(c,.9+i*.08),'noise',.9,2),0.02,v=14); 
    if snow:
        for i in range(4): cyl(x,y,(.72+i*.5)*s,(.5-i*.11)*s,.56*s,snow,.02,v=14)
def house(x,y,w,d,h,wall,roof,shut='#3f7a8a',rot=0,door='#a8452e'):
    box(x,y,0,w,d,h,mat(wall,'noise',.9,.6,shade(wall,.93)),.02)
    a=math.degrees(math.atan2(w*.32,w/2)); L=math.hypot(w*.32,w/2)+.3
    for i in(-1,1): box(x+i*w*.25*1.05,y,h+w*.16-.06,L,d+.5,.12,mat(roof,'planks',.8,2.2),.02,(0,i*a,0))
    me=bpy.data.meshes.new('t'); me.from_pydata([(-w/2,-d/2,h),(w/2,-d/2,h),(0,-d/2,h+w*.32),(-w/2,d/2,h),(w/2,d/2,h),(0,d/2,h+w*.32)],[],[(0,1,2),(3,5,4)]); o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o); o.location=(x,y,0); fin(o,wall)
    f=y-d/2
    box(x+w*.12,f-.02,0,.85,.06,1.9,mat(door,'wood'),.02); sph(x+w*.12+.3,f-.08,.95,.04,'#e8c25a')
    for wx in(-w*.28,w*.36):
        box(x+wx,f-.01,1.0,.8,.05,1.0,mat('#ffe2a0',e=.5),0)
        for q in(-1,1): box(x+wx+q*.62,f-.03,.95,.4,.05,1.1,mat(shut,'planks',.7,3),.01)
        box(x+wx,f-.04,1.47,.8,.04,.05,'#fff4e0'); box(x+wx,f-.04,1,.05,.04,1,'#fff4e0'); box(x+wx,f-.14,.8,.95,.24,.16,'#a8603a')
        for k in range(7): sph(x+wx-.4+k*.13,f-.15,1.0,.08,R.choice(['#e8434f','#f28ab2','#ffd84d','#4a9a4c']),sub=2)
def fence(x0,x1,y,h=.8,m='#fff4e0'):
    x=x0
    while x<x1: box(x,y,0,.1,.03,h,m,.01); x+=.2
    for z in(.22,.58): box((x0+x1)/2,y+.03,z,x1-x0,.03,.07,m)
def bench(x,y,m='#a8603a',w=1.5,broken=False):
    if broken:
        for a in(-1,1): 
            for k in range(3): box(x+a*.4,y-.15+k*.15,.18,.8,.12,.04,mat(m,'wood'),.01,(0,a*22,0))
    else:
        for k in range(3): box(x,y-.15+k*.15,.45,w,.12,.05,mat(m,'wood'),.01)
        for k in range(2): box(x,y+.24,.62+k*.17,w,.04,.13,mat(m,'wood'),.01)
    for a in(-1,1): box(x+a*w*.42,y,0,.07,.4,.45,'#4a4f5a'); box(x+a*w*.42,y+.25,0,.07,.06,.95,'#4a4f5a')
def cam(loc,look,lens=35,dof=None):
    d=bpy.data.cameras.new('c'); d.lens=lens; o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def render(path,w=1920,h=1080,spp=48,threads=0,ex=0,look='AgX - Medium High Contrast',alpha=False):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=alpha; s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception: pass
    s.view_settings.exposure=ex
    if threads: s.render.threads_mode='FIXED'; s.render.threads=threads
    s.render.image_settings.file_format='PNG'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
