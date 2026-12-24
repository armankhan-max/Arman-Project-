import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
# x=0 bulb factory hall, x=40 break room, x=80 bank office, x=120 Tyler's office, x=160 scam room, x=200 library
reset(); world('#7a78b0', .4)
def room(x,y0,y1,h,wl,fl,ce,holes=(),sk=None,side=None):
    slab(-x,x,y0,y1,0,fl); wall_hole(-x,x,h,list(holes),wl,y1)
    with At(-x,0,0,rz=pi/2): wall_hole(y0,y1,h,list(side or ()),wl,0)
    with At(x,0,0,rz=-pi/2): wall_hole(-y1,-y0,h,[],wl,0)
    slab(-x,x,y0,y1,h+.05,ce)
    if sk: skirting(-x,x,sk,y1); 
    if sk:
        with At(-x,0,0,rz=pi/2): skirting(y0,y1,sk,0)
        with At(x,0,0,rz=-pi/2): skirting(-y1,-y0,sk,0)
def bulb(on=9,sc=1.):
    m=emit('#ffd98a',on) if on else glass('#fff4d8',.35); cyl(.028*sc,.05*sc,brass(),bev=.004); lathe([(.026*sc,.05*sc),(.035*sc,.07*sc),(.062*sc,.115*sc),(.066*sc,.145*sc),(.05*sc,.19*sc),(.02*sc,.208*sc),(0,.21*sc)],m,seg=24)
# ---- factory
br=tiles('#a8604a','#8a4c40',.3,.11,grout='#c9a890',plane='xz',offset=.5,rough=.75,bump=.6)
room(6,-4,7,4.4,br,tiles('#8a8f9f','#7a7f92',1.2,rough=.5,dirt=.5,wear=.6),paint('#3a3a52',.8),[(-3.6,2.2,1.6,2.1),(0,2.2,1.6,2.1),(3.6,2.2,1.6,2.1)])
for x in(-3.6,0,3.6):
    with At(x,7): window(2.2,2.1,T+'snowstreet.png',1.6,em=1.1,panes=(4,3),vscale=1.4)
gm=paint('#4f8f86',.4,metal=.3,scuff=.4); ym=paint('#e0a83a',.4,scuff=.3)
box(9,.7,.12,black(),0,4.6,.85,.03); box(9,.76,.1,gm,0,4.6,.72,.02); [box(.16,.6,.75,gm,x,4.6,0,.02) for x in(-4,-2,0,2,4)]; [cyl(.06,.66,chrome(),x,4.28,.91,rot=(-pi/2,0,0)) for x in()]
for i in range(17):
    with At(-4.2+i*.52,4.55,.97): cyl(.045,.04,ym); 
    with At(-4.2+i*.52,4.55,1.0): bulb(9 if i%2 else 7,1.25)
for x,c in((-4.3,gm),(4.2,gm)):
    box(1.5,1.3,2.1,c,x,5.9,0,.06); box(1.2,.05,.7,ym,x,5.23,1.1,.03); cyl(.2,.05,paint('#f3e6c8'),x-.3,5.2,1.45,rot=RT); torus(.2,.02,chrome(),x-.3,5.18,1.45,RT); [cyl(.045,.04,emit(k,4),x+.1+i*.15,5.18,1.5,rot=RT) for i,k in enumerate(('#ff5a3a','#ffc24a','#5ad08a'))]; cyl(.25,2.2,gm,x+.3,6,2.1); tube([(x-.5,5.9,2.1),(x-.5,5.9,3.4),(0,5.9,3.6),(-x,5.9,3.4)],.09,brass())
with At(-5.2,2.4): gear=[cyl(r_,.12,metal('#8a8fa6',.35),x_,.5,z_,rot=RT) for r_,x_,z_ in((.5,0,1.1),(.3,.72,1.45))]
for x in(-2.6,2.6):
    with At(x,2.2): pendant(3.0,4.4,'#2f6f78',.34,130,bs=.35)
    with At(x,5): pendant(3.0,4.4,'#2f6f78',.34,110,bs=.35)
for i in range(4): 
    with At(4.6-.1*(i%2),1.0+.0*i,.42*i): carton(.7,.6,.42,['#b5834f','#c08d58'][i%2])
