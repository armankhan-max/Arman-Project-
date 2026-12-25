"""All 3D sets. usage: python sets.py [names]"""
import sys,os,random,skia as sk,numpy as np
from math import *
from geo import Geo,W
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../.claude/skills/make-video/fonts/')
TX=W+'/tex/';os.makedirs(TX+'gen',exist_ok=True)
_f={}
def font(n,z):
    if n not in _f:_f[n]=sk.Typeface.MakeFromFile(FD+n+'.ttf')
    return sk.Font(_f[n],z)
def C(s):return int(('ff' if len(s)==6 else '')+s,16)
def tex(name,w,h,fn):
    s=sk.Surface(w,h);c=s.getCanvas();c.clear(0xffffffff);fn(c,w,h);p=TX+'gen/'+name+'.png';s.makeImageSnapshot().save(p,sk.kPNG);return p
def text(c,t,x,y,z,col,f='ArchivoBlack-Regular',al=.5,maxw=None):
    F=font(f,z);w=F.measureText(t)
    if maxw and w>maxw:F=font(f,z*maxw/w);w=F.measureText(t)
    c.drawString(t,x-w*al,y,F,sk.Paint(Color=C(col),AntiAlias=True))
def R(c,x,y,w,h,col,r=0,st=0):
    p=sk.Paint(Color=C(col),AntiAlias=True)
    if st:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(st)
    c.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r,p)
def O(c,x,y,r,col,st=0):
    p=sk.Paint(Color=C(col),AntiAlias=True)
    if st:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(st)
    c.drawCircle(x,y,r,p)
def sign(g,name,t,bg,fg,w=1024,h=192,f='ArchivoBlack-Regular',emis=0,border=None):
    def d(c,W_,H):
        c.clear(C(bg))
        if border:R(c,8,8,W_-16,H-16,border,10,8)
        text(c,t,W_/2,H*.5+H*.24,H*.66,fg,f,maxw=W_*.9)
    g.mat(name,tex=tex(g.name+'_'+name,w,h,d),emis=emis)
def common(g,night=False):
    m=g.mat;T=lambda n:TX+n+'.jpg'
    m('asphalt',tex=T('asphalt'),scale=5,tint=(1.0,1.0,1.12) if not night else (.95,1,1.15),wet=1 if night else 0)
    m('pave',tex=T('pavement'),scale=3,tint=(1.5,1.42,1.36),wet=.5 if night else 0)
    m('brick1',tex=T('brick1'),scale=2.6,tint=(1.15,.92,.85));m('brick2',tex=T('brick3'),scale=2.4,tint=(1.25,1.0,.85));m('brick3',tex=T('brick1'),scale=2.6,tint=(.8,.55,.55))
    m('brickY',tex=T('brick3'),scale=2.4,tint=(1.6,1.28,.85))
    m('plaster',tex=T('plaster'),scale=4,tint=(1.3,1.1,.85));m('plasterB',tex=T('plaster'),scale=4,tint=(.55,.95,1.05));m('plasterP',tex=T('plaster'),scale=4,tint=(1.35,.8,.7))
    m('concrete',tex=T('concrete'),scale=3,tint=(1.5,1.5,1.5));m('grass',tex=T('grass'),scale=3,tint=(.75,1.25,.5));m('bark',tex=T('bark'),scale=1.2,tint=(1.1,.9,.8))
    m('wood',tex=T('woodfloor'),scale=2,tint=(1.3,1.0,.8));m('wood2',tex=T('woodfloor2'),scale=1.6,tint=(1.15,.85,.7));m('leather',tex=T('leather'),scale=1.2,tint=(1.3,.55,.5))
    m('leafA',col='5c9c3c');m('leafB',col='79b545');m('leafC',col='3f7f3f');m('leafO',col='e0912f');m('leafR',col='cf5a2c')
    for n,c in dict(white='f2ece2',cream='efdcb8',black='25212e',dark='3a3546',grey='8c8a94',lgrey='bdbac2',red='c93a34',dred='8d2b34',teal='1f8a88',dteal='17565f',yellow='f4b52c',orange='ea7a2c',blue='2f62c4',navy='26345f',green='3b8a51',dgreen='1f5240',pink='e88a9a',brown='7a4a32',dbrown='4f3026',skyb='a7d4ea',gold='d9a441',purple='6b4a94',steel='a9b1bd').items():m(n,col=c)
    m('skip',col='000000');m('leafIn',tex=TX+'gen/leafIn.png',scale=.8,tint=(.75,.75,.75))
    for q in 'ABCOR':m('C_leaf'+q,tex=TX+'gen/leaf%s.png'%q,alpha=1)
    m('winA',tex=TX+'gen/flats.png',gloss=2);m('winL',tex=TX+'gen/flats.png',gloss=2,emis=2.6,tint=(1,.80,.52));m('winL2',tex=TX+'gen/flats.png',gloss=2,emis=1.7,tint=(1,.70,.42));m('winB',tex=TX+'gen/flats.png',gloss=2,emis=1.3,tint=(.7,.88,1))
    m('shopW',tex=TX+'gen/shops.png',gloss=2,emis=0 if not night else 2.0,tint=(1,1,1) if not night else (1,.86,.64))
    m('glass',col='6d9dbd' if not night else '1d2740',gloss=1);m('glassD',col='3c5a78' if not night else '161d33',gloss=1)
    m('lit',col='ffd27a',emis=0 if not night else 2.2);m('lit2',col='ffb65c',emis=0 if not night else 1.6);m('litB',col='a9d8ff',emis=0 if not night else 1.4)
    m('bulb',col='fff1c4',emis=.6 if not night else 9);m('redL',col='ff3a2e',emis=2.5);m('amberL',col='ffae1c',emis=.15);m('greenL',col='2fe07a',emis=.15)
    m('line',col='e9e6dc',wet=.8 if night else 0);m('lineY',col='f0b428',wet=.8 if night else 0)
def window(g,x,z,w,h,y,night,rnd,frame='white',style=0):
    """window on a wall facing -y at plane y"""
    t=.09
    if night:gl=rnd.choices(['lit','lit2','litB','glassD','glass'],[3,2,.6,4,2])[0]
    else:gl=rnd.choice(['glass','glass','glassD'])
    q=random.Random(int(x*137+z*991+h*77+len(g.P)));i,j=q.randrange(4),q.randrange(2);uu=[(i/4,j/2),((i+1)/4,j/2),((i+1)/4,(j+1)/2),(i/4,(j+1)/2)];uu=uu if q.random()<.5 else [uu[1],uu[0],uu[3],uu[2]]
    g.quad([(x+t,y-.02,z+t),(x+w-t,y-.02,z+t),(x+w-t,y-.02,z+h-t),(x+t,y-.02,z+h-t)],dict(lit='winL',lit2='winL2',litB='winB').get(gl,'winA'),uu,k=.7)
    for a in ((x,z,x+t,z+h),(x+w-t,z,x+w,z+h),(x+t,z+h-t,x+w-t,z+h),(x+t,z+h*.5-.03,x+w-t,z+h*.5+.03)):g.box(a[0],y-.12,a[1],a[2],y,a[3],frame,'yxXzZ',k=.6)
    g.box(x-.1,y-.26,z-.13,x+w+.1,y,z,'concrete','yxXzZ',k=.7)
    if style==1:g.box(x-.1,y-.2,z+h,x+w+.1,y,z+h+.2,'concrete','yxXzZ',k=.7)
    if not night and rnd.random()<.35:
        c=rnd.choice(['cream','white','pink','teal']);b=h*rnd.uniform(.2,.6);g.quad([(x+t,y-.03,z+h-t-b),(x+w-t,y-.03,z+h-t-b),(x+w-t,y-.03,z+h-t),(x+t,y-.03,z+h-t)],c,k=.7)
