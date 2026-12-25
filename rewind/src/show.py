"""Timeline -> frame descriptions. at(t) is a pure function of time, so a REWIND is literally at(t) played backwards."""
import os,json,numpy as np,skia as sk,bisect,random
from math import *
import rig
from sets import font,C,text,R,O
W=os.environ['VIDEO_WORK'];FPS=25
TL=json.load(open(W+'/build/timeline.json'));LN=TL['lines'];ENV=np.load(W+'/build/env.npz');ENV={k:ENV[k] for k in ENV.files};SC=json.load(open(W+'/build/script.json'));IDS=[l['id'] for l in SC];SPK={l['id']:l['spk'] for l in SC};ST=[LN[i][0] for i in IDS];TOTAL=TL['total']
CH={'YOU':('you','you_n','you_s','you_l'),'MIA':('mia','mia_n','mia_l'),'OLD':('old',),'BOSS':('boss',),'KEVIN':('kevin','kevin_l'),'VICTOR':('victor',),'RICO':('rico','rico_l'),'PLAYER':('player',),'HAROLD':('harold',),'WIFE':('wife',),'LADY':('lady',),'FRANK':('frank','dad'),'LINDA':('linda',),'DOGMAN':('dogman',),'MASTER':('master',),'BABY':('baby',)}
CHR=TL.get('chars',{});TXT={l['id']:l['text'] for l in SC}
sm=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));lerp=lambda a,b,u:a+(b-a)*u;cl=lambda u:min(1,max(0,u));seg=lambda t,a,b:cl((t-a)/(b-a+1e-9))
def T(a,base=0):
    """anchor -> seconds. 'f02' start, 'f02@.3' fraction, 'f02$' end, '+x' offset suffix e.g. 'f02$+.4'; float = base+float"""
    if not isinstance(a,str):return base+a
    o=0
    if '+' in a:a,q=a.split('+');o=float(q)
    if '~' in a: # 'f02~recule#2' = the moment the 2nd "recule" is said
        i,w=a.split('~');k=1
        if '#' in w:w,k=w.split('#')
        p=-1
        for _ in range(int(k)):p=TXT[i].index(w,p+1)
        s,e=LN[i];return (s+CHR[i][p] if i in CHR else lerp(s,e,p/len(TXT[i])))+o
    if a.endswith('$'):return LN[a[:-1]][1]+o
    if '@' in a:i,f=a.split('@');s,e=LN[i];return lerp(s,e,float(f))+o
    return LN[a][0]+o
def K(px,py,dist,h=1.6,yaw=0,fov=36,tz=1.25,roll=0,z=0):
    a=radians(yaw);return ((px+dist*sin(a),py-dist*cos(a),h+z),(px,py,tz+z),fov,roll)
def CU(x,y,yaw=0,z=0,sit=0,dist=2.1,dx=0,h=None):q=-.45*sit;return K(x+dx,y,dist,(1.58 if h is None else h)+q,yaw,36,1.6+q,0,z)
def MS(x,y,yaw=0,z=0,sit=0,dist=3.3,h=1.5):return K(x,y,dist,h-.35*sit,yaw,36,1.3-.3*sit,0,z)
SH=[];LIGHT=dict(nyc=(-1,-.6),court=(-1,-.6),roof=(-1,-.6),brook=(1,-.7),nyc_n=(1,-.4),brook_n=(-1,-.4),office=(1,-.3),lobby=(-1,-.3),rest=(1,-.4),apt=(1,-.3),subway=(-1,-.4))
def S(anchor,set_,c0,c1=None,A=(),**o):SH.append(dict(t=T(anchor),set=set_,c0=c0,c1=c1,A=list(A),o=o))
def a(who,x,y,z=0,pose='idle',mood='normal',d=1,T=.5,keys=(),mv=None,**st):return dict(who=who,x=x,y=y,z=z,pose=pose,mood=mood,d=d,T=T,keys=list(keys),mv=mv,st=st)
def sp(fn,x,y,z=0,r=(60,80,60,20),mv=None,**k):return dict(fn=fn,wx=x,wy=y,wz=z,r=r,mv=mv,**k)
def car(kind,x,y,ang=0,to=None,**k):return dict(kind=kind,x=x,y=y,a=ang,to=to,**k)
def speaking(who,t):
    i=bisect.bisect_right(ST,t)-1
    if i<0:return 0,None
    q=IDS[i]
    if t>LN[q][1] or who not in CH.get(SPK[q],()):return 0,None
    e=ENV[q];return float(e[min(len(e)-1,int((t-LN[q][0])*FPS))]),q
