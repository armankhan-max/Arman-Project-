from b3 import *
import sys,os,time
W='wood'
def kitchen(v):
    night=v=='night'
    room(6.4,4.6,2.8,mat('#f3cf93' if not night else '#e8c79a'),mat('#f5e3c4','checker',.35,1.2,'#c8563a'),wains=mat('#4d9a93','tile',.4,3,'#3b7f79'))
    window(0,2.3,1.15,1.7,1.15,'night' if night else 'day',curt=mat('#e8593b',rough=.9))
    cab=mat('#2f8f8a','plain',.4); cd=mat('#25736f'); top=mat('#d99a5b',W,.35)
    for x,w in((-2.35,1.1),(-.55,2.3),(1.75,.0),(2.65,1.1)):
        if w:
            box(x,1.98,.08,w,.6,.8,cab); box(x,1.95,.88,w+.04,.68,.06,top)
            n=max(1,round(w/.55))
            for i in range(n): xx=x-w/2+w*(i+.5)/n; box(xx,1.665,.14,w/n-.06,.03,.68,cd,.015); sph(xx+.18,1.63,.68,.025,'#f2c14e')
    box(1.35,1.96,0,.86,.68,.92,'#f7efe0',.04); box(1.35,1.6,.2,.62,.03,.42,'#3a3440'); box(1.35,1.6,.7,.7,.04,.04,'#c9ced4')
    for i in(-1,1):
        for j in(-1,1): cyl(1.35+i*.2,1.95+j*.16,.92,.13,.015,'#2a2732'); 
    for i in range(4): cyl(1.08+i*.18,1.6,.82,.03,.04,'#e8593b',rot=(90,0,0))
    cyl(1.55,2.1,.935,.14,.14,'#e0a030'); cyl(1.55,2.1,1.07,.145,.02,'#c98a20')
    box(1.35,2.05,1.95,.95,.5,.3,'#c9ced4',.05); box(1.35,2.12,2.2,.4,.35,.6,'#c9ced4')
    for x,w in((-2.35,1.1),(2.65,1.1)): 
        box(x,2.1,1.65,w,.38,.85,cab); 
        for i in(-1,1): box(x+i*w/4,1.9,1.69,w/2-.05,.03,.77,cd,.015); sph(x+i*.06,1.87,1.8,.02,'#f2c14e')
    box(-2.75,1.0,0,.8,.8,1.95,'#f2e9d8',.08); box(-2.34,1.0,1.2,.02,.74,.02,'#b8b0a0'); box(-2.32,.72,1.35,.03,.04,.4,'#c9ced4')
    cyl(-.9,1.95,.94,.09,.18,'#4a78b8',.07); sph(-.9,1.95,1.14,.03,'#f2c14e'); cyl(-1.3,1.95,.94,.07,.2,'#f2c14e'); 
    for i in range(5): cyl(-1.3+R.uniform(-.03,.03),1.95,1.05,.008,.32,'#b98a5c',rot=(R.uniform(-12,12),R.uniform(-12,12),0),v=8)
    box(.35,1.9,.94,.4,.28,.03,mat('#b9743c',W)); sph(.3,1.9,1.02,.06,'#e8434f'); sph(.42,1.93,1.02,.055,'#f2a03d'); box(-.2,1.92,.94,.3,.2,.2,'#e8593b',.05)
    plant(-.45,2.18,.0001); cyl(-.5,2.2,1.12,.06,.1,'#c9653a',.08)
    for i in range(6): sph(-.5+R.uniform(-.08,.08),2.18,1.27+R.uniform(0,.1),.05,'#4f9a4c',sub=2)
    table(-.2,.1,1.9,.95,.76,mat('#c07a3f',W,.4)); box(-.2,.1,.762,.5,.96,.006,'#f6ead2',0); 
    for i in(-1,1): box(-.2+i*.18,.1,.766,.04,.96,.004,'#d8452e',0)
    cyl(-.2,.15,.77,.06,.2,'#4f9d94',.04); 
    for i in range(6): a=i; cyl(-.2,.15,.9,.007,.3,'#4a8a3c',rot=(12*math.cos(a),12*math.sin(a),0),v=6); sph(-.2+.06*math.sin(a),.15-.06*math.cos(a),1.22+.03*(i%3),.045,R.choice(['#ffd84d','#fff4e0','#f28ab2']),sub=2)
    cyl(-.75,0,.77,.09,.05,'#fff8e8',.13); cyl(.35,-.05,.77,.05,.11,'#e8593b')
    chair(-1.4,.1,mat('#d98a45',W),90); chair(1.0,.1,mat('#d98a45',W),-90)
    clock(-1.55,2.28,2.15); picture(2.0,2.28,1.1,.01,.01)
    cyl(-.2,.1,2.1,.38,.26,mat('#e8593b'),.08); cyl(-.2,.1,2.3,.01,.5,'#333333'); sph(-.2,.1,2.12,.09,mat('#fff2c8',e=8))
    if night: world('#1a2450',e=.35); point(-.2,.1,2.0,'#ffb060',95); area(0,2.0,1.8,(0,-1,0),1.4,'#5b7dff',30); area(-1,-2.2,2.4,(0,1,1),2,'#4a62c0',22)
    else: world('#ffe6c4',e=.55); area(.2,2.1,1.9,(0,-1.5,0),1.6,'#ffe9c0',120); area(-2,-2.2,2.6,(0,1,1),2.5,'#ffd9a8',120); point(-.2,.1,2.0,'#ffc07a',30)
    return dict(w=((0,-2.9,1.35),(0,2,1.12),26),s=((1.0,-.9,1.35),(1.3,2,1.15),32),t=((-.4,-2.2,1.25),(-.3,2,1.1),36))