with At(3.7,1.2): carton(.7,.6,.42)
light('AREA',(0,1,4.2),160,'#ffd6a0',5,(0,4,0),sy=4,spec=.3); light('AREA',(-1,-3.6,3),70,'#a89cf4',4,(0,4,1),sy=2,spec=.3)
# ---- break room
with At(40,0,0):
    room(2.9,-3,3.4,2.75,plaster('#8fb8a8','#6f9a92',dirt=.45),tiles('#e8dcc0','#c8685a',.35,checker=True,dirt=.3),paint('#e8dcc0',.8),[],walnut())
    for i in range(6): 
        with At(-2.5+i*.42,3.15): box(.4,.45,1.95,paint(['#4f7f9a','#4a7690'][i%2],.35,metal=.4,scuff=.4),bev=.012); [box(.2,.01,.015,black(),0,-.23,1.6+j*.05) for j in range(3)]; box(.03,.02,.1,chrome(),.13,-.235,1.05)
    with At(.45,3.36,1.95): wall_clock(.2,hands=(9,5))
    with At(1.55,3.0): box(1.,.7,1.95,paint('#c8432f',.35,coat=.4),bev=.04); pic(.72,1.03,image(T+'vending.png',1.2),-.08,-.36,1.2)
    with At(-2.88,1.0,1.55,rz=pi/2): frame(.7,.7,image(T+'bulb.png'),walnut()) if 0 else pic(.7,.7,image(T+'bulb.png',.1),0,-.02,0)
    with Tag('FG'):
        with At(0,.55): fold_table(2.0,.8,.8,'#e9dcc0')
        with At(-.72,.5,.8): mug('#e0b040'); 
        with At(.78,.62,.8): mug('#3f8f9a')
    with Tag('cake'):
        with At(0,.52,.8): cake(False)
    with At(-.2,1.4): pendant(2.25,2.75,'#d9824a',.22,70,bs=.3)
    light('AREA',(0,.8,2.6),50,'#ffe0b0',2.4,(0,1.6,0)); light('AREA',(-.5,-2.6,2),26,'#a8b0ff',2.4,(0,2,1))
# ---- bank
with At(80,0,0):
    room(3,-3,3.4,2.9,wallpaper('#3f5f7a','#4a6c88',.22,c3='#5a7c98',dirt=.1),planks('#5a3420','#8f5a34',.12,1.4),paint('#d8d0c0',.8),[(-1.3,1.5,.95,1.45)],walnut())
    with At(-1.3,3.4): window(1.5,1.45,T+'snowstreet.png',.95,em=1.3,panes=(2,1))
    for i in range(9): box(1.46,.05,.02,paint('#f0ead8',.5),-1.3,3.32,2.36-i*.05,.002,(.5,0,0))
    for x,h in((1.0,1.75),(1.62,1.75)): box(.5,.03,.38,walnut(),x,3.37,h,.01); box(.42,.01,.3,paint('#f6eeda'),x,3.35,h+.04); [box(.28,.004,.01,paint('#8a8fa6'),x,3.343,h+.24-i*.05,0) for i in range(4)]; 
    with At(2.45,2.9): plant(1.0,'#d9d2c0',18,3,r=.2,wide=.3)
    with At(1.3,3.15): box(1.2,.4,.9,walnut(),bev=.01); 
    with At(1.05,3.12,.9): books(.5)
    with At(1.62,3.12,.9): mantel_clock((10,55),.17)
    # high-backed chair for the clerk
    soft(.62,.16,.8,fabric('#7a2f3a'),.6,2.3,.62,r=.6,puff=.02); soft(.6,.55,.14,fabric('#7a2f3a'),.6,1.95,.42,r=.7)
    with Tag('FG'):
        dkw=wood('#5a2c14','#96562a','x',coat=.4); box(2.3,.85,.06,dkw,.5,1.15,.74,.015); box(2.1,.05,.6,planks('#4a2412','#7a4524',.3,3,'zx'),.5,.82,.12,.01); [box(.5,.75,.72,dkw,.5+s*.8,1.15,0,.02) for s in(-1,1)]
        with At(1.35,1.2,.8,rz=.2): tablelamp('#3f7f5a','#8fd0a0',.3,.14,14)
        box(.34,.26,.03,paint('#f4ecd8'),.1,1.05,.8,.002,(0,0,.1)); box(.34,.26,.02,paint('#fbf6ea'),.12,1.05,.83,.002,(0,0,-.05))
        with At(-.4,1.2,.8): box(.36,.07,.09,brass(),bev=.01)
        with At(.75,1.35,.8): cyl(.05,.11,black()); [tube([(0,0,.02),(.04*a,.02,.2)],.005,paint(c)) for a,c in((-1,'#c8432f'),(.2,'#3f8ad0'),(1,'#e0a83a'))]
    light('AREA',(-1.2,3.0,1.8),55,'#dfe8ff',1.4,(0,1,.8)); light('AREA',(0,.6,2.8),60,'#ffdcae',2.4,(0,1.8,0)); light('AREA',(-1,-2.6,2),30,'#a0a8f4',2.4,(0,2,1))
