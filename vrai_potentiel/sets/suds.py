import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
reset(); world('#6a5a9a', .4)
X=3.9; YB=5.; H=3.1
slab(-X,X,-3.4,YB,0,tiles('#f0e2c4','#3f8f94',.42,checker=True,rough=.28,dirt=.25,wear=.4))
wt=plaster('#e9d8b4','#d8b98e',dirt=.4)
wall_hole(-X,X,H,[],wt,YB)
pic(7.5,2.014,image(T+'mural.png',0,.6),.0,YB-.012,1.0+1.007+.03); box(7.6,.05,.06,walnut(),0,YB-.02,3.05-.02); 
for s in(-1,1): box(.05,.05,2.05,walnut('z'),s*3.77,YB-.02,1.0)
with At(-X,0,0,rz=pi/2): wall_hole(-3.4,YB,H,[(1.4,.95,0,2.15)],wt,0); skirting(-3.4,YB,walnut(),0)
with At(X,0,0,rz=-pi/2): wall_hole(-YB,3.4,H,[(-1.6,2.3,.7,1.75)],wt,0)
slab(-X,X,-3.4,YB,H+.05,paint('#d8c8a8',.8))
# washers under the mural; number seven has the lit panel
for i in range(9):
    with At(-3.06+i*.765,YB-.4): washer('#f3f0e6' if i!=4 else '#f6d98a',lit=i in(1,4,7),suds=i in(1,7))
box(7.1,.12,.12,chrome(),0,YB-.06,.98)
# right: dryers + window
for i in range(2):
    with At(X-.36,.0+i*.8-.9,0,rz=-pi/2): dryer2()
with At(X-.36,YB-1.0,0,rz=-pi/2): dryer2()
with At(X,1.6,0,rz=-pi/2):
    with Tag('nite'): window(2.3,1.75,T+'snownight.png',.7,em=1.4,panes=(3,1),vscale=1.1)
    with Tag('daye'): window(2.3,1.75,T+'snowstreet.png',.7,em=1.5,panes=(3,1),vscale=1.1)
OPT.add('daye')
# left: door to the back room, counter, wall phone
with At(-X,1.4,0,rz=pi/2): door(.86,2.05,'#c8553a')
with At(-X+.55,3.2,0,rz=pi/2):
    box(1.5,.55,.95,planks('#2f6f78','#3f8a8c',.12,3,'zx'),0,0,0); box(1.6,.65,.05,wood('#8a5526','#c98d4c','x',coat=.3),0,0,.95,.015)
    with At(-.4,0,1.0): fan('#d9a53a',.12)
    with At(.45,.05,1.0): jar(.2,.07,'#c9ced6')
    with At(.0,.05,1.0): bowl()
with At(-X,3.35,1.45,rz=pi/2): wallphone()
with At(-X,2.45,2.25,rz=pi/2): wall_clock(.17,hands=(11,40))
with At(-X+.35,-.4,0,rz=pi/2): 
    box(1.5,.42,.05,oak(),0,0,.42,.012); [box(.05,.38,.42,iron(),s*.6,0,0) for s in(-1,1)]
with At(-X+.35,-1.6,0): plant(.9,'#d9824a',18,2,r=.18,wide=.25)
rug(1.5,.8,'#2f6f78','#3f8a8c','#e8d3a0',-3.0,1.4)
# table (FG)
with Tag('FG'):
    with At(.1,1.15,0): fold_table(2.3,.8,.82,'#f2e2be')
    with At(-.62,1.1,.82): towels(6)
    with At(.95,1.15,.82,rz=.2): basket('#e2574c')
    with At(.3,1.2,.82,rz=-.15): soft(.55,.4,.04,fabric('#8fc4d8'),r=.9,wr=.01)
for x in(-2,0.6,3.0): 
    with At(x-.3,2.3): pendant(2.35,H,'#2f7f86',.24,70,bs=.35)
light('AREA',(0,1.5,2.95),95,'#ffd09a',4,(0,2.5,0),sy=3,spec=.3)
light('AREA',(0,YB-1.6,2.9),40,'#fff0d0',5,(0,YB,1.8),sy=.4,spec=.2)
light('AREA',(-.5,-3,2.4),45,'#a89cf4',3.5,(0,3,1),sy=1.6,spec=.3)
light('AREA',(X-.3,1.6,1.7),90,'#bcd4ff',2.2,(0,2,.5),sy=1.5,tag='daye')
light('AREA',(X-.3,1.6,1.7),25,'#8f8af0',2.2,(0,2,.5),sy=1.5,tag='nite')
# back room at x=40
with At(40,0,0):
    slab(-2.2,2.2,-3,2.6,0,planks('#4a2a17','#8a5630',.13,1.3)); w2=plaster('#a87a5a','#8a5f56',dirt=.5); wall_hole(-2.2,2.2,2.6,[(.9,.8,1.15,.8)],w2,2.6)
    with At(-2.2,0,0,rz=pi/2): wall_hole(-3,2.6,2.6,[],w2,0)
    with At(2.2,0,0,rz=-pi/2): wall_hole(-2.6,3,2.6,[],w2,0)
    slab(-2.2,2.2,-3,2.6,2.62,paint('#6b4a34',.8))
    with At(.9,2.6): window(.8,.8,T+'snownight.png',1.15,em=1.3,panes=(2,2),vscale=1.4)
    # cot
    with At(-.45,1.95,0):
        box(2.0,.8,.05,fabric('#6f7f6a'),0,0,.38,.02); [tube([(x,s*.34,.4),(x+.25,-s*.34,0)],.02,oak(),False) for x in(-.8,.55) for s in(-1,1)]
        soft(1.95,.78,.14,fabric('#e9dfc8'),0,0,.42,r=.6,wr=.006); soft(.42,.6,.14,fabric('#f6f2ea'),-.76,.0,.54,r=.9,puff=.02,wr=.01)
        with Tag('FG'): soft(1.35,.86,.2,fabric('#3f7f9a','#e8a83a',plaid=.2),.28,-.02,.5,r=.8,wr=.03,seed=4)
    with At(-1.85,2.1,0): box(.4,.4,.55,oak()); 
    with At(-1.85,2.1,.55): tablelamp('#3f8a84','#ffcf8a',.26,.13,22)
    with At(1.75,2.1,0): cyl(.3,1.6,paint('#c9b48a',.4,metal=.3),z=.1,bev=.05); tube([(0,0,1.7),(0,0,2.2),(-.5,.1,2.4),(-2,.2,2.4)],.04,brass())
    for z in(.9,1.4,1.9):
        with At(2.0,.6,z,rz=-pi/2): box(1.4,.3,.03,oak())
    with At(1.98,.9,.93,rz=-pi/2): towels(5)
    with At(1.98,.3,.93,rz=-pi/2): radio_a(.34,.2,'#4f7f8a')
    with At(1.98,.6,1.43,rz=-pi/2): towels(4)
    with At(1.98,.2,1.43,rz=-pi/2): toaster('#d9583a',.26)
    rug(1.6,.9,'#8a2f2a','#b5522f',x=-.2,y=.6,oval=True); light('AREA',(0,.3,2.5),16,'#ffb27a',2,(0,1.6,0)); light('AREA',(-.3,-2.6,1.9),16,'#8a7ef0',2,(0,2,.6)); light('AREA',(.9,2.4,1.6),10,'#8f9cff',.7,(0,1,0))