VW_={**{c:1. for c in 'ieéèêyIEÉ'},**{c:.55 for c in 'aàâA'},**{c:.05 for c in 'ouùôOUQq'},**{c:.3 for c in 'mbpMBP'}}
def vis(q,t):
    s,e=LN[q];x=TXT[q];k=min(len(x)-1,max(0,int((t-s)/(e-s+1e-6)*len(x))))
    if q in CHR:k=max(0,bisect.bisect_right(CHR[q],t-s+.02)-1)
    z=[VW_[c] for c in x[max(0,k-1):k+3] if c in VW_];return sum(z)/len(z) if z else .5
def path_at(mv,t0,t):
    P=[(T(m[0],t0),)+tuple(m[1:]) for m in mv];z=[p[3] if len(p)>3 else 'walk' for p in P];dist=0
    if t<=P[0][0]:return P[0][1],P[0][2],None,0,0
    for i in range(len(P)-1):
        p,q=P[i],P[i+1];D=hypot(q[1]-p[1],q[2]-p[2])
        if t<q[0]:
            u=(t-p[0])/(q[0]-p[0]);return lerp(p[1],q[1],u),lerp(p[2],q[2],u),(z[i+1] if D>.02 else None),dist+D*u,(1 if q[1]>=p[1] else -1)
        dist+=D
    return P[-1][1],P[-1][2],None,dist,0
def over(u):
    if u<=0:return 0
    if u>=1.6:return 1
    return 1-exp(-5.2*u)*cos(6.2*u) # quick arrival, small overshoot, settle
def dart(t,s):
    i=int(t/1.35+s);r=random.Random(i*7+int(s*13));return (r.choice((0,0,0,.35,-.35,.2)),r.choice((0,0,.12,-.12)))
def actor(A,t0,t):
    st=dict(A['st']);cur=dict(pose=A['pose'],mood=A['mood'],d=A['d'],T=A['T']);prev=cur['pose'];tk=-9;pm=cur['mood'];tm=-9
    for k in sorted(A['keys'],key=lambda k:T(k[0],t0)):
        tt=T(k[0],t0)
        if t>=tt:
            if 'pose' in k[1] and k[1]['pose']!=cur['pose']:prev=cur['pose'];tk=tt
            if 'mood' in k[1] and k[1]['mood']!=cur['mood']:pm=cur['mood'];tm=tt
            cur.update({q:v for q,v in k[1].items() if q in cur});st.update({q:v for q,v in k[1].items() if q not in cur})
    x,y,z=A['x'],A['y'],A['z'];g=None
    if A['mv']:
        x,y,g,dist,dr=path_at(A['mv'],t0,t)
        if g:
            st['gait']=g;st['ph']=2*pi*dist/(1.28 if g=='walk' else 2.35)
            if dr and not st.get('keepd'):cur['d']=dr
    m,q=speaking(A['who'],t);sd=sum(map(ord,A['who']))
    u=over((t-tk)/st.pop('pt',.24)) if tk>-5 else 1;ps=cur['pose'];P=rig.pose_mix(prev if tk>-5 else ps,ps,u)
    if q and ps=='idle' and not g and not st.get('sit') and not st.get('still'):
        s,e=LN[q];w=sm((t-s)/.3)*sm((e+.05-t)/.3);tg='talk' if sd%2 else 'talk2';P=rig.pose_mix('idle',tg,w)
        pass # hands hold the gesture, no waving
    if m:P['nod']=P.get('nod',0)+m*1.6
    ov=st.pop('mouth',None);c=(t+sd*.37)%3.3;bl=1 if c<.11 and cur['mood'] not in('wow','scared') else 0
    em=st.pop('emo',None);
    v=over((t-tm)/.2) if tm>-5 else 1;st['face']=rig.fmix(pm if tm>-5 else cur['mood'],cur['mood'],v)
    if 'gaze' not in st:st['gaze']=dart(t,sd)
    st.setdefault('half',{'cry':.7,'scared':.62,'sad':.6,'angry':.5,'rage':.7,'cold':.8,'coldsmile':.85,'calc':.75}.get(cur['mood'],.32))
    if 'calc' in st: # quiet calculation: gold eyes, hair rises, chalk equation floats by the head
        c0=T(st['calc'][1],t0);qq=cl((t-c0)/.35);st['glow']=qq*(.85+.15*sin(t*18));st['hairup']=qq*(1+.3*sin(t*24));st['eq']=(st['calc'][0],t-c0);x+=.0035*sin(t*70)*qq
    st.update(pose=P,mood=cur['mood'],d=cur['d'],T=cur['T'],t=t+sd*.1,mouth=ov if ov is not None else m,vis=vis(q,t) if m else 0,blink=bl);st.setdefault('sway',1.0*sin(t*1.3+sd)+(2 if g else 0)*sin(st.get('ph',0)))
    if st.get('shiver'):x+=.006*sin(t*60)
    o=dict(who=A['who'],wx=x,wy=y,wz=z,st=st)
    for k in('noshadow','ontop','blur','tint','fz','air','clip'):
        if k in st:o[k]=st.pop(k)
    if 'hop' in st:h=st.pop('hop');u=(t-T(h,t0))/.45;o['wz']=z+(.28*4*u*(1-u) if 0<u<1 else 0);o['fz']=z
    return o