# ---- Tyler's young office
with At(120,0,0):
    room(3.6,-3,4.2,3.1,plaster('#f6efe2','#ffd9c0',dirt=.15,zsplit=None),planks('#d8b080','#ecca9a',.16,2.4,rough=.3),paint('#fbf8f0',.8),[(1.3,2.8,.6,2.0)],None)
    with At(1.3,4.2): window(2.8,2.0,T+'snowstreet.png',.6,em=1.4,panes=(3,1))
    box(2.4,.02,3.1,paint('#ff7a5a',.7),-2.3,4.17,0,0)
    tube([(-2.9,4.12,1.9),(-2.6,4.12,2.3),(-2.25,4.12,1.75),(-1.95,4.12,2.3),(-1.6,4.12,1.9)],.022,emit('#6affe6',7)); torus(.46,.022,emit('#ffe25a',7),-2.25,4.1,2.03,RT)
    for x,y,c,s in((-1.55,2.5,'#6a5ad0',1.),(1.0,2.6,'#2fb0a0',1.),(2.6,3.0,'#ffc23a',.9)):
        with At(x,y,0,sc=s): soft(1.0,.95,.52,fabric(c,weave=120),r=.95,puff=.06,wr=.02,seed=int(x*9)); soft(.86,.4,.55,fabric(c,weave=120),0,.3,.24,(-.25,0,0),r=.95,puff=.05,wr=.02,seed=int(x*7)+2)
    with At(3.1,1.2): plant(1.3,'#ffffff',20,5,r=.22,wide=.35)
    with At(-3.1,1.4): cyl(.24,1.0,paint('#fbfbf6',.3,coat=.5),bev=.03); sph(.2,glass('#9fd8ff',.3),z=1.18,s=(1,1,1.2))
    for i,c in enumerate(('#ff7a5a','#2fb0a0','#ffc23a','#6a5ad0')):
        with At(-.4+i*.6,3.4-.3*(i%2)): tube([(0,0,3.1),(0,0,2.75)],.005,black()); sph(.16,emit('#fff0c8',2.2) if i%2 else paint(c,.3,coat=.5),z=2.62)
    rug(3.2,2.0,'#ffd9a0','#ff9a7a','#fff4e0',-.2,2.2,oval=True)
    light('AREA',(1.2,3.7,1.9),110,'#e8f0ff',2.6,(0,1.5,.6)); light('AREA',(0,1,3),110,'#fff0dc',3.4,(0,2.4,0)); light('AREA',(-1,-2.6,2.4),36,'#c8b8ff',3,(0,2,1))