def bedroom(v):
    dawn=v=='dawn'; night=v!='day'
    room(5.6,4.4,2.7,mat('#5d6fb0' if not dawn else '#d9a88c'),mat('#a8683c','planks',.45),base='#e8dcc8')
    window(1.35,2.2,1.0,1.5,1.25,'dawn' if dawn else 'night',curt=mat('#d8693e' if not dawn else '#5f9a8a',rough=.9))
    bed(-.9,1.1,1.7,2.1,mat('#d8533c' if not dawn else '#4f8f9a',rough=.9),wood=mat('#8a5230',W))
    for x in(-2.15,.25): box(x,1.9,0,.5,.45,.55,mat('#9a6238',W),.03); box(x,1.66,.3,.4,.02,.16,'#7a4a2a')
    lamp(-2.15,1.9,.55,.35,e=28,r=.14); cyl(.2,1.85,.55,.05,.1,'#4f9d94'); picture(-.95,2.19,1.55,.9,.6,1); picture(-2.3,2.19,1.5,.4,.5,0)
    shelf(2.45,1.95,.6,1.0,mat('#9a6238',W),2); plant(2.35,.9,.9); box(.6,-.3,0,2.4,1.5,.02,mat('#e0b070','noise',.95,4,'#c98a50'),0)
    armchair(2.1,.1,mat('#e0a03d',rough=.9),-60,.9)
    if dawn: world('#8a90c8',e=.5); area(1.35,2.0,1.7,(-.5,-1,0),1.4,'#ffb890',90)
    else: world('#24306a',e=.5); area(1.35,2.0,1.7,(-.5,-1,0),1.4,'#7090ff',75); area(1,-2,2.4,(0,1,.8),2,'#5868c8',30)
    return dict(w=((.3,-3.0,1.35),(.1,2,1.05),28),b=((-.9,-1.4,1.35),(-.9,2,.95),30))
def maternity(v):
    room(6,4.4,2.8,mat('#f6c9a0'),mat('#e8d8b8','tile',.3,1.6,'#c9b48c'),wains='#7fb8a4')
    window(-.9,2.2,1.15,1.9,1.2,'day',curt=mat('#f28f6a',rough=.9)); bed(1.6,1.0,1.1,2.1,mat('#7fc0c8',rough=.9),hosp=True)
    cyl(2.5,1.9,0,.025,1.9,'#dfe5ea'); box(.75,1.9,0,.45,.4,.7,'#fbf3e2'); cyl(.75,1.9,.7,.06,.18,'#5b7db1',.045)
    for i in range(9): sph(.75+R.uniform(-.13,.13),1.88+R.uniform(-.08,.08),1.0+R.uniform(0,.18),.06,R.choice(['#f28ab2','#ffd84d','#ffffff','#e8593b'] if 0 else ['#f28ab2','#ffd84d','#ffffff','#e8593b']),sub=2)
    # cot
    for a in(-1,1):
        for b in(-1,1): cyl(-1.2+a*.38,.55+b*.24,0,.018,.75,'#dfe5ea')
    box(-1.2,.55,.72,.85,.55,.05,'#dfe5ea'); box(-1.2,.82,.75,.85,.02,.26,mat('#cfeeff','glass')); box(-1.2,.55,.77,.78,.48,.08,'#ffffff',.04)
    picture(1.6,2.19,1.5,.8,.55,1); clock(.35,2.18,2.2); plant(-2.5,1.7,1.1,'#e8b04a'); chair(-2.3,.5,mat('#c9823f',W),70)
    for i in range(3): sph(2.6-.18*i,2.0,2.2-.1*(i%2),.15,['#f28f6a','#f4c95d','#7fc0c8'][i],sc=(1,1,1.2)); cyl(2.6-.18*i,2.0,1.2,.004,.9,'#ffffff' if 0 else '#ffffff',v=6)
    world('#ffe6cc',e=.65); area(-.9,2,1.8,(0,-1,.3),1.8,'#fff0cc',130); area(1.5,-2,2.6,(0,1,1),2.4,'#ffd9b8',110)
    return dict(w=((0,-3,1.35),(0,2,1.12),27),c=((-1.2,-1.4,1.4),(-1.0,2,1.05),34))
def garden(v):
    spring=v=='spring'; world('#6fb8ee','#ffe9c4',1.0)
    box(0,8,-.1,60,34,.1,mat('#7cb84e','grass',.95,.5,'#5b9a3e'),0); grass(-6,6,-2.6,5,26000,'#7fbf50'); flowers(-6,6,-1.5,5,90)
    hill(-9,24,13,6,4.2,mat('#86b86a','noise',.9,.3)); hill(8,27,17,6,5.2,mat('#79ad74','noise',.9,.3)); hill(0,36,30,6,7,mat('#8fb8a8','noise',.9,.3))
    tree(1.9,3.0,1.25,leaf='#ffb4cc' if spring else '#5da24f',fruit=None if spring else '#d8202c',n=110,spread=1.7)
    house(-4.4,7.2,4.4,4,2.6,'#f3dfb8','#c8603c'); fence(-1.6,8,8.6); tree(6.6,8.6,1.1,leaf='#6aae58'); tree(-9,10,1.4,leaf='#5a9a50')
    bench(1.6 if not v=='broken' else 1.6,1.6,broken=v=='broken'); clouds(5,34,(9,15),(-22,22),1.6)
    if spring:
        for i in range(260): sph(R.uniform(-3,5),R.uniform(-1.8,5),.05,.035,mat('#ffc6d8'),sc=(1,1,.3),sub=1)
    sun(48,12,-28,'#ffe2b0',4.2); 
    return dict(w=((0,-4.2,1.5),(0,6,1.6),30),t=((1.9,-3.2,2.6),(1.9,4,3.2),32),b=((1.2,-2.4,1.2),(1.4,5,1.1),36))