def building(g,x0,w,y,dep,h,wall,rnd,night,shop=None,frame='white',fh=3.3,ww=1.25,back=False,gap=2.3,side='xX'):
    """front at plane y facing -y (use push/rz to face any way)"""
    g.box(x0,y,0,x0+w,y+dep,h,wall,'y'+side,k=1);g.box(x0,y,h,x0+w,y+dep,h+.02,'grey','Z',k=.3)
    g.box(x0-.15,y-.45,h-.5,x0+w+.15,y+.1,h+.35,rnd.choice(['concrete','cream','dteal','dred']),'yxXzZ');g.box(x0-.05,y-.25,h-.95,x0+w+.05,y,h-.5,'concrete','yxXz')
    n=max(1,int(w/gap));gg=w/n;z=4.6 if shop else 1.2
    while z+2.4<h-.8:
        for i in range(n):window(g,x0+gg*(i+.5)-ww/2,z,ww,1.95,y,night,rnd,frame,rnd.random()<.5)
        z+=fh
    if shop:
        s,aw,bg=shop;g.box(x0+.1,y-.35,3.45,x0+w-.1,y,4.25,bg,'yxXzZ')
        g.quad([(x0+.35,y-.37,3.5),(x0+w-.35,y-.37,3.5),(x0+w-.35,y-.37,4.2),(x0+.35,y-.37,4.2)],s,[(0,0),(1,0),(1,1),(0,1)],k=1.5)
        d=x0+w*.5;g.box(x0+.1,y-.14,0,x0+w-.1,y,.55,bg,'yxXZ')
        for a,b in ((x0+.3,d-.75),(d+.75,x0+w-.3)):
            i,j=[(0,1),(1,1),(2,1),(0,0),(1,0),(2,0)][dict(s1=0,s2=0,s3=1,s4=2,s5=2,s6=4,s7=1,s8=3).get(s,5)];e=(b-a)/2.6/(512/448);e=min(1,e);v0=0 if a<d else 1-e;g.quad([(a,y-.1,.6),(b,y-.1,.6),(b,y-.1,3.2),(a,y-.1,3.2)],'shopW',[((i+v0)/3,j/2),((i+v0+e)/3,j/2),((i+v0+e)/3,(j+1)/2),((i+v0)/3,(j+1)/2)])
            for i in range(6):
                q=a+.25+(b-a-.5)*i/5;g.box(q-.16,y-.2,.62,q+.16,y-.12,.62+rnd.uniform(.35,1.1),(rnd.choice(['red','yellow','teal','orange','pink','blue','green']),'skip')[1],'yxXZ',k=.8)
            for q in (a,b):g.box(q-.06,y-.2,.5,q+.06,y,3.4,bg,'yxX')
        g.quad([(d-.6,y-.1,0),(d+.6,y-.1,0),(d+.6,y-.1,2.6),(d-.6,y-.1,2.6)],'glassD');g.box(d-.7,y-.16,0,d-.58,y,2.75,bg,'yxX');g.box(d+.58,y-.16,0,d+.7,y,2.75,bg,'yxX');g.box(d-.7,y-.16,2.6,d+.7,y,2.8,bg,'yz')
        if aw:
            k=int(w/.5)
            for i in range(k):
                a=x0+.2+(w-.4)*i/k;b=x0+.2+(w-.4)*(i+1)/k;c=aw if i%2 else 'white'
                g.quad([(a,y-1.5,2.75),(b,y-1.5,2.75),(b,y-.2,3.42),(a,y-.2,3.42)],c,k=.8);g.quad([(a,y-1.5,2.5),(b,y-1.5,2.5),(b,y-1.5,2.75),(a,y-1.5,2.75)],c,k=.8);g.quad([(b,y-1.48,2.72),(a,y-1.48,2.72),(a,y-.2,3.39),(b,y-.2,3.39)],'dark',k=.5)
def fire_escape(g,x,w,y,z0,n,fh=3.3):
    for i in range(n):
        z=z0+i*fh;g.box(x,y-1.1,z,x+w,y,z+.06,'black','yxXzZ',k=.8)
        for a in np.arange(x,x+w+.01,.3):g.box(a-.015,y-1.1,z,a+.015,y-1.07,z+.95,'black','yxX',k=.4)
        g.box(x,y-1.12,z+.92,x+w,y-1.06,z+.98,'black','yzZ',k=.8)
        if i<n-1:
            a=np.array([x+.4,y-.8,z]);b=np.array([x+w-.4,y-.8,z+fh])
            for o in (0,.45):g.tube(a+[0,o,0],b+[0,o,0],.035,'black',5,k=.5)
            for t in np.linspace(.05,.95,11):q=a+(b-a)*t;g.box(q[0]-.1,q[1],q[2],q[0]+.1,q[1]+.45,q[2]+.03,'black','yzZ',k=.4)
def tree(g,x,y,h=5.5,leaf=('leafA','leafB','leafC'),rnd=random,r=1.6,z=0):
    g.cyl(x,y,z,z+h*.62,.2,'bark',.13,n=8,cap=False)
    for a in (0,2.1,4.2):g.tube((x,y,z+h*.5),(x+cos(a)*r*.6,y+sin(a)*r*.6,z+h*.78),.07,'bark',6,k=.6)
    for i in range(9):
        a=i*2.4;d=r*.62*(i%3)/2;g.ball(x+cos(a)*d,y+sin(a)*d,z+h*.72+(i%4)*r*.27,r*rnd.uniform(.45,.68),rnd.choice(leaf),9,6,.85,.07,k=.6)
def lamp(g,x,y,night,dx=1.6,e=350):
    g.cyl(x,y,0,.5,.16,'dgreen',.11,n=8);g.cyl(x,y,.5,6.2,.075,'dgreen',.055,n=8);g.tube((x,y,6.1),(x+dx,y,6.55),.045,'dgreen',6);g.box(x+dx-.3,y-.12,6.45,x+dx+.3,y+.12,6.6,'dgreen','yYxXZ');g.box(x+dx-.25,y-.1,6.42,x+dx+.25,y+.1,6.45,'bulb','zyYxX')
    if night:g.spot((x+dx,y,6.38),(0,0,-1),e,ang=150)
def signal(g,x,y,dx):
    g.cyl(x,y,0,6,.1,'dark',.08,n=8);g.tube((x,y,5.8),(x+dx,y,5.95),.06,'dark',6)
    for q in (x+dx,x+dx*.55):
        g.box(q-.2,y-.22,4.95,q+.2,y+.18,6.1,'yellow','yYxXzZ')
        for i,m in enumerate(('greenL','amberL','redL')):g.cyl(0,0,0,0,0.0001,'dark',n=3,cap=False) if 0 else g.quad([(q-.13,y-.23,5.02+i*.36),(q+.13,y-.23,5.02+i*.36),(q+.13,y-.23,5.28+i*.36),(q-.13,y-.23,5.28+i*.36)],m,k=2)
def hydrant(g,x,y):
    g.cyl(x,y,.15,.75,.13,'red',n=10);g.ball(x,y,.75,.14,'red',8,5);g.tube((x-.25,y,.55),(x+.25,y,.55),.06,'red');g.cyl(x,y,.15,.22,.18,'dred',n=10)
def trash(g,x,y):
    g.cyl(x,y,.15,.95,.27,'dgreen',.31,n=12,capmat='black');g.cyl(x,y,.9,1.0,.33,'dgreen',n=12,capmat='black')