# ---- the caller's room
with At(160,0,0):
    room(2.4,-3,2.8,2.6,plaster('#3a3560','#2a2750',dirt=.6),planks('#2a2238','#3a3050',.14,1.4),paint('#2a2748',.8),[(-1.4,.8,1.2,.9)],None)
    with At(-1.4,2.8): window(.8,.9,T+'city_night.png',1.2,em=.9,panes=(1,2)); [box(.8,.03,.02,paint('#5a5484'),-1.4,2.74,1.24+i*.065,.002,(.5,0,0)) for i in range(14)]
    soft(.6,.14,.85,fabric('#2a2438'),.15,1.75,.5,r=.6)
    for i in range(5):
        with At(1.4+.45*(i%2),2.3,.32*(i//2)): carton(.42,.36,.3,'#6a5470')
    with Tag('FG'):
        dw=wood('#3a2a48','#5a4468','x'); box(2.6,.8,.05,dw,.1,.75,.72,.012); [box(.06,.7,.72,dw,.1+s*1.2,.75,0) for s in(-1,1)]
        for i,c in enumerate(('#c8432f','#3f8f8a','#e0a83a','#8a5ad0','#4a7fd0','#d85a8a')):
            with At(-.98+i*.31+(.62 if i>2 else 0),.62+.1*(i%2),.77,rz=(-.3+.12*i)): box(.2,.2,.07,paint(c,.3,coat=.5),bev=.025,seg=3); cyl(.05,.02,paint('#f4ead2'),0,-.03,.065); tube([(-.12,.06,.09),(-.1,.06,.12),(.1,.06,.12),(.12,.06,.09)],.02,paint(c,.3,coat=.5)); [sph(.032,paint(c,.3,coat=.5),s*.11,.06,.09) for s in(-1,1)]
        with At(1.18,.95,.77): lathe([(.07,0),(.09,.12),(.085,.12),(.066,.01),(0,.01)],paint('#efe6d0')); tube([(0,0,.05),(.05,0,.24)],.006,paint('#c8432f'))
        with At(-1.02,1.0,.77,rz=.35): desklamp('#8a5ad0',on=0,reach=.25,h=.36)
    light('SPOT',(-.6,.9,1.6),46,'#ffb060',.08,(.2,1.3,.9),110,.8); light('AREA',(.1,.2,1.0),14,'#6af0ff',.7,(.1,1.6,1.3)); light('AREA',(1.8,2.3,2.2),18,'#c04aff',.6,(0,1.5,1)); light('AREA',(0,-2.4,2),9,'#7a70f0',2,(0,1,1))
# ---- library
with At(200,0,0):
    room(3.4,-3,4.0,3.2,plaster('#c8a070','#a87f5a',dirt=.3),planks('#5a3420','#8f5a34',.12,1.4),paint('#e0cfa8',.8),[(0,1.5,.9,1.9)],walnut())
    with At(0,4): window(1.5,1.9,T+'snowstreet.png',.9,em=1.4,panes=(2,3),curtains=None)
    shf=wood('#5a2c14','#8f5228','z',coat=.15)
    for s in(-1,1):
        for k in range(2):
            with At(s*(1.45+k*1.2),3.8):
                [box(.04,.34,2.7,shf,q*.58,0,0) for q in(-1,1)]
                for j in range(8): 
                    box(1.16,.34,.03,shf,0,0,.05+j*.38,.004)
                    if j<7: 
                        with At(0,0,.08+j*.38): books(1.08,.29,.2,seed=int(s*7+k*13+j*3)+40)
                box(1.26,.4,.08,shf,0,0,2.7,.015)
    soft(.72,.7,.42,fabric('#3f7f6a'),-1.7,2.5,0,r=.5); soft(.7,.2,.72,fabric('#3f7f6a'),-1.7,2.85,.36,(-.12,0,0),r=.6); [soft(.16,.66,.6,fabric('#3f7f6a'),-1.7+s*.38,2.5,0,r=.7) for s in(-1,1)]
    with At(1.75,2.9): 
        tube([(0,0,0),(0,0,1.45)],.018,brass(),False); cyl(.14,.02,brass()); lathe([(.2,0),(.12,.26)],shade('#ffd9a0',1.6),z=1.4,solid=.003); light('POINT',(0,0,1.5),26,'#ffb868',.05)
    soft(.5,.45,.14,fabric('#a8432f'),1.3,2.35,.42,r=.6); box(.46,.42,.42,oak(),1.3,2.35,0)
    rug(3,1.7,'#8a2f2a','#b5522f','#e2c890',0,1.9)
    with Tag('FG'):
        box(2.2,.8,.05,wood('#8a5526','#c98d4c','x',coat=.3),.2,.7,.72,.015); [box(.08,.6,.72,oak('z'),.2+s*.95,.7,0) for s in(-1,1)]
        with At(-.5,.7,.77): books(.24,.03,.2) if 0 else [box(.26,.2,.04,paint(c,.6),0,0,i*.042,.004,(0,0,.1*i)) for i,c in enumerate(('#2f6f78','#d79a35','#a33b2c'))]
        with At(.95,.75,.77): tablelamp('#3f7f5a','#8fd0a0',.28,.14,16)
    light('AREA',(0,3.6,1.9),70,'#e4ecff',1.6,(0,1,.6)); light('AREA',(0,1,3.1),70,'#ffd09a',3,(0,2.4,0)); light('AREA',(-1,-2.6,2.2),26,'#a89cf4',2.6,(0,2,1))
wm=dict(dir=[.35,-.8],tint=[1.,.95,.86],shade=[.58,.5,.68],rim=[.8,.85,1.],rim_side=1,ambient=.46); cl=dict(wm,tint=[.95,.96,1.],shade=[.54,.54,.74]); br_=dict(wm,tint=[1,.99,.97],shade=[.66,.6,.78],ambient=.6); dkk=dict(dir=[-.4,-.7],tint=[.9,.74,.86],shade=[.34,.3,.6],rim=[.4,.95,1.],rim_side=1,ambient=.3)
cam('hall',(.2,-3.4,1.8),(0,5,1.7),25,light=wm,marks=dict(l=(-1.5,2.4,0),m=(.1,2.6,0),r=(1.6,2.4,0)))
cam('hall_cu',(-.4,1.0,1.55),(.9,5,1.5),42,light=wm,marks=dict(m=(.2,3.4,0),r=(1.1,3.5,0)))
cam('brk',(39.9,-2.5,1.6),(40,2.4,1.15),28,fg=('FG','cake'),light=wm,marks=dict(l=(39.0,1.5,0),m=(40.0,1.7,0),r=(41.05,1.5,0)))
cam('brk_l',(40.3,-.7,1.55),(39.2,3,1.42),42,nocam=('FG','cake'),light=wm,marks=dict(m=(39.5,1.6,0)))
cam('brk_r',(39.7,-.7,1.55),(41.2,3,1.42),42,nocam=('FG','cake'),light=wm,marks=dict(m=(40.6,1.6,0)))
cam('cake',(40.0,-.55,1.35),(40.0,.6,.9),40,light=wm,fg=('FG','cake'),marks=dict(m=(40.0,1.6,0)))
cam('bank',(79.2,-2.6,1.6),(80.0,2.4,1.15),28,fg=('FG',),light=cl,marks=dict(c=(80.6,1.75,.42),w=(79.0,.5,0),ws=(79.35,.35,0),bk=(78.4,2.0,0)))
cam('bank_c',(80.2,-.9,1.4),(80.7,2.6,1.2),40,fg=('FG',),light=cl,marks=dict(c=(80.6,1.75,.42)))
cam('bank_w',(81.1,.2,1.5),(77.4,2.5,1.38),36,light=cl,nocam=('FG',),marks=dict(m=(79.15,1.35,0)))
cam('tyl',(119.7,-2.7,1.6),(120.1,3,1.1),27,light=br_,marks=dict(t=(118.45,2.35,.5),w=(121.0,2.35,.5),st=(120.2,1.6,0)))
cam('tyl_t',(119.3,.1,1.25),(118.1,4,1.25),42,light=br_,marks=dict(t=(118.6,2.3,.5)))
cam('tyl_w',(120.3,.1,1.25),(121.5,4,1.2),42,light=br_,marks=dict(w=(121.05,2.35,.5)))
cam('scam',(160.0,-1.9,1.45),(160.1,2,1.02),32,fg=('FG',),light=dkk,marks=dict(m=(160.15,1.35,.42)))
cam('scam_cu',(159.8,-.5,1.35),(160.2,2.2,1.3),44,nocam=('FG',),light=dkk,marks=dict(m=(160.15,1.4,.42)))
cam('lib',(200.0,-2.6,1.6),(200,3,1.3),27,fg=('FG',),light=wm,marks=dict(seat=(198.3,2.3,.42),kid=(201.3,2.3,.56),desk=(200.1,1.3,0),st=(200.6,1.9,0)))
cam('lib_cu',(199.9,-.4,1.45),(201.4,3.4,1.25),42,nocam=('FG',),light=wm,marks=dict(kid=(201.25,2.35,.56),st=(200.7,2.0,0)))
if __name__=='__main__': main('work',exposure=.75)