def camlerp(a_,b,u):return tuple(lerp(x,y,u) for x,y in zip(a_[0],b[0])),tuple(lerp(x,y,u) for x,y in zip(a_[1],b[1])),lerp(a_[2],b[2],u),lerp(a_[3],b[3],u)
def camera(s,t,t1):
    o=s['o'];t0=s['t'];u=(t-t0)/max(.01,t1-t0)
    if 'path' in o: # [(time,cam)...] smooth (Catmull-Rom on everything)
        Q=[(T(q[0],t0),q[1]) for q in o['path']];i=max(0,min(len(Q)-2,bisect.bisect_right([q[0] for q in Q],t)-1));v=cl((t-Q[i][0])/(Q[i+1][0]-Q[i][0]+1e-9));v=v if o.get('lin') else v
        F=lambda c:np.array(list(c[0])+list(c[1])+[c[2],c[3]],float);p1,p2=F(Q[i][1]),F(Q[i+1][1]);d=Q[i+1][0]-Q[i][0]
        m1=(p2-F(Q[i-1][1]))/(Q[i+1][0]-Q[i-1][0])*d if i>0 else p1*0;m2=(F(Q[i+2][1])-p1)/(Q[i+2][0]-Q[i][0])*d if i+2<len(Q) else p1*0
        r=(2*v**3-3*v**2+1)*p1+(v**3-2*v*v+v)*m1+(-2*v**3+3*v*v)*p2+(v**3-v*v)*m2;c=(tuple(r[:3]),tuple(r[3:6]),r[6],r[7])
    else:
        a_=s['c0'];b=s['c1']
        if b is None:e,g=a_[0],a_[1];k=o.get('push',.07);b=(tuple(lerp(x,y,k) for x,y in zip(e,g)),g,a_[2],a_[3])
        c=camlerp(a_,b,(sm(u) if s['c1'] else u))
    h=o.get('hand',.010);e=c[0];n=lambda f,p:sin(t*f+p)*.6+sin(t*f*2.3+p*2)*.4;sk_=o.get('shake');amp=h
    if sk_:
        for tt,am in sk_:
            q=t-T(tt,t0)
            if 0<=q<1.2:amp+=am*exp(-q*4.5);e=(e[0]+am*exp(-q*4)*sin(q*61),e[1],e[2]+am*exp(-q*4)*sin(q*53+1))
    return ((e[0]+h*n(1.1,0),e[1],e[2]+h*.7*n(1.3,2)),(c[1][0]+h*.5*n(.9,4),c[1][1],c[1][2]+h*.5*n(1.2,1)),c[2],c[3])
def rain(c,t,w=1920,h=1080,n=150,a_=70):
    r=random.Random(3);p=sk.Paint(AntiAlias=True,Color=C('%02xcfe0ff'%a_),StrokeWidth=1.6)
    for i in range(n):x=r.random()*2200;v=r.uniform(1700,2500);l=r.uniform(26,60);y=(r.random()*1300+t*v)%1300-100;x=(x-(y*.12))%2100-60;c.drawLine(x,y,x-l*.12,y+l,p)
