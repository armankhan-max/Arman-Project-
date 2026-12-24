"""props for 'Zero at sixty' sets, on top of lib_a"""
from lib_a import *
from lib_a import _stack
T=f'{W}/build/la/'
def snow(c='#e9effc'): return paint(c,.75,var=.05,bump=.25,bs=30)
def rubber(): return paint('#24212c',.7,bump=.3)
def white(c='#eceae4'): return paint(c,.3,coat=.4,var=.05,bump=.02)
def ground(x0,x1,y0,y1,m,h=.06,s=.35,n=60,flat=None,z=0):
    def f(u,v):
        x=x0+(x1-x0)*u; y=y0+(y1-y0)*v; k=1
        if flat: k=min(1,max(0,flat(x,y)))
        return (x,y,z+(h*nz(x,y,0,s)+h*.35*nz(x,y,3,s*4))*k+(k*.0))
    return sheet(f,n,n,m)
def pile(x,y,r,h,m=None,seed=0):
    return sph(1,m or snow(),x,y,0,(r,r*.8,h))
def hatY(sc=1.,ribbon=True):
    y=paint('#f4c22e',.75,var=.12,bump=.5,bs=160)
    lathe([(0,.115*sc),(.05*sc,.112*sc),(.085*sc,.09*sc),(.098*sc,.04*sc),(.105*sc,.012*sc),(.16*sc,.004*sc),(.215*sc,.012*sc),(.212*sc,.006*sc),(.10*sc,.0),(0,0)],y)
    if ribbon: lathe([(.107*sc,.012*sc),(.103*sc,.045*sc),(.099*sc,.045*sc)],paint('#c8324a',.45,sheen=.4),solid=.003); [soft(.05*sc,.012,.035*sc,paint('#c8324a',.45),.10*sc,-.045*sc+dy,.02*sc,(0,0,1.2+a)) for dy,a in((0,.4),(-.02,-.4))]
def wheel(x,y,r=.33):
    s=1 if y>0 else -1
    with At(x,y,r,rx=-s*pi/2):
        cyl(r,.2,rubber(),z=-.1,bev=.04); cyl(r*.66,.02,chrome(),z=.1); cyl(r*.5,.02,paint('#efe8d8',.35),z=.112); cyl(r*.18,.03,chrome(),z=.12)
def wagon(hood=True,lit=True,col='#3f8f8a',snowy=True,door=False):
    """faces +x, centre at origin, 4.9 x 1.84 x 1.5"""
    b=paint(col,.28,coat=.6,var=.08,bump=.02,scuff=.12); cr=chrome(); wd=wood('#7a4524','#b9753c','x',coat=.3); tr=paint('#e8c48a',.4); gl=paint('#26304e',.08,coat=1.,var=.1,bump=0); R0=.41
    def arch(cx): return [(cx+R0*math.cos(a),.33+R0*math.sin(a)) for a in np.linspace(pi,0,14)]
    low=[(-2.4,.42)]+[(-2.4,.42)][:0]+[p for p in arch(-1.42) if p[1]>=.33]+[(p[0],p[1]) for p in arch(1.42)]+[(2.36,.42),(2.42,.62),(2.36,.86),(2.2,.93),(1.0,1.0),(-2.38,1.0),(-2.44,.7)]
    if not hood: low=[q if q[0]<1.0 or q[1]<.8 else (q[0],.8) for q in low]
    prism(low,1.84,b,0,-.92,0,bev=.05); box(4.5,1.6,.2,black(),0,0,.24)
    if not hood: # engine bay
        for s in(-1,1): box(1.35,.12,.18,b,1.7,s*.86,.78,.04)
        box(.12,1.8,.2,b,2.34,0,.74,.04)
    gh=[(-2.32,.98),(-2.1,1.47),(.32,1.47),(1.02,.98)]
    prism([(-2.27,.98),(-2.07,1.44),(.3,1.44),(.96,.98)],1.56,gl,0,-.78,0,bev=.03)
    box(2.5,1.62,.06,b,-.9,0,1.44,.03)
    for s in(-1,1):
        for (xa,za,xb,zb) in((-2.3,1.0,-2.08,1.46),(-1.28,1.0,-1.24,1.46),(-.42,1.0,-.40,1.46),(.98,1.0,.32,1.46)):
            tube([(xa,s*.79,za),(xb,s*.775,zb)],.032,b,False)
        prism([(-2.36,.56),(2.28,.56),(2.3,.82),(1.9,.86),(-2.4,.86)] if 0 else [(-.98,.5),(.98,.5),(.98,.86),(-.98,.86)],.012,wd,0,s*.925-(.012 if s<0 else 0),0,bev=.003)
        prism([(1.86,.6),(2.3,.62),(2.28,.82),(1.86,.86)],.012,wd,0,s*.925-(.012 if s<0 else 0),0,bev=.003); prism([(-2.36,.6),(-1.86,.6),(-1.86,.86),(-2.36,.86)],.012,wd,0,s*.925-(.012 if s<0 else 0),0,bev=.003)
        for z in(.5,.86): tube([(-.98,s*.932,z),(.98,s*.932,z)],.012,tr,False)
        tube([(-2.4,s*.93,.93),(2.2,s*.93,.93)],.01,cr,False)
        for x in(.52,-.36): box(.14,.03,.025,cr,x,s*.945,.9)
        for x in(-1.42,1.42): wheel(x,s*.8)
        tube([(-2.0,s*.62,1.55),(.2,s*.62,1.55)],.015,cr,False); [tube([(x,s*.62,1.48),(x,s*.62,1.55)],.012,cr,False) for x in(-2,-.9,.2)]
        with At(2.38,s*.68,.74,ry=pi/2): cyl(.105,.05,cr); cyl(.085,.056,emit('#ffe9b0',9) if lit else glass('#f4f6ff',.5))
        box(.05,.2,.14,emit('#ff3a2a',2.) if lit else paint('#b0241e',.2,coat=.6),-2.43,s*.76,.68)
        if lit: light('SPOT',(2.55,s*.68,.74),260,'#ffdf9a',.08,(8,s*1.2,.1),58,.7,tag='beams')
    box(.05,1.05,.17,black(),2.4,0,.66); [box(.02,1.02,.012,cr,2.43,0,.68+i*.035) for i in range(5)]
    box(.12,1.86,.12,cr,2.46,0,.44,.03); box(.12,1.86,.12,cr,-2.48,0,.44,.03); 
    for y in(-.62,.62): tube([(.85,y*.2+.1,1.02),(.62,y*.6+.3,1.2)],.006,black(),False)
    box(.05,.1,.1,cr,.6,.98,1.06,.02); box(.05,.1,.1,cr,.6,-.98,1.06,.02)
    if snowy:
        soft(2.3,1.45,.13,snow(),-.9,0,1.5,r=.9,wr=.02,puff=.03)
        if hood: soft(1.1,1.5,.09,snow(),1.7,0,.93,(0,.045,0),r=.9,wr=.02,seed=3)
        soft(.3,1.4,.06,snow(),-2.2,0,1.2,(0,-1.1,0),r=.9)
