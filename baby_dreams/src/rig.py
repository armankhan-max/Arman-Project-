"""2D ink-outlined character rig (skia). Local units: centimetres, feet at (0,0), y down."""
import skia as sk
from math import sin,cos,pi,hypot,atan2,sqrt,degrees,exp
INK='2a1446'
c=None                      # current canvas, set by use()
def use(cv):
    global c;c=cv
def hx(s,a=1.0):
    s=s.lstrip('#');s=''.join(q*2 for q in s) if len(s)==3 else s;v=int(s[-6:],16);al=int(255*a) if len(s)==6 else int(int(s[:2],16)*a);return (al<<24)|v
def mix(a,b,t):
    a=a.lstrip('#');b=b.lstrip('#');return ''.join('%02x'%int(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(0,2,4))
def dark(s,t=.28):return mix(s,'3b1a5c',t)
def lite(s,t=.3):return mix(s,'fff8e8',t)
def P(s,w=0,a=1,blur=0,cap=True):
    p=sk.Paint(AntiAlias=True,Color=hx(s,a))
    if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeJoin(sk.Paint.kRound_Join);p.setStrokeCap(sk.Paint.kRound_Cap if cap else sk.Paint.kButt_Cap)
    if blur:p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,blur))
    return p
OW=2.7                      # outline width
def path(*seg,close=True):
    """seg: ('m',x,y) ('l',..) ('q',cx,cy,x,y) ('c',...)"""
    p=sk.Path()
    for s in seg:
        k=s[0]
        if k=='m':p.moveTo(*s[1:])
        elif k=='l':p.lineTo(*s[1:])
        elif k=='q':p.quadTo(*s[1:])
        elif k=='c':p.cubicTo(*s[1:])
    if close:p.close()
    return p
def smooth(pts,close=True,k=.5):
    """catmull-rom through points"""
    n=len(pts);p=sk.Path();p.moveTo(*pts[0]);r=range(n if close else n-1)
    g=(lambda i:pts[i%n]) if close else (lambda i:pts[max(0,min(n-1,i))])
    for i in r:
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);p.cubicTo(b[0]+(d[0]-a[0])*k/3*1.0,b[1]+(d[1]-a[1])*k/3,d[0]-(e[0]-b[0])*k/3,d[1]-(e[1]-b[1])*k/3,d[0],d[1])
    if close:p.close()
    return p
LX,LY=-1,-.6                # light comes from this side (local, before flip)
def shape(p,col,ow=None,sh=5,dk=.24):
    """fill + soft cel shadow crescent + ink outline"""
    if sh:
        c.save();c.clipPath(p,sk.ClipOp.kIntersect,True);c.drawPath(p,P(dark(col,dk)));c.translate(LX*sh,LY*sh);c.drawPath(p,P(col));c.restore()
    else:c.drawPath(p,P(col))
    ow=OW if ow is None else ow
    if ow:c.drawPath(p,P(INK,ow))
def oval(x,y,a,b,col,ow=0,sh=0):
    p=sk.Path();p.addOval(sk.Rect.MakeLTRB(x-a,y-b,x+a,y+b));shape(p,col,ow,sh)
def rr(x,y,w,h,r,col,ow=0,sh=0):
    p=sk.Path();p.addRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r);shape(p,col,ow,sh)
def line(col,w,*a,al=1):
    p=sk.Path();p.moveTo(*a[:2])
    for i in range(2,len(a),2):p.lineTo(*a[i:i+2])
    c.drawPath(p,P(col,w,al))
def curve(col,w,x,y,cx,cy,x2,y2):
    p=sk.Path();p.moveTo(x,y);p.quadTo(cx,cy,x2,y2);c.drawPath(p,P(col,w))
def limb(pts,w,col,ow=None,w2=None):
    """bent limb: outline, shadow, light"""
    ow=OW if ow is None else ow;p=sk.Path();p.moveTo(*pts[0])
    (x0,y0),(x1,y1),(x2,y2)=pts;p.quadTo(x1,y1,x2,y2) if 0 else (p.lineTo(x0+(x1-x0)*.72,y0+(y1-y0)*.72),p.quadTo(x1,y1,x1+(x2-x1)*.28,y1+(y2-y1)*.28),p.lineTo(x2,y2))
    c.drawPath(p,P(INK,w+ow*2));c.drawPath(p,P(dark(col,.24),w));c.save();c.translate(LX*w*.13,LY*w*.13);c.drawPath(p,P(col,w*.72));c.restore()
def ik(sx,sy,hx_,hy,a,b,bend):
    dx,dy=hx_-sx,hy-sy;d=hypot(dx,dy) or 1e-6;m=(a+b)*.995
    if d>m:hx_,hy=sx+dx/d*m,sy+dy/d*m;dx,dy=hx_-sx,hy-sy;d=m
    q=(a*a-b*b+d*d)/(2*d);h=sqrt(max(0,a*a-q*q));return (sx+dx/d*q-dy/d*h*bend,sy+dy/d*q+dx/d*h*bend),(hx_,hy)
def hand(x,y,ang,kind,s,skin,d=1):
    """four rounded fingers; ang = forearm direction"""
    c.save();c.translate(x,y);c.rotate(degrees(ang));c.scale(s,s*d)
    F={'relax':[((3,-3),(8,-4)),((4,0),(9.6,-.6)),((3,3),(8.6,3)),((0,-4),(3,-8))],
       'open':[((3,-3),(10,-7.4)),((4,-1),(12.4,-1.8)),((4,1.6),(11.6,3.8)),((0,-4),(2,-10.4)),((3,3),(8.4,8))],
       'point':[((3,-3),(14.5,-3.4)),((4,.4),(7.4,.4)),((3,3),(7,3.4)),((0,-3.4),(4,-6.4))],
       'grip':[((3,-3.4),(6.4,-2.4)),((4,0),(7.2,.4)),((3,3),(6.4,3.2)),((0,-4),(4.4,-5.6))]}[kind]
    for a,b in F:line(INK,4.6+OW*1.7/s,*a,*b)
    c.drawCircle(1,0,6.1+OW*.85/s,P(INK))
    for a,b in F:line(skin,4.6,*a,*b)
    c.drawCircle(1,0,6.1,P(skin));c.drawCircle(-.4,-1.2,3.6,P(lite(skin,.35)))
    for a,b in F[:3]:line(INK,.9,a[0]+2.4,a[1]+2.1,b[0]*.8,b[1]+2.2,al=.55)
    c.restore()
