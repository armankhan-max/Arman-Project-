import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler
R=random.Random(7)
_m={}
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def reset():
    _m.clear(); bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(col,rough=.65,emit=0,kind='plain',metal=0,scale=1.0):
    k=(col,rough,emit,kind,metal,scale)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
    c=hexc(col); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if kind!='plain':
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs[0])
        n=nt.nodes.new('ShaderNodeTexNoise'); nt.links.new(mp.outputs[0],n.inputs['Vector'])
        if kind=='wood': mp.inputs['Scale'].default_value=(1.2*scale,14*scale,14*scale); n.inputs['Scale'].default_value=1.6; amt=.45
        elif kind=='woodz': mp.inputs['Scale'].default_value=(14*scale,14*scale,1.2*scale); n.inputs['Scale'].default_value=1.6; amt=.45
        elif kind=='grass': mp.inputs['Scale'].default_value=(1,1,1); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=8; amt=.5
        elif kind=='rough': n.inputs['Scale'].default_value=5*scale; n.inputs['Detail'].default_value=6; amt=.3
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
        r.color_ramp.elements[0].color=tuple(x*(1-amt) for x in c[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+amt*.5)) for x in c[:3])+(1,)
        nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.02
        nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    _m[k]=m; return m
def imgmat(path,emit=0):
    m=bpy.data.materials.new('img'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); b.inputs['Roughness'].default_value=.8
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if emit: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def obj(me,m,loc=(0,0,0),rot=(0,0,0),bev=0,smooth=False):
    o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def box(loc,size,m,rot=(0,0,0),bev=.012):
    me=bpy.data.meshes.new('b'); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=size,verts=bm.verts); bm.to_mesh(me); bm.free()
    return obj(me,m,loc,rot,min(bev,min(size)*.4))
def cyl(loc,r,h,m,rot=(0,0,0),r2=None,seg=28,bev=0):
    me=bpy.data.meshes.new('c'); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h); bm.to_mesh(me); bm.free()
    o=obj(me,m,loc,rot,bev)
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return o
def rod(a,b,r,m,r2=None,seg=14):
    a=Vector(a);b=Vector(b);d=b-a; q=d.to_track_quat('Z','Y').to_euler()
    return cyl((a+b)/2,r,d.length,m,q,r2,seg)
def ball(loc,r,m,sc=(1,1,1),sub=3,noise=0,rot=(0,0,0)):
    me=bpy.data.meshes.new('s'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r)
    if noise:
        from mathutils import noise as N
        off=Vector((R.random()*50,R.random()*50,0))
        for v in bm.verts: v.co*=1+noise*N.noise(v.co/r*1.7+off)+noise*.5*N.noise(v.co/r*4+off)
    bm.to_mesh(me); bm.free(); o=obj(me,m,loc,rot,smooth=True); o.scale=sc; return o
def quad(pts,m,uv=True):
    me=bpy.data.meshes.new('q'); me.from_pydata([tuple(p) for p in pts],[],[tuple(range(len(pts)))])
    if uv and len(pts)==4:
        u=me.uv_layers.new(); 
        for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
    return obj(me,m)
