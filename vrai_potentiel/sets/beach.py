import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
# x=0 the real sea; x=300 school sandpit "Egypt"; x=600 bus station poster
reset(); world('#bfe0ff', .8)
sand=paint('#f3d49a',.85,var=.12,vs=2,bump=.6,bs=14)
for t,f in(('dayb','sky_beach.png'),('eve','sky_beach_eve.png')):
    with Tag(t): pic(150,60,image(T+f,1.1),0,75,21)
OPT.add('eve')
def f(u,v):
    x=-50+100*u; y=-14+32*v; z=.10*nz(x*.35,y*.5)+.05*nz(x*1.6,y*2.2)-max(0,y-7)*.075; return(x,y,z)
sheet(f,160,70,sand)
wt=paint('#2fa0c4',.12,coat=.6,var=.25,vs=.4,bump=1.2,bs=2.2); sheet(lambda u,v:(-90+180*u,8+66*v,-.28+.10*nz(u*60,v*26)),150,80,wt)
fo=paint('#ffffff',.7,bump=.5)
for y0,w,a in((9.2,.5,.6),(12.5,.5,.8),(18,.7,1.),(27,1.2,1.4)): 
    sheet(lambda u,v:(-50+100*u,y0+a*1.6*nz(u*14,y0)+w*(v-.5)*(1.2+nz(u*30,y0+5)),-.16+.07*math.sin(v*pi)),220,3,fo)
# grassy dunes, fence, wagon parked at the end of the road
gr=paint('#7aa860',.8,var=.3); r=random.Random(3)
for cx,cy in((-9,4),(9.5,3),(-12,8),(11.5,7.5),(-7,-3.5)):
    pile(cx,cy,3.2,.9,sand)
    for i in range(46):
        a=r.uniform(0,6.28); d=r.uniform(0,2.0); h=r.uniform(.45,1.); x=cx+d*math.cos(a); y=cy+d*.7*math.sin(a); q=r.uniform(-.35,.35); tube([(x,y,.45),(x+q*.4,y,.6+h*.6),(x+q,y,.6+h)],.012,gr)
for i in range(6): cyl(.06,1.0,paint('#c9b48a',.8),-6.4+.75*i,6.2+.1*i,-.1)
tube([(-6.4+.75*i,6.2+.1*i,.72-.12*(i%2)) for i in range(6)],.02,paint('#d8c49a',.8))
with Tag('car'):
    with At(5.2,1.6,.05,rz=2.55): wagon(True,False,snowy=False)
with Tag('gull3'): pass
with Tag('dayb'): light('SUN',(6,-8,11),3.2,'#fff0d0',.03,(0,0,0)); 
with Tag('eve'): light('SUN',(9,14,3.6),3.,'#ffa060',.05,(0,0,0)); light('AREA',(-3,-9,6),500,'#c8a0ff',8,(0,4,0),spec=.2)
def ev():
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type=='BACKGROUND': n.inputs[0].default_value=(.75,.38,.42,1); n.inputs[1].default_value=.55
# ---- sandpit
with At(300,0,0):
    pic(90,37,image(T+'sky_beach.png',1.),0,40,12); ground(-30,30,-12,30,paint('#dfe6f2',.8,bump=.3),.05,.4,40)
    box(24,1,5,tiles('#d08a5a','#b8704a',.5,.2,grout='#f0dcb4',plane='xz',offset=.5,rough=.7),0,14,0,0); box(24.4,1.4,.3,paint('#f4e6c8'),0,14,5)
    for i in range(7): box(1.7,.1,1.5,paint('#7fb0d8',.1,coat=1),-9.6+i*3.2,13.46,1.4,.02); box(1.9,.12,.1,paint('#fff'if 0 else '#ffffff'),-9.6+i*3.2,13.44,2.9)
    ground(-2.6,2.6,-1.2,4.2,sand,.06,1.2,50,z=.1)
    for a,b_,w,d in((0,-1.25,5.5,.2),(0,4.25,5.5,.2),(-2.65,1.5,.2,5.6),(2.65,1.5,.2,5.6)): box(w,d,.26,wood('#a86a3a','#d09a5a','x' if w>1 else 'y'),a,b_,0,.03)
    def pyr(x,y,s):
        for i in range(6): box(s*(1-i/6.2)*2,s*(1-i/6.2)*2,s*.2,paint('#e8bf7a',.9,bump=.8,bs=24),x,y,.1+i*s*.2,.012,(0,0,.5))
    with Tag('pyr'): pyr(-1.0,3.0,.7); pyr(1.15,3.3,.5); pyr(.25,3.5,.36)
    with At(1.9,.4,.12,rz=.4): lathe([(0,0),(.1,0),(.13,.22),(.12,.22),(.09,.01)],paint('#e2492f',.4,coat=.4)); tube([(-.13,0,.2),(0,0,.36),(.13,0,.2)],.008,paint('#fff2dc'))
    with At(-2.0,.2,.14,rz=-.6): tube([(0,0,0),(.24,0,.02)],.014,paint('#3f8ad0',.4)); soft(.14,.1,.03,paint('#3f8ad0',.4),.3,0,0)
    # swings
    for s in(-1,1): tube([(6+s*1.4,7,0),(6+s*1.2,7.6,2.6),(6+s*1.4,8.2,0)],.05,paint('#d9583a',.4),False)
    tube([(4.8,7.6,2.6),(7.2,7.6,2.6)],.05,paint('#d9583a',.4),False)
    for x in(5.4,6.6): [tube([(x+q,7.6,2.6),(x+q,7.6,.6)],.008,chrome(),False) for q in(-.2,.2)]; box(.5,.2,.04,black(),x,7.6,.58)
    light('SUN',(6,-8,11),3.,'#fff0d0',.03,(0,0,0))