def nyc(night=False):
    g=Geo('nyc_n' if night else 'nyc');common(g,night);r=random.Random(5)
    S=lambda n,t,b,fg,**k:sign(g,n,t,b,fg,emis=1.5 if night else 0,**k)
    S('s1','CAFÉ JOE','7a2f2a','ffe9c2');S('s2','PIZZA  99¢','c93a34','fff4d6');S('s3','LIVRES & CO.','1f5240','f3dfa8');S('s4','ÉPICERIE 24H','f4b52c','2b2030');S('s5','FLEURS','e88a9a','ffffff');S('s6','CHEZ LUNA','26213d','ffcf7a',f='PermanentMarker-Regular')
    S('s7','RECORDS','2f62c4','fff');S('s8','HARDWARE','ea7a2c','2b2030')
    # ground: road along y, crosswalk y -2..1.2, cross street y 9..19
    for a,b,k in ((-30,-8,.7),(-8,6,1.6),(6,24,1),(24,95,.45)):
        g.quad([(-7,a,0),(7,a,0),(7,b,0),(-7,b,0)],'asphalt',[(0,a/5),(14/5,a/5),(14/5,b/5),(0,b/5)],k=k)
    for s in (-1,1):
        g.quad([(s*7 if s>0 else -45,9,0),(45 if s>0 else -7,9,0),(45 if s>0 else -7,19,0),(s*7 if s>0 else -45,19,0)],'asphalt',k=.5)
        for a,b,k in ((-30,-8,.7),(-8,9,1.6),(19,95,.5)):
            x0,x1=sorted((s*7,s*11.5));g.box(x0,a,0,x1,b,.15,'pave','yYxXZ',k=k);xa=s*7;g.box(min(xa,xa-s*.0)-.0,a,0,xa+.001,b,.15,'concrete','xX',k=.5)
            g.box(min(xa,xa+s*.18),a,.15,max(xa,xa+s*.18),b,.165,'concrete','Z',k=.6)
        for a,b in ((9-4.5,9),(19,23.5)):
            x0,x1=sorted((s*11.5,s*45));g.box(x0,a,0,x1,b,.15,'pave','yYZ',k=.5)
    for i in range(13):x=-6.6+i*1.05;g.quad([(x,-2.2,.012),(x+.55,-2.2,.012),(x+.55,1.6,.012),(x,1.6,.012)],'line')
    g.quad([(-7,2.7,.012),(7,2.7,.012),(7,3.1,.012),(-7,3.1,.012)],'line')
    for y in list(np.arange(-28,-4,3.2))+list(np.arange(4.4,8,3.2))+list(np.arange(20,92,3.2)):
        g.quad([(-.08,y,.012),(.08,y,.012),(.08,y+1.7,.012),(-.08,y+1.7,.012)],'lineY',k=.7)
        for x in (-3.6,3.6):g.quad([(x-.06,y,.012),(x+.06,y,.012),(x+.06,y+1.2,.012),(x-.06,y+1.2,.012)],'line',k=.6)
    g.cyl(-2.2,-4,0,.014,.45,'dark',n=14)
    # buildings along the avenue. right side faces -x : local x -> world -y? use rotation
    W1=['brick1','plaster','brickY','brick3','plasterB','brick2','plasterP']
    def row(side):
        ys=[(-30,-19,14),(-19,-8.5,17),(-8.5,4.5,13.5),(23.5,35,20),(35,47,26),(47,60,22),(60,75,30),(75,92,26)] if side<0 else [(-30,-17,18),(-17,-6.5,13.5),(-6.5,4.5,16),(23.5,37,25),(37,49,19),(49,62,29),(62,78,24),(78,92,32)]
        sh=[('s7','blue','navy'),('s1','red','dred'),('s2','red','dgreen'),('s8','orange','navy'),('s5','pink','dteal'),None,None,None] if side<0 else [('s8','orange','navy'),('s3','green','dgreen'),('s6',None,'black'),('s4','yellow','dred'),('s2','red','dgreen'),None,None,None]
        for i,(a,b,h) in enumerate(ys):
            w=b-a
            if side<0:g.push(-11.5,a,0,pi/2);x0=0   # local x -> +y, faces +x
            else:g.push(11.5,b,0,-pi/2);x0=0
            wall=W1[(i*2+(3 if side>0 else 0))%7];building(g,0,w,0,12,h,wall,r,night,sh[i],r.choice(['white','cream','dgreen','black']))
            if i in (1,3):fire_escape(g,w*.3,w*.4,0,5.0,int((h-5)/3.3))
            g.pop()
    row(-1);row(1)
    # sides on cross street
    for s in (-1,1):
        for k,(a,b,h) in enumerate(((13,24,22),(24,36,17),(36,45,25))):
            x0,x1=sorted((s*a,s*b));building(g,x0,x1-x0,23.5,8,h+2,W1[(k+s)%7],r,night)
    # end of the avenue: the clock tower
    y=70;g.box(-6.5,y,0,6.5,y+14,46,'plaster','yxXZ',k=.8)
    for i in range(6):g.box(-6.5+i*2.6-.25,y-.5,0,-6.5+i*2.6+.25,y,46,'concrete','yxX',k=.7)
    for z in (9.5,20.5,33.5,46):g.box(-7.1,y-.9,z-.5,7.1,y,z+.3,'concrete','yxXzZ')
    g.box(-4,y+3,46,4,y+11,54,'plaster','yxX');g.cyl(0,y+7,54,64,1.2,'steel',.05,n=8)
    def bb(name,w,h,fn):g.mat(name,tex=tex(g.name+'_'+name,w,h,fn),emis=1.7 if night else .5)
    def ad1(c,w,h):
        c.clear(C('ef3f5b'));O(c,w*.78,h*.5,h*.62,'ffc93c');text(c,'FIZZ',w*.33,h*.55,h*.42,'ffffff');text(c,'du cola, en plus fort',w*.33,h*.8,h*.14,'ffe9a8','Kalam-Bold')
        R(c,w*.71,h*.16,w*.13,h*.72,'d62246',22);R(c,w*.71,h*.4,w*.13,h*.16,'ffffff');text(c,'FIZZ',w*.775,h*.52,h*.11,'d62246')
    def ad2(c,w,h):
        c.clear(C('152a5e'))
        for i in range(60):O(c,(i*97)%w,(i*61)%h,2+i%3,'88ffffff')
        text(c,'CHATS',w/2,h*.45,h*.36,'ffd23f','Anton-Regular');text(c,'DANS L\'ESPACE 4',w/2,h*.75,h*.25,'ff6fae','Anton-Regular')
    def ad3(c,w,h):c.clear(C('12b5a6'));text(c,'DORMIR',w/2,h*.48,h*.36,'ffffff');text(c,'quand ? plus tard.',w/2,h*.78,h*.18,'0b3f45','Kalam-Bold')
    bb('ad1',1024,448,ad1);bb('ad2',1024,512,ad2);bb('ad3',640,640,ad3)
    def board(x0,x1,yy,z0,z1,m):
        g.box(x0-.25,yy,z0-.25,x1+.25,yy+.5,z1+.25,'black','yxXzZ');g.quad([(x0,yy-.03,z0),(x1,yy-.03,z0),(x1,yy-.03,z1),(x0,yy-.03,z1)],m,[(0,0),(1,0),(1,1),(0,1)])
    board(-5.6,5.6,y-1.2,10.6,15.6,'ad2');board(-5.6,5.6,y-1.2,28.2,33,'ad1')
    # CLOCK board (dynamic quad drawn by the engine)
    g.box(-6.2,y-1.6,20.2,6.2,y,27.0,'black','yxXzZ');g.dyn['clock']=[[-5.9,y-1.64,20.5],[5.9,y-1.64,20.5],[5.9,y-1.64,26.7],[-5.9,y-1.64,26.7]]
    for i in range(24):
        for z in (20.35,26.85):g.box(-6.0+i*.522-.05,y-1.72,z-.05,-6.0+i*.522+.05,y-1.6,z+.05,'bulb','yxXzZ',k=.5)
    # side billboards
    for yy,m,z in ((26,'ad3',9),(39,'ad1',12)):
        g.box(-11.5,yy,z-.2,-11.1,yy+6.4,z+4.2,'black','XyYzZ');g.quad([(-11.07,yy+.2,z),(-11.07,yy+6.2,z),(-11.07,yy+6.2,z+4),(-11.07,yy+.2,z+4)],m,[(0,0),(1,0),(1,1),(0,1)])
        g.box(11.1,yy+4,z+.8,11.5,yy+10.4,z+5.2,'black','xyYzZ');g.quad([(11.07,yy+10.2,z+1),(11.07,yy+4.2,z+1),(11.07,yy+4.2,z+5),(11.07,yy+10.2,z+5)],'ad2',[(0,0),(1,0),(1,1),(0,1)])
    for s in (-1,1):
        for yy in (-14,-5.2,22,36,52):lamp(g,s*7.6,yy,night,-s*1.7)
        signal(g,s*7.5,3.4,-s*3.6);signal(g,s*7.5,20,-s*3.4)
        for yy in (-22,-11,28,44,58):tree(g,s*8.3,yy,5.6,rnd=r,z=.15);g.box(s*8.3-.6,yy-.6,.15,s*8.3+.6,yy+.6,.19,'dbrown','Z')
    hydrant(g,7.9,-.4);trash(g,-8.1,2.9);trash(g,8.2,5.2)
    # newspaper boxes / hot dog cart / bench
    for i,c in enumerate(('red','blue','yellow')):g.cbox(-10.7,-7.2+i*.6,.45,.5,.5,.75,c);g.cbox(-10.7,-7.2+i*.6,.15,.12,.12,.3,'black',faces='xXyY');g.quad([(-10.44,-7.4+i*.6,.85),(-10.44,-7.0+i*.6,.85),(-10.44,-7.0+i*.6,1.12),(-10.44,-7.4+i*.6,1.12)],'glass')
    g.push(9.6,2.2,.15);g.box(-1,-.5,.35,1,.5,1.05,'steel','yYxXzZ');g.box(-1.02,-.53,.7,1.02,-.5,.95,'red','y');g.cyl(-.7,-.52,.0,.02,.01,'black',n=3)
    for q in (-.7,.7):g.push(q,-.53,.28,0,1,pi/2);g.cyl(0,0,-.05,.05,.28,'black',n=12);g.pop()
    g.cyl(0,0,1.05,2.35,.03,'steel',n=6)
    for i in range(10):
        a,b=2*pi*i/10,2*pi*(i+1)/10;g.quad([(1.35*cos(a),1.35*sin(a),2.15),(1.35*cos(b),1.35*sin(b),2.15),(0,0,2.7),(0,0,2.7)],'yellow' if i%2 else 'red');g.quad([(1.33*cos(b),1.33*sin(b),2.14),(1.33*cos(a),1.33*sin(a),2.14),(0,0,2.66),(0,0,2.66)],'yellow' if i%2 else 'red')
    g.pop()
    if night:
        g.sky=(.05,.08,.2,1.0);g.sun((.3,.5,-1),(.45,.55,1),.25,10)
        for s,yy,c in ((-1,-13,(1,.6,.35)),(-1,-2,(1,.45,.35)),(1,-11,(.5,1,.6)),(1,-1,(1,.7,.35)),(1,29,(1,.8,.3)),(-1,29,(1,.6,.3)),(-1,41,(1,.4,.7))):g.area(s*10.6,yy,3.3,1.2,7,160,c,(-s*.4,0,-1))
    else:g.sky=(.55,.72,1,1.15);g.sun((.62,.55,-.95),(1,.86,.66),5.2,1.5)
    g.export()