# ------------------------------------------------------------------ cast
IV='fff4ea';TAN='f0c096';BRN='b87a50';DBR='8a5636'
AD=dict(L=56,T=47,SW=29,HW=19,R=37,aw=13,lw=15);KD=dict(L=35,T=34,SW=21.5,HW=15,R=32,aw=11,lw=13);BB=dict(L=13,T=21,SW=12.5,HW=12.5,R=23,aw=9.5,lw=11)
def ch(b,**k):return dict(b,skin=IV,hairc='40213a',hair='noah',top='2f8f93',bot='3a3560',shoe='f3ece0',eye=1,**{}) | k
CAST=dict(
 noah=ch(KD,hair='noah',hairc='6b3a2c',top='22999a',style='hoodie',bot='3a4a80',shoe='f06a4a'),
 june=ch(KD,skin=BRN,hair='buns',hairc='2e1a34',top='f47c5a',style='stripes',top2='ffd9a0',bot='6a3f8a',shoe='ffd35a',girl=1,R=31),
 mila=ch(BB,hair='curl',hairc='8a4a34',top='b79af0',style='onesie',top2='f6ecff',girl=1,baby=1),
 gbaby=ch(BB,hair='curl2',hairc='3b2338',top='f6b84a',style='onesie',top2='fff0c8',girl=1,baby=1),
 b1=ch(BB,skin=TAN,hair='tuft',hairc='2e1a34',top='f28a5a',style='onesie',top2='fff0d8',baby=1),
 b2=ch(BB,skin=IV,hair='bald',hairc='e8b04a',top='58b6a8',style='onesie',top2='e8fff4',baby=1),
 b3=ch(BB,skin=BRN,hair='puffs',hairc='2a1830',top='f2c33f',style='onesie',top2='fff4c8',girl=1,baby=1),
 b4=ch(BB,skin=BRN,hair='puffs',hairc='2a1830',top='ea6a86',style='onesie',top2='ffe0e8',girl=1,baby=1),
 mum=ch(AD,hair='bob',hairc='a8452e',top='4f9a5b',style='cardigan',top2='fff0d8',bot='4a4478',shoe='7a3f4a',girl=1),
 nan=ch(AD,hair='bun',hairc='efe6f0',top='8a4f9e',style='cardigan',top2='f7dfe8',bot='5b4a70',shoe='6a4a5a',girl=1,glasses=1,old=1,L=48,SW=25,skirt=1),
 thomas=ch(AD,hair='thomas',hairc='f6f0ee',top='ffc928',style='raincoat',bot='3a4a70',shoe='2f3a58',beard=1,SW=31,HW=22,old=1),
 bruno=ch(AD,skin=TAN,hair='baker',hairc='5a3030',top='f7f1e6',style='apron',top2='d2573f',bot='4a4a68',stache=1,SW=33,HW=27,R=38),
 voss=ch(AD,hair='slick',hairc='221a34',top='4a4a6e',style='suit',top2='f4f0f4',bot='3a3a5a',shoe='1e1830',SW=32,HW=18,L=66),
 nurse=ch(AD,skin=DBR,hair='pony',hairc='2a1830',top='6fb6e0',style='scrubs',top2='ffffff',bot='5a9fd0',shoe='ffffff',girl=1),
 doctor=ch(AD,skin=TAN,hair='curly',hairc='4a2634',top='fbfaf6',style='coat',top2='4fa8a0',bot='4a4a70',glasses=1,girl=1),
 driver=ch(AD,skin=IV,hair='cap',hairc='7a4a34',top='34568f',style='shirt',top2='f4f0e4',bot='2c2c4c',stache=1),
 oldman=ch(AD,skin=IV,hair='flat',hairc='dcd2d8',top='9a6a4a',style='cardigan',top2='f0e4cc',bot='5a5060',glasses=1,old=1,L=50),
 oldnoah=ch(AD,hair='noahold',hairc='f2ecf2',top='22999a',style='cardigan',top2='f4e6cc',bot='4a4468',shoe='7a4a3a',glasses=1,old=1),
 oldmila=ch(AD,hair='curlold',hairc='d8ccdc',top='b79af0',style='cardigan',top2='fff4e6',bot='6a5a86',shoe='6a4a5a',girl=1,old=1,L=50),
 shopper=ch(AD,skin=DBR,hair='curly',hairc='2a1830',top='e0a53a',style='shirt',top2='fff',bot='3f5a80',girl=1),
 dad2=ch(AD,skin=TAN,hair='slick',hairc='3a2030',top='c8563f',style='stripes',top2='ffe2b0',bot='3f4a70'),
 fishman=ch(AD,skin=IV,hair='flat',hairc='8a5a3a',top='f4f6f2',style='apron',top2='3f7fae',bot='2f4a60',stache=1,SW=33,HW=26))
import random as _r
for _i in range(14):
    q=_r.Random(_i*7+3);CAST[f'x{_i}']=ch(AD,skin=q.choice([IV,TAN,BRN,DBR,IV]),hair=q.choice(['bob','slick','curly','pony','flat','noah','bun','buns']),hairc=q.choice(['40213a','2a1830','a8452e','d9a441','7a4a34','dcd2d8']),top=q.choice(['e2574a','3f7fae','f0b03c','59a96a','8a4f9e','d98a5a','4a5fb0']),style=q.choice(['shirt','cardigan','stripes','hoodie','coat']),top2=q.choice(['fff0d8','ffd9a0','dfe8ff']),bot=q.choice(['3a3560','4a4468','5a4a50','3f4a70']),girl=q.random()<.5,L=q.choice([50,56,60]))
MOOD={ # brow(raise, tilt in/out), lid, mouth
 'normal':(0,0,0,'flat'),'happy':(3,1,0,'smile'),'soft':(2,-2,.18,'smile'),'sad':(1,-6,.12,'frown'),'worried':(3,-6,0,'wavy'),'wow':(9,-1,-.25,'o'),
 'angry':(-3,7,.2,'frown'),'sly':(0,4,.38,'smirk'),'serious':(-2,3,.1,'flat'),'sleep':(0,-1,1,'tiny'),'laugh':(5,-1,2,'grin'),'cry':(2,-8,2,'wail'),'dry':(0,0,.45,'flat'),'tear':(3,-6,.1,'smileq'),'think':(4,4,.1,'side')}
