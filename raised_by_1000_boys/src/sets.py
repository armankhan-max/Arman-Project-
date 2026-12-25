import sys,os,json,time
sys.path.insert(0,os.path.dirname(__file__))
from kit import *
import numpy as np
S='./work/'
# ------------ light rigs
def lr(kind):
    if kind=='sunset':
        light('SUN',(0,0,10),4.6,'#ffb066',(math.radians(66),0,math.radians(-58)),.03); world('#c98fb4',.75)
    elif kind=='night':
        light('SUN',(0,0,10),1.5,'#9db8ff',(math.radians(48),0,math.radians(-35)),.05); world('#4a63c4',.95)
    elif kind=='dusk':
        light('SUN',(0,0,10),1.0,'#ffa27a',(math.radians(75),0,math.radians(-58)),.05); world('#7b6cc4',.62)
    elif kind=='morning':
        light('SUN',(0,0,10),4.2,'#fff0cf',(math.radians(48),0,math.radians(50)),.03); world('#a9d4f5',.9)
    elif kind=='memory':
        light('SUN',(0,0,10),4.8,'#ffc98a',(math.radians(60),0,math.radians(-50)),.05); world('#e0b89a',.9)
def lamp_post(x,y,on,hole=True,h=5.0):
    g=mat('#2d5a57',.4,metal=.3); cyl((x,y,.25),.2,.5,g,r2=.13); cyl((x,y,h/2),.075,h,g); 
    rod((x,y,h),(x-.9,y,h+.35),.055,g); 
    lx=x-1.0; lz=h+.22
    cyl((lx,y,lz+.2),.1,.16,g); cyl((lx,y,lz+.08),.42,.16,g,r2=.12)
    if on:
        ball((lx,y,lz-.14),.27,mat('#ffe2a0',.2,9),sub=4); light('POINT',(lx,y,lz-.55),420,'#ffcf87',size=.25)
    else:
        # glass globe with a baseball sized bite out of the camera side (-y)
        me=bpy.data.meshes.new('g'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=.28)
        if hole:
            from mathutils import noise as N
            c=Vector((-.06,-.27,0))
            bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co-c).length<.13+.05*N.noise(v.co*14)],context='VERTS')
        bm.to_mesh(me); bm.free(); obj(me,mat('#f3e6cf',.15),(lx,y,lz-.14),smooth=True)
        if hole:
            ball((lx,y,lz-.14),.262,mat('#231a33',.9),sub=4)
            dk=mat('#4a3a5c',.4)
            for a in range(7):
                an=a*.9+.3; p0=Vector((lx-.06+math.cos(an)*.13,y-.275+.02,lz-.14+math.sin(an)*.13)); p1=p0+Vector((math.cos(an)*.09,.035,math.sin(an)*.09)); rod(p0,p1,.004,dk,seg=5)
def truck(x,y):
    w=mat('#fff3e0',.35); p=mat('#f58fb0',.35); t=mat('#37b0a6',.35)
    box((x,y,1.45),(1.9,3.6,1.9),w,bev=.1); box((x,y,.75),(1.94,3.64,.5),p,bev=.05); box((x,y-2.15,1.0),(1.8,.95,1.0),w,bev=.12); box((x,y-1.95,1.65),(1.7,.5,.75),mat('#7fc6d8',.1),bev=.08)
    for s in(-1,1):
        for yy in(-1.9,1.2): cyl((x+s*.85,y+yy,.36),.36,.24,mat('#33263a',.8),(0,math.pi/2,0)); cyl((x+s*.98,y+yy,.36),.17,.03,mat('#f3e6cf',.3),(0,math.pi/2,0))
    fx=x+.96
    box((fx,y+.2,1.75),(.05,1.7,.95),mat('#3a2a4d',.6)); box((fx+.18,y+.2,1.24),(.4,1.85,.07),t)
    for i in range(8): box((fx+.32,y-.72+i*.262,2.36),(.75,.262,.04),p if i%2 else w,(0,.42,0),bev=0)
    for i,c in enumerate(['#ffd25a','#f2674b','#37b0a6']): box((fx+.01,y-1.2+.0,1.1+i*.3),(.03,.4,.22),mat(c,.5))
    cyl((x,y+.6,2.75),.16,.7,mat('#d9924e',.7),r2=.01,rot=(math.pi,0,0)); ball((x,y+.6,3.2),.33,p,noise=.1); ball((x,y+.6,3.5),.24,w,noise=.1); ball((x,y+.6,3.75),.09,mat('#e23b3b',.3))
    rod((x,y-.9,2.4),(x,y-.9,2.7),.03,t); cyl((x,y-1.05,2.75),.16,.35,t,(math.pi/2,0,0),r2=.05)
def hills(col='#6d9a5a',far='#a77a9a'):
    for x,y,r,s in((-30,95,34,.32),(22,100,40,.3),(70,90,34,.34),(-78,100,40,.3)): ball((x,y,-2),r,mat(col,.95,kind='grass'),sc=(1,.6,s),sub=4)
    for x,y,r,s in((-70,170,60,.42),(30,190,80,.4),(120,170,60,.4)): ball((x,y,-3),r,mat(far,.95),sc=(1,.5,s),sub=4)
def bigtree_far(x,y):
    """the treehouse as seen from the street"""
    cyl((x,y,5),1.1,10,mat('#6b4630',kind='woodz'),r2=.8)
    for i in range(9):
        a=i*.7; ball((x+math.cos(a)*3.4,y+math.sin(a)*2.2,10+1.6*math.sin(i*1.9)),2.3,mat('#3f8a52',.9,kind='rough'),noise=.35,sub=4)
    ball((x,y,12.5),3,mat('#469659',.9,kind='rough'),noise=.35,sub=4)
    cs=['#e8573d','#e0a03c','#2f9d94','#c9783e','#8a5a9e','#f0c24b']
    for i in range(13):
        a=i*2.4; box((x+math.cos(a)*1.5,y-.9+math.sin(a)*.6,3.0+i*.62),(1.5,1.3,1.1),mat(cs[i%6],.7,kind='wood'),(0,0,(R.random()-.5)*.3)); box((x+math.cos(a)*1.5,y-1.58+math.sin(a)*.6,3.05+i*.62),(.45,.08,.45),mat('#ffd98a',.3,2.2))
    ladder((x-.3,y-2.0,0),(x-.2,y-1.5,3))