def brook(night=False):
    """row of brownstones facing -y; stoop + yard sale. night version = the taxi stand on Mulberry"""
    g=Geo('brook_n' if night else 'brook');common(g,night);r=random.Random(8)
    sign(g,'sale','VIDE-GRENIER','fff3d2','c93a34',f='PermanentMarker-Regular',border='c93a34',h=360);sign(g,'mul','MULBERRY ST','1f6a45','ffffff',h=200)
    g.quad([(-30,-14,0),(30,-14,0),(30,-1,0),(-30,-1,0)],'asphalt',k=1.2);g.box(-30,-1,0,30,5,.15,'pave','yZ',k=1.3);g.box(-30,-1,.15,30,-.8,.165,'concrete','Z');g.box(-30,-14.2,0,30,-14,.15,'concrete','Y',k=.4);g.quad([(-30,-20,.15),(30,-20,.15),(30,-14,.15),(-30,-14,.15)],'pave',k=.5)
    for x in np.arange(-28,28,3.4):g.quad([(x,-7.5,.012),(x+1.8,-7.5,.012),(x+1.8,-7.35,.012),(x,-7.35,.012)],'lineY')
    walls=['brick3','plasterP','brick1','plaster','brick3','brickY','plasterB'];x=-29
    for i in range(7):
        w=8.2;building(g,x,w,5,9,12.5+(i%3)*1.2,walls[i],r,night,None,r.choice(['white','cream','black']),fh=3.5,gap=2.7)
        d=x+w*.72
        for k in range(7):g.box(d-.95,5-2.4+k*.34,.15,d+.95,5,.15+(k+1)*.19,'plasterP' if i%2 else 'brown','yxXZ')
        g.box(d-.6,4.9,1.48,d+.6,5,3.9,r.choice(['dgreen','dred','navy','teal']),'yxX');g.quad([(d-.35,4.88,2.5),(d+.35,4.88,2.5),(d+.35,4.88,3.6),(d-.35,4.88,3.6)],'lit' if night else 'glass');g.box(d-.85,4.6,3.9,d+.85,5,4.2,'concrete','yxXzZ')
        for s in (-1,1):
            g.tube((d+s*.95,2.6,1.1),(d+s*.95,4.9,2.45),.04,'black',6)
            for k in range(6):q=2.6+k*.45;g.tube((d+s*.95,q,.2+k*.25),(d+s*.95,q,1.1+k*.265),.02,'black',4,k=.5)
        g.box(d+.9,4.75,3.0,d+1.1,5,3.35,'bulb','yxXzZ')
        if night:g.point(d+1,4.4,3.1,45)
        for q in np.arange(x+.3,d-1.2,.28):g.tube((q,4.1,.15),(q,4.1,1.05),.018,'black',4,k=.4)
        g.box(x+.2,4.07,1.0,d-1.1,4.13,1.06,'black','yzZ');g.ball(x+1.6,4.6,.6,.55,'leafC',8,5,1,.08);g.ball(x+2.9,4.6,.5,.45,'leafA',8,5,1,.08);x+=w+.15
    for q in (-17,-6.5,9.5,20):tree(g,q,.4,6.6,('leafO','leafR','leafB'),r,2.0,z=.15);g.box(q-.7,-.3,.15,q+.7,1.1,.2,'dbrown','Z')
    for q in (-11.5,3.8,15):lamp(g,q,-.5,night,0.001,520)
    if not night:
        def table(x,y,w,c):
            g.box(x-w/2,y-.45,.9,x+w/2,y+.45,.96,c,'yYxXZz');g.box(x-w/2,y-.46,.45,x+w/2,y-.45,.9,c,'y')
            for a in (-1,1):
                for b in (-1,1):g.cbox(x+a*(w/2-.1),y+b*.35,.15,.06,.06,.75,'dbrown',faces='xXyY',k=.5)
            for i in range(int(w/.3)):
                q=x-w/2+.2+i*.3;t=r.randrange(5);c2=r.choice(['red','teal','yellow','blue','pink','green','orange','cream','gold'])
                if t==0:g.cyl(q,y+r.uniform(-.2,.25),.96,1.2,.07,c2,.05,n=8)
                if t==1:[g.box(q-.09,y-.05,.96+k*.05,q+.1,y+.22,1.005+k*.05,r.choice(['red','teal','navy','yellow','green']),'yxXZ',k=.8) for k in range(4)]
                if t==2:g.cbox(q,y+.1,.96,.2,.15,.24,c2);g.quad([(q-.07,y+.02,1.0),(q+.07,y+.02,1.0),(q+.07,y+.02,1.15),(q-.07,y+.02,1.15)],'glassD')
                if t==3:g.ball(q,y,1.06,.1,c2,8,5)
                if t==4:g.cyl(q,y,.96,1.3,.025,'gold',n=6);g.cyl(q,y,1.25,1.45,.13,c2,.06,n=10,cap=False)
        table(-3.2,2.6,2.6,'teal');table(.6,2.9,2.4,'red');table(-7.2,2.7,2.2,'yellow')
        g.quad([(-4.4,2.12,.47),(-2,2.12,.47),(-2,2.12,.88),(-4.4,2.12,.88)],'sale',[(0,0),(1,0),(1,1),(0,1)],k=2)
        # rack of clothes, chair, standing lamp
        g.tube((2.6,3.4,.15),(2.6,3.4,1.8),.03,'steel');g.tube((4.8,3.4,.15),(4.8,3.4,1.8),.03,'steel');g.tube((2.6,3.4,1.8),(4.8,3.4,1.8),.03,'steel')
        for i in range(12):g.box(2.75+i*.165,3.15,.75+r.random()*.15,2.85+i*.165,3.65,1.72,r.choice(['red','teal','navy','yellow','pink','cream','green','orange','purple']),'yYxX')
        g.sky=(.55,.6,.95,.85);g.sun((-.75,.75,-.62),(1,.66,.36),6.5,2)
    else:
        g.box(-2.2,-.9,.15,-2.05,-.75,3.2,'dgreen','yYxX');g.quad([(-3.2,-.92,2.75),(-1,-.92,2.75),(-1,-.92,3.2),(-3.2,-.92,3.2)],'mul',[(0,0),(1,0),(1,1),(0,1)])
        g.sky=(.05,.08,.2,1.0);g.sun((.3,.5,-1),(.45,.55,1),.25,10)
    g.export()
