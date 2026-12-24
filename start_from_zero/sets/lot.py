import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
# snowy exteriors with the wagon: x=0 supermarket lot, x=60 county road, x=120 engine bay
reset(); world('#5a6ac0', .5)
sky=image(T+'snownight.png',1.); pic(80,33,sky,0,27,12); 
ground(-22,22,-14,24,snow('#cfd8f6'),.1,.3,70)
# supermarket back
wl=tiles('#b8604a','#8f4a42',.5,.22,grout='#d8b8a0',plane='xz',offset=.5,rough=.7,bump=.6)
box(17,3,4.4,wl,-3,8.5,0,0); box(17.3,3.3,.18,snow(),-3,8.5,4.4,.06); box(17.1,3.1,.35,paint('#2f7f86',.5),-3,8.5,4.05,.02)
for x,c in((-7.6,'#8f96a8'),(-3.4,'#8f96a8')):
    box(3,.1,3,paint(c,.4,metal=.4,scuff=.5),x,6.96,.5,.01); [box(3,.03,.03,black(),x,6.9,.5+i*.3) for i in range(10)]; box(3.4,1.,.5,paint('#6a6f86',.7),x,6.6,0,.02); box(3.4,.95,.08,snow(),x,6.55,.5,.03)
with At(1.0,7.0): door(1.,2.2,'#3f6f8a'); 
sph(.13,emit('#ffd28a',16),1.0,6.85,2.65); light('SPOT',(1.0,6.7,2.6),900,'#ffc47a',.1,(1.0,5.2,0),120,.8)
for i in range(6): box(.9,.55,.32,paint('#2f8f6a',.4),3.3+.5*(i%2),6.5-.02*i,.05+.33*i if i<4 else .05,.02) if i<4 else None
with At(4.6,6.2,0,rz=.2): box(1.9,1.1,1.25,paint('#2f6f5a',.5,scuff=.5),bev=.03); box(2.,1.2,.1,snow(),0,0,1.25,.04)
for x,y,r,h in((-9,4,2.2,.9),(8,5,2.6,1.1),(6.5,3.2,1.4,.5),(-6,-4,2.4,.5),(10,-2,3,.8)): pile(x,y,r,h)
with At(4.4,3.0,0,rz=.4): lamp_post(4.6,280)
for i in range(3): tube([(-2.0+i*3.1,-1.2,.03),(-2.0+i*3.1,3.6,.03)],.05,paint('#e8c86a'),False)
with At(-.2,1.2,.0,rz=pi): 
    with Tag('nitecar'): wagon(True,False)
light('AREA',(-2,-7,6),260,'#8f9cff',7,(0,2,0),sy=4,spec=.3); light('AREA',(-7,3,4.5),120,'#6f7ff0',3,(0,1,1))
# ---- county road at x=60
with At(400,0,0):
    pic(60,25,image(T+'forest_night.png',1.1),0,26,9.6)
    ground(-28,28,-14,26,snow('#c2cdf4'),.35,.22,80,flat=lambda x,y:(abs(y-.3)-2.4)/3)
    sheet(lambda u,v:(-28+56*u,-1.9+4.4*v,.02+.02*nz(u*30,v*4)),60,6,paint('#8a93bc',.5,var=.4,vs=1.2,bump=.5,bs=12)); 
    for y in(-1.1,1.7): sheet(lambda u,v:(-28+56*u,y-.18+.36*v+.12*nz(u*12,y),.05),60,3,paint('#5a6290',.4,var=.3))
    rr=random.Random(5)
    for i in range(26): pine_tree(rr.uniform(2.8,5.5),rr.uniform(-20,20),rr.uniform(5.5,15),i,rr.choice(['#28506a','#2f5f6a','#2a4a70']))
    for x,y,h in((-9.5,-4,4),(10.5,-3.5,4.6),(-13,-6,5)): pine_tree(h,x,y,3,'#28506a')
    for i in range(7): x=-15+i*5; cyl(.07,1.1,walnut('z'),x,3.6,0); box(.18,.18,.08,snow(),x,3.6,1.1,.03)
    with At(0,.3,.02): 
        with Tag('roadcar'): wagon(True,True)
    light('AREA',(-3,-8,7),300,'#7f90ff',8,(0,2,0),sy=4,spec=.3); light('AREA',(8,8,6),260,'#90a4ff',4,(0,0,1))