def street(lk,truck_on=False,tables=False,wagon=False,ok=False):
    lr(lk); night=lk in('night',); lit=lk in('night','dusk')
    g='#69a552'
    box((0,40,-.1),(220,160,.2),mat(g,.95,kind='grass'),bev=0)
    box((0,12,.005),(7,64,.02),mat('#7a6a86',.9,kind='rough'),bev=0); cyl((0,40,.004),7.5,.022,mat('#7a6a86',.9,kind='rough'),seg=48)
    for i in range(12): box((0,-14+i*4.4,.02),(.14,1.7,.012),mat('#ffd98a',.8),bev=0)
    for s in(-1,1):
        box((s*3.62,8,.07),(.24,60,.16),mat('#e2cfc0',.9))
        for i in range(30): box((s*4.6,-14+i*1.8,.05),(1.7,1.76,.12),mat('#dcc6b6',.9,kind='rough'))
    cols=[('#f3c66b','#8a4a5e','#2f8f86'),('#7cc0b5','#7a4a63','#e8573d'),('#f0967a','#5b5a86','#fff1da'),('#f7e3bd','#a4573a','#37b0a6'),('#b99ad0','#5d4a70','#f0c24b'),('#8fb7dc','#8a4a5e','#e8573d')]
    k=0
    for yy in(-4,8,20,32):
        for s in(-1,1):
            c=cols[k%6]; house(s*9.2,yy,-s,c[0],c[1],door=c[2],lit=lit); k+=1
            fence(s*5.75,yy-4.6,s*5.75,yy-1.2); fence(s*5.75,yy+1.2,s*5.75,yy+4.6)
            box((s*7,yy,.03),(2.6,1.3,.08),mat('#dcc6b6',.9)); 
            tree(s*7.0,yy+6,4.6+R.random(),R.choice(['#4a9156','#5b9e4a','#3f8a52']),1.35)
            bush(s*8.2-s*1.2,yy-3,.45); bush(s*6.7,yy+3,.4)
            rod((s*5.5,yy+1.6,0),(s*5.5,yy+1.6,1.0),.04,mat('#6b4630')); box((s*5.5,yy+1.6,1.1),(.42,.2,.24),mat(c[2],.4))
    for x in range(-46,47,6): tree(x+R.random()*2,54+R.random()*5,6,R.choice(['#4a9156','#3f8a52','#5b9e4a']),2.4)
    hills()
    lamp_post(4.4,15,on=lit,hole=not(lit or ok or lk=='morning'))
    if lk!='sunset' and lit:
        for yy in(-2,28): lamp_post(4.4,yy,on=True)
        for yy in(4,21): lamp_post(-3.9,yy,on=True)
    if truck_on: truck(-2.5,9)
    if wagon: pass
    # litter: hydrant, sticks, ball
    cyl((-4.0,2.2,.35),.12,.7,mat('#e23b3b',.35)); ball((-4.0,2.2,.72),.13,mat('#e23b3b',.35)); rod((-4.2,2.2,.45),(-3.8,2.2,.45),.05,mat('#e23b3b',.35))
    if tables:
        for i in range(9):
            y=2.5+i*2.45; box((0,y,.78),(1.5,2.44,.07),mat('#fff1da',.8),bev=.01); 
            for s in(-1,1): box((s*.76,y,.66),(.015,2.44,.25),mat('#fff1da',.9),bev=0); box((s*.7,y+1,.38),(.07,.07,.76),mat('#b9703f'))
            box((0,y,.82),(.4,2.44,.012),mat('#e8573d',.9),bev=0)
            for s in(-1,1):
                for j in(-1,0,1):
                    yy=y+j*.8; cyl((s*.48,yy,.825),.15,.02,mat('#fffaf0',.3)); ball((s*.48,yy,.84),.09,mat('#f0c860',.6),sc=(1,1,.6),noise=.3); ball((s*.48,yy,.9),.045,mat('#d8452f',.5),sub=2)
                    box((s*.3,yy,.825),(.02,.16,.01),mat('#c9ccd6',.3,metal=.8),bev=0); cyl((s*.62,yy+.25,.88),.035,.12,mat('#7fc6d8',.15))
            cyl((0,y,.9),.05,.16,mat('#37b0a6',.3)); ball((0,y,1.02),.1,mat('#ffd25a',.8),noise=.4)
        for i in range(8): bulbs((-3.9,1+i*3.6,4.0),(4.4,1.4+i*3.6,4.1),16,.8)
        for i in range(9):
            for s in(-1,1): rod((s*3.9,1+i*3.6,0),(s*3.9,1+i*3.6,4.1),.035,mat('#6b4630'))
    box((-6.2,1.5,0),(.1,.1,.1),mat('#6b4630'))
