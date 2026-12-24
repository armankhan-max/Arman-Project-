import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
reset(); world('#6a7ad0', .5)
sid=planks('#e9dcb8','#d8c69a',.16,6,'xz',rough=.6,gap=.008,gapc='#a8926a'); tr=paint('#fbf4e2',.5); 
pic(60,25,image(T+'forest_night.png',1.),0,20,9.4)
ground(-20,20,-12,22,snow('#d4dcf8'),.12,.3,60,flat=lambda x,y:1 if abs(x)>1.2 or y>-0 else .1)
wall_hole(-4,4,6,[(0,1.,.5,2.15),(-2.3,1.2,1.2,1.4),(2.3,1.2,1.2,1.4),(-2.3,1.1,3.9,1.2),(0,1.1,3.9,1.2),(2.3,1.1,3.9,1.2)],sid,2)
for x in(-4,4): box(.2,.2,6,tr,x,1.98,0)
prism([(-4.7,5.8),(4.7,5.8),(0,8.4)],5,paint('#7a4a5a',.7,bump=.6),0,1.6,0); prism([(-4.8,5.95),(-4.6,5.75),(0,8.42),(4.6,5.75),(4.8,5.95),(0,8.7)],5.3,snow(),0,1.4,0,bev=.05)
with At(0,2,.5): door(.95,2.1,'#c8432f')
with Tag('slot'): box(.3,.03,.07,brass(),0,1.94,1.5,.008); box(.24,.01,.03,black(),0,1.922,1.52)
for x in(-2.3,2.3):
    with At(x,2,0): window(1.2,1.4,T+'morning.png',1.2,em=.01); 
    with Tag('winlit'): box(1.1,.02,1.3,emit('#ffca7a',2.2),x,2.05,1.25,0); light('AREA',(x,1.8,1.9),30,'#ffc070',1.1,(x,-2,.4))
    with Tag('windark'): box(1.1,.02,1.3,paint('#27305a',.1,coat=1.),x,2.05,1.25,0)
for x in(-2.3,0,2.3):
    with At(x,2,0): window(1.1,1.2,T+'city_night.png',3.9,em=.05)
    box(1.05,.02,1.15,paint('#27305a',.1,coat=1.),x,2.04,3.92,0)
OPT.add('winlit')
# xmas tree in the window
with Tag('xmas'):
    with At(2.3,1.98,1.22): 
        for i in range(3): lathe([(.3-.08*i,0),(.0,.42)],paint('#2f8f5a',.8,bump=.6),z=.05+i*.26,seg=16)
        r=random.Random(2); [sph(.022,emit(r.choice(['#ff5a4a','#ffe06a','#6ac0ff','#ff9ad0']),14),(.27-.24*k)*math.cos(a),-(.27-.24*k)*abs(math.sin(a)),.1+k*.85) for k,a in((r.random(),r.uniform(0,6.28)) for _ in range(34))]; sph(.05,emit('#ffe27a',14),0,0,1.05)
    torus(.24,.05,paint('#2f8f5a',.8,bump=.8,bs=30),0,1.9,2.05,RT); soft(.14,.03,.1,paint('#d9382f',.4),0,1.84,1.8)
    for i in range(18): x=-3.9+i*.46; sph(.04,emit(['#ff6a4a','#ffd05a','#6ad08a','#6ab0ff'][i%4],10),x,.12,3.02-.06*(i%2))
OPT.add('xmas')
# porch deck, roof, posts, steps
dk=planks('#8a6a5a','#a88570',.14,4,rough=.6); box(8,2.1,.12,dk,0,1.05,.38,.01); box(8,.04,.4,planks('#c8b894','#b8a680',.12,3,'zx'),0,.02,0)
for x in(-3.8,-1.1,1.1,3.8): box(.16,.16,2.7,tr,x,.12,.5,.02); box(.24,.24,.12,tr,x,.12,3.05)
box(8.3,2.5,.14,tr,0,.9,3.14,.03); box(8.5,2.6,.14,snow(),0,.88,3.28,.05)
for s in(-1,1):
    box(2.6,.06,.07,tr,s*2.45,.12,1.32); [box(.04,.04,.8,tr,s*(1.25+i*.24),.12,.52) for i in range(11)]
for i in range(3): box(2.1,.34,.17,dk,0,-.16-i*.32,.33-i*.17,.01)
sph(.13,emit('#ffd28a',14),0,1.0,3.0); light('POINT',(0,.8,2.85),70,'#ffc47a',.15)
# broken things
with Tag('junk'):
    def P_(x,y,f,*a,rz=0,z=.5,**k):
        with At(x,y,z,rz=rz): f(*a,**k)
    P_(-3.2,.7,carton,.5,.4,.4); P_(-3.2,.7,radio_a,.36,.22,'#c9562f',z=.9); P_(-2.6,.9,tv_small,'#4f8f8a',.5,rz=.1); P_(-2.0,.7,fan,'#d9a53a',.2); P_(-1.55,1.1,radio_cathedral,rz=.2); P_(-1.5,.6,toaster,'#d9583a',rz=.4)
    P_(1.5,1.,carton,.5,.4,.3,'#c08d58'); P_(1.5,1.,toaster,None,z=.8); P_(2.05,.75,tablelamp,'#3f8a84','#ffcf8a',.4,.18,0,.3); P_(2.55,.9,typewriter,'#b04a34'); P_(3.1,.7,gramophone); P_(3.4,1.2,mantel_clock); P_(.95,1.3,alarm_clock,'#3f8f6a',.1)
    P_(.8,-.35,toaster,'#8fc0b0',z=.33,rz=.3); P_(-.75,-.55,radio_portable,'#a33d2c',z=.2,rz=-.3)
light('AREA',(-4,-8,7),240,'#8f9cff',7,(0,1,1),spec=.3); light('AREA',(6,-5,4),90,'#7f8cff',4,(0,1,1),spec=.3)
for x,y,h in((-7.5,3,5),(7.8,4,5.6),(-9.5,6,4.5),(10.5,7,5)): pine_tree(h,x,y,1,'#2a4f6a')
L=dict(dir=[.1,-.85],tint=[1.,.9,.84],shade=[.44,.42,.72],rim=[.65,.72,1.],rim_side=-1,ambient=.4); N_=dict(L,tint=[.84,.86,1.],rim=[1.,.8,.5])
M=dict(step=(0,-1.45,0),deck=(.0,1.2,.5),l=(-2.6,-1.6,0),r=(2.4,-1.8,0))
cam('wide',(-.6,-7.8,1.9),(0,2,2.05),30,light=L,marks=M)
cam('mid',(.2,-3.4,1.65),(0,2,1.65),32,light=L,marks=dict(step=(0,-1.2,.0),deck=(.0,1.0,.5)))
cam('door',(.0,-.1,1.72),(0,2,1.58),40,light=L,extra=dict(slot=lambda P:[float(v) for v in proj(P,(0,1.92,1.535))]),marks=dict(deck=(.0,1.4,.5)))
cam('xmas',(-3.6,-8.4,1.7),(.9,2,1.9),32,light=N_,only=('winlit','xmas'),hide=('windark','junk'),marks=dict(l=(-2.2,-4.2,0)))
cam('xwin',(1.6,-2.2,1.6),(2.3,2,1.8),44,light=N_,only=('winlit','xmas'),hide=('windark','junk'))
if __name__=='__main__': main('porch',exposure=.8)