def engine():
    g=metal('#6a6d78',.4); o=paint('#c9562f',.4,coat=.3)
    box(1.0,1.0,.1,black(),1.68,0,.46); box(.75,.5,.36,o,1.6,.0,.52,.04); [box(.7,.12,.09,g,1.6,s*.17,.88,.03) for s in(-1,1)]; cyl(.21,.09,black(),1.6,0,.95,bev=.02); cyl(.06,.03,chrome(),1.6,0,1.04)
    box(.28,.2,.22,paint('#2f6fb0',.4),1.35,-.62,.6); [cyl(.02,.03,brass(),1.3+i*.1,-.62,.82) for i in range(2)]; box(.06,1.1,.42,black(),2.2,0,.5); 
    lathe([(0,0),(.1,0),(.1,.18),(.05,.2),(0,.2)],paint('#e8e2c8',.3),1.35,.64,.62)
    tube([(2.15,.4,.86),(1.95,.42,.95),(1.75,.25,.92)],.03,black()); [tube([(1.4+i*.12,.2,.95),(1.4+i*.12,.33,1.02),(1.5+i*.08,.42,.8)],.008,paint('#d9a02a',.4)) for i in range(4)]
def pulley(r,x,y,z,d=.05):
    with At(x,y,z,rx=pi/2):
        lathe([(0,0),(r,0),(r*.86,d*.5),(r,d),(r*.8,d),(r*.72,d*.7),(r*.3,d*.7),(r*.28,d*1.2),(0,d*1.2)],metal('#9aa0ae',.3)); [cyl(r*.12,d*.8,black(),r*.5*math.cos(a),r*.5*math.sin(a),0) for a in np.linspace(0,2*pi,5,False)]
def washer(c='#f0eee6',door=True,open_=0,lit=False,w=.7,h=.98,d=.68,suds=False):
    m=white(c); box(w,d,h,m,0,0,.03,.03,seg=3); box(w*.98,.02,.19,paint('#3f8f9a',.35,coat=.4),0,-d/2-.005,h-.2,.008)
    for i,x in enumerate((-.24,-.16)): cyl(.02,.02,chrome(),x,-d/2-.01,h-.1,rot=RT)
    cyl(.045,.03,chrome(),.2,-d/2-.01,h-.1,rot=RT); box(.1,.012,.05,emit('#ffb84a',2.2) if lit else black(),.03,-d/2-.012,h-.125,.004)
    box(.11,.03,.12,chrome(),-.0,-d/2-.01,h-.3) if 0 else None
    with At(0,-d/2-.005,.44):
        torus(.225,.032,chrome(),rot=RT); cyl(.215,.01,paint('#1a2238',.25),0,.004,0,rot=RT)
        if suds: 
            r=random.Random(4); [sph(r.uniform(.02,.05),white('#dff2fb'),r.uniform(-.13,.13),-.0,r.uniform(-.16,.02),(1,.3,1)) for _ in range(30)]
        if door:
            with At(-.25*bool(open_),0,0,rz=-open_):
                sph(.2,glass('#bfe2f2',.2),.25*bool(open_),0,0,(1,.35,1)); torus(.19,.022,chrome(),.25*bool(open_),-.012,0,RT); box(.03,.05,.1,chrome(),.25*bool(open_)+.225,-.03,0,.01,c=True)