def treehouse(lk,plain=False):
    lr(lk); lit=lk!='morning'
    box((0,30,-.1),(200,140,.2),mat('#69a552',.95,kind='grass'),bev=0); hills()
    tk=mat('#7a4f36',kind='woodz',scale=.6)
    cyl((0,6,5.5),1.7,11,tk,r2=1.1,seg=40)
    for a in range(7):
        an=a*.9; rod((math.cos(an)*1.2,6+math.sin(an)*1.2,1.1),(math.cos(an)*3.1,6+math.sin(an)*2.8,-.1),.42,tk,r2=.12)
    for (p,q,r) in (((0,6,8),(-5,6.5,12),.6),((0,6,8.5),(5.4,6,12.5),.6),((0,6,9),(.5,7,15),.8),((0,6,6.5),(4.6,5.4,8.8),.4),((0,6,6),(-4.8,5.6,8.4),.4)): rod(p,q,r,tk,r2=r*.4)
    if plain:
        light('AREA',(-7,-9,11),2600,'#a9bcff',size=6,target=(0,6,6)); light('AREA',(4,-6,3),260,'#ffd9a8',size=3,target=(0,5,2))
        for (x,y,z,r) in ((-5,6.5,12.4,3),(5.4,6,13,3),(.5,7,15.5,3.4),(0,9,12,3.5),(-2.6,8,14,3),(3,8,14.5,3),(4.8,5.6,9.6,1.8),(-4.9,5.8,9.2,1.8)): ball((x,y,z),r,mat('#3f8a52',.9,kind='rough'),noise=.35,sub=5)
        for i in range(3): box((.12*(i-1),4.12-.02*i,2.0+.62*i),(2.7-.3*i,.12,.40),mat(['#d9a86a','#c98d56','#e0b57a'][i],kind='wood'),(0,(.07,-.10,.05)[i],0)); [ball((.12*(i-1)+sx*(1.1-.13*i),4.04,2.0+.62*i),.045,mat('#5a5a66',.4)) for sx in(-1,1)]
        rod((1.15,4.0,3.2),(1.25,3.7,.75),.035,mat('#e6cf9a')); ball((1.25,3.7,.72),.09,mat('#e6cf9a')); ball((1.25,3.7,1.3),.06,mat('#e6cf9a'))
    else:
        for (x,y,z,r) in ((-7,8.5,14,3),(7.4,8,14.6,3),(.5,8.6,18.4,3.4),(-3.6,9.6,17,3),(4,9.6,17.4,3),(8.0,8.4,10.4,2.0),(-8.2,8.6,10,2.0),(0,11,13,4)): ball((x,y,z),r,mat('#3f8a52',.9,kind='rough'),noise=.35,sub=5)
        cs=['#e8573d','#e0a03c','#2f9d94','#c9783e','#8a5a9e','#f0c24b','#d9805a','#5a9ec0']
        spots=[(-2.6,4.2,2.9),(2.7,4.3,3.3),(0,4.0,4.9),(-4.6,4.8,5.0),(4.9,4.9,5.6),(-2.4,4.2,6.8),(2.5,4.2,7.2),(-5.2,5.2,7.6),(5.6,5.4,8.0),(0,4.2,9.0),(-3.2,4.8,9.2),(3.4,4.8,9.6),(-1.2,4.8,11.2),(1.7,4.8,11.6),(-5.0,5.8,10.4),(5.4,5.8,10.8),(0,5.2,13.2)]
        for i,(x,y,z) in enumerate(spots):
            m=mat(cs[i%8],.75,kind='wood'); w=2.0+.3*(i%3); 
            box((x,y,z),(w+.9,2.4,.12),mat('#a4703f',kind='wood'))
            for s in(-1,1): rod((x+s*w*.35,y,z),(x*.35,5.6,z-1.4),.08,mat('#6b4630'))
            box((x,y+.3,z+.8),(w,1.7,1.5),m,(0,0,.02*(i%3-1)))
            for j in range(6): box((x,y-.56,z+.15+j*.25),(w+.02,.02,.02),mat('#4a2f2a'),bev=0)
            prism([(x-w/2-.3,z+1.5),(x+w/2+.3,z+1.5),(x+(.5 if i%2 else -.4),z+2.25)],y-.85,y+1.4,mat(cs[(i+3)%8],.8,kind='wood'))
            box((x-w*.2,y-.57,z+.85),(.62,.08,.62),mat('#fff1da')); box((x-w*.2,y-.6,z+.85),(.5,.06,.5),mat('#ffd080',.3,3.2)); box((x-w*.2,y-.64,z+.85),(.04,.03,.5),mat('#fff1da')); 
            box((x+w*.25,y-.57,z+.62),(.5,.06,1.1),mat('#5a3a30',kind='woodz'))
            for s in range(int((w+.9)/.3)+1): rod((x-(w+.9)/2+s*.3,y-1.18,z),(x-(w+.9)/2+s*.3,y-1.18,z+.5),.025,mat('#c98d56'),seg=6)
            rod((x-(w+.9)/2,y-1.18,z+.5),(x+(w+.9)/2,y-1.18,z+.5),.03,mat('#c98d56'))
        for i in range(26):
            a=R.choice(spots); b=R.choice(spots)
            if .9<b[2]-a[2]<3.6 and abs(a[0]-b[0])<3.5: ladder((a[0]+R.uniform(-.8,.8),a[1]-1.25,a[2]),(b[0]+R.uniform(-.8,.8),b[1]-1.22,b[2]))
        ladder((-3.3,2.6,0),(-3.0,3.0,2.95)); ladder((3.4,2.5,0),(3.2,3.1,3.3)); ladder((.7,2.4,0),(.5,2.75,4.9))
        for a,b in(((-6,3.4,7),(6,3.6,7.6)),((-5,3.2,4.4),(5.5,3.4,5)),((-4,3.6,10.6),(5,3.8,11.2)),((-7,3,3),(-2,3,2.7))): bulbs(a,b,22,.7)
        rod((5.6,3.4,5.9),(5.7,2.7,1.2),.03,mat('#d9b98a')); cyl((5.7,2.7,.9),.5,.26,mat('#33263a',.8),(math.pi/2,0,0))
        # sign
        box((-1.0,2.2,1.05),(.09,.09,2.1),mat('#6b4630',kind='woodz')); box((-1.0,2.12,1.75),(1.9,.07,1.0),mat('#c98d56',kind='wood'),(0,.05,0))
        o=quad([(-1.92,2.075,1.29),(-.08,2.075,1.2),(-.08,2.075,2.2),(-1.92,2.075,2.29)],imgmat(S+'bg/sign.png'))
        if lit:
            for x,z in((-2,3.8),(3,4.4),(0,5.9)): light('POINT',(x,2.4,z),60,'#ffb45e',size=.3)
        for x in(-6.5,7,-9,10): bush(x,3+R.random()*2,.8)
        for i in range(7): cereal(R.uniform(-5,5),R.uniform(.8,2.2),0,R.random()*3,R.choice(cs))
        cyl((3.9,1.2,.18),.3,.16,mat('#33263a'),(1.2,0,.3))
    for x in range(-60,61,7): tree(x+R.random()*3,34+R.random()*9,7,R.choice(['#4a9156','#5b9e4a','#3f8a52']),2.6)
    fence(-16,16,-4,18); fence(5,18,18,16)