def cabinet(v):
    room(5.6,4.2,2.7,mat('#e9d6b0'),mat('#b98254','planks',.4),wains='#3f7f86')
    window(-1.5,2.1,1.1,1.4,1.2,'day'); 
    for i in range(9): box(-1.5,1.98,1.2+i*.12,1.35,.05,.012,'#fff4e0',0,(25,0,0))
    box(.9,2.05,1.2,1.7,.08,1.0,'#cfd6dc',.03); box(.9,2.0,1.28,1.55,.02,.84,mat('#e4f4ff',e=1.6),0)
    table(-.2,.5,1.9,.85,.76,mat('#a8683c',W,.35)); box(-.8,.5,.77,.42,.3,.03,'#ffffff',.005); box(.45,.62,.77,.06,.05,.12,'#333a4a'); box(.45,.62,.88,.56,.04,.36,'#333a4a',.02); cyl(-.15,.6,.77,.05,.13,'#4f9d94')
    for i in range(4): cyl(-.15+.02*i,.6,.8,.007,.2,['#e8593b','#f2c14e','#5b7db1','#4a9a4c'][i],rot=(0,-8+5*i,0),v=6)
    shelf(2.4,1.9,.7,2.0,mat('#a8683c',W),5); plant(-2.45,1.6,1.15); picture(-.25,2.09,1.45,.5,.65,2)
    chair(-1.4,-.3,mat('#4f8f9a'),200); 
    world('#ffeacc',e=.55); area(-1.5,1.9,1.8,(0,-1,0),1.5,'#fff2d0',110); area(1.5,-2,2.5,(0,1,1),2.2,'#ffdcb0',90)
    return dict(w=((0,-2.8,1.35),(0,2,1.12),27),x=((.9,-1.2,1.5),(.9,2,1.5),34))
def pool(v):
    world('#58b4f0','#d8f4ff',1.0); box(0,3.4,-.6,14,6,.1,mat('#4cc4dc','tile',.3,1.2,'#e8fbff'),0); box(0,3.4,-.12,14,6,.05,mat('#38b4d4','water',s=1.2),0)
    box(0,-1.6,-.1,16,4,.12,mat('#f4e2c0','tile',.5,1,'#d8c09a')); box(0,.42,-.04,14.4,.3,.12,'#ffffff',.04); box(0,8,-.1,20,3.2,.14,mat('#f4e2c0','tile',.5,1,'#d8c09a'))
    for i in(-1.8,.2,2.2):
        for k in range(12): sph(i,.9+k*.45,-.04,.07,'#e8434f' if k%2 else '#ffffff',sub=2)
    fence(-9,9,9.6,1.1); 
    for x in(-6,-3.2,3.4,6.4): tree(x,11.5,1.2,leaf='#5aa858',n=45)
    for x,c in((-4.4,'#e8593b'),(4.6,'#f2c14e')): cyl(x,7.6,0,.03,2.2,'#fff4e0'); cyl(x,7.6,2.0,1.1,.5,c,.02,v=10); box(x+.8,7.5,.2,.6,1.6,.1,'#ffffff',.04)
    cyl(5.2,-.3,0,.04,1.0,'#cfd6dc'); cyl(4.7,-.3,0,.04,1.0,'#cfd6dc'); clouds(5,30,(8,14),(-20,20),1.6); sun(45,15,-30,'#fff0c8',4.5)
    return dict(w=((0,-4,1.5),(0,4,.9),28))
def reef(v):
    world('#1a78b8','#0a3a70',.8); box(0,6,-.1,40,30,.1,mat('#d8c890','noise',.95,1.5,'#b8a470'),0)
    for i in range(60):
        x,y=R.uniform(-8,8),R.uniform(1.5,12)
        if abs(x)<1.2 and y<4: continue
        c=R.choice(['#f2705a','#f29ab8','#f2c14e','#9a6ad0','#4fc0a0']); k=R.random()
        if k<.4:
            for j in range(6): cyl(x+R.uniform(-.2,.2),y,0,.05,R.uniform(.3,.9),c,.07,rot=(R.uniform(-25,25),R.uniform(-25,25),0),v=10)
        elif k<.7: sph(x,y,.1,R.uniform(.2,.5),mat(c,'noise',.9,8),rough=.08)
        else: cyl(x,y,0,.1,.35,c,.4,v=20)
    for i in range(9): sph(R.uniform(-10,10),R.uniform(7,16),.2,R.uniform(.8,1.8),mat('#5a7a90','noise',.95,2),rough=.12,sc=(1.2,1,.9))
    for i in range(24): x,y,z=R.uniform(-6,6),R.uniform(4,10),R.uniform(1,3.6); c=R.choice(['#ffd84d','#ff8a4a','#8ae0ff']); sph(x,y,z,.11,mat(c,e=.3),sc=(1.6,.4,.9)); cyl(x+.2,y,z-.07,.09,.14,mat(c,e=.3),.01,rot=(0,-90,0),v=4)
    area(-1,3,9,(0,4,0),5,'#a8ecff',1500); area(3,8,8,(0,8,0),4,'#8ad8ff',900); area(0,-3,3,(0,4,1),4,'#4aa8e8',260)
    return dict(w=((0,-4,1.6),(0,6,1.7),28))