def face(k,R,mood,talk,turn,lookx,looky,t,seed,blink=True,tears=False):
    br,bt,lid,mt=MOOD[mood];baby=k.get('baby');old=k.get('old');skin=k['skin'];inkf='2a1446'
    fx=turn*.30*R;ey=(.16 if baby else .08)*R;sp=(.36 if baby else .345)*R;er=R*(.135 if baby else .115);eh=R*(.20 if baby else .175)
    if old:eh*=.86
    bl=0
    if blink and lid<1:
        ph=(t+seed*1.37)%3.7
        if ph<.16:bl=sin(pi*ph/.16)
    ck='f7a2a0' if skin==IV else ('ec8a6a' if skin==TAN else 'c8603f')
    for h in(-1,1):
        sq=1-.22*max(0,h*turn);x=fx+h*sp*(1-.12*abs(turn));c.drawOval(sk.Rect.MakeLTRB(x*1.12-.16*R,ey+.24*R,x*1.12+.16*R,ey+.40*R),P(ck,a=.55 if (k.get('girl') or baby or mood in('happy','laugh','soft','tear')) else .28,blur=1.6))
        if lid==2:   # happy / crying squeezed arcs
            u=-1 if mood=='laugh' else 1;curve(inkf,R*.085,x-er*1.25,ey+(.04 if u<0 else -.02)*R,x,ey-u*-.22*R if u<0 else ey+.17*R,x+er*1.25,ey+(.04 if u<0 else -.02)*R)
        elif lid==1 or bl>.72:curve(inkf,R*.075,x-er*1.2,ey+.02*R,x,ey+.14*R,x+er*1.2,ey+.02*R)
        else:
            hgt=eh*(1-bl*.9)*(1-min(0,lid)*1.0);ex=x+lookx*er*.55;eyy=ey+looky*er*.5
            c.save();
            if lid>0:c.clipRect(sk.Rect.MakeLTRB(x-R,ey-eh+2*eh*lid*.9,x+R,ey+R))
            c.drawOval(sk.Rect.MakeLTRB(ex-er*sq,eyy-hgt,ex+er*sq,eyy+hgt),P(inkf))
            if bl<.4:c.drawCircle(ex-er*.28+lookx*er*.1,eyy-hgt*.42,er*.36,P('ffffff'));c.drawCircle(ex+er*.32,eyy+hgt*.42,er*.17,P('ffffff',a=.75))
            c.restore()
            if lid>0:line(inkf,R*.06,x-er*1.25,ey-eh+2*eh*lid*.9,x+er*1.25,ey-eh+2*eh*lid*.9)
            if k.get('girl') and not baby and not old:line(inkf,R*.05,x+h*er*.9,ey-eh*.65,x+h*er*1.75,ey-eh*.95)
        if old and lid!=2:curve(dark(skin,.35),1.1,x-er,ey+eh*1.4,x,ey+eh*1.75,x+er,ey+eh*1.4)
        by=ey-eh-R*.135-br*R*.022-(talk*R*.03);q=bt*R*.018
        bw=R*(.075 if not baby else .05);bc=mix(k['hairc'],INK,.55) if not old else 'a99aae'
        line(bc,bw,x-er*1.35,by+(q if h==1 else -q)*1,x+er*1.35,by+(-q if h==1 else q)*1)
        if tears:
            tt=(t*.8+.5*h+.5)%1;c.drawOval(sk.Rect.MakeLTRB(x+h*er*.6-2,ey+eh+tt*R*.5,x+h*er*.6+2,ey+eh+tt*R*.5+5.5),P('a9dcff',a=.95*(1-tt)+.05))
    mx=fx*1.12;my=R*(.52 if baby else .5);mw=R*(.17 if baby else .2)
    if k.get('stache'):my+=R*.06
    if talk>.06 and mood!='sleep':
        o=min(1,talk);a=mw*(.85+.25*o)*(1.1 if mt in('smile','grin') else .9);b=R*(.05+.17*o);p=sk.Path();p.addOval(sk.Rect.MakeLTRB(mx-a,my-b*.8,mx+a,my+b*1.2))
        c.drawPath(p,P('5a1838'));c.save();c.clipPath(p,sk.ClipOp.kIntersect,True);c.drawOval(sk.Rect.MakeLTRB(mx-a*.7,my+b*.35,mx+a*.7,my+b*1.9),P('f07f8c'))
        if not baby:c.drawRect(sk.Rect.MakeLTRB(mx-a*.72,my-b*1.2,mx+a*.72,my-b*.42),P('ffffff'))
        c.restore();c.drawPath(p,P(inkf,R*.05))
    elif mt=='smile' or mt=='smileq':curve(inkf,R*.065,mx-mw,my-.01*R,mx,my+.17*R,mx+mw,my-.01*R)
    elif mt=='smirk':curve(inkf,R*.065,mx-mw*.8,my+.05*R,mx+.05*R,my+.10*R,mx+mw,my-.06*R)
    elif mt=='frown':curve(inkf,R*.065,mx-mw*.85,my+.08*R,mx,my-.06*R,mx+mw*.85,my+.08*R)
    elif mt=='flat':line(inkf,R*.06,mx-mw*.6,my+.02*R,mx+mw*.6,my+.02*R)
    elif mt=='tiny':curve(inkf,R*.05,mx-mw*.35,my,mx,my+.05*R,mx+mw*.35,my)
    elif mt=='side':line(inkf,R*.06,mx-mw*.1,my+.03*R,mx+mw*.8,my-.02*R)
    elif mt=='wavy':
        p=sk.Path();p.moveTo(mx-mw,my+.04*R);p.cubicTo(mx-mw*.5,my-.08*R,mx-mw*.2,my+.12*R,mx+mw*.1,my+.02*R);p.cubicTo(mx+mw*.4,my-.07*R,mx+mw*.7,my+.08*R,mx+mw,my);c.drawPath(p,P(inkf,R*.06))
    elif mt=='o':oval(mx,my+.05*R,R*.10,R*.135,'5a1838',R*.05)
    elif mt in('grin','wail'):
        u=1 if mt=='grin' else -1;w=1+.06*sin(t*22) if u<0 else 1;p=sk.Path();p.moveTo(mx-mw*1.15,my-.03*R*u);
        if u>0:p.quadTo(mx,my+.02*R,mx+mw*1.15,my-.03*R);p.quadTo(mx,my+.46*R,mx-mw*1.15,my-.03*R)
        else:p.quadTo(mx,my-.24*R*w,mx+mw*1.15,my+.05*R);p.quadTo(mx+mw,my+.32*R*w,mx,my+.3*R*w);p.quadTo(mx-mw,my+.32*R*w,mx-mw*1.15,my+.03*R)
        p.close();c.drawPath(p,P('5a1838'));c.save();c.clipPath(p,sk.ClipOp.kIntersect,True);c.drawOval(sk.Rect.MakeLTRB(mx-mw*.8,my+.14*R,mx+mw*.8,my+.5*R),P('f07f8c'));c.restore();c.drawPath(p,P(inkf,R*.055))
    if not baby:curve(dark(skin,.42),R*.05,fx*1.35-.03*R,ey+.17*R,fx*1.35+.10*R,ey+.24*R,fx*1.35-.01*R,ey+.29*R)
    if k.get('glasses'):
        for h in(-1,1):
            x=fx+h*sp*(1-.12*abs(turn));p=sk.Path();p.addRoundRect(sk.Rect.MakeLTRB(x-.27*R,ey-.27*R,x+.27*R,ey+.29*R),.2*R,.2*R);c.drawPath(p,P('dff4ff',a=.25));line('ffffff',R*.045,x-.12*R,ey-.13*R,x-.02*R,ey-.2*R,al=.7);c.drawPath(p,P(INK if k['hair']!='bun' else 'b5562f',R*.055))
        line(INK if k['hair']!='bun' else 'b5562f',R*.055,fx-.08*R,ey-.02*R,fx+.08*R,ey-.02*R)
def H(R,col,*pts,sh=4,k=.98,ow=None):
    k=.56 if k>.93 else k
    shape(smooth([(x*R,y*R) for x,y in pts],k=k),col,ow,sh)
def strands(R,col,*ls):
    for l in ls:
        a=[v*R for v in l];p=sk.Path();p.moveTo(a[0],a[1]);p.quadTo(*a[2:]);c.drawPath(p,P(dark(col,.4),1.5,.6))
def hair_back(k,R,turn,t):
    h=k['hair'];col=k['hairc'];s=turn*.1
    if h=='bob' or h=='curlold':H(R,dark(col,.12),(-1.1,-.2),(-.85,-.95),(0,-1.2),(.85,-.95),(1.1,-.2),(1.12,.45),(.85,.86),(.3,.8),(-.3,.8),(-.85,.86),(-1.12,.45))
    if h=='buns':
        for q in(-1,1):oval(q*.8*R-s*R,-.86*R,.4*R,.4*R,col,OW,4)
    if h=='bun':oval(-.1*R-s*R,-1.16*R,.42*R,.36*R,col,OW,4);strands(R,col,(-.35,-1.2,-.1,-1.4,.12,-1.2))
    if h=='pony':H(R,col,(-.5,-.7),(-1.25,-.55),(-1.5,.1),(-1.3,.8),(-1.05,.5),(-1.0,-.1))
    if h=='puffs':
        for q in(-1,1):oval(q*.86*R-s*R,-.66*R,.33*R,.33*R,col,OW,3)
    if h=='curly':
        for i in range(11):a=pi*(1.02+.96*i/10);oval(cos(a)*1.0*R,sin(a)*.98*R-.02*R,.34*R,.34*R,col,OW)
        for q in(-1,1):oval(q*1.02*R,.25*R,.27*R,.3*R,col,OW)