def prism(prof,y0,y1,m,axis='y',bev=0):
    """extrude (x,z) profile along y"""
    n=len(prof); v=[(x,y0,z) for x,z in prof]+[(x,y1,z) for x,z in prof]
    if axis=='x': v=[(y0,x,z) for x,z in prof]+[(y1,x,z) for x,z in prof]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+n),((i+1)%n+n),(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('p'); me.from_pydata(v,[],f); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    return obj(me,m,bev=bev)
def light(kind,loc,energy,col='#ffffff',rot=(0,0,0),size=.3,target=None):
    d=bpy.data.lights.new('l',kind); d.energy=energy; d.color=hexc(col)[:3]
    if kind=='SUN': d.angle=size
    elif kind=='AREA': d.size=size
    else: d.shadow_soft_size=size
    o=bpy.data.objects.new('l',d); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler() if target else rot
    return o
def world(col,strength):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True
    b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    out=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(b.outputs[0],out.inputs[0])
    b.inputs[0].default_value=hexc(col); b.inputs[1].default_value=strength
# ---- props
def tree(x,y,h=5,col='#3f8a52',r=1.6,trunk='#6b4630',z=0):
    cyl((x,y,z+h*.3),.2,h*.6,mat(trunk,kind='woodz'),r2=.13)
    for i in range(6):
        a=i*1.05+R.random(); rr=r*.6
        ball((x+math.cos(a)*rr*.8,y+math.sin(a)*rr*.8,z+h*.62+R.random()*r*.7),rr*(.8+.4*R.random()),mat(col,.9,kind='rough'),noise=.35,sub=4)
    ball((x,y,z+h*.62+r*.75),r*.75,mat(col,.9,kind='rough'),noise=.35,sub=4)
def bush(x,y,r=.5,col='#4a9156',z=0):
    for i in range(3): ball((x+(i-1)*r*.7,y+R.random()*.2,z+r*.5),r*(.7+R.random()*.3),mat(col,.9,kind='rough'),noise=.35)
def fence(x0,y0,x1,y1,col='#f4ead8',h=.95,gap=.17):
    d=Vector((x1-x0,y1-y0,0)); n=int(d.length/gap); u=d.normalized(); ang=math.atan2(u.y,u.x)
    for i in range(n+1):
        p=Vector((x0,y0,0))+u*gap*i; hh=h*(1+.03*R.random())
        prf=[(-.055,0),(.055,0),(.055,hh-.08),(0,hh),(-.055,hh-.08)]
        o=prism(prf,-.012,.012,mat(col,.7)); o.location=p; o.rotation_euler=(0,0,ang)
    for z in (.28,.7): box(((x0+x1)/2,(y0+y1)/2,z*h),(d.length,.03,.07),mat(col,.7),(0,0,ang))
def house(x,y,face,col,roof,w=7,d=6,h=3.1,door='#c8452f',lit=False,porch=True):
    """face: +1 front looks to +x, -1 front looks to -x"""
    wall=mat(col,.8); trim=mat('#fff4e2',.7); 
    def P(lx,ly,lz): return (x+face*lx, y+ly, lz)
    box(P(-d/2,0,h/2+.2),(d,w,h),wall,bev=.02); box(P(-d/2,0,.12),(d+.1,w+.1,.24),mat('#8a6f64',.9,kind='rough'))
    n=9
    for i in range(n): box(P(.012,0,.35+i*h/n),(.03,w,.025),wall,bev=0)
    prf=[(-w/2-.45,h+.12),(w/2+.45,h+.12),(0,h+2.3)]
    v=prism([(p[0]+y,p[1]) for p in prf],x-face*(d+.4),x+face*.45,mat(roof,.85,kind='rough'),axis='x')
    prism([(y-w/2+.1,h+.2),(y+w/2-.1,h+.2),(y,h+2.05)],x+face*.44,x+face*.47,wall,axis='x')
    for s in(-1,1): rod(P(.5,s*(w/2+.45),h+.12),P(.5,0,h+2.35),.07,trim)
    glow=mat('#ffd98a',.3,3.0) if lit else mat('#f7b27a',.15,.35)
    for yy in (-w*.28,w*.28):
        box(P(.03,yy,1.75),(.1,1.35,1.35),trim); box(P(.07,yy,1.75),(.1,1.15,1.15),glow,bev=0)
        box(P(.11,yy,1.75),(.08,.05,1.15),trim); box(P(.11,yy,1.75),(.08,1.15,.05),trim)
        box(P(.12,yy,1.0),(.25,1.4,.18),mat('#a4573a')); 
        for k in range(5): ball(P(.14,yy-.5+k*.25,1.15),.1,mat(R.choice(['#f2674b','#ffd25a','#f59fc0']),.8),sub=2)
    ball(P(.46,0,h+.95),.36,trim,sc=(.1,1,1)); ball(P(.48,0,h+.95),.28,glow,sc=(.1,1,1))
    box(P(.03,0,1.2),(.1,1.15,2.15),trim); box(P(.07,0,1.17),(.1,.92,2.0),mat(door,.4)); ball(P(.14,.34,1.15),.045,mat('#f0c24b',.3,metal=1))
    if porch:
        box(P(.8,0,.15),(1.6,2.8,.3),mat('#c79b72',kind='wood')); box(P(1.75,0,.07),(.4,1.6,.14),mat('#c79b72',kind='wood'))
        for s in(-1,1): box(P(1.45,s*1.25,1.45),(.13,.13,2.4),trim)
        box(P(.8,0,2.7),(1.75,3.0,.14),trim); 
        prism([(y-1.6,2.76),(y+1.6,2.76),(y,3.3)],x,x+face*1.75,mat(roof,.85,kind='rough'),axis='x')
def bulbs(a,b,n=14,sag=.6,on=True,r=.045):
    a=Vector(a);b=Vector(b); pr=None
    for i in range(n+1):
        t=i/n; p=a.lerp(b,t); p.z-=sag*4*t*(1-t)
        if pr: rod(pr,p,.008,mat('#33263a'),seg=6)
        c=['#ffcf6b','#ff8f5a','#7fe0d0','#ff7fa8'][i%4]
        ball(p-Vector((0,0,.06)),r,mat(c,.3,6 if on else .6),sub=2); pr=p
_nc=0
def clock(loc,r=.22,face='-y',hm=(7,42)):
    """always 7:42"""
    rot={'-y':(math.pi/2,0,0),'x':(math.pi/2,0,math.pi/2),'-x':(math.pi/2,0,-math.pi/2)}[face]
    M=Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4()
    def add(o,m): o.matrix_world=M@m; 
    o=cyl((0,0,0),r,.06,mat('#c8452f',.35)); add(o,Matrix.Identity(4))
    o=cyl((0,0,0),r*.88,.02,mat('#fff6e4',.5)); add(o,Matrix.Translation((0,0,.03)))
    for k in range(12):
        a=k*math.pi/6; o=box((0,0,0),(.02*r/.22,.05*r/.22 if k%3 else .075*r/.22,.01),mat('#33263a'),bev=0); add(o,Matrix.Translation((math.sin(a)*r*.7,math.cos(a)*r*.7,.045))@Matrix.Rotation(-a,4,'Z'))
    for ang,ln,wd in ((math.radians((hm[0]+hm[1]/60)*30),.42,.035),(math.radians(hm[1]*6),.66,.024)):
        o=box((0,0,0),(wd*r/.22,ln*r,.012),mat('#33263a'),bev=0); add(o,Matrix.Translation((math.sin(ang)*ln*r*.45,math.cos(ang)*ln*r*.45,.055))@Matrix.Rotation(-ang,4,'Z'))
    o=cyl((0,0,0),.02*r/.22,.03,mat('#c8452f')); add(o,Matrix.Translation((0,0,.06)))
def table(x,y,w,d,h,col='#b9703f',cloth=None,z=0):
    box((x,y,z+h),(w,d,.06),mat(col,kind='wood'))
    for a in(-1,1):
        for b in(-1,1): box((x+a*(w/2-.08),y+b*(d/2-.08),z+h/2),(.08,.08,h),mat(col,kind='woodz'))
    if cloth: box((x,y,z+h+.035),(w*.98,d*.55,.012),mat(cloth,.9)); 
def chair(x,y,rot=0,col='#c9783e',z=0):
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z'); m=mat(col,kind='wood')
    for p,s in (((0,0,.45),(.44,.44,.05)),((0,.2,.95),(.44,.04,.12)),((0,.2,.75),(.44,.03,.08))):
        o=box((0,0,0),s,m); o.matrix_world=M@Matrix.Translation(p)
    for a in(-1,1):
        o=box((0,0,0),(.045,.045,1.0),m); o.matrix_world=M@Matrix.Translation((a*.2,.2,.5))
        o=box((0,0,0),(.045,.045,.45),m); o.matrix_world=M@Matrix.Translation((a*.2,-.2,.22))
def cereal(x,y,z,rot=0,col='#ef5a3c',s=1):
    M=Matrix.Translation((x,y,z+.17*s))@Matrix.Rotation(rot,4,'Z')
    o=box((0,0,0),(.23*s,.08*s,.34*s),mat(col,.5)); o.matrix_world=M
    o=cyl((0,0,0),.07*s,.01,mat('#ffe08a',.5),(math.pi/2,0,0)); o.matrix_world=M@Matrix.Translation((0,-.042*s,-.03*s))@Matrix.Rotation(math.pi/2,4,'X')
    o=box((0,0,0),(.18*s,.01,.06*s),mat('#fff6e4',.5),bev=0); o.matrix_world=M@Matrix.Translation((0,-.042*s,.1*s))
def bowl(x,y,z,col='#2f9d94',fill='#e8b04a'):
    cyl((x,y,z+.04),.05,.08,mat(col,.3),r2=.11); cyl((x,y,z+.075),.1,.01,mat(fill,.7))
def ladder(a,b,w=.4,col='#c98d56'):
    a=Vector(a);b=Vector(b); s=Vector((w/2,0,0)) if abs((b-a).x)<.8*(b-a).length else Vector((0,w/2,0))
    for q in(-1,1): rod(a+s*q,b+s*q,.028,mat(col,kind='woodz'),seg=8)
    n=int((b-a).length/.3)
    for i in range(1,n): p=a.lerp(b,i/n); rod(p-s,p+s,.02,mat(col),seg=8)
def room(w,d,h,wall='#e9b46a',wall2='#2f8f86',floor='#b9703f',split=1.1,win=None,planks=False,checker=None):
    """open-front room: back wall at y=d, camera at y<0.  win=[(x,z,w,h)] on back wall"""
    fm=mat(floor,.45,kind='wood')
    if checker:
        n=int(w/.5); 
        for i in range(n+1):
            for j in range(int(d/.5)+3): box((-w/2+i*.5,-1+j*.5,-.02),(.495,.495,.04),mat(checker[(i+j)%2],.35),bev=.004)
    else:
        for i in range(int(d/.22)+6): box((0,-1.2+i*.22,-.02),(w,.212,.04),fm,bev=.006)
    wm=mat(wall,.85,kind='wood' if planks else 'plain'); wm2=mat(wall2,.8,kind='wood' if planks else 'plain')
    win=sorted(win or [])
    # back wall columns with holes
    x=-w/2
    def seg(x0,x1,z0,z1):
        if x1-x0<1e-3 or z1-z0<1e-3: return
        for a,b,mm in ((z0,min(z1,split),wm2),(max(z0,split),z1,wm)):
            if b-a>1e-3: box(((x0+x1)/2,d+.05,(a+b)/2),(x1-x0,.1,b-a),mm,bev=0)
    for (wx,wz,ww,wh) in win:
        seg(x,wx-ww/2,0,h); seg(wx-ww/2,wx+ww/2,0,wz-wh/2); seg(wx-ww/2,wx+ww/2,wz+wh/2,h); x=wx+ww/2
        t=mat('#fff1da',.6)
        for s in(-1,1): box((wx+s*ww/2,d-.02,wz),(.1,.16,wh+.1),t); box((wx,d-.02,wz+s*wh/2),(ww+.1,.16,.1),t)
        box((wx,d,wz),(.05,.05,wh),t); box((wx,d,wz),(ww,.05,.05),t); box((wx,d-.1,wz-wh/2-.04),(ww+.3,.28,.06),t)
    seg(x,w/2,0,h)
    for s in(-1,1):
        for a,b,mm in((0,split,wm2),(split,h,wm)): box((s*(w/2+.05),d/2-.6,(a+b)/2),(.1,d+1.4,b-a),mm,bev=0)
        box((s*(w/2-.02),d/2-.6,split),(.05,d+1.4,.08),mat('#fff1da'))
    box((0,d-.02,split),(w,.05,.08),mat('#fff1da')) if not any(z-hh/2<split<z+hh/2 for _,z,_,hh in win) else None
    box((0,d-.02,.07),(w,.05,.14),mat('#fff1da'))
    box((0,d/2-.6,h+.05),(w,d+1.4,.1),mat('#f3dcb4' if not planks else floor,.9,kind='wood' if planks else 'plain'),bev=0)
def curtain(x,z,w,h,y,col='#e8573d'):
    for s in(-1,1):
        for i in range(5): cyl((x+s*(w/2+.02-i*.055),y-.1,z),.04,h,mat(col,.9),seg=10)
    rod((x-w/2-.15,y-.1,z+h/2+.03),(x+w/2+.15,y-.1,z+h/2+.03),.02,mat('#6b4630'))