def mountain(v):
    world('#5aa8e8','#ffe2b8',1.0); box(0,20,-.3,120,90,.1,mat('#7fb054','grass',.95,.4,'#5f9440'),0)
    for x,y,rx,h in((-16,52,16,19),(10,60,20,25),(30,54,15,16),(-36,56,18,15),(0,72,34,17)):
        o=cyl(x,y,-1,rx,h,mat('#8c93ad','noise',.95,.12,'#6a7090'),.3,v=11); o2=cyl(x,y,-1+h*.66,rx*.36,h*.35,mat('#fbfaff','noise',.8,.2,'#dfe6f8'),.2,v=11)
    for i in range(46):
        x=R.choice([-1,1])*R.uniform(4.6,22); pine(x,R.uniform(6,36),R.uniform(1.2,2.4))
    road=mat('#6a6a7c','noise',.9,2,'#5c5c6e'); box(0,8,-.21,5.2,40,.04,road,0)
    for k in range(10): box(0,-6+k*3,-.165,.12,1.3,.01,'#fff4e0',0)
    for a in(-1,1): box(a*2.4,8,-.165,.1,40,.01,'#fff4e0',0)
    for k in range(12):
        for a in(-1,1): box(a*2.9,-3+k*2.4,-.2,.18,.18,.6,'#fff4e0'); box(a*2.9,-3+k*2.4,.2,.19,.19,.12,'#e8434f')
    grass(-9,-3,-3,8,9000,'#86bf52'); grass(3,9,-3,8,9000,'#86bf52'); flowers(-8,-3.2,-2,7,50); flowers(3.2,8,-2,7,50); clouds(6,64,(19,30),(-46,46),3.2); sun(50,18,-35,'#ffe0a8',4.4)
    if v=='finish':
        for a in(-1,1): box(a*2.9,5,-.2,.35,.35,3.7,'#e8434f',.04)
        box(0,5,3.3,6.4,.4,.75,mat('#ffffff'),.04)
        for i in range(16):
            for j in range(2):
                if (i+j)%2: box(-3+i*.4,4.79,3.32+j*.36,.4,.02,.36,'#22222e',0)
        for i in range(13): sph(-3+i*.5,5,4.15,.17,['#f2c14e','#4f9d94','#e8593b'][i%3])
        for a in(-1,1):
            for k in range(8): box(a*3.3,-2+k*1.0,-.2,.05,.9,.9,['#4f9d94','#f2c14e'][k%2])
    return dict(w=((0,-5,1.6),(0,12,2.2),28))
def locker(v):
    room(5,4,2.6,mat('#7d8fb5','tile',.4,3,'#66779c'),mat('#8a93a8','tile',.3,1.5,'#6a7388'),base='#4a5470')
    for i in range(9):
        c='#3f6f9a' if i%2 else '#4a7ca8'; x=-2.2+i*.5; box(x,1.8,.1,.48,.4,1.9,c,.02)
        for k in range(4): box(x,1.59,1.6+k*.06,.28,.01,.02,'#26405c',0)
        cyl(x+.16,1.58,1.0,.025,.03,'#dfe5ea',rot=(90,0,0))
    box(0,.7,.42,3.2,.4,.07,mat('#c98a50',W)); 
    for a in(-1.2,1.2): box(a,.7,0,.08,.36,.42,'#3a4256')
    box(-.9,.7,.49,.4,.26,.02,'#fff4e0'); box(0,1.2,2.5,2.2,.3,.06,mat('#eaf6ff',e=5),0); world('#5870a8',e=.35); area(0,.8,2.4,(0,.6,0),2,'#cfe4ff',80,.4); area(-2,-1.8,2.2,(0,1,.6),1.6,'#8098e0',45); area(2.2,-1.5,1.4,(0,1,.8),1,'#ffb070',22)
    return dict(w=((0,-2.6,1.3),(0,2,1.1),28))
def salon(v):
    day=v=='day'
    room(6,4.6,2.8,mat('#d8895a' if not day else '#eac48e'),mat('#a8683c','planks',.4),wains=mat('#7a4a30',W))
    window(-1.5,2.3,1.05,1.5,1.25,'day' if day else 'night',curt=mat('#4f8a72',rough=.9))
    armchair(.75,1.1,mat('#3f7f6a',rough=.9),-12); armchair(-1.6,1.2,mat('#c8603c',rough=.9),25)
    shelf(2.4,2.05,1.0,2.1,mat('#8a5230',W),5); lamp(1.55,1.75,0,1.55,e=75 if not day else 25,r=.24); 
    box(.1,.6,0,3.4,1.9,.02,mat('#c8483c','checker',.95,2.2,'#e8b060'),0); table(-.35,.6,.8,.5,.46,mat('#a8683c',W)); cyl(-.45,.6,.46,.05,.09,'#fff8e8'); box(-.15,.6,.46,.26,.18,.04,'#5b7db1')
    picture(.35,2.29,1.55,.5,.62,3); picture(.95,2.29,1.7,.42,.42,1); picture(-.3,2.29,1.7,.45,.45,3); plant(-2.6,1.8,1.2); clock(1.55,2.28,2.25,.16)
    if day: world('#ffe6c4',e=.55); area(-1.5,2.1,1.8,(0,-1,0),1.6,'#ffeec8',130); area(2,-2,2.6,(0,1,1),2.4,'#ffd0a0',90)
    else: world('#38305a',e=.45); area(-1.5,2.1,1.8,(0,-1,0),1.4,'#6a80ff',40); area(2,-2,2.6,(0,1,1),2.4,'#ff9a60',45)
    return dict(w=((0,-3,1.3),(0,2,1.1),27),c=((.75,-1.2,1.35),(.75,2,1.15),34))
