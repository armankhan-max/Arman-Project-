import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
# sidewalk in front of Suds. shop front at y=3, sidewalk y -1..3, road beyond camera side
reset(); world('#cfe0ff', .55)
br=tiles('#c8694a','#a8543f',.26,.09,grout='#e2c8a8',plane='xz',offset=.5,rough=.7,bump=.5); br2=tiles('#7f95b8','#6a7ea4',.26,.09,grout='#cfd8e8',plane='xz',offset=.5,rough=.7); br3=tiles('#d8a868','#c08f52',.26,.09,grout='#f0dcb4',plane='xz',offset=.5,rough=.7)
wall_hole(-3.6,3.6,5.2,[(-1.0,3.6,.7,1.75),(1.95,1.0,0,2.35),(-2.2,.9,3.5,1.2),(0,.9,3.5,1.2),(2.2,.9,3.5,1.2)],br,3)
box(6,.3,5.4,br2,-6.62,3.15,0,0); box(8,.3,4.6,br3,7.62,3.15,0,0); 
for x0,w,c,m in((-6.6,3.8,'#e8c07a',br2),(6.4,4.2,'#8fd0c8',br3)):
    box(w,.06,1.8,paint('#f4e6c8',.5),x0,2.98,.7,.02); box(w-.2,.05,1.6,emit(c,.8),x0,2.95,.8,.01); [box(.06,.08,1.7,paint('#f4e6c8',.5),x0+(i-1)*w/3.2,2.94,.75) for i in range(3)]
    for i in range(6): box(w/6-.06,.05,.22,paint(['#d9583a','#fff2dc'][i%2],.6),x0-w/2+(i+.5)*w/6,2.35,2.62,.02,(.7,0,0))
ground(-14,14,-6,3.02,snow(),.03,.8,60)
sheet(lambda u,v:(-14+28*u,-9+5.4*v,.035+.01*nz(u*20,v*4)),40,8,paint('#9aa4bc',.4,var=.35,vs=1.5,bump=.3)); box(28,.16,.12,paint('#b8bccb',.7),0,-3.5,0,.03)
# suds window: inside glimpse
inn=paint('#f2d9a6',.7); box(3.6,.05,2.2,inn,-1.0,4.6,.4,0); box(3.7,1.8,.05,tiles('#f0e2c4','#3f8f94',.3,checker=True),-1.,3.9,.4,0)
with At(-1.0,4.55,1.55): pic(3.5,.94,image(T+'mural.png',.5),0,0,.35)
for i in range(4):
    with At(-2.35+i*.88,4.25,.42): washer(w=.7,h=.85)
light('AREA',(-1,3.6,2.4),60,'#ffd090',2.6,(-1,4.3,1),sy=.6); light('AREA',(-1,3.3,1.6),20,'#ffce8a',2.8,(-1,0,.6),sy=1.4)
fr=paint('#2f7f86',.35,coat=.4)
for x in(-2.8,-1.6,-.4,.8): box(.08,.12,1.8,fr,x,2.98,.68,.015)
for z in(.64,2.44): box(3.76,.16,.09,fr,-1,2.96,z,.02)
box(3.9,.3,.06,snow(),-1,2.84,.72,.03)
with At(1.95,3.05): door(.92,2.2,'#c8553a',glass_top=glass('#ffe2b0',.35))
box(6.9,.18,.62,fr,0,2.9,2.72,.03); box(6.8,.03,.5,paint('#f8ecd0',.5),0,2.8,2.78,.02)
def tex_sign():
    import skia; from tex_c import surf,text,save,P
    s,c=surf(1400,300); c.clear(skia.Color(0,0,0,0)); 
    for r_,x,y in((40,470,90),(26,520,60),(30,930,80),(20,980,120),(16,440,140)): c.drawCircle(x,y+60,r_,P('#8fd0ea',.9))
    text(c,'SUDS',700,150,270,'#c8432f'); save(s,'suds_sign')
tex_sign(); 
import bpy
def cut(path): 
    m=image(path,.15,.6); return m
sm=cut(T+'suds_sign.png'); nt_=sm.node_tree; im=[n for n in nt_.nodes if n.type=='TEX_IMAGE'][0]
out=[n for n in nt_.nodes if n.type=='OUTPUT_MATERIAL'][0]; src=out.inputs[0].links[0].from_socket; mx=nt_.nodes.new('ShaderNodeMixShader'); tr=nt_.nodes.new('ShaderNodeBsdfTransparent'); nt_.links.new(im.outputs['Alpha'],mx.inputs[0]); nt_.links.new(tr.outputs[0],mx.inputs[1]); nt_.links.new(src,mx.inputs[2]); nt_.links.new(mx.outputs[0],out.inputs[0])
pic(2.4,.514,sm,0,2.78,3.03)
soft(7.1,.35,.14,snow(),0,2.92,3.33,r=.9,wr=.02)
for x in(-2.2,0,2.2): 
    with At(x,3.02,0): window(.9,1.2,T+'city_dusk.png',3.5,em=.7)
    box(1.1,.2,.06,snow(),x,2.86,3.5,.03)
