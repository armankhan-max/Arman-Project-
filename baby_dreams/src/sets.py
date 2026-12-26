"""3D sets. blender -b --factory-startup -P sets.py -- OUT set[:cam] ... [--spp N --scale S]"""
import bpy,bmesh,sys,os,json,math,random
from mathutils import Vector,Matrix,Euler
from math import pi,sin,cos,radians as rad
sc=bpy.context.scene
def lin(h,a=1):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(a,)
MC={}
def M(col,rough=.75,tex=None,s=1.0,col2=None,amt=.18,emit=0,metal=0):
    key=(col,rough,tex,s,col2,amt,emit,metal)
    if key in MC:return MC[key]
    m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    N=nt.nodes.new;L=nt.links.new
    c=lin(col);d=lin(col2) if col2 else tuple(x*(1-amt*1.6) for x in c[:3])+(1,)
    if emit:
        b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    out=None
    if tex:
        co=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');L(co.outputs['Object'],mp.inputs[0])
        mix=N('ShaderNodeMix');mix.data_type='RGBA';mix.inputs[6].default_value=c;mix.inputs[7].default_value=d
        if tex=='noise':
            t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=3*s;t.inputs['Detail'].default_value=5;L(mp.outputs[0],t.inputs[0])
            r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.66;L(t.outputs[0],r.inputs[0]);L(r.outputs[0],mix.inputs[0])
        elif tex in('wood','woodz','woody'):
            mp.inputs['Scale'].default_value={'wood':(.6,7,7),'woodz':(7,7,.6),'woody':(7,.6,7)}[tex]
            t=N('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.2*s;t.inputs['Detail'].default_value=6;t.inputs['Distortion'].default_value=.6;L(mp.outputs[0],t.inputs[0])
            r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.64;L(t.outputs[0],r.inputs[0]);L(r.outputs[0],mix.inputs[0])
        elif tex in('brick','brickx','planks','planksy','cobble'):
            t=N('ShaderNodeTexBrick')
            if tex=='brick':mp.inputs['Rotation'].default_value=(pi/2,0,0)
            if tex=='brickx':mp.inputs['Rotation'].default_value=(pi/2,0,pi/2)
            if tex=='planksy':mp.inputs['Rotation'].default_value=(0,0,pi/2)
            t.inputs['Color1'].default_value=c;t.inputs['Color2'].default_value=d;t.inputs['Mortar'].default_value=tuple(x*.38 for x in d[:3])+(1,)
            t.inputs['Scale'].default_value=1
            w,h,mo=(.42,.15,.012) if 'brick' in tex else ((1.7,.21,.006) if 'planks' in tex else (.36,.27,.018))
            t.inputs['Brick Width'].default_value=w*s;t.inputs['Row Height'].default_value=h*s;t.inputs['Mortar Size'].default_value=mo*s;t.inputs['Mortar Smooth'].default_value=.3
            L(mp.outputs[0],t.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=5;n.inputs['Detail'].default_value=6;L(mp.outputs[0],n.inputs[0])
            mm=N('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=.45;L(t.outputs[0],mm.inputs[6]);L(n.outputs[0],mm.inputs[7]);
            bc=N('ShaderNodeBrightContrast');bc.inputs[1].default_value=.03;L(mm.outputs[2],bc.inputs[0]);out=bc.outputs[0]
            bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.35;bp.inputs['Distance'].default_value=.02;bp.invert=True;L(t.outputs[1],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
        elif tex=='check':
            t=N('ShaderNodeTexChecker');t.inputs[1].default_value=c;t.inputs[2].default_value=d;t.inputs['Scale'].default_value=2*s;L(mp.outputs[0],t.inputs[0]);out=t.outputs[0]
        elif tex in('stripe','stripez','stripey'):
            t=N('ShaderNodeTexWave');t.bands_direction={'stripe':'X','stripez':'Z','stripey':'Y'}[tex];t.inputs['Scale'].default_value=s;L(mp.outputs[0],t.inputs[0])
            r=N('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';r.color_ramp.elements[1].position=.5;L(t.outputs[0],r.inputs[0]);L(r.outputs[0],mix.inputs[0])
        elif tex=='dots':
            t=N('ShaderNodeTexVoronoi');t.inputs['Scale'].default_value=2.6*s;t.inputs['Randomness'].default_value=.35;L(mp.outputs[0],t.inputs[0])
            r=N('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';r.color_ramp.elements[0].color=(1,1,1,1);r.color_ramp.elements[1].color=(0,0,0,1);r.color_ramp.elements[1].position=.17;L(t.outputs[0],r.inputs[0]);L(r.outputs[0],mix.inputs[0])
        elif tex=='water':
            t=N('ShaderNodeTexNoise');mp.inputs['Scale'].default_value=(1,2.4,1);t.inputs['Scale'].default_value=1.1*s;t.inputs['Detail'].default_value=6;L(mp.outputs[0],t.inputs[0])
            r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[1].position=.6;L(t.outputs[0],r.inputs[0]);L(r.outputs[0],mix.inputs[0])
            bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.25;L(t.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
        out=out or mix.outputs[2];L(out,b.inputs['Base Color'])
        if emit:L(out,b.inputs['Emission Color'])
    else:b.inputs['Base Color'].default_value=c
    MC[key]=m;return m
def obj(bm,mat,loc=(0,0,0),rot=(0,0,0),smooth=False,bev=0,sub=0):
    me=bpy.data.meshes.new('o');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('o',me);sc.collection.objects.link(o)
    o.location=loc;o.rotation_euler=rot;me.materials.append(mat)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if bev:
        x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=3
        for p in me.polygons:p.use_smooth=True
        me.use_auto_smooth=True;me.auto_smooth_angle=rad(40)
    if sub:
        x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
    return o
def B(x,y,z,sx,sy,sz,mat,rot=(0,0,0),bev=.015):
    """box: x,y centre, z bottom"""
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts)
    return obj(bm,mat,(x,y,z+sz/2),rot,bev=min(bev,min(sx,sy,sz)*.3))
def C(x,y,z,r,h,mat,r2=None,rot=(0,0,0),n=32,bev=0):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    o=obj(bm,mat,(x,y,z+h/2),rot,smooth=True);o.data.use_auto_smooth=True;o.data.auto_smooth_angle=rad(45)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def E(x,y,z,rx,ry,rz,mat,rot=(0,0,0)):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=18,radius=1);bmesh.ops.scale(bm,vec=(rx,ry,rz),verts=bm.verts)
    return obj(bm,mat,(x,y,z),rot,smooth=True)
def tube(pts,r,mat,cyc=False):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4
    s=cu.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=3;s.use_cyclic_u=cyc;o=bpy.data.objects.new('c',cu);cu.materials.append(mat);sc.collection.objects.link(o);return o
def prism(pts,y,th,mat,axis='y',loc=(0,0,0),rot=(0,0,0),bev=.01):
    """extruded polygon in xz plane"""
    bm=bmesh.new();v=[bm.verts.new((p[0],-th/2,p[1])) for p in pts];f=bm.faces.new(v)
    r=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,vec=(0,th,0),verts=[e for e in r['geom'] if isinstance(e,bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces);return obj(bm,mat,(loc[0],loc[1]+y,loc[2]),rot,bev=bev)
def light(kind,loc,col,e,size=1,target=None,size_y=None):
    d=bpy.data.lights.new('l',kind);d.color=lin(col)[:3];d.energy=e
    if kind=='AREA':
        d.size=size
        if size_y:d.shape='RECTANGLE';d.size_y=size_y
    elif kind=='SUN':d.angle=size
    else:d.shadow_soft_size=size
    o=bpy.data.objects.new('l',d);sc.collection.objects.link(o);o.location=loc;o.visible_camera=False;o.visible_glossy=False
    if target:o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    return o
def sky(ramp,amb,st=.5,stars=0):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();N=nt.nodes.new;L=nt.links.new
    o=N('ShaderNodeOutputWorld');mx=N('ShaderNodeMixShader');lp=N('ShaderNodeLightPath');a=N('ShaderNodeBackground');b=N('ShaderNodeBackground')
    a.inputs[0].default_value=lin(amb);a.inputs[1].default_value=st
    co=N('ShaderNodeTexCoord');se=N('ShaderNodeSeparateXYZ');L(co.outputs['Generated'],se.inputs[0]);r=N('ShaderNodeValToRGB')
    mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=-.05;mr.inputs[2].default_value=.75;L(se.outputs[2],mr.inputs[0]);L(mr.outputs[0],r.inputs[0])
    el=r.color_ramp.elements
    for i,(p,c) in enumerate(ramp):
        e=el[i] if i<2 else el.new(p);e.position=p;e.color=lin(c)
    out=r.outputs[0]
    if stars:
        v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=stars;L(co.outputs['Generated'],v.inputs[0])
        q=N('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(3,3,2.6,1);q.color_ramp.elements[1].color=(0,0,0,1);q.color_ramp.elements[1].position=.075;L(v.outputs[0],q.inputs[0])
        ad=N('ShaderNodeMix');ad.data_type='RGBA';ad.blend_type='ADD';ad.inputs[0].default_value=1;L(out,ad.inputs[6]);L(q.outputs[0],ad.inputs[7]);out=ad.outputs[2]
    L(out,b.inputs[0]);L(lp.outputs['Is Camera Ray'],mx.inputs[0]);L(a.outputs[0],mx.inputs[1]);L(b.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0])
NIGHT=[(0,'5b4f9c'),(.35,'2b2c74'),(1,'0f1140')];DAY=[(0,'ffeccb'),(.3,'a5dcf0'),(1,'3f9be0')];DUSK=[(0,'ffb368'),(.3,'e8739a'),(1,'46409a')];STORM=[(0,'434a78'),(.4,'252a55'),(1,'0e1030')];GOLD=[(0,'fff0b8'),(.35,'ffb877'),(1,'e07f8f')]
WOOD=lambda c='a5683f',t='wood':M(c,.55,t)
# ---------------------------------------------------------------- shared props
def room(x0,x1,y0,y1,h,wall,floor,win=None,dado=None,front=True,trim='f3e3cf'):
    """win: list of (wall 'b'/'l'/'r', centre, z0, w, h)"""
    t=.15;B((x0+x1)/2,(y0+y1)/2,-.1,x1-x0+.4,y1-y0+.4,.1,floor,bev=0);B((x0+x1)/2,(y0+y1)/2,h,x1-x0+.4,y1-y0+.4,.1,M('f2e4d4'),bev=0)
    win=win or []
    def wallseg(side):
        ws=[w for w in win if w[0]==side];a,b=(x0,x1) if side in'bf' else (y0,y1);cur=a
        def seg(p,q,z,zz):
            if q-p<.01 or zz-z<.01:return
            if side=='b':B((p+q)/2,y1+t/2,z,q-p,t,zz-z,wall,bev=0)
            if side=='f':B((p+q)/2,y0-t/2,z,q-p,t,zz-z,wall,bev=0)
            if side=='l':B(x0-t/2,(p+q)/2,z,t,q-p,zz-z,wall,bev=0)
            if side=='r':B(x1+t/2,(p+q)/2,z,t,q-p,zz-z,wall,bev=0)
        for _,c,z0,w,hh in sorted(ws,key=lambda k:k[1]):
            seg(cur,c-w/2,0,h);seg(c-w/2,c+w/2,0,z0);seg(c-w/2,c+w/2,z0+hh,h);cur=c+w/2
            fr=M(trim,.5)
            for (dx,dz,ww,hz) in [(0,-.05,w+.16,.07),(0,hh-.02,w+.16,.08),(-w/2,0,.08,hh),(w/2,0,.08,hh),(0,0,.045,hh),(0,hh*.5,w,.045)]:
                if side=='b':B(c+dx,y1,z0+dz,ww,.12,hz,fr)
                if side=='l':B(x0,c+dx,z0+dz,.12,ww,hz,fr)
                if side=='r':B(x1,c+dx,z0+dz,.12,ww,hz,fr)
            if side=='b':B(c,y1-.09,z0-.08,w+.3,.24,.05,fr)
        seg(cur,b,0,h)
    for s in 'blr'+('f' if front else ''):wallseg(s)
    tr=M(trim,.5)
    B((x0+x1)/2,y1-.02,0,x1-x0,.05,.14,tr);B(x0+.02,(y0+y1)/2,0,.05,y1-y0,.14,tr);B(x1-.02,(y0+y1)/2,0,.05,y1-y0,.14,tr)
    if dado:
        dm=dado
        for side in 'blr':
            ws=[w for w in win if w[0]==side and w[2]<.9]
            if side=='b':B((x0+x1)/2,y1-.012,.13,x1-x0,.03,.8,dm,bev=0);B((x0+x1)/2,y1-.03,.93,x1-x0,.06,.06,tr)
            if side=='l' and not ws:B(x0+.012,(y0+y1)/2,.13,.03,y1-y0,.8,dm,bev=0);B(x0+.03,(y0+y1)/2,.93,.06,y1-y0,.06,tr)
            if side=='r' and not ws:B(x1-.012,(y0+y1)/2,.13,.03,y1-y0,.8,dm,bev=0);B(x1-.03,(y0+y1)/2,.93,.06,y1-y0,.06,tr)
def curtain(x,y,z0,w,h,col,side=1):
    m=M(col,.9);n=7
    for i in range(n):C(x+side*(i*w/n),y,z0,w/n*.72,h,m,r2=w/n*.5,n=14)
def crib(x,y,wd='f1dcc0',sheet='8fc7e8',rot=0,w=1.25,d=.72):
    m=M(wd,.45,'woodz',1,amt=.08);objs0=set(sc.collection.objects)
    for sx in(-1,1):
        for sy in(-1,1):C(x+sx*w/2,y+sy*d/2,0,.035,1.02,m);E(x+sx*w/2,y+sy*d/2,1.06,.052,.052,.052,m)
    for sy in(-1,1):
        B(x,y+sy*d/2,.86,w,.05,.055,m);B(x,y+sy*d/2,.33,w,.05,.055,m)
        for i in range(1,10):C(x-w/2+i*w/10,y+sy*d/2,.36,.0125,.52,m,n=12)
    for sx in(-1,1):
        B(x+sx*w/2,y,.90,.05,d,.055,m);B(x+sx*w/2,y,.33,.05,d,.055,m)
        for i in range(1,6):C(x+sx*w/2,y-d/2+i*d/6,.36,.0125,.55,m,n=12)
    B(x,y,.36,w-.06,d-.06,.13,M(sheet,.9),bev=.05);E(x-w*.33,y,.54,.2,.24,.07,M('fff6ea',.9));E(x+w*.2,y,.5,.38,.33,.08,M('f3b4c4',.9,'dots',2.4,'fff3ea'))
def mobile(x,y,z,top=2.9):
    g=M('f5c95a',.4);tube([(x,y,top),(x,y,z+.25)],.008,M('fff0dd'));tube([(x-.32,y,z+.22),(x,y,z+.28),(x+.32,y,z+.22)],.012,g);tube([(x,y-.32,z+.22),(x,y,z+.28),(x,y+.32,z+.22)],.012,g)
    for i,(dx,dy) in enumerate([(-.32,0),(.32,0),(0,-.32),(0,.32)]):
        tube([(x+dx,y+dy,z+.22),(x+dx,y+dy,z+.02)],.004,M('fff0dd'))
        if i%2==0:star(x+dx,y+dy,z-.05,.085,g)
        else:E(x+dx,y+dy,z-.05,.08,.08,.08,M('e98a9c' if i==1 else '86c5df',.5))
def star(x,y,z,r,mat,rot=(0,0,0)):
    return prism([(r*(1 if i%2==0 else .45)*sin(i*pi/5),r*(1 if i%2==0 else .45)*cos(i*pi/5)) for i in range(10)],0,.03,mat,loc=(x,y,z),rot=rot)
def frame(x,y,z,w,h,col,pic,side='b',fcol='6b3f34'):
    if side=='b':B(x,y-.02,z,w,.04,h,M(fcol,.4));B(x,y-.045,z+.05,w-.1,.02,h-.1,M(pic,.7,'noise',1.2,col));
    if side=='l':B(x+.02,y,z,.04,w,h,M(fcol,.4));B(x+.045,y,z+.05,.02,w-.1,h-.1,M(pic,.7,'noise',1.2,col))
    if side=='r':B(x-.02,y,z,.04,w,h,M(fcol,.4));B(x-.045,y,z+.05,.02,w-.1,h-.1,M(pic,.7,'noise',1.2,col))
def clock(x,y,z,r,h=3,mi=7,rim='c2563f'):
    C(x,y-.035,z-.03,r,.06,M(rim,.4),rot=(pi/2,0,0));C(x,y-.06,z-.02,r*.86,.04,M('fff7e6',.6),rot=(pi/2,0,0));k=M('33214a',.5)
    for i in range(12):
        a=i*pi/6;q=.018 if i%3 else .03
        B(x+sin(a)*r*.7,y-.088,z+cos(a)*r*.7-r*.06,q,.012,r*.12,k,rot=(0,a,0),bev=0)
    for a,l,t in[(2*pi*(h+mi/60)/12,.42,.03),(2*pi*mi/60,.64,.02)]:
        B(x+sin(a)*r*l/2,y-.1,z+cos(a)*r*l/2-r*l/2,t,.014,r*l,k,rot=(0,a,0),bev=0)
    C(x,y-.1,z-.015,.022,.03,M(rim),rot=(pi/2,0,0))
def shelf(x,y,w,h,n,side='b',seed=1,wd='8a5236',d=.3,kind='books'):
    r=random.Random(seed);m=WOOD(wd,'woodz');R=(lambda a,b,c,sa,sb,sc_,mt,**k:B(x+a,y+b,c,sa,sb,sc_,mt,**k)) if side=='b' else (lambda a,b,c,sa,sb,sc_,mt,**k:B(x+(b if side=='r' else -b),y+a,c,sb,sa,sc_,mt,**k))
    R(0,-.01,0,w,.02,h,m);R(-w/2,-d/2,0,.04,d,h,m);R(w/2,-d/2,0,.04,d,h,m)
    cols=['c74b43','e0a13c','2f8a8c','4a5fb0','7c4a86','d9d2bd','4f9a5b','e27a4c','31456f']
    for i in range(n+1):R(0,-d/2,i*(h-.04)/n,w,d,.04,m)
    for i in range(n):
        z=i*(h-.04)/n+.04;gap=(h-.04)/n-.05;c=-w/2+.05
        while c<w/2-.1:
            if kind=='books':
                t=r.uniform(.03,.065);hh=gap*r.uniform(.6,.92)
                if r.random()<.1:c+=.1;continue
                R(c+t/2,-d/2-.02,z,t*.94,d*.66,hh,M(r.choice(cols),.6),bev=.004)
            elif kind=='goods':
                t=r.uniform(.12,.2);cc=r.choice(cols);hh=gap*r.uniform(.5,.85);k=r.random()
                if c+t>w/2-.04:break
                for j in range(r.randint(2,4)):
                    if c+t>w/2-.04:break
                    if k<.6:R(c+t/2,-d/2-.02,z,t*.92,d*.7,hh,M(cc,.5));R(c+t/2,-d*.85-.03,z+hh*.3,t*.6,.012,hh*.35,M('fff1d0',.6),bev=0)
                    else:C(x+(c+t/2),y-d/2-.04,z,t*.42,hh*.8,M(cc,.35))
                    c+=t
                continue
            elif kind=='bread':
                t=.24;E(x+c+t/2,y-d/2-.03,z+.075,.115,.13,.085,M(r.choice(['d88f42','c47430','e6ab5c']),.7,'noise',5,'8f4a1f'))
            elif kind=='jars':
                t=.17;cc=r.choice(cols);C(x+c+t/2,y-d/2-.03,z,.055,.16,M(cc,.3));C(x+c+t/2,y-d/2-.03,z+.16,.05,.03,M('d9b06a',.4))
            c+=t
def lamp(x,y,z,on=True,shade='ffd28a',e=22):
    C(x,y,z,.09,.02,M('7a4a3a',.4));C(x,y,z,.018,.26,M('c9925a',.4));C(x,y,z+.2,.15,.18,M(shade,.8,emit=2.2 if on else 0),r2=.1)
    if on:light('POINT',(x,y,z+.44),'ffb765',e,.08)
def plant(x,y,z=0,s=1,pot='c8663f',seed=0):
    r=random.Random(seed);C(x,y,z,.12*s,.24*s,M(pot,.7),r2=.17*s)
    for i in range(13):
        a=r.uniform(0,2*pi);l=r.uniform(.3,.62)*s;q=r.uniform(.12,.34)*s
        tube([(x,y,z+.2*s),(x+cos(a)*q*.45,y+sin(a)*q*.45,z+.2*s+l*.8),(x+cos(a)*q,y+sin(a)*q,z+.2*s+l)],.006*s,M('3d7d4c'))
        E(x+cos(a)*q,y+sin(a)*q,z+.2*s+l,.05*s,.05*s,.12*s,M(r.choice(['4f9a5b','6cb35f','2f7a5a']),.6),rot=(sin(a)*.6,cos(a)*.6,0))
def chair(x,y,rot=0,wd='a8623a',seat=.46):
    m=WOOD(wd,'woodz');c,s=cos(rot),sin(rot);P=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    B(x,y,seat-.05,.42,.42,.05,m,rot=(0,0,rot))
    for a in(-1,1):
        for b in(-1,1):p=P(a*.17,b*.17);C(*p,0,.02,seat,m,n=12)
        p=P(a*.17,.19);C(*p,seat,.02,.5,m,n=12)
    for z in(.18,.36):p=P(0,.19);B(*p,seat+z,.36,.025,.09,m,rot=(0,0,rot))
def armchair(x,y,rot=0,col='b0563f'):
    m=M(col,.95,'noise',3,amt=.1);c,s=cos(rot),sin(rot);P=lambda a,b:(x+a*c-b*s,y+a*s+b*c);R=(0,0,rot)
    B(x,y,.12,.86,.8,.3,m,rot=R,bev=.08);p=P(0,.33);B(*p,.3,.86,.24,.82,m,rot=R,bev=.11)
    for a in(-1,1):p=P(a*.42,-.02);B(*p,.12,.2,.82,.52,m,rot=R,bev=.09)
    p=P(0,-.06);B(*p,.4,.62,.62,.13,M(col,.95,amt=.02),rot=R,bev=.06)
def whale(x,y,z,s,mat,belly,rot=0,eye=True):
    """toy-like whale, faces +x"""
    bm=bmesh.new();rings=[];n=20;prof=[(-1.0,.02,.12),(-.86,.05,.13),(-.6,.13,.1),(-.3,.25,.05),(0,.34,0),(.3,.39,-.01),(.58,.36,-.01),(.8,.26,-.01),(.93,.12,-.02),(.97,.01,-.02)]
    for px,r,dz in prof:rings.append([bm.verts.new((px,cos(a*2*pi/n)*r*.86,dz+sin(a*2*pi/n)*r)) for a in range(n)])
    for a,b in zip(rings,rings[1:]):
        for i in range(n):bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(rings[0]);bm.faces.new(rings[-1]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.scale(bm,vec=(s,s,s),verts=bm.verts)
    o=[obj(bm,mat,(0,0,0),smooth=True,sub=1)]
    o.append(E(.36*s,0,-.1*s,.54*s,.3*s,.29*s,belly))
    for q in(-1,1):o.append(E(-1.06*s,q*.2*s,.2*s,.13*s,.24*s,.035*s,mat,rot=(q*.35,-.5,-q*.6)));o.append(E(.15*s,q*.36*s,-.2*s,.2*s,.13*s,.035*s,mat,rot=(q*-.6,.2,q*.7)))
    if eye:
        for q in(-1,1):o.append(E(.66*s,q*.275*s,.09*s,.035*s,.03*s,.045*s,M('20143a',.3)))
        for q in(-1,1):o.append(tube([(.9*s,q*.14*s,-.07*s),(.72*s,q*.285*s,-.12*s),(.52*s,q*.325*s,-.03*s)],.012*s,M('20143a',.4)))
    T=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z');bpy.context.view_layer.update()
    for k in o:k.matrix_world=T@k.matrix_world
def tree(x,y,s=1,col=('6fb04a','3f8a4c','a8c95a'),seed=0):
    r=random.Random(seed);C(x,y,0,.13*s,1.5*s,M('7a4c36',.9,'noise',4),r2=.09*s)
    for i in range(11):a=r.uniform(0,6.28);q=r.uniform(0,.62)*s;E(x+cos(a)*q,y+sin(a)*q,(1.75+r.uniform(-.25,.85))*s,.5*s,.5*s,.44*s,M(r.choice(col),.9,'noise',3))
def reddoor(x,y,z,w,h,opened=0,mat='c8322f',side='b'):
    d=M(mat,.45,'woodz',1.4,'8e1d25');f=M('6d4530',.7,'woodz')
    B(x-w/2-.03,y,z,.06,.1,h+.06,f);B(x+w/2+.03,y,z,.06,.1,h+.06,f);B(x,y,z+h,w+.12,.1,.06,f)
    if opened:
        B(x,y+.5,z,w*2,.02,h*1.3,M('3a2438'));a=opened;hx=x-w/2;B(hx-sin(a)*0+cos(a)*w/2,y-.05-sin(a)*w/2,z,w,.03,h,d,rot=(0,0,-a));
    else:
        B(x,y-.01,z,w,.05,h,d);
        for zz in(.18,.72):B(x-w*.32,y-.045,z+h*zz,w*.3,.015,h*.05,M('d9a441',.3,metal=.8))
        C(x+w*.3,y-.06,z+h*.45,.02+w*.03,.03,M('f0c04c',.25,metal=.9),rot=(pi/2,0,0));E(x+w*.3,y-.055,z+h*.36,w*.022,.01,h*.02,M('120a18'))
# ---------------------------------------------------------------- sets -> dict cam:(loc,target,lens)
SETS={}
def reg(f):SETS[f.__name__]=f;return f
def bedroom(v):
    n=v=='night';old=v=='old'
    wall=M('4b5fa8' if not old else '6f8f78',.9,'dots',1.6,'8fa6e0' if not old else '93b094')
    room(-3,3,-1.7,3.6,2.8,wall,WOOD('a8693f'),[('b',-.55,.95,1.35,1.35)],dado=M('e8d6c4' if not old else 'd8c3a0',.6,'stripe',4,'ddc7b4' if not old else 'cbb48e'),trim='f6ead8')
    curtain(-1.62,3.42,.55,.42,1.95,'3a55b5' if not old else 'b5653f');curtain(.52,3.42,.55,-.42,1.95,'3a55b5' if not old else 'b5653f',side=1);tube([(-1.85,3.4,2.5),(.75,3.4,2.5)],.018,M('d9a441',.3))
    crib(1.55,2.35);mobile(1.55,2.35,1.72,2.8)
    C(.1,1.1,0,1.25,.015,M('e9a46a' if not old else '9c4a45',.98));C(.1,1.1,0,1.05,.02,M('f3d3a0' if not old else 'd9a066',.98));C(.1,1.1,0,.55,.025,M('d86c5a' if not old else '9c4a45',.98))
    clock(2.55,3.6,1.95,.24)
    if not old:
        w=WOOD('8f5a3a');B(-2.3,1.55,0,1.1,2.1,.28,w);B(-2.3,2.58,0,1.12,.08,.95,w);B(-2.3,1.5,.28,1.02,1.98,.2,M('f5efe4',.9),bev=.06);B(-2.3,1.2,.4,1.08,1.42,.13,M('2f8f93',.95,'stripey',1.6,'f2c25b'),bev=.06);E(-2.3,2.28,.55,.4,.2,.1,M('fff6ea',.95))
        B(-1.45,2.9,0,.46,.42,.5,WOOD('8f5a3a'));lamp(-1.45,2.9,.5,True,e=16 if n else 3)
        shelf(-2.98+.0,-.35,1.3,1.9,4,side='l',seed=4);B(2.62,.75,0,.6,1.1,.55,M('e57a56',.6,'wood',1,'c95d3f'));E(2.55,.95,.72,.13,.13,.17,M('c58a55',.95));E(2.55,.95,.93,.11,.11,.11,M('c58a55',.95))
        for q in(-1,1):E(2.55,.95+q*.085,1.02,.04,.04,.04,M('c58a55',.95))
        frame(-2.2,3.6,1.45,.62,.5,'ffd76a','3c6fbf');frame(1.35,3.6,1.72,.5,.42,'f6b0a0','6cb8a8');star(-2.6,3.58,2.3,.09,M('ffd76a',.5));star(.85,3.58,2.45,.07,M('ffd76a',.5));star(1.95,3.58,2.4,.1,M('ffd76a',.5))
        B(1.9,-1.62,0,.95,.06,2.1,M('f0e2cc',.5));E(1.55,-1.55,1,.035,.035,.035,M('d9a441',.3,metal=.8))
        E(-.6,.35,.13,.13,.13,.13,M('e0503f',.4));B(.95,.55,.02,.14,.14,.14,M('59a96a',.6),rot=(0,0,.4));B(1.12,.42,.02,.14,.14,.14,M('f2c14e',.6),rot=(0,0,-.3))
    else:
        armchair(.42,2.2,-.25,'2f7f82');shelf(-2.2,3.58,1.2,2.0,5,seed=9);B(-.6,3.35,0,1.2,.4,.55,WOOD('6d4232'));plant(-1.0,3.35,.55,.7,seed=3);frame(1.2,3.6,1.7,.5,.4,'e9c06f','9c6b4a');frame(1.85,3.6,1.62,.42,.52,'c9d8c0','5d7f9c');frame(2.98,1.4,1.4,.6,.75,'d99a6a','3d6690',side='r')
        B(2.6,3.2,0,.5,.5,.62,WOOD('6d4232'));lamp(2.6,3.2,.62,True,e=24);B(2.95,.2,0,.08,1.0,2.15,M('f6ead8',.5),bev=0);B(2.93,.2,0,.09,.84,2.05,M('ffcf87',.8,emit=1.5),bev=0);light('AREA',(2.8,.2,1.2),'ffbf73',30,.8,(0,.6,.6))
        E(-2.0,.4,.15,.2,.3,.15,M('d8b98a',.95))
    if v=='day':
        sky(DAY,'cfd2ff',.75);light('AREA',(-.5,4.6,2.3),'fff0cc',260,1.5,(0,1.2,0));light('SUN',(0,0,5),'ffe2a8',3.0,.05,(.9,-3.2,2.0));light('AREA',(0,-1.2,2.5),'ffe5d8',38,2.2,(0,2,.6))
    else:
        sky(NIGHT,'4a4fb5',.33,stars=60);light('AREA',(-.5,4.6,2.6),'8fa8ff',170,1.4,(.3,1.2,.2));light('AREA',(0,-1.2,2.6),'5a62d8' if n else 'c98a6a',22,2.4,(0,2,.5));light('POINT',(1.0,3.1,1.0),'ffb060',9 if n else 6,.2)
        E(-1.0,16,6.1,.75,.05,.75,M('fff6cf',.9,emit=3))
    return dict(wide=((-.35,-1.45,1.55),(.12,2.6,.95),23),crib=((1.2,.35,1.12),(1.6,2.6,.86),32),cribcu=((1.38,.95,1.12),(1.6,2.5,.93),40),bed=((.55,.35,1.3),(-2.2,2.0,.75),27),rev=((1.95,3.2,1.5),(-.9,-.6,.85),24),beside=((-.55,.15,1.2),(1.35,2.5,.8),27),clock=((2.2,2.35,1.85),(2.55,3.6,1.93),40),window=((-.3,1.0,1.35),(-.55,3.6,1.6),32),top=((1.2,1.5,2.6),(1.55,2.4,.4),26),chair=((.5,-.35,1.2),(.95,2.4,.88),29),low=((-.2,.2,.5),(1.5,2.5,.75),26),door=((.05,1.72,1.35),(2.9,.2,1.1),27))
@reg
def bed_night():return bedroom('night')
@reg
def bed_day():return bedroom('day')
@reg
def bed_old():return bedroom('old')
def kitch(v):
    d=v=='day';room(-3.2,3.2,-1.8,3.2,2.8,M('f2b968',.9,'dots',1.4,'f7cf90'),M('f6ead2',.45,'check',1.0,'4f9a96'),[('b',.35,1.25,1.5,1.05),('l',.3,1.1,1.0,1.1)],dado=None,trim='fff3df')
    g=M('3f8a7f',.5);t=M('f7e6cb',.4,'noise',6);
    for x in(-2.75,-2.05,-1.35,-.65,.05,.75):B(x,2.9,.08,.66,.58,.8,g);B(x,2.6,.2,.5,.02,.56,M('4c9c90',.5));E(x+.2,2.57,.7,.02,.02,.02,M('e5b04d',.3,metal=.8))
    B(-1.0,2.88,.88,4.2,.66,.06,t);B(1.62,2.85,0,.8,.66,.92,M('e9e4da',.35));B(1.62,2.5,.16,.6,.02,.42,M('2b2440',.2));
    for q in(-.2,.2):C(1.62+q,2.75,.92,.11,.02,M('2b2440',.5));C(1.62+q,2.95,.92,.09,.02,M('2b2440',.5))
    C(1.42,2.75,.94,.13,.16,M('d2473c',.35));B(2.72,2.8,0,.85,.75,1.95,M('e8643f',.35),bev=.09);B(2.4,2.4,.95,.04,.05,.5,M('e9e4da',.25,metal=.7));B(2.72,2.42,.72,.8,.02,.02,M('7f2f24'))
    B(-1.75,3.02,1.55,1.9,.36,.05,WOOD('a8623a'));
    for i,c in enumerate(['d2473c','f0c04c','3f6fae','e9e4da','d98a5a','59a96a']):C(-2.5+i*.3,3.0,1.6,.075,.17+.05*(i%2),M(c,.4))
    curtain(-.55,3.08,1.25,.3,1.15,'d2473c');curtain(1.25,3.08,1.25,-.3,1.15,'d2473c');plant(.95,2.95,.94,.55,seed=2)
    w=WOOD('b87445');C(.1,.75,.72,.98,.06,w,bev=.02);C(.1,.75,0,.09,.72,w);C(.1,.75,0,.42,.05,w);C(.1,.75,.78,.3,.012,M('fff0dc',.8))
    for i,(x,y) in enumerate([(-.35,.6),(.45,.35)]):C(x,y,.785,.15,.015,M('fffaf0',.3),r2=.17);C(x+.26,y+.13,.785,.045,.1,M(['3f6fae','d2473c'][i],.3))
    C(.1,.9,.79,.14,.08,M('59a0c8',.3),r2=.19)
    for q in range(4):E(.05+q*.05,.88+.05*(q%2),.88,.05,.05,.05,M(['d2473c','f0a03c','6cb35f','d2473c'][q],.5))
    chair(-1.15,.95,pi/2+.2);chair(1.25,.6,-pi/2-.1);chair(.1,1.95,0)
    # high chair
    m=WOOD('f1dcc0','woodz')
    for a in(-1,1):
        for b in(-1,1):tube([(1.55+a*.27,1.45+b*.25,0),(1.55+a*.17,1.45+b*.17,.62)],.02,m)
    B(1.55,1.45,.6,.42,.4,.05,m);B(1.55,1.64,.62,.4,.04,.42,M('f0a0a8',.8),bev=.02);B(1.42,1.2,.82,.5,.24,.03,m)
    C(.1,.75,1.9,.3,.24,M('d2473c',.4),r2=.08);tube([(.1,.75,2.8),(.1,.75,2.1)],.01,M('33214a'));E(.1,.75,1.93,.08,.08,.08,M('ffe5a8',emit=6))
    B(3.17,.35,0,.06,1.0,2.15,M('fff3df',.5));B(3.12,.35,0,.04,.86,2.05,M('2f6f8a',.45,'woodz',1,'255a72'));E(3.07,.0,1.0,.04,.04,.04,M('e5b04d',.3,metal=.8));frame(-3.18,1.9,1.35,.55,.7,'ffe0a0','d86c5a',side='l');shelf(-3.18,-.9,1.1,1.9,4,side='l',seed=7)
    light('POINT',(.1,.75,1.72),'ffc47a',22 if d else 75,.12)
    if d:sky(DAY,'dcd6ff',.8);light('AREA',(.35,4.4,2.4),'fff2cc',260,1.6,(.2,.5,.4));light('AREA',(-4.4,.3,2.2),'fff0cc',150,1.2,(.2,.6,.4));light('AREA',(0,-1.4,2.5),'ffe6d5',45,2.4,(0,1.6,.6));light('SUN',(0,0,5),'ffe2a8',3,.04,(1.3,-2.6,-2.1))
    else:sky(DUSK if v=='eve' else NIGHT,'6a55b0',.35);light('AREA',(.35,4.4,2.4),'a070d8',90,1.6,(.2,.5,.4));light('AREA',(0,-1.4,2.5),'b06a8a',22,2.4,(0,1.6,.6))
    return dict(wide=((-.1,-1.6,1.6),(.1,2.0,.95),23),table=((.1,-1.15,1.25),(.1,1.6,1.0),30),mum=((-.3,-.2,1.45),(-.75,2.7,1.2),30),noah=((1.35,-.2,1.2),(-1.2,1.5,.92),30),high=((.35,-.2,1.15),(1.62,1.8,.95),36),floor=((-2.1,.75,.42),(-.95,2.5,.12),26),door=((-.9,.1,1.45),(3.1,.5,1.15),27),case=((.1,-.35,1.55),(.1,.95,.8),30))
@reg
def kit_day():return kitch('day')
@reg
def kit_eve():return kitch('eve')
def streetset(v):
    rng=random.Random(5);nt=v=='night'
    B(0,2,-.12,60,7,.1,M('5e5a78' if not nt else '4b4a70',.9,'noise',2),bev=0);B(0,7.4,-.1,60,3.8,.22,M('cdb9a6',.85,'cobble',2.2,'b9a391'),bev=.03);B(0,-3.2,-.1,60,3.4,.22,M('cdb9a6',.85,'cobble',2.2,'b9a391'),bev=.03)
    for i in range(-9,10):B(i*2.4,2,-.018,1.2,.13,.004,M('f3ecd9'),bev=0)
    cols=['d9674f','f0b45e','e9ddc6','6fa9b5','e2907a','8ea96b','f2cf83','c77a9a'];x=-19
    for i in range(9):
        w=[4.4,3.9,4.6,4.2,4.4,4.0,4.6,4.0,4.4][i];h=[6.4,5.4,7.0,5.8,6.2,7.2,5.6,6.6,6.0][i];cx=x+w/2;c=cols[i%8]
        B(cx,11.3,0,w-.04,4,h,M(c,.9,'brick' if i%3==0 else 'noise',1.2,amt=.12),bev=.02);B(cx,9.25,h-.1,w+.1,.3,.2,M('f3e3cf'));B(cx,11.3,h,w+.2,4.4,.12,M('7b3b45'))
        for fz in range(2):
            for k in range(3):
                wx=cx-w/2+w*(k+.5)/3;z=3.35+fz*1.75
                if z+1.2>h:continue
                lit=nt and rng.random()<.55;B(wx,9.28,z,.78,.1,1.2,M('fff2dc'));B(wx,9.24,z+.07,.64,.08,1.06,M('ffc766',emit=2.4) if lit else M('7fb6cf' if not nt else '333a78',.15));B(wx,9.2,z+.07,.03,.06,1.06,M('fff2dc'));B(wx,9.14,z-.08,.92,.24,.08,M('fff2dc'))
                if rng.random()<.5:
                    for q in range(5):E(wx-.32+q*.16,9.08,z+.06,.1,.09,.1,M(rng.choice(['e85a5a','f7b7c6','f4d04e','5aa457']),.8))
        sc_=M(['2f6f6a','7b3b45','2f4f8a','a8462f','4a7a4a','6a3f7a'][i%6],.6);B(cx,9.22,0,w-.3,.12,2.85,sc_);gl=M('ffd58e',.2,emit=.9 if nt else .35) ;B(cx-.55,9.14,.7,w-1.7,.06,1.55,gl);B(cx+w/2-.75,9.14,.05,.8,.08,2.2,M('f3e3cf',.5));B(cx+w/2-.75,9.09,.9,.56,.05,1.15,gl)
        n=9
        for k in range(n):B(cx-w/2+.2+(w-.4)*(k+.5)/n,8.78,2.55,(w-.4)/n*.99,1.0,.05,M('fff2dc' if k%2 else ['d2473c','2f8a8c','e09a3a'][i%3],.9),rot=(.42,0,0),bev=0)
        for k in range(7):
            if i==4:E(cx-1.45+k*.32,8.98,.85+.5*(k%2),.14,.12,.09,M('d88f42',.7,'noise',5,'8f4a1f'))
            else:B(cx-1.4+k*.3,8.98,.75,.18,.14,.2+.1*(k%3),M(cols[(i+k)%8]))
        x+=w
    for i,tx in enumerate([-11,-5.6,5.2,11.5]):tree(tx,6.3,1.35,seed=i);C(tx,6.3,.1,.55,.03,M('5a4038'))
    for lx in(-8.2,2.2,8.6):
        C(lx,5.85,.1,.06,3.0,M('2c2a4a',.4));E(lx,5.85,3.25,.17,.17,.21,M('ffe2a0',emit=7 if nt else .4))
        if nt:light('POINT',(lx,5.6,3.0),'ffb765',160,.15)
    # bus stop
    m=M('2f6f8a',.4)
    for a in(-3.1,-.7):C(a,6.9,.1,.045,2.3,m);C(a,6.0,.1,.045,2.3,m)
    B(-1.9,6.45,2.38,2.8,1.25,.09,m);B(-1.9,6.95,.5,2.4,.03,1.7,M('a9dbe6',.1));B(-1.9,6.7,.5,1.9,.36,.07,WOOD('b87445'))
    for a in(-2.6,-1.2):C(a,6.7,.1,.035,.42,m)
    plant(.2,8.7,.1,1.2,seed=4);plant(1.0,8.75,.1,1.0,seed=6)
    if nt:sky(NIGHT,'4a4fb5',.55,stars=90);light('SUN',(0,0,5),'8fa0ff',.9,.1,(1.2,3,-2.4));
    else:
        sky(DAY if v=='day' else GOLD,'d8d4ff' if v=='day' else 'e8b0c0',.9);light('SUN',(0,0,8),'ffe0a6' if v=='day' else 'ffb070',4.2,.03,(1.6,2.6,-2.6))
    return dict(wide=((-1.5,-3.9,2.1),(-.6,9,2.0),24),stop=((-1.6,2.6,1.35),(-1.95,7,1.2),30),stopcu=((-.6,4.4,1.3),(-2.1,6.8,1.15),36),bakery=((.9,4.2,1.5),(1.2,9.2,1.65),28),shop=((-7.0,4.6,1.45),(-7.4,9.2,1.55),25),high=((-9,-2.5,6.5),(0,9,1.2),24),crowd=((3.4,2.2,1.7),(-2.5,9.2,1.3),24))
@reg
def st_day():return streetset('day')
@reg
def st_night():return streetset('night')
@reg
def bakery():
    room(-3.2,3.2,-1.8,3.0,2.8,M('f0c48a',.9,'noise',1.5,'e3ad70'),M('b5623f',.7,'check',1.1,'d98a5a'),[('l',.3,1.0,1.3,1.2)],trim='7a4632')
    shelf(-1.75,2.98,2.3,2.0,4,wd='7a4632',kind='bread',d=.42)
    br=M('a8503f',.9,'brick',1,'8a3a33');B(1.2,2.6,0,2.4,.85,2.8,br,bev=.02);B(1.2,2.15,.85,1.1,.06,.7,M('3a2030'));B(1.2,2.13,.9,.95,.04,.55,M('ff7a22',emit=2.6));B(1.2,2.05,.72,1.4,.3,.1,M('d8b8a0',.8));light('POINT',(1.2,1.85,1.15),'ff8a3a',45,.15)
    B(.0,.95,.82,2.5,.95,.09,WOOD('c98a55'));
    for a in(-1.1,1.1):
        for b in(.6,1.3):B(a,b,0,.12,.12,.82,WOOD('a8623a','woodz'))
    for i in range(5):E(-.95+i*.24,1.12+.08*(i%2),.97,.14,.11,.08,M('d88f42',.7,'noise',5,'8f4a1f'))
    C(.75,1.1,.91,.16,.16,M('5aa0b8',.35),r2=.2);tube([(.35,.8,.95),(.75,.68,.95)],.035,WOOD('e0b07a'));C(.5,.75,.911,.42,.004,M('fff8ec'))
    for i,(x,y) in enumerate([(-2.6,.75),(-2.3,1.3),(2.6,.9)]):E(x,y,.32,.36,.3,.34,M('e6d3b0',.95,'noise',3));E(x,y,.66,.17,.15,.09,M('e6d3b0',.95));tube([(x-.13,y-.14,.61),(x,y-.2,.62),(x+.13,y-.14,.61)],.014,M('a8623a'))
    for i in range(4):C(-.3+i*.0+2.55,2.4,0,.0001,.0001,br)
    tube([(-.6,.95,2.8),(-.6,.95,2.2)],.01,M('33214a'));C(-.6,.95,1.98,.26,.22,M('3f6f5a',.4),r2=.07);E(-.6,.95,2.0,.07,.07,.07,M('ffe5a8',emit=8));light('POINT',(-.6,.95,1.85),'ffc47a',50,.1)
    sky(DAY,'d8c0e0',.55);light('AREA',(-4.3,.4,2.3),'fff0cc',240,1.4,(.4,.9,.5));light('AREA',(0,-1.4,2.5),'ffd8c0',40,2.4,(0,1.6,.6))
    return dict(wide=((0,-1.55,1.55),(0,2.2,1.05),23),sack=((-1.55,-.35,1.0),(-2.55,1.3,.85),32),table=((.6,-.9,1.35),(.1,2.0,1.1),30),oven=((.1,-.1,.75),(1.1,2.5,.75),27))
@reg
def bus():
    f=M('8a90a8',.8);B(0,3,-.1,2.7,9,.1,f,bev=0);B(0,3,2.3,2.7,9,.1,M('efe6d6'),bev=0)
    y=M('eaa53a',.45)
    for s in(-1,1):
        B(s*1.36,3,0,.1,9,.95,y);B(s*1.36,3,1.85,.1,9,.45,y)
        for i in range(6):B(s*1.36,-1.3+i*1.7,.95,.1,.14,.9,y)
        tube([(s*.42,-1,2.05),(s*.42,3,2.05),(s*.42,6.2,2.05)],.02,M('e9e4da',.2,metal=.8))
        for i in range(4):
            yy=.5+i*1.25;B(s*.86,yy,.38,.84,.5,.12,M('3b62b0',.9,'dots',5,'5f86d6'),bev=.04);B(s*.86,yy+.26,.42,.84,.12,.72,M('3b62b0',.9,'dots',5,'5f86d6'),bev=.05);B(s*.86,yy,0,.5,.3,.38,M('4a4e68'))
        for i in range(3):tube([(s*.42,1+i*1.7,2.05),(s*.42,1+i*1.7,1.86)],.008,M('33214a'));
    B(0,6.9,0,2.8,.1,.95,y);B(0,6.9,1.95,2.8,.1,.4,y);B(-1.0,5.9,.0,.75,.12,1.15,M('4a4e68'));C(-.62,6.35,.95,.24,.03,M('2b2440',.4),rot=(-.9,0,0));B(-.62,6.65,.0,1.3,.4,.95,M('3a3d58'));C(.42,4.6,0,.022,2.1,M('f0c04c',.3))
    B(0,30,-1,60,1,8.2,M('8ec07a',.9,'noise',.3,'d9c98a'),bev=0)
    for i in range(6):B(-9+i*3.4,18+2*(i%2),-1,2.6,2,3.5+i%3,M(['d9674f','f0b45e','e9ddc6'][i%3],.9))
    sky(DAY,'dcd8ff',.9);light('SUN',(0,0,8),'ffe0a6',3.6,.03,(-2.4,-1.2,-1.8));light('AREA',(0,1,2.2),'fff0e0',45,1.6,(0,3,0));light('AREA',(0,6.3,2.2),'fff4e0',30,1,(0,4,.5))
    return dict(front=((.1,.7,1.45),(-.1,6.5,1.15),25),seat=((-.35,3.0,1.25),(.95,5.6,1.0),30))
@reg
def market():
    B(0,3,-.1,9,12,.1,M('f2ead8',.3,'check',1,'e3d5bd'),bev=0);B(0,8.6,0,9,.1,3.4,M('f7d98a'),bev=0)
    for j in range(3):
        for s in(-1,1):
            o0=len(sc.collection.objects);w=2.4
            r=random.Random(j*7+s);y0=.6+j*2.6
            for i in range(4):B(s*1.75,y0,.12+i*.5,.45,w,.035,M('f4f4f0',.4))
            B(s*2.0,y0,0,.05,w,2.15,M('3f8a7f',.5))
            for i in range(4):
                c=y0-w/2+.08
                while c<y0+w/2-.22:
                    t=r.uniform(.13,.2);cc=r.choice(['d2473c','f0b03c','2f8a8c','4a5fb0','e27a4c','59a96a','c95a8a','f5e6c8']);hh=r.uniform(.24,.4);k=r.random()
                    for q in range(r.randint(2,4)):
                        if c+t>y0+w/2:break
                        if k<.6:B(s*1.72,c+t/2,.155+i*.5,.3,t*.9,hh,M(cc,.5));B(s*(1.72-.155),c+t/2,.155+i*.5+hh*.3,.01,t*.6,hh*.35,M('fff1d0'),bev=0)
                        else:C(s*1.68,c+t/2,.155+i*.5,t*.42,hh*.85,M(cc,.3),n=20)
                        c+=t
    shelf(0,8.5,3.0,2.1,4,kind='goods',seed=3,wd='3f8a7f')
    # trolley
    m=M('dfe3ea',.2,metal=.8);x,y=.1,2.35
    for z in(.5,.62,.74,.86):tube([(x-.3,y-.42,z),(x+.3,y-.42,z),(x+.3,y+.42,z),(x-.3,y+.42,z)],.009,m,cyc=True)
    for a in(-1,1):
        for b in(-1,1):C(x+a*.26,y+b*.36,.08,.012,.42,m);C(x+a*.26,y+b*.36,0,.05,.04,M('2b2440'),rot=(0,pi/2,0))
    B(x,y,.46,.56,.8,.02,m);tube([(x-.3,y-.46,.98),(x+.3,y-.46,.98)],.022,M('d2473c',.4));
    for i,c in enumerate(['d2473c','f0b03c','59a96a']):B(x-.16+i*.16,y+.2,.48,.14,.2,.3,M(c,.5))
    for i in range(3):B(0,1+i*2.8,3.1,.5,1.6,.05,M('ffffff',emit=5),bev=0);light('AREA',(0,1+i*2.8,3.05),'fff3dd',70,1.2,(0,1+i*2.8,0))
    sky(DAY,'e6e0ff',.6);light('AREA',(0,-.5,2.6),'ffe8d8',35,1.5,(0,3,.8))
    return dict(front=((.05,.35,1.3),(.1,4,.95),30))
@reg
def park():
    B(0,10,-.1,60,34,.1,M('7fbf55',.95,'noise',.8,'5fa04a'),bev=0);tube([(-14,3.4,0),(-4,4.2,0),(3,3.2,0),(14,5.0,0)],.0,M('e2c79a'))
    for i in range(46):x=-14+i*.62;E(x,3.8+.9*sin(x*.32),-.02,.62,.72,.05,M('e6cfa4',.95,'noise',3))
    for i,(x,y) in enumerate([(-6,8),(-3.4,11),(3.7,8.4),(6.6,10.5),(0,14),(-9,13),(9.5,14.5),(12,9)]):tree(x,y,1.7+.3*(i%3),seed=i,col=('8cc152','5aa457','f0b04a') if i%3==0 else ('6fb04a','3f8a4c','a8c95a'))
    w=WOOD('b5623f');
    for i in range(3):B(-1.6,5.0+i*.15,.45,1.9,.12,.05,w)
    for i in range(3):B(-1.6,5.42,.6+i*.16,1.9,.05,.12,w)
    for a in(-2.35,-.85):B(a,5.15,0,.07,.5,.46,M('2c2a4a'));B(a,5.45,.4,.06,.07,.65,M('2c2a4a'))
    r=random.Random(1)
    for i in range(130):x=r.uniform(-9,9);y=r.uniform(1.5,12);E(x,y,.05,.05,.05,.06,M(r.choice(['fff6ea','f7b7c6','f4d04e','e85a5a']),.8))
    for i in range(9):B(-18+i*4.5,24,0,3.4,2,3+1.6*(i%3),M(['d9674f','f0b45e','e9ddc6','6fa9b5'][i%4]))
    # twin pram
    m=M('3b62b0',.8);x,y=.75,4.1
    for q in(-.36,.36):
        bm=E(x+q,y,.62,.34,.42,.24,m);C(x+q-.22,y-.2,.02,.0001,.0001,m)
    for a in(-.62,0,.62):
        for b in(-.32,.32):C(x+a,y+b-.02,.0+.12,.14,.05,M('2b2440',.6),rot=(0,pi/2,0))
    tube([(x-.65,y+.45,.7),(x-.65,y+.75,1.02),(x+.65,y+.75,1.02),(x+.65,y+.45,.7)],.02,M('2b2440'))
    sky(DAY,'d8d8ff',.95);light('SUN',(0,0,8),'ffe4b0',4.2,.03,(1.8,2.2,-2.4))
    return dict(wide=((-.3,-1.2,1.6),(-.1,8,1.2),25),pram=((.75,1.9,1.35),(.75,4.6,.85),36))
@reg
def lab():
    room(-3.4,3.4,-1.8,3.2,2.9,M('9fd0cf',.8,'noise',1,'8cc2c4'),M('dfe6e4',.35,'check',1.1,'b9d2d2'),[],trim='f3fbf8')
    for i in range(3):
        x=-2.2+i*2.2;B(x,3.0,1.35,1.5,.12,.95,M('33305a',.4),bev=.04);B(x,2.93,1.42,1.36,.02,.81,M(['3fd0b0','f0b03c','e8708a'][i],emit=.9))
        pts=[(x-.6+k*.06,2.9,1.82+.24*sin(k*1.7+i)*sin(k*.45)) for k in range(21)];tube(pts,.014,M('fffbe8',emit=4))
    B(0,2.85,.0,6.4,.6,.85,M('e9f2f0',.4));B(0,2.85,.85,6.5,.68,.05,M('5a88a0',.3))
    for i,c in enumerate(['e8708a','f0b03c','59a96a','4a5fb0','e8708a']):C(-2.6+i*.32,2.8,.9,.05,.24,M(c,.15),r2=.035)
    B(1.9,2.8,.9,.7,.4,.3,M('f3e3cf',.5))
    for i in range(4):E(1.68+i*.15,2.58,1.05,.03,.03,.03,M(['ff5a4a','ffd04a','5aff8a','5ab0ff'][i],emit=4))
    B(0,1.25,0,3.6,.7,.5,M('f6fbfa',.5),bev=.04);B(0,1.25,.5,3.7,.8,.06,M('f0b03c',.5))
    sky(DAY,'c8e0ff',.5);light('AREA',(-1.5,.6,2.8),'fffaf0',120,1.4,(-1.5,.9,0));light('AREA',(1.5,.6,2.8),'fffaf0',120,1.4,(1.5,.9,0));light('AREA',(0,-1.4,2.3),'ffe8e0',35,2,(0,2,.8))
    return dict(front=((0,-1.3,1.35),(0,2.2,1.1),25))
@reg
def clinic():
    room(-3.0,3.0,-1.8,3.0,2.8,M('a6d8cc',.85,'noise',1,'94cabf'),M('eef0e6',.4,'check',1.0,'c3dcd4'),[('b',-.7,1.0,1.5,1.3)],dado=M('f6f3e6',.6),trim='fffaf0')
    curtain(-1.75,2.85,.9,.28,1.6,'f5a58a');curtain(.35,2.85,.9,-.28,1.6,'f5a58a')
    B(1.55,2.35,0,1.7,.75,.6,M('f6f3e6',.5));B(1.55,2.35,.6,1.75,.8,.14,M('3f9a96',.8),bev=.05);E(2.15,2.35,.8,.22,.28,.08,M('fffaf0',.9))
    B(-2.5,2.5,0,.8,.7,1.0,M('f6f3e6',.5));
    for i in range(4):C(-2.75+i*.17,2.45,1.0,.055,.16,M(['e8708a','f0b03c','fffaf0','59a96a'][i],.3))
    B(2.2,2.97,1.5,.9,.05,.75,M('fffaf0',.5));E(2.0,2.93,1.95,.14,.02,.14,M('ffcf6a'));E(2.42,2.93,1.8,.12,.02,.12,M('f08a8a'))
    plant(-1.75,2.6,0,1.25,seed=8);tree(-2.4,6.5,1.2,seed=2);tree(.8,7.5,1.2,seed=5)
    sky(DAY,'d6e8ff',.75);light('AREA',(-.7,4.2,2.5),'fff4d4',260,1.6,(.3,.8,.5));light('AREA',(0,-1.4,2.5),'ffeee0',55,2.4,(0,1.6,.8));light('SUN',(0,0,5),'ffe8b8',2.6,.04,(1.0,-2.6,-1.8))
    return dict(wide=((0,-1.55,1.5),(.1,2.4,1.0),24),table=((.5,-.2,1.3),(1.5,2.6,1.05),32),window=((.4,.2,1.4),(-.8,3,1.45),30))
def nanroom(v):
    room(-3.3,3.3,-1.8,3.3,2.8,M('d8899a' if 0 else 'c8788c',.9,'dots',1.3,'dc95a5'),WOOD('8a5238'),[('b',-.95,.75,2.3,1.6)],dado=M('f0dcc8',.6,'stripe',4,'e5cdb6'),trim='fff0e0')
    curtain(-2.45,3.12,.35,.5,2.2,'f3dcae');curtain(.55,3.12,.35,-.5,2.2,'f3dcae');tube([(-2.6,3.1,2.58),(.7,3.1,2.58)],.02,M('d9a441',.3))
    w=WOOD('7d4630');B(2.0,3.0,0,1.9,.55,1.28,w,bev=.03)
    for r_ in range(4):
        for c_ in range(3):
            out=.16 if (r_,c_) in((1,0),(3,2)) else 0;x=1.38+c_*.62;z=.08+r_*.3;B(x,2.72-out/2,z,.57,.03+out,.26,WOOD('96583c'));C(x,2.69-out,z+.12,.022,.03,M('e5b04d',.3,metal=.8),rot=(pi/2,0,0))
    frame(1.5,3.08,1.3,.34,.42,'f3cf9a','5a88a0');frame(1.95,3.08,1.3,.28,.34,'d99a8a','f0dcc8');lamp(2.6,3.0,1.28,True,'ffd9a0',14);frame(2.0,3.3,1.95,.8,.55,'fff0c8','3f7fae')
    armchair(-1.0,1.45,-.35,'8a5aa0');C(-.1,1.35,0,.26,.55,WOOD('96583c'));C(-.1,1.35,.55,.3,.03,WOOD('96583c'));C(-.14,1.3,.58,.05,.07,M('fffaf0',.3));C(-.14,1.3,.58,.09,.01,M('fffaf0',.3))
    C(-.3,1.0,0,1.35,.015,M('5a6fa8',.98));C(-.3,1.0,0,1.15,.02,M('e9cfa8',.98));clock(-2.85,3.3,1.9,.2,2,20,'7d4630');plant(-2.95,2.6,0,1.3,seed=11);shelf(-3.28,-.2,1.2,2.0,4,side='l',seed=12)
    B(3.27,.3,0,.06,1.05,2.15,M('fff0e0',.5));B(3.22,.3,0,.04,.9,2.05,M('6d3a2c',.5,'woodz'))
    B(0,40,-9,200,60,.1,M('3f8fbf',.25,'water',.5,'8fd0e0'),bev=0);C(-9,34,-9,1.0,9.5,M('fff4e6'),r2=.65);C(-9,34,.4,.9,1.1,M('d2473c'),r2=.2);C(-9,34,-5,.97,1.8,M('d2473c'),r2=.88)
    sky(DAY if v=='day' else DUSK,'dcd0ff',.75 if v=='day' else .5);light('AREA',(-.95,4.6,2.4),'fff0d0' if v=='day' else 'ff9a6a',300,2.2,(0,.8,.3));light('AREA',(0,-1.4,2.5),'ffe0d8',45,2.4,(0,1.6,.7));light('SUN',(0,0,5),'ffe6b4',2.6,.04,(.9,-2.6,-1.5))
    return dict(wide=((.1,-1.55,1.55),(.1,2.6,1.0),23),chair=((-.35,-.55,1.15),(-1.0,2.3,.95),30),drawers=((.9,-.1,1.35),(1.9,2.9,1.0),29),window=((-.5,.6,1.45),(-1.0,3.3,1.45),28),door=((-.6,1.2,1.4),(3.2,.4,1.15),27),rev=((.9,2.6,1.4),(-1.2,.6,.95),27))
@reg
def nan_day():return nanroom('day')
@reg
def cliff():
    B(0,60,-7,240,160,.1,M('3a86b8',.2,'water',.25,'8fd0e0'),bev=0)
    r=random.Random(2)
    for i in range(26):E(3+i*.75-6,9+1.2*sin(i*.7)+abs(i-10)*.05,-3.4+r.uniform(-.4,.2),1.6,1.8,3.6,M('b08a78',.95,'noise',1,'7d5f68'))
    E(6,12,-3.0,13,8,3.35,M('7fbf55',.95,'noise',1,'5fa04a'))
    B(6.2,11.6,0.0,4,3,2.6,M('fff4e6',.9,'noise',1,'f0dfca'));prism([(-2.4,0),(2.4,0),(0,1.7)],0,3.6,M('d2573f',.8),loc=(6.2,11.6,2.6));B(7.5,11.9,3.2,.5,.5,1.5,M('b5623f',.9,'brick'))
    for x in(4.9,7.4):B(x,10.08,1.0,.75,.08,.85,M('fff'+'2dc'));B(x,10.05,1.07,.62,.06,.72,M('ffd98a',emit=1.2))
    B(6.15,10.08,0,.72,.08,1.75,M('2f6f8a'));
    for i in range(12):B(3.2+i*.55,8.9,.12,.09,.05,.55,M('fff4e6'))
    B(6.2,8.9,.42,6.6,.04,.06,M('fff4e6'));C(-14,40,-7,2.6,14,M('fff4e6'),r2=1.7);C(-14,40,7,2.2,2.4,M('d2473c'),r2=.3);C(-14,40,-1.5,2.35,3,M('d2473c'),r2=2.15)
    for i in range(40):x=r.uniform(0,12);y=r.uniform(7,9.8);E(x,y,.12+.02*r.random(),.07,.07,.09,M(r.choice(['fff6ea','f7b7c6','f4d04e','e85a5a'])))
    for i in range(7):E(-30+i*13,120+i%3*8,20+4*(i%3),8,2,2.6,M('ffffff',1,emit=.6))
    sky(DAY,'d8dcff',.9);light('SUN',(0,0,8),'ffe4b0',4.2,.03,(1.8,2.4,-2.2))
    return dict(wide=((-3.5,-2.5,2.6),(2.2,14,1.6),25))
def boathouse_ext():
    B(0,60,-1.0,240,170,.1,M('223a6a',.12,'water',.5,'5a78b0'),bev=0);r=random.Random(3)
    B(1.5,7,-.45,15,9,.5,M('6a5a68',.95,'noise',1.4,'4f465e'))
    for i in range(34):x=r.uniform(-7,10);E(x,r.uniform(1.8,3.0),-.4,r.uniform(.3,.8),r.uniform(.3,.7),r.uniform(.3,.65),M('4a4564',.9,'noise',2,'332f50'))
    w=M('7d5a58',.85,'planks',1,'674a52');wv=M('7d5a58',.85,'woodz',.8,'5a404a');B(2,9,0,5,4,3.0,wv,bev=.03)
    for i in range(20):B(-.5+i*.263,6.98,0,.012,.03,3.0,M('3a2838'),bev=0)
    prism([(-2.5,0),(2.5,0),(0,1.9)],0,3.98,wv,loc=(2,9,3.0))
    for s in(-1,1):
        B(2+s*1.42,9,3.88,3.42,4.7,.12,M('4a3f66',.8,'planksy',1,'3a3358'),rot=(0,s*rad(37.3),0))
    B(1.6,6.95,0,1.7,.1,2.2,M('5a3a3a',.8,'woodz'));B(1.6,6.88,1.0,1.75,.06,.16,M('3a2838'));B(3.6,6.95,1.2,.8,.08,.8,M('ffb65a',emit=.4));B(3.6,6.92,1.2,.05,.1,.8,M('3a2838'));B(3.6,6.92,1.58,.8,.1,.05,M('3a2838'))
    E(2.75,6.75,2.2,.12,.12,.16,M('ffd58a',emit=16));light('POINT',(2.75,6.4,2.2),'ffa850',150,.1)
    tube([(2,7.3,4.8),(2,7.3,6.15)],.03,M('2b2440',.4));tube([(1.55,7.3,5.35),(2.45,7.3,5.35)],.018,M('2b2440'));tube([(2,6.9,5.35),(2,7.7,5.35)],.018,M('2b2440'))
    whale(2,7.3,6.25,.62,M('5a94b8',.5,'woodz',1.2,'3f7496'),M('f3e6cf',.6),rot=.25+pi)
    m=WOOD('b8804f')
    for a in(-.22,.22):tube([(3.1+a,5.6,-.1),(2.75+a,6.7,3.0),(2.5+a,7.0,3.9)],.035,m)
    for i in range(10):q=i/10;B(3.1-.6*q,5.6+1.4*q,.2+3.6*q,.48,.05,.05,m)
    for i in range(5):C(-3.2+i*1.1,4.4-.2*i,-.6,.09,1.5,WOOD('6a4a48','woodz'))
    C(4.9,6.4,0,.3,.75,WOOD('8a5a45','woodz'));tube([(4.6,6.4,.55),(4.9,6.1,.55),(5.2,6.4,.55),(4.9,6.7,.55)],.02,M('3a2838'),cyc=True)
    sky(STORM,'4a55a8',.62);light('SUN',(0,0,8),'8a9cff',1.5,.1,(1.5,2.5,-2.0));light('AREA',(-6,2,7),'7a90ff',400,3,(2,8,3))
    return dict(wide=((-1.6,-2.4,1.5),(1.4,8,2.7),24),roof=((.5,3.6,5.5),(2.0,7.4,5.75),32),whalecu=((1.05,5.1,6.05),(1.95,7.3,6.2),40),ladder=((4.6,3.0,1.6),(2.6,7.2,2.6),26),doorx=((1.2,2.6,1.35),(1.9,7,1.35),27))
SETS['boat_ext']=boathouse_ext
def boat_int(opened):
    room(-3.2,3.2,-1.8,3.2,3.2,M('6a4a48',.9,'woodz',.7,'4f3640'),M('5f4340',.9,'planksy',1,'4a3438'),[('l',1.2,1.4,.8,.8)],trim='4a3438')
    m=WOOD('9a6442');n=9
    for i in range(n):B(-.55+i*.36,2.65,.2+i*.3-.05,.4,1.0,.06,m)
    # stringer panel under stairs with a tiny door
    prism([(-.8,0),(1.34,0),(1.34,.54),(1.76,.54),(1.76,0),(2.75,0),(2.75,2.75),(2.4,2.75),(-.8,.12)],0,.06,M('80543f',.85,'woodz',.9,'5f3d34'),loc=(0,2.16,0))
    prism([(-.95,.0),(-.75,.0),(2.75,2.95),(2.75,3.1)],0,.09,m,loc=(0,2.12,0));tube([(-.7,2.1,1.0),(2.75,2.1,3.9)],.035,m)
    for i in range(5):C(-.5+i*.8,2.1,.2+i*.67,.02,.9,m,n=10)
    reddoor(1.55,2.1,.02,.42,.52,opened)
    if opened:light('POINT',(1.55,1.95,.42),'ffc46a',7,.06);[B(1.55,2.3,.02+k*.045,.34,.3,.05,M('ffcf2e',.5),bev=.02) for k in range(3)];B(1.55,2.27,.155,.19,.13,.07,M('4a3f66',.4),bev=.015)
    net=M('b9a67a',.9)
    for i in range(9):tube([(-2.9+i*.17,3.0-.02*i,2.3),(-2.8+i*.15,2.75,1.2),(-2.75+i*.19,2.5,.1)],.009,net)
    for j in range(9):tube([(-2.95,2.95-j*.045,2.2-j*.25),(-2.2,2.7-j*.04,2.05-j*.25),(-1.5,2.85-j*.05,2.2-j*.25)],.009,net)
    for i,(x,y) in enumerate([(-2.6,2.2),(-2.05,2.45),(2.8,1.4)]):C(x,y,0,.26,.7,WOOD('8a5a45','woodz'));C(x,y,.12,.268,.05,M('3a3358',.4));C(x,y,.52,.268,.05,M('3a3358',.4))
    # small boat
    bt=M('3f7fae',.6,'wood',1,'2f6490');
    for s in(-1,1):tube([(-2.9,.45+s*.02,.55),(-2.0,.45+s*.42,.42),(-1.1,.45+s*.36,.42),(-.7,.45+s*.02,.5)],.07,M('f3e6cf'))
    E(-1.85,.45,.3,1.05,.4,.28,bt)
    for i,c in enumerate(['d2473c','f0b03c','fff4e6']):E(-1.2+i*.24,3.0,1.9-.1*(i%2),.12,.12,.15,M(c,.5));tube([(-1.2+i*.24,3.0,2.5),(-1.2+i*.24,3.0,2.0)],.008,net)
    tube([(.2,1.0,3.2),(.2,1.0,2.35)],.01,M('2b2440'));E(.2,1.0,2.2,.09,.09,.13,M('ffd58a',emit=14));C(.2,1.0,2.33,.13,.05,M('2b2440'),r2=.04);light('POINT',(.2,1.0,2.0),'ffa850',78,.1)
    sky(STORM,'5a50a0',.4);light('AREA',(-4.2,1.2,2.4),'7a90ff',150,1.0,(0,1.2,.4));light('AREA',(0,-1.4,2.8),'8a6ab0',30,2.4,(0,1.6,.5))
    return dict(wide=((-.1,-1.6,1.5),(.35,2.4,1.05),23),door=((1.1,.1,.75),(1.55,2.2,.42),30),doorcu=((1.35,1.15,.42),(1.55,2.2,.3),36),nan=((.3,-.5,1.05),(1.0,2.2,.8),28))
@reg
def boat_in():return boat_int(0)
@reg
def boat_open():return boat_int(1.9)
def dreamset(v):
    r=random.Random(9);cl=['b9a2f0','8f86e8','f3b3dc','a6c4ff'] if v!='gold' else ['ffd9a8','f7b0a0','f0c0d0','ffe9c0']
    for i in range(210):
        y=r.uniform(3,34);x=r.uniform(-1,1)*(3+y*.95);k=.5+y*.045;E(x,y,-.75-k*.35+r.uniform(-.1,.25),k*1.5,k*1.2,k*.8,M(r.choice(cl),1,emit=.06))
    for i in range(16):y=r.uniform(16,36);x=r.uniform(-1,1)*y*.9;E(x,y,r.uniform(3,9),2.2,1,.55,M(r.choice(cl),1,emit=.1))
    if v=='door':reddoor(1.3,8,-.1,1.5,2.2,0);whale(-3.6,13,3.6,2.2,M('6a8fe0',.6),M('f6ecff',.7),rot=.35);light('POINT',(1.3,6.6,1.6),'ff9a8a',120,.5)
    if v=='sea':whale(3.4,14,2.6,3.0,M('6a8fe0',.6),M('f6ecff',.7),rot=pi-.4);E(-5.5,30,7.5,2.0,.2,2.0,M('fff3c8',emit=3))
    if v=='spoon':
        s=M('f4f0ff',.12,metal=.9);E(0,8,2.6,.95,.35,1.25,s);tube([(0,8,1.5),(0,8.05,.4),(.05,8,-1.2)],.16,s)
        for i,(x,z,c) in enumerate([(-3.0,2.6,'f28a9a'),(3.0,2.2,'8ad0b0'),(-2.4,.7,'ffd06a'),(2.6,.5,'f7b7f0'),(-4.3,1.2,'8ab8ff'),(4.4,3.4,'ffd06a')]):C(x,9+i%2,z,.62,.42,M(c,.3),r2=.75);E(x,9+i%2,z+.42,.72,.72,.34,M('fff3e0',.6))
    if v=='gold':
        E(0,34,4.0,4.5,.2,4.5,M('fff0b0',emit=2.4))
    sky([(0,'f0a0d0'),(.3,'7a5ad0'),(1,'1c1550')] if v!='gold' else GOLD,'9a80f0' if v!='gold' else 'ffc0a0',.85,stars=70 if v!='gold' else 0);light('SUN',(0,0,8),'ffd0f0' if v!='gold' else 'ffd090',2.6,.1,(1.2,2.0,-1.8));light('AREA',(0,2,5),'a0b0ff',260,3,(0,8,1))
    return dict(front=((0,-.5,1.5),(0,9,1.55),27),low=((-1.2,1.0,.6),(.6,9,1.7),26))
for _v in('door','sea','spoon','gold'):SETS['dr_'+_v]=(lambda v:lambda:dreamset(v))(_v)
@reg
def city():
    r=random.Random(4);lit=M('ffc766',emit=3.2);dk=[M(c,.9) for c in('2b3068','343a78','262a5c','3d3f82')]
    for row in range(9):
        for i in range(30):
            y=14+row*5;x=(i-15)*(2.6+row*.25)+r.uniform(-.4,.4);w=2.2+row*.2;h=r.uniform(2.2,4.6)+row*.55;m=r.choice(dk);B(x,y,-2,w,2.4,h+2,m,bev=0)
            if r.random()<.75:prism([(-w/2-.1,0),(w/2+.1,0),(0,w*.42)],0,2.6,M('4a3a72',.9),loc=(x,y,h),bev=0)
            for a in range(2):
                for b in range(int(h/1.3)):
                    if r.random()<.42:B(x-w*.24+a*w*.48,y-1.22,.5+b*1.2,.42,.04,.6,lit,bev=0)
    C(6,40,0,1.1,15,dk[1]);C(6,40,15,1.5,4,M('4a3a72'),r2=.05)
    for i in range(7):E(-60+i*20,95,-2,18,8,9+3*(i%3),M('252a60'))
    E(-15,90,34,4.2,.2,4.2,M('fff6cf',emit=3.5))
    sky(NIGHT,'5a62d0',.7,stars=110);light('SUN',(0,0,8),'9aa8ff',1.2,.1,(1,2,-1.6))
    return dict(wide=((0,-8,7.5),(0,40,7),26))
@reg
def earth():
    m=M('2f6fd0',.35,'noise',1.1,'2a9a78');E(0,10,0,3.6,3.6,3.6,m,rot=(.3,0,.5));r=random.Random(6)
    for i in range(170):
        a=r.uniform(-1.45,1.45);b=r.uniform(-1.3,1.3);E(3.63*sin(a)*cos(b),10-3.63*cos(a)*cos(b),3.63*sin(b),.035,.035,.035,M('ffd98a',emit=14))
    for i in range(11):
        a0=r.uniform(-1.15,1.15);b0=r.uniform(-.75,.75)
        for j in range(8):
            a=a0+r.uniform(-.17,.17);b=b0+r.uniform(-.045,.045);q=r.uniform(.13,.26);E(3.70*sin(a)*cos(b),10-3.70*cos(a)*cos(b),3.70*sin(b),q,q*.6,q*.8,M('ffffff',1),rot=(0,0,a))
    sky([(0,'120f3a'),(.5,'0d0c30'),(1,'0a0a28')],'3a48b0',.5,stars=120);light('SUN',(0,0,8),'fff0d8',4,.05,(1.6,2,-1))
    return dict(wide=((0,-1.5,.2),(0,10,0),33))
@reg
def ward():
    room(-4.6,4.6,-1.9,3.3,3.0,M('5868b0',.9,'dots',1.3,'7f92d8'),WOOD('8f5f48'),[('b',-2.6,1.0,1.3,1.5),('b',0,1.0,1.3,1.5),('b',2.6,1.0,1.3,1.5)],dado=M('d8d0e8',.6),trim='f2ecff')
    for i,x in enumerate((-2.6,0,2.6)):crib(x,1.9,sheet=['8fc7e8','f3c4a4','a8dcb8'][i]);mobile(x,1.9,1.9,3.0)
    for x in(-1.55,1.05,3.65):
        w=WOOD('a8623a');chair(x,1.35,.5 if x<3 else .3,'a8623a')
    lamp(-4.2,2.9,.6,True,e=22);B(-4.2,2.9,0,.5,.45,.6,WOOD('7d4630'));E(9,40,20,2,.2,2,M('fff6cf',emit=3))
    sky(NIGHT,'5a5fc8',.42,stars=60)
    for x in(-2.6,0,2.6):light('AREA',(x,4.4,2.6),'9ab0ff',120,1.2,(x*.9,1.2,.2))
    light('AREA',(0,-1.5,2.7),'7a6ad8',32,3,(0,2,.6))
    return dict(wide=((-.2,-1.7,1.6),(.1,2.4,.95),22),one=((-.7,-.1,1.15),(.3,2.2,.85),30))
@reg
def beach():
    B(0,8,-.35,80,20,.3,M('f3d09a',.95,'noise',1,'e2b47c'),bev=0);B(0,60,-.16,240,90,.1,M('3f8fb8',.15,'water',.45,'ffc890'),bev=0)
    for i in range(14):E(-13+i*2,15.2+.25*sin(i*1.9),-.08,1.4,.35,.06,M('fff6ea'))
    for s in(-1,1):tube([(1.0,9.0+s*.03,1.0),(2.0,9.0+s*.62,.72),(3.4,9.0+s*.6,.72),(4.4,9+s*.35,.8)],.06,M('d2473c'))
    E(2.8,9.0,.42,1.75,.62,.45,M('f3efe6',.7,'wood'));C(2.6,9,.6,.04,2.6,WOOD('a8623a','woodz'));prism([(0,0),(1.3,.1),(0,2.0)],0,.02,M('fff4e6'),loc=(2.65,9,1.0))
    E(-3,70,7.5,4,.2,4,M('fff2b8',emit=4))
    for i in range(6):E(-24+i*10,80,14+3*(i%3),6,1.5,1.0,M('ffd0b0',1,emit=.5))
    r=random.Random(2)
    for i in range(30):E(r.uniform(-7,7),r.uniform(4,12),-.03,.08,.07,.05,M(r.choice(['fff6ea','f0a890','c88a70'])))
    sky(GOLD,'f0b8c8',.8);light('SUN',(0,0,8),'ffc880',4,.05,(.8,-3,-1.3));light('AREA',(0,1,4),'ffd0b0',200,3,(0,8,1))
    return dict(wide=((-.4,1.5,1.5),(.4,12,1.4),27))
@reg
def bath():
    room(-2.4,2.4,-1.8,2.6,2.7,M('8fd0dc',.4,'check',3.2,'a5dde6'),M('fffaf0',.3,'check',1.4,'3f7fae'),[('b',-1.3,1.3,.9,.9)],trim='fffaf0')
    B(.4,1.9,.08,2.0,.9,.55,M('fffaf0',.2),bev=.16);B(.4,1.9,.55,1.75,.68,.05,M('8fd8f0',.1))
    r=random.Random(2)
    for i in range(46):E(.4+r.uniform(-.75,.75),1.9+r.uniform(-.26,.26),.64,r.uniform(.05,.12),r.uniform(.05,.12),.08,M('ffffff',.2,emit=.15))
    tube([(1.5,2.2,.6),(1.5,2.2,.95),(1.25,2.1,.95),(1.2,2.1,.85)],.03,M('e5b04d',.2,metal=.9));B(-1.6,2.25,0,.7,.5,.8,M('3f9a96'));C(-1.6,2.2,.8,.3,.1,M('fffaf0',.2),r2=.34);whale(.75,1.72,.74,.16,M('3f7fd0',.4),M('fffaf0'),rot=pi+.4)
    sky(DAY,'dceaff',.7);light('AREA',(0,.4,2.6),'fff6e6',150,1.6,(0,1.2,0));light('AREA',(-1.3,3.6,2),'fff0d0',120,1,(0,1,.4))
    return dict(front=((.1,-1.0,1.35),(.3,2.0,.85),28))
@reg
def library():
    B(0,3,-.1,9,12,.1,WOOD('8a5238'),bev=0);B(0,8.6,0,9,.1,3.6,M('d9b98a'),bev=0)
    for j in range(3):
        for s in(-1,1):shelf(s*2.0,.7+j*2.5,2.3,2.7,6,side='r' if s>0 else 'l',seed=j*3+s,d=.35)
    shelf(0,8.5,3.2,2.7,6,seed=30);C(0,5.4,0,.7,.02,M('9c4a45'))
    for i in range(3):tube([(0,1.2+i*2.6,3.4),(0,1.2+i*2.6,2.8)],.01,M('2b2440'));E(0,1.2+i*2.6,2.7,.16,.16,.16,M('ffe5a8',emit=6));light('POINT',(0,1.2+i*2.6,2.45),'ffc47a',85,.15)
    B(0,3,3.6,9,12,.1,M('7d4630'),bev=0)
    sky(DAY,'d8c0e0',.45);light('AREA',(0,-.6,2.6),'ffe0d0',40,1.6,(0,3,.8))
    return dict(front=((0,-.2,1.35),(0,5,1.15),27))
@reg
def fish():
    room(-2.8,2.8,-1.8,3.0,2.8,M('f4f7f2',.4,'check',2.6,'bfe0e6'),M('8fb0b8',.4,'check',1.2,'a9c6cc'),[],trim='2f6f8a')
    B(0,1.75,0,4.4,.9,.85,M('2f6f8a',.5));B(0,1.65,.85,4.5,1.1,.08,M('e9f2f4',.2),rot=(.12,0,0));r=random.Random(4)
    for i in range(170):E(r.uniform(-2.1,2.1),r.uniform(1.2,2.1),.95+.0*i+.05,.06,.06,.05,M('eaf8ff',.1))
    for i in range(9):
        x=-1.8+i*.45;y=1.45+.28*(i%2);c=M(['f08a6a','7fb0c8','c8d0dc'][i%3],.25);E(x,y,1.05,.19,.08,.06,c,rot=(0,0,.5));prism([(0,0),(-.1,.08),(-.1,-.08)],0,.02,c,loc=(x-.16,y-.09,1.05),rot=(pi/2,0,.5))
    for i in range(9):B(-2.4+i*.6,2.3,2.2,.6,.9,.05,M('fff4e6' if i%2 else '2f8a8c'),rot=(.35,0,0),bev=0)
    whale(1.35,2.9,1.75,.42,M('c8a06a',.5),M('f3e6cf'),rot=pi)
    sky(DAY,'dcecff',.6);light('AREA',(0,.2,2.7),'f6fbff',170,2,(0,1,.4));light('AREA',(0,-1.4,2.2),'ffeee0',40,2,(0,2,.8))
    return dict(front=((0,-1.35,1.4),(0,2.0,1.05),27))
def run(out,name,cams,spp,scale):
    global MC
    bpy.ops.wm.read_factory_settings(use_empty=True);globals()['sc']=bpy.context.scene;MC.clear()
    cd=SETS[name]();sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.04;cy.use_denoising=False;cy.max_bounces=2;cy.diffuse_bounces=1;cy.glossy_bounces=1;cy.transmission_bounces=0;cy.use_light_tree=False;cy.sample_clamp_indirect=3;cy.caustics_reflective=False
    sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('THR','1'));sc.render.use_persistent_data=True
    sc.render.resolution_x=int(2112*scale);sc.render.resolution_y=int(1188*scale);sc.render.resolution_percentage=100
    vl=sc.view_layers[0];vl.use_pass_z=True;vl.cycles.denoising_store_passes=True
    sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER';sc.render.image_settings.color_depth='32'
    cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.sensor_width=36;cam.clip_start=.03;cam.clip_end=600
    for k,(loc,tg,lens) in cd.items():
        if cams and k not in cams:continue
        co.location=loc;q=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y');co.rotation_euler=q.to_euler();cam.lens=lens;bpy.context.view_layer.update()
        R=co.matrix_world.to_3x3().transposed();json.dump(dict(loc=loc,R=[list(r) for r in R],f=lens/36),open(f'{out}/{name}.{k}.json','w'))
        sc.render.filepath=f'{out}/{name}.{k}.exr';bpy.ops.render.render(write_still=True);print('DONE',name,k,flush=True)
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:];out=a[0];spp=int(os.environ.get('SPP','40'));scale=float(os.environ.get('SCALE','1'));os.makedirs(out,exist_ok=True)
    for n in (a[1:] or SETS):
        s,_,c=n.partition(':')
        try:run(out,s,c.split(',') if c else None,spp,scale)
        except Exception as e:
            import traceback;traceback.print_exc();print('FAIL',n)