def office():
    g=Geo('office');common(g);g.mats['orange']['col']=[.33,.34,.37];g.mats['teal']['col']=[.40,.45,.47];r=random.Random(3);g.mat('carp',tex=TX+'carpet.jpg',scale=2.5,tint=(1.0,1.9,2.6));g.mat('ceil',col='f3efe6');g.mat('panel',col='fff6df',emis=5)
    def city(c,w,h):
        c.drawRect(sk.Rect.MakeWH(w,h),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,h)],[C('7fc4ee'),C('fbe8c6')])))
        q=random.Random(4)
        for L,co in ((0,'9db9d0'),(1,'7d9cbb'),(2,'5f7fa3')):
            x=-20
            while x<w:
                b=q.randint(40,110);t=h*(.25+.17*L)+q.randint(0,int(h*.25));R(c,x,t,b,h,co)
                for i in range(int(b/14)):
                    for j in range(int((h-t)/18)):
                        if q.random()<.6:R(c,x+6+i*14,t+8+j*18,7,9,'ffe9b0' if q.random()<.3 else 'c5d9e8')
                x+=b+q.randint(-6,20)
        R(c,w*.63,h*.1,16,h,'8299b5');R(c,w*.61,h*.2,56,h,'8299b5')
    g.mat('city',tex=TX+'gen/office_city.png',emis=1.5)
    # meeting room x -6..6, y 0..9, z 0..3.3 ; camera from -y. screen on back wall
    g.quad([(-7,-5,0),(7,-5,0),(7,9,0),(-7,9,0)],'carp',k=1.2);g.quad([(-7,9,3.4),(7,9,3.4),(7,-5,3.4),(-7,-5,3.4)],'ceil',k=.6)
    g.quad([(-7,9,0),(7,9,0),(7,9,3.4),(-7,9,3.4)],'plasterB');g.box(-7,8.9,0,7,9,.14,'white','yZ');g.box(-7,8.93,1.0,7,9,1.06,'wood','yzZ')
    g.quad([(7,9,0),(7,-5,0),(7,-5,3.4),(7,9,3.4)],'plaster');g.quad([(-7,-5,0),(-7,-5,3.4),(7,-5,3.4),(7,-5,0)],'plaster',k=.3)
    # window wall left
    g.quad([(-9,-9,-.5),(-9,13,-.5),(-9,13,4.2),(-9,-9,4.2)],'city',[(0,0),(1,0),(1,1),(0,1)],k=.4)
    g.box(-7.1,-5,0,-6.9,9,.75,'white','XZ');g.box(-7.1,-5,2.95,-6.9,9,3.4,'white','Xz')
    for y in np.arange(-5,9.1,2.33):g.box(-7.12,y-.07,.75,-6.88,y+.07,2.95,'dark','XyY')
    g.box(-6.95,-5,.72,-6.65,9,.78,'wood','XZzyY')
    # screen
    g.box(-2.6,8.8,1.15,2.6,8.95,3.15,'black','yxXzZ');g.dyn['screen']=[[-2.5,8.78,1.25],[2.5,8.78,1.25],[2.5,8.78,3.05],[-2.5,8.78,3.05]]
    # table
    g.box(-2.2,1.2,.72,2.2,6.6,.8,'wood2','yYxXZz',k=1.4);g.box(-.5,1.8,0,.5,6.0,.72,'dbrown','yYxX',k=.6)
    for i in range(4):
        for s in (-1,1):
            x=s*2.75;y=2+i*1.25;g.cbox(x,y,.44,.55,.55,.09,'teal' if (i+s)%2 else 'orange');g.box(min(x+s*.24,x+s*.32),y-.28,.5,max(x+s*.24,x+s*.32),y+.28,1.15,'teal' if (i+s)%2 else 'orange');g.cyl(x,y,.05,.44,.04,'steel',n=6)
            for a in range(5):g.tube((x,y,.1),(x+.28*cos(a*1.257),y+.28*sin(a*1.257),.05),.025,'black',4,k=.5)
            g.box(s*1.55-.15,y-.11,.803,s*1.55+.15,y+.11,.812,'white','Z');g.cyl(s*1.2,y+.25,.8,.9,.04,r.choice(['red','yellow','white','teal']),.045,n=8)
    for i in range(3):g.box(-1.3+i*.02,8.5,0,-1.29,8.5,.0,'white','y') if 0 else None
    # plants, cabinet, art, whiteboard on the right
    for x,y in ((-6.1,8.2),(6.2,8.2)):
        g.cyl(x,y,0,.5,.24,'orange',.31,n=12,capmat='dbrown')
        for i in range(12):
            a=i*2.4;l=.75+.3*(i%3);p=np.array([x,y,.5]);q=p+[.35*l*cos(a),.35*l*sin(a),l*.75];e=q+[.38*l*cos(a),.38*l*sin(a),.12-.1*(i%3)];s=np.array([-sin(a),cos(a),0])*.11
            g.quad([p-s*.3,p+s*.3,q+s,q-s],'leafC' if i%2 else 'leafA');g.quad([q-s,q+s,e+s*.1,e-s*.1],'leafC' if i%2 else 'leafA')
    g.box(4.6,8.35,0,5.7,8.9,.9,'wood','yxXZ');g.cyl(5.0,8.6,.9,1.25,.13,'steel',n=10);g.cbox(5.4,8.6,.9,.24,.24,.3,'black')
    def art(c,w,h):c.clear(C('f6e3b4'));O(c,w*.4,h*.42,w*.28,'ea7a2c');R(c,w*.1,h*.6,w*.8,h*.3,'1f8a88');O(c,w*.7,h*.66,w*.16,'26345f')
    g.mat('art',tex=tex('art',256,320,art));g.box(4.3,8.92,1.45,5.7,8.99,3.0,'dbrown','yxXzZ');g.quad([(4.38,8.9,1.53),(5.62,8.9,1.53),(5.62,8.9,2.92),(4.38,8.9,2.92)],'art',[(0,0),(1,0),(1,1),(0,1)])
    def clk(c,w,h):
        c.clear(C('f2ece2'));O(c,w/2,h/2,w*.46,'25212e',14)
        for i in range(12):a=i*pi/6;O(c,w/2+w*.36*cos(a),h/2+w*.36*sin(a),6,'25212e')
        p=sk.Paint(Color=C('25212e'),StrokeWidth=12,AntiAlias=True);c.drawLine(w/2,h/2,w*.5,h*.22,p);c.drawLine(w/2,h/2,w*.7,h*.42,p)
    g.mat('wclk',tex=tex('wclk',256,256,clk));g.box(-4.1,8.9,2.1,-3.4,8.98,2.8,'dark','yxXzZ');g.quad([(-4.05,8.88,2.15),(-3.45,8.88,2.15),(-3.45,8.88,2.75),(-4.05,8.88,2.75)],'wclk',[(0,0),(1,0),(1,1),(0,1)])
    for x in (-3.4,0,3.4):
        for y in (0,4,7):g.box(x-.6,y-.6,3.36,x+.6,y+.6,3.39,'panel','z',k=.4)
    g.sky=(.6,.75,1,.3);g.area(-6.6,2,1.9,2.2,13,260,(1,.86,.66),(1,0,-.35));g.sun((.9,.25,-.55),(1,.85,.6),0,2)
    g.export()
def lobby():
    g=Geo('lobby');common(g);g.mat('tiles',tex=TX+'tiles.jpg',scale=2.4,tint=(1.5,1.45,1.35));g.mat('ceil',col='f3efe6');g.mat('panel',col='fff3d6',emis=6)
    sign(g,'co','GRIMES & CO.','2a2438','ffcf7a',h=200,emis=.5)
    g.quad([(-7,-6,0),(7,-6,0),(7,5,0),(-7,5,0)],'tiles',k=1.3);g.quad([(-7,5,3.8),(7,5,3.8),(7,-6,3.8),(-7,-6,3.8)],'ceil',k=.6);g.quad([(-7,5,0),(7,5,0),(7,5,3.8),(-7,5,3.8)],'plaster');g.box(-7,4.94,0,7,5,1.1,'wood2','yZ');g.box(-7,4.9,1.1,7,5,1.17,'dbrown','yZz')
    g.quad([(7,5,0),(7,-6,0),(7,-6,3.8),(7,5,3.8)],'plasterP');g.quad([(-7,-6,0),(-7,5,0),(-7,5,3.8),(-7,-6,3.8)],'plasterP');g.quad([(7,-6,0),(-7,-6,0),(-7,-6,3.8),(7,-6,3.8)],'plaster',k=.3)
    for x in (-2.2,2.2):
        g.box(x-1.15,4.78,0,x-.95,5,2.75,'gold','yxX');g.box(x+.95,4.78,0,x+1.15,5,2.75,'gold','yxX');g.box(x-1.15,4.78,2.55,x+1.15,5,2.8,'gold','yzZxX')
        for s in (0,1):g.box(x-.95+s*.96,4.86,0,x-.01+s*.96,4.9,2.55,'steel','yxX')
        g.box(x-.3,4.75,2.95,x+.3,4.95,3.2,'black','yxXzZ');g.quad([(x-.12,4.74,3.0),(x+.12,4.74,3.0),(x,4.74,3.16),(x,4.74,3.16)],'redL')
        g.box(x+1.35,4.84,1.25,x+1.5,4.94,1.6,'steel','yxXzZ');g.box(x+1.39,4.82,1.45,x+1.46,4.84,1.52,'bulb','yxXzZ')
    g.box(-.95,4.86,3.0,.95,4.95,3.4,'black','yxXzZ') if 0 else g.quad([(-1.0,4.88,1.75),(1.0,4.88,1.75),(1.0,4.88,2.15),(-1.0,4.88,2.15)],'co',[(0,0),(1,0),(1,1),(0,1)],k=2)
    for x in (-5.6,5.6):
        g.cyl(x,4.2,0,.6,.28,'teal',.36,n=12,capmat='dbrown')
        for i in range(12):
            a=i*2.4;l=.9+.3*(i%3);p=np.array([x,4.2,.6]);q=p+[.33*l*cos(a),.33*l*sin(a),l*.8];e=q+[.4*l*cos(a),.4*l*sin(a),.1-.1*(i%3)];s=np.array([-sin(a),cos(a),0])*.13
            g.quad([p-s*.3,p+s*.3,q+s,q-s],'leafC' if i%2 else 'leafA');g.quad([q-s,q+s,e+s*.1,e-s*.1],'leafC' if i%2 else 'leafA')
    for x in (-4.2,0,4.2):
        for y in (-3.5,.2,3):g.box(x-.7,y-.35,3.75,x+.7,y+.35,3.79,'panel','z',k=.4)
    g.sky=(.6,.7,.9,.15);g.area(-3,-5.4,2.4,6,2,120,(1,.85,.65),(.35,1,-.3));g.export()