def hospital(v):
    kid=v=='kid'; dawn=v=='dawn'
    room(5.8,4.4,2.7,mat('#3f6f9a' if not dawn else '#e8b48c'),mat('#5a84a8' if not dawn else '#d8b890','tile',.25,1.5,'#46698a' if not dawn else '#c09a70'),wains='#2f5a80' if not dawn else '#5fa09a',base='#9ab8cc')
    window(.95,2.2,1.1,1.9,1.2,'night' if not dawn else 'dawn',curt=mat('#3a8a9a' if not kid else '#f2a65a',rough=.9)); bed(-1.35,.9,1.1,2.1,mat('#4aa8c8' if not kid else '#f2b04a',rough=.9),hosp=True)
    box(-1.35,2.16,1.45,1.5,.06,.25,mat('#d9a06a',W)); box(-1.35,2.1,1.72,1.3,.05,.06,mat('#eaf8ff',e=6),0)
    cyl(-2.25,1.6,0,.02,2.0,'#dfe5ea'); box(-2.25,1.6,1.98,.3,.02,.02,'#dfe5ea'); box(-2.35,1.6,1.7,.14,.05,.24,mat('#e8f6ff'),.03); box(-.45,1.95,0,.45,.4,.7,'#dfe5ea'); lamp(-.45,1.95,.7,.32,e=26 if not dawn else 8,r=.13)
    box(-2.45,1.95,1.35,.5,.12,.36,'#28303e',.03); box(-2.45,1.88,1.38,.44,.01,.3,mat('#0e2a2a',e=.3),0)
    for i in range(14): h=[0,0,0,.05,-.03,.12,-.06,0,0,0,.04,0,0,0][i]; box(-2.64+i*.03,1.87,1.52+h,.03,.005,.012,mat('#4affa0',e=6),0)
    chair(.3,.7,mat('#d98a45',W),20,'#e8593b'); curtain(2.6,1.2,.1,1.3,2.4,mat('#3f8fa8' if not kid else '#7fc0b0',rough=.9),8); plant(2.0,1.9,.8)
    if kid:
        for i,c in enumerate(('#f2705a','#f4c95d','#7fd0b0')): sph(-2.5+i*.0+.12*i,.6,2.0+.12*(i%2),.14,c,sc=(1,1,1.2))
        sph(-.45,1.75,.0+.2,.18,'#c98a50'); sph(-.45,1.7,.47,.13,'#c98a50'); sph(-.55,1.7,.58,.045,'#c98a50'); sph(-.35,1.7,.58,.045,'#c98a50')
        for i in range(7): sph(-2.2+i*.42,2.18,2.35-.08*math.sin(i*1.05+.5),.05,mat(['#ffd84d','#ff8a6a','#8ae0ff'][i%3],e=3),sub=2)
    if dawn: world('#ffd0b0',e=.6); area(.95,2.0,1.8,(-.5,-1,0),1.7,'#ffc890',130); area(-1,-2,2.4,(0,1,.8),2.2,'#ffd8c0',70)
    else: world('#1e3a70',e=.5); area(.95,2.0,1.8,(-.5,-1,0),1.6,'#6a9aff',85); area(1.5,-2,2.4,(0,1,.8),2.2,'#4a80d0' if not kid else '#ffb070',50)
    return dict(w=((0,-2.9,1.35),(0,2,1.05),27),b=((-1.1,-1.3,1.45),(-1.05,2,1.0),33))
def corridor(v):
    box(0,4,-.1,4.4,14,.1,mat('#7fb0c0','tile',.12,1.4,'#6a9aac'),0); wl=mat('#d8e4e0'); wn='#3f8f92'
    for a in(-1,1):
        box(a*2.25,4,0,.1,14,2.7,wl,0); box(a*2.2,4,0,.04,14,1.0,wn,0); box(a*2.14,4,1.0,.12,14,.08,mat('#c98a50',W))
        for y in(3.2,7): box(a*2.18,y,0,.06,1.1,2.1,mat('#d9954f',W)); box(a*2.14,y,1.3,.03,.35,.45,mat('#cfeeff',e=.7),0)
    box(0,11,0,4.5,.1,2.7,wl,0); 
    for a in(-1,1): box(a*.62,10.9,0,1.2,.08,2.2,mat('#4f9d94')); box(a*.62,10.84,1.2,.4,.02,.6,mat('#e4f8ff',e=2.5),0); box(a*.12,10.82,.9,.04,.05,.35,'#dfe5ea')
    box(0,4,2.7,4.4,14,.1,'#eef2ee',0)
    for y in(0,3,6,9): box(0,y,2.66,1.4,.5,.05,mat('#f4fcff',e=7),0)
    for i in range(3): box(-1.85,.9+i*.62,.4,.5,.55,.07,'#e8793b',.03); box(-2.1,.9+i*.62,.45,.06,.55,.5,'#e8793b',.03); cyl(-1.85,.9+i*.62,0,.03,.4,'#8a93a0')
    plant(1.8,1.2,1.0); world('#8ab0d0',e=.3); area(0,-2,2.2,(0,2,1),2,'#a8d0ff',40)
    return dict(w=((0,-2.6,1.35),(0,6,1.2),26))
def surgery(v):
    room(6,4.6,2.9,mat('#2f7f86','tile',.3,2,'#256a70'),mat('#3a7a88','tile',.2,1.2,'#2f6674'),base='#8fc0c0')
    for a,b in((-.9,1.0),(.9,1.4)):
        cyl(a,b,2.25,.5,.16,'#e8f0f0',.42); cyl(a,b,2.24,.42,.02,mat('#f4fcff',e=14)); cyl(a,b,2.4,.03,.6,'#cfd6dc'); point(a,b,2.0,'#e8fbff',55,.3)
    for x in(-2.2,2.2):
        box(x,1.8,0,.6,.5,1.0,'#d8e4e8',.03); box(x,1.75,1.1,.75,.1,.5,'#1e2836',.03); box(x,1.69,1.14,.67,.01,.42,mat('#0a3038',e=.6),0)
        for k,c in enumerate(('#4affa0','#ffd84d','#ff6a6a')):
            for i in range(18): box(x-.3+i*.035,1.68,1.23+k*.12+.05*math.sin(i*1.3+k)*(i%5==0 or i%5==1),.036,.005,.012,mat(c,e=6),0)
        for k in range(3): box(x,1.54,.15+k*.28,.5,.02,.22,'#b8c8d0')
    box(0,2.25,1.2,1.7,.05,.9,mat('#dff4ff',e=1.4),0); cyl(-1.4,1.6,0,.02,2.0,'#dfe5ea'); box(-1.4,1.6,1.7,.14,.05,.24,'#e8f6ff',.03)
    world('#1e5060',e=.45); area(0,-2.2,2.6,(0,1,1),2.4,'#8ad8e0',55)
    return dict(w=((0,-2.9,1.35),(0,2,1.2),27))