def hair_front(k,R,turn,t):
    h=k['hair'];col=k['hairc'];s=turn*.14;w=.02*sin(t*2.1)
    if h in('noah','noahold'):
        H(R,col,(-1.04,.02),(-1.06,-.5),(-.72,-.98),(-.52,-1.24+w),(-.28,-1.08),(-.02,-1.36+w),(.14,-1.1),(.46,-1.26+w),(.58,-1.0),(.96,-.62),(1.05,-.04),(.88,-.3),(.7+s,-.42),(.52+s,-.62),(.26+s,-.36),(.06+s,-.64),(-.24+s,-.32),(-.4+s,-.6),(-.74+s,-.26),(-.88,-.22),k=.8)
        strands(R,col,(-.5,-.9,-.3,-.8,-.3,-.55),(.1,-1.0,.3,-.85,.28,-.6),(.6,-.85,.8,-.6,.82,-.45))
    elif h=='bob':
        H(R,col,(-1.07,.35),(-1.1,-.35),(-.7,-.98),(0,-1.17),(.7,-.98),(1.1,-.35),(1.07,.35),(.9,.05),(.82+s,-.32),(.35+s,-.62),(-.1+s,-.55),(-.55+s,-.3),(-.88,.0),k=.95);strands(R,col,(-.2,-1.05,-.5,-.8,-.72,-.3),(.1,-1.05,.5,-.85,.72,-.45))
    elif h in('curl','curlold','curl2'):
        if h=='curlold':H(R,col,(-1.07,.3),(-1.08,-.35),(-.7,-.96),(0,-1.14),(.7,-.96),(1.08,-.35),(1.07,.3),(.92,-.05),(.75+s,-.45),(.1+s,-.62),(-.6+s,-.4),(-.92,-.02),k=.95)
        else:H(R,col,(-.62,-.80),(-.3,-1.02),(.1,-1.08),(.5,-.92),(.66,-.72),(.35+s,-.74),(.1+s,-.6),(-.2+s,-.74),k=.95)
        p=sk.Path();x,y=(.02+s)*R,-1.0*R;p.moveTo(x-.1*R,y);p.cubicTo(x-.18*R,y-.62*R,x+.5*R,y-.66*R,x+.44*R,y-.22*R);p.cubicTo(x+.4*R,y+.06*R,x+.08*R,y-.02*R,x+.18*R,y-.24*R)
        c.drawPath(p,P(INK,.2*R+OW*1.6));c.drawPath(p,P(col,.2*R));c.drawPath(p,P(lite(col,.3),.05*R))
        if h=='curl2':
            for q in(-1,1):H(R,'f2708a',(.0-.5,-.95),(-.5+q*.34,-1.2),(-.5+q*.4,-.78),k=.7,sh=2)
            oval(-.5*R,-.96*R,.09*R,.09*R,'ffd35a',OW*.7)
    elif h=='buns':
        H(R,col,(-1.03,.0),(-1.03,-.5),(-.6,-.98),(0,-1.1),(.6,-.98),(1.03,-.5),(1.03,.0),(.86+s,-.3),(.5+s,-.58),(.02+s,-.7),(-.5+s,-.5),(-.86,-.2),k=.95)
        for q in(-1,1):rr(q*.7*R-.13*R-s*R*.7,-.74*R,.26*R,.13*R,3,'ffd35a',OW*.7)
    elif h=='puffs':H(R,col,(-.98,-.3),(-.62,-.86),(0,-1.06),(.62,-.86),(.98,-.3),(.6+s,-.58),(0+s,-.7),(-.6+s,-.58),k=.95)
    elif h=='bun':H(R,col,(-1.06,.18),(-1.07,-.4),(-.65,-.96),(0,-1.1),(.65,-.96),(1.07,-.4),(1.06,.18),(.93,-.1),(.72+s,-.46),(.18+s,-.72),(-.3+s,-.6),(-.76+s,-.32),(-.95,-.04),k=.95);strands(R,col,(-.1,-1.0,-.5,-.8,-.8,-.35),(.1,-1.0,.5,-.8,.8,-.4))
    elif h=='slick':H(R,col,(-1.05,.05),(-1.08,-.45),(-.7,-1.02),(.0,-1.2),(.7,-1.04),(1.06,-.45),(1.04,.05),(.92,-.3),(.62+s,-.56),(-.1+s,-.62),(-.7+s,-.5),(-.94,-.24),k=.95);strands(R,col,(-.6+s,-.55,-.3,-.95,.4,-1.08),(-.2+s,-.6,.1,-.92,.7,-.95))
    elif h=='pony':H(R,col,(-1.05,.12),(-1.06,-.45),(-.65,-.98),(0,-1.12),(.65,-.98),(1.05,-.45),(1.02,.05),(.8+s,-.4),(.2+s,-.68),(-.5+s,-.52),(-.92,-.1),k=.95)
    elif h=='curly':
        for x,y in((-.75,-.6),(-.42,-.82),(0,-.9),(.42,-.82),(.75,-.6)):oval((x+s*.5)*R,y*R,.3*R,.27*R,col,OW)
        for x,y in((-.75,-.62),(-.42,-.84),(0,-.92),(.42,-.84),(.75,-.62)):c.drawOval(sk.Rect.MakeLTRB((x+s*.5-.26)*R,(y-.24)*R,(x+s*.5+.26)*R,(y+.18)*R),P(col))
    elif h=='tuft':H(R,col,(-.5,-.84),(-.3,-1.06),(-.12,-1.34+w),(.02,-1.1),(.26,-1.3+w),(.3,-1.02),(.55,-.84),(.2+s,-.76),(-.1+s,-.66),(-.3+s,-.78),k=.7)
    elif h=='bald':
        for i in(-1,0,1):curve(mix(col,INK,.3),2.2,(i*.12)*R,-.97*R,(i*.2)*R,-1.15*R,(i*.3+w)*R,-1.2*R)
    elif h=='baker':
        for q in(-1,1):H(R,col,(q*1.03,.3),(q*1.1,-.1),(q*.98,-.45),(q*.84,-.2),(q*.92,.1),k=.9)
        H(R,'fffaf0',(-.95,-.42),(-1.15,-1.0),(-.75,-1.45),(-.25,-1.4),(.1,-1.62),(.55,-1.42),(1.0,-1.38),(1.2,-.95),(.95,-.42),k=.95);rr(-.98*R,-.72*R,1.96*R,.34*R,5,'fffaf0',OW,3)
    elif h=='cap':
        for q in(-1,1):H(R,col,(q*1.02,.25),(q*1.08,-.1),(q*.95,-.4),(q*.86,-.1),k=.9)
        H(R,'34568f',(-1.02,-.4),(-1.0,-.9),(-.5,-1.22),(.3,-1.22),(.95,-.9),(1.02,-.4),k=.95);H(R,'22305a',(-.3+s,-.5),(.4+s,-.6),(1.25+s,-.38),(1.2+s,-.24),(.4+s,-.36),(-.35+s,-.36),k=.9);oval((.12+s)*R,-.82*R,.13*R,.13*R,'ffcf4a',OW*.7)
    elif h=='flat':
        for q in(-1,1):H(R,col,(q*1.03,.3),(q*1.09,-.1),(q*.96,-.4),(q*.86,-.05),k=.9)
        H(R,'7d6a58',(-1.08,-.42),(-1.05,-.85),(-.45,-1.2),(.5,-1.15),(1.12,-.7),(1.3+s,-.42),(.8+s,-.34),(0,-.46),k=.95)
    elif h=='thomas':
        H(R,'ffc928',(-1.2,.3),(-1.18,-.5),(-.72,-1.12),(0,-1.3),(.72,-1.12),(1.18,-.5),(1.2,.3),(1.0,.75),(.92,.2),(.86+s,-.36),(.4+s,-.68),(-.4+s,-.68),(-.86+s,-.36),(-.92,.2),(-1.0,.75),k=.95);H(R,col,(-.8+s,-.38),(-.35+s,-.68),(.15+s,-.66),(.6+s,-.5),(.3+s,-.44),(-.1+s,-.52),(-.5+s,-.4),k=.8,sh=2)