def court():
    g=Geo('court');common(g);r=random.Random(12);g.mat('ct',tex=TX+'concrete.jpg',scale=4,tint=(.75,1.5,1.45));g.mat('key',tex=TX+'concrete.jpg',scale=4,tint=(2.0,.95,.7))
    g.quad([(-18,-14,0),(18,-14,0),(18,13,0),(-18,13,0)],'pave',k=.5);g.quad([(-9,-9,.01),(9,-9,.01),(9,8.5,.01),(-9,8.5,.01)],'ct',k=1.2)
    # hoop on right side (x=8), playing toward +x
    g.quad([(4.0,-2.2,.018),(8.4,-2.2,.018),(8.4,2.2,.018),(4.0,2.2,.018)],'key',k=1.3)
    def ln(x0,y0,x1,y1,w=.07):
        a=np.array([x0,y0,.025]);b=np.array([x1,y1,.025]);d=b-a;n=np.array([-d[1],d[0],0])/np.hypot(d[0],d[1])*w/2;g.quad([a-n,b-n,b+n,a+n],'line',k=.8)
    for a in ((-8.4,-8,8.4,-8),(-8.4,8,8.4,8),(8.4,-8,8.4,8),(-8.4,-8,-8.4,8),(-1.5,-8,-1.5,8),(4,-2.2,8.4,-2.2),(4,2.2,8.4,2.2),(4,-2.2,4,2.2)):ln(*a)
    for cx,cy,rr,a0,a1 in ((-1.5,0,1.8,0,2*pi),(4,0,1.8,pi/2,3*pi/2),(8,0,6.4,pi*.62,pi*1.38)):
        n=30
        for i in range(n):a=a0+(a1-a0)*i/n;b=a0+(a1-a0)*(i+1)/n;ln(cx+rr*cos(a),cy+rr*sin(a),cx+rr*cos(b),cy+rr*sin(b))
    g.cyl(9.3,0,0,3.3,.1,'navy',n=10);g.tube((9.3,0,3.2),(8.35,0,3.5),.07,'navy');g.box(8.3,-.95,2.95,8.38,.95,4.05,'white','xXyYzZ',k=2);g.box(8.28,-.32,3.1,8.3,.32,3.55,'red','x',k=2);g.box(8.275,-.26,3.16,8.28,.26,3.49,'white','x',k=2)
    for i in range(16):
        a,b=2*pi*i/16,2*pi*(i+1)/16;c=(8.0,0,3.05);P=lambda t,q,z:(c[0]+q*cos(t),c[1]+q*sin(t),z);g.tube(P(a,.25,3.05),P(b,.25,3.05),.022,'orange',5,k=2)
        g.tube(P(a,.25,3.04),P(a+.4,.17,2.6),.008,'white',3,k=.6);g.tube(P(a,.25,3.04),P(a-.4,.17,2.6),.008,'white',3,k=.6)
    # fence at back + brick buildings + trees + skyline
    for x in np.arange(-15,15.1,2.5):g.cyl(x,9.3,0,3.8,.05,'steel',n=6)
    g.tube((-15,9.3,3.8),(15,9.3,3.8),.04,'steel');g.tube((-15,9.3,.1),(15,9.3,.1),.04,'steel')
    for i in np.arange(-15,15,.42):g.tube((i,9.3,.1),(i+3.7,9.3,3.8),.009,'steel',3,k=.3);g.tube((i+3.7,9.3,.1),(i,9.3,3.8),.009,'steel',3,k=.3)
    x=-24
    for i,(w,h,wl) in enumerate(((10,14,'brick1'),(9,18,'plasterP'),(11,12,'brickY'),(9,20,'plasterB'),(10,15,'brick3'))):building(g,x,w,15,6,h,wl,r,False,None,r.choice(['white','cream']));x+=w+.1
    g.push(20,14,0,-pi/2);building(g,0,16,-4,8,15,'brick1',r,False);g.pop();g.push(-20,-8,0,pi/2);building(g,0,20,-3,8,13,'brick2',r,False);g.pop()
    for q in (-12,-6.5,-1,5.2,11.5):tree(g,q,11.4,6,rnd=r,r=1.9)
    for i in range(3):g.box(-13.8,-4+i*0,.2+i*.35,-13.0-0+i*0,4,.3+i*.35,'wood','XyYZ') if i==0 else g.box(-13.8-i*.6,-4,.2+i*.38,-13.0-i*.6,4,.3+i*.38,'wood','XyYZ')
    g.sky=(.55,.72,1,1.2);g.sun((.55,.8,-1.1),(1,.88,.7),5.2,1.5);g.export()
def rest():
    """restaurant interior. front window on the left wall (x=-6) toward the street; camera from -y"""
    g=Geo('rest');common(g);r=random.Random(9);g.mat('tiles',tex=TX+'tiles.jpg',scale=2.2,tint=(1.3,.95,.75));g.mat('wallR',tex=TX+'plaster.jpg',scale=4,tint=(.95,.36,.33));g.mat('ceil',col='4a2a33');g.mat('flame',col='ffd27a',emis=14);g.mat('shade',col='ffb14e',emis=3.2)
    sign(g,'menu','LE PLAT DU CHEF','20352f','f3e6c8',f='CaveatBrush-Regular',w=512,h=512)
    g.quad([(-6,-5,0),(7,-5,0),(7,7,0),(-6,7,0)],'tiles',k=1.3);g.quad([(-6,7,3.6),(7,7,3.6),(7,-5,3.6),(-6,-5,3.6)],'ceil',k=.6)
    g.quad([(-6,7,0),(7,7,0),(7,7,3.6),(-6,7,3.6)],'wallR');g.box(-6,6.92,0,7,7,1.15,'wood2','yZ',k=1);g.box(-6,6.88,1.15,7,7,1.23,'gold','yzZ')
    for x in np.arange(-5.6,7,1.3):g.box(x,6.89,.15,x+1.0,6.92,1.0,'dbrown','yxXzZ',k=.8)
    g.quad([(7,7,0),(7,-5,0),(7,-5,3.6),(7,7,3.6)],'wallR');g.quad([(7,-5,0),(-6,-5,0),(-6,-5,3.6),(7,-5,3.6)],'wallR',k=.3)
    # window wall x=-6
    g.box(-6.15,-5,0,-6,7,.7,'wood2','XZ');g.box(-6.15,-5,2.9,-6,7,3.6,'wallR','Xz')
    for y in (-5,-2.6,-.2,2.2,4.6,7):g.box(-6.15,y-.07,.7,-5.97,y+.07,2.9,'dbrown','XyY')
    g.box(-6.05,-5,.7,-5.7,7,.76,'dbrown','XZz');g.dyn['street']=[[-7.6,-9,-.6],[-7.6,11,-.6],[-7.6,11,5.4],[-7.6,-9,5.4]]
    # bar at the back right
    g.box(2.6,4.6,0,7,5.4,1.1,'wood2','yxZ',k=1.2);g.box(2.45,4.45,1.1,7,5.5,1.18,'dbrown','yxXzZ')
    for k in range(3):
        g.box(3,6.55,1.5+k*.55,6.9,6.95,1.55+k*.55,'dbrown','yxXzZ')
        for i in range(18):q=3.15+i*.21;h=r.uniform(.22,.38);c=r.choice(['dgreen','gold','dred','teal','orange','cream','blue']);g.cyl(q,6.75,1.55+k*.55,1.55+k*.55+h*.65,.055,c,n=7,cap=False,k=.7);g.cyl(q,6.75,1.55+k*.55+h*.65,1.55+k*.55+h,.045,c,.02,n=7,k=.7)
    for i in range(4):x=3.2+i*1.0;g.cyl(x,4.0,.7,.78,.2,'leather',n=12);g.cyl(x,4.0,0,.7,.03,'steel',n=6);g.cyl(x,4,0,.04,.2,'steel',n=10)
    # tables: main (0,1.6), table six (-3.4,4.4), others
    def table(x,y,rr=.55,h=.76):
        g.cyl(x,y,h-.03,h,rr+.03,'white',n=20,capmat='white',k=1.6);g.cyl(x,y,h-.28,h-.02,rr+.05,'white',rr+.03,n=20,cap=False);g.cyl(x,y,0,h-.05,.05,'black',n=8);g.cyl(x,y,0,.05,.3,'black',n=12)
        g.cyl(x,y,h,h+.05,.05,'gold',n=8);g.cyl(x,y,h+.05,h+.22,.02,'white',n=6);g.ball(x,y,h+.25,.022,'flame',6,4,1.8);g.point(x,y,h+.42,9,(1,.62,.3),.05)
        for s in (-1,1):g.cyl(x+s*rr*.62,y,h,h+.012,.14,'cream',n=14);g.cyl(x+s*rr*.62,y-.22,h,h+.1,.008,'skyb',n=5);g.cyl(x+s*rr*.62,y-.22,h+.1,h+.2,.02,'skyb',.045,n=8)
    def chair(x,y,s):
        g.cbox(x,y,.42,.46,.46,.07,'leather');xb=x+s*.23
        for a in (-.19,.19):g.box(min(xb,xb+s*.04),y+a-.02,0,max(xb,xb+s*.04),y+a+.02,1.02,'dbrown','xXyYZ');g.box(x-s*.2-.02,y+a-.02,0,x-s*.2+.02,y+a+.02,.42,'dbrown','xXyY')
        g.box(min(xb,xb+s*.05),y-.23,.65,max(xb,xb+s*.05),y+.23,1.05,'leather','xXyYZz')
    for x,y in ((0,1.6),(-3.6,4.2),(-3.5,-.4),(3.4,1.9)):table(x,y);chair(x-1.0,y,-1);chair(x+1.0,y,1)
    for x,y in ((0,1.8),(-3.5,4.3),(-3.5,-.4),(3.4,2.0),(4.6,4.9)):
        g.cyl(x,y,2.5,3.6,.012,'black',n=4,cap=False);g.cyl(x,y,2.22,2.5,.26,'dteal',.06,n=14,cap=False);g.ball(x,y,2.26,.08,'shade',8,5);g.point(x,y,2.05,42,(1,.7,.4),.12)
    for i,(x,z,w,h,c) in enumerate(((-4.9,1.6,.9,1.2,'teal'),(-2.5,1.75,1.2,.85,'yellow'),(-.6,1.6,.8,1.1,'orange'))):
        g.box(x,6.9,z,x+w,6.98,z+h,'gold','yxXzZ');g.quad([(x+.07,6.88,z+.07),(x+w-.07,6.88,z+.07),(x+w-.07,6.88,z+h-.07),(x+.07,6.88,z+h-.07)],c);g.quad([(x+w*.25,6.87,z+h*.2),(x+w*.75,6.87,z+h*.2),(x+w*.6,6.87,z+h*.7),(x+w*.4,6.87,z+h*.7)],'cream')
    g.quad([(.7,6.87,1.5),(2.2,6.87,1.5),(2.2,6.87,2.9),(.7,6.87,2.9)],'menu',[(0,0),(1,0),(1,1),(0,1)],k=1.5)
    for x,y in ((-5.4,6.3),(2,6.4)):
        g.cyl(x,y,0,.5,.22,'gold',.28,n=12,capmat='dbrown')
        for i in range(12):
            a=i*2.4;l=.75+.3*(i%3);p=np.array([x,y,.5]);q=p+[.33*l*cos(a),.33*l*sin(a),l*.8];e=q+[.35*l*cos(a),.35*l*sin(a),.1-.1*(i%3)];s=np.array([-sin(a),cos(a),0])*.11;g.quad([p-s*.3,p+s*.3,q+s,q-s],'leafC' if i%2 else 'leafA');g.quad([q-s,q+s,e+s*.1,e-s*.1],'leafC' if i%2 else 'leafA')
    g.sky=(.1,.14,.3,.4);g.area(-6.3,1,2,2,10,60,(.45,.6,1),(1,0,-.2));g.export()