def nightroad(v):
    world('#101c50','#4a4a98',.7); box(0,20,-.1,90,60,.1,mat('#1f3a48','grass',.95,.5,'#182c3c'),0); box(0,4,-.09,60,4.6,.1,mat('#3a3f5a','noise',.8,1.5,'#30344c'),0)
    for k in range(16): box(-24+k*3.2,4,.012,1.5,.12,.01,mat('#fff0c0',e=.4),0)
    box(0,6.6,.2,60,.06,.25,'#8a93a8')
    for k in range(20): box(-24+k*2.5,6.65,-.1,.08,.08,.5,'#8a93a8')
    for x,y,rx,h in((-14,38,16,5),(6,42,20,7),(26,38,14,5)): hill(x,y,rx,5,h,mat('#22305e','noise',.95,.3))
    for i in range(40): pine(R.uniform(-22,22),R.uniform(9,20),R.uniform(1,2),'#1f4a4a')
    for x in(-9,-3,3,9): cyl(x,7.2,0,.05,3.6,'#4a5270'); box(x,6.9,3.55,.1,.8,.06,'#4a5270'); box(x,6.6,3.5,.2,.4,.05,mat('#ffd890',e=14),0); point(x,6.5,3.3,'#ffc070',110,.2)
    cyl(7,52,14,2.2,.1,mat('#fff6d8',e=3.5),rot=(90,0,0))
    for i in range(130): sph(R.uniform(-45,45),58,R.uniform(9,34),R.uniform(.05,.14),mat('#ffffff',e=5),sub=1)
    for i in range(60): box(R.uniform(-30,-4),32,R.uniform(.5,1.4),.12,.05,.12,mat('#ffd36a',e=5),0)
    sun(55,0,30,'#8aa0ff',.5)
    return dict(w=((0,-6,1.6),(0,8,2.0),30))
def lab(v):
    room(6.4,4.6,2.8,mat('#3a5a9a'),mat('#5a7ab0','tile',.2,1.4,'#4a6698'),base='#a8c0e0',wains='#2c4680')
    for x in(-1.9,1.9): box(x,1.9,0,2.2,.7,.9,'#e4ecf4',.03); box(x,1.88,.9,2.3,.76,.05,'#26364e'); 
    for i in range(4): box(-2.6+i*.48,1.53,.1,.42,.02,.7,'#c4d2e2',.01)
    for i in range(4): box(1.2+i*.48,1.53,.1,.42,.02,.7,'#c4d2e2',.01)
    for i,(x,c) in enumerate(((-2.7,'#ff8a5a'),(-2.45,'#5ad8c0'),(-2.2,'#ffd04a'),(2.5,'#c08aff'),(2.75,'#5ad8ff'))): cyl(x,1.9,.95,.1,.2,mat(c,e=.7),.035); cyl(x,1.9,1.15,.035,.12,mat('#dff4ff','glass'))
    box(-1.2,1.85,.95,.3,.36,.05,'#f4f4f4'); cyl(-1.2,1.95,.98,.04,.42,'#f4f4f4'); cyl(-1.2,1.78,1.15,.045,.32,'#26364e',rot=(-25,0,0)); box(-1.2,1.8,1.12,.24,.2,.03,'#26364e')
    box(0,2.2,1.05,1.9,.08,1.15,'#1a2436',.03); box(0,2.14,1.12,1.76,.01,1.02,mat('#123a68',e=.8),0)
    for i in range(22):
        a=i*.55; x=-.8+i*.076
        for q in(0,math.pi): sph(x,2.12,1.62+.3*math.sin(a+q),.035,mat('#ff9a5a' if q else '#5ae0d0',e=2.6),sc=(1,.3,1),sub=2)
        if i%2: h=.6*math.sin(a); box(x,2.125,1.62-abs(h)/2,.014,.004,abs(h),mat('#dff0ff',e=1),0)
    box(1.5,1.85,.95,.5,.4,.42,'#f0f4f8',.05); box(1.5,1.64,1.05,.36,.01,.2,mat('#5ae0a0',e=1.5),0); shelf(2.75,2.05,.7,.0001,'#ffffff' if 0 else '#ffffff',1,fill=0)
    box(0,1.2,2.72,3,.35,.05,mat('#eaf6ff',e=5),0); world('#2a4a90',e=.5); area(0,-2,2.6,(0,1,1),2.4,'#8ab0ff',65); area(-2.8,-1,1.5,(0,1,1),1,'#ff9a6a',30); plant(-.75,1.95,.0001)
    return dict(w=((0,-2.9,1.4),(0,2,1.25),27))
def restaurant(v):
    room(7,5,3,mat('#a8483c'),mat('#8a5230','planks',.3),wains=mat('#5a3424',W),base='#c98a50')
    window(-2.1,2.5,1.1,1.4,1.4,'night',frame='#5a3424'); window(2.1,2.5,1.1,1.4,1.4,'night',frame='#5a3424'); picture(0,2.49,1.6,.9,.6,0); 
    cyl(0,.6,.7,1.55,.07,'#fff4e0'); cyl(0,.6,.1,1.5,.62,mat('#fff4e0','noise',.9,3),1.56); cyl(0,.6,.77,.05,.16,'#e8c25a',.03); cyl(0,.6,.9,.02,.14,'#fff4e0'); sph(0,.6,1.08,.035,mat('#ffb040',e=20),sc=(1,1,1.8))
    for i in range(8): a=i*math.pi/4+.39; cyl(1.15*math.cos(a),.6+1.15*math.sin(a),.77,.17,.015,'#ffffff'); cyl(.8*math.cos(a+.2),.6+.8*math.sin(a+.2),.77,.03,.14,mat('#c83a4a','glass'))
    for x in(-1.6,0,1.6): cyl(x,.8,2.1,.3,.22,mat('#f2c14e',e=.5),.06); cyl(x,.8,2.3,.01,.7,'#222222'if 0 else '#222222'); point(x,.8,2.0,'#ffb060',55)
    plant(-3.0,2.0,1.2); plant(3.0,2.0,1.2); world('#50304a',e=.4); area(0,-2.3,2.8,(0,1,1),2.6,'#ffb080',60)
    return dict(w=((0,-3.4,1.75),(0,2,1.0),28))