def at(t,depth=0):
    i=max(0,bisect.bisect_right([s['t'] for s in SH],t+1e-6)-1);s=SH[i];t0=s['t'];t1=SH[i+1]['t'] if i+1<len(SH) else TOTAL;o=s['o']
    if 'play' in o and depth<3:return at(T(o['play'])+(t-t0)*o.get('spd',1),depth+1)
    if 'rew' in o and depth<3: # play [src0,src1] backwards
        a_,b=o['rew'];a_=T(a_);b=T(b);u=(t-t0)/(t1-t0);v=u*u*(3-2*u)*.6+u*.4;f=at(lerp(b,a_,v)-.001,depth+1);f['fx']=dict(f.get('fx',{}),rew=min(1,.35+min(u,1-u)*12));f['time']=t;ov=f.get('over2d');lab=o.get('lab','- 10 s')
        def hud(c,tm,ov=ov):
            q=.55+.45*(sin(t*16)>0);col='%02xffffff'%int(255*q)
            for k in(0,1):x=96+k*44;c.drawPath(rig.path([(x+40,78),(x,104),(x+40,130)]),sk.Paint(Color=C(col),AntiAlias=True))
            text(c,'RETOUR',204,126,54,'ffffff','BebasNeue-Regular',0);text(c,lab,1830,126,64,'ffd35a','BebasNeue-Regular',1)
        f['post2d']=hud;f['isrew']=1;return f
    f=dict(set=s['set'],cam=camera(s,t,t1),time=t,actors=[actor(A,t0,t) for A in s['A']],fx=dict(o.get('fx',{})))
    fx=f['fx'];lx,ly=o.get('light',LIGHT.get(s['set'],(-1,-.5)));e_,g_=f['cam'][0],f['cam'][1];ry,rx=-(g_[0]-e_[0]),(g_[1]-e_[1]);dl=(lx*rx+ly*ry)/(hypot(rx,ry)*hypot(lx,ly)+1e-6);ng=s['set'].endswith('_n')
    for q in f['actors']:q['st']['lit']=1 if dl>=0 else -1;ng and q['st'].update(sks='a98cc0',cls='8078b4')
    for k,v in list(fx.items()):
        if callable(v):fx[k]=v(t-t0,(t-t0)/(t1-t0))
    for c in o.get('clipA',[]):f['actors'][c[0]]['clip']=c[1]
    cs=[]
    for c in o.get('cars',[]):
        c=dict(c);d=0
        if c.get('to'):
            Q=[(t0-.001,c['x'],c['y'],c['a'])]+[(T(q[0],t0),)+tuple(q[1:3])+((q[3],) if len(q)>3 else (c['a'],)) for q in c['to']]
            for p,q in zip(Q,Q[1:]):
                L=hypot(q[1]-p[1],q[2]-p[2]);v=cl((t-p[0])/(q[0]-p[0]+1e-9));c['x'],c['y'],c['a']=lerp(p[1],q[1],v),lerp(p[2],q[2],v),lerp(p[3],q[3],v);d+=L*v
                if v<1:break
        c['roll']=d/.34;cs.append(c)
    f['cars']=cs;sl=[]
    for q in o.get('spr',[]):
        q=dict(q)
        if q.get('show') and not(T(q['show'][0],t0)<=t<T(q['show'][1],t0)):continue
        if q.get('mv'):
            M=q['mv'];P=[(T(m[0],t0),)+tuple(m[1:]) for m in M];x=P[0][1:]
            for p,r in zip(P,P[1:]):
                if t>=p[0]:v=cl((t-p[0])/(r[0]-p[0]+1e-9));v=sm(v) if q.get('ease') else v;x=tuple(lerp(g,h,v) for g,h in zip(p[1:4],r[1:4]));x=(x[0],x[1],x[2]+q.get('arc',0)*4*v*(1-v) if v<1 else x[2])
            q['wx'],q['wy'],q['wz']=x[:3]
        fn=q['fn'];q['fn']=lambda c,tm,fn=fn:fn(c,t-t0);sl.append(q)
    f['sprites']=sl
    if 'dyn' in o:f['dyn']={k:((lambda c,w,h,tm,fn=v[0]:fn(c,w,h,t)),v[1],v[2]) for k,v in o['dyn'].items()}
    for k in('dof','focus','mats','sp'):
        if k in o:f[k]=o[k]
    ov=o.get('ov')
    if s['set'].endswith('_n') and not o.get('dry'):
        f['over2d']=(lambda c,tm:(rain(c,t),ov(c,t-t0) if ov else 0))
    elif ov:f['over2d']=lambda c,tm:ov(c,t-t0)
    return f