def beard(k,R,turn,talk,mood):
    s=turn*.3;col=k['hairc']
    if k.get('beard'):
        d=talk*.06;H(R,col,(-.92,.08),(-.98,.62),(-.62,1.18+d),(-.2,1.36+d),(0+s*.3,1.46+d),(.25,1.36+d),(.65,1.16+d),(.98,.6),(.92,.08),(.66+s*.4,.34),(.3+s,.36),(0+s,.3),(-.3+s,.36),(-.66+s*.4,.34),k=.95)
    if k.get('stache'):
        x=turn*.34;col=k['hairc'];H(R,col,(x,.36),(x+.3,.32),(x+.55,.52),(x+.3,.56),(x,.48),(x-.3,.56),(x-.55,.52),(x-.3,.32),k=.9,sh=2)
    if k.get('beard'):
        x=s*1.05;H(R,lite(col,.4),(x,.4),(x+.3,.34),(x+.5,.52),(x+.25,.56),(x,.5),(x-.25,.56),(x-.5,.52),(x-.3,.34),k=.9,sh=0,ow=1.6)
def head(k,mood='normal',talk=0,turn=.35,tilt=0,look=(0,0),t=0,seed=0,view='q',tears=False,sc=1):
    R=k['R'];c.save();c.rotate(tilt);c.scale(sc,sc)
    if view=='b':
        shape(sk.Path().addCircle(0,0,R) or _circ(0,0,R),k['skin']);hair_back(k,R,0,t);h=k['hair'];col=k['hairc']
        if h in('curl','curl2','tuft','bald'):hair_front(k,R,0,t)
        elif h in('baker','cap','flat'):hair_front(k,R,0,t)
        elif h=='thomas':H(R,'ffc928',(-1.18,.4),(-1.15,-.5),(-.72,-1.12),(0,-1.3),(.72,-1.12),(1.15,-.5),(1.18,.4),(.8,.95),(0,1.05),(-.8,.95),k=.95)
        elif h in('noah','noahold'):H(R,col,(-1.05,.1),(-1.06,-.5),(-.72,-.98),(-.52,-1.24),(-.28,-1.08),(-.02,-1.36),(.14,-1.1),(.46,-1.26),(.58,-1.0),(.96,-.62),(1.05,.1),(.85,.5),(.6,.42),(.4,.66),(.15,.5),(-.1,.7),(-.35,.48),(-.6,.6),(-.85,.45),k=.8)
        else:H(R,col,(-1.06,.2),(-1.08,-.5),(-.68,-1.0),(0,-1.15),(.68,-1.0),(1.08,-.5),(1.06,.2),(.7,.62 if h not in('bob','curlold') else .95),(0,.72 if h not in('bob','curlold') else 1.0),(-.7,.62 if h not in('bob','curlold') else .95),k=.95)
        c.restore();return
    hair_back(k,R,turn,t)
    ew=.13*R
    if k['hair'] not in('bob','curly','thomas','curlold') :
        for h in(-1,1):
            if h*turn<.75:oval(h*1.0*R-turn*.1*R,.12*R,ew,ew*1.35,k['skin'],OW)
    p=sk.Path();p.addOval(sk.Rect.MakeLTRB(-R,-R*.99,R,R*(1.0)));shape(p,k['skin'],sh=R*.16,dk=.16)
    beard(k,R,turn,talk,mood) if k.get('beard') else None
    face(k,R,mood,talk,turn,look[0],look[1],t,seed,tears=tears)
    if k.get('stache'):beard(k,R,turn,talk,mood)
    hair_front(k,R,turn,t);c.restore()
def _circ(x,y,r):p=sk.Path();p.addCircle(x,y,r);return p
# ------------------------------------------------------------------ poses: hand targets (x in SW, y in T from shoulder)
def poses(name,t,talk,w):
    b=.03*sin(t*2.2);g=.10*sin(t*3.1)+.12*talk
    D=((1.30,1.06+b,'relax'),(-1.30,1.06+b,'relax'));A,Z=D
    return {
     'idle':D,'talk':((1.75,.42-g,'open'),Z),'explain':((1.8,.5-g,'open'),(-1.75,.55+g*.8,'open')),'point':((2.7,.12+b,'point'),Z),'pointup':((1.15,-.95+b,'point'),Z),
     'hip':((1.18,.86,'grip'),(-1.18,.86,'grip')),'hold':((.42,.66+b,'grip'),(-.42,.66+b,'grip')),'hold1':((1.18,.42+b,'grip'),Z),'show':((1.75,.12+b,'grip'),Z),
     'shock':((.98,-.42+b,'open'),(-.98,-.42+b,'open')),'think':((.45,-.06+b,'grip'),(-.1,.72,'relax')),'wave':((1.6,-.75+.15*sin(t*9),'open'),Z),'reach':((2.7,.42+b,'open'),Z),
     'reachdown':((2.2,1.05+b,'open'),Z),'heart':((.12,.42+b,'open'),Z),'up':((1.45,-1.2+.08*sin(t*8),'open'),(-1.45,-1.2-.08*sin(t*8),'open')),
     'climb':((.75,-.9+.35*sin(t*4),'grip'),(-.75,-.9-.35*sin(t*4),'grip')),'sit':((.95,1.02,'relax'),(-.95,1.02,'relax')),'shrug':((1.9,.32+b,'open'),(-1.9,.32+b,'open')),
     'cover':((.35,-.45+b,'open'),(-.35,-.42+b,'open')),'cross':((-.35,.62+b,'grip'),(.35,.72+b,'grip')),'walk':((.95+.55*sin(w),.98,'relax'),(-.95-.55*sin(w),.98,'relax')),
     'rail':((.95,.55+b,'grip'),(-.95,.55+b,'grip')),'both':((1.5,.45+b,'open'),(.75,.6+b,'open')),'eat':((.55,-.12+b+.05*sin(t*7),'grip'),Z),'press':((1.9,.95+b,'point'),(-.4,.8,'relax')),'pray':((.1,.35+b,'grip'),(-.1,.38+b,'grip')),'knock':((2.0,.0+.12*abs(sin(t*9)),'grip'),Z),'drive':((1.25,.5+.12*sin(t*2),'grip'),(.35,.5-.12*sin(t*2),'grip')),'ear':((1.02,-.42+b,'open'),Z),
    }[name]