def snow(v):
    world('#7a9ae0','#ffd8c0',.9); sn=mat('#f2f4ff','noise',.7,.6,'#d8e0fa'); box(0,16,-.1,90,60,.1,sn,0)
    for a in(-.35,.35): box(a,6,.0,.14,40,.012,'#b8c4ec',0)
    for i in range(70):
        x=R.choice([-1,1])*R.uniform(2.6,16); pine(x,R.uniform(1,24),R.uniform(1.2,2.6),'#3a6a70','#f6f8ff')
    for x,y,rx,h in((-14,44,18,8),(12,48,22,11)): hill(x,y,rx,6,h,mat('#c8d2f4','noise',.9,.2,'#a8b6e4'))
    for i in range(8): sph(R.uniform(-8,8),R.uniform(-1,5),0,R.uniform(.3,.7),sn,sc=(1.4,1,.5))
    cyl(-8,54,8,2.6,.1,mat('#ffdca0',e=3),rot=(90,0,0)); sun(66,0,40,'#ffc8a0',3.2)
    return dict(w=((0,-5,1.5),(0,12,1.9),28))
def scotland(v):
    world('#8fb4d4','#f4e8d8',1.0); box(0,20,-.1,90,70,.1,mat('#6a9a54','grass',.95,.5,'#4f7f48'),0); grass(-7,7,-3,5,22000,'#7aa858')
    for x,y,rx,h in((-16,44,18,9),(10,50,22,13),(30,42,14,8)): hill(x,y,rx,7,h,mat('#7a9a7a','noise',.95,.2,'#6a7a8a'))
    box(9,24,-.06,24,12,.05,mat('#7ab0d8','water',s=.4),0); house(-3.2,6.6,4.6,3.4,2.3,'#d8d4c8','#5a5f74',shut='#a8452e',door='#2f7f86'); 
    for i in range(26): sph(-7+i*.62,4.4+.2*math.sin(i),.18,R.uniform(.2,.32),mat('#9a98a0','noise',.95,3),rough=.1)
    for i in range(6): x,y=R.uniform(2,8),R.uniform(7,14); sph(x,y,.45,.35,mat('#fbf6ea','noise',.95,8),sc=(1.4,.9,.9),rough=.08); sph(x-.45,y-.1,.6,.13,'#3a3440')
    for i in range(130): sph(R.uniform(-7,7),R.uniform(-1.5,4),.1,.05,R.choice(['#a86ac8','#c88ae0']),sub=1)
    clouds(8,46,(14,22),(-34,34),2.6,'#f4f4fa'); sun(50,10,-30,'#ffeccc',3)
    return dict(w=((0,-4,1.5),(0,8,1.7),29))
def colombia(v):
    world('#f0a878','#ffe0a0',.95); box(0,14,-.1,70,50,.1,mat('#d8b080','noise',.95,1,'#c09868'),0)
    for x,y,rx,h in((-16,44,18,13),(8,50,24,17),(30,42,14,11)): hill(x,y,rx,7,h,mat('#4f9a6a','noise',.95,.2,'#3a7a60'))
    for i,(x,w,r,s) in enumerate((('#f2c14e','#c8603c','#2f7f86',0),('#e8705a','#a8483c','#f2c14e',0),('#5ab0b8','#c8603c','#e8593b',0))): house(-5.2+i*5.0,7.5,4.2,3.4,2.5,x,w,shut=r,door='#7a4a30')
    for x in(-7.6,-.1,7.4): plant(x if x else .1,5.2,1.6,'#c8603c')
    for i in range(9): tree(-14+i*3.6,14,1.1,leaf='#4a9a58',n=36)
    for i in range(24): x=-6+i*.5; box(x,3.8,2.9-.5*math.sin((i%12)/12*math.pi),.26,.02,.26,['#e8434f','#f2c14e','#4f9d94','#f28ab2'][i%4],0,(0,45,0))
    clouds(5,46,(18,26),(-30,30),2.6,'#ffd8b8'); sun(62,0,38,'#ffc080',4)
    return dict(w=((0,-3.6,1.5),(0,8,1.6),29))
def street(v):
    world('#8ab4e8','#ffe4c8',.95); box(0,10,-.1,70,60,.1,mat('#8a8ca0','noise',.9,2,'#7a7c90'),0); box(0,2,-.02,70,5,.1,mat('#e0ccb0','tile',.6,1,'#c4ae90')); box(0,-.6,-.02,70,.25,.14,'#b8b0a8')
    cols=['#f0c890','#e89878','#b8d0c0','#f4e0b8','#d8a8b0','#a8c0dc','#f0b070']
    for i in range(7):
        x=-10.5+i*3.5; c=cols[i]; h=6.5+R.uniform(0,1.6); box(x,6.4,0,3.46,3,h,mat(c,'noise',.9,.6,shade(c,.94)),.02); box(x,4.9,0,3.0,.1,2.2,shade(c,.55)); box(x-.35,4.84,.5,1.9,.05,1.5,mat('#ffe6b0',e=.9),0); box(x+1.05,4.84,0,.75,.06,2.0,mat('#7a4a30',W))
        for k in range(9): box(x-1.4+k*.35,4.5,2.25,.34,.95,.05,['#e8593b','#2f8f8a','#f2b03a'][i%3] if k%2 else '#fff4e0',.0,(22,0,0))
        for a in(-.9,.9):
            for z in(3.2,5.0): box(x+a,4.88,z,.8,.06,1.2,mat('#a8d0f0',e=.5),0); box(x+a,4.85,z+.55,.8,.05,.05,'#ffffff'); box(x+a,4.75,z-.12,.95,.25,.1,'#fff4e0'); box(x+a-.6,4.84,z,.32,.05,1.2,shade(c,.6)); box(x+a+.6,4.84,z,.32,.05,1.2,shade(c,.6))
        for q in range(5): sph(x-1.2+q*.2,4.7,.35,.14,R.choice(['#4a9a4c','#e8434f','#f28ab2']),sub=2)
    for x in(-6.8,0.1,7): tree(x,2.6,1.0,leaf='#6ab04c',n=45,spread=1.2); 
    for x in(-3.4,3.5): cyl(x,.2,0,.05,3.0,'#2a3a4a'); sph(x,.2,3.1,.17,mat('#fff0c8',e=2)); 
    sun(48,12,-30,'#ffe4b8',3.6)
    return dict(w=((0,-6,1.5),(0,6,2.0),28))