def dryer2(w=.76,d=.7):
    for k in(0,1):
        with At(0,0,k*.93+.05):
            box(w,d,.92,white('#dfe6e4'),bev=.025,seg=3); box(w*.94,.02,.14,paint('#d9824a',.35,coat=.4),0,-d/2-.004,.76,.006); cyl(.03,.03,chrome(),.24,-d/2-.01,.83,rot=RT)
            with At(0,-d/2-.004,.4): torus(.26,.03,chrome(),rot=RT); cyl(.25,.01,paint('#3a2a30',.3),0,.004,0,rot=RT); sph(.24,glass('#cfe0ea',.2),0,0,0,(1,.2,1)); box(.03,.05,.12,chrome(),.27,-.03,0,.01,c=True)
def fold_table(w=1.6,d=.7,h=.76,c='#e6dcc6'):
    box(w,d,.035,paint(c,.5,scuff=.2),0,0,h-.035,.012); m=metal('#8f96a8',.35)
    for s in(-1,1): tube([(s*w*.42,-d*.38,0),(s*w*.36,-d*.38,h-.04)],.014,m,False); tube([(s*w*.42,d*.38,0),(s*w*.36,d*.38,h-.04)],.014,m,False); tube([(s*w*.41,-d*.38,.2),(s*w*.41,d*.38,.2)],.01,m,False)
def towels(n=5,c=('#f4f0e8','#8fc4d8','#f2b84a','#e87a6a','#bfe0c0'),w=.38):
    for i in range(n): soft(w,w*.72,.055,fabric(c[i%len(c)],weave=200,bump=.6),nz(i*3.1)*.03,0,i*.05,(0,0,nz(i*2.2)*.12),r=.9,wr=.004,seed=i)
def basket(c='#3f8ad0',full=True):
    prism([(-.24,0),(.24,0),(.3,.28),(-.3,.28)],.42,paint(c,.4),0,-.21,0,bev=.03)
    if full: [soft(.3,.28,.12,fabric(k,weave=160),x,y,.22,(.2,.1,a),r=.9,wr=.03,seed=i) for i,(k,x,y,a) in enumerate((('#f2b84a',-.1,0,.3),('#f4f0e8',.12,.03,1),('#e2574c',.02,-.08,2)))]
def wallphone(c='#c8432f',handset=True):
    box(.2,.07,.28,paint(c,.3,coat=.5),0,-.035,0,.025,seg=3); cyl(.065,.015,paint('#f4ead2',.4),0,-.07,.1,rot=RT); [cyl(.01,.01,black(),.045*math.cos(a),-.086,.1+.045*math.sin(a),rot=RT) for a in np.linspace(.4,5.6,10)]
    if handset:
        with Tag('handset'): tube([(-.16,-.06,.27),(-.13,-.1,.3),(.0,-.115,.3),(.13,-.1,.3),(.16,-.06,.27)],.024,paint(c,.3,coat=.5)); [sph(.036,paint(c,.3,coat=.5),s*.15,-.075,.265) for s in(-1,1)]
    tube([(-.12,-.04,.0),(-.16,-.05,-.2),(-.08,-.05,-.36),(0,-.05,-.22),(.06,-.05,-.02)],.008,paint(c,.4))
def pine_tree(h=3.,x=0,y=0,seed=0,c='#2f6a5a',sn=True):
    with At(x,y,0,rz=seed):
        cyl(h*.035,h*.2,walnut('z'))
        for i in range(4):
            r=h*.26*(1-.2*i); z=h*(.14+.2*i); lathe([(r,0),(r*.96,.02),(r*.42,h*.2),(0,h*.32)],paint(c,.8,var=.3,bump=.8,bs=25),z=z,seg=18)
            if sn: lathe([(r*.86,h*.045),(r*.9,h*.05),(r*.4,h*.215),(0,h*.335)],snow(),z=z+.01,seg=16)
def lamp_post(h=4.2,on=260,c='#2c3350',col='#ffc676'):
    m=paint(c,.4); cyl(.06,h,m,r2=.045); tube([(0,0,h-.02),(0,-.3,h+.2),(0,-.9,h+.18)],.035,m); lathe([(.17,0),(.13,.07),(.03,.11)],m,0,-.95,h+.1,solid=.01); sph(.1,emit('#ffe2a4',20),0,-.95,h+.1,(1,1,.5))
    if on: light('SPOT',(0,-.95,h),on*4,col,.12,(0,-.95,0),110,.8)
def bubble(): pass
