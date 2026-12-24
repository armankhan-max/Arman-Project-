import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_c import *
# station-wagon interior. car faces -y (towards camera). driver (car's left) is on screen right.
reset(); world('#6a78c8', .45)
VW=[('nite','snownight.png',1.2),('road','forest_night.png',1.2),('day','snowstreet.png',1.3),('sea','sky_beach.png',1.2)]
for t,f,e in VW:
    with Tag(t):
        im=image(T+f,e); pic(16,6.7,im,0,9,1.9); 
        for s in(-1,1): pic(14,5.9,im,s*7,3,1.8,(0,0,-s*pi/2))
for t in('road','day','sea'): OPT.add(t)
b=paint('#3f8f8a',.3,coat=.5); lea=fabric('#a8623a','#8a4a2c',weave=60,stripes=.09,bump=.3); le2=paint('#9a5632',.55,var=.2,bump=.3,sheen=.3); cr=chrome(); hl=paint('#d8c6a4',.85,bump=.3)
# floor/cargo, sides, roof
box(1.7,3.4,.1,paint('#5a3a34',.9,bump=.6),0,1.6,.3,0)
for s in(-1,1):
    box(.1,3.4,.62,le2,s*.84,1.6,.36,.03); box(.12,3.4,.05,wood('#5a2c14','#a8623a','y',coat=.4),s*.83,1.6,.97,.02)
    for y in(.55,1.5,3.2): tube([(s*.86,y,.98),(s*.74,y+.05,1.52)],.045,hl,False)
    tube([(s*.74,-.15,1.5),(s*.74,3.3,1.5)],.05,hl,False); box(.02,.16,.03,cr,s*.775,.9,.82)
box(1.6,3.5,.05,hl,0,1.6,1.53,.02); tube([(-.8,3.3,1.0),(.8,3.3,1.0)],.05,hl,False); tube([(-.74,3.3,1.5),(.74,3.3,1.5)],.05,hl,False)
# rear bench + luggage
soft(1.45,.2,.55,lea,0,1.95,.55,r=.5)
for x,c,w,h in((-.45,'#b5834f',.42,.36),(.1,'#c08d58',.5,.3),(.52,'#a8743f',.3,.42)):
    with At(x,2.6,.95-.2): carton(w,.4,h,c)
with At(-.45,2.5,1.12): books(.3,.2)
with At(.12,2.5,1.05): tablelamp('#c96b3a',h=.2,r=.11,on=0,s=.6)
with Tag('bedding'): soft(.5,.3,.2,fabric('#f0ece2'),-.42,1.82,1.02,r=.9,puff=.03,wr=.01); soft(.9,.3,.16,fabric('#8a3b4a','#e8c48a',plaid=.12),.3,1.8,1.02,r=.8,wr=.03)
# front bench
for s in(-1,1): soft(.7,.17,.62,lea,s*.37,.98,.52,(-.12,0,0),r=.55,puff=.01); soft(.7,.55,.2,lea,s*.37,.66,.42,r=.6)
for s in(-1,1): soft(.26,.09,.15,le2,s*.37,1.05,1.16,r=.7)
# passenger hat, buckled in
with Tag('hat'):
    with At(-.37,.80,.84,rx=1.05): hatY(1.1)
with Tag('hatbelt'):
    bl=paint('#3a3644',.6,sheen=.3); 
    pts=[(-.72,.98,1.2),(-.6,.8,1.06),(-.42,.645,.9),(-.24,.6,.74),(-.08,.66,.6)]
    for d in(-.022,0,.022): tube([(x+d,y,z+d*.6) for x,y,z in pts],.012,bl)
    tube([(-.7,.76,.62),(-.55,.6,.68),(-.37,.57,.69),(-.2,.58,.68),(-.06,.68,.62)],.02,bl); box(.06,.05,.09,paint('#c8432f',.4),-.05,.66,.6,.01)
# steering wheel + dash top (FG)
with Tag('FG'):
    with At(.37,.13,.93,rx=-1.15):
        torus(.19,.016,paint('#f0e4c8',.3,coat=.5)); torus(.1,.004,cr); [tube([(0,0,-.02),(.185*math.cos(a),.185*math.sin(a),0)],.012,cr) for a in(pi/2+.0,pi+.35,-.35)]; cyl(.05,.03,paint('#c8432f',.3,coat=.5),z=-.02)
    soft(1.75,.34,.2,paint('#2f6f6c',.5,bump=.2,sheen=.2),0,-.1,.50,r=.7); tube([(-.8,-.12,.705),(.8,-.12,.705)],.006,cr,False)
    for s in(-1,1): tube([(s*.96,-.45,.8),(s*.76,.1,1.6)],.05,b,False)
    box(1.7,.05,.1,b,0,-.02,1.56,.03)