def sea(v):
    world('#4ab0f0','#ffe8c8',1.0); box(0,30,-.1,160,90,.1,mat('#1fa8c0','water',s=.35),0); 
    for x,y in((-7,14),(-3.6,17),(7.5,15),(11,19)):
        for a in(-1,1):
            for b in(-1,1): cyl(x+a*1.1,y+b*.9,-1,.07,2.4,'#7a5236')
        box(x,y,1.3,3,2.4,.12,mat('#a8744a',W)); box(x,y+.2,1.4,2.2,1.6,1.4,mat('#c89a68','planks',.9,2)); box(x,y-.62,1.4,.6,.05,1.1,'#5a3a28')
        for i in(-1,1): box(x+i*.68,y+.2,2.9,1.75,2.3,.12,mat('#b89050','noise',.95,6,'#8a6a38'),.03,(0,i*36,0))
    for x in(-12,14): hill(x,40,9,5,4,mat('#4a9a68','noise',.95,.3))
    clouds(6,60,(12,22),(-40,40),3); sun(50,10,-30,'#fff0c8',4.2)
    return dict(w=((0,-5,1.5),(0,14,2.0),29))
def bathroom(v):
    room(4.4,3.6,2.6,mat('#f0b890' if v!='late' else '#6a86b8'),mat('#e8dcc4','checker',.3,1.5,'#5f9a94'),wains=mat('#f6efe0','tile',.3,3,'#d8c8b0'))
    box(0,1.75,1.25,1.25,.05,.95,'#c98a50',.05); box(0,1.715,1.31,1.12,.02,.83,mat('#cfe8f0',rough=.08,metal=.6),0)
    box(0,1.5,.78,1.5,.5,.1,'#ffffff',.04); box(0,1.55,.1,1.4,.4,.68,mat('#4f9d94')); cyl(0,1.65,.88,.02,.2,'#cfd6dc'); box(0,1.56,1.06,.03,.2,.03,'#cfd6dc'); cyl(.5,1.55,.88,.045,.11,'#e8593b'); 
    for i,c in enumerate(('#5b7db1','#f2c14e')): cyl(.49+.02*i,1.55,.9,.008,.2,c,rot=(0,-10+20*i,0),v=6)
    for a in(-1,1): sph(a*.85,1.68,1.85,.09,mat('#fff0c8',e=5 if v!='late' else 1.2)); point(a*.85,1.5,1.85,'#ffc888',28 if v!='late' else 8)
    box(1.7,1.72,1.0,.5,.05,.7,'#e8593b',.02); curtain(-1.75,1.3,.1,.9,2.1,mat('#5b9ab8',rough=.9),6); plant(1.7,1.4,.6)
    world('#ffdcb8' if v!='late' else '#3a4a80',e=.5); area(0,-1.6,2.4,(0,1,1),1.8,'#ffd0a0' if v!='late' else '#6a88e0',55)
    return dict(w=((0,-1.9,1.4),(0,2,1.3),28))
JOBS=[('kitchen',''),('kitchen','night'),('bedroom',''),('bedroom','dawn'),('maternity',''),('garden',''),('garden','broken'),('garden','spring'),('cabinet',''),('pool',''),('reef',''),('mountain',''),('mountain','finish'),('locker',''),('salon',''),('salon','day'),('hospital',''),('hospital','kid'),('hospital','dawn'),('corridor',''),('surgery',''),('nightroad',''),('lab',''),('restaurant',''),('snow',''),('scotland',''),('colombia',''),('street',''),('sea',''),('bathroom',''),('bathroom','late')]
SKIP={'kitchen_night_t','garden_broken_w','garden_spring_t','garden_b','garden_broken_t','kitchen_night_s'}
SOFT=set('bedroom_b hospital_kid_b kitchen_s hospital_b surgery_w maternity_c hospital_w kitchen_t cabinet_w bathroom_w bedroom_dawn_b hospital_dawn_b salon_day_c salon_c'.split())
if __name__=='__main__':
    a=sys.argv[1:]; prev='--prev' in a; a=[x for x in a if x[:2]!='--']; th=int(os.environ.get('TH','0'))
    for n,v in JOBS:
        key=n+('_'+v if v else '')
        if a and key not in a and n not in a: continue
        try:
            reset(); cams=globals()[n](v)
            for cn,(lo,lk,le) in cams.items():
                p=f"/tmp/claude-0/s/854852166748/scratchpad/w/{'pv' if prev else 'bg'}/{key}_{cn}.png"
                if not prev and (os.path.exists(p) or key+'_'+cn in SKIP): continue
                t=time.time(); cam(lo,lk,le); render(p,*((640,360,16) if prev else (1280,720,40) if key+'_'+cn in SOFT else (2112,1188,40)),threads=th); print('OK',key,cn,round(time.time()-t,1),flush=True)
        except Exception as ex:
            import traceback; print('FAIL',key,traceback.format_exc()[-500:],flush=True)