def bunk():
    room(9,13,4.6,wall='#d99a5b',wall2='#c07a45',floor='#a4623c',planks=True,win=[(0,2.6,2.0,1.9)])
    world('#caa0b4',.5); light('SUN',(0,0,10),4.5,'#ffae5e',target=(0,-30,-12),size=.03); 
    cs=['#e8573d','#2f9d94','#f0c24b','#5a7fc0','#8a5a9e','#e58fa8','#5b9e4a']
    k=0
    for s in(-1,1):
        for j in range(6):
            y=1.0+j*2.05; x=s*3.55
            for xx in(-.85,.85):
                for yy in(-.45,.45): box((x+xx,y+yy*2-.0,2.1),(.09,.09,4.2),mat('#8a5636',kind='woodz'))
            for z in(.45,1.55,2.65,3.7):
                box((x,y,z),(1.75,1.85,.1),mat('#b9703f',kind='wood')); box((x,y,z+.13),(1.65,1.75,.17),mat('#fff1da',.9),bev=.05)
                box((x-s*.02,y-.2,z+.2),(1.68,1.3,.14),mat(cs[k%7],.95),bev=.06); ball((x,y+.68,z+.27),.3,mat('#fff6e4',.95),sc=(1.8,.7,.45)); k+=1
            if j%2==0: ladder((s*2.62,y-.7,0),(s*2.68,y-.5,3.9),.4)
    clock((0,12.9,4.05),.3); 
    for y in(2,5.5,9): bulbs((-2.6,y,4.3),(2.6,y,4.3),12,.45)
    for x,y in((0,3),(0,7),(0,10.5)): light('POINT',(x,y,3.5),75,'#ffbf73',size=.4)
    box((0,5.5,.02),(2.4,6,.03),mat('#2f8f86',.95)); box((0,5.5,.025),(2.0,5.6,.03),mat('#e8b04a',.95))
    for i in range(12): cereal(R.uniform(-2.3,2.3),R.uniform(1,11),0,R.random()*3,R.choice(cs))
    for x,y,c in((-1.9,2.2,'#e23b3b'),(1.7,4.1,'#f3e6cf'),(1.2,8,'#ffd25a')): ball((x,y,.14),.14,mat(c,.6))