for i in range(7): 
    a=-3+i; tube([(a,2.74,3.3),(a+.5,2.7,3.16),(a+1,2.74,3.3)],.006,black()); sph(.035,emit(['#ff6a4a','#ffd05a','#6ad08a','#6ab0ff'][i%4],7),a+.5,2.7,3.12)
for x,y,r,h in((-4.6,-2.9,1.2,.45),(3.6,-3.,1.4,.5),(9,-2.6,2,.6),(-9.5,-2.8,2,.6)): pile(x,y,r,h)
with At(4.4,-2.9,0,rz=pi): lamp_post(4.4,0)
with At(3.05,2.5): cyl(.22,.7,paint('#3f8f5a',.4),bev=.03); cyl(.24,.06,snow(),z=.7)
with Tag('ntree'):
    with At(-3.35,2.3): pine_tree(1.5,seed=2)
# table (FG)
with Tag('FG'):
    with At(-.6,.1,0): fold_table(2.6,.8,.8,'#d9b98a')
    with At(-1.55,.12,.8,rz=.2): radio_a(.36,.22,'#c9562f')
    with At(-1.05,.2,.8): toaster('#8fc0b0',.27)
    with At(.45,.15,.8,rz=-.2): fan('#d9a53a',.13)
    with At(-.12,-.1,.8,rz=.3): screwdriver(.2)
    with At(.12,-.12,.8,rz=-.4): screwdriver(.16,'#c23b2b')
    with At(.05,.2,.8): toolcan('#2f6f9a')
    with At(-1.0,-.31,.62,rx=.06): 
        box(1.0,.02,.34,paint('#c69a62',.85,bump=.3),-.0,0,-.12,.004)
pic(26,10.8,image(T+'snowstreet.png',.9),17,0,3.2,(0,0,-pi/2)); pic(26,10.8,image(T+'snowstreet.png',.9),-17,0,3.2,(0,0,pi/2))
with Tag('sun'): light('SUN',(3,-6,8),2.2,'#ffe6c0',.06,(0,0,0)); light('AREA',(-3,-5,5),130,'#cfe0ff',5,(0,2,0),spec=.3)
with Tag('moon'): light('AREA',(-3,-6,6),110,'#7f90ff',5,(0,2,0),spec=.3); light('AREA',(-1,2.4,2.4),40,'#ffc27a',3,(-1,0,0),sy=.4); light('AREA',(4,.4,4.3),90,'#ffc27a',.4,(3.5,.5,0))
OPT.add('moon')
def setn():
    w=bpy.context.scene.world; 
    for n in w.node_tree.nodes:
        if n.type=='BACKGROUND': n.inputs[0].default_value=(.05,.07,.25,1); n.inputs[1].default_value=.5
day=dict(dir=[.55,-.75],tint=[1.,.98,.95],shade=[.58,.6,.82],rim=[1.,.96,.85],rim_side=1,ambient=.55)
ni=dict(dir=[-.3,-.7],tint=[.88,.84,1.],shade=[.42,.4,.7],rim=[1.,.75,.45],rim_side=1,ambient=.38)
M=dict(w=(-.6,.95,0),w2=(.35,1.0,0),fl=(-2.4,-.75,0),fr=(1.35,-.6,0),side=(1.6,.6,0),door=(1.9,2.1,0),far=(3.4,1.2,0))
cam('wide',(.2,-6.0,1.75),(-.1,2,1.35),30,fg=('FG',),light=day,marks=M)
cam('table',(-.3,-3.1,1.6),(-.45,2,1.15),32,fg=('FG',),light=day,marks=M)
cam('cu',(-.2,-1.2,1.6),(-.7,3,1.5),50,2.,2.3,nocam=('FG',),light=day,marks=dict(m=(-.6,1.0,0)))
cam('cu_c',(-.9,-1.4,1.6),(1.6,3,1.5),48,2.,2.3,nocam=('FG',),light=day,marks=dict(m=(.3,.8,0)))
cam('line',(-3.2,-1.6,1.9),(6,1.6,1.0),28,nocam=('FG',),light=day,marks=dict(**{f'q{i}':(-.6+i*.8,.4+.35*(i%2),0) for i in range(12)}))
cam('sign',(-1.0,-1.9,1.1),(-1.0,.0,.72),40,light=day,nocam=(),extra=dict(card=lambda P:[[float(v) for v in proj(P,(-1.6+a*.5,-.322,.67+b*.17))] for a,b in((-1,1),(1,1),(1,-1),(-1,-1))]))
cam('night',(.2,-6.0,1.75),(-.1,2,1.55),30,nocam=('FG',),light=ni,marks=M,only=('moon',),hide=('sun',),setup=setn)
if __name__=='__main__': main('walk',exposure=.55)