FRONT={'hold','think','heart','cover','cross','pray','eat','shock','press','both','sit','drive','ear','rail','hold1'}
def torso(k,sx,T,t,view,skirt=False):
    SW,HW=k['SW'],k['HW'];top=k['top'];t2=k.get('top2','fff');st=k['style'];hem=7
    if st in('raincoat','coat') :hem=T*.62
    body=path(('m',-9,-3),('q',-SW*.62,-2,-SW,6),('q',-SW-2.5,13,-HW-1.5,T*.52),('l',-HW-2-hem*.12,T+hem-4),('q',-HW-2-hem*.12,T+hem,-HW+3,T+hem),('l',HW-3,T+hem),('q',HW+2+hem*.12,T+hem,HW+2+hem*.12,T+hem-4),('l',HW+1.5,T*.52),('q',SW+2.5,13,SW,6),('q',SW*.62,-2,9,-3))
    shape(body,top,sh=6);c.save();c.clipPath(body,sk.ClipOp.kIntersect,True);cx=sx*4;ink=dark(top,.5)
    if view=='b':
        curve(ink,1.6,-SW*.5,T*.9,0,T*1.0,SW*.5,T*.9)
        if st in('hoodie','raincoat'):shape(path(('m',-SW*.7,-6),('q',0,T*.62,SW*.7,-6)),dark(top,.1),sh=3)
        c.restore();c.drawPath(body,P(INK,OW));return
    if st=='hoodie':
        shape(path(('m',-SW*.75,-6),('q',cx,T*.42,SW*.75,-6),('l',SW*.4,-8),('q',cx,T*.16,-SW*.4,-8)),dark(top,.12),sh=0,ow=2)
        for h in(-1,1):line(INK,3.4,cx+h*4.5,T*.17,cx+h*5.5,T*.45);line('fff2d8',1.8,cx+h*4.5,T*.17,cx+h*5.5,T*.45)
        shape(path(('m',cx-HW*.62,T*.62),('l',cx+HW*.62,T*.62),('l',cx+HW*.82,T*.98),('l',cx-HW*.82,T*.98)),lite(top,.08),sh=0,ow=2)
    elif st in('stripes',):
        for i in range(4):c.drawRect(sk.Rect.MakeXYWH(-60,T*(.16+i*.27),120,T*.12),P(t2))
    elif st=='cardigan':
        shape(path(('m',cx-8,-8),('l',cx+8,-8),('l',cx+HW*.32,T*1.3),('l',cx-HW*.32,T*1.3)),t2,sh=0,ow=2);line(ink,1.4,cx-HW*.55,T*.98,cx-HW*1.2,T*.98)
        for i in range(3):c.drawCircle(cx+HW*.32+3.6,T*(.3+i*.28),1.9,P('ffd98a'));c.drawCircle(cx+HW*.32+3.6,T*(.3+i*.28),1.9,P(INK,.9))
        if k['hair']=='bun':
            for i in range(7):q=-9+i*3;c.drawCircle(cx+q,6-.09*q*q+3,2.1,P('fffaf4'));c.drawCircle(cx+q,6-.09*q*q+3,2.1,P(INK,.8))
    elif st=='suit':
        shape(path(('m',cx-9,-8),('l',cx+9,-8),('l',cx,T*.62)),t2,sh=0,ow=2);shape(path(('m',cx-3,-2),('l',cx+3,-2),('l',cx+4.5,T*.42),('l',cx,T*.54),('l',cx-4.5,T*.42)),'c8374a',sh=0,ow=1.6)
        for h in(-1,1):shape(path(('m',cx+h*8,-6),('l',cx+h*15,T*.22),('l',cx+h*10,T*.27),('l',cx+h*2,T*.62)),lite(top,.12),sh=0,ow=2)
        line(ink,1.6,cx,T*.62,cx,T*1.2);c.drawCircle(cx+3,T*.8,1.8,P(INK))
    elif st=='coat':
        shape(path(('m',cx-9,-8),('l',cx+9,-8),('l',cx+6,T*1.7),('l',cx-6,T*1.7)),t2,sh=0,ow=2)
        for h in(-1,1):shape(path(('m',cx+h*7,-6),('l',cx+h*15,T*.28),('l',cx+h*5,T*.5)),lite(top,.3),sh=0,ow=1.8)
        rr(cx+HW*.4,T*.95,HW*.6,T*.35,2,top,1.8)
    elif st=='raincoat':
        line(ink,2,cx,2,cx,T*2)
        for i in range(4):oval(cx+5,T*(.2+i*.32),2.4,2.4,'3a4a70',1.2)
        for h in(-1,1):rr(cx+h*HW*.66-8,T*.92,16,5,2,lite(top,.2),1.8)
        c.drawRect(sk.Rect.MakeXYWH(-60,T*1.45,120,4),P('fff3c0',a=.85))
    elif st=='apron':
        shape(path(('m',cx-HW*.5,T*.18),('l',cx+HW*.5,T*.18),('l',cx+HW*.95,T*.62),('l',cx+HW*.95,T*1.3),('l',cx-HW*.95,T*1.3),('l',cx-HW*.95,T*.62)),t2,sh=4,ow=2.2);line(t2,3,cx-HW*.48,T*.2,cx-SW*.3,-6);line(t2,3,cx+HW*.48,T*.2,cx+SW*.3,-6);rr(cx-HW*.45,T*.72,HW*.9,T*.26,3,lite(t2,.12),1.8)
    elif st in('shirt','scrubs'):
        if st=='shirt':
            line(ink,1.6,cx,3,cx,T*1.2);[c.drawCircle(cx+3.4,T*(.2+i*.26),1.5,P(INK)) for i in range(4)]
            for h in(-1,1):shape(path(('m',cx,1),('l',cx+h*12,-6),('l',cx+h*11,9)),lite(top,.25),sh=0,ow=1.8)
        else:shape(path(('m',cx-9,-8),('l',cx+9,-8),('l',cx,T*.28)),k['skin'],sh=0,ow=2);rr(cx+HW*.15,T*.38,10,9,2,lite(top,.2),1.6);rr(cx-HW*.7,T*.34,9,7,1,'ffffff',1.4)
    elif st=='onesie':
        c.drawOval(sk.Rect.MakeLTRB(cx-HW*.62,T*.18,cx+HW*.62,T*1.3),P(t2));[c.drawCircle(cx,T*(.12+i*.26),1.2,P(INK)) for i in range(3)]
    c.restore();c.drawPath(body,P(INK,OW))
def shoe(x,y,col,d,s=1):
    p=path(('m',x-6*s,y-9*s),('l',x+5*s,y-9*s),('q',x+15*s*d if d>0 else x+6*s,y-8*s,x+(15 if d>0 else 6)*s,y-1),('l',x-(6 if d>0 else 15)*s,y-1),('q',x-(7 if d>0 else 14)*s,y-7*s,x-6*s,y-9*s));shape(p,col,sh=2);line('fffaf0',2.2*s,x-(5 if d>0 else 13)*s,y-2,x+(13 if d>0 else 5)*s,y-2)