def kitchen(variant='tree'):
    if variant=='tree':
        room(7,4.6,3.2,wall='#e6b06a',wall2='#c9783e',floor='#a4623c',planks=True,win=[(.4,1.95,1.7,1.2)]); cab='#2f8f86'; 
        world('#caa0b4',.55); light('SUN',(0,0,10),4.2,'#ffae5e',target=(-6,-30,-14),size=.03)
        light('POINT',(0,1.6,2.7),95,'#ffc983',size=.3)
    elif variant=='1952':
        room(7,4.6,3.2,wall='#f6e6b8',wall2='#8fc2b2',floor='#a4623c',checker=['#f7ecd6','#7fae9f'],win=[(.4,1.95,1.7,1.2)]); cab='#f3efe0'
        world('#4a5aa8',.45); light('POINT',(0,1.6,2.7),170,'#ffd49a',size=.3)
    else:
        room(7,4.6,3.2,wall='#f3cf94',wall2='#2f7f7a',floor='#a4623c',win=[(.4,1.95,1.7,1.2)]); cab='#d9583c'
        world('#3a4a98',.45); light('POINT',(0,1.0,2.6),190,'#ffc47e',size=.35)
    for i in range(5):
        x=-1.9+i*.92; box((x+.4,4.25,.45),(.88,.62,.86),mat(cab,.45)); box((x+.4,3.92,.45),(.72,.03,.66),mat(cab,.35)); ball((x+.7,3.89,.62),.03,mat('#f0c24b',.3,metal=1))
    box((.45,4.22,.92),(4.75,.72,.07),mat('#f7e6cb',.35)); 
    for i,x in enumerate((-1.75,2.0,2.75)): box((x+.05,4.4,2.35),(.72,.36,.95),mat(cab,.45)); box((x+.05,4.2,2.35),(.58,.03,.78),mat(cab,.35))
    curtain(.4,1.95,1.7,1.2,4.5,'#e8573d' if variant!='1952' else '#e0a03c')
    rod((.4,4.35,.95),(.4,4.35,1.25),.02,mat('#c9ccd6',.2,metal=1)); rod((.4,4.35,1.25),(.4,4.15,1.25),.02,mat('#c9ccd6',.2,metal=1)); box((.4,4.2,.95),(.7,.45,.03),mat('#c9ccd6',.25,metal=.8))
    # stove, fridge
    box((-2.35,4.2,.47),(.82,.7,.94),mat('#fff1da',.3)); box((-2.35,3.83,.42),(.6,.03,.42),mat('#33263a',.2)); 
    for a in(-.2,.2): cyl((-2.35+a,4.2,.95),.12,.02,mat('#33263a')); 
    cyl((-2.55,4.2,1.08),.14,.2,mat('#e23b3b',.25)); ball((-2.15,4.2,1.06),.12,mat('#37b0a6',.25)); 
    box((3.05,4.15,.95),(.8,.75,1.9),mat('#8fd0c0' if variant!='tree' else '#e0a03c',.25),bev=.08); rod((2.72,3.75,1.0),(2.72,3.75,1.5),.02,mat('#c9ccd6',.2,metal=1))
    clock((-1.0,4.55,2.45),.24,hm=(7,42) if variant=='tree' else (8,5))
    if variant=='tree':
        for i in range(16): cereal(-1.4+(i%8)*.45,4.2,.96+(i//8)*.0,R.uniform(-.3,.3),R.choice(['#e8573d','#2f9d94','#f0c24b','#5a7fc0','#8a5a9e'])) if abs(-1.4+(i%8)*.45-.4)>.5 else None
        for i in range(10): cereal(-2.6+i*.12-(i//4)*.4,3.2-(i%3)*.25,(i//4)*.34,R.uniform(-.4,.4),R.choice(['#e8573d','#2f9d94','#f0c24b','#5a7fc0']))
        table(1.2,2.0,2.0,1.0,.74); 
        for x in(.6,1.2,1.8): bowl(x,2.0,.77,R.choice(['#2f9d94','#e8573d','#f0c24b']))
        
        # height door frame
        fx=-1.95
        box((-3.42,1.6,1.1),(.16,1.3,2.2),mat('#4a2f2a')); 
        bulbs((-3.3,3.6,2.95),(3.3,3.6,2.95),18,.35)
    else:
        table(.2,1.9,2.2,1.15,.74,'#b9703f',cloth='#e8573d' if variant!='1952' else '#8fb7dc')
        cyl((.2,1.9,2.95),.012,.5,mat('#33263a')); cyl((.2,1.9,2.6),.36,.22,mat('#e8573d' if variant!='1952' else '#fff1da',.4),r2=.1); ball((.2,1.9,2.52),.1,mat('#ffe2a0',.2,7))
        for x,y,r in((-.65,1.7,math.pi/2),(1.1,1.9,-math.pi/2),(.2,2.7,0)): chair(-1.25 if x<0 else (1.65 if x>1 else .2),y,r)
        if variant=='home':
            cyl((.2,2.0,.86),.24,.12,mat('#37b0a6',.25),r2=.3); ball((.2,2.0,.93),.24,mat('#f0c860',.6),sc=(1,1,.5),noise=.4); 
            for a in range(5): ball((.2+math.cos(a*1.3)*.1,2.0+math.sin(a*1.3)*.1,1.03),.05,mat('#a8432f',.6),sub=2)
            for x,y in((-.55,1.9),(.95,1.9),(.2,1.5)): cyl((x,y,.79),.17,.02,mat('#fffaf0',.3)); ball((x,y,.81),.1,mat('#f0c860',.6),sc=(1,1,.6),noise=.3); ball((x,y,.87),.05,mat('#d8452f',.5),sub=2); cyl((x+.24,y+.12,.86),.04,.14,mat('#7fc6d8',.15))
        else:
            cyl((.2,1.9,.81),.2,.05,mat('#c9ccd6',.3),r2=.24); cyl((.2,1.9,.85),.22,.05,mat('#d9924e',.7)); 
            for a in range(5): box((.2,1.9,.88),(.42,.03,.015),mat('#eab06a'),(0,0,a*.63),bev=0)
            cyl((-.4,1.8,.79),.14,.02,mat('#fffaf0',.3))
            o=quad([(-2.98,4.53,1.35),(-2.1,4.53,1.35),(-2.1,4.53,2.45),(-2.98,4.53,2.45)],imgmat(S+'bg/calendar.png'))
def doorframe():
    """close view of the kitchen door frame covered in pencil marks (wall faces camera)"""
    room(6,3,3.2,wall='#e6b06a',wall2='#c9783e',floor='#a4623c',planks=True,win=[(1.9,1.8,1.1,1.1)])
    world('#caa0b4',.6); light('SUN',(0,0,10),4.0,'#ffae5e',target=(-8,-30,-12),size=.03); light('POINT',(-.6,-.2,2.7),70,'#ffc983',size=.4)
    box((-.2,2.98,1.1),(1.1,.1,2.2),mat('#7a4a5a',.9)); m=mat('#fff1da',.6)
    for s in(-1,1): box((-.2+s*.65,2.9,1.13),(.26,.14,2.26),m)
    box((-.2,2.9,2.32),(1.75,.16,.22),m)
    r2=random.Random(3)
    for i in range(46): box((.45+r2.uniform(-.03,.03),2.82,.95+r2.random()*.55),(r2.uniform(.1,.2),.006,.008),mat(r2.choice(['#6b5a7a','#4a6a9a','#a4573a','#3a2a4d'])),(0,r2.uniform(-.05,.05),0),bev=0)
    for i in range(11): box((-.85,2.82,.52+i*.083),(.2,.006,.014),mat('#e23b3b'),bev=0)
    clock((-1.75,2.93,2.3),.26); cereal(1.6,2.7,1.18,.1); cereal(2.0,2.7,1.18,-.2,'#2f9d94'); curtain(1.9,1.8,1.1,1.1,2.9)
def bathroom():
    room(4.4,3.2,2.9,wall='#f3d9b0',wall2='#2f8f86',floor='#a4623c',checker=['#fff1da','#e8573d'],split=1.4,win=[(1.2,1.95,.8,.8)])
    world('#caa0b4',.6); light('SUN',(0,0,10),3.5,'#ffae5e',target=(-8,-30,-14),size=.03); light('POINT',(0,.8,2.5),60,'#ffe0b0',size=.3)
    for i in range(40): box((-2.0+(i%20)*.21,3.14,.2+(i//20)*.6),(.2,.02,.56),mat('#37a096',.25))
    box((1.0,2.45,.33),(1.9,.95,.66),mat('#fffaf0',.2),bev=.15); box((1.0,2.45,.67),(1.7,.75,.02),mat('#7fd0dc',.08)); [box((1.0+a,2.45,.68),(.1,.95,.1),mat('#fffaf0',.2),bev=.04) for a in(-.92,.92)]; box((1.0,1.98,.68),(1.9,.1,.1),mat('#fffaf0',.2),bev=.04); ball((.7,2.4,.75),.1,mat('#ffc93c',.4)); rod((-1.3,3.05,1.75),(-.3,3.05,1.75),.02,mat('#c9ccd6',.2,metal=1))
    box((-.8,3.02,1.35),(.6,.04,.8),mat('#b98a5e',.98,kind='rough')); 
    for i in range(5): ball((-.95+R.random()*.35,2.99,1.05+R.random()*.6),.05,mat('#7a9a4a',.9),sc=(1,.3,1),sub=2)
    clock((-1.7,3.1,2.3),.2)
def castle(lk='sunset'):
    lr(lk); box((0,30,-.1),(200,140,.2),mat('#69a552',.95,kind='grass'),bev=0); hills()
    c=mat('#cf9a62',.9,kind='rough'); d=mat('#b07f4c',.9); 
    def tower(x,y,r,h):
        box((x,y,h/2),(r*2,r*2,h),c); 
        for i in range(4):
            for j in range(4):
                if i in(0,3) or j in(0,3): 
                    if (i+j)%2==0: box((x-r+r*2*(i+.5)/4,y-r+r*2*(j+.5)/4,h+.15),(r/2,r/2,.32),c)
        box((x,y-r-.01,h*.72),(.5,.02,.8),mat('#5a3a30')); 
        for z in np.arange(.9,h,.95): box((x,y-r-.005,z),(r*2,.012,.09),mat('#e6c79a',.4),bev=0)
        rod((x,y,h),(x,y,h+1.5),.03,mat('#6b4630')); prism([(x,h+1.05),(x,h+1.5),(x+.75,h+1.28)],y-.01,y+.01,mat(R.choice(['#e8573d','#2f9d94','#f58fb0']),.8))
    tower(-3.2,7,.9,4.2); tower(3.2,7,.9,4.2); tower(0,9.5,1.2,6.6); tower(-1.55,6.6,.5,2.9); tower(1.55,6.6,.5,2.9)
    box((0,7,1.2),(6.4,.5,2.4),c); box((0,6.72,.95),(1.5,.04,1.9),mat('#5a3a30')); box((0,6.6,.1),(1.5,1.2,.08),mat('#a4703f',kind='wood'),(.12,0,0))
    for i in range(13): box((-3+i*.5,7,2.55),(.28,.5,.3),c) if i%2 else None
    for x in(-2.3,2.3): box((x,6.73,1.5),(.7,.02,.5),mat('#e6c79a',.5))
    # cannon
    cyl((2.6,3.6,.75),.24,1.5,mat('#3a3550',.35,metal=.5),(math.radians(62),0,math.radians(28)),r2=.2); 
    for s in(-1,1): cyl((2.6+s*.32,3.95,.42),.42,.1,mat('#a4573a',kind='wood'),(0,math.pi/2,math.radians(28)))
    bigtree_far(-11,22); 
    for x in range(-60,61,7): tree(x+R.random()*3,38+R.random()*9,7,R.choice(['#4a9156','#5b9e4a','#3f8a52']),2.6)
    fence(-14,15,-5,16); fence(5,16,16,15); bush(-5.5,6,.7); bush(5.8,6.2,.7)
def treetop(lk='sunset'):
    lr(lk)
    box((0,120,-24),(400,260,.2),mat('#5e9450',.95,kind='grass'),bev=0)
    rr=random.Random(5)
    cs=['#f3c66b','#7cc0b5','#f0967a','#f7e3bd','#b99ad0','#8fb7dc']; rf=['#8a4a5e','#7a4a63','#5b5a86','#a4573a']
    for i in range(150):
        x=rr.uniform(-85,85); y=rr.uniform(22,150); 
        w=rr.uniform(3,4.4); m=mat(cs[i%6],.8); z=-24
        box((x,y,z+1.6),(w,w*.9,3.2),m,bev=0); prism([(x-w/2-.3,z+3.2),(x+w/2+.3,z+3.2),(x,z+5)],y-w*.5,y+w*.5,mat(rf[i%4],.85))
        box((x-.6,y-w*.46,z+1.3),(.8,.06,1.9),mat('#ffd98a',.3,7)); ball((x+.6,y-w*.5,z+2.2),.34,mat('#ffe2a0',.2,16),sub=2)
    for i in range(130):
        x=rr.uniform(-90,90); y=rr.uniform(18,150); ball((x,y,-22.5),rr.uniform(1.2,2.4),mat(rr.choice(['#4a9156','#3f8a52','#5b9e4a']),.9),sub=2,noise=.3)
    for x,y,r,s in((-70,190,60,.42),(30,210,80,.4),(120,190,60,.4)): ball((x,y,-26),r,mat('#a77a9a',.95),sc=(1,.5,s),sub=4)
    # crow's nest
    for i in range(12): box((-1.7+i*.31,2.2,-.06),(.3,2.6,.09),mat('#b9793f',kind='wood',scale=.7),(math.pi/2*0,0,0))
    for i in range(9): rod((-1.8+i*.45,3.4,0),(-1.8+i*.45,3.4,.85),.035,mat('#c98d56'),seg=8)
    rod((-1.9,3.4,.85),(1.9,3.4,.85),.045,mat('#c98d56')); rod((-1.9,3.4,.45),(1.9,3.4,.45),.03,mat('#c98d56'))
    rod((-1.9,3.4,0),(-1.9,3.4,2.9),.06,mat('#8a5636')); prism([(-1.9,2.25),(-1.9,2.9),(-.75,2.58)],3.39,3.41,mat('#e8573d',.8))
    for x,y,z,r in((-3.4,3.2,-.6,1.4),(3.4,3.0,-.5,1.5),(-3.0,1.2,-1.2,1.3),(3.4,.8,-1.2,1.3),(-4.6,4.5,-1.4,1.6),(4.8,4.6,-1.4,1.7)): ball((x,y,z),r,mat('#469659',.9,kind='rough'),noise=.4,sub=4)
    bulbs((-1.9,3.4,2.8),(3.2,3.2,1.6),16,.5)
def hall():
    """meeting hall: inside of the trunk, tiers of benches"""
    world('#b48aa8',.4); fl=mat('#a4623c',kind='wood')
    for i in range(60): box((0,-3+i*.28,-.02),(22,.27,.05),fl,bev=.006)
    n=28
    for i in range(n):
        a=math.pi*(i+.5)/n; r=11; box((math.cos(a)*r,4+math.sin(a)*r*.9,5),(1.35,.3,10),mat(['#b9703f','#a4623c','#c9824a'][i%3],kind='woodz'),(0,0,a+math.pi/2))
    for t in range(6):
        r=4.6+t*1.0
        for i in range(24):
            a=math.pi*(i+.5)/24; box((math.cos(a)*r,4+math.sin(a)*r*.9,.28+t*.55),(r*math.pi/24*1.02,.9,.1),mat('#d08a50',kind='wood'),(0,0,a+math.pi/2)); box((math.cos(a)*(r-.42),4+math.sin(a)*(r-.42)*.9,.0+t*.55),(r*math.pi/24*1.02,.06,.55),mat('#8a5636',kind='wood'),(0,0,a+math.pi/2))
    clock((0,13.55,5.6),.6)
    for i in range(6): bulbs((-8,2+i*1.7,7.4),(8,2+i*1.7,7.4),24,1.0,r=.07)
    for x,y in((-4,3),(4,3),(0,8),(0,1)): light('POINT',(x,y,6.2),330,'#ffbf73',size=.5)
    box((0,3.2,.35),(1.5,.9,.7),mat('#2f8f86',kind='wood')); box((0,3.2,.72),(1.65,1.05,.06),mat('#e0a03c',kind='wood'))
    prism([(-3.0,6.4),(-1.6,6.4),(-2.3,5.4)],13.4,13.42,mat('#e8573d')); prism([(1.6,6.4),(3.0,6.4),(2.3,5.4)],13.4,13.42,mat('#2f9d94'))
def porch(lk):
    lr(lk); lit=lk!='morning'
    box((0,20,-.1),(160,120,.2),mat('#69a552',.95,kind='grass'),bev=0)
    w=mat('#8fc2d8',.8); tr=mat('#fff4e2',.6)
    for i in range(24): box((0,5.0,.45+i*.16),(9.5,.12,.158),w,(.06,0,0),bev=.004)
    box((0,5.2,2.3),(9.5,.2,4.6),w)
    box((0,3.9,.2),(7,2.3,.4),mat('#c79b72',kind='wood')); 
    for i in range(3): box((0,2.65-.3*i,.33-.13*i),(2.0,.34,.13),mat('#c79b72',kind='wood'))
    for x in(-3.3,-1.15,1.15,3.3): box((x,2.95,1.75),(.15,.15,2.75),tr)
    box((0,3.9,3.2),(7.3,2.6,.16),tr); prism([(2.3,3.28),(5.2,3.28),(5.2,4.3)],-3.9,3.9,mat('#8a4a5e',.85,kind='rough'),axis='x')
    for a,b in((-3.3,-1.15),(1.15,3.3)):
        rod((a,2.95,1.15),(b,2.95,1.15),.04,tr)
        for i in range(1,9): rod((a+(b-a)*i/9,2.95,.4),(a+(b-a)*i/9,2.95,1.15),.025,tr,seg=6)
    box((0,4.9,1.5),(1.25,.12,2.3),tr); box((0,4.84,1.45),(1.0,.08,2.1),mat('#e8573d',.4)); box((0,4.79,1.95),(.62,.03,.75),mat('#ffd98a',.3,3 if lit else .4)); ball((.38,4.77,1.35),.05,mat('#f0c24b',.3,metal=1))
    for x in(-2.3,2.3): box((x,4.86,1.85),(1.45,.12,1.45),tr); box((x,4.82,1.85),(1.25,.1,1.25),mat('#ffd08a',.3,2.6 if lit else .4)); box((x,4.76,1.85),(.05,.05,1.25),tr); box((x,4.76,1.85),(1.25,.05,.05),tr); box((x,4.7,1.02),(1.5,.3,.2),mat('#a4573a')); [ball((x-.55+k*.22,4.66,1.2),.12,mat(R.choice(['#f2674b','#ffd25a','#f59fc0']),.8),sub=2) for k in range(6)]
    cyl((.85,4.78,2.2),.07,.2,mat('#33263a')); ball((.85,4.74,2.08),.11,mat('#ffe2a0',.2,14 if lit else .5)); 
    if lit: light('POINT',(.7,4.3,2.3),130,'#ffc47a',size=.12); light('POINT',(0,3.6,2.9),60,'#ffc47a',size=.2)
    box((0,-.5,.02),(1.5,5.4,.06),mat('#dcc6b6',.9,kind='rough'))
    for x in(-3.6,3.6): bush(x,2.2,.55); bush(x*1.4,2.3,.6)
    fence(-8,-.4,-1.1,-.4); fence(1.1,-.4,8,-.4); tree(-7,4,6,'#3f8a52',2); tree(7.4,5,6,'#4a9156',2)
    rod((1.6,3.7,.4),(1.6,3.7,.45),.3,mat('#37b0a6',.4)); cyl((2.3,4.0,.62),.2,.4,mat('#d9805a',.8),r2=.26); ball((2.3,4.0,1.0),.3,mat('#4a9156',.9),noise=.4)
def flashyard():
    """1950s-ish back fences, boys coming over"""
    lr('sunset'); box((0,30,-.1),(200,140,.2),mat('#69a552',.95,kind='grass'),bev=0); hills()
    cols=[('#f3c66b','#8a4a5e'),('#7cc0b5','#7a4a63'),('#f0967a','#5b5a86'),('#8fb7dc','#a4573a')]
    for i,x in enumerate((-15,-5,5,15)):
        c=cols[i]; w=7; box((x,17,1.8),(w,6,3.6),mat(c[0],.8)); prism([(x-w/2-.4,3.6),(x+w/2+.4,3.6),(x,6)],13.6,20.4,mat(c[1],.85,kind='rough'))
        for a in(-1.7,1.7): box((x+a,13.95,2.0),(1.3,.1,1.3),mat('#fff4e2')); box((x+a,13.9,2.0),(1.1,.1,1.1),mat('#ffd98a',.3,1.6)); box((x+a,13.84,2),(.05,.05,1.1),mat('#fff4e2'))
        box((x,13.95,1.1),(1.1,.1,2.2),mat('#fff4e2')); box((x,13.9,1.1),(.9,.1,2.0),mat('#c8452f'))
    fence(-22,8,22,8,'#c98d56',1.35,.2)
    for x in(-10,0,10): tree(x,11,5.6,'#4a9156',1.7); bush(x+3,8.8,.6)
    rod((-6,5.6,0),(-6,5.6,2.1),.05,mat('#fff4e2')); rod((-1.5,5.6,0),(-1.5,5.6,2.1),.05,mat('#fff4e2')); rod((-6,5.6,2.05),(-1.5,5.6,2.05),.01,mat('#fff4e2'))
    for i,c in enumerate(['#e8573d','#fff6e4','#5a7fc0','#f0c24b']): box((-5.3+i*1.05,5.6,1.7),(.7,.03,.7),mat(c,.95))
SETS={
 'street':lambda:street('sunset'),'street_ok':lambda:street('sunset',ok=True),'street_truck':lambda:street('sunset',truck_on=True),'street_night':lambda:street('night',truck_on=True),'street_morning':lambda:street('morning'),
 'street_dinner':lambda:street('dusk',tables=True),
 'tree':lambda:treehouse('sunset'),'tree_plain':lambda:treehouse('night',plain=True),
 'bunk':bunk,'kitchen':lambda:kitchen('tree'),'k1952':lambda:kitchen('1952'),'home':lambda:kitchen('home'),'door':doorframe,'bath':bathroom,'castle':castle,'top':treetop,'hall':hall,
 'porch':lambda:porch('night'),'porch_dusk':lambda:porch('dusk'),'yard':flashyard,
}
# cam: set:name -> loc,target,fov(horizontal deg)
STC={'wide':((-.6,-9,2.1),(.4,14,2.2),52),'light':((1.2,7.2,1.5),(3.2,15,4.0),46),'side':((-3.0,3.0,1.5),(7,9.5,1.7),50),'left':((3.0,2.0,1.5),(-7,9.5,1.7),50),'lamp':((3.1,12.2,4.7),(3.45,15,5.0),44)}
CAMS={'street':STC,'street_ok':{k:STC[k] for k in('wide','light','lamp')},'street_night':{k:STC[k] for k in('wide','light','side','left','lamp')},'street_morning':{k:STC[k] for k in('wide','side')},
 'street_truck':{'truck':((2.9,5.4,1.55),(-2.4,9.3,1.6),48),'far':STC['wide']},
 'street_dinner':{'wide':((-.0,-3.4,2.7),(0,12,1.5),56),'side':((-3.3,2.2,1.6),(1.2,7.5,1.35),54)},
 'tree':{'wide':((0,-15.5,2.6),(0,6,7.0),62),'base':((.4,-4.2,1.5),(.0,6,2.0),58),'sign':((-.9,-.9,1.55),(-.85,2.2,1.7),62)},
 'tree_plain':{'wide':((0,-9.5,1.9),(0,6,4.8),58),'base':((.6,-2.4,1.45),(0,5,1.7),58)},
 'bunk':{'wide':((0,-1.9,1.9),(0,8,1.9),66),'low':((-1.2,-.4,1.3),(1.6,8,1.8),60),'clock':((0,9.4,3.6),(0,13,3.9),42)},
 'kitchen':{'wide':((0,-2.9,1.6),(0,4,1.35),62),'close':((.3,-.9,1.45),(-.4,4.5,1.5),54),'clock':((-1.0,3.0,2.35),(-1.0,4.6,2.42),50)},
 'k1952':{'wide':((0,-2.9,1.6),(0,4,1.35),62),'cal':((-2.2,2.6,1.75),(-2.5,4.6,1.85),50)},
 'home':{'wide':((0,-2.9,1.6),(0,4,1.3),62),'close':((-.4,-.8,1.4),(.4,4.5,1.35),54)},
 'door':{'wide':((.1,-2.2,1.35),(-.1,3,1.35),54)},
 'bath':{'wide':((0,-2.0,1.5),(0,3,1.35),56)},
 'castle':{'wide':((0,-5.5,1.7),(0,8,3.0),60),'low':((1.0,.2,1.3),(-.5,7,2.7),58)},
 'top':{'wide':((0,-3.0,1.7),(0,10,1.15),64)},
 'hall':{'wide':((0,-3.5,2.4),(0,8,2.6),70),'floor':((-1.0,-.6,1.4),(.6,7,1.8),62)},
 'porch':{'wide':((0,-5.2,1.7),(0,4,1.75),56),'close':((-.5,-1.2,1.55),(.2,5,1.6),54)},
 'porch_dusk':{'wide':((0,-5.2,1.7),(0,4,1.75),56)},
 'yard':{'wide':((0,-3.5,1.8),(0,10,2.1),60)},
}
def render(setname,cams=None,res=(2304,1296),spp=20,out=S+'bg/raw/'):
    global R
    R.seed(7); reset(); SETS[setname]()
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05
    s.cycles.max_bounces=5; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=2; s.cycles.sample_clamp_indirect=4; s.cycles.caustics_reflective=False
    s.render.film_transparent=True; s.render.resolution_x,s.render.resolution_y=res; s.render.use_persistent_data=True
    s.view_layers[0].use_pass_z=True
    im=s.render.image_settings
    if hasattr(im,'media_type'): im.media_type='MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'
    os.makedirs(out,exist_ok=True)
    for cn,(loc,tg,fov) in CAMS[setname].items():
        if cams and cn not in cams: continue
        t=time.time()
        cd=bpy.data.cameras.new('c'); cd.lens_unit='FOV'; cd.angle=math.radians(fov); cd.clip_end=2000; cd.clip_start=.05
        c=bpy.data.objects.new('c',cd); s.collection.objects.link(c); c.location=loc; q=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y'); c.rotation_euler=q.to_euler(); s.camera=c
        f=out+f'{setname}.{cn}'; s.render.filepath=f+'.exr'; bpy.ops.render.render(write_still=True)
        json.dump(dict(loc=loc,rot=[list(r) for r in q.to_matrix()],fov=fov),open(f+'.json','w'))
        print('RENDERED',setname,cn,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    a=sys.argv[1:]; lo='lo' in a; a=[x for x in a if x!='lo']
    for x in (a or SETS):
        n,_,c=x.partition('.')
        try: render(n,[c] if c else None,*(((800,450),8,S+'bg/lo/') if lo else ()))
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAILED',n,flush=True)
    print('SETSDONE')