ALL=dict(subway=lambda:subway(),apt=lambda:apt(),roof=lambda:roof(),nyc=nyc,nyc_n=lambda:nyc(True),brook=brook,brook_n=lambda:brook(True),office=office,lobby=lobby,court=court,rest=rest)
def subway():
    g=Geo('subway');common(g);g.res=2048;g.mat('panel',col='fff8ea',emis=5);g.mat('wall',col='e4e8ea');g.mat('floor',tex=TX+'concrete.jpg',scale=2.5,tint=(.75,.8,.95));g.mat('seat',col='f08a2c');g.mat('seat2',col='f4b52c')
    X=6
    g.quad([(-X,-4,0),(X,-4,0),(X,2,0),(-X,2,0)],'floor');g.quad([(-X,2,2.7),(X,2,2.7),(X,-4,2.7),(-X,-4,2.7)],'wall',k=.6)
    g.quad([(X,-4,0),(-X,-4,0),(-X,-4,2.7),(X,-4,2.7)],'wall',k=.3);g.quad([(X,2,0),(X,-4,0),(X,-4,2.7),(X,2,2.7)],'wall');g.quad([(-X,-4,0),(-X,2,0),(-X,2,2.7),(-X,-4,2.7)],'wall')
    g.box(-X,1.9,0,X,2,1.05,'wall','yZ');g.box(-X,1.9,2.02,X,2,2.7,'wall','yz')
    for a,b in((-X,-4.6),(-2.5,-2.1),(-.2,.2),(2.1,2.5),(4.6,X)):g.box(a,1.9,1.05,b,2,2.02,'wall','yxX')
    for a in(-2.1,.2):
        for q in((a,1.05,a+1.9,1.1),(a,1.97,a+1.9,2.02),(a,1.05,a+.05,2.02),(a+1.85,1.05,a+1.9,2.02)):g.box(q[0],1.86,q[1],q[2],1.9,q[3],'dark','yxXzZ')
    for s in(-1,1):
        x=s*3.55;g.box(x-1.05,1.8,0,x+1.05,1.88,2.15,'steel','yxXZ')
        for a in(-.95,.05):g.box(x+a,1.77,1.0,x+a+.9,1.8,1.95,'dark','yxX')
        g.box(x-.03,1.76,0,x+.03,1.81,2.1,'black','y')
    g.dyn['tunnel']=[[-X,2.35,.7],[X,2.35,.7],[X,2.35,2.3],[-X,2.35,2.3]]
    for i in range(8):
        x=-1.96+i*.56;m='seat' if i%2 else 'seat2';g.box(x-.255,1.3,.42,x+.255,1.85,.47,m,'yxXZz');g.box(x-.255,1.79,.47,x+.255,1.88,1.0,m,'yxXZ')
    g.box(-2.3,1.4,.1,2.3,1.85,.4,'dark','yxX')
    for x in(-2.35,2.35):g.tube((x,1.25,0),(x,1.25,2.7),.025,'steel')
    for x in(-4.6,4.6):g.tube((x,-.6,0),(x,-.6,2.7),.03,'steel')
    g.tube((-X,.9,2.05),(X,.9,2.05),.022,'steel')
    ads=[('INSOMNIE ?','PAREIL.','ffcf3a','26345f'),('AVOCATS !','on crie aussi','c93a34','ffffff'),('PIZZA RAT','recrute','1f8a88','fff1c4'),('APPRENEZ LE FRANÇAIS','non.','6b4a94','ffffff'),('DENTS','gardez-les','e88a9a','2a2438')]
    for i,(a,b,c1,c2) in enumerate(ads):
        def d(c,w,h,a=a,b=b,c1=c1,c2=c2):c.clear(C(c1));text(c,a,w/2,h*.52,h*.42,c2,maxw=w*.9);text(c,b,w/2,h*.85,h*.24,c2,'Kalam-Bold')
        g.mat('ad%d'%i,tex=tex('sub_ad%d'%i,512,160,d),emis=.35);x=-5.1+i*2.05;g.quad([(x,1.88,2.13),(x+1.8,1.88,2.13),(x+1.8,1.8,2.6),(x,1.8,2.6)],'ad%d'%i,[(0,0),(1,0),(1,1),(0,1)])
    for x in(-4,-1.4,1.4,4):g.box(x-.9,-.2,2.66,x+.9,.15,2.69,'panel','z',k=.4)
    g.sky=(.7,.8,1,.35);g.area(0,-3.5,2.2,10,1.5,90,(1,.95,.88),(0,1,-.3));g.export()