warm=dict(dir=[.35,-.85],tint=[1.,.95,.84],shade=[.6,.52,.7],rim=[.75,.8,1.],rim_side=1,ambient=.5)
night=dict(dir=[.35,-.85],tint=[1.,.9,.78],shade=[.52,.44,.68],rim=[.55,.6,1.],rim_side=1,ambient=.42)
M=dict(l=(-1.5,2.6,0),m=(.1,2.7,0),r=(1.7,2.6,0),fl=(-1.0,.3,0),fr=(1.4,.3,0),bk=(.3,3.6,0),door=(-3.1,1.3,0),desk=(-2.55,3.2,0))
D=dict(only=('daye',),hide=('nite',))
cam('wide',(.1,-3.1,1.75),(0,4,1.35),26,fg=('FG',),light=night,marks=M)
cam('wide_d',(.1,-3.1,1.75),(0,4,1.35),26,fg=('FG',),light=warm,marks=M,**D)
cam('mid',(.5,-.4,1.5),(.3,5,1.35),30,nocam=('FG',),light=night,marks=dict(l=(-.9,3.2,0),m=(.3,3.2,0),r=(1.5,3.2,0),kn=(.15,4.0,0)))
cam('mid_d',(.5,-.4,1.5),(.3,5,1.35),30,nocam=('FG',),light=warm,marks=dict(l=(-.9,3.2,0),m=(.3,3.2,0),r=(1.5,3.2,0),kn=(.15,4.0,0)),**D)
cam('mural',(.55,1.2,1.8),(.55,5,1.93),40,nocam=('FG',),light=dict(warm,ambient=.6),marks=dict(m=(-.35,3.4,0),l=(-.7,3.4,0),r=(1.2,3.4,0)),ev=-.45,**D)
cam('sign',(1.02,2.6,1.75),(1.02,5,1.72),42,nocam=('FG',),light=warm,marks=dict(m=(1,4,0)),**D)
cam('low',(1.0,1.6,.85),(-.1,4.8,.75),34,nocam=('FG',),light=night,marks=dict(kn=(.75,3.9,0),stand=(-.95,3.7,0)),notes='washer seven (yellow) at x=0')
cam('cu',(-.2,.9,1.55),(-1.1,5,1.5),50,2.,2.4,nocam=('FG',),light=night,marks=dict(m=(-.6,3.2,0)))
cam('cu_r',(.5,.9,1.55),(1.9,5,1.5),50,2.,2.4,nocam=('FG',),light=night,marks=dict(m=(1.25,3.2,0)))
cam('cu_d',(-.2,.9,1.55),(-1.1,5,1.5),50,2.,2.4,nocam=('FG',),light=warm,marks=dict(m=(-.6,3.2,0)),**D)
cam('cu_rd',(.5,.9,1.55),(1.9,5,1.5),50,2.,2.4,nocam=('FG',),light=warm,marks=dict(m=(1.25,3.2,0)),**D)
cam('phone',(-.6,2.2,1.55),(-3.9,3.4,1.4),34,nocam=('FG',),light=warm,marks=dict(m=(-2.6,2.75,0),l=(-3.0,2.5,0),r=(-2.5,3.6,0)),**D)
cam('phone_n',(-.6,2.2,1.55),(-3.9,3.4,1.4),34,nocam=('FG',),light=night,marks=dict(m=(-2.6,2.75,0),l=(-3.0,2.5,0),r=(-2.5,3.6,0)))
cam('win',(-.4,.6,1.6),(3.9,1.75,1.45),32,nocam=('FG',),light=dict(warm,rim=[.9,.95,1.]),marks=dict(l=(2.6,2.6,0),m=(2.7,1.7,0),r=(2.6,1.0,0)),**D)
cam('cot',(40.1,-2.2,1.45),(39.95,2.3,.95),29,fg=('FG',),light=dict(night,dir=[-.6,-.6]),marks=dict(stand=(40.6,1.1,0),sit=(39.8,1.55,0),lie=(39.6,1.95,.6)))
if __name__=='__main__': main('suds',exposure=.75)
