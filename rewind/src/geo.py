"""Procedural 3D world builder. Everything is quads -> own lightmap packing -> baked in Cycles (bake.py)."""
import numpy as np, json, os, random
from math import *
W=os.environ.get('VIDEO_WORK','.')
class Geo:
    def __init__(s,name):
        s.name=name;s.P=[];s.U=[];s.M=[];s.N=[];s.K=[];s.mats={};s.order=[];s.lights=[];s.sky=(.5,.6,.8,1);s.T=np.eye(4);s.stack=[]
        s.lmk=1.;s.res=4096;s.dyn={};s.CP=[];s.CU=[];s.CM=[];s.CN=[];s.CS=[];s.crn=np.random.default_rng(7)
    # --- materials: tex file or colour
    def mat(s,n,col=(1,1,1),tex=None,emis=0,scale=1.,wet=0,gloss=0,tint=(1,1,1),alpha=0):
        if type(col)==str:col=tuple((int(col[i:i+2],16)/255) for i in (0,2,4))
        s.mats[n]=dict(id=len(s.order),col=list(col),tex=tex,emis=emis,scale=scale,wet=wet,gloss=gloss,tint=list(tint),alpha=alpha);s.order.append(n)
    # --- transforms
    def push(s,x=0,y=0,z=0,rz=0,sc=1,rx=0):
        s.stack.append(s.T.copy());c,d=cos(rz),sin(rz);e,f=cos(rx),sin(rx)
        A=np.array([[c,-d,0,x],[d,c,0,y],[0,0,1,z],[0,0,0,1.]]);B=np.array([[1,0,0,0],[0,e,-f,0],[0,f,e,0],[0,0,0,1.]])
        s.T=s.T@A@B@np.diag([sc,sc,sc,1])
    def pop(s):s.T=s.stack.pop()
    def tr(s,p):
        p=np.asarray(p,float);return p@s.T[:3,:3].T+s.T[:3,3]
    def quad(s,p,mat,uv=None,k=1.,n=None):
        p=s.tr(p)
        if uv is None:
            w=np.linalg.norm(p[1]-p[0]);h=np.linalg.norm(p[3]-p[0]);r=s.mats[mat]['scale'];uv=[(0,0),(w/r,0),(w/r,h/r),(0,h/r)]
        if n is not None:
            n=np.asarray(n,float)@s.T[:3,:3].T;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        else:
            m=np.cross(p[1]-p[0],p[2]-p[0]);
            if np.linalg.norm(m)<1e-9:m=np.cross(p[2]-p[0],p[3]-p[0])
            n=np.repeat((m/(np.linalg.norm(m)+1e-12))[None],4,0)
        s.P.append(p);s.U.append(np.asarray(uv,float));s.M.append(s.mats[mat]['id']);s.N.append(n);s.K.append(k)
    def box(s,x0,y0,z0,x1,y1,z1,mat,faces='xXyYZ',top=None,k=1.,fit=False):
        F={'y':[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],'Y':[(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],
           'x':[(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],'X':[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],
           'Z':[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],'z':[(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)]}
        for f in faces:s.quad(F[f],top if (top and f=='Z') else mat,[(0,0),(1,0),(1,1),(0,1)] if fit else None,k)
    def cbox(s,x,y,z,w,d,h,mat,**a):s.box(x-w/2,y-d/2,z,x+w/2,y+d/2,z+h,mat,**a)
    def cyl(s,x,y,z0,z1,r0,mat,r1=None,n=12,cap=True,k=1.,capmat=None):
        r1=r0 if r1 is None else r1
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n;A=(cos(a),sin(a),(r0-r1)/(abs(z1-z0)+1e-6));B=(cos(b),sin(b),A[2])
            s.quad([(x+r0*A[0],y+r0*A[1],z0),(x+r0*B[0],y+r0*B[1],z0),(x+r1*B[0],y+r1*B[1],z1),(x+r1*A[0],y+r1*A[1],z1)],mat,n=[A,B,B,A],k=k)
            if cap and i%2==0 and r1>0:
                c=2*pi*(i+2)/n
                s.quad([(x,y,z1),(x+r1*A[0],y+r1*A[1],z1),(x+r1*B[0],y+r1*B[1],z1),(x+r1*cos(c),y+r1*sin(c),z1)],capmat or mat,k=k,uv=[(.5,.5),(.5+.5*cos(a),.5+.5*sin(a)),(.5+.5*cos(b),.5+.5*sin(b)),(.5+.5*cos(c),.5+.5*sin(c))])
    def tube(s,a,b,r,mat,n=8,k=1.):
        a=np.array(a,float);b=np.array(b,float);d=b-a;d/=np.linalg.norm(d);u=np.cross(d,(0,0,1) if abs(d[2])<.9 else (1,0,0));u/=np.linalg.norm(u);v=np.cross(d,u)
        for i in range(n):
            p=[u*cos(2*pi*j/n)+v*sin(2*pi*j/n) for j in (i,i+1)]
            s.quad([a+r*p[1],a+r*p[0],b+r*p[0],b+r*p[1]],mat,n=[p[1],p[0],p[0],p[1]],k=k)
    def ball(s,x,y,z,r,mat,n=10,m=6,sq=1.,noise=0,rnd=None,k=.7):
        leaf=mat.startswith('leaf');q0=len(s.P);cm=mat
        if leaf:mat='leafIn'
        def pt(i,j):
            a=2*pi*(i%n)/n;t=pi*j/m-pi/2;d=np.array([cos(t)*cos(a),cos(t)*sin(a),sin(t)])
            q=1+(noise*(sin(7*a+x*3+j*2.1)+sin(3*a-y+5*t+z)) if noise else 0)
            return np.array([x,y,z])+d*r*q*np.array([1,1,sq]),d
        for i in range(n):
            for j in range(m):
                c=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)];s.quad([q[0] for q in c],mat,n=[q[1] for q in c],k=k)
        if leaf:                                   # foliage cards (photo leaves) that borrow the baked light of the ball under them
            R=s.crn;c0=np.array([x,y,z])
            for _ in range(int(20+26*r)):
                i=q0+int(R.integers(n*m));ce=s.P[i].mean(0);nn=s.N[i].mean(0);nn=nn/(np.linalg.norm(nn)+1e-9)+R.normal(size=3)*.55;nn/=np.linalg.norm(nn);u=np.cross(nn,R.normal(size=3));u/=np.linalg.norm(u);v=np.cross(nn,u);h=max(.24,r*R.uniform(.42,.62));ce=ce+(ce-s.tr([c0])[0])*R.uniform(-.12,.14)
                s.CP.append([ce-u*h-v*h,ce+u*h-v*h,ce+u*h+v*h,ce-u*h+v*h]);s.CU.append([(0,0),(1,0),(1,1),(0,1)]);s.CM.append(s.mats['C_'+cm]['id']);s.CN.append([s.N[i].mean(0)]*4);s.CS.append(i)
    def sun(s,direction,color=(1,.95,.85),e=4,ang=2):s.lights.append(dict(t='SUN',d=list(direction),c=list(color),e=e,a=ang))
    def point(s,x,y,z,e,color=(1,.8,.55),r=.15):
        q=s.tr([(x,y,z)])[0];s.lights.append(dict(t='POINT',p=list(q),c=list(color),e=e,r=r))
    def area(s,x,y,z,sx,sy,e,color=(1,1,1),d=(0,0,-1)):s.lights.append(dict(t='AREA',p=[x,y,z],d=list(d),sx=sx,sy=sy,c=list(color),e=e))
    def spot(s,p,d,e,color=(1,.9,.7),ang=60):s.lights.append(dict(t='SPOT',p=list(p),d=list(d),e=e,c=list(color),a=ang))
    # --- pack + export
    def export(s):
        import colorsys                                # real-world palette: slightly calmer paint colours
        for n,m in s.mats.items():
            if m['emis']>1 or n in('line','lineY','bulb','flame','shade','panel'):continue
            if not m['tex']:h,l,q=colorsys.rgb_to_hls(*m['col']);m['col']=list(colorsys.hls_to_rgb(h,l*.97,q*.9))
            elif '/gen/' not in m['tex']:t=np.array(m['tint']);g=t.mean();m['tint']=list(g+(t-g)*.85)
        P=np.array(s.P);w=np.maximum(np.linalg.norm(P[:,1]-P[:,0],axis=1),np.linalg.norm(P[:,2]-P[:,3],axis=1));h=np.maximum(np.linalg.norm(P[:,3]-P[:,0],axis=1),np.linalg.norm(P[:,2]-P[:,1],axis=1))
        K=np.array(s.K);R=s.res;lo,hi=1,400
        def pack(D):
            W_=np.clip(np.ceil(w*D*K),2,R-4).astype(int);H_=np.clip(np.ceil(h*D*K),2,R-4).astype(int)
            o=np.lexsort((-W_,-H_));X=np.zeros(len(w),int);Y=np.zeros(len(w),int);x=y=0;rowh=0
            for i in o:
                a,b=W_[i]+3,H_[i]+3
                if x+a>R:x=0;y+=rowh;rowh=0
                if y+b>R:return None
                X[i]=x+1;Y[i]=y+1;x+=a;rowh=max(rowh,b)
            return W_,H_,X,Y
        for _ in range(13):
            m=(lo*hi)**.5;q=pack(m)
            if q:lo=m;best=q
            else:hi=m
        W_,H_,X,Y=best
        L=np.stack([np.stack([X+.5,Y+.5],1),np.stack([X+W_-.5,Y+.5],1),np.stack([X+W_-.5,Y+H_-.5],1),np.stack([X+.5,Y+H_-.5],1)],1)/R
        d=W+'/sets/'+s.name;os.makedirs(d,exist_ok=True)
        cd=dict(CP=np.array(s.CP,'f4'),CU=np.array(s.CU,'f4'),CM=np.array(s.CM,'i4'),CN=np.array(s.CN,'f4'),CL=np.repeat(L[np.array(s.CS,int)].mean(1,keepdims=True),4,1).astype('f4')) if s.CP else {}
        np.savez(d+'/geo.npz',**cd,P=P.astype('f4'),U=np.array(s.U,'f4'),L=L.astype('f4'),M=np.array(s.M,'i4'),N=np.array(s.N,'f4'))
        json.dump(dict(mats=[s.mats[n]|{'name':n} for n in s.order],lights=s.lights,sky=s.sky,res=R,dyn=s.dyn),open(d+'/meta.json','w'))
        print(s.name,len(P),'quads',round(lo,1),'texel/m')