def draw(who,pose='idle',mood='normal',talk=0,t=0,turn=.35,tilt=0,look=(0,0),legs='stand',view='q',hold=None,seed=0,ph=None,tears=False,k=None,coat=False,lean=0,hands=None,hat=None):
    """draw one actor at the origin facing right"""
    k=k or CAST[who]
    if coat:k=dict(k,style='raincoat',top='ffc928',HW=k['HW']+3)
    if k.get('baby'):return baby(k,pose,mood,talk,t,turn,tilt,look,view,hold,seed,tears,hat)
    L,T,SW,HW,R=k['L'],k['T'],k['SW'],k['HW'],k['R'];w=(t*7.4 if ph is None else ph);br=.9*sin(t*2.2+seed)
    bob=0;hip=-L
    if legs in('walk','run'):bob=-abs(sin(w))*3.2
    if legs=='sit':hip=-L*.80
    if legs=='kneel':hip=-L*.42
    if legs=='none':hip=0
    sh=hip-T+bob+br*.5;lw=k['lw'];bot=k['bot']
    # legs
    if legs!='none':
        for q,h in((0,1),(1,-1)):
            x=h*HW*.48
            if legs in('walk','run'):
                s=sin(w+q*pi);amp=(15 if legs=='walk' else 24)*L/56;fx=s*amp;fy=-max(0,cos(w+q*pi))*8*L/56;kn=(x*.4+fx*.35+5,hip+bob+L*.5);limb([(x*.5,hip+bob),kn,(x*.4+fx,-8+fy)],lw,bot);shoe(x*.4+fx,fy,k['shoe'],1)
            elif legs=='sit':
                kx=x*2.1+4;limb([(x,hip-3),(kx,hip+4),(kx+1,-8)],lw+1,bot);oval(kx,hip+4,lw*.56,lw*.5,lite(bot,.08));shoe(kx,0,k['shoe'],1 if h>0 else -1)
            elif legs=='kneel':
                limb([(x,hip),(x*1.9+6,hip+L*.2),(x*1.4-2,-6)],lw+2,bot);shoe(x*1.6-10,0,k['shoe'],-1)
            else:limb([(x,hip),(x+1.2,hip+L*.5),(x,-8)],lw,bot);shoe(x,0,k['shoe'],1 if view=='b' or h>0 else 1)
        if k.get('skirt') and legs in('stand','walk'):shape(path(('m',-HW-1,hip-4+bob),('l',HW+1,hip-4+bob),('q',HW+7,hip+L*.5,HW+6,-L*.26),('q',0,-L*.18,-HW-6,-L*.26),('q',-HW-7,hip+L*.5,-HW-1,hip-4+bob)),bot,sh=5)
    c.save();c.translate(0,sh);c.rotate(lean)
    hs=hands or poses(pose,t+seed,talk,w)
    al=T*.61;aw=k['aw'];skin=k['skin'];hc=.92 if T>40 else .8
    sleeve=k['top'] if k['style']!='apron' else 'f7f1e6'
    def arm(i,only=None):
        h=1 if i==0 else -1;sx,sy=h*(SW-4),9;tx,ty,kind=hs[i];tx*=SW;ty=ty*T+4
        if pose=='shock' or (pose=='ear' and i==0):tx=h*R*.95;ty=hy+R*.42
        if pose=='up':tx=h*max(abs(tx),R*1.28)
        bend=(-h if ty>0 else -h)*(1)
        if pose in('hold','cross','think','heart','eat','pray','sit','both','cover','shock','ear') :bend=-h
        el,hp=ik(sx,sy,tx,ty,al,al,-bend*-1 if 0 else -h*-1 if (ty<sy-10 and abs(tx)<SW*1.2) or pose in('shock','ear') else -h if 0 else h*-1)
        ang=atan2(hp[1]-el[1],hp[0]-el[0]);wx,wy=hp[0]-cos(ang)*5,hp[1]-sin(ang)*5
        limb([(sx,sy),el,(wx,wy)],aw,sleeve);cu=lite(sleeve,.18);px,py=-sin(ang),cos(ang)
        line(INK,5+OW*1.2,wx-px*aw*.36-cos(ang)*2,wy-py*aw*.36-sin(ang)*2,wx+px*aw*.36-cos(ang)*2,wy+py*aw*.36-sin(ang)*2);line(cu,4.4,wx-px*aw*.36-cos(ang)*2,wy-py*aw*.36-sin(ang)*2,wx+px*aw*.36-cos(ang)*2,wy+py*aw*.36-sin(ang)*2)
        if hold and i==0 and hold in PROPS:
            c.save();c.translate(hp[0]+cos(ang)*4 if pose not in('hold',) else 0,hp[1]+sin(ang)*4);PROPS[hold](t);c.restore()
        hand(hp[0],hp[1],ang,kind,hc,skin,1 if h>0 else -1)
    fr=pose in FRONT;back=view=='b'
    hy=-R*.80+br*.4
    if back:
        arm(0);arm(1);torso(k,0,T,t,view)
        c.save();c.translate(0,hy);head(k,mood,talk,0,tilt,look,t,seed,'b');c.restore()
    else:
        if not fr:arm(0)
        torso(k,turn,T,t,view)
        if pose in('shock','cover','ear','think','eat'):
            c.save();c.translate(turn*3,hy);head(k,mood,talk,turn,tilt,look,t,seed,tears=tears);hatf(hat,R);c.restore();arm(1) if pose!='think' else arm(1);arm(0)
        else:
            if fr:arm(0)
            arm(1);c.save();c.translate(turn*3,hy);head(k,mood,talk,turn,tilt,look,t,seed,tears=tears);hatf(hat,R);c.restore()
            if pose in('pointup','wave','up') :arm(0)
    c.restore()
def hatf(h,R):
    if h=='wires':
        H(R,'dfe6f0',(-1.0,-.36),(-.85,-.95),(0,-1.25),(.85,-.95),(1.0,-.36),(0,-.6),k=.95)
        for i,q in enumerate((-.6,-.2,.2,.6)):
            col=('ff6a5a','ffd04a','5ad08a','5ab0ff')[i];curve(INK,4.4,q*R,-1.0*R,q*1.6*R,-1.9*R,q*2.6*R,-1.6*R);curve(col,2.4,q*R,-1.0*R,q*1.6*R,-1.9*R,q*2.6*R,-1.6*R);oval(q*R,-1.0*R,3.4,3.4,col,1.6)
def baby(k,pose,mood,talk,t,turn,tilt,look,view,hold,seed,tears,hat):
    R,T,SW,HW=k['R'],k['T'],k['SW'],k['HW'];br=.6*sin(t*2.4+seed);skin=k['skin'];top=k['top'];wg=sin(t*3+seed)
    stand=pose in('stand','standpoint','bounce');sit=not stand and pose not in('lie','foot','sleep')
    hip=-14 if stand else (-6 if sit else 0)
    if pose=='bounce':hip-=abs(sin(t*6))*4
    if stand:
        for h in(-1,1):limb([(h*6,hip),(h*8,hip*.5),(h*7,-4)],11,top);oval(h*8.5,-3,7.5,4.6,lite(top,.35),OW)
    elif sit:
        for h in(-1,1):limb([(h*6,hip+0),(h*15,hip-1),(h*21,-3)],11.5,top);oval(h*24,-5-wg*h*.7,5,7,lite(top,.35),OW)
    elif pose in('lie','sleep'):
        for h in(-1,1):limb([(h*6,-2),(h*11,8),(h*8,16+wg*(pose=='lie'))],11.5,top);oval(h*8,20+wg*(pose=='lie'),6,6,lite(top,.35),OW)
    elif pose=='foot':limb([(-6,-2),(-12,8),(-9,17)],11.5,top);oval(-9,21,6,6,lite(top,.35),OW)
    sh=hip-T+br*.4;c.save();c.translate(0,sh)
    body=path(('m',-6,-2),('q',-SW,-1,-SW,7),('q',-HW-4,T*.8,-HW+1,T+5),('q',0,T+9,HW-1,T+5),('q',HW+4,T*.8,SW,7),('q',SW,-1,6,-2));shape(body,top,sh=4)
    c.save();c.clipPath(body,sk.ClipOp.kIntersect,True);cx=turn*3;c.drawOval(sk.Rect.MakeLTRB(cx-8,5,cx+8,T+9),P(k['top2']));c.restore();c.drawPath(body,P(INK,OW))
    hs={'sit':((16,15),(-16,15)),'talk':((19,4-5*talk),(-16,14)),'point':((27,-1+wg),(-16,14)),'standpoint':((27,-2+wg),(-13,8)),'stand':((13,10),(-13,10)),'bounce':((19,-6+3*wg),(-19,-6-3*wg)),'reachup':((27,-17+wg),(-27,-17-wg)),'lie':((21,2+2*wg),(-21,2-2*wg)),'sleep':((13,13),(-15,12)),'foot':((10,-2),(-6,2)),'chew':((7,-1+wg),(-6,1-wg)),'sock':((14,6+3*sin(t*11)),(4,8-3*sin(t*11))),'clap':((9+7*abs(sin(t*8)),8),(-5-7*abs(sin(t*8)),8))}.get(pose,((16,15),(-16,15)))
    al=T*.62;hy=-R*.78
    def arm(i):
        h=1 if i==0 else -1;tx,ty=hs[i];el,hp=ik(h*(SW-3),7,tx,ty,al,al,h*-1);a=atan2(hp[1]-el[1],hp[0]-el[0]);limb([(h*(SW-3),7),el,(hp[0]-cos(a)*2,hp[1]-sin(a)*2)],9.4,top)
        if hold and i==0 and hold in PROPS:c.save();c.translate(hp[0]+2,hp[1]);PROPS[hold](t);c.restore()
        hand(hp[0],hp[1],a,'point' if pose in('point','standpoint') and i==0 else ('grip' if pose in('stand','sock','chew') else 'open'),.62,skin,h)
    if pose not in('foot','chew'):arm(0);arm(1)
    c.save();c.translate(turn*2,hy);head(k,mood,talk,turn,tilt,look,t,seed,view=view,tears=tears);hatf(hat,R);c.restore()
    if pose=='foot':
        limb([(6,T),(20,T*.4),(9,-3)],11.5,top);oval(6,-5.5+.8*wg,6,7.4,skin,OW)
        for i in range(4):oval(1.5+i*3,-12.6+.8*wg+abs(i-1)*.8,1.9,2.2,skin,1.6)
        c.drawOval(sk.Rect.MakeLTRB(1,-11+.8*wg,11,0+.8*wg),P(skin))
    if pose in('foot','chew'):arm(0);arm(1)
    c.restore()