def apt():
    g=Geo('apt');common(g,True);g.res=2048;r=random.Random(5);g.mat('floorW',tex=TX+'woodfloor.jpg',scale=2,tint=(1.3,1.0,.8));g.mat('wallp',col='4a7f86');g.mat('sofa',tex=TX+'leather.jpg',scale=1.2,tint=(1.5,.75,.55));g.mat('rug',tex=TX+'carpet.jpg',scale=1.5,tint=(2.4,1.3,.9));g.mat('shade',col='ffdc96',emis=3)
    def city(c,w,h):
        c.drawRect(sk.Rect.MakeWH(w,h),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,h)],[C('10183a'),C('3a3568')])));q=random.Random(2)
        for L,co in((0,'27305c'),(1,'1a2148'),(2,'10142f')):
            x=-10
            while x<w:
                b=q.randint(50,120);t=h*(.2+.2*L)+q.randint(0,int(h*.2));R(c,x,t,b,h,co)
                for i in range(int(b/14)):
                    for j in range(int((h-t)/18)):
                        if q.random()<.35:R(c,x+6+i*14,t+8+j*18,7,9,q.choice(['ffd27a','ffb65c','a9d8ff']))
                x+=b+q.randint(-6,12)
    g.mat('cityn',tex=TX+'gen/apt_cityn.png',emis=.9)
    g.quad([(-5,-4,0),(5,-4,0),(5,4,0),(-5,4,0)],'floorW',k=1.2);g.quad([(-5,4,2.9),(5,4,2.9),(5,-4,2.9),(-5,-4,2.9)],'cream',k=.5);g.quad([(-5,4,0),(5,4,0),(5,4,2.9),(-5,4,2.9)],'wallp');g.quad([(5,4,0),(5,-4,0),(5,-4,2.9),(5,4,2.9)],'wallp');g.quad([(-5,-4,0),(-5,4,0),(-5,4,2.9),(-5,-4,2.9)],'wallp');g.quad([(5,-4,0),(-5,-4,0),(-5,-4,2.9),(5,-4,2.9)],'wallp',k=.3)
    g.box(-5,3.94,0,5,4,.16,'white','yZ');g.quad([(-1.8,.2,.012),(1.8,.2,.012),(1.8,2.6,.012),(-1.8,2.6,.012)],'rug')
    g.quad([(-3.9,3.93,1.0),(-1.9,3.93,1.0),(-1.9,3.93,2.4),(-3.9,3.93,2.4)],'cityn',[(0,0),(1,0),(1,1),(0,1)])
    for q in((-4.0,.92,-1.8,1.0),(-4.0,2.4,-1.8,2.48),(-4.0,1,-3.9,2.4),(-1.9,1,-1.8,2.4),(-2.93,1,-2.87,2.4)):g.box(q[0],3.86,q[1],q[2],3.95,q[3],'white','yxXzZ')
    # sofa facing -y
    g.box(-1.35,2.15,.12,1.35,3.05,.44,'sofa','yxXZ');g.box(-1.35,2.8,.44,1.35,3.15,1.0,'sofa','yxXZ')
    for s in(-1,1):g.box(min(s*1.35,s*1.62),2.1,.1,max(s*1.35,s*1.62),3.15,.68,'sofa','yxXZ');g.cbox(s*1.05,2.72,.47,.42,.16,.4,'yellow' if s>0 else 'teal')
    g.box(-.01,2.14,.12,.01,2.15,.44,'dbrown','y')
    # lamp from the yard sale, on a stool
    g.cyl(2.45,2.9,0,.5,.22,'wood',n=12);g.cyl(2.45,2.9,.5,.95,.09,'green',.05,n=10);g.cyl(2.45,2.9,.92,1.28,.26,'shade',.14,n=14)
    # shelf w/ books
    g.box(3.3,3.55,0,4.8,3.95,2.2,'dbrown','xXZ');g.box(3.3,3.9,0,4.8,3.95,2.2,'dbrown','y')
    for k in range(5):
        z=.1+k*.5;g.box(3.3,3.55,z-.03,4.8,3.93,z,'wood','yzZ');x=3.36
        if k<4:
            while x<4.65:w=r.uniform(.04,.09);g.box(x,3.62,z,x+w,3.9,z+r.uniform(.26,.4),r.choice(['red','teal','yellow','cream','navy','orange','pink','green']),'yxXZ',k=.8);x+=w+.005
    def art(c,w,h):c.clear(C('fff3da'));O(c,w*.35,h*.4,w*.22,'c93a34');O(c,w*.65,h*.55,w*.25,'f4b52c');R(c,w*.15,h*.72,w*.7,h*.08,'26345f')
    g.mat('art',tex=tex('aptart',400,280,art));g.box(-.75,3.93,1.45,.75,3.98,2.45,'dbrown','yxXzZ');g.quad([(-.68,3.92,1.52),(.68,3.92,1.52),(.68,3.92,2.38),(-.68,3.92,2.38)],'art',[(0,0),(1,0),(1,1),(0,1)])
    g.box(-.8,.75,.36,.8,1.35,.42,'wood2','yYxXzZ')
    for x in(-.7,.7):
        for y in(.82,1.28):g.box(x-.03,y-.03,0,x+.03,y+.03,.36,'dbrown','yYxX')
    g.point(2.45,2.85,1.5,60,(1,.72,.4),.2);g.area(0,-2.5,1.6,2,1.2,60,(.55,.72,1),(0,1,-.1));g.point(-3.2,1,2.4,25,(1,.7,.45),.3);g.sky=(.3,.35,.7,.25);g.export()
def roof():
    g=Geo('roof');common(g);r=random.Random(8);g.mat('tar',tex=TX+'concrete.jpg',scale=3,tint=(.95,.9,.98))
    g.quad([(-9,-6,0),(9,-6,0),(9,9,0),(-9,9,0)],'tar',k=1.4)
    g.box(-9,8.7,0,9,9.1,1.0,'brick1','yZY');g.box(-9.1,8.6,1.0,9.1,9.2,1.12,'concrete','yYzZ');g.box(-9.4,-6,0,-9,9,1.0,'brick1','XZ');g.box(9,-6,0,9.4,9,1.0,'brick1','xZ')
    # pigeon loft (left)
    g.box(-5.2,3.4,.5,-1.6,5.2,.6,'wood','yxXZz');g.box(-5.2,5.1,.6,-1.6,5.2,2.3,'green','y');g.box(-5.2,3.4,.6,-5.1,5.2,2.3,'green','xX');g.box(-1.7,3.4,.6,-1.6,5.2,2.3,'green','xX');g.quad([(-5.5,3.0,2.25),(-1.3,3.0,2.25),(-1.3,5.4,2.75),(-5.5,5.4,2.75)],'dred');g.quad([(-5.5,5.4,2.7),(-1.3,5.4,2.7),(-1.3,3.0,2.2),(-5.5,3.0,2.2)],'dred')
    for x in(-5.1,-3.4,-1.7):
        for y in(3.5,5.1):g.box(x-.05,y-.05,0,x+.05,y+.05,.5,'dbrown','yYxX')
    g.box(-5.2,3.4,1.42,-1.6,5.15,1.48,'wood','yzZ')
    for i in range(1,5):g.box(-5.2+i*.72-.03,3.42,.6,-5.2+i*.72+.03,5.1,2.25,'wood','yxX')
    for i in range(24):x=-5.1+i*.15;g.box(x,3.38,.6,x+.012,3.39,2.25,'steel','y',k=.4) if (i//5)!=2 else None
    # water tower, vents, chairs, string lights
    g.push(5.6,6.4)
    for a in range(4):g.tube((.9*cos(a*pi/2+.78),.9*sin(a*pi/2+.78),0),(.8*cos(a*pi/2+.78),.8*sin(a*pi/2+.78),2.6),.07,'dark',6)
    g.cyl(0,0,2.6,5.0,1.35,'wood',1.25,n=18);g.cyl(0,0,5.0,5.8,1.5,'dbrown',.05,n=18)
    for z in(2.9,3.7,4.5):g.cyl(0,0,z,z+.06,1.38,'dark',n=18,cap=False)
    g.pop()
    g.cyl(1.4,7.4,0,1.2,.22,'steel',n=12);g.cyl(1.4,7.4,1.2,1.4,.34,'steel',.1,n=12);g.box(2.2,6.9,0,3.4,7.9,.9,'steel','yxXZ')
    for x,c in((1.9,'teal'),(3.2,'red')):g.box(x-.26,3.2,.4,x+.26,3.7,.45,c,'yxXZ');g.box(x-.26,3.66,.45,x+.26,3.72,.95,c,'yxXZ');[g.tube((x+a,3.2+b,0),(x+a,3.2+b,.42),.018,'steel',5) for a in(-.24,.24) for b in(.03,.48)]
    # skyline
    for i in range(60):
        L=i%3;y=22+L*17+r.uniform(0,8);x=r.uniform(-60,60);w=r.uniform(6,12);h=r.uniform(2,12)+L*7;m=r.choice(['brick1','brick2','plaster','brickY','plasterB','concrete','plasterP']);g.box(x,y,-14,x+w,y+8,h,m,'yxXZ',k=.12)
        for a in np.arange(x+.8,x+w-1.2,1.9):
            for z in np.arange(-3,h-1.8,2.8):g.quad([(a,y-.03,z),(a+1,y-.03,z),(a+1,y-.03,z+1.6),(a,y-.03,z+1.6)],r.choice(['glass','glassD','lit']),k=.08)
        g.box(x-.2,y-.2,h,x+w+.2,y+8.2,h+.35,'concrete','yxXZ',k=.1)
    g.sky=(.5,.66,.95,1.0);g.sun((.62,.7,-.75),(1,.88,.68),4.2,1.5);g.export()

if __name__=='__main__':
    for n in sys.argv[1:] or ALL:ALL[n]()