# ---- engine bay seen from the driver's side of the hood, x=120: camera sits at the windshield and looks forward
with At(800,0,0):
    with At(rz=pi/2):
        pic(60,25,image(T+'forest_night.png',1.1),26,0,9.6,(0,0,-pi/2))
        ground(1,26,-16,16,snow('#c2cdf4'),.35,.22,60,flat=lambda x,y:(abs(y-.3)-2.4)/3)
        rr=random.Random(9)
        for i in range(16):
            y=rr.uniform(-14,14); 
            if abs(y)>3.4: pine_tree(rr.uniform(3,5.5),rr.uniform(7,16),y,i,rr.choice(['#28506a','#2f5f6a','#2a4a70']))
        sheet(lambda u,v:(2+24*u,-2+4.4*v,.02),20,4,paint('#8a93bc',.5,var=.4,vs=1.2))
        with Tag('FG'):
            wagon(False,False,snowy=False); engine()
        light('AREA',(6,-2,4),160,'#8fa0ff',3,(1.7,0,1)); light('SPOT',(.9,.5,2.2),130,'#ffcf8a',.2,(1.8,0,.8),75,.8)
# ---- belt close-up at x=180 (pulley face looks at -y)
with At(1200,0,0):
    box(3,.3,2,paint('#3f4458',.5,metal=.4,scuff=.5),0,.6,0,.05); box(.8,.3,.7,paint('#c9562f',.4,coat=.3),0,.35,.6,.05)
    pulley(.3,0,.0,.62,.09); pulley(.15,-.62,.0,1.12,.09); pulley(.17,.6,.0,1.05,.09)
    for x,z in((-.2,1.4),(.25,1.35),(.9,.5),(-.9,.6)): cyl(.03,.04,chrome(),x,.2,z,rot=RT,seg=6)
    tube([(-1.4,.1,1.5),(-.6,.12,1.52),(.2,.1,1.62),(1.4,.05,1.5)],.05,black()); tube([(-1.3,.12,.2),(-.6,.1,.3),(.1,.12,.12),(1.3,.1,.2)],.035,paint('#8a3b2a',.5))
    light('SPOT',(-.9,-1.4,2.1),70,'#ffcf8a',.15,(0,0,.9),70,.8); light('AREA',(1.5,-1.2,1.2),14,'#7f90ff',1.,(0,0,.9))
L=dict(dir=[.4,-.8],tint=[.86,.86,1.],shade=[.42,.42,.74],rim=[1.,.8,.5],rim_side=1,ambient=.36)
R_=dict(dir=[-.4,-.8],tint=[.8,.84,1.],shade=[.38,.42,.76],rim=[.6,.72,1.],rim_side=-1,ambient=.33)
cam('wide',(-1.6,-7.6,2.1),(-.3,3,1.15),27,light=L,marks=dict(l=(-3.6,-.6,0),r=(2.9,-.4,0)))
cam('high',(-6.6,-8.5,6.4),(0,2.2,.6),30,light=L,marks=dict(r=(2.9,-.4,0)))
cam('near',(-3.4,-2.9,1.5),(-.5,1.6,1.02),33,light=L,marks=dict(l=(-2.6,-.4,0),r=(.4,-.3,0)))
cam('road',(396.50,-9.2,2.6),(400.30,2,1.2),27,light=R_,marks=dict(f=(403.20,-.4,0),l=(397.00,-1.6,0)))
cam('road_far',(392.00,-13.4,7.5),(400.50,3,1.4),30,light=R_,marks=dict(f=(403.20,-.4,0)))
cam('road_front',(406.20,-3.4,1.5),(400.50,.6,.95),32,light=R_,marks=dict(f=(403.35,.35,0),s=(402.90,-1.6,0)))
cam('road_empty',(396.50,-9.2,2.6),(400.30,2,1.2),27,hide=('roadcar',),light=R_)
cam('engine',(800.05,.35,2.5),(800.00,2.6,.86),25,fg=('FG',),light=dict(R_,dir=[.1,-.9],tint=[1.,.93,.86]),marks=dict(m=(800.05,2.85,0)),notes='Walt leans over the grille, facing us; engine bay is fg')
cam('belt',(1200.00,-2.1,1.0),(1200.00,0,.93),38,light=dict(R_,tint=[1,.9,.8]),extra=dict(p0=lambda P:[float(v) for v in proj(P,(1200.00,-.09,.62))],p1=lambda P:[float(v) for v in proj(P,(1199.38,-.09,1.12))],p2=lambda P:[float(v) for v in proj(P,(1200.60,-.09,1.05))],r0=lambda P:float(proj(P,(1200.27,-.09,.62))[0]-proj(P,(1200.00,-.09,.62))[0])))
if __name__=='__main__': main('lot',exposure=.9)