light('AREA',(0,-.9,1.7),16,'#9aa6ff',1.4,(0,.8,.9),sy=.6,tag='nite'); light('POINT',(0,.6,1.44),4,'#ffcf8a',.08,tag='nite')
light('AREA',(0,-.9,1.7),16,'#8f9cff',1.4,(0,.8,.9),sy=.6,tag='road'); light('AREA',(1.4,.7,1.6),14,'#a8b8ff',.8,(0,.8,.9),tag='road')
light('AREA',(0,-.9,1.7),36,'#e6efff',1.4,(0,.8,.9),sy=.6,tag='day'); light('AREA',(-1.3,.7,1.8),36,'#fff0d8',.8,(0,.8,.8),tag='day')
light('AREA',(0,-.9,1.7),44,'#fff0d8',1.4,(0,.8,.9),sy=.6,tag='sea'); light('AREA',(-1.3,.7,1.8),50,'#ffe0a8',.8,(0,.8,.8),tag='sea')
# ---- dash close-up at x=20 (dash faces -y)
with At(20,0,0):
    ds=paint('#2f6f6c',.4,coat=.35,bump=.1); wdg=wood('#5a2c14','#a8623a','x',coat=.5)
    box(2.2,.3,.62,ds,0,.15,0,.05); box(2.1,.02,.2,wdg,0,-.01,.1,.01); tube([(-1.05,-.02,.32),(1.05,-.02,.32)],.01,cr,False); tube([(-1.05,-.02,.08),(1.05,-.02,.08)],.01,cr,False)
    soft(2.3,.5,.12,paint('#24504e',.6,bump=.3),0,.12,.58,r=.8)
    # cluster on the left
    with At(-.48,-.03,.36):
        panel_rr(.78,.3,.1,.03,paint('#1a1c28',.35),0,-.02,.1); ringframe(.8,.32,.11,.75,.27,.09,.04,cr,0,-.03,.1)
        for s in(-1,1):
            cyl(.115,.012,paint('#f3e6c8',.5),s*.23,-.03,.1,rot=RT); torus(.115,.008,cr,s*.23,-.04,.1,RT)
            for a in np.linspace(-.7,pi+.7,11): box(.006,.004,.022,black(),s*.23+.095*math.cos(a),-.045,.1+.095*math.sin(a),0,(0,pi/2-a,0),c=True)
            box(.008,.006,.09,paint('#d0301e',.4),s*.23-.03,-.05,.12,0,(0,-.7,0),c=True); cyl(.014,.02,black(),s*.23,-.04,.1,rot=RT)
        with Tag('odo'): box(.2,.014,.062,black(),0,-.045,.07,.004); ringframe(.215,.075,.012,.196,.056,.008,.014,cr,0,-.05,.1)
        for i,c in enumerate(('#ff5a3a','#ffc24a','#5ad08a')): sph(.009,emit(c,5),-.03+i*.03,-.04,.17,(1,.5,1))
    # tape deck on the right
    with At(.42,-.03,.38):
        box(.46,.05,.17,paint('#24212c',.35,metal=.3),0,-.0,0,.012); box(.30,.012,.034,paint('#07070c',.6),0,-.026,.094,.006); ringframe(.33,.06,.012,.302,.036,.006,.012,cr,0,-.032,.11)
        box(.26,.006,.03,emit('#8fe0c8',1.1),0,-.027,.04,.004)
        for s in(-1,1): cyl(.03,.045,cr,s*.19,-.025,.075,rot=RT); cyl(.02,.05,black(),s*.19,-.03,.075,rot=RT)
        for i in range(5): box(.036,.02,.018,paint('#d9d4c4',.4),-.09+i*.045,-.03,.012,.004)
    for x in(.0,.86): 
        with At(x,-.03,.44): torus(.06,.008,cr,rot=RT); [box(.1,.01,.008,black(),0,0,-.03+i*.02,.002) for i in range(4)]
    light('SPOT',(-.2,-1.,1.25),46,'#ffc98a',.1,(0,0,.4),80,.8); light('AREA',(.9,-.8,.8),7,'#8f9cff',.7,(0,0,.4)); light('AREA',(0,-1.1,.5),6,'#a8b8ff',1.2,(0,0,.4))
nt=dict(dir=[.1,-.9],tint=[.95,.9,.98],shade=[.46,.42,.7],rim=[.6,.7,1.],rim_side=1,ambient=.4)
rd=dict(nt,tint=[.82,.86,1.],shade=[.4,.42,.76]); dy=dict(dir=[-.3,-.8],tint=[1,.98,.95],shade=[.6,.58,.76],rim=[1,1,1],rim_side=-1,ambient=.55)
mk=dict(drv=(.38,.72,.62),pas=(-.38,.72,.62),drvf=(.38,.72,0),hat=(-.37,.66,.7))
def q(t): return dict(hide=tuple(x for x,_,_ in VW if x!=t),only=(t,) if t!='nite' else ())
for t,l in(('nite',nt),('road',rd),('day',dy),('sea',dict(dy,tint=[1,.97,.9]))):
    cam('f_'+t,(.02,-1.62,1.34),(0,.8,1.02),33,fg=('FG',),light=l,marks=mk,**q(t))
    cam('d_'+t,(.42,-1.15,1.28),(.33,.8,1.14),44,nocam=('FG',),light=l,marks=mk,**q(t))
for t,l in(('nite',nt),('day',dy),('sea',dy)): cam('hat_'+t,(-.12,-.42,1.42),(-.36,.72,.80),40,nocam=('FG',),light=l,marks=mk,**q(t))
c=q('sea'); cam('nohat_sea',(.02,-1.62,1.34),(0,.8,1.02),33,fg=('FG',),light=dict(dy,tint=[1,.97,.9]),marks=mk,hide=c['hide']+('hat','hatbelt','bedding'),only=c['only'])
ex=dict(odo=lambda P:[[float(v) for v in proj(P,(20-.48+a*.098,-.09,.46+b*.028))] for a,b in((-1,1),(1,1),(1,-1),(-1,-1))],slot=lambda P:[[float(v) for v in proj(P,(20+.42+a*.15,-.06,.49+b*.018))] for a,b in((-1,1),(1,1),(1,-1),(-1,-1))])
cam('dash',(19.95,-1.25,.72),(19.97,0,.45),36,light=nt,extra=ex); cam('odo',(19.5,-.62,.55),(19.52,0,.475),44,light=nt,extra=ex); cam('deck',(20.42,-.72,.62),(20.42,0,.46),44,light=nt,extra=ex)
if __name__=='__main__': main('wag',exposure=.95)