# ------------------------------------------------------------------ props (drawn at the hand)
def p_phone(t):rr(-7,-24,15,26,3,'2b2348',2.4);rr(-5,-21,11,19,1,'8fe0ff');c.drawCircle(.5,-12,3.4,P('ffffff'))
def p_photo(t):c.save();c.rotate(-6);rr(-13,-26,30,26,1.5,'fffaf0',2.4,2);rr(-10,-23,24,17,1,'f7b26a');c.drawCircle(6,-17,3,P('fff0b0'));c.drawRect(sk.Rect.MakeXYWH(-10,-13,24,7),P('5aa0c0'));rr(-3,-17,5,8,2,'ffc928');c.restore()
def p_note(t):c.save();c.rotate(-8);rr(-12,-25,24,28,2,'d8503f',2.4,2);rr(-9,-23,20,24,1,'fffaf0');[line('9a8ab0',1,-6,-18+i*4,7,-18+i*4) for i in range(5)];line('ffcf4a',2.6,10,-6,18,-20);c.restore()
def p_torch(t):
    c.save();c.rotate(-20);rr(-4,-5,22,9,3,'3a3560',2.4);rr(16,-8,8,15,2,'e2574a',2.4);p=path(('m',25,-7),('l',150,-46),('l',150,50),('l',25,6));q=sk.Paint(AntiAlias=True,Dither=True,Shader=sk.GradientShader.MakeLinear([(25,0),(150,0)],[hx('fff3b0',.55),hx('fff3b0',0)]));c.drawPath(p,q);c.restore()
def p_biscuit(t):oval(4,-7,8,7.4,'d99a52',2.2,2);[c.drawCircle(4+a,-7+b,1.2,P('7a4226')) for a,b in((-3,-2),(3,-3),(0,2),(4,2),(-4,3))]
def p_plate(t):oval(0,-3,24,6,'fffaf4',2.6,2);oval(0,-4,15,3,'dfe6f6')
def p_bread(t):oval(0,-9,21,12,'d88f42',OW,5);[curve('fff0cc',2.6,-10+i*8,-15,-7+i*8,-11,-9+i*8,-5) for i in range(3)]
def p_slice(t):shape(path(('m',-9,4),('l',-9,-10),('q',-13,-20,0,-20),('q',13,-20,9,-10),('l',9,4)),'f6d9a0',sh=3,ow=2.6)
def p_key(t):
    c.save();c.rotate(-30);line(INK,7,0,-4,0,-24);oval(0,-30,8.4,8.4,'f2c040',2.6);oval(0,-30,3.6,3.6,'7a5a20',1.6);line('f2c040',4,0,-4,0,-23);[ (line(INK,6,0,y,7,y),line('f2c040',3,0,y,6.6,y)) for y in(-6,-12)];c.restore()
def p_cup(t):rr(-6,-12,13,13,3,'fffaf4',2.4,2);curve(INK,2.4,7,-9,14,-6,7,-2)
def p_tray(t):rr(-24,-4,48,5,2,'a8623a',2.4);c.save();c.translate(-6,-4);p_cup(t);c.restore();oval(12,-10,8,6,'5aa0c0',2.2,2)
def p_case(t):rr(-20,2,42,28,4,'3a2f48',2.8,4);rr(-6,-5,14,8,3,'3a2f48',2.4);rr(-14,8,5,5,1,'e5b04d',1.4);rr(11,8,5,5,1,'e5b04d',1.4)
def p_clip(t):c.save();c.rotate(-6);rr(-12,-26,25,32,2,'a8623a',2.4);rr(-9,-23,19,27,1,'fffaf0');rr(-4,-29,9,6,2,'c0c8d8',1.6);[line('9a8ab0',1.1,-6,-17+i*5,7,-17+i*5) for i in range(4)];c.restore()
def p_teddy(t):oval(0,2,9,11,'c58a55',2.4,3);oval(0,-13,9,8,'c58a55',2.4,3);[oval(h*7,-20,3.6,3.6,'c58a55',2) for h in(-1,1)];[c.drawCircle(h*3,-14,1.3,P(INK)) for h in(-1,1)];oval(0,-10,3.4,2.6,'f0d0a0')
def p_tape(t):
    rr(-17,-16,34,23,3,'4a4468',2.6,3);rr(-13,-13,26,11,2,'f2e0c0',1.4)
    for h in(-1,1):
        c.save();c.translate(h*6.5,-7.5);c.rotate(t*150);oval(0,0,4,4,'fff',1.4);[c.drawRect(sk.Rect.MakeXYWH(-.7,-3.6,1.4,2),P(INK)) or c.rotate(120) for _ in range(3)];c.restore()
    for i in range(3):rr(-11+i*8,1,6,4,1,('e2574a','fff0d8','fff0d8')[i],1.2)
def p_blanket(t):[rr(-22,-6-i*8,46,9,4,('e58a5a','6fb0c8','f2c86a')[i],2.6,3) for i in range(3)]
def p_tin(t):rr(-15,-18,30,20,3,'d2473c',2.6,3);oval(0,-18,15,4,'f2c86a',2.2);oval(0,-8,6,5,'fff0d8')
def p_umb(t):line(INK,4,0,4,0,-74);p=path(('m',-46,-66),('q',-40,-104,0,-106),('q',40,-104,46,-66),('q',34,-76,23,-66),('q',11,-76,0,-66),('q',-11,-76,-23,-66),('q',-34,-76,-46,-66));shape(p,'3a3f78',sh=6);line(INK,1.6,0,-105,-23,-66);line(INK,1.6,0,-105,23,-66)
def p_frame(t):c.save();c.rotate(-5);rr(-14,-32,29,34,2,'a8623a',2.6,2);rr(-10,-28,21,26,1,'f6e6cc');oval(0,-19,5,5,IV,1.4);rr(-6,-14,12,10,4,'7a90c0',1.4);c.restore()
def p_sock(t):shape(path(('m',-5,-6),('l',5,-6),('l',5,5),('q',14,6,13,12),('l',-2,13),('q',-6,10,-5,-6)),'ff8a6a',sh=2,ow=2.4);line('fff4e0',2.4,-4,-3,4,-3)
def p_spoon(t):line(INK,5,0,4,0,-14);line('dfe6f0',2.8,0,4,0,-14);oval(0,-19,5,7,'dfe6f0',2)
PROPS={k[2:]:v for k,v in list(globals().items()) if k.startswith('p_')}