# ---- bus station
with At(600,0,0):
    slab(-4,4,-4,3,0,tiles('#c8c4d0','#a8a4b8',.5,checker=True,rough=.3,dirt=.4)); wall_hole(-4,4,3.2,[],tiles('#8fb8c0','#7fa8b4',.2,.1,grout='#e0ecec',plane='xz',offset=.5,rough=.25),3)
    pic(2.6,1.857,image(T+'paris.png',.8),.0,2.95,1.68); ringframe(2.8,2.06,.03,2.56,1.82,.02,.05,chrome(),0,2.93,1.68)
    for x in(-3,2.6): box(1.1,.5,.08,paint('#e0782f',.4,coat=.4),x,2.5,.42,.03); box(1.1,.08,.45,paint('#e0782f',.4,coat=.4),x,2.78,.55,.03); [box(.05,.4,.42,iron(),x+s*.45,2.5,0) for s in(-1,1)]
    light('AREA',(0,.5,3.4),120,'#fff0dc',4,(0,2.6,.8),sy=1.4); light('AREA',(0,-3.4,2),70,'#c0c8ff',3,(0,3,1.2))
sn=dict(dir=[.5,-.8],tint=[1.,.98,.9],shade=[.6,.6,.8],rim=[1,1,.92],rim_side=1,ambient=.55); se=dict(dir=[-.5,-.6],tint=[1.,.82,.72],shade=[.56,.42,.68],rim=[1.,.82,.45],rim_side=1,ambient=.42)
M=dict(l=(-1.6,2.4,0),m=(.0,2.6,0),r=(1.4,2.4,0),shore=(-.6,8.2,-.1),far=(-2.4,7.4,-.05))
E_=dict(only=('eve',),hide=('dayb',),setup=ev)
cam('wide',(-.6,-7.6,2.5),(.2,12,1.5),27,light=sn,marks=M)
cam('two',(-.2,-1.0,1.55),(-.2,12,1.5),34,light=sn,hide=('car',),marks=M)
cam('cu',(-.5,-.5,1.55),(1.8,12,1.8),48,2.2,3.2,light=sn,hide=('car',),marks=dict(m=(.05,2.7,0)))
cam('egypt',(300,-4.2,1.15),(300,4,1.05),32,light=sn,marks=dict(m=(300,1.2,.1)))
cam('egypt_w',(300,-7.5,2.0),(300.3,6,1.3),27,light=sn,marks=dict(m=(299.6,.6,.1)))
cam('paris',(600.0,-.6,1.6),(600.0,3,1.62),33,light=sn,marks=dict(m=(599.35,1.9,0)))
cam('paris_w',(600.4,-3.2,1.6),(600.2,3,1.45),26,light=sn,marks=dict(m=(599.3,1.6,0)))
cam('eve',(-.6,-7.6,2.5),(.2,12,1.5),27,light=se,marks=M,**E_)
cam('eve_two',(-.2,-1.0,1.55),(-.2,12,1.5),34,light=se,marks=M,only=('eve',),hide=('dayb','car'),setup=ev)
if __name__=='__main__': main('beach',exposure=.08)
